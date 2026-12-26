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
    """T frame -> world. local x = X, local y = n, local z = u"""
    a = math.radians(lat)
    pl = bd.Plane(origin=(0, p.Y_P, p.Z_P), x_dir=(-1, 0, 0), z_dir=(0, math.cos(a), math.sin(a)))
    # x_dir -X with z = RA axis gives y = z x x : check n = up and away from the pole
    return pl.location


def frame_s(lat):
    """S frame -> world. local x = -X, local y = -v (south side), local z = w"""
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


# ---------------------------------------------------------------- machined parts
def b01():
    """Tripod plate, 8 mm with a centre boss of 6 mm. Outline under the cheeks, tongue to the south for the rod end"""
    x, yn, ys = p.X_B01, 40.0, -29.0
    c = 17.0
    s = prism([(-x, ys), (-x, yn - c), (-x + c, yn), (x - c, yn), (x, yn - c), (x, ys), (22, ys), (22, p.Y_AZ - 9.5), (-10, p.Y_AZ - 9.5), (-10, ys)], 0, p.T_B01)
    s = vert(s, lambda e: abs(e.length - p.T_B01) < 0.01, 5.0)
    s += cyl(p.D_BOSS, p.T_B01, p.T_B01 + p.H_BOSS)
    s -= cyl(10.5, -1, 20)
    n = hexa(14.9, p.Z_NUT38, 20)
    s -= bd.fillet(n.edges().filter_by(bd.Axis.Z), 1.5)
    for a in p.A_TRI:
        s -= cyl(p.TAP["M6"], -1, 9, p.R_TRI * math.cos(math.radians(a)), p.R_TRI * math.sin(math.radians(a)))
    for x, y in p.HOLD:
        s -= cyl(p.TAP["M6"], -1, 9, x, y)
    s -= cyl(p.TAP["M6"], -1, 9, p.X_PIN, p.Y_AZ)
    s.label = "PL-B01 Tripod plate"
    return s


def b02():
    """Azimuth plate"""
    xo = p.X_B02
    pts = [(-xo, 36), (-34, 48), (34, 48), (xo, 36), (xo, -29), (31, -29), (31, -22.5), (-31, -22.5), (-31, -29), (-xo, -29)]
    s = prism(pts, p.Z1, p.Z2)
    s = vert(s, lambda e: abs(e.length - p.T_B02) < 0.01, 3.0)
    s -= cyl(p.D_BORE, 0, 30)
    for x, y in p.HOLD:
        s -= slot(p.W_SLOT, p.slot_length(x, y), math.degrees(math.atan2(y, x)) + 90, 0, 30, x, y)
    for a in p.A_TRI[:2]:
        s -= cyl(p.D_WELL, 0, p.Z1 + p.H_WELL, p.R_TRI * math.cos(math.radians(a)), p.R_TRI * math.sin(math.radians(a)))
    for sx in (-1, 1):
        for y in p.Y_FOOT:
            s -= cyl(6.6, 0, 30, sx * p.X_FOOT, y)
            s -= cyl(11.0, 0, p.Z1 + 4.6, sx * p.X_FOOT, y)
    # two windows, north, beside the hold-down screw
    for sx in (-1, 1):
        w = prism([(sx * 13, 25), (sx * 13, 41), (sx * 31, 41), (sx * 31, 32), (sx * 24, 25)], 0, 30, 4.0)
        s -= w
    s.label = "PL-B02 Azimuth plate"
    return s


def cheek_profile():
    """(Y, Z) outline as a face in the plane x = 0"""
    P, B, r = (p.Y_P, p.Z_P), (p.Y_B, p.Z_B), p.R_END
    # tangent of the two circles on top
    a = math.atan2(P[1] - B[1], P[0] - B[0]) + math.pi / 2
    t = (r * math.cos(a), r * math.sin(a))
    n0, n1, zn = p.Y_AZ - 8.5, p.Y_AZ + 8.0, p.Z1 + p.LEG
    pts = [(P[0] + t[0], P[1] + t[1]), (B[0] + t[0], B[1] + t[1]), (B[0], B[1]), (B[0] - r, B[1]), (B[0] - r, 28.0), (n0, zn + 6), (n0, zn), (n1, zn),
           (n1, p.Z2), (P[0] + r, p.Z2), (P[0] + r, P[1]), P]
    f = poly([(y, z, 0) for y, z in pts])
    f += bd.Pos(*P) * bd.Circle(r)
    f += bd.Pos(*B) * bd.Circle(r)
    return f


