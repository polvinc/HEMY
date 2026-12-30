#!/usr/bin/env python3
"""Workshop drawings of the machined parts, one PDF each, from the same model as the STEP files.
Designed and calculated only, never built or tested.   python drawings.py [B01 ...]   (HEMY_DRAWINGS = other output folder)"""
import math
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import model as M
import motors as K
import params as p
from sheet import ALU, FULL, TH, View, Sheet, g, holes, iso, outline_table, pdf

FIN = "AS MACHINED OR ANODISED"
STEPN = ("The STEP file gives the shape. It lies flat, with one corner at zero: this sheet has its own zero. Threads are plain holes of the tap-drill "
         "size there: this sheet gives threads and depths. No part of this base has a tight fit.")
EDGE = "Break all edges 0.2 to 0.4. Do not chamfer the threaded holes more than 0.5."
POS = "Positions of holes: ± 0.1. Other sizes without a tolerance: ISO 2768-m."
SEATN = (f"Cone seats: drill Ø{g(p.SEAT[0])}, {g(p.SEAT_M)} deep, then a chamfer 45° (cone 90°) to Ø{g(p.SEAT[1])}, on both sides. Both seats on one line within 0.1. "
         "The points of set screws M8 turn in them.")
HOME = "NOT FOR THE SHOP, made at home: "
CLAMP = "screw M4 × 16 clamps it: "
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
    x, t, y0, y1, h, b = p.X_PLATE, p.X_TONGUE, p.Y_TONGUE, p.Y_N, p.T_B01, p.BOSS
    low = h - p.RELIEF
    sh = Sheet("B01", "Tripod plate", ALU, "A3", "1:1", FIN, notes=[
        STEPN, EDGE, POS, "Zero of all positions: centre of the boss, under side of the plate.",
        f"Boss: Ø{g(b['d'])} 0/-0.05, for a ball bearing of {g(p.BALL[0])}. The bearing stands on the ledge Ø{g(b['ledge'])}. Thread 3/8-16 UNC right through: the screw of a tripod. "
        "If you do not have this tap: leave the plain hole of 8.0 and tell us.",
        f"Four pads at the corners, {g(p.W_TAPE)} wide from the sides: north from Y {g(p.TAPE[0][2])}, south up to Y {g(p.TAPE[2][3])}. They are {g(h)} high, the rest of the face is {g(p.RELIEF)} lower. "
        "They are the sliding face: on one level within 0.05, no scratches.",
        f"Hole Ø{g(p.D_BN + p.FIT)} +0.1/0 in the tongue: a bush of {g(p.D_BN)} turns in it. Slit {g(p.W_CL)} wide from this hole to the east side, on Y {g(p.Y_CL)}. A {CLAMP}on X {g(p.X_CL)}, "
        f"{g(p.Z_CL)} above the under side, from the south: Ø4.5 to the slit, behind it Ø{g(p.TAP['M4'])}, 11 deep, M4 × 0.7. Its head sits in the notch: up to Y {g(p.NOTCH[1])}, from X {g(p.NOTCH[0])}.",
        "The four windows only save weight: as in the STEP file."])
    v = View(sh, s, "top", (88, 222), 1.0, "TOP VIEW", taps=TH, label_at=(40, 281))
    a = View(sh, s, "front", (88, 129), 1.0, "SECTION A-A", cut=("Y", 0, -1), taps=TH, label_at=(88, 114), thin=0.01)
    v.plane("Y", 0, "A", (0, 1, 0), ext=0)
    v.dim((-x, 0, h), (x, 0, h), "T", 0, check=False)
    v.dim((-t, y0, h), (t, y0, h), "B", 0, check=False)
    v.dim((0, y0, h), (0, y1, h), "L", 1, check=False)
    v.dim((0, y0, h), (0, 0, h), "L", 0, check=False)
    v.note((p.NOTCH[0] + 4, p.NOTCH[1], h), (26, -7), f"notch, R{g(p.NOTCH[2])}", check=False)
    v.note((t - 1, p.Y_CL, h), (26, 9), f"slit {g(p.W_CL)}", check=False)
    a.dim((x, 0, 0), (x, 0, low), "R", 0, check=False)
    a.dim((-b["d"] / 2, 0, b["top"]), (b["d"] / 2, 0, b["top"]), "T", 0, pre="Ø", check=False)
    a.dim((-x, 0, 0), (-b["ledge"] / 2, 0, p.Z_BALL), "L", 0, check=False)
    a.dim((-x, 0, 0), (-b["d"] / 2, 0, b["top"]), "L", 1, check=False)
    hs = sorted(holes(s, (0, 0, 1)), key=lambda q: (-min(q.steps)[0], q.at[1], q.at[0]))
    for n, q in enumerate(hs, 1):
        v.mark((q.at[0], q.at[1], b["top"]), str(n), min(q.steps)[0] / 2, 45)
    use = lambda q: {g(p.D_BN + p.FIT): "PLAIN, azimuth nut", g(p.TAP["3/8"]): "screw of the tripod", g(p.TAP["M3"]): "in the top of the boss, 6 of thread"}.get(
        g(min(q.steps)[0]), "tripod, on R30" if abs(math.hypot(*q.at[:2]) - 30) < 0.05 else "column, in a pad" if any(math.dist(q.at[:2], c) < 0.1 for c in p.COL) else "hold-down")
    tx, ty = sh.table(165, 283, "HOLES FROM ABOVE", HEAD, table_rows(hs, 0, 1, low, extra=use))
    outline_table(sh, s, "Z", 1.0, "OUTLINE", (335, 215), 0.5, (165, ty - 3))
    iso(sh, s, (345, 125), 0.7, (-1, -1.4, 1.2))
    sh.write_notes(20, 108, 141)
    return sh

