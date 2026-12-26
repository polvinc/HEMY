#!/usr/bin/env python3
"""HEMY Polar Base Light, motor kit: shape of every part and their place on the base (build123d 0.13.0).
Designed and calculated only, never built or tested.

    python motors.py            # sizes and distances

Both axes: a NEMA 17 motor with a GT2 pulley of 16 teeth, a closed belt 6 mm wide, and the hand wheel of the base as the large pulley. All parts
that hold the motors are bought.
Altitude: 16 on 60 teeth, belt of 144 mm. The motor hangs on an L bracket on the south face of the yoke, so it leans with the yoke. Shims
between bracket and yoke set the belt.
Azimuth: 16 on 48 teeth, belt of 188 mm. The motor sits on a flat plate, on three spacers outside the west cheek. The slots of the plate set the
belt.
LAT_ALT and LAT_AZ say where each motor may stay on the base. Above LAT_ALT the telescope would come near the altitude motor: the rod of 104 mm with
its sleeve PL-P16 stops the plate there, and the rod of 111 mm with its sleeve PL-P05 earlier. Below LAT_AZ the azimuth motor stands above the plane of the mount flange, where the knobs of the saddle pass.
Frames: see params.py. Marked "assumed": not read on a drawing of the seller, measure your part."""
import math

import build123d as bd

import model as m
import params as p

LAT_ALT, LAT_AZ = 51.3, 40.0               # altitude motor up to the first (metal stop of the rod 104: 51.2), azimuth motor from the second on

# ---------------------------------------------------------------- bought parts
Q, CORNER = 42.3, 4.0                      # NEMA 17
L_MOT, L_SHAFT = 40.0, 24.0                # body, shaft
Z_PUL, BELT_W, BELT_BACK = 16, 6.0, 0.63   # small pulley, belt: width, thickness outside the teeth
PULLEY = dict(l=16.0, d=13.0, f=1.0, t=7.0, bore=5.0)      # length, outside, flange, belt room. The hub is on the side of the motor
LB = dict(q=42.5, h=13.0, bore=23.5, dx=p.YOKE_M5["x"], t=4.0, foot=4.0, rib=3.0, s2f=21.25, dw=9.0, cut=4.0)   # L bracket. Shaft to foot 21.25,
# foot screws 9 above the motor face and plate of 4 are assumed
PLATE = dict(w=39.5, t=3.0, s=21.25, n=60.75, bore=25.0)   # flat motor plate 82 x 39.5 x 3: width, thickness, south and north end from the motor axis
SPACER, WASH4, L_AZM = 25.0, 0.8, 35.0     # spacer M4, washer M4, screw M4. Three washers between plate and spacer: the head of the azimuth
# screw turns 1 mm behind the plate. None under the head: the thread would be too short
WASH5, L_ALT = 1.0, 16.0                   # small washer M5 (9 x 1), two under the head of each screw M5 in the yoke
WASHERS = 3 * WASH4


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
BELT_ALT = 144.0
C_ALT = belt_centre(BELT_ALT, p.WHEEL_ALT["z"], Z_PUL) + 0.23      # 0.23: tension
SHIM = C_ALT - LB["s2f"] - p.YK["v"]                               # between the foot of the bracket and the yoke
W_FACE = p.YOKE_M5["w"] - LB["dw"]                                 # face of the motor
IN_YOKE = L_ALT - 2 * WASH5 - LB["foot"] - SHIM                    # screw M5 in its thread
# ---------------------------------------------------------------- azimuth, frame of the azimuth plate (X, Y, Z)
BELT_AZ = 188.0
C_AZ = math.dist((p.AZM["y"], p.AZM["z"]), (p.Y_AZ, p.Z_AZ))
X_A = -p.X_OUT - SPACER - WASHERS                                  # plate: side of the cheek
X_FACE = X_A - PLATE["t"]                                          # face of the motor
IN_CHEEK = L_AZM - PLATE["t"] - WASHERS - SPACER           # screw M4 in its thread: it must not reach the inner face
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
    """face at z = 0, body toward -z, shaft with its flat toward +y, start of the fixed lead toward +x at the rear (place assumed)"""
    h, c = Q / 2, CORNER
    s = m.prism([(-h + c, -h), (h - c, -h), (h, -h + c), (h, h - c), (h - c, h), (-h + c, h), (-h, h - c), (-h, -h + c)], -L_MOT, 0)
    for z in (-10.0, -L_MOT + 10.0):       # the two end caps show as a thin line
        s -= m.box(-h - 1, h + 1, -h - 1, h + 1, z - 0.3, z + 0.3) - m.box(-h + 0.6, h - 0.6, -h + 0.6, h - 0.6, z - 1, z + 1)
    s += m.cyl(22, 0, 2) + m.cyl(5, 0, L_SHAFT) - m.box(-5, 5, 2.0, 6, L_SHAFT - 15, 40)
    for x in (-15.5, 15.5):
        for y in (-15.5, 15.5):
            s -= m.cyl(3.0, -4.5, 1, x, y)
    return s + m.along(6, 17.1, h - 0.1, 0, -L_MOT + 5, (1, 0, 0))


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


