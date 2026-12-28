"""Complete file of the mount v2.0 in the sealed body. The sealed body is drawn and checked in 3D, never built, never tested.

  T=300 ./fc.sh $PWD/sealed_body_assembly.py                the groups in assemblies/sealed-body, then the complete file
  LOT=se T=200 ./gui.sh $PWD/sealed_body_assembly.py        in a window, which closes by itself: colours of the groups
  LOT=haut T=200 ./gui.sh $PWD/sealed_body_assembly.py      in a window, which closes by itself: colours of the complete file
  CHECK=places|axes|step T=300 ./fc.sh $PWD/sealed_body_assembly.py      parts and places against sealed_body.py and what is off; both axes; solids of a STEP export

It uses monter.py and couleurs.py as they are, and adds to monture.py, in memory only, what is described below. No other file of the project changes.
The new parts and the places of the parts that move come from sealed_body.py: after a change there, run this script again."""
import os, sys, zipfile, re, math
HERE = os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import FreeCAD as App, monture as m, codes
NAME = 'HEMY v2.0 in the sealed body - NOT BUILT'
NEVER = 'HEMY upgrade: study, drawn and checked in 3D, never built or tested'
ALU, SEAL, BLACK, CLEAR, PRINT = (.80, .82, .84), (.85, .12, .10), (.10, .10, .11), (.93, .93, .90), (.80, .70, .52)      # natural aluminium, seals red, connectors black, GPS window, 3D prints sand
os.environ['KIT_DONE'] = '1'; import sealed_body as w
rows = lambda P: [list(P.Matrix.A[4 * i:4 * i + 4]) for i in range(3)]

# ---- parts of the body: the made ones, then the bought ones (their file is a library: one object for each)
MADE = [c for c in codes.PIECES if c.startswith('SB-') and c != 'SB-12']      # SB-12 is not on the mount: only for a saddle without drawer
KEY = {c: c for c in MADE}; KEY['SB-02'] = 'SB_A02'      # monter.py hangs the DEC pivot on the part that has "A02" in its name: SB-02 takes the place of A02
for c in MADE: m.PK[KEY[c]] = (codes.fichier(c), 'plaque')
LIB = codes.commerce('SB'); BOUGHT = {n: (note, col, [rows(p) for _, p in P]) for n, _, note, col, P in w.achetes()}
def colour(label):
    if re.search('O-ring|V-ring|Sealing washer|Silicone', label): return SEAL
    if re.search('connector|Bent plug|MOUNT plug|Vent', label): return BLACK
    return CLEAR if label.startswith('SB-09') else PRINT if re.match('SB-1[3-8]', label) else BOUGHT[label][1] if label in BOUGHT else ALU
def names():
    """label of a bought part -> name of its object in the library"""
    with zipfile.ZipFile(m.RACINE + LIB + '.FCStd') as z: t = z.read('Document.xml').decode()
    return dict((l, n) for n, l in re.findall(r'<Object name="(\w+)"[^>]*>(?:(?!</Object>).)*?<Property name="Label"[^>]*>\s*<String value="([^"]*)"', t[t.index('<ObjectData'):], re.S))
_names = names(); _fichier = m.fichier
m.fichier = lambda k: (LIB, _names[k]) if k in BOUGHT else _fichier(k)

