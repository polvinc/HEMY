"""Controller of the Polar Base Light for HEMY v2.1: board FYSETC ERB V2.0 in the printed box PL-P17 / PL-P18, flat on the east cheek PL-B03. Never built, never tested.

  T=100 fc.sh polar_base_erb.py              PL-P17 and PL-P18 as FreeCAD files (from the published STEP files), the library "PL ERB parts" and its colours
  CHECK=1 T=100 fc.sh polar_base_erb.py      reads the files again: volumes, places, overlaps between the parts

The box is drawn in upgrades/polar-base-light/cad/controller_box_erb.py (build123d). This script changes nothing there: it reads the numbers of that file and of params.py, so that both always agree.
The bought parts are simple shapes, as in that file: sizes [M] of the maker's drawing, [H] assumed. The 3D model of the maker is not used here: its licence was not checked.
Axes of the library: those of the box as printed, x along the board from its USB end, z from the outer face to the cheek. PLACE puts them on the base at azimuth 0, like place() there.

For a complete file, in sealed_body_assembly.py, just before "_se = m.se":
    import polar_base_erb as erb; erb.install(m)
It adds the group "qerb" to monture.py in memory, takes the present box "qm3" (PL-P13, PL-P14) out of the line of the motors, and changes no file."""
import os, sys, math, json, ast
HERE = os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import FreeCAD as App, Part, codes
V, ROOT = App.Vector, os.path.dirname(os.path.dirname(HERE.rstrip('/'))) + '/'
CAD = ROOT + 'upgrades/polar-base-light/cad/'
LIB = 'parts/polar-base-light/PL ERB parts'
PRINTED = {'PL-P17': 'upgrades/polar-base-light/erb/step/PL-P17 Controller box ERB.step', 'PL-P18': 'upgrades/polar-base-light/erb/step/PL-P18 Controller back plate ERB.step'}
GROUP, KEYS = 'qerb', {'PL-P17': 'lp17', 'PL-P18': 'lp18'}


def numbers(file, **known):
    """the plain numbers at the top level of a script, without running the rest of it"""
    ns = dict(known, math=math)
    for n in ast.parse(open(CAD + file, encoding='utf-8').read()).body:
        if isinstance(n, (ast.Assign, ast.FunctionDef, ast.For)):
            try: exec(compile(ast.Module([n], []), file, 'exec'), ns)
            except Exception: pass      # a line that needs the CAD library
    return type('N', (), ns)


b, p = numbers('controller_box_erb.py'), numbers('params.py')
k = numbers('motors.py', p=p)
PLACE = App.Placement(V(p.X_OUT + b.T_BACK + b.ZI1, b.Y_NORTH - b.XI1 - b.W, b.Z_BOTTOM + b.YI1 + b.W), App.Rotation(V(0, 1, 0), V(0, 0, -1), V(-1, 0, 0), 'XYZ'))      # box -> base, azimuth 0: x to the north, y down, z toward the cheek
BACK = App.Placement(V(0, 0, b.ZI1 + b.T_BACK), App.Rotation(V(1, 0, 0), 180))      # PL-P18 as printed -> in the box
M4 = [(y - (b.Y_NORTH - b.XI1 - b.W), b.Z_BOTTOM + b.YI1 + b.W - z) for y, z in p.CHEEK_M4]

box = lambda x0, x1, y0, y1, z0, z1: Part.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))
cyl = lambda d, x, y, z0, z1: Part.makeCylinder(d / 2, z1 - z0, V(x, y, z0))
cone = lambda d0, d1, z0, z1: Part.makeCone(d0 / 2, d1 / 2, z1 - z0, V(0, 0, z0))
fuse = lambda *s: s[0].fuse(list(s[1:])).removeSplitter()
at = lambda x, y, z=0.0: App.Placement(V(x, y, z), App.Rotation())
hexa = lambda af, z0, z1: Part.Face(Part.makePolygon([V(af / math.sqrt(3) * math.cos(math.radians(60 * i)), af / math.sqrt(3) * math.sin(math.radians(60 * i)), z0) for i in range(7)])).extrude(V(0, 0, z1 - z0))
GREEN, DARK, METAL, WHITE, PCB, BLUE = (.10, .55, .25), (.12, .12, .13), (.75, .76, .78), (.93, .91, .84), (.10, .20, .42), (.16, .20, .42)


