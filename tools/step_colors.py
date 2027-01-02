#!/usr/bin/env python3
"""Colour of each part in its STEP file: the finish to order, seen at once in a CAD program or in the viewer of a shop that shows colours.

  python3 tools/step_colors.py           writes the colours. Run it after each export of a STEP file, then make_downloads.py
  python3 tools/step_colors.py --check   only says what is wrong
  python3 tools/step_colors.py --list    only says which file has which colour

The order pages are the source: the words "dark gray", "red", "natural", "black", "as machined" in the column Finish or Material of a metal part,
the usual nylon of the page for a printed part. Another colour? Change the word in the page, then run this script.
A file of several pages takes the colour of the first page below. One colour for the whole part. Only the colour changes, never the shape. Python 3 only."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools")); sys.dont_write_bytecode = True
import make_downloads as pages
COLOURS = {"dark gray": (.35, .36, .38), "red": (.75, .08, .10), "natural": (.80, .82, .84), "black": (.12, .12, .13), "as machined": (.62, .63, .65), "blue": (.17, .38, .72), "clear": (.84, .91, .95),
           "white nylon": (.95, .95, .93), "dark nylon": (.24, .24, .26)}      # sRGB. JLC3DP: 3201PA-F and MJF are grayish black, 3301PA and 1172Pro white (read on 31 December 2026)
# order page: colour of its printed parts at JLC3DP. The first page counts
PAGES = {"hemy-v2.1/buy.md": "dark nylon", "polar-base/buy.md": "white nylon", "upgrades/power/buy.md": "dark nylon", "upgrades/saddle/buy.md": "dark nylon",
         "upgrades/homing/buy.md": "dark nylon", "hemy-v2.0/order/1-machining.md": None, "hemy-v2.0/order/2-printing.md": "white nylon"}
# HEMY v2.0 asks for no finish: the colours of the author's mount. A07, A08, A10 and A12 are also parts of v2.1, and take its red
AUTHOR = {"A01": "dark gray", "A02": "dark gray", "A03": "black", "A04": "black", "A05": "red", "A05b": "red", "A06": "red", "A09": "black", "A11": "red"}
ID, RGB = r"#(\d+)\s*=\s*", re.compile(r"(?:COLOUR_RGB|DRAUGHTING_PRE_DEFINED_COLOUR)\s*\([^)]*\)")


def colour(page, row):
    """the colour that one row of an order page asks for, None if it asks for nothing"""
    text = " ".join(pages.plain(row.get(k, "")) for k in ("Finish", "Material", "How to print")).lower()
    if re.search(r"\b(6061|7075)", text):
        if "anodised" not in text and "as machined" in text: return "as machined"
        return next((c for c in ("dark gray", "red", "black", "natural") if re.search(rf"\b{c}\b", text)), "natural") if "anodised" in text else AUTHOR.get(row["Ref"])
    if "polycarbonate" in text: return "clear"      # the option SB-31: a STEP file cannot be seen through
    if page.startswith("upgrades/") and "pa12" not in text: return None      # printed at home, with any filament
    if "any plastic" in text and "pa12" not in text: return None
    return "blue" if re.search(r"\bblue\b", text) else PAGES[page]


def wanted():
    """{STEP file: its colour}"""
    out = {}
    for page in PAGES:
        for kind, name, rows in pages.tables(page):
            if kind not in ("zip", "links") or name not in ("1-machining", "2-printing"): continue
            for _, row in rows:
                for link in re.findall(r"\]\(([^)]*\.step)\b[^)]*\)", row.get("Files", "")):
                    c = colour(page, row)
                    if c: out.setdefault(pages.link_target(page, link), c)
    return out


def paint(text, rgb):
    """the text of a STEP file with one colour for the whole part"""
    new = "COLOUR_RGB('',%s)" % ",".join(f"{v:.2f}" for v in rgb)
    if RGB.search(text): return RGB.sub(new, text)
    solid = re.findall(ID + r"MANIFOLD_SOLID_BREP\b", text); place = re.search(r"ADVANCED_BREP_SHAPE_REPRESENTATION\s*\(\s*'[^']*'\s*,\s*\([^)]*\)\s*,\s*(#\d+)\s*\)", text)
    assert len(solid) == 1 and place and "STYLED_ITEM" not in text, "one solid without a colour is expected"
    n = max(int(i) for i in re.findall(r"(?m)^\s*#(\d+)\s*=", text)) + 1; end = text.rindex("ENDSEC;"); nl = "\r\n" if "\r\n" in text else "\n"
    lines = [f"MECHANICAL_DESIGN_GEOMETRIC_PRESENTATION_REPRESENTATION('',(#{n+1}),{place[1]})", f"STYLED_ITEM('color',(#{n+2}),#{solid[0]})", f"PRESENTATION_STYLE_ASSIGNMENT((#{n+3}))",
             f"SURFACE_STYLE_USAGE(.BOTH.,#{n+4})", f"SURFACE_SIDE_STYLE('',(#{n+5}))", f"SURFACE_STYLE_FILL_AREA(#{n+6})", f"FILL_AREA_STYLE('',(#{n+7}))", f"FILL_AREA_STYLE_COLOUR('',#{n+8})", new]
    return text[:end] + "".join(f"#{n+i} = {t};{nl}" for i, t in enumerate(lines)) + text[end:]


def main():
    check, only_list, wrong = "--check" in sys.argv, "--list" in sys.argv, 0; W = wanted()
    for f, c in sorted(W.items()):
        if only_list: print(f"{c:12} {f}"); continue
        with open(os.path.join(ROOT, f), "rb") as h: text = h.read().decode("latin1")
        new = paint(text, COLOURS[c])
        if new == text: continue
        wrong += 1; print(f"{f}: {c}")
        if not check:
            with open(os.path.join(ROOT, f), "wb") as h: h.write(new.encode("latin1"))
    print(f"{len(W)} STEP files with a finish, {wrong} " + ("with another colour" if check else "painted"))
    if check and wrong: print("Run python3 tools/step_colors.py, then python3 tools/make_downloads.py")
    return 1 if check and wrong else 0
if __name__ == "__main__": sys.exit(main())
