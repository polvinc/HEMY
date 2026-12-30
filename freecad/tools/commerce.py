"""Libraries of bought parts (shapes only, taken from the published STEP files). FAMILLE=<text> limits the files. Run with freecadcmd.
ONLY=molette,molette32: only these shapes of the list PLUS, put into the library as it is (no STEP file needed, no other name moves). Then the colours: couleurs.py."""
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
    def etoile(D,h,d,l,L=40):
        """star knob: head of diameter D and thickness h, neck of diameter d and length l, screw M6. y = 0 at the end of the neck, screw toward -Y"""
        t=Part.makeCylinder(D/2,h); up=lambda s:[e for e in s.Edges if e.Curve.TypeId=='Part::GeomLine' and abs(e.tangentAt(e.FirstParameter).z)>.99]
        for i in range(6): a=math.radians(60*i); t=t.cut(Part.makeCylinder(.22*D,h,V(.63*D*math.cos(a),.63*D*math.sin(a))))
        t=t.makeFillet(.05*D,up(t)); t=t.makeFillet(1,[e for e in t.Edges if e.BoundBox.ZLength<1e-6]); v=Part.makeCylinder(3,L,V(0,0,-l-L)); v=v.makeChamfer(.6,[e for e in v.Edges if e.BoundBox.ZMax<-l-L+1e-6])
        s=t.fuse([Part.makeCylinder(d/2,l,V(0,0,-l)),v]).removeSplitter(); q=App.Placement(V(),App.Rotation(V(1,0,0),-90))*App.Placement(V(0,0,l),App.Rotation())
        s.transformShape(q.toMatrix(),True); assert s.Placement.isIdentity(); return s      # into the geometry: a library object has its own Placement, and a rotation left in the shape is lost
    R70,R20=70/math.pi,20/math.pi
    PLUS={'courroie166':(m.MECA,'C03 Belt GT2 166 mm','Width 6 mm. Calculated centre distance: 34.23 mm','courroie',lambda:ruban(34.233,R70+.27,R20+.27,.5,6)),
          'molette':(m.MECA,'C20 Knob M6 x 40, head 25 mm','Mount v2.0. Sizes of the drawing of the shop, AliExpress 1005012654707826','noir',lambda:etoile(25,5.6,12.7,3.4)),
          'molette32':(m.MECA,'C20 Knob M6 x 40, head 32 mm','HEMY v2.1. Sizes of the drawing of the shop, AliExpress 1005012654707826','noir',lambda:etoile(32,8.5,14.8,3.5)),
          'c23':(m.VIS,'C23 Spacer M3x11 male-female','Holds the USB adapter PCB09','laiton',lambda:hexa(5.5).extrude(V(0,0,-11)).cut(Part.makeCylinder(1.5,8,V(0,0,-11))).fuse(Part.makeCylinder(1.5,6))),
          'pcb09':(m.ELEC,'PCB09 USB adapter','Connects the saddle to the Teensy','carte',lambda:boite(7,20.5,1.6,V(-4.5,-23,-1.6),1).fuse(boite(8.5,6,1.6,V(-4.5,-3,-1.6),1)).removeSplitter().cut(Part.makeCylinder(1.6,1.6,V(0,0,-1.6))).cut(Part.makeCylinder(1.6,1.6,V(-.993,-14.324,-1.6)))),
          'moteur23':(m.codes.commerce('QT'),'QT RA motor 17HM15-1684S','Option of the Quiet kit, RA axis only. Same body, 24 mm shaft','v23',moteur),
          'butyle1':(m.codes.commerce('QT'),'QT Butyl sheet, piece 1 (lateral plate B)','56 x 20 x 2 mm. Glued in lateral plate B, from 20 to 40 mm high. 56 x 50 without the Homing kit, 68 x 50 without the Power kit','v23c',lambda:boite(56,20,2,V(),2)),
          'butyle3':(m.codes.commerce('QT'),'QT Butyl sheet, piece 3 (lateral plate A)','40 x 34 x 2 mm. Glued in lateral plate A','v23c',lambda:boite(40,34,2,V(),2))}
    if os.environ.get('ONLY'):
        for k in os.environ['ONLY'].split(','):
            f,l,n,c,fn=PLUS[k]; d=App.openDocument(m.RACINE+f+'.FCStd'); o=d.getObject(k); s=fn(); b=s.BoundBox; assert s.isValid() and len(s.Solids)==1,k
            if not o: y=min(q.Shape.BoundBox.YMin for q in d.Objects if hasattr(q,'Shape')); o=d.addObject('Part::Feature',k); o.Placement=App.Placement(V(-b.XMin,y-8-b.YMax,-b.ZMin),App.Rotation())
            p=o.Placement; o.Shape=s; o.Placement=p; o.Label=l; o.Label2=n; d.recompute(); d.save(); j=O+'/json/couleurs/'+f.replace('/','__')+'.json'; J=json.load(open(j)); J[k]=list(m.C[c]); json.dump(J,open(j,'w'))
            print('OK',l,'volume %.1f'%s.Volume,'box',[round(x,2) for x in(b.XMin,b.XMax,b.YMin,b.YMax,b.ZMin,b.ZMax)],len(s.Faces),'faces'); App.closeDocument(d.Name)
        sys.stdout.flush(); os._exit(0)
    T={}
    for k,(f,l,n,c,sel) in m.BIB.items(): T.setdefault(f,[]).append((k,l,n,c,('comp',[x for x in m.comp() if sel(x)])))
    for k,(f,l,n,c,names,d) in m.KIT.items(): T.setdefault(f,[]).append((k,l,n,c,(d,[x for x in m.kcomp(d) if any(m.dans(x,q) for q in names)])))
    for k,(f,l,n,c,fn) in PLUS.items(): T.setdefault(f,[]).append((k,l,n,c,fn))
    SEUL={'red_corps','red_onde','red_sortie','frein','poignee','sma','pcb01','pcb07','pcb08','fils_bride','fils_platine','fils_in','fils_frein','colliers','m2x10a','m2x10d'}  # several solids, one part
    GR=(('Socket head screw','Socket head screws'),('Button head screw','Button head screws'),('Set screw','Set screws'),('Nut','Nuts'),('Washer','Washers'),('Spacer','Spacers'),('PCB','Boards'),('Board','Boards'),('Screw','Screws'),('Wires','Wires and cable ties'),('Cable ties','Wires and cable ties'))
    cj=O+'/json/couleurs/'; os.makedirs(cj,exist_ok=True)
    for f,L in T.items():
        if os.environ.get('FAMILLE','') not in f: continue
        p=m.RACINE+f+'.FCStd'; os.makedirs(os.path.dirname(p),exist_ok=True); d=App.newDocument('lib'); d.Label=m.codes.titre(f); G={}; col={}; x=y=h=0; larg=60 if f==m.VIS else 420 if 'counterweight' in f else 330
        for k,l,n,c,src in sorted(L,key=lambda t:t[1]):
            if callable(src): s,cc=src(),None
            else:
                w,A=src
                if not A: print('NOTHING',k); continue
                s,cc=fond(w,A[:2] if k=='m2x5' else A if k in SEUL else A[:1],1.5 if k=='pcb01' else 0)
                if k=='gps':  # the straight stub of the antenna cable is replaced by the real cable (cables.py)
                    b=Part.makeBox(20,30,20,V(-15.45,-40,110)); b.Placement=mat(A[0]['m']).inverse().multiply(b.Placement); s=max(s.cut(b).Solids,key=lambda q:q.Volume); cc=[[len(s.Faces),cc[0][1]]]
            o=d.addObject('Part::Feature',k); o.Shape=s; o.Label=l; o.Label2=n; b=s.BoundBox
            if x and x+b.XLength>larg: x,y,h=0,y-h-8,0
            o.Placement=App.Placement(V(x-b.XMin,y-b.YMax,-b.ZMin),App.Rotation()); x+=b.XLength+8; h=max(h,b.YLength)
            q=m.codes.coupe(l)[1]; g=next((t for a,t in GR if q.startswith(a)),'Miscellaneous' if f!=m.MECA else None)
            if g:
                if g not in G: G[g]=d.addObject('App::DocumentObjectGroup','G'); G[g].Label=g
                G[g].addObject(o)
            col[k]=[[len(s.Faces)//len(c),list(m.C[x])] for x in c] if isinstance(c,tuple) else list(m.C[c]) if c else cc
        d.recompute(); d.saveAs(p); json.dump(col,open(cj+f.replace('/','__')+'.json','w')); print('OK',f,len(L),'parts',round(os.path.getsize(p)/1e6,2),'Mo',[ (o.Label,o.Shape.isValid()) for o in d.Objects if o.isDerivedFrom('Part::Feature') and not o.Shape.isValid()]); App.closeDocument(d.Name)
