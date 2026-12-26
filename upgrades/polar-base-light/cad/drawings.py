#!/usr/bin/env python3
"""Workshop drawings of the six machined parts, one PDF each, from the same model as the STEP files.
Designed and calculated only, never built or tested.   python drawings.py [B01 ...]   (HEMY_DRAWINGS = other output folder)"""
import math
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import model as M
import params as p
from sheet import ALU, FULL, TH, View, Sheet, g, holes, iso, outline_table, pdf

FIN = "AS MACHINED OR ANODISED"
STEPN = ("The STEP file gives the shape. Threads are plain holes of the tap-drill size there: this sheet gives threads and depths. "
         "No part of this base has a tight fit.")
EDGE = "Break all edges 0.2 to 0.4. Do not chamfer the threaded holes more than 0.5."
POS = "Positions of holes: ± 0.1. Other sizes without a tolerance: ISO 2768-m."
SEATN = (f"Cone seats: drill Ø{g(p.SEAT[0])}, 5 deep, then a chamfer 45° (cone 90°) to Ø{g(p.SEAT[1])}, on both sides. Both seats on one line within 0.1. "
         "The points of set screws M8 turn in them.")
rad = math.radians


def table_rows(hs, i, j, t, along=0, extra=lambda h: "–"):
    rows = []
    for n, h in enumerate(hs, 1):
        d, lo, hi = min(h.steps)
        length = max(q[2] for q in h.steps) - min(q[1] for q in h.steps)
        th = TH.get(d)
        rows.append([str(n), g(h.at[i]), g(h.at[j]), "Ø" + g(d), "through" if length > t - 0.05 else g(length), FULL[th] if th else "–", extra(h)])
    return rows


HEAD = ["No.", "X", "Y", "drill", "depth", "thread", "also"]


def b01():
    s = M.b01()
    x, y0, y1, h = p.X_B01, p.Y_AZ - 9.5, 40.0, p.T_B01 + p.H_BOSS
    sh = Sheet("B01", "Tripod plate", ALU, "A3", "1:1", FIN, notes=[
        STEPN, EDGE, POS, "Zero of all positions: centre of the boss.",
        f"Pocket for a steel nut 3/8\"-16 UNC (14.29 across flats): 14.9 +0.2/0 across flats, corners R1.5 at most, from the top, {g(p.Z_NUT38)} ± 0.1 of metal below.",
        "The large face round the boss is a sliding face: flat within 0.1, no scratches."])
    v = View(sh, s, "top", (88, 225), 1.0, "TOP VIEW", taps=TH, label_at=(40, 279))
    a = View(sh, s, "front", (88, 144), 1.0, "SECTION A-A", cut=("Y", 0, -1), taps=TH, label_at=(88, 130), thin=0.01)
    v.plane("Y", 0, "A", (0, 1, 0), ext=0)
    v.dim((-x, 0, p.T_B01), (x, 0, p.T_B01), "T", 0, check=False)
    v.dim((0, y0, p.T_B01), (0, y1, p.T_B01), "L", 1, check=False)
    v.dim((0, y0, p.T_B01), (0, 0, p.T_B01), "L", 0, check=False)
    a.dim((x, 0, 0), (x, 0, p.T_B01), "R", 0, check=False)
    a.dim((x, 0, 0), (p.D_BOSS / 2, 0, h), "R", 1, check=False)
    a.dim((-p.D_BOSS / 2, 0, h), (p.D_BOSS / 2, 0, h), "T", 0, pre="Ø", check=False)
    a.note((6.0, 0, p.Z_NUT38), (34, -10), f"floor {g(p.Z_NUT38)}", check=False)
    hs = sorted(holes(s, (0, 0, 1)), key=lambda q: (-min(q.steps)[0], q.at[1], q.at[0]))
    for n, q in enumerate(hs, 1):
        v.mark((q.at[0], q.at[1], 8), str(n), min(q.steps)[0] / 2, 45)
    use = lambda q: "in the floor of the hexagon pocket" if min(q.steps)[0] > 9 else "tripod, on R30" if abs(math.hypot(*q.at[:2]) - 30) < 0.05 else "rod end" if q.at[1] < -35 else "hold-down"
    sh.table(165, 283, "HOLES", HEAD, table_rows(hs, 0, 1, p.Z_NUT38, extra=use))
    outline_table(sh, s, "Z", 1.0, "OUTLINE", (335, 225), 0.55, (165, 225))
    iso(sh, s, (330, 122), 0.7, (-1, -1.4, 1.2))
    sh.write_notes(20, 118, 190)
    return sh


