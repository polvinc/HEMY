"""HEMY v2.4 alt/az base: writes every STEP and STL file and the two paper sheets. One command:

    python export.py                 # into the repository: hardware/step/v2.4, hardware/stl/v2.4, docs/kits/pictures
    python export.py some/folder     # the same tree below another folder, to try

Needs build123d (see README.md). The 2D drawings are made by drawings.py, not here.
"""

import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
import build123d as bd

import adapters
import controller_box
import end_switches
import latitude_scale
import model
import sliding_sheet

# name of the file: function that makes the part
MACHINED = {
    "Tripod plate": model.b01,
    "Azimuth plate": model.b02,
    "Cheek east": lambda: model.cheek(True),
    "Cheek west": lambda: model.cheek(False),
    "Cradle": model.b04,
    "Yoke": model.b05,
    "Altitude hub": lambda: model.b06(slits=False),
    "Altitude hub (with saw cuts)": model.b06,
    "Cross pin": model.b07,
    "Azimuth cross nut": lambda: model.b08(slit=False),
    "Azimuth cross nut (with slit)": model.b08,
    "Tripod adapter EQ5-EQ6": adapters.b10,
    "Adapter bush M10 (EQ5)": lambda: adapters.bush("M10"),
    "Adapter bush M12 (EQ6)": lambda: adapters.bush("M12"),
    "Saddle plate (Vixen option)": adapters.b11,
    "Dovetail bar (Vixen option)": adapters.b12,
}
SHEET = {"Sliding sheet (cutting pattern)": model.film}  # bought PTFE sheet, cut to this outline

# printed parts: function, turn that lays the part on the print bed
PRINTED = {
    "Altitude wheel": (model.p01, bd.Rot(180, 0, 0)),  # teeth down
    "Azimuth wheel": (model.p02, bd.Rot(0, -90, 0)),
    "Brake flag": (model.p03, bd.Rot(0, 90, 0)),
    "Azimuth pulley (kit)": (model.p04, bd.Rot(0, 90, 0)),
    "Azimuth belt cover (kit)": (model.p05, bd.Rot(0, -90, 0)),
    "Altitude belt cover (kit)": (model.p06, bd.Rot(0, 0, 0)),
    "Azimuth cover": (model.p07, bd.Rot(180, 0, 0)),
    "Tension hook (kit tool)": (model.p08, bd.Rot(0, 0, 0)),
    "Latitude scale": (model.p10, bd.Rot(0, 90, 0)),
    "Latitude pointer": (model.p11, bd.Rot(0, -90, 0)),
    "Centring rings (set)": (model.p12, bd.Rot(0, 0, 0)),
    "Azimuth switch block (kit)": (end_switches.p15, bd.Rot(90, 0, 0)),  # south face down, with AZ- on the bed
    "Nut bar (kit)": (end_switches.p16, bd.Rot(90, 0, 0)),  # nut pockets up
    "Pressure pad (kit)": (end_switches.p17, bd.Rot(0, 90, 0)),
    "Switch cam with pointer (kit)": (end_switches.p18, bd.Rot(0, -90, 0)),  # outer face down
    "Controller box": (controller_box.box, bd.Rot(0, 0, 0)),
    "Controller lid": (controller_box.lid, bd.Rot(0, 0, 0)),
}
ASSEMBLIES = {
    "Assembly 48 deg, by hand": lambda: model.assembly(48, kit=False),
    "Assembly 48 deg, with motor kit": lambda: model.assembly(48, kit=True),
}


def write_step(shape, path, exact_edges=True):
    """neutral header, no name of a person and a fixed date. exact_edges = False leaves out the
    second description of each edge (its curve on the surface): the shape is the same, the file about half as big"""
    bd.export_step(shape, path, write_pcurves=exact_edges, timestamp="2000-01-01T00:00:00")
    print(f"{path.stat().st_size / 1e6:6.2f} MB  {path.name}", flush=True)


def write_stl(shape, path):
    """on the print bed (z = 0), in the middle, chord error 0.02 mm"""
    b = shape.bounding_box()
    shape = bd.Pos(-b.center().X, -b.center().Y, -b.min.Z) * shape
    bd.export_stl(shape, path, tolerance=0.02, angular_tolerance=0.15)
    print(f"{path.stat().st_size / 1e6:6.2f} MB  {path.name}", flush=True)


def main(root):
    start = time.time()
    step, stl, pictures = root / "hardware/step/v2.4", root / "hardware/stl/v2.4", root / "docs/kits/pictures"
    for folder in (step, stl, pictures):
        folder.mkdir(parents=True, exist_ok=True)
    for name, make in {**MACHINED, **SHEET}.items():
        write_step(make(), step / f"HEMY2.4 - {name}.step")
    for name, (make, turn) in PRINTED.items():
        part = make()
        write_step(part, step / f"HEMY2.4 - {name}.step", exact_edges=False)
        write_stl(turn * part, stl / f"HEMY2.4 - {name}.stl")
    for name, make in ASSEMBLIES.items():
        write_step(make(), step / f"HEMY2.4 - {name}.step", exact_edges=False)
    latitude_scale.write(pictures)
    sliding_sheet.write(pictures)
    print(f"done in {time.time() - start:.0f} s")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[3])
