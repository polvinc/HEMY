"""HEMY v2.1: all the connectors, board by board and cable by cable, and their shapes. Drawn from the data sheets of the makers, never built, never tested.

  T=100 fc.sh sealed_body_connectors.py      parts/bought/Connectors v2.1.FCStd, its colours, and the list hemy-v2.1/boards/erb/connectors-v2.1.csv
  LIST=1 T=60 fc.sh sealed_body_connectors.py      only the list

LIST: one line for each connector of the mount, the part on the board and the part on the cable. Used for the shopping and to check that nothing is missing in 3D.
PLUGS: the plugs of the cables, in the axes of the mount at home. sealed_body_cables.py puts each one in its cable, so each wire ends in its plug.
bought(): the push button and the Wi-Fi module, ready for add(*q) of sealed_body.achetes().  colours(name): one colour for each solid of these two.
Axes of a plug: x = along the contacts, contact 1 at 0; y = toward the board; z = the way it goes in, 0 = the face where the wires come out.
Shapes: simple, sizes of the data sheets, hollow where the wires go in. Links in SHEETS. """
import os, sys, csv, math
HERE = os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
JST = 'https://www.jst-mfg.com/product/pdf/eng/'
SHEETS = {'XH': JST + 'eXH.pdf', 'PA': JST + 'ePA-F.pdf', 'PAL': JST + 'ePA-F.pdf', 'PH': JST + 'ePH.pdf', 'ZH': JST + 'eZH.pdf', 'SH': JST + 'eSH.pdf', 'U.FL': 'https://www.hirose.com/en/product/series/U.FL',
          'BUTTON': 'https://configured-product-images.s3.amazonaws.com/Datasheets/PVA6.pdf', 'WIFI': 'https://github.com/Xinyuan-LilyGO/T-01C3'}
WHITE, RED, BLACK, METAL, GOLD, YELLOW = (.93, .91, .84), (.75, .10, .08), (.12, .12, .13), (.78, .79, .80), (.80, .66, .32), (.95, .78, .10)