def motor_plate():
    """bought flat plate for a NEMA 17 motor, motor axis at zero, north end toward +y. Holes, slots and sizes read on the drawing of the seller"""
    w, s_, n = PLATE["w"] / 2, PLATE["s"], PLATE["n"]
    s = m.prism([(-w, -s_), (w, -s_), (w, n), (-w, n)], 0, PLATE["t"], 4.0) - m.cyl(PLATE["bore"], -1, 9)
    for sx in (-1, 1):
        for sy in (-1, 1):
            s -= m.slot(3.1, 6.64, 45 * sx * sy, -1, 9, sx * 14.25, sy * 14.25)
    for b in (32.55, 52.55):
        for a in (-10, 0, 10):
            s -= m.cyl(5.1, -1, 9, a, b)
    return s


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
def assembly(lat=48.0, az=0.0, altitude=None, azimuth=None):
    """list of (shape, group), as model.assembly. A motor that is not named stands on the base only where it may"""
    altitude, azimuth = lat <= LAT_ALT + 0.01 if altitude is None else altitude, lat >= LAT_AZ - 0.01 if azimuth is None else azimuth
    out, rot, S = [], bd.Rot(0, 0, -az), m.frame_s(lat)
    D, ST, BR, K, AL = "#33383f", "#9aa0a6", "#d8b24a", "#17191c", "#5a616b"

    def add(s, name, col, grp):
        q = rot * s
        q.label, q.color = name, bd.Color(col)
        out.append((q, grp))

    mo = motor()
    if altitude:
        t = lambda s, name, col: add(S * s, name, col, "alt")
        o, v = bd.Pos(0, -C_ALT, W_FACE), -p.YK["v"]
        t(o * mo, "PL-K01 Altitude motor NEMA 17", D)
        t(o * l_bracket(), "PL-K21 L bracket altitude", AL)
        t(bd.Pos(0, -C_ALT, p.W_BELT) * pulley(), "PL-K02 Pulley GT2 16 teeth altitude", BR)
        t(band((0, 0), land(p.WHEEL_ALT["z"]), (0, -C_ALT), land(Z_PUL), BELT_BACK, p.W_BELT - BELT_W / 2, p.W_BELT + BELT_W / 2), "PL-K24 Belt GT2 144 altitude", K)
        for i, sx in enumerate((-1, 1)):
            x, w, v0 = sx * LB["dx"], p.YOKE_M5["w"], v - SHIM - LB["foot"]
            t(m.along(9.0, 2 * WASH5, x, v0, w, (0, -1, 0)) - m.along(5.3, 9, x, v0 + 3, w, (0, -1, 0)), f"PL-K27 Two washers M5 yoke {i + 1}", ST)
            t(m.along(9.5, 2.75, x, v0 - 2 * WASH5, w, (0, -1, 0)) + m.along(5, L_ALT, x, v0 - 2 * WASH5, w, (0, 1, 0)), f"PL-K22 Button screw M5 x 16 yoke {i + 1}", ST)
            t(m.along(10, SHIM, x, v, w, (0, -1, 0)) - m.along(5.2, 9, x, v + 3, w, (0, -1, 0)), f"PL-K25 Shims 5 x 10 yoke {i + 1}", BR)
            for j, sy in enumerate((-1, 1)):
                t(socket(3, 6, 5.7, 1.65, sx * 15.5, -C_ALT + sy * 15.5, W_FACE + 2.5, (0, 0, -1), 2), f"PL-K26 Motor screw M3 x 6 altitude {2 * i + j + 1}", ST)
    if azimuth:
        t, f = lambda s, name, col: add(s, name, col, "az"), math.radians(p.AZM["phi"])
        P = lambda x: bd.Plane(origin=(x, p.AZM["y"], p.AZM["z"]), x_dir=(0, math.cos(f), math.sin(f)), z_dir=(1, 0, 0)).location
        t(P(X_FACE) * bd.Rot(0, 0, 180) * mo, "PL-K01 Azimuth motor NEMA 17", D)
        t(P(X_FACE) * motor_plate(), "PL-K23 Motor plate azimuth", AL)
        t(P(X_BELT) * pulley(), "PL-K02 Pulley GT2 16 teeth azimuth", BR)
        t(bd.Plane(origin=(0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)).location * band((p.Y_AZ, p.Z_AZ), land(p.WHEEL_AZ["z"]), (p.AZM["y"], p.AZM["z"]), land(Z_PUL), BELT_BACK, X_BELT - BELT_W / 2, X_BELT + BELT_W / 2), "PL-K03 Belt GT2 188 azimuth", K)
        for i, (y, z) in enumerate(p.CHEEK_M4):
            t(m.ring_x(8.0, 4.3, X_A + WASHERS, -p.X_OUT, y, z), f"PL-K18 Spacer M4, 8 x 25, no {i + 1}", ST)
            t(m.ring_x(9.0, 4.3, X_A, X_A + WASHERS, y, z), f"PL-K20 Three washers M4 no {i + 1}", ST)
            t(socket(4, L_AZM, 7.6, 2.2, X_FACE, y, z, (1, 0, 0), 2.5), f"PL-K19 Button screw M4 x 35 no {i + 1}", ST)
        for i, (sx, sy) in enumerate(((-1, -1), (-1, 1), (1, -1), (1, 1))):
            t(P(X_A) * socket(3, 8, 5.7, 1.65, sx * 15.5, sy * 15.5, 0, (0, 0, -1), 2), f"PL-K07 Motor screw M3 x 8 azimuth {i + 1}", ST)
    return out


if __name__ == "__main__":
    print(f"altitude: {Z_PUL} on {p.WHEEL_ALT['z']} teeth, belt {BELT_ALT:g}, centre {C_ALT:.2f} mm with 0.23 of tension, shims {SHIM:.2f} mm")
    print(f"azimuth: {Z_PUL} on {p.WHEEL_AZ['z']} teeth, belt {BELT_AZ:g}, centre {C_AZ:.2f} mm drawn, {belt_centre(BELT_AZ, p.WHEEL_AZ['z'], Z_PUL):.2f} without tension: the slots of the plate give +-1.7 mm")
    print(f"motor face at x {X_FACE:.1f}, belt at x {X_BELT:.1f}; screws M4 x {L_AZM:g}: {IN_CHEEK:.1f} mm in the cheek of {p.T_CHEEK:g}; screws M5 x {L_ALT:g}: {IN_YOKE:.1f} mm in the yoke, tap drill {p.YOKE_M5['l']:g} deep")
