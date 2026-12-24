"""film.py -- shot mode [times]   mode: still (times in s) | draft | final"""
import sys,time,json; sys.path.insert(0,'/Users/paulvincent/PyProg/HEMY/wip-video/sources/bl')
from studio import *
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Quaternion
FPS=30
V=Vector
def home(objs):
    for o in objs: o['home']=list(o.location)
def flat(*G):
    r=[]
    for g in G:
        if isinstance(g,dict):
            for q in ('P','V'):
                for L in g[q].values(): r+=L
        elif isinstance(g,list): r+=g
        else: r.append(g)
    return r
def fly_in(objs,off,t,t0,d,st=0,hide=True,f=None):
    """objects arrive at home from home+off"""
    off=V(off)
    for i,o in enumerate(objs):
        a=t0+i*st; k=1-(f or eo)(ramp(t,a,a+d)); o.location=V(o['home'])+off*k; o.hide_render=hide and t<a
def fly_out(objs,off,t,t0,d,st=0,hide=True):
    off=V(off)
    for i,o in enumerate(objs):
        a=t0+i*st; x=min(1,max(0,ramp(t,a,a+d))); k=x*x*(2.2-1.2*x); o.location=V(o['home'])+off*k; o.hide_render=hide and x>=1
def show(objs,on):
    for o in objs: o.hide_render=not on
def mm(p): return V(p)*U
def common(at=(0,0,.6),k=1.,n=700,ls=True):
    sc=reset(); st=studio(samples=SAMPLES,W=RES[0],H=RES[1]); R=root(); L=lights(at,k) if ls else []; sk=stars(n); sk.rotation_euler=(.6,.2,0); cam=camera(70); cam.data.shift_y=-.04; return Obj(sc=sc,st=st,R=R,L=L,sky=sk,cam=cam)
def cammove(cam,t,keys):
    """keys: (t, at, dist, az, el, lens) smooth between keys"""
    ks=keys
    if t<=ks[0][0]: a=b=ks[0]; u=0
    elif t>=ks[-1][0]: a=b=ks[-1]; u=0
    else:
        i=max(j for j in range(len(ks)-1) if ks[j][0]<=t); a,b=ks[i],ks[i+1]; u=ease((t-a[0])/(b[0]-a[0]))
    L=lambda x,y:x+(y-x)*u
    at=V(a[1]).lerp(V(b[1]),u); look(cam,orbit(at,L(a[2],b[2]),L(a[3],b[3]),L(a[4],b[4])),at); cam.data.lens=L(a[5],b[5]) if len(a)>5 else 70
INNER=('dec','ad','ad23','elec','usb','cables','cables2k','butyle','capt_ad','capt_dec','fus21')
F25=('drap_ad','drap_dec')
SHOTS={}
def shot(d):
    def w(f): SHOTS[f.__name__]=(f,d); return f
    return w
# ------------------------------------------------------------------ 1 title
@shot(4.6)
def title():
    c=common((0,0,.6),.0,1100); G=mount('v20',c.R,skipse=INNER); L=lights((0,0,.6),1.); c.st.env.inputs[1].default_value=.10
    def up(t):
        k=ease(ramp(t,.2,2.6)); L[0].data.energy=190*k; L[3].data.energy=8*k; L[1].data.energy=1500*k; L[2].data.energy=1700*k
        c.sky.rotation_euler=(.6,.2,.045*t); c.cam.data.shift_x=.17; cammove(c.cam,t,[(0,(0,0,.6),11.5,-140,9,70),(4.6,(0,0,.6),9.6,-122,13,70)])
    return Obj(c=c,up=up,an={},ev=[(.15,'drone',.5,3.9),(.9,'boom',.8)])
# ------------------------------------------------------------------ 2 three generations
def v1colors(c,p,names): return c
@shot(8.4)
def byhand():
    c=common((0,0,.8),1.,800); sp=4.6
    A=asm('A_v10',c.R,'v10',m=Matrix.Translation((-sp*100-85,10,-30))@Matrix.Rotation(math.radians(0),4,'Z')); B=asm('A_v11',c.R,'v11',m=Matrix.Translation((-45,15,-30)))
    BB=asm('A_v11',c.R,'b11',m=Matrix.Translation((sp*100-45,15,-30)),drop=lambda n:'ASM_HEMY_Base' not in n)
    d=np.load(S+'mesh/A_v11.npz'); i=[k for k,x in enumerate(d['n']) if str(x).endswith('Rotation Alt')][0]; q=d['v'][d['t'][d['p']==i].ravel()]; ax=np.array([.70711,0,.70711]); h=q@ax; far=q[h>h.max()-.3].mean(0); far[1]=0; ax=V(ax); o0=V(far)+ax*27.5+V((sp*100-45,15,-30))
    P=empty('p20',c.R,Matrix.Translation(o0)@Matrix.Rotation(math.radians(45),4,'Y')); G=mount('v20',P,skipse=INNER,skip=('vixen','s08v'))
    for i,x in enumerate((-sp,0,sp)):
        if i!=1: lights((x,0,.8),.75)
    def up(t):
        x=-sp+2*sp*ease(ramp(t,1.2,2.7))*.5+2*sp*ease(ramp(t,3.7,5.2))*.5; out=ease(ramp(t,5.7,7.4)); c.cam.data.shift_y=-.06+.05*out; at=V((x*(1-out),0,.95)); at.z+=.12; look(c.cam,at+V((0.9*math.sin(t*.35),-11.6-13.2*out,1.9+1.0*out)),at); c.sky.rotation_euler=(.6,.2,.2+.02*t)
    return Obj(c=c,up=up,an=dict(v10=(-sp,0,2.45),v11=(0,0,2.75),v20=(sp,0,2.3)),ev=[(1.2,'whoosh',.6),(3.7,'whoosh',.6),(5.9,'whoosh2',.5),(.3,'click',.6),(2.5,'click',.6),(5.0,'click',.6)])
