#!/usr/bin/env python3
"""Copper calculation on the filled zones read from the board file (output of check_board.py).
Needs numpy, scipy, Pillow. Usage: check_current.py board.json [picture_prefix]
1. widths of the narrow places, measured on a 0.05 mm raster; heating by IPC-2221 (external layer), as if the narrow place were endless
2. voltage drop, loss and current sharing by a resistive-sheet model (0.1 mm grid, both faces, holes as links)"""
import json, math, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.sparse import coo_matrix, csr_matrix
from scipy.sparse.linalg import spsolve
d = json.load(open(sys.argv[1])); pic = sys.argv[2] if len(sys.argv) > 2 else None
X0, Y0, WX, WY = -24.5, -47.5, 49.0, 19.5
def raster(net, layer, h, ss=4):
    k = ss/h; im = Image.new('L', (round(WX*k), round(WY*k)), 0); dr = ImageDraw.Draw(im); T = lambda p: ((p[0]-X0)*k, (p[1]-Y0)*k)
    for z in d['zones']:
        if z['net'] == net and z['layer'] == layer:
            for poly in z['polys']:
                dr.polygon([T(p) for p in poly[0]], fill=255)
                for hole in poly[1:]: dr.polygon([T(p) for p in hole], fill=0)
    for p in d['pads']:
        if p['net'] == net and layer in p['layers']:
            a, b = T((p['x']-p['w']/2, p['y']-p['h']/2)), T((p['x']+p['w']/2, p['y']+p['h']/2)); (dr.ellipse if p['shape'] == 'Circle' else dr.rectangle)([a, b], fill=255)
    for p in d['pads']:                       # holes remove copper (the solder that fills them is ignored)
        if p['drill'][0]:
            a, b = T((p['x']-p['drill'][0]/2, p['y']-p['drill'][1]/2)), T((p['x']+p['drill'][0]/2, p['y']+p['drill'][1]/2)); (dr.ellipse if p['drill'][0] == p['drill'][1] else dr.rectangle)([a, b], fill=0)
    return np.asarray(im.resize((round(WX/h), round(WY/h)), Image.BOX), float)/255
def width(net, layer, a, b):
    m = raster(net, layer, 0.05, 1) > .5; L = math.dist(a, b); n = int(L/0.01)
    return sum(m[int((a[1]+(b[1]-a[1])*i/n-Y0)/0.05), int((a[0]+(b[0]-a[0])*i/n-X0)/0.05)] for i in range(n))*L/n
def ipc(I, w, t): return (I/(0.048*((w/0.0254)*(t/0.0254))**0.725))**(1/0.44)
print('NARROW PLACES (width in mm; heating in K for an endless track, IPC-2221 external)')
print('%-52s %6s | %5s %7s %7s' % ('place', 'width', 'A', '2 oz', '1 oz'))
N = [('+12V top: screw H1 to J3 centre pad (XT60 + F5)', '+12V', 'F', (-4, -33), (1.0, -35.3), 10),
     ('+12V top: in front of the XT60 "-" pin (XT60)', '+12V', 'F', (-10.4, -34.35), (-10.4, -42), 10),
     ('+12V top: J3 centre pad to front ground (F5)', '+12V', 'F', (3.0, -36.9), (3.0, -41.8), 5),
     ('+12V top: W2 ground patch to front ground (F5)', '+12V', 'F', (8.6, -37.0), (8.6, -41.8), 5),
     ('+12V top: screw H2 to J4 centre pad (F5)', '+12V', 'F', (10, -33), (14.0, -35.3), 5),
     ('+12V bottom: W1 to F4', '+12V', 'B', (-2.0, -32.62), (2.6, -32.62), 5),
     ('+12V bottom: vias to F5', '+12V', 'B', (15.1, -31.8), (15.1, -35.2), 5),
     ('GND top: J3 centre pad to screw H2', 'GND', 'F', (5.0, -35.3), (10, -33), 6),
     ('GND bottom: J3 centre pad to screw H2', 'GND', 'B', (5.0, -35.3), (10, -33), 4),
     ('GND bottom: right of the XT60 "-" pin', 'GND', 'B', (-7.25, -40.0), (-7.25, -31.9), 10),
     ('J3P bottom: F4 to J3 pin 1', 'J3P', 'B', (0.7, -35.0), (5.6, -35.0), 5),
     ('J4P bottom: F5 to J4 pin 1', 'J4P', 'B', (16.8, -35.0), (20.4, -35.0), 5)]
rows = []
for name, net, L, a, b, I in N:
    w = width(net, L, a, b); rows.append((name, w)); print('%-52s %6.2f | %5.1f %7.1f %7.1f' % (name, w, I, ipc(I, w, .07), ipc(I, w, .035)))
