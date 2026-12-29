"""Runs inside FreeCAD (see README.md): writes what each part file holds as JSON, for convert.py.
OUT=<folder> PARTS='mount/A07*' ../../freecad/tools/fc.sh $PWD/fc_dump.py
For each part: the sizes of the table "Dimensions", every sketch (curves, constraints, expressions), every feature,
the volume after each feature, and the final volume, box and centre of mass."""
import FreeCAD as App, Part, json, os, glob, sys, traceback
R=os.path.abspath(os.path.join(os.environ['HEMY_OUTILS'],'..','parts')); OUT=os.environ['OUT']; os.makedirs(OUT,exist_ok=True)
v3=lambda v:[v.x,v.y,v.z]
def mat(p): m=p.toMatrix(); return [[m.A[4*i+j] for j in range(4)] for i in range(4)]
def com(s):
    V=sum(x.Volume for x in s.Solids); return [sum(x.Volume*x.CenterOfMass[i] for x in s.Solids)/V for i in range(3)] if V else None
def val(x): return x if hasattr(x,'TypeId') else getattr(x,'Value',x)      # an object is not a number, even if it has a size named Value (a shell)
def geom(g):
    t=g.TypeId.split('::')[-1]
    if t=='GeomLineSegment': return dict(t='line',a=v3(g.StartPoint)[:2],b=v3(g.EndPoint)[:2])
    if t=='GeomCircle': return dict(t='circle',c=v3(g.Center)[:2],r=g.Radius)
    if t=='GeomArcOfCircle': return dict(t='arc',c=v3(g.Center)[:2],r=g.Radius,a=v3(g.StartPoint if g.Circle.Axis.z>0 else g.EndPoint)[:2],b=v3(g.EndPoint if g.Circle.Axis.z>0 else g.StartPoint)[:2])      # always counter-clockwise, as the constraints of FreeCAD count the ends
    if t=='GeomPoint': return dict(t='point',a=[g.X,g.Y])
    if t=='GeomBSplineCurve': return dict(t='spline',poles=[v3(p)[:2] for p in g.getPoles()],knots=g.getKnots(),mults=g.getMultiplicities(),weights=g.getWeights(),degree=g.Degree,periodic=g.isPeriodic(),a=v3(g.StartPoint)[:2],b=v3(g.EndPoint)[:2])
    if t=='GeomArcOfEllipse' or t=='GeomEllipse': return dict(t='ellipse',raw=str(g))
    return dict(t='?',raw=t)
def sketch(s):
    E={}
    for p,e in s.ExpressionEngine:
        q=p.lstrip('.')
        if q.startswith('Constraints[') : E[int(q[12:].split(']')[0])]=e
        elif q.startswith('Constraints.'):
            n=q[12:]; E[next(i for i,c in enumerate(s.Constraints) if c.Name==n)]=e
        else: E[q]=e
    C=[]
    for i,c in enumerate(s.Constraints):
        d=dict(t=c.Type,f=c.First,fp=c.FirstPos,s=c.Second,sp=c.SecondPos,h=c.Third,hp=c.ThirdPos,on=c.IsActive,drive=c.Driving,name=c.Name)
        if c.Type in('Distance','DistanceX','DistanceY','Radius','Diameter','Angle'): d['v']=c.Value; d['e']=E.get(i)
        if c.Type=='Text': d['text']={k:str(getattr(c,k)) for k in dir(c) if not k.startswith('_') and not callable(getattr(c,k,None))}
        C.append(d)
    ext=[]
    for o,subs in s.ExternalGeometry:
        for u in subs:
            q=None
            try: e=o.Shape.getElement(u.split('.')[-1]); q=v3(e.Point) if e.ShapeType=='Vertex' else mid(e)['p']
            except Exception: pass
            ext.append([o.Name,u,q])
    return dict(place=mat(s.getGlobalPlacement() if hasattr(s,'getGlobalPlacement') else s.Placement),offset=mat(s.AttachmentOffset),support=[[o.Name,list(u)] for o,u in (s.AttachmentSupport or [])],
        geo=[dict(geom(g),k=s.getConstruction(i)) for i,g in enumerate(s.Geometry)],
        ext=[geom(g) for g in s.ExternalGeo[2:]],extsrc=ext,cons=C,exprs={k:e for k,e in E.items() if not isinstance(k,int)},full=bool(getattr(s,'FullyConstrained',False)),dof=getattr(s,'DoF',None))
SKIP={'Shape','AddSubShape','PreviewShape','SuppressedShape','Label','Label2','Visibility','_Body','ShapeMaterial','ExpressionEngine','_ElementMapVersion','Placement','Geometry','Constraints','ExternalGeo','InternalShape'}
def link(v):
    if v is None: return None
    if isinstance(v,(int,float,str,bool)): return v
    if hasattr(v,'Value') and not hasattr(v,'TypeId'): return v.Value
    if isinstance(v,App.Vector): return v3(v)
    if hasattr(v,'Name') and hasattr(v,'TypeId'): return {'obj':v.Name}
    if isinstance(v,(list,tuple)): return [link(x) for x in v]
    if isinstance(v,App.Placement): return mat(v)
    return str(v)
