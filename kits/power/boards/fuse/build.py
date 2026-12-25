#!/usr/bin/env python3
"""Fuse board of the HEMY Power kit, version for the printed cradle - PROTOTYPE, nothing made or tested.

Rebuild (KiCad 10): sh make.sh, or only the board with KiCad's own Python: python3 build.py
Writes fuse.kicad_pcb, fuse.kicad_pro, fuse.kicad_dru, fp-lib-table, fuse_parts.pretty/ and 3d/.

Coordinates are those of the CAD part "carte_fusibles", in mm: u to the right, w up, SEEN FROM THE PARTS SIDE.
The parts face the bottom plate of the mount, towards the person who opens it; the soldered back faces the DEC motor.
KiCad x = X0 + u, KiCad y = Y0 + 39 - w. Nothing is mirrored (the first version of the board, with its parts
towards the motor, was).
"""
import json, os, shutil, pcbnew
import stepbox as sb
from pcbnew import (F_Cu, B_Cu, F_SilkS, B_SilkS, F_Fab, F_CrtYd, F_Mask, B_Mask, Edge_Cuts, FromMM, VECTOR2I)

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, 'fuse_parts.pretty'); LIBNAME = 'fuse_parts'
PCB = os.path.join(HERE, 'fuse.kicad_pcb')
KLIB = '/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints/'
BW, BH, X0, Y0 = 42.0, 39.0, 100.0, 80.0

mm = FromMM
def V(x, y): return VECTOR2I(mm(x), mm(y))
def P(u, w): return V(X0 + u, Y0 + BH - w)          # spec frame -> KiCad

# ---------------------------------------------------------------- 3D models (simplified, nominal sizes)
BLK, TIN, GRN, AMB, CU = (.12, .12, .13), (.8, .8, .82), (.05, .33, .16), (.85, .45, .1), (.85, .5, .3)
def models():
    d = os.path.join(HERE, '3d'); os.makedirs(d, exist_ok=True)
    r = sb.rect
    # Keystone 3549-2: 17.8 x 10.0 x 5.8, tails 3.7 below the body (catalogue page 42). Fuse side = +y.
    s = [(r(-8.9, -5, 8.9, 5), 0, 5.8, BLK)]
    for x in (-3.75, 3.75):
        s += [(r(x-.9, 5.0, x+.9, 5.15), -3.7, 2.0, TIN), (r(x-.5, -5.15, x+.5, -5.0), -3.7, 2.0, TIN)]
    sb.write(d+'/keystone_3549-2.step', 'keystone_3549-2', s)
    # MINI fuse 297: body 10.9 x 8.8 x 3.8, blades 7.5 (hidden in the holder). Height of its axis read off
    # the scale of the holder drawing (about 2.1 mm), not a printed dimension.
    sb.write(d+'/fuse_mini_297.step', 'fuse_mini_297', [(r(-5.45, 5.16, 5.45, 5.0+8.8), .2, 4.0, AMB)])
    # Pololu 5388: 17.78 x 11.05 x 1.57 board, parts 1.4 above; IN to the left as on the maker's top view.
    s = [(r(-8.89, -5.525, 8.89, 5.525), 0, 1.57, GRN), (r(-2.55, .1, 3.3, 5.0), 1.57, 2.97, BLK),
         (r(-.3, -4.9, 1.3, -2.1), 1.57, 2.97, BLK)]
    for x in (-6.731, 6.731):
        for y in (-2.5, 2.5): s.append((sb.ngon(x, y, 1.8), -3.6, 2.4, CU))
    sb.write(d+'/pololu_5388.step', 'pololu_5388', s)

# ---------------------------------------------------------------- footprints
def fp_new(name, descr, smd=False):
    fp = pcbnew.FOOTPRINT(None); fp.SetFPID(pcbnew.LIB_ID(LIBNAME, name)); fp.SetLibDescription(descr)
    fp.SetAttributes(pcbnew.FP_SMD if smd else pcbnew.FP_THROUGH_HOLE)
    fp.Reference().SetText('REF**'); fp.Value().SetText(name)
    for t in (fp.Reference(), fp.Value()):
        t.SetTextSize(V(1, 1)); t.SetTextThickness(mm(.15)); t.SetPosition(V(0, 0))
    fp.Reference().SetLayer(F_SilkS); fp.Value().SetLayer(F_Fab); fp.Value().SetVisible(False)
    return fp

