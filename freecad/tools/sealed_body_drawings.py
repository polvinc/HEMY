#!/usr/bin/env python3
"""Workshop drawings of the seven metal parts of HEMY v2.1, read from the published STEP files: SB-01 to SB-05, SB-10, SB-11.
And of the option SB-31, the clear door in polycarbonate: it is drawn only when its number is given.
They use the drawing engine of the Polar Base, as kit_drawings.py. Needs build123d 0.13.0.   python sealed_body_drawings.py [SB-01 ...]   (HEMY_DRAWINGS = other output folder)
Places and sizes of the holes come from the STEP file. Only the threads and their useful depths are written here (ROWS), because a STEP file does not hold them; sealed_body_quote.py compares them with the native files.
The run stops when a hole of the part is in no row, when a row finds another number of holes than written, or when a dimension does not lie on the part. Never built, never tested."""
import math, os, sys
sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.dirname(os.path.dirname(ICI)); sys.path[:0] = [ICI, RACINE + "/polar-base/cad"]
import build123d as bd
import codes, sheet
from sheet import View, Sheet, g, iso, pdf
sheet._X.update({"³": 333, "µ": 556}); box = sheet.M.box
DATE, REV = "2026-12-28", "HEMY v2.1, second issue"
NEWER = {"SB-11": ("2026-12-31", "HEMY v2.1, third issue"), **{c: ("2026-12-31", "HEMY v2.1, fourth issue") for c in ("SB-01", "SB-02", "SB-03", "SB-04", "SB-10")}}
# Third issue of 2026-12-30: SB-01, SB-02, seat 80.2 in place of 80.5; SB-03, SB-04, SB-10, easier to machine at home. 2026-12-31, fewer kinds of screws: threads of the covers and of the plate PW-02 deeper, for longer screws; no more M6 drains in SB-01; the counterbores of SB-11 5 deeper, for the M3x25 of the saddle
# SB-04 on 2026-12-31: board FYSETC ERB V2.0, three posts in new places, pocket 1.5 longer, the two threads B 1.5 nearer to the edge. SB-03 on the same day: no window for a GPS antenna any more, so no opening, no groove, six threads less, and two pockets in place of three
PARTS = ["SB-01", "SB-02", "SB-03", "SB-04", "SB-05", "SB-10", "SB-11"]
OPTIONS = ["SB-31"]
MAT = {c: "7075-T6" if c == "SB-10" else "6061-T6" for c in PARTS}; RHO = {"6061-T6": 2.70, "7075-T6": 2.81}
COLOUR = {**{c: "dark gray" for c in PARTS}, "SB-04": "red", "SB-05": "natural"}; QTY = {c: 2 if c == "SB-05" else 1 for c in PARTS}
DRILL = {2.5: "M3 × 0.5", 3.3: "M4 × 0.7", 4.2: "M5 × 0.8", 5.0: "M6 × 1", 10.5: "M12 × 1.5"}; TAPS = {d: t.split(" ")[0] for d, t in DRILL.items()}
sheet.PREFIX = "HEMY-"

SIDES, HEADS = "the two long sides", "Ø4.3 through, counterbore Ø7.4 × 2.9 +0.1/0 from outside"
# rows of the hole tables: reference, number of holes, axis of the holes, their steps (diameter, from, to) as in the STEP file, thread (True, or None for a plain hole), useful depth of the thread (None = through), text of the hole if the steps do not say all, where
ROWS = {
 "SB-01": [("A", 7, "Z", [(3.2, 0, 4)], None, None, "Ø3.2 +0.1/0", "seat"), ("B", 3, "Z", [(2.5, 0, 4)], True, None, None, "seat"),
    ("C", 4, "X", [(3.3, -49, -37)], True, 10, None, "end X -49"), ("D", 3, "X", [(3.3, 50, 62)], True, 10, None, "end X 62"), ("E", 8, "Y", [(2.5, 44, 52)], True, 6, None, SIDES),
    ("F", 4, "Z", [(2.5, 0, 8)], True, 6.5, None, "OUTSIDE face")],
 "SB-02": [("A", 9, "X", [(3.2, -54, -50)], None, None, "Ø3.2 +0.1/0", "seat"), ("B", 1, "X", [(2.5, -54, -50)], True, None, None, "seat"),
    ("C", 7, "X", [(7.4, -54, -51.1), (4.3, -51.1, -49)], None, None, HEADS, "OUTSIDE face"), ("D", 8, "Y", [(2.5, 44, 52)], True, 6, None, SIDES), ("E", 4, "X", [(2.5, -54, -46)], True, 6.5, None, "OUTSIDE face")],
 "SB-03": [("A", 3, "X", [(3.3, -49, -37)], True, 10, None, "end X 0"), ("B", 3, "X", [(3.3, 50, 62)], True, 10, None, "end X 111"), ("C", 8, "Y", [(2.5, 45, 52)], True, 5.5, None, SIDES),
    ("D", 2, "Z", [(2.5, 119, 126)], True, 5, None, "inside face"),
    ("E", 2, "Z", [(11.0, 119, 124.5), (4.5, 124.5, 129)], None, None, "Ø4.5 through, counterbore Ø11 × 5.5 from inside", "inside face")],
 "SB-04": [("A", 3, "X", [(2.5, 59, 64.7)], True, 4.5, None, "inside, three posts"), ("B", 2, "X", [(2.5, 55, 61.5)], True, 4.5, None, "inside face"),
    ("C", 6, "X", [(4.3, 62, 64.1), (7.4, 64.1, 67)], None, None, HEADS, "OUTSIDE face"), ("D", 8, "Y", [(2.5, 44, 52)], True, 6, None, SIDES), ("E", 4, "X", [(5.0, 58, 67)], True, 7, None, "OUTSIDE face"),
    ("F", 1, "X", [(16.2, 64, 67)], None, None, "Ø16.2 +0.1/0", "OUTSIDE face"), ("G", 1, "X", [(6.5, 64, 65.7)], None, None, "Ø6.5 through, countersink 90° to Ø9.1 from outside", "OUTSIDE face"), ("H", 1, "X", [(10.5, 55, 67)], True, None, None, "OUTSIDE face")],
 "SB-05": [("A", 16, "Y", [(3.2, 52, 53.8)], None, None, "Ø3.2 +0.1/0 through, countersink 90° to Ø5.6 +0.1/0 from outside", "frame")],
 "SB-31": [("A", 16, "Y", [(3.4, 52, 56.5)], None, None, "Ø3.4 +0.1/0 through, NO countersink", "frame")],
 "SB-10": [("H1", 12, "Z", [(3.4, 0, 7.5)], None, None, "Ø3.4 +0.1/0", "ledge Z 7.5"), ("H3", 2, "Y", [(5.0, 5.5, 25.5)], True, 17, None, "bottom of H2"), ("H4", 4, "Z", [(4.2, 0, 16)], True, None, None, "plane Z 16"),
    ("H5", 2, "Z", [(2.5, 0, 3)], True, None, None, "pocket floor Z 3"), ("H6", 3, "Z", [(2.5, 2, 7.5)], True, 4, None, "ledge Z 7.5"), ("H7", 1, "Z", [(4.2, 0, 30.2)], None, None, "Ø4.2, NO THREAD, both edges broken 0.5", "top")],
 "SB-11": [("H1", 12, "Z", [(3.4, 0, 7.8), (6.5, 7.8, 22)], None, None, "Ø3.4 +0.1/0 through, counterbore Ø6.5, floor at Z 7.8 ±0.1", "foot side"), ("H2", 8, "Z", [(4.2, 14, 22)], True, 6.5, None, "foot side"),
    ("H3", 3, "Z", [(5.0, 11.5, 22)], True, 8.5, None, "foot side"), ("H4", 1, "Z", [(5.0, 14.2, 22)], True, 6.5, None, "foot side"), ("H5", 6, "Z", [(2.5, 11.5, 20)], True, 6.5, None, "REDUCER side, recess")]}
