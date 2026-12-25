"""HEMY Polar Base, motor kit: printed box (P13) and lid (P14) for the FYSETC E4 controller board.

DRAWN ONLY, NEVER PRINTED OR TESTED. MEASURE YOUR BOARD BEFORE YOU PRINT.

Print:   FDM, PETG or ASA, no support. Box: floor on the bed. Lid: outer face on the bed.

Frame:   x along the 90 mm edge of the board, y along the 67 mm edge, z up.
         (0, 0) = corner of the board next to MOT X. z = 0 = bed = back of the box.
         x- wall : motor sockets, switch, 12 V gland. x+ wall : USB.
         y+ wall, in the wiring bay : socket END (end switches) and push button START.

Relay:   a 12 V car relay (cube of about 26 to 28 mm, 4 blades) in its plug-in socket. It lies on two rails
         in the bay, blades toward y+. Two cable ties hold it: one round the relay, one round its socket.
         Relay and socket together: at most 52 mm long, or they meet the terminals of START (22 mm deep).
         Heads of the cable ties at the side, never on top: only 1.8 mm are free under the lid.

Sources of the sizes, marked on each line:
  [D] read as a figure on the maker's drawing (board marked V1.0)
      https://fysetc.github.io/E4  (picture "dimensions")
  [S] scaled by eye on the same drawing, +-0.5 mm
  [W] a shop or data page
  [R] relay data sheets: 26.2 x 26.2 x 23.7 (Hongfa HFV4) and 26 x 22 x 25 (Panasonic CB), blades 11;
      sockets 26 x 23 x 25 and 27.5 x 31.3 x 26.8 (Prolec 10246 and 10245)
  [H] assumption: measure the real part
"""

import build123d as bd

# ---------------------------------------------------------------- board
BL, BW = 90.0, 67.0  # [D] board
HX, HY = 83.5, 60.5  # [D] hole pitch, 4 x dia 3.2
HOLES = [(sx, sy) for sx in ((BL - HX) / 2, (BL + HX) / 2) for sy in ((BW - HY) / 2, (BW + HY) / 2)]
ANT_X = 96.1  # [S] end of the ESP32 module (antenna), y 23.42 to 41.4 [D]
USB_Y = 7.88 + 11.82 / 2  # [D] middle of the USB-B socket
DRV_X = (12.6, 26.2)  # [S] middle of the drivers X and Y, the two that are used

# ---------------------------------------------------------------- box
W = 2.4  # walls and floor: 6 lines of 0.4
STAND = 6.0  # air under the board
BAY = 78.0  # wiring bay on the x- side: sockets and switch, then the relay
XI0, XI1 = -BAY, ANT_X + 1.2  # inside
YI0, YI1 = -3.0, BW + 14.0  # inside; 14 mm for the wires of the power terminal
ZI1 = 36.0  # top of the walls: 10 above the bed, 16 for the drivers, fan 10
LID = 2.4
R_OUT = 5.0
Z_PCB = W + STAND  # underside of the board

INS_D, INS_BOARD, INS_LID = 4.0, 7.0, 10.0  # [H] hole for a brass insert M3 x 5.7, OD 4.6
POST = 6.5
X_POST = XI0 + 11.75  # free of the nut of the gland and of the socket END
POSTS = [
    (X_POST, YI0 + POST / 2),
    (X_POST, YI1 - POST / 2),
    (XI1 - POST / 2, YI0 + POST / 2),
    (XI1 - POST / 2, YI1 - POST / 2),
]

# x- wall, middle height
Z_SOCK = 19.5
SOCK_D = 12.3  # [W] GX12: 12 mm hole
Y_AZ, Y_ALT, Y_SW, Y_GL = 13.0, 34.0, 51.0, 66.0
SW_D = 6.3  # [H] miniature toggle switch, M6 neck
GL_D = 12.8  # [W] PG7 gland: 12.5 to 12.7 mm hole