def bought():
    """[(name, solids with their colour, note, places in the axes of the box)]"""
    zt = b.Z_TOP; so, pl, sk = b.SOCKET, b.PLUG, b.SINK; L = []
    pcb = Part.Face(Part.makePolygon([V(x, y, b.Z_PCB) for x, y in b.OUTLINE + b.OUTLINE[:1]])).extrude(V(0, 0, b.PCB_T)).cut([cyl(3.2, x, y, 0, 30) for x, y in b.HOLES])
    board = [(pcb, PCB), (box(0, 8.3, b.USB_Y - 4.5, b.USB_Y + 4.5, zt, zt + 3.3), METAL), (fuse(box(0, 9, so[1], so[2], zt, zt + so[3]), box(so[0], 0, so[1], so[2], zt - b.HANG, zt + so[3])).cut(box(-.05, .001, 0, 50, 0, zt)), GREEN),
             (box(sk[0], sk[1], sk[2], sk[3], zt, zt + sk[4]), BLUE), (box(53.0, 83.6, 1.8, 9.6, zt, zt + 2.5), DARK), (box(53.6, 83.0, 2.4, 9.0, zt + 2.5, zt + 8.5), (.82, .50, .16)),
             (box(41.5, 51.4, 9.9, 36, zt, zt + b.H_XH), WHITE), (box(31.5, 37.2, 18.8, 28.7, zt, zt + b.H_XH), WHITE), (box(9.3, 11.2, 2.1, 12.2, zt, zt + 8.3), DARK), (box(9.5, 17.9, 12.9, 26.1, zt, zt + 8.3), DARK)]
    board += [(box(a, a + 7, 29.85, 36.8, zt, zt + 5.4), METAL) for a in (31.1, 51.5, 71.1)]
    L.append(('PL ERB V2.0 board', board, 'FYSETC ERB V2.0, RP2040 and two TMC2209. Simple shape, sizes of the maker; nobody has measured a real board. GEAR = azimuth motor, SELECTOR = altitude motor', [at(0, 0)]))
    L.append(('PL ERB green plug', [(box(pl[0], so[0], pl[1], pl[2], zt - b.HANG, zt + pl[3]), GREEN)], '12 V: 24V and GND. Push it onto the board before the board goes into the box', [at(0, 0)]))
    row = 32.63; pins = [box(2.5 * i - 4.07, 2.5 * i - 3.43, row - .32, row + .32, zt + .8, zt + 5.6) for i in range(4)]      # white socket JST B4B-XH-A of the board: 12.4 x 5.75 x 7. Its plug comes with the lead of the motor
    L.append(('PL ERB motor socket XH 4', [(fuse(box(-6.2, 6.2, row - 2.4, row + 3.35, zt, zt + b.H_XH).cut([box(-5.35, 5.35, row - 1.55, row + 2.7, zt + .8, zt + 9), box(-4.4, -3.1, row - 3, row, zt + 2.5, zt + 9), box(3.1, 4.4, row - 3, row, zt + 2.5, zt + 9)]), *pins), WHITE)], 'JST XH, 4 contacts, on the board. Never plug a motor in or out with the 12 V on', [at(x, 0) for x in b.MOT.values()]))
    x, y = b.LINK; L.append(('PL ERB socket strip GPIO 4 and 5', [(box(x - 2.6, x + 2.6, y - 1.3, y + 1.3, zt + 8.5, zt + b.H_LINK), DARK)], 'Two contacts with their soldered wires. GPIO 5 = TXD of the mount, GPIO 4 = RXD of the mount', [at(0, 0)]))
    ly, lx, lz = b.SW_BODY; q = lambda d, y0, y1: Part.makeCylinder(d / 2, y1 - y0, V(b.X_SW, y0, b.Z_SW), V(0, 1, 0)); y0 = b.YI0 - b.W
    L.append(('PL ERB main switch', [(fuse(box(b.X_SW - lx / 2, b.X_SW + lx / 2, b.YI0, b.YI0 + ly, b.Z_SW - lz / 2, b.Z_SW + lz / 2), q(5.9, y0 - 6, b.YI0), q(2.8, y0 - 14, y0 - 6)), METAL)], 'Toggle switch, 3 A or more at 12 V, neck M6. It is the emergency stop. Size assumed', [at(0, 0)]))
    L.append(('PL ERB screw 3x6 for plastic', [(fuse(cyl(5.6, 0, 0, zt, zt + 2.2), cyl(2.5, 0, 0, zt - 6, zt)), METAL)], 'Not longer: it would come out of the box', [at(x, y) for x, y in b.HOLES]))
    z = b.ZI1; L.append(('PL ERB screw M4x10 countersunk', [(fuse(cone(8, 4, z + .2, z + 2.2), cyl(4, 0, 0, z + 2.2, z + b.L_M4)), METAL)], 'DIN 7991: back plate on the cheek, in the three threads that are free on the east side. Not longer than 12', [at(x, y) for x, y in M4]))
    L.append(('PL ERB screw M3x25 countersunk', [(fuse(cone(6, 3, .1, 1.6), cyl(3, 0, 0, 1.6, b.SCREW_L)), METAL)], 'DIN 7991, by hand: the box comes off with this one screw', [at(b.X_POST, b.Y_POST)]))
    L.append(('PL ERB nut M3', [(hexa(5.5, b.Z_NUT, b.Z_NUT + 2.4).cut(cyl(3, 0, 0, 0, 99)), METAL)], 'In the back plate, put in from the side of the cheek', [at(b.X_POST, b.Y_POST)]))
    hl, hw, hh = b.TIE_HEAD; r, zc = b.CABLE / 2, b.Z_SEAT + b.CABLE / 2; c = lambda d, u, v: Part.makeCylinder(d / 2, v - u, V(0, u, zc), V(0, 1, 0)); y = b.YI1 - .2
    L.append(('PL ERB cable tie', [(fuse(c(b.CABLE + 2, y - 2.5, y).cut(c(b.CABLE, y - 9, y + 9)), box(r + .8, r + 1 + hw, y - hl, y, zc - hh / 2, zc + hh / 2)), DARK)], '2.5 wide, one on each cable, tight against the inside of the wall', [at(x, 0) for x in b.X_CABLE.values()]))
    L.append((MOTOR, motor(), 'StepperOnline 17HS15-1504S-X1. The lead is plugged in, 1 m, UL1007 AWG 24. Altitude: socket to the EAST. Azimuth: socket to the SOUTH, toward the two rows of holes of the plate PL-K23', []))      # its two places: MOTORS
    return L


