#!/usr/bin/env python3
"""HEMY Polar Base: how much stiffness do the four columns PL-K28 and the riser plate PL-B08 cost?

    python riser_study.py DIR           # writes the models and the studies in DIR, solves them (CalculiX, about half a minute) and gives the result

Two models: the tripod plate PL-B01 on the head of the tripod, then PL-B01 on its four columns and the riser plate. A stiff block on the four pads takes
70 N.m round each axis. The difference between the two is what the columns add: it goes on top of realistic.py, which knows nothing of them.
Simplified: PL-B01 without its small holes, the spacers are plain tubes without stud and washer, everything that touches is glued, the head of the tripod is a rigid disc of 74. No preload, no play.
Needs build123d, numpy, meshio and the program `cad` (pip install cad, 0.11 or later)."""
import json
import math
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import params as p

ALU, STEEL = dict(name="6061-T6", E_MPa=69000, nu=0.33, yield_MPa=240), dict(name="steel", E_MPa=206000, nu=0.3, yield_MPa=350)
STIFF = dict(name="stiff", E_MPa=2060000, nu=0.3, yield_MPa=640)
AXES = {"x": (1, 66.2), "y": (0, 97.0), "z": (0, 97.0)}            # axis of the moment: the pair of side faces that is pushed, and their distance
PER = {"altitude": 206265 / 35800, "side": 206265 / 51400}         # arcsec for 1 N.m without the columns: realistic.py, middle, mount with eight screws
LAT = 48.0


def make(name, out):
    import build123d as bd
    import model as m
    import motors as k
    x, t, parts, z = p.X_PLATE, p.X_TONGUE, [], 0.0

    def add(s, n):
        s = max(s.solids(), key=lambda q: q.volume)
        s.label = n
        parts.append(s)

    s = m.prism(m.both([(x, p.Y_N), (x, 14.5), (35.0, 14.5), (35.0, -11.0), (x, -11.0), (x, p.Y_S), (t, p.Y_S), (t, p.Y_TONGUE)]), 0, p.T_B01)
    s += m.cyl(26, 0, p.BOSS["top"])
    s -= m.cyl(p.TAP["3/8"], -1, 30)
    for w in p.WINDOWS_B01:
        s -= m.prism(w, -1, 30) + m.prism(m.mirrored(w)[::-1], -1, 30)
    add(s, "B01")
    s = m.box(-x, x, p.Y_S, p.Y_N, 18, 40)
    for _, sx, y0, y1 in p.TAPE:
        s += m.box(*sorted((sx * (x - p.W_TAPE + 2), sx * (x - 2))), y0 + 1.5, y1 - 1.5, p.T_B01, 18.5)
    add(s, "post")
    if name == "riser":
        z = p.Z_HEAD
        for i, (cx, cy) in enumerate(p.COL):
            add(bd.Pos(cx, cy, 0) * (m.hexa(p.SPACER["af"], z + p.T_B08, 0) - m.cyl(p.BORE_COL, -99, 9)), f"K28{i + 1}")
        s = m.prism([(x, p.Y_N), (-x, p.Y_N), (-x, p.Y_EAR), (x, p.Y_EAR)], z, -p.H_COL, p.R_PLATE) - m.cyl(p.TAP["3/8"], -99, 0)
        for q in p.COL:
            s -= m.cyl(p.BORE_COL, -99, 0, *q) + m.cyl(11.0, -99, z + p.C_B08, *q)
        add(s, "B08")
    add(m.cyl(74, z - 2, z) - m.cyl(12, z - 3, z + 1), "foot")
    c = bd.Compound(children=parts)
    c.label = "FE"
    bd.export_step(c, os.path.join(out, name + ".step"))

    def faces(part):
        r = subprocess.run(["cad", "step", "solve", name + ".step", "--occurrence", part, "--json"], cwd=out, capture_output=True, text=True)
        return [f for f in json.loads(r.stdout)["faces"] if f["surface"] == "plane"]

    foot, sides = faces("foot"), [f for f in faces("post") if abs(f["center_mm"][2] - 29) < 1.5]
    low = min(f["center_mm"][2] for f in foot)
    held = [f["ref"] for f in foot if f["center_mm"][2] < low + 0.01]
    push = {"x": (0, 0, 1), "y": (0, 0, -1), "z": (0, 1, 0)}
    for a, (i, arm) in AXES.items():
        ends = [max(sides, key=lambda f: s * f["center_mm"][i])["ref"] for s in (1, -1)]
        loads = [{"faces": [f], "type": "force", "vector_N": [s * v * 70000 / arm for v in push[a]]} for f, s in zip(ends, (1, -1))]
        mats = {q.label: {"material": STIFF if q.label in ("post", "foot") else STEEL if q.label.startswith("K28") else ALU} for q in parts}
        json.dump({"fixtures": [{"faces": held, "type": "fixed"}], "loads": loads, "parts": mats, "mesh": {"size_mm": 5.0}, "margin": 1.01},
                  open(os.path.join(out, f"{name}_{a}.json"), "w"), indent=1)


