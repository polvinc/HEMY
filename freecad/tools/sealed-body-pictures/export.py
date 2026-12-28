"""Step 1 of make.sh, in FreeCAD without a window: every part as a mesh for Blender, its place, and the parts cut by a plane for the two sections.
  OUT=<folder> [DO=parts,cuts] ../fc.sh export.py
The places come from ../sealed_body_assembly.py: the pictures show what the FreeCAD file shows. The mount v2.0 comes from ../monture.py, for the picture before-after."""
import os, sys, json, glob, traceback
def main():
    HERE = os.environ['HEMY_OUTILS']; sys.path.insert(0, HERE); sys.dont_write_bytecode = True; os.environ['SBADONE'] = '1'
    import FreeCAD as App, Part, MeshPart, numpy as np, sealed_body_assembly as sa, monture as m
    V = App.Vector; OUT = os.environ['OUT'].rstrip('/') + '/'; os.makedirs(OUT + 'mesh', exist_ok=True); App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading', True); DO = os.environ.get('DO', 'parts,cuts').split(',')
    S = m.se(); ITEMS = []
    def group(which, k, role, M=None):
        for kk, lab, L in S[k]['parts'] + S[k]['vis']:
            for x in L: ITEMS.append(dict(of=which, se=k, role=role, key=kk, label=lab, M=x if M is None else m.mul(M, x)))
        for kk, pl in S[k]['sub']: group(which, kk, role, pl if M is None else m.mul(M, pl))
    for _, ks, _, role in sa.LINES:
        for k in ks: group('new', k, role)
    for _, ks, _, role in m.HAUT['v20'][1]:
        for k in ks:
            if k not in ('cables', 'usb'): group('old', k, role)      # inside the box: not seen
    DOCS = {}
    def source(k):
        f, n = m.fichier(k)
        if f not in DOCS: DOCS[f] = App.openDocument(m.RACINE + f + '.FCStd', True)
        d = DOCS[f]; o = d.getObject(n) if n else next(o for o in d.Objects if o.TypeId == 'PartDesign::Body'); s = o.Shape.copy(); s.Placement = App.Placement(); return s
    def mesh(s):
        a = MeshPart.meshFromShape(Shape=s, LinearDeflection=.05, AngularDeflection=.2, Relative=False).Topology; return np.array([(p.x, p.y, p.z) for p in a[0]], 'f4').reshape(-1, 3), np.array(a[1], 'i4').reshape(-1, 3)
    placed = lambda i: (lambda s: (setattr(s, 'Placement', App.Placement(App.Matrix(*[x for r in i['M'] for x in r], 0, 0, 0, 1)) * s.Placement), s)[1])(SHAPE[i['key']].copy())
    SHAPE = {k: source(k) for k in sorted({i['key'] for i in ITEMS})}
    if 'parts' in DO:
        for k, s in SHAPE.items(): v, t = mesh(s); np.savez(OUT + 'mesh/' + k.replace(':', '_').replace(' ', '_').replace(',', ''), v=v, t=t)
        json.dump(ITEMS, open(OUT + 'items.json', 'w')); print('PARTS', len(ITEMS), 'places,', len(SHAPE), 'shapes', flush=True)
        # ---- outside sizes, measured on the solids: the box alone, then everything
        def size(L): B = [placed(i).optimalBoundingBox(False, False) for i in L]; return [round(f(getattr(b, a) for b in B), 2) for f, a in ((min, 'XMin'), (min, 'YMin'), (min, 'ZMin'), (max, 'XMax'), (max, 'YMax'), (max, 'ZMax'))]
        plates = lambda w: [i for i in ITEMS if i['of'] == w and i['key'] in (('A01', 'A02', 'A03', 'A04', 'A05', 'A06') if w == 'old' else ('SB-01', 'SB_A02', 'SB-03', 'SB-04', 'SB-05'))]
        R = {w: dict(box=size(plates(w)), all=size([i for i in ITEMS if i['of'] == w])) for w in ('old', 'new')}; json.dump(R, open(OUT + 'sizes.json', 'w')); print('SIZES', R, flush=True)
    # ---- the two sections: the half in front of the plane is taken away; `p` = triangles of the cut, `edge` = outline of the cut
    CUT = dict(dec=((0, .02, 0), (0, -1, 0), lambda i, b: b.XMin < 0 and i['key'] not in ('pcb01', 'gps', 'sma', 'wifi', 'vixen', 'SB-05', 'SB-11', 'SB Handle 96') and i['role'] != 'ground'),      # through the DEC axis
               rim=((24.52, 0, 0), (1, 0, 0), lambda i, b: i['key'] == 'SB-03' or (i['se'] == 'sb_door_p' and ('Screw' not in i['key'] or b.ZMin > 120))))      # through the axis of a door screw; of the screws, only the upper row
    if 'cuts' in DO:
        for name, (p, n, want) in CUT.items():
            p, n = V(*p), V(*n); big = Part.makeBox(800, 800, 400, V(-400, -400, 0)); big.Placement = App.Placement(p, App.Rotation(V(0, 0, 1), n)); R = []; z = {}
            for it in ITEMS:
                if it['of'] != 'new': continue
                s = placed(it)
                if not want(it, s.BoundBox): continue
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
    print('END')
if not os.environ.get('XPDONE'):
    os.environ['XPDONE'] = '1'
    try: main()
    except Exception: traceback.print_exc(file=sys.stdout)
