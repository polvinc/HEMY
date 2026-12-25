#!/usr/bin/env python3
"""Write the names of the connectors on the two pictures of the board. Needs Pillow. Run after export.sh."""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); S = 47.43
FONT = next(p for p in ("/System/Library/Fonts/Helvetica.ttc", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf") if os.path.exists(p))
big, small = ImageFont.truetype(FONT, 34), ImageFont.truetype(FONT, 26)


def mark(src, dst, back, notes, numbers):
    im = Image.open(os.path.join(HERE, src)).convert("RGB"); g = Image.new("RGB", (im.width, im.height + 40), "white"); g.paste(im, (0, 0)); d = ImageDraw.Draw(g)
    at = lambda x, y: ((1750 - (x + 6.2) * S) if back else (250 + (x + 6.2) * S), 211 + (-2.1 - y) * S)
    for t, (x, y), (px, py) in notes:
        q = at(x, y); w = max(d.textlength(l, font=big) for l in t.split("\n")); h = 40 * len(t.split("\n")); box = (px - w / 2 - 10, py - 6, px + w / 2 + 10, py + h + 4)
        d.line([q, (min(max(q[0], box[0]), box[2]), box[1] if q[1] < box[1] else box[3])], fill=(255, 210, 0), width=5); d.ellipse([q[0] - 9, q[1] - 9, q[0] + 9, q[1] + 9], fill=(255, 210, 0))
        d.rectangle(box, fill=(255, 250, 225), outline=(200, 160, 0), width=3)
        for i, l in enumerate(t.split("\n")): d.text((px - d.textlength(l, font=big) / 2, py + 40 * i), l, font=big, fill=(20, 20, 20))
    for n, x, y in numbers:
        q = at(x, y); d.ellipse([q[0] - 15, q[1] - 15, q[0] + 15, q[1] + 15], fill=(190, 0, 0)); d.text((q[0], q[1]), n, font=small, fill="white", anchor="mm")
    d.text((20, im.height + 5), "Drawing made by KiCad. Prototype: never made, never tested. Red dots: contact 1 of each connector.", font=small, fill=(90, 90, 90)); g.save(os.path.join(HERE, dst))


mark("linkboard-front.png", "linkboard-front-marked.png", False,
     [("J2: saddle USB cable", (-4.5, -4.2), (300, 60)), ("J1: solder joints of the plug for U13", (3.75, -4.0), (830, 60)), ("OFF: join the two pads\nto cut the saddle USB", (8.9, -4.0), (1330, 30)),
      ("J3: right ascension sensor", (3.6, -13.2), (700, 890)), ("J4: declination sensor", (11.2, -13.2), (1180, 890)), ("M3 screw", (23.0, -6.8), (1620, 700))],
     [("1", 0.05, -5.9), ("1", 1.55, -8.0), ("1", 9.15, -8.0), ("1", 1.95, -6.65)])
mark("linkboard-back.png", "linkboard-back-marked.png", True,
     [("J1: plug for U13", (3.75, -4.0), (1130, 60)), ("U2: data switch", (9.9, -4.6), (800, 60)), ("F1: resettable fuse", (-2.65, -4.2), (1500, 60)), ("D2", (-4.95, -4.4), (1740, 60)),
      ("U1: regulator", (8.45, -12.9), (870, 890)), ("R4: end nearest U2", (13.99, -4.1), (430, 60)), ("J5: wires to H1", (-2.55, -13.2), (1500, 890)), ("Q1", (2.8, -12.9), (1180, 890)), ("D1", (12.0, -8.75), (560, 830))],
     [("1", -0.45, -8.0), ("1", 1.75, -6.55)])