def b02():
    s = M.b02()
    xo, z = p.X_PLATE, p.Z1
    d, c = p.BALL[1] + p.FIT, p.CLAMP_B
    seat = p.Z_BALL + p.BALL[2] - p.Z1
    sh = Sheet("B02", "Azimuth plate", ALU, "A3", "1:1", FIN, notes=[
        STEPN, EDGE, POS, "Zero of all positions: centre of the bore.",
        f"Bore Ø{g(d)} +0.05/0, {g(seat)} ± 0.05 deep from below, for a ball bearing of {g(p.BALL[1])}. Then Ø{g(p.LIP)} through: the bearing lies against this edge.",
        f"Round the bore: three pockets Ø{g(c['d'])}, {g(p.Z_BALL + c['more'] - p.Z1)} deep from below, each with a thread M3 through the rest of the thickness.",
        "The two windows only save weight: as in the STEP file.", "The three slots are straight, square to the line from their middle to the centre of the bore.",
        "The face with the counterbores is the sliding face: flat within 0.1, no scratches."])
    v = View(sh, s, "bottom", (75, 216), 1.0, "VIEW FROM BELOW (COUNTERBORES)", label_at=(75, 277), taps={})
    a = View(sh, s, "back", (75, 144), 1.0, "SECTION A-A", cut=("Y", p.Y_FOOT[2], 1), label_at=(75, 130), thin=0.01, origin=(0, 0, p.Z1))
    v.plane("Y", p.Y_FOOT[2], "A", (0, -1, 0), ext=2)
    v.dim((-xo, 0, z), (xo, 0, z), "B", 0, check=False)
    v.dim((0, p.Y_EAR, z), (0, 0, z), "R", 1, check=False)
    v.dim((0, p.Y_EAR, z), (0, p.Y_N, z), "R", 2, check=False)
    a.dim((-xo, 0, z), (-xo, 0, p.Z2), "R", 0, check=False)
    hs = sorted(holes(s, (0, 0, 1)), key=lambda q: (-min(q.steps)[0], q.at[0], q.at[1]))
    for n, q in enumerate(hs, 1):
        v.mark((q.at[0], q.at[1], z), str(n), max(k[0] for k in q.steps) / 2, 45)
    ex = lambda q: {g(p.LIP): f"Ø{g(d)} × {g(seat)} from below", g(p.TAP["M3"]): f"pocket Ø{g(c['d'])} × {g(p.Z_BALL + c['more'] - p.Z1)}"}.get(g(min(q.steps)[0]), f"counterbore Ø{g(max(k[0] for k in q.steps))} × {g(p.C_FOOT)}")
    x, y = sh.table(165, 283, "HOLES", HEAD, table_rows(hs, 0, 1, 7.9, extra=ex))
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
    y0, ye = p.Y_B - p.R_B, p.Y_P + p.R_P
    sh = Sheet("B03", "Cheek (make 2)", ALU, "A3", "1:1", FIN, notes=[
        STEPN, EDGE, POS, "The two cheeks are the same part. Zero of all positions: the azimuth axis (Y) and the under side of the tripod plate (Z), not the corner of the part.",
        f"Holes Ø{g(p.PIV['bush'] + p.FIT)} and Ø{g(10 + p.FIT)}: PLAIN, +0.1/0. Thread M8: right through the thickness, clean at both ends. A cone-point set screw goes through it.",
        f"Slit {g(p.SLIT['w'])} wide below the hole Ø{g(p.PIV['bush'] + p.FIT)}, open at its lower end: nothing stands below the finger on its north side. A {CLAMP}in the middle of the thickness, "
        f"{g(p.SLIT['zm'] - p.Z2)} above the long lower face, from the north: Ø4.5 to the slit, behind it Ø{g(p.TAP['M4'])}, {g(p.Y_P - p.SLIT['w'] / 2 - ye + 21.5)} deep, M4 × 0.7.",
        f"Threads M6 from below: drill {g(p.H_FOOT)} deep, {g(p.F_FOOT)} of full thread at least. The screws go {g(p.L_FOOT - p.T_B02 + p.C_FOOT)} deep.",
        "The long lower face stands on the azimuth plate: flat, and square to the large faces within 0.1."])
    X = -p.X_CHEEK
    v = View(sh, s, "west", (120, 200), 1.0, "SIDE VIEW", taps=TH, label_at=(45, 268))
    b = View(sh, s, ((0, -1, 0), (-1, 0, 0)), (120, 165), 1.0, "VIEW FROM BELOW", taps=TH, label_at=(125, 147), origin=(-p.X_FOOT, 0, 0))
    Q = lambda y, z: (-p.X_OUT, y, z)
    v.dim(Q(p.Y_P, p.Z_P), Q(p.Y_B, p.Z_B), "T", 0, check=False)
    v.dim(Q(ye, p.Z2), Q(y0, p.Z_B), "T", 1, check=False)
    v.dim(Q(ye, p.Z2), Q(p.Y_P, p.Z_P), "L", 1, check=False)
    v.dim(Q(ye, p.Z2), Q(ye, p.SLIT["low"]), "L", 0, check=False)
    v.note(Q(p.Y_P, p.SLIT["low"] + 1), (8, -27), f"slit {g(p.SLIT['w'])}", check=False)
    c = View(sh, s, "back", (203, 168), 1.0, "FROM THE NORTH", taps=TH, label_at=(194, 190), origin=(-p.X_FOOT, 0, 38.0))
    c.dim((X, ye, p.Z2), (-p.X_FOOT, ye, p.SLIT["zm"]), "L", 0, check=False)
    v.dim(Q(p.Y_B, p.Z_B), Q(p.Y_P, p.Z_P), "R", 1, check=False)
    v.dim(Q(p.Y_AZ, p.Z_AZ), Q(p.Y_AZ, p.Z2), "R", 0, check=False)
    v.radius(Q(p.Y_P, p.Z_P), p.R_P, 120, (-10, 8))
    v.radius(Q(p.Y_B, p.Z_B), p.R_B, 45, (12, 10))
    k = p.R_LEG * (1 - math.sqrt(0.5))
    v.note(Q(-36.1 + k, p.Z2 - k), (-16, -8), f"R{g(p.R_LEG)}", check=False)
    B = lambda x, y: (x, y, p.Z2)
    b.dim(B(-p.X_OUT, ye), B(X, ye), "L", 1, check=False)
    b.dim(B(-p.X_FOOT, ye), B(X, ye), "L", 0, check=False)
    hs = sorted(holes(s, (1, 0, 0)), key=lambda q: -q.at[1])
    use = {g(p.PIV["bush"] + p.FIT): "altitude pivot, PLAIN", g(10 + p.FIT): "azimuth screw, PLAIN", g(p.TAP["M8"]): "yoke", g(p.TAP["M4"]): "azimuth motor"}
    rows = [[str(n), g(q.at[1]), g(q.at[2]), "Ø" + g(min(q.steps)[0]), "through", FULL.get(TH.get(min(q.steps)[0]), "–"), use[g(min(q.steps)[0])]] for n, q in enumerate(hs, 1)]
    for n, q in enumerate(hs, 1):
        v.mark(Q(q.at[1], q.at[2]), str(n), min(q.steps)[0] / 2, 200)
    x, y = sh.table(215, 283, "CROSS HOLES", ["No.", "Y", "Z", "drill", "depth", "thread", "for"], rows)
    fs = sorted(holes(s, (0, 0, 1)), key=lambda q: -q.at[1])
    for n, q in enumerate(fs, 1):
        b.mark((q.at[0], q.at[1], p.Z2), "f" + str(n), 2.5, 90)
    x, y = sh.table(215, y - 4, "FOOT THREADS, FROM BELOW, IN THE MIDDLE OF THE THICKNESS", ["No.", "Y", "drill", "depth", "thread", "full"],
                    [["f" + str(n), g(q.at[1]), "Ø5", g(p.H_FOOT), FULL["M6"], f"{g(p.F_FOOT)} at least"] for n, q in enumerate(fs, 1)])
    outline_table(sh, s, "X", -p.X_CHEEK - 1.5, "OUTLINE", (375, 178), 0.45, (215, y - 6), ax=("Y", "Z"), off=(0, 0))
    iso(sh, s, (375, 112), 0.6, (-1, -1.0, 0.8))
    sh.write_notes(20, 136, 190)
    return sh

