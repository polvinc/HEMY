"""Complete file of the mount v2.0 with the Weather kit. The kit is designed and calculated, never built, never tested.

  T=900 ./fc.sh $PWD/weather_assembly.py               the 8 groups in assemblies/weather, then the complete file
  LOT=se T=300 ./gui.sh $PWD/weather_assembly.py       in a window: colours of the groups
  LOT=haut T=300 ./gui.sh $PWD/weather_assembly.py     in a window: colours of the complete file
  CHECK=1 T=900 ./fc.sh $PWD/weather_assembly.py       places against the script of the parts, axes, solids of a STEP export

It uses monter.py and couleurs.py as they are, and adds to monture.py, in memory only, what is described below. No other file of the project changes.
The parts come from kit_weather.py: after a change there, run this script again."""
import os, sys, zipfile, re, math
HERE = os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import FreeCAD as App, monture as m, codes
NAME = 'HEMY v2.0 mount with the Weather kit - NOT BUILT'
NEVER = 'HEMY upgrade: designed and calculated, never built or tested'
WHITE = (.93, .93, .90)       # white ASA, the only colour allowed for this kit
os.environ['KIT_DONE'] = '1'; import kit_weather as w
rows = lambda P: [list(P.Matrix.A[4 * i:4 * i + 4]) for i in range(3)]

# ---- parts of the kit: the made ones, then the bought ones (their file is a library: one object for each)
for c in w.BED: m.PK[c] = (codes.fichier(c), 'imprime')
LIB = codes.commerce('WX'); BOUGHT = {n: (note, col, [rows(p) for p in P]) for n, _, note, col, P in w.achetes()}; COLOUR = {n: q[1] for n, q in BOUGHT.items()}
def names():
    """label of a bought part -> name of its object in the library"""
    with zipfile.ZipFile(m.RACINE + LIB + '.FCStd') as z: t = z.read('Document.xml').decode()
    return dict((l, n) for n, l in re.findall(r'<Object name="(\w+)"[^>]*>(?:(?!</Object>).)*?<Property name="Label"[^>]*>\s*<String value="([^"]*)"', t[t.index('<ObjectData'):], re.S))
_names = names(); _fichier = m.fichier
m.fichier = lambda k: (LIB, _names[k]) if k in BOUGHT else _fichier(k)

# ---- groups. RULE of monture.py: a group belongs to one product only and turns with one body only
_se = m.se
def se():
    S = _se()
    def keep(k, new, label, note, out=(), screws=()):
        """a group of the mount v2.0, without what the kit takes off"""
        s = S[k]; bad = [q for q in out if q not in [p[0] for p in s['parts']]]; assert not bad, bad
        S[new] = dict(s, file='assemblies/weather/' + codes.simple(label), label=label, note=note, prod='weather', parts=[p for p in s['parts'] if p[0] not in out], vis=[p for p in s['vis'] if not any(x in p[1] for x in screws)])
    keep('foot', 'wm_foot', 'Foot without the 12 V inlet', 'Fixed. The board PCB08 is off: the umbrella of the Weather kit covers its window', ('pcb08',))
    keep('frame', 'wm_frame', 'Frame without the viewfinder support', 'Turns in RA. The viewfinder support C21 is off: the hood takes its place', ('chercheur',), ('viewfinder support',))
    keep('cables', 'wm_cables', 'Cables without those of the saddle', 'The cables of the saddle board PCB07 are off: a plug closes the DEC shaft', ('20:cab_usb', '20:cab_12v'))
    keep('saddle', 'wm_saddle', 'Saddle without its board and its knobs', 'Turns in DEC. The knobs C20, the cover B01, the board PCB07 and its cables are off', ('molette', 'B01', 'pcb07', '20:cab_usb_p', '20:cab_12v_p'))
    made = lambda c, n='': (c, codes.label(c) + n, [rows(p) for p in w.PLACE.get(c, [App.Placement()])])
    def buy(k, n=''): L = BOUGHT[k][2]; return (k, k + (f' (×{len(L)})' if len(L) > 1 else '') + n, L)
    def add(k, label, note, parts, screws=()): S[k] = dict(file='assemblies/weather/' + codes.simple(label), label=label, note=note, parts=parts, vis=list(screws), sub=[], prod='weather')
    knob = next(n for n in BOUGHT if n.startswith('WX Knob'))
    add('wx_hood', 'Weather kit - hood', 'Turns in RA. Open only toward the foot. The threaded rod passes under the bar of the handle and holds the hood',
        [made('WX-01'), buy('WX Threaded rod M5'), buy('WX EPDM foam, fitted')], [buy('WX Cap nut M5'), buy('WX Washer with EPDM 5.5 x 16'), buy('WX Nut M5'), buy('WX Insert M3')])
    add('wx_body', 'Weather kit - collar, drip strip, tail grid, shaft plug', 'Turns in RA. The shaft plug WX-06 is in the hollow shaft of the DEC reducer: on the mount it turns with this shaft, here it stays with the body, like the shaft',
        [made('WX-03', ' (×2)'), made('WX-07'), made('WX-08'), made('WX-06'), buy('WX O-ring 15 x 2')], [buy('WX Screw M3x8', ' - tail grid')])
    add('wx_umbrella', 'Weather kit - umbrella, foot plug', 'Fixed, on the foot A11. Umbrella in two halves; the plug fills the slot of the 12 V inlet', [made('WX-04a'), made('WX-04b'), made('WX-10')], [buy('WX Screw M3x16', ' - umbrella'), buy('WX Nut M3', ' - umbrella')])
    add('wx_saddle', 'Weather kit - V-ring, carrier, saddle plug, knobs', 'Turns in DEC. The V-ring turns with the saddle, its lip rubs on main frame B', [made('WX-02'), buy('WX V-ring V-80A'), made('WX-05'), buy(knob)])
    return S
