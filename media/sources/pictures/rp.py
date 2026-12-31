"""pictures of the Polar Base for the pages: BASE=<npz> Q=.5 SPP=32 Blender -b -P rp.py -- hero overview motions exploded"""
import sys, os
_s=open('HEMY_WORK/scope/hero.py').read(); _s=_s[:_s.index("for a in sys.argv[sys.argv.index('--')+1:]")]; exec(compile(_s,'hero','exec'))
OUT='HEMY_WORK/pic/out/'; os.makedirs(OUT,exist_ok=True)
zb=np.load(os.environ.get('BASE','HEMY_WORK/mesh/base-pic.npz')); CAB=[c for c in CAB if c['moves']!='base']; z=np.load('HEMY_WORK/mesh/mount.npz')
WHEEL=('wheel alu',(.62,.64,.67),1.,.28); MACH=('graphite base',(.36,.375,.40),.8,.34); PRINT=('print black',(.16,.16,.175),0.,.58); BELT=('belt',(.05,.05,.055),0.,.7); PCB=('pcb',(.03,.22,.12),.0,.4)
_pb=paintb
def paintb(n,s,c):
    if re.search('PL-B0',n): return MACH if 'B07' not in n else ('red hero',(.74,.045,.06),.75,.30)
    if re.search('PL-P',n): return PRINT
    if re.search('wheel|ulley',n): return WHEEL
    if re.search('elt',n): return BELT
    if re.search('PTFE',n): return ('ptfe',(.66,.58,.42),0.,.5)
    if re.search('Bush',n): return ('bush',(.62,.45,.24),.8,.4)
    if re.search('ERB',n) and c[0]<.3: return PCB
    if re.search('^Lead of|^Cable of the Polar|Box: .*lead',n): return ('lead black',(.05,.05,.055),0.,.5)
    return _pb(n,s,c)
DROP='Box: (tie|bent|screw|link|motor plug|green)'; HOOD='|PL-P19|PL-K29|PL-K30|PL-K31'; ZT=UPZ=-41.3          # under side of the riser plate = top of the tripod
def base_only(w,h,sel=lambda n:not re.search(DROP,n),move=lambda n:None,exp=.2):
    r0=studio(w,h,sky=.3); sc=bpy.context.scene; sc.render.film_transparent=False; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=exp; sc.cycles.max_bounces=6; world('studio')
    for n,me in parts(zb,paintb,sel): d=move(n); put(me,r0,T(*d) if d else None,n)
    return r0
LIGHT=((.42,.46,.52),(.070,.076,.088))
def lit(C,az,k=1.):
    strip(C,az+42,46,800,460,460,430*k,(1,.985,.96)); strip(C,az-118,18,800,160,900,420*k,(.80,.89,1)); strip(C,az+122,24,800,160,900,420*k,(1,.90,.78)); strip(C,az-48,4,850,520,700,420*k,(.92,.96,1)); strip(C,az+5,75,900,500,300,160*k)
def hero():
    base_only(2400,1700,exp=.75); at=(-4,-32,22); az=-122; camera(at,az,18,1100,lens=100); wall(az,2600,at[2]+50,*LIGHT,at,1300); lit((0,-10,40),az); dof((-20,-60,30),4.); shoot('hero')
def front():
    r,F=begin(2400,1200,'night',exp=.95,ra=-38,dec=30,pier=True); at=(-20,25,52); az=-52; camera(at,az,-1.5,6300,lens=100); bpy.context.scene.camera.data.clip_end=3000; rock(-800,az); C=(0,0,60)
    strip(C,az+58,30,2600,1100,1100,3600,(.80,.88,1)); strip(C,az-62,10,2600,700,1500,2600,(.72,.83,1)); strip(C,az+150,14,2800,500,1700,3600,(1,.62,.36)); strip(C,az-140,40,2600,500,1400,2200,(.62,.78,1)); strip((0,3500,-800),az+180,75,5200,7000,5000,2600,(.52,.60,.95)); shoot('front')
def tryview():
    for az,el in((-128,22),(-52,24),(-160,15),(128,24)):
        base_only(1000,800); at=(-2,-16,28); camera(at,az,el,1100,lens=138); wall(az,2600,at[2]+50,*LIGHT,at,1300); lit((0,-10,40),az); shoot('t_%d'%az)

