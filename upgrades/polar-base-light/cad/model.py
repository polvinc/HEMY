#!/usr/bin/env python3
"""HEMY Polar Base Light: shape of every part and the assembly (build123d 0.13.0). Dimensions: params.py.
Designed and calculated only, never built or tested."""
import math

import build123d as bd

import params as p

ALU, STEEL, PETG = 2.70e-6, 7.85e-6, 1.27e-6   # kg/mm3


# ---------------------------------------------------------------- helpers
def poly(pts):
    return bd.make_face(bd.Polyline(*[bd.Vector(*q) for q in pts], close=True))


def prism(pts, z0, z1, r=0.0):
    f = poly([(x, y, 0) for x, y in pts])
    if r:
        f = bd.fillet(f.vertices(), r)
    return bd.Pos(0, 0, z0) * bd.extrude(f, z1 - z0)


def cyl(d, z0, z1, x=0.0, y=0.0):
    return bd.Pos(x, y, (z0 + z1) / 2) * bd.Cylinder(d / 2, z1 - z0)


def cyl_x(d, x0, x1, y=0.0, z=0.0):
    return bd.Pos((x0 + x1) / 2, y, z) * bd.Rot(0, 90, 0) * bd.Cylinder(d / 2, abs(x1 - x0))


def hexa(af, z0, z1, x=0.0, y=0.0, rot=0.0):
    f = bd.RegularPolygon(af / math.sqrt(3), 6, rotation=rot)
    return bd.Pos(x, y, z0) * bd.extrude(f, z1 - z0)


def box(x0, x1, y0, y1, z0, z1):
    return bd.Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * bd.Box(x1 - x0, y1 - y0, z1 - z0)


def slot(w, length, ang, z0, z1, x, y):
    """straight slot, total length"""
    f = bd.Rot(0, 0, ang) * bd.SlotOverall(length, w)
    return bd.Pos(x, y, z0) * bd.extrude(f, z1 - z0)


def vert(shape, sel, r):
    e = [q for q in shape.edges() if sel(q)]
    return bd.fillet(e, r) if e else shape


def frame_t(lat):
    """T frame -> world. local x = -X, local y = n, local z = u"""
    a = math.radians(lat)
    pl = bd.Plane(origin=(0, p.Y_P, p.Z_P), x_dir=(-1, 0, 0), z_dir=(0, math.cos(a), math.sin(a)))
    # x_dir -X with z = RA axis gives y = z x x : check n = up and away from the pole
    return pl.location


def frame_s(lat):
    """S frame -> world. local x = X, local y = v, local z = w"""
    a = math.radians(p.strut(lat)[2])
    pl = bd.Plane(origin=(0, p.Y_B, p.Z_B), x_dir=(1, 0, 0), z_dir=(0, math.sin(a), math.cos(a)))
    return pl.location


def seat(s, x, depth, y=0.0, z=0.0):
    """cone seats in the two ends at +-x: plain hole with a 45 deg chamfer"""
    d, D = p.SEAT
    for sx in (-1, 1):
        s -= cyl_x(d, sx * (x + 1), sx * (x - depth), y, z)
        c = (D - d) / 2
        s -= bd.Pos(sx * (x - c / 2), y, z) * bd.Rot(0, 90 * sx, 0) * bd.Cone(d / 2, D / 2, c)
    return s


def one(s, label):
    s = max(s.solids(), key=lambda q: q.volume)
    s.label = label
    return s


def both(pts):
    """half an outline, from the pole side to the south, and its mirror image"""
    return list(pts) + [(-x, y) for x, y in pts][::-1]


def mirrored(pts):
    return [(-x, y) for x, y in pts]


def ring(D, d, z0, z1):
    return cyl(D, z0, z1) - cyl(d, z0 - 1, z1 + 1)


def ring_x(D, d, x0, x1, y=0.0, z=0.0):
    x0, x1 = min(x0, x1), max(x0, x1)
    return cyl_x(D, x0, x1, y, z) - cyl_x(d, x0 - 1, x1 + 1, y, z)


def along(d, l, x, y, z, ax):
    """cylinder of diameter d and length l from the point along ax"""
    return bd.Plane(origin=(x, y, z), z_dir=ax).location * cyl(d, 0, l)


