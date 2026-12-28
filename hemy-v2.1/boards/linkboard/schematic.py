#!/usr/bin/env python3
"""Write the schematic of the link board of HEMY v2.1: linkboard.kicad_sch and its symbol library.

PROTOTYPE: this board has never been made or tested.
The board (build.py) takes its nets, parts and LCSC numbers from this schematic: change them here only.
"""
import os
from schwrite import Sheet, box, write_lib

HERE = os.path.dirname(os.path.abspath(__file__)); NAME = "linkboard"
OWN = {"SN74AHCT125N": box("SN74AHCT125N", left=[(2, "1A", "input"), (1, "~{1OE}", "input"), None, (5, "2A", "input"), (4, "~{2OE}", "input"), (9, "3A", "input"), (10, "~{3OE}", "input"), (12, "4A", "input"), (13, "~{4OE}", "input")],
                          right=[(3, "1Y", "output"), None, None, (6, "2Y", "output"), (8, "3Y", "output"), (11, "4Y", "output"), None, (14, "VCC", "power_in"), (7, "GND", "power_in")], w=17.78,
                          datasheet="https://www.ti.com/lit/ds/symlink/sn74ahct125.pdf", descr="Four buffers, 5 V supply, inputs that accept 3.3 V levels, no diode from the inputs to the supply, DIP-14"),
       "AO4485": box("AO4485", left=[(1, "S", "passive"), (2, "S", "passive"), (3, "S", "passive"), (4, "G", "input")], right=[(5, "D", "passive"), (6, "D", "passive"), (7, "D", "passive"), (8, "D", "passive")], w=12.7, ref="Q",
                     datasheet="https://www.aosmd.com/res/datasheets/AO4485.pdf", descr="P-channel MOSFET, 40 V, 10 A, 20 mohm at 4.5 V, gate 20 V at most, SO-8")}
s = Sheet(NAME, "Link board of HEMY v2.1 (sealed body)", "C", "2026-12-28",
          ["PROTOTYPE: never made, never tested. Calculated only.", "Plugs into U13, IN1 and H1 of the main board PCB01."], paper="A3", extra={NAME: OWN})
CG = "Connector_Generic"


def conn(ref, n, val, x, y, fp, lcsc, mirror=None, name=None, **k):
    s.place(CG, name or f"Conn_01x{n:02d}", ref, val, x, y, footprint=f"{NAME}:{fp}", fields={"LCSC": lcsc}, mirror=mirror, **k)


def out(net, ref, pin, dx):                       # short wire away from the pin, with the name of the net
    x, y = s.pin(ref, pin); s.wire((x, y), (x + dx, y)); s.label(net, (x + dx, y), 180 if dx < 0 else 0)


def rail(name, ref, pin, dx, rot):                # short wire away from the pin, then GND or +5V
    x, y = s.pin(ref, pin); s.wire((x, y), (x + dx, y)); s.power(name, x + dx, y, rot)


