#!/usr/bin/env python3
"""Saddle 12 V outlet board, kit v2.2 - PROTOTYPE, never made or tested.

Run with KiCad 10's Python:
  /Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3 build.py

Coordinates are the saddle axes of the specification (mm):
  x to the right seen from outside, y to the rear (front face of the saddle at y = -50), z up.
  KiCad x = 100 + x, KiCad y = 50 - y. The drill/place origin is the saddle origin.
F.Cu is the TOP face, against the printed shelf: no part on it, only solder tails. Connectors and fuses hang below, on B.Cu.
Copper: +12 V on the top face, GND on the bottom face, so nothing at 12 V lies under the metal shields of the jacks.
"""
import json, math, os, re, shutil, pcbnew
from pcbnew import FromMM as mm, VECTOR2I

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = 'saddle12v'
LIBDIR = os.path.join(HERE, NAME + '.pretty')
KLIB = '/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints'
F, B = pcbnew.F_Cu, pcbnew.B_Cu
FULL, THERMAL = pcbnew.ZONE_CONNECTION_FULL, pcbnew.ZONE_CONNECTION_THERMAL
OX, OY = 100.0, 50.0
def P(x, y): return VECTOR2I(mm(OX + x), mm(OY - y))
def V(x, y): return VECTOR2I(mm(x), mm(y))

EDGE = 0.5      # copper to board edge
CLR12 = 0.5     # 12 V nets to anything else
CU = 0.070      # finished copper, mm (2 oz)
SCREWS = [(-4.0, -33.0), (10.0, -33.0)]

