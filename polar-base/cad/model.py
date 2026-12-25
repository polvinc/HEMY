"""HEMY v2.4 alt/az base: the shape of every part and of the assembly. Every number comes from params.py.

DESIGNED AND CALCULATED ONLY, NEVER BUILT OR TESTED. This base carries a telescope above people and
equipment: a qualified person must check the design before anybody makes or uses it.

Threads are plain holes of the tap-drill diameter (params.TAP). The drawings say which hole gets which thread.
Export all files: see export.py. One part in your own script:

    import model
    part = model.b04()          # a build123d solid

Names: b.. = machined, p.. = printed, ..._hardware = bought parts, simplified.
The frames (fixed, T, S) are explained in params.py. The end switches of the motor kit are in end_switches.py.
"""

import math

import build123d as bd

import params as p

STEEL, SPRING, SLIDE, KNOB, MOTOR, GEAR, PRINT, BELT = (
    "#b4bbc2",
    "#e0963c",
    "#efe6b0",
    "#7f9cc4",
    "#a9b3bd",
    "#8fbf93",
    "#7fabd8",
    "#e6007e",
)
COLOUR = dict(
    B01="#9db4cc",
    B02="#cfd9e3",
    B03E="#a8cfc4",
    B03W="#c3dcb4",
    B04="#d9736a",
    B05="#c9b2dc",
    B06="#d8b25a",
    B07="#e0bd68",
    B08="#d9a441",
)
sin, cos, tan, rad = math.sin, math.cos, math.tan, math.radians


# ============ small helpers
def lab(s, name, colour):
    if isinstance(s, (list, tuple, bd.ShapeList)):
        s = s[0] if len(s) == 1 else bd.Compound(children=list(s))
    s.label, s.color = name, colour
    return s


def cylx(r, x0, x1, y=0.0, z=0.0):
    return bd.Pos((x0 + x1) / 2, y, z) * bd.Rot(0, 90, 0) * bd.Cylinder(r, abs(x1 - x0))


def cylz(r, z0, z1, x=0.0, y=0.0):
    return bd.Pos(x, y, (z0 + z1) / 2) * bd.Cylinder(r, abs(z1 - z0))


def cyly(r, y0, y1, x=0.0, z=0.0):
    return bd.Pos(x, (y0 + y1) / 2, z) * bd.Rot(90, 0, 0) * bd.Cylinder(r, abs(y1 - y0))


def ringx(R, r, x0, x1, y=0.0, z=0.0):
    return cylx(R, x0, x1, y, z) - cylx(r, x0 - 1, x1 + 1, y, z)


def ringz(R, r, z0, z1, x=0.0, y=0.0):
    return cylz(R, z0, z1, x, y) - cylz(r, z0 - 1, z1 + 1, x, y)


def conez(r0, r1, z0, z1, x=0.0, y=0.0):
    return bd.Pos(x, y, (z0 + z1) / 2) * bd.Cone(r0, r1, z1 - z0)


def box(x0, x1, y0, y1, z0, z1):
    return bd.Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * bd.Box(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0))


def hexx(af, x0, x1, y=0.0, z=0.0):
    return bd.Pos(x0, y, z) * bd.extrude(bd.Plane.YZ * bd.RegularPolygon(af / 2, 6, major_radius=False), amount=x1 - x0)


def hexz(af, z0, z1, x=0.0, y=0.0):
    return (
        bd.Pos(x, y, z0)
        * bd.Rot(0, 0, 30)
        * bd.extrude(bd.RegularPolygon(af / 2, 6, major_radius=False), amount=z1 - z0)
    )


def up(f):
    f = f.faces()[0]
    return f if f.normal_at().Z > 0 else -f


def polygon(pts):
    return up(bd.make_face(bd.Polyline(*[(a, b) for a, b in pts], close=True)))


def hull(circles):
    """convex hull of circles (a, b, r): exact tangent lines and true arcs, no short edges. Circles of r <= 0.05 are
    sharp points"""
    C = list(dict.fromkeys(circles))
    N = 7200
    while True:
        sup = [
            max(range(len(C)), key=lambda i: C[i][0] * cos(t) + C[i][1] * sin(t) + C[i][2])
            for t in (2 * math.pi * k / N for k in range(N))
        ]
        # (first step, circle) going round
        seq = [(k, sup[k]) for k in range(N) if sup[k] != sup[k - 1]]
        if not seq:
            a, b, r = C[sup[0]]
            return up(bd.Pos(a, b) * bd.Circle(r))
        A = []
        # exact direction of the common tangent of circles i and j
        for (k, j), (_, i) in zip(seq, seq[-1:] + seq[:-1]):
            dx, dy, dr = C[j][0] - C[i][0], C[j][1] - C[i][1], C[i][2] - C[j][2]
            m, h = math.atan2(dy, dx), math.acos(dr / math.hypot(dx, dy))
            t = 2 * math.pi * k / N
            A.append((min((m + h, m - h), key=lambda v: abs(math.remainder(v - t, 2 * math.pi))), i, j))
        arc = [(A[n][2], A[n][0], A[n][0] + (A[(n + 1) % len(A)][0] - A[n][0]) % (2 * math.pi)) for n in range(len(A))]
        short = [i for i, a, b in arc if C[i][2] > 0.05 and C[i][2] * (b - a) < 0.05]
        if not short:
            break
        C = [q for i, q in enumerate(C) if i != short[0]]
    pt = lambda i, t: (C[i][0] + C[i][2] * cos(t), C[i][1] + C[i][2] * sin(t)) if C[i][2] > 0.05 else C[i][:2]
    E = []
    for n, (i, a, b) in enumerate(arc):
        if C[i][2] > 0.05:
            E.append(bd.ThreePointArc(pt(i, a), pt(i, (a + b) / 2), pt(i, b)))
        j, c, _ = arc[(n + 1) % len(arc)]
        E.append(bd.Line(pt(i, b), pt(j, c)))
    return up(bd.make_face(bd.Wire(E)))


def ext_x(f, x0, x1):
    return bd.Pos(x0, 0, 0) * bd.extrude(bd.Plane.YZ * f, amount=x1 - x0)


def ext_z(f, z0, z1):
    return bd.Pos(0, 0, z0) * bd.extrude(f, amount=z1 - z0)


def arc_face(R, a0, a1, r):
    """arc slot: centre line radius R from angle a0 to a1 (deg), half width r, round ends"""
    P = lambda q, a: (q * cos(rad(a)), q * sin(rad(a)))
    am = (a0 + a1) / 2
    e = lambda a, sg: (P(R, a)[0] - sg * r * sin(rad(a)), P(R, a)[1] + sg * r * cos(rad(a)))
    return up(
        bd.make_face(
            bd.Wire(
                [
                    bd.ThreePointArc(P(R + r, a0), P(R + r, am), P(R + r, a1)),
                    bd.ThreePointArc(P(R + r, a1), e(a1, 1), P(R - r, a1)),
                    bd.ThreePointArc(P(R - r, a1), P(R - r, am), P(R - r, a0)),
                    bd.ThreePointArc(P(R - r, a0), e(a0, -1), P(R + r, a0)),
                ]
            )
        )
    )


def arc_z(R, a0, a1, r, z0, z1):
    return ext_z(arc_face(R, a0, a1, r), z0, z1)


def arc_x(R, a0, a1, r, x0, x1):
    return ext_x(arc_face(R, a0, a1, r), x0, x1)


# a cutter with round corners
def pocket_x(y0, y1, z0, z1, x0, x1, r=p.R_POCKET):
    return ext_x(up(bd.Pos((y0 + y1) / 2, (z0 + z1) / 2) * bd.RectangleRounded(y1 - y0, z1 - z0, r)), x0, x1)


# slot face: half width r, +-t along the direction deg
def slot(a, b, r, t, deg):
    return hull([(a + k * t * cos(rad(deg)), b + k * t * sin(rad(deg)), r) for k in (-1, 1)])


def mir(s):
    return bd.mirror(s, about=bd.Plane.YZ)


def polz(R, a):
    return R * cos(rad(a)), R * sin(rad(a))


def solid(s):
    q = s.solids()
    assert len(q) == 1, f"{len(q)} solids"
    return q[0]


AX = dict(X=bd.Axis.X, Y=bd.Axis.Y, Z=bd.Axis.Z)


def inside_corners(s, axis, blunt=False):
    """sharp inside edges parallel to an axis: those that a milling cutter with this axis cannot make. blunt = only
    the wide ones, over 120 deg"""
    out = []
    for e in s.edges().filter_by(AX[axis]):
        if e.geom_type != bd.GeomType.LINE or e.length < 0.3:
            continue
        fs = [f for f in s.faces() if any(e.is_same(g) for g in f.edges())]
        if len(fs) != 2:
            continue
        m = e.position_at(0.5)
        n0, n1 = fs[0].normal_at(m), fs[1].normal_at(m)
        if n0.dot(n1) > (0.93 if blunt else 0.97) or blunt and n0.dot(n1) < 0.5:
            continue
        if s.is_inside(m + (n0 - n1) * 0.02) and s.is_inside(m + (n1 - n0) * 0.02):
            out.append(e)
    return out


