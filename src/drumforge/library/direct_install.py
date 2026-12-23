"""Download, validate, convert if needed, and install drum charts straight into Songs."""

from __future__ import annotations

import argparse
import configparser
import csv
import json
import re
import shutil
import tempfile
import zipfile
from pathlib import Path, PurePosixPath
from typing import Any
from urllib.parse import quote, urlsplit, urlunsplit
from urllib.request import Request, urlopen

from drumforge.library import (
    inspect_song,
    local_library,
    onyx_recovery,
    packages,
    recover_pilot,
)

RUNTIME_FILENAMES = {
    "song.ini",
    "notes.mid",
    "notes.chart",
    "readme.txt",
    "credits.txt",
    "license.txt",
    "album.png",
    "album.jpg",
    "album.jpeg",
    "background.png",
    "background.jpg",
    "background.jpeg",
}
STFS_MAGICS = (b"CON ", b"LIVE", b"PIRS")
MAX_DOWNLOAD_BYTES = 512 * 1024 * 1024
_USER_AGENT = "Mozilla/5.0"


class DuplicateChartError(ValueError):
    """Raised when a downloaded chart matches an already-installed chart SHA256."""


def _sanitize_url(url: str) -> str:
    parts = urlsplit(url)
    path = quote(parts.path, safe="/%:@!$&'()*+,;=-._~")
    query = quote(parts.query, safe="=%&:@!$'()*+,;=-._~/?")
    return urlunsplit((parts.scheme, parts.netloc, path, query, parts.fragment))


def _safe_id(raw: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "_", raw).strip("._-")
    if not cleaned:
        raise ValueError("Identificador de candidato invalido")
    return cleaned[:80]


def download_file(url: str, target: Path, *, referer: str | None = None) -> Path:
    """Download a public source atomically, reusing a non-empty cached copy."""
    if target.is_file() and target.stat().st_size > 0:
        return target
    target.parent.mkdir(parents=True, exist_ok=True)
    headers = {"User-Agent": _USER_AGENT}
    if referer:
        headers["Referer"] = referer
    request = Request(_sanitize_url(url), headers=headers)
    with tempfile.TemporaryDirectory(prefix="dl-", dir=target.parent) as tmp:
        partial = Path(tmp) / "download.bin"
        with urlopen(request, timeout=90) as response:
            declared = response.headers.get("Content-Length", "")
            if declared.isdigit() and int(declared) > MAX_DOWNLOAD_BYTES:
                raise ValueError("Download excede o limite de 512 MiB")
            content_type = response.headers.get("Content-Type", "").casefold()
            if "text/html" in content_type:
                snippet = response.read(64 * 1024).decode("utf-8", errors="replace").casefold()
                if "quota exceeded" in snippet:
                    raise ValueError("Cota do Google Drive excedida; tente novamente mais tarde")
                raise ValueError("A fonte retornou HTML em vez de um arquivo de chart")
            size = 0
            with partial.open("wb") as out:
                while chunk := response.read(1024 * 1024):
                    size += len(chunk)
                    if size > MAX_DOWNLOAD_BYTES:
                        raise ValueError("Download excede o limite de 512 MiB")
                    out.write(chunk)
            if size == 0:
                raise ValueError("A fonte retornou um arquivo vazio")
        partial.replace(target)
    return target


def extract_runtime_zip(zip_path: Path, staging_dir: Path) -> None:
    """Validate and extract only Clone Hero runtime assets from one song ZIP."""
    staging_dir.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path) as archive:
        packages.check_members(archive)
        if archive.testzip() is not None:
            raise ValueError("Falha na verificacao CRC do ZIP")
        ini_paths = [
            PurePosixPath(name.replace("\\", "/"))
            for name in archive.namelist()
            if not name.endswith("/")
            and PurePosixPath(name.replace("\\", "/")).name.casefold() == "song.ini"
        ]
        if len(ini_paths) != 1:
            raise ValueError(
                f"Esperado exatamente 1 song.ini no pacote (encontrados: {len(ini_paths)})"
            )
        root = ini_paths[0].parent
        for info in archive.infolist():
            if info.is_dir() or info.filename.endswith("/"):
                continue
            member = PurePosixPath(info.filename.replace("\\", "/"))
            if member.parent != root:
                continue
            lower_name = member.name.casefold()
            if (
                lower_name in RUNTIME_FILENAMES
                or member.suffix.casefold() in inspect_song.AUDIO_EXTENSIONS
            ):
                out_path = staging_dir / member.name
                out_path.write_bytes(archive.read(info))


