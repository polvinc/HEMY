"""polar-base/pictures/counter-nut.png: the counter nut of the azimuth screw and how it is set. Only numbers, letters and a few words, the page explains them in two languages.
   python3 counter_nut.py        needs matplotlib. The sizes come from polar-base/cad/params.py; the springs are drawn a little more open than they are"""
import math, os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, FancyArrowPatch, Arc
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')); sys.path.insert(0, R + '/polar-base/cad'); sys.dont_write_bytecode = True
import params as p
plt.rcParams.update({'font.family': ['Helvetica', 'Arial', 'DejaVu Sans'], 'hatch.linewidth': .8})
INK, PLATE, CHEEK, GOLD, STEEL, NUT, WHEEL, CLIP, BLUE, RED, SPRING, BARREL = '#1d2530', '#79c9b6', '#a9dbcf', '#e3b95a', '#c9d1da', '#8f9baa', '#b79ae0', '#f3a24a', '#1f6fd0', '#d23c32', '#4d5a69', '#e9d27c'
fig = plt.figure(figsize=(16, 9.9), dpi=125); fig.patch.set_facecolor('#eef2f7')
N, C, ZP = p.CNT, p.CLIP22, p.Z_DISC - p.Z_AZ      # top of the tongue, from the axis of the screw
X0, X1 = p.counter_nut()


def axes(x, y, w, h, x0, x1, y0, y1):
    a = fig.add_axes([x, y, w, h]); a.set_xlim(x0, x1); a.set_ylim(y0, y1); a.set_aspect('equal'); a.axis('off'); return a


def shape(a, pts, col, hatch=None, z=2, lw=1.3, ls='-', ec=INK): a.add_patch(Polygon(pts, closed=True, fc=col, ec=ec, lw=lw, hatch=hatch, zorder=z, joinstyle='round', ls=ls))
def box(a, x0, x1, y0, y1, col, hatch=None, z=2): shape(a, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], col, hatch, z)
def both(a, x0, x1, r0, r1, col, hatch=None, z=2): box(a, x0, x1, r0, r1, col, hatch, z); box(a, x0, x1, -r1, -r0, col, hatch, z)


def bubble(a, n, at, to, r=1.9):
    a.plot([at[0], to[0]], [at[1], to[1]], color=INK, lw=1.4, zorder=20); a.add_patch(Circle(to, r * .24, fc='white', ec=INK, lw=1.4, zorder=21))
    a.add_patch(Circle(at, r, fc=INK, ec='white', lw=1.6, zorder=22)); a.text(*at, str(n), color='white', ha='center', va='center', fontsize=17, fontweight='bold', zorder=23)


def thread(a, x0, x1, r=4.0, step=1.25):
    box(a, x0, x1, -r, r, STEEL, z=6); x = x0 + .3
    while x < x1 - .7: a.plot([x, x + step * .5], [-r, r], color='#8893a0', lw=.8, zorder=7); x += step


def foot(a, x, top, tip, z=8, r=1.5):
    box(a, x - r, x + r, tip, top, NUT, z=z); y = tip + .3
    while y < top - .3: a.plot([x - r, x + r], [y, y + .3], color=INK, lw=.7, zorder=z + .1); y += .6


# ---------------------------------------------------------------- the screw cut in the middle, to scale. x: along the screw, 0 on the axis of the barrel nut; west on the left
a = axes(.012, .43, .976, .50, -76, 27, -23.5, 25.5)
c0 = -p.X_CHEEK - p.X_PIN; c1 = c0 - p.T_CHEEK      # inner and outer face of the west cheek
both(a, c1, c0, p.AXK8[0] / 2 + 1.05, 21.5, CHEEK, '//', 1)
both(a, c1 + 1, c0 - 1, 4.1, 5.05, GOLD, z=3)                                        # bush
w = p.AXK8[2]; both(a, c1 - w, c1, 4.1, p.AXK8[1] / 2, GOLD, z=3)                     # needle bearing, outside
q = p.WHEEL_AZ; h0 = c1 - w - q['hh']; h1 = h0 - q['h']; e = (q['h'] - q['slot']) / 2
for s in (1, -1): shape(a, [(x, s * y) for x, y in ((c1 - w, 4), (c1 - w, q['hub'] / 2), (h0, q['hub'] / 2), (h0, q['flange'] / 2), (h0 - e, q['flange'] / 2), (h0 - e, q['od'] / 2), (h1 + e, q['od'] / 2), (h1 + e, q['flange'] / 2), (h1, q['flange'] / 2), (h1, 4))], WHEEL, '\\\\', 3)
box(a, h1 - p.K8, h1, -6.5, 6.5, STEEL, z=6); thread(a, h1, h1 + p.L_AZ)
both(a, c0, c0 + 5, 4.1, 8, GOLD, z=3)                                               # ball thrust bearing
h = p.SPR['16x8.2x0.9'][2] + p.SPR['16x8.2x0.9'][3] - .12
x = c0 + 5
for k, up in ((0, True), (1, False)):
    for s in (1, -1):
        i, o = (x, x + h - .9) if up else (x + h - .9, x); shape(a, [(i, s * 4.1), (i + .9, s * 4.1), (o + .9, s * 8), (o, s * 8)], SPRING, z=5, lw=.9)
    x += h
