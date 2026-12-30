#!/usr/bin/env python3
"""Read saddleusb.kicad_pcb back and prove the points that matter. Writes netlist.md.
Nothing here comes from build.py: every fact is taken from the saved board file.
Run with the Python of KiCad 10 (see build.py). Exit code 1 if any check fails."""
import heapq, math, os, sys
from collections import defaultdict
import pcbnew
HERE = os.path.dirname(os.path.abspath(__file__))
b = pcbnew.LoadBoard(os.path.join(HERE, "saddleusb.kicad_pcb"))
mm = pcbnew.ToMM
XY = lambda p: (round(mm(p.x) - 100, 4), round(50 - mm(p.y), 4))     # saddle axes
F, B = pcbnew.F_Cu, pcbnew.B_Cu
bad = []
def ok(c, msg):
    print(("PASS  " if c else "FAIL  ") + msg)
    proofs.append(("PASS" if c else "FAIL", msg))
    if not c: bad.append(msg)
proofs = []

pins, val, pos = {}, {}, {}
for fp in b.GetFootprints():
    r = fp.GetReference(); val[r] = fp.GetValue()
    pos[r] = XY(fp.GetPosition()) + (fp.GetOrientationDegrees(), "top" if fp.GetLayer() == F else "bottom")
    for p in fp.Pads():
        if p.GetNumber(): pins.setdefault(r, {}).setdefault(p.GetNumber(), []).append((p.GetNetname(), XY(p.GetPosition())))
net = lambda r, n: {x[0] for x in pins[r][n]}
nets = defaultdict(set)
for r in pins:
    for n in pins[r]:
        for x in pins[r][n]: nets[x[0]].add(f"{r}.{n}")

# ---- the traps
ok(net("U1", "5") == {"VUSB"}, "U1 pin 5 is on VUSB (after the diode), not on VBUS_C")
ok(net("U1", "2") == {"GND"} and net("U1", "1") == net("U1", "6") == {"D+"} and net("U1", "3") == net("U1", "4") == {"D-"},
   "U1: 1 and 6 = D+, 3 and 4 = D-, 2 = GND")
ok(nets["CC1"] == {"J1.A5", "R1.1"} and net("R1", "2") == {"GND"}, "CC1: J1.A5 to R1 to GND, nothing else on the net")
ok(nets["CC2"] == {"J1.B5", "R2.1"} and net("R2", "2") == {"GND"}, "CC2: J1.B5 to R2 to GND, nothing else on the net")
ok(val["R1"].startswith("5.1k") and val["R2"].startswith("5.1k"), "R1 and R2 are 5.1 kohm")
ok(net("D1", "2") == {"VBUS_C"} and net("D1", "1") == {"VUSB"}, "D1: anode (pin 2) on VBUS_C, cathode (pin 1) on VUSB")
d1 = next(f for f in b.GetFootprints() if f.GetReference() == "D1")
mid = d1.GetPosition().x; k = pins["D1"]["1"][0][1][0]
bar = [XY(s.GetStart())[0] for s in d1.GraphicalItems() if s.GetLayer() == pcbnew.F_SilkS and s.GetClass() == "PCB_SHAPE"
       and s.GetShape() == pcbnew.SHAPE_T_SEGMENT and s.GetStart().x == s.GetEnd().x]
ok(len(bar) == 1 and (bar[0] - XY(d1.GetPosition())[0]) * (k - XY(d1.GetPosition())[0]) > 0, "D1: the bar printed on the board is on the cathode side")
ok(nets["BRAID"] == {"P1.1", "C2.1"} and net("C2", "2") == {"GND"}, "BRAID: only P1 and C2.1; C2.2 on GND, so the capacitor is the only link")
order = [("P1", "BRAID"), ("P2", "GND"), ("P3", "D+"), ("P4", "D-"), ("P5", "VUSB")]
ok(all(net(p, "1") == {n} and pos[p][:2] == (-10.4, -40.0 + 2 * i) for i, (p, n) in enumerate(order)),
   "Cable pads P1 BRAID, P2 GND, P3 D+, P4 D-, P5 VUSB at x = -10.4, y = -40, -38, -36, -34, -32")
