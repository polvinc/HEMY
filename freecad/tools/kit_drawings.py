#!/usr/bin/env python3
"""Workshop drawings of the flange PW-01 and of the saddle SD-01, two pages each, read from the published STEP files.
They use the drawing engine of the Polar Base Light. Needs build123d 0.13.0.   python kit_drawings.py [PW-01 SD-01]   (HEMY_DRAWINGS = other output folder)"""
import math, os, sys
sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.dirname(os.path.dirname(ICI)); sys.path[:0] = [ICI, RACINE + "/upgrades/polar-base-light/cad"]
import build123d as bd
import codes, sheet
from sheet import View, Sheet, iso, pdf
TAPS = {2.5: "M3", 4.2: "M5", 5.0: "M6"}
FIN = "ANODISED, SEE NOTES"; sheet._X.update({"³": 333, "µ": 556})
def page(key, name, mat, scale, n, notes=()): return Sheet(key, name, mat, "A3", scale, FIN, f"{n} / 2", notes=list(notes))
HEAD = ["Ref.", "Qty", "Position (X, Y)", "Hole", "Depth", "Useful thread"]
STEPN = "The STEP file gives the shape. Threads are plain holes of the tap-drill size there: the table gives threads and depths."


def pw01(s):
    sheet.DATE, sheet.REV, sheet.PREFIX = "2026-12-28", "Power kit, revision F", "HEMY-"
    vol = f"{s.volume:,.0f}".replace(",", " "); name = "Base flange"; al = "ALUMINIUM 6061-T6"
    a = page("PW-01", name, al, "1.5:1", 1); k = 1.5
    t = View(a, s, "top", (112, 193), k, "TOP VIEW (REDUCER SIDE), Z = 0", taps=TAPS, label_at=(120, 281))
    b = View(a, s, "bottom", (268, 193), k, "BOTTOM VIEW", taps=TAPS, label_at=(262, 281))
    c = View(a, s, "front", (112, 108), k, "SECTION A-A (Y = 0)", cut=("Y", 0, -1), taps=TAPS, label_at=(112, 115))
    d = View(a, s, "front", (112, 53), k, "SECTION B-B (Y = 37)", cut=("Y", 37, -1), taps=TAPS, label_at=(145, 60))
    t.plane("Y", 0, "A", (0, 1, 0), ext=6); t.plane("Y", 37, "B", (0, 1, 0), ext=3)
    t.dim((-46.8, 15, 0), (32, 0, 0), "B", 0, check=False); t.dim((-32, 0, 0), (32, 0, 0), "B", 1, pre="Ø", check=False)
    t.dim((0, -32, 0), (-20, 54, 0), "L", 1, check=False); t.dim((0, 0, 0), (-20, 54, 0), "L", 0, check=False)
    t.note((22.55 * math.cos(-.95), 22.55 * math.sin(-.95), 0), (32, -22), "Ø45.1 +0.05/0 AFTER ANODISING", check=False)
    b.pitch((0, 0, -22), 27)
    A1 = [18, 36, 144, 162, 198, 216, 234, 252, 288, 306, 324, 342]
    P = lambda q: (27 * math.cos(math.radians(q)), 27 * math.sin(math.radians(q)))
    M5 = [(x, y) for x, y in ((10, 0), (-10, 0), (20, 0), (-20, 0), (11.69, 6.75), (-11.69, 6.75), (11.69, -6.75), (-11.69, -6.75))]
    H4 = [(0, -17.8), (8.9, 15.4), (-17.11, 4.91), (17.07, 5.06), (-12.8, -12.36), (12.91, -12.25)]
    for q in A1: b.mark((*P(q), -22), "H1", 3.25)
    for q in M5: b.mark((*q, -22), "H2", 2.5)
    for q in ((26.87, 0), (-26.87, 0), (0, -26.87)): b.mark((*q, -22), "H3", 3)
    b.mark((13, 19.5, -22), "H10", 3); b.mark((-25, 38, -22), "H8", 1.5)
    for q in H4: t.mark((*q, 0), "H4", 1.5)
    for q in ((-20, 48), (-26.7, 25)): t.mark((*q, 0), "H5", 1.5)
    t.mark((-35.2, 18.4, -17), "H6", 1.5)
    for y in (31.2, 42.8): t.mark((18.4, y, -17), "H9", 2.25)
    b.note((18.4 + 3.25, 37, -22), (-26, 14), "groove 6.5 wide,", "2.2 deep, for a tie", check=False)
    c.dim((-32, 0, -22), (-32, 0, 0), "L", 0, tol=" ±0.1", check=False); c.dim((32, 0, -11.5), (32, 0, 0), "R", 0, tol=" ±0.05", check=False); c.dim((32, 0, -17), (32, 0, 0), "R", 1, check=False)
    d.dim((-32, 37, -22), (-32, 37, 0), "L", 0, check=False); d.dim((23, 37, -17), (23, 37, 0), "R", 0, check=False)
    d.dim((-9, 37, 0), (-6, 37, 0), "T", 0, check=False); d.dim((-15.4, 37, -22), (-9, 37, -22), "B", 0, check=False)
    iso(a, s, (372, 222), .85, (.7, -1.3, 1.25)); iso(a, s, (372, 125), .85, (.8, -1.2, -1.2))
    a.text(172, 72, "HOLES H1 TO H10, TOLERANCES: SHEET 2", 2.6, "l", bold=True)
    notes = [STEPN + f" Right file: volume {vol} mm³, 6 holes at the bottom of the round recess, a slot 6.5 wide on the underside.",
        f"Aluminium 6061-T6, or 7075-T6. One piece, {s.volume * 2.7e-3:.0f} g. It carries the whole mount and the telescope.",
        "Measured AFTER anodising: recess Ø45.1 +0.05/0, 11.5 ±0.05 deep. Radius at its floor: 0.3 at most.",
        "First setup, from above: the face Z 0, the recess, all the pockets, H4, H5, H6, H8 and H9. All the pockets, the bay, the top of the arm and the top of the lug have the same depth, 17. "
        "Smallest pocket corner R3.1: one end mill Ø6. The outline goes through the whole height, inside corners R4: end mill Ø8.",
        "Second setup, from below: H1, H2, H3, H10 and the groove, with an end mill Ø6. There is nothing on the sides, and no engraving.",
        "H2: eight threads that carry the mount. They open into the recess. Tap them FROM BELOW: at (±20, 0), the wall of the recess is only 0.05 beside the thread. Full thread over 8 at least from the underside, no burr in the recess.",
        "Thin places: 1.25 between the recess and the bay; 1.06 between the groove of the wires and H2 at (-11.69, 6.75); 5 under the pockets. No forming tap.",
        "Face Z 0 (ring Ø45.1 to Ø64) flat within 0.03, Ra 1.6. Underside parallel to it within 0.05, Ra 1.6. Elsewhere Ra 3.2.",
        "Position of H1, and of the threads H2 to H6 and H10: Ø0.2 to the axis of the recess. Other sizes: ISO 2768-m. Zero: axis of the recess, face Z 0.",
        "Edges broken 0.3. Edges of the pockets and of the groove of the wires: rounded 0.5, wires pass there.",
        "Finish: anodised 10 to 20 µm, black or natural; bead blasting is allowed. Plug the 21 threads, and mask the recess if needed."]
    z = page("PW-01", name, al, "1.5:1", 2, notes)
    rows = [["H1", "12", "on Ø54, at 18, 36, 144, 162, 198, 216, 234, 252, 288, 306, 324, 342°", "Ø3.4 through, counterbore Ø6.5 from below", "counterbore floor 12.8 ±0.1 from Z 0", "–"],
        ["H2", "8", "(±10, 0) (±20, 0) (±11.69, ±6.75)", "M5 × 0.8 – 6H, drill Ø4.2", "through, 10.5", "8 from below"],
        ["H3", "3", "underside: (±26.87, 0) (0, -26.87)", "M6 × 1 – 6H, drill Ø5", "10; 11.5 with the drill point", "8.5"],
        ["H4", "6", "recess floor: (0, -17.8) (8.9, 15.4) (-17.11, 4.91) (17.07, 5.06) (-12.8, -12.36) (12.91, -12.25)", "M3 × 0.5 – 6H, drill Ø2.5", "7; 7.8 with the drill point", "5.5"],
        ["H5", "2", "top: (-20, 48) (-26.7, 25)", "M3 × 0.5 – 6H, drill Ø2.5", "8; 8.8 with the drill point", "6.5"],
        ["H6", "1", "lug: (-35.2, 18.4)", "M3 × 0.5 – 6H, drill Ø2.5", "through, 5", "5"],
        ["H8", "1", "(-25, 38)", "Ø3, water drain", "through, 5", "–"],
        ["H9", "2", "arm: (18.4, 31.2) (18.4, 42.8)", "Ø4.5", "through", "–"],
        ["H10", "1", "underside: (13, 19.5)", "M6 × 1 – 6H, drill Ø5", "8; 9.5 with the drill point", "7"]]
    z.table(20, 284, "HOLES. THERE IS NO H7", HEAD, rows, h=2.2, pitch=5.4); z.write_notes(20, 218, 205, h=2.5, pitch=4.5)
    x = View(z, s, "front", (312, 165), 2.0, "H2 AND H3, SECTION A-A (2:1)", cut=("Y", 0, -1), taps=TAPS, label_at=(312, 173), thin=.01)
    x.dim((20, 0, -22), (20, 0, -11.5), "R", 0, check=False); x.dim((26.87, 0, -22), (26.87, 0, -12), "R", 1, check=False)
    return [a, z]