# ---- groups. RULE of monture.py: a group belongs to one product only and turns with one body only
_se = m.se; KIT = w.kits()      # before m.se is replaced: kits() reads it
def se():
    S = _se(); pos = lambda M: [r[3] for r in M]; near = lambda q, L: any(math.dist(q, x) < .1 for x in L); times = lambda t, n: re.sub(r'\(×\d+\)', f'(×{n})', t)
    def keep(k, new, label, note, out=(), off={}, move={}):
        """a group of the mount v2.0. out = parts and screws that are gone (keys); off = key of a screw -> (test of its place, number expected): only those are gone; move = key -> new place"""
        s = S[k]; have = {p[0] for p in s['parts'] + s['vis']}; bad = [q for q in (*out, *off, *move) if q not in have]; assert not bad, bad
        def screws(p):
            if p[0] not in off: return p
            test, n = off[p[0]]; L = [M for M in p[2] if not test(pos(M))]; assert len(p[2]) - len(L) == n, (p[1], len(p[2]), len(L)); return p[0], times(p[1], len(L)), L
        go = lambda k, L: [m.mul(rows(move[k]), M) for M in L] if k in move else L
        S[new] = dict(s, file='assemblies/sealed-body/' + codes.simple(label), label=label, note=note, prod='sealed', parts=[(a, b, go(a, L)) for a, b, L in s['parts'] if a not in out], vis=[(q[0], q[1], go(q[0], q[2])) for q in (screws(p) for p in s['vis'] if p[0] not in out)])
    kit = lambda g, *K: [(k, l, [rows(p) for p in P]) for x in K for G, k, l, _, P in KIT if (G, k) == (g, x)]      # parts of the Power kit and of the Saddle kit, at their place in the sealed body
    long_ra = [q[:2] for q in w.M3[:3]]; long_dec = [q[:2] for q in w.M3D[:1]]
    keep('ra', 'sm_ra', 'RA drive and brake, on the sealed body', 'As on the mount. The three M3x35 are cut to 32 and come from inside, without nuts: they are with the ring', ('s15',), {'s10': (lambda q: near(q[:2], long_ra), 3)})
    keep('dec', 'sm_dec', 'DEC drive, on the sealed body', 'As on the mount. The M3x35 is cut to 32 and comes from inside, without a nut: it is with the ring', ('s15',), {'s10': (lambda q: near(q[1:], long_dec), 1)})
    keep('elec', 'sm_elec', 'Electronics, at their new place', 'The board PCB01 is on the rear plate, the GPS antenna under its window, the Wi-Fi antenna on the rear plate', ('B02', 'c13', 's17', 's11', 's10'), move={'pcb01': w.BOARD, 'B03': w.GPS_MOVE, 'gps': w.GPS_MOVE, 'sma': w.WIFI, 'wifi': w.WIFI2})
    keep('usb', 'sm_usb', 'USB adapter, at its new place', 'On the third post of the main board, as on the mount', move={'pcb09': w.BOARD, 'c23': w.BOARD, 's17': w.BOARD})
    def made(c, n='', i=None): L = [rows(p) for _, _, p in w.PLACE.get(c, [('', '', App.Placement())])]; return KEY[c], codes.label(c) + n, L if i is None else L[i:i + 1]
    def buy(k, n='', test=lambda q: True): L = [M for M in BOUGHT[k][2] if test(pos(M))]; assert L, k; return k, k + (f' (×{len(L)})' if len(L) > 1 else '') + n, L
    def add(k, label, note, parts, screws=()): S[k] = dict(file='assemblies/sealed-body/' + codes.simple(label), label=label, note=note, parts=parts, vis=list(screws), sub=[], prod='sealed')
    handle = lambda q: w.XA < q[0] < w.XB; T = 'Sealed body - '      # the ring screws are in the two end plates, outside XA and XB
    cradle = lambda q: near(q[:2], w.CRADLE)
    add('sm_foot', 'Foot, on the new flange', 'Fixed. The output flange of the reducer is turned by 18 degrees, as with the Power kit', kit('foot_k', 'red_sortie') + kit('vixen', 'vixen'), kit('foot_k', 's06') + kit('vixen', 'm5x12'))
    add('sm_saddle', 'Clamps and knobs, on the new saddle', 'Turns in DEC. The output flange of the reducer is turned by 18 degrees, as with the Saddle kit', kit('saddle_k', 'red_sortie', 'A10', 'molette', 'c22'), kit('saddle_k', 's06'))
    add('sb_foot', T + 'output flange, V-ring', 'Fixed. SB-11 is the flange PW-01 of the Power kit, turned over, with a collar for the V-ring', [made('SB-11'), buy('SB V-ring V-80A RA')])
    add('sb_inlet', T + '12 V inlet of the flange', 'Fixed. XT60 inlet and fuse F3 of the Power kit, reached from below. The tube PW-02 carries the wires through the RA shaft', [made('SB-13'), made('SB-14'), made('SB-15'), made('SB-16')] + kit('pw_flange', 'passe', 'xt60', 'fiche', 'cf3', 'f3') + [buy('SB Silicone cork RA')],
        kit('pw_flange', 'm3x6f', 'm3x8f', 'm2x12') + [buy('SB Screw M3x16', ' - inlet fuse box'), buy('SB Washer M3 fuse box')])
    add('sb_ring', T + 'ring of four plates', 'Turns in RA. Rebates locate the four plates, no corner cubes', [made('SB-01'), made('SB-02'), made('SB-03'), made('SB-04')],
        [buy('SB Screw M4x12', ' - ring', lambda q: not handle(q)), buy('SB Screw M3x35 cut to 32', ' - reducers and brake, from inside'), buy('SB Vent M12x1.5'), buy('SB Drain M6')])
    add('sb_top', T + 'handle, GPS window', 'Turns in RA. The two screws of the handle and those of the GPS bracket come from inside', [made('SB-09'), buy('SB O-ring 38 x 2'), buy('SB Handle 96')],
        [buy('SB Screw M3x8', ' - GPS window'), buy('SB Washer M3', ' - GPS window'), buy('SB Screw M3x10', ' - GPS bracket', lambda q: abs(q[1]) < w.YR and not cradle(q)), buy('SB Screw M4x12', ' - handle', handle), buy('SB Sealing washer M4', ' - handle')])
    add('sb_power', T + 'fuse board above the RA motor', 'Turns in RA. Fuse board F1 / F2 of the Power kit on the printed cradle SB-17, fuses toward the door -Y', [made('SB-17')] + kit('pw_fuses', 'cfus', 'f1', 'f2', 'mr30', 'xt30') + [buy('SB MOUNT plug'), buy('SB Insulating sheet')],
        kit('pw_fuses', 'm3x4', 'ec3') + [buy('SB Screw M3x10', ' - cradle', cradle), buy('SB Washer M3 cradle')])
    add('sb_conn', T + 'connectors of the rear plate', 'Turns in RA. Simple shapes, depths ESTIMATED: measure the real connectors before SB-04 is ordered', [buy('SB USB-C connector'), buy('SB Power switch 16'), buy('SB Bent plug 5.5 x 2.1'), buy('SB Bent plug USB-C'), buy('SB O-ring 6 x 1')],
        [buy('SB Washer 6.4 x 12', ' - Wi-Fi'), buy('SB Screw M3x5', ' - main board')])
    for i, (k, s) in enumerate((('+Y', 1), ('-Y', -1))): add('sb_door_' + 'pm'[i], T + f'door {k}', 'Turns in RA. The two doors are the same part', [made('SB-05', f', side {k}', i), ('SB O-ring 140 x 2', f'SB O-ring 140 x 2 - door {k}', BOUGHT['SB O-ring 140 x 2'][2][i:i + 1])], [buy('SB Screw M3x10', f' - door {k}', lambda q, s=s: q[1] * s > w.YR)])
    add('sb_saddle', T + 'saddle, V-ring', 'Turns in DEC. SB-10 is the saddle SD-01 of the Saddle kit, with a collar for the V-ring. Its drawer, its boards and its stop plates are those of the kit', [made('SB-10'), buy('SB V-ring V-80A DEC'), made('SB-18')] + kit('sd_saddle', 'tiroir', 'tiroir_c', 'c12v', 'cusb', 'arret') + [buy('SB Silicone ring'), buy('SB Silicone cork DEC')],
        kit('sd_saddle', 'm3x8f2', 'm3x25', 'm2x8', 'em2', 'm5x16f'))
    return S
