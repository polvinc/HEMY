"""HEMY Polar Base, motor kit: end switches for both axes, with their dimensions.

DESIGNED AND CALCULATED ONLY, NEVER BUILT OR TESTED. The switches are meant to stop the motors before the metal
stops. They do not replace the main switch, and somebody stays beside the base.

Three identical switches with a roller lever guard the four ends:
1. Altitude, both ends: cam P18 turns with the cradle and presses one switch on the belt cover P05.
2. Azimuth, plus end: the machined edge of the tripod plate B01 presses a switch under block P15.
3. Azimuth, minus end: the roller stands on B01 and falls off the same edge.
P15 is clamped on the south edge of the east cheek. No machined part changes. P18 replaces the pointer P11.

    python end_switches.py      # trip points, margins, travel of the switches

Frame: the cheeks stand still, azimuth 0, x east, y toward the pole, z up. mm and degrees.
SIGN: the names and marks AZ+ and AZ- follow the compass and the OAPA firmware: + = base turned clockwise, seen from
above. Angles in this code follow the 3D model, which counts the other way: AZ+ is at az = -7.8, AZ- at az = +7.6.
Frame of one switch: hole 1 (hinge side) at the origin, a toward the roller, h away from the body = the way of the
lever, w = 0 .. THICK across. depth = how far the roller is pressed past the click (negative = not yet).
"""

import math
from functools import lru_cache

import build123d as bd

import model as m
import params as p
from model import box, cylx, cyly, cylz, ext_x, ext_z, hexx, hexz, hull, lab, polygon

# ------------ 1. bought switch Omron D2SW-3L2H, read off its data sheet.
# MEASURE A REAL ONE BEFORE YOU PRINT and change the numbers here: all parts below follow
PITCH = 9.5  # from hole 1 to hole 2
BODY = (-5.15, 14.65, -2.9, 7.7)  # a0, a1, h0, h1 of the body
THICK = 6.4
HOLE = 2.35
HINGE = (-3.3, 5.95)  # a, h. Not given in the data sheet: measured on its picture
ROLLER_A, ROLLER_R, ROLLER_W = 14.5, 2.4, (1.6, 4.8)  # place along a, radius, its two sides
SHEET = (8.2, 8.5)  # h of the lever sheet when it lies flat, at depth FLAT: also measured on the picture
FLAT = 0.3
CLICK, SPREAD = 14.5, 0.8  # height of the roller top above the holes at the click, and its +- from switch to switch
AFTER = 1.0  # travel after the click that the maker allows
RESET = (0.25, 0.5, 0.8)  # way back until the contact changes again: small (assumed), middle, largest
FREE = CLICK - 19.3  # depth of a lever that nothing touches, largest
TERMINAL = (-3.0, 5.5, 12.5)  # a of the terminals COM, NO, NC
TERMINAL_W, TERMINAL_T, TERMINAL_H = 3.2, 0.5, -7.3

# ------------ 2. where the motor must stop, in turns of the hand wheel before the metal
TURNS = dict(alt_low=1.0, alt_high=1.0, az_plus=0.75, az_minus=1.0)
METAL = dict(alt_low=p.LAT_STOP[0], alt_high=p.LAT_STOP[1], az_plus=-p.AZ_STOP, az_minus=p.AZ_STOP)
TURN = dict(  # deg for one turn of the wheel at each end
    alt_low=p.alt_arcmin_per_turn(p.LAT_STOP[0]) / 60,
    alt_high=p.alt_arcmin_per_turn(p.LAT_STOP[1]) / 60,
    az_plus=p.az_arcmin_per_turn(-8) / 60,
    az_minus=p.az_arcmin_per_turn(8) / 60,
)
TRIP = {k: v + (1 if k in ("alt_low", "az_plus") else -1) * TURNS[k] * TURN[k] for k, v in METAL.items()}

# ------------ 3. sizes for printing: holes come out small
SLOT_M2, HEAD_M2, NUT_M2 = 2.4, 4.6, 4.3  # slot for M2, for its head, across the flats of a nut M2
HOLE_M3, NUT_M3 = 3.4, 5.7
PIN_M2 = 1.7  # the stop screw M2 cuts its own thread
TIE = (1.8, 3.4)  # slot for a cable tie 2.5 wide

