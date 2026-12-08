# Accessories for Battery Daddy

3D-printable accessories for the **Battery Daddy** battery organizer case. The first one is a coin-cell sleeve: a "sleeve of cookies" that holds button and coin cells and drops into an AA, AAA, C or D slot.

![Battery Daddy case with LR44, LR621 and LR754 sleeves in the AA slots and CR1620, CR2032 and CR2025 sleeves in the D slots](images/all_sleeves_in_case.jpg)

> Battery Daddy is a trademark of Ontel Products Corporation. This is an independent project. It is not affiliated with, sponsored by or endorsed by Ontel.

## Coin-cell sleeves

Each sleeve has three parts:

- A **tube** that fits the case slot.
- A **cartridge** that slides into the tube. Each cell sits in its own pocket, and shelves keep the cells from touching.
- A snap-on **cap** with the cell name in a second color, so you can read it through the clear lid.

![CR2032 sleeve: tube, cartridge and snap-on cap](images/CR2032_sleeve.png)

![CR2032 cartridge pulled out of its tube](images/CR2032/CR2032_cartridge.jpg)

Photos of every printed sleeve, in the case and taken apart, are in [`images/`](images/).

To use it, pull the sleeve out, tip out one cell and put it all back.

<!-- cell-table: made by tools/makerworld_kit.py -->
| Cell | Also sold as | Slot: cells per sleeve | Common uses |
|---|---|---|---|
| LR41 | AG3, SR41, 392, 384, 192 | AA: 8 | Thermometers, laser pointers, toys |
| LR44 | AG13, SR44, 357, A76 | AA: 6 | Calculators, digital calipers, laser pointers, toys |
| LR621 | AG1, SR621, 364 | AA: 11, AAA: 10 | Watches |
| LR754 | AG5, 393 | AA: 6 | Watches, small toys |
| LR1130 | AG10, LR54, 389, 390, 189 | AA: 9 | Calculators, laser pointers, toys |
| SR626 | 377, 376, AG4, 177 | AA: 10, AAA: 9 | Watches |
| SR721 | 362, 361, AG11, SR58 | AA: 11 | Watches |
| SR920 | 371, 370, AG6, LR921 | AA: 11 | Watches |
| SR927 | 395, 399, AG7, SR57 | AA: 10 | Watches |
| CR1220 |  | C: 12, D: 15 | Car alarm and keyless-entry remotes, heart-rate and glucose monitors, small LED lights |
| CR1616 |  | C: 13, D: 17 | Car keys: many 2005–2017 Honda and Acura (Civic, Fit, Pilot, Odyssey, Ridgeline, TSX). Small remotes |
| CR1620 |  | C: 12, D: 15 | Car keys: some Mazda, older Subaru. Small remotes |
| CR1632 |  | C: 9, D: 11 | Car keys: some Toyota and Lexus smart keys, some Subaru |
| CR2016 |  | C: 13, D: 17 | Car keys: older GM 3-button (two cells), some Toyota. Fitness trackers, remotes |
| CR2025 |  | C: 10, D: 13 | Car keys: older Mercedes, some VW (Golf Mk6/Mk7), Ford and Mazda. Remotes |
| CR2032 |  | C: 9, D: 11 | Car keys: most Toyota, Honda, Nissan, Ford, VW, BMW, Hyundai and Kia remotes. AirTags, scales, PC motherboards |
| CR2430 |  | D: 11 | Car keys: Volvo (S60, S80, V60, V70, XC60, XC70) |
| CR2450 |  | D: 8 | Car keys: Kia smart keys, BMW and MINI keyless keys, newer GM, some Land Rover. Bike computers |

Every sleeve has been printed and fit-tested in a real Battery Daddy case, and each one has its own print profile. Car keys vary by model and year, so check the code on the old cell first.
<!-- /cell-table -->

### Download

Ready-to-print files are on the [Releases](../../releases) page:

- Bambu Studio plates (`.3mf`), one per sleeve: the cap text is already set to filament 2.
- Plain STLs for any slicer, all in one zip.

