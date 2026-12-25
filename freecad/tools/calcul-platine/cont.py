"""cal.py <case> <h> <F per knob, N> <extra upward pull per jaw, N> <losmandy|vixen> : frictionless contact jaw/saddle, quadratic tets, direct solver + contact by complementarity"""
import sys,re,subprocess,os,time,numpy as np
cas,h,F,ex,bar=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),sys.argv[5]; mu=float(sys.argv[6]) if len(sys.argv)>6 else 0.; mb=float(sys.argv[7]) if len(sys.argv)>7 else 0.
xc,zc=(30,17.45) if cas=='v20' else (36,19.45); tag=f'{cas}_{h}_{bar}_{int(F)}_{int(ex)}_{mu}_{mb}'
def lit(f):
    P={};T=[];m=None
    for l in open(f):
        if l[0]=='*':
            u=l.upper(); m='n' if u.startswith('*NODE') and 'OUTPUT' not in u else 't' if 'C3D10' in u else None; continue
        if m=='n': a=l.split(','); P[int(a[0])]=[float(x) for x in a[1:4]]
        elif m=='t': T.append([int(x) for x in l.replace('\n','').strip().strip(',').split(',')])
    k=sorted(P); ix={n:i for i,n in enumerate(k)}; return np.array([P[n] for n in k]),np.array([[ix[n] for n in t[1:]] for t in T])
Pp,Tp=lit(f'{cas}_p_{h}.msh.inp'); Pm,Tm=lit(f'{cas}_m_{h}.msh.inp'); n0=len(Pp); P=np.vstack([Pp,Pm]); T=np.vstack([Tp,Tm+n0]); ep=len(Tp)
FA=[(0,1,2,4,5,6),(0,3,1,7,8,4),(1,3,2,8,9,5),(2,3,0,9,7,6)]   # abaqus faces S1..S4
def peau(a,b):
    q=np.concatenate([np.c_[T[a:b][:,f],np.full(b-a,k+1),np.arange(a,b)] for k,f in enumerate(FA)]); s=np.sort(q[:,:3],1); _,i,c=np.unique(s,axis=0,return_index=True,return_counts=True); return q[i[c==1]]
Sp,Sm=peau(0,ep),peau(ep,len(T)); r=np.hypot(P[:,0]-xc,P[:,2]-zc)
cp=Sp[(np.abs(r[Sp[:,:3]]-11.55)<2e-3).all(1)]; cm=Sm[(np.abs(r[Sm[:,:3]]-11.5)<2e-3).all(1)]
def charge(S,vec):   # uniform traction on faces, total = vec : quadratic triangles, one third on each mid node
    A=np.linalg.norm(np.cross(P[S[:,1]]-P[S[:,0]],P[S[:,2]]-P[S[:,0]]),axis=1)/2; f=np.zeros((len(P),3)); [np.add.at(f,S[:,3+k],np.outer(A/3/A.sum(),vec)) for k in range(3)]; return f,A.sum()
def faces(S,test): return S[test(P[S[:,:3]]).all(1)]
f=np.zeros((len(P),3)); ys=lambda q:q[...,1]; zs=lambda q:q[...,2]; xs=lambda q:q[...,0]
if bar=='losmandy': n=np.array([0,-.866,-.5]); b=faces(Sm,lambda q:np.abs((ys(q)-32.5)*.866+(zs(q)-(zc+11.5))*.5)<.03); b=b[(P[b[:,:3],2]>zc+7).all(1)]
else: n=np.array([0,-.966,-.259]); b=faces(Sm,lambda q:(np.abs(ys(q)-(53-35.83)-(35.83-33.81)/(6.66+.87)*(zc+6.66-zs(q))*1)<2.2)&(ys(q)<19.25)&(zs(q)<zc+6.7)&(zs(q)>zc-.9)); nn=np.cross(P[b[:,1]]-P[b[:,0]],P[b[:,2]]-P[b[:,0]]); nn/=np.linalg.norm(nn,axis=1)[:,None]; b=b[np.abs(np.abs(nn@n)-1)<.01]
R=F/-n[1]; fi=np.arctan2(-n[2],-n[1])-np.arctan(mb); up=F*np.tan(fi)+ex; g,Ab=charge(b,np.array([0,F,up])); f+=g
k=faces(Sm,lambda q:(np.abs(ys(q)-51)<1e-3)&(np.hypot(xs(q)-xc,zs(q)-(zc-6.45))<6.6)); g,Ak=charge(k,[0,-F,0]); f+=g
rh=np.hypot(P[Sp[:,:3],0]-xc,P[Sp[:,:3],2]-(zc-6.45)); t=Sp[(rh.max(1)<3.4)&(rh.min(1)>2.2)&(np.ptp(rh,axis=1)<.03)]; t=t[(P[t[:,:3],1]<27).all(1)]; g,At=charge(t,[0,F,0]); f+=g
s=faces(Sp,lambda q:(np.abs(zs(q)-(26.5 if cas!='v20' else 24.5))<2e-3)&(ys(q)>25)) if bar=='losmandy' else faces(Sp,lambda q:(np.abs(zs(q)-(18 if cas!='v20' else 16))<2e-3)&(ys(q)<30)&(xs(q)>28))
As=0
if len(s): g,As=charge(s,[0,0,-(up-ex)]); f+=g