# ------------ 4. altitude: cam P18 and seat on P05
A_SWITCH = -128.0  # direction from the pivot to the roller, deg from +y: below, on the south side
R_LAND, R_TRACK, RAMP = 45.0, 42.8, 50.0  # radius of the two lands and of the track between them, slope of the ramps
PRESS = 0.7  # depth on a land: the roller is never pressed further, up to the metal
LAND = 8.0  # deg, length of a land
X_FACE = p.X_COVER[0]  # -67.6, outer face of P05 = face of the switch
X_CAM = (X_FACE - 5.4, X_FACE - 1.0)  # thickness of the cam
X_RING = -(p.X_HEAD + p.PIV_CAP[1]) - 0.3  # east end of the ring, 0.3 from the washer
X_BOLT = X_RING - p.PIV_SCREW[2] + 0.2  # the ring stops here on the head of the pivot screw
R_BOLT = p.PIV_SCREW[1] / 2 + 0.1
SLIT = 2.4  # the head may be 0.43 smaller than 18: then the slit closes by 1.7
EARS = -90.0  # direction of the clamp ears from the pointer: south. The head of the pinch screw is on top
PINCH = ((X_BOLT + X_RING) / 2 - 0.5, 15.8, 4.0)  # pinch screw M3: x, distance from the pivot, seats of head and nut
SLIDE_ALT = 1.0  # way of the switch along its lever stroke, each side
SEAT_T = 3.6

# ------------ 5. azimuth: block P15 with its two switches
Y_BLOCK = -70.8  # south face of the block = face of the minus switch
Z_WALL = p.T_B01 + 1.5  # under side of its wall: two 1.5 mm spacers laid on B01 give the height when you clamp it
ON_TOP = 0.35  # depth of the minus switch while its roller stands on B01
HANG = 1.35  # how far the roller hangs below the top of B01 when it has fallen: the stop screw holds it there
A_PIN = 11.0  # place of the stop screw along the lever: near the roller, so that a switch that clicks higher or lower
# than CLICK still falls far enough
Y_PLUS, Z_PLUS = -68.0, 6.9  # height and place of the roller of the plus switch
SLIDE_MINUS, SLIDE_PLUS = 1.0, 1.5  # way of these switches, each side of the drawn place
BAR_Z, BAR_NUT = (-3.3, 2.9), 3.8  # height of the nut bar P16 round the screws; depth of its nuts from the south face
BAR_END = 3.4  # its length past each screw
T_PLATE = 3.6  # plate over the plus switch: thin enough for the whole nut on a screw M2 x 12
CLAMP = ((-58.25, 33.0), (-47.2, 33.0))  # y, z of the two clamp screws M3
# finger tight, then half a turn: about 40 N each. 170 N each (0.1 N.m) gives 50 MPa in the corner of the inner lip,
# across the print layers: too much. Calculated, not tested
X_LIP = 29.0  # west side of the inner lip, 11 thick
Z_LIP = (28.3, 33.4, 34.4)  # its under side; its top west and east of x 32.2: the altitude wheel passes above it

BLACK, CAM = "#23262b", "#d9736a"


# ============ the lever: contact between the roller and the outline of an obstacle
ARM = math.hypot(ROLLER_A - HINGE[0], CLICK - ROLLER_R - HINGE[1])


def lever(depth):
    """angle of the line hinge - roller at this depth, rad"""
    return math.asin((CLICK - ROLLER_R - HINGE[1] - depth) / ARM)


def pressed(points, free=FREE):
    """depth of the roller against an obstacle, given as many points (a, h) of its outline. free = depth when nothing
    touches it"""
    low = lever(free)
    for a, h in points:
        a, h = a - HINGE[0], h - HINGE[1]
        d = math.hypot(a, h)
        if ARM - ROLLER_R < d < ARM + ROLLER_R:
            low = min(low, math.atan2(h, a) - math.acos((ARM**2 + d**2 - ROLLER_R**2) / (2 * ARM * d)))
    return CLICK - ROLLER_R - HINGE[1] - ARM * math.sin(low)


def fine(corners, step=0.05):
    """many points on the line through the corners"""
    out = [corners[-1]]
    for (a, b), (c, d) in zip(corners, corners[1:]):
        n = max(1, math.ceil(math.hypot(c - a, d - b) / step))
        out += [(a + (c - a) * i / n, b + (d - b) * i / n) for i in range(n)]
    return out


def root(f, lo, hi):
    """where f changes its sign between lo and hi"""
    s = f(lo) > 0
    for _ in range(32):
        q = (lo + hi) / 2
        lo, hi = (q, hi) if (f(q) > 0) == s else (lo, q)
    return (lo + hi) / 2


# ============ altitude: outline of the cam and place of the switch
def pol(r, a):
    return r * math.cos(math.radians(a)), r * math.sin(math.radians(a))


