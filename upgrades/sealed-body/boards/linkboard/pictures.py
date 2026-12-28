#!/usr/bin/env python3
"""Write the names of the connectors on the two views made by KiCad: linkboard-front.png and linkboard-back.png. Needs Pillow.
Run by export.sh, which leaves the two views in $WORK."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); WORK = os.environ["WORK"]
FONT = next(p for p in ("/System/Library/Fonts/Helvetica.ttc", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf") if os.path.exists(p)); big, small = ImageFont.truetype(FONT, 30), ImageFont.truetype(FONT, 24)
Y0, Y1, Z0, Z1 = -36.6, 45.0, 57.0, 117.4               # corners of the board, axes of the mount


def frame():
    """edges of the board in the view of the front: the view of the back has the same ones, hidden by the connectors"""
    im = Image.open(os.path.join(WORK, "top.png")).convert("RGB"); w, h = im.size; px = im.load(); g = lambda c: c[1] > c[0] + 25 and c[1] > c[2] + 8
    xs = [x for x in range(0, w, 2) if sum(g(px[x, y]) for y in range(0, h, 4)) > 4]; ys = [y for y in range(0, h, 2) if sum(g(px[x, y]) for x in range(0, w, 4)) > 4]
    return min(xs), max(xs), max(ys)


FRAME = frame()


def mark(src, dst, back, notes):
    im = Image.open(os.path.join(WORK, src)).convert("RGB"); w, h = im.size; x0, x1, y1 = FRAME; S = (x1 - x0) / (Y1 - Y0)
    at = lambda y, z: ((x0 + (y - Y0) * S) if back else (x0 + (Y1 - y) * S), y1 - (z - Z0) * S); d = ImageDraw.Draw(im)
    for t, p, (px_, py_) in notes:
        q = at(*p); c = at(px_, py_); L = t.split("\n"); tw = max(d.textlength(l, font=big) for l in L); th = 35 * len(L); box = (c[0] - tw / 2 - 9, c[1] - th / 2 - 6, c[0] + tw / 2 + 9, c[1] + th / 2 + 6)
        d.line([q, (min(max(q[0], box[0]), box[2]), min(max(q[1], box[1]), box[3]))], fill=(255, 210, 0), width=5); d.ellipse([q[0] - 8, q[1] - 8, q[0] + 8, q[1] + 8], fill=(255, 210, 0))
        d.rectangle(box, fill=(255, 250, 225), outline=(200, 160, 0), width=3)
        for i, l in enumerate(L): d.text((c[0] - d.textlength(l, font=big) / 2, box[1] + 5 + 35 * i), l, font=big, fill=(20, 20, 20))
    d.text((20, h - 34), "Drawing made by KiCad. Prototype: never made, never tested.", font=small, fill=(70, 70, 70)); im.save(os.path.join(HERE, dst))


mark("top.png", "linkboard-front.png", False,
     [("R1, R2 1k", (31.2, 114.5), (12, 119.5)), ("Screw M3x6, on a spacer C23", (23.0, 109.2), (2, 101.5)), ("R3 22k", (22.7, 99.2), (11, 97)), ("U1: notch and contact 1\nat the top", (28.5, 90.0), (6, 90)),
      ("RT1", (41.2, 85.8), (50.5, 85.8)), ("Hole for\nthe USB tie", (40.8, 76.35), (52.6, 78.6)), ("C4 1uF", (42.4, 73.3), (51.5, 73.3)), ("R4 10k", (42.4, 70.95), (51.5, 70.1)), ("D1: band on\nthe outside", (43.8, 68.4), (53, 65.9)), ("Q1: contact 1\nin the corner", (42.4, 60.8), (53, 60.8)),
      ("R5 10k", (38.2, 72.2), (13, 82)), ("R7 39k", (42.4, 109.2), (51.5, 109.2)), ("C1: + contact", (27.5, 71.0), (8, 77.5)), ("R6 10k", (31.0, 68.2), (10, 65)), ("Screw M3x6,\non a spacer C23", (-23.0, 109.2), (-18, 92))])
mark("bottom.png", "linkboard-back.png", True,
     [("J5: wires of the base", (42.0, 112.0), (36, 122)), ("J4: USB\nof the saddle", (41.0, 84.5), (52.4, 85.5)), ("D2: band\nat the bottom", (31.6, 88.0), (6, 84)), ("Hole for\nthe USB tie", (40.8, 76.35), (52.4, 77.6)), ("J6: push\nbutton", (41.0, 70.0), (51.6, 69.9)), ("J7: 12 V from\nthe fuse board", (40.5, 61.1), (52.8, 61.1)),
      ("J1: into U13", (3.75, 110.2), (5, 98)), ("J2: into IN1", (20.45, 65.2), (4, 66.0)), ("K1: key pin", (20.45, 69.9), (4, 71.5)), ("J3: into H1", (-3.3, 108.3), (-14, 98)), ("J9: DEC sensor", (-33.5, 108.3), (-26, 121)), ("J8: RA sensor", (-33.5, 99.9), (-20, 88))])