# ---------------------------------------------------------------- machined parts. home=True: with the cuts made at home, that the shop does not make
def b01(home=True):
    """Tripod plate, flat, everything from the top. At home: saw cut and hole of the clamp screw in the tongue"""
    x, t, r = p.X_PLATE, p.X_TONGUE, p.R_PLATE
    s = prism(both([(x, p.Y_N), (x, 14.5), (35.0, 14.5), (35.0, -11.0), (x, -11.0), (x, p.Y_S), (t, p.Y_S), (t, p.Y_TONGUE)]), 0, p.T_B01, r)
    s -= cyl(10.5, -1, 20) + cyl(p.RING_C[1] + p.FIT, p.Z_RING_C, 30)
    n = hexa(14.9, p.Z_NUT38, 20)
    s -= bd.fillet(n.edges().filter_by(bd.Axis.Z), 1.5)
    for a in p.A_TRI:
        s -= cyl(p.TAP["M6"], -1, 11, p.R_TRI * math.cos(math.radians(a)), p.R_TRI * math.sin(math.radians(a)))
    for x, y in p.HOLD:
        s -= cyl(p.TAP["M6"], -1, 11, x, y)
    s -= cyl(p.RING_N[1] + p.FIT, -1, 20, p.X_PIN, p.Y_NUT)
    for w in p.WINDOWS_B01:
        s -= prism(w, -1, 30, 4.0) + prism(mirrored(w), -1, 30, 4.0)
    if home:
        s -= box(5, 40, p.Y_CL - 0.5, p.Y_CL + 0.5, -1, 20)
        s -= bd.Pos(p.X_CL, 0, p.T_B01 / 2) * bd.Rot(90, 0, 0) * (cyl(p.TAP["M4"], -p.Y_CL - 11, -p.Y_CL) + cyl(4.4, -p.Y_CL, 60) + bd.Pos(0, 0, -p.Y_TONGUE - 1.0) * bd.Cone(2.2, 4.2, 2.0))
    return one(s, "PL-B01 Tripod plate")


def b02():
    """Azimuth plate, flat, everything from below"""
    x = p.X_PLATE
    s = prism(both([(x, p.Y_N), (x, p.Y_EAR), (31.0, p.Y_EAR), (31.0, -22.5)]), p.Z1, p.Z2, p.R_PLATE) - cyl(p.BALL[1] + p.FIT, 0, 40)
    for x, y in p.HOLD:
        s -= slot(p.W_SLOT, p.slot_length(x, y), math.degrees(math.atan2(y, x)) + 90, 0, 40, x, y)
    for sx in (-1, 1):
        for y in p.Y_FOOT:
            s -= cyl(6.6, 0, 40, sx * p.X_FOOT, y) + cyl(11.0, 0, p.Z1 + p.C_FOOT, sx * p.X_FOOT, y)
    s -= prism(p.WINDOW_B02, 0, 40, 4.0) + prism(mirrored(p.WINDOW_B02), 0, 40, 4.0)
    return one(s, "PL-B02 Azimuth plate")


def tangent(q, ctr, r):
    """where the line from q touches the circle"""
    d = math.dist(q, ctr)
    a, l = math.atan2(ctr[1] - q[1], ctr[0] - q[0]) + math.asin(r / d), math.sqrt(d * d - r * r)
    return q[0] + l * math.cos(a), q[1] + l * math.sin(a)


def cheek_flat():
    """Cheek as it lies at the shop: local x = Y, local y = Z, local z = thickness"""
    P, B, T, rp, rb = (p.Y_P, p.Z_P), (p.Y_B, p.Z_B), p.T_CHEEK, p.R_P, p.R_B
    a = math.atan2(P[1] - B[1], P[0] - B[0]) + math.acos((rp - rb) / math.dist(P, B))      # tangent of the two circles on top
    u, v = (P[0] + rp * math.cos(a), P[1] + rp * math.sin(a)), (B[0] + rb * math.cos(a), B[1] + rb * math.sin(a))
    toe, leg, yn = (-53.0, 8.9), -36.1, P[0] + rp                                          # end of the leg, its north side, north end of the foot
    f = poly([(y, z, 0) for y, z in (u, v, B, tangent(toe, B, rb), toe, (leg, toe[1]), (leg, p.Z2), (yn, p.Z2), (yn, P[1]), P)])
    s = bd.extrude(f + bd.Pos(*P) * bd.Circle(rp) + bd.Pos(*B) * bd.Circle(rb), T)
    s = vert(s, lambda e: abs(e.length - T) < 0.01 and e.geom_type == bd.GeomType.LINE and math.dist((e.center().X, e.center().Y), (leg, p.Z2)) < 0.01, p.R_LEG)
    w = poly([(-20.0, 22.0, 0), (-2.0, 22.0, 0), (-2.0, 41.5, 0), (-20.0, 40.5, 0)])
    s -= bd.Pos(0, 0, -1) * bd.extrude(bd.fillet(w.vertices(), 5.0), T + 2)
    s -= cyl(p.TAP["M12"], -1, 20, *P) + cyl(p.TAP["M8"], -1, 20, *B) + cyl(10.0 + p.FIT, -1, 20, p.Y_AZ, p.Z_AZ)
    for c in p.CHEEK_M4:
        s -= cyl(p.TAP["M4"], -1, 20, *c)
    for y in p.Y_FOOT:
        s -= bd.Pos(y, p.Z2 + p.H_FOOT / 2 - 1, T / 2) * bd.Rot(90, 0, 0) * bd.Cylinder(p.TAP["M6"] / 2, p.H_FOOT + 2)
    return one(s, "PL-B03 Cheek")


