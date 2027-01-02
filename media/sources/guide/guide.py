"""Pictures of the digital assembly guide, in Blender without a window:
  Q=.5 SPP=24 Blender -b -P guide.py -- <base|mount> <steps.json> <out folder> [step ids]
Parts of the step in blue, screws in orange, what is already there in pale colours. New parts stand apart, on the side they come from.
"flat" in a view: the electronics box lies on its back, as on a table; az and el are then given in the axes of the box.
Writes <id>~.png and <id>.json (points of the number bubbles in pixels); label.py adds the bubbles."""
import bpy, sys, os, json, re, math, time
import numpy as np
from mathutils import Matrix, Vector as V
A = sys.argv[sys.argv.index('--') + 1:]; KIND, STEPS, OUT = A[0], json.load(open(A[1])), A[2].rstrip('/') + '/'; ONLY = set(A[3:]); os.makedirs(OUT, exist_ok=True)
G = os.path.dirname(os.path.abspath(__file__)) + '/'; Q = float(os.environ.get('Q', 1)); U = .01; WW, HH = 1500, 1050
MESH = os.environ.get('MESH') or (G + 'base.npz' if KIND == 'base' else 'HEMY_WORK/weather/box/v21/int-work/pics/mount.npz')
z = np.load(MESH); P, T_, K, N, C = (z[k] for k in 'PTKNC')
lin = lambda c: tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c[:3])
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = int(WW * Q), int(HH * Q); r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'
c = sc.cycles; c.samples = int(os.environ.get('SPP', 48)); c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 5; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.transparent_max_bounces = 24
try: p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL'; p.get_devices(); [setattr(d, 'use', True) for d in p.devices]; c.device = 'GPU'
except Exception as x: print('no GPU', x)
sc.view_settings.view_transform = 'Khronos PBR Neutral'
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.93, .96, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .85
_m = {}
def mat(name, col, rough=.45, metal=0., alpha=1.):
    if name in _m: return _m[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*lin(col), 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; b.inputs['Alpha'].default_value = alpha; _m[name] = m; return m
BLUE, ORANGE = mat('new part', (.10, .47, .86), .38), mat('new screw', (.96, .55, .06), .38)
SCREW = re.compile(r'crew|asher|\bNut|nut M|^S\d\d|pring|pacer|M\dx\d|O-ring|ushion', 0)
def is_screw(n): return bool(SCREW.search(n)) and not re.search(r'PL-P|cork|Azimuth screw|Barrel nut|Threaded rod|Vent|Wi-Fi antenna|bracket|clamp', n) or bool(re.match(r'(SB )?(Screw|Washer|Nut|Set screw)|S\d\d ', n))
def pale(n, col):
    """what is already there: its own colour, much lighter"""
    k = next((v for q, v in (('SB-04', (.80, .22, .24)), ('SB-28', (.80, .22, .24)), ('SB-0[1235]', (.60, .63, .67)), ('SB-1[01]', (.60, .63, .67)), (r'17HM|17HS|otor NEMA', (.36, .37, .39)), ('elt', (.20, .20, .21)), (r'V-ring|O-ring', (.24, .24, .26)), (r'SB-|HM-|PW-02|PL-P', (.88, .84, .74)), (r'PL-B', (.55, .60, .66)), (r'Wire|wires|Cable|Lead|cable|Ribbon', None), (r'oard|module', None)) if re.search(q, n)), (.70, .72, .74))
    if k is None: k = tuple(col) if col[0] >= 0 else (.75, .75, .76); mix = .25
    else: mix = .22
    k = tuple(x + (.93 - x) * mix for x in k); return k
# ---- one object for each solid
k0 = np.searchsorted(K, np.arange(len(N) + 1)); OBJ = {}
def build(i):
    t = T_[k0[i]:k0[i + 1]]
    if not len(t): return None
    q, inv = np.unique(t, return_inverse=True); me = bpy.data.meshes.new(str(N[i])); n = len(t); me.vertices.add(len(q)); me.vertices.foreach_set('co', (P[q] * U).astype('f4').ravel()); me.loops.add(3 * n); me.loops.foreach_set('vertex_index', inv.astype('i4').ravel()); me.polygons.add(n); me.polygons.foreach_set('loop_start', np.arange(0, 3 * n, 3, dtype='i4'))
    me.update(calc_edges=True); me.validate(); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); me.set_sharp_from_angle(angle=math.radians(28)); o = bpy.data.objects.new(str(N[i]), me); sc.collection.objects.link(o); l, g, s = str(N[i]).rsplit('|', 2); a = P[q]
    col = tuple(float(v) for v in C[i]); k = pale(l, col); me.materials.append(mat('p%.2f %.2f %.2f' % k, k)); o['lo'] = a.min(0).tolist(); o['hi'] = a.max(0).tolist(); return o