# ------------------------------------------------------------------ 3 exploded v2.0
EXPL={'pied':(0,0,-95),'platine':(-120,0,0),'fermeture':(135,0,0),'A03':(0,-125,0),'A04':(0,125,0),'A05':(0,0,120),'poignee':(0,0,120),'chercheur':(0,-160,0),'elec':(0,0,78),'usb':(0,0,60),'A01':(0,0,-42),'A02':(-52,0,0)}
@shot(6.6)
def explode():
    c=common((0,0,.6),1.05,700); G=mount('v20',c.R,skipse=('cables',)); g=G.g; mv=[]
    for k in('pied','platine','fermeture','elec','usb'):
        for o in flat(g[k]): mv.append((o,V(EXPL[k])))
    for o in g.elec.P['wifi']+g.elec.P['sma']+g.elec.P['B02']+g.elec.V['s11']: mv.append((o,V((0,0,120))))
    for o in flat(g.chassis):
        k=o['key']; h=V(o['home']); w=o.matrix_basis
        if k in EXPL: mv.append((o,V(EXPL[k])))
        elif k in('s18a',): mv.append((o,V((0,0,-62))))
        elif k=='s18': mv.append((o,V((-72,0,0))))
        elif k in('C10','cube_m3'): mv.append((o,(h-V((0,0,63))).normalized()*30))
        else:
            d=h-V((0,0,63)); a=max(range(3),key=lambda i:abs(d[i])*(1,1.05,.95)[i]); v=V((0,0,0)); v[a]=math.copysign((150,150,120)[a],d[a]); mv.append((o,v))
    ax=[(flat(g.ad),V((0,0,-8))),(flat(g.dec),V((-16,0,6)))]
    for L,v in ax:
        for o in L: mv.append((o,v))
    dct={}
    for o,v in mv: dct[o.name]=(o,v)
    mv=list(dct.values())
    def up(t):
        k=eo(ramp(t,.35,2.6),4)*1.0-ease(ramp(t,5.2,6.5))
        for o,v in mv: o.location=V(o['home'])+v*k
        c.cam.data.shift_y=-.04-.04*k; cammove(c.cam,t,[(0,(0,0,.6),9.2,-140,16,70),(2.6,(.1,0,.80),16.8,-128,20,70),(5.2,(.1,0,.80),16.2,-108,22,70),(6.6,(0,0,.3),8.6,-150,-12,70)])
    return Obj(c=c,up=up,an={},ev=[(.3,'whoosh',.8),(.6,'rattle',.5),(5.2,'whoosh2',.8),(6.35,'clunk',.8)])
# ------------------------------------------------------------------ v2.1
@shot(9.6)
def v21():
    c=common((0,0,.2),1.15,600); G=mount('v20',c.R,skipse=INNER+('pied','platine','fermeture')); P2=group('platine',G.dec.children[0]); fx=[o for o in G.root.children if o.name.startswith('FIX')][0]
    old=group('pied',fx); new=group('pied21',fx,skip=F25+('vixen','m5x12')); vx=[]
    ferm=group('fermeture',G.ra); fus=group('fus21',G.ra,skip=('isolant',)); dec=group('dec',G.ra); ad=group('ad',G.ra,skip=()); fils=group('cables2k',G.ra,only=('fils_bride','fils_platine','fils_in','fils_saddle','colliers','2k:cab_in1'))
    s_old=flat(old); core=[o for o in flat(new) if o['key'] in('bride',)]; tube=[o for o in flat(new) if o['key'] in('passe',)]; tubes=new.V['m3x6f'][:6]
    keep=[o for L in old.P.values() for o in L if o['key']=='red_sortie']; s_old=[o for o in s_old if o not in keep]; ns=new.V['s06']; nred=new.P['red_sortie']
    box=[o for o in flat(new) if o['key'] in('boitier','toit','cf3','f3','m3x20','m3x8f')]; cap=[o for o in flat(new) if o['key'] in('capot','m2x12')]; inl=[o for o in flat(new) if o['key'] in('xt60','m25x8f')]; cov=[o for o in flat(new) if o['key']=='couvercle']+new.V['m3x6f'][6:]; plug=new.P['fiche']; cab=new.P['2k:cab_bride']
    show(nred,False); fb=flat(fus); L=sorted(ns,key=lambda o:math.atan2(o['home'][1],o['home'][0])); fbw=[o for o in flat(fils)]
    S0=[o for o in old.V['s06']]
    def up(t):
        fly_out(S0,(0,0,-95),t,.25,.45,.02); fly_out([o for o in s_old if o not in S0],(0,0,-170),t,.75,.6)
        fly_in(core,(0,0,-160),t,1.25,.6); fly_in(L,(0,0,-85),t,1.75,.30,.055); fly_in(tube,(0,0,-190),t,1.55,.6); fly_in(tubes,(0,0,-90),t,2.2,.3)
        fly_in(inl,(0,70,0) if False else V((0,0,-120)),t,2.35,.4); fly_in(cab,(0,0,0),t,2.6,.1); fly_in(cov,(0,0,-110),t,2.7,.4); fly_in(box,V((0,0,-120)),t,2.75,.45); fly_in(cap,(0,0,-140),t,2.95,.45)
        fly_in(plug,PLG,t,3.35,.45)
        op=ease(ramp(t,4.7,5.5)); 
        for o in OP: o.location=V(o['home'])+V(OV[o.name])*op; o.hide_render=op>=1
        k=1-ease(ramp(t,6.9,8.0)); u=eo(ramp(t,5.3,6.1)); m=Matrix.Translation(FC+V((58,-105,6))*k+V((190,0,0))*(1-u)); fus.e.matrix_basis=m@Matrix.Rotation(math.radians(-58)*k,4,'Z')@Matrix.Translation(-FC); show(fb,t>=5.3); show(fbw,t>=7.95)
        for i,o in enumerate(fbw):
            if o.type=='CURVE': pass
        cammove(c.cam,t,[(0,(0,0,.15),7.4,-150,-14,70),(3.3,(0,0,-.02),4.6,-205,-22,70),(4.6,(0,0,-.02),4.4,-222,-20,70),(6.0,(.5,-.2,.66),6.6,-432,30,70),(8.0,(.15,0,.60),5.4,-430,30,70),(9.6,(.15,0,.60),5.0,-420,28,70)])
    OP=flat(ferm)+[o for o in flat(ad) if o['key'] in('moteur','c11','s12')]; CH=G.g.chassis
    for o in flat(CH):
        if o['key'] in('A03','A05','chercheur','poignee') or (o['key'][0]=='s' and (o['home'][1]<-40 or o['home'][2]>120)): OP.append(o)
    OV={o.name:((170,0,0) if o in flat(ferm) else (60,-230,0) if o['key'] in('moteur','c11','s12') else (0,-280,0) if (o['key'] in('A03','chercheur') or o['home'][1]<-40) else (0,0,210)) for o in OP}
    FC=sum(((o.matrix_basis@(sum((V(q) for q in o.bound_box),V())/8)) for o in fus.P['berceau']),V())
    bb=new.P['xt60'][0]; ct=lambda o: sum((V(q) for q in o.bound_box),V())/8
    pc=ct(new.P['fiche'][0]); PLG=(new.P['fiche'][0].matrix_basis.to_3x3()@pc+V(new.P['fiche'][0]['home'])); PLG=V((PLG.x,PLG.y,0)).normalized()*90
    return Obj(c=c,up=up,an=dict(xt60=new.P['fiche'][0],f3=new.P['capot'][0],bride=new.P['bride'][0],cfus=fus.P['cfus'][0],f1=fus.P['f1'][0]),ev=[(.25,'ratchet',.5),(.75,'whoosh2',.6),(1.25,'whoosh',.5),(1.82,'clunk',.9)]+[(1.75+.055*i+.28,'screw',.35) for i in range(12)]+[(2.72,'click',.6),(3.05,'click',.5),(3.35,'click',.5),(3.78,'plug',1.),(4.6,'whoosh',.6),(4.75,'slide',.5),(5.35,'whoosh2',.4),(7.85,'plug',.9),(8.0,'click',.6)])