def b03():
    """Cheek on the west side: x from -X_OUT to -X_CHEEK. The east one is the same part turned over"""
    s = bd.Plane(origin=(-p.X_OUT, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)).location * cheek_flat()
    s.label = "PL-B03 Cheek"
    return s


def b04():
    """Tilt plate, frame T: x = -X of the base, y = n, z = u"""
    h, e, f = p.T_TILT / 2, p.N_A + 8.0, p.X_FORK
    s = prism(both([(p.X_TILT, -8.5), (p.X_TILT, 39), (p.X_EAR, 48), (p.X_EAR, e), (f, e), (f, p.N_FORK)]), -h, h)
    s = vert(s, lambda q: abs(q.length - 2 * h) < 0.01, 4.0)
    s -= prism([(15, 27), (28.5, 27), (28.5, 36.5), (15, 50)], -9, 9, 4.0) + cyl(13.0, -9, 9, 0, p.S_RA)
    for x, n in p.FLANGE:
        s -= cyl(5.5, -20, 20, x, p.S_RA + n)
    for x, n in p.RIM:
        s -= cyl(6.6, -20, 20, x, p.S_RA + n)
    s -= cyl_x(p.D_SHAFT_HOLE, -50, 50)
    D, t = p.SEAT12
    for sx in (-1, 1):
        s -= bd.Pos(sx * (p.X_TILT - t / 2), 0, 0) * bd.Rot(0, 90 * sx, 0) * bd.Cone(p.D_SHAFT_HOLE / 2, D / 2, t) + cyl_x(p.TAP["M8"], sx * 40, sx * 10, p.N_A)
    return one(s, "PL-B04 Tilt plate")


def b05(home=True):
    """Yoke, a rectangle with a rectangular window, frame S. At home: two threads M5 for the altitude motor"""
    x, v, (f0, f1) = p.YK["x"], p.YK["v"], p.YK["floor"]
    s = box(-x, x, -v, v, f0, p.YK_TOP)
    s = bd.chamfer(s.edges().filter_by(bd.Axis.Y), p.YK["c"])
    w = box(-p.YK["win"], p.YK["win"], -30, 30, f1, p.W_CEIL)
    s -= bd.fillet(w.edges().filter_by(bd.Axis.Y), p.YK["r"])
    s -= cyl(p.D_PLAIN, 12, 60) + cyl(p.D_BUSH + p.FIT, -30, 12)
    if home:
        for sx in (-1, 1):
            s -= along(p.TAP["M5"], p.YOKE_M5["l"], sx * p.YOKE_M5["x"], -v, p.YOKE_M5["w"], (0, 1, 0))
    return one(seat(s, x, p.SEAT_M), "PL-B05 Yoke")


def b06():
    """Bar at joint A, the threaded rod is screwed into it. Frame: x = X, y = v, z = w"""
    b = p.BAR
    s = box(-b["x"], b["x"], -b["v"], b["v"], -b["w"], b["w"]) - cyl(p.TAP["M6"], -30, 30)
    return one(seat(s, b["x"], p.SEAT_M), "PL-B06 Altitude bar")


def shop():
    """the six parts as they are sent to the shop: lying flat, one corner at zero, without the cuts made at home"""
    out = {}
    for name, s in (("b01", b01(False)), ("b02", b02()), ("b03", cheek_flat()), ("b04", b04()), ("b05", bd.Rot(90, 0, 0) * b05(False)), ("b06", b06())):
        b, label = s.bounding_box(), PARTS[name]().label
        out[name] = bd.Pos(-b.min.X, -b.min.Y, -b.min.Z) * s
        out[name].label = label
    return out