# ---- the list. where, name, for, contacts, on the board: maker and reference, on the cable: maker and reference, contact, wire, in 3D
B_ = 'board FYSETC ERB V2.0'; P_ = 'in line, behind the door +Y'; M_ = 'in line, behind the door -Y'; XH_ = 'SXH-001T-P0.6'; THIN = ' (insulation of 0.8: a bit of heat-shrink tube under the claws of the contact, 0.9 at least)'
LIST = [
    (B_, 'GEAR', 'RA motor', 4, 'JST B4B-XH-A', 'JST XHP-4', XH_, '26 AWG', 'yes'),
    (B_, 'SELECTOR', 'DEC motor', 4, 'JST B4B-XH-A', 'JST XHP-4', XH_, '26 AWG', 'yes'),
    (B_, 'ENDSTOP', 'RA home sensor: S yellow, ground black, + red', 3, 'JST B3B-XH-A (assumed)', 'JST XHP-3', XH_, '28 AWG of the lead' + THIN, 'yes'),
    (B_, 'SENSOR', 'DEC home sensor: S yellow, ground black, + red', 3, 'JST B3B-XH-A (assumed)', 'JST XHP-3', XH_, '28 AWG of the lead' + THIN, 'yes'),
    (B_, 'SERVO', 'trigger of the module D4184: S and ground, the + stays empty', 2, 'JST B3B-XH-A (assumed)', 'JST XHP-3, 2 contacts', XH_, '26 AWG', 'yes'),
    (B_, 'J8', 'USB of the saddle: 1 ground, 2 D+, 3 D-, 4 stays empty', 3, 'male header 1 x 4, 2.54', 'female strip 1 x 4, 2.54, 8.5 high', 'soldered', '26 AWG', 'yes'),
    (B_, 'GPIO, signals', 'Wi-Fi 28 and 29, memory 2 and 3, base 4 and 5', 6, 'male header 3 x 12, 2.54', 'female strip 1 x 12, 2.54, 8.5 high, glued to the two next ones', 'soldered', '28 and 26 AWG', 'yes'),
    (B_, 'GPIO, ground', 'Wi-Fi and memory, on the five upper pins', 2, 'the same header', 'female strip 1 x 5, 2.54, 8.5 high', 'soldered', '28 AWG', 'yes'),
    (B_, 'GPIO, 3.3 V', 'Wi-Fi and memory, on the five upper pins', 2, 'the same header', 'female strip 1 x 5, 2.54, 8.5 high', 'soldered', '28 AWG', 'yes'),
    (B_, 'green socket, contacts 1 and 2', '12 V from the power board, and to the boost converter', 2, 'pads under the board, 3.5 pitch', 'wires soldered, no connector', '', '22 and 24 AWG', 'yes'),
    (B_, 'USB-C', 'only on the table, to load the program', 16, 'USB-C', '', '', '', 'yes, not used'),
    (B_, 'ENCODER, RGB', '', 6, 'JST B3B-XH-A (assumed)', '', '', '', 'yes, not used'),
    (P_, '12 V', 'power board to the pads of the board ERB. The live side has the hollow contacts', 2, 'power board half: JST PAP-02V-S', 'rear plate half: JST PALR-02VF', 'SPHD-001T-P0.5 and SPAL-001T-P0.5', '22 AWG, insulation of 1.5 at most: UL1061 or thinner, not UL1007', 'yes'),
    (P_, 'BUTTON', 'push button to the power board', 4, 'power board half: JST PAP-04V-S', 'button half: JST PALR-04VF', 'SPHD-001T-P0.5 and SPAL-001T-P0.5', '26 AWG', 'yes'),
    (P_, 'BRAKE', 'module D4184 to the brake. 3 ways, the middle one empty: it cannot be joined with the live 12 V half, which has 2', 2, 'brake half: JST PALR-03VF, 2 contacts', 'module half: JST PAP-03V-S, 2 contacts', 'SPAL-001T-P0.5 and SPHD-001T-P0.5', '26 AWG', 'yes'),
    (P_, 'USB and BASE', '1 ground, 2 D+, 3 D-: USB cable of the saddle to J8. 4 TXD, 5 RXD: data wires of the base to GPIO 4 and 5', 5, 'cable half: JST PAP-05V-S', 'rear plate half: JST PALR-05VF', 'SPHD-002T-P0.5 (USB cable), SPHD-001T-P0.5 (base) and SPAL-001T-P0.5', '28 and 26 AWG', 'yes'),
    (M_, 'RA', 'RA motor to GEAR', 4, 'motor half: JST PALR-04VF', 'board half: JST PAP-04V-S', 'SPAL-001T-P0.5 and SPHD-001T-P0.5', '26 AWG', 'yes'),
    (M_, 'DEC', 'DEC motor to SELECTOR', 4, 'motor half: JST PAP-04V-S', 'board half: JST PALR-04VF', 'SPHD-001T-P0.5 and SPAL-001T-P0.5', '26 AWG', 'yes'),
    ('boost converter MT3608', 'IN and OUT', '12 V in, 24 V out', 4, 'pads', 'wires soldered, no connector', '', '24 AWG', 'yes'),
    ('module D4184', 'supply and OUT', '24 V in, brake out, diode 1N4007 on OUT', 4, 'screw terminals', 'bare ends, ferrules without a plastic collar', '', '24 and 26 AWG', 'yes, places assumed'),
    ('module D4184', 'TRIG and GND', 'to SERVO', 2, 'pads', 'wires soldered, no connector', '', '26 AWG', 'yes, places assumed'),
    ('memory FRAM', '3.3 V, ground, SCL, SDA', 'to the GPIO strips', 4, 'pads, 2.54', 'wires soldered, no connector', '', '28 AWG', 'yes, places assumed'),
    ('power board', 'IN, SADDLE, MOUNT', '12 V. A second red wire in MOUNT +: 12 V of the Polar Base, to contact 2 of INPUT', 7, 'wires soldered, no connector', '', '', '16 and 22 AWG', 'yes, without the second wire of MOUNT +'),
    ('power board', 'C, G, L+, L-', 'push button: contact, ground, lamp +, lamp -', 4, 'wires soldered, no connector', '', '', '26 AWG', 'yes'),
    ('power board', 'F1, F2', 'fuses', 4, 'Keystone 3549-2', 'MINI fuses, F1 10 A (red) and F2 3 A (violet)', '', '', 'yes'),
    ('cradle SB-17', 'INPUT', '12 V from the flange. The cable from the flange is live: it has the female half. Middle contact: 12 V of the Polar Base, back to the flange', 3, 'Amass MR30-M', 'Amass MR30-F', 'soldered', '16 AWG, middle contact 22 AWG', 'yes, the pair as one block, without the middle wire'),
    ('cradle SB-17', 'SADDLE', '12 V to the saddle', 2, 'Amass XT30U-F', 'Amass XT30U-M', 'soldered', '16 AWG', 'yes'),
    ('saddle 12 V board', 'J2', '12 V out', 2, 'Amass XT60PW-F', 'of the user', '', '', 'yes'),
    ('saddle 12 V board', 'J3, J4', '12 V out', 2, 'Same Sky PJ-063AH, 5.5 x 2.1', 'of the user', '', '', 'yes'),
    ('saddle 12 V board', 'W1, W2', '12 V in', 2, 'wires soldered, no connector', '', '', '16 AWG', 'yes'),
    ('saddle USB board', 'J1', 'USB-C, computer', 16, 'GCT USB4105-GF-A-060', 'of the user', '', '', 'yes'),
    ('saddle USB board', 'P1 to P5', 'USB cable to the plug USB and BASE', 5, 'wires soldered, no connector', '', '', '28 AWG', 'yes'),
    ('RA home sensor', 'J1', 'to ENDSTOP', 4, 'JST SM04B-SRSS-TB', 'JST SHR-04V-S-B', 'ready-made lead', '28 AWG', 'yes, one block with its plug, Homing kit'),
    ('DEC home sensor', 'J1', 'to SENSOR', 4, 'JST SM04B-SRSS-TB', 'JST SHR-04V-S-B', 'ready-made lead', '28 AWG', 'yes, one block with its plug, Homing kit'),
    ('Wi-Fi module T-01 C3', 'header', 'to the GPIO strips: contacts 1, 2, 7 and 8', 4, 'male header 2 x 4, 2.54', 'four wires soldered, sleeved', '', '28 AWG', 'yes'),
    ('Wi-Fi module T-01 C3', 'U.FL', 'antenna C19', 1, 'U.FL', 'U.FL plug of the lead C16', '', 'coax 1.13', 'yes'),
    ('rear plate SB-04', 'antenna', 'Wi-Fi stick C19', 1, 'SMA socket of the lead, Siretta ASMG010XD113S11, 100 mm', 'stick C19, plain SMA', '', 'coax 1.13', 'yes'),
    ('rear plate SB-04', 'button', 'to the plug BUTTON', 4, 'E-Switch PVA6LRE21211, four solder lugs', 'four wires soldered, sleeved', '', '26 AWG', 'yes'),
    ('housing SB-13', 'inlet', '12 V supply', 2, 'Amass XT60E1-M', 'Amass XT60H-F', 'soldered', '14 AWG', 'yes'),
    ('housing SB-13', 'base', 'Polar Base', 4, 'GX12-4 socket, male pins', 'GX12-4 plug', 'soldered', '22 and 26 AWG', 'yes'),
    ('base, board ERB V2.0', 'GEAR', 'azimuth motor of the base', 4, 'JST B4B-XH-A', 'JST XHP-4', 'SXH-001T-P0.6', '24 AWG of the lead, cut to 0.22 m', 'yes'),
    ('base, board ERB V2.0', 'SELECTOR', 'altitude motor of the base', 4, 'JST B4B-XH-A', 'JST XHP-4', 'SXH-001T-P0.6', '24 AWG of the lead, cut to 0.25 m', 'yes'),
    ('base, board ERB V2.0', '24V and GND', 'cable of the mount, + through the main switch', 4, 'green socket of the board, 3.5 pitch', 'green plug of the board: 24V next to the wall of the cables, then GND, two contacts free', 'screws', '24 AWG', 'yes'),
    ('base, board ERB V2.0', 'GPIO 4 and 5', 'RXD and TXD of the mount', 2, 'pins 2.54', 'socket strip 1 x 2, 8.5 high, wires soldered, heat-shrink tube', 'soldered', '24 AWG', 'yes'),
    ('base, motors 17HS15-1504S-X1', 'socket at the back', 'to GEAR and SELECTOR', 6, 'socket of the motor, 16 wide, 4 of 6 contacts used', 'plug of the lead that comes with the motor, drawn as JST PHR-6 (assumed)', 'fitted', '24 AWG', 'yes'),
]
HEAD = ('Where', 'Name', 'For', 'Contacts', 'On the board or on the part', 'On the cable', 'Contact', 'Wire', 'In 3D')
def write_list():
    f = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'hemy-v2.1/boards/erb/connectors-v2.1.csv')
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
def inline(n, empty=()):
    """JST PALR-0nVF and PAP-0nV-S joined, empty = places without a contact, 20 long: the wires of the PALR half come out at z = 0, those of the PAP half at z = 20. y = thickness"""
    a = 2.0 * (n - 1); e = 3.7; hole = lambda z0, z1: Part.makeCompound([box(2 * i - .8, 2 * i + .8, -.85, .85, z0, z1) for i in range(n)])
    r = box(-e + .7, a + e - .7, -2.7, 2.7, 0, 9).fuse([box(-e, a + e, -3.4, 3.4, 8, 17.9), box(a / 2 - 2, a / 2 + 2, 2.7, 3.4, 2.5, 8)]).cut(box(-2.05, a + 2.05, -2.5, 2.5, 10.5, 18)).cut(hole(-1, 11)).cut(box(a / 2 - 1.6, a / 2 + 1.6, 2.4, 3.5, 13, 18))
    p = box(-2.0, a + 2.0, -2.4, 2.4, 11.6, 17.9).fuse([box(-2.0, a + 2.0, -2.9, 2.9, 17.9, 20), box(a / 2 - 1.4, a / 2 + 1.4, 2.35, 3.3, 13.4, 19.6)]).cut(hole(12.2, 21))
    O = [(one(r), WHITE), (one(p), (.88, .86, .78))]
    for i in (q for q in range(n) if q not in empty): O += [(box(2 * i - .6, 2 * i + .6, -.7, .7, 3, 9.8).fuse(box(2 * i - .25, 2 * i + .25, -.25, .25, 9.8, 16)).removeSplitter(), GOLD), (box(2 * i - .6, 2 * i + .6, -.7, .7, 12.25, 17).cut(box(2 * i - .3, 2 * i + .3, -.3, .3, 12, 16.2)), GOLD)]
    return clean(O)
