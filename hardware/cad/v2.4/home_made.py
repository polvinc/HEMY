"""HEMY v2.4 alt/az base: azimuth nut B08 and cross pin B07 made at home from bar, without a lathe, and three printed
guides, with their dimensions.

    python home_made.py                 # checks, then STEP and STL files into the repository
    python home_made.py some/folder     # the same tree below another folder, to try

DESIGNED AND CALCULATED ONLY, NEVER MADE, PRINTED OR TESTED. The normal way is to order both parts from the shop.
The steps are in docs/kits/v2.4-options.md.

B08: hexagon bar 22 on its corner in the V-way of B01. Two neighbour faces of a hexagon make 120 deg, like the V-way.
     The two lower faces are made slightly round on emery paper in the real V-way, so that the nut can turn there.
B07: round bar 14 h9 in stainless steel.
A printed guide only gives the PLACE of a hole. The pillar drill makes the hole square, and the level test shows it.

Threads are plain holes of the tap-drill diameter. mm and degrees. The two parts are drawn at the same place as b08()
and b07() in model.py. Each guide has its own axes, see its function.
"""

import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import build123d as bd

import model as m
import params as p

BRASS, STAINLESS = m.COLOUR["B08"], "#b4bbc2"
T30 = math.tan(math.radians(p.V_ANGLE))

# ------------ bars, largest size and tolerance
AF, AF_TOL = 22.0, 0.13  # brass hexagon bar 22 h11, across the flats
ROD, ROD_MIN = 14.0, 13.96  # stainless bar 14 h9 (0 / -0.043). Do not use it below ROD_MIN

# ------------ nut B08 from hexagon bar. Heights from its flat bottom are those of the drawing of B08
L_NUT = 13.0  # along the bar, the same as the neck of the turned nut
CORNER_Z = p.V_NUT["z_out"] - p.V_NUT["r_out"] * T30  # sharp corner of the V-way in B01 (8.95)
FLAT_Z = 12.7  # flat bottom of the nut: 0.29 above the floor of the V-way
EXTRA = 0.2  # the cross hole is drilled this much too high above the V faces. The emery takes it off again
SWING = 12.0  # deg each side on the emery paper. 8.29 are used
NORTH = (1.0, 4.0)  # bevel of the lower north edge, depth and height: the V-way ends in a cone there
M3_LENGTH = 12.0  # pinch screw: no flat for its head, so 2 mm longer than in the turned nut

# ------------ pin B07
X_WEST, X_EAST = p.FORK[0] + 0.5 - p.X_S, p.X_CRADLE - 0.5 - p.X_S  # -13 and 14.5 from the screw
FLAT_PIN = 12.2  # length of the filed flat, in the middle of the M6 hole

# ------------ printed guides. A printed hole comes out small: the bores are printed at 4.6 and opened once with the
# 5.0 drill that makes the part. All other spaces are 0.3 wide on each side
D_BORE, D_DRILL = 4.6, p.TAP["M6"]
D_M4 = p.TAP["M4"]  # M4 thread cut in the print
AIR = 0.3
WALL = 5.0


def cut_v(s, z_corner, turn=0.0):
    """keeps the part of the nut above a V-way with its corner at z_corner, turned about Z"""
    w = 40.0
    v = m.polygon([(0, z_corner), (w, z_corner + w * T30), (w, 90), (-w, 90), (-w, z_corner + w * T30)])
    way = bd.Pos(0, 40, 0) * bd.extrude(bd.Plane.XZ * v, amount=80)
    return s & (bd.Pos(p.X_NUT, p.Y_AZ, 0) * bd.Rot(0, 0, turn) * way)


def bar(length, z_corner):
    """hexagon bar along Y, one corner down, from the south face of the nut to the north"""
    six = bd.Rot(0, 0, 30) * bd.RegularPolygon(AF / 2, 6, major_radius=False)
    s = bd.extrude(bd.Plane.XZ * six, amount=-length)
    return bd.Pos(p.X_NUT, p.Y_AZ - L_NUT / 2, z_corner + AF / math.sqrt(3)) * s


