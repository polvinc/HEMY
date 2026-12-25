"""Workshop drawings of the HEMY Polar Base, revision 5: one PDF for each machined part, from the same volume model as the
STEP files. Designed and calculated only, never built or tested. A qualified person must check the load-bearing parts
before anybody makes or uses them.

    cad run drawings.py                         # all sheets
    cad run drawings.py B01 B06                 # some sheets
    HEMY_DRAWINGS=folder cad run drawings.py    # other output folder, default: upgrades/polar-base/drawings

Needs build123d, and params.py, model.py and adapters.py beside it (adapters.py has the five optional parts).
"python drawings.py" in an environment with build123d does the same as "cad run drawings.py".

How it works
- Class Sheet writes the PDF itself: lines and Helvetica, no other library.
- Class View projects the part with hidden-line removal and knows where each model point lands on the paper.
- A dimension is measured between two model points. Each must be level with the end of a line, the limit of a line or
  the centre of a circle of the projected part. If the model changes and a dimension no longer fits it, the run says so.
- Hole tables and outline tables are read from the volume model.
- At the end each sheet is checked: no text on a line, on another text or outside the frame.
Projection: first angle (ISO 5456-2). Threads: ISO 6410. Lines: ISO 128. Dimensions: ISO 129.
"""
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
import adapters as A, model as M, params as p

DATE, REV = "2026-12-24", "Polar Base, revision 5"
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
        B(x+112, y+24, x+w, y+40, "DRAWING NUMBER", "HEMY-PB-"+s.key, 4.2, True)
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
        B(x+50, y, x+100, y+12, "ISSUE", REV, 2.4)
        B(x+100, y, x+126, y+12, "DATE", DATE, 2.4)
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
        font("Helvetica"), f"<< /Title ({esc(f'HEMY Polar Base {s.name}, drawing HEMY-PB-{s.key}, revision 5')}) /Creator "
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
    return {"3/8-16 UNC": 9.525}.get(t) or float(re.match(r"M([\d.]+)", t).group(1))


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
TH = {T["M3"]: "M3", T["M4"]: "M4", T["M5"]: "M5", T["M6"]: "M6", T["M8"]: "M8", T["M10"]: "M10", T["M12"]: "M12"}
FULL = {"M3": "M3 × 0.5 – 6H", "M4": "M4 × 0.7 – 6H", "M5": "M5 × 0.8 – 6H", "M6": "M6 × 1 – 6H",
    "M8": "M8 × 1.25 – 6H", "M10": "M10 × 1.5 – 6H", "M12": "M12 × 1.75 – 6H", "3/8-16 UNC": "3/8-16 UNC – 2B"}
STEPN = ("The STEP file gives the shape. Threads are plain holes of the tap-drill size there: this sheet gives "
    "threads, " "depths, fits, flat faces and roughness.")
EDGE = "Break all edges 0.2 to 0.4. Chamfer 0.5 × 45° on the outline of the large faces, as in the STEP file."
FIT = "The fits marked h6, H7, f7 are tighter than ± 0.02. If the shop cannot hold them: ask before making."
POS = "Positions of holes and slots: ± 0.1. Other sizes without a tolerance: ISO 2768-m."
polz = M.polz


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


def bare(f, *a):
    """the part without its small outline chamfers, which would only double every outline. Note 2 gives them"""
    keep = M.break_edges
    M.break_edges = lambda s, *a, **k: M.solid(s)
    try:
        return f(*a)
    finally:
        M.break_edges = keep


def ra(h, *a):
    x, y = h.at[0], h.at[1]
    r = math.hypot(x, y)
    return ["R"+g(r), g(math.degrees(math.atan2(y, x)) % 360)+"°"] if r > .01 else ["–", "–"]


def b01():
    s = bare(M.b01)
    t = p.T_B01
    x = p.X_NUT
    w1 = M.way(t, 0)
    wf = p.V_NUT["r_floor"]
    zf = t-(w1-wf)*math.tan(rad(p.V_ANGLE))
    taps = {T["M6"]: "M6", T["3/8-16"]: "3/8-16 UNC"}
    ya = p.Y_AZ
    ye = p.TONGUE[1]
    yw = p.V_NUT["north"]
    ym = (p.az_nut(8)[1]+p.az_nut(-8)[1])/2
    sh = Sheet("B01", "Tripod plate", ALU, "A2", "1:1 (2:1)", "AS MACHINED, NO COATING",
        notes=[STEPN, EDGE, "All positions are measured from the axis of the post (datum B): X to the east, Y to the "
        "north.", POS, "Top face (datum A): flat 0.05, Ra 1.6. Bottom face: flat 0.05. No coating on the top face, on "
        "the post and in the V-way.", f"4 arc slots on R{g(p.R_SPRING)}, middles at 55°, 125°, 235° and 305°. Centres "
        f"of the ends: slot ± {g(p.AZ_SLOT)}° from the middle, pocket below ± {g(p.AZ_POCKET)}° from the middle. The "
        f"ends of the slots are the azimuth stops.", f"V-way: two flat sides at {g(p.V_ANGLE)}° to the top face, flat "
        f"floor, round north end (half cone), open to the south. The sizes {g(2*w1)} (section A-A) and {g(-yw)} (top view) "
        f"are those before the edge chamfer.", FIT])
    v = View(sh, s, "top", (112, 206), label="TOP VIEW", taps=taps, label_at=(50, 100))
    b = View(sh, s, "bottom", (300, 206), label="VIEW FROM BELOW", taps=taps, label_at=(357, 112))
    a = View(sh, s, "front", (75, 340), 2.0, "SECTION A-A (2:1)", origin=(x, ya, 0), cut=("Y", ya, -1), taps=taps,
        label_at=(75, 308), thin=.01)
    r = bd.Rot(0, 0, -55) * s
    c = View(sh, r, "front", (300, 345), label="SECTION B-B", cut=("Y", 0, -1), taps=taps, label_at=(300, 322),
        thin=.01)
    # top view
    v.plane("Y", ya, "A", (0, 1, 0), short=(v.pt((-12.5, 0, 0))[0], v.pt((44, 0, 0))[0]))
    u = polz(p.R_DISC, 55)
    v.plane2((-u[0], -u[1], t), (*u, t), "B", (-math.sin(rad(55)), math.cos(rad(55))))
    v.dim((0, 0, t), (0, p.Y_N1, t), "L", 0)
    v.dim((0, 0, t), (0, ye, t), "L", 0)
    v.dim((0, p.Y_N1, t), (0, ye, t), "L", 1)
    v.dim((0, 0, t), (x, yw, t), "R", 0)
    v.dim((0, 0, t), (x, ym, t), "R", 1, half=(0, 1.2+p.V_NUT["slot"]/2))
    v.dim((0, 0, t), (x, ye, t), "B", 0)
    v.dim((0, 0, t), (p.TONGUE_PTS[1][0], ye, t), "B", 1)
    v.dim((p.TONGUE_PTS[0][0], ye, t), (0, 0, t), "B", 1)
    v.pitch((0, 0, t), p.R_SPRING)
    v.pitch((0, 0, t), p.R_EQ, 25, 155)
    v.pitch((0, 0, t), p.R_M6, 25, 155)
    v.radius((0, 0, t), p.R_DISC, 8, (14, 8))
    v.angle((0, 0, t), 80, 0, 55, legs=(68, 78))
    q = polz(p.R_SPRING, 125+p.AZ_SLOT)
    # sections
    a.dim((x-wf, ya, zf), (x+wf, ya, zf), "T", 0)
    a.dim((x-w1, ya, t), (x+w1, ya, t), "T", 1)
    a.dim((x-w1, ya, t), (x-wf, ya, zf), "L", 0)
    a.dim((x-9.5, ya, 0), (x-9.5, ya, p.V_POCKET[1]), "L", 1, tol=" ±0.05")
    a.dim((x-4, ya, zf), (x+4, ya, zf), "B", 0)
    a.dim((x-9.5, ya, 0), (x+9.5, ya, 0), "B", 1)
    a.dim((44, ya, 0), (44, ya, t), "R", 0)
    d = p.POST
    hs = [h for h in holes(s, (0, 0, 1))]
    R = p.R_SPRING
    W = p.W_AZSLOT/2
    K = p.W_SPOCK/2
    c.dim((-d[0]/2, 0, t), (d[0]/2, 0, t), "T", 1, pre="Ø", tol=" h6", datum="B")
    c.dim((-d[1]/2, 0, t), (d[1]/2, 0, t), "T", 0, text=f"Ø<> × {g(d[2])} deep", shift=32)
    c.dim((0, 0, 0), (R, 0, 0), "B", 1, shift=-10, half=(0, W))
    c.dim((-R-W, 0, t), (-R+W, 0, t), "T", 0, tol="{+0.1|0}", shift=-14)
    c.dim((-R-K, 0, 0), (-R+K, 0, 0), "B", 0)
    c.dim((-R-K, 0, 0), (-R-K, 0, p.D_SPOCK), "L", 0, tol=" ±0.05")
    c.dim((R+K, 0, 0), (R+K, 0, t), "R", 0)
    c.note((-25, 0, t), (-16, 32), "[[FLAT|0.05]]  <Ra 1.6>", right=False)
    c.datum((61, 0, t), (0, 9), "A")
    c.note((22, 0, 0), (10, -30), "[[FLAT|0.05]]")
    a.note((x+(w1+wf)/2, ya, (t+zf)/2), (30, 32), f"2 × {g(p.V_ANGLE)}° to the top face  <Ra 1.6>", check=False)
    b.note((x+9.5, ym, 0), (-24, -22), f"slot {g(p.V_NUT['slot'])} × {g(p.V_NUT['slot']+2.4)} through, "
        f"pocket {g(p.V_POCKET[0])} × {g(p.V_POCKET[0]+1.6)}", f"both round at the ends, middle at Y {g(ym)}",
        right=False)
    b.note((*polz(R+K, 305), 0), (-14, -10), f"4 × pocket {g(p.W_SPOCK)} wide", "see section B-B, note 6", right=False)
    # tables
    order = lambda h: (round(math.hypot(*h.at[:2])), math.degrees(math.atan2(h.at[1], h.at[0])) % 360)
    hs.sort(key=order)
    for n, h in enumerate(hs, 1):
        v.mark(h.at, str(n), major(taps[min(h.steps)[0]])/2, 45 if n > 1 else 200)
    sh.table(392, 404, "HOLES, FROM THE POST AXIS (DATUM B)",
        ["No.", "X", "Y", "drill", "depth", "thread", "on", "at"], hole_rows(hs, 0, 1, taps, t, ra))
    iso(sh, s, (543, 372), .42)
    outline_table(sh, s, "Z", t/2, "OUTLINE (1:2)", (428, 268), .5, (480, 325), label_at=(428, 205))
    sh.write_notes(22, 82, 355)
    return [sh]


