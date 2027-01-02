"""The scene of every picture, in Blender: the base, HEMY v2.1, the tripod, the telescope and its camera, with their colours, lamps and camera. hero.py reads this file, rp.py and design.py read hero.py, views.py reads rp.py: keep them in one folder.
Needs in HEMY_WORK/mesh/: mount.npz, base.npz, pose.json (mesh_from_freecad.py), and in HEMY_WORK/scope/mesh/: the tripod and the telescope (freecad/tools/observing_set.py, with MESH=).
Lengths in millimetres, 1 unit of Blender = 100 mm. Axes of the mount: RA = Z, DEC = X at z = 70, saddle at -X."""
import bpy, json, math, os, re, sys
import numpy as np
from mathutils import Matrix, Vector as V
SC='HEMY_WORK/'; S=SC+'scope/'; RP='HEMY_REPO/freecad/tools/'; OUT=SC+'out/'; os.makedirs(OUT,exist_ok=True); Q=float(os.environ.get('Q',1)); U=.01
lin = lambda c: tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c[:3])
POSE=json.load(open(SC+'mesh/pose.json')); MV=POSE['moves']; MB=np.array(POSE['mount']); UPZ=-11.86      # place of the mount on the base at 48 deg; top of the tripod = under side of PL-B01
z=np.load(SC+'mesh/mount.npz'); zb=np.load(SC+'mesh/base.npz'); CAB=json.load(open(RP+'json/cables-v2.1.json',encoding='utf-8')); NW={c['label']:len(c['wires']) for c in CAB}
# ---- materials
_m = {}
def mat(name, col=(.5, .5, .5), metal=0., rough=.5, coat=0., emit=0.):
    if name in _m: return _m[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; c = (*lin(col), 1); b.inputs['Base Color'].default_value = c; b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough; b.inputs['Coat Weight'].default_value = coat
    if emit: b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = emit
    m.diffuse_color = c; _m[name] = m; return m
STEEL = ('steel', (.78, .79, .80), 1., .28); BLACK = ('black', (.10, .10, .11), 0., .45); RUBBER = ('rubber', (.07, .07, .08), 0., .6); ANOD = ('black anodised', (.16, .165, .18), .55, .42); TITAN = ('grey anodised', (.60, .60, .60), .9, .42); RED = ('red anodised', (.78, .10, .13), .75, .38)
WHITE = ('white ASA', (.925, .925, .905), 0., .5); ALU = ('aluminium', (.86, .87, .88), 1., .34); GALVA = ('galvanised', (.70, .72, .74), .85, .5); BRASS = ('brass', (.88, .68, .32), 1., .3); FOAM = ('foam', (.22, .22, .24), 0., .8)
# ---- meshes
_me = {}
def build(name, v, t, mats, idx=None, smooth=30):
    me = bpy.data.meshes.new(name); n = len(t); me.vertices.add(len(v)); me.vertices.foreach_set('co', np.asarray(v, 'f4').ravel()); me.loops.add(3 * n); me.loops.foreach_set('vertex_index', np.asarray(t, 'i4').ravel()); me.polygons.add(n); me.polygons.foreach_set('loop_start', np.arange(0, 3 * n, 3, dtype='i4'))
    for m in mats: me.materials.append(m)
    if idx is not None: me.polygons.foreach_set('material_index', np.asarray(idx, 'i4'))
    me.update(calc_edges=True); me.validate(); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); me.set_sharp_from_angle(angle=math.radians(smooth)); return me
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
def primitive(kind, *a, spec=ALU, parent=None, m=None):
    """box (x0,y0,z0,x1,y1,z1) or rod (from, to, radius[, radius 2]) with a small rounding, in mm"""
    import bmesh
    bm = bmesh.new()
    if kind == 'box': x0, y0, z0, x1, y1, z1 = a[0]; bmesh.ops.create_cube(bm, size=1); bmesh.ops.transform(bm, matrix=T((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) @ Matrix.Diagonal((x1 - x0, y1 - y0, z1 - z0, 1)), verts=bm.verts)
    else: p, q, r = V(a[0]), V(a[1]), a[2]; r2 = a[3] if len(a) > 3 else r; bmesh.ops.create_cone(bm, cap_ends=True, segments=96, radius1=r, radius2=r2, depth=(q - p).length); bmesh.ops.transform(bm, matrix=T(*((p + q) / 2)) @ (q - p).to_track_quat('Z', 'Y').to_matrix().to_4x4(), verts=bm.verts)
    me = bpy.data.meshes.new(kind); bm.to_mesh(me); bm.free(); me.materials.append(mat(*spec)); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); me.set_sharp_from_angle(angle=math.radians(30)); o = put(me, parent, m); b = o.modifiers.new('b', 'BEVEL'); b.width = min(1.2, .12 * min(o.dimensions)); b.segments = 3; b.limit_method = 'ANGLE'; b.harden_normals = True; return o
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
# ---- colours of HEMY v2.1 and of the base
GRAYA=('dark gray anodised',(.27,.28,.30),.45,.45); REDA=('red anodised v2.1',(.66,.05,.07),.7,.38); NAT=('natural aluminium',(.80,.82,.84),1.,.36); PA=('PA12 print',(.80,.72,.58),0.,.65); WIN=('window',(.90,.90,.87),0.,.35); MOTOR=('motor',(.09,.09,.10),.3,.42); PURPLE=('print, homing',(.42,.36,.55),0.,.6); TEAL=('base, machined',(.10,.42,.44),.5,.45); TEAL2=('base, printed',(.36,.70,.68),0.,.6)
def paint(n,s,c):
    """n = label, s = number of the solid in the part, c = its colour in the FreeCAD file (-1 = none there)"""
    c=tuple(round(float(v),2) for v in c)
    for k,q in (('SB-01',GRAYA),('SB-02',GRAYA),('SB-03',GRAYA),('SB-04',REDA),('SB-28',REDA),('SB-05',NAT),('SB-09',WIN),('SB-10',GRAYA),('SB-11',GRAYA)):
        if n.startswith(k): return q
    if n.startswith('SB-') or 'PW-02' in n: return PA
    if re.search('HM-0',n): return PURPLE
    if re.search('A07|A08|SD-02|A10|C18',n): return ('mount part',(.36,.38,.41),.6,.42)
    if re.search('V-ring|C20|O-ring|C03|C04',n): return RUBBER
    if re.search('C07 .*17HM',n): return MOTOR
    if re.search('B03',n): return BLACK
    if re.search('CW ',n): return STEEL if 'bar' in n or 'ollar' in n else ('weight',(.17,.17,.18),.5,.45)
    if c[0]<0 or re.search('^S\d\d|crew|asher|Spring|Spacer M3|C05|C08|ut M',n): return BRASS if 'Spacer' in n else STEEL
    if re.search('oard|Wi-Fi module|Push button|Optical|JST',n) or '@' in n: return ('pcb'+str(c),c,.9 if min(c)>.7 and max(c)-min(c)<.06 else .5 if c[0]>.75 and c[2]<.4 and c[1]>.6 else 0.,.4)
    if min(c)>.68: return ('silicone',c,0.,.6) if 'ilicone' in n else STEEL
    return ('lib'+str(c),c,0.,.5)