def sd01(s):
    sheet.DATE, sheet.REV, sheet.PREFIX = "2026-12-28", "Saddle kit, revision C", "HEMY-"
    vol = f"{s.volume:,.0f}".replace(",", " "); name = "Saddle"; al = "ALUMINIUM 7075-T6 ONLY"; h = 32.2
    a = page("SD-01", name, al, "1:1", 1)
    t = View(a, s, "top", (90, 213), 1.0, "TOP VIEW (TELESCOPE SIDE)", taps=TAPS, label_at=(90, 281))
    b = View(a, s, "bottom", (222, 213), 1.0, "BOTTOM VIEW, ONE FLAT FACE, Z = 0", taps=TAPS, label_at=(224, 281))
    c = View(a, s, "east", (342, 232), 1.0, "SECTION A-A (X = 0)", cut=("X", 0, 1), taps=TAPS, label_at=(342, 278))
    d = View(a, s, "east", (342, 160), 1.0, "SECTION B-B (X = 36)", cut=("X", 36, 1), taps=TAPS, label_at=(342, 200))
    f = View(a, s, "front", (90, 110), 1.0, "FRONT VIEW (DRAWER SIDE)", taps=TAPS, label_at=(90, 149)); r = View(a, s, "back", (222, 110), 1.0, "BACK VIEW (KNOB SIDE)", taps=TAPS, label_at=(222, 149))
    t.plane("X", 0, "A", (-1, 0, 0), ext=4); t.plane("X", 36, "B", (-1, 0, 0), ext=4)
    t.dim((-56, -50, h), (-56, 50, h), "L", 0, check=False)
    t.note((57.9, 47.9, h), (9, 7), "4 × 45°", check=False)
    t.note((31.25 * math.cos(2.8), 31.25 * math.sin(2.8), 12.5), (-22, 45), "round pocket Ø62.5", check=False, right=True)
    b.note((22.55 * math.cos(-.8), 22.55 * math.sin(-.8), 0), (12, -41), "Ø45.1 +0.05/0 AFTER ANODISING", check=False); b.pitch((0, 0, 0), 27)
    H1 = [(25.679, 8.343), (21.843, 15.870), (15.870, 21.843), (8.343, 25.679), (-8.343, 25.679), (-15.870, 21.843), (-21.843, 15.870), (-25.679, 8.343), (-25.679, -8.343), (-21.843, -15.870), (21.843, -15.870), (25.679, -8.343)]
    for q in H1: b.mark((*q, 0), "H1", 1.7)
    for x in (-54, 54):
        for y in (-15, 15): t.mark((x, y, 18), "H5", 2.5)
    for x in (-54, -42, 42, 54): t.mark((x, -43, h), "H6", 2.5)
    for x in (-29.2, 29.2): t.mark((x, -41.5, 5), "H7", 1.5)
    for q in ((27, 0), (0, 27), (-27, 0)): t.mark((*q, 12.5), "H8", 1.5)
    t.mark((0, 45.75, h), "H9", 2.5)
    c.dim((0, -50, 0), (0, 50, 0), "B", 0, check=False); c.dim((0, 50, 0), (0, 50, h), "R", 0, shift=5, check=False); c.dim((0, 22, 0), (0, 31, 12.5), "R", 1, text="<>", check=False)
    d.dim((36, 25.5, 19.45), (36, 50, 19.45), "B", 0, check=False); d.dim((36, 50, 0), (36, 50, 13), "R", 0, check=False); d.dim((36, 50, 0), (36, 50, 19.45), "R", 1, check=False)
    f.dim((-33.4, -50, 5), (33.4, -50, 5), "B", 0, check=False); f.dim((-60, -46, 0), (60, -46, 0), "B", 1, check=False); f.dim((-60, -50, 0), (-33.4, -50, 5), "L", 0, check=False); f.dim((33.4, -50, 5), (33.4, -50, h), "R", 0, check=False)
    r.dim((-36, 50, 13), (36, 50, 13), "B", 0, tol=" ±0.1", check=False); r.mark((36, 50, 25), "H2", 0); r.mark((-36, 50, 25), "H2", 0)
    for x in (-36, 36): r.mark((x, 26, 13), "H4", 3)
    iso(a, s, (80, 58), .62, (-.8, -1.3, 1.2)); iso(a, s, (175, 58), .62, (.9, 1.2, 1.1))
    a.text(300, 72, "HOLES H1 TO H9, TOLERANCES: SHEET 2", 2.6, "l", bold=True)
    notes = [STEPN + f" Right file: volume {vol} mm³.",
        f"Aluminium 7075-T6 ONLY, not 6061 or 6082: the calculated margin would drop to 1.0. It holds the telescope. One piece, {s.volume * 2.81e-3:.0f} g.",
        "Measured AFTER anodising: bore Ø45.1 +0.05/0, and the two bores H2 Ø23.1 +0.05/0.",
        "From above: everything except H2 and H4. The channel and the pocket of the drawer are on one level, Z 5; smallest pocket corner R4. From the back: H2 and H4 only. The underside is one flat face. Nothing on the front or on the two ends.",
        "Jaws: cutter of 60° for the upper one, of 75° for the lower one. Root of both angles: R0.4 at most.",
        "H2: flat bottom, 24.5 deep. Its axis stands 1.45 +0.1/0 above the plane Z 18, the axis of H4 6.45 ±0.05 below the axis of H2, in line within 0.05 in X. The reused clamps slide there.",
        "H4: ordinary M6 thread, no insert.",
        "Underside flat within 0.03, Ra 1.6. Seats Z 18 and Z 26.5, and the ledge Z 12.5, parallel to it within 0.05.",
        "Position of H1 and H8: Ø0.2 to the axis of the bore Ø45.1. Edge of the Ø3.4 holes on the ledge: remove the burr only, a chamfer would reduce the seat of the screw heads.",
        "Edges broken 0.3. Edges of the cable channel: rounded 0.5, cables pass there. Ra 1.6 in the bores, 3.2 elsewhere.",
        "Finish: anodised 10 to 20 µm, black or natural; bead blasting is allowed. Plug the 15 threads. Other sizes: ISO 2768-m. Zero: axis of the bore Ø45.1, underside Z 0."]
    z = page("SD-01", name, al, "1:1", 2, notes)
    rows = [["H1", "12", "on Ø54, at 18, 36, 54, 72, 108, 126, 144, 162, 198, 216, 324, 342°", "Ø3.4", "through, 12.5 ±0.1 under the heads", "–"],
        ["H2", "2", "back face: X ±36, Z 19.45", "Ø23.1 +0.05/0, flat bottom", "24.5 from the back face", "–"],
        ["H4", "2", "bottom of H2: X ±36, Z 13", "M6 × 1 – 6H, drill Ø5", "20; 21.5 with the drill point", "17"],
        ["H5", "4", "plane Z 18: (±54, ±15)", "M5 × 0.8 – 6H, drill Ø4.2", "through, 18", "12 or more"],
        ["H6", "4", "top: (±42, -43) (±54, -43)", "M5 × 0.8 – 6H, drill Ø4.2", "14; 15.3 with the drill point", "12"],
        ["H7", "2", "floor of the drawer pocket: (±29.2, -41.5)", "M3 × 0.5 – 6H, drill Ø2.5", "through, 5", "5"],
        ["H8", "3", "ledge Z 12.5: (±27, 0) (0, 27)", "M3 × 0.5 – 6H, drill Ø2.5", "8; 8.8 with the drill point", "6.5"],
        ["H9", "1", "top: (0, 45.75)", "Ø5", "through", "–"]]
    z.table(20, 284, "HOLES. THERE IS NO H3", HEAD, rows, h=2.3, pitch=5.4); z.write_notes(20, 226, 205, h=2.5, pitch=4.5)
    x = View(z, s, "east", (328, 160), 1.5, "CLAMP HOUSING AND JAWS, SECTION B-B (1.5:1)", cut=("X", 36, 1), taps=TAPS, label_at=(328, 218))
    x.dim((36, 5.5, 13), (36, 25.5, 13), "B", 0, check=False); x.dim((36, 25.5, 13), (36, 50, 13), "B", 0, check=False); x.dim((36, -50, 0), (36, -22.5, 18), "L", 0, check=False); x.dim((36, -50, 0), (36, -37.5, 26.5), "L", 1, check=False)
    q = x.pt((36, -37.5, 26.5)); x.sh.text(q[0] + 8, q[1] + 3.5, "60°", 2.8, "l", bold=True); q = x.pt((36, -22.5, 18)); x.sh.text(q[0] + 5, q[1] + 6, "75°", 2.8, "l", bold=True)
    return [a, z]


if __name__ == "__main__":
    bad = 0
    for c in sys.argv[1:] or ["PW-01", "SD-01"]:
        s = bd.import_step(os.path.join(RACINE, os.environ.get("HEMY_STEP_DIR", ""), codes.publie(c))).solids()[0]
        L = {"PW-01": pw01, "SD-01": sd01}[c](s); f = os.path.join(os.environ.get("HEMY_DRAWINGS") or os.path.join(RACINE, os.path.dirname(codes.STEP[codes.dossier(c)]), "drawings"), codes.label(c) + ".pdf")
        for n, q in enumerate(L, 1):
            q.place_tags(); r = q.check(); bad += len(r); print(c, "page", n, "clean" if not r else f"{len(r)} remarks"); [print("   ", w) for w in r]
        open(f, "wb").write(pdf(L))
    sys.exit(1 if bad else 0)
