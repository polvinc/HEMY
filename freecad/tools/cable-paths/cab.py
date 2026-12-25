"""Routes of the cables: centre line -> wires. Writes json (points of each wire, in the axes of the mount)."""
import sys, os, json, itertools; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import monture as m
from route import *
A=lambda *p:np.array(p,float)
def arrondi(V,R,pas=.5):
    """polyline with rounded corners"""
    V=[A(*v) for v in V]; P=[V[0]]
    for i in range(1,len(V)-1):
        a,b,c=V[i-1],V[i],V[i+1]; u=(a-b)/np.linalg.norm(a-b); w=(c-b)/np.linalg.norm(c-b); th=np.arccos(np.clip(u@w,-1,1)); r=R[i-1] if isinstance(R,(list,tuple)) else R
        if th>np.pi-1e-3: continue
        t=min(r/np.tan(th/2),.49*np.linalg.norm(a-b),.49*np.linalg.norm(c-b)); r=t*np.tan(th/2); s,e=b+u*t,b+w*t; ce=b+(u+w)/np.linalg.norm(u+w)*r/np.sin(th/2); ph=np.pi-th; x,y=(s-ce)/r,(e-ce)/r
        P+=[ce+r*(np.sin((1-k)*ph)*x+np.sin(k*ph)*y)/np.sin(ph) for k in np.linspace(0,1,max(4,int(ph*r/pas)+2))]
    P.append(V[-1]); return ech(P,pas)
