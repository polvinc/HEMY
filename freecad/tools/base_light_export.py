#!/usr/bin/env python3
"""Polar Base Light, first step: every shape of the Python model (upgrades/polar-base-light/cad), for base_light_library.py and base_light_check.py.

    python3.12 base_light_export.py FOLDER      # needs build123d 0.13.0, as the model itself. About half a minute

FOLDER gets one .brep for each shape, in the axes of its moving group (index.json), and the place of every shape at some latitudes and azimuths (poses.json)."""
import functools, json, os, sys
from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../upgrades/polar-base-light/cad"))
import build123d as bd, controller_box as box, model as m, motors as k, params as p
m.pulley, k.pulley, k.motor = (lambda f: lambda q: f(tuple(q.items())))(functools.lru_cache(lambda q, f=m.pulley: f(dict(q)))), functools.lru_cache(k.pulley), functools.lru_cache(k.motor)
# latitude, azimuth, motors: both rods by hand, the three rods with motors, both ends
POSES = ((48, 0, False), (48, 0, True), (30.5, -6.5, True), (40, 3, True), (47.8, 6.5, False), (50.9, -6.5, True), (55, 6.5, True), (60.5, -3, False))
WHEEL_AZ, WHEEL_ALT = ("PL-H18", "PL-H41", "PL-H25", "PL-H31"), ("PL-H37", "PL-H21", "PL-P04", "PL-H48", "PL-H12 Disc springs altitude")
ROD = ("PL-H14", "PL-P05", "PL-P16", "PL-H11 Washer M6 above the stop sleeve", "PL-H16 Stop nut")

def shapes(lat, az, motors):
    return m.assembly(lat, az, rod=p.rod_motor(lat) if motors else p.rod_length(lat)) + (k.assembly(lat, az, altitude=lat <= 50.91) if motors else [])

def places(q):
    out = []
    for s, g in shapes(*q):
        b, c = s.bounding_box(), s.center(bd.CenterOf.MASS)
        out.append([s.label, s.volume, [c.X, c.Y, c.Z], [b.min.X, b.max.X, b.min.Y, b.max.Y, b.min.Z, b.max.Z]])
    return dict(latitude=q[0], azimuth=q[1], motors=q[2], shapes=out)

def frames():
    """group -> its axes at 48 degrees, azimuth 0. The names are those of monture.py"""
    S, T, L = m.frame_s(48), m.frame_t(48), p.strut(48)[0]; x, y, _, ang, _ = p.az_screw(0); one = bd.Location()
    return dict(q1=one, q2=bd.Pos(p.X_PIN, p.Y_NUT, 0) * bd.Rot(0, 0, ang), q3=one, q4=bd.Pos(x, y, p.Z_AZ) * bd.Rot(0, 0, ang), q5=T, q5r=T, q6=S, q7=S, q8=S * bd.Pos(0, 0, L), qm1=S, qm2=one)

def group(n, g):
    if g == "strut": return "q6" if n.startswith(("PL-B05", "PL-H15")) else "q7" if n.startswith(WHEEL_ALT) else "q8"
    if g == "azimuth": return "q5" if n.startswith("PL-H44") else "q4" if n.startswith(WHEEL_AZ) else "q3"
    if g == "tilt": return "q5r" if n.startswith("PL-H35") else "q5"
    return {"fixed": "q2" if n.startswith("PL-H26") else "q1", "alt": "qm1", "az": "qm2"}[g]

def main(out):
    os.makedirs(out, exist_ok=True); F = frames(); index = []
    def add(s, g):
        n = s.label; axes = "q8" if g in ("q8a", "q8b", "q8c") else g; s = F[axes].inverse() * s; f = f"{len(index):03d}.brep"
        bd.export_brep(s, os.path.join(out, f)); index.append(dict(label=n, group=g, file=f, volume=s.volume))
    for rod, key in ((91.0, "q8a"), (111.0, "q8b"), (104.0, "q8c")):
        for s, g in m.assembly(48, 0, rod=rod):
            if s.label.startswith(ROD): add(s, key)
            elif rod == 91.0: add(s, group(s.label, g))
    for s, g in k.assembly(48, 0, altitude=True, azimuth=True): add(s, group(s.label, g))
    json.dump(index, open(os.path.join(out, "index.json"), "w"), indent=0)
    for n, f in {**m.PARTS, "b03": m.cheek_flat, "p13": box.p13, "p14": box.p14}.items(): bd.export_brep(f(), os.path.join(out, n + ".brep"))      # the parts of base_light.py, for REF
    with ProcessPoolExecutor(4) as e: json.dump(list(e.map(places, POSES)), open(os.path.join(out, "poses.json"), "w"))
    print(len(index), "shapes,", len(POSES), "poses")

if __name__ == "__main__": main(sys.argv[1])
