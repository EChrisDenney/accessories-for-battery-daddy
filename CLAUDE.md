# Context for Claude

3D-printable accessories for the Battery Daddy battery organizer. The owner is Chris. Read `README.md` first, then `docs/coin-cell-sleeves.md` (the main design reference).

## Status (2026-11-28)
- **AA coin-cell sleeves (LR44, LR621, LR754) are DONE.** v2.6 geometry was printed and confirmed perfect. **Don't change the AA sizing.**
- **D coin-cell sleeves (CR1620, CR2032, CR2025) are DONE.** v2.8 (tube OD 32.968 mm, from the fit test) was printed and confirmed to work. **Don't change the D sizing.**
- **CR2450 (D slot, 8 cells), v2.9:** added on request; same D tube, head and cap. Not printed yet. MakerWorld profile published 2026-11-28.
- **CR2016 (D slot, 17 cells), v2.10:** added as a popular size; same D tube, head and cap. Not printed yet. Released as v2.10; MakerWorld profile published 2026-11-29.
- **LR41 (AA slot, 8 cells) and SR626 / 377 (AA slot, 10 cells), v2.11:** added on request; same AA tube, head and cap. Not printed yet.

## When Chris names a new cell ("add a CR2477")
Do the whole thing with as few questions as possible, following `docs/makerworld.md` section 5:
1. Look up the max diameter × thickness (datasheet), pick the slot (AA if it fits, else D), add it to `presets`, `CELLS` (`tools/build_all.py`) and `ALT_NAMES` (`tools/makerworld_kit.py`). Bump the version, add change-log lines, update the README and docs tables.
2. Build on GitHub CI (branch + `gh workflow run`), download the artifact, then run `tools/bambu_export.py` and `tools/makerworld_kit.py` for the cell.
3. Don't ask whether he'll print it: assume he won't and has no photos, so the kit uses the generic photos. Hand him `build/makerworld/<CELL>/claude_in_chrome_prompt.md` for the MakerWorld upload, plus the `attach/` folder next to it (reveal it in Finder). Claude in Chrome can't read the Mac's disk or fetch build files from GitHub, so he drags those files into its chat.
4. Open a PR. Once its checks pass, merge it yourself (`gh pr merge --merge --delete-branch`), then tag the release from main (`git tag vX.Y && git push origin vX.Y`). Chris approved this as standing practice on 2026-11-29; don't ask.

## Working rules
- Chris prints on a Bambu X1C with AMS: white body (filament 1), blue label (filament 2).
- **Version every output file name** (`BatteryDaddy_CR2032_sleeve_v2.8.3mf`) and put the tube OD in the tube object name (`CR2032_tube_v2.8_OD32.97`). Bump the version on the first line of the `.scad` and add a change-log line there and in `docs/coin-cell-sleeves.md`. `tools/build_all.py` reads the version from line 1.
- **Tube walls must be 0.7 mm or more** or the slicer prints them oversized.
- **Friction = the radial gap between cartridge and tube** (AA 0.2145, D 0.229). To change the OD, move the tube ID, the cartridge, the head and the snap together.
- For MakerWorld uploads, `python3 tools/bambu_export.py` turns built plates into Bambu Studio `_bs.3mf` files. It needs Bambu Studio and access to the window server for the plate thumbnails (it hung in Claude's sandbox until Chris gave Claude more control on 2026-11-28; now it runs from Claude's shell). MakerWorld accepted the first CLI-made file (CR2450 v2.9, 2026-11-28), even with a blank designer ID.
- Before saying a change is done, run `python3 tools/build_all.py`. It checks that every part is watertight, that the cartridge is a single body, and that the tube OD is right.
- **Every new cell gets photos in the same pattern** (see `images/README.md`): `images/<CELL>/<CELL>_in_case.jpg` and `<CELL>_cartridge.jpg`. Assume Chris won't print a new cell and has no photos (his standing answer since 2026-11-29): use the two `images/generic/` photos for its README/MakerWorld listing and add it to the generic list in `images/README.md`. Only if he sends photos on his own, resize them into its folder and take it off that list. Add the `_bs.3mf` with `tools/bambu_export.py`.
- Photos: see `images/README.md`. Resize new photos to 2000 px (about 0.6 MB) before committing; Chris's full-size originals live in `~/Pictures/Battery Daddy photos (originals)/`.
- Ask Chris before big design changes. He wants quick, concrete iterations with test pieces.

## Git / release
- `build/` is gitignored. Releases are built by `.github/workflows/build.yml` when a `v*` tag is pushed (e.g. `git tag v2.8 && git push --tags`).
- License split: designs are CC BY-SA 4.0 (`LICENSE`); `tools/*.py` are MIT (`tools/LICENSE`). Keep the Ontel trademark disclaimer in the README.

## Ideas / backlog
- More cells: 9V-slot versions (9V slot not measured yet)
- Hollowing the D cartridges' thick back spines to save filament
