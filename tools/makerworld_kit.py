#!/usr/bin/env python3
"""Build a MakerWorld upload kit for one or more cells (see docs/makerworld.md).

For each cell it writes build/makerworld/<CELL>/ with:
    attach/                                    every file to drag into the Claude in Chrome chat:
                                               the Bambu Studio _bs.3mf, the four STLs, the .scad and the
                                               profile pictures (the cell's two photos, or the generic ones
                                               if it wasn't printed, then the plate thumbnail)
    listing.md                                 profile title and description, description table row,
                                               tags, stats and a draft reply to the requester
    claude_in_chrome_prompt.md                 paste this into Claude in Chrome to do the upload

It also keeps the cell table in README.md up to date (between the cell-table markers). A cell counts as
printed when images/<CELL>/ has its two photos; that drives the table's Printed column, the pictures and
the wording. `--readme` updates the README table without building any kits.

Usage:
    python3 tools/makerworld_kit.py --dir build/ci-v2.9/3mf CR2450
    python3 tools/makerworld_kit.py --dir build/ci-v2.9/3mf          # every cell
    python3 tools/makerworld_kit.py --readme                          # just the README table

Run tools/bambu_export.py first so the _bs.3mf exists. The STLs come from <dir>/../stl/ or <dir>/../stl.zip.

Copyright (c) 2026 Chris Denney. MIT License (see tools/LICENSE).
"""
import argparse, ast, re, shutil, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCAD = ROOT / "coin-cell-sleeve" / "battery_daddy_coin_sleeve.scad"


def _cells():
    """CELLS from build_all.py, read without importing it (it needs trimesh, which isn't needed here)."""
    tree = ast.parse((ROOT / "tools" / "build_all.py").read_text())
    for node in tree.body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "CELLS":
            return ast.literal_eval(node.value)
    sys.exit("CELLS not found in tools/build_all.py")


CELLS = _cells()  # key -> slot; a key is a preset cell, or <CELL>_<SLOT> for a cell in another slot size
SLOT_ORDER = ["AA", "AAA", "C", "D"]
TUBE_OD_MM = {"AA": "14.23", "AAA": "10.73", "C": "25.2", "D": "32.97"}
# Sleeves that have a print profile on MakerWorld. The model page's table lists only these (plus the ones a
# kit run adds), so a kit never advertises a sleeve that isn't up yet. Add a key here once it's published.
ON_MAKERWORLD = ["LR44", "LR621", "LR754", "CR1620", "CR2032", "CR2025", "CR2450", "CR2016", "LR41", "SR626",
                 "LR621_AAA", "CR2032_C", "SR626_AAA", "CR1620_C", "CR2016_C", "CR2025_C"]


def base(key):
    """The preset cell behind a key: CR2032_C -> CR2032."""
    return key.split("_")[0]


def label(key):
    """How a key reads to people: CR2032_C -> 'CR2032 (C slot)'."""
    return f"{base(key)} ({CELLS[key]} slot)" if "_" in key else key


def version():
    m = re.search(r"v(\d+\.\d+)", SCAD.read_text().splitlines()[0])
    if not m:
        sys.exit("Could not find a version (vX.Y) on the first line of the .scad")
    return m.group(1)

MODEL_URL = "https://makerworld.com/en/models/3673397-coin-cell-sleeves-for-battery-daddy-aa-d-slots"
REPO_URL = "https://github.com/EChrisDenney/accessories-for-battery-daddy"
PARTS = ["tube", "core", "cap_body", "cap_text"]

# Other names the cell is sold under: they go in the profile description, the table and the tags.
ALT_NAMES = {
    "LR44": ["AG13", "357", "A76"],
    "LR621": ["AG1", "364"],
    "LR754": ["AG5", "393"],
    "CR1620": [],
    "CR2032": [],
    "CR2025": [],
    "CR2450": [],
    "CR2016": [],
    "LR41": ["AG3", "392", "384", "192"],
    "SR626": ["377", "376", "AG4", "177"],
}


# ---------- numbers from the .scad, so the kit can't drift from the model ----------
def scad_presets():
    rows = re.findall(r'\["(\w+)",\s*([\d.]+),\s*([\d.]+),\s*"(AA|D)"', SCAD.read_text())
    return {n: (float(d), float(h), slot) for n, d, h, slot in rows}