def b02():
    s = bd.Pos(0, 0, -M.Z0) * bare(M.b02)
    t = p.T_B02
    xf = p.X_FOOT
    za = p.Z_AZ-M.Z0
    fl = za-p.D_AZBUSH/2
    (xe, ye), (xw, yw) = p.TONGUE_E, p.TONGUE_W
    ya = p.Y_AZ
    hb = p.D_AZBUSH/2
    xi = p.X_CHEEK
    taps = {T["M6"]: "M6", T["M5"]: "M5"}
    sh = Sheet("B02", "Azimuth plate", ALU, "A2", "1:1 (2:1)", "AS MACHINED, NO COATING",
        notes=[STEPN, EDGE, "All positions are measured from the axis of the bore (datum B): X to the east, Y to the "
        "north.", POS, "Bottom face (datum A): flat 0.05, Ra 1.6. No coating on it, in the bore and on the two sides "
        "of the tongue at the groove.", f"Both sides of the tongue at the groove (Ø14 round it) are bearing seats: "
        f"square to the groove (its floor, datum C, and its sides) within 0.02, Ra 1.6.",
        f"The groove is open to the top. Its floor is flat, {g(fl)} ±0.05 above the bottom face. It goes through the "
        f"tongue only (X {g(xw)} to {g(-xi)}).", FIT])
    v = View(sh, s, "top", (112, 196), label="TOP VIEW", taps=taps, label_at=(150, 100))
    b = View(sh, s, "bottom", (290, 196), label="VIEW FROM BELOW", taps=taps, label_at=(282, 118))
    a = View(sh, s, "east", (250, 352), 2.0, "SECTION A-A (2:1)", cut=("X", -xf, 1), taps=taps, label_at=(215, 319),
        thin=.01)
    v.plane("X", -xf, "A", (-1, 0, 0))
    v.dim((0, 0, t), (0, p.Y_N2, t), "L", 0)
    v.dim((0, 0, t), (xw, yw, t), "L", 0)
    v.dim((0, p.Y_N2, t), (xw, yw, t), "L", 1)
    v.dim((0, 0, t), (0, p.Y_S2, t), "R", 0)
    v.dim((0, 0, t), (xe, ye, t), "R", 1)
    v.dim((0, 0, t), (p.GUSSET[0], p.GUSSET[1], t), "R", 2)
    v.dim((xw, p.Y_N2-5, t), (xe, p.Y_N2-5, t), "T", 1)
    v.dim((0, 0, t), (xe, p.Y_N2-5, t), "T", 0)
    b.dim((xw, yw, 0), (-xi, yw, 0), "B", 0)
    b.dim((xi-1, ye, 0), (xe, ye, 0), "B", at=-74)
    v.note((16*math.cos(rad(255)), 16*math.sin(rad(255)), t), (-4, -11), "Ø32 H7  [[=B]]", right=False)
    v.pitch((0, 0, t), p.R_SPRING)
    v.note((-xi, ya-5.5, t), (16, -6), "[[SQUARE|0.02|C]]  <Ra 1.6>", "both sides of the tongue")
    v.angle((0, 0, t), 35, 0, 55, legs=(None, 17))
    P = lambda y, z: (-xf, y, z)
    a.dim(P(ya-hb, t), P(ya+hb, t), "T", 0, tol="{+0.1|0}", shift=-17)
    a.dim(P(0, t), P(ya, t), "T", 1, half=(0, hb), text="<> from datum B")
    a.dim(P(yw, 0), P(yw, fl), "L", 0, tol=" ±0.05")
    a.dim(P(p.Y_N2-6, 0), P(p.Y_N2-6, t), "R", 1)
    f = p.FEET_W[5]
    a.dim(P(f+5.5, 0), P(f+5.5, 7.2), "R", 0)
    a.dim(P(f-5.5, 0), P(f+5.5, 0), "B", 0, pre="Ø")
    a.dim(P(f-3.3, t), P(f+3.3, t), "T", 0, pre="Ø")
    a.note(P(-28, 0), (12, -12), "[[FLAT|0.05]]  <Ra 1.6>")
    a.datum(P(-48, 0), (0, -8), "A")
    a.datum(P(ya, fl), (0, -16), "C")
    hs = sorted(holes(s, (0, 0, 1)), key=lambda h: (-max(q[0] for q in h.steps) if h.at[0] == 0 else 0, len(h.steps),
        min(h.steps)[0] != 5.0, h.at[0] > 0 if len(h.steps) > 1 else 0, h.at[1]))
    for n, h in enumerate(hs, 1):
        v.mark(h.at, str(n), 16 if n == 1 else 3.3, {1: 200}.get(n, 0 if h.at[0] < 0 else 180))
    sh.table(400, 404, "HOLES, FROM THE AXIS OF THE BORE (DATUM B)",
        ["No.", "X", "Y", "drill", "depth", "thread", "from below"],
        hole_rows(hs, 0, 1, taps, t, lambda h, n: ["counterbore Ø11 × "+g([q for q in h.steps if q[0] == 11][0][2])
        if len(h.steps) > 1 else "H7, no coating" if n == 1 else "–"]))
    iso(sh, s, (536, 262), .4)
    outline_table(sh, s, "Z", 2.0, "OUTLINE (1:2)", (410, 215), .5, (440, 210), label_at=(410, 152))
    sh.write_notes(22, 78, 355)
    return [sh]


