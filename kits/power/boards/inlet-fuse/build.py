#!/usr/bin/env python3
"""Inlet fuse board of kit v2.1 (HEMY v2.x): one 15 A MINI blade fuse, F3, right behind the 12 V inlet - PROTOTYPE, nothing made or tested.

Rebuild (KiCad 10): sh make.sh, or only the board with KiCad's own Python: python3 build.py
Writes inlet.kicad_pcb, inlet.kicad_pro, inlet.kicad_dru, fp-lib-table, inlet_parts.pretty/ and 3d/.

Coordinates in mm: u to the right, v up, from the lower left corner, SEEN FROM THE PARTS SIDE.
KiCad x = X0 + u, KiCad y = Y0 + 13.5 - v. Nothing is mirrored.
"""
import json, math, os, shutil, pcbnew
import stepbox as sb
from pcbnew import (F_Cu, B_Cu, F_SilkS, B_SilkS, F_Fab, F_CrtYd, Edge_Cuts, FromMM, VECTOR2I)

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, 'inlet_parts.pretty'); LIBNAME = 'inlet_parts'
PCB = os.path.join(HERE, 'inlet.kicad_pcb')
# ---- fixed interface with the printed box
BW, BH, RC, TH = 16.0, 13.5, 0.5, 1.6                    # outline, corner radius, thickness
F3 = (8.0, 6.75)                                         # centre of the fuse holder, long side along u
WIRES = {'W1': ((3.05, 11.70), 'IN'), 'W2': ((12.95, 1.80), 'OUT')}
WIRE_HOLE, WIRE_PAD = 2.0, (4.0, 2.5)                    # 16 AWG. 2.5 mm in v: 0.55 mm to the board edge, 0.33 mm to the holder body. Holes 0.05 mm inwards, so that 0.30 mm of copper stays on the edge side (JLCPCB asks for 0.254 at 2 oz)
# ---- Keystone 3568, catalogue page 42 (M65p42.pdf). The two legs of one contact are 3.4 mm apart ACROSS the holder (along v).
BODY = (16.00, 6.73, 7.37); LEG = (1.57, .41, 2.79); PITCH_U, PITCH_V, LEG_HOLE = 9.9, 3.4, 1.75
# The maker draws holes of 1.60, but a leg of 1.57 x 0.41 is 1.62 across its corners, and a plated hole may come out 0.08 smaller
# than ordered. 1.75 lets the leg in even then (1.67). KiCad's own footprint for the 3568 has 1.78.
LEG_PAD = 2.8
# ---- copper
EDGE, GAP = 0.5, 2.0                                     # copper to board edge; between IN and OUT (1.5 asked)

X0, Y0 = 100.0, 80.0
mm = FromMM
def V(x, y): return VECTOR2I(mm(x), mm(y))
def P(u, v): return V(X0 + u, Y0 + BH - v)               # board frame -> KiCad

# ---------------------------------------------------------------- 3D models (simplified, nominal sizes)
BLU, FUS, TIN = (.05, .22, .62), (.25, .5, .9), (.8, .8, .82)
def models():
    d = os.path.join(HERE, '3d'); os.makedirs(d, exist_ok=True)
    r = sb.rect; x, y, z = BODY[0]/2, BODY[1]/2, BODY[2]
    # Body with its two windows. The windows (1.1 to 6.5 from the middle, 4.1 wide) are read off the scale of the drawing.
    a, b, c = 1.1, 6.5, 2.05
    s = [(r(-x, -y, x, y), 0, 1.0, BLU), (r(-x, -y, x, -c), 1.0, z, BLU), (r(-x, c, x, y), 1.0, z, BLU)]
    for p, q in ((-x, -b), (-a, a), (b, x)): s.append((r(p, -c, q, c), 1.0, z, BLU))
    for t in (-1, 1):
        for w in (-1, 1):
            u, v = t*PITCH_U/2, w*PITCH_V/2
            s.append((r(u-LEG[0]/2, v-LEG[1]/2, u+LEG[0]/2, v+LEG[1]/2), -LEG[2], 6.5, TIN))      # leg, and one side of the clip
    sb.write(d+'/keystone_3568-15.step', 'keystone_3568-15', s)
    # MINI fuse 297: body 10.9 x 3.8 x 8.8, blades 7.5 (hidden in the holder), 16.3 in all
    sb.write(d+'/fuse_mini_297_15A.step', 'fuse_mini_297_15A', [(r(-5.45, -1.9, 5.45, 1.9), z, z+8.8, FUS)])