# ------------------------------------------------------------------ v2.2
@shot(8.8)
def v22():
    c=common((-.6,0,.7),1.1,600); G=mount('v20',c.R,skipse=INNER+('pied','platine')); fx=[o for o in G.root.children if o.name.startswith('FIX')][0]; group('pied21',fx,skip=F25); dz=G.dec.children[0]
    old=group('platine',dz); new=group('plat22',dz,skip=('drap_dec',)); rs=old.P['red_sortie']; show(new.P['red_sortie'],False); so=[o for o in flat(old) if o not in rs and o not in old.V['s06']]
    K=lambda *k:[o for o in flat(new) if o['key'] in k]; scr=sorted(new.V['s06'],key=lambda o:math.atan2(o['home'][1],o['home'][2]-70)); dr=K('tiroir','c12v','cusb','m2x8','em2'); ds=K('m3x8f2'); jaw=K('A10','c22'); kn=K('molette'); st=K('arret'); sts=K('m5x12b'); body=K('platine22','filet'); tub=K('cheminee','m25x5f'); cb=K('2k:cab_usb_p','2k:cab_12v_p')
    def up(t):
        fly_out(old.V['s06'],(-110,0,0),t,.15,.4,.02); fly_out(so,(-260,0,0),t,.6,.6); fly_in(tub,(-200,0,0),t,1.0,.5); fly_in(body,(-240,0,0),t,1.15,.65); fly_in(scr,(-120,0,0),t,1.8,.3,.055)
        fly_in(dr,DRW,t,2.75,.55); show(cb,t>3.2); fly_in(ds,V(DRW)*.7,t,3.2,.3,.08); fly_in(jaw,(0,85,0),t,3.0,.5); fly_in(kn,(0,120,0),t,3.25,.55); fly_in(st,(0,0,0),t,3.6,.01); 
        for o in st+sts:
            s=1 if o['home'][2]>70 else -1; a=3.6 if o in st else 3.95; k=1-eo(ramp(t,a,a+.4)); o.location=V(o['home'])+V((0,0,s*90*k)); o.hide_render=t<a
        G.dec.rotation_euler[0]=math.radians(360)*0
        cammove(c.cam,t,[(0,(-.5,0,.7),7.2,-150,16,70),(2.5,(-.55,0,.7),6.4,-158,18,70),(4.3,(-.7,0,.7),5.0,-128,15,70),(6.4,(-.75,-.1,.7),4.7,-116,12,70),(8.8,(-.6,0,.7),6.6,-205,22,70)])
    t0=new.P['tiroir'][0]; ctr=sum((V(q) for q in t0.bound_box),V())/8; w=t0.matrix_basis@ctr; DRW=(0,math.copysign(90,w.y),0)
    return Obj(c=c,up=up,an=dict(dr=t0,cusb=new.P['cusb'][0],c12=new.P['c12v'][0],st=max(st,key=lambda o:o['home'][2]),jaw=new.P['A10'][0]),ev=[(.15,'ratchet',.5),(.6,'whoosh2',.6),(1.15,'whoosh',.6),(1.75,'clunk',.9)]+[(1.8+.055*i+.28,'screw',.35) for i in range(12)]+[(2.75,'slide',.6),(3.22,'plug',.9),(3.45,'click',.5),(3.75,'ratchet',.4),(3.95,'click',.6),(6.6,'whoosh2',.5)])
