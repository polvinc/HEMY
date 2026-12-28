"""Step 2 of make.sh, in Blender without a window: one scene = one picture without labels, and a small .json with the points of the labels in pixels.
  OUT=<folder> [Q=.5 (size)] [SPP=64] Blender -b -P scenes.py -- satellites two-uses exploded hood-off dec-joint ra-joint
1 unit of Blender = 100 mm. Axes of the mount: RA = Z, DEC = X at z = 70, saddle at -X. The mount is drawn at home; look() and turn() move it."""
import bpy, json, math, os, re, sys
import numpy as np
from mathutils import Matrix, Vector as V
OUT = os.environ['OUT'].rstrip('/') + '/'; Q = float(os.environ.get('Q', 1)); U = .01; ITEMS = json.load(open(OUT + 'items.json'))
lin = lambda c: tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c[:3])
hexa = lambda h: tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
M4 = lambda r: Matrix([list(r[0]), list(r[1]), list(r[2]), [0, 0, 0, 1]])
# ---- materials
_m = {}
def mat(name, col=(.5, .5, .5), metal=0., rough=.5, coat=0., emit=0.):
    if name in _m: return _m[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; c = (*lin(col), 1); b.inputs['Base Color'].default_value = c; b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough; b.inputs['Coat Weight'].default_value = coat
    if emit: b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = emit
    m.diffuse_color = c; _m[name] = m; return m
STEEL = ('steel', (.78, .79, .80), 1., .28); BLACK = ('black', (.10, .10, .11), 0., .45); RUBBER = ('rubber', (.07, .07, .08), 0., .6); ANOD = ('black anodised', (.16, .165, .18), .55, .42); TITAN = ('grey anodised', (.60, .60, .60), .9, .42); RED = ('red anodised', (.78, .10, .13), .75, .38)
WHITE = ('white ASA', (.925, .925, .905), 0., .5); ALU = ('aluminium', (.86, .87, .88), 1., .34); GALVA = ('galvanised', (.70, .72, .74), .85, .5); BRASS = ('brass', (.88, .68, .32), 1., .3); FOAM = ('foam', (.22, .22, .24), 0., .8)
def real(i):
    """the colours of the mount as it was built: grey frames, black plates and saddle, red clamps and foot"""
    k, l = i['key'], i['label']
    if k.startswith('WX-'): return WHITE
    if k.startswith('WX'): return FOAM if 'foam' in k else BRASS if 'Insert' in k else RUBBER if re.search('V-ring|O-ring', k) else BLACK if 'Knob' in k else STEEL
    if k in ('A01', 'A02'): return TITAN
    if k in ('A10', 'A11'): return RED
    if k in ('A03', 'A04', 'A05', 'A06', 'A09', 'C10', 'cube_m3', 'vixen', 'B02', 'B03'): return ANOD
    if k in ('poignee', 'wifi', 'molette'): return BLACK
    if k == 'sma': return BRASS
    return STEEL
def grey(i):
    """the mount in one grey, the kit in its own white"""
    k = i['key']
    if k.startswith('WX'): return real(i)
    if re.match(r's\d|poignee|wifi|sma|c22', k): return ('dark grey', (.38, .40, .43), .2, .45)
    if k.startswith('red'): return ('light grey', (.68, .70, .72), .3, .4)
    return ('mount grey', (.58, .60, .63), .1, .5)
# ---- meshes
_me = {}
def build(name, v, t, mats, idx=None, smooth=30):
    me = bpy.data.meshes.new(name); n = len(t); me.vertices.add(len(v)); me.vertices.foreach_set('co', np.asarray(v, 'f4').ravel()); me.loops.add(3 * n); me.loops.foreach_set('vertex_index', np.asarray(t, 'i4').ravel()); me.polygons.add(n); me.polygons.foreach_set('loop_start', np.arange(0, 3 * n, 3, dtype='i4'))
    for m in mats: me.materials.append(m)
    if idx is not None: me.polygons.foreach_set('material_index', np.asarray(idx, 'i4'))
    me.update(calc_edges=True); me.validate(); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); me.set_sharp_from_angle(angle=math.radians(smooth)); return me
def mesh(key, spec):
    k = (key, spec[0])
    if k not in _me: d = np.load(OUT + 'mesh/' + key.replace(':', '_').replace(' ', '_').replace(',', '') + '.npz'); _me[k] = build(key, d['v'], d['t'], [mat(*spec)])
    return _me[k]
