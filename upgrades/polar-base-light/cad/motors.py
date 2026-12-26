#!/usr/bin/env python3
"""HEMY Polar Base Light, motor kit: shape of every part and their place on the base (build123d 0.13.0).
Designed and calculated only, never built or tested.

    python motors.py            # sizes and mass

Altitude: a pinion of 10 teeth on the motor turns the hand wheel P01 (46 teeth). The motor hangs on the south face of the yoke, so it
leans with the yoke. It comes in from the south: the threaded rod, the mount and the springs stay in place.
Azimuth: a closed belt GT2 of 180 mm from a pulley of 16 teeth to the knob P02 (48 teeth). The motor sits on the outside of the west
cheek, held through the north window of the cheek.
The altitude motor may stay on the base from 20 to 51.5 deg only: above, the telescope would touch it. The stop sleeve P05 stops the
plate there. The azimuth motor stands where a telescope on the west side can pass, at every latitude: check_motors.py gives the room that
the telescope must leave. Frames: see params.py."""
import math

import build123d as bd

import model as m
import params as p

# ---------------------------------------------------------------- bought parts
Q, CORNER = 42.3, 4.0                      # NEMA 17
L_MOT, L_SHAFT = 40.0, (22.0, 24.0)        # body: 38 to 40 mm. The shaft may be 22 to 24 mm long
PULLEY = dict(l=14.0, d=13.0, f=1.0, t=7.0)   # 16 teeth, bore 5: length, outside, flange, belt room
Z_PUL, BELT, BELT_W, BELT_BACK = 16, 180.0, 6.0, 0.63

# ---------------------------------------------------------------- altitude, frame S (x, v, w)


def gear_centre(z1, z2, x1, x2, mod=1.0):
    """centre distance without play"""
    al = math.radians(20)
    inv = lambda a: math.tan(a) - a
    t, a = 2 * (x1 + x2) * math.tan(al) / (z1 + z2) + inv(al), al
    for _ in range(50):
        a -= (inv(a) - t) / math.tan(a) ** 2
    return mod * (z1 + z2) / 2 * math.cos(al) / math.cos(a)


C_ALT = gear_centre(p.GEAR["zp"], p.GEAR["zw"], p.GEAR["xp"], p.GEAR["xw"]) + 0.12
R_PIN = p.GEAR["m"] * (p.GEAR["zp"] / 2 + 1 + p.GEAR["xp"])
W_FACE, T_PLATE = -10.0, 4.5               # face of the motor, plate of the bracket on it
W_PIN = (4.4, 17.2)                        # teeth of the pinion, longer than the wheel at both ends: 5.7 to 16.5
R_HUB, W_HUB = 9.0, (-5.0, -0.45)          # its hub, under the wheel. From there a cone at 45 deg up to the root of the teeth
W_TOP = (17.2, 26.0)                       # small hand knob on top of it
W_FLAT = 0.2                               # the bore is round below, D-shaped above: the flat of the shaft may start 10 mm from the motor
W_SET = -2.0                               # set screw M3 in the hub, on the round part of the shaft
SLOT = 1.0                                 # the motor slides this much each way

# ---------------------------------------------------------------- azimuth, frame of the azimuth plate (X, Y, Z)
XO, XI = -p.X_OUT, -p.X_CHEEK
X_KNOB = XO - p.AXK[2] - 0.3               # inner face of the knob
X_BELT = (X_KNOB - p.H_NECK - 0.3 - BELT_W, X_KNOB - p.H_NECK - 0.3)
X_C = sum(X_BELT) / 2


def belt_centre(l, z1, z2):
    r1, r2 = z1 / math.pi, z2 / math.pi
    lo, hi = abs(r1 - r2) + 0.01, l
    for _ in range(60):
        c = (lo + hi) / 2
        b = math.asin((r1 - r2) / c)
        lo, hi = (c, hi) if 2 * c * math.cos(b) + math.pi * (r1 + r2) + 2 * b * (r1 - r2) < l else (lo, c)
    return lo


