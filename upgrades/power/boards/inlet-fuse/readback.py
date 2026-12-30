#!/usr/bin/env python3
"""Reads inlet.kicad_pcb back, checks the interface with the printed box, the distances and the text, and writes netlist.md, parts.csv
and copper.json (temporary). Stops with an error if something is out of limits. Run with KiCad's Python."""
import csv, json, math, os, tempfile, pcbnew
H = os.path.dirname(os.path.abspath(__file__)); WORK = os.environ.get('WORK', os.path.join(tempfile.gettempdir(), 'inlet-board-work')); b = pcbnew.LoadBoard(H + '/inlet.kicad_pcb')
BW, BH, RC = 16.0, 13.5, .5
mm = pcbnew.ToMM; U = lambda p: (round(mm(p.x) - 100, 4), round(80 + BH - mm(p.y), 4))
fps = sorted(b.GetFootprints(), key=lambda f: f.GetReference())
FACES = ((pcbnew.F_Cu, pcbnew.F_SilkS, 'parts side'), (pcbnew.B_Cu, pcbnew.B_SilkS, 'back'))

# ---------------------------------------------------------------- copper stored in the file
def outlines(ps): return [[U(ps.Outline(i).CPoint(k)) for k in range(ps.Outline(i).PointCount())] for i in range(ps.OutlineCount())]
def padpoly(p, l): ps = pcbnew.SHAPE_POLY_SET(); p.TransformShapeToPolygon(ps, l, 0, 5000, pcbnew.ERROR_INSIDE); return ps
geo = dict(zones=[], pads=[])
for z in b.Zones():
    for l in z.GetLayerSet().Seq():
        for o in outlines(z.GetFilledPolysList(l)): geo['zones'].append(dict(net=z.GetNetname(), layer=b.GetLayerName(l), pts=o))
pads = [(f.GetReference(), p) for f in fps for p in f.Pads()]
for r, p in pads:
    for l, _, _ in FACES: geo['pads'].append(dict(ref=r, pad=p.GetNumber(), net=p.GetNetname(), layer=b.GetLayerName(l), c=U(p.GetPosition()), drill=mm(p.GetDrillSize().x), pts=outlines(padpoly(p, l))[0]))
assert len(geo['zones']) == 4 and not list(b.GetTracks())
os.makedirs(WORK, exist_ok=True); json.dump(geo, open(WORK + '/copper.json', 'w'))

# ---------------------------------------------------------------- distances. The DRC of KiCad 10 does not report two stored copper areas that are too close: measured here
def seg(p, a, q):                               # point p to segment a-q
    dx, dy = q[0]-a[0], q[1]-a[1]; n = dx*dx + dy*dy; t = 0 if n == 0 else max(0, min(1, ((p[0]-a[0])*dx + (p[1]-a[1])*dy)/n))
    return math.hypot(p[0]-a[0]-t*dx, p[1]-a[1]-t*dy)
def gap(A, B): return min(min(seg(p, B[i-1], B[i]) for p in A for i in range(len(B))), min(seg(p, A[i-1], A[i]) for p in B for i in range(len(A))))
def toedge(p):                                  # inside distance to the outline with its rounded corners
    x, y = abs(p[0]-BW/2) - (BW/2-RC), abs(p[1]-BH/2) - (BH/2-RC); return RC - math.hypot(max(x, 0), max(y, 0)) - min(max(x, y), 0)
cop = geo['zones'] + geo['pads']
d_nets = min(gap(p['pts'], q['pts']) for p in cop for q in cop if p['net'] == 'IN' and q['net'] == 'OUT' and p['layer'] == q['layer'])
d_edge = min(toedge(q) for p in cop for q in p['pts'])
def edge_of(c, pts): return min(seg(c, pts[i-1], pts[i]) for i in range(len(pts)))
def inside(c, pts): return sum((A[1] > c[1]) != (B[1] > c[1]) and c[0] < (B[0]-A[0])*(c[1]-A[1])/(B[1]-A[1]) + A[0] for A, B in zip(pts, pts[1:] + pts[:1])) % 2 == 1
# copper left round each hole: the pad, or the copper area of the same net that covers it, whichever reaches further
ring = min(max([edge_of(p['c'], p['pts'])] + [edge_of(p['c'], z['pts']) for z in geo['zones'] if (z['net'], z['layer']) == (p['net'], p['layer']) and inside(p['c'], z['pts'])]) - p['drill']/2 for p in geo['pads'])
bb = b.GetBoardEdgesBoundingBox(); size = (round(mm(bb.GetWidth()) - .1, 3), round(mm(bb.GetHeight()) - .1, 3)); th = mm(b.GetDesignSettings().GetBoardThickness())

