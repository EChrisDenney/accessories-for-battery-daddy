# Context for Claude

3D-printable accessories for the Battery Daddy battery organizer. The owner is Chris. Read `README.md` first, then `docs/coin-cell-sleeves.md` (the main design reference).

## Status (2026-12-08)
- **AA coin-cell sleeves (LR44, LR621, LR754) are DONE.** v2.6 geometry was printed and confirmed perfect. **Don't change the AA sizing.**
- **D coin-cell sleeves (CR1620, CR2032, CR2025) are DONE.** v2.8 (tube OD 32.968 mm, from the fit test) was printed and confirmed to work. **Don't change the D sizing.**
- **Cells added since** (CR2450 v2.9, CR2016 v2.10, LR41 and SR626 v2.11) reuse the AA or D tube, head and cap. CR1632, CR2430, LR1130 and SR920 were added in v2.13; CR1616 (D and C) and SR927 in v2.15. SR721 and CR1220 (D and C) in v2.16; v2.16 also added SR41, SR44 and SR621 as alternate names (same sizes as LR41, LR44, LR621). Since 2026-12-06 nothing is published without Chris's photos of the printed sleeve: the README cell table (written by `tools/makerworld_kit.py`, with a Common uses column for car keys and devices in `USES`) lists only cells whose `images/<CELL>/` has photos, and the kit skips a cell until they arrive. There's no Printed column any more. **Exception: CR2477 (v2.17, D) was published on 2026-12-15 before printing**, with the generic photos, at Chris's request (he's away until 2026-12-23). When he sends its photos, do the to-do in `docs/makerworld.md` section 6 (CR2477). MakerWorld status per cell: `docs/makerworld.md` section 4.

