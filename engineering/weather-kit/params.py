"""Dimensions of the antenna carrier and of the mast head. mm, kg. No CAD library needed.
Carrier frame: x = axis of the mount (elevation axis, outward = -x), t = pointing direction, u = across (up at elevation 0), origin on the elevation axis.
World at elevation 0, pointing to -Y (this side puts the sockets of the saddle DOWN): X = x, Y = -t, Z = 70 + u.
Source of a figure: M maker's page or manual, 3D measured on the mount, C calculated, S standard design, E estimated."""
ZE = 70.0
SEAT = -78.5                                   # 3D floor of the saddle groove
BAR = dict(L=200.0, thick=14.0, w0=43.5, w1=36.5, m=0.30)      # M length and thickness (TSO-PS20), E width and mass
P80 = dict(h=80.0, w=40.0, kg_m=2.7)           # M section 40x80L slot 8, E mass per metre
P40 = dict(h=40.0, w=40.0, kg_m=1.5)
CL = dict(L1=71.0, L2=52.0, H=58.0, W=30.0)    # M DIN 3015-1 size 5
TUBE = dict(D=40.0, e=2.0, kg_m=0.645)         # M 40x2, C mass
GAP = 8.0                                      # E antenna clamp: tube surface to boom surface
# --- light pair: Diamond A144S5R + A430S10R2, held at their centre of gravity, elements parallel to the elevation axis
def squeeze(p, L, a, b): return [a + (L - a - b) * q / p[-1] for q in p]
D2 = dict(name='A144S5R', L=950.0, boom=20.0, m=0.63, A=0.10, half_x=545.0,        # M length, longest element, mass, wind area; E boom
          pos=squeeze([0, 290, 425, 890, 1380], 950, 20, 20),                                                    # S DK7ZB 5 elements, squeezed to the maker's boom
          len=[1090.0] + [round(l * 1090 / 1028) for l in (1014, 960, 945, 920)], dia=[9.4, 12.7, 9.4, 9.4, 9.4])          # M longest and diameters, S the others
D70 = dict(name='A430S10R2', L=1190.0, boom=16.0, m=0.64, A=0.07, half_x=185.0,    # M length, width 370, mass, wind area; E boom
           pos=squeeze([0, 145, 200, 375, 625, 910, 1200, 1485, 1770, 1985], 1190, 20, 20),                       # S DK7ZB 10 elements, squeezed
           len=[370.0] + [round(l * 370 / 335) for l in (323, 302, 291, 285, 282, 279, 279, 283, 279)], dia=[6.4] * 10)
# --- better pair: WiMo X-Quad 2 m and 70 cm, held behind the reflector, elements as an X
X2 = dict(name='X-Quad 2m 18010', L=1460.0, boom=20.0, m=2.3, F160=74.0, H=730.0, frame=700.0, rad=330.0,        # M length, height, mass, wind load at 160 km/h; E frame, strips and positions (maker's photo)
          pos=[80, 590, 870, 1150, 1435], strip=(8.0, 3.0))
X70 = dict(name='X-Quad 70cm 18011', L=1270.0, boom=20.0, m=1.6, F160=48.0, H=220.0, frame=210.0, rad=165.0,
           pos=[70, 290, 440, 600, 760, 920, 1085, 1250], strip=(6.0, 3.0))
# --- layouts
def layout(kind):
    """2 m antenna on the side of the mount (less offset, less torque), 70 cm antenna on the outer side of the cross tube (its elements must pass beside the mast). Positions along x, t, u with the centre of gravity of everything that turns on the elevation axis"""
    p, a, b = (P80, D2, D70) if kind == 'light' else (P40, X2, X70)
    out = SEAT - BAR['thick']; xt = out - p['h'] - CL['H'] / 2; xa = xt + TUBE['D'] / 2 + GAP + a['boom'] / 2; xb = xt - TUBE['D'] / 2 - GAP - b['boom'] / 2
    sep, LT = (1100.0, 1200.0) if kind == 'light' else (1300.0, 1400.0)
    mcl = 0.167 + 0.05; mac = 0.10 if kind == 'light' else 0.0               # saddle clamp with its screws; clamp of each antenna (X-Quad: inside the maker's mass)
    ma, mb, mt = a['m'] + mac, b['m'] + mac, TUBE['kg_m'] * LT / 1000
    c = -(ma - mb) * sep / 2 / (ma + mb + mt); ua, ub = c + sep / 2, c - sep / 2
    if kind == 'light': tc, t0, t1 = 0.0, -100.0, 100.0; ga = gb = None
    else:
        ga, gb = 0.48 * a['L'], 0.48 * b['L']                                 # E centre of gravity from the rear end
        tc = -300.0
        for _ in range(200):
            t0, t1 = tc - 45, 100.0; mp = p['kg_m'] * (t1 - t0) / 1000
            tc += -0.1 * (ma * (tc - 45 + ga) + mb * (tc - 45 + gb) + (mt + mcl) * tc + mp * (t0 + t1) / 2) / (ma + mb + mt + mcl + mp) * 1.0
    mp = p['kg_m'] * (t1 - t0) / 1000
    ra = tc - 45 if ga else -a['L'] / 2; rb = tc - 45 if gb else -b['L'] / 2   # rear end of each boom
    M = [('dovetail bar', BAR['m'], SEAT - 7, 0, 0), ('profile', mp, out - p['h'] / 2, (t0 + t1) / 2, 0), ('clamp', mcl, xt, tc, 0), ('cross tube', mt, xt, tc, c),
         (a['name'], ma, xa, ra + (ga or a['L'] / 2), ua), (b['name'], mb, xb, rb + (gb or b['L'] / 2), ub)]
    m = sum(q[1] for q in M); cg = [sum(q[1] * q[k] for q in M) / m for k in (2, 3, 4)]
    return dict(kind=kind, p=p, a=a, b=b, out=out, xt=xt, xa=xa, xb=xb, LT=LT, c=c, ua=ua, ub=ub, tc=tc, t0=t0, t1=t1, ra=ra, rb=rb, masses=M, m=m, cg=cg)
# --- mast head and mast (fixed)
PLATE = dict(a=100.0, e=8.0, rcut=61.0, pcd=89.0)       # plate 100x100x8, corners cut at r 61, four M6 on the circle of the flange
FL = dict(D=120.0, e=7.0, H=60.0, hub=62.0, bore=49.0)  # M flange 131-4: 120, 7, 60, holes 7 on 89; E hub and bore
MAST = dict(D=48.3, e=3.2, L=1500.0); FOOT = -27.5      # 3D lower face of A11
if __name__ == '__main__':
    for k in ('light', 'xquad'):
        q = layout(k); print(k, {a: (round(b, 1) if isinstance(b, float) else b) for a, b in q.items() if a not in ('p', 'a', 'b', 'masses')})
        for r in q['masses']: print('   %-20s %.2f kg  x %.0f t %.0f u %.0f' % r)