w = sum(w for n, w in rows if 'J3 centre pad to screw H2' in n); print('%-52s %6.2f | %5.1f %7.1f %7.1f' % ('GND, both faces out of W2 together', w, 10, ipc(10, w, .07), ipc(10, w, .035)))
a = math.pi*(0.5+0.02)*0.02; print('one via: 0.5 mm hole, 20 um plating assumed: %.3f mm2; 5 A / 4 vias = 1.25 A each: %.1f K' % (a, (1.25/(0.048*(a/0.0254**2)**0.725))**(1/0.44)))
def solve(net, src, sinks, t, h=0.1, name=None):
    """src: (ref, pin) held at 0 V reference; sinks: {(ref, pin): amps}"""
    rho = 1.72e-5*(1+0.00393*25); ny, nx = round(WY/h), round(WX/h); ids = {}; n = 0; maps = {}
    for L in 'FB':
        m = raster(net, L, h, 4) > .5; idx = -np.ones(m.shape, int); idx[m] = np.arange(m.sum())+n; n += int(m.sum()); maps[L] = idx
    par = np.arange(n+0)                       # merge the cells of each pad (solder and lead = one potential)
    term = {}
    yy, xx = np.mgrid[0:ny, 0:nx]; cx, cy = X0+(xx+.5)*h, Y0+(yy+.5)*h
    items = [((p['ref'], p['pin']), p['x'], p['y'], p['w'] if not p['drill'][0] else p['drill'][0]+.4, p['h'] if not p['drill'][1] else p['drill'][1]+.4, p['shape'] == 'Circle', p['layers']) for p in d['pads'] if p['net'] == net]
    items += [(('via', i), v['x'], v['y'], v['d'], v['d'], True, ['F', 'B']) for i, v in enumerate(d['vias']) if v['net'] == net]
    lab = np.arange(n)
    for key, x, y, w, hh, rnd, ls in items:
        s = ((cx-x)**2+(cy-y)**2 < (w/2)**2) if rnd else ((abs(cx-x) < w/2) & (abs(cy-y) < hh/2))
        c = np.concatenate([maps[L][s & (maps[L] >= 0)] for L in ls]) if ls else []
        if len(c): lab[c] = c.min(); term[key] = c.min()
    G = t/rho; r, c, v = [], [], []
    for L in 'FB':
        I = maps[L]
        for a, b in ((I[:, :-1], I[:, 1:]), (I[:-1], I[1:])):
            k = (a >= 0) & (b >= 0); i, j = lab[a[k]], lab[b[k]]; k2 = i != j; i, j = i[k2], j[k2]; r += [i, j, i, j]; c += [j, i, i, j]; e = np.full(len(i), G); v += [-e, -e, e, e]
    A = coo_matrix((np.concatenate(v), (np.concatenate(r), np.concatenate(c))), (n, n)).tocsr(); rhs = np.zeros(n)
    for k, I in sinks.items(): rhs[term[k]] -= I
    s0 = term[src]
    from scipy.sparse.csgraph import connected_components
    _, comp = connected_components(A, False); keep = np.where((comp == comp[s0]) & (np.arange(n) != s0) & (lab == np.arange(n)))[0]
    u = np.zeros(n); u[keep] = spsolve(A[keep][:, keep], rhs[keep]); u = u[lab]
    res = {k: -u[term[k]] for k in sinks}; P = -sum(res[k]*-sinks[k] for k in sinks)
    for L in 'FB':
        I = maps[L]; f = np.where(I >= 0, u[I], np.nan); jx = np.full(I.shape, 0.); jy = jx.copy()
        jx[:, :-1] = np.nan_to_num((f[:, 1:]-f[:, :-1])*G/h); jy[:-1] = np.nan_to_num((f[1:]-f[:-1])*G/h); j = np.hypot(jx, jy)
        maps[L] = j; res['jy'+L] = jy
    if pic and name:
        for L in 'FB':
            j = maps[L]; q = np.clip(j/4, 0, 1); im = np.zeros(j.shape+(3,), np.uint8); im[..., 0] = 255*q; im[..., 1] = 255*np.clip(1-abs(q-.5)*2, 0, 1); im[..., 2] = 160*(1-q)*(j > 0)
            Image.fromarray(im[::-1]).resize((nx*3, ny*3)).save('%s_%s_%s.png' % (pic, name, L))
    return res, P, maps
print('\nSHEET MODEL at 45 C copper temperature')
for t in (.07, .035):
    print('--- %d um copper' % (t*1000))
    for title, net, src, sinks, nm in (
        ('10 A to the XT60, +12V', '+12V', ('W1', '1'), {('J2', '+'): 10}, 'p10'), ('10 A from the XT60, GND', 'GND', ('W2', '1'), {('J2', '-'): 10}, 'g10'),
        ('2 A XT60 + 4 A F4 + 4 A F5, +12V', '+12V', ('W1', '1'), {('J2', '+'): 2, ('F4', '1'): 4, ('F5', '1'): 4}, 'p244'),
        ('2 A XT60 + 4 A J3 + 4 A J4, GND', 'GND', ('W2', '1'), {('J2', '-'): 2, ('J3', '2'): 4, ('J4', '2'): 4}, 'g244'),
        ('5 A, F4 to J3 pin 1', 'J3P', ('F4', '2'), {('J3', '1'): 5}, None), ('5 A, F5 to J4 pin 1', 'J4P', ('F5', '2'), {('J4', '1'): 5}, None)):
        res, P, m = solve(net, src, sinks, t, name=nm if t == .07 else None)
        print('%-36s drop %s mV, loss %.3f W, highest density %.1f A/mm of width' % (title, ', '.join('%s.%s %.2f' % (k+(abs(x)*1000,)) for k, x in res.items() if isinstance(k, tuple)), abs(P), max(np.percentile(m[L][m[L] > 0], 99.5) for L in 'FB' if (m[L] > 0).any())))
        if t == .07 and nm == 'g10':
            f = lambda L: abs(np.sum(res['jy'+L][round((-34.3-Y0)/.1), round((2.6-X0)/.1):round((9.8-X0)/.1)]))*.1
            print('      ground out of W2: %.1f A on the top face, %.1f A on the bottom face (current crossing y = -34.3)' % (f('F'), f('B')))
