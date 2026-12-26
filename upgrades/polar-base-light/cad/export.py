#!/usr/bin/env python3
"""Writes the files of the order page: step/, stl/ (printed parts, lying as they are printed) and the complete base.
    python export.py            then: python3 tools/step_names.py and python drawings.py"""
import os

import build123d as bd

import model as m

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
FLIP = ("PL-P01", "PL-P02")      # printed with the large plain face on the bed

if __name__ == "__main__":
    for d in ("step", "stl"):
        os.makedirs(os.path.join(ROOT, d), exist_ok=True)
    for k, f in m.PARTS.items():
        s = f()
        s = s.solids()[0] if len(s.solids()) == 1 else s
        name = f().label
        s.label = name
        bd.export_step(s, os.path.join(ROOT, "step", name + ".step"))
        if k[0] == "p":
            q = bd.Rot(180, 0, 0) * s if name.startswith(FLIP) else s
            b = q.bounding_box()
            c = b.center()
            q = bd.Pos(-c.X, -c.Y, -b.min.Z) * q
            bd.export_stl(q, os.path.join(ROOT, "stl", name + ".stl"), tolerance=0.01, angular_tolerance=0.1)
        print(name)
    c = bd.Compound(children=[s for s, g in m.assembly(48.0, 0.0)])
    c.label = "HEMY Polar Base Light"
    bd.export_step(c, os.path.join(ROOT, "step", "HEMY Polar Base Light complete at 48 deg.step"))