def b04():
    s = M.b04()
    h, e, f = p.T_TILT / 2, p.N_A + 8.0, p.X_FORK
    sh = Sheet("B04", "Tilt plate", ALU, "A3", "1:1", FIN, notes=[
        STEPN, EDGE, POS, "Zero of all positions: middle of the thickness, on the axis of the two blind threads M8 (altitude pivot), middle of the width.",
        f"Two blind threads M8 in the narrow sides, for shoulder screws: drill Ø{g(p.TAP['M8'])}, {g(p.H_PIV)} deep, 14 of full thread at least. Both on one line within 0.1. "
        "The sides round them are flat and square to the threads: the shoulders press there.",
        "The mount sits on the large face on the other side of this view. Both large faces flat within 0.05, no scratches.", "The window only saves weight: as in the STEP file.",
        "Threads M8 in the fork: right through each arm, both on one line."])
    v = View(sh, s, "bottom", (75, 176), 1.0, "VIEW FROM BELOW", taps=TH, label_at=(75, 279))
    w = View(sh, s, "east", (152, 145), 1.0, "SIDE VIEW", taps=TH, label_at=(190, 119))
    Q = lambda x, n: (x, n, -h)
    v.dim(Q(-p.X_TILT, 0), Q(p.X_TILT, 0), "B", 0, check=False)
    v.dim(Q(-p.X_EAR, e), Q(p.X_EAR, e), "B", 2, check=False)
    v.dim(Q(-f, e), Q(f, e), "B", 1, check=False)
    v.dim(Q(0, 0), Q(0, p.N_A), "R", 0, check=False)
    v.dim(Q(0, -8.5), Q(0, e), "R", 1, check=False)
    v.dim(Q(0, p.N_FORK), Q(0, e), "L", 0, check=False)
    W = lambda n, u: (p.X_TILT, n, u)
    w.dim(W(-8.5, -h), W(-8.5, h), "L", 1, check=False)
    w.dim(W(0, 0), W(p.N_A, 0), "B", 0, check=False)
    w.dim(W(0, 0), W(0, h), "L", 0, check=False)
    w.note(W(p.N_A, 3.4), (-8, 30), "M8, through each arm", check=False)
    w.note(W(0, 3.4), (12, 20), f"M8, drill {g(p.H_PIV)} deep", "both sides", check=False)
    hs = sorted(holes(s, (0, 0, 1)), key=lambda q: (-min(q.steps)[0], q.at[1], q.at[0]))
    for n, q in enumerate(hs, 1):
        v.mark((q.at[0], q.at[1], -h), str(n), min(q.steps)[0] / 2, 45)
    use = {g(13.0): "on the RA axis", g(6.6): "M6, near the rim of the flange", g(5.5): "M5, mount flange"}
    x, y = sh.table(270, 283, "HOLES FOR THE MOUNT", HEAD, table_rows(hs, 0, 1, 13.9, extra=lambda q: use[g(min(q.steps)[0])]))
    outline_table(sh, s, "Z", 5.5, "OUTLINE", (240, 215), 0.5, (270, y - 6))
    iso(sh, s, (372, 100), 0.55, (-1, -1.2, 1.0))
    sh.write_notes(20, 112, 190)
    return sh

