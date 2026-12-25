#!/usr/bin/env python3
"""Reads saddle12v.kicad_pcb back and writes the netlist table, the position table and the copper polygons.
Run with KiCad 10's Python. Nothing here comes from build.py: only the board file is read."""
import json, math, os, sys, pcbnew
HERE = os.path.dirname(os.path.abspath(__file__)); out = {}
b = pcbnew.LoadBoard(os.path.join(HERE, 'saddle12v.kicad_pcb')); mm = pcbnew.ToMM
o = b.GetDesignSettings().GetAuxOrigin()
def S(v): return round(mm(v.x - o.x), 3) + 0.0, round(mm(o.y - v.y), 3) + 0.0
pads = []
for fp in sorted(b.GetFootprints(), key=lambda f: f.GetReference()):
    for p in fp.Pads():
        x, y = S(p.GetPosition()); bb = p.GetBoundingBox(); d = p.GetDrillSize(); a = round(p.GetOrientationDegrees()) % 180
        dx, dy = mm(d.x), mm(d.y)
        if a == 90: dx, dy = dy, dx
        pads.append(dict(ref=fp.GetReference(), pin=p.GetNumber(), net=p.GetNetname(), x=x, y=y, w=round(mm(bb.GetWidth()), 2), h=round(mm(bb.GetHeight()), 2),
                         drill=(round(dx, 2), round(dy, 2)), side='bottom' if fp.IsFlipped() else 'top', 
                         attr=int(p.GetAttribute()), shape=p.ShowPadShape(pcbnew.F_Cu), layers=[l for l, i in (('F', pcbnew.F_Cu), ('B', pcbnew.B_Cu)) if p.IsOnLayer(i)]))
out['pads'] = pads
out['zones'] = []
for z in b.Zones():
    if z.GetIsRuleArea(): continue
    for L, i in (('F', pcbnew.F_Cu), ('B', pcbnew.B_Cu)):
        if not z.IsOnLayer(i): continue
        ps = z.GetFilledPolysList(i); polys = []
        for k in range(ps.OutlineCount()):
            ol = ps.Outline(k); polys.append([[S(ol.CPoint(j)) for j in range(ol.PointCount())]] + [[S(ps.Hole(k, h).CPoint(j)) for j in range(ps.Hole(k, h).PointCount())] for h in range(ps.HoleCount(k))])
        out['zones'].append(dict(net=z.GetNetname(), layer=L, name=z.GetZoneName(), area=round(sum(ps.Outline(k).Area() - sum(ps.Hole(k, h).Area() for h in range(ps.HoleCount(k))) for k in range(ps.OutlineCount()))/1e12, 1), n=ps.OutlineCount(), polys=polys))
out['vias'] = [dict(net=t.GetNetname(), x=S(t.GetPosition())[0], y=S(t.GetPosition())[1], d=round(mm(t.GetWidth(pcbnew.F_Cu)), 3), drill=mm(t.GetDrillValue())) for t in b.GetTracks() if t.Type() == pcbnew.PCB_VIA_T]
bb = b.GetBoardEdgesBoundingBox(); out['bbox'] = [mm(bb.GetWidth()) - .1, mm(bb.GetHeight()) - .1]; out['thickness'] = mm(b.GetDesignSettings().GetBoardThickness())
edge = []
for d in b.GetDrawings():
    if d.GetLayer() == pcbnew.Edge_Cuts: edge.append((d.ShowShape(), S(d.GetStart()), S(d.GetEnd())))
out['edge'] = edge

if len(sys.argv) > 1: json.dump(out, open(sys.argv[1], 'w'))

NAMES = {('J2', '+'): 'XT60 + (square side)', ('J2', '-'): 'XT60 - (round side)', ('J2', 'MP1'): 'retention leg, isolated', ('J2', 'MP2'): 'retention leg, isolated',
         ('F4', '1'): 'fuse, 12 V side', ('F4', '2'): 'fuse, jack side', ('F5', '1'): 'fuse, 12 V side', ('F5', '2'): 'fuse, jack side', ('W1', '1'): 'red wire', ('W2', '1'): 'black wire'}
