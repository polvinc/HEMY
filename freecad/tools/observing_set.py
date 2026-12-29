"""A tripod, a telescope and a camera on HEMY v2.1, only to see how much room they need. None of these parts is made or sold by the project.

  T=100 fc.sh observing_set.py                 parts/bought/Observing set.FCStd and its colours
  MESH=<folder> ONLY='tripod|pier' T=100 fc.sh observing_set.py    only the meshes of these sets, for the pictures and for the check of the gaps

Where the sizes come from
  Tripod ZWO TC40: page and pictures of the maker (us.zwoastro.com/products/zwo-tc40): head 124, plate 85, height 470 to 800, folded 500, tubes 40 and 36, 2.3 kg. Legs 26.5 degrees from the vertical, read on the picture with the height scale. The rest is read on the pictures, about 5 mm.
  Pier extension ZWO PE200: shops, 124 x 200, 1.6 kg.
  Camera ZWO ASI2600MC Pro: drawing in the manual of the maker: 90 x 97, sensor 17.5 behind the front, 55 mm to the flattener with the 21 and 16.5 adapters, 0.7 kg.
  Telescope Sky-Watcher Esprit 100ED: 550 mm of focal length, 6.3 kg; tube 131 (rings sold for it by PrimaLuceLab); 465 long with the dew shield in, 622 with it out (Adorama); bar 75 mm. Dew shield 145 (5.7 inches, given for the EDX). Lengths of the dew shield, of the focuser and of the bar, rings and knobs: read on photographs, about 10 mm.
  StellarMate Pro: 165 x 125 x 35, 0.6 kg (shops); sockets, M6 holes and antennas read on the pictures of the maker (stellarmate.com), about 3 mm. Its temperature sensor: SHT31, cable of 1 m with a 3.5 mm plug (same site), probe 82 x 16 read on the picture.
  Guide scope ZWO 30F4: 30 mm, f 120, 250 g with its foot (zwoastro.com), 120 long (shops); diameter 49 and height 55 read on the pictures, about 3 mm. Guide camera ZWO ASI120MM Mini: 36 x 61, 60 g (shops).
  Dew heaters: strap 44 wide, 12 V, RCA plug (usual sizes of the shops). Around 145 mm the strap must be 455 long: longer than the usual one for 4 inch telescopes.
  Bar on top of the rings: 44 x 15 x 240, usual Vixen shape, length chosen here. The finder shoe of the focuser is not used: with the knobs away from the mount it looks at the mount.
  Place of the camera: calculated. The sensor is 550 mm behind the lens, the lens is taken 22 mm behind the front of its cell.
Axes. Tripod: z = 0 on top of its head, as the base without its motors. With the motors the riser plate PL-B08 stands on it: the tripod is 46.2 lower (RISE in solidcraft/tools/observing.py). Telescope: axes of the mount at home, looking to +Z, on the seat of a 75 mm bar of the saddle (x = -87)."""
import os, sys, math, json
HERE = os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import FreeCAD as App, Part
V = App.Vector
MAT = dict(paint=(.93, .93, .91), black=(.09, .09, .10), satin=(.15, .15, .17), green=(.36, .72, .12), red=(.72, .06, .07), carbon=(.13, .13, .14), foam=(.10, .10, .11), rubber=(.06, .06, .07), steel=(.78, .79, .80), alu=(.84, .85, .86), glass=(.10, .18, .22), dark=(.02, .02, .025), grey=(.36, .37, .39), mark=(.90, .90, .90), orange=(.86, .36, .16), brass=(.80, .60, .25), white=(.92, .92, .92), strap=(.07, .07, .08), yellow=(.88, .66, .10), blue=(.10, .25, .70), lead=(.05, .05, .055))

# ---- shapes
def lathe(P, axis='z'):
    """turned part: P = [(radius, height), ...]"""
    return Part.Face(Part.makePolygon([V(r, 0, z) for r, z in P + P[:1]])).revolve(V(), V(0, 0, 1), 360)
def tube(ro, ri, z0, z1, c=.8):
    c = min(c, (z1 - z0) / 3, (ro - ri) / 3) if ri else min(c, (z1 - z0) / 3); return lathe([(ri, z0), (ro - c, z0), (ro, z0 + c), (ro, z1 - c), (ro - c, z1), (ri, z1)])
def box(x, y, z, c=(0, 0, 0), r=0.):
    b = Part.makeBox(x, y, z, V(c[0] - x / 2, c[1] - y / 2, c[2] - z / 2)); return b.makeFillet(r, b.Edges) if r else b
def rod(r, a, b, r2=None):
    a, b = V(*a), V(*b); d = b - a; return Part.makeCylinder(r, d.Length, a, d) if r2 is None else Part.makeCone(r, r2, d.Length, a, d)
def knurl(r, z0, z1, n=48, h=1.2, ri=0.):
    P = []
    for i in range(n): a = 2 * math.pi * i / n; s = 2 * math.pi / n; P += [V(r * math.cos(a), r * math.sin(a), z0), V(r * math.cos(a + .5 * s), r * math.sin(a + .5 * s), z0), V((r - h) * math.cos(a + .62 * s), (r - h) * math.sin(a + .62 * s), z0), V((r - h) * math.cos(a + .88 * s), (r - h) * math.sin(a + .88 * s), z0)]
    f = Part.Face(Part.makePolygon(P + P[:1])).extrude(V(0, 0, z1 - z0)); return f.cut(Part.makeCylinder(ri, z1 - z0 + 2, V(0, 0, z0 - 1))) if ri else f