def nut(emery=True):
    """emery = False: drilled, sawn and slit, before the emery paper"""
    x, y = p.X_NUT, p.Y_AZ
    shoulder, slit, pinch, top = p.NUT_Z
    s = bar(L_NUT, CORNER_Z - EXTRA)
    s &= m.box(x - 30, x + 30, y - 30, y + 30, FLAT_Z, top)
    for sx in (1, -1):  # both sides sawn off: the altitude screw needs this room at 65 deg
        s -= m.box(x + sx * p.NUT_R, x + sx * 30, y - 30, y + 30, shoulder, 60)
    s -= m.cylx(p.TAP["M6"] / 2, x - 20, x + 20, y, p.Z_AZ) + m.cylz(p.TAP["M6"] / 2, 0, p.NUT_AXIAL, x, y)
    s -= m.box(x - 20, x + 20, y - p.NUT_SLIT / 2, y + p.NUT_SLIT / 2, slit, 60)
    s -= m.cyly(1.7, y - 20, y, x, pinch) + m.cyly(p.TAP["M3"] / 2, y, y + 20, x, pinch)
    if emery:
        for i in range(13):  # the V faces of the way in 13 positions of the swing
            s = cut_v(s, CORNER_Z, -SWING + i * SWING / 6)
        c, h = NORTH
        n, z = y + L_NUT / 2, FLAT_Z
        edge = m.polygon([(n - c, z - 1), (n + 1, z - 1), (n + 1, z + h), (n, z + h), (n - c, z)])
        s -= bd.Pos(x - 30, 0, 0) * bd.extrude(bd.Plane.YZ * edge, amount=60)
    return m.lab(m.solid(s), "B08_home_made_nut", BRASS)


def pin():
    """round bar with a filed flat and the M6 hole"""
    s = m.solid(m.cylx(ROD / 2, p.X_S + X_WEST, p.X_S + X_EAST))
    s = m.solid(s.chamfer(0.5, None, s.edges().filter_by(bd.GeomType.CIRCLE)))
    s -= m.box(p.X_S - FLAT_PIN / 2, p.X_S + FLAT_PIN / 2, -20, 20, p.W_HEAD, 20)
    s -= m.cylz(p.TAP["M6"] / 2, -20, 20, p.X_S, 0)
    return m.lab(m.solid(s), "B07_home_made_pin", STAINLESS)


def guide_nut():
    """drill guide for the nut, pushed on the end of the bar. x = 0 and z = 0: sharp lower corner of the bar, y = 0:
    middle of the nut. Open on the side x < -9.8, so that the bar itself lies on the drill table"""
    x0, x1, z0, z1 = -9.8, 24.0, -8.0, 33.0
    y0, y1 = -L_NUT / 2 - WALL, 10.0
    w = AF / 2 + AIR
    way = [(-6, 3.0), (6, 3.0), (6, 6 * T30), (w, w * T30), (w, 26.2), (-40, 26.2), (-40, 40 * T30), (-6, 6 * T30)]
    s = m.box(x0, x1, y0, y1, z0, z1)
    s -= bd.Pos(0, -L_NUT / 2, 0) * bd.extrude(bd.Plane.XZ * m.polygon(way), amount=-40)
    s -= m.cylx(D_BORE / 2, 0, 40, 0, p.Z_AZ - CORNER_Z + EXTRA)  # cross hole
    s -= m.cylz(D_BORE / 2, -20, 5)  # hole of the spring screw, from below
    s -= m.cylz(D_M4 / 2, 20, 40)  # M4 screw that presses the bar into the V
    return m.lab(m.solid(s), "guide_nut", m.PRINT)


R_PIN_BORE = ROD / 2 + 0.15
Z_PIN = ROD / 2 - R_PIN_BORE  # the M4 screw presses the pin on the lower side of the bore


def guide_pin():
    """file and drill guide for the pin. x = 0: M6 hole, z = 0: middle of the bore. The floor of the window stops the
    file. For the drill it is turned over and stands on its two feet. After the 5.0 drill, its bore is opened to 6.5 down
    to the steel: a short M6 tap would not reach through guide and pin (22.9 together)"""
    s = m.box(X_WEST - WALL, 18, -12, 12, -17.5, 18)
    s -= m.cylx(R_PIN_BORE, X_WEST, 40)
    s -= m.box(-FLAT_PIN / 2, FLAT_PIN / 2, -20, 20, Z_PIN + p.W_HEAD + 0.05, 40)
    s -= m.cylz(D_BORE / 2, -30, 0) + m.cylz(D_M4 / 2, 0, 40, 11.5)
    return m.lab(m.solid(s), "guide_pin", m.PRINT)