def round_inside(s, axis, r, name="", blunt=False):
    """fillet all of them; an edge that refuses r gets a smaller radius, and is reported"""
    s = solid(s)
    n = 0
    for _ in range(40):
        es = inside_corners(s, axis, blunt)
        if not es:
            break
        for q in (r, r * 0.66, r * 0.33, 0.5):
            try:
                s = solid(s.fillet(q, [es[0]]))
                n += 1
                break
            except Exception:
                q = 0
        if q != r:
            print(
                "NOTE",
                name,
                "inside corner",
                axis,
                "R",
                q,
                "at",
                [round(c, 1) for c in es[0].position_at(0.5)],
                "" if q else "refused",
            )
        if not q:
            break
    return s


def break_edges(s, pick, c=p.CHAMFER, name=""):
    """chamfer the outer outline of the faces chosen by pick"""
    s = solid(s)
    for i in range(len([f for f in s.faces() if pick(f)])):
        f = sorted([f for f in s.faces() if pick(f)], key=lambda f: -f.area)[i : i + 1]
        if not f:
            break
        try:
            s = solid(s.chamfer(c, None, f[0].outer_wire().edges()))
        # some edge refuses: take the others, the longest first
        except Exception:
            good = []
            n = 0
            for e in sorted(f[0].outer_wire().edges(), key=lambda e: -e.length):
                try:
                    solid(s.chamfer(c, None, good + [e]))
                    good.append(e)
                except Exception:
                    n += 1
            if good:
                s = solid(s.chamfer(c, None, good))
            print("NOTE", name, "outline chamfer:", n, "short edges left sharp")
    return s


def flat(axis, at, area=0):
    return lambda f: (
        f.geom_type == bd.GeomType.PLANE
        and abs(abs(getattr(f.normal_at(), axis)) - 1) < 1e-6
        and abs(getattr(f.center(), axis) - at) < 1e-3
        and f.area > area
    )


def slot2(at, d, w, way):
    """slot as two circles: centre `at`, moves by way[0]..way[1] along direction d; w = width"""
    return hull([(at[0] + d[0] * q, at[1] + d[1] * q, w / 2) for q in way])


def grip(r, n, depth, at=(0, 0), wide=0.62):
    """outline of a hand wheel: n round finger grooves, `depth` deep, cut into the circle r; `wide` = share of the
    pitch"""
    c = math.pi * r / n * wide
    R = (c * c + depth * depth) / (2 * depth)
    q = bd.Circle(r)
    for i in range(n):
        a = 2 * math.pi * i / n
        q = q - bd.Pos((r - depth + R) * cos(a), (r - depth + R) * sin(a)) * bd.Circle(R)
    return up(bd.Pos(*at) * q)


Z0, Z1 = p.Z_AZ0, p.Z_AZ1
YA, ZA = p.Y_AZ, p.Z_AZ
P, B = (p.Y_P, p.Z_P), (p.Y_B, p.Z_B)
T = p.TAP
V = p.V_NUT


# ============ B01 tripod plate (fixed on the tripod)
def way(z_top, r_at, grow=0.0):
    """half width of the V-way at height z"""
    return V["r_out"] - (V["z_out"] - z_top) / tan(rad(p.V_ANGLE)) + grow


def b01():
    """disc with a wide tongue to the south, four arc slots, V-way for B08"""
    xn, t = p.X_NUT, p.T_B01
    s = (cylz(p.R_DISC, 0, t) + ext_z(polygon(p.TONGUE_PTS), 0, t)) - box(-80, 80, p.Y_N1, 90, -1, 20)
    # north corners: flange plane at 20 deg
    for sg in (1, -1):
        s -= bd.Rot(0, 0, -sg * p.AZ_STOP) * box(-60, 60, p.CORNER, 90, -1, 20)
    s = round_inside(s, "Z", 6.0, "B01")
    for a in p.A_SPRING:
        # the slot: its ends are the azimuth stops
        s -= arc_z(p.R_SPRING, a - p.AZ_SLOT, a + p.AZ_SLOT, p.W_AZSLOT / 2, -1, 20)
        # pocket for springs and washers, from below
        s -= arc_z(p.R_SPRING, a - p.AZ_POCKET, a + p.AZ_POCKET, p.W_SPOCK / 2, -1, p.D_SPOCK)
    # ring groove of the bearing 6804 round the centre post
    s -= cylz(p.POST[1] / 2, t - p.POST[2], 20) - cylz(p.POST[0] / 2, 0, 30)
    # V-way of the azimuth cross nut, open to the south; through slot; pocket for its spring screw
    w1, wf = way(t, 0), V["r_floor"]
    zf = t - (w1 - wf) * tan(rad(p.V_ANGLE))
    yn = V["north"]
    pr = bd.Plane.XZ * polygon(
        [
            (xn - w1 - 2, t + 2 * tan(rad(p.V_ANGLE))),
            (xn + w1 + 2, t + 2 * tan(rad(p.V_ANGLE))),
            (xn + wf, zf),
            (xn - wf, zf),
        ]
    )
    s -= bd.Pos(0, yn - w1, 0) * bd.extrude(pr, amount=80) + conez(
        wf, w1 + 2, zf, t + 2 * tan(rad(p.V_ANGLE)), xn, yn - w1
    )
    ym = (p.az_nut(p.AZ_RANGE)[1] + p.az_nut(-p.AZ_RANGE)[1]) / 2
    s -= ext_z(hull([(xn, ym - 1.2, V["slot"] / 2), (xn, ym + 1.2, V["slot"] / 2)]), -1, 20) + ext_z(
        hull([(xn, ym - 0.8, p.V_POCKET[0] / 2), (xn, ym + 0.8, p.V_POCKET[0] / 2)]), -1, p.V_POCKET[1]
    )
    s -= cylz(T["3/8-16"] / 2, -1, 20)
    for a in p.A_M6:
        s -= cylz(T["M6"] / 2, -1, 20, *polz(p.R_M6, a))
    for a in p.A_EQ:
        s -= cylz(T["M6"] / 2, -1, 20, *polz(p.R_EQ, a))
    s = break_edges(s, flat("Z", 0, 3000), name="B01")
    s = break_edges(s, flat("Z", t, 3000), name="B01")
    return lab(s, "B01_tripod_plate", COLOUR["B01"])


# ============ B08 azimuth cross nut (turned: cone, collar, neck; two cross threads). Slit and pinch screw: at
# home, or by the shop
def b08(slit=True):
    """slit = False: the plain turned part. True: with the slit and the pinch screw holes, as it is used"""
    x, y = p.X_NUT, YA
    ro, ri = V["r_out"], V["r_in"]
    z1 = V["z_out"]
    z0 = z1 - (ro - ri) * tan(rad(p.V_ANGLE))
    zs, zc, zm, zt = p.NUT_Z
    s = conez(ri, ro, z0, z1, x, y) + cylz(ro, z1, zs, x, y) + cylz(p.NUT_R, zs - 0.01, zt, x, y)
    s -= cylx(T["M6"] / 2, x - 20, x + 20, y, ZA) + cylz(T["M6"] / 2, 0, p.NUT_AXIAL, x, y)
    if slit:
        # slit, closed by the pinch screw M3
        s -= box(x - 20, x + 20, y - p.NUT_SLIT / 2, y + p.NUT_SLIT / 2, zc, 60)
        # Ø3.4 and a flat for the screw head on the south side (milled or filed, 1 deep), M3 on the north side
        s -= (
            cyly(1.7, y - 20, y, x, zm)
            + cyly(T["M3"] / 2, y, y + 20, x, zm)
            + box(x - 9, x + 9, y - 20, y - p.NUT_R + 1.0, zm - 3.2, 60)
        )
    return lab(s, "B08_azimuth_cross_nut", COLOUR["B08"])


# ============ B02 azimuth plate (turns in azimuth). It goes under both cheeks to the south; the west tongue
# carries the azimuth screw
def b02():
    """disc with a foot strip under each cheek; groove for the azimuth screw in the west tongue"""
    X = p.X_OUT
    (xe, ye), (xw, yw) = p.TONGUE_E, p.TONGUE_W
    xi = p.X_CHEEK
    s = (cylz(p.R_DISC, Z0, Z1) + box(-X, X, -44, 42, Z0, Z1)) & box(-X, X, p.Y_S2, p.Y_N2, 0, 40)
    s += ext_z(polygon([(xi - 1, -40), (xi - 1, ye), (xe, ye), (xe, -40)]), Z0, Z1) + ext_z(
        polygon([(-xi, -40), (-xi, yw), (xw, yw), (xw, -12)]), Z0, Z1
    )
    # root of the west tongue, up to the azimuth wheel
    s += ext_z(
        polygon([(-xi - 1, -40), (-xi - 1, p.GUSSET[1]), (p.GUSSET[0], p.GUSSET[1]), (p.GUSSET[0] + 14, -50)]), Z0, Z1
    )
    s = solid(s)
    s = round_inside(s, "Z", p.R_B02, "B02")
    s -= cylz(16, 0, 40)
    # groove from above for the azimuth screw and its bush; both thrust bearings press on the sides of the tongue
    s -= box(-80, -30, YA - p.D_AZBUSH / 2, YA + p.D_AZBUSH / 2, ZA - p.D_AZBUSH / 2, 40)
    for a in p.A_SPRING:
        s -= cylz(T["M6"] / 2, 0, 40, *polz(p.R_SPRING, a))
    for sx in (1, -1):
        for y in p.FEET_E if sx > 0 else p.FEET_W:
            s -= cylz(3.3, 0, 40, sx * p.X_FOOT, y) + cylz(5.5, 0, Z0 + 7.2, sx * p.X_FOOT, y)
    s -= cylz(T["M5"] / 2, 0, 40, *p.CLIP)
    s = break_edges(s, flat("Z", Z1, 3000), name="B02")
    s = break_edges(s, flat("Z", Z0, 3000), name="B02")
    return lab(s, "B02_azimuth_plate", COLOUR["B02"])