def empty(name, parent=None, m=None):
    o = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(o); o.parent = parent
    if m is not None: o.matrix_basis = m
    return o
def put(me, parent, m=None, name=None):
    o = bpy.data.objects.new(name or me.name, me); bpy.context.scene.collection.objects.link(o); o.parent = parent
    if m is not None: o.matrix_basis = m
    return o
R = lambda deg, ax, p=(0, 0, 0): Matrix.Translation(p) @ Matrix.Rotation(math.radians(deg), 4, V(ax)) @ Matrix.Translation(-V(p))
T = lambda *d: Matrix.Translation(d)
HIDDEN = ('elec', 'usb', 'wm_cables', 'ra', 'ra_motor', 'brake')      # inside the box
def mount(parent, paint, ra=0, dec=0, without='$^', move=lambda i: None, inside=False):
    """the mount with its kit. ra, dec = angles from home. move(item) = displacement in mm for an exploded view, None = not moved"""
    A = R(ra, (0, 0, 1)); D = A @ R(dec, (1, 0, 0), (0, 0, 70)); P = dict(ground=Matrix(), RA=A, DEC=D); L = []
    for i in ITEMS:
        if i['se'] == 'wx_tool' and not move(i): continue
        if i['se'] in HIDDEN and not inside and not re.match('B02|wifi|sma|poignee', i['key']) and not i['label'].startswith('S11'): continue
        if re.search(without, i['se'] + '/' + i['label']): continue
        d = move(i); o = put(mesh(i['key'], paint(i)), parent, P[i['role']] @ (T(*d) if d else Matrix()) @ M4(i['M']), i['label']); o['se'] = i['se']; o['key'] = i['key']; L.append(o)
    return L
def primitive(kind, *a, spec=ALU, parent=None, m=None):
    """box (x0,y0,z0,x1,y1,z1) or rod (from, to, radius[, radius 2]) with a small rounding, in mm"""
    import bmesh
    bm = bmesh.new()
    if kind == 'box': x0, y0, z0, x1, y1, z1 = a[0]; bmesh.ops.create_cube(bm, size=1); bmesh.ops.transform(bm, matrix=T((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) @ Matrix.Diagonal((x1 - x0, y1 - y0, z1 - z0, 1)), verts=bm.verts)
    else: p, q, r = V(a[0]), V(a[1]), a[2]; r2 = a[3] if len(a) > 3 else r; bmesh.ops.create_cone(bm, cap_ends=True, segments=96, radius1=r, radius2=r2, depth=(q - p).length); bmesh.ops.transform(bm, matrix=T(*((p + q) / 2)) @ (q - p).to_track_quat('Z', 'Y').to_matrix().to_4x4(), verts=bm.verts)
    me = bpy.data.meshes.new(kind); bm.to_mesh(me); bm.free(); me.materials.append(mat(*spec)); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); me.set_sharp_from_angle(angle=math.radians(30)); o = put(me, parent, m); b = o.modifiers.new('b', 'BEVEL'); b.width = min(1.2, .12 * min(o.dimensions)); b.segments = 3; b.limit_method = 'ANGLE'; b.harden_normals = True; return o
def wire(P, d, spec, parent, closed=False):
    """a cable: smooth curve through the points, in mm"""
    c = bpy.data.curves.new('wire', 'CURVE'); c.dimensions = '3D'; s = c.splines.new('NURBS'); s.points.add(len(P) - 1)
    for q, p in zip(s.points, P): q.co = (*p, 1)
    s.use_endpoint_u = True; s.order_u = 4; s.resolution_u = 12; c.bevel_depth = d / 2; c.bevel_resolution = 4; c.use_fill_caps = True; c.materials.append(mat(*spec)); return put(c, parent)