def b02():
    s = M.b02()
    xo = p.X_B02
    sh = Sheet("B02", "Azimuth plate", ALU, "A3", "1:1", FIN, notes=[
        STEPN, EDGE, POS, "Zero of all positions: centre of the bore. No threads in this part.",
        "The two windows only save weight: as in the STEP file.", "The three slots are straight, square to the line from their middle to the centre of the bore.",
        "The face with the counterbores is the sliding face: flat within 0.1, no scratches."])
    v = View(sh, s, "bottom", (75, 216), 1.0, "VIEW FROM BELOW (COUNTERBORES)", label_at=(75, 277), taps={})
    a = View(sh, s, "back", (75, 144), 1.0, "SECTION A-A", cut=("Y", p.Y_FOOT[2], 1), label_at=(75, 130), thin=0.01, origin=(0, 0, p.Z1))
    z = p.Z1
    v.plane("Y", p.Y_FOOT[2], "A", (0, -1, 0), ext=2)
    v.dim((-xo, 0, z), (xo, 0, z), "B", 0, check=False)
    v.dim((0, -29, z), (0, 0, z), "R", 1, check=False)
    v.dim((0, -29, z), (0, 48, z), "R", 2, check=False)
    a.dim((-xo, 0, z), (-xo, 0, p.Z2), "R", 0, check=False)
    hs = sorted(holes(s, (0, 0, 1)), key=lambda q: (-min(q.steps)[0], q.at[0], q.at[1]))
    for n, q in enumerate(hs, 1):
        v.mark((q.at[0], q.at[1], z), str(n), max(k[0] for k in q.steps) / 2, 45)
    ex = lambda q: f"counterbore Ø{g(max(k[0] for k in q.steps))} × 4.6" if len(q.steps) > 1 else "pocket for the tripod screw, from below" if min(q.steps)[0] == p.D_WELL else "centre bore"
    x, y = sh.table(165, 283, "HOLES", HEAD, table_rows(hs, 0, 1, 9.9, extra=ex))
    rows = [[c, g(hx), g(hy), g(p.W_SLOT), g(p.slot_length(hx, hy)), g((math.degrees(math.atan2(hy, hx)) + 90) % 180) + "°"]
            for c, (hx, hy) in zip("abc", p.HOLD)]
    for c, (hx, hy) in zip("abc", p.HOLD):
        v.mark((hx, hy, z), c, 0, 90)
    sh.table(165, y - 3, "SLOTS WITH ROUND ENDS", ["", "X", "Y", "width", "length", "direction"], rows)
    outline_table(sh, s, "Z", p.Z1 + 1, "OUTLINE", (358, 226), 0.5, (250, y - 3))
    iso(sh, s, (200, 150), 0.6, (-1, -1.4, 1.2))
    sh.write_notes(20, 114, 190)
    return sh