def paintb(n,s,c):
    c=tuple(round(float(v),2) for v in c)
    if n.startswith(('Lead','Cable')) or ('PL-K01' in n and s==4): return STEEL if c[0]<0 else ('lead'+str(c),c,0.,.45)
    if n.startswith('PL ERB'): return STEEL if c[0]<0 or min(c)>.7 else ('erb'+str(c),c,0.,.45)
    if re.search('PL-P',n): return TEAL2
    if re.search('PL-B',n): return TEAL
    if re.search('otor|17HS',n) and not re.search('screw|plate|elt|Shim|pulley|washer|Spacer|sleeve',n): return MOTOR
    if re.search('elt',n): return RUBBER
    if re.search('nob|wheel',n): return BLACK
    return STEEL
def parts(z,f,sel):
    """one mesh for each part that sel() keeps; plugs of the cables included, their wires not (they come from the JSON)"""
    P,T_,K,N,C=(z[k] for k in 'PTKNC'); B={}
    for i,n in enumerate(N):
        l,p,s=str(n).rsplit('|',2); B.setdefault((l.split(' @')[0],p),[]).append((i,l,int(s)))
    k0=np.searchsorted(K,np.arange(len(N)+1)); L=[]
    for (n,p),ids in B.items():
        if n in NW: ids=[q for q in ids if q[2]>=NW[n]]
        ids=[q for q in ids if sel(q[1])]
        if not ids: continue
        t=np.concatenate([T_[k0[i]:k0[i+1]] for i,_,_ in ids]); ix=np.concatenate([np.full(k0[i+1]-k0[i],j) for j,(i,_,_) in enumerate(ids)]); S=[f(l,s,C[i]) for i,l,s in ids]; U=list(dict.fromkeys(S)); m=np.array([U.index(s) for s in S])[ix]; q,inv=np.unique(t,return_inverse=True); L.append((n,build(n,P[q],inv.reshape(-1,3),[mat(*s) for s in U],m)))
    return L