# ------------------------------------------------------------------ wiring
@shot(8.6)
def wiring():
    c=common((0,0,.65),1.,600); G=mount('kits',c.R,skipse=('ad23','butyle'),skip=F25); g=G.g; ad=group('ad',G.ra); X=xray(); X2=xray((.25,.50,1.),.20,3.0,'xray2')
    W={}
    for se in(g.cables2k,g.plat22,g.pied21):
        for k,L in se.P.items():
            for o in L:
                if o.type=='CURVE' and '|' in o.name: W.setdefault(k,[]).append(o); o.data.bevel_factor_mapping_end='SPLINE'
    for k in('fils_bride','fils_platine','fils_in','fils_saddle'): W[k]=g.cables2k.P[k]
    ties=[o for k,L in g.cables2k.P.items() if k.startswith('2k:col') or k=='colliers' for o in L]; solid=('pcb01','cfus','c12v','cusb','mr30','xt30','xt60','fiche','f1','f2','f3','cf3','capt','jst','tcpt','pcb09'); wires=[o for L in W.values() for o in L]+ties
    drop=('red_onde','c22','garde','isolant','barre','poids','bague','contrepoids','vixen','chercheur','gps','B03','red_sortie','molette','sma')
    for o in list(bpy.data.objects):
        if o.type!='MESH' or 'key' not in o or o in wires or o['key'] in solid: continue
        k=o['key']
        if k in drop or k[0]=='s' and k[1:3].isdigit() or k[0] in 'm' and k[1].isdigit() or k in('ec3','eb3','em2','filet','c11','c12','c13','c23','cube_m3'): o.hide_render=True; continue
        me=o.data.copy(); me.materials.clear(); me.materials.append(X2 if k in('A12','red_corps','frein','A07','A08','berceau','tiroir','cheminee','passe') else X); me.polygons.foreach_set('material_index',np.zeros(len(me.polygons),'i4')); o.data=me; o.visible_shadow=False
    T=[(.9,1.3,('2k:cab_bride','fils_bride')),(1.6,1.5,('fils_in','fils_saddle','fils_platine','2k:cab_in1','2k:cab_12v','2k:cab_12v_p')),(3.1,1.3,('2k:cab_usb','2k:cab_usb_p')),(4.2,1.1,('2k:cab_motad','2k:cab_motdec')),(5.1,1.,('2k:cab_capad','2k:cab_capdec')),(5.8,.8,('2k:cab_frein','2k:cab_gps','2k:cab_wifi'))]
    def up(t):
        for a,d,ks in T:
            u=ease(ramp(t,a,a+d))
            for k in ks:
                for o in W.get(k,[]):
                    o.hide_render=t<a+.02+(.5 if o.type=='MESH' else 0)
                    if o.type=='CURVE': o.data.bevel_factor_end=max(.001,u)
        show(ties,t>5.6)
        cammove(c.cam,t,[(0,(-.05,0,.55),7.6,-150,14,70),(2.4,(.02,0,.50),6.0,-100,20,70),(5.4,(.02,0,.60),5.6,-62,28,70),(8.6,(-.05,0,.58),6.4,-18,24,70)])
    def mid(o,u):
        if o.type=='CURVE': p=o.data.splines[0].points; return V(p[int(u*(len(p)-1))].co[:3])
        return sum((V(q) for q in o.bound_box),V())/8
    an={n:empty('an_'+n,G.ra,Matrix.Translation(mid(W[k][j],u))) for n,k,j,u in(('pow','fils_in',0,.5),('usb','2k:cab_usb',0,.5),('home','2k:cab_capad',1,.5),('brk','2k:cab_frein',1,.6))}; an['pcb']=g.elec.P['pcb01'][0] if 'pcb01' in g.elec.P else [o for o in bpy.data.objects if o.get('key')=='pcb01'][0]
    return Obj(c=c,up=up,an=an,ev=[(0.,'scan',.6),(.9,'wire',.6),(1.6,'wire',.7),(3.0,'plug',.7),(3.1,'wire',.6),(4.3,'plug',.7),(4.2,'wire',.5),(5.25,'plug',.6),(5.1,'wire',.4),(5.6,'zip',.8),(5.82,'zip',.7),(6.1,'zip',.6),(6.7,'relay',.7)])
# ------------------------------------------------------------------ v2.3
@shot(7.0)
def v23():
    c=common((0,0,.6),1.15,600); G=mount('kits',c.R,skipse=('ferm26','capt_ad','capt_dec','ad23','butyle','cables2k','fus21'),skip=F25); g=G.g; ad=group('ad',G.ra); ad2=group('ad23',G.ra,only=('moteur23',),vis=False); but=group('butyle',G.ra)
    hid=[o for o in flat(g.chassis) if o['key'] in('A03','chercheur')]+[o for o in flat(g.chassis) if o['key'][0]=='s' and o['home'][1]<-40]; show(hid,False); m1=ad.P['moteur']; m2=ad2.P['moteur23']; om=ad.P['A12']+ad.P['red_onde']; pn=ad.P['p20']; a12=[(o,o.matrix_basis.copy()) for o in om]; p20=[(o,o.matrix_basis.copy()) for o in pn]
    A4=[o for o in flat(g.chassis) if o['key']=='A04']; b1=but.P['butyle1']; b3=but.P['butyle3']; pc=V(m1[0]['home'])
    ctr=V((24.37766,-24.27117,0))
    def ang(t):  # turns of the small pulley: fast and noisy, then slower
        a=0
        a+=7*min(max(t-0.,0),1.75); a+=4.4*max(t-3.9,0); return a*2*math.pi*.22
    def up(t):
        q=ang(t)
        for o,m in a12: o.matrix_basis=Matrix.Rotation(q*20/70,4,'Z')@m
        for o,m in p20: o.matrix_basis=Matrix.Translation(ctr)@Matrix.Rotation(q,4,'Z')@Matrix.Translation(-ctr)@m
        j=.35*math.sin(t*170) if t<1.75 else 0
        fly_out(m1,(160,-40,0),t,1.95,.5); 
        if t<1.95: m1[0].location=V(m1[0]['home'])+V((j,0,0))
        fly_in(m2,(170,-50,0),t,2.45,.6); fly_in(b1,(0,-130,0),t,3.2,.55); fly_in(b3,(0,-170,0),t,3.4,.55); 
        cammove(c.cam,t,[(0,(.1,-.05,.5),5.6,-62,20,70),(2.4,(.12,-.05,.52),5.2,-52,20,70),(7.0,(.08,0,.55),5.0,-24,24,70)])
    return Obj(c=c,up=up,an=dict(mot=m2[0],but=b3[0]),ev=[(0.,'whine',.55,1.95),(1.95,'whoosh2',.5),(2.45,'whoosh',.5),(3.0,'clunk',.7),(3.7,'thud',.6),(3.95,'hum',.5,2.95)])