import scipy.sparse as sp
tg=np.c_[-(P[:,2]-zc)/r*np.sign(P[:,0]-xc),np.zeros(len(P)),np.abs(P[:,0]-xc)/r]*(P[:,2]>zc)[:,None]
rad=np.c_[(P[:,0]-xc)/r,np.zeros(len(P)),(P[:,2]-zc)/r]
pairs=[(0,1),(1,2),(2,0),(0,3),(1,3),(2,3)]; a_,b_=.5854101966249685,.1381966011250105; GP=[np.array([a_ if i==k else b_ for i in range(4)]) for k in range(4)]
def dN(L):
    d=np.zeros((10,4)); d[range(4),range(4)]=4*L-1
    for k,(i,j) in enumerate(pairs): d[4+k,i]=4*L[j]; d[4+k,j]=4*L[i]
    return d[:,1:]-d[:,[0]]
def Dm(E,nu=.33): D=np.zeros((6,6)); la=E*nu/(1+nu)/(1-2*nu); mu_=E/2/(1+nu); D[:3,:3]=la; D[range(3),range(3)]+=2*mu_; D[range(3,6),range(3,6)]=mu_; return D
def Bm(X,L):
    d=dN(L); J=np.einsum('na,enb->eab',d,X); det=np.linalg.det(J); G=np.einsum('na,eba->enb',d,np.linalg.inv(J)); B=np.zeros((len(X),6,30))
    for c_,(p,q) in enumerate(((0,0),(1,1),(2,2))): B[:,c_,q::3]=G[:,:,p]
    for c_,(p,q) in enumerate(((0,1),(1,2),(0,2))): B[:,3+c_,p::3]=G[:,:,q]; B[:,3+c_,q::3]=G[:,:,p]
    return B,np.abs(det)/24
def corps(a,b,na,nb,E):
    X=P[T[a:b]]; Ke=0; D=Dm(E)
    for L in GP: B,w=Bm(X,L); Ke=Ke+np.einsum('eki,ekj->eij',B,np.einsum('kl,elj,e->ekj',D,B,w))
    dof=((T[a:b]-na)[:,:,None]*3+np.arange(3)).reshape(b-a,30); N=3*(nb-na); return sp.coo_matrix((Ke.ravel(),(np.repeat(dof,30,1).ravel(),np.tile(dof,(1,30)).ravel())),shape=(N,N)).tocsc(),dof
def resout(K,Bs,rows,nom):
    L=sp.tril(K,format='csc'); L.sort_indices()
    with open(f'{tag}_{nom}.K','wb') as o: np.array([K.shape[0],L.nnz]).tofile(o); L.indptr.astype(np.int64).tofile(o); L.indices.astype(np.int32).tofile(o); L.data.tofile(o)
    Bs=sp.csc_matrix(Bs)
    with open(f'{tag}_{nom}.B','wb') as o: np.array([Bs.shape[1],Bs.nnz,len(rows)]).tofile(o); Bs.indptr.astype(np.int64).tofile(o); Bs.indices.astype(np.int32).tofile(o); Bs.data.tofile(o); np.asarray(rows,np.int32).tofile(o)
    q=subprocess.run(['./chol',f'{tag}_{nom}.K',f'{tag}_{nom}.B',f'{tag}_{nom}.X'],capture_output=True,text=True); assert 'ok' in q.stdout,q.stdout+q.stderr; X=np.fromfile(f'{tag}_{nom}.X').reshape(Bs.shape[1],-1).T; [os.remove(f'{tag}_{nom}.{e}') for e in 'KBX']; return X
