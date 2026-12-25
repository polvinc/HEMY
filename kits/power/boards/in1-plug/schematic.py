#!/usr/bin/env python3
"""Write the schematic of the IN1 plug board (Power kit): in1plug.kicad_sch.

PROTOTYPE: this board has never been made or tested.
The board (build.py) takes its nets, parts and LCSC numbers from this schematic: change them here only.
"""
import os
from schwrite import Sheet

HERE = os.path.dirname(os.path.abspath(__file__)); NAME = "in1plug"
s = Sheet(NAME, "IN1 plug board: 12 V input of the main board", "A", "2026-12-25",
          ["PROTOTYPE: never made, never tested. Calculated only.", "Power kit. Plugs into IN1 of the main board."], paper="A4")
s.frame(12.7, 20.32, 284.48, 109.22, "12 V from the fuse board (W3, after fuse F2) to IN1 of the main board")
s.place("Connector_Generic_MountingPin", "Conn_01x02_MountingPin", "J2", "205338-0002", 38.1, 55.88, footprint=f"{NAME}:Pico-Lock_205338-0002", fields={"LCSC": "C17575002"}, mirror="y", refat=(30.48, 46.99), valat=(30.48, 49.53))
x, y = s.pin("J2", 1); s.wire((x, y), (50.8, y), (220.98, y)); s.label("+12V_IN", (63.5, y)); yg = 78.74
x2, y2 = s.pin("J2", 2); s.wire((x2, y2), (x2 + 2.54, y2), (x2 + 2.54, yg), (53.34, yg), (63.5, yg), (223.52, yg)); mp = s.pin("J2", "MP"); s.wire(mp, (mp[0], yg), (x2 + 2.54, yg))
s.power("GND", 63.5, yg); s.power("PWR_FLAG", 50.8, y, 0); s.power("PWR_FLAG", 53.34, yg, 180)
s.place("Device", "D_Schottky", "D1", "SS54", 91.44, 67.31, 270, f"{NAME}:D_SMA", {"LCSC": "C22452"}, refat=(95.25, 66.04), valat=(95.25, 68.58))
s.wire(("D1", 1), (91.44, y)); s.wire(("D1", 2), (91.44, yg))
s.place("Device", "C_Polarized", "C1", "47uF 35V", 124.46, 67.31, 0, f"{NAME}:CP_Elec_5x5.8", {"LCSC": "C193627"}, refat=(128.27, 66.04), valat=(128.27, 68.58))
s.wire(("C1", 1), (124.46, y)); s.wire(("C1", 2), (124.46, yg))
s.place("Device", "C", "C2", "10uF 50V", 157.48, 67.31, 0, f"{NAME}:C_1206_3216Metric", {"LCSC": "C531431"}, refat=(161.29, 66.04), valat=(161.29, 68.58))
s.wire(("C2", 1), (157.48, y)); s.wire(("C2", 2), (157.48, yg))
s.place("Connector_Generic", "Conn_01x02", "J1", "TSW-102-07-G-S", 233.68, 63.5, 0, f"{NAME}:Header_1x2_to_IN1", {"LCSC": "C7402729"}, refat=(238.76, 63.5), valat=(238.76, 66.04))
a, b = s.pin("J1", 1), s.pin("J1", 2)
s.wire((220.98, y), (220.98, b[1]), b); s.wire((223.52, yg), (223.52, a[1]), a)
s.text("J2: lead soldered on W3 of the fuse board\n1  + 12 V, after fuse F2\n2  ground", 15.24, 34.29)
s.text("D1: if + and - of the lead are swapped on W3,\nit short-circuits the lead. Last resort only:\ncheck the polarity at 0.5 A first, see README.md.", 76.2, 86.36)
s.text("C1 stops the voltage peak when the supply is plugged in.\nNever fit C2 without C1.", 139.7, 86.36)
s.text("J1: same numbers as IN1 of the main board\n1  ground, 2  + 12 V", 226.06, 45.72)
s.frame(12.7, 114.3, 284.48, 165.1, "Key pins: joined to nothing. They only stop the board when it is not in the right place")
for ref, n, x, t, v, l in (("K1", 1, 50.8, "U13, H2: lands on the plastic\nbetween the contacts of the other row", "PZ254V-11-01P", "C492400"), ("K2", 2, 127.0, "U13, H2: lands on the outer wall of the other row\nPin 2 (the one farthest from K3) is cut to 3 mm:\nit must not bridge the legs of PS1", "PZ254V-11-02P", "C492401"),
                       ("K3", 2, 203.2, "IN1 turned: lands on the switch PS1\nIN1 one contact off: lands on IN1 or on the coil", "PZ254V-11-02P", "C492401")):
    s.place("Connector_Generic", f"Conn_01x{n:02d}", ref, v, x, 134.62, 0, f"{NAME}:Key_1x{n}", {"LCSC": l}, refat=(x + 5.08, 133.35), valat=(x + 5.08, 135.89))
    for i in range(n): s.nc(ref, i + 1)
    s.text(t, x - 25.4, 146.05)
s.save(os.path.join(HERE, NAME + ".kicad_sch"))