# ------------------------------------------------------------------ v2.5
@shot(9.4)
def v25():
    c=common((0,0,.6),1.1,600); G=mount('kits',c.R,skipse=('ferm26','cables2k','elec','usb','fus21')); g=G.g; dm=[o for o in flat(g.dec) if o['key'] in('moteur','c11','s12','p20','A08','courroie166','s13')]; ch=flat(g.chassis); body=[o for o in ch if o['key'] in('A03','A05','poignee','chercheur','A04')]+[o for o in ch if o['key'][0]=='s' and (abs(o['home'][1])>40 or o['home'][2]>120)]+flat(g.butyle); ferm=group('fermeture',G.ra); body+=flat(ferm)
    fA=g.pied21.P['drap_ad']; fD=g.plat22.P['drap_dec']; cA=flat(g.capt_ad); cD=flat(g.capt_dec)
    LO=[]; LE=[l.data.energy for l in c.L]
    for s in(g.capt_ad.P['tcpt'][0],g.capt_dec.P['tcpt'][0]):
        p=s.matrix_basis@(sum((V(q) for q in s.bound_box),V())/8); l=bpy.data.lights.new('led','POINT'); l.color=(.75,.35,1.); l.energy=0; l.shadow_soft_size=.02; l.use_shadow=False; o=bpy.data.objects.new('led',l); link(o,G.ra); o.location=p+V((0,0,6)); LO.append(o)
    A=[(o,o.matrix_basis.copy()) for o in g.ad23.P['A12']+g.ad23.P['red_onde']]
    def ra(t):
        if t<4.75: return -38*(1-ease(ramp(t,1.2,3.6)))
        return -72*(1-ease(ramp(t,5.0,7.0)))
    def de(t):
        if t<4.75: return 55*(1-ease(ramp(t,1.5,4.2)))
        return 118*(1-ease(ramp(t,5.2,7.6)))
    def up(t):
        cl=t>=4.75; show(body,cl); show(dm,cl); G.ra.rotation_euler[2]=math.radians(ra(t)); G.dec.rotation_euler[0]=math.radians(de(t))
        for o,m in A: o.matrix_basis=Matrix.Rotation(math.radians(ra(t))*8,4,'Z')@m
        for L,a in((cA,(0,0,60)),(cD,(60,0,40))): fly_in(L,a,t,.15,.7)
        f=lambda a:max(0,1-abs(t-a-.12)/.35) if t>=a else 0
        LO[0].data.energy=.30*max(f(3.55),0)+.05*(t>3.55 and not cl); LO[1].data.energy=.30*max(f(4.15),0)+.05*(t>4.15 and not cl)
        if not cl:
            r=ra(t); cammove(c.cam,t,[(0,(.05,.1,.42),4.8,78+r,44,70),(3.4,(.0,.08,.34),3.1,92+r,42,70),(4.75,(-.02,.06,.42),3.4,100+r,36,70)])
            for l,e in zip(c.L,LE): l.data.energy=e*.55
        else:
            for l,e in zip(c.L,LE): l.data.energy=e
            cammove(c.cam,t,[(4.75,(0,0,.6),9.4,-128,18,70),(9.4,(0,0,.6),8.4,-146,20,70)])
    return Obj(c=c,up=up,an=dict(fa=fA[0],ca=g.capt_ad.P['capt'][0],fd=fD[0],cd=g.capt_dec.P['capt'][0]),ev=[(.75,'click',.6),(1.2,'motor',.45,2.4),(3.55,'beep',.6),(4.15,'beep2',.6),(5.0,'motor',.6,2.6),(7.0,'beep',.7),(7.6,'beep2',.8)])
# ------------------------------------------------------------------ v2.6
@shot(7.8)
def v26():
    c=common((.6,0,.6),1.1,600); G=mount('kits',c.R,skipse=INNER+('ferm26',)); g=G.g; f=group('ferm26',G.ra); K=lambda *k:[o for o in flat(f) if o['key'] in k]
    pl=K('contrepoids'); sc=K('m4x12','m3x12'); bar=K('barre'); wt=K('poids'); bg=sorted(K('bague'),key=lambda o:(o.matrix_basis@(sum((V(q) for q in o.bound_box),V())/8)).x); bq=bar[0].matrix_basis.copy(); show(K('A06'),True)
    def up(t):
        fly_in(pl,(150,0,0),t,.35,.6); fly_in(sc,(130,0,0),t,.95,.35,.09); fly_in(bar,(190,0,0),t,1.6,.8); fly_in(bg[:1],(300,0,0),t,2.2,.5); fly_in(wt,(380,0,0),t,2.5,.9); fly_in(bg[1:],(260,0,0),t,3.35,.5)
        G.ra.rotation_euler[2]=math.radians(-28*ease(ramp(t,4.2,5.6))+40*ease(ramp(t,5.6,7.6)))
        cammove(c.cam,t,[(0,(.4,0,.6),7.2,-40,14,70),(2.6,(1.1,0,.62),9.4,-52,15,70),(7.8,(.9,0,.6),11.2,-74,17,70)]); c.cam.data.shift_x=.05*ease(ramp(t,2.4,4.2))
    return Obj(c=c,up=up,an=dict(pl=pl[0],wt=wt[0]),ev=[(.35,'whoosh',.6),(.88,'clunk',.8)]+[(1.25+.09*i,'screw',.45) for i in range(4)]+[(1.7,'ratchet',.6),(2.55,'whoosh2',.6),(3.3,'heavy',1.),(3.8,'click',.6),(4.2,'motor',.45,3.3)])