SKIP = {"SB-01": 1, "SB-02": 1, "SB-03": 0, "SB-04": 0, "SB-05": 0, "SB-31": 0, "SB-10": 1, "SB-11": 1}    # round shapes that are not in the table: bores and seats, they have their own dimensions
PLAIN = {"SB-10": [(54, -41)]}                                                                    # plain holes with the diameter of a tap drill: no thread circle
_holes = sheet.holes; NOW = [""]
def holes(shape, d):
    r = _holes(shape, d)
    for h in r:
        if any(abs(h.at[0] - x) < .01 and abs(h.at[1] - y) < .01 for x, y in PLAIN.get(NOW[0], [])): h.steps = [(q[0] + 1e-6, *q[1:]) for q in h.steps]
    return r
sheet.holes = holes


def places(c, s):
    """{reference: [points]} read from the STEP file; every round hole must be in one row"""
    left = {k: _holes(s, [float(a == k) for a in "XYZ"]) for k in "XYZ"}; out = {}
    for ref, n, ax, steps, *_, where in ROWS[c]:
        k = "XYZ".index(ax); L = []
        for sg in (1, -1) if where == SIDES else (1,):      # the same threads in the two long sides
            want = steps if sg > 0 else [(d, -hi, -lo) for d, lo, hi in steps]
            for h in left[ax]:
                hit = [q for q in h.steps for w in want if all(abs(u - v) < 2e-3 for u, v in zip(q, w))]
                if len(hit) == len(want): p = list(h.at); p[k] = want[0][1]; L.append(tuple(p)); h.steps = [q for q in h.steps if q not in hit]
        assert len(L) == n, f"{c} {ref}: {len(L)} holes in the STEP file, {n} in the row"; out[ref] = L
    rest = [(k, h.at, h.steps) for k, v in left.items() for h in v if h.steps]; assert len(rest) == SKIP[c], (c, "holes in no row", rest)
    return out


def spell(P):
    """places in the shortest form: signs together when the holes are in mirror places"""
    P = [tuple(0.0 if abs(v) < 5e-4 else round(v, 2) for v in p) for p in P]; out = []; done = set()
    for p in sorted(P, key=lambda q: (abs(q[1]) if len(q) > 1 else 0, abs(q[0]), -q[0])):
        if p in done: continue
        for sg in ((1, 1), (1, 0), (0, 1)):
            M = {tuple(-v if m and q else v for v, m, q in zip(p, sg, f)) for f in ((0, 0), (1, 0), (0, 1), (1, 1))}; M = {tuple(v + 0.0 for v in m) for m in M}
            if len(M) > 1 and M <= set(P) and not M & done: break
        else: M = {p}; sg = (0, 0)
        done |= M; out.append("(" + ", ".join(("±" if m and v else "") + g(abs(v) if m else v) for v, m in zip(p, sg)) + ")")
    return " ".join(out)


HEAD = ["Ref.", "Qty", "Where", "Position", "Hole", "Depth", "Useful thread"]
def rows(c, pl, f):
    """f: {reference: function (point) -> what is written as the position, or a text}"""
    out = []
    for ref, n, ax, steps, th, use, txt, where in ROWS[c]:
        d = min(q[0] for q in steps); L = max(q[2] for q in steps) - min(q[1] for q in steps); blind = bool(use); w = f[ref]
        out.append([ref, str(n), where, w if isinstance(w, str) else spell([w(p) for p in pl[ref]]), f"{DRILL[d]} – 6H, drill Ø{g(d)}" if th else txt or f"Ø{g(d)}",
            f"{g(L)}; {g(L + .3 * d, 1)} with the drill point" if blind else "through" + (f", {g(L)}" if th else ""), g(use) if blind else g(L) if th else "–"])
    return out


def page(c, s, name, scale, n, of, notes=()):
    sheet.ISSUE[c] = NEWER.get(c, (DATE, REV))
    a = Sheet(c, name, "ALUMINIUM " + MAT[c] + (" ONLY" if c == "SB-10" else ""), "A3", scale, "", f"{n} / {of}", notes=list(notes)); x, y = a.tb[:2]
    a.text(x + 69.6, y + 18.6, "BEAD BLASTED, THEN", 2.1); a.text(x + 69.6, y + 14.8, f"ANODISED {COLOUR[c].upper()}", 2.1)
    a.text(x, y + 53.5, f"QUANTITY: {QTY[c]} PIECE{'S, IDENTICAL' if QTY[c] > 1 else ''}", 3.2, bold=True); return a


def common(c, s, thin, hang="the outside face"):
    """notes that all the parts have"""
    V = f"{s.volume:,.0f}".replace(",", " "); m = MAT[c]
    return [f"The STEP file gives the shape, this drawing the {"fits and edges" if c == "SB-05" else "threads, fits and edges. Threads are plain holes of the tap-drill size in the STEP file"}. Right file: volume {V} mm³.",
        f"Aluminium {m}{' ONLY, not 6061 or 6082: this part holds the telescope' if c == 'SB-10' else ''}. {'One piece' if QTY[c] == 1 else 'Two identical pieces'}, {s.volume * RHO[m] * 1e-3:.0f} g{'' if QTY[c] == 1 else ' each'}.",
        f"Finish: the whole part bead blasted, then anodised {COLOUR[c]}, matte, film 10 to 20 µm. No surface to mask. Contact marks of the anodising: not on {hang}.",
        ] + ([] if c == "SB-05" else ["Threads 6H: a screw must go in by hand after the finish. Plug the threads during blasting and anodising. Do not drill deeper than the table, blind holes must not come through."]) + [f"Thin places, wanted: {thin}. Bead blasting is accepted there, with low pressure."]


KEEP = "Edges broken 0.2 to 0.4, no burr. EXCEPT the {} edges K, {}: keep them sharp, only the burr removed. A rubber seal crosses the joint there."
KEND = KEEP.format(4, "between the inside face and the long sides, over the first 12 mm from each end")
FIT = "Inside corners of the rebates: R0.5 at most, the chamfers 0.4 × 45° of the other two plates must clear them."
KLAND = KEEP.format(4, "where the two rebates meet the long sides")
RUB = "A rubber lip runs on the outside face between Ø80 and Ø100: no scratch and no contact mark there."
SHEET2 = "HOLES, FITS, EDGES: SHEET 2"
XY, YZ, XZ = (lambda p: p[:2]), (lambda p: p[1:]), (lambda p: (p[0], p[2]))
def marks(v, pl, c, refs, only=lambda p: True):
    """letters beside the holes"""
    for r in refs:
        steps = next(q[3] for q in ROWS[c] if q[0] == r); d = max(q[0] for q in steps); d = {2.5: 3, 3.3: 4, 5.0: 6, 10.5: 12}.get(d, d)
        for p in pl[r]: only(p) and v.mark(p, r, d / 2)


