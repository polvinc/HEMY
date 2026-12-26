#!/usr/bin/env python3
"""Checks that a picture and a collision test do not show: python check_design.py. Stops with an error if one fails."""
import math
import sys

import build123d as bd

import calc as c
import model as m
import motors as k
import params as p
from sheet import holes

bad = 0


def ok(text, value, limit, more=True):
    global bad
    good = value >= limit - 1e-6 if more else value <= limit + 1e-6
    bad += not good
    print(f"{'ok ' if good else 'BAD'}  {text}: {value:.2f} (limit {limit:g})")


def sharp(s):
    """number of straight inside corners along the thickness (the shortest side of the part) without a radius"""
    b = s.bounding_box().size
    axis, t = min(((bd.Axis.X, b.X), (bd.Axis.Y, b.Y), (bd.Axis.Z, b.Z)), key=lambda q: q[1])
    return sum(1 for e in s.edges().filter_by(axis) if e.is_interior and abs(e.length - t) < 0.01 and e.geom_type == bd.GeomType.LINE and not smooth(s, e))


def smooth(s, e):
    """do the two faces of this edge meet without an angle"""
    f = [q for q in s.faces() if any(e.is_same(x) for x in q.edges())]
    c = e.position_at(0.5)
    return len(f) == 2 and f[0].normal_at(c).get_angle(f[1].normal_at(c)) < 1.0