ok(net("J1", "A6") == net("J1", "B6") == {"D+"} and net("J1", "A7") == net("J1", "B7") == {"D-"}, "J1: A6 and B6 on D+, A7 and B7 on D-")
ok(all(net("J1", n) == {"VBUS_C"} for n in ("A4", "A9", "B4", "B9")), "J1: A4, A9, B4, B9 on VBUS_C")
ok(all(net("J1", n) == {"GND"} for n in ("A1", "A12", "B1", "B12", "SH")), "J1: A1, A12, B1, B12 and shell on GND")
ok(net("J1", "A8") == net("J1", "B8") == {""}, "J1: A8 and B8 not connected")
ok(net("JP1", "1") == {"VBUS_C"} and net("JP1", "2") == {"VUSB"}, "JP1 sits across D1 (open unless bridged with solder)")
ok(nets["VBUS_C"] == {"J1.A4", "J1.A9", "J1.B4", "J1.B9", "R3.1", "D1.2", "JP1.1"} and net("R3", "2") == {"GND"}, "R3 (1 kohm) from VBUS_C to GND")
ok(net("C1", "1") == {"VUSB"} and net("C1", "2") == {"GND"}, "C1 from VUSB to GND")
ok(not any("12" in n for n in nets), "No 12 V net on the board")

# ---- copper: real joints, not only net names
b.BuildConnectivity()
ok(b.GetConnectivity().GetUnconnectedCount(False) == 0, "0 unconnected items, with R4 counted as a closed link between its two pads")
# KiCad hides the gap that R4 closes. Take R4 off a copy of the board: exactly one gap must appear, on VUSB.
b2 = pcbnew.LoadBoard(os.path.join(HERE, "saddleusb.kicad_pcb"))
b2.Delete(next(f for f in b2.GetFootprints() if f.GetReference() == "R4")); b2.BuildConnectivity()
u5 = next(p for f in b2.GetFootprints() if f.GetReference() == "U1" for p in f.Pads() if p.GetNumber() == "5")
mates = [p for p in b2.GetConnectivity().GetConnectedPads(u5) if p.GetParentFootprint().GetReference() != "U1"]
ok(b2.GetConnectivity().GetUnconnectedCount(False) <= 1 and not mates,
   "R4 MUST BE FITTED: without it U1 pin 5 is joined to nothing. Every other net is one piece of copper")
tracks = [t for t in b.GetTracks() if t.GetClass() == "PCB_TRACK"]
ok(all(t.GetLayer() == F for t in tracks), "No track on the bottom side: it is all ground plane")
ok(not [v for v in b.GetTracks() if v.GetClass() == "PCB_VIA" and v.GetNetname() != "GND"], "No via on D+, D- or any other signal: all vias are GND")
gz = {z.GetLayer(): z.GetFilledPolysList(z.GetLayer()) for z in b.Zones() if not z.GetIsRuleArea()}
ok(gz[B].OutlineCount() == 1, "Bottom ground plane is one single piece, area %.0f mm2" % (gz[B].Area() / 1e12))
def seglen(t): return math.hypot(*(p - q for p, q in zip(XY(t.GetStart()), XY(t.GetEnd()))))
tot, miss = 0, []
for t in tracks:
    if t.GetNetname() not in ("D+", "D-"): continue
    a, c = t.GetStart(), t.GetEnd(); L = seglen(t); n = max(1, int(L / 0.05)); w = t.GetWidth()
    ux, uy = (c.x - a.x) / math.hypot(c.x - a.x, c.y - a.y), (c.y - a.y) / math.hypot(c.x - a.x, c.y - a.y)
    for i in range(n + 1):
        px, py = a.x + (c.x - a.x) * i / n, a.y + (c.y - a.y) * i / n
        tot += 1
        if not all(gz[B].Contains(pcbnew.VECTOR2I(int(px - uy * w / 2 * s), int(py + ux * w / 2 * s))) for s in (-1, 0, 1)):
            miss.append(XY(pcbnew.VECTOR2I(int(px), int(py))))
