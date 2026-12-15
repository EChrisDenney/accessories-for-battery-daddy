# Coin-cell sleeves: family overview (v2.16)

Source: [`coin-cell-sleeve/battery_daddy_coin_sleeve.scad`](../coin-cell-sleeve/battery_daddy_coin_sleeve.scad), one parametric model for every cell. Set `cell = "LR44" | "LR621" | "LR754" | "CR1620" | "CR2032" | "CR2025" | "CR2450" | "CR2016" | "LR41" | "SR626" | "CR1632" | "CR2430" | "LR1130" | "SR920" | "CR1616" | "SR927" | "SR721" | "CR1220" | "CR2477"`. The cell count is worked out automatically from the target height; `n_override` forces a count. The design history of the earlier LR44-only model is in [`history/`](history/).

**Print everything at 100%.** Files are named with their version, and tube objects carry their outside diameter in the name (e.g. `CR1620_tube_v2.10_OD32.97`).

**Status (2026-12-07):**
- **AA sleeves are DONE** (v2.6): LR44, LR621 and LR754 are printed and confirmed to fit perfectly.
- **AAA and C fit tests** (v2.12): bare tubes with 1–6 rim notches. C: 24.8 / **25.2** / 25.6 / 26.0, and 25.2 was perfect. AAA: 9.93 / 10.13 / 10.33 / 10.53 / **10.73** / 10.93; 10.53 was very good, 10.73 perfect and 10.93 too large.
- **D fit test:** of the test cups at 33.37 / 33.17 / 32.97 / 32.77 OD, **32.97 was perfect**. The Battery Daddy D slots seem to taper, narrower at the bottom.
- **D sleeves are DONE** (v2.8): CR1620, CR2032 and CR2025 use a 32.968 OD tube; all three are printed and confirmed to work.
- **Cells added later** (CR2450, CR2016, LR41, SR626, CR1632, CR2430, LR1130, SR920, CR1616, SR927, SR721, CR1220, CR2477 and any new ones) reuse the proven AA or D tube, head and cap (the AAA and C sleeves use the same design with fit-tested tubes); only the pockets are new. Since 2026-12-06 every sleeve is printed before it is published (except CR2477, which Chris will print after 2026-12-23), and the README cell table lists a sleeve only once `images/<CELL>/` has its photos.

## Lessons
- **Keep tube walls at 0.7 mm or more** (0.4 nozzle). A 0.708 wall prints true; 0.60 printed as about 0.80 and grew the OD by about 0.17.
- **Friction is set by the radial gap between cartridge and tube** (0.2145 AA / 0.229 D). To change the OD, move the ID and the cartridge together.
- The printer (Bambu X1C) runs about 0.03 mm under on the OD when the wall is printable.
- Give every file a version in its name, so an old download can't be mistaken for a new one.
- The Battery Daddy slots vary from slot to slot and may taper. Settle the OD with full-depth test cups, stepping 0.2 mm at a time.
- **Small cap labels: 3.0 mm letters are the floor.** The LR1130's four-digit "1130" on the 14.9 mm AA cap (3.0 mm, v2.13) printed readable, but the "1"s came out heavy and blobby at that size. For the next long label on an AA or AAA cap, use a shorter name if the cell has a common one (e.g. "AG10"), or try a narrower font or wider letter spacing, rather than going below 3.0 mm. The LR1130 itself stays as printed (Chris, 2026-12-06).

## Design principles
- A pocketed cartridge slides out of a closed-bottom tube. One cell per pocket, with 1.2 mm shelves between them so cells never touch.
- The shelves are trimmed at the front, about 17% of the cell diameter past the cell centre. The back spine is solid, with no push slot: cells tip out by gravity.
- **The walls never go past the cell's widest point.** The front half of every cell is exposed.
- **Bottom disc:** full cartridge diameter and 1.8 mm thick, with a 0.5 mm lead-in chamfer. Don't shrink its diameter.
- Snap-on cap: the cartridge head (core_r + 0.4) rests on the tube rim and has a groove; the cap's slotted skirt has a bead with 0.15 mm interference.
- Stacked label in a second color on the cap, printed face-down.
- The cartridge prints lying on its back. The tube prints upright.
- **Assembly height = battery height** (AA about 50.5, D about 61.5, minus 0.2), so the cartridge can't slide out when the case is inverted.

