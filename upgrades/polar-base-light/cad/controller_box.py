#!/usr/bin/env python3
"""HEMY Polar Base Light, motor kit: small printed box (PL-P13) and lid (PL-P14) for the FYSETC E4 controller board.

DRAWN AND CALCULATED ONLY, NEVER PRINTED OR TESTED. MEASURE YOUR BOARD BEFORE YOU PRINT.

Measure: 1. height of the two blade fuses above the board, near the 12 V terminals: 21 mm at most (H_FUSE). Nobody has
            measured them: the photo of the maker gives 14 to 20 mm, and its drawings leave them out.
         2. board 90 x 67 mm, holes 83.5 x 60.5 mm.   3. main switch: 18 mm deep with its terminals, 13.2 mm wide.
         4. the other parts with their plugs and bent wires: 15 mm at most, 12 mm under the fan.

    python controller_box.py      # sizes, volume, mass and checks. Writes no file. Nothing runs when it is imported

Print:   FDM, PETG or ASA without carbon or metal in it (the antenna is inside), no support. 0.2 mm layers, 6 walls of 0.4.
         Box: floor on the bed. Lid: outer face on the bed. p13() and p14() lie like that.

Frame:   x along the 90 mm edge of the board, y along the 67 mm edge, z up.
         (0, 0) = corner of the board next to MOT X. z = 0 = bed = back of the box.
         x- wall : three cable slots (azimuth, altitude, 12 V) and the main switch. x+ wall : USB-B.
         On the tripod leg: x- wall up, USB down, lid to the outside, two straps of 25 mm through the ears.

Compared with the box of the larger Polar Base: no relay, no START button, no socket for end switches, no round
connectors, no cable gland, no brass inserts.

Cables:  each cable lies in a slot of the wall that is open at the top, so it goes in with its plug on. Behind the slot it
         rests on a pillar. A cable tie goes through the pillar and round the cable: this tie takes the pull, not the plug.
         Order: the three ties into the pillars, the switch, then the board. With the board in its place, the fuses are in
         the way of the switch. The lip of the lid closes the slots.
         Ties 3.6 mm wide. Heads at the side, never on top: the lid would not close. All three heads on the y+ side of their
         cable, the side of the 12 V slot: to the right when you look at the open box with the slots at the top.
         The two motors and their plugs are the same: outside, one dot marks the azimuth slot, two dots the altitude slot.

Fan:     the lid has a grille and four holes for a fan 40 x 40 x 10, inside, above the drivers. Four screws M3 x 16 with
         nuts, not longer: the one above the heat sink of driver X ends 4.5 mm over it.
         The fan may be left out. Then leave the grille open, do not cover it: it is the way out for the warm air. Its slots
         are 3.4 mm wide, too narrow for a finger. Whether the drivers stay cool enough without a fan must be measured,
         nobody has tried it.

Screws:  FIX = "screw": self-tapping screws for plastic, 3 mm, straight into the posts: 4 of 8 mm for the board (head 5.6 mm
         wide at most), 4 of 10 mm for the lid. FIX = "insert": holes for brass inserts M3 x 5.7 and screws M3 of the same lengths.

Sources of the sizes, marked on each line:
  [D] read as a figure on the maker's drawing (board marked V1.0)
      https://fysetc.github.io/E4  (picture "dimensions")
  [S] scaled by eye on the same drawing, +-0.5 mm
  [H] assumption: measure the real part
"""

import math

import build123d as bd

PETG = 1.27e-3  # g/mm3

# ---------------------------------------------------------------- board
BL, BW = 90.0, 67.0  # [D] board
HX, HY = 83.5, 60.5  # [D] hole pitch, 4 x dia 3.2
PCB_T = 1.6  # [H] thickness
HOLES = [(sx, sy) for sx in ((BL - HX) / 2, (BL + HX) / 2) for sy in ((BW - HY) / 2, (BW + HY) / 2)]
ANT_X, ANT_Y = 96.1, (23.42, 41.40)  # [S] end of the ESP32 module (antenna), [D] its sides
USB_X, USB_Y, USB_H = 92.1, 7.88 + 11.82 / 2, 11.0  # [S] face, [D] middle, [H] height of the USB-B socket
MOT_X, MOT_Y = (6.4, 19.9), (1.75, 7.5)  # [S] sockets MOT X and MOT Y, 12.6 long
H_PLUG, H_WIRES = 10.0, 15.0  # [H] plug on a motor socket (JST-XH), and with its bent wires, above the board
H_FAN_PLUG = 16.5  # [H] crimp housing of 14 mm on the pins beside MOT X
DRV_X, DRV_Y = (12.6, 26.2, 39.7, 53.3), 17.9  # [S] middle of the drivers X, Y, Z, E. X and Y are used
H_SINK = 5.9  # [H] driver with its heat sink of 5 mm
FUSE_X, FUSE_Y = ((0.8, 5.7), (6.4, 11.3)), (39.1, 53.9)  # [S] holders of the two blade fuses, 7.5 A and 15 A
H_FUSE = 21.0  # [H] top of the fuses, on the safe side: the photo of the maker gives 14 to 20

