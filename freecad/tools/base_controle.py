"""Collisions between the Polar Base and the mount, and inside the base, at any pose. LAT, AZ, AD, DEC = lists with commas; QUOI=monture|base; AVANT=<mm> also gives the smallest gaps. Run with freecadcmd."""
import os,sys,math,time,traceback,itertools
if not os.environ.get('C24DONE'):
    os.environ['C24DONE']='1'; sys.stdout.reconfigure(encoding='utf-8'); sys.dont_write_bytecode=True
    O=os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,O); import monture as m, Part, FreeCAD as App
    V=App.Vector; P0=App.Placement()
    def mat(r): return App.Placement(App.Matrix(*[x for l in r for x in l],0,0,0,1))
    nb=lambda k,s:[float(x) for x in os.environ.get(k,s).split(',')]
    try:
        t0=time.time(); App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True); S=m.se(); DOC={}; CH={}; COIN={}; T1=[]
        def forme(k):
            f,n=m.fichier(k)
            if f not in DOC: DOC[f]=App.openDocument(m.RACINE+f+'.FCStd',True)
            o=DOC[f].getObject(n) if n else next(o for o in DOC[f].Objects if o.TypeId=='PartDesign::Body')
            s=o.Shape.copy(); s.Placement=P0; return s
        def feuilles(k):
            """(label, solid in the axes of the sub-assembly)"""
            if k not in CH:
                R=[]
                for kk,lab,L in S[k]['parts']+S[k]['vis']:
                    s=forme(kk)
                    for r in L:
                        for x in s.Solids: y=x.copy(); y.Placement=mat(r)*y.Placement; R.append((lab,y))
                for kk,pl in S[k]['sub']:
                    for lab,x in feuilles(kk): y=x.copy(); y.Placement=mat(pl)*y.Placement; R.append((lab,y))
                CH[k]=R
            return CH[k]
        base=[k for k in m.BASE24 if k not in m.CACHE24]; mont=[k for k in m.ROLE if k not in m.BASE24]; H=m.ROLE
        GB=dict(b1=1,b2=2,b3=3,b3v=3.5,bk1=3,bk2=3.5,b4=4,b5=5,bk3=5,b6=6,b7=7,bk4=3,bk5=4,bk6=1)   # moving groups
        quoi=os.environ.get('QUOI','monture'); gap=float(os.environ.get('AVANT','0')); RES={}
        SANS=[x for x in os.environ.get('SANS','').split('|') if x]   # SANS='foot_k': sub-assemblies left out
        for lat,az in itertools.product(nb('LAT','48'),nb('AZ','0')):
            P=m.pose24(lat,az); B=[(GB[k],lab,x.copy(),mat(P[k])) for k in base for lab,x in feuilles(k)]
            for q in B: q[2].Placement=q[3]*q[2].Placement
            B=[(g,l,x,x.optimalBoundingBox(False,False)) for g,l,x,_ in B]
            def paire(a,b,pose):
                (la,x,bx),(lb,y,by)=a,b; q=App.BoundBox(bx); q.enlarge(max(gap,.01))
                if not q.intersect(by): return
                t1=time.time()
                try: v=x.common(y).Volume
                except Exception: v=-1
                d=None
                if v<=.05 and gap: d=x.distToShape(y)[0]
                T1.append((round(time.time()-t1,2),la,lb))
                if v>.05 or v<0 or (d is not None and d<gap): RES.setdefault((la,lb),[]).append((round(v,2),None if d is None else round(d,2),pose))
            if quoi=='base':
                for i,(g,l,x,b) in enumerate(B):
                    for h,l2,y,b2 in B[i+1:]:
                        if g!=h: paire((l,x,b),(l2,y,b2),(lat,az))
                continue
            F=mat(P['monture'])*App.Placement(V(0,0,-float(os.environ.get('FAUX','0'))),App.Rotation())   # FAUX=8: the mount 8 mm too low, to prove that collisions are seen
            for ad,dec in itertools.product(nb('AD','0'),nb('DEC','0')):
                RA=App.Placement(V(),App.Rotation(V(0,0,1),ad)); RD=App.Placement(V(),App.Rotation(V(1,0,0),dec),V(0,0,70))
                for k in mont:
                    if k in SANS: continue
                    if H[k]=='ground' and (ad,dec)!=(nb('AD','0')[0],nb('DEC','0')[0]): continue
                    if H[k]=='DEC' or dec==nb('DEC','0')[0]:
                        T=F if H[k]=='ground' else F*RA*RD if H[k]=='DEC' else F*RA
                        for lab,x in feuilles(k):
                            if id(x) not in COIN: b=x.BoundBox; COIN[id(x)]=[V(i,j,l) for i in(b.XMin,b.XMax) for j in(b.YMin,b.YMax) for l in(b.ZMin,b.ZMax)]
                            Q=App.BoundBox()   # box of the turned box: larger than the part, never smaller
                            for c in COIN[id(x)]: Q.add(T.multVec(c))
                            Q.enlarge(gap+.01); near=[q for q in B if Q.intersect(q[3])]
                            if near:
                                y=x.copy(); y.Placement=T*y.Placement; b=y.optimalBoundingBox(False,False)
                                for g,l2,z,b2 in near: paire((lab,y,b),(l2,z,b2),(lat,az,ad,dec))
        for (x,y),L in sorted(RES.items(),key=lambda t:-max(q[0] for q in t[1])):
            v=max(L,key=lambda q:q[0]); ds=[q for q in L if q[1] is not None]; e=min(ds,key=lambda q:q[1]) if ds else None
            print(f'{x} | {y} | poses {len(L)} | volume max {v[0]} at {v[2]}'+(f' | min clearance {e[1]} at {e[2]}' if e else ''))
        print('# fin',quoi,'LAT',nb('LAT','48'),'AZ',nb('AZ','0'),'AD',nb('AD','0'),'DEC',nb('DEC','0'),round(time.time()-t0,1),'s | pairs',len(T1),'| slow',sorted(T1,reverse=True)[:4])
    except Exception: traceback.print_exc(file=sys.stdout)