## Final fits
| | AA (v2.6, proven) | AAA (v2.12, tube fit-tested) | C (v2.12, tube fit-tested) | D (v2.8, proven) |
|---|---|---|---|---|
| Tube OD (model) | 14.23 (prints about 14.20) | 10.73 | 25.2 | 32.968 |
| Tube ID | 12.814 | 9.314 | 23.39 | 31.158 |
| Tube wall | 0.708 | 0.708 | 0.905 | 0.905 |
| Cartridge body dia | 12.385 | 8.885 | 22.932 | 30.70 |
| Cartridge-to-tube gap | 0.2145 radial | 0.2145 radial | 0.229 radial | 0.229 radial |
| Head dia / on rim | 13.185 / 0.185 | 9.685 / 0.186 | 23.732 / 0.171 | 31.50 / 0.171 |
| Cap OD | 14.9 | 10.9 | 26.2 | 34.2 |

## Cells
| Cell | Size (dia × thick, max) | Slot | Cells | Total height | Label | Back spine |
|---|---|---|---|---|---|---|
| LR44 / AG13 / SR44 / 357 | 11.6 × 5.4 | AA | 6 | 50.3 mm | LR / 44, 5.0 mm | 0.74 (e = 0.5, walls to 72°) |
| LR621 / AG1 / SR621 / 364 | 6.8 × 2.15 | AA | 11 | 50.3 mm | LR / 621, 3.9 mm | 5.3 |
| LR754 / AG5 / 393 | 7.9 × 5.4 | AA | 6 | 50.3 mm | LR / 754, 4.1 mm | 4.2 |
| CR1620 | 16.0 × 2.0 | D | 15 | 61.3 mm | CR / 1620, 7.2 mm | 14.4 |
| CR2032 | 20.0 × 3.2 | D | 11 | 61.3 mm | CR / 2032, 7.2 mm | 10.4 |
| CR2025 | 20.0 × 2.5 | D | 13 | 61.3 mm | CR / 2025, 7.2 mm | 10.4 |
| CR2450 | 24.5 × 5.0 | D | 8 | 61.3 mm | CR / 2450, 7.2 mm | 5.9 |
| CR2016 | 20.0 × 1.6 | D | 17 | 61.3 mm | CR / 2016, 7.2 mm | 10.4 |
| LR41 / AG3 / SR41 / 392 | 7.9 × 3.6 | AA | 8 | 50.3 mm | LR / 41, 5.0 mm | 4.2 |
| SR626 / 377 / AG4 | 6.8 × 2.6 | AA | 10 | 50.3 mm | SR / 626, 3.9 mm | 5.3 |
| LR621 / AG1 / SR621 / 364 | 6.8 × 2.15 | AAA | 10 | 44.3 mm | LR / 621, 2.9 mm | 1.8 |
| SR626 / 377 / AG4 | 6.8 × 2.6 | AAA | 9 | 44.3 mm | SR / 626, 2.9 mm | 1.8 |
| CR1620 | 16.0 × 2.0 | C | 12 | 49.8 mm | CR / 1620, 5.5 mm | 6.6 |
| CR2016 | 20.0 × 1.6 | C | 13 | 49.8 mm | CR / 2016, 5.5 mm | 2.6 |
| CR2025 | 20.0 × 2.5 | C | 10 | 49.8 mm | CR / 2025, 5.5 mm | 2.6 |
| CR2032 | 20.0 × 3.2 | C | 9 | 49.8 mm | CR / 2032, 5.5 mm | 2.6 |
| CR1632 | 16.0 × 3.2 | D | 11 | 61.3 mm | CR / 1632, 7.2 mm | 14.4 |
| CR1632 | 16.0 × 3.2 | C | 9 | 49.8 mm | CR / 1632, 5.5 mm | 6.6 |
| CR2430 | 24.5 × 3.0 | D | 11 | 61.3 mm | CR / 2430, 7.2 mm | 5.9 |
| LR1130 / AG10 / 389 | 11.6 × 3.1 | AA | 9 | 50.3 mm | LR / 1130, 3.0 mm | 0.74 (LR44 layout: e = 0.5, walls to 72°) |
| SR920 / 371 / AG6 | 9.5 × 2.1 | AA | 11 | 50.3 mm | SR / 920, 3.9 mm | 2.6 |
| CR1616 | 16.0 × 1.6 | D | 17 | 61.3 mm | CR / 1616, 7.2 mm | 14.4 |
| CR1616 | 16.0 × 1.6 | C | 13 | 49.8 mm | CR / 1616, 5.5 mm | 6.6 |
| SR927 / 395 / 399 | 9.5 × 2.75 | AA | 10 | 50.3 mm | SR / 927, 3.9 mm | 2.6 |
| SR721 / 362 / AG11 | 7.9 × 2.15 | AA | 11 | 50.3 mm | SR / 721, 3.9 mm | 4.2 |
| CR1220 | 12.5 × 2.0 | D | 15 | 61.3 mm | CR / 1220, 7.2 mm | 17.9 |
| CR1220 | 12.5 × 2.0 | C | 12 | 49.8 mm | CR / 1220, 5.5 mm | 10.1 |
| CR2477 | 24.5 × 7.7 | D | 5 | 61.3 mm | CR / 2477, 7.2 mm | 5.9 |