def pad(fp, num, x, y, size, drill=None, shape='circle', kind='th', layers=None, off=None):
    p = pcbnew.PAD(fp); sz = size if isinstance(size, tuple) else (size, size)
    p.SetShape({'circle': pcbnew.PAD_SHAPE_CIRCLE, 'rect': pcbnew.PAD_SHAPE_RECT, 'oval': pcbnew.PAD_SHAPE_OVAL}[shape])
    p.SetSize(V(*sz))
    if kind == 'th':
        p.SetAttribute(pcbnew.PAD_ATTRIB_PTH); p.SetLayerSet(p.PTHMask())
    elif kind == 'np':
        p.SetAttribute(pcbnew.PAD_ATTRIB_NPTH); p.SetLayerSet(p.UnplatedHoleMask()); p.SetLocalClearance(mm(.5))
    else:
        p.SetAttribute(pcbnew.PAD_ATTRIB_SMD); s = pcbnew.LSET(); s.AddLayer(F_Cu); s.AddLayer(F_Mask); p.SetLayerSet(s)
    if layers is not None: p.SetLayerSet(layers)
    if drill is not None:
        d = drill if isinstance(drill, tuple) else (drill, drill)
        p.SetDrillShape(pcbnew.PAD_DRILL_SHAPE_CIRCLE if d[0] == d[1] else pcbnew.PAD_DRILL_SHAPE_OBLONG)
        p.SetDrillSize(V(*d))
    p.SetNumber(num); p.SetPosition(V(x, y)); p.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)
    fp.Add(p); return p

def line(fp, a, b, layer, w=.15):
    s = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_SEGMENT); s.SetStart(V(*a)); s.SetEnd(V(*b))
    s.SetLayer(layer); s.SetWidth(mm(w)); fp.Add(s)
def poly(fp, pts, layer, w):
    for a, b in zip(pts, pts[1:]+pts[:1]): line(fp, a, b, layer, w)
def ftext(fp, t, x, y, size, layer=F_SilkS, ang=0):
    s = pcbnew.PCB_TEXT(fp); s.SetText(t); s.SetPosition(V(x, y)); s.SetLayer(layer)
    s.SetTextSize(V(size, size)); s.SetTextThickness(mm(max(.15, size*.15))); s.SetTextAngleDegrees(ang); fp.Add(s)
def ring(fp, x, y, d):
    m = pcbnew.LSET(); m.AddLayer(F_Mask); pad(fp, '', x, y, d, kind='smd', layers=m)      # opening in the mask only, no copper
def model(fp, name):
    m = pcbnew.FP_3DMODEL(); m.m_Filename = '${KIPRJMOD}/3d/' + name; m.m_Show = True; fp.Models().push_back(m)

