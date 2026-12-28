"""HEMY v2.1: all the connectors, board by board and cable by cable, and their shapes. Drawn from the data sheets of the makers, never built, never tested.

  T=100 fc.sh sealed_body_connectors.py      parts/bought/Connectors v2.1.FCStd, its colours, and the list upgrades/sealed-body/boards/linkboard/connectors-v2.1.csv
  LIST=1 T=60 fc.sh sealed_body_connectors.py      only the list

LIST: one line for each connector of the mount, the part on the board and the part on the cable. Used for the shopping and to check that nothing is missing in 3D.
PLUGS: the plugs of the cables, in the axes of the mount at home. sealed_body_cables.py puts each one in its cable, so each wire ends in its plug.
bought(): the push button and the Wi-Fi module, ready for add(*q) of sealed_body.achetes().  colours(name): one colour for each solid of these two.
Axes of a plug: x = along the contacts, contact 1 at 0; y = toward the board; z = the way it goes in, 0 = the face where the wires come out.
Shapes: simple, sizes of the data sheets, hollow where the wires go in. Links in SHEETS. The headers of the link board are in its own STEP file."""
import os, sys, csv, math
HERE = os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
JST = 'https://www.jst-mfg.com/product/pdf/eng/'
SHEETS = {'XH': JST + 'eXH.pdf', 'PA': JST + 'ePA-F.pdf', 'PAL': JST + 'ePA-F.pdf', 'PH': JST + 'ePH.pdf', 'ZH': JST + 'eZH.pdf', 'SH': JST + 'eSH.pdf', 'U.FL': 'https://www.hirose.com/en/product/series/U.FL',
          'BUTTON': 'https://apem.com/idec-apem/en_US/Panel-switches/IR---latching/p/IRR1S422L0G', 'WIFI': 'https://github.com/Xinyuan-LilyGO/T-01C3'}
WHITE, RED, BLACK, METAL, GOLD, YELLOW = (.93, .91, .84), (.75, .10, .08), (.12, .12, .13), (.78, .79, .80), (.80, .66, .32), (.95, .78, .10)