far = [q for q in miss if min(math.hypot(q[0] + 10.4, q[1] + yy) for yy in (34, 36, 38)) > 1.25]
xs = [q[0] for q in miss]
ok(not far, "Ground plane present under the full width of D+ and D-, except within 1.25 mm of the centre of cable pads P2, P3, P4 "
   f"({len(miss)} of {tot} sample points, all at x < {max(xs) if xs else 0:.2f})")

def path(netname, a, z):
    g = defaultdict(list)
    for t in tracks:
        if t.GetNetname() == netname:
            p, q = XY(t.GetStart()), XY(t.GetEnd()); g[p].append((q, seglen(t))); g[q].append((p, seglen(t)))
    h, seen = [(0, a)], set()
    while h:
        d, u = heapq.heappop(h)
        if u == z: return d
        if u in seen: continue
        seen.add(u)
        for v, l in g[u]: heapq.heappush(h, (d + l, v))
    return None
lp = path("D+", pins["J1"]["B6"][0][1], pins["P3"]["1"][0][1]); ln = path("D-", pins["J1"]["A7"][0][1], pins["P4"]["1"][0][1])
lb = path("D-", pins["J1"]["B7"][0][1], pins["P4"]["1"][0][1])
ok(lp and ln and abs(lp - ln) < 5, f"Track length J1 to cable pads: D+ {lp:.1f} mm, D- {ln:.1f} mm from A7 and {lb:.1f} mm from B7")

# ---- the M2 screws also cross the 12 V board: nothing here may touch their head, nut or washer (5 mm, radius 2.65 with play)
for h in ("H1", "H2"):
    c = next(f for f in b.GetFootprints() if f.GetReference() == h).GetPosition()
    d = [math.sqrt(gz[F].SquaredDistance(c, False)) / 1e6]
    for t in b.GetTracks():
        if t.IsOnLayer(F):
            seg = pcbnew.SEG(t.GetStart(), t.GetEnd()); d.append(seg.Distance(c) / 1e6 - mm(t.GetWidth(F) if t.GetClass() == "PCB_VIA" else t.GetWidth()) / 2)
    d += [math.hypot(p.GetPosition().x - c.x, p.GetPosition().y - c.y) / 1e6 - max(mm(p.GetSize(F).x), mm(p.GetSize(F).y)) / 2
          for f in b.GetFootprints() for p in f.Pads() if p.GetNumber() and p.IsOnLayer(F)]
    ok(min(d) >= 2.7, f"{h}: nearest copper on the parts side is {min(d):.2f} mm from the screw axis (a 5 mm washer reaches 2.65 mm)")

# ---- the parts list is written by hand: compare it with the board
import csv
bom = {}
for row in csv.DictReader(open(os.path.join(HERE, "saddleusb-bom.csv"))):
    if row["Quantity"] != "0" and row["Designator"] != "PCB":
        refs = row["Designator"].split(","); bom.update({r: row["Comment"] for r in refs})
        ok(len(refs) == int(row["Quantity"]), f"Parts list: quantity of {row['Designator']} is {row['Quantity']}")
fitted = {f.GetReference() for f in b.GetFootprints() if not f.GetAttributes() & pcbnew.FP_EXCLUDE_FROM_BOM}
ok(set(bom) == fitted, "Parts list: same parts as the board (" + ", ".join(sorted(fitted)) + ")")

# ---- widths and heating (IPC-2221, outer layer, 35 um copper)
def rise(i, w, t=0.035): return (i / (0.048 * (w * t / 0.0254 ** 2) ** 0.725)) ** (1 / 0.44)
wid = {n: sorted({mm(t.GetWidth()) for t in tracks if t.GetNetname() == n}) for n in ("VBUS_C", "VUSB", "GND", "BRAID", "D+", "D-", "CC1", "CC2")}
print("track widths (mm):", wid)
for n, w in (("VBUS_C bridge under J1", 0.25), ("VBUS_C", 0.5), ("VUSB", 0.4), ("GND contact link", 0.4)):
    print(f"  {n}: {w} mm, rise at 0.1 A {rise(.1, w):.2f} C, 0.5 A {rise(.5, w):.1f} C, 1 A {rise(1, w):.0f} C, 3 A {rise(3, w):.0f} C")
