"""Complete files of HEMY v2.1: the mount in the sealed body, with its cables. Drawn and checked in 3D, never built, never tested.

  T=400 fc.sh sealed_body_assembly.py                      the groups in assemblies/hemy-v2.1, then the two complete files:
                                                           "HEMY v2.1 - NOT BUILT" (home position, on its Vixen plate, axes that turn with the mouse)
                                                           "HEMY v2.1 on the Polar Base - NOT BUILT" (48 degrees, motors, table "Settings" with latitude, azimuth, RA and DEC)
  ONLY=v_ring,v21 T=200 fc.sh sealed_body_assembly.py      only these groups or files (v21, all)
  LOT=pieces | se | haut T=200 gui.sh sealed_body_assembly.py      in a window, which closes by itself: colours of the library and of the cables, of the groups, of the two complete files. In this order
  CHECK=places | base | axes | step T=300 fc.sh sealed_body_assembly.py      parts and places against sealed_body.py and what is off; the same on the base; both axes; solids of a STEP export
  CHECK=settings HEMY_BASE=<folder of polar_base_export.py> SUR=0/4 T=110 fc.sh sealed_body_assembly.py      polar_base_check.py on the file with the base

It uses monter.py and couleurs.py as they are, and adds to monture.py, in memory only, what is described below. The files of the kits, of the mount v2.0 and of the Polar Base do not change: run tout.sh first.
Parts and places come from sealed_body.py, the cables from sealed_body_cables.py: after a change there, run this script again, colours included."""
import os, sys, zipfile, re, math, json
HERE = os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import FreeCAD as App, monture as m, codes
NAME, ONBASE = 'HEMY v2.1 - NOT BUILT', 'HEMY v2.1 on the Polar Base - NOT BUILT'; FILES = {'v21': NAME, 'all': ONBASE}; FOLDER = 'assemblies/hemy-v2.1/'
NEVER = 'HEMY v2.1: study, drawn and checked in 3D, never built or tested'
GRAY, RED, ALU, CLEAR, PRINT = (.20, .21, .23), (.70, .08, .10), (.80, .82, .84), (.93, .93, .90), (.80, .70, .52)      # choice of the owner: ring, saddle and flange dark gray, rear plate red, doors natural. SB-28 as the rear plate that carries it. 3D prints sand
COLOURS = {'SB-01': GRAY, 'SB-02': GRAY, 'SB-03': GRAY, 'SB-04': RED, 'SB-05': ALU, 'SB-09': CLEAR, 'SB-10': GRAY, 'SB-11': GRAY, 'SB-28': RED}
os.environ['KIT_DONE'] = '1'; import sealed_body as w, sealed_body_connectors as connectors, sealed_body_counterweight as weight
rows = lambda P: [list(P.Matrix.A[4 * i:4 * i + 4]) for i in range(3)]

# ---- parts of the body: the made ones, then the bought ones (their file is a library: one object for each)
MADE = [c for c in codes.PIECES if c.startswith('SB-')]
KEY = {c: c for c in MADE}; KEY['SB-02'] = 'SB_A02'      # monter.py hangs the DEC pivot on the part that has "A02" in its name: SB-02 takes the place of A02
for c in MADE: m.PK[KEY[c]] = (codes.fichier(c), 'plaque')
LIB = codes.commerce('SB'); BOUGHT = {n: (note, col, [rows(p) for _, p in P]) for n, _, note, col, P in w.achetes()}
def names():
    """label of a bought part -> name of its object in the library"""
    with zipfile.ZipFile(m.RACINE + LIB + '.FCStd') as z: t = z.read('Document.xml').decode()
    return dict((l, n) for n, l in re.findall(r'<Object name="(\w+)"[^>]*>(?:(?!</Object>).)*?<Property name="Label"[^>]*>\s*<String value="([^"]*)"', t[t.index('<ObjectData'):], re.S))
