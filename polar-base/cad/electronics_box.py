#!/usr/bin/env python3
"""HEMY Polar Base: printed box (PL-P18) and its cover (PL-P17) for the FYSETC ERB V2.0 board that drives the two motors.

DRAWN AND CALCULATED ONLY, NEVER PRINTED OR TESTED. Do the bench test of the board first (../erb/README.md). Nobody has measured a real board: check the
sizes marked [M] and [H] on yours before you print.

    python electronics_box.py                    # sizes and checks of the box alone. Writes no file
    python electronics_box.py LAT AZ [ROD]       # the box on the base with both motors: overlaps and gaps

Idea:    the box stands on the outer face of the east cheek and turns with the base, so the leads of the motors never bend in azimuth. Two screws M4 x 16 through
         its ears and two spacers of 8 mm go into the two threads M4 of the cheek that the hood leaves free. Nothing of it hangs below the top of the tripod.
         The cover comes off to the east with one screw M3, without touching the base: two hooks hold its north end.
         On top of the box, a tower carries the sensor that sees the flag of the altitude (sensors.py).

Frame:   as printed for the box: its back on the bed. x along the board, 0 at its USB end; y across it, 0 at the edge of the pin rows; z from the back.
         On the base: x = to the north, y = up, z = to the east. See place().
         South wall (x-): USB-C, the three cables, the main switch. In front of this wall the back is longer: two cable ties hold the cables there.
         Air: in through the slots of the lower wall, out through the slots of the back, high up, where the cheek covers them. The two leads of the sensors come in there too.

Board:   [M] read in the maker's own files: parts list with the board drawing, and 3D model "ERB V2.0.step" (github.com/FYSETC/FYSETC-ERB)
         [H] assumption, for the parts that you add: plugs with their wires, switch, USB cable. Measure them"""
import math
import os
import sys

import build123d as bd

import box_tools as cb
import params as p
import sensors as q_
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

# ---------------------------------------------------------------- box PL-P18
FLOOR, STAND = 2.0, 3.0                                        # back; air under the board, for its solder joints
Z_PCB, Z_TOP = FLOOR + STAND, FLOOR + STAND + PCB_T
XI0, XI1, YI0, YI1 = -26.0, 93.4, -0.4, 42.0                   # inside. Above the board (y+) a channel for the wires of the motors
W_S, W_N, W_D = 2.4, 2.2, 2.0                                  # south wall, north wall, the two others
CABLE, C_HOLE = 5.4, 5.8                                       # thickest cable (the one of the mount is 5.0 at most), its hole
Z_CAB = FLOOR + 0.1 + C_HOLE / 2                               # the cables lie on the back
Y_CABLE = {"cable of the mount": 23.5, "altitude lead": 30.6, "azimuth lead": 37.7}
IN_BOX = 8.0                                                   # the sheath of the cables ends so far behind the wall: single wires from there
X_END = -42.0                                                  # end of the longer back
TIE = (3.2, 1.7)                                               # slots for the ties: along x, across
TIES = ((-33.5, 23.5 - 3.9, 23.5 + 3.9), (-38.5, 30.6 - 3.9, 37.7 + 3.9))      # one for the cable of the mount, one round both motor leads: x, y, y
Y_SW, Z_SW, SW_D = 37.0, 14.8, 6.3                             # main switch, M6 neck
SW_BODY = (18.0, 8.0, 13.2)                                    # [H] behind the wall with its terminals, along y, along z
USB_W, USB_Z, USB_C = 13.0, (Z_TOP + USB_ZC - 4.4, Z_TOP + USB_ZC + 4.4), 2.0     # opening for the end of a USB-C plug, up to 10.5 x 7.5
POST = (-25.9, -19.5, 14.2, 20.4)                              # post of the cover screw: x, x, y, y
SCREW = (-22.7, 17.3)                                          # this screw, M3 x 8: it cuts its own thread in the post

# ---------------------------------------------------------------- cover PL-P17
ZI1, T_ROOF, PLAY = 22.2, 1.8, 0.3                             # inside of the cover, its thickness, play between its rim and the box
RIM, H_RIM = 1.4, 3.0                                          # rim inside the walls
HOOKS, W_HOOK = (8.0, 34.0), 7.0                               # two hooks in the north wall: middle along y, width
NAME = (17.0, 1.8)                                             # the name on it: size, gap between the letters