# ============ B03 cheeks
def brake_ends():
    """angles of the brake screw round the pivot at the two stops, measured in the (Y, Z) plane from +Y, and the 0.25
    mm that the slot is longer"""
    return (
        180 - p.brake_world(p.LAT_STOP[0]),
        180 - p.brake_world(p.LAT_STOP[1]),
        math.degrees((p.BR_SLOT - p.BR_D) / 2 / p.R_BRAKE),
    )


def cheek_outline(east):
    foot = lambda y: (y - 0.3 if y > 0 else y + 0.3, Z1 + 0.8, 0.8)
    f = hull([(*P, p.R_CHEEK), foot(-43.5), foot(41.5), (-43, 43, 1)]) + hull(
        [(*B, p.EAR_R), (*P, 14), (-24, p.Z_P - 19, 2)]
    )
    if east:
        a0, a1, _ = brake_ends()
        R, r = p.R_BRAKE, p.BR_LUG
        q = lambda a: (P[0] + R * cos(rad(a)), P[1] + R * sin(rad(a)))
        f = (
            f
            + bd.Pos(*P) * arc_face(R, a0, a1, r)
            + hull([(*q(a0), r), (*q(a1), r), (*P, p.R_CHEEK)])
            + hull([(*q(a1), r), (-34, 48, 5), (*P, 14)])
        )
        # nothing above the flange plane outside R 57
        n0, u0, n1, u1 = p.HORN_CUT
        f = f - polygon([p.tilt(p.LAT_STOP[1], n, u) for n, u in ((-30, u0), (n0, u0), (n1, u1), (n1, 60), (-30, 60))])
        # the arm stands on B02 as far south as the altitude wheel allows
        ye = p.TONGUE_E[1]
        f = (
            f
            + hull([foot(ye + 0.5), foot(-42), (ye + 1, 61, 1), (-42, 60, 1)])
            + hull([(*B, p.EAR_R), (B[0] + 5, B[1] + 3, 9.5), (P[0], P[1] + 1, 17)])
            + polygon([(-48, 29), (-48, 58), (-30, 58), (-30, 29)])
        )
    else:
        # no ear: arm and foot are one plate that stands on B02 to its south end. The azimuth screw lies in a groove
        # of B02 under it
        ye = p.TONGUE_W[1]
        f = f + hull([foot(ye + 0.5), (ye + 1, 41, 1), (*B, p.EAR_R), (-30, 52, 1), (-30, Z1 + 0.5, 0.5)])
    return f


def az_hole(q):
    return YM + q[0], ZM + q[1]


def cheek(east):
    """both cheeks are drawn on the east side; the west one is mirrored at the end"""
    x0, x1 = p.X_CHEEK, p.X_OUT
    yc, zs, xc = p.Y_CLAMP, p.Z_P + p.H_SEAT, p.X_CLAMP
    bd_ = p.REC_OUT[1]
    s = round_inside(ext_x(cheek_outline(east), x0, x1), "X", 5.0, "B03")
    s = break_edges(s, flat("X", x1, 500), name="B03")
    s = break_edges(s, flat("X", x0, 500), name="B03")
    s -= cylx(p.REC_OUT[0] / 2, x1 - bd_, x1 + 5, *P) + cylx(p.D_BUSH / 2, 30, 70, *P)
    if east:
        a0, a1, dl = brake_ends()
        at = bd.Pos(0, *P)
        # arc slot of the brake: its ends are the altitude stops
        s -= at * arc_x(p.R_BRAKE, a0 + dl, a1 - dl, p.BR_SLOT / 2, 30, 70)
        s -= at * arc_x(p.R_BRAKE, a0 + dl, a1 - dl, p.BR_BAND / 2, x1 - bd_, 70)
        # the horn is thin: no sharp crest beside the recesses
        for y0, y1, z0 in p.BR_CUT:
            s -= pocket_x(y0, y1, z0, 120, x1 - bd_, x1 + 5)
        s -= at * arc_x(p.R_BRAKE, a0 + dl, a1 - dl, p.BR_BAND / 2, 30, x0 + p.REC_IN[1])
        for y0, y1, z0 in p.BR_CUT:
            s -= pocket_x(y0, y1, z0, 120, 30, x0 + p.REC_IN[1])
    # sliding seat of the azimuth motor, cut from the start
    else:
        w, d, (ky, kz) = p.GROOVE_AZ
        k = (YM + ky, ZM + kz, w / 2)
        Y = (1, 0)
        s = (
            s
            - ext_x(slot2((YM, ZM), Y, p.D_BOSS, p.SL_AZ), x0 - 1, x0 + p.BOSS_DEEP)
            - ext_x(slot2((YM, ZM), Y, p.W_PASS, p.SL_AZ), x0 - 1, x1 + 1)
        )
        # way of the small pulley from above
        s = (
            s
            - ext_x(hull([(YM, ZM, w / 2), k]), x0 - 1, x0 + d)
            - ext_x(hull([k, (YM + ky, 110, w / 2)]), x0 - 1, x0 + d)
        )
        for q in p.MS_AZ:
            s = (
                s
                - ext_x(slot2(az_hole(q), Y, p.SLOT_M3, p.SL_AZ), x0 - 1, x1 + 1)
                - ext_x(slot2(az_hole(q), Y, p.HEAD_M3, p.SL_AZ), x1 - p.SEAT_AZ, x1 + 1)
            )
    s -= cylx(p.REC_IN[0] / 2, x0 - 5, x0 + p.REC_IN[1], *P)
    # slit of the pivot bore
    s -= box(30, 70, P[0] + 5, 60, P[1] - 1.5, P[1] + 1.5)
    # bush clamp M4 x 16
    s -= (
        cylz(T["M4"] / 2, P[1] - 15, P[1], xc, yc)
        + cylz(2.25, P[1], 90, xc, yc)
        + box(30, 70, yc - p.W_SEAT / 2, 60, zs, 110)
    )
    # upper jaw without the thin rest of the recess rims
    s -= box(x1 - bd_, x1 + 5, yc - p.W_SEAT / 2, 60, P[1], 110) + box(
        30, x0 + p.REC_IN[1], yc - p.W_SEAT / 2, 60, P[1], 110
    )
    s -= cylx(T["M8"] / 2, 30, 70, *B)
    for y in p.FEET_E if east else p.FEET_W:
        s -= cylz(T["M6"] / 2, Z1 - 1, Z1 + p.D_FOOT_HOLE, p.X_FOOT, y)
    if not east:
        # relief above the bush of the azimuth screw
        s -= box(30, 70, YA - 4.1, YA + 4.1, 0, Z1 + 0.6)
        # the thrust bearings touch B02 only
        r, d = p.RELIEF
        s -= cylx(r, x0 - 1, x0 + d, YA, ZA) + cylx(r, x1 - d, x1 + 1, YA, ZA)
        # cover P05
        for y, z in p.COVER_AZ:
            s -= cylx(T["M3"] / 2, x1 - 8, x1 + 1, y, z)
    return lab(
        s if east else mir(s), "B03E_cheek_east" if east else "B03W_cheek_west", COLOUR["B03E" if east else "B03W"]
    )


# ============ B04 cradle. Frame T -> local (x, y = -n, z = u)
def place(lat):
    """puts a part of frame T at its place for this latitude"""
    return bd.Pos(0, p.Y_P, p.Z_P) * bd.Rot(-(90 - lat), 0, 0)


def rims():
    """places of the three centring pins (x, local y)"""
    return [(-polz(p.PIN_R, a)[1], polz(p.PIN_R, a)[0] - p.S_RA) for a in p.PIN_A]


