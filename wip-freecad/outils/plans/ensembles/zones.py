"""which part is seen at each point of the exploded views (a depth picture made by hand, no window needed), and the true overall sizes.
ICI_ENS=<this folder> SCENES=pied,ad SORTIE=<folder of the pictures> ../../fc.sh zones.py -> <scene>.npz ; SCENES=tailles:v20,base,tout -> tailles-<name>.json"""
import os,sys
if not os.environ.get('ZFAIT'):
    os.environ['ZFAIT']='1'; sys.stdout.reconfigure(encoding='utf-8'); sys.dont_write_bytecode=True
    import json, math, re, time, traceback, numpy as np, FreeCAD as App, Part
    I_=os.environ['ICI_ENS']; sys.path.insert(0,I_); import scenes as S, monture as m; OUT=os.environ['SORTIE']+'/'; PX=.25
    App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True); _d,_t={},{}
    def forme(i):
        f=m.RACINE+i['fichier']+'.FCStd'; d=_d.get(f) or _d.setdefault(f,App.openDocument(f,True)); sh=d.getObject(i['objet']).Shape.copy(); sh.Placement=App.Placement(); return S.forme(App,Part,sh,i)
    def facettes(i,tol):
        k=(i['fichier'],i['objet'],i.get('forme'),tol)
        if k not in _t:
            P,F=forme(i).tessellate(tol); _t[k]=(np.array([tuple(p) for p in P],float).reshape(-1,3),np.array(F,int).reshape(-1,3))
        return _t[k]
    def place(i,tol,dep=True):
        P,F=facettes(i,tol); M=np.array([r[:4] for r in i['M'][:3]],float); return P@M[:,:3].T+M[:,3]+(np.array(i['dep']) if dep else 0),F
    def repere(sc):
        n=-np.array(sc.get('vue',S.ISO),float); n/=np.linalg.norm(n); h=np.array(sc.get('haut',(0,0,1)),float); x=np.cross(h,n); x/=np.linalg.norm(x); return x,np.cross(n,x),n
    def ecrit(z,ids,idx,d,k):
        o=d>z[idx]
        if not o.any(): return
        idx,d=idx[o],d[o]; o=np.argsort(d); idx,d=idx[o],d[o]; z[idx]=d; ids[idx]=k
    def zones(nom):
        sc=S.S[nom] if nom in S.S else __import__('mouvements').S[nom]; J=json.load(open(OUT+nom+'.json')); I=S.monte(sc); x,y,n=repere(sc); W,H=int(math.ceil(J['W']/PX)),int(math.ceil(J['H']/PX)); z=np.full(W*H,-1e9,np.float32); ids=np.zeros(W*H,np.uint16)
        for k,i in enumerate(I):
            if i['fant']: continue
            P,F=place(i,float(os.environ.get('TOL',.12)))
            if not len(F): continue
            U=np.stack(((P@x-J['u0'])/PX-.5,(P@y-J['w0'])/PX-.5,P@n),1)[F]; a=(U[:,1,0]-U[:,0,0])*(U[:,2,1]-U[:,0,1])-(U[:,2,0]-U[:,0,0])*(U[:,1,1]-U[:,0,1]); U,a=U[np.abs(a)>1e-9],a[np.abs(a)>1e-9]
            lo=np.ceil(U[:,:,:2].min(1)).astype(int); hi=np.floor(U[:,:,:2].max(1)).astype(int); lo=np.maximum(lo,0); hi=np.minimum(hi,[W-1,H-1]); g=(hi-lo+1); ok=(g>0).all(1); U,a,lo,g=U[ok],a[ok],lo[ok],g[ok]; c=np.ceil(np.log2(np.maximum(g.max(1),1))).astype(int)
            def dans(U,a,X,Y):
                w0=((U[:,1,0]-X)*(U[:,2,1]-Y)-(U[:,2,0]-X)*(U[:,1,1]-Y))/a; w1=((U[:,2,0]-X)*(U[:,0,1]-Y)-(U[:,0,0]-X)*(U[:,2,1]-Y))/a; w2=1-w0-w1; return (w0>=-1e-6)&(w1>=-1e-6)&(w2>=-1e-6),w0*U[:,0,2]+w1*U[:,1,2]+w2*U[:,2,2]
            for q in np.unique(c):
                T=np.flatnonzero(c==q); s=2**int(q)
                if s<=8:
                    for dx in range(s):
                        for dy in range(s):
                            X,Y=lo[T,0]+dx,lo[T,1]+dy; r,d=dans(U[T],a[T],X,Y); r&=(X<W)&(Y<H); ecrit(z,ids,(Y*W+X)[r],d[r],k+1)
                else:
                    for t in T:
                        X,Y=np.meshgrid(np.arange(lo[t,0],lo[t,0]+g[t,0]),np.arange(lo[t,1],lo[t,1]+g[t,1])); X,Y=X.ravel(),Y.ravel(); r,d=dans(U[t:t+1],a[t:t+1],X,Y); ecrit(z,ids,(Y*W+X)[r],d[r],k+1)
        np.savez_compressed(OUT+nom+'.npz',ids=ids.reshape(H,W),px=PX); print(nom,len(I),'pièces',f'{(ids>0).mean()*100:.0f} % couvert',flush=True)
    def tailles(N):
        lo,hi=np.full(3,1e9),np.full(3,-1e9); L=[]
        for i in S.monte(S.S[N+'-droite']):
            if re.search('Câble|Fils',i['label']): continue
            P,_=place(i,.05)
            if len(P): a,b=P.min(0),P.max(0); L.append((i['label'],a,b)); lo,hi=np.minimum(lo,a),np.maximum(hi,b)
        bord={('x','y','z')[r]+s:next(l for l,a,b in L if abs((a if s=='-' else b)[r]-(lo if s=='-' else hi)[r])<.01) for r in range(3) for s in '-+'}
        json.dump(dict(lo=list(lo),hi=list(hi),bord=bord),open(OUT+f'tailles-{N}.json','w'),ensure_ascii=False); print(N,np.round(hi-lo,2),bord,flush=True)
    for k in os.environ['SCENES'].split(','):
        t=time.time()
        try: (tailles(k.split(':')[1]) if ':' in k else zones(k)); print('   ',f'{time.time()-t:.0f} s',flush=True)
        except BaseException: print('ERREUR',k,traceback.format_exc()[-900:],flush=True)
    sys.stdout.flush(); os._exit(0)