def ufl():
    """U.FL plug on a coax of 1.13. z = the way it goes in, 0 = top of the plug; the coax comes out along +x, its axis at z = .65"""
    s = cyl(1.35, 0, 1.6).cut(cyl(1.02, .5, 2)).fuse([cyl(.2, .2, 1.3)]).fuse(box(.9, 2.6, -.8, .8, .1, 1.2)).fuse(box(2.6, 3.9, -.72, .72, 0, 1.3)).cut(Part.makeCylinder(.6, 4, V(2.0, 0, .65), V(1, 0, 0))); return [(one(s).Solids[0], GOLD)]

# ---- button: axis z toward the outside, 0 = outside face of the plate
def button():
    """E-Switch PVA6LRE21211: sealed IP67, latching, 16 mm hole, M16 x 1, 2 A 36 V DC, red ring. Sizes: page 5 of the PVA6 data sheet. Assumed: the nut, 19 across flats and 3 thick, and the O-ring. Terminals: 1 and 2 = contact, on y; + and - = lamp, on x. One wire on each of the four lugs"""
    flat = box(-7.3, 9, -9, 9, -30, 0); head = Part.makeCylinder(9.25, .8).fuse(Part.makeCone(9.25, 6.2, 1.2, V(0, 0, .8))).removeSplitter().cut(cyl(6.0, -1, 3)); lamp = cyl(6.0, .5, 2.0).cut(cyl(5.2, -1, 3)); cap = cyl(5.2, .5, 2.2)
    body = cyl(8, -8.5, .5).common(flat.fuse(box(-9, 9, -9, 9, 0, 1))).fuse([cyl(7.4, -12.3, -8.5), cyl(6.6, -19.6, -12.3)]).removeSplitter()
    h = 19 / math.sqrt(3); nut = Part.Face(Part.makePolygon([V(h * math.cos(math.radians(60 * i)), h * math.sin(math.radians(60 * i)), -6) for i in range(7)])).extrude(V(0, 0, 3)).cut(cyl(8.02, -7, 0))
    O = [(one(head), METAL), (lamp, (.85, .12, .10)), (one(cap), METAL), (one(body), BLACK), (nut.Solids[0], METAL)]
    for y in (-4.7, 4.7): O.append((one(box(-1, 1, y - .25, y + .25, -24.1, -19.6).cut(Part.makeCylinder(.6, 2, V(0, y - 1, -22.4), V(0, 1, 0)))), GOLD))
    for x in (-4.375, 4.375): O.append((one(box(x - .2, x + .2, -1, 1, -24.1, -19.6).cut(Part.makeCylinder(.6, 2, V(x - 1, 0, -22.4), V(1, 0, 0)))), GOLD))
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
def tie(q):
    """small cable tie, 2.5 wide and 1.1 thick, round the wires of a bundle: polygons, axis and head from the key "ties" of json/cables-v2.1.json, in the axes of the mount"""
    u = V(*q['axis']); u.normalize(); w = q['width']; c, a, _ = [V(*p) for p in q['head']]; o = V(*q['inner'][0]); flat = lambda p: V(*p) - u * ((V(*p) - o).dot(u))
    pr = lambda P, l: Part.Face(Part.makePolygon([flat(p) - u * (l / 2) for p in P + P[:1]])).extrude(u * l)
    head = Part.makeBox(2.8, 4.4, 4.2, V(-1.4, -2.2, -2.1)); head.Placement = _P(c, a, u)
    return clean([(one(pr(q['outer'], w).fuse(head).cut(pr(q['inner'], 9))), BLACK)])
