#!/usr/bin/env python3
"""Reads fuse.kicad_pcb back and writes netlist.md, parts.csv and copper.json (temporary). Run with KiCad's Python."""
import csv, json, os, tempfile, pcbnew
H = os.path.dirname(os.path.abspath(__file__)); WORK = os.environ.get('WORK', os.path.join(tempfile.gettempdir(), 'fuse-board-work')); b = pcbnew.LoadBoard(H + '/fuse.kicad_pcb')
mm = pcbnew.ToMM; U = lambda p: (round(mm(p.x) - 100, 3), round(119 - mm(p.y), 3))
fps = sorted(b.GetFootprints(), key=lambda f: f.GetReference())
DOC = """
## How to solder it

General advice, not tried on a real board. There is no thermal relief: the 10 A joints sit in solid copper on both faces.

1. Use a 60-80 W iron with a 3 to 5 mm chisel tip, and warm the board to about 100 C if you can. Add flux.
2. **D1 first**, its band to the left, where the board says BAND.
3. **U1**, flat on the board, parts up, its IN mark on the left, next to IN on the board, and its OUT mark next to OUT. **It also fits turned by 180 degrees. Its GND pins would then carry IN + straight to the fuses, with no protection at all.** Before soldering, hold the board against a lamp: light must show through LIGHT HOLE on the back, because the small test hole of the module sits just above it. If it is dark, the module is turned round, or its test hole is full of solder: look at the marks again.
4. Push four bare copper links (1.6 to 1.8 mm) through module and board. Solder them on both faces, then fill the two small holes beside each link, so that the solder reaches the flat pad below. Nothing may stand above 5.8 mm on the parts side.
5. **Fuse holders**, their two wide pins and their mouth towards the lower edge. Solder them from the back only. On the parts side their pads are covered with solder mask on purpose, except a narrow ring round each hole.
6. **Wires last, from the parts side, soldered on the back.** Strip about 5 mm, twist and tin lightly, bend the bare end by 90 degrees, push it through. The insulation lies flat on the board and leaves over the left edge. Solder until the solder shows round the wire on the parts side. From the lowest hole up: SADDLE +, SADDLE -, IN -, IN +, IN1 -, IN1 +. Rounded pad = plus, square pad = minus. The four lower wires are 16 AWG, the two upper ones 18 AWG. **IN is the battery side; IN1 is the lead to the connector IN1 of the main board.**
7. No loose strand and no solder bridge between the holes: SADDLE + and SADDLE -, then IN - and IN +, are only 0.8 mm apart, pad to pad. SADDLE - and IN - are the same net: a bridge between these two does no harm.
8. **Back:** cut every tail to **2.1 mm** or less above the board with the cradle engraved 12, to **1.5 mm** or less with the cradle engraved 11. The pins of the fuse holders are 2.1 mm by themselves if the holders sit flat: measure them, and with cradle 11 cut them too. With cradle 11, no solder may go beyond the edge of its pad on the back. No solder within 1.4 mm of the edges, below the white line, or within 4.7 mm of the centre of the two M3 holes: the cradle touches the board there. Remove the flux and look at every joint with a magnifier.
9. Fit the board in the cradle: two thin **square** M3 nuts (DIN 562) in the back of the cradle, lower edge of the board under the two lips, then two M3x4 screws, **never longer**. With cradle 11, first check without the screws that the board lies flat: a strip of paper must not slide under it beside the two screw holes. Then put a washer 0.5 mm thick, 7 mm in diameter at most, under each head. Hold the key between two fingers (about 0.1 N m): tighter, the plastic crushes. No threadlocker, it attacks ASA. **Then lift the upper edge of the board gently: it must not leave the cradle.** Tie the wires to the wire guard, below the board, so that a pulled wire does not pull on its joint.

## Before the first power-up, no fuse fitted

Multimeter, nothing connected:

| Between | Expected |
|---|---|
| IN + and IN - | no continuity |
| Input clip of F1 (right-hand clip) and IN - | no continuity |
| The two clips of F1, then the two clips of F2 | no continuity |
| IN + and the right-hand clip of F1, ohms | **not 0 ohm**. 0 ohm means that U1 is turned round: do not power the board |
| IN + (red lead) and the right-hand clip of F1 (black lead), diode range | about 0.4 to 0.7 V; nothing with the leads swapped |
| Right-hand clip of F1 and right-hand clip of F2 | 0 ohm |
| Left-hand clip of F1 and SADDLE +; left-hand clip of F2 and IN1 + | 0 ohm |
| IN -, SADDLE -, IN1 - | 0 ohm between them |
| Any wire and the chassis of the mount, once fitted. Touch **bare metal**, a thread or a brass spacer: anodised aluminium does not conduct and gives a false pass | no continuity |
| Once wired in the mount, F1 and F2 fitted, nothing plugged into the saddle: a contact of F1 and of F2 (red lead), and IN - (black lead) | no lasting beep. A test at the XT60 or at IN + does not see a short circuit after U1: the module hides it |

## First power-up

On a bench, with a supply set to 13 V and limited to 0.5 A, the saddle and the main board not connected.

1. No fuse. Correct polarity on IN: about 13 V on the right-hand clip of F1 and of F2, less than 5 mA drawn, nothing on SADDLE + and IN1 +.
2. No fuse. **Reversed** polarity on IN: no current, and the right-hand clips not more than 0.1 V below IN -. If current flows, U1 is turned round or damaged.
3. F2 (5 A) in: 13 V on IN1 +, plus on the wire that goes to pin 2 of IN1. Pin 1, the square one, is minus.
4. F1 in: 13 V on SADDLE +. **10 A only with the Saddle kit, 3 A with the v2.0 saddle.**
5. Unplug, connect the saddle and the main board, then load the saddle step by step. After one hour at the current you will really use, the board must stay below 60 C; stop if it goes above. By the rough estimate below, it already reaches 60 C at 10.5 A when the air around it is at 15 C: measure, and use less current if needed.
6. In use: 12 V systems only (11 to 15 V), never 19 V, and always a 15 A fuse in the supply cable, close to the battery. **Unplug the mount before touching a fuse.**

## Heat

Copper alone stays below +10 K at full load (see current.txt, 2 oz copper). The parts add much more: about 0.4 W in U1, 0.6 W in F1, 0.25 W in F2 and 0.3 W in the copper, 1.5 W in all at 10.5 A. A rough estimate for this small closed space (10 W per m2 and K on both faces) gives about +45 K for the whole board above the air around it, and about +15 to +20 K at 6.5 A. This is an estimate, good to a factor of 1.5 at best. PETG softens at about 75 to 80 C: print the cradle in ASA, as its CAD file now asks, and measure.
"""
nets = {}
for f in fps:
    for p in f.Pads():
        if p.GetNumber(): nets.setdefault(p.GetNetname() or '(none)', []).append((f.GetReference(), p.GetNumber(), *U(p.GetPosition()), mm(p.GetDrillSize().x), 'SMD' if p.GetAttribute() == pcbnew.PAD_ATTRIB_SMD else 'plated hole'))
