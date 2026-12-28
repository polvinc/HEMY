#!/usr/bin/env python3
"""HEMY Polar Base Light, motor kit for HEMY v2.1: printed box (PL-P17) and back plate (PL-P18) for the FYSETC ERB V2.0 board, on the EAST CHEEK
PL-B03 of the base.

DRAWN AND CALCULATED ONLY, NEVER PRINTED OR TESTED. The board itself is not chosen yet: do the bench test first (../erb/README.md).
Nobody has measured a real board: check the sizes marked [M] and [H] on yours before you print.

    python controller_box_erb.py                    # sizes and checks of the box alone. Writes no file
    python controller_box_erb.py LAT AZ [ROD]       # the box on the base with both motors: overlaps, mount, telescope, tripod
    python controller_box_erb.py export FOLDER      # STEP and STL files as printed

Idea:    both cheeks are the same part, so the east one has the three M4 threads that hold the azimuth motor on the west one. They are free.
         The back plate stays there, on three spacers of 10 mm: the heads of the pivot screw and of the yoke screw stand 8 mm out of the cheek.
         The box holds the board, the switch and all cables. Three screws from outside: the whole box comes off, nothing to unplug first.
         It turns with the base in azimuth, so no cable bends when this axis moves.

Frame:   as printed, outer face down. x along the board, 0 at its USB end; y across it, 0 at the edge of the pin rows; z up from the outer face.
         On the base: x = to the north, y = down, z = toward the cheek. See place().
         South wall (x-): USB-C, and one slot for the three cables, one above the other, under one tie. North wall (x+): the main switch, alone.
         Top wall: no opening. The wires run in the channel below the board (y+): to the switch, back to the green plug, to the motor sockets.

Board:   [M] read in the maker's own files: parts list with the board drawing, and 3D model "ERB V2.0.step" (github.com/FYSETC/FYSETC-ERB)
         [H] assumption, for the parts that you add: plugs with their wires, switch, USB cable. Measure them"""
import math
import os
import sys

import build123d as bd

import controller_box as cb
from controller_box import at, block, cyl, cyl_x, one, overlap, rounded

# ---------------------------------------------------------------- board
BL, BW = 92.78, 37.70                                          # [M] with the wider part under the pin rows
OUTLINE = ((0, 1.73), (51.81, 1.73), (53.53, 0), (83.33, 0), (85.05, 1.73), (90.81, 1.73), (92.78, 3.70), (92.78, 35.73), (90.81, 37.70), (0, 37.70))
HOLES = ((13.34, 32.21), (49.53, 5.54), (87.0, 5.54))         # [M] 3.2, pads of 6. The fourth one is under the heat sink
PCB_T = 1.8                                                    # [M]
USB_Y, USB_ZC = 7.23, 1.6                                      # [M] middle of the USB-C socket, above the board
PLUG = (-9.3, 17.6, 32.5, 7.4)                                 # [M] green plug: its end, its sides, its height. Wires go in toward x+, screws on top
SOCKET = (-7.6, 12.8, 37.25, 7.4)                              # [M] green socket and the wide part of the plug: how far they stand out, sides, height
HANG = 3.7                                                     # [M] both hang so far below the top of the board, outside its edge
MOT = {"GEAR": 84.37, "SELECTOR": 64.78}                       # [M] middle of the motor sockets, pins on y 32.63
SINK = (58.4, 90.6, 9.7, 29.8, 8.0)                            # [M] heat sink: from, to, sides, height
LINK = (65.75, 8.23)                                           # [M] between GPIO 4 and GPIO 5: plug of two contacts for the wires TXD and RXD
H_LINK = 16.5                                                  # [H] crimp housing of 14 mm on these pins. The highest part of all
H_XH, H_WIRES = 7.0, 15.0                                      # [M] white sockets, [H] motor plug with its bent wires