# ---------------------------------------------------------------- interface, against the figures agreed with the printed box
F = {f.GetReference(): f for f in fps}; at = lambda r: U(F[r].GetPosition())
holes = sorted((r, p.GetNumber(), p.GetNetname(), *U(p.GetPosition()), mm(p.GetDrillSize().x)) for r, p in pads)
WANT = [('F3', '1', 'IN', 3.05, 5.05, 1.75), ('F3', '1', 'IN', 3.05, 8.45, 1.75), ('F3', '2', 'OUT', 12.95, 5.05, 1.75), ('F3', '2', 'OUT', 12.95, 8.45, 1.75),
        ('W1', '1', 'IN', 3.05, 11.70, 2.0), ('W2', '1', 'OUT', 12.95, 1.80, 2.0)]
assert size == (BW, BH) and th == 1.6 and at('F3') == (8.0, 6.75), (size, th, at('F3'))
assert len(holes) == len(WANT) and all(h[:3] == w[:3] and all(abs(x-y) < .002 for x, y in zip(h[3:], w[3:])) for h, w in zip(holes, WANT)), holes
assert all(not f.IsFlipped() for f in fps)
assert all(h[5] - .08 >= math.hypot(1.57, .41) for h in holes)          # a leg is 1.62 mm across its corners; a plated hole may come out 0.08 smaller
assert d_nets >= 1.499 and d_edge >= .499 and ring >= .28, (d_nets, d_edge, ring)
c = b.GetConnectivity(); c.RecalculateRatsnest(); OPEN = c.GetUnconnectedCount(False); assert OPEN == 0

# ---------------------------------------------------------------- text: line width, pads, holder body, edge, other text
BODY = [(0, 3.385), (16, 3.385), (16, 10.115), (0, 10.115)]; seen = {}; close = dict(pad=9, body=9, edge=9, text=9)
for cu, silk, face in FACES:
    T = []
    for t in b.GetDrawings():
        if t.GetLayer() != silk: continue
        ps = pcbnew.SHAPE_POLY_SET(); t.TransformTextToPolySet(ps, 0, 5000, pcbnew.ERROR_OUTSIDE); ps.Simplify(); o = outlines(ps); s = t.GetText()
        assert mm(t.GetTextThickness()) >= .1499 and mm(t.GetTextSize().y) >= .8, s
        assert t.IsMirrored() == (silk == pcbnew.B_SilkS), s
        for r, p in pads:
            q = padpoly(p, cu); assert not ps.Collide(q, 0), (s, r); close['pad'] = min(close['pad'], *(gap(a, outlines(q)[0]) for a in o))
        if silk == pcbnew.F_SilkS:
            assert all(v < 3.385 or v > 10.115 for a in o for _, v in a), s; close['body'] = min(close['body'], *(gap(a, BODY) for a in o))
        close['edge'] = min(close['edge'], *(toedge(q) for a in o for q in a))
        for _, o2 in T: close['text'] = min(close['text'], *(gap(x, y) for x in o for y in o2))
        T.append((s, o))
    seen[face] = [s for s, _ in T]
    assert {'HEMY Power', 'INLET FUSE', 'IN', 'OUT', 'prototype'} <= set(seen[face]) and '15 A MAX' in ' '.join(seen[face]), seen[face]
assert close['pad'] >= .15 and close['edge'] >= .2 and close['text'] >= .1, close

