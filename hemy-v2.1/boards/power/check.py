#!/usr/bin/env python3
"""Check the power board: nets against a list written by hand, the simulated circuit, the parts list, the places of the wires, and the printed cradle SB-17.
Run with KiCad's Python after build.py. PROTOTYPE: drawings compared, nothing tried on real parts."""
import csv, math, os, re, sys
import pcbnew
HERE = os.path.dirname(os.path.abspath(__file__)); bad = []; mm = pcbnew.ToMM
b = pcbnew.LoadBoard(os.path.join(HERE, "power.kicad_pcb")); U = lambda p: (mm(p.x) - 100, 119 - mm(p.y)); F = {f.GetReference(): f for f in b.GetFootprints()}


def ok(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond: bad.append(msg)


# ---- nets, by hand. Q1, Q5, Q2: 1 gate, 2 drain (tab), 3 source. Diodes: 1 = band. Q3, Q4: 1 base, 2 emitter, 3 collector
WANT = {"+12V_IN": "W1.1 Q1.2 Q5.2", "+12V_P": "Q1.3 Q5.3 D1.1 D2.1 F1.1 F2.1 R2.1 Q3.2", "+12V_SADDLE": "F1.2 W2.1", "+12V_F2": "F2.2 Q2.3 C1.1 D3.1 R5.1", "+12V_MOUNT": "Q2.2 C2.1 R4.1 W3.1",
        "GND": "W1.2 W2.2 W3.2 W4.2 W4.4 D1.2 R1.2", "GATE1": "Q1.1 Q5.1 D2.2 R1.1", "GATE2": "Q2.1 C1.2 C2.2 D3.2 R3.1 Q4.3", "CONTACT": "W4.3 R2.2 R3.2 Q4.2", "LAMP": "R4.2 W4.1", "SENSE": "R5.2 Q3.1", "KICK_IN": "Q3.3 R6.1", "KICK": "R6.2 Q4.1"}
free = lambda net: {re.sub(r"^(R\d)\.[12]$", r"\1", x) for x in net}            # a resistor has no direction
got = {}
for r, f in F.items():
    for p in f.Pads():
        if p.GetNumber() and p.GetNetname(): got.setdefault(p.GetNetname().lstrip("/"), set()).add(f"{r}.{p.GetNumber()}")
diff = {k: sorted(free(WANT.get(k, "").split()) ^ free(got.get(k, set()))) for k in {*WANT, *got}}; diff = {k: v for k, v in diff.items() if v}
ok(not diff, "every pad is on the net of the list written by hand" + (f" {diff}" if diff else ""))
b.BuildConnectivity(); ok(b.GetConnectivity().GetUnconnectedCount(False) == 0, "no connection is missing")
# ---- the simulated circuit is this one: same parts between the same nets, same values
NODE = {"IN": "+12V_IN", "VP": "+12V_P", "SADDLE": "+12V_SADDLE", "VF2": "+12V_F2", "MOUNT": "+12V_MOUNT", "0": "GND", "G1": "GATE1", "G2": "GATE2", "B3": "SENSE", "C3": "KICK_IN", "B4": "KICK", "CONTACT": "CONTACT", "LAMP": "LAMP"}
ORDER = {"Q1": "213", "Q5": "213", "Q2": "213", "Q3": "312", "Q4": "312", "D1": "12", "D2": "21", "D3": "21"}; at = {(r, p.GetNumber()): p.GetNetname().lstrip("/") for r, f in F.items() for p in f.Pads()}; seen, wrong = set(), []
num = lambda s: float(re.match(r"[\d.]+", s)[0]) * {"u": 1e-6, "n": 1e-9, "k": 1e3}.get(re.match(r"[\d.]+(.?)", s)[1], 1)
txt = open(os.path.join(HERE, "sim", "board.inc")).read(); par = dict(re.findall(r"(\w+)=(\S+)", re.search(r"\.subckt BOARD (.*)", txt)[1]))
for l in txt.splitlines():
    t = l.split()
    if not t or not re.match(r"X?[QRCDF]\d", t[0]): continue
    r = t[0].lstrip("X"); n = [NODE[x] for x in t[1:] if x in NODE]; order = ORDER.get(r, "12"); seen.add(r); board = [at[(r, k)] for k in order]
    if n != board and not (r[0] in "RCF" and n[::-1] == board): wrong.append((r, n, board))
    if r[0] in "RC":
        v = t[-1]; v = par[v.strip("{}")] if v[0] == "{" else v
        if abs(num(v) / num(F[r].GetValue()) - 1) > 1e-6: wrong.append((r, v, F[r].GetValue()))
ok(not wrong and seen == {r for r in F if r[0] in "QRCDF"}, "the simulation (sim/board.inc) has the same parts, nets and values as the board" + (f" {wrong} {seen ^ {r for r in F if r[0] in 'QRCDF'}}" if wrong else ""))
# ---- parts list
L = lambda f: next((x.GetText() for x in f.GetFields() if x.GetName() == "LCSC"), ""); rows = list(csv.DictReader(open(os.path.join(HERE, "power-bom.csv")))); real = [r for r in rows if r["Side"] == "front"]
have = {d.strip(): (r["Comment"], r["LCSC Part #"]) for r in real for d in r["Designator"].split(",")}; board = {r: (f.GetValue(), L(f)) for r, f in F.items() if r[0] in "QRCD"}
ok(have == board and all(int(r["Quantity"]) == len(r["Designator"].split(",")) for r in real), "the parts list has the same parts, values, LCSC numbers and quantities as the board" + ("" if have == board else f" {set(have.items()) ^ set(board.items())}"))
used = sum(float(r["Unit price USD"]) * int(r["Quantity"]) for r in rows if r["Unit price USD"]); basket = sum(float(r["Unit price USD"]) * max(int(r["Quantity"]), int(r["Smallest order"])) for r in rows if r["Unit price USD"])
print(f"     parts of one board {used:.2f} USD; the basket with the smallest quantities {basket:.2f} USD, before shipping and tax")
# ---- places that must not move: those of the fuse board of the Power kit, written by hand
KEEP = {"W1.1": (3.25, 18.4, 2.0), "W1.2": (3.25, 14.8, 2.0), "W2.1": (3.25, 8.1, 2.0), "W2.2": (3.25, 11.7, 2.0), "W3.1": (2.9, 26.05, 1.5), "W3.2": (2.9, 22.75, 1.5)}
pos = {f"{r}.{p.GetNumber()}": (*(round(v, 3) for v in U(p.GetPosition())), mm(p.GetDrillSize().x)) for r in ("W1", "W2", "W3", "W4") for p in F[r].Pads()}
ok(all(math.dist(pos[k][:2], v[:2]) < .001 and pos[k][2] == v[2] for k, v in KEEP.items()), "the six 12 V wires are at the places of the old board, with the same holes")
ok(all(math.dist(U(F[r].GetPosition()), v) < .001 for r, v in (("F1", (14, 14)), ("F2", (32.1, 14)), ("H1", (4.2, 34.4)), ("H2", (38, 33.4)))), "fuse holders and screw holes too"); bb = b.GetBoardEdgesBoundingBox(); size = (mm(bb.GetWidth()) - .1, mm(bb.GetHeight()) - .1, mm(b.GetDesignSettings().GetBoardThickness()))
ok(max(abs(x - y) for x, y in zip(size, (42, 39, 1.6))) < .01, "outline %.1f x %.1f x %.1f" % size)
for k, n in zip("1234", ("LAMP +", "LAMP - (ground)", "CONTACT", "GND")): print(f"     button wire {n:16s} u {pos['W4.' + k][0]:.2f}, w {pos['W4.' + k][1]:.2f}, hole {pos['W4.' + k][2]:.1f}")
# ---- cradle SB-17 (berceau() in freecad/tools/sealed_body.py), numbers copied by hand; the board lies 3.2 above its bottom
RIM, POST, PLAY, LIPS, FREE, HEAD = 1.2, 3.9, .2, ((1.5, 7.6), (20.4, 25.8), (38.6, 42.2)), 2.0, 2.85; HOLES = [(4.2, 34.4), (38.0, 33.4)]
def outline(p, l):
    s = pcbnew.SHAPE_POLY_SET(); p.TransformShapeToPolygon(s, l, 0, 5000, pcbnew.ERROR_INSIDE); o = s.Outline(0); q = [U(o.CPoint(i)) for i in range(o.PointCount())]
    return [(x0 + (x1 - x0) * k / 8, y0 + (y1 - y0) * k / 8) for (x0, y0), (x1, y1) in zip(q, q[1:] + q[:1]) for k in range(8)]
pth = [(f"{r}.{p.GetNumber()}", p.GetNetname(), outline(p, pcbnew.B_Cu)) for r, f in F.items() for p in f.Pads() if p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH]
rim = min((min(min(x, 42 - x, y) for x, y in o) - RIM, n) for n, _, o in pth); post = min((min(max(abs(x - a), abs(y - c)) for x, y in o for a, c in HOLES) - POST, n) for n, _, o in pth)
ok(min(rim[0], post[0]) > PLAY, f"back: solder pads to the rim of the cradle {rim[0]:.2f} mm ({rim[1]}), to its two posts {post[0]:.2f} mm ({post[1]})"); print(f"     free depth behind the board {FREE:.1f} mm: cut the tails to 1.7 mm at most, those of the fuse holders are 2.1 as supplied")
gap = min((min(math.dist(q, r) for q in o for r in s), i, j) for i, n, o in pth for j, m, s in pth if n != m and i < j); ok(gap[0] > .6, "back: smallest gap between two solder pads of different nets %.2f mm, %s to %s" % gap)
lo = {l: 99 for l in (pcbnew.F_Cu, pcbnew.B_Cu)}; near = 99
for z in b.Zones():
    if z.GetIsRuleArea(): continue
    for l in z.GetLayerSet().Seq():
        s = z.GetFilledPolysList(l)
        for i in range(s.OutlineCount()):
            for k in range(s.Outline(i).PointCount()): q = U(s.Outline(i).CPoint(k)); near = min(near, min(math.dist(q, h) for h in HOLES)); lo[l] = min(lo[l], q[1])
ok(near > 3.99 and lo[pcbnew.F_Cu] > 1.4, f"copper {near:.2f} mm from the axes of the screws, front copper from w = {lo[pcbnew.F_Cu]:.2f} up: the lips press below 1.0")
HIGH = {"F1": 5.8, "F2": 5.8, "Q1": 2.4, "Q5": 2.4, "Q2": 2.4, "D1": 2.45, "D2": 1.35, "D3": 1.35, "Q3": 1.1, "Q4": 1.1, "C1": 1.8, "C2": 1.4}; ok(max(HIGH.values()) <= 5.8 and all(r in HIGH or r[0] in "RWH" for r in F), "highest part 5.8 mm, the fuse holders; the others 2.5 at most")
def court(f): s = f.GetCourtyard(pcbnew.F_CrtYd); o = s.Outline(0); return [U(o.CPoint(i)) for i in range(o.PointCount())]
def far(poly, c): return min(math.dist(c, (x0 + (x1 - x0) * k / 40, y0 + (y1 - y0) * k / 40)) for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]) for k in range(41))
head = min((far(court(f), h) - HEAD, r) for r, f in F.items() if r[0] in "QRCDFW" for h in HOLES); ok(head[0] > .5, f"screw heads of 5.7: {head[0]:.2f} mm to the nearest part ({head[1]})")
lip = min(y for r, f in F.items() if r[0] in "QRCDW" for _, y in court(f)); ok(lip > 1.2, f"no part but the fuses in front of the lips (lowest: w = {lip:.1f})")
out = [r for r, f in F.items() if r[0] in "QRCDW" for x, y in court(f) if not (.3 < x < 41.7 and .3 < y < 38.8)]; ok(not out, "no part goes over the edge" + (f" {set(out)}" if out else ""))
print(f"     {len([r for r in F if r[0] in 'QRCDF'])} parts to solder, without the wires"); print("RESULT:", "NOT GOOD" if bad else "all good"); sys.exit(1 if bad else 0)
