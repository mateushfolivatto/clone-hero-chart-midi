# OBKATIEKAT / Kingslayer verification — 2026-12-28

The user requested all obtainable drum charts for **OBKATIEKAT** plus the original
**Bring Me The Horizon (ft. BABYMETAL) — *Kingslayer*** (since OBKATIEKAT's
*Kingslayer* cover has no public drum chart; Encore lists a guitar-only chart by
Sang Duta). The user also asked only for an availability lookup of *Undefeatable*
by SEGA SOUND TEAM, which was researched without downloading or adding it here.

Batch 53 adds five verified four-lane **Pro Drums / Expert** charts. Default
collection: **788 charts** (671 Pro, 117 ordinary), plus the unchanged optional
*Nightmare* alternate. `BACKLOG.md` `DCF-LIB-022` owns preparation status. The
[Windows guide](../song-library/OBKATIEKAT-KINGSLAYER.md) documents installation,
selective recovery, `Modifiers > 2x Kick` and the next-session prompt.

## Sources, comparison and pedal evidence

All six real public sources succeeded on first download from their primary creator
publications (no Encore `.sng` fallback required). Every catalog entry reported
`pro_drums = false`/`0`, yet every actual chart contained explicit Pro markers
(`.chart` cymbal flags `66–68` or MIDI tom markers `110–112`). `packages.py` added
only `pro_drums = True` to `song.ini` (`set_pro_drums: true`); notes and audio bytes
remained untouched. `highway.png` and `video.mp4`/`video.webm` in Drive folders were
omitted from runtime assets as intended.

| Original | Source format | Markers | Base gems | Kicks | Optional | Status |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Obkatiekat — BREAK (`Speeder`, `encore_606264`) | Drive (`files`) | 532 cymbal | 1,416 | 644 | 108 (`.chart 32`) | selected (53) |
| OBKATIEKAT — To the Hellfire (`Deltarak & NCV`, `4421c2bb...`) | Drive (`7z`) | 851 cymbal | 3,446 | 1,483 | 1,322 (`.chart 32`) | selected (53) |
| CottontailVA, Obkatiekat — A Match Into Water (Cover) (`Speeder`, `encore_447863`) | Drive (`files`) | 415 cymbal | 1,664 | 593 | 0 | selected (53) |
| Bao Feat Obkatiekat — Chu Chu Lovely (`Sang Duta & FbS-13`, `encore_416273`) | Drive (`files`) | 460 cymbal | 1,424 | 520 | 0 | selected (53) |
| Bring Me The Horizon ft. Babymetal — Kingslayer (`Mrluigibear` / `Gunnard Magnuson`, `77bd9194...`) | Drive (`zip`) | 22 tom | 1,478 | 507 | 57 (MIDI `95`) | selected (53) |
| Bring Me the Horizon (ft. BABYMETAL) — Kingslayer (`SunnieD_`, `1badaa9b...`) | Drive (`files`) | 5 tom | 1,371 | 479 | 59 (MIDI `95`) | validated reserve |

Why `Mrluigibear` (`77bd919418894f12ab8a7104ea82181d`) was selected over `SunnieD_`
(`1badaa9b0c144c9e897a683296298198`) for *Kingslayer*: both have confirmed MIDI-95
optional 2x kicks (57 vs 59) and Pro Drums, but `Mrluigibear` delivers a single-file
ZIP with **4 non-silent audio stems** (`drums.ogg` mean -13.4 dB, `guitar.ogg` -15.7 dB,
`bass.ogg` -16.1 dB, `vocals.ogg` -16.3 dB), **22 tom markers** (vs 5), **lower
difficulties** (2,618 note-ons across MIDI 60–88 vs 0), and higher Expert base counts
(1,478 gems / 507 base kicks vs 1,371 / 479). `SunnieD_` remains recorded as
`validated_reserve` in [obkatiekat-kingslayer.csv](../song-library/reports/obkatiekat-kingslayer.csv).

Selected runtime totals: **25 files**, **8 full FFmpeg audio decodes**, **9,428 base
Expert gems**, **3,747 base kicks** and **1,487 optional Expert+ kicks** (5,234 kicks
with 2x enabled). Original downloads total `54,846,588` bytes; prepared runtime
folders total `55,414,027` bytes. The verified ZIP size is `54,657,156` bytes,
SHA256 `66da0f36145c1fb3e68887fd33a0e1b92e5327a1638c79da1424e35debc6d475`.
Recipe SHA256: `c31606ca8dada0abf1ceb09b37fb1bcfcb857e314bd458f5d88ea93ea28c491f`.
Collection index SHA256: `8d2334f3268c87b2b8016b572f6bf112fe0f5252b370e926b7652dc28f6cf186`.

No Onyx conversion is required for this batch. Zero kicks were invented; *A Match
Into Water (Cover)* and *Chu Chu Lovely* keep `double_kick.status = "unverified"`.
All five songs passed novelty checks against the prior 783 songs by `(artist, title)`,
`file_id`, `archive_sha256` and chart SHA256.

## Fresh standalone verification

Exact copies of the final helpers, `collection_index.json` and `collection_53.json`
ran outside the checkout under `python3 -I -S` after confirming `drumforge`, `mido`,
`gdown` and `pytest` could not import. The CLI (`--restante --lote 53`) freshly
downloaded all five origins (using pinned portable 7-Zip for the `.7z` source, Drive
file fetches with `patched_config` for the three `files` sources, and direct ZIP
extraction for *Kingslayer*), verified all 25 asset SHA256 hashes, ZIP CRC, exact
member set and member SHA256s. A subsequent project-`.venv` pass ran `inspect_song`
on all five recovered folders: all 8 full audio decodes passed and drum statistics
matched `collection_53.json` identically.

With `urllib.request.urlopen` blocked, a second CLI run preserved all **44 output
files** (hashes, sizes and mtimes identical). Temporary `/tmp/verify-obkatiekat-kingslayer`
outputs were deleted afterward; media and archives stay outside Git. Recommended free
space: **1 GB** for batch 53 alone, **44 GB** for full batches 02–53
(`recommended_free_bytes = 43,159,902,417`).

## Preservation and limits

Baseline is `main` `2ee4a9b`. All prior recipes (`pilot_01.json`,
`collection_02.json`–`collection_52.json`, `nightmare_2x.json`), prior helpers
(`onyx_recovery.py`, `sevenzip.py`, `mega_recovery.py`, `additions.py`,
`complement.py`, `local_library.py`, `recover_linkin_park.py`,
`recover_selections.py`), `song-library/reports/cobertura.csv` and frozen audio
studies remain byte-identical. `recover_pilot.py` changes only `COLLECTION_SHA256`.
New Qobuz/playlist ID lists are empty; `curated_by_theme["requests"]` increases from
3 to 8.

Native Windows/PowerShell execution, Clone Hero Scan Songs, perceived synchronization
and pedal playtests await user testing. No ML model was downloaded or run, and no
acoustic accuracy claim is made.

## *Undefeatable* lookup (research-only)

Catalog metadata queries confirmed *Undefeatable* (SEGA SOUND TEAM / Tomoya Ohtani /
Kellin Quinn, *Sonic Frontiers*) exists on Encore (4 drum rows, all `has2xKick: true`:
`Hoph2o/Benimaru`, `SunnieD_`, `TheNathannator`, `NotMawii`), RhythmVerse (8 drum
packages including `ThreeAreEss`'s `3rs_Undefeatable_Frontiers_2x` and `Underoath628`)
and ParaDB (`M4C0AF7`). None of those packages were downloaded, inspected or added to
this batch.