def fp_holder():
    """Keystone 3549-2, catalogue page 42: rows 10.2 apart, clips 7.5 apart, holes 1.93 (fuse side) and 1.17."""
    fp = fp_new('Fuseholder_Blade_Mini_Keystone_3549-2_Horizontal',
                'Horizontal MINI blade fuse holder, Keystone 3549-2, 20 A, 17.8 x 10.0 x 5.8 mm, fuse enters at the 1.93 mm holes')
    nomask = pcbnew.LSET(); [nomask.AddLayer(l) for l in (F_Cu, B_Cu, B_Mask)]
    for n, x in (('1', -3.75), ('2', 3.75)):
        # Parts side: the pads are covered with solder mask except a narrow ring round each hole. No fillet can then
        # lift the fuse body (front) or reach the edge of U1 (back), and no mask ink ends up inside a component hole.
        pad(fp, n, x, -5.1, 3.5, 1.93, layers=nomask); ring(fp, x, -5.1, 2.2)
        pad(fp, n, x, 5.1, 2.2, 1.17, layers=nomask); ring(fp, x, 5.1, 1.5)
    x, a, b = 8.9, -5.0, 5.0
    poly(fp, [(-x, a), (x, a), (x, b), (-x, b)], F_Fab, .1)
    poly(fp, [(-5.45, -13.8), (5.45, -13.8), (5.45, -5), (-5.45, -5)], F_Fab, .1)
    # silk: sides, back between the pads, fuse outline in front
    s = 8.82
    line(fp, (-s, a+.08), (-s, b-.08), F_SilkS); line(fp, (s, a+.08), (s, b-.08), F_SilkS)
    for p, q in ((-s, -5.2), (-2.3, 2.3), (5.2, s)): line(fp, (p, b-.08), (q, b-.08), F_SilkS)
    for p, q in ((-s, -5.9), (-1.6, 1.6), (5.9, s)): line(fp, (p, a+.08), (q, a+.08), F_SilkS)
    for t in (-1, 1): line(fp, (t*5.45, -7.4), (t*5.45, -13.8), F_SilkS)
    line(fp, (-5.45, -13.8), (5.45, -13.8), F_SilkS)
    c = .05
    poly(fp, [(-x-c, a-c), (-5.5, a-c), (-5.5, -13.85), (5.5, -13.85), (5.5, a-c), (x+c, a-c), (x+c, b+c),
              (5.0, b+c), (5.0, 6.25), (-5.0, 6.25), (-5.0, b+c), (-x-c, b+c)], F_CrtYd, .05)
    model(fp, 'keystone_3549-2.step'); model(fp, 'fuse_mini_297.step'); return fp

def fp_module():
    """Pololu 5388 (rvp01b), maker's drawing 0J2086 and drill file 0J2100, seen from the top, IN to the left."""
    fp = fp_new('Pololu_5388_rvp01b_flat', 'Pololu 5388 ideal diode, 17.78 x 11.05 mm, soldered flat; 4 holes 2.18 mm, 13.46 x 5.00 mm')
    for n, x, y in (('1', -6.731, -2.5), ('2', -6.731, 2.5), ('3', 6.731, -2.5), ('4', 6.731, 2.5)):
        pad(fp, n, x, y, 3.4, 2.2)
        pad(fp, n, x + (.45 if x < 0 else -.45), y, (3.9, 4.1), shape='rect', kind='smd')
    x, y = 8.89, 5.525
    poly(fp, [(-x, -y), (x, -y), (x, y), (-x, y)], F_Fab, .1)
    poly(fp, [(-x, -y), (x, -y), (x, y), (-x, y)], F_CrtYd, .05)
    i = .1
    poly(fp, [(-x+i, -y+i), (x-i, -y+i), (x-i, y-i), (-x+i, y-i)], F_SilkS, .15)
    line(fp, (-1.6, 0), (1.6, 0), F_SilkS, .2); line(fp, (1.6, 0), (.9, -.6), F_SilkS, .2); line(fp, (1.6, 0), (.9, .6), F_SilkS, .2)
    # The four holes are symmetric: the module also fits turned by 180 degrees, and its joined GND pins would then carry
    # IN+ straight to the fuses. Pin names under the module, 'U1 OUT' beside it on the board (see TOP).
    for t, x, y in (('VIN', -2.6, -3.0), ('GND', -2.6, 2.6), ('VOUT', 2.5, -3.0), ('GND', 2.6, 2.6)): ftext(fp, t, x, y, .9)
    # The module has one small test hole off centre (maker's drill file: 0.47 in and 0.04 in from a corner). A plain hole
    # below it lets light through only when the module is the right way round.
    pad(fp, '', KEY[0], KEY[1], 1.2, 1.2, kind='np')
    model(fp, 'pololu_5388.step'); return fp

def fp_wire(name, descr, minus_dy, hole, size):
    """Two wire holes: 1 = + rounded pad at the origin, 2 = - square pad (same habit as IN1 on the main board)."""
    fp = fp_new(name, descr)
    pad(fp, '1', 0, 0, size, hole, shape='circle' if size[0] == size[1] else 'oval'); pad(fp, '2', 0, minus_dy, size, hole, shape='rect')
    a, b = size[0]/2, size[1]/2; lo, hi = min(0, minus_dy)-b, max(0, minus_dy)+b
    poly(fp, [(-a, lo), (a, lo), (a, hi), (-a, hi)], F_CrtYd, .05)
    return fp