# ---- light pictures with numbers, for the pages
def clear(name='clear hood',k=.62,base=.13):
    """the hood as smoked glass: you see the wheels and the motors through it"""
    if name in bpy.data.materials: return bpy.data.materials[name]
    m=mat(name,(.10,.12,.15),0.,.25); N,L=m.node_tree.nodes,m.node_tree.links; b=N['Principled BSDF']; out=[q for q in N if q.type=='OUTPUT_MATERIAL'][0]; lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; pw=N.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2.4; L.new(lw.outputs['Facing'],pw.inputs[0]); ma=N.new('ShaderNodeMath'); ma.operation='MULTIPLY_ADD'; ma.inputs[1].default_value=k; ma.inputs[2].default_value=base; L.new(pw.outputs[0],ma.inputs[0]); t=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); L.new(ma.outputs[0],x.inputs[0]); L.new(t.outputs[0],x.inputs[1]); L.new(b.outputs[0],x.inputs[2]); L.new(x.outputs[0],out.inputs['Surface']); return m
def light_base(w,h,sel=lambda n:not re.search(DROP,n),move=lambda n:None,src=None,see=False):
    global zb
    r=studio(w,h,('#F6F8FA','#D5DEE6'),sky=.75); keep=zb
    if src is not None: zb=np.load(src)
    try:
        for n,me in parts(zb,paintb,sel):
            if see and 'PL-P19' in n: me.materials.clear(); me.materials.append(clear())
            d=move(n); put(me,r,T(*d) if d else None,n)
    finally: zb=keep
    return r
def lamps(at,az,p=1.):
    a=math.radians(az); q=lambda da,d,z_:(d*math.cos(a+da),d*math.sin(a+da),z_)
    light('AREA',q(.7,520,520),420,230*p,at=at); light('AREA',q(-1.0,620,260),500,120*p,(.93,.96,1),at=at); light('AREA',q(2.6,500,420),380,120*p,at=at)
def overview():
    r=light_base(1250,1150,see=True); at=(-6,-18,10); lamps(at,-128); camera(at,-128,22,1100,lens=124); ground(ZT)
    shoot('overview~a',dict(azwheel=pixel((-60,-38,20)),altwheel=pixel((-8,-52,47)),altmotor=pixel((18,-122,14)),azmotor=pixel((-22,-108,27)),box=pixel((-32,-75,-20)),riser=pixel((-45,-10,-36)),cheek=pixel((-40,20,38)),plate7=pixel((-49,-60,40)),yoke=pixel((-32,-62,62)),bar=pixel((0,-28,99)),usb=pixel((20,-75,-23))))
    r=light_base(1250,1150); at=(-6,-14,16); lamps(at,128); camera(at,128,24,1100,lens=122); ground(ZT)
    shoot('overview~b',dict(tilt=pixel((5,18,72)),tripod=pixel((40,38,3)),azplate=pixel((-30,33,14)),springs=pixel((0,28,24)),cheek=pixel((-40,30,30)),hood=pixel((-76,-80,40)),column=pixel((-40,27,-16))))
def motions():
    for nm,src in (('30','b30.npz'),('48',None),('60','b60.npz')):
        f=src and 'HEMY_WORK/pic/'+src
        r=light_base(900,1000,sel=lambda n:not re.search(DROP+'|^Lead of|^Cable of|Box: .*(lead|cable)',n),src=f,see=True); at=(0,-22,14); lamps(at,180); camera(at,180,4,1100,lens=128); ground(ZT); shoot('motions~'+nm,dict(pivot=pixel((-45,27,47)),top=pixel((0,-20,95))))
def turn():
    r=light_base(1000,1000,sel=lambda n:not re.search(DROP+'|^Lead of|^Cable of|PL-P17|PL-P18|PL-E',n),see=True); at=(0,-16,20); lamps(at,-90); camera(at,-90.01,89,1100,lens=128); shoot('motions~top',dict(c=pixel((0,0,30))))
