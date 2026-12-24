"""Trial assembly: Main frame A (grounded), cube M4, Lateral A, RA motor support. Positions checked against the Onshape assembly."""
import sys, os
import FreeCAD as App, Part
if not os.environ.get('ASM_DONE'):
    os.environ['ASM_DONE']='1'; sys.stdout.reconfigure(encoding='utf-8')
    for m in('Assembly',): sys.path.append(App.getHomePath()+'Mod/'+m) if App.getHomePath()+'Mod/'+m not in sys.path else None
    import JointObject, UtilsAssembly
    O='/Users/paulvincent/PyProg/HEMY/wip-freecad/'; V=App.Vector
    def pl(r,t): return App.Placement(App.Matrix(r[0],r[1],r[2],t[0],r[3],r[4],r[5],t[1],r[6],r[7],r[8],t[2]))
    TARGET={'Main frame A':pl([1,0,0,0,1,0,0,0,1],[0,0,0]),'Cube M4 12x12x12':pl([1,0,0,0,-1,0,0,0,-1],[-42,-44,17]),
            'Lateral A':pl([1,0,0,0,0,-1,0,1,0],[-1,-49,61]),'Motor Support':pl([.2588190451,-.9659258263,0,.9659258263,.2588190451,0,0,0,1],[0,0,27])}
    doc=App.newDocument('Essai_assemblage'); f=O+'HEMY2 - Essai assemblage.FCStd'; doc.saveAs(f)
    asm=doc.addObject('Assembly::AssemblyObject','Assemblage'); asm.Type='Assembly'; jg=UtilsAssembly.getJointGroup(asm); L={}
    for n,t in TARGET.items():
        src=App.openDocument(O+f'HEMY2 - {n}.FCStd',True); body=next(o for o in src.Objects if o.TypeId=='PartDesign::Body')
        l=asm.newObject('App::Link',n.replace(' ','_')); l.LinkedObject=body; l.Label=n; l.Placement=t; L[n]=l
    doc.recompute()
    for n in('Main frame A','Motor Support'):
        g=jg.newObject('App::FeaturePython','Fixe'); JointObject.GroundedJoint(g,L[n]); g.Label='Fixe - '+n
    def circle(n,c,ax,r=2):
        for i,e in enumerate(L[n].LinkedObject.Shape.Edges,1):
            if e.Curve.TypeId=='Part::GeomCircle' and (e.Curve.Center-V(*c)).Length<1e-4 and abs(e.Curve.Radius-r)<1e-6 and abs(abs(e.Curve.Axis.dot(V(*ax)))-1)<1e-9: return f'Edge{i}'
        raise SystemExit(f'no circle {n} {c}')
    def fixed(label,a,ea,b,eb):
        j=jg.newObject('App::FeaturePython','Fixation'); JointObject.Joint(j,0); j.Label=label
        ra,rb=[L[a],[ea,ea]],[L[b],[eb,eb]]
        pa,pb=UtilsAssembly.findPlacement([L[a],[ea,ea]]),UtilsAssembly.findPlacement([L[b],[eb,eb]])
        d=(TARGET[a]*pa).inverse()*(TARGET[b]*pb); print(label,'| mate gap mm',round(d.Base.Length,6),'| turn',[round(x,1) for x in d.Rotation.toEuler()])
        j.Offset1=App.Placement(d.Base,d.Rotation); j.Proxy.setJointConnectors(j,[ra,rb]); return j
    fixed('Main frame A / cube','Main frame A',circle('Main frame A',(-42,-44,5),(0,0,1)),'Cube M4 12x12x12',circle('Cube M4 12x12x12',(0,0,12),(0,0,1)))
    fixed('Lateral A / cube','Cube M4 12x12x12',circle('Cube M4 12x12x12',(0,6,6),(0,1,0)),'Lateral A',circle('Lateral A',(-41,-50,1),(0,0,1)))
    doc.recompute()
    # move the free parts away, then let the solver bring them back: proves that the joints hold the parts
    for n in('Cube M4 12x12x12','Lateral A'): L[n].Placement=App.Placement(V(7,-9,11),App.Rotation(V(1,2,3),8))*TARGET[n]
    print('solve',asm.solve()); doc.recompute()
    for n,t in TARGET.items():
        d=t.inverse()*L[n].Placement; print(f'{n:18} écart position {d.Base.Length:.6f} mm, angle {d.Rotation.Angle*57.29578:.6f}°')
    ks=list(L)
    for i,a in enumerate(ks):
        for b in ks[i+1:]:
            A,B=(L[n].LinkedObject.Shape.copy() for n in(a,b)); A.Placement=L[a].Placement; B.Placement=L[b].Placement
            print(f'  {a} / {b}: volume commun {A.common(B).Volume:.4f} mm3, distance {A.distToShape(B)[0]:.3f} mm')
    doc.save(); print('saved',f)
