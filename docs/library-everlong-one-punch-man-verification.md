# Everlong / One Punch Man verification — 2026-11-15

The user explicitly requested both songs for download after the catalog lookup.
Batch 52 adds Everlong by Foo Fighters and The Hero!! (Ikareru Kobushi ni Hi wo
Tsukero) by Jam Project, the first One Punch Man opening. Both are confirmed
four-lane Pro Drums / Expert. Default collection: 783 charts (666 Pro, 117 ordinary),
plus the unchanged optional Nightmare alternate. BACKLOG.md DCF-LIB-021 owns
preparation status. The [Windows guide](../song-library/EVERLONG-ONE-PUNCH-MAN.md)
includes installation, selective recovery and the next-session prompt.

## Sources, variants and pedal evidence

Public drum-filter searches returned ten Everlong RhythmVerse packages and five
Encore rows; the actual artist filter retains seven RV Foo Fighters packages.
JAM Project's RV search returned nine packages, seven for The Hero; Encore's
targeted search returned the original and a separately credited Nagy drum cover.
The unrelated Aries ONE PUNCH song and the cover are not selected as the original
anime recording. The Neversoft five-lane catalog source is excluded from the
four-lane target. Catalog metadata was researched; four original publications
were actually downloaded and inspected. No global discography claim is made.

| Original | Source format | Pro evidence | Base gems | Kicks | Optional |
| --- | --- | --- | ---: | ---: | ---: |
| Everlong — Harmonix, selected | SNG | Authored Pro + 27 tom markers | 2,436 | 571 | 0 |
| Everlong — Hoph2o, reserve | Public files | Pro + 43 tom markers | 2,449 | 571 | 0 |
| Everlong — ImPhanty, reserve | 7z | Pro + 477 cymbal markers | 2,423 | 571 | 0 |
| The Hero!! — Ghostbyob/GMP50, selected | ZIP | Authored Pro + 191 tom markers | 1,850 | 580 | 0 |

The selected Everlong is Encore 351037; The Hero is 441763. Both creator Drive
publications and the inspected reserves appear in the
[source report](../song-library/reports/everlong-one-punch-man.csv). The three
Everlong sources have the same kick count; this does not establish identical
timing, audio, accuracy or physical foot use. No optional MIDI-95/.chart-32 kicks
or verified full-2x edition claim was found. Both selected receipts explicitly
record unverified 2x. Pro Drums and kick density do not prove double-bass support;
no notes were invented and the modifier cannot synthesize absent attacks.

The selected runtime has 15 assets, nine full audio decodes, 4,286 base gems and
1,151 kicks. Original downloads total 23,139,662 bytes; runtime folders total
23,289,346 bytes. The delivery ZIP is 22,909,768 bytes, SHA256
`d815fb6ec6006a5376d0c64c185f505b4670247cebfdb63ef8e43407911b5ec2`.
The batch recipe SHA256 is
`09621079e52b9737c1cfb51c48d5a95644717dd1ec1a990b8cb7da5b90e876f9`;
the initial index SHA256 is
`11770e2472e11b3bcef81fc511e4c350d3e50aab7938f7b28be00ef415cd1027`.

Both selected sources retain MIDI/audio bytes and require no INI Pro flag patch.
Everlong's song.ini is restored deterministically from its SNG header. The Hero's
native ZIP assets remain unchanged. No Onyx conversion is required for this batch.
Unselected editions remain reserves, avoiding repeat installations of Everlong.

## Fresh standalone verification

Exact copies of the final helpers/index and collection_52.json run outside the
checkout under `python -I -S`. The child asserts that drumforge, Mido, gdown and
pytest cannot import. The actual `--restante --lote 52` CLI freshly downloads both
originals, restores SNG/ZIP and verifies all 15 asset hashes and ZIP CRC/member
hashes. No installer, network or integrity check is substituted. A separate
development process fully decodes the nine recovered audio assets and verifies
all stored drum statistics against the prepared recipes.

With HTTP blocked, a second CLI run preserves hashes, sizes and mtimes of all
18 outputs, including original caches and ZIP. The fresh ZIP has the same byte
count but SHA256 `50091e422e6aea476cd524bdcfb3708080ded5ab28585b69f855e38b1e939ad6`;
ZIP member timestamps can vary while native member bytes remain identical.
The recommendation is 1 GB free for this selective recovery; the full continuation
remains at 43 GB. Sources, media, ZIPs and private logs stay outside Git.

## Preservation and configured gates

Baseline is published main `e4275ab`. All previous song recipes, pilot, optional
Nightmare recipe/guide, helpers/Onyx fixes, Qobuz coverage/snapshot, selection
namespaces and frozen study inputs/profiles/results remain byte-identical.
The index appends batch 52 and updates all general/curated counts and byte totals;
requests-theme count rises from one to three. New Qobuz/playlist ID lists are
empty. `recover_pilot.py` changes only COLLECTION_SHA256. Novelty checks cover
artist/title, original package IDs and chart hashes against every old recipe.

Linux/Python 3.12.14 verification passes 178 existing core tests and 19 optional
DSP tests; locked sync/project check and all three diagnostic-script locks;
Ruff lint/format, strict mypy (53 files), CLI help/text+JSON doctor/inspect-midi
help, wheel/sdist build and distribution-member hygiene. Tests use the existing
generic recipe regressions; no implementation-mirroring test was added for this
metadata-only addition. No models were downloaded/trained/run, and no spectral
profile, threshold, transcription backend or game exporter changed.

Native Windows/PowerShell execution, Scan Songs, perceived synchronization and
pedal playtests await the user. Existing Windows console/Onyx timing reports stay
unresolved; Linux or native-container checks do not diagnose that earlier delay.
This preparation pass does not establish acoustic accuracy or game acceptance.
