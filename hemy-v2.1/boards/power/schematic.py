#!/usr/bin/env python3
"""Write the schematic of the power board of HEMY v2.1: power.kicad_sch.

PROTOTYPE: this board has never been made or tested.
The board (build.py) takes its nets, parts and LCSC numbers from this schematic: change them here only.
The simulation (sim/board.inc) holds the same circuit; check.py compares the two.
"""
import os
from schwrite import Sheet

HERE = os.path.dirname(os.path.abspath(__file__)); NAME = "power"
s = Sheet(NAME, "Power board of HEMY v2.1", "A", "2026-12-31",
          ["PROTOTYPE: never made, never tested. Calculated and simulated only.", "12 V in, reversed supply blocked, two fuses, soft switch for the mount."], paper="A4")
R1206, SOT, DPAK = "R_1206", "SOT-23", "TO-252"


def part(lib, name, ref, val, x, y, rot, fp, lcsc, refat, valat, mirror=None, **k):
    s.place(lib, name, ref, val, x, y, rot, footprint=f"{NAME}:{fp}", fields={"LCSC": lcsc} if lcsc else {}, refat=refat, valat=valat, mirror=mirror, **k)
def res(ref, x, y, rot=0): part("Device", "R", ref, "10k", x, y, rot, R1206, "C17902", *(((x + 2.54, y - 1.27), (x + 2.54, y + 1.27)) if rot == 0 else ((x - 3.81, y - 7.62), (x - 3.81, y - 5.08))))
def gnd(ref, pin): s.power("GND", *s.pin(ref, pin))


