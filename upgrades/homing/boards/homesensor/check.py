#!/usr/bin/env python3
"""Check the home sensor board: nets against the written netlist, parts list, positions, and the electrical margins.
Run with KiCad's Python after build.py. Every figure used below is a data sheet limit, quoted in README.md."""
import csv, os, sys
import pcbnew
HERE = os.path.dirname(os.path.abspath(__file__))
b = pcbnew.LoadBoard(os.path.join(HERE, "homesensor.kicad_pcb"))
bad = []


def ok(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond: bad.append(msg)


WANT = {
    "GND": "U1.K U1.E U2.3 C1.2 D1.1 J1.1 J1.MP", "+5V": "R1.1 R2.1 C1.1 U2.5 J1.2", "LED_A": "R1.2 U1.A",
    "SENSE": "U1.C R2.2 U2.2", "BUF": "U2.4 R3.1 R4.1", "OUT": "R3.2 J1.4", "IND_A": "R4.2 D1.2"}
def second(name):                                  # U1.K on the first board is U11.K on the second
    ref, pin = name.split("."); return f"{ref[0]}{int(ref[1:]) + 10}.{pin}"


WANT.update({n + "_2": " ".join(second(x) for x in p.split()) for n, p in list(WANT.items())})
got = {}
for f in b.GetFootprints():
    for p in f.Pads():
        if p.GetNetname(): got.setdefault(p.GetNetname(), set()).add(f"{f.GetReference()}.{p.GetNumber()}")
ok({k: set(v.split()) for k, v in WANT.items()} == got, "every pad is on the net of the written netlist")
b.BuildConnectivity()
ok(b.GetConnectivity().GetUnconnectedCount(False) == 0, "no connection is missing")
board = {f.GetReference(): (f.GetValue(), next((x.GetText() for x in f.GetFields() if x.GetName() == "LCSC"), "")) for f in b.GetFootprints() if f.GetReference()[0] not in "HX"}
bom = {}
for r in csv.DictReader(open(os.path.join(HERE, "homesensor-bom.csv"))):
    for d in r["Designator"].split(","): bom[d.strip()] = (r["Comment"], r["LCSC Part #"])
ok(bom == board, "the parts list has the same parts, values and LCSC numbers as the board")
# positions used by upgrades/homing/cad/homing_kit.py: u, v from the lower left corner
P = {f.GetReference(): (round(f.GetPosition().x / 1e6 - 100, 3), round(50 - f.GetPosition().y / 1e6, 3)) for f in b.GetFootprints()}
WHERE = {"U1": (10.0, 3.2), "H1": (1.6, 5.6), "H2": (14.3, 5.6), "J1": (20.0, 3.1)}
ok(all(P[k] == v and P[f"{k[0]}{int(k[1:]) + 10}"] == (round(24 - v[0], 3), round(19.2 - v[1], 3)) for k, v in WHERE.items()), "sensor, holes and connector of both boards are where the 3D model puts them")
pos = os.path.join(HERE, "homesensor-pos.csv")
if os.path.exists(pos):                            # the library of JLCPCB draws the SOT-23-5 turned by half a turn
    rot = {r["Designator"]: int(r["Rotation"]) for r in csv.DictReader(open(pos))}
    ok(rot.get("U2") == 180 and rot.get("U12") == 0 and len(rot) == 2 * 9, "positions file: 18 parts, U2 and U12 turned for the library of JLCPCB")

# ---- electrical margins, 5 V +/- 5 %
R1, R2, R3 = 220.0, 47e3, 100.0
VTP = (2.19, 3.33); VTM = (1.51, 2.40)            # SN74LVC1G17, limits at 4.5 V and 5.5 V taken together
IC_MIN_15 = 300e-6; ICEO = 100e-9
IF = [(v - vf) / (R1 * k) for v, vf, k in ((4.75, 1.4, 1.01), (5.25, 1.1, 0.99))]
print(f"     emitter current {IF[0]*1e3:.1f} to {IF[1]*1e3:.1f} mA (limit 25 mA)")
ok(IF[1] < 25e-3, "emitter current below its limit")
ic = IC_MIN_15 * IF[0] / 15e-3 * 0.8               # minimum part, less than proportional: 20 % taken off
need = (5.25 - VTM[0]) / (R2 * 0.99)               # current that surely pulls the input below VT-
print(f"     weakest sensor in full light {ic*1e6:.0f} uA, needed {need*1e6:.0f} uA, margin x{ic/need:.2f}")
ok(ic / need > 1.4, "light is seen with the weakest sensor, with 40 % in hand for ageing and dust")
dark = 4.75 - ICEO * 100 * R2                      # leakage x100 for heat
ok(dark > VTP[1], f"dark is seen: input at {dark:.2f} V with 100 times the leakage of a cold part")
vo = [v * d * 3000 / (1500 + 3000 + R3) for v, d in ((4.75, 0.95), (5.25, 1.0))]
print(f"     level at the Teensy {vo[0]:.2f} to {vo[1]:.2f} V")
ok(vo[0] > 0.7 * 3.3 and vo[1] < 3.6, "high level is valid for the Teensy MicroMod (above 2.31 V, below 3.6 V)")
# ---- the same at 3.3 V, on the board FYSETC ERB V2.0: its sockets ENDSTOP and SENSOR give 3.3 V, and its inputs take no more
lo, hi, tp, tm = 3.2, 3.4, 2.2, 0.8                # rail; VT+ at most and VT- at least, SN74LVC1G17 at 3 V, all revisions of its data sheet
i3 = (lo - 1.4) / (R1 * 1.01); ic = IC_MIN_15 * i3 / 15e-3 * 0.8; need = (hi - tm) / (R2 * 0.99)
print(f"     at 3.3 V: emitter {i3*1e3:.1f} mA, weakest sensor {ic*1e6:.0f} uA, needed {need*1e6:.0f} uA, margin x{ic/need:.2f}")
ok(ic / need > 1.4, "at 3.3 V too, light is seen with 40 % in hand")
dark3 = lo - ICEO * 100 * R2
ok(dark3 > tp, f"at 3.3 V, dark is seen: input at {dark3:.2f} V")
ok((5.25 - 1.1) ** 2 / (R1 * 0.99) < 0.1, f"at 5 V, R1 has {(5.25 - 1.1) ** 2 / R1 * 1e3:.0f} mW, 100 mW at most")
tot = IF[1] + 5.25 / R2 + 5.25 / 4600 + (5.25 - 1.8) / 1000
print(f"     current of one board {tot*1e3:.0f} mA")
sys.exit(1 if bad else 0)