both(a, x, x + 8, 4, 6.5, NUT, z=5); LOCK = x + 8
low = -23.0
box(a, -p.X_TONGUE - p.X_PIN, p.X_TONGUE - p.X_PIN, low, ZP, PLATE, '//', 1); shape(a, [(-7.0, ZP), (7.0, ZP), (7.0, low), (-7.0, low)], GOLD, z=2)
F, TOP = N['flat'], p.H_NUT[1] - p.Z_AZ; shape(a, [(-F, TOP), (6, TOP), (6, low + 1.4), (-6, low + 1.4), (-6, N['low']), (-F, N['low'])], BARREL, '..', z=4)
both(a, X1, X1 + N['wash'], 4.2, 8, STEEL, z=5)
t, gap = .9, X1 + N['wash']; o = (-F - gap - 2 * t) / 1.0                            # two springs one in the other: rim on the washer, small edge on the flat
for k in range(2):
    for s in (1, -1): shape(a, [(gap + k * t + o, s * 4.1), (gap + (k + 1) * t + o, s * 4.1), (gap + (k + 1) * t, s * 8), (gap + k * t, s * 8)], SPRING if k else '#7b8998', z=5.5, lw=.9)
both(a, X0, X1, 4, 6.5, NUT, z=5)
for s in (1, -1): shape(a, [(x, s * y) for x, y in ((X0 - C['lip'], C['bore'] / 2), (X0, C['bore'] / 2), (X0, C['af'] / 2), (X1 - .3, C['af'] / 2), (X1 - .3, C['d'] / 2), (X0 - C['lip'], C['d'] / 2))], CLIP, z=4.5)
xe = X0 - C['back']; box(a, xe - 2, X0 - .1, *C['z'], CLIP, z=7.5); foot(a, xe, ZP + C['l'], ZP)
for u in (-1, 1): a.add_patch(FancyArrowPatch((gap + .9 + u * .3, 11.4), (gap + .9 + u * 5.3, 11.4), arrowstyle='-|>', mutation_scale=20, color=RED, lw=3, zorder=12))
for n, at, to in ((1, (-50, 19), (h1 + 6, 14.0)), (2, (-25.5, 17), (LOCK - 4, 5.3)), (3, (-19.5, 21.5), (X0 + 1.5, 7.8)), (4, (-13.3, 15.6), (X0 + 2.2, 5.3)), (5, (-2.6, 21.5), (X1 + .8, 6.6)), (6, (4.4, 17.6), (gap + 1.5, 6.6)), (7, (20.5, 9), (2.4, 5.2)), (8, (-23, -18), (xe, ZP + 1.6))): bubble(a, n, at, to)
fig.text(.5, .962, 'the azimuth screw, cut in the middle: the wheel is on the left', ha='center', va='center', fontsize=17, color=INK)