ALT = bd.Plane(  # hole 1 of the altitude switch; the lever moves toward the pivot
    origin=(
        X_FACE,
        *(o + r + t for o, r, t in zip(m.P, pol(R_LAND + CLICK - PRESS, A_SWITCH), pol(-ROLLER_A, A_SWITCH + 90))),
    ),
    x_dir=(0, *pol(1, A_SWITCH + 90)),
    z_dir=(0, *pol(-1, A_SWITCH)),
).location


def alt_yz(a, h):
    """(y, z) of a point of the altitude switch"""
    q = (ALT * bd.Pos(a, 0, h)).position
    return q.Y, q.Z


def track(high, low):
    """outline of the cam that the roller sees, angles from the pointer: land, ramp, track, ramp, land. high and low
    = the two corners between ramp and land"""
    w = math.degrees((R_LAND - R_TRACK) / math.tan(math.radians(RAMP)) / R_LAND)
    arc = lambda r, a, b, n: [pol(r, a + (b - a) * i / n) for i in range(n + 1)]
    return (
        arc(R_LAND, high - LAND, high, 8) + arc(R_TRACK, high + w, low - w, 36) + arc(R_LAND, low, low + LAND, 8)
    )


def alt_depth(lat, corners=None, away=0.0, turned=0.0):
    """depth of the altitude switch. away = error, switch further from the pivot; turned = error of the cam, deg"""
    c, s = pol(1, p.scale_angle(lat) + turned - A_SWITCH - 90)
    r0 = R_LAND + CLICK - PRESS
    # a along the lever, h toward the pivot
    return pressed(
        [(ROLLER_A + y * c - z * s, r0 + away + y * s + z * c) for y, z in fine(track(*(corners or CORNERS)))]
    )


def corners():
    """the two corners of the cam for the wanted trip points"""
    a = lambda lat: A_SWITCH - p.scale_angle(lat)
    low = root(lambda q: alt_depth(TRIP["alt_low"], (a(65), q)), a(TRIP["alt_low"]) - 6, a(TRIP["alt_low"]) + 6)
    high = root(lambda q: alt_depth(TRIP["alt_high"], (q, a(20))), a(TRIP["alt_high"]) - 6, a(TRIP["alt_high"]) + 6)
    return high, low


CORNERS = corners()

# ============ azimuth: the machined east edge of the tongue of B01 and the place of both switches
Z_TOP = p.T_B01


def edge(y, az):
    """x of the edge at this y, seen from the cheeks"""
    c, s = pol(1, -az)
    (x0, y0), (x1, y1) = ((x * c - y_ * s, x * s + y_ * c) for x, y_ in p.TONGUE_PTS[1:3])
    return x0 + (y - y0) / (y1 - y0) * (x1 - x0)


Y_MINUS = Y_BLOCK - THICK / 2
Z_MINUS = Z_TOP + CLICK - ON_TOP  # height of its holes
DROPPED = ON_TOP - HANG


def minus_depth(az, x=None, up=0.0):
    """depth of the minus switch. x = place of its roller; up = error, switch too high. The edge crosses the roller at a
    small angle, so both sides of the roller count"""
    x, c, pts = X_MINUS if x is None else x, p.CHAMFER, []
    for w in ROLLER_W:
        e = edge(Y_BLOCK - THICK + w, az)
        pts += fine([(min(e, x) - 8, Z_TOP), (e - c, Z_TOP), (e, Z_TOP - c), (e, Z_TOP - 6)])
    return pressed([(ROLLER_A + x - q, Z_MINUS + up - z) for q, z in pts], DROPPED)


def plus_depth(az, x=None):
    """depth of the plus switch. x = its roller front at the click"""
    x = X_PLUS if x is None else x
    pts = fine([(edge(y, az), y) for y in (Y_PLUS - 8, Y_PLUS + 8)])
    return pressed([(ROLLER_A + Y_PLUS - y, x + CLICK - q) for q, y in pts])


X0, X1 = edge(Y_MINUS, TRIP["az_minus"]), edge(Y_PLUS, TRIP["az_plus"])
X_MINUS = root(lambda x: minus_depth(TRIP["az_minus"], x) + RESET[1], X0 - 1, X0 + 3)
X_PLUS = root(lambda x: plus_depth(TRIP["az_plus"], x), X1 - 1, X1 + 1)
XH_MINUS = (X_MINUS + ROLLER_A, X_MINUS + ROLLER_A - PITCH)  # x of its holes
XH_PLUS = X_PLUS + CLICK
YH_PLUS = (Y_PLUS + ROLLER_A, Y_PLUS + ROLLER_A - PITCH)
MINUS = bd.Pos(X_MINUS + ROLLER_A, Y_BLOCK - THICK, Z_MINUS) * bd.Rot(0, 180, 0)
PLUS = bd.Plane(origin=(XH_PLUS, YH_PLUS[0], Z_PLUS - THICK / 2), x_dir=(0, -1, 0), z_dir=(-1, 0, 0)).location
Z_PLATE = Z_PLUS + THICK / 2  # under side of the plate that carries the plus switch


