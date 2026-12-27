#!/usr/bin/env python3
"""The parts of the Polar Base Light for the 3D pictures of the review film: python export_model.py OUT.json

Every part is written in the frame of the body that carries it, so that the film can move it with the equations of params.py:
  fix   tripod plate and all that is screwed on it         nut     round nut of the azimuth screw, turns in the tripod plate
  az    azimuth plate and cheeks, turns round Z            azs     azimuth screw and wheel, turns round its own axis
  tilt  tilt plate, frame T of params.py                   yoke    yoke and what does not turn in it, frame S
  rod   threaded rod and bar, frame S, moves along w       wheel   altitude wheel, its nuts and its clip, frame S, turns round w
Python with build123d, as for cad/."""
import base64
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../../upgrades/polar-base-light/cad"))
import build123d as bd
import model as m
import motors as k
import params as p
from OCP.BRep import BRep_Tool
from OCP.BRepAdaptor import BRepAdaptor_Curve
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.GCPnts import GCPnts_QuasiUniformDeflection
from OCP.TopAbs import TopAbs_FACE, TopAbs_REVERSED
from OCP.TopExp import TopExp_Explorer
from OCP.TopLoc import TopLoc_Location
from OCP.TopoDS import TopoDS

LAT = 48.0
b64 = lambda a: base64.b64encode(a.tobytes()).decode()


def mesh(shape, tol=0.03):
    BRepMesh_IncrementalMesh(shape.wrapped, tol, False, 0.12, True)
    V, N, I, n0 = [], [], [], 0
    ex = TopExp_Explorer(shape.wrapped, TopAbs_FACE)
    while ex.More():
        f = TopoDS.Face(ex.Current())
        ex.Next()
        loc = TopLoc_Location()
        t = BRep_Tool.Triangulation_s(f, loc)
        if t is None:
            continue
        tr = loc.Transformation()
        v = np.array([(q.X(), q.Y(), q.Z()) for q in (t.Node(i).Transformed(tr) for i in range(1, t.NbNodes() + 1))])
        i = np.array([t.Triangle(j).Get() for j in range(1, t.NbTriangles() + 1)]) - 1
        if f.Orientation() == TopAbs_REVERSED:
            i = i[:, ::-1]
        c = np.cross(v[i[:, 1]] - v[i[:, 0]], v[i[:, 2]] - v[i[:, 0]])
        n = np.zeros_like(v)
        for q in range(3):
            np.add.at(n, i[:, q], c)
        n /= np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]
        V.append(v), N.append(n), I.append(i + n0)
        n0 += len(v)
    return np.concatenate(V).astype("f4"), np.concatenate(N).astype("f4"), np.concatenate(I).astype("u4")


def lines(shape):
    """the sharp edges, as pairs of points. Seams and tangent edges are left out"""
    mp = {}
    for f in shape.faces():
        for e in f.edges():
            mp.setdefault(hash(e), []).append((e, f))
    out = []
    for q in mp.values():
        e, fs = q[0][0].wrapped, [f for _, f in q]
        if BRep_Tool.Degenerated_s(e) or len(fs) < 2 or fs[0].is_same(fs[1]):
            continue
        c = BRepAdaptor_Curve(e)
        mid = c.Value((c.FirstParameter() + c.LastParameter()) / 2)
        ns = []
        for f in fs[:2]:
            q = f.normal_at(bd.Vector(mid.X(), mid.Y(), mid.Z()))
            ns.append(np.array([q.X, q.Y, q.Z]))
        if ns[0] @ ns[1] > math.cos(math.radians(12)):
            continue
        d = GCPnts_QuasiUniformDeflection(c, 0.03)
        pt = [d.Value(j) for j in range(1, d.NbPoints() + 1)]
        pt = [(q.X(), q.Y(), q.Z()) for q in pt]
        for a, b in zip(pt, pt[1:]):
            out += [a, b]
    return np.array(out, "f4").reshape(-1, 3)


