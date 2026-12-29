"""film of HEMY v2.1, pictures: SCENES='axes polar' STEP=1 Blender -b -P film.py   (Eevee, 1280 x 720, 24 images a second)
times.json gives the length of each scene and the start of each sentence. Frames go to fr/<scene>/0001.png"""
import sys, os, json, math, time
_s=open('HEMY_WORK/scope/hero.py').read(); _s=_s[:_s.index("for a in sys.argv[sys.argv.index('--')+1:]")]; exec(compile(_s,'hero','exec'))
D='HEMY_WORK/film/'; RR='HEMY_WORK/'
NEWB=os.environ.get('BASE',RR+('guide/base.npz' if 'polar' in os.environ.get('SCENES','') else 'mesh/base-pic.npz')); zb=np.load(NEWB)
if os.path.exists(RR+'mesh/mount.npz'): z=np.load(RR+'mesh/mount.npz')
TM=json.load(open(D+'times.json')); FPS=24; STEP=int(os.environ.get('STEP',1)); W_,H_=1280,720
_r=open(RR+'pic/rp.py').read(); a_=_r.index("WHEEL=("); b_=_r.index("def base_only("); exec(compile(_r[a_:b_],'paint','exec'))
S01=lambda x:max(0.,min(1.,x)); ease=lambda x:(lambda u:u*u*(3-2*u))(S01(x)); mix=lambda a,b,u:a+(b-a)*u
KL=sorted([48.]+[float(l) for l in (47,52,56,60) if os.path.exists(D+f'k{l}.json')]); KJ={l:json.load(open(D+f'k{int(l)}.json')) for l in KL if l!=48.}
from mathutils import Quaternion
def kin(name,lat):
    """matrix that takes a part of the base from 48 degrees to this latitude"""
    if lat==48.: return Matrix()
    i=max(0,min(len(KL)-2,next((j for j in range(len(KL)-1) if lat<=KL[j+1]),len(KL)-2))); l0,l1=KL[i],KL[i+1]; u=(lat-l0)/(l1-l0)
    def q(l):
        if l==48.: return Quaternion(),Vector((0,0,0)),Vector((0,0,0))
        k=KJ[l].get(name)
        if not k: return Quaternion(),Vector((0,0,0)),Vector((0,0,0))
        return Matrix(k['R']).to_quaternion(),Vector(k['t']),None
    a,b=q(l0),q(l1); c=CEN.get(name,Vector((0,0,0))); pa,pb=a[0].to_matrix()@c+a[1],b[0].to_matrix()@c+b[1]; r_=a[0].slerp(b[0],u); return Matrix.Translation(pa.lerp(pb,u))@r_.to_matrix().to_4x4()@Matrix.Translation(-c)