# ---------------------------------------------------------------- footprints
def fp_new(name, descr):
    fp = pcbnew.FOOTPRINT(None); fp.SetFPID(pcbnew.LIB_ID(LIBNAME, name)); fp.SetLibDescription(descr)
    fp.SetAttributes(pcbnew.FP_THROUGH_HOLE)
    fp.Reference().SetText('REF**'); fp.Value().SetText(name)
    for t in (fp.Reference(), fp.Value()):
        t.SetTextSize(V(1, 1)); t.SetTextThickness(mm(.15)); t.SetPosition(V(0, 0))
    fp.Reference().SetLayer(F_SilkS); fp.Value().SetLayer(F_Fab); fp.Value().SetVisible(False)
    return fp

def pad(fp, num, x, y, size, drill):
    p = pcbnew.PAD(fp); p.SetShape(pcbnew.PAD_SHAPE_CIRCLE if size[0] == size[1] else pcbnew.PAD_SHAPE_OVAL)
    p.SetSize(V(*size)); p.SetAttribute(pcbnew.PAD_ATTRIB_PTH); p.SetLayerSet(p.PTHMask())
    p.SetDrillShape(pcbnew.PAD_DRILL_SHAPE_CIRCLE); p.SetDrillSize(V(drill, drill))
    p.SetNumber(num); p.SetPosition(V(x, y)); p.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)
    fp.Add(p); return p

def line(fp, a, b, layer, w=.15):
    s = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_SEGMENT); s.SetStart(V(*a)); s.SetEnd(V(*b))
    s.SetLayer(layer); s.SetWidth(mm(w)); fp.Add(s)
def box(fp, x, y, layer, w):
    q = [(-x, -y), (x, -y), (x, y), (-x, y)]
    for a, b in zip(q, q[1:]+q[:1]): line(fp, a, b, layer, w)
def model(fp, name):
    m = pcbnew.FP_3DMODEL(); m.m_Filename = '${KIPRJMOD}/3d/' + name; m.m_Show = True; fp.Models().push_back(m)

HOLDER = 'Fuseholder_Blade_Mini_Keystone_3568'
def fp_holder():
    """1 = left contact, 2 = right contact, two legs each. The holder is as long as the board: only its long sides are drawn."""
    fp = fp_new(HOLDER, 'MINI blade fuse holder, Keystone 3568, 30 A, 16.00 x 6.73 x 7.37 mm, fuse from the top, 4 holes %.2f mm, 9.9 x 3.4 mm' % LEG_HOLE)
    for n, x in (('1', -PITCH_U/2), ('2', PITCH_U/2)):
        for y in (-PITCH_V/2, PITCH_V/2): pad(fp, n, x, y, (LEG_PAD, LEG_PAD), LEG_HOLE)
    x, y = BODY[0]/2, BODY[1]/2
    box(fp, x, y, F_Fab, .1); box(fp, 5.45, 1.9, F_Fab, .1); box(fp, x+.05, y+.05, F_CrtYd, .05)
    for t in (-1, 1): line(fp, (-x+.4, t*(y+.1)), (x-.4, t*(y+.1)), F_SilkS)         # also the limit for the solder of the wires
    model(fp, 'keystone_3568-15.step'); model(fp, 'fuse_mini_297_15A.step'); return fp

WIREFP = 'WirePad_16AWG'
def fp_wire():
    fp = fp_new(WIREFP, 'Hole 2.0 mm for one 16 AWG wire, wire from the back, soldered on the parts side')
    pad(fp, '1', 0, 0, WIRE_PAD, WIRE_HOLE); box(fp, WIRE_PAD[0]/2, WIRE_PAD[1]/2, F_CrtYd, .05); return fp

def library():
    shutil.rmtree(LIB, ignore_errors=True)
    io = pcbnew.PCB_IO_KICAD_SEXPR(); io.CreateLibrary(LIB) if hasattr(io, 'CreateLibrary') else os.makedirs(LIB)
    for f in (fp_holder(), fp_wire()): io.FootprintSave(LIB, f)
    with open(os.path.join(HERE, 'fp-lib-table'), 'w') as f:
        f.write('(fp_lib_table\n  (version 7)\n  (lib (name "%s")(type "KiCad")(uri "${KIPRJMOD}/inlet_parts.pretty")(options "")(descr "Footprints of the inlet fuse board"))\n)\n' % LIBNAME)

