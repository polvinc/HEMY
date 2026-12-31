#!/usr/bin/env python3
"""HEMY Polar Base: PL-P19, a printed hood over both motors, their belts and their pulleys. Designed and calculated only, never printed.

    python hood.py [FOLDER]        # prints the sizes; with a folder: writes the STEP and the STL there

One piece, open below, in the frame of the azimuth plate (params.py). It turns with the base in azimuth and does not lean: the altitude motor moves
inside it. It slides on from the south and is held by three screws: two M3 x 8 (PL-K29) in two threads M3 of the motor plate PL-B07, one M4 x 10
(PL-K30) in the third thread M4 of the east cheek. To let the thin nut of the east cone screw pass, push the end of the tongue outwards by a few millimetres.
Outer shape: a block cut by flat faces, each 3.5 to 4 mm from what the motors sweep from 30.5 to 60.5 deg. Then a shell of 2 mm. Print it roof down.
Two notches in it leave the crowns of both wheels to a finger, motors in place and without current. freecad/tools/polar_base.py draws the same part again with its own features, from the same numbers."""
import math
import sys

import build123d as bd

import model as m
import motors as k
import params as p

T = 2.0                                            # wall
Z_LOW, Z_ROOF = -8.0, 74.42                        # open lower edge, outside of the roof
Y_NORTH, Y_BAY = -69.5, -21.0                      # north edge, and north edge of the bay of the azimuth belt, west of PL-B07
X_WEST, X_PLATE, X_EAST, Y_SOUTH = -76.5, k.X_A, 50.4, -132.57      # X_PLATE = outer face of PL-B07: the hood touches it over PLAY
PLAY = 0.2                                         # between the hood and PL-B07
CORNER = (120.28, 123.68)                          # south-east and south-west corners, upright faces at 45 deg: distance from the azimuth axis
# leaning faces: normal, distance from the origin
FACES = dict(slope=((0, -1, 1), 120.77), lean=((0, -37, 18.3), 126.65), eastf=((1, 0, 1), 70.31), westf=((-1, 0, 1), 80.51), cse=((1, -1, 1), 119.86), csw=((-1, -1, 1), 119.48),
             e2=((1, -2, 1), 130.48), w2=((-1, -2, 1), 131.97), w4=((-2.4, -1.1, 1), 111.42))
PAD = dict(t=3.0, y=(-69.0, -38.5), z=44.8, top=60.2)      # pad on PL-B07 round the two M3, top: height of its leaning upper side at x = X_PLATE
BORE_M3, HEAD_M3 = 3.4, 6.8                        # way of the two screws M3
# two notches for a finger that turns the crowns: in the roof for PL-P04, in the west wall for PL-P20. From, to, corners
N_ALT = dict(x=(-34.0, 20.0), y=(-90.0, -60.0), z=(60.0, 90.0), r=8.0)
N_AZ = dict(y=(-36.0, -10.0), z=(2.0, 40.0), x=(-90.0, -66.0), r=8.0)
TONGUE = ((-72, -8), (-72, 28), (-66, 28), (-26, 33), (-17.6, 33.6), (-11.6, 31.5), (-10.1, 27), (-12.6, 21.5), (-54, 21), (-60, 14), (-60, -8))      # Y, Z
T_TONGUE, BOSS, BORE_M4 = 2.6, 8.0, 4.5
AIR = dict(x=(-34, -22, -10, 2, 14, 26), w=4.0, z=(0.0, 14.0))      # six slots in the south wall, for the air
TIE = dict(y=-50.0, z=25.6, d=5.4, w=1.8, h=3.4)   # two slots in the tongue: tie of the cable of the mount, 5 thick, that comes down there at 45 deg
TEXT = dict(t="HEMY", h=17.0, x=-12.0, z=37.0, deep=0.8)


def unit(n):
    q = math.hypot(*n)
    return tuple(c / q for c in n)


