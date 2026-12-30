"""film of HEMY v2.1, pictures: SCENES='axes alt' STEP=1 blender -b -P film.py   (Eevee, 1280 x 720, 24 images a second)
times.json gives the length of each scene and the start of each sentence. Pictures go to fr/<scene>/0001.png; fr/<scene>.json holds for each picture
the angles and the points that the labels of join.py follow. The wheels, belts and screws turn as calculated by mech.py: nothing is guessed"""
import sys, os, json, math, time
ROOT=os.environ.get('ROOT','HEMY_WORK/'); D=ROOT+'film2/'; sys.path.insert(0,D)
_s=open(ROOT+'scope/hero.py').read(); _s=_s[:_s.index("for a in sys.argv[sys.argv.index('--')+1:]")]; _i=_s.index("    # stars, more of them"); _j=_s.index("GLOW,MILKY,SKY="); _b=_s[_i:_j]; _b=_b.replace('L.new(g,mw','L.new(g2,mw').replace('L.new(g,mp','L.new(g2,mp').replace('L.new(g,ns','L.new(g2,ns'); _s=_s[:_i]+"    rt=N.new('ShaderNodeVectorRotate'); rt.name='skyrot'; L.new(g,rt.inputs['Vector']); g2=rt.outputs[0]\n"+_b+_s[_j:]; exec(compile(_s,'hero','exec'))
import mech_run as MK; p_=MK.p
zb=np.load(D+'base.npz'); z=np.load(ROOT+'repo/mesh/mount.npz'); CAB=json.load(open(D+'cables-v2.1.json')); NW={c['label']:len(c['wires']) for c in CAB}; GRP=json.load(open(D+'groups.json'))
TM=json.load(open(D+os.environ.get('TIMES','times.json'))); FPS=24; STEP=int(os.environ.get('STEP',1)); W_,H_=1280,720; UZ=-41.3
_r=open(ROOT+'repo/pic/rp.py').read(); a_=_r.index("WHEEL=("); b_=_r.index("DROP='Box:"); exec(compile(_r[a_:b_],'paint','exec'))
S01=lambda x:max(0.,min(1.,x)); ease=lambda x:(lambda u:u*u*(3-2*u))(S01(x)); mix=lambda a,b,u:a+(b-a)*u
MX=lambda a:Matrix([list(map(float,r)) for r in a])
LIGHTW=((.42,.46,.52),(.070,.076,.088)); LATS=np.linspace(36.1,52.6,3000); TRN=np.array([MK.turns(q)[0] for q in LATS]); AZS=np.linspace(-6.5,6.5,2000); TRA=np.array([MK.turns(48.,q)[1] for q in AZS])
lat_of=lambda n:float(np.interp(n,TRN,LATS) if TRN[-1]>TRN[0] else np.interp(-n,-TRN,LATS)); az_of=lambda n:float(np.interp(n,TRA,AZS) if TRA[-1]>TRA[0] else np.interp(-n,-TRA,AZS))
def keys(t,K):
    """smooth path through (time, value or tuple)"""
    if t<=K[0][0]: return K[0][1]
    for (t0,a),(t1,b) in zip(K,K[1:]):
        if t<=t1: u=ease((t-t0)/(t1-t0)); return tuple(mix(x,y,u) for x,y in zip(a,b)) if isinstance(a,tuple) else mix(a,b,u)
    return K[-1][1]
def integral(K):
    """turns of a wheel from its speed: K = (time, turns a second). Returns turns(t)"""
    X=np.linspace(0,K[-1][0]+4,2400); v=np.array([keys(x,K) for x in X]); c=np.r_[0,np.cumsum((v[1:]+v[:-1])/2*np.diff(X))]; return lambda t:float(np.interp(t,X,c))
# ---------------------------------------------------------------- belts with teeth that run
class Belt:
    """closed GT2 belt round circles (x, y, number of teeth), counter-clockwise, in the plane o, e1, e2; width along e3 = e1 x e2"""
    def __init__(s,C,o,e1,e2,parent,w=6.,marks=20):
        s.o,s.e1,s.e2=(np.array(q,float) for q in(o,e1,e2)); s.e3=np.cross(s.e1,s.e2); C=[(x,y,t/math.pi) for x,y,t in C]; n=len(C); nu=[]
        for (x,y,r),(x2,y2,r2) in zip(C,C[1:]+C[:1]): d=math.hypot(x2-x,y2-y); nu.append(math.atan2(y2-y,x2-x)-math.acos((r-r2)/d))
        s.seg=[]
        for i,(x,y,r) in enumerate(C):
            a0,a1=nu[i-1],nu[i]
            while a1<a0: a1+=2*math.pi
            s.seg.append(('arc',(x,y,r,a0),r*(a1-a0))); x2,y2,r2=C[(i+1)%n]; A=(x+r*math.cos(a1),y+r*math.sin(a1)); B=(x2+r2*math.cos(a1),y2+r2*math.sin(a1)); s.seg.append(('line',(*A,*B,math.cos(a1),math.sin(a1)),math.hypot(B[0]-A[0],B[1]-A[1])))
        s.len=sum(q[2] for q in s.seg); s.n=round(s.len/2); s.k=8; N=s.n*s.k; u=(np.arange(N)%s.k)/s.k; h=np.where((u>.3)&(u<.82),-.254-.72,-.254); s.off=np.stack([h,np.full(N,.376),np.full(N,.376),h],1); s.z=np.array([-w/2,-w/2,w/2,w/2]); s.N=N
        F=[]; M=[]
        for i in range(N):
            j=(i+1)%N
            for a,b in((0,1),(1,2),(2,3),(3,0)): F.append((4*i+a,4*i+b,4*j+b,4*j+a)); M.append(1 if (a==1 or a==0 or a==2) and (i//s.k)%marks==0 and 1<=i%s.k<=5 else 0)
        me=bpy.data.meshes.new('belt'); me.from_pydata(np.zeros((4*N,3)).tolist(),[],F); me.materials.append(mat('belt run',(.075,.075,.085),0.,.62)); me.materials.append(MARKM()); me.polygons.foreach_set('material_index',M); s.ob=put(me,parent); s.shift(0.)
    def shift(s,d):
        """d mm along the belt, counter-clockwise"""
        q=(np.arange(s.N)*s.len/s.N+d)%s.len; P=np.zeros((s.N,2)); O=np.zeros((s.N,2)); a=0.
        for k,v,l in s.seg:
            m=(q>=a)&(q<a+l+1e-9); t=q[m]-a
            if k=='arc': x,y,r,a0=v; f=a0+t/r; O[m]=np.stack([np.cos(f),np.sin(f)],1); P[m]=np.array((x,y))+r*O[m]
            else: x,y,x2,y2,c,e=v; P[m]=np.array((x,y))+np.outer(t/l,(x2-x,y2-y)); O[m]=(c,e)
            a+=l
        X=P[:,None,:]+O[:,None,:]*s.off[:,:,None]; V=s.o+X[...,:1]*s.e1+X[...,1:]*s.e2+s.z[None,:,None]*s.e3; s.ob.data.vertices.foreach_set('co',V.astype('f4').ravel()); s.ob.data.update()
def MARKM(): return mat('white mark',(1.,.93,.70),0.,.45,0,.35)
def strip3(a,b,w,h,parent,e):
    """flat painted line from a to b, w wide along e, h thick"""
    a,b,e=(np.array(q,float) for q in(a,b,e)); d=b-a; n=np.cross(d,e); n/=np.linalg.norm(n); v=[a+e*w/2,a-e*w/2,b-e*w/2,b+e*w/2]; V=[q+n*h for q in v]+[q-n*h for q in v]; me=bpy.data.meshes.new('mark'); me.from_pydata([tuple(q) for q in V],[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]); me.materials.append(MARKM()); o=put(me,parent); MARKS.append((o,parent)); return o
MARKS=[]
class Spin:
    """empty that turns round the axis e3 through o"""
    def __init__(s,parent,o,e3): s.o,s.e=np.array(o,float),Vector(e3); s.ob=empty('spin',parent)
    def turn(s,n): s.ob.matrix_basis=Matrix.Translation(s.o)@Matrix.Rotation(2*math.pi*n,4,s.e)@Matrix.Translation(-s.o)
def thread(o,e,pitch):
    """steel with the lines of a thread across the axis e"""
    m=mat('thread %.2f %s'%(pitch,tuple(np.round(e,2))),(.74,.75,.77),1.,.30); N,L=m.node_tree.nodes,m.node_tree.links; tc=N.new('ShaderNodeTexCoord'); d=N.new('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; d.inputs[1].default_value=tuple(e); L.new(tc.outputs['Object'],d.inputs[0]); s=N.new('ShaderNodeMath'); s.operation='MULTIPLY'; s.inputs[1].default_value=2*math.pi/pitch; L.new(d.outputs['Value'],s.inputs[0]); q=N.new('ShaderNodeMath'); q.operation='SINE'; L.new(s.outputs[0],q.inputs[0]); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.15; r.color_ramp.elements[0].color=(.05,.05,.055,1); r.color_ramp.elements[1].position=.75; r.color_ramp.elements[1].color=(.62,.63,.65,1); a=N.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.5; a.inputs[2].default_value=.5; L.new(q.outputs[0],a.inputs[0]); L.new(a.outputs[0],r.inputs['Fac']); L.new(r.outputs['Color'],N['Principled BSDF'].inputs['Base Color']); return m
class Cable:
    """wire that bends: each piece of its length goes from one moving group to the next. K = (length from the start, group)"""
    def __init__(s,P,d,parent,m,K):
        X=np.array(P,float); s.P=cr(X,np.linspace(0,len(P)-1,min(700,len(P)*5))); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(s.P,axis=0),axis=1))]; s.K=K; L=[q[0] if q[0]>=0 else l[-1]+q[0] for q in K]; s.w=[]
        for i,(_,g) in enumerate(K):
            w=np.ones(len(l))
            if i>0: u=np.clip((l-L[i-1])/(L[i]-L[i-1]),0,1); w=np.where(l<L[i],u*u*(3-2*u),w)
            if i<len(K)-1: u=np.clip((l-L[i])/(L[i+1]-L[i]),0,1); w=np.where(l>L[i],1-u*u*(3-2*u),w)
            s.w.append(w)
        t=sum(s.w); s.w=[q/t for q in s.w]; cu=bpy.data.curves.new('w','CURVE'); cu.dimensions='3D'; s.sp=cu.splines.new('POLY'); s.sp.points.add(len(s.P)-1); cu.bevel_depth=d/2; cu.bevel_resolution=4; cu.use_fill_caps=True; cu.materials.append(m); s.sp.use_smooth=True; s.ob=put(cu,parent); s.bend({g:np.eye(4) for _,g in K})
    def bend(s,G):
        Y=sum(w[:,None]*((G[g][:3,:3]@s.P.T).T+G[g][:3,3]) for w,(_,g) in zip(s.w,s.K)); s.sp.points.foreach_set('co',np.c_[Y,np.ones(len(Y))].astype('f4').ravel()); s.ob.data.update_tag()
