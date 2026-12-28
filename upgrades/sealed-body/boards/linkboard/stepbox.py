# The same file is in upgrades/power/boards/fuse, in1-plug, inlet-fuse and upgrades/sealed-body/boards/linkboard: change all of them.
"""Tiny STEP (AP214) writer: solids made of flat prisms, one colour each. No CAD library needed."""
import math

def ngon(cx, cy, d, n=20):
    return [(cx + d/2*math.cos(2*math.pi*i/n), cy + d/2*math.sin(2*math.pi*i/n)) for i in range(n)]

def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

def write(path, name, solids):
    """solids: list of (polygon counter-clockwise, z0, z1, (r,g,b))"""
    L = []
    def e(s):
        L.append(s); return len(L)
    f = lambda v: ('%.6f' % v)
    pt = lambda p: e("CARTESIAN_POINT('',(%s,%s,%s))" % tuple(map(f, p)))
    dr = lambda p: e("DIRECTION('',(%s,%s,%s))" % tuple(map(f, p)))
    ax = lambda o, z, x: e("AXIS2_PLACEMENT_3D('',#%d,#%d,#%d)" % (pt(o), dr(z), dr(x)))
    app = e("APPLICATION_CONTEXT('automotive design')")
    e("APPLICATION_PROTOCOL_DEFINITION('international standard','automotive_design',2000,#%d)" % app)
    pc = e("PRODUCT_CONTEXT('',#%d,'mechanical')" % app)
    pr = e("PRODUCT('%s','%s','simplified model, nominal sizes',(#%d))" % (name, name, pc))
    e("PRODUCT_RELATED_PRODUCT_CATEGORY('part',$,(#%d))" % pr)
    pf = e("PRODUCT_DEFINITION_FORMATION('','',#%d)" % pr)
    dc = e("PRODUCT_DEFINITION_CONTEXT('part definition',#%d,'design')" % app)
    pd = e("PRODUCT_DEFINITION('design','',#%d,#%d)" % (pf, dc))
    ps = e("PRODUCT_DEFINITION_SHAPE('','',#%d)" % pd)
    u1 = e("(LENGTH_UNIT() NAMED_UNIT(*) SI_UNIT(.MILLI.,.METRE.))")
    u2 = e("(NAMED_UNIT(*) PLANE_ANGLE_UNIT() SI_UNIT($,.RADIAN.))")
    u3 = e("(NAMED_UNIT(*) SI_UNIT($,.STERADIAN.) SOLID_ANGLE_UNIT())")
    un = e("UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(1.E-04),#%d,'distance_accuracy_value','')" % u1)
    ctx = e("(GEOMETRIC_REPRESENTATION_CONTEXT(3) GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT((#%d)) "
            "GLOBAL_UNIT_ASSIGNED_CONTEXT((#%d,#%d,#%d)) REPRESENTATION_CONTEXT('',''))" % (un, u1, u2, u3))
    items = [ax((0, 0, 0), (0, 0, 1), (1, 0, 0))]
    styles = []
    for poly, z0, z1, rgb in solids:
        n = len(poly)
        P = [[(x, y, z) for x, y in poly] for z in (z0, z1)]
        V = [[e("VERTEX_POINT('',#%d)" % pt(p)) for p in ring] for ring in P]
        def edge(a, b, va, vb):
            d = [b[i]-a[i] for i in range(3)]; l = math.sqrt(sum(c*c for c in d))
            vec = e("VECTOR('',#%d,1.)" % dr([c/l for c in d]))
            ln = e("LINE('',#%d,#%d)" % (pt(a), vec))
            return e("EDGE_CURVE('',#%d,#%d,#%d,.T.)" % (va, vb, ln))
        H = [[edge(P[k][i], P[k][(i+1) % n], V[k][i], V[k][(i+1) % n]) for i in range(n)] for k in (0, 1)]
        U = [edge(P[0][i], P[1][i], V[0][i], V[1][i]) for i in range(n)]
        def face(loop, o, nz, x):
            oe = [e("ORIENTED_EDGE('',*,*,#%d,%s)" % (c, '.T.' if s else '.F.')) for c, s in loop]
            lp = e("EDGE_LOOP('',(%s))" % ','.join('#%d' % c for c in oe))
            b = e("FACE_OUTER_BOUND('',#%d,.T.)" % lp)
            pl = e("PLANE('',#%d)" % ax(o, nz, x))
            return e("ADVANCED_FACE('',(#%d),#%d,.T.)" % (b, pl))
        F = [face([(H[0][i], False) for i in reversed(range(n))], P[0][0], (0, 0, -1), (1, 0, 0)),
             face([(H[1][i], True) for i in range(n)], P[1][0], (0, 0, 1), (1, 0, 0))]
        for i in range(n):
            j = (i+1) % n
            dx, dy = P[0][j][0]-P[0][i][0], P[0][j][1]-P[0][i][1]; l = math.hypot(dx, dy)
            F.append(face([(H[0][i], True), (U[j], True), (H[1][i], False), (U[i], False)],
                          P[0][i], (dy/l, -dx/l, 0), (dx/l, dy/l, 0)))
        sh = e("CLOSED_SHELL('',(%s))" % ','.join('#%d' % c for c in F))
        so = e("MANIFOLD_SOLID_BREP('',#%d)" % sh); items.append(so)
        c = e("COLOUR_RGB('',%.4f,%.4f,%.4f)" % rgb)
        s = e("FILL_AREA_STYLE_COLOUR('',#%d)" % c); s = e("FILL_AREA_STYLE('',(#%d))" % s)
        s = e("SURFACE_STYLE_FILL_AREA(#%d)" % s); s = e("SURFACE_SIDE_STYLE('',(#%d))" % s)
        s = e("SURFACE_STYLE_USAGE(.BOTH.,#%d)" % s); s = e("PRESENTATION_STYLE_ASSIGNMENT((#%d))" % s)
        styles.append(e("STYLED_ITEM('',(#%d),#%d)" % (s, so)))
    rep = e("ADVANCED_BREP_SHAPE_REPRESENTATION('',(%s),#%d)" % (','.join('#%d' % i for i in items), ctx))
    e("SHAPE_DEFINITION_REPRESENTATION(#%d,#%d)" % (ps, rep))
    e("MECHANICAL_DESIGN_GEOMETRIC_PRESENTATION_REPRESENTATION('',(%s),#%d)" % (','.join('#%d' % i for i in styles), ctx))
    with open(path, 'w') as fh:
        fh.write("ISO-10303-21;\nHEADER;\nFILE_DESCRIPTION(('simplified model'),'2;1');\n"
                 "FILE_NAME('%s','2026-01-01T00:00:00',(''),(''),'','','');\n"
                 "FILE_SCHEMA(('AUTOMOTIVE_DESIGN { 1 0 10303 214 1 1 1 1 }'));\nENDSEC;\nDATA;\n" % name)
        for i, s in enumerate(L, 1): fh.write("#%d=%s;\n" % (i, s))
        fh.write("ENDSEC;\nEND-ISO-10303-21;\n")
