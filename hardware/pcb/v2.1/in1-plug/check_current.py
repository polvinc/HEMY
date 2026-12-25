#!/usr/bin/env python3
"""Current check of the copper of the IN1 plug board: needs numpy, scipy, Pillow. COMPUTED values, nothing measured.
Voltage drop, loss and current density at 5 A (fuse F2) on a 0.05 mm resistor grid: two faces of 35 um, vias, plated holes."""
import json, os, sys, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from PIL import Image, ImageDraw
g = json.load(open(os.path.join(os.environ["WORK"], "copper.json"))); I0 = 5.0
h, X0, Y0, NX, NY = .05, 28.5, -13.5, 310, 320; T = .035; RHO = 1.724e-5 * 1.2; gs = T / RHO       # ohm.mm, copper at about 70 C
LAY = ("F.Cu", "B.Cu"); yy, xx = np.mgrid[0:NY, 0:NX]; gx, gy = (xx + .5) * h + X0, (yy + .5) * h + Y0


def ras(polys):
    im = Image.new("L", (NX * 4, NY * 4), 0); d = ImageDraw.Draw(im)
    for p in polys: d.polygon([((x - X0) / h * 4, (y - Y0) / h * 4) for x, y in p], fill=1)
    return np.asarray(im, float).reshape(NY, 4, NX, 4).mean((1, 3)) > .5


def solve(net, a, z):
    M = np.array([ras([q["pts"] for q in g["zones"] + g["pads"] if q["net"] == net and q["layer"] == l]) for l in LAY])
    idx = -np.ones(M.shape, int); idx[M] = np.arange(M.sum()); n = M.sum(); I, J, G = [], [], []
    def link(p, q, c): I.extend(p); J.extend(q); G.extend(np.broadcast_to(c, len(p)))
    for k in (0, 1):
        for A, B in ((idx[k][:, :-1], idx[k][:, 1:]), (idx[k][:-1], idx[k][1:])): q = (A >= 0) & (B >= 0); link(A[q], B[q], gs)
    ends = {a: n, z: n + 1}; vias = []
    for (r, pn), node in ends.items():
        for p in g["pads"]:
            if (p["ref"], p["pad"]) != (r, pn): continue
            k = LAY.index(p["layer"]); m = (np.hypot(gx - p["c"][0], gy - p["c"][1]) < p["drill"] / 2 + .1) if p["drill"] else ras([p["pts"]]); q = idx[k][m & M[k]]
            if p["drill"]: q = q[q >= 0]
            link(q, np.full(len(q), node), 1e5 / len(q))
    for v in g["vias"]:
        if v["net"] != net: continue
        m = np.hypot(gx - v["c"][0], gy - v["c"][1]) < v["drill"] / 2 + .08; p, q = idx[0][m & M[0]], idx[1][m & M[1]]; k = min(len(p), len(q))
        if k: s = len(I); link(p[:k], q[:k], np.pi * v["drill"] * .020 / (RHO * 1.6) / k); vias.append((s, len(I)))
    N = n + 2; I, J, G = map(np.array, (I, J, G)); L = sp.coo_matrix((np.r_[G, G, -G, -G], (np.r_[I, J, I, J], np.r_[I, J, J, I])), (N, N)).tocsr()
    lab = sp.csgraph.connected_components(L, directed=False)[1]; keep = lab == lab[n + 1]; assert keep[n], net + " is cut"; keep[n + 1] = False; rhs = np.zeros(N); rhs[n] = I0
    V = np.zeros(N); V[keep] = sl.spsolve(L[keep][:, keep].tocsc(), rhs[keep]); c = G * (V[I] - V[J]); K = np.zeros(M.shape)
    for k in (0, 1):
        v = np.full((NY, NX), np.nan); v[M[k]] = V[idx[k][M[k]]]; ex, ey = np.nan_to_num(np.diff(v, axis=1)), np.nan_to_num(np.diff(v, axis=0))
        jx, jy = np.zeros((NY, NX)), np.zeros((NY, NX)); jx[:, :-1] += ex / 2; jx[:, 1:] += ex / 2; jy[:-1] += ey / 2; jy[1:] += ey / 2; K[k] = np.hypot(jx, jy) * gs / h
    return M, K, V[n] * 1e3, float((G * (V[I] - V[J]) ** 2).sum()), max(abs(c[a:b].sum()) for a, b in vias), len(vias)


def dT(i, w): return (i / (.048 * (w * T / .0254 ** 2) ** .725)) ** (1 / .44)          # IPC-2221, outer layer


print(f"PROTOTYPE: computed values, nothing measured.\n{I0:g} A, copper 35 um at 70 C, grid of {h} mm"); P = 0; top = np.zeros((2, NY, NX)); bad = 0
for net, a, z in (("+12V_IN", ("J2", "1"), ("J1", "2")), ("GND", ("J1", "1"), ("J2", "2"))):
    M, K, mv, p, iv, nv = solve(net, a, z); P += p; top = np.maximum(top, K)
    # widest strip that sees a given density: density seen by 1 % of the copper, turned into the width of a long straight track
    k = float(np.percentile(K[M], 99)); w = I0 / k; t = dT(I0, w); bad += t > 30 or iv > 1.5
    print(f"{net:8s} drop {mv:.1f} mV, loss {p * 1e3:.0f} mW, busiest via {iv:.2f} A, density under {k:.1f} A/mm over 99 % of the copper: like a long track of {w:.1f} mm, + {t:.0f} K")
print(f"Copper loss {P * 1e3:.0f} mW in all at {I0:g} A, {P * 1e3 * (3 / I0) ** 2:.0f} mW at 3 A")
im = np.clip(top / 4, 0, 1); im = np.concatenate([im[0], np.ones((NY, 6)), im[1]], 1); Image.fromarray((im * 255).astype("uint8")).resize((im.shape[1] * 2, im.shape[0] * 2)).save(os.path.join(os.environ["WORK"], "density.png"))
sys.exit(1 if bad else 0)