SA,CA=math.sin(math.radians(p_.strut(48.)[2])),math.cos(math.radians(p_.strut(48.)[2])); EW,EV=np.array((0,SA,CA)),np.array((0,CA,-SA)); OB=np.array((0,p_.Y_B,p_.Z_B))
V_ALT,DXA=float(os.environ.get('V_ALT',9+5+21.25)),p_.DX_ALT; YAM=None
def bits(z,f,sel,rx=''):
    """like parts(), but one mesh for each piece of a name with (×n): every screw flies alone"""
    P,T_,K,N_,C=(z[k] for k in 'PTKNC'); k0=np.searchsorted(K,np.arange(len(N_)+1)); B={}
    for i,n in enumerate(N_):
        l,p,q=str(n).rsplit('|',2); n0=l.split(' @')[0]
        if n0 in NW and int(q)<NW[n0] or not sel(l): continue
        B.setdefault((n0,p,q if '(×' in n0 and re.search(rx,n0) else ''),[]).append((i,l))
    for (n,p,q),ids in B.items():
        t=np.concatenate([T_[k0[i]:k0[i+1]] for i,_ in ids]); ix=np.concatenate([np.full(k0[i+1]-k0[i],j) for j,(i,_) in enumerate(ids)]); S_=[f(l,int(q or 0),C[i]) for i,l in ids]; U_=list(dict.fromkeys(S_)); m=np.array([U_.index(x) for x in S_])[ix]; v,inv=np.unique(t,return_inverse=True); yield n,build(n,P[v],inv.reshape(-1,3),[mat(*x) for x in U_],m)
def setbits(f):
    """one mesh for each part of a set of shapes (tripod, telescope...)"""
    z_=np.load(S+'mesh/'+f+'.npz'); U_=sorted(set(z_['M'].tolist())); L=[]
    for i,n in enumerate(z_['N']):
        t=z_['T'][z_['K']==i]
        if len(t): v,inv=np.unique(t,return_inverse=True); L.append((str(n),build(f+n,z_['P'][v],inv.reshape(-1,3),[X(z_['M'][i])],np.zeros(len(t),int),25)))
    return L
