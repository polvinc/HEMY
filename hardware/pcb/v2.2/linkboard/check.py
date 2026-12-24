#!/usr/bin/env python3
"""Check the link board: nets against a list written by hand, position of the plug, USB pair, parts list, margins.
Run with KiCad's Python after build.py. Limits come from the data sheets, quoted in README.md."""
import csv, math, os, sys
import pcbnew
HERE = os.path.dirname(os.path.abspath(__file__)); bad = []
b = pcbnew.LoadBoard(os.path.join(HERE, "linkboard.kicad_pcb"))
at = lambda v: (v.x / 1e6 - 106.2, 86.0 - v.y / 1e6)


def ok(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond: bad.append(msg)


# written by hand from the pin tables of the data sheets, not from the schematic
WANT = {
    "GND": "J1.1 J2.5 J2.MP J3.1 J3.MP J4.1 J4.MP J5.1 J5.MP U1.2 U2.3 Q1.2 D2.2 F1.2 R2.2 R4.2 R5.2 R6.2 C1.2 C2.2 C4.2 C5.2 C6.2 C7.2 TP2.1",
    "VSAD": "J2.1 U1.1 C1.1 R6.1 R8.1", "CGND": "J2.4 F1.1 D2.1 C5.1 R11.2", "DM_S": "J2.2 U2.6", "DP_S": "J2.3 U2.10",
    "DP_T": "J1.2 U2.2", "DM_T": "J1.4 U2.4", "VUSB_IN": "J1.3 D1.1 R1.1 R5.1 R7.2", "LDO_O": "U1.5 D1.2 C2.1 C3.1 R3.1", "FB": "U1.4 R1.2 R2.1 C3.2",
    "SEL": "R3.2 R4.1 U2.1 U2.5", "VMUX": "R7.1 C4.1 U2.8", "EN": "U1.3 R8.2 R9.2 R10.1 C6.1 Q1.3 TP1.1", "QB": "Q1.1 R11.1 C7.1",
    "+5V": "J3.2 J4.2 J5.2 R9.1", "RA_SIG": "J3.4 J5.3 R10.2", "DEC_SIG": "J4.4 J5.4"}
got = {}
for f in b.GetFootprints():
    for p in f.Pads():
        n = p.GetNetname().lstrip("/")
        if n and not n.startswith("unconnected"): got.setdefault(n, set()).add(f"{f.GetReference()}.{p.GetNumber()}")
diff = {k: (set(WANT.get(k, "").split()) ^ got.get(k, set())) for k in {*WANT, *got}}; diff = {k: sorted(v) for k, v in diff.items() if v}
ok(not diff, "every pad is on the net of the list written by hand" + (f" {diff}" if diff else ""))
b.BuildConnectivity(); ok(b.GetConnectivity().GetUnconnectedCount(False) == 0, "no connection is missing")
F = {f.GetReference(): f for f in b.GetFootprints()}
U13 = {"1": (2.48, -7.27), "2": (2.48, -4.73), "3": (5.02, -7.27), "4": (5.02, -4.73)}      # main board, read in its Gerber files
ok(all(math.dist(at(F["J1"].FindPadByNumber(k).GetPosition()), v) < 0.001 for k, v in U13.items()) and F["J1"].IsFlipped(), "J1 is under U13 of the main board, pin for pin, on the side that faces it")
ok(math.dist(at(F["H1"].GetPosition()), (23.0, -5.0)) < 0.001, "the screw hole is under the hole of the main board")
board = {r: (f.GetValue(), next((x.GetText() for x in f.GetFields() if x.GetName() == "LCSC"), ""), "back" if f.IsFlipped() else "front") for r, f in F.items() if r not in ("H1", "TP1", "TP2")}
bom = {d.strip(): (r["Value"], r["LCSC"], r["Side"]) for r in csv.DictReader(open(os.path.join(HERE, "linkboard-bom.csv"))) for d in r["Ref"].split(",")}
ok(bom == board, "the parts list has the same parts, values, LCSC numbers and sides as the board")
for r in csv.DictReader(open(os.path.join(HERE, "linkboard-bom.csv"))): ok(int(r["Quantity"]) == len(r["Ref"].split(",")), "quantity of " + r["Ref"]) if int(r["Quantity"]) != len(r["Ref"].split(",")) else None

# ---- USB pair
L = {n: sum(t.GetLength() / 1e6 for t in b.GetTracks() if t.GetNetname() == "/" + n and t.GetClass() != "PCB_VIA") for n in ("DP_S", "DM_S", "DP_T", "DM_T")}
dp, dm = L["DP_S"] + L["DP_T"], L["DM_S"] + L["DM_T"]
print(f"     USB pair: D+ {dp:.1f} mm, D- {dm:.1f} mm; on the Teensy side {L['DP_T']:.1f} and {L['DM_T']:.1f} mm")
ok(abs(dp - dm) < 3.8 and max(L["DP_T"], L["DM_T"]) < 8, "the two USB wires differ by less than 3.8 mm (25 ps), and less than 8 mm stays on the Teensy when the switch is open")
plane = {l: next(z.GetFilledPolysList(l) for z in b.Zones() if z.IsOnLayer(l) and z.GetNetname() == "GND") for l in (pcbnew.In1_Cu, pcbnew.In2_Cu)}
hole = 0
for t in b.GetTracks():
    if t.GetClass() == "PCB_VIA" or t.GetNetname() not in ("/DP_S", "/DM_S", "/DP_T", "/DM_T"): continue
    ref = plane[pcbnew.In1_Cu if t.GetLayer() == pcbnew.F_Cu else pcbnew.In2_Cu]; s, e = t.GetStart(), t.GetEnd()
    for i in range(41):
        q = pcbnew.VECTOR2I(int(s.x + (e.x - s.x) * i / 40), int(s.y + (e.y - s.y) * i / 40))
        own = any(math.dist(at(q), at(v.GetPosition())) < 0.75 for v in b.GetTracks() if v.GetClass() == "PCB_VIA" and v.GetNetname() == t.GetNetname()) or any(math.dist(at(q), at(F["J1"].FindPadByNumber(k).GetPosition())) < 1.25 for k in "1234")
        if not own and not ref.Contains(q): hole += 1
ok(hole == 0, "the ground plane next to the USB pair has no gap, apart from the holes of the pair itself")
ok(not [t for t in b.GetTracks() if t.GetClass() != "PCB_VIA" and t.GetLayer() == pcbnew.In1_Cu], "no track in the first inner plane")
ok(max(at(p.GetBoundingBox().GetCenter())[0] for r, f in F.items() if f.IsFlipped() and r != "J1" for p in f.Pads()) < 17, "no part on the back beyond x = 17, where the cable tie of the motor wires lies")

# ---- electrical margins
vfb, r1, r2, tol = (1.22, 1.24, 1.26), 24e3, 9.1e3, 0.0015
v = [f * (1 + r1 * (1 + s * tol) / (r2 * (1 - s * tol))) for f, s in zip(vfb, (-1, 0, 1))]
print(f"     feed of the Teensy USB pin: {v[0]:.2f} / {v[1]:.2f} / {v[2]:.2f} V (lowest / normal / highest)")
ok(v[0] >= 4.40 and v[2] <= 5.5, "feed inside 4.40 V to 5.5 V, the range of the i.MX RT1062")
i5 = 0.0525 + 5 / 2200; port = 4.75 - i5 * (0.427 * 2 + 8 * 0.04)      # 2 m of 28 AWG cable, 8 contacts of 40 milliohm, both USB inputs of the Teensy at their maximum
print(f"     a computer on the main socket at its lowest legal voltage gives {port:.2f} V after 2 m of thin cable")
ok(port > v[2] + 0.03, "that is above the highest feed: the regulator stops and the data switch opens")
sel = [(x + vf) * 680 * k / (680 * k + 330 / k) for x, vf, k in ((v[0], 0.15, 0.99), (v[2], 0.40, 1.01))]
print(f"     SEL closed {sel[0]:.2f} to {sel[1]:.2f} V, open {50e-6 * 680 * 1000:.0f} mV with 50 uA of diode leakage")
ok(sel[0] > 1.45 and sel[1] < 5.5 and 50e-6 * 680 < 0.5, "SEL is above 1.45 V when closed and below 0.5 V when open")
en_on = 4.75 * (33e3 * 0.99) / (33e3 * 0.99 + 10e3 * 1.01); en_off = 5.5 * 37.5e3 / (37.5e3 + 1e6 * 0.99)
print(f"     EN: mount on {en_on:.2f} V at least, mount off {en_off:.2f} V at most")
ok(en_on > 0.9 and en_off < 0.4, "EN above 0.9 V with the mount on, below 0.4 V with the mount off and the H1 wires fitted")
need = v[1] + 0.25 + 0.05; print(f"     the saddle must bring {need:.2f} V at J2 for a regulated feed; lower, the feed follows it")
sys.exit(1 if bad else 0)