def faisceau(C,d,deb=None,fin=None,l1=9.,l2=10.,forme=None):
    """wires of diameter d around the centre line C. deb, fin: real position of each wire at both ends"""
    C=ech(C,.5); n=len(deb if deb is not None else fin); T,N,B=repere(C); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; L=s[-1]
    slots={1:[(0,0)],2:[(-.5,0),(.5,0)],3:[(-.5,-.29),(.5,-.29),(0,.58)],4:[(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]}[n] if forme is None else forme; slots=np.array(slots)*d*1.03
    pr=lambda Q,i:np.array([[(np.array(q)-C[i])@N[i],(np.array(q)-C[i])@B[i]] for q in Q]); best=None
    f=pr(fin,-1) if fin is not None else None; g=pr(deb,0) if deb is not None else None
    for rot in np.arange(0,np.pi,np.pi/12):   # turn the pattern to avoid crossings
        c,q=np.cos(rot),np.sin(rot); S0=slots@np.array([[c,q],[-q,c]])
        for p in itertools.permutations(range(n)):
            S=S0[list(p)]; w=0
            for E in(f,g):
                if E is None: continue
                E=E-E.mean(0); w+=((E-S)**2).sum()
                for i,j in itertools.combinations(range(n),2): w+=30*max(0,-(E[i]-E[j])@(S[i]-S[j]))
            if best is None or w<best[0]: best=(w,S)
    S=best[1]; W=[]
    hh=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
    for i in range(n):
        off=N*S[i,0]+B*S[i,1]; X=C+off
        if deb is not None: k=(1-hh(s/l1))[:,None]; X=X*(1-k)+(C+(np.array(deb[i])-C[0]))*k
        if fin is not None: k=(1-hh((L-s)/l2))[:,None]; X=X*(1-k)+(C+(np.array(fin[i])-C[-1]))*k
        W.append(X)
    return W
def noeuds(P,tol=.06):
    """few points whose smooth curve stays within tol of P (the points that can be moved in FreeCAD)"""
    from scipy.interpolate import CubicSpline
    P=ech(P,.5); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; I=[0,len(P)//2,len(P)-1]
    while True:
        c=CubicSpline(s[I],P[I]); e=np.linalg.norm(c(s)-P,axis=1); k=int(e.argmax())
        if e[k]<tol or len(I)>60: return [[round(float(x),3) for x in P[i]] for i in I],float(e[k])
        I=sorted(set(I+[k]))
def entre_fils(W,d):
    return min((cKDTree(ech(a,.3)).query(ech(b,.3))[0].min()-d for a,b in itertools.combinations(W,2)),default=9)
class Fil:
    def __init__(s,nom,P,d,a=3.,b=3.,ign=(),mob=2.,grp=None): s.nom,s.P,s.d,s.a,s.b,s.ign,s.mob,s.grp=nom,ech(P,.8),d,a,b,ign,mob,grp or nom; s.P0=ech(P,.3); s.t0=cKDTree(s.P0)
def relaxe(s,F,it=780,laisse=1.2,marge=.4,raide=.02,flex=.10,verbe=True):
    """all the wires straighten together, keep off one another and off the parts. The ends (a and b mm) do not move"""
    for tour in range(6):
        fini=tour>=4; cap=.035 if fini else .1; rep=1.9 if fini else 1.2
        X=np.concatenate([f.P for f in F]); n=[len(f.P) for f in F]; o=np.r_[0,np.cumsum(n)]; w=np.repeat(np.arange(len(F)),n); r=np.array([f.d/2 for f in F])[w]; mb=np.array([f.mob for f in F])[w]
        L=np.concatenate([np.r_[0,np.cumsum(np.linalg.norm(np.diff(f.P,axis=0),axis=1))] for f in F]); fin=np.array([L[o[i+1]-1] for i in range(len(F))])[w]
        fixe=(L<np.array([f.a for f in F])[w])|(fin-L<np.array([f.b for f in F])[w]); fixe|=(X[:,0]<-9)&(X[:,1]>-8)&(X[:,2]>98.2)&(X[:,2]<100.6)&np.array([f.nom.startswith('moteur') for f in F])[w]; fixe[o[:-1]]=True; fixe[o[1:]-1]=True; lib=~fixe
        ig=[np.array([any(t in q for t in f.ign) for q in s.N]) for f in F]; gr=[[j for j,e in enumerate(F) if e.grp==f.grp and e is not f and len(e.P)] for f in F]; vois={H:(np.maximum(np.arange(len(X))-H,o[:-1][w]),np.minimum(np.arange(len(X))+H,o[1:][w]-1)) for H in(1,2,4,7)}; near=(L<2.6)|(fin-L<5)   # near its own socket a wire may touch the socket
        i1=np.arange(len(X)); g=np.maximum(i1-1,o[:-1][w]); h=np.minimum(i1+1,o[1:][w]-1)
        for k in range(it//6):
            Y=X+raide*((X[g]+X[h])/2-X)
            for H,c in((1,.09),(2,.11),(4,.14),(7,.14)):   # stiffness, at three scales
                a,b=vois[H]; M=(X[a]+X[b])/2-X; bon=(np.arange(len(X))-a==H)&(b-np.arange(len(X))==H); M[~bon]=0; Y+=c*(M-(M[a]+M[b])/2)
            D=Y-X; D*=np.minimum(1,cap/np.maximum(np.linalg.norm(D,axis=1),1e-9))[:,None]; X[lib]+=D[lib]   # small steps: a wire can never jump through a part
            if k%4==0:
                for a,f in enumerate(F):
                    q=slice(o[a],o[a+1]); dd,jj=f.t0.query(X[q]); v=f.P0[jj]-X[q]; e=np.clip(dd-laisse,0,.2)*.5; X[q]+=np.where(lib[q],e/np.maximum(dd,1e-6),0)[:,None]*v
            d,j=s.t.query(X,distance_upper_bound=4); ok=np.isfinite(d); jj=np.minimum(j,len(s.Q)-1); own=np.array([ig[a][s.K[b]] for a,b in zip(w,jj)])&near; q=np.where(ok&~own,np.clip(r+marge-np.where(ok,d,9),0,.35),0); v=X-s.Q[jj]; v/=np.maximum(np.linalg.norm(v,axis=1),1e-6)[:,None]; X[lib]+=(v*q[:,None])[lib]
            d,j=s.tm.query(X,distance_upper_bound=7); ok=np.isfinite(d); jj=np.minimum(j,s.tm.n-1); q=np.where(ok,np.clip(r+mb-np.where(ok,d,9),0,.2),0); v=X-s.tm.data[jj]; v/=np.maximum(np.linalg.norm(v,axis=1),1e-6)[:,None]; X[lib]+=(v*q[:,None])[lib]
            t=cKDTree(X); p=t.query_pairs(2*r.max()+.2,output_type='ndarray')
            if len(p):
                a,b=p[:,0],p[:,1]; m=(w[a]!=w[b])|(abs(L[a]-L[b])>6); a,b=a[m],b[m]; v=X[a]-X[b]; dd=np.linalg.norm(v,axis=1); e=np.clip(r[a]+r[b]+.06-dd,0,.25); v=v/np.maximum(dd,1e-6)[:,None]*(e*.5)[:,None]; D=np.zeros_like(X); C=np.zeros(len(X)); np.add.at(D,a,v); np.add.at(D,b,-v); np.add.at(C,a,e>0); np.add.at(C,b,e>0); X[lib]+=(D/np.maximum(C,1)[:,None]*rep)[lib]
        for i,f in enumerate(F): f.P=ech(X[o[i]:o[i+1]],.8)
    for f in F:
        for _ in range(3):
            P=f.P; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; Q=P.copy(); Q[1:-1]=P[1:-1]*.5+(P[:-2]+P[2:])*.25; k=(np.minimum(L,L[-1]-L)>.7)[:,None]; f.P=np.where(k,Q,P)
    if verbe: rapport(s,F)
def rapport(s,F,mini=.0):
    for i,f in enumerate(F):
        P=ech(f.P,.4); L=np.linalg.norm(np.diff(P,axis=0),axis=1).sum(); d,q=s.t.query(P); c=slice(int(min(f.a,L/3)/.4),len(P)-int(min(f.b,L/3)/.4)); ig=np.array([any(t in n for t in f.ign) for n in s.N]); d=np.where(ig[s.K[q]],99,d); k=np.argmin(d[c])+c.start; dm=s.tm.query(P)[0].min()-f.d/2
        o=min(((cKDTree(ech(g.P,.4)).query(P)[0].min()-(g.d+f.d)/2,g.nom) for g in F if g is not f),default=(9,'')); PR=ech(f.P,1.); R=courb(PR); kr=int(R.argmin()); oo=min(((*(lambda D:(D.min()-(g.d+f.d)/2,tuple(int(x) for x in P[D.argmin()])))(cKDTree(ech(g.P,.4)).query(P)[0]),) for g in F if g is not f),default=(9,0)); print(f'{f.nom:26s} L {L:5.0f} | parts {d[k]-f.d/2:5.2f} {s.N[s.K[q[k]]].split("|")[-1][:44]:44s} {tuple(int(x) for x in P[k])} | mobile {dm:4.1f} | other wire {o[0]:5.2f} {o[1][:18]:18s} {oo[1]} | radius {R.min():4.1f} en {tuple(int(x) for x in PR[kr])} ({kr}/{len(PR)})')

def adoucit(P,R0,it=1500,pas=.4):
    """opens the bends that are tighter than R0, the two ends stay"""
    P=ech(P,pas)
    for k in range(it):
        a=P[1:-1]-P[:-2]; b=P[2:]-P[1:-1]; la,lb=np.linalg.norm(a,axis=1),np.linalg.norm(b,axis=1); c=np.linalg.norm(a/la[:,None]-b/lb[:,None],axis=1)/((la+lb)/2); bad=c>1/R0
        if not bad.any(): break
        w=np.convolve(np.r_[0,bad.astype(float),0],np.ones(9),'same')[...]; w=np.clip(w,0,1)*.5; w[0]=w[-1]=0; Q=P.copy(); Q[1:-1]=(P[:-2]+P[2:])/2; P=P+(Q-P)*w[:,None]
        if k%40==39: P=ech(P,pas)
    return P,float(1/max(c.max(),1e-9))
def finit(s,F,tours=14,verbe=True):
    """last step: bends opened to a real radius and contacts removed, in turns. Then prints what is left"""
    ig=[np.array([any(t in n for t in f.ign) for n in s.N]) for f in F]
    for k in range(tours):
        for f in F: f.P,f.R=adoucit(f.P,1.12*f.d,it=80 if k<tours-1 else 25); f._t=cKDTree(f.P)
        for f,g in zip(F,ig):
            for _ in range(6):
                X=f.P; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))]; bout=np.minimum((L-f.a)/1.5,(L[-1]-L-f.b)/1.5); lib=np.clip(bout,0,1); d,j=s.t.query(X); near=(L<max(2.6,f.a))|(L[-1]-L<max(5,f.b)); own=g[s.K[j]]&near; q=np.where(own,0,np.clip(f.d/2+.1-d,0,.3)); v=X-s.Q[j]; D=v/np.maximum(d,1e-6)[:,None]*q[:,None]
                for h in F:
                    if h is f or (h.grp==f.grp and f.grp=='usbp'): continue
                    dd,jj=h._t.query(X); v=X-h.P[jj]; e=np.clip((f.d+h.d)/2+.02-dd,0,.2)*.5; D+=v/np.maximum(dd,1e-6)[:,None]*e[:,None]
                if not np.abs(D).max()>1e-3: break
                n=5; K=np.hanning(2*n+3)[1:-1]; K/=K.max(); mx=np.stack([np.convolve(np.pad(D[:,i],n,'edge'),K/K.sum()*1.6,'valid') for i in range(3)],1); f.P=X+mx*lib[:,None]
            f._t=cKDTree(f.P)
    for f in F: del f._t
    if verbe: rapport(s,F)
