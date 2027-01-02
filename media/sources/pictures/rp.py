"""pictures of the Polar Base for the pages: BASE=<npz> Q=.5 SPP=32 Blender -b -P rp.py -- hero overview motions exploded"""
import sys, os
HERE=os.path.dirname(os.path.abspath(__file__))+'/'; _s=open(HERE+'hero.py').read(); _s=_s[:_s.index("for a in sys.argv[sys.argv.index('--')+1:]")]; exec(compile(_s,'hero','exec'))
OUT='HEMY_WORK/pic/out/'; os.makedirs(OUT,exist_ok=True)
zb=np.load(os.environ.get('BASE','HEMY_WORK/mesh/base-pic.npz')); CAB=[c for c in CAB if c['moves']!='base']; NW={k:v for k,v in NW.items() if not re.match('Cable of the Polar|Lead of the a',k)}      # these three cables come whole, with the shapes of the base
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
DROP='Box: (tie|bent|screw|link|motor plug|green)'; HOOD='|PL-P19|PL-K29|PL-K30|PL-K31'; ZT=UPZ          # top of the tripod
def base_only(w,h,sel=lambda n:not re.search(DROP,n),move=lambda n:None,exp=.2):
    r0=studio(w,h,sky=.3); sc=bpy.context.scene; sc.render.film_transparent=False; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=exp; sc.cycles.max_bounces=6; world('studio')
    for n,me in parts(zb,paintb,sel): d=move(n); put(me,r0,T(*d) if d else None,n)
    return r0
LIGHT=((.42,.46,.52),(.070,.076,.088))
def lit(C,az,k=1.):
    strip(C,az+42,46,800,460,460,430*k,(1,.985,.96)); strip(C,az-118,18,800,160,900,420*k,(.80,.89,1)); strip(C,az+122,24,800,160,900,420*k,(1,.90,.78)); strip(C,az-48,4,850,520,700,420*k,(.92,.96,1)); strip(C,az+5,75,900,500,300,160*k)
def hero():
    """from the south-east: the hood, and the electronics box with its switch"""
    base_only(2400,1700,exp=.75); at=(0,-42,26); az=-50; camera(at,az,17,1100,lens=108); wall(az,2600,at[2]+50,*LIGHT,at,1300); lit((0,-10,40),az); dof((40,-70,30),4.); shoot('hero')
def front():
    r,F=begin(2400,1200,'night',exp=.95,ra=-38,dec=30,pier=True); at=(-20,25,52); az=-52; camera(at,az,-1.5,6300,lens=100); bpy.context.scene.camera.data.clip_end=3000; rock(-800,az); C=(0,0,60)
    strip(C,az+58,30,2600,1100,1100,3600,(.80,.88,1)); strip(C,az-62,10,2600,700,1500,2600,(.72,.83,1)); strip(C,az+150,14,2800,500,1700,3600,(1,.62,.36)); strip(C,az-140,40,2600,500,1400,2200,(.62,.78,1)); strip((0,3500,-800),az+180,75,5200,7000,5000,2600,(.52,.60,.95)); shoot('front')
