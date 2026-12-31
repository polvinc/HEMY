#!/usr/bin/env python3
"""HEMY Polar Base: printed cover (PL-P17) and drawer (PL-P18) for the FYSETC ERB V2.0 board that drives the two motors.

DRAWN AND CALCULATED ONLY, NEVER PRINTED OR TESTED. Do the bench test of the board first (../erb/README.md). Nobody has measured a real board: check the
sizes marked [M] and [H] on yours before you print.

    python electronics_box.py                    # sizes and checks of the box alone. Writes no file
    python electronics_box.py LAT AZ [ROD]       # the box under the base with both motors: overlaps and gaps

Idea:    the box lies under the base, between its four columns, on the riser plate PL-B08. Nothing of it hangs below the top of the tripod.
         The cover stays there: two screws M3 hold it on the riser plate. The drawer carries the board, the switch and the three cables. It slides out to
         the south, under the motors, with its cables, up to 52 deg of latitude: one screw M3 on the west side holds it.
         It does not turn with the base. The leads of the motors bend a little, by 10 mm.

Frame:   as printed for the drawer. x along the board, 0 at its USB end; y across it, 0 at the edge of the pin rows; z up from the riser plate.
         On the base: x = to the north, y = to the west, z = up. See place().
         South wall of the drawer (x-): USB-C, the three cables, the main switch. North wall of the cover (x+): the name.
         A tie in two slots of the floor keeps each cable from being pulled out.

Board:   [M] read in the maker's own files: parts list with the board drawing, and 3D model "ERB V2.0.step" (github.com/FYSETC/FYSETC-ERB)
         [H] assumption, for the parts that you add: plugs with their wires, switch, USB cable. Measure them"""
import math
import os
import sys

import build123d as bd

import box_tools as cb
import params as p
from box_tools import block, cyl, cyl_y, one, overlap, rounded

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
H_LINK = 14.0                                                  # [H] socket strip of 8.5 mm on these pins, with its two soldered wires
H_XH, H_WIRES = 7.0, 15.0                                      # [M] white sockets, [H] motor plug with its bent wires. The highest part of all

# ---------------------------------------------------------------- drawer PL-P18
FLOOR, STAND = 2.0, 3.0                                        # floor; air under the board, for its solder joints
Z_PCB, Z_TOP = FLOOR + STAND, FLOOR + STAND + PCB_T
XI0, XI1, YI0, YI1 = -26.0, 93.4, -0.4, 54.4                   # inside. West of the board (y+) a channel for the motor leads
W_S, W_D = 2.4, 1.6                                            # south wall; the two sides
H_SIDE = 7.0                                                   # height of the sides
CABLE, C_HOLE = 5.4, 5.8                                       # thickest cable (the one of the mount is 5.0 at most), its hole
Z_CAB = FLOOR + 0.1 + C_HOLE / 2                               # the cables lie on the floor
Y_CABLE = {"cable of the mount": 25.0, "altitude lead": 40.5, "azimuth lead": 47.6}
IN_BOX = 8.0                                                   # the sheath of the cables ends so far behind the wall, or further
X_TIE, TIE = XI0 + 5.0, (3.2, 1.7)                             # slots for the ties in the floor: middle, along x, across
SLOT_TIE = ((25.0 - 3.9, 25.0 + 3.9), (40.5 - 3.9, 47.6 + 3.9))      # one tie for the cable of the mount, one round both motor leads
Y_SW, Z_SW, SW_D = 43.8, 14.6, 6.3                             # main switch, M6 neck
SW_BODY = (18.0, 13.2, 8.0)                                    # [H] behind the wall with its terminals, across, high
USB_W, USB_Z, USB_C = 13.0, (Z_TOP + USB_ZC - 4.4, Z_TOP + USB_ZC + 4.4), 2.0     # opening for the end of a USB-C plug, up to 10.5 x 7.5
X_LOCK, Z_LOCK, NUT_AF, NUT_H = -9.0, 9.0, 5.7, 2.0            # the screw M3 that holds the drawer, its nut in a slot open on top
TIP_38 = 12.0                                                  # open slot in the floor: the screw 3/8" of the tripod may stand out of the riser plate a little