def b04():
    """one block: plate, two walls, fork for joint A"""
    H, u0 = p.H_FL, p.H_FL - p.T_PLATE
    X, xi = p.X_CRADLE, p.X_CRADLE - p.T_WALL
    n0, n1 = p.N_PLATE
    xf, nf, uf, nr = p.FORK
    sx0, sx1, sn = p.FORK_SLOT
    bn, bu = p.BR_NU
    s = box(-X, X, -n1, -n0, u0, H)
    # the two walls
    for sg in (1, -1):
        n, u = p.WALL_S[sg]
        c = [(0, 0, p.R_WALL), (-n + 0.01, u + 0.01, 0.01), (-n + 0.01, H - 0.01, 0.01), (9.99, H - 3, 0.01)] + (
            [(-bn, bu, p.BR_BOSS)] if sg > 0 else []
        )
        w = ext_x(hull(c), xi, X) & box(-99, 99, -99, 99, -99, H)
        s += w if sg > 0 else mir(w)
    for a, b, u in p.FLOOR:
        s += box(-xi, xi, -b, -a, u, u0)
    s += box(xf, X, -nf, -nr, uf, H) + box(xf, X, -nr, -n1 + 1, u0, H)
    # slot for the altitude screw
    s = s - box(sx0, sx1, -nf - 1, -sn, -50, 50)
    s = break_edges(s, flat("Z", H, 1000), name="B04")
    s = round_inside(s, "Z", p.R_CRADLE, "B04")
    s = round_inside(s, "X", p.R_POCKET, "B04", blunt=True)
    s -= cylx(p.D_A / 2, xf - 1, X + 1, -p.A_N, p.A_U)
    for x in p.GRUB_X:
        s -= cylz(T["M4"] / 2, p.A_U, H + 1, x, -p.A_N)
    for x, y in p.M5_FL:
        s -= cylz(2.75, u0 - 15, H + 1, x, y - p.S_RA)
    # one common pocket for three heads
    for sg in (1, -1):
        s -= ext_z(hull([(x, y - p.S_RA, p.D_HEAD / 2) for x, y in p.M5_FL if y * sg > 0]), u0 - 20, p.U_HEAD)
    for sg in (1, -1):
        s -= cylx(T["M12"] / 2, sg * (xi - 5), sg * (X + 1)) + cylx(
            p.D_SHOULDER / 2 + 0.02, sg * (X - p.SEAT), sg * (X + 1)
        )
    # arc brake
    s -= cylx(T["M10"] / 2, xi - 4, X + 1, -bn, bu) + cylx(p.BR_D / 2 + 0.02, X - p.SEAT, X + 1, -bn, bu)
    for x, y in rims():
        s -= cylz(p.D_PIN_HOLE / 2, H - p.PIN_DEEP, H + 1, x, y)
    return lab(s, "B04_cradle", COLOUR["B04"])


# ============ strut: B05 yoke, B06 hub, B07 cross pin
XS, XM, VM, H = p.X_S, p.X_M, p.V_M, p.HUB


def Tstrut(lat):
    """puts a part of frame S (local y = v, z = w) at its place for this latitude"""
    return bd.Pos(0, p.Y_B, p.Z_B) * bd.Rot(-p.lean(lat), 0, 0)


def b05():
    """flat bar with the seat of the altitude motor"""
    t, X = p.YOKE_T / 2, p.YOKE_X
    v0, v1 = p.YOKE_V
    c = p.YOKE_CUT
    s = ext_z(polygon([(-X + c, v0), (X - c, v0), (X, v0 + c), (X, v1), (-X, v1), (-X, v0 + c)]), -t, t) - cylz(
        H["d_j"] / 2, -20, 20, XS, 0
    )
    s = break_edges(s, flat("Z", t, 500), name="B05")
    s = break_edges(s, flat("Z", -t, 500), name="B05")
    # sliding seat of the altitude motor: way of its boss and of the small pulley
    s -= ext_z(slot2((XM, VM), (1, 0), p.D_BOSS, p.SL_ALT), -20, 20)
    for (a, b), d in zip(p.MS_ALT, p.SEAT_ALT):
        s -= ext_z(slot2((XM + a, VM + b), (1, 0), p.SLOT_M3, p.SL_ALT), -20, 20)
        # counterbore: the short north screw sits in the yoke
        if d:
            s -= ext_z(slot2((XM + a, VM + b), (1, 0), p.HEAD_M3, p.SL_ALT), -20, -t + d)
    # cover P06
    for a, b in p.COVER_ALT:
        s -= cylz(T["M3"] / 2, -20, -t + 9, XM + a, VM + b)
    # cone seats of joint B
    for sx in (1, -1):
        s -= bd.Pos(sx * (X - 1.34), 0, 0) * bd.Rot(0, sx * 90, 0) * bd.Cone(1.3, 4.02, 2.72)
    return lab(s, "B05_yoke", COLOUR["B05"])


def b06(slits=True):
    """slits = False: the plain turned brass part. True: with the two crossed saw cuts (made at home, or by the
    shop), as it is used"""
    f0, f1 = H["fl"]
    r = H["d_j"] / 2
    q0, q1 = H["m12"]
    zs, ws = H["slit"]
    s = (
        cylz(r, f1, q1, XS, 0)
        + cylz(H["d_top"] / 2, q1, H["top"], XS, 0)
        + cylz(H["d_fl"] / 2, f0, f1, XS, 0)
        + cylz(H["d_seat"] / 2, H["bot"], f0, XS, 0)
    )
    s = solid(s)
    s = solid(
        s.chamfer(
            0.5,
            None,
            [
                e
                for e in s.edges()
                if e.geom_type == bd.GeomType.CIRCLE
                and min(abs(e.center().Z - q) for q in (H["bot"], H["top"], f0, f1)) < 1e-3
                and e.radius > 4.9
                and not (abs(e.center().Z - f1) < 1e-3 and e.radius < 7)
                and not (abs(e.center().Z - f0) < 1e-3 and e.radius < 9)
            ],
        )
    )
    s -= cylz(T["M6"] / 2, H["thr0"] - 1, 40, XS, 0) + cylz(H["bore"] / 2, -50, H["thr0"], XS, 0)
    # four fingers, closed on the screw by the clamp collar
    if slits:
        s -= box(XS - 9, XS + 9, -ws / 2, ws / 2, zs, 40) + box(XS - ws / 2, XS + ws / 2, -9, 9, zs, 40)
    return lab(s, "B06_hub", COLOUR["B06"])


def b07():
    """turned bar, M6 straight through, round flat seat for the screw head"""
    x0, x1 = p.FORK[0] + 0.5, p.X_CRADLE - 0.5
    s = solid(cylx(p.D_A / 2 - 0.01, x0, x1))
    s = solid(s.chamfer(0.5, None, s.edges().filter_by(bd.GeomType.CIRCLE)))
    # M6 right through; flat seat of the screw head
    s -= cylz(T["M6"] / 2, -20, 20, XS, 0) + cylz(6.0, p.W_HEAD, 20, XS, 0)
    return lab(s, "B07_cross_pin_A", COLOUR["B07"])


def cross_pin(lat):
    """B07 keeps the direction of the screw, not of the cradle"""
    s = bd.Pos(0, *p.tilt(lat, p.A_N, p.A_U)) * bd.Rot(-p.lean(lat), 0, 0) * b07()
    return lab(s, "B07_cross_pin_A", COLOUR["B07"])


# ============ bought parts (simplified). Screws are drawn at the tap-drill size where they sit in a thread
# printed ring that centres a spring or a washer
def ring12(r, R, z0, z1, x, y, n):
    return lab(ringz(R, r, z0, z1, x, y), "P12_centring_ring_" + n, PRINT)


def film():
    s = (cylz(p.R_FILM[1], p.T_B01, Z0) & box(-p.X_OUT + 0.5, p.X_OUT - 0.5, p.Y_S2 + 0.5, p.Y_N2 - 0.5, 0, 40)) - cylz(
        p.R_FILM[0], 0, 30
    )
    for a in p.A_SPRING:
        s -= cylz(3.5, 0, 30, *polz(p.R_SPRING, a))
    for sx in (1, -1):
        for y in p.FEET_E if sx > 0 else p.FEET_W:
            s -= cylz(5.7, 0, 40, sx * p.X_FOOT, y)
    return lab(max(s.solids(), key=lambda q: q.volume), "H03_PTFE_sheet", "#f3f3ee")


def ring_hardware():
    out = [lab(ringz(16, 10, p.T_B01 - 3.8, p.T_B01 + 3.2), "H02_bearing_6804", SPRING)]
    t = p.D_SPOCK
    h = 2 * 1.25 - p.shorten("ring, each of 4")
    for i, a in enumerate(p.A_SPRING):
        x, y = polz(p.R_SPRING, a)
        a0 = t - p.RING_PILE - h
        out += [
            lab(
                cylz(2.95, a0, Z0, x, y) + cylz(2.45, Z0 - 0.01, a0 + 20, x, y) + cylz(5, a0 - 4, a0, x, y),
                f"H22_ring_screw_M6x20_low_{i}",
                STEEL,
            ),
            lab(ringz(8, 4.1, a0, t - p.RING_PILE, x, y), f"H05_ring_springs_{i}", SPRING),
            lab(ringz(6, 3.2, t - p.RING_PILE, t - p.RING_PILE + 1.6, x, y), f"H12_ring_washer_{i}", STEEL),
            lab(ringz(8, 4.2, t - 2.6, t - 1.0, x, y), f"H12_ring_washer_M8_{i}", STEEL),
            lab(ringz(p.RING_WASHER[1] / 2, p.RING_WASHER[0] / 2, t - 1.0, t, x, y), f"H04_ring_slide_flange_{i}", SLIDE),
            ring12(3.05, 3.95, t - 2.6, t - 0.6, x, y, f"slide_{i}"),
            ring12(3.05, 4.05, a0, a0 + 1.7, x, y, f"ring_{i}"),
        ]
    return out