def cheek(east):
    P = (p.Y_P, p.Z_P)
    B = (p.Y_B-P[0], p.Z_B-P[1])
    sg = 1 if east else -1
    s = bd.Pos(0, -P[0], -P[1]) * bare(M.cheek, east)
    xi, xo = sg*p.X_CHEEK, sg*p.X_OUT
    xm = sg*p.X_FOOT
    zf = M.Z1-P[1]
    feet = [y-P[0] for y in (p.FEET_E if east else p.FEET_W)]
    yc = p.Y_CLAMP-P[0]
    xc = sg*p.X_CLAMP
    taps = {T["M8"]: "M8", T["M6"]: "M6", T["M4"]: "M4", T["M3"]: "M3"}
    ri, ro = p.REC_IN, p.REC_OUT
    q = lambda y, z: (xo, y, z)
    w = lambda y, z: (xi, y, z)
    c4 = [h for h in holes(s, (0, 0, 1)) if abs(h.at[1]-yc) < 1e-3][0]
    deep = [k for k in c4.steps if k[0] == T["M4"]][0]
    own = [STEPN, EDGE, "All positions are measured from the axis of the pivot bore (datum B): Y to the north, Z up.",
        POS, "Foot face (datum A) and inner face: flat 0.05. Inner face square to datum A within 0.05. Pivot bore square "
        "to the inner face within 0.03.",
        f"Pivot bore Ø18 H7 through. Round recess Ø{g(ro[0])} round it on both sides: {g(ro[1])} ±0.05 deep "
        f"outside, {g(ri[1])} ±0.05 deep inside, floors Ra 1.6. No coating in the bore and on the floors.",
        f"Clamp slit 3 wide from the bore to the north end. Clamp screw: M4 × 0.7 – 6H below the slit, "
        f"hole {g(deep[2]-deep[1])} deep, 10 or more of full thread; Ø4.5 above the slit; flat "
        f"seat {g(p.H_SEAT)} above the axis of the bore, upright wall beside it at Y {g(yc-p.W_SEAT/2)}."]
    if east:
        own += [f"Arc slot {g(p.BR_SLOT)}" + f" wide, through, on R{g(p.R_BRAKE)} round the bore. Its ends are the "
            f"altitude stops. A band {g(p.BR_BAND)} wide goes round it on both sides, as deep as the recesses.",
            "The recesses run out to the edge of the part: "
            +"; ".join(f"above Z {g(z0-P[1])} from Y {g(y0-P[0])} to {g(y1-P[0])}" for y0, y1, z0 in p.BR_CUT)+"."]
    else:
        own += [f"Slots of the motor seat: all {g(p.SL_AZ[1]-p.SL_AZ[0])} longer than wide, along Y. Cut them also if "
            f"you do not buy the motor kit.", f"Relief R{g(p.RELIEF[0])} × {g(p.RELIEF[1])} deep on both sides round "
            f"Y {g(p.Y_AZ-P[0])}, Z {g(p.Z_AZ-P[1])}, and a relief 0.6 deep, 8.2 wide in the foot face above it."]
    sh = Sheet("B03E" if east else "B03W", "Cheek "+("east" if east else "west"), ALU, "A2", "1:1 (2:1)",
        "AS MACHINED, NO COATING", notes=own+[FIT])
    X0 = 152 if east else 78
    Yv = 254
    v = View(sh, s, "east" if east else "west", (X0, Yv), label="OUTER SIDE", taps=taps, first=17.0,
        label_at=(X0-52, Yv-69) if east else (X0+138, Yv-44))
    X1 = 262 if east else 372
    n = View(sh, s, "west" if east else "east", (X1, Yv), label="INNER SIDE", taps=taps, label_at=(X1+sg*60, Yv-46))
    f = View(sh, s, ((0, sg, 0), (sg, 0, 0)), (X0, 347), label="FOOT FACE, FROM BELOW", origin=(xm, 0, 0), taps=taps,
        label_at=(X0-sg*42, 335 if east else 335))
    XA = 430 if east else 444
    a = View(sh, s, ((-1, 0, 0), (0, 0, 1)), (XA, 262), 2.0, "SECTION A-A (2:1)", origin=(xm, 0, 0), cut=("Y", 0, 1),
        taps=taps, label_at=(XA, 172), thin=.01)
    b = View(sh, s, ((-1, 0, 0), (0, 0, 1)), (XA+92, 262), 2.0, "SECTION B-B (2:1)", origin=(xm, 0, 0),
        cut=("Y", yc, 1), taps=taps, label_at=(XA+92, 172), thin=.01)
    v.plane("Y", 0, "A", (0, -1, 0), short=(Yv-35, Yv+20))
    v.plane("Y", yc, "B", (0, -1, 0), short=(Yv-35, Yv+20))
    S, N = ("L", "R") if east else ("R", "L")
    ys = v.shape.bounding_box().min.Y
    yn = 28.0
    v.dim(q(0, 0), q(*B), "T", 1)
    v.dim(q(0, 0), q(yn-.02, zf+.8), "B", 0, text=g(yn))
    v.dim(q(0, 0), q(*B), S, 0)
    v.dim(q(0, 0), q(0, zf), S, 1, tol=" ±0.03", shift=0 if east else -7)
    v.dim(q(0, zf), q(0, v.shape.bounding_box().max.Z), S, 2)
    v.dim(q(0, 0), q(yc, p.H_SEAT), "T", 0)
    v.dim(q(0, 0), q(p.Y_CLAMP-P[0]-p.W_SEAT/2+2, p.H_SEAT), N, 0)
    v.dim(q(15.23 if east else 20, -1.5), q(15.23 if east else 20, 1.5), N, 1)
    if east:
        v.dim(q(0, 0), q(p.TONGUE_E[1]-P[0], zf+1), "B", 0)
        v.dim(q(ys, B[1]), q(yn, zf+1), "B", 1)
    else:
        v.dim(q(0, 0), q(ys, zf+1), "B", 0)
        v.dim(q(ys, zf+1), q(yn, zf+1), "B", 1)
    # sections
    X = lambda x, z, y=0: (sg*x, y, z)
    xI, xO = p.X_CHEEK, p.X_OUT
    o_, i_ = ("L", "R") if east else ("R", "L")
    a.dim(X(xO-ro[1], -9), X(xO, -18.5), "T", 0, tol=" ±0.05")
    a.dim(X(xI, -18.5), X(xI+ri[1], -9), "T", 1, tol=" ±0.05")
    a.dim(X(xO-ro[1], -9), X(xO-ro[1], 9), o_, 1, pre="Ø", tol=" H7", shift=9, datum="B")
    a.dim(X(xO, zf), X(xO, 0), o_, 2, tol=" ±0.03")
    a.dim(X(xI+ri[1], -ri[0]/2), X(xI+ri[1], 0), i_, 0, text=f"R{g(ri[0]/2)}")
    a.datum(X(xO-5, zf), (0, -7), "A")
    a.note(X(xI, zf+6), (sg*10, -9), "[[FLAT|0.05]]")
    a.note(X(xO-ro[1], 12.5), (sg*-15, 7), "<Ra 1.6>")
    a.note(X(xI+ri[1], 13.5), (sg*14, 9), "<Ra 1.6>")
    b.dim(X(p.X_CLAMP, zf, yc), X(xI, zf, yc), "B", 0)
    b.dim(X(xI+ri[1], -1.5, yc), X(xI+ri[1], 1.5, yc), i_, 0)
    b.dim(X(xO-5, 0, yc), X(xO-5, p.H_SEAT, yc), o_, 0)
    b.dim(X(p.X_CLAMP, deep[1], yc), X(p.X_CLAMP, deep[2], yc), o_, 1)
    b.dim(X(p.X_CLAMP-2.25, p.H_SEAT, yc), X(p.X_CLAMP+2.25, p.H_SEAT, yc), "T", 0, pre="Ø")
    b.note(X(p.X_CLAMP-1.65, deep[1]+3, yc), (20, -15), "M4 × 0.7 – 6H", "10 or more full")
    # outer side
    if east:
        R = p.R_BRAKE
        # both ends of the slot are read from the part
        arcs = [e for e in s.edges().filter_by(bd.GeomType.CIRCLE) if abs(e.radius-p.BR_SLOT/2) < 1e-3
            and abs(e.normal().X) > .99 and abs(math.hypot(e.arc_center.Y, e.arc_center.Z)-R) < .01]
        A0, *_, A1 = sorted(math.degrees(math.atan2(e.arc_center.Z, e.arc_center.Y)) for e in arcs)
        e = lambda r, k: q(r*math.cos(rad(k)), r*math.sin(rad(k)))
        v.pitch(q(0, 0), R, A0-6, A1+6)
        for k in (A0, A1):
            v.axis(q(0, 0), e(R+7, k), 0)
        n.note((xi, *e(R+p.BR_SLOT/2, 134)[1:]), (20, 33),
            f"arc slot {g(p.BR_SLOT)}"+"{+0.1|0} wide, through, on R"+g(R),
            f"centres of the ends at {A0:.2f}° and {A1:.2f}° from north",
            f"band {g(p.BR_BAND)} wide round it, {g(ri[1])} ±0.05 deep here,",
            f"{g(ro[1])} ±0.05 deep on the outer side")
    hs = holes(s, (1, 0, 0))
    hb = [h for h in hs if any(k[0] == 6.8 for k in h.steps)]
    h3 = sorted((h for h in hs if any(k[0] == T["M3"] for k in h.steps)), key=lambda h: h.at[1])
    hf = sorted((h for h in holes(s, (0, 0, 1)) if abs(h.at[0]-xm) < 1e-3), key=lambda h: -h.at[1])
    rows = []
    for h in hb+h3:
        k = min(h.steps)
        m = len(rows)+1
        rows.append([str(m), g(h.at[1]), g(h.at[2]), "side", "Ø"+g(k[0]),
            "through" if k[2]-k[1] > 14.9 else g(k[2]-k[1])+" from outside", FULL[taps[k[0]]],
            "full" if m == 1 else "7 or more"])
        v.mark(h.at, str(m), major(taps[k[0]])/2, 90)
    for h in hf:
        k = h.steps[0]
        m = len(rows)+1
        rows.append([str(m), g(h.at[1]), "–", "foot", "Ø"+g(k[0]), g(k[2]-k[1]), FULL["M6"], "13 or more"])
        f.mark(h.at, str(m), 3, 0)
    sh.table(400 if east else 392, 404, "HOLES, FROM THE AXIS OF THE PIVOT BORE (DATUM B)",
        ["No.", "Y", "Z", "face", "drill", "depth", "thread", "thread length"], rows)
    f.dim((xi, feet[-1], zf), (xm, feet[-1], zf), N, 0)
    f.dim((xi, feet[-1], zf), (xo, feet[-1], zf), N, 1)
    base = bd.Pos(0, -P[0], -P[1]) * M.round_inside(M.ext_x(M.cheek_outline(east), p.X_CHEEK, p.X_OUT), "X", 5.0, "B03")
    if east:
        iso(sh, s, (350, 376), .45, (1, .9, .8))
        outline_table(sh, base, "X", 45, "OUTLINE BEFORE RECESSES AND SLIT (1:2)", (292, 122), .5, (330, 160),
            split=12, ax=("Y", "Z"), label_at=(268, 93))
        sh.write_notes(22, 170, 190)
    else:
        ym, zm = p.Y_AZM-P[0], p.Z_AZM-P[1]
        l = p.SL_AZ
        mid = (l[0]+l[1])/2
        C = View(sh, s, ((0, -1, 0), (1, 0, 0)), (X0, 158), 1.0, "SECTION C-C", origin=(-p.X_FOOT, 0, 0),
            cut=("Z", zm, 1), taps=taps, label_at=(X0+100, 142), thin=.01)
        v.plane("Z", zm, "C", (0, 0, -1), ext=26)
        k = p.W_PASS/2
        C.dim((xo, ym+l[0]-k, zm), (xo, ym+l[1]+k, zm), "B", 0)
        h = p.D_BOSS/2
        C.dim((xi, ym+l[0]-h, zm), (xi, ym+l[1]+h, zm), "T", 0, shift=20)
        C.dim((xi, 0, zm), (xi, ym+mid, zm), "T", 1, half=(0, k+(l[1]-l[0])/2))
        kw, kd, (ky, kz) = p.GROOVE_AZ
        n.dim(w(ym+ky-kw/2, 15), w(ym+ky+kw/2, 15), "T", 0, shift=-16)
        n.dim(w(0, 0), w(ym+ky, 15), "T", 1)
        n.note(w(ym+ky-kw/2, 12), (-28, 28), f"groove {g(kw)} wide, {g(kd)} deep, open to the top.",
            "Its centre line:", f"from Y {g(ym)}, Z {g(zm)}", f"to Y {g(ym+ky)}, Z {g(zm+kz)},", "then straight up")
        sl = []
        for m, (yy, zz, wd, dp) in enumerate([(ym, zm, p.W_PASS, "through"),
            (ym, zm, p.D_BOSS, f"{g(p.BOSS_DEEP)} from inside")]+[
            (ym+a_, zm+b_, x_, d_) for a_, b_ in p.MS_AZ for x_,
            d_ in ((p.SLOT_M3, "through"), (p.HEAD_M3, f"{g(p.SEAT_AZ)} from outside"))]):
            sl.append(["abcdef"[m], g(yy+mid), g(zz), g(wd)+("{+0.1|0}" if m == 1 else ""), g(wd+l[1]-l[0]), dp])
            z = n if m == 1 else v
            r_ = wd/2
            for e in (yy+l[0]-r_, yy+l[1]+r_):
                z.need(((xi if m == 1 else xo), e, zz), "slot "+"abcdef"[m])
        for m, i in ((0, "a, b"), (2, "c, d"), (4, "e, f")):
            v.mark(q(float(sl[m][1]), float(sl[m][2])), i, 0 if m == 0 else 5, 90)
        sh.table(255, 192, "SLOTS WITH ROUND ENDS, MIDDLES FROM DATUM B", ["", "Y", "Z", "width", "length", "depth"],
            sl, pitch=5.2)
        iso(sh, s, (330, 372), .45, (-1, -.9, .8))
        outline_table(sh, base, "X", 45, "OUTLINE BEFORE RECESSES AND SLIT (1:2)", (300, 115), .5, (336, 145), split=8,
            ax=("Y", "Z"), label_at=(280, 90))
        sh.write_notes(22, 128, 200)
    return [sh]


