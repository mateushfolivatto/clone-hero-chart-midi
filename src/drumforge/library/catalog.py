"""Versioned, searchable catalog of locally installed Clone Hero songs."""

from __future__ import annotations

import argparse
import configparser
import csv
import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from drumforge.library import inspect_song, local_library

CSV_COLUMNS = [
    "artista",
    "titulo",
    "album",
    "charter",
    "duracao",
    "pro_drums",
    "bumbos_base",
    "bumbos_2x_opcionais",
    "formato_chart",
    "pasta_grupo",
    "pasta_musica",
    "chart_sha256",
]

_PRO_TRUE = {"true", "1", "yes"}
_PRO_FALSE = {"false", "0", "no"}
_DRIVE_PREFIX_RE = re.compile(r"^[A-Za-z]:[\\/]")


@dataclass(frozen=True)
class CatalogEntry:
    artista: str
    titulo: str
    album: str
    charter: str
    duracao_ms: int | None
    pro_drums: str
    bumbos_base: int | None
    bumbos_2x_opcionais: int | None
    formato_chart: str
    pasta_grupo: str
    pasta_musica: str
    chart_sha256: str


def format_duration(duration_ms: int | None) -> str:
    if duration_ms is None or duration_ms <= 0:
        return ""
    total_seconds = round(duration_ms / 1000)
    minutes, seconds = divmod(total_seconds, 60)
    return f"{minutes}:{seconds:02d}"


def _read_ini_safe(folder: Path) -> dict[str, str]:
    try:
        for child in folder.iterdir():
            if child.is_file() and child.name.casefold() == "song.ini":
                return local_library.metadata(child)
    except (OSError, ValueError, UnicodeError, configparser.Error):
        return {}
    return {}


def _find_chart_file(folder: Path) -> tuple[Path | None, str]:
    mid_path: Path | None = None
    chart_path: Path | None = None
    for child in folder.iterdir():
        if not child.is_file():
            continue
        lower = child.name.casefold()
        if lower == "notes.mid":
            mid_path = child
        elif lower == "notes.chart":
            chart_path = child
    if mid_path is not None:
        return mid_path, "mid"
    if chart_path is not None:
        return chart_path, "chart"
    return None, ""


def _read_chart_stats(chart_path: Path | None, fmt: str) -> dict[str, Any] | None:
    if chart_path is None:
        return None
    try:
        if fmt == "mid":
            return inspect_song.midi_drums(chart_path.read_bytes())
        if fmt == "chart":
            raw = chart_path.read_bytes()
            try:
                text = raw.decode("utf-8-sig")
            except UnicodeDecodeError:
                text = raw.decode("cp1252")
            return inspect_song.chart_drums(text)
    except (ValueError, OSError, EOFError, UnicodeError, ImportError, KeyError, IndexError):
        return None
    return None


def _ensure_relative_posix(relative: str) -> str:
    cleaned = relative.replace("\\", "/")
    if cleaned.startswith("/") or _DRIVE_PREFIX_RE.match(cleaned):
        raise ValueError(f"Caminho relativo invalido no catalogo: {relative!r}")
    return cleaned


def inspect_song_entry(song: local_library.Song) -> CatalogEntry:
    config = _read_ini_safe(song.folder)
    charter = config.get("charter", "").strip()
    ini_pro = config.get("pro_drums", "").strip().casefold()

    chart_path, fmt = _find_chart_file(song.folder)
    stats = _read_chart_stats(chart_path, fmt)

    has_pro_markers = bool(
        stats and (stats.get("tom_marker_count", 0) > 0 or stats.get("cymbal_marker_count", 0) > 0)
    )
    if ini_pro in _PRO_TRUE or (ini_pro not in _PRO_FALSE and has_pro_markers):
        pro_drums = "sim"
    elif ini_pro in _PRO_FALSE:
        pro_drums = "nao"
    else:
        pro_drums = "nao_verificado"

    bumbos_base: int | None = None
    bumbos_2x: int | None = None
    if stats is not None:
        bumbos_base = int(stats["kick_note_on_count"])
        bumbos_2x = int(stats["expert_plus_kick_note_on_count"])

    chart_sha = ""
    if song.fingerprint[0]:
        chart_sha = song.fingerprint[0][0]
    elif chart_path is not None:
        chart_sha = local_library.digest(chart_path)

    relative = _ensure_relative_posix(song.relative)
    parts = [p for p in relative.split("/") if p]
    pasta_grupo = parts[0] if len(parts) > 1 else "."

    return CatalogEntry(
        artista=song.artist.strip(),
        titulo=song.title.strip(),
        album=song.album.strip(),
        charter=charter,
        duracao_ms=song.duration_ms,
        pro_drums=pro_drums,
        bumbos_base=bumbos_base,
        bumbos_2x_opcionais=bumbos_2x,
        formato_chart=fmt,
        pasta_grupo=pasta_grupo,
        pasta_musica=relative,
        chart_sha256=chart_sha,
    )