NAME = {('F1','1'):'fuse input clip',('F1','2'):'fuse output clip',('F2','1'):'fuse input clip',('F2','2'):'fuse output clip',('U1','1'):'VIN',('U1','2'):'GND, input side',
        ('U1','3'):'VOUT',('U1','4'):'GND, output side',('D1','1'):'cathode (band)',('D1','2'):'anode',('W1','1'):'wire IN +',('W1','2'):'wire IN -',('W2','1'):'wire SADDLE +',('W2','2'):'wire SADDLE -',('W3','1'):'wire IN1 +',('W3','2'):'wire IN1 -'}
with open(H + '/netlist.md', 'w') as o:
    o.write("""# Fuse board of the Power kit, version for the printed cradle

**Prototype: never made, never tested.** Everything below is computed or compared with drawings. Have it reviewed by a qualified person before use.

## Netlist, read back from fuse.kicad_pcb

Positions in mm, seen from the parts side: u to the right, w up, from the lower left corner. The parts face the bottom plate of the mount, the soldered back faces the DEC motor.

| Net | Part and pad | Function | u | w | Type |
|---|---|---|---|---|---|
""")
    for n in ('VIN_RAW', 'VSTAR', 'V_SADDLE', 'V_MOUNT', 'GND'):
        for r, k, u, w, d, t in sorted(nets.pop(n)):
            o.write('| %s | %s.%s | %s | %.2f | %.2f | %s |\n' % (n, r, k, NAME[(r, k)], u, w, t + (' %.2f' % d if t != 'SMD' else '')))
    assert not nets, nets
    o.write('\nThe two M3 holes H1 and H2 and the 1.2 mm light hole under U1 are unplated and carry no net. Pads with the same number on one part are the same contact.\n')
    c = b.GetConnectivity(); c.RecalculateRatsnest(); o.write('\nUnconnected items reported by KiCad: %d.\n' % c.GetUnconnectedCount(False))
    o.write(DOC)
geo = dict(zones=[], pads=[], vias=[])
for z in b.Zones():
    if z.GetIsRuleArea(): continue
    for l in z.GetLayerSet().Seq():
        ps = z.GetFilledPolysList(l)
        for i in range(ps.OutlineCount()):
            o = ps.Outline(i); geo['zones'].append(dict(net=z.GetNetname(), layer=b.GetLayerName(l), pts=[U(o.CPoint(k)) for k in range(o.PointCount())]))