def mount_(parent,sel=lambda n:True,move=lambda n:None): 
    O=[]
    for n,me in parts(z,paint,sel): d=move(n); O.append(put(me,parent,T(*d) if d else None,n))
    return O
W=dict(rouge=(.75,.05,.05),noir=(.03,.03,.035),bleu=(.05,.16,.62),vert=(.05,.42,.14),jaune=(.90,.70,.05),blanc=(.88,.88,.86),gris=(.42,.43,.45),beige=(.78,.68,.48),acier=(.62,.63,.65))
def cables(parent,sel,move=None,off=(0,0,0)):
    for c in CAB:
        if not sel(c): continue
        for w in c['wires']:
            cu=bpy.data.curves.new('w','CURVE'); cu.dimensions='3D'; P=[[a+b for a,b in zip(p,off)] for p in w['points']]; s=cu.splines.new('POLY'); s.points.add(len(P)*6-1); X=np.array(P); t=np.arange(len(P)); u=np.linspace(0,len(P)-1,len(P)*6); Y=cr(X,u)
            for q,p in zip(s.points,Y): q.co=(*p,1)
            cu.bevel_depth=w['d']/2; cu.bevel_resolution=5; cu.use_fill_caps=True; cu.materials.append(mat('wire '+w['colour'],W[w['colour']],0.,.42)); s.use_smooth=True; put(cu,parent)
def cr(X,u):
    i=np.clip(u.astype(int),0,len(X)-2); f=(u-i)[:,None]; g=lambda k:X[np.clip(k,0,len(X)-1)]; a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
def _r(ax,a): c,s=math.cos(a),math.sin(a); R=np.eye(4); i,j={'x':(1,2),'z':(0,1)}[ax]; R[i,i]=c;R[j,j]=c;R[i,j]=-s;R[j,i]=s; return R
def _t(*v): m=np.eye(4); m[:3,3]=v; return m
MB=_t(0,27,47)@_r('x',math.radians(48-90))@_r('z',math.pi)@_t(0,29,37.5)@_r('z',-math.pi/2)
DOOR=lambda s:lambda n:not(re.search('door|Door',n) and (s in n) or 'M3x8 countersunk' in n or 'O-ring 135' in n)
SEALS=lambda n:not re.search('ilicone',n)
HIDE='C18|M5x12|Washer 9 x 1'
# ---- tripod, telescope, camera
def node(name,col,metal=0.,rough=.5,coat=0.,coatr=.05,bump=None,trans=0.):
    k='x '+name
    if k in _m: return _m[k]
    m=mat(k,col,metal,rough); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=coatr
    N,L=m.node_tree.nodes,m.node_tree.links
    if bump=='carbon':
        tc=N.new('ShaderNodeTexCoord'); f=[]      # twill seen on the real tubes: two crossed families of diagonal bands, under a clear coat
        for rot in(.62,-.62):
            mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(rot,rot*.6,0); w1=N.new('ShaderNodeTexWave'); w1.wave_type='BANDS'; w1.bands_direction='Z'; w1.inputs['Scale'].default_value=2.6; w1.inputs['Distortion'].default_value=.6; w1.inputs['Detail'].default_value=0.; L.new(tc.outputs['Object'],mp.inputs['Vector']); L.new(mp.outputs['Vector'],w1.inputs['Vector']); f.append(w1)
        mx=N.new('ShaderNodeMath'); mx.operation='MULTIPLY'; L.new(f[0].outputs['Fac'],mx.inputs[0]); L.new(f[1].outputs['Fac'],mx.inputs[1]); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(.006,.006,.007,1); r.color_ramp.elements[1].color=(.055,.055,.06,1); L.new(mx.outputs['Value'],r.inputs['Fac']); L.new(r.outputs['Color'],b.inputs['Base Color'])
    if bump in('foam','blast'):
        tc=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=160. if bump=='foam' else 420.; bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35 if bump=='foam' else .06; bp.inputs['Distance'].default_value=.004; L.new(tc.outputs['Object'],n.inputs['Vector']); L.new(n.outputs['Fac'],bp.inputs['Height']); L.new(bp.outputs['Normal'],b.inputs['Normal'])
    return m
