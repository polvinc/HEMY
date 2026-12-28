"""Step 3 of make.sh: background, close-up, cut faces, labels and arrows. python3 layout.py <folder> <result folder> [names]. Needs Pillow and numpy."""
import json, math, os, re, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import codes
IN, OUT = sys.argv[1].rstrip('/') + '/', sys.argv[2].rstrip('/') + '/'; os.makedirs(OUT, exist_ok=True)
INK, KIT, GREY, WATER, STOP = '#1D2530', '#1F5FBF', '#5B6673', '#1787E0', '#D0342C'; K = 2      # K: the drawing is made twice as large, then reduced
def font(s, bold=True):
    f = '/System/Library/Fonts/Supplemental/PTSans.ttc'; return ImageFont.truetype(f, round(s * K), index=7 if bold else 0) if os.path.exists(f) else ImageFont.truetype('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf', round(s * K))
class Page:
    def __init__(s, w, h, back):
        a, b = (np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float) for c in back); t = np.linspace(0, 1, h)[:, None, None]; s.im = Image.fromarray(np.broadcast_to(a + (b - a) * t, (h, w, 3)).round().astype('u1').copy()).convert('RGB'); s.w, s.h = w, h; s.ov = Image.new('RGBA', (w * K, h * K), (255, 255, 255, 0)); s.d = ImageDraw.Draw(s.ov); s.jobs = []
    def paste(s, f, x=0, y=0, size=None, circle=False, edge=0):
        im = Image.open(IN + f + '~.png').convert('RGBA'); J = json.load(open(IN + f + '.json')); size = size or im.size; im = im.resize(size, Image.LANCZOS) if im.size != tuple(size) else im
        if circle:      # its own background, a white ring and a soft shadow
            n = size[0]; b = Page(n, n, J['back']); b.im.paste(im, (0, 0), im); m = Image.new('L', (n * 4, n * 4), 0); ImageDraw.Draw(m).ellipse((0, 0, n * 4 - 1, n * 4 - 1), fill=255); m = m.resize((n, n), Image.LANCZOS); g = edge; ring = Image.new('L', ((n + 2 * g) * 4,) * 2, 0); ImageDraw.Draw(ring).ellipse((0, 0, (n + 2 * g) * 4 - 1, (n + 2 * g) * 4 - 1), fill=255); ring = ring.resize((n + 2 * g,) * 2, Image.LANCZOS)
            sh = Image.new('L', s.im.size, 0); sh.paste(ring, (x - g, y - g + 8)); sh = sh.filter(ImageFilter.GaussianBlur(14)).point(lambda v: v * .28); s.im.paste(Image.new('RGB', s.im.size, '#24384C'), (0, 0), sh); s.im.paste(Image.new('RGB', ring.size, 'white'), (x - g, y - g), ring); s.im.paste(b.im, (x, y), m)
        else: s.im.paste(im, (x, y), im)
        J['size'] = Image.open(IN + f + '~.png').size; J['map'] = (x, y, size[0] / J['size'][0]); return J
    def cut(s, J, k=1., x=0, y=0, clip=None, line=1.6):
        """flat colour and outline of each cut part"""
        big = Image.new('RGBA', s.ov.size, (0, 0, 0, 0)); W, H = s.ov.size
        for c in J['cut']:
            P = [[((x + q[0] * k) * K, (y + q[1] * k) * K) for q in w] for w in c['wires'] if len(w) > 2]; A = np.array([q for w in P for q in w]); x0, y0 = np.floor(A.min(0)).astype(int) - 2; x1, y1 = np.ceil(A.max(0)).astype(int) + 3; x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, W), min(y1, H)
            if x1 <= x0 or y1 <= y0: continue
            m = np.zeros((y1 - y0, x1 - x0), bool)
            for w in P: q = Image.new('1', (x1 - x0, y1 - y0)); ImageDraw.Draw(q).polygon([(a - x0, b - y0) for a, b in w], fill=1); m ^= np.array(q)
            big.paste(Image.new('RGBA', (x1 - x0, y1 - y0), (*c['colour'], 255)), (x0, y0), Image.fromarray((m * 255).astype('u1')))
            for w in P: ImageDraw.Draw(big).line(w, fill=(38, 48, 60, 255), width=round(line * K), joint='curve')
        if clip is None: clip = ('r', x, y, x + J['size'][0] * k, y + J['size'][1] * k)
        if clip: m = Image.new('L', s.ov.size, 0); (ImageDraw.Draw(m).ellipse if clip[0] == 'o' else ImageDraw.Draw(m).rectangle)([v * K for v in clip[1:]], fill=255); big.putalpha(Image.fromarray(np.minimum(np.array(big.getchannel('A')), np.array(m))))
        s.ov.alpha_composite(big); s.d = ImageDraw.Draw(s.ov)
    def fade(s, x0, y0, x1, y1, side):
        """the drawing goes to white at this side of the box"""
        s.flat(); g = np.linspace(0, 1, (y1 - y0) if side in 'tb' else (x1 - x0)); g = g[::-1] if side in 'tl' else g; g = g[:, None] if side in 'tb' else g[None, :]; m = Image.fromarray((np.broadcast_to(g, (y1 - y0, x1 - x0)) * 255).astype('u1').copy()); s.im.paste(Image.new('RGB', m.size, 'white'), (x0, y0), m)
    def flat(s): o = s.ov.resize((s.w, s.h), Image.LANCZOS); s.im.paste(o, (0, 0), o); s.ov = Image.new('RGBA', s.ov.size, (255, 255, 255, 0)); s.d = ImageDraw.Draw(s.ov)
    def line(s, P, col=INK, w=2.2, halo=5.5, dash=None):
        Q = [(x * K, y * K) for x, y in P]
        if dash:
            L = [math.dist(a, b) for a, b in zip(Q, Q[1:])]; n = 0; t = 0.; pos = lambda u: next(((a[0] + (b[0] - a[0]) * (u - c) / l, a[1] + (b[1] - a[1]) * (u - c) / l) for a, b, l, c in zip(Q, Q[1:], L, np.cumsum([0] + L)) if u <= c + l + 1e-6), Q[-1])
            while t < sum(L): s.d.line([pos(t), pos(min(t + dash * K, sum(L)))], fill=col, width=round(w * K)); t += 1.8 * dash * K
            return
        if halo: s.pen(Q, (255, 255, 255, 235), halo)
        s.pen(Q, col, w)
    def pen(s, Q, c, w, ends=False):
        """a line with round joints, points in fine pixels"""
        s.d.line(Q, fill=c, width=round(w * K)); r = w * K / 2 - 1.5
        for x, y in Q if ends else Q[1:-1]: s.d.ellipse((x - r, y - r, x + r, y + r), fill=c)
    def dot(s, p, col=INK, r=6): x, y = p[0] * K, p[1] * K; r *= K; s.d.ellipse((x - r - 2 * K, y - r - 2 * K, x + r + 2 * K, y + r + 2 * K), fill='white'); s.d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    def text(s, x, y, t, size=30, col=INK, anchor='lm', bold=True, halo=0): s.jobs.append((x, y, t, size, col, anchor, bold, halo))
    def width(s, t, size, bold=True): return font(size, bold).getlength(t) / K
    def label(s, x, y, t, *to, code=None, side='r', size=30, sub=None, col=None):
        """code in colour, name in black, a second line in grey; lines to the points `to`. side: 'r' = the text is left of the picture and its line starts on its right"""
        a = (code + '  ') if code else ''; W = s.width(a + t, size); x0 = x if side == 'l' else x - W
        for p in to: s.line([(x + 14 if side == 'r' else x - 14, y), p]); s.dot(p, col or (KIT if code else INK))
        if code: s.text(x0, y, code, size, KIT)
        s.text(x0 + s.width(a, size), y, t, size)
        if sub:
            for i, l in enumerate(sub.split('\n')): s.text(x0 if side == 'l' else x, y + size * 1.02 + i * size * .92, l, size * .8, GREY, 'lm' if side == 'l' else 'rm', False)
    def arrow(s, P, col=WATER, w=9, head=2.5, halo=4, smooth=True):
        """an arrow along a smooth curve"""
        P = [np.array(p, float) for p in P]
        if smooth and len(P) > 2:
            Q = [P[0]]; E = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]
            for i in range(1, len(E) - 2):
                a, b, c, d = E[i - 1:i + 3]
                for t in np.linspace(0, 1, 25)[1:]: Q.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
            P = Q
        h = head * w; e = P[-1]; R = list(P[:-1])
        while len(R) > 1 and math.dist(R[-1], e) < h: R.pop()
        u = (e - R[-1]) / max(1e-9, math.dist(e, R[-1])); b = e - u * h; n = np.array((-u[1], u[0])); R.append(b + u * 2); T = [tuple(q * K) for q in (e, b + n * h * .52, b - n * h * .52)]; L = [tuple(q * K) for q in R]
        if halo: s.pen(L, 'white', w + 2 * halo, True); c = sum(np.array(t) for t in T) / 3; s.d.polygon([tuple(c + (np.array(t) - c) * (1 + 2.6 * halo / h)) for t in T], fill='white')
        s.pen(L, col, w, True); s.d.polygon(T, fill=col)
    def drop(s, x, y, r=9, col=WATER):
        """a drop of water"""
        for q, c in ((r + 3, 'white'), (r, col)): s.d.polygon([(x * K + q * K * math.sin(a) * (1 - .9 * max(0, math.cos(a)) ** 1.5), y * K - q * K * (1.7 if math.cos(a) > 0 else 1) * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 72)], fill=c)
    def number(s, x, y, n, r=24, col=KIT): s.d.ellipse([(x - r - 3) * K, (y - r - 3) * K, (x + r + 3) * K, (y + r + 3) * K], fill='white'); s.d.ellipse([(x - r) * K, (y - r) * K, (x + r) * K, (y + r) * K], fill=col); s.text(x, y - 1, str(n), r * 1.35, 'white', 'mm')
    def save(s, name, note=True):
        if note: s.text(s.w - 36, s.h - 34, '3D view, not built yet', 24, GREY, 'rm', False)
        for x, y, t, size, col, an, b, halo in s.jobs: s.d.text((x * K, y * K), t, font=font(size, b), fill=col, anchor=an, stroke_width=halo * K, stroke_fill='white')
        o = s.ov.resize((s.w, s.h), Image.LANCZOS); s.im.paste(o, (0, 0), o); f = OUT + name + '.png'; s.im.save(f, optimize=True); codes.propre(f); print(name, s.im.size, os.path.getsize(f) // 1024, 'kB')
# ---------------------------------------------------------------- the pictures
def back(f): return json.load(open(IN + f + '.json'))['back']
def satellites():
    p = Page(1920, 1200, back('satellites')); J = p.paste('satellites'); n = 600; x, y = 1258, 520; m = J['points']['mount']; c = (x + n / 2, y + n / 2); r = 100; u = (c[0] - m[0], c[1] - m[1]); l = math.hypot(*u); u = (u[0] / l, u[1] / l)
    p.d.ellipse([(m[0] - r) * K, (m[1] - r) * K, (m[0] + r) * K, (m[1] + r) * K], outline='white', width=4 * K); p.line([(m[0] + u[0] * r, m[1] + u[1] * r), (c[0] - u[0] * (n / 2), c[1] - u[1] * (n / 2))], 'white', 4, 0)
    p.paste('satellites~close', x, y, (n, n), True, 9); p.text(60, 1088, 'HEMY v2.0 with the Weather kit', 46); p.text(60, 1144, '3D view, not built yet', 30, GREY, bold=False); p.save('satellites', False)
def two_uses():
    p = Page(1920, 1200, back('two~sat')); p.paste('two~sat', 0, 120); p.paste('two~astro', 1040, 120); p.line([(1040, 60), (1040, 1140)], 'white', 4, 0)
    for x, t, u in ((60, 'Upright: satellites', 'Two antennas, azimuth and elevation'), (1090, 'Tilted, here 48°: astronomy', 'The RA axis points to the pole')): p.text(x, 70, t, 46); p.text(x, 124, u, 32, GREY, bold=False)
    p.save('two-uses')
def mm(J):
    """(x, z) of a section in mm -> place on the page"""
    P = J['points']; X, Y, k = J['map']; return lambda x, z: (X + k * (P['o'][0] + (P['x'][0] - P['o'][0]) * x / 100), Y + k * (P['o'][1] + (P['z'][1] - P['o'][1]) * z / 100))
def dec_joint():
    p = Page(1920, 1200, ('#FFFFFF', '#FFFFFF')); J = p.paste('dec', 20, 0); p.cut(J, 1, 20); p.fade(480, 0, 661, 1200, 'r'); A = mm(J); n, x, y = 850, 795, 210; c, z = A(-61.5, 114); r = 18.5 * 5.9
    p.d.ellipse([(c - r) * K, (z - r) * K, (c + r) * K, (z + r) * K], outline=INK, width=3 * K); p.line([(c + r * .9, z - r * .43), (x + n / 2 - n / 2 * .87, y + n / 2 - n / 2 * .5)], INK, 2.6, 0); p.line([(c + r * .9, z + r * .43), (x + n / 2 - n / 2 * .93, y + n / 2 + n / 2 * .37)], INK, 2.6, 0); p.flat()
    Z = p.paste('dec~zoom', x, y, (n, n), True, 7); p.cut(Z, n / 1000, x, y, ('o', x, y, x + n, y + n), 2.2); B = mm(Z)
    p.text(760, 62, 'DEC joint, cut through its axis', 44); p.text(760, 116, 'The V-ring turns with the saddle. Its lip rubs on the frame.', 30, GREY, bold=False)
    # names on the parts, then the hood
    for q, t, z_, col in (((-71.5, 108), 'Saddle', 36, INK), ((-50, 118), 'Frame', 34, INK), ((-59.2, 107), 'WX-02', 30, INK), ((-59.2, 105.4), 'Carrier', 28, INK), ((-60.3, 113), 'V-ring', 27, 'white'), ((-58.2, 100.95), 'Output ring', 26, 'white')): p.text(*B(*q), t, z_, col, 'mm')
    h = B(-58.2, 130); p.line([(h[0], 186), h]); p.dot(h, KIT); W = p.width('WX-01  Hood', 30); p.text(h[0] - W / 2, 166, 'WX-01', 30, KIT); p.text(h[0] + W / 2, 166, 'Hood', 30, INK, 'rm')
    # the water
    p.arrow([B(-61.4, 131.8), B(-61.5, 126), B(-61.6, 121), B(-61.4, 116.6)], w=11); a = B(-53.9, 116.2); p.line([(1668, 640), (1600, 640), (a[0] + 6, a[1])], STOP, 3); p.dot(a, STOP, 8)
    for i, t in enumerate(('The lip rubs on', 'the frame: it', 'holds the', 'water back')): p.text(1680, 626 + 34 * i, t, 28, STOP)
    p.arrow([A(-15, 167), A(-45, 167), A(-60, 165.5), A(-64.3, 156), A(-64.2, 136), A(-63.8, 121)]); p.arrow([A(-56.4, 22), A(-56.4, 12), A(-57, 5), A(-59, -3), A(-59.2, -15)]); p.number(*A(-72, 158), 1); p.number(*A(-68, 3), 2)
    p.number(790, 1096, 1, 21); p.text(826, 1095, 'The rain runs down the hood and drops on the V-ring', 28); p.number(790, 1146, 2, 21); p.text(826, 1145, 'Then round the V-ring, down the frame, off the yellow strip WX-07', 28)
    p.save('dec-joint')
def ra_joint():
    p = Page(1920, 1200, ('#FFFFFF', '#FFFFFF')); J = p.paste('ra'); p.cut(J, 1, 0, 0, None, 2.2); p.fade(0, 0, 1920, 90, 't'); p.flat(); A = mm(J)
    def two(x, y, c, t, to): p.text(x, y, c, 30, KIT); p.text(x, y + 36, t, 30); w = p.width(t, 30); p.line([(x + w + 14 if to[0] > x else x - 14, y + 18), to]); p.dot(to, KIT)
    two(28, 262, 'WX-07', 'Drip strip', (334, 356)); two(1690, 580, 'WX-04', 'RA umbrella', (1170, 520)); two(1690, 120, 'WX-01', 'Hood', (1637, 200)); two(1690, 300, 'WX-08', 'Tail grid', (1452, 371))
    for q, t, z, c in (((503, 351), 'WX-03', 24, INK), ((1220, 351), 'WX-03', 24, INK), ((1280, 290), 'Frame', 30, INK), ((861, 676), 'Foot: it does not turn', 32, INK), ((861, 392), 'Output', 28, INK), ((861, 424), 'ring', 28, INK)): p.text(*q, t, z, c, 'mm')
    p.line([(806, 408), (690, 440)]); p.dot((690, 440))
    p.arrow([(312, 412), (306, 470), (302, 560)]); p.arrow([(1662, 396), (1664, 450), (1664, 560)]); p.arrow([(262, 742), (452, 484)]); p.arrow([(338, 764), (524, 514)]); p.arrow([(1160, 403), (1285, 403), (1314, 408), (1328, 430), (1331, 505)], w=8)
    p.number(258, 548, 1); p.number(1710, 500, 1); p.number(236, 690, 2); p.number(1384, 470, 3)
    p.text(60, 838, 'RA joint, cut through its axis', 44); p.text(60, 892, 'The frame turns on the fixed foot. No seal rubs here: the joint is covered, and it can drain.', 30, GREY, bold=False)
    for i, t in enumerate(('Rain drops from the hood and from the strip WX-07, outside the umbrella', 'Mount tilted: rain from the foot side stops at the umbrella WX-04', 'Water that gets in runs out between the collar WX-03 and the umbrella')): p.number(84, 964 + 58 * i, i + 1, 21); p.text(122, 963 + 58 * i, t, 30)
    p.save('ra-joint')
def exploded():
    p = Page(1920, 1200, back('exploded')); q = p.paste('exploded')['points']
    p.label(560, 270, 'V-ring carrier', q['carrier'], code='WX-02'); p.label(560, 350, 'Shaft plug', q['plug'], code='WX-06'); p.label(560, 430, 'V-ring, rubber', q['ring']); p.label(560, 510, 'Saddle plug', q['WX-05'], code='WX-05')
    p.line([(190, 886), q['knob']]); p.dot(q['knob']); p.text(60, 908, 'Knobs, 25 mm at most'); p.label(560, 1010, 'Drip strip', q['WX-07'], code='WX-07'); p.label(560, 1090, 'RA umbrella, 2 halves', q['WX-04a'], code='WX-04'); p.label(560, 1160, 'Foot plug', q['WX-10'], code='WX-10')
    p.label(1400, 210, 'Hood', q['WX-01'], code='WX-01', side='l'); p.label(1400, 130, 'Threaded rod M5: it holds the hood', q['rod'], side='l'); p.label(1400, 610, 'Mount v2.0, in grey', q['mount'], side='l', col=GREY); p.label(1400, 740, 'Tail grid', q['WX-08'], code='WX-08', side='l'); p.label(1400, 866, 'RA collar, 2 halves', (1044, 868), code='WX-03', side='l')
    p.label(1400, 1044, 'Gauge, a tool: print 3', code='WX-09', side='l'); p.save('exploded')
def hood_off():
    p = Page(1920, 1200, back('hood-off')); q = p.paste('hood-off')['points']; p.line([(q['bar'][0] - 6, q['bar'][1] - 1), q['axis2']], KIT, 3.2, 0, dash=9)
    for k, y in (('scr1', 1138), ('scr3', 1112)): p.arrow([(q[k][0], y), (q[k][0], y + 46)], KIT, 8)
    d = np.subtract(q['rod2'], q['rod1']); d = d / np.hypot(*d); e = np.array(q['rod2']) + d * 26; p.arrow([e, e + d * 120], KIT, 11); x = q['up1'][0] + 85; p.arrow([(x, 500), (x, 300)], KIT, 11)
    for n, y, t, u in ((3, 400, 'Lift the hood', 'The saddle stays in place'), (2, 610, 'Pull the rod out', 'It passes under the bar of the handle'), (1, 1010, 'Undo two M3 screws', 'The grid WX-08 stays on the cables')): p.number(1330, y, n, 27); p.text(1378, y - 1, t, 38); p.text(1378, y + 44, u, 28, GREY, bold=False)
    p.label(520, 330, 'Hood', (690, 300), code='WX-01'); p.label(520, 585, 'Handle of the mount', q['handle'])
    p.save('hood-off')
SCENES = {'satellites': satellites, 'two-uses': two_uses, 'exploded': exploded, 'dec-joint': dec_joint, 'ra-joint': ra_joint, 'hood-off': hood_off}
if __name__ == '__main__':
    for k in sys.argv[3:] or SCENES: SCENES[k]()
