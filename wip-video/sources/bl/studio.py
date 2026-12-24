from lib import *
import random
def studio(W=1280,H=720,samples=16,ray=True):
    sc=bpy.context.scene; r=sc.render; r.engine='BLENDER_EEVEE'; r.resolution_x=W; r.resolution_y=H; r.resolution_percentage=100; r.fps=30; r.use_persistent_data=True
    r.image_settings.file_format='PNG'; r.image_settings.compression=15; r.film_transparent=False
    e=sc.eevee; e.taa_render_samples=samples; e.use_raytracing=ray
    if ray:
        try: e.ray_tracing_options.resolution_scale='2'; e.ray_tracing_options.trace_max_roughness=.35
        except Exception as x: print('rt',x)
    for k,v in dict(use_shadows=True,shadow_ray_count=1,shadow_step_count=4,use_fast_gi=True,fast_gi_distance=1.5).items():
        try: setattr(e,k,v)
        except Exception as x: print(k,x)
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=0
    # world: night for the camera, studio for the reflections
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; N=nt.nodes; L=nt.links; N.clear()
    out=N.new('ShaderNodeOutputWorld'); mix=N.new('ShaderNodeMixShader'); lp=N.new('ShaderNodeLightPath'); bg=N.new('ShaderNodeBackground'); env=N.new('ShaderNodeBackground'); tex=N.new('ShaderNodeTexEnvironment')
    tex.image=bpy.data.images.load('/Applications/Blender.app/Contents/Resources/5.3/datafiles/studiolights/world/studio.exr'); L.new(tex.outputs[0],env.inputs[0]); env.inputs[1].default_value=.55
    tc=N.new('ShaderNodeTexCoord'); g=N.new('ShaderNodeValToRGB'); sep=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Window'],sep.inputs[0]); 
    # radial glow behind the subject
    vm=N.new('ShaderNodeVectorMath'); vm.operation='DISTANCE'; vm.inputs[1].default_value=(.5,.5,0); L.new(tc.outputs['Window'],vm.inputs[0]); L.new(vm.outputs['Value'],g.inputs[0])
    cr=g.color_ramp; cr.elements[0].position=0; cr.elements[0].color=(.017,.030,.070,1); cr.elements[1].position=.75; cr.elements[1].color=(.0018,.0032,.0095,1)
    L.new(g.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1.; L.new(lp.outputs['Is Camera Ray'],mix.inputs[0]); L.new(env.outputs[0],mix.inputs[1]); L.new(bg.outputs[0],mix.inputs[2]); L.new(mix.outputs[0],out.inputs[0])
    return Obj(sc=sc,world=w,bg=bg,env=env,glow=cr,glowc=vm)
def area(n,loc,at,size,power,col=(1,1,1),parent=None,sy=None):
    l=bpy.data.lights.new(n,'AREA'); l.shape='RECTANGLE'; l.size=size; l.size_y=sy or size; l.energy=power; l.color=col; o=bpy.data.objects.new(n,l); link(o,parent); o.location=loc; o.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def lights(c=(0,0,0),k=1.,parent=None):
    c=Vector(c); A=lambda n,d,s,p,col,sy=None:area(n,c+Vector(d),c,s,p*k,col,parent,sy)
    return [A('key',(-4.5,-5,5.5),3.2,520,(1.,.96,.90)),A('rimL',(-5,5,2.5),1.2,620,(.45,.62,1.),4.5),A('rimR',(5.5,4,3.5),1.2,700,(.62,.76,1.),4.5),A('fill',(5.5,-4.5,.5),4.,230,(.75,.85,1.))]
def stars(n=900,R=60,seed=4,sz=(.018,.075),pole=(0,0,1)):
    """stars = small emissive octahedra on a dome that can turn around the pole"""
    rnd=random.Random(seed); g=empty('sky'); bm=[]; V=[];T=[];C=[]
    pal=[(1,1,1),(.78,.87,1),(1,.92,.80),(.88,.93,1),(1,.84,.70)]
    for i in range(n):
        z=rnd.uniform(-1,1); a=rnd.uniform(0,2*math.pi); q=math.sqrt(1-z*z); p=np.array([q*math.cos(a),q*math.sin(a),z])*R; s=sz[0]+(sz[1]-sz[0])*rnd.random()**5; b=len(V)
        for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)): V.append(p+np.array(d)*s)
        F=((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)); T+=[[b+x for x in f] for f in F]; C+=[pal[rnd.randrange(5)]]*8
    me=bpy.data.meshes.new('stars'); me.from_pydata([tuple(v) for v in V],[],T)
    for i,c in enumerate(pal): m=mat(f'star{i}',c,0,1,emit=1.4+.5*(i%2)); me.materials.append(m)
    me.polygons.foreach_set('material_index',[pal.index(c) for c in C]); o=bpy.data.objects.new('stars',me); link(o,g); o.visible_shadow=False
    for a in('visible_glossy','visible_diffuse'): 
        try: setattr(o,a,False)
        except Exception: pass
    return g
def camera(lens=70):
    c=bpy.data.cameras.new('cam'); c.lens=lens; c.sensor_width=36; c.clip_start=.02; c.clip_end=200; o=bpy.data.objects.new('cam',c); link(o); bpy.context.scene.camera=o; return o
def look(cam,pos,at,roll=0):
    pos,at=Vector(pos),Vector(at); cam.location=pos; q=(at-pos).to_track_quat('-Z','Y'); cam.rotation_mode='QUATERNION'; cam.rotation_quaternion=q@Matrix.Rotation(roll,4,'Z').to_quaternion()
def orbit(at,dist,az,el):
    a,e=math.radians(az),math.radians(el); return Vector(at)+dist*Vector((math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)))
def root(): return empty('ROOT',None,Matrix.Scale(U,4))
