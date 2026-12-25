"""Clearance and routing tools on the meshes of a mount. Everything in mm, axes of the mount."""
import numpy as np, os, heapq
from scipy.spatial import cKDTree
from scipy.interpolate import splprep, splev
from scipy.ndimage import distance_transform_edt, map_coordinates
S=os.environ.get('HEMY_TRAJETS','/tmp/hemy-trajets')+'/'
BOX=np.array([[-92,-52,-28],[56,52,132.]])
def echant(h,pas=.45):
    f=S+f'pts_{h}.npz'
    if os.path.exists(f): z=np.load(f); return z['Q'],z['K'],z['N']
    z=np.load(S+f'maille_{h}.npz'); P,T,K,N=z['P'],z['T'],z['K'],z['N']; A,B,C=P[T[:,0]],P[T[:,1]],P[T[:,2]]
    ok=np.all((np.maximum(np.maximum(A,B),C)>BOX[0])&(np.minimum(np.minimum(A,B),C)<BOX[1]),1); A,B,C,K=A[ok],B[ok],C[ok],K[ok]
    ar=np.linalg.norm(np.cross(B-A,C-A),axis=1)/2; rng=np.random.default_rng(1); n=np.maximum(1,np.ceil(ar/(pas*pas)*1.6)).astype(int); n=np.minimum(n,60000)
    i=np.repeat(np.arange(len(A)),n); u,v=rng.random((2,len(i))); s=u+v>1; u[s],v[s]=1-u[s],1-v[s]; Q=A[i]+(B-A)[i]*u[:,None]+(C-A)[i]*v[:,None]; k=K[i]; m=np.all((Q>BOX[0])&(Q<BOX[1]),1); Q,k=Q[m],k[m]
    # one point per small cell keeps the cloud light
    c=np.floor(Q/.3).astype(np.int64); key=((c[:,0]+4000)*20000+(c[:,1]+4000))*20000+(c[:,2]+4000); _,j=np.unique(key*1000+k,return_index=True); Q,k=Q[j].astype('f4'),k[j]; np.savez(f,Q=Q,K=k,N=N); return Q,k,N
MOB=('ulley','elt','wave generator','C08 Arbre','Home : Drapeau')
class Scene:
    def __init__(s,h,sans=()):
        Q,K,N=echant(h); s.N=N; ex=np.array([any(t in n for t in sans) for n in N]); m=~ex[K]; s.Q,s.K=Q[m],K[m]; s.t=cKDTree(s.Q); mb=np.array([any(t in n for t in MOB) for n in N]); s.mob=mb; mm=mb[s.K]; s.tm=cKDTree(s.Q[mm]); s.extra=[]
    def ajoute(s,nom,P,r):
        """a cable already drawn becomes an obstacle: points on its surface"""
        P=np.asarray(P); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; a=np.cross(T,[.3,.5,.81]); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(T,a); W=[P+r*(np.cos(q)*a+np.sin(q)*b) for q in np.linspace(0,2*np.pi,12,endpoint=False)]; W=np.concatenate(W).astype('f4'); s.N=np.append(s.N,nom); s.Q=np.concatenate([s.Q,W]); s.K=np.append(s.K,np.full(len(W),len(s.N)-1)); s.t=cKDTree(s.Q)
    def jeu(s,P,r,ign=()):
        """clearance of a cable of radius r along P: (distance, name) at each point"""
        P=np.asarray(P); ig={i for i,n in enumerate(s.N) if any(t in n for t in ign)}; d,i=s.t.query(P,k=1 if not ig else 400,distance_upper_bound=40)
        if not ig: return d-r,s.K[np.minimum(i,len(s.K)-1)]
        D=np.full(len(P),40.); W=np.zeros(len(P),int)
        for a in range(len(P)):
            for dd,ii in zip(d[a],i[a]):
                if ii<len(s.K) and s.K[ii] not in ig: D[a]=dd; W[a]=s.K[ii]; break
        return D-r,W
    def grille(s,lo,hi,h=.5):
        ax=[np.arange(l,u+h/2,h) for l,u in zip(lo,hi)]; G=np.stack(np.meshgrid(*ax,indexing='ij'),-1); d,_=s.t.query(G.reshape(-1,3),workers=6); return ax,d.reshape(G.shape[:3])
    def chemin(s,a,b,r,lo,hi,h=.5,marge=.4,mob=3.,k=6.):
        """cheapest way from a to b for a cable of radius r in the box lo..hi"""
        ax,D=s.grille(lo,hi,h); G=np.stack(np.meshgrid(*ax,indexing='ij'),-1); dm,_=s.tm.query(G.reshape(-1,3),workers=6,distance_upper_bound=r+mob+4); dm=dm.reshape(D.shape); E=D-r; Em=np.where(np.isfinite(dm),dm,99)-r-mob
        cost=1+k*np.clip(1.5-E,0,3)**2/2+20*np.clip(-Em,0,None); fr=(E>=marge); n=lambda p:tuple(int(np.clip(round((p[i]-lo[i])/h),0,D.shape[i]-1)) for i in range(3)); A,B=n(a),n(b)
        for q,p in((A,a),(B,b)):   # free the ends, which sit in their socket
            c=np.linalg.norm(G-np.array(p),axis=-1)<max(3.,2*r); fr|=c
        dist={A:0}; pr={}; H=[(0,A)]; V=[(x,y,z) for x in(-1,0,1) for y in(-1,0,1) for z in(-1,0,1) if (x,y,z)!=(0,0,0)]; L=[h*(x*x+y*y+z*z)**.5 for x,y,z in V]; vu=np.zeros(D.shape,bool); sh=D.shape
        while H:
            q,c=heapq.heappop(H)
            if vu[c]: continue
            vu[c]=True
            if c==B: break
            for v,l in zip(V,L):
                e=(c[0]+v[0],c[1]+v[1],c[2]+v[2])
                if min(e)<0 or e[0]>=sh[0] or e[1]>=sh[1] or e[2]>=sh[2] or vu[e] or not fr[e]: continue
                w=q+l*cost[e]
                if w<dist.get(e,1e9): dist[e]=w; pr[e]=c; heapq.heappush(H,(w,e))
        if B not in pr: return None
        P=[B]
        while P[-1]!=A: P.append(pr[P[-1]])
        P=np.array([[ax[i][c[i]] for i in range(3)] for c in P[::-1]]); P[0]=a; P[-1]=b; return P
    def detend(s,P,r,marge=.5,mob=3.,it=500,pas=1.,fixe=(3,3),raide=.25,ign=()):
        """the cable straightens itself and is pushed away from the parts; the first and last points stay"""
        P=ech(P,pas); n=len(P); X=P.copy(); m=np.ones(n,bool); m[:fixe[0]]=False; m[n-fixe[1]:]=False; ig=np.array([any(t in q for t in ign) for q in s.N])
        for k in range(it):
            Y=X.copy(); Y[1:-1]+=raide*((X[:-2]+X[2:])/2-X[1:-1]); Z=Y.copy(); Z[2:-2]+=-.08*(X[:-4]-4*X[1:-3]+6*X[2:-2]-4*X[3:-1]+X[4:]); X[m]=Z[m]
            d,i=s.t.query(X); i=np.minimum(i,len(s.Q)-1); q=np.clip(r+marge-d,0,.4); q[ig[s.K[i]]]=0; v=X-s.Q[i]; v/=np.maximum(np.linalg.norm(v,axis=1),1e-6)[:,None]; X[m]+=(v*q[:,None])[m]
            d,i=s.tm.query(X); q=np.clip(r+mob-d,0,.4); v=X-s.tm.data[i]; v/=np.maximum(np.linalg.norm(v,axis=1),1e-6)[:,None]; X[m]+=(v*q[:,None])[m]
        return X
    def bilan(s,nom,P,r,ign=(),bout=3):
        P=ech(P,.5); d,w=s.jeu(P,r,ign); dm,_=s.tm.query(P); L=np.linalg.norm(np.diff(P,axis=0),axis=1).sum(); j=int(bout/.5); c=slice(j,len(P)-j); i=np.argmin(d[c])+j; k=courb(P); g=np.argmin(dm)
        print(f'{nom:34s} L {L:5.0f} | min clearance {d[i]:5.2f} en {tuple(np.round(P[i],1))} {s.N[w[i]][:70]} | mobile {dm.min()-r:5.1f} en {tuple(np.round(P[g]))} | min radius {k[c].min():4.1f}'); return d,w