def sb01(s):
    c, name = "SB-01", "RA plate"; pl = places(c, s); a = page(c, s, name, "1:1", 1, 2)
    t = View(a, s, "top", (98, 203), 1, "INSIDE FACE, Z = 10", taps=TAPS, label_at=(104, 282)); o = View(a, s, "bottom", (292, 203), 1, "OUTSIDE FACE, Z = 0", taps=TAPS, label_at=(286, 282))
    e = View(a, s, "front", (98, 112), 1, "LONG SIDE, THE SAME ON BOTH SIDES (Z = 0 BELOW)", taps=TAPS, label_at=(104, 104)); w = View(a, s, "west", (98, 78), 1, "END X = -49 (Z = 0 BELOW)", taps=TAPS, label_at=(98, 70)); f = View(a, s, "east", (98, 44), 1, "END X = 62 (Z = 0 BELOW)", taps=TAPS, label_at=(98, 36))
    x = View(a, s, "front", (292, 112), 1, "SECTION A-A (Y = 0)", cut=("Y", 0, -1), taps=TAPS, label_at=(299, 104)); t.plane("Y", 0, "A", (0, 1, 0), ext=5)
    t.dim((-49, 52, 10), (0, 52, 10), "T", 0); t.dim((0, 52, 10), (62, 52, 10), "T", 0); t.dim((-49, 52, 10), (62, 52, 10), "T", 1, tol=" ±0.05")
    o.dim((62, -52, 0), (62, 52, 0), "L", 0, tol=" ±0.05"); o.dim((-49, 0, 0), (-49, 52, 0), "R", 0)
    marks(t, pl, c, "AB"); marks(o, pl, c, "F"); marks(e, pl, c, "E", lambda p: p[1] < 0); marks(w, pl, c, "C"); marks(f, pl, c, "D")
    e.dim((62, -52, 0), (62, -52, 10), "R", 0, tol=" ±0.05"); e.dim((-26, -52, 3.65), (-49, -52, 0), "L", 0); w.dim((-49, 44, 6.8), (-49, 52, 0), "L", 0); f.dim((62, -44, 6.8), (62, -52, 0), "L", 0)
    x.dim((-32.5, 0, 0), (-32.5, 0, 4), "L", 0, tol=" ±0.05")
    for X, d in ((-44, 7), (57, -7)): e.note((X, -52, 10), (d, 8), "K")
    a.text(232, 88, SHEET2, 2.6, "l", bold=True)
    notes = common(c, s, "1.2 between the threads C and D and the inside face, 1.25 behind the drill point of F") + ["AFTER THE FINISH: seat Ø80.2 +0.1/0, another part of Ø80.0 goes in by hand and is centred by it, corner at its foot R0.4 at most; 4 ±0.05 under the seat, flat within 0.05.",
        "Length 111, width 104 and thickness 10: ±0.05. Machine the two ends in one setting with those of SB-03: the two lengths equal within 0.03, ends square to the large faces and to the long sides within 0.03. The chamfer 0.4 × 45° on the inside edge of both ends is needed: it clears the corner of the rebates.",
        RUB, KEND, "Ra 3.2 or better everywhere, blasting included. Other sizes: ISO 2768-m. Zero of the table: axis of the bore Ø65 and outside face Z = 0, as in the STEP file."]
    z = page(c, s, name, "1:1", 2, 2, notes)
    z.table(20, 284, "HOLES", HEAD, rows(c, pl, dict(A=XY, B=XY, C=YZ, D=YZ, E=XZ, F=XY)), h=2.2, pitch=5.4); z.write_notes(20, 226, 205, h=2.5, pitch=4.5)
    y = View(z, s, "front", (312, 170), 1.5, "SECTION A-A (1.5:1)", cut=("Y", 0, -1), taps=TAPS, label_at=(322, 200), thin=.01)
    y.dim((-32.5, 0, 0), (32.5, 0, 0), "B", 0, pre="Ø"); y.dim((-40.1, 0, 4), (40.1, 0, 4), "B", 1, pre="Ø", tol=" +0.1/0"); y.note((40.6, 0, 10), (8, 10), "0.5 × 45°"); y.note((-48.6, 0, 10), (9, 9), "0.4 × 45°, two ends")
    iso(z, s, (320, 100), .55, (-.7, -1.2, 1.1)); return [a, z]


def sb02(s):
    c, name = "SB-02", "DEC plate"; pl = places(c, s); a = page(c, s, name, "1:1", 1, 2)
    t = View(a, s, "east", (96, 130), 1, "INSIDE FACE, X = -44", taps=TAPS, label_at=(96, 282)); o = View(a, s, "west", (238, 130), 1, "OUTSIDE FACE, X = -54", taps=TAPS, label_at=(246, 282))
    e = View(a, s, "front", (324, 130), 1, "LONG SIDE, BOTH", origin=(-49, 0, 0), taps=TAPS, label_at=(324, 282)); x = View(a, s, "front", (380, 130), 1, "SECTION A-A", origin=(-49, 0, 0), cut=("Y", 0, -1), taps=TAPS, label_at=(380, 282))
    t.dim((-44, -52, 0), (-44, 52, 0), "T", 0, tol=" ±0.05"); t.dim((-44, -52, 0), (-44, -52, 129), "L", 1); t.dim((-44, -52, 0), (-50, -40.1, 70), "L", 0); t.dim((-44, 0, 0), (-44, 52, 0), "B", 0)
    marks(t, pl, c, "AB"); marks(o, pl, c, "CE"); marks(e, pl, c, "D", lambda p: p[1] < 0); o.plane("Y", 0, "A", (0, 1, 0), ext=4); o.plane("Y", 44, "B", (0, 1, 0), ext=4, short=(o.pt((-54, 44, 0))[1], o.pt((-54, 44, 13))[1]))
    e.dim((-44, -52, 10), (-44, -52, 119), "R", 1, tol=" ±0.05"); e.dim((-54, -52, 0), (-44, -52, 10), "T", 0, tol=" ±0.05"); e.dim((-54, -52, 17), (-50.35, -52, 17), "B", 0); e.note((-46, -52, 119), (10, 5), "K"); e.note((-46, -52, 10), (10, -5), "K")
    x.dim((-54, 0, 40), (-50, 0, 40), "B", 0, tol=" ±0.05")
    q = detail(a, s, "front", (75, 32), 3, "SECTION B-B (Y = 44), 3:1", (-49, 0, 0), ("Y", 44, -1), (-60, 0, 43, 60, -1, 24), (128, 100))
    q.dim((-54, 44, 0), (-49, 44, 0), "B", 1, tol=" ±0.05"); q.dim((-54, 44, 1.674), (-51.1, 44, 0), "B", 0); q.dim((-54, 44, 1.674), (-51.1, 44, 0), "L", 0); q.dim((-51.1, 44, 0), (-51.1, 44, 6.8), "R", 0); q.dim((-49, 44, 0), (-49, 44, 10), "R", 1)
    q.note((-54, 44, 8), (-10, 6), "Ø7.4 × 2.9"); a.text(232, 88, SHEET2, 2.6, "l", bold=True)
    notes = common(c, s, "1.25 behind the drill point of E, 1.4 between the recesses C and the bevels, 2.1 under the heads in C") + ["AFTER THE FINISH: seat Ø80.2 +0.1/0, another part of Ø80.0 goes in by hand and is centred by it, corner at its foot R0.4 at most; 4 ±0.05 under the seat, flat within 0.05.",
        "109 between the two rebates, 5 left behind them, width 104 and thickness 10: ±0.05. Machine the two rebates in one setting with those of SB-04: 109 equal within 0.03, rebates square to the large faces and to the long sides within 0.03. " + FIT,
        RUB, KLAND, "Ra 3.2 or better everywhere, blasting included. Other sizes: ISO 2768-m. Zero of the table: middle of the width (Y), lower end (Z), as in the STEP file; for D the first figure is counted from the outside face. Axis of the bore: Y 0, Z 70."]
    z = page(c, s, name, "1:1", 2, 2, notes)
    z.table(20, 284, "HOLES", HEAD, rows(c, pl, dict(A=YZ, B=YZ, C=YZ, D=lambda p: (p[0] + 54, p[2]), E=YZ)), h=2.2, pitch=5.4); z.write_notes(20, 240, 205, h=2.5, pitch=4.5)
    iso(z, s, (285, 130), .7, (-1.2, -.8, .6), "OUTSIDE"); iso(z, s, (365, 130), .7, (1.2, -.8, .6), "INSIDE"); return [a, z]