# ---------------------------------------------------------------- cover PL-P17
PLAY, W = 0.3, 2.0                                             # between drawer and cover, on each side; walls
ZI1, T_ROOF = 22.2, 1.6                                        # under side of the roof; its thickness
YC0, YC1 = YI0 - W_D - PLAY, YI1 + W_D + PLAY                  # inside of the cover
XC0, W_N = XI0 - W_S, 2.4                                      # its south end; north wall
XC1 = XI1 + PLAY
NORTH = 15.0                                                   # the box stands so far beyond the north edge of the plates: its south end then clears the altitude motor
LAT_OUT, OFF = 52.0, ("PL-P19", "PL-K29", "PL-K30", "PL-K31")   # the drawer slides out under the motors up to this latitude, with the hood and its screws off
LIP, LIP_T = 1.4, 1.6                                          # south of the riser plate the walls go under the drawer and carry it
TAB = (18.0, 15.0, 3.0)                                        # the two feet: along the box, across, and high at their outer edge
NAME = (12.0, 11.0)                                            # the name on the north wall: height of its middle, size

# ---------------------------------------------------------------- its place on the base
X0, Y0 = (YC0 + YC1) / 2, p.Y_N + NORTH - XC1 - W_N            # the cover is in the middle of the base
X_EDGE = p.Y_EAR - Y0 - 0.4                                    # south edge of the riser plate in the frame of the box, less a little
X_TAB = p.B08_M3[0][1] - Y0                                    # its two feet stand on the threads M3 of the riser plate


def place():
    """box frame to the frame of the base"""
    return bd.Plane(origin=(X0, Y0, -p.H_COL), x_dir=(0, 1, 0), z_dir=(0, 0, 1)).location


def x_hex(d, x, z, y0, y1):
    """hexagon along y, two corners up"""
    return bd.extrude(bd.Plane(origin=(x, y0, z), x_dir=(1, 0, 0), z_dir=(0, 1, 0)) * bd.RegularPolygon(d / math.sqrt(3), 6, rotation=30), y1 - y0)


def p18():
    """PL-P18 drawer, as printed: floor on the bed"""
    y0, y1 = YI0 - W_D, YI1 + W_D
    b = block(XC0, XI1, y0, y1, 0, FLOOR) + block(XC0, XI1, y0, YI0, 0, H_SIDE) + block(XC0, XI1, YI1, y1, 0, H_SIDE)
    b += block(XC0, XI0, y0, y1, 0, ZI1 - PLAY)
    b += block(X_LOCK - 4.5, X_LOCK + 4.5, YI1 - 3.9, y1, 0, 14.0)                                # the nut of the lock screw
    b += block(XC0, XI0 + 4.0, y0, YI0, 0, ZI1 - PLAY)
    b = b.chamfer(0.6, None, [e for e in b.edges().filter_by(bd.Axis.Z) if abs(e.center().X - XC0) < 0.01])
    b = b.chamfer(0.4, None, [e for e in b.edges().filter_by(bd.Axis.X) if e.center().Z < 0.01])
    for x, y in HOLES:
        b += cyl(6.6, x, y, FLOOR / 2, Z_PCB)
        b -= cyl(2.5, x, y, -1, Z_PCB + 1)                      # through: a button screw M3 x 6 cuts its own thread, 4.2 long, and ends 0.8 above the riser plate
    b += block(1.0, 4.4, 5.6, 8.9, FLOOR / 2, Z_PCB)            # under the USB end, between its solder tabs: takes the push of the plug
    b += block(XC0 + 1, -8.4, 14.2, 15.8, FLOOR / 2, USB_Z[1])  # guides the USB plug past the green socket
    h, (z0, z1), c = USB_W / 2, USB_Z, USB_C
    b -= cb.along_x(bd.Polygon((-h, z0), (h, z0), (h, z1 - c), (h - c, z1), (-h + c, z1), (-h, z1 - c), align=None), XC0 - 1, XI0 + 1, USB_Y)
    for y in Y_CABLE.values():
        b -= cb.hole_x(C_HOLE, y, Z_CAB, XC0 - 1, XI0 + 1)
    b -= cb.hole_x(SW_D, Y_SW, Z_SW, XC0 - 1, XI0 + 1)
    for pair in SLOT_TIE:
        for y in pair:
            b -= block(X_TIE - TIE[0] / 2, X_TIE + TIE[0] / 2, y - TIE[1] / 2, y + TIE[1] / 2, -1, FLOOR + 1)
    yn = YI1 + W_D - 1.4 - NUT_H                                # nut: 1.4 of plastic on its outer side
    b -= block(X_LOCK - NUT_AF / 2, X_LOCK + NUT_AF / 2, yn, yn + NUT_H, Z_LOCK - NUT_AF / math.sqrt(3) - 0.1, 99)
    b -= cyl_y(3.4, X_LOCK, Z_LOCK, YI1 - 5, y1 + 1)
    x, y = -Y0 - TIP_38 / 2 - 1.0, X0                           # the axis of the tripod
    b -= block(x + 1.0, 200, y - TIP_38 / 2, y + TIP_38 / 2, -1, FLOOR + 0.01)
    return one(b, "PL-P18 Electronics drawer", "#dfe6ec")