m.se = se; GROUPS = ('wm_foot', 'wm_frame', 'wm_cables', 'wm_saddle', 'wx_hood', 'wx_body', 'wx_umbrella', 'wx_saddle')

# ---- complete file: the mount in three lines, then the kit in four lines that follow each other
LINES = [('Mount v2.0 - foot (fixed)', ('wm_foot',), 'Without the 12 V inlet PCB08', 'ground'), ('Mount v2.0 - body (turns in RA)', ('wm_frame', 'bottom', 'ra', 'ra_motor', 'dec', 'elec', 'usb', 'wm_cables'), 'The box: frame, drives, brake, electronics', 'RA'),
         ('Mount v2.0 - saddle (turns in DEC)', ('wm_saddle',), 'Without its knobs, its cover and its board', 'DEC'),
         ('Weather kit - umbrella, foot plug (fixed)', ('wx_umbrella',), '', 'ground'), ('Weather kit - collar, drip strip, tail grid, shaft plug (turn in RA)', ('wx_body',), '', 'RA'),
         ('Weather kit - hood (turns in RA)', ('wx_hood',), 'Click on its eye to see the mount under it', 'RA'), ('Weather kit - V-ring, carrier, saddle plug, knobs (turn in DEC)', ('wx_saddle',), '', 'DEC')]
m.HAUT['weather'] = (NAME, LINES)
m.LISEZ['weather'] = [NAME, '', 'The Weather kit is designed and calculated, but it has NOT been built or tested. The mount v2.0 has been built.', '',
    'The kit is in the lines "Weather kit". Its printed parts are white: white ASA is the only plastic and the only colour allowed for them. To see the mount under the hood, click on the eye of the line "Weather kit - hood".', '',
    'Taken off the mount for the kit: the two knobs C20 (the kit has knobs of 25 mm), the cover B01, the saddle board PCB07 and its cables, the 12 V inlet PCB08 under the foot, the viewfinder support C21.',
    'Not drawn: the sealant and the grease (15 places), the two screws M3x10 of the saddle plug WX-05, the cables that leave through the tail grid. The gauge WX-09 is a tool: see parts/weather/. The foam is drawn squeezed. Bought parts have simple shapes.', '',
    m._tree, '', 'Names: the number of the part, then its name. WX = Weather kit; WX without a number = bought part. A = machined, B = 3D printed, C = bought, S = screws, PCB = boards, all for the mount v2.0.', ''] + m._mouse

def run(script, **env):
    """runs a script of this folder as it is, with the additions above"""
    for k in ('MONDONE', 'SE', 'HAUT'): os.environ.pop(k, None)
    os.environ.update(env); f = HERE.rstrip('/') + '/' + script; ns = {'__name__': 'weather', '__file__': f}; exec(compile(open(f, encoding='utf-8').read(), f, 'exec'), ns); return ns
def finish(d, comment=NEVER):
    d.License = 'GPL-3.0'; d.LicenseURL = 'https://www.gnu.org/licenses/gpl-3.0.html'; d.Comment = comment; d.CreatedBy = ''; d.LastModifiedBy = ''; d.save()
def close():
    for n in list(App.listDocuments()): App.closeDocument(n)

def build():
    for k in os.environ.get('ONLY', ','.join(GROUPS) + ',weather').split(','):
        ns = run('monter.py', **({'HAUT': k} if k == 'weather' else {'SE': k})); finish(ns['d'], '' if k.startswith('wm_') else NEVER); close()      # the four groups wm_ hold only parts of the mount v2.0, which has been built