# positions, frame of the CAD (u, w)
KEY = (3.05, 4.51)                        # test hole of the module, from its centre, in the footprint's own axes (y down)
HOLES = {'H1': (4.2, 34.4), 'H2': (38, 33.4)}
F1, F2, U1, D1 = (14, 14), (32.1, 14), (17.5, 32), (30.3, 33.5)
UW = {'W1': 3.25, 'W2': 3.25, 'W3': 2.9}  # wire holes: a little further in than the CAD pads (2.7), so that no solder reaches the rim of the cradle
WIRES = {  # ref: (w of +, w of -, hole, pad u x w). At least 0.8 mm between the pads of + and -, so that solder does not bridge them
    'W2': (8.1, 11.7, 2.0, (3.3, 2.8)), 'W1': (18.4, 14.8, 2.0, (3.3, 2.8)), 'W3': (26.05, 22.75, 1.5, (2.3, 2.3))}
WNAME = {'W1': ('WirePads_IN_16AWG', 'IN: two 16 AWG wires'), 'W2': ('WirePads_SADDLE_16AWG', 'Saddle output: two 16 AWG wires'),
         'W3': ('WirePads_IN1_18AWG', 'Mount output, to IN1 of the main board: two 18 AWG wires')}

def library():
    shutil.rmtree(LIB, ignore_errors=True)
    io = pcbnew.PCB_IO_KICAD_SEXPR(); io.CreateLibrary(LIB) if hasattr(io, 'CreateLibrary') else os.makedirs(LIB)
    fps = [fp_holder(), fp_module()]
    for r, (p, m, h, z) in WIRES.items(): fps.append(fp_wire(*WNAME[r], p-m, h, z))
    for f in fps: io.FootprintSave(LIB, f)
    for lib, n in (('Diode_SMD', 'D_SMB'), ('MountingHole', 'MountingHole_3.2mm_M3')):   # copies from KiCad's own library
        shutil.copy(KLIB + lib + '.pretty/' + n + '.kicad_mod', LIB)
    with open(os.path.join(HERE, 'fp-lib-table'), 'w') as f:
        f.write('(fp_lib_table\n  (version 7)\n  (lib (name "%s")(type "KiCad")(uri "${KIPRJMOD}/fuse_parts.pretty")(options "")(descr "Footprints of the fuse board"))\n)\n' % LIBNAME)

# ---------------------------------------------------------------- project and rules
def project():
    cls = lambda n, clr, pr, pats=None: dict(name=n, clearance=clr, track_width=2.0 if clr > .3 else .5, via_diameter=.8, via_drill=.4,
        microvia_diameter=.3, microvia_drill=.1, diff_pair_gap=.25, diff_pair_width=.2, diff_pair_via_gap=.25, bus_width=12, wire_width=6,
        line_style=0, pcb_color='rgba(0, 0, 0, 0.000)', schematic_color='rgba(0, 0, 0, 0.000)', priority=pr)
    pro = {'board': {'design_settings': {
              'rules': {'min_clearance': .2, 'min_track_width': .2, 'min_copper_edge_clearance': .3, 'min_hole_clearance': .25,
                        'min_hole_to_hole': .5, 'min_through_hole_diameter': .3, 'min_via_diameter': .6, 'min_via_annular_width': .15,
                        'min_text_height': .8, 'min_text_thickness': .1, 'min_silk_clearance': .0, 'solder_mask_to_copper_clearance': .0,
                        'min_resolved_spokes': 1, 'max_error': .005, 'min_connection': .25},
              'defaults': {'zones': {'min_clearance': .5}}, 'drc_exclusions': [], 'rule_severities': {k: 'warning' for k in ('missing_courtyard', 'npth_inside_courtyard', 'pth_inside_courtyard')}}},
           'meta': {'filename': 'fuse.kicad_pro', 'version': 3},
           'net_settings': {'classes': [cls('Default', .2, 2147483647), cls('Power12V', .5, 0)], 'meta': {'version': 5},
              'netclass_patterns': [{'netclass': 'Power12V', 'pattern': n} for n in ('VIN_RAW', 'VSTAR', 'V_SADDLE', 'V_MOUNT')]},
           'text_variables': {}}
    json.dump(pro, open(os.path.join(HERE, 'fuse.kicad_pro'), 'w'), indent=2)
    open(os.path.join(HERE, 'fuse.kicad_dru'), 'w').write('''(version 1)
# 12 V copper stays 0.5 mm from the board edge
(rule "12V to edge"
  (condition "A.NetClass == 'Power12V'")
  (constraint edge_clearance (min 0.5mm)))
# 12 V nets 0.5 mm from any other net
(rule "12V to other nets"
  (condition "A.NetClass == 'Power12V' && A.NetName != B.NetName")
  (constraint clearance (min 0.5mm)))
''')