def exploded():
    def mv(n):
        z_=0;x=0;y=0
        if re.search('PL-B01',n): z_=-70
        elif re.search('inner [123]|PL-H23 .*inner',n): z_=-28
        elif re.search('PTFE sheet',n): z_=-48
        elif re.search('hold-down|Hold-down|PL-H04|PL-H13 PTFE disc',n): z_=-150 if False else 34
        elif re.search('PL-B02|outer',n): z_=-22
        elif re.search('Foot screw',n): z_=-108
        elif re.search('cheek 1|PL-B03 Cheek west|pivot W|PL-H44.* W|PL-H45.* W|PL-H46.* W|PL-H07 .*W |PL-H08 .*W ',n): x=-55
        elif re.search('cheek 2|PL-B03 Cheek east|pivot E|PL-H44.* E|PL-H45.* E|PL-H46.* E|PL-H07 .*E |PL-H08 .*E ',n): x=55
        elif re.search('PL-B04|PL-H05|PL-H35',n): y=25; z_=75
        elif re.search('PL-P21',n): y=-60; z_=110
        elif re.search('PL-H47 .*scale',n): y=-80; z_=110
        elif re.search('PL-P20|PL-K29 .*crown|PL-K32',n): x=-185 if 'P20' in n else -165; y=-40; z_=0 if 'P20' in n else 22
        elif re.search('PL-B06|bar|PL-H16 Lock|on top of the bar|Disc springs altitude',n): z_=110; y=-10
        elif re.search('PL-B05',n): y=-35
        elif re.search('PL-K01 Alt|PL-K02 .*alt|PL-K21|PL-K26|PL-K22|PL-K25|PL-K27',n): y=-150; x=25
        elif re.search('PL-K03 .*alt|PL-H37|PL-H48|PL-H11 .*stop|PL-P04|PL-H21|AXK0619|PL-H14|PL-H16|PL-H10',n): y=-35; z_=45
        elif re.search('PL-B07|PL-K18|PL-K19',n): x=-105; y=-60
        elif re.search('PL-K01 Az|PL-K07',n): x=-60; y=-95
        elif re.search('PL-P22|counter nut',n): x=-165; y=-40
        elif re.search('PL-H18|PL-H41|PL-H31|PL-H36|PL-H30|PL-H25|PL-K33|PL-K02 .*az',n): x=-165; y=-40
        elif re.search('PL-H26|PL-H43|PL-H28 .*nut',n): x=-10; y=-70; z_=-60
        elif re.search('column',n): z_=-205 if 'PL-H06' in n else -112 if 'PL-K28' in n else -98
        elif re.search('PL-B08',n): z_=-180
        elif re.search('PL-E08',n): z_=-112
        elif re.search('PL-P17',n): z_=-138
        elif re.search('PL-P18|PL-E11|PL-E02',n): z_=-128; y=-150
        elif re.search('PL-E01|Box',n): z_=-96; y=-150
        elif re.search('PL-E10',n): z_=-128; y=-60; x=-40
        elif re.search('PL-P19|PL-K31',n): y=-205; x=70; z_=150
        elif re.search('PL-K29',n): x=30; y=-205; z_=172
        elif re.search('PL-K30',n): x=125; y=-205; z_=150
        return (x,y,z_)
    r=light_base(1800,1500,sel=lambda n:not re.search(DROP+'|^Lead of|^Cable of',n),move=mv); at=(0,-104,8); lamps(at,-128,2.6); camera(at,-128,24,1900,lens=112); shoot('exploded')
def under(r,turn=0): put(setmesh('ZWO_TC40_tripod'),empty('tripod',r,T(0,0,ZT)@Matrix.Rotation(math.radians(turn),4,'Z')))
def clearance():
    """from the south, saddle to the west, with a large tube: nothing of the base goes beyond the face of the saddle"""
    r0=studio(1700,1250,('#F6F8FA','#D5DEE6'),sky=.75); r,F=rig(-90,0,False,weight=True,scope=False,tripod=None,gear=False); under(r); r.parent=r0; bpy.context.view_layer.update()
    glass=mat('tube',(.93,.94,.96),0.,.35); R_=119.; tube=primitive('rod',(-87-R_-14,0,-150),(-87-R_-14,0,300),R_,spec=('tube',(.93,.94,.96),0.,.35),parent=F['DEC']); primitive('box',(-101,-22,-110,-87,22,250),spec=('bar',(.12,.12,.13),.5,.4),parent=F['DEC'])
    at=(-45,20,70); lamps(at,-90,2.); camera(at,-90.01,0,2700,lens=128); shoot('clearance',dict(face=pixel((-87,0,70),F['DEC']),face0=pixel((-87,0,-30),F['DEC']),west=pixel((-73,-38,20)),tube=pixel((-87-R_-14,0,100),F['DEC']),base=pixel((0,-90,-20)),hood=pixel((-60,-120,30))))
def tripod():
    global CAB
    CAB=[]
    r0=studio(1500,1250,('#F6F8FA','#D5DEE6'),sky=.75); r,F=rig(0,0,False,weight=False,scope=False,tripod=None,hide='|'.join(['','.*']),gear=False); under(r,60); r.parent=r0; bpy.context.view_layer.update()
    at=(25,-45,-70); lamps(at,-128,2.2); camera(at,-60,50,1700,lens=82); shoot('tripod',dict(n=pixel((0,140,-60)),leg=pixel((0,-170,-90))))
if __name__=='__main__':
    for a in sys.argv[sys.argv.index('--')+1:]: globals()[a]()
