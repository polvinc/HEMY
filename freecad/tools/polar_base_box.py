"""Electronics of the Polar Base: board FYSETC ERB V2.0 in the printed box PL-P18 with its cover PL-P17, on the east cheek, and the two home sensors with their flags PL-P23 to PL-P25. Never built, never tested.

  T=100 fc.sh polar_base_box.py              the five printed parts as FreeCAD files (from the published STEP files), the library "PL Electronics", its colours, and json/positions/electronics.json for monture.py
  CHECK=1 T=100 fc.sh polar_base_box.py      reads the files again: volumes, places, overlaps between the parts

These parts are drawn in polar-base/cad/electronics_box.py and sensors.py (build123d). This script changes nothing there: it reads the numbers of these files, of motors.py and of params.py, so that all agree.
The bought parts are simple shapes, as in those files: sizes [M] of the maker's drawing, [H] assumed. The 3D model of the maker is not used here: its licence was not checked.
Axes of the library: those of the box as printed, x along the board from its USB end, z up from its back. PLACE puts them on the base, like place() there: x to the north, y up, z to the east. The box turns in azimuth with the cheeks.
Groups: qm0 = fixed on the tripod plate, qm3 = turns in azimuth, qm7 = turns with the tilt plate."""
import os, sys, math, json, ast
HERE = os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import FreeCAD as App, Part, codes
V, ROOT = App.Vector, os.path.dirname(os.path.dirname(HERE.rstrip('/'))) + '/'
CAD = ROOT + 'polar-base/cad/'
LIB = 'parts/polar-base/PL Electronics'
NEVER = 'HEMY upgrade: designed and calculated, never built or tested'


def numbers(file, **known):
    """the plain numbers at the top level of a script, without running the rest of it"""
    ns = dict(known, math=math)
    for n in ast.parse(open(CAD + file, encoding='utf-8').read()).body:
        if isinstance(n, (ast.Assign, ast.FunctionDef, ast.For)):
            try: exec(compile(ast.Module([n], []), file, 'exec'), ns)
            except Exception: pass      # a line that needs the CAD library
    return type('N', (), ns)


p = numbers('params.py'); q_ = numbers('sensors.py', p=p); b = numbers('electronics_box.py', p=p, q_=q_)
k = numbers('motors.py', p=p)
axes = lambda o, x, z: (lambda o, x, y, z: App.Placement(App.Matrix(x.x, y.x, z.x, o[0], x.y, y.y, z.y, o[1], x.z, y.z, z.z, o[2])))(o, V(*x), V(*z).cross(V(*x)), V(*z))      # placement from an origin, x and z
ONE = App.Placement(); PLACE = axes((b.X0, b.Y0, b.Z0), (0, 1, 0), (1, 0, 0))      # box -> base
_r = math.sqrt(.5); _c = lambda r, t, z: ((r - t) * _r, (r + t) * _r, z)
SENSOR = {'azimuth': axes(_c(q_.R_AZ + q_.FORK['z'], q_.T_AZ, q_.Z_TIP), (0, 0, 1), (-_r, -_r, 0)), 'altitude': axes((q_.X_SENS - q_.FORK['z'], p.Y_P - q_.R_TIP, p.Z_P), (0, -1, 0), (1, 0, 0))}      # the two boards on the base, as place_az() and place_alt()
CAP = axes((0, 0, 0), (0, 0, 1), (-1, 0, 0))      # PL-P25 in the axes of the tilt plate
COVER = App.Placement(V(0, 0, b.ZI1 + b.T_ROOF), App.Rotation(V(1, 0, 0), 180))      # PL-P17 as printed, roof down -> over the box
_f = math.radians(k.TILT_AZM); _a, _b = math.cos(_f), -math.sin(_f)
MOTORS = {'qm1': App.Placement(V(p.DX_ALT, -k.V_ALT, k.W_FACE), App.Rotation()),      # altitude, in the axes of the yoke: socket to the east
          'qm2': App.Placement(App.Matrix(0, 0, -1, k.X_FACE, -_a, -_b, 0, k.Y_AZM, -_b, _a, 0, k.Z_AZM))}      # azimuth, in the axes of the cheeks: shaft to the west, socket to the south