class Rig:
    def __init__(s,kind='studio',exp=.55,base=True,mount=True,scope=False,tripod=None,weight=True,drop='',pier=False,sky=.55,hood=True,cable=True,drive=False,split=False):
        s.split=split; s.O={}; PT=(lambda *a:bits(*a,split if isinstance(split,str) else '')) if split else parts
        s.root=studio(W_,H_,sky=sky); sc=bpy.context.scene; sc.render.engine='BLENDER_EEVEE'; e=sc.eevee; e.taa_render_samples=int(os.environ.get('TAA',24)); e.use_raytracing=True
        try: e.ray_tracing_options.resolution_scale='2'; e.use_shadows=True; e.shadow_ray_count=1; e.shadow_step_count=4
        except Exception as x: print('eevee',x)
        sc.render.film_transparent=False; sc.render.resolution_x,sc.render.resolution_y,sc.render.resolution_percentage=W_,H_,100; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=exp; sc.render.use_persistent_data=True; sc.render.image_settings.compression=15; world(kind)
        s.world=empty('all',s.root); s.B={}; s.P={}; s.base=base; s.cab=[]; s.belts=[]; s.G={g:empty('g '+g,s.world) for g in('fixed','az','tilt','yoke','rod','nut','screw')}; s.info={}; s.fades={}
        if base:
            G=s.G; s.sp=dict(aw=Spin(G['yoke'],OB,EW),ap=Spin(G['yoke'],OB+np.array((DXA,0,0))-V_ALT*EV,EW),zw=Spin(G['screw'],(0,p_.Y_AZ,p_.Z_AZ),(1,0,0)),zp=Spin(G['az'],(0,YPUL,p_.Z_AZ),(1,0,0)))
            for n,me in PT(zb,paintb,lambda n:not re.search('PL-P05|PL-K[03]3|^Lead of|^Cable of|Box: .*(lead|cable of|tie of the c)',n)):
                g=GRP.get(n,'fixed'); q=G[g]
                if re.search('PL-H37|PL-H21|PL-P04|PL-H48|Disc springs altitude',n): q=s.sp['aw'].ob
                elif 'PL-K02' in n: q=s.sp['ap' if 'altitude' in n else 'zp'].ob
                elif g=='screw': q=s.sp['zw'].ob
                if re.search('PL-H14 ',n): me.materials[0]=thread(OB,EW,1.)
                if re.search('PL-H18 ',n): me.materials[0]=thread(OB,(1,0,0),1.25)
                s.B.setdefault(n,[]).append(put(me,q,None,n))
            s.belts=[Belt([(0,0,60),(DXA,-V_ALT,16)] if False else [(0,0,60),(DXA,-V_ALT,16)],OB+p_.W_BELT*EW,(1,0,0),EV,G['yoke']),Belt([(p_.Y_AZ,p_.Z_AZ,p_.WHEEL_AZ['z']),(YPUL,p_.Z_AZ,16)],(XBELT,0,0),(0,1,0),(0,0,1),G['az'])]
            a,b=s.sp['aw'].ob,s.sp['ap'].ob; top=p_.W_PUL+10.; rad=lambda r,w,f=0.:OB+np.array((math.sin(f)*r,0,0))-math.cos(f)*r*EV+w*EW; E1=(1,0,0)
            f0=math.radians(150); E0=math.cos(f0)*np.array((1.,0,0))+math.sin(f0)*EV; strip3(rad(8.5,29.6,f0),rad(21.6,29.6,f0),2.2,.1,a,E0); strip3(rad(22.02,23.9,f0),rad(22.02,29.4,f0),2.2,.1,a,E0); strip3(rad(22.1,top-1.4,f0),rad(22.1,top+.1,f0),2.2,.1,a,E0); strip3(rad(22.1,p_.W_PUL,f0),rad(22.1,p_.W_PUL+1.5,f0),2.2,.1,a,E0)
            c=OB+np.array((DXA,0,0))-V_ALT*EV+p_.W_BELT*EW; f=lambda r,w:c-r*EV+w*EW; strip3(f(2.6,4.62),f(6.55,4.62),1.5,.1,b,E1); strip3(f(6.55,3.6),f(6.55,4.65),1.5,.1,b,E1); strip3(f(6.55,-11.4),f(6.55,-3.6),1.5,.1,b,E1)
            c=np.array((XBELT,p_.Y_AZ,p_.Z_AZ)); f=lambda r,x:c+np.array((x,0,r)); a=s.sp['zw'].ob; E2=(0,1,0); strip3(f(8.6,-72.9-XBELT),f(16.9,-72.9-XBELT),2.2,.1,a,E2); [strip3(f(17.6,x),f(17.6,x+1.5),2.2,.1,a,E2) for x in(-5.1,3.6)]
            c=np.array((XBELT,YPUL,p_.Z_AZ)); a=s.sp['zp'].ob; strip3(f(2.6,XEND[0]-.12),f(6.55,XEND[0]-.12),1.5,.1,a,E2); strip3(f(6.55,XEND[0]),f(6.55,XEND[0]+(XEND[1]-XEND[0])*.4),1.5,.1,a,E2)
            if cable:
                for c in CAB:
                    if c['key'] not in('base','base_az','base_alt') or c['key']=='base' and not mount: continue
                    for i,w in enumerate(c['wires']):
                        P=w['points']
                        if c['key']=='base':
                            if i: continue
                            K=[(0,'tilt'),(18,'tilt'),(128,'az'),(150,'az'),(-40,'fixed')]
                        else:
                            m0='yoke' if c['key']=='base_alt' else 'az'; l=sum(math.dist(x,y) for x,y in zip(P,P[1:])); near=lambda q:math.dist(q,MOTS[c['key']]); K=[(0,m0),(12,m0),(l*.62,'fixed'),(l,'fixed')] if near(P[0])<near(P[-1]) else [(0,'fixed'),(l*.38,'fixed'),(l-12,m0),(l,m0)]
                        s.cab.append(Cable(P,w['d'],s.world,mat('wire '+w['colour'],W[w['colour']],0.,.42),K))
            s.hood=[o for n,L in s.B.items() if re.search('PL-P19|PL-K29.*hood|PL-K30|PL-K31',n) for o in L]; s.show(s.hood,hood); s.cream()
        s.M=empty('M',s.G['tilt'] if base else s.world); s.mb=Matrix([list(MB[0]),list(MB[1]),list(MB[2]),[0,0,0,1]]) if base else Matrix(); s.M.matrix_basis=s.mb; F=s.F=dict(fix=s.M); F['RA']=empty('RA',s.M); F['DEC']=empty('DEC',F['RA']); s.drive=None
        if mount:
            hid=HIDE+('' if weight else '|CW |SB-28|M6x16')+(('|'+drop) if drop else '')+('|C03 DEC|C04 RA' if drive else ''); full={}
            if drive: s.drive=dict(ra=Spin(F['RA'],(0,0,0),(0,0,1)),ram=Spin(F['RA'],(*RAM,0),(0,0,1)),rab=Spin(F['RA'],(*RAB,0),(0,0,1)),dec=Spin(F['RA'],(0,0,70),(1,0,0)),decm=Spin(F['RA'],(0,*DEM),(1,0,0)))
            for n in z['N']:
                l=str(n).rsplit('|',2)[0]; full[l.split(' @')[0]]=MV.get(str(n).rsplit('|',1)[0].replace(' @'+l.split(' @')[-1],'') if ' @' in l else str(n).rsplit('|',1)[0])
            for n,me in PT(z,paint,lambda n:SEALS(n) and not re.search(hid,n)):
                q=F[full.get(n) or 'RA']
                if drive:
                    for k,rx in(('ra','RA reducer, wave|SB-24.*RA|RA pulley'),('dec','DEC reducer, wave|SB-24.*DEC|DEC pulley'),('ram','C02 RA'),('decm','C02 DEC'),('rab','C01 |C08 ')):
                        if re.search(rx,n): q=s.drive[k].ob
                s.P.setdefault(n,[]).append(put(me,q,None,n))
            if drive:
                s.db=[Belt([(0,0,70),(*RAM,20),(*RAB,16)],(0,0,38.5),(1,0,0),(0,1,0),F['RA'],marks=25),Belt([(0,70,70),(*DEM,20)],(-15.5,0,0),(0,1,0),(0,0,1),F['RA'],marks=20)]; d=s.drive
                strip3((0,-13.5,42.62),(0,-21.9,42.62),2.4,.1,d['ra'].ob,(1,0,0)); strip3((0,-22.05,34.1),(0,-22.05,35.4),2.4,.1,d['ra'].ob,(1,0,0)); strip3((0,-22.05,41.6),(0,-22.05,42.6),2.4,.1,d['ra'].ob,(1,0,0)); strip3((RAM[0],RAM[1]-8.08,42.6),(RAM[0],RAM[1]-8.08,50.4),1.8,.1,d['ram'].ob,(1,0,0)); strip3((RAM[0],RAM[1]-8.08,34.5),(RAM[0],RAM[1]-8.08,35.4),1.8,.1,d['ram'].ob,(1,0,0)); strip3((RAB[0],RAB[1]-6.6,42.),(RAB[0],RAB[1]-6.6,48.4),1.6,.1,d['rab'].ob,(1,0,0))
                strip3((-11.38,0,70-13.5),(-11.38,0,70-21.9),2.4,.1,d['dec'].ob,(0,1,0)); strip3((-12.4,0,70-22.05),(-11.5,0,70-22.05),2.4,.1,d['dec'].ob,(0,1,0)); [strip3((x,DEM[0],DEM[1]-8.08),(x2,DEM[0],DEM[1]-8.08),1.8,.1,d['decm'].ob,(0,1,0)) for x,x2 in((-11.6,-3.6),(-19.4,-18.6))]
        uz=UZ if base else 0.; s.T=None
        if tripod:
            s.T=empty('tripod',s.world,T(0,0,uz-200) if pier else T(0,0,uz)); s.O['tripod']=[(n,put(me,s.T)) for n,me in (setbits(tripod) if split else [('tripod',setmesh(tripod))])]
        if pier: e_=empty('pier',s.world,T(0,0,uz)); s.O['pier']=[(n,put(me,e_)) for n,me in (setbits('ZWO_PE200_pier_extension') if split else [('pier',setmesh('ZWO_PE200_pier_extension'))])]
        if scope:
            for f in ('Sky-Watcher_Esprit_100ED','ZWO_ASI2600MC_Pro_camera','Bar_on_top_of_the_rings','StellarMate_Pro','ZWO_30F4_guide_scope_with_ASI120MM_Mini','Dew_heaters_and_temperature_sensor','Cables'): s.O[f]=[(f,put(setmesh(f),F['DEC']))]
            for n,c in json.load(open(S+'mesh/cables.json')).items(): s.O.setdefault('leads',[]).append((n,line(c['line'],c['d'],F['DEC'],X('lead'))))
        s.cam=None; s.shift=0.; s.last=None; s.up=0.
    def cream(s):
        """white paint in the marks of the latitude scale, as the page of the base advises"""
        for n,L in s.B.items():
            if 'PL-P21' not in n: continue
            for o in L:
                me=o.data; Q=[(p.normal@Vector(EV),p.normal@(p.center-Vector(OB)),p) for p in me.polygons if p.normal@Vector(EV)<-.9]; me.materials.append(mat('white paint',(.93,.94,.95),0.,.6,0,.25)); lv={}
                for a,d,p in Q: k=a<-.98; lv[k]=max(lv.get(k,-1e9),d)
                for a,d,p in Q:
                    if d<lv[a<-.98]-.25 and d>lv[a<-.98]-.7: p.material_index=len(me.materials)-1
    def show(s,L,v):
        for o in L: o.hide_render=not v
    def get(s,rx): return [o for D_ in(s.B,s.P) for n,L in D_.items() if re.search(rx,n) for o in L]
    def fade(s,key,L,a):
        """parts L more or less see-through: a = 1 solid, 0 gone. SOLID=1 keeps them solid: dissolve.py mixes both"""
        if os.environ.get('SOLID'): a=1
        if key not in s.fades:
            M_={}; K=[]
            for o in L:
                for i,sl in enumerate(o.material_slots):
                    m0=sl.material
                    if m0.name not in M_: m1=m0.copy(); m1.name='fade '+key+m0.name; m1.surface_render_method='BLENDED'; m1.use_backface_culling=True; M_[m0.name]=m1
                    K.append((o,i,m0,M_[m0.name]))
            s.fades[key]=(M_,K)
        M_,K=s.fades[key]
        for m in M_.values(): m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=a
        for o,i,m0,m1 in K: sl=o.material_slots[i]; sl.link='OBJECT'; sl.material=m0 if a>.985 else m1; o.hide_render=a<.015
    def pose(s,ra=0,dec=0,lat=48.,az=0.,mz=0.):
        s.F['RA'].matrix_basis=R(ra,(0,0,1)); s.F['DEC'].matrix_basis=R(dec,(1,0,0),(0,0,70)); s.info.update(ra=ra,dec=dec,lat=lat,az=az)
        if s.base:
            s.M.matrix_basis=(MX(np.linalg.inv(MK.groups(lat,az)['tilt']))@Matrix.Translation((0,-mz*.15,mz))@MX(MK.groups(lat,az)['tilt'])@s.mb) if mz else s.mb
            if s.last!=(lat,az):
                G=MK.groups(lat,az); s.last=(lat,az); [setattr(s.G[g],'matrix_basis',MX(m)) for g,m in G.items()]; na,nz=MK.turns(lat,az); s.sp['aw'].turn(na+PH[0]); s.sp['ap'].turn(na*60/16+PH[1]); s.sp['zw'].turn(nz+PH[2]); s.sp['zp'].turn(nz*3+PH[3]); s.belts[0].shift(na*120.); s.belts[1].shift(nz*96.); [c.bend(G) for c in s.cab]; s.info.update(wheel=na,screw=nz)
        if s.drive:
            # a body that turns by ra on its fixed foot: the wave generator makes 100 turns for one turn of the axis
            n,m=ra/360*100,dec/360*100; d=s.drive; d['ra'].turn(n); d['ram'].turn(n*70/20); d['rab'].turn(n*70/16); d['dec'].turn(m); d['decm'].turn(m*70/20); s.db[0].shift(n*140.); s.db[1].shift(m*140.); s.info.update(motor=n*3.5)
    def look(s,at,az,el,dist,lens,turn=1.):
        if not s.cam:
            s.cam=camera(at,az,el,dist,lens=lens); s.cam.data.clip_end=3000; s.cam.data.clip_start=.5; s.cam.data.shift_x=s.shift; s.az0=az; s.wl=[(o,o.matrix_basis.copy()) for o in bpy.data.objects if o.name.startswith('wall')]; s.li=[(o,o.matrix_basis.copy()) for o in bpy.data.objects if o.type=='LIGHT']; s.at0=Vector(at)
        if s.wl:
            a,e=math.radians(az),math.radians(el); d=Vector((math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)))
            for o,m0 in s.wl: o.matrix_basis=Matrix.Translation(Vector(at)-d*(m0.translation-s.at0).length+Vector((0,0,50*math.cos(e))))@d.to_track_quat('Z','Y').to_matrix().to_4x4()
            q=Matrix.Rotation(math.radians((az-s.az0)*turn),4,'Z')
            for o,m0 in s.li: o.matrix_basis=q@m0
        o=s.cam; a,e=math.radians(az),math.radians(el); d=Vector((math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e))); o.location=(Vector(at)+d*dist)*U; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o.data.lens=lens; o.data.shift_x=s.shift
    def mark(s,**K):
        """points for the labels: name = (point, frame)"""
        bpy.context.view_layer.update(); from bpy_extras.object_utils import world_to_camera_view as wc; sc=bpy.context.scene; r={}
        for k,(v,f) in K.items(): q=wc(sc,s.cam,(f.matrix_world if f else s.world.matrix_world)@Vector(v)); r[k]=[round(q.x*W_,1),round((1-q.y)*H_,1)]
        s.info['pt']=r