if __name__ == "__main__":
    # thin nuts of the cone screws M8: thread outside the cheek or the ear, nut 4 mm
    for name, seat, face, l in (("yoke east", p.YK["x"], p.X_OUT, p.L_CONE), ("yoke west, ground", p.YK["x"], p.X_OUT, p.L_CONE_W), ("bar", p.BAR["x"], p.X_EAR, p.L_CONE)):
        ok(f"thread outside for the thin nut, {name}, mm", seat - p.TIP + l - face, 4.0)
    # thin nuts M12 of the pivot, 6 mm high, then the two flats for the spanner
    out = p.X_TILT - p.SET12 + p.L12 - p.X_OUT
    ok("cone screws M12: thread outside the cheek, for the nut of 6 mm and flats, mm", out, 9.0)
    # the shop reads a plain hole of a tap-drill size as a thread, but not a pocket less deep than 1.5 times its diameter
    taps = (2.5, 3.3, 4.2, 5.0, 6.8, 8.5, 10.2, 12.0, 14.0, 15.5, 17.5)       # M3 to M20, coarse
    plain = {}
    for ref, shape in m.shop().items():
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
            ok(f"plain hole {d:g} in {where}: distance to the next tap drill, mm", near, 0.099)
    # inside corners of the outlines and openings that a cutter must make: none sharp, 0.75 at least
    for ref, shape in m.shop().items():
        ok(f"PL-{ref.upper()}: sharp inside corners across the plate", sharp(shape), 0, False)
    # screws in blind or short threads
    inn = p.L_FOOT - (p.T_B02 - p.C_FOOT)
    ok("foot screws M6 x 16: mm in the cheek", inn, 9.0)
    ok("foot screws: full thread left behind the screw, mm (drawing PL-B03: 14 mm of full thread)", p.F_FOOT - inn, 1.0)
    ok("foot screws: hole below the full thread, mm", p.H_FOOT - p.F_FOOT, 3.0)
    ok("flange screws M5 x 20: mm in the mount", 20 - p.T_TILT, 6.0)
    ok("... and not more than", 20 - p.T_TILT, 7.5, False)
    ok("rim screws M6 x 20: mm in the flange", 20 - p.T_TILT, 6.0)
    ok("motor kit, screws M4 in the cheek, mm", k.IN_CHEEK, 4.0)
    strip = math.pi * 4 * 0.8 * (k.IN_CHEEK - 1.2) * 0.577 * 276          # N: thread of the cheek at the yield of 6061-T6, 1.2 mm of the length left out
    ok("... strength of this thread / pull of an M4 tightened to 1.5 N.m", strip / (1500 / (0.2 * 4)), 2.0)
    ok("... and they stay inside it, mm", p.T_CHEEK - k.IN_CHEEK, 0.2)
    ok("motor kit, screws M5 in the yoke, mm", k.IN_YOKE, 7.0)
    ok("... and the tap drill goes deeper by, mm", p.YOKE_M5["l"] - k.IN_YOKE, 2.0)
    ok("azimuth screw head to the plate of the motor, mm", -p.X_OUT - p.AXK8[2] - p.WHEEL_AZ["h"] - p.K8 - k.X_A, 0.8)
    # metal left round the seats of the pivot in the tilt plate, and between the hole of the shaft and its faces
    ok("tilt plate: metal beside the seat of the cone, mm", p.T_TILT / 2 - p.SEAT12[0] / 2, 1.5)
    ok("tilt plate: metal beside the hole of the shaft, mm", p.T_TILT / 2 - p.D_SHAFT_HOLE / 2, 3.5)
    ok("cone point M12 beside the shaft: its hole is wider by, mm", p.D_SET12 - p.D_SHAFT, 0.4)
    x = p.X_TILT - p.SET12 + p.L12 + p.H_WASH + p.H_SPR_P
    ok("pivot shaft: west end through its lock nut, mm", p.L_SHAFT - x - (p.X_TILT - p.SET12 + p.L12) - p.H_LOCK, 0.7)
    ok("springs of the pivot: not flat, share of their travel", p.S_SPR_P / p.SPR["12.5x6.2x0.7"][3], 0.85, False)
    # stack of the altitude wheel with free springs
    free = p.WIN - (2 * p.AXK[2] + p.WHEEL_ALT["h"] + p.H_THIN + p.N_SPR_ALT * 1.0)
    ok("room in the window of the yoke with free springs, mm", free, 0.5)
    up = p.W_THIN - (p.W_PUL + p.WHEEL_ALT["h"])
    ok("thin nut inside the slotted plate, mm", p.T_FORK - max(up, 0), 2.0)
    ok("thin nut above the pulley, so that it can still be turned back, mm", up, 0.5)
    ok("altitude wheel: from its flange to the side of the window, mm", p.YK["win"] - p.WHEEL_ALT["flange"] / 2, 2.0)
    # nut on top of the bar: it must have all its thread, and the rod must show
    ok("rod above the nut on top of the bar, mm", p.ROD_TOP - p.H_WASH - p.H_LOCK, 1.0)
    ok("... and not more than", p.ROD_TOP - p.H_WASH - p.H_LOCK, 1.5, False)
    # azimuth drive
    ok("azimuth wheel above the tripod plane, mm", p.Z_AZ - p.WHEEL_AZ["flange"] / 2, 0.5)
    ok("needle bearing of the azimuth above the tripod plane, mm", p.Z_AZ - p.AXK8[1] / 2, 0.5)
    ok("inside corner of the cheek to the azimuth plate, mm", 36.1 - p.R_LEG + p.Y_EAR, 1.0)
    for az in (-p.AZ - 0.5, 0, p.AZ + 0.5):
        length, lean = p.az_screw(az)[2], p.az_screw(az)[4]
        under = length - p.T_CHEEK / 2 - p.AXK8[2] - p.WHEEL_AZ["h"]                              # from the head to the axis of the nut, taken away from the screw
        end = p.L_AZ - (length + p.T_CHEEK / 2 + p.AXK8[2] + p.WHEEL_AZ["h"])
        t, h0 = p.SPR["16x8.2x0.9"][2:]
        nut = p.X_CHEEK - p.F816[2] - p.N_SPR_AZ * (t + h0 - p.S_SPR_AZ) - 8.0 - (p.X_CHEEK + p.T_CHEEK / 2 - length)       # lock nut to the axis of the barrel nut
        print(f"     azimuth {az:+.1f} deg: axis of the hole to the axis of the nut {length:.1f} mm, lean {lean:.2f} deg in the cheek")
        ok("azimuth screw: past the axis of its nut, mm", end, p.X_LOCK + p.H_LOCK8)
        ok("azimuth screw: from its lock nut to the barrel nut, mm", nut - p.D_NUT / 2, 0.8)
        ok("azimuth screw: lean in the cheek, deg", abs(lean), 0.5, False)
    # clamp screw in the tongue
    ok("clamp screw M4 x 20: mm of thread behind the saw cut", 20 - 1.0 - (p.Y_CL - 0.5 - p.Y_TONGUE) - 1.0, 6.0)
    # stops of the three rods
    for l, s, a, b, lo, hi, tip in p.rod_stops():
        print(f"     rod {l:g}, sleeve {s:g}: stops at {lo:.1f} and {hi:.1f} deg")
        ok(f"rod {l:g}: low stop below its range by, deg", a - lo, 0.8)
        ok(f"rod {l:g}: high stop above its range by, deg", hi - b, 0.3)      # 0.4 mm of rod
        ok(f"rod {l:g}: tip above the tripod plane at the high stop, mm", tip, 0.5)
    ok("the altitude motor may stay up to the high stop of the middle rod, deg", k.LAT_ALT, p.rod_stops()[1][5])
    # preload against the largest pull with a gust, also while the wheel turns against the friction of the pivot
    for lat in c.LATS:
        pull = -c.strut_forces(lat)[2]
        ok(f"lat {lat}: altitude preload / largest pull with gust", c.preload() / pull, 1.25)
        ok(f"lat {lat}: ... and with the friction of the pivot", c.preload() / (pull + 1000 * c.pivot_friction() / p.strut(lat)[1]), 1.25)
        ok(f"lat {lat}: load on a pivot cone with gust / its springs", c.cone_loads(lat) / c.pivot_preload(), 0.5, False)
    # friction of the azimuth plate, both faces, at the lowest friction assumed, against a gust. The screw holds it as well
    low, up = c.ring_table(c.hold_force(p.S_SPR_HOLD))[0][0][2], c.washer_face(c.hold_force(p.S_SPR_HOLD))
    ok("azimuth: friction of both faces at 0.06 / gust", 0.06 * (low + up) / c.GUST, 1.25)
    ok("azimuth: springs of the screw / force of a gust without any friction", p.spring_force("16x8.2x0.9", p.S_SPR_AZ) / (1000 * c.GUST / abs(p.Y_AZ)), 1.25)
    # hole to edge in the two plates
    for name, plate, pts in (("tripod plate", m.b01(False), [(p.R_TRI * math.cos(math.radians(a)), p.R_TRI * math.sin(math.radians(a)), p.TAP["M6"]) for a in p.A_TRI] + [(*q, p.TAP["M6"]) for q in p.HOLD] + [(p.X_PIN, p.Y_NUT, p.RING_N[1] + p.FIT)]),
                             ("azimuth plate", m.b02(), [(p.X_FOOT, y, 11.0) for y in p.Y_FOOT])):
        s = m.one(plate, name)
        top = s.faces().filter_by(bd.Axis.Z).sort_by(bd.Axis.Z)
        out = max((q for q in top if abs(q.center().Z - top[0].center().Z) < 0.01), key=lambda q: q.area).outer_wire()
        z = top[0].center().Z
        for x, y, d in pts:
            thin = d > 10                         # the clamped hole of the azimuth nut, and the counterbores, which are only 4.6 deep
            ok(f"{name}, metal from the hole ({x:.0f}, {y:.0f}) of {d:g} to the outside, mm", out.distance_to(bd.Vertex(x, y, z)) - d / 2, 1.2 if thin else 5.0)
    print("all good" if not bad else f"{bad} BAD")
    sys.exit(bad > 0)
