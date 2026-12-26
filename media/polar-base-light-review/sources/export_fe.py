#!/usr/bin/env python3
"""The finite element results for the deformed pictures: python export_fe.py OUT.json KEY=FOLDER ...   (FOLDER holds result.vtu and result.json of `cad step solve`)
For each part: skin, displacement in mm and von Mises stress in MPa at the nodes, both for the load of the study, and the sharp edges."""
import base64
import json
import sys

import meshio
import numpy as np

b64 = lambda a: base64.b64encode(a.tobytes()).decode()
FACES = np.array([[0, 2, 1], [0, 1, 3], [1, 2, 3], [0, 3, 2]])


def skin(tet, xyz):
    f = tet[:, FACES].reshape(-1, 3)
    k = np.sort(f, axis=1)
    _, i, n = np.unique(k, axis=0, return_index=True, return_counts=True)
    f = f[i[n == 1]]
    return f


def edges(f, xyz, deg=35):
    n = np.cross(xyz[f[:, 1]] - xyz[f[:, 0]], xyz[f[:, 2]] - xyz[f[:, 0]])
    n /= np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]
    e = np.sort(f[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1)
    t = np.repeat(np.arange(len(f)), 3)
    o = np.lexsort((e[:, 1], e[:, 0]))
    e, t = e[o], t[o]
    same = (e[1:] == e[:-1]).all(1)
    sharp = same & (np.einsum("ij,ij->i", n[t[1:]], n[t[:-1]]) < np.cos(np.radians(deg)))
    return e[1:][sharp]


out = {}
for a in sys.argv[2:]:
    key, d = a.split("=")
    m, r = meshio.read(d + "/result.vtu"), json.load(open(d + "/result.json"))
    r = r.get("measurements", r)
    u, s = m.point_data["displacement"], m.point_data["von_mises"]
    tet = np.concatenate([c.data[:, :4] for c in m.cells if c.type.startswith("tetra")])
    part = np.concatenate([q for q, c in zip(m.cell_data["part"], m.cells) if c.type.startswith("tetra")]).ravel()
    L = []
    for i, p in enumerate(r["parts"]):
        f = skin(tet[part == i], m.points)
        c = m.points[f].mean(1)                                              # turn the faces outward
        nodes, inv = np.unique(f, return_inverse=True)
        f2 = inv.reshape(-1, 3)
        x = m.points[nodes]
        vol = np.einsum("ij,ij->i", x[f2[:, 0]], np.cross(x[f2[:, 1]], x[f2[:, 2]])).sum()
        if vol < 0:
            f2 = f2[:, ::-1]
        e = edges(f2, x)
        L.append(dict(name=p["name"], v=b64(x.astype("f4")), u=b64(u[nodes].astype("f4")), s=b64(s[nodes].astype("f4")), i=b64(f2.astype("u4")), e=b64(x[e].reshape(-1, 3).astype("f4")), eu=b64(u[nodes][e].reshape(-1, 3).astype("f4"))))
        print(f"{key:12s} {p['name']:6s} {len(nodes):6d} nodes {len(f2):6d} triangles, peak {p['peak_MPa']:.1f} MPa, moves {np.linalg.norm(u[nodes], axis=1).max()*1000:.1f} um")
    out[key] = dict(parts=L)
json.dump(out, open(sys.argv[1], "w"), separators=(",", ":"))
