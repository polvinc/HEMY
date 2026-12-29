"""Drawing helpers and print checks for the printed parts (build123d)."""
import math

import build123d as bd

PETG = 1.27e-3  # g/mm3


def at(shape, x, y, z):
    return bd.Pos(x, y, z) * shape


def block(x0, x1, y0, y1, z0, z1):
    return at(bd.Box(x1 - x0, y1 - y0, z1 - z0), (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)


def cyl(d, x, y, z0, z1):
    return at(bd.Cylinder(d / 2, z1 - z0), x, y, (z0 + z1) / 2)


def cyl_x(d, y, z, x0, x1):
    return at(bd.Rot(0, 90, 0) * bd.Cylinder(d / 2, x1 - x0), (x0 + x1) / 2, y, z)


def cyl_y(d, x, z, y0, y1):
    return at(bd.Rot(90, 0, 0) * bd.Cylinder(d / 2, abs(y1 - y0)), x, (y0 + y1) / 2, z)


def rounded(x0, x1, y0, y1, z0, z1, r):
    sk = at(bd.RectangleRounded(x1 - x0, y1 - y0, r), (x0 + x1) / 2, (y0 + y1) / 2, 0)
    return at(bd.extrude(sk, z1 - z0), 0, 0, z0)


def along_x(sketch, x0, x1, y=0.0, z=0.0):
    """sketch in (y, z), extruded from x0 to x1"""
    return bd.extrude(bd.Plane(origin=(x0, y, z), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sketch, x1 - x0)


def hole_x(d, y, z, x0, x1):
    """Round hole along x with a 45 degree roof, cut flat: prints without support."""
    r = d / 2
    k = r * 2**0.5 / 2
    top = r * 1.12
    half = r * 2**0.5 - top
    roof = bd.Polygon((-k, k), (k, k), (half, top), (-half, top), align=None)
    return along_x(bd.Circle(r) + roof, x0, x1, y, z)


def spaced(text, size, gap):
    """Letters with the same free gap between them, centred: no thin fin of plastic between two letters"""
    letters, x = [], 0.0
    for c in text:
        t = bd.Text(c, font_size=size, font_style=bd.FontStyle.BOLD, align=(bd.Align.MIN, bd.Align.CENTER))
        b = t.bounding_box()
        letters += [bd.Pos(x - b.min.X, 0, 0) * f for f in t.faces()]
        x += b.size.X + gap
    return bd.Sketch() + [bd.Pos(-(x - gap) / 2, 0, 0) * f for f in letters]


def one(shape, label, colour):
    """the single solid of a printed part, with its name"""
    s = shape.solids()
    if len(s) != 1:
        raise ValueError(f"{label}: {len(s)} solids")
    s = s[0]
    s.label, s.color = label, bd.Color(colour)
    return s


def overlap(a, b):
    """volume shared by two shapes, mm3"""
    ba, bb = a.bounding_box(), b.bounding_box()
    if any(getattr(ba.min, k) > getattr(bb.max, k) or getattr(bb.min, k) > getattr(ba.max, k) for k in "XYZ"):
        return 0.0
    c = a & b
    if c is None:
        return 0.0
    return sum(s.volume for s in (c if isinstance(c, (list, tuple)) else [c]))


def thinnest(shape, limit=2.0):
    """Wall thickness: from points on each face a ray goes inward to the next face. Only faces that look the opposite way
    count, so chamfers and corners do not. Returns the smallest value and the places below the limit"""
    import numpy as np

    v, t = shape.tessellate(0.05, 0.3)
    p = np.array([tuple(q) for q in v])[np.array(t)]
    n = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0])
    area = np.linalg.norm(n, axis=1) / 2
    p, n, area = p[area > 1e-4], n[area > 1e-4], area[area > 1e-4]
    n = n / np.linalg.norm(n, axis=1)[:, None]
    e1, e2, p0 = p[:, 1] - p[:, 0], p[:, 2] - p[:, 0], p[:, 0]
    # one point on each facet, three more on the larger ones
    big = area > 1.0
    o = [p.mean(axis=1)] + [np.einsum("j,ijk->ik", np.array(w), p[big]) for w in ((0.8, 0.1, 0.1), (0.1, 0.8, 0.1), (0.1, 0.1, 0.8))]
    o, d = np.concatenate(o), -np.concatenate([n] + 3 * [n[big]])
    best, places = 1e9, []
    ways, group = np.unique(d.round(5), axis=0, return_inverse=True)
    for k in range(len(ways)):  # all rays of one direction together, against all facets that are not parallel to them
        mine = o[group.ravel() == k]
        dk = d[group.ravel() == k][0]
        h = np.cross(dk, e2)
        det = np.einsum("ij,ij->i", e1, h)
        some = np.abs(det) > 1e-9
        f = 1 / det[some]

        def along(m):
            return (mine @ m[some].T - np.einsum("ij,ij->i", p0, m)[some]) * f

        u, v2, r = along(h), along(np.cross(e1, dk)), along(np.cross(e1, e2))
        r[~((u >= -1e-9) & (v2 >= -1e-9) & (u + v2 <= 1 + 1e-9) & (r > 1e-4))] = np.inf
        first = r.argmin(axis=1)
        opposite = n[some][first] @ dk > 0.98
        for q, w, good in zip(mine, r.min(axis=1), opposite):
            if good and np.isfinite(w):
                best = min(best, w)
                if w < limit:
                    places.append((round(float(w), 2), tuple(round(float(c), 1) for c in q)))
    return float(best), sorted(set(places))


def free_width(face):
    """Longest bridge on a flat face that looks down: at each point the shortest way across it, then the largest of these"""
    import numpy as np

    seg = []
    for e in face.edges():
        k = 1 if e.geom_type == bd.GeomType.LINE else 24
        q = [tuple(e @ (i / k))[:2] for i in range(k + 1)]
        seg += list(zip(q[:-1], q[1:]))
    seg = np.array(seg)
    a, d = seg[:, 0], seg[:, 1] - seg[:, 0]
    v, t = face.tessellate(0.05, 0.3)
    p = np.array([tuple(q)[:2] for q in v])[np.array(t)]
    worst = 0.0
    for o in p.mean(axis=1):
        ways = []
        for i in range(12):
            u = np.array((math.cos(i * math.pi / 12), math.sin(i * math.pi / 12)))
            det = u[0] * d[:, 1] - u[1] * d[:, 0]
            ok = np.abs(det) > 1e-9
            w, dd, dt = a[ok] - o, d[ok], det[ok]
            r = (w[:, 0] * dd[:, 1] - w[:, 1] * dd[:, 0]) / dt
            s = (w[:, 0] * u[1] - w[:, 1] * u[0]) / dt
            r = r[(s > -1e-6) & (s < 1 + 1e-6)]
            if (r > 0).any() and (r < 0).any():
                ways.append(r[r > 0].min() - r[r < 0].max())
        worst = max(worst, min(ways, default=0.0))      # none: a point between a round edge and its chord
    return worst


def bridges(shape):
    """Faces that look down above the bed: (longest bridge, place) of the flat ones, and the slopes flatter than 45 degrees"""
    flat, steep = [], []
    for f in shape.faces():
        if f.geom_type != bd.GeomType.PLANE or f.bounding_box().max.Z < 0.01:
            continue
        c = f.center()
        nz = f.normal_at(c).Z
        if nz < -0.999:
            flat.append((round(float(free_width(f)), 1), tuple(round(q, 1) for q in c)))
        elif nz < -0.72:
            steep.append(tuple(round(q, 1) for q in c))
    return sorted(flat, reverse=True), steep