for j in ('J3', 'J4'): NAMES.update({(j, '1'): 'centre pin', (j, '2'): 'sleeve', (j, 'MP1'): 'shield tab', (j, 'MP2'): 'shield tab', (j, ''): 'plastic peg'})
for h in ('H1', 'H2'): NAMES[(h, '')] = 'M2 screw'
with open(os.path.join(HERE, 'saddle12v-netlist.md'), 'w', encoding='utf-8') as f:
    w = f.write
    w('# Saddle 12 V board, Saddle kit - netlist\n\n**Prototype. Never made, never tested.** Tables written by `check_board.py`, which reads `saddle12v.kicad_pcb`.\n\n')
    w('Coordinates: saddle axes in mm. x to the right seen from outside, y to the rear, front face of the saddle at y = -50.\n\nF4 and F5 are the soldered 5 A fuses of the two jacks. F1, F2 and F3 are fuses inside the mount, and F0 is on the supply cable.\n\n## By net\n\n| Net | Pads |\n|---|---|\n')
    nets = {}
    for p in pads:
        if p['pin']: nets.setdefault(p['net'], []).append('%s.%s' % (p['ref'], p['pin']))
    for n in sorted(nets): w('| %s | %s |\n' % (n, ', '.join(nets[n])))
    w('\n## By pad\n\n| Ref | Pad | Function | Net | x | y | Hole | Pad size | Part is on |\n|---|---|---|---|---|---|---|---|---|\n')
    for p in pads:
        dr = '-' if not p['drill'][0] else ('dia %.1f' % p['drill'][0] if p['drill'][0] == p['drill'][1] else 'slot %.1f x %.1f' % tuple(p['drill']))
        npth = not p['pin']
        w('| %s | %s | %s | %s | %.2f | %.2f | %s | %s | %s |\n' % (p['ref'], p['pin'] or '-', NAMES.get((p['ref'], p['pin']), ''), 'none (not plated)' if npth else p['net'], p['x'], p['y'], dr,
          '-' if npth else '%.2f x %.2f' % (p['w'], p['h']), {'top': 'top', 'bottom': 'bottom'}[p['side']] if p['ref'][0] not in 'HW' else 'both faces'))
    w('\n## Copper areas\n\n| Area | Net | Face | mm2 | Pieces |\n|---|---|---|---|---|\n')
    for z in out['zones']: w('| %s | %s | %s | %.0f | %d |\n' % (z['name'], z['net'], {'F': 'top', 'B': 'bottom'}[z['layer']], z['area'], z['n']))
    nv = {}
    for v in out['vias']: nv[v['net']] = nv.get(v['net'], 0) + 1
    w('\nVias, 0.5 mm: ' + ', '.join('%d on %s' % (c, n) for n, c in sorted(nv.items())) + '.\n')
    w("""
## XT60 polarity: why + is the left hole

Seen from outside, connector under the board: **+ is on the left, x = -17.60, square pad, square side of the nose.**

- Seller's photo of the part (LCSC C428722), pins up and opening towards the viewer, which is our mounting: the moulded + is on the left, on the square side.
- Amass drawing V1.2, front view, turned so that the pins point up: square end left, round end right. The drawing itself carries no + or -.
- KiCad and EasyEDA footprints, connector on top, nose up: both put + on the left hole. The board is made by turning this part over, not by redrawing it.
- Not checked on a real part.

## Order the bare board with

- FR4, 2 layers, 1.6 mm, **2 oz (70 um) finished copper on both faces**. Plated slots 0.6 mm and 1.0 mm wide. Vias covered with solder mask.
- With 1 oz copper the narrowest place would heat about three times more. Do not use 1 oz at 10 A.
- Smallest plated ring 0.30 mm (vias and J2 slots). JLCPCB publishes 0.254 mm as the minimum for 2 oz copper. Plated slots: 0.6 mm wide, published minimum 0.5 mm.
- Only 0.5 mm of FR4 remains between the two 1.6 mm peg holes of J3 and J4 and the front edge. Ask the board maker to accept it.

## Assembly by hand

1. **Before ordering**, hold the real XT60PW-F **under** a 1:1 print of the top face, pins up, nose to the front. The moulded **+** and the square side of the nose must fall on the square pad marked +.
2. Solder F4 and F5 first, on the bottom face, while it is flat. The fuse side facing +12 V sits on wide copper: preheat the board to about 100 C, or use solder paste and a hot plate.
3. Fit J3 and J4 from the bottom face and solder on the top face. Sleeve and shield tabs have thermal spokes and solder normally.
   **Then cut the plastic peg of each jack flush with the top face.** The peg is 1.80 +/- 0.20 mm long and the board 1.6 mm thick: it stands about 0.2 mm proud (0.4 mm at worst, more on a thin board). The drawer has a pocket 0.6 mm deep for it, so cutting it is only a precaution.
4. Fit J2 from the bottom face, with a mating XT60 plugged in to hold the contacts straight. The two pins have **no thermal spokes**: use a 60 W iron or more, a wide chisel tip, extra flux, and preheat to about 100 C. The solder must fill the hole. Solder the two thin retention legs as well: they take the pull when a plug is removed.
5. W1 (red) and W2 (black), 16 AWG: enter from the bottom face, solder on the top face, same method. No spokes there either.
6. Cut everything on the top face so that nothing stands higher than **1.1 mm for J2** and **1.4 mm for J3, J4, W1 and W2**. The pockets of the shelf are 1.2 and 1.6 mm deep.
7. Screw at H2: use a plain M2 nut or a head of 4 mm or less, no washer. The J4 body is 2.5 mm from the screw axis.
8. Before the first power-up: XT60 +, W1 and the 12 V side of both fuses must be connected; + to - must read open; no contact between the two retention legs of J2 and + or -; the centre of each jack must show the fuse only (about 0.03 ohm) to W1, and its sleeve must be connected to W2.
9. First power-up with nothing plugged in and a supply limited to 0.5 A: measure +12 V on the **square** side of the XT60 against the round side, and on the **centre** of each jack against its sleeve. A minus sign on the meter means the polarity is reversed: stop.

To change F4 or F5, take the drawer out and work from below. With the Power kit, first free the SADDLE wires inside the mount.
""")
E = {'J2': ('Amass XT60PW-F, right-angle, female', 'Amass'), 'J3': ('DC jack 5.5 x 2.1 mm, 2.0 mm pin, 8 A', 'Same Sky'), 'F4': ('Fuse 1206, 5 A slow-blow, 63 V', 'Yageo')}
fps = {fp.GetReference(): fp for fp in b.GetFootprints()}; groups = {}
for r, fp in sorted(fps.items()):
    if fp.HasField('MPN'): groups.setdefault((fp.GetFieldText('MPN'), fp.GetFieldText('Manufacturer'), fp.GetFieldText('LCSC')), []).append(r)