C_AZ = belt_centre(BELT, p.Z_KNOB, Z_PUL)
Z_AZM = 21.4
Y_AZM = p.Y_AZ + math.sqrt(C_AZ**2 - (Z_AZM - p.Z_AZ) ** 2)
F_AZ = XO - 0.8 - L_SHAFT[1]               # face of the motor
T_AZ = 5.0
Y_W2, Z_W2 = 12.5, (31.5, 39.5)            # two screws M4 through the north window of the cheek
R_RELIEF = 14.5                            # room for the 13 mm spanner on the nut of the west pivot


# ---------------------------------------------------------------- helpers
def yz(pts, xa, xb):
    """polygon (Y, Z) or (v, w), from xa to xb along X"""
    return bd.Plane(origin=(min(xa, xb), 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)).location * m.prism(pts, 0, abs(xb - xa))


def along(d, l, x, y, z, ax):
    """cylinder of diameter d and length l from the point along ax"""
    return bd.Plane(origin=(x, y, z), z_dir=ax).location * m.cyl(d, 0, l)


def socket(d, l, dk, k, x, y, z, ax, key=0.0):
    """socket head screw: under side of the head at the point, shank along ax"""
    s = m.cyl(dk, -k, 0) + m.cyl(d, 0, l)
    if key:
        s -= m.hexa(key, -k - 1, -k + 0.55 * k)
    return bd.Plane(origin=(x, y, z), z_dir=ax).location * s


def motor(shaft=None):
    """face at z = 0, body toward -z, shaft with its flat toward +y, socket and plug toward +x at the rear"""
    h, c = Q / 2, CORNER
    s = m.prism([(-h + c, -h), (h - c, -h), (h, -h + c), (h, h - c), (h - c, h), (-h + c, h), (-h, h - c), (-h, -h + c)], -L_MOT, 0)
    for z in (-10.0, -L_MOT + 10.0):       # the two end caps show as a thin line
        s -= m.box(-h - 1, h + 1, -h - 1, h + 1, z - 0.3, z + 0.3) - m.box(-h + 0.6, h - 0.6, -h + 0.6, h - 0.6, z - 1, z + 1)
    s += m.cyl(22, 0, 2) + m.cyl(5, 0, shaft or L_SHAFT[0]) - m.box(-5, 5, 2.0, 6, 3, 40)
    for x in (-15.5, 15.5):
        for y in (-15.5, 15.5):
            s -= m.cyl(3.0, -4.5, 1, x, y)
    plug = m.box(h, h + 7, -8, 8, -L_MOT + 1, -L_MOT + 9) + m.box(h + 7, h + 17, -6.5, 6.5, -L_MOT + 2, -L_MOT + 8)
    return s, plug


def pulley():
    """z = 0 in the middle of the belt, hub toward -z (the motor)"""
    q, a, r = PULLEY, PULLEY["t"] / 2, Z_PUL / math.pi - 0.254
    s = m.cyl(q["d"], a, a + 1) + m.cyl(q["d"], -a - 1, -a) + m.cyl(q["d"], a + 1 - q["l"], -a - 1)
    s += m.prism(m.gt2_pts(Z_PUL), -a, a) if m.TEETH else m.cyl(2 * r, -a, a)
    return s - m.cyl(5.0, -30, 30)


def band(c0, r0, c1, r1, t, z0, z1):
    """closed belt round two circles: thickness t outside them"""
    d, a = math.dist(c0, c1), math.atan2(c1[1] - c0[1], c1[0] - c0[0])

    def hull(o):
        a0, a1 = r0 + o, r1 + o
        g = math.acos((a0 - a1) / d)
        pts = [(c0[0] + a0 * math.cos(a + g + (2 * math.pi - 2 * g) * i / 72), c0[1] + a0 * math.sin(a + g + (2 * math.pi - 2 * g) * i / 72)) for i in range(73)]
        return pts + [(c1[0] + a1 * math.cos(a - g + 2 * g * i / 36), c1[1] + a1 * math.sin(a - g + 2 * g * i / 36)) for i in range(37)]
    return m.prism(hull(t), z0, z1) - m.prism(hull(0.0), z0 - 1, z1 + 1)