# ---------------------------------------------------------------- printed parts
def gt2_pts(z):
    """outline of a GT2 pulley, 2 mm pitch, a little simplified: groove 0.75 deep, 1.40 wide at the outside"""
    r, o = z / math.pi - 0.254, []
    for i in range(z):
        c = 2 * math.pi * i / z
        for a, d in ((-0.70, 0), (-0.56, 0.30), (-0.42, 0.60), (-0.18, 0.75), (0.18, 0.75), (0.42, 0.60), (0.56, 0.30), (0.70, 0)):
            o.append(((r - d) * math.cos(c + a / r), (r - d) * math.sin(c + a / r)))
    return o


TEETH = True      # False: plain cylinders in place of the teeth, for the quick checks


def p04():
    """Slotted plate on the altitude wheel: it slides on the thin nut from the side and holds it by two flats. Two screws M3 in the pulley.
    z = 0 on the pulley"""
    s = prism([(-18.5, -7.5), (18.5, -7.5), (18.5, 7.5), (-18.5, 7.5)], 0, p.T_FORK, 4.0) - box(-5.1, 5.1, -5.8, 20, -1, 9)
    for sx in (-1, 1):
        s -= cyl(3.4, -1, 9, sx * p.R_FORK, 0)
    return one(s, "PL-P04 Slotted plate")


def p05(l):
    """Stop sleeve on the threaded rod, for the two longer rods. l: the whole stop, with one washer PL-H11 between the nut under the bar
    and the sleeve: the bare nut would crush the plastic when a motor runs into this stop"""
    s = cyl(13.0, 0, l - p.H_WASH) - cyl(6.8, -1, 60)
    s.label = "PL-P05 Short stop sleeve" if l < 25 else "PL-P06 Long stop sleeve"
    return s


# ---------------------------------------------------------------- bought parts, simplified
def hexscrew(d, l, af, k):
    """head from 0 to k, shank down to -l"""
    return hexa(af, 0, k) + cyl(d, -l, 0)


def lowhead(d, l, dk, k):
    return cyl(dk, 0, k) + cyl(d, -l, 0)


def nut(af, d, h, rot=0.0):
    return hexa(af, 0, h, rot=rot) - cyl(d, -1, h + 1)


def spring_pile(name, n, h):
    De, Di, t, h0 = p.SPR[name]
    s = bd.Part()
    for i in range(n):
        z = i * h / n
        s += cyl(De, z + 0.1, z + h / n - 0.1) - cyl(Di, z - 1, z + h / n + 1)
    return s


def cone_screw(l):
    """M8 cone point set screw, 90 deg with a flat of 2 mm, point toward +z, z = 0 on the face of the seat"""
    s = bd.Pos(0, 0, p.TIP - 1.5) * bd.Cone(4.0, 1.0, 3.0) + cyl(8.0, p.TIP - l, p.TIP - 3.0)
    s -= hexa(4.0, p.TIP - l - 1, p.TIP - l + 5)
    return s


def cone_screw12():
    """M12 cone point set screw, drilled through, with two flats 10 mm apart filed on its outer end for a spanner. The point is
    at z = 0, the outer end toward -z"""
    l = p.L12
    s = bd.Pos(0, 0, -1.8) * bd.Cone(5.1, 1.5, 3.6) + cyl(12.0, -l, -4.5) + bd.Pos(0, 0, -4.05) * bd.Cone(6.0, 5.1, 0.9)
    s -= cyl(p.D_SET12, -l + 8, 1) + hexa(6.05, -l - 1, -l + 8)
    for sx in (-1, 1):
        s -= box(*sorted((sx * 5, sx * 9)), -9, 9, -l - 1, -l + 6)
    return s


def pulley(q, holes=()):
    """GT2 pulley without hub, z = 0 on its lower face. holes: threads M3 drilled at home from above"""
    a, h = (q["h"] - q["slot"]) / 2, q["h"]
    s = cyl(q["flange"], 0, a) + cyl(q["flange"], h - a, h)
    s += prism(gt2_pts(q["z"]), a - 0.1, h - a + 0.1) if TEETH else cyl(q["od"], a - 0.1, h - a + 0.1)
    s -= cyl(q["bore"], -1, 40)
    for x, y in holes:
        s -= cyl(p.TAP["M3"], h - 6.0, h + 1, x, y)
    return s