box = lambda x0, x1, y0, y1, z0, z1: Part.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))
cyl = lambda d, x, y, z0, z1: Part.makeCylinder(d / 2, z1 - z0, V(x, y, z0))
cyl_x = lambda d, y, z, x0, x1: Part.makeCylinder(d / 2, x1 - x0, V(x0, y, z), V(1, 0, 0))
cyl_y = lambda d, x, z, y0, y1: Part.makeCylinder(d / 2, y1 - y0, V(x, y0, z), V(0, 1, 0))
cone = lambda d0, d1, z0, z1: Part.makeCone(d0 / 2, d1 / 2, z1 - z0, V(0, 0, z0))
fuse = lambda *s: s[0].fuse(list(s[1:])).removeSplitter()
at = lambda x, y, z=0.0: App.Placement(V(x, y, z), App.Rotation())
hexa = lambda af, z0, z1: Part.Face(Part.makePolygon([V(af / math.sqrt(3) * math.cos(math.radians(60 * i)), af / math.sqrt(3) * math.sin(math.radians(60 * i)), z0) for i in range(7)])).extrude(V(0, 0, z1 - z0))
GREEN, DARK, METAL, WHITE, PCB, BLUE = (.10, .55, .25), (.12, .12, .13), (.75, .76, .78), (.93, .91, .84), (.10, .20, .42), (.16, .20, .42)


