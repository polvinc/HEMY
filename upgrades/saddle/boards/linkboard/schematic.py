#!/usr/bin/env python3
"""Write the schematic of the link board (Saddle and Homing kits): linkboard.kicad_sch and its symbol library.

PROTOTYPE: this board has never been made or tested.
The board (build.py) takes its nets, parts and LCSC numbers from this schematic: change them here only.
"""
import os
from schwrite import Sheet, box, write_lib

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "linkboard"
OWN = {
    "TPS7A2401DBVR": box("TPS7A2401DBVR", left=[(1, "IN", "power_in"), (3, "EN", "input"), None, (2, "GND", "power_in")], right=[(5, "OUT", "power_out"), None, (4, "FB", "input"), None], w=15.24,
                         datasheet="https://www.ti.com/lit/ds/symlink/tps7a24.pdf", descr="Adjustable regulator, 200 mA, input 2.4 V to 18 V, reference 1.24 V, SOT-23-5"),
    "TMUX1072DGSR": box("TMUX1072DGSR", left=[(10, "COM1", "passive"), None, (6, "COM2", "passive"), None, (1, "SEL1", "input"), (5, "SEL2", "input")],
                        right=[(2, "NO1", "passive"), (9, "NC1", "passive"), (4, "NO2", "passive"), (7, "NC2", "passive"), (8, "VCC", "power_in"), (3, "GND", "power_in")], w=17.78,
                        datasheet="https://www.ti.com/lit/ds/symlink/tmux1072.pdf", descr="Two change-over analog switches, common pins stand 18 V even without supply, VSSOP-10"),
}
s = Sheet(NAME, "Link board: saddle USB and home sensors", "A", "2026-12-25",
          ["PROTOTYPE: never made, never tested. Calculated only.", "Saddle and Homing kits. Plugs into U13 of the main board, in place of PCB09."], paper="A3", extra={NAME: OWN})
R, C = "Resistor_SMD:R_0402_1005Metric", "Capacitor_SMD:C_0402_1005Metric"
C6, R6 = "Capacitor_SMD:C_0603_1608Metric", "Resistor_SMD:R_0603_1608Metric"


def res(ref, val, x, y, lcsc, rot=0, fp=R, **k): s.place("Device", "R", ref, val, x, y, rot, fp, {"LCSC": lcsc}, **k)
def cap(ref, val, x, y, lcsc, rot=0, fp=C, **k): s.place("Device", "C", ref, val, x, y, rot, fp, {"LCSC": lcsc}, **k)
def gnd(ref, pin): s.power("GND", *s.pin(ref, pin))
def out(net, ref, pin, dx):                       # short wire away from the pin, with the name of the net
    x, y = s.pin(ref, pin); s.wire((x, y), (x + dx, y)); s.label(net, (x + dx, y), 180 if dx < 0 else 0)


JST = "Connector_Generic_MountingPin"
# ---- 1. saddle cable, ground protection
s.frame(12.7, 20.32, 124.46, 132.08, "1. Saddle USB cable (Saddle kit)")
s.place(JST, "Conn_01x05_MountingPin", "J2", "SM05B-GHS-TB", 33.02, 50.8, footprint=f"{NAME}:JST_GH_SM05B-GHS-TB", fields={"LCSC": "C189896"}, mirror="y", refat=(43.18, 36.83), valat=(43.18, 39.37))
for pin, net in ((1, "VSAD"), (2, "DM_S"), (3, "DP_S"), (4, "CGND")): out(net, "J2", pin, 7.62)
x, y = s.pin("J2", 5); s.wire((x, y), (x + 2.54, y), (x + 2.54, y + 7.62)); s.power("GND", x + 2.54, y + 7.62); gnd("J2", "MP")
s.text("JP1 of the saddle USB board: CLOSED\n1 VSAD   +5 V of the saddle computer\n2 DM_S   USB D-\n3 DP_S   USB D+\n4 CGND  ground of the cable\n5 braid, never joined to 4", 60.96, 40.64)
res("R6", "10k", 93.98, 53.34, "C25804", fp=R6); s.label("VSAD", ("R6", 1), 90); gnd("R6", 2)
s.text("R6 empties the 5 V line\nwhen the saddle is unplugged", 83.82, 66.04)
s.text("Ground of the cable (point K4 of the audit). If the 12 V ground wire of the saddle breaks, its current\nwould come back through the thin USB wire: F1 opens, Q1 cuts the feed, then the data within 4 ms.\nOpposite fault (ground wire of the mount broken): D2 protects the chips only. The current of the\nmount then flows in the thin wire and nothing cuts it. Check both ground wires every year.", 15.24, 78.74)
s.place("Device", "Polyfuse", "F1", "0.5A 24V", 63.5, 101.6, 90, "Fuse:Fuse_1206_3216Metric", {"LCSC": "C883125"}, refat=(57.15, 97.79), valat=(73.66, 97.79))
s.place("Device", "D_Schottky", "D2", "DSK34", 63.5, 109.22, 0, f"{NAME}:D_SOD-123FL", {"LCSC": "C41029"}, refat=(58.42, 106.68), valat=(64.77, 106.68))
cap("C5", "100nF", 63.5, 116.84, "C307331", 90, refat=(57.15, 114.3), valat=(73.66, 114.3))
for r in ("F1", "D2", "C5"):
    a, b = sorted((s.pin(r, 1), s.pin(r, 2))); s.wire(a, (45.72, a[1])); s.wire(b, (81.28, b[1]))
