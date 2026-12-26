#!/usr/bin/env python3
"""HEMY Polar Base Light: the finite element study of cad/README.md, to do it again.

    python fe_study.py make 48 bolts DIR          # writes DIR/fe_48_bolts.step and one study for each load: alt, side, twist, weight
    cd DIR && cad step solve fe_48_bolts.step --study st_48_bolts_alt.json --out out_48_bolts_alt        # CalculiX, about half a minute
    python fe_study.py read 48 bolts DIR          # stiffness at the flange, highest stress of each part

bolts: the mount flange touches the tilt plate only on six circles of 11 mm round its M5 screws: the bad case, used for the pages.
cone:  on six circles of 20 mm, the pressure cone of the screws. full: on its whole face, the upper limit.

The model: aluminium parts of model.py at this latitude, cone points as glued pins of 5 mm, threaded rod with its core diameter, needle bearing and nut 1 as
one solid ring. Everything that touches is glued, the tripod is rigid, small movements, no preload, no play. Threads, needles and the real cone contact are not
in it. `post` stands for the flange of the mount and carries the load, `foot` is the tripod head: they are not parts of the base.
Loads: alt and side 70 N.m, twist 44 N.m, each as two forces of 1000 N; weight 1000 N down.
Needs build123d, numpy, meshio, and the program `cad` (pip install cad, 0.11 or later) for `make` and for the solver."""
import json
import math
import os
import subprocess
import sys

import params as p

LOADS = {"alt": 70.0, "side": 70.0, "twist": 44.0, "weight": 1.0}


def make(lat, var, out):
    import build123d as bd
    p.T_FILM = 0.0                                            # the cloth has no thickness here: B02 lies on B01
    p.Z1 = p.T_B01
    p.Z2 = p.Z1 + p.T_B02
    import model as m
    T, S, parts, tip = m.frame_t(lat), m.frame_s(lat), [], 1.5

    def add(s, name):
        s = s if len(s.solids()) != 1 else s.solids()[0]
        s.label = name
        parts.append(s)

    def pin(x, sx, gap, thread):                              # point in the seat, then the thread
        return m.cyl_x(5.0, sx * (x - tip), sx * (x + gap)) + m.cyl_x(p.TAP["M8"], sx * (x + gap), sx * (x + gap + thread))

    def filled(s, x):                                         # the cone seat, filled, with the hole of the pin
        for sx in (-1, 1):
            s = s + m.cyl_x(7.3, sx * x, sx * (x - 5.2)) - m.cyl_x(5.0, sx * (x - tip), sx * (x + 1))
        return s

    add(m.b01(), "B01")
    add(m.b02(), "B02")
    add(m.b03(), "B03W")
    add(bd.mirror(m.b03(), bd.Plane.YZ), "B03E")
    xb, xa, L, f1 = p.YK["x"], p.BAR["x"], p.strut(lat)[0], p.YK["floor"][1]
    add(T * filled(m.b04(), p.X_TILT), "B04")
    add(S * filled(m.b05(), xb), "B05")
    add(S * (bd.Pos(0, 0, L) * (filled(m.b06(), xa) - m.cyl(5.06, -30, 30))), "B06")
    for sx, n in ((-1, "W"), (1, "E")):
        add(bd.Pos(0, p.Y_P, p.Z_P) * pin(p.X_TILT, sx, p.X_CHEEK - p.X_TILT, 12.0), "pinP" + n)
        add(bd.Pos(0, p.Y_B, p.Z_B) * pin(xb, sx, p.X_CHEEK - xb, 12.0), "pinB" + n)
        add(T * (bd.Pos(0, p.N_A, 0) * pin(xa, sx, 13.8 - xa, p.X_EAR - 13.8)), "pinA" + n)
    add(S * m.cyl(5.06, f1 + p.H_PACK, L + p.BAR["w"]), "screw")                                          # its end above the bar carries nothing: left out
    ring = [(19, f1, f1 + 4, 7.0), (12, f1 + 4, f1 + p.H_PACK, 7.0), (10, f1 + p.H_PACK, f1 + p.H_PACK + 5, 5.06)]
    add(S * sum((m.cyl(a, b, c) - m.cyl(d, 0, 60) for a, b, c, d in ring[1:]), m.cyl(*ring[0][:3]) - m.cyl(7.0, 0, 60)), "stack")
    post = m.cyl(64, 0 if var == "full" else 0.4, 19) + m.box(-22, 22, -22, 22, 19, 39) + m.box(-20, 20, -20, 20, 39, 89) + m.box(-22, 22, -22, 22, 89, 109)
    if var != "full":
        for x, n in p.FLANGE:
            post = post + m.cyl(11 if var == "bolts" else 20, 0, 0.5, x, n)
    add(T * (bd.Pos(0, p.S_RA, p.U_FL) * post), "post")
    add(m.cyl(74, -2, 0) - m.cyl(12, -3, 1), "foot")
    c = bd.Compound(children=parts)
    c.label = "FE"
    os.makedirs(out, exist_ok=True)
    step = f"fe_{lat:g}_{var}.step"
    bd.export_step(c, os.path.join(out, step))

    # the faces that are held and loaded, found by their place
    def faces(part):
        r = subprocess.run(["cad", "step", "solve", step, "--occurrence", part, "--json"], cwd=out, capture_output=True, text=True)
        return json.loads(r.stdout)["faces"]

    a = math.radians(lat)
    N, U, X = (0, -math.sin(a), math.cos(a)), (0, math.cos(a), math.sin(a)), (1, 0, 0)
    F = (0, *p.tilt(lat, p.S_RA, p.U_FL))
    dot, neg = lambda q, r: sum(i * j for i, j in zip(q, r)), lambda v: tuple(-i for i in v)

    def side(direction, top):
        d = [(f["ref"], [f["center_mm"][i] - F[i] for i in range(3)]) for f in blocks if f["surface"] == "plane" and abs(f["area_mm2"] - 880) < 1]
        r = [ref for ref, q in d if dot(q, direction) > 20 and (dot(q, U) > 80) == top]
        assert len(r) == 1, r
        return r[0]

    blocks = faces("post")
    held = [f["ref"] for f in faces("foot") if f["surface"] == "plane" and f["center_mm"][2] < -1.9]
    push = lambda face, v, f=1000.0: {"faces": [face], "type": "force", "vector_N": [f * i for i in v]}
    loads = {"alt": [push(side(N, True), N), push(side(N, False), neg(N))], "side": [push(side(X, True), X), push(side(X, False), neg(X))],
             "twist": [push(side(X, False), N), push(side(neg(X), False), neg(N))], "weight": [push(side(q, False), (0, 0, -1), 500.0) for q in (X, neg(X))]}
    alu, steel = dict(name="6061-T6", E_MPa=69000, nu=0.33, yield_MPa=240), dict(name="steel", E_MPa=206000, nu=0.3, yield_MPa=640)
    mats = {q.label: {"material": steel if q.label[:3] == "pin" or q.label in ("screw", "stack") else alu} for q in parts}
    for k, v in loads.items():
        json.dump({"fixtures": [{"faces": held, "type": "fixed"}], "loads": v, "parts": mats, "mesh": {"size_mm": 5.0}, "margin": 1.5}, open(os.path.join(out, f"st_{lat:g}_{var}_{k}.json"), "w"), indent=1)
    print(step, "and", len(loads), "studies in", out)


