"""meshes and colours for the pictures, from "HEMY v2.1 on the Polar Base - NOT BUILT.FCStd", latitude 48, azimuth 0, RA and DEC at home. Run with FreeCAD, three minutes, or about one with four runs at the same time and the last line:
OUT=HEMY_WORK/mesh freecad/tools/fc.sh media/sources/pictures/mesh_from_freecad.py
CLEAR=1: with the clear doors SB-31 in place of the doors SB-05. LOT=0/4 OUT=... , LOT=1/4 ... : base-0.npz, mount-0.npz ... ; then  python3 mesh_from_freecad.py JOIN HEMY_WORK/mesh
base.npz: axes of the base (X east, Y north, Z up, 0 = top of the tripod). mount.npz: axes of the mount (Z = RA axis, 0 = flange, X = DEC axis).
A name is "label|number of the part|number of the solid"; a cable also has " @number" after its label.
pose.json: where the mount stands on the base at 48 deg, and for each part of the mount the axis it turns with: fix, RA or DEC."""
import os, re, sys, json, glob, time, traceback
if 'JOIN' in sys.argv:
    import numpy as np; D = sys.argv[-1] + '/'
    for k in ('base', 'mount'):
        F = sorted(glob.glob(D + k + '-[0-9].npz')); Z = [np.load(f) for f in F]; n = np.cumsum([0] + [len(z['P']) for z in Z]); m = np.cumsum([0] + [len(z['N']) for z in Z])
        if not Z: continue
        J = dict(P=np.concatenate([z['P'] for z in Z]), T=np.concatenate([z['T'] + a for z, a in zip(Z, n)]), K=np.concatenate([z['K'] + a for z, a in zip(Z, m)]), N=np.concatenate([z['N'] for z in Z]), C=np.concatenate([z['C'] for z in Z])); np.savez(D + k + '.npz', **J); print('OK', k, len(F), 'files', len(J['N']), 'solids')