def b03():
    s = M.b03()
    y0 = p.Y_B - p.R_END
    sh = Sheet("B03", "Cheek (make 2)", ALU, "A3", "1:1", FIN, notes=[
        STEPN, EDGE, POS, "The two windows only save weight: as in the STEP file.", "The two cheeks are the same part. Zero of all positions: Y from the centre of the base, Z from the tripod plane, as in the STEP file.",
        "Threads M8: right through the thickness, clean at both ends. A cone-point set screw goes through each.",
        "The long lower face stands on the azimuth plate: flat, and square to the large faces within 0.1."])
    X = -p.X_CHEEK
    v = View(sh, s, "west", (120, 200), 1.0, "SIDE VIEW", taps=TH, label_at=(45, 268))
    b = View(sh, s, ((0, -1, 0), (-1, 0, 0)), (120, 165), 1.0, "VIEW FROM BELOW", taps=TH, label_at=(125, 146), origin=(-p.X_FOOT, 0, 0))
    Q = lambda y, z: (-p.X_OUT, y, z)
    ye = p.Y_P + p.R_END
    v.dim(Q(p.Y_P, p.Z_P), Q(p.Y_B, p.Z_B), "T", 0, check=False)
    v.dim(Q(ye, p.Z2), Q(y0, p.Z_B), "T", 1, check=False)
    v.dim(Q(ye, p.Z2), Q(p.Y_P, p.Z_P), "L", 0, check=False)
    v.dim(Q(p.Y_B, p.Z_B), Q(p.Y_P, p.Z_P), "R", 1, check=False)
    v.dim(Q(p.Y_AZ, p.Z_AZ), Q(p.Y_AZ, p.Z2), "R", 0, check=False)
    v.radius(Q(p.Y_P, p.Z_P), p.R_END, 120, (-10, 8))
    v.radius(Q(p.Y_B, p.Z_B), p.R_END, 45, (12, 10))
    B = lambda x, y: (x, y, p.Z2)
    b.dim(B(-p.X_OUT, ye), B(X, ye), "L", 1, check=False)
    b.dim(B(-p.X_FOOT, ye), B(X, ye), "L", 0, check=False)
    hs = sorted(holes(s, (1, 0, 0)), key=lambda q: -q.at[1])
    rows = [[str(n), g(q.at[1]), g(q.at[2]), "Ø" + g(min(q.steps)[0]), "through", FULL.get(TH.get(min(q.steps)[0]), "–"),
             {0: "altitude pivot", 1: "azimuth screw", 2: "yoke"}[n - 1]] for n, q in enumerate(hs, 1)]
    for n, q in enumerate(hs, 1):
        v.mark(Q(q.at[1], q.at[2]), str(n), min(q.steps)[0] / 2, 200)
    x, y = sh.table(215, 283, "CROSS HOLES", ["No.", "Y", "Z", "drill", "depth", "thread", "for"], rows)
    fs = sorted(holes(s, (0, 0, 1)), key=lambda q: -q.at[1])
    for n, q in enumerate(fs, 1):
        b.mark((q.at[0], q.at[1], p.Z2), "f" + str(n), 2.5, 90)
    x, y = sh.table(215, y - 4, "FOOT THREADS, FROM BELOW, IN THE MIDDLE OF THE THICKNESS", ["No.", "Y", "drill", "depth", "thread", "full"],
                    [["f" + str(n), g(q.at[1]), "Ø5", "17.5", FULL["M6"], "11.5 at least"] for n, q in enumerate(fs, 1)])
    outline_table(sh, s, "X", -p.X_CHEEK - 1.5, "OUTLINE", (375, 175), 0.45, (215, y - 6), ax=("Y", "Z"), off=(0, 0))
    iso(sh, s, (375, 108), 0.6, (-1, -1.0, 0.8))
    sh.write_notes(20, 130, 190)
    return sh


