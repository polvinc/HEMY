"""pictures of the option "clear doors" SB-31 of HEMY v2.1. First the shapes, with the clear doors in place of the doors SB-05: CLEAR=1 ONLY=mount OUT=HEMY_WORK/clear, mesh_from_freecad.py. Then
Q=.5 SPP=32 MOUNT=HEMY_WORK/clear/mount.npz Blender -b -P clear_doors.py -- sides dark apart part ; then  python3 clear_doors.py  puts the backgrounds and the names, and writes the files of the pages."""
import sys, os
try: import bpy
except ImportError: bpy=None
if bpy is None:
    from lab2 import *
    W='HEMY_REPO/hemy-v2.1/pictures/'; A=sys.argv[1:] or ['sides','dark','apart','part']
    if 'sides' in A:
        i,_,_=load('clear~my'); j,_,_=load('clear~py'); o=back(i.width+j.width,i.height); o.alpha_composite(i,(0,0)); o.alpha_composite(j,(i.width,0)); save(o,W+'clear-doors.jpg',1600,(0,round(o.height*.03),o.width,round(o.height*.985)))
    if 'dark' in A:
        i,_,_=load('clear~dark'); o=back(*i.size,(64,72,84),(12,14,18)); o.alpha_composite(i); save(o,W+'clear-doors-dark.jpg',1600)
    if 'apart' in A:
        i,_,w=load('clear~apart'); o=i.copy(); d=ImageDraw.Draw(o); k=w/1440      # places read on the picture, for 1440 of width
        for q,at,t in (((700,686),(745,850),'O-ring 135 x 2, the same as on SB-05'),((459,216),(500,140),'SB-31, clear polycarbonate, 6 mm'),((299,703),(265,850),'16 washers, 7 x 0.5'),((150,273),(240,60),'16 button head screws, M3x10')): name(d,(q[0]*k,q[1]*k),(at[0]*k,at[1]*k),t,k)
        save(o,W+'clear-doors-apart.jpg',min(1600,w))
    if 'part' in A: i=Image.open(D+'clear~part~.png').convert('RGBA'); i.resize((330,round(330*i.height/i.width)),Image.LANCZOS).quantize(160,method=Image.Quantize.FASTOCTREE).save(W+'parts/SB-31.png',optimize=True); print('SB-31.png',i.size)
    sys.exit()
_s=open('HEMY_WORK/src/rm.py').read(); exec(compile(_s[:_s.index("if __name__=='__main__':")],'rm','exec'))
_paint=paint
def clear(name='polycarbonate',tint=(.955,.975,.985)):
    """a clear sheet. For the lamps it is not there: without this, the inside stays dark"""
    if name in bpy.data.materials: return bpy.data.materials[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; N,L=m.node_tree.nodes,m.node_tree.links; b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(*tint,1); b.inputs['Transmission Weight'].default_value=1.; b.inputs['IOR'].default_value=1.585; b.inputs['Roughness'].default_value=0.
    t=N.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(*[x**2 for x in tint],1); p=N.new('ShaderNodeLightPath'); x=N.new('ShaderNodeMixShader'); L.new(p.outputs['Is Shadow Ray'],x.inputs[0]); L.new(b.outputs[0],x.inputs[1]); L.new(t.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs['Surface']); return m
def glass():
    for o in bpy.data.objects:
        if o.name.startswith('SB-31'): o.data.materials.clear(); o.data.materials.append(clear())
    c=bpy.context.scene.cycles; c.max_bounces=14; c.transmission_bounces=12; c.glossy_bounces=5; c.caustics_reflective=c.caustics_refractive=False; bpy.context.scene.render.film_transparent=True; c.film_transparent_glass=True
ALL=lambda n:SEALS(n) and not re.search(HIDE+'|CW |SB-28|M6x16',n); WIRES=lambda c:c['moves']!='base' and c['key']!='supply'
def strip(at,az,el,d,w,h,p,col=(1,1,1)):
    a,e=math.radians(az),math.radians(el); o=light('AREA',(d*math.cos(a)*math.cos(e),d*math.sin(a)*math.cos(e),d*math.sin(e)),w,p,col,at=at); o.data.shape='RECTANGLE'; o.data.size=w*U; o.data.size_y=h*U; return o
def glint(at,az,el,p,shift=1.5,roll=14,w=26):
    """a narrow lamp that the door sends back to the camera (az, el): its bright band shows the sheet"""
    s=1 if az>0 else -1; o=strip(at,s*(180-abs(az)+shift),-el,1500,w,1500,p); o.rotation_euler.rotate_axis('Z',math.radians(roll)); return o
def sides():
    for nm,s,az in (('py',1,68),('my',-1,-68)):
        r=studio(1300,1250,BG); mount_(r,ALL); cables(r,WIRES); glass(); at=(0,0,58); lamps(at,az,.8); light('AREA',(0,520*s,330),200,230,at=at); strip(at,az+(62 if s>0 else -62),24,900,120,700,110); glint(at,az,10,17); camera((-8*s,0,62),az,10,1400,lens=212); shoot('clear~'+nm)
def dark():
    r=studio(2000,1500,BG,sky=.10); mount_(r,ALL); cables(r,WIRES); glass(); at=(-6,0,66); az=-62; camera((-6,0,64),az,13,1500,lens=186); glint(at,az,13,20)
    strip(at,az+42,48,1000,420,420,230,(1,.97,.93)); strip(at,az-112,18,1000,150,1100,330,(.76,.86,1)); strip(at,az+118,22,1000,150,1100,380,(1,.86,.70)); strip(at,az-38,6,1100,320,620,60,(.88,.94,1)); light('AREA',(0,-430,250),150,330,(1,.95,.88),at=at); shoot('clear~dark')
def apart():
    def mv(n):
        if re.search(r'O-ring 135 x 2 - clear door -Y',n): return (0,-38,0)
        if re.search(r'^SB-31.*-Y',n): return (0,-80,0)
    r=studio(1800,1120,BG,sky=.82); mount_(r,lambda n:ALL(n) and '- clear doors' not in n,mv); cables(r,WIRES)
    for n,me in parts(z,paint,lambda n:'- clear doors' in n):      # 32 screws and 32 washers in one object each: only the side -Y moves
        v=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); v[v[:,1]<0]+=(0,-124 if 'Washer' in n else -152,0); me.vertices.foreach_set('co',v.ravel()); me.update(); put(me,r,None,n)
    glass(); at=(0,-85,58); az=-28; lamps(at,az,.75); strip(at,az-58,20,900,160,700,90); camera((2,-76,64),az,14,1700,lens=168); glint(at,az,14,20,roll=8)
    sc=bpy.context.scene; sc.render.film_transparent=False      # a real background: behind a clear sheet, a transparent one is full of grain
    shoot('clear~apart')
def part():
    r=studio(660,480,BG,sky=.55); [put(me,r,None,n) for n,me in parts(z,paint,lambda n:n.startswith('SB-31') and '+Y' in n)]; glass(); o=next(o for o in bpy.data.objects if o.name.startswith('SB-31')); m=bpy.data.materials.new('thin'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(.30,.56,.72,1); b.inputs['Roughness'].default_value=.3; b.inputs['Alpha'].default_value=.42; o.data.materials.clear(); o.data.materials.append(m); at=(0,55,58); az=-125; lamps(at,az,.8); camera(at,az,25,1500,ortho=232); shoot('clear~part')
if __name__=='__main__':
    for a in sys.argv[sys.argv.index('--')+1:]: globals()[a]()
