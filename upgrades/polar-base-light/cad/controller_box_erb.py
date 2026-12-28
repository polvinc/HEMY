#!/usr/bin/env python3
"""HEMY Polar Base Light, motor kit for HEMY v2.1: printed box (PL-P17) and back plate (PL-P18) for the FYSETC ERB V2.0 board, on the EAST CHEEK
PL-B03 of the base.

DRAWN AND CALCULATED ONLY, NEVER PRINTED OR TESTED. The board itself is not chosen yet: do the bench test first (../erb/README.md).
Nobody has measured a real board: check the sizes marked [M] and [H] on yours before you print.

    python controller_box_erb.py                    # sizes and checks of the box alone. Writes no file
    python controller_box_erb.py LAT AZ [ROD]       # the box on the base with both motors: overlaps, mount, telescope, tripod
    python controller_box_erb.py export FOLDER      # STEP and STL files as printed

Idea:    both cheeks are the same part, so the east one has the three M4 threads that hold the azimuth motor on the west one. They are free.
         The back plate lies flat on the cheek, above the edge of the plate PL-B02. A small dome in it covers the end of the yoke screw.
         The box hangs on two hooks at its north end and has one screw at its south end: it comes off with the board and all its cables.
         It turns with the base in azimuth, so no cable bends when this axis moves.

Frame:   as printed, outer face down. x along the board, 0 at its USB end; y across it, 0 at the edge of the pin rows; z up from the outer face.
         On the base: x = to the north, y = down, z = toward the cheek. See place().
         South wall (x-): USB-C, and the screw. North wall (x+): the hooks. Bottom wall (y+): the three cables, each in a notch, with a small tie
         behind the wall that keeps it from being pulled out. Top wall: the main switch. The wires run above the low parts of the board.

Board:   [M] read in the maker's own files: parts list with the board drawing, and 3D model "ERB V2.0.step" (github.com/FYSETC/FYSETC-ERB)
         [H] assumption, for the parts that you add: plugs with their wires, switch, USB cable. Measure them"""
import math
import os
import sys

import build123d as bd

import controller_box as cb
from controller_box import at, block, cyl, cyl_x, one, overlap, rounded

# ---------------------------------------------------------------- board
TIE_HEAD = (4.7, 3.5, 5.0)                                     # [H] head of a tie 2.5 wide: along the cable, away from it, up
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
H_LINK = 14.0                                                  # [H] socket strip of 8.5 mm on these pins, with its two soldered wires
H_XH, H_WIRES = 7.0, 15.0                                      # [M] white sockets, [H] motor plug with its bent wires. The highest part of all

# ---------------------------------------------------------------- box
W, STAND = 2.4, 3.5                                            # walls and outer face; air under the board
Z_PCB, Z_TOP = W + STAND, W + STAND + PCB_T
XI0, XI1, YI0, YI1 = -18.0, 93.4, -0.6, 38.3                   # inside
ZI1 = 23.5                                                     # top of the walls = back plate
R_OUT = 5.0
POST, PAD, X_POST, Y_POST = 7.2, 2.6, XI0 + 3.4, 20.2          # tube of the screw, and how much thicker the back plate is there
SCREW_L, HEAD = 25.0, 6.2                                      # M3 x 25, 90 deg countersunk head, DIN 7991, flush with the outer face
NUT_AF, NUT_H, Z_NUT = 5.6, 2.6, ZI1 - 1.1                     # nut M3 in the back plate, its seat
CABLE, SLOT = 5.4, 5.8                                         # thickest cable (the one of the mount is 5.0 at most), notch
LIP_G, LIP_T, LIP_H = 0.3, 1.6, 2.5
Z_SEAT = ZI1 - LIP_H - CABLE                                   # the cables lie on this level
X_CABLE = {"cable of the mount": 14.0, "altitude lead": 26.0, "azimuth lead": 38.0}
IN_BOX = 6.8                                                   # the sheath of the cables ends so far behind the wall
X_SW, Z_SW, SW_D = 24.8, 14.7, 6.3                             # main switch, M6 neck
SW_BODY = (18.0, 13.2, 8.0)                                    # [H] behind the wall with its terminals, along x, along z
USB_W, USB_Z, USB_C = 13.0, (5.0, 13.8), 2.0                   # opening for the end of a USB-C plug, up to 10.5 x 7.5: the green plug stands 5.6 mm from its middle
HOOK_Y, HOOK_W, HOOK = (9.0, 29.0), 9.0, 2.0                   # hooks of the back plate in the north wall: middles, width, how far they go in

