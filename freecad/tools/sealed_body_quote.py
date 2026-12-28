#!/usr/bin/env python3
"""Folder to ask for a price of HEMY v2.1: seven STEP files, seven PDF drawings, the printed parts, and two tables. It can be run again after each change of a part.
python sealed_body_quote.py <folder>     Needs build123d 0.13.0, and FreeCAD for the comparison of the threads. Nothing is sent to anybody.
1. FreeCAD reads the threads in the native files (this same script, run by fc.sh) and each one is compared with the tables of the drawings.
2. sealed_body_drawings.py draws the seven PDF files again.
3. The files are copied under short names: 49 characters at most, no accent, quantity, metal and colour in the name, as tools/make_downloads.py does.
The prices were read by the owner on 28 December 2026, at JLCCNC and at JLC3DP. Never built, never tested."""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.dirname(os.path.dirname(ICI)); PARTS = ["SB-01", "SB-02", "SB-03", "SB-04", "SB-05", "SB-10", "SB-11"]


def native():
    """in FreeCAD: threads and holes of the native files, and the difference of shape with the STEP files"""
    import json, codes, FreeCAD as App, Part
    O = {}; V = App.Vector
    for c in PARTS:
        b = next(o for o in App.openDocument(f"{RACINE}/freecad/{codes.fichier(c)}.FCStd", True).Objects if o.TypeId == "PartDesign::Body"); s = Part.Shape(); s.read(f"{RACINE}/{codes.publie(c)}"); n = b.Shape.Solids[0]; T = []
        for h in b.Group:
            if h.TypeId != "PartDesign::Hole": continue
            k = h.Profile[0]; P = [k.Placement.multVec(q.Center) for i, q in enumerate(k.Geometry) if type(q).__name__ == "Circle" and not k.getConstruction(i)]
            T.append(dict(label=h.Label, size=h.ThreadSize if h.Threaded else "", d=round(h.Diameter.Value, 3), depth=h.Depth.Value if h.DepthType == "Dimension" else None, use=h.ThreadDepth.Value if h.Threaded and h.ThreadDepthType == "Dimension" else None, pts=[[round(v, 3) for v in p] for p in P]))
        O[c] = dict(holes=T, volume=n.Volume, solids=len(b.Shape.Solids), difference=n.cut(s.Solids[0]).Volume + s.Solids[0].cut(n).Volume); App.closeDocument(App.ActiveDocument.Name)
    json.dump(O, open(os.environ["HEMY_THREADS"], "w"))


if os.environ.get("HEMY_THREADS"): sys.path.insert(0, ICI); native(); os._exit(0)

import csv, json, math, re, shutil, subprocess, tempfile
sys.dont_write_bytecode = True; sys.path.insert(0, ICI)
import sealed_body_drawings as D, codes, build123d as bd

# prices read at JLCCNC on 28 December 2026, before tax: first version (for all its pieces); now, for ONE piece; what to know
PRICE = {"SB-01": (26.69, 25.96, "9 shorter, no vent hole, four blind M3 more, on a sixth side"), "SB-02": (27.07, 27.44, "same size, two bevels and four blind M3 more"),
    "SB-03": (27.68, 26.25, "9 shorter, the same work"), "SB-04": (43.66, 43.67, "two blind M3, the M12 x 1.5 of the vent and two bevels more"),
    "SB-05": (44.71, 25.94, "worked on two sides: frame, countersinks, two lines. Read for one door; the first price was for the two"), "SB-10": (84.88, 71.65, "READ IN 6061, but it must be 7075: the price in 7075 is STILL TO BE READ"),
    "SB-11": (76.78, 65.29, "third shape: metal disc of 87, the wide ring round it is the printed part SB-30. The plate of 111 before it went to a manual quote")}