## Change log
- **v2.17:** Added CR2477 (D, 5 cells), the thick 1000 mAh version of the 24 mm coin cell, on request from a MakerWorld user. It is too wide for the C slot, like the CR2450. The existing sleeves are unchanged. Not printed yet.
- **v2.16:** Added SR721 / 362 / AG11 (AA, 11 cells), a common watch cell, and CR1220 (D, 15; C, 12), for small remotes, monitors and LED lights; it is too wide for the AA slot. SR41, SR44 and SR621 (the silver-oxide cells sized like LR41, LR44 and LR621, which those sleeves already hold) are now listed as alternate names. The existing sleeves are unchanged.
- **v2.15:** Added CR1616 (D, 17 cells; C, 13), for many 2005–2017 Honda and Acura keys, and SR927 / 395 / 399 (AA, 10), a common watch cell. The existing sleeves are unchanged.
- **v2.14:** Customizer cleanup, for MakerWorld's Customize button: the cell, slot and part are dropdowns (cells in code order), the cell count is a slider, and the internal dimensions and fit-test settings are hidden. Cell tables and print profiles now list cells in code order (button cells, then coin cells). STL zip renamed with its version. No geometry changes.
- **v2.13:** Added CR1632 (D, 11 cells; C, 9), CR2430 (D, 11), LR1130 / AG10 (AA, 9) and SR920 / 371 (AA, 11). LR1130 is as wide as the LR44 (11.6 mm), which would leave only a 0.49 mm back spine, so every 11.6 mm cell in the AA slot now uses the LR44's proven layout (cell 0.5 mm off centre, side walls to 72°, 0.74 mm spine). The LR44 itself and the other existing sleeves are unchanged.
- **v2.12:** AAA and C slots (`slot_override = "AAA"` / `"C"`), with fit-tested tubes: AAA OD 10.73 (wall 0.708, gap 0.2145, like AA) and C OD 25.2 (wall 0.905, gap 0.229, like D). New sleeves: LR621 and SR626 in AAA; CR1620, CR2016, CR2025 and CR2032 in C (build keys `<CELL>_AAA` / `<CELL>_C`). Labels scale with the smaller caps. `part = "fit_tube"` makes bare fit-test tubes (`tube_od_delta`, `fit_notches`); `tools/fit_test.py` puts them on one plate. A size guard refuses any cell that would leave less than 1.0 mm of back spine. AA and D sleeves unchanged.
- **v2.11:** Added LR41 and SR626 / 377 (AA slot, 8 and 10 cells). The existing sleeves are unchanged.
- **v2.10:** Added CR2016 (D slot, 17 cells). The existing sleeves are unchanged.
- **v2.9:** Added CR2450 (D slot, 8 cells). The existing sleeves are unchanged. A full D sleeve was printed and fits.
- **v2.8:** The D tube OD went from 33.568 to 32.968 (fit-tested). The D tube ID, cartridge, head and snap moved in by 0.30 mm radius together; the wall (0.905) and the friction gap (0.229) are unchanged. The AA sleeves are unchanged, which was checked against the v2.6 meshes.
- **D fit test:** four test cups at 0.2 mm OD steps; 32.97 fit.
- **v2.7:** Added CR2032 and CR2025 (D slot).
- **v2.6:** The AA wall is back to 0.708 mm. The AA tube ID and the cartridge moved in by 0.1075 mm radius. This is the final AA version.
- **v2.5:** The AA OD went to 14.23 by thinning the wall to 0.60. This failed: it printed at about 0.8.
- **v2.4:** The tube fit is built in (no slicer scaling). Total height went to 50.3 (AA) / 61.3 (D).
- **v2.3:** The bottom disc is back to the full diameter, keeping 1.8 mm thickness and the chamfer.
- **v2.2:** The bottom disc went to 1.8 mm with a chamfer. The AA tube floor went to 0.6. The cartridge is one solid.
- **v2.1:** The LR621, LR754 and CR1620 side walls are cut back to the cell centre.
- **v2.0:** First generic model.