for i, n in enumerate(N):
    l, g, s = str(n).rsplit('|', 2); base = re.sub(r' @\d+$', '', l); o = build(i)
    if o: OBJ.setdefault(base, []).append((int(s), o))
print('parts', len(OBJ), flush=True)
def find(name, only=None):
    L = OBJ.get(name)
    if L is None:
        c_ = [k for k in OBJ if k.startswith(name)]; L = [x for k in c_ for x in OBJ[k]]
        if not L: print('MISSING', name); return []
    if only is None: return [o for _, o in L]
    return [o for s, o in L if s in only]
def light(d, size, power, at, col=(1, 1, 1)):
    l = bpy.data.lights.new('l', 'AREA'); l.energy = power; l.color = col; l.shape = 'DISK'; l.size = size * U; o = bpy.data.objects.new('l', l); sc.collection.objects.link(o); o.location = (V(at) + V(d)) * U; o.rotation_euler = (V(at) * U - o.location).to_track_quat('-Z', 'Y').to_euler(); return o
def arrow(a, b, m):
    """thin line from the new place to the final one, with a head"""
    a, b = V(a) * U, V(b) * U; d = b - a; L = d.length
    if L < .02: return []
    out = []; q = d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
    for r0, r1, z0, z1 in ((.0065, .0065, 0, L - .06), (.03, 0., L - .07, L)):
        me = bpy.data.meshes.new('arrow'); import bmesh; bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=r0, radius2=r1, depth=max(z1 - z0, .001)); bm.to_mesh(me); bm.free(); me.materials.append(m); o = bpy.data.objects.new('arrow', me); sc.collection.objects.link(o); o.matrix_world = Matrix.Translation(a) @ q @ Matrix.Translation((0, 0, (z0 + z1) / 2)); out.append(o)
    return out
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.sensor_width = 36; cam.data.lens = 90; cam.data.clip_end = 1000; cam.data.clip_start = .05
RED_LINE = mat('arrow', (.13, .14, .16), .6)
KEY = lambda n: (re.match(r'PL-[A-Z]\d+|C06 (RA|DEC) reducer', n) or [n])[0]
NR = lambda it: it.get('item') or KEY(it['name'])
groups, main, state = {}, 'base' if KIND == 'base' else 'mount', []
temp = []
for st in STEPS['steps']:
    g = st.get('group') or main; have = groups.setdefault(g, [])
    if st.get('join'): J = [st['join']] if isinstance(st['join'], str) else st['join']; joined = [o for j in J for o in groups.pop(j, [])]
    else: joined = []
    new, seen_ = [], {}
    for it in st.get('new', []):
        L = [o for o in find(it['name'], it.get('only')) if o not in have or it.get('again')]; k_ = NR(it); nr = seen_.setdefault(k_, len(seen_) + 1); same = next((q for q in new if q[2] == nr and (q[0].get('from') or None) == (it.get('from') or None)), None)
        if same: same[1].extend(o for o in L if o not in same[1])        # the same screw several times: one number
        else: new.append((it, L, nr))
    before = list(have); have += [o for o in joined if o not in have] + [o for _, L, _n in new for o in L if o not in have]
    if ONLY and str(st['id']) not in ONLY: continue
    for o in temp: bpy.data.objects.remove(o, do_unlink=True)
    temp = []
    for L in OBJ.values():
        for _, o in L: o.hide_render = True; o.location = (0, 0, 0); o.material_slots[0].link = 'DATA'
    f = V(st.get('from') or (0, 0, 1)); f = f.normalized() if f.length else V((0, 0, 1))
    hide = [re.compile('^' + re.escape(h)) for h in st.get('hide', [])]; ghost = []
    for o in before:
        o.hide_render = any(h.match(o.name) for h in hide)
    box = lambda L: (np.min([o['lo'] for o in L], 0), np.max([o['hi'] for o in L], 0))
    allnew = [o for _, L, _n in new for o in L] + joined
    vis = [o for o in before if not o.hide_render] + allnew
    if not vis: print('EMPTY', st['id']); continue
    lo, hi = box(vis); size = float(np.linalg.norm(hi - lo)); pts = []; marks = []
    nlo, nhi = box(allnew) if allnew else (lo, hi); nsize = float(np.linalg.norm(nhi - nlo))
    def place(L, d, bub, screw, colour):
        m = ORANGE if screw else BLUE
        for o in L:
            o.hide_render = False; o.location = d * U
            if colour: o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = m
        l_, h_ = box(L); return l_, h_
    stand = float(st.get('apart', 0)) or min(max(22., .33 * min(size, 2.5 * nsize)), 75.); order = 0
    if joined:
        l_, h_ = place(joined, f * stand, None, False, False); mid = (V(l_.tolist()) + V(h_.tolist())) / 2; pts += [V(x) + f * stand for x in (l_.tolist(), h_.tolist())]; marks.append((0, mid + f * stand)); 
    if not before and not joined: stand = 6. if len(new) > 1 else 0.
    # an exploded view: along the way of assembly, each part stands beyond those that it would cross
    plan = []
    for it, L, nr in new:
        if not L: continue
        d = V(it.get('from') or f); d = d.normalized() if d.length else V((0, 0, 1)); l_, h_ = box(L); cs = [V((x, y, z_)) for x in (l_[0], h_[0]) for y in (l_[1], h_[1]) for z_ in (l_[2], h_[2])]; t_ = [q.dot(d) for q in cs]
        plan.append(dict(nr=nr, it=it, L=L, d=d, t=(min(t_), max(t_)), lo=l_, hi=h_, sw=is_screw(it['name'])))
    plan.sort(key=lambda q: q['it'].get('order', (q['t'][0] + q['t'][1]) / 2 if not q['sw'] else q['t'][1] + 1.)); put_ = []
    for q in plan:
        s_ = 0. if (st.get('apart') == 0 or q['it'].get('apart') == 0) else float(q['it'].get('apart', 0)) or stand
        if s_ and 'apart' not in q['it']:
            for w_ in put_:
                if q['d'].dot(w_['d']) < .95: continue
                e1 = q['d'].orthogonal().normalized(); e2 = q['d'].cross(e1); hit = True
                for ax in (e1, e2):
                    A1 = [V((x, y, z_)).dot(ax) for x in (q['lo'][0], q['hi'][0]) for y in (q['lo'][1], q['hi'][1]) for z_ in (q['lo'][2], q['hi'][2])]; B1 = [V((x, y, z_)).dot(ax) for x in (w_['lo'][0], w_['hi'][0]) for y in (w_['lo'][1], w_['hi'][1]) for z_ in (w_['lo'][2], w_['hi'][2])]
                    if min(A1) >= max(B1) or min(B1) >= max(A1): hit = False
                if hit: s_ = max(s_, w_['t'][1] + w_['s'] + min(10., .05 * min(size, 2.2 * nsize) + 2.5) - q['t'][0])
        q['s'] = s_; put_.append(q); m = ORANGE if q['sw'] else BLUE
        for o in q['L']: o.hide_render = False; o.location = q['d'] * s_ * U; o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = m
        pts += [V(x.tolist()) + q['d'] * s_ for x in (q['lo'], q['hi'])] + ([V(x.tolist()) for x in (q['lo'], q['hi'])] if before else [])
        if s_ > 8 and (before or joined):
            cen = [(V(o['lo']) + V(o['hi'])) / 2 for o in q['L']]; far = [(V(o['hi']) - V(o['lo'])).dot(V([abs(x) for x in q['d']])) / 2 for o in q['L']]
            if q is plan[0] or q['sw'] or not any(w_['d'].dot(q['d']) > .95 for w_ in put_[:-1]):
                for c_, h2 in list(zip(cen, far))[:6]: temp += arrow(c_ + q['d'] * (s_ - h2), c_ + q['d'] * h2 * .5, RED_LINE)
    # frame: the new parts with some room, and enough of what is there to know where one is
    ctr = lambda a, b: (np.array(a) + np.array(b)) / 2
    p0 = np.array([list(q) for q in pts]) if pts else np.array([lo, hi]); a, b = p0.min(0), p0.max(0); ce = ctr(a, b); half = max(float(np.linalg.norm(b - a)) / 2 * 1.12 + 6, .30 * size, 26.); ca = ctr(lo, hi); t = min(1., half / (size / 2 + 1e-6)); ce = ce * (1 - .5 * t) + ca * .5 * t; half = min(half, size / 2 * 1.18 + stand * .6)
    az, el = math.radians(st['view']['az']), math.radians(st['view']['el']); FL = Matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0))) if st['view'].get('flat') else Matrix.Identity(3); e0 = V((math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el))); e = FL @ e0; zoom = float(st['view'].get('zoom', 1))
    dist = half / zoom / (18 / 90 * HH / WW) ; at = V(ce.tolist())
    if st['view'].get('at'): at = V(st['view']['at'])
    cam.location = (at + e * dist) * U; cam.rotation_euler = (FL @ e0.to_track_quat('Z', 'Y').to_matrix()).to_euler()
    # tighter: what must be in the picture fills 80 % of it
    from bpy_extras.object_utils import world_to_camera_view as w2c
    cor = lambda a, b: [(x, y, z_) for x in (a[0], b[0]) for y in (a[1], b[1]) for z_ in (a[2], b[2])]
    must = [tuple(V(q_) + q['d'] * k_ * q['s']) for q in plan for q_ in cor(q['lo'], q['hi']) for k_ in ((0, 1) if before else (1,))] + ([tuple(V(q_) + f * stand) for q_ in cor(*box(joined))] if joined else [])
    if half > .42 * size or not must: must += cor(lo, hi)
    for _ in range(4):
        if 'at' in st['view']: break
        bpy.context.view_layer.update(); X_ = np.array([list(w2c(sc, cam, V(q_) * U))[:2] for q_ in must]); a_, b_ = X_.min(0), X_.max(0); m_ = (a_ + b_) / 2; ext = max((b_ - a_)[0] / .80, (b_ - a_)[1] / .80)
        rgt = cam.matrix_world.to_quaternion() @ V((1, 0, 0)); up_ = cam.matrix_world.to_quaternion() @ V((0, 1, 0)); W_ = dist * 36 / 90; at = at + rgt * float((m_[0] - .5) * W_) + up_ * float((m_[1] - .5) * W_ * HH / WW); dist = max(dist * max(ext, .3), 60 * 90 / 36) / (zoom if _ == 3 else 1); half = dist * zoom * (18 / 90 * HH / WW); cam.location = (at + e * dist) * U
    side = FL @ V((-math.sin(az), math.cos(az), 0)); k = half / 100
    for d_, s__, p_ in ((e * 260 + side * 260 + FL @ V((0, 0, 300)), 220, 150), (e * 200 - side * 420 + FL @ V((0, 0, 60)), 300, 55), (-e * 260 + side * 80 + FL @ V((0, 0, 380)), 260, 110)):
        temp.append(light(d_ * k, s__ * k, p_ * k * k, at))
    bpy.context.view_layer.update(); px = lambda q: [round(v, 1) for v in ((lambda s: (s.x * WW, (1 - s.y) * HH))(w2c(sc, cam, V(q) * U)))]
    dg = bpy.context.evaluated_depsgraph_get(); eye = cam.location.copy(); rng = np.random.default_rng(1); shown = {o.name for L in OBJ.values() for _, o in L if not o.hide_render}
    for L_ in OBJ.values():
        for _, o in L_: o.hide_viewport = o.hide_render
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
    for q in plan:
        best = None; names = {o.name for o in q['L']}
        for o in q['L']:
            me = o.data; ids = rng.choice(len(me.polygons), min(140, len(me.polygons)), replace=False)
            for i in ids:
                p_ = o.matrix_world @ me.polygons[int(i)].center; v_ = p_ - eye; hit = sc.ray_cast(dg, eye, v_.normalized(), distance=v_.length + .02)
                if not hit[0] or hit[4].name not in names or (hit[1] - p_).length > .02: continue
                x_ = px(p_ / U); 
                if not (30 < x_[0] < WW - 30 and 30 < x_[1] < HH - 30): continue
                sc_ = math.hypot(x_[0] - WW / 2, x_[1] - HH / 2) + (0 if not marks else min(250, min(math.hypot(x_[0] - m_[2][0], x_[1] - m_[2][1]) for m_ in marks if len(m_) > 2) if any(len(m_) > 2 for m_ in marks) else 0) * 1.5)
                if best is None or sc_ > best[0]: best = (sc_, x_)
        if best is None: print('HIDDEN', st['id'], q['it']['name'], flush=True); best = (0, px((V(q['lo'].tolist()) + V(q['hi'].tolist())) / 2 + q['d'] * q['s']))
        marks.append((q['nr'], None, best[1], q['sw'], len(q['L'])))
    one = {}
    for m_ in marks:
        if m_[0] and m_[0] in one: continue
        one[m_[0] or 'j'] = m_
    marks = list(one.values())
    json.dump(dict(id=st['id'], marks=[dict(nr=m_[0], at=m_[2] if len(m_) > 2 else px(m_[1]), screw=bool(len(m_) > 3 and m_[3]), solids=m_[4] if len(m_) > 4 else 0) for m_ in marks], middle=px(at)), open(OUT + f"{st['id']}.json", 'w')) if True else json.dump(dict(id=st['id'], marks=[dict(nr=m_[0], at=px(m_[1]), qty=(st['new'][m_[0] - 1].get('qty') if m_[0] else None), screw=bool(m_[0] and is_screw(st['new'][m_[0] - 1]['name'])), size=m_[2] if len(m_) > 2 else 0) for m_ in marks], middle=px(at)), open(OUT + f"{st['id']}.json", 'w'))
    r.filepath = OUT + f"{st['id']}~.png"; t0 = time.time(); bpy.ops.render.render(write_still=True); print('PICTURE', st['id'], f'{time.time() - t0:.1f}s', flush=True)