m.se = se; GROUPS = ('sm_foot', 'sm_ra', 'sm_dec', 'sm_elec', 'sm_usb', 'sm_saddle', 'sb_foot', 'sb_inlet', 'sb_ring', 'sb_top', 'sb_power', 'sb_conn', 'sb_door_p', 'sb_door_m', 'sb_saddle')

# ---- complete file. The line with SB-02 comes before the first line that turns in DEC
LINES = [('Mount v2.0 - foot (fixed)', ('sm_foot',), 'Without the flange A11 and the 12 V inlet PCB08', 'ground'), ('Sealed body - output flange, 12 V inlet, V-ring (fixed)', ('sb_foot', 'sb_inlet'), '', 'ground'),
         ('Mount v2.0 - drives, brake, electronics (turn in RA)', ('sm_ra', 'ra_motor', 'sm_dec', 'sm_elec', 'sm_usb'), 'Not drawn: the cables', 'RA'), ('Sealed body - ring, handle, GPS window, fuse board, connectors (turn in RA)', ('sb_ring', 'sb_top', 'sb_power', 'sb_conn'), '', 'RA'),
         ('Sealed body - door +Y (turns in RA)', ('sb_door_p',), 'Click on its eye to see the inside', 'RA'), ('Sealed body - door -Y (turns in RA)', ('sb_door_m',), 'Click on its eye to see the inside', 'RA'),
         ('Mount v2.0 - clamps and knobs (turn in DEC)', ('sm_saddle',), 'Without the saddle A09, its cover and its board', 'DEC'), ('Sealed body - saddle, drawer, V-ring (turn in DEC)', ('sb_saddle',), '', 'DEC')]
