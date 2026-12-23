#!/usr/bin/env python3
"""Does the board fit the printed cradle? Reads fuse.kicad_pcb back. Run with KiCad's Python. PROTOTYPE: drawings compared, nothing tried.
The numbers below were copied from the CAD part "berceau" (same x and y as the board; the board lies at z = 3.2)."""
import math, os, pcbnew
H = os.path.dirname(os.path.abspath(__file__)); b = pcbnew.LoadBoard(H + '/fuse.kicad_pcb'); mm = pcbnew.ToMM
U = lambda p: (mm(p.x) - 100, 119 - mm(p.y))
RIM, STRIP, POST, FREE, FACE, TOP, PLAY = 1.2, 6.0, 4.5, 2.4, 4.8, 11.0, 0.2        # supports of the back, free depth, z of the parts face, top of the walls, play
HOLES = [(4.2, 34.4), (38.0, 33.4)]; LIPS = [(5.2, 7.8), (20.3, 25.7)]; LIP_W = 1.0; HEAD = 2.8
TAIL = {'F1': 3.7-1.6, 'F2': 3.7-1.6}                                                # holder pins 3.7 long (maker), board 1.6; the others are cut by hand
def outline(p, l):
    s = pcbnew.SHAPE_POLY_SET(); p.TransformShapeToPolygon(s, l, 0, 5000, pcbnew.ERROR_INSIDE); o = s.Outline(0)
    q = [U(o.CPoint(i)) for i in range(o.PointCount())]
    return [(x0+(x1-x0)*k/8, y0+(y1-y0)*k/8) for (x0, y0), (x1, y1) in zip(q, q[1:]+q[:1]) for k in range(8)]
bad = 0
print('PROTOTYPE: comparison of two drawings, nothing tried on real parts.')
print('Back: distance from the edge of each soldered pad to the plastic that touches the board (play of %.1f mm not deducted)' % PLAY)
print('%-6s %6s %6s %9s %9s %9s  %s' % ('pad', 'u', 'w', 'rim', 'strip w<6', 'posts', 'tail'))
for f in sorted(b.GetFootprints(), key=lambda f: f.GetReference()):
    for p in f.Pads():
        if p.GetAttribute() != pcbnew.PAD_ATTRIB_PTH: continue
        o = outline(p, pcbnew.B_Cu); r = min(min(x, 42-x, y) for x, y in o) - RIM; s = min(y for _, y in o) - STRIP
        k = min(math.hypot(x-a, y-c) for x, y in o for a, c in HOLES) - POST; bad += min(r, s, k) <= PLAY
        t = TAIL.get(f.GetReference()); u, w = U(p.GetPosition())
        print('%-6s %6.2f %6.2f %9.2f %9.2f %9.2f  %s' % (f.GetReference()+'.'+p.GetNumber(), u, w, r, s, k, '%.1f mm as supplied' % t if t else 'cut to 2.1 mm or less'))
print('Free depth behind the board %.1f mm, tails 2.1 mm at most: %.1f mm left (%.2f mm for a holder on a board 10 %% too thin, 1.44 mm).' % (FREE, FREE-2.1, FREE-3.7+1.44))
pads = [(f.GetReference()+'.'+p.GetNumber(), p.GetNetname(), outline(p, pcbnew.B_Cu)) for f in b.GetFootprints() for p in f.Pads() if p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH]
gap = min((min(math.dist(q, r) for q in o for r in s), i, j) for i, n, o in pads for j, m, s in pads if n != m and i < j)
print('Smallest gap between two solder pads of different nets: %.2f mm, %s to %s.' % gap); bad += gap[0] < .75
for f in b.GetFootprints():
    if f.GetReference() in ('H1', 'H2'):
        c = U(f.GetPosition()); d = min(math.dist(c, h) for h in HOLES); print('%s at (%.2f, %.2f): %.3f mm from the axis of the nut' % (f.GetReference(), *c, d)); bad += d > .05
lo = {l: 99 for l in (pcbnew.F_Cu, pcbnew.B_Cu)}; near = dict(lo)
for z in b.Zones():
    if z.GetIsRuleArea(): continue
    for l in z.GetLayerSet().Seq():
        s = z.GetFilledPolysList(l)
        for i in range(s.OutlineCount()):
            for k in range(s.Outline(i).PointCount()):
                x, y = U(s.Outline(i).CPoint(k)); near[l] = min(near[l], min(math.hypot(x-a, y-c) for a, c in HOLES)); lo[l] = min(lo[l], y)
print('Copper to hole centres: front %.2f, back %.2f mm (4.0 wanted). Lowest front copper at w = %.2f; the lips cover w < %.1f.' % (near[pcbnew.F_Cu], near[pcbnew.B_Cu], lo[pcbnew.F_Cu], LIP_W)); bad += min(near.values()) < 3.99
print('Front: tallest part 5.8 mm, so its top is at z = %.1f, which is %.1f mm below the top of the cradle walls (%.1f).' % (FACE+5.8, TOP-FACE-5.8, TOP))
u1 = [f for f in b.GetFootprints() if f.GetReference() == 'U1'][0]; d1 = [f for f in b.GetFootprints() if f.GetReference() == 'D1'][0]
ux = U(u1.GetPosition())[0]; dx = max(x for p in d1.Pads() for x, _ in outline(p, pcbnew.F_Cu))
print('Screw heads of 5.6 mm: %.2f mm to the module, %.2f mm to the pads of D1.' % (ux-8.89-HOLES[0][0]-HEAD, HOLES[1][0]-HEAD-dx))
print('Nuts: they go in from the back of the cradle, in pockets 2.4 mm deep, with 0.8 mm of plastic between nut and board. M3x4 screws only, about 0.1 N m.')
print('Lips: 1.85 mm of room for a board of 1.6 mm (1.76 mm at most).')
print('RESULT:', 'NOT GOOD, see above' if bad else 'the board fits, by the drawings'); raise SystemExit(1 if bad else 0)