# ---- 1. 12 V
s.frame(12.7, 20.32, 226.06, 119.38, "1. 12 V of the mount: fuse board F2 -> J7 -> switch Q1 -> IN1 of the main board (3 A). The push button J6 only drives Q1")
conn("J7", 2, "S2B-XH-A", 30.48, 50.8, "JST_XH_S2B-XH-A", "C157931", "y", refat=(38.1, 43.18), valat=(38.1, 45.72))
x7, yb = s.pin("J7", 1); y1 = s.pin("J7", 2)[1]; yg = 91.44; ys = 60.96
s.wire(("J7", 2), (45.72, y1), (45.72, ys), (106.68, ys)); s.label("+12V_F2", (48.26, ys))
s.wire(("J7", 1), (50.8, yb), (50.8, yg), (208.28, yg)); s.power("GND", 208.28, yg); s.power("PWR_FLAG", 60.96, ys, 0)
s.place("Device", "D_Schottky", "D1", "SS54", 60.96, 78.74, 270, f"{NAME}:D_SMA", {"LCSC": "C22452"}, refat=(64.77, 77.47), valat=(64.77, 80.01))
s.wire(("D1", 1), (60.96, ys)); s.wire(("D1", 2), (60.96, yg))
q = lambda n: s.pin("Q1", n)
s.place(NAME, "AO4485", "Q1", "AO4485", 116.84, 63.5, footprint="Package_SO:SOIC-8_3.9x4.9mm_P1.27mm", fields={"LCSC": "C51499"}, refat=(111.76, 54.61), valat=(111.76, 72.39))
for n in (1, 2, 3): s.wire(q(n), (106.68, q(n)[1]))
s.wire((106.68, q(1)[1]), (106.68, q(3)[1])); assert q(1)[1] <= ys <= q(3)[1], (q(1), q(3))
for n in (5, 6, 7, 8): s.wire(q(n), (127.0, q(n)[1]))
s.wire((127.0, q(5)[1]), (127.0, q(8)[1])); yo = 60.96; s.wire((127.0, yo), (195.58, yo)); s.label("+12V_SW", (132.08, yo))
yq = 76.2; s.wire(q(4), (104.14, q(4)[1]), (104.14, yq), (81.28, yq)); s.label("GATE", (92.71, yq))
s.place("Device", "R", "R4", "10k", 81.28, 68.58, 0, "Resistor_SMD:R_1206_3216Metric", {"LCSC": "C17902"}, refat=(83.82, 67.31), valat=(83.82, 69.85))
s.place("Device", "C", "C4", "1uF 50V", 93.98, 68.58, 0, "Capacitor_SMD:C_1206_3216Metric", {"LCSC": "C1848"}, refat=(96.52, 66.04), valat=(96.52, 71.12))
for r in ("R4", "C4"): s.wire((r, 1), (s.pin(r, 1)[0], ys)); s.wire((r, 2), (s.pin(r, 2)[0], yq))
s.place("Device", "R", "R5", "10k", 81.28, 82.55, 0, "Resistor_SMD:R_1206_3216Metric", {"LCSC": "C17902"}, refat=(83.82, 81.28), valat=(83.82, 83.82))
s.wire(("R5", 1), (81.28, yq)); s.wire(("R5", 2), (81.28, 87.63), (86.36, 87.63)); s.label("BUTTON", (86.36, 87.63))
conn("J6", 3, "S3B-XH-A", 152.4, 80.01, "JST_XH_S3B-XH-A", "C157928", refat=(152.4, 73.66), valat=(152.4, 86.36))
s.wire(("J6", 1), (139.7, s.pin("J6", 1)[1]), (139.7, yg)); s.wire(("J6", 3), (142.24, s.pin("J6", 3)[1]), (142.24, 87.63)); s.label("BUTTON", (142.24, 87.63), 180)
s.place("Device", "R", "R6", "10k", 134.62, 69.85, 0, "Resistor_SMD:R_1206_3216Metric", {"LCSC": "C17902"}, refat=(128.27, 68.58), valat=(128.27, 71.12))
s.wire(("R6", 1), (134.62, yo)); x, y = s.pin("J6", 2); s.wire(("R6", 2), (134.62, y), (x, y)); s.label("LAMP", (137.16, y))
s.place("Device", "C_Polarized", "C1", "100uF 35V", 167.64, 76.2, 0, f"{NAME}:CP_Radial_lying_D6.3_L11", {"LCSC": "C109392"}, refat=(171.45, 74.93), valat=(171.45, 77.47))
s.wire(("C1", 1), (167.64, yo)); s.wire(("C1", 2), (167.64, yg))
s.place("Device", "C", "C2", "10uF 50V", 187.96, 76.2, 0, "Capacitor_SMD:C_1206_3216Metric", {"LCSC": "C531431"}, refat=(191.77, 74.93), valat=(191.77, 77.47))
s.wire(("C2", 1), (187.96, yo)); s.wire(("C2", 2), (187.96, yg))
conn("J2", 2, "TSW-102-07-G-S", 214.63, 66.04, "Header_1x2_to_IN1", "C7402729", refat=(212.09, 58.42), valat=(203.2, 55.88))
a, b = s.pin("J2", 1), s.pin("J2", 2); s.wire((195.58, yo), (195.58, b[1]), b); s.wire((203.2, yg), (203.2, a[1]), a)
conn("K1", 1, "PZ254V-11-01P", 214.63, 106.68, "Key_1x1", "C492400", refat=(212.09, 101.6), valat=(205.74, 110.49)); s.nc("K1", 1)
s.text("J7: lead of the fuse board, after F2\n1  ground\n2  + 12 V", 15.24, 27.94)
s.text("J6: push button\n1  ground, for its contact and its lamp\n2  + of its lamp, through R6 (0.9 mA: a dim light for the night)\n3  contact: joined to 1, it switches the mount on", 132.08, 27.94)
s.text("J2: same numbers as IN1\nof the main board\n1  ground, 2  + 12 V", 182.88, 40.64)
s.text("Q1 carries the 3 A, so the button carries 0.6 mA: a small sealed one is enough. No plug in J6: the mount is off.\nR5 joins the gate to ground when the button is pressed, R4 brings it back to the source when it is not. C4 closes Q1 in some milliseconds, softly for C1.\nIf the plug of J7 were forced into J6, its + 12 V would only meet R5 or R6: nothing burns.", 70.0, 95.0)
s.text("D1: if + and - of the lead are swapped, it short-circuits the lead\nand F2 blows. Last resort only: check the polarity first.\nC1 stops the voltage peak behind Q1. Never fit C2 without C1.", 15.24, 107.0)
s.text("K1: joined to nothing. If the board is one contact\ntoo low, K1 lands on the plastic of IN1.", 132.08, 107.0)