def tryview():
    for az,el in((-128,22),(-52,24),(-20,18),(40,22),(-90,6),(128,24)):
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
def seen(**L):
    """for each word: a point of these parts that the eye really sees, in pixels; None when they are hidden"""
    from bpy_extras.object_utils import world_to_camera_view as w2c
    sc=bpy.context.scene; bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); eye=sc.camera.matrix_world.translation; W_,H_=sc.render.resolution_x/Q,sc.render.resolution_y/Q; o_={}
    for k,rx in L.items():
        best=[]
        for o in sc.objects:
            if o.type!='MESH' or not re.search(rx,o.name) or o.name=='floor': continue
            me=o.data; n=len(me.polygons)
            for i in range(0,n,max(1,n//400)):
                p=me.polygons[i]; q=o.matrix_world@p.center; v=q-eye; hit,loc,_,_,ob,_=sc.ray_cast(dg,eye,v.normalized(),distance=v.length+.02)
                if hit and ob and ob.name==o.name and (loc-q).length<.02: c=w2c(sc,sc.camera,q); best.append((c.x*W_,(1-c.y)*H_,p.area))
        if not best: print('NOT SEEN',k,rx,flush=True); o_[k]=None; continue
        a=np.array(best); m=np.average(a[:,:2],axis=0,weights=a[:,2]+1e-9); o_[k]=a[int(np.argmin(np.hypot(*(a[:,:2]-m).T))),:2].round(1).tolist()
    return o_
def overview():
    r=light_base(1250,1150,see=True); at=(-2,-46,30); lamps(at,-128); camera(at,-128,22,1100,lens=124); ground(ZT)
    for o in bpy.context.scene.objects: o.hide_viewport='PL-P19' in o.name      # the eye goes through the glass
    q=seen(azwheel='PL-H41|PL-P20',altwheel='PL-H37',altmotor='PL-K01 Alt',azmotor='PL-K01 Az',cheek='PL-B03 Cheek west',yoke='PL-B05',bar='PL-B06',scale='PL-P21')
    for o in bpy.context.scene.objects: o.hide_viewport=False
    shoot('overview~a',q)
    r=light_base(1250,1150); at=(8,-30,34); lamps(at,38); camera(at,38,24,1100,lens=122); ground(ZT)
    shoot('overview~b',seen(tilt='PL-B04',tripod='PL-B01',azplate='PL-B02',springs='PL-H12 .*no [13]',needle='PL-H51',box='PL-P17',hood='PL-P19',cheek='PL-B03 Cheek east'))
def motions():
    for nm,src in (('30','b30.5.npz'),('48',None),('60','b60.5.npz')):
        f=src and 'HEMY_WORK/guide/'+src
        r=light_base(900,1000,sel=lambda n:not re.search(DROP+'|^Lead of|^Cable of|Box: .*(lead|cable)',n),src=f,see=True); at=(0,-50,36); lamps(at,180); camera(at,180,4,1100,lens=128); ground(ZT); shoot('motions~'+nm,dict(pivot=pixel((-45,9,47)),top=pixel((0,-46,105))))
def turn():
    r=light_base(1000,1000,sel=lambda n:not re.search(DROP+'|^Lead of|^Cable of|PL-E12|PL-E13',n),see=True); at=(0,-46,20); lamps(at,-90); camera(at,-90.01,89,1100,lens=128); shoot('motions~top',dict(c=pixel((0,0,30))))
MOVES=[('PL-H43|PL-H26|PL-H28 .*nut',(0,-34,-112)),('PL-B01',(0,0,-112)),('PL-H51 .*lower',(0,0,-88)),('PL-H51 .*cage',(0,0,-72)),('PL-H51 .*upper',(0,0,-56)),('PL-H23|PL-H42|PL-H47 .*(inner|outer)',(0,0,-34)),('PL-B02',(0,0,0)),('PL-H06 .* W',(-62,0,-30)),('PL-H06 .* E',(62,0,-30)),
    ('PL-H13',(0,0,16)),('PL-H04',(0,0,24)),('PL-H12 .*hold',(0,0,36)),('PL-H11 .*hold',(0,0,46)),('PL-H03|PL-H19',(0,0,60)),
    ('PL-P22|PL-H49 .*counter|PL-H50|PL-H08 .*counter|PL-H25 .*counter',(-96,-20,-60)),('PL-H18',(-286,0,0)),('PL-P20|PL-K29 .*crown|PL-K32',(-250,0,0)),('PL-H41',(-206,0,0)),('PL-H36',(-168,0,0)),('PL-H24',(-152,0,0)),('PL-H30|PL-H25|PL-H31',(-112,0,0)),
    ('PL-B07|PL-K19 .*no|PL-K18',(-128,-60,-20)),('PL-K33|PL-K02 .*az',(-190,-90,-30)),('PL-K01 Az|PL-K07',(-70,-90,-44)),
    ('PL-B03 Cheek west',(-62,0,0)),('PL-B03 Cheek east',(62,0,0)),('PL-H45 .* W',(-44,0,0)),('PL-H45 .* E',(44,0,0)),('PL-H46 .* W',(-80,0,0)),('PL-H46 .* E',(84,0,0)),('PL-H28 .* W',(-62,26,0)),('PL-H28 .* E',(62,26,0)),('PL-H44 .* W',(-104,0,0)),('PL-H44 .* E',(112,0,0)),('PL-H0[78] .*W yoke',(-98,0,0)),('PL-H0[78] .*E yoke',(98,0,0)),
    ('PL-B04|PL-H05|PL-H35|PL-H52|PL-H11 .*rim',(0,56,92)),('PL-H07 .*bar -1',(44,16,150)),('PL-H08 .*bar -1',(58,16,150)),('PL-H07 .*bar 1',(-44,16,150)),('PL-H08 .*bar 1',(-58,16,150)),('PL-B06|PL-H1[016] .*(bar)',(0,16,150)),('PL-H14|PL-H1[01] .*stop',(0,2,106)),('PL-P21|PL-H47 .*scale',(-20,-80,150)),
    ('PL-B05',(0,-66,0)),('PL-H16 Stop',(0,-76,-34)),('PL-H15 .*lower',(0,-70,14)),('PL-H37',(0,-60,40)),('PL-P04|PL-H48',(0,-54,62)),('PL-H21',(0,-50,76)),('PL-H12 .*alt',(0,-48,86)),('PL-H15 .*upper',(0,-46,96)),('PL-K03',(-30,-120,30)),
    ('PL-K01 Alt',(20,-170,-52)),('PL-K21|PL-K26|PL-K02 .*alt',(20,-162,-26)),('PL-K2[257]',(20,-120,-14)),
    ('PL-P19|PL-K29 .*hood|PL-K30',(-50,-262,-64)),
    ('PL-P18|PL-K19 .*box|PL-K34',(118,-10,-40)),('PL-E01|Box: screw',(176,-10,-40)),('PL-E02',(118,-34,-40)),('PL-P17',(234,-10,-40)),('PL-E08 .*cover',(256,-10,-40)),
    ('PL-P23|PL-E08 .*flag',(70,86,-60)),('PL-E12 .*az|PL-E13 .*az',(70,86,-22)),('PL-P24|PL-E08 .*sensor',(70,86,2)),('PL-E12 .*alt|PL-E13 .*alt',(118,36,-16)),('PL-P25|PL-H49 .*flag',(150,26,24))]
def exploded():
    miss=set()
    def mv(n):
        for rx,d in MOVES:
            if re.search(rx,n): return d
        miss.add(n); return (0,0,0)
    r=light_base(1800,1500,sel=lambda n:not re.search('Box: (?!screw)|^Lead of|^Cable of',n),move=mv); print('NO MOVE',sorted(miss)); at=(-22,-66,14); lamps(at,-52,2.6); camera(at,-52,24,1900,lens=102)
    shoot('exploded',seen(B01='PL-B01',B02='PL-B02',B03W='PL-B03 Cheek west',B03E='PL-B03 Cheek east',B04='PL-B04',B05='PL-B05',B06='PL-B06',B07='PL-B07',H51='PL-H51 .*cage',H37='PL-H37',P04='PL-P04',H41='PL-H41',P20='PL-P20',K01A='PL-K01 Alt',K01Z='PL-K01 Az',P19='PL-P19',P17='PL-P17',P18='PL-P18',E01='PL-E01',P21='PL-P21',P22='PL-P22',P23='PL-P23',P24='PL-P24',P25='PL-P25',H12='PL-H12 .*hold',E12='PL-E12'))
def under(r,turn=0): put(setmesh('ZWO_TC40_tripod'),empty('tripod',r,T(0,0,ZT)@Matrix.Rotation(math.radians(turn),4,'Z')))
def clearance():
    """from the south, saddle to the east, where the electronics box is: the tightest side. A large tube on a bar of 200 and rings of 8"""
    r0=studio(1700,1250,('#F6F8FA','#D5DEE6'),sky=.75); r,F=rig(90,0,False,weight=True,scope=False,tripod=None,gear=False); under(r); r.parent=r0; bpy.context.view_layer.update()
    R_=119.; x=-87-R_-22; primitive('rod',(x,0,-150),(x,0,300),R_,spec=('tube',(.93,.94,.96),0.,.35),parent=F['DEC']); primitive('box',(-101,-22,-30,-87,22,170),spec=('bar',(.12,.12,.13),.5,.4),parent=F['DEC'])
    for z_ in (0,130): primitive('rod',(x,0,z_-9),(x,0,z_+9),R_+8,spec=('rings',(.16,.16,.17),.4,.4),parent=F['DEC'])
    at=(45,20,70); lamps(at,-90,2.); camera(at,-90.01,0,2700,lens=128); q=seen(box='PL-P17|PL-P18',hood='PL-P19'); shoot('clearance',dict(face=pixel((-87,0,70),F['DEC']),tube=pixel((x,0,100),F['DEC']),edge=pixel((-87-22,0,-60),F['DEC']),**q))
def tripod():
    global CAB
    CAB=[]
    r0=studio(1500,1250,('#F6F8FA','#D5DEE6'),sky=.75); r,F=rig(0,0,False,weight=False,scope=False,tripod=None,hide='|'.join(['','.*']),gear=False); under(r,60); r.parent=r0; bpy.context.view_layer.update()
    at=(25,-45,-70); lamps(at,-128,2.2); camera(at,-60,50,1700,lens=82); shoot('tripod',dict(n=pixel((0,140,-60)),leg=pixel((0,-170,-90))))
if __name__=='__main__':
    for a in sys.argv[sys.argv.index('--')+1:]: globals()[a]()