# ---------------------------------------------------------------- 3D model of the XT60PW-F
def write_xt60_step(path):
    """Simplified solid of the Amass XT60PW-F from drawing V1.2 (KiCad has no model of it).
    Origin on the '-' pin, y towards the mating face, z = height above the board face."""
    ent = []
    def e(s): ent.append(s); return '#%d' % len(ent)
    def pt(p): return e("CARTESIAN_POINT('',(%.5f,%.5f,%.5f))" % tuple(p))
    def dr(p):
        n = math.sqrt(sum(c*c for c in p)); return e("DIRECTION('',(%.7f,%.7f,%.7f))" % tuple(c/n for c in p))
    def plane(o, n, r): return e("PLANE('',%s)" % e("AXIS2_PLACEMENT_3D('',%s,%s,%s)" % (pt(o), dr(n), dr(r))))
    app = e("APPLICATION_CONTEXT('automotive design')")
    e("APPLICATION_PROTOCOL_DEFINITION('international standard','automotive_design',2000,%s)" % app)
    lu = e("(LENGTH_UNIT() NAMED_UNIT(*) SI_UNIT(.MILLI.,.METRE.))")
    au = e("(NAMED_UNIT(*) PLANE_ANGLE_UNIT() SI_UNIT($,.RADIAN.))")
    su = e("(NAMED_UNIT(*) SI_UNIT($,.STERADIAN.) SOLID_ANGLE_UNIT())")
    un = e("UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(1.E-05),%s,'distance_accuracy_value','')" % lu)
    ctx = e("(GEOMETRIC_REPRESENTATION_CONTEXT(3) GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT((%s)) "
            "GLOBAL_UNIT_ASSIGNED_CONTEXT((%s,%s,%s)) REPRESENTATION_CONTEXT('',''))" % (un, lu, au, su))
    solids, styles = [], []
    def prism(loops, O, U, W, h, rgb):
        """loops[0] outer CCW, others holes CW, in the (U, V = W x U) plane, extruded by h along W"""
        Vv = (W[1]*U[2]-W[2]*U[1], W[2]*U[0]-W[0]*U[2], W[0]*U[1]-W[1]*U[0])
        def q(p, t): return tuple(O[i] + p[0]*U[i] + p[1]*Vv[i] + t*W[i] for i in range(3))
        def edge(va, vb, a, b):
            d = tuple(b[i]-a[i] for i in range(3)); L = math.sqrt(sum(c*c for c in d))
            ln = e("LINE('',%s,%s)" % (pt(a), e("VECTOR('',%s,%.6f)" % (dr(d), L))))
            return e("EDGE_CURVE('',%s,%s,%s,.T.)" % (va, vb, ln))
        def oe(x, s): return e("ORIENTED_EDGE('',*,*,%s,%s)" % (x, '.T.' if s else '.F.'))
        def loop(es): return e("EDGE_LOOP('',(%s))" % ','.join(es))
        faces, bot, top = [], [], []
        for k, lp in enumerate(loops):
            n = len(lp); a = [q(p, 0) for p in lp]; b = [q(p, h) for p in lp]
            va = [e("VERTEX_POINT('',%s)" % pt(p)) for p in a]; vb = [e("VERTEX_POINT('',%s)" % pt(p)) for p in b]
            ea = [edge(va[i], va[(i+1) % n], a[i], a[(i+1) % n]) for i in range(n)]
            eb = [edge(vb[i], vb[(i+1) % n], b[i], b[(i+1) % n]) for i in range(n)]
            ev = [edge(va[i], vb[i], a[i], b[i]) for i in range(n)]
            for i in range(n):
                j = (i+1) % n; d = tuple(a[j][c]-a[i][c] for c in range(3))
                nn = (d[1]*W[2]-d[2]*W[1], d[2]*W[0]-d[0]*W[2], d[0]*W[1]-d[1]*W[0])
                lpn = loop([oe(ea[i], 1), oe(ev[j], 1), oe(eb[i], 0), oe(ev[i], 0)])
                faces.append(e("ADVANCED_FACE('',(%s),%s,.T.)" % (e("FACE_OUTER_BOUND('',%s,.T.)" % lpn), plane(a[i], nn, d))))
            kind = 'FACE_OUTER_BOUND' if k == 0 else 'FACE_BOUND'
            bot.append(e("%s('',%s,.T.)" % (kind, loop([oe(x, 0) for x in reversed(ea)]))))
            top.append(e("%s('',%s,.T.)" % (kind, loop([oe(x, 1) for x in eb]))))
        faces.append(e("ADVANCED_FACE('',(%s),%s,.T.)" % (','.join(bot), plane(q((0, 0), 0), tuple(-c for c in W), U))))
        faces.append(e("ADVANCED_FACE('',(%s),%s,.T.)" % (','.join(top), plane(q((0, 0), h), W, U))))
        s = e("MANIFOLD_SOLID_BREP('',%s)" % e("CLOSED_SHELL('',(%s))" % ','.join(faces)))
        col = e("FILL_AREA_STYLE_COLOUR('',%s)" % e("COLOUR_RGB('',%.3f,%.3f,%.3f)" % rgb))
        ss = e("SURFACE_STYLE_FILL_AREA(%s)" % e("FILL_AREA_STYLE('',(%s))" % col))
        st = e("PRESENTATION_STYLE_ASSIGNMENT((%s))" % e("SURFACE_STYLE_USAGE(.BOTH.,%s)" % e("SURFACE_SIDE_STYLE('',(%s))" % ss)))
        styles.append(e("STYLED_ITEM('',(%s),%s)" % (st, s))); solids.append(s)
    def circ(cx, cy, r, n=24, cw=False):
        c = [(cx+r*math.cos(2*math.pi*i/n), cy+r*math.sin(2*math.pi*i/n)) for i in range(n)]
        return c[::-1] if cw else c
    YEL, GOLD, GREY = (0.95, 0.65, 0.10), (0.85, 0.70, 0.30), (0.75, 0.75, 0.75)
    X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    arc = lambda cx, cy, r, a0, a1, n=6: [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)), cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
    # housing 15.5 x 9.5 x 8.4, rear corners rounded (drawing), pins 1.85 from the rear
    body = [(-11.35, 7.65), (-11.35, 2.15)] + arc(-7.35, 2.15, 4, 180, 270)[1:] + arc(0.15, 2.15, 4, 270, 360) + [(4.15, 7.65)]
    prism([body], (0, 0, 0), X, Z, 8.4, YEL)
    # nose 13.76 wide, 6.48 high, 7.7 long: SQUARE end on the + side, ROUND end on the - side, key slot facing the board
    # extruded towards the mating face (+y); in this frame u = -x, v = z
    zc, r = 4.34, 3.24
    W = Y; U = (-1, 0, 0)
    nose = [(10.48, zc-r), (10.48, zc+r)] + arc(0, zc, r, 90, 270, 12) + [(2.4, zc-r), (2.4, zc-r+1.4), (4.8, zc-r+1.4), (4.8, zc-r)]
    holes = [circ(0, zc, 1.75, cw=True), circ(7.2, zc, 1.75, cw=True)]
    prism([nose], (0, 7.65, 0), U, W, 0.7, YEL)
    prism([nose] + holes, (0, 8.35, 0), U, W, 7.0, YEL)
    for x in (0, -7.2): prism([circ(x, 0, 1.25)], (0, 0, -2.5), X, Z, 2.5, GOLD)
    for x in (3.15, -10.35):
        prism([[(x-.2, 5.35), (x+.2, 5.35), (x+.2, 6.65), (x-.2, 6.65)]], (0, 0, -2.5), X, Z, 2.5, GREY)
    org = e("AXIS2_PLACEMENT_3D('',%s,%s,%s)" % (pt((0, 0, 0)), dr(Z), dr(X)))
    rep = e("ADVANCED_BREP_SHAPE_REPRESENTATION('',(%s),%s)" % (','.join([org] + solids), ctx))
    pc = e("PRODUCT_CONTEXT('',%s,'mechanical')" % app)
    prod = e("PRODUCT('XT60PW-F_simplified','Amass XT60PW-F, simplified from drawing V1.2','',(%s))" % pc)
    e("PRODUCT_RELATED_PRODUCT_CATEGORY('part','',(%s))" % prod)
    pf = e("PRODUCT_DEFINITION_FORMATION('','',%s)" % prod)
    pd = e("PRODUCT_DEFINITION('design','',%s,%s)" % (pf, e("PRODUCT_DEFINITION_CONTEXT('part definition',%s,'design')" % app)))
    e("SHAPE_DEFINITION_REPRESENTATION(%s,%s)" % (e("PRODUCT_DEFINITION_SHAPE('','',%s)" % pd), rep))
    e("MECHANICAL_DESIGN_GEOMETRIC_PRESENTATION_REPRESENTATION('',(%s),%s)" % (','.join(styles), ctx))
    with open(path, 'w') as f:
        f.write("ISO-10303-21;\nHEADER;\nFILE_DESCRIPTION(('simplified model'),'2;1');\n"
                "FILE_NAME('XT60PW-F_simplified.step','2026-12-23T00:00:00',(''),(''),'','build.py','');\n"
                "FILE_SCHEMA(('AUTOMOTIVE_DESIGN { 1 0 10303 214 1 1 1 1 }'));\nENDSEC;\nDATA;\n")
        for i, s in enumerate(ent): f.write('#%d=%s;\n' % (i+1, s))
        f.write("ENDSEC;\nEND-ISO-10303-21;\n")