# ---- 2. USB
s.frame(231.14, 20.32, 406.4, 119.38, "2. USB of the saddle, straight to U13 of the main board")
conn("J4", 5, "S05B-PASK-2", 248.92, 53.34, "JST_PA_S05B-PASK-2", "C489718", "y", refat=(256.54, 41.91), valat=(256.54, 44.45))
for pin, net in ((1, "VUSB_IN"), (2, "D-"), (3, "D+"), (4, "GND_CABLE")): out(net, "J4", pin, 10.16)
x, y = s.pin("J4", 5); s.wire((x, y), (x + 5.08, y), (x + 5.08, y + 5.08)); s.power("GND", x + 5.08, y + 5.08)
s.place("Device", "Polyfuse", "RT1", "0.5A 24V", 284.48, 88.9, 90, "Fuse:Fuse_1206_3216Metric", {"LCSC": "C883125"}, refat=(281.94, 82.55), valat=(281.94, 85.09))
a, b = sorted((s.pin("RT1", 1), s.pin("RT1", 2))); s.wire(a, (269.24, a[1])); s.label("GND_CABLE", (269.24, a[1]), 180); s.wire(b, (299.72, b[1])); s.power("GND", 299.72, b[1])
conn("J1", 4, "2x2 2.54mm male", 358.14, 53.34, "Header_2x2_to_U13", "C492419", name="Conn_02x02_Odd_Even", refat=(358.14, 45.72), valat=(350.52, 63.5))
x, y = s.pin("J1", 1); s.wire((x, y), (x - 5.08, y), (x - 5.08, y + 7.62)); s.power("GND", x - 5.08, y + 7.62)
out("D+", "J1", 2, 7.62); x, y = s.pin("J1", 3); s.wire((x, y), (x - 12.7, y)); s.label("VUSB_IN", (x - 12.7, y), 180); out("D-", "J1", 4, 7.62)
s.text("J4: USB cable of the saddle\n1  +5 V of the computer\n2  D-\n3  D+\n4  ground of the cable\n5  shield: never joined to 4", 285.75, 34.29)
s.text("J1: same numbers as U13 of the main board\n1 GND, 2 D+, 3 VUSB_IN, 4 D-", 322.58, 71.12)
s.text("RT1: if the thick 12 V ground wire of the saddle breaks, its current looks for a way\nthrough the thin USB wire. RT1 then opens: no hot wire, but the USB of the mount and of\nthe computer may be damaged. It does not replace the check of the ground wires.\nJP1 of the USB board of the saddle stays OPEN.", 233.68, 97.79)

