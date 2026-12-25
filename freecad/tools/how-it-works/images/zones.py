"""Which part is seen at each point of a picture, and how far it is (a depth map made by hand, no window needed): the labels then point at the
right part, and layout.py can add soft shadows where two parts meet.
SCENES=v2-exploded,v2-drive OUT=<folder of the pictures> ../../fc.sh zones.py -> <scene>.npz"""
import os,sys
if not os.environ.get('ZONES_DONE'):      # FreeCAD runs a script twice: once is enough
    os.environ['ZONES_DONE']='1'; sys.stdout.reconfigure(encoding='utf-8'); sys.dont_write_bytecode=True; sys.path.insert(0,os.environ['HEMY_OUTILS']+'/how-it-works/images')
    import json, math, time, traceback, numpy as np, FreeCAD as App, Part, engine, scenes, monture as m
    OUT=os.environ['OUT']+'/'; PX=.25; TOL=float(os.environ.get('TOL',.12)); docs,mesh={},{}; App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True)
    def triangles(i):
        if 'solid' in i: P,F=i['solid'].tessellate(TOL); return np.array([tuple(p) for p in P],float).reshape(-1,3),np.array(F,int).reshape(-1,3)
        k=(i['file'],i['object'])
        if k not in mesh:
            f=m.RACINE+i['file']+'.FCStd'; d=docs.get(f) or docs.setdefault(f,App.openDocument(f,True)); s=d.getObject(i['object']).Shape.copy(); s.Placement=App.Placement(); P,F=engine.shape_to_draw(App,Part,s,i).tessellate(TOL); mesh[k]=(np.array([tuple(p) for p in P],float).reshape(-1,3),np.array(F,int).reshape(-1,3))
        P,F=mesh[k]; M=np.array([r[:4] for r in i['M'][:3]],float); return P@M[:,:3].T+M[:,3]+np.array(i['shift']),F
    def paint(depth,ids,at,d,k):
        o=d>depth[at]
        if o.any(): at,d=at[o],d[o]; o=np.argsort(d); at,d=at[o],d[o]; depth[at]=d; ids[at]=k
    def zones(name):
        sc=scenes.S[name]; J=json.load(open(OUT+name+'.json')); I=engine.build(sc)+[engine.simple(App,Part,p) for p in sc.get('more',[])]; n=-np.array(sc.get('view',engine.ISO),float); n/=np.linalg.norm(n); x=np.cross(np.array(sc.get('up',(0,0,1)),float),n); x/=np.linalg.norm(x); y=np.cross(n,x)
        W,H=int(math.ceil(J['W']/PX)),int(math.ceil(J['H']/PX)); depth=np.full(W*H,-1e9,np.float32); ids=np.zeros(W*H,np.uint16)
        for k,i in enumerate(I):
            if i['ghost']: continue
            P,F=triangles(i)
            if not len(F): continue
            U=np.stack(((P@x-J['u0'])/PX-.5,(P@y-J['w0'])/PX-.5,P@n),1)[F]; a=(U[:,1,0]-U[:,0,0])*(U[:,2,1]-U[:,0,1])-(U[:,2,0]-U[:,0,0])*(U[:,1,1]-U[:,0,1]); U,a=U[np.abs(a)>1e-9],a[np.abs(a)>1e-9]
            lo=np.ceil(U[:,:,:2].min(1)).astype(int); hi=np.floor(U[:,:,:2].max(1)).astype(int); lo=np.maximum(lo,0); hi=np.minimum(hi,[W-1,H-1]); g=hi-lo+1; ok=(g>0).all(1); U,a,lo,g=U[ok],a[ok],lo[ok],g[ok]; size=np.ceil(np.log2(np.maximum(g.max(1),1))).astype(int)
            def inside(U,a,X,Y):
                w0=((U[:,1,0]-X)*(U[:,2,1]-Y)-(U[:,2,0]-X)*(U[:,1,1]-Y))/a; w1=((U[:,2,0]-X)*(U[:,0,1]-Y)-(U[:,0,0]-X)*(U[:,2,1]-Y))/a; w2=1-w0-w1; return (w0>=-1e-6)&(w1>=-1e-6)&(w2>=-1e-6),w0*U[:,0,2]+w1*U[:,1,2]+w2*U[:,2,2]
            for q in np.unique(size):
                T=np.flatnonzero(size==q); s=2**int(q)
                if s<=8:
                    for dx in range(s):
                        for dy in range(s): X,Y=lo[T,0]+dx,lo[T,1]+dy; r,d=inside(U[T],a[T],X,Y); r&=(X<W)&(Y<H); paint(depth,ids,(Y*W+X)[r],d[r],k+1)
                else:
                    for t in T: X,Y=np.meshgrid(np.arange(lo[t,0],lo[t,0]+g[t,0]),np.arange(lo[t,1],lo[t,1]+g[t,1])); X,Y=X.ravel(),Y.ravel(); r,d=inside(U[t:t+1],a[t:t+1],X,Y); paint(depth,ids,(Y*W+X)[r],d[r],k+1)
        np.savez_compressed(OUT+name+'.npz',ids=ids.reshape(H,W),depth=np.round(depth,2).reshape(H,W),px=PX); print(name,len(I),'parts',f'{(ids>0).mean()*100:.0f} % covered',flush=True)
    for k in os.environ['SCENES'].split(','):
        t=time.time()
        try: zones(k); print('   ',f'{time.time()-t:.0f} s',flush=True)
        except BaseException: print('ERROR',k,traceback.format_exc()[-900:],flush=True)
    sys.stdout.flush(); os._exit(0)