# ---------------------------------------------------------------- project and rules
def project():
    cls = lambda n, clr, pr: dict(name=n, clearance=clr, track_width=2.0 if clr > .3 else .5, via_diameter=.8, via_drill=.4,
        microvia_diameter=.3, microvia_drill=.1, diff_pair_gap=.25, diff_pair_width=.2, diff_pair_via_gap=.25, bus_width=12, wire_width=6,
        line_style=0, pcb_color='rgba(0, 0, 0, 0.000)', schematic_color='rgba(0, 0, 0, 0.000)', priority=pr)
    pro = {'board': {'design_settings': {
              'rules': {'min_clearance': .2, 'min_track_width': .2, 'min_copper_edge_clearance': EDGE, 'min_hole_clearance': .25,
                        'min_hole_to_hole': .5, 'min_through_hole_diameter': .3, 'min_via_diameter': .6, 'min_via_annular_width': .25,
                        'min_text_height': .8, 'min_text_thickness': .15, 'min_silk_clearance': .1, 'solder_mask_to_copper_clearance': .0,
                        'min_resolved_spokes': 1, 'max_error': .005, 'min_connection': .25},
              'defaults': {'zones': {'min_clearance': 1.5}}, 'drc_exclusions': [], 'rule_severities': {k: 'warning' for k in ('missing_courtyard', 'npth_inside_courtyard', 'pth_inside_courtyard')}}},
           'meta': {'filename': 'inlet.kicad_pro', 'version': 3},
           'net_settings': {'classes': [cls('Default', .2, 2147483647), cls('Power12V', 1.5, 0)], 'meta': {'version': 5},
              'netclass_patterns': [{'netclass': 'Power12V', 'pattern': n} for n in ('IN', 'OUT')]},
           'text_variables': {}}
    json.dump(pro, open(os.path.join(HERE, 'inlet.kicad_pro'), 'w'), indent=2)
    open(os.path.join(HERE, 'inlet.kicad_dru'), 'w').write('''(version 1)
# 12 V copper stays 0.5 mm from the board edge
(rule "12V to edge"
  (condition "A.NetClass == 'Power12V'")
  (constraint edge_clearance (min 0.5mm)))
# IN and OUT stay 1.5 mm apart: only the fuse joins them
(rule "IN to OUT"
  (condition "A.NetClass == 'Power12V' && A.NetName != B.NetName")
  (constraint clearance (min 1.5mm)))
''')

