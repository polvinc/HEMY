#!/usr/bin/env python3
"""Check the IN1 plug board: nets against a list written by hand, place of the pins over IN1, key pins, parts list.
Run with KiCad's Python after build.py. Writes the copper of the board to $WORK/copper.json for check_current.py."""
import csv, json, math, os, sys
import pcbnew
HERE = os.path.dirname(os.path.abspath(__file__)); bad = []
b = pcbnew.LoadBoard(os.path.join(HERE, "in1plug.kicad_pcb"))
at = lambda v: (v.x / 1e6 - 70, v.y / 1e6 - 120)              # axes of the mount, see placement.py


def ok(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond: bad.append(msg)


WANT = {"+12V_IN": "J2.1 J1.2 C1.1 C2.1 D1.1", "GND": "J2.2 J2.MP J1.1 C1.2 C2.2 D1.2"}      # by hand. D1.1 = cathode, C1.1 = +
got = {}
for f in b.GetFootprints():
    for p in f.Pads():
        n = p.GetNetname().lstrip("/")
        if n and not n.startswith("unconnected"): got.setdefault(n, set()).add(f"{f.GetReference()}.{p.GetNumber()}")
diff = {k: sorted(set(WANT.get(k, "").split()) ^ got.get(k, set())) for k in {*WANT, *got}}; diff = {k: v for k, v in diff.items() if v}
ok(not diff, "every pad is on the net of the list written by hand" + (f" {diff}" if diff else ""))
b.BuildConnectivity(); ok(b.GetConnectivity().GetUnconnectedCount(False) == 0, "no connection is missing")
F = {f.GetReference(): f for f in b.GetFootprints()}
IN1 = {"1": (41.814, -2.554), "2": (39.274, -2.554)}            # 1 = ground, 2 = + 12 V: main board, read in its Gerber files and in its test file
ok(all(math.dist(at(F["J1"].FindPadByNumber(k).GetPosition()), v) < 0.001 for k, v in IN1.items()) and F["J1"].IsFlipped(), "J1 is under IN1, contact for contact, on the side that faces the main board")
ok(all(F[r].IsFlipped() for r in ("K1", "K2", "K3", "C1", "C2", "D1")) and not F["J2"].IsFlipped(), "key pins, capacitors and diode face the main board, J2 faces the motors")
pins = {f"{r}.{p.GetNumber()}": at(p.GetPosition()) for r in ("J1", "K1", "K2", "K3") for p in F[r].Pads()}
ok(all(not p.GetNetname() or p.GetNetname().startswith("unconnected") for r in ("K1", "K2", "K3") for p in F[r].Pads()), "the five key pins are joined to nothing")

# Not covered: the 1x8 sockets of a motor driver that was taken out. The board can go in there: see README.md.
# Sockets with two rows, contacts 2.54 mm apart. Wherever the + 12 V pin of J1 meets a contact, a key pin must land on plastic:
# clear of every hole (1.4 mm wide at most) and over the body of the socket by 0.4 mm at least.
# K2.2 is cut to 3 mm. It does not count there: it only stops the board when the ground pin is alone in a contact, 3 mm before home.
SOCK = {"U13": (2, 2), "H2": (4, 2)}; free, half = [], 0
for name, (nx, ny) in SOCK.items():
    C = [(2.54 * i, 2.54 * j) for i in range(nx) for j in range(ny)]; tried = 0
    for a in range(4):
        rot = lambda q: [q, (-q[1], q[0]), (-q[0], -q[1]), (q[1], -q[0])][a]
        for h in C:
            for ref in ("J1.1", "J1.2"):
                o = pins[ref]; put = {k: tuple(u + w for u, w in zip(rot((v[0] - o[0], v[1] - o[1])), h)) for k, v in pins.items()}; hit = 0; tried += 1; live = any(math.dist(put["J1.2"], c) < 0.1 for c in C)
                for k, (x, y) in put.items():
                    over = min(min(x + .32, 2.54 * (nx - 1) + 1.27) - max(x - .32, -1.27), min(y + .32, 2.54 * (ny - 1) + 1.27) - max(y - .32, -1.27))      # width of the pin that lies over the body
                    if k[0] == "K" and not (live and k == "K2.2") and min(max(abs(x - c[0]), abs(y - c[1])) for c in C) > 0.7 + 0.32: hit = max(hit, over)
                if live:
                    if hit < 0.4: free.append((name, a * 90, h, ref, round(hit, 2)))
                elif hit < 0.3: half += 1
    print(f"     {name}: {tried} wrong places tried")
ok(not free, "in U13 and in H2, a key pin lands on plastic wherever the + 12 V pin meets a contact: the board stops before the pins go in" + (f" {free}" if free else ""))
if half: print(f"     NOTE  {half} places where the ground pin alone, at a corner of the socket, is stopped by less than 0.3 mm of plastic")

L = lambda f: next((x.GetText() for x in f.GetFields() if x.GetName() == "LCSC"), "")
board = {r: (f.GetValue(), L(f), "back" if f.IsFlipped() else "front") for r, f in F.items()}
rows = list(csv.DictReader(open(os.path.join(HERE, "in1plug-bom.csv"))))
ok({d.strip(): (r["Comment"], r["LCSC Part #"], r["Side"]) for r in rows for d in r["Designator"].split(",")} == board, "the parts list has the same parts, values, LCSC numbers and sides as the board")
ok(all(int(r["Quantity"]) == len(r["Designator"].split(",")) for r in rows), "the quantities are right")

poly = lambda s: [[at(s.Outline(i).CPoint(k)) for k in range(s.Outline(i).PointCount())] for i in range(s.OutlineCount())]
D = dict(zones=[], pads=[], vias=[])
for z in b.Zones():
    for l in z.GetLayerSet().Seq():
        for q in poly(z.GetFilledPolysList(l)): D["zones"].append(dict(net=z.GetNetname().lstrip("/"), layer=b.GetLayerName(l), pts=q))
for r, f in F.items():
    for p in f.Pads():
        for l in (pcbnew.F_Cu, pcbnew.B_Cu):
            if p.IsOnLayer(l):
                for q in poly(p.GetEffectivePolygon(l, pcbnew.ERROR_INSIDE)): D["pads"].append(dict(ref=r, pad=p.GetNumber(), net=p.GetNetname().lstrip("/"), layer=b.GetLayerName(l), pts=q, c=at(p.GetPosition()), drill=p.GetDrillSize().x / 1e6))
for v in b.GetTracks():
    if v.GetClass() == "PCB_VIA": D["vias"].append(dict(net=v.GetNetname().lstrip("/"), c=at(v.GetPosition()), drill=v.GetDrill() / 1e6))
if os.environ.get("WORK"): json.dump(D, open(os.path.join(os.environ["WORK"], "copper.json"), "w"))
sys.exit(1 if bad else 0)