def stop_pin():
    """x, z of the stop screw M2: it touches the lever sheet when the roller hangs at HANG"""
    t = lever(DROPPED) - lever(FLAT)
    a, h = A_PIN - HINGE[0], SHEET[1] + 1.0 - HINGE[1]
    a, h = a * math.cos(t) - h * math.sin(t) + HINGE[0], a * math.sin(t) + h * math.cos(t) + HINGE[1]
    return X_MINUS + ROLLER_A - a, Z_MINUS - h


def fallen(q):
    """depth of the fallen minus roller, for a switch that clicks q higher than CLICK and was set to its own click: the
    stop screw does not move with the switch"""
    x, z = stop_pin()
    a, h = X_MINUS + ROLLER_A - x - HINGE[0], Z_MINUS + q - z - HINGE[1]
    t = root(lambda t: h * math.cos(t) - a * math.sin(t) - (SHEET[1] - HINGE[1] + 1.0), -0.5, 0.5)
    return CLICK + q - ROLLER_R - HINGE[1] - ARM * math.sin(t + lever(FLAT))


# ============ bought parts
def switch(place, depth, name, cut=(), bend=False):
    """body, terminals, lever and roller at this depth. cut = terminals that are cut off; bend = the others are bent
    flat, away from the face that is screwed on"""
    a0, a1, h0, h1 = BODY
    body = box(a0, a1, 0, THICK, h0, h1)
    for a in (0, PITCH):
        body -= cyly(HOLE / 2, -1, THICK + 1, a, 0)
    w, b, t = THICK / 2, TERMINAL_W / 2, TERMINAL_T / 2
    pins = []
    for i, a in enumerate(TERMINAL):
        if i in cut:
            pins.append(box(a - b, a + b, w - t, w + t, h0 - 0.6, h0))
        elif bend:
            q = h0 - 1.0  # the bend; the rest of the length lies flat
            pins.append(
                box(a - b, a + b, w - t, w + t, q, h0) + box(a - b, a + b, w - (q - TERMINAL_H), w + t, q - 2 * t, q)
            )
        else:
            pins.append(box(a - b, a + b, w - t, w + t, TERMINAL_H, h0))
    # lever and roller, drawn at depth FLAT, then turned round the hinge
    r, (w0, w1), h = ROLLER_R, ROLLER_W, CLICK - FLAT - ROLLER_R
    a = HINGE[0] + ARM * math.cos(lever(FLAT))
    arm = box(HINGE[0] - 0.8, a + 0.4, w - 1.8, w + 1.8, *SHEET) + cyly(1.0, w0 - 0.7, w1 + 0.7, a, h)
    for q in (w0 - 0.6, w1 + 0.2):
        arm += box(a - 1.8, a + 1.8, q, q + 0.4, SHEET[0], h + 1.2)
    wheel = cyly(r, w0, w1, a, h) - cyly(1.0, 0, THICK, a, h)
    turn = bd.Pos(HINGE[0], 0, HINGE[1]) * bd.Rot(0, math.degrees(lever(FLAT) - lever(depth)), 0)
    turn = place * turn * bd.Pos(-HINGE[0], 0, -HINGE[1])
    return [
        lab(place * body, f"K09_switch_{name}", BLACK),
        lab([place * q for q in pins], f"K09_switch_{name}_terminals", m.STEEL),
        lab(turn * arm, f"K09_switch_{name}_lever", m.STEEL),
        lab(turn * wheel, f"K09_switch_{name}_roller", "#f4f4f0"),
    ]


def screw(M, d, length, name):
    """cap screw M2 or M3: under side of the head at z = 0, thread toward +z"""
    r, h = {2: (1.9, 2.0), 3: (2.75, 3.0)}[d]
    return lab(M * (cylz(d / 2, -0.01, length) + cylz(r, -h, 0)), f"K09_screw_M{d}x{length}_{name}", m.STEEL)


def nut(M, d, name):
    """nut with its near face at z = 0, two flats at +-x"""
    af, h = {2: (4.0, 1.6), 3: (5.5, 2.4)}[d]
    return lab(M * (hexz(af, 0, h) - cylz(d / 2, -1, h + 1)), f"K09_nut_M{d}_{name}", m.STEEL)


