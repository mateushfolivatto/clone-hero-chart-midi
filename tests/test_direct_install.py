"""Tests for direct chart validation, deduplication, and installation."""

from __future__ import annotations

import zipfile
from pathlib import Path

import pytest

from drumforge.library import direct_install, local_library, packages


def _make_chart_zip(
    zip_path: Path,
    *,
    artist: str = "Test Band",
    title: str = "Test Song",
    pro_drums: str | None = None,
    cymbal: bool = True,
    kick_32: int = 3,
    five_lane: bool = False,
    ini_five_lane: bool = False,
    prefix: str = "nested/",
) -> Path:
    ini_lines = [
        "[song]",
        f"artist = {artist}",
        f"name = {title}",
        "charter = UnitTester",
    ]
    if pro_drums is not None:
        ini_lines.append(f"pro_drums = {pro_drums}")
    if ini_five_lane:
        ini_lines.append("five_lane_drums = True")

    events = [f"  {i * 192} = N 0 0" for i in range(25)]
    if cymbal:
        events.append("  0 = N 66 0")
    for i in range(kick_32):
        events.append(f"  {i * 192 + 96} = N 32 0")
    if five_lane:
        events.append("  0 = N 5 0")

    chart = (
        "[Song]\n{\n  Resolution = 192\n}\n"
        "[SyncTrack]\n{\n  0 = B 120000\n}\n"
        "[ExpertDrums]\n{\n" + "\n".join(events) + "\n}\n"
    )
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w") as archive:
        archive.writestr(f"{prefix}song.ini", "\n".join(ini_lines) + "\n")
        archive.writestr(f"{prefix}notes.chart", chart)
        archive.writestr(f"{prefix}song.ogg", b"OggS-fake-audio")
        archive.writestr(f"{prefix}unused.pdf", b"skip-me")
    return zip_path


def test_install_zip_patches_pro_flag_and_counts_2x_kicks(tmp_path: Path) -> None:
    work = tmp_path / "work"
    dest = tmp_path / "Pedidos"
    cached = _make_chart_zip(
        work / "cache" / "cand1.bin",
        artist="Judas",
        title="Pain",
        pro_drums=None,
        cymbal=True,
        kick_32=4,
    )
    assert cached.is_file()
    known: set[str] = set()
    result = direct_install.install_candidate(
        {"id": "cand1", "url": "https://example.invalid/unused.zip"},
        dest_root=dest,
        work_root=work,
        known_chart_hashes=known,
    )
    assert result["status"] == "instalada"
    assert result["pro_drums"] is True
    assert result["patched_pro_flag"] is True
    assert result["drums"]["kick_note_on_count"] == 25
    assert result["drums"]["expert_plus_kick_note_on_count"] == 4
    installed_dir = dest / result["folder"]
    assert installed_dir.is_dir()
    assert not (installed_dir / "unused.pdf").exists()
    assert (installed_dir / "song.ini").is_file()
    assert (installed_dir / "notes.chart").is_file()
    assert (installed_dir / "song.ogg").is_file()
    cfg = local_library.metadata(installed_dir / "song.ini")
    assert cfg["pro_drums"] == "True"
    assert result["chart_sha256"] in known


@pytest.mark.parametrize(
    ("five_lane_note", "ini_five_lane"),
    [(True, False), (False, True)],
)
def test_rejects_five_lane_charts_without_leaving_output(
    tmp_path: Path,
    five_lane_note: bool,
    ini_five_lane: bool,
) -> None:
    work = tmp_path / "work"
    dest = tmp_path / "Pedidos"
    _make_chart_zip(
        work / "cache" / "five.bin",
        five_lane=five_lane_note,
        ini_five_lane=ini_five_lane,
    )
    with pytest.raises(ValueError, match="(?i)five-lane|cinco pistas"):
        direct_install.install_candidate(
            {"id": "five", "url": "https://example.invalid/five.zip"},
            dest_root=dest,
            work_root=work,
            known_chart_hashes=set(),
        )
    assert not list(dest.iterdir())


def test_skips_duplicate_chart_sha256(tmp_path: Path) -> None:
    work = tmp_path / "work"
    dest = tmp_path / "Pedidos"
    zip_path = _make_chart_zip(work / "cache" / "dup.bin")
    with zipfile.ZipFile(zip_path) as archive:
        chart_bytes = archive.read("nested/notes.chart")
    tmp_chart = tmp_path / "ref.chart"
    tmp_chart.write_bytes(chart_bytes)
    known = {local_library.digest(tmp_chart)}

    with pytest.raises(direct_install.DuplicateChartError):
        direct_install.install_candidate(
            {"id": "dup", "url": "https://example.invalid/dup.zip"},
            dest_root=dest,
            work_root=work,
            known_chart_hashes=known,
        )
    assert not list(dest.iterdir())


def test_batch_falls_back_when_primary_is_five_lane(tmp_path: Path) -> None:
    work = tmp_path / "work"
    dest = tmp_path / "Pedidos"
    _make_chart_zip(work / "cache" / "bad1.bin", five_lane=True)
    _make_chart_zip(work / "cache" / "good2.bin", five_lane=False, kick_32=2)

    report = direct_install.install_batch(
        [
            {
                "label": "Test Band - Test Song",
                "candidates": [
                    {"id": "bad1", "url": "https://example.invalid/bad1.zip"},
                    {"id": "good2", "url": "https://example.invalid/good2.zip"},
                ],
            }
        ],
        dest_root=dest,
        work_root=work,
        known_chart_hashes=set(),
    )
    assert report["resumo"] == {"instalada": 1}
    item = report["itens"][0]
    assert item["id"] == "good2"
    assert len(item["tentativas_falhas"]) == 1
    assert (dest / item["folder"]).is_dir()


def test_refuses_to_overwrite_existing_destination(tmp_path: Path) -> None:
    work = tmp_path / "work"
    dest = tmp_path / "Pedidos"
    _make_chart_zip(work / "cache" / "exist1.bin", artist="Band", title="Track")
    existing = dest / packages.safe_folder_name("Band", "Track", "exist1")
    existing.mkdir(parents=True)
    sentinel = existing / "keep.txt"
    sentinel.write_text("original", encoding="utf-8")

    result = direct_install.install_candidate(
        {"id": "exist1", "url": "https://example.invalid/exist1.zip"},
        dest_root=dest,
        work_root=work,
        known_chart_hashes=set(),
    )
    assert result["status"] == "ja_existe"
    assert sentinel.read_text(encoding="utf-8") == "original"