_names = names(); _fichier = m.fichier
m.fichier = lambda k: (LIB, _names[k]) if k in BOUGHT else _fichier(k)
# ---- cables, made by sealed_body_cables.py
DATA = {c['key']: c for c in json.load(open(HERE + '/json/cables-v2.1.json', encoding='utf-8'))}

# ---- groups. RULE of monture.py: a group belongs to one product only and turns with one body only
CW = {'barre': 'CW Counterweight bar Ø20', 'poids': 'CW Counterweight, 5 kg at most', 'bague': 'CW Shaft collar Ø20 (×2)'}; _se = m.se; KIT = w.kits()      # before m.se is replaced: kits() reads it
def se():
    S = _se(); pos = lambda M: [r[3] for r in M]; near = lambda q, L: any(math.dist(q, x) < .1 for x in L); top_ = lambda q: near(q[:2], w.HANDLES) or q[2] > 130; times = lambda t, n: re.sub(r'\(×\d+\)', f'(×{n})', t)
    def add(k, label, note, parts, screws=(), sub=()): S[k] = dict(file=FOLDER + codes.simple(label), label=label, note=note, parts=parts, vis=list(screws), sub=list(sub), prod='sealed')
    def drive(k, out, off):
        """parts and screws of a drive of the mount v2.0. out = keys that are gone; off = key of a screw -> (test of its place, number expected): only those are gone"""
        s = S[k]; have = {p[0] for p in s['parts'] + s['vis']}; assert not [q for q in (*out, *off) if q not in have]
        def screws(p):
            if p[0] not in off: return p
            test, n = off[p[0]]; L = [M for M in p[2] if not test(pos(M))]; assert len(p[2]) - len(L) == n, (p[1], len(p[2]), len(L)); return p[0], times(p[1], len(L)), L
        return [p for p in s['parts'] if p[0] not in out], [screws(p) for p in s['vis'] if p[0] not in out], s['sub']
    kit = lambda g, *K: [(k, l, [rows(p) for p in P]) for x in K for G, k, l, _, P in KIT if (G, k) == (g, x)]      # parts of the kits, at their place in the sealed body
    def made(c, n='', i=None): L = [rows(p) for _, _, p in w.PLACE.get(c, [('', '', App.Placement())])]; return KEY[c], codes.label(c) + n, L if i is None else L[i:i + 1]
    def buy(k, n='', test=lambda q: True): L = [M for M in BOUGHT[k][2] if test(pos(M))]; assert L, k; return k, k + (f' (×{len(L)})' if len(L) > 1 else '') + n, L
    old = lambda g, k, L, n=None: (k, n or next(p[1] for p in S[g]['parts'] + S[g]['vis'] if p[0] == k), [m.mul(rows(q), next(p[2][0] for p in S[g]['parts'] + S[g]['vis'] if p[0] == k)) for q in L])      # a part of the mount v2.0 at its new places
    cable = lambda *K: [('21:' + k, DATA[k]['label'], [m.UN]) for k in K]
    long_ra = [q[:2] for q in w.M3[:3]]; long_dec = [q[:2] for q in w.M3D[:1]]
    GONE = ('s15', 's02', 's12')      # with s05, s01, s09 and s03 of the brake: replaced by the few screws and washers of v2.1, in the library SB. The reducers keep their M3x30 and their nuts, without washers
    ra_, dec_, brake_ = (lambda q: abs(q[2] - 29) < .1), (lambda q: q[0] < 0), (lambda q: q[2] in (27, 56))
    P, X, U = drive('brake', ('s05', 's01', 's09', 's03'), {}); add('v_brake', 'v2.1 - brake', 'Holds the RA axis through the belt when the power is off. Brake of the mount v2.0 with the screws of v2.1', P, X + [buy('SB Screw M3x10 - drives', ' - brake supports', brake_), buy('SB Nut M2 - brake'), buy('SB Washer 9 x 1 - brake shaft')])
    P, X, U = drive('ra', GONE, {'s10': (lambda q: near(q[:2], long_ra), 3)}); add('v_ra', 'v2.1 - RA drive and brake', 'Turns in RA. Drive of the mount v2.0, with its aluminium main pulley A12: a printed one would add errors to the guiding', P, X + [buy('SB Screw M3x10 - drives', ' - RA motor', ra_)], [('v_brake' if k == 'brake' else k, *q) for k, *q in U])
    P, X, U = drive('dec', ('s15', 's02', 's12'), {'s10': (lambda q: near(q[1:], long_dec), 1)}); add('v_dec', 'v2.1 - DEC drive', 'Turns in RA. Drive of the mount v2.0, with its aluminium main pulley A12', P, X + [buy('SB Screw M3x10 - drives', ' - DEC motor', dec_)], U)
    add('v_foot', 'v2.1 - foot', 'Fixed. Output side of the RA reducer. Its flange is turned by 18 deg', [p for p in S['foot_k']['parts']], [buy('SB Screw M3x25 - flange')])
    add('v_flange', 'v2.1 - output flange', 'Fixed. SB-11, 22 thick, with the V-ring of the RA axis; the printed ring SB-30 round it carries nothing. The tube PW-02 carries the wires through the RA shaft', [made('SB-11'), made('SB-30'), buy('SB V-ring V-80A RA')] + kit('pw_flange', 'passe') + [buy('SB Silicone cork RA')], [buy('SB Screw M3x8 countersunk - cable tube'), buy('SB Screw M3x6 button head - flange ring'), buy('SB Washer M3 - flange ring')])
    add('v_inlet', 'v2.1 - housing of the inlets', 'Fixed. 12 V inlet XT60, connector GX12-4 of the Polar Base with its fuse of 3 A', [made('SB-13')] + kit('pw_flange', 'xt60', 'fiche') + [buy('SB GX12-4 socket'), buy('SB GX12-4 plug'), buy('SB Fuse holder MINI'), buy('SB Fuse MINI 3 A')], [buy('SB Screw M3x10 button head')])
    add('v_vixen', 'v2.1 - Vixen plate', 'Fixed. Not needed on the Polar Base', kit('vixen', 'vixen'), kit('vixen', 'm5x12') + [buy('SB Washer 9 x 1')])
    add('v_ring', 'v2.1 - ring of four plates', 'Turns in RA. Rebates locate the four plates', [made('SB-01'), made('SB-02'), made('SB-03'), made('SB-04'), made('SB-19', ' (×2)')], [buy('SB Screw M4x10', ' - ring', lambda q: not top_(q)), buy('SB Screw M3x35', ' - reducers and brake, from inside'), buy('SB Washer M3', ' - under the M3x35', lambda q: not top_(q)), buy('SB Screw M3x8 countersunk', ' - covers of the V-rings', lambda q: abs(q[1]) < 45), buy('SB Vent M12x1.5')])
    add('v_top', 'v2.1 - handle and GPS', 'Turns in RA. GPS antenna of the mount v2.0, under a plastic window', [made('SB-09'), buy('SB O-ring 38 x 2'), buy('SB Handle 96'), old('elec', 'B03', [w.GPS_MOVE]), old('elec', 'gps', [w.GPS_MOVE])],
        [buy('SB Screw M3x10', ' - GPS window', lambda q: q[2] > 130), buy('SB Washer M3', ' - GPS window', top_), ('s17', 'S17 Button head screw M3x6 - GPS bracket (×2)', [rows(p) for p in w.GPS_SCREWS]), buy('SB Screw M4x10', ' - handle', top_), buy('SB Sealing washer M4', ' - handle')])
    add('v_power', 'v2.1 - fuse board', 'Turns in RA. Fuse board F1 / F2 of the Power kit on the printed cradle SB-17, fuses toward the door -Y', [made('SB-17')] + kit('pw_fuses', 'cfus', 'f1', 'f2', 'mr30', 'xt30') + [buy('SB Insulating sheet')], [buy('SB Screw M3x6 - fuse board'), buy('SB Thin nut M3 - fuse board'), buy('SB Screw M3x10', ' - cradle', lambda q: q[2] < 130), buy('SB Washer M3 cradle')])
    add('v_elec', 'v2.1 - main board, link board, Wi-Fi', 'Turns in RA. Main board PCB01 on the rear plate, link board on two spacers in front of it, Wi-Fi module held by the bracket SB-25 and the clamp SB-29, push button', [buy('SB Main board PCB01 without the Wi-Fi module'), buy('SB Link board'), made('SB-25'), made('SB-29'), buy('SB Wi-Fi module LilyGO T-01 C3'), old('elec', 'sma', [w.WIFI]), old('elec', 'wifi', [w.WIFI2]), buy('SB Push button E-Switch PVA6L'), buy('SB O-ring 6 x 1')],
        [old('usb', 'c23', w.SPACERS, 'C23 Spacer M3x11 - link board (×2)'), old('usb', 's17', w.SPACERS, 'S17 Button head screw M3x6 - link board (×2)'), buy('SB Screw M3x5', ' - main board'), buy('SB Screw M3x8 button head - Wi-Fi'), buy('SB Washer 6.4 x 12', ' - Wi-Fi antenna')])
    for i, (k, s) in enumerate((('+Y', 1), ('-Y', -1))): add('v_door_' + 'pm'[i], f'v2.1 - door {k}', 'Turns in RA. The two doors are the same part', [made('SB-05', f', side {k}', i), ('SB O-ring 135 x 2', f'SB O-ring 135 x 2 - door {k}', BOUGHT['SB O-ring 135 x 2'][2][i:i + 1])], [buy('SB Screw M3x8 countersunk', f' - door {k}', lambda q, s=s: q[1] * s > 45)])
    add('v_clamps', 'v2.1 - clamps, knobs and stops', 'Turns in DEC. Clamps and springs of the mount v2.0, larger knobs (head of 32 mm, not 25), stop plates of the Saddle kit', [('molette32' if k == 'molette' else k, l, L) for k, l, L in kit('saddle_k', 'red_sortie', 'A10', 'molette', 'c22')] + kit('sd_saddle', 'arret'), kit('sd_saddle', 'm5x16f'))
    add('v_saddle', 'v2.1 - saddle, cap and drawer', 'Turns in DEC. The drawer SB-21 carries the 12 V board and the USB board of the Saddle kit; the cap SB-23 closes the way of the cables', [made('SB-10'), buy('SB V-ring V-80A DEC'), made('SB-18'), made('SB-21'), made('SB-22'), made('SB-23')] + kit('sd_saddle', 'c12v', 'cusb') + [buy('SB Silicone ring'), buy('SB Silicone cork DEC')], [buy('SB Screw M3x25'), buy('SB Screw M3x10 - cap'), buy('SB Screw M2x10 - boards')] + kit('sd_saddle', 'em2'))
    add('v_weight', 'v2.1 - counterweight', 'Turns in RA. Support SB-28 on the four M6 of the rear plate; bar, weight and two shaft collars. The weight is drawn at its furthest place, 180 from the support. Knob of the weight on the side of the handle, never toward the foot', [made('SB-28')] + [(k, CW[k], [rows(q) for q in P]) for k, P in weight.kit().items()], [buy('SB Screw M6x16 socket head')])
    by = lambda b: [k for k, c in DATA.items() if c['moves'] == b]
    add('v_cab_foot', 'v2.1 - cables, fixed', 'Fixed. Wires in the housing of the inlets and in the tube of the RA shaft, start of the supply cable', cable(*by('foot'))); add('v_cab_body', 'v2.1 - cables in the body', 'Turn in RA. Drawn at the home position', cable(*by('body')))
    add('v_cab_saddle', 'v2.1 - cables of the saddle', 'Turn in DEC', cable(*by('saddle'))); add('v_cab_base', 'v2.1 - cable of the Polar Base', 'From the flange to the electronics box. Drawn for 48 degrees of latitude and azimuth 0: hidden elsewhere', cable(*by('base')))
    return S