# ---- studio
def studio(w, h, back=('#F7F9FB', '#D3DDE6'), spp=192, ortho=False, sky=.75, exposure=0.):
    bpy.ops.wm.read_factory_settings(use_empty=True); _m.clear(); _me.clear(); sc = bpy.context.scene; r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = int(w * Q), int(h * Q); r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.image_settings.color_depth = '8'
    c = sc.cycles; c.samples = int(os.environ.get('SPP', spp)); c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 8; c.use_adaptive_sampling = True; c.adaptive_threshold = .01
    p = bpy.context.preferences.addons['cycles'].preferences
    try: p.compute_device_type = 'METAL'; p.get_devices(); [setattr(d, 'use', True) for d in p.devices]; c.device = 'GPU'
    except Exception as x: print('no GPU', x)
    sc.view_settings.view_transform = 'Khronos PBR Neutral'; sc.view_settings.exposure = exposure
    wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True; nt = wd.node_tree; bg = nt.nodes['Background']; tex = nt.nodes.new('ShaderNodeTexEnvironment'); tex.image = bpy.data.images.load(bpy.utils.resource_path('LOCAL') + '/datafiles/studiolights/world/interior.exr' if os.path.exists(bpy.utils.resource_path('LOCAL') + '/datafiles/studiolights/world/interior.exr') else bpy.utils.resource_path('LOCAL') + '/datafiles/studiolights/world/studio.exr')
    mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.inputs['Factor'].default_value = .55; mix.inputs['B'].default_value = (.88, .93, 1., 1); hs = nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = .15; nt.links.new(tex.outputs[0], hs.inputs['Color']); nt.links.new(hs.outputs[0], mix.inputs['A']); nt.links.new(mix.outputs['Result'], bg.inputs[0]); bg.inputs[1].default_value = sky
    sc['back'] = json.dumps(back); return empty('ROOT', None, Matrix.Scale(U, 4))
def light(kind, d, size, power, col=(1, 1, 1), at=(0, 0, 0)):
    """d = where it comes from, in mm from `at`"""
    l = bpy.data.lights.new('l', kind); l.energy = power; l.color = col
    if kind == 'SUN': l.angle = size
    else: l.shape = 'DISK'; l.size = size * U
    o = bpy.data.objects.new('l', l); bpy.context.scene.collection.objects.link(o); at = V(at) * U; o.location = at + V(d) * U; o.rotation_euler = (at - o.location).to_track_quat('-Z', 'Y').to_euler(); return o
def camera(at, az, el, dist, lens=60, ortho=None, shift=(0, 0)):
    """az = direction of the eye round Z (0 = +X, 90 = +Y), el = height, in degrees; at and dist in mm; ortho = width of the picture in mm"""
    c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera = o; a, e = math.radians(az), math.radians(el); d = V((math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)))
    o.location = (V(at) + d * dist) * U; o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); c.sensor_width = 36; c.lens = lens; c.clip_start = .1; c.clip_end = 500; c.shift_x, c.shift_y = shift
    if ortho: c.type = 'ORTHO'; c.ortho_scale = ortho * U; c.sensor_fit = 'HORIZONTAL'
    return o
def ground(z, size=60000):
    """a floor that only shows the shadows"""
    o = primitive('box', (-size, -size, z - 10, size, size, z), spec=('floor', (.9, .9, .9), 0., .9), parent=bpy.data.objects['ROOT']); o.modifiers.clear(); o.is_shadow_catcher = True; return o
def pixel(p, parent=None):
    """a point in mm -> pixels of the full size picture"""
    from bpy_extras.object_utils import world_to_camera_view as w2c
    sc = bpy.context.scene; bpy.context.view_layer.update(); q = w2c(sc, sc.camera, (parent or bpy.data.objects['ROOT']).matrix_world @ V(p)); return [round(q.x * sc.render.resolution_x / Q, 1), round((1 - q.y) * sc.render.resolution_y / Q, 1)]
def pixels(L):
    """the same for many lines, when the eye looks at a right angle (sections)"""
    a, b, c = (pixel(q) for q in ((0, 0, 0), (1000, 0, 0), (0, 1000, 0))); d = pixel((0, 0, 1000)); K = np.array([[(p[i] - a[i]) / 1000 for p in (b, c, d)] for i in (0, 1)]); return [(np.array(w) @ K.T + np.array(a)).round(2).tolist() for w in L]
def shoot(name, points={}, more=None):
    sc = bpy.context.scene; bpy.context.view_layer.update(); json.dump(dict(points=points, back=json.loads(sc['back']), **(more or {})), open(OUT + name + '.json', 'w')); sc.render.filepath = OUT + name + '~.png'; import time; t = time.time(); bpy.ops.render.render(write_still=True); print('PICTURE', name, f'{time.time() - t:.0f} s', flush=True)