# ---------------------------------------------------------------- local footprint library
def save_fp(fp):
    io = pcbnew.PCB_IO_MGR.FindPlugin(pcbnew.PCB_IO_MGR.KICAD_SEXP); io.FootprintSave(LIBDIR, fp)

def drop_silk(fp, keep=lambda i: False):
    for it in list(fp.GraphicalItems()):
        if it.GetLayer() == pcbnew.F_SilkS and not keep(it): fp.Delete(it)

def fline(fp, layer, x1, y1, x2, y2, w=0.15):
    s = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_SEGMENT); s.SetLayer(layer); s.SetWidth(mm(w))
    s.SetStart(V(x1, y1)); s.SetEnd(V(x2, y2)); fp.Add(s)

def new_courtyard(fp, prims):
    """replace the library courtyard (0.5 mm margin) by the part outline + 0.1 mm: the M2 nuts sit close to the bodies"""
    for it in list(fp.GraphicalItems()):
        if it.GetLayer() == pcbnew.F_CrtYd: fp.Delete(it)
    for a in prims:
        if len(a) == 4: fline(fp, pcbnew.F_CrtYd, *a, w=0.05)
        else:
            s = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_ARC); s.SetLayer(pcbnew.F_CrtYd); s.SetWidth(mm(0.05))
            s.SetArcGeometry(V(a[0], a[1]), V(a[2], a[3]), V(a[4], a[5])); fp.Add(s)

def fcircle(fp, layer, x, y, r, w=0.12):
    s = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_CIRCLE); s.SetLayer(layer); s.SetWidth(mm(w))
    s.SetCenter(V(x, y)); s.SetEnd(V(x + r, y)); fp.Add(s)

def newfp(name, descr):
    fp = pcbnew.FOOTPRINT(None); fp.SetFPID(pcbnew.LIB_ID(NAME, name)); fp.SetLibDescription(descr); fp.SetReference('REF**'); fp.SetValue(name)
    return fp

def tht(fp, num, x, y, d, drill):
    p = pcbnew.PAD(fp); p.SetNumber(num); p.SetAttribute(pcbnew.PAD_ATTRIB_PTH); p.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
    p.SetSize(V(d, d)); p.SetDrillSize(V(drill, drill)); p.SetLayerSet(pcbnew.PAD.PTHMask()); p.SetPosition(V(x, y)); fp.Add(p); return p