# ---- the list. where, name, for, contacts, on the board: maker and reference, on the cable: maker and reference, contact, wire, in 3D
L_ = 'link board'; M_ = 'main board PCB01'
LIST = [
    (L_, 'J4', 'USB cable of the saddle', 5, 'JST S05B-PASK-2', 'JST PAP-05V-S', 'SPHD-002T-P0.5', '28 AWG', 'yes'),
    (L_, 'J5', 'serial link of the base', 2, 'JST S02B-PASK-2', 'JST PAP-02V-S', 'SPHD-001T-P0.5', '26 AWG', 'yes'),
    (L_, 'J6', 'push button', 3, 'JST S3B-XH-A', 'JST XHP-3-BK', 'SXH-001T-P0.6', '26 AWG', 'yes'),
    (L_, 'J7', '12 V from the fuse F2', 2, 'JST S2B-XH-A', 'JST XHP-2-R', 'SXH-001T-P0.6', '22 AWG', 'yes'),
    (L_, 'J8', 'RA home sensor', 3, 'JST S3B-ZR-3.4', 'JST ZHR-3', 'SZH-002T-P0.5', '28 AWG', 'yes'),
    (L_, 'J9', 'DEC home sensor', 4, 'JST S4B-PH-K', 'JST PHR-4', 'SPH-002T-P0.5L', '28 AWG', 'yes'),
    (L_, 'J1', 'into U13', 4, 'male header 2 x 2, 2.54', '', '', '', 'yes'),
    (L_, 'J2', 'into IN1', 2, 'male header 1 x 2, 2.54', '', '', '', 'yes'),
    (L_, 'J3', 'into H1', 8, 'socket 2 x 4, 1.27', 'loose male header 2 x 4, 1.27', '', '', 'yes'),
    (M_, 'MOT1', 'RA motor', 4, 'screw terminal 4 ways', 'ferrules without a plastic collar', '', '26 AWG of the motor', 'yes, the ferrules are inside'),
    (M_, 'MOT2', 'DEC motor', 4, 'screw terminal 4 ways', 'ferrules without a plastic collar', '', '26 AWG of the motor', 'yes, the ferrules are inside'),
    (M_, 'U13', 'link board J1', 4, 'socket 2 x 2, 2.54', '', '', '', 'yes, drawn 2 x 4 in the model of v2.0'),
    (M_, 'IN1', 'link board J2', 2, 'socket 1 x 2, 2.54', '', '', '', 'yes'),
    (M_, 'H1', 'link board J3', 8, 'socket 2 x 4, 1.27, soldered for v2.1', '', '', '', 'yes, with the link board'),
    (M_, 'H2', 'ribbon of the Wi-Fi module', 8, 'socket 2 x 4, 2.54, holes 5 and 6 plugged', 'male header 2 x 4, 2.54, pins 5 and 6 cut', '', '28 AWG', 'yes'),
    (M_, 'RA_TMC, DEC_TMC', 'motor drivers PCB06', 16, 'sockets 1 x 8, 2.54, two each', '', '', '', 'yes'),
    (M_, 'U1', 'Teensy PCB04', 75, 'M.2 socket Foxconn AS0BC21-S48BE-7H', '', '', '', 'yes'),
    (M_, 'BRAKE', 'brake driver PCB05', 4, 'XKB X4621WVS-2x02I-C40D64, 2.00', '', '', '', 'yes'),
    (M_, 'JP1', 'GPS antenna', 1, 'U.FL, BWU.FL-IPEX1', 'U.FL plug of the lead', '', 'coax 1.13', 'yes'),
    (M_, 'CN2', 'USB-C, only with the door open', 24, 'Molex 105450-0101', '', '', '', 'yes, not used'),
    (M_, 'DC1', '12 V jack', 2, 'jack 5.5 mm', '', '', '', 'yes, not used'),
    (M_, 'CN1', 'socket SHC', 5, 'XKB PJ-327E-SMT', '', '', '', 'yes, not used'),
    (M_, 'PS1', 'power switch of the board: it stays ON for good', 3, 'rocker Multicomp 4US1R102M7RN', '', '', '', 'yes'),
    ('brake driver PCB05', 'P3', 'RA brake', 2, 'screw terminal MX128-2.54-02P', 'ferrules without a plastic collar', '', '26 AWG of the brake', 'yes, the ferrules are inside'),
    ('fuse board PCB1', 'IN, SADDLE, IN1', '12 V', 6, 'wires soldered, no connector', '', '', '16 and 22 AWG', 'yes'),
    ('fuse board PCB1', 'F1, F2', 'fuses', 4, 'Keystone 3549-2', 'MINI fuses 10 A and 5 A', '', '', 'yes'),
    ('cradle SB-17', 'INPUT', '12 V from the flange', 2, 'Amass MR30-F', 'Amass MR30-M', 'soldered', '16 AWG', 'yes'),
    ('cradle SB-17', 'SADDLE', '12 V to the saddle', 2, 'Amass XT30U-F', 'Amass XT30U-M', 'soldered', '16 AWG', 'yes'),
    ('saddle 12 V board', 'J2', '12 V out', 2, 'Amass XT60PW-F', 'of the user', '', '', 'yes'),
    ('saddle 12 V board', 'J3, J4', '12 V out', 2, 'Same Sky PJ-063AH, 5.5 x 2.1', 'of the user', '', '', 'yes'),
    ('saddle 12 V board', 'W1, W2', '12 V in', 2, 'wires soldered, no connector', '', '', '16 AWG', 'yes'),
    ('saddle USB board', 'J1', 'USB-C, computer', 16, 'GCT USB4105-GF-A-060', 'of the user', '', '', 'yes'),
    ('saddle USB board', 'P1 to P5', 'USB cable to J4', 5, 'wires soldered, no connector', '', '', '28 AWG', 'yes'),
    ('RA home sensor', 'J1', 'to J8', 4, 'JST SM04B-SRSS-TB', 'JST SHR-04V-S-B', 'ready-made lead', '28 AWG', 'yes, one block with its plug, Homing kit'),
    ('DEC home sensor', 'J1', 'to J9', 4, 'JST SM04B-SRSS-TB', 'JST SHR-04V-S-B', 'ready-made lead', '28 AWG', 'yes, one block with its plug, Homing kit'),
    ('RA motor 17HM15-0904S', 'in line', 'to MOT1', 4, 'motor half: JST PALR-04VF', 'board half: JST PAP-04V-S', 'SPAL-001T-P0.5 and SPHD-001T-P0.5', '26 AWG', 'yes'),
    ('DEC motor 17HM15-0904S', 'in line', 'to MOT2', 4, 'motor half: JST PAP-04V-S', 'board half: JST PALR-04VF', 'SPHD-001T-P0.5 and SPAL-001T-P0.5', '26 AWG', 'yes'),
    ('RA brake SWB-003', 'in line', 'to P3', 2, 'brake half: JST PALR-02VF', 'board half: JST PAP-02V-S', 'SPAL-001T-P0.5 and SPHD-001T-P0.5', '26 AWG', 'yes'),
    ('Wi-Fi module T-01 C3', 'header', 'ribbon to H2', 8, 'male header 2 x 4, 2.54', 'six wires soldered, sleeved', '', '28 AWG', 'yes'),
    ('Wi-Fi module T-01 C3', 'U.FL', 'antenna C19', 1, 'U.FL', 'U.FL plug of the lead C16', '', 'coax 1.13', 'yes'),
    ('rear plate SB-04', 'antenna', 'Wi-Fi stick C19', 1, 'RP-SMA socket of the lead C16', 'stick C19', '', 'coax 1.13', 'yes'),
    ('rear plate SB-04', 'button', 'to J6', 4, 'APEM IRR1S422L0G, two lugs, two leads of the lamp', 'three wires soldered, sleeved', '', '26 AWG', 'yes'),
    ('GPS antenna C17', 'lead', 'to JP1', 1, 'lead of the antenna', 'U.FL plug', '', 'coax 1.13', 'yes'),
    ('housing SB-13', 'inlet', '12 V supply', 2, 'Amass XT60E1-M', 'Amass XT60H-F', 'soldered', '14 AWG', 'yes'),
    ('housing SB-13', 'base', 'Polar Base Light', 4, 'GX12-4 socket, male pins', 'GX12-4 plug', 'soldered', '22 and 26 AWG', 'yes'),
    ('base, board ERB V2.0', 'GEAR', 'azimuth motor of the base', 4, 'JST B4B-XH-A', 'JST XHP-4', 'SXH-001T-P0.6', '24 AWG of the lead, cut to 0.40 m', 'yes'),
    ('base, board ERB V2.0', 'SELECTOR', 'altitude motor of the base', 4, 'JST B4B-XH-A', 'JST XHP-4', 'SXH-001T-P0.6', '24 AWG of the lead, cut to 0.20 m', 'yes'),
    ('base, board ERB V2.0', '24V and GND', 'cable of the mount, + through the main switch', 4, 'green socket of the board, 3.5 pitch', 'green plug of the board: 24V next to the wall of the cables, then GND, two contacts free', 'screws', '24 AWG', 'yes'),
    ('base, board ERB V2.0', 'GPIO 4 and 5', 'RXD and TXD of the mount', 2, 'pins 2.54', 'socket strip 1 x 2, 8.5 high, wires soldered, heat-shrink tube', 'soldered', '24 AWG', 'yes'),
    ('base, motors 17HS15-1504S-X1', 'socket at the back', 'to GEAR and SELECTOR', 6, 'socket of the motor, 16 wide, 4 of 6 contacts used', 'plug of the lead that comes with the motor, drawn as JST PHR-6 (assumed)', 'fitted', '24 AWG', 'yes'),
]
HEAD = ('Where', 'Name', 'For', 'Contacts', 'On the board or on the part', 'On the cable', 'Contact', 'Wire', 'In 3D')
def write_list():
    f = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'upgrades/sealed-body/boards/linkboard/connectors-v2.1.csv')
    f = os.environ.get('SB_LIST') or f
    with open(f, 'w', encoding='utf-8', newline='') as h: w = csv.writer(h, lineterminator='\n'); w.writerow(HEAD); w.writerows(LIST)
    print('OK ', os.path.basename(f), len(LIST), 'lines, ', sum(1 for q in LIST if q[5]), 'with a plug on a cable'); return f