def b04():
    s = M.b04()
    h = p.T_TILT / 2
    e = p.N_A + 8.5
    sh = Sheet("B04", "Tilt plate", ALU, "A3", "1:1", FIN, notes=[
        STEPN, EDGE, POS, "Zero of all positions: middle of the thickness, on the line of the two cone seats (altitude pivot), middle of the width.",
        SEATN, "The mount sits on the plain large face: flat within 0.05, no scratches.",
        "Threads M8 in the fork: right through each arm, both on one line."])
    v = View(sh, s, "bottom", (75, 176), 1.0, "VIEW FROM BELOW (COUNTERBORES)", taps=TH, label_at=(75, 279))
    w = View(sh, s, "east", (152, 145), 1.0, "SIDE VIEW", taps=TH, label_at=(190, 119))
    Q = lambda x, n: (x, n, -h)
    v.dim(Q(-p.X_TILT, 0), Q(p.X_TILT, 0), "B", 0, check=False)
    v.dim(Q(-p.X_EAR, e), Q(p.X_EAR, e), "B", 2, check=False)
    v.dim(Q(-13.8, e), Q(13.8, e), "B", 1, check=False)
    v.dim(Q(0, 0), Q(0, p.N_A), "R", 0, check=False)
    v.dim(Q(0, -8.5), Q(0, e), "R", 1, check=False)
    v.dim(Q(0, p.N_FORK), Q(0, e), "L", 0, check=False)
    W = lambda n, u: (p.X_TILT, n, u)
    w.dim(W(-8.5, -h), W(-8.5, h), "L", 1, check=False)
    w.dim(W(0, 0), W(p.N_A, 0), "B", 0, check=False)
    w.dim(W(0, 0), W(0, h), "L", 0, check=False)
    w.note(W(p.N_A, 3.4), (-8, 30), "M8, through each arm", check=False)
    w.note(W(0, 3.5), (12, 20), f"Ø{g(p.SEAT[0])} × 5, chamfer to Ø{g(p.SEAT[1])}", "both sides", check=False)
    hs = sorted(holes(s, (0, 0, 1)), key=lambda q: (q.at[1], q.at[0]))
    for n, q in enumerate(hs, 1):
        v.mark((q.at[0], q.at[1], -h), str(n), 5, 45)
    x, y = sh.table(270, 283, "HOLES FOR THE MOUNT", HEAD, table_rows(hs, 0, 1, 13.9 - 4.6, extra=lambda q: "counterbore Ø9.4 × 4.5"))
    outline_table(sh, s, "Z", 5.5, "OUTLINE", (240, 215), 0.5, (270, y - 6))
    iso(sh, s, (372, 100), 0.55, (-1, -1.2, 1.0))
    sh.write_notes(20, 112, 190)
    return sh


def b05():
    s = M.b05()
    x, v_, (f0, f1) = p.YK["x"], p.YK["v"], p.YK["floor"]
    top = p.YK_TOP
    sh = Sheet("B05", "Yoke", ALU, "A3", "1:1", FIN, notes=[
        STEPN, EDGE, POS, "Zero of all positions: on the line of the two cone seats, middle of the length and of the width.", SEATN,
        f"Window {g(p.WIN)} ± 0.15 high. Its lower face carries a needle bearing, its upper face disc springs: flat, and parallel within 0.1."])
    a = View(sh, s, "front", (80, 215), 1.0, "FRONT VIEW", taps={}, label_at=(80, 270), first=14.0)
    t = View(sh, s, "top", (80, 158), 1.0, "TOP VIEW", taps={}, label_at=(80, 141))
    e = View(sh, s, "east", (205, 215), 1.0, "SIDE VIEW", taps={}, label_at=(205, 270))
    c = View(sh, s, "east", (262, 215), 1.0, "SECTION A-A", cut=("X", 0, 1), taps={}, label_at=(262, 270), thin=0.01)
    a.plane("X", 0, "A", (-1, 0, 0), ext=2)
    Q = lambda X, z: (X, -v_, z)
    a.dim(Q(-x, 0), Q(x, 0), "B", 2, check=False)
    a.dim(Q(-p.YK["win"], f1 + 5), Q(p.YK["win"], f1 + 5), "B", 1, check=False)
    a.dim(Q(-x, f0), Q(-x, 0), "L", 0, check=False)
    a.dim(Q(-x, 0), Q(-p.YK["win"], f1), "L", 1, check=False)
    a.dim(Q(-x, f0), Q(-x, top), "L", 2, check=False)
    a.dim(Q(p.YK["win"], f1), Q(p.YK["win"], f1 + p.WIN), "R", 0, check=False)
    a.note(Q(p.YK["win"] - 0.88, f1 + p.WIN - 0.88), (18, 16), "4 × R3", check=False)
    hx, hz = p.X_YHOLE, p.W_YHOLE
    a.dim(Q(-hx, hz), Q(hx, hz), "B", 0, check=False)
    a.dim(Q(hx, f0), Q(hx, hz), "R", 1, check=False)
    a.note(Q(hx + p.D_YHOLE / 2 * 0.707, hz - p.D_YHOLE / 2 * 0.707), (26, -14), f"2 × Ø{g(p.D_YHOLE)}, through, plain", check=False)
    t.dim((-x, -v_, top), (-x, v_, top), "L", 0, check=False)
    C = lambda v, z: (0, v, z)
    c.dim(C(-p.D_PLAIN / 2, top), C(p.D_PLAIN / 2, top), "T", 0, pre="Ø", check=False)
    c.dim(C(v_, f0), C(v_, f1), "R", 0, check=False)
    c.dim(C(v_, f1 + p.WIN), C(v_, top), "R", 1, check=False)
    c.note(C(-v_ + 1.5, f0 + 1.5), (-6, -14), "3 × 45°, both edges", check=False)
    e.note((x, -p.SEAT[1] / 2 * 0.707, -p.SEAT[1] / 2 * 0.707), (-10, -22), f"Ø{g(p.SEAT[0])} × 5, chamfer", f"to Ø{g(p.SEAT[1])}, both ends", check=False)
    iso(sh, s, (348, 215), 1.1, (-1, -1.4, 0.9))
    sh.write_notes(20, 128, 190)
    return sh


