#!/usr/bin/env python3
"""Current check on the copper read back from the board: needs numpy, scipy, Pillow. COMPUTED values, nothing measured.
1. narrowest section met between the wire and the fuse contact (minimum cut of the filled copper, both faces added);
2. voltage drop and loss from a 0.05 mm resistor grid (2 faces, soldered holes);
3. rough heat balance of the whole part. Same method as the fuse board of this kit."""
import json, os, tempfile, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy import ndimage
from scipy.sparse.csgraph import maximum_flow
from PIL import Image, ImageDraw
WORK = os.environ.get('WORK', os.path.join(tempfile.gettempdir(), 'inlet-board-work')); g = json.load(open(WORK + '/copper.json'))
h, S = .05, 4; NX, NY = 320, 270; T = .070; RHO = 1.724e-5 * 1.2        # ohm.mm, copper at about 70 C
LAY = ('F.Cu', 'B.Cu'); AMPS = (10.5, 16.5); LIMIT = 10.0               # limit: 10 K at the first current; the second one is reported
def ras(polys):
    im = Image.new('L', (NX*S, NY*S), 0); d = ImageDraw.Draw(im)
    for p in polys: d.polygon([(x/h*S, y/h*S) for x, y in p], fill=1)
    return np.asarray(im, float).reshape(NY, S, NX, S).mean((1, 3)) > .5
yy, xx = np.mgrid[0:NY, 0:NX]; cu, cv = (xx+.5)*h, (yy+.5)*h
def copper(net): return np.array([ras([q['pts'] for q in g['zones'] + g['pads'] if q['net'] == net and q['layer'] == l]) for l in LAY])
def disc(c, d): return (cu-c[0])**2 + (cv-c[1])**2 <= (d/2)**2
def terminals(net):
    t = {}
    for p in g['pads']:
        if p['net'] == net and p['layer'] == 'F.Cu': t.setdefault(p['ref'], []).append((p['c'], p['drill']))
    return t                                                            # {'F3': two legs, 'W1' or 'W2': one wire}
def solve(net, I0):
    """I0 enters by the wire and leaves by the two legs of the contact."""
    M = copper(net); idx = -np.ones(M.shape, int); n = M.sum(); idx[M] = np.arange(n); I, J, G = [], [], []; gs = T/RHO
    def link(a, b, c): I.extend(a); J.extend(b); G.extend(np.broadcast_to(c, len(a)))
    for k in (0, 1):
        for A, B in ((idx[k][:, :-1], idx[k][:, 1:]), (idx[k][:-1], idx[k][1:])):
            q = (A >= 0) & (B >= 0); link(A[q], B[q], gs)
    node = {}
    for r, hs in terminals(net).items():
        node[r] = n + len(node)
        for c, d in hs:
            for k in (0, 1):                                            # soldered on both faces; 0.3 mohm for each brass leg, nearly nothing for the wire
                q = idx[k][disc(c, d*1.1) & M[k]]; R = 3e-4 if r == 'F3' else 2e-5; link(q, np.full(len(q), node[r]), 1/R/len(q)/2)
    N = n + len(node); I, J, G = map(np.array, (I, J, G)); L = sp.coo_matrix((np.r_[G, G, -G, -G], (np.r_[I, J, I, J], np.r_[I, J, J, I])), (N, N)).tocsr()
    wire = [r for r in node if r != 'F3'][0]; rhs = np.zeros(N); rhs[node[wire]] = I0; keep = np.ones(N, bool); keep[node['F3']] = False
    assert sp.csgraph.connected_components(L, directed=False)[0] == 1
    V = np.zeros(N); V[keep] = sl.spsolve(L[keep][:, keep].tocsc(), rhs[keep]); P = float((G*(V[I]-V[J])**2).sum())
    K = np.zeros(M.shape)                                               # sheet current density, A per mm of width, on each face
    for k in (0, 1):
        v = np.full((NY, NX), np.nan); v[M[k]] = V[idx[k][M[k]]]
        ex = np.nan_to_num(np.diff(v, axis=1)); ey = np.nan_to_num(np.diff(v, axis=0))
        jx = np.zeros((NY, NX)); jx[:, :-1] += ex/2; jx[:, 1:] += ex/2; jy = np.zeros((NY, NX)); jy[:-1] += ey/2; jy[1:] += ey/2
        K[k] = np.hypot(jx, jy)*gs/h
    far = K[M & ~np.array([ndimage.binary_dilation(sum(disc(c, d + 1.2) for hs in terminals(net).values() for c, d in hs) > 0)]*2)]
    return K, V[node[wire]]*1e3, P*1e3, far.max()