# y+ wall, in the bay, same height: socket END and button START
X_END, X_START = -54.0, -36.0
START_D = 12.3  # [W] momentary push button, 12 mm hole, head 17.5; [H] at most 22 mm behind the wall

# relay: rails on the floor, two side walls, a stop at the cap, two lugs beside the socket
REL_X = -22.0  # middle of the relay
REL_W = 29.0  # [R] room between the side walls: relays up to 28.5 wide
REL_Y0, REL_L = 5.5, 25.0  # [R] cap of the relay against the stop; length of the cube
REL_RAIL = 2.0  # [H] height of the rails: a cable tie up to 1.6 thick passes under the relay
REL_WALL_H, REL_T = 14.0, 2.4  # height of the side walls above the floor, thickness
TIE_W, TIE_H = 5.0, 3.0  # holes for cable ties up to 4.8 mm wide
Y_TIE = (REL_Y0 + 12.5, REL_Y0 + REL_L + 11.0)  # middle of the relay, middle of its socket

# fan 40 x 40 x 10 in the lid, over the drivers X and Y
FAN_X, FAN_Y = (DRV_X[0] + DRV_X[1]) / 2, 29.0
FAN_P = 32.0  # [H] standard fan 40 x 40 x 10, holes on 32 mm

# strap ears, both long sides
EAR_X = (-10.0, 78.0)
EAR_L, EAR_W, EAR_T = 33.0, 12.0, 4.0
SLOT_L, SLOT_W = 26.0, 4.0  # hook-and-loop strap 25 mm wide


def at(shape, x, y, z):
    return bd.Pos(x, y, z) * shape