def _find_casefold(folder: Path, filename: str) -> Path | None:
    target = filename.casefold()
    for child in folder.iterdir():
        if child.is_file() and child.name.casefold() == target:
            return child
    return None


def inspect_and_prepare_folder(staging_dir: Path) -> dict[str, Any]:
    """Validate 4-lane Expert drums, reject 5-lane charts, and patch Pro flag if evidenced."""
    ini_path = _find_casefold(staging_dir, "song.ini")
    if ini_path is None:
        raise ValueError("song.ini ausente apos extracao")
    config = local_library.metadata(ini_path)
    artist = config.get("artist", "").strip()
    title = config.get("name", "").strip()
    if not artist or not title:
        raise ValueError("song.ini sem artista ou titulo")
    if inspect_song.truth(config.get("five_lane_drums")):
        raise ValueError("Chart de cinco pistas (five_lane_drums=True) rejeitado")

    audio_files = [
        child
        for child in sorted(staging_dir.iterdir())
        if child.is_file() and child.suffix.casefold() in inspect_song.AUDIO_EXTENSIONS
    ]
    if not audio_files or any(a.stat().st_size == 0 for a in audio_files):
        raise ValueError("Audio ausente ou vazio na pasta extraida")

    mid_path = _find_casefold(staging_dir, "notes.mid")
    chart_path = _find_casefold(staging_dir, "notes.chart")
    if mid_path is not None:
        drums = inspect_song.midi_drums(mid_path.read_bytes())
        chart_sha256 = local_library.digest(mid_path)
    elif chart_path is not None:
        raw_chart = chart_path.read_bytes()
        try:
            text = raw_chart.decode("utf-8-sig")
        except UnicodeDecodeError:
            text = raw_chart.decode("cp1252")
        drums = inspect_song.chart_drums(text)
        chart_sha256 = local_library.digest(chart_path)
    else:
        raise ValueError("notes.mid ou notes.chart ausente")

    has_pro_markers = bool(
        drums.get("tom_marker_count", 0) > 0 or drums.get("cymbal_marker_count", 0) > 0
    )
    ini_pro = inspect_song.truth(config.get("pro_drums"))
    patched_pro_flag = False
    if has_pro_markers and not ini_pro:
        raw_ini = ini_path.read_bytes()
        try:
            patched = recover_pilot.patched_config(raw_ini)
        except (UnicodeDecodeError, configparser.Error):
            text_ini = raw_ini.decode("cp1252").encode("utf-8")
            patched = recover_pilot.patched_config(text_ini)
        ini_path.write_bytes(patched)
        patched_pro_flag = True
        ini_pro = True

    return {
        "artist": artist,
        "title": title,
        "charter": config.get("charter", "").strip() or "Unknown",
        "pro_drums": bool(ini_pro and has_pro_markers),
        "has_pro_markers": has_pro_markers,
        "patched_pro_flag": patched_pro_flag,
        "drums": drums,
        "chart_sha256": chart_sha256,
        "audio_count": len(audio_files),
    }


def load_known_chart_hashes(csv_path: Path) -> set[str]:
    """Load chart SHA256 hashes from catalogo-instalado.csv if present."""
    if not csv_path.is_file():
        return set()
    with csv_path.open("r", encoding="utf-8", newline="") as handle:
        return {
            row["chart_sha256"].strip()
            for row in csv.DictReader(handle)
            if row.get("chart_sha256", "").strip()
        }