# ---------------------------------------------------------------- back plate and its place on the base
T_BACK = 3.0
L_M4, HEAD_M4 = 10.0, 8.2                                      # countersunk screws M4, DIN 7991
Z_BOTTOM, Y_NORTH = 18.7, 2.5                                  # on the base: the box stands above the plate PL-B02 (top at 18.14); its north end
YOKE = (9.2, 16.0, 9.0)                                        # the yoke screw stands so far out of the cheek; hole for its nut (15 across corners, 4 high), then for its tip


def place(params):
    """box frame to base frame"""
    x_out = params.X_OUT + T_BACK + ZI1
    return bd.Plane(origin=(x_out, Y_NORTH - XI1 - W, Z_BOTTOM + YI1 + W), x_dir=(0, 1, 0), z_dir=(-1, 0, 0)).location


def on_cheek(y, z):
    """point of the cheek (Y, Z of the base) in the frame of the box"""
    return y - (Y_NORTH - XI1 - W), Z_BOTTOM + YI1 + W - z


def m4_points():
    import params as p
    return [on_cheek(*q) for q in p.CHEEK_M4]


def cyl_y(d, x, z, y0, y1):
    return at(bd.Rot(90, 0, 0) * bd.Cylinder(d / 2, abs(y1 - y0)), x, (y0 + y1) / 2, z)


def cone(d0, d1, x, y, z0, z1):
    """d0 at z0, d1 at z1"""
    return at(bd.Cone(d0 / 2, d1 / 2, z1 - z0), x, y, (z0 + z1) / 2)


def hook(y, more=0.0):
    """hook in the north wall. Its side toward the cheek slopes 45 deg: no support, and no play. more: play of the slot"""
    a, b, z = XI1 - LIP_G - 0.1, XI1 + HOOK + (9 if more else 0), ZI1 - 6.0
    top = ZI1 - 2.9 + more
    s = bd.Polygon((a, z - more), (b, z - more), (b, top - (b - a)), (a, top), align=None) if not more else bd.Polygon(
        (a, z - more), (XI1 + W + 1, z - more), (XI1 + W + 1, top - (XI1 + W + 1 - a)), (a, top), align=None)
    return along_y(s, y - HOOK_W / 2 - more, y + HOOK_W / 2 + more, 0)