def tie_base():
    """adhesive base for a small tie, about 13 x 13 x 3.4 (assumed), on the inside face of the rear plate, x = 55, beside the pocket: the tie passes under its bridge"""
    y, z = 38.5, 35.5; b = box(53.5, 55, y - 6.5, y + 6.5, z - 6.5, z + 6.5).fuse([box(51.65, 52.25, y - 2.2, y + 2.2, z - 3, z + 3), box(52.2, 53.6, y - 2.2, y + 2.2, z - 3, z - 1.4), box(52.2, 53.6, y - 2.2, y + 2.2, z + 1.4, z + 3)]); return clean([(one(b), (.80, .80, .78))])
def ties():
    import json
    return [(c['key'], q['label'], tie(q), App.Placement(), '') for c in json.load(open(HERE + '/json/cables-v2.1.json', encoding='utf-8')) for q in c.get('ties', ())]
import sealed_body_wifi as wifi
def _P(o, x, z): x, z = V(*x), V(*z); y = z.cross(x); return App.Placement(App.Matrix(x.x, y.x, z.x, o[0], x.y, y.y, z.y, o[1], x.z, y.z, z.z, o[2]))
MODULE = _P((wifi.X1 - wifi.MT, wifi.YC + wifi.MOVE + wifi.MW / 2, wifi.ZT - .11 - wifi.ML), (0, -1, 0), (-1, 0, 0))      # antenna down, parts toward the motor