def b04():
    s = bare(M.b04)
    H = p.H_FL
    X = p.X_CRADLE
    bn, bu = p.BR_NU
    yr = -p.S_RA
    a_, au = p.A_N, p.A_U
    u0 = H-p.T_PLATE
    xs0, xs1, sn = p.FORK_SLOT
    fx, fn = p.FORK[:2]
    uf = p.FLOOR[0][2]
    xi = X-p.T_WALL
    ym = -42
    cr = min((e.radius, e.arc_center.X, e.arc_center.Y) for e in s.edges().filter_by(bd.GeomType.CIRCLE)
        if 3.5 < e.radius < 5.5 and abs(e.normal().Z) > .99 and abs(e.radius-4) > 1e-3 and e.length < 3*e.radius)
    taps = {T["M12"]: "M12", T["M10"]: "M10", T["M4"]: "M4"}
    name = "Cradle"
    hz, hx = holes(s, (0, 0, 1)), holes(s, (1, 0, 0))
    s1 = Sheet("B04", name, ALU, "A2", "1:1", "AS MACHINED, NO COATING", "1 / 2",
        [STEPN, EDGE+" In the inside corners of the top outline, a chamfer that follows the R6 is good.",
        "Datum A: common axis of the two counterbores Ø16.04 (pivot axis). All positions are measured from it and from "
        "the middle of the part in X (datum M). Z up, Y as in the top view.", POS,
        "Top face (datum B): flat 0.05. No coating in the counterbores and in the Ø14 bore.",
        f"RA axis of the mount: X 0, Y {g(yr)}. The six holes Ø5.5 lie round it at X, Y = (0, ±20) and (±6.75, "
        f"±11.69). The three pin holes lie round it on R{g(p.PIN_R)}.",
        f"Inside corners: R6 in the deep channel, but R{g(cr[0])} in one corner (centre X {g(cr[1])}, Y {g(cr[2])}). R3 at "
        f"the outline of the side walls.", FIT])
    v = View(s1, s, "top", (92, 296), label="TOP VIEW", origin=(0, ym, 0), taps=taps, label_at=(60, 196))
    a = View(s1, s, ((0, 0, 1), (0, 1, 0)), (206, 296), label="SECTION A-A", origin=(0, ym, 0), cut=("X", 0, -1),
        taps=taps, label_at=(206, 206), thin=.01)
    b = View(s1, s, "bottom", (322, 296), label="VIEW FROM BELOW", origin=(0, ym, 0), taps=taps, label_at=(322, 206))
    t = lambda x, y, z=H: (x, y, z)
    v.plane("X", 0, "A", (1, 0, 0), ext=3)
    v.dim(t(0, 0), t(-X, 18.5), "L", 0)
    v.dim(t(0, 0), t(-X, -73.5), "L", 0)
    v.dim(t(0, 0), t(fx, -fn), "L", 1)
    v.dim(t(0, 0), t(X, -sn), "R", 0)
    v.dim(t(0, 0), t(X, yr), "R", 1, half=(0, 20))
    v.axis(t(-X, 0), t(X, 0))
    v.axis(t(-26, yr), t(26, yr))
    v.dim(t(-X, 18.5), t(X, 18.5), "T", 2)
    v.dim(t(0, -fn), t(fx, -fn), "B", 0)
    v.dim(t(0, -fn), t(xs0, -fn), "B", 1)
    v.dim(t(0, -fn), t(xs1, -fn), "B", 2)
    q = lambda y, z: (0, y, z)
    a.dim(q(-73.5, u0), q(-73.5, H), "B", 0)
    a.dim(q(10, uf), q(10, H), "T", 0)
    a.dim(q(-73.5, 0), q(-73.5, H), "B", 1, text=f"{g(H)} from datum A")
    a.dim(q(0, 0), q(-52, uf), "L", 0)
    a.dim(q(0, 0), q(10, uf), "L", 0)
    a.axis(q(0, -4), q(0, 4), 1)
    a.axis(q(-4, 0), q(4, 0), 1)
    a.note(q(-60, H), (12, -9), "[[FLAT|0.05]]")
    a.datum(q(-4, H), (8, 0), "B")
    b.dim((-xi, 10, uf), (xi, 10, uf), "T", 0)
    b.note((-6.75-p.D_HEAD/2, yr-11.69, p.U_HEAD), (34, 0), f"2 × pocket {g(p.D_HEAD)} wide,",
        "round every three holes Ø5.5,", f"floor {g(H-p.U_HEAD)} below the top face")
    grp = lambda h: ({5.5: 1, p.D_PIN_HOLE: 2, T["M4"]: 3}[round(min(h.steps)[0], 3)], h.at[1], h.at[0])
    hz.sort(key=grp)
    rows = []
    for n, h in enumerate(hz, 1):
        d, lo, hi = min(h.steps)
        v.mark(h.at, str(n), d/2, 45)
        k = grp(h)[0]
        rows.append([str(n), g(h.at[0]), g(h.at[1]), "Ø"+g(d)+("{+0.05|0}" if k == 2 else ""),
            {1: "through, into the pocket", 2: g(hi-lo), 3: "through, into the Ø14 bore"}[k],
            FULL["M4"] if k == 3 else "–"])
    s1.table(400, 404, "HOLES IN THE TOP FACE, FROM DATUMS A AND M", ["No.", "X", "Y", "drill", "depth", "thread"],
        rows, pitch=5.0)
    iso(s1, s, (464, 290), .56, (1, -1, .9))
    iso(s1, s, (539, 290), .56, (1, -1, -.9), "FROM BELOW")
    outline_table(s1, s, "Z", H-.5, "OUTLINE OF THE TOP FACE (1:2)", (440, 190), .5, (474, 220), label_at=(440, 126))
    b.dim((X, 0, 0), (p.FORK[0]+3, -p.FORK[3], 0), "L", 0)
    s1.write_notes(22, 164, 350)
    # sheet 2
    s2 = Sheet("B04", name, ALU, "A2", "1:1 (2:1)", "AS MACHINED, NO COATING", "2 / 2",
        [f"Pivots, both sides alike: M12 through the wall. Counterbore Ø16.04 from outside, {g(p.SEAT)} deep, for the "
        f"hardened ring.", f"Arc brake, east side only: M10 through the wall. Counterbore Ø12.04 from "
        f"outside, {g(p.SEAT)} deep, for the shoulder screw.",
        "The floors of these three counterbores are square to datum A within 0.03. The two counterbores Ø16.04 lie on "
        "one line within 0.05, the two M12 threads on the same axis.", "Notes of sheet 1 apply too."])
    e = View(s2, s & M.box(1, 60, -200, 100, -60, 60), "east", (98, 352), label="EAST SIDE", origin=(0, ym, 0),
        taps=taps, label_at=(60, 308), first=17.0, full=s)
    w = View(s2, s, "west", (290, 352), label="WEST SIDE", origin=(0, ym, 0), taps=taps, label_at=(335, 312))
    E = lambda y, z: (X, y, z)
    W = lambda y, z: (-X, y, z)
    e.dim(E(0, 0), E(-a_, au), "T", 0)
    e.dim(E(0, 0), E(-bn, bu), "B", 0)
    e.dim(E(0, 0), E(0, H), "R", 0)
    e.dim(E(0, 0), E(-a_, au), "L", 0)
    e.dim(E(0, 0), E(-bn, bu), "R", 0)
    e.dim(E(0, 0), E(-34, bu-p.BR_BOSS), "R", 1)
    w.dim(W(0, 0), W(0, H), "L", 0)
    for n, (h, y, z) in enumerate(((None, 0, 0), (None, -bn, bu), (None, -a_, au))):
        e.mark(E(y, z), "PQR"[n], (8, 6, 7)[n], 45)
    w.mark(W(0, 0), "P", 8, 45)
    c = View(s2, s, "front", (118, 212), 2.0, "SECTION B-B (2:1), PIVOTS", cut=("Y", 0, -1), taps=taps,
        label_at=(118, 152), thin=.01)
    d = None
    half = s & M.box(5, 60, -200, 100, -60, 60)
    d = View(s2, half, "front", (218, 212), 2.0, "SECTION C-C (2:1), EAST OF HOLE 5", cut=("Y", -bn, -1), taps=taps,
        label_at=(262, 152), thin=.01, full=s)
    f = View(s2, s, "front", (330, 212), 2.0, "SECTION D-D (2:1)", cut=("Y", -a_, -1), taps=taps, label_at=(381, 172),
        thin=.01)
    e.plane("Y", 0, "B", (0, 1, 0), ext=4)
    e.plane("Y", -bn, "C", (0, 1, 0), ext=4)
    e.plane("Y", -a_, "D", (0, 1, 0), ext=4)
    r = p.D_SHOULDER/2+.02
    rb = p.BR_D/2+.02
    Y = lambda x, z, y=0: (x, y, z)
    se = p.SEAT
    c.dim(Y(-X, -r), Y(-X, r), "L", 0, pre="Ø", tol="{+0.03|0}", datum="A")
    c.dim(Y(-X, r), Y(-X+se, r), "T", 0)
    c.dim(Y(X-se, r), Y(X, r), "T", 0)
    c.dim(Y(-X, 18), Y(X, 18), "T", 1)
    c.dim(Y(-X, -10), Y(-xi, -10), "B", 0)
    c.dim(Y(-xi, -10), Y(xi, -10), "B", 0)
    c.dim(Y(X, -r), Y(X, r), "R", 0, pre="Ø", tol="{+0.03|0}")
    c.note(Y(-32, -5.1), (14, -8), "M12 × 1.75 – 6H", "both sides")
    yb = -bn
    d.dim(Y(X, bu-rb, yb), Y(X, bu+rb, yb), "R", 0, pre="Ø", tol="{+0.03|0}", h=2.6)
    d.dim(Y(X-se, bu+rb, yb), Y(X, bu+rb, yb), "T", 0)
    d.note(Y(32, bu-4.25, yb), (-20, -12), "M10 × 1.5 – 6H", right=False)
    d.dim(Y(9, p.U_HEAD, yb), Y(9, H, yb), "L", 0)
    d.note(Y(X-se, bu-5, yb), (14, -16), "[[SQUARE|0.03|A]]", "also at both pivots")
    ya = -a_
    f.dim(Y(X, au-7, ya), Y(X, au+7, ya), "R", 0, pre="Ø", tol=" H7")
    f.dim(Y(fx, H, ya), Y(X, H, ya), "T", 2)
    f.dim(Y(xs0, H, ya), Y(xs1, H, ya), "T", 0)
    f.dim(Y(p.GRUB_X[0], H, ya), Y(p.GRUB_X[1], H, ya), "T", 1)
    f.note(Y(36+1.65, 19, ya), (16, 3), "2 × M4 × 0.7 – 6H")
    f.dim(Y(fx, -2, ya), Y(fx, H, ya), "L", 0)
    rows = [["P", "both", "0", "0", "Ø"+g(T["M12"]), FULL["M12"], "Ø16.04{+0.03|0} × "+g(se)],
        ["Q", "east", g(-bn), g(bu), "Ø"+g(T["M10"]), FULL["M10"], "Ø12.04{+0.03|0} × "+g(se)],
        ["R", "fork", g(-a_), g(au), "Ø14 H7", "–", "–"]]
    for h, k in ((next(h for h in hx if abs(h.at[1]) < .01), 0), (next(h for h in hx if abs(h.at[1]+bn) < .01), 1),
        (next(h for h in hx if abs(h.at[1]+a_) < .01), 2)):
        if abs(h.at[1]-float(rows[k][2])) > .006 or abs(h.at[2]-float(rows[k][3])) > .006 or "Ø"+g(
            min(h.steps)[0]) != rows[k][4].split(" ")[0]:
            s2.problems.append("table of the cross holes does not agree with the model")
    s2.table(400, 404, "CROSS HOLES, ALONG X, FROM DATUM A", ["", "side", "Y", "Z", "drill", "thread", "counterbore"],
        rows, pitch=5.4)
    outline_table(s2, s, "X", X-se-.3, "EAST WALL (1:2)", (445, 352), .5, (480, 372), ax=("Y", "Z"),
        title="OUTLINE, EAST WALL", label_at=(425, 332))
    outline_table(s2, s, "X", -32, "WEST WALL (1:2)", (445, 288), .5, (480, 300), ax=("Y", "Z"),
        title="OUTLINE, WEST WALL", label_at=(435, 269))
    s2.write_notes(22, 130, 350)
    return [s1, s2]