# ---------------------------------------------------------------- ears, tower, place on the base
L_SPACER, T_EAR, D_EAR = 8.0, 3.0, 12.0                        # spacer PL-K34, thickness of the ears, width round a screw
X0 = p.X_OUT + L_SPACER                                        # back of the box on the base
Y0, Z0 = -83.7, -7.8                                           # zero of the board on the base: Y, Z
EARS = tuple((y - Y0, z - Z0) for y, z in p.CHEEK_M4[:2])      # the two screws
X_TOW = p.Y_P - q_.R_TIP - q_.FORK["h"] - q_.PCB["t"] - Y0     # the tower: face behind the sensor board
T_TOW, Z_TOW = 4.2, q_.X_SENS - q_.FORK["z"] - X0              # its thickness; edge of the sensor board above the back of the box
Y_TOW = p.Z_P + 14.6 - Z0                                      # its top


def place():
    """box frame to the frame of the base"""
    return bd.Plane(origin=(X0, Y0, Z0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)).location


XO0, XO1, YO0, YO1 = XI0 - W_S, XI1 + W_N, YI0 - W_D, YI1 + W_D    # outside


def p18():
    """PL-P18 box, as printed: back on the bed"""
    b = rounded(XO0, XO1, YO0, YO1, 0, ZI1, 2.0) - block(XI0, XI1, YI0, YI1, FLOOR, 99)
    b += rounded(X_END, XO0 + 5, 17.4, YO1, 0, FLOOR, 2.0)                                        # the longer back, for the ties
    b += block(*POST, FLOOR / 2, ZI1)
    # ears and tower: one flat piece, as thick as an ear, along the upper wall
    (xa, ya), (xb, yb) = EARS
    h, x1 = D_EAR / 2, X_TOW
    ear = bd.Polygon((xb - h - 6, YO1 - 2), (xb - h, yb + 1), (xb - h + 4, yb + h), (xb + 2, yb + h), (xa - 4, ya + h), (x1, ya + h), (x1, YO1 - 2), align=None)
    b += bd.extrude(ear, T_EAR, dir=(0, 0, 1))
    b += block(x1 - T_TOW, x1, YO1 - 2, Y_TOW, 0, Z_TOW + q_.PCB["z"] + 0.6)
    for x, y in EARS:
        b -= cyl(4.5, x, y, -1, 99)
    for y, z in q_.HOLES:                                       # two screws M2 x 5 of the sensor board
        b -= cb.cyl_x(1.7, p.Z_P - y - Z0, Z_TOW + z, x1 - T_TOW - 1, x1 + 1)
    for x, y in HOLES:
        b += cyl(6.6, x, y, FLOOR / 2, Z_PCB)
        b -= cyl(2.5, x, y, -1, Z_PCB + 1)                      # through: a button screw M3 x 6 cuts its own thread, 4.2 long, and ends inside
    b += block(1.0, 4.4, 5.6, 8.9, FLOOR / 2, Z_PCB)            # under the USB end, between its solder tabs: takes the push of the plug
    h, (z0, z1), c = USB_W / 2, USB_Z, USB_C
    b -= cb.along_x(bd.Polygon((-h, z0), (h, z0), (h, z1 - c), (h - c, z1), (-h + c, z1), (-h, z1 - c), align=None), XO0 - 1, XI0 + 1, USB_Y)
    for y in Y_CABLE.values():
        b -= cb.hole_x(C_HOLE, y, Z_CAB, XO0 - 1, XI0 + 1)
    b -= cb.hole_x(SW_D, Y_SW, Z_SW, XO0 - 1, XI0 + 1)
    for x, *pair in TIES:
        for y in pair:
            b -= block(x - TIE[0] / 2, x + TIE[0] / 2, y - TIE[1] / 2, y + TIE[1] / 2, -1, FLOOR + 1)
    for i in range(6):                                          # air, in: lower wall, beside the heat sink
        b -= block(58.5 + 5.5 * i, 61.0 + 5.5 * i, YO0 - 1, YI0 + 0.1, 9.0, 19.0)
    for x in VENTS:                                             # air, out, and the leads of the sensors: back, above the board
        b -= rounded(x - 5, x + 5, 38.2, 41.6, -1, FLOOR + 1, 1.5)
    for y in HOOKS:
        b -= block(XI1 - 1, XO1 + 1, y - W_HOOK / 2 - 0.3, y + W_HOOK / 2 + 0.3, ZI1 - 3.6, ZI1 - 1.3)
    b -= cyl(2.5, *SCREW, ZI1 - 8, ZI1 + 1)
    return one(b, "PL-P18 Electronics box", "#dfe6ec")


VENTS = (10.0, 24.0, 38.0, 52.0, 66.0, 80.0)


