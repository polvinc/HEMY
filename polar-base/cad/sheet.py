"""Drawing engine of the workshop drawings: sheets, views with hidden lines, dimensions, tables, PDF. Copied from the drawings of the
Polar Base (the large one, kept in the branch polar-base), without its sheets. A dimension must be level with a line or a centre of the
projected part, else the run says so; each sheet is checked for text on lines and outside the frame.
Projection: first angle (ISO 5456-2). Threads: ISO 6410. Lines: ISO 128. Dimensions: ISO 129."""
import math, os, re, sys, zlib
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..")]
import build123d as bd
from OCP.BRepAdaptor import BRepAdaptor_Curve, BRepAdaptor_Surface
from OCP.BRepLib import BRepLib
from OCP.GCPnts import GCPnts_TangentialDeflection
from OCP.gp import gp_Ax2, gp_Dir, gp_Pnt
from OCP.HLRAlgo import HLRAlgo_Projector
from OCP.HLRBRep import HLRBRep_Algo, HLRBRep_HLRToShape
from OCP.TopAbs import TopAbs_ShapeEnum
from OCP.TopExp import TopExp_Explorer
from build123d.topology import downcast
import model as M, params as p

FOURTH, FIFTH = ("2026-12-26", "Polar Base, fourth issue"), ("2026-12-29", "Polar Base, fifth issue")
SIXTH = ("2027-01-01", "Polar Base, sixth issue")
ISSUE = {"B01": SIXTH, "B02": SIXTH, "B03": SIXTH, "B04": SIXTH, "B05": SIXTH, "B06": FIFTH, "B07": SIXTH}             # raise the issue of a sheet when it changes. The others: fourth
PREFIX = "HEMY-PL-"               # start of the drawing numbers; freecad/tools/kit_drawings.py uses its own
THICK, THIN, HEAVY = .5, .18, .7  # line widths, mm
SIZES = {"A3": (420.0, 297.0), "A2": (594.0, 420.0)}
rad = math.radians


def g(v, n=2):
    """a number without useless zeros"""
    s = f"{v:.{n}f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def unit(a):
    n = math.hypot(*a)
    return tuple(x/n for x in a)


# ================================================================= text: Helvetica, widths in 1/1000 of the font size
_W = [278, 278, 355, 556, 556, 889, 667, 191, 333, 333, 389, 584, 278, 333, 278, 278] + [556]*10 + [
    278, 278, 584, 584, 584, 556, 1015, 667, 667, 722, 722, 667, 611, 778, 722, 278, 500, 667, 556, 833, 722, 778, 667,
    778, 722, 667, 611, 722, 667, 944, 667, 667, 611, 278, 278, 278, 469, 556, 333, 556, 556, 500, 556, 556, 278, 556,
    556, 222, 222, 500, 222, 833, 556, 556, 556, 556, 333, 500, 278, 556, 500, 722, 500, 500, 500, 334, 260, 334, 584]
_X = {"Ø": 778, "±": 584, "°": 400, "×": 584, "–": 556, "·": 278, "é": 556, "²": 333}
CAP = .718  # height of a capital letter / font size


def plain_width(s, h, bold=False):
    return sum(_W[ord(c)-32] if 32 <= ord(c) < 127 else _X[c] for c in s)*h/CAP/1000*(1.02 if bold else 1)


# {upper|lower} deviations, [[symbol|value|datum]] tolerance frame, [[=B]] datum letter, <Ra 1.6> roughness
TOKEN = re.compile(r"(\{[^{}|]*\|[^{}|]*\}|\[\[[^\]]*\]\]|<Ra [\d.]+>)")


def pieces(s, h):
    """[(kind, content, width)]"""
    out = []
    for q in TOKEN.split(s):
        if not q:
            continue
        if q[0] == "{":
            a, b = q[1:-1].split("|")
            out.append(("dev", (a, b), max(plain_width(a, h*.68), plain_width(b, h*.68))+.6))
        elif q[:2] == "[[":
            c = q[2:-2].split("|")
            w = [2*h if c[0][0] != "=" else plain_width(c[0][1:], h)+1.1*h]+[plain_width(v, h)+1.1*h for v in c[1:]]
            out.append(("frame", (c, w), sum(w)))
        elif q[:3] == "<Ra":
            out.append(("rough", q[1:-1], 2.0*h+plain_width(q[1:-1], h*.85)))
        else:
            out.append(("text", q, plain_width(q, h)))
    return out


def width(s, h):
    return sum(w for *_, w in pieces(s, h))