def moved(s, pl): s = s.copy(); s.Placement = pl.multiply(s.Placement); return s
def turn(a, axis=(0, 0, 1), p=(0, 0, 0)): return App.Placement(V(*p), App.Rotation(V(*axis), a), V()) if p == (0, 0, 0) else App.Placement(V(), App.Rotation(V(*axis), a), V(*p))
def text(t, size, depth, font='/System/Library/Fonts/Supplemental/Arial Bold.ttf'):
    """raised text, centred, in the plane x y"""
    F = []
    for w in Part.makeWireString(t, font, size, 0):
        if not w: continue
        w = sorted(w, key=lambda q: -Part.Face(q).Area); f = Part.Face(w[0])
        for q in w[1:]: f = f.cut(Part.Face(q))
        F += f.Faces
    s = Part.makeCompound([f.extrude(V(0, 0, depth)) for f in F]); c = s.BoundBox.Center; s.translate(V(-c.x, -c.y, 0)); return s
def wrap(t, size, r, z, a):
    """text on a round part, letter by letter: radius r, height z, angle a (degrees)"""
    O = []; W = []
    for ch in t:
        s = text(ch, size, 1.1) if ch != ' ' else None; W.append((s, s.BoundBox.XLength + size * .13 if s else size * .32))
    L = sum(w for _, w in W); x = -L / 2
    for s, w in W:
        if s:
            b = math.degrees((x + w / 2) / r); m = App.Placement(V(), App.Rotation(V(0, 0, 1), a + b), V()).multiply(App.Placement(V(r - .5, 0, z), App.Rotation(V(0, 1, 0), V(0, 0, 1), V(1, 0, 0), 'ZXY'))); O.append(moved(s, m))
        x += w
    return O

# ---- tripod ZWO TC40
LEG, HINGE = 26.5, (52., -36.)      # angle from the vertical; hinge: distance from the axis, height
def tripod(height=600., legs=90., plate=0.):
    """height = ground to top of the head, 470 to 800; legs = direction of the first leg; plate = turn of the silver plate with the three M6 holes at 30, 150 and 270 degrees"""
    O = []; add = lambda n, s, m: O.append((n, s, m))
    ring = lathe([(43, 0), (61, 0), (62, -1), (62, -21), (61, -22), (43, -22)]); ring = ring.cut(lathe([(57.5, -.6), (59.5, -.6), (59.5, 1), (57.5, 1)]))
    for a in (0, 90, 180, 270): ring = ring.cut(Part.makeCylinder(3.1, 40, V(52 * math.cos(math.radians(a + 45)), 52 * math.sin(math.radians(a + 45)), -30)))
    add('head', ring, 'black'); p = Part.makeCylinder(42.8, 8, V(0, 0, -8)).cut(Part.makeCylinder(4.9, 20, V(0, 0, -15)))
    for a in (30, 150, 270): p = p.cut(Part.makeCylinder(3.3, 20, V(30 * math.cos(math.radians(a + plate)), 30 * math.sin(math.radians(a + plate)), -15)))
    w = Part.Face(Part.makePolygon([V(13, 0, 0), V(33, -9.5, 0), V(33, 9.5, 0), V(13, 0, 0)])).extrude(V(0, 0, 20)); w = w.makeFillet(3, [e for e in w.Edges if abs(e.tangentAt(e.FirstParameter).z) > .9]); w.translate(V(0, 0, -15))
    for i in range(6): p = p.cut(moved(w, turn(60 * i + 8 + plate)))
    add('plate', p, 'alu')
    add('screw 3/8', Part.makeCylinder(4.7, 108, V(0, 0, -112)), 'steel'); add('nut on the screw', Part.Face(Part.makePolygon([V(14 * math.cos(math.radians(60 * i)), 14 * math.sin(math.radians(60 * i)), -52) for i in range(7)])).extrude(V(0, 0, 9)), 'black')
    # spreader: three arms that push the legs
    s = Part.makeCylinder(21, 14, V(0, 0, -96))
    for i in range(3): s = s.fuse(moved(Part.Face(Part.makePolygon([V(0, -13, -96), V(60, -13, -96), V(60, 13, -96), V(0, 13, -96), V(0, -13, -96)])).extrude(V(0, 0, 13)), turn(legs + 120 * i)))
    add('spreader', s.removeSplitter(), 'satin'); add('knob', knurl(25, -138, -116, 24, 2.), 'black'); add('sleeve of the knob', Part.makeCylinder(12, 20, V(0, 0, -116)), 'black'); add('small knob', knurl(8, -160, -150, 12, 1.2), 'black'); add('stud', Part.makeCylinder(2.5, 12, V(0, 0, -150)), 'steel')
    lk = rod(5, (60, 0, -11), (75, 0, -11)); add('lock screw', moved(lk, turn(legs + 38)), 'steel'); add('lock lever', moved(box(12, 11, 30, (80, 0, -17), 3), turn(legs + 38)), 'black')
    ca, sa = math.cos(math.radians(LEG)), math.sin(math.radians(LEG)); L = (height + HINGE[1]) / ca - 4     # length from the hinge to the ground
    for i in range(3):
        q = turn(legs + 120 * i); lay = App.Placement(V(HINGE[0], 0, HINGE[1]), App.Rotation(V(0, 1, 0), 180 - LEG)); put = lambda n, s, m, inleg=True: add(n + f', leg {i + 1}', moved(s, q.multiply(lay) if inleg else q), m)
        b = box(24, 46, 34, (56, 0, -17), 3).cut(Part.makeCylinder(61.9, 60, V(0, 0, -50))).fuse(box(20, 20, 26, (53, 0, -32), 3)); put('bracket', b.cut(Part.makeCylinder(42.9, 60, V(0, 0, -50))), 'satin', False)
        fork = Part.makeCylinder(22, 34, V(0, 0, 14)); up = box(26, 42, 30, (0, 0, 6), 4).cut(box(60, 21, 34, (0, 0, 0))); put('fork', fork.fuse(up).removeSplitter(), 'black')
        for y in (-1, 1): put('hinge bolt', rod(7, (0, y * 21, 0), (0, y * 24.5, 0)).cut(rod(3, (0, y * 23, 0), (0, y * 26, 0))), 'steel')
        put('groove', tube(22.6, 20, 40, 44, .4), 'satin'); put('foam grip', tube(23.5, 20.1, 48, 253, 2.5), 'foam'); put('upper tube 40', tube(20, 17.6, 48, 425, .3), 'carbon')
        z = 425; put('twist lock', knurl(25.5, z - 18, z + 20, 26, 1.6, 18.2), 'black'); put('collar of the lock', tube(24, 18.2, z - 26, z - 18), 'satin'); low = max(L - 26, z + 21); put('lower tube 36', tube(18, 15.8, z + 20, low, .3), 'carbon')
        put('rubber foot', lathe([(0, low - 6), (20.5, low - 6), (22, low), (23, low + 12), (20, low + 19), (12, low + 24), (0, low + 24)]), 'rubber')
    O += [('name TC40', s, 'mark') for s in wrap('TC40', 10, 62, -11.5, legs + 60)]; return O