## When Chris names a new cell ("add a CR2477")
Do the whole thing with as few questions as possible, following `docs/makerworld.md` section 5:
1. Look up the max diameter × thickness (datasheet), pick the slot (AA if it fits, else D; Chris may also want AAA / C versions), add it to `presets`, `CELLS` (`tools/build_all.py`), and `ALT_NAMES` and `USES` (`tools/makerworld_kit.py`; look up which car keys use it). Bump the version, add change-log lines, update the `docs/coin-cell-sleeves.md` table (the README table is written by `makerworld_kit.py`).
2. Build on GitHub CI (branch + `gh workflow run`), download the artifact, then run `tools/bambu_export.py` and `tools/makerworld_kit.py` for the cell.
3. Don't ask whether he'll print it. Since 2026-12-02 Chris prints each new sleeve before it goes on MakerWorld: give him the plate (`tools/print_batch.py` merges every unprinted sleeve into one Bambu Studio project), and once he sends the photos (he drops them unnamed in `images/`), tell them apart by the cap label, file and resize them into `images/<CELL>/` and rerun the kit (`docs/makerworld.md` section 5 step 4). Then do the MakerWorld upload yourself in Chris's Chrome with the `mcp__claude-in-chrome__*` tools (he's signed in; no setup needed), following `docs/makerworld.md` section 5 step 6, then publish it yourself after a quick self-check (since 2026-12-04 Chris doesn't need to approve each one; publish anyway and tell him anything worth a second look). Fallback: hand him `claude_in_chrome_prompt.md` and the `attach/` folder.
4. When Chris says a profile is published, add its key to `ON_MAKERWORLD` in `tools/makerworld_kit.py` and the row to `docs/makerworld.md` section 4. Open a PR. Once its checks pass, merge it yourself (`gh pr merge --merge --delete-branch`), then tag the release from main (`git tag vX.Y && git push origin vX.Y`). Chris approved this as standing practice on 2026-11-29; don't ask.

## Working rules
- Chris prints on a Bambu X1C with AMS: white body (filament 1), blue label (filament 2).
- **Version every output file name** (`BatteryDaddy_CR2032_sleeve_v2.8.3mf`) and put the tube OD in the tube object name (`CR2032_tube_v2.8_OD32.97`). Bump the version on the first line of the `.scad` and add a change-log line there and in `docs/coin-cell-sleeves.md`. `tools/build_all.py` reads the version from line 1.
- **Tube walls must be 0.7 mm or more** or the slicer prints them oversized.
- **Friction = the radial gap between cartridge and tube** (AA 0.2145, D 0.229). To change the OD, move the tube ID, the cartridge, the head and the snap together.
- For MakerWorld uploads, `python3 tools/bambu_export.py` turns built plates into Bambu Studio `_bs.3mf` files. It needs Bambu Studio and access to the window server for the plate thumbnails (it hung in Claude's sandbox until Chris gave Claude more control on 2026-11-28; now it runs from Claude's shell). MakerWorld accepted the first CLI-made file (CR2450 v2.9, 2026-11-28), even with a blank designer ID.
- **Photo plates leave the tubes off** (Chris, 2026-12-07): he photographs new sleeves in tubes he already has for that slot and throws the extra parts away, so make his plate with `--no-tubes` (cartridges and caps only). Include tubes only for a new slot size or if he asks.
- `python3 tools/print_batch.py --dir build/ci-vX.Y/3mf --no-tubes` puts every sleeve without photos (or the keys given) into one arranged, sliced Bambu Studio project in `build/print_batch/`. The first batch (2026-12-02, 10 sleeves) fit on one X1C plate: about 4.5 h.
- Before saying a change is done, run `python3 tools/build_all.py`. It checks that every part is watertight, that the cartridge is a single body, and that the tube OD is right.
- **Every new cell gets photos in the same pattern** (see `images/README.md`): `images/<CELL>/<CELL>_in_case.jpg` and `<CELL>_cartridge.jpg`. Chris now prints every sleeve before publishing it (2026-12-02), so expect his two photos; until they arrive, `images/<CELL>/` stays empty and the kit skips the cell (no generic-photo fallback any more). When they arrive, resize them into its folder and rerun the kit, which builds the upload kit and adds the cell to the README table. Add the `_bs.3mf` with `tools/bambu_export.py`.
- Photos: see `images/README.md`. Resize new photos to 2000 px (about 0.6 MB) before committing; Chris's full-size originals live in `~/Pictures/Battery Daddy photos (originals)/`.
- Ask Chris before big design changes. He wants quick, concrete iterations with test pieces.

## Git / release
- `build/` is gitignored. Releases are built by `.github/workflows/build.yml` when a `v*` tag is pushed (e.g. `git tag v2.8 && git push --tags`).
- License split: designs are CC BY-SA 4.0 (`LICENSE`); `tools/*.py` are MIT (`tools/LICENSE`). Keep the Ontel trademark disclaimer in the README.

## AAA and C slots (v2.12)
- `slot_override = "AAA" | "C"` puts a preset cell in those slots. Build keys are `<CELL>_AAA` / `<CELL>_C` (`CELLS` in `tools/build_all.py`), so the files are `BatteryDaddy_CR2032_C_sleeve_v2.12.3mf`. Tube ODs come from Chris's fit tests (2026-12-01/02): **AAA 10.73** (5 notches; 10.93 too large) and **C 25.2** (perfect). **Don't change them.**
- AAA: LR621 (10) and SR626 (9), 1.8 mm back spine. LR41, LR754 and LR44 don't fit AAA (the size guard refuses them); CR2450 doesn't fit C.
- `tools/fit_test.py` makes bare fit-test tubes with rim notches, for any future slot (e.g. 9V).

## Ideas / backlog
- More cells: 9V-slot versions (9V slot not measured yet)
- Hollowing the D cartridges' thick back spines to save filament
- An orientation marker (arrow) on the cap or tube showing which way the cells tip out (from @louis.arseneau's remix)
- A new MakerWorld gallery cover: the case with every sleeve in it (Chris to photograph)