# ---- plugs of the cables. key of the cable, label, shape, placement
import sealed_body_electronics as erb
def _board(x, y, n):      # plug JST XHP on a socket of the ERB board: middle of the row of contacts along the board and across it. Contact 0 of plug() on the side of the motor end of the board
    return erb.place * _P((x + 1.25 * (n - 1), y, 9.8), (-1, 0, 0), (0, 0, -1))
def sleeve(p, u, l=4.0, ro=1.1, ri=.72):
    """heat-shrink tube on a soldered end: from p along u"""
    u = V(*u); u.normalize(); p = V(*p); return clean([(Part.makeCylinder(ro, l, p, u).cut(Part.makeCylinder(ri, l + 2, p - u, u)).Solids[0], BLACK)])
def sleeves(L, **k): return [q for p, u in L for q in sleeve(p, u, **k)]
def diode():
    """1N4007 on the two OUT terminals of the D4184, upright beside the wires: cathode, the grey ring, to OUT +. Body 2.7 x 5.2, one lead folded back"""
    a, c = erb.at(1, 0, erb.TERM_Y[0], erb.TERM_Z), erb.at(1, 0, erb.TERM_Y[1], erb.TERM_Z); y = (a[1] + c[1]) / 2; x = a[0] - 3.4; z = a[2] - 8.2
    body = Part.makeCylinder(1.35, 5.2, V(x, y, z)); ring = Part.makeCylinder(1.38, .9, V(x, y, z + 3.9)).cut(Part.makeCylinder(1.35, 2, V(x, y, z + 3.4))); return clean([(body, BLACK), (ring.Solids[0], METAL)])