SB28 = 20.54      # the counterweight support, one piece, 6061
OTHERS = [("SD-02 Stop plate, one of two", 10.87), ("PL-B01 Tripod plate", 42.76), ("PL-B02 Azimuth plate", 21.59), ("PL-B03 Cheek, one of two", 20.63), ("PL-B04 Tilt plate", 32.96), ("PL-B05 Yoke", 24.54), ("PL-B06 Altitude bar", 12.95)]      # read on the same day, the same way: other metal parts of v2.1 and of its base
MORE = {"SB-01": "After the finish: seat 80.5 +0.1/0. Length 111, width 104, thickness 10: +-0.05. Machine the two ends with those of SB-03: equal within 0.03. Edges K sharp, see PDF.",
    "SB-02": "After the finish: seat 80.5 +0.1/0. 109 between the rebates, width 104, thickness 10: +-0.05. Machine the rebates with those of SB-04: equal within 0.03. Corners of the rebates R0.5 at most. Edges K sharp, see PDF.",
    "SB-03": "Length 111, width 104, thickness 10: +-0.05. Machine the two ends with those of SB-01: equal within 0.03. Round groove 2.7 +0.1/0 wide, 1.5 +0.05/0 deep. Edges K sharp, see PDF.",
    "SB-04": "Blind threads must not come through: the part must stay watertight. 109 between the rebates, width 104: +-0.05. Machine the rebates with those of SB-02: equal within 0.03, corners R0.5 at most. Edges K sharp, see PDF.",
    "SB-05": "QUANTITY 2, identical. No thread. Groove 2.7 +0.1/0 wide, 1.5 +0.05/0 deep. Inside face flat within 0.1 after the finish: blast the two faces alike.",
    "SB-10": "7075-T6 ONLY, not 6061. AFTER the finish: bore 45.1 +0.05/0 and two bores 23.1 +0.05/0, other parts slide there. End pocket E of these two bores, with its two flats: see PDF. Collar 79 +-0.1. No burr: cables pass there.",
    "SB-11": "AFTER the finish: bore 45.1 +0.05/0. H2 to H5 are blind and must not come through; bottoming tap for H2 and H4. Collar 79 +-0.1. Step 83 +-0.1, 2 +-0.05 deep: a printed ring lies there. Round the edges W of the wire groove 0.5 to 0.8, no burr."}
# printed parts: file, pieces to order, process, note
SLS, MJF = "SLS PA12", "MJF PA12"
PRINTS = [("SB-13", 1, SLS, "Housing of the inlets, under the flange"), ("SB-30", 1, SLS, "Ring round the metal disc of the flange: roof of the housing. Five holes of 2.5 to tap M3 by hand"), ("SB-17", 1, SLS, "Cradle of the fuse board, floor of 1.2. ASA is possible, never PETG: it sits beside the fuses"), ("SB-18", 2, SLS, "Cable tube in the DEC shaft: one to fit, one spare. Never filament"),
    ("PW-02", 2, SLS, "Cable tube in the RA shaft, part of the Power kit, unchanged: one to fit, one spare. Never filament"), ("SB-19", 2, SLS, "Cover of the V-ring: one on DEC, one on RA. ASA is possible, flat side down"), ("SB-21", 1, SLS, "Drawer of the saddle"), ("SB-22", 1, SLS, "Lid of the drawer, it also covers the edge of the cap"),
    ("SB-23", 1, SLS, "Cap of the saddle"), ("SB-24", 2, SLS, "Main pulley: one on RA, one on DEC. Print ONE first and lay the belt on it: outside diameter wanted 43.9 to 44.15 (estimate)"), ("SB-25", 1, SLS, "Bracket of the Wi-Fi module. ASA is possible"), ("SB-29", 1, SLS, "Clamp of the Wi-Fi module, with SB-25. ASA is possible"),
    ("HM-01", 1, MJF, "RA flag, Homing kit, half disc of 1.0 since 28 December 2026. MJF only: it must stop infrared light"), ("HM-02", 1, MJF, "DEC flag, Homing kit, half disc of 1.0 since 28 December 2026. MJF only"), ("HM-03", 1, MJF, "RA sensor bracket, Homing kit, unchanged. SLS is possible"), ("HM-04", 1, MJF, "DEC sensor bracket, Homing kit, unchanged. SLS is possible"),
    ("HM-05", 2, MJF, "Clamp bar, Homing kit, unchanged. SLS is possible"), ("HM-06", 2, "any plastic, at home", "Gauge, a tool of the Homing kit. 1.6 thick: too thin for JLC3DP")]