def X(k): return dict(paint=lambda:node('paint',(.94,.94,.92),0.,.32,.9,.04),black=lambda:node('black an',(.13,.13,.14),.55,.40,0,.1,'blast'),satin=lambda:node('satin',(.20,.20,.215),.7,.34),green=lambda:node('green an',(.28,.66,.08),.75,.30),red=lambda:node('red an',(.70,.035,.045),.75,.30),carbon=lambda:node('carbon',(.03,.03,.03),0.,.45,.55,.12,'carbon'),foam=lambda:node('foam',(.115,.115,.12),0,.92,0,.1,'foam'),rubber=lambda:node('rubber x',(.09,.09,.095),0,.7),steel=lambda:node('steel x',(.80,.80,.80),1.,.24),alu=lambda:node('alu x',(.86,.865,.87),1.,.30,0,.1,'blast'),glass=lambda:node('lens',(.03,.07,.09),.0,.03,1.,.01),dark=lambda:node('dark',(.03,.03,.032),0,.85),grey=lambda:node('grey x',(.30,.31,.33),0,.5),mark=lambda:node('mark',(.90,.90,.90),0,.5),orange=lambda:node('orange an',(.93,.33,.09),.72,.30,0,.1,'blast'),brass=lambda:node('brass x',(.86,.66,.30),1.,.28),white=lambda:node('white x',(.90,.90,.90),0,.45),strap=lambda:node('strap',(.075,.075,.085),0,.88,0,.1,'foam'),yellow=lambda:node('yellow x',(.92,.70,.08),0,.4),blue=lambda:node('blue x',(.08,.25,.80),0,.4),lead=lambda:node('lead x',(.055,.055,.06),0,.42))[k]()
def setmesh(f):
    z_=np.load(S+'mesh/'+f+'.npz'); U=sorted(set(z_['M'].tolist())); ix=np.array([U.index(m) for m in z_['M'].tolist()]); return build(f,z_['P'],z_['T'],[X(u) for u in U],ix[z_['K']],25)
def axis(name,parent,o,ax,ang): e=empty(name,parent); e.matrix_basis=R(ang,ax,o); return e
def spline(P,d,parent,m):
    cu=bpy.data.curves.new('w','CURVE'); cu.dimensions='3D'; s=cu.splines.new('POLY'); Xp=np.array(P,float); n=len(P)*14; s.points.add(n-1)
    for q,p in zip(s.points,cr(Xp,np.linspace(0,len(P)-1,n))): q.co=(*p,1)
    cu.bevel_depth=d/2; cu.bevel_resolution=6; cu.use_fill_caps=True; cu.materials.append(m); s.use_smooth=True; return put(cu,parent)
def line(P,d,parent,m):
    cu=bpy.data.curves.new('w','CURVE'); cu.dimensions='3D'; s=cu.splines.new('POLY'); s.points.add(len(P)-1)
    for q,p in zip(s.points,P): q.co=(*p,1)
    cu.bevel_depth=d/2; cu.bevel_resolution=6; cu.use_fill_caps=True; cu.materials.append(m); s.use_smooth=True; return put(cu,parent)
# ---- all together
def rig(ra=0,dec=0,pier=False,weight=True,cw=1.,scope=True,tripod='ZWO_TC40_tripod',hide='',gear=True):
    """the base at 48 degrees on the head of the tripod, with the mount; returns root and the frames of RA and DEC"""
    r=empty('root'); [put(me,r,None,n) for n,me in parts(zb,paintb,lambda n:True)]; M=empty('M',r); M.matrix_basis=Matrix(MB.tolist())
    F=dict(fix=M,RA=axis('RA',M,(0,0,0),(0,0,1),ra),base=r); F['DEC']=axis('DEC',F['RA'],(0,0,70),(1,0,0),dec); drop=HIDE+('' if weight else '|CW |SB-28')+hide
    full={}
    for n in z['N']: l,p,_=str(n).rsplit('|',2); full[l.split(' @')[0]]=MV.get(l.split(' @')[0]+'|'+p,'RA')
    for n,me in parts(z,paint,lambda n:SEALS(n) and not re.search(drop,n)): put(me,F[full.get(n) or 'RA'],None,n)
    cables(M,lambda c:c['key']=='supply'); cables(r,lambda c:c['moves']=='base'); cables(F['DEC'],lambda c:c['moves']=='saddle')
    if tripod: put(setmesh(tripod),empty('tripod',r,T(0,0,UPZ-(200 if pier else 0))))
    if pier: put(setmesh('ZWO_PE200_pier_extension'),empty('pier',r,T(0,0,UPZ)))
    if scope:
        for f in ('Sky-Watcher_Esprit_100ED','ZWO_ASI2600MC_Pro_camera')+(('Bar_on_top_of_the_rings','StellarMate_Pro','ZWO_30F4_guide_scope_with_ASI120MM_Mini','Dew_heaters_and_temperature_sensor','Cables_of_the_telescope') if gear else ()): put(setmesh(f),F['DEC'])
    return r,F