def helix(d, z0, z1, pitch, ax="z", n=28):
    """thin line of a thread on a plain cylinder"""
    t = np.arange(0, (z1 - z0) / pitch, 1 / n)
    a = 2 * math.pi * t
    q = np.c_[d / 2 * np.cos(a), d / 2 * np.sin(a), z0 + pitch * t]
    return np.repeat(q, 2, axis=0)[1:-1].astype("f4")


def disc(kind, z, flip, s):
    """a real disc spring, pressed by s, large edge down unless flip"""
    De, Di, t, h0 = p.SPR[kind]
    h = h0 - s
    q = [(De / 2, 0), (De / 2, t), (Di / 2, h + t), (Di / 2, h)]
    if flip:
        q = [(r, h + t - y) for r, y in q]
    return bd.Pos(0, 0, z) * bd.revolve(bd.Plane.XZ * m.poly([(r, y, 0) for r, y in q]), bd.Axis.Z)


def pile(label):
    """the springs of the three places, stacked as build.md says. z = 0 at the first edge"""
    a, b = "12.5x6.2x0.7", "16x8.2x0.9"
    kind, n, s = (a, p.N_SPR_HOLD, p.S_SPR_HOLD) if "hold" in label else (a, p.N_SPR_ALT, p.S_SPR_ALT) if "altitude" in label else (b, p.N_SPR_AZ, p.S_SPR_AZ)
    t, h = p.SPR[kind][2], p.SPR[kind][3] - s
    return [disc(kind, i * (h + t), i % 2 == 1, s) for i in range(n)]


out = []


def put(shape, body, frame=None, rod=None, kit=0, thread=None):
    label = shape.label
    s = shape if frame is None else frame.inverse() * shape
    if "Disc springs" in label:                          # cones in place of the plain rings of the model
        c = s.bounding_box()
        q, y = pile(label), c.center()
        at = bd.Pos(c.min.X, y.Y, y.Z) * bd.Rot(0, 90, 0) if "azimuth" in label else bd.Pos(y.X, y.Y, c.min.Z - 0.1)
        if "azimuth" in label:
            at = bd.Pos(-0.1, 0, 0) * at
        M = [(mesh(at * d), lines(at * d)) for d in q]
        n0 = np.cumsum([0] + [len(a[0][0]) for a in M])
        v, n, i, e = np.concatenate([a[0][0] for a in M]), np.concatenate([a[0][1] for a in M]), np.concatenate([a[0][2] + n0[j] for j, a in enumerate(M)]).astype("u4"), np.concatenate([a[1] for a in M])
    else:
        v, n, i = mesh(s)
        e = lines(s)
    vol = float(s.volume)
    o = dict(name=label, body=body, kit=kit, rod=rod, v=b64(v), n=b64(n), i=b64(i), e=b64(e), vol=round(vol, 1), box=[[round(float(x), 2) for x in v.min(0)], [round(float(x), 2) for x in v.max(0)]])
    if thread is not None:
        o["h"] = b64(thread)
    out.append(o)
    print(f"{body:7s} {len(i):6d} tri {len(e)//2:6d} lines  {label}")


