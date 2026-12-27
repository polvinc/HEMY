#!/usr/bin/env python3
"""HEMY Polar Base Light: the finite element study of cad/README.md, to do it again.

    python fe_study.py make 48 m5 DIR          # writes DIR/fe_48_m5.step and one study for each load: alt, side, twist, weight
    cd DIR && cad step solve fe_48_m5.step --study st_48_m5_alt.json --out out_48_m5_alt        # CalculiX, about half a minute
    python fe_study.py read 48 m5 DIR          # stiffness at the flange, highest stress of each part
    python fe_study.py service 48 m5 DIR       # upper limit of the stress in use: the four loads added up
    python fe_study.py use 48 m5 DIR 10.7 20 105 useA      # one real load, 10.7 kg at 20 cm with the mount turned by 105 deg: solve st_48_m5_useA.json

m5:   the mount flange touches the tilt plate only on six circles of 11 mm round its M5 screws: the v2.0 flange, the bad case.
rim:  the same, and two circles of 13 mm round the rim screws M6: the flange PW-01 of the Power kit.
full: on its whole face, the upper limit.

The model: aluminium parts of model.py at this latitude, points of the cone screws and pivot screws as glued pins, threaded rod with its core diameter, needle
bearing and hub of the wheel as solid rings. The azimuth plate is glued to the tripod plate only on the four pads, the cheeks to it only on circles of
15 mm round the foot screws. Everything that touches is glued, the tripod is rigid, small movements, no preload, no play. Threads, needles, clamp screws and
the real contact of cones and bushes are not in it. `post` stands for the flange of the mount and carries the load, `foot` is the tripod head: they are not parts of the base.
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
    p.RELIEF, p.CLAMP_B["a"], p.BOSS["r"] = 0.0, (), 500.0      # small steps and holes left out
    p.D_BN = 12.0                      # the hole of the azimuth nut touches the edge of the tripod head: smaller here, it carries nothing in this study
    p.T_FILM = 0.0                                            # the PTFE sheet has no thickness here: B02 lies on B01
    p.Z1 = p.T_B01
    p.Z2 = p.Z1 + p.T_B02
    import model as m
    T, S, parts, tip = m.frame_t(lat), m.frame_s(lat), [], 1.5
    X0, X1, X2 = p.X_CHEEK, p.X_OUT, p.X_TILT

    def add(s, name):
        s = max(s.solids(), key=lambda q: q.volume)
        s.label = name
        parts.append(s)

    def pin(x, sx, gap, thread):                              # point in the seat, then the thread
        return m.cyl_x(5.0, sx * (x - tip), sx * (x + gap)) + m.cyl_x(p.TAP["M8"], sx * (x + gap), sx * (x + gap + thread))

    def filled(s, x):                                         # the cone seat, filled, with the hole of the pin
        for sx in (-1, 1):
            s = s + m.cyl_x(7.3, sx * x, sx * (x - 5.2)) - m.cyl_x(5.0, sx * (x - tip), sx * (x + 1))
        return s

    add(m.b01(), "B01")
    gap = m.box(-60, 60, -40, 50, p.Z1 - 1, p.Z1 + 0.4)       # B02 touches B01 only on the pads
    for name, sx, y0, y1 in p.TAPE:
        gap -= m.box(*sorted((sx * (p.X_PLATE - p.W_TAPE), sx * 60)), y0, y1, p.Z1 - 1, p.Z1 + 0.4)
    s = m.b02() - gap
    for sx in (-1, 1):
        for y in p.Y_FOOT:                                    # the foot screws fill their holes
            s += m.cyl(11.2, p.Z1 + 0.5, p.Z2, sx * p.X_FOOT, y)
    add(s, "B02")
    s = m.b03()
    for (y, z), d in [((p.Y_B, p.Z_B), 7.0)] + [(q, 3.4) for q in p.CHEEK_M4]:
        s += m.cyl_x(d, -X1, -X0, y, z)
    for y in p.Y_FOOT:
        s += m.cyl(5.1, p.Z2, p.Z2 + p.H_FOOT + 0.1, -p.X_FOOT, y)
    s -= m.cyl_x(p.TAP["M8"], -99, 0, p.Y_B, p.Z_B)
    a, b, q = p.Y_P, p.Z_P, p.SLIT
    s += m.cyl_x(12.2, -X1, -X0, a, b)                         # the bush, as aluminium, slit like the cheek. The clamp screw is left out
    s += m.along(4.6, 12.5, -p.X_FOOT, a - 14, q["zm"], (0, 1, 0)) + m.along(4.6, 6.9, -p.X_FOOT, a + 1.5, q["zm"], (0, 1, 0))
    s -= m.cyl_x(10.0, -99, 0, a, b) + m.box(-99, 0, a - q["w"] / 2, a + q["w"] / 2, q["low"] - 1, b)
    gap = m.box(-60, -20, -36.15, 45, p.Z2 - 1, p.Z2 + 0.4)
    for y in p.Y_FOOT:
        gap -= m.box(-60, -20, y - 7.5, y + 7.5, p.Z2 - 2, p.Z2 + 2)
    s = m.one(s - gap, "cheek")
    add(s, "B03W")
    add(bd.mirror(s, bd.Plane.YZ), "B03E")
    s, xb, xa, L, f1 = m.b04(), p.YK["x"], p.BAR["x"], p.strut(lat)[0], p.YK["floor"][1]
    add(T * (s & m.box(-X2, X2, -8.5, 99, -7, 7)), "B04")
    add(S * filled(m.b05(False), xb), "B05")
    add(S * (bd.Pos(0, 0, L) * (filled(m.b06(), xa) + m.cyl(5.2, -6, 6) - m.cyl(5.06, -30, 30))), "B06")
    for sx, n in ((-1, "W"), (1, "E")):
        q = m.cyl_x(p.TAP["M8"], sx * (X2 - 13), sx * X2) + m.cyl_x(10.0, sx * X2, sx * X1)
        add(bd.Pos(0, p.Y_P, p.Z_P) * q, "pinP" + n)
        add(bd.Pos(0, p.Y_B, p.Z_B) * pin(xb, sx, X0 - xb, p.T_CHEEK), "pinB" + n)
        add(T * (bd.Pos(0, p.N_A, 0) * pin(xa, sx, p.X_FORK - xa, p.X_EAR - p.X_FORK)), "pinA" + n)
    add(S * m.cyl(5.06, p.W_PUL, L + p.BAR["w"]), "screw")                                          # its end above the bar carries nothing: left out
    add(S * (m.ring(17.6, 8.6, f1, p.W_PUL) + m.ring(20, 5.06, p.W_PUL, p.W_HUB)), "stack")
    post = m.cyl(64, 0 if var == "full" else 0.4, 19) + m.box(-22, 22, -22, 22, 19, 39) + m.box(-20, 20, -20, 20, 39, 89) + m.box(-22, 22, -22, 22, 89, 109)
    if var != "full":
        for x, n in p.FLANGE:
            post = post + m.cyl(11, 0, 0.5, x, n)
    if var == "rim":
        for x, n in p.RIM:
            post = post + (m.cyl(13, 0, 0.5, x, n) & m.cyl(64, -1, 1))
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
        json.dump({"fixtures": [{"faces": held, "type": "fixed"}], "loads": v, "parts": mats, "mesh": {"size_mm": 4.0}, "margin": 1.5}, open(os.path.join(out, f"st_{lat:g}_{var}_{k}.json"), "w"), indent=1)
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


def use(lat, var, out, kg, cm, ra, name):
    """writes the study st_LAT_VAR_NAME.json: the whole load in use, weight of mount and telescope and a gust that adds to it. Solve it like the others"""
    import numpy as np
    import calc as c
    a = math.radians(lat)
    X, N, U = np.array([1.0, 0, 0]), np.array([0, -math.sin(a), math.cos(a)]), np.array([0, math.cos(a), math.sin(a)])
    M, g = c.com(lat, ra, c.mass_at(lat, kg, cm / 100), cm / 100)
    W = M * c.G
    T = np.cross(g - np.array([0, *p.tilt(lat, p.S_RA, p.U_FL)]) - 29 * U, [0, 0, -W]) / 1000
    T *= 1 + c.GUST / np.linalg.norm(T)
    loads = []
    for k, axis, arm in (("alt", X, 70 * U), ("side", N, 70 * U), ("twist", U, 44 * X), ("weight", None, None)):
        study = json.load(open(os.path.join(out, f"st_{lat:g}_{var}_{k}.json")))
        f = W / 1000 if axis is None else 1000 * (T @ axis) / (np.cross(arm, study["loads"][0]["vector_N"]) @ axis)
        loads += [{**q, "vector_N": [f * i for i in q["vector_N"]]} for q in study["loads"]] if abs(f) > 1e-6 else []
    json.dump({**study, "loads": loads}, open(os.path.join(out, f"st_{lat:g}_{var}_{name}.json"), "w"), indent=1)
    print(f"{lat:g} deg, {kg:g} kg at {cm:g} cm, RA {ra:g}: {np.linalg.norm(T):.0f} N.m and {W:.0f} N")


def service(lat, var, out):
    """highest stress in use: weight of mount and telescope with a gust, the worst of the cases of calc.py. The von Mises stresses of the four loads are added
    at each point, each one scaled to the real load. The real stress is never higher than this sum"""
    import meshio
    import numpy as np
    import calc as c
    a = math.radians(lat)
    axes = {"alt": np.array([1.0, 0, 0]), "side": np.array([0, -math.sin(a), math.cos(a)]), "twist": np.array([0, math.cos(a), math.sin(a)])}
    P = np.array([0, *p.tilt(lat, p.S_RA, p.U_FL)]) + 29 * axes["twist"]                              # the weight pulls here in the study
    vm = {}
    for k, load in LOADS.items():
        m = meshio.read(os.path.join(out, f"out_{lat:g}_{var}_{k}", "result.vtu"))
        vm[k] = m.point_data["von_mises"] / (1000.0 if k == "weight" else load)
    part = np.concatenate([q for q, b in zip(m.cell_data["part"], m.cells) if b.type.startswith("tetra")]).ravel().astype(int)
    tet = np.concatenate([b.data[:, :4] for b in m.cells if b.type.startswith("tetra")])
    names = [q["name"] for q in json.load(open(os.path.join(out, f"out_{lat:g}_{var}_alt", "result.json")))["measurements"]["parts"]]
    gust, worst, big = c.GUST * np.sqrt(sum(vm[k] ** 2 for k in axes)), {}, 0.0                      # the gust from its worst direction
    for name, h, W, g in c.cases(lat):
        M = np.cross(g - P, [0, 0, -W]) / 1000
        big = max(big, np.linalg.norm(M) + c.GUST)
        s = sum(abs(M @ v) * vm[k] for k, v in axes.items()) + W * vm["weight"] + gust
        for i, n in enumerate(names):
            if n not in ("post", "foot"):
                worst[n] = max(worst.get(n, (0,)), (float(s[np.unique(tet[part == i])].max()), name, h))
    print(f"{lat:g} deg, in use: up to {big:.0f} N.m at the flange, weight and gust. Highest stress, MPa, at most: " + ", ".join(f"{n} {q[0]:.0f}" for n, q in worst.items()))
    n = max((n for n in worst if n[0] == "B"), key=lambda n: worst[n][0])
    print("       ", n, worst[n])


if __name__ == "__main__":
    {"make": make, "read": read, "service": service, "use": use}[sys.argv[1]](float(sys.argv[2]), *sys.argv[3:5], *map(float, sys.argv[5:8]), *sys.argv[8:])