# read at JLC3DP on 28 December 2026, for one piece, nylon 3201PA-F, no finish, US dollars before tax. "old": read for a shape that has changed since
PRINT_PRICE = {"HM-01": "1.05", "HM-02": "1.05", "HM-03": "1.05", "HM-04": "1.05", "HM-05": "1.05", "PW-02": "1.73", "SB-18": "2.68", "SB-17": "1.68", "SB-30": "3.77", "SB-13": "3.31, old shape: read again"}


def compare():
    """native threads against the tables of the drawings; returns the number of faults"""
    f = os.path.join(tempfile.mkdtemp(), "threads.json"); subprocess.run(["zsh", ICI + "/fc.sh", os.path.abspath(__file__)], env={**os.environ, "HEMY_THREADS": f, "T": "200"}, stdout=subprocess.DEVNULL); J = json.load(open(f)); bad = 0
    for c in PARTS:
        s = solid(c); pl = D.places(c, s); b0 = bad; left = [dict(h, pts=[tuple(p) for p in h["pts"]]) for h in J[c]["holes"]]; n = 0
        for ref, q, ax, steps, th, use, *_ in D.ROWS[c]:
            i = "XYZ".index(ax); size = D.DRILL[min(x[0] for x in steps)].replace(" ", "").replace("×", "x") if th else ""; L = max(x[2] for x in steps) - min(x[1] for x in steps)
            for p in pl[ref]:
                hit = [(h, r) for h in left for r in h["pts"] if all(abs(a - b) < .002 for k, (a, b) in enumerate(zip(p, r)) if k != i) and same(h, size, use, L, th) and (ax != "Y" or c in ("SB-05", "SB-10") or p[1] * r[1] > 0)]
                if len(hit) > 1: lo, hi = min(x[1] for x in steps), max(x[2] for x in steps); hit = [q for q in hit if lo - .01 < q[1][i] < hi + .01]       # the same place at the two ends of the part
                if len(hit) != 1: bad += 1; print("   FAULT", c, ref, p, "is not in the native file with", size or "no thread", use, [h["label"] for h, _ in hit])
                n += 1
        m = sum(len(h["pts"]) for h in left)
        if m != n: bad += 1; print("   FAULT", c, m, "holes in the native file,", n, "on the drawing")
        if J[c]["solids"] != 1 or J[c]["difference"] > .01 or abs(J[c]["volume"] - s.volume) > .1: bad += 1; print("   FAULT", c, "STEP file and native file differ", J[c]["difference"])
        print(f"{c}: {n} holes, the same in the native file, the STEP file and the drawing" if bad == b0 else f"{c}: see above")
    return bad
def same(h, size, use, L, th):
    if not th: return not h["size"]
    a = re.sub(r"\.0$", "", h["size"]); return a == size and h["use"] == use and (h["depth"] is None if use is None else abs(h["depth"] - L) < .002)


def solid(c):
    S = bd.import_step(os.path.join(RACINE, codes.publie(c))).solids(); assert len(S) == 1 and S[0].is_valid, c; return S[0]
def size(s):
    b = s.bounding_box().size; return " x ".join(f"{v:.2f}".rstrip("0").rstrip(".") for v in (b.X, b.Y, b.Z))
def threads(c):
    out = []
    for ref, n, ax, steps, th, use, *_ in D.ROWS[c]:
        if th: L = max(q[2] for q in steps) - min(q[1] for q in steps); out.append(f"{n} {D.DRILL[steps[0][0]].replace(' × ', 'x')} " + (f"{D.g(use)} deep in a hole of {D.g(L)}" if use else f"through {D.g(L)}"))
    return "; ".join(out) or "none"