# ================================================================ satellites
ANT = lambda f: json.load(open(OUT + f + '.json'))
def paint_antenna(l):
    if re.search('Screw|U-bolt|screw', l): return STEEL
    if 'flange' in l or 'Mast tube' in l: return GALVA
    if 'plate 100' in l: return ALU
    if 'Pipe clamp' in l: return ('clamp', (.20, .22, .25), 0., .5)
    if 'clamp plate' in l: return ('clamp', (.20, .22, .25), 0., .5)
    if 'Dovetail' in l: return ('bar', (.20, .21, .23), .6, .4)
    return ALU
def antennas(root, el, az=0):
    """level at el = 0, pointing to -Y; the saddle at home is el = 90"""
    M = R(az, (0, 0, 1)) @ R(-el, (1, 0, 0), (0, 0, 70)); return [put(mesh(a['key'], paint_antenna(a['label'])), root, M, a['label']) for a in ANT('antenna_el0')]
def mast(root, m=None): return [put(mesh(a['key'], paint_antenna(a['label'])), root, m, a['label']) for a in ANT('mast')]
def cables(root, el):
    """two coax lines and the 12 V line, simple curves: along the boom and the cross tube, a free loop to the side of the hood, the tail grid, five loose turns round the mast (as in the study of the antennas)"""
    N = ('cable', (.09, .09, .10), 0., .5); M = R(-el, (1, 0, 0), (0, 0, 70)); W = lambda L: [tuple(M @ V(p)) for p in L]
    A = W([(-163.5, 264, 598), (-163.5, 250, 600), (-163.5, 200, 607), (-163.5, 120, 607), (-164, 60, 607), (-180, 30, 590), (-200, 25, 540), (-201, 24, 400), (-201, 24, 250), (-201, 25, 150), (-200, 45, 105)]); B = W([(-237.5, 491, -498), (-237.5, 470, -497), (-237.5, 400, -491), (-237.5, 200, -491), (-237.5, 80, -490), (-220, 32, -470), (-203, 25, -420), (-203, 24, -250), (-203, 24, -100), (-203, 26, 0), (-200, 48, 30)])
    loop = lambda d: [(-170, 95 + d, 5), (-120, 130 + d, -25), (-60, 125 + d, -15), (-20, 85, 5 + d), (10, 62, 18 + d), (36, 62, 14 + d), (56, 63, -4 + d * .5), (64, 46, -15), (64, 24, -15)]
    def down(y, k):
        P = [(62, y, 4), (62, y, -12), (68, y * .7, -34), (69, y * .4, -52)]; n = 5 * 14
        for j in range(n + 1): a = 2 * math.pi * j / 14 + math.radians(y * .4); r = 66 - 6 * j / n + 1.2 * math.sin(j * .9 + k); P.append((r * math.cos(a), r * math.sin(a), -62 - 340 * j / n - 8 * k))
        return P + [(50, 0, -440 - 6 * k), (32, 4 * (k - 1), -500), (29, 6 * (k - 1), -580), (28, 6 * (k - 1), -900), (28, 6 * (k - 1), -1300), (28, 6 * (k - 1), -1530)]
    for P, d, y, k in ((A, 0, 10, 0), (B, 9, 4, 1)): wire(P + loop(d) + down(y, k)[1:], 5.4, N, root)
    wire(down(0, 2), 6.4, ('power cable', (.16, .16, .18), 0., .5), root)
def cubesat(root, p):
    """a small satellite, only as a sign"""
    e = empty('sat', root, T(*p) @ R(-35, (0, 0, 1)) @ R(58, (0, 1, 0)) @ R(24, (1, 0, 0))); G = ('gold', (.85, .66, .30), 1., .3); B = ('cells', (.10, .16, .42), .3, .25)
    primitive('box', (-17, -17, -26, 17, 17, 26), spec=G, parent=e)
    for s in (1, -1):
        primitive('rod', (0, s * 16, 0), (0, s * 30, 0), 2, spec=STEEL, parent=e)
        for j in range(3): primitive('box', (-20, s * (30 + 27 * j) if s > 0 else -(56 + 27 * j), -1.5, 20, (56 + 27 * j) if s > 0 else -(30 + 27 * j), 1.5), spec=B, parent=e)