# ---------------------------------------------------------------- box
W, STAND = 2.4, 5.5                                            # walls and outer face; air under the board
Z_PCB, Z_TOP = W + STAND, W + STAND + PCB_T
XI0, XI1, YI0, YI1 = -22.0, 100.2, -1.0, 47.9                  # inside
ZI1 = 29.0                                                     # top of the walls = back plate
R_OUT = 5.0
POST, PAD = 7.2, 2.0                                           # tubes of the three screws, and how much thicker the back plate is there
POSTS = ((XI0 + 3.4, 17.6), (XI1 - 3.3, YI0 + 3.2), (XI1 - 3.3, 32.6))
SCREW_L, HEAD = 35.0, 6.2                                      # M3 x 35, 90 deg countersunk head, DIN 7991, flush with the outer face
NUT_AF, NUT_H = 5.6, 2.6                                       # pocket of a nut M3
CABLE, SLOT = 5.4, 5.8                                         # thickest cable (the one of the mount is 5.0 at most), slot
LIP_G, LIP_T, LIP_H = 0.3, 1.6, 2.5
NAMES = ("cable of the mount", "azimuth lead", "altitude lead")
Z_SEAT = ZI1 - LIP_H - 3 * CABLE - 1.5                         # the lowest cable lies on this level
PIL_W, PIL_L, Y_CABLE = 9.0, 9.2, 43.4                         # pillar under them, middle of the slot
Y_SW, Z_SW, SW_D = 42.8, 10.2, 6.3                             # main switch, M6 neck
SW_BODY = (18.0, 8.0, 13.2)                                    # [H] behind the wall with its terminals, along y, along z
USB_W, USB_Z, USB_C = 13.0, (6.6, 17.6), 4.0                   # opening for the end of a USB-C plug, up to 10.5 x 7.5: the green plug stands 5.6 mm from its middle

# ---------------------------------------------------------------- back plate and its place on the base
T_BACK = 3.0
SPACER = 10.0                                                  # bought spacer M4, 8 across
L_M4 = 20.0                                                    # button screws M4
Z_BOTTOM, Y_NORTH = 3.0, 18.5                                  # on the base: height of the box above the tripod plane, its north end


def place(params):
    """box frame to base frame"""
    x_out = params.X_OUT + SPACER + T_BACK + ZI1
    return bd.Plane(origin=(x_out, Y_NORTH - XI1 - W, Z_BOTTOM + YI1 + W), x_dir=(0, 1, 0), z_dir=(-1, 0, 0)).location


def m4_points():
    import params as p
    return [(y - (Y_NORTH - XI1 - W), Z_BOTTOM + YI1 + W - z) for y, z in p.CHEEK_M4]