t0=time.time(); Kp,dp=corps(0,ep,0,n0,71700.); Kj,dj=corps(ep,len(T),n0,len(P),68900.)
fixe=np.zeros(3*n0,bool); z0=np.abs(Pp[:,2]-Pp[:,2].min())<1e-3; fixe[np.repeat(z0,3)]=True; fixe[3*np.where(np.abs(Pp[:,0])<1e-3)[0]]=True; fixe[3*np.where(np.abs(Pp[:,1])<1e-3)[0]+1]=True
lib=np.where(~fixe)[0]; pos=np.full(3*n0,-1); pos[lib]=np.arange(len(lib)); Kp_=Kp[lib][:,lib]
so=np.random.default_rng(1).choice(np.unique(Sm[:,:3])-n0,40,False); sd=(3*so[:,None]+np.arange(3)).ravel(); Kj=Kj+sp.csc_matrix((np.full(len(sd),5.),(sd,sd)),shape=Kj.shape)
# contact candidates: nodes of the jaw, facing a triangle of the bore ; unrolled coordinates (angle x radius, y)
nj=np.unique(cm[:,:6]); th=lambda i:np.degrees(np.arctan2(P[i,2]-zc,P[i,0]-xc)); per=lambda a:(a+90)%360   # cut at the bottom moved below
uv=lambda i:np.c_[np.radians((th(i)+270)%360)*11.5,P[i,1]]
tri=cp[:,:6]; A2,B2,C2=(uv(tri[:,k]) for k in range(3)); ok=np.abs(A2[:,0]-B2[:,0])+np.abs(A2[:,0]-C2[:,0])<30; tri,A2,B2,C2=tri[ok],A2[ok],B2[ok],C2[ok]; q=uv(nj); L_=[]; no=[]
det=(B2[:,0]-A2[:,0])*(C2[:,1]-A2[:,1])-(C2[:,0]-A2[:,0])*(B2[:,1]-A2[:,1])
for i,p in zip(nj,q):
    l1=((p[0]-A2[:,0])*(C2[:,1]-A2[:,1])-(C2[:,0]-A2[:,0])*(p[1]-A2[:,1]))/det; l2=((B2[:,0]-A2[:,0])*(p[1]-A2[:,1])-(p[0]-A2[:,0])*(B2[:,1]-A2[:,1]))/det; m_=np.minimum(np.minimum(l1,l2),1-l1-l2); e=int(m_.argmax())
    if m_[e]>-.02: a1,a2=l1[e],l2[e]; a0=1-a1-a2; no.append(i); L_.append((tri[e],[a0*(2*a0-1),a1*(2*a1-1),a2*(2*a2-1),4*a0*a1,4*a1*a2,4*a2*a0]))
no=np.array(no); m=len(no); R_=rad[no]
Nj=sp.csc_matrix((R_.ravel(),((3*(no-n0)[:,None]+np.arange(3)).ravel(),np.repeat(np.arange(m),3))),shape=(Kj.shape[0],m))
FR=R_+mu*tg[no]; Njf=sp.csc_matrix((FR.ravel(),((3*(no-n0)[:,None]+np.arange(3)).ravel(),np.repeat(np.arange(m),3))),shape=(Kj.shape[0],m)); vf=[]
ri=[];ci=[];va=[]
for j,(tt,w_) in enumerate(L_):
    for nn_,ww in zip(tt,w_): ri+=[3*nn_,3*nn_+1,3*nn_+2]; ci+=[j]*3; va+=list(ww*R_[j]); vf+=list(ww*FR[j])
Np=sp.csc_matrix((va,(ri,ci)),shape=(3*n0,m))[lib]; Npf=sp.csc_matrix((vf,(ri,ci)),shape=(3*n0,m))[lib]
fp=f[:n0].ravel()[lib]; fj=f[n0:].ravel()
def demi(K,N,Nf,ff,nom):
    rows=np.unique(N.indices); X=resout(K,sp.hstack([Nf,sp.csc_matrix(ff[:,None])]),rows,nom); X=N[rows].T@X; return X[:,:-1],X[:,-1]
Cs,us=demi(Kp_,Np,Npf,fp,'p'); Cj,uj=demi(Kj.tocsc(),Nj,Njf,fj,'m'); print('  compliance',m,round(time.time()-t0),'s',flush=True)
C=Cs+Cj; g0=.05+us-uj; act=g0<0; best=None
for it in range(200):
    ia=np.where(act)[0]; la=np.zeros(m); la[ia]=np.linalg.solve(C[np.ix_(ia,ia)]+1e-8*np.eye(len(ia)),-g0[ia]); g=g0+C@la; new=(la-g*2e3)>0
    ch=(new!=act).sum()
    if ch==0: break
    if it>25: w_=np.where(new!=act)[0]; keep=np.random.default_rng(it).random(len(w_))<.5; new=act.copy(); new[w_[keep]]^=True
    act=new