def b05():
    s = M.b05(False)
    x, v_, (f0, f1), c0 = p.YK["x"], p.YK["v"], p.YK["floor"], p.YK["c"]
    top, d = p.YK_TOP, p.D_FLOOR
    sh = Sheet("B05", "Yoke", ALU, "A3", "1:1", FIN, notes=[
        STEPN, EDGE, POS, "Zero of all positions: on the line of the two cone seats, middle of the length and of the width.", SEATN,
        f"Window {g(p.WIN)} ± 0.15 high. A needle bearing runs on its lower and on its upper face: flat, and parallel within 0.1.",
        f"Hole Ø{g(d)} in the floor, on one line with the hole Ø{g(p.D_PLAIN)} above. No threads in this part.",
        HOME + f"two threads M5 × 0.8 from the south face, only for the altitude motor: on X {g(p.YOKE_M5['x'][0])} and {g(p.YOKE_M5['x'][1])} toward the east, {g(-p.YOKE_M5['w'])} below the line of the seats, drill Ø{g(p.TAP['M5'])}, "
        f"{g(p.YOKE_M5['l'])} deep, never more than 7. Mark them through the holes of the real bracket."])
    a = View(sh, s, "front", (80, 215), 1.0, "FRONT VIEW", taps={}, label_at=(80, 270), first=14.0)
    t = View(sh, s, "top", (80, 158), 1.0, "TOP VIEW", taps={}, label_at=(80, 143))
    e = View(sh, s, "east", (205, 215), 1.0, "SIDE VIEW", taps={}, label_at=(205, 270))
    c = View(sh, s, "east", (262, 215), 1.0, "SECTION A-A", cut=("X", 0, 1), taps={}, label_at=(262, 270), thin=0.01)
    a.plane("X", 0, "A", (-1, 0, 0), ext=2)
    Q = lambda X, z: (X, -v_, z)
    a.dim(Q(-x, 0), Q(x, 0), "B", 1, check=False)
    a.dim(Q(-p.YK["win"], f1 + 5), Q(p.YK["win"], f1 + 5), "B", 0, check=False)
    a.dim(Q(-x + c0, f0), Q(-x, 0), "L", 0, check=False)
    a.dim(Q(-x, 0), Q(-p.YK["win"], f1), "L", 1, check=False)
    a.dim(Q(-x + c0, f0), Q(-x + c0, top), "L", 2, check=False)
    a.dim(Q(p.YK["win"], f1), Q(p.YK["win"], f1 + p.WIN), "R", 0, check=False)
    r = p.YK["r"] * (1 - math.sqrt(0.5))
    a.note(Q(p.YK["win"] - r, f1 + p.WIN - r), (24, 18), f"4 × R{g(p.YK['r'])}", check=False)
    a.note(Q(x - c0 / 2, f0 + c0 / 2), (14, -8), f"4 × {g(c0)} × 45°, outer edges", check=False)
    t.dim((-x, -v_, top), (-x, v_, top), "L", 0, check=False)
    C = lambda v, z: (0, v, z)
    c.dim(C(-p.D_PLAIN / 2, top), C(p.D_PLAIN / 2, top), "T", 0, pre="Ø", check=False)
    c.dim(C(-d / 2, f0), C(d / 2, f0), "B", 0, pre="Ø", check=False)
    c.dim(C(v_, f0), C(v_, f1), "R", 0, check=False)
    c.dim(C(v_, f1 + p.WIN), C(v_, top), "R", 1, check=False)
    e.note((x, -p.SEAT[1] / 2 * 0.707, -p.SEAT[1] / 2 * 0.707), (-10, -26), f"Ø{g(p.SEAT[0])} × {g(p.SEAT_M)}, chamfer", f"to Ø{g(p.SEAT[1])}, both ends", check=False)
    iso(sh, s, (348, 215), 1.1, (-1, -1.4, 0.9))
    sh.write_notes(20, 130, 190)
    return sh