def corners(t=0.0, y1=Y_BAY):
    """outline seen from above, t inside the outer faces"""
    e, w, s, r = X_EAST - t, X_WEST + t, Y_SOUTH + t, math.sqrt(2)
    a, b = (CORNER[0] - t) * r, (CORNER[1] - t) * r                   # x - y = a, -x - y = b
    return [(e, y1), (e, e - a), (a + s, s), (-b - s, s), (w, -b - w), (w, y1)]


def block(t=0.0, z0=Z_LOW, y1=Y_BAY):
    s = m.prism(corners(t, y1), z0, Z_ROOF - t)
    for n, d in FACES.values():
        n = unit(n)
        s = bd.split(s, bisect_by=bd.Plane(origin=tuple(c * (d - t) for c in n), z_dir=n), keep=bd.Keep.BOTTOM)
    return s


def yz(pts, x0, x1):
    return bd.Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)).location * m.prism(pts, 0, x1 - x0)


def text_plane():
    n = unit(FACES["lean"][0])
    return bd.Plane(origin=(TEXT["x"], (FACES["lean"][1] - TEXT["z"] * n[2]) / n[1], TEXT["z"]), x_dir=(1, 0, 0), z_dir=n)


def notches():
    a, z = N_ALT, N_AZ
    n = m.box(*a["x"], *a["y"], *a["z"])
    n = bd.fillet(n.edges().filter_by(bd.Axis.Z).group_by(bd.Axis.Y)[0], a["r"])
    q = m.box(*z["x"], *z["y"], *z["z"])
    return n + bd.fillet(q.edges().filter_by(bd.Axis.X).group_by(bd.Axis.Y)[0], z["r"])


def arrow(x, y, dx, dy, size):
    """triangle that points to (dx, dy), its middle at (x, y)"""
    return bd.Pos(x, y) * bd.Polygon((dx * size, dy * size), (-dy * size * 0.8, dx * size * 0.8), (dy * size * 0.8, -dx * size * 0.8), align=None)


def marks():
    """which way to push a crown. On the roof, read from the south: to the east = the latitude grows. On the west wall: up = the axis goes to the west"""
    b = lambda t, size: bd.Text(t, font_size=size, font="Arial", font_style=bd.FontStyle.BOLD)
    roof = bd.Plane(origin=(-7, -94.0, Z_ROOF), x_dir=(1, 0, 0), z_dir=(0, 0, 1))
    west = bd.Plane(origin=(X_WEST, -47.0, 19.0), x_dir=(0, -1, 0), z_dir=(-1, 0, 0))
    out = [roof * q for q in (arrow(-21.5, 0, -1, 0, 2.6), bd.Pos(-11, 0) * b("LAT –", 4.6), bd.Pos(9, 0) * b("LAT +", 4.6), arrow(19.5, 0, 1, 0, 2.6))]
    out += [west * q for q in (arrow(-5, 7, 0, 1, 4.0), bd.Pos(4, 8.6) * b("W", 9), arrow(-5, -7, 0, -1, 4.0), bd.Pos(4, -8.6) * b("E", 9))]
    return [bd.extrude(q, amount=-TEXT["deep"]) for q in out]