# ---------------------------------------------------------------- board
def build():
    models(); library(); project()
    if os.path.exists(PCB): os.remove(PCB)
    b = pcbnew.NewBoard(PCB)
    ds = b.GetDesignSettings(); ds.SetBoardThickness(mm(1.6)); ds.SetAuxOrigin(P(0, 0)); ds.SetGridOrigin(P(0, 0))
    nets = {}
    for n in ('VIN_RAW', 'VSTAR', 'V_SADDLE', 'V_MOUNT', 'GND'):
        nets[n] = pcbnew.NETINFO_ITEM(b, n); b.Add(nets[n])

    def place(ref, name, at, rot, value, padnets, refpos=None, refsize=1.0, refang=0):
        fp = pcbnew.FootprintLoad(LIB, name); fp.SetFPID(pcbnew.LIB_ID(LIBNAME, name)); b.Add(fp)
        fp.SetReference(ref); fp.SetValue(value); fp.SetPosition(P(*at)); fp.SetOrientationDegrees(rot); fp.Value().SetVisible(False)
        r = fp.Reference()
        if refpos:
            r.SetPosition(P(*refpos)); r.SetTextSize(V(refsize, refsize)); r.SetTextThickness(mm(.15*refsize)); r.SetTextAngleDegrees(refang)
        else: r.SetVisible(False)
        for p in fp.Pads():
            if p.GetNumber() in padnets: p.SetNet(nets[padnets[p.GetNumber()]])
        return fp
    H = 'Fuseholder_Blade_Mini_Keystone_3549-2_Horizontal'
    # turned by 180 degrees: the wide pins (1.93 holes), where the fuse enters, look down (w = 8.9)
    place('F1', H, F1, 180, 'MINI 3 A, or 10 A with the Saddle kit, in Keystone 3549-2', {'1': 'VSTAR', '2': 'V_SADDLE'})
    place('F2', H, F2, 180, '5 A MINI in Keystone 3549-2', {'1': 'VSTAR', '2': 'V_MOUNT'})
    place('U1', 'Pololu_5388_rvp01b_flat', U1, 0, 'Pololu 5388', {'1': 'VIN_RAW', '2': 'GND', '3': 'VSTAR', '4': 'GND'})
    place('D1', 'D_SMB', D1, 0, 'SMBJ18A', {'1': 'VSTAR', '2': 'GND'}, (32.3, 36.75), .9)
    for r, w in WIRES.items():
        place(r, WNAME[r][0], (UW[r], w[0]), 0, {'W1': 'IN 16 AWG', 'W2': 'SADDLE 16 AWG', 'W3': 'IN1 18 AWG'}[r],
              {'1': {'W1': 'VIN_RAW', 'W2': 'V_SADDLE', 'W3': 'V_MOUNT'}[r], '2': 'GND'})
    for r, h in HOLES.items():
        place(r, 'MountingHole_3.2mm_M3', h, 0, 'M3', {})

    # outline, corners of 1 mm as in the CAD
    import math
    def edge(kind):
        s = pcbnew.PCB_SHAPE(b, kind); s.SetLayer(Edge_Cuts); s.SetWidth(mm(.1)); b.Add(s); return s
    r, k = 1.0, 1 - math.sqrt(.5)
    for p, q in (((r, 0), (BW-r, 0)), ((BW, r), (BW, BH-r)), ((BW-r, BH), (r, BH)), ((0, BH-r), (0, r))):
        s = edge(pcbnew.SHAPE_T_SEGMENT); s.SetStart(P(*p)); s.SetEnd(P(*q))
    for p, m, q in (((0, r), (k*r, k*r), (r, 0)), ((BW-r, 0), (BW-k*r, k*r), (BW, r)), ((BW, BH-r), (BW-k*r, BH-k*r), (BW-r, BH)), ((r, BH), (k*r, BH-k*r), (0, BH-r))):
        edge(pcbnew.SHAPE_T_ARC).SetArcGeometry(P(*p), P(*m), P(*q))

    # keep-outs
    def keepout(name, center, r, layers, box=None):
        z = pcbnew.ZONE(b); z.SetIsRuleArea(True); z.SetZoneName(name)
        ls = pcbnew.LSET(); [ls.AddLayer(l) for l in layers]; z.SetLayerSet(ls)
        z.SetDoNotAllowZoneFills(True); z.SetDoNotAllowTracks(True); z.SetDoNotAllowVias(True); z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False)
        o = z.Outline(); o.NewOutline()
        rr = r/math.cos(math.pi/48)
        if box:
            for q in ((box[0], box[1]), (box[2], box[1]), (box[2], box[3]), (box[0], box[3])): k = P(*q); o.Append(k.x, k.y)
        else:
          for i in range(48):
              q = P(center[0]+rr*math.cos(i*math.pi/24), center[1]+rr*math.sin(i*math.pi/24)); o.Append(q.x, q.y)
        b.Add(z)
    for r, h in HOLES.items(): keepout('no copper 4 mm '+r, h, 4.0, (F_Cu, B_Cu))
    # Bare metal on the underside of the module, read on the maker's photo: no copper of another net on the board just below it
    keepout('bare test pad under U1', (U1[0]-2.87, U1[1]+4.52), 1.1, (F_Cu,))
    keepout('bare VIN pad and via under U1', None, 0, (F_Cu,), (U1[0]-2.0, U1[1]-2.0, U1[0]+1.4, U1[1]+.1))

    # copper areas
    def zone(net, layers, pts, prio):
        for l in layers:
            z = pcbnew.ZONE(b); z.SetLayer(l); z.SetNet(nets[net]); z.SetAssignedPriority(prio)
            o = z.Outline(); o.NewOutline()
            for q in pts: k = P(*q); o.Append(k.x, k.y)
            z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL); z.SetLocalClearance(mm(.5)); z.SetMinThickness(mm(.3))
            z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS); z.SetZoneName('%s_%s_%d' % (net, 'F' if l == F_Cu else 'B', prio))
            z.SetCornerSmoothingType(2); z.SetCornerRadius(mm(.4)); b.Add(z)
    R = lambda u0, w0, u1, w1: [(u0, w0), (u1, w0), (u1, w1), (u0, w1)]
    # Front copper stops at w = 1.5: the lips of the cradle press on w < 1. Under a clip of a fuse holder the front
    # copper always belongs to that clip, because its brass lies on the mask.
    zone('V_SADDLE', (F_Cu,), [(.5, 1.5), (12.9, 1.5), (12.9, 20.1), (8.2, 20.1), (8.2, 9.65), (.5, 9.65)], 10)
    zone('V_SADDLE', (B_Cu,), [(.5, 1.1), (1.1, .5), (13.0, .5), (13.0, 9.65), (.5, 9.65)], 10)      # cut corner: the board has 1 mm corners
    zone('V_MOUNT', (F_Cu,), [(26.3, 7.0), (30.5, 7.0), (30.5, 26.5), (7.6, 26.5), (6.8, 27.4), (1.2, 27.4), (1.2, 24.3), (26.3, 24.3)], 12)
    zone('VIN_RAW', (B_Cu,), [(.5, 16.7), (12.6, 16.7), (12.6, 20.0), (13.5, 20.7), (13.8, 20.7), (19.4, 26.6), (19.4, 31.4), (20.4, 32.4), (20.4, 38.5),
                              (8.3, 38.5), (8.3, 32.2), (13.0, 31.6), (13.0, 27.2), (6.9, 27.2), (6.9, 25.7), (4.6, 22.9), (4.6, 21.1), (.5, 21.1)], 9)
    zone('VIN_RAW', (F_Cu,), R(8.3, 32.2, 18.7, 38.5), 9)
    zone('VSTAR', (F_Cu,), R(13.5, 6.6, 25.7, 23.7), 8)                      # F1, input clip
    zone('VSTAR', (F_Cu,), [(31.1, 6.6), (41.5, 6.6), (41.5, 28.8), (34.7, 28.8), (34.7, 26.5), (31.1, 26.5)], 7)   # F2, input clip
    zone('VSTAR', (F_Cu,), R(19.3, 32.2, 30.1, 38.5), 6)                     # U1 VOUT and D1
    zone('VSTAR', (B_Cu,), [(13.5, .5), (40.9, .5), (41.5, 1.1), (41.5, 37.9), (40.9, 38.5), (19.0, 38.5), (19.0, 26.0), (13.5, 20.5)], 5)
    zone('GND', (F_Cu,), [(.5, 10.15), (7.7, 10.15), (7.7, 20.6), (13.0, 20.6), (13.0, 23.7), (.5, 23.7), (.5, 20.6), (5.4, 20.6), (5.4, 16.5), (.5, 16.5)], 1)
    zone('GND', (F_Cu,), [(8.2, 27.0), (34.2, 27.0), (34.2, 35.6), (30.7, 35.6), (30.7, 31.7), (8.2, 31.7)], 0)
    zone('GND', (B_Cu,), R(.5, 10.15, 7.9, 16.2), 1)
    zone('GND', (B_Cu,), [(.5, 21.6), (4.1, 21.6), (4.1, 23.1), (6.4, 25.9), (6.4, 27.7), (12.6, 27.7), (12.6, 31.6), (.5, 31.6)], 0)

    # stitching vias, tented; none below a line of text
    def via(net, u, w):
        v = pcbnew.PCB_VIA(b); v.SetPosition(P(u, w)); v.SetWidth(mm(.8)); v.SetDrill(mm(.4)); v.SetNet(nets[net]); b.Add(v)
    for u in (14.6, 20.6, 22.6, 24.7):
        for w in (10.8, 13.4, 16.0, 19.8): via('VSTAR', u, w)
    for u in (32.0, 33.0, 38.8, 40.5):
        for w in (10.8, 13.4, 16.0, 19.8): via('VSTAR', u, w)
    for q in ((21.6, 33.2), (21.6, 34.8), (21.6, 36.4)): via('VSTAR', *q)
    for q in ((14.2, 32.9), (14.2, 34.4), (17.8, 35.4), (17.8, 37.0)): via('VIN_RAW', *q)
    for q in ((1.8, 2.3), (6.6, 2.3), (9.3, 2.3), (12.2, 4.95)): via('V_SADDLE', *q)
    for q in ((5.6, 13.2), (6.9, 13.2)): via('GND', *q)

    # silkscreen
    def text(t, u, w, size, layer=F_SilkS, ang=0, bold=False):
        s = pcbnew.PCB_TEXT(b); s.SetText(t); s.SetPosition(P(u, w)); s.SetLayer(layer); s.SetTextSize(V(size, size))
        s.SetTextThickness(mm(max(.15, size*(.2 if bold else .15)))); s.SetTextAngleDegrees(ang)      # 0.15 mm: a line most makers can print
        if layer == B_SilkS: s.SetMirrored(True)
        b.Add(s)
    def bar(u0, w0, u1, w1, wid=.2):
        s = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_SEGMENT); s.SetLayer(F_SilkS); s.SetWidth(mm(wid)); s.SetStart(P(u0, w0)); s.SetEnd(P(u1, w1)); b.Add(s)
    TOP(text, bar); BOTTOM(text)

    b.BuildConnectivity(); pcbnew.ZONE_FILLER(b).Fill(b.Zones()); b.BuildConnectivity()
    pcbnew.SaveBoard(PCB, b)
    stackup(); project()                       # KiCad rewrites the project file when it saves: put ours back