s.wire((45.72, 101.6), (45.72, 116.84)); s.wire((81.28, 101.6), (81.28, 121.92)); s.power("GND", 81.28, 121.92)
s.wire((45.72, 101.6), (38.1, 101.6)); s.label("CGND", (38.1, 101.6), 180)

# ---- 2. feed of the Teensy USB pin from the saddle
s.frame(129.54, 20.32, 292.1, 132.08, "2. Feed of the Teensy USB pin from the saddle: 4.51 V")
s.place(NAME, "TPS7A2401DBVR", "U1", "TPS7A2401DBVR", 170.18, 53.34, footprint="Package_TO_SOT_SMD:SOT-23-5", fields={"LCSC": "C2693328"}, refat=(162.56, 45.72), valat=(162.56, 63.5))
x, y = s.pin("U1", 1); s.wire((x, y), (147.32, y)); s.label("VSAD", (147.32, y), 180)
cap("C1", "1uF 50V", 152.4, 55.88, "C15849", fp=C6, refat=(139.7, 54.61), valat=(139.7, 57.15)); s.wire((152.4, y), ("C1", 1)); gnd("C1", 2)
out("EN", "U1", 3, -2.54); gnd("U1", 2)
x, y = s.pin("U1", 5); s.wire((x, y), (223.52, y)); s.label("LDO_O", (187.96, y))
cap("C2", "2.2uF 16V", 200.66, 57.15, "C23630", fp=C6); s.wire((200.66, y), ("C2", 1)); gnd("C2", 2)
s.place("Device", "D_Schottky", "D1", "PMEG2010EAZ", 227.33, y, 180, "Diode_SMD:D_SOD-323", {"LCSC": "C552824"}, refat=(224.79, y - 5.08), valat=(224.79, y - 2.54))
s.wire(("D1", 1), (274.32, y)); s.label("VUSB_IN", (274.32, y), 0)
res("R1", "24k 0.1%", 243.84, 60.96, "C543611"); s.wire((243.84, y), ("R1", 1))
res("R2", "9.1k 0.1%", 243.84, 78.74, "C852967"); s.wire(("R1", 2), ("R2", 1)); gnd("R2", 2)
s.wire((243.84, 69.85), (236.22, 69.85)); s.label("FB", (236.22, 69.85), 180); x, yy = s.pin("U1", 4); s.wire((x, yy), (x + 5.08, yy)); s.label("FB", (x + 5.08, yy))
cap("C3", "4.7nF", 213.36, 71.12, "C1538"); s.label("LDO_O", ("C3", 1), 90); s.label("FB", ("C3", 2), 270)
res("R5", "2.2k", 264.16, 60.96, "C25879"); s.wire((264.16, y), ("R5", 1)); gnd("R5", 2)
s.text("The regulator measures the voltage AFTER D1. A computer on the main board socket brings 4.7 V or more on VUSB_IN:\n"
       "the regulator stops, LDO_O falls to zero, and the data switch opens. The two 5 V never meet: D1 blocks.\n"
       "R5 empties VUSB_IN when nothing feeds it, so that a USB-C to USB-C computer may give its 5 V.", 132.08, 93.98)