def b05():
    s = bare(M.b05)
    t = p.YOKE_T/2
    XM, VM = p.X_M, p.V_M
    a_, b_ = p.SL_ALT
    mid = (a_+b_)/2
    L = a_-b_
    (nx, nv), (sx, sv) = p.MS_ALT
    xs = p.X_S
    XX = p.YOKE_X
    v0, v1 = p.YOKE_V
    cc = p.YOKE_CUT
    taps = {T["M3"]: "M3"}
    rc, rf = [max(e.radius for e in s.edges() if e.geom_type == bd.GeomType.CIRCLE and abs(e.center().X-x) < 1e-3
        and abs(e.center().Y) < 1e-3 and e.bounding_box().size.X < 1e-3) for x in (XX, XX-2.7)]
    sh = Sheet("B05", "Yoke", ALU, "A2", "2:1", "AS MACHINED, NO COATING",
        notes=[STEPN, EDGE, "All positions are measured from the axis of the bore Ø12 H7 in X and from the line of "
        "the two cone seats in Y (datum A). X is positive to the right in the top view. The middle of the part is at "
        "X -25.", POS,
        f"Cone seats in both ends: Ø{g(2*rc)} × 90°, {g(rc-rf)} deep to a flat Ø{g(2*rf)}, in the middle of the "
        f"thickness, on one line within 0.05, Ra 1.6.", "Both large faces are bearing seats round the bore Ø12 H7: "
        "square to it within 0.05.", f"Slots of the motor seat: all {g(L)} longer than wide, along "
        f"X. Cut them also if you do not buy the motor kit.",
        "Only the north slot c has a counterbore. The wall beside it is thin: do not cut the counterbore wider.",
        FIT])
    v = View(sh, s, "bottom", (130, 326), 2.0, "VIEW FROM BELOW (SIDE OF THE COUNTERBORE)", taps=taps,
        label_at=(130, 234), first=16.0)
    u = View(sh, s, "top", (380, 286), 2.0, "TOP VIEW", taps=taps, label_at=(380, 214))
    xc = XM+mid+nx
    a = View(sh, s, "back", (130, 202), 2.0, "SECTION A-A", cut=("Y", 0, 1), taps=taps, label_at=(130, 180), thin=.01)
    b = View(sh, s, ((0, 0, -1), (0, 1, 0)), (262, 326), 2.0, "SECTION B-B", cut=("X", xc, 1), taps=taps,
        label_at=(262, 266), thin=.01)
    B = lambda x, y: (x, y, -t)
    v.plane("Y", 0, "A", (0, -1, 0), ext=26)
    v.plane("X", xc, "B", (-1, 0, 0), ext=4)
    v.dim(B(xs, 0), B(-XX, 0), "B", 1)
    v.dim(B(xs, 0), B(XX, 0), "B", 1)
    v.dim(B(-XX, 0), B(XX, 0), "B", 2)
    v.dim(B(xs, 0), B(XM+mid, VM), "B", 0, half=(0, (p.D_BOSS+L)/2))
    v.dim(B(0, v0), B(0, 0), "R", 0)
    v.dim(B(0, 0), B(0, v1), "R", 0)
    v.dim(B(0, v0), B(0, v1), "R", 1)
    v.dim(B(xs, 0), B(xc, VM+nv), "T", 0, half=(0, (p.SLOT_M3+L)/2))
    v.note(B(XX-cc/2, v0+cc/2), (-14, -14), f"2 × {g(cc)} × 45°", right=False)
    v.note(B(xs+6*math.cos(rad(60)), 6*math.sin(rad(60))), (-22, 24), "Ø12 H7", right=False)
    k = p.D_BOSS/2
    u.dim((XM+b_-k, VM, t), (XM+a_+k, VM, t), "B", 0)
    u.note((XM, VM+k, t), (18, 34), f"slot {g(p.D_BOSS)}"+"{+0.1|0} wide, through", check=False)
    Z = lambda x, z: (x, 0, z)
    a.dim(Z(XX, -t), Z(XX, t), "L", 0)
    a.note(Z(-XX+1.4, rc-1.4), (18, 14), f"Ø{g(2*rc)} × 90°, both ends  [[=A]]", "[[COAX|Ø0.05]] one seat to the other  <Ra 1.6>",
        check=False)
    a.axis(Z(-XX, 0), Z(XX, 0))
    e = p.HEAD_M3/2
    c = p.SLOT_M3/2
    Q = lambda y, z: (xc, y, z)
    b.dim(Q(VM+nv-e, -t), Q(VM+nv-e, -t+p.SEAT_ALT[0]), "T", 1)
    b.dim(Q(v1, 0), Q(VM+nv+e, 0), "R", 0, text=g(v1-VM-nv-e))
    b.dim(Q(VM+nv-e, 0), Q(VM+nv+e, 0), "R", 1)
    b.dim(Q(0, 0), Q(VM+nv, 0), "L", 0)
    b.dim(Q(VM+sv, 0), Q(0, 0), "L", 0)
    sl = [["a", g(XM+mid-xs), g(VM), g(p.D_BOSS)+"{+0.1|0}", g(p.D_BOSS+L), "through"],
        ["b", g(xc-xs), g(VM+nv), g(p.SLOT_M3), g(p.SLOT_M3+L), "through"],
        ["c", g(xc-xs), g(VM+nv), g(p.HEAD_M3), g(p.HEAD_M3+L), g(p.SEAT_ALT[0])+" from below"],
        ["d", g(XM+mid+sx-xs), g(VM+sv), g(p.SLOT_M3), g(p.SLOT_M3+L), "through"]]
    for r in sl:
        w = float(r[3].split("{")[0])/2
        for q in (XM+a_, XM+b_):
            v.need(B(q+float(r[1])+xs-XM-mid+(w if q > XM else -w), float(r[2])), "slot "+r[0])
    v.mark(B(XM+mid, VM), "a", 0, 90, 3)
    v.mark(B(xc, VM+nv), "b, c", 5, 180, 3)
    v.mark(B(xc, VM+sv), "d", 3.6, 90, 3)
    hs = sorted(holes(s, (0, 0, 1)), key=lambda h: -min(h.steps)[0])
    rows = []
    for n, h in enumerate(hs, 1):
        k = min(h.steps)
        v.mark(h.at, str(n), k[0]/2, 45 if n > 1 else 225, 3)
        rows.append([str(n), g(h.at[0]-xs), g(h.at[1]), "Ø"+g(k[0])+(" H7" if n == 1 else ""),
            "through" if k[2]-k[1] > 11.9 else g(k[2]-k[1])+" from below", "–" if n == 1 else FULL["M3"],
            "–" if n == 1 else "7"])
    x, y = sh.table(440, 404, "HOLES", ["No.", "X", "Y", "drill", "depth", "thread", "full"], rows)
    sh.table(440, 372, "SLOTS WITH ROUND ENDS, MIDDLES", ["", "X", "Y", "width", "length", "depth"], sl, pitch=5.2)
    iso(sh, s, (520, 292), .85, (-1, -1, -.9))
    sh.write_notes(22, 158, 350)
    return [sh]