CEN={}; GRP={n:v['g'] for n,v in next(iter(KJ.values())).items()} if KJ else {}
def group(n): n=re.sub(r'^Box: .*|^PL-E01.*','PL-P17 Electronics box',n); return GRP.get(n,'azimuth'),n
class Rig:
    def __init__(s,kind='studio',exp=.55,base=True,mount=True,scope=False,tripod=None,weight=True,drop='',pier=False,move=None,sky=.55):
        s.root=studio(W_,H_,sky=sky); sc=bpy.context.scene; sc.render.engine='BLENDER_EEVEE'; e=sc.eevee; e.taa_render_samples=int(os.environ.get('TAA',24)); e.use_raytracing=True
        try: e.ray_tracing_options.resolution_scale='2'; e.use_shadows=True; e.shadow_ray_count=1; e.shadow_step_count=4
        except Exception as x: print('eevee',x)
        sc.render.film_transparent=False; sc.render.resolution_x,sc.render.resolution_y,sc.render.resolution_percentage=W_,H_,100; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=exp; sc.render.use_persistent_data=True; world(kind)
        s.world=empty('all',s.root); s.B={}; s.az=empty('az',s.world)
        if base:
            for n,me in parts(zb,paintb,lambda n:not re.search(DROP+'|Box: .*(lead|cable of)',n)):
                g,k=group(n); CEN.setdefault(k,Vector(np.mean([v.co[:] for v in me.vertices[:400]],0).tolist())); s.B.setdefault(n,[]).append((put(me,s.world if g=='fixed' else s.az,None,n),k,g))
        s.M=empty('M',s.az); s.mb=Matrix([list(MB[0]),list(MB[1]),list(MB[2]),[0,0,0,1]]); s.M.matrix_basis=s.mb; F=s.F=dict(fix=s.M); F['RA']=empty('RA',s.M); F['DEC']=empty('DEC',F['RA']); s.P={}
        if mount:
            hid=HIDE+('' if weight else '|CW |SB-28|M6x16')+(('|'+drop) if drop else ''); full={}
            for n in z['N']:
                l=str(n).rsplit('|',2)[0]; full[l.split(' @')[0]]=MV.get(str(n).rsplit('|',1)[0].replace(' @'+l.split(' @')[-1],'') if ' @' in l else str(n).rsplit('|',1)[0])
            for n,me in parts(z,paint,lambda n:SEALS(n) and not re.search(hid,n)): s.P.setdefault(n,[]).append(put(me,F[full.get(n) or 'RA'],None,n))
        if tripod: s.T=empty('tripod',s.world,T(0,0,-200) if pier else None); put(setmesh(tripod),s.T)
        if pier: put(setmesh('ZWO_PE200_pier_extension'),s.world)
        if scope:
            for f in ('Sky-Watcher_Esprit_100ED','ZWO_ASI2600MC_Pro_camera','Bar_on_top_of_the_rings','StellarMate_Pro','ZWO_30F4_guide_scope_with_ASI120MM_Mini','Dew_heaters_and_temperature_sensor','Cables'): put(setmesh(f),F['DEC'])
            for n,c in json.load(open(S+'mesh/cables.json')).items(): line(c['line'],c['d'],F['DEC'],X('lead'))
        s.cam=None; s.shift=0.
    def pose(s,ra=0,dec=0,lat=48.,az=0.):
        s.F['RA'].matrix_basis=R(ra,(0,0,1)); s.F['DEC'].matrix_basis=R(dec,(1,0,0),(0,0,70)); s.az.matrix_basis=R(-az,(0,0,1))
        if s.B:
            for n,L in s.B.items():
                for o,k,g in L:
                    if g in('tilt','strut','alt'): o.matrix_basis=kin(k,lat)
            s.M.matrix_basis=kin('PL-B04 Tilt plate',lat)@s.mb
        else: s.M.matrix_basis=Matrix()
    def look(s,at,az,el,dist,lens,turn=1.):
        if not s.cam:
            s.cam=camera(at,az,el,dist,lens=lens); s.cam.data.clip_end=3000; s.cam.data.shift_x=s.shift; s.az0=az; s.wl=[(o,o.matrix_basis.copy()) for o in bpy.data.objects if o.name.startswith('wall')]; s.li=[(o,o.matrix_basis.copy()) for o in bpy.data.objects if o.type=='LIGHT']; s.at0=Vector(at)
        # the back and the lights follow the camera round the mount
        if s.wl:
            q=Matrix.Translation(s.at0)@Matrix.Rotation(math.radians(az-s.az0),4,'Z')@Matrix.Translation(-s.at0)
            for o,m0 in s.wl: o.matrix_basis=q@m0
            q=Matrix.Rotation(math.radians((az-s.az0)*turn),4,'Z')
            for o,m0 in s.li: o.matrix_basis=q@m0
        o=s.cam; a,e=math.radians(az),math.radians(el); d=Vector((math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e))); o.location=(Vector(at)+d*dist)*U; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o.data.lens=lens
def lit(C,az,k=1.,d=1100,w=1.):
    strip(C,az+42,46,d,460*w,460*w,430*k*(d/800)**2,(1,.985,.96)); strip(C,az-118,18,d,160*w,900*w,420*k*(d/800)**2,(.80,.89,1)); strip(C,az+122,24,d,160*w,900*w,420*k*(d/800)**2,(1,.90,.78)); strip(C,az-48,4,d,520*w,700*w,300*k*(d/800)**2,(.92,.96,1))
LIGHTW=((.42,.46,.52),(.070,.076,.088))
SC={}
def scene(f): SC[f.__name__]=f; return f
# every scene: builds, then returns a function of (t seconds, T length, at = starts of the sentences)
@scene
def open_():
    q=Rig('night',exp=.65,scope=True,tripod='ZWO_TC40_tripod',pier=True); q.shift=-.17; at=(-25,30,-105); rock(-800,-52); C=(0,0,60); az=-52
    strip(C,az+58,30,2600,1100,1100,2600,(.80,.88,1)); strip(C,az-62,10,2600,700,1500,1100,(.72,.83,1)); strip(C,az+150,14,2800,500,1700,3600,(1,.62,.36)); strip(C,az-140,40,2600,500,1400,2200,(.62,.78,1))
    def f(t,T,S): u=t/T; q.pose(mix(-40,-34,u),mix(26,32,u)); q.look((mix(-70,-40,u),30,mix(20,-20,u)),mix(-62,-48,ease(u)),-1.5,mix(4300,5400,ease(u)),70)
    return f