# ---------------------------------------------------------------- printed parts
def p07():
    """Motor pinion, frame of the motor axis, z = w. Hub with a set screw M3 and its nut, 10 teeth, small hand knob on top. Printed knob down:
    the teeth stand on the knob, the hub grows at 45 deg from their root, so no support"""
    g = p.GEAR
    root = g["m"] * (g["zp"] / 2 + g["xp"] - 1.25)
    s = m.prism(m.gear_pts(g["zp"], g["xp"], turn=18.0), W_PIN[0], W_PIN[1] + 0.1) if m.TEETH else m.cyl(2 * R_PIN, *W_PIN)
    h = W_PIN[0] - W_HUB[1]
    s += m.cyl(2 * R_HUB, *W_HUB) + bd.Pos(0, 0, W_HUB[1] + h / 2) * bd.Cone(R_HUB, root, h)
    k = m.cyl(18.0, *W_TOP)
    for i in range(12):
        a = math.pi * i / 6
        k -= m.cyl(3.0, 0, 40, 9.9 * math.cos(a), 9.9 * math.sin(a))
    s += k
    s -= m.cyl(5.1, W_HUB[0] - 1, W_FACE + L_SHAFT[1] + 0.5) - m.box(-5, 5, 2.08, 6, W_FLAT, 30)          # flat toward +y
    s -= along(3.4, 12, 0, 0, W_SET, (0, 1, 0))
    s -= m.box(-2.85, 2.85, 3.6, 6.2, W_HUB[0] - 1, W_SET + 2.95)                                         # nut M3, in from below
    s.label = "PL-P07 Motor pinion"
    return s


def p08():
    """Bracket of the altitude motor, frame S. Plate on the motor, flange on the south face of the yoke, two ears and ribs"""
    h, f = Q / 2, W_FACE
    t, v0, vm = f + T_PLATE, -p.YK["v"], -C_ALT
    vs = vm - h + 3
    s = m.prism([(-34, v0), (-34, v0 - 14), (-23, vs + 6), (-17, vs), (17, vs), (23, vs + 6), (34, v0 - 14), (34, v0)], f, t)
    s += m.box(-34, 34, v0 - 5, v0, f, 4.4)
    for sx in (-1, 1):
        s += m.box(*sorted((sx * 26.5, sx * 34)), v0 - 5, v0, f, 24)
        s += yz([(v0 - 4, t - 1), (v0 - 4, 18), (v0 - 14, t - 1)], sx * 29, sx * 34)
    for d in (SLOT, 0.0, -SLOT):
        s -= m.cyl(22.8, f - 1, t + 1, 0, vm + d)
    s -= m.cyl(16.0, t - 1, 30, 0, vm)
    for sx in (-1, 1):
        x, y = sx * 15.5, vm - 15.5
        s -= m.cyl(3.4, f - 1, t + 1, x, y + SLOT) + m.cyl(3.4, f - 1, t + 1, x, y - SLOT) + m.box(x - 1.7, x + 1.7, y - SLOT, y + SLOT, f - 1, t + 1)
        s -= along(p.D_YHOLE, 40, sx * p.X_YHOLE, v0 - 20, p.W_YHOLE, (0, 1, 0))
    s -= m.cyl_x(4.0, -40, 40, v0 - 8, 0.5) - m.box(-28.9, 28.9, v0 - 20, v0, -10, 10)      # a cable tie for the lead, in each rib
    s.label = "PL-P08 Altitude motor bracket"
    return s


def p09():
    """Nut strip, frame S: keeps the two nuts M4 on the north face of the yoke, under the wheel. Thin in the middle, above the rod end"""
    v, w = p.YK["v"], p.W_YHOLE
    s = m.box(-27.5, 27.5, v, v + 4.8, 0.4, 4.0)
    for sx in (-1, 1):
        s += m.box(*sorted((sx * 17.5, sx * 28.0)), v, v + 4.8, w - 3.6, 4.0)
        s -= bd.Pos(sx * p.X_YHOLE, v - 1, w) * bd.Rot(-90, 0, 0) * m.hexa(7.2, 0, 4.3)
        s -= along(4.5, 20, sx * p.X_YHOLE, v - 1, w, (0, 1, 0))
    s.label = "PL-P09 Nut strip"
    return s