import FreeCAD as App, Part
V = App.Vector
def box(x0, x1, y0, y1, z0, z1): return Part.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))
def cyl(r, z0, z1, x=0, y=0): return Part.makeCylinder(r, z1 - z0, V(x, y, z0))
def one(s, *q):
    for x in q: s = s.fuse(x)
    s = s.removeSplitter(); return s.Solids[0] if len(s.Solids) == 1 else s

def clean(O):
    """each shape must be one valid solid"""
    Q = []
    for s, c in O: assert len(s.Solids) == 1 and s.isValid(), (len(s.Solids), s.isValid(), s.BoundBox); Q.append((s.Solids[0], c))
    return Q

# ---- plugs of JST: circuits, pitch, width at each end of the row, flange (y0, y1, height), part inside the header (margin in width, y0, y1, height), hole for a wire
FAMILY = {'XH': dict(p=2.5, e=2.4, fl=(-2.25, 3.45, 2.8), ins=(.95, -1.4, 2.55, 4.7), hole=(2.0, 2.2), ct=(1.5, 1.7)),
          'PA': dict(p=2.0, e=2.0, fl=(-2.95, 2.85, 2.1), ins=(.9, -2.35, 2.25, 5.55), hole=(1.55, 1.7), ct=(1.2, 1.4)),
          'PH': dict(p=2.0, e=1.9, fl=(-1.55, 2.95, 2.0), ins=(.55, -1.17, .45, 4.15), hole=(1.5, 1.6), ct=(1.1, 1.3)),
          'ZH': dict(p=1.5, e=1.5, fl=(-1.7, 1.7, 1.4), ins=(.6, -1.25, 1.15, 3.1), hole=(1.1, 1.3), ct=(.8, 1.0))}