def solve(job):
    name, a, out = job
    r = subprocess.run(["cad", "step", "solve", name + ".step", "--study", f"{name}_{a}.json", "--out", f"out_{name}_{a}", "--json"], cwd=out, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"{name} {a}: " + r.stdout[-400:])


def turn(name, a, out):
    """rad for 1 N.m of the block above the pads, and the highest stress of each part at 70 N.m"""
    import meshio
    import numpy as np
    d = os.path.join(out, f"out_{name}_{a}")
    m, r = meshio.read(d + "/result.vtu"), json.load(open(d + "/result.json"))
    r = r.get("measurements", r)
    part = np.concatenate([q for q, c in zip(m.cell_data["part"], m.cells) if c.type.startswith("tetra")]).ravel().astype(int)
    tet = np.concatenate([c.data[:, :4] for c in m.cells if c.type.startswith("tetra")])
    i = np.unique(tet[part == [q["name"] for q in r["parts"]].index("post")])
    i = i[m.points[i][:, 2] > 18.6]
    q, A = m.points[i] - m.points[i].mean(0), np.zeros((3 * len(i), 6))
    for j in range(3):
        A[j::3, j] = 1
    A[0::3, 4], A[0::3, 5], A[1::3, 3], A[1::3, 5], A[2::3, 3], A[2::3, 4] = q[:, 2], -q[:, 1], -q[:, 2], q[:, 0], q[:, 1], -q[:, 0]
    s = np.linalg.lstsq(A, m.point_data["displacement"][i].ravel(), rcond=None)[0]
    return abs(s[3 + "xyz".index(a)]) / 70, {q["name"]: round(q["peak_MPa"]) for q in r["parts"] if q["name"][0] in "BK"}


if __name__ == "__main__":
    out = os.path.abspath(sys.argv[1])
    os.makedirs(out, exist_ok=True)
    for n in ("direct", "riser"):
        make(n, out)
    with ThreadPoolExecutor(6) as ex:
        list(ex.map(solve, [(n, a, out) for n in ("direct", "riser") for a in AXES]))
    more = {}
    for a in AXES:
        (t0, _), (t1, mpa) = turn("direct", a, out), turn("riser", a, out)
        more[a] = (t1 - t0) * 206265
        print(f"70 N.m round {a}: the columns and the riser plate add {more[a]:.2f} arcsec for 1 N.m. Highest stress, MPa: {mpa}")
    c = math.radians(LAT)
    for n, add in (("altitude", more["x"]), ("side", more["y"] * math.sin(c) ** 2 + more["z"] * math.cos(c) ** 2)):
        print(f"{n} at {LAT:g} deg: 1 N.m moves the aim by {PER[n]:.1f} arcsec without them, {PER[n] + add:.1f} with them ({206265 / (PER[n] + add):.0f} N.m/rad)")