m.se = se; GROUPS = ('v_brake', 'v_ra', 'v_dec', 'v_foot', 'v_flange', 'v_inlet', 'v_vixen', 'v_ring', 'v_top', 'v_power', 'v_elec', 'v_door_p', 'v_door_m', 'v_clamps', 'v_saddle', 'v_weight', 'v_cab_foot', 'v_cab_body', 'v_cab_saddle', 'v_cab_base')      # ra_motor, the four groups of the Homing kit and the groups of the Polar Base are used as they are

# ---- complete files. The line with SB-02 comes before the first line that turns in DEC
def lines(vixen):
    return [('v2.1 - foot (fixed)', ('v_foot',), 'Output side of the RA reducer and its twelve screws', 'ground'), ('v2.1 - flange and inlets (fixed)', ('v_flange', 'v_inlet', 'hm_flag_ra'), 'With the flag of the RA home sensor', 'ground')] + ([('v2.1 - Vixen plate (fixed)', ('v_vixen',), 'Not needed on the Polar Base', 'ground')] if vixen else []) + [
        ('v2.1 - drives, brake, home sensors (turn in RA)', ('v_ra', 'ra_motor', 'v_dec', 'hm_ra', 'hm_dec'), 'Drives of the mount v2.0 with their aluminium main pulleys A12, sensors of the Homing kit', 'RA'), ('v2.1 - ring, handle, GPS (turn in RA)', ('v_ring', 'v_top'), '', 'RA'), ('v2.1 - electronics (turn in RA)', ('v_power', 'v_elec'), 'Fuse board, main board, link board, Wi-Fi, push button', 'RA'),
        ('v2.1 - door +Y (turns in RA)', ('v_door_p',), 'Click on its eye to see the inside', 'RA'), ('v2.1 - door -Y (turns in RA)', ('v_door_m',), 'Click on its eye to see the inside', 'RA'), ('v2.1 - saddle, clamps, knobs (turn in DEC)', ('v_clamps', 'v_saddle', 'hm_flag_dec'), 'With the flag of the DEC home sensor', 'DEC'),
        ('v2.1 - counterweight (turns in RA)', ('v_weight',), 'Support SB-28, bar, weight and collars. It does not raise the weight allowed', 'RA'),
        ('Cables - fixed', ('v_cab_foot',), '', 'ground'), ('Cables - in the body (turn in RA)', ('v_cab_body',), 'Drawn at the home position', 'RA'), ('Cables - in the saddle (turn in DEC)', ('v_cab_saddle',), '', 'DEC')]