def b06():
    s = M.b06()
    b = p.BAR
    sh = Sheet("B06", "Altitude bar", ALU, "A3", "2:1", FIN, notes=[
        STEPN, EDGE, POS, SEATN, "Thread M6: right through, square to the line of the seats. A nut is tightened on each of the two faces round it: flat.",
        "At home: square bar 15 x 15 filed to 13 x 11 is as good. The outside sizes are free by 0.5 mm."])
    a = View(sh, s, "front", (90, 215), 2.0, "FRONT VIEW", taps=TH, label_at=(90, 252))
    t = View(sh, s, "top", (90, 160), 2.0, "TOP VIEW", taps=TH, label_at=(90, 134))
    c = View(sh, s, "east", (190, 215), 2.0, "SIDE VIEW", taps=TH, label_at=(190, 252))
    a.dim((-b["x"], 0, 0), (b["x"], 0, 0), "B", 0, check=False)
    a.dim((-b["x"], 0, -b["w"]), (-b["x"], 0, b["w"]), "L", 0, check=False)
    t.dim((0, -b["v"], b["w"]), (0, b["v"], b["w"]), "L", 0, check=False)
    t.note((2.5, 0, b["w"]), (30, 12), "M6 × 1 – 6H, through", check=False)
    c.note((b["x"], 3.6, 0), (22, -14), f"Ø{g(p.SEAT[0])} × 5, chamfer", f"to Ø{g(p.SEAT[1])}, both ends", check=False)
    iso(sh, s, (320, 215), 2.2, (-1, -1.4, 0.9))
    sh.write_notes(20, 118, 190)
    return sh


ALL = dict(B01=(b01, "PL-B01 Tripod plate"), B02=(b02, "PL-B02 Azimuth plate"), B03=(b03, "PL-B03 Cheek"), B04=(b04, "PL-B04 Tilt plate"),
           B05=(b05, "PL-B05 Yoke"), B06=(b06, "PL-B06 Altitude bar"))

if __name__ == "__main__":
    OUT = os.environ.get("HEMY_DRAWINGS") or os.path.join(HERE, "..", "drawings")
    os.makedirs(OUT, exist_ok=True)
    bad = 0
    for k in sys.argv[1:] or list(ALL):
        f, n = ALL[k]
        q = f()
        q.place_tags()
        r = q.check()
        open(os.path.join(OUT, n + ".pdf"), "wb").write(pdf([q]))
        print(k, "clean" if not r else f"{len(r)} remarks")
        for t in r:
            print("   ", t)
        bad += len(r)
    sys.exit(1 if bad else 0)