def detail(sh, s, name, at, k, label, origin, cut, b, label_at):
    """enlarged section of a small piece of the part"""
    return View(sh, s & box(*b), name, at, k, label, origin=origin, cut=cut, full=s, taps=TAPS, label_at=label_at)


def sb03(s):
    c, name = "SB-03", "Top plate"; pl = places(c, s); a = page(c, s, name, "1:1", 1, 2)
    t = View(a, s, "bottom", (104, 203), 1, "INSIDE FACE", origin=(0, 0, 119), taps=TAPS, label_at=(98, 282)); o = View(a, s, "top", (285, 203), 1, "OUTSIDE FACE", origin=(0, 0, 119), taps=TAPS, label_at=(291, 282))
    e = View(a, s, "front", (98, 112), 1, "LONG SIDE, BOTH ALIKE (OUTSIDE FACE ABOVE)", origin=(0, 0, 119), taps=TAPS, label_at=(104, 100.5)); w = View(a, s, "west", (98, 76), 1, "END X = 0 (OUTSIDE FACE ABOVE)", origin=(0, 0, 119), taps=TAPS, label_at=(98, 70)); f = View(a, s, "east", (98, 44), 1, "END X = 111 (OUTSIDE FACE ABOVE)", origin=(0, 0, 119), taps=TAPS, label_at=(98, 36))
    o.dim((-49, 52, 129), (62, 52, 129), "T", 1, tol=" ±0.05"); t.dim((62, -52, 119), (62, 52, 119), "L", 0, tol=" ±0.05")
    marks(t, pl, c, "DE"); marks(e, pl, c, "C", lambda p: p[1] < 0); marks(w, pl, c, "A"); marks(f, pl, c, "B"); o.plane("Y", 9, "A", (0, 1, 0), ext=5)
    e.dim((62, -52, 119), (62, -52, 129), "R", 0, tol=" ±0.05"); e.dim((-26, -52, 125.35), (-49, -52, 129), "L", 0); w.dim((-49, 44, 122.2), (-49, 52, 129), "L", 0); f.dim((62, -44, 122.2), (62, -52, 129), "L", 0)
    for v, x, sg in ((t, 104 + 49, 1), (o, 285 - 49, -1)): a.text(x + sg * 3.5, 235, "X = 0", 2.8, "c", rot=90, bold=True)
    for X, d in ((-44, 7), (57, -7)): e.note((X, -52, 119), (d, -5), "K")
    x = View(a, s, "front", (285, 112), 1, "SECTION A-A", origin=(0, 0, 119), cut=("Y", 9, -1), taps=TAPS, label_at=(291, 104)); a.text(232, 88, SHEET2, 2.6, "l", bold=True)
    notes = common(c, s, "1.2 between the threads A and B and the inside face") + [
        "Length 111, width 104 and thickness 10: ±0.05. Machine the two ends in one setting with those of SB-01: the two lengths equal within 0.03, ends square to the large faces and to the long sides within 0.03. The chamfer 0.4 × 45° on the inside edge of both ends is needed: it clears the corner of the rebates.",
        "Two pockets inside, 4 deep, corners R8: an end mill of 12 does both. Their shape is in the STEP file. The OUTSIDE face is flat, with two holes only.", KEND,
        "Ra 3.2 or better everywhere, blasting included. Other sizes: ISO 2768-m. Zero of the table: the end marked X = 0 and the middle of the width (Y). On the ends and on the long sides the second figure is counted from the OUTSIDE face. In the STEP file the zero is at X -49, Y 0, and the outside face at Z 129."]
    z = page(c, s, name, "1:1", 2, 2, notes); P = lambda p: (p[0] + 49, p[1]); W = lambda p: (p[1], 129 - p[2])
    z.table(20, 284, "HOLES", HEAD, rows(c, pl, dict(A=W, B=W, C=lambda p: (p[0] + 49, 129 - p[2]), D=P, E=P)), h=2.2, pitch=5.4); z.write_notes(20, 230, 205, h=2.5, pitch=4.5)
    y = View(z, s, "front", (308, 168), 1.5, "SECTION A-A (1.5:1), OUTSIDE FACE ABOVE", origin=(0, 0, 119), cut=("Y", 9, -1), taps=TAPS, label_at=(318, 150), thin=.01)
    y.dim((-33, 9, 123), (-49, 9, 119), "L", 0)
    iso(z, s, (285, 105), .5, (-.7, -1.2, 1.1), "OUTSIDE"); iso(z, s, (365, 105), .5, (-.7, -1.2, -1.1), "INSIDE"); return [a, z]