FLANGE_MAX, FLANGE_MIN_T = 15.5, 0.8  # flanged bush PAF08075 or PAF08055: flange 15 +-0.5, 0.8 to 1.0 thick
X_FLANGE = (-28.5, -9.5, 9.5, 28.5)


def file_plate():
    """holds the four flanges H04 of the azimuth ring, sliding side down, while their sawn tubes are filed away"""
    s = m.box(-40, 40, -14, 14, -8, 8)
    for x in X_FLANGE:
        s -= m.ringz(FLANGE_MAX / 2 + 0.25, 3.7, 7.4, 9, x)
    return m.lab(m.solid(s), "file_plate", m.PRINT)


# ------------ checks
def volume(a, b):
    """common volume of two solids"""
    r = a & b
    if not r:
        return 0.0
    return sum(o.volume for o in (r if isinstance(r, (list, tuple)) else [r]))


def in_way(part, az, lift=0.0, south=0.0):
    """moves the nut along the V-way to its place at this azimuth, or `south` mm more"""
    x, y = p.X_NUT, p.az_nut(az)[1]
    return bd.Pos(x, y - south, lift) * bd.Rot(0, 0, az) * bd.Pos(-x, -p.Y_AZ, 0) * part


def checks():
    """list of (name, passed, value)"""
    res = []

    def ok(name, passed, value):
        res.append((name, bool(passed), value))

    b01, n, raw, q = m.b01(), nut(), nut(emery=False), pin()
    x, y = p.X_NUT, p.Y_AZ
    v = [volume(in_way(n, az, 0.02), b01) for az in (0, 4, -4, p.AZ_STOP, -p.AZ_STOP)]
    ok("nut clear of B01 at 0, 4 and 8.29 deg, both sides", max(v) < 0.02, f"{max(v):.3f} mm3, nut 0.02 higher")
    v = volume(in_way(n, 0, -0.05), b01)
    ok("nut touches the V-way", v > 0.05, f"{v:.2f} mm3, nut 0.05 lower")
    floor = p.T_B01 - (m.way(p.T_B01, 0) - p.V_NUT["r_floor"]) * T30
    ok("nut above the floor of the V-way", FLAT_Z - floor >= 0.2, f"{FLAT_Z - floor:.2f}")
    half = (FLAT_Z - CORNER_Z) / T30
    line = (m.way(p.T_B01, 0) - half) / math.cos(math.radians(p.V_ANGLE))
    ok("contact lines", line >= 4.4, f"two, {line:.1f} long")
    d = p.NUT_AXIAL + 1.5
    ok("drill tip of the lower hole under the cross thread", p.Z_AZ - 3.0 - d >= 0.2, f"{p.Z_AZ - 3.0 - d:.2f}")
    pinch, top = p.NUT_Z[2], p.NUT_Z[3]
    wall = pinch - 1.7 - p.Z_AZ - 3
    ok("metal between the 3.4 hole and the cross thread", wall >= 1.0, f"{wall:.1f}")
    grip, room = M3_LENGTH - L_NUT / 2 - p.NUT_SLIT / 2, (L_NUT - p.NUT_SLIT) / 2
    ok("M3 thread in the north half", 4 <= grip <= room, f"{grip:.2f} of {room:.2f}")
    cover = m.p07()
    ok("dust cover P07 fits", volume(n, cover) < 0.001, f"gap {n.distance_to(cover):.2f}")
    head = 4.0 + p.NUT_R - L_NUT / 2 - 3.0
    ok("M3 head inside the cover", head >= 0.5, f"{head:.1f} to its south wall")
    own = ("B01", "B08", "P07", "H05_nut", "H12_nut", "H16_az", "H22_nut", "H23_nut", "P12_centring_ring_nut")
    for az in (p.AZ_STOP, -p.AZ_STOP):
        others = [part for part in m.base(p.LAT_STOP[1], az, True) if not part.label.startswith(own)]
        gap, name = min((in_way(n, az).distance_to(part), part.label) for part in others)
        ok(f"nut clear of all other parts, 65.3 deg, azimuth {az:+.2f}", gap >= 1.0, f"{gap:.2f} to {name}")

    long, turned = q.bounding_box().size.X, m.b07().bounding_box().size.X
    ok("pin as long as the turned pin", abs(long - turned) < 0.01, f"{long:.1f}")
    ok("head of the M6 screw on the flat, 11.05 over its corners", FLAT_PIN >= 11.3, f"flat {FLAT_PIN} long")
    beside = min(abs(g - p.X_S) for g in p.GRUB_X) - 1.7 - FLAT_PIN / 2
    ok("set screws M4 press beside the flat", beside >= 1, f"{beside:.1f}")
    ok("gap of the pin in the bore 14 H7", 14.018 - ROD_MIN < 0.06, f"0 to {14.018 - ROD_MIN:.3f}")

    # guides with the largest and the smallest bar in them
    g = guide_nut()
    low = CORNER_Z - EXTRA
    to_guide = bd.Pos(-x, -y, -low)
    stick = bar(60, low) & m.box(x - 30, x + 30, y - 30, y + 90, FLAT_Z, 60)  # its lower corner is filed first
    v = volume(bd.Pos(0, 0, 0.01) * to_guide * stick, g)
    ok("guide of the nut: the largest bar goes in", v < 0.02, f"{AIR} free at the side")
    under = g.bounding_box().min.X + (AF - AF_TOL) / 2
    ok("guide of the nut: the bar lies on the table, not the guide", under > 0.8, f"{under:.1f} under the guide")
    r = D_BORE / 2 - 0.01
    bores = volume(m.cylx(r, 5, 40, 0, p.Z_AZ - low), g) + volume(m.cylz(r, -20, 3), g)
    there = to_guide * raw
    holes = volume(there, m.cylx(2.49, -20, 20, 0, p.Z_AZ - low)) + volume(there, m.cylz(2.49, 0, 10.4))
    ok("guide of the nut: bores in line with the holes of the nut", bores + holes < 0.001, "both")
    h = guide_pin()
    rod = bd.Pos(-p.X_S, 0, Z_PIN + 0.001) * q
    ok("guide of the pin: the pin goes in", volume(rod, h) < 0.02, f"{2 * (R_PIN_BORE - ROD / 2):.1f} free, printed")
    left = R_PIN_BORE + Z_PIN + p.W_HEAD + 0.05
    ok("guide of the pin: height that the file leaves", 12.4 <= left <= 12.6, f"{left:.2f} for {ROD / 2 + p.W_HEAD}")
    deep = 18 - (Z_PIN + ROD / 2) - 9
    ok("guide of the pin: set screw M4x6 on 3 mm of copper stays inside the foot", deep >= 1, f"{deep:.1f}")
    f = file_plate()
    proud = FLANGE_MIN_T - 0.6
    ok("file plate: the thinnest flange stands out", proud >= 0.15, f"{proud:.1f}")
    for part in (n, raw, q, g, h, f):
        name = part.label + (" before the emery" if part is raw else "")
        ok(f"{name}: one closed solid", part.is_valid and len(part.solids()) == 1, f"{part.volume / 1000:.1f} cm3")
    return res


