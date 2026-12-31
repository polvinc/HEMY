#!/usr/bin/env python3
"""Current and temperature of the copper, computed from the filled board: needs numpy and scipy. COMPUTED values, nothing measured.
check_current.py new.json old.json        (written by geometry.py; old = the fuse board of upgrades/power, for comparison)
1. narrowest section between source and load, both faces added (minimum cut), and its heating by IPC-2221;
2. voltage drop and loss, resistor grid of 0.2 mm on both faces with the vias and the pins;
3. temperature of the whole board: heat spread by the copper of both faces, air at 10 W/m2K on each face, no heat into the wires or the cradle.
The first two follow check_current.py of the fuse board. The third one runs the same way on the old board: the difference counts more than the figure."""
import json, sys
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy.sparse.csgraph import maximum_flow, connected_components
from PIL import Image, ImageDraw
d, S, NX, NY, T, RHO, KCU, AIR = .2, 8, 210, 195, .070, 1.724e-5 * 1.2, .390, 10e-6       # mm; ohm.mm at about 70 C; W/mm.K; W/mm2.K
LAY = ("F.Cu", "B.Cu"); yy, xx = np.mgrid[0:NY, 0:NX]; CU, CW = (xx + .5) * d, (yy + .5) * d; disc = lambda c, D: np.hypot(CU - c[0], CW - c[1]) <= D / 2


def ras(polys):
    im = Image.new("L", (NX * S, NY * S), 0); q = ImageDraw.Draw(im)
    for p in polys: q.polygon([(x / d * S, y / d * S) for x, y in p], fill=1)
    return np.asarray(im, float).reshape(NY, S, NX, S).mean((1, 3)) > .5