# ============ engraving: letters from round strokes, no font needed. 1 wide, 0.6 deep
STROKES = {
    "A": (((0, 0), (2, 6)), ((2, 6), (4, 0)), ((0.8, 2.2), (3.2, 2.2))),
    "L": (((0, 6), (0, 0)), ((0, 0), (3.6, 0))),
    "T": (((0, 6), (4, 6)), ((2, 6), (2, 0))),
    "Z": (((0, 6), (4, 6)), ((4, 6), (0, 0)), ((0, 0), (4, 0))),
    "+": (((0, 3), (4, 3)), ((2, 1), (2, 5))),
    "-": (((0, 3), (4, 3)),),
}


def engrave(plane, text, size=5.0, deep=0.6):
    """cutters for a text centred on the plane, which looks out of the part"""
    k, n = size / 6, len(text)
    out = []
    for i, letter in enumerate(text):
        for line in STROKES[letter]:
            f = hull([((x + 6.2 * i - (6.2 * n - 2.2) / 2) * k, (y - 3) * k, 0.5) for x, y in line])
            out.append(plane.location * ext_z(f, -deep, 1))
    return out


# ============ printed parts
def p05_with_seat(cover):
    """P05: the belt cover with a flat seat for the altitude switch, in line with its outer face, and two slots for a
    cable tie. The nuts M2 slide in T slots on the inner side"""
    x0, x1 = X_FACE, X_FACE + SEAT_T
    (a0, a1), h = (BODY[0] - 1.35, BODY[1] + 0.85), BODY[2] - 0.7
    seat = hull([(*alt_yz(*q), 1.5) for q in ((a0, 6.2), (a1, 6.2), (a1, h), (a0, h))])
    neck = hull([(*alt_yz(-5.5, 6.5), 3), (*alt_yz(-5.5, -2), 3), (-52, 36, 5), (-60, 28, 4), (-46, 42, 4)])
    # tongue past the terminals, for the cable tie
    tie = hull([(*alt_yz(*q), 2) for q in ((2.6, h), (11.4, h), (11.4, -12.6), (2.6, -12.6))])
    rib = ext_x(hull([(*alt_yz(-5.5, -3.5), 1.2), (-58, 24.5, 1.2)]), x0, x0 + 7.5)
    # the room of the belt stays as it is
    r = p.PUL["d_fl"] / 2 + 1.8
    belt = [(m.YA, m.ZA, p.r_land(p.Z_BZ) + p.BELT_BACK + 2.0), *((m.YM + q, m.ZM, r) for q in p.SL_AZ)]
    s = cover + (ext_x(seat, x0, x1) + ext_x(neck, x0, x1) + ext_x(tie, x0, x1) + rib - ext_x(hull(belt), x0 - 1, 0))
    for a in (0, PITCH):
        for w, t0, t1 in ((SLOT_M2, 1, -9), (NUT_M2, -1.9, -9)):
            long = SLIDE_ALT + (w / 2 if w == SLOT_M2 else 2.4)
            s -= ALT * box(a - w / 2, a + w / 2, t1, t0, -long, long)
    for a in (4.6, 9.4):
        s -= ALT * box(a - TIE[0] / 2, a + TIE[0] / 2, -9, 1, -11 - TIE[1] / 2, -11 + TIE[1] / 2)
    for q in engrave(bd.Plane(origin=(x0, -40.5, 47.5), x_dir=(0, -1, 0), z_dir=(-1, 0, 0)), "ALT"):
        s -= q
    return m.solid(max(s.solids(), key=lambda q: q.volume))