def plug(fam, n, colour=WHITE):
    """crimp housing with its contacts: [(solid, colour)]"""
    q = FAMILY[fam]; a = q['p'] * (n - 1); e = q['e']; y0, y1, h = q['fl']; m, u0, u1, d = q['ins']; wx, wy = q['hole']; cx, cy = q['ct']
    s = box(-e, a + e, y0, y1, 0, h).fuse(box(-e + m, a + e - m, u0, u1, h, h + d))
    if fam == 'XH': s = s.fuse([box(q['p'] * i - .4, q['p'] * i + .4, u0 - .3, u0 + .1, h - .1, h + 1.5) for i in (0, n - 1)])                    # keys: they go in the two slots of the header
    if fam == 'PA': s = s.fuse([box(a / 2 - 1.5, a / 2 + 1.5, y0 - .75, y0 + .01, .2, h)])                    # lever of the lock
    if fam == 'PH': s = s.fuse([box(-e + .1, -e + .9, u0, u1, h, h + 2), box(a + e - .9, a + e - .1, u0, u1, h, h + 2)])
    step = box(-e - 1, a + e + 1, .1, 9, h + 1.2, 99) if fam == 'PH' else box(-99, -98, 0, 1, 0, 1)      # the header of the PH family is thicker inside, on the side of the board
    s = s.cut(step).cut(Part.makeCompound([box(q['p'] * i - wx / 2, q['p'] * i + wx / 2, -wy / 2, wy / 2, -1, h + d - .8) for i in range(n)])).cut(Part.makeCompound([box(q['p'] * i - .4, q['p'] * i + .4, -.4, .4, h, h + d + 1) for i in range(n)]))
    O = [(one(s), colour)]
    for i in range(n): x = q['p'] * i; O.append((one(box(x - cx / 2, x + cx / 2, -cy / 2, cy / 2, 3.0, h + d - .85).cut(box(x - .36, x + .36, -.36, .36, 2.9, h + d + 1)).cut(step)), GOLD))
    return clean(O)
def inline(n, flip=False):
    """JST PALR-0nVF and PAP-0nV-S joined, 20 long: the wires of the PALR half come out at z = 0, those of the PAP half at z = 20. y = thickness"""
    a = 2.0 * (n - 1); e = 3.7; hole = lambda z0, z1: Part.makeCompound([box(2 * i - .8, 2 * i + .8, -.85, .85, z0, z1) for i in range(n)])
    r = box(-e + .7, a + e - .7, -2.7, 2.7, 0, 9).fuse([box(-e, a + e, -3.4, 3.4, 8, 17.9), box(a / 2 - 2, a / 2 + 2, 2.7, 3.4, 2.5, 8)]).cut(box(-2.05, a + 2.05, -2.5, 2.5, 10.5, 18)).cut(hole(-1, 11)).cut(box(a / 2 - 1.6, a / 2 + 1.6, 2.4, 3.5, 13, 18))
    p = box(-2.0, a + 2.0, -2.4, 2.4, 11.6, 17.9).fuse([box(-2.0, a + 2.0, -2.9, 2.9, 17.9, 20), box(a / 2 - 1.4, a / 2 + 1.4, 2.35, 3.3, 13.4, 19.6)]).cut(hole(12.2, 21))
    O = [(one(r), WHITE), (one(p), (.88, .86, .78))]
    for i in range(n): O += [(box(2 * i - .6, 2 * i + .6, -.7, .7, 3, 9.8).fuse(box(2 * i - .25, 2 * i + .25, -.25, .25, 9.8, 16)).removeSplitter(), GOLD), (box(2 * i - .6, 2 * i + .6, -.7, .7, 12.25, 17).cut(box(2 * i - .3, 2 * i + .3, -.3, .3, 12, 16.2)), GOLD)]
    return clean(O)
def ufl():
    """U.FL plug on a coax of 1.13. z = the way it goes in, 0 = top of the plug; the coax comes out along +x, its axis at z = .65"""
    s = cyl(1.35, 0, 1.6).cut(cyl(1.02, .5, 2)).fuse([cyl(.2, .2, 1.3)]).fuse(box(.9, 2.6, -.8, .8, .1, 1.2)).fuse(box(2.6, 3.9, -.72, .72, 0, 1.3)).cut(Part.makeCylinder(.6, 4, V(2.0, 0, .65), V(1, 0, 0))); return [(one(s).Solids[0], GOLD)]
