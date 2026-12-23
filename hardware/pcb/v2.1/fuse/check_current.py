#!/usr/bin/env python3
"""Current check on the copper read back from the board: needs numpy, scipy, Pillow. COMPUTED values, nothing measured.
1. narrowest section met between source and load (scan lines through the filled copper, both faces added);
2. voltage drop and loss from a 0.1 mm resistor grid (2 faces, plated holes and vias)."""
import json, os, tempfile, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy import ndimage
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.abspath(__file__)); WORK = os.environ.get('WORK', os.path.join(tempfile.gettempdir(), 'fuse-board-work')); g = json.load(open(WORK + '/copper.json'))
h, S = .1, 4; NX, NY = 420, 390; T = .070; RHO = 1.724e-5 * 1.2        # ohm.mm, copper at about 70 C
LAY = ('F.Cu', 'B.Cu')
def ras(polys):
    im = Image.new('L', (NX*S, NY*S), 0); d = ImageDraw.Draw(im)
    for p in polys: d.polygon([(x/h*S, y/h*S) for x, y in p], fill=1)
    a = np.asarray(im, float).reshape(NY, S, NX, S).mean((1, 3)); return a > .5
yy, xx = np.mgrid[0:NY, 0:NX]; cu, cw = (xx+.5)*h, (yy+.5)*h
def copper(net):
    M = np.array([ras([z['pts'] for z in g['zones'] if z['net'] == net and z['layer'] == l] + [p['pts'] for p in g['pads'] if p['net'] == net and p['layer'] == l]) for l in LAY])
    return M
def disc(c, d): return (cu-c[0])**2 + (cw-c[1])**2 <= (d/2)**2
def solve(net, src):
    """src: {(ref, pad): current into the copper, A}"""
    M = copper(net); idx = -np.ones(M.shape, int); idx[M] = np.arange(M.sum()); n = M.sum(); I, J, G = [], [], []; gs = T/RHO
    def link(a, b, c): I.extend(a); J.extend(b); G.extend(np.broadcast_to(c, len(a)))
    for k in (0, 1):
        for A, B in ((idx[k][:, :-1], idx[k][:, 1:]), (idx[k][:-1], idx[k][1:])):
            q = (A >= 0) & (B >= 0); link(A[q], B[q], gs)
    holes = [(v['c'], v['drill'], None) for v in g['vias'] if v['net'] == net]
    seen = {}
    for p in g['pads']:
        if p['net'] == net: seen.setdefault((p['ref'], p['pad'], tuple(p['c'])), []).append(p)
    extra = {}; N = n
    for (r, pn, c), ps in seen.items():
        node = extra.setdefault((r, pn), N + len(extra)); d = ps[0]['drill']
        for p in ps:
            k = LAY.index(p['layer']); m = disc(c, d*1.1) if d else ras([p['pts']]); q = idx[k][m & M[k]]
            # pin or wire soldered in the hole; 0.3 mohm for each holder pin, nearly nothing for wires and stubs
            R = 3e-4 if r in ('F1', 'F2') else 2e-5
            link(q, np.full(len(q), node), 1/R/len(q)/(1 if len(ps) == 1 else 2)*1.0)
    for c, d, _ in holes:
        m = disc(c, d*1.3); a, b = idx[0][m & M[0]], idx[1][m & M[1]]
        if len(a) and len(b):
            R = RHO*1.6/(np.pi*d*.020); k = min(len(a), len(b)); link(a[:k], b[:k], 1/R/k)
    N = n + len(extra); I, J, G = map(np.array, (I, J, G)); L = sp.coo_matrix((np.r_[G, G, -G, -G], (np.r_[I, J, I, J], np.r_[I, J, J, I])), (N, N)).tocsr()
    rhs = np.zeros(N)
    for k, a in src.items(): rhs[extra[k]] += a
    ref = extra[min(src, key=src.get)]; keep = np.ones(N, bool); keep[ref] = False
    nc, lab = sp.csgraph.connected_components(L, directed=False); keep &= lab == lab[ref]
    V = np.zeros(N); V[keep] = sl.spsolve(L[keep][:, keep].tocsc(), rhs[keep])
    P = float((G*(V[I]-V[J])**2).sum())
    # sheet current density (A per mm of width) on each face
    K = np.zeros(M.shape)
    for k in (0, 1):
        v = np.full((NY, NX), np.nan); v[M[k]] = V[idx[k][M[k]]]
        ex = np.nan_to_num(np.diff(v, axis=1)); ey = np.nan_to_num(np.diff(v, axis=0))
        jx = np.zeros((NY, NX)); jx[:, :-1] += ex/2; jx[:, 1:] += ex/2; jy = np.zeros((NY, NX)); jy[:-1] += ey/2; jy[1:] += ey/2
        K[k] = np.hypot(jx, jy)*gs/h
    drops = {k: abs(V[extra[k]]-V[ref])*1e3 for k in src if extra[k] != ref}
    return M, K, drops, P
def dT(I, width, t=T):                       # IPC-2221, outer layers, as in the spec
    A = width*t/.0254**2; return (I/(.048*A**.725))**(1/.44)
