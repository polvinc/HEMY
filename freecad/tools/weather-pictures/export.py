"""Step 1 of make.sh, in FreeCAD without a window: every part as a mesh for Blender, its place, and the parts cut by a plane for the two sections.
  OUT=<folder> [ANTENNA=<the folder antenna>] [DO=parts,dec,ra,antenna] ../fc.sh export.py
The places come from ../weather_assembly.py: the pictures show what the FreeCAD file shows."""
import os, sys, json, math, glob
if not os.environ.get('XPDONE'):
    os.environ.update(XPDONE='1', WXADONE='1'); HERE = os.environ['HEMY_OUTILS']; sys.path.insert(0, HERE); sys.dont_write_bytecode = True
    import FreeCAD as App, Part, MeshPart, Import, numpy as np, weather_assembly as wa, monture as m
    V = App.Vector; OUT = os.environ['OUT'].rstrip('/') + '/'; os.makedirs(OUT + 'mesh', exist_ok=True); App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading', True)
    DO = os.environ.get('DO', 'parts,dec,ra,antenna').split(','); S = m.se(); ITEMS = []; COL = {os.path.basename(j)[:-5].replace('__', '/'): json.load(open(j)) for j in glob.glob(m.ICI + '/json/couleurs/*.json')}
    def group(k, role, M=None):
        for kk, lab, L in S[k]['parts'] + S[k]['vis']:
            for x in L: ITEMS.append(dict(se=k, role=role, key=kk, label=lab, M=x if M is None else m.mul(M, x)))
        for kk, pl in S[k]['sub']: group(kk, role, pl if M is None else m.mul(M, pl))
    for _, ks, _, role in wa.LINES:
        for k in ks: group(k, role)
    ITEMS.append(dict(se='wx_tool', role='RA', key='WX-09', label='WX-09 Gauge', M=None)); G9 = [wa.rows(p) for p in wa.w.PLACE['WX-09']]; ITEMS[-1]['M'] = G9[0]; ITEMS += [dict(ITEMS[-1], M=x) for x in G9[1:]]
    DOCS = {}
    def source(k):
        f, n = m.fichier(k)
        if f not in DOCS: DOCS[f] = App.openDocument(m.RACINE + f + '.FCStd', True)
        d = DOCS[f]; o = d.getObject(n) if n else next(o for o in d.Objects if o.TypeId == 'PartDesign::Body'); s = o.Shape.copy(); s.Placement = App.Placement(); return s, f, n
    def colour(k, f, n):
        c = m.C.get(m.P20[k][2]) if k in m.P20 else wa.COLOUR.get(k) or (wa.WHITE if k.startswith('WX-') else COL.get(f, {}).get(n)); return c or (.5, .5, .5)
    FINE = lambda s: dict(LinearDeflection=.04 if s.BoundBox.DiagonalLength < 400 else .15, AngularDeflection=.17, Relative=False)
    def mesh(s):
        a = MeshPart.meshFromShape(Shape=s, **FINE(s)).Topology; return np.array([(p.x, p.y, p.z) for p in a[0]], 'f4').reshape(-1, 3), np.array(a[1], 'i4').reshape(-1, 3)
    def faces(s, c, tol):
        """a part with several colours: one colour for each triangle"""
        L = [x[:3] for n, x in c for _ in range(n)]; v = []; t = []; cc = []; b = 0
        for fa, x in zip(s.Faces, L):
            p, q = fa.tessellate(tol)
            if q: v += [(a.x, a.y, a.z) for a in p]; t += [[i + b for i in r] for r in q]; b += len(p); cc += [x] * len(q)
        return np.array(v, 'f4'), np.array(t, 'i4'), np.array(cc, 'f4')
    SHAPE = {}
    for k in sorted({i['key'] for i in ITEMS}):
        s, f, n = source(k); SHAPE[k] = s; c = colour(k, f, n)
        if 'parts' not in DO: continue
        if isinstance(c[0], list): v, t, cc = faces(s, c, .1)
        else: v, t = mesh(s); cc = np.array([c[:3]], 'f4')
        np.savez(OUT + 'mesh/' + k.replace(':', '_').replace(' ', '_').replace(',', ''), v=v, t=t, c=cc)
    json.dump(ITEMS, open(OUT + 'items.json', 'w')); print('PARTS', len(ITEMS), 'places,', len(SHAPE), 'shapes', flush=True)
    # ---- the two sections: the half in front of a plane through the axis is taken away; `cap` = triangles of the cut, `edge` = outline of the cut
    CUT = dict(dec=((0, .02, 0), (0, -1, 0)), ra=((0, 0, 0), (-math.sin(math.radians(20)), -math.cos(math.radians(20)), 0)))      # point, normal toward the eye. RA: 20 deg beside the ears of the umbrella and the joint of the collar
    SKIP = ('wm_cables', 'usb', 'wx_tool')
    for name, (p, n) in CUT.items():
        if name not in DO: continue
        p, n = V(*p), V(*n); big = Part.makeBox(800, 800, 400, V(-400, -400, 0)); big.Placement = App.Placement(p, App.Rotation(V(0, 0, 1), n)); R = []; z = {}
        for i, it in enumerate(ITEMS):
            if it['se'] in SKIP or it['key'] in ('pcb01', 'gps', 'sma') or (name == 'ra' and (it['se'] in ('dec', 'elec') or (it['se'] == 'wm_saddle' and it['key'] != 'A09'))): continue      # out of the picture, and slow or impossible to cut there
            s = SHAPE[it['key']].copy(); s.Placement = App.Placement(App.Matrix(*[x for r in it['M'] for x in r], 0, 0, 0, 1)) * s.Placement
            if os.environ.get('LOUD'): print(it['label'], flush=True)
            for so in s.Solids or [s]:
                b = so.BoundBox; h = [(V(x, y, w) - p).dot(n) for x in (b.XMin, b.XMax) for y in (b.YMin, b.YMax) for w in (b.ZMin, b.ZMax)]
                if min(h) > -1e-6: continue
                e = []; q = so
                if max(h) > 1e-6:
                    try: q = so.cut(big); q = q if q.Solids else None
                    except Exception as x: print('CUT KO', it['label'], x); q = None
                    if q is None: continue
                    for fa in q.Faces:
                        if fa.Surface.TypeId == 'Part::GeomPlane' and abs(abs(fa.Surface.Axis.dot(n)) - 1) < 1e-6 and abs((fa.CenterOfMass - p).dot(n)) < 1e-4: e += [[(a.x, a.y, a.z) for a in w.discretize(Deflection=.02) + [w.discretize(Deflection=.02)[0]]] for w in fa.Wires]
                v, t = mesh(q); a = v[t].reshape(-1, 3) @ np.array([n.x, n.y, n.z], 'f4') - p.dot(n); cap = (np.abs(a.reshape(-1, 3)) < 2e-3).all(1); j = len(R); z[f'v{j}'], z[f't{j}'], z[f'p{j}'] = v, t, cap; R.append(dict(se=it['se'], key=it['key'], label=it['label'], role=it['role'], edge=e))
        np.savez(OUT + f'cut_{name}', **z); json.dump(dict(items=R, point=list(p), normal=list(n)), open(OUT + f'cut_{name}.json', 'w')); print('SECTION', name, len(R), 'solids', flush=True)
    # ---- antennas and mast: the STEP files of the folder antenna, simple shapes for the pictures, not designs
    A = os.environ.get('ANTENNA')
    if A and 'antenna' in DO:
        for f in ('antenna_el0', 'mast'):
            d = App.newDocument('a'); Import.insert(f'{A}/{f}.step', d.Name); R = []
            for o in d.Objects:
                if not o.TypeId.startswith('Part::') or not hasattr(o, 'Shape') or o.Shape.isNull(): continue
                s = Part.getShape(o, '', needSubElement=False, transform=True).copy(); s.Placement = o.getGlobalPlacement(); v, t = mesh(s); k = f'{f}_{len(R)}'; np.savez(OUT + 'mesh/' + k, v=v, t=t, c=np.array([[.7, .7, .7]], 'f4')); R.append(dict(key=k, label=o.Label))
            json.dump(R, open(OUT + f + '.json', 'w')); print(f, [r['label'] for r in R], flush=True); App.closeDocument(d.Name)
    print('END')
