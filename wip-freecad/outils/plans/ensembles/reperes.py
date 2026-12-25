"""where the numbered circles of an exploded view go: points well inside the visible part, lines that cross as few other parts as possible.
Works from the maps of zones.py, without FreeCAD."""
import math, re, numpy as np
from scipy import ndimage as ND
R=3.7                                   # radius of the circles, mm of paper
SUITE=re.compile(r'Fins? de course.* - (bornes|levier|borne coupée|galets)')      # pieces of a bought switch: no row of their own
def etale(L,pas,a,b):
    """places along a line, at least `pas` apart, as near as possible to the wanted ones, between a and b"""
    L=sorted(L,key=lambda q:q[0]); B=[]
    for v,k in L:
        B.append([v,1,[k]])
        while len(B)>1 and B[-2][0]+(B[-2][1]+B[-1][1])/2*pas>B[-1][0]: q=B.pop(); p=B.pop(); n=p[1]+q[1]; B.append([(p[0]*p[1]+q[0]*q[1])/n,n,p[2]+q[2]])
    out={}
    for c,n,ks in B:
        for i,k in enumerate(ks): out[k]=c+(i-(n-1)/2)*pas
    K=[k for _,_,ks in B for k in ks]
    for i,k in enumerate(K): out[k]=max(out[k],a+i*pas)
    for i,k in enumerate(reversed(K)): out[k]=min(out[k],b-i*pas)
    return out
