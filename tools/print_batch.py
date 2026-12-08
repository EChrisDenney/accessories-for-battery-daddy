#!/usr/bin/env python3
"""One Bambu Studio project with several sleeves, for printing them in one go (e.g. every unprinted cell).

It merges the built plates (`BatteryDaddy_<KEY>_sleeve_v<X.Y>.3mf`) into one 3MF, keeping each object's name
and filament (white body, blue cap label), then lets the Bambu Studio command line arrange everything on the
X1C bed (more plates if it doesn't fit on one), slice it and save:
    build/print_batch/BatteryDaddy_<name>_v<X.Y>_bs.3mf

Usage:
    python3 tools/print_batch.py --dir build/ci-v2.12/3mf                # every cell not printed yet
    python3 tools/print_batch.py --dir build/ci-v2.12/3mf CR2032_C LR41  # just these
    python3 tools/print_batch.py --dir ... --name my_batch
    python3 tools/print_batch.py --dir build/ci-v2.15/3mf --no-tubes   # cartridges and caps only

--no-tubes leaves the tubes off: Chris photographs new sleeves in tubes he already has for that slot (every slot
size has a proven tube), so a photo print only needs the new cartridge and cap.

"Not printed yet" = no photos in images/<KEY>/ (such cells are also left out of the README table).

Copyright (c) 2026 Chris Denney. MIT License (see tools/LICENSE).
"""
import argparse, re, sys, tempfile, zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bambu_export as bx  # noqa: E402
import makerworld_kit as mk  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "build" / "print_batch"


def renumber(text, offset, attrs):
    return re.sub(rf'\b({attrs})="(\d+)"', lambda m: f'{m.group(1)}="{int(m.group(2)) + offset}"', text)


TUBE = re.compile(r'<object id="\d+" name="[^"]*_tube_[^"]*"[^>]*>.*?</object>', re.S)
TUBE_CONFIG = re.compile(r'<object id="\d+"><metadata key="name" value="[^"]*_tube_[^"]*"/>.*?</object>(?=<object|$)', re.S)


def drop_tubes(model, config):
    """Remove the tube objects (named <KEY>_tube_v<X.Y>_OD<od>), their build items and their settings."""
    tube_ids = re.findall(r'<object id="(\d+)" name="[^"]*_tube_', model)
    model = TUBE.sub("", model)
    model = re.sub(r'<item [^>]*objectid="(\d+)"[^>]*/>',
                   lambda m: "" if m.group(1) in tube_ids else m.group(0), model)
    config = TUBE_CONFIG.sub("", config.replace("</config>", "")) + "</config>"
    return model, config


def merge(plates, dst, tubes=True):
    resources, items, configs, offset = [], [], [], 0
    for i, plate in enumerate(plates):
        with zipfile.ZipFile(plate) as z:
            model = z.read("3D/3dmodel.model").decode()
            config = z.read("Metadata/model_settings.config").decode()
            head = z.read("[Content_Types].xml"), z.read("_rels/.rels")
        if not tubes:
            model, config = drop_tubes(model, config)
        res = re.search(r"<resources>(.*)</resources>", model, re.S).group(1)
        ids = [int(x) for x in re.findall(r'<object id="(\d+)"', res)]
        resources.append(renumber(res, offset, "id|objectid"))
        # rough spread; Bambu Studio's arrange places them properly
        for k, item in enumerate(re.findall(r"<item [^>]*/>", model)):
            item = renumber(item, offset, "objectid")
            x, y = 30 + (k * 45) % 240, 30 + (i * 25) % 220
            items.append(re.sub(r'transform="([^"]*)"',
                                f'transform="1 0 0 0 1 0 0 0 1 {x} {y} 0"', item))
        configs.append(renumber(re.search(r"<config>(.*)</config>", config, re.S).group(1), offset, "id"))
        offset += max(ids)
    start = model[:model.index("<resources>")]
    merged = f"{start}<resources>{''.join(resources)}</resources><build>{''.join(items)}</build></model>"
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", head[0])
        z.writestr("_rels/.rels", head[1])
        z.writestr("3D/3dmodel.model", merged)
        z.writestr("Metadata/model_settings.config",
                   '<?xml version="1.0" encoding="UTF-8"?>\n<config>' + "".join(configs) + "</config>")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("cells", nargs="*", help="build keys (default: every cell not printed yet)")
    ap.add_argument("--dir", default=str(ROOT / "build" / "3mf"), help="folder with the built plates")
    ap.add_argument("--name", default="unprinted", help="name in the output file")
    ap.add_argument("--no-tubes", action="store_true", help="leave the tubes off (cartridges and caps only)")
    args = ap.parse_args()

    v = mk.version()
    cells = args.cells or [c for c in mk.CELLS if not mk.photos(c)]
    folder = Path(args.dir).resolve()
    plates = [folder / f"BatteryDaddy_{c}_sleeve_v{v}.3mf" for c in cells]
    missing = [p.name for p in plates if not p.exists()]
    if missing:
        sys.exit(f"Missing plates in {folder}: {missing}")
    OUT.mkdir(parents=True, exist_ok=True)
    name = args.name + ("_no_tubes" if args.no_tubes else "")
    merged = OUT / f"BatteryDaddy_{name}_v{v}.3mf"
    merge(plates, merged, tubes=not args.no_tubes)
    dst = OUT / f"BatteryDaddy_{name}_v{v}_bs.3mf"
    dst.unlink(missing_ok=True)
    per = 2 if args.no_tubes else 3
    print(f"{len(cells)} sleeves ({per * len(cells)} objects{', no tubes' if args.no_tubes else ''}): "
          f"{', '.join(cells)}\nArranging and slicing in Bambu Studio ...",
          flush=True)
    with tempfile.TemporaryDirectory() as t:
        paths, filaments = bx.write_profiles(Path(t))
        err = bx.export(merged, dst, paths, filaments, OUT / "bambu.log",
                        extra=["--arrange", "1", "--allow-multicolor-oneplate", "--allow-rotations"])
    if err:
        sys.exit(err)
    problems = bx.check(dst)
    with zipfile.ZipFile(dst) as z:
        info = z.read("Metadata/slice_info.config").decode()
    plates_out = re.findall(r"<plate>(.*?)</plate>", info, re.S)
    for i, p in enumerate(plates_out, 1):
        secs = int(re.search(r'key="prediction" value="(\d+)"', p).group(1))
        grams = [float(g) for g in re.findall(r'used_g="([\d.]+)"', p)]
        print(f"  plate {i}: {secs // 3600} h {secs % 3600 // 60} min, "
              f"{' + '.join(f'{g:.0f} g' for g in grams)}, {p.count('<object ')} objects")
    if problems:
        sys.exit("PROBLEMS:\n  " + "\n  ".join(problems))
    (OUT / "bambu.log").unlink(missing_ok=True)
    print(f"OK: {dst.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