def nut_hardware():
    """spring screw that pulls the azimuth cross nut into its V-way, and the pinch screw"""
    x, y, t = p.X_NUT, YA, p.V_POCKET[1]
    h = 2 * 1.25 - p.shorten("azimuth cross nut")
    a0 = t - 1.6 - h
    zc = V["z_out"] - (V["r_out"] - V["r_in"]) * tan(rad(p.V_ANGLE))
    b = p.NUT_R - 1.0
    zm = p.NUT_Z[2]
    return [
        lab(
            cylz(2.95, a0, zc, x, y) + cylz(2.45, zc - 0.01, a0 + 12, x, y) + cylz(5, a0 - 4, a0, x, y),
            "H22_nut_screw_M6x12_low",
            STEEL,
        ),
        lab(ringz(8, 4.1, a0, a0 + h, x, y), "H05_nut_springs", SPRING),
        lab(ringz(9, 3.2, t - 1.6, t, x, y), "H12_nut_washer_18", STEEL),
        ring12(3.05, 4.05, a0, a0 + 1.7, x, y, "nut"),
        lab(
            cyly(1.45, y - b, y, x, zm) + cyly(1.2, y - 0.01, y - b + 10, x, zm) + cyly(2.75, y - b - 3, y - b, x, zm),
            "H23_nut_pinch_M3x10",
            STEEL,
        ),
    ]


def side_hardware():
    x0, xs, xo, xh = p.X_CRADLE, p.X_CRADLE - p.SEAT, p.X_OUT - p.REC_OUT[1], p.X_HEAD
    yc, zs, xc = p.Y_CLAMP, p.Z_P + p.H_SEAT, p.X_CLAMP
    ri, ro, tw = p.WASHER[0] / 2, p.WASHER[1] / 2, p.WASHER[2]
    xm = (p.X_CHEEK + p.REC_IN[1] + xo) / 2
    xt = xh + p.PIV_CAP[1]
    e = [
        (ringx(8.98, 8.02, xm - p.L_BUSH / 2, xm + p.L_BUSH / 2, *P), "H14_bush_16x18x10", SLIDE),
        (ringx(ro, ri, x0, x0 + tw, *P), "H04_pivot_washer_in", SLIDE),
        (ringx(ro, ri, xo, xo + tw, *P), "H04_pivot_washer_out", SLIDE),
        (ringx(p.PIV_WASHER[1] / 2, p.PIV_WASHER[0] / 2, xo + tw, xo + tw + 3, *P), "H12_washer_M18", STEEL),
        (ringx(9.4, 8.1, xo + tw, xo + tw + 2.8, *P), "P12_centring_ring_pivot", PRINT),
        (ringx(11, 8.02, xh - 1, xh, *P), "H13_support_shim", STEEL),
        (ringx(15.75, 8.15, xo + tw + 3, xh - 1, *P), "H08_pivot_springs", SPRING),
        (ringx(7.98, 6.02, xs, xh, *P), "H11_ring_IR12x16x20", STEEL),
        (ringx(p.PIV_CAP[0] / 2, 6.5, xh, xt, *P), "H12_washer_M12_pivot", STEEL),
        (
            cylx(5.95, xs, xt, *P)
            + cylx(5.05, xt - p.PIV_SCREW[0], xs + 0.01, *P)
            + cylx(p.PIV_SCREW[1] / 2, xt, xt + p.PIV_SCREW[2], *P),
            "H11_pivot_screw_M12x35_low",
            STEEL,
        ),
        (
            cylx(3.35, 39.5, 55.3, *B) + cylx(3.95, 55.3, 61.6, *B) + cylx(1.2, 36.6, 39.6, *B),
            "H15_cone_screw_M8x25",
            STEEL,
        ),
        (hexx(13, p.X_OUT, p.X_OUT + 4, *B) - cylx(4, 40, 70, *B), "H15_nut_M8", STEEL),
        (
            cylz(1.6, zs - p.L_CLAMP, P[1] - 1.5, xc, yc)
            + cylz(1.95, P[1] - 1.51, zs, xc, yc)
            + cylz(3.5, zs, zs + 4, xc, yc),
            "H23_bush_clamp_M4x16",
            STEEL,
        ),
    ]
    out = []
    for s, n, c in e:
        out += [lab(s, n + "_E", c), lab(mir(s), n + "_W", c)]
    for sx in (1, -1):
        for i, y in enumerate(p.FEET_E if sx > 0 else p.FEET_W):
            out.append(
                lab(
                    cylz(2.95, Z0 + 7.2, Z1, sx * p.X_FOOT, y)
                    + cylz(2.45, Z1 - 0.01, Z0 + 7.2 + p.L_FOOT, sx * p.X_FOOT, y)
                    + cylz(5, Z0 + 1.2, Z0 + 7.2, sx * p.X_FOOT, y),
                    f"H22_foot_M6x16_{'E' if sx > 0 else 'W'}{i}",
                    STEEL,
                )
            )
    return out


def tilt_hardware(heavy=True):
    """parts that turn with the cradle, frame T"""
    h = p.H_FL
    xs, xo, xh = p.X_CRADLE - p.SEAT, p.X_OUT - p.REC_OUT[1], p.X_HEAD
    n, u = p.BR_NU
    at = (-n, u)
    r, R, tw = p.BR_WASHER[0] / 2, p.BR_WASHER[1] / 2, p.BR_WASHER[2]
    g = p.BR_SHIM if heavy else 0
    out = [
        lab(
            cylx(p.BR_D / 2 - 0.02, xs, xh, *at)
            + cylx(T["M10"] / 2 - 0.05, xs - p.BR_THREAD, xs + 0.01, *at)
            + cylx(p.BR_HEAD[0] / 2, xh, xh + p.BR_HEAD[1], *at),
            "H11_brake_screw_12x20",
            STEEL,
        ),
        lab(ringx(R, r, p.X_CRADLE, p.X_CRADLE + tw, *at), "H04_brake_washer_in", SLIDE),
        lab(ringx(R, r, xo, xo + tw, *at), "H04_brake_washer_out", SLIDE),
        lab(ringx(12, 6.5, xo + tw, xo + tw + 2.5, *at), "H12_washer_M12", STEEL),
        lab(ringx(9, 6.05, xo + tw + 2.5, xo + tw + 3 + g, *at), "H13_brake_shims", "#c05a9a"),
        lab(ringx(12.5, 6.1, xo + tw + 3 + g, xh, *at), "H07_brake_springs", SPRING),
    ]
    for i, (x, y) in enumerate(p.M5_FL):
        out.append(
            lab(
                cylz(4.25, p.U_HEAD - 5, p.U_HEAD, x, y - p.S_RA) + cylz(2.05, p.U_HEAD - 0.01, h + 6.5, x, y - p.S_RA),
                f"H23_flange_screw_M5x16_{i}",
                STEEL,
            )
        )
    for i, (x, y) in enumerate(rims()):
        out.append(lab(cylz(2, h - p.PIN_DEEP, h - p.PIN_DEEP + 8, x, y), f"H20_rim_pin_{i}", STEEL))
    for i, x in enumerate(p.GRUB_X):
        out.append(
            lab(cylz(1.6, p.A_U + 7.02, p.A_U + 13.0, x, -p.A_N), f"H21_set_screw_M4x6_brass_tip_{i}", COLOUR["B07"])
        )
    return out


def strut_hardware(L):
    cz = lambda r, a, b: cylz(r, a, b, XS, 0)
    rg = lambda R, r, a, b: ringz(R, r, a, b, XS, 0)
    k0, k1 = p.W_KM1
    c0, c1 = p.W_COLLAR
    hd = p.W_HEAD
    # head of the M3 screw: inside Ø26.3 when it turns
    col = (
        rg(p.D_COLLAR / 2, H["d_top"] / 2 + 0.02, c0, c1)
        - box(XS + 4, XS + 14, -0.8, 0.8, c0 - 1, c1 + 1)
        + bd.Pos(XS + 8.6, 0, (c0 + c1) / 2) * bd.Rot(90, 0, 0) * bd.Cylinder(2.7, 19)
    )
    return [
        lab(rg(13, 6.02, 6, 10), "H09_thrust_AXK1226_up", SPRING),
        lab(rg(13, 6.02, -10, -6), "H09_thrust_AXK1226_low", SPRING),
        lab(rg(12.5, 6.1, 10, k0), "H07_hub_springs", SPRING),
        lab(rg(11, 6.02, k0, k1), "H18_lock_nut_KM1", STEEL),
        lab(col, "H19_clamp_collar_10x24x9", STEEL),
        lab(
            bd.Pos(0, 0, L) * (cz(2.98, hd - p.L_SCREW, hd) + hexz(10, hd, hd + 4, XS, 0)),
            "H16_altitude_screw_M6x100",
            STEEL,
        ),
    ]