def check():
    """the solids of the complete file against the parts and the places of kit_weather.py; what is off; both axes; the number of solids of a STEP export"""
    import Part, Import, tempfile
    App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading', True); V = App.Vector
    d = App.openDocument(m.RACINE + NAME + '.FCStd', True); asm = d.getObject('Assemblage'); have = []
    def walk(o, path):
        t = o.getLinkedObject(True)
        if o.TypeId == 'Assembly::AssemblyLink' or t.TypeId == 'App::Part':
            for c in (o if o.TypeId == 'Assembly::AssemblyLink' else t).Group:
                if hasattr(c, 'Placement') and c.TypeId != 'App::Origin': walk(c, path + c.Name + '.')
        else: have.append((path, o.Label, Part.getShape(asm, path, needSubElement=False)))
    for path, o in m.liens(asm): walk(o, path)
    box = lambda s: (lambda b: (b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax))(s.optimalBoundingBox(False, False))
    want = []
    for c in w.BED:
        if c == 'WX-09': continue
        s = Part.Shape(); s.read(w.STEPS + codes.publie(c))
        for p in w.PLACE.get(c, [App.Placement()]): q = s.copy(); q.Placement = p * q.Placement; want.append((codes.label(c), q))
    for n, s, _, _, P in w.achetes():
        for p in P: q = s.copy(); q.Placement = p * q.Placement; want.append((n, q))
    mine = {}
    for path, l, s in have:
        if l.startswith('WX'): mine.setdefault(re.sub(r' \(×\d+\).*| - (series|tail grid|umbrella)$', '', l), []).append(s)
    for n in sorted({q[0] for q in want}):
        A = Part.makeCompound([s for k, s in want if k == n]); B = Part.makeCompound(mine.get(n, [])); e = max(abs(a - b) for a, b in zip(box(A), box(B))) if n in mine else None
        print('PLACE', 'OK ' if e is not None and e < .002 and abs(A.Volume - B.Volume) < 1e-4 * A.Volume and len(A.Solids) == len(B.Solids) else 'KO ', n, len(B.Solids), 'solids, box within', None if e is None else f'{e:.4f} mm')
    off = [l for _, l, _ in have if re.match(r'C20|C21|B01|PCB07|PCB08|S23|USB cable|12 V cable', l) or 'viewfinder' in l]; print('OFF', 'OK ' if not off else 'KO ', off); n = sum(len(s.Solids) for _, _, s in have)
    f = tempfile.mkdtemp() + '/a.step'; Import.export([asm], f); s = Part.Shape(); s.read(f); print('STEP export', 'OK ' if len(s.Solids) == n else 'KO ', len(s.Solids), 'solids, in the file', n); close()
    os.environ.update(HAUT='weather', QUOI='axes'); os.environ.pop('CTLDONE', None); f = HERE.rstrip('/') + '/controle.py'; exec(compile(open(f, encoding='utf-8').read(), f, 'exec'), {'__name__': 'weather', '__file__': f}); close()

def colours():
    """in a window: couleurs.py puts the icons of the joints, then the colours of the kit are written in the links, because the files of its parts have none"""
    import FreeCADGui as Gui; _base = _se(); lot = os.environ['LOT']
    if lot == 'se': new = {k: q for k, q in se().items() if k in GROUPS}; m.se = lambda: new
    else: m.HAUT.clear(); m.HAUT['weather'] = (NAME, LINES); os.environ['HAUT'] = 'weather'
    f = HERE.rstrip('/') + '/couleurs.py'; ns = {'__name__': 'weather', '__file__': f}; exec(compile(open(f, encoding='utf-8').read(), f, 'exec'), ns); old = ns['assemblage']
    def assemblage(f):
        d = App.openDocument(m.RACINE + f + '.FCStd'); n = 0
        for o in d.Objects:
            if o.TypeId != 'App::Link': continue
            t = o
            while t.TypeId == 'App::Link': t = t.LinkedObject      # not getLinkedObject: it stops at a series
            if not os.path.basename(t.Document.FileName).startswith('WX'): continue
            k = ns['mat'](COLOUR.get(t.Label, WHITE)); o.ViewObject.OverrideMaterial = True; o.ViewObject.ShapeAppearance = (k,); n += 1
            if o.ElementCount: o.ViewObject.OverrideMaterialList = [True] * o.ElementCount; o.ViewObject.MaterialList = [k] * o.ElementCount
        ns['dit'](f, 'links of the kit', n); d.save(); old(f)
    ns['assemblage'] = assemblage

if not os.environ.get('WXADONE'):
    os.environ['WXADONE'] = '1'
    if os.environ.get('LOT'): colours()
    elif os.environ.get('CHECK'): check()
    else: build()