def p19(text=True):
    x0 = X_PLATE - PLAY
    s = block() - block(T, Z_LOW - 5, Y_BAY + 1) - m.box(x0, 95, Y_NORTH, 0, Z_LOW - 1, 95)
    # the pad: its upper side is parallel to the leaning west face and lies in its wall
    x1, top = x0 - PAD["t"], PAD["top"]
    s += bd.Pos(0, PAD["y"][1], 0) * bd.Plane.XZ.location * m.prism([(x0, PAD["z"]), (x0, top - PLAY), (x1, top - PLAY - PAD["t"]), (x1, PAD["z"])], 0, PAD["y"][1] - PAD["y"][0])
    for y, z in p.HOOD_M3:
        s -= m.cyl_x(BORE_M3, x1 - 1, x0 + 1, y, z) + m.cyl_x(HEAD_M3, x1 - 40, x1, y, z)
    s -= notches()
    # tongue on the east cheek, below the cone screw of the yoke
    y, z = p.CHEEK_M4[2]
    s += yz(TONGUE, X_EAST - T_TONGUE, X_EAST) + m.cyl_x(BOSS, p.X_OUT + 0.1, X_EAST, y, z)
    s -= m.cyl_x(BORE_M4, p.X_OUT - 5, X_EAST + 5, y, z)
    for x in AIR["x"]:
        s -= m.box(x - AIR["w"] / 2, x + AIR["w"] / 2, Y_SOUTH - 5, Y_SOUTH + 8, *AIR["z"])
    for q in (-TIE["d"], TIE["d"]):
        s -= bd.Pos(X_EAST, TIE["y"] + q, TIE["z"]) * bd.Box(12, TIE["w"], TIE["h"])
    if text:
        s -= bd.extrude(text_plane() * bd.Text(TEXT["t"], font_size=TEXT["h"], font="Arial", font_style=bd.FontStyle.BOLD), amount=-TEXT["deep"])
        for q in marks():
            s -= q
    return m.one(s, "PL-P19 Motor hood")


def screws():
    """in place at azimuth 0"""
    x, out = X_PLATE - PLAY - PAD["t"], []
    for i, (y, z) in enumerate(p.HOOD_M3):
        out.append((k.socket(3, 8, 5.7, 1.65, x, y, z, (1, 0, 0), 2), f"PL-K29 Button screw M3 x 8 hood {i + 1}"))
    out.append((k.socket(4, 10, 7.0, 2.8, X_EAST, *p.CHEEK_M4[2], (-1, 0, 0), 2.5), "PL-K30 Low head screw M4 x 10 hood"))
    return out


def tie():
    """PL-K31, bought cable tie 2.5 wide. Put it in its slots before the hood goes on: between the tongue and the cheek there are 2.3 mm"""
    y, z, a, x0, x1 = TIE["y"], TIE["z"], TIE["d"] + 0.5, X_EAST - T_TONGUE - 0.05, X_EAST + 5.6
    s = m.box(x0 - 1, x1 + 1, y - a, y + a, z - 1.25, z + 1.25) - m.box(x0, x1, y - a + 1, y + a - 1, z - 2, z + 2)
    return s + m.box(X_EAST + 0.6, X_EAST + 5.1, y - a - 4, y - a, z - 2.1, z + 2.1)


def assembly(lat=48.0, az=0.0):
    """list of (shape, group), as model.assembly"""
    out, rot = [], bd.Rot(0, 0, -az)
    for s, name, col in [(p19(), "PL-P19 Motor hood", "#2f353d")] + [(s, n, "#9aa0a6") for s, n in screws()] + [(tie(), "PL-K31 Cable tie hood", "#17191c")]:
        q = rot * s
        q.label, q.color = name, bd.Color(col)
        out.append((q, "az"))
    return out


if __name__ == "__main__":
    h = p19()
    b = h.bounding_box().size
    print(f"PL-P19: {b.X:.1f} x {b.Y:.1f} x {b.Z:.1f} mm, {h.volume / 1000:.1f} cm3, {h.volume * 1.07e-3:.0f} g in ASA, {h.volume * 1.27e-3:.0f} g in PETG, {len(h.solids())} solid, valid {h.is_valid}")
    print(f"screws M3 x 8: {8 - PAD['t'] - PLAY:.1f} mm in PL-B07 of {k.T_B07:g}; screw M4 x 10: {10 - (X_EAST - p.X_OUT):.1f} mm in the cheek of {p.T_CHEEK:g}")
    if len(sys.argv) > 1:
        d = sys.argv[1].rstrip("/") + "/"
        bd.export_step(h, d + "PL-P19 Motor hood.step")
        bd.export_stl(h, d + "PL-P19 Motor hood.stl")
