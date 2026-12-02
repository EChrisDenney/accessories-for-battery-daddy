#!/usr/bin/env python3
"""Fit-test tubes for new Battery Daddy slots, plus a dry run of the sleeves planned for them.

For each slot in FIT_TESTS it renders bare tubes (part="fit_tube") at a few outside diameters, each with
1, 2, 3... notches in the top rim, and puts them all on one plate:
    build/fit_test/BatteryDaddy_fit_test_<slots>_v<X.Y>.3mf     (plus the STLs in build/fit_test/stl/)
Print the tubes upright at 100%, try them in several slots, and note which notch count fits best.

It also renders every sleeve in PLANNED (cartridge and cap) with the slot's first-guess tube and checks
the meshes, so the .scad is known to work for those cells before the fit test comes back.

Usage:  python3 tools/fit_test.py        (needs what build_all.py needs: OpenSCAD and trimesh)

Copyright (c) 2026 Chris Denney. MIT License (see tools/LICENSE).
"""
import os, re, subprocess, sys
from pathlib import Path

import trimesh

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make3mf_tool import build  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SCAD = ROOT / "coin-cell-sleeve" / "battery_daddy_coin_sleeve.scad"
OUT = ROOT / "build" / "fit_test"
OPENSCAD = os.environ.get("OPENSCAD", "openscad")

# slot -> (tube OD in the .scad, [(OD offset, rim notches), ...]). Any preset cell works for a bare tube.
# Round 1 (2026-12-01): AAA 9.93/10.13/10.33/10.53 (1-4 notches), C 24.8/25.2/25.6/26.0 (1-4).
#   C 25.2 was perfect; AAA 10.53 very good, with room to go bigger.
# Round 2: two larger AAA tubes, numbered on from round 1.
FIT_TESTS = {
    "AAA": (10.53, [(0.20, 5), (0.40, 6)]),   # 10.73 / 10.93
}
# Sleeves planned for the new slots (cell, slot); checked here, built for real once the fit is known.
PLANNED = [("LR621", "AAA"), ("SR626", "AAA"),
           ("CR1620", "C"), ("CR2016", "C"), ("CR2025", "C"), ("CR2032", "C")]


def version():
    return re.search(r"v(\d+\.\d+)", SCAD.read_text().splitlines()[0]).group(1)


def render(stl, **defs):
    stl.parent.mkdir(parents=True, exist_ok=True)
    cmd = [OPENSCAD, "-o", str(stl)]
    for k, v in defs.items():
        cmd += ["-D", f'{k}="{v}"' if isinstance(v, str) else f"{k}={v}"]
    r = subprocess.run(cmd + [str(SCAD)], capture_output=True, text=True)
    if r.returncode != 0 or not stl.exists():
        sys.exit(f"OpenSCAD failed for {defs}:\n{r.stderr}")
    m = re.search(r'ECHO: "(CELL=[^"]*)"', r.stderr)
    return trimesh.load(stl), (m.group(1) if m else "")


def main():
    v = version()
    problems, plate = [], []
    for row, (slot, (od, deltas)) in enumerate(FIT_TESTS.items()):
        for i, (d, notches) in enumerate(deltas):
            want = round(od + d, 2)
            name = f"fit_test_{slot}_tube_OD{want:.2f}_{notches}notch"
            mesh, _ = render(OUT / "stl" / f"{name}.stl", cell="SR626", slot_override=slot,
                             part="fit_tube", tube_od_delta=d, fit_notches=notches)
            if not mesh.is_watertight:
                problems.append(f"{name}: not watertight")
            if abs(mesh.extents[0] - want) > 0.02:
                problems.append(f"{name}: OD {mesh.extents[0]:.3f} != {want}")
            print(f"{name}: OD {mesh.extents[0]:.2f}, height {mesh.extents[2]:.1f}")
            plate.append((name, 60 + i * 40, 90 + row * 70, [(name, OUT / "stl" / f"{name}.stl", 1)]))
    build(str(OUT / f"BatteryDaddy_fit_test_{'_'.join(FIT_TESTS)}_v{v}.3mf"), plate)

    print("\nPlanned sleeves (first-guess tubes):")
    for cell, slot in PLANNED:
        info = ""
        for part in ["core", "cap_body", "cap_text"]:
            mesh, echo = render(OUT / "planned" / f"{cell}_{slot}_{part}.stl",
                                cell=cell, slot_override=slot, part=part)
            info = echo or info
            if not mesh.is_watertight:
                problems.append(f"{cell} in {slot} {part}: not watertight")
            if part == "core" and len(mesh.split(only_watertight=False)) != 1:
                problems.append(f"{cell} in {slot} cartridge: not a single body")
        print(f"  {info}")

    if problems:
        print("\nPROBLEMS:\n  " + "\n  ".join(problems))
        sys.exit(1)
    print(f"\nOK: fit-test plate and {len(PLANNED)} planned sleeves in {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
