"""What hero.py, rp.py and views.py share in Blender: scene, materials, meshes, lamps, camera. Written again on 2026-12-30, because the first file was lost: enough for the exploded views of views.py.
hero.py reads it in HEMY_WORK/scope/rig.py, and rp.py reads hero.py beside it: copy both there. Lengths in millimetres; ROOT makes them 100 times smaller for Blender."""
import bpy, sys, os, re, json, math
import numpy as np
from mathutils import Matrix, Vector
S='HEMY_WORK/'; U=.01; Q=float(os.environ.get('Q',1)); SPP=int(os.environ.get('SPP',48)); CAB=[]
lin=lambda c:tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c[:3])
T=lambda x=0,y=0,z=0:Matrix.Translation((x,y,z))
def studio(w,h,bg=None,sky=.55):
    """an empty scene with a white sky and no background; gives ROOT, the parent of everything"""
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; r.resolution_x,r.resolution_y=int(w*Q),int(h*Q); r.film_transparent=True; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'
    c=sc.cycles; c.samples=SPP; c.use_denoising=True; c.max_bounces=5; c.transparent_max_bounces=24; c.use_adaptive_sampling=True; c.adaptive_threshold=.02
    try: p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices(); [setattr(d,'use',True) for d in p.devices]; c.device='GPU'
    except Exception as x: print('no GPU',x)
    sc.view_settings.view_transform='Khronos PBR Neutral'; w_=bpy.data.worlds.new('w'); sc.world=w_; w_.use_nodes=True; b=w_.node_tree.nodes['Background']; b.inputs[0].default_value=(1,1,1,1); b.inputs[1].default_value=sky
    o=bpy.data.objects.new('ROOT',None); sc.collection.objects.link(o); o.scale=(U,U,U); return o
def ground(z):
    """a floor that only shows the shadows, at the height z in mm"""
    bpy.ops.mesh.primitive_plane_add(size=80,location=(0,0,z*U)); o=bpy.context.object; o.name='ground'; o.is_shadow_catcher=True
def mat(name,col,metal=0.,rough=.5,*_):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*lin(col),1); b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough; return m
def build(name,P,F,mats,idx=None,angle=28):
    me=bpy.data.meshes.new(name); n=len(F); me.vertices.add(len(P)); me.vertices.foreach_set('co',np.asarray(P,'f4').ravel()); me.loops.add(3*n); me.loops.foreach_set('vertex_index',np.asarray(F,'i4').ravel()); me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(0,3*n,3,dtype='i4'))
    for m in mats: me.materials.append(m)
    if idx is not None: me.polygons.foreach_set('material_index',np.asarray(idx,'i4'))
    me.update(calc_edges=True); me.validate(); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.set_sharp_from_angle(angle=math.radians(angle)); return me
def put(me,root,M=None,name=None):
    o=me if isinstance(me,bpy.types.Object) else bpy.data.objects.new(name or me.name,me)
    if o.name not in bpy.context.scene.collection.objects: bpy.context.scene.collection.objects.link(o)
    o.parent=root; o.matrix_basis=M or Matrix(); return o
def parts(z,f,sel):
    """(label, mesh) of every part for which sel(label) is true: one material for each solid, chosen by f(label, number of the solid, its colour)"""
    P,T_,K,N,C=(z[k] for k in 'PTKNC'); k0=np.searchsorted(K,np.arange(len(N)+1)); G={}
    for i,n in enumerate(N):
        l,p,q=str(n).rsplit('|',2)
        if '@' not in l and sel(l) and k0[i+1]>k0[i]: G.setdefault(l,[]).append((i,int(q)))
    for l,L in G.items():
        ms=[mat(*f(l,q,C[i])) for i,q in L]; t=np.concatenate([T_[k0[i]:k0[i+1]] for i,_ in L]); idx=np.concatenate([np.full(k0[i+1]-k0[i],j) for j,(i,_) in enumerate(L)]); u,inv=np.unique(t,return_inverse=True); yield l,build(l,P[u],inv.reshape(-1,3),ms,idx)
def light(kind,at_,size,power,col=(1,1,1),at=(0,0,0)):
    l=bpy.data.lights.new('l',kind); l.energy=power; l.color=col; l.shape='DISK'; l.size=size*U; o=bpy.data.objects.new('l',l); bpy.context.scene.collection.objects.link(o); o.location=Vector(at_)*U; o.location+=Vector(at)*U; o.rotation_euler=(-(Vector(at_))).to_track_quat('-Z','Y').to_euler(); return o
def camera(at,az,el,dist,lens=100,ortho=None):
    e,a=math.radians(el),math.radians(az); d=Vector((math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e))); c=bpy.data.cameras.new('cam'); o=bpy.data.objects.new('cam',c); sc=bpy.context.scene; sc.collection.objects.link(o); sc.camera=o; c.clip_start=.01; c.clip_end=1000; c.sensor_width=36; c.lens=lens
    if ortho: c.type='ORTHO'; c.sensor_fit='HORIZONTAL'; c.ortho_scale=ortho*U
    o.location=(Vector(at)+d*dist)*U; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o
def shoot(name,marks=None):
    bpy.context.scene.render.filepath=OUT+name+'~.png'; bpy.ops.render.render(write_still=True); print('DRAWN',name,flush=True)
def paint(n,s,c):
    """colour of a bought part, by its name"""
    for rx,q in ((r'pacer',('brass v',(.74,.54,.16),.75,.38)),(r'elt',('belt',(.05,.05,.055),0.,.7)),(r'C06.*body',('reducer v',(.80,.83,.87),.15,.42)),(r'C06',('reducer in v',(.45,.48,.52),.6,.4)),(r'17HM|17HS|otor NEMA|^C07',('motor',(.17,.18,.20),.2,.5)),(r'crew|asher|\bNut|nut M|earing|pring|shaft|^S\d\d',('steel',(.50,.53,.57),.85,.36)),(r'ulley',('small pulley v',(.80,.82,.85),.5,.35))):
        if re.search(rx,n): return q
    return ('%.2f %.2f %.2f'%tuple(c),tuple(float(x) for x in c),0.,.5) if c[0]>=0 else ('other v',(.62,.65,.69),.3,.45)
paintb=paint
if __name__=='__main__': pass