def lit(C,az,k=1.,d=1100,w=1.):
    strip(C,az+42,46,d,460*w,460*w,430*k*(d/800)**2,(1,.985,.96)); strip(C,az-118,18,d,160*w,900*w,420*k*(d/800)**2,(.80,.89,1)); strip(C,az+122,24,d,160*w,900*w,420*k*(d/800)**2,(1,.90,.78)); strip(C,az-48,4,d,520*w,700*w,300*k*(d/800)**2,(.92,.96,1))
RAM,RAB,DEM=(24.4,-24.3),(29.9,29.9),(24.2,94.2)
YPUL,XBELT,XEND=-90.5,-61.5,(-11.5,4.5); MOTS=dict(base_az=(-40,-112,5),base_alt=(20,-115,5)); PH=[0.,0.,0.,0.]
if os.path.exists(D+'const.json'): globals().update({k:(tuple(v) if isinstance(v,list) and k!='PH' else v) for k,v in json.load(open(D+'const.json')).items()})
SC={}
def scene(f): SC[f.__name__.rstrip('_')]=f; return f
def dusk(az):
    C=(0,0,60); strip(C,az+58,30,2600,1100,1100,2600,(.80,.88,1)); strip(C,az-62,10,2600,700,1500,1100,(.72,.83,1)); strip(C,az+150,14,2800,500,1700,3600,(1,.62,.36)); strip(C,az-140,40,2600,500,1400,2200,(.62,.78,1))
# every scene: builds, then returns a function of (t seconds, T length, S = starts of the sentences)
@scene
def open_():
    q=Rig('night',exp=.65,scope=True,tripod='ZWO_TC40_tripod',pier=True); q.shift=-.17; rock(-846,-52); dusk(-52)
    def f(t,T,S): u=t/T; q.pose(mix(-40,-34,u),mix(26,32,u)); q.look((mix(-70,-40,u),30,mix(10,-40,u)),mix(-62,-48,ease(u)),-1.5,mix(4300,5400,ease(u)),70)
    f.q=q; return f