METAL = {"Azimuth cross nut (home-made option)": nut, "Cross pin (home-made option)": pin}
# printed guides: function, turn that lays the part on the print bed. No support needed
GUIDES = {
    "Drill guide for the nut (home-made option)": (guide_nut, bd.Rot(90, 0, 0)),
    "Guide for the pin (home-made option)": (guide_pin, bd.Rot(0, 0, 0)),
    "File plate for the ring flanges (home-made option)": (file_plate, bd.Rot(0, 0, 0)),
}


def main(root):
    from export import write_step, write_stl

    res = checks()
    for name, passed, value in res:
        print("ok  " if passed else "FAIL", name, "|", value)
    print(f"{sum(r[1] for r in res)} of {len(res)} checks pass")
    step, stl = root / "hardware/step/v2.4", root / "hardware/stl/v2.4"
    for folder in (step, stl):
        folder.mkdir(parents=True, exist_ok=True)
    for name, make in METAL.items():
        write_step(make(), step / f"HEMY2.4 - {name}.step")
    for name, (make, turn) in GUIDES.items():
        part = make()
        write_step(part, step / f"HEMY2.4 - {name}.step", exact_edges=False)
        write_stl(turn * part, stl / f"HEMY2.4 - {name}.stl")
    return all(r[1] for r in res)


if __name__ == "__main__":
    good = main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[3])
    sys.exit(0 if good else 1)