def make_library():
    shutil.rmtree(LIBDIR, ignore_errors=True); os.makedirs(LIBDIR)
    os.makedirs(os.path.join(HERE, 'models'), exist_ok=True)
    write_xt60_step(os.path.join(HERE, 'models', 'XT60PW-F_simplified.step'))

    # XT60PW-F: KiCad holes kept (they match Amass drawing V1.2 and the EasyEDA/LCSC footprint).
    # Changed: pads renamed + and -, power pads 4.1 -> 3.7 (0.5 mm to the board edge),
    # retention pads 0.9 x 2.0 -> 1.2 x 2.3 (0.3 mm ring all round: 2 oz copper needs 0.254 mm at JLCPCB), silkscreen in front of the board removed.
    fp = pcbnew.FootprintLoad(KLIB + '/Connector_AMASS.pretty', 'AMASS_XT60PW-F_1x02_P7.20mm_Horizontal')
    drop_silk(fp); mp = 0
    for p in fp.Pads():
        if p.GetNumber() in ('1', '2'):
            plus = p.GetPosition().x < 0                       # x = -7.2: + ; x = 0: -
            p.SetNumber('+' if plus else '-'); p.SetSize(V(3.7, 3.7))
            p.SetShape(pcbnew.PAD_SHAPE_ROUNDRECT if plus else pcbnew.PAD_SHAPE_CIRCLE)      # square pad = + = square side of the nose
            if plus: p.SetRoundRectRadiusRatio(0.15)
        else:
            mp += 1; p.SetNumber('MP%d' % mp); p.SetSize(V(1.2, 2.3))
    k = 4.1/math.sqrt(2)
    new_courtyard(fp, [(-11.45, -2.15, -11.45, -7.75), (-11.45, -7.75, -10.6, -7.75), (-10.6, -7.75, -10.6, -15.45), (-10.6, -15.45, 3.4, -15.45), (3.4, -15.45, 3.4, -7.75),
                       (3.4, -7.75, 4.25, -7.75), (4.25, -7.75, 4.25, -2.15), (4.25, -2.15, 0.15+k, -2.15+k, 0.15, 1.95), (0.15, 1.95, -7.35, 1.95), (-7.35, 1.95, -7.35-k, -2.15+k, -11.45, -2.15)])
    m = fp.Models()[0]; m.m_Filename = '${KIPRJMOD}/models/XT60PW-F_simplified.step'
    fp.SetFPID(pcbnew.LIB_ID(NAME, 'XT60PW-F')); fp.SetValue('XT60PW-F')
    fp.SetLibDescription('Amass XT60PW-F, female, right angle. From KiCad AMASS_XT60PW-F_1x02_P7.20mm_Horizontal; holes per Amass drawing V1.2. + = square side of the nose')
    save_fp(fp)

    # PJ-063AH: KiCad holes kept (they match the Same Sky drawing of 09/12/2024). Tabs renamed MP1/MP2, front silkscreen cut at the board edge.
    fp = pcbnew.FootprintLoad(KLIB + '/Connector_BarrelJack.pretty', 'BarrelJack_CUI_PJ-063AH_Horizontal')
    drop_silk(fp)
    for s in (-1, 1):
        fline(fp, pcbnew.F_SilkS, 5.11*s, -1.11, 5.11*s, 4.95); fline(fp, pcbnew.F_SilkS, 5.11*s, -1.11, 2.4*s, -1.11)
    mp = 0
    for p in fp.Pads():
        if p.GetNumber() == 'MP': mp += 1; p.SetNumber('MP%d' % mp)
    new_courtyard(fp, [(-5.1, -1.1, 5.1, -1.1), (5.1, -1.1, 5.1, 12.1), (5.1, 12.1, -5.1, 12.1), (-5.1, 12.1, -5.1, -1.1)])
    fp.SetFPID(pcbnew.LIB_ID(NAME, 'PJ-063AH')); fp.SetValue('PJ-063AH')
    fp.SetLibDescription('Same Sky PJ-063AH 5.5 x 2.1 jack. From KiCad BarrelJack_CUI_PJ-063AH_Horizontal; pin 1 = centre pin, pin 2 = sleeve, MP = shield')
    save_fp(fp)

    # 1206 fuse, Yageo JB12S recommended land: 4.56 overall, 1.52 gap, 2.03 wide
    fp = newfp('Fuse_1206_JB12S', '1206 fuse, land pattern of the Yageo JB12S data sheet (4.56 / 1.52 / 2.03 mm)')
    fp.SetAttributes(pcbnew.FP_SMD)
    for n, s in (('1', -1), ('2', 1)):
        p = pcbnew.PAD(fp); p.SetNumber(n); p.SetAttribute(pcbnew.PAD_ATTRIB_SMD); p.SetShape(pcbnew.PAD_SHAPE_RECT)
        p.SetSize(V(1.52, 2.03)); p.SetLayerSet(pcbnew.PAD.SMDMask()); p.SetPosition(V(1.52*s, 0)); fp.Add(p)
    for s in (-1, 1): fline(fp, pcbnew.F_SilkS, -0.5, 0.95*s, 0.5, 0.95*s)
    for a in ((-1.6, -.8, 1.6, -.8), (1.6, -.8, 1.6, .8), (1.6, .8, -1.6, .8), (-1.6, .8, -1.6, -.8)): fline(fp, pcbnew.F_Fab, *a, w=0.1)
    for a in ((-2.38, -1.1, 2.38, -1.1), (2.38, -1.1, 2.38, 1.1), (2.38, 1.1, -2.38, 1.1), (-2.38, 1.1, -2.38, -1.1)): fline(fp, pcbnew.F_CrtYd, *a, w=0.05)
    mdl = pcbnew.FP_3DMODEL(); mdl.m_Filename = '${KICAD10_3DMODEL_DIR}/Fuse.3dshapes/Fuse_1206_3216Metric.step'; fp.Models().append(mdl)
    save_fp(fp)

    fp = newfp('WirePad_16AWG', 'Solder hole for 16 AWG wire, drill 2.0 mm, pad 3.0 mm')
    fp.SetAttributes(pcbnew.FP_THROUGH_HOLE | pcbnew.FP_EXCLUDE_FROM_POS_FILES)
    tht(fp, '1', 0, 0, 3.0, 2.0)
    for L in (pcbnew.F_CrtYd, pcbnew.B_CrtYd): fcircle(fp, L, 0, 0, 1.5, 0.05)
    save_fp(fp)

    fp = newfp('ScrewHole_M2_2.3', 'M2 screw hole, 2.3 mm, not plated')
    fp.SetAttributes(pcbnew.FP_EXCLUDE_FROM_POS_FILES | pcbnew.FP_EXCLUDE_FROM_BOM)
    p = pcbnew.PAD(fp); p.SetNumber(''); p.SetAttribute(pcbnew.PAD_ATTRIB_NPTH); p.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
    p.SetSize(V(2.3, 2.3)); p.SetDrillSize(V(2.3, 2.3)); p.SetLayerSet(pcbnew.PAD.UnplatedHoleMask()); fp.Add(p)
    fcircle(fp, pcbnew.B_CrtYd, 0, 0, 2.35, 0.05); fcircle(fp, pcbnew.F_CrtYd, 0, 0, 1.4, 0.05)
    save_fp(fp)

    with open(os.path.join(HERE, 'fp-lib-table'), 'w') as f:
        f.write('(fp_lib_table\n  (version 7)\n  (lib (name "%s")(type "KiCad")(uri "${KIPRJMOD}/%s.pretty")(options "")(descr "Footprints of this board"))\n)\n' % (NAME, NAME))