class Sheet:
    """one drawing sheet. Paper coordinates in mm from the bottom left corner"""
    def __init__(s, key, name, material, size="A2", scale="1:1", finish="AS MACHINED, NO COATING", sheet="1 / 1",
        notes=()):
        s.key, s.name, s.material, s.size, s.scale, s.finish, s.sheet = key, name, material, size, scale, finish, sheet
        s.W, s.H = SIZES[size]
        s.ops, s.texts, s.segs, s.tags, s.problems, s.areas = [], [], [], [], [], []
        s.notes = list(notes)
        s.frame()

    # ---- primitives
    def pen(s, w, dash=None):
        s.ops.append(f"{w:.3f} w {dash or '[] 0'} d")

    def poly(s, pts, w=THIN, dash=None, close=False, fill=False, solid=True):
        """solid: a line that no text may touch"""
        s.pen(w, dash)
        q = " ".join(f"{x:.3f} {y:.3f} {'l' if i else 'm'}" for i, (x, y) in enumerate(pts))
        s.ops.append(q+(" h f" if fill else " h S" if close else " S"))
        if solid:
            s.segs += list(zip(pts, pts[1:]+(pts[:1] if close else [])))[:None if close else len(pts)-1]

    def line(s, a, b, w=THIN, dash=None, solid=True):
        s.poly([a, b], w, dash, solid=solid)

    def circle(s, c, r, w=THIN, a0=0, a1=360, dash=None):
        s.poly([(c[0]+r*math.cos(rad(a)), c[1]+r*math.sin(rad(a))) for a in [a0+(a1-a0)*k/72 for k in range(73)]], w,
            dash)

    def arrow(s, tip, d, l=3.0, b=.5):
        """arrow head, pointing along d"""
        x, y = tip
        dx, dy = d
        s.poly([(x, y), (x-l*dx-b*dy, y-l*dy+b*dx), (x-l*dx+b*dy, y-l*dy-b*dx)], THIN, fill=True)

    def raw(s, x, y, t, h, bold=False, rot=0):
        t = t.encode("cp1252").replace(b"\\", b"\\\\").replace(b"(", b"\\(").replace(b")", b"\\)").decode("latin-1")
        c, n = (0, 1) if rot else (1, 0)
        s.ops.append(("[] 0 d %.3f w 2 Tr " % (h*.055) if bold
            else "0 Tr ")+f"BT /F {h/CAP:.3f} Tf {c} {n} {-n} {c} {x:.3f} {y:.3f} Tm ({t}) Tj ET")

    def text(s, x, y, t, h=3.0, align="l", rot=0, bold=False, check=True):
        """(x, y) = middle of the height, at the left / centre / right. rot = 90: read from the right"""
        ps = pieces(t, h) if not bold else [("text", t, plain_width(t, h, True))]
        w = sum(q for *_, q in ps)
        o = {"l": 0, "c": -w/2, "r": -w}[align]
        at = (lambda u, v: (x-v, y+u)) if rot else (lambda u, v: (x+u, y+v))
        u = o
        hh = h/2
        seg = len(s.segs)
        for kind, c, q in ps:
            if kind == "text":
                s.raw(*at(u, -h/2), c, h, bold, rot)
            elif kind == "dev":
                s.raw(*at(u+.4, .12*h), c[0], h*.68, rot=rot)
                s.raw(*at(u+.4, -.82*h), c[1], h*.68, rot=rot)
                hh = max(hh, .85*h)
            elif kind == "rough":
                s.poly([at(u+.15*h, .1*h), at(u+.55*h, -.6*h), at(u+1.35*h, .85*h),
                    at(u+2.0*h+plain_width(c, h*.85)-.2, .85*h)], .25)
                s.line(at(u+.15*h, .1*h), at(u+.95*h, .1*h), .25)
                s.raw(*at(u+1.55*h, -.28*h), c, h*.85, rot=rot)
                hh = max(hh, .95*h)
            else:
                (sym, *val), ws = c
                e = h
                k = u
                hh = max(hh, e)
                for i, cw in enumerate(ws):
                    s.poly([at(k, -e), at(k+cw, -e), at(k+cw, e), at(k, e)], .25, close=True)
                    if i:
                        s.raw(*at(k+.55*h, -h/2), val[i-1], h, rot=rot)
                    elif sym[0] == "=":  # letter of a datum
                        s.raw(*at(k+.55*h, -h/2), sym[1:], h, rot=rot)
                    else:
                        s.symbol(sym, lambda a, b, k=k: at(k+e+a*h, b*h))
                    k += cw
            u += q
        s.segs[seg:] = []  # its own lines do not count
        a, b = at(o, -hh), at(o+w, hh)
        bx = (min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]))
        if check:
            s.texts.append((bx, t))
        return bx

    def symbol(s, k, f):
        """geometrical tolerance symbols, unit = height of the text"""
        L = lambda *q: s.poly([f(*v) for v in q], .25)
        O = lambda r: s.poly([f(r*math.cos(rad(a)), r*math.sin(rad(a))) for a in range(0, 361, 15)], .25)
        if k == "FLAT":
            s.poly([f(-.7, -.35), f(.35, -.35), f(.7, .35), f(-.35, .35)], .25, close=True)
        elif k == "SQUARE":
            L((-.6, -.5), (.6, -.5))
            L((0, -.5), (0, .6))
        elif k == "COAX":
            O(.32)
            O(.62)
        elif k == "POS":
            O(.4)
            L((-.7, 0), (.7, 0))
            L((0, -.7), (0, .7))
        elif k == "PAR":
            L((-.45, -.55), (.05, .55))
            L((-.05, -.55), (.45, .55))
        else:
            raise ValueError(k)

    # ---- frame, title block, notes
    def frame(s):
        W, H = s.W, s.H
        s.x0, s.y0, s.x1, s.y1 = 15.0, 10.0, W-10.0, H-10.0
        s.poly([(s.x0, s.y0), (s.x1, s.y0), (s.x1, s.y1), (s.x0, s.y1)], THICK, close=True)
        for x, y, dx, dy in ((W/2, H-5, 0, -8), (W/2, 5, 0, 8), (5, H/2, 13, 0), (W-5, H/2, -8, 0)):
            s.line((x, y), (x+dx, y+dy), THICK)
        x, y, w = s.x1-180, s.y0, 180.0
        s.tb = (x, y, s.x1, y+50)
        B = lambda x0, y0, x1, y1, cap, t, h=2.6, bold=False: (
            s.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], .25, close=True), s.text(x0+1.2, y1-2.0, cap, 1.5),
            t and s.text(x0+1.6, (y0+y1)/2-1.2, t, h, bold=bold))
        s.poly([(x, y), (x+w, y), (x+w, y+50), (x, y+50)], THICK, close=True)
        B(x, y+40, x+w, y+50, "STATE OF THE DESIGN", "")
        s.text(x+w/2, y+45.6, "DESIGNED AND CALCULATED ONLY. NEVER BUILT OR TESTED.", 2.6, "c", bold=True)
        s.text(x+w/2, y+41.9, "A qualified person must check this load-bearing design before anybody makes or uses the "
            "part.", 1.9, "c")
        B(x, y+24, x+112, y+40, "PART", s.name.upper(), 4.6, True)
        B(x+112, y+24, x+w, y+40, "DRAWING NUMBER", PREFIX+s.key, 4.2, True)
        B(x, y+12, x+68, y+24, "MATERIAL", s.material, 2.5)
        B(x+68, y+12, x+112, y+24, "FINISH", s.finish, 2.2 if plain_width(s.finish, 2.2) < 41 else 1.75)
        B(x+112, y+12, x+134, y+24, "SCALE", s.scale, 3.0)
        B(x+134, y+12, x+w, y+24, "PROJECTION: FIRST ANGLE", "")
        cx, cy = x+144, y+16.4  # sign of the first-angle projection: small end of the cone away from the circles
        s.poly([(cx-5, cy-1.6), (cx+5, cy-3.2), (cx+5, cy+3.2), (cx-5, cy+1.6)], .3, close=True)
        s.circle((cx+16, cy), 3.2, .3)
        s.circle((cx+16, cy), 1.6, .3)
        s.line((cx-7, cy), (cx+7, cy), .13, CHAIN)
        s.line((cx+11.5, cy), (cx+20.5, cy), .13, CHAIN)
        s.line((cx+16, cy-4.2), (cx+16, cy+4.2), .13, CHAIN)
        B(x, y, x+50, y+12, "PROJECT", "HEMY telescope mount", 2.4)
        B(x+50, y, x+100, y+12, "ISSUE", ISSUE.get(s.key, FOURTH)[1], 2.4)
        B(x+100, y, x+126, y+12, "DATE", ISSUE.get(s.key, FOURTH)[0], 2.4)
        B(x+126, y, x+158, y+12, "GENERAL TOLERANCES", "ISO 2768-m", 2.6)
        B(x+158, y, x+w, y+12, "SHEET, mm", s.sheet, 2.6)

    def write_notes(s, x, y, w, h=2.4, pitch=4.2, title="NOTES"):
        """numbered notes, wrapped to the width w; returns the lowest y"""
        s.text(x, y, title, h, bold=True)
        y -= pitch*1.15
        for n, t in enumerate(s.notes+["Views and sections stand where there is room: go by their names and by the "
            "arrows."], 1):
            words, row, rows = t.split(" "), "", []
            for q in words:
                if row and width(row+" "+q, h) > w-6:
                    rows.append(row)
                    row = q
                else:
                    row = (row+" "+q).strip()
            rows.append(row)
            s.text(x, y, f"{n}.", h)
            for r in rows:
                s.text(x+5.5, y, r, h)
                y -= pitch*(1.3 if "[[" in r or "<Ra" in r else 1)
        return y

    def table(s, x, y, title, head, rows, h=2.3, pitch=4.6, widths=None):
        """(x, y) = top left corner; returns (right, bottom)"""
        ws = widths or [max(width(str(r[i]), h) for r in [head]+rows)+3.0 for i in range(len(head))]
        W = sum(ws)
        s.text(x, y-2.0, title, h, bold=True)
        y -= 4.6
        n = len(rows)+1
        s.poly([(x, y), (x+W, y), (x+W, y-n*pitch), (x, y-n*pitch)], .35, close=True)
        for k in range(1, n):
            s.line((x, y-k*pitch), (x+W, y-k*pitch), .35 if k == 1 else .13)
        c = x
        for i, w in enumerate(ws):
            if i:
                s.line((c, y), (c, y-n*pitch), .13)
            for k, r in enumerate([head]+rows):
                s.text(c+w/2, y-(k+.5)*pitch, str(r[i]), h, "c")
            c += w
        return x+W, y-n*pitch

    # ---- automatic place for a short mark beside a point; done last
    def tag(s, c, r, t, h=2.6, prefer=None, bold=True):
        s.tags.append((c, r, t, h, prefer, bold))

    def place_tags(s):
        for c, r, t, h, prefer, bold in s.tags:
            w = plain_width(t, h, bold)
            best = None
            for ring in (.9, 1.8, 3.0, 4.5, 6.5, 9):
                angles = sorted(range(0, 360, 15), key=lambda a: min(
                    abs((a-(45 if prefer is None else prefer)+180) % 360-180), 180))
                for a in angles:
                    ca, sa = math.cos(rad(a)), math.sin(rad(a))
                    q = (c[0]+(r+ring+w/2*abs(ca))*ca, c[1]+(r+ring+h/2)*sa)
                    bx = (q[0]-w/2, q[1]-h/2, q[0]+w/2, q[1]+h/2)
                    if s.free(bx, .45):
                        best = q
                        break
                if best:
                    break
            if not best:
                s.problems.append(f"no room for the mark {t}")
                best = (c[0]+r+2, c[1]+r+2)
            s.text(*best, t, h, "c", bold=bold)

    def hatched(s, bx):
        return any(inside(q, r) for r in s.areas for q in (((bx[0]+bx[2])/2, (bx[1]+bx[3])/2), bx[:2], bx[2:]))

    def free(s, bx, gap):
        return not s.hatched(bx) and not any(hits(bx, b, gap) for b, _ in s.texts) and not any(
            crosses(bx, a, b, gap) for a, b in s.segs)

    def check(s):
        for i, (bx, t) in enumerate(s.texts):
            if bx[0] < s.x0 or bx[1] < s.y0 or bx[2] > s.x1 or bx[3] > s.y1:
                s.problems.append(f"text outside the frame: {t}")
            if s.hatched(bx):
                s.problems.append(f"text on a hatched face: {t}")
            for b2, t2 in s.texts[i+1:]:
                if hits(bx, b2, .1):
                    s.problems.append(f"text on text: '{t}' and '{t2}'")
            for a, b in s.segs:
                if crosses(bx, a, b, .4):
                    s.problems.append(f"line on text: '{t}' at ({bx[0]:.0f}, {bx[1]:.0f}), line "
                        f"({a[0]:.0f}, {a[1]:.0f}) ({b[0]:.0f}, {b[1]:.0f})")
                    break
        return s.problems


