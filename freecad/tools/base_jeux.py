"""Smallest gap between the parts of the mount and the Polar Base, at any pose, from points every 0.6 mm on both surfaces (precise to about 0.1 mm above 1 mm of gap).
LAT, AZ, AD, DEC = lists with commas; MAX = largest gap to print. Run with freecadcmd."""
import os,sys,itertools,time,traceback
if not os.environ.get('J24DONE'):
    os.environ['J24DONE']='1'; sys.stdout.reconfigure(encoding='utf-8'); sys.dont_write_bytecode=True
    O=os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,O); import monture as m, Part, FreeCAD as App, numpy as np; from scipy.spatial import cKDTree
    V=App.Vector; P0=App.Placement(); nb=lambda k,s:[float(x) for x in os.environ.get(k,s).split(',')]; PAS=.6; GRAND=float(os.environ.get('MAX','15')); CACHE=os.environ.get('HEMY_STEP','/tmp/hemy-step')+'/pts/'; os.makedirs(CACHE,exist_ok=True)   # empty this folder when a part changes
    try:
        t0=time.time(); App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True); S=m.se(); DOC={}; PT={}
        def points(k):
            """points on the surface of one part, in its own axes"""
            if k not in PT:
                t2=time.time(); c=CACHE+k.replace(':','_')+'.npy'
                if os.path.exists(c): PT[k]=np.load(c); return PT[k]
                f,n=m.fichier(k)
                if f not in DOC: DOC[f]=App.openDocument(m.RACINE+f+'.FCStd',True)
                s=(DOC[f].getObject(n) if n else next(o for o in DOC[f].Objects if o.TypeId=='PartDesign::Body')).Shape.copy(); s.Placement=P0
                v,t=s.tessellate(.15); v=np.array([(p.x,p.y,p.z) for p in v]); t=np.array(t); A,B,C=v[t[:,0]],v[t[:,1]],v[t[:,2]]; e=lambda a:np.sqrt((a*a).sum(1)); q=(np.maximum(np.maximum(e(B-A),e(C-A)),e(C-B))/PAS).astype(int)+1; R=[v]
                for z in np.unique(q[q>1]):
                    w=q==z; i,j=np.meshgrid(np.arange(z+1),np.arange(z+1)); g=i+j<=z; a,b=(i[g]/z)[None,:,None],(j[g]/z)[None,:,None]
                    for u in np.array_split(np.where(w)[0],max(1,int(w.sum()*z*z/4e6))): R.append((A[u][:,None]+(B-A)[u][:,None]*a+(C-A)[u][:,None]*b).reshape(-1,3))
                v=np.concatenate(R); PT[k]=v[np.unique(np.round(v/.4).astype(int),axis=0,return_index=True)[1]].astype(np.float32); np.save(c,PT[k])
                if time.time()-t2>3: print('  lent',k,round(time.time()-t2,1),flush=True)
            return PT[k]
        def T(r,v): r=np.array(r); return v@r[:,:3].T+r[:,3]
        def leaves(k):
            R=[]
            for kk,lab,L in S[k]['parts']+S[k]['vis']: R+=[(lab,T(r,points(kk))) for r in L]
            for kk,pl in S[k]['sub']: R+=[(lab,T(pl,v)) for lab,v in leaves(kk)]
            return R
        if os.environ.get('PREP'):   # PREP=i/n: only prepares the points of one share of the parts, for several runs in parallel
            a,b=map(int,os.environ['PREP'].split('/')); K=sorted({kk for k in [k for k,h in m.HAUT['tout'][2]] for x in [k]+[q for q,_ in S[k]['sub']] for kk,_,_ in S[x]['parts']+S[x]['vis']}); [points(k) for k in K[a::b]]; print('# prêt',a,len(K[a::b]),'sur',len(K),round(time.time()-t0,1),'s'); sys.stdout.flush(); os._exit(0)
        base=[k for k,h in m.BASE24]; mont=[k for k,h in m.HAUT['tout'][2] if k not in base]; B={k:leaves(k) for k in base}; M={k:leaves(k) for k in mont}; R={}; n=0; t1=time.time()-t0
        for lat,az in itertools.product(nb('LAT','48'),nb('AZ','0')):
            P=m.pose24(lat,az); F=m.inv(P['monture']); nom=[]; Q=[]   # the base, seen from the mount
            for k in base:
                for l,v in B[k]: Q.append(T(m.mul(F,P[k]),v)); nom+=[l]*len(v)
            Q=np.concatenate(Q); A=cKDTree(Q,balanced_tree=False,compact_nodes=False); BX=[(b.min(0)-GRAND,b.max(0)+GRAND) for b in np.array_split(Q,1)]
            for ad,dec in itertools.product(nb('AD','0'),nb('DEC','0')):
                RA=m.autour((0,0,0),(0,0,1),ad); RD=m.mul(RA,m.autour((0,0,70),(1,0,0),dec))
                for k in mont:
                    if k=='pied24' and (ad!=nb('AD','0')[0] or dec!=nb('DEC','0')[0]) or k not in('pied24','plat22') and dec!=nb('DEC','0')[0]: continue
                    for l,v in M[k]:
                        n+=1; v=T(m.UN if k=='pied24' else RD if k=='plat22' else RA,v); v=v[((v>BX[0][0])&(v<BX[0][1])).all(1)]
                        if not len(v): continue
                        w=v[::7]; d,i=A.query(w,distance_upper_bound=GRAND+8,workers=1)   # first one point in seven, then all the points near the best place
                        if not np.isfinite(d).any(): continue
                        v=v[((v-w[np.argmin(d)])**2).sum(1)<(12+d.min())**2] if d.min()<GRAND else w; d,i=A.query(v,distance_upper_bound=GRAND+8); j=int(np.argmin(d))
                        if l not in R or d[j]<R[l][0]: R[l]=(float(d[j]),nom[i[j]],(lat,az,ad,dec))
        for l,(d,l2,q) in sorted(R.items(),key=lambda t:t[1][0]):
            if d<float(os.environ.get('MAX','15')): print(f'JEU {d:6.2f} | {l} | {l2} | lat {q[0]:g} az {q[1]:g} AD {q[2]:g} DEC {q[3]:g}')
        print('# fin',n,'mesures',len(A.data),'points',round(t1,1),'+',round(time.time()-t0-t1,1),'s')
    except Exception: traceback.print_exc(file=sys.stdout)
