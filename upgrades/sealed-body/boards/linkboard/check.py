#!/usr/bin/env python3
"""Check the link board: nets against a list written by hand, contacts over U13, IN1 and H1 of the main board, key pin, parts list, length of the USB pair.
Run with KiCad's Python after build.py."""
import csv, math, os, sys
import pcbnew
HERE = os.path.dirname(os.path.abspath(__file__)); bad = []
b = pcbnew.LoadBoard(os.path.join(HERE, "linkboard.kicad_pcb"))
at = lambda v: (100 - v.x / 1e6, 180 - v.y / 1e6)              # (y, z) in the axes of the mount, see placement.py


def ok(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond: bad.append(msg)


# by hand. D1.1 and D2.1 = cathode, C1.1 = +, Q1: 1 2 3 source, 4 gate, 5 6 7 8 drain
WANT = {"+12V_F2": "J7.2 Q1.1 Q1.2 Q1.3 R4.1 C4.1 D1.1", "+12V_SW": "Q1.5 Q1.6 Q1.7 Q1.8 R6.1 C1.1 C2.1 J2.2", "GATE": "Q1.4 R4.2 C4.2 R5.1", "BUTTON": "R5.2 J6.3", "LAMP": "R6.2 J6.2",
        "VUSB_IN": "J4.1 J1.3", "D-": "J4.2 J1.4", "D+": "J4.3 J1.2", "GND_CABLE": "J4.4 RT1.1",
        "GND": "J7.1 J6.1 D1.2 C1.2 C2.2 J2.1 J4.5 RT1.2 J1.1 J3.1 J3.2 J8.1 J9.1 C3.2 U1.1 U1.5 U1.7 U1.9 U1.12 D2.2 R7.2", "+5V": "J3.7 J3.8 J8.2 J9.2 R3.1 C3.1 U1.4 U1.10 U1.13 U1.14",
        "TXD_BASE": "J5.1 R1.1", "TX_H1": "R1.2 J3.4", "RXD_BASE": "J5.2 R2.1", "RX_IN": "R2.2 R3.2 U1.2 D2.1 R7.1", "RX_H1": "U1.3 J3.3", "RA_HOME": "J8.3 J3.5", "DEC_HOME": "J9.4 J3.6"}
got = {}
for f in b.GetFootprints():
    for p in f.Pads():
        n = p.GetNetname().lstrip("/")
        if n and not n.startswith("unconnected"): got.setdefault(n, set()).add(f"{f.GetReference()}.{p.GetNumber()}")
diff = {k: sorted(set(WANT.get(k, "").split()) ^ got.get(k, set())) for k in {*WANT, *got}}; diff = {k: v for k, v in diff.items() if v}
ok(not diff, "every pad is on the net of the list written by hand" + (f" {diff}" if diff else ""))
b.BuildConnectivity(); ok(b.GetConnectivity().GetUnconnectedCount(False) == 0, "no connection is missing")
F = {f.GetReference(): f for f in b.GetFootprints()}
# contacts of the main board PCB01, written by hand from its Gerber files and its test file (y, z)
MAIN = {"J1": {"1": (2.48, 111.50), "2": (2.48, 108.96), "3": (5.02, 111.50), "4": (5.02, 108.96)}, "J2": {"1": (20.45, 63.92), "2": (20.45, 66.46)},
        "J3": {str(2 * i + j + 1): (-1.35 - 1.27 * i, 107.72 + 1.27 * j) for i in range(4) for j in (0, 1)}}
H2 = [(y, 59.42 + 2.54 * i) for y in (2.73, 5.27) for i in range(4)]
for r, c in MAIN.items(): ok(F[r].IsFlipped() and all(math.dist(at(F[r].FindPadByNumber(k).GetPosition()), v) < 0.005 for k, v in c.items()), f"{r}: each contact is over the contact of the same number of the main board, on the side that faces it")
FRONT = {"U1", "Q1", "D1", "RT1", "C4", "R1", "R2", "R3", "R4", "R5", "R6", "R7", "H1", "H2", "H3"}
ok({r for r in F if not F[r].IsFlipped()} == FRONT, "connectors, C1, C2, C3 and D2 face the main board, the other parts face the motors")
for r, c in (("H1", (23.0, 109.23)), ("H2", (-23.0, 109.23))): ok(math.dist(at(F[r].GetPosition()), c) < 0.001, f"{r} is over the post of the main board")
# board shifted by whole contacts: wherever the + 12 V pin meets a contact, K1 must land on the plastic of IN1 (y 19.18..21.72, z 62.65..67.74), clear of its two holes
twelve, key = MAIN["J2"]["2"], at(F["K1"].Pads()[0].GetPosition()); live = [*MAIN["J1"].values(), *MAIN["J2"].values(), *H2]; free, stop = [], 0
for i in range(-3, 4):
    for j in range(-3, 4):
        if (i, j) == (0, 0): continue
        d = (2.54 * i, 2.54 * j); q = (twelve[0] + d[0], twelve[1] + d[1]); k = (key[0] + d[0], key[1] + d[1])
        if any(math.dist(q, c) < 1.0 for c in live):
            on = 19.18 < k[0] < 21.72 and 62.65 + .3 < k[1] < 67.74 - .3
            if on: stop += 1
            else: free.append((i, j))
ok(not free and stop == 1, f"board shifted by 1 to 3 contacts in 48 ways: the + 12 V pin meets a contact in {stop} of them, and there K1 lands on IN1 and stops the board {free or ''}")
# plugs: same family = same pitch. A housing of another pitch has its first two holes away from the pins: two contacts cannot go in. Calculated, not tried
P = {r: (F[r].GetFPIDAsString().split("JST_")[1][:2], sum(1 for p in F[r].Pads() if p.GetNumber()), round(math.dist(at(F[r].FindPadByNumber("1").GetPosition()), at(F[r].FindPadByNumber("2").GetPosition())), 2)) for r in ("J4", "J5", "J6", "J7", "J8", "J9")}
ok(P == {"J4": ("PA", 5, 2.0), "J5": ("PA", 2, 2.0), "J6": ("XH", 3, 2.5), "J7": ("XH", 2, 2.5), "J8": ("ZH", 3, 1.5), "J9": ("PH", 4, 2.0)}, "12 V and button: XH, pitch 2.5. USB and base: PA, 2.0. RA sensor: ZH, 1.5. DEC sensor: PH, 2.0")
hit = {f"plug of J7 in J6, {o} contact{'s' if o > 1 else ''} aside": [next(n for n, v in WANT.items() if f"J6.{o + i}" in v.split()) for i in (1, 2)] for o in (0, 1)}       # its contact 1 is ground, its contact 2 + 12 V
ok(all(v[1] in ("LAMP", "BUTTON") for v in hit.values()), f"if the 12 V plug is forced into J6, + 12 V only meets R5 or R6: {hit}")
L = lambda f: next((x.GetText() for x in f.GetFields() if x.GetName() == "LCSC"), "")
board = {r: (f.GetValue(), L(f), "back" if f.IsFlipped() else "front") for r, f in F.items() if r not in ("H1", "H2", "H3")}
rows = [r for r in csv.DictReader(open(os.path.join(HERE, "linkboard-bom.csv"))) if r["Side"] in ("front", "back")]
have = {d.strip(): (r["Comment"], r["LCSC Part #"], r["Side"]) for r in rows for d in r["Designator"].split(",")}
ok(have == board, "the parts list has the same parts, values, LCSC numbers and sides as the board" + ("" if have == board else f" {set(have.items()) ^ set(board.items())}"))
ok(all(int(r["Quantity"]) == len(r["Designator"].split(",")) for r in rows), "the quantities are right")
length = {n: sum(t.GetLength() for t in b.GetTracks() if t.GetNetname().lstrip("/") == n) / 1e6 for n in ("D+", "D-")}; vias = sum(1 for t in b.GetTracks() if t.GetClass() == "PCB_VIA" and t.GetNetname().lstrip("/") in length)
ok(abs(length["D+"] - length["D-"]) < 5 and not vias, f"USB pair: D+ {length['D+']:.1f} mm, D- {length['D-']:.1f} mm, no via")
bb = b.GetBoardEdgesBoundingBox(); print(f"     size {bb.GetWidth() / 1e6 - .05:.1f} x {bb.GetHeight() / 1e6 - .05:.1f} mm, {len(F) - 3} parts")
sys.exit(1 if bad else 0)