# ------------------------------------------------------------------ v2.4 base
def basegroups(R,lat=48,az=0,kit=True):
    B=Obj(e={},g=Obj()); P=mt.pose24(lat,az)
    for k in SC['haut']['base']:
        g=group(k,R,M4(P[k])); B.g[k]=g; B.e[k]=g.e
    return B
def pose(B,lat,az,M=None):
    P=mt.pose24(lat,az); L=P['b7'] ; l0=mt.pose24(48,0)
    for k,e in B.e.items(): e.matrix_basis=M4(P[k])
    s=lambda la:(M4(mt.pose24(la,0)['b5']).inverted()@M4(mt.pose24(la,0)['b7'])).translation.z
    a=-(s(lat)-s(48))*2*math.pi; ax=V((25,0,0)); B.e['b6'].matrix_basis=M4(P['b6'])@Matrix.Translation(ax)@Matrix.Rotation(a,4,'Z')@Matrix.Translation(-ax)
    x=(P['b2'][0][3]-2.); r=-(math.tan(math.radians(az))*87.5)*2*math.pi; ax=V((0,-87.5,24)); q=Matrix.Translation(ax)@Matrix.Rotation(r,4,'X')@Matrix.Translation(-ax)
    for k in('b3v','bk2'): B.e[k].matrix_basis=M4(P[k])@q
    if M is not None: M.matrix_basis=M4(P['monture'])
@shot(13.6)
def v24():
    c=common((0,0,.8),1.1,700); B=basegroups(c.R); H=empty('HM',c.R); G=mount('kits',H,base=True,skipse=INNER+('ferm26',)); f26=group('ferm26',G.ra,only=('A06',),vis=False); mo=[]
    for o in bpy.data.objects:
        p=o
        while p is not None:
            if p==H: mo.append(o); break
            p=p.parent
    mo=[o for o in mo if o.type in('MESH','CURVE')]
    g=B.g; off=[]  # exploded offsets in the frame of each group
    def ex(k,keys,v): 
        for o in flat(g[k]):
            if keys is None or o['key'] in keys: off.append((o,V(v)))
    ex('b1',None,(0,0,-70)); ex('b2',None,(0,-95,-20)); ex('b3',('b02','h03'),(0,0,-25)); ex('b3',('b03e',),(120,0,0)); ex('b3',('b03w',),(-120,0,0)); ex('b3',('p10',),(-150,0,0)); ex('b4',None,(0,0,115)); ex('b5',None,(0,-60,30)); ex('b7',None,(0,-60,75)); ex('b6',None,(0,-60,-55)); ex('b3v',None,(0,-70,0)); ex('bk1',None,(-150,-40,0)); ex('bk2',None,(-190,-60,0)); ex('bk3',None,(0,-150,-10))
    for o in flat(g.b3):
        if o['key'] in('h11p','h12p','h13p','h08','h12s','h15c','h15e','h23p','h04p','h14p','h11b','p12d'):
            s=1 if (o.matrix_basis@(sum((V(q) for q in o.bound_box),V())/8)).x>0 else -1; off.append((o,V((s*165,0,0))))
        elif o['key'] in('h22j','h22a','h05a','h12a','h04a','p12b','p12c','h14v'): off.append((o,V((0,0,-45))))
    kit=[o for k in('bk1','bk2','bk3') for o in flat(g[k])]; off=[(o,v) for o,v in {o.name:(o,v) for o,v in off}.values()]
    LAT=[(4.4,48),(5.6,65),(7.6,20),(9.0,48)]; AZ=[(8.6,0),(9.5,8),(10.7,-8),(11.5,0)]
    def interp(K,t):
        if t<=K[0][0]: return K[0][1]
        for (a,x),(b,y) in zip(K,K[1:]):
            if t<=b: return x+(y-x)*ease((t-a)/(b-a))
        return K[-1][1]
    def up(t):
        k=1-ease(ramp(t,.5,2.5)); kk=1-eo(ramp(t,2.6,3.6))
        for o,v in off: o.location=V(o['home'])+v*(kk*1.6 if o in kit else k)
        show(kit,t>=2.6); pose(B,interp(LAT,t),interp(AZ,t),H); d=1-eo(ramp(t,3.6,4.35)); H.matrix_basis=H.matrix_basis@Matrix.Translation((0,0,190*d)); show(mo,t>=3.6)
        cammove(c.cam,t,[(0,(0,-.25,.95),12.4,-152,18,70),(2.6,(0,-.15,.62),6.8,-130,20,70),(4.3,(0,-.05,1.30),12.0,-146,14,70),(8.4,(0,0,1.30),12.4,-168,13,70),(10.0,(0,-.30,.70),6.6,-126,25,70),(11.4,(0,-.30,.70),6.6,-120,25,70),(13.6,(0,.0,1.30),12.6,-108,14,70)]); c.cam.data.shift_x=-.045; c.cam.data.shift_y=-.05
    return Obj(c=c,up=up,an=dict(wa=g.b6.P['p01'][0],wz=g.b3v.P['p02'][0],ma=g.bk3.P['k01l'][0],mz=g.bk1.P['k01z'][0],sc=g.b3.P['p10'][0],cr=g.b4.P['b04'][0]),ev=[(.5,'whoosh',.7),(1.1,'rattle',.5),(2.35,'clunk',.9),(2.6,'whoosh2',.6),(3.3,'plug',.8),(3.6,'whoosh',.6),(4.25,'heavy',.9),(4.5,'motor',.55,4.4),(8.7,'motor2',.55,2.8)])