def sb04(s):
    c, name, YA = "SB-04", "Rear plate", -4.51; pl = places(c, s); a = page(c, s, name, "1:1", 1, 2); O = (61, 0, 0)
    t = View(a, s, "west", (96, 130), 1, "INSIDE FACE, X = 55", taps=TAPS, label_at=(96, 282)); o = View(a, s, "east", (238, 130), 1, "OUTSIDE FACE, X = 67", taps=TAPS, label_at=(238, 282))
    e = View(a, s, "front", (324, 130), 1, "LONG SIDE, BOTH", origin=O, taps=TAPS, label_at=(324, 282)); x = View(a, s, "front", (380, 130), 1, "SECTION A-A", origin=O, cut=("Y", YA, -1), taps=TAPS, label_at=(380, 282))
    t.dim((55, -52, 0), (55, 52, 0), "T", 0, tol=" ±0.05"); t.dim((55, 52, 0), (55, 52, 129), "L", 1); t.dim((55, 0, 0), (55, 0, 13), "L", 0); t.dim((55, 0, 13), (55, 0, 117), "L", 0); t.dim((55, -28.5, 40), (55, 28.5, 40), "B", 0); t.dim((55, -41.5, 108), (55, 28.5, 40), "B", 1)
    marks(t, pl, c, "AB"); marks(o, pl, c, "CEFGH"); marks(e, pl, c, "D", lambda p: p[1] < 0); o.plane("Y", YA, "A", (0, 1, 0), ext=4)
    e.dim((55, -52, 10), (55, -52, 119), "L", 0, tol=" ±0.05"); e.dim((67, -52, 40), (55, -52, 40), "T", 0); e.dim((67, -52, 17), (63.35, -52, 17), "B", 0); e.note((57, -52, 119), (-8, 5), "K"); e.note((57, -52, 10), (-8, -5), "K")
    x.dim((64, YA, 40), (67, YA, 40), "B", 0, tol=" ±0.1"); x.dim((59, YA, 110.6), (67, YA, 110.6), "T", 0, tol=" ±0.1")
    q = detail(a, s, "front", (75, 32), 3, "SECTION B-B (Y = -44), 3:1", O, ("Y", -44, -1), (50, 70, -45, -36, -1, 24), (128, 100)); o.plane("Y", -44, "B", (0, 1, 0), ext=4, short=(o.pt((67, -44, 0))[1], o.pt((67, -44, 13))[1]))
    q.dim((62, -44, 0), (67, -44, 0), "B", 1, tol=" ±0.05"); q.dim((67, -44, 1.674), (64.1, -44, 0), "B", 0); q.dim((67, -44, 1.674), (64.1, -44, 0), "R", 0); q.dim((64.1, -44, 0), (64.1, -44, 6.8), "L", 0); q.dim((62, -44, 0), (62, -44, 10), "L", 1)
    q.note((67, -44, 8), (10, 6), "Ø7.4 × 2.9"); a.text(232, 88, SHEET2, 2.6, "l", bold=True)
    notes = common(c, s, "1.4 between the recesses C and the bevels, 1.5 behind the drill points of A and E, 1.7 between D and the pocket at the top, 1.5 between the thread H and the pocket, 2.1 under the heads in C") + [
        "Fourth issue, 2026-12-31: board FYSETC ERB V2.0. Against the third issue: three new posts A, pocket 104 long and not 102.5, 1.5 wider at the top toward -Y, the two threads B 1.5 nearer to that edge.",
        "109 between the two rebates, 5 left behind them and width 104: ±0.05. Machine the two rebates in one setting with those of SB-02: 109 equal within 0.03, rebates square to the large faces and to the long sides within 0.03. " + FIT,
        "Pocket inside: 9 deep, floor 3 ±0.1, smallest corner R5.5: end mill of 10; round Ø23 behind the hole F. Three posts Ø6 +0/-0.2, their tops 8 ±0.1 from the outside face and in one plane within 0.1. Two of them are joined to the wall by a web, 1 ±0.2 lower than their tops: between the post and the wall 3.3 is left, 1 deep only, end mill of 3. Shapes in the STEP file.",
        "The part must stay watertight: A, B and E do not come through. F takes a sealed push button of 16, H a sealed vent M12 × 1.5: through the full thickness, the face round H flat and without a scratch.", KLAND,
        "Ra 3.2 or better everywhere, blasting included. Other sizes: ISO 2768-m. Zero of the table: middle of the width (Y), lower end (Z), as in the STEP file; for D the first figure is counted from the outside face."]
    z = page(c, s, name, "1:1", 2, 2, notes)
    z.table(20, 284, "HOLES", HEAD, rows(c, pl, dict(A=YZ, B=YZ, C=YZ, D=lambda p: (67 - p[0], p[2]), E=YZ, F=YZ, G=YZ, H=YZ)), h=2.2, pitch=5.4); z.write_notes(20, 224, 205, h=2.5, pitch=4.5)
    iso(z, s, (285, 130), .7, (1.2, -.8, .6), "OUTSIDE"); iso(z, s, (365, 130), .7, (-1.2, -.8, .6), "INSIDE"); return [a, z]


def sb05(s):
    c, name = "SB-05", "Door"; pl = places(c, s); a = page(c, s, name, "1:1", 1, 2); O = (6.5, 0, 0)
    t = View(a, s, "front", (106, 132), 1, "INSIDE FACE (GROOVE)", origin=O, label_at=(106, 283)); o = View(a, s, "back", (300, 132), 1, "OUTSIDE FACE", origin=O, label_at=(300, 283)); marks(o, pl, c, "A")
    t.dim((-54, 52, 60), (67, 52, 60), "T", 0, tol=" ±0.1"); t.dim((-54, 52, 0), (-54, 52, 129), "L", 1, tol=" ±0.1"); o.dim((67, 55, 60), (57, 56, 60), "T", 0); o.dim((-54, 55, 0), (-54, 55, 10), "R", 0)
    t.plane("Z", 48.5, "A", (0, 0, -1), ext=4); t.note((65.55, 52, .837), (8, -9), "four corners cut", "2.9 × 1.67 (30°)")
    q = View(a, s & box(-60, -36, 50, 60, 40, 60), "top", (110, 74), 6, "SECTION A-A, LEFT EDGE (6:1), INSIDE FACE BELOW", origin=(-54, 52, 0), cut=("Z", 48.5, 1), full=s, label_at=(165, 112))
    q.dim((-54, 52, 48.5), (-50.35, 52, 48.5), "B", 0); q.dim((-54, 52, 48.5), (-47.9, 52, 48.5), "B", 1); q.dim((-47.9, 52, 48.5), (-45.2, 52, 48.5), "B", 0, tol=" +0.1/0", shift=41); q.dim((-54, 52, 48.5), (-42, 52, 48.5), "B", 2)
    q.dim((-54, 52, 48.5), (-54, 55, 48.5), "L", 0); q.dim((-54, 52, 48.5), (-44, 56, 48.5), "L", 1); q.dim((-36, 53.5, 48.5), (-36, 56, 48.5), "R", 0); q.dim((-36, 52, 48.5), (-36, 53.5, 48.5), "R", 1, tol=" +0.05/0")
    q.note((-43.6, 55.6, 48.5), (-14, 9), "0.8 × 45°"); q.note((-53.85, 54.85, 48.5), (-10, 12), "0.3 × 45°")
    a.text(262, 82, SHEET2, 2.6, "l", bold=True)
    notes = common(c, s, "1.5 under the groove, 1.7 under the two lines, 0.8 between the groove and the countersinks, 0.55 at the surface between the countersinks and the edge") + [
        "Groove for an O-ring, all round: 2.7 wide +0.1/0, 1.5 deep +0.05/0, corners R3.65 inside and R6.35 outside, no burr, no scratch. The pocket has the same depth, corners R6.",
        "Inside face flat within 0.1 after the finish, the door free on a table. Blast the two faces alike.",
        "Outside: the frame, 10 wide, is 1 lower than the middle. Two lines 3 wide, 0.8 deep, at 45°, 14 between their axes, on the two sides of the centre of the door: an end mill of 3, one pass.",
        "The heads of the countersunk screws must not stand out of the frame. No thread on this part.",
        "Edges as in the STEP file, others broken 0.2, no burr: hands touch them. Ra 3.2 or better everywhere, blasting included. Other sizes: ISO 2768-m. Zero of the table: centre of the door. In the STEP file it is at X 6.5, Z 64.5."]
    z = page(c, s, name, "1:1", 2, 2, notes)
    z.table(20, 284, "HOLES", HEAD, rows(c, pl, dict(A=lambda p: (p[0] - 6.5, p[2] - 64.5))), h=2.2, pitch=5.4); z.write_notes(20, 262, 205, h=2.5, pitch=4.5)
    iso(z, s, (285, 130), .7, (.8, 1.2, .6), "OUTSIDE"); iso(z, s, (365, 130), .7, (.8, -1.2, .6), "INSIDE"); return [a, z]


