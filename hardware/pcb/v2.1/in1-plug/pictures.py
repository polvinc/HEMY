#!/usr/bin/env python3
"""Write the names of the parts on the two views of the board: in1plug-front.png and in1plug-back.png. Needs Pillow.
Run by export.sh, which leaves the two views made by KiCad in $WORK."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); WORK = os.environ["WORK"]; S = 63.56
FONT = next(p for p in ("/System/Library/Fonts/Helvetica.ttc", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf") if os.path.exists(p))
big, small = ImageFont.truetype(FONT, 34), ImageFont.truetype(FONT, 26)


def mark(src, dst, back, notes):
    im = Image.open(os.path.join(WORK, src)).convert("RGB"); W = 1900; g = Image.new("RGB", (W, im.height + 40), "white"); bg = im.getpixel((2, 2)); d = ImageDraw.Draw(g)
    for y in range(im.height): d.line([(0, y), (W, y)], fill=im.getpixel((2, y)))
    ox = (W - im.width) // 2; g.paste(im, (ox, 0))
    at = lambda x, y: (ox + (1152 - (x - 29.0) * S if back else 224 + (x - 29.0) * S), 203 + (y + 13.05) * S)
    for t, (x, y), (px, py) in notes:
        q = at(x, y); L = t.split("\n"); w = max(d.textlength(l, font=big) for l in L); h = 40 * len(L); box = (px - w / 2 - 10, py - 6, px + w / 2 + 10, py + h + 4)
        d.line([q, (min(max(q[0], box[0]), box[2]), min(max(q[1], box[1]), box[3]))], fill=(255, 210, 0), width=5); d.ellipse([q[0] - 9, q[1] - 9, q[0] + 9, q[1] + 9], fill=(255, 210, 0))
        d.rectangle(box, fill=(255, 250, 225), outline=(200, 160, 0), width=3)
        for i, l in enumerate(L): d.text((px - d.textlength(l, font=big) / 2, py + 40 * i), l, font=big, fill=(20, 20, 20))
    d.text((20, im.height + 5), "Drawing made by KiCad. Prototype: never made, never tested.", font=small, fill=(90, 90, 90)); g.save(os.path.join(HERE, dst))


mark("top.png", "in1plug-front.png", False,
     [("J2: the lead\nplugs in here", (30.3, -7.9), (190, 540)), ("J2 contact 1: + 12 V", (37.3, -8.9), (1580, 330)), ("J2 contact 2: ground", (37.3, -6.9), (1580, 420)),
      ("J1 contact 2: + 12 V", (39.274, -2.554), (760, 1290)), ("J1 contact 1: ground", (41.814, -2.554), (1640, 870)), ("K1", (40.44, -5.094), (1640, 640)), ("K2", (41.814, 1.1), (1640, 1100)), ("K3", (34.53, -2.554), (560, 1130))])
mark("bottom.png", "in1plug-back.png", True,
     [("C2", (34.3, -11.85), (890, 60)), ("D1: band\non the side of K3", (30.6, -5.6), (1700, 760)), ("C1: black mark\non the side of C2", (34.85, -8.9), (1700, 300)), ("K3: key pins", (34.53, -2.554), (1700, 960)),
      ("J1: goes into IN1", (40.544, -2.554), (200, 880)), ("K1: key pin", (40.44, -5.094), (200, 620)), ("K2: key pins,\nthis one cut to 3 mm", (41.814, 1.1), (210, 1110))])