def pier():
    """ZWO PE200: 124 x 200, z = 0 on its top"""
    O = []; b = lathe([(43, 0), (61, 0), (62, -1), (62, -199), (61, -200), (43, -200), (43, -188), (57, -178), (57, -22), (43, -12)])
    for a in (0, 120, 240): b = b.cut(moved(box(40, 46, 62, (60, 0, -150), 6), turn(a + 60)))
    O.append(('pier', b, 'black')); p = Part.makeCylinder(42.8, 8, V(0, 0, -8)).cut(Part.makeCylinder(4.9, 20, V(0, 0, -15)))
    for a in (30, 150, 270): p = p.cut(Part.makeCylinder(3.3, 20, V(30 * math.cos(math.radians(a)), 30 * math.sin(math.radians(a)), -15)))
    O.append(('plate', p, 'alu')); return O

# ---- telescope: s = distance behind the front of the lens cell, along the tube
SEAT, BAR, FOOT, RT = -87., 14., 12., 65.5; AXIS = BAR + FOOT + RT      # seat of a 75 mm bar in the saddle; thickness of the bar; foot of the rings; radius of the tube
BALANCE, SENSOR = 215., 572.      # point of the tube over the middle of the saddle: calculated from estimated masses; place of the sensor
FOCUSER = float(os.environ.get('FOCUSER', 180))      # turn of the focuser: 0 = knobs toward the mount, as sold; 180 = knobs away from it. With 0 the gear box meets the azimuth motor and the controller box of the base
def telescope(shield=157.):
    """shield = how far the dew shield is out, 0 to 157"""
    O = []; ft = lambda s: moved(s, turn(FOCUSER)); t = lambda s: BALANCE - s; add = lambda n, s, m: O.append((n, s, m)); T_ = lambda ro, ri, a, b, c=.8: tube(ro, ri, t(b), t(a), c); d = 157 - shield; f = -157 + d
    add('dew shield', T_(72.5, 70, f + 11, f + 258, .4), 'paint'); add('front ring of the dew shield', T_(73.5, 69, f, f + 11, 1.2), 'black'); add('inside of the dew shield', T_(70, 69.4, f + 11, f + 256, .1), 'dark'); add('rear ring of the dew shield', T_(74.5, 65.7, f + 258, f + 272, 1.5), 'black')
    for a in (55, 175, 295): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); add('screw of the dew shield', rod(2, (73 * c, 73 * s, t(f + 265)), (80 * c, 80 * s, t(f + 265))), 'steel'); add('head of this screw', rod(4.5, (79 * c, 79 * s, t(f + 265)), (86 * c, 86 * s, t(f + 265))), 'steel')
    add('lens cell', lathe([(50, t(34)), (65, t(34)), (65, t(0) - 1), (64, t(0)), (56, t(0)), (50.5, t(6))]), 'satin'); R = 190.; h = R - math.sqrt(R * R - 50 * 50); cap = Part.makeSphere(R, V(0, 0, t(8) - R + h)).common(Part.makeCylinder(49.9, 30, V(0, 0, t(30)))); add('lens', cap, 'glass')
    add('tube', T_(65.5, 63.5, 34.5, 292, .4), 'paint'); add('rear ring of the tube', lathe([(60, t(306)), (66, t(306)), (69.5, t(302)), (69.5, t(290)), (66, t(287)), (65.6, t(287)), (65.6, t(296)), (60, t(296))]), 'paint')
    for a in (30, 150, 270): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); add('screw of the rear ring', rod(3.4, (69 * c, 69 * s, t(297)), (74 * c, 74 * s, t(297))), 'steel')
    add('neck of the focuser', lathe([(48, t(320)), (54, t(320)), (62, t(306.2)), (48, t(306.2))]), 'black'); body = T_(52, 45, 320, 424, 1); add('focuser', body, 'black')
    add('lock ring of the focuser', knurl(56.5, t(440), t(424.2), 64, 1.4, 45), 'black'); add('turning ring', T_(48, 40, 440.2, 458, 1), 'satin'); add('end of the focuser', T_(45.5, 38, 458.2, 465, .8), 'black')
    g = box(46, 44, 74, (-56, 0, t(372)), 4).cut(Part.makeCylinder(52.1, 200, V(0, 0, t(372) - 100))); add('gear box of the focuser', ft(g), 'black'); kx, kz = -64., t(384); add('shaft', ft(rod(4, (kx, -58, kz), (kx, 62, kz))), 'steel')
    kn = lambda r, a, b, n: moved(knurl(r, 0, b - a, n, 1.2), App.Placement(V(kx, a, kz), App.Rotation(V(1, 0, 0), -90))); add('coarse knob', ft(kn(19, 29, 50, 32)), 'black'); add('coarse knob, other side', ft(kn(19, -50, -29, 32)), 'black'); add('fine knob', ft(kn(11, 52, 66, 24)), 'satin'); add('focus lock', ft(rod(4, (-78, 0, t(350)), (-92, 0, t(350)))), 'black')
    sh = moved(box(12, 32, 52, (56, 0, t(368)), 2).cut(Part.makeCylinder(51.9, 200, V(0, 0, t(368) - 100))), turn(48 + FOCUSER)); add('finder shoe', sh.cut(moved(box(6, 20, 60, (60, 0, t(368))), turn(48 + FOCUSER))), 'satin')
    for k in range(0, 51, 5): add('scale', moved(box(.5, 9 if k % 10 == 0 else 5.5, .8, (52.15, 0, t(330 + 1.5 * k))), turn(-32 + FOCUSER)), 'mark')
    for a, n in ((160, 'front'), (250, 'rear')):      # rings
        r = T_(75, 65.6, a - 13, a + 13, 1); w = 26; r = r.fuse(box(40, 75, w, (-(RT + FOOT) + 20, 0, t(a)))).fuse(box(34, 62, w, (62, 0, t(a)))); r = r.fuse(box(30, 14, w, (0, 78, t(a)))).fuse(box(24, 12, w, (0, -77, t(a)))); r = r.cut(Part.makeCylinder(65.6, 300, V(0, 0, t(a) - 150))).cut(box(1.2, 40, 40, (0, 84, t(a)))).cut(box(.8, 40, 40, (0, -84, t(a))))
        r = r.common(lathe([(0, t(a) - 13), (88, t(a) - 13), (88, t(a) + 13), (0, t(a) + 13)])); add(f'{n} ring', r, 'black'); y = 79; add(f'screw of the {n} ring', rod(3, (-14, y, t(a)), (22, y, t(a))), 'steel'); add(f'knob of the {n} ring', moved(knurl(9.5, 0, 17, 18, 1.4), App.Placement(V(16, y, t(a)), App.Rotation(V(0, 1, 0), 90))), 'satin'); add(f'hinge of the {n} ring', rod(4, (0, -84, t(a) - 13.4), (0, -84, t(a) + 13.4)), 'steel')
        for v in (-22, 22): add(f'screw of the {n} ring, below', rod(5, (-(RT + FOOT + BAR) + .6, v, t(a)), (-(RT + FOOT), v, t(a))), 'steel')
    x0 = -(RT + FOOT); prof = [(x0 - BAR, -37.5), (x0 - BAR, 37.5), (x0 - .5, 37.5 - (BAR - .5) * math.tan(math.radians(30))), (x0 - .5, 37.5 - 7.8), (x0, 29.2), (x0, -29.2), (x0 - .5, -29.7)]
    bar = Part.Face(Part.makePolygon([V(x, y, t(280)) for x, y in prof + prof[:1]])).extrude(V(0, 0, 150)); bar = bar.cut(box(6, 34, 90, (x0 - BAR, 0, t(205)), 0))
    for v in (-22, 22):
        for a in (160, 250): bar = bar.cut(rod(5.05, (x0 - BAR - 1, v, t(a)), (x0 + 1, v, t(a))))
    add('bar 75 mm', bar, 'green'); O += [('name of the telescope', s, 'grey') for s in sum((_line(q, z, r, 72.5, f) for q, z, r in (('ESPRIT 100ED', 15, 82),)), [])]
    # field flattener and adapters: 55 mm to the sensor
    add('flattener', lathe([(26, t(517)), (30, t(517)), (30, t(507)), (41, t(499)), (41, t(480)), (39.5, t(479)), (39.5, t(466)), (26, t(466))]), 'black'); add('grip of the flattener', T_(42.2, 41.1, 482, 497, .4), 'grey'); add('adapter 16.5', knurl(28.5, t(533.5), t(517.2), 60, .7, 22), 'black'); add('adapter 21', T_(25.5, 21, 533.6, 554.5, .6), 'satin')
    return O