Y = 50.8                                             # the 12 V line
s.frame(12.7, 20.32, 101.6, 116.84, "1. Reversed supply and voltage peaks")
s.frame(104.14, 20.32, 142.24, 116.84, "2. Fuses, help for F2")
s.frame(144.78, 20.32, 284.48, 116.84, "3. Soft switch of the mount, driven by the push button")
# ---- 1. input
part("Connector_Generic", "Conn_01x02", "W1", "IN", 25.4, Y, 0, "Wires_16AWG_plus_up", "", (22.86, 44.45), (22.86, 46.99), "y")
gnd("W1", 2)
part("Transistor_FET", "Q_PMOS_GDS", "Q1", "IPD90P04P4L-04", 55.88, Y + 2.54, 90, DPAK, "C3289172", (53.34, 60.96), (53.34, 63.5))
part("Transistor_FET", "Q_PMOS_GDS", "Q5", "IPD90P04P4L-04", 55.88, Y - 12.7, 90, DPAK, "C3289172", (48.26, 29.21), (48.26, 31.75))
s.wire(("Q5", 2), (45.72, s.pin("Q5", 2)[1]), (45.72, Y)); s.wire(("Q5", 3), (66.04, s.pin("Q5", 3)[1]), (66.04, Y)); s.wire(("Q5", 1), (55.88, 44.45)); s.label("GATE1", (55.88, 44.45))
s.wire(("W1", 1), (33.02, Y)); s.wire((33.02, Y), (45.72, Y)); s.wire((45.72, Y), ("Q1", 2)); s.label("+12V_IN", (34.29, Y)); s.power("PWR_FLAG", 33.02, Y, 0)
yg = 66.04; s.wire(("Q1", 1), (55.88, yg)); part("Device", "R", "R1", "470", 55.88, 76.2, 0, "R_0805", "C17710", (58.42, 74.93), (58.42, 77.47)); s.wire((55.88, yg), ("R1", 1)); gnd("R1", 2); s.label("GATE1", (55.88, 69.85))
part("Device", "D_Zener", "D2", "BZT52C12", 66.04, yg, 180, "D_SOD-123", "C173429", (72.39, 57.15), (72.39, 59.69)); s.wire((55.88, yg), ("D2", 2)); s.wire(("D2", 1), (73.66, yg), (73.66, Y))
part("Device", "D_Zener", "D1", "SMBJ18A", 88.9, yg, 270, "D_SMB", "C168805", (81.28, 73.66), (81.28, 76.2)); s.wire(("D1", 1), (88.9, Y)); gnd("D1", 2)
s.text("Q1 and Q5, side by side, let the current pass from IN to the\nfuses: half of the heat for each. R1 holds their gates at\nground. If + and - are swapped, the gates are never below\nthe sources: they stay closed and nothing behind them is\nlive. D2 keeps the gates below 13 V. R1 is small so that they close in a\nfew us: the capacitors of the mount may still hold some volts.\nD1 cuts the peaks of the cable at about 21 to 29 V.", 15.24, 88.9)
# ---- 2. fuses
xf = 124.46; ys = 33.02
part("Device", "Fuse", "F1", "10A", xf, ys, 90, "Fuseholder_Mini_Keystone_3549-2", "", (119.38, 27.94), (127.0, 27.94)); part("Device", "Fuse", "F2", "3A", xf, Y, 90, "Fuseholder_Mini_Keystone_3549-2", "", (119.38, 45.72), (127.0, 45.72))
a = 109.22; s.wire(("Q1", 3), ("F2", 1)); s.label("+12V_P", (91.44, Y)); s.wire((a, Y), (a, ys), ("F1", 1)); s.power("PWR_FLAG", 88.9, Y, 0)
part("Connector_Generic", "Conn_01x02", "W2", "SADDLE", 264.16, ys, 0, "Wires_16AWG_plus_down", "", (269.24, ys - 1.27), (269.24, ys + 1.27)); s.wire(("F1", 2), ("W2", 1)); s.label("+12V_SADDLE", (149.86, ys)); gnd("W2", 2)
part("Transistor_BJT", "Q_PNP_BEC", "Q3", "MMBT3906", 114.3, 63.5, 180, SOT, "C84105", (128.27, 66.675), (128.27, 69.215)); x, y = s.pin("Q3", 2); s.wire(("Q3", 2), (x, Y))
res("R5", 128.27, 63.5, 90); a, b = sorted((s.pin("R5", 1), s.pin("R5", 2))); s.wire(("Q3", 1), a); s.wire(b, (137.16, 63.5), (137.16, Y)); s.label("SENSE", (119.38, 63.5))
x, y = s.pin("Q3", 3); res("R6", x, 76.2); s.wire(("Q3", 3), ("R6", 1)); s.wire(("R6", 2), (x, 88.9)); s.label("KICK_IN", (x, 72.39))
# ---- 3. switch
part("Transistor_BJT", "Q_NPN_BEC", "Q4", "MMBT3904", 129.54, 88.9, 0, SOT, "C84104", (118.11, 91.44), (118.11, 93.98)); s.wire((x, 88.9), ("Q4", 1)); s.label("KICK", (115.57, 88.9))
part("Transistor_FET", "Q_PMOS_GDS", "Q2", "IPD90P04P4L-04", 187.96, Y + 2.54, 90, DPAK, "C3289172", (180.34, 41.91), (180.34, 44.45), "y")
s.wire(("F2", 2), ("Q2", 3)); s.label("+12V_F2", (147.32, Y))
yg = 66.04; xc, yc = s.pin("Q4", 3); s.wire(("Q4", 3), (xc, yg), (205.74, yg)); s.label("GATE2", (190.5, yg)); s.wire(("Q2", 1), (187.96, yg))
part("Device", "C", "C1", "2.2uF 50V", 160.02, 58.42, 0, "C_1206", "C133050", (147.32, 57.15), (147.32, 59.69)); s.wire(("C1", 1), (160.02, Y)); s.wire(("C1", 2), (160.02, yg))
part("Device", "D_Zener", "D3", "BZT52C12", 177.8, 58.42, 270, "D_SOD-123", "C173429", (166.37, 57.15), (166.37, 59.69)); s.wire(("D3", 1), (177.8, Y)); s.wire(("D3", 2), (177.8, yg))
part("Device", "C", "C2", "220nF 50V", 205.74, 58.42, 0, "C_0805", "C107131", (208.28, 57.15), (208.28, 59.69)); s.wire(("C2", 1), (205.74, Y)); s.wire(("C2", 2), (205.74, yg))
part("Connector_Generic", "Conn_01x02", "W3", "MOUNT", 264.16, Y, 0, "Wires_18AWG_plus_up", "", (269.24, Y - 1.27), (269.24, Y + 1.27)); s.wire(("Q2", 2), ("W3", 1)); s.label("+12V_MOUNT", (223.52, Y)); gnd("W3", 2)
W4 = 91.44
part("Connector_Generic", "Conn_01x04", "W4", "BUTTON", 264.16, W4, 0, "Wires_26AWG_x4", "", (269.24, W4 - 1.27), (269.24, W4 + 1.27)); yk = s.pin("W4", 3)[1]
xe, ye = s.pin("Q4", 2); s.wire(("Q4", 2), (xe, yk), ("W4", 3)); s.label("CONTACT", (223.52, yk))
res("R2", 152.4, 78.74); s.wire(("R2", 1), (152.4, 71.12)); s.label("+12V_P", (152.4, 71.12)); s.wire(("R2", 2), (152.4, yk)); res("R3", 187.96, 78.74); s.wire(("R3", 1), (187.96, yg)); s.wire(("R3", 2), (187.96, yk))
res("R4", 236.22, 76.2); s.wire(("R4", 1), (236.22, Y)); yl = s.pin("W4", 1)[1]; s.wire(("R4", 2), (236.22, yl), ("W4", 1)); s.label("LAMP", (241.3, yl))
x, y = s.pin("W4", 2); s.wire((x, y), (x - 3.81, y)); s.power("GND", x - 3.81, y, 270); gnd("W4", 4)
s.text("W4: 1 LAMP +, 2 LAMP -, 3 CONTACT, 4 GND", 226.06, 113.03)
s.text("Button pressed: CONTACT is at ground, R3 pulls the gate of Q2 down. C2 makes the voltage\nof MOUNT rise in about 5 ms: some 3 A for the 464 uF of the motor board, not 55 A.\nC1 keeps Q2 closed when the battery is plugged in. Button released, or wires cut: R2 and R3\nbring the gate back up, Q2 closes. Lamp: 1 mA through R4.", 147.32, 99.06)
s.text("Short circuit in the mount when the button is pressed: above some 16 A the voltage\nacross F2 opens Q3, then Q4, which opens Q2 fully: F2 blows, Q2 stays cool.", 147.32, 109.22)
for i, (r, y) in enumerate((("H1", 127.0), ("H2", 134.62))): s.place("Mechanical", "MountingHole", r, "M3", 20.32, y, 0, f"{NAME}:M3_hole", refat=(22.86, y - 1.27), valat=(22.86, y + 1.27), bom=False)
s.power("PWR_FLAG", 38.1, 132.08, 0); s.power("GND", 38.1, 132.08)
s.text("Limits: 12 V systems only, 10.5 to 14.4 V. SADDLE 7.5 A, MOUNT 1.6 A, 10.5 A in all. A 15 A fuse in the cable, near the battery.\nW1, W2, W3: pad 1 = plus, round; pad 2 = minus, square.\nR1 = 470 ohm, small size. The other resistors are all the same: 10k. No capacitor of the board carries the 10 A line.", 50.8, 125.73)
s.save(os.path.join(HERE, NAME + ".kicad_sch"))
