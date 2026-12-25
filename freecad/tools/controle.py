"""Checks of a complete mount (HAUT=v20|kits). QUOI=positions | collisions (PART=i/n) | axes. Run with freecadcmd."""
import os,sys,math,traceback,time
if not os.environ.get('CTLDONE'):
    os.environ['CTLDONE']='1'; sys.stdout.reconfigure(encoding='utf-8')
    O=os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,O); import monture as m, Part, FreeCAD as App
    sys.path.append(App.getHomePath()+'Mod/Assembly'); import JointObject
    V=App.Vector; h=os.environ['HAUT']; q=os.environ['QUOI']
    def mat(r): return App.Placement(App.Matrix(*[x for l in r for x in l],0,0,0,1))
    def ouvre():
        App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True); d=App.openDocument(m.RACINE+m.HAUT[h][0]+'.FCStd',True); return d,d.getObject('Assemblage')
    def feuilles(asm):
        """(sub-assembly, part, shape in the axes of the mount)"""
        R=[]
        def va(o,chemin,se):
            t=o.getLinkedObject(True)
            if o.TypeId=='Assembly::AssemblyLink' or t.TypeId=='App::Part':
                for c in (o if o.TypeId=='Assembly::AssemblyLink' else t).Group:
                    if hasattr(c,'Placement') and c.TypeId!='App::Origin': va(c,chemin+c.Name+'.',se)
            else: R.append((se,o.Label,Part.getShape(asm,chemin,needSubElement=False)))
        for o in asm.Group:
            if o.TypeId=='Assembly::AssemblyLink': va(o,o.Name+'.',o.Label)
        return R
    try:
        d,asm=ouvre(); t0=time.time()
        if q=='positions':
            F=feuilles(asm); print('feuilles',len(F),'vides',[l for _,l,x in F if not x.Solids][:8],'|',[(l,len(x.Solids),[round(c,1) for c in x.Solids[0].CenterOfMass]) for _,l,x in F if x.Solids][:14]); mine=[(s.Volume,s.CenterOfMass,l) for _,l,sh in F for s in sh.Solids]; G={}
            for i,(v,c,l) in enumerate(mine): G.setdefault(tuple(int(round(x/2)) for x in c),[]).append(i)
            pris=set(); loin=[]; n=0; pire=0
            def cherche(nom,vol,c,tolv):
                global n,pire
                k=[int(round(x/2)) for x in c]; b=None
                for a in range(-1,2):
                    for e in range(-1,2):
                        for f in range(-1,2):
                            for i in G.get((k[0]+a,k[1]+e,k[2]+f),()):
                                if i not in pris and abs(mine[i][0]-vol)<max(tolv,vol*.002):
                                    z=(mine[i][1]-c).Length
                                    if b is None or z<b[0]: b=(z,i)
                if b and b[0]<.02: pris.add(b[1]); n+=1; pire=max(pire,b[0])
                else: loin.append((nom,round(vol,1),tuple(round(x,1) for x in c),b and round(b[0],3)))
            def step(dos,L,A=None):
                for c in L:
                    s=Part.Shape(); s.importBrep(m.DATA+dos+'/'+c['defn']['file']); P=mat(c['m']) if A is None else mat(m.mul(A,c['m']))
                    for x in s.Solids: cherche(' / '.join(c['path'])[-60:],x.Volume,P.multVec(x.CenterOfMass),.05)
            if h=='v20': step('comp',[c for c in m.comp() if not(c['top']=='3D_PCB_Module_2' and c['defn']['vol']<1.5)])
            else:
                for k in('power','saddle','homing','counterweight'): step('kit_'+k,m.kcomp('kit_'+k),m.PLAT if k=='saddle' else None)
            print(h,'solides du STEP retrouvés',n,'écart max',f'{pire:.4f} mm','| non retrouvés',len(loin)); [print('   ',x) for x in loin]
            reste={}
            for i,x in enumerate(mine):
                if i not in pris: reste[x[2]]=reste.get(x[2],0)+1
            if h=='v20': print('  en plus dans FreeCAD',reste)
        if q=='collisions':
            a,b=map(int,os.environ.get('PART','0/1').split('/')); S=[]
            for se,l,sh in feuilles(asm):
                for s in sh.Solids: S.append((se,l,s,s.BoundBox))
            ig=lambda l:l.startswith(('Visserie','S0','S1','S2','C11','C12','C13','C23','Vis ','Écrou','Filet'))
            P=[]; ptc={}
            def points(i):
                """points well inside a screw, a nut or a spacer: on its axis, at 0.6 of its thread and near its outside"""
                if i not in ptc:
                    s=S[i][2]; f=max((f for f in s.Faces if f.Surface.TypeId=='Part::GeomCylinder'),key=lambda f:f.Area,default=None)
                    if f is None: ax=max((e.Curve.Axis for e in s.Edges if e.Curve.TypeId=='Part::GeomCircle'),key=lambda a:1,default=V(0,0,1)); c=s.CenterOfMass; rs=1.
                    else: ax,c,rs=f.Surface.Axis,f.Surface.Center,f.Surface.Radius
                    u=ax.cross(V(1,0,0)) if abs(ax.x)<.7 else ax.cross(V(0,1,0)); u.normalize(); w=ax.cross(u); L=[(v.Point-c).dot(ax) for v in s.Vertexes]; R0=max((v.Point-c-ax*(v.Point-c).dot(ax)).Length for v in s.Vertexes); z=min(L)+.3; q=[]
                    while z<max(L)-.2:
                        for r,m_ in((0,1),(rs*.6,4),(R0*.8,8)):
                            for k in range(m_): p=c+ax*z+(u*math.cos(k*2*math.pi/m_)+w*math.sin(k*2*math.pi/m_))*r; q.append(p) if s.isInside(p,1e-3,False) else None
                        z+=.7
                    ptc[i]=q
                return ptc[i]
            for i,A in enumerate(S):
                for j,B in enumerate(S[i+1:],i+1):
                    if A[1]==B[1] or not A[3].intersect(B[3]) or (A[1][:3]==B[1][:3]=='C06'): continue   # the inside of a bought reducer is the maker's business
                    if (A[1][:5]=='PCB01' and A[2].Volume<20 and ig(B[1])) or (B[1][:5]=='PCB01' and B[2].Volume<20 and ig(A[1])): continue
                    P.append((len(A[2].Faces)*len(B[2].Faces),i,j))
            avec=[x for x in os.environ.get('AVEC','').split('|') if x]   # AVEC='Câble|Collier': only the pairs with one of these texts in a label
            if avec: P=[t for t in P if any(x in S[t[1]][1] or x in S[t[2]][1] for x in avec)]
            P.sort(key=lambda t:t[0]); R={}; lent=[]; n=0
            for c,i,j in P[a::b][int(os.environ.get('SAUT','0')):]:
                A,B=S[i],S[j]; t=time.time()
                if ig(A[1]) or ig(B[1]):
                    if not ig(A[1]): A,B,i,j=B,A,j,i
                    q0=[p for p in points(i) if B[3].isInside(p)]; v=100.*sum(B[2].isInside(p,1e-3,False) for p in q0)/max(1,len(points(i)))   # share of the screw, in %
                else:
                    try: v=A[2].common(B[2]).Volume
                    except Exception: v=-1
                n+=1; t=time.time()-t
                if t>2: lent.append((A[1],B[1],round(t,1)))
                if v>.05 or v<0: R.setdefault((A[1],B[1]),[]).append(round(v,2))
                if time.time()-t0>float(os.environ.get('MAX','75')): break
            for (x,y),v in sorted(R.items(),key=lambda t:-sum(t[1])): print(f'{h}|{x}|{y}|{len(v)}|{sum(v):.2f}|{max(v):.2f}')
            print('#',h,a,'paires faites',n,'sur',len(P[a::b]),'temps',round(time.time()-t0,1),'lentes',lent[:6])
        if q=='axes':
            J={o.Label.split(' ')[0]:o for o in d.Objects if o.Label.startswith(('AD - pivot','DEC - pivot'))}; nom={o.Name:App.Placement(o.Placement) for o in asm.Group if o.TypeId=='Assembly::AssemblyLink'}
            def tourne(p,ax,deg): return App.Placement(V(),App.Rotation()) if not deg else App.Placement(V(),App.Rotation(V(*ax),deg),V(*p))
            print('butées',[(k,j.AngleMin,j.AngleMax,j.EnableAngleMin,j.EnableAngleMax,round(j.Angle,3)) for k,j in J.items()])
            for ad,dec in((0,0),(45,0),(-105,60),(90,-120),(0,180)):
                for n,p in nom.items():
                    fixe=n.startswith('SE_pied'); plat=n.startswith('SE_plat'); T=tourne((0,0,0),(0,0,1),0 if fixe else ad)*(tourne((0,0,70),(1,0,0),dec) if plat else App.Placement()); d.getObject(n).Placement=T*p
                cible={n:App.Placement(d.getObject(n).Placement) for n in nom}; jj=[n for n in nom if not n.startswith(('SE_pied','SE_chassis','SE_plat'))]
                for n in jj: d.getObject(n).Placement=App.Placement(V(3,-2,4),App.Rotation(V(1,2,1),3))*cible[n]   # parts pushed away: the joints must bring them back
                r=asm.solve(); P=lambda n:d.getObject(n).Placement; ang=lambda R:min(math.degrees(R.Angle),360-math.degrees(R.Angle)); ec=lambda A,B:(A.Base-B.Base).Length+ang((A.inverse()*B).Rotation)
                ch=P('SE_chassis')*nom['SE_chassis'].inverse(); pl=next(n for n in nom if n.startswith('SE_plat')); rel=ch.inverse()*P(pl)*nom[pl].inverse(); pi=next(n for n in nom if n.startswith('SE_pied'))
                e=max(ec(P(n),ch*nom[n]) for n in jj); za=ch.multVec(V())-V(); zb=(ch.multVec(V(0,0,50))-V(0,0,50)).Length; da=(rel.multVec(V(0,0,70))-V(0,0,70)).Length+(rel.multVec(V(50,0,70))-V(50,0,70)).Length
                sg=lambda R,u:round(math.degrees(R.Angle)*(1 if R.Axis.dot(V(*u))>0 else -1),1)
                print(f'demandé AD {ad} DEC {dec} | solve {r} | pied bougé {ec(P(pi),nom[pi]):.1e} | pièces fixées au châssis {e:.1e} | axe AD {za.Length+zb:.1e} | axe DEC {da:.1e} | obtenu AD {sg(ch.Rotation,(0,0,1))} DEC {sg(rel.Rotation,(1,0,0))}')
    except Exception: traceback.print_exc(file=sys.stdout)