def cylinders(s, d, ax):
    """axes of the round faces of diameter d along ax: a bore that a slot opens is in no list of holes"""
    k = "XYZ".index(ax); out = set()
    for f in s.faces():
        if f.geom_type != bd.GeomType.CYLINDER: continue
        q = sheet.BRepAdaptor_Surface(f.wrapped).Cylinder(); e = q.Axis().Direction(); l = q.Axis().Location()
        if abs(2 * q.Radius() - d) < 1e-3 and abs((e.X(), e.Y(), e.Z())[k]) > .999: out.add(tuple(round(v, 3) + 0.0 for i, v in enumerate((l.X(), l.Y(), l.Z())) if i != k))
    return sorted(out)


def sb10(s):
    c, name = "SB-10", "Saddle"; pl = places(c, s); h = 30.2; a = page(c, s, name, "1:1", 1, 2); H2 = cylinders(s, 23.1, "Y"); assert H2 == [(-36.0, 17.45), (36.0, 17.45)], H2
    t = View(a, s, "top", (98, 213), 1.0, "TOP VIEW (TELESCOPE SIDE)", taps=TAPS, label_at=(98, 281)); b = View(a, s, "bottom", (228, 213), 1.0, "BOTTOM VIEW, WITH THE COLLAR", taps=TAPS, label_at=(228, 281))
    x = View(a, s, "east", (342, 232), 1.0, "SECTION A-A (X = 0)", cut=("X", 0, 1), taps=TAPS, label_at=(342, 280)); d = View(a, s, "east", (342, 158), 1.0, "SECTION B-B (X = 36)", cut=("X", 36, 1), taps=TAPS, label_at=(342, 200))
    f = View(a, s, "front", (98, 113), 1.0, "FRONT VIEW (OPEN SIDE OF THE POCKET)", taps=TAPS, label_at=(98, 150)); r = View(a, s, "back", (228, 113), 1.0, "BACK VIEW (KNOB SIDE)", taps=TAPS, label_at=(228, 150))
    t.plane("X", 0, "A", (-1, 0, 0), ext=4); t.plane("X", 36, "B", (-1, 0, 0), ext=4)
    t.dim((-56, -47, h), (-56, 50, h), "L", 0); t.note((58, 48, h), (9, 7), "4 × 45°"); t.note((31.25 * math.cos(2.8), 31.25 * math.sin(2.8), 7.5), (-22, 45), "round pocket Ø62.5", right=True)
    b.note((22.55 * math.cos(-.8), 22.55 * math.sin(-.8), 0), (12, -41), "Ø45.1 +0.05/0 AFTER THE FINISH"); b.pitch((0, 0, 0), 27)
    marks(b, pl, c, ["H1"]); marks(t, pl, c, ["H4", "H5", "H6", "H7"])
    x.dim((0, -47, 0), (0, 50, 0), "B", 1); x.dim((0, 50, 0), (0, 50, h), "R", 1); x.dim((0, 22.55, 0), (0, 31.25, 7.5), "R", 0, tol=" ±0.1")
    d.dim((36, 25.5, 11), (36, 50, 17.45), "B", 0); d.dim((36, 50, 0), (36, 50, 11), "R", 0); d.dim((36, 50, 0), (36, 50, 17.45), "R", 1)
    f.dim((-33.4, -47, 3), (33.4, -47, 3), "B", 0); f.dim((-60, -43, 0), (60, -43, 0), "B", 1); f.dim((-60, -43, 0), (-33.4, -47, 3), "L", 0); f.dim((33.4, -47, 0), (54, -15, 16), "R", 0)
    r.dim((-36, 50, 11), (36, 50, 11), "B", 0, tol=" ±0.1"); r.mark((36, 50, 23), "H2", 0); r.mark((-36, 50, 23), "H2", 0); marks(r, pl, c, ["H3"])
    iso(a, s, (75, 52), .56, (-.8, -1.3, 1.2)); iso(a, s, (175, 52), .56, (.9, 1.2, -1.1)); a.text(300, 72, "HOLES H1 TO H7, FITS, EDGES: SHEET 2", 2.6, "l", bold=True)
    notes = common(c, s, "1.25 under the drill point of H6, 1.2 at the upright edges of the jaws, 1.4 between H7 and the root of the jaw", "the seats Z 16 and Z 24.5, the jaws, the bores and the collar") + [
        "AFTER THE FINISH: bore Ø45.1 +0.05/0, and the two bores H2 Ø23.1 +0.05/0. Machine them larger by the film and check them with the finished part.",
        "From above: everything except H2, H3 and the collar. The pocket is on one level, Z 3, smallest corner R5, 27.2 deep: end mill of 8. From the back: H2, E and H3 only. From below: the flat back and the collar. Nothing on the front or on the two ends.",
        "Collar: Ø79 ±0.1, on the axis of the bore Ø45.1 within 0.1; Ø64.6 ±0.1 inside; 5.8 ±0.1 high; edge 0.5 × 45°, corner at its foot R0.3 at most. A rubber ring sits there and on the flat back up to Ø93: no scratch and no contact mark there.",
        "Jaws: cutter of 60° for the upper one, of 75° for the lower one. Root of both angles: R0.4 at most.",
        "H2: 20.5 deep, flat bottom. Its axis stands 1.45 +0.1/0 above the plane Z 16, the axis of H3 6.45 ±0.05 below the axis of H2, in line within 0.05 in X. Other parts slide there. H3: ordinary M6 thread, no insert.",
        "End pocket E of each H2, 4 deeper, end mill Ø6 (views C and D-D): the upper half of the bore, two corners R3 with their centres on the axis of H2, and a slot 8.4 wide down to H3. TWO FLATS stay beside the slot: level with the seat Z 16, 0/-0.05, never higher, front edge 0.5 × 45°. The clamp of the telescope turns if they are missing.",
        "Flat back (Z 0) flat within 0.05. Seats Z 16 and Z 24.5, and the ledge Z 7.5, parallel to it within 0.05.",
        "Position of H1 and H6: Ø0.2 to the axis of the bore Ø45.1. Edge of H1 on the ledge: remove the burr only, a chamfer would reduce the seat of the screw heads.",
        "Edges broken 0.3. Edges of the pocket and of the bore: rounded 0.5, cables pass there. Ra 3.2 or better everywhere, blasting included. Other sizes: ISO 2768-m. Zero: axis of the bore Ø45.1, flat back Z 0, as in the STEP file."]
    z = page(c, s, name, "1:1", 2, 2, notes); R = rows(c, pl, dict(H1=lambda p: p[:2], H3=XZ, H4=XY, H5=XY, H6=XY, H7=XY)); R[0][3] = ring(pl["H1"])
    R.insert(1, ["H2", "2", "back face", "(±36, 17.45)", "Ø23.1 +0.05/0 AFTER THE FINISH, flat bottom", "20.5 from the back face; pocket E: 24.5", "–"])
    z.table(20, 284, "HOLES", HEAD, R, h=2.2, pitch=5.4); z.write_notes(20, 232, 205, h=2.5, pitch=4.2)
    y = View(z, s, "east", (326, 160), 1.5, "CLAMP HOUSING AND JAWS, SECTION B-B (1.5:1)", cut=("X", 36, 1), taps=TAPS, label_at=(326, 225))
    y.dim((36, 5.5, 11), (36, 25.5, 11), "B", 0); y.dim((36, 25.5, 11), (36, 50, 11), "B", 0); y.dim((36, -47, 0), (36, -22.5, 16), "L", 0); y.dim((36, -47, 0), (36, -37.5, 24.5), "L", 1)
    q = y.pt((36, -37.5, 24.5)); z.text(q[0] + 8, q[1] + 3.5, "60°", 2.8, "l", bold=True); q = y.pt((36, -22.5, 16)); z.text(q[0] + 5, q[1] + 6, "75°", 2.8, "l", bold=True)
    v = View(z, s & box(-52, -20, 20, 60, 2, 40), "back", (66, 66), 1.5, "C: END E OF H2, FROM THE BACK (1.5:1)", origin=(-36, 0, 17.45), full=s, taps=TAPS, label_at=(72, 103))
    v.dim((-40.2, 25.5, 14.45), (-31.8, 25.5, 14.45), "B", 0); v.dim((-44.55, 25.5, 17.45), (-27.45, 25.5, 17.45), "B", 1); v.note((-29.57, 25.5, 15.33), (-26, -14), "R3")
    u = View(z, s & box(29, 60, 10, 60, -1, 40), "east", (172, 66), 1.5, "D-D: SECTION X = 42.5 (1.5:1)", origin=(0, 36, 14), cut=("X", 42.5, 1), full=s, taps=TAPS, label_at=(172, 103))
    u.dim((42.5, 25.5, 14.6), (42.5, 29.5, 8), "B", 0); u.dim((42.5, 29.5, 8), (42.5, 50, 8), "B", 0); u.note((42.5, 27.5, 16), (-16, 14), "FLAT, Z 16  0/-0.05")
    w = View(z, s & box(-1, 1, 20, 52, -10, 16), "east", (290, 90), 2, "COLLAR, SECTION A-A (2:1)", origin=(0, 31, 0), cut=("X", 0, 1), full=s, taps=TAPS, centres=False, label_at=(362, 118))
    w.dim((0, 50, -5.8), (0, 50, 0), "R", 1, tol=" ±0.1"); w.note((0, 39.5, -3), (10, -9), "Ø79 ±0.1"); w.note((0, 32.3, -3), (-10, -9), "Ø64.6 ±0.1"); return [a, z]


