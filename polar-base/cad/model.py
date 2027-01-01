#!/usr/bin/env python3
"""HEMY Polar Base: shape of every part and the assembly (build123d 0.13.0). Dimensions: params.py.
Designed and calculated only, never built or tested."""
import math

import build123d as bd

import params as p

ALU, STEEL, PETG = 2.70e-6, 7.85e-6, 1.27e-6   # kg/mm3


# ---------------------------------------------------------------- helpers
def poly(pts):
    return bd.make_face(bd.Polyline(*[bd.Vector(*q) for q in pts], close=True))


def prism(pts, z0, z1, r=0.0):
    """r: one radius for all the corners, or one for each point"""
    f = poly([(x, y, 0) for x, y in pts])
    if isinstance(r, (list, tuple)):
        for (x, y), q in zip(pts, r):
            if q:
                f = bd.fillet(min(f.vertices(), key=lambda k: math.dist((k.X, k.Y), (x, y))), q)
    elif r:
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
def outline_b01():
    """half of the outline of B01: square corners on the pole side, tapered to the tongue on the other one"""
    return [(p.X_PLATE, p.Y_N), (p.X_PLATE, p.X_PLATE - p.CUT), (p.X_TONGUE, p.X_TONGUE - p.CUT), (p.X_TONGUE, p.Y_TONGUE)]


def outline_b02():
    """half of the outline of B02, and the radius of each corner: cut corners on the pole side, two ears under the legs of the cheeks on the other one"""
    return [(p.CUT - p.Y_N, p.Y_N), (p.X_PLATE, p.CUT - p.X_PLATE), (p.X_PLATE, p.Y_EAR), (p.X_EAR2, p.Y_EAR), (p.X_EAR2 + p.Y_EAR - p.Y_S, p.Y_S)], [p.R_PLATE] * 3 + [p.R_EAR] * 2


def b01():
    """Tripod plate: a plate of 16 with a raised disc and a boss in its middle, the tongue for the azimuth nut on the south side. Everything from the top, but the
    under side of the tongue and the threads of the tripod. Then the hole of the clamp screw and the slit in the tongue"""
    b, z0, top = p.BOSS, p.Z_HEAD, p.BOSS["top"] + 1
    s = prism(both(outline_b01()), z0, p.Z_RING, p.R_PLATE)
    south = prism(both(outline_b01()), z0, p.Z_DISC, p.R_PLATE) & box(-p.X_TONGUE, p.X_TONGUE, -99, p.Y_S - 0.1, -99, 99)
    s = s + south - box(-99, 99, -99, p.Y_S - 1.0, z0 - 1, p.Z_TONGUE)
    s += cyl(p.D_DISC, 0, p.Z_DISC) + cyl(b["ledge"], 0, p.Z_BALL) + cyl(b["d"], 0, b["top"])
    s -= cyl(p.TAP["3/8"], z0 - 1, top) + cyl(p.D_TOP38, z0 + p.L_TAP38, top)
    for a in (30, 150, 270):
        s -= cyl(p.TAP["M3"], b["top"] - 8, top, b["r"] * math.cos(math.radians(a)), b["r"] * math.sin(math.radians(a)))
    for a in p.A_TRI:
        s -= cyl(p.TAP["M6"], z0 - 1, top, p.R_TRI * math.cos(math.radians(a)), p.R_TRI * math.sin(math.radians(a)))
    for x, y in p.HOLD:
        s -= cyl(p.TAP["M6"], z0 - 1, top, x, y)
    for x, y in p.FLAG_M3:
        s -= cyl(p.TAP["M3"], p.Z_RING - p.L_FLAG_M3, top, x, y)
    s -= cyl(p.D_BN + p.FIT, -1, 20, p.X_PIN, p.Y_NUT)
    s -= box(p.X_PIN + 5, 40, p.Y_CL - p.W_CL / 2, p.Y_CL + p.W_CL / 2, -1, 20)
    s -= prism([(p.NOTCH[0], -99), (40, -99), (40, p.NOTCH[1]), (p.NOTCH[0], p.NOTCH[1])], -1, 20, p.NOTCH[2])
    s -= bd.Pos(p.X_CL, 0, p.Z_CL) * bd.Rot(90, 0, 0) * (cyl(p.TAP["M4"], -p.Y_CL - 12, -p.Y_CL) + cyl(4.5, -p.Y_CL, 99))
    return one(s, "PL-B01 Tripod plate")