@lru_cache
def cam():
    """P18 with its pointer along +y, pivot axis = x axis"""
    x0, x1 = X_CAM
    high, low = CORNERS
    inner = [pol(37.0, low + LAND + (high - low - 2 * LAND) * i / 30) for i in range(31)]
    s = ext_x(polygon(track(high, low) + inner), x0, x1) + cylx(12.6, x0, X_RING)
    s += ext_x(polygon([(0, -5), (20, -3), (39, -2.2), (39, 2.2), (20, 3), (0, 5)]), x0, x1)
    s += bd.Rot((high + low) / 2 - 4, 0, 0) * box(x0, x1, 8, 40, -4, 4)
    # tip of the pointer, down to the scale
    r = p.SCALE_R[0]
    tip = [(r + 5, -2.4), (r + 9.2, -2.2), (r + 11.8, 0), (r + 9.2, 2.2), (r + 5, 2.4)]
    s += ext_x(polygon(tip), x1 - 0.1, -p.X_OUT - p.SCALE_T - 0.5)
    # ring on the head of the pivot screw, slit, two ears with the pinch screw
    s += bd.Rot(EARS, 0, 0) * box(x0, X_RING, 8, 20.5, -6.5, 6.5)
    s -= cylx(R_BOLT, X_BOLT, 0) + cylx(7.0, -90, 0)
    x, y, z = PINCH
    cut = box(-90, 0, 0, 30, -SLIT / 2, SLIT / 2) + cylz(HOLE_M3 / 2, -20, 20, x, y)
    cut += cylz(3.1, -8, -z, x, y) + hexz(NUT_M3, z, 8, x, y)
    s -= bd.Rot(EARS, 0, 0) * cut
    # notch for the paint line: it shows the rim of the screw head
    s -= bd.Rot(EARS + 180, 0, 0) * box(-90, X_BOLT + 0.1, 0, 9.6, -1.0, 1.0)
    return m.solid(max(s.solids(), key=lambda q: q.volume))


def p18(lat=(p.LAT_MIN + p.LAT_MAX) / 2):
    """switch cam with latitude pointer: a ring clamped on the head of the west pivot screw, one M3"""
    return lab(bd.Pos(0, *m.P) * bd.Rot(p.scale_angle(lat), 0, 0) * cam(), "P18_switch_cam_pointer", CAM)


@lru_cache
def block():
    """P15 without its label. Printed on its south face"""
    xi, xo, ys, yb = p.X_CHEEK, p.X_OUT, p.TONGUE_E[1], Y_BLOCK
    zt, zh = Z_PLATE, Z_MINUS
    x1, yn = xo + 9.2, YH_PLUS[0] - BODY[0] + 6.4  # east face; north end, past the plus switch
    s = box(X_LIP, x1, yb, ys - 0.2, Z_WALL, 35.0)  # wall south of the cheek
    z0, z1, z2 = Z_LIP
    s += box(X_LIP, 32.3, yb, -45, z0, z1) + box(32.2, xi - 0.15, yb, -45, z0, z2)  # inner lip
    s += box(xo + 2.2, x1, yb, yn, zt, 38.0)  # outer lip and the web under it: stiff against the clamp screws
    s += box(xo + 2.4, XH_PLUS + 4.6, yb, yn, zt, zt + T_PLATE)  # plate over the plus switch
    s += box(xo + 2.4, xo + 6.4, yb, yn, zt, zt + 8.0)
    s -= box(30, 57, ys - 0.2, ys + 0.5, 0, z0)
    # room of the altitude wheel
    s -= box(28, 48, yb - 1, yb + 7, 32.6, 60) + box(28, 48, yb - 1, ys + 0.5, z2, 60)
    s -= box(28, 32.2, yb - 1, ys + 0.5, z1, 60)
    s -= ext_x(polygon([(yb + 6.9, 32.6), (-59, 37.5), (-59, 60), (yb + 6.9, 60)]), 28, 48)
    # plus switch: two slots, east-west
    for y in YH_PLUS:
        for w, z in ((SLOT_M2, 0), (HEAD_M2, zt + T_PLATE)):
            s -= ext_z(hull([(XH_PLUS + q * SLIDE_PLUS, y, w / 2) for q in (-1, 1)]), z, 60)
    # minus switch: two windows for its screws, and the pocket of the nut bar P16, open at the top
    q = SLIDE_MINUS + 1.0
    for x in XH_MINUS:
        s -= box(x - q, x + q, yb - 1, yb + 2.7, zh - q, zh + q)
    b, (z0, _) = BAR_END + SLIDE_MINUS + 0.2, BAR_Z
    s -= box(XH_MINUS[1] - b, XH_MINUS[0] + b, yb + 2.6, yb + 6.1, zh + z0 - SLIDE_MINUS - 0.2, 60)
    x, z = stop_pin()
    s -= cyly(PIN_M2 / 2, yb - 1, yb + 7, x, z)
    # clamp screws M3 with nuts, put in from the inner side
    for y, z in CLAMP:
        s -= cylx(HOLE_M3 / 2, 50, 90, y, z) + hexx(NUT_M3, xo + 2.0, xo + 4.8, y, z)
    # cable tie for both leads: two slots in the north end of the plate
    for x in (XH_PLUS - 3.6, XH_PLUS + 1.2):
        s -= box(x - TIE[0] / 2, x + TIE[0] / 2, yn - 1.4 - TIE[1], yn - 1.4, 0, 60)
    for q in engrave(bd.Plane(origin=(x1, -57.5, 22.0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)), "AZ+"):
        s -= q
    for q in engrave(bd.Plane(origin=(60.4, yb, 26.5), x_dir=(0, 0, 1), z_dir=(0, -1, 0)), "AZ-"):
        s -= q
    return m.solid(max(s.solids(), key=lambda q: q.volume))