# ------------------------------------------------------------------ calculations and documents
@shot(4.8)
def calc():
    c=common((0,0,0),.75,500); d=np.load(S+'mesh/fea.npz'); vm=np.clip(d['vm']/5.5,0,1)**.62; stops=np.array([[.03,.10,.42],[.02,.45,.72],[.10,.75,.45],[.95,.82,.10],[.92,.12,.08]]); x=vm*4; i=np.clip(x.astype(int),0,3); C=stops[i]+(stops[i+1]-stops[i])*(x-i)[:,None]
    me=bpy.data.meshes.new('fea'); me.from_pydata(d['v'].tolist(),[],d['t'].tolist()); me.update(); a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.hstack([C**2.0,np.ones((len(C),1))]).astype('f4').ravel()); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.set_sharp_from_angle(angle=math.radians(35))
    m=mat('FEA',(1,1,1),0.,.5); nt=m.node_tree; q=nt.nodes.new('ShaderNodeVertexColor'); q.layer_name='Col'; b=nt.nodes['Principled BSDF']; nt.links.new(q.outputs[0],b.inputs['Base Color']); nt.links.new(q.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.25; me.materials.append(m)
    p=empty('piv',c.R); o=bpy.data.objects.new('fea',me); link(o,p); o.location=(0,42,0); w=bpy.data.objects.new('mesh',me.copy()); link(w,p); w.location=(0,42,0); w.data.materials.clear(); w.data.materials.append(mat('wire',(.02,.05,.10),0,.6)); w.data.materials[0]; mo=w.modifiers.new('w','WIREFRAME'); mo.thickness=.22; mo.use_even_offset=False
    base=np.array(d['v']); U_=np.array(d['u']); 
    def up(t):
        p.rotation_euler=(math.radians(-52),0,math.radians(-60+26*t)); k=ease(ramp(t,.6,2.2)); o.scale=(1,1,1)
        co=(base+U_*k*900).astype('f4').ravel(); me.vertices.foreach_set('co',co); me.update(); w.data.vertices.foreach_set('co',co); w.data.update()
        c.cam.data.shift_x=.20; c.cam.data.shift_y=.0; cammove(c.cam,t,[(0,(0,0,0),7.6,-90,14,70),(4.8,(0,0,0),7.1,-90,14,70)])
    return Obj(c=c,up=up,an={},ev=[(0.,'scan',.55),(.6,'creak',.5),(1.0,'tick',.4),(1.6,'tick',.4),(2.2,'tick',.4),(2.8,'tick',.4)])
@shot(5.2)
def docs():
    c=common((0,0,0),.0,500,ls=False); W_=[('w-06',0),('w-05',0),('d24-1',0),('w-07',0),('d21-1',0),('w-03',0),('d22-2',0),('w-01',0),('d26-1',0),('w-04',0),('d22-1',0),('w-09',0),('d24b-1',0),('w-05',0),('w-08',0)]; L=[]
    for i,(n,_) in enumerate(W_):
        im=bpy.data.images.load(S+f'doc/b_{n}.png'); m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o_=nt.nodes.new('ShaderNodeOutputMaterial'); e=nt.nodes.new('ShaderNodeEmission'); x=nt.nodes.new('ShaderNodeTexImage'); x.image=im; nt.links.new(x.outputs[0],e.inputs[0]); e.inputs[1].default_value=1.15; nt.links.new(e.outputs[0],o_.inputs[0])
        h=1.; w=h*im.size[0]/im.size[1]; me=bpy.data.meshes.new(n); me.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); uv.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); me.materials.append(m); o=bpy.data.objects.new(n,me); link(o); r,q=i%3,i//3; L.append((o,(q-2)*1.62+(.4 if r==1 else 0),(1-r)*1.14,i))
    def up(t):
        for o,x,z,i in L:
            k=1-eo(ramp(t,.05+.055*i,.75+.055*i)); o.location=(x-.16*t+.25,.0+2.6*k*0-3.*k,z-1.2*k); o.rotation_euler=(.25*k,0,.5*k); o.hide_render=t<.05+.055*i
        cammove(c.cam,t,[(0,(.2,0,.0),5.6,-62,10,70),(5.2,(.15,0,.0),4.7,-104,5,70)])
    return Obj(c=c,up=up,an={},ev=[(.05+.055*i,'paper',.45) for i in range(15)]+[(2.0,'paper',.5),(2.9,'slide',.3),(3.7,'paper',.45),(4.9,'whoosh2',.5)])
# ------------------------------------------------------------------ finale
def telescope(par):
    """generic 100 mm refractor, a prop, along Z of the mount"""
    e=empty('OTA',par); wh=mat('T_white',(.93,.94,.95),0,.25,coat=.6); bk=mat('T_black',(.05,.05,.055),0,.45); gd=mat('T_gold',(.80,.10,.10),.6,.3); gl=mat('T_glass',(.10,.16,.30),0,.03,coat=1.)
    def cyl(r,z0,z1,m,x=0,y=0,n=96,r2=None):
        bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r2 or r,depth=z1-z0); o=bpy.context.object; o.parent=e; o.location=(x,y,(z0+z1)/2); o.data.materials.append(m)
        for p in o.data.polygons: p.use_smooth=len(p.vertices)==4
        return o
    def box(sx,sy,sz,x,y,z,m):
        bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.parent=e; o.scale=(sx,sy,sz); o.location=(x,y,z); o.data.materials.append(m); b=o.modifiers.new('b','BEVEL'); b.width=1.2; b.segments=2; return o
    cyl(56,-150,150,wh); cyl(66,140,262,wh); cyl(67.5,255,267,gd); cyl(60,261,265,gl); cyl(58,131,143,gd); cyl(58,-162,-148,bk,r2=58); cyl(46,-235,-160,bk); cyl(36,-300,-235,mat('T_al',(.75,.76,.78),1,.3)); cyl(39,-360,-300,gd); cyl(34,-372,-360,bk)
    for z in(-45,95): cyl(64,z-11,z+11,bk); box(30,50,22,62,0,z,bk)
    box(15,43,300,82,0,25,bk); return e
