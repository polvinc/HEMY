#!/usr/bin/env python3
"""Write the names of the parts and of the wires on the two views made by KiCad: power-top.png and power-bottom.png. Needs Pillow.
Run by export.sh, which leaves the two views in $WORK."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); WORK = os.environ["WORK"]; BW, BH = 42.0, 39.0
FONT = next(p for p in ("/System/Library/Fonts/Helvetica.ttc", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf") if os.path.exists(p)); big, small = ImageFont.truetype(FONT, 27), ImageFont.truetype(FONT, 22)


def mark(src, dst, back, notes):
    im = Image.open(os.path.join(WORK, src)).convert("RGB"); w, h = im.size; px = im.load(); g = lambda c: c[1] > c[0] + 12 and c[1] > c[2] + 8
    xs = [x for x in range(0, w, 2) if sum(g(px[x, y]) for y in range(0, h, 4)) > 25]; ys = [y for y in range(0, h, 2) if sum(g(px[x, y]) for x in range(0, w, 4)) > 25]
    x0, x1, y1 = min(xs), max(xs), max(ys); S = (x1 - x0) / BW; at = lambda u, v: ((x1 - u * S) if back else (x0 + u * S), y1 - v * S); d = ImageDraw.Draw(im)
    for t, p, c in notes:
        q, c = at(*p), at(*c); L = t.split("\n"); tw = max(d.textlength(l, font=big) for l in L); th = 31 * len(L); box = (c[0] - tw / 2 - 8, c[1] - th / 2 - 5, c[0] + tw / 2 + 8, c[1] + th / 2 + 5)
        d.line([q, (min(max(q[0], box[0]), box[2]), min(max(q[1], box[1]), box[3]))], fill=(255, 210, 0), width=5); d.ellipse([q[0] - 8, q[1] - 8, q[0] + 8, q[1] + 8], fill=(255, 210, 0))
        d.rectangle(box, fill=(255, 250, 225), outline=(200, 160, 0), width=3)
        for i, l in enumerate(L): d.text((c[0] - d.textlength(l, font=big) / 2, box[1] + 4 + 31 * i), l, font=big, fill=(20, 20, 20))
    d.text((20, h - 32), "Drawing made by KiCad. Prototype: never made, never tested.", font=small, fill=(70, 70, 70)); im.save(os.path.join(HERE, dst))


mark("top.png", "power-top.png", False,
     [("Q1, Q5\nsolder these first", (17.5, 32.6), (15.5, 42.0)), ("R1  470", (9.35, 33.4), (2.6, 42.0)), ("D2  band at the top", (25.75, 36.6), (28.5, 42.0)), ("Q4  1AM", (29.6, 34.9), (39.2, 42.0)), ("R6", (32.6, 34.2), (46.6, 38.6)),
      ("R2", (25.7, 31.6), (46.6, 36.3)), ("R3", (27.8, 31.2), (46.6, 34.0)), ("C1  2.2 uF", (30.2, 29.0), (48.4, 31.7)), ("D3  band\nat the bottom", (32.4, 28.2), (48.8, 28.7)), ("Q3  2A", (39.0, 26.1), (47.6, 25.2)), ("R5", (37.2, 22.2), (46.6, 22.2)),
      ("C2  220 nF", (23.9, 19.87), (48.4, 16.4)), ("Q2", (26.9, 21.9), (46.6, 19.2)), ("D1  band\non the right", (10.0, 22.2), (-6.4, 20.6)), ("R4", (6.6, 25.2), (-4.4, 24.0)), ("Button\nL+  L-  C  G", (2.6, 28.7), (-6.4, 29.6)), 
      ("IN", (3.25, 16.6), (-4.4, 16.6)), ("SADDLE", (3.25, 9.9), (-6.0, 9.9))])
mark("bottom.png", "power-bottom.png", True,
     [("Button: L+  L-  C  G\nno solder bridge here", (2.6, 27.3), (-6.6, 34.6)), ("MOUNT", (2.9, 24.4), (-6.0, 24.4)), ("IN", (3.25, 16.6), (-4.4, 16.6)), ("SADDLE", (3.25, 9.9), (-6.0, 9.9)), ("Pins of the fuse holders:\ncut to 1.7 mm", (28.35, 8.9), (47.5, 5.5))])