INLINE_12V, INLINE_BUTTON, INLINE_BASE = (38.0, 48.0, 61.0), (38.0, 48.0, 70.8), (18.0, 48.1, 15.2)      # in-line plugs behind the door +Y: first contact, on the side of the rear plate. INLINE_BASE: 0.4 from the head of a screw of the brake support, 0.5 from the door
def _g(row, i): return erb.on(erb.GPIO[0] - erb.P * i, erb.GPIO[1][row], 2.5 + erb.STRIP)      # back of the strip above pin i of a row
PIN = {29: 0, 28: 1, 27: 2, 26: 3, 7: 4, 6: 5, 5: 6, 4: 7, 3: 8, 2: 9, 18: 10, 12: 11}      # place of each GPIO along the header, from the upper end
def gpio(n): return _g(2, PIN[n])
def ground(i): return _g(1, i)
def v33(i): return _g(0, i)
def j8(i): return erb.on(*erb.PJ8[i], 2.5 + erb.STRIP)
OUT = (-1, 0, 0)      # wires leave the strips toward the motors
RES = (0, -.874, .486); RES4, RES5 = (47.0, 22.8, 43.6), (47.0, 24.16, 46.05)      # the two 1 kOhm resistors of the data wires, each in a heat-shrink tube 2.6 x 10: direction, from the in-line plug to the GPIO strip, and lower end
PLUGS = [
    ('w3', 'in-line JST PALR-02VF + PAP-02V-S, 12 V', inline(2), _P(INLINE_12V, (0, 0, 1), (-1, 0, 0)), 'PAL'),
    ('button', 'in-line JST PALR-04VF + PAP-04V-S', inline(4), _P(INLINE_BUTTON, (0, 0, 1), (-1, 0, 0)), 'PAL'),
    ('ra_motor', 'in-line JST PALR-04VF + PAP-04V-S', inline(4), _P((34.6, -38.8, 101.3), (0, 0, 1), (0, 1, 0)), 'PAL'), ('ra_motor', 'GEAR plug JST XHP-4', plug('XH', 4), _board(erb.b.MOT['GEAR'], 32.63, 4), 'XH'),
    ('dec_motor', 'in-line JST PALR-04VF + PAP-04V-S', inline(4), _P((33.5, -4.2, 104.9), (0, 0, 1), (-1, 0, 0)), 'PAL'), ('dec_motor', 'SELECTOR plug JST XHP-4', plug('XH', 4), _board(erb.b.MOT['SELECTOR'], 32.63, 4), 'XH'),
    ('brake', 'in-line JST PALR-03VF + PAP-03V-S, middle contact empty', inline(3, (1,)), _P((-16.0, 45.4, 54.7), (0, 0, 1), (1, 0, 0)), 'PAL'), ('brake', 'diode 1N4007 on the terminals OUT', diode(), App.Placement(), ''),
    ('trigger', 'SERVO plug JST XHP-3', plug('XH', 3), _board(erb.SX3[1], erb.SOCK3['SERVO'], 3), 'XH'),
    ('ra_sensor', 'ENDSTOP plug JST XHP-3', plug('XH', 3), _board(erb.SX3[1], erb.SOCK3['ENDSTOP'], 3), 'XH'), ('dec_sensor', 'SENSOR plug JST XHP-3', plug('XH', 3), _board(erb.SX3[1], erb.SOCK3['SENSOR'], 3), 'XH'),
    ('link', 'in-line JST PALR-05VF + PAP-05V-S', inline(5), _P(INLINE_BASE, (0, 0, 1), (-1, 0, 0)), 'PAL'), ('link', 'foam tape under the in-line plug', [(box(1, 9, 45.4, 50.8, 10, 11.5).Solids[0], WHITE)], App.Placement(), ''),
    ('link', 'heat-shrink tubes on J8', sleeves([(j8(i), OUT) for i in (0, 1, 2)], l=3.0), App.Placement(), ''), ('link', 'heat-shrink tubes on the GPIO strips, base', sleeves([(gpio(n), OUT) for n in (4, 5)]), App.Placement(), ''),
    ('link', 'two resistors 1 kOhm in heat-shrink tube', sleeves([(p, RES) for p in (RES4, RES5)], l=10.0, ro=1.3), App.Placement(), ''),
    ('fram', 'heat-shrink tubes on the GPIO strips, memory', sleeves([(p, OUT) for p in (v33(3), ground(3), gpio(2), gpio(3))]), App.Placement(), ''), ('wifi_pins', 'heat-shrink tubes on the GPIO strips, Wi-Fi', sleeves([(p, OUT) for p in (v33(0), ground(0), gpio(28), gpio(29))]), App.Placement(), ''),
    ('wifi', 'U.FL plug on the module', ufl(), _P((wifi.X1 - wifi.MT - 2.4, wifi.YC + wifi.MOVE - wifi.MW / 2 + 5.14, wifi.ZT - .11 - wifi.ML + 7.23), (0, -1, 0), (1, 0, 0)), 'U.FL')]