def turned_notes(*own):
    return ["The STEP file gives the shape. Threads are plain holes or cylinders there: this sheet gives threads, "
        "depths, fits and roughness.", *own, "Break all edges 0.2 to 0.3 where no chamfer is drawn. No burrs in the "
        "threads."]+([FIT] if any("Ø1" in q and ("h" in q or "f7" in q) for q in own) else [])


def b06(cuts=False):
    H = p.HUB
    move = bd.Pos(-p.X_S, 0, 0)
    s = move * M.b06(cuts)
    q0, q1 = H["m12"]
    zs, ws = H["slit"]
    f0, f1 = H["fl"]
    taps = {T["M6"]: "M6"}
    up_ = lambda z: g(z-f1)
    P = lambda x, z: (x, 0, z)
    rj, rf, rs, rt = H["d_j"]/2, H["d_fl"]/2, H["d_seat"]/2, H["d_top"]/2
    own = ["Turned part. Heights are measured from the top face of the flange (datum B).",
        f"M12 × 1 – 6g outside from height {up_(q0)} to {up_(q1)}. Below it Ø12 h6 down to the flange. In the STEP "
        f"file both are one cylinder Ø12.", f"M6 × 1 – 6H inside from the top down to "
        f"height {up_(H['thr0'])}: {g(H['top']-H['thr0'])} long. Below it a bore Ø{g(H['bore'])}.",
        "All round faces on one axis (datum A) within 0.03. The four drawn chamfers are 0.5 × 45°."]
    own += [f"Two crossed saw cuts {g(ws)} wide, {g(H['top']-zs)} deep from the top. Make them last. Then clean the M6 "
        f"thread with a tap."] if cuts else ["Two crossed saw cuts at the top are made later by the builder. If the "
        "shop makes them: use the drawing and the file \"with saw cuts\"."]
    sh = Sheet("B06"+("S" if cuts else ""), "Altitude hub"+(", with saw cuts" if cuts else ""), BRASS, "A3", "2:1",
        "AS MACHINED, NO COATING", notes=turned_notes(*own))
    v = View(sh, s, "front", (110, 186), 2.0, "SECTION A-A", cut=("Y", 0, -1), taps=taps, label_at=(110, 108),
        thin=0 if cuts else .01)
    w = View(sh, s, "top", (250, 186), 2.0, "TOP VIEW", taps=taps, label_at=(250, 138))
    w.plane("Y", 0, "A", (0, 1, 0), ext=4)
    if cuts:
        v.axis(P(0, H["bot"]), P(0, H["top"]))
    for sg in (1, -1):
        sh.line(v.pt(P(sg*(rj-.6134), q0)), v.pt(P(sg*(rj-.6134), q1)), THIN)
        sh.line(v.pt(P(sg*(rj-.6134), q0)), v.pt(P(sg*rj, q0)), THICK)
    v.dim(P(rf, f1), P(rj, q0), "R", 0, check=False)
    v.dim(P(rf, f1), P(rj, q1), "R", 1)
    v.dim(P(rf, f1), P(rt, H["top"]), "R", 2)
    v.dim(P(rf, f0), P(rf, f1), "R", 0)
    v.dim(P(rs, H["bot"]), P(rf, f1), "R", 1)
    v.dim(P(-rf, H["bot"]), P(-rf, H["top"]), "L", 2)
    v.dim(P(-3.3, H["thr0"]), P(-rt, H["top"]), "L", 1)
    v.dim(P(-rt, H["top"]), P(rt, H["top"]), "T", 0, pre="Ø", tol=" h9")
    v.dim(P(-rf, f0), P(rf, f0), "B", 1, pre="Ø")
    v.dim(P(-rs, H["bot"]), P(rs, H["bot"]), "B", 0, pre="Ø", tol=" h9")
    v.note(P(rj, (q0+q1)/2), (52, 14), "M12 × 1 – 6g")
    v.note(P(rj, -6), (52, 2), "Ø12 h6  [[=A]]")
    v.note(P(-11.4, f1), (-42, 16), "[[SQUARE|0.02|A]]", "<Ra 1.6>", right=False)
    v.datum(P(-8.6, f1), (0, 6), "B")
    v.note(P(2.5, 17 if cuts else 23), (58, 38 if cuts else 26), "M6 × 1 – 6H")
    v.note(P(3.3, -20), (50, -12), "Ø"+g(H["bore"]))
    if cuts:
        w.dim((-ws/2, -4.9, H["top"]), (ws/2, -4.9, H["top"]), "B", 0)
        w.dim((4.9, -ws/2, H["top"]), (4.9, ws/2, H["top"]), "R", 1)
        v.dim(P(-rt, zs), P(-rt, H["top"]), "L", 0)
    iso(sh, s, (355, 200), 1.1)
    sh.write_notes(22, 88, 200)
    return [sh]


def b07():
    s = bd.Pos(-p.X_S, 0, 0) * M.b07()
    x0, x1 = p.FORK[0]+.5-p.X_S, p.X_CRADLE-.5-p.X_S
    r = p.D_A/2
    zh = p.W_HEAD
    taps = {T["M6"]: "M6"}
    P = lambda x, z: (x, 0, z)
    sh = Sheet("B07", "Cross pin", BRASS, "A3", "3:1", "AS MACHINED, NO COATING",
        notes=turned_notes("Fit of the pin: Ø14 f7. The round flat Ø12 is the seat of a screw head. It is square to "
        "the M6 thread within 0.03.", "The part may also be made from ground silver steel Ø14 h8. Do not use a drawn "
        "bar."))
    v = View(sh, s, "front", (100, 190), 3.0, "SECTION A-A", cut=("Y", 0, -1), taps=taps, label_at=(100, 135), thin=.01)
    t = View(sh, s, "top", (252, 190), 3.0, "TOP VIEW", taps=taps, label_at=(252, 150))
    t.plane("Y", 0, "A", (0, 1, 0), ext=4)
    v.axis(P(x0, 0), P(x1, 0))
    v.dim(P(0, -r), P(x0, -r), "B", 0)
    v.dim(P(0, -r), P(x1, -r), "B", 0)
    v.dim(P(x0, -r), P(x1, -r), "B", 1)
    v.dim(P(x0, -r+.01), P(x0, r-.01), "L", 0, pre="Ø", tol=" f7", text=f"Ø{g(p.D_A)} f7")
    v.dim(P(x1, 0), P(6, zh), "R", 0)
    v.dim(P(-6, zh), P(6, zh), "T", 0, pre="Ø")
    v.note(P(2.5, -4), (46, -10), "M6 × 1 – 6H, through  [[=A]]")
    v.note(P(4.5, zh), (46, 26), "[[SQUARE|0.03|A]]")
    v.note(P(x1-.25, r-.25), (20, 14), "0.5 × 45°, both ends", check=False)
    iso(sh, s, (362, 200), 1.7)
    sh.write_notes(22, 98, 200)
    return [sh]


