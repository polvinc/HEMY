#!/usr/bin/env python3
"""Checks that a picture and a collision test do not show: python check_design.py. Stops with an error if one fails."""
import math
import sys

import build123d as bd

import calc as c
import hood
import model as m
import motors as k
import params as p
import sensors
from sheet import holes

bad = 0


def upright_holes(s):
    """(x, y, diameter, distance from the axis to the nearest face that is not a step of less than 1 mm) of every hole along Z"""
    out, faces = {}, s.faces()
    for f in faces.filter_by(bd.GeomType.CYLINDER):
        ax = f.axis_of_rotation
        if not f.radius or f.radius > 8.5 or abs(ax.direction.Z) < 0.999:
            continue
        c, b = f.center(), f.bounding_box()
        q = ax.position + ax.direction * (c - ax.position).dot(ax.direction)
        if f.normal_at(c).dot(c - q) > 0:
            continue
        key = (round(q.X, 2), round(q.Y, 2), round(2 * f.radius, 2), round(b.min.Z, 1))
        out[key] = (b, out.get(key, (0, 0))[1] + f.area / (2 * math.pi * f.radius * b.size.Z))
    for (x, y, d, _), (b, share) in out.items():
        if share < 0.6:                                         # a rounded corner, not a hole
            continue
        axis, near = bd.Edge.make_line((x, y, b.min.Z + 0.05), (x, y, b.max.Z - 0.05)), 99.0
        for f in faces:
            if f.bounding_box().size.Z < 1 or f.geom_type == bd.GeomType.PLANE and abs(f.normal_at().Z) > 0.99:
                continue
            if f.geom_type in (bd.GeomType.CYLINDER, bd.GeomType.CONE) and abs(f.axis_of_rotation.direction.Z) > 0.999 and math.hypot(f.axis_of_rotation.position.X - x, f.axis_of_rotation.position.Y - y) < 0.05:
                continue
            near = min(near, f.distance_to(axis))
        yield x, y, d, near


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
    for name, seat, face, l in (("yoke", p.YK["x"], p.X_OUT, min(p.L_CONE, p.L_CONE_W)), ("bar", p.BAR["x"], p.X_EAR, p.L_CONE)):
        ok(f"thread outside for the thin nut, {name}, mm", seat - p.TIP + l - face, 4.0)
    # the shop reads a plain hole of a tap-drill size as a thread, but not a pocket less deep than 1.5 times its diameter
    taps = (2.5, 3.3, 4.2, 5.0, 6.8, 8.5, 10.2, 12.0, 14.0, 15.5, 17.5)       # M3 to M20, coarse
    plain = {}
    for ref, shape in {**m.shop(), **k.shop()}.items():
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
    for ref, shape in {**m.shop(), **k.shop()}.items():
        ok(f"PL-{ref.upper()}: sharp inside corners across the plate", sharp(shape), 0, False)
    # screws in blind or short threads
    inn = p.L_FOOT - (p.T_B02 - p.C_FOOT)
    ok("foot screws M6 x 12: mm in the cheek", inn, 8.5)
    ok("foot screws: full thread left behind the screw, mm (drawing PL-B03)", p.F_FOOT - inn, 1.0)
    ok("foot screws: hole below the full thread, mm", p.H_FOOT - p.F_FOOT, 2.9)
    tip, deep = c.hold_thread(), p.L_TAP6 - 1.0        # the last turn is not a full one
    ok(f"hold-down screws M6 x {p.L_HOLD:.0f}: mm in the tripod plate, at least the diameter", tip, 6.0)
    ok("... the same with washers of 1.6 mm (DIN)", c.hold_thread(1.6), 6.0)
    ok("... force that would shear this thread / largest force in the accident", c.thread_shear(tip) / c.hold_accident(), 3.0)
    ok("... thread left below their tip, mm", deep - tip, 1.0)
    ok("hold-down springs: pressed by this part of their height", p.S_SPR_HOLD / p.SPR["12.5x6.2x0.7"][3], 0.75, False)
    inn5, inn6 = p.L_FLANGE - p.T_TILT - p.H_WASH5, p.L_FLANGE - p.T_TILT - 2 * p.H_WASH
    ok("flange screws M5 x 25 with two washers of 1.0: mm in the mount", inn5, 6.0)
    ok("... and not more than", inn5, 7.5, False)
    ok("rim screws M6 x 25 with two washers of 1.2: mm in the flange", inn6, 6.0)
    ok("... and not more than", inn6, 7.5, False)
    ok("motor kit, screws M4 in the cheek, mm", k.IN_CHEEK, 4.0)
    strip = math.pi * 4 * 0.8 * (k.IN_CHEEK - 1.2) * 0.577 * 276          # N: thread of the cheek at the yield of 6061-T6, 1.2 mm of the length left out
    ok("... strength of this thread / pull of an M4 tightened to 1.5 N.m", strip / (1500 / (0.2 * 4)), 2.0)
    ok("... and they stay inside it, mm", p.T_CHEEK - k.IN_CHEEK, 0.2)
    ok("motor kit, screws M5 in the yoke, mm: at least the diameter", k.IN_YOKE, 5.0)
    ok("... and the tap drill goes deeper by, mm", p.YOKE_M5["l"] - k.IN_YOKE, 1.0)
    ok("... metal between the west one and the hole of the rod, mm", p.YOKE_M5["x"][0] - 2.5 - p.D_FLOOR / 2, 2.0)
    ok("... metal between the east one and the cone seat, mm", math.hypot(p.YK["v"] - p.YOKE_M5["l"] - 1.2, 0) , 1.2)
    ok("plate PL-B07 to the flange of the azimuth wheel, mm", k.X_A - (-p.X_OUT - p.AXK8[2] - p.WHEEL_AZ["hh"]), 2.0)
    ok("screws M3 x 8 in the azimuth motor, mm", 8 - k.T_B07, 3.0)
    ok("... holes of the motor, drawn 4.5 deep: left behind the screw, mm", 4.5 - (8 - k.T_B07), 0.4)
    # the hood, and the metal round the slots and the threads of PL-B07
    edges = k.outline_b07().edges()
    rim = lambda y, z: min(e.distance_to(bd.Vertex(y, z, 0)) for e in edges)
    for y, z in k.motor_screws():
        ok(f"PL-B07 slot at ({y:.1f}, {z:.1f}): metal between its ends and the edge, mm", min(rim(y + s * k.TRAVEL, z) for s in (-1, 0, 1)) - 1.7, 2.4)
    for y, z in p.HOOD_M3:
        ok(f"PL-B07 thread M3 at ({y:g}, {z:g}): metal outside the thread, mm", min([rim(y, z)] + [math.dist((y, z), q) - r for q, r in [((p.Y_AZ, p.Z_AZ), 12.0), ((p.Y_B, p.Z_B), 9.0), ((k.Y_AZM, k.Z_AZM), 13.5)] + [(q, 2.25) for q in p.CHEEK_M4]]) - 1.5, 2.4)
    ok("hood: screws M3 x 8 in PL-B07, mm: at least the diameter", min(k.T_B07, 8 - hood.PAD["t"] - hood.PLAY), 3.0)
    ok("... they stop before the cheek by, mm", k.GAP_B07 + k.T_B07 - (8 - hood.PAD["t"] - hood.PLAY), 1.5)
    ok("hood: screw M4 x 10 in the east cheek, mm: at least the diameter", 10 - (hood.X_EAST - p.X_OUT), 4.0)
    ok("... and it stays inside it, mm", p.T_CHEEK - (10 - (hood.X_EAST - p.X_OUT)), 1.0)
    ok("tension of the altitude belt with the spacers of 5 mm: longer than free by, mm", k.C_ALT - k.belt_centre(k.BELT, p.WHEEL_ALT["z"], k.Z_PUL), 0.1)
    ok("... and not more than", k.C_ALT - k.belt_centre(k.BELT, p.WHEEL_ALT["z"], k.Z_PUL), 0.35, False)
    # the needle bearing of the azimuth and what is round it
    ok("needle bearing: play on the disc that centres it, mm", p.RING[0] - p.D_DISC, 0.2)
    ok("... and not more than", p.RING[0] - p.D_DISC, 0.4, False)
    ok("... the disc holds its upper washer over, mm", p.Z_DISC - (p.Z1 - 1.0), 0.5)
    ok("... and stays below the azimuth plate by, mm", p.Z1 - p.Z_DISC, 0.3)
    ok("... outside of its washers to the edges of both plates, mm", min(p.X_PLATE, p.Y_N, -p.Y_S, p.CUT * math.sqrt(0.5)) - p.RING[1] / 2, 0.8)
    for x, y in p.HOLD:
        ok(f"hold-down screw ({x:g}, {y:g}): metal of the disc outside its thread, mm", p.D_DISC / 2 - math.hypot(x, y) - 3.0, 1.5)
        ok("... its slot stays inside the needle bearing by, mm", p.RING[0] / 2 - math.hypot(x, y) - p.W_SLOT / 2, 1.0)
    a = 5.5                                                      # mm: counterbore of a foot screw, under the upper washer of the bearing, 1 mm of steel. Plate on a round edge, pressed by the needles
    q = max(t[1][1] for t in c.ring_table(c.hold_force(p.S_SPR_HOLD))[0])
    bend, stress = 5.3 / 1.3 / 64 * q * a**4 / (206000 / (12 * 0.91)), 3 * 3.3 / 8 * q * a**2
    ok("needle bearing over the counterbores of the foot screws: its washer bends by, mm", bend, 0.02, False)
    ok("... stress in this washer, MPa", stress, 300, False)
    ok("thread 3/8 in the tripod plate, mm: 1.5 times its diameter", p.L_TAP38, 14.2)
    ok("tongue: thickness round the azimuth nut, mm", p.Z_DISC - p.Z_TONGUE, 9.0)
    ok("... clamp screw M4: metal above and below its hole, mm", min(p.Z_DISC - p.Z_CL, p.Z_CL - p.Z_TONGUE) - 2.25, 2.5)
    # the home sensors
    for x, y in p.FLAG_M3:
        ok(f"azimuth flag, screw ({x:g}, {y:g}): from its thread to the needle bearing, mm", math.hypot(x, y) - 1.5 - p.RING[1] / 2, 2.0)
    ok("... screws M3 x 8: mm in PL-B01, at least the diameter", 8 - sensors.T_BASE, 3.0)
    ok("... and the bottom of their holes is deeper by, mm", p.L_FLAG_M3 - (8 - sensors.T_BASE), 1.0)
    ok("bracket of the sensor, screws M3 x 8: mm in PL-B02", 8 - sensors.T_BRK, 3.0)
    ok("... they stop above the needle bearing by, mm", p.T_B02 - (8 - sensors.T_BRK), 1.0)
    way = math.radians(p.AZ + 0.5) * sensors.R_AZ
    ok("azimuth flag: end of its blade to the plug of the sensor board at the stop, mm", -sensors.PLUG["y"][1] - way, 0.5)
    ok("... and it still fills the slot at the other end, mm past the sensor", math.radians(sensors.BLADE) * sensors.R_AZ - way - sensors.FORK["w"] / 2, 0.0)
    ok("altitude flag: it still fills the slot at the last latitude, deg", sensors.CAP["sector"] - (p.LAT[1] - sensors.HOME_ALT) - math.degrees(sensors.FORK["w"] / 2 / sensors.R_TIP), 0.0)
    for l, a_, b_, _ in p.RODS:
        ok(f"altitude home {sensors.HOME_ALT:g} deg: inside the range of the rod {l:g} by, deg", min(sensors.HOME_ALT - a_, b_ - sensors.HOME_ALT), 0.5)
    # the thin nut of the altitude springs
    ok("thin nut PL-H21: force that shears its thread / force of the springs", c.thin_nut() / c.preload(), 3.0)
    # altitude pivot
    ok("pivot: thread M8 in the tilt plate below the shoulder screw, mm", p.H_PIV - p.PIV["b"], 3.0)
    ok("pivot: metal of the cheek round the bush, mm", p.R_P - (p.PIV["bush"] + p.FIT) / 2, 2.0)
    ok("pivot: metal of the tilt plate beside the thread M8, mm", min(p.U_LOW, p.U_FL) - 4.0, 3.0)
    ok("pivot: play of the shoulder along its axis, mm", p.PIV["l"] - p.GAP - p.T_CHEEK, 0.3)
    ok("pivot: clamp screw M4 x 16, thread in the cheek, mm", 16 - p.R_P - p.SLIT["w"] / 2, 6.0)
    ok("pivot: metal between the slit and the thread of the foot screw, mm", p.Y_P - p.SLIT["w"] / 2 - p.Y_FOOT[2] - 3.0, 3.0)
    ok("pivot: thickness of the finger of the clamp, mm", p.R_P - p.SLIT["w"] / 2, 6.0)
    # stack of the altitude wheel with free springs
    free = p.WIN - (2 * p.AXK[2] + p.WHEEL_ALT["h"] + p.WHEEL_ALT["hh"] + p.H_THIN + p.N_SPR_ALT * 1.0)
    ok("room in the window of the yoke with free springs, mm", free, 0.5)
    up = p.W_THIN - p.W_HUB
    ok("thin nut inside the clip, mm", p.H_CLIP - max(up, 0), 2.0)
    ok("thin nut above the pulley, so that it can still be turned back, mm", up, 0.5)
    ok("altitude wheel: from its flange to the side of the window, mm", p.YK["win"] - p.WHEEL_ALT["flange"] / 2, 2.0)
    # nut on top of the bar: it must have all its thread, and the rod must show
    ok("rod above the nut on top of the bar, mm", p.ROD_TOP - p.H_WASH - p.H_LOCK, 1.0)
    ok("... and not more than", p.ROD_TOP - p.H_WASH - p.H_LOCK, 2.0, False)
    # azimuth drive
    ok("azimuth wheel above the top of the tripod, mm", p.Z_AZ - p.WHEEL_AZ["flange"] / 2 - p.Z_HEAD, 0.5)
    # counter nut of the azimuth screw
    q, f, (x0, x1) = p.CNT, p.CLIP22, p.counter_nut()
    ok("counter nut: width of the flat on the barrel nut, for the edge of the springs, mm", 2 * math.sqrt((p.D_NUT / 2) ** 2 - q["flat"] ** 2), 4.5)
    ok("... turns of thread left in the barrel nut", (p.D_NUT / 2 + q["flat"]) / p.PITCH_AZ, 6.0)
    ok("... its springs are pressed by this part of their height", p.compress("16x8.2x0.9", q["pre"] / q["n"]) / p.SPR["16x8.2x0.9"][3], 0.75, False)
    ok("... and by this part when they carry the largest friction of the plate, 600 N", p.compress("16x8.2x0.9", 600 / q["n"]) / p.SPR["16x8.2x0.9"][3], 0.75, False)
    ok("... thread of the screw M8 past the counter nut at the end of the travel, mm", p.L_AZ - (max(p.az_screw(a)[2] for a in (-p.AZ - .5, p.AZ + .5)) + p.T_CHEEK / 2 + p.AXK8[2] + p.WHEEL_AZ["h"] + p.WHEEL_AZ["hh"]), 1.0)
    ok("clip PL-P22: thread of its third screw in the plastic, mm", f["grip"][2] - f["af"] / 2 / math.cos(math.radians(f["grip"][0])), 4.0)
    ok("... plastic beside this thread, mm", min(f["grip"][1] + f["lip"], q["nut"] - 0.3 - f["grip"][1]) - p.TAP["M3"] / 2, 1.0)
    ok("clip PL-P22: plastic round the corners of the nut, mm", (f["d"] - f["af"] * 2 / math.sqrt(3)) / 2, 1.0)
    foot = [(x0 - f["back"]) * math.cos(math.radians(a)) + s * f["y"] * math.sin(math.radians(a)) + 1j * ((x0 - f["back"]) * math.sin(math.radians(a)) - s * f["y"] * math.cos(math.radians(a))) for a in (-p.AZ - .5, 0, p.AZ + .5) for s in (-1, 1)]
    c0, inside = complex(-p.X_TONGUE + p.R_PLATE, p.Y_TONGUE + p.R_PLATE), []
    for z in foot:
        z += complex(p.X_PIN, p.Y_NUT)
        inside.append(p.R_PLATE - abs(z - c0) if z.real < c0.real and z.imag < c0.imag else min(z.real + p.X_TONGUE, z.imag - p.Y_TONGUE))
    ok("... its set screws stand on the tongue: from their axis to the edge, mm", min(inside), 0.3)
    ok("azimuth belt: longer than free by, mm", k.C_AZ - k.belt_centre(k.BELT_AZ, p.WHEEL_AZ["z"], k.Z_PUL), 0.1)
    for l in (172.0, 176.0):
        ok(f"... a belt of {l:g}: the motor moves by, mm, inside its slots", abs(k.belt_centre(l, p.WHEEL_AZ["z"], k.Z_PUL) - k.C_AZ + 0.2268), k.TRAVEL - 0.5, False)
        ok("inside corner of the cheek to the azimuth plate, mm", 36.1 + p.SHIFT - p.R_LEG + p.Y_EAR, 1.0)
    for az in (-p.AZ - 0.5, 0, p.AZ + 0.5):
        length, lean = p.az_screw(az)[2], p.az_screw(az)[4]
        end = p.L_AZ - (length + p.T_CHEEK / 2 + p.AXK8[2] + p.WHEEL_AZ["h"] + p.WHEEL_AZ["hh"])
        t, h0 = p.SPR["16x8.2x0.9"][2:]
        nut = p.X_CHEEK - p.F816[2] - p.N_SPR_AZ * (t + h0 - p.S_SPR_AZ) - 8.0 - (p.X_CHEEK + p.T_CHEEK / 2 - length)       # lock nut to the axis of the barrel nut
        print(f"     azimuth {az:+.1f} deg: axis of the hole to the axis of the nut {length:.1f} mm, lean {lean:.2f} deg in the cheek")
        ok("azimuth screw: past the axis of its nut, mm", end, p.D_NUT / 2 + 1)
        ok("azimuth screw: from its lock nut to the clip of the counter nut, mm", nut + p.counter_nut()[0] - p.CLIP22["lip"], 0.6)
        ok("azimuth screw: lean in the cheek, deg", abs(lean), 0.5, False)
    # clamp screw in the tongue
    inn = 16 - (p.Y_CL + p.W_CL / 2 - p.NOTCH[1])
    ok("clamp screw M4 x 16: mm of thread behind the slit", inn, 5.5)
    ok("... and its hole goes deeper by, mm", 12 - p.W_CL / 2 - inn, 1.0)
    ok("... metal between the notch for its head and the hole of the azimuth nut, mm", math.dist((p.NOTCH[0] + p.NOTCH[2], p.NOTCH[1] - p.NOTCH[2]), (p.X_PIN, p.Y_NUT)) - p.NOTCH[2] - (p.D_BN + p.FIT) / 2, 2.0)
    # stops of the rods
    for l, s, a, b, lo, hi, tip in p.rod_stops():
        print(f"     rod {l:g}, stop {s:g} high: stops at {lo:.1f} and {hi:.1f} deg")
        ok(f"rod {l:g}: low stop below its range by, deg", a - lo, 0.8)
        ok(f"rod {l:g}: high stop above its range by, deg", hi - b, 0.3)      # 0.4 mm of rod
        ok(f"rod {l:g}: tip above the top of the tripod at the high stop, mm", tip, 0.5)
    ok("tongue: metal south of the hole of the azimuth nut, mm", p.Y_NUT - (p.D_BN + p.FIT) / 2 - p.Y_TONGUE, 2.0)
    # preload against the largest pull with a gust, also while the wheel turns against the friction of the pivot
    for lat in c.LATS:
        pull = -c.strut_forces(lat)[2]
        ok(f"lat {lat}: altitude preload / largest pull with gust", c.preload() / pull, 1.25)
        ok(f"lat {lat}: ... and with the friction of the pivot", c.preload() / (pull + 1000 * c.pivot_friction() / p.strut(lat)[1]), 1.25)
    # friction of the azimuth plate at the lowest friction assumed, and the screw that takes the rest of a gust
    f = c.friction(0.06, c.hold_force(p.S_SPR_HOLD))
    ok("azimuth: friction of the plate at 0.06 / gust: the screw takes the rest", f / c.GUST, 0.6)
    ok("... force of the springs of the counter nut / this rest in the screw: no click in the wind", p.CNT["pre"] / (1000 * max(c.GUST - f, 0) / abs(p.Y_AZ)), 1.25)
    ok("azimuth: springs of the screw / force of a gust without any friction", p.spring_force("16x8.2x0.9", p.S_SPR_AZ) / (1000 * c.GUST / abs(p.Y_AZ)), 1.25)
    # hole to edge, all the upright holes of all the machined parts, threads counted at their full size
    full = {round(v, 2): dict(M3=3.0, M4=4.0, M5=5.0, M6=6.0, M8=8.0).get(n, 9.525) for n, v in p.TAP.items()}
    for ref, shape in {**m.shop(), **k.shop()}.items():
        for x, y, d, near in upright_holes(shape):
            if (ref, round(d, 1)) in (("b01", 14.1), ("b02", 7.6)):        # opened on purpose: the slit of a clamp, the pockets beside the bearing
                continue
            big = full.get(round(d, 2), d)
            if ref == "b06" and big == 6:                                  # its nearest face is the wall of the two blind threads M3 beside it, inside the bar: see below
                continue
            ok(f"PL-{ref.upper()} hole {d:g} at ({x:.1f}, {y:.1f}) of the STEP file: metal to the nearest edge{'' if big == d else ', outside its thread'}, mm", near - big / 2, 1.2 if big == d else 0.6 if big == 3 else 1.5 if ref == "b01" else 2.5)      # B01: the disc round its four threads M6 stands on a full plate
    # the bar B06: its M6 against the outside, against the two blind threads M3 of the scale, and those against the end holes. The M3 lie at half height, where the bar bends least
    b, q = p.BAR, p.BAR_M3
    ok("PL-B06: metal from the thread M6 to the outside, mm", min(b["x"], b["v"]) - 3, 2.5)
    way = lambda x, r, y: math.hypot(x - r, max(0.0, y))                   # from the axis of the M6 to the end of a blind hole of radius r
    ok("PL-B06: ... to the two blind threads M3, mm", min(way(q["x"], 1.5, b["v"] - q["thread"]), way(q["x"], p.TAP["M3"] / 2, b["v"] - q["l"])) - 3, 1.2)
    end = b["x"] - p.SEAT_M                                                # bottom of the end hole
    ok("PL-B06: blind thread M3 to the end hole, mm", end - q["x"] - p.TAP["M3"] / 2, 1.2)
    ok("PL-B06: thread M6 without the height of the M3 holes, its shear / pull of the accident, 150 N.m", c.thread_shear(2 * b["w"] - 2.5) / max(150000 / p.strut(l)[1] - c.strut_forces(l, 0)[0] for l in c.LATS), 2.0)
    # hole to edge in the two plates
    for name, plate, pts in (("tripod plate", m.b01(), [(p.R_TRI * math.cos(math.radians(a)), p.R_TRI * math.sin(math.radians(a)), p.TAP["M6"]) for a in p.A_TRI] + [(*q, p.TAP["M6"]) for q in p.HOLD] + [(*q, p.TAP["M3"]) for q in p.FLAG_M3]),
                             ("azimuth plate", m.b02(), [(p.X_FOOT, y, 11.0) for y in p.Y_FOOT])):
        s = m.one(plate, name)
        top = s.faces().filter_by(bd.Axis.Z).sort_by(bd.Axis.Z)
        out = max((q for q in top if abs(q.center().Z - top[0].center().Z) < 0.01), key=lambda q: q.area).outer_wire()
        z = top[0].center().Z
        for x, y, d in pts:
            thin = d > 10                         # the counterbores, which are only 4.6 deep
            ok(f"{name}, metal from the hole ({x:.0f}, {y:.0f}) of {d:g} to the outside, mm", out.distance_to(bd.Vertex(x, y, z)) - d / 2, 1.2 if thin else 2.5 if d < 3 else 3.6)
    print("all good" if not bad else f"{bad} BAD")
    sys.exit(bad > 0)
