#!/usr/bin/env python3
"""Writes the files of the order page: step/, stl/ (printed parts, lying as they are printed) and the complete base.
    python export.py [p07 b05 complete ...]     then: python3 tools/step_names.py and python drawings.py"""
import os
import sys

import build123d as bd

import controller_box as box
import model as m
import motors as k

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
LIE = {"PL-P01": (180, 0, 0), "PL-P02": (180, 0, 0), **k.LIE, **getattr(box, "LIE", {})}      # on the bed of the printer

if __name__ == "__main__":
    for d in ("step", "stl"):
        os.makedirs(os.path.join(ROOT, d), exist_ok=True)
    parts = {**m.PARTS, **k.PARTS, "p13": box.p13, "p14": box.p14}
    for ref in sys.argv[1:] or list(parts):
        if ref == "complete":
            continue
        f = parts[ref]
        s = f()
        s = s.solids()[0] if len(s.solids()) == 1 else s
        name = f().label
        s.label = name
        bd.export_step(s, os.path.join(ROOT, "step", name + ".step"))
        if ref[0] == "p":
            q = bd.Rot(*LIE.get(name[:6], (0, 0, 0))) * s
            b = q.bounding_box()
            c = b.center()
            q = bd.Pos(-c.X, -c.Y, -b.min.Z) * q
            bd.export_stl(q, os.path.join(ROOT, "stl", name + ".stl"), tolerance=0.01, angular_tolerance=0.1)
        print(name)
    if not sys.argv[1:] or "complete" in sys.argv[1:]:
        m.TEETH = False      # plain cylinders in place of the teeth: a file five times smaller
        for name, motors in (("HEMY Polar Base Light complete at 48 deg", False), ("HEMY Polar Base Light with motors complete at 48 deg", True)):
            c = bd.Compound(children=[s for s, g in m.assembly(48.0, 0.0) + (k.assembly(48.0, 0.0) if motors else [])])
            c.label = name.split(" complete")[0].split(" at ")[0]
            bd.export_step(c, os.path.join(ROOT, "step", name + ".step"))