def _line(q, size, s, r, f):
    """name along the tube, on the side away from the mount"""
    e = text(q, size, 1.0); b = e.BoundBox; O = []
    for x in e.Solids: O.append(moved(x, turn(62).multiply(App.Placement(V(r - .75, 0, BALANCE - (f + s)), App.Rotation(V(0, 0, 1), V(0, 1, 0), V(1, 0, 0), 'ZXY')))))
    return O
def camera():
    """ZWO ASI2600MC Pro"""
    O = []; t = lambda s: BALANCE - s; add = lambda n, s, m: O.append((n, s, m)); a = SENSOR - 17.5; T_ = lambda ro, ri, p, q, c=.8: tube(ro, ri, t(a + q), t(a + p), c)
    add('front plate', T_(45, 21, 0, 5, .6), 'red'); add('gap of the tilt plate', T_(43.6, 21, 5, 6, .1), 'dark'); add('front part', T_(45, 20, 6, 14, .4), 'red'); add('middle part', T_(45, 20, 14.2, 31, .4), 'red'); b = lathe([(0, t(a + 95.4)), (45, t(a + 95.4)), (45, t(a + 31.2)), (0, t(a + 31.2))])
    for q in (0, 90, 180, 270): b = b.cut(moved(box(8, 47, 36, (43.4, 0, t(a + 50.5))), turn(q)))
    add('body', b, 'red')
    for q in (0, 90, 180, 270):
        for i in range(16): add('fin', moved(box(4.4, 1.3, 35.6, (39.6 + 2.2 * math.cos(math.radians((i - 7.5) * 3.7)) * 1.0, (i - 7.5) * 2.9, t(a + 50.5))), turn(q)), 'black')
    add('rear plate', T_(45, 0, 95.4, 97, .5), 'black'); fan = [T_(27, 25.5, 97, 97.9, .2), T_(20, 18.6, 97, 97.9, .2), T_(13, 11.6, 97, 97.9, .2)]; O += [('fan guard', s, 'satin') for s in fan]
    for i in range(3): add('fan guard, arm', moved(box(26, 1.4, .8, (14, 0, t(a + 97.4))), turn(120 * i)), 'satin')
    add('USB 3 socket', box(11, 12.5, 1.6, (0, 35, t(a + 97.4)), 0), 'dark'); add('USB sockets', box(14, 13, 1.6, (-33, 0, t(a + 97.4)), 0), 'dark'); add('12 V socket', Part.makeCylinder(5.4, 1.4, V(0, -35, t(a + 98.2))), 'dark')
    for q in (25, 145, 265): c, s = math.cos(math.radians(q)), math.sin(math.radians(q)); add('screw of the tilt plate', rod(2, (44 * c, 44 * s, t(a + 10)), (45.4 * c, 45.4 * s, t(a + 10))), 'steel')
    return O