def bought():
    """[(key, name, solids with their colour, note, {group: places in its axes}, is it a screw, a nut or a tie)]. A list of places: in the axes of the box"""
    zt = b.Z_TOP; so, pl, sk = b.SOCKET, b.PLUG, b.SINK; L = []; add = lambda key, name, solids, note, places, small=False: L.append((key, name, solids, note, places if isinstance(places, dict) else {'qm3': [PLACE * q for q in places]}, small))
    pcb = Part.Face(Part.makePolygon([V(x, y, b.Z_PCB) for x, y in b.OUTLINE + b.OUTLINE[:1]])).extrude(V(0, 0, b.PCB_T)).cut([cyl(3.2, x, y, 0, 30) for x, y in b.HOLES])
    board = [(pcb, PCB), (box(0, 8.3, b.USB_Y - 4.5, b.USB_Y + 4.5, zt, zt + 3.3), METAL), (fuse(box(0, 9, so[1], so[2], zt, zt + so[3]), box(so[0], 0, so[1], so[2], zt - b.HANG, zt + so[3])).cut(box(-.05, .001, 0, 50, 0, zt)), GREEN),
             (box(sk[0], sk[1], sk[2], sk[3], zt, zt + sk[4]), BLUE), (box(53.0, 83.6, 1.8, 9.6, zt, zt + 2.5), DARK), (box(53.6, 83.0, 2.4, 9.0, zt + 2.5, zt + 8.5), (.82, .50, .16)),
             (box(41.5, 51.4, 9.9, 36, zt, zt + b.H_XH), WHITE), (box(31.5, 37.2, 18.8, 28.7, zt, zt + b.H_XH), WHITE), (box(9.3, 11.2, 2.1, 12.2, zt, zt + 8.3), DARK), (box(9.5, 17.9, 12.9, 26.1, zt, zt + 8.3), DARK)]
    board += [(box(a, a + 7, 29.85, 36.8, zt, zt + 5.4), METAL) for a in (31.1, 51.5, 71.1)]
    add('erb_board', 'PL ERB V2.0 board', board, 'FYSETC ERB V2.0, RP2040 and two TMC2209. Simple shape, sizes of the maker; nobody has measured a real board. GEAR = azimuth motor, SELECTOR = altitude motor', [at(0, 0)])
    add('erb_green_plug', 'PL ERB green plug', [(box(pl[0], so[0], pl[1], pl[2], zt - b.HANG, zt + pl[3]), GREEN)], '12 V: 24V and GND. Push it onto the board before the board goes into the box', [at(0, 0)])
    row = 32.63; pins = [box(2.5 * i - 4.07, 2.5 * i - 3.43, row - .32, row + .32, zt + .8, zt + 5.6) for i in range(4)]      # white socket JST B4B-XH-A of the board: 12.4 x 5.75 x 7. Its plug comes with the lead of the motor
    add('erb_motor_socket', 'PL ERB motor socket XH 4', [(fuse(box(-6.2, 6.2, row - 2.4, row + 3.35, zt, zt + b.H_XH).cut([box(-5.35, 5.35, row - 1.55, row + 2.7, zt + .8, zt + 9), box(-4.4, -3.1, row - 3, row, zt + 2.5, zt + 9), box(3.1, 4.4, row - 3, row, zt + 2.5, zt + 9)]), *pins), WHITE)], 'JST XH, 4 contacts, on the board. Never plug a motor in or out with the 12 V on', [at(x, 0) for x in b.MOT.values()])
    x, y = b.LINK; add('erb_socket_strip', 'PL ERB socket strip GPIO 4 and 5', [(box(x - 2.6, x + 2.6, y - 1.3, y + 1.3, zt + 8.5, zt + b.H_LINK), DARK)], 'Two contacts with their soldered wires. GPIO 5 = TXD of the mount, GPIO 4 = RXD of the mount', [at(0, 0)])
    lx, ly, lz = b.SW_BODY; x0 = b.XO0
    add('le02', 'PL-E02 Main switch', [(fuse(box(b.XI0, b.XI0 + lx, b.Y_SW - ly / 2, b.Y_SW + ly / 2, b.Z_SW - lz / 2, b.Z_SW + lz / 2), cyl_x(5.9, b.Y_SW, b.Z_SW, x0 - 6, b.XI0), cyl_x(2.8, b.Y_SW, b.Z_SW, x0 - 14, x0 - 6)), METAL)], 'Toggle switch, 3 A or more at 12 V, neck M6, on the south side. It is the emergency stop. Size assumed', [at(0, 0)])
    add('erb_screw_m3x6', 'PL ERB button head screw M3x6', [(fuse(cyl(5.7, 0, 0, zt, zt + 1.65), cyl(2.5, 0, 0, zt - 6, zt)), METAL)], 'Board in the box. It cuts its own thread in the plastic. Not longer: it would come out of the back', [at(x, y) for x, y in b.HOLES], True)
    zc = b.ZI1 + b.T_ROOF
    add('le08', 'PL-E08 Button head screw M3x8', [(fuse(cyl(5.7, 0, 0, 0, 1.65), cyl(3, 0, 0, -8, 0)), METAL)], 'Cover PL-P17 on the box: 1, it cuts its own thread. Flag PL-P23 on PL-B01: 2. Bracket PL-P24 on PL-B02: 2',
        {'qm0': [at(x, y, p.Z_RING + q_.T_BASE) for x, y in p.FLAG_M3], 'qm3': [PLACE * at(*b.SCREW, zc)] + [at(x, y, p.Z2 + q_.T_BRK) for x, y in p.HOME_M3]}, True)
    f, c, g = q_.FORK, q_.PCB, q_.PLUG; sb = box(f['h'], f['h'] + c['t'], *c['y'], 0, c['z']).cut([cyl_x(2.2, y, z, 0, 20) for y, z in q_.HOLES])
    fork = box(0, f['h'], -f['w'] / 2, f['w'] / 2, f['z'] - f['l'] / 2, f['z'] + f['l'] / 2).cut(box(-1, f['deep'], -9, 9, f['z'] - f['slot'] / 2, f['z'] + f['slot'] / 2))
    add('le12', 'PL-E12 Home sensor board', [(sb, PCB), (fork, DARK), (box(f['h'] - g['h'], f['h'], *g['y'], *g['z']), WHITE)], 'The board PCB-HM-sensor of HEMY v2.1, with its plug. Azimuth: under the bracket PL-P24. Altitude: on the tower of the box PL-P18. Simple shape', {'qm3': list(SENSOR.values())})
    add('le13', 'PL-E13 Socket head screw M2x5', [(fuse(cyl_x(3.8, 0, 0, f['h'] - 2, f['h']), cyl_x(2, 0, 0, f['h'], f['h'] + 5)), METAL)], 'Two for each sensor board. They cut their own thread in the plastic', {'qm3': [q * at(0, y, z) for q in SENSOR.values() for y, z in q_.HOLES]}, True)
    def tie(x, lo, hi):
        x0, x1, up = x - 1.25, x + 1.25, b.Z_CAB + b.CABLE / 2
        return [(fuse(box(x0, x1, lo - .5, hi + .5, up, up + 1), box(x0, x1, lo - .5, lo + .5, -1, up + 1), box(x0, x1, hi - .5, hi + .5, -1, up + 1), box(x0, x1, lo - .5, hi + .5, -1, 0), box(x0 - 1.1, x1 + 1.1, lo + 1, lo + 5.7, up + 1, up + 4.5)), DARK)]
    add('erb_cable_tie', 'PL-K31 Cable tie 2.5, cable of the mount', tie(*b.TIES[0]), 'Through two slots of the long back of the box, its head outside', [at(0, 0)], True)
    add('erb_cable_tie_2', 'PL-K31 Cable tie 2.5, both motor leads', tie(*b.TIES[1]), 'Round both leads, through two slots of the long back of the box', [at(0, 0)], True)
    return L