CHAIN, DASH = "[5 1 .8 1] 0", "[2 1] 0"


def inside(q, rings):
    """is the point q in the face with these outlines (holes count)?"""
    n = 0
    for r in rings:
        for (x0, y0), (x1, y1) in zip(r, r[1:]+r[:1]):
            n += (y0 > q[1]) != (y1 > q[1]) and q[0] < x0+(q[1]-y0)*(x1-x0)/(y1-y0)
    return n % 2 == 1


def hits(a, b, gap):
    return a[0]-gap < b[2] and b[0]-gap < a[2] and a[1]-gap < b[3] and b[1]-gap < a[3]


def crosses(bx, a, b, gap):
    """does the line a-b touch the box?"""
    x0, y0, x1, y1 = bx[0]-gap, bx[1]-gap, bx[2]+gap, bx[3]+gap
    t0, t1 = 0.0, 1.0
    for q, d, lo, hi in ((a[0], b[0]-a[0], x0, x1), (a[1], b[1]-a[1], y0, y1)):
        if abs(d) < 1e-9:
            if q < lo or q > hi:
                return False
        else:
            u, v = sorted(((lo-q)/d, (hi-q)/d))
            t0, t1 = max(t0, u), min(t1, v)
            if t0 > t1:
                return False
    return True


