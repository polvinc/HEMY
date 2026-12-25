"""HEMY Polar Base: writes every STEP and STL file and the two paper sheets. One command:

    python export.py                 # into the repository: upgrades/polar-base/step, stl and pictures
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
    "PB-B01 Tripod plate": model.b01,
    "PB-B02 Azimuth plate": model.b02,
    "PB-B03E Cheek east": lambda: model.cheek(True),
    "PB-B03W Cheek west": lambda: model.cheek(False),
    "PB-B04 Cradle": model.b04,
    "PB-B05 Yoke": model.b05,
    "PB-B06 Altitude hub, plain": lambda: model.b06(slits=False),
    "PB-B06 Altitude hub, with saw cuts": model.b06,
    "PB-B07 Cross pin": model.b07,
    "PB-B08 Azimuth cross nut, plain": lambda: model.b08(slit=False),
    "PB-B08 Azimuth cross nut, with slit": model.b08,
    "PB-B10 Tripod adapter EQ5-EQ6": adapters.b10,
    "PB-B10A Adapter bush M10 (EQ5)": lambda: adapters.bush("M10"),
    "PB-B10B Adapter bush M12 (EQ6)": lambda: adapters.bush("M12"),
    "PB-B11 Saddle plate (Vixen option)": adapters.b11,
    "PB-B12 Dovetail bar (Vixen option)": adapters.b12,
}
SHEET = {"PB-H03 Sliding sheet, cutting pattern": model.film}  # bought PTFE sheet, cut to this outline

# printed parts: function, turn that lays the part on the print bed
PRINTED = {
    "PB-P01 Altitude wheel": (model.p01, bd.Rot(180, 0, 0)),  # teeth down
    "PB-P02 Azimuth wheel": (model.p02, bd.Rot(0, -90, 0)),
    "PB-P03 Brake flag": (model.p03, bd.Rot(0, 90, 0)),
    "PB-P04 Azimuth pulley": (model.p04, bd.Rot(0, 90, 0)),
    "PB-P05 Azimuth belt cover": (model.p05, bd.Rot(0, -90, 0)),
    "PB-P06 Altitude belt cover": (model.p06, bd.Rot(0, 0, 0)),
    "PB-P07 Azimuth cover": (model.p07, bd.Rot(180, 0, 0)),
    "PB-P08 Tension hook": (model.p08, bd.Rot(0, 0, 0)),
    "PB-P10 Latitude scale": (model.p10, bd.Rot(0, 90, 0)),
    "PB-P11 Latitude pointer": (model.p11, bd.Rot(0, -90, 0)),
    "PB-P12 Centring rings": (model.p12, bd.Rot(0, 0, 0)),
    "PB-P15 Azimuth switch block": (end_switches.p15, bd.Rot(90, 0, 0)),  # south face down, with AZ- on the bed
    "PB-P16 Nut bar": (end_switches.p16, bd.Rot(90, 0, 0)),  # nut pockets up
    "PB-P17 Pressure pad": (end_switches.p17, bd.Rot(0, 90, 0)),
    "PB-P18 Switch cam with pointer": (end_switches.p18, bd.Rot(0, -90, 0)),  # outer face down
    "PB-P13 Controller box": (controller_box.box, bd.Rot(0, 0, 0)),
    "PB-P14 Controller lid": (controller_box.lid, bd.Rot(0, 0, 0)),
}
ASSEMBLIES = {
    "Polar Base at 48 deg, by hand, complete": lambda: model.assembly(48, kit=False),
    "Polar Base at 48 deg, with motor kit, complete": lambda: model.assembly(48, kit=True),
}


def file_names(whole):
    """names of the parts inside an assembly: B01_tripod_plate of model.py becomes PB-B01 Tripod plate, as its file.
    A bought part has no file: H05_nut_springs becomes PB-H05 Nut springs"""
    files = {name.split()[0]: name for name in (*MACHINED, *PRINTED)}  # PB-B06, PB-B08: the last one, with the cuts
    for part in whole.children:
        code, words = f"PB-{part.label}".split("_", 1)
        part.label = files.get(code, f"{code} {words[0].upper()}{words[1:].replace('_', ' ')}")
    return whole


def write_step(shape, path, exact_edges=True):
    """neutral header, no name of a person and a fixed date. exact_edges = False leaves out the
    second description of each edge (its curve on the surface): the shape is the same, the file about half as big"""
    shape.label = path.stem  # name of the part in the STEP file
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
    step, stl, pictures = root / "step", root / "stl", root / "pictures"
    for folder in (step, stl, pictures):
        folder.mkdir(parents=True, exist_ok=True)
    for name, make in {**MACHINED, **SHEET}.items():
        write_step(make(), step / f"{name}.step")
    for name, (make, turn) in PRINTED.items():
        part = make()
        write_step(part, step / f"{name}.step", exact_edges=False)
        write_stl(turn * part, stl / f"{name}.stl")
    for name, make in ASSEMBLIES.items():
        write_step(file_names(make()), step / f"{name}.step", exact_edges=False)
    latitude_scale.write(pictures)
    sliding_sheet.write(pictures)
    print(f"done in {time.time() - start:.0f} s")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1])