# ---------------------------------------------------------------- project and rules
def write_project():
    pro = {
      "board": {"design_settings": {"defaults": {}, "rules": {
          "min_clearance": 0.2, "min_track_width": 0.2, "min_copper_edge_clearance": EDGE, "min_hole_clearance": 0.25,
          "min_hole_to_hole": 0.5, "min_through_hole_diameter": 0.3, "min_via_annular_width": 0.254, "min_via_diameter": 1.0,
          "min_text_height": 0.8, "min_text_thickness": 0.15, "min_silk_clearance": 0.1, "min_resolved_spokes": 2,
          "solder_mask_to_copper_clearance": 0.0}}},
      "meta": {"filename": NAME + ".kicad_pro", "version": 3},
      "net_settings": {"classes": [
          {"name": "Default", "clearance": 0.25, "track_width": 0.5, "via_diameter": 1.1, "via_drill": 0.5, "priority": 2147483647},
          {"name": "P12V", "clearance": CLR12, "track_width": 3.0, "via_diameter": 1.1, "via_drill": 0.5, "priority": 0}],
        "meta": {"version": 4},
        "netclass_patterns": [{"netclass": "P12V", "pattern": n} for n in ("+12V", "J3P", "J4P")]},
      "libraries": {"pinned_footprint_libs": [], "pinned_symbol_libs": []}, "sheets": [], "text_variables": {}}
    with open(os.path.join(HERE, NAME + '.kicad_pro'), 'w') as f: json.dump(pro, f, indent=2)
    with open(os.path.join(HERE, NAME + '.kicad_dru'), 'w') as f:
        f.write('''(version 1)
(rule "12 V nets to any other net: 0.5 mm"
  (constraint clearance (min 0.5mm))
  (condition "A.NetClass == 'P12V' && A.Net != B.Net"))
(rule "12 V copper to board edge: 0.5 mm"
  (constraint edge_clearance (min 0.5mm))
  (condition "A.NetClass == 'P12V'"))
(rule "12 V copper to unplated holes: 0.5 mm"
  (constraint hole_clearance (min 0.5mm))
  (condition "A.NetClass == 'P12V' && B.Type == 'Pad' && B.Pad_Type == 'NPTH, mechanical'"))
(rule "plated rings with 2 oz copper: at least 0.254 mm"
  (constraint annular_width (min 0.254mm)))
''')