MOTOR = 'PL-K01 Motor NEMA 17 with its socket'
def motor():
    """17HS15-1504S-X1, face at z = 0, shaft toward +z, socket toward +x. Sizes and socket of the data sheet of the seller OYOSTEPPER for this reference: 42 x 42 x 39, socket at the back, 16 wide, 6.5 high, 11 long,
    its mouth toward the shaft. The lead is not fixed to the motor. Type of the socket (JST PH, 6 ways, 4 used: 1, 3, 4, 6) and height of its contacts: assumed from these sizes"""
    h, c, l = 21.0, 4.0, 39.0; pr = lambda e, z0, z1: Part.Face(Part.makePolygon([V(x, y, z0) for x, y in ((-h + c, -h + e), (h - c, -h + e), (h - e, -h + c), (h - e, h - c), (h - c, h - e), (-h + c, h - e), (-h + e, h - c), (-h + e, -h + c), (-h + c, -h + e))])).extrude(V(0, 0, z1 - z0))
    caps = [pr(0, -9.7, 0).fuse(cyl(22, 0, 0, 0, 2)).cut([cyl(3, x, y, -4.5, 1) for x in (-15.5, 15.5) for y in (-15.5, 15.5)] + [cyl(5, 0, 0, -20, 9)]).removeSplitter(), pr(0, -l, -l + 9.7)]; shaft = cyl(5, 0, 0, -9.7, 24).cut(box(-3, 3, 2, 4, 9, 30))
    y, x = 3.3, h; so = box(x, x + 3, -8, 8, -l, -l + 3.4).fuse(box(x, x + 6.5, -8, 8, -l + 3.4, -l + 11)).cut(box(x + .55, x + 5.0, -6.45, 6.45, -l + 5.6, 0)).cut(box(x + 2, x + 5.0, -6.95, 6.95, -l + 8.9, 0)).fuse([box(x + y - .25, x + y + .25, u - .25, u + .25, -l + 5, -l + 10) for u in (-5, -3, -1, 1, 3, 5)]).removeSplitter()
    return [(caps[0], (.62, .63, .66)), (pr(.5, -l + 9.7, -9.7), DARK), (caps[1], (.62, .63, .66)), (shaft, METAL), (so, WHITE)]


