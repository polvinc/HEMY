"""six pictures of the design of HEMY v2.1 and its base: Q=.5 SPP=32 Blender -b -P design.py -- whole exploded section drive base_exploded base_section"""
import sys,os,collections
SC='HEMY_WORK/'; ME=SC+'six2/'
_s=open(SC+'scope/hero.py').read(); _s=_s[:_s.index("for a in sys.argv[sys.argv.index('--')+1:]")]; exec(compile(_s,'hero','exec'))
OUT=ME+'out/'; UP=41.2
z=np.load(ME+'mesh/mount.npz'); zb=np.load(ME+'mesh/base.npz'); CAB=json.load(open('HEMY_REPO/freecad/tools/json/cables-v2.1.json')); NW={c['label']:len(c['wires']) for c in CAB}
# which axis a part turns with, by its name
_v=collections.defaultdict(collections.Counter)
for k,v in MV.items(): _v[k.rsplit('|',1)[0]][v]+=1
MOVE={k:v.most_common(1)[0][0] for k,v in _v.items()}
WHEEL=('wheel alu',(.62,.64,.67),1.,.28); MACH=('graphite base',(.36,.375,.40),.8,.34); PRINT=('print black',(.10,.10,.112),0.,.5); BELT=('belt',(.05,.05,.055),0.,.7)
_pb=paintb
def paintb(n,s,c):
    if re.search('PL-B0',n): return MACH if 'B07' not in n else ('red hero',(.74,.045,.06),.75,.30)
    if re.search('PL-P',n): return PRINT
    if re.search('PTFE',n): return ('ptfe',(.80,.72,.55),0.,.5)
    if re.search('[Bb]ush',n): return ('bush',(.72,.48,.20),.9,.32)
    if re.search('Disc spring',n): return ('spring',(.85,.55,.18),.9,.28)
    if re.search('earing',n): return ('bearing',(.80,.70,.42),1.,.25)
    if re.search('wheel|ulley',n): return WHEEL
    if re.search('elt',n): return BELT
    return _pb(n,s,c)
_p=paint
def paint(n,s,c):
    if re.search('C04|C03',n): return BELT
    if re.search('SB-24',n): return ('print dark',(.13,.13,.145),0.,.5)
    if 'Push button' in n: return ('ring red',(.75,.04,.04),0.,.4) if s in(1,) else STEEL
    return _p(n,s,c)
def parts(z,f,sel,split=False):
    P,T_,K,N,C=(z[k] for k in 'PTKNC'); B={}
    for i,n in enumerate(N):
        l,p,q=str(n).rsplit('|',2); sp=split and not re.search('motor|Motor|oard|Push|L bracket',l); B.setdefault((l.split(' @')[0],p,q if sp else ''),[]).append((i,l,int(q)))
    k0=np.searchsorted(K,np.arange(len(N)+1)); L=[]
    for (n,p,_),ids in B.items():
        if n in NW: ids=[q for q in ids if q[2]>=NW[n]]
        ids=[q for q in ids if sel(q[1])]
        if not ids: continue
        t=np.concatenate([T_[k0[i]:k0[i+1]] for i,_,_ in ids]); ix=np.concatenate([np.full(k0[i+1]-k0[i],j) for j,(i,_,_) in enumerate(ids)]); Q_=[f(l,s,C[i]) for i,l,s in ids]; U_=list(dict.fromkeys(Q_)); m=np.array([U_.index(s) for s in Q_])[ix]; q,inv=np.unique(t,return_inverse=True); L.append((n,build(n,P[q],inv.reshape(-1,3),[mat(*s) for s in U_],m)))
    return L
def mid(me): a=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',a); a=a.reshape(-1,3); return (a.min(0)+a.max(0))/2
def paint_sec(n,s,c):
    for k,q in (('SB-0[123]',('s plate',(.50,.53,.57),.9,.35)),('SB-04|SB-28',('red hero',(.74,.045,.06),.75,.30)),('SB-10',('s saddle',(.13,.30,.56),.7,.35)),('SB-11',('s flange',(.13,.30,.56),.7,.35)),('C06.*output',('s out',(.86,.40,.08),.8,.3)),('C06.*body',('s body',(.80,.62,.24),.9,.3)),('C06.*wave',('s wave',(.10,.52,.46),.8,.3)),('SB-24',('s pul',(.44,.26,.62),0.,.45)),('SB-(18|2|19|30|13|17)|PW-02|HM-0',('s print',(.24,.25,.28),0.,.5)),('A0[78]|A10|SD-02',('s supp',(.36,.40,.46),.8,.35)),('ring|C0[34]',BELT)):
        if re.match(k,n) or k=='ring|C0[34]' and re.search('O-ring|V-ring|C03|C04',n): return q
    return paint(n,s,c)