m.HAUT['sealed'] = (NAME, LINES)
m.LISEZ['sealed'] = [NAME, '', 'The sealed body is a study: drawn and checked in 3D, it has NOT been built or tested. The mount v2.0 has been built.', '',
    'New: the ring of four plates SB-01 to SB-04, two identical doors SB-05, the GPS window SB-09, the saddle SB-10, the flange SB-11, the printed parts SB-13 to SB-18, and the parts whose name starts with SB. The saddle and the flange are those of the Saddle kit and of the Power kit, with a collar for the V-ring: 12 V comes in by the XT60 of the flange, behind its fuse F3. To see the inside, click on the eye of a line "Sealed body - door".', '',
    'Gone from the mount v2.0: the plates A01 to A06, the corner cubes C09 and C10 and their screws, the handle C14, the viewfinder support C21, the GPS cover B02, the saddle A09 with its cover B01 and its board PCB07, the flange A11 with its 12 V inlet PCB08.',
    'At a new place: the main board PCB01 with the USB adapter PCB09, the GPS antenna C17 and its bracket B03, the Wi-Fi antenna C19 and its cable C16.',
    'Not drawn: the cables, the sealant and the grease. The seals are drawn squeezed. The connectors have simple shapes, their depth is estimated: measure the real ones before SB-04 is ordered.', '',
    'Colours: natural aluminium = new parts, red = seals, black = connectors, sand = 3D prints.', '', m._tree, '', 'Names: the number of the part, then its name. SB = sealed body; SB without a number = bought part. PW and SD = parts of the Power kit and of the Saddle kit. A = machined, B = 3D printed, C = bought, S = screws, PCB = boards, all for the mount v2.0.', '',
    *m._mouse[:3], '', 'The DEC motor is turned by 3.97° compared with the Onshape drawing, so that the 166 mm belt has the right length.']

def run(script, **env):
    """runs a script of this folder as it is, with the additions above"""
    for k in ('MONDONE', 'SE', 'HAUT'): os.environ.pop(k, None)
    os.environ.update(env); f = HERE.rstrip('/') + '/' + script; ns = {'__name__': 'sealed', '__file__': f}; exec(compile(open(f, encoding='utf-8').read(), f, 'exec'), ns); return ns
def finish(d, comment=NEVER):
    d.License = 'GPL-3.0'; d.LicenseURL = 'https://www.gnu.org/licenses/gpl-3.0.html'; d.Comment = comment; d.CreatedBy = ''; d.LastModifiedBy = ''; d.save()
def close():
    for n in list(App.listDocuments()): App.closeDocument(n)

def build():
    for k in os.environ.get('ONLY', ','.join(GROUPS) + ',sealed').split(','): ns = run('monter.py', **({'HAUT': k} if k == 'sealed' else {'SE': k})); finish(ns['d']); close()

def leaves():
    """(label, shape in the axes of the mount) of every part of the complete file"""
    import Part
    App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading', True); d = App.openDocument(m.RACINE + NAME + '.FCStd', True); asm = d.getObject('Assemblage'); have = []
    def walk(o, path):
        t = o.getLinkedObject(True)
        if o.TypeId == 'Assembly::AssemblyLink' or t.TypeId == 'App::Part':
            for c in (o if o.TypeId == 'Assembly::AssemblyLink' else t).Group:
                if hasattr(c, 'Placement') and c.TypeId != 'App::Origin': walk(c, path + c.Name + '.')
        else: have.append((o.Label, Part.getShape(asm, path, needSubElement=False)))
    for path, o in m.liens(asm): walk(o, path)
    return asm, have