def b06():
    s = M.b06()
    b = p.BAR
    sh = Sheet("B06", "Altitude bar", ALU, "A3", "2:1", FIN, notes=[
        STEPN, EDGE, POS, SEATN, "Thread M6: right through, square to the line of the seats. A nut is tightened on each of the two faces round it: flat.",
        "Threads M3: only in this face, never through: deeper, the holes in the two ends would open into them.", "A piece of square bar 12 × 12 is as good. The outside sizes are free by 0.5 mm."])
    a = View(sh, s, "front", (90, 215), 2.0, "FRONT VIEW", taps=TH, label_at=(90, 252))
    t = View(sh, s, "top", (90, 160), 2.0, "TOP VIEW", taps=TH, label_at=(90, 134))
    c = View(sh, s, "east", (190, 215), 2.0, "SIDE VIEW", taps=TH, label_at=(190, 252))
    a.dim((-b["x"], 0, 0), (b["x"], 0, 0), "B", 0, check=False)
    a.dim((-b["x"], 0, -b["w"]), (-b["x"], 0, b["w"]), "L", 0, check=False)
    h = p.BAR_M3
    a.dim((-h["x"], 0, 0), (h["x"], 0, 0), "T", 0, check=False)
    a.note((h["x"], 0, 0), (30, 20), "2 × M3 – 6H, this face only", f"hole {g(h['l'])} deep, thread {g(h['thread'])}, never deeper", check=False)
    t.dim((0, -b["v"], b["w"]), (0, b["v"], b["w"]), "L", 0, check=False)
    t.note((2.5, 0, b["w"]), (30, 12), "M6 × 1 – 6H, through", check=False)
    c.note((b["x"], 3.6, 0), (22, -14), f"Ø{g(p.SEAT[0])} × 5, chamfer", f"to Ø{g(p.SEAT[1])}, both ends", check=False)
    iso(sh, s, (320, 215), 2.2, (-1, -1.4, 0.9))
    sh.write_notes(20, 118, 190)
    return sh