def cover_in_place():
    """PL-P17 on the box"""
    b = rounded(XO0, XO1, YO0, YO1, ZI1, ZI1 + T_ROOF, 2.0)
    b = b.chamfer(0.6, None, [e for e in b.edges().group_by(bd.Axis.Z)[-1]])
    x1, y0, y1, z = XI1 - PLAY, YI0 + PLAY, YI1 - PLAY, ZI1 - H_RIM
    b += block(XI0 + PLAY, x1, y0, y0 + RIM, z, ZI1 + 0.1) - block(-27, -1, -1, 2, 0, 99)         # the rim: lower side, clear of the USB plug
    b += block(0, x1, y1 - RIM, y1, z, ZI1 + 0.1)                                                 # upper side, clear of the switch
    b += block(x1 - RIM, x1, y0, y1, z, ZI1 + 0.1)                                                # north side, with its hooks
    for y in HOOKS:
        b += bd.extrude(bd.Plane(origin=(0, y - W_HOOK / 2, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * bd.Polygon(
            (x1 - 0.1, ZI1 - 3.0), (x1 + 1.2, ZI1 - 3.0), (x1 + 1.2, ZI1 - 2.6), (x1 - 0.1, ZI1 - 1.3), align=None), -W_HOOK)
    b -= cyl(3.4, *SCREW, 0, 99)
    b -= bd.extrude(bd.Plane(origin=((XI0 + XI1) / 2, (YI0 + YI1) / 2, ZI1 + T_ROOF), x_dir=(1, 0, 0), z_dir=(0, 0, 1)) * cb.spaced("HEMY", *NAME), -0.6)
    return one(b, "PL-P17 Electronics cover", "#c9d3dc")


def p17():
    """PL-P17, as printed: outer face on the bed"""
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
    out.append((cb.cyl_x(5.9, Y_SW, Z_SW, XO0 - 6, XI0) + cb.cyl_x(2.8, Y_SW, Z_SW, XO0 - 14, XO0 - 6), "neck of the main switch"))
    out.append((block(XO0 - 12, -0.3, USB_Y - 5.25, USB_Y + 5.25, zt + USB_ZC - 3.75, zt + USB_ZC + 3.75), "USB plug"))
    for n, y in Y_CABLE.items():
        out.append((cb.cyl_x(CABLE - 0.01, y, Z_CAB, X_END - 8, XI0 + IN_BOX), n))
    for (x, a, b), n in zip(TIES, ("tie of the cable of the mount", "tie of the motor leads")):
        x0, x1, up = x - 1.25, x + 1.25, Z_CAB + CABLE / 2
        out.append((block(x0, x1, a - 0.5, b + 0.5, up, up + 1.0) + block(x0, x1, a - 0.5, a + 0.5, -1.0, up + 1) + block(x0, x1, b - 0.5, b + 0.5, -1.0, up + 1)
                    + block(x0, x1, a - 0.5, b + 0.5, -1.0, 0), n))         # its head goes on the outer side, above the cables
    return out


def fixings():
    """two screws M4 x 16 with their spacers in the cheek, the screw of the cover"""
    import motors as k
    out = []
    for i, (x, y) in enumerate(EARS):
        out.append((k.socket(4, 16, 7.6, 2.2, x, y, T_EAR, (0, 0, -1), 2.5), f"PL-K19 Button screw M4 x 16 box {i + 1}"))
        out.append((cyl(8, x, y, -L_SPACER, 0) - cyl(4.3, x, y, -99, 99), f"PL-K34 Spacer 8 x 8 for M4 box {i + 1}"))
    z = ZI1 + T_ROOF
    out.append((cyl(5.7, *SCREW, z, z + 1.65) + cyl(3, *SCREW, z - 8, z), "PL-E08 Button screw M3 x 8 cover"))
    return out


def assembly(lat=48.0, az=0.0):
    """what is seen from outside, on the base: list of (shape, group), as motors.assembly. The box turns with the base"""
    out, rot = [], bd.Rot(0, 0, -az)
    for s, n, col in [(cover_in_place(), None, "#c9d3dc"), (p18(), None, "#dfe6ec")] + [(q, n, "#9aa0a6") for q, n in fixings()] + [
            (q, "PL-E02 Main switch", "#9aa0a6") for q, n in bought() if n == "neck of the main switch"]:
        q = rot * place() * s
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
    cover, drawer = cover_in_place(), p18()
    for s in (p17(), drawer):
        b = s.bounding_box().size
        print(f"  {s.label:28s} {b.X:6.1f} x {b.Y:5.1f} x {b.Z:4.1f} mm  {s.volume * cb.PETG:5.1f} g")
        check(s.label, s.is_valid and len(s.solids()) == 1, "one valid solid")
        t, places = cb.thinnest(s, 1.15)
        check("  walls", t >= 1.15, f"thinnest {t:.2f} mm {places[:4] if places else ''}")
        flat, steep = cb.bridges(s)
        check("  printed without support", (not flat or flat[0][0] <= 10.5) and not steep, f"widest flat bridge {flat[:3]}; flatter than 45 deg: {steep or 'none'}")
    parts = bought()
    check("cover and box", (v := overlap(cover, drawer)) < 0.01, f"{v:.2f}")
    for s, n in ((cover, "cover"), (drawer, "box")):
        bad = [(m, round(v, 1)) for q, m in parts if not m.startswith("screw") and (v := overlap(s, q)) > 0.05]
        check(f"{n} and {len(parts)} bought parts", not bad, str(bad or "no overlap"))
    bad = [(a[1], b[1], round(v, 1)) for i, a in enumerate(parts) for b in parts[i + 1:] if {a[1], b[1]} != {"main switch", "neck of the main switch"}
           and not (a[1].startswith("solder") and b[1].startswith("screw")) and (v := overlap(a[0], b[0])) > 0.05]
    check("bought parts among themselves", not bad, str(bad or "no overlap"))
    d = dict((n, s) for s, n in parts)
    bad = [(n, m, round(v, 1)) for q, n in fixings() for s, m in parts + [(cover, "cover"), (drawer, "box")] if not (n.startswith("PL-E08") and m == "box") and (v := overlap(q, s)) > 0.05]
    check("screws and spacers", not bad, str(bad or "no overlap"))
    check("board screws end inside the back", Z_TOP - 6 >= 0.5, f"{Z_TOP - 6:.1f} mm")
    check("screw of the cover: mm in its post", 8 - T_ROOF >= 5, f"{8 - T_ROOF:.1f}")
    check("screws of the box: mm in the cheek, at least the diameter", 16 - T_EAR - L_SPACER >= 4, f"{16 - T_EAR - L_SPACER:.1f}")
    check("green plug: room to bend its wires", PLUG[0] - XI0 >= 8, f"{PLUG[0] - XI0:.1f} mm in front of it")
    check("highest parts below the cover", ZI1 - Z_TOP - max(H_LINK, H_WIRES) >= 0.3, f"{ZI1 - Z_TOP - max(H_LINK, H_WIRES):.1f} mm")
    check("channel for the eight wires of the motors, above the board", YI1 - BW >= 4, f"{YI1 - BW:.1f} mm wide, {ZI1 - Z_TOP:.1f} high")
    near = lambda n, *m: min((round(d[n].distance_to(d[q]), 1), q) for q in m)
    check("switch and what is near it", (g := near("main switch", "ERB board", "green plug", "green socket", "altitude lead", "azimuth lead"))[0] >= 0.25, str(g))


def on_base(lat, az, rod=None):
    import hood
    import model as m
    import motors as k
    m.TEETH = m.MARKS = False
    mine = assembly(lat, az)
    base = m.assembly(lat, az, mount=True, rod=rod or p.rod_length(lat)) + k.assembly(lat, az) + hood.assembly(lat, az) + q_.assembly(lat, az)
    print(f"lat {lat:g} az {az:g}")
    bad, near = [], []
    for s, _ in mine:
        for q, _ in base:
            if (s.label.startswith("PL-K19") and q.label.startswith("PL-B03")) or (q.label.startswith("PL-E13") and s.label.startswith("PL-P18")):
                continue                                        # their threads
            if (v := overlap(s, q)) > 0.02:
                bad.append((s.label, q.label, round(v, 1)))
            elif s.label.startswith("PL-P1") and not q.label.startswith(("PL-E12", "PL-E13")):
                near.append((round(s.distance_to(q), 1), s.label, q.label))
    check("overlaps with the base and both motors", not bad, str(bad or "none"))
    check("nearest parts", min(near)[0] >= 0.3, str(sorted(near)[:4]))
    under = min((place() * q).bounding_box().min.Z for q in [s for s, n in bought()] + [p18(), cover_in_place()])
    check("above the top of the tripod, cables included", under - p.Z_HEAD >= 1, f"{under - p.Z_HEAD:.1f} mm")


if __name__ == "__main__":
    if len(sys.argv) > 2:
        on_base(float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]) if len(sys.argv) > 3 else None)
    else:
        alone()
    print("ALL CHECKS PASSED" if OK else "SOMETHING IS WRONG")
    sys.exit(not OK)
