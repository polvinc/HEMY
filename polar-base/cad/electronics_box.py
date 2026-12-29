#!/usr/bin/env python3
"""HEMY Polar Base: printed box (PL-P17) and lid (PL-P18) for the FYSETC ERB V2.0 board that drives the two motors.

DRAWN AND CALCULATED ONLY, NEVER PRINTED OR TESTED. Do the bench test of the board first (../erb/README.md). Nobody has measured a real board: check the
sizes marked [M] and [H] on yours before you print.

    python electronics_box.py                    # sizes and checks of the box alone. Writes no file
    python electronics_box.py LAT AZ [ROD]       # the box on the base with both motors: overlaps and gaps. check_motors.py gives the room for the telescope

Idea:    the box lies under the two motors, in front of the tripod head. There it stands inside the circle that the saddle sweeps, so no telescope can reach it.
         Its west wall is screwed on the motor plate PL-B07 with two screws M4: two screws and three plugs, and it comes off with everything inside.
         It turns with the base in azimuth. Only the lead of the altitude motor bends, and very little.

Frame:   as printed, outer face down. x along the board, 0 at its USB end; y across it, 0 at the edge of the pin rows; z up from the outer face.
         On the base: x = to the west, y = to the south, z = up. See place().
         East wall (x-): USB-C, and the screw of the lid. West wall (x+): the two screws M4, and the hooks of the lid. South wall (y+): the three cables,
         each in a notch, with a small tie behind the wall that keeps it from being pulled out, the main switch and the name. North wall: plain, it faces the tripod.

Board:   [M] read in the maker's own files: parts list with the board drawing, and 3D model "ERB V2.0.step" (github.com/FYSETC/FYSETC-ERB)
         [H] assumption, for the parts that you add: plugs with their wires, switch, USB cable. Measure them"""
import math
import os
import sys

import build123d as bd

import box_tools as cb
from box_tools import at, block, cyl, cyl_y, one, overlap, rounded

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
W_WEST = 6.0                                                   # the wall that carries the box
Z_PCB, Z_TOP = W + STAND, W + STAND + PCB_T
XI0, XI1, YI0, YI1 = -18.0, 93.4, -0.6, 38.3                   # inside
ZI1 = 25.0                                                     # top of the walls = lid
R_OUT = 5.0
POST, PAD, X_POST, Y_POST = 7.2, 2.6, XI0 + 3.4, 20.2          # tube of the screw of the lid, and how much thicker the lid is there
SCREW_L, HEAD, SINK_M3 = 25.0, 6.2, 1.6                        # M3 x 25, 90 deg countersunk head, DIN 7991, so far inside the outer face
NUT_AF, NUT_H, Z_NUT = 5.6, 2.6, ZI1 - 1.1                     # nut M3 in the lid, its seat
CABLE, SLOT = 5.4, 5.8                                         # thickest cable (the one of the mount is 5.0 at most), notch
LIP_G, LIP_T, LIP_H = 0.3, 1.6, 2.5
Z_SEAT = ZI1 - LIP_H - CABLE                                   # the cables lie on this level
X_CABLE = {"cable of the mount": 2.0, "altitude lead": 38.0, "azimuth lead": 49.0}      # each beside its plug
IN_BOX = 6.8                                                   # the sheath of the cables ends so far behind the wall
X_SW, Z_SW, SW_D = 24.9, 19.7, 6.3                             # main switch, M6 neck
SW_BODY = (18.0, 13.2, 8.0)                                    # [H] behind the wall with its terminals, along x, along z
USB_W, USB_Z, USB_C = 13.0, (5.0, 13.8), 2.0                   # opening for the end of a USB-C plug, up to 10.5 x 7.5: the green plug stands 5.6 mm from its middle
HOOK_Y, HOOK_W, HOOK = (12.0, 26.0), 9.0, 2.0                  # hooks of the lid in the west wall: middles, width, how far they go in
T_LID = 3.0
NAME = (76.5, 13.0, 10.0)                                      # the name on the south wall: middle along x, middle in z, size