elif not os.environ.get('MESHDONE'):
    os.environ['MESHDONE'] = '1'; sys.dont_write_bytecode = True; sys.path.insert(0, os.environ['HEMY_OUTILS'])
    try:
        import numpy as np, FreeCAD as App, Part, MeshPart, monture as m
        R = m.RACINE; CJ = R + 'tools/json/couleurs/'; KEYS = {os.path.basename(f)[:-5].split('__')[-1] + '.FCStd': json.load(open(f)) for f in glob.glob(CJ + '*.json')}
        App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading', True); d = App.openDocument(R + 'HEMY v2.1 on the Polar Base - NOT BUILT.FCStd', True); asm = d.getObject('Assemblage'); L = []
        if os.environ.get('CLEAR'): [setattr(d.getObject('SE_v_' + k), 'Visibility', k == 'clear') for k in ('door_p', 'door_m', 'clear')]      # the option SB-31 in place of the doors SB-05, for clear_doors.py
        def flat(c):
            if c is None: return None
            if isinstance(c[0], list): return [q[1] if isinstance(q[0], int) else q for q in c]
            if isinstance(c[1], list): return [q[1] for q in c[1]]
            return c
        def walk(o, path, top):
            t = o.getLinkedObject(True)
            if o.TypeId == 'Assembly::AssemblyLink' or t.TypeId == 'App::Part':
                for c in (o if o.TypeId == 'Assembly::AssemblyLink' else t).Group:
                    if hasattr(c, 'Placement') and c.TypeId != 'App::Origin' and (c.Visibility or t.TypeId == 'App::Part'): walk(c, path + c.Name + '.', top)
            elif not o.getLinkedObject(False).TypeId.startswith('App::DocumentObjectGroup'): L.append((o.Label, os.path.basename(t.Document.FileName), t.Name, Part.getShape(asm, path, needSubElement=False), top))
        for path, o in m.liens(asm):
            if o.Visibility: walk(o, path, o.Label)
        M = np.array([*[x for l in m.pose27(48, 0)['mount'] for x in l], 0, 0, 0, 1], float).reshape(4, 4); miss = set()
        print(len(L), 'parts', flush=True)
        WIRES = {c['label']: c['wires'] for c in json.load(open(R + 'tools/json/cables-v2.1.json', encoding='utf-8'))}
        def colour(c, j): return [-1, -1, -1] if c is None else (c[j] if j < len(c) else c[-1])[:3] if isinstance(c[0], list) else c[:3]
        def tube(w, k=12):
            b = Part.BSplineCurve(); b.interpolate([App.Vector(*x) for x in w['points']]); q = np.array([tuple(x) for x in b.discretize(Number=max(8, int(b.length() / 1.2)))]); d = np.gradient(q, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]
            u = np.cross(d[0], [1, 0, 0] if abs(d[0][0]) < .8 else [0, 1, 0]); o = []; g = np.arange(k) * 2 * np.pi / k
            for x, y in zip(q, d): u = u - y * (u @ y); u /= np.linalg.norm(u); o.append(x + w['d'] / 2 * (np.cos(g)[:, None] * u + np.sin(g)[:, None] * np.cross(y, u)))
            m_ = len(q); I = np.arange(m_ - 1)[:, None] * k; e = np.arange(k); e1 = (e + 1) % k; t = [np.stack([I + e, I + e1, I + k + e1], -1).reshape(-1, 3), np.stack([I + e, I + k + e1, I + k + e], -1).reshape(-1, 3)]
            z = m_ * k; return np.concatenate([*o, q[[0]], q[[-1]]]), np.concatenate([*t, np.stack([e1, e, e * 0 + z], -1), np.stack([z - k + e, z - k + e1, e * 0 + z + 1], -1)]).astype('i4')
        LOT = [int(x) for x in os.environ.get('LOT', '0/1').split('/')]
        def go(sel, out, inv=None):
            out = out if LOT[1] == 1 else out.replace('.npz', f'-{LOT[0]}.npz')
            P, T, K, N, C, n = [], [], [], [], [], 0
            for i, (l, f, k, s, top) in enumerate(L):
                if not sel(top) or i % LOT[1] != LOT[0]: continue
                c = flat(KEYS.get(f, {}).get(k)); cab = bool(re.search(r'[Cc]able |[Ww]ires|[Ll]ead ', l)) and not re.search(r'^C16|tube|tie|clamp', l)
                if c is None: miss.add(l)
                t0 = time.time()
                for j, q in enumerate(s.Solids):
                    if cab and inv is None: v, t = MeshPart.meshFromShape(Shape=q, LinearDeflection=.4, AngularDeflection=1., Relative=False).Topology      # the leads of the base: minutes with tessellate()
                    elif j < len(WIRES.get(l, ())):      # a wire of the mount: a tube round its line, in the axes of the mount already
                        v, t = tube(WIRES[l][j]); P.append(v.astype('f4')); T.append(t + n); K.append(np.full(len(t), len(N))); N.append(f'{l} @{j}|{i}|{j}'); n += len(v); C.append(colour(c, j)); continue
                    else: v, t = q.tessellate(.05)
                    if not t: continue
                    v = np.array([tuple(x) for x in v]); v = v @ inv[:3, :3].T + inv[:3, 3] if inv is not None else v
                    P.append(v.astype('f4')); T.append(np.array(t, 'i4') + n); K.append(np.full(len(t), len(N))); N.append(f"{l}{f' @{j}' if cab else ''}|{i}|{j}"); n += len(v)
                    C.append(colour(c, j))
                if time.time() - t0 > 2: print(f'{time.time() - t0:.0f} s for', l, len(s.Solids), 'solids', flush=True)
            os.makedirs(os.environ['OUT'], exist_ok=True); np.savez(os.environ['OUT'] + '/' + out, P=np.concatenate(P), T=np.concatenate(T), K=np.concatenate(K), N=np.array(N), C=np.array(C, 'f4')); print('OK', out, len(N), 'solids', n, 'points', flush=True)
        base = lambda t: not t.startswith(('v2.1', 'Homing', 'RA motor', 'Cables -')); print('groups', sorted({q[4] for q in L}))
        side = lambda t: 'fix' if re.search('foot|output flange|housing of the inlets|Cables - fixed|RA flag', t) else 'DEC' if re.search('saddle|clamps, knobs|DEC flag|Vixen', t) else 'RA'
        os.makedirs(os.environ['OUT'], exist_ok=True); json.dump(dict(mount=M.tolist(), moves={f'{q[0]}|{i}': side(q[4]) for i, q in enumerate(L) if not base(q[4])}), open(os.environ['OUT'] + '/pose.json', 'w'))
        w = os.environ.get('ONLY', 'base mount')
        if 'base' in w: go(base, 'base.npz')
        if 'mount' in w: go(lambda t: not base(t), 'mount.npz', np.linalg.inv(M)); print('no colour:', sorted(miss)[:40])
    except Exception: traceback.print_exc()