def ring(P):
    """holes on one circle: its diameter and the angles"""
    r = {round(math.hypot(*p[:2]), 2) for p in P}; assert len(r) == 1, r
    return f"on Ø{g(2 * r.pop())}, at " + ", ".join(g(v, 1) for v in sorted(round(math.degrees(math.atan2(p[1], p[0])) % 360, 2) for p in P)) + "°"


def sb11(s):
    c, name = "SB-11", "Output flange"; pl = places(c, s); k = 1.5; a = page(c, s, name, "1.5:1", 1, 2); u = math.radians(63); D = (math.cos(u), math.sin(u))      # direction of the groove of the wires
    t = View(a, s, "top", (120, 178), k, "FOOT SIDE, Z = 22", taps=TAPS, label_at=(120, 282)); b = View(a, s, "bottom", (298, 178), k, "REDUCER SIDE, Z = 0", taps=TAPS, label_at=(296, 282))
    x = View(a, s, "front", (120, 48), k, "SECTION A-A (Y = 0), FOOT ABOVE", cut=("Y", 0, -1), taps=TAPS, label_at=(120, 28)); t.plane("Y", 0, "A", (0, 1, 0), ext=4)
    B = s.bounding_box(); lo, hi = tuple(B.min), tuple(B.max)
    t.dim((lo[0], 0, 3), (hi[0], 0, 3), "T", 0, pre="Ø", tol=" ±0.1"); t.dim((0, 0, 22), (0, 24.6, 22), "L", 0)
    marks(t, pl, c, ["H1", "H2", "H3", "H4"]); marks(b, pl, c, ["H5"]); b.note((22.55 * math.cos(-.8), 22.55 * math.sin(-.8), 0), (-34, -46), "Ø45.1 +0.05/0 AFTER THE FINISH")
    W = cross_flat(D, 24.6, 7.2); q = t.pt((W[1], 24.6, 14)); t.note(q, (44, 30), "W", "7.2 × 8 deep")
    x.dim((-32, 0, 0), (-32, 0, 22), "L", 0, tol=" ±0.1"); x.dim((22.55, 0, 0), (22.55, 0, 11.5), "R", 0, tol=" ±0.05"); x.dim((hi[0], 0, 0), (hi[0], 0, 5), "R", 1); x.dim((-39.5, 0, -5.8), (-39.5, 0, 0), "L", 1, tol=" ±0.1"); x.dim((-32, 0, 22), (32, 0, 22), "T", 0, pre="Ø")
    a.text(300, 72, "HOLES H1 TO H5, FITS, EDGES: SHEET 2", 2.6, "l", bold=True)
    notes = common(c, s, "1.2 behind the drill point of H2 and H4, 1.2 between the threads H2 and the well or the groove of the wires, 1.3 behind the drill point of H5", "the collar, the face Z 0 and the foot face") + [
        "AFTER THE FINISH: recess Ø45.1 +0.05/0, 11.5 ±0.05 deep, radius at its floor 0.3 at most.",
        "First side, from the reducer: the face Z 0, the recess, the collar (corner at its foot R0.3 at most), the step on the edge of the disc, H5. Second side, from the foot: everything else. Nothing on the edges.",
        "Collar: Ø79 ±0.1, on the axis of the recess within 0.1; Ø64.6 ±0.1 inside; 5.8 ±0.1 high from Z 0; edge 0.5 × 45°. A rubber ring sits there and on the flat face Z 0 round it: no scratch and no contact mark there.",
        "Disc: Ø87 ±0.1, 5 thick, with a step Ø83 ±0.1, 2 ±0.05 deep, on its edge at Z 0. A printed ring lies in this step.",
        "H2 to H5 are blind and must not come through: the only hole through the middle is the well Ø12.6. H2 and H4: 9.3 deep in all at most, full thread over 6.5, so 1.3 to 1.5 of run-out only: finish with a bottoming tap.",
        "Face Z 0 inside the collar flat within 0.03. Foot face Z 22 parallel to it within 0.05.",
        "Edges W, all round the mouth of the groove of the wires in the flat side, its floor included: rounded 0.5 to 0.8. All the other edges of the groove and of the well, both ends: rounded 0.5. No burr: wires press there.",
        "Position of H1 to H5: Ø0.2 to the axis of the recess. Outside shape: STEP file. Corner between the foot and the disc, on the foot side: R0.5 at most, a printed housing lies there.",
        "Edges broken 0.3 elsewhere. Ra 3.2 or better everywhere, blasting included. Other sizes: ISO 2768-m. Zero: axis of the recess, contact face Z 0, as in the STEP file."]
    z = page(c, s, name, "1.5:1", 2, 2, notes); R = rows(c, pl, {q: XY for q in pl}); R[0][3] = ring(pl["H1"])
    z.table(20, 284, "HOLES", HEAD, R, h=2.1, pitch=5.4); z.write_notes(20, 232, 205, h=2.5, pitch=4.3)
    m = s.rotate(bd.Axis.Z, -63); v = View(z, m, "front", (312, 172), k, "SECTION ALONG THE GROOVE OF THE WIRES (1.5:1), FOOT ABOVE", cut=("Y", 0, -1), taps=TAPS, label_at=(318, 229), thin=.01)
    L = 24.6 / D[1]; v.dim((-6.3, 0, 22), (6.3, 0, 14), "T", 0, pre="Ø"); v.dim((0, 0, 14), (L, 0, 22), "R", 0); v.note((L, 0, 14), (22, -3), "W")
    v.dim((-32.3, 0, 0), (32.3, 0, 0), "B", 0, pre="Ø", tol=" ±0.1"); v.dim((-39.5, 0, -3), (39.5, 0, -3), "B", 1, pre="Ø", tol=" ±0.1"); v.dim((-43.5, 0, 2), (-41.5, 0, 0), "L", 0, tol=" ±0.05"); v.dim((-41.5, 0, 0), (41.5, 0, 0), "B", 2, pre="Ø", tol=" ±0.1"); v.dim((-43.5, 0, 5), (43.5, 0, 5), "B", 3, pre="Ø", tol=" ±0.1")
    iso(z, s, (285, 101), .66, (.5, 1.2, 1.1), "FOOT SIDE"); iso(z, s, (368, 101), .66, (-.7, -1.2, -1.1), "REDUCER SIDE"); return [a, z]