PLUGS += [('link', 'adhesive base of the tie', tie_base(), App.Placement(), '')] + ties()
# ---- plugs of the leads of the two motors of the Polar Base and ends of the mount cable, in the axes of the base at 48 degrees, azimuth 0. The motors and the board are in polar_base_box.py
def _base():
    import polar_base_box as x, monture as m
    b = x.b; G = lambda g: App.Placement(App.Matrix(*[v for r in m.pose27(48, 0)[g] for v in r], 0, 0, 0, 1)); L = []; zc = b.Z_CAB
    sleeve = lambda c: Part.makeCylinder(2.65, 12, V(-30.4, c, zc), V(1, 0, 0)).cut(Part.makeCylinder(2.05, 14, V(-31.4, c, zc), V(1, 0, 0)))
    for key, g, name, mot in (('base_az', 'qm2', 'azimuth', 'GEAR'), ('base_alt', 'qm1', 'altitude', 'SELECTOR')):
        L += [(key, f'plug of the {name} motor, 6 ways', plug('PH', 6), G(g) * x.MOTORS[g] * _P((24.3, 5, -26), (0, -1, 0), (0, 0, -1)), 'PH'), (key, f'{mot} plug JST XHP-4', plug('XH', 4), x.PLACE * _P((b.MOT[mot] + 3.75, 32.63, b.Z_TOP + 9.8), (-1, 0, 0), (0, 0, -1)), 'XH')]
        L.append((key, f'sleeve of the {name} lead in its hole', clean([(sleeve(b.Y_CABLE[name + ' lead']), BLACK)]), x.PLACE, ''))
    tube = lambda l, p, u: Part.makeCylinder(1.1, l, V(*p), V(*u)).cut(Part.makeCylinder(.75, l + 2, V(*p) - V(*u), V(*u))); xe = b.XI0 + b.SW_BODY[0]; lx, ly = b.LINK      # heat-shrink tubes on the soldered ends of the cable of the mount, in the axes of the box
    L += [('base', 'heat-shrink tube ' + n, clean([(tube(l, p, u), BLACK)]), x.PLACE, '') for n, l, p, u in (('on the main switch, from the cable', 1.6, (xe, b.Y_SW, b.Z_SW), (1, 0, 0)), ('on the main switch, to the green plug', 1.6, (xe, b.Y_SW - 4.7, b.Z_SW), (1, 0, 0)),
          ('on the socket strip, GPIO 4', 1.5, (lx - 2.6, ly, 20.0), (-1, 0, 0)), ('on the socket strip, GPIO 5', 1.5, (lx + 1.27, ly - 1.3, 20.0), (0, -1, 0)))]; return L