# ---- 3. link of the base
s.frame(12.7, 124.46, 226.06, 226.06, "3. Serial link of the Polar Base Light: 115200 baud, 3.3 V, idle = high")
conn("J5", 2, "S02B-PASK-2", 30.48, 152.4, "JST_PA_S02B-PASK-2", "C265094", "y", refat=(38.1, 144.78), valat=(38.1, 147.32))
s.place("Device", "R", "R1", "1k", 60.96, 152.4, 90, f"{NAME}:R_Axial_P7.62", {"LCSC": "C119324"}, refat=(58.42, 147.32), valat=(58.42, 149.86))
a, b = sorted((s.pin("R1", 1), s.pin("R1", 2))); s.wire(("J5", 1), a); s.wire(b, (76.2, b[1])); s.label("TX_H1", (76.2, b[1])); s.label("TXD_BASE", (39.37, a[1]))
s.place("Device", "R", "R2", "1k", 60.96, 170.18, 90, f"{NAME}:R_Axial_P7.62", {"LCSC": "C119324"}, refat=(58.42, 165.1), valat=(58.42, 167.64))
a, b = sorted((s.pin("R2", 1), s.pin("R2", 2))); x, y = s.pin("J5", 2); s.wire((x, y), (43.18, y), (43.18, a[1]), a); s.label("RXD_BASE", (43.18, 165.1), 0)
s.place(NAME, "SN74AHCT125N", "U1", "SN74AHCT125N", 127.0, 180.34, footprint="Package_DIP:DIP-14_W7.62mm", fields={"LCSC": "C354152"}, refat=(118.11, 165.1), valat=(118.11, 196.85))
x, y = s.pin("U1", 2); s.wire(b, (86.36, b[1]), (x, b[1])) if abs(b[1] - y) < 0.01 else s.wire(b, (99.06, b[1]), (99.06, y), (x, y)); s.label("RX_IN", (88.9, b[1]))
s.place("Device", "R", "R3", "22k", 83.82, 160.02, 0, f"{NAME}:R_Axial_P7.62", {"LCSC": "C119354"}, refat=(87.63, 158.75), valat=(87.63, 161.29))
s.power("+5V", *s.pin("R3", 1)); s.wire(("R3", 2), (83.82, 170.18))
s.place("Device", "D_Zener", "D2", "BZT52C5V1", 91.44, 181.61, 270, f"{NAME}:D_SOD-123", {"LCSC": "C2117"}, refat=(95.25, 180.34), valat=(95.25, 182.88))
s.place("Device", "R", "R7", "39k", 83.82, 181.61, 0, "Resistor_SMD:R_1206_3216Metric", {"LCSC": "C18008"}, refat=(78.74, 180.34), valat=(78.74, 182.88))
s.wire(("R7", 1), (83.82, 170.18)); s.power("GND", *s.pin("R7", 2))
s.wire(("D2", 1), (91.44, 170.18)); s.power("GND", *s.pin("D2", 2))
for pins, dx, net, rot in (((1, 5, 9, 12), -5.08, "GND", 0), ((4, 10, 13), -10.16, "+5V", 180)):       # gate 1 always on; unused gates: inputs to ground, outputs off
    P = [s.pin("U1", p) for p in pins]
    for q in P: s.wire(q, (q[0] + dx, q[1]))
    s.wire((P[0][0] + dx, P[0][1]), (P[0][0] + dx, 205.74)); s.power(net, P[0][0] + dx, 205.74, rot)
for p in (6, 8, 11): s.nc("U1", p)
out("RX_H1", "U1", 3, 7.62); rail("+5V", "U1", 14, 7.62, 270); rail("GND", "U1", 7, 7.62, 90)
s.place("Device", "C", "C3", "100nF 50V", 170.18, 187.96, 0, "Capacitor_SMD:C_1206_3216Metric", {"LCSC": "C24497"}, refat=(173.99, 186.69), valat=(173.99, 189.23)); s.power("+5V", *s.pin("C3", 1)); s.power("GND", *s.pin("C3", 2))
s.text("J5: wires of the base, through the RA axis\n1  TXD, mount to base\n2  RXD, base to mount\nNo ground wire: the reference is the thick\nblack 12 V wire. A thin ground wire would\ncarry the current of the mount if the black\nwire came loose.", 15.24, 185.42)
s.text("U1 lifts 3.3 V to 5 V: the divider of the main board (1.5k and 3k) would\nleave only 2.2 V of 3.3 V, and the Teensy asks for 2.31 V.\nIts inputs feed nothing back into a mount that is switched off.\nR3 and R7: an open wire reads as silence, and the base never sees\nmore than 3.3 V on it. R1 and R2 limit the current of a fault,\nand D2 holds the input of U1 at 5 V if 12 V touches the wire.", 111.76, 134.62)