m.HAUT.clear(); m.HAUT['v21'] = (NAME, lines(True)); m.HAUT['all'] = (ONBASE, m.PB27('q5r') + [('Cable of the Polar Base', ('v_cab_base',), 'From the flange to the electronics box, drawn for latitude 48 and azimuth 0 only', 'base')] + lines(False))
_pose = m.pose27; m.pose27 = lambda *a, **k: dict(_pose(*a, **k), v_cab_base=_pose(*a, **k)['q1']); m.EXPR27['v_cab_base'] = m.EXPR27['q1']; m.VU27['v_cab_base'] = m.LEAD27
_about = ['HEMY v2.1 is a study: drawn and checked in 3D, it has NOT been built or tested. The mount v2.0 has been built.', '',
    'New: the ring of four plates SB-01 to SB-04, two identical doors SB-05, the GPS window SB-09, the saddle SB-10 with its drawer and its cap, the flange SB-11 with its printed ring SB-30 and its printed housing SB-13, the cradle SB-17 of the fuse board, the link board, the bracket SB-25 and the clamp SB-29 of the Wi-Fi module, the covers SB-19 of the V-rings, the support SB-28 of the counterweight, and the parts whose name starts with SB.', '',
    'From the mount v2.0: motors, reducers, main pulleys A12, belts, brake, main board PCB01, GPS antenna, Wi-Fi antenna, clamps and knobs. From the kits: tube PW-02, fuse board and plugs of the Power kit; boards and stops of the Saddle kit; sensors and flags of the Homing kit. The motor of the Quiet kit fits in the place of the RA motor, it is not drawn.', '',
    'To see the inside, click on the eye of a line "door". The cables have their own lines, each cable with its plugs: fixed, in the body, in the saddle. The counterweight has its line too. They are drawn at the home position; the wires in the two shafts are cut there only for the drawing.',
    'Wires: red = +, black = -, green and white = USB data, white and blue = data of the Polar Base. To move a wire: open parts/cables/Cables v2.1, then double-click its "Path".', '',
    'Not drawn: the sealant, the grease, most cable ties. The seals are drawn squeezed. Plugs, push button and Wi-Fi module: simple shapes with the sizes of the data sheets.', '', 'Colours: dark gray = ring, saddle and flange; red = rear plate and support of the counterweight; natural = doors; sand = 3D prints.', '', m._tree, '',
    'Names: the number of the part, then its name. SB = HEMY v2.1; SB without a number = bought part. PW, SD, HM = parts of the Power, Saddle and Homing kits. A = machined, B = 3D printed, C = bought, S = screws, PCB = boards, all for the mount v2.0.']