def motor():
    """PL-K01, StepperOnline 17HS15-1504S-X1: [(solid, colour)], face at z = 0, shaft toward +z, socket toward +x. The outside sizes are those of motors.py. The socket is the one of the data sheet of the seller OYOSTEPPER for this reference:
    16 wide, 6.5 high, 11 long, its mouth toward the shaft. The lead is not fixed to the motor. Type of the socket (JST PH, 6 ways, 4 used: 1, 3, 4, 6) and height of its contacts: assumed from these sizes"""
    h, c, l = k.Q / 2, k.CORNER, k.L_MOT; sw, so_, sl = k.SOCKET; pr = lambda e, z0, z1: Part.Face(Part.makePolygon([V(x, y, z0) for x, y in ((-h + c, -h + e), (h - c, -h + e), (h - e, -h + c), (h - e, h - c), (h - c, h - e), (-h + c, h - e), (-h + e, h - c), (-h + e, -h + c), (-h + c, -h + e))])).extrude(V(0, 0, z1 - z0))
    caps = [pr(0, -9.7, 0).fuse(cyl(22, 0, 0, 0, 2)).cut([cyl(3, x, y, -4.5, 1) for x in (-15.5, 15.5) for y in (-15.5, 15.5)] + [cyl(5, 0, 0, -20, 9)]).removeSplitter(), pr(0, -l, -l + 9.7)]; shaft = cyl(5, 0, 0, -9.7, k.L_SHAFT).cut(box(-3, 3, 2, 4, k.L_SHAFT - 15, 30))
    y, x = 3.3, h; so = box(x, x + 3, -8, 8, -l, -l + 3.4).fuse(box(x, x + 6.5, -8, 8, -l + 3.4, -l + 11)).cut(box(x + .55, x + 5.0, -6.45, 6.45, -l + 5.6, 0)).cut(box(x + 2, x + 5.0, -6.95, 6.95, -l + 8.9, 0)).fuse([box(x + y - .25, x + y + .25, u - .25, u + .25, -l + 5, -l + 10) for u in (-5, -3, -1, 1, 3, 5)]).removeSplitter()
    return [(caps[0], (.62, .63, .66)), (pr(.5, -l + 9.7, -9.7), DARK), (caps[1], (.62, .63, .66)), (shaft, METAL), (so, WHITE)]


rows = lambda P: [[round(x, 9) + 0. for x in P.Matrix.A[4 * i:4 * i + 4]] for i in range(3)]
def solids(L): return Part.makeCompound([s for s, _ in L])
def close(d, f, label):
    d.Label = label; d.License = 'GPL-3.0'; d.LicenseURL = 'https://www.gnu.org/licenses/gpl-3.0.html'; d.Comment = NEVER; d.CreatedBy = ''; d.LastModifiedBy = ''; d.recompute()
    f = ROOT + 'freecad/' + f + '.FCStd'; os.makedirs(os.path.dirname(f), exist_ok=True); d.saveAs(f); App.closeDocument(d.Name); print('OK ', os.path.basename(f))
PRINTED = {'PL-P17': ('qm3', PLACE * COVER), 'PL-P18': ('qm3', PLACE), 'PL-P23': ('qm0', ONE), 'PL-P24': ('qm3', ONE), 'PL-P25': ('qm7', CAP)}      # number: group, place of the STEP file in its axes
def printed():
    """{number: shape as printed, from the published STEP file}"""
    D = {}
    for c in PRINTED: s = Part.Shape(); s.read(ROOT + codes.publie(c)); assert len(s.Solids) == 1, c; D[c] = s.Solids[0]
    return D