def ribbon_plug():
    """male header 2 x 4 of 2.54 that goes into H2, numbers of H2: 1 at (0, 0), 2 at (0, -2.54), then 2.54 more along x for each pair. Pins 5 and 6 cut. z = the way in, 0 = the end of the plastic on the side of the wires"""
    P = 2.54; O = [(one(box(-1.27, 3 * P + 1.27, -P - 1.27, 1.27, 0, 2.54)), BLACK)]
    for i in range(4):
        for j in (0, 1):
            if i == 2: continue
            x, y = P * i, -P * j; O += [(box(x - .32, x + .32, y - .32, y + .32, -1.6, 0).fuse(box(x - .32, x + .32, y - .32, y + .32, 0, 8.5)).removeSplitter(), GOLD), (cyl(.95, -4.6, -.1, x, y).cut(box(x - .33, x + .33, y - .33, y + .33, -1.61, 0)).cut(cyl(.47, -5, -1.59, x, y)).Solids[0], BLACK)]
    return clean(O)
def key_plugs():
    """what stays in holes 5 and 6 of H2: two short bits of a pin, or a drop of glue. Same axes as ribbon_plug()"""
    return [(box(2 * 2.54 - .3, 2 * 2.54 + .3, y - .3, y + .3, 2.56, 5.5), RED) for y in (0, -2.54)]

# ---- button: axis z toward the outside, 0 = outside face of the plate
def button():
    """APEM IRR1S422L0G: sealed IP67 in front, latching, 16.2 hole with a flat, 100 mA 24 V DC, green lamp. Sizes: page 52 of the IR catalogue. Places of the lugs and of the lamp leads read on its sketch"""
    flat = box(-7.3, 9, -9, 9, -30, 0); bez = Part.makeCone(9.9, 8.6, 5).fuse(cyl(9.9, 0, .01)).removeSplitter()
    head = Part.makeCylinder(8, .4, V(0, 0, 5)).fuse(Part.makeCone(8, 6, 1.6, V(0, 0, 5.4))).removeSplitter(); ring = cyl(9.4, -.0, .6)
    body = cyl(8, -13, 0).common(flat).fuse([cyl(7.2, -15.5, -13), cyl(5.6, -17.5, -15.5)]).removeSplitter()
    h = 19 / math.sqrt(3); nut = Part.Face(Part.makePolygon([V(h * math.cos(math.radians(60 * i)), h * math.sin(math.radians(60 * i)), -6) for i in range(7)])).extrude(V(0, 0, 3)).cut(cyl(8.02, -7, 0))
    O = [(one(bez.cut(cyl(8.05, 4.2, 6)).cut(ring)), BLACK), (ring.cut(cyl(8.0, -1, 1)), (.25, .25, .27)), (one(head), (.16, .42, .20)), (cyl(1.6, 6.99, 7.25), (.35, .95, .45)), (one(body), BLACK), (nut.Solids[0], METAL)]
    for y in (-2.8, 2.8): O.append((one(box(-1.4, 1.4, y - .25, y + .25, -20.7, -17.5).cut(Part.makeCylinder(.7, 2, V(0, y - 1, -19.3), V(0, 1, 0)))), GOLD))
    O += [(one(box(-.25, .25, -.95, -.45, -21, -17.5), box(-.25, .25, -2.56, -.5, -20.5, -20.0)), METAL), (box(-.25, .25, .45, .95, -21, -17.5), METAL)]      # minus of the lamp: bent and soldered on the lug of the ground
    return clean(O)