# ---------------------------------------------------------------- netlist.md
FUNC = {'F3': {'1': 'left contact of the fuse holder', '2': 'right contact of the fuse holder'}, 'W1': {'1': 'wire from the + of the XT60'}, 'W2': {'1': 'wire to the RA tube'}}
DOC = """
## Interface with the printed box, read back from the file

| What | Value |
|---|---|
| Outline | %.1f x %.1f x %.1f mm, corners 0.5. Usual tolerances of a maker: 0.2 mm on the outline, 10 %% on the thickness |
| Holder body | 16.00 x 6.73 x 7.37 mm, centre at u 8.00, v 6.75: it covers v 3.39 to 10.11 over the full length of the board. It can stand out a little beyond the two short edges |
| Fuse in place (MINI, 8.8 mm of body) | top of the fuse 16.2 mm above the parts side, 17.8 mm above the back, if the body of the fuse sits on the holder. Not checked on real parts: leave 1 mm more |
| Ends of the wires on the parts side | 1.5 mm above the board, up to 2 mm with the solder, bare and live |
| Wires behind the board | 3.0 mm outside: the insulation comes to 0.3 mm from the long edge of the board and 0.35 mm from the nearest leg pad |
| Legs behind the board | 2.79 - 1.60 = 1.19 mm, holder pushed flat (1.03 to 1.35 mm with the tolerance of the board). Limit with the solder: 1.5 mm |
| Height in inlet.step | the board is drawn 1.44 mm thick there (its core, without copper and mask) and the parts start at 1.56: take 1.6 mm for the box |
| Smallest distance between IN and OUT copper | %.2f mm |
| Smallest distance from copper to the board edge | %.2f mm |
| Copper left round the wire holes, on the side of the board edge | %.2f mm. JLCPCB asks for 0.254 mm with 2 oz copper. On the other sides the hole is in solid copper |

**Direction of the legs.** On the maker's drawing (Keystone catalogue page 42, box 3568, "Mounting Detail" and end view), the two legs of one contact are 3.4 mm apart **across** the holder, on its 6.73 mm side: here along v, at v 5.05 and 8.45. The 9.9 mm between the contacts is along the holder, on u.

**Leg holes.** The maker draws 1.60 mm. This board has 1.75 mm on purpose: a leg of 1.57 x 0.41 mm is 1.62 mm across its corners, and a plated hole can come out 0.08 mm smaller than ordered.

## How to solder it

General advice, not tried on a real board. There is no thermal relief: every joint sits in solid copper on both faces and needs a strong iron.

1. Use a 60-80 W iron with a 2 to 3 mm chisel tip. Add flux. Do not thread the wires through the printed box: it is open on top, and the finished board is lowered into it.
2. **Wires first, before the holder**, so that the iron cannot melt its body. Red 16 AWG silicone wire. Strip about 4 mm, twist, tin lightly.
3. The wires come **from the back**, the side marked TAILS MAX 1.5 mm. Push the bare end through until the insulation touches the board, and solder on the **parts side**, the side with the two long white lines. IN is the wire from the + of the XT60. OUT is the wire that goes to the RA tube.
4. Solder until the pad is wet all round. Cut the end of the wire at 1.5 mm above the board. **No solder on or beyond the white line**: the holder must sit flat there. No loose strand. Do it well now: once the holder is on, its side wall is only 0.3 mm from the pad. For a repair the iron can then only come from the edge of the board or from the two ends of the pad, tilted away from the holder.
5. **Holder** on the parts side, between the two white lines. Both directions are the same: it has no plus side. The legs go in with little play (1.62 mm across the corners, holes 1.75). Push straight and evenly until the body touches the board. If they do not enter, do not drill: a drill removes the copper inside the hole.
6. Turn the board over, so that it rests on the holder, and bend the two wires outwards, away from the legs. Solder the four legs from the back. **The wire joint is only 3.3 mm away in the same copper and can melt again: do not pull or move the wires, and let the board cool between two legs.** Then look at the two wire joints again. The legs stand 1.2 mm behind the board by themselves. With the solder, nothing may stand more than 1.5 mm: cut or file what is higher.
7. Remove the flux. Look at the six joints with a magnifier.
8. Lead both wires straight away from the board. No wire may press on the soldered legs: a sharp leg can cut the insulation. Fix the wires in the box, so that a pulled wire does not pull on its joint.

## Checks with a multimeter, supply unplugged

| Fuse | Between | Expected |
|---|---|---|
| out | IN and OUT | **no continuity**. If it beeps, something bypasses the fuse: do not use the board |
| out | wire IN and the left contact of the holder | 0 ohm |
| out | wire OUT and the right contact of the holder | 0 ohm |
| in | IN and OUT | 0 ohm (less than 0.1 ohm on most meters) |
| in, board in the mount | IN or OUT and the bare metal of the mount: a thread, a brass spacer. Anodising is an insulator and would hide a fault | no continuity |
| in, board in the mount | + of the XT60 and + of the connector after the RA tube | 0 ohm, and no continuity with the fuse out |

## First power-up

1. On a bench, supply set to 13 V and limited to 0.5 A, nothing connected to OUT. Fuse out: 13 V on IN, nothing on OUT. Fuse in: 13 V on both.
2. Load it step by step up to the current you will really use, 10.5 A at most. At 10.5 A expect about 50 to 70 mV across the fuse alone, and 60 to 100 mV between the ends of the wires IN and OUT on the board, contacts included (their part is assumed). More than 130 mV means a bad contact or a bad joint: stop, it would give off more than 1.3 W.
3. After one hour, box closed, measure the temperature on the holder. Stop if it is above 80 C. This limit is for a box in ASA or PA12.

## Limits

- **12 V systems only, 11 to 15 V. Never 19 V.**
- **15 A MINI fuse (blue), never more.** Fuses up to 30 A fit in the holder, but the wire could then overheat before the fuse opens. Never a piece of wire or foil.
- 10.5 A continuous. **A 15 A fuse does not open at 16.5 A**: the maker gives at least 100 hours at 110 %%, and 0.75 to 600 seconds at 135 %% (20 A).
- This fuse protects what comes after it. The short wire from the XT60 to IN is **not** protected by it: keep it as short as possible. The 15 A fuse F0 in the supply cable, close to the battery, stays mandatory. F0 and F3 have the same value: in a short circuit either one can open, or both. Check both.
- The joints on both faces are bare and live. Use the board only inside its closed plastic box, never against the metal of the mount.
- It does not protect against a reversed supply or a voltage that is too high.
- The IN side stays live with the fuse out. **Unplug the mount before you touch the fuse.**
- The fuse can break 1000 A at most (32 V). A strong battery pack plugged in without its cable can give more in a short circuit.

## Heat

The copper is not the problem: see current.txt. The fuse is. It gives off 0.5 to 0.7 W at 10.5 A and 1.2 to 1.8 W at 16.5 A (4.58 mohm cold, 98 mV at 15 A, Littelfuse 297 data sheet), and the contacts add to this. A rough estimate for this small part, cooled only by still air and by its two wires, is at the end of current.txt: about 35 to 50 K above the air round it at 10.5 A, and 90 to 130 K at 16.5 A. This is good to a factor of 1.5 at best. In a closed box the air round the part is itself warmer than the air outside. Print the box in ASA or PA12, never in PETG, which softens at about 75 to 80 C. At 16.5 A for hours the part could get too hot even for ASA: do not plan for it, and measure.
""" % (*size, th, d_nets, d_edge, ring)
with open(H + '/netlist.md', 'w') as o:
    o.write("""# Inlet fuse board of the Power kit

One 15 A MINI blade fuse, F3, right behind the 12 V inlet of the base flange. Two nets only, IN and OUT, joined by the fuse.

**Prototype: never made, never tested.** Everything below is computed or compared with drawings. Have it reviewed by a qualified person before use.

## Netlist, read back from inlet.kicad_pcb

Positions in mm, seen from the parts side: u to the right, v up, from the lower left corner.

| Net | Pad | Function | u | v | Hole |
|---|---|---|---|---|---|
""")
    for r, k, n, u, v, d in sorted(holes, key=lambda h: (h[2], h[0], -h[4])): o.write('| %s | %s.%s | %s | %.2f | %.2f | %.2f plated |\n' % (n, r, k, FUNC[r][k], u, v, d))
    o.write('\nThe two pads F3.1 are the two legs of the same contact, and so are the two pads F3.2. Unconnected items reported by KiCad: %d.\n' % OPEN); o.write(DOC)

