#!/usr/bin/env python3
"""Two Yagis on HEMY in alt-az: balance, clearances, wind forces and torques.
Frame of the mount (measured in 3D, geom.txt): RA = azimuth axis = Z up; DEC = elevation axis = X at z = 0.070; saddle plane at x = -0.0785.
Antennas: t = pointing direction, u = along the cross boom (up when elevation = 0), x = distance from the azimuth axis (negative, saddle side). Metres, N, N.m."""
import itertools, math
import numpy as np
G,RHO,CD=9.81,1.25,1.2; ZE=0.070
class Cyl:
    def __init__(s,name,a,b,d,cd=CD,m=0.0,grp=''): s.name,s.a,s.b,s.d,s.cd,s.m,s.grp=name,np.array(a,float),np.array(b,float),d,cd,m,grp   # ends in (x,t,u)
def yagi(name,x0,u0,tr,L,db,pos,lens,d,m,cross=True,angle=0.0):
    """boom + elements; cross = two planes, angle 0 = one plane along x and one along u, 45 = X"""
    P=[Cyl(name+' boom',(x0,tr,u0),(x0,tr+L,u0),db,m=m,grp=name)]
    for p,l in zip(pos,lens):
        for k in((0,1) if cross else (0,)):
            c,s=math.cos(math.radians(angle+90*k)),math.sin(math.radians(angle+90*k)); P.append(Cyl('%s element at %.2f m, %s'%(name,p,'x' if k==0 else 'u'),(x0-c*l/2,tr+p,u0-s*l/2),(x0+c*l/2,tr+p,u0+s*l/2),d,grp=name))
    return P
IN=0.0254
# antennas: length, boom diameter, element positions, element lengths, element diameter, mass, maker's wind area m2 (or None), beam width
def spread(n,L,a=0.03,b=0.05): return list(np.linspace(a,L-b,n))
ANT={'2MCP8A':dict(L=64*IN,db=IN,n=4,l=(1.048,0.93),d=0.0048,m=1.814,A=0.5*0.0929,cross=True),
     '436CP16':dict(L=65.75*IN,db=IN,n=8,l=(0.349,0.30),d=0.0048,m=1.814,A=0.4*0.0929,cross=True),
     'X-Quad 2m':dict(L=1.46,db=0.025,n=6,l=(1.0,0.95),d=0.008,m=2.585,A=None,cross=True),
     'X-Quad 70cm':dict(L=1.27,db=0.020,n=9,l=(0.34,0.32),d=0.006,m=1.588,A=None,cross=True),
     'A144S5':dict(L=0.95,db=0.020,n=5,l=(1.09,0.93),d=0.0094,m=0.816,A=None,cross=False),
     'A430S10':dict(L=43*IN,db=0.016,n=10,l=(0.34,0.30),d=0.0064,m=0.635,A=0.07,cross=False)}
PAIRS={'M2 LEO-Pack (2MCP8A + 436CP16)':('2MCP8A','436CP16'),'WiMo X-Quad 2 m + 70 cm':('X-Quad 2m','X-Quad 70cm'),'Diamond A144S5 + A430S10':('A144S5','A430S10')}
def build(pair,x0=-0.24,half=0.6,tr=None,rear=True,angle=0.0,parts=True):
    a,b=[ANT[k] for k in PAIRS[pair]]
    # u positions: the heavier antenna nearer, sum of the lever arms = 2*half
    ua=2*half*b['m']/(a['m']+b['m']); ub=ua-2*half
    def make(tr):
        P=[]
        for nm,q,u in((PAIRS[pair][0],a,ua),(PAIRS[pair][1],b,ub)): P+=yagi(nm,x0,u,tr,q['L'],q['db'],spread(q['n'],q['L']),np.linspace(q['l'][0],q['l'][1],q['n']),q['d'],q['m'],q['cross'],angle)
        if parts:
            xc=x0+0.040      # cross boom 35 mm behind the antenna booms
            P+=[Cyl('cross boom',(xc,tr,ub-0.05),(xc,tr,ua+0.05),0.035,m=0.56*(2*half+0.1)+0.2,grp='cross')]
            P+=[Cyl('beam 40x40',(-0.1135,min(tr,0)-0.05,0),(-0.1135,0.15,0),0.040,cd=2.0,m=1.5*(0.2-min(tr,0)),grp='beam')]
            P+=[Cyl('stand-off',(-0.1335,tr,0),(xc+0.0175,tr,0),0.040,cd=2.0,m=0.4,grp='beam')]
            P+=[Cyl('dovetail bar',(-0.086,-0.10,0),(-0.086,0.10,0),0.045,cd=2.0,m=0.30,grp='beam')]
        return P
    if tr is None:
        f=lambda tr:sum(c.m*(c.a+c.b)[1]/2 for c in make(tr)); lo,hi=-1.6,0.0
        for _ in range(50):
            mid=(lo+hi)/2
            if f(mid)>0: hi=mid
            else: lo=mid
        tr=(lo+hi)/2
    return make(tr),tr,ua,ub
