#!/usr/bin/env python3
"""HEMY Polar Base: the two home sensors, their flags and the azimuth scale. Designed and calculated only, never built or tested.

    python sensors.py            # sizes, and at which angle each sensor changes

Each sensor is the small board HM-sensor of HEMY v2.1 (upgrades/homing/boards): an optical fork looks at the edge of a printed flag. On one side of home the
flag is in the slot, on the other side it is not: the board always knows which way to turn. Used only when the home search is asked for.
Azimuth:  the board hangs under the bracket PL-P24, on the cut corner of PL-B02. The flag PL-P23 stands on the square corner of PL-B01 below it, and carries the
          azimuth scale: read it at the line of the bracket. Home = 0 deg.
Altitude: the flag PL-P25 sits on the head of the east pivot screw, which turns with the tilt plate. One set screw holds it: turn it on the head to set home.
          The board stands on the tower of the electronics box (electronics_box.py). Home = 47 deg, which all three rods can reach.
Frame: the one of the azimuth plate (params.py). Corner frame: r from the azimuth axis to the north-east, t across it, to the north-west."""
import math

import build123d as bd

import model as m
import params as p

# the board, see upgrades/homing/cad/homing_kit.py. Its own frame: x from the axis of the flag to the board, 0 at the tips of the fork; y along the board; z across it
FORK = dict(l=5.5, w=4.0, h=4.0, slot=3.0, deep=2.8, z=3.2)       # Vishay TCPT1300X01: across the slot, wide, high, slot, its depth, middle of the slot above the edge of the board
PCB = dict(y=(-14.0, 10.0), z=8.6, t=1.6)
HOLES = ((8.4, 5.6), (-4.3, 5.6))                                  # y, z of its two holes M2
PLUG = dict(y=(-13.0, -7.0), z=(1.4, 7.7), h=2.95)                 # connector JST SH with its plug
DIP, DIP_AZ, T_FLAG = 1.9, 1.6, 1.0                                # the flag goes this deep into the slot, altitude and azimuth (there it also passes the heads of the screws); its thickness
R45 = math.sqrt(0.5)

# azimuth
T_BRK = 4.0                                                        # thickness of the bracket, on top of B02
R_AZ, T_AZ = 55.5, 2.0                                             # middle of the slot, in the corner frame
Z_TIP = p.Z2 - PCB["t"] - FORK["h"]                                # tips of the fork: the back of the board lies against the bracket
PHI = 45.0 + math.degrees(math.atan2(T_AZ, R_AZ))                  # direction of the edge of the flag, from the east
T_BASE, BLADE = 3.0, 9.0                                           # base of the flag; length of its blade, deg: it is in the slot when the base looks west of home. On the other side it would touch the plug of the board
SCALE = dict(r=(60.8, 65.0), a=9.5, top=15.0)                      # azimuth scale: a low wall in front of the bracket; half its angle; its top. Higher, the mount could touch it at 30 deg of latitude
R_BRK = 60.4                                                       # outer edge of the bracket
# altitude
HOME_ALT = 47.0
X_SENS = 57.3                                                      # plane of the flag
R_TIP, R_CAP, R_FLAG = 11.0, 9.4, 12.9                             # from the pivot axis: tips of the fork, cap, flag
CAP = dict(x=(47.5, X_SENS + T_FLAG / 2), bore=16.3, floor=53.6, key=9.0, boss=12.6, a=303.0, sector=27.0)   # cap on the screw head: from, to; bore; key hole; boss of the set screw and its direction


def corner(r, t, z=0.0):
    """corner frame to the frame of the base"""
    return bd.Vector((r - t) * R45, (r + t) * R45, z)


def board():
    """list of (shape, name): board, fork, plug"""
    f = FORK
    y0, y1 = PCB["y"]
    s = m.box(f["h"], f["h"] + PCB["t"], y0, y1, 0, PCB["z"])
    for y, z in HOLES:
        s -= m.cyl_x(2.2, 0, 20, y, z)
    fork = m.box(0, f["h"], -f["w"] / 2, f["w"] / 2, f["z"] - f["l"] / 2, f["z"] + f["l"] / 2) - m.box(-1, f["deep"], -9, 9, f["z"] - f["slot"] / 2, f["z"] + f["slot"] / 2)
    return s + fork + m.box(f["h"] - PLUG["h"], f["h"], *PLUG["y"], *PLUG["z"])


def screws():
    """two M2 x 5, from the front of the board"""
    x = FORK["h"]
    return [m.cyl_x(3.8, x - 2.0, x, y, z) + m.cyl_x(2.0, x, x + 5, y, z) for y, z in HOLES]


