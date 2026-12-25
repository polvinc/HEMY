"""HEMY Polar Base: two optional interface parts, with their dimensions.

DESIGNED AND CALCULATED ONLY, NEVER BUILT OR TESTED. A qualified person must check the design before anybody makes
or uses it.

1. Adapter for Sky-Watcher EQ5 / HEQ5 / EQ6 tripods: plate B10 and one steel bush (B10a M10 or B10b M12).
   The sizes of the tripod heads come from shops and forums, not from a maker's drawing.
   MEASURE YOUR TRIPOD FIRST: thread and pitch of the centre screw, how far it rises, place and height of the peg.
2. Vixen option for quick release: saddle plate B11, a bought two-screw saddle, dovetail bar B12.
   LIMIT: 10 kg of equipment. The hole pattern of the saddle comes from shop figures, not from a drawing.
   BUY THE SADDLE FIRST, MEASURE IT, change M6_SADDLE below, then order.

Threads are plain holes of the tap-drill diameter. mm and degrees.
B10 and the bushes: Z up, angles from +X (east) toward +Y (pole), as in params.py.
B11 and B12: on the RA axis, x east, y toward the low side, z along the RA axis.
"""

import math

import build123d as bd

import params as p

ALU, ALU2, STEEL = "#7fabd8", "#a9bacd", "#b4bbc2"

# ------------ 1. tripod adapter plate B10
D_PLATE, T_PLATE = 120.0, 15.0
D_BORE = 29.6  # passes the bush. The EQ6 bore is reported as 29 to 30.3
D_SEAT, H_SEAT = 48.0, 5.2  # counterbore from above for the flange of the bush
R_M3, A_M3, DRILL_M3, H_M3 = 19.5, (90.0, 270.0), p.TAP["M3"], 7.5  # two M3 that hold the bush
D_M6, D_CB6, H_CB6 = 6.6, 11.0, 6.8  # four screws M6 x 20 from below, on the circle p.R_EQ of the tripod plate B01
A_PEG = 330.0  # deg, slot for the azimuth peg of the tripod
W_PEG, R_PEG = 15.0, 36.0  # its width, centre of its round inner end. Open to the rim: pegs from R 37 to 48
W_NUT, H_NUT = 22.0, 8.0  # relief under the slot for the lock nut of the peg

# ------------ bushes B10a and B10b, turned steel
D_FL, H_FL, D_SHANK, L_SHANK = 47.6, 5.0, 28.8, 27.0
BUSH = {"M10": 8.5, "M12": 10.2}  # tap drills: M10 x 1.5 (EQ5, HEQ5), M12 x 1.75 (EQ6)

# ------------ 2. saddle plate B11
T_B11 = 10.0
D_B11 = 64.0  # same rim as the mount flange: it sits between the three pins of the cradle B04, 0.15 mm free
# ears east and west. Not wider: the horn of the east cheek (x 40.3 and more) comes up beside them above 48 deg
X_B11, N_B11, R_B11 = 39.5, 22.0, 5.0
# holes for the bought saddle: 38 mm square and a 35 mm pair. MEASURE YOUR SADDLE FIRST
M6_SADDLE = ((19, 19), (-19, 19), (19, -19), (-19, -19), (17.5, 0), (-17.5, 0))

# ------------ dovetail bar B12
W_BAR, H_BAR, L_BAR, ANGLE = 44.0, 15.0, 110.0, 15.0  # wide side down, flanks 15 deg from the vertical
M5_BAR = p.M5_FL[2:]  # four of the six flange screws. The other two would cut the flanks
D_M5, D_CB5, H_CB5 = 5.5, 9.5, 5.5  # M5 x 16: 6.5 mm in the flange, never more
M6_BAR, H_CB6B = (26.87, 0.0), 6.2  # one more screw M6 x 16, only for the flange of the Power kit
X_STOP = 49.5  # M5 button-head stop screws under the bar ends


def cyl(r, z0, z1, x=0.0, y=0.0):
    return bd.Pos(x, y, (z0 + z1) / 2) * bd.Cylinder(r, z1 - z0)


def pol(r, a):
    return r * math.cos(math.radians(a)), r * math.sin(math.radians(a))