def block(x0, x1, y0, y1, z0, z1):
    return at(bd.Box(x1 - x0, y1 - y0, z1 - z0), (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)


def cyl(d, x, y, z0, z1):
    return at(bd.Cylinder(d / 2, z1 - z0), x, y, (z0 + z1) / 2)


def rounded(x0, x1, y0, y1, z0, z1, r):
    sk = at(bd.RectangleRounded(x1 - x0, y1 - y0, r), (x0 + x1) / 2, (y0 + y1) / 2, 0)
    return at(bd.extrude(sk, z1 - z0), 0, 0, z0)


def hole_x(d, y, z, x0, x1):
    """Round hole along x with a 45 degree roof, cut flat: prints without support."""
    r = d / 2
    k = r * 2**0.5 / 2
    top = r * 1.12
    half = r * 2**0.5 - top
    roof = bd.Polygon((-k, k), (k, k), (half, top), (-half, top), align=None)
    sk = bd.Circle(r) + roof
    pl = bd.Plane(origin=(x0, y, z), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    return bd.extrude(pl * sk, x1 - x0)


def hole_y(d, x, z, y0, y1):
    """The same hole along y"""
    return at(bd.Rot(0, 0, 90) * hole_x(d, 0, 0, y0, y1), x, 0, z)


def relay_seat():
    """Holds the relay flat on the floor. No overhang: rails and walls stand on the floor, the holes for
    the ties are bridges of 5 mm"""
    zf = W - 0.8  # sunk into the floor
    xa, xb = REL_X - REL_W / 2, REL_X + REL_W / 2
    y1, yt = REL_Y0 + REL_L - 2.0, Y_TIE[1]
    s = block(xa - REL_T, xb + REL_T, REL_Y0 - 2.0, REL_Y0, zf, W + REL_WALL_H)  # stop at the cap
    for x0, x1 in ((xa - REL_T, xa), (xb, xb + REL_T)):
        s += block(x0, x1, REL_Y0 - 1.0, y1, zf, W + REL_WALL_H)
    for x in (xa - 3.0 - REL_T, xb + 3.0):  # lugs: the socket may be 34 wide
        s += block(x, x + REL_T, yt - 6.5, yt + 6.5, zf, W + 8.0)
    for x in (REL_X - 9.0, REL_X + 9.0):  # rails
        s += block(x - 1.5, x + 1.5, REL_Y0 - 1.0, yt + 8.0, zf, W + REL_RAIL)
    for y in Y_TIE:
        s -= block(xa - 10, REL_X - 12, y - TIE_W / 2, y + TIE_W / 2, W, W + TIE_H)
        s -= block(REL_X + 12, xb + 10, y - TIE_W / 2, y + TIE_W / 2, W, W + TIE_H)
        s -= block(REL_X - 12, REL_X + 12, y - TIE_W / 2, y + TIE_W / 2, W, W + TIE_H)  # through the rails
    return s


def box():
    """P13, as printed: floor on the bed"""
    b = rounded(XI0 - W, XI1 + W, YI0 - W, YI1 + W, 0, ZI1, R_OUT)
    b -= rounded(XI0, XI1, YI0, YI1, W, ZI1 + 1, R_OUT - W)
    b = b.chamfer(0.6, None, [e for e in b.edges().group_by(bd.Axis.Z)[0]])
    inside = rounded(XI0 - 1, XI1 + 1, YI0 - 1, YI1 + 1, 0.8, ZI1, R_OUT - W + 1)
    # posts of the lid, spacers of the board
    for x, y in POSTS:
        b += block(x - POST / 2, x + POST / 2, y - POST / 2, y + POST / 2, W / 2, ZI1) & inside
    for x, y in HOLES:
        b += cyl(7.0, x, y, W / 2, Z_PCB)
    b += block(87.5, XI1 - 1, YI0 + 1, 3.0, W / 2, Z_PCB)  # closes a 0.5 mm slit beside the USB
    for x, y in POSTS:
        b -= cyl(INS_D, x, y, ZI1 - INS_LID, ZI1 + 1)
    for x, y in HOLES:
        b -= cyl(INS_D, x, y, Z_PCB - INS_BOARD, Z_PCB + 1)
    # strap ears
    for ex in EAR_X:
        for side, yw in ((-1, YI0 - W), (1, YI1 + W)):
            y0, y1 = sorted((yw - side * W / 2, yw + side * EAR_W))
            ear = rounded(ex - EAR_L / 2, ex + EAR_L / 2, y0, y1, 0, EAR_T, 1.0)
            ym = yw + side * (EAR_W / 2 + 0.5)
            ear -= rounded(ex - SLOT_L / 2, ex + SLOT_L / 2, ym - SLOT_W / 2, ym + SLOT_W / 2, -1, EAR_T + 1, 1.5)
            b += ear
    # x- wall
    for d, y in ((SOCK_D, Y_AZ), (SOCK_D, Y_ALT), (SW_D, Y_SW), (GL_D, Y_GL)):
        b -= hole_x(d, y, Z_SOCK, XI0 - W - 1, XI0 + 1)
    # y+ wall, in the bay
    for d, x in ((SOCK_D, X_END), (START_D, X_START)):
        b -= hole_y(d, x, Z_SOCK, YI1 - 1, YI1 + W + 1)
    b += relay_seat()
    # USB opening, room for the moulded plug, roof at 45 degrees
    uy, uz0, uz1, uw, c = USB_Y, 7.5, 29.0, 18.0, 6.5
    pl = bd.Plane(origin=(XI1 - 1, uy, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    sk = bd.Polygon(
        (-uw / 2, uz0),
        (uw / 2, uz0),
        (uw / 2, uz1 - c),
        (uw / 2 - c, uz1),
        (-uw / 2 + c, uz1),
        (-uw / 2, uz1 - c),
        align=None,
    )
    b -= bd.extrude(pl * sk, W + 2)
    # air outlets: floor under the drivers, y- wall, y+ wall
    for i in range(9):
        x = 9.5 + 6 * i
        b -= rounded(x - 1.25, x + 1.25, 8, 34, -1, W + 0.5, 1.2)
        b -= block(x - 1.25, x + 1.25, YI0 - W - 1, YI0 + 0.5, 6, 27)
    for i in range(6):
        x = 28 + 6 * i
        b -= block(x - 1.25, x + 1.25, YI1 - 0.5, YI1 + W + 1, 6, 27)
    b.label, b.color = "P13 controller box", "#c9d3dc"
    return b


def lid_in_place():
    """P14 in its place on the box: z = ZI1 to ZI1 + LID, lip downward"""
    z0, z1 = ZI1, ZI1 + LID
    b = rounded(XI0 - W, XI1 + W, YI0 - W, YI1 + W, z0, z1, R_OUT)
    b = b.chamfer(0.6, None, [e for e in b.edges().group_by(bd.Axis.Z)[-1]])
    g, t, h = 0.3, 1.6, 2.5
    lip = rounded(XI0 + g, XI1 - g, YI0 + g, YI1 - g, z0 - h, z0, R_OUT - W - g)
    lip -= rounded(XI0 + g + t, XI1 - g - t, YI0 + g + t, YI1 - g - t, z0 - h - 1, z0 + 1, 0.6)
    for x, y in POSTS:
        lip -= block(
            x - POST / 2 - 0.4,
            x + POST / 2 + 0.4 + (5 if x > 0 else 0),
            y - POST / 2 - 0.4 - (5 if y < 20 else 0),
            y + POST / 2 + 0.4 + (5 if y > 20 else 0),
            z0 - h - 1,
            z0,
        )
    b += lip
    for x, y in POSTS:
        b -= cyl(3.4, x, y, z0 - 1, z1 + 1)
    for sx in (-1, 1):
        for sy in (-1, 1):
            b -= cyl(3.4, FAN_X + sx * FAN_P / 2, FAN_Y + sy * FAN_P / 2, z0 - 1, z1 + 1)
    # grille: slots of 3.4 with bars of 2 mm
    disc = cyl(37, FAN_X, FAN_Y, z0 - 1, z1 + 1)
    slots = None
    for i in range(-3, 4):
        s = block(FAN_X + i * 5.4 - 1.7, FAN_X + i * 5.4 + 1.7, FAN_Y - 20, FAN_Y + 20, z0 - 1, z1 + 1)
        slots = s if slots is None else slots + s
    slots -= block(FAN_X - 20, FAN_X + 20, FAN_Y - 1.0, FAN_Y + 1.0, z0 - 2, z1 + 2)
    b -= slots & disc

    # engraved marks
    def mark(txt, x, y, size, rot=0.0):
        t2 = bd.extrude(bd.Text(txt, font_size=size, font_style=bd.FontStyle.BOLD), 1.6)
        return bd.Pos(x, y, z1 - 0.6) * bd.Rot(0, 0, rot) * t2

    # all read with the motor sockets at the top, as on the tripod leg
    for txt, y in (("AZ", Y_AZ), ("ALT", Y_ALT), ("ON", Y_SW), ("12V", Y_GL)):
        b -= mark(txt, XI0 + 5.5, y, 7.5, 90)
    for txt, x in (("END", X_END), ("START", X_START)):
        b -= mark(txt, x, YI1 - (9.5 if txt == "END" else 14.5), 7.5, 90)
    b -= mark("USB", XI1 - 7.0, USB_Y, 7.5, 90)
    b -= mark("HEMY", 58, 40, 9.0, 90)
    b -= mark("12 V  3 A", 72, 40, 9.0, 90)
    b.label, b.color = "P14 controller lid", "#dfe6ec"
    return b


def lid():
    """P14, as printed: outer face on the bed"""
    s = bd.Pos(0, 0, ZI1 + LID) * bd.Rot(180, 0, 0) * lid_in_place()
    s.label, s.color = "P14 controller lid", "#dfe6ec"
    return s