m.LISEZ['v21'] = [NAME, '', *_about, '', *m._mouse[:3], '', 'The DEC motor is turned by 3.97° compared with the Onshape drawing, so that the 166 mm belt has the right length.']
m.LISEZ['all'] = [ONBASE, '', 'THE POLAR BASE', *m._b, 'The cable from the flange of the mount to the electronics box, with its four wires in the box, is drawn for 48° and azimuth 0 only: it is hidden elsewhere.', '', 'THE MOUNT', 'Screwed straight on the tilt plate of the base, without the Vixen plate. RA (-105 to +90°) and DEC are also in "Settings".', f'To turn them with the mouse, open "{NAME}".', '', *_about]

def run(script, **env):
    """runs a script of this folder as it is, with the additions above"""
    for k in ('MONDONE', 'SE', 'HAUT'): os.environ.pop(k, None)
    os.environ.update(env); f = HERE.rstrip('/') + '/' + script; ns = {'__name__': 'sealed', '__file__': f}; exec(compile(open(f, encoding='utf-8').read(), f, 'exec'), ns); return ns
def finish(d, comment=NEVER):
    d.License = 'GPL-3.0'; d.LicenseURL = 'https://www.gnu.org/licenses/gpl-3.0.html'; d.Comment = comment; d.CreatedBy = ''; d.LastModifiedBy = ''; d.save()