def along_y(sketch, y0, y1, x, z=0.0):
    """sketch in (x, z), extruded from y0 to y1"""
    return bd.extrude(bd.Plane(origin=(x, y0, z), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * sketch, -(y1 - y0))


def p17():
    """PL-P17, as printed: outer face on the bed"""
    b = rounded(XI0 - W, XI1 + W, YI0 - W, YI1 + W, 0, ZI1, R_OUT)
    b -= rounded(XI0, XI1, YI0, YI1, W, ZI1 + 1, R_OUT - W)
    b = b.chamfer(0.8, None, [e for e in b.edges().group_by(bd.Axis.Z)[0]])
    b += cyl(POST, X_POST, Y_POST, W / 2, ZI1 - PAD) + block(XI0 - 1, X_POST, Y_POST - 0.8, Y_POST + 0.8, W / 2, ZI1 - LIP_H - 1)
    for x, y in HOLES:
        b += cyl(6.6, x, y, W / 2, Z_PCB)
        b -= cyl(2.6, x, y, Z_PCB - 4.6, Z_PCB + 1)
    b += block(1.0, 4.4, 5.6, 8.9, W / 2, Z_PCB)                # under the USB end, between its solder tabs: takes the push of the plug
    b += block(XI0 - 1, -8.4, 14.2, 15.8, W / 2, USB_Z[1])      # guides the USB plug past the green socket
    for x in X_CABLE.values():
        b -= block(x - SLOT / 2, x + SLOT / 2, YI1 - 1, YI1 + W + 1, Z_SEAT, ZI1 + 1)
        b -= at(bd.Rot(45, 0, 0) * bd.Box(SLOT, 1.2, 1.2), x, YI1 + W, Z_SEAT)
    b -= cyl_y(SW_D, X_SW, Z_SW, YI0 - W - 1, YI0 + 1)
    h, (z0, z1), c = USB_W / 2, USB_Z, USB_C
    b -= cb.along_x(bd.Polygon((-h, z0), (h, z0), (h, z1 - c), (h - c, z1), (-h + c, z1), (-h, z1 - c), align=None), XI0 - W - 1, XI0 + 1, USB_Y)
    for y in HOOK_Y:
        b -= hook(y, 0.3)
    # air comes in below the heat sink, it leaves through the back plate, above the cheek
    for i in range(6):
        x = 62.0 + 5 * i
        b -= block(x - 1.25, x + 1.25, YI1 - 0.5, YI1 + W + 1, 5, 16)
    for i in range(5):
        y = 9.0 + 5 * i
        b -= block(XI1 - 0.5, XI1 + W + 1, y - 1.25, y + 1.25, 5, 14.5)
    b -= cyl(3.4, X_POST, Y_POST, -1, ZI1 + 1) + cone(HEAD + 0.2, 3.0, X_POST, Y_POST, 0.1, HEAD / 2 - 1.3) + cyl(HEAD + 0.2, X_POST, Y_POST, -1, 0.1)
    # the name, seen from outside with the USB end on the left as on the base (south)
    b -= bd.Pos((XI0 + XI1) / 2, (YI0 + YI1) / 2, 0.6) * bd.Rot(180, 0, 0) * bd.extrude(cb.spaced("HEMY", 13, 2.2), 1.6)
    return one(b, "PL-P17 Controller box ERB", "#c9d3dc")


def back_in_place():
    """PL-P18 on the box: z = ZI1 to ZI1 + T_BACK, lip, hooks and dome toward the box"""
    import params as p
    z0, z1, g, t = ZI1, ZI1 + T_BACK, LIP_G, LIP_G + LIP_T
    b = rounded(XI0 - W, XI1 + W, YI0 - W, YI1 + W, z0, z1, R_OUT)
    b = b.chamfer(0.8, None, [e for e in b.edges().group_by(bd.Axis.Z)[-1]])
    lip = rounded(XI0 + g, XI1 - g, YI0 + g, YI1 - g, z0 - LIP_H, z0 + 0.5, R_OUT - W - g)
    lip -= rounded(XI0 + t, XI1 - t, YI0 + t, YI1 - t, z0 - LIP_H - 1, z0 + 1, 0.6)
    xs = X_CABLE.values()
    lip -= block(min(xs) - 5, max(xs) + 8, YI1 - 3, YI1 + 1, z0 - LIP_H - 1, z0)      # room for the ties of the cables
    lip -= block(X_SW - 8, X_SW + 8, YI0 - 1, YI0 + 3, z0 - LIP_H - 1, z0)            # and for the nut of the switch
    lip -= block(XI0 - 1, XI0 + 3, Y_POST - 1.4, Y_POST + 1.4, z0 - LIP_H - 1, z0 - LIP_H + 0.1)
    b += lip
    for x in xs:                                                # closes the notch above the cable
        b += block(x - SLOT / 2 + 0.25, x + SLOT / 2 - 0.25, YI1 + 0.1, YI1 + W, z0 - LIP_H, z0 + 0.5)
    for y in HOOK_Y:
        b += block(XI1 - t, XI1 - g, y - HOOK_W / 2, y + HOOK_W / 2, z0 - 6, z0 + 0.5) + hook(y)
    b += cyl(POST + 1.6, X_POST, Y_POST, z0 - PAD + 0.1, z0 + 0.5) - block(XI0 - 9, XI0 + g, 0, 40, 0, 99)
    b -= cyl(3.4, X_POST, Y_POST, z0 - 9, z1 + 1) + bd.Pos(X_POST, Y_POST, Z_NUT) * bd.extrude(bd.RegularPolygon(NUT_AF / math.sqrt(3), 6), 9)
    # dome over the end of the yoke screw: first its nut, then its tip
    (out, dn, dt), w, k = YOKE, 1.4, z1 - 4.2
    x, y = on_cheek(p.Y_B, p.Z_B)
    tip, n = z1 - out - 0.6, (dn - dt) / 2
    b += cyl(dn + 2 * w, x, y, k - w, z0 + 0.5) + cone(dt + 2 * w, dn + 2 * w, x, y, k - w - n, k - w) + cyl(dt + 2 * w, x, y, tip - 1.2, k - w - n + 0.1)
    b -= cyl(dn, x, y, k, z1 + 1) + cone(dt, dn, x, y, k - n, k) + cyl(dt, x, y, tip, k - n + 0.1)
    for x, y in m4_points():
        b -= cyl(4.5, x, y, z0 - 9, z1 + 1) + cone(HEAD_M4, 4.0, x, y, z0 + 0.1, z0 + 0.1 + (HEAD_M4 - 4.0) / 2) + cyl(HEAD_M4, x, y, z0 - 9, z0 + 0.1)
    for xa, xb in ((56, 70.5), (73.5, 88)):                     # air, above the top edge of the cheek
        b -= rounded(xa, xb, 2.3, 5.5, z0 - 9, z1 + 1, 1.5)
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
        out.append((cyl(5.6, x, y, zt, zt + 2.2) + cyl(2.5, x, y, zt - 6, zt), "screw 3 x 6"))
    ly, lx, lz = SW_BODY
    out.append((block(X_SW - lx / 2, X_SW + lx / 2, YI0, YI0 + ly, Z_SW - lz / 2, Z_SW + lz / 2), "main switch"))
    out.append((cyl_y(5.9, X_SW, Z_SW, YI0 - W - 6, YI0) + cyl_y(2.8, X_SW, Z_SW, YI0 - W - 14, YI0 - W - 6), "neck of the main switch"))
    out.append((block(XI0 - W - 12, -0.3, USB_Y - 5.25, USB_Y + 5.25, zt + USB_ZC - 3.75, zt + USB_ZC + 3.75), "USB plug"))
    z, w, t, (hl, hw, hh) = Z_SEAT + CABLE / 2, 2.5, 1.0, TIE_HEAD
    for n, x in X_CABLE.items():
        out.append((cyl_y(CABLE - 0.01, x, z, YI1 - IN_BOX, YI1 + W + 15), n))
        ring = cyl_y(CABLE + 2 * t, x, z, YI1 - 0.2 - w, YI1 - 0.2) - cyl_y(CABLE, x, z, YI1 - 9, YI1 + 9)
        out.append((ring + block(x + CABLE / 2 + t - 0.2, x + CABLE / 2 + t + hw, YI1 - 0.2 - hl, YI1 - 0.2, z - hh / 2, z + hh / 2), f"tie of the {n}"))
    return out


def fixings():
    """screws M4 in the cheek, screw M3 with its nut"""
    out, z1 = [], ZI1 + T_BACK
    for i, (x, y) in enumerate(m4_points()):
        out.append((cone(8.0, 4.0, x, y, ZI1 + 0.2, ZI1 + 2.2) + cyl(4, x, y, ZI1 + 2.2, ZI1 + L_M4), f"countersunk screw M4 x {L_M4:g} no {i + 1}"))
    out.append((cone(6.0, 3.0, X_POST, Y_POST, 0.1, 1.6) + cyl(3, X_POST, Y_POST, 1.6, SCREW_L), f"screw M3 x {SCREW_L:g}"))
    out.append((bd.Pos(X_POST, Y_POST, Z_NUT) * bd.extrude(bd.RegularPolygon(5.5 / math.sqrt(3), 6), 2.4) - cyl(3, X_POST, Y_POST, 0, 99), "nut M3"))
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
    bad = [(n, m, round(v, 1)) for q, n in fixings() for s, m in parts + [(box, "box"), (back, "back plate")] if (v := overlap(q, s)) > 0.05]
    check("screws and nut", not bad, str(bad or "no overlap"))
    check("board screws: floor under their holes", Z_PCB - 4.6 >= 1.2, f"{Z_PCB - 4.6:.1f} mm")
    check("green plug: room to bend its wires", PLUG[0] - XI0 >= 8, f"{PLUG[0] - XI0:.1f} mm in front of it. They come over its top, {ZI1 - Z_TOP - PLUG[3]:.1f} mm high")
    check("highest parts below the back plate", ZI1 - Z_TOP - max(H_LINK, H_WIRES) >= 0.5, f"{ZI1 - Z_TOP - max(H_LINK, H_WIRES):.1f} mm")
    check("way of the motor wires, above the white sockets", ZI1 - Z_TOP - H_XH >= 6, f"{ZI1 - Z_TOP - H_XH:.1f} mm high")
    near = lambda n, *m: min((round(d[n].distance_to(d[q]), 1), q) for q in m)
    check("switch and the board below it", (g := near("main switch", "ERB board", "pins and jumpers", "three-pin sockets", "green socket"))[0] >= 0.25, str(g))
    check("switch and back plate with its dome", (g := d["main switch"].distance_to(back)) >= 0.5, f"{g:.1f} mm")
    check("dome above the sockets of the board", (g := back.distance_to(d["three-pin sockets"])) >= 0.5, f"{g:.1f} mm")
    check("screws M4 in the cheek", 6 <= L_M4 - T_BACK <= 9, f"{L_M4 - T_BACK:.1f} mm of thread, the cheek is 10")
    check("screw M3 through its nut", 0 <= SCREW_L - Z_NUT - 2.4 <= ZI1 + T_BACK - Z_NUT - 2.4, f"tip {SCREW_L - Z_NUT - 2.4:.1f} mm behind the nut, {ZI1 + T_BACK - SCREW_L:.1f} inside the back plate")
    # taking the box off: its south end goes away from the cheek, the box rolls on the outer edge of its north wall. Then it goes to the north
    for a, dx, dz in ((1.0, 0, 0), (2.0, 0, 0), (3.0, 0, 0), (3.0, 1.2, -0.2), (3.0, 2.8, -0.2)):
        s = bd.Pos(XI1 + W + dx, 0, ZI1 + dz) * bd.Rot(0, -a, 0) * bd.Pos(-XI1 - W, 0, -ZI1) * box
        check(f"box off its hooks: turned {a:g} deg, moved {dx:g} mm", (v := overlap(s, back)) < 0.3, f"{v:.2f} mm3 in the way")
    s = bd.Pos(0, 0, -0.7) * box                                # straight away from the cheek, without turning: the hooks must hold it
    check("hooks hold the box", (v := overlap(s, back)) > 5, f"{v:.1f} mm3 in the way after 0.7 mm")


def on_base(lat, az, rod=None):
    import model as m
    import motors as k
    import params as p
    from check_motors import ROOM, WALL
    m.TEETH = False
    turn = bd.Rot(0, 0, -az) * place(p)
    mine = [(turn * s, n) for s, n in [(p17(), "box"), (back_in_place(), "back plate")] + [q for q in bought() if q[1] in ("neck of the main switch", *X_CABLE)] + fixings()]
    base = m.assembly(lat, az, mount=True, rod=rod or p.rod_motor(lat)) + k.assembly(lat, az)
    print(f"lat {lat:g} az {az:g}")
    bad, near, still = [], (99, "", ""), (99, "", "")
    size = lambda q: (lambda b: ((b.min.X, b.min.Y, b.min.Z), (b.max.X, b.max.Y, b.max.Z)))(q.bounding_box())
    (lo, hi), base = size(bd.Compound([s for s, _ in mine])), [(q, size(q)) for q, _ in base]
    base = [(q, None) for q, (a, b) in base if all(a[i] < hi[i] + 5 and b[i] > lo[i] - 5 for i in range(3))]      # only what stands near the box
    for s, n in mine:
        for q, _ in base:
            if n.startswith("countersunk") and q.label == "PL-B03 Cheek east":
                continue
            if (v := overlap(s, q)) > 0.02:
                bad.append((n, q.label, round(v, 1)))
            elif n in ("box", "back plate") and q.label != "PL-B03 Cheek east":
                d = (round(s.distance_to(q), 1), n, q.label)
                if q.label.startswith(("PL-B02", "PL-H07 Cone screw M8 E yoke", "PL-H08 Thin nut M8 E yoke", "PL-H44", "PL-H06")):
                    still = min(still, d)
                else:
                    near = min(near, d)
    check("overlaps with the base and both motors", not bad, str(bad or "none"))
    check("nearest part that turns with the box", still[0] >= 0.4, str(still))
    check("nearest other part of the base", near[0] >= 1.5, str(near))
    a, r = math.radians(lat), math.radians(az)
    top, face, low, rear = -99, -99, 99, 999
    for s, n in mine:
        for v in s.tessellate(0.2, 0.3)[0]:
            x, y = v.X * math.cos(r) - v.Y * math.sin(r), v.X * math.sin(r) + v.Y * math.cos(r)
            dy, dz = y - p.Y_P, v.Z - p.Z_P
            q, h = -dy * math.sin(a) + dz * math.cos(a) - p.S_RA, dy * math.cos(a) + dz * math.sin(a) - p.U_FL
            top, low = max(top, h), min(low, v.Z if n in ("box", "back plate") else 99)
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