def outside(root, el):
    mount(root, real, dec=90 - el, without='C18|Vixen plate'); mast(root); antennas(root, el); cables(root, el)
def daylight():
    light('SUN', (250, -1500, 2000), math.radians(1.5), 2.7, (1, .985, .955)); light('AREA', (-2600, -1200, 600), 1800, 40, (.80, .90, 1))
def satellites():
    root = studio(1920, 1200, back=('#8FBCE0', '#F6F9FC')); outside(root, 40); daylight(); camera((20, -60, 0), -55, -8, 2300, 30)
    cubesat(root, at_pixel(330, 135, 1500)); shoot('satellites', dict(mount=pixel((20, 0, 30))))
def satellites_close():
    root = studio(1160, 1160, back=('#A9CBE6', '#F6F9FC')); outside(root, 40); daylight(); camera((-26, 0, 50), -55, 6, 1300, 92); shoot('satellites~close')

# ================================================================ two uses
def tilt(lat): return R(lat - 90, (1, 0, 0)) @ R(90, (0, 0, 1))
def telescope(e):
    """the example telescope of ../how-it-works (images/scenes.py), same dimensions, in the axes of the mount: along Z, on the side of the saddle"""
    x = -78.5 - 15; c = x - 14 - 52; TUBE = ('tube', (.93, .94, .95), 0., .25, .6); DARK = ('dark', (.13, .14, .16), .3, .4); REDP = ('red', (.72, .09, .12), .6, .35)
    primitive('box', (x, -22, -60, x + 15, 22, 200), spec=DARK, parent=e)
    for z in (-20, 140): primitive('box', (x - 14, -20, z, x, 20, z + 20), spec=REDP, parent=e); primitive('rod', (c, 0, z - 2), (c, 0, z + 22), 53, spec=REDP, parent=e)
    primitive('rod', (c, 0, -150), (c, 0, 220), 48, spec=TUBE, parent=e); o = primitive('rod', (c, 0, 215), (c, 0, 320), 58, spec=TUBE, parent=e); primitive('rod', (c, 0, 319), (c, 0, 320.5), 52, spec=('lens', (.03, .04, .07), .2, .08), parent=e)
    primitive('rod', (c, 0, -215), (c, 0, -145), 30, spec=DARK, parent=e); primitive('rod', (c, 0, -250), (c, 0, -210), 18, spec=STEEL, parent=e); primitive('rod', (c, 0, -290), (c, 0, -245), 31, spec=REDP, parent=e)
def pier(root, F):
    """a plain tilting head on a post: only to hold the mount in the picture, not a design"""
    G = ('head', (.24, .26, .29), .5, .42); f = empty('f', root, F); primitive('box', (-40, -34, -66, 40, 34, -50), spec=G, parent=f)
    for s in (1, -1): primitive('box', (-40, s * 24 if s > 0 else -36, -52, 40, 36 if s > 0 else -24, -41), spec=G, parent=f)
    primitive('box', (-22, -20, -104, 22, 20, -64), spec=G, parent=f); h = F @ V((0, 0, -100)); primitive('rod', (h.x - 44, h.y, h.z), (h.x + 44, h.y, h.z), 17, spec=STEEL, parent=root)
    for s in (1, -1): primitive('box', (h.x + min(s * 22, s * 34), h.y - 24, h.z - 66, h.x + max(s * 22, s * 34), h.y + 24, h.z + 24), spec=G, parent=root)
    primitive('box', (h.x - 34, h.y - 30, h.z - 80, h.x + 34, h.y + 30, h.z - 62), spec=G, parent=root); primitive('rod', (h.x, h.y, h.z - 1600), (h.x, h.y, h.z - 78), 24.15, spec=GALVA, parent=root); return h
