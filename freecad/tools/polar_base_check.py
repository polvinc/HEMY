"""Polar Base, last step: the table "Settings" of its complete file against the Python model. Run with freecadcmd: HAUT=base HEMY_BASE=<folder of polar_base_export.py>.
For every pose of poses.json: each part that the Python model shows must be there, at its place, and nothing more.
The Python model presses the springs PL-H25 a little more or less when the azimuth screw leans, by 13 mm x sin(0.5 deg) = 0.113 mm at most, near 3 deg of azimuth. Here the wheel, its crown and its springs keep their place along the screw: up to 0.115 mm of difference for these parts only, 0.1 for the others. PL-K01 is compared by its box only: the real socket is drawn here, and its edges are cut a little differently, which shows by 0.4 mm when azimuth turns the box. The board, its plugs, the ties and the leads are not in the Python model: polar_base_box.py checks them. Then the limits, the rods and the motors that Settings shows.
HEMY v2.1 on the base (HAUT=all, started by CHECK=settings of sealed_body_assembly.py): the mount must follow the tilt plate, and RA and DEC must turn. SUR=<n>/<of> takes only a share of the poses, to run several at once."""
import os,sys,json,math,traceback
if not os.environ.get('C27DONE'):
    os.environ['C27DONE']='1'; sys.stdout.reconfigure(encoding='utf-8'); sys.dont_write_bytecode=True
    O=os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,O); import monture as m, Part, FreeCAD as App; sys.path.append(App.getHomePath()+'Mod/Assembly'); import JointObject
    V=App.Vector; mat=lambda r:App.Placement(App.Matrix(*[x for l in r for x in l],0,0,0,1)); h=os.environ['HAUT']; ROLE=dict(m.cles(h)); ecart=lambda A,B:(lambda q:q.Base.Length+math.degrees(min(q.Rotation.Angle,2*math.pi-q.Rotation.Angle)))(A.inverse()*B)
    try:
        App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True); d=App.openDocument(m.RACINE+m.HAUT[h][0]+'.FCStd',True); asm=d.getObject('Assemblage'); R=d.getObject('Settings'); K={k:d.getObject('SE_'+k) for k,_ in m.cles(h)}
        def monde(k):
            l=K[k]; b=l.getParentGeoFeatureGroup(); return l.Placement if b is None or b==asm else b.Placement*l.Placement
        def solides(k):
            """parts of a group in the world, each copy apart. The two wheels are turned back: the Python model does not turn them"""
            P=monde(k); tour={'q7':App.Rotation(V(0,0,1),-360*R.altitude_turns),'q4':App.Rotation(V(1,0,0),-360*R.azimuth_turns),'qm6':App.Rotation(V(1,0,0),-360*R.azimuth_turns)}.get(k); Q=P*App.Placement(V(),tour)*P.inverse() if tour else None
            b=K[k].getParentGeoFeatureGroup(); debut=(b.Name+'.' if b is not None and b!=asm else '')+K[k].Name+'.'
            for n,s in feuilles(K[k],debut):
                if Q: s=s.copy(); s.Placement=Q*s.Placement
                yield n,s
        def feuilles(o,ch):
            t=o.getLinkedObject(True)
            if o.TypeId=='Assembly::AssemblyLink' or t.TypeId=='App::Part':
                for c in (o if o.TypeId=='Assembly::AssemblyLink' else t).Group:
                    if hasattr(c,'Placement') and c.TypeId!='App::Origin': yield from feuilles(c,ch+c.Name+'.')
            else:
                s=Part.getShape(asm,ch,needSubElement=False); n=getattr(o,'ElementCount',0)
                if n: L=s.childShapes(); assert len(L)==n,(o.Label,len(L),n); yield from((o.Label,x) for x in L)
                else: yield o.Label,s
        cm=lambda s:sum((x.CenterOfMass*x.Volume for x in s.Solids),V())*(1/s.Volume); bb=lambda b:(b.XMin,b.XMax,b.YMin,b.YMax,b.ZMin,b.ZMax); a,b=map(int,os.environ.get('SUR','0/1').split('/')); bad=0
        for q in json.load(open(os.environ['HEMY_BASE']+'/poses.json'))[a::b]:
            R.Latitude,R.Azimuth,R.Motors=q['latitude'],q['azimuth'],q['motors']; d.recompute(); r=asm.solve(); d.recompute()
            F=[(k,n,s.Volume,cm(s),bb(s.optimalBoundingBox(False,False))) for k in m.BASE27 if k in K and k!='qm4' and (k=='q5r' or K[k].Visibility) for n,s in solides(k) if n.startswith('PL-') and not n.startswith('PL-K31')]; pris=set(); pire={}; loin=[]
            for n,v,c,B in q['shapes']:
                if (n.startswith('PL-H35') or 'rim screw' in n) and h=='base': continue
                i=min((i for i,f in enumerate(F) if i not in pris and f[1].startswith(n.split(' ')[0]) and abs(f[2]-v)<max(.05,(.05 if n.startswith(('PL-H25','PL-K01')) else 2e-3)*v)),key=lambda i:(F[i][3]-V(*c)).Length,default=None)
                if i is None: loin.append((n,None)); continue
                e=max(0 if n.startswith('PL-K01') else (F[i][3]-V(*c)).Length,0 if n.startswith('PL-H44') else max(abs(x-y) for x,y in zip(F[i][4],B)))      # H44: its socket turns with the tilt plate, not in the Python model
                if e>(.5 if n.startswith('PL-K01') else .115 if F[i][0] in('q4','qm6') else .1): loin.append((n,round(e,3)))
                pris.add(i); pire[F[i][0]]=max(pire.get(F[i][0],0),e)
            trop=[f[1] for i,f in enumerate(F) if i not in pris]; ok=not loin and not trop and r==0; bad+=not ok
            print('OK ' if ok else 'PROBLEM',f"lat {q['latitude']:g} az {q['azimuth']:g} motors {q['motors']} | rod {R.rod:g} | wheels {R.altitude_turns:.2f} and {R.azimuth_turns:.2f} turns | {len(pris)} parts at their place, largest difference",{k:round(x,4) for k,x in sorted(pire.items(),key=lambda t:-t[1])[:3]},'mm','' if ok else f'| solve {r} not found {loin} too many {trop}',flush=True)
        if a==0:
            for la,z,mo,lb,zb,rod,vu in((20,-9,True,30.5,-6.5,111,'qm1 qm2 qm3 qm5'),(36,0,True,36,0,111,'qm1 qm2 qm3 qm5'),(36.1,0,True,36.1,0,104,'qm1 qm2 qm3 qm5'),(47.9,0,True,47.9,0,104,'qm1 qm2 qm3 qm4 qm5'),(52.5,0,True,52.5,0,104,'qm1 qm2 qm3 qm5'),(52.7,0,True,52.7,0,91,'qm1 qm2 qm3 qm5'),(80,9,True,60.5,6.5,91,'qm1 qm2 qm3 qm5'),(48,0,False,48,0,104,'')):
                R.Latitude,R.Azimuth,R.Motors=la,z,mo; d.recompute(); g=' '.join(k for k in('qm1','qm2','qm3','qm4','qm5') if K[k].Visibility); t=[k for k in('q8a','q8b','q8c') if K[k].Visibility]; ok=abs(R.lat.Value-lb)<1e-9 and abs(R.az.Value-zb)<1e-9 and R.rod==rod and g==vu and t==[{91:'q8a',111:'q8b',104:'q8c'}[rod]]; bad+=not ok
                print('OK ' if ok else 'PROBLEM',f'asked {la} / {z}, motors {mo} | got {R.lat.Value:g} / {R.az.Value:g}, rod {R.rod:g}, shown {t} {g or "no motor"}')
            if h=='all':
                R.Latitude,R.Azimuth,R.RA,R.DEC=48,0,0,0; d.recompute(); G=[k for k in K if ROLE[k]!='base']; nom={k:mat(m.inv(m.pose27(48,0)['mount']))*monde(k) for k in G}
                for la,z,ra,dec in((48,0,40,0),(30.5,6.5,-105,90),(60.5,-6,90,-120),(35,3,200,30),(48,0,0,0)):
                    R.Latitude,R.Azimuth,R.RA,R.DEC=la,z,ra,dec; d.recompute(); r=asm.solve(); d.recompute(); X=m.pose27(la,z)['mount']; A=m.mul(X,m.autour((0,0,0),(0,0,1),min(max(ra,-105),90))); D=m.mul(A,m.autour((0,0,70),(1,0,0),dec)); e=max((ecart(monde(k),mat({'ground':X,'DEC':D}.get(ROLE[k],A))*nom[k]),k) for k in G); ok=e[0]<1e-4 and r==0; bad+=not ok
                    print('OK ' if ok else 'PROBLEM',f'lat {la} az {z} RA {ra} DEC {dec} | solve {r} | mount, largest difference {e[0]:.1e} ({e[1]})')
        print('RESULT',h,'no fault' if not bad else f'{bad} faults')
    except Exception: traceback.print_exc(file=sys.stdout)