def b02():
    """Azimuth plate, flat, everything from below. Its whole under side is the track of the needle bearing"""
    pts, r = outline_b02()
    s = prism(both(pts), p.Z1, p.Z2, r + r[::-1])
    s -= cyl(p.LIP, 0, 40) + cyl(p.BALL[1] + p.FIT, 0, p.Z_BALL + p.BALL[2])
    for a in p.CLAMP_B["a"]:
        u, v = p.CLAMP_B["r"] * math.cos(math.radians(a)), p.CLAMP_B["r"] * math.sin(math.radians(a))
        s -= cyl(p.TAP["M3"], 0, 40, u, v) + cyl(p.CLAMP_B["d"], 0, p.Z_BALL + p.CLAMP_B["more"], u, v)
    for x, y in p.HOLD:
        s -= slot(p.W_SLOT, p.slot_length(x, y), math.degrees(math.atan2(y, x)) + 90, 0, 40, x, y)
    for sx in (-1, 1):
        for y in p.Y_FOOT:
            s -= cyl(6.6, 0, 40, sx * p.X_FOOT, y) + cyl(11.0, 0, p.Z1 + p.C_FOOT, sx * p.X_FOOT, y)
    for x, y in p.HOME_M3:
        s -= cyl(p.TAP["M3"], 0, 40, x, y)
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
    toe, leg, yn = (-53.0 - p.SHIFT, 8.9), -36.1 - p.SHIFT, P[0] + rp                                          # end of the leg, its north side, north end of the foot
    f = poly([(y, z, 0) for y, z in (u, v, B, tangent(toe, B, rb), toe, (leg, toe[1]), (leg, p.Z2), (yn, p.Z2), (yn, P[1]), P)])
    s = bd.extrude(f + bd.Pos(*P) * bd.Circle(rp) + bd.Pos(*B) * bd.Circle(rb), T)
    s = vert(s, lambda e: abs(e.length - T) < 0.01 and e.geom_type == bd.GeomType.LINE and math.dist((e.center().X, e.center().Y), (leg, p.Z2)) < 0.01, p.R_LEG)
    q, end = p.SLIT, yn + 1                                                                # clamp of the pivot bush: slit, nothing under its finger, screw
    s -= cyl(p.PIV["bush"] + p.FIT, -1, 20, *P) + box(P[0] - q["w"] / 2, P[0] + q["w"] / 2, q["low"] - 1, P[1], -1, 20)
    s -= box(P[0] - q["w"] / 2, 60, -20, q["low"], -1, 20)
    s -= along(4.5, end - P[0], end, q["zm"], T / 2, (-1, 0, 0)) + along(p.TAP["M4"], end - P[0] + 13.0, end, q["zm"], T / 2, (-1, 0, 0))
    s -= cyl(p.TAP["M8"], -1, 20, *B) + cyl(10.0 + p.FIT, -1, 20, p.Y_AZ, p.Z_AZ)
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
    """Tilt plate, frame T: x = -X of the base, y = n, z = u, 0 on the axis of the pivot: 7 below it, 9 above"""
    e, f = p.N_A + 8.0, p.X_FORK
    s = prism(both([(p.X_TILT, p.N_EDGE), (p.X_TILT, 39), (p.X_EAR, 48), (p.X_EAR, e), (f, e), (f, p.N_FORK)]), -p.U_LOW, p.U_FL, 4.0)
    s -= prism([(15, 27), (28.5, 27), (28.5, 36.5), (15, 50)], -20, 20, 4.0) + cyl(13.0, -20, 20, 0, p.S_RA)
    for x, n in p.FLANGE:
        s -= cyl(5.5, -20, 20, x, p.S_RA + n)
    for x, n in p.RIM:
        s -= cyl(6.6, -20, 20, x, p.S_RA + n)
    for sx in (-1, 1):
        s -= cyl_x(p.TAP["M8"], sx * 40, sx * (p.X_TILT - p.H_PIV)) + cyl_x(p.TAP["M8"], sx * 40, sx * 10, p.N_A)
    return one(s, "PL-B04 Tilt plate")


def b05(home=True):
    """Yoke, a rectangle with a rectangular window, frame S. At home: two threads M5 for the altitude motor"""
    x, v, (f0, f1) = p.YK["x"], p.YK["v"], p.YK["floor"]
    s = box(-x, x, -v, v, f0, p.YK_TOP)
    s = bd.chamfer(s.edges().filter_by(bd.Axis.Y), p.YK["c"])
    w = box(-p.YK["win"], p.YK["win"], -30, 30, f1, p.W_CEIL)
    s -= bd.fillet(w.edges().filter_by(bd.Axis.Y), p.YK["r"])
    s -= cyl(p.D_PLAIN, 12, 60) + cyl(p.D_FLOOR, -30, 12)
    if home:
        for x5 in p.YOKE_M5["x"]:
            s -= along(p.TAP["M5"], p.YOKE_M5["l"], x5, -v, p.YOKE_M5["w"], (0, 1, 0))
    return one(seat(s, x, p.SEAT_M), "PL-B05 Yoke")


def b06():
    """Bar at joint A, the threaded rod is screwed into it. Frame: x = X, y = v, z = w"""
    b = p.BAR
    s = box(-b["x"], b["x"], -b["v"], b["v"], -b["w"], b["w"]) - cyl(p.TAP["M6"], -30, 30)
    for x in (-p.BAR_M3["x"], p.BAR_M3["x"]):                             # the latitude scale
        s -= bd.Pos(x, -b["v"], 0) * bd.Rot(-90, 0, 0) * cyl(p.TAP["M3"], 0, p.BAR_M3["l"])
    return one(seat(s, b["x"], p.SEAT_M), "PL-B06 Altitude bar")