def place_az():
    o = corner(R_AZ + FORK["z"], T_AZ, Z_TIP)
    return bd.Plane(origin=o, x_dir=(0, 0, 1), z_dir=(-R45, -R45, 0)).location


def place_alt():
    return bd.Plane(origin=(X_SENS - FORK["z"], p.Y_P - R_TIP, p.Z_P), x_dir=(0, -1, 0), z_dir=(1, 0, 0)).location


def frame_cap(lat):
    """frame of the flag PL-P25: z along the pivot axis, outward; x = u, y = n"""
    return m.frame_t(lat) * bd.Plane(origin=(0, 0, 0), x_dir=(0, 0, 1), z_dir=(-1, 0, 0)).location


def sector(r0, r1, a0, a1, z0, z1):
    """part of a ring, between two angles, deg"""
    n = 24
    at = lambda r, i: (r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
    with bd.BuildSketch() as sk:
        with bd.BuildLine():
            bd.ThreePointArc(at(r1, 0), at(r1, n / 2), at(r1, n))
            bd.Line(at(r1, n), at(r0, n))
            bd.ThreePointArc(at(r0, n), at(r0, n / 2), at(r0, 0))
            bd.Line(at(r0, 0), at(r1, 0))
        bd.make_face()
    return bd.Pos(0, 0, z0) * bd.extrude(sk.sketch, z1 - z0)


def p23(text=True):
    """Flag and scale of the azimuth, on the corner of PL-B01: base with two screws M3 x 8, blade for the sensor, scale"""
    z0, c, rb = p.Z_RING, 48.0, math.hypot(R_AZ, T_AZ)
    s = m.prism([(22.0, 22.0), (c, 22.0), (c, c), (22.0, c)], z0, z0 + T_BASE, [0, 1.0, 5.0, 1.0]) - m.cyl(97.4, 0, 20)
    s += sector(rb - T_FLAG / 2, rb + T_FLAG / 2, PHI, PHI + BLADE, z0, Z_TIP + DIP_AZ)
    s += sector(*SCALE["r"], 45 - SCALE["a"], 45 + SCALE["a"], z0, SCALE["top"])
    for x, y in p.FLAG_M3:
        s -= m.cyl(3.4, 0, 20, x, y)
    if text:
        for q in scale_marks():
            s -= q
    return m.one(s, "PL-P23 Azimuth flag and scale")


def scale_marks(deep=0.5, w=0.45):
    """one mark for each degree, longer at 0 and 5. E: the base looks east of the pole"""
    out, top, r0 = [], SCALE["top"], SCALE["r"][0]
    for a in range(-6, 7):
        l = 3.4 if a == 0 else 2.8 if a % 5 == 0 else 1.7
        out.append(bd.Rot(0, 0, 45 - a) * m.box(r0 - 1, r0 + l, -w / 2, w / 2, top - deep, top + 1))
    for t, a in (("E", 7.9), ("W", -7.9)):
        q = bd.Rot(0, 0, 45 - a) * bd.Pos(sum(SCALE["r"]) / 2, 0, top) * bd.Rot(0, 0, 90) * bd.Text(t, font_size=3.2, font="Arial", font_style=bd.FontStyle.BOLD)
        out.append(bd.extrude(q, amount=-deep, dir=(0, 0, 1)))
    return out


def p24():
    """Bracket of the azimuth sensor: a flat plate on the cut corner of PL-B02, two screws M3 x 8. The board hangs below it, out of the rain. Its tooth is the pointer of the scale"""
    z0, z1 = p.Z2, p.Z2 + T_BRK
    v = lambda r, t: tuple(corner(r, t))[:2]
    s = m.prism([v(37, -11), v(50, -13.5), v(63, -13.5), v(63, 13.5), v(50, 13.5), v(37, 11)], z0, z1, [3.0, 2.0, 0, 0, 2.0, 3.0]) & m.cyl(2 * R_BRK, z0, z1)
    for x, y in p.HOME_M3:
        s -= m.cyl(3.4, 0, 40, x, y)
    q = bd.extrude(bd.Polygon((-2.5, z0 + 0.1), (-0.3, SCALE["top"] + 0.3), (0.3, SCALE["top"] + 0.3), (2.5, z0 + 0.1), align=None), amount=1.3, dir=(0, 0, 1))
    s += bd.Plane(origin=(*corner(R_BRK - 1.4, 0), ), x_dir=(-R45, R45, 0), z_dir=(R45, R45, 0)).location * q
    put = place_az()
    for y, z in HOLES:
        s -= put * m.cyl_x(1.7, FORK["h"] + PCB["t"] - 1, FORK["h"] + PCB["t"] + 3.6, y, z)
    s -= bd.Rot(0, 0, 45) * m.box(R_BRK - 5, 70, -0.25, 0.25, z1 - 0.6, z1 + 1)
    for t in (-4.0, 4.0):                                          # a tie for the cable of the sensor
        s -= bd.Rot(0, 0, 45) * m.box(45.2, 48.4, t - 0.9, t + 0.9, z0 - 1, z1 + 1)
    return m.one(s, "PL-P24 Azimuth sensor bracket")


def p25():
    """Flag of the altitude: a cap on the head of the east pivot screw, one set screw M3 x 5. Frame: z along the pivot, x = u, y = n"""
    q = CAP
    x0, x1 = q["x"]
    a = math.radians(q["a"])
    s = m.cyl(2 * R_CAP, x0, x1)
    s += bd.Rot(0, 0, q["a"]) * m.box(0, q["boss"], -3.6, 3.6, x0, x1)
    s += sector(R_CAP - 1, R_FLAG, 180 - HOME_ALT - q["sector"], 180 - HOME_ALT, x1 - T_FLAG, x1)
    s -= m.cyl(q["bore"], x0 - 1, q["floor"]) + m.cyl(q["key"], x0, x1 + 1)
    s -= m.along(p.TAP["M3"], 20, 0, 0, x0 + 3.2, (math.cos(a), math.sin(a), 0))
    return m.one(s, "PL-P25 Altitude flag")


def assembly(lat=48.0, az=0.0):
    """list of (shape, group), as model.assembly"""
    out, rot, ST, PR, PCBC = [], bd.Rot(0, 0, -az), "#9aa0a6", "#35579a", "#2f7d4f"

    def add(s, name, col, grp):
        q = s if grp == "fixed" else rot * s
        q.label, q.color = name, bd.Color(col)
        out.append((q, grp))

    add(p23(m.MARKS), "PL-P23 Azimuth flag and scale", PR, "fixed")
    for i, (x, y) in enumerate(p.FLAG_M3):
        add(bd.Pos(x, y, p.Z_RING + T_BASE) * m.lowhead(3, 8, 5.7, 1.65), f"PL-E08 Button screw M3 x 8 azimuth flag {i + 1}", ST, "fixed")
    add(p24(), "PL-P24 Azimuth sensor bracket", PR, "az")
    for i, (x, y) in enumerate(p.HOME_M3):
        add(bd.Pos(x, y, p.Z2 + T_BRK) * m.lowhead(3, 8, 5.7, 1.65), f"PL-E08 Button screw M3 x 8 azimuth sensor {i + 1}", ST, "az")
    for put, name in ((place_az(), "azimuth"), (place_alt(), "altitude")):
        add(put * board(), f"PL-E12 Home sensor board {name}", PCBC, "az")
        for i, s in enumerate(screws()):
            add(put * s, f"PL-E13 Screw M2 x 5 {name} {i + 1}", ST, "az")
    cap, a, r = frame_cap(lat), math.radians(CAP["a"]), p.PIV["dk"] / 2
    add(cap * p25(), "PL-P25 Altitude flag", PR, "tilt")
    d = (math.cos(a), math.sin(a), 0)
    s = bd.Plane(origin=(r * d[0], r * d[1], CAP["x"][0] + 3.2), x_dir=(0, 0, 1), z_dir=d).location * (m.cyl(3.0, 0, 5) - m.hexa(1.5, 3.5, 9))
    add(cap * s, "PL-H49 Set screw M3 x 5 altitude flag", ST, "tilt")
    return out


if __name__ == "__main__":
    for f in (p23, p24, p25):
        s = f()
        b = s.bounding_box().size
        print(f"{s.label}: {b.X:.1f} x {b.Y:.1f} x {b.Z:.1f} mm, {s.volume * 1.27e-3:.1f} g, {len(s.solids())} solid, valid {s.is_valid}")
    print(f"azimuth: edge of the flag {math.hypot(R_AZ, T_AZ):.1f} mm from the axis, 0.05 mm is {60 * math.degrees(0.05 / R_AZ):.1f} arcmin; one degree is {math.radians(1) * SCALE['r'][0]:.2f} mm on the scale")
    print(f"altitude: edge {R_FLAG - DIP / 2:.1f} mm from the axis, 0.05 mm is {60 * math.degrees(0.05 / (R_FLAG - DIP / 2)):.0f} arcmin = {math.radians(1) * 75.5 * math.degrees(0.05 / (R_FLAG - DIP / 2)):.2f} mm of rod")
