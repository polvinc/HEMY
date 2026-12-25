"""Libraries of bought parts (shapes only, taken from the published STEP files). FAMILLE=<text> limits the files. Run with freecadcmd."""
import os,sys,json,math
if not os.environ.get('COMDONE'):
    os.environ['COMDONE']='1'; sys.stdout.reconfigure(encoding='utf-8')
    O=os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,O); import monture as m, Part, FreeCAD as App
    V=App.Vector
    def mat(r): q=App.Matrix(*[x for l in r for x in l],0,0,0,1); return App.Placement(q)
    def brep(d,c): s=Part.Shape(); s.importBrep(m.DATA+d+'/'+c['defn']['file']); return s
    def fond(d,L,petit=0):
        """one shape from several STEP components, in the frame of the first one, and its colours face by face"""
        F=mat(L[0]['m']); S=[]; col=[]
        for c in L:
            s=brep(d,c)
            if petit and s.Volume<petit: continue
            s.Placement=F.inverse().multiply(mat(c['m'])).multiply(s.Placement); S.append(s); col.append([len(s.Faces),c['col'] or [.75,.75,.75]])
        return (S[0] if len(S)==1 else Part.makeCompound(S)),col
    # ---- shapes that no STEP file holds
    def ruban(C,R,r,e,b):
        a=math.asin((R-r)/C); f=lambda R,r:[Part.Arc(V(R*math.sin(a),R*math.cos(a)),V(-R,0),V(R*math.sin(a),-R*math.cos(a))).toShape(),Part.LineSegment(V(R*math.sin(a),-R*math.cos(a)),V(C+r*math.sin(a),-r*math.cos(a))).toShape(),Part.Arc(V(C+r*math.sin(a),-r*math.cos(a)),V(C+r,0),V(C+r*math.sin(a),r*math.cos(a))).toShape(),Part.LineSegment(V(C+r*math.sin(a),r*math.cos(a)),V(R*math.sin(a),R*math.cos(a))).toShape()]
        return Part.Face([Part.Wire(f(R+e/2,r+e/2)),Part.Wire(f(R-e/2,r-e/2))],'Part::FaceMakerBullseye').extrude(V(0,0,b))
    def boite(x,y,z,o=V(),r=0):
        s=Part.makeBox(x,y,z,o); return s.makeFillet(r,[e for e in s.Edges if abs(e.tangentAt(e.FirstParameter).z)>.99]) if r else s
    def hexa(p): return Part.Face(Part.makePolygon([V(p/math.sqrt(3)*math.cos(math.radians(60*i)),p/math.sqrt(3)*math.sin(math.radians(60*i))) for i in range(7)]))
    def moteur(): c=next(c for c in m.comp() if c['name']=='17HM15-0904S'); s=brep('comp',c); bout=Part.makeCylinder(2.5,2.6,V(0,0,31.4)).cut(Part.makeBox(6,2,2.6,V(-3,2,31.4))); return s.fuse([bout,Part.makeCylinder(2.5,2,V(0,0,17))]).removeSplitter()
    R70,R20=70/math.pi,20/math.pi
    PLUS={'courroie166':(m.MECA,'C03 Courroie GT2 166 mm','Largeur 6 mm. Entraxe calculé : 34,23 mm','courroie',lambda:ruban(34.233,R70+.27,R20+.27,.5,6)),
          'c23':(m.VIS,'C23 Entretoise M3x11 mâle-femelle','Tient l\'adaptateur USB PCB09','laiton',lambda:hexa(5.5).extrude(V(0,0,-11)).cut(Part.makeCylinder(1.5,8,V(0,0,-11))).fuse(Part.makeCylinder(1.5,6))),
          'pcb09':(m.ELEC,'PCB09 Adaptateur USB','Relie la platine au Teensy','carte',lambda:boite(7,20.5,1.6,V(-4.5,-23,-1.6),1).fuse(boite(8.5,6,1.6,V(-4.5,-3,-1.6),1)).removeSplitter().cut(Part.makeCylinder(1.6,1.6,V(0,0,-1.6))).cut(Part.makeCylinder(1.6,1.6,V(-.993,-14.324,-1.6)))),
          'moteur23':('parts/quiet/HEMY Quiet - Pieces du commerce','Moteur 17HM15-1684S','Option du kit Silence, axe AD seulement. Même corps, arbre de 24 mm','v23',moteur),
          'butyle1':('parts/quiet/HEMY Quiet - Pieces du commerce','Butyle, morceau 1 - 56x20x2','Collé dans la plaque latérale B, de 20 à 40 mm de haut. 56 x 50 sans le kit Home, 68 x 50 sans le kit Alimentation','v23c',lambda:boite(56,20,2,V(),2)),
          'butyle3':('parts/quiet/HEMY Quiet - Pieces du commerce','Butyle, morceau 3 - 40x34x2','Collé dans la plaque latérale A','v23c',lambda:boite(40,34,2,V(),2))}
    T={}
    for k,(f,l,n,c,sel) in m.BIB.items(): T.setdefault(f,[]).append((k,l,n,c,('comp',[x for x in m.comp() if sel(x)])))
    for k,(f,l,n,c,names,d) in m.KIT.items(): T.setdefault(f,[]).append((k,l,n,c,(d,[x for x in m.kcomp(d) if any(m.dans(x,q) for q in names)])))
    for k,(f,l,n,c,fn) in PLUS.items(): T.setdefault(f,[]).append((k,l,n,c,fn))
    SEUL={'red_corps','red_onde','red_sortie','frein','poignee','sma','pcb01','pcb07','pcb08','fils_bride','fils_platine','fils_in','fils_frein','colliers','m2x10a','m2x10d'}  # several solids, one part
    GR=(('Vis CHC','Vis à tête cylindrique'),('Vis bombée','Vis à tête bombée'),('Vis sans','Vis sans tête'),('Écrou','Écrous'),('Rondelle','Rondelles'),('Entretoise','Entretoises'),('PCB','Cartes'),('Carte','Cartes'),('Vis','Visserie'),('Fils','Fils et colliers'),('Colliers','Fils et colliers'))
    cj=O+'/json/couleurs/'; os.makedirs(cj,exist_ok=True)
    for f,L in T.items():
        if os.environ.get('FAMILLE','') not in f: continue
        p=m.RACINE+f+'.FCStd'; os.makedirs(os.path.dirname(p),exist_ok=True); d=App.newDocument('lib'); d.Label=f.split('/')[1]; G={}; col={}; x=y=h=0; larg=60 if f==m.VIS else 420 if 'Counterweight' in f else 330
        for k,l,n,c,src in sorted(L,key=lambda t:t[1]):
            if callable(src): s,cc=src(),None
            else:
                w,A=src
                if not A: print('RIEN',k); continue
                s,cc=fond(w,A[:2] if k=='m2x5' else A if k in SEUL else A[:1],1.5 if k=='pcb01' else 0)
                if k=='gps':  # the straight stub of the antenna cable is replaced by the real cable (cables.py)
                    b=Part.makeBox(20,30,20,V(-15.45,-40,110)); b.Placement=mat(A[0]['m']).inverse().multiply(b.Placement); s=max(s.cut(b).Solids,key=lambda q:q.Volume); cc=[[len(s.Faces),cc[0][1]]]
            o=d.addObject('Part::Feature',k); o.Shape=s; o.Label=l; o.Label2=n; b=s.BoundBox
            if x and x+b.XLength>larg: x,y,h=0,y-h-8,0
            o.Placement=App.Placement(V(x-b.XMin,y-b.YMax,-b.ZMin),App.Rotation()); x+=b.XLength+8; h=max(h,b.YLength)
            q=l.split(' ',1)[1] if l[1:3].isdigit() else l; g=next((t for a,t in GR if q.startswith(a)),'Divers' if f!=m.MECA else None)
            if g:
                if g not in G: G[g]=d.addObject('App::DocumentObjectGroup','G'); G[g].Label=g
                G[g].addObject(o)
            col[k]=[[len(s.Faces)//len(c),list(m.C[x])] for x in c] if isinstance(c,tuple) else list(m.C[c]) if c else cc
        d.recompute(); d.saveAs(p); json.dump(col,open(cj+f.replace('/','__')+'.json','w')); print('OK',f,len(L),'pièces',round(os.path.getsize(p)/1e6,2),'Mo',[ (o.Label,o.Shape.isValid()) for o in d.Objects if o.isDerivedFrom('Part::Feature') and not o.Shape.isValid()]); App.closeDocument(d.Name)