def cross_flat(d, y, w):
    """where the two sides of a groove of width w along d, through the axis, meet the flat side at y"""
    c = y * d[0] / d[1]; h = w / 2 / d[1]; return c - h, c + h


def sb31(s):
    """the clear door: an option, in plastic. Its own title block and its own notes"""
    c, name = "SB-31", "Clear door"; pl = places(c, s); O = (6.5, 0, 0); V = f"{s.volume:,.0f}".replace(",", " "); sheet.ISSUE[c] = ("2027-01-02", "HEMY v2.1, option")
    def page(n, notes=()):
        a = Sheet(c, name, "POLYCARBONATE, CLEAR", "A3", "1:1", "", f"{n} / 2", notes=list(notes)); x, y = a.tb[:2]
        a.text(x + 69.6, y + 18.6, "AS MACHINED, MIDDLE", 2.1); a.text(x + 69.6, y + 14.8, "LEFT AS THE SHEET", 2.1); a.text(x, y + 53.5, "QUANTITY: 2 PIECES, IDENTICAL", 3.2, bold=True); return a
    a = page(1)
    t = View(a, s, "front", (106, 132), 1, "INSIDE FACE (GROOVE)", origin=O, label_at=(106, 283)); o = View(a, s, "back", (300, 132), 1, "OUTSIDE FACE", origin=O, label_at=(300, 283)); marks(o, pl, c, "A")
    t.dim((-54, 52, 60), (67, 52, 60), "T", 0, tol=" ±0.1"); t.dim((-54, 52, 0), (-54, 52, 129), "L", 1, tol=" ±0.1"); o.dim((67, 56.5, 60), (57, 58, 60), "T", 0); o.dim((-54, 56.5, 0), (-54, 56.5, 10), "R", 0)
    t.plane("Z", 48.5, "A", (0, 0, -1), ext=4); t.note((65.55, 52, .837), (8, -9), "four corners cut", "2.9 × 1.67 (30°)")
    q = View(a, s & box(-60, -36, 50, 60, 40, 60), "top", (110, 66), 6, "SECTION A-A, LEFT EDGE (6:1), INSIDE FACE BELOW", origin=(-54, 52, 0), cut=("Z", 48.5, 1), full=s, label_at=(165, 112))
    q.dim((-54, 52, 48.5), (-50.35, 52, 48.5), "B", 0); q.dim((-54, 52, 48.5), (-47.9, 52, 48.5), "B", 1); q.dim((-47.9, 52, 48.5), (-45.2, 52, 48.5), "B", 0, tol=" +0.1/0", shift=41)
    q.dim((-54, 52, 48.5), (-54, 56.5, 48.5), "L", 0, tol=" ±0.1"); q.dim((-36, 52, 48.5), (-36, 58, 48.5), "R", 1, tol=" SHEET"); q.dim((-45.2, 52, 48.5), (-45.2, 53.5, 48.5), "R", 0, tol=" +0.05/0")
    q.note((-43.6, 57.6, 48.5), (-14, 4), "0.8 × 45°"); q.note((-53.85, 56.35, 48.5), (-10, 12), "0.3 × 45°"); a.text(262, 82, SHEET2, 2.6, "l", bold=True)
    notes = [f"The STEP file gives the shape, this drawing the fits and the look. Right file: volume {V} mm³. This part is an option: it takes the place of the aluminium door SB-05.",
        f"Clear polycarbonate (PC), flat sheet of 6, without tint. NOT acrylic (PMMA): it cracks round the screws. Two identical pieces, {s.volume * 1.2e-3:.0f} g each. If the shop has a sheet protected against UV on one side: that side outside.",
        "MIDDLE OF THE TWO LARGE FACES: do not machine it, do not polish it. It stays the clear surface of the sheet. Keep the protective film on it until the part is packed: no scratch.",
        "Machined places (frame, groove, holes, edges): as machined, Ra 3.2, they may be matte. No bead blasting, no paint, no vapour polishing.",
        "Thickness: that of the sheet, 6 ±0.3. Measured from the INSIDE face: frame 4.5 ±0.1 thick, groove 1.5 +0.05/0 deep.",
        "Groove for an O-ring, all round: 2.7 wide +0.1/0, 1.5 deep +0.05/0, corners R3.65 inside and R6.35 outside, no burr, no scratch.",
        "Inside corners at the foot of the frame and of the groove: a small radius, 0.2 to 0.4. A sharp corner starts a crack.",
        "Inside face flat within 0.2, the door free on a table. Sharp tools, air or a coolant for polycarbonate: no alcohol, no acetone, no cutting oil.",
        "Thin place, wanted: 0.75 between the holes and the groove. No thread and no countersink on this part.",
        "Edges as in the STEP file, others broken 0.2, no burr: hands touch them. Other sizes: ISO 2768-m. Zero of the table: centre of the door. In the STEP file it is at X 6.5, Z 64.5.",
        "Fitting: O-ring 135 × 2. Sixteen button heads M3 × 10, ISO 7380, each on a washer 7 × 0.5. Crosswise in two rounds, 0.3 N·m, NOT the 0.8 N·m of the aluminium door. No threadlocker, and only silicone grease."]
    z = page(2, notes)
    z.table(20, 284, "HOLES", HEAD, rows(c, pl, dict(A=lambda p: (p[0] - 6.5, p[2] - 64.5))), h=2.2, pitch=5.4); z.write_notes(20, 262, 205, h=2.5, pitch=4.5)
    iso(z, s, (285, 130), .7, (.8, 1.2, .6), "OUTSIDE"); iso(z, s, (365, 130), .7, (.8, -1.2, .6), "INSIDE"); return [a, z]


SHEETS = {"SB-01": sb01, "SB-02": sb02, "SB-03": sb03, "SB-04": sb04, "SB-05": sb05, "SB-10": sb10, "SB-11": sb11, "SB-31": sb31}
if __name__ == "__main__":
    bad = 0
    for c in sys.argv[1:] or PARTS:
        NOW[0] = c; S = bd.import_step(os.path.join(RACINE, codes.publie(c))).solids(); assert len(S) == 1 and S[0].is_valid
        L = SHEETS[c](S[0]); f = os.path.join(os.environ.get("HEMY_DRAWINGS") or os.path.join(RACINE, "hemy-v2.1/drawings"), codes.label(c) + ".pdf")
        for n, q in enumerate(L, 1):
            q.place_tags(); r = q.check(); bad += len(r); print(c, "page", n, "clean" if not r else f"{len(r)} remarks"); [print("   ", w) for w in r]
        open(f, "wb").write(pdf(L))
    sys.exit(1 if bad else 0)