# ---- Wi-Fi module LilyGO T-01 C3, read on the picture of the maker (31.1 points for 1 mm, about 0.2 mm). x from the right edge of the picture, y from the end of its antenna, z = height above the side of the parts
def module():
    W, L, T = 14.5, 24.5, 1.2      # below, x is written as on the picture, from the left edge, and turned round
    box = lambda x0, x1, *q: globals()['box'](W - x1, W - x0, *q); cyl = lambda r, z0, z1, x, y: globals()['cyl'](r, z0, z1, W - x, y)
    B = lambda x, y, dx, dy, h, c, z=0: (box(x - dx / 2, x + dx / 2, y - dy / 2, y + dy / 2, z, z + h), c)
    O = [(one(box(0, W, 0, L, -T, 0)), (.07, .07, .08))]; path = [(1.85, 5.4), (1.85, .65), (3.05, .65), (3.05, 4.2), (4.3, 4.2), (4.3, .65), (5.5, .65), (5.5, 4.2), (6.75, 4.2), (6.75, .65), (7.95, .65), (7.95, 4.4), (9.1, 4.4), (9.1, .65), (13.1, .65)]
    tr = [box(min(a[0], b[0]) - .25, max(a[0], b[0]) + .25, min(a[1], b[1]) - .25, max(a[1], b[1]) + .25, 0, .05) for a, b in zip(path, path[1:])]; O.append((one(tr[0], *tr[1:]), (.72, .58, .30)))
    O += [B(5.14, 7.23, 3.1, 2.6, .35, WHITE), (cyl(1.0, .35, 1.25, 5.14, 7.23).cut(cyl(.8, .5, 2, 5.14, 7.23)).fuse(cyl(.25, .35, 1.2, 5.14, 7.23)).Solids[0], GOLD)]
    O += [B(6.8, 9.97, 3.2, 2.5, .75, METAL), B(5.05, 15.35, 5.0, 5.0, .85, BLACK), B(11.75, 11.65, 5.1, 5.2, 1.8, BLACK, .15)]
    for i in range(4): O += [B(9.85 + 1.27 * i, y, .45, 1.5, .25, METAL) for y in (8.2, 15.1)]
    for x, y, dx, dy in ((1.7, 7.2, .5, 1.0), (7.75, 7.2, .5, 1.0), (13.1, 6.0, 1.0, .5), (1.1, 8.8, 1.0, .5), (4.0, 9.5, 1.0, .5), (1.7, 10.4, .5, 1.0), (4.6, 11.0, .5, 1.0), (3.2, 11.3, 1.0, .5), (1.1, 11.9, 1.0, .5), (.75, 13.8, .6, 1.2), (1.6, 13.8, .5, 1.0), (.95, 16.5, .8, 1.7),
                         (2.1, 18.6, 1.0, .5), (4.7, 18.6, 1.0, .5), (.8, 19.6, .5, 1.0), (1.95, 19.8, .5, 1.0), (8.7, 17.8, 1.0, .5), (8.7, 18.6, 1.0, .5), (10.2, 18.7, .5, 1.0), (11.1, 16.8, 1.0, .5), (13.5, 17.0, 1.2, .6), (13.5, 17.8, 1.2, .6), (13.5, 18.7, 1.2, .6), (13.3, 21.1, .8, 1.6)): O.append(B(x, y, dx, dy, .5, (.70, .62, .50)))
    O.append(B(.9, 22.2, .8, 1.6, .7, (.75, .90, .70))); yc = L - 2.79; xc = W / 2
    O.append((one(box(xc - 5.08, xc + 5.08, yc - 2.54, yc + 2.54, -T - 2.54, -T)), BLACK))
    for i in range(4):
        for j in (0, 1): x, y = xc - 3.81 + 2.54 * i, yc - 1.27 + 2.54 * j; O += [(box(x - .32, x + .32, y - .32, y + .32, -T - 8.4, .5), GOLD), (Part.makeCone(.85, .45, .9, V(W - x, y, 0)).cut(box(x - .32, x + .32, y - .32, y + .32, -1, .5)).Solids[0], METAL)]
    return clean(O)
def tie():
    """small cable tie, 2.5 x 1.1, round the USB cable, through the hole H3 of the link board, in the axes of the mount"""
    z0, z1 = 75.1, 77.6; ring = lambda e: poly([(45.95 + e, 41.35 - e), (45.95 + e, 48.0 + e), (45.4 + e, 48.6 + e), (43.0 - e, 48.6 + e), (42.4 - e, 48.0 + e), (42.4 - e, 45.4), (44.25 - e, 43.4), (44.25 - e, 41.35 - e)], z0, z1)
    return clean([(one(ring(1.1).cut(ring(0)), box(40.2, 42.0, 45.4, 48.4, z0 - .3, z1 + .3).cut(box(41.9, 43, 45, 49, z0 - 1, z1 + 1))), BLACK)])
def poly(P, z0, z1): return Part.Face(Part.makePolygon([V(x, y, z0) for x, y in P + P[:1]])).extrude(V(0, 0, z1 - z0))
import sealed_body_wifi as wifi
def _P(o, x, z): x, z = V(*x), V(*z); y = z.cross(x); return App.Placement(App.Matrix(x.x, y.x, z.x, o[0], x.y, y.y, z.y, o[1], x.z, y.z, z.z, o[2]))
MODULE = _P((wifi.X1 - wifi.MT, wifi.YC + wifi.MW / 2, wifi.ZT - .11 - wifi.ML), (0, -1, 0), (-1, 0, 0))      # antenna down, parts toward the motor

# ---- plugs of the cables. key of the cable, label, shape, placement. XL = back face of the link board
XL = 45.9
def side(z1, up, y, h, yr=None):      # plug of the link board: contact 1 at z1, the others upward or downward, mouth of the header at y, axis of the contacts h above the board, wires out at yr
    s = 1 if y > 0 else -1; return _P((XL + h, yr, z1), (0, 0, up), (0, -s, 0))