def paintb_sec(n,s,c):
    for k,q in (('PL-B01',('b1',(.13,.30,.56),.7,.35)),('PL-B08',('b8',(.50,.53,.57),.9,.35)),('PL-B02',('b2',(.86,.40,.08),.8,.3)),('PL-B03',('b3',(.42,.45,.50),.8,.35)),('PL-B04',('b4',(.74,.045,.06),.75,.30)),('PL-B05',('b5',(.10,.52,.46),.8,.3)),('PL-B06',('b6',(.80,.62,.24),.9,.3)),('PL-H37',('wh',(.44,.26,.62),.6,.35)),('PL-P',('bp',(.24,.25,.28),0.,.5))):
        if n.startswith(k): return q
    return paintb(n,s,c)
GLASS=('glassy',(.55,.75,.95),0.,.12)
def glass(name='xray',k=.42,base=.012,col=(.30,.62,1.),p=2.6,em=.9):
    """x-ray look: nearly nothing where the face looks at you, a glowing edge where it turns away"""
    if name in bpy.data.materials: return bpy.data.materials[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; N,L=m.node_tree.nodes,m.node_tree.links; N.clear(); lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; pw=N.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=p; L.new(lw.outputs['Facing'],pw.inputs[0]); ma=N.new('ShaderNodeMath'); ma.operation='MULTIPLY_ADD'; ma.inputs[1].default_value=k; ma.inputs[2].default_value=base; L.new(pw.outputs[0],ma.inputs[0])
    e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=em; t=N.new('ShaderNodeBsdfTransparent'); x=N.new('ShaderNodeMixShader'); L.new(ma.outputs[0],x.inputs[0]); L.new(t.outputs[0],x.inputs[1]); L.new(e.outputs[0],x.inputs[2]); o=N.new('ShaderNodeOutputMaterial'); L.new(x.outputs[0],o.inputs[0]); return m
def hood(parent,off=None,see=False):
    """PL-P19 comes with the shapes of the base; here it only turns to glass or moves away"""
    for o in list(bpy.context.scene.objects):
        if 'PL-P19' in o.name:
            if see: o.data.materials.clear(); o.data.materials.append(glass())
def dark(at,az,size=1700,c0=(.27,.31,.37),c1=(.022,.025,.032),d=3200): wall(az,d,at[2]+40,c0,c1,at,size)
def rim(C,az,k=1.,D=1000):
    strip(C,az+40,50,D,520,520,330*k,(1,.985,.96)); strip(C,az-118,18,D,170,1200,420*k,(.80,.89,1)); strip(C,az+122,24,D,170,1200,520*k,(1,.90,.78)); strip(C,az-48,2,D+100,500,900,210*k,(.90,.95,1))
def start(w,h,exp=.2):
    r0=studio(w,h,sky=.3); s=bpy.context.scene; s.render.film_transparent=False; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=exp; s.cycles.max_bounces=7; s.cycles.transparent_max_bounces=90; world('studio'); return r0
NOCUT='crew|[Ss]pring|[Mm]otor|MOTOR|17H|ut M|lock nut|Lock nut|Threaded rod|asher|Spacer|spacer|shaft|oard|C23|C1[12]|C08|C15|C05|USB|XT|GX12|MR30|JST|Fuse|Optical|Handle|Main switch|tie|^Lead|^Cable|ires|Ribbon|Wi-Fi mod|antenna|HM-|ERB|C20|C22|plug|L bracket'
def section(roots,n,d,frame,keep=NOCUT,extra=''):
    """real section: everything with n.x > d (mm, in the axes of frame) is taken away, the cut faces get a flat colour and hatching. Motors, screws, shafts, boards and wires stay whole, as in a drawing"""
    bpy.context.view_layer.update(); M=frame.matrix_world; N_=(M.to_3x3()@Vector(n)).normalized(); p0=M@(Vector(n)*d); D_=N_.dot(p0); up=Vector((0,0,1)) if abs(N_.z)<.9 else Vector((1,0,0)); u=(up-N_*N_.dot(up)).normalized(); v=N_.cross(u); done={}
    for ob in list(bpy.context.scene.objects):
        if ob.type not in('MESH','CURVE') or ob.name.startswith(('wall','floor','ground')) or not ob.data.materials: continue
        q=[N_.dot(ob.matrix_world@Vector(c))-D_ for c in ob.bound_box]; lo,hi=min(q),max(q)
        if hi<=1e-5: continue
        if extra and re.search(extra,ob.name): continue
        if re.search(keep,ob.name) and 'PL-P19' not in ob.name or ob.type=='CURVE':
            if (lo+hi)/2>(hi-lo)*(.12 if ob.type!='CURVE' else .3): ob.hide_render=True
            continue
        if lo>=-1e-5: ob.hide_render=True; continue
        ob.data=ob.data.copy()
        for i,m in enumerate(ob.data.materials):
            if m.name not in done: done[m.name]=cutmat(m,N_,D_,u,v)
            ob.data.materials[i]=done[m.name]
def cutmat(m,N_,D_,u,v):
    c=m.copy(); c.name=m.name+' cut'; t=c.node_tree; N,L=t.nodes,t.links; out=[q for q in N if q.type=='OUTPUT_MATERIAL'][0]; src=out.inputs['Surface'].links[0].from_socket; g=N.new('ShaderNodeNewGeometry')
    def V(op,a,b=None):
        q=N.new('ShaderNodeVectorMath'); q.operation=op
        for i,x in enumerate((a,b)):
            if x is None: continue
            if hasattr(x,'is_output'): L.new(x,q.inputs[i])
            else: q.inputs[i].default_value=x
        return q
    def Mx(op,a,b=None,c_=None):
        q=N.new('ShaderNodeMath'); q.operation=op
        for i,x in enumerate((a,b,c_)):
            if x is None: continue
            if hasattr(x,'is_output'): L.new(x,q.inputs[i])
            else: q.inputs[i].default_value=x
        return q.outputs[0]
    nn=tuple(N_); s=Mx('SUBTRACT',V('DOT_PRODUCT',g.outputs['Position'],nn).outputs['Value'],D_); ni=V('DOT_PRODUCT',g.outputs['Incoming'],nn).outputs['Value']; k=Mx('DIVIDE',Mx('MULTIPLY',s,-1.),ni)
    sc=V('SCALE',g.outputs['Incoming']); L.new(k,sc.inputs['Scale']); P=V('ADD',g.outputs['Position'],sc.outputs[0]).outputs[0]      # point of the section plane on this ray
    oi=N.new('ShaderNodeObjectInfo'); r=oi.outputs['Random']; a=V('DOT_PRODUCT',P,tuple(u)).outputs['Value']; b=V('DOT_PRODUCT',P,tuple(v)).outputs['Value']; sg=Mx('SUBTRACT',Mx('MULTIPLY',Mx('GREATER_THAN',r,.5),2.),1.)
    w=Mx('ADD',a,Mx('MULTIPLY',b,sg)); per=Mx('MULTIPLY',Mx('MULTIPLY_ADD',Mx('FRACT',Mx('MULTIPLY',r,7.)),1.2,2.4),U*1.414); h=Mx('LESS_THAN',Mx('FRACT',Mx('DIVIDE',w,per)),.13)
    bc=c.node_tree.nodes.get('Principled BSDF'); col=np.array(bc.inputs['Base Color'].default_value[:3]) if bc else np.array([.5]*3); mx=col.max(); col=col*(.50/max(mx,.02)) if mx<.50 else col*.85; col=col*.8+.2*col.mean(); mix=N.new('ShaderNodeMix'); mix.data_type='RGBA'; mix.inputs['A'].default_value=(*col,1); mix.inputs['B'].default_value=(*(col*.22),1); L.new(h,mix.inputs['Factor'])
    em=N.new('ShaderNodeEmission'); em.inputs[1].default_value=CAP; L.new(mix.outputs['Result'],em.inputs[0]); tr=N.new('ShaderNodeBsdfTransparent')
    m1=N.new('ShaderNodeMixShader'); L.new(g.outputs['Backfacing'],m1.inputs[0]); L.new(src,m1.inputs[1]); L.new(em.outputs[0],m1.inputs[2]); m2=N.new('ShaderNodeMixShader'); L.new(Mx('GREATER_THAN',s,0.),m2.inputs[0]); L.new(m1.outputs[0],m2.inputs[1]); L.new(tr.outputs[0],m2.inputs[2]); L.new(m2.outputs[0],out.inputs['Surface']); return c
CAP=.75
def setup(ra,dec,see='',scope=True,weight=True,pier=True,tripod='ZWO_TC40_tripod',see_hood=False):
    r=empty('root'); no=lambda n:not re.search('named 91|named 111|PL-P05|^Cable of|^Lead of the (alt|azi)',n); [put(me,r,None,n) for n,me in parts(zb,paintb,no)]; hood(r,see=see_hood); m=MB; M=empty('M',r); M.matrix_basis=Matrix([list(m[0]),list(m[1]),list(m[2]),[0,0,0,1]])
    F=dict(fix=M,RA=axis('RA',M,(0,0,0),(0,0,1),ra),base=r); F['DEC']=axis('DEC',F['RA'],(0,0,70),(1,0,0),dec); drop=HIDE+('' if weight else '|CW |SB-28')
    for n,me in parts(z,paint,lambda n:SEALS(n) and not re.search(drop,n)):
        if see and re.search(see,n): me.materials.clear(); me.materials.append(glass('door',.35,.05,(.55,.78,1.),2.2,.7))
        put(me,F[MOVE.get(n,'RA')],None,n)
    cables(M,lambda c:c['key'] in('supply','flange')); cables(r,lambda c:c['moves'] in('base','lead')); cables(F['DEC'],lambda c:c['moves']=='saddle'); cables(F['RA'],lambda c:c['moves']=='body')
    if tripod: put(setmesh(tripod),empty('tripod',r,T(0,0,-UP-(200 if pier else 0))))
    if pier: put(setmesh('ZWO_PE200_pier_extension'),empty('pier',r,T(0,0,-UP)))
    if scope:
        for f in ('Sky-Watcher_Esprit_100ED','ZWO_ASI2600MC_Pro_camera','Bar_on_top_of_the_rings','StellarMate_Pro','ZWO_30F4_guide_scope_with_ASI120MM_Mini','Dew_heaters_and_temperature_sensor','Cables'): put(setmesh(f),F['DEC'])
        for n,c in json.load(open(S+'mesh/cables.json')).items(): line(c['line'],c['d'],F['DEC'],X('lead'))
    return r,F
def whole():
    r0=start(2400,1600,.35); r,F=setup(-30,18,see='SB-05|door|Door'); r.parent=r0; bpy.context.view_layer.update(); at=(-75,30,128); az=-50; camera(at,az,8,3500,lens=88); dark(at,az,2300); rim((-20,20,70),az,2.6,1250); strip((0,0,20),az+6,12,1200,500,500,520); dof((0,-45,60),4.); shoot('whole')
def exploded():
    global GRAYA
    GRAYA=('graphite light',(.50,.52,.56),.85,.36)
    src=open('HEMY_REPO/media/sources/pictures/rm.py').read(); a=src.index('    def mv(n):',src.index('def exploded')); b=src.index('    r=studio(2000',a); ns=dict(re=re); exec('\n'.join(l[4:] for l in src[a:b].split('\n')),ns); mv=ns['mv']
    r=start(2600,1700,.3); mount_(r,lambda n:SEALS(n) and not re.search(HIDE+'|CW Counterweight, 5|CW Shaft|Wires|wires|Cable of|Lead of|USB cable|Ribbon|Supply|SB-19|ring - |covers of',n),mv); at=(8,0,58); az=-52; camera(at,az,20,2500,lens=126); dark(at,az,2100); rim((0,0,60),az,4.,1300); strip((0,0,60),az+4,14,1500,800,800,520); shoot('exploded')
def section_():
    r=start(2400,1600,.45); [put(me,r,None,n) for n,me in parts(z,paint_sec,lambda n:SEALS(n) and not re.search(HIDE+'|CW Counterweight, 5|CW Shaft|Supply',n),True)]; cables(r,lambda c:c['moves']!='base' and c['moves']!='lead' and c['key']!='supply'); section(None,(0,-1,0),0.,r); at=(9,0,64); az=-80; camera(at,az,9,1700,lens=186); dark(at,az,1100); rim((0,-20,60),az,1.); strip((0,0,60),az+4,10,1100,420,420,150); shoot('section')
def drive():
    """x-ray: the structure in glass, all that drives, measures, feeds and talks in full"""
    r=start(2400,1600,.35); g=glass()
    for n,me in parts(z,paint_sec,lambda n:SEALS(n) and not re.search(HIDE+'|CW |SB-28|Supply|V-ring|O-ring|SB-19|SB Screw|SB Washer|M6x16',n),True):
        if re.search('^SB-(0|1[0137]|2[1235689]|3)|A07|A08|A10|SD-02|C20|C22|andle|S\\d\\d|crew|PW-02|SB-18',n): me.materials.clear(); me.materials.append(g)
        put(me,r,None,n)
    cables(r,lambda c:c['moves'] not in('base','lead')); at=(4,0,56); az=58; camera(at,az,17,1700,lens=165); dark(at,az,1100,(.17,.21,.27),(.012,.015,.02)); rim((0,0,60),az,1.); strip((0,0,60),az+4,10,1100,420,420,220); shoot('drive')
def base_section():
    r0=start(2400,1600,.45); r=empty('root',r0); no=lambda n:not re.search('named 91|named 111|PL-P05|^Cable of|^Lead of the (alt|azi)',n) or 'PL-H14' in n; [put(me,r,None,n) for n,me in parts(zb,paintb_sec,no,True)]; hood(r); cables(r,lambda c:c['moves'] in('base','lead')); section(None,(1,0,0),0.,r,extra='PL-K02.*bore 5(?!.*001)|PL-K01 Motor NEMA 17 with its socket$|PL-K2[1-7]|PL-K03.*alt|ERB V|ERB green'); at=(0,-40,36); az=12; camera(at,az,12,1060,lens=140); dark(at,az,900); rim((0,-30,30),az,.8); strip((0,-30,30),az-22,16,900,500,500,260); shoot('base_section')
def section_light():
    """the same section for the page of the base: square to the view, light ground, places for the names"""
    global CAP
    CAP=1.55; r=studio(2400,1700,('#F6F8FA','#D5DEE6'),sky=.95); no=lambda n:not re.search('named 91|named 111|PL-P05|^Cable of|^Lead of the (alt|azi)',n) or 'PL-H14' in n; [put(me,r,None,n) for n,me in parts(zb,paintb_sec,no,True)]; section(None,(1,0,0),0.,r,extra='PL-K02.*bore 5(?!.*001)|PL-K01 Motor NEMA 17 with its socket$|PL-K2[1-7]|PL-K03.*alt|ERB V|ERB green'); at=(0,-36,30); camera(at,6,5,1500,lens=205)
    for p,k,z_ in (((420,-420,420),230,420),((560,260,200),130,520),((500,-60,-80),60,420)): light('AREA',p,z_,k*1.5,(1,1,1),at=at)
    shoot('section_light',dict(bar=pixel((0,-21,95)),nut=pixel((0,-26.5,86)),rod=pixel((0,-31,77)),yoke=pixel((0,-33,57)),plate=pixel((0,18,68)),wheel=pixel((0,-55,45)),spring=pixel((0,-42,51)),motor=pixel((20,-105,22)),hood=pixel((0,-117,48)),azp=pixel((0,28,14)),trip=pixel((0,30,3)),bear=pixel((0,16,13)),spacer=pixel((40,27,-20)),riser=pixel((0,-6,-42)),drawer=pixel((0,-60,-34)),board=pixel((0,-22,-33)),screw=pixel((0,-43,20)),pivot=pixel((40,42,48))))
def mvb(n,c):
    x,y,h=c; sx=1 if x>0 else -1; q=lambda k,o=(0,0,0):(o[0],o[1]+.30*k*.72,o[2]+.954*k*.72); RAx=lambda k,o=(0,42,48):(o[0],o[1]+.669*k,o[2]+.743*k); S_=(0,-60,26)
    if 'PL-P21' in n: return q(150,(0,-98,26))                      # the latitude scale and its two screws, south of the bar
    if 'PL-H47' in n and h>60: return q(150,(0,-128,26))
    if 'PL-P20' in n: return (-268,0,0)                              # the azimuth crown, outside the head of its screw
    if 'PL-K32' in n or 'PL-K29' in n and '×2' not in n: return (-268,0,24 if 'K32' in n else 40)
    if 'PL-P16' in n: return q(124,S_)
    if re.search('PL-P19|PL-K29|PL-K30|PL-K31',n): return (20,-255,-40)
    T_=[('feet of the columns',(0,0,-228)),('PL-B08',(0,0,-196)),('PL-E08',(0,0,-128)),('PL-P17',(0,0,-150)),('PL-P18',(0,-150,-158)),('board',(0,-150,-122)),('green plug|motor socket|socket strip',(0,-150,-102)),('PL-E02',(0,-195,-158)),('PL-E1',(-35,-150,-158)),('plastic',(0,-150,-90)),('tie',(0,-175,-138)),('PL-K28',(0,0,-104)),('PL-H11.*×4',(0,0,-86)),
        ('PL-B01',(0,0,-72)),('PL-H43|PL-H26',(0,-45,-72)),('clamp$',(0,-75,-72)),('clamp ',(sx*62,55,0)),('PTFE sheet',(0,0,-46)),('inner ring',(0,0,-30)),('outer ring',(0,0,-16)),('PL-B02',(0,0,-4)),('PTFE disc',(0,0,14)),('PL-H04',(0,0,20)),('PL-H12.*hold',(0,0,27+(h-20)*4)),('PL-H11.*×3',(0,0,38)),('hold-down',(0,0,62)),('feet of the cheeks',(sx*62,0,-48)),
        ('PL-H45',(sx*30,0,0)),('PL-H46',(sx*48,0,0)),('PL-B03',(sx*62,0,0)),('PL-H44',(sx*98,0,0)),('PL-B04',RAx(20)),('PL-H05|PL-H35',RAx(-28)),
        ('PL-B05',(0,-60,18)),('PL-H37',q(38,S_)),('PL-P04',q(54,S_)),('PL-H48',q(54,(0,-20,26))),('PL-H21',q(66,S_)),('PL-H12.*wheel',q(74+(h-65)*6,S_)),('PL-H14',q(118,S_)),('PL-B06',q(150,S_)),('PL-H10',q(132,S_)),('PL-H16',q(166 if h>60 else 0,S_)),('PL-H11',q(158,S_)),
        ('altitude motor|PL-K21|PL-K01 Motor NEMA 17 with its socket$|bore 5',(48,-150,10)),('PL-K03.*alt',(20,-105,62)),('PL-K07',(-150,-70,0)),('PL-K01',(-72,-110,-25)),('PL-B07',(-112,-70,0)),('PL-K18',(-92,-35,0)),('PL-K19',(-150,-35,0)),('PL-H31',(28,0,0)),('PL-H25',(10,0,0)),('PL-H30',(-5,0,0)),('PL-H24',(-105,0,0)),('PL-H36',(-125,0,0)),('PL-H41',(-165,0,0)),('PL-H18',(-235,0,0)),('PL-K33',(-190,-60,0)),('PL-K02',(-205,-75,0))]
    if re.search('PL-P22|PL-H49|PL-H50|counter nut',n): return (18,0,0)      # the counter nut, between the lock nut and the barrel nut
    if 'PL-H15' in n: return q(18 if h<55 else 90,S_)
    if 'PL-H42' in n or 'PL-H47' in n: return (0,0,-4 if math.hypot(x,y)<12 else -38)
    if 'PL-H07' in n or 'PL-H08' in n: return (sx*(88 if 'H07' in n else 108),0,0) if h<60 else q(150,(sx*(26 if 'H07' in n else 42),-60,26))
    if 'PL-H21' in n: return q(66,S_)
    for k,o in T_:
        if re.search(k,n): return o
    print('NO MOVE',n); return (0,0,0)
def base_exploded():
    global MACH
    MACH=('graphite light b',(.50,.52,.56),.85,.36)
    r=start(2600,1800,.35); no=lambda n:not re.search('PL-P05|^Cable of|^Lead of',n)
    for n,me in parts(zb,paintb,no,True): put(me,r,T(*mvb(n,mid(me).tolist())),n)
    at=(-30,-105,2); az=-132; camera(at,az,20,2700,lens=122); dark(at,az,1900); rim((0,-80,0),az,3.4,1200); strip((0,-80,0),az+4,12,1500,700,700,420); shoot('base_exploded')
for a in sys.argv[sys.argv.index('--')+1:]: dict(whole=whole,exploded=exploded,section=section_,drive=drive,base_section=base_section,base_exploded=base_exploded,section_light=section_light)[a]()
