#!/usr/bin/env python3
"""The motor kit on the base: python check_motors.py LAT AZ [slide]
Overlaps with every part of the base and of the kit, zone of the telescope and of the mount (see check_envelope.py), tripod plane.
slide: the altitude motor pushed 1 mm toward the wheel or away from it (+1 or -1), to try the ends of its slots.
Teeth are plain cylinders here: the meshing pairs are left out. `python check_motors.py teeth` looks at the real teeth."""
import itertools
import math
import sys

import build123d as bd

import model as m
import motors as k
import params as p
from check_collision import THREADS, boxes_touch

PAIRS = THREADS + [("PL-P07", "PL-P01"), ("PL-P07", "PL-K01"), ("PL-K02", "PL-K01"), ("PL-K07", "PL-K01"), ("PL-K06", "PL-P07"), ("PL-K06", "PL-K01"),
                   ("PL-K08", "PL-K09"), ("PL-K03", "PL-K02"), ("PL-K03", "PL-P02"), ("PL-K05", "PL-K01")]


def volume(q):
    return 0.0 if q is None else sum(x.volume for x in q) if isinstance(q, (list, tuple)) else q.volume


def zone(lat, az, shapes):
    a, r = math.radians(lat), math.radians(az)
    tele, flange, low, side = (0, ""), (0, ""), (99, ""), (-99, "")
    for s in shapes:
        for v in s.tessellate(0.15, 0.2)[0]:
            x, y = v.X * math.cos(r) - v.Y * math.sin(r), v.X * math.sin(r) + v.Y * math.cos(r)
            dy, dz = y - p.Y_P, v.Z - p.Z_P
            n, u = -dy * math.sin(a) + dz * math.cos(a) - p.S_RA, dy * math.cos(a) + dz * math.sin(a) - p.U_FL
            d = math.hypot(x, n)
            if n > 0:
                tele = max(tele, (d, s.label))
            if u > 0.3:                    # at 20 deg a corner of the azimuth motor reaches 0.1 mm above this plane
                flange = max(flange, (d, s.label))
            if abs(x) > 78:
                side = max(side, (n, s.label))
            if math.hypot(v.X, v.Y) < 75:
                low = min(low, (v.Z, s.label))
    return tele, flange, low, side


def check(lat, az, slide=0.0):
    m.TEETH = False
    alt = lat <= 51.51
    kit = [s for s, g in k.assembly(lat, az, altitude=alt)]
    if slide:
        S, rot = m.frame_s(lat), bd.Rot(0, 0, -az)
        d = (rot * (S * bd.Pos(0, slide, 0))).position - (rot * S).position
        move = ("PL-K01 Alt", "PL-K05 Alt", "PL-P07", "PL-K06", "PL-K07 Motor screw M3 x 8 altitude")
        q = [bd.Pos(*d) * s if s.label.startswith(move) else s for s in kit]
        for a, b in zip(q, kit):
            a.label = b.label
        kit = q
    base = [s for s, g in m.assembly(lat, az, mount=True)]
    every, bb, bad = kit + base, [], []
    bb = [s.bounding_box() for s in every]
    for i in range(len(kit)):
        for j in range(i + 1, len(every)):
            a, b = every[i].label, every[j].label
            if any((a.startswith(x) and b.startswith(y)) or (b.startswith(x) and a.startswith(y)) for x, y in PAIRS) or not boxes_touch(bb[i], bb[j]):
                continue
            v = volume(every[i] & every[j])
            if v > 0.05:
                bad.append((round(v, 1), a, b))
    return kit, bad, zone(lat, az, kit)


def teeth():
    """real teeth of pinion and wheel, flat, over one tooth of travel: overlap in mm2 at the drawn distance and with the play taken out"""
    g = p.GEAR
    face = lambda pts: bd.make_face(bd.Polyline(*[bd.Vector(*q, 0) for q in pts], close=True))
    W = face(m.gear_pts(g["zw"], g["xw"]))
    for d in (0.0, -0.12, 0.4):
        worst, gap = 0.0, 99.0
        for i in range(8):
            t = 36.0 * i / 8
            P = bd.Pos(0, -k.C_ALT - d, 0) * bd.Rot(0, 0, t) * face(m.gear_pts(g["zp"], g["xp"], turn=18.0))
            w = bd.Rot(0, 0, -t * g["zp"] / g["zw"]) * W
            q = P & w
            worst = max(worst, 0.0 if q is None else sum(f.area for f in q) if isinstance(q, (list, tuple)) else q.area)
            gap = min(gap, P.distance_to(w))
        print(f"centre {k.C_ALT + d:.2f} mm: largest overlap {worst:.3f} mm2, smallest gap {gap:.3f} mm")
    # the whole parts, with neck, hub and hand knob. The wheel may sit a little lower or higher on its nut
    m.TEETH = True
    P0, bad = k.p07(), 0
    S = m.frame_s(48.0)
    wheel = next(s for s, g in m.assembly(48.0, 0.0) if s.label.startswith("PL-P01"))
    W0 = S.inverse() * wheel                              # the wheel in the frame of the yoke, as it stands on the base
    for d, dw in ((0.0, 0.0), (-0.12, 0.0), (0.4, 0.0), (0.0, -0.5), (0.0, 0.5)):
        v = 0.0
        for i in range(4):
            t = 36.0 * i / 4
            v = max(v, volume(bd.Pos(0, -k.C_ALT - d, 0) * bd.Rot(0, 0, t) * P0 & bd.Pos(0, 0, dw) * bd.Rot(0, 0, -t * g["zp"] / g["zw"]) * W0))
        bad += v > 0.02
        print(f"whole parts, centre {k.C_ALT + d:.2f} mm, wheel {dw:+.1f} mm: largest overlap {v:.3f} mm3")
    return bad


if __name__ == "__main__":
    if sys.argv[1] == "teeth":
        sys.exit(bool(teeth()))
    lat, az = float(sys.argv[1]), float(sys.argv[2])
    kit, bad, (tele, flange, low, side) = check(lat, az, float(sys.argv[3]) if len(sys.argv) > 3 else 0.0)
    print(f"lat {lat:g} az {az:g}: {len(kit)} parts of the kit, {len(bad)} overlaps")
    for b in bad:
        print("   ", *b)
    print(f"   telescope side r {tele[0]:.1f} (limit 78.5) {tele[1]}; above the flange plane r {flange[0]:.1f} (limit 57) {flange[1]}")
    print(f"   beside |x| > 78: {side[0]:.1f} mm from the upper side (limit 0) {side[1]}; lowest inside r 75: z {low[0]:.1f} {low[1]}")
    sys.exit(bool(bad) or tele[0] > 78.5 or flange[0] > 57 or side[0] > 0 or low[0] < 0)