def TOP(t, bar):
    # between the two fuses, always visible
    t('UNPLUG', 23.05, 6.3, 1.15, bold=True); t('FIRST', 23.05, 4.3, 1.15, bold=True)
    # above the holders
    t('F1 SADDLE 3 A', 17.3, 22.85, 1.2, bold=True); t('10 A: SADDLE KIT ONLY', 17.3, 21.2, .85, bold=True)
    t('F2 MOUNT 5 A', 32.8, 22.85, 1.2, bold=True)
    t('WIRES FROM BOTTOM TO TOP:', 18.6, 25.65, .8); t('SADDLE+ SADDLE- IN- IN+ IN1- IN1+', 21.4, 24.4, .8)
    # seen when the fuse is out
    t('F1', 11.3, 6.2, 1.5, bold=True); t('3 A', 15.6, 6.2, 1.5, bold=True); t('10 A: Saddle', 14, 4.0, .9); t('kit only', 14, 2.6, .9)
    t('F2', 29.6, 6.2, 1.5, bold=True); t('5 A', 33.8, 6.2, 1.5, bold=True); t('mount', 32.1, 4.0, .9)
    t('12 V', 39.8, 6.0, 1.0, bold=True); t('ONLY', 39.8, 4.4, 1.0, bold=True)
    # wire holes: the sign beside each hole, the name beside each pair (the body of F1 leaves no room for more)
    for w, c in ((8.1, '+'), (11.7, '-'), (14.8, '-'), (18.4, '+')): t(c, .85, w, .95, bold=True)
    t('IN', .87, 16.6, .85, bold=True); t('SADDLE', 3.2, 5.7, .95, bold=True)
    bar(.87, 9.0, .87, 11.2)                                                       # ties the two signs of SADDLE together
    t('IN1 -', 6.9, 22.8, .85); t('IN1 +', 6.9, 26.0, .85)
    # module: these marks stay visible beside it
    t('IN', 10.2, 38.25, .95, bold=True); t('MATCH IN AND OUT', 17.1, 38.25, .8); t('OUT', 24.6, 38.25, .95, bold=True)
    t('BAND', 28.2, 36.75, .85)
    t('HEMY Power', 37.9, 27.6, .8, bold=True); t('- prototype', 37.9, 26.2, .8)