for f in fps:
    for p in f.Pads():
        if not p.GetNumber(): continue
        for l in (pcbnew.F_Cu, pcbnew.B_Cu):
            if p.IsOnLayer(l):
                ps = pcbnew.SHAPE_POLY_SET(); p.TransformShapeToPolygon(ps, l, 0, 5000, pcbnew.ERROR_INSIDE); o = ps.Outline(0)
                geo['pads'].append(dict(ref=f.GetReference(), pad=p.GetNumber(), net=p.GetNetname(), layer=b.GetLayerName(l), c=U(p.GetPosition()), drill=mm(p.GetDrillSize().x), pts=[U(o.CPoint(k)) for k in range(o.PointCount())]))
for t in b.GetTracks():
    if t.Type() == pcbnew.PCB_VIA_T: geo['vias'].append(dict(net=t.GetNetname(), c=U(t.GetPosition()), drill=mm(t.GetDrillValue())))
os.makedirs(WORK, exist_ok=True); json.dump(geo, open(WORK + '/copper.json', 'w'))
bb = b.GetBoardEdgesBoundingBox()
print('outline', round(mm(bb.GetWidth()) - .1, 3), 'x', round(mm(bb.GetHeight()) - .1, 3), 'thickness', mm(b.GetDesignSettings().GetBoardThickness()), 'copper layers', b.GetCopperLayerCount())
# parts list, reference column checked against the board
BOM = [
 ('PCB1', 'Fuse board 42 x 39 x 1.6 mm, 2 layers, 2 oz (70 um) copper', 'fuse-gerbers.zip', 1, '', 'Order 2 oz copper explicitly: the board is not good for 10 A with 1 oz'),
 ('F1 F2 (holders)', 'Horizontal MINI fuse holder 20 A', 'Keystone 3549-2', 2, 'C3206081', 'Buy one first and try it on a 1:1 print of the board. LCSC stock not checked'),
 ('F1', 'MINI fuse 10 A 32 V, red, saddle (Saddle kit only)', 'Littelfuse 0297010 (MINI 297)', 1, 'C151094', 'Plus one spare'),
 ('F1 (v2.0 saddle)', 'MINI fuse 3 A 32 V, violet, instead of the 10 A one', 'Littelfuse 0297003 (MINI 297)', 1, 'C151092', 'Plus one spare. LCSC may sell full bags only: any shop has these fuses'),
 ('F2', 'MINI fuse 5 A 32 V, tan, mount', 'Littelfuse 0297005 (MINI 297)', 1, 'C151093', 'Plus one spare'),
 ('U1', 'Ideal diode module 4-60 V 20 A', 'Pololu 5388', 1, '', 'Not found at LCSC; buy from Pololu or a dealer. Mind the direction: IN and OUT marks'),
 ('U1 (links)', 'Solid bare copper wire 1.6 to 1.8 mm diameter, 5 mm long (offcut of 14 AWG or 2.5 mm2 house wire)', 'generic', 4, '', 'Joins the module to the board'),
 ('D1', 'TVS 18 V unidirectional 600 W, SMB (DO-214AA)', 'SMBJ18A (Littelfuse, Vishay or equal)', 1, 'C168805', 'LCSC number is the MDD version; NOT SMBJ18CA'),
 ('W1 W2', 'Silicone wire 16 AWG tinned copper, 3.0 mm outside, red and black', 'generic', 1, '', 'Lengths in the Power kit guide'),
 ('W3', 'Silicone wire 18 AWG tinned copper, red and black', 'generic', 1, '', 'Lengths in the Power kit guide'),
 ('H1 H2', 'M3x4 button head screw (ISO 7380) and thin square nut M3 (DIN 562)', 'generic', 2, '', 'The nuts sit in the printed cradle; nothing is drilled in the mount. With cradle 11 only: one washer per screw, 0.5 mm thick, 7 mm in diameter at most'),
 ('C1 (not on this board)', '100 uF 35 V capacitor, soldered on the lead to the main board, next to the IN1 plug, with the 10 uF 50 V ceramic one', '-', 0, '', 'No part of 5.8 mm or less found: its place on the board stays empty')]
refs = {f.GetReference() for f in fps}; named = {w for r in BOM for w in r[0].replace('(', ' ').replace(')', ' ').split()}
assert refs <= named, refs - named
with open(H + '/parts.csv', 'w', newline='') as o:
    c = csv.writer(o); c.writerow(['Ref', 'Value', 'Maker reference', 'Quantity', 'LCSC', 'Note (PROTOTYPE: nothing made or tested)']); c.writerows(BOM)
for f in fps: print(f.GetReference(), f.GetValue(), U(f.GetPosition()), 'rot', f.GetOrientationDegrees(), 'side', 'top' if not f.IsFlipped() else 'bottom')