PLUGS = [
    ('w3', 'J7 plug JST XHP-2-R', plug('XH', 2, RED), side(59.85, 1, 44.3, 3.75, 47.1), 'XH'), ('button', 'J6 plug JST XHP-3-BK', plug('XH', 3, BLACK), side(67.45, 1, 44.3, 3.75, 47.1), 'XH'),
    ('usb_b', 'J4 plug JST PAP-05V-S', plug('PA', 5), side(79.8, 1, 45, 3.25, 47.1), 'PA'), ('data', 'J5 plug JST PAP-02V-S', plug('PA', 2), side(111.0, 1, 45, 3.25, 47.1), 'PA'),
    ('ra_sensor', 'J8 plug JST ZHR-3', plug('ZH', 3), side(101.4, -1, -36.6, 1.85, -38.0), 'ZH'), ('dec_sensor', 'J9 plug JST PHR-4', plug('PH', 4), side(111.25, -1, -36.6, 3.1, -38.6), 'PH'),
    ('ra_motor', 'in-line JST PALR-04VF + PAP-04V-S', inline(4), _P((34.6, -38.8, 101.3), (0, 0, 1), (0, 1, 0)), 'PAL'), ('dec_motor', 'in-line JST PALR-04VF + PAP-04V-S', inline(4), _P((33.5, -4.2, 104.9), (0, 0, 1), (-1, 0, 0)), 'PAL'),
    ('brake', 'in-line JST PALR-02VF + PAP-02V-S', inline(2), _P((-16.0, 45.4, 55.7), (0, 0, 1), (1, 0, 0)), 'PAL'),
    ('gps', 'U.FL plug on JP1', ufl(), _P((54.5, -1.25, 62.47), (0, 0, -1), (1, 0, 0)), 'U.FL'), ('wifi', 'U.FL plug on the module', ufl(), _P((wifi.X1 - wifi.MT - 2.4, wifi.YC - wifi.MW / 2 + 5.14, wifi.ZT - .11 - wifi.ML + 7.23), (0, -1, 0), (1, 0, 0)), 'U.FL'),
    ('usb_b', 'cable tie 2.5 on the link board', tie(), App.Placement(), ''), ('ribbon', 'plug of H2, pins 5 and 6 cut', ribbon_plug(), _P((45.66, 2.73, 59.42), (0, 0, 1), (1, 0, 0)), ''), ('ribbon', 'holes 5 and 6 of H2 plugged', key_plugs(), _P((45.66, 2.73, 59.42), (0, 0, 1), (1, 0, 0)), '')]
# ---- leads of the two motors of the Polar Base Light, in the axes of the base at 48 degrees, azimuth 0. The motors and the board are in polar_base_erb.py
def _base():
    import polar_base_erb as erb, monture as m
    G = lambda g: App.Placement(App.Matrix(*[v for r in m.pose27(48, 0)[g] for v in r], 0, 0, 0, 1)); L = []; hz = -14.0      # hz: the ties, from the face of the motor. The plug ends at -26
    def loop(P, z0, z1, t):      # flat ring of the thickness t outside the polygon P
        f = Part.Face(Part.makePolygon([V(x, y, z0) for x, y in P + P[:1]])); return Part.Face(f.OuterWire.makeOffset2D(t, 2)).cut(f).Faces[0].extrude(V(0, 0, z1 - z0))
    sleeve = lambda x: Part.makeCylinder(2.65, 12, V(x, 34.2, 18.3), V(0, 1, 0)).cut(Part.makeCylinder(1.95, 14, V(x, 33.2, 18.3), V(0, 1, 0)))
    for key, g, name, mot, xc, south in (('base_az', 'qm2', 'azimuth', 'GEAR', 38.0, 0), ('base_alt', 'qm1', 'altitude', 'SELECTOR', 26.0, 1.15)):
        M = G(g) * erb.MOTORS[g]; e = 21.2
        L += [(key, f'plug of the {name} motor, 6 ways', plug('PH', 6), M * _P((24.3, 5, -26), (0, -1, 0), (0, 0, -1)), 'PH'), (key, f'{mot} plug JST XHP-4', plug('XH', 4), erb.PLACE * _P((erb.b.MOT[mot] + 3.75, 32.63, 17.5), (-1, 0, 0), (0, 0, -1)), 'XH')]
        ring = loop([(-e, e), (e, e), (26.25, 2.3), (26.25, -2.3), (e, -e - south), (-e, -e - south)], hz - 1.8, hz + 1.8, 1.2); head = box(-e - 6.2, -e - 1.1, -3, 3, hz - 2.6, hz + 2.6) if south else box(-3, 3, e + 1.1, e + 6.2, hz - 2.6, hz + 2.6)
        L.append((key, f'cable tie 3.6 round the {name} motor', clean([(one(ring, head), BLACK)]), M, ''))
        L.append((key, f'sleeve of the {name} lead in its notch', clean([(sleeve(xc), BLACK)]), erb.PLACE, ''))
    M = G('qm1') * erb.MOTORS['qm1']; r = lambda y0, y1, w, x: box(-x, x, y0, y1, hz - w, hz + w)      # small tie, behind the altitude motor: round the tie of this motor and the azimuth lead
    L.append(('base_az', 'cable tie 2.5 behind the altitude motor', clean([(one(r(-28.65, -21.2, 3.1, 1.25).cut(r(-27.55, -22.3, 2.0, 3)), box(-2.4, 2.4, -27.5, -23.4, hz + 3.0, hz + 7.0)), BLACK)]), M, ''))
    tube = lambda l, p, u: Part.makeCylinder(1.1, l, V(*p), V(*u)).cut(Part.makeCylinder(.75, l + 2, V(*p) - V(*u), V(*u)))      # heat-shrink tubes on the soldered ends of the cable of the mount, in the axes of the box
    L += [('base', 'heat-shrink tube ' + n, clean([(tube(l, p, u), BLACK)]), erb.PLACE, '') for n, l, p, u in (('on the main switch, from the cable', 2.4, (24.8, 17.4, 14.7), (0, 1, 0)), ('on the main switch, to the green plug', 2.4, (20.1, 17.4, 14.7), (0, 1, 0)),
          ('on the socket strip, GPIO 4', 2.4, (63.15, 8.23, 20.0), (-1, 0, 0)), ('on the socket strip, GPIO 5', 1.5, (67.02, 6.93, 20.0), (0, -1, 0)))]; return L