def shop():
    """the six parts as they are sent to the shop: lying flat, one corner at zero, without the cuts made at home"""
    out = {}
    for name, s in (("b01", b01()), ("b02", b02()), ("b03", cheek_flat()), ("b04", b04()), ("b05", bd.Rot(90, 0, 0) * b05(False)), ("b06", b06())):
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
MARKS = True      # False: the latitude scale without its marks, for the quick checks


def grips(q):
    """round grips for the finger, all round a crown of params.py. Left out in the quick checks: the crown is then a little larger"""
    if not TEETH:
        return []
    return [cyl(q["grip"], -5, 40, q["r"] * math.cos(2 * math.pi * (i + 0.5) / q["n"] - math.pi / 2), q["r"] * math.sin(2 * math.pi * (i + 0.5) / q["n"] - math.pi / 2)) for i in range(q["n"])]


def p04():
    """Crown on the hub of the altitude wheel: it slides on from the side and holds the thin nut by two flats, so both turn together. Two screws M4 in
    the threads of the hub, their key passes below the rim. A finger turns the rim. z = 0 on the toothed part of the pulley"""
    q, c = p.WHEEL_ALT, p.CROWN_ALT
    hh, r, top = q["hh"], q["hub"] / 2 + 0.1, q["hh"] + p.H_CLIP
    s = cyl(2 * r + 8, 0.3, top) + cyl(c["d"], *c["z"])
    for g in grips(c):
        s -= g
    s -= cyl(2 * r, -1, hh + 0.1) + box(-5.1, 5.1, -30, 5.8, 0, 30) + box(-r * 0.94, r * 0.94, -30, 0, -1, hh + 0.1)
    s -= cyl(13.6, top, 30) + box(-6.8, 6.8, -30, 0, top, 30)             # room for the disc springs
    for a in (45, 135):
        s -= along(4.4, 30, 0, 0, hh / 2, (math.cos(math.radians(a)), math.sin(math.radians(a)), 0))
    return one(s, "PL-P04 Altitude crown")