def b03():
    """Cheek, two the same. Built for the west side: x from -X_OUT to -X_CHEEK"""
    f = cheek_profile()
    s = bd.extrude(f, p.T_CHEEK)                  # local x = Y, local y = Z, local z = thickness
    s = vert(s, lambda e: e.is_interior and abs(e.length - p.T_CHEEK) < 0.01 and e.geom_type == bd.GeomType.LINE and e.center().Y < 27, 3.0)
    for c in ((p.Y_P, p.Z_P), (p.Y_B, p.Z_B)):
        s -= cyl(p.TAP["M8"], -1, 20, *c)
    s -= cyl(p.D_PLAIN, -1, 20, p.Y_AZ, p.Z_AZ)
    for y0, y1 in ((-17.0, -2.5), (8.5, 21.5)):
        zt = lambda y: p.Z_B + p.R_END + (y - p.Y_B) * (p.Z_P - p.Z_B) / (p.Y_P - p.Y_B) - 8.5
        s -= prism([(y0, p.Z2 + 8), (y1, p.Z2 + 8), (y1, zt(y1)), (y0, zt(y0))], -1, 20, 4.0)
    pl = bd.Plane(origin=(-p.X_OUT, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    s = pl.location * s
    for y in p.Y_FOOT:
        s -= cyl(p.TAP["M6"], 0, p.Z2 + 17.5, -p.X_FOOT, y)
    s.label = "PL-B03 Cheek"
    return s


def b04():
    """Tilt plate, frame T: x = X, y = n, z = u"""
    h = p.T_TILT / 2
    e = p.N_A + 8.5
    pts = [(p.X_TILT, -8.5), (p.X_TILT, 13), (p.X_EAR, 34), (p.X_EAR, e), (13.8, e), (13.8, p.N_FORK), (-13.8, p.N_FORK), (-13.8, e), (-p.X_EAR, e), (-p.X_EAR, 34),
           (-p.X_TILT, 13), (-p.X_TILT, -8.5)]
    s = prism(pts, -h, h)
    s = vert(s, lambda q: abs(q.length - 2 * h) < 0.01, 4.0)
    for x, n in p.FLANGE:
        s -= cyl(5.5, -20, 20, x, p.S_RA + n)
        s -= cyl(9.4, -20, -h + 4.5, x, p.S_RA + n)
    for sx in (-1, 1):
        s -= cyl_x(p.TAP["M8"], sx * 40, sx * 10, p.N_A)
    s = seat(s, p.X_TILT, 5.0)
    s.label = "PL-B04 Tilt plate"
    return s


def b05():
    """Yoke with the window of the altitude wheel, frame S: x = X, y = v, z = w"""
    x, v, (f0, f1) = p.YK["x"], p.YK["v"], p.YK["floor"]
    s = box(-x, x, -v, v, f0, p.YK_TOP)
    w = box(-p.YK["win"], p.YK["win"], -30, 30, f1, f1 + p.WIN)
    s -= bd.fillet(w.edges().filter_by(bd.Axis.Y), 3.0)
    s = bd.chamfer([q for q in s.edges() if abs(q.length - 2 * x) < 0.1 and q.center().Z < 0], 3.0)
    s -= cyl(p.D_PLAIN, -30, 60)
    for sx in (-1, 1):                              # plain holes for the bracket of the altitude motor
        s -= bd.Pos(sx * p.X_YHOLE, 0, p.W_YHOLE) * bd.Rot(90, 0, 0) * bd.Cylinder(p.D_YHOLE / 2, 4 * v)
    s = seat(s, x, 5.0)
    s.label = "PL-B05 Yoke"
    return s


def b06():
    """Bar at joint A, the threaded rod is screwed into it. Frame: x = X, y = v, z = w"""
    b = p.BAR
    s = box(-b["x"], b["x"], -b["v"], b["v"], -b["w"], b["w"])
    s -= cyl(p.TAP["M6"], -30, 30)
    s = seat(s, b["x"], 5.0)
    s.label = "PL-B06 Altitude bar"
    return s


# ---------------------------------------------------------------- printed parts
def grip(r, z0, z1, n=16, d=1.4):
    s = cyl(2 * r, z0, z1)
    s = bd.chamfer(s.edges().filter_by(bd.GeomType.CIRCLE), 1.0)
    for i in range(n):
        a = 2 * math.pi * i / n
        s -= cyl(5.0, z0 - 1, z1 + 1, (r + 2.5 - d) * math.cos(a), (r + 2.5 - d) * math.sin(a))
    return s


def gear_pts(z, x, mod=1.0, thin=0.0, n=7, turn=0.0):
    """outline of a spur gear: involute flanks of 20 deg, profile shift x, each flank `thin` mm back, first tooth at `turn` deg. Straight below
    the base circle"""
    al = math.radians(20)
    r, rb = mod * z / 2, mod * z / 2 * math.cos(al)
    ra, rf = r + mod * (1 + x), r + mod * (x - 1.25)
    inv = lambda a: math.tan(a) - a
    half = lambda q: (math.pi / 2 + 2 * x * math.tan(al)) / z - thin / r + inv(al) - inv(math.acos(min(1.0, rb / q)))
    rs = [max(rb, rf + 0.05) + (ra - max(rb, rf + 0.05)) * i / (n - 1) for i in range(n)]
    o = []
    for i in range(z):
        c = 2 * math.pi * i / z + math.radians(turn)
        o += [(q * math.cos(c - half(q)), q * math.sin(c - half(q))) for q in [rf] + rs]
        o += [(q * math.cos(c + half(q)), q * math.sin(c + half(q))) for q in rs[::-1] + [rf]]
    return o


def gt2_pts(z):
    """outline of a GT2 pulley, 2 mm pitch, a little simplified: groove 0.75 deep, 1.40 wide at the outside"""
    r, o = z / math.pi - 0.254, []
    for i in range(z):
        c = 2 * math.pi * i / z
        for a, d in ((-0.70, 0), (-0.56, 0.30), (-0.42, 0.60), (-0.18, 0.75), (0.18, 0.75), (0.42, 0.60), (0.56, 0.30), (0.70, 0)):
            o.append(((r - d) * math.cos(c + a / r), (r - d) * math.sin(c + a / r)))
    return o


TEETH = True      # False: plain cylinders in place of the teeth, for the quick checks


def p01():
    """Altitude wheel, z = 0 just above the bearing and its washer. Nut 1 sits in the hexagon, from below. Twelve pilot holes for the clip.
    46 gear teeth: grip by hand, and gear for the motor kit. Chamfer of 1 mm on the lower rim: the corners R3 of the window are close"""
    z0, z1 = p.Z_WHEEL
    s = prism(gear_pts(p.GEAR["zw"], p.GEAR["xw"]), z0, z1) if TEETH else cyl(2 * p.R_WHEEL, z0, z1)
    s -= cyl(2 * p.R_WHEEL + 4, z0, z0 + 1.0) - bd.Pos(0, 0, z0 + 0.5) * bd.Cone(p.R_WHEEL - 1.0, p.R_WHEEL, 1.0)   # clear of the corners of the window
    s -= cyl(p.AXK[1] + 2.0, z0 - 1, 0)
    s -= hexa(p.AF6 + 0.2, -1, p.H6 - 0.1)
    s -= cyl(7.0, -9, 30)
    for i in range(12):
        a = math.radians(30 * i)
        s -= cyl(2.5, z1 - 8.0, 30, p.R_CLIP * math.cos(a), p.R_CLIP * math.sin(a))
    s.label = "PL-P01 Altitude wheel"
    return s


def p04():
    """Clip on the altitude wheel: it slides on nut 2 from the side and grips four of its flats, two screws M3 hold it. z = 0 on the wheel"""
    s = cyl(p.D_CLIP, 0, p.T_CLIP)
    h = p.AF6 / 2 + 0.08
    s -= prism([(40, -h), (40, h), (-h / math.sqrt(3), h), (-2 * h / math.sqrt(3), 0), (-h / math.sqrt(3), -h)], -1, 20)
    for i in (90, 270):
        a = math.radians(i)
        s -= cyl(3.4, -1, 20, p.R_CLIP * math.cos(a), p.R_CLIP * math.sin(a))
    s.label = "PL-P04 Nut clip"
    return s


def p02():
    """Azimuth knob, z = 0 on the side of the cheek. The head of the screw M6 (10 x 4) is glued in it. The thinner neck leaves room for
    the 13 mm spanner on the nut of the yoke cone. 48 belt teeth: grip by hand, and pulley for the motor kit"""
    s = (prism(gt2_pts(p.Z_KNOB), p.H_NECK, p.T_KNOB) if TEETH else cyl(2 * p.R_KNOB, p.H_NECK, p.T_KNOB)) + cyl(24.0, 0, p.H_NECK + 1)
    s -= hexa(p.AF6 + 0.2, -1, 4.2)
    s -= cyl(13.0, 4.2 + 1.2, 30)
    s -= hexa(p.AF6 + 0.2, -1, 30)
    s.label = "PL-P02 Azimuth knob"
    return s


def p03():
    """Centre ring between the boss of B01 and the bore of B02"""
    s = cyl(p.D_BORE, p.T_B01, p.T_B01 + 9.0) - cyl(p.D_BOSS, 0, 30)
    s.label = "PL-P03 Centre ring"
    return s


def p05(l):
    """Stop sleeve on the threaded rod, for the two longer rods. l: the whole stop, with one washer PL-H11 between the nut under the bar
    and the sleeve: the bare nut would crush the plastic when a motor runs into this stop"""
    s = cyl(13.0, 0, l - p.H_WASH) - cyl(6.8, -1, 60)
    s.label = "PL-P05 Short stop sleeve" if l < 25 else "PL-P06 Long stop sleeve"
    return s


def p15():
    """Ring under the rod end, round its two washers. The flat face of the rod end is 0.225 mm above it: the thread cannot roll the rod
    end round the azimuth screw when the knob turns the other way. Not wider: the neck of the rod end is lower than this face"""
    q = p.REST
    s = cyl(q["D"], 0, q["h"]) - cyl(q["d"], -1, 30)
    s.label = "PL-P15 Rod end ring"
    return s


# ---------------------------------------------------------------- bought parts, simplified
def hexscrew(d, l, af, k):
    """head from 0 to k, shank down to -l"""
    return hexa(af, 0, k) + cyl(d, -l, 0)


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


def rod_end(az):
    """female rod end M6 on the tripod plate, on the axis of the azimuth screw"""
    q = p.ROD
    s = cyl(q["D"], -q["C"] / 2, q["C"] / 2) + cyl_x(q["d"], -q["h"], -9) + cyl_x(13.0, -q["h"], -q["h"] + 5) + cyl(9.0, -q["B"] / 2, q["B"] / 2)
    s -= cyl(6.15, -20, 20)
    s -= cyl_x(6.0, -q["h"] - 1, -q["h"] + q["l"])
    return bd.Pos(p.X_PIN, p.Y_AZ, p.Z_AZ) * bd.Rot(0, 0, p.az_screw(az)[3]) * s


def cloth():
    """PTFE-coated glass cloth between B01 and B02: same holes as B02"""
    s = (b02() & box(-p.X_B01, p.X_B01, -29, 40, p.Z1, p.Z1 + p.T_FILM))
    s = bd.Compound(children=list(s)) if isinstance(s, (list, tuple)) else s
    return bd.Pos(0, 0, -p.T_FILM) * s


def lowhead(d, l, dk, k):
    return cyl(dk, 0, k) + cyl(d, -l, 0)


def assembly(lat=48.0, az=0.0, mount=False, only=None):
    """list of (shape, colour, group). Everything that turns in azimuth is turned by az (east = +)"""
    out = []

    def add(s, col, grp, name=None):
        if name:
            s.label = name
        s.color = bd.Color(col)
        out.append((s, grp))

    A1, A2, A3, A4 = "#8fb0d6", "#c9d6e2", "#a9cfa0", "#d9705f"
    ST, OR, BL = "#9aa0a6", "#d08a3c", "#35579a"
    # fixed on the tripod
    add(b01(), A1, "fixed")
    n = hexa(p.NUT38[0], p.Z_NUT38, p.Z_NUT38 + p.NUT38[1]) - cyl(8.5, 0, 30)
    add(n, ST, "fixed", "PL-H01 Nut 3-8 UNC")
    zb = p.T_B01 + 2 * p.H_WASH
    add(cyl(12, p.T_B01, zb, p.X_PIN, p.Y_AZ) - cyl(6.4, 0, 60, p.X_PIN, p.Y_AZ), ST, "fixed", "PL-H11 Washers M6 rod end")
    add(cyl(12, zb + 9.0, zb + 10.6, p.X_PIN, p.Y_AZ) - cyl(6.4, 0, 60, p.X_PIN, p.Y_AZ), ST, "fixed", "PL-H11 Washer M6 on the rod end")
    # hexagon head: under the altitude wheel there is no room for a key, but a flat spanner goes in from the south
    add(bd.Pos(p.X_PIN, p.Y_AZ, zb + 10.6) * hexscrew(6, 20, 10, 4), ST, "fixed", "PL-H02 Rod end screw M6 x 20")
    add(rod_end(az), "#d9d3c4", "fixed", "PL-H09 Rod end M6")
    add(bd.Pos(p.X_PIN, p.Y_AZ, p.T_B01) * p15(), BL, "fixed", "PL-P15 Rod end ring")
    add(p03(), BL, "fixed")
    # hold-down screws (fixed to B01)
    for i, (x, y) in enumerate(p.HOLD):
        z = p.Z2 + p.T_FILM
        add(cyl(18, p.Z2, z, x, y) - cyl(7.0, 0, 60, x, y), "#7a6a52", "fixed", f"PL-H13 PTFE disc hold-down no {i+1}")
        w = cyl(18, z, z + 1.6, x, y) - cyl(6.4, 0, 60, x, y)
        add(w, ST, "fixed", f"PL-H04 Washer 18 x 1.6 no {i+1}")
        hs = 5.1 - 3 * p.S_SPR_HOLD
        add(bd.Pos(x, y, z + 1.6) * spring_pile("12.5x6.2x0.7", 6, hs), OR, "fixed", f"PL-H12 Disc springs hold-down no {i+1}")
        zt = z + 1.6 + hs
        add(cyl(12, zt, zt + 1.6, x, y) - cyl(6.4, 0, 60, x, y), ST, "fixed", f"PL-H11 Washer M6 no {i+1}")
        q = hexscrew(6, 25, 10, 4) if i == 0 else lowhead(6, 25, 10, 6)     # the north one takes a spanner: no room there for a key
        add(bd.Pos(x, y, zt + 1.6) * q, ST, "fixed", f"PL-H{'19' if i == 0 else '03'} Hold-down screw M6 x 25 no {i+1}")
    rot = bd.Rot(0, 0, -az)

    def turn(s, col, grp, name=None):
        lab = s.label
        q = rot * s
        q.label = name or lab
        add(q, col, grp)

    turn(cloth(), "#7a6a52", "azimuth", "PL-H13 PTFE cloth")
    turn(b02(), A2, "azimuth")
    w = b03()
    turn(w, A3, "azimuth", "PL-B03 Cheek west")
    e = bd.mirror(w, bd.Plane.YZ)
    turn(e, A3, "azimuth", "PL-B03 Cheek east")
    for sx in (-1, 1):
        for i, y in enumerate(p.Y_FOOT):
            s = bd.Pos(sx * p.X_FOOT, y, p.Z1 + 4.6) * bd.Rot(180, 0, 0) * lowhead(6, 16, 10, 4)
            turn(s, ST, "azimuth", f"PL-H06 Foot screw {'W' if sx<0 else 'E'}{i+1}")
        for (y, z, x_tip, l) in ((p.Y_P, p.Z_P, p.X_TILT, p.L_CONE), (p.Y_B, p.Z_B, p.YK["x"], p.L_CONE)):
            c = bd.Pos(sx * x_tip, y, z) * bd.Rot(0, -90 * sx, 0) * cone_screw(l)
            turn(c, ST, "azimuth", f"PL-H07 Cone screw M8 {'W' if sx<0 else 'E'} {'pivot' if y>0 else 'yoke'}")
            nx = sx * (p.X_OUT + 2.0)
            turn(cyl_x(13.5, nx - 2.0, nx + 2.0, y, z) - cyl_x(7.9, nx - 3, nx + 3, y, z), ST, "azimuth", f"PL-H08 Thin nut M8 {'W' if sx<0 else 'E'} {'pivot' if y>0 else 'yoke'}")
    # azimuth drive: the screw turns with the knob and stays on the west cheek. It keeps the axis of the rod end, so it leans in the
    # hole of the cheek. The bearings stay flat on the cheek; the head touches its bearing on one edge, and the springs take the rest
    lean = p.az_screw(az)[4]
    hx, sl = -(p.X_OUT + p.X_CHEEK) / 2, abs(math.sin(math.radians(lean)))
    shift, wedge = 5.8 * sl, 6.25 * sl                          # radius of the head, radius of the springs
    on_screw = bd.Pos(hx, p.Y_AZ, p.Z_AZ) * bd.Rot(0, 0, lean) * bd.Pos(-hx - shift, -p.Y_AZ, -p.Z_AZ)
    xo, xi = -p.X_OUT, -p.X_CHEEK
    cx = lambda d, x0, x1, bore=6.4: cyl_x(d, x0, x1, p.Y_AZ, p.Z_AZ) - cyl_x(bore, x0 - 1, x1 + 1, p.Y_AZ, p.Z_AZ)
    hb = p.AXK[2]
    side = lambda x: bd.Pos(0, (x - hx) * math.tan(math.radians(lean)), 0)       # the bearings are free: they slide on the cheek with the screw
    turn(side(xo - hb / 2) * cx(p.AXK[1], xo - hb, xo, 6.2), OR, "azimuth", "PL-H15 Needle bearing azimuth outside")
    head = bd.Pos(xo - hb, p.Y_AZ, p.Z_AZ) * bd.Rot(0, -90, 0)
    turn(on_screw * head * hexscrew(6, p.L_AZ, 10, 4), ST, "azimuth", "PL-H18 Azimuth screw M6 x 40")
    turn(on_screw * head * bd.Pos(0, 0, 0.3) * p02(), BL, "azimuth", "PL-P02 Azimuth knob")
    hs = p.N_SPR_AZ * (1.0 - p.S_SPR_AZ)
    turn(side(xi + hb / 2) * cx(p.AXK[1], xi, xi + hb, 6.2), OR, "azimuth", "PL-H15 Needle bearing azimuth inside")
    turn(on_screw * bd.Pos(xi + hb + shift + wedge, p.Y_AZ, p.Z_AZ) * bd.Rot(0, 90, 0) * spring_pile("12.5x6.2x0.7", p.N_SPR_AZ, hs - shift - wedge), OR, "azimuth", "PL-H12 Disc springs 12.5 azimuth")
    turn(on_screw * bd.Pos(xi + hb + hs, p.Y_AZ, p.Z_AZ) * bd.Rot(0, 90, 0) * (hexa(10, 0, 6) - cyl(6, -1, 9)), ST, "azimuth", "PL-H16 Lock nut M6 azimuth")
    # tilting parts
    T, S = frame_t(lat), frame_s(lat)
    turn(T * b04(), A4, "tilt", "PL-B04 Tilt plate")
    for sx in (-1, 1):
        c = bd.Pos(sx * p.BAR["x"], p.N_A, 0) * bd.Rot(0, -90 * sx, 0) * cone_screw(p.L_CONE)
        turn(T * c, ST, "tilt", f"PL-H07 Cone screw M8 bar {sx}")
        nx = sx * (p.X_EAR + 2.0)
        turn(T * (cyl_x(13.5, nx - 2, nx + 2, p.N_A) - cyl_x(7.9, nx - 3, nx + 3, p.N_A)), ST, "tilt", f"PL-H08 Thin nut M8 bar {sx}")
    for i, (x, n) in enumerate(p.FLANGE):
        q = bd.Pos(x, p.S_RA + n, -p.T_TILT / 2 + 4.5) * bd.Rot(180, 0, 0) * lowhead(5, 16, 8.5, 5)
        turn(T * q, ST, "tilt", f"PL-H05 Flange screw M5 x 16 no {i+1}")
    # strut
    L = p.strut(lat)[0]
    turn(S * b05(), "#b99ad0", "strut", "PL-B05 Yoke")
    turn(S * (bd.Pos(0, 0, L) * b06()), "#e0b64f", "strut", "PL-B06 Altitude bar")
    l_screw = p.rod_length(lat)
    w_top = L + p.BAR["w"]
    turn(S * cyl(6, w_top - l_screw, w_top + p.ROD_TOP), ST, "strut", f"PL-H14 Threaded rod M6 x {l_screw:g}, sawn {l_screw + p.ROD_TOP:g} mm")
    turn(S * (cyl(12, w_top, w_top + p.H_WASH) - cyl(6.4, 0, 200)), ST, "strut", "PL-H11 Washer M6 on top of the bar")
    turn(S * (bd.Pos(0, 0, w_top + p.H_WASH) * (hexa(10, 0, p.H_LOCK) - cyl(6, -1, 9))), "#6f8f6a", "strut", "PL-H16 Lock nut M6 on top of the bar")
    turn(S * (bd.Pos(0, 0, L - p.BAR["w"] - 5.0) * (hexa(10, 0, 5) - cyl(6, -1, 9))), ST, "strut", "PL-H10 Nut M6 under the bar")
    f1 = p.YK["floor"][1]
    zw = f1 + p.H_PACK + 0.3
    turn(S * (cyl(19, f1, f1 + 4) - cyl(6.2, 0, 60)), OR, "strut", "PL-H15 Needle bearing AXK0619")
    turn(S * (cyl(12, f1 + 4, f1 + 5.6) - cyl(6.4, 0, 60)), ST, "strut", "PL-H11 Washer M6 altitude")
    turn(S * (bd.Pos(0, 0, zw) * p01()), BL, "strut", "PL-P01 Altitude wheel")
    turn(S * (bd.Pos(0, 0, f1 + p.H_PACK) * (hexa(10, 0, 5) - cyl(6, -1, 20))), ST, "strut", "PL-H10 Nut M6 altitude 1")
    turn(S * (bd.Pos(0, 0, zw + p.Z_WHEEL[1]) * p04()), "#d08a3c", "strut", "PL-P04 Nut clip")
    z2 = zw + p.Z_NUT2
    turn(S * (bd.Pos(0, 0, z2) * (hexa(10, 0, 5, rot=0) - cyl(6, -1, 20))), ST, "strut", "PL-H10 Nut M6 altitude 2")
    hs, zc = p.N_SPR_ALT * (1.0 - p.S_SPR_ALT), f1 + p.WIN
    turn(S * (bd.Pos(0, 0, z2 + 5.0) * spring_pile("12.5x6.2x0.7", p.N_SPR_ALT, hs)), OR, "strut", "PL-H12 Disc springs 12.5 altitude")
    turn(S * (cyl(18, zc - p.T_FILM - 1.6, zc - p.T_FILM) - cyl(6.4, 0, 90)), ST, "strut", "PL-H04 Washer 18 altitude")
    turn(S * (cyl(18, zc - p.T_FILM, zc) - cyl(7.0, 0, 90)), "#7a6a52", "strut", "PL-H13 PTFE disc altitude")
    for sx in (-1, 1):
        q = bd.Pos(0, sx * p.R_CLIP, zw + p.Z_WHEEL[1] + p.T_CLIP) * lowhead(3, 8, 5.5, 3)
        turn(S * q, ST, "strut", f"PL-H17 Clip screw M3 x 8 {sx}")
    if p.sleeve_length(lat):
        turn(S * (bd.Pos(0, 0, L - p.BAR["w"] - 5.0 - p.sleeve_length(lat)) * p05(p.sleeve_length(lat))), BL, "strut")
        zn = L - p.BAR["w"] - 5.0
        turn(S * (cyl(12, zn - p.H_WASH, zn) - cyl(6.4, zn - 5, zn + 5)), ST, "strut", "PL-H11 Washer M6 above the stop sleeve")
    w_tip = w_top - l_screw
    turn(S * (bd.Pos(0, 0, w_tip + 0.5) * (hexa(10, 0, 6) - cyl(6, -1, 9))), "#6f8f6a", "strut", "PL-H16 Stop nut M6")
    if mount:
        m = cyl(64, 0, 19)
        turn(T * (bd.Pos(0, p.S_RA, p.U_FL + 0.02) * m), "#e4e4e0", "mount", "mount flange")
    return out


PARTS = dict(b01=b01, b02=b02, b03=b03, b04=b04, b05=b05, b06=b06, p01=p01, p02=p02, p03=p03, p04=p04, p05=lambda: p05(p.RODS[1][3]), p06=lambda: p05(p.RODS[2][3]), p15=p15)

if __name__ == "__main__":
    tot = 0
    for k, f in PARTS.items():
        s = f()
        b = s.bounding_box().size
        rho = ALU if k[0] == "b" else PETG
        q = 2 if k == "b03" else 1
        m = s.volume * rho * q
        tot += m
        print(f"{s.label:32s} x{q}  {b.X:6.1f} x {b.Y:6.1f} x {b.Z:6.1f}   {m*1000:6.1f} g   solids {len(s.solids())}  valid {s.is_valid}")
    print(f"sum {tot:.3f} kg")