def lab(s, name, colour):
    s.label, s.color = name, colour
    return s


def b10():
    """adapter plate, z = 0 on the tripod head"""
    t = T_PLATE
    s = bd.chamfer(cyl(D_PLATE / 2, 0, t).edges(), 0.8)
    s -= cyl(D_BORE / 2, -1, t + 1) + cyl(D_SEAT / 2, t - H_SEAT, t + 1)
    for a in A_M3:
        s -= cyl(DRILL_M3 / 2, t - H_SEAT - H_M3, t, *pol(R_M3, a))
    for a in p.A_EQ:
        x, y = pol(p.R_EQ, a)
        s -= cyl(D_M6 / 2, -1, t + 1, x, y) + cyl(D_CB6 / 2, -1, H_CB6, x, y)

    def slot(w, z0, z1):
        open_end = bd.Pos((R_PEG + 80) / 2, 0, (z0 + z1) / 2) * bd.Box(80 - R_PEG, w, z1 - z0)
        return bd.Rot(0, 0, A_PEG) * (cyl(w / 2, z0, z1, R_PEG) + open_end)

    s -= slot(W_PEG, -1, t + 1) + slot(W_NUT, -1, H_NUT)
    return lab(s, "B10_tripod_adapter", ALU)


def bush(thread):
    """thread = "M10" (EQ5, HEQ5) or "M12" (EQ6). z = 0 on the top face of the flange, nose down"""
    s = cyl(D_FL / 2, -H_FL, 0) + cyl(D_SHANK / 2, -H_FL - L_SHANK, -H_FL)
    s = bd.chamfer(s.edges().sort_by(bd.Axis.Z)[0], 1.5)
    s -= cyl(BUSH[thread] / 2, -50, 1)
    for a in A_M3:  # two countersunk screws M3
        x, y = pol(R_M3, a)
        s -= cyl(1.7, -10, 1, x, y) + bd.Pos(x, y, -0.775) * bd.Cone(1.7, 3.35, 1.65)
    return lab(s, f"B10_bush_{thread}", STEEL)


def b11():
    """saddle plate, bolted on the cradle in place of the mount flange. z = 0 on the cradle"""
    s = cyl(D_B11 / 2, 0, T_B11) + bd.extrude(bd.RectangleRounded(2 * X_B11, 2 * N_B11, R_B11), amount=T_B11)
    corners = [
        e
        for e in s.edges().filter_by(bd.Axis.Z)
        if abs(math.hypot(e.center().X, e.center().Y) - D_B11 / 2) < 0.01 and abs(abs(e.center().Y) - N_B11) < 0.01
    ]
    s = bd.fillet(corners, 4)
    for x, n in p.M5_FL:
        s -= cyl(p.TAP["M5"] / 2, -1, T_B11 + 1, x, -n)
    for x, n in M6_SADDLE:
        s -= cyl(p.TAP["M6"] / 2, -1, T_B11 + 1, x, -n)
    return lab(s, "B11_saddle_plate", ALU)


def b12():
    """dovetail bar under the mount flange. z = 0 on its wide face, which looks away from the mount"""
    a = W_BAR / 2
    b = a - H_BAR * math.tan(math.radians(ANGLE))
    profile = bd.make_face(bd.Polyline((-a, 0), (a, 0), (b, H_BAR), (-b, H_BAR), close=True))
    s = bd.Pos(-L_BAR / 2, 0, 0) * bd.extrude(bd.Plane.YZ * profile, amount=L_BAR, dir=(1, 0, 0))
    s = bd.chamfer(s.edges().filter_by(bd.Axis.X).group_by(bd.Axis.Z)[0], 0.8)
    for x, n in M5_BAR:
        s -= cyl(D_M5 / 2, -1, 30, x, -n) + cyl(D_CB5 / 2, -1, H_CB5, x, -n)
    x, n = M6_BAR
    s -= cyl(D_M6 / 2, -1, 30, x, -n) + cyl(D_CB6 / 2, -1, H_CB6B, x, -n)
    for sx in (1, -1):
        s -= cyl(p.TAP["M5"] / 2, -1, 10, sx * X_STOP)
    return lab(s, "B12_dovetail_bar", ALU2)
