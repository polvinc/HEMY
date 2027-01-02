"""polar-base/pictures/altitude-springs.png: how the springs of the altitude wheel are set. Only numbers and letters, the page explains them in two languages.
   python3 altitude_springs.py        needs matplotlib. The sizes on the left come from polar-base/cad/params.py; the springs on the right are drawn larger than life"""
import math, os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, FancyArrowPatch, FancyBboxPatch, Arc
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')); sys.path.insert(0, R + '/polar-base/cad'); sys.dont_write_bytecode = True
import params as p
plt.rcParams.update({'font.family': ['Helvetica', 'Arial', 'DejaVu Sans'], 'hatch.linewidth': .8})
INK, YOKE, GOLD, STEEL, NUT, WHEEL, CLIP, BLUE, RED = '#1d2530', '#79c9b6', '#e3b95a', '#c9d1da', '#8f9baa', '#b79ae0', '#f3a24a', '#1f6fd0', '#d23c32'
fig = plt.figure(figsize=(16, 9.6), dpi=125); fig.patch.set_facecolor('#eef2f7')


def axes(x, y, w, h, x0, x1, y0, y1):
    a = fig.add_axes([x, y, w, h]); a.set_xlim(x0, x1); a.set_ylim(y0, y1); a.set_aspect('equal'); a.axis('off'); return a


def shape(a, pts, col, hatch=None, z=2, lw=1.3): a.add_patch(Polygon(pts, closed=True, fc=col, ec=INK, lw=lw, hatch=hatch, zorder=z, joinstyle='round'))
def box(a, x0, x1, y0, y1, col, hatch=None, z=2): shape(a, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], col, hatch, z)
def both(a, x0, x1, y0, y1, col, hatch=None, z=2): box(a, x0, x1, y0, y1, col, hatch, z); box(a, -x1, -x0, y0, y1, col, hatch, z)


def bubble(a, n, at, to, r):
    a.plot([at[0], to[0]], [at[1], to[1]], color=INK, lw=1.4, zorder=20); a.add_patch(Circle(to, r * .22, fc='white', ec=INK, lw=1.4, zorder=21))
    a.add_patch(Circle(at, r, fc=INK, ec='white', lw=1.6, zorder=22)); a.text(*at, str(n), color='white', ha='center', va='center', fontsize=17, fontweight='bold', zorder=23)


def rod(a, y0, y1, r=3.0, step=1.0):
    box(a, -r, r, y0, y1, STEEL, z=6)
    y = y0 + step
    while y < y1: a.plot([-r, r], [y - step * .25, y + step * .25], color='#8893a0', lw=.8, zorder=7); y += step


def spring(a, y, h, t, up, ri=3.1, ro=6.25, z=5):
    """one disc spring between y and y + h. up: its rim is above its hole, like a saucer on a table"""
    lo, hi = (y, y + h - t) if up else (y + h - t, y)
    for s in (1, -1): shape(a, [(s * ri, lo), (s * ro, hi), (s * ro, hi + t), (s * ri, lo + t)], '#5f6d7d', z=z, lw=1.1)


def bearing(a, y, h=4.0, r=9.5):
    for y0, y1, c in ((y, y + h / 4, '#f0d28d'), (y + h * .75, y + h, '#f0d28d')): both(a, 3.1, r, y0, y1, c, z=4)
    both(a, 3.6, r - .6, y + h / 4, y + h * .75, GOLD, z=4)
    for s in (1, -1):
        for i in range(3): a.plot([s * (4.3 + i * 1.6), s * (5.3 + i * 1.6)], [y + h / 2] * 2, color=INK, lw=2.2, zorder=5, solid_capstyle='round')


# ---------------------------------------------------------------- left: the whole unit, to scale
a = axes(.01, .0, .40, .93, -42, 42, -36, 61)
o, f0, f1, c0, wi, fl = p.YK['x'], *p.YK['floor'], p.W_CEIL, p.YK['win'], p.WHEEL_ALT['flange'] / 2
for s in (1, -1):
    shape(a, [(s * x, y) for x, y in ((3.3, f0), (o, f0), (o, p.YK_TOP), (3.3, p.YK_TOP), (3.3, c0), (wi - 5, c0), (wi - 1, c0 - 1), (wi, c0 - 5), (wi, f1 + 5), (wi - 1, f1 + 1), (wi - 5, f1), (3.3, f1))], YOKE, '//', 1)