# ---------------------------------------------------------------- board
def build():
    models(); library(); project()
    if os.path.exists(PCB): os.remove(PCB)
    b = pcbnew.NewBoard(PCB)
    ds = b.GetDesignSettings(); ds.SetBoardThickness(mm(TH)); ds.SetAuxOrigin(P(0, 0)); ds.SetGridOrigin(P(0, 0))
    nets = {}
    for n in ('IN', 'OUT'): nets[n] = pcbnew.NETINFO_ITEM(b, n); b.Add(nets[n])

    def place(ref, name, at, value, padnets):
        fp = pcbnew.FootprintLoad(LIB, name); fp.SetFPID(pcbnew.LIB_ID(LIBNAME, name)); b.Add(fp)
        fp.SetReference(ref); fp.SetValue(value); fp.SetPosition(P(*at)); fp.Value().SetVisible(False); fp.Reference().SetVisible(False)
        for p in fp.Pads(): p.SetNet(nets[padnets[p.GetNumber()]])
    place('F3', HOLDER, F3, '15 A MINI in Keystone 3568-15', {'1': 'IN', '2': 'OUT'})
    for r, (at, n) in WIRES.items(): place(r, WIREFP, at, n + ' 16 AWG', {'1': n})

    # outline
    def edge(kind):
        s = pcbnew.PCB_SHAPE(b, kind); s.SetLayer(Edge_Cuts); s.SetWidth(mm(.1)); b.Add(s); return s
    r, k = RC, 1 - math.sqrt(.5)
    for p, q in (((r, 0), (BW-r, 0)), ((BW, r), (BW, BH-r)), ((BW-r, BH), (r, BH)), ((0, BH-r), (0, r))):
        s = edge(pcbnew.SHAPE_T_SEGMENT); s.SetStart(P(*p)); s.SetEnd(P(*q))
    for p, m, q in (((0, r), (k*r, k*r), (r, 0)), ((BW-r, 0), (BW-k*r, k*r), (BW, r)), ((BW, BH-r), (BW-k*r, BH-k*r), (BW-r, BH)), ((r, BH), (k*r, BH-k*r), (0, BH-r))):
        edge(pcbnew.SHAPE_T_ARC).SetArcGeometry(P(*p), P(*m), P(*q))

    # copper: one half of the board for each net, on both faces, joined by the soldered holes. No thermal relief.
    def zone(net, u0, v0, u1, v1):
        for l in (F_Cu, B_Cu):
            z = pcbnew.ZONE(b); z.SetLayer(l); z.SetNet(nets[net]); z.SetAssignedPriority(0)
            o = z.Outline(); o.NewOutline()
            for q in ((u0, v0), (u1, v0), (u1, v1), (u0, v1)): t = P(*q); o.Append(t.x, t.y)
            z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL); z.SetLocalClearance(mm(1.5)); z.SetMinThickness(mm(.3))
            z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS); z.SetZoneName('%s_%s' % (net, 'F' if l == F_Cu else 'B'))
            z.SetCornerSmoothingType(2); z.SetCornerRadius(mm(.5)); b.Add(z)
    zone('IN', EDGE, EDGE, F3[0]-GAP/2, BH-EDGE); zone('OUT', F3[0]+GAP/2, EDGE, BW-EDGE, BH-EDGE)

    # silkscreen
    def text(t, u, v, size, layer=F_SilkS, bold=False):
        s = pcbnew.PCB_TEXT(b); s.SetText(t); s.SetPosition(P(u, v)); s.SetLayer(layer); s.SetTextSize(V(size, size))
        s.SetTextThickness(mm(max(.15, size*(.19 if bold else .15))))        # 0.15 mm: a line most makers can print
        if layer == B_SilkS: s.SetMirrored(True)
        b.Add(s)
    TOP(text); BOTTOM(lambda *a, **k: text(*a, layer=B_SilkS, **k))

    b.BuildConnectivity(); pcbnew.ZONE_FILLER(b).Fill(b.Zones()); b.BuildConnectivity()
    pcbnew.SaveBoard(PCB, b)
    stackup(); project()                       # KiCad rewrites the project file when it saves: put ours back

def TOP(t):          # in the two strips beside the holder, visible with the fuse in place
    t('IN', 6.35, 11.75, 1.4, bold=True); t('HEMY v2.1', 11.75, 12.5, .95, bold=True); t('INLET FUSE', 11.75, 11.0, .85)
    t('OUT', 9.15, 1.75, 1.1, bold=True); t('15 A MAX', 3.75, 2.4, .95, bold=True); t('prototype', 3.75, .95, .85)

def BOTTOM(t):
    t('IN', 6.35, 11.75, 1.4, bold=True); t('HEMY v2.1', 11.75, 12.5, .95, bold=True); t('INLET FUSE', 11.75, 11.0, .85)
    t('15 A', 8, 8.75, 1.1, bold=True); t('MAX', 8, 7.2, 1.1, bold=True)
    t('TAILS MAX', 8, 5.5, .85); t('1.5 mm', 8, 4.2, .9)
    t('OUT', 9.15, 1.75, 1.1, bold=True); t('F3  12 V', 3.75, 2.4, .9, bold=True); t('prototype', 3.75, .95, .85)

def stackup():
    """2 oz copper written into the file (0.070 mm on both faces)."""
    s = open(PCB).read()
    st = '''\t\t(stackup
\t\t\t(layer "F.SilkS" (type "Top Silk Screen"))
\t\t\t(layer "F.Mask" (type "Top Solder Mask") (thickness 0.01))
\t\t\t(layer "F.Cu" (type "copper") (thickness 0.07))
\t\t\t(layer "dielectric 1" (type "core") (thickness 1.44) (material "FR4") (epsilon_r 4.5) (loss_tangent 0.02))
\t\t\t(layer "B.Cu" (type "copper") (thickness 0.07))
\t\t\t(layer "B.Mask" (type "Bottom Solder Mask") (thickness 0.01))
\t\t\t(layer "B.SilkS" (type "Bottom Silk Screen"))
\t\t\t(copper_finish "HAL lead-free")
\t\t\t(dielectric_constraints no)
\t\t)
'''
    i = s.index('(setup'); j = s.index('\n', i) + 1
    assert '(stackup' not in s
    open(PCB, 'w').write(s[:j] + st + s[j:])

if __name__ == '__main__':
    build(); print('written', os.path.basename(PCB))