# ---- on top of the rings: bar, StellarMate Pro, guide scope, heaters, sensor. s as above, x = away from the mount, y+ = side of the sockets of the saddle
TOP, BARH = 79., 15.; SM = TOP + BARH; SM0 = 122.; GX = SM + 5 + 55      # top of the rings; bar; M6 face of the StellarMate; its front end; axis of the guide scope
def at(s): return BALANCE - s
def top_bar():
    z0, z1 = at(295), at(55); P = [(TOP, -22), (TOP, 22), (TOP + 3, 22), (SM, 22 - 12 * math.tan(math.radians(30)) + 2.2), (SM, -(22 - 12 * math.tan(math.radians(30)) + 2.2)), (TOP + 3, -22)]
    b = Part.Face(Part.makePolygon([V(x, y, z0) for x, y in P + P[:1]])).extrude(V(0, 0, z1 - z0)); O = []
    for s in (160, 250): b = b.cut(rod(3.3, (TOP - 1, 0, at(s)), (SM + 1, 0, at(s)))).cut(rod(5.6, (SM - 7, 0, at(s)), (SM + 1, 0, at(s)))); O.append(('screw M6 of the bar', rod(5, (SM - 7, 0, at(s)), (SM - 1, 0, at(s))).cut(rod(2.5, (SM - 4, 0, at(s)), (SM, 0, at(s)))), 'steel'))
    return [('bar on top of the rings', b, 'black')] + O
def stellarmate():
    """M6 face against the bar; power sockets on y+, USB sockets on y-"""
    O = []; add = lambda n, s, m: O.append((n, s, m)); L, W, H = 165., 125., 35.; zc = at(SM0 + L / 2); b = Part.makeBox(H, W, L, V(SM, -W / 2, zc - L / 2))
    b = b.makeFillet(13, [e for e in b.Edges if abs(e.tangentAt(e.FirstParameter).x) > .9]); f = min(b.Faces, key=lambda q: q.CenterOfMass.x); b = b.makeChamfer(3.5, f.Edges); f = max(b.Faces, key=lambda q: q.CenterOfMass.x); b = b.makeChamfer(1, f.Edges)
    b = b.cut(Part.makeBox(.5, W + 2, L + 2, V(SM + 21, -W / 2 - 1, zc - L / 2 - 1)).cut(Part.makeBox(.5, W - 1, L - 1, V(SM + 21, -W / 2 + .5, zc - L / 2 + .5)))) if False else b
    for u, v in ((0, 0), (10, 10), (-10, 10), (10, -10), (-10, -10), (0, 45), (0, -45)): b = b.cut(rod(2.6, (SM - 1, u, zc + v), (SM + 6, u, zc + v)))
    zp = lambda m: at(SM0 + m); zu = lambda m: at(SM0 + L - m); h = SM + 17.5; S = []      # m = distance from the left of each face, as on the pictures
    def sock(n, x, y, z, side, m, depth=1.2, ins=None):
        nonlocal b
        q = box(x, 2 * depth, z, (h, side * W / 2, m)); b = b.cut(q); S.append((n, box(x - .2, .6, z - .2, (h, side * (W / 2 - depth + .3), m)), ins or 'dark'))
    sock('XT60 socket', 9.5, 1, 17, 1, zp(14), ins='yellow')
    for i, m in enumerate((33, 45, 57, 69)): sock(f'12 V output {i + 1}', 12, 1, 9.6, 1, zp(m))
    for i, m in enumerate((86, 101)): S += [(f'heater output {i + 1}', rod(5, (h, W / 2 - .1, zp(m)), (h, W / 2 + 7, zp(m))).cut(rod(3.6, (h, W / 2 + 1, zp(m)), (h, W / 2 + 8, zp(m)))), 'brass')]
    sock('3 to 9 V output', 12, 1, 9.6, 1, zp(121)); sock('stepper socket', 13, 1, 12, 1, zp(141), ins='grey')
    for m in (42, 64): sock('USB 3 sockets', 15.5, 1, 14, -1, zu(m), ins='steel'); S += [('USB 3 tongue', box(1.8, .5, 11, (h + d, -W / 2 + .5, zu(m))), 'blue') for d in (-3.7, 3.7)]
    sock('USB 2 sockets', 15.5, 1, 14, -1, zu(88), ins='steel'); S += [('USB 2 tongue', box(1.8, .5, 11, (h + d, -W / 2 + .5, zu(88))), 'white') for d in (-3.7, 3.7)]
    sock('HDMI socket', 15, 1, 6, -1, zu(104)); sock('USB-C socket', 3.4, 1, 9, -1, zu(117)); sock('network socket', 13.5, 1, 16, -1, zu(134), ins='steel'); S.append(('AUX socket', rod(3.6, (h, -W / 2 - .6, zu(20)), (h, -W / 2 + .5, zu(20))).cut(rod(1.8, (h, -W / 2 - 1, zu(20)), (h, -W / 2 + 1, zu(20)))), 'dark'))
    add('StellarMate Pro', b, 'orange'); O += S; g = []
    for n, m in (('Wi-Fi antenna', 8), ('GPS antenna', 157)):
        y = -W / 2; z = zu(m); add(n + ', thread', rod(3.2, (h, y - 7, z), (h, y, z)), 'brass'); add(n + ', elbow', box(9, 9, 9, (h, y - 11.5, z), 1), 'brass'); add(n, lathe([(0, 0), (4.6, 0), (5.2, 16), (4.4, 42), (2.6, 48), (0, 49)]).copy(), 'rubber'); q = O[-1][1]; q.Placement = App.Placement(V(h + 4.5, y - 11.5, z), App.Rotation(V(0, 0, 1), V(1, 0, 0)))
    t_ = text('StellarMate PRO', 9, .5); add('name of the StellarMate', moved(t_, App.Placement(V(h, 0, at(SM0) - .1), App.Rotation(V(0, 0, 1), 90))), 'white'); return O
