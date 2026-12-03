#!/usr/bin/env python3
"""Turn the built sleeve plates into Bambu Studio project files (`..._bs.3mf`) ready to upload.

MakerWorld only accepts a 3MF that Bambu Studio wrote. This runs the Bambu Studio command line on each
`build/3mf/BatteryDaddy_<CELL>_sleeve_v<X.Y>.3mf`: it applies the X1C 0.4 printer, the 0.20mm Standard
process on the Textured PEI plate and Bambu PLA Matte (filament 1 white, filament 2 blue), slices the plate and saves
`BatteryDaddy_<CELL>_sleeve_v<X.Y>_bs.3mf` next to it.

Usage (on a Mac with Bambu Studio installed, after build_all.py or a CI download):
    python3 tools/bambu_export.py                      # every plate in build/3mf/
    python3 tools/bambu_export.py CR2450 LR44          # just these cells
    python3 tools/bambu_export.py --dir build/ci-v2.9/3mf
    BAMBU_STUDIO=/path/to/BambuStudio python3 tools/bambu_export.py

Run it from a normal Terminal: Bambu Studio opens an OpenGL context to draw the plate thumbnails.
The profiles are read from the installed Bambu Studio, so they follow its updates.

Copyright (c) 2026 Chris Denney. MIT License (see tools/LICENSE).
"""
import argparse, json, os, re, subprocess, sys, tempfile, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = Path(os.environ.get("BAMBU_STUDIO", "/Applications/BambuStudio.app/Contents/MacOS/BambuStudio"))
PROFILES = APP.parent.parent / "Resources" / "profiles" / "BBL"

PRINTER = "Bambu Lab X1 Carbon 0.4 nozzle"
PROCESS = "0.20mm Standard @BBL X1C"
FILAMENT = "Bambu PLA Matte @BBL X1C"
BED = "Textured PEI Plate"  # the CLI defaults to Cool Plate
COLOURS = ["#FFFFFF", "#46A8F9"]  # filament 1 = white body, filament 2 = blue label (same as Chris's AMS)
TIMEOUT = 600  # seconds per plate


def index(kind):
    """name -> path for every system profile of one kind (machine / process / filament)."""
    out = {}
    for p in (PROFILES / kind).glob("*.json"):
        try:
            name = json.loads(p.read_text()).get("name")
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        if name:
            out[name] = p
    return out


def flatten(kind, name):
    """A system profile with its whole `inherits` chain merged in (parent first)."""
    profiles = index(kind)
    chain = []
    while name:
        if name not in profiles:
            sys.exit(f"Bambu Studio profile not found: {kind}/{name} (in {PROFILES})")
        data = json.loads(profiles[name].read_text())
        chain.append(data)
        name = data.get("inherits")
    merged = {}
    for data in reversed(chain):
        merged.update(data)
    merged.pop("inherits", None)
    merged["from"] = "system"
    return merged


def write_profiles(tmp):
    machine = flatten("machine", PRINTER)
    process = flatten("process", PROCESS)
    process["curr_bed_type"] = BED
    paths = {"machine": tmp / "machine.json", "process": tmp / "process.json"}
    paths["machine"].write_text(json.dumps(machine, indent=1))
    paths["process"].write_text(json.dumps(process, indent=1))
    filaments = []
    for i, colour in enumerate(COLOURS, 1):
        f = flatten("filament", FILAMENT)
        f["default_filament_colour"] = [colour]
        f["filament_colour"] = [colour]
        p = tmp / f"filament{i}.json"
        p.write_text(json.dumps(f, indent=1))
        filaments.append(p)
    return paths, filaments


def export(src, dst, paths, filaments, log, extra=()):
    out = dst.parent
    cmd = [str(APP), "--slice", "0",
           "--load-settings", f"{paths['machine']};{paths['process']}",
           "--load-filaments", ";".join(str(f) for f in filaments),
           *extra, "--outputdir", str(out), "--export-3mf", dst.name, str(src)]
    with open(log, "w") as fh:
        try:
            # cwd = the profile folder: Bambu Studio drops a result.json in its working directory
            r = subprocess.run(cmd, stdout=fh, stderr=subprocess.STDOUT, timeout=TIMEOUT,
                               cwd=paths["machine"].parent)
        except subprocess.TimeoutExpired:
            return f"timed out after {TIMEOUT}s (is this a normal Terminal? see {log})"
    if r.returncode != 0 or not dst.exists():
        return f"Bambu Studio exited with {r.returncode} (see {log})"
    return None


def check(dst):
    """The things MakerWorld looks for: written by Bambu Studio, with settings and a plate thumbnail."""
    with zipfile.ZipFile(dst) as z:
        names = set(z.namelist())
        model = z.read("3D/3dmodel.model").decode(errors="replace")[:4000]
        settings = json.loads(z.read("Metadata/project_settings.config")) if "Metadata/project_settings.config" in names else {}
    problems = []
    if "BambuStudio" not in (re.search(r'name="Application">([^<]*)<', model) or [None, ""])[1]:
        problems.append("Application metadata is not BambuStudio")
    if "Metadata/plate_1.png" not in names:
        problems.append("no plate thumbnail")
    if settings.get("printer_settings_id") != PRINTER:
        problems.append(f"printer is {settings.get('printer_settings_id')!r}")
    if settings.get("curr_bed_type") != BED:
        problems.append(f"bed is {settings.get('curr_bed_type')!r}")
    if [c.upper() for c in settings.get("filament_colour", [])] != COLOURS:
        problems.append(f"filament colours are {settings.get('filament_colour')}")
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("cells", nargs="*", help="cells to export (default: every plate in the folder)")
    ap.add_argument("--dir", default=str(ROOT / "build" / "3mf"), help="folder with the built 3MF plates")
    args = ap.parse_args()

    if not APP.exists():
        sys.exit(f"Bambu Studio not found at {APP}. Install it or set BAMBU_STUDIO.")
    folder = Path(args.dir).resolve()
    plates = sorted(p for p in folder.glob("BatteryDaddy_*_sleeve_v*.3mf")
                    if re.fullmatch(r"BatteryDaddy_[A-Z0-9]+(_AAA|_C)?_sleeve_v\d+\.\d+\.3mf", p.name))
    if args.cells:  # e.g. CR2032 or CR2032_C
        plates = [p for p in plates if re.match(r"BatteryDaddy_(.+)_sleeve_v", p.name).group(1) in args.cells]
    if not plates:
        sys.exit(f"No sleeve plates found in {folder}. Run tools/build_all.py first.")

    problems = []
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        paths, filaments = write_profiles(tmp)
        for src in plates:
            dst = src.with_name(src.stem + "_bs.3mf")
            print(f"[{src.name}] slicing in Bambu Studio ...", flush=True)
            dst.unlink(missing_ok=True)
            err = export(src, dst, paths, filaments, src.with_name(src.stem + "_bs.log"))
            if err:
                problems.append(f"{src.name}: {err}")
                continue
            problems += [f"{dst.name}: {p}" for p in check(dst)]
            src.with_name(src.stem + "_bs.log").unlink(missing_ok=True)
    if problems:
        print("\nPROBLEMS:\n  " + "\n  ".join(problems))
        sys.exit(1)
    print(f"\nOK: {len(plates)} Bambu Studio project(s) in {folder}")


if __name__ == "__main__":
    main()