def check(what):
    import Part
    if what == 'axes':
        os.environ.update(HAUT='sealed', QUOI='axes'); os.environ.pop('CTLDONE', None); f = HERE.rstrip('/') + '/controle.py'; exec(compile(open(f, encoding='utf-8').read(), f, 'exec'), {'__name__': 'sealed', '__file__': f}); return close()
    asm, have = leaves(); n = sum(len(s.Solids) for _, s in have)
    if what == 'step':
        import Import, tempfile
        f = tempfile.mkdtemp() + '/a.step'; Import.export([asm], f); s = Part.Shape(); s.read(f); print('STEP export', 'OK ' if len(s.Solids) == n else 'KO ', len(s.Solids), 'solids, in the file', n); return close()
    box = lambda s: (lambda b: (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax))(s.optimalBoundingBox(False, False)); want, mine = {}, {}
    def put(D, n, s, p=App.Placement()): q = s.copy(); q.Placement = p * q.Placement; D.setdefault(n, []).append(q)
    for c in MADE:
        s = Part.Shape(); s.read(w.STEPS + codes.publie(c))
        for _, _, p in w.PLACE.get(c, [('', '', App.Placement())]): put(want, codes.label(c), s, p)
    for n, s, _, _, P in w.achetes():
        for _, p in P: put(want, n, s, p)
    for l, s in have:
        if l.startswith('SB'): put(mine, next(n for n in sorted(want, key=len, reverse=True) if l.startswith(n)), s)
    for n in sorted(want):
        A = Part.makeCompound(want[n]); B = Part.makeCompound(mine.get(n, [])); e = max(abs(a - b) for a, b in zip(box(A), box(B))) if n in mine else None
        print('PLACE', 'OK ' if e is not None and e < .002 and abs(A.Volume - B.Volume) < 1e-4 * A.Volume and len(A.Solids) == len(B.Solids) else 'KO ', n, len(B.Solids), 'solids, box within', None if e is None else f'{e:.4f} mm')
    off = [l for l, _ in have if re.match(r'A0[1-69]|A11|C09|C10|C13|C14|C21|B01|B02|PCB07|PCB08|PW-01|SD-01|SD-03|S15|S18|S19|S20|S23|.*[Cc]able of|USB cable|12 V cable', l)]; print('OFF', 'OK ' if not off else 'KO ', off); print('SOLIDS', sum(len(s.Solids) for _, s in have)); close()

def colours():
    """in a window: couleurs.py puts the icons of the joints, then the colours of the body are written in the links, because the files of its parts have none"""
    import FreeCADGui as Gui; lot = os.environ['LOT']
    if lot == 'se': new = {k: q for k, q in se().items() if k in GROUPS}; m.se = lambda: new
    else: m.HAUT.clear(); m.HAUT['sealed'] = (NAME, LINES); os.environ['HAUT'] = 'sealed'
    f = HERE.rstrip('/') + '/couleurs.py'; ns = {'__name__': 'sealed', '__file__': f}; exec(compile(open(f, encoding='utf-8').read(), f, 'exec'), ns); old = ns['assemblage']
    def assemblage(f):
        d = App.openDocument(m.RACINE + f + '.FCStd'); n = 0
        for o in d.Objects:
            if o.TypeId != 'App::Link': continue
            t = o
            while t.TypeId == 'App::Link': t = t.LinkedObject      # not getLinkedObject: it stops at a series
            if not os.path.basename(t.Document.FileName).startswith('SB'): continue
            k = ns['mat'](colour(t.Label)); o.ViewObject.OverrideMaterial = True; o.ViewObject.ShapeAppearance = (k,); n += 1
            if o.ElementCount: o.ViewObject.OverrideMaterialList = [True] * o.ElementCount; o.ViewObject.MaterialList = [k] * o.ElementCount
        ns['dit'](f, 'links of the body', n); d.save(); old(f)
    ns['assemblage'] = assemblage

if not os.environ.get('SBADONE'):
    os.environ['SBADONE'] = '1'
    import traceback
    try: colours() if os.environ.get('LOT') else check(os.environ['CHECK']) if os.environ.get('CHECK') else build()
    except Exception: traceback.print_exc(file=sys.stdout)      # without this FreeCAD stops without a word