STEPS={w:{q['id']:q for q in json.load(open(D+f'steps-{w}.json'))['steps']} for w in('base','mount')} if os.path.exists(D+'steps-base.json') else {}
ASM=[('base',16),('base',17),('base',10),('base',11),('base',20),('base',4),('base',1),('base',2),('base',3),('base',5),('base',9),('base',7),('base',6),('base',8),('base',12),('base',13),('base',14),('base',15),('base',18),('base',19),('base',21)],[('mount',q) for q in(18,19,20,1,2,3,4,5,6,7,8,9,10,16,24,25,11,26,22,27,12,13,15,17,14,21,23,28,29,30,32,34)]
VIEW=((-40,20,40),-46,1,4400,66)          # the picture where the building ends, the night begins and the two axes start
POSE0=(-18,40)
@scene
def asm():
    """everything flies in, piece by piece, from the side where the guide says it comes from"""
    q=Rig(scope=True,tripod='ZWO_TC40_tripod',pier=True,split=True); at=VIEW[0]; wall(VIEW[1],3400,at[2]+60,*LIGHTW,at,2100); lit((-40,20,120),VIEW[1],1.25,1700,1.8); I=TM['asm']; S_,T_=I['S'],I['T']; J=[]; rg=np.random.default_rng(4); seen=set(); done=[]
    def fly(o,t0,d,L,du=.5): J.append((o,t0,Vector(d).normalized()*L,du)); o.hide_render=True; seen.add(o.name)
    # the ground: head, legs, pier
    for n,o in q.O['tripod']: m=re.search(r'leg (\d)',n); k=int(m[1]) if m else 0; low=dict(bracket=0,fork=1,hinge=1.4,groove=2,foam=2.6,upper=2,twist=3.2,collar=3.2,lower=3.8,rubber=4.4).get(n.split()[0],0); a=math.radians(90+120*k); fly(o,(.25+.12*k+.27*low if m else .15+.05*len(J)),(math.cos(a)*.5,math.sin(a)*.5,-.8) if m else (0,0,1),420,.55)
    [fly(o,2.15+.2*i,(0,0,1),380,.55) for i,(n,o) in enumerate(q.O['pier'])]
    # the base and the mount, in the time of their sentences
    for L,ta,tb in((ASM[0],2.7,S_[1]+.2),(ASM[1],S_[1]+.3,S_[2]-.2)):
        E=[]
        for w,i in L:
            st=STEPS[w][i]; f0=st.get('from') or (0,0,1)
            for n in st['new']:
                O=(q.B if w=='base' else q.P).get(n['name'],[]); O=[O[j] for j in n['only'] if j<len(O)] if n.get('only') and len(O)>1 else O; O=[o for o in O if o.name not in seen and o not in [e[0] for e in E]]
                if not O: continue
                big=max(max(o.dimensions) for o in O)/U; E+=[(o,n.get('from') or f0,big,(int(n.get('qty') or 0))/len(O),w) for o in O]
        # a plate takes more time than a screw
        W_t=np.array([.35+min(b,150)/60 for _,_,b,_,_ in E]); tt=ta+(tb-ta-.45)*np.r_[0,np.cumsum(W_t)[:-1]]/W_t.sum()
        for (o,d,b,c,w),t in zip(E,tt): d=Vector(d); d=-d if d.z<-.5 and not (w=='mount' and t<ta+1.6) else d; d+=Vector(rg.normal(0,.10,3)); fly(o,float(t),d,150+min(b,160)*.9,.45); done.append((float(t)+.45,c))
    left=[o for L in(*q.B.values(),*q.P.values()) for o in L if o.name not in seen]; print('not in the guide',len(left),sorted({o.name for o in left})[:12]); [fly(o,S_[1]+1.6,(0,0,-1),60,.3) for o in left]
    # telescope and its electronics
    a=S_[2]+.35
    for f,t0,d,L in(('Sky-Watcher_Esprit_100ED',a,(-1,0,.12),620),('ZWO_ASI2600MC_Pro_camera',a+.75,(0,0,-1),420),('Bar_on_top_of_the_rings',a+1.05,(-1,0,0),320),('StellarMate_Pro',a+1.35,(-1,0,0),380),('ZWO_30F4_guide_scope_with_ASI120MM_Mini',a+1.65,(-1,0,.3),380),('Dew_heaters_and_temperature_sensor',a+1.95,(-1,0,.6),260),('Cables',a+2.25,(-1,0,0),90)):
        for n,o in q.O[f]: fly(o,t0,d,L,.7 if 'Sky' in f else .55)
    grow=[(o,a+2.2+.05*i,.8) for i,(n,o) in enumerate(q.O['leads'])]+[(c.ob,S_[1]+1.7 if any(g=='tilt' for _,g in c.K) else S_[1]-.9+.04*i,.7) for i,c in enumerate(q.cab)]; mk=[(o,p) for o,p in MARKS]+[(b.ob,None) for b in q.belts]; tb_=S_[1]-1.2
    def f(t,T,S):
        for o,t0,d,du in J:
            u=(t-t0)/du; o.hide_render=u<=0
            if u>0: o.matrix_basis=Matrix.Translation(d*(1-min(u,1))**3)
        for o,t0,du in grow: o.hide_render=t<t0; o.data.bevel_factor_end=max(.001,ease((t-t0)/du))
        for o,p in mk: o.hide_render=t<tb_
        e=ease((t-(T-1.9))/1.7); q.pose(POSE0[0]*e,POSE0[1]*e); q.info['n']=round(sum(c for t0,c in done if t0<=t)); V=VIEW[0]
        c=keys(t,[(0,(0,0,-330,-60,10,4300,66)),(1.6,(0,0,-300,-56,10,4300,66)),(3.3,(0,-10,0,-58,17,1900,104)),(S[1]-.3,(0,-8,14,-40,17,1800,112)),(S[1]+1.6,(0,6,58,-30,20,1750,112)),(S[1]+3.6,(0,14,88,-4,17,1750,112)),(S[1]+(S[2]-S[1])*.66,(0,14,88,8,14,1750,112)),(S[2]-1.5,(-4,14,84,-46,15,1850,94)),(S[2]-.2,(-4,14,84,-54,12,2000,84)),(S[2]+1.9,(*V,-50,3,4100,66)),(T,(*V,*VIEW[1:]))]); q.look(c[:3],*c[3:])
    f.q=q; return f
@scene
def shoot():
    """the same view, and the night: the stars turn round the pole, the mount follows them"""
    q=Rig('night',exp=.65,scope=True,tripod='ZWO_TC40_tripod',pier=True); rock(-846,-52); dusk(-52); rt=bpy.context.scene.world.node_tree.nodes['skyrot']; c_=math.radians(48); rt.inputs['Axis'].default_value=(0,math.cos(c_),math.sin(c_))
    def f(t,T,S):
        h=integ_(t,T); q.pose(POSE0[0]-35*h,POSE0[1]); rt.inputs['Angle'].default_value=math.radians(35*h); q.info['h']=h; V=VIEW[0]; u=ease((t-.4)/(T-.4)); q.look((V[0]+mix(0,20,u),V[1],mix(V[2],40,u)),mix(VIEW[1],-58,u),mix(VIEW[2],-3,u),mix(VIEW[3],5200,u),66)
    f.q=q; return f
integ_=lambda t,T:S01((t-.6)/(T-.6))
@scene
def axes():
    q=Rig(scope=True,tripod='ZWO_TC40_tripod',pier=True); at=(-40,20,30); az=-46; wall(az,3400,at[2]+60,*LIGHTW,at,2100); lit((-40,20,120),az,1.25,1700,1.8)
    def f(t,T,S): k=ease((t-S[0])/1.6); m=ease((t-S[0]-1.7)/1.7); v=ease((t-S[1])/(T-S[1])); q.pose(mix(-55,-15,k)+30*v,mix(0,52,m)); q.look(at,az+6*(t/T),8,3900,66)
    f.q=q; return f
@scene
def drive():
    q=Rig(base=False,weight=False,drive=True,split='M3x35',drop='Wires|wires|Cable of|Lead of|USB cable|Ribbon|HM-03|HM-05|HM Sensor board, RA|HM Optical sensor, RA|HM JST connector, RA'); at=(0,0,66); az=-66; wall(az,2600,at[2]+50,*LIGHTW,at,1500); lit((0,0,70),az,.95); strip((0,0,40),az,78,1100,800,600,300)
    door,door2=(q.get(r'SB-05 Door, side %s|O-ring 135.*%s|M3x8 counters.*%s'%(e,e,e)) for e in('-Y',r'\+Y')); top=q.get('SB-03|GPS|andle|O-ring 38|SB-17|PW Fuse|PW Conn|Insulating|fuse board|Square nut|cradle|M4 .*handle'); rear=q.get('SB-04|Main board|Link board|Push|C19|C16|C23|S17|SB-25|SB-29|Wi-Fi|Vent|O-ring 6|Washer 6.4|main board|Drain'); ring=q.get('M4x10'); brake=q.get('^C15|A07|C08|C12'); gold=mat('brake lit',(.95,.55,.05),.2,.4)
    # the DEC side fades away and the RA motor turns to glass while the RA drive is shown from above, then all comes back
    dec=q.get('SB-02|SB-10|A10|C20|C22|SD-|SD |SB-2[123]|DEC|SB-18|SB-19|M3x25|M2|12 V board|USB-C board|Silicone|stop plate|clamp|M3x10 countersunk|M4x12|covers of the V|M5x16'); motor=q.get('C07 RA motor'); brk=q.get('^C15|A07|C12|M3x35|SWB|brake'); red=q.get('C06 RA reducer, body|C06 DEC reducer, body'); lit_=mat('reducer lit',(.35,.62,.95),.5,.35); decx=[q.db[1].ob]+[o for o,p in MARKS if p in(q.drive['dec'].ob,q.drive['decm'].ob)]
    l35=q.get('M3x35'); brk=[o for o in brk if o not in l35[3:]]; dec=[o for o in dec if o not in brk]+l35[3:]
    # 2.4 turns of the motor a second at the most: one turn of the axis takes 350
    w=integral([(0,0),(2.2,0),(3.6,.9),(8.6,.9),(10.2,2.4),(16.2,2.4),(18.6,.0)])
    def f(t,T,S):
        k=ease((t-.2)/1.3); k2=ease((t-.8)/1.4); hl=t>S[2]
        for o in door: o.matrix_basis=Matrix.Translation((0,-330*k,40*k))
        for o in door2: o.matrix_basis=Matrix.Translation((0,330*k,40*k))
        q.show(door+door2,k<.995); q.show(top+rear+ring,k2<.995)
        for o in top: o.matrix_basis=Matrix.Translation((0,0,300*k2))
        for o in rear+ring: o.matrix_basis=Matrix.Translation((360*k2,0,0))
        for o in brake:
            for sl in o.material_slots: sl.link='OBJECT' if hl else 'DATA'; sl.material=gold if hl else sl.material
        n=w(t)/350*360; q.pose(n,n); u=S[1]
        g=ease((t-2.4)/1.1)*(1-ease((t-u-.2)/1.2)); q.fade('dec',dec,1-g); q.show(decx,g<.5); q.fade('mot',motor,mix(1,.24,g)); q.fade('brk',brk,mix(1,.30,g)) if t<S[2]-.6 else None
        for o in red:
            for sl in o.material_slots:
                if u+1.5<t<S[2]-.3: sl.link='OBJECT'; sl.material=lit_
                elif o not in dec: sl.link='DATA'
        c=keys(t,[(0,(0,0,66,-66,14,1650,92)),(2.6,(4,-2,46,-64,24,1500,160)),(4.6,(9,-1,38,-58,36,1500,235)),(u-.4,(9,-1,38,-36,38,1500,235)),(u+1.6,(-4,0,52,-38,24,1650,120)),(S[2]-.8,(-4,0,56,-52,18,1700,112)),(S[2]+1.,(6,8,56,42,20,1600,142)),(T,(6,8,56,50,20,1600,142))]); q.look(c[:3],*c[3:])
        q.mark(motor=((20,-34,92) if t<S[1] else (24.4,-46,70),q.F['RA']),pul=((RAM[0]-5.5,RAM[1]-1,50.5),q.F['RA']),belt=((RAM[0]+7.5,2,41.4),q.F['RA']),big=((-15,-6,42.6),q.F['RA']),red=((10,-39,16),q.F['RA']),brake=((30,43,62),q.F['RA']),out=((20,-34,-6),q.F['fix']))
    f.q=q; return f