def _summarize(entries: list[CatalogEntry], warnings_count: int) -> dict[str, Any]:
    artists = {local_library.normalized(e.artista) for e in entries if e.artista}
    by_group = dict(sorted(Counter(e.pasta_grupo for e in entries).items()))
    pro_count = sum(1 for e in entries if e.pro_drums == "sim")
    no_pro_count = sum(1 for e in entries if e.pro_drums == "nao")
    unverified_pro_count = sum(1 for e in entries if e.pro_drums == "nao_verificado")
    optional_2x_count = sum(
        1 for e in entries if e.bumbos_2x_opcionais is not None and e.bumbos_2x_opcionais > 0
    )

    by_chart: dict[str, list[CatalogEntry]] = defaultdict(list)
    by_key: dict[tuple[str, str], list[CatalogEntry]] = defaultdict(list)
    for entry in entries:
        if entry.chart_sha256:
            by_chart[entry.chart_sha256].append(entry)
        key = (local_library.normalized(entry.artista), local_library.normalized(entry.titulo))
        if all(key):
            by_key[key].append(entry)

    chart_duplicates = [
        [e.pasta_musica for e in group] for group in by_chart.values() if len(group) > 1
    ]
    same_key_diff_chart: list[list[dict[str, Any]]] = []
    for group in by_key.values():
        hashes = {e.chart_sha256 for e in group if e.chart_sha256}
        if len(group) > 1 and len(hashes) > 1:
            same_key_diff_chart.append(
                [
                    {
                        "artista": e.artista,
                        "titulo": e.titulo,
                        "charter": e.charter,
                        "duracao": format_duration(e.duracao_ms),
                        "bumbos_base": e.bumbos_base,
                        "bumbos_2x_opcionais": e.bumbos_2x_opcionais,
                        "pasta_musica": e.pasta_musica,
                    }
                    for e in group
                ]
            )
    same_key_diff_chart.sort(
        key=lambda grp: (
            local_library.normalized(grp[0]["artista"]),
            local_library.normalized(grp[0]["titulo"]),
        )
    )

    return {
        "total_musicas": len(entries),
        "artistas_unicos": len(artists),
        "pro_drums": pro_count,
        "drums_comuns": no_pro_count,
        "pro_nao_verificado": unverified_pro_count,
        "com_2x_kick_opcional": optional_2x_count,
        "duplicatas_chart": len(chart_duplicates),
        "duplicatas_chart_grupos": chart_duplicates,
        "pares_mesmo_nome_chart_diferente": same_key_diff_chart,
        "por_grupo": by_group,
        "avisos_scan": warnings_count,
    }


def build_catalog(songs_root: Path) -> tuple[list[CatalogEntry], dict[str, Any]]:
    songs, warnings = local_library.scan(songs_root, "Songs")
    entries = [inspect_song_entry(song) for song in songs]
    entries.sort(
        key=lambda e: (
            local_library.normalized(e.artista),
            local_library.normalized(e.titulo),
            e.pasta_musica.casefold(),
        )
    )
    return entries, _summarize(entries, len(warnings))


def write_csv(path: Path, entries: list[CatalogEntry]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_COLUMNS, lineterminator="\n")
        writer.writeheader()
        for entry in entries:
            writer.writerow(
                {
                    "artista": entry.artista,
                    "titulo": entry.titulo,
                    "album": entry.album,
                    "charter": entry.charter,
                    "duracao": format_duration(entry.duracao_ms),
                    "pro_drums": entry.pro_drums,
                    "bumbos_base": "" if entry.bumbos_base is None else str(entry.bumbos_base),
                    "bumbos_2x_opcionais": (
                        "" if entry.bumbos_2x_opcionais is None else str(entry.bumbos_2x_opcionais)
                    ),
                    "formato_chart": entry.formato_chart,
                    "pasta_grupo": entry.pasta_grupo,
                    "pasta_musica": _ensure_relative_posix(entry.pasta_musica),
                    "chart_sha256": entry.chart_sha256,
                }
            )


