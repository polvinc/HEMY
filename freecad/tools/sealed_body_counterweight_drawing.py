#!/usr/bin/env python3
"""Workshop drawing of the counterweight support SB-28 of HEMY v2.1, one A3 page, read from the published STEP file without text.
It uses the drawing engine of the Polar Base Light, as kit_drawings.py. Needs build123d 0.13.0.   python sealed_body_counterweight_drawing.py   (HEMY_DRAWINGS = other output folder). Never built, never tested."""
import os, sys
sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.dirname(os.path.dirname(ICI)); sys.path[:0] = [ICI, RACINE + "/upgrades/polar-base-light/cad"]
import build123d as bd
import codes, sheet
from sheet import View, Sheet, iso, pdf
sheet._X.update({"³": 333, "µ": 556}); sheet.DATE, sheet.REV, sheet.PREFIX = "2026-12-28", "HEMY v2.1, first issue", "HEMY-"
TAPS = {10.2: "M12"}; VIS = [(x, y) for x in (-36, 36) for y in (-22.5, 22.5)]


def sb28(s, engraved):
    v = lambda q: f"{q.volume:,.0f}".replace(",", " "); k = 1.5
    notes = ["The STEP file gives the shape. The thread M12 is a plain hole of the tap-drill size there: this drawing gives the thread. "
             f"Right file: volume {v(engraved)} mm³ with the text, {v(s)} mm³ without.",
        f"Aluminium 6061-T6. One piece, {s.volume * 2.7e-3:.0f} g. It holds a weight of 5 kg in the air.",
        "ONE thread only, in the middle: M12 × 1.75 – 6H, through. The four other holes are plain.",
        "Two sides only. Front: band, two steps, holes, thread. Back: a hollow 58 wide and 1 deep, open at both ends.",
        "The part rests only on the two pads A, 17 wide: in one plane within 0.03, Ra 1.6 before blasting. Face Z 16 parallel to them within 0.05.",
        "Heads of the screws on the two steps: 9.5 ±0.1 from the pads. This sets how far the screws go into a blind thread.",
        "Foot of the band: radius 1, not smaller, no tool mark across.",
        "Thin places, wanted: 1.3 between the four holes and the edge. Bead blasting is accepted there, with low pressure.",
        "Edges broken 0.1 to 0.2, no burr; 0.3 round the front of the band, as drawn.",
        "Finish: bead blasted, then anodised red, matte, 10 to 20 µm. Plug the thread M12 during both.",
        "Text of the front, 0.4 deep, as in the STEP file with text. By laser instead: use the file without text.",
        "Position of the holes: Ø0.2 to the axis of the thread. Other sizes: ISO 2768-m, Ra 3.2. Zero: axis of the thread, plane of the pads."]
    a = Sheet("SB-28", "Counterweight support", "ALUMINIUM 6061-T6", "A3", "1.5:1", "", "1 / 1", notes=notes); x, y = a.tb[:2]
    a.text(x + 69.6, y + 18.6, "BEAD BLASTED, THEN", 2.1); a.text(x + 69.6, y + 14.8, "ANODISED RED", 2.1); a.text(x, y + 53.5, "QUANTITY: 1 PIECE", 3.2, bold=True)
    t = View(a, s, "top", (108, 222), k, "FRONT, Z = 16", taps=TAPS, label_at=(118, 277)); b = View(a, s, "bottom", (292, 222), k, "BACK, Z = 0", taps=TAPS, label_at=(292, 277))
    c = View(a, s, "front", (108, 128), k, "SECTION B-B (Y = 0)", cut=("Y", 0, -1), taps=TAPS, label_at=(60, 117)); d = View(a, s, "west", (292, 128), k, "SECTION C-C (X = 36)", cut=("X", 36, 1), taps=TAPS, label_at=(292, 117))
    t.plane("Y", 0, "B", (0, 1, 0), ext=3); t.plane("X", 36, "C", (1, 0, 0), ext=5)
    t.dim((-46, -27, 9.5), (46, -27, 9.5), "B", 2); t.dim((-36, -22.5, 9.5), (36, -22.5, 9.5), "B", 1, tol=" ±0.1"); t.dim((46, -27, 9.5), (46, 27, 9.5), "R", 2, tol=" 0/-0.2"); t.dim((36, -22.5, 9.5), (36, 22.5, 9.5), "R", 1, tol=" ±0.1")
    t.dim((-46, -16, 10.5), (-46, 16, 10.5), "L", 1, tol=" ±0.2", check=False)
    t.note((36 - 2.26, 22.5 + 2.26, 9.5), (-20, 12), "4 × Ø6.4 +0.1/0 THROUGH", "no thread, no counterbore", check=False); t.note((-4.6, 4.6, 16), (-6, 9), "M12 × 1.75 – 6H", "THROUGH", check=False); t.radius((-42, 23, 9.5), 4, 135, (-8, 6), "4 × R4")
    b.dim((-29, -27, 0), (29, -27, 0), "B", 0, tol=" ±0.2", check=False)
    for X in (-37.5, 37.5): b.mark((X, 0, 0), "A", 0)
    c.dim((-46, 0, 0), (-46, 0, 16), "L", 0, tol=" ±0.1"); c.dim((29, 0, 0), (29, 0, 1), "R", 0, tol=" +0.2/0", check=False); c.note((6.5, 0, 16), (14, 8), "1.4 × 45°", check=False); c.note((5.6, 0, 1), (16, -9), "0.5 × 45°", check=False)
    d.dim((36, 27, 0), (36, 27, 9.5), "L", 0, tol=" ±0.1", check=False); d.note((36, -16.3, 9.8), (12, 9), "2 × R1", check=False)
    iso(a, s, (364, 104), .75, (.7, -1.2, 1.1)); a.write_notes(20, 103, 225, h=2.5, pitch=4.4); return [a]


if __name__ == "__main__":
    rd = lambda plus="": bd.import_step(os.path.join(RACINE, codes.publie("SB-28", plus))).solids()
    S, E = rd(" without text"), rd(); assert len(S) == len(E) == 1 and S[0].is_valid and E[0].is_valid; b = S[0].bounding_box(); assert max(abs(u - w) for u, w in zip((*b.min, *b.max), (-46, -27, 0, 46, 27, 16))) < 1e-3
    L = sb28(S[0], E[0]); f = os.path.join(os.environ.get("HEMY_DRAWINGS") or os.path.join(RACINE, "upgrades/sealed-body/drawings"), codes.label("SB-28") + ".pdf"); bad = 0
    for q in L: q.place_tags(); r = q.check(); bad += len(r); print("SB-28", "clean" if not r else f"{len(r)} remarks"); [print("   ", w) for w in r]
    open(f, "wb").write(pdf(L)); sys.exit(1 if bad else 0)