def read(lat, var, out):
    import meshio
    import numpy as np
    a = math.radians(lat)
    X, N, U = np.array([1.0, 0, 0]), np.array([0, -math.sin(a), math.cos(a)]), np.array([0, math.cos(a), math.sin(a)])
    F = np.array([0, *p.tilt(lat, p.S_RA, p.U_FL)])
    for k, moment in LOADS.items():
        d = os.path.join(out, f"out_{lat:g}_{var}_{k}")
        if not os.path.exists(d + "/result.vtu"):
            continue
        m, r = meshio.read(d + "/result.vtu"), json.load(open(d + "/result.json"))
        r = r.get("measurements", r)
        part = np.concatenate([q for q, c in zip(m.cell_data["part"], m.cells) if c.type.startswith("tetra")]).ravel().astype(int)
        tet = np.concatenate([c.data[:, :4] for c in m.cells if c.type.startswith("tetra")])
        i = np.unique(tet[part == [q["name"] for q in r["parts"]].index("post")])
        q = m.points[i] - F
        h = q @ U
        i = i[(h > 1) & (h < 19.01) & (np.linalg.norm(q - np.outer(h, U), axis=1) < 32.5)]              # the flange disc: its movement as one rigid body
        q, A = m.points[i] - F, np.zeros((3 * len(i), 6))
        for j in range(3):
            A[j::3, j] = 1
        A[0::3, 4], A[0::3, 5], A[1::3, 3], A[1::3, 5], A[2::3, 3], A[2::3, 4] = q[:, 2], -q[:, 1], -q[:, 2], q[:, 0], q[:, 1], -q[:, 0]
        s = np.linalg.lstsq(A, m.point_data["displacement"][i].ravel(), rcond=None)[0]
        turn = s[3:] @ {"alt": X, "side": -N, "twist": -U, "weight": X}[k]
        if k != "weight":
            print(f"{k:6s} {moment / turn:8.0f} N.m/rad, {turn / moment * 206265:.2f} arcsec for 1 N.m")
        else:
            print(f"{k:6s} flange moves by {np.linalg.norm(s[:3]):.3f} mm for 1000 N")
        print("       highest stress, MPa: " + ", ".join(f"{q['name']} {q['peak_MPa']:.0f}" for q in r["parts"] if q["name"] not in ("post", "foot")))


if __name__ == "__main__":
    {"make": make, "read": read}[sys.argv[1]](float(sys.argv[2]), sys.argv[3], sys.argv[4])