def scad_value(name, slot):
    """`name = 1.2;` or `name = S(aa, d, aaa, c);` from the .scad."""
    text = SCAD.read_text()
    m = re.search(rf'\b{name}\s*=\s*S\(([\d.]+),\s*([\d.]+),\s*([\d.]+),\s*([\d.]+)\)', text)
    if m:
        return float(m.group(["AA", "D", "AAA", "C"].index(slot) + 1))
    m = re.search(rf'\b{name}\s*=\s*\(slot=="D"\)\s*\?\s*([\d.]+)\s*:\s*([\d.]+)', text)
    if m:
        return float(m.group(1) if slot == "D" else m.group(2))
    m = re.search(rf'\b{name}\s*=\s*([\d.]+)\s*;', text)
    if not m:
        sys.exit(f"Could not read {name} from {SCAD.name}")
    return float(m.group(1))


def cells_per_sleeve(cell):
    """Same formula as n_fit in the .scad."""
    _, cell_h, _ = scad_presets()[base(cell)]
    slot = CELLS[cell]
    v = {k: scad_value(k, slot) for k in
         ["target_h", "floor_h", "floor_gap", "base_h", "top_min", "head_h", "face_t", "shelf"]}
    fixed_h = v["floor_h"] + v["floor_gap"] + v["base_h"] + v["top_min"] + v["head_h"] + v["face_t"]
    pocket_h = cell_h + 0.4
    return int((v["target_h"] - fixed_h + v["shelf"]) // (pocket_h + v["shelf"]))


# ---------- stats from the sliced Bambu Studio project ----------
def slice_stats(bs3mf):
    with zipfile.ZipFile(bs3mf) as z:
        info = z.read("Metadata/slice_info.config").decode()
    secs = int(re.search(r'key="prediction" value="(\d+)"', info).group(1))
    grams = [float(g) for g in re.findall(r'<filament id="\d+"[^>]*used_g="([\d.]+)"', info)]
    h, m = divmod(round(secs / 60), 60)
    time = f"~{h} h {m} min" if h else f"~{m} min"
    return time, grams


def fmt_grams(grams):
    parts = [f"{max(1, round(g))} g" for g in grams]
    if len(parts) == 2:
        return f"{parts[0]} white + {parts[1]} blue"
    return " + ".join(parts)


# ---------- the kit ----------
def pictures_for(cell):
    own = [ROOT / "images" / cell / f"{cell}_in_case.jpg", ROOT / "images" / cell / f"{cell}_cartridge.jpg"]
    if all(p.exists() for p in own):
        return own, True
    return sorted((ROOT / "images" / "generic").glob("*.jpg")), False


PRINTED_NOTE = ("✅ = printed and fit-tested in a real Battery Daddy case. Sizes without a ✅ are the same design "
                "with a fit-tested tube, but I haven't printed them as full sleeves myself. Each one has its own print "
                "profile.")
TABLE_START, TABLE_END = "<!-- cell-table: made by tools/makerworld_kit.py -->", "<!-- /cell-table -->"


def cell_rows(keys=None):
    """Cells in CELLS order (all, or just `keys`): (cell, other names, slot, cells per sleeve, printed)."""
    return [(base(c), ", ".join(ALT_NAMES[base(c)]), s, cells_per_sleeve(c), pictures_for(c)[1])
            for c, s in CELLS.items() if keys is None or c in keys]


def slot_list(slots):
    return f"{', '.join(slots[:-1])} & {slots[-1]}" if len(slots) > 1 else slots[0]


def cell_table(keys=None):
    """One row per cell; the slots it comes in, each with its cells per sleeve and ✅ if printed."""
    rows = {}
    for c, a, s, n, p in cell_rows(keys):
        rows.setdefault(c, (a, []))[1].append((s, n, p))
    lines = ["| Cell | Also sold as | Slot: cells per sleeve |", "|---|---|---|"]
    for c, (a, fits) in rows.items():
        fits.sort(key=lambda x: SLOT_ORDER.index(x[0]))
        lines.append(f"| {c} | {a} | {', '.join(f'{s}: {n}' + (' ✅' if p else '') for s, n, p in fits)} |")
    return "\n".join(lines)


def update_readme():
    readme = ROOT / "README.md"
    text = readme.read_text()
    if TABLE_START not in text or TABLE_END not in text:
        sys.exit(f"README.md is missing the {TABLE_START} / {TABLE_END} markers")
    head, rest = text.split(TABLE_START, 1)
    _, tail = rest.split(TABLE_END, 1)
    new = f"{head}{TABLE_START}\n{cell_table()}\n\n{PRINTED_NOTE}\n{TABLE_END}{tail}"
    if new != text:
        readme.write_text(new)
        print("README.md: cell table updated")


def find_stls(folder, cell, out):
    stl_dir = folder.parent / "stl"
    stl_zip = folder.parent / "stl.zip"
    for part in PARTS:
        name = f"{cell}_{part}.stl"
        if (stl_dir / name).exists():
            shutil.copy2(stl_dir / name, out / name)
        elif stl_zip.exists():
            with zipfile.ZipFile(stl_zip) as z:
                (out / name).write_bytes(z.read(f"stl/{name}"))
        else:
            sys.exit(f"No STLs for {cell}: looked in {stl_dir} and {stl_zip}")


def kit(cell, folder, v, live):
    """live: the keys the model page will list once this kit is done (ON_MAKERWORLD + this run so far)."""
    bs = folder / f"BatteryDaddy_{cell}_sleeve_v{v}_bs.3mf"
    if not bs.exists():
        sys.exit(f"Missing {bs.name}. Run: python3 tools/bambu_export.py --dir {folder} {cell}")
    out = ROOT / "build" / "makerworld" / cell
    if out.exists():
        shutil.rmtree(out)
    # One flat folder: Claude in Chrome can't read the Mac's disk, so Chris attaches these to the chat.
    att = out / "attach"
    att.mkdir(parents=True)
    shutil.copy2(bs, att / bs.name)
    find_stls(folder, cell, att)
    shutil.copy2(SCAD, att / SCAD.name)

    pics, printed = pictures_for(cell)
    for i, p in enumerate(pics, 1):
        shutil.copy2(p, att / f"{i:02d}_{p.name}")
    with zipfile.ZipFile(bs) as z:
        (att / f"{len(pics) + 1:02d}_{cell}_plate.png").write_bytes(z.read("Metadata/plate_1.png"))

    name = base(cell)
    dia, thick, _ = scad_presets()[name]
    slot = CELLS[cell]
    extra_slot = "_" in cell
    n = cells_per_sleeve(cell)
    alts = ALT_NAMES[name]
    time, grams = slice_stats(bs)
    names = f"{name} / {', '.join(alts)}" if alts else name
    title = f"{name}{' ' + slot if extra_slot else ''} sleeve v{v} - 0.2mm, PLA, 2 colors"
    a_slot = f"{'an' if slot.startswith('AA') else 'a'} {slot} slot"
    desc = (f"{names} sleeve: holds {n} cells in {a_slot}.\n"
            "- Bambu X1C, 0.4 mm nozzle, 0.20 mm Standard, Bambu PLA Matte.\n"
            "- Filament 1 (white): tube, cartridge and cap body. Filament 2 (blue): cap label.\n"
            "- Tube prints upright; cartridge lies on its flat back with a brim; cap prints face-down.\n"
            "- Print at 100% scale; the fit is tuned on real prints.")
    if not printed and extra_slot:
        desc += f"\n- Not printed by me yet as a full sleeve; the {slot} tube size is fit-tested in real {slot} " \
                "slots, and the cartridge and cap are the same design as the other sleeves. Photos show a " \
                "sleeve of the same design."
    elif not printed:
        desc += "\n- Not printed by me yet (I don't have these cells); it uses the same proven tube as the other " \
                f"{slot} sleeves. Photos show a sleeve of the same design."
    table = cell_table(live)
    all_cells = ", ".join(dict.fromkeys(base(c) for c in CELLS if c in live))
    slots = [s for s in SLOT_ORDER if s in {CELLS[c] for c in live}]
    model_title = f"Coin-Cell Sleeves for Battery Daddy ({'/'.join(slots)})"  # Chris's style: (AA/AAA/C/D)
    tube_ods = ", ".join(f"{s} {TUBE_OD_MM[s]} mm" for s in slots)
    tags = [name.lower()] + [a.lower() for a in alts if not a.isdigit()]
    pictures = sorted(f for f in att.iterdir() if f.name[:2].isdigit())
    raw = sorted(f for f in att.iterdir() if f.suffix in (".stl", ".scad"))
    pic_lines = "\n".join(f"- `{f.name}`" for f in pictures)
    raw_lines = "\n".join(f"- `{f.name}`" for f in raw)
    reply = (f"Good news: the {name} fits! I've added a {name} sleeve (holds {n} in {a_slot}) as a new "
             "print profile on this model. " + ("" if printed else
             "I don't have any of these cells, so I haven't printed it myself yet. It uses the same tube as the "
             "other sleeves that fit, but please let me know how it works for you."))

    (out / "listing.md").write_text(f"""# MakerWorld listing: {cell} (v{v})

Cell: {dia} × {thick} mm max, {slot} slot, **{n} cells per sleeve**.
Slice: {time}, {fmt_grams(grams)}.
Photos: {"real photos of this cell's sleeve" if printed else "GENERIC photos (not printed yet)"}.

## Print profile
**Title:** `{title}`

**Description:**
```
{desc}
```

**Pictures** (upload in this order; the profile form has no real-life flag, and they don't go in the model gallery):
{pic_lines}

**Cover:** the first picture (the in-case photo) must be the profile's cover, the key image on the model page's Print Files list. MakerWorld keeps the `.3mf` plate render as cover unless you hover the first photo and click "Set as cover" (its label then reads "As cover").

**Project file:** `{bs.name}`

## Model page
**Raw model files to add** (replace the `.scad` with this newer one):
{raw_lines}

**Description table** (the whole table, with the {cell} row and the Printed column):
```
{table}
```
The sentence under the table, word for word:
```
{PRINTED_NOTE}
```
The pitch paragraph lists every cell: {all_cells}.

**Tags to add:** {", ".join(f"`{t}`" for t in tags)}

## Reply to the requester (if someone asked for it)
```
{reply}
```

## For docs/makerworld.md
| {title.split(" - ")[0]} | {slot} | {n} | {time} | {fmt_grams(grams).replace(" white", "").replace(" blue", "")} |
""")

    # Claude in Chrome can attach local files but can't read them, so every bit of text goes in the prompt.
    ind = lambda text, n: "\n".join(" " * n + line for line in text.splitlines())
    raw_plain = "\n".join(f"   - {f.name}" for f in raw)
    pic_plain = "\n".join(f"     - {f.name}" for f in pictures)
    n_files = len(list(att.iterdir()))
    (out / "claude_in_chrome_prompt.md").write_text(f"""Please help me add a new print profile to my existing MakerWorld model. I'm signed in as EChrisDenney.

Model: {MODEL_URL}
I've attached the {n_files} files you need to this chat. Use those attachments for every upload below.

Do this by editing the existing model. Don't create a new model.

1. Raw model files: add these and replace the old battery_daddy_coin_sleeve.scad with the new one:
{raw_plain}

2. Add a new print profile from the project file {bs.name}.
   - Title: {title}
   - Description (copy exactly):
{ind(desc, 5)}
   - Pictures, in this order. The profile form has no real-life photo option; that's fine, leave them as ordinary pictures. Don't add them to the model's gallery or real-life photos on the Edit Model page:
{pic_plain}
   - Make the first picture (the in-case photo) the cover: hover it and click "Set as cover" (its label then reads "As cover"). Otherwise MakerWorld uses the plate render as the key image in the model page's Print Files list.

3. Model description:
   - Make the cell table match this one exactly: one row per cell, listing every slot it comes in with its cells per sleeve (this adds {label(cell)}). If the live table still has one row per cell and slot, or a separate "Printed" column, replace it with this layout. Leave "Also sold as" cells blank where this shows nothing.
{ind(table, 5)}
   - The sentence right under the table must read exactly (replace whatever is there now, such as "All N have been printed and fit-tested..."):
     {PRINTED_NOTE}
   - Make sure the cell list in the opening paragraph names every cell: {all_cells}; and that it says the sleeves fit {slot_list(slots).replace(" & ", " and ")} slots.
   - In the "Fit notes" section, the tube outside diameters should read: {tube_ods}.

4. Model title: make sure it is exactly "{model_title}". If it's different, change it.

5. Tags: add {", ".join(tags)}.

6. Before you click Publish, Save or Submit, stop and show me a summary of every change, and wait for my OK.
   After Publish, MakerWorld asks "Did you change the model geometry of any object?" (default: "Yes, users must be notified"). Answer No: this only adds the {label(cell)} sleeve and doesn't change any existing sleeve's geometry.

7. Don't post any comments. I'll reply to requests myself.

If any of the {n_files} attachments is missing, stop and tell me which before changing anything.
""")
    return out, printed


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("cells", nargs="*", help="cells (default: all)")
    ap.add_argument("--dir", default=str(ROOT / "build" / "3mf"), help="folder with the _bs.3mf files")
    ap.add_argument("--readme", action="store_true", help="only update the README cell table")
    args = ap.parse_args()
    missing = sorted({base(c) for c in CELLS} - set(ALT_NAMES))
    if missing:
        sys.exit(f"Add {missing} to ALT_NAMES in tools/makerworld_kit.py (use [] if it has no other names).")
    update_readme()
    if args.readme:
        return
    cells = args.cells or list(CELLS)
    unknown = [c for c in cells if c not in CELLS]
    if unknown:
        sys.exit(f"Unknown cell(s): {unknown}. Known: {list(CELLS)}")
    v = version()
    live = list(ON_MAKERWORLD)
    for cell in cells:  # in order: each kit's table also lists the cells before it in this run
        live.append(cell)
        out, printed = kit(cell, Path(args.dir).resolve(), v, live)
        print(f"[{cell}] {out.relative_to(ROOT)}/  ({cells_per_sleeve(cell)} cells, "
              f"{'own photos' if printed else 'generic photos'})")


if __name__ == "__main__":
    main()