PLUGS += _base()
def bought():
    """push button and Wi-Fi module, in the axes of the mount, ready for add(*q) of sealed_body.achetes(): name, shape, note, colour, [(moves with, place)]"""
    c = lambda O: Part.makeCompound([s for s, _ in O])
    return [('SB Push button E-Switch PVA6L', c(button()), 'PVA6LRE21211. Sealed IP67, stays pressed, red ring, hole 16.2, 21.1 behind the 3 mm of the plate, terminals included. Four wires, one on each lug, to the power board in the cradle SB-17, which switches the 12 V of the mount', METAL, [('body', App.Placement(V(67, 38, 98.5), App.Rotation(V(0, 1, 0), 90)))]),
            ('SB Wi-Fi module LilyGO T-01 C3', c(module()), 'ESP32-C3. Parts and places read on the picture of the maker, about 0.2 mm. Held by the bracket SB-25 and the clamp SB-29. Its pins are in the pocket of the rear plate, four wires go to the GPIO strips of the board ERB', (.07, .07, .08), [('body', MODULE)])]
def colours(name):
    """[[faces, colour], ...], one for each solid, for a part of bought() or for a plug of PLUGS"""
    O = button() if 'button' in name else module() if 'module' in name and 'U.FL' not in name else next(o for _, l, o, _, _ in PLUGS if l == name); return [[len(s.Faces), list(c)] for s, c in O]

def library():
    import json, monture as m
    d = App.newDocument('lib'); d.Label = 'Connectors v2.1'; x = 0.; col = {}; bad = []; seen = set()
    S = [(l, o, SHEETS.get(f, '')) for _, l, o, _, f in PLUGS] + [('Push button E-Switch PVA6L', button(), SHEETS['BUTTON']), ('Wi-Fi module LilyGO T-01 C3', module(), SHEETS['WIFI'])]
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
