"""Clearances, wind and strength of the two layouts of params.py. Sampling of every tube; hood of the specification. Output: loads.txt"""
import math, numpy as np
from params import *
G, RHO = 9.81, 1.25
def members(q):
    """name, end a, end b in (x,t,u) mm, wind width mm, half thickness for clearance, Cd, group"""
    R = []; p = q['p']; f = lambda n, a, b, d, cd=1.2, g='car', half=None: R.append((n, np.array(a, float), np.array(b, float), d, half if half is not None else d / 2, cd, g))
    f('profile', (q['out'] - p['h'] / 2, q['t0'], 0), (q['out'] - p['h'] / 2, q['t1'], 0), max(p['h'], p['w']), 2.0, 'car', p['h'] / 2)
    f('dovetail bar', (SEAT - 7, -100, 0), (SEAT - 7, 100, 0), 20, 2.0, 'bar', 7)
    f('cross tube', (q['xt'], q['tc'], q['c'] - q['LT'] / 2), (q['xt'], q['tc'], q['c'] + q['LT'] / 2), 40)
    for A, x0, u0, r in ((q['a'], q['xa'], q['ua'], q['ra']), (q['b'], q['xb'], q['ub'], q['rb'])):
        f(A['name'] + ' boom', (x0, r, u0), (x0, r + A['L'], u0), A['boom'], 1.2, A['name'])
        if 'len' in A:
            for s, l, d in zip(A['pos'], A['len'], A['dia']): f(A['name'] + ' element', (x0 - l / 2, r + s, u0), (x0 + l / 2, r + s, u0), d, 1.2, A['name'])
        else:
            h = A['H'] / 2; k = A['frame'] / 2
            for s in A['pos']:
                for g in (1, -1): f(A['name'] + ' element', (x0 - h, r + s, u0 - g * h), (x0 + h, r + s, u0 + g * h), A['strip'][0], 1.2, A['name'])
            for a, b in (((-k, -k), (k, -k)), ((k, -k), (k, k)), ((k, k), (-k, k)), ((-k, k), (-k, -k))): f(A['name'] + ' radiator', (x0 + a[0], r + A['rad'], u0 + a[1]), (x0 + b[0], r + A['rad'], u0 + b[1]), 8, 1.2, A['name'])
    return R
def world(p, el): c, s = math.cos(el), math.sin(el); return np.stack([p[..., 0], -(p[..., 1] * c - p[..., 2] * s), ZE + p[..., 1] * s + p[..., 2] * c], -1)
def box(p, lo, hi): return np.linalg.norm(np.maximum(np.maximum(np.array(lo) - p, p - np.array(hi)), 0), axis=-1)
def cyl(p, r, z0, z1): return np.hypot(np.maximum(np.hypot(p[..., 0], p[..., 1]) - r, 0), np.maximum(np.maximum(z0 - p[..., 2], p[..., 2] - z1), 0))
Z0 = FOOT - PLATE['e']
OB = {'hood': lambda p: box(p, (-59.2, -58.1, -6), (82.4, 58.1, 162.4)), 'umbrella': lambda p: cyl(p, 50, -24, -10), 'plate and flange': lambda p: cyl(p, 62, Z0 - 7, FOOT), 'hub of the flange': lambda p: cyl(p, 40, Z0 - 60, Z0),
      'mast': lambda p: cyl(p, 24.15, -3000, Z0 - 60), 'cable coil r 75, z -60 to -430': lambda p: cyl(p, 75, -430, -60), 'cables tied on the mast r 35, below -430': lambda p: cyl(p, 35, -3000, -430)}
def clear(q, els):
    B = {}
    for e in els:
        for n, a, b, d, h, cd, g in members(q):
            s = np.linspace(0, 1, 301)[:, None]; p = world(a + (b - a) * s, math.radians(e))
            for o, fn in OB.items():
                v = float(fn(p).min()) - h
                if o not in B or v < B[o][0]: B[o] = (v, e, n)
    return B
def scale(q, maker=True):
    """factor per antenna that gives the wind area (Diamond) or the wind load at 160 km/h (WiMo) of the maker; maker=False: area of the drawn parts, no shading"""
    if not maker: return {}
    k = {}
    for A in (q['a'], q['b']):
        boom = A['L'] * A['boom'] * 1e-6
        if 'A' in A: own = boom + sum(l * d for l, d in zip(A['len'], A['dia'])) * 1e-6; k[A['name']] = A['A'] / own
        else:
            F = 0.5 * RHO * 1.2 * (160 / 3.6) ** 2 * (boom + (2 * len(A['pos']) * math.sqrt(2) * A['H'] * A['strip'][0] / math.sqrt(2) + 2 * A['frame'] * 8) * 1e-6); k[A['name']] = A['F160'] / F
    return k