def pdf(sheets):
    """the file: one page for each sheet, only with the standard font Helvetica"""
    k = 72/25.4
    esc = lambda t: t.encode("cp1252").decode("latin-1").replace("(", "\\(").replace(")", "\\)")
    s = sheets[0]
    font = lambda n: f"<< /Type /Font /Subtype /Type1 /BaseFont /{n} /Encoding /WinAnsiEncoding >>".encode()
    kids = " ".join(f"{5+2*i} 0 R" for i in range(len(sheets)))
    ob = [b"<< /Type /Catalog /Pages 2 0 R >>", f"<< /Type /Pages /Kids [{kids}] /Count {len(sheets)} >>".encode(),
        font("Helvetica"), f"<< /Title ({esc(f'HEMY {ISSUE.get(s.key, FOURTH)[1]}: {s.name}, drawing {PREFIX}{s.key}')}) /Creator "
        f"(drawings.py) >>".encode("latin-1")]
    for i, q in enumerate(sheets):
        body = zlib.compress((f"1 J 1 j {k:.6f} 0 0 {k:.6f} 0 0 cm\n"+"\n".join(q.ops)).encode("latin-1"), 9)
        ob += [f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {q.W*k:.3f} {q.H*k:.3f}] /Contents {6+2*i} 0 R /Resources "
            f"<< /Font << /F 3 0 R >> >> >>".encode(), f"<< /Length {len(body)} /Filter /FlateDecode "
            f">>\nstream\n".encode()+body+b"\nendstream"]
    out, at = b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n", []
    for i, o in enumerate(ob, 1):
        at.append(len(out))
        out += f"{i} 0 obj\n".encode()+o+b"\nendobj\n"
    return out+f"xref\n0 {len(ob)+1}\n0000000000 65535 f \n".encode()+b"".join(
        f"{a:010d} 00000 n \n".encode()
        for a in at)+f"trailer\n<< /Size {len(ob)+1} /Root 1 0 R /Info 4 0 R >>\nstartxref\n{len(out)}\n%%EOF\n".encode()


# ================================================================= reading the volume model
def explore(c):
    out = []
    if c is None or c.IsNull():
        return out
    ex = TopExp_Explorer(downcast(c), TopAbs_ShapeEnum.TopAbs_EDGE)
    while ex.More():
        e = downcast(ex.Current())
        BRepLib.BuildCurves3d_s(e, 1e-7)
        out.append(e)
        ex.Next()
    return out


def points(e, fine=.01):
    c = BRepAdaptor_Curve(e)
    q = GCPnts_TangentialDeflection(c, .12, fine)
    return [(v.X(), v.Y(), v.Z()) for v in (q.Value(i) for i in range(1, q.NbPoints()+1))]


def chain(es):
    """joins the lines of one closed outline, end to end"""
    if len(es) > 1 and min(math.dist(es[0][0], q) for q in (es[1][0], es[1][-1])) < min(
        math.dist(es[0][-1], q) for q in (es[1][0], es[1][-1])):
        es = [es[0][::-1]]+es[1:]
    r = list(es[0])
    for e in es[1:]:
        r += e if math.dist(r[-1], e[0]) <= math.dist(r[-1], e[-1]) else e[::-1]
    return r


def project(shape, R, U):
    """(visible, smooth, hidden) polylines in the plane of the view, model mm"""
    N = cross(R, U)
    h = HLRBRep_Algo()
    h.Add(shape.wrapped)
    h.Projector(HLRAlgo_Projector(gp_Ax2(gp_Pnt(0, 0, 0), gp_Dir(*N), gp_Dir(*R))))
    h.Update()
    h.Hide()
    q = HLRBRep_HLRToShape(h)
    f = lambda *cs: [[v[:2] for v in points(e)] for c in cs for e in explore(c)]
    return f(q.VCompound(), q.OutLineVCompound()), f(q.Rg1LineVCompound()), f(q.HCompound(), q.OutLineHCompound())


class Hole:
    """full round holes on one axis line: steps = [(diameter, from, to)] along the axis d"""
    def __init__(s, at, d):
        s.at, s.d, s.steps = at, d, []


def holes(shape, d):
    """all round holes parallel to d (X, Y or Z). A bore that a slit opens also counts (280 deg or more)"""
    k = max(range(3), key=lambda i: abs(d[i]))
    o = [i for i in range(3) if i != k]
    cyl = {}
    for f in shape.faces():
        if f.geom_type != bd.GeomType.CYLINDER:
            continue
        a = BRepAdaptor_Surface(f.wrapped)
        c = a.Cylinder()
        ax = c.Axis()
        q = ax.Direction()
        q = (q.X(), q.Y(), q.Z())
        if abs(abs(q[k])-1) > 1e-6:
            continue
        l = ax.Location()
        l = (l.X(), l.Y(), l.Z())
        m, n = f.position_at(.5, .5), f.normal_at(f.position_at(.5, .5))
        m, n = tuple(m), tuple(n)
        if sum((m[i]-l[i])*n[i] for i in o) > 0:  # outside face
            continue
        v = sorted((l[k]+a.FirstVParameter()*q[k], l[k]+a.LastVParameter()*q[k]))
        key = tuple(round(l[i], 3) for i in o)+(round(2*c.Radius(), 3),)
        cyl.setdefault(key, []).append((v, a.LastUParameter()-a.FirstUParameter()))
    out = {}
    for (a, b, dia), fs in cyl.items():
        cuts = sorted({round(x, 4) for v, _ in fs for x in v})
        full = [(lo, hi) for lo, hi in zip(cuts, cuts[1:]) if sum(u for v, u in fs if v[0] < (lo+hi)/2 < v[1]) > 4.9]
        if not full:
            continue
        at = [0, 0, 0]
        at[o[0]], at[o[1]] = a, b
        h = out.setdefault((a, b), Hole(tuple(at), k))
        for lo, hi in full:  # one step for each unbroken length
            if h.steps and h.steps[-1][0] == dia and abs(h.steps[-1][2]-lo) < 1e-3:
                h.steps[-1] = (dia, h.steps[-1][1], hi)
            else:
                h.steps.append((dia, lo, hi))
    for h in out.values():
        h.steps.sort(key=lambda q: q[1])
    return list(out.values())


def circle3(a, b, c):
    """(radius, centre) of the circle through three points"""
    d = 2*(a[0]*(b[1]-c[1])+b[0]*(c[1]-a[1])+c[0]*(a[1]-b[1]))
    A, B, C = (q[0]**2+q[1]**2 for q in (a, b, c))
    m = ((A*(b[1]-c[1])+B*(c[1]-a[1])+C*(a[1]-b[1]))/d, (A*(c[0]-b[0])+B*(a[0]-c[0])+C*(b[0]-a[0]))/d)
    return math.dist(m, a), m