bb = b.GetBoardEdgesBoundingBox()
print("outline box (centre of edge line):", XY(pcbnew.VECTOR2I(bb.GetLeft(), bb.GetBottom())), XY(pcbnew.VECTOR2I(bb.GetRight(), bb.GetTop())),
      "thickness", mm(b.GetDesignSettings().GetBoardThickness()))
for r in sorted(pos): print("  %-4s %-14s x %7.3f  y %8.3f  rot %6.1f  %s" % ((r, val[r]) + pos[r]))
j = next(f for f in b.GetFootprints() if f.GetReference() == "J1")
for p in j.Pads():
    if p.GetNumber() in ("SH", ""): print("   J1", p.GetNumber() or "peg", XY(p.GetPosition()), "hole", mm(p.GetDrillSize().x), "x", mm(p.GetDrillSize().y))

with open(os.path.join(HERE, "netlist.md"), "w") as f:
    f.write("# Saddle USB-C board (Saddle kit): netlist read back from saddleusb.kicad_pcb\n\n"
            "**Prototype. This board has never been made or tested.** Written by check.py from the saved board file.\n\n"
            "## By net\n\n| Net | Pads |\n|---|---|\n")
    key = lambda s: (s.split(".")[0], s.split(".")[1][0], int("".join(c for c in s.split(".")[1] if c.isdigit()) or 0))
    for n in ("VBUS_C", "VUSB", "D+", "D-", "CC1", "CC2", "BRAID", "GND", ""):
        f.write(f"| {n or 'not connected'} | {', '.join(sorted(nets[n], key=key))} |\n")
    f.write("\nR4 is a 0 ohm link: both pads are VUSB. It carries VUSB over the D+ track to U1 pin 5. **R4 must be fitted**: in copper alone, VUSB is two separate pieces.\n\n"
            "## By part\n\n| Ref | Value | Pads |\n|---|---|---|\n")
    for r in sorted(pins):
        f.write(f"| {r} | {val[r]} | " + ", ".join(f"{n} = {'/'.join(sorted(net(r, n))) or 'not connected'}" for n in sorted(pins[r], key=lambda q: key('x.' + q))) + " |\n")
    f.write("\n## Checks made on the board file\n\n" + "".join(f"- {a}: {m}\n" for a, m in proofs))
    f.write("""
## Soldering by hand

1. J1 first. Solder paste and a hot plate or hot air is the easy way. With an iron: flux, tack the shell stakes, then the contacts, then remove bridges with braid.
2. Then U1, D1 (bar towards the letter K), R1 to R4, C1, C2. The large ground areas are joined to the pads by thin spokes, so a normal iron is enough.
3. JP1: **leave it open with the PCB09 adapter**, because D1 is then the only part that blocks a 5 V coming back. **Close it with solder with the link board of the v2.0 kit** (../linkboard): the Teensy would otherwise get too little voltage. **HEMY v2.1: open.**
   Fit R4 too: it is a 0 ohm link, not an option. Without it U1 no longer clamps to the 5 V line.
4. The shell stakes of J1 must not stick out under the board, or it will not lie flat in the drawer. Cut and file the solder flush, or use the version with short stakes, USB4105-GF-A-060 (same pads).
5. Cable wires go in from the top (parts side). Solder on top and cut them flush underneath: the drawer in the CAD leaves only 0.5 mm there.
6. Before use, with an ohmmeter and nothing plugged in: +5V, D+, D-, GND and BRAID must not touch each other. VBUS_C (R3, end nearest R2) to GND reads about 1 kohm.
""")
sys.exit(1 if bad else 0)