@scene
def axes():
    q=Rig(scope=True,tripod='ZWO_TC40_tripod',pier=True); at=(-40,20,40); az=-46; wall(az,3400,at[2]+60,*LIGHTW,at,2100); lit((-40,20,120),az,1.25,1700,1.8)
    def f(t,T,S): k=ease((t-S[0])/1.6); m=ease((t-S[0]-1.7)/1.7); v=ease((t-S[1])/(T-S[1])); q.pose(mix(-55,-15,k)+30*v,mix(0,52,m)); q.look(at,az+6*(t/T),8,3900,66)
    return f
@scene
def drive():
    q=Rig(base=False,weight=False,drop='Wires|wires|Cable of|Lead of|USB cable|Ribbon'); at=(0,0,66); az=-66; wall(az,2600,at[2]+50,*LIGHTW,at,1500); lit((0,0,70),az,.95)
    door=[o for n,L in q.P.items() if '-Y' in n and re.search('SB-05|O-ring 135|M3x8 counters',n) for o in L]; door2=[o for n,L in q.P.items() if '+Y' in n and re.search('SB-05|O-ring 135|M3x8 counters',n) for o in L]
    top=[o for n,L in q.P.items() if re.search('SB-03|GPS|andle|O-ring 38|SB-17|PW Fuse|PW Conn|Insulating|fuse board|Square nut|cradle',n) for o in L]; rear=[o for n,L in q.P.items() if re.search('SB-04|Main board|Link board|Push|C19|C16|C23|S17|SB-25|SB-29|Wi-Fi|Vent|O-ring 6|Washer 6.4|main board',n) for o in L]; ring=[o for n,L in q.P.items() if 'M4x10' in n for o in L]
    brake=[o for n,L in q.P.items() if re.search('^C15|A07|C01|C08|C12',n) for o in L]; gold=mat('brake lit',(.95,.55,.05),.2,.4)
    def f(t,T,S):
        k=ease((t-.3)/1.5); k2=ease((t-1.1)/1.6); hl=t>S[1]+.2
        for o in door: o.matrix_basis=Matrix.Translation((0,-330*k,40*k))
        for o in door2: o.matrix_basis=Matrix.Translation((0,330*k,40*k))
        for o in door+door2: o.hide_render=k>.995
        for o in top+rear+ring: o.hide_render=k2>.995
        for o in top: o.matrix_basis=Matrix.Translation((0,0,300*k2))
        for o in rear+ring: o.matrix_basis=Matrix.Translation((360*k2,0,0))
        for o in brake:
            for sl in o.material_slots: sl.link='OBJECT' if hl else 'DATA'; sl.material=gold if hl else sl.material
        q.pose(0,0); m=ease((t-S[1]+.4)/1.6); q.look(at,az+mix(0,150,m)+4*t/T,mix(14,18,m),mix(1650,1300,k2),92)
    return f
def spread(n):
    if re.search('door \\+Y|side \\+Y',n): return (0,190 if 'crew' in n else 150,0)
    if re.search('door -Y|side -Y',n): return (0,-190 if 'crew' in n else -150,0)
    if re.search('SB-04|Push button|O-ring 6|C19|Washer 6.4|Vent',n): return (190,0,0)
    if re.search('Main board|C23|C16|SB Screw M3x5 - main',n): return (145,0,0)
    if re.search('Link board|S17|SB-25|SB-29|Wi-Fi',n): return (100,0,0)
    if re.search('SB-28|CW |M6x16',n): return (250,0,0)
    if re.search('SB-03|GPS|andle|O-ring 38',n): return (0,0,130)
    if re.search('SB-17|PW Fuse|PW Conn|Insulating|fuse board|Square nut|cradle',n): return (0,-70,95)
    if re.search('A10|C20|C22|SD-02|stop plates',n): return (-190,0,0)
    if re.search('SB-23|M3x10 countersunk',n): return (-250,0,0)
    if re.search('SB-22|SB-21|12 V board|USB-C board|M2x8|Nut M2 - boards',n): return (-190,-95,0)
    if re.search('SB-10|V-ring V-80A DEC|SB-18|M3x25|Silicone',n): return (-160,0,0)
    if re.search('SB-02',n): return (-90,0,0)
    if re.search('DEC reducer|C0[237].*DEC|A08 DEC|DEC pulley|PA12, DEC|DEC motor|DEC sensor|HM.*DEC|HM-02',n): return (-45,0,25)
    if re.search('SB-11|SB-30|V-ring V-80A RA|SB-13|XT60|GX12|Fuse|PW-02|flange ring|9 x 0.8|M3x10 button|base flange|cable tube|HM-01|SB-19',n): return (0,0,-150)
    if re.search('SB-01|rain',n): return (0,0,-85)
    return (0,0,-20)