res("R3", "330", 162.56, 114.3, "C25104", 90, refat=(157.48, 110.49), valat=(163.83, 110.49)); a, b = sorted((s.pin("R3", 1), s.pin("R3", 2)))
s.wire(a, (149.86, a[1])); s.label("LDO_O", (149.86, a[1]), 180); s.wire(b, (190.5, b[1])); s.label("SEL", (190.5, b[1]))
res("R4", "680", 177.8, 119.38, "C25130"); s.wire((177.8, 114.3), ("R4", 1)); gnd("R4", 2)
s.text("SEL high (3.2 V): the saddle feeds the Teensy, data closed.\nSEL low: data open. Also the state without any supply.", 203.2, 111.76)

# ---- 3. enable
s.frame(12.7, 137.16, 180.34, 226.06, "3. Permission to feed: EN high = allowed")
res("R9", "10k", 48.26, 162.56, "C25744"); s.power("+5V", *s.pin("R9", 1)); s.wire(("R9", 2), (48.26, 172.72))
res("R8", "470k", 68.58, 162.56, "C25790"); s.label("VSAD", ("R8", 1), 90); s.wire(("R8", 2), (68.58, 172.72))
res("R10", "22k", 48.26, 182.88, "C25768"); s.wire((48.26, 172.72), ("R10", 1)); s.label("RA_SIG", ("R10", 2), 270)
cap("C6", "10nF", 83.82, 182.88, "C15195"); s.wire((83.82, 172.72), ("C6", 1)); gnd("C6", 2)
s.wire((48.26, 172.72), (149.86, 172.72)); s.label("EN", (149.86, 172.72))
s.place("Transistor_BJT", "MMBT3904", "Q1", "MMBT3904", 111.76, 187.96, 0, "Package_TO_SOT_SMD:SOT-23", {"LCSC": "C20526"}, mirror="y", refat=(107.95, 180.34), valat=(107.95, 200.66))
s.wire(("Q1", 3), (s.pin("Q1", 3)[0], 172.72)); gnd("Q1", 2)
res("R11", "10k", 134.62, 187.96, "C25744", 90, refat=(129.54, 184.15), valat=(135.89, 184.15)); a, b = sorted((s.pin("R11", 1), s.pin("R11", 2)))
s.wire(("Q1", 1), a); s.wire(b, (149.86, b[1])); s.label("CGND", (149.86, b[1])); s.label("QB", (118.11, 187.96), 0)
cap("C7", "100nF", 124.46, 195.58, "C307331"); s.wire((124.46, 187.96), ("C7", 1)); gnd("C7", 2)
s.place("Connector", "TestPoint", "TP1", "EN", 160.02, 172.72, 0, f"{NAME}:TestPad", refat=(162.56, 167.64), valat=(162.56, 170.18), bom=False); s.wire((149.86, 172.72), ("TP1", 1))
s.place("Connector", "TestPoint", "TP2", "GND", 170.18, 172.72, 0, f"{NAME}:TestPad", refat=(172.72, 167.64), valat=(172.72, 170.18), bom=False); gnd("TP2", 1)
s.text("Mount off, H1 wires fitted: R10 finds the 4.5 k of the main board and holds EN low (0.3 V).\n"
       "Mount on: R9 lifts EN to 3.2 V or more. Without the H1 wires: R8 alone, always allowed.\n"
       "Ground of the cable 0.5 to 0.7 V too high: Q1 pulls EN low. TP1 and TP2 joined: saddle USB off.\n"
       "Never fit a sensor without the H1 wires: it would have no supply and could hold EN low.", 15.24, 210.82)