class Board:
    def __init__(s, path): s.g = json.load(open(path)); s.nets = sorted({z["net"] for z in s.g["zones"]}); s.m = {n: np.array([ras([z["pts"] for z in s.g["zones"] if z["net"] == n and z["layer"] == l] + [p["pts"] for p in s.g["pads"] if p["net"] == n and p["layer"] == l]) for l in LAY]) for n in s.nets}
    def pads(s, net):
        o = {}
        for p in s.g["pads"]:
            if p["net"] == net: o.setdefault((p["ref"], p["pad"], tuple(p["c"])), []).append(p)
        return o
    def solve(s, net, src):
        """src: {(part, pad): current into the copper}. Gives the drops in V, the loss in W and its map"""
        M = s.m[net]; ix = -np.ones(M.shape, int); ix[M] = np.arange(M.sum()); n = M.sum(); I, J, G = [], [], []
        def link(a, b, c): I.extend(a); J.extend(b); G.extend(np.broadcast_to(c, len(a)))
        for k in (0, 1):
            for A, B in ((ix[k][:, :-1], ix[k][:, 1:]), (ix[k][:-1], ix[k][1:])): q = (A >= 0) & (B >= 0); link(A[q], B[q], T / RHO)
        node = {}
        for (r, pn, c), ps in s.pads(net).items():
            e = node.setdefault((r, pn), n + len(node)); D = ps[0]["drill"]
            for p in ps: k = LAY.index(p["layer"]); q = ix[k][(disc(c, max(D * 1.1, .6)) if D else ras([p["pts"]])) & M[k]]; link(q, np.full(len(q), e), 1 / (3e-4 if r in ("F1", "F2") else 2e-5) / max(len(q), 1) / len(ps))
        for v in s.g["vias"]:
            if v["net"] == net: a, b = (ix[k][disc(v["c"], .6) & M[k]] for k in (0, 1)); k = min(len(a), len(b)); link(a[:k], b[:k], np.pi * v["drill"] * .020 / RHO / 1.6 / max(k, 1))
        N = n + len(node); I, J, G = map(np.array, (I, J, G)); L = sp.coo_matrix((np.r_[G, G, -G, -G], (np.r_[I, J, I, J], np.r_[I, J, J, I])), (N, N)).tocsr(); rhs = np.zeros(N)
        for k, a in src.items(): rhs[node[k]] += a
        ref = node[min(src, key=src.get)]; lab = connected_components(L, directed=False)[1]; keep = lab == lab[ref]; assert all(keep[node[k]] for k in src), net; keep[ref] = False
        U = np.zeros(N); U[keep] = sl.spsolve(L[keep][:, keep].tocsc(), rhs[keep]); w = G * (U[I] - U[J]) ** 2; P = np.zeros(N); np.add.at(P, I, w / 2); np.add.at(P, J, w / 2); m = np.zeros(M.shape); m[M] = P[:n]
        return {k: abs(U[node[k]] - U[ref]) for k in src if node[k] != ref}, w.sum(), m
    def narrow(s, net, a, b):
        """mm of copper, 70 um thick, in the narrowest place between two groups of pads; weights of Boykov and Kolmogorov, right to about 5 %"""
        M = s.m[net]; ix = -np.ones(M.shape, int); ix[M] = np.arange(M.sum()); n = M.sum(); I, J, W = [], [], []; add = lambda p, q, w: (I.extend(p), J.extend(q), W.extend([w] * len(p))); ax, di = d * np.pi / 8, d * np.pi / 8 / 2 ** .5
        for q in ix:
            for A, B, w in ((q[:, :-1], q[:, 1:], ax), (q[:-1], q[1:], ax), (q[:-1, :-1], q[1:, 1:], di), (q[:-1, 1:], q[1:, :-1], di)): m = (A >= 0) & (B >= 0); add(A[m], B[m], w)
        for v in s.g["vias"]:
            if v["net"] == net: p, q = (ix[k][disc(v["c"], .6) & M[k]] for k in (0, 1)); k = min(len(p), len(q)); k and add(p[:k], q[:k], np.pi * v["drill"] * .020 / T / k)
        for (r, pn, c), ps in s.pads(net).items():
            for p in ps:
                k = LAY.index(p["layer"]); q = ix[k][(disc(c, max(p["drill"], .6)) if p["drill"] else ras([p["pts"]])) & M[k]]
                if (r, pn) in a: add([n] * len(q), q, 1e3)
                elif (r, pn) in b: add(q, [n + 1] * len(q), 1e3)
        W = np.round(np.array(W) * 1e4).astype(np.int32); g = sp.coo_matrix((np.r_[W, W], (np.r_[I, J], np.r_[J, I])), (n + 2, n + 2)).tocsr().astype(np.int32); return maximum_flow(g, n, n + 1).flow_value / 1e4
    def heat(s, copper, parts):
        """parts: [(W, [(part, pad)...])]. Temperature above the air, both faces"""
        cu = np.array([sum(m[k] for m in s.m.values()) > 0 for k in (0, 1)]); lab = np.array([sum((i + 1) * m[k] for i, m in enumerate(s.m.values())) for k in (0, 1)]); ix = np.arange(2 * NY * NX).reshape(2, NY, NX); I, J, G = [], [], []
        def link(a, b, g): I.append(a.ravel()); J.append(b.ravel()); G.append(np.broadcast_to(g, a.shape).ravel())
        fr = 8e-4 * .8; same = lambda A, B: np.where((A == B) & (A > 0), KCU * T + fr, fr)      # glass epoxy: 0.8 W/m.K along the board (half of its thickness for each face), 0.3 across
        for k in (0, 1): link(ix[k][:, :-1], ix[k][:, 1:], same(lab[k][:, :-1], lab[k][:, 1:])); link(ix[k][:-1], ix[k][1:], same(lab[k][:-1], lab[k][1:]))
        th = np.full((NY, NX), 3e-4 / 1.6 * d * d)
        for v in s.g["vias"]: m = disc(v["c"], .6); th[m] += KCU * np.pi * v["drill"] * .020 / 1.6 / m.sum()
        for p in s.g["pads"]:
            if p["drill"]: th[disc(p["c"], p["drill"])] += .1
        link(ix[0], ix[1], th); I, J, G = map(np.concatenate, (I, J, G)); N = 2 * NY * NX; L = sp.coo_matrix((np.r_[G, G, -G, -G], (np.r_[I, J, I, J], np.r_[I, J, J, I])), (N, N)).tocsr() + sp.identity(N) * AIR * d * d; q = copper.copy()
        for w, where in parts:
            m = np.zeros(q.shape)
            for p in s.g["pads"]:
                if (p["ref"], p["pad"]) in where: m[LAY.index(p["layer"])] += ras([p["pts"]])
            q += w * m / m.sum()
        return sl.spsolve(L.tocsc(), q.ravel()).reshape(2, NY, NX), q.sum()