def guide():
    """ZWO 30F4 with the ASI120MM Mini, on a finder shoe screwed to the bar"""
    O = []; g = App.Placement(V(GX, 0, 0), App.Rotation()); add = lambda n, s, m, r=True: O.append((n, moved(s, g) if r else s, m)); T_ = lambda ro, ri, a, b, c=.8: tube(ro, ri, at(b), at(a), c)
    sh = box(5, 48, 45, (SM + 2.5, 0, at(94.5)), 1)
    for y in (-1, 1): sh = sh.fuse(Part.Face(Part.makePolygon([V(SM + 4, y * 24, at(117)), V(SM + 15, y * 24, at(117)), V(SM + 15, y * 14.5, at(117)), V(SM + 5, y * 19.2, at(117)), V(SM + 4, y * 19.2, at(117)), V(SM + 4, y * 24, at(117))])).extrude(V(0, 0, 45)))
    add('finder shoe on the bar', sh.removeSplitter(), 'black', False); add('screw of the finder shoe', rod(3, (SM + 10, 17, at(94.5)), (SM + 10, 30, at(94.5))), 'steel', False); add('knob of the finder shoe', moved(knurl(6, 0, 9, 20, .9), App.Placement(V(SM + 10, 29, at(94.5)), App.Rotation(V(1, 0, 0), -90))), 'satin', False)
    ft = Part.Face(Part.makePolygon([V(SM + 5.1, -18.6, at(117)), V(SM + 5.1, 18.6, at(117)), V(SM + 16.5, 12.8, at(117)), V(SM + 16.5, -12.8, at(117)), V(SM + 5.1, -18.6, at(117))])).extrude(V(0, 0, 42)); st = box(26, 19, 20, (SM + 5 + 11 + 12, 0, at(106)))
    add('foot of the guide scope', ft.fuse(st.cut(Part.makeCylinder(23.4, 60, V(GX, 0, at(136))))).removeSplitter(), 'black', False)
    add('front tube', T_(24.5, 22, 0, 62, 1), 'black'); add('focus ring', knurl(24, at(84), at(62.3), 12, 1., 20), 'red'); add('rear tube', T_(21, 17, 84.2, 95.8, .4), 'black'); add('rear ring', T_(23.5, 16, 96, 120, 1), 'black'); add('guide lens', Part.makeSphere(60, V(0, 0, at(21) - 60)).common(Part.makeCylinder(21.9, 10, V(0, 0, at(27)))), 'glass')
    for a in (-60, 60): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); add('guide camera screw', rod(2, (22 * c, 22 * s, at(108)), (31 * c, 31 * s, at(108))), 'steel'); q = moved(knurl(5, 0, 8, 22, .7), App.Placement(V(29 * c, 29 * s, at(108)), App.Rotation(V(0, 0, 1), V(c, s, 0)))); add('head of this screw', q, 'steel')
    add('nose of the guide camera', T_(15.8, 13, 98, 121, .3), 'satin'); add('guide camera ASI120MM Mini', T_(18, 0, 121, 154, 1.2), 'red'); add('rear of the guide camera', T_(17, 0, 154, 155, .3), 'black'); return O
def heaters():
    """straps on the dew shield, around the lens, and on the guide scope; temperature sensor beside the bar"""
    O = []; add = lambda n, s, m: O.append((n, s, m)); add('heater of the telescope', tube(76.3, 72.6, at(32), at(-12), .8), 'strap'); add('its fastener', moved(box(1.8, 62, 42, (76.8, 0, at(10)), .7).common(tube(78.2, 76.2, at(32), at(-12), .3)), turn(-30)), 'grey')
    c, s = math.cos(math.radians(50)), math.sin(math.radians(50)); add('outlet of the lead', moved(box(7, 14, 20, (78, 0, at(10)), 2), turn(50)), 'rubber')
    g = App.Placement(V(GX, 0, 0), App.Rotation()); add('heater of the guide scope', moved(tube(28, 24.6, at(35), at(5), .7), g), 'strap'); add('outlet of the lead, guide scope', moved(moved(box(6, 10, 14, (29.5, 0, at(20)), 1.8), turn(90)), g), 'rubber')
    q = App.Placement(V(86.5, -33, at(100)), App.Rotation()); add('sensor SHT31, filter', moved(lathe([(0, 48), (7.6, 48), (8.2, 50), (8.2, 79), (6.5, 82), (0, 82)]), q), 'white'); hx = Part.Face(Part.makePolygon([V(9.9 * math.cos(math.radians(60 * i)), 9.9 * math.sin(math.radians(60 * i)), 25) for i in range(7)])).extrude(V(0, 0, 23)); add('sensor SHT31, body', moved(hx, q), 'brass'); add('sensor SHT31, gland', moved(lathe([(0, 0), (4, 0), (7.5, 4), (9, 9), (9, 25), (0, 25)]), q), 'white')
    return O
