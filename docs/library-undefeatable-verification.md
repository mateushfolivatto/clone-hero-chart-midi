# Undefeatable verification — 2026-12-28

The user requested executing the suggested prompt to download, inspect and compare
all obtainable native drum editions of **Undefeatable** (*Sonic Frontiers OST* —
SEGA SOUND TEAM / Tomoya Ohtani / Kellin Quinn), prioritizing **4-lane Pro Drums /
Expert** and **two pedals (Expert+ / 2x Kick)**, and freezing the winner as batch 54.

Batch 54 adds one verified four-lane **Pro Drums / Expert** chart: **`Hoph2o/Benimaru`**
(`encore_346877`). Default collection: **789 charts** (672 Pro, 117 ordinary), plus the
unchanged optional *Nightmare* alternate. `BACKLOG.md` `DCF-LIB-026` owns preparation
status. The [Windows guide](../song-library/UNDEFEATABLE.md) documents installation,
selective recovery, `Modifiers > 2x Kick` and the next-session prompt.

## Sources, comparison and pedal evidence

All **six** obtainable native sources succeeded on first download from their active
primary publications (no Encore `.sng` fallback required) and passed
`acquire_native(..., allow_standard=True)`. Every inspected chart contains real
four-lane **Pro Drums / Expert** markers and passed novelty checks against all 788
existing songs by `(artist, title)`, `file_id`, `archive_sha256` and chart SHA256.
RhythmVerse entry `7080670dd4e14d1da8c2779cba6de629` for `Hoph2o/Benimaru` pointed to
a stale Drive folder returning **HTTP 404**; Encore (`chartId 346877`,
`md5: 9b70a2dea3358586960e85b1a1b53756`) exposed the live folder and SNG mirror.

| Charter (`file_id`) | Format | `set_pro_drums` | Markers (MIDI `110/111/112` or `.chart`) | Base gems | Kicks (base + opt = total) | Lower diffs (`60–88`) | Audio (mean / max dB) | Status |
| --- | --- | --- | --- | ---: | ---: | ---: | --- | --- |
| **Hoph2o/Benimaru** (`encore_346877`) | Drive (`files`) | `false` (native) | 151 tom (`101/0/50`) | 2,276 | 827 + 275 = **1,102** (MIDI `95`) | 4,400 (EMHX) | `song.ogg` (-10.4 / 0.0), `crowd.ogg` (-69.1 / -5.8) | **selected (54)** |
| Equinox (`bd739dc2...`) | RV (`zip`) | `false` (native) | 154 tom (`83/22/49`) | 2,403 | 894 + 200 = 1,094 (MIDI `95`) | 0 (Expert only) | `song.ogg` (-11.8 / -1.1) | validated reserve |
| Underoath628 v2_ps (`63b61a55...`) | RV (`zip`) | `false` (native) | 146 tom (`72/61/13`) | 2,253 | 936 + 0 = 936 (`unverified`) | 4,080 (EMHX) | 5 stems: `drums` (-15.3 / -0.0), `guitar` (-17.6 / -0.6), `rhythm` (-18.3 / -3.9), `vocals` (-18.1 / -1.7), `song` (-46.3 / -0.0) | validated reserve |
| TheNathannator (`308c9a97...`) | Drive (`7z`) | `true` | 718 cymbal | 2,198 | 816 + 277 = 1,093 (`.chart 32`) | 0 (Expert only) | `song.ogg` (-10.3 / 0.0) | validated reserve |
| SunnieD_ (`1077ce21...`) | Drive (`files`) | `true` | 149 tom (`75/61/13`) | 2,135 | 821 + 266 = 1,087 (MIDI `95`) | 0 (Expert only) | `song.opus` (-10.4 / 0.0) | validated reserve |
| NotMawii (`encore_421775`) | Drive (`files`) | `true` | 643 cymbal | 1,852 | 528 + 524 = 1,052 (`.chart 32`) | 0 (Expert only) | `song.ogg` (-16.6 / -5.6) | validated reserve |

Detailed MIDI/size breakdown of the six inspected originals:
- `Hoph2o/Benimaru` (`PPQN = 480`, `notes.mid` `66,554` bytes, `prepared_bytes = 9,722,319`):
  notes `95–100` = `{95: 275, 96: 827, 97: 511, 98: 586, 99: 111, 100: 241}`;
  `song.ini` has `pro_drums = True`, `kit_type = 1`, `diff_drums = 5`, `diff_drums_real = 5`,
  `song_length = 267700`, `album = Sonic Frontiers OST`, `year = 2022`, `genre = Metal`.
- `Equinox` (`PPQN = 480`, `archive_bytes = 11,492,652`, `prepared_bytes = 11,579,897`):
  notes `95–100` = `{95: 200, 96: 894, 97: 507, 98: 567, 99: 170, 100: 265}`;
  `song.ini` spells `Tomaya Ohtani`.
- `Underoath628 v2_ps` (`PPQN = 480`, `archive_bytes = 22,632,488`, `prepared_bytes = 22,945,394`):
  notes `95–100` = `{95: 0, 96: 936, 97: 510, 98: 451, 99: 135, 100: 221}`;
  5 audio stems (`song.ogg` is quiet backing at -46.3 dB mean), 116–166 fewer total
  kicks than the five confirmed 2x charts.
- `TheNathannator` (`.chart`, `archive_bytes = 8,740,893`, `prepared_bytes = 8,893,340`).
- `SunnieD_` (`PPQN = 480`, `prepared_bytes = 4,744,533`):
  notes `95–100` = `{95: 266, 96: 821, 97: 510, 98: 490, 99: 100, 100: 214}`.