# ---------------------------------------------------------------- four views along the screw, from the wheel. y: north on the left, so south on the right
SUB = dict(A='turn until it stops', B='pull off, feet down, push on', C='block the nut', D='on the plate: both feet down')
def hexagon(turn): return [(6.5 / math.cos(math.pi / 6) * math.cos(math.radians(60 * i + turn)), 6.5 / math.cos(math.pi / 6) * math.sin(math.radians(60 * i + turn))) for i in range(6)]
def view(k, letter, clip, nut, feet, grip, ghost=None):
    b = axes(.012 + .247 * k, .015, .235, .325, -17.5, 17.5, -14.2, 14.2)
    if letter == 'D': box(b, -15.5, 11.5, -13.4, ZP, PLATE, '//', 1)
    box(b, -6, 6, ZP if letter == 'D' else -13.4, TOP, BARREL, '..', z=1.5); g = lambda t: (lambda x, y: (x * math.cos(math.radians(t)) - y * math.sin(math.radians(t)), x * math.sin(math.radians(t)) + y * math.cos(math.radians(t))))
    def body(t, col, z, **o):
        f = g(t); r, e, (z0, z1), fr = C['d'] / 2, C['ear'], C['z'], C['free']; arc = [(r * math.cos(math.radians(v)), r * math.sin(math.radians(v))) for v in range(0, 361, 3)]
        an, x_, gr, gw = C['grip']; u = math.radians(an); boss = [(l * math.cos(u) - v * math.sin(u), l * math.sin(u) + v * math.cos(u)) for l, v in ((6.9, -gw / 2), (gr, -gw / 2), (gr, gw / 2), (6.9, gw / 2))]
        shape(b, [f(*q) for q in boss], col, z=z, **o); shape(b, [f(*q) for q in arc], col, z=z + .1, **o)
        for s in (1, -1): shape(b, [f(*q) for q in ((s * 4.4, z0), (s * e, z0), (s * e, z1), (s * 4.4, z1))], col, z=z + .2, **o)
    if ghost is not None: body(ghost, 'none', 9, ls=(0, (4, 3)), ec='#6b7684')
    body(clip, CLIP, 3); f = g(clip)
    shape(b, hexagon(nut), NUT, z=5); b.add_patch(Circle((0, 0), 4, fc=STEEL, ec=INK, lw=1.3, zorder=6))
    for s, on in zip((1, -1), feet):                     # the feet lean with the clip
        x, lo = s * C['y'], C['z'][0] + .2
        while on and min(f(x + v, lo)[1] for v in (-1.5, 1.5)) > ZP + .02: lo -= .02
        shape(b, [f(*q) for q in ((x - 1.5, lo), (x + 1.5, lo), (x + 1.5, lo + C['l']), (x - 1.5, lo + C['l']))], RED if letter == 'D' else '#dfe4ea', z=7)
    an = math.radians(C['grip'][0]); l0 = 6.75 if grip else 8.6; v = [(l * math.cos(an) - t * math.sin(an), l * math.sin(an) + t * math.cos(an)) for l, t in ((l0, -1.5), (l0 + 5, -1.5), (l0 + 5, 1.5), (l0, 1.5))]
    shape(b, [f(*q) for q in v], RED if letter == 'C' else '#dfe4ea', z=7)
    fig.text(.030 + .247 * k, .372, letter, ha='center', va='center', fontsize=22, fontweight='bold', color='white', bbox=dict(boxstyle='round,pad=.32', fc=BLUE, ec='none')); fig.text(.052 + .247 * k, .372, SUB[letter], ha='left', va='center', fontsize=16, color=INK)
    return b, f
arc = lambda b, r, t0, t1: (b.add_patch(Arc((0, 0), 2 * r, 2 * r, theta1=min(t0, t1), theta2=max(t0, t1), color=RED, lw=3.4, zorder=12)), b.add_patch(FancyArrowPatch(*[(r * math.cos(math.radians(t)), r * math.sin(math.radians(t))) for t in ((t1 + 9, t1 - 4) if t0 > t1 else (t1 - 9, t1 + 4))], arrowstyle='-|>', mutation_scale=26, color=RED, lw=0, zorder=12)))
TN = 38.0                                                # where the nut happens to stop: any angle
b, _ = view(0, 'A', TN + 90, TN, (0, 0), 0); arc(b, 14.2, 20, -40)
b, _ = view(1, 'B', TN - 30, TN, (0, 0), 0, ghost=TN + 90); arc(b, 14.6, 40, -10)
b, _ = view(2, 'C', TN - 30, TN, (0, 0), 1); b.add_patch(FancyArrowPatch((17.0, -1.6), (12.6, -.9), arrowstyle='-|>', mutation_scale=26, color=RED, lw=3.4, zorder=12)); bubble(b, 9, (14.6, 5.6), (10.3, .4), 1.7)
b, f = view(3, 'D', TN - 30, TN, (1, 1), 1)
for s in (1, -1): x, y = f(s * C['y'], C['z'][1]); b.add_patch(FancyArrowPatch((x, 13.4), (x, 9.6), arrowstyle='-|>', mutation_scale=26, color=RED, lw=3.4, zorder=12))
fig.text(.5, .415, 'seen from the wheel, along the screw', ha='center', va='center', fontsize=15, color=INK)
O = sys.argv[1] if len(sys.argv) > 1 else R + '/polar-base/pictures/counter-nut.png'
fig.savefig(O, facecolor=fig.get_facecolor()); print(O)