def candidats(ids,G,px,e,img=None,fant=False,centre=None,large=3.):
    """points (u, w) of the picture in mm of model, best first: [(u, w, depth in mm of paper, price)] and whether the part is hidden"""
    m=np.isin(ids,G); L=[]
    if m.any():
        r,c=np.flatnonzero(m.any(1)),np.flatnonzero(m.any(0)); r0,c0=r[0],c[0]; m=np.pad(m[r0:r[-1]+1,c0:c[-1]+1],1); D=ND.distance_transform_edt(m)*px*e; z,n=ND.label(m); large=min(large,max(D.max(),.5))
        if img is not None:
            H,W,_=img.shape; hh,ww=ids.shape; a=img.astype(np.float32); g=a.mean(2)
        aire=np.bincount(z.ravel(),minlength=n+1)[1:]; a0=max(aire.max(),1)
        for k in np.argsort(-np.atleast_1d(ND.maximum(D,z,np.arange(1,n+1))))[:8]+1:
            petit=1.6*max(0,1-5*aire[k-1]/a0)      # a scrap seen through a hole tells the reader little
            d=np.where(z==k,D,0); q=np.argwhere(d>=max(.62*min(d.max(),1.5*large),.25))
            if not len(q): continue
            P=[np.unravel_index(d.argmax(),d.shape)]; q=q[::max(1,len(q)//3000)]
            for _ in range(5):
                s=np.min([((q-p)**2).sum(1) for p in P],0)
                if math.sqrt(s.max())*px*e<3: break
                P.append(tuple(q[s.argmax()]))
            for p in P:
                w,u=(p[0]-1+r0+.5)*px,(p[1]-1+c0+.5)*px; pr=2.*(1-min(d[p],large)/large)+petit; vu=True
                if img is not None:         # engraved text, edges, a part lost in the see-through grey
                    y,x=int((1-w/(hh*px))*H),int(u/(ww*px)*W); s=max(2,int(1./e/(hh*px)*H)); t=a[max(0,y-s):y+s+1,max(0,x-s):x+s+1].reshape(-1,3); v=t.mean(1); pr+=min(1.5,float(v.std())/22)
                    if fant: o=np.median(t,0); vu=bool(o.max()-o.min()>26 or o.mean()<125)
                L.append((u,w,float(d[p]),pr if vu else pr+6,vu))
    ok=[l for l in L if l[4] and l[2]>=.3]
    if ok: return ok,False
    u,w=(L[0][0],L[0][1]) if L else centre; return [(u,w,.8,0.,False)],True
class Placeur:
    """items: number -> list of candidates (x, y on paper, depth, price); aire: rows of the map -> visible area"""
    def __init__(s,ligne,X,items,fixes,span,horiz,poids):
        s.l,s.X,s.it,s.fx,s.sp,s.h,s.p=ligne,X,items,fixes,span,horiz,poids; s.K=list(items); s.n=len(s.K); s.memo={}
    def places(s,et):
        """et: item -> (candidate, side), ordre: swaps -> item -> centre of the circle"""
        out={}; o=1 if s.h else 0
        for c in(0,1):
            K=[k for k in s.K if et[k][1]==c]
            if not K: continue
            a,b=s.sp; pas=min(9.5,(b-a)/max(1,len(K)-1))
            if pas<2*R+.5: return None
            v=etale([(s.it[k][et[k][0]][o]+s.dec.get(k,0),k) for k in K],pas,a,b)
            for k in K: out[k]=(s.fx[c],v[k]) if s.h else (v[k],s.fx[c])
        return out
    def trait(s,k,i,c):
        """price of one line: the other parts it runs over"""
        q=s.it[k][i]; m=(k,i,round(c[0],1),round(c[1],1))
        if m in s.memo: return s.memo[m]
        n=math.hypot(c[0]-q[0],c[1]-q[1]); t=np.arange(0,max(n-R,.5),.35)/max(n,.01); r,cc=s.X(q[0]+(c[0]-q[0])*t,q[1]+(c[1]-q[1])*t); ok=(r>=0)&(cc>=0)&(r<s.l.shape[0])&(cc<s.l.shape[1]); z=s.l[r[ok],cc[ok]]; tot=0.
        for a in np.unique(z):
            if a and a!=s.ligne_de(k): tot+=s.p.get(int(a),1.)+.004*(z==a).sum()
        s.memo[m]=tot+n*.012; return s.memo[m]
    def ligne_de(s,k): return k if isinstance(k,int) else k[0]
    def prix(s,et):
        B=s.places(et)
        if B is None: return 1e9,None
        A=np.array([s.it[k][et[k][0]][:2] for k in s.K]); C=np.array([B[k] for k in s.K]); t=sum(s.trait(k,et[k][0],B[k])+s.it[k][et[k][0]][3] for k in s.K)
        # points too near each other, lines that pass over the point of another one, lines that cross
        d=C-A; n2=(d**2).sum(1)+1e-9; v=A[None]-A[:,None]; f=np.clip((v*d[:,None]).sum(2)/n2[:,None],0,1); e=np.sqrt(((v-f[...,None]*d[:,None])**2).sum(2)); np.fill_diagonal(e,99); t+=5*np.clip(1-(e-1.2)/1.6,0,1.6).sum()
        w=np.sqrt((v**2).sum(2)); np.fill_diagonal(w,99); t+=3*np.clip(1-(w-2)/3,0,1).sum()/2
        cr=lambda a,b:a[...,0]*b[...,1]-a[...,1]*b[...,0]; D1,D2=d[:,None],d[None]; q=cr(D1,D2); q=np.where(np.abs(q)<1e-9,1e-9,q); s1,s2=cr(v,D2)/q,cr(v,D1)/q; x=(s1>0)&(s1<1)&(s2>0)&(s2<1); np.fill_diagonal(x,False); return t+3.5*x.sum()/2,B
    def cherche(s,tours=5):
        s.dec={}; o=0 if s.h else 1; mid=float(np.median([s.it[k][0][o] for k in s.K])); et={k:(0,0 if s.it[k][0][o]<mid else 1) for k in s.K}; L=sorted(s.K,key=lambda k:s.it[k][0][o]); et={k:(0,0 if i<len(L)/2 else 1) for i,k in enumerate(L)}; p,B=s.prix(et)
        for _ in range(tours):
            p0=p
            for k in s.K:
                for c in(et[k][1],1-et[k][1]):
                    for i in range(len(s.it[k])):
                        if (i,c)==et[k]: continue
                        n=dict(et); n[k]=(i,c); q,b=s.prix(n)
                        if q<p-1e-6: et,p,B=n,q,b
            for c in(0,1):          # neighbours change places, circles slide a little
                K=sorted([k for k in s.K if et[k][1]==c],key=lambda k:B[k][1 if s.h else 0])
                for a,b_ in zip(K,K[1:]):
                    u=1 if s.h else 0; old=dict(s.dec); va,vb=B[a][u],B[b_][u]; s.dec[a]=vb-s.it[a][et[a][0]][u]; s.dec[b_]=va-s.it[b_][et[b_][0]][u]; q,b=s.prix(et)
                    if q<p-1e-6: p,B=q,b
                    else: s.dec=old
                for a in K:
                    for v in(-24,-12,-6,6,12,24):
                        old=dict(s.dec); s.dec[a]=s.dec.get(a,0)+v; q,b=s.prix(et)
                        if q<p-1e-6: p,B=q,b
                        else: s.dec=old
            if p>p0-.05: break
        return et,B,p