# ============ printed parts of the hand version
def gt2_pts(z):
    """outline of a GT2 pulley (2 mm pitch), a little simplified: groove 0.75 deep, 1.40 wide at the land"""
    r = p.r_land(z)
    o = []
    for i in range(z):
        c = 2 * math.pi * i / z
        for a, d in (
            (-0.70, 0),
            (-0.56, 0.30),
            (-0.42, 0.60),
            (-0.18, 0.75),
            (0.18, 0.75),
            (0.42, 0.60),
            (0.56, 0.30),
            (0.70, 0),
        ):
            q = c + a / r
            o.append(((r - d) * cos(q), (r - d) * sin(q)))
    return o


def gt2_z(z, z0, z1):
    return bd.Pos(0, 0, z0) * bd.extrude(polygon(gt2_pts(z)), amount=z1 - z0)


def gt2_x(z, x0, x1):
    return bd.Pos(x0, 0, 0) * bd.extrude(bd.Plane.YZ * polygon(gt2_pts(z)), amount=x1 - x0)


# deg, three set screws: they centre the wheel
THREE = (90, 210, 330)
# their height in P01
W_SET = -22.4


def p01(teeth=True):
    """altitude hand wheel = belt pulley with 90 teeth. teeth = False: a plain cylinder in their place, for the
    assembly files. Finger grooves below, no flange: the belt slides on from below. Three set screws M4 x 6 with
    nuts centre it on the hub"""
    w0, w1 = p.W_WHEEL
    n, d = p.GRIP
    r = p.r_land(p.Z_BA)
    # 45 deg below the neck. The teeth above it need support in this groove when it is printed
    q = p.W_NECK
    b = ext_z(grip(r, n, d), w0, q) - (
        cylz(40, q - 1.8, q + 1) - conez(r, r - 1.8, q - 1.8, q) - cylz(r - 1.8, q - 0.01, q + 2)
    )
    # neck: the flange of the small pulley comes in here when the belt is put on
    s = (
        b
        + cylz(r - 1.8, q - 0.5, p.W_TEETH + 0.5)
        + (gt2_z(p.Z_BA, p.W_TEETH, w1) if teeth else cylz(r, p.W_TEETH, w1))
        - cylz(8.1, -50, 0)
        - cylz(13.4, H["fl"][0] - 0.2, 0)
    )
    # pocket of a nut M4, open to the top: the flange of the hub keeps it in
    for a in THREE:
        s -= bd.Rot(0, 0, a) * (
            box(9.6, 12.9, -3.6, 3.6, W_SET - 4.2, 0)
            + bd.Pos(15 + 8, 0, W_SET) * bd.Rot(0, 90, 0) * bd.Cylinder(2.2, 30)
        )
    # a dot every 5 grooves = about 10 arcmin
    for i in range(0, n, 5):
        a = 2 * math.pi * (i + 0.5) / n
        s -= bd.Pos((r - 3.4) * cos(a), (r - 3.4) * sin(a), w0) * bd.Cylinder(1.3, 1.6)
    return lab(bd.Pos(XS, 0, 0) * solid(s), "P01_altitude_wheel_90T", KNOB)


def p01_hardware():
    o = []
    for i, a in enumerate(THREE):
        M = bd.Pos(XS, 0, W_SET) * bd.Rot(0, 0, a) * bd.Rot(0, 90, 0)
        o += [
            lab(M * cylz(1.65, 8.02, 14.0), f"H21_set_screw_M4x6_wheel_{i}", STEEL),
            lab(M * bd.Rot(0, 0, 30) * (hexz(7, 9.65, 12.85) - cylz(1.65, 0, 30)), f"H17_nut_M4_wheel_{i}", STEEL),
        ]
    return o


def p02():
    """azimuth hand wheel inside the west cheek, straight on the screw. The nut M6 sits in its hexagon; bearing,
    washers and springs in its cup"""
    w0, w1 = p.X_AZWHEEL
    n0, n1 = p.X_AZN
    n, d = p.GRIP
    r = p.R_AZWHEEL
    xr = p.X_AZRIM
    s = (
        ext_x(grip(r, n, d, (YA, ZA)), w0, xr)
        + cylx(p.R_AZHUB, xr - 1, w1, YA, ZA)
        - cylx(3.1, -90, 90, YA, ZA)
        - cylx(7.6, w0 - 1, n0, YA, ZA)
        - hexx(10.1, n0 - 0.01, n1 + 1, YA, ZA)
    )
    for i in range(0, n, 5):
        a = 2 * math.pi * (i + 0.5) / n
        s -= cylx(1.2, xr - 0.8, xr + 1, YA + (r - 3.2) * cos(a), ZA + (r - 3.2) * sin(a))
    return lab(solid(s), "P02_azimuth_wheel", KNOB)


def azimuth_hardware():
    cx = lambda r, a, b: cylx(r, a, b, YA, ZA)
    rg = lambda R, r, a, b: ringx(R, r, a, b, YA, ZA)
    xh = p.X_AZHEAD
    e0, e1 = p.X_AZEAR
    n0, n1 = p.X_AZN
    t = p.AZ_WASHER
    return [
        lab(cx(2.98, xh, p.X_AZTIP) + hexx(10, xh - 4, xh, YA, ZA), "H16_azimuth_screw_M6x90", STEEL),
        lab(rg(6, 3.05, xh, e0 - 5), "H12_az_washer_M6_a", STEEL),
        lab(rg(7, 3.05, e0 - 5, e0), "H10_thrust_F6-14M_W", SPRING),
        lab(rg(3.98, 3.03, e0 + 2.5, e1 - 2.5), "H14_bush_6x8x10", SLIDE),
        lab(rg(7, 3.05, e1, e1 + 5), "H10_thrust_F6-14M_E", SPRING),
        lab(rg(6, 3.05, e1 + 5, e1 + 5 + t), "H12_az_washer_M6_b", STEEL),
        lab(rg(6.25, 3.05, e1 + 5 + t, n0 - t), "H06_az_springs", SPRING),
        lab(rg(6, 3.05, n0 - t, n0), "H12_az_washer_M6_c", STEEL),
        lab(hexx(10, n0, n1, YA, ZA) - cx(3, -90, 90), "H17_az_nut_M6", STEEL),
        lab(hexx(10, n1, n1 + 3.2, YA, ZA) - cx(3, -90, 90), "H17_az_nut_M6_thin", STEEL),
    ]


def p03(turns=0.0):
    """brake flag: a ring pressed on the head of the arc brake screw, with a red arrow and a stop arm. Arrow at the
    pivot screw = closed. The arm hits the head of the pivot screw before a full turn. turns > 0 = opened
    (anticlockwise, seen from the head; the screw also moves out by 1.5 mm per turn). Frame T"""
    n, u = p.BR_NU
    r = p.BR_HEAD[0] / 2
    x1 = p.X_HEAD + p.BR_HEAD[1]
    x0 = x1 - 6.5
    a = math.degrees(math.atan2(-u, n))
    R, w, b, xa = p.FLAG_ARM
    q = R - w / 2
    f = hull([(0, 0, r + 2.4)]) + polygon(
        [
            (6, -7),
            (p.FLAG_R - 7, -4.2),
            (p.FLAG_R - 7, -7.5),
            (p.FLAG_R, 0),
            (p.FLAG_R - 7, 7.5),
            (p.FLAG_R - 7, 4.2),
            (6, 7),
        ]
    )
    # arrow and arm; the arm passes over the washer of the pivot
    s = (
        ext_x(up(f), x0, x1)
        + ext_x(hull([(8 * cos(rad(b)), 8 * sin(rad(b)), w / 2), (q * cos(rad(b)), q * sin(rad(b)), w / 2)]), xa, x1)
        - cylx(r + 0.03, x0 - 1, x1 + 1)
    )
    return lab(bd.Pos(1.5 * turns, -n, u) * bd.Rot(a + 360 * turns, 0, 0) * solid(s), "P03_brake_flag", "#d9534f")


# ============ motor kit: one belt per axis, straight from the motor to the screw
YM, ZM = p.Y_AZM, p.Z_AZM


# frame of a motor: shaft toward -z, z = 0 on its face
def az_place():
    return bd.Pos(p.X_FACE, YM, ZM) * bd.Rot(0, 90, 0)


def alt_place():
    return bd.Pos(XM, VM, p.W_FACE)