def tape():
    """the four pieces of PTFE tape on B01, folded over its north or south edge"""
    top = [f for f in b01(False).faces() if abs(f.center().Z - p.T_B01) < 1e-6 and f.normal_at().Z > 0.9][0]
    full, out = bd.extrude(top, p.T_FILM), []
    for name, sx, y0, y1 in p.TAPE:
        lo, hi = sorted((sx * (p.X_PLATE - p.W_TAPE), sx * p.X_PLATE))
        s = full & box(lo, hi, y0, y1, 0, 40)
        a, b = (y1, y1 + p.T_FILM) if name[0] == "N" else (y0 - p.T_FILM, y0)
        lo, hi = sorted((sx * (p.X_PLATE - p.W_TAPE), sx * (p.X_PLATE - p.R_PLATE)))
        s = s + box(lo, hi, a, b, 0.5, p.T_B01 + p.T_FILM)
        out.append((name, s if len(s.solids()) != 1 else s.solids()[0]))
    return out


def barrel_nut(az):
    """barrel nut M8, 12 x 40, sawn shorter, with a flat filed on its east side. It turns in B01 with the azimuth screw"""
    s = cyl(p.D_NUT, *p.H_NUT) - cyl_x(p.TAP["M8"], -20, 20, 0, p.Z_AZ) - box(p.X_LOCK, 20, -20, 20, 13.5, 60)
    return bd.Pos(p.X_PIN, p.Y_NUT, 0) * bd.Rot(0, 0, p.az_screw(az)[3]) * s