def close():
    for n in list(App.listDocuments()): App.closeDocument(n)

def paint():
    """colours of the library "SB Bought parts" for couleurs.py: one colour for a part, one for each solid of the boards, of the push button and of the Wi-Fi module"""
    board = json.load(open(HERE + '/json/couleurs/parts__bought__Electronics.json'))['pcb01']; T = {}; WHITE, METAL, DARK = (.93, .91, .84), (.78, .79, .80), (.12, .12, .13)
    def link(s):
        a = lambda b: (b.XLength, b.YLength, b.ZLength, *b.Center); X, Y, Z, x, y, z = a(s.BoundBox); big = max(X, Y, Z)
        if big > 60: return (.10, .42, .24)
        if min(X, Y) < .55 and min(X, Z) < .55 or min(X, Z) < .55 and min(Y, Z) < .55: return METAL
        if (y > 32 and x > 46 and not (big > 10.5 and Y > 6)) or y < -28: return WHITE
        if abs(Y - 6.3) < .2: return (.16, .20, .42)
        return (.80, .68, .46) if x < 45 and abs(Y - 2.5) < .1 else (.82, .50, .16) if big < 3.4 else DARK
    L = {n: s for n, s, *_ in w.achetes()}; g = L['SB Main board PCB01 without the Wi-Fi module']; own = {n for n, *_ in connectors.bought()}; key = lambda s: tuple(round(v, 3) for v in (*s.BoundBox.Center, s.BoundBox.DiagonalLength, len(s.Faces)))
    import tempfile, Part
    with zipfile.ZipFile(m.RACINE + 'parts/bought/Electronics.FCStd') as z, tempfile.TemporaryDirectory() as D: z.extract('pcb01.Shape.brp', D); s = Part.Shape(); s.importBrep(D + '/pcb01.Shape.brp')
    s.Placement = App.Placement(); C = {key(q): c for q, (_, c) in zip(s.Solids, board)}
    for n, k in _names.items():
        if n not in L: continue
        if n == 'SB Link board': T[k] = [[len(q.Faces), link(q)] for q in L[n].Solids]
        elif n in own: T[k] = connectors.colours(n)
        elif L[n] is g: T[k] = [[len(q.Faces), C[key(q)]] for q in L[n].Solids]
        else: T[k] = list(BOUGHT[n][1])
    json.dump(T, open(HERE + '/json/couleurs/' + LIB.replace('/', '__') + '.json', 'w')); print('OK colours of', LIB, len(T))