# ---------------------------------------------------------------- box
W = 2.4  # walls and floor: 6 lines of 0.4
LID = 2.4
STAND = 6.0  # air under the board
BAY = 22.0  # room on the x- side: cable pillars, main switch. The switch ends 4 mm before the board: the fuses stand there
XI0, XI1 = -BAY, ANT_X + 1.2  # inside
YI0, YI1 = -3.0, BW + 14.0  # inside; 14 mm for the wires of the power terminal
R_OUT = 5.0
Z_PCB = W + STAND  # underside of the board
Z_TOP = Z_PCB + PCB_T  # its component side
FAN, FAN_T, FAN_P = 40.0, 10.0, 32.0  # [H] standard fan 40 x 40 x 10, holes on 32 mm
ZI1 = Z_TOP + H_FUSE + 3.0  # top of the walls. Free above the board: 24, under the fan 14

FIX = "screw"  # or "insert"
HOLE_D = {"screw": 2.6, "insert": 4.0}  # [H] self-tapping screw 3 mm; brass insert M3 x 5.7, OD 4.6
# with inserts less than 1 mm of plastic is left beside them in the posts of the lid: the screws are the better choice
L_BOARD, L_LID = 6.8, 10.0  # depth of the holes
SPACER, POST = 7.0, 6.5
POSTS = [(x, y) for x in (XI0 + POST / 2, XI1 - POST / 2) for y in (YI0 + POST / 2, YI1 - POST / 2)]

# lid
LIP_G, LIP_T, LIP_H = 0.3, 1.6, 2.5  # gap to the wall, thickness, height

# x- wall: cable slots with pillars, main switch
CABLE = 6.5  # [H] thickest cable: round, 2 x 0.75 mm2
SLOT_W = 6.6
Z_SEAT = ZI1 - LIP_H - CABLE - 0.2  # bottom of the slots, top of the pillars
Y_AZ, Y_ALT, Y_SW, Y_12V = 13.0, 29.0, 48.0, 64.0
PIL_W, PIL_L = 8.0, 9.4  # pillar: across and along the cable
TIE_W, TIE_H, TIE_TOP = 5.0, 3.0, 2.4  # hole for a cable tie, 3.6 wide (4.8 passes); plastic above it
TIE_HEAD = (6.5, 5.0, 6.5)  # [H] head of a tie of 3.6: along the cable, away from it, up
DOT_D, DOT_T = 3.0, 0.8
SW_D, Z_SW = 6.3, 17.0  # [H] miniature toggle switch, M6 neck
SW_BODY = (18.0, 13.2, 8.0)  # [H] behind the wall with its terminals, along y, along z

# x+ wall: opening for the moulded end of the USB plug
USB_W, USB_Z, USB_C = 18.0, (7.5, 27.2), 5.5  # width, bottom and top, 45 degree corners
USB_PLUG = (16.0, 14.0)  # [H] largest moulded end, y and z

# fan above the drivers X and Y, but clear of the fuses (x to 11.3) and of the motor plugs (y to 7.5)
FAN_X, FAN_Y = 32.6, 28.6
FAN_HOLES = [(FAN_X + sx * FAN_P / 2, FAN_Y + sy * FAN_P / 2) for sx in (-1, 1) for sy in (-1, 1)]
FAN_SCREW = 16.0  # M3 x 16

# strap ears, both long sides
EAR_X = (6.5, 78.0)
EAR_L, EAR_W, EAR_T = 33.0, 10.5, 4.0
STRAP_L, STRAP_W = 26.0, 4.0  # hook-and-loop strap 25 mm wide


# ---------------------------------------------------------------- helpers
def at(shape, x, y, z):
    return bd.Pos(x, y, z) * shape