def p15():
    """azimuth switch block, clamped on the south edge of the east cheek"""
    return lab(block(), "P15_azimuth_switch_block", m.PRINT)


@lru_cache
def p16():
    """bar with the two nuts M2 of the minus switch: it slides in the pocket of P15"""
    y, z = Y_BLOCK, Z_MINUS
    s = box(XH_MINUS[1] - BAR_END, XH_MINUS[0] + BAR_END, y + 2.7, y + 5.5, z + BAR_Z[0], z + BAR_Z[1])
    for x in XH_MINUS:
        f = bd.Pos(x, y + BAR_NUT, z) * bd.Rot(-90, 0, 0) * bd.Rot(0, 0, 90)
        s -= cyly(SLOT_M2 / 2, y, y + 9, x, z) + f * hexz(NUT_M2, 0, 3)
    return lab(m.solid(s), "P16_nut_bar", m.PRINT)


@lru_cache
def p17():
    """pad between the clamp screws and the cheek, loose"""
    x = p.X_OUT
    return lab(box(x + 0.02, x + 2.0, -60.2, -42.5, 28.5, 38.0), "P17_pressure_pad", m.PRINT)


# ============ everything in place
@lru_cache
def still():
    """what does not move against the cheeks, without P05 (it is in model.kit_azimuth)"""
    o = [p15(), p16(), p17()]
    along_x, along_y = bd.Rot(0, 90, 0), bd.Rot(-90, 0, 0)
    for i, a in enumerate((0, PITCH)):  # altitude: heads outside, nuts in the slots of P05
        o.append(screw(ALT * bd.Pos(a, THICK, 0) * bd.Rot(90, 0, 0), 2, 10, f"alt{i}"))
        o.append(nut(ALT * bd.Pos(a, -1.9, 0) * bd.Rot(90, 0, 0), 2, f"alt{i}"))
    for i, x in enumerate(XH_MINUS):
        o.append(screw(bd.Pos(x, Y_BLOCK - THICK, Z_MINUS) * along_y, 2, 12, f"minus{i}"))
        o.append(nut(bd.Pos(x, Y_BLOCK + BAR_NUT, Z_MINUS) * along_y * bd.Rot(0, 0, 90), 2, f"minus{i}"))
    x, z = stop_pin()
    o.append(screw(bd.Pos(x, Y_BLOCK - 5.8, z) * along_y, 2, 12, "stop"))
    for i, y in enumerate(YH_PLUS):
        o.append(screw(bd.Pos(XH_PLUS, y, Z_PLATE + T_PLATE) * bd.Rot(180, 0, 0), 2, 12, f"plus{i}"))
        o.append(nut(bd.Pos(XH_PLUS, y, Z_PLUS - THICK / 2) * bd.Rot(180, 0, 0), 2, f"plus{i}"))
    for i, (y, z) in enumerate(CLAMP):
        o.append(screw(bd.Pos(p.X_OUT + 14, y, z) * bd.Rot(0, -90, 0), 3, 12, f"clamp{i}"))
        o.append(nut(bd.Pos(p.X_OUT + 2.4, y, z) * along_x, 3, f"clamp{i}"))
    return o


def parts(lat, az=0.0):
    """all end switch parts at this latitude and azimuth, seen from the cheeks: used by model.base"""
    M = bd.Pos(0, *m.P) * bd.Rot(p.scale_angle(lat) + EARS, 0, 0)
    x, y, z = PINCH
    return (
        list(still())
        + [p18(lat), screw(M * bd.Pos(x, y, -z), 3, 12, "cam"), nut(M * bd.Pos(x, y, z), 3, "cam")]
        + switch(ALT, alt_depth(lat), "alt")
        + switch(MINUS, minus_depth(az), "minus", cut=(2,), bend=True)
        + switch(PLUS, plus_depth(az), "plus", bend=True)
    )


def in_place(lat, az=0.0):
    """the same parts in the fixed frame of the tripod"""
    return m.moved(bd.Rot(0, 0, az), parts(lat, az))


# ============ checks
ENDS = dict(
    alt_low=(alt_depth, 24.0),
    alt_high=(alt_depth, 60.0),
    az_plus=(plus_depth, -5.5),
    az_minus=(lambda az, **k: minus_depth(az, **k) + RESET[1], 5.5),
)


