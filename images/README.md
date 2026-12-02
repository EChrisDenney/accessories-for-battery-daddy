# Images

Photos of the printed sleeves, used in the README and on MakerWorld (one print profile per cell).

| File | What it shows |
|---|---|
| `all_sleeves_in_case.jpg` | The whole Battery Daddy case with every printed sleeve in place. Main README photo. |
| `<CELL>/<CELL>_in_case.jpg` | The labelled cap of that cell's sleeve, sitting in its slot. |
| `<CELL>/<CELL>_cartridge.jpg` | The cartridge pulled out of its tube, loaded with cells. |
| `generic/` | Shots of a loaded cartridge with no cell name visible. Use them for cells that haven't been printed or photographed yet (for example CR2450). |
| `CR2032_sleeve.png`, `LR44_sleeve.png` | OpenSCAD renders. |

## Adding a new cell

Every new cell follows the same pattern:

1. **Printed:** take two photos like the others: the labelled cap in its slot (`<CELL>_in_case.jpg`) and the loaded cartridge out of its tube (`<CELL>_cartridge.jpg`). Put them in `images/<CELL>/`.
2. **Not printed** (the default for new cells; Chris usually has no cells on hand): leave `images/<CELL>/` empty and the kit uses the two `generic/` photos for that cell's MakerWorld profile.

Whether a cell has its own photos is also what decides **Printed** in the README cell table (`tools/makerworld_kit.py` writes that table), so adding the two photos is all it takes to mark a cell as printed.

Photos are resized to 2000 px on the long side (about 0.6 MB each) to keep the repository small. Full-size originals are kept outside the repo.