def block(x0, x1, y0, y1, z0, z1):
    return at(bd.Box(x1 - x0, y1 - y0, z1 - z0), (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)


def cyl(d, x, y, z0, z1):
    return at(bd.Cylinder(d / 2, z1 - z0), x, y, (z0 + z1) / 2)


def cyl_x(d, y, z, x0, x1):
    return at(bd.Rot(0, 90, 0) * bd.Cylinder(d / 2, x1 - x0), (x0 + x1) / 2, y, z)


def rounded(x0, x1, y0, y1, z0, z1, r):
    sk = at(bd.RectangleRounded(x1 - x0, y1 - y0, r), (x0 + x1) / 2, (y0 + y1) / 2, 0)
    return at(bd.extrude(sk, z1 - z0), 0, 0, z0)


def along_x(sketch, x0, x1, y=0.0, z=0.0):
    """sketch in (y, z), extruded from x0 to x1"""
    return bd.extrude(bd.Plane(origin=(x0, y, z), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sketch, x1 - x0)


def hole_x(d, y, z, x0, x1):
    """Round hole along x with a 45 degree roof, cut flat: prints without support."""
    r = d / 2
    k = r * 2**0.5 / 2
    top = r * 1.12
    half = r * 2**0.5 - top
    roof = bd.Polygon((-k, k), (k, k), (half, top), (-half, top), align=None)
    return along_x(bd.Circle(r) + roof, x0, x1, y, z)


def spaced(text, size, gap):
    """Letters with the same free gap between them, centred: no thin fin of plastic between two letters"""
    letters, x = [], 0.0
    for c in text:
        t = bd.Text(c, font_size=size, font_style=bd.FontStyle.BOLD, align=(bd.Align.MIN, bd.Align.CENTER))
        b = t.bounding_box()
        letters += [bd.Pos(x - b.min.X, 0, 0) * f for f in t.faces()]
        x += b.size.X + gap
    return bd.Sketch() + [bd.Pos(-(x - gap) / 2, 0, 0) * f for f in letters]


def one(shape, label, colour):
    """the single solid of a printed part, with its name"""
    s = shape.solids()
    if len(s) != 1:
        raise ValueError(f"{label}: {len(s)} solids")
    s = s[0]
    s.label, s.color = label, bd.Color(colour)
    return s


# ---------------------------------------------------------------- printed parts
def p13(fix=None):
    """PL-P13, as printed: floor on the bed"""
    d_hole = HOLE_D[fix or FIX]
    b = rounded(XI0 - W, XI1 + W, YI0 - W, YI1 + W, 0, ZI1, R_OUT)
    b -= rounded(XI0, XI1, YI0, YI1, W, ZI1 + 1, R_OUT - W)
    b = b.chamfer(0.6, None, [e for e in b.edges().group_by(bd.Axis.Z)[0]])
    inside = rounded(XI0 - 1, XI1 + 1, YI0 - 1, YI1 + 1, 0.8, ZI1, R_OUT - W + 1)
    # posts of the lid, spacers of the board
    for x, y in POSTS:
        b += block(x - POST / 2, x + POST / 2, y - POST / 2, y + POST / 2, W / 2, ZI1) & inside
    for x, y in HOLES:
        b += cyl(SPACER, x, y, W / 2, Z_PCB)
    b += block(87.5, XI1 - 1, YI0 + 1, 3.0, W / 2, Z_PCB)  # closes a 0.5 mm slit beside the USB
    for x, y in POSTS:
        b -= cyl(d_hole, x, y, ZI1 - L_LID, ZI1 + 1)
    for x, y in HOLES:
        b -= cyl(d_hole, x, y, Z_PCB - L_BOARD, Z_PCB + 1)
    # cables: pillar, slot in the wall, hole for the tie
    xt = XI0 + PIL_L / 2
    zt = Z_SEAT - TIE_TOP
    for y in (Y_AZ, Y_ALT, Y_12V):
        b += block(XI0 - 1, XI0 + PIL_L, y - PIL_W / 2, y + PIL_W / 2, W / 2, Z_SEAT)
        b -= block(XI0 - W - 1, XI0 + 1, y - SLOT_W / 2, y + SLOT_W / 2, Z_SEAT, ZI1 + 1)
        b -= block(xt - TIE_W / 2, xt + TIE_W / 2, y - PIL_W, y + PIL_W, zt - TIE_H, zt)
        # no sharp edge under the cable
        b -= at(bd.Rot(0, 45, 0) * bd.Box(1.2, SLOT_W, 1.2), XI0 - W, y, Z_SEAT)
    for y in (Y_AZ, Y_ALT - 2.5, Y_ALT + 2.5):
        b -= cyl_x(DOT_D, y, Z_SEAT - 5.5, XI0 - W - 1, XI0 - W + DOT_T)
    b -= hole_x(SW_D, Y_SW, Z_SW, XI0 - W - 1, XI0 + 1)
    # strap ears
    for ex in EAR_X:
        for side, yw in ((-1, YI0 - W), (1, YI1 + W)):
            y0, y1 = sorted((yw - side * W / 2, yw + side * EAR_W))
            ear = rounded(ex - EAR_L / 2, ex + EAR_L / 2, y0, y1, 0, EAR_T, 1.0)
            ym = yw + side * EAR_W / 2
            ear -= rounded(ex - STRAP_L / 2, ex + STRAP_L / 2, ym - STRAP_W / 2, ym + STRAP_W / 2, -1, EAR_T + 1, 1.5)
            b += ear
    # USB opening, room for the moulded plug, roof at 45 degrees
    h, (z0, z1), c = USB_W / 2, USB_Z, USB_C
    sk = bd.Polygon((-h, z0), (h, z0), (h, z1 - c), (h - c, z1), (-h + c, z1), (-h, z1 - c), align=None)
    b -= along_x(sk, XI1 - 1, XI1 + W + 1, USB_Y)
    # air: floor under the drivers, y- wall, y+ wall
    for i in range(9):
        x = 9.5 + 6 * i
        b -= rounded(x - 1.25, x + 1.25, 8, 34, -1, W + 0.5, 1.2)
        b -= block(x - 1.25, x + 1.25, YI0 - W - 1, YI0 + 0.5, 6, 24)
    for i in range(6):
        x = 28 + 6 * i
        b -= block(x - 1.25, x + 1.25, YI1 - 0.5, YI1 + W + 1, 6, 24)
    return one(b, "PL-P13 Controller box", "#c9d3dc")


def lid_in_place():
    """PL-P14 in its place on the box: z = ZI1 to ZI1 + LID, lip downward"""
    z0, z1, g = ZI1, ZI1 + LID, LIP_G
    b = rounded(XI0 - W, XI1 + W, YI0 - W, YI1 + W, z0, z1, R_OUT)
    b = b.chamfer(0.6, None, [e for e in b.edges().group_by(bd.Axis.Z)[-1]])
    t = g + LIP_T
    lip = rounded(XI0 + g, XI1 - g, YI0 + g, YI1 - g, z0 - LIP_H, z0, R_OUT - W - g)
    lip -= rounded(XI0 + t, XI1 - t, YI0 + t, YI1 - t, z0 - LIP_H - 1, z0 + 1, 0.6)
    q = POST / 2 + 0.4
    for x, y in POSTS:  # clear of the posts, and of the corners of the box
        lip -= block(*sorted((x + math.copysign(q, 40 - x), x + math.copysign(9, x - 40))),
                     *sorted((y + math.copysign(q, 40 - y), y + math.copysign(9, y - 40))), z0 - LIP_H - 1, z0)
    b += lip
    for x, y in POSTS:
        b -= cyl(3.4, x, y, z0 - 1, z1 + 1)
    # fan: four holes and a grille, slots of 3.4 with bars of 2 mm
    for x, y in FAN_HOLES:
        b -= cyl(3.4, x, y, z0 - 1, z1 + 1)
    disc = cyl(37, FAN_X, FAN_Y, z0 - 1, z1 + 1)
    for i in range(-3, 4):
        x = FAN_X + i * 5.4
        for y0, y1 in ((FAN_Y - 20, FAN_Y - 1), (FAN_Y + 1, FAN_Y + 20)):
            b -= block(x - 1.7, x + 1.7, y0, y1, z0 - 1, z1 + 1) & disc
    # the only mark. It reads with the cable slots at the top, as on the tripod leg
    b -= bd.Pos(76, (YI0 + YI1) / 2, z1 - 0.6) * bd.Rot(0, 0, 90) * bd.extrude(spaced("HEMY", 14, 2.4), 1.6)
    return one(b, "PL-P14 Controller lid", "#dfe6ec")


def p14():
    """PL-P14, as printed: outer face on the bed"""
    return one(bd.Pos(0, 0, ZI1 + LID) * bd.Rot(180, 0, 0) * lid_in_place(), "PL-P14 Controller lid", "#dfe6ec")


# ---------------------------------------------------------------- bought parts, simplified, for pictures and checks
def board_parts():
    """E4 board with its plugs. Heights above the board: all [H]"""
    zt = Z_TOP
    pcb = block(0, BL, 0, BW, Z_PCB, zt)
    for x, y in HOLES:
        pcb -= cyl(3.2, x, y, 0, 30)
    out = [(pcb, "#4f9a6b", "E4 board")]
    for n, x0 in (("MOT X", MOT_X[0]), ("MOT Y", MOT_X[1])):
        out.append((block(x0, x0 + 12.6, *MOT_Y, zt, zt + 7), "#f2efe4", "socket " + n))
        out.append((block(x0 + 0.3, x0 + 12.3, MOT_Y[0] + 0.4, MOT_Y[1] - 0.4, zt + 7, zt + H_PLUG), "#e9a23b", "plug " + n))
    for n, x0 in (("MOT Z", 33.5), ("MOT E", 47.1)):
        out.append((block(x0, x0 + 12.6, *MOT_Y, zt, zt + 7), "#f2efe4", "socket " + n))
    out += [
        (block(7.0, 37.2, 55.0, 65.0, zt, zt + 14), "#5fae8f", "power terminals"),
        (block(38.5, 71.5, 60.0, 66.5, zt, zt + 7), "#f2efe4", "end stop and fan sockets"),
        (block(76.6, USB_X, USB_Y - 5.91, USB_Y + 5.91, zt, zt + USB_H), "#b9bec4", "USB-B socket"),
        (block(70.7, ANT_X, *ANT_Y, zt, zt + 3.2), "#aab2ba", "ESP32 module"),
        (block(77.2, 91.1, 44.68, 59.12, zt, zt + 2), "#c4c9ce", "SD socket"),
        (block(2.1, 10.4, 30.3, 38.6, zt, zt + 1) + cyl(8, 6.25, 34.45, zt, zt + 10.5), "#8fa3b5", "main capacitor"),
        (block(1.0, 6.2, 8.0, 15.5, zt, zt + 2.5), "#d8c25a", "12 V pins for the fan"),
    ]
    for (x0, x1), col, n in zip(FUSE_X, ("#7a2d24", "#4f8fd0"), ("fuse 7.5 A", "fuse 15 A")):
        xm, ym = (x0 + x1) / 2, sum(FUSE_Y) / 2
        fuse = block(xm - 1.9, xm + 1.9, ym - 5.5, ym + 5.5, zt + 7, zt + H_FUSE)
        out.append((block(x0, x1, *FUSE_Y, zt, zt + 7) + fuse, col, n))
    for i, x in enumerate(DRV_X):
        out.append((block(x - 2.5, x + 2.5, DRV_Y - 2.5, DRV_Y + 2.5, zt, zt + 0.9), "#77828c", f"driver {i + 1}"))
        out.append((cyl(6.3, x, 26.6, zt, zt + 7.7), "#8fa3b5", f"capacitor {i + 1}"))
        if i < 2:
            out.append((block(x - 4.4, x + 4.4, DRV_Y - 4.4, DRV_Y + 4.4, zt + 0.9, zt + H_SINK), "#d7dde2", f"heat sink {i + 1}"))
    for x, y in HOLES:
        out.append((cyl(5.6, x, y, zt, zt + 2.2) + cyl(2.5, x, y, zt + PCB_T - 8, zt), "#6d747b", "screw 3 x 8"))
    return out


def switch_part():
    lx, ly, lz = SW_BODY
    s = block(XI0, XI0 + lx - 6, Y_SW - ly / 2, Y_SW + ly / 2, Z_SW - lz / 2, Z_SW + lz / 2)
    for k in (-4.7, 0, 4.7):
        s += block(XI0 + lx - 6, XI0 + lx, Y_SW + k - 1, Y_SW + k + 1, Z_SW - 0.5, Z_SW + 0.5)
    s += cyl_x(5.9, Y_SW, Z_SW, XI0 - 9, XI0)
    s += at(bd.Rot(0, 90, 0) * bd.extrude(bd.RegularPolygon(4.6, 6), 2), XI0 - W - 2, Y_SW, Z_SW)
    s += at(bd.Rot(0, 0, -13) * bd.Rot(0, 90, 0) * bd.Cylinder(1.4, 12), XI0 - 14, Y_SW + 1.2, Z_SW)
    return s


def fan_part():
    z0 = ZI1 - FAN_T
    f = block(FAN_X - 20, FAN_X + 20, FAN_Y - 20, FAN_Y + 20, z0, ZI1) - cyl(37.5, FAN_X, FAN_Y, z0 - 1, ZI1 + 1)
    f += cyl(20, FAN_X, FAN_Y, z0, ZI1 - 1)
    for a in range(7):
        f += bd.Pos(FAN_X, FAN_Y, 0) * bd.Rot(0, 0, a * 360 / 7) * block(8, 18.2, -1, 1, z0 + 2, ZI1 - 2)
    f += block(FAN_X - 20, FAN_X + 20, FAN_Y - 1.5, FAN_Y + 1.5, z0, z0 + 1.5)
    for sx in (-1, 1):
        for sy in (-1, 1):
            f -= cyl(3.4, FAN_X + sx * FAN_P / 2, FAN_Y + sy * FAN_P / 2, 0, 60)
    return f


def wire(points, d, t0, t1):
    """round wire through these points. Refuses a bend that is sharper than the wire itself: such a solid is not usable"""
    path = bd.Spline(*[bd.Vector(*q) for q in points], tangents=(t0, t1))
    q = [path @ (i / 200) for i in range(201)]
    for u, v, w in zip(q, q[1:], q[2:]):
        if math.radians((v - u).get_angle(w - v)) > (w - v).length / (0.6 * d):
            raise ValueError(f"bend too sharp near {v}")
    return bd.sweep(bd.Plane(origin=path @ 0, z_dir=path % 0) * bd.Circle(d / 2), path=path)


def cable_parts():
    """Three cables with their ties. The wires show that a path without a sharp bend exists"""
    out = []
    xo, xe = XI0 - W - 45, XI0 + PIL_L
    xt = XI0 + PIL_L / 2
    for y, d, col, n in (
        (Y_AZ, 5.0, "#d5b45a", "azimuth cable"),
        (Y_ALT, 5.0, "#d58a5a", "altitude cable"),
        (Y_12V, CABLE, "#c65b52", "12 V cable"),
    ):
        z = Z_SEAT + d / 2
        out.append((cyl_x(d, y, z, xo, xe - 0.5), col, n))
        w, t = 3.6, 1.2  # cable tie: a loop round the cable and the plastic above the hole of the pillar
        zb, zc = Z_SEAT - TIE_TOP - 0.1, Z_SEAT + d + 0.1
        o = PIL_W / 2 + 0.1
        tie = block(xt - w / 2, xt + w / 2, y - o - t, y + o + t, zb - t, zc + t) - block(xt - w, xt + w, y - o, y + o, zb, zc)
        hx, hy, hz = TIE_HEAD  # at the side, toward y+
        tie += block(xt - hx / 2, xt + hx / 2, y + o, y + o + hy, Z_SEAT + 2 - hz / 2, Z_SEAT + 2 + hz / 2)
        out.append((tie, "#f7f7f5", "cable tie"))
    z, zp, ym = Z_SEAT + 2.5, Z_TOP + H_PLUG, sum(MOT_Y) / 2  # four wires together: about 3 mm
    az = [(xe - 0.5, Y_AZ, z), (-4.0, 8.5, z - 1), (7.0, 4.4, z - 1), (MOT_X[0] + 6.3, ym, zp)]
    alt = [(xe - 0.5, Y_ALT, z), (-3.0, 18.0, z + 1), (6.0, 6.5, z + 3), (16.0, 3.2, z + 3.2), (MOT_X[1] + 6.3, ym, zp)]
    out.append((wire(az, 3.0, (1, 0, 0), (0, 0, -1)), "#d5b45a", "azimuth wires"))
    out.append((wire(alt, 3.0, (1, 0, 0), (0, 0, -1)), "#d58a5a", "altitude wires"))
    z = Z_SEAT + 3.25
    xs, zv = XI0 + SW_BODY[0], Z_TOP + 4
    red1 = [(xe - 0.5, Y_12V - 1.4, z), (xe + 3.2, 59.0, z - 2.5), (xs - 4.5, Y_SW + 4.7, Z_SW + 1.8)]
    red2 = [(xs + 0.4, Y_SW, Z_SW), (-1.6, 57.0, 17.5), (0.5, 70.0, 17.0), (5.5, 74.0, 16.0), (9.5, 65.1, zv)]
    black = [(xe - 0.5, Y_12V + 1.4, z), (-3.0, 73.0, z - 4), (8.0, 78.0, 18.0), (14.5, 65.1, zv)]
    out.append((wire(red1, 2.4, (1, 0, 0), (0.2, -0.7, -1)), "#c65b52", "12 V to the switch"))
    out.append((wire(red2, 2.4, (0.4, 1, 0), (0, -1, 0)), "#c65b52", "12 V to Vin"))
    out.append((wire(black, 2.4, (1, 0, 0), (0, -1, 0)), "#30353a", "GND"))
    return out


def usb_plug():
    y, z = USB_PLUG
    zc = Z_TOP + USB_H / 2
    p = rounded(-z / 2, z / 2, -y / 2, y / 2, 0, 30, 1.0)
    return at(bd.Rot(0, 90, 0) * p, USB_X + 0.3, USB_Y, zc) + cyl_x(5, USB_Y, zc, USB_X + 30, USB_X + 50)


def box_assembly(lid=True, fan=False, wires=True):
    """List of (shape, colour, label): box, lid, simplified board, switch, cables, screws, and the fan if wanted"""
    out = [(p13(), "#c9d3dc", "PL-P13 Controller box")]
    if lid:
        out.append((lid_in_place(), "#dfe6ec", "PL-P14 Controller lid"))
        for x, y in POSTS:
            z = ZI1 + LID
            out.append((cyl(5.6, x, y, z, z + 2.2) + cyl(2.5, x, y, z - 10, z), "#6d747b", "screw 3 x 10"))
    out += board_parts()
    out.append((switch_part(), "#3f6f9f", "main switch"))
    if wires:
        out += cable_parts()
        out.append((usb_plug(), "#4a5058", "USB plug"))
    if fan:
        out.append((fan_part(), "#93a7ba", "fan 40 x 40 x 10"))
        out.append((block(1.0, 6.2, 9.2, 14.3, Z_TOP + 2.5, Z_TOP + H_FAN_PLUG), "#30353a", "fan plug"))
        for x, y in FAN_HOLES:
            z = ZI1 + LID
            nut = at(bd.extrude(bd.RegularPolygon(3.18, 6), 2.4), x, y, ZI1 - FAN_T - 2.4)
            out.append((cyl(5.5, x, y, z, z + 3) + cyl(3, x, y, z - FAN_SCREW, z) + nut, "#6d747b", "fan screw M3 x 16 with nut"))
    return out


# ---------------------------------------------------------------- checks
def overlap(a, b):
    """volume shared by two shapes, mm3"""
    ba, bb = a.bounding_box(), b.bounding_box()
    if any(getattr(ba.min, k) > getattr(bb.max, k) or getattr(bb.min, k) > getattr(ba.max, k) for k in "XYZ"):
        return 0.0
    c = a & b
    if c is None:
        return 0.0
    return sum(s.volume for s in (c if isinstance(c, (list, tuple)) else [c]))


def thinnest(shape, limit=2.0):
    """Wall thickness: from points on each face a ray goes inward to the next face. Only faces that look the opposite way
    count, so chamfers and corners do not. Returns the smallest value and the places below the limit"""
    import numpy as np

    v, t = shape.tessellate(0.05, 0.3)
    p = np.array([tuple(q) for q in v])[np.array(t)]
    n = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0])
    area = np.linalg.norm(n, axis=1) / 2
    p, n, area = p[area > 1e-4], n[area > 1e-4], area[area > 1e-4]
    n = n / np.linalg.norm(n, axis=1)[:, None]
    e1, e2, p0 = p[:, 1] - p[:, 0], p[:, 2] - p[:, 0], p[:, 0]
    # one point on each facet, three more on the larger ones
    big = area > 1.0
    o = [p.mean(axis=1)] + [np.einsum("j,ijk->ik", np.array(w), p[big]) for w in ((0.8, 0.1, 0.1), (0.1, 0.8, 0.1), (0.1, 0.1, 0.8))]
    o, d = np.concatenate(o), -np.concatenate([n] + 3 * [n[big]])
    best, places = 1e9, []
    ways, group = np.unique(d.round(5), axis=0, return_inverse=True)
    for k in range(len(ways)):  # all rays of one direction together, against all facets that are not parallel to them
        mine = o[group.ravel() == k]
        dk = d[group.ravel() == k][0]
        h = np.cross(dk, e2)
        det = np.einsum("ij,ij->i", e1, h)
        some = np.abs(det) > 1e-9
        f = 1 / det[some]

        def along(m):
            return (mine @ m[some].T - np.einsum("ij,ij->i", p0, m)[some]) * f

        u, v2, r = along(h), along(np.cross(e1, dk)), along(np.cross(e1, e2))
        r[~((u >= -1e-9) & (v2 >= -1e-9) & (u + v2 <= 1 + 1e-9) & (r > 1e-4))] = np.inf
        first = r.argmin(axis=1)
        opposite = n[some][first] @ dk > 0.98
        for q, w, good in zip(mine, r.min(axis=1), opposite):
            if good and np.isfinite(w):
                best = min(best, w)
                if w < limit:
                    places.append((round(float(w), 2), tuple(round(float(c), 1) for c in q)))
    return float(best), sorted(set(places))


