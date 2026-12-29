"""number bubbles on the pictures of the guide: label.py <folder with N~.png and N.json> <folder for the pages> [width]"""
import sys, os, json, glob, math
from PIL import Image, ImageDraw, ImageFont
IN, OUT = sys.argv[1].rstrip('/') + '/', sys.argv[2].rstrip('/') + '/'; WID = int(sys.argv[3]) if len(sys.argv) > 3 else 1200; os.makedirs(OUT, exist_ok=True)
F = lambda s: ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', s, index=1)
BLUE, ORANGE, INK = (24, 104, 196), (201, 98, 4), (38, 42, 48)
for f in sorted(glob.glob(IN + '*.json'), key=lambda f: os.path.basename(f)):
    d = json.load(open(f)); im = Image.open(IN + f"{d['id']}~.png").convert('RGBA'); s = 2 * WID / 1500; size = (int(1500 * s), int(1050 * s)); im = im.resize(size, Image.LANCZOS)
    bg = Image.new('RGBA', size, (255, 255, 255, 255)); a, b = (250, 251, 253), (226, 233, 240)
    g = Image.new('RGB', (1, 64)); [g.putpixel((0, y), tuple(int(p + (q - p) * y / 63) for p, q in zip(a, b))) for y in range(64)]; bg = g.resize(size, Image.BICUBIC).convert('RGBA'); bg.alpha_composite(im); dr = ImageDraw.Draw(bg)
    R = 27 * s; mx, my = d['middle']; done = []
    for m in d['marks']:
        x, y = m['at']; L = math.hypot(x - mx, y - my) or 1; ux, uy = ((x - mx) / L, (y - my) / L) if L > 30 else (.7, -.7)
        best = None
        for k in range(24):         # the bubble goes outward from the part, away from the others and inside the picture
            an = math.atan2(uy, ux) + (k + 1) // 2 * (-1) ** k * math.pi / 12
            for r in (70, 95, 125, 160):
                bx, by = x + r * math.cos(an), y + r * math.sin(an)
                if not (45 < bx < 1455 and 45 < by < 1005): continue
                cost = k * 3 + r * .25 + sum(400 for q in done if math.hypot(q[0] - bx, q[1] - by) < 72) + sum(120 for q in d['marks'] if q is not m and math.hypot(q['at'][0] - bx, q['at'][1] - by) < 55)
                if best is None or cost < best[0]: best = (cost, bx, by)
        _, bx, by = best or (0, min(max(x, 50), 1450), min(max(y, 50), 1000)); done.append((bx, by)); col = INK if m['nr'] == 0 else ORANGE if m['screw'] else BLUE
        dr.line([(x * s, y * s), (bx * s, by * s)], fill=col, width=int(3 * s)); dr.ellipse([x * s - 5 * s, y * s - 5 * s, x * s + 5 * s, y * s + 5 * s], fill=col)
        dr.ellipse([bx * s - R, by * s - R, bx * s + R, by * s + R], fill=col, outline=(255, 255, 255), width=int(4 * s)); dr.text((bx * s, by * s), str(m['nr']) if m['nr'] else '+', font=F(int(32 * s)), fill='white', anchor='mm')
    # number of the step
    t = str(d['id']); w = dr.textlength(t, font=F(int(54 * s))); dr.rounded_rectangle([28 * s, 28 * s, 28 * s + w + 40 * s, 104 * s], 14 * s, fill=INK); dr.text((48 * s + w / 2, 67 * s), t, font=F(int(54 * s)), fill='white', anchor='mm')
    bg.convert('RGB').resize((WID, int(WID * .7)), Image.LANCZOS).save(OUT + f"{int(d['id']):02d}.jpg", quality=88, optimize=True)