def two_uses():
    root = studio(1040, 1080, back=('#A9CBE6', '#F6F9FC')); outside(root, 40); daylight(); camera((-65, -60, 12), -55, -8, 2300, 43); shoot('two~sat')
    root = studio(880, 1080, back=('#A9CBE6', '#F6F9FC')); F = tilt(48); e = empty('mount', root, F); ra, dec = 28, -40; mount(e, real, ra=ra, dec=dec); telescope(empty('tel', e, R(ra, (0, 0, 1)) @ R(dec, (1, 0, 0), (0, 0, 70)))); h = pier(root, F); daylight()
    B = F @ R(ra, (0, 0, 1)); g = [B @ V(q) for q in ((61, 0, 4), (61, 0, -14), (64, 0, -40), (74, 0, -90))]; k = h + V((0, 27, -330)); wire([tuple(q) for q in g] + [tuple(g[-1].lerp(k, .45) + V((25, 60, -110))), tuple(k + V((6, 30, -30))), tuple(k + V((0, 0, -120))), tuple(k + V((0, 0, -500))), tuple(k + V((0, 0, -1200)))], 6.4, ('power cable', (.16, .16, .18), 0., .5), root)
    camera((0, -45, 20), 35, 5, 1700, 57); shoot('two~astro')
def at_pixel(x, y, depth):
    """point in mm of the ROOT that is seen at this pixel of the full size picture, at this distance in front of the eye"""
    sc = bpy.context.scene; bpy.context.view_layer.update(); c = sc.camera; f = c.data.view_frame(scene=sc); u, v = x / (sc.render.resolution_x / Q), 1 - y / (sc.render.resolution_y / Q); r, l = max(p.x for p in f), min(p.x for p in f); t, b = max(p.y for p in f), min(p.y for p in f); z = -f[0].z
    p = V((l + (r - l) * u, b + (t - b) * v, -z)) * (depth * U / z) if c.data.type != 'ORTHO' else V((l + (r - l) * u, b + (t - b) * v, -depth * U)); return tuple((c.matrix_world @ p) / U)

# ================================================================ exploded view and hood off
def foam_split():
    """the foam is one part in the model: here, what stays on the plate A03 and at the tail of the mount is taken off the hood"""
    d = np.load(OUT + 'mesh/WX_EPDM_foam_fitted.npz'); v, t = d['v'], d['t']; c = v[t].mean(1); stay = ((c[:, 1] < -51.9) & (c[:, 2] > 50) & (c[:, 2] < 101)) | ((c[:, 0] > 51.9) & (c[:, 0] < 54.9) & (c[:, 2] < 5)); return [build('foam', v, t[k], [mat(*FOAM)]) for k in (stay, ~stay)]