def ech(P,pas=1.):
    P=np.asarray(P,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; k=np.r_[True,np.diff(d)>1e-9]; P,d=P[k],d[k]; s=np.linspace(0,d[-1],max(6,int(round(d[-1]/pas))+1)); return np.c_[[np.interp(s,d,P[:,i]) for i in range(3)]].T
def courb(P):
    a,b,c=P[:-2],P[1:-1],P[2:]; u,v,w=b-a,c-b,c-a; A=np.linalg.norm(np.cross(u,v),axis=1); R=np.linalg.norm(u,axis=1)*np.linalg.norm(v,axis=1)*np.linalg.norm(w,axis=1)/np.maximum(2*A,1e-9); return np.r_[99,np.minimum(R,99),99]
def lisse(P,s=.05,n=None):
    """smooth spline through the points; s = mean square distance allowed (mm2)"""
    P=ech(P,1.); t,_=splprep(P.T,s=s*len(P),k=3); L=np.linalg.norm(np.diff(P,axis=0),axis=1).sum(); return np.array(splev(np.linspace(0,1,n or int(L*2)+2),t)).T
def repere(P):
    """frame carried along the cable without twist: normals N, B"""
    T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; a=np.cross(T[0],[0,0,1.]) if abs(T[0][2])<.9 else np.cross(T[0],[0,1.,0]); a/=np.linalg.norm(a); N=[a]
    for i in range(1,len(P)): a=a-T[i]*(a@T[i]); a/=np.linalg.norm(a); N.append(a)
    N=np.array(N); return T,N,np.cross(T,N)
def carte(s,ax,v,u,w,dw=1.,pas=1.):
    U=np.arange(u[0],u[1],pas); W=np.arange(w[0],w[1],dw); G=np.zeros((len(W),len(U),3)); o=[i for i in range(3) if i!=ax]; G[...,ax]=v; G[...,o[0]]=U; G[...,o[1]]=W[:,None]; d,_=s.t.query(G.reshape(-1,3)); d=d.reshape(len(W),len(U)); print('coupe','xyz'[ax],'=',v,'| colonnes','xyz'[o[0]],u,'| lignes','xyz'[o[1]],w)
    for j in range(len(W)-1,-1,-1): print('%6.1f '%W[j]+''.join(' .:-=+*#%@'[int(min(9,q/.35))] for q in d[j]))