def build():
    for k in os.environ.get('ONLY', 'paint,' + ','.join(GROUPS) + ',v21,all').split(','):
        if k == 'paint': paint(); continue
        ns = run('monter.py', **({'HAUT': k} if k in FILES else {'SE': k})); finish(ns['d']); close()

def leaves(name):
    """(label, shape) of every part of a complete file, in its own axes"""
    import Part
    App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading', True); d = App.openDocument(m.RACINE + name + '.FCStd', True); asm = d.getObject('Assemblage'); have = []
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
    if what == 'settings':
        os.environ['HAUT'] = 'all'; f = HERE.rstrip('/') + '/polar_base_check.py'; exec(compile(open(f, encoding='utf-8').read(), f, 'exec'), {'__name__': 'sealed', '__file__': f}); return
    if what == 'axes':
        os.environ.update(HAUT='v21', QUOI='axes'); os.environ.pop('CTLDONE', None); f = HERE.rstrip('/') + '/controle.py'; exec(compile(open(f, encoding='utf-8').read(), f, 'exec'), {'__name__': 'sealed', '__file__': f}); return close()
    asm, have = leaves(ONBASE if what == 'base' else NAME); n = sum(len(s.Solids) for _, s in have); back = App.Placement(App.Matrix(*[x for l in _pose(48, 0)['mount'] for x in l], 0, 0, 0, 1)).inverse() if what == 'base' else App.Placement()
    if what == 'step':
        import Import, tempfile
        f = tempfile.mkdtemp() + '/a.step'; Import.export([asm], f); s = Part.Shape(); s.read(f); print('STEP export', 'OK ' if len(s.Solids) == n else 'KO ', len(s.Solids), 'solids, in the file', n); return close()
    box = lambda s: (lambda b: (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax))(s.optimalBoundingBox(False, False)); want, mine = {}, {}
    def put(D, n, s, p=App.Placement()): q = s.copy(); q.Placement = p * q.Placement; D.setdefault(n, []).append(q)
    for c in MADE:
        s = Part.Shape(); s.read(w.STEPS + codes.publie(c))
        for _, _, p in w.PLACE.get(c, [('', '', App.Placement())]): put(want, codes.label(c), s, p)
    for n_, s, _, _, P in w.achetes():
        if what == 'base' and n_ == 'SB Washer 9 x 1': continue      # screws of the Vixen plate
        for _, p in P: put(want, n_, s, p)
    for l, s in have:
        if l.startswith('SB'): put(mine, next(n for n in sorted(want, key=len, reverse=True) if l.startswith(n)), s, back)
    ko = 0
    for n_ in sorted(want):
        A = Part.makeCompound(want[n_]); B = Part.makeCompound(mine.get(n_, [])); e = max(abs(a - b) for a, b in zip(box(A), box(B))) if n_ in mine else None; good = e is not None and e < .002 and abs(A.Volume - B.Volume) < 1e-4 * A.Volume and len(A.Solids) == len(B.Solids); ko += not good
        if not good: print('PLACE KO ', n_, len(B.Solids), 'solids, box within', None if e is None else f'{e:.4f} mm')
    print('PLACES', 'OK ' if not ko else 'KO ', len(want) - ko, 'of', len(want), 'parts at their place'); c = [l for l, _ in have if l in {q['label'] for q in DATA.values()}]; print('CABLES', len(c), 'of', len(DATA))
    bare = lambda t: re.sub(r' \(×\d+\)', '', t); count = {}
    for l, _ in have: count[bare(l)] = count.get(bare(l), 0) + 1
    skip = {'vixen'} if what == 'base' else set(); lost = [l for g, _, l, _, _ in KIT if g not in skip and not any(k.startswith(bare(l)) for k in count)] + [l for l in CW.values() if not any(k.startswith(bare(l)) for k in count)]; print('KITS', 'OK ' if not lost else 'KO ', 'parts of the Power, Saddle and Homing kits, and the counterweight', 'all there' if not lost else ('missing', lost))
    off = [l for l, _ in have if re.match(r'A0[1-69]|A11|CW-01|C09|C10|C13|C14|C21|B01|B02|PCB0[1789]|PW-01|SD-0[1356]|S15|S18|S19|S20|S23|SB-1[2456]|PW Fuse F3', l)]; print('OFF', 'OK ' if not off else 'KO ', off); print('SOLIDS', n); close()