def b08(slit=False):
    V = p.V_NUT
    z1 = V["z_out"]
    z0 = z1-(V["r_out"]-V["r_in"])*math.tan(rad(p.V_ANGLE))
    s = bd.Pos(-p.X_NUT, -p.Y_AZ, -z0) * M.b08(slit=slit)
    zs, zc, zm, zt = (q-z0 for q in p.NUT_Z)
    za = p.Z_AZ-z0
    dn = p.NUT_AXIAL-z0
    ri, ro, rn = V["r_in"], V["r_out"], p.NUT_R
    taps = {T["M6"]: "M6"}
    if slit:
        taps[T["M3"]] = "M3"
    P = lambda x, z, y=0: (x, y, z)
    own = ["Turned part with cross holes. Heights are measured from the bottom face.",
        f"M6 from below: drill {g(dn)} deep to the full diameter, not deeper (the cross thread is just above it), 4.9 "
        f"full thread or more.", "Cross thread M6: its axis meets the axis of the part (datum A) within 0.05 and is "
        "square to it within 0.05.", f"Cone: {g(p.V_ANGLE)}° to the bottom face (120° in all), Ra 1.6."]
    own += [f"Slit {g(p.NUT_SLIT)} wide along the cross thread, from the top down to height {g(zc)}. Square to it at "
        f"height {g(zm)}: M3 in the north half, Ø3.4 in the south half. Flat 1 deep on the south side, from "
        f"height {g(zm-3.2)} to the top."] if slit else [
        "A slit and a pinch screw are made later by the builder. If the shop makes them: use the drawing and the file "
        "\"with slit\"."]
    sh = Sheet("B08"+("S" if slit else ""), "Azimuth cross nut"+(", with slit" if slit else ""), BRASS, "A3", "3:1",
        "AS MACHINED, NO COATING", notes=turned_notes(*own))
    v = View(sh, s, "front", (95, 170), 3.0, "SECTION A-A", cut=("Y", 0, -1), taps=taps, first=17.0,
        label_at=(95, 108), thin=0 if slit else .01, full=None if not slit
        else bd.Pos(-p.X_NUT, -p.Y_AZ, -z0) * M.b08(slit=False))
    e = View(sh, s, "west", (215, 170), 3.0, "SIDE VIEW FROM THE WEST", taps=taps, label_at=(215, 141))
    v.dim(P(-ro, 0), P(-ro, za), "L", 1, tol=" ±0.05", half=(0, T["M6"]/2), check=not slit)
    v.dim(P(ro, 0), P(ro, z1-z0), "R", 0)
    v.dim(P(ro, 0), P(ro, zs), "R", 1)
    v.dim(P(-ro, 0), P(-rn, zt), "L", 2)
    v.dim(P(-ri, 0), P(ri, 0), "B", 0, pre="Ø")
    v.dim(P(-ro, zs), P(ro, zs), "T", 1, pre="Ø")
    v.dim(P(-rn, zt), P(rn, zt), "T", 0, pre="Ø", datum="A")
    v.dim(P(-2.5, dn), P(-2.5, 0), "L", 0)
    v.note(P(2.5, 3), (32, -48), "M6 × 1 – 6H, from below")
    e.plane("Y", 0, "A", (0, 1, 0), ext=4)
    e.note((-rn, 2.5, za), (-26, 14), "M6 × 1 – 6H, through", "[[POS|0.05|A]]  [[SQUARE|0.05|A]]", right=False,
        check=False)
    v.note(P((ri+ro)/2, (z1-z0)/2), (34, -23), f"{g(p.V_ANGLE)}°  <Ra 1.6>", check=False)
    if slit:
        c = View(sh, s, ((0, -1, 0), (0, 0, 1)), (335, 170), 3.0, "SECTION B-B", cut=("X", 0, -1), taps=taps,
            label_at=(335, 141), thin=.01)
        v.plane("X", 0, "B", (1, 0, 0), ext=4)
        Q = lambda y, z: (0, y, z)
        c.dim(Q(p.NUT_SLIT/2, zt), Q(-p.NUT_SLIT/2, zt), "T", 0, shift=-9)
        c.dim(Q(6, 0), Q(6, zc), "L", 0)
        c.dim(Q(6, 0), Q(6, zm), "L", 1)
        c.dim(Q(0, zt), Q(-rn+1, zt), "T", 1)
        c.dim(Q(-ri, 0), Q(-rn+1, zm-3.2), "R", 0)
        c.note(Q(3.5, zm+1.25), (-14, 26), "M3 × 0.5 – 6H", right=False)
        c.note(Q(-3, zm-1.7), (37, -10), "Ø3.4")
    iso(sh, s, (268, 104) if slit else (345, 195), 1.2 if slit else 2.0)
    sh.write_notes(22, 96, 200)
    return [sh]


# ---------------------------------------------------------------- side parts: not needed for the base itself
OPTION = "Optional part. "


def b10():
    s = A.b10()
    t = A.T_PLATE
    taps = {A.DRILL_M3: "M3"}
    r = A.D_PLATE/2
    u = polz(1, A.A_PEG)
    X = lambda x, y=0, z=t: (x, y, z)
    sh = Sheet("B10", "Tripod adapter EQ5-EQ6", ALU, "A2", "1:1 (2:1)", "AS MACHINED",
        notes=[OPTION+"Measure your tripod head before you order: no drawing of the maker was found.", STEPN,
        "Break all edges 0.2 to 0.4. Chamfer 0.8 × 45° on the rim of both faces.",
        "All positions are measured from the axis of the plate (datum B).", POS, "Both faces flat within 0.05.",
        f"Peg slot at {g(A.A_PEG)}°: {g(A.W_PEG)} wide, through, round inner end centred on R{g(A.R_PEG)}, open to "
        f"the rim. From below on the same axis a relief {g(A.W_NUT)} wide, {g(A.H_NUT)} deep."])
    v = View(sh, s, "top", (110, 215), label="TOP VIEW", taps=taps, label_at=(70, 130))
    b = View(sh, s, "bottom", (275, 215), label="VIEW FROM BELOW", taps=taps, label_at=(275, 130))
    a = View(sh, s, ((0, 1, 0), (0, 0, 1)), (158, 335), 2.0, "SECTION A-A (2:1)", cut=("X", 0, 1), taps=taps,
        label_at=(158, 311), thin=.01)
    v.plane("X", 0, "A", (-1, 0, 0), ext=5)
    v.angle(X(0), 72, A.A_PEG, 360, legs=(48, 62))
    v.axis(X(0), X(66*u[0], 66*u[1]), 0)
    v.pitch(X(0), p.R_EQ)
    v.pitch(X(0), A.R_M3, 60, 300)
    n = (-u[1], u[0])
    w = A.W_PEG/2
    k = A.W_NUT/2
    v.note(X(50*u[0]-w*n[0], 50*u[1]-w*n[1]), (16, -20), f"slot {g(A.W_PEG)} wide, through",
        f"end centre on R{g(A.R_PEG)}")
    b.note((50*u[0]-k*n[0], 50*u[1]-k*n[1], 0), (6, -36), f"relief {g(A.W_NUT)} wide, {g(A.H_NUT)} deep")
    Y = lambda y, z: (0, y, z)
    a.dim(Y(-A.D_BORE/2, 0), Y(A.D_BORE/2, 0), "B", 0, pre="Ø")
    a.dim(Y(-A.D_SEAT/2, t), Y(A.D_SEAT/2, t), "T", 0, pre="Ø", datum="B")
    a.dim(Y(-r, 5), Y(r, 5), "T", 1, pre="Ø")
    a.dim(Y(-r, 0), Y(-r, t), "L", 0)
    a.dim(Y(A.D_SEAT/2, t-A.H_SEAT), Y(A.D_SEAT/2, t), "R", 1)
    a.dim(Y(43+5.5, 0), Y(43+5.5, A.H_CB6), "R", 0)
    a.note(Y(52, t), (12, 14), "[[FLAT|0.05]]")
    a.note(Y(32, 0), (8, -12), "[[FLAT|0.05]]")
    hs = sorted(holes(s, (0, 0, 1)), key=lambda h: (-max(q[0] for q in h.steps), math.hypot(*h.at[:2]) > 30,
        math.degrees(math.atan2(h.at[1], h.at[0])) % 360))
    rows = []
    hs.sort(key=lambda h: (round(math.hypot(*h.at[:2])) not in (0,), round(math.hypot(*h.at[:2])) != 43,
        math.degrees(math.atan2(h.at[1], h.at[0])) % 360))
    for m, h in enumerate(hs, 1):
        d, lo, hi = min(h.steps)
        big = max(h.steps)
        v.mark(h.at, str(m), (24 if m == 1 else d/2), 45)
        rows.append([str(m), g(h.at[0]), g(h.at[1]), "Ø"+g(d), "through" if len(h.steps) > 1 else g(hi-lo),
            FULL[taps[d]]+", 6 or more" if d in taps else "–", *ra(h),
            "–" if len(h.steps) == 1 else f"Ø{g(big[0])} × {g(big[2]-big[1])} from "
            +("above" if m == 1 else "below")])
    sh.table(372, 404, "HOLES, FROM THE AXIS OF THE PLATE (DATUM B)",
        ["No.", "X", "Y", "drill", "depth", "thread", "on", "at", "counterbore"], rows)
    iso(sh, s, (430, 290), .62)
    iso(sh, s, (525, 290), .62, (1, -1, -.8), "FROM BELOW")
    sh.write_notes(22, 105, 350)
    return [sh]


def bush(k):
    s = A.bush(k)
    th = FULL[k]
    d = A.BUSH[k]
    taps = {d: k}
    n = {"M10": "EQ5", "M12": "EQ6"}[k]
    r1, r2 = A.D_FL/2, A.D_SHANK/2
    zt = -A.H_FL-A.L_SHANK
    Y = lambda y, z: (0, y, z)
    sh = Sheet("B10"+{"M10": "A", "M12": "B"}[k], f"Adapter bush {k} ({n})", "STEEL (S235 or better)", "A3", "2:1",
        "AS MACHINED", notes=[OPTION+"Measure the centre screw of your tripod before you order: thread and pitch are "
        "not confirmed.", f"Turned part, thread {k} right through. The STEP file has a plain hole Ø{g(d)} there.",
        "Break all edges 0.2 to 0.4.", "Two countersunk holes for screws M3, 90°.",
        "Bare steel rusts: oil it, or have it blackened. No thick coating in the thread."])
    cone = next(f for f in s.faces() if f.geom_type == bd.GeomType.CONE and abs(abs(tuple(f.center())[1])-A.R_M3) < 1)
    cs = 2*math.degrees(abs(BRepAdaptor_Surface(cone.wrapped).Cone().SemiAngle()))
    big = max(2*e.radius for e in cone.edges() if e.geom_type == bd.GeomType.CIRCLE)
    if abs(cs-90) > 1:
        sh.notes.append(f"The STEP file shows the two countersinks too steep ({cs:.0f}°). Make them 90°, as written on "
            f"this sheet.")
    v = View(sh, s, ((0, 1, 0), (0, 0, 1)), (125, 200), 2.0, "SECTION A-A", cut=("X", 0, 1), taps=taps,
        label_at=(125, 108), thin=.01)
    w = View(sh, s, "top", (268, 190), 2.0, "TOP VIEW", taps=taps, label_at=(268, 122))
    w.plane("X", 0, "A", (-1, 0, 0), ext=4)
    w.pitch((0, 0, 0), A.R_M3)
    v.dim(Y(-r1, -1), Y(r1, -1), "T", 1, pre="Ø")
    v.dim(Y(-A.R_M3, 0), Y(A.R_M3, 0), "T", 0)
    v.dim(Y(-r2, zt+2), Y(r2, zt+2), "B", 0, pre="Ø")
    v.dim(Y(r1, -A.H_FL), Y(r1, 0), "R", 0)
    v.dim(Y(r1, zt), Y(r1, 0), "R", 1)
    v.note(Y(d/2, -20), (55, -18), th+", through  [[=A]]")
    c = [h for h in holes(s, (0, 0, 1)) if abs(h.at[1]-A.R_M3) < 1e-3][0]
    v.note(Y(-A.R_M3-1.7, -4), (-14, -20), f"2 × Ø{g(c.steps[0][0])}", f"countersink Ø{g(big)} × 90°", right=False)
    v.note(Y(r2-.75, zt+.75), (24, -8), "1.5 × 45°", check=False)
    v.note(Y(-16, -A.H_FL), (-26, -40), "[[SQUARE|0.1|A]]", right=False)
    iso(sh, s, (366, 215), 1.0)
    sh.write_notes(22, 92, 200)
    return [sh]