def outline(shape, axis, at):
    """corners of the outer outline of a flat cut, going round: [(point, None or (radius, centre) of the next arc)]"""
    pl = {"Z": bd.Plane((0, 0, at), (1, 0, 0), (0, 0, 1)), "X": bd.Plane((at, 0, 0), (0, 1, 0), (1, 0, 0))}[axis]
    i, j = {"Z": (0, 1), "X": (1, 2)}[axis]
    f = max(bd.section(shape, section_by=pl).faces(), key=lambda f: f.area)
    es = f.outer_wire().order_edges()
    P = lambda v: (tuple(v)[i], tuple(v)[j])
    E = []
    for e in es:
        q = [P(e.position_at(k/8)) for k in range(9)]
        r = (e.radius, P(e.arc_center)) if e.geom_type == bd.GeomType.CIRCLE else None
        if r is None and e.geom_type != bd.GeomType.LINE:  # a fillet may come as a free curve: is it an arc?
            c = circle3(q[0], q[4], q[8])
            assert max(abs(math.dist(v, c[1])-c[0]) for v in q) < .01, "outline with a curve that is not an arc"
            r = c
        E.append([q[0], q[8], r, q[4]])
    near = lambda a, b: math.dist(a, b) < 1e-3
    if not near(E[0][1], E[1][0]) and not near(E[0][1], E[1][1]):
        E[0][:2] = E[0][1::-1]
    for a, b in zip(E, E[1:]):
        if not near(a[1], b[0]):
            b[:2] = b[1::-1]

    def same(a, b):
        if (a[2] is None) != (b[2] is None):
            return False
        if a[2]:
            return abs(a[2][0]-b[2][0]) < 1e-3 and near(a[2][1], b[2][1])
        (x0, y0), (x1, y1), (x2, y2) = a[0], a[1], b[1]
        return abs((x1-x0)*(y2-y0)-(y1-y0)*(x2-x0)) < 1e-3*math.dist(a[0], b[1])
    n = next((k for k in range(len(E)) if not same(E[k-1], E[k])), 0)
    E = E[n:]+E[:n]
    out = [E[0]]
    for e in E[1:]:
        if same(out[-1], e):
            out[-1] = [out[-1][0], e[1], e[2], out[-1][3]]
        else:
            out.append(e)
    if sum(a[0][0]*a[1][1]-a[1][0]*a[0][1] for a in out) > 0:  # clockwise
        out = [[b, a, r, m] for a, b, r, m in out[::-1]]
    k = min(range(len(out)), key=lambda q: (round(out[q][0][0], 1), out[q][0][1]))
    out = out[k:]+out[:k]
    return out