@scene
def body():
    q=Rig(base=False,weight=False,drop='Wires|wires|Cable of|Lead of|USB cable|Ribbon|covers of'); at=(0,0,62); az=-50; wall(az,3000,at[2]+50,*LIGHTW,at,1700); lit((0,0,70),az,1.05,1300,1.4)
    L=[(o,Vector(spread(n))) for n,X_ in q.P.items() for o in X_]
    def f(t,T,S):
        k=1-ease((t-1.0)/4.4)
        for o,d in L: o.matrix_basis=Matrix.Translation(d*k)
        q.pose(0,0); q.look(at,az+24*ease(t/T),mix(12,20,k),mix(1500,2500,k),104)
    return f
@scene
def cable():
    q=Rig(base=False,weight=False); at=(-5,0,62); az=-70; wall(az,3000,at[2]+50,*LIGHTW,at,1500); lit((0,0,70),az,1.,1100,1.2)
    sock=[o for n,X_ in q.P.items() if re.search('12 V board|USB-C board',n) for o in X_]
    # path of the current: from the plug of the foot, up through RA, along the body, out through DEC to the saddle
    P=[(190,60,-190),(130,48,-70),(80,42,-28),(10,38,-24),(-6,12,-26),(0,0,-20),(0,0,20),(0,0,60),(-10,0,70),(-40,0,70),(-72,0,70),(-80,-20,72),(-82,-46,72),(-83,-60,74)]
    cu=bpy.data.curves.new('glow','CURVE'); cu.dimensions='3D'; X_=np.array(P,float); sp=cu.splines.new('POLY'); Y=cr(X_,np.linspace(0,len(P)-1,200)); sp.points.add(199)
    for p_,y in zip(sp.points,Y): p_.co=(*y,1)
    cu.bevel_depth=3.2; cu.bevel_resolution=5; m=bpy.data.materials.new('glow'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.02,.0,1); b.inputs['Base Color'].default_value=(.9,.02,.0,1); b.inputs['Emission Strength'].default_value=1.1; cu.materials.append(m); g=put(cu,q.M); g.show_in_front=True
    out=re.compile('SB-0[1-5] |SB-10|SB-11'); show=re.compile('12 V board|USB-C board|XT60|andle|HM |HM-|C19|Push|C20|SB-21|SB-22'); ghost=[o for n,X2 in q.P.items() if out.search(n) for o in X2]; inner=[o for n,X2 in q.P.items() if not out.search(n) and not show.search(n) for o in X2]; mats={}; wires=[]
    def glass(m0):
        if m0.name in mats: return mats[m0.name]
        m1=m0.copy(); b1=m1.node_tree.nodes['Principled BSDF']; b1.inputs['Alpha'].default_value=.13; m1.surface_render_method='BLENDED'; mats[m0.name]=m1; return m1
    keep={o.name:[sl.material for sl in o.material_slots] for o in ghost}
    flag=[o for n,X2 in q.P.items() if re.search('HM Sensor|HM Optical|HM-0[12]',n) for o in X2]; gold=mat('sensor lit',(.1,.95,.35),.1,.4)
    def f(t,T,S):
        x=t>S[0]+1.2; h=x
        for o in inner: o.hide_render=h
        for o in ghost:
            for sl,m0 in zip(o.material_slots,keep[o.name]): sl.link='OBJECT'; sl.material=glass(m0) if x else m0
        for o in flag:
            for sl in o.material_slots:
                if t>S[2]: sl.link='OBJECT'; sl.material=gold
                else: sl.link='DATA'
        cu.bevel_factor_end=S01((t-S[0]-.6)/(S[1]-S[0]+1.4)); g.hide_render=t<S[0]+.5 or t>S[2]
        u=ease((t-S[1])/2.2); v=ease((t-S[2]-.3)/2.4); q.pose(mix(0,-60,0)+(-38*(1-v) if t>S[2] else 0),(34*(1-v) if t>S[2] else 0)); q.look((mix(10,-20,u),0,mix(48,66,u)),mix(-62,-118,u)+(60*ease((t-S[2])/2.) if t>S[2] else 0),mix(4,12,u),mix(1900,1650,u),92)
    return f