def spread(n):
    if re.search('door \\+Y|side \\+Y',n): return (0,190 if 'crew' in n else 150,0)
    if re.search('door -Y|side -Y',n): return (0,-190 if 'crew' in n else -150,0)
    if re.search('SB-04|Push button|O-ring 6|C19|Washer 6.4|Vent',n): return (190,0,0)
    if re.search('Main board|C23|C16|SB Screw M3x5 - main',n): return (145,0,0)
    if re.search('Link board|S17(?!.*GPS)|SB-25|SB-29|Wi-Fi',n): return (100,0,0)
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
    f.q=q; return f
@scene
def cable():
    q=Rig(base=False,weight=False); at=(-5,0,62); az=-70; wall(az,3000,at[2]+50,*LIGHTW,at,1500); lit((0,0,70),az,1.,1100,1.2)
    P=[(190,60,-190),(130,48,-70),(80,42,-28),(10,38,-24),(-6,12,-26),(0,0,-20),(0,0,20),(0,0,60),(-10,0,70),(-40,0,70),(-72,0,70),(-80,-20,72),(-82,-46,72),(-83,-60,74)]
    cu=bpy.data.curves.new('glow','CURVE'); cu.dimensions='3D'; X_=np.array(P,float); sp=cu.splines.new('POLY'); Y=cr(X_,np.linspace(0,len(P)-1,200)); sp.points.add(199)
    for a,y in zip(sp.points,Y): a.co=(*y,1)
    cu.bevel_depth=3.2; cu.bevel_resolution=5; m=bpy.data.materials.new('glow'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.02,.0,1); b.inputs['Base Color'].default_value=(.9,.02,.0,1); b.inputs['Emission Strength'].default_value=1.1; cu.materials.append(m); g=put(cu,q.M); g.show_in_front=True
    out='SB-0[1-5] |SB-10|SB-11'; show='12 V board|USB-C board|XT60|andle|HM |HM-|C19|Push|C20|SB-21|SB-22'; ghost=q.get(out); inner=[o for n,X2 in q.P.items() if not re.search(out,n) and not re.search(show,n) for o in X2]; flag=q.get('HM Sensor|HM Optical|HM-0[12]'); gold=mat('sensor lit',(.1,.95,.35),.1,.4)
    def f(t,T,S):
        q.show(inner,t<=S[0]+1.2); q.fade('case',ghost,mix(1,.13,ease((t-S[0]-.7)/.6)))
        for o in flag:
            for sl in o.material_slots:
                if t>S[2]: sl.link='OBJECT'; sl.material=gold
                else: sl.link='DATA'
        cu.bevel_factor_end=S01((t-S[0]-.6)/(S[1]-S[0]+1.4)); g.hide_render=t<S[0]+.5 or t>S[2]
        u=ease((t-S[1])/2.2); v=ease((t-S[2]-.3)/2.4); q.pose(-38*(1-v) if t>S[2] else 0,34*(1-v) if t>S[2] else 0); q.look((mix(10,-20,u),0,mix(48,66,u)),mix(-62,-112,u)-1.6*max(0,t-S[1]-1.)+(60*ease((t-S[2])/2.) if t>S[2] else 0),mix(4,12,u),mix(1900,1650,u),92)
    f.q=q; return f
AXC=(.12,.50,1.)
def axisline(q,l0=195,l1=1500):
    """the RA axis, drawn as a line of light"""
    m=mat('axis',AXC,0.,.5,0,2.2); o=primitive('rod',(0,0,l0),(0,0,l1),1.7,spec=('axis',AXC,0.,.5),parent=q.F['fix']); o.modifiers.clear(); return o
@scene
def polar():
    q=Rig(tripod='ZWO_TC40_tripod'); at=(0,-5,60); az=-124; wall(az,3000,at[2]+60,*LIGHTW,at,1600); lit((0,0,60),az,1.25,1000,1.15); mt=[o for X_ in q.P.values() for o in X_]; ln=axisline(q,195,620)
    def f(t,T,S):
        a=S[1]; lat=keys(t,[(a+.1,48.),(a+1.5,38.),(a+2.6,48.)]); z_=keys(t,[(a+2.5,0.),(a+3.4,6.),(a+4.9,-6.),(a+5.9,0.)]); e=T-1.7; up=420*ease((t-e)/1.3)
        q.pose(0,0,lat,z_,up); q.show(mt,up<405); ln.hide_render=not(S[0]+2.6<t<e)
        c=keys(t,[(0,(0,10,30,-118,8,2300,100)),(S[0]+3.6,(0,70,85,-158,7,2700,104)),(a+2.4,(0,70,85,-162,7,2700,104)),(a+3.6,(0,60,60,-140,38,2700,104)),(e-.1,(0,60,60,-136,38,2700,104)),(T,(0,-35,10,-128,18,1500,118))]); q.look(c[:3],*c[3:]); q.mark(pole=((0,0,262),q.F['fix']))
        q.cab and q.show([c_.ob for c_ in q.cab],up<1)
    f.q=q; return f