NAME = lambda n: 'erb_' + ''.join(c if c.isalnum() else '_' for c in n[7:])
rows = lambda P: [list(P.Matrix.A[4 * i:4 * i + 4]) for i in range(3)]


def install(m):
    """gives monture.py the group of this controller, in memory. The group turns in azimuth with the cheeks: same place as "q3" """
    if GROUP in m.EXPR27: return
    parts = bought(); label = {NAME(n): n for n, *_ in parts}
    for c, k in KEYS.items(): m.PK[k] = (codes.fichier(c), 'v27c')
    old, se, pose, lines = m.fichier, m.se, m.pose27, m.PB27
    m.fichier = lambda k: (LIB, k) if k in label else old(k)
    many = lambda n, L: n + (f' (×{len(L)})' if len(L) > 1 else '')

    def groups():
        S = se(); screws = lambda n: any(t in n for t in ('screw', 'nut', 'tie')); put = lambda n, P: (NAME(n), many(n, P), [rows(PLACE * q) for q in P])
        S[GROUP] = dict(file='assemblies/hemy-v2.1/' + codes.simple('PL - controller ERB'), label='Polar Base Light - controller ERB V2.0', note='Flat on the east cheek, turns in azimuth with it. For HEMY v2.1: 12 V and orders come from the mount. Never built or tested',
                        parts=[(KEYS['PL-P17'], codes.label('PL-P17'), [rows(PLACE)]), (KEYS['PL-P18'], codes.label('PL-P18'), [rows(PLACE * BACK)])] + [put(n, P) for n, _, _, P in parts if P and not screws(n)], vis=[put(n, P) for n, _, _, P in parts if screws(n)], sub=[], prod='sealed')
        for g, n in (('qm1', 'PL - altitude motor, v2.1'), ('qm2', 'PL - azimuth motor, v2.1')):      # the motors as they are bought: a socket at the back, no fixed lead. In files of their own: the base with its E4 board stays as it is
            S[g] = dict(S[g], file='assemblies/hemy-v2.1/' + codes.simple(n), note=S[g]['note'] + '. Motor with its socket: ' + ('to the east' if g == 'qm1' else 'to the south'), parts=[(NAME(MOTOR), MOTOR, [rows(MOTORS[g])]) if q[0] == 'lk01' else q for q in S[g]['parts']])
        return S
    m.se = groups
    m.pose27 = lambda *a, **k: (lambda D: dict(D, **{GROUP: D['q3']}))(pose(*a, **k))
    m.EXPR27[GROUP] = m.EXPR27['q3']; m.VU27[GROUP] = 'Settings.Motors ? 1 : 0'; m.ROLE[GROUP] = 'base'
    m.EXPR27.pop('qm3', None); m.VU27.pop('qm3', None)      # monter.py sets the place and the visibility of every group it finds there
    m.PB27 = lambda *rim: [(n, tuple(GROUP if k == 'qm3' else k for k in K), *rest) for n, K, *rest in lines(*rim)]
    m.BASE27[:] = [GROUP if k == 'qm3' else k for k in m.BASE27]


_s, _c = math.sin(math.radians(p.AZM['phi'])), math.cos(math.radians(p.AZM['phi']))
MOTORS = {'qm1': App.Placement(V(0, -k.C_ALT, k.W_FACE), App.Rotation()),      # altitude, in the axes of the yoke: socket to the east
          'qm2': App.Placement(App.Matrix(0, 0, 1, k.X_FACE, -_s, -_c, 0, p.AZM['y'], _c, -_s, 0, p.AZM['z']))}      # azimuth, in the axes of the cheeks: socket to the south