def seen(names, step=6):
    """for each name: the point of the picture that is the deepest inside what is seen of these objects"""
    sc = bpy.context.scene; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); c = sc.camera; W, H = sc.render.resolution_x / Q, sc.render.resolution_y / Q; f = [c.matrix_world @ p for p in c.data.view_frame(scene=sc)]; loc = c.matrix_world.translation; ortho = c.data.type == 'ORTHO'; look = (c.matrix_world.to_3x3() @ V((0, 0, -1))).normalized()
    nx, ny = int(W // step), int(H // step); G = np.full((ny, nx), '', object); tl, tr, br, bl = f[3], f[0], f[1], f[2]
    for j in range(ny):
        for i in range(nx):
            u, w = (i + .5) / nx, (j + .5) / ny; p = tl.lerp(tr, u).lerp(bl.lerp(br, u), w); o, d = (p - look * 50, look) if ortho else (loc, (p - loc).normalized()); hit = sc.ray_cast(dg, o, d)
            if hit[0]: G[j, i] = hit[4].name
    R_ = {}
    for n, rx in names.items():
        A = np.vectorize(lambda q: bool(q) and bool(re.search(rx, q)))(G); last = None
        while A.any(): last = A; B = np.pad(A, 1); A = A & B[:-2, 1:-1] & B[2:, 1:-1] & B[1:-1, :-2] & B[1:-1, 2:]
        if last is not None: J, I = np.nonzero(last); k = len(I) // 2; R_[n] = [round((I[k] + .5) * step), round((J[k] + .5) * step)]
        else: print('NOT SEEN', n)
    return R_
def softbox(at=(0, 0, 60)):
    light('SUN', (-900, -1500, 2200), math.radians(14), 2.3, at=at); light('AREA', (1600, -700, 700), 900, 9, at=at); light('AREA', (-1500, 500, 300), 900, 5, at=at)
S15 = (-math.sin(math.radians(15)), math.cos(math.radians(15)))
TECH = ('#CBD7E2', '#EEF3F7')
def exploded():
    root = studio(1920, 1200, back=TECH, sky=.62); up = 165
    def move(i):
        k, se = i['key'], i['se']; half = 1 if i['M'][1][1] > 0 else -1
        if se == 'wx_hood': return (135, 0, up) if re.search('rod|Cap|Washer', k) else (0, 0, up)
        if k == 'WX-02': return (-50, 0, 0)
        if 'V-ring' in k: return (-114, 0, 0)
        if k in ('WX-06', 'WX O-ring 15 x 2'): return (-42, 0, 0)
        if k == 'WX-05': return (-186, 0, 0)
        if se == 'wm_saddle' and k == 'red_sortie': return None
        if 'Knob' in k: return (-248, 45, 0)
        if se == 'wm_saddle': return (-248, 0, 0)
        if k == 'WX-07': return (-45, 0, -45)
        if k == 'WX-08': return (62, 0, -40)
        if k == 'WX Screw M3x8': return (62, 0, -66)
        if k == 'WX-03': return (S15[0] * 24 * half, S15[1] * 24 * half, -46)
        if k == 'WX-04a': return (0, 42, -135)
        if k == 'WX-04b': return (0, -42, -135)
        if k == 'WX-10': return (-88, -6, -172)
        if k == 'WX Screw M3x16': return (0, -80, -135)
        if k == 'WX Nut M3': return (0, 62, -135)
        if i['role'] == 'ground': return (0, 0, -135)
        return None
    mount(root, grey, move=move, without='foam'); a, b = foam_split(); put(a, root, None, 'foam that stays'); put(b, root, T(0, 0, up), 'foam of the hood')
    softbox(); c = camera((-8, 0, 76), 228, 22, 4000, ortho=950); bpy.context.view_layer.update(); r = c.matrix_world.to_3x3().to_4x4()
    for j in range(3): put(mesh('WX-09', WHITE), root, T(*at_pixel(1490 + 70 * j, 975, 3700)) @ r @ R(-38, (1, 0, 0)) @ R(80, (0, 0, 1)) @ T(-44, 0, 0) , 'WX-09 Gauge')
    top = {'carrier': pixel((-60.5 - 50, 0, 70 + 39.6)), 'ring': pixel((-59 - 114, 0, 70 + 43.5)), 'plug': pixel((-71 - 42, 0, 72))}
    shoot('exploded', top | seen({'WX-01': 'WX-01', 'WX-02': 'WX-02', 'WX-03': 'WX-03', 'WX-04': 'WX-04b', 'WX-04a': 'WX-04a', 'WX-05': 'WX-05', 'WX-06': 'WX-06', 'WX-07': 'WX-07', 'WX-08': 'WX-08', 'WX-09': 'WX-09', 'WX-10': 'WX-10', 'V-ring': 'WX V-ring', 'rod': 'WX Threaded rod', 'knob': 'WX Knob', 'saddle': 'A09', 'foot': 'A11', 'mount': 'A03'}, 5))
def hood_off():
    root = studio(1920, 1200, back=TECH, sky=.62); up = 195; out = 185
    def move(i):
        k, se = i['key'], i['se']
        if se == 'wx_hood': return (out, 0, 0) if re.search('rod|Cap|Washer', k) else (0, 0, up)
        if k == 'WX Screw M3x8': return (0, 0, -34)
        return None
    mount(root, grey, move=move, without='foam'); a, b = foam_split(); put(a, root, None, 'foam that stays'); put(b, root, T(0, 0, up), 'foam of the hood')
    softbox(); camera((62, 0, 154), -38, 9, 4000, ortho=745)
    shoot('hood-off', dict(**seen({'hood': 'WX-01', 'rod': 'WX Threaded rod', 'cap': 'WX Cap', 'grid': 'WX-08', 'handle': 'C14', 'screw': 'WX Screw M3x8', 'mount': 'A03'}, 5), axis1=pixel((-42, 0, 144)), axis2=pixel((out - 54.6, 0, 144)), bar=pixel((-12.5, 0, 144)), wall=pixel((82, 0, 144)), up1=pixel((82, 58, 60)), up2=pixel((82, 58, -6 + up)), rod1=pixel((out - 40, 0, 144)), rod2=pixel((out + 92, 0, 144)), hole=pixel((82.4, 0, 144 + up)), scr1=pixel((75.2, -50.6, -14)), scr2=pixel((75.2, -50.6, -44)), scr3=pixel((75.2, 50.6, -44))))

# ================================================================ sections
def plain():
    """the plain engine of Blender: flat colours, no cast shadows, so that a narrow gap does not turn black"""
    sc = bpy.context.scene; sc.render.engine = 'BLENDER_WORKBENCH'; s = sc.display.shading; s.light = 'STUDIO'; s.color_type = 'MATERIAL'; s.show_cavity = True; s.cavity_type = 'BOTH'; s.show_shadows = False; s.show_specular_highlight = False; s.show_object_outline = False; sc.display.render_aa = '16'; sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = .55
def section(name, w, h, at, width, colour, points, back=('#FFFFFF', '#FFFFFF')):
    """the parts cut by export.py, seen at a right angle to the cut; the outlines of the cut go to the .json in pixels"""
    root = studio(w, h, back=back, sky=.95, spp=96); J = json.load(open(OUT + f'cut_{name[:3].strip("-~")}.json')); Z = np.load(OUT + f'cut_{name[:3].strip("-~")}.npz'); n = V(J['normal']); E = []
    for j, i in enumerate(J['items']):
        c = colour(i)
        if c is None: continue
        E.append(dict(label=i['label'], colour=c[2], wires=i['edge'])); me = build(i['label'], Z[f'v{j}'], Z[f't{j}'], [mat('back ' + c[0], c[1], 0., .7), mat('cut ' + c[0], c[2], 0., 1., 0., .0)], Z[f'p{j}'].astype('i4')); put(me, root)
    az = math.degrees(math.atan2(n.y, n.x)); plain(); camera(at, az, 0, 2000, ortho=width); shoot(name, {k: pixel(p) for k, p in points.items()}, dict(cut=[dict(label=e['label'], colour=[round(255 * q) for q in e['colour']], wires=pixels(e['wires'])) for e in E if e['wires']], scale=w / width))
C_ = lambda n, back, cut: (n, hexa(back), hexa(cut))
def paint_cut(i):
    k, se = i['key'], i['se']
    if k == 'WX-01': return C_('hood', '#CFE0F2', '#5B9BD5')
    if k == 'WX-02': return C_('carrier', '#FFE0B8', '#F29A2E')
    if 'V-ring' in k: return C_('v-ring', '#5A3E78', '#6A3FA0')
    if k == 'WX-03': return C_('collar', '#FFE0B8', '#F29A2E')
    if k in ('WX-04a', 'WX-04b'): return C_('umbrella', '#CDEBD6', '#45A867')
    if k.startswith('WX-'): return C_('other', '#FBE7A8', '#E8C02A')
    if k.startswith('WX'): return C_('small', '#8A9099', '#6B727C')
    if k == 'red_sortie': return C_('ring', '#8E98A5', '#5F6B7A')
    if k.startswith('red') or re.match(r's\d|p20|p16|gt16|courroie|c1|r625|arbre|frein|moteur|A07|A08|A12|C10', k): return C_('inside', '#D9DDE2', '#C3C9D1')
    if k in ('A09', 'A10', 'vixen'): return C_('saddle', '#B7C0CC', '#8D99A8')
    if k == 'A11': return C_('foot', '#B7C0CC', '#8D99A8')
    return C_('frame', '#C9D1DB', '#A9B4C2')
def dec_joint():
    section('dec', 640, 1200, (-49, 0, 78), 108.5, paint_cut, dict(o=(0, 0, 0), x=(100, 0, 0), z=(0, 0, 100)))
    section('dec~zoom', 1000, 1000, (-61.5, 0, 114), 37, paint_cut, dict(o=(0, 0, 0), x=(100, 0, 0), z=(0, 0, 100)))
def ra_joint(): e = V((math.cos(math.radians(20)), -math.sin(math.radians(20)), 0)) * 100; section('ra', 1920, 1200, tuple(e * .11 + V((0, 0, -30))), 214, paint_cut, dict(o=(0, 0, 0), x=tuple(e), z=(0, 0, 100)))

SCENES = {'satellites': lambda: (satellites(), satellites_close()), 'two-uses': two_uses, 'exploded': exploded, 'hood-off': hood_off, 'dec-joint': dec_joint, 'ra-joint': ra_joint}
if __name__ == '__main__':
    for s in sys.argv[sys.argv.index('--') + 1:]:
        if s.startswith('try:'): exec(s[4:])
        else: SCENES[s]()