# ---------------------------------------------------------------- board
def build():
    make_library(); write_project()
    path = os.path.join(HERE, NAME + '.kicad_pcb')
    if os.path.exists(path): os.remove(path)
    bd = pcbnew.NewBoard(path)
    bd.SetCopperLayerCount(2); ds = bd.GetDesignSettings(); ds.SetBoardThickness(mm(1.6)); ds.m_CopperEdgeClearance = mm(EDGE); ds.SetAuxOrigin(P(0, 0)); ds.SetGridOrigin(P(0, 0))
    tb = bd.GetTitleBlock(); tb.SetTitle('Saddle 12 V outlet board, kit v2.2'); tb.SetRevision('P1'); tb.SetDate('2026-12-23'); tb.SetComment(0, 'PROTOTYPE - never made or tested'); bd.SetTitleBlock(tb)
    nets = {}
    def net(n):
        if n not in nets: nets[n] = pcbnew.NETINFO_ITEM(bd, n); bd.Add(nets[n])
        return nets[n]
    for n in ('+12V', 'GND', 'J3P', 'J4P'): net(n)

    # outline: polygon with rounded corners (outer r 0.8, inner r 1.0 = milling cutter)
    pts = [(-23.7, -42.0), (-5.5, -42.0), (-5.5, -46.6), (23.7, -46.6), (23.7, -32.0), (11.8, -32.0), (11.8, -29.0), (-6.2, -29.0), (-6.2, -32.0), (-23.7, -32.0)]
    n = len(pts); segs = []
    for i in range(n):
        a, b, c = pts[i-1], pts[i], pts[(i+1) % n]
        u = ((a[0]-b[0]), (a[1]-b[1])); v = ((c[0]-b[0]), (c[1]-b[1])); lu = math.hypot(*u); lv = math.hypot(*v)
        u = (u[0]/lu, u[1]/lu); v = (v[0]/lv, v[1]/lv)
        inner = (-u[0]*v[1] + u[1]*v[0]) < 0; r = 1.0 if inner else 0.8
        t1 = (b[0]+u[0]*r, b[1]+u[1]*r); t2 = (b[0]+v[0]*r, b[1]+v[1]*r); ctr = (b[0]+(u[0]+v[0])*r, b[1]+(u[1]+v[1])*r)
        k = r/math.sqrt(2); mid = (ctr[0]-(u[0]+v[0])*k, ctr[1]-(u[1]+v[1])*k); segs.append((t1, mid, t2))
    for i in range(n):
        t1, mid, t2 = segs[i]; nx = segs[(i+1) % n][0]
        s = pcbnew.PCB_SHAPE(bd, pcbnew.SHAPE_T_ARC); s.SetArcGeometry(P(*t1), P(*mid), P(*t2)); s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(mm(0.1)); bd.Add(s)
        s = pcbnew.PCB_SHAPE(bd, pcbnew.SHAPE_T_SEGMENT); s.SetStart(P(*t2)); s.SetEnd(P(*nx)); s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(mm(0.1)); bd.Add(s)

    def place(fpname, ref, val, x, y, bottom=False, rot=0, padnets=None, fields=None):
        fp = pcbnew.FootprintLoad(LIBDIR, fpname); fp.SetFPID(pcbnew.LIB_ID(NAME, fpname))
        fp.SetReference(ref); fp.SetValue(val); fp.SetPosition(P(x, y)); bd.Add(fp)
        if rot: fp.SetOrientationDegrees(rot)
        if bottom: fp.Flip(fp.GetPosition(), pcbnew.FLIP_DIRECTION_TOP_BOTTOM)   # physical half-turn about the x axis
        fp.Reference().SetVisible(False); fp.Value().SetVisible(False)
        for p in fp.Pads():
            if p.GetNumber(): p.SetNet(net(padnets[p.GetNumber()]))
        for k, v in (fields or {}).items(): fp.SetField(k, v); fp.GetField(k).SetVisible(False)
        return fp

    # J2: the '-' pin is the footprint origin. After the half-turn the nose points to the front (y = -50) and + is at x = -17.6.
    j2 = place('XT60PW-F', 'J2', 'XT60PW-F', -10.4, -34.35, bottom=True,
               padnets={'+': '+12V', '-': 'GND', 'MP1': 'unconnected-(J2-MP1)', 'MP2': 'unconnected-(J2-MP2)'},
               fields={'Manufacturer': 'Amass', 'MPN': 'XT60PW-F', 'LCSC': 'C428722'})
    for ref, x, nt in (('J3', 3.0, 'J3P'), ('J4', 16.0, 'J4P')):
        place('PJ-063AH', ref, 'PJ-063AH', x, -36.3, bottom=True, rot=180, padnets={'1': nt, '2': 'GND', 'MP1': 'GND', 'MP2': 'GND'},
              fields={'Manufacturer': 'Same Sky', 'MPN': 'PJ-063AH', 'LCSC': 'C22434582'})
    # fuses below the board, behind the jacks: pad 1 (+12 V) on the left, pad 2 next to the centre pin of the jack
    for ref, x, y, nt in (('F4', 1.5, -33.75, 'J3P'), ('F5', 17.5, -33.7, 'J4P')):
        place('Fuse_1206_JB12S', ref, '5A slow 63V', x, y, bottom=True, padnets={'1': '+12V', '2': nt}, fields={'Manufacturer': 'Yageo', 'MPN': 'JB12S5001R', 'LCSC': ''})
    place('WirePad_16AWG', 'W1', '+12V 16AWG red', 0.4, -31.0, padnets={'1': '+12V'})
    place('WirePad_16AWG', 'W2', 'GND 16AWG black', 5.0, -31.0, padnets={'1': 'GND'})
    for i, (x, y) in enumerate(SCREWS): place('ScrewHole_M2_2.3', 'H%d' % (i+1), 'M2', x, y)

    # how each pad joins the planes: 8-10 A pads and fuses solid; jack sleeve and shield tabs on wide spokes
    for fp in bd.GetFootprints():
        for p in fp.Pads():
            r, nmb = fp.GetReference(), p.GetNumber()
            p.SetLocalZoneConnection(FULL)
            if r in ('J3', 'J4') and nmb in ('2', 'MP1', 'MP2'):
                p.SetLocalZoneConnection(THERMAL)      # spokes 1.4 mm, gap 0.4 mm (zone values)

    def zone(nt, layer, poly, prio, name, clr):
        z = pcbnew.ZONE(bd); z.SetLayer(layer); z.SetNet(net(nt)); z.SetAssignedPriority(prio); z.SetZoneName(name)
        ch = pcbnew.VECTOR_VECTOR2I([P(*q) for q in poly]); z.AddPolygon(ch)
        z.SetLocalClearance(mm(clr)); z.SetMinThickness(mm(0.5)); z.SetPadConnection(FULL); z.SetThermalReliefGap(mm(0.4)); z.SetThermalReliefSpokeWidth(mm(1.4))
        z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS); z.SetHatchStyle(pcbnew.ZONE_BORDER_DISPLAY_STYLE_DIAGONAL_EDGE); bd.Add(z); return z
    box = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    zone('+12V', F, box(-24, -47, 24, -28.5), 0, '+12V top', CLR12)
    zone('GND', B, box(-24, -47, 24, -28.5), 0, 'GND bottom', CLR12)
    # top face, ground around the jack tabs and at the right end: +12 V stays away from the hand-soldered tabs and from that edge
    zone('GND', F, [(-5.4, -47), (24, -47), (24, -28.5), (15.4, -28.5), (15.4, -36.3), (13.9, -36.3), (13.9, -41.3), (-5.4, -41.3)], 1, 'GND top front', CLR12)
    # top face, second way out of W2 for the ground current, joined to the bottom plane by six vias
    zone('GND', F, [(3.0, -28.5), (12.0, -28.5), (12.0, -31.2), (10.0, -33.0), (9.4, -34.5), (9.4, -37.4), (5.2, -37.4), (5.2, -35.0), (3.0, -35.0)], 2, 'GND top W2', CLR12)
    # bottom face: +12 V only behind the jacks, from W1 to F4 and from four vias to F5
    zone('+12V', B, [(-1.1, -28.5), (1.9, -28.5), (1.9, -32.0), (0.74, -32.7), (0.74, -34.765), (-1.1, -34.765)], 3, '+12V W1-F4', CLR12)
    zone('+12V', B, box(12.0, -34.715, 16.74, -32.3), 3, '+12V F5', CLR12)
    # bottom face: fuse to centre pin, one island per jack (it stays under the plastic rear part of the jack)
    zone('J3P', B, box(1.24, -37.3, 5.0, -32.735), 4, 'J3P', CLR12)
    zone('J4P', B, box(17.24, -37.3, 19.78, -32.685), 4, 'J4P', CLR12)

    # copper-free ring under the M2 nut / washer on the bottom face (5 mm washer), 0.5 mm around the hole on the top face
    def keep(x, y, r, layer, name):
        z = pcbnew.ZONE(bd); z.SetIsRuleArea(True); z.SetLayer(layer); z.SetZoneName(name)
        z.SetDoNotAllowZoneFills(True); z.SetDoNotAllowTracks(True); z.SetDoNotAllowVias(True); z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False)
        k = 48; R = r/math.cos(math.pi/k)
        z.AddPolygon(pcbnew.VECTOR_VECTOR2I([P(x+R*math.cos(2*math.pi*i/k), y+R*math.sin(2*math.pi*i/k)) for i in range(k)])); bd.Add(z)
    for i, (x, y) in enumerate(SCREWS):
        keep(x, y, 2.6, B, 'M2 nut H%d' % (i+1)); keep(x, y, 1.65, F, 'M2 hole H%d' % (i+1))

    def via(nt, x, y):
        v = pcbnew.PCB_VIA(bd); v.SetPosition(P(x, y)); v.SetDrill(mm(0.5)); v.SetWidth(mm(1.1)); v.SetNet(net(nt)); bd.Add(v)
    for x in (6.2, 7.35, 8.5):
        for y in (-35.85, -36.88): via('GND', x, y)                         # ground, W2 patch to the bottom plane
    for x, y in ((14.65, -33.05), (14.65, -34.2), (13.5, -33.05), (13.5, -34.2)): via('+12V', x, y)      # to F5, 5 A
    for x, y in ((-4.35, -45.45), (0.6, -45.55), (5.4, -45.55), (13.6, -45.55), (18.4, -45.55), (21.8, -45.55), (21.8, -38.4), (21.8, -36.2)): via('GND', x, y)

    # ------------------------------------------------ silkscreen
    def text(s, x, y, h=0.9, layer=pcbnew.F_SilkS, rot=0, w=None):
        t = pcbnew.PCB_TEXT(bd); t.SetText(s); t.SetPosition(P(x, y)); t.SetLayer(layer); t.SetTextSize(V(h, h)); t.SetTextThickness(mm(w or max(0.15, h*0.16)))
        t.SetTextAngleDegrees(rot); t.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_CENTER); t.SetVertJustify(pcbnew.GR_TEXT_V_ALIGN_CENTER)
        if layer == pcbnew.B_SilkS: t.SetMirrored(True)
        bd.Add(t); return t
    BS = pcbnew.B_SilkS
    text('HEMY v2.x - prototype', -14.0, -37.4, 1.0)
    text('SADDLE 12V P1', -14.0, -39.15, 1.0)
    text('NOT TESTED', -14.0, -40.7, 1.0)
    text('J2', -14.0, -33.4, 1.0)
    text('+', -20.9, -34.35, 2.2, w=0.35); text('-', -7.3, -34.35, 2.0, w=0.35)
    text('+12V', -3.6, -30.1, 1.0); text('W1', -1.98, -31.45, 0.8)
    text('GND', 8.6, -30.1, 1.0); text('W2', 7.75, -31.45, 0.8)
    text('J3 4A MAX', 3.0, -39.4, 1.0); text('J4 4A MAX', 16.0, -39.4, 1.0)
    text('+', 0.0, -36.3, 1.2, w=0.2); text('+', 19.1, -36.3, 1.2, w=0.2)
    text('FRONT', 9.5, -45.75, 1.0)
    text('TOP: SHELF SIDE', 22.8, -39.3, 1.0, rot=90)
    # bottom face
    text('+', -22.6, -35.4, 1.4, BS, w=0.28); text('-', -4.4, -36.9, 1.8, BS, w=0.3)
    text('+', -15.0, -34.6, 1.2, BS, w=0.22); text('-', -13.2, -34.6, 1.2, BS, w=0.22); text('J2', -14.0, -33.1, 0.9, BS)
    text('SQUARE SIDE = +', -14.0, -36.9, 1.0, BS); text('HEMY v2.x - prototype', -14.0, -38.3, 0.85, BS); text('NOT TESTED', -14.0, -40.4, 1.0, BS)
    text('+12V', -3.6, -30.1, 1.0, BS); text('W1', -1.98, -31.45, 0.8, BS)
    text('GND', 8.6, -30.1, 1.0, BS); text('W2', 7.75, -31.45, 0.8, BS)
    text('F4 5A', 6.05, -34.3, 0.9, BS); text('F5', 21.7, -32.95, 1.0, BS); text('5A', 21.7, -34.35, 1.0, BS)
    text('J3', 3.0, -38.6, 1.0, BS); text('J4', 16.0, -38.6, 1.0, BS)
    text('CENTRE +', 3.0, -40.1, 1.0, BS); text('CENTRE +', 16.0, -40.1, 1.0, BS)
    text('5.5x2.1 4A MAX', 9.5, -40.8, 0.9, BS, rot=90)

    c = pcbnew.PCB_TEXT(bd); c.SetLayer(pcbnew.Cmts_User); c.SetTextSize(V(1.2, 1.2)); c.SetTextThickness(mm(0.15)); c.SetPosition(P(0, -52))
    c.SetText('PROTOTYPE, NOT TESTED. FR4 1.6 mm, 2 layers, 70 um (2 oz) finished copper on both faces, plated slots.'); bd.Add(c)

    bd.BuildConnectivity(); pcbnew.ZONE_FILLER(bd).Fill(bd.Zones()); bd.BuildConnectivity()
    pcbnew.SaveBoard(path, bd)

    # stackup (70 um copper) written into the file, then the file is read back and saved by KiCad
    txt = open(path).read()
    stack = '''(stackup
			(layer "F.SilkS" (type "Top Silk Screen"))
			(layer "F.Paste" (type "Top Solder Paste"))
			(layer "F.Mask" (type "Top Solder Mask") (thickness 0.01))
			(layer "F.Cu" (type "copper") (thickness %.3f))
			(layer "dielectric 1" (type "core") (thickness %.3f) (material "FR4") (epsilon_r 4.5) (loss_tangent 0.02))
			(layer "B.Cu" (type "copper") (thickness %.3f))
			(layer "B.Mask" (type "Bottom Solder Mask") (thickness 0.01))
			(layer "B.Paste" (type "Bottom Solder Paste"))
			(layer "B.SilkS" (type "Bottom Silk Screen"))
			(copper_finish "HAL lead-free")
			(dielectric_constraints no)
		)''' % (CU, 1.6 - 2*CU - 0.02, CU)
    i = txt.index('(setup'); assert '(stackup' not in txt[i:i+4000]
    txt = txt[:i+6] + '\n\t\t' + stack + txt[i+6:]
    open(path, 'w').write(txt)
    bd = pcbnew.LoadBoard(path); pcbnew.ZONE_FILLER(bd).Fill(bd.Zones()); pcbnew.SaveBoard(path, bd)
    write_project()     # SaveBoard may rewrite the project file: put our rules back
    prl = os.path.join(HERE, NAME + '.kicad_prl')
    if os.path.exists(prl): os.remove(prl)
    print('saved', path)

if __name__ == '__main__': build()