# ---------------------------------------------------------------- parts list, reference column checked against the board
BOM = [
 ('PCB1', 'Inlet fuse board 16 x 13.5 x 1.6 mm, 2 layers, 2 oz (70 um) copper', 'inlet-gerbers.zip', 1, '', 'Order 2 oz copper explicitly. Copper round the two wire holes: 0.30 mm on the edge side'),
 ('F3 (holder)', 'MINI blade fuse holder, vertical, 30 A, black', 'Keystone 3568', 1, 'C5249699', 'The blue 3568-15 is the same part. Buy it first and try it on a 1:1 print of the board'),
 ('F3', 'MINI blade fuse 15 A 58 V, blue', 'Littelfuse 0997015.WXN (MINI 997)', 1, 'C207027', 'Plus two spares. Never a higher value'),
 ('W1 W2', 'Silicone wire 16 AWG tinned copper, 3.0 mm outside, red', 'generic', 1, '', 'W1 from the + of the XT60, as short as possible; W2 to the RA tube')]
refs = set(F); named = {w for r in BOM for w in r[0].replace('(', ' ').replace(')', ' ').split()}
assert refs <= named, refs - named
with open(H + '/parts.csv', 'w', newline='') as o:
    w = csv.writer(o); w.writerow(['Ref', 'Value', 'Maker reference', 'Quantity', 'LCSC', 'Note (PROTOTYPE: nothing made or tested)']); w.writerows(BOM)
print('outline', size, 'thickness', th, 'copper layers', b.GetCopperLayerCount())
for h in holes: print(*h)
print('IN to OUT %.3f mm, copper to edge %.3f mm, ring %.3f mm' % (d_nets, d_edge, ring))
print('text, smallest distance (mm):', {k: round(v, 2) for k, v in close.items()}); print(seen)