def world(p,el):
    """(x,t,u) -> (X,Y,Z), pointing along +Y at elevation 0"""
    c,s=math.cos(el),math.sin(el); p=np.asarray(p); return np.stack([p[...,0],p[...,1]*c-p[...,2]*s,ZE+p[...,1]*s+p[...,2]*c],-1)
def torques(P,el,V,box=True):
    """per member: force vector, torque on azimuth (Z axis) and on elevation (X axis at ZE)"""
    F=[];R=[]
    for c in P:
        a,b=world(c.a,el),world(c.b,el); L=np.linalg.norm(b-a); k=(b-a)/L; vn=V-k*(V@k); F.append(0.5*RHO*c.cd*c.d*L*np.linalg.norm(vn)*vn); R.append((a+b)/2)
    F,R=np.array(F),np.array(R); M=np.cross(R-np.array([0,0,ZE]),F); return F,R,M
def scan(P,v=25.0,els=range(0,91,5),partial=False):
    out=[]
    for e in els:
        for w in range(0,360,10):
            for up in(-10,0,10):
                V=v*np.array([math.cos(math.radians(w))*math.cos(math.radians(up)),math.sin(math.radians(w))*math.cos(math.radians(up)),math.sin(math.radians(up))]); F,R,M=torques(P,math.radians(e),V)
                g={}
                for c,m in zip(P,M): g[c.grp]=g.get(c.grp,0)+m
                g=np.array(list(g.values()))
                def tot(i):
                    x=g[:,i]; s=x.sum()
                    if partial: s=max((x[x>0].sum()+0.5*x[x<0].sum()),-(x[x<0].sum()+0.5*x[x>0].sum()),key=abs)      # a gust on one side: the parts that help get half of the pressure
                    return abs(s)
                Fm=np.array([0.5*RHO*1.2*0.106*0.13*v*V[0],0.5*RHO*1.2*0.106*0.13*v*V[1],0]); Ft=F.sum(0)
                Mc=np.cross(R-np.array([0,0,-0.044]),F).sum(0)+np.cross([0,0,0.105],Fm)
                out.append((e,w,up,tot(2),tot(0),np.linalg.norm(Ft[:2]+Fm[:2]),np.hypot(Mc[0],Mc[1])))
    return np.array(out)
def mass(P): m=sum(c.m for c in P); cg=sum(c.m*(c.a+c.b)/2 for c in P)/m; return m,cg
# ---- clearances
def dbox(p,lo,hi): d=np.maximum(np.maximum(lo-p,p-hi),0); return np.linalg.norm(d,axis=-1)
def dcyl(p,r,z0,z1): dr=np.maximum(np.hypot(p[...,0],p[...,1])-r,0); dz=np.maximum(np.maximum(z0-p[...,2],p[...,2]-z1),0); return np.hypot(dr,dz)
OBST={'box of the mount':lambda p:dbox(p,np.array([-.057,-.057,-.003]),np.array([.055,.055,.130])),'handle and Wi-Fi antenna':lambda p:dbox(p,np.array([-.045,-.05,.122]),np.array([-.006,.05,.157])),
      'finder shoe':lambda p:dbox(p,np.array([-.036,-.075,.056]),np.array([.021,-.047,.098])),'foot, clamp and top plate':lambda p:dcyl(p,.075,-.085,-.009),'mast 50 mm':lambda p:dcyl(p,.025,-2.5,-.085)}