print('  contact: itérations',it,'reste',ch,'points',act.sum(),'jeu min',round(g.min(),5),'force min',round(la.min(),2))
Up=np.zeros(3*n0); Up[lib]=resout(Kp_,sp.csc_matrix((fp+Npf@la)[:,None]),[],'p')[:,0]; Uj=resout(Kj.tocsc(),sp.csc_matrix((fj-Njf@la)[:,None]),[],'m')[:,0]
y=P[no,1]; hz=la*FR[:,2]; hx=la*FR[:,0]; print('  équilibre: vers le haut sur les lèvres',round(hz[hz>0].sum()),'N, vers le bas au fond',round(-hz[hz<0].sum()),'N, écartement par lèvre',round(np.abs(hx[(hz>0)]).sum()/2),'N ; ressorts',round(5*np.abs(Uj[sd]).sum()/1),'N')
print('  effort des lèvres selon y',[(a,round(hz[(hz>0)&(y>=a)&(y<a+4)].sum())) for a in range(22,51,4)],'| fond',[(a,round(-hz[(hz<0)&(y>=a)&(y<a+4)].sum())) for a in range(22,51,4)])
def sig(a,b,na,nb,U,dof,E):
    X=P[T[a:b]]; D=Dm(E); Sg=np.stack([np.einsum('kl,elj,ej->ek',D,Bm(X,L)[0],U[dof]) for L in GP],1); c5=(1+3*5**.5)/4; d5=(1-5**.5)/4; EX=np.full((4,4),d5); np.fill_diagonal(EX,c5); Sv=np.einsum('ab,ebk->eak',EX,Sg); Sa=np.concatenate([Sv]+[(Sv[:,[i]]+Sv[:,[j]])/2 for i,j in pairs],1)
    S=np.zeros((nb-na,6)); W=np.zeros(nb-na); np.add.at(S,(T[a:b]-na).ravel(),Sa.reshape(-1,6)); np.add.at(W,(T[a:b]-na).ravel(),1); S/=W[:,None]; return np.sqrt(.5*((S[:,0]-S[:,1])**2+(S[:,1]-S[:,2])**2+(S[:,2]-S[:,0])**2)+3*(S[:,3:]**2).sum(1))
vp=sig(0,ep,0,n0,Up,dp,71700.); vj=sig(ep,len(T),n0,len(P),Uj,dj,68900.); from scipy.spatial import cKDTree
ac=no[la>1.]; d=cKDTree(P[ac]).query(P)[0]; near=(np.hypot(P[:n0,0]-xc,P[:n0,2]-(zc-6.45))<4.5)&(P[:n0,1]<30)
def top(nm,v,mk,Q,k=5):
    o=np.argsort(-np.where(mk,v,-1))[:k]; print('  '+nm,' | '.join('%.0f MPa (%.1f %.1f %.1f)'%(v[i],Q[i,0]-xc,Q[i,1],Q[i,2]-zc) for i in o))
rp=r[:n0]; zone=~near&(P[:n0,1]>20)
for dd in(0,1,2,3): top(f'platine, à plus de {dd} mm du contact :',vp,zone&(d[:n0]>=dd),P[:n0],3)
top('platine, voûte et haut des lèvres :',vp,zone&(P[:n0,2]>zc+7.2)&(d[:n0]>=.5),P[:n0],3)
for dd in(0,1,2): top(f'mors, à plus de {dd} mm du contact :',vj,d[n0:]>=dd,P[n0:],3)
X=P[T[:ep]]; D=Dm(71700.); cg=X[:,:4].mean(1); zl=(np.hypot(cg[:,0]-xc,cg[:,2]-zc)<22)&(cg[:,1]>21)&(cg[:,2]>zc-3); vol={}
for L in GP:
    B,w=Bm(X[zl],L); s_=np.einsum('kl,elj,ej->ek',D,B,Up[dp[zl]]); v_=np.sqrt(.5*((s_[:,0]-s_[:,1])**2+(s_[:,1]-s_[:,2])**2+(s_[:,2]-s_[:,0])**2)+3*(s_[:,3:]**2).sum(1))
    for q_ in(503,276,200): vol[q_]=vol.get(q_,0)+w[v_>q_].sum()
print('  volume des lèvres au-dessus de',{k_:round(float(v_),2) for k_,v_ in vol.items()},'MPa : mm3')
U=Up.reshape(-1,3); lv=(np.abs(rp-11.55)<.02)&(P[:n0,2]>zc+4)&(P[:n0,1]>24); gl=lv&(P[:n0,0]<xc); dr=lv&(P[:n0,0]>xc); print('  ouverture des lèvres : %.4f mm (gauche %.4f, droite %.4f)'%(U[dr,0].max()-U[gl,0].min(),U[gl,0].min(),U[dr,0].max()))
Q=Uj.reshape(-1,3); bn=np.unique(b[:,:3])-n0; print('  mors, face d\'appui : ',np.round(Q[bn].mean(0),3),'temps',round(time.time()-t0),'s'); np.savez(tag+'.npz',P=P,T=T,ep=ep,n0=n0,vp=vp,vj=vj,Up=Up,Uj=Uj,xc=xc,zc=zc,no=no,la=la,Sp=Sp,Sm=Sm)