# ---- cables of the telescope: name: diameter, plug at each end (kind, end of the socket, direction of the plug), points between
Y, H_ = 62.5, SM + 17.5
def cables():
    zp = lambda m: at(SM0 + m); zu = lambda m: at(SM0 + 165 - m); ec = at(SENSOR - 17.5 + 98); gc = at(155); y, z, d = (0, 1, 0), (0, 0, -1), (0, -1, 0); k = BALANCE - 215.
    P = lambda *q: [(a, b, c + k) for a, b, c in q]
    return {
     '12 V, saddle to StellarMate': (6.0, ('xt60', (-108.2, 49.5, -14), y), ('xt60', (H_, Y, zp(14)), y), [(-103, 88, -10), (-83, 100, 3)] + P((-45, 97, 15), (0, 93, 18), (42, 93, 22), (74, 99, 32), (97, 106, 50), (109, 103, 70))),
     'USB, saddle to StellarMate': (4.2, ('usbc', (-97.5, 48.7, 0), y), ('usba', (H_ + 5, -Y, zu(42)), d), [(-91, 84, -3), (-72, 91, -9)] + P((-40, 94, -12), (0, 93, -12), (40, 92, -12), (70, 90, -19), (92, 84, -42), (107, 72, -72), (116, 44, -94), (122, 5, -102), (125, -50, -101), (127, -92, -86), (127, -115, -60), (122, -113, -40))),
     'USB 3, camera': (5.4, ('usbb', (0, -35, ec), z), ('usba', (H_ - 5, -Y, zu(64)), d), P((2, -37, -480), (8, -50, -500), (20, -72, -507), (33, -92, -492), (45, -101, -458), (56, -102, -400), (69, -101, -330), (81, -101, -220), (88, -105, -130), (92, -114, -75), (98, -121, -38), (104, -113, -15))),
     '12 V, camera': (5.2, ('dc', (0, 35, ec), z), ('dc', (H_, Y, zp(69)), y), P((2, 37, -478), (9, 50, -496), (21, 71, -502), (34, 90, -487), (46, 98, -452), (56, 99, -400), (69, 98, -330), (81, 97, -220), (88, 97, -130), (92, 101, -75), (98, 111, -35), (105, 117, 0), (110, 108, 18))),
     'USB, guide camera': (3.6, ('usbc', (GX, 0, gc), z), ('usba', (H_, -Y, zu(88)), d), P((153, -6, 24), (150, -26, 14), (148, -58, 12), (145, -88, 13), (136, -107, 14), (123, -111, 15), (114, -104, 16))),
     'Heater of the telescope': (3.4, ('rca', (H_, Y, zp(86)), y), ('none', (81 * math.cos(math.radians(50)), 81 * math.sin(math.radians(50)), at(20)), (.2, .3, -1)), P((113, 107, 11), (117, 114, 25), (125, 116, 48), (130, 112, 82), (123, 102, 122), (101, 88, 153), (71, 75, 176))),
     'Heater of the guide scope': (3.4, ('rca', (H_, Y, zp(101)), y), ('none', (GX, 32, at(27)), (0, .5, -1)), P((113, 107, -5), (119, 117, 9), (131, 121, 32), (145, 115, 65), (153, 98, 102), (156, 72, 138), (155, 47, 168))),
     'Temperature sensor': (4.0, ('trrs', (H_, -Y, zu(20)), d), ('none', (86.5, -33, at(100)), (0, 0, -1)), P((108, -103, -44), (100, -106, -26), (93, -97, 3), (88, -86, 38), (86.5, -68, 73), (86.5, -44, 98)))}
KIND = dict(xt60=21., usba=32., usbb=30., usbc=20., dc=27., rca=32., trrs=27., none=0.)      # length of each plug
def catmull(P, n=12):
    import numpy as np
    Q = np.array(P, float); d = np.concatenate([[0], np.cumsum(np.sqrt(np.linalg.norm(np.diff(Q, axis=0), axis=1)))]); m = np.zeros_like(Q)
    for i in range(len(Q)): a, b = max(i - 1, 0), min(i + 1, len(Q) - 1); m[i] = (Q[b] - Q[a]) / (d[b] - d[a])
    if len(Q) > 2:
        for i in range(1, len(Q) - 1): h0, h1 = d[i] - d[i - 1], d[i + 1] - d[i]; m[i] = ((Q[i] - Q[i - 1]) / h0 * h1 + (Q[i + 1] - Q[i]) / h1 * h0) / (h0 + h1)
    O = []
    for i in range(len(Q) - 1):
        h = d[i + 1] - d[i]; u = np.linspace(0, 1, n, endpoint=False)[:, None]; O.append((2 * u**3 - 3 * u**2 + 1) * Q[i] + (u**3 - 2 * u**2 + u) * h * m[i] + (-2 * u**3 + 3 * u**2) * Q[i + 1] + (u**3 - u**2) * h * m[i + 1])
    return np.vstack(O + [Q[-1:]])
def soft(L, w):
    """the lead is stiff: bends rounded over w mm, ends and their direction kept"""
    import numpy as np
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]); n = int(s[-1]) + 1; u = np.linspace(0, s[-1], n); X = np.stack([np.interp(u, s, L[:, i]) for i in range(3)], 1); k = int(4 * w); a, b = X[1] - X[0], X[-1] - X[-2]; e = np.arange(1, k + 1)[:, None]
    Z = np.vstack([X[0] - a * e[::-1], X, X[-1] + b * e]); g = np.exp(-.5 * (np.arange(-k, k + 1) / w) ** 2); g /= g.sum(); Q = np.stack([np.convolve(Z[:, i], g, 'valid') for i in range(3)], 1); f = np.exp(-(np.arange(n) / (2.2 * w)) ** 2)[:, None]; return Q + (X[0] - Q[0]) * f + (X[-1] - Q[-1]) * f[::-1]
def plug(kind, p, d):
    """plug along +z from the socket, then turned to the direction d"""
    L = KIND[kind]; O = []
    if kind == 'none': return O
    if kind == 'xt60': O = [(box(16, 8, 16, (0, 0, 8), .8), 'yellow'), (box(14, 7, 5.4, (0, 0, 18.4), 1.5), 'lead')]
    if kind == 'usba': O = [(box(16, 8, 24, (0, 0, 12.2), 1.5), 'lead'), (rod(3.2, (0, 0, 24), (0, 0, L), 2.6), 'lead')]
    if kind == 'usbb': O = [(box(13, 12.5, 22, (0, 0, 11.2), 1.5), 'lead'), (rod(3.8, (0, 0, 22), (0, 0, L), 3.), 'lead')]
    if kind == 'usbc': O = [(box(12, 6.5, 14, (0, 0, 7.2), 1.8), 'lead'), (rod(2.9, (0, 0, 14), (0, 0, L), 2.3), 'lead')]
    if kind == 'dc': O = [(tube(5.2, 0, .2, 18, .8), 'lead'), (rod(4, (0, 0, 18), (0, 0, L), 2.8), 'lead')]
    if kind == 'rca': O = [(tube(6.3, 5.1, .4, 10, .5), 'lead'), (tube(6.3, 0, 10, 24, .8), 'lead'), (rod(4, (0, 0, 24), (0, 0, L), 2.2), 'lead')]
    if kind == 'trrs': O = [(tube(4.7, 0, .8, 19, .8), 'lead'), (rod(3.6, (0, 0, 19), (0, 0, L), 2.4), 'lead')]
    d = V(*d); up = V(1, 0, 0); r = App.Rotation(up.cross(V(*[-c for c in d])).multiply(-1) if True else up, up, d, 'ZXY'); return [(moved(s, App.Placement(V(*p), r)), m) for s, m in O]