def along_y(sketch, y0, y1, x, z=0.0):
    """sketch in (x, z), extruded from y0 to y1"""
    return bd.extrude(bd.Plane(origin=(x, y0, z), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * sketch, -(y1 - y0))


def p17():
    """PL-P17, as printed: outer face on the bed"""
    b = rounded(XI0 - W, XI1 + W, YI0 - W, YI1 + W, 0, ZI1, R_OUT)
    b -= rounded(XI0, XI1, YI0, YI1, W, ZI1 + 1, R_OUT - W)
    b = b.chamfer(0.8, None, [e for e in b.edges().group_by(bd.Axis.Z)[0]])
    inside = rounded(XI0 - 1, XI1 + 1, YI0 - 1, YI1 + 1, 0.8, ZI1, R_OUT - W + 1)
    for x, y in POSTS:
        b += cyl(POST, x, y, W / 2, ZI1 - PAD) & inside
    for x, y in HOLES:
        b += cyl(6.6, x, y, W / 2, Z_PCB)
        b -= cyl(2.6, x, y, Z_PCB - 6.6, Z_PCB + 1)
    b += block(1.0, 4.4, 5.6, 8.9, W / 2, Z_PCB)                # under the USB end, between its solder tabs: takes the push of the plug
    b += block(XI0 - 1, -8.4, 14.2, 15.8, W / 2, USB_Z[1])      # guides the USB plug past the green socket
    # cables: pillar, slot in the wall, hole for the tie
    zt, xt = Z_SEAT - cb.TIE_TOP, XI0 + PIL_L / 2
    b += block(XI0 - 1, XI0 + PIL_L, Y_CABLE - PIL_W / 2, YI1 + 1, W / 2, Z_SEAT)
    b -= block(XI0 - W - 1, XI0 + 1, Y_CABLE - SLOT / 2, Y_CABLE + SLOT / 2, Z_SEAT, ZI1 + 1)
    b -= block(xt - cb.TIE_W / 2, xt + cb.TIE_W / 2, Y_CABLE - PIL_W, Y_CABLE + SLOT / 2 + 1.6, zt - cb.TIE_H, zt)
    b -= block(xt - cb.TIE_W / 2, xt + cb.TIE_W / 2, Y_CABLE + SLOT / 2, Y_CABLE + SLOT / 2 + 1.6, zt - 1, Z_SEAT + 1)
    b -= at(bd.Rot(0, 45, 0) * bd.Box(1.2, SLOT, 1.2), XI0 - W, Y_CABLE, Z_SEAT)
    b -= cb.hole_x(SW_D, Y_SW, Z_SW, XI1 - 1, XI1 + W + 1)
    b -= block(XI1 - 4, XI1, Y_SW, Y_SW + SW_BODY[1] / 2 + 0.3, W, ZI1 + 1)          # square corner for the flat front of the switch
    h, (z0, z1), c = USB_W / 2, USB_Z, USB_C
    b -= cb.along_x(bd.Polygon((-h, z0), (h, z0), (h, z1 - c), (h - c, z1), (-h + c, z1), (-h, z1 - c), align=None), XI0 - W - 1, XI0 + 1, USB_Y)
    # air: bottom wall and north wall, beside the heat sink
    for i in range(4):
        x = 56.0 + 5 * i
        b -= block(x - 1.25, x + 1.25, YI1 - 0.5, YI1 + W + 1, 7, 22)
    for i in range(4):
        y = 9.5 + 5 * i
        b -= block(XI1 - 0.5, XI1 + W + 1, y - 1.25, y + 1.25, 7, 22)
    for x, y in POSTS:
        b -= cyl(3.4, x, y, -1, ZI1 + 1) + at(bd.Cone(HEAD / 2 + 0.1, 1.5, HEAD / 2 - 1.4), x, y, (HEAD / 2 - 1.4) / 2 + 0.1) + cyl(HEAD + 0.2, x, y, -1, 0.1)
    # the name, seen from outside with the USB end on the left as on the base (south)
    b -= bd.Pos(34, (YI0 + YI1) / 2, 0.6) * bd.Rot(180, 0, 0) * bd.extrude(cb.spaced("HEMY", 15, 2.4), 1.6)
    return one(b, "PL-P17 Controller box ERB", "#c9d3dc")


def back_in_place():
    """PL-P18 on the box: z = ZI1 to ZI1 + T_BACK, lip toward the box"""
    z0, z1, g, t = ZI1, ZI1 + T_BACK, LIP_G, LIP_G + LIP_T
    b = rounded(XI0 - W, XI1 + W, YI0 - W, YI1 + W, z0, z1, R_OUT)
    b = b.chamfer(0.8, None, [e for e in b.edges().group_by(bd.Axis.Z)[-1]])
    lip = rounded(XI0 + g, XI1 - g, YI0 + g, YI1 - g, z0 - LIP_H, z0, R_OUT - W - g)
    lip -= rounded(XI0 + t, XI1 - t, YI0 + t, YI1 - t, z0 - LIP_H - 1, z0 + 1, 0.6)
    for x, y in POSTS:
        lip -= cyl(POST + 0.8, x, y, z0 - LIP_H - 1, z0)
    lip -= block(XI1 - 25, XI1 + 1, YI1 - 2.5, YI1 + 1, z0 - LIP_H - 1, z0)      # the switch goes in under the back plate
    b += lip
    pts = m4_points()
    for x, y in POSTS:
        b += cyl(POST, x, y, z0 - PAD + 0.1, z0 + 1) & rounded(XI0 + g, XI1 - g, YI0 + g, YI1 - g, 0, z1, R_OUT - W - g)
        b -= cyl(3.4, x, y, z0 - 9, z1 + 1) + bd.Pos(x, y, z1 - NUT_H) * bd.extrude(bd.RegularPolygon(NUT_AF / math.sqrt(3), 6), 9)
    for x, y in pts:
        b -= cyl(4.5, x, y, z0 - 9, z1 + 1)
    # grille above the heat sink. The slots run along the plate, between the three M4
    for y, xa, xb in ((13.2, 60, 88), (18.0, 50, 88), (22.8, 76, 88), (27.6, 76, 88), (32.4, 50, 86)):
        b -= rounded(xa, xb, y - 1.6, y + 1.6, z0 - 9, z1 + 1, 1.5)
    return one(b, "PL-P18 Controller back plate ERB", "#dfe6ec")


def p18():
    """PL-P18, as printed: the side of the cheek on the bed"""
    return one(bd.Pos(0, 0, ZI1 + T_BACK) * bd.Rot(180, 0, 0) * back_in_place(), "PL-P18 Controller back plate ERB", "#dfe6ec")


# ---------------------------------------------------------------- bought parts, simplified, for the checks
def bought():
    zt = Z_TOP
    pcb = bd.Pos(0, 0, Z_PCB) * bd.extrude(bd.Polygon(*OUTLINE, align=None), PCB_T)
    for x, y in HOLES:
        pcb -= cyl(3.2, x, y, 0, 30)
    out = [(pcb, "ERB board"),
           (block(4.2, 96 - 7.5, 3.0, 36.5, Z_PCB - 2.6, Z_PCB) - sum((cyl(6.8, x, y, 0, 30) for x, y in HOLES), bd.Part()) - block(0, 4.6, 0, 40, 0, 30), "solder under the board"),
           (block(0, 8.3, USB_Y - 4.5, USB_Y + 4.5, zt, zt + 3.3), "USB-C socket"),
           (block(0, 9.0, SOCKET[1], SOCKET[2], zt, zt + SOCKET[3]) + block(SOCKET[0], -0.05, SOCKET[1], SOCKET[2], zt - HANG, zt + SOCKET[3]), "green socket"),
           (block(PLUG[0], SOCKET[0], PLUG[1], PLUG[2], zt - HANG, zt + PLUG[3]), "green plug"),
           (block(SINK[0], SINK[1], SINK[2], SINK[3], zt, zt + SINK[4]), "heat sink"),
           (block(53.0, 83.6, 1.8, 9.6, zt, zt + 8.5), "pin rows"),
           (block(LINK[0] - 2.6, LINK[0] + 2.6, LINK[1] - 1.3, LINK[1] + 1.3, zt + 8.5, zt + H_LINK), "link plug"),
           (block(41.5, 51.4, 9.9, 36.0, zt, zt + H_XH) + block(31.5, 37.2, 18.8, 28.7, zt, zt + H_XH), "three-pin sockets"),
           (sum((block(a, a + 7, 29.85, 36.8, zt, zt + 5.4) for a in (31.1, 51.5, 71.1)), bd.Part()), "three capacitors"),
           (block(9.3, 11.2, 2.1, 12.2, zt, zt + 8.3) + block(9.5, 17.9, 12.9, 26.1, zt, zt + 8.3), "pins and jumpers")]
    for n, x in MOT.items():
        out.append((block(x - 6.25, x + 6.25, 30.2, 36.0, zt, zt + 10), f"motor plug {n}"))
        out.append((block(x - 5, x + 5, 30.7, 34.7, zt + 10, zt + H_WIRES), f"bent wires {n}"))
    for x, y in HOLES:
        out.append((cyl(5.6, x, y, zt, zt + 2.2) + cyl(2.5, x, y, zt + PCB_T - 8, zt), "screw 3 x 8"))
    lx, ly, lz = SW_BODY
    out.append((block(XI1 - lx, XI1, Y_SW - ly / 2, Y_SW + ly / 2, Z_SW - lz / 2 + 0.7, Z_SW + lz / 2 + 0.7), "main switch"))
    out.append((cyl_x(5.9, Y_SW, Z_SW, XI1, XI1 + W + 6) + cyl_x(2.8, Y_SW, Z_SW, XI1 + W + 6, XI1 + W + 14), "neck of the main switch"))
    out.append((block(XI0 - W - 12, -0.3, USB_Y - 5.25, USB_Y + 5.25, zt + USB_ZC - 3.6, zt + USB_ZC + 3.6), "USB plug"))
    for i, n in enumerate(NAMES):
        out.append((cyl_x(CABLE - 0.01, Y_CABLE, Z_SEAT + CABLE * (i + 0.5), XI0 - W - 30, XI0 + PIL_L), n))
    w, t, (hl, hw, hh) = 3.6, 1.2, cb.TIE_HEAD                   # one cable tie, its head at the side of the board
    zb, zc, o, xt = Z_SEAT - cb.TIE_TOP - 0.1, Z_SEAT + 3 * CABLE + 0.1, CABLE / 2 + 0.1, XI0 + PIL_L / 2
    tie = block(xt - w / 2, xt + w / 2, Y_CABLE - PIL_W / 2 - t - 0.1, Y_CABLE + SLOT / 2 + 0.2 + t, zb - t, zb)
    tie += block(xt - w / 2, xt + w / 2, Y_CABLE + SLOT / 2 + 0.2, Y_CABLE + SLOT / 2 + 0.2 + t, zb - t, zc + t)
    tie += block(xt - w / 2, xt + w / 2, Y_CABLE - PIL_W / 2 - t - 0.1, Y_CABLE - PIL_W / 2 - 0.1, zb - t, zc + t)
    tie += block(xt - w / 2, xt + w / 2, Y_CABLE - PIL_W / 2 - t - 0.1, Y_CABLE + SLOT / 2 + 0.2 + t, zc, zc + t)
    out.append((tie + block(xt - hl / 2, xt + hl / 2, Y_CABLE - PIL_W / 2 - hw, Y_CABLE - PIL_W / 2 - 0.1, Z_SEAT + 4, Z_SEAT + 4 + hh), "cable tie"))
    return out


def fixings():
    """screws M4 with their spacers in the cheek, screws M3 with their nuts"""
    out, z1 = [], ZI1 + T_BACK
    for i, (x, y) in enumerate(m4_points()):
        out.append((cyl(7.6, x, y, ZI1 - 2.2, ZI1) + cyl(4, x, y, ZI1, ZI1 + L_M4), f"button screw M4 x {L_M4:g} no {i + 1}"))
        out.append((cyl(8, x, y, z1, z1 + SPACER) - cyl(4.3, x, y, 0, 99), f"spacer M4 x {SPACER:g} no {i + 1}"))
    for i, (x, y) in enumerate(POSTS):
        out.append((at(bd.Cone(3, 1.5, 1.5), x, y, 0.85) + cyl(3, x, y, 1.5, SCREW_L), f"screw M3 x {SCREW_L:g} no {i + 1}"))
    return out


# ---------------------------------------------------------------- checks
OK = True


def check(name, good, text=""):
    global OK
    OK &= bool(good)
    print(f"  {'ok ' if good else 'BAD'} {name}{': ' if text else ''}{text}")


def alone():
    box, back = p17(), p18()
    for s in (box, back):
        b = s.bounding_box().size
        print(f"  {s.label:34s} {b.X:6.1f} x {b.Y:5.1f} x {b.Z:4.1f} mm  {s.volume * cb.PETG:5.1f} g")
        check(s.label, s.is_valid and len(s.solids()) == 1, "one valid solid")
        t, places = cb.thinnest(s, 1.15)
        check("  walls", t >= 1.15, f"thinnest {t:.2f} mm {places[:4] if places else ''}")
        flat, steep = cb.bridges(s)
        check("  printed without support", flat[0][0] <= 9 and not steep, f"widest flat bridge {flat[0][0]} mm; flatter than 45 deg: {steep or 'none'}")
    parts, back = bought(), back_in_place()
    check("box and back plate", overlap(box, back) < 0.01)
    for s, n in ((box, "box"), (back, "back plate")):
        bad = [(m, round(v, 1)) for q, m in parts if not m.startswith("screw") and (v := overlap(s, q)) > 0.05]
        check(f"{n} and {len(parts)} bought parts", not bad, str(bad or "no overlap"))
    bad = [(a[1], b[1], round(v, 1)) for i, a in enumerate(parts) for b in parts[i + 1:] if {a[1], b[1]} != {"main switch", "neck of the main switch"}
           and not (a[1].startswith("solder") and b[1].startswith("screw")) and "screw 3 x 8" not in (a[1], b[1]) and (v := overlap(a[0], b[0])) > 0.05]
    check("bought parts among themselves", not bad, str(bad or "no overlap"))
    d = dict((n, s) for s, n in parts)
    for q, n in fixings():
        if n.startswith("button"):
            near = min((round(q.distance_to(s), 1), m) for s, m in parts)
            check(n, near[0] >= 1.5, f"nearest part of the board {near}")
    check("green plug: room to bend its wires", PLUG[0] - XI0 >= 12, f"{PLUG[0] - XI0:.1f} mm in front of the plug. They come back from the channel")
    check("switch and motor plug", (g := d["main switch"].distance_to(d["motor plug GEAR"])) >= 2.5, f"{g:.1f} mm, both are plastic there")
    check("channel for the wires, below the motor plugs", YI1 - 36.0 >= 10, f"{YI1 - 36.0:.1f} mm")
    check("screws M4 in the cheek", 6 <= L_M4 - T_BACK - SPACER <= 9, f"{L_M4 - T_BACK - SPACER:.1f} mm of thread, the cheek is 10")
    check("link plug under the back plate, for its thin wires", ZI1 - Z_TOP - H_LINK >= 2.5, f"{ZI1 - Z_TOP - H_LINK:.1f} mm")
    check("screw tip behind the nut", 0 <= SCREW_L - ZI1 - T_BACK <= SPACER - 5, f"{SCREW_L - ZI1 - T_BACK:.1f} mm in the gap of {SPACER:g}")


def on_base(lat, az, rod=None):
    import model as m
    import motors as k
    import params as p
    from check_motors import ROOM, WALL
    m.TEETH = False
    turn = bd.Rot(0, 0, -az) * place(p)
    mine = [(turn * s, n) for s, n in [(p17(), "box"), (back_in_place(), "back plate")] + [q for q in bought() if q[1] in ("cable of the mount", "neck of the main switch") + NAMES[1:]] + fixings()]
    base = m.assembly(lat, az, mount=True, rod=rod or p.rod_motor(lat)) + k.assembly(lat, az)
    print(f"lat {lat:g} az {az:g}")
    bad, near = [], (99, "", "")
    size = lambda q: (lambda b: ((b.min.X, b.min.Y, b.min.Z), (b.max.X, b.max.Y, b.max.Z)))(q.bounding_box())
    (lo, hi), base = size(bd.Compound([s for s, _ in mine])), [(q, size(q)) for q, _ in base]
    base = [(q, None) for q, (a, b) in base if all(a[i] < hi[i] + 5 and b[i] > lo[i] - 5 for i in range(3))]      # only what stands near the box
    for s, n in mine:
        for q, _ in base:
            if n.startswith("button") and q.label == "PL-B03 Cheek east":
                continue
            if (v := overlap(s, q)) > 0.02:
                bad.append((n, q.label, round(v, 1)))
            elif n in ("box", "back plate"):
                near = min(near, (round(s.distance_to(q), 1), n, q.label))
    check("overlaps with the base and both motors", not bad, str(bad or "none"))
    check("nearest part of the base", near[0] >= 1.5, str(near))
    a, r = math.radians(lat), math.radians(az)
    top, face, low, rear = -99, -99, 99, 999
    for s, n in mine:
        for v in s.tessellate(0.2, 0.3)[0]:
            x, y = v.X * math.cos(r) - v.Y * math.sin(r), v.X * math.sin(r) + v.Y * math.cos(r)
            dy, dz = y - p.Y_P, v.Z - p.Z_P
            q, h = -dy * math.sin(a) + dz * math.cos(a) - p.S_RA, dy * math.cos(a) + dz * math.sin(a) - p.U_FL
            top, low = max(top, h), min(low, v.Z)
            w, d = math.degrees(math.atan2(x, q)), math.hypot(x, q)
            f = d * math.cos(math.radians(max(abs(w) - 105, 0))) - 78.5
            face = max(face, f)
            if f > 0:
                rear = min(rear, 100.5 - h)
    check("stays below the plane of the mount flange", top <= -2, f"{-top:.1f} mm")
    check("telescope: stands beyond the saddle face", face <= WALL - ROOM, f"{face:.1f} mm, so the tube needs {face + ROOM:.0f} mm from the saddle face. The azimuth motor on the west side: {WALL:g}. Nearest point: {rear:.0f} mm from the middle of the saddle")
    check("above the tripod plane", low >= 2.5, f"{low:.1f} mm")


if __name__ == "__main__":
    if sys.argv[1:2] == ["export"]:
        for s in (p17(), p18()):
            for sub, f, args in (("step", bd.export_step, {}), ("stl", bd.export_stl, dict(tolerance=0.03, angular_tolerance=0.2))):
                os.makedirs(os.path.join(sys.argv[2], sub), exist_ok=True)
                f(s, os.path.join(sys.argv[2], sub, f"{s.label}.{sub}"), **args)
    elif len(sys.argv) > 2:
        on_base(float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]) if len(sys.argv) > 3 else None)
    else:
        alone()
    print("ALL CHECKS PASSED" if OK else "SOMETHING IS WRONG")
    sys.exit(not OK)