def dT(I, width, t=T): A = width*t/.0254**2; return (I/(.048*A**.725))**(1/.44)      # IPC-2221, outer layers
def narrowest(net):
    """Minimum cut on a 0.1 mm grid (8 neighbours, weights of Boykov and Kolmogorov: length right to about 10 % here)."""
    D = np.array([m.reshape(NY//2, 2, NX//2, 2).mean((1, 3)) >= .5 for m in copper(net)]); d = 2*h; n = D.sum()
    idx = -np.ones(D.shape, int); idx[D] = np.arange(n); I, J, W = [], [], []
    def add(a, b, w): I.extend(a); J.extend(b); W.extend([w]*len(a))
    ax, di = d*np.pi/8, d*np.pi/8/np.sqrt(2)
    for k in (0, 1):
        q = idx[k]
        for A, B, w in ((q[:, :-1], q[:, 1:], ax), (q[:-1], q[1:], ax), (q[:-1, :-1], q[1:, 1:], di), (q[:-1, 1:], q[1:, :-1], di)):
            m = (A >= 0) & (B >= 0); add(A[m], B[m], w)
    y, x = np.mgrid[0:NY//2, 0:NX//2]
    for r, hs in terminals(net).items():
        for c, dr in hs:
            for k in (0, 1):
                q = idx[k][(np.hypot((x+.5)*d-c[0], (y+.5)*d-c[1]) <= dr/2) & D[k]]; e = np.full(len(q), n + (r == 'F3'))
                add(*((q, e) if r == 'F3' else (e, q)), 1e3)
    I, J, W = np.array(I), np.array(J), np.round(np.array(W)*1e4).astype(np.int32)
    G = sp.coo_matrix((np.r_[W, W], (np.r_[I, J], np.r_[J, I])), (n+2, n+2)).tocsr().astype(np.int32)
    return maximum_flow(G, n, n+1).flow_value/1e4
def part_rise(I):
    """Whole part in still air: heat of the fuse and its contacts, cooled by its own surface and by two long 16 AWG wires that warm up too."""
    hc, area = 10.0, 1.0e-3                                             # W/m2K; m2: both faces of the board, holder, fuse
    per, kA, rw = np.pi*3.0e-3, 385*1.31e-6, 13.2e-3*1.2                # wire: perimeter m, W.m/K, ohm/m
    fin = np.sqrt(hc*per*kA); own = I*I*rw/(hc*per); G = hc*area + 2*fin
    return [(I*I*r + 2*fin*own)/G for r in (5.5e-3, 9.0e-3)]            # fuse 4.58 (cold) to 6.5 mohm (98 mV at 15 A), contacts 1 to 2.5 mohm (assumed)
if __name__ == '__main__':
    print('PROTOTYPE: computed values, nothing measured.\nGrid model 0.05 mm, 70 um copper on both faces, copper at 70 C')
    bad, F = 0, np.zeros((2, NY, NX)); w = {n: narrowest(n) for n in ('IN', 'OUT')}; NAME = {'IN': 'wire IN to fuse contact', 'OUT': 'fuse contact to wire OUT'}
    for a in AMPS:
        tot = 0; print('\n%.1f A' % a)
        for n in ('IN', 'OUT'):
            K, d, P, far = solve(n, a); tot += P; F = np.maximum(F, K)
            print('%-4s drop %.2f mV, loss %.0f mW (legs of the holder included), peak density away from the holes %.1f A/mm' % (n, d, P, far))
        print('Copper loss total %.0f mW' % tot)
    print('\nNarrowest section of each path (both faces added), found by a minimum cut; heating from IPC-2221, outer layer,')
    print('as if the WHOLE path were that narrow and alone. The heat of the fuse is not included: see below.')
    for a in AMPS:
        for n in ('IN', 'OUT'):
            t = dT(a, w[n]); over = t > LIMIT; bad += over and a == AMPS[0]
            print('%-4s %4.1f A  %-26s %5.1f mm   2 oz: +%.1f K%s   (1 oz: +%.0f K)' % (n, a, NAME[n], w[n], t, '  ABOVE 10 K' if over else '', dT(a, w[n], .035)))
    print('\nROUGH estimate for the whole part in still air, good to a factor of 1.5 at best: heat of the fuse and of its contacts')
    print('(5.5 to 9 mohm in all, contacts assumed), 10 W/m2K on 10 cm2, and two 16 AWG wires that carry the same current.')
    print('In a closed box the air round the part is itself warmer than the air outside: add that.')
    for a in AMPS: print('%4.1f A  fuse and contacts %.1f to %.1f W, about +%.0f to +%.0f K above the air round the part' % (a, a*a*5.5e-3, a*a*9e-3, *part_rise(a)))
    im = np.clip(F/6, 0, 1); im = np.concatenate([im[0][::-1], np.ones((NY, 6)), im[1][::-1]], 1)
    Image.fromarray((im*255).astype('uint8')).resize((im.shape[1]*2, im.shape[0]*2)).save(WORK + '/density.png')
    raise SystemExit(1 if bad else 0)