def narrowest(net, src, snk):
    """Narrowest copper section between two terminals, both faces added: minimum cut of the copper on a 0.2 mm grid
    (8 neighbours, weights of Boykov and Kolmogorov: length right to about 5 %)."""
    from scipy.sparse.csgraph import maximum_flow
    M = copper(net); D = np.array([m.reshape(NY//2, 2, NX//2, 2).mean((1, 3)) >= .5 for m in M]); d = .2; n = D.sum()
    idx = -np.ones(D.shape, int); idx[D] = np.arange(n); I, J, W = [], [], []
    def add(a, b, w): I.extend(a); J.extend(b); W.extend([w]*len(a))
    ax, di = d*np.pi/8, d*np.pi/8/np.sqrt(2)
    for k in (0, 1):
        q = idx[k]
        for A, B, w in ((q[:, :-1], q[:, 1:], ax), (q[:-1], q[1:], ax), (q[:-1, :-1], q[1:, 1:], di), (q[:-1, 1:], q[1:, :-1], di)):
            m = (A >= 0) & (B >= 0); add(A[m], B[m], w)
    y, x = np.mgrid[0:NY//2, 0:NX//2]; cx, cy = (x+.5)*d, (y+.5)*d; big = 1e3; S, T0 = n, n+1
    for v in g['vias']:                      # a via joins the faces with the section of its own barrel: 20 um of plating
        if v['net'] == net:
            m = (np.hypot(cx-v['c'][0], cy-v['c'][1]) <= .3); a, b = idx[0][m & D[0]], idx[1][m & D[1]]; k = min(len(a), len(b))
            if k: add(a[:k], b[:k], np.pi*v['drill']*.020/T/k)
    for p in g['pads']:
        if p['net'] != net: continue
        t = (p['ref'], p['pad']); m = (np.hypot(cx-p['c'][0], cy-p['c'][1]) <= max(p['drill']/2, .3)) if p['drill'] else None
        k = LAY.index(p['layer'])
        if m is None:
            if t in src: r = ras([p['pts']]).reshape(NY//2, 2, NX//2, 2).mean((1, 3)) >= .5; q = idx[k][r & D[k]]; add([S]*len(q), q, big)
            continue
        q = idx[k][m & D[k]]
        if t in src: add([S]*len(q), q, big)
        elif t in snk: add(q, [T0]*len(q), big)
    I, J, W = np.array(I), np.array(J), np.round(np.array(W)*1e4).astype(np.int32)
    G = sp.coo_matrix((np.r_[W, W], (np.r_[I, J], np.r_[J, I])), (n+2, n+2)).tocsr().astype(np.int32)
    return maximum_flow(G, S, T0).flow_value/1e4
CASES = {'VIN_RAW': {('W1', '1'): 10.5, ('U1', '1'): -10.5}, 'VSTAR': {('U1', '3'): 10.5, ('F1', '1'): -7.5, ('F2', '1'): -3},
         'V_SADDLE': {('F1', '2'): 7.5, ('W2', '1'): -7.5}, 'V_MOUNT': {('F2', '2'): 3, ('W3', '1'): -3},
         'GND': {('W2', '2'): 7.5, ('W3', '2'): 3, ('W1', '2'): -10.5}}
CUTS = [('VIN_RAW', 10.5, 'IN+ to U1 VIN', [('W1', '1')], [('U1', '1')]),
        ('VSTAR', 10.5, 'U1 VOUT to F1 and F2 together', [('U1', '3')], [('F1', '1'), ('F2', '1')]),
        ('VSTAR', 7.5, 'U1 VOUT to F1 alone', [('U1', '3')], [('F1', '1')]),
        ('VSTAR', 3, 'U1 VOUT to F2 alone', [('U1', '3')], [('F2', '1')]),
        ('V_SADDLE', 7.5, 'F1 to SADDLE+', [('F1', '2')], [('W2', '1')]),
        ('V_MOUNT', 3, 'F2 to IN1+', [('F2', '2')], [('W3', '1')]),
        ('GND', 7.5, 'SADDLE- to IN-', [('W2', '2')], [('W1', '2')]),
        ('GND', 3, 'IN1- to IN-', [('W3', '2')], [('W1', '2')])]
if __name__ == '__main__':
    tot = 0; F1 = np.zeros((2, NY, NX))
    print('PROTOTYPE: computed values, nothing measured.\nGrid model 0.1 mm, 70 um copper on both faces, copper at 70 C')
    for n, s in CASES.items():
        M, K, d, P = solve(n, s); tot += P; F1 = np.maximum(F1, K)
        far = K[M & ~np.array([ndimage.binary_dilation(sum(disc(p['c'], p['drill'] + 1.2) for p in g['pads'] if p['net'] == n and p['drill']) > 0)]*2)]
        print('%-9s drop %s mV, loss %.0f mW, peak density away from the holes %.1f A/mm' % (n, {'.'.join(k): round(float(v), 2) for k, v in d.items()}, P*1e3, far.max()))
    print('Copper loss total %.0f mW' % (tot*1e3))
    print('\nNarrowest section of each path (both faces added), found by a minimum cut; heating from IPC-2221, outer layer,')
    print('as if the WHOLE path were that narrow and alone. Neighbouring hot parts are not included: see netlist.md.')
    bad = 0
    for n, a, lab, s, t in CUTS:
        w = narrowest(n, s, t); T2 = dT(a, w); bad += T2 > 10
        print('%-9s %4.1f A  %-32s %5.1f mm   2 oz: +%.1f K%s   (1 oz: +%.0f K)' % (n, a, lab, w, T2, '  ABOVE 10 K' if T2 > 10 else '', dT(a, w, .035)))
    im = np.clip(F1/4, 0, 1); im = np.concatenate([im[0][::-1], np.ones((NY, 6)), im[1][::-1]], 1)
    Image.fromarray((im*255).astype('uint8')).resize((im.shape[1]*2, im.shape[0]*2)).save(WORK + '/density.png')
    raise SystemExit(1 if bad else 0)
