#!/usr/bin/env python3
"""Writes the files of the order page: step/, stl/ (printed parts, lying as they are printed) and the complete base.
The machined parts lie flat with one corner at zero, as they are sent to the shop. The two M5 threads of PL-B05 for the altitude motor are made at
home and are not in it. The complete base shows them.
    python export.py [b05 p04 complete ...]     then: python3 tools/step_names.py, python3 tools/step_colors.py and python drawings.py"""
import os
import sys

import build123d as bd

import electronics_box as box
import hood
import model as m
import motors as k
import sensors

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PRINTED = {**{n: f for n, f in m.PARTS.items() if n[0] == "p"}, "p17": box.p17, "p18": box.p18, "p19": hood.p19, "p20": m.p20, "p23": sensors.p23, "p24": sensors.p24, "p25": sensors.p25}
LIE = {**getattr(box, "LIE", {}), "PL-P04": (180, 0, 0), "PL-P19": (180, 0, 0), "PL-P21": (90, 0, 0), "PL-P22": (0, 90, 0), "PL-P24": (180, 0, 0), "PL-P25": (180, 0, 0)}      # how a printed part lies on the bed of the printer, if not as it is drawn

if __name__ == "__main__":
    for d in ("step", "stl"):
        os.makedirs(os.path.join(ROOT, d), exist_ok=True)
    shop = {**m.shop(), **k.shop()}
    asked = sys.argv[1:] or [*shop, *PRINTED, "complete"]
    for ref in asked:
        if ref == "complete":
            continue
        s = shop[ref] if ref in shop else PRINTED[ref]()
        name = s.label
        s = s.solids()[0] if len(s.solids()) == 1 else s
        s.label = name
        bd.export_step(s, os.path.join(ROOT, "step", name + ".step"))
        if ref in PRINTED:
            q = bd.Rot(*LIE.get(name[:6], (0, 0, 0))) * s
            b = q.bounding_box()
            c = b.center()
            bd.export_stl(bd.Pos(-c.X, -c.Y, -b.min.Z) * q, os.path.join(ROOT, "stl", name + ".stl"), tolerance=0.01, angular_tolerance=0.1)
        print(name)
    if "complete" in asked:
        m.TEETH = m.MARKS = False      # plain cylinders in place of the teeth, a scale without its marks: a file five times smaller
        name = "HEMY Polar Base complete at 48 deg"
        c = bd.Compound(children=[s for s, g in m.assembly(48.0, 0.0) + k.assembly(48.0, 0.0) + box.assembly(48.0, 0.0) + hood.assembly(48.0, 0.0) + sensors.assembly(48.0, 0.0)])
        c.label = "HEMY Polar Base"
        bd.export_step(c, os.path.join(ROOT, "step", name + ".step"))
        print(name)