@shot(13.0)
def finale():
    c=common((0,0,1.4),1.15,1300); B=basegroups(c.R); H=empty('HM',c.R); G=mount('kits',H,base=True,skipse=INNER+('ferm26',)); f26=group('ferm26',G.ra); OT=telescope(G.dec.children[0]); OT.location=(-172,0,70)
    d=np.load(S+'mesh/A_trip.npz'); lo=[d['v'][d['t'][d['p']==i].ravel()][:,2].min() for i in range(len(d['n']))]; TR=asm('A_trip',c.R,'trip',drop=lambda n,it=iter(lo):next(it)>161); TR.location=(0,0,-174); TR.data.materials.clear(); TR.data.materials.append(mat('T_trip',(.20,.21,.24),.5,.4)); TR.data.polygons.foreach_set('material_index',np.zeros(len(TR.data.polygons),'i4'))
    for i in range(3): pass
    c.sky.rotation_euler=(.72,0,0); base=c.sky.rotation_euler.copy()
    # snow
    rnd=random.Random(7); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1); f0=bpy.context.object; f0.data.materials.append(mat('snow',(1,1,1),0,1,emit=1.1)); fl=[]
    for i in range(130):
        o=bpy.data.objects.new('fl',f0.data); link(o); s=.007+.021*rnd.random()**2.2; o.scale=(s,s,s); o.visible_shadow=False; fl.append((o,rnd.uniform(-8,8),rnd.uniform(-7,7),rnd.uniform(0,13),rnd.uniform(.35,.8),rnd.uniform(0,6.28)))
    f0.hide_render=True; HOME=48
    RA=[(.6,0),(3.4,-52),(5.0,-52),(8.2,38),(13,44)]; DE=[(1.0,0),(4.0,63),(5.4,63),(8.6,-40),(13,-40)]
    def interp(K,t):
        if t<=K[0][0]: return K[0][1]
        for (a,x),(b,y) in zip(K,K[1:]):
            if t<=b: return x+(y-x)*ease((t-a)/(b-a))
        return K[-1][1]
    pose(B,48,0,H)
    def up(t):
        G.ra.rotation_euler[2]=math.radians(interp(RA,t)); G.dec.rotation_euler[0]=math.radians(interp(DE,t)); c.sky.rotation_euler=(.72,0,.012*t)
        a=ease(ramp(t,1.5,4.5))
        for o,x,y,z,v,p in fl: zz=(z-v*t)%13; o.location=(x+.18*math.sin(t*.8+p),y,zz-6); o.hide_render=t<1.0
        cammove(c.cam,t,[(0,(0,0,1.35),23.,-152,9,60),(13,(0,0,1.1),24.5,-116,8,60)]); c.cam.data.shift_x=-.17*ease(ramp(t,2.6,5.0)); c.cam.data.shift_y=0
    return Obj(c=c,up=up,an={},ev=[(0.,'wind',.5,13.),(.6,'motor',.55,3.4),(5.0,'motor2',.5,3.6),(7.6,'bells',.5),(9.6,'bells',.4),(7.5,'relay',.7)])
TRP=(0,0,0)
# ------------------------------------------------------------------ cut: shot time t0..t1 shown in d seconds
CUT=dict(title=(0,3.9,3.9),byhand=(0,8.4,6.6),explode=(0,6.6,6.2),v21=(0,9.6,7.4),v22=(0,8.8,6.8),wiring=(.3,8.6,5.8),v23=(0,7.0,5.6),v24=(0,13.6,10.6),v25=(0,9.4,7.4),v26=(0,7.8,6.0),calc=(0,4.4,3.7),docs=(0,3.6,3.2),finale=(0,13.0,9.8))
# ------------------------------------------------------------------ run
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; name,mode=a[0],a[1]; SAMPLES=dict(still=12,draft=5,final=int(os.environ.get('FS','14')))[mode]; RES=(640,360) if mode!='final' else (1280,720)
    if 'big' in a: RES=(1280,720)
    import studio as _s
    t0=time.time(); f,d=SHOTS[name]; s=f(); sc=s.c.sc; t0_,t1_,d=CUT[name]; K=(t1_-t0_)/d; n=round(d*FPS); W,Hh=RES; TT=lambda i:t0_+i/FPS*K; ev=[[(e[0]-t0_)/K,e[1],e[2]]+[x/K for x in e[3:]] for e in s.ev if t0_-.2<=e[0]<t1_-.12]
    out=S+f'out/{mode}/{name}/'; os.makedirs(out,exist_ok=True); json.dump(dict(dur=d,n=n,ev=ev,t0=t0_,k=K),open(S+f'out/{name}.json','w')); print(name,'scène',round(time.time()-t0,1),'s',sum(len(o.data.polygons) for o in bpy.data.objects if o.type=='MESH'),'triangles',flush=True)
    def centre(x):
        if isinstance(x,(tuple,list)): return V(x)
        if x.type=='EMPTY': return x.matrix_world.translation
        return x.matrix_world@(sum((V(q) for q in x.bound_box),V())/8)
    def anchors(t):
        s.up(t); bpy.context.view_layer.update(); R={}
        for k,x in s.an.items():
            q=world_to_camera_view(sc,s.c.cam,centre(x)); R[k]=(round(q.x,4),round(1-q.y,4))
        return R
    if mode=='still':
        for x in a[2:]:
            if x=='big': continue
            t=float(x); A=anchors(t); sc.render.filepath=out+'%05.2f.png'%t; q=time.time(); bpy.ops.render.render(write_still=True); print(t,round(time.time()-q,2),A,flush=True)
    else:
        step=1 if mode=='final' else 3
        if s.an: json.dump([anchors(TT(i)) for i in range(n)],open(S+f'out/{name}.an.json','w'))
        bpy.app.handlers.frame_change_pre.append(lambda sc_,dg=None:s.up(TT(sc_.frame_current))); sc.frame_start=0; sc.frame_end=n-1; sc.frame_step=step; sc.render.filepath=out+'####'
        if len(a)>3: sc.frame_start,sc.frame_end=int(a[2]),int(a[3])
        q=time.time(); bpy.ops.render.render(animation=True); print(name,'rendu',round(time.time()-q,1),'s',n//step,'images',round((time.time()-q)/(n/step),3),'s/image',flush=True)
