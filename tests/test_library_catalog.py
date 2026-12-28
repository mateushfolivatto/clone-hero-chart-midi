"""Tests for the versioned installed Clone Hero song catalog."""

from __future__ import annotations

import csv
import json
import struct
from pathlib import Path

from drumforge.library import catalog


def _write_song_chart(
    folder: Path,
    *,
    artist: str,
    title: str,
    album: str = "Test Album",
    charter: str = "Tester",
    song_length: int = 120000,
    pro_drums: str | None = None,
    cymbal: bool = False,
    kick_32: int = 0,
    five_lane: bool = False,
) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    ini_lines = [
        "[song]",
        f"artist = {artist}",
        f"name = {title}",
        f"album = {album}",
        f"charter = {charter}",
        f"song_length = {song_length}",
    ]
    if pro_drums is not None:
        ini_lines.append(f"pro_drums = {pro_drums}")
    (folder / "song.ini").write_text("\n".join(ini_lines) + "\n", encoding="utf-8")
    (folder / "song.ogg").write_bytes(b"fake-audio")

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
    (folder / "notes.chart").write_text(chart, encoding="utf-8")


def _vlq(value: int) -> bytes:
    out = [value & 0x7F]
    value >>= 7
    while value:
        out.append((value & 0x7F) | 0x80)
        value >>= 7
    return bytes(reversed(out))


def _write_song_midi(
    folder: Path,
    *,
    artist: str,
    title: str,
    tom_marker: bool = True,
    opt_2x: int = 2,
) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "song.ini").write_text(
        f"[song]\nartist = {artist}\nname = {title}\ncharter = MidiAuthor\nsong_length = 95000\n",
        encoding="utf-8",
    )
    (folder / "song.ogg").write_bytes(b"fake-midi-audio")

    conductor = b"\x00\xff\x51\x03\x07\xa1\x20\x00\xff\x2f\x00"
    track = bytearray(b"\x00\xff\x03\x0aPART DRUMS")
    for i in range(25):
        delta = 0 if i == 0 else 192
        track.extend(_vlq(delta) + bytes([0x90, 96, 100]))
        track.extend(_vlq(10) + bytes([0x80, 96, 0]))
    if tom_marker:
        track.extend(_vlq(10) + bytes([0x90, 110, 100]))
        track.extend(_vlq(10) + bytes([0x80, 110, 0]))
    for _ in range(opt_2x):
        track.extend(_vlq(10) + bytes([0x90, 95, 100]))
        track.extend(_vlq(10) + bytes([0x80, 95, 0]))
    track.extend(b"\x00\xff\x2f\x00")

    header = b"MThd" + struct.pack(">IHHH", 6, 1, 2, 480)
    data = (
        header
        + b"MTrk"
        + struct.pack(">I", len(conductor))
        + conductor
        + b"MTrk"
        + struct.pack(">I", len(track))
        + bytes(track)
    )
    (folder / "notes.mid").write_bytes(data)