bearing(a, f1); bearing(a, c0 - 4)
w, q = p.W_PUL, p.WHEEL_ALT; e = (q['h'] - q['slot']) / 2
for s in (1, -1):
    shape(a, [(s * x, w + y) for x, y in ((3, 0), (fl, 0), (fl, e), (q['od'] / 2, e), (q['od'] / 2, q['h'] - e), (fl, q['h'] - e), (fl, q['h']), (10, q['h']), (10, q['h'] + q['hh']), (3, q['h'] + q['hh']))], WHEEL, '\\\\', 3)
both(a, 3, 5.77, p.W_THIN, p.W_THIN + p.H_THIN, NUT, z=6)
h = (c0 - 4 - p.W_THIN - p.H_THIN) / 3
for i, u in enumerate((True, False, True)): spring(a, p.W_THIN + p.H_THIN + i * h, h, .62, u)
g0, g1 = (w + q['h'] + v for v in p.CROWN_ALT['z']); r_ = p.CROWN_ALT['d'] / 2      # the crown: a clip on the hub, with a toothed rim above its two screws
for s in (1, -1): shape(a, [(s * x, y) for x, y in ((10.1, w + 10.3), (14.1, w + 10.3), (14.1, g0), (r_, g0), (r_, g1), (6.8, g1), (6.8, p.W_HUB + p.H_CLIP), (5.9, p.W_HUB + p.H_CLIP), (5.9, p.W_HUB + .15), (10.1, p.W_HUB + .15))], CLIP, z=5)
rod(a, -17, 55); both(a, 3, 5, -14, -8, NUT, z=6)
for n, at, to in ((1, (-37, 47), (-30, 36.5)), (2, (37, 47), (9, 32)), (3, (-18, 50), (-5.6, 28.7)), (4, (18, 50), (5.2, 26.6)), (5, (37, -15), (18, 8.5)), (2, (-18, -17), (-8, 4)), (6, (-37, -17), (-1.5, -11.5)), (7, (39, 22), (19, 27))): bubble(a, n, at, to, 3.0)
fig.text(.208, .945, 'the altitude unit, cut in the middle', ha='center', va='center', fontsize=17, color=INK)