def install_candidate(
    candidate: dict[str, Any],
    *,
    dest_root: Path,
    work_root: Path,
    known_chart_hashes: set[str],
) -> dict[str, Any]:
    """Download, extract/convert, inspect, dedupe-check, and install one candidate."""
    cid = _safe_id(str(candidate["id"]))
    url = str(candidate["url"])
    referer = candidate.get("referer")
    cache_path = work_root / "cache" / f"{cid}.bin"
    cached = download_file(url, cache_path, referer=str(referer) if referer else None)

    with cached.open("rb") as handle:
        magic = handle.read(6)

    dest_root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=f"stage-{cid}-", dir=dest_root) as tmp:
        tmp_dir = Path(tmp)
        staging = tmp_dir / "song"
        source_format = ""
        if magic == b"SNGPKG":
            source_format = "sng"
            temp_zip = tmp_dir / "converted.zip"
            recover_pilot.sng_as_zip(cached, temp_zip)
            extract_runtime_zip(temp_zip, staging)
        elif magic.startswith(b"PK\x03\x04"):
            source_format = "zip"
            extract_runtime_zip(cached, staging)
        elif magic[:4] in STFS_MAGICS:
            source_format = "rb3con"
            onyx_exe = onyx_recovery.install(work_root)
            onyx_logs = work_root / "logs" / "onyx"
            onyx_logs.mkdir(parents=True, exist_ok=True)
            target_zip = tmp_dir / "clonehero.zip"
            onyx_recovery.build(
                onyx_exe,
                cached,
                tmp_dir / "projeto",
                target_zip,
                log_path=onyx_logs / f"{cid}.log",
            )
            extract_runtime_zip(target_zip, staging)
        else:
            raise ValueError(f"Formato de arquivo nao suportado (assinatura {magic!r})")

        info = inspect_and_prepare_folder(staging)
        chart_hash = str(info["chart_sha256"])
        if chart_hash in known_chart_hashes:
            raise DuplicateChartError(
                f"Chart ja instalado (sha256 {chart_hash[:12]}): {info['artist']} - {info['title']}"
            )

        folder_name = packages.safe_folder_name(str(info["artist"]), str(info["title"]), cid)
        destination = dest_root / folder_name
        if destination.exists():
            return {
                "status": "ja_existe",
                "id": cid,
                "source_format": source_format,
                "folder": folder_name,
                **info,
            }

        shutil.move(str(staging), str(destination))
        known_chart_hashes.add(chart_hash)
        return {
            "status": "instalada",
            "id": cid,
            "source_format": source_format,
            "folder": folder_name,
            **info,
        }


def install_batch(
    entries: list[dict[str, Any]],
    *,
    dest_root: Path,
    work_root: Path,
    known_chart_hashes: set[str],
) -> dict[str, Any]:
    results: list[dict[str, Any]] = []
    for entry in entries:
        label = str(entry.get("label", ""))
        candidates = entry.get("candidates") or []
        print(f"=== {label} ({len(candidates)} candidato(s)) ===", flush=True)
        attempts: list[dict[str, str]] = []
        outcome: dict[str, Any] | None = None
        for cand in candidates:
            cid = str(cand.get("id", "?"))
            try:
                res = install_candidate(
                    cand,
                    dest_root=dest_root,
                    work_root=work_root,
                    known_chart_hashes=known_chart_hashes,
                )
                outcome = {"label": label, **res, "tentativas_falhas": attempts}
                drums = res["drums"]
                print(
                    f"  OK [{res['status']}] {res['folder']} | fmt={res['source_format']} "
                    f"| pro={res['pro_drums']} | kicks={drums['kick_note_on_count']} "
                    f"| 2x={drums['expert_plus_kick_note_on_count']}",
                    flush=True,
                )
                break
            except DuplicateChartError as exc:
                outcome = {
                    "label": label,
                    "status": "duplicata_ignorada",
                    "id": cid,
                    "motivo": str(exc),
                    "tentativas_falhas": attempts,
                }
                print(f"  DUPLICATA IGNORADA: {exc}", flush=True)
                break
            except Exception as exc:
                msg = f"{type(exc).__name__}: {str(exc)[:300]}"
                attempts.append({"id": cid, "erro": msg})
                print(f"  FALHA ({cid}): {msg}", flush=True)
        if outcome is None:
            outcome = {
                "label": label,
                "status": "falhou",
                "tentativas_falhas": attempts,
            }
        results.append(outcome)

    counts: dict[str, int] = {}
    for item in results:
        status = str(item["status"])
        counts[status] = counts.get(status, 0) + 1
    return {"resumo": counts, "itens": results}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch-json", type=Path, required=True, help="JSON com lista de pedidos")
    parser.add_argument("--dest", type=Path, required=True, help="Pasta de destino em Songs")
    parser.add_argument("--work-dir", type=Path, required=True, help="Pasta local de cache/Onyx")
    parser.add_argument(
        "--catalog-csv",
        type=Path,
        default=Path("song-library/catalogo-instalado.csv"),
        help="CSV instalado para evitar duplicatas de chart",
    )
    parser.add_argument(
        "--report-out",
        type=Path,
        default=None,
        help="Arquivo JSON opcional para salvar o relatorio completo",
    )
    args = parser.parse_args(argv)
    entries = json.loads(args.batch_json.read_text(encoding="utf-8"))
    if not isinstance(entries, list):
        raise ValueError("batch-json deve conter uma lista de entradas")
    known = load_known_chart_hashes(args.catalog_csv)
    report = install_batch(
        entries,
        dest_root=args.dest,
        work_root=args.work_dir,
        known_chart_hashes=known,
    )
    text = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.report_out is not None:
        args.report_out.parent.mkdir(parents=True, exist_ok=True)
        args.report_out.write_text(text, encoding="utf-8", newline="\n")
    print(text, flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