def p10():
    """Bracket of the azimuth motor, frame of the azimuth plate"""
    h, y, z, x0 = Q / 2, Y_AZM, Z_AZM, F_AZ
    x1 = x0 + T_AZ
    top = max(z + h, 43.6)
    s = yz([(y - h + 1, 0.9), (y + h - 3, 0.9), (y + h, 4), (y + h, z + h - 4), (y + h - 4, z + h), (y - h + 1, z + h)], x0, x1)
    s += m.box(x0, XO - 1.8, y + h - 3, y + h, 4, 33.5) + m.box(x0, XO - 0.02, y + h - 3, y + h, 18.8, 33.5)
    head = [(20.5, 33.5), (20.5, top), (-1, top)]
    s += yz([(-1, 18.8), (y + h, 18.8), (y + h, 33.5)] + head, XO - 4.2, XO - 0.02)
    s += yz([(-1, 30.2), (26, 30.2), (26, 33.5), (26 - (top - 33.5), top), (-1, top)], x0, XO - 0.02)      # 45 deg: printed north face down
    s -= m.cyl_x(22.8, x0 - 1, x1 + 1, y, z) + m.cyl_x(16.0, x1, XO + 1, y, z)
    for dy in (-15.5, 15.5):
        for dz in (-15.5, 15.5):
            s -= m.cyl_x(3.4, x0 - 1, x1 + 1, y + dy, z + dz) + m.cyl_x(6.5, x1, XO + 1, y + dy, z + dz)
    for zz in Z_W2:
        s -= m.cyl_x(4.5, x0 - 1, XO + 1, Y_W2, zz)
        s -= bd.Pos(x0 - 1, Y_W2, zz) * bd.Rot(0, 90, 0) * m.hexa(7.3, 0, XO - 6 - x0 + 1, rot=30)
    s -= m.cyl_x(2 * R_RELIEF, XO - 7.0, XO + 1, p.Y_P, p.Z_P)
    s = max(s.solids(), key=lambda q: q.volume) if len(s.solids()) > 1 else s
    s.label = "PL-P10 Azimuth motor bracket"
    return s


T_CLAMP = 8.0


def p11():
    """Clamp plate behind the north window of the west cheek. 8 mm thick: at 3.5 mm it breaks before the screws are tight"""
    s = yz([(4.5, 27), (25, 27), (25, 36.3), (17.5, 36.3), (17.5, 43.6), (4.5, 43.6)], XI, XI + T_CLAMP)
    s -= bd.Plane(origin=(0, 0, 20)).location * m.prism([(XI + T_CLAMP - 3, 4.4), (XI + T_CLAMP + 1, 4.4), (XI + T_CLAMP + 1, 8.5)], 0, 40)      # clear of the west hold-down screw at -6.5 deg
    for zz in Z_W2:
        s -= m.cyl_x(4.5, XI - 1, XI + T_CLAMP + 1, Y_W2, zz)
    s.label = "PL-P11 Clamp plate"
    return s


PARTS = dict(p07=p07, p08=p08, p09=p09, p10=p10, p11=p11)
# how each part lies on the bed of the printer: rotation about X, Y, Z
LIE = {"PL-P07": (180, 0, 0), "PL-P08": (0, 0, 0), "PL-P09": (-90, 0, 0), "PL-P10": (-90, 0, 0), "PL-P11": (0, -90, 0)}