def motor(M, name, plug):
    """NEMA 17, 40 long, with its connector on side `plug` (deg)"""
    q = bd.chamfer(bd.Box(p.Q_MOTOR, p.Q_MOTOR, p.L_MOTOR).edges().filter_by(bd.Axis.Z), 3.5)
    s = (
        bd.Pos(0, 0, p.L_MOTOR / 2) * q
        + cylz(11, -2, 0.01)
        + cylz(2.5, -p.L_SHAFT, 0)
        + bd.Rot(0, 0, plug) * box(p.Q_MOTOR / 2 - 0.01, p.Q_MOTOR / 2 + 7, -8, 8, p.L_MOTOR - 11, p.L_MOTOR - 1)
    )
    for a in (-15.5, 15.5):
        for b in (-15.5, 15.5):
            s -= cylz(1.5, -0.1, 4.5, a, b)
    return lab(M * solid(s), name, MOTOR)


def pulley20(M, name):
    """bought GT2 pulley, 20 teeth, bore 5, 16 long, hub toward the motor. Its teeth are drawn as a plain cylinder"""
    q = p.PUL
    z0 = -p.PUL_END
    z1 = z0 + q["fl"]
    z2 = z1 + q["teeth"]
    z3 = z2 + q["fl"]
    z4 = z3 + q["hub"]
    s = (
        cylz(q["d_fl"] / 2, z0, z1)
        + cylz(p.r_land(p.Z_MOT), z1, z2)
        + cylz(q["d_fl"] / 2, z2, z3)
        + cylz(q["d_hub"] / 2, z3, z4)
    )
    s = s - cylz(2.51, z0 - 1, z4 + 1) - cylx(1.25, 0, 20, 0, (z3 + z4) / 2) - cyly(1.25, 0, 20, 0, (z3 + z4) / 2)
    return lab(M * solid(s), name, GEAR)


def screw3(M, L, name, head=(5.5, 3.0), washer=True):
    """M3 screw: under side of the head at z = 0, thread toward +z; small washer (outside 6) under the head"""
    s = [lab(M * (cylz(1.25, -0.01, L) + cylz(head[0] / 2, -head[1], 0)), name, STEEL)]
    return s + (
        [lab(M * (cylz(3, 0, 0.5) - cylz(1.6, -1, 1)), name.replace("screw", "washer"), STEEL)] if washer else []
    )


def band(c0, r0, c1, r1):
    """the belt as a flat band round two pulleys (land radii)"""
    b = p.BELT_BACK
    return hull([(*c0, r0 + b), (*c1, r1 + b)]) - hull([(*c0, r0 + 0.01), (*c1, r1 + 0.01)])


RS = p.r_land(p.Z_MOT)


def belt_alt():
    w = sum(p.w_belt()) / 2
    return lab(
        solid(ext_z(band((XS, 0), p.r_land(p.Z_BA), (XM, VM), RS), w - 3, w + 3)), "K04_belt_GT2_200_altitude", BELT
    )


def belt_az():
    x = sum(p.x_belt()) / 2
    return lab(
        solid(ext_x(band((YA, ZA), p.r_land(p.Z_BZ), (YM, ZM), RS), x - 3, x + 3)), "K04_belt_GT2_180_azimuth", BELT
    )


def inside_tele(s):
    """cuts off what stands outside the free radius on the telescope side, at the latitudes where it matters"""
    for L in (65.3, 60, 55, 50):
        M = mountT(L)
        s = s & (M * (cylz(p.R_TELE - 0.3, -260, 30) + box(-120, 120, 0, 200, -260, 30)))
    return s


def p04(teeth=True):
    """azimuth pulley, 48 teeth (teeth = False: a plain cylinder, for the assembly files), pushed on the head of the
    azimuth screw from the west. Three set screws M3 x 6 with nuts, on three flats of the head, centre it. No
    flange: the belt slides on from the west"""
    x0, x1 = p.X_AZPUL
    xh = p.X_AZHEAD
    b0 = p.x_belt()[0]
    s = (
        (gt2_x(p.Z_BZ, b0 + 0.3, x1) if teeth else cylx(p.r_land(p.Z_BZ), b0 + 0.3, x1))
        + cylx(10.4, x0, b0 + 0.31)
        - cylx(7.6, xh, 0)
        - hexx(10.15, xh - 4.0, xh + 0.01)
        - cylx(2.0, x0 - 1, xh)
    )
    # way of the set screw and of its key; pocket of a nut M3, open to the west
    for a in (90, 210, 330):
        s -= bd.Rot(a - 90, 0, 0) * (
            cylz(1.65, 0, 40, xh - 3.0, 0) + box(x0 - 1, xh - 3.0 + 3.3, -2.85, 2.85, 6.4, 8.9)
        )
    return lab(bd.Pos(0, YA, ZA) * solid(s), "P04_azimuth_pulley_48T", GEAR)


def p04_hardware():
    o = []
    x = p.X_AZHEAD - 3.0
    for i, a in enumerate((0, 120, 240)):
        M = bd.Pos(x, YA, ZA) * bd.Rot(a, 0, 0)
        o += [
            lab(M * cylz(1.25, 5.0, 11.0), f"K05_set_screw_M3x6_{i}", STEEL),
            lab(
                M
                * (
                    bd.Pos(0, 0, 6.45) * bd.extrude(bd.RegularPolygon(2.75, 6, major_radius=False), amount=2.4)
                    - cylz(1.25, 0, 20)
                ),
                f"K05_nut_M3_{i}",
                STEEL,
            ),
        ]
    return o


def p05():
    """cover over the azimuth belt and the small pulley, outside the west cheek. Its south end is open: there the
    pulley must stay inside the telescope radius. It carries the altitude end switch: that seat is in end_switches.py"""
    import end_switches  # here, because end_switches.py uses this file

    x0, x1 = p.X_COVER
    w = p.COVER_T
    a, b = p.SL_AZ
    rb = p.r_land(p.Z_BZ) + p.BELT_BACK + 1.2
    rm = p.PUL["d_fl"] / 2 + 1.0
    (y1, z1), (y2, z2) = p.COVER_AZ
    G = lambda g: hull([(YA, ZA, rb + g), (YM + a, ZM, rm + g), (YM + b, ZM, rm + g)])
    s = ext_x(G(w), x0, x1) - ext_x(G(0), x0 + w, x1 + 1)
    # ear on the north side
    s += ext_x(hull([(y2, z2, 4.0), (YM + 6, ZM, 6)]), x1 - 3.0, x1) - ext_x(G(0), x0 + w, x1 + 1)
    # post between the two strands
    s += cylx(4.0, x0, x1, y1, z1)
    s = (
        s
        - cylx(1.7, x0 - 1, x1 + 1, y1, z1)
        - cylx(3.1, x0 - 1, x0 + 3.1, y1, z1)
        - cylx(1.7, x0 - 1, x1 + 1, y2, z2)
        - cylx(3.1, x0 - 1, x1 - 3.0, y2, z2)
    )
    # room for the spanner of joint B; open round the large pulley
    s -= cylx(14.8, -60.0, x1 + 1, *B) + cylx(17.6, x0 - 1, x1 + 1, YA, ZA) + box(x0 - 1, x1 + 1, -200, YA + 9, -50, 90)
    s = inside_tele(s)
    s = max(s.solids(), key=lambda q: q.volume)
    return lab(end_switches.p05_with_seat(solid(s)), "P05_azimuth_belt_cover", PRINT)


def p06():
    """cover of the altitude belt under the yoke: floor, south wall and west wall. Slides in straight from the south"""
    t = p.YOKE_T / 2
    w = p.COVER_T
    a, b = p.SL_ALT
    rm = p.PUL["d_fl"] / 2 + 1.0
    rb = p.r_land(p.Z_BA) + p.BELT_BACK + 1.2
    z1 = -t - 0.1
    zf = p.W_FACE - p.PUL_END - 1.0
    G = lambda g: hull([(XM + a, VM, rm + g), (XM + b, VM, rm + g), (XS, 0, rb + g)])
    s = ext_z(G(w), zf - w, z1)
    for c, d in p.COVER_ALT:
        s += ext_z(hull([(XM + c, VM + d, 3.6), (XM + c * 0.5, VM + d * 0.5, 3.6)]), z1 - 3.0, z1)
    s -= ext_z(G(0), zf, z1 + 1)
    # no north wall
    s -= (
        box(XM + b - rm, 60, VM - 0.5, 60, zf, 20)
        + box(-80, 60, VM + 3.8, 60, zf, 20)
        + box(-5.5, 60, VM - 0.5, 60, -60, 20)
    )
    # open toward the wheel
    s -= box(9.0, 90, -60, 60, -60, 20) + cylz(rb, -60, 20, XS, 0)
    for c, d in p.COVER_ALT:
        s = s - cylz(1.7, -60, 20, XM + c, VM + d) - cylz(3.0, -60, z1 - 3.0, XM + c, VM + d)
    # free round the heads of the motor screws
    c, d = p.MS_ALT[1]
    s -= cylz(3.45, -60, 20, XM + c, VM + d) + box(XM + c - 3.45, XM + c + 3.45, VM + d - 20, VM + d, -60, 20)
    c, d = p.MS_ALT[0]
    s -= cylz(3.45, -60, 20, XM + c, VM + d)
    g = az_place() * bd.Pos(0, 0, p.L_MOTOR / 2) * bd.Box(p.Q_MOTOR + 2.2, p.Q_MOTOR + 2.2, p.L_MOTOR + 2.2)
    # 1 mm to the azimuth motor at every latitude
    for L in LATS:
        s -= Tstrut(L).inverse() * g
    s = max(s.solids(), key=lambda q: q.volume)
    # drain
    return lab(solid(s - cylz(3.5, -60, zf + 1, XM, VM)), "P06_altitude_belt_cover", PRINT)


