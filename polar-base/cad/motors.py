#!/usr/bin/env python3
"""HEMY Polar Base, its two motors: shape of every part and their place on the base (build123d 0.13.0).
Designed and calculated only, never built or tested.

    python motors.py            # sizes and distances

Both axes: a NEMA 17 motor with a GT2 pulley of 16 teeth, a closed belt 6 wide, and the hand wheel of the base as the large pulley, 60 teeth.
The two motors stand side by side on the south side of the base, so they leave the room on both sides to the telescope.
Altitude (east): belt of 160 mm. The motor hangs on a bought L bracket on the south face of the yoke, so it leans with the yoke. Two stacks of 5 washers,
5 mm, between bracket and yoke set the belt.
Azimuth (west): belt of 174 mm. The motor sits on the inner side of the plate PL-B07, its shaft to the west. The plate stands on three stacks of
3 washers, 3 mm, on the outer face of the west cheek, and its slots set the belt.
With the motors the base stands on four bought spacers PL-K28 and the riser plate PL-B08. The electronics box lies between them (electronics_box.py), and nothing
hangs below the top of the tripod.
Frames: see params.py. Marked "assumed": not read on a drawing of the seller, measure your part."""
import math

import build123d as bd

import model as m
import params as p

# ---------------------------------------------------------------- bought parts
Q, CORNER = 42.3, 4.0                      # NEMA 17
L_MOT, L_SHAFT = 40.0, 24.0                # body, shaft
SOCKET = (16.0, 6.5, 11.0)                 # socket of the lead at the back of the motor: width, how far it stands out, length
Z_PUL, BELT_W, BELT_BACK = 16, 6.0, 0.63   # small pulley, belt: width, thickness outside the teeth
PULLEY = dict(l=16.0, d=13.0, f=1.0, t=7.0, bore=5.0)      # length, outside, flange, belt room. The hub is on the side of the motor
LB = dict(q=42.5, h=13.0, bore=23.5, dx=10.0, t=4.0, foot=4.0, rib=3.0, s2f=21.25, dw=9.0, cut=4.0)   # L bracket. Shaft to foot 21.25,
# foot screws 9 above the motor face and plate of 4 are assumed
BELT, BELT_AZ = 160.0, 174.0               # closed belts, altitude and azimuth. In azimuth the slots of PL-B07 also take 172 and 176


def belt_centre(l, z1, z2):
    """distance between the axes for a closed belt of l mm"""
    r1, r2 = z1 / math.pi, z2 / math.pi
    lo, hi = abs(r1 - r2) + 0.01, l
    for _ in range(60):
        c = (lo + hi) / 2
        b = math.asin((r1 - r2) / c)
        lo, hi = (c, hi) if 2 * c * math.cos(b) + math.pi * (r1 + r2) + 2 * b * (r1 - r2) < l else (lo, c)
    return lo


# ---------------------------------------------------------------- altitude, frame S (x, v, w)
SHIM, WASH5, L_ALT = 5.0, 1.0, 16.0                                # stack of five small washers M5 (9 x 1) between bracket and yoke; two more under each head; screw M5
V_ALT = p.YK["v"] + SHIM + LB["s2f"]                               # axis of the motor: so far south of the rod, and p.DX_ALT to the east
C_ALT = math.hypot(V_ALT, p.DX_ALT)
W_FACE = p.YOKE_M5["w"] - LB["dw"]                                 # face of the motor
IN_YOKE = L_ALT - 2 * WASH5 - LB["foot"] - SHIM                    # screw M5 in its thread
# ---------------------------------------------------------------- azimuth, frame of the azimuth plate (X, Y, Z)
T_B07, GAP_B07, L_AZM = 4.0, 3.0, 16.0                             # plate PL-B07, stack of three of the same washers M5 between it and the cheek, screw M4
IN_CHEEK = L_AZM - T_B07 - GAP_B07                                 # screw M4 in its thread: it must not reach the inner face
X_FACE = -p.X_OUT - GAP_B07                                        # inner side of the plate = face of the motor
X_A = X_FACE - T_B07                                               # outer side of the plate
Z_AZM = p.Z_AZ                                                     # as high as its wheel: the belt is level
C_AZ = belt_centre(BELT_AZ, p.WHEEL_AZ["z"], Z_PUL) + 0.2268       # tension. The motor stands where it stood with 48 teeth and a belt of 160: PL-B07 did not change
Y_AZM = p.Y_AZ - math.sqrt(C_AZ**2 - (Z_AZM - p.Z_AZ) ** 2)
TILT_AZM, TRAVEL = -10.0, 2.0                                      # the motor is turned by this: most room to the yoke and to the nut at the tip of the rod. Slots: +- this along the belt
X_BELT = -p.X_OUT - p.AXK8[2] - p.WHEEL_AZ["hh"] - p.WHEEL_AZ["h"] / 2                # middle of the belt


