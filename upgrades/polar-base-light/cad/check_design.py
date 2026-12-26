#!/usr/bin/env python3
"""Checks that a picture and a collision test do not show: python check_design.py. Stops with an error if one fails."""
import math
import sys

import build123d as bd

import calc as c
import model as m
import params as p
from sheet import holes

bad = 0


def ok(text, value, limit, more=True):
    global bad
    good = value >= limit if more else value <= limit
    bad += not good
    print(f"{'ok ' if good else 'BAD'}  {text}: {value:.2f} (limit {limit:g})")


if __name__ == "__main__":
    # lock nuts of the cone screws: thread outside the cheek or the ear, nut 4 mm
    for name, seat, face in (("pivot", p.X_TILT, p.X_OUT), ("yoke", p.YK["x"], p.X_OUT), ("bar", p.BAR["x"], p.X_EAR)):
        ok(f"thread outside for the thin nut, {name}, mm", seat - p.TIP + p.L_CONE - face, 4.0)
    # the shop reads a plain hole of a tap-drill size as a thread, but not a pocket less deep than 1.5 times its diameter
    taps = (2.5, 3.3, 4.2, 5.0, 6.8, 8.5, 10.2, 12.0, 14.0, 15.5, 17.5)       # M3 to M20, coarse
    plain = {}
    for ref in ("b01", "b02", "b03", "b04", "b05", "b06"):
        shape = m.PARTS[ref]()
        for q in (q for axis in ((1, 0, 0), (0, 1, 0), (0, 0, 1)) for q in holes(shape, axis)):
            for d, lo, hi in q.steps:
                if d not in p.TAP.values():
                    l, refs = plain.get(d, (0.0, set()))
                    plain[d] = max(l, hi - lo), refs | {"PL-" + ref.upper()}
    for d, (l, refs) in sorted(plain.items()):
        near, where = min(abs(d - t) for t in taps), ", ".join(sorted(refs))
        if near < 0.15 and l < 1.5 * d:
            ok(f"plain pocket {d:g} in {where} has the size of a tap drill, but not the depth for a thread, mm", l, 1.5 * d, False)
        else:
            ok(f"plain hole {d:g} in {where}: distance to the next tap drill, mm", near, 0.15)
    # screws in blind or short threads
    ok("foot screws M6 x 16: mm in the cheek", 16 - (p.T_B02 - 4.6), 9.0)
    ok("foot screws: good thread left at the bottom, mm", 17.5 - 6.0 - (16 - (p.T_B02 - 4.6)), 0.5)
    ok("flange screws M5 x 16: mm in the mount", 16 - (p.T_TILT - 4.5), 7.5, False)
    # stack of the altitude wheel with free springs
    free = p.WIN - (p.H_PACK + p.H6 + (p.Z_WHEEL[1] - p.H6 + 0.1) + p.H6 + p.N_SPR_ALT * 1.0 + p.H_WASH + p.T_FILM)
    ok("room in the window of the yoke with free springs, mm", free, 0.5)
    # ring under the rod end: it stops the roll round the azimuth screw. A roll of 360 deg = one pitch = 86 arcmin of azimuth
    gap = 2 * p.H_WASH + (p.ROD["B"] - p.ROD["C"]) / 2 - p.REST["h"]
    ok("ring under the rod end: gap to its flat face, mm", gap, 0.05)
    turn = math.degrees(p.PITCH / abs(p.Y_AZ)) * 60 / 360
    ok("azimuth lost when the rod end rolls from one side to the other, arcmin", 2 * math.degrees(math.atan(gap / (p.REST["D"] / 2))) * turn, 0.8, False)
    ok("... the same with a gap of 0.3 mm", 2 * math.degrees(math.atan(0.3 / (p.REST["D"] / 2))) * turn, 1.1, False)
    # rim of the wheel over the floor of the yoke, wheel resting on its nut. Real washers and nuts take up to 0.8 mm of it
    ok("altitude wheel: its rim above the floor of the yoke, mm", p.H_PACK + p.H6 - (p.H6 - 0.1) + p.Z_WHEEL[0], 0.9)
    # nut on top of the bar: it must have all its thread, and the rod must show
    ok("rod above the nut on top of the bar, mm", p.ROD_TOP - p.H_WASH - p.H_LOCK, 1.0)
    ok("... and not more than", p.ROD_TOP - p.H_WASH - p.H_LOCK, 1.5, False)
    # leg of the cheek over the south edge of the tripod plate, from 4 deg of azimuth on. Tolerances take up to 0.6 mm of it
    ok("leg of the cheek above the tripod plate, mm", p.Z1 + p.LEG - p.T_B01, 0.7)
    ok("azimuth knob above the tripod plane, mm", p.Z_AZ - p.R_KNOB, 0.5)
    # lower rim of the wheel (chamfer 1 mm) against the corners R3 of the window, wheel resting on its nut: 0.2 mm lower than drawn
    cx, cw, w0 = p.YK["win"] - 3.0, p.YK["floor"][1] + 3.0, p.YK["floor"][1] + p.H_PACK + 0.3 + p.Z_WHEEL[0] - 0.2
    rim = [(p.R_WHEEL - 1.0 + i / 20, w0 + i / 20) for i in range(21)]
    ok("altitude wheel: from its rim to the corner of the window, mm", min(3.0 - math.hypot(max(x - cx, 0), max(cw - w, 0)) for x, w in rim), 0.3)
    # stops of the three rods
    L = lambda a: p.strut(a)[0]
    for l, a, b, s in p.RODS:
        lats = [x / 10 for x in range(100, 750)]
        lo = next(x for x in lats if L(x) + p.BAR["w"] - l + 6.5 <= p.YK["floor"][0])
        hi = next(x for x in lats if L(x) - p.BAR["w"] - p.H6 - s <= p.YK_TOP)
        tip = p.strut_point(hi, 0, L(hi) + p.BAR["w"] - l)[1] - 3 * math.sin(math.radians(abs(p.strut(hi)[2])))
        print(f"     rod {l:g}, sleeve {s:g}: stops at {lo:.1f} and {hi:.1f} deg")
        ok(f"rod {l:g}: low stop below its range by, deg", a - lo, 0.8)
        ok(f"rod {l:g}: high stop above its range by, deg", hi - b, 0.4)
        ok(f"rod {l:g}: tip above the tripod plane at the high stop, mm", tip, 0.5)
    # azimuth screw in the rod end
    for az in (-p.AZ - 0.5, 0, p.AZ + 0.5):
        r = math.radians(az)
        x, y = -(p.X_OUT - 6) * math.cos(r) - p.Y_AZ * math.sin(r) * -1, -(p.X_OUT - 6) * math.sin(r) * -1 + p.Y_AZ * math.cos(r)
        d = math.hypot(x - p.X_PIN, y - p.Y_AZ) + 6 + p.AXK[2]
        inn = p.L_AZ - (d - p.ROD["h"])
        print(f"     azimuth {az:+.1f} deg: {inn:.1f} mm of the screw in the rod end")
        ok("azimuth screw: thread in the rod end, mm", inn, 2.5)
        ok("azimuth screw: left before the end of the thread, mm (build.md: file the tip if needed)", p.ROD["l"] - inn, 0.0)
        nut = p.L_AZ - (p.AXK[2] + p.T_CHEEK + p.AXK[2] + p.N_SPR_AZ * (1.0 - p.S_SPR_AZ) + 6.0) - inn
        ok("azimuth screw: from the lock nut to the rod end, mm", nut, 0.4)
    # preload against the largest pull with a gust
    for lat in c.LATS:
        ok(f"lat {lat}: altitude preload / largest pull with gust", -c.preload(3 if lat >= 43 else 4) / c.strut_forces(lat)[2], 1.25)
    # friction of the azimuth plate, both faces, at the lowest friction assumed, against a gust
    low, up = c.ring_table(c.hold_force(p.S_SPR_HOLD))[0][0][2], c.washer_face(c.hold_force(p.S_SPR_HOLD))
    ok("azimuth: friction of both faces at 0.06 / gust", 0.06 * (low + up) / c.GUST, 1.25)
    # hole to edge in the tripod plate
    b1 = m.b01()
    out = max(b1.faces().filter_by(bd.Axis.Z).sort_by(bd.Axis.Z)[0:1], key=lambda f: f.area).outer_wire()
    for x, y in [(p.R_TRI * math.cos(math.radians(a)), p.R_TRI * math.sin(math.radians(a))) for a in p.A_TRI] + list(p.HOLD) + [(p.X_PIN, p.Y_AZ)]:
        ok(f"tripod plate, hole ({x:.0f}, {y:.0f}) to the edge, mm", out.distance_to(bd.Vertex(x, y, 0)), 8.5)
    print("all good" if not bad else f"{bad} BAD")
    sys.exit(bad > 0)