def wind(q, v=25.0, gust=False, maker=True):
    """worst over elevation and all wind directions, +-10 deg of slope. gust: the parts that help get half of the pressure"""
    K = scale(q, maker); W = dict(az=(0,), el=(0,), F=(0,), Mh=(0,), Tt=(0,)); M = members(q)
    for e in range(0, 91, 10):
        er = math.radians(e); P = [(world(a, er), world(b, er), d, cd, g) for n, a, b, d, h, cd, g in M]; pc = world(np.array([q['xt'], q['tc'], 0.0]), er); ax = np.array([0, -(-math.sin(er)), math.cos(er)])
        for w in range(0, 360, 10):
            for up in (-10, 0, 10):
                V = v * np.array([math.cos(math.radians(w)) * math.cos(math.radians(up)), math.sin(math.radians(w)) * math.cos(math.radians(up)), math.sin(math.radians(up))]); gr = {}; Fs = np.zeros(3)
                for a, b, d, cd, g in P:
                    L = b - a; l = np.linalg.norm(L); k = L / l; vn = V - k * (V @ k); F = 0.5 * RHO * cd * d * l * 1e-6 * np.linalg.norm(vn) * vn * K.get(g, 1.0); r = (a + b) / 2
                    x = gr.setdefault(g, np.zeros(10)); x[0:3] += np.cross((r - [0, 0, ZE]) / 1000, F); x[3:6] += np.cross((r - [0, 0, Z0]) / 1000, F)
                    if g not in ('car', 'bar'): x[6] += np.cross((r - pc) / 1000, F) @ ax
                    Fs += F
                Fh = 0.5 * RHO * 1.2 * 0.1416 * 0.1684 * v * V * [1, 1, 0]; gr['hood'] = np.zeros(10); gr['hood'][3:6] = np.cross([0, 0, (78 - Z0) / 1000], Fh); Fs = Fs + Fh; T = np.array(list(gr.values()))
                def tot(i):
                    x = T[:, i]
                    if gust: return max(x[x > 0].sum() + .5 * x[x < 0].sum(), -(x[x < 0].sum() + .5 * x[x > 0].sum()))
                    return abs(x.sum())
                Wm = q['m'] * G * np.array([q['cg'][0], 0]) / 1000                          # weight, offset along x only
                Mx, My = T[:, 3].sum(), T[:, 4].sum() + Wm[0] * -1 * -1
                R = dict(az=tot(2), el=tot(0), F=float(np.hypot(Fs[0], Fs[1])), Mh=math.hypot(Mx, abs(T[:, 4].sum()) + abs(Wm[0])), Tt=tot(6))
                for k_, x_ in R.items():
                    if x_ > W[k_][0]: W[k_] = (x_, e, w)
    return W