# ---------------------------------------------------------------- right: three close views, springs larger than life
T, H0 = .85, 2.05                                        # drawn thickness and free height of a spring
NAMES = ('A', 'B', 'C'); SUB = ('loose', 'contact', 'half a turn more')
for k in range(3):
    b = axes(.415 + .195 * k, .335, .185, .53, -16.5, 16.5, -3, 25.4)
    comp, gap = (0, .95) if k == 0 else (0, 0) if k == 1 else (.62, 0)
    ceil = 21.4; both(b, 3.3, 15.5, ceil, 24.4, YOKE, '//', 1); bearing(b, ceil - 4)
    hs = H0 - comp; top = ceil - 4 - 3 * hs - gap
    for i, u in enumerate((True, False, True)): spring(b, top + i * hs, hs, T, u)
    both(b, 3, 5.77, top - 4.3, top, NUT, z=6)
    for s in (1, -1): shape(b, [(s * 3, -2.6), (s * 10, -2.6), (s * 10, 4.6), (s * 3, 4.6)], WHEEL, '\\\\', 3)
    for s in (1, -1): shape(b, [(s * x, y) for x, y in ((10.1, -2.6), (14.1, -2.6), (14.1, 5.2), (16.4, 5.2), (16.4, 10.2), (5.9, 10.2), (5.9, 4.85), (10.1, 4.85))], CLIP, z=5)
    rod(b, -2.9, 25.2)
    fig.text(.5075 + .195 * k, .945, NAMES[k], ha='center', va='center', fontsize=22, fontweight='bold', color='white', bbox=dict(boxstyle='round,pad=.32', fc=BLUE, ec='none')); fig.text(.5075 + .195 * k, .893, SUB[k], ha='center', va='center', fontsize=17, color=INK)
    if k == 0:                                           # the wheel can be moved up and down with the fingers
        for u in (1, -1): b.add_patch(FancyArrowPatch((u * 15.5, -2.4), (u * 15.5, 4.9), arrowstyle='<|-|>', mutation_scale=22, color=RED, lw=3, zorder=9))
    if k == 2:                                           # the nut has gone up, the springs are pressed
        for u in (1, -1): b.add_patch(FancyArrowPatch((u * 9.6, 11.0), (u * 9.6, 16.4), arrowstyle='-|>', mutation_scale=24, color=RED, lw=3.4, zorder=9))
    # seen from above
    d = axes(.42 + .195 * k, .045, .175, .27, -30.5, 30.5, -29.3, 29.3); d.add_patch(Circle((0, 0), fl, fc=WHEEL, ec=INK, lw=1.3)); turn = 180 if k == 2 else 0
    g = math.radians(turn); rot = lambda x, y: (x * math.cos(g) - y * math.sin(g), x * math.sin(g) + y * math.cos(g))
    C = p.CROWN_ALT; arc = []                            # its rim, with the grips for a finger
    for t in range(-151, 512):
        x, y = 21.4 * math.cos(math.radians(t / 2)), 21.4 * math.sin(math.radians(t / 2))
        for i in range(C['n']):
            u = math.radians(360 * (i + .5) / C['n'] - 90); gx, gy = C['r'] * math.cos(u), C['r'] * math.sin(u); e_ = math.hypot(x - gx, y - gy)
            if e_ < C['grip'] / 2: k_ = math.radians(t / 2); b_ = math.cos(k_) * gx + math.sin(k_) * gy; rr = b_ - math.sqrt(max(0, b_ * b_ - C['r'] ** 2 + (C['grip'] / 2) ** 2)); x, y = rr * math.cos(k_), rr * math.sin(k_)
        arc.append((x, y))
    shape(d, [rot(*v) for v in arc + [(-5.2, -20.8), (-5.2, 5.8), (5.2, 5.8), (5.2, -20.8)]], CLIP, z=3)
    d.add_patch(Polygon([rot(5.77 * math.cos(math.radians(30 + 60 * i)), 5.77 * math.sin(math.radians(30 + 60 * i))) for i in range(6)], fc=NUT, ec=INK, lw=1.3, zorder=4)); d.add_patch(Circle((0, 0), 3, fc=STEEL, ec=INK, lw=1.3, zorder=5))
    if k:
        d.plot([0, 0], [fl - 2.2, fl + 1.8], color=RED, lw=5, zorder=6, solid_capstyle='butt'); u, v = rot(0, 14.4), rot(0, 20.6); d.plot([u[0], v[0]], [u[1], v[1]], color=INK, lw=5, zorder=6, solid_capstyle='butt')
    if k == 0: d.add_patch(Arc((0, 0), 25, 25, theta1=20, theta2=80, color=RED, lw=3, zorder=8)); t = math.radians(80); d.add_patch(FancyArrowPatch((12.5 * math.cos(t - .12), 12.5 * math.sin(t - .12)), (12.5 * math.cos(t + .12), 12.5 * math.sin(t + .12)), arrowstyle='-|>', mutation_scale=22, color=RED, lw=3, zorder=8))
    if k == 2: d.add_patch(Arc((0, 0), 25, 25, theta1=104, theta2=262, color=RED, lw=3, zorder=8)); t = math.radians(262); d.add_patch(FancyArrowPatch((12.5 * math.cos(t - .12), 12.5 * math.sin(t - .12)), (12.5 * math.cos(t + .06), 12.5 * math.sin(t + .06)), arrowstyle='-|>', mutation_scale=22, color=RED, lw=3, zorder=8))
fig.text(.70, .026, 'seen from above', ha='center', va='center', fontsize=15, color=INK)
fig.savefig(R + '/polar-base/pictures/altitude-springs.png', facecolor=fig.get_facecolor()); print('ok')
