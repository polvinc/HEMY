"""Cables of HEMY v2.1: json/cables-v2.1.json -> parts/cables/Cables v2.1.FCStd. Drawn and checked in 3D, never built, never tested.

  T=300 fc.sh sealed_body_cables.py              the file of the cables
  CHECK=1 T=100 fc.sh sealed_body_cables.py      reads the file again: one valid solid per wire, volume against the length, and the solids of the plugs

Each cable ends in its plug: the shapes and their places are in sealed_body_connectors.py, the headers of the link board in its own STEP file.

Each wire = a path (Draft curve through points), a circle attached to its start, a sweep. Each cable = one compound, used by sealed_body_assembly.py. The same tree as in the files
of cables.py. Everything is drawn in the axes of the mount, at home; the cable of the Polar Base and the leads of its two motors, base_az and base_alt, in the axes of the base, at 48 degrees and azimuth 0. The electronics box turns in azimuth: they bend only with the latitude.
The wires that go through the RA shaft and through the DEC shaft are in one piece in reality: they are cut here at the end of the tube of the RA shaft and in the tube of the DEC shaft, so that each piece turns with its body.
The motors and the brake have in-line plugs (JST PAL, 2 mm pitch): with the case closed, no driver reaches the terminals of the main board.
Home sensors: the 200 mm leads are cut to 120. Wi-Fi antenna: lead of 100 in coax 1.13. INPUT and SADDLE have 12 mm more than the shortest way, to be plugged by hand.
Turning, calculated only: no tie on the USB cable between the DEC tube and the last 20 mm before J4; the twist of DEC goes there.
To move a wire by hand: open the file, double-click its "Path". The paths come from a calculation that keeps each wire off the parts and off the other wires, with a smallest radius."""
import os, sys, json, math
HERE = os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
FILE = 'parts/cables/Cables v2.1'; DATA = json.load(open(HERE + '/json/cables-v2.1.json', encoding='utf-8'))
def plugs(key):
    """[(label, [(solid, colour)], place)] of one cable"""
    import sealed_body_connectors as k
    return [(label, solids, place) for c, label, solids, place, _ in k.PLUGS if c == key]
def build():
    import FreeCAD as App, Part, Draft, monture as m
    V = App.Vector; d = App.newDocument('Cables'); d.Label = 'Cables of HEMY v2.1 - NOT BUILT'; bad = []; colours = {}
    def group(n, inside=None):
        g = d.addObject('App::DocumentObjectGroup', 'Group'); g.Label = n
        if inside: inside.addObject(g)
        return g
    G = group('Paths and sweeps (to be edited here)')
    for c in DATA:
        g = group('Paths - ' + c['label'], G); L = []
        for w in c['wires']:
            n = f'{w["name"]} ({c["key"]})'
            t = Draft.make_bspline([V(*p) for p in w['points']], closed=False, face=False); t.Label = 'Path - ' + n; t.Label2 = 'Double-click to move the points'; d.recompute()
            s = d.addObject('Part::Circle', 'Section'); s.Label = f'Section - {n}, {w["d"]} mm'; s.Radius = w['d'] / 2; s.AttachmentSupport = [(t, 'Edge1')]; s.MapMode = 'NormalToEdge'; s.MapPathParameter = 0; d.recompute()
            b = d.addObject('Part::Sweep', 'Sweep'); b.Sections = [s]; b.Spine = (t, ['Edge1']); b.Solid = True; b.Label = 'Sweep - ' + n; best = None
            for frenet in (False, True):
                b.Frenet = frenet; d.recompute(); e = 9 if 'Invalid' in b.State or not b.Shape.isValid() or b.Shape.Volume <= 0 else abs(b.Shape.Volume / (math.pi * (w['d'] / 2) ** 2 * t.Shape.Length) - 1)      # a good sweep has the volume of the straight wire
                if best is None or e < best[0]: best = (e, frenet)
                if e < .01: break
            if b.Frenet != best[1]: b.Frenet = best[1]; d.recompute()
            if best[0] > .02 or abs(t.Shape.Length - w['length']) > .5: bad.append((n, round(best[0], 3), round(t.Shape.Length, 1), w['length']))
            for o in (t, s, b): g.addObject(o)
            L.append(b); colours[b.Name] = list(m.C[w['colour']])
        C = [[len(q.Shape.Faces), list(m.C[w['colour']])] for q, w in zip(L, c['wires'])]
        for label, solids, place in plugs(c['key']):
            b = d.addObject('Part::Feature', 'Plug'); b.Label = f'{label} ({c["key"]})'; b.Shape = Part.makeCompound([q for q, _ in solids]); b.Placement = place; g.addObject(b); L.append(b); colours[b.Name] = [[len(q.Faces), list(k)] for q, k in solids]; C += colours[b.Name]
        k = d.addObject('Part::Compound', 'cable_' + c['key']); k.Links = L; k.Label = c['label']; k.Label2 = c['note']; d.recompute(); colours[k.Name] = C
    d.recompute(); d.License = 'GPL-3.0'; d.LicenseURL = 'https://www.gnu.org/licenses/gpl-3.0.html'; d.Comment = 'HEMY upgrade: study, drawn and checked in 3D, never built or tested'; d.CreatedBy = ''; d.LastModifiedBy = ''
    p = m.RACINE + FILE + '.FCStd'; d.saveAs(p); json.dump(colours, open(HERE + '/json/couleurs/' + FILE.replace('/', '__') + '.json', 'w')); print('PROBLEM' if bad else 'OK', FILE, len(DATA), 'cables', sum(len(c['wires']) for c in DATA), 'wires', round(os.path.getsize(p) / 1e6, 2), 'MB', bad)
def check():
    import FreeCAD as App, monture as m
    d = App.openDocument(m.RACINE + FILE + '.FCStd', True)
    for c in DATA:
        s = d.getObject('cable_' + c['key']).Shape; n = len(c['wires']); p = sum(len(q) for _, q, _ in plugs(c['key'])); v = [q.Volume / (math.pi * (w['d'] / 2) ** 2) for q, w in zip(s.Solids, c['wires'])]
        print('OK ' if len(s.Solids) == n + p and all(q.isValid() for q in s.Solids) and all(abs(a - w['length']) < .02 * w['length'] + .3 for a, w in zip(v, c['wires'])) else 'KO ', c['label'], [round(a) for a in v], [w['length'] for w in c['wires']], f'and {p} solids of its plugs' if p else '')
if not os.environ.get('SBCDONE'):
    os.environ['SBCDONE'] = '1'
    import traceback
    try: check() if os.environ.get('CHECK') else build()
    except Exception: traceback.print_exc(file=sys.stdout)
    sys.stdout.flush(); os._exit(0)