def nthreads(c): return sum(q[1] for q in D.ROWS[c] if q[4])
def name(c, q, *w): return "_".join([c.replace("-", "_"), codes.PIECES[c].replace(" PA12", "").replace(" ", "_").replace("-", "_"), f"QTY{q}", *w])


def main(out):
    bad = compare(); os.makedirs(out + "/prints", exist_ok=True)
    for r, _, F in os.walk(out):
        for f in F:
            if f.endswith((".step", ".pdf", ".csv", ".md")): os.remove(os.path.join(r, f))
    draw = os.environ.get("HEMY_DRAWINGS") or RACINE + "/upgrades/sealed-body/drawings"; r = subprocess.run([sys.executable, ICI + "/sealed_body_drawings.py"], capture_output=True, text=True); bad += r.returncode; print(r.stdout, r.stderr)
    H = ["Part", "Name", "Quantity", "Material", "Finish", "Colour", "Threads", "Number of threads", "Size, mm", "Mass each, g", "First version, EUR before tax (read)", "Now, one piece, EUR before tax (read)", "Now, all pieces, EUR", "What to know", "Files"]; T = []; rem = []
    for c in PARTS:
        s = solid(c); m = D.MAT[c]; n = name(c, D.QTY[c], m.replace("-", "_") + ("_ONLY" if c == "SB-10" else ""), D.COLOUR[c].upper().replace(" ", "_")); p = PRICE[c]
        for e, f in ((".step", os.path.join(RACINE, codes.publie(c))), (".pdf", f"{draw}/{codes.label(c)}.pdf")):
            assert len(n + e) < 50 and (n + e).isascii(), n; shutil.copyfile(f, f"{out}/{n}{e}")
        T.append([c, codes.PIECES[c], D.QTY[c], "aluminium " + m + (" ONLY" if c == "SB-10" else ""), "bead blasted, then anodised, matte", D.COLOUR[c], threads(c), nthreads(c), size(s), round(s.volume * D.RHO[m] * 1e-3), f"{p[0]:.2f}", f"{p[1]:.2f}", f"{p[1] * D.QTY[c]:.2f}", p[2], n])
        t = ("" if c == "SB-05" else "Threads and depths as on the PDF, 6H. ") + f"Whole part bead blasted, then anodised {D.COLOUR[c]}, matte. No masking. " + MORE[c] + " Places thinner than 1.5 are wanted: we accept the blasting there."
        assert len(t) <= 500 and t.isascii(), (c, len(t)); rem.append((c, t))
    n = name("SB-28", 1, "6061_T6", "RED"); w = f"{RACINE}/upgrades/sealed-body/step/{codes.label('SB-28')} without text.step"; S = bd.import_step(w).solids(); assert len(S) == 1 and S[0].is_valid; s28 = S[0]
    for e, f in ((".step", w), (".pdf", f"{RACINE}/upgrades/sealed-body/drawings/{codes.label('SB-28')}.pdf")): assert len(n + e) < 50; shutil.copyfile(f, f"{out}/{n}{e}")
    w28 = f"{n}: {size(s28)}, {s28.volume * 2.7e-3:.0f} g"; first, now = (sum(float(r[i]) for r in T) for i in (10, 12)); T.append(["Total", "", sum(r[2] for r in T), "", "", "", "", sum(r[7] for r in T), "", sum(r[9] * r[2] for r in T), f"{first:.2f}", "", f"{now:.2f}", "with SB-10 in 6061", ""])
    write(out + "/quote-table.csv", H, T); P = []
    HP = ["Part", "Name", "Quantity", "Process", "Size, mm", "Volume each, cm3", "One piece, USD before tax (read)", "Note", "File"]
    for c, q, pr, note in PRINTS:
        s = solid(c); n = name(c, q, *(pr.split(" ") if pr in (SLS, MJF) else ["AT_HOME"])) + ".step"; assert len(n) < 50 and n.isascii(), n
        shutil.copyfile(os.path.join(RACINE, codes.publie(c)), f"{out}/prints/{n}"); P.append([c, codes.PIECES[c], q, pr, size(s), round(s.volume / 1000, 1), PRINT_PRICE.get(c, "not read"), note, n])
    write(out + "/prints/print-table.csv", HP, P)
    md = lambda H, R: "| " + " | ".join(H) + " |\n|" + "---|" * len(H) + "\n" + "".join("| " + " | ".join(str(v) for v in r) + " |\n" for r in R)
    open(out + "/quote.md", "w").write(f"""# HEMY v2.1: files to ask for a price

Drawn and calculated only: never built, never tested. One STEP file and one PDF drawing for each part, with the same name. Nothing was sent to a shop.

## Machined parts

{md([H[i] for i in (0, 1, 2, 3, 5, 6, 8, 9, 10, 11, 12, 13)], [[r[i] for i in (0, 1, 2, 3, 5, 6, 8, 9, 10, 11, 12, 13)] for r in T])}
- Finish of all the parts: the whole part bead blasted, then anodised, matte. No surface to mask.
- Prices of now: read by the owner at JLCCNC on 28 December 2026, quantity 1, aluminium 6061, bead blasting + NATURAL matte anodising, ISO 2768 medium, before tax and shipping. All of them came at once, without a manual quote.
- **SB-10 was read in 6061. It must be made in 7075: that price is still to be read,** so the total will rise.
- Dark gray and red were never read. Two pieces of SB-05 in one order may cost less than twice one piece.
- First version: read on the same day, natural anodising, WITHOUT blasting, except SB-10, read with blasting.
- Read on the same day, the same way, one piece: {"; ".join(f"{a} {b:.2f}" for a, b in OTHERS)}. Not read: A07, A08, A10.
- On the web page of the shop choose the metal (7075 for SB-10), "Threads: yes" (no for SB-05), bead blasting + anodising, the colour, and the quantity 2 for SB-05. These choices count more than the drawing.
- If the shop asks more for the pairs equal within 0.03, or for the +-0.05, ask once without these lines: the ring can still be set square on its two diagonals.
- Thin places: JLCCNC recommends more than 1.5 mm for bead blasting (page read on 28 December 2026: https://jlccnc.com/help/article/appearance-standard-guidelines). It is advice against bending, not a rule to refuse. Below 1.5 we only have small ribs and hole ends, each held by thick metal; the doors are the only thin part as a whole.
- SB-04: the hole of the push button is 16.2. Buy and measure the button before the order.

### Counterweight support SB-28, only for heavy tubes

File {w28}. Aluminium 6061-T6, quantity 1, bead blasted then anodised red. One thread M12, 6H; its drawing is the PDF of the same name. The STEP file is the one without the engraved text: the text would cost more and can be done by laser. Read at JLCCNC on 28 December 2026: {SB28:.2f} EUR before tax, natural anodising, on top of the total.
```text
One thread M12 x 1.75, 6H, through: a plain hole of 10.2 in the STEP file. The four other holes are plain. The part rests on two pads 17 wide: in one plane within 0.03. Foot of the band: radius 1, not smaller. Whole part bead blasted, then anodised red, matte. No masking.
```

### Remarks to paste, 500 characters at most

""" + "".join(f"**{c}**\n```text\n{t}\n```\n" for c, t in rem) + f"""
## Printed parts (folder prints)

{md(HP, P)}
Prices: JLC3DP, nylon 3201PA-F, grayish black, no finish. It gave no "Printing risk" for SB-17, SB-30, HM-01 and HM-02 in their present shape. This nylon is not the MJF nylon (PA12-HP) that the Homing kit asks for: before the flags are glued, check with the LED of the sensor board that they stop the light. If not, aluminium tape on one face of the half disc.

Not in this list: the window SB-09 (cut from a sheet of plastic), and the prints of the mount v2.0 that stay in use. Colour of the prints: not decided.
"""); print("written", out, "faults:", bad); return bad
def write(f, H, R): w = csv.writer(open(f, "w", newline="", encoding="utf-8")); w.writerow(H); w.writerows(R)


if __name__ == "__main__": sys.exit(1 if main(os.path.abspath(sys.argv[1])) else 0)