# ---------------------------------------------------------------- its place on the base
L_M4, M4_Y, M4_Z, NUT4 = 10.0, (5.0, 33.0), 15.0, (7.2, 3.4)   # two screws M4 through PL-B07 into nuts M4 (7 across flats) in the west wall
Z_BOTTOM, Y_MID = -41.0, -93.0                                 # the box hangs below the motors: its lid is 3 mm below the lowest corner of the altitude motor at 60.5 deg


def place():
    """box frame to the frame of the azimuth plate"""
    import motors as k
    return bd.Plane(origin=(k.X_FACE + XI1 + W_WEST, Y_MID + (YI0 + YI1) / 2, Z_BOTTOM), x_dir=(-1, 0, 0), z_dir=(0, 0, 1)).location


def cone(d0, d1, x, y, z0, z1):
    """d0 at z0, d1 at z1"""
    return at(bd.Cone(d0 / 2, d1 / 2, z1 - z0), x, y, (z0 + z1) / 2)


def along_y(sketch, y0, y1, x, z=0.0):
    """sketch in (x, z), extruded from y0 to y1"""
    return bd.extrude(bd.Plane(origin=(x, y0, z), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * sketch, -(y1 - y0))


def hook(y, more=0.0):
    """hook in the west wall. Its upper side slopes 45 deg: no support, and no play. more: play of the slot"""
    a, b, z = XI1 - LIP_G - 0.1, XI1 + HOOK + more, ZI1 - 6.0
    top = ZI1 - 2.9 + more
    s = bd.Polygon((a, z - more), (b, z - more), (b, top - (b - a)), (a, top), align=None)
    return along_y(s, y - HOOK_W / 2 - more, y + HOOK_W / 2 + more, 0)


def p17():
    """PL-P17, as printed: outer face on the bed"""
    b = rounded(XI0 - W, XI1 + W_WEST, YI0 - W, YI1 + W, 0, ZI1, R_OUT)
    b += block(XI1 + W_WEST - 6, XI1 + W_WEST, YI0 - W, YI1 + W, 0, ZI1)                    # square corners against the motor plate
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
    b -= cyl_y(SW_D, X_SW, Z_SW, YI1 - 1, YI1 + W + 1)
    h, (z0, z1), c = USB_W / 2, USB_Z, USB_C
    b -= cb.along_x(bd.Polygon((-h, z0), (h, z0), (h, z1 - c), (h - c, z1), (-h + c, z1), (-h, z1 - c), align=None), XI0 - W - 1, XI0 + 1, USB_Y)
    for y in HOOK_Y:
        b -= hook(y, 0.3)
    for y in M4_Y:                                              # screws of the box: hole, and the nut from inside, a flat on top
        b -= cb.hole_x(4.4, y, M4_Z, XI1 - 1, XI1 + W_WEST + 1)
        b -= cb.along_x(bd.RegularPolygon(NUT4[0] / math.sqrt(3), 6), XI1 - 1, XI1 + NUT4[1], y, M4_Z)
    # air: in below the heat sink through the north wall, out through the lid
    for i in range(6):
        x = 62.0 + 5 * i
        b -= block(x - 1.25, x + 1.25, YI0 - W - 1, YI0 + 0.5, 5, 16)
    b -= cyl(3.4, X_POST, Y_POST, -1, ZI1 + 1) + cone(HEAD + 0.2, 3.0, X_POST, Y_POST, SINK_M3 + 0.1, SINK_M3 + HEAD / 2 - 1.3) + cyl(HEAD + 0.2, X_POST, Y_POST, -1, SINK_M3 + 0.1)
    # the name, read from the south
    b -= bd.extrude(bd.Plane(origin=(NAME[0], YI1 + W, NAME[1]), x_dir=(-1, 0, 0), z_dir=(0, 1, 0)) * cb.spaced("HEMY", NAME[2], 1.8), -0.8)
    return one(b, "PL-P17 Electronics box", "#c9d3dc")


def lid_in_place():
    """PL-P18 on the box: z = ZI1 to ZI1 + T_LID, lip and hooks toward the box"""
    z0, z1, g, t = ZI1, ZI1 + T_LID, LIP_G, LIP_G + LIP_T
    b = rounded(XI0 - W, XI1 + W_WEST, YI0 - W, YI1 + W, z0, z1, R_OUT) + block(XI1 + W_WEST - 6, XI1 + W_WEST, YI0 - W, YI1 + W, z0, z1)
    b = b.chamfer(0.8, None, [e for e in b.edges().group_by(bd.Axis.Z)[-1]])
    lip = rounded(XI0 + g, XI1 - g, YI0 + g, YI1 - g, z0 - LIP_H, z0 + 0.5, R_OUT - W - g)
    lip -= rounded(XI0 + t, XI1 - t, YI0 + t, YI1 - t, z0 - LIP_H - 1, z0 + 1, 0.6)
    xs = X_CABLE.values()
    lip -= block(min(xs) - 5, max(xs) + 8, YI1 - 3, YI1 + 1, z0 - LIP_H - 1, z0)      # room for the ties of the cables
    lip -= block(X_SW - 10, X_SW + 10, YI1 - 3, YI1 + 1, z0 - LIP_H - 1, z0)          # and for the switch
    lip -= block(XI0 - 1, XI0 + 3, Y_POST - 1.4, Y_POST + 1.4, z0 - LIP_H - 1, z0 - LIP_H + 0.1)
    b += lip
    for x in xs:                                                # closes the notch above the cable
        b += block(x - SLOT / 2 + 0.25, x + SLOT / 2 - 0.25, YI1 + 0.1, YI1 + W, z0 - LIP_H, z0 + 0.5)
    for y in HOOK_Y:
        b += block(XI1 - t, XI1 - g, y - HOOK_W / 2, y + HOOK_W / 2, z0 - 6, z0 + 0.5) + hook(y)
    b += cyl(POST + 1.6, X_POST, Y_POST, z0 - PAD + 0.1, z0 + 0.5) - block(XI0 - 9, XI0 + g, 0, 40, 0, 99)
    b -= cyl(3.4, X_POST, Y_POST, z0 - 9, z1 + 1) + bd.Pos(X_POST, Y_POST, Z_NUT) * bd.extrude(bd.RegularPolygon(NUT_AF / math.sqrt(3), 6), 9)
    for i in range(6):                                          # air, above the heat sink
        x = 62.0 + 5 * i
        b -= rounded(x - 1.25, x + 1.25, 11, 28, z0 - 9, z1 + 1, 1.2)
    return one(b, "PL-P18 Electronics lid", "#dfe6ec")


def p18():
    """PL-P18, as printed: its flat upper face on the bed"""
    return one(bd.Pos(0, 0, ZI1 + T_LID) * bd.Rot(180, 0, 0) * lid_in_place(), "PL-P18 Electronics lid", "#dfe6ec")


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
    out.append((block(X_SW - lx / 2, X_SW + lx / 2, YI1 - ly, YI1, Z_SW - lz / 2, Z_SW + lz / 2), "main switch"))
    out.append((cyl_y(5.9, X_SW, Z_SW, YI1, YI1 + W + 6) + cyl_y(2.8, X_SW, Z_SW, YI1 + W + 6, YI1 + W + 14), "neck of the main switch"))
    out.append((block(XI0 - W - 12, -0.3, USB_Y - 5.25, USB_Y + 5.25, zt + USB_ZC - 3.75, zt + USB_ZC + 3.75), "USB plug"))
    z, w, t, (hl, hw, hh) = Z_SEAT + CABLE / 2, 2.5, 1.0, TIE_HEAD
    for n, x in X_CABLE.items():
        out.append((cyl_y(CABLE - 0.01, x, z, YI1 - IN_BOX, YI1 + W + 15), n))
        ring = cyl_y(CABLE + 2 * t, x, z, YI1 - 0.2 - w, YI1 - 0.2) - cyl_y(CABLE, x, z, YI1 - 9, YI1 + 9)
        out.append((ring + block(x + CABLE / 2 + t - 0.2, x + CABLE / 2 + t + hw, YI1 - 0.2 - hl, YI1 - 0.2, z - hh / 2, z + hh / 2), f"tie of the {n}"))
    return out


def fixings():
    """two screws M4 through the motor plate with their nuts, screw M3 with its nut"""
    import motors as k
    out, x = [], XI1 + W_WEST + k.T_B07
    for i, y in enumerate(M4_Y):
        out.append((cb.cyl_x(4, y, M4_Z, x - L_M4, x) + cb.cyl_x(7.6, y, M4_Z, x, x + 2.2), f"PL-E08 Button screw M4 x {L_M4:g} no {i + 1}"))
        out.append((cb.along_x(bd.RegularPolygon(7 / math.sqrt(3), 6) - bd.Circle(2.0), XI1 + 0.1, XI1 + 3.3, y, M4_Z), f"PL-E09 Nut M4 no {i + 1}"))
    out.append((cone(6.0, 3.0, X_POST, Y_POST, SINK_M3 + 0.1, SINK_M3 + 1.6) + cyl(3, X_POST, Y_POST, SINK_M3 + 1.6, SINK_M3 + SCREW_L), f"PL-E10 Countersunk screw M3 x {SCREW_L:g}"))
    out.append((bd.Pos(X_POST, Y_POST, Z_NUT) * bd.extrude(bd.RegularPolygon(5.5 / math.sqrt(3), 6), 2.4) - cyl(3, X_POST, Y_POST, 0, 99), "PL-E11 Nut M3"))
    return out


def assembly(lat=48.0, az=0.0):
    """what is seen from outside, on the base: list of (shape, group), as motors.assembly"""
    out, turn = [], bd.Rot(0, 0, -az) * place()
    for s, n, col in [(p17(), None, "#c9d3dc"), (lid_in_place(), None, "#dfe6ec")] + [(q, n, "#9aa0a6") for q, n in fixings()] + [
            (q, "PL-E02 Main switch", "#9aa0a6") for q, n in bought() if n == "neck of the main switch"]:
        q = turn * s
        q.label, q.color = n or s.label, bd.Color(col)
        out.append((q, "az"))
    return out


# ---------------------------------------------------------------- checks
OK = True


def check(name, good, text=""):
    global OK
    OK &= bool(good)
    print(f"  {'ok ' if good else 'BAD'} {name}{': ' if text else ''}{text}")


def alone():
    import motors as k
    box, lid = p17(), p18()
    for s in (box, lid):
        b = s.bounding_box().size
        print(f"  {s.label:28s} {b.X:6.1f} x {b.Y:5.1f} x {b.Z:4.1f} mm  {s.volume * cb.PETG:5.1f} g")
        check(s.label, s.is_valid and len(s.solids()) == 1, "one valid solid")
        t, places = cb.thinnest(s, 1.15)
        check("  walls", t >= 1.15, f"thinnest {t:.2f} mm {places[:4] if places else ''}")
        flat, steep = cb.bridges(s)
        check("  printed without support", flat[0][0] <= 9 and not steep, f"widest flat bridge {flat[0][0]} mm; flatter than 45 deg: {steep or 'none'}")
    parts, lid = bought(), lid_in_place()
    check("box and lid", overlap(box, lid) < 0.01)
    for s, n in ((box, "box"), (lid, "lid")):
        bad = [(m, round(v, 1)) for q, m in parts if not m.startswith("screw") and (v := overlap(s, q)) > 0.05]
        check(f"{n} and {len(parts)} bought parts", not bad, str(bad or "no overlap"))
    bad = [(a[1], b[1], round(v, 1)) for i, a in enumerate(parts) for b in parts[i + 1:] if {a[1], b[1]} != {"main switch", "neck of the main switch"}
           and not (a[1].startswith("solder") and b[1].startswith("screw")) and (v := overlap(a[0], b[0])) > 0.05]
    check("bought parts among themselves", not bad, str(bad or "no overlap"))
    d = dict((n, s) for s, n in parts)
    bad = [(n, m, round(v, 1)) for q, n in fixings() for s, m in parts + [(box, "box"), (lid, "lid")] if (v := overlap(q, s)) > 0.05]
    check("screws and nuts", not bad, str(bad or "no overlap"))
    check("board screws: floor under their holes", Z_PCB - 4.6 >= 1.2, f"{Z_PCB - 4.6:.1f} mm")
    check("green plug: room to bend its wires", PLUG[0] - XI0 >= 8, f"{PLUG[0] - XI0:.1f} mm in front of it. They come over its top, {ZI1 - Z_TOP - PLUG[3]:.1f} mm high")
    check("highest parts below the lid", ZI1 - Z_TOP - max(H_LINK, H_WIRES) >= 0.5, f"{ZI1 - Z_TOP - max(H_LINK, H_WIRES):.1f} mm")
    check("way of the motor wires, above the white sockets", ZI1 - Z_TOP - H_XH >= 6, f"{ZI1 - Z_TOP - H_XH:.1f} mm high")
    near = lambda n, *m: min((round(d[n].distance_to(d[q]), 1), q) for q in m)
    check("switch and what is near it", (g := near("main switch", "ERB board", "three capacitors", "three-pin sockets", "motor plug SELECTOR", "azimuth lead", "tie of the azimuth lead"))[0] >= 0.25, str(g))
    check("switch and lid", (g := d["main switch"].distance_to(lid)) >= 0.4, f"{g:.1f} mm")
    check("screws M4: through their nuts, and nothing inside the box", -0.1 <= (r := W_WEST + k.T_B07 - L_M4) <= 0.3, f"tip {-r:.1f} mm inside the box")
    check("... and clear of the board", (g := min(q.distance_to(d["ERB board"]) for q, n in fixings() if "M4 x" in n)) >= 1, f"{g:.1f} mm")
    check("screw M3 through its nut", 0 <= SINK_M3 + SCREW_L - Z_NUT - 2.4 <= ZI1 + T_LID - Z_NUT - 2.4, f"tip {SINK_M3 + SCREW_L - Z_NUT - 2.4:.1f} mm behind the nut, {ZI1 + T_LID - SINK_M3 - SCREW_L:.1f} inside the lid")
    # taking the lid off: its east end goes up, the lid rolls on the upper edge of the west wall. Then it goes to the east
    for a, dx, dz in ((1.0, 0, 0), (2.0, 0, 0), (3.0, 0, 0), (3.0, 1.2, -0.2), (3.0, 2.8, -0.2)):
        s = bd.Pos(XI1 + W_WEST - dx, 0, ZI1 - dz) * bd.Rot(0, a, 0) * bd.Pos(-XI1 - W_WEST, 0, -ZI1) * lid
        check(f"lid off its hooks: turned {a:g} deg, moved {dx:g} mm", (v := overlap(s, box)) < 0.3, f"{v:.2f} mm3 in the way")
    check("hooks hold the lid", (v := overlap(bd.Pos(0, 0, 0.7) * lid, box)) > 5, f"{v:.1f} mm3 in the way after 0.7 mm")
    q = place()
    pts = [(q * bd.Pos(XI1, y, M4_Z)).position for y in M4_Y]
    check("holes of the motor plate PL-B07", all(math.dist((a.Y, a.Z), b) < 0.02 for a, b in zip(sorted(pts, key=lambda v: -v.Y), k.BOX_M4)), str([(round(a.Y, 2), round(a.Z, 2)) for a in pts]))


def on_base(lat, az, rod=None):
    import model as m
    import motors as k
    import params as p
    m.TEETH = False
    mine = assembly(lat, az)
    base = m.assembly(lat, az, mount=True, rod=rod or p.rod_length(lat)) + k.assembly(lat, az)
    print(f"lat {lat:g} az {az:g}")
    bad, near = [], []
    for s, _ in mine:
        for q, _ in base:
            if s.label.startswith("PL-E08") and q.label.startswith("PL-B07"):
                continue
            if (v := overlap(s, q)) > 0.02:
                bad.append((s.label, q.label, round(v, 1)))
            elif s.label.startswith("PL-P1") and not q.label.startswith("PL-B07"):
                near.append((round(s.distance_to(q), 1), s.label, q.label))
    check("overlaps with the base and both motors", not bad, str(bad or "none"))
    check("nearest parts", min(near)[0] >= 1.5, str(sorted(near)[:3]))
    low = min(math.hypot(v.X, v.Y) for s, _ in mine for v in s.tessellate(0.2, 0.3)[0] if v.Z < 0)
    check("room for the head of the tripod", low >= 68, f"radius {low:.1f} mm")


if __name__ == "__main__":
    if len(sys.argv) > 2:
        on_base(float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]) if len(sys.argv) > 3 else None)
    else:
        alone()
    print("ALL CHECKS PASSED" if OK else "SOMETHING IS WRONG")
    sys.exit(not OK)