def solids(L): return Part.makeCompound([s for s, _ in L])
def close(d, f, label):
    d.Label = label; d.License = 'GPL-3.0'; d.LicenseURL = 'https://www.gnu.org/licenses/gpl-3.0.html'; d.Comment = 'HEMY upgrade: study, drawn and checked in 3D, never built or tested'; d.CreatedBy = ''; d.LastModifiedBy = ''; d.recompute()
    f = os.environ.get('ERB_OUT', ROOT + 'freecad/') + f + '.FCStd'; os.makedirs(os.path.dirname(f), exist_ok=True); d.saveAs(f); App.closeDocument(d.Name); print('OK ', f)
def build():
    for c, f in PRINTED.items():
        s = Part.Shape(); s.read(ROOT + f); d = App.newDocument('part'); o = d.addObject('Part::Feature', 'Import'); o.Label = 'Shape from the STEP file'; o.Label2 = 'Drawn in upgrades/polar-base-light/cad/controller_box_erb.py: change it there'; o.Shape = s.Solids[0]
        q = d.addObject('PartDesign::Body', 'Body'); q.Label = codes.label(c); q.Label2 = '3D print, PETG or ASA. Drawn in controller_box_erb.py, never printed'; q.BaseFeature = o; d.recompute(); assert q.Shape.isValid() and len(q.Shape.Solids) == 1 and abs(q.Shape.Volume - s.Volume) < 1e-3 * s.Volume, c
        close(d, codes.fichier(c), codes.label(c))
    d = App.newDocument('lib'); x = 0; T = {}
    for n, S, note, P in bought():
        o = d.addObject('Part::Feature', NAME(n)); o.Label = n; o.Label2 = f'{note} · {len(P) or 2} on the base'; o.Shape = solids(S); bb = o.Shape.BoundBox; o.Placement = App.Placement(V(x - bb.XMin, -bb.YMin, -bb.ZMin), App.Rotation()); x += bb.XLength + 8
        T[o.Name] = list(S[0][1]) if len(S) == 1 else [[len(s.Faces), list(c)] for s, c in S]; assert o.Name == NAME(n) and all(s.isValid() and len(s.Solids) == 1 for s, _ in S), n
    close(d, LIB, 'PL ERB parts'); json.dump(T, open(os.environ.get('ERB_OUT', HERE + '/json/couleurs/') + LIB.replace('/', '__') + '.json', 'w'))
def everything():
    """[(name, shape on the base at azimuth 0)], used by the checks"""
    L = []
    for c, f in PRINTED.items(): s = Part.Shape(); s.read(ROOT + f); s = s.Solids[0].copy(); s.Placement = (PLACE * BACK if c == 'PL-P18' else PLACE) * s.Placement; L.append((codes.label(c), s))
    for n, S, _, P in bought():
        for i, q in enumerate(P): s = solids(S); s.Placement = PLACE * q; L.append((n + (f' {i + 1}' if len(P) > 1 else ''), s))
    return L
def check():
    import itertools
    L = everything(); bad = [(a, c, round(v, 2)) for (a, s), (c, t) in itertools.combinations(L, 2) if s.BoundBox.intersect(t.BoundBox) and (v := s.common(t).Volume) > .05 and not ('board' in a and '3x6' in c)]
    print('PARTS', len(L), '| overlaps', bad or 'none'); g = Part.makeCompound([s for _, s in L[:2]]).BoundBox; print('BOX on the base', [round(v, 2) for v in (g.XMin, g.YMin, g.ZMin, g.XMax, g.YMax, g.ZMax)])
    for c in PRINTED: d = App.openDocument(os.environ.get('ERB_OUT', ROOT + 'freecad/') + codes.fichier(c) + '.FCStd', True); s = next(o for o in d.Objects if o.TypeId == 'PartDesign::Body').Shape; print('FILE', c, 'OK' if abs(s.Volume - next(t for n, t in L if n.startswith(c)).Volume) < 1e-3 * s.Volume else 'KO', round(s.Volume / 1000, 2), 'cm3')


if __name__ == '__main__' or os.path.basename(sys.argv[-1]) == 'polar_base_erb.py':
    if not os.environ.get('ERBDONE'):
        os.environ['ERBDONE'] = '1'
        import traceback
        try: check() if os.environ.get('CHECK') else build()
        except Exception: traceback.print_exc(file=sys.stdout)
        sys.stdout.flush(); os._exit(0)