@scene
def polar():
    q=Rig(tripod='ZWO_TC40_tripod',weight=True); at=(0,-5,60); az=-124; wall(az,3000,at[2]+60,*LIGHTW,at,1600); lit((0,0,60),az,1.25,1000,1.15); mt=[o for X_ in q.P.values() for o in X_]
    tube=primitive('rod',(-87-R0-14,0,-150),(-87-R0-14,0,300),R0,spec=('tube',(.86,.87,.90),0.,.35),parent=q.F['DEC']); bar=primitive('box',(-101,-22,-110,-87,22,250),spec=('bar',(.12,.12,.13),.5,.4),parent=q.F['DEC'])
    def f(t,T,S):
        up=1-ease((t-S[0]-1.2)/1.8)+ease((t-S[2]+.2)/1.6); q.M.hide_render=False
        lat=48+7*math.sin(max(0,t-S[1]-.2)*1.25)*ease((t-S[1])/.6)*(1-ease((t-S[1]-2.9)/.5)) if t<S[2] else 48+3.2*math.exp(-(t-S[2])*.75)*math.cos((t-S[2])*1.9); a=0 if t<S[1]+2.7 else 6*math.sin((t-S[1]-2.7)*1.5)*(1-ease((t-S[2]+.9)/.8)) if t<S[2] else 4.5*math.exp(-(t-S[2])*.7)*math.sin((t-S[2])*1.6)
        q.pose(0 if t<S[3] else mix(0,-90,ease((t-S[3])/1.4)),0,max(47.,lat),a); m=Matrix.Translation(Vector((0,-60,420))*(1-up)); q.M.matrix_basis=m@q.M.matrix_basis
        for o in mt: o.hide_render=up<.02
        big=t>S[3]-.05
        for o in (tube,bar): o.hide_render=not big
        w=ease((t-S[0]-1.0)/2.)*(1-ease((t-S[2])/1.8)); v=ease((t-S[3])/1.5); q.look((mix(mix(0,0,w),-70,v),mix(mix(10,-20,w),20,v),mix(mix(40,34,w),62,v)),mix(mix(-128,-124,w)+3*t/T,-93,v),mix(mix(9,20,w),2,v),mix(mix(2100,1150,w),2500,v),mix(100,118,v))
    return f
R0=119.
@scene
def end():
    q=Rig('night',exp=.65,scope=True,tripod='ZWO_TC40_tripod',pier=True); q.shift=-.17; rock(-800,-52); C=(0,0,60); az=-52
    strip(C,az+58,30,2600,1100,1100,2600,(.80,.88,1)); strip(C,az-62,10,2600,700,1500,1100,(.72,.83,1)); strip(C,az+150,14,2800,500,1700,3600,(1,.62,.36)); strip(C,az-140,40,2600,500,1400,2200,(.62,.78,1))
    def f(t,T,S): u=ease(t/T); q.pose(mix(-20,-52,u),mix(40,12,u)); q.look((-40,30,mix(60,0,u)),mix(-84,-58,u),mix(3,-1,u),mix(3300,5300,u),70)
    return f
if __name__=='__main__':
    for nm in os.environ['SCENES'].split():
        k=nm.rstrip('_'); I=TM[k]; T_l=I['T']; f=SC[nm](); os.makedirs(D+'fr/'+k,exist_ok=True); n=round(T_l*FPS); pick=[int(x) for x in os.environ['ONLY'].split(',')] if os.environ.get('ONLY') else range(int(os.environ.get('FROM',0)),n,STEP); t0=time.time(); c=0
        for i in pick:
            if i>=n: continue
            p=D+f'fr/{k}/{i:04d}.png'
            if os.environ.get('SKIP') and os.path.exists(p): continue
            f(i/FPS,T_l,I['S']); bpy.context.scene.render.filepath=p; bpy.ops.render.render(write_still=True); c+=1
        print('SCENE',k,c,'pictures',f'{(time.time()-t0)/max(c,1):.2f} s each',flush=True)