def p08():
    """tool: hook over the outer flange of a small pulley; the luggage scale pulls on it. Its floor lies on the outer
    face of the pulley (z = 2), the arm points along +x"""
    r = p.PUL["d_fl"] / 2
    z = 2.0 + p.HOOK_RIM
    s = ext_z(hull([(0, 0, r + 3.2), (24, 0, 6)]), 0, z) - cylz(r + 0.25, 2.0, 9) - cylz(3.2, -1, 9, 24, 0)
    # open on the side away from the pull, and flat there: the altitude wheel is close
    s -= box(-30, -2, -20, 20, 2.0, 9) + box(-30, -p.HOOK_FLAT, -20, 20, -1, 9)
    return lab(solid(s), "P08_tension_hook", PRINT)


def kit_strut():
    zs = -p.YOKE_T / 2
    o = [
        motor(alt_place(), "K01_motor_altitude", 180),
        pulley20(alt_place(), "K02_pulley_20T_altitude"),
        belt_alt(),
        p06(),
    ]
    for i, ((a, b), d, l) in enumerate(zip(p.MS_ALT, p.SEAT_ALT, p.L_MS_ALT)):
        o += screw3(bd.Pos(XM + a, VM + b, zs + d - 0.5), l, f"K05_motor_screw_M3x{l:.0f}_alt{i}")
    for i, (a, b) in enumerate(p.COVER_ALT):
        o += screw3(bd.Pos(XM + a, VM + b, zs - 3.1), 8, f"K05_cover_screw_M3x8_alt{i}", washer=False)
    return o


def kit_azimuth():
    xs = -p.X_OUT + p.SEAT_AZ
    X = bd.Rot(0, 90, 0)
    o = [
        motor(az_place(), "K01_motor_azimuth", 90),
        pulley20(az_place(), "K02_pulley_20T_azimuth"),
        belt_az(),
        p04(teeth=False),
        *p04_hardware(),
        p05(),
    ]
    for i, q in enumerate(p.MS_AZ):
        y, z = az_hole(q)
        o += screw3(bd.Pos(xs - 0.5, y, z) * X, 16, f"K05_motor_screw_M3x16_az{i}")
    (y1, z1), (y2, z2) = p.COVER_AZ
    return (
        o
        + screw3(bd.Pos(p.X_COVER[0] + 3.1, y1, z1) * X, 16, "K05_cover_screw_M3x16_az0", washer=False)
        + screw3(bd.Pos(p.X_COVER[1] - 3.0, y2, z2) * X, 8, "K05_cover_screw_M3x8_az1", washer=False)
    )


# ============ printed covers, scale and pointer
LATS = (19.7, 22, 25, 28, 32, 37, 42, 48, 54, 60, 65.3)  # latitudes at which P06 is cut free of the azimuth motor


def p07():
    """dust cover of the azimuth cross nut: a cap open to the north and to the east. Lift it 2.4 mm and pull it to
    the south. A fin in the slit of B08 keeps it in place"""
    x, y = p.X_NUT, YA
    w, g = p.COVER_T, 0.2
    b = p.NUT_R
    zt = p.NUT_Z[3] + 0.3
    x0, x1 = x - b - g - w, x + p.NUT_EAST
    zs = p.NUT_Z[0] + 0.1
    y0, yn = y - b - 4.0 - w, y + b - 3.5
    # top, west and south wall
    s = box(x0, x1, y0, yn, zs, zt + w) - box(x0 + w, x + 20, y0 + w, y + 20, zs - 1, zt)
    # foot plate over the open south end of the V-way
    s += box(x - 13, x + 11.5, p.TONGUE[1], y0 + w, zs, zs + 1.2)
    # way of the screw: open to the north
    s = s - box(x0 - 1, x0 + w + 1, y - 3.5, y + 20, zs - 1, ZA + 3.5)
    # fin in the slit of B08. It ends 0.3 above the head of the pinch screw M3
    s += box(x - 5.5, x + 5, y - 0.55, y + 0.55, zt - 1.6, zt + 0.1)
    return lab(solid(s), "P07_azimuth_cover", PRINT)


def p12():
    """set of printed centring rings, flat for printing: 5 for the disc springs on M6 screws, 2 for the washers M18
    of the pivots"""
    return lab(
        [ringz(4.05, 3.05, 0, 1.7, 12 * i, 0) for i in range(5)]
        + [ringz(9.4, 8.1, 0, 2.8, 14 + 24 * i, 18) for i in range(2)]
        + [ringz(3.95, 3.05, 0, 2.0, 12 * i, -12) for i in range(4)],
        "P12_centring_rings",
        PRINT,
    )


def p10():
    """plate of the latitude scale, on the outside of the west cheek, straight below the pivot. It is plain: engraved
    figures of this size do not print. The scale itself is a paper strip of the same outline (latitude_scale.py)"""
    x0, x1 = -p.X_OUT - p.SCALE_T, -p.X_OUT
    r0, r1 = p.SCALE_R
    return lab(
        bd.Pos(0, *P)
        * arc_x((r0 + r1) / 2, p.scale_angle(p.LAT_MIN - 9), p.scale_angle(p.LAT_MAX + 9), (r1 - r0) / 2, x0, x1),
        "P10_latitude_scale",
        "#f2efe4",
    )


def p11(lat=(p.LAT_MIN + p.LAT_MAX) / 2):
    """pointer: a ring pressed on the head of the west pivot screw; it points at the scale. Drawn for one latitude.
    With the motor kit the switch cam P18 replaces it (end_switches.py)"""
    xh = -(p.X_HEAD + p.PIV_CAP[1])
    r = p.SCALE_R[0]
    rh = p.PIV_SCREW[1] / 2
    a = p.scale_angle(lat)
    s = cylx(rh + 2.2, xh - 6, xh - 0.3) + ext_x(
        polygon([(0, -5), (r - 2, -2.2), (r + 0.8, 0), (r - 2, 2.2), (0, 5)]), xh - 2.3, xh - 0.3
    )
    s += ext_x(
        polygon([(16.8, -2.6), (r - 2, -2.2), (r + 0.8, 0), (r - 2, 2.2), (16.8, 2.6)]),
        xh - 0.5,
        -p.X_OUT - p.SCALE_T - 0.4,
    )
    s = s - cylx(rh + 0.03, xh - 20, xh + 5) - cylx(16.6, xh - 0.35, xh + 10)
    return lab(bd.Pos(0, *P) * bd.Rot(a, 0, 0) * solid(s), "P11_latitude_pointer", "#d9736a")


# ============ assembly
def moved(M, parts):
    """parts moved by M, with their names and colours"""
    return [lab(M * s, s.label, s.color) for s in parts]


def base(lat, az=0.0, kit=True, heavy=True):
    """list of all parts at one latitude and azimuth. kit = with the motor kit and its end switches; heavy = brake
    shims for a heavy telescope"""
    x0, y1 = p.X_NUT, p.az_nut(az)[1]
    # the nut turns with the screw and slides on its V-way
    nut = moved(bd.Pos(x0, y1, 0) * bd.Rot(0, 0, az) * bd.Pos(-x0, -YA, 0), [b08(), nut_hardware()[-1], p07()]) + moved(
        bd.Pos(0, y1 - YA, 0), nut_hardware()[:-1]
    )
    still = [b01(), *ring_hardware()[:1], *nut]
    turn = [
        b02(),
        film(),
        *ring_hardware()[1:],
        cheek(True),
        cheek(False),
        *side_hardware(),
        *azimuth_hardware(),
        p02(),
        cross_pin(lat),
        p10(),
    ]
    if kit:
        import end_switches  # here, because end_switches.py uses this file

        turn += end_switches.parts(lat, az)
    else:
        turn.append(p11(lat))
    turn += moved(
        Tstrut(lat),
        [b05(), b06(), p01(teeth=False), *p01_hardware(), *strut_hardware(p.strut_length(lat))]
        + (kit_strut() if kit else []),
    )
    turn += (kit_azimuth() if kit else []) + moved(place(lat), [b04(), *tilt_hardware(heavy), p03()])
    return still + (moved(bd.Rot(0, 0, az), turn) if az else turn)


def mountT(lat):
    """frame of the mount: RA axis = local Z, origin on the flange underside, +y = low side"""
    return place(lat) * bd.Pos(0, -p.S_RA, p.H_FL)


def assembly(lat=48.0, az=0.0, kit=False):
    """the whole base as one compound. The mount itself is not drawn. Belt teeth are plain cylinders here"""
    return bd.Compound(children=base(lat, az, kit), label="HEMY2.4_base_" + ("with_motor_kit" if kit else "by_hand"))