## Sources for cell dimensions
- Ansmann coin-cell datasheet: LR621 6.8 × 2.1, LR754 7.9 × 5.4, LR44 11.6 × 5.4
- Conrad/Voltcraft LR621 datasheet: maximum 6.8 × 2.15
- Farnell CR1620 datasheet: 15.7 to 16.0 dia × 1.8 to 2.0
- CR2032 / CR2025: standard 20 × 3.2 / 20 × 2.5
- CR2450: standard 24.5 × 5.0 maximum
- CR2016: standard 20.0 × 1.6 maximum (Energizer and Panasonic datasheets: 19.8–20.0 dia, 1.45–1.6 thick)
- LR41 / 392 / AG3: IEC 7.9 × 3.6 maximum (Energizer 392/384 datasheet: 7.75–7.90 dia, 3.40–3.60 thick)
- SR626 / 377 / AG4: IEC 6.8 × 2.6 maximum (Energizer 377/376 datasheet: 6.65–6.80 dia, 2.45–2.60 thick)
- CR1632: standard 16.0 × 3.2 maximum
- CR2430: standard 24.5 × 3.0 maximum
- CR2477: 24.5 × 7.7 maximum (Panasonic and Sony datasheets)
- LR1130 / AG10 / 389: 11.6 × 3.05 nominal (cross-reference charts list 3.0–3.1); modelled at 3.1
- CR1616: standard 16.0 × 1.6 maximum
- SR927 / 395 / 399 / AG7: IEC 9.5 × 2.73 maximum (charts list 2.6–2.7); modelled at 2.75
- SR721 / 362 / AG11 (SR58): IEC 7.9 × 2.1 (Renata 362 datasheet); modelled at 2.15, like LR621
- CR1220: standard 12.5 × 2.0 maximum (too wide for the AA slot, whose limit is the 11.6 mm LR44)
- SR920 / 371 / AG6: 9.5 × 2.05 (Maxell and Murata cross-reference charts; some list 2.10); modelled at 2.10

## Output files
`tools/build_all.py` (and the release workflow) produces:
- `BatteryDaddy_<CELL>_sleeve_v<X.Y>.3mf`: one Bambu plate per cell, with cartridge, tube and cap. The cap body uses filament 1 and the text uses filament 2.
- `stl/<CELL>_{core,tube,cap_body,cap_text}.stl`: plain STLs in print orientation.

`tools/bambu_export.py` (local Mac with Bambu Studio, not CI) then runs the Bambu Studio command line on each plate and writes `BatteryDaddy_<CELL>_sleeve_v<X.Y>_bs.3mf`, sliced with X1C 0.4 / 0.20mm Standard / Bambu PLA Matte white + blue. MakerWorld needs this version. The profiles come from the installed Bambu Studio, with the `inherits` chain merged by the script, because the command line doesn't resolve parent filament profiles itself. MakerWorld accepted the first file made this way (CR2450 v2.9, 2026-11-28).

## Ideas
- More cells: 9V-slot versions; hearing-aid sizes 312, 13 and 675 (same sizes as LR41, LR754 and LR44, so label-only variants)
- Hollowing the thick back spine of the D cartridges to save filament