def b11():
    s = A.b11()
    t = A.T_B11
    taps = {4.2: "M5", 5.0: "M6"}
    r = A.D_B11/2
    X = lambda x, y, z=t: (x, y, z)
    sh = Sheet("B11", "Saddle plate (Vixen option)", ALU, "A2", "2:1", "AS MACHINED",
        notes=[OPTION+"Buy the saddle first and measure it: the pattern of holes 7 to 12 comes from shop pages, not "
        "from a drawing.", STEPN, "Break all edges 0.2 to 0.4.",
        "All positions are measured from the middle of the plate. X to the east, Y down the slope, away from the "
        "zenith side: the part is symmetrical.", POS, "Both faces flat within 0.05.",
        "The rim Ø64 sits between three pins with 0.15 of play: 0 / -0.1."])
    v = View(sh, s, "top", (125, 258), 2.0, "TOP VIEW", taps=taps, label_at=(125, 182))
    a = View(sh, s, "front", (125, 366), 2.0, "SECTION A-A", cut=("Y", 0, -1), taps=taps, label_at=(60, 354), thin=.01)
    v.plane("Y", 0, "A", (0, 1, 0), ext=4)
    v.dim(X(-A.X_B11, 0), X(A.X_B11, 0), "T", 0)
    v.dim(X(-A.X_B11, -A.N_B11), X(-A.X_B11, A.N_B11), "L", 1)
    v.note(X(r*math.cos(rad(118)), r*math.sin(rad(118))), (-14, 8), f"Ø{g(A.D_B11)}"+"{0|-0.1}", right=False)
    e = A.X_B11-A.R_B11
    v.radius(X(e, A.N_B11-A.R_B11), A.R_B11, 45, (14, 12), "4 × R5")
    a.dim((A.X_B11, 0, 0), (A.X_B11, 0, t), "R", 0)
    a.note((8, 0, t), (12, 12), "[[FLAT|0.05]]")
    a.note((8, 0, 0), (12, -8), "[[FLAT|0.05]]")
    hs = sorted(holes(s, (0, 0, 1)), key=lambda h: (min(h.steps)[0], -h.at[1], h.at[0]))
    for n, h in enumerate(hs, 1):
        v.mark(h.at, str(n), 3, 45, 3)
    sh.table(262, 404, "HOLES, FROM THE MIDDLE OF THE PLATE", ["No.", "X", "Y", "drill", "depth", "thread"],
        hole_rows(hs, 0, 1, taps, t))
    iso(sh, s, (515, 350), 1.0)
    outline_table(sh, s, "Z", t/2, "OUTLINE (1:1)", (300, 265), 1.0, (362, 300), label_at=(300, 226))
    sh.write_notes(22, 160, 350)
    return [sh]


def b12():
    s = A.b12()
    t = A.H_BAR
    taps = {4.2: "M5"}
    L = A.L_BAR/2
    w = A.W_BAR/2
    X = lambda x, y, z=0: (x, y, z)
    wt = w-t*math.tan(rad(A.ANGLE))
    sh = Sheet("B12", "Dovetail bar (Vixen option)", ALU, "A2", "2:1", "AS MACHINED",
        notes=[OPTION+"Limit of the Vixen option: 10 kg of equipment.", STEPN,
        "Break all edges 0.2 to 0.4. Chamfer 0.8 × 45° along the two long edges of the wide face.",
        "All positions are measured from the middle of the bar. The counterbores are in the wide face.", POS,
        "Hole 5 is used only with the flange of the Power kit.", f"Flanks {g(A.ANGLE)}°. Narrow face (top): flat 0.05."])
    v = View(sh, s, "bottom", (145, 300), 2.0, "VIEW FROM BELOW (WIDE FACE)", taps=taps, label_at=(145, 228))
    a = View(sh, s, "back", (145, 185), 2.0, "SECTION A-A", cut=("Y", 0, 1), taps=taps, label_at=(145, 166), thin=.01)
    e = View(sh, s, ((0, 1, 0), (0, 0, 1)), (320, 190), 2.0, "END VIEW", taps=taps, label_at=(320, 163))
    v.plane("Y", 0, "A", (0, -1, 0), ext=4)
    v.dim(X(-L, 0), X(L, 0), "T", 0)
    v.dim(X(0, 0), X(A.X_STOP, 0), "B", 1, half=(L, 0))
    v.dim(X(0, 0), X(-A.X_STOP, 0), "B", 1, half=(L, 0))
    v.dim(X(0, 0), X(A.M6_BAR[0], 0), "B", 0, half=(L, 0))
    e.dim(X(L, -w), X(L, w), "B", 0, text="<> before the chamfer", check=False)
    e.dim(X(L, -wt, t), X(L, wt, t), "T", 0)
    e.dim(X(L, -w, 0), X(L, -w, t), "L", 0)
    e.note(X(L, (w+wt)/2+.07, t/2), (14, 6), f"{g(A.ANGLE)}°, both sides", check=False)
    e.note(X(L, 6, t), (14, 16), "[[FLAT|0.05]]")
    hs = sorted(holes(s, (0, 0, 1)), key=lambda h: (abs(h.at[0]) > 30, abs(h.at[0]) > 10, -h.at[1], h.at[0]))
    rows = []
    for n, h in enumerate(hs, 1):
        d, lo, hi = min(h.steps)
        q = max(h.steps)
        v.mark(h.at, str(n), q[0]/2 if n < 6 else 2.6, 45, 3)
        rows.append([str(n), g(h.at[0]), g(h.at[1]), "Ø"+g(d), "through" if len(h.steps) > 1 else g(hi-lo),
            FULL["M5"]+", 8 or more" if d in taps else "–", f"Ø{g(q[0])} × {g(q[2]-q[1])}" if len(h.steps) > 1
            else "–"])
    sh.table(300, 404, "HOLES, FROM THE MIDDLE OF THE BAR",
        ["No.", "X", "Y", "drill", "depth", "thread", "counterbore in the wide face"], rows)
    iso(sh, s, (500, 290), .9, (1, -1, -.8))
    sh.write_notes(22, 135, 350)
    return [sh]


ALL = dict(B01=(b01, "PB-B01 Tripod plate"), B02=(b02, "PB-B02 Azimuth plate"), B03E=(lambda: cheek(True), "PB-B03E Cheek east"),
    B03W=(lambda: cheek(False), "PB-B03W Cheek west"), B04=(b04, "PB-B04 Cradle"), B05=(b05, "PB-B05 Yoke"), B06=(b06, "PB-B06 Altitude hub, plain"),
    B06S=(lambda: b06(True), "PB-B06 Altitude hub, with saw cuts"), B07=(b07, "PB-B07 Cross pin"), B08=(b08, "PB-B08 Azimuth cross nut, plain"),
    B08S=(lambda: b08(True), "PB-B08 Azimuth cross nut, with slit"), B10=(b10, "PB-B10 Tripod adapter EQ5-EQ6"),
    B10A=(lambda: bush("M10"), "PB-B10A Adapter bush M10 (EQ5)"), B10B=(lambda: bush("M12"), "PB-B10B Adapter bush M12 (EQ6)"),
    B11=(b11, "PB-B11 Saddle plate (Vixen option)"), B12=(b12, "PB-B12 Dovetail bar (Vixen option)"))


def run(k):
    f, n = ALL[k]
    pages = f()
    pages = pages if isinstance(pages, list) else [pages]
    bad = []
    for s in pages:
        s.place_tags()
        bad += s.check()
    path = os.path.join(OUT, f"{n}.pdf")
    open(path, "wb").write(pdf(pages))
    print("PDF", k, "clean" if not bad else f"{len(bad)} remarks", flush=True)
    for q in bad:
        print("   ", k, q, flush=True)
    return len(bad)


if __name__ == "__main__":
    OUT = os.environ.get("HEMY_DRAWINGS") or os.path.join(HERE, "..", "drawings")
    os.makedirs(OUT, exist_ok=True)
    bad = 0
    for k in (sys.argv[1:] or list(ALL)):
        try:
            bad += run(k)
        except Exception as e:
            import traceback
            traceback.print_exc()
            print("ERROR", k, repr(e)[:400], flush=True)
            bad += 1
    sys.exit(1 if bad else 0)