def cover_in_place():
    """PL-P17 round the drawer"""
    a0, a1, top = YC0 - W, YC1 + W, ZI1 + T_ROOF
    b = rounded(XC0, XC1 + W_N, a0, a1, 0, top, 3.0) + block(XC0, XC0 + 5, a0, a1, 0, top)
    b = b.chamfer(0.8, None, [e for e in b.edges().group_by(bd.Axis.Z)[-1]])
    b += block(XC0, X_EDGE, a0, a1, -0.15 - LIP_T, 1.0)         # beside the riser plate the walls go lower
    b -= block(XC0 - 1, XC1, YC0, YC1, -0.15, ZI1) + block(XC0 - 1, X_EDGE + 1, YC0 + LIP, YC1 - LIP, -9, 1)
    l, w, h = TAB
    for s, y in ((1, a1), (-1, a0)):                            # the feet: 45 deg slopes, so they print without support, roof on the bed
        o = y + s * (w - 0.3)
        pts = [(y - s * 0.5, 0), (o, 0), (o, h), (y - s * 0.5, h + abs(o - y) + 0.5)]
        foot = bd.Polygon(*pts[::s], align=None)
        b += cb.along_x(foot, X_TAB - l / 2, X_TAB + l / 2)
        yy = X0 + s * p.B08_M3[0][0]
        b -= cyl(3.4, X_TAB, yy, -1, 99) + cyl(6.6, X_TAB, yy, h, 99)
    for i in range(5):                                          # air: out near the heat sink, under PL-B01 and between its openings, where no rain falls in
        x = 9.1 - Y0 + 5 * i
        b -= rounded(x - 1.25, x + 1.25, X0 - 9, X0 + 9, ZI1 - 1, top + 1, 1.2)
    for i in range(4):                                          # in: low in both sides, under PL-B01 too
        x = 18.1 - Y0 + 4.5 * i
        b -= block(x - 1.25, x + 1.25, a0 - 1, a1 + 1, 2.5, 11.0) & (block(-99, 199, a0 - 1, YC0 + 0.1, 0, 99) + block(-99, 199, YC1 - 0.1, a1 + 1, 0, 99))
    b -= cyl_y(3.4, X_LOCK, Z_LOCK, YC1 - 1, a1 + 1)
    b -= bd.extrude(bd.Plane(origin=(XC1 + W_N, X0, NAME[0]), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * cb.spaced("HEMY", NAME[1], 1.8), -0.8)
    return one(b, "PL-P17 Electronics cover", "#c9d3dc")


def p17():
    """PL-P17, as printed: roof on the bed"""
    return one(bd.Pos(0, 0, ZI1 + T_ROOF) * bd.Rot(180, 0, 0) * cover_in_place(), "PL-P17 Electronics cover", "#c9d3dc")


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
        out.append((cyl(5.7, x, y, zt, zt + 1.65) + cyl(2.5, x, y, zt - 6, zt), "screw M3 x 6"))
    lx, ly, lz = SW_BODY
    out.append((block(XI0, XI0 + lx, Y_SW - ly / 2, Y_SW + ly / 2, Z_SW - lz / 2, Z_SW + lz / 2), "main switch"))
    out.append((cb.cyl_x(5.9, Y_SW, Z_SW, XC0 - 6, XI0) + cb.cyl_x(2.8, Y_SW, Z_SW, XC0 - 14, XC0 - 6), "neck of the main switch"))
    out.append((block(XC0 - 12, -0.3, USB_Y - 5.25, USB_Y + 5.25, zt + USB_ZC - 3.75, zt + USB_ZC + 3.75), "USB plug"))
    for n, y in Y_CABLE.items():
        end = XI0 + IN_BOX if n == "cable of the mount" else (MOT["SELECTOR"] if n == "altitude lead" else MOT["GEAR"]) - 6
        out.append((cb.cyl_x(CABLE - 0.01, y, Z_CAB, XC0 - 15, end), n))
    for (a, b), n in zip(SLOT_TIE, ("tie of the cable of the mount", "tie of the motor leads")):
        x0, x1, up = X_TIE - 1.25, X_TIE + 1.25, Z_CAB + CABLE / 2
        out.append((block(x0, x1, a - 0.5, b + 0.5, up, up + 1.0) + block(x0, x1, a - 0.5, a + 0.5, -1.0, up + 1) + block(x0, x1, b - 0.5, b + 0.5, -1.0, up + 1)
                    + block(x0, x1, a - 0.5, b + 0.5, -1.0, 0) + block(x0 - 1.1, x1 + 1.1, a + 1, a + 5.7, -4.5, -1.0), n))
    return out


def fixings():
    """two screws M3 of the cover in the riser plate, the screw of the drawer with its nut"""
    out = []
    for i, s in enumerate((1, -1)):
        y, z = X0 + s * p.B08_M3[0][0], TAB[2]
        out.append((cyl(5.7, X_TAB, y, z, z + 1.65) + cyl(3, X_TAB, y, z - 8, z), f"PL-E08 Button screw M3 x 8 cover {i + 1}"))
    y = YC1 + W
    out.append((cyl_y(5.7, X_LOCK, Z_LOCK, y, y + 1.65) + cyl_y(3, X_LOCK, Z_LOCK, y - 6, y), "PL-E10 Button screw M3 x 6 drawer"))
    yn = YI1 + W_D - 1.4
    out.append((x_hex(5.5, X_LOCK, Z_LOCK, yn - 1.9, yn - 0.1) - cyl_y(3, X_LOCK, Z_LOCK, 0, 99), "PL-E11 Thin nut M3"))
    return out


def assembly(lat=48.0, az=0.0):
    """what is seen from outside, on the base: list of (shape, group), as motors.assembly. The box does not turn"""
    out = []
    for s, n, col in [(cover_in_place(), None, "#c9d3dc"), (p18(), None, "#dfe6ec")] + [(q, n, "#9aa0a6") for q, n in fixings()] + [
            (q, "PL-E02 Main switch", "#9aa0a6") for q, n in bought() if n == "neck of the main switch"]:
        q = place() * s
        q.label, q.color = n or s.label, bd.Color(col)
        out.append((q, "fixed"))
    return out


# ---------------------------------------------------------------- checks
OK = True


def check(name, good, text=""):
    global OK
    OK &= bool(good)
    print(f"  {'ok ' if good else 'BAD'} {name}{': ' if text else ''}{text}")


def alone():
    cover, drawer = cover_in_place(), p18()
    for s in (p17(), drawer):
        b = s.bounding_box().size
        print(f"  {s.label:28s} {b.X:6.1f} x {b.Y:5.1f} x {b.Z:4.1f} mm  {s.volume * cb.PETG:5.1f} g")
        check(s.label, s.is_valid and len(s.solids()) == 1, "one valid solid")
        t, places = cb.thinnest(s, 1.15)
        check("  walls", t >= 1.15, f"thinnest {t:.2f} mm {places[:4] if places else ''}")
        flat, steep = cb.bridges(s)
        check("  printed without support", (not flat or flat[0][0] <= 9) and not steep, f"widest flat bridge {flat[:3]}; flatter than 45 deg: {steep or 'none'}")
    parts = bought()
    check("cover and drawer", (v := overlap(cover, drawer)) < 0.01, f"{v:.2f}")
    for s, n in ((cover, "cover"), (drawer, "drawer")):
        bad = [(m, round(v, 1)) for q, m in parts if not m.startswith("screw") and (v := overlap(s, q)) > 0.05]
        check(f"{n} and {len(parts)} bought parts", not bad, str(bad or "no overlap"))
    bad = [(a[1], b[1], round(v, 1)) for i, a in enumerate(parts) for b in parts[i + 1:] if {a[1], b[1]} != {"main switch", "neck of the main switch"}
           and not (a[1].startswith("solder") and b[1].startswith("screw")) and (v := overlap(a[0], b[0])) > 0.05]
    check("bought parts among themselves", not bad, str(bad or "no overlap"))
    d = dict((n, s) for s, n in parts)
    bad = [(n, m, round(v, 1)) for q, n in fixings() for s, m in parts + [(cover, "cover"), (drawer, "drawer")] if (v := overlap(q, s)) > 0.05]
    check("screws and nuts", not bad, str(bad or "no overlap"))
    check("board screws end above the riser plate", Z_TOP - 6 >= 0.5, f"{Z_TOP - 6:.1f} mm")
    check("green plug: room to bend its wires", PLUG[0] - XI0 >= 8, f"{PLUG[0] - XI0:.1f} mm in front of it")
    check("highest parts below the roof", ZI1 - Z_TOP - max(H_LINK, H_WIRES) >= 0.3, f"{ZI1 - Z_TOP - max(H_LINK, H_WIRES):.1f} mm")
    check("way of the motor wires, above the white sockets", ZI1 - Z_TOP - H_XH >= 6, f"{ZI1 - Z_TOP - H_XH:.1f} mm high")
    near = lambda n, *m: min((round(d[n].distance_to(d[q]), 1), q) for q in m)
    check("switch and what is near it", (g := near("main switch", "ERB board", "green plug", "green socket", "altitude lead", "azimuth lead", "tie of the motor leads"))[0] >= 0.25, str(g))
    check("screw 3/8\" of the tripod: it may stand out of the riser plate by", Z_PCB - 2.6 >= 2.0, f"{Z_PCB - 2.6:.1f} mm, then it meets the solder joints: screw {p.T_B08:g} to {p.T_B08 + 2:g} mm deep")
    lead = MOT["GEAR"] - 6 - XI0
    print(f"     sheath of the motor leads inside the box: {MOT['SELECTOR'] - 6 - XI0:.0f} and {lead:.0f} mm")


def on_base(lat, az, rod=None):
    import hood
    import model as m
    import motors as k
    m.TEETH = m.MARKS = False
    mine = assembly(lat, az)
    base = m.assembly(lat, az, mount=True, rod=rod or p.rod_length(lat)) + k.assembly(lat, az) + hood.assembly(lat, az)
    print(f"lat {lat:g} az {az:g}")
    bad, near = [], []
    for s, _ in mine:
        for q, _ in base:
            if s.label.startswith("PL-E08") and q.label.startswith("PL-B08"):
                continue                                        # its thread
            if (v := overlap(s, q)) > 0.02:
                bad.append((s.label, q.label, round(v, 1)))
            elif s.label.startswith("PL-P1") and not q.label.startswith(("PL-B08", "PL-K28")):
                near.append((round(s.distance_to(q), 1), s.label, q.label))
    check("overlaps with the base and both motors", not bad, str(bad or "none"))
    check("nearest parts", min(near)[0] >= 0.8, str(sorted(near)[:3]))
    # the drawer on its way out to the south, with everything on it, up to 130 mm. The hood is off by then, and the leads of the motors are unplugged
    load = [place() * q for q, n in bought() if not n.startswith("screw")] + [place() * p18()]
    top = max(s.bounding_box().max.Z for s in load)
    low = min((q.bounding_box().min.Z, q.label) for q, g in base if g != "fixed" and not q.label.startswith(OFF) and q.bounding_box().min.Y < Y0 + XC0 + 20)
    check(f"way out of the drawer, under the motors, up to {LAT_OUT:g} deg", low[0] - top >= 0.8 or lat > LAT_OUT, f"{low[0] - top:.1f} mm under {low[1]}" + ("" if lat <= LAT_OUT else ". Turn the altitude down first"))
    under = min(s.bounding_box().min.Z for s in load + [q for q, _ in mine])
    check("above the top of the tripod, ties included", under - p.Z_HEAD >= 3, f"{under - p.Z_HEAD:.1f} mm")


if __name__ == "__main__":
    if len(sys.argv) > 2:
        on_base(float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]) if len(sys.argv) > 3 else None)
    else:
        alone()
    print("ALL CHECKS PASSED" if OK else "SOMETHING IS WRONG")
    sys.exit(not OK)