class View:
    """one view. R = model direction to the right, U = model direction up, origin = model point that lands on `at`"""
    NAMES = dict(top=((1, 0, 0), (0, 1, 0)), bottom=((-1, 0, 0), (0, 1, 0)), front=((1, 0, 0), (0, 0, 1)),
        back=((-1, 0, 0), (0, 0, 1)), east=((0, 1, 0), (0, 0, 1)), west=((0, -1, 0), (0, 0, 1)))

    def __init__(s, sheet, shape, name, at, scale=1.0, label="", origin=(0, 0, 0), hidden=False, cut=None, width=THICK,
        centres=True, thread_on=True, taps=None, smooth=False, label_at=None, full=None, thin=0, first=9.0):
        """cut = (axis letter, position, side to throw away: +1 or -1): a section, hatched
        thin = keep only so much behind the cut. taps = {tap drill diameter: thread}"""
        s.sh, s.k, s.name = sheet, scale, name
        s.R, s.U = s.NAMES[name] if isinstance(name, str) else [unit(v) for v in name]
        s.N = cross(s.R, s.U)
        s.at, s.o = at, origin
        s.full = full or shape
        s.taps = taps or {}
        s.cut, s.first = cut, first  # first = distance of the first dimension line from the view
        if cut:
            i, big = "XYZ".index(cut[0]), 400
            lo, hi = [-big]*3, [big]*3
            (lo if cut[2] > 0 else hi)[i] = cut[1]
            shape = shape - M.box(lo[0], hi[0], lo[1], hi[1], lo[2], hi[2])
            if thin:  # only the cut itself, nothing behind it
                lo, hi = [-big]*3, [big]*3
                (hi if cut[2] > 0 else lo)[i] = cut[1]-cut[2]*thin
                shape = shape - M.box(lo[0], hi[0], lo[1], hi[1], lo[2], hi[2])
            shape = shape if len(shape.solids()) == 1 else bd.Compound(children=list(shape.solids()))
        s.shape = shape
        vis, smo, hid = project(shape, s.R, s.U)
        s.vis = [[s.flat(q) for q in e] for e in vis]
        s.hid = [[s.flat(q) for q in e] for e in hid]
        if cut:
            s.hatch(i, cut)
        for e in s.vis:
            sheet.poly(e, width)
        if smooth:
            for e in smo:
                sheet.poly([s.flat(q) for q in e], THIN)
        if hidden:
            for e in s.hid:
                sheet.poly(e, .25, DASH)
        xs, ys = [q[0] for e in s.vis for q in e], [q[1] for e in s.vis for q in e]
        s.box = (min(xs), min(ys), max(xs), max(ys))
        s.rows = dict(T=0, B=0, L=0, R=0)
        s.C = [s.pt(tuple(e.arc_center)) for e in s.full.edges() if e.geom_type == bd.GeomType.CIRCLE]
        s.levels = [], []  # places where a dimension may start: ends and limits of all lines, centres of all circles
        for e in s.vis+s.hid+[[c] for c in s.C]:
            for i in (0, 1):
                v = [q[i] for q in e]
                s.levels[i].extend((v[0], v[-1], min(v), max(v)))
        if centres:
            s.centres(thread_on)
        if label:
            sheet.text(*(label_at or ((s.box[0]+s.box[2])/2, s.box[1]-6)), label, 3.2, "c", bold=True)

    def flat(s, q):
        return (s.at[0]+s.k*(q[0]-dot(s.o, s.R)), s.at[1]+s.k*(q[1]-dot(s.o, s.U)))

    def pt(s, P):
        return s.flat((dot(P, s.R), dot(P, s.U)))

    def on(s, q, tol=.03):
        """does a paper point lie on the drawing of the part, or on the centre of a circle of it?"""
        if any(math.dist(q, c) < tol for c in s.C):
            return True
        for e in s.vis+s.hid:
            for (x0, y0), (x1, y1) in zip(e, e[1:]):
                l = math.hypot(x1-x0, y1-y0)
                t = 0 if l < 1e-9 else max(0, min(1, ((q[0]-x0)*(x1-x0)+(q[1]-y0)*(y1-y0))/l/l))
                if math.hypot(q[0]-x0-t*(x1-x0), q[1]-y0-t*(y1-y0)) < tol:
                    return True
        return False

    def need(s, P, what):
        if not s.on(s.pt(P)):
            s.sh.problems.append(f"{what}: the point {tuple(round(v, 2) for v in P)} is not on the part in "
                f"view {s.name}")

    def hatch(s, i, cut):
        sh = s.sh
        ax = [0, 0, 0]
        ax[i] = 1
        rings = []
        for f in s.shape.faces():
            if f.geom_type != bd.GeomType.PLANE or abs(abs(tuple(f.normal_at())[i])-1) > 1e-6 or abs(
                tuple(f.center())[i]-cut[1]) > 1e-4:
                continue
            for w in [f.outer_wire()]+list(f.inner_wires()):
                rings.append(chain([[s.pt(v) for v in points(e.wrapped)] for e in w.order_edges()]))
        sh.areas.append(rings)
        xs, ys = [q[0] for r in rings for q in r], [q[1] for r in rings for q in r]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        step = 2.6*math.sqrt(2)
        sh.ops.append("q "+" ".join(" ".join(f"{x:.3f} {y:.3f} {'l' if n else 'm'}" for n,
            (x, y) in enumerate(r))+" h" for r in rings)+" W* n")
        c = x0-y1
        while c < x1-y0:  # 45 deg; the clip keeps it inside the cut faces
            sh.line((c+y0, y0), (c+y1, y1), .13, solid=False)
            c += step
        sh.ops.append("Q")

    def centres(s, thread_on):
        """centre marks and threads of the round holes, from the volume model"""
        sh = s.sh
        k = max(range(3), key=lambda q: abs(s.N[q]))
        if abs(s.N[k]) < 1-1e-9:
            return
        ax = [0, 0, 0]
        ax[k] = 1
        seen = lambda c, r: sum(s.edge_at((c[0]+r*math.cos(a), c[1]+r*math.sin(a)))
            for a in (.3, 1.4, 2.4, 3.6, 4.4, 5.6)) >= 5
        for h in holes(s.full, ax):
            c = s.pt(h.at)
            vis = [q[0] for q in h.steps if seen(c, q[0]/2*s.k)]
            if not vis:
                continue
            r = max(vis)/2*s.k+1.8
            for a, b in (((-r, 0), (r, 0)), ((0, -r), (0, r))):
                sh.line((c[0]+a[0], c[1]+a[1]), (c[0]+b[0], c[1]+b[1]), .13, CHAIN)
            for q in vis:
                if thread_on and q in s.taps:  # ISO 6410: thin, three quarters, open at the top right
                    sh.circle(c, major(s.taps[q])/2*s.k, THIN, 95, 355)
        if not s.cut:
            return
        for j in range(3):  # holes that the section cuts along their axis
            if j == k:
                continue
            ax = [0, 0, 0]
            ax[j] = 1
            for h in holes(s.full, ax):
                if abs(h.at[k]-s.cut[1]) > 1e-3:
                    continue
                lo, hi = min(q[1] for q in h.steps), max(q[2] for q in h.steps)
                P = lambda v, w=0: s.pt(tuple(v if q == j else h.at[q]+(w if q not in (j, k) else 0) for q in range(3)))
                a, b = P(lo), P(hi)
                u = unit((b[0]-a[0], b[1]-a[1]))
                sh.line((a[0]-2.5*u[0], a[1]-2.5*u[1]), (b[0]+2.5*u[0], b[1]+2.5*u[1]), .13, CHAIN)
                for dia, z0, z1 in h.steps:
                    if not (thread_on and dia in s.taps):
                        continue
                    for sg in (1, -1):  # thin line of the major diameter, only where there is cut metal
                        q = [P(z0+(z1-z0)*n/200, sg*major(s.taps[dia])/2) for n in range(201)]
                        run = []
                        for v, w in zip(q, [inside(v, sh.areas[-1]) for v in q[1:-1]][:1]+[
                            inside(v, sh.areas[-1]) for v in q[1:-1]]+[inside(v, sh.areas[-1]) for v in q[1:-1]][-1:]):
                            if w:
                                run.append(v)
                            if run and (not w or v is q[-1]):
                                sh.line(run[0], run[-1], THIN)
                                run = []

    def edge_at(s, q, tol=.06):
        for e in s.vis:
            for (x0, y0), (x1, y1) in zip(e, e[1:]):
                if min(x0, x1)-tol > q[0] or max(x0, x1)+tol < q[0] or min(y0, y1)-tol > q[1] or max(y0, y1)+tol < q[1]:
                    continue
                l = math.hypot(x1-x0, y1-y0)
                t = 0 if l < 1e-9 else max(0, min(1, ((q[0]-x0)*(x1-x0)+(q[1]-y0)*(y1-y0))/l/l))
                if math.hypot(q[0]-x0-t*(x1-x0), q[1]-y0-t*(y1-y0)) < tol:
                    return True
        return False

    # ---- dimensions
    def dim(s, A, B, side="T", row=None, at=None, pre="", tol="", text=None, h=3.0, shift=0.0, check=True, vis=(1, 1),
        datum=None, half=(0, 0)):
        """dimension between the model points A and B, measured
        side: T B = horizontal, above / below; L R = vertical, left / right
        row = number of the line outside the view, or at = its place on the paper from the middle of the view
        text: '<>' stands for the measured value. shift moves the text along the line
        half = half the width of a slot or pattern, if A or B is the middle of it"""
        sh = s.sh
        hor = side in "TB"
        a, b = s.pt(A), s.pt(B)
        i = 0 if hor else 1
        for q, P, e in ((a, A, half[0]), (b, B, half[1])):
            if check and not all(any(abs(v-w) < .03 for v in s.levels[i]) for w in (q[i]-e*s.k, q[i]+e*s.k)):
                sh.problems.append(f"dimension {g((b[i]-a[i])/s.k)}: nothing of the part lies "
                    f"at {tuple(round(v, 2) for v in P)} in view {s.name}")
        if at is None:
            if row is None:
                row = s.rows[side]
                s.rows[side] += 1
            f = s.first if hor else 9.0
            at = {"T": s.box[3]+f+7.5*row, "B": s.box[1]-f-7.5*row, "L": s.box[0]-9-7.5*row, "R": s.box[2]+9+7.5*row}[
                side]
        else:
            at = at+(s.at[1] if hor else s.at[0])
        if a[i] > b[i]:
            a, b = b, a
            vis = vis[::-1]
        v = (b[i]-a[i])/s.k
        t = (text or pre+"<>"+tol).replace("<>", g(v))
        P = (lambda u, w: (u, w)) if hor else (lambda u, w: (w, u))
        u0, u1 = a[i], b[i]
        for q, show in ((a, vis[0]), (b, vis[1])):
            d = at-q[1-i]
            sg = 1 if d > 0 else -1
            if show and abs(d) > 1.5:
                sh.line(P(q[i], q[1-i]+sg*.8), P(q[i], at+sg*1.6), THIN)
        w = width(t, h)
        room = u1-u0
        dv = "{" in t
        lift = h/2+(1.9 if dv else 1.1)
        if room >= 8.5:
            sh.line(P(u0, at), P(u1, at))
            ends = ((u0, -1), (u1, 1))
            lo, hi = u0, u1
        else:
            ends = ((u0, 1), (u1, -1))
            lo, hi = u0-5.5, u1+5.5
        fit = room >= w+1.0
        if fit and not shift:
            m = (u0+u1)/2
        elif shift:
            m = (u0+u1)/2+shift
        else:
            m = hi+1.5+w/2 if room < 8.5 else hi+2+w/2
        if room < 8.5:
            lo, hi = min(lo, m-w/2 if m < u0 else lo), max(hi, m+w/2 if m > u1 else hi)
        else:
            lo, hi = min(lo, m-w/2), max(hi, m+w/2)
        if room < 8.5 or lo < u0 or hi > u1:
            sh.line(P(lo, at), P(hi, at))
        for u, d in ends:
            sh.arrow(P(u, at), P(d, 0) if hor else (0, d))
        c = P(m, at+lift) if hor else (at-lift, m)
        sh.text(*c, t, h, "c", rot=0 if hor else 90)
        if datum:  # the axis of this diameter is the datum: triangle in line with the dimension line
            sh.poly([P(u0, at-1.4), P(u0, at+1.4), P(u0-2.4, at)], THIN, fill=True)
            sh.line(P(u0, at), P(u0-5, at), .25)
            q = P(u0-7.4, at)
            e = 2.4
            sh.text(*q, datum, 2.8, "c", bold=True)
            sh.poly([(q[0]-e, q[1]-e), (q[0]+e, q[1]-e), (q[0]+e, q[1]+e), (q[0]-e, q[1]+e)], .25, close=True)
        return v

    def angle(s, C, r, a0, a1, text=None, h=2.8, legs=(0, 0), out=0.0):
        """angle round the model point C, arc of radius r from a0 to a1 (mm and degrees on the paper)
        legs = radii where the two help lines start"""
        sh = s.sh
        c = s.pt(C)
        P = lambda q, a: (c[0]+q*math.cos(rad(a)), c[1]+q*math.sin(rad(a)))
        sh.circle(c, r, THIN, a0, a1)
        for a, l in ((a0, legs[0]), (a1, legs[1])):
            if l is not None:
                sh.line(P(l, a), P(r+1.6, a), THIN)
        for a, sg in ((a0, -1), (a1, 1)):
            q = a-sg*math.degrees(1.5/r)
            sh.arrow(P(r, a), (-sg*math.sin(rad(q)), sg*math.cos(rad(q))), 2.8)
        m = (a0+a1)/2
        t = text or g(a1-a0)+"°"
        w = width(t, h)
        q = P(r+1.5+abs(math.cos(rad(m)))*w/2+abs(math.sin(rad(m)))*h/2+out, m)
        sh.text(*q, t, h, "c")

    def note(s, P, d, *rows, h=2.8, dot_=False, right=None, check=True, arrow=True, shelf=4.0):
        """leader from the model point P (or a paper point, given with 2 numbers) by d = (dx, dy) on the paper
        then the text rows"""
        sh = s.sh
        if len(P) == 3:
            if check:
                s.need(P, "leader '"+rows[0]+"'")
            a = s.pt(P)
        else:
            a = P
        b = (a[0]+d[0], a[1]+d[1])
        rt = d[0] >= 0 if right is None else right
        sg = 1 if rt else -1
        c = (b[0]+sg*shelf, b[1])
        sh.poly([a, b, c], THIN)
        if arrow:
            if dot_:
                sh.poly([(a[0]+.6*math.cos(rad(q)), a[1]+.6*math.sin(rad(q))) for q in range(0, 360, 30)], THIN,
                    fill=True)
            else:
                sh.arrow(a, unit((-d[0], -d[1])) if (d[0] or d[1]) else (1, 0), 2.6)
        y = b[1]
        for i, r in enumerate(rows):
            tall = lambda q: 1.0*h if "[[" in q or "<Ra" in q else .85*h if "{" in q else .5*h
            if i:
                y -= tall(rows[i-1])+tall(r)+.55*h
            sh.text(c[0]+sg*1.0, y, r, h, "l" if rt else "r")

    def radius(s, C, r, a, d, text=None, h=2.8):
        """leader on an arc: centre C (model point), radius r, at the angle a on the paper"""
        c = s.pt(C)
        q = (c[0]+r*s.k*math.cos(rad(a)), c[1]+r*s.k*math.sin(rad(a)))
        if not s.on(q, .06):
            s.sh.problems.append(f"radius {g(r)}: not on the part")
        s.note(q, d, text or "R"+g(r), h=h)

    def datum(s, P, d, letter, l=5.0):
        """datum sign: triangle on the face at P, box at the end of the leader d (unit direction times length)"""
        sh = s.sh
        s.need(P, "datum "+letter)
        a = s.pt(P)
        u = unit(d)
        b = (a[0]+d[0], a[1]+d[1])
        n = (-u[1], u[0])
        e = 2.4
        sh.poly([(a[0]+1.4*n[0], a[1]+1.4*n[1]), (a[0]-1.4*n[0], a[1]-1.4*n[1]), (a[0]+2.4*u[0], a[1]+2.4*u[1])], THIN,
            fill=True)
        sh.line(a, b, .25)
        c = (b[0]+e*u[0], b[1]+e*u[1])
        sh.text(*c, letter, 2.8, "c", bold=True)
        sh.poly([(c[0]-e, c[1]-e), (c[0]+e, c[1]-e), (c[0]+e, c[1]+e), (c[0]-e, c[1]+e)], .25, close=True)

    def plane(s, axis, at, letter, look, ext=6.0, short=None):
        """cutting plane line of a section: thin chain line, heavy ends
        look = viewing direction in the model, shown by the arrows"""
        sh = s.sh
        i = "XYZ".index(axis)
        hor = abs(s.U[i]) > .5
        q = [0, 0, 0]
        q[i] = at
        m = s.pt(q)
        l = (dot(look, s.R), dot(look, s.U))
        lo, hi = short or ((s.box[0], s.box[2]) if hor else (s.box[1], s.box[3]))
        lo, hi = lo-ext, hi+ext
        P = (lambda u: (u, m[1])) if hor else (lambda u: (m[0], u))
        sh.line(P(lo), P(hi), THIN, CHAIN)
        for u, d in ((lo, 1), (hi, -1)):
            a = P(u)
            sh.line(a, P(u+d*4.5), HEAVY)
            sh.line(a, (a[0]-7*l[0], a[1]-7*l[1]), .3)
            sh.arrow((a[0]-.35*l[0], a[1]-.35*l[1]), l, 3.4, .7)
            sh.text(*((a[0]-d*3.4, a[1]-4.5*l[1]) if hor else (a[0]-4.5*l[0], a[1]-d*3.4)), letter, 3.6, "c", bold=True)

    def plane2(s, A, B, letter, look, ext=6.0):
        """the same for an oblique plane from A to B; look = direction on the paper"""
        sh = s.sh
        a, b = s.pt(A), s.pt(B)
        u = unit((b[0]-a[0], b[1]-a[1]))
        a, b = (a[0]-ext*u[0], a[1]-ext*u[1]), (b[0]+ext*u[0], b[1]+ext*u[1])
        l = unit(look)
        sh.line(a, b, THIN, CHAIN)
        for q, d in ((a, 1), (b, -1)):
            sh.line(q, (q[0]+d*4.5*u[0], q[1]+d*4.5*u[1]), HEAVY)
            sh.line(q, (q[0]-7*l[0], q[1]-7*l[1]), .3)
            sh.arrow((q[0]-.35*l[0], q[1]-.35*l[1]), l, 3.4, .7)
            sh.text(q[0]-d*3.6*u[0]-4*l[0], q[1]-d*3.6*u[1]-4*l[1], letter, 3.6, "c", bold=True)

    def axis(s, A, B, over=3.0):
        a, b = s.pt(A), s.pt(B)
        u = unit((b[0]-a[0], b[1]-a[1]))
        s.sh.line((a[0]-over*u[0], a[1]-over*u[1]), (b[0]+over*u[0], b[1]+over*u[1]), .13, CHAIN)

    def pitch(s, C, r, a0=0, a1=360):
        c = s.pt(C)
        s.sh.circle(c, r*s.k, .13, a0, a1, CHAIN)

    def mark(s, P, t, r=0.0, prefer=None, h=2.6):
        s.sh.tag(s.pt(P), r*s.k, t, h, prefer)