def b07():
    s = K.b07()
    ys, zs = [q[0][0] for q in K.OUT_B07], [q[0][1] for q in K.OUT_B07]
    b = s.bounding_box()
    sh = Sheet("B07", "Motor plate", ALU, "A3", "1:1", FIN, notes=[
        STEPN, EDGE, POS, "Zero of all positions: the azimuth axis (Y) and the under side of the tripod plate (Z), not the corner of the part.",
        f"Two threads M3 × 0.5, right through the {g(K.T_B07)}: holes 4 and 5. They hold a printed hood. The three other round holes are plain.",
        f"Five slots, all {g(2 * K.TRAVEL)} longer than wide, along Y: one of {g(23)} and four of {g(3.4)}. The table gives the middle of each one. They let the motor slide, to set its belt.",
        "Flat within 0.2. The two large faces: no other work than the holes."])
    Q = lambda y, z: (K.X_A, y, z)
    v = View(sh, s, "west", (30, 200), 1.0, "VIEW ON THE OUTER FACE", taps=TH, label_at=(92, 183))
    e = View(sh, s, "front", (175, 200), 1.0, "EDGE", taps=TH, label_at=(175, 183), origin=(K.X_A + K.T_B07 / 2, 0, 0), centres=False)
    v.dim(Q(b.max.Y, b.max.Z), Q(b.min.Y, b.max.Z), "T", 0, check=False)
    v.dim(Q(b.max.Y, b.min.Z), Q(b.max.Y, b.max.Z), "L", 0, check=False)
    e.dim((K.X_A, b.min.Y, b.max.Z), (K.X_FACE, b.min.Y, b.max.Z), "T", 0, check=False)
    use = {g(4.5): "screw M4, on the cheek", g(p.TAP["M3"]): "hood", g(18): "clear of the yoke screw", g(24): "clear of the azimuth screw"}
    hs = sorted((q for q in holes(s, (1, 0, 0)) if g(min(q.steps)[0]) in use), key=lambda q: ({4.5: 0, 2.5: 1, 18.0: 2, 24.0: 3}[min(q.steps)[0]], -q.at[1]))
    rows = [[str(n), g(q.at[1]), g(q.at[2]), "Ø" + g(min(q.steps)[0]), "through", FULL.get(TH.get(min(q.steps)[0]), "–"), use[g(min(q.steps)[0])]] for n, q in enumerate(hs, 1)]
    for n, q in enumerate(hs, 1):
        v.mark(Q(q.at[1], q.at[2]), str(n), min(q.steps)[0] / 2, 60)
    x, y = sh.table(215, 283, "ROUND HOLES", ["No.", "Y", "Z", "drill", "depth", "thread", "for"], rows)
    ms = [(K.Y_AZM, K.Z_AZM, 23.0, "collar of the motor")] + [(*q, 3.4, "screw M3 of the motor") for q in sorted(K.motor_screws())]
    for n, (cy, cz, d, _) in enumerate(ms, 1):
        v.mark(Q(cy, cz), "s" + str(n), d / 2, 60 if n > 1 else 200)
    x, y = sh.table(215, y - 4, "SLOTS, ALONG Y, THROUGH", ["No.", "Y", "Z", "width", "length", "for"], [["s" + str(n), g(cy), g(cz), g(d), g(d + 2 * K.TRAVEL), w] for n, (cy, cz, d, w) in enumerate(ms, 1)])
    outline_table(sh, s, "X", K.X_A + K.T_B07 / 2, "OUTLINE", (398, 95), 0.45, (215, y - 6), ax=("Y", "Z"), off=(0, 0))
    iso(sh, s, (95, 134), 0.8, (-1, -1.0, 0.8))
    sh.write_notes(20, 82, 190)
    return sh