def p20():
    """Crown on the hexagon head of the azimuth screw, with the motors. z = 0 on the outer side of the azimuth wheel, outward. One screw M3 x 8 with
    a nut, on a flat of the head, keeps it from sliding off"""
    c = p.CROWN_AZ
    r, z0, z1 = c["d"] / 2, c["off"] + c["rim"], c["off"] + c["t"]
    s = cyl(c["d"], c["off"], z0) + bd.Pos(0, 0, z0) * bd.Cone(r, r - (z1 - z0), z1 - z0, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
    for g in grips(c):
        s -= g
    s -= hexa(c["af"], -1, 20)
    z, a = c["off"] + c["t"] / 2, c["af"] / 2
    s -= along(3.3, 30, 0, 0, z, (0, 1, 0)) + box(-3.1, 3.1, a + 7.8, 40, -1, 20) + box(-3.4, 3.4, a + 2.2, a + 4.3, z - 2.9, 20)
    return one(s, "PL-P20 Azimuth crown")


def az_wheel(az):
    """place of the azimuth wheel at this azimuth: z outward (west), 0 on the needle bearing. The screw leans a little in the cheek when the base turns"""
    hx, lean = -(p.X_OUT + p.X_CHEEK) / 2, p.az_screw(az)[4]
    on = bd.Pos(hx, p.Y_AZ, p.Z_AZ) * bd.Rot(0, 0, lean) * bd.Pos(-hx, -p.Y_AZ, -p.Z_AZ)
    return on * bd.Pos(-p.X_OUT - p.AXK8[2] - p.WHEEL_AZ["flange"] / 2 * math.sin(math.radians(abs(lean))) - 0.02, p.Y_AZ, p.Z_AZ) * bd.Rot(0, -90, 0)


def strut_gap(lat):
    """nut under the bar to the top of the yoke, mm: what the page, the board and the scale call the gap"""
    return p.strut(lat)[0] - p.BAR["w"] - p.H6 - p.YK_TOP


def p21(text=True):
    """Latitude scale, frame of the bar PL-B06: x, v (south = minus), w = 0 in its middle. Two screws M3 x 6 hold it on the south face of the bar. Read it where the
    top edge of the yoke crosses it: degrees on the west tongue, gap in mm on the east tongue. It is read, it carries nothing. Printed face down, no support"""
    q, b, c, f = p.SCALE, p.BAR, 0.1, p.SCALE["back"] - p.SCALE["t"]
    (x0, x1), face, y_ = q["x"], -b["v"] - c, lambda d, x, v0, v1: bd.Pos(x, v0, 0) * bd.Rot(-90, 0, 0) * cyl(d, 0, v1 - v0)
    s = box(-q["half"], q["half"], f, face, q["arm"][0], b["w"]) + box(-x1, x1, f, q["back"], *q["arm"])
    for x in (-p.BAR_M3["x"], p.BAR_M3["x"]):
        s -= y_(3.4, x, f - 1, face + 1) + y_(q["head"], x, f - 1, face - q["under"])
    for m_, l in zip((-1, 1), q["l"]):
        k_, e = q["back"], q["back"] - q["edge"]
        pts = [(m_ * x0, k_), (m_ * x1, k_), (m_ * x1, f), (m_ * (x0 + q["slope"]), f), (m_ * x0, e)]
        s += prism(pts, l, q["arm"][0] + 0.5)
    if text:
        for shape in scale_marks():
            s -= shape
    return one(s, "PL-P21 Latitude scale")


def scale_marks(deep=0.4):
    """the ticks lie in the slope of the inner edges; every 5 deg or 10 mm a number"""
    q, out = p.SCALE, []
    x0, f = q["x"][0], q["back"] - q["t"]
    ang, zero = math.degrees(math.atan2(q["t"] - q["edge"], q["slope"])), -p.BAR["w"] - p.H6

    def tick(side, w, l, h=0.45):
        pl = bd.Plane(origin=(side * x0, q["back"] - q["edge"], w), x_dir=(side * math.cos(math.radians(ang)), -math.sin(math.radians(ang)), 0), z_dir=(0, 0, 1))
        out.append(pl.location * bd.Pos(0.6, 0, 0) * bd.Box(l, 2 * deep, h, align=(bd.Align.MIN, bd.Align.CENTER, bd.Align.CENTER)))

    def word(t, size, x, w):
        pl = bd.Plane(origin=(x, f, w), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
        out.append(bd.extrude(pl * bd.Text(t, font_size=size, font="Arial", font_style=bd.FontStyle.BOLD), amount=-deep))

    for lat in range(31, 61):
        tick(-1, zero - strut_gap(lat), 2.1 if lat % 5 == 0 else 1.4)
        if lat % 5 == 0:
            word(str(lat), 3.5, -(x0 + 5.1), zero - strut_gap(lat))
    for g in range(0, 37):
        tick(1, zero - g, 2.1 if g % 5 == 0 else 1.4)
        if g % 10 == 0:
            word(str(g), 3.5, x0 + 5.1, zero - g - (0.6 if g == 0 else 0))
    w = sum(q["arm"]) / 2
    word("LAT", 4.2, -20.5, w)
    word("mm", 4.2, 20.5, w)
    return out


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


def pulley(q):
    """GT2 pulley, z = 0 on its flat face, hub on the other side with two threads M4. The bore of 5 is tapped M6 at home"""
    a, h = (q["h"] - q["slot"]) / 2, q["h"]
    s = cyl(q["flange"], 0, a) + cyl(q["flange"], h - a, h)
    s += prism(gt2_pts(q["z"]), a - 0.1, h - a + 0.1) if TEETH else cyl(q["od"], a - 0.1, h - a + 0.1)
    s += cyl(q["hub"], h - 0.1, h + q["hh"])
    s -= cyl(6.0 if q["bore"] == 5.0 else q["bore"], -1, 40)
    for a in (45, 135):
        s -= along(p.TAP["M4"], 20, 0, 0, h + q["hh"] / 2, (math.cos(math.radians(a)), math.sin(math.radians(a)), 0))
    return s


def nested_pile(name, pairs, n, h):
    """disc springs: pairs in series, in each one n springs one in the other. Every second one is turned round"""
    De, Di, t, h0 = p.SPR[name]
    if not TEETH:                                                                # the quick checks: one plain ring
        return ring(De, Di, 0.05, h - 0.05)
    s, one_ = bd.Part(), h / pairs
    for i in range(pairs):
        q = nested_springs(name, n, one_)
        s += bd.Pos(0, 0, i * one_) * (q if i % 2 == 0 else bd.Pos(0, 0, one_) * bd.Rot(180, 0, 0) * q)
    return s


def barrel_nut(az):
    """barrel nut M8, 12 x 40, sawn shorter. It turns in its bush in B01 with the azimuth screw"""
    s = cyl(p.D_NUT, *p.H_NUT) - cyl_x(p.TAP["M8"], -20, 20, 0, p.Z_AZ)
    s -= box(-20, -p.CNT["flat"], -20, 20, p.Z_AZ + p.CNT["low"], 60)           # the flat, filed at home
    return bd.Pos(p.X_PIN, p.Y_NUT, 0) * bd.Rot(0, 0, p.az_screw(az)[3]) * s


def nested_springs(name, n, h):
    """n disc springs one in the other, all the same way, the small edge at z = 0"""
    D, d, t, h0 = p.SPR[name]
    k = h - n * t                                                                # what is left of the cone
    f = poly([(d / 2, 0, 0), (D / 2, k, 0), (D / 2, h, 0), (d / 2, h - k, 0)])
    return bd.revolve(bd.Plane.XZ.location * f, bd.Axis.Z)


def p22():
    """Clip of the counter nut: it slides over the nut, and its two set screws M3 stand on the tripod plate. A third one blocks the nut in it. Lies in the frame of the barrel nut: x along
    the azimuth screw, east +, z = 0 on the axis of the screw. Its open side, toward the barrel nut, is the side on the printer"""
    c, (x0, x1) = p.CLIP22, p.counter_nut()
    a, b, e = x0 - c["lip"], x1 - 0.3, x0 - c["back"] - 2.0                      # back of the ring, open side, end of the ears
    s = cyl_x(c["d"], a, b) - box(a - 1, x0 - 0.3, 4.9, 20, c["z"][1], 20) - box(a - 1, x0 - 0.3, -20, -4.9, c["z"][1], 20)      # room for the key of the set screws
    g, x, r, w = c["grip"]
    s += bd.Rot(g, 0, 0) * box(a, b, 7.0, r, -w / 2, w / 2) - box(a - 1, x0 - 0.3, 0, 8.4, c["z"][1], 20)
    ears = box(e, b, 4.4, c["ear"], *c["z"]) + box(e, b, -c["ear"], -4.4, *c["z"])
    s += ears - cyl_x(2 * c["free"], e - 1, x0 - 0.3)
    s -= bd.Pos(x0, 0, 0) * bd.Rot(0, 90, 0) * (hexa(c["af"], 0, 20) + hexa(c["af"], 0, 20, rot=30))
    s -= cyl_x(c["bore"], -40, 0)
    for y in (-c["y"], c["y"]):
        s -= cyl(p.TAP["M3"], -30, 30, x0 - c["back"], y)
    s -= bd.Pos(x0 + x, 0, 0) * bd.Rot(g, 0, 0) * bd.Rot(-90, 0, 0) * cyl(p.TAP["M3"], 5.0, 30)
    return one(s, "PL-P22 Counter nut clip")


def counter_nut(az):
    """list of (shape, colour, name): the counter nut with its springs and its clip, in place"""
    put = bd.Pos(p.X_PIN, p.Y_NUT, p.Z_AZ) * bd.Rot(0, 0, p.az_screw(az)[3])
    q, c, (x0, x1), h = p.CNT, p.CLIP22, p.counter_nut(), p.nested_height()
    east, z = bd.Rot(0, -90, 0), p.Z_DISC - p.Z_AZ                      # z of a part points to the west
    out = [(bd.Pos(-q["flat"], 0, 0) * east * nested_springs("16x8.2x0.9", q["n"], h), "#d08a3c", "PL-H25 Disc springs 16 counter nut"),
           (ring_x(16.0, 8.4, x1, x1 + q["wash"]), "#9aa0a6", "PL-H50 Washer M8 counter nut"),
           (bd.Pos(x0, 0, 0) * bd.Rot(0, 90, 0) * nut(13, 8, q["nut"]), "#6f8f6a", "PL-H08 Thin nut M8 counter nut"),
           (p22(), "#35579a", "PL-P22 Counter nut clip")]
    for i, y in enumerate((-c["y"], c["y"])):
        s = cyl(3.0, z, z + c["l"], x0 - c["back"], y) - hexa(1.5, z + c["l"] - 1.5, z + 9, x0 - c["back"], y)
        out.append((s, "#9aa0a6", f"PL-H49 Set screw M3 x 5 counter nut {i + 1}"))
    r, x = c["grip"][0], x0 + c["grip"][1]
    g = 6.5 / math.cos(math.radians(r)) + 1.5 * math.tan(math.radians(abs(r)))         # the edge of its tip touches a flat of the nut
    s = cyl(3.0, g, g + c["l"]) - hexa(1.5, g + c["l"] - 1.5, g + 9)
    out.append((bd.Pos(x, 0, 0) * bd.Rot(r, 0, 0) * bd.Rot(-90, 0, 0) * s, "#9aa0a6", "PL-H49 Set screw M3 x 5 counter nut 3"))
    return [(put * s, col, n) for s, col, n in out]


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
    d, D, h = p.RING
    add(ring(D, d, p.Z_RING, p.Z_RING + 1), ST, "fixed", "PL-H51 Needle bearing AXK7095 lower washer")
    add(ring(D - 1, d + 1, p.Z_RING + 1, p.Z1 - 1), OR, "fixed", "PL-H51 Needle bearing AXK7095 cage")
    turn(ring(D, d, p.Z1 - 1, p.Z1), ST, "PL-H51 Needle bearing AXK7095 upper washer")
    d, D, h = p.BALL
    ri, ro = 13.6, 14.9
    add(ring(2 * ri, d, p.Z_BALL, p.Z_BALL + h), OR, "fixed", "PL-H23 Ball bearing 6705 inner ring")
    turn(ring(D, 2 * ro, p.Z_BALL, p.Z_BALL + h), OR, "PL-H23 Ball bearing 6705 outer ring")
    for i, a in enumerate((30, 150, 270)):
        x, y = p.BOSS["r"] * math.cos(math.radians(a)), p.BOSS["r"] * math.sin(math.radians(a))
        z = p.Z_BALL + h
        add(cyl(7, z, z + 0.5, x, y) - cyl(3.2, 0, 60, x, y), ST, "fixed", f"PL-H42 Washer M3 inner {i + 1}")
        add(bd.Pos(x, y, z + 0.5) * lowhead(3, 6, 5.7, 1.65), ST, "fixed", f"PL-H47 Button screw M3 x 6 inner {i + 1}")
    for i, a in enumerate(p.CLAMP_B["a"]):
        x, y, z = p.CLAMP_B["r"] * math.cos(math.radians(a)), p.CLAMP_B["r"] * math.sin(math.radians(a)), p.Z_BALL
        turn(cyl(7, z - 0.5, z, x, y) - cyl(3.2, 0, 60, x, y), ST, f"PL-H42 Washer M3 outer {i + 1}")
        turn(bd.Pos(x, y, z - 0.5) * bd.Rot(180, 0, 0) * lowhead(3, 6, 5.7, 1.65), ST, f"PL-H47 Button screw M3 x 6 outer {i + 1}")
    add(barrel_nut(az), A6, "fixed", "PL-H26 Barrel nut M8")
    for s, col, name in counter_nut(az):
        add(s, col, "fixed", name)
    add(bd.Pos(p.X_PIN, p.Y_NUT, p.Z_TONGUE) * ring(p.D_BN, p.D_NUT, 0, 10.0), PT, "fixed", "PL-H43 Bush SF-1 12 x 14 x 10 azimuth nut")
    add(bd.Pos(p.X_CL, p.NOTCH[1], p.Z_CL) * bd.Rot(90, 0, 0) * lowhead(4, 16, 7.6, 2.2), ST, "fixed", "PL-H28 Clamp screw M4 x 16 azimuth nut")
    for i, (x, y) in enumerate(p.HOLD):
        z, hs = p.Z2 + p.T_FILM, p.hold_pile()
        zt = z + p.H_WASH + hs
        add(cyl(18, p.Z2, z, x, y) - cyl(7.0, 0, 60, x, y), PT, "fixed", f"PL-H13 PTFE disc hold-down no {i + 1}")
        add(cyl(18, z, z + p.H_WASH, x, y) - cyl(6.4, 0, 60, x, y), ST, "fixed", f"PL-H04 Washer 18 x 1.2 no {i + 1}")
        add(bd.Pos(x, y, z + p.H_WASH) * nested_pile("12.5x6.2x0.7", p.N_SPR_HOLD, p.N_NEST, hs), OR, "fixed", f"PL-H12 Disc springs hold-down no {i + 1}")
        for j in range(p.N_WASH_HOLD):
            w0 = zt + j * p.H_WASH
            add(cyl(12, w0, w0 + p.H_WASH, x, y) - cyl(6.4, 0, 60, x, y), ST, "fixed", f"PL-H11 Washer M6 hold-down no {i + 1}" + ("abcd"[j] if p.N_WASH_HOLD > 1 else ""))
        q = hexscrew(6, p.L_HOLD, 10, 4) if i == 0 else lowhead(6, p.L_HOLD, 10, 6)     # the north one takes a spanner: no room there for a key. The two others take a key: no room for a spanner beside the cheeks
        add(bd.Pos(x, y, zt + p.N_WASH_HOLD * p.H_WASH) * q, ST, "fixed", f"PL-H{'19' if i == 0 else '03'} Hold-down screw M6 x {p.L_HOLD:.0f} no {i + 1}")

    # ---- azimuth plate and cheeks
    turn(b02(), A2, "PL-B02 Azimuth plate")
    w = b03()
    turn(w, A3, "PL-B03 Cheek west")
    turn(bd.mirror(w, bd.Plane.YZ), A3, "PL-B03 Cheek east")
    for sx, side in ((-1, "W"), (1, "E")):
        for i, y in enumerate(p.Y_FOOT):
            turn(bd.Pos(sx * p.X_FOOT, y, p.Z1 + p.C_FOOT) * bd.Rot(180, 0, 0) * lowhead(6, p.L_FOOT, 10, 4), ST, f"PL-H06 Foot screw M6 x 12 {side}{i + 1}")
        l = p.L_CONE_W if sx < 0 else p.L_CONE
        turn(bd.Pos(sx * p.YK["x"], p.Y_B, p.Z_B) * bd.Rot(0, -90 * sx, 0) * cone_screw(l), ST, f"PL-H07 Cone screw M8 {side} yoke")
        turn(ring_x(13.5, 7.9, sx * p.X_OUT, sx * (p.X_OUT + 4.0), p.Y_B, p.Z_B), ST, f"PL-H08 Thin nut M8 {side} yoke")

    # ---- azimuth drive. The screw leans a little in the cheek when the base turns; the bearings stay flat on it
    xo, xi, hx, Y, Z = -p.X_OUT, -p.X_CHEEK, -(p.X_OUT + p.X_CHEEK) / 2, p.Y_AZ, p.Z_AZ
    lean = p.az_screw(az)[4]
    sl = math.sin(math.radians(abs(lean)))
    turn(ring_x(10.0, 8.2, hx - 4.0, hx + 4.0, Y, Z), PT, "PL-H24 Bush SF-1 8 x 10 x 8 cheek")      # loose in the hole, 1 mm below each face: the two bearings keep it in
    turn(ring_x(p.AXK8[1], 8.2, xo - p.AXK8[2], xo, Y, Z), OR, "PL-H36 Needle bearing AXK0821")
    turn(ring_x(p.F816[1], 8.2, xi, xi + p.F816[2], Y, Z), OR, "PL-H30 Thrust bearing F8-16M")
    on = bd.Pos(hx, Y, Z) * bd.Rot(0, 0, lean) * bd.Pos(-hx, -Y, -Z)
    wheel = az_wheel(az)
    flip = bd.Pos(0, 0, p.WHEEL_AZ["h"] + p.WHEEL_AZ["hh"]) * bd.Rot(180, 0, 0)                               # its hub is on the side of the cheek
    turn(wheel * flip * pulley(p.WHEEL_AZ), AL, "PL-H41 Azimuth wheel, GT2 pulley 60 teeth")
    turn(wheel * bd.Pos(0, 0, p.WHEEL_AZ["h"] + p.WHEEL_AZ["hh"]) * hexscrew(8, p.L_AZ, 13.0, p.K8), ST, "PL-H18 Azimuth screw M8 x 90")
    t, h0 = p.SPR["16x8.2x0.9"][2:]
    hs, wedge, x = p.N_SPR_AZ * (t + h0 - p.S_SPR_AZ), 8.0 * sl, xi + p.F816[2]
    turn(on * bd.Pos(x + wedge, Y, Z) * bd.Rot(0, 90, 0) * spring_pile("16x8.2x0.9", p.N_SPR_AZ, hs - wedge), OR, "PL-H25 Disc springs 16 azimuth")
    turn(on * bd.Pos(x + hs, Y, Z) * bd.Rot(0, 90, 0) * nut(13, 8, 8.0), GR, "PL-H31 Lock nut M8 azimuth")

    # ---- altitude pivot
    pv, c = bd.Pos(0, p.Y_P, p.Z_P), p.PIV
    for sx, side in ((-1, "W"), (1, "E")):
        x0, x1 = p.X_TILT, p.X_TILT + c["l"]
        q = cyl_x(c["d"], sx * x0, sx * x1) + cyl_x(8.0, sx * (x0 - c["b"]), sx * x0) + cyl_x(c["dk"], sx * x1, sx * (x1 + c["k"]))
        q -= bd.Pos(sx * (x1 + c["k"]), 0, 0) * bd.Rot(0, -90 * sx, 0) * hexa(5, -1, 4)
        turn(pv * q, DK, f"PL-H44 Shoulder screw 10 x 12, M8 {side}")
        turn(pv * ring_x(c["bush"], c["d"], sx * p.X_CHEEK, sx * p.X_OUT), PT, f"PL-H46 Bush SF-1 10 x 12 x 10 pivot {side}")
        turn(pv * ring_x(16.0, 10.2, sx * p.X_TILT, sx * p.X_CHEEK), ST, f"PL-H45 Shim ring 10 x 16 x 1 {side}")
        turn(bd.Pos(sx * p.X_FOOT, p.Y_P + p.R_P, p.SLIT["zm"]) * bd.Rot(-90, 0, 0) * lowhead(4, 16, 7.6, 2.2), ST, f"PL-H28 Clamp screw M4 x 16 pivot {side}")

    # ---- tilting parts
    T, S, h = frame_t(lat), frame_s(lat), p.U_LOW
    tilt = lambda s, col, name: turn(T * s, col, name, "tilt")
    tilt(b04(), A4, "PL-B04 Tilt plate")
    for sx in (-1, 1):
        tilt(bd.Pos(sx * p.BAR["x"], p.N_A, 0) * bd.Rot(0, -90 * sx, 0) * cone_screw(p.L_CONE), ST, f"PL-H07 Cone screw M8 bar {sx}")
        tilt(ring_x(13.5, 7.9, sx * p.X_EAR, sx * (p.X_EAR + 4.0), p.N_A), ST, f"PL-H08 Thin nut M8 bar {sx}")
    for i, (x, n) in enumerate(p.FLANGE):
        tilt(bd.Pos(x, p.S_RA + n, -h - p.H_WASH5) * bd.Rot(180, 0, 0) * lowhead(5, p.L_FLANGE, 8.5, 5), ST, f"PL-H05 Flange screw M5 x 25 no {i + 1}")
        tilt(bd.Pos(x, p.S_RA + n, 0) * ring(9.0, 5.3, -h - p.H_WASH5, -h), ST, f"PL-H52 Two washers M5, 9 x 1 flange screw {i + 1}")
    if rim:
        for (x, n), side in zip(p.RIM, "EW"):
            tilt(bd.Pos(x, p.S_RA + n, -h - 2 * p.H_WASH) * bd.Rot(180, 0, 0) * lowhead(6, p.L_FLANGE, 10, 6), "#e08a00", f"PL-H35 Rim screw M6 x 25 {side}")
            tilt(bd.Pos(x, p.S_RA + n, 0) * ring(12.0, 6.4, -h - 2 * p.H_WASH, -h), ST, f"PL-H11 Two washers M6 rim screw {side}")

    # ---- yoke, altitude wheel, threaded rod
    strut = lambda s, col, name: turn(S * s, col, name, "strut")
    up = lambda w: bd.Pos(0, 0, w)
    L, rod, f1 = p.strut(lat)[0], rod or p.rod_length(lat), p.YK["floor"][1]
    strut(b05(), A5, "PL-B05 Yoke")
    strut(ring(p.AXK[1], 6.2, f1, p.W_PUL), OR, "PL-H15 Needle bearing AXK0619 lower")
    strut(up(p.W_PUL) * pulley(p.WHEEL_ALT), AL, "PL-H37 Altitude wheel, GT2 pulley 80 teeth")
    strut(up(p.W_THIN) * nut(10, 6, p.H_THIN, 30), GR, "PL-H21 Thin nut M6")
    strut(up(p.W_PUL + p.WHEEL_ALT["h"]) * p04(), BL, "PL-P04 Altitude crown")
    for i, a in enumerate((45, 135)):
        q = (math.cos(math.radians(a)), math.sin(math.radians(a)), 0)
        r = p.WHEEL_ALT["hub"] / 2 + 4.1
        z = p.W_PUL + p.WHEEL_ALT["h"] + p.WHEEL_ALT["hh"] / 2
        strut(along(4, 10, (r - 10) * q[0], (r - 10) * q[1], z, q) + along(7.0, 2.8, r * q[0], r * q[1], z, q), ST, f"PL-H48 Low head screw M4 x 10 clip {i + 1}")
    strut(up(p.W_THIN + p.H_THIN) * spring_pile("12.5x6.2x0.7", p.N_SPR_ALT, p.N_SPR_ALT * (1.0 - p.S_SPR_ALT)), OR, "PL-H12 Disc springs altitude")
    strut(ring(p.AXK[1], 6.2, p.W_CEIL - p.AXK[2], p.W_CEIL), OR, "PL-H15 Needle bearing AXK0619 upper")
    strut(up(L) * b06(), A6, "PL-B06 Altitude bar")
    strut(up(L) * p21(MARKS), BL, "PL-P21 Latitude scale")
    for i, x in enumerate((-p.BAR_M3["x"], p.BAR_M3["x"])):
        strut(up(L) * bd.Pos(x, -p.BAR["v"] - 0.1 - p.SCALE["under"], 0) * bd.Rot(90, 0, 0) * lowhead(3, 6, 5.7, 1.65), ST, f"PL-H47 Button screw M3 x 6 scale {i + 1}")
    top, under = L + p.BAR["w"], L - p.BAR["w"] - p.H6
    strut(cyl(6, top - rod, top + p.ROD_TOP), ST, f"PL-H14 Threaded rod M6 x {rod + p.ROD_TOP:g}, name {rod:g}")
    strut(ring(12, 6.4, top, top + p.H_WASH), ST, "PL-H11 Washer M6 on top of the bar")
    strut(up(top + p.H_WASH) * nut(10, 6, p.H_LOCK), GR, "PL-H16 Lock nut M6 on top of the bar")
    strut(up(under) * nut(10, 6, p.H6), ST, "PL-H10 Nut M6 under the bar")
    w = under                                                                    # the high stop: nuts locked under the nut of the bar, steel on the yoke
    for i in range(p.STOP_NUTS[rod][0]):
        if i < p.STOP_NUTS[rod][1]:
            w -= p.H_WASH
            strut(ring(12, 6.4, w, w + p.H_WASH), ST, f"PL-H11 Washer M6 of the stop {i + 1}")
        w -= p.H6
        strut(up(w) * nut(10, 6, p.H6), ST, f"PL-H10 Nut M6 of the stop {i + 1}")
    strut(up(top - rod + 0.5) * nut(10, 6, p.H_LOCK), GR, "PL-H16 Stop nut M6")
    if mount:
        turn(T * (bd.Pos(0, p.S_RA, p.U_FL + 0.02) * cyl(64, 0, 19)), "#e4e4e0", "mount flange", "mount")
    return out


PARTS = dict(b01=b01, b02=b02, b03=b03, b04=b04, b05=b05, b06=b06, p04=p04, p21=p21, p22=p22)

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