def major(t):
    return {"3/8-16 UNC": 9.525, "3/8": 9.525}.get(t) or float(re.match(r"M([\d.]+)", t).group(1))


def iso(sheet, shape, at, scale, d=(1, -1, .8), label="3D VIEW, NOT TO SCALE"):
    """small picture, seen from the direction d"""
    n = unit(d)
    r = unit(cross((0, 0, 1), n))
    u = cross(n, r)
    bb = shape.bounding_box()
    c = tuple(bb.center())
    return View(sheet, shape, (r, u), at, scale, label, origin=c, width=.3, centres=False, smooth=True)


# ================================================================= the sheets
ALU, BRASS = "ALUMINIUM 6061-T6", "BRASS H59 (CuZn39Pb3 also good)"
T = p.TAP
TH = {T["M3"]: "M3", T["M4"]: "M4", T["M5"]: "M5", T["M6"]: "M6", T["M8"]: "M8", T["3/8"]: "3/8"}
FULL = {"M3": "M3 × 0.5 – 6H", "M4": "M4 × 0.7 – 6H", "M5": "M5 × 0.8 – 6H", "M6": "M6 × 1 – 6H",
    "M8": "M8 × 1.25 – 6H", "M10": "M10 × 1.5 – 6H", "M12": "M12 × 1.75 – 6H", "3/8-16 UNC": "3/8-16 UNC – 2B", "3/8": "3/8-16 UNC – 2B"}
