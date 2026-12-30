"""Pulley 70Ts CNC: Onshape only holds an imported STEP, so the part is rebuilt here from the GT2 tooth profile.
OUTDIR overrides the output folder."""
import sys, os, math, time
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
if not os.environ.get('PULLEY_DONE'):
    os.environ['PULLEY_DONE']='1'; sys.stdout.reconfigure(encoding='utf-8'); t0=time.time()
    import FreeCAD as App, Part, Sketcher, build as B, codes
    V=App.Vector; C=Sketcher.Constraint; NAME='Pulley 70Ts CNC'; F=codes.fichier(codes.onshape(NAME)); out=os.path.join(os.environ.get('OUTDIR',os.path.dirname(H)+'/parts/mount'),os.path.basename(F)+'.FCStd')
    doc=App.newDocument('Pulley_70Ts_CNC'); doc.Label=codes.titre(F); var=doc.addObject('App::VarSet','Dimensions'); var.Label='Dimensions'
    def put(ty,n,v,txt,ex=None):
        var.addProperty('App::Property'+ty,n,'GT2 teeth' if n in('teeth','pitch','PLD','groove_depth','bottom_radius','flank_radius','tip_radius','flank_offset','pitch_radius','outer_radius') else 'Main dimensions',txt)
        if ex: var.setExpression(n,ex)
        else: setattr(var,n,v)
    put('Integer','teeth',70,'Number of teeth'); put('Length','pitch',2,'Pitch of the GT2 belt'); put('Length','PLD',.254,'Distance between the pitch line and the top of the teeth')
    put('Length','groove_depth',.75,'Depth of the tooth gap'); put('Length','bottom_radius',.555,'Radius at the bottom of the tooth gap'); put('Length','flank_radius',1,'Radius of the flanks'); put('Length','tip_radius',.15,'Radius of the tooth tips'); put('Length','flank_offset',.4,'Offset of the centre of the flanks, measured on the pitch line')
    put('Length','pitch_radius',0,'Calculated: teeth x pitch / 2 pi','teeth * pitch / (2 * pi)'); put('Length','outer_radius',0,'Calculated: pitch radius - PLD','pitch_radius - PLD')
    put('Length','width',9,'Width of the pulley'); put('Length','recess_diameter',25.1,'Diameter of the recess'); put('Length','passage_diameter',19,'Diameter of the passage'); put('Length','bottom_thickness',3,'Thickness at the bottom of the recess'); put('Length','entry_chamfer',.5,'Chamfer at the entry of the recess'); doc.recompute()
    body=doc.addObject('PartDesign::Body','Body'); body.Label=NAME; plane=next(f for f in body.Origin.OriginFeatures if f.Role=='XZ_Plane'); rep=[]
    def sketch(label):
        o=body.newObject('Sketcher::SketchObject','Sketch'); o.Label=label; o.AttachmentSupport=[(plane,'')]; o.MapMode='FlatFace'; doc.recompute([o]); return o
    def add(o,c,ex=None):
        i=o.addConstraint(c); r=o.solve()
        if r or o.RedundantConstraints: raise RuntimeError(f'{o.Label}: constraint {c.Type} refused ({r})')
        if ex: o.setExpression(f'Constraints[{i}]',ex)
    def disc(label,r,ex):
        o=sketch(label); o.addGeometry(Part.Circle(V(0,0),V(0,0,1),r),False); add(o,C('Coincident',0,3,-1,1)); add(o,C('Diameter',0,2*r),ex); return o
    def feat(ty,label,prof): f=body.newObject('PartDesign::'+ty,'F'); f.Label=label; f.Profile=prof; return f
    f=feat('Pad','Pad - ring',disc('Sketch - ring',var.outer_radius.Value,'2 * Dimensions.outer_radius')); f.setExpression('Length','Dimensions.width'); f.Reversed=True; doc.recompute()
    f=feat('Pocket','Pocket - passage',disc('Sketch - passage',9.5,'Dimensions.passage_diameter')); f.Type='ThroughAll'; f.SideType='Symmetric'; doc.recompute()
    o=disc('Sketch - recess',12.55,'Dimensions.recess_diameter'); o.setExpression('AttachmentOffset.Base.z','-Dimensions.bottom_thickness'); doc.recompute()
    f=feat('Pocket','Pocket - recess',o); f.Type='ThroughAll'; f.Reversed=False; doc.recompute()
    if abs(body.Shape.BoundBox.YMax-9)>1e-6 or abs(body.Shape.Volume-(math.pi*(var.outer_radius.Value**2*9-9.5**2*3-12.55**2*6)))>1e-3: f.Reversed=True; doc.recompute()
    tip=body.Tip; e=[f'Edge{n}' for n,x in enumerate(tip.Shape.Edges,1) if type(x.Curve).__name__=='Circle' and abs(x.Curve.Radius-12.55)<1e-6 and abs(x.Curve.Center.y-9)<1e-6]
    f=body.newObject('PartDesign::Chamfer','Chamfer'); f.Label='Chamfer - entry of the recess'; f.Base=(tip,e); f.setExpression('Size','Dimensions.entry_chamfer'); doc.recompute()
    # one tooth gap, on the X axis
    Rp,Re=var.pitch_radius.Value,var.outer_radius.Value; r1,r2,r3=.555,1.,.15; a=.4/Rp; G=V(Re-.75+r1,0); d=r2-r1
    u=V(math.cos(a),-math.sin(a)); p=G.dot(u); F=u*(p+math.sqrt(d*d-(G.Length**2-p*p))); D=r2+r3; q=Re-r3        # centre of a flank, then of a tip
    k=(F.Length**2+q*q-D*D)/(2*F.Length*q); w=math.atan2(F.y,F.x)+math.acos(k); T=V(q*math.cos(w),q*math.sin(w))
    A=F+(G-F)*(r2/d); K=F+(T-F)*(r2/D); X=T*(Re/q); mir=lambda v:V(v.x,-v.y); up=V(Re+1,X.y)
    o=sketch('Sketch - GT2 tooth gap')
    def arc(c,s,e):                                              # shorter arc from s to e
        s0,e0=math.atan2(s.y-c.y,s.x-c.x),math.atan2(e.y-c.y,e.x-c.x); fwd=(e0-s0)%(2*math.pi)<math.pi; i=o.addGeometry(Part.ArcOfCircle(Part.Circle(c,V(0,0,1),(s-c).Length),*( (s0,e0) if fwd else (e0,s0))),False); return i,(1,2) if fwd else (2,1)
    base,sb=o.addGeometry(Part.ArcOfCircle(Part.Circle(G,V(0,0,1),r1),math.atan2(A.y,A.x-G.x),2*math.pi-math.atan2(A.y,A.x-G.x)),False),(1,2)
    f1,s1=arc(F,A,K); t1,z1=arc(T,K,X); f2,s2=arc(mir(F),mir(A),mir(K)); t2,z2=arc(mir(T),mir(K),mir(X))
    l=[o.addGeometry(Part.LineSegment(*x),False) for x in((X,up),(up,mir(up)),(mir(up),mir(X)))]
    ring=o.addGeometry(Part.Circle(V(0,0),V(0,0,1),Re),True); sp=[o.addGeometry(Part.LineSegment(V(0,0),x),True) for x in(F,mir(F))]
    add(o,C('Coincident',ring,3,-1,1)); add(o,C('Radius',ring,Re),'Dimensions.outer_radius'); add(o,C('PointOnObject',base,3,-1))
    add(o,C('Radius',base,r1),'Dimensions.bottom_radius'); add(o,C('DistanceX',-1,1,base,3,G.x),'Dimensions.outer_radius - Dimensions.groove_depth + Dimensions.bottom_radius')
    for i,(fl,s,tp,z,ax,pt) in enumerate(((f1,s1,t1,z1,sp[0],sb[0]),(f2,s2,t2,z2,sp[1],sb[1]))):
        add(o,C('Tangent',base,pt,fl,s[0])); add(o,C('Tangent',fl,s[1],tp,z[0])); add(o,C('Coincident',ax,1,-1,1)); add(o,C('Coincident',ax,2,fl,3)); add(o,C('Tangent',tp,z[1],ring))
        if i==0:
            add(o,C('Radius',fl,r2),'Dimensions.flank_radius'); add(o,C('Radius',tp,r3),'Dimensions.tip_radius'); add(o,C('Angle',ax,1,-1,1,a),'Dimensions.flank_offset / Dimensions.pitch_radius * 1 rad')
        else: add(o,C('Equal',fl,f1)); add(o,C('Equal',tp,t1)); add(o,C('Equal',ax,sp[0]))
    add(o,C('Coincident',l[0],1,t1,z1[1])); add(o,C('Coincident',l[0],2,l[1],1)); add(o,C('Coincident',l[1],2,l[2],1)); add(o,C('Coincident',l[2],2,t2,z2[1]))
    add(o,C('Horizontal',l[0])); add(o,C('Vertical',l[1])); add(o,C('Horizontal',l[2])); add(o,C('DistanceX',ring,3,l[1],1,Re+1),'Dimensions.outer_radius + 1 mm'); rep.append(o)
    f=feat('Pocket','Pocket - tooth gap',o); f.Type='ThroughAll'; f.SideType='Symmetric'; doc.recompute()
    m=body.newObject('PartDesign::PolarPattern','Repetition'); m.Label='Polar pattern - teeth'; m.Originals=[f]; m.Axis=(next(x for x in body.Origin.OriginFeatures if x.Role=='Y_Axis'),['']); m.Angle=360; m.setExpression('Occurrences','Dimensions.teeth'); body.Tip=m; doc.recompute()
    for x in doc.Objects:
        if x.TypeId.startswith(('Sketcher','PartDesign')) and x not in(body,body.Tip): x.Visibility=False
        if x.TypeId=='App::Origin': x.Visibility=False
    for x in doc.Objects:
        if x.TypeId.startswith('PartDesign') and x is not body: print('  ',x.Label,x.State,x.getStatusString(),round(x.Shape.Volume,3),len(x.Shape.Faces))
    import changes; changes.apply('A12',doc,body)      # round edges of the centre hole
    doc.saveAs(out); ref=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'+codes.publie(codes.onshape(NAME))
    print('BILAN pulley ddl',[(x.Label,x.DoF) for x in doc.Objects if x.TypeId.startswith('Sketcher')],B.compare(body,ref),'| %.0f s'%(time.time()-t0))