def trip(end, shift=0.0, **error):
    """angle at which the contact opens. shift = the switch clicks that much later, mm"""
    f, start = ENDS[end]
    return root(lambda q: f(q, **error) - shift, start, METAL[end])


def lost(end):
    """errors that stay after the setting on the base, all in the bad direction, deg: setting 1/16 turn, switch repeats
    within 0.1 mm, parts creep 0.1 mm, play of the bearings, way until the motor stands"""
    t = trip(end)
    worst = lambda **k: max(abs(trip(end, **{q: s * v for q, v in k.items()}) - t) for s in (1, -1))
    creep = dict(
        alt_low=lambda: worst(away=0.1),
        alt_high=lambda: worst(away=0.1),
        az_plus=lambda: worst(shift=0.1),
        az_minus=lambda: worst(up=0.1) + 0.1 / math.radians(-Y_MINUS),
    )[end]()
    play, stop = (0.04, 0.01) if end.startswith("alt") else (0.02, 0.02)
    return TURN[end] / 16, worst(shift=0.1), creep, play, stop


def check():
    n = bad = 0

    def ok(text, good, value):
        nonlocal n, bad
        n, bad = n + 1, bad + (not good)
        print(("ok   " if good else "FAIL ") + text + ": " + value)

    sign = lambda end: -1 if end.startswith("az") else 1  # printed as on the marks: AZ+ is clockwise
    names = ("altitude, low end", "altitude, high end", "azimuth, plus end", "azimuth, minus end")
    for end, name in zip(ENDS, names):
        t, metal, e = trip(end), METAL[end], lost(end)
        margin = abs(metal - t)
        ok(
            f"{name}: opens {TURNS[end]} turn before the metal",
            abs(margin - TURNS[end] * TURN[end]) < 0.02,
            f"{sign(end) * t:.2f} deg, metal {sign(end) * metal:.2f}, margin {margin:.2f}",
        )
        ok(
            f"{name}: errors after the setting stay below the margin, 0.2 deg left",
            margin - sum(e) >= 0.2,
            " + ".join(f"{q:.2f}" for q in e) + f" = {sum(e):.2f}, left {margin - sum(e):.2f} deg",
        )
        if end != "az_minus":
            d = ENDS[end][0](metal)
            ok(f"{name}: roller at the metal, at most {AFTER} mm past the click", 0.2 <= d <= AFTER, f"{d:.2f} mm")
    d = -max(alt_depth(q) for q in range(24, 61, 4))
    ok("altitude: between the ends the contact closes again, worst switch", d > RESET[2], f"{d:.2f} mm for {RESET[2]}")
    d = -max(plus_depth(q) for q in range(-6, 9))
    ok("azimuth plus: up to +6 deg the contact is closed, worst switch", d > RESET[2], f"{d:.2f} mm for {RESET[2]}")
    d = min(minus_depth(q) for q in range(-8, 8))
    ok("azimuth minus: up to -7 deg the roller stands on B01 and keeps the contact closed", d > 0, f"{d:.2f} mm")
    d = -DROPPED
    ok("azimuth minus: the fallen roller opens the contact, worst switch", d > RESET[2], f"{d:.2f} mm for {RESET[2]}")
    d = -max(fallen(q) for q in (-SPREAD, SPREAD))
    ok(f"azimuth minus: the same for a switch that clicks {SPREAD} lower or higher", d > RESET[2], f"{d:.2f} mm")
    q = [root(lambda a: minus_depth(a) + r, 5.5, p.AZ_STOP) for r in RESET]
    print(f"     azimuth minus opens at {-q[0]:.2f} / {-q[1]:.2f} / {-q[2]:.2f} deg for a way back of {RESET} mm")
    # way back by hand after a trip, until the contact has changed again, worst switch
    q = {k: root(lambda a: ENDS[k][0](a) + RESET[2], ENDS[k][1], METAL[k]) for k in ("alt_low", "alt_high", "az_plus")}
    q["az_minus"] = root(minus_depth, 5.5, METAL["az_minus"])
    q = [f"{sign(k) * v:.2f} deg ({abs(v - METAL[k]) / TURN[k]:.1f} turns from the metal)" for k, v in q.items()]
    print("     after a trip the contact is closed again at " + ", ".join(q))
    print(f"     cam turned by 0.3 deg: {trip('alt_low', turned=0.3):.2f} / {trip('alt_high', turned=0.3):.2f} deg")
    print(f"{n - bad} of {n} checks passed")
    return bad == 0


if __name__ == "__main__":
    raise SystemExit(0 if check() else 1)