def clear(P,els):
    best={}
    for e in els:
        for c in P:
            if c.grp=='beam' and c.name in('dovetail bar',): continue
            s=np.linspace(0,1,120)[:,None]; p=world(c.a+(c.b-c.a)*s,math.radians(e))
            for o,f in OBST.items():
                d=f(p).min()-c.d/2
                if o not in best or d<best[o][0]: best[o]=(d,e,c.name)
    return best
if __name__=='__main__':
    CAP=dict(az=(('moving at 2 deg/s, 12 V',28.9),('powered, at rest',39.6),('brake, project limit',20.0),('brake, best',26.2)),el=(('moving at 2 deg/s, 12 V',28.9),('powered, at rest',39.6),('no power, low estimate',7.0),('no power, high estimate',34.0)))
    print('== wind area: this model, side view, no shielding, against the maker')
    for k,q in ANT.items():
        l=np.linspace(q['l'][0],q['l'][1],q['n']).sum()*q['d']; side=q['L']*q['db']+l; print('  %-12s boom %.4f + elements of one plane %.4f = %.4f m2   maker %s   force at 25 m/s %.0f N'%(k,q['L']*q['db'],l,side,'%.4f'%q['A'] if q['A'] else 'not given',0.5*RHO*CD*side*625))
    for pair in PAIRS:
        for nm,kw in(('balanced: cross boom behind the mount',dict()),('not balanced: cross boom on the elevation axis',dict(tr=0.0))):
            P,tr,ua,ub=build(pair,**kw); m,cg=mass(P); print('\n==',pair,'|',nm); print('  rear ends at t = %.2f m, antennas at u = %+.2f and %+.2f m, mass on the saddle %.2f kg, centre of gravity x %.3f t %.3f u %.3f m -> gravity torque on elevation %.1f N.m, on azimuth 0 (vertical axis), tilt on the azimuth bearing %.1f N.m'%(tr,ua,ub,m,*cg,m*G*math.hypot(cg[1],cg[2]),m*G*math.hypot(cg[0],cg[1])))
            for lab,part in(('even wind',False),('gust on one side',True)):
                r=scan(P,partial=part); ia,ie=r[:,3].argmax(),r[:,4].argmax()
                print('  25 m/s, %-16s: azimuth %5.1f N.m (el %d, wind from side angle %d), elevation %5.1f N.m (el %d, wind %d); force %.0f N, moment at the clamp %.0f N.m, at the foot of a 2 m mast %.0f N.m'%(lab,r[ia,3],r[ia,0],r[ia,1],r[ie,4],r[ie,0],r[ie,1],r[:,5].max(),r[:,6].max(),r[:,6].max()+r[:,5].max()*2))
                if part:
                    gr=m*G*math.hypot(cg[1],cg[2])
                    for ax,t,g0 in(('az',r[:,3].max(),0),('el',r[:,4].max(),gr)):
                        print('    wind speed held, %s: '%ax+'; '.join('%s %s'%(n,'%.0f m/s (%.0f km/h)'%(25*math.sqrt((c-g0)/t),90*math.sqrt((c-g0)/t)) if c>g0 else 'NOT HELD, gravity alone %.0f N.m'%g0) for n,c in CAP[ax]))
                    print('    parking: worst torque over all wind directions, by elevation: '+', '.join('%d deg: az %.0f el %.0f'%(e,r[r[:,0]==e][:,3].max(),r[r[:,0]==e][:,4].max()) for e in(0,15,30,45,60,75,90)))
    print('\n== clearances, M2 LEO-Pack balanced, mm: smallest over the elevations')
    for ang in(0,45):
        for x0 in(-0.17,-0.24,-0.30,-0.45,-0.60):
            P,tr,ua,ub=build('M2 LEO-Pack (2MCP8A + 436CP16)',x0=x0,angle=ang)
            for lab,els in(('0..90',range(0,91)),('0..180',range(0,181))):
                b=clear(P,els); print('  elements %s, x0 %.2f, el %-6s: '%('+' if ang==0 else 'x',x0,lab)+'; '.join('%s %.0f (el %d, %s)'%(o,1000*v[0],v[1],v[2]) for o,v in b.items()))