# ---- 4. H1 and home sensors
s.frame(231.14, 124.46, 406.4, 226.06, "4. Plug into H1 of the main board, and home sensors")
conn("J3", 8, "2x4 1.27mm female", 266.7, 157.48, "Socket_2x4_to_H1", "C55099237", name="Conn_02x04_Odd_Even", refat=(264.16, 148.59), valat=(256.54, 168.91))
x, y = s.pin("J3", 1); s.wire((x, y), (x - 20.32, y)); s.power("GND", x - 20.32, y, 0); x, y = s.pin("J3", 2); s.wire((x, y), (x + 20.32, y)); s.power("GND", x + 20.32, y, 90)
out("RX_H1", "J3", 3, -7.62); out("TX_H1", "J3", 4, 7.62); out("RA_HOME", "J3", 5, -7.62); out("DEC_HOME", "J3", 6, 7.62)
x, y = s.pin("J3", 7); s.wire((x, y), (x - 15.24, y)); s.power("+5V", x - 15.24, y, 180); x, y = s.pin("J3", 8); s.wire((x, y), (x + 20.32, y)); s.power("+5V", x + 20.32, y, 270)
for ref, n, val, fp, lcsc, y0, sig, t in (("J8", 3, "S3B-ZR-3.4", "JST_ZH_S3B-ZR", "C160730", 157.48, "RA_HOME", "J8: right ascension sensor, pitch 1.5\n1  ground\n2  +5 V\n3  signal"),
                                         ("J9", 4, "S4B-PH-K", "JST_PH_S4B-PH-K", "C265452", 185.42, "DEC_HOME", "J9: declination sensor, pitch 2.0\n1  ground\n2  +5 V\n3  empty\n4  signal")):
    conn(ref, n, val, 327.66, y0, fp, lcsc, "y", refat=(335.28, y0 - 8.89), valat=(335.28, y0 - 6.35))
    rail("GND", ref, 1, 15.24, 90); rail("+5V", ref, 2, 15.24, 270); out(sig, ref, n, 7.62); s.text(t, 365.76, y0 - 3.81)
    if n == 4: s.nc(ref, 3)
s.text("J8 and J9 are of two families: the plug of one sensor does not go into the other.", 322.58, 200.66)
s.text("J3: same numbers as H1 of the main board\n1, 2  ground\n3  RX of the link, Teensy pin 2\n4  TX of the link, Teensy pin 33\n5  RA sensor, Teensy pin 30\n6  DEC sensor, Teensy pin 31\n7, 8  +5 V\nNot the pads of the Homing kit of v2.0 (3 and 4).", 236.22, 182.88)
for i, r in enumerate(("H1", "H2")): s.place("Mechanical", "MountingHole", r, "M3", 340.36 + 20.32 * i, 215.9, 0, f"{NAME}:M3_hole", refat=(342.9 + 20.32 * i, 214.63), valat=(342.9 + 20.32 * i, 217.17), bom=False)
s.place("Mechanical", "MountingHole", "H3", "tie", 381.0, 215.9, 0, f"{NAME}:Tie_hole", refat=(383.54, 214.63), valat=(383.54, 217.17), bom=False)
s.power("PWR_FLAG", 246.38, 218.44, 0); s.power("GND", 246.38, 218.44)
s.power("PWR_FLAG", 264.16, 218.44, 180); s.power("+5V", 264.16, 218.44)
s.save(os.path.join(HERE, NAME + ".kicad_sch"))
write_lib(os.path.join(HERE, NAME + ".kicad_sym"), OWN)