PLUGS += _base()
def bought():
    """push button and Wi-Fi module, in the axes of the mount, ready for add(*q) of sealed_body.achetes(): name, shape, note, colour, [(moves with, place)]"""
    c = lambda O: Part.makeCompound([s for s, _ in O])
    return [('SB Push button APEM IRR1S422L0G', c(button()), 'Sealed IP67, stays pressed, green lamp, hole 16.2 with a flat, 17.7 behind the 3 mm of the plate, terminals included. It only drives the switch Q1 of the link board: 0.6 mA through its contact, 100 mA allowed, 0.9 mA in its lamp', BLACK, [('body', App.Placement(V(67, 38, 98.5), App.Rotation(V(0, 1, 0), 90)))]),
            ('SB Wi-Fi module LilyGO T-01 C3', c(module()), 'ESP32-C3. Parts and places read on the picture of the maker, about 0.2 mm. Held by the bracket SB-25 and the clamp SB-29. Its pins are in the pocket of the rear plate, six wires go to H2', (.07, .07, .08), [('body', MODULE)])]
def colours(name):
    """[[faces, colour], ...], one for each solid, for a part of bought() or for a plug of PLUGS"""
    O = button() if 'button' in name else module() if 'module' in name and 'U.FL' not in name else next(o for _, l, o, _, _ in PLUGS if l == name); return [[len(s.Faces), list(c)] for s, c in O]

def library():
    import json, monture as m
    d = App.newDocument('lib'); d.Label = 'Connectors v2.1'; x = 0.; col = {}; bad = []; seen = set()
    S = [(l, o, SHEETS.get(f, '')) for _, l, o, _, f in PLUGS] + [('Push button APEM IRR1S422L0G', button(), SHEETS['BUTTON']), ('Wi-Fi module LilyGO T-01 C3', module(), SHEETS['WIFI'])]
    for l, o, link in S:
        if l in seen: continue
        seen.add(l); c = Part.makeCompound([s for s, _ in o]); b = c.BoundBox; f = d.addObject('Part::Feature', 'Connector'); f.Label = l; f.Label2 = ('Simple shape, sizes of the data sheet: ' + link) if link else 'Simple shape'; f.Shape = c
        f.Placement.Base = V(x - b.XMin, -b.YMin, -b.ZMin); x += b.XLength + 8; col[f.Name] = [[len(s.Faces), list(q)] for s, q in o]; bad += [l] * sum(1 for s, _ in o if not s.isValid() or s.ShapeType != 'Solid')
    d.recompute(); d.License = 'GPL-3.0'; d.LicenseURL = 'https://www.gnu.org/licenses/gpl-3.0.html'; d.Comment = 'HEMY upgrade: study, drawn from data sheets, never built or tested'; d.CreatedBy = ''; d.LastModifiedBy = ''
    out = os.environ.get('SB_OUT'); f = (out.rstrip('/') + '/' if out else m.RACINE + 'parts/bought/') + 'Connectors v2.1.FCStd'; d.saveAs(f); json.dump(col, open((out.rstrip('/') + '/' if out else HERE + '/json/couleurs/') + 'parts__bought__Connectors v2.1.json', 'w')); print('PROBLEM' if bad else 'OK ', 'Connectors v2.1', len(col), 'shapes', round(os.path.getsize(f) / 1e6, 2), 'MB', bad)
if (__name__ == '__main__' or os.path.basename(sys.argv[-1]) == 'sealed_body_connectors.py') and not os.environ.get('KIT_DONE'):
    os.environ['KIT_DONE'] = '1'; import traceback
    try:
        write_list()
        if not os.environ.get('LIST'): library()
    except Exception: traceback.print_exc(file=sys.stdout)
    sys.stdout.flush(); os._exit(0)