def mid(e):
    a,b=e.ParameterRange; p=e.valueAt((a+b)/2); return dict(p=v3(p),len=e.Length,kind=e.Curve.TypeId.split('::')[-1])
def inside(e):
    """a point well inside a face"""
    w=e.ParameterRange; best=None
    for i in range(1,16):
        for j in range(1,16):
            P=e.valueAt(w[0]+(w[1]-w[0])*i/16,w[2]+(w[3]-w[2])*j/16)
            if e.isInside(P,1e-6,False):
                r=e.OuterWire.distToShape(Part.Vertex(P))[0]
                if best is None or r>best[0]: best=(r,P)
    return best[1]
def feature(o):
    d=dict(name=o.Name,label=o.Label,note=o.Label2,type=o.TypeId.split('::')[-1],exprs=dict((p.lstrip('.'),e) for p,e in o.ExpressionEngine))
    if o.TypeId=='Sketcher::SketchObject': d['sketch']=sketch(o); return d
    d['p']={p:link(getattr(o,p)) for p in o.PropertiesList if p not in SKIP}
    try: d['volume']=o.Shape.Volume; d['faces']=len(o.Shape.Faces); d['area']=o.Shape.Area; d['com']=com(o.Shape)
    except Exception as x: d['volume']=None; d['why']=str(x)
    if o.TypeId in('PartDesign::Pad','PartDesign::Pocket') and o.Profile[1] and any(o.Profile[1]):          # only some regions of the sketch
        d['regions']=[]
        for u in o.Profile[1]:
            F=o.Profile[0].getSubObject(u) if u else None
            if F is None: d['regions'].append(u); continue
            q=inside(F); w=o.Profile[0].getGlobalPlacement().inverse().multVec(q); d['regions'].append([w.x,w.y,w.z])
    if d['type']=='Draft':
        F=o.NeutralPlane[0].Shape.getElement(o.NeutralPlane[1][0]); q=inside(F); d['neutral']=dict(p=v3(q),n=v3(F.normalAt(*F.Surface.parameter(q))))
    if d['type'] in('Fillet','Chamfer','Draft','Thickness'):
        b,subs=o.Base; T=b.Shape; d['picks']=[]
        for u in subs:
            e=T.getElement(u.split('.')[-1] if '.' in u else u)
            if e.ShapeType=='Edge': d['picks'].append(mid(e))
            else:
                q=inside(e)
                d['picks'].append(dict(face=v3(q),normal=v3(e.normalAt(*e.Surface.parameter(q))),surface=e.Surface.TypeId.split('::')[-1],edges=[mid(x) for x in e.Edges]))
    for k in('UpToFace','UpToFace2'):
        w=getattr(o,k,None)
        if w and w[1] and w[1][0]:
            F=w[0].Shape.getElement(w[1][0]); d[k]=dict(p=v3(F.CenterOfMass),plane=F.Surface.TypeId.split('::')[-1],n=v3(F.Surface.Axis) if hasattr(F.Surface,'Axis') else None,at=v3(F.Surface.Position) if hasattr(F.Surface,'Position') else None)
        elif w: d[k]=dict(obj=w[0].Name)
    return d
def part(f):
    d=App.openDocument(f,True); J=dict(file=os.path.relpath(f,R),bodies=[],names={o.Name:o.Label for o in d.Objects})
    try:
        for v in d.findObjects('App::VarSet'):
            J['dims']=[dict(name=p,value=val(getattr(v,p)),unit=str(getattr(getattr(v,p),'Unit','')) ,doc=v.getDocumentationOfProperty(p),e=dict((a.lstrip('.'),b) for a,b in v.ExpressionEngine).get(p)) for p in v.PropertiesList if v.getGroupOfProperty(p) not in('Base','')]
            J['varset']=[v.Name,v.Label]
        for b in d.findObjects('PartDesign::Body'):
            g=[feature(o) for o in b.Group]; s=b.Shape
            if any(o.TypeId=='PartDesign::FeatureBase' for o in b.Group): s.exportStep(os.path.join(OUT,os.path.basename(f)[:-6]+'.step'))      # a solid drawn in another program: it has no features here either
            bb=s.optimalBoundingBox(False,False)
            J['bodies'].append(dict(name=b.Name,label=b.Label,note=b.Label2,tip=b.Tip.Name if b.Tip else None,place=mat(b.Placement),features=g,volume=s.Volume,area=s.Area,faces=len(s.Faces),solids=len(s.Solids),com=com(s),box=[[bb.XMin,bb.YMin,bb.ZMin],[bb.XMax,bb.YMax,bb.ZMax]]))
        J['loose']=[[o.Name,o.TypeId,o.Label] for o in d.Objects if o.isDerivedFrom('Part::Feature') and not o.isDerivedFrom('PartDesign::Feature') and not o.isDerivedFrom('Sketcher::SketchObject') and o.TypeId!='PartDesign::Body']
    finally: App.closeDocument(d.Name)
    return J
for pat in os.environ.get('PARTS','mount/*').split(','):
    for f in sorted(glob.glob(os.path.join(R,pat+'.FCStd'))):
        n=os.path.basename(f)[:-6]
        try: json.dump(part(f),open(os.path.join(OUT,n+'.json'),'w')); print('DUMP',n)
        except Exception: print('FAIL',n); traceback.print_exc()