They are also on [MakerWorld](https://makerworld.com/en/models/3673397-coin-cell-sleeves-for-battery-daddy-aa-aaa-c-d), with a ready-to-print Bambu Studio profile and photos for every sleeve in the table above.

### Printing

- Print at **100% scale**. The fits are tuned on real prints, so scaling breaks them.
- Use a 0.4 mm nozzle; PLA works fine.
- **Tube:** print upright.
- **Cartridge:** print lying on its back (the flat side). A brim helps.
- **Cap:** print face-down. Body is color 1 and text is color 2. For a single-color printer, pause at the layer change or just print one color.
- The tube wall is 0.7 mm or more, so the slicer prints it true. Don't let your slicer "fix" thin walls.

### Customize

Everything comes from one parametric OpenSCAD file, [`coin-cell-sleeve/battery_daddy_coin_sleeve.scad`](coin-cell-sleeve/battery_daddy_coin_sleeve.scad).

1. Open it in [OpenSCAD](https://openscad.org/).
2. Set `cell` to one of the presets and `part` to `"tube"`, `"core"` (cartridge), `"cap_body"`, `"cap_text"` or `"assembly"`.
3. Render with F6 and export to STL.

From the command line:

```sh
openscad -o CR2032_tube.stl -D 'cell="CR2032"' -D 'part="tube"' coin-cell-sleeve/battery_daddy_coin_sleeve.scad
```

To build every sleeve, with STLs and Bambu 3MF plates plus mesh checks:

```sh
pip install trimesh numpy scipy
python3 tools/build_all.py            # or: python3 tools/build_all.py CR2032
```

To make Bambu Studio project files for uploading to MakerWorld (it only accepts 3MFs that Bambu Studio wrote), run this on a Mac with Bambu Studio installed, from a normal Terminal:

```sh
python3 tools/bambu_export.py         # or: --dir build/ci-v2.9/3mf, or name cells
```

It slices each plate with the X1C 0.4 printer, 0.20mm Standard and Bambu PLA Matte (white filament 1, blue filament 2) and saves `..._bs.3mf` next to it.

Then `python3 tools/makerworld_kit.py --dir build/3mf <CELL>` collects everything for that cell's MakerWorld print profile in `build/makerworld/<CELL>/`: files, pictures, text, and a prompt for Claude in Chrome. See [docs/makerworld.md](docs/makerworld.md).

To print several sleeves at once, `python3 tools/print_batch.py --dir build/3mf` merges every sleeve that hasn't been printed yet (or the ones you name) into one arranged, sliced Bambu Studio project in `build/print_batch/`. Add `--no-tubes` for cartridges and caps only, if you already have tubes for those slots.

The label font is **DejaVu Sans Bold**. Install it if OpenSCAD can't find it (on macOS: `brew install --cask font-dejavu`).

**Adding a cell:** add a row to `presets` (name, max diameter, max thickness, slot, label lines and letter height), add it to `CELLS` in `tools/build_all.py` (in code order: button cells, then coin cells), and give it its other names and common uses in `ALT_NAMES` and `USES` in `tools/makerworld_kit.py`. Bump the version on the `.scad`'s first line and add a change-log line. The cell count is calculated automatically. The full checklist, through to MakerWorld, is in [docs/makerworld.md](docs/makerworld.md) section 5.

### How it fits

The Battery Daddy slots vary from slot to slot and narrow toward the bottom. The numbers in the model come from test prints on a Bambu X1C:

| | AA slot | AAA slot | C slot | D slot |
|---|---|---|---|---|
| Tube OD | 14.23 mm | 10.73 mm | 25.2 mm | 32.97 mm |
| Tube wall | 0.708 mm | 0.708 mm | 0.905 mm | 0.905 mm |
| Cartridge-to-tube gap (radial) | 0.2145 mm | 0.2145 mm | 0.229 mm | 0.229 mm |
| Total height | 50.3 mm | 44.3 mm | 49.8 mm | 61.3 mm |

If your sleeves are tight or loose, see [docs/coin-cell-sleeves.md](docs/coin-cell-sleeves.md) for how the fit was tuned. To change the outside diameter, move the tube ID and the cartridge with it, so the friction gap stays the same.

## Repository layout

```
coin-cell-sleeve/   parametric OpenSCAD model (the source of truth)
tools/              make3mf_tool.py (Bambu 3MF writer), build_all.py (render + check everything),
                    bambu_export.py (Bambu Studio project files for MakerWorld),
                    makerworld_kit.py (everything for one cell's MakerWorld upload),
                    print_batch.py (several sleeves on one plate), fit_test.py (fit-test tubes)
docs/               design notes, case measurements, change log, early history
images/             photos of the printed sleeves (one folder per cell) and renders
.github/workflows/  builds every sleeve on each push; attaches files to tagged releases
```

## Contributing

Remixes, new cell sizes and fit reports are welcome. Open an issue or a pull request. For fit reports, please include your printer, your filament and the measured OD.

## License

- **Designs** (`.scad` models, generated STL/3MF files, images and docs): [CC BY-SA 4.0](LICENSE). You may share and remix them, including commercially, as long as you give credit and release remixes under the same license.
- **Tools** (`tools/*.py`): [MIT](tools/LICENSE).

© 2026 Chris Denney