def free_width(face):
    """Longest bridge on a flat face that looks down: at each point the shortest way across it, then the largest of these"""
    import numpy as np

    seg = []
    for e in face.edges():
        k = 1 if e.geom_type == bd.GeomType.LINE else 24
        q = [tuple(e @ (i / k))[:2] for i in range(k + 1)]
        seg += list(zip(q[:-1], q[1:]))
    seg = np.array(seg)
    a, d = seg[:, 0], seg[:, 1] - seg[:, 0]
    v, t = face.tessellate(0.05, 0.3)
    p = np.array([tuple(q)[:2] for q in v])[np.array(t)]
    worst = 0.0
    for o in p.mean(axis=1):
        ways = []
        for i in range(12):
            u = np.array((math.cos(i * math.pi / 12), math.sin(i * math.pi / 12)))
            det = u[0] * d[:, 1] - u[1] * d[:, 0]
            ok = np.abs(det) > 1e-9
            w, dd, dt = a[ok] - o, d[ok], det[ok]
            r = (w[:, 0] * dd[:, 1] - w[:, 1] * dd[:, 0]) / dt
            s = (w[:, 0] * u[1] - w[:, 1] * u[0]) / dt
            r = r[(s > -1e-6) & (s < 1 + 1e-6)]
            if (r > 0).any() and (r < 0).any():
                ways.append(r[r > 0].min() - r[r < 0].max())
        worst = max(worst, min(ways, default=0.0))      # none: a point between a round edge and its chord
    return worst