rise = lambda i, w: (i / (.048 * (w * T / .0254 ** 2) ** .725)) ** (1 / .44)          # IPC-2221, outer layers
CASES = {"10.5 A: 7.5 + 3": (7.5, 3.0), "9.1 A: 7.5 + 1.6": (7.5, 1.6), "4.6 A: 3 + 1.6": (3.0, 1.6)}
RON = {"typical": 3.6e-3 * 1.2, "worst": 4.3e-3 * 1.25}                               # Q1, Q2: 25 C value of the maker x drift to about 70 C
SHARE = .45                                                                            # part of the current in Q1: its copper to the fuses is longer than the one of Q5
F1, F2_5 = 10.7e-3, 27.8e-3                                                              # ohm, hot: 0.6 W at 7.5 A, 0.25 W at 3 A, the figures of the page of the old board
F2_3 = lambda i: 33.75e-3 * (1 + .51 * (i / 3) ** 2)                                     # 3 A fuse: 33.75 mohm cold, 153 mV at 3 A (data sheet)
if __name__ == "__main__":
    new, old = Board(sys.argv[1]), Board(sys.argv[2]); bad = 0
    print("PROTOTYPE: computed values, nothing measured. Copper 70 um on both faces, at 70 C\n\n1. Narrowest place of each path, both faces added")
    Q1D, Q1S, Q2D, Q2S = [("Q1", "2"), ("Q5", "2")], [("Q1", "3"), ("Q5", "3")], ("Q2", "2"), ("Q2", "3")
    for net, a, name, s, t in (("+12V_IN", 10.5, "IN + to Q1 and Q5", [("W1", "1")], Q1D), ("+12V_P", 10.5, "Q1, Q5 to F1 and F2 together", Q1S, [("F1", "1"), ("F2", "1")]), ("+12V_P", 7.5, "Q1, Q5 to F1", Q1S, [("F1", "1")]), ("+12V_P", 3, "Q1, Q5 to F2", Q1S, [("F2", "1")]), ("+12V_SADDLE", 7.5, "F1 to SADDLE +", [("F1", "2")], [("W2", "1")]),
                              ("+12V_F2", 3, "F2 to Q2", [("F2", "2")], [Q2S]), ("+12V_MOUNT", 3, "Q2 to MOUNT +", [Q2D], [("W3", "1")]), ("GND", 7.5, "SADDLE - to IN -", [("W2", "2")], [("W1", "2")]), ("GND", 3, "MOUNT - to IN -", [("W3", "2")], [("W1", "2")])):
        w = new.narrow(net, s, t); r = rise(a, w); bad += r > 10; print(f"{'FAIL' if r > 10 else 'ok  '} {a:4.1f} A  {name:26s} {w:5.1f} mm  +{r:.1f} K (< 10)")
    def nets(i1, i2, o=False):
        i = i1 + i2; g = {("W2", "2"): i1, ("W3", "2"): i2, ("W1", "2"): -i}
        if o: return {"VIN_RAW": {("W1", "1"): i, ("U1", "1"): -i}, "VSTAR": {("U1", "3"): i, ("F1", "1"): -i1, ("F2", "1"): -i2}, "V_SADDLE": {("F1", "2"): i1, ("W2", "1"): -i1}, "V_MOUNT": {("F2", "2"): i2, ("W3", "1"): -i2}, "GND": g}
        return {"+12V_IN": {("W1", "1"): i, Q1D[0]: -i * SHARE, Q1D[1]: -i * (1 - SHARE)}, "+12V_P": {Q1S[0]: i * SHARE, Q1S[1]: i * (1 - SHARE), ("F1", "1"): -i1, ("F2", "1"): -i2}, "+12V_SADDLE": {("F1", "2"): i1, ("W2", "1"): -i1}, "+12V_F2": {("F2", "2"): i2, Q2S: -i2}, "+12V_MOUNT": {Q2D: i2, ("W3", "1"): -i2}, "GND": g}
    clip = lambda r: [(r, "1"), (r, "2")]
    print("\n2. Losses (W) and 3. temperature above the air (K), air 10 W/m2K on both faces\n" + " " * 44 + "copper   Q1+Q5  Q2    F1    F2   total   mean  hottest place   Q1, Q5 inside")
    for c, (i1, i2) in CASES.items():
        for b, name in ((old, "old board, module"), (new, "new board, typical"), (new, "new board, worst")):
            o = b is old; m, pc, dr = 0, 0, {}
            for n, s in nets(i1, i2, o).items(): v, p, x = b.solve(n, s); pc += p; m = m + x; dr[n] = v
            r = RON[name.split()[-1]] if not o else 0; q1 = (i1 + i2) ** 2 * r * (SHARE ** 2 + (1 - SHARE) ** 2) if not o else .4 * ((i1 + i2) / 10.5) ** 2; q2 = i2 ** 2 * r; f1, f2 = i1 ** 2 * F1, i2 ** 2 * (F2_5 if o else F2_3(i2))
            t, tot = b.heat(m, [(q1, [("U1", k) for k in "1234"] if o else Q1D)] + ([] if o else [(q2, [Q2D])]) + [(f1, clip("F1")), (f2, clip("F2"))]); k = np.unravel_index(t.argmax(), t.shape); tj = 0
            if not o: tj = t[0][ras([p["pts"] for p in b.g["pads"] if (p["ref"], p["pad"]) in Q1D])].mean() + q1 / 2 * 1.1
            print(f"{c:18s} {name:24s} {pc:6.2f} {q1:6.2f} {q2:5.2f} {f1:5.2f} {f2:5.2f} {tot:6.2f}  +{t.mean():4.1f}  +{t.max():4.1f} at {(k[2] + .5) * d:4.1f}, {(k[1] + .5) * d:4.1f} {'' if o else f'  +{tj:.1f}'}")
            if not o and i1 + i2 > 10: 
                path = dr["+12V_IN"][("W1", "1")] + dr["+12V_P"][Q1S[1]] + (i1 + i2) * (1 - SHARE) * r; print(f"{'':18s} voltage lost from IN + to the clip of F1: {path * 1e3:.0f} mV. Part of the current in Q1: {SHARE + (1 - 2 * SHARE) / 2 - (dr["+12V_IN"].get(Q1D[1], 0) - dr["+12V_IN"].get(Q1D[0], 0) + dr["+12V_P"][Q1S[0]] - dr["+12V_P"][Q1S[1]]) / (2 * r * (i1 + i2)):.2f} (computed with {SHARE})")
    raise SystemExit(1 if bad else 0)