def BOTTOM(t):
    B = B_SilkS
    t('SADDLE +', 6.6, 5.8, .9, B, bold=True)
    t('SADDLE -', 9.0, 11.9, .9, B, bold=True); t('IN -', 7.0, 14.8, 1.0, B, bold=True); t('IN +', 7.0, 18.0, 1.0, B, bold=True)
    t('IN1 - (square pin)', 10.9, 22.8, .8, B); t('IN1 +', 7.6, 26.1, .9, B, bold=True)
    t('HEMY Power - prototype', 30.5, 24.9, 1.0, B, bold=True); t('FUSE BOARD - NOT TESTED', 30.5, 23.2, .9, B)
    t('F1 3 A', 17.55, 15.6, 1.0, B, bold=True); t('SADDLE', 17.55, 14.1, .85, B); t('10 A if', 17.55, 12.7, .8, B); t('Saddle kit', 17.55, 11.4, .8, B)
    t('F2 5 A', 35.9, 14.8, 1.0, B, bold=True); t('MOUNT', 35.9, 13.2, .85, B)
    t('_'*38, 27.5, 6.3, .8, B)                                                   # upper edge of the solid strip of the cradle
    t('NO SOLDER BELOW THIS LINE', 27.5, 4.7, .8, B); t('TAILS MAX 2.1 mm, CRADLE 11: 1.5', 27.5, 3.0, .8, B, bold=True)
    t('12 V ONLY', 6.8, 3.7, 1.0, B, bold=True)
    t('LIGHT HOLE', 25.4, 26.9, .8, B)                                            # must show light through the test hole of U1
    t('VIN', 14.0, 35.9, .9, B); t('GND', 14.4, 29.5, .9, B); t('VOUT', 28.2, 34.5, .9, B); t('GND', 27.6, 29.5, .9, B)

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
    build(); print('written', PCB)