def cable_line(c):
    """points of the lead between its two plugs, straight for 6 mm behind each plug"""
    d, (ka, pa, da), (kb, pb, db), M = c; o = lambda p, q, l: tuple(a + b * l / math.sqrt(sum(x * x for x in q)) for a, b in zip(p, q)); A, B = o(pa, da, KIND[ka] - 1), o(pb, db, KIND[kb] - 1); return soft(catmull([A, o(A, da, 7)] + list(M) + [o(B, db, 7), B]), 1.6 * d)
def cable_set():
    O = []
    for n, c in cables().items():
        P = [V(*q) for q in cable_line(c)]; b = Part.BSplineCurve(); b.approximate(Points=P, DegMax=3, Tolerance=.3); e = b.toShape(); t0 = b.tangent(b.FirstParameter)[0]; s = Part.Wire(e).makePipeShell([Part.Wire(Part.makeCircle(c[0] / 2, P[0], t0))], True, True); O.append((n, s, 'lead'))
        for q in c[1:3]: O += [('plug, ' + n, s, m) for s, m in plug(*q)]
    return O

# ---- places
def place(): return App.Placement(V(SEAT - AXIS, 0, 70), App.Rotation(V(0, 0, 1), 180))      # telescope -> mount at home. +x of the telescope is away from the mount
def everything(height=600., legs=90., only=''):
    """only = part of a name: draw only these sets"""
    tel = place(); on = lambda L, q=App.Placement(): [(n, moved(s, tel.multiply(q)), m) for n, s, m in L]
    E_ = {'ZWO TC40 tripod': lambda: tripod(height, legs), 'ZWO PE200 pier extension': pier, 'Sky-Watcher Esprit 100ED, with flattener': lambda: on(telescope()), 'ZWO ASI2600MC Pro camera': lambda: on(camera(), turn(180)), 'Bar on top of the rings': lambda: on(top_bar()), 'StellarMate Pro': lambda: on(stellarmate()), 'ZWO 30F4 guide scope with ASI120MM Mini': lambda: on(guide()), 'Dew heaters and temperature sensor': lambda: on(heaters()), 'Cables of the telescope': lambda: on(cable_set())}
    return {k: f() for k, f in E_.items() if any(o in k for o in only.split('|'))}
def main():
    E_ = everything(float(os.environ.get('HEIGHT', 600)), float(os.environ.get('LEGS', 90)), os.environ.get('ONLY', '')); bad = 0
    for k, L in E_.items():
        c = Part.makeCompound([s for _, s, _ in L]); b = c.BoundBox; w = [n for n, s, _ in L if not s.isValid() or not s.Solids]; bad += len(w); print('SET', k, len(L), 'shapes', [round(v, 1) for v in (b.XMin, b.XMax, b.YMin, b.YMax, b.ZMin, b.ZMax)], 'not valid: ' + ', '.join(w) if w else '')
    out = os.environ.get('MESH')
    if out:
        import numpy as np
        for k, L in E_.items():
            P, T, K, N, M = [], [], [], [], []; n = 0
            for i, (name, s, m) in enumerate(L):
                for f in s.Faces:
                    p, t = f.tessellate(.06)
                    if t: P.append(np.array([(q.x, q.y, q.z) for q in p], 'f4')); T.append(np.array(t, 'i4') + n); K.append(np.full(len(t), i)); n += len(p)
                N.append(name); M.append(m)
            np.savez(out + '/' + k.split(',')[0].replace(' ', '_') + '.npz', P=np.concatenate(P), T=np.concatenate(T), K=np.concatenate(K), N=np.array(N), M=np.array(M))
        tel = place(); json.dump({n: dict(d=c[0], line=[list(tel.multVec(V(*q))) for q in cable_line(c)]) for n, c in cables().items()}, open(out + '/cables.json', 'w')); return
    import monture as m
    d = App.newDocument('lib'); d.Label = 'Observing set'; col = {}; x = 0.
    for k, L in E_.items():
        S = [(q, mm) for _, s, mm in L for q in s.Solids]; f = d.addObject('Part::Feature', 'Set'); f.Label = k; f.Label2 = 'Only to see the room needed. Simple shape, sizes in freecad/tools/observing_set.py'; f.Shape = Part.makeCompound([q for q, _ in S]); col[f.Name] = [[len(q.Faces), list(MAT[mm])] for q, mm in S]
    d.recompute(); d.License = 'GPL-3.0'; d.LicenseURL = 'https://www.gnu.org/licenses/gpl-3.0.html'; d.Comment = 'Not parts of HEMY: drawn from public sizes and photographs, only to see the room needed'; d.CreatedBy = ''; d.LastModifiedBy = ''
    o = os.environ.get('SB_OUT'); d.saveAs((o.rstrip('/') + '/' if o else m.RACINE + 'parts/bought/') + 'Observing set.FCStd'); json.dump(col, open((o.rstrip('/') + '/' if o else HERE + '/json/couleurs/') + 'parts__bought__Observing set.json', 'w')); print('SET problems', bad)
if (__name__ == '__main__' or os.path.basename(sys.argv[-1]) == 'observing_set.py') and not os.environ.get('KIT_DONE'):
    os.environ['KIT_DONE'] = '1'; import traceback
    try: main()
    except Exception: traceback.print_exc(file=sys.stdout)
    sys.stdout.flush(); os._exit(0)