# ---- 4. data switch and header
s.frame(185.42, 137.16, 406.4, 226.06, "4. Data switch and plug into U13 of the main board")
s.place(NAME, "TMUX1072DGSR", "U2", "TMUX1072DGSR", 233.68, 172.72, footprint="Package_SO:TSSOP-10_3x3mm_P0.5mm", fields={"LCSC": "C2673257"}, refat=(224.79, 161.29), valat=(224.79, 185.42))
out("DP_S", "U2", 10, -7.62); out("DM_S", "U2", 6, -7.62); out("DP_T", "U2", 2, 7.62); out("DM_T", "U2", 4, 7.62); s.nc("U2", 9); s.nc("U2", 7)
x, y = s.pin("U2", 1); s.wire((x, y), (x - 2.54, y), (x - 2.54, y + 2.54), (x, y + 2.54)); s.wire((x - 2.54, y), (x - 7.62, y)); s.label("SEL", (x - 7.62, y), 180)
x, y = s.pin("U2", 8); s.wire((x, y), (269.24, y)); s.label("VMUX", (252.73, y)); gnd("U2", 3)
cap("C4", "1uF 25V", 262.89, 184.15, "C52923"); s.wire((262.89, y), ("C4", 1)); gnd("C4", 2)
res("R7", "47", 273.05, y, "C25118", 90, refat=(270.51, y - 3.81), valat=(270.51, y + 2.54)); s.wire((276.86, y), (284.48, y)); s.label("VUSB_IN", (284.48, y))
s.place("Connector_Generic", "Conn_02x02_Odd_Even", "J1", "2x2 2.54mm male", 335.28, 165.1, 0, f"{NAME}:Header_2x2_to_U13", {"LCSC": "C492419"}, refat=(335.28, 157.48), valat=(327.66, 175.26))
x, y = s.pin("J1", 1); s.wire((x, y), (x - 5.08, y), (x - 5.08, y + 7.62)); s.power("GND", x - 5.08, y + 7.62)
out("DP_T", "J1", 2, 7.62); x, y = s.pin("J1", 3); s.wire((x, y), (x - 12.7, y)); s.label("VUSB_IN", (x - 12.7, y), 180); out("DM_T", "J1", 4, 7.62)
s.text("Same numbers as U13 of the main board:\n1 GND, 2 D+, 3 VUSB_IN, 4 D-", 309.88, 182.88)
s.text("NC1 and NC2 stay open: the unused cable is parked there, away from the Teensy.\nU2 common pins stand 18 V, with or without supply (fault of the saddle ground).", 187.96, 210.82)
s.power("PWR_FLAG", 360.68, 208.28); s.power("GND", 360.68, 208.28)
s.power("PWR_FLAG", 373.38, 208.28); s.label("VSAD", (373.38, 208.28), 270); s.power("PWR_FLAG", 383.54, 208.28); s.label("VMUX", (383.54, 208.28), 270)
s.power("PWR_FLAG", 393.7, 208.28); s.power("+5V", 393.7, 208.28, 180)

# ---- 5. home sensors
s.frame(297.18, 20.32, 406.4, 132.08, "5. Home sensors (Homing kit) and wires to H1")
for ref, y, sig, t in (("J3", 45.72, "RA_SIG", "Right ascension sensor"), ("J4", 73.66, "DEC_SIG", "Declination sensor"), ("J5", 101.6, None, "To the holes H1 of the main board")):
    s.place(JST, "Conn_01x04_MountingPin", ref, "SM04B-SRSS-TB", 325.12, y, footprint=f"{NAME}:JST_SH_SM04B-SRSS-TB", fields={"LCSC": "C160404"}, mirror="y", refat=(318.77, y - 8.89), valat=(318.77, y - 6.35))
    s.text(t, 363.22, y - 1.27); a, b = s.pin(ref, 1), s.pin(ref, 2)
    s.wire(a, (a[0] + 17.78, a[1])); s.power("GND", a[0] + 17.78, a[1], 90); s.wire(b, (b[0] + 17.78, b[1])); s.power("+5V", b[0] + 17.78, b[1], 270)
    gnd(ref, "MP")
    if sig: s.nc(ref, 3); out(sig, ref, 4, 7.62)
    else: out("RA_SIG", ref, 3, 7.62); out("DEC_SIG", ref, 4, 7.62)
s.text("J5: 1 GND to H1.1, 2 +5 V to H1.7,\n3 RA to H1.3, 4 DEC to H1.4\nAll four wires, contact to contact", 363.22, 107.95)
s.place("Mechanical", "MountingHole", "H1", "M3", 345.44, 218.44, 0, f"{NAME}:M3_hole", refat=(348.0, 217.17), valat=(348.0, 219.71), bom=False)
s.save(os.path.join(HERE, NAME + ".kicad_sch"))
write_lib(os.path.join(HERE, NAME + ".kicad_sym"), OWN)