# ---------------------------------------------------------------- on the base
def assembly(lat=48.0, az=0.0, altitude=True, azimuth=True):
    """list of (shape, group), as model.assembly"""
    if altitude and lat > 51.51:
        raise ValueError("altitude motor off the base above 51.5 deg")
    out, rot, S = [], bd.Rot(0, 0, -az), m.frame_s(lat)
    G, D, ST, BR, K = "#2f8f6f", "#33383f", "#9aa0a6", "#d8b24a", "#17191c"

    def add(s, name, col, grp):
        q = rot * s
        q.label, q.color = name, bd.Color(col)
        out.append((q, grp))

    mo, pl = motor()
    if altitude:
        T = lambda s: S * s
        at = bd.Pos(0, -C_ALT, W_FACE)
        add(T(at * mo), "PL-K01 Altitude motor NEMA 17", D, "alt")
        add(T(at * pl), "PL-K05 Altitude motor plug", "#e8e6df", "alt")
        add(T(bd.Pos(0, -C_ALT, 0) * p07()), "PL-P07 Motor pinion", "#d08a3c", "alt")
        add(T(p08()), "PL-P08 Altitude motor bracket", G, "alt")
        add(T(bd.Pos(0, -C_ALT, 0) * (along(3, 5, 0, 7.5, W_SET, (0, -1, 0)))), "PL-K06 Set screw M3 x 5", ST, "alt")
        add(T(p09()), "PL-P09 Nut strip", G, "alt")
        for sx in (-1, 1):
            add(T(socket(3, 8, 5.5, 3, sx * 15.5, -C_ALT - 15.5, W_FACE + T_PLATE + 0.5, (0, 0, -1), 2.5) + m.cyl(7, W_FACE + T_PLATE, W_FACE + T_PLATE + 0.5, sx * 15.5, -C_ALT - 15.5)), f"PL-K07 Motor screw M3 x 8 altitude {sx}", ST, "alt")
            add(T(socket(4, 30, 7, 4, sx * p.X_YHOLE, -p.YK["v"] - 5, p.W_YHOLE, (0, 1, 0), 3)), f"PL-K08 Screw M4 x 30 yoke {sx}", ST, "alt")
            add(T(bd.Pos(sx * p.X_YHOLE, p.YK["v"], p.W_YHOLE) * bd.Rot(-90, 0, 0) * (m.hexa(7, 0, 3.2) - m.cyl(4, -1, 9))), f"PL-K09 Nut M4 yoke {sx}", ST, "alt")
    if azimuth:
        P = lambda x: bd.Plane(origin=(x, Y_AZM, Z_AZM), x_dir=(0, -1, 0), z_dir=(1, 0, 0)).location      # local x = south: plug toward the south
        add(P(F_AZ) * mo, "PL-K01 Azimuth motor NEMA 17", D, "az")
        add(P(F_AZ) * pl, "PL-K05 Azimuth motor plug", "#e8e6df", "az")
        add(P(X_C) * pulley(), "PL-K02 Pulley GT2 16 teeth", BR, "az")
        land = lambda z: z / math.pi - 0.254
        add(bd.Plane(origin=(0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)).location * band((p.Y_AZ, p.Z_AZ), land(p.Z_KNOB), (Y_AZM, Z_AZM), land(Z_PUL), BELT_BACK, *X_BELT), "PL-K03 Belt GT2 180 mm", K, "az")
        add(p10(), "PL-P10 Azimuth motor bracket", G, "az")
        add(p11(), "PL-P11 Clamp plate", G, "az")
        for i, zz in enumerate(Z_W2):
            add(socket(4, 35, 7, 4, XI + T_CLAMP, Y_W2, zz, (-1, 0, 0), 3), f"PL-K08 Screw M4 x 35 cheek {i + 1}", ST, "az")
            add(bd.Pos(XO - 6 - 5, Y_W2, zz) * bd.Rot(0, 90, 0) * (m.hexa(7, 0, 5, rot=30) - m.cyl(4, -1, 9)), f"PL-K09 Nut M4 cheek {i + 1}", ST, "az")
        for i, (dy, dz) in enumerate(((-1, -1), (-1, 1), (1, -1), (1, 1))):
            add(socket(3, 8, 5.5, 3, F_AZ + T_AZ, Y_AZM + 15.5 * dy, Z_AZM + 15.5 * dz, (-1, 0, 0), 2.5), f"PL-K07 Motor screw M3 x 8 azimuth {i + 1}", ST, "az")
    return out


if __name__ == "__main__":
    print(f"altitude: pinion {p.GEAR['zp']} on {p.GEAR['zw']} teeth, centre {C_ALT:.2f} mm (0.12 of it is play), ratio {p.GEAR['zw'] / p.GEAR['zp']:.2f}")
    print(f"azimuth: {Z_PUL} on {p.Z_KNOB} teeth, belt {BELT:g}, centre {C_AZ:.2f} mm, ratio {p.Z_KNOB / Z_PUL:.2f}; motor axis Y {Y_AZM:.2f} Z {Z_AZM}, face x {F_AZ:.1f}; belt x {X_BELT[0]:.1f} to {X_BELT[1]:.1f}")
    for k, f in PARTS.items():
        s = f()
        b = s.bounding_box().size
        print(f"{s.label:32s} {b.X:6.1f} x {b.Y:6.1f} x {b.Z:6.1f}  {s.volume * m.PETG * 1000:5.1f} g solid, solids {len(s.solids())}, valid {s.is_valid}")