with open(os.path.join(HERE, 'saddle12v-bom.csv'), 'w', encoding='utf-8') as f:
    q = lambda *a: f.write(','.join('"%s"' % str(x).replace('"', "'") for x in a) + '\n')
    q('Designator', 'Comment', 'Footprint', 'Maker', 'Maker reference', 'Quantity', 'LCSC Part #', 'Note')      # the titles that JLCPCB asks for
    notes = {'XT60PW-F': 'Some parts are moulded XT60PW-F20 (2 mm solder pins): check that they come through a 1.6 mm board', 'PJ-063AH': '', 'JB12S5001R': 'Not found at LCSC on 2026-12-23. Buy 2 spares'}
    for (mpn, mk, lc), refs in sorted(groups.items(), key=lambda t: t[1]): q(','.join(refs), E[refs[0]][0], fps[refs[0]].GetFPID().GetLibItemName(), mk, mpn, len(refs), lc, notes[mpn])
    q('W1', 'Wire 16 AWG red, 0.30 m, 0.35 m without the Power kit, copper, silicone insulation 200 C', '', '', '', 1, '', 'Off board, to the + of the XT30'); q('W2', 'Wire 16 AWG black, 0.30 m, 0.35 m without the Power kit, copper, silicone insulation 200 C', '', '', '', 1, '', 'Off board, to the - of the XT30')
    q('-', 'XT30 male cable plug', '', 'Amass', 'XT30U-M', 1, '', 'Off board, at the end of W1 and W2. With the Power kit buy none: use the male one of the pair of that kit')
    q('PCB', 'Bare board saddle12v rev P1, FR4 1.6 mm, 2 oz copper', '', '', 'saddle12v-gerbers.zip', 1, '', 'PROTOTYPE - never made or tested')
print('netlist and parts list written')