if __name__ == '__main__':
    out = open('loads.txt', 'w')
    def P(*a): print(*a); print(*a, file=out)
    for kind in ('light', 'xquad'):
        q = layout(kind); P('=====', kind, 'mass %.2f kg, centre of gravity x %.0f, t %.1f, u %.1f mm; tilt on the azimuth bearing %.1f N.m' % (q['m'], *q['cg'], q['m'] * G * abs(q['cg'][0]) / 1000), 'factors', {k: round(v, 2) for k, v in scale(q).items()})
        for lab, els in (('0..90', range(0, 91)), ('-30..0', range(-30, 1)), ('-90..0', range(-90, 1)), ('90..100', range(90, 101)), ('90..180', range(90, 181))): P(' clearance el', lab, '; '.join('%s %.0f (el %d, %s)' % (o, *v) for o, v in clear(q, els).items()))
        for e in range(0, 91, 15): P('  el %d' % e, '; '.join('%s %.0f' % (o, v[0]) for o, v in clear(q, [e]).items()))
        low = min(float(world(np.array([a, b]), math.radians(e))[:, 2].min()) for e in range(0, 91) for n, a, b, *_ in members(q)); P(' lowest point 0..90: z %.0f' % low)
        r = max(float(np.hypot(*world(np.array([a, b]), math.radians(e))[:, :2].T).max()) for e in range(0, 91) for n, a, b, *_ in members(q)); P(' largest radius swept in azimuth: %.0f mm' % r)
        for mk, g in ((True, False), (True, True), (False, False), (False, True)):
            w = wind(q, gust=g, maker=mk); P(' wind 25 m/s', "maker's area" if mk else 'area of the drawing', 'gust on one side' if g else 'even', '; '.join('%s %.1f (el %d, wind %d)' % (k, *v) for k, v in w.items()))
        A_, B_ = wind(q, gust=True), wind(q, gust=True, maker=False); w = {k: max(A_[k], B_[k]) for k in A_}
        cap = dict(az=(('motor moving 28.9', 28.9), ('brake 20', 20.0)), el=(('motor moving 28.9', 28.9), ('no power 7.0 low estimate', 7.0)))
        for k, L in cap.items(): P('  holds to:', k, '; '.join('%s: %.0f m/s (%.0f km/h)' % (n, 25 * math.sqrt(c / w[k][0]), 90 * math.sqrt(c / w[k][0])) for n, c in L))
        # permanent torque of the weight round the cross tube at the zenith (X-Quad), clamp capacity
        t = G * sum(m * (tt - q['tc']) for n, m, x, tt, u in q['masses'] if n in (q['a']['name'], q['b']['name'])) / 1000; P('  saddle clamp of the cross tube: torque round the tube, wind only %.1f N.m; capacity PP 1.9 kN x 20 mm = 38, aluminium 7.3 kN = 146 N.m; weight of the antennas at elevation 0, in the plane of the tube: %.1f N.m = %.0f N on the screws 52 apart' % (w['Tt'][0], t, t / 0.052))
        # bending of the tube
        I = math.pi / 64 * (40 ** 4 - 36 ** 4); Wt = I / 20; arm = max(q['ua'], -q['ub']) / 1000; fa = 0.5 * RHO * 1.2 * 0.10 * 625 if kind == 'light' else 39; M = (max(q['a']['m'], q['b']['m']) * G + fa) * arm; P('  tube 40x2: bending %.0f N.m, %.0f MPa, deflection %.1f mm' % (M, M * 1000 / Wt, (M / arm) * (arm * 1000) ** 3 / (3 * 70000 * I)))
    P('===== mast head, sized for 50 N.m bending and 40 N.m torsion')
    F = 4.0 / (0.2 * 0.005) / 1000; P(' four M5 at 4 N.m: %.1f kN each; joint A11/plate starts to open at %.0f N.m (disc r 32), friction 0.2 holds %.0f N.m, plus shear of the screws' % (F, 4 * F * 8, 4 * F * 0.2 * 32 * 2 / 3))
    P(' screws in shear alone at r 13.5: %.0f N each for 40 N.m' % (40 / 4 / 0.0135)); y = [60 - 31.5, 60 + 31.5]; P(' flange: four M6 on 89 (at +-31.5), heel at r 60: largest pull %.0f N for 50 N.m, shear %.0f N for 40 N.m' % (50 * y[1] / 1000 / (2 * (y[0] ** 2 + y[1] ** 2) * 1e-6), 40 / 4 / 0.0445))
    P(' set screw: slip 900 kg (maker) -> torsion %.0f N.m at r 24.15' % (900 * G * 0.02415)); b = 0.05; P(' plate 8 mm between A11 (r 32) and the screws (31.5 from the axis, corner r 44.5): line load %.0f N.m on %.0f mm width, %.0f MPa' % (50 * 12.5 / 89 * 1, 60, 6 * 50 * 12.5 / 89 / (0.060 * 0.008 ** 2) / 1e6))
    I = math.pi / 64 * (48.3 ** 4 - 41.9 ** 4); Fm = 0.5 * RHO * 1.2 * 0.0483 * 625
    for L in (1.5, 2.0): q = layout('xquad'); w = wind(q, maker=False); M = w['Mh'][0] + w['F'][0] * L + Fm * L * L / 2; P(' mast 48.3x3.2, %.1f m free, X-Quad, 25 m/s: %.0f N.m at the foot, %.0f MPa' % (L, M, M * 1000 / (I / 24.15)))
    alpha = math.radians(14.04); mu = 0.15; lift = 50 / 0.0435; dn = math.sin(alpha) + mu * math.cos(alpha); P(' Vixen clamp with one screw, 50 N.m across the plate C18: lift %.0f N, screw force %.0f N with friction 0.15, %.0f N without; hand knob M8 at 3 N.m gives %.0f N' % (lift, lift / dn * (math.cos(alpha) - mu * math.sin(alpha)), lift / math.tan(alpha), 3 / (0.2 * 0.008)))
    for n in (4, 5): 
        for r in (55, 58, 60): L = math.hypot(2 * math.pi * r * n, 370); P(' coil %d turns at r %d: %.2f m of cable, r %.0f to %.0f over +-270 deg' % (n, r, L / 1000, math.sqrt(L ** 2 - 370 ** 2) / (2 * math.pi * (n + .75)), math.sqrt(L ** 2 - 370 ** 2) / (2 * math.pi * (n - .75))))