@scene
def alt():
    q=Rig(mount=False,tripod='ZWO_TC40_tripod'); at=(0,-35,10); az=-128; wall(az,2600,at[2]+60,*LIGHTW,at,1500); lit((0,-20,40),az,1.2,900,1.)
    n_=integral([(0,0),(2.6,0),(3.8,.5),(7.0,.7),(7.9,-1.),(9.2,-1.),(10.3,1.7),(13.4,1.7),(14.5,-1.2),(20.8,-1.25),(21.9,0.),(22.6,0.)]); yk=q.get('PL-B05'); cw=q.get('PL-P04|PL-P21|PL-H47.*scale'); ch=q.get('PL-B03 Cheek east|PL-H46.*E|PL-H45.*E'); b7=q.get('PL-B07|PL-K19|PL-K18')
    def turns(t,S):
        a=S[3]+.55; return -n_(min(t,22.6))-ease((t-a)/2.6)
    f0=None
    def f(t,T,S):
        h=ease((t-.5)/1.5); [setattr(o,'matrix_basis',Matrix.Translation((0,-190*h,26*h))) for o in q.hood]; q.fade('hood',q.hood,1-ease((t-1.3)/.7))
        n=turns(t,S); q.pose(0,0,min(52.5,max(36.2,lat_of(n)))); q.info['n0']=turns(S[3]+.55,S); q.info['l0']=lat_of(q.info['n0'])
        q.fade('crown',cw,mix(1,.30,ease((t-S[1]+.3)/.9)*(1-ease((t-S[2]+.2)/.9)))); q.fade('yoke',yk,mix(1,.30,ease((t-S[1]+.3)/.9))*(1 if t<S[2] else 1)+(.70*ease((t-S[2]+.2)/.9))); q.fade('cheek',ch,mix(1,.32,ease((t-S[2]+.1)/.9)))
        c=keys(t,[(0,(0,-35,10,-128,18,1500,118)),(2.4,(2,-58,40,-100,27,1400,165)),(S[1]-.7,(4,-62,46,-80,32,1400,205)),(S[1]+1.4,(0,-55,58,-96,13,1400,190)),(S[2]-.6,(0,-52,62,-88,13,1400,190)),(S[2]+1.5,(0,-34,56,-24,10,1500,150)),(S[3]-.4,(0,-32,58,-10,9,1500,150)),(S[3]+1.0,(2,-56,56,-70,26,1450,175)),(T,(2,-56,56,-66,26,1450,175))]); q.look(c[:3],*c[3:])
        B=lambda x,v,w:tuple(OB+np.array((x,0,0))+v*EV+w*EW); Y=q.G['yoke']; q.mark(motor=(B(DXA+12,-V_ALT-21,-28),Y),belt=(B(DXA*.5+9.5,-V_ALT*.5-4,p_.W_BELT+2),Y),wheel=(B(-13,-15,p_.W_PUL+10),Y),nut=(B(-13,-9,p_.W_PUL+10),Y),rod=(B(0,-3,p_.W_CEIL+13),Y),plate=((-20,-20,86) if t<S[2] else (34.5,-14,80),q.G['tilt']),pivot=((53.5,p_.Y_P,p_.Z_P),None),ypiv=((52,p_.Y_B,p_.Z_B),None),A=((34.5,*MK.p.tilt(48.,p_.N_A,0.)),q.G['tilt']),P0=((34.5,p_.Y_P,p_.Z_P),None))
    f.q=q; return f
@scene
def azi():
    q=Rig(mount=False,tripod='ZWO_TC40_tripod',hood=False); at=(-20,-50,20); az=-160; wall(az,2600,at[2]+60,*LIGHTW,at,1500); lit((0,-20,40),az,.95,900,1.); n_=None
    n_=integral([(0,0),(.9,0),(2.2,-.55),(6.4,-.72),(7.4,0.),(8.6,0),(9.8,.95),(15.6,1.0),(16.6,0.),(17.3,0),(18.2,-.9),(20.6,-.9),(21.8,0.)])
    see=re.compile('PL-B01|PL-H26|PL-H18|PL-H23|PL-H43|PL-H4[27].*|PL-H41|PL-B08|PL-K28|PL-H11.*col|PL-H06.*col|PL-P1[78]|PL-H28.*nut|PL-P20|PL-K29.*crown|PL-K32|PL-H36|PL-H30|PL-H25|PL-H31|PL-H24|PL-P22|counter nut'); g1=[o for n,L in q.B.items() if not see.search(n) and n not in('PL-B02 Azimuth plate','PL-B03 Cheek west','PL-B03 Cheek east') and 'PL-P19' not in n and not re.search('PL-K29.*hood|PL-K30|PL-K31|PL-K02|PL-H13 PTFE sheet',n) for o in L]; g2=q.get('PL-B02|PL-B03'); extra=[b.ob for b in q.belts[:1]]+[c.ob for c in q.cab]+[o for n,L in q.B.items() if 'PL-K02' in n and 'altitude' in n for o in L]; s_nut=q.get('PL-H26'); gold=mat('nut lit',(.95,.62,.10),.6,.35)
    strip((0,-20,20),-105,82,1000,700,700,330); extra+=[o for o,p in MARKS if p in(q.sp['aw'].ob,q.sp['ap'].ob)]; ball=q.get('PL-H23')
    strip3((-5.,p_.Y_NUT,26.62),(5.,p_.Y_NUT,26.62),1.3,.1,q.G['nut'],(0,1,0))
    for o in s_nut+ball:
        for sl in o.material_slots: sl.link='OBJECT'; sl.material=gold
    def f(t,T,S):
        q.pose(0,0,48.,max(-6.4,min(6.4,az_of(n_(t))))); k=ease((t-S[1]+.5)/1.3); q.fade('up',g1,mix(1,.0,k)); q.fade('plate',g2,mix(1,.34,k)); q.show(extra,k<.5)
        c=keys(t,[(0,(-20,-50,24,-148,16,1500,150)),(2.6,(-40,-64,22,-164,13,1450,185)),(S[1]-1.0,(-40,-64,22,-172,13,1450,185)),(S[1]+1.5,(-8,-14,8,-112,48,1500,160)),(S[2]-1.0,(-8,-14,8,-104,52,1500,160)),(S[2]+.9,(-8,-42,18,-100,42,1450,300)),(T,(-8,-42,18,-96,42,1450,300))]); q.look(c[:3],*c[3:])
        q.mark(motor=((-30,YPUL-23,p_.Z_AZ+4),q.G['az']),belt=((XBELT-3,(YPUL+p_.Y_AZ)/2,p_.Z_AZ+10.5),q.G['az']),wheel=((XBELT-5,p_.Y_AZ+7,p_.Z_AZ+12),q.G['az']),screw=((-13,p_.Y_AZ,p_.Z_AZ+4),q.G['az']),nut=((0,p_.Y_NUT,26.6),None),bear=((-9.5,11.5,16.6),None),up=((40,30,18.1),q.G['az']),low=((42,-24,10),None),C=((0,0,18),None),N1=((0,58,18),q.G['az']),N0=((0,58,18),None))
    f.q=q; return f
@scene
def both():
    q=Rig(tripod='ZWO_TC40_tripod'); at=(0,-5,60); az=-124; wall(az,3000,at[2]+60,*LIGHTW,at,1600); lit((0,0,60),az,1.25,1000,1.15); mt=[o for X_ in q.P.values() for o in X_]; ln=axisline(q,195,620); spr=q.get('Disc springs'); gold=mat('spring lit',(1.,.50,.05),.3,.35)
    for o in spr:
        for sl in o.material_slots: sl.link='OBJECT'; sl.material=gold
    def f(t,T,S):
        a=S[0]+1.6; u=keys(t,[(0,1.),(a,1.),(a+1.5,.30),(a+2.0,.28),(a+3.1,.06),(a+3.5,.055),(a+4.3,0.)]); q.pose(0,0,48-5.5*u,-4.6*u); q.info['err']=[-4.6*u*math.cos(math.radians(48)),-5.5*u]
        q.fade('hood',q.hood,mix(.22,1,ease((t-S[1]+.2)/1.)))
        c=keys(t,[(0,(20,55,80,-146,12,2700,104)),(a+4.2,(20,55,80,-138,14,2650,104)),(S[1]-.9,(0,0,34,-126,20,1700,128)),(S[1]+.4,(0,0,34,-126,20,1700,128)),(T,(0,20,60,-122,12,2400,108))]); q.look(c[:3],*c[3:]); q.mark(pole=((0,0,262),q.F['fix']),spr=((26,-3,24),None),spa=(tuple(OB+(p_.W_CEIL-6)*EW),q.G['yoke']))
    f.q=q; return f