STEPN = ("The STEP file gives the shape. Threads are plain holes of the tap-drill size there: this sheet gives "
    "threads, " "depths, fits, flat faces and roughness.")
EDGE = "Break all edges 0.2 to 0.4. Chamfer 0.5 × 45° on the outline of the large faces, as in the STEP file."
FIT = "The fits marked h6, H7, f7 are tighter than ± 0.02. If the shop cannot hold them: ask before making."
POS = "Positions of holes and slots: ± 0.1. Other sizes without a tolerance: ISO 2768-m."


def hole_rows(hs, i, j, taps, t, extra=None, sg=(1, 1), off=(0, 0)):
    """rows of a hole table, read from the model: number, two coordinates, drill, depth, thread. t = plate thickness"""
    rows = []
    for n, h in enumerate(hs, 1):
        d, lo, hi = min(h.steps)
        L = max(q[2] for q in h.steps)-min(q[1] for q in h.steps)
        th = taps.get(d)
        more = extra(h, n) if extra else None
        rows.append([str(n), g(sg[0]*h.at[i]-off[0]), g(sg[1]*h.at[j]-off[1]), "Ø"+g(d),
            "through" if L > t-.02 else g(L), FULL[th] if th else "–"]+(more or []))
    return rows


def outline_table(sh, shape, axis, at, name, where, scale, tab, sg=(1, 1), title="OUTLINE POINTS", ax=("X", "Y"),
    off=(0, 0), h=2.3, pitch=4.4, split=None, mirror=False, label_at=None):
    """small figure of the outline with numbered points, and their table, both read from the model"""
    es = outline(shape, axis, at)
    P = lambda q: (where[0]+scale*((-1 if mirror else 1)*(q[0]-off[0])), where[1]+scale*(q[1]-off[1]))
    fig = []
    rows = []
    for a, b, r, m in es:
        if r:
            c = r[1]
            a0, a1, am = (math.degrees(math.atan2(q[1]-c[1], q[0]-c[0])) for q in (a, b, m))
            s1 = (a1-a0) % 360
            s1 = s1 if (am-a0) % 360 <= s1 else s1-360
            fig += [P((c[0]+r[0]*math.cos(rad(a0+s1*k/24)), c[1]+r[0]*math.sin(rad(a0+s1*k/24)))) for k in range(25)]
        else:
            fig += [P(a), P(b)]
    sh.poly(fig, .35, close=True)
    for n, (a, b, r, m) in enumerate(es, 1):
        q = P(a)
        sh.poly([(q[0]+.7*math.cos(rad(w)), q[1]+.7*math.sin(rad(w))) for w in range(0, 360, 30)], THIN, fill=True,
            solid=False)
        c = P(off)
        sh.tag(q, .4, str(n), 2.2, math.degrees(math.atan2(q[1]-c[1], q[0]-c[0])), False)
        rows.append([str(n), g(a[0]-off[0]), g(a[1]-off[1]),
            f"R{g(r[0])}, centre ({g(r[1][0]-off[0])}, {g(r[1][1]-off[1])})" if r else "line"])
    k = split or len(rows)
    x, y = tab
    lo = y
    xs, ys = [q[0] for q in fig], [q[1] for q in fig]
    sh.text(*(label_at or ((min(xs)+max(xs))/2, min(ys)-7)), name, 2.8, "c", bold=True)
    for part in (rows[:k], rows[k:]):
        if part:
            x, b = sh.table(x, y, title if part is rows[:k] or x == tab[0] else "", ["No.", *ax, "to the next point"],
                part, h, pitch)
            x += 3
            lo = min(lo, b)
    return lo