- `NotMawii` (`.chart`, `prepared_bytes = 8,364,543`, `video.mp4` excluded cleanly).

Why **`Hoph2o/Benimaru`** was selected:
1. Highest combined kicks with 2x (**1,102** = 827 base + 275 optional MIDI-95).
2. Native authored `pro_drums = True` matching catalog (`set_pro_drums: false` — zero INI patch).
3. Full **EMHX** difficulty coverage (`4,400` lower-difficulty notes across MIDI `60–88`).
4. Accurate `Tomoya Ohtani` artist metadata and healthy audio levels (`-10.4 dB` mean, `0.0 dB` max).

Key runner-up trade-offs:
- `Equinox` has the highest base Expert gem count (2,403) and uses all three tom lanes
  (`110/111/112` = 154 markers), but has 8 fewer total kicks (1,094), Expert-only notes,
  and a `"Tomaya"` typo in `song.ini`.
- `Underoath628 v2_ps` uniquely ships 5 audio stems (`drums.ogg`, `guitar.ogg`,
  `rhythm.ogg`, `vocals.ogg`, quiet `song.ogg`), yet has zero optional MIDI-95 kicks
  (936 total) and no verified full-2x claim, so two-pedal priority favors `Hoph2o/Benimaru`.

### Researched-only (not downloaded or converted)

Because six native Pro Drums editions (five with confirmed 2x Kick) were already
obtainable without Onyx, the three Rock Band 3 Xbox console packages and ParaDB entry
were left researched-only:
- `ThreeAreEss` RB3CON `2x` (`63c5e3f5c53cd2.51800218`, `3rs_Undefeatable_Frontiers_2x`)
- `ThreeAreEss` RB3CON `1x` (`63c5e3773930a2.69471749`, `3rs_Undefeatable_Frontiers_1x`)
- `Underoath628` RB3CON (`63b6159ebfa185.47616195`, catalog `pro_drums: 1`)
- ParaDB lookup `M4C0AF7` (`SEGA SOUND TEAM - Undefeatable`, `Underoath628`)

See [undefeatable.csv](../song-library/reports/undefeatable.csv).

## Verified artifacts and hashes

- Selected runtime totals: **5 files** (`9,722,319` bytes), **2 full FFmpeg audio decodes**
  (`song.ogg` and `crowd.ogg`, `267.7 s`), **2,276 base Expert gems**, **827 base kicks**,
  **275 optional Expert+ MIDI-95 kicks** (`1,102` with 2x enabled), **151 tom markers**.
- Recipe SHA256 (`src/drumforge/library/collection_54.json`):
  `287ecfa2cdb72353cafab7bd27f1855a46fbf46150429a2abbc36ac10a1d5b30`
- Collection index SHA256 (`src/drumforge/library/collection_index.json`):
  `b69fb16595048fff0611e8c234cd5d1c7d9c8f310be87719f29961e5c879bcfe`
- Verified ZIP (`MixDrumRock-lote-54.zip`): `9,628,348` bytes, 8 members,
  SHA256 `8667efddd7f5d7888b8724d8df9271eedd5d83148977de33ab6ba7a6ff21b3ee`.

## Fresh standalone verification

Exact copies of the final helpers, `collection_index.json` and `collection_54.json`
ran outside the checkout under `python3 -I -S` after verifying `drumforge`, `mido`,
`gdown` and `pytest` could not import. The CLI (`--restante --lote 54`) freshly
downloaded all five Drive assets, verified all 5 asset SHA256s/sizes, ZIP CRC, exact
member set (5 song files + 3 metadata files) and member SHA256s.

With `urllib.request.urlopen` and `recover_pilot.urlopen` blocked, a second CLI run
preserved all **11 output files** (identical size, SHA256 and `st_mtime_ns`). A
project-`.venv` pass ran `inspect_song(song_dir, require_pro=True)` on the freshly
recovered folder: both `crowd.ogg` and `song.ogg` decoded (`267.7 s`) and `drums`
matched `collection_54.json` identically. Temporary `/tmp/verify-undefeatable` was
removed afterward; media and archives remain outside Git.

Recommended free space: **1 GB** for batch 54 alone, **44 GB** for full batches
02–54 (`recommended_free_bytes = 43,189,069,374`, ~43.19 GB decimal).

## Preservation and limits

Baseline is `main` `689a6c1`. All prior recipes (`pilot_01.json`,
`collection_02.json`–`collection_53.json`, `nightmare_2x.json`), prior helpers
(`onyx_recovery.py`, `sevenzip.py`, `mega_recovery.py`, `additions.py`,
`complement.py`, `local_library.py`, `recover_linkin_park.py`,
`recover_selections.py`, `catalog.py`, `direct_install.py`),
`song-library/catalogo-instalado.csv`, `song-library/MUSICAS.md`,
`song-library/reports/cobertura.csv` and frozen audio studies remain unchanged.
`recover_pilot.py` changes only `COLLECTION_SHA256`. New Qobuz/playlist ID lists are
empty; `curated_charts` rises from 522 to 523 and `curated_by_theme["requests"]` from
8 to 9.

Native Windows/PowerShell execution, Clone Hero **Scan Songs**, perceived
synchronization, pedal playtests and syncing `song-library/catalogo-instalado.csv`
after installation await user action. No ML model was downloaded or run, and no
acoustic accuracy claim is made.