def _escape_md(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ").strip()


def write_markdown(path: Path, entries: list[CatalogEntry], summary: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines: list[str] = [
        "# Catálogo de músicas instaladas",
        "",
        "Lista pesquisável no GitHub: [catalogo-instalado.csv](catalogo-instalado.csv).",
        "Este arquivo registra apenas metadados relativos dentro de `Songs/` —",
        "nenhum caminho pessoal do PC ou arquivo de áudio/chart é versionado.",
        "",
        "## Resumo",
        "",
        f"- **Total de músicas instaladas:** {summary['total_musicas']}",
        f"- **Artistas únicos (normalizados):** {summary['artistas_unicos']}",
        f"- **Pro Drums confirmado:** {summary['pro_drums']}",
        f"- **Drums comuns / sem Pro:** {summary['drums_comuns']}",
        f"- **Pro não verificado:** {summary['pro_nao_verificado']}",
        f"- **Com bumbos 2x opcionais (Expert+):** {summary['com_2x_kick_opcional']}",
        f"- **Duplicatas de chart (mesmo hash):** {summary['duplicatas_chart']}",
        "",
        "## Pares com mesmo artista e título, mas charts diferentes",
        "",
    ]
    pairs = summary["pares_mesmo_nome_chart_diferente"]
    if not pairs:
        lines.append("Nenhum par encontrado.")
    else:
        lines.append(
            "Estes pares foram preservados por terem charts/charters distintos; "
            "escolha manualmente caso queira manter apenas uma edição:"
        )
        lines.append("")
        lines.append(
            "| Artista | Título | Charter | Duração | Bumbos base | 2x opcionais | Pasta |"
        )
        lines.append("| --- | --- | --- | --- | ---: | ---: | --- |")
        for group in pairs:
            for item in group:
                base = "" if item["bumbos_base"] is None else str(item["bumbos_base"])
                opt = (
                    "" if item["bumbos_2x_opcionais"] is None else str(item["bumbos_2x_opcionais"])
                )
                lines.append(
                    f"| {_escape_md(item['artista'])} "
                    f"| {_escape_md(item['titulo'])} "
                    f"| {_escape_md(item['charter'])} "
                    f"| {item['duracao']} "
                    f"| {base} "
                    f"| {opt} "
                    f"| `{_escape_md(item['pasta_musica'])}` |"
                )

    lines.extend(
        [
            "",
            "## Quantidade por pasta",
            "",
            "| Pasta | Músicas |",
            "| --- | ---: |",
        ]
    )
    for group_name, count in summary["por_grupo"].items():
        lines.append(f"| `{_escape_md(group_name)}` | {count} |")

    lines.extend(
        [
            "",
            "## Como consultar e atualizar",
            "",
            "Verificar se uma música já está instalada (ou em alguma receita do repositório):",
            "",
            "```text",
            (
                "uv --cache-dir .uv-cache run --locked python -m drumforge.library.catalog check "
                '--artist "Foo Fighters" --title "Everlong"'
            ),
            "```",
            "",
            "Atualizar o catálogo após adicionar músicas novas (ex.: em `Pedidos/`):",
            "",
            "```text",
            (
                "uv --cache-dir .uv-cache run --locked python -m drumforge.library.catalog sync "
                '--songs-dir "<PASTA_SONGS>"'
            ),
            "```",
            "",
            "Notas sobre **dois pedais**: notas opcionais de Expert+ (`bumbos_2x_opcionais > 0`) "
            "exigem ativar **Modifiers → 2x Kick** no Clone Hero. "
            "Um valor `0` não prova redução para um pedal, pois algumas edições gravam "
            "todos os bumbos como notas comuns.",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8", newline="\n")


def _load_recipe_entries(index_dir: Path) -> list[dict[str, str]]:
    recipes: list[dict[str, str]] = []
    manifest_paths: list[Path] = []
    pilot = index_dir / "pilot_01.json"
    if pilot.is_file():
        manifest_paths.append(pilot)
    manifest_paths.extend(sorted(index_dir.glob("collection_[0-9]*.json")))
    for manifest_path in manifest_paths:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        batch_label = "pilot_01" if manifest_path.name == "pilot_01.json" else manifest_path.stem
        for song in data.get("songs", []):
            recipes.append(
                {
                    "origem": batch_label,
                    "artista": str(song.get("artist", "")),
                    "titulo": str(song.get("title", "")),
                    "charter": str(song.get("charter", "")),
                    "drum_mode": str(song.get("drum_mode", data.get("drum_mode", "pro"))),
                    "folder": str(song.get("folder", "")),
                }
            )
    return recipes


def _match_kind(
    row_artist: str,
    row_title: str,
    *,
    norm_query: str,
    norm_artist: str,
    norm_title: str,
    ed_title: str,
) -> str | None:
    ra = local_library.normalized(row_artist)
    rt = local_library.normalized(row_title)
    re_title = local_library.edition_key(row_title)

    if norm_artist and norm_title:
        if ra == norm_artist and rt == norm_title:
            return "exata"
        if ra == norm_artist and ed_title and re_title == ed_title:
            return "mesma_edicao"
        if (norm_artist in ra or ra in norm_artist) and (
            norm_title in rt or (ed_title and ed_title in re_title)
        ):
            return "parcial"
        return None

    if norm_artist:
        if ra == norm_artist:
            return "exata"
        if norm_artist in ra:
            return "parcial"
        return None

    if norm_title:
        if rt == norm_title:
            return "exata"
        if ed_title and re_title == ed_title:
            return "mesma_edicao"
        if norm_title in rt or (ed_title and ed_title in re_title):
            return "parcial"
        return None

    if norm_query:
        combined = f"{ra} {rt}"
        if norm_query in ra or norm_query in rt or norm_query in combined:
            return "parcial"
    return None


def check_song(
    csv_path: Path,
    query: str = "",
    *,
    artist: str = "",
    title: str = "",
    index_dir: Path | None = None,
) -> dict[str, Any]:
    norm_query = local_library.normalized(query)
    norm_artist = local_library.normalized(artist)
    norm_title = local_library.normalized(title)
    ed_title = local_library.edition_key(title) if title else ""
    if not any((norm_query, norm_artist, norm_title)):
        raise ValueError("Informe --artist, --title ou um termo de busca")

    installed_matches: list[dict[str, str]] = []
    if csv_path.is_file():
        with csv_path.open("r", encoding="utf-8", newline="") as handle:
            for row in csv.DictReader(handle):
                kind = _match_kind(
                    row.get("artista", ""),
                    row.get("titulo", ""),
                    norm_query=norm_query,
                    norm_artist=norm_artist,
                    norm_title=norm_title,
                    ed_title=ed_title,
                )
                if kind is not None:
                    installed_matches.append({"correspondencia": kind, **row})

    recipe_matches: list[dict[str, str]] = []
    if index_dir is not None and index_dir.is_dir():
        for rec in _load_recipe_entries(index_dir):
            kind = _match_kind(
                rec["artista"],
                rec["titulo"],
                norm_query=norm_query,
                norm_artist=norm_artist,
                norm_title=norm_title,
                ed_title=ed_title,
            )
            if kind is not None:
                recipe_matches.append({"correspondencia": kind, **rec})

    rank = {"exata": 0, "mesma_edicao": 1, "parcial": 2}
    installed_matches.sort(key=lambda r: (rank[r["correspondencia"]], r.get("pasta_musica", "")))
    recipe_matches.sort(key=lambda r: (rank[r["correspondencia"]], r.get("origem", "")))
    return {
        "instaladas": installed_matches,
        "receitas": recipe_matches,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    sync_cmd = sub.add_parser("sync", help="Gera CSV e Markdown do catalogo instalado")
    sync_cmd.add_argument("--songs-dir", type=Path, required=True, help="Pasta Songs do Clone Hero")
    sync_cmd.add_argument(
        "--csv",
        type=Path,
        default=Path("song-library/catalogo-instalado.csv"),
        help="Arquivo CSV de saida",
    )
    sync_cmd.add_argument(
        "--md",
        type=Path,
        default=Path("song-library/MUSICAS.md"),
        help="Arquivo Markdown de resumo",
    )

    check_cmd = sub.add_parser("check", help="Consulta se uma musica ja existe")
    check_cmd.add_argument("query", nargs="?", default="", help="Texto livre de busca")
    check_cmd.add_argument("--artist", default="", help="Artista")
    check_cmd.add_argument("--title", default="", help="Titulo")
    check_cmd.add_argument(
        "--csv",
        type=Path,
        default=Path("song-library/catalogo-instalado.csv"),
        help="Arquivo CSV instalado",
    )
    check_cmd.add_argument(
        "--index-dir",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="Diretorio das receitas do repositorio",
    )

    args = parser.parse_args(argv)
    if args.command == "sync":
        entries, summary = build_catalog(args.songs_dir)
        write_csv(args.csv, entries)
        write_markdown(args.md, entries, summary)
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 0

    result = check_song(
        args.csv,
        args.query,
        artist=args.artist,
        title=args.title,
        index_dir=args.index_dir,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