def b08():
    s = K.b08()
    z0, z1, x = p.Z_HEAD, -p.H_COL, p.X_PLATE
    sh = Sheet("B08", "Riser plate", ALU, "A3", "1:1", FIN, notes=[
        STEPN, EDGE, POS, "Zero of all positions: centre of the thread 3/8-16.",
        "Thread 3/8-16 UNC right through: the screw of a tripod. If you do not have this tap: leave the plain hole of 8.0 and tell us.",
        f"Four holes Ø{g(p.BORE_COL)} through, with a counterbore Ø11, {g(p.C_B08)} ± 0.1 deep from below, for heads of screws M6. {g(p.T_B08 - p.C_B08)} of metal stays under them.",
        "The two large faces: flat and parallel within 0.05. Four columns of the same length stand on the upper one."])
    v = View(sh, s, "bottom", (88, 222), 1.0, "VIEW FROM BELOW (COUNTERBORES)", label_at=(88, 281), taps=TH)
    a = View(sh, s, "back", (88, 140), 1.0, "SECTION A-A", cut=("Y", p.COL[0][1], 1), label_at=(88, 124), thin=0.01, origin=(0, 0, z0), taps=TH)
    v.plane("Y", p.COL[0][1], "A", (0, -1, 0), ext=2)
    v.dim((-x, 0, z0), (x, 0, z0), "B", 0, check=False)
    v.dim((0, p.Y_EAR, z0), (0, 0, z0), "R", 1, check=False)
    v.dim((0, p.Y_EAR, z0), (0, p.Y_N, z0), "R", 2, check=False)
    a.dim((-x, 0, z0), (-x, 0, z1), "R", 0, check=False)
    hs = sorted(holes(s, (0, 0, 1)), key=lambda q: (-min(q.steps)[0], q.at[0], q.at[1]))
    for n, q in enumerate(hs, 1):
        v.mark((q.at[0], q.at[1], z0), str(n), max(k[0] for k in q.steps) / 2, 45)
    ex = lambda q: {g(p.BORE_COL): f"counterbore Ø11 × {g(p.C_B08)} from below", g(p.TAP["3/8"]): "screw of the tripod", g(p.TAP["M3"]): "electronics box"}.get(g(min(q.steps)[0]), "tripod, on R30")
    sh.table(175, 283, "HOLES", HEAD, table_rows(hs, 0, 1, p.T_B08, extra=ex))
    iso(sh, s, (345, 170), 0.75, (-1, -1.4, 1.2))
    sh.write_notes(20, 108, 190)
    return sh


ALL = dict(B01=(b01, "PL-B01 Tripod plate"), B02=(b02, "PL-B02 Azimuth plate"), B03=(b03, "PL-B03 Cheek"), B04=(b04, "PL-B04 Tilt plate"),
           B05=(b05, "PL-B05 Yoke"), B06=(b06, "PL-B06 Altitude bar"),
           B07=(b07, "PL-B07 Motor plate"), B08=(b08, "PL-B08 Riser plate"))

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