# ---------------------------------------------------------------- helpers
def yz(pts, xa, xb):
    """polygon (Y, Z) or (v, w), from xa to xb along X"""
    return bd.Plane(origin=(min(xa, xb), 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)).location * m.prism(pts, 0, abs(xb - xa))


def socket(d, l, dk, k, x, y, z, ax, key=0.0):
    """screw with a round head: under side of the head at the point, shank along ax"""
    s = m.cyl(dk, -k, 0) + m.cyl(d, 0, l)
    if key:
        s -= m.hexa(key, -k - 1, -k + 0.55 * k)
    return bd.Plane(origin=(x, y, z), z_dir=ax).location * s


def motor():
    """face at z = 0, body toward -z, shaft with its flat toward +y, socket of the lead toward +x at the rear"""
    h, c = Q / 2, CORNER
    s = m.prism([(-h + c, -h), (h - c, -h), (h, -h + c), (h, h - c), (h - c, h), (-h + c, h), (-h, h - c), (-h, -h + c)], -L_MOT, 0)
    for z in (-10.0, -L_MOT + 10.0):       # the two end caps show as a thin line
        s -= m.box(-h - 1, h + 1, -h - 1, h + 1, z - 0.3, z + 0.3) - m.box(-h + 0.6, h - 0.6, -h + 0.6, h - 0.6, z - 1, z + 1)
    s += m.cyl(22, 0, 2) + m.cyl(5, 0, L_SHAFT) - m.box(-5, 5, 2.0, 6, L_SHAFT - 15, 40)
    for x in (-15.5, 15.5):
        for y in (-15.5, 15.5):
            s -= m.cyl(3.0, -4.5, 1, x, y)
    w, o, l = SOCKET
    return s + m.box(h - 0.1, h + o, -w / 2, w / 2, -L_MOT, -L_MOT + l)


def pulley():
    """GT2 pulley 16 teeth, z = 0 in the middle of the belt, hub toward -z (the motor)"""
    q, a = PULLEY, PULLEY["t"] / 2
    s = m.cyl(q["d"], a, a + q["f"]) + m.cyl(q["d"], a + q["f"] - q["l"], -a)
    s += m.prism(m.gt2_pts(Z_PUL), -a, a) if m.TEETH else m.cyl(2 * land(Z_PUL), -a, a)
    return s - m.cyl(q["bore"], -30, 30)


def land(z):
    """radius of a GT2 pulley at the top of its teeth"""
    return z / math.pi - 0.254


def band(c0, r0, c1, r1, t, z0, z1):
    """closed belt round two circles: thickness t outside them"""
    d, a = math.dist(c0, c1), math.atan2(c1[1] - c0[1], c1[0] - c0[0])

    def hull(o):
        a0, a1 = r0 + o, r1 + o
        g = math.acos((a0 - a1) / d)
        pts = [(c0[0] + a0 * math.cos(a + g + (2 * math.pi - 2 * g) * i / 72), c0[1] + a0 * math.sin(a + g + (2 * math.pi - 2 * g) * i / 72)) for i in range(73)]
        return pts + [(c1[0] + a1 * math.cos(a - g + 2 * g * i / 36), c1[1] + a1 * math.sin(a - g + 2 * g * i / 36)) for i in range(37)]
    return m.prism(hull(t), z0, z1) - m.prism(hull(0.0), z0 - 1, z1 + 1)


def motor_axes():
    """directions of the sides of the azimuth motor, in Y and Z"""
    f = math.radians(TILT_AZM)
    return (math.cos(f), -math.sin(f)), (math.sin(f), math.cos(f))


def motor_screws():
    (a, b), (c, d) = motor_axes()
    return [(Y_AZM + 15.5 * (i * a + j * c), Z_AZM + 15.5 * (i * b + j * d)) for i, j in ((1, 1), (1, -1), (-1, -1), (-1, 1))]