m.TEETH = True
T, S = m.frame_t(LAT), m.frame_s(LAT)
L = p.strut(LAT)[0]
SR = S * bd.Pos(0, 0, L)
ROD = ("PL-B06", "PL-H14", "PL-H10 Nut M6 under", "PL-H16", "PL-H11", "PL-P05", "PL-P16")
WHEEL = ("PL-H37", "PL-H21", "PL-P04", "PL-H48", "PL-H12")
AZS = ("PL-H18", "PL-H41", "PL-H31", "PL-H25")
x, y, _, ang, _ = p.az_screw(0.0)
hx = -(p.X_OUT + p.X_CHEEK) / 2
az_axis = bd.Pos(x, y, p.Z_AZ) * bd.Rot(0, 0, ang) * bd.Pos(-hx, 0, 0)
nut_axis = bd.Pos(p.X_PIN, p.Y_NUT, 0) * bd.Rot(0, 0, ang)
for s, g in m.assembly(LAT, 0.0, rim=False):
    n = s.label
    if n.startswith("PL-H44"):                          # the two pivot screws are tight in the tilt plate and turn with it
        put(s, "tilt", T)
    elif n.startswith("PL-H26"):
        put(s, "nut", nut_axis)
    elif g == "fixed":
        put(s, "fix")
    elif g == "azimuth" and n.startswith(AZS):
        th = None
        if n.startswith("PL-H18"):
            h = helix(8.02, 0, p.L_AZ - 0.5, p.PITCH_AZ)
            x0 = -p.X_OUT - p.AXK8[2] - p.WHEEL_AZ["h"] - p.WHEEL_AZ["hh"]
            th = np.c_[x0 + h[:, 2], h[:, 0], h[:, 1]].astype("f4")
        put(s, "azs", az_axis, thread=th)
    elif g == "azimuth":
        put(s, "az")
    elif g == "tilt":
        put(s, "tilt", T)
    elif n.startswith(ROD):
        if n.startswith(("PL-H14", "PL-H16 Stop", "PL-P05", "PL-P16", "PL-H11 Washer M6 above")):
            continue
        put(s, "rod", SR)
    elif n.startswith(WHEEL):
        put(s, "wheel", S)
    else:
        put(s, "yoke", S)
RODS = (*p.RODS, p.ROD_MOTOR)
# the rods with their sleeves; the last one is only for the altitude motor, frame of the bar (w = 0 on the axis of the bar)
top = p.BAR["w"]
for l, lo, hi, sl in RODS:
    r = m.cyl(6, top - l, top + p.ROD_TOP)
    r.label = f"PL-H14 Threaded rod M6 x {l:g}"
    put(r, "rod", rod=l, thread=helix(6.02, top - l + 0.3, top + p.ROD_TOP - 0.2, 1.0))
    q = bd.Pos(0, 0, top - l + 0.5) * m.nut(10, 6, p.H_LOCK)
    q.label = "PL-H16 Stop nut M6"
    put(q, "rod", rod=l)
    if sl:
        zn = -p.BAR["w"] - p.H6
        q = m.p05(sl)
        t = q.label
        q = bd.Pos(0, 0, zn - sl) * q
        q.label = t
        put(q, "rod", rod=l)
        q = m.ring(12, 6.4, zn - p.H_WASH, zn)
        q.label = "PL-H11 Washer M6 above the stop sleeve"
        put(q, "rod", rod=l)
# the motor kit
for s, g in k.assembly(LAT, 0.0):
    n = s.label
    if n == "PL-K02 Pulley GT2 16 teeth altitude":
        put(s, "pinion", S * bd.Pos(0, -k.C_ALT, 0), kit=1)
    elif g == "alt":
        put(s, "yoke", S, kit=1)
    elif n.startswith("PL-K02"):
        put(s, "pulley", bd.Pos(0, p.AZM["y"], p.AZM["z"]), kit=1)
    else:
        put(s, "az", kit=1)
par = {q: getattr(p, q) for q in ("Y_P", "Z_P", "Y_B", "Z_B", "N_A", "S_RA", "T_TILT", "U_FL", "X_PIN", "Y_AZ", "Z_AZ", "Y_NUT", "X_OUT", "X_CHEEK", "X_TILT", "WIN", "YK", "BAR", "HOLD", "RODS", "L_AZ", "ROD_TOP", "STOP_LOW", "H6", "PITCH", "PITCH_AZ", "FLANGE", "RIM", "Z1", "Z2", "T_B01", "YK_TOP")}
par.update(RODS=RODS, C_ALT=k.C_ALT, Y_AZM=p.AZM["y"], Z_AZM=p.AZM["z"])
json.dump(dict(par=par, parts=out), open(sys.argv[1], "w"), separators=(",", ":"))
print(len(out), "parts", round(os.path.getsize(sys.argv[1]) / 1e6, 1), "MB")