def finger(parent,side=1):
    """a hand in a blue glove that points: the tip of the first finger is a ball of 13 mm at the origin, the finger goes away along +Z, the back of the hand is on +X"""
    import bmesh; bm=bmesh.new()
    def cap(p,q,r,r2=None):
        p,q=Vector(p),Vector(q); r2=r2 or r; d=(q-p).normalized(); M=d.to_track_quat('Z','Y').to_matrix().to_4x4()
        for c,k in((p,r),(q,r2)): bmesh.ops.create_uvsphere(bm,u_segments=28,v_segments=18,radius=k,matrix=Matrix.Translation(c))
        bmesh.ops.create_cone(bm,cap_ends=True,segments=28,radius1=r,radius2=r2,depth=(q-p).length,matrix=Matrix.Translation((p+q)/2)@M)
    y=side; cap((0,0,0),(1.5,0,24),6.5,7.4); cap((1.5,0,24),(0,0,50),7.6,8.4); cap((0,0,50),(-2,0,90),8.6,10)                               # first finger
    for i in(1,2,3): o=-19.*i*y; cap((-2,o,90+2*i),(-24,o,72+4*i),9.6,8.8); cap((-24,o,72+4*i),(-36,o,92+3*i),8.8,8.); cap((-36,o,92+3*i),(-24,o,104),8.,7.6)      # three fingers closed
    for i in(0,1,2,3): o=-19.*i*y; cap((-3,o,92+2*i),(-6,o*.78-4*y,160),11.,13.)                                                       # back of the hand
    cap((-10,10*y,142),(-26,15*y,112),11.,9.2); cap((-26,15*y,112),(-33,-4*y,96),9.,7.6)                                                # thumb
    cap((-7,-26*y,160),(-8,-26*y,260),25.,27.); me=bpy.data.meshes.new('finger'); bm.to_mesh(me); bm.free(); me.materials.append(mat('glove',(.07,.22,.50),0.,.62)); o=put(me,parent)
    m=o.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=1.3; m.use_smooth_shade=True; m=o.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=9; return o
def push(t,t0,k,du=.86):
    """k pushes from t0: turn done (1 = one push), and for the finger: place along the push -.5 to .5, lifted 0 to 1"""
    x=(t-t0)/du
    if x<=0: return 0.,-.5,1-ease(1+x)
    if x>=k-.45: return float(k),.5,0.          # the last push stays at its end: away() takes the hand out
    i=int(x); u=x-i; a=ease(u/.55); return i+a,(-.5+a if u<.55 else .5-ease((u-.55)/.45)),(0. if u<.55 else math.sin(math.pi*(u-.55)/.45) if i<k-1 else ease((u-.55)/.45)*.6)
def away(t,t0,k,du=.86):
    """distance of the hand from the crown, in millimetres along the finger: it comes from outside the picture before the first push and leaves after the last one; None = not there"""
    e=t0+(k-.45)*du
    return None if not t0-.8<t<e+.8 else 280*max(1-ease((t-t0+.8)/.8),ease((t-e)/.8))
TPA,TPZ=.21,.155          # turns of the crowns for one push of the finger: 0.15 and 0.25 degrees
@scene
def hand():
    """by hand with the motors in place: two crowns behind the notches of the hood, and the latitude scale"""
    q=Rig(mount=False,tripod='ZWO_TC40_tripod'); at=(0,-35,20); az=-122; wall(az,2600,at[2]+60,*LIGHTW,at,1500); lit((0,-20,40),az,1.2,900,1.); gold=mat('crown lit',(1.,.42,.04),.0,.45)
    for o in q.get('PL-P04|PL-P20'):
        for sl in o.material_slots: sl.link='OBJECT'; sl.material=gold
    fa,fz=finger(q.G['yoke'],-1),finger(q.G['az']); sw=q.get('PL-E02 Main switch'); c_=[o.matrix_world@Vector(v) for o in sw for v in o.bound_box]; swp=min((v for v in c_),key=lambda v:v.y)/U if c_ else Vector((0,-70,-15))
    def place(o,c,d,up,l): d=Vector(d).normalized(); x=Vector(up); x=(x-d*x.dot(d)).normalized(); y=d.cross(x); o.matrix_basis=Matrix.Translation(Vector(c)+d*l)@Matrix((x,y,d)).transposed().to_4x4()
    def f(t,T,S):
        a,b,c3=S[1]+.25,S[1]+4.95,S[2]; ka,ua,la=push(t,a,4); kz,uz,lz=push(t,b,4); n=ka*TPA; l1=lat_of(4*TPA); lat=lat_of(n) if t<c3+.3 else mix(l1,44.,ease((t-c3-.3)/3.6)); az_=az_of(kz*TPZ); q.pose(0,0,lat,az_)
        g=math.radians(-2+75*ua); place(fa,OB+27.4*(math.sin(g)*np.array((1.,0,0))-math.cos(g)*EV)+25.5*EW,(.52,-.44,.70),(.1,.5,.8),13*la+(away(t,a,4) or 0)); q.show([fa],away(t,a,4) is not None)
        h=math.radians(56*uz); place(fz,np.array((-69.6,p_.Y_AZ+27.6*math.cos(h),p_.Z_AZ+27.6*math.sin(h))),(-.62,.66,.40),(-.3,-.1,.9),13*lz+(away(t,b,4) or 0)); q.show([fz],away(t,b,4) is not None)
        q.info.update(ka=round(ka+.02) if ka<4 else 4,kz=round(kz+.02) if kz<4 else 4)
        c=keys(t,[(0,(0,-32,24,-124,15,1500,116)),(3.0,(0,-34,24,-120,16,1500,124)),(a-.5,(-4,-76,66,-104,38,1450,215)),(b-1.5,(-4,-76,66,-108,37,1450,220)),(b-.1,(-68,-32,24,-164,14,1450,225)),(c3-.6,(-68,-32,24,-168,13,1450,230)),(c3+.9,(0,-50,85,-97,17,1450,290)),(T-1.,(0,-50,85,-93,17,1450,300)),(T,(0,-50,84,-93,17,1450,290))]); q.look(c[:3],*c[3:])
        B=lambda x,v,w:tuple(OB+np.array((x,0,0))+v*EV+w*EW); Y=q.G['yoke']; q.mark(sw=(tuple(swp),None),na=((-33,-84,69),q.G['az']),ca=(B(-13,-17,29.5),Y),nz=((-76,-12,34),q.G['az']),cz=((-72.8,p_.Y_AZ+12,p_.Z_AZ+9),q.G['az']),edge=(B(-21.6,-9,39.),Y),lat=(B(-27,-11.3,33.),q.G['rod']))
    f.q=q; return f
R0=119.
@scene
def room():
    q=Rig(tripod='ZWO_TC40_tripod'); at=(0,-5,60); az=-112; wall(az,3000,at[2]+60,*LIGHTW,at,1600); lit((0,0,60),az,1.25,1000,1.15)
    primitive('rod',(-87-R0-14,0,-150),(-87-R0-14,0,300),R0,spec=('tube',(.86,.87,.90),0.,.35),parent=q.F['DEC']); primitive('box',(-101,-22,-110,-87,22,250),spec=('bar',(.12,.12,.13),.5,.4),parent=q.F['DEC'])
    def f(t,T,S): q.pose(mix(-62,-90,ease((t-.2)/2.2)),0); v=ease((t-.3)/2.2); q.look((mix(0,-70,v),mix(-10,20,v),mix(50,50,v)),mix(-101,-93,v),mix(7,2,v),mix(2000,2500,v),mix(112,118,v))
    f.q=q; return f
@scene
def end():
    q=Rig('night',exp=.65,scope=True,tripod='ZWO_TC40_tripod',pier=True); q.shift=-.17; rock(-846,-52); dusk(-52)
    def f(t,T,S): u=ease(t/T); q.pose(mix(-20,-52,u),mix(40,12,u)); q.look((-40,30,mix(50,-20,u)),mix(-84,-58,u),mix(3,-1,u),mix(3300,5300,u),70)
    f.q=q; return f
FR=D+os.environ.get('FR','fr')+'/'
if __name__=='__main__':
    for nm in os.environ['SCENES'].split():
        I=TM[nm]; T_l=I['T']; f=SC[nm](); os.makedirs(FR+nm,exist_ok=True); n=round(T_l*FPS); pick=[int(x) for x in os.environ['ONLY'].split(',')] if os.environ.get('ONLY') else range(int(os.environ.get('FROM',0)),min(n,int(os.environ.get('TO',10**6))),STEP); t0=time.time(); c=0; J={}
        f(int(os.environ.get('FIRST',0))/FPS,T_l,I['S'])          # the lamps follow the camera from its first place: the same start for every run of a scene
        for i in pick:
            if i>=n: continue
            p=FR+f'{nm}/{i:04d}.png'
            f(i/FPS,T_l,I['S']); J[i]=json.loads(json.dumps(f.q.info))
            if os.environ.get('SKIP') and os.path.exists(p) or os.environ.get('DRY'): continue
            bpy.context.scene.render.filepath=p; bpy.ops.render.render(write_still=True); c+=1
        json.dump(J,open(FR+f'{nm}-{min(J)}.json','w')); print('SCENE',nm,c,'pictures',f'{(time.time()-t0)/max(c,1):.2f} s each',flush=True)