# outline of PL-B07, Y and Z, with the radius of each corner
OUT_B07 = (((-4.5, 53.0), 5), ((-62.0, 56.5), 6), ((-84.0, 47.0), 8), ((-109.0, 40.5), 5), ((-114.1, 35.3), 4), ((-117.0, 29.4), 8), ((-113.5, -4.5), 6), ((-71.0, -4.5), 6),
           ((-65.0, 1.5), 5), ((-65.0, 34.0), 1), ((-44.5, 34.0), 1), ((-38.5, 34.0), 3), ((-26.0, 34.0), 3), ((-23.5, 21.5), 5), ((-9.5, 21.5), 5))


def outline_b07():
    sk = bd.Polygon(*[q for q, r in OUT_B07], align=None)
    for q, r in OUT_B07:
        v = min(sk.vertices(), key=lambda k: math.dist((k.X, k.Y), q))
        if math.dist((v.X, v.Y), q) < 0.01:
            sk = bd.fillet(v, r)
    return sk


def b07():
    """motor plate of the azimuth, flat, frame of the azimuth plate: X_A to X_FACE"""
    sk = outline_b07()
    slot = lambda d, l, y, z, a: bd.Pos(y, z) * bd.Rot(0, 0, a) * (bd.SlotCenterToCenter(l, d) if l else bd.Circle(d / 2))
    a = math.degrees(math.atan2(Z_AZM - p.Z_AZ, Y_AZM - p.Y_AZ))
    sk -= bd.Pos(p.Y_B, p.Z_B) * bd.Circle(9.0)                    # thin nut and end of the cone screw of the yoke
    sk -= bd.Pos(p.Y_AZ, p.Z_AZ) * bd.Circle(12.0)                 # needle bearing of the azimuth screw
    sk -= slot(23.0, 2 * TRAVEL, Y_AZM, Z_AZM, a)
    for y, z in motor_screws():
        sk -= slot(3.4, 2 * TRAVEL, y, z, a)
    for y, z in p.CHEEK_M4:
        sk -= slot(4.5, 0, y, z, 0)
    for y, z in p.HOOD_M3:
        sk -= slot(p.TAP["M3"], 0, y, z, 0)                         # the hood
    s = bd.extrude(bd.Plane(origin=(X_A, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sk, T_B07)
    return m.one(s, "PL-B07 Motor plate")


def b08():
    """riser plate, on the tripod. Same outline as the azimuth plate. Everything from below, the threads go through"""
    s = m.prism([(p.X_PLATE, p.Y_N), (-p.X_PLATE, p.Y_N), (-p.X_PLATE, p.Y_EAR), (p.X_PLATE, p.Y_EAR)], p.Z_HEAD, -p.H_COL, p.R_PLATE)
    s -= m.cyl(p.TAP["3/8"], -99, 0)
    for a in p.A_TRI8:
        s -= m.cyl(p.TAP["M6"], -99, 0, p.R_TRI * math.cos(math.radians(a)), p.R_TRI * math.sin(math.radians(a)))
    for x, y in p.COL:
        s -= m.cyl(p.BORE_COL, -99, 0, x, y) + m.cyl(11.0, -99, p.Z_HEAD + p.C_B08, x, y)
    for x, y in p.B08_M3:
        s -= m.cyl(p.TAP["M3"], -99, 0, x, y)
    return m.one(s, "PL-B08 Riser plate")


def spacer():
    """PL-K28 bought hexagon spacer M6, on the axis of a column: stud up into PL-B01, thread at the foot"""
    q, z = p.SPACER, -p.H_COL
    s = m.hexa(q["af"], z, -p.H_WASH) + m.cyl(6, -p.H_WASH - 1, q["stud"] - p.H_WASH) - m.cyl(p.TAP["M6"], z - 1, z + q["deep"])
    return s.chamfer(0.5, None, [e for e in s.edges() if abs(e.center().Z - q["stud"] + p.H_WASH) < 0.01])


def shop():
    """the machined parts of the motor kit, lying flat with one corner at zero"""
    out = {}
    for ref, s in (("b07", b07().rotate(bd.Axis.Y, -90)), ("b08", b08().rotate(bd.Axis.X, 180))):
        name, b = {"b07": "PL-B07 Motor plate", "b08": "PL-B08 Riser plate"}[ref], s.bounding_box()
        out[ref] = bd.Pos(-b.min.X, -b.min.Y, -b.min.Z) * s
        out[ref].label = name
    return out


def l_bracket():
    """bought L bracket for a NEMA 17 motor: plate on the motor face (z = 0), foot toward +y, two ribs"""
    q, h, c = LB, LB["q"] / 2, LB["cut"]
    s = m.prism([(-h, h), (-h, -h + c), (-h + c, -h), (h - c, -h), (h, -h + c), (h, h)], 0, q["t"]) + m.box(-h, h, h - q["foot"], h, 0, q["h"])
    for sx in (-1, 1):
        s += yz([(h - q["foot"] + 0.1, q["t"] - 0.1), (h - q["foot"] + 0.1, q["h"]), (h - 24, q["t"] - 0.1)], *sorted((sx * h, sx * (h - q["rib"]))))
    s -= m.cyl(q["bore"], -1, 30)
    for sx in (-1, 1):
        for sy in (-1, 1):
            s -= m.cyl(3.4, -1, 30, sx * 15.5, sy * 15.5) + m.cyl(6.2, 2.5, 30, sx * 15.5, sy * 15.5)
        s -= m.along(5.3, 30, sx * q["dx"], 0, q["dw"], (0, 1, 0))
    return s


# ---------------------------------------------------------------- on the base
def assembly(lat=48.0, az=0.0):
    """list of (shape, group), as model.assembly"""
    out, rot, S = [], bd.Rot(0, 0, -az), m.frame_s(lat)
    D, ST, BR, K, AL = "#33383f", "#9aa0a6", "#d8b24a", "#17191c", "#5a616b"

    def add(s, name, col, grp):
        q = s if grp == "fixed" else rot * s
        q.label, q.color = name, bd.Color(col)
        out.append((q, grp))

    mo = motor()
    t = lambda s, name, col: add(s, name, col, "fixed")            # below the base: does not turn
    t(b08(), "PL-B08 Riser plate", "#8fb0d6")
    for i, (x, y) in enumerate(p.COL):
        t(bd.Pos(x, y, 0) * spacer(), f"PL-K28 Hexagon spacer M6 x 30 column {i + 1}", ST)
        t(bd.Pos(x, y, 0) * m.ring(12, 6.4, -p.H_WASH, 0), f"PL-H11 Washer M6 column {i + 1}", ST)
        t(bd.Pos(x, y, p.Z_HEAD + p.C_B08) * bd.Rot(180, 0, 0) * m.lowhead(6, p.L_FOOT, 10, 4), f"PL-H06 Low head screw M6 x 12 column {i + 1}", ST)
    t = lambda s, name, col: add(S * s, name, col, "alt")
    o, v = bd.Pos(p.DX_ALT, -V_ALT, W_FACE), -p.YK["v"]
    t(o * mo, "PL-K01 Altitude motor NEMA 17", D)
    t(o * l_bracket(), "PL-K21 L bracket altitude", AL)
    t(bd.Pos(p.DX_ALT, -V_ALT, p.W_BELT) * pulley(), "PL-K02 Pulley GT2 16 teeth altitude", BR)
    t(band((0, 0), land(p.WHEEL_ALT["z"]), (p.DX_ALT, -V_ALT), land(Z_PUL), BELT_BACK, p.W_BELT - BELT_W / 2, p.W_BELT + BELT_W / 2), "PL-K03 Belt GT2 160 altitude", K)
    for i, x in enumerate(p.YOKE_M5["x"]):
        w, v0 = p.YOKE_M5["w"], v - SHIM - LB["foot"]
        t(m.along(9.0, 2 * WASH5, x, v0, w, (0, -1, 0)) - m.along(5.3, 9, x, v0 + 3, w, (0, -1, 0)), f"PL-K27 Two washers M5 yoke {i + 1}", ST)
        t(m.along(9.5, 2.75, x, v0 - 2 * WASH5, w, (0, -1, 0)) + m.along(5, L_ALT, x, v0 - 2 * WASH5, w, (0, 1, 0)), f"PL-K22 Button screw M5 x 16 yoke {i + 1}", ST)
        t(m.along(9, SHIM, x, v, w, (0, -1, 0)) - m.along(5.3, 9, x, v + 3, w, (0, -1, 0)), f"PL-K25 Five washers M5 yoke {i + 1}", ST)
    for i, (sx, sy) in enumerate(((-1, -1), (-1, 1), (1, -1), (1, 1))):
        t(socket(3, 6, 5.7, 1.65, p.DX_ALT + sx * 15.5, -V_ALT + sy * 15.5, W_FACE + 2.5, (0, 0, -1), 2), f"PL-K26 Motor screw M3 x 6 altitude {i + 1}", ST)
    t = lambda s, name, col: add(s, name, col, "az")
    on = m.az_wheel(az) * bd.Pos(0, 0, p.WHEEL_AZ["h"] + p.WHEEL_AZ["hh"])
    c = p.CROWN_AZ
    z, flat = c["off"] + c["t"] / 2, 6.5                           # a flat of the head: the screw M3 presses on it
    t(on * m.p20(), "PL-P20 Azimuth crown", "#35579a")
    t(on * socket(3, 8, 5.7, 1.65, 0, flat + 8, z, (0, -1, 0), 2), "PL-K29 Button screw M3 x 8 azimuth crown", ST)
    t(on * bd.Plane(origin=(0, flat + 2.6, z), x_dir=(1, 0, 0), z_dir=(0, 1, 0)).location * (m.hexa(5.5, 0, 1.8) - m.cyl(2.5, -1, 5)), "PL-K32 Thin nut M3 azimuth crown", ST)
    (a, b), _ = motor_axes()                                       # the motor: shaft to the west, socket to the south
    P = lambda x: bd.Plane(origin=(x, Y_AZM, Z_AZM), x_dir=(0, -a, -b), z_dir=(-1, 0, 0)).location
    t(P(X_FACE) * mo, "PL-K01 Azimuth motor NEMA 17", D)
    t(b07(), "PL-B07 Motor plate", "#c3c8ce")
    t(P(X_BELT) * bd.Rot(180, 0, 0) * pulley(), "PL-K02 Pulley GT2 16 teeth azimuth", BR)      # turned round: its hub would touch the round boss of the motor
    t(bd.Plane(origin=(0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)).location * band((p.Y_AZ, p.Z_AZ), land(p.WHEEL_AZ["z"]), (Y_AZM, Z_AZM), land(Z_PUL), BELT_BACK, X_BELT - BELT_W / 2, X_BELT + BELT_W / 2), "PL-K33 Belt GT2 174 azimuth", K)
    for i, (y, z) in enumerate(p.CHEEK_M4):
        t(m.ring_x(9.0, 5.3, X_FACE, -p.X_OUT, y, z), f"PL-K18 Three washers M5 cheek {i + 1}", ST)
        t(socket(4, L_AZM, 7.6, 2.2, X_A, y, z, (1, 0, 0), 2.5), f"PL-K19 Button screw M4 x 16 no {i + 1}", ST)
    for i, (y, z) in enumerate(motor_screws()):
        t(socket(3, 8, 5.7, 1.65, X_A, y, z, (1, 0, 0), 2), f"PL-K07 Motor screw M3 x 8 azimuth {i + 1}", ST)
    return out


if __name__ == "__main__":
    over = lambda c, z: c - belt_centre(BELT, z, Z_PUL)
    print(f"altitude: {Z_PUL} on {p.WHEEL_ALT['z']} teeth, belt {BELT:g}, centre {C_ALT:.2f} mm, {over(C_ALT, p.WHEEL_ALT['z']):+.2f} mm of tension with spacers of {SHIM:g} mm")
    print(f"azimuth: {Z_PUL} on {p.WHEEL_AZ['z']} teeth, belt {BELT_AZ:g}, centre {C_AZ:.2f} mm, motor axis at Y {Y_AZM:.2f} Z {Z_AZM:g}: the slots of PL-B07 give +-{TRAVEL:g} mm")
    print(f"motor face at x {X_FACE:.1f}, belt at x {X_BELT:.1f}; screws M4 x {L_AZM:g}: {IN_CHEEK:.1f} mm in the cheek of {p.T_CHEEK:g}; screws M5 x {L_ALT:g}: {IN_YOKE:.1f} mm in the yoke, tap drill {p.YOKE_M5['l']:g} deep")
    b = b07().bounding_box().size
    print(f"PL-B07: {b.Y:.1f} x {b.Z:.1f} x {b.X:.1f} mm, {b07().volume * 2.7e-3:.0f} g")