def test_build_catalog_write_outputs_and_relative_paths(tmp_path: Path) -> None:
    songs = tmp_path / "Songs"
    _write_song_midi(songs / "Lote 01" / "Alpha - Track A", artist="Alpha", title="Track A")
    _write_song_chart(
        songs / "Lote 02" / "Beta - Track B",
        artist="Beta",
        title="Track B",
        pro_drums="False",
        cymbal=False,
    )
    _write_song_chart(
        songs / "Legado" / "Gamma - Five Lane",
        artist="Gamma",
        title="Five Lane",
        five_lane=True,
        pro_drums=None,
    )

    entries, summary = catalog.build_catalog(songs)
    assert [e.artista for e in entries] == ["Alpha", "Beta", "Gamma"]
    assert entries[0].pro_drums == "sim"
    assert entries[0].bumbos_base == 25
    assert entries[0].bumbos_2x_opcionais == 2
    assert entries[0].formato_chart == "mid"
    assert entries[0].pasta_grupo == "Lote 01"

    assert entries[1].pro_drums == "nao"
    assert entries[1].bumbos_base == 25
    assert entries[1].bumbos_2x_opcionais == 0
    assert entries[1].formato_chart == "chart"

    # Unparseable/5-lane chart must not crash catalog build.
    assert entries[2].pro_drums == "nao_verificado"
    assert entries[2].bumbos_base is None
    assert entries[2].bumbos_2x_opcionais is None

    assert summary["total_musicas"] == 3
    assert summary["artistas_unicos"] == 3
    assert summary["pro_drums"] == 1
    assert summary["drums_comuns"] == 1
    assert summary["pro_nao_verificado"] == 1
    assert summary["com_2x_kick_opcional"] == 1
    assert summary["duplicatas_chart"] == 0

    csv_path = tmp_path / "out" / "catalogo-instalado.csv"
    md_path = tmp_path / "out" / "MUSICAS.md"
    catalog.write_csv(csv_path, entries)
    catalog.write_markdown(md_path, entries, summary)

    csv_text = csv_path.read_text(encoding="utf-8")
    md_text = md_path.read_text(encoding="utf-8")
    assert str(tmp_path) not in csv_text
    assert str(tmp_path) not in md_text
    assert "catalogo-instalado.csv" in md_text

    rows = list(csv.DictReader(csv_text.splitlines()))
    assert len(rows) == 3
    assert rows[0]["duracao"] == "1:35"
    assert rows[0]["pasta_musica"] == "Lote 01/Alpha - Track A"


def test_summary_distinguishes_chart_duplicate_and_same_key_diff_chart(tmp_path: Path) -> None:
    songs = tmp_path / "Songs"
    _write_song_chart(songs / "A" / "Dup 1", artist="Band", title="Same", kick_32=0)
    _write_song_chart(songs / "B" / "Dup 2", artist="Band", title="Same", kick_32=0)
    _write_song_chart(songs / "C" / "Pair 1", artist="Band", title="Dual", kick_32=0)
    _write_song_chart(songs / "D" / "Pair 2", artist="Band", title="Dual", kick_32=5)

    _, summary = catalog.build_catalog(songs)
    assert summary["duplicatas_chart"] == 1
    assert len(summary["pares_mesmo_nome_chart_diferente"]) == 1
    pair = summary["pares_mesmo_nome_chart_diferente"][0]
    assert {item["bumbos_2x_opcionais"] for item in pair} == {0, 5}


def test_check_song_matches_installed_and_recipes(tmp_path: Path) -> None:
    songs = tmp_path / "Songs"
    _write_song_chart(
        songs / "Pedidos" / "Artist - Song",
        artist="Café & Co.",
        title="Everlong (2020 Remaster)",
    )
    entries, _ = catalog.build_catalog(songs)
    csv_path = tmp_path / "catalogo-instalado.csv"
    catalog.write_csv(csv_path, entries)

    index_dir = tmp_path / "recipes"
    index_dir.mkdir()
    (index_dir / "collection_02.json").write_text(
        json.dumps(
            {
                "drum_mode": "pro",
                "songs": [
                    {
                        "artist": "Cafe and Co",
                        "title": "Everlong",
                        "charter": "Harmonix",
                        "folder": "Cafe and Co - Everlong [abc12345]",
                    }
                ],
            }
        ),
        encoding="utf-8",
    )

    result = catalog.check_song(
        csv_path,
        artist="Cafe and Co",
        title="Everlong",
        index_dir=index_dir,
    )
    assert len(result["instaladas"]) == 1
    assert result["instaladas"][0]["correspondencia"] == "mesma_edicao"
    assert len(result["receitas"]) == 1
    assert result["receitas"][0]["correspondencia"] == "exata"
    assert result["receitas"][0]["origem"] == "collection_02"