def bridges(shape):
    """Faces that look down above the bed: (longest bridge, place) of the flat ones, and the slopes flatter than 45 degrees"""
    flat, steep = [], []
    for f in shape.faces():
        if f.geom_type != bd.GeomType.PLANE or f.bounding_box().max.Z < 0.01:
            continue
        c = f.center()
        nz = f.normal_at(c).Z
        if nz < -0.999:
            flat.append((round(float(free_width(f)), 1), tuple(round(q, 1) for q in c)))
        elif nz < -0.72:
            steep.append(tuple(round(q, 1) for q in c))
    return sorted(flat, reverse=True), steep


def distance_metal(parts):
    """Nearest metal of the kit (not on the board itself) to the antenna end of the ESP32 module"""
    ant = block(ANT_X - 6, ANT_X, *ANT_Y, Z_TOP, Z_TOP + 3.2)
    metal = [(s, n) for s, _, n in parts if "screw" in n or n in ("main switch", "fan 40 x 40 x 10", "12 V to Vin", "GND")]
    return min((round(ant.distance_to(s), 1), n) for s, n in metal)


def main():
    ok = True

    def check(name, good, text=""):
        nonlocal ok
        ok &= bool(good)
        print(f"  {'ok ' if good else 'BAD'} {name}{': ' if text else ''}{text}")

    box, lid = p13(), p14()
    print("Printed parts. Mass: PETG 1.27 g/cm3, printed solid")
    for s in (box, lid):
        b = s.bounding_box().size
        print(f"  {s.label:24s} {b.X:6.1f} x {b.Y:6.1f} x {b.Z:5.1f} mm  {s.volume / 1000:6.1f} cm3  {s.volume * PETG:6.1f} g")
    print(f"  closed: {XI1 - XI0 + 2 * W:.1f} x {YI1 - YI0 + 2 * W:.1f} x {ZI1 + LID:.1f} mm without the ears, {YI1 - YI0 + 2 * W + 2 * EAR_W:.1f} over the ears")
    print(f"  free above the board: {ZI1 - Z_TOP:.1f} mm, under the fan {ZI1 - FAN_T - Z_TOP:.1f} mm. Slots from z {Z_SEAT:.1f}, {SLOT_W} wide")

    print("Solids")
    for s, n in ((box, ""), (lid, ""), (p13("insert"), " with holes for inserts")):
        check(s.label + n, s.is_valid and len(s.solids()) == 1, f"valid {s.is_valid}, solids {len(s.solids())}")

    print("Overlaps, mm3 (screws in their holes are left out)")
    parts = box_assembly(lid=True, fan=True)
    names = [n for _, _, n in parts]
    printed = [parts[names.index("PL-P13 Controller box")], parts[names.index("PL-P14 Controller lid")]]
    check("box and lid", overlap(printed[0][0], printed[1][0]) < 0.01)
    others = [q for q in parts if "PL-" not in q[2] and not q[2].startswith("screw")]
    for s, _, n in printed:
        bad = [(m, round(v, 2)) for q, _, m in others if (v := overlap(s, q)) > 0.01]
        check(f"{n} and {len(others)} bought parts", not bad, str(bad or "none"))
    bought = [q for q in parts if "PL-" not in q[2]]
    bad = []
    for i, (a, _, n) in enumerate(bought):
        for q, _, m in bought[i + 1 :]:
            if not (n.startswith("fan") and m.startswith("fan screw")) and (v := overlap(a, q)) > 0.5:
                bad.append((n, m, round(v, 1)))
    check("bought parts among themselves", not bad, str(bad or "none"))
    for n, skip in (("fan 40 x 40 x 10", "fan screw"), ("main switch", "12 V to")):
        a = parts[names.index(n)][0]
        near = sorted((round(a.distance_to(q), 1), m) for q, _, m in bought if m != n and not m.startswith(skip))[:3]
        print(f"      nearest to the {n}: {near}")

    fuses = [q for q, _, m in parts if m in ("fuse 7.5 A", "fuse 15 A")]

    def gap(name):
        return min(q.distance_to(s) for q in fuses for s, _, m in parts if m == name)

    print("Room")
    check("fuses under the lid", ZI1 - (Z_TOP + H_FUSE) >= 2, f"{ZI1 - Z_TOP - H_FUSE:.1f} mm above fuses of {H_FUSE:g} mm")
    check("fuses and main switch", gap("main switch") >= 3, f"{gap('main switch'):.1f} mm")
    check("fuses and fan", gap("fan 40 x 40 x 10") >= 1.5, f"{gap('fan 40 x 40 x 10'):.1f} mm")
    tip = ZI1 + LID - FAN_SCREW - Z_TOP - H_SINK
    check("fan screw above the heat sink of driver X", tip >= 2, f"{tip:.1f} mm")
    check("board to walls", min(-YI0, YI1 - BW, XI1 - BL, -XI0) >= 1.0, f"{min(-YI0, YI1 - BW, XI1 - BL)} mm; antenna {XI1 - ANT_X:.1f} mm")
    check("motor plugs", ZI1 - (Z_TOP + H_WIRES) >= 3, f"{ZI1 - Z_TOP - H_WIRES:.1f} mm left above {H_WIRES:g} mm of plug and bent wires")
    check("plug on the fan pins", ZI1 - (Z_TOP + H_FAN_PLUG) >= 2.5, f"{ZI1 - Z_TOP - H_FAN_PLUG:.1f} mm left for its thin wires")
    top = Z_SEAT + CABLE
    check("thickest cable under the lip", ZI1 - LIP_H - top >= 0.1, f"{ZI1 - LIP_H - top:.1f} mm; under the lid with its tie {ZI1 - top - 1.3:.1f} mm")
    d, n = distance_metal(parts)
    check("metal near the antenna", d >= 15, f"nearest: {n}, {d} mm")
    check("screw tips", L_BOARD - (8 - PCB_T) >= 0.35 and L_LID - (10 - LID) >= 0.5, f"{L_BOARD - 8 + PCB_T:.1f} and {L_LID - 10 + LID:.1f} mm before the end of the holes")

    print("Walls, by rays")
    for s, lim in ((box, 1.55), (lid, 1.55)):
        t, places = thinnest(s, lim)
        check(s.label, t >= lim, f"thinnest {t:.2f} mm {places[:4] if places else ''}")

    print("Printing without support")
    for s in (box, lid):
        flat, steep = bridges(s)
        check(s.label, flat[0][0] <= 8 and not steep, f"widest flat bridge {flat[0][0]} mm; slopes under 45 degrees: {steep or 'none'}")
    # the rays above measure this one across the wall, where nothing carries it
    check("top of the USB opening", USB_W - 2 * USB_C <= 8, f"flat bridge of {USB_W - 2 * USB_C:.1f} mm, the widest of all")
    print("ALL CHECKS PASSED" if ok else "SOMETHING IS WRONG")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