def assembly(lat=48.0, az=0.0, mount=False, rim=True, rod=None):
    """list of (shape, group), without the motor kit. Everything that turns in azimuth is turned by az (east = +).
    rim: the two screws M6 for the flange PW-01. rod: another rod than the usual one for this latitude"""
    out, turned = [], bd.Rot(0, 0, -az)
    A1, A2, A3, A4, A5, A6 = "#8fb0d6", "#c9d6e2", "#a9cfa0", "#d9705f", "#b99ad0", "#e0b64f"
    ST, OR, BL, GR, AL, DK, PT = "#9aa0a6", "#d08a3c", "#35579a", "#6f8f6a", "#c3cad1", "#6f7780", "#7a6a52"

    def add(s, col, grp, name):
        s.label, s.color = name, bd.Color(col)
        out.append((s, grp))

    def turn(s, col, name, grp="azimuth"):
        add(turned * s, col, grp, name)

    # ---- fixed on the tripod
    add(b01(), A1, "fixed", "PL-B01 Tripod plate")
    add(hexa(p.NUT38[0], p.Z_NUT38, p.Z_NUT38 + p.NUT38[1]) - cyl(8.5, 0, 30), ST, "fixed", "PL-H01 Nut 3-8 UNC")
    for name, s in tape():
        add(s, PT, "fixed", f"PL-H13 PTFE tape {name}")
    d, D, h = p.RING_C
    add(ring(D, d, p.Z_RING_C, p.Z_RING_C + h), OR, "fixed", "PL-H29 Inner ring 20 x 25 x 16")
    d, D, h = p.BALL
    add(ring(D, d, p.Z_BALL, p.Z_BALL + h), OR, "fixed", "PL-H23 Ball bearing 6805-2RS")
    add(barrel_nut(az), A6, "fixed", "PL-H26 Barrel nut M8")
    d, D, h = p.RING_N
    add(bd.Pos(p.X_PIN, p.Y_NUT, 0) * ring(D, d, p.H_NUT[0], p.H_NUT[0] + h), OR, "fixed", "PL-H27 Inner ring 12 x 16 x 13")
    at = bd.Pos(p.X_PIN, p.Y_NUT, 0) * bd.Rot(0, 0, p.az_screw(az)[3])
    add(at * bd.Pos(p.X_LOCK, 0, p.Z_AZ) * bd.Rot(0, 90, 0) * nut(13, 8, p.H_LOCK8, 30), GR, "fixed", "PL-H08 Thin nut M8 azimuth")
    s = bd.Pos(0, 0, -1.15) * bd.Cone(2.0, 4.0, 2.0) + cyl(4, -20, -1) - hexa(2.5, -1.8, 1)
    add(bd.Pos(p.X_CL, p.Y_TONGUE, p.T_B01 / 2) * bd.Rot(90, 0, 0) * s, ST, "fixed", "PL-H28 Clamp screw M4 x 20")
    for i, (x, y) in enumerate(p.HOLD):
        z, hs = p.Z2 + p.T_FILM, 5.1 - 3 * p.S_SPR_HOLD
        zt = z + p.H_WASH + hs
        add(cyl(18, p.Z2, z, x, y) - cyl(7.0, 0, 60, x, y), PT, "fixed", f"PL-H13 PTFE disc hold-down no {i + 1}")
        add(cyl(18, z, z + p.H_WASH, x, y) - cyl(6.4, 0, 60, x, y), ST, "fixed", f"PL-H04 Washer 18 x 1.6 no {i + 1}")
        add(bd.Pos(x, y, z + p.H_WASH) * spring_pile("12.5x6.2x0.7", 6, hs), OR, "fixed", f"PL-H12 Disc springs hold-down no {i + 1}")
        add(cyl(12, zt, zt + p.H_WASH, x, y) - cyl(6.4, 0, 60, x, y), ST, "fixed", f"PL-H11 Washer M6 hold-down no {i + 1}")
        q = hexscrew(6, 25, 10, 4) if i == 0 else lowhead(6, 25, 10, 6)     # the north one takes a spanner: no room there for a key
        add(bd.Pos(x, y, zt + p.H_WASH) * q, ST, "fixed", f"PL-H{'19' if i == 0 else '03'} Hold-down screw M6 x 25 no {i + 1}")

    # ---- azimuth plate and cheeks
    turn(b02(), A2, "PL-B02 Azimuth plate")
    w = b03()
    turn(w, A3, "PL-B03 Cheek west")
    turn(bd.mirror(w, bd.Plane.YZ), A3, "PL-B03 Cheek east")
    for sx, side in ((-1, "W"), (1, "E")):
        for i, y in enumerate(p.Y_FOOT):
            turn(bd.Pos(sx * p.X_FOOT, y, p.Z1 + p.C_FOOT) * bd.Rot(180, 0, 0) * lowhead(6, p.L_FOOT, 10, 4), ST, f"PL-H06 Foot screw M6 x 16 {side}{i + 1}")
        l = p.L_CONE_W if sx < 0 else p.L_CONE
        turn(bd.Pos(sx * p.YK["x"], p.Y_B, p.Z_B) * bd.Rot(0, -90 * sx, 0) * cone_screw(l), ST, f"PL-H07 Cone screw M8 {side} yoke")
        turn(ring_x(13.5, 7.9, sx * p.X_OUT, sx * (p.X_OUT + 4.0), p.Y_B, p.Z_B), ST, f"PL-H08 Thin nut M8 {side} yoke")

    # ---- azimuth drive. The screw leans a little in the cheek when the base turns; the bearings stay flat on it
    xo, xi, hx, Y, Z = -p.X_OUT, -p.X_CHEEK, -(p.X_OUT + p.X_CHEEK) / 2, p.Y_AZ, p.Z_AZ
    lean = p.az_screw(az)[4]
    sl = math.sin(math.radians(abs(lean)))
    for i in (0, 1):
        turn(ring_x(10.0, 8.2, xo + 5.0 * i, xo + 5.0 * i + 5.0, Y, Z), PT, f"PL-H24 Bush SF-1 8 x 10 x 5 cheek {i + 1}")
    turn(ring_x(p.AXK8[1], 8.2, xo - p.AXK8[2], xo, Y, Z), OR, "PL-H36 Needle bearing AXK0821")
    turn(ring_x(p.F816[1], 8.2, xi, xi + p.F816[2], Y, Z), OR, "PL-H30 Thrust bearing F8-16M")
    on = bd.Pos(hx, Y, Z) * bd.Rot(0, 0, lean) * bd.Pos(-hx, -Y, -Z)
    wheel = on * bd.Pos(xo - p.AXK8[2] - p.WHEEL_AZ["flange"] / 2 * sl - 0.02, Y, Z) * bd.Rot(0, -90, 0)      # z outward (west), 0 on the bearing
    c = math.sqrt(0.5)
    turn(wheel * pulley(p.WHEEL_AZ), AL, "PL-H41 Azimuth wheel, GT2 pulley 48 teeth")
    for i in (-1, 1):                         # two bushes in its bore, a hole of 4.5 at their seam for the set screw
        z = p.WHEEL_AZ["h"] / 2 + 2.5 * i
        turn(wheel * (ring(10.0, 8.0, z - 2.5, z + 2.5) - along(4.5, 10, 0, 0, p.WHEEL_AZ["h"] / 2, (c, -c, 0))), PT, f"PL-H24 Bush SF-1 8 x 10 x 5 wheel {1 if i < 0 else 2}")
    turn(wheel * along(4, 10, 4.2 * c, -4.2 * c, p.WHEEL_AZ["h"] / 2, (c, -c, 0)), DK, "PL-H39 Set screw M4 x 10 azimuth")
    turn(wheel * bd.Pos(0, 0, p.WHEEL_AZ["h"]) * hexscrew(8, p.L_AZ, 13.0, p.K8), ST, "PL-H18 Azimuth screw M8 x 80")
    t, h0 = p.SPR["16x8.2x0.9"][2:]
    hs, wedge, x = p.N_SPR_AZ * (t + h0 - p.S_SPR_AZ), 8.0 * sl, xi + p.F816[2]
    turn(on * bd.Pos(x + wedge, Y, Z) * bd.Rot(0, 90, 0) * spring_pile("16x8.2x0.9", p.N_SPR_AZ, hs - wedge), OR, "PL-H25 Disc springs 16 azimuth")
    turn(on * bd.Pos(x + hs, Y, Z) * bd.Rot(0, 90, 0) * nut(13, 8, 8.0), GR, "PL-H31 Lock nut M8 azimuth")

    # ---- altitude pivot
    pv, e = bd.Pos(0, p.Y_P, p.Z_P), p.X_TILT - p.SET12 + p.L12                 # e: outer end of the cone screws M12
    for sx, side in ((-1, "W"), (1, "E")):
        turn(pv * bd.Pos(sx * (p.X_TILT - p.SET12), 0, 0) * bd.Rot(0, -90 * sx, 0) * cone_screw12(), DK, f"PL-H32 Cone screw M12 x 25 drilled {side}")
        turn(pv * bd.Pos(sx * p.X_OUT, 0, 0) * bd.Rot(0, 90 * sx, 0) * nut(18, 12, 6.0, 30), ST, f"PL-H33 Thin nut M12 {side}")
    x = e + p.H_WASH + p.H_SPR_P                                                # under the head of the shaft, on the east side
    turn(pv * ring_x(12.0, 6.4, e, e + p.H_WASH), ST, "PL-H11 Washer M6 pivot")
    turn(pv * ring_x(12.5, 6.2, e + p.H_WASH, x), OR, "PL-H12 Disc springs pivot, 2 piles of 3")
    s = cyl_x(p.D_SHAFT, x - p.L_SHAFT, x) + cyl_x(10.0, x, x + 6) - bd.Pos(x + 3, 0, 0) * bd.Rot(0, 90, 0) * hexa(5, 0, 4)
    turn(pv * s, DK, "PL-H34 Pivot shaft, screw M6 x 130 sawn to 125")
    turn(pv * bd.Pos(-e - p.H_LOCK, 0, 0) * bd.Rot(0, 90, 0) * nut(10, 6, p.H_LOCK), GR, "PL-H16 Lock nut M6 pivot")

    # ---- tilting parts
    T, S, h = frame_t(lat), frame_s(lat), p.T_TILT / 2
    tilt = lambda s, col, name: turn(T * s, col, name, "tilt")
    tilt(b04(), A4, "PL-B04 Tilt plate")
    for sx in (-1, 1):
        tilt(bd.Pos(sx * p.BAR["x"], p.N_A, 0) * bd.Rot(0, -90 * sx, 0) * cone_screw(p.L_CONE), ST, f"PL-H07 Cone screw M8 bar {sx}")
        tilt(ring_x(13.5, 7.9, sx * p.X_EAR, sx * (p.X_EAR + 4.0), p.N_A), ST, f"PL-H08 Thin nut M8 bar {sx}")
    for i, (x, n) in enumerate(p.FLANGE):
        tilt(bd.Pos(x, p.S_RA + n, -h) * bd.Rot(180, 0, 0) * lowhead(5, 20, 8.5, 5), ST, f"PL-H05 Flange screw M5 x 20 no {i + 1}")
    if rim:
        for (x, n), side in zip(p.RIM, "EW"):
            tilt(bd.Pos(x, p.S_RA + n, -h) * bd.Rot(180, 0, 0) * lowhead(6, 20, 10, 6), "#e08a00", f"PL-H35 Rim screw M6 x 20 {side}")

    # ---- yoke, altitude wheel, threaded rod
    strut = lambda s, col, name: turn(S * s, col, name, "strut")
    up = lambda w: bd.Pos(0, 0, w)
    L, rod, f1 = p.strut(lat)[0], rod or p.rod_length(lat), p.YK["floor"][1]
    strut(b05(), A5, "PL-B05 Yoke")
    strut(ring(p.D_BUSH, 6.1, f1 - 8, f1), A6, "PL-H40 Bush 6 x 8 x 8")
    strut(ring(p.AXK[1], 6.2, f1, p.W_PUL), OR, "PL-H15 Needle bearing AXK0619 lower")
    strut(up(p.W_PUL) * pulley(p.WHEEL_ALT, ((p.R_FORK, 0), (-p.R_FORK, 0))), AL, "PL-H37 Altitude wheel, GT2 pulley 60 teeth")
    strut(up(p.W_PUL) * ring(10, 6, 0, p.L_NUT), "#e6dfc8", "PL-H38 Round nut M6 10 x 10")
    for i, sx in enumerate((1, -1)):
        q = (math.sin(math.radians(90 - 45 * sx)), math.cos(math.radians(90 - 45 * sx)), 0)
        strut(along(4, 10, 4.65 * q[0], 4.65 * q[1], p.W_BELT, q), DK, f"PL-H39 Set screw M4 x 10 altitude {i + 1}")
    strut(up(p.W_THIN) * nut(10, 6, p.H_THIN, 30), GR, "PL-H21 Thin nut M6")
    strut(up(p.W_PUL + p.WHEEL_ALT["h"]) * p04(), BL, "PL-P04 Slotted plate")
    for sx in (-1, 1):
        strut(bd.Pos(sx * p.R_FORK, 0, p.W_PUL + p.WHEEL_ALT["h"] + p.T_FORK) * lowhead(3, 8, 5.5, 2), ST, f"PL-H17 Screw M3 x 8 {sx}")
    strut(up(p.W_THIN + p.H_THIN) * spring_pile("12.5x6.2x0.7", p.N_SPR_ALT, p.N_SPR_ALT * (1.0 - p.S_SPR_ALT)), OR, "PL-H12 Disc springs altitude")
    strut(ring(p.AXK[1], 6.2, p.W_CEIL - p.AXK[2], p.W_CEIL), OR, "PL-H15 Needle bearing AXK0619 upper")
    strut(up(L) * b06(), A6, "PL-B06 Altitude bar")
    top, under = L + p.BAR["w"], L - p.BAR["w"] - p.H6
    strut(cyl(6, top - rod, top + p.ROD_TOP), ST, f"PL-H14 Threaded rod M6, {rod:g}, sawn to {rod + p.ROD_TOP:g}")
    strut(ring(12, 6.4, top, top + p.H_WASH), ST, "PL-H11 Washer M6 on top of the bar")
    strut(up(top + p.H_WASH) * nut(10, 6, p.H_LOCK), GR, "PL-H16 Lock nut M6 on top of the bar")
    strut(up(under) * nut(10, 6, p.H6), ST, "PL-H10 Nut M6 under the bar")
    if p.sleeve(rod):
        s = p05(p.sleeve(rod))
        strut(up(under - p.sleeve(rod)) * s, BL, s.label)
        strut(ring(12, 6.4, under - p.H_WASH, under), ST, "PL-H11 Washer M6 above the stop sleeve")
    strut(up(top - rod + 0.5) * nut(10, 6, p.H_LOCK), GR, "PL-H16 Stop nut M6")
    if mount:
        turn(T * (bd.Pos(0, p.S_RA, p.U_FL + 0.02) * cyl(64, 0, 19)), "#e4e4e0", "mount flange", "mount")
    return out


PARTS = dict(b01=b01, b02=b02, b03=b03, b04=b04, b05=b05, b06=b06, p04=p04, p05=lambda: p05(p.RODS[1][3]), p06=lambda: p05(p.RODS[2][3]))

if __name__ == "__main__":
    tot = 0
    for k, f in PARTS.items():
        s = f()
        b = s.bounding_box().size
        q = 2 if k == "b03" else 1
        m = s.volume * (ALU if k[0] == "b" else PETG) * q
        tot += m
        print(f"{s.label:32s} x{q}  {b.X:6.1f} x {b.Y:6.1f} x {b.Z:6.1f}   {m*1000:6.1f} g   solids {len(s.solids())}  valid {s.is_valid}")
    print(f"sum {tot:.3f} kg")
