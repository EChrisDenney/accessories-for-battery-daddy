# Images

Photos of the printed sleeves, used in the README and on MakerWorld (one print profile per cell).

| File | What it shows |
|---|---|
| `all_sleeves_in_case.jpg` | The whole Battery Daddy case with every printed sleeve in place. Main README photo. |
| `<CELL>/<CELL>_in_case.jpg` | The labelled cap of that cell's sleeve, sitting in its slot. |
| `<CELL>/<CELL>_cartridge.jpg` | The cartridge pulled out of its tube, loaded with cells. |
| `generic/` | Shots of a loaded cartridge with no cell name visible. No longer used for MakerWorld profiles (since 2026-12-06 every sleeve is printed and photographed before it's published). |
| `CR2032_sleeve.png`, `LR44_sleeve.png` | OpenSCAD renders. |

## Adding a new cell

Every new cell follows the same pattern:

1. **Printed** (since 2026-12-02 Chris prints every sleeve before it goes on MakerWorld): two photos like the others, the labelled cap in its slot (`<CELL>_in_case.jpg`) and the loaded cartridge out of its tube (`<CELL>_cartridge.jpg`), in `images/<CELL>/`. Chris drops the originals unnamed in `images/`; `docs/makerworld.md` section 5 step 4 says how to sort, file and resize them.
2. **Not printed yet:** `images/<CELL>/` stays empty and the kit skips that cell; it isn't published until the photos arrive.

Whether a cell has its own photos also decides whether it's listed in the README cell table (`tools/makerworld_kit.py` writes that table), so adding the two photos is all it takes to list it.

Photos are resized to 2000 px on the long side (about 0.6 MB each) to keep the repository small. Full-size originals are kept outside the repo.