def build():
    for c, s in printed().items():
        d = App.newDocument('part'); o = d.addObject('Part::Feature', 'Import'); o.Label = 'Shape from the STEP file'; o.Label2 = 'Drawn in polar-base/cad/electronics_box.py or sensors.py: change it there'; o.Shape = s
        q = d.addObject('PartDesign::Body', 'Body'); q.Label = codes.label(c); q.Label2 = '3D print, PETG or ASA. Drawn in electronics_box.py or sensors.py, never printed'; q.BaseFeature = o; d.recompute(); assert q.Shape.isValid() and len(q.Shape.Solids) == 1 and abs(q.Shape.Volume - s.Volume) < 1e-3 * s.Volume, c
        close(d, codes.fichier(c), codes.label(c))
    d = App.newDocument('lib'); x = 0; T, J = {}, {'l' + c[3:].lower(): [codes.label(c), '', {g: [rows(q)]}, 0] for c, (g, q) in PRINTED.items()}
    for key, n, S, note, P, small in bought():
        o = d.addObject('Part::Feature', key); o.Label = n; o.Label2 = f'{note} · {sum(map(len, P.values()))} on the base'; o.Shape = solids(S); bb = o.Shape.BoundBox; o.Placement = App.Placement(V(x - bb.XMin, -bb.YMin, -bb.ZMin), App.Rotation()); x += bb.XLength + 8
        T[key] = list(S[0][1]) if len(S) == 1 else [[len(s.Faces), list(c)] for s, c in S]; assert o.Name == key and all(s.isValid() and len(s.Solids) == 1 for s, _ in S), n
        J[key] = [n, note, {g: [rows(q) for q in L] for g, L in P.items()}, int(small)]
    close(d, LIB, 'PL Electronics'); json.dump(T, open(HERE + '/json/couleurs/' + LIB.replace('/', '__') + '.json', 'w')); json.dump(J, open(HERE + '/json/positions/electronics.json', 'w'), ensure_ascii=False, indent=0)
def everything():
    """[(name, shape on the base at 48 degrees, azimuth 0)], used by the checks"""
    L = []
    import monture as m
    G = {g: App.Placement(App.Matrix(*[v for r in m.pose27(48, 0)[g] for v in r], 0, 0, 0, 1)) for g in ('qm0', 'qm3', 'qm7')}
    for c, s in printed().items(): g, q = PRINTED[c]; s = s.copy(); s.Placement = G[g] * q * s.Placement; L.append((codes.label(c), s))
    for _, n, S, _, P, _ in bought():
        for i, (g, q) in enumerate((g, q) for g, l in P.items() for q in l): s = solids(S); s.Placement = G[g] * q; L.append((n + (f' {i + 1}' if sum(map(len, P.values())) > 1 else ''), s))
    return L
def check():
    import itertools
    L = everything(); bad = [(a, c, round(v, 2)) for (a, s), (c, t) in itertools.combinations(L, 2) if s.BoundBox.intersect(t.BoundBox) and (v := s.common(t).Volume) > .05 and not (any(x in c for x in ('3x6', 'E13', 'E08')) and ('board' in a or a[:6] in ('PL-P18', 'PL-P24')))]
    print('PARTS', len(L), '| overlaps', bad or 'none'); g = Part.makeCompound([s for _, s in L[:2]]).BoundBox; print('BOX on the base', [round(v, 2) for v in (g.XMin, g.YMin, g.ZMin, g.XMax, g.YMax, g.ZMax)])
    for c in PRINTED: d = App.openDocument(ROOT + 'freecad/' + codes.fichier(c) + '.FCStd', True); s = next(o for o in d.Objects if o.TypeId == 'PartDesign::Body').Shape; print('FILE', c, 'OK' if abs(s.Volume - next(t for n, t in L if n.startswith(c)).Volume) < 1e-3 * s.Volume else 'KO', round(s.Volume / 1000, 2), 'cm3')


if __name__ == '__main__' or os.path.basename(sys.argv[-1]) == 'polar_base_box.py':
    if not os.environ.get('BOXDONE'):
        os.environ['BOXDONE'] = '1'
        import traceback
        try: check() if os.environ.get('CHECK') else build()
        except Exception: traceback.print_exc(file=sys.stdout)
        sys.stdout.flush(); os._exit(0)