def colours():
    """in a window: couleurs.py paints the library and the cables, or puts the icons of the joints; then the colours of the made parts are written in the links, because the files of the parts have none"""
    import FreeCADGui as Gui; lot = os.environ['LOT']
    if lot == 'pieces': m.P20.clear(); m.PK.clear(); os.environ['FILTRE'] = 'SB Bought parts|Cables v2.1|Connectors v2.1'
    if lot == 'se': new = {k: q for k, q in se().items() if k in GROUPS}; m.se = lambda: new
    if lot == 'haut': os.environ['HAUT'] = os.environ.get('ONLY', 'v21,all')
    f = HERE.rstrip('/') + '/couleurs.py'; ns = {'__name__': 'sealed', '__file__': f}; text = open(f, encoding='utf-8').read()
    if lot == 'pieces': text = text.replace("+[(m.codes.fichier('A05b'),'','plaque'),(m.codes.fichier('A13'),'','mobile')]", ''); text = text.replace("ESSAI={m.codes.fichier(c) for c in('A01','A03','A08','C10')}", 'ESSAI=set()')
    exec(compile(text, f, 'exec'), ns); old = ns['assemblage']
    def assemblage(f):
        d = App.openDocument(m.RACINE + f + '.FCStd'); n = 0
        for o in d.Objects:
            if o.TypeId != 'App::Link': continue
            t = o
            while t.TypeId == 'App::Link': t = t.LinkedObject      # not getLinkedObject: it stops at a series
            c = re.match(r'(SB-\d\d) ', os.path.basename(t.Document.FileName))
            if not c: continue
            k = ns['mat'](COLOURS.get(c[1], PRINT)); o.ViewObject.OverrideMaterial = True; o.ViewObject.ShapeAppearance = (k,); n += 1
            if o.ElementCount: o.ViewObject.OverrideMaterialList = [True] * o.ElementCount; o.ViewObject.MaterialList = [k] * o.ElementCount
        ns['dit'](f, 'links of made parts', n); d.save(); old(f)
    ns['assemblage'] = assemblage

if not os.environ.get('SBADONE'):
    os.environ['SBADONE'] = '1'
    import traceback
    try: colours() if os.environ.get('LOT') else check(os.environ['CHECK']) if os.environ.get('CHECK') else build()
    except Exception: traceback.print_exc(file=sys.stdout)      # without this FreeCAD stops without a word
