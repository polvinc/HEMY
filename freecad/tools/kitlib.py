"""Small language to write the parts of the kits as native FreeCAD features: constrained sketches, pads, pockets, holes, fillets.
Every feature gets a clear French name, its reason in the "Description" column, and the main dimensions live in the table "Cotes".
Used by kit_power.py, kit_saddle.py, kit_homing.py, polar_base.py and sealed_body*.py. The result is compared with the published STEP file."""
import math, os, re, sys, traceback; import codes
import FreeCAD as App, Part, Sketcher
V=App.Vector; C=Sketcher.Constraint; EPS=1e-6
RACINE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
STEPS=os.path.dirname(RACINE.rstrip('/'))+'/'
ARIAL='/System/Library/Fonts/Supplemental/Arial.ttf'; GRAS='/System/Library/Fonts/Supplemental/Arial Bold.ttf'

# ---- dimensions with a formula: D(22,'Dimensions.epaisseur')-12.8 keeps the link
class D(float):
    def __new__(c,v,e=None): x=float.__new__(c,v); x.e=e; return x
    def _t(x,mm=True): return x.e if getattr(x,'e',None) else (f'({float(x):.9g} mm)' if mm else f'({float(x):.9g})')
    def __add__(a,b): return D(float(a)+float(b),f'({D._t(a)} + {D._t(b)})')
    def __radd__(a,b): return D(float(a)+float(b),f'({D._t(b)} + {D._t(a)})') if b else a
    def __sub__(a,b): return D(float(a)-float(b),f'({D._t(a)} - {D._t(b)})')
    def __rsub__(a,b): return D(float(b)-float(a),f'({D._t(b)} - {D._t(a)})') if b else -a
    def __mul__(a,b): return D(float(a)*float(b),f'({D._t(a)} * {D._t(b,False)})')
    __rmul__=__mul__
    def __truediv__(a,b): return D(float(a)/float(b),f'({D._t(a)} / {D._t(b,False)})')
    def __neg__(a): return D(-float(a),f'(-1 * {D._t(a)})')
def expr(v): return getattr(v,'e',None)

# ---- planes
def XY(z=0): return ('XY_Plane',z,App.Placement(V(0,0,float(z)),App.Rotation()))
def XZ(d=0): return ('XZ_Plane',d,App.Placement(V(0,-float(d),0),App.Rotation(V(1,0,0),90)))           # normal -Y, like the front view
def YZ(x=0): return ('YZ_Plane',x,App.Placement(V(float(x),0,0),App.Rotation(V(1,1,1),120)))            # normal +X
def PL(o,z,x):
    z,x=V(*z).normalize(),V(*x); x=(x-z*x.dot(z)).normalize(); y=z.cross(x)
    p=App.Placement(App.Matrix(x.x,y.x,z.x,o[0],x.y,y.y,z.y,o[1],x.z,y.z,z.z,o[2]))
    r=max((('YZ_Plane',abs(z.x)),('XZ_Plane',abs(z.y)),('XY_Plane',abs(z.z))),key=lambda q:q[1])[0]; return (r,None,p)

# ---- 2D shapes: each one knows how to draw itself with its constraints, and gives its face for boolean outlines
def _face(edges): return Part.Face(Part.Wire(Part.__sortEdges__(edges)))
class Forme:
    def __sub__(a,b): return Contour(a.face().cut(b.face()))
    def __and__(a,b): return Contour(a.face().common(b.face()))
    def __add__(a,b): return Contour(a.face().fuse(b.face()).removeSplitter())
class rond(Forme):
    def __init__(s,d,c=(0,0)): s.d,s.c=d,c
    def face(s): return _face([Part.Circle(V(float(s.c[0]),float(s.c[1]),0),V(0,0,1),float(s.d)/2).toShape()])
    def draw(s,k,like=None):
        i=k.geo(Part.Circle(V(float(s.c[0]),float(s.c[1]),0),V(0,0,1),float(s.d)/2)); k.at((i,3),s.c)
        k.add(C('Equal',like[0],i)) if like else k.dim('Diameter',(i,),s.d); return [i]
class poly(Forme):
    """polygon through the given points; r = corner radius, one value or one per point"""
    def __init__(s,pts,r=0): s.p=pts; s.r=list(r) if isinstance(r,(list,tuple)) else [r]*len(pts)
    def loop(s):
        P=[V(float(x),float(y),0) for x,y in s.p]; n=len(P); out=[]
        for i in range(n):
            r=float(s.r[i])
            if r<=0: out.append((P[i],P[i],None)); continue
            a=(P[i-1]-P[i]).normalize(); b=(P[(i+1)%n]-P[i]).normalize(); t=math.acos(max(-1,min(1,a.dot(b)))); d=r/math.tan(t/2); m=(a+b).normalize()
            c=P[i]+m*(r/math.sin(t/2)); out.append((P[i]+a*d,P[i]+b*d,(c,c-m*r)))
        return P,out
    def face(s):
        P,o=s.loop(); n=len(o); E=[]
        for i in range(n):
            a,b=o[i][1],o[(i+1)%n][0]
            if (a-b).Length>EPS: E.append(Part.LineSegment(a,b).toShape())
            if o[i][2]: E.append(Part.Arc(o[i][0],o[i][2][1],o[i][1]).toShape())
        return _face(E)
    def draw(s,k,like=None):
        P,o=s.loop(); n=len(o); L=[]; A={}
        for i in range(n): L.append(k.geo(Part.LineSegment(o[i][1],o[(i+1)%n][0])))
        for i in range(n):
            if o[i][2]:
                j=k.geo(Part.Arc(o[i][0],o[i][2][1],o[i][1])); st=1 if k.o.getPoint(j,1).distanceToPoint(o[i][0])<1e-6 else 2; A[i]=j
                k.add(C('Tangent',L[i-1],2,j,st)); k.add(C('Tangent',j,3-st,L[i],1))
            else: k.add(C('Coincident',L[i-1],2,L[i],1))
        ref=[]
        for i in range(n):
            d=P[(i+1)%n]-P[i]
            if abs(d.y)<EPS: k.add(C('Horizontal',L[i]))
            elif abs(d.x)<EPS: k.add(C('Vertical',L[i]))
        for i in range(n):
            if i in A: q=k.geo(Part.Point(P[i]),True); k.add(C('PointOnObject',q,1,L[i-1])); k.add(C('PointOnObject',q,1,L[i])); ref.append((q,1))
            else: ref.append((L[i],1))
        seen={}
        for i,j in A.items():
            r=round(float(s.r[i]),6)
            if r in seen: k.add(C('Equal',seen[r],j))
            else: k.dim('Radius',(j,),s.r[i]); seen[r]=j
        for i in range(n): k.at(ref[i],s.p[i])
        return L
class rect(Forme):
    def __init__(s,w,h,c=(0,0),r=0,turn=0): s.w,s.h,s.c,s.r,s.t=w,h,c,r,turn
    def pts(s):
        w,h,(x,y)=float(s.w)/2,float(s.h)/2,(float(s.c[0]),float(s.c[1])); t=math.radians(s.t)
        return [(x+a*math.cos(t)-b*math.sin(t),y+a*math.sin(t)+b*math.cos(t)) for a,b in((-w,-h),(w,-h),(w,h),(-w,h))]
    def face(s): return poly(s.pts(),float(s.r)).face()
    def draw(s,k,like=None):
        if s.t: return poly(s.pts(),s.r).draw(k)
        P,o=poly(s.pts(),float(s.r)).loop(); L=[k.geo(Part.LineSegment(o[i][1],o[(i+1)%4][0])) for i in range(4)]; A=[]
        for i in range(4):
            if o[i][2]:
                j=k.geo(Part.Arc(o[i][0],o[i][2][1],o[i][1])); st=1 if k.o.getPoint(j,1).distanceToPoint(o[i][0])<1e-6 else 2; A.append(j)
                k.add(C('Tangent',L[i-1],2,j,st)); k.add(C('Tangent',j,3-st,L[i],1))
            else: k.add(C('Coincident',L[i-1],2,L[i],1))
        for i in range(4): k.add(C('Horizontal' if i%2==0 else 'Vertical',L[i]))
        for j in A[1:]: k.add(C('Equal',A[0],j))
        x,y=float(s.c[0]),float(s.c[1])
        if abs(x)<EPS and abs(y)<EPS and not expr(s.c[0]) and not expr(s.c[1]): k.add(C('Symmetric',L[0],1,L[2],1,-1,1))
        else: q=k.geo(Part.Point(V(x,y,0)),True); k.add(C('Symmetric',L[0],1,L[2],1,q,1)); k.at((q,1),s.c)
        if like: k.add(C('Equal',like[0],L[0])); k.add(C('Equal',like[1],L[1])); (k.add(C('Equal',like[2],A[0])) if A else 0)
        else:
            k.dim('DistanceX',(L[3],1,L[1],1),s.w); k.dim('DistanceY',(L[0],1,L[2],1),s.h)
            if A: k.dim('Radius',(A[0],),s.r)
        return L[:2]+A[:1]
class fente(Forme):
    """slot between two centres"""
    def __init__(s,a,b,w): s.a,s.b,s.w=a,b,w
    def pts(s):
        a,b=(V(float(p[0]),float(p[1]),0) for p in(s.a,s.b)); u=(b-a).normalize(); n=V(-u.y,u.x,0)*(float(s.w)/2); return a,b,u*(float(s.w)/2),n
    def curves(s): a,b,u,n=s.pts(); return [Part.LineSegment(a-n,b-n),Part.Arc(b-n,b+u,b+n),Part.LineSegment(b+n,a+n),Part.Arc(a+n,a-u,a-n)]
    def face(s): return _face([c.toShape() for c in s.curves()])
    def draw(s,k,like=None):
        c=s.curves(); I=[k.geo(x) for x in c]
        def end(i,p): return 1 if k.o.getPoint(I[i],1).distanceToPoint(p)<1e-6 else 2
        for i in range(4): p=c[i].EndPoint if i%2==0 else c[(i+1)%4].StartPoint; k.add(C('Tangent',I[i],end(i,p),I[(i+1)%4],end((i+1)%4,p)))
        k.add(C('Equal',I[1],I[3])); k.dim('Radius',(I[1],),s.w/2 if expr(s.w) else float(s.w)/2); k.at((I[3],3),s.a); k.at((I[1],3),s.b); return I
class Contour(Forme):
    """outline that comes from several shapes added or subtracted"""
    def __init__(s,f): s.f=f if f.ShapeType=='Face' else f
    def face(s): return s.f
    def draw(s,k,like=None):
        for w in [w for f in s.f.Faces for w in f.Wires]:
            E=w.OrderedEdges; I=[]; n=len(E)
            for e in E:
                c=e.Curve; a,b=(e.valueAt(t) for t in(e.FirstParameter,e.LastParameter)); m=e.valueAt((e.FirstParameter+e.LastParameter)/2)
                if c.TypeId=='Part::GeomLine': I.append(k.geo(Part.LineSegment(a,b)))
                elif e.isClosed(): I.append(k.geo(Part.Circle(c.Center,V(0,0,1),c.Radius)))
                else: I.append(k.geo(Part.Arc(a,m,b)))
            if n==1: g=k.o.Geometry[I[0]]; k.at((I[0],3),(g.Center.x,g.Center.y)); k.dim('Diameter',(I[0],),2*g.Radius); continue
            P=lambda i,j:k.o.getPoint(I[i],j)
            line=lambda i:type(k.o.Geometry[I[i]]).__name__=='LineSegment'
            def tan(i,p):
                g=k.o.Geometry[I[i]]
                if line(i): return (g.EndPoint-g.StartPoint).normalize()
                r=p-g.Center; return V(-r.y,r.x,0).normalize()
            for i in range(n):
                j=(i+1)%n; a,b=min(((x,y) for x in(1,2) for y in(1,2)),key=lambda q:P(i,q[0]).distanceToPoint(P(j,q[1]))); p=P(i,a)
                k.add(C('Tangent' if abs(abs(tan(i,p).dot(tan(j,p)))-1)<1e-9 and not(line(i) and line(j)) else 'Coincident',I[i],a,I[j],b))
            for i in range(n):
                if line(i):
                    g=k.o.Geometry[I[i]]; d=g.EndPoint-g.StartPoint
                    if abs(d.y)<EPS: k.add(C('Horizontal',I[i]))
                    elif abs(d.x)<EPS: k.add(C('Vertical',I[i]))
            seen={}
            for i in range(n):
                if not line(i):
                    r=round(k.o.Geometry[I[i]].Radius,6)
                    if r in seen: k.add(C('Equal',seen[r],I[i]))
                    else: k.dim('Radius',(I[i],),r); seen[r]=I[i]
            cand=[]
            for i in range(n):
                for q in((1,2) if line(i) else(3,1,2)):
                    p=P(i,q)
                    for ax,v in(('x',p.x),('y',p.y)):
                        t=f'{abs(v):.6f}'.rstrip('0'); cand.append((len(t)-t.index('.'),q!=3,i,(I[i],q),ax,v))
            for c in sorted(cand,key=lambda c:c[:3]):
                if k.free()==k.base: break
                k.axis(c[3],c[4],round(c[5],6))
        return []
def rep(shape,at):
    """the same shape at several places: the first one is dimensioned, the others are equal to it"""
    out=[]
    for x,y in at:
        if isinstance(shape,rond): out.append(rond(shape.d,(shape.c[0]+x if x else shape.c[0],shape.c[1]+y if y else shape.c[1])))
        else: out.append(rect(shape.w,shape.h,(shape.c[0]+x if x else shape.c[0],shape.c[1]+y if y else shape.c[1]),shape.r))
    for o in out[1:]: o.like=out[0]
    return out

def arrondi(forme,r):
    """the same outline with all its corners rounded"""
    f=forme.face(); f=f.Faces[0]; b=f.extrude(V(0,0,1)); E=[e for e in b.Edges if e.Curve.TypeId=='Part::GeomLine' and abs(e.Curve.Direction.z)>.999]; q=b.makeFillet(float(r),E)
    return Contour(next(x for x in q.Faces if type(x.Surface).__name__=='Plane' and abs(x.CenterOfMass.z)<1e-7))
def decale(forme,d): return Contour(forme.face().Faces[0].makeOffset2D(float(d)))

class Esquisse:
    def __init__(k,P,label,plane,shapes,why=''):
        role,off,pl=plane; o=P.body.newObject('Sketcher::SketchObject','Sketch'); k.o=o; o.Label=label; o.Label2=why; k.n=0; k.base=0; k.pending=0
        o.AttachmentSupport=[(next(f for f in P.body.Origin.OriginFeatures if f.Role==role),'')]; o.MapMode='FlatFace'; P.doc.recompute([o])
        q=o.Placement.inverse()*pl; o.AttachmentOffset=App.Placement(V(*(round(x,9) for x in q.Base)),q.Rotation)
        if expr(off): o.setExpression('AttachmentOffset.Base.z',expr(off))
        P.doc.recompute([o]); done={}
        for s in shapes:
            k.base=0; like=getattr(s,'like',None); r=s.draw(k,done.get(id(like)))
            done[id(s)]=r
        k.o.solve(); P.report(label,k)
    def geo(k,g,constr=False): return k.o.addGeometry(g,constr)
    def free(k): k.o.solve(); return k.o.DoF
    def add(k,c,e=None):
        o=k.o
        try: i=o.addConstraint(c)
        except Exception: return False
        r=o.solve()
        if r==0 and not o.RedundantConstraints and not o.ConflictingConstraints:
            if e: o.setExpression(f'Constraints[{i}]',e)
            return True
        o.delConstraint(i); o.solve(); return False
    def dim(k,t,a,v): return k.add(C(t,*a,float(v)),expr(v))
    def axis(k,ref,ax,v):
        if abs(float(v))<EPS and not expr(v): return k.add(C('PointOnObject',*ref,-2 if ax=='x' else -1))
        t='DistanceX' if ax=='x' else 'DistanceY'
        return k.dim(t,(-1,1,*ref),v) if v>0 else k.dim(t,(*ref,-1,1),-v)
    def at(k,ref,c):
        if abs(float(c[0]))<EPS and abs(float(c[1]))<EPS and not expr(c[0]) and not expr(c[1]): return k.add(C('Coincident',*ref,-1,1))
        k.axis(ref,'x',c[0]); k.axis(ref,'y',c[1])

# ---- choice of faces and edges
def plan(ax,val,tol=1e-4):
    def f(q):
        if type(q.Surface).__name__!='Plane': return False
        n=q.Surface.Axis; b=q.optimalBoundingBox(False,False); lo,hi={'x':(b.XMin,b.XMax),'y':(b.YMin,b.YMax),'z':(b.ZMin,b.ZMax)}[ax]
        return abs(abs({'x':n.x,'y':n.y,'z':n.z}[ax])-1)<1e-6 and abs(lo-float(val))<tol and abs(hi-float(val))<tol
    return f
def cyl(r,c=None,ax='z',tol=1e-3):
    def f(q):
        s=q.Surface
        if type(s).__name__!='Cylinder' or abs(s.Radius-float(r))>tol or abs(abs({'x':s.Axis.x,'y':s.Axis.y,'z':s.Axis.z}[ax])-1)>1e-6: return False
        if c is None: return True
        p={'z':(s.Center.x,s.Center.y),'y':(s.Center.x,s.Center.z),'x':(s.Center.y,s.Center.z)}[ax]; return math.hypot(p[0]-c[0],p[1]-c[1])<tol
    return f
def mur(q):
    """vertical wall"""
    b=q.ParameterRange; return abs(q.normalAt((b[0]+b[1])/2,(b[2]+b[3])/2).z)<1e-6
def tout(q): return True
def entre(fa,fb,where=lambda m:True):
    def f(sh):
        out=[]
        for n,e in enumerate(sh.Edges,1):
            F=sh.ancestorsOfType(e,Part.Face)
            if len(F)==2 and ((fa(F[0]) and fb(F[1])) or (fa(F[1]) and fb(F[0]))) and where(e.valueAt((e.FirstParameter+e.LastParameter)/2)): out.append(f'Edge{n}')
        return out
    return f
def pres(*pts,tol=1e-3):
    """edges that pass through the given points"""
    def f(sh):
        out=[]
        for p in pts:
            v=Part.Vertex(V(*p)); d=[(e.distToShape(v)[0],n) for n,e in enumerate(sh.Edges,1)]; m=min(d)
            if m[0]<tol: out.append(f'Edge{m[1]}')
            else: print('   ! no edge at',p,'plus proche',m)
        return out
    return f
def union(*s): return lambda sh:list(dict.fromkeys(n for q in s for n in q(sh)))

class Piece:
    def __init__(p,code,ref='',plus=''):
        c=code; p.step,p.kit=codes.publie(c,plus),codes.dossier(c); p.name=codes.label(c)
        p.doc=App.newDocument('Piece'); p.doc.Label=p.name; p.n=0; p.log=[]; p.bad=[]; p.feats={}
        p.var=p.doc.addObject('App::VarSet','Dimensions'); p.var.Label='Dimensions'; p.body=p.doc.addObject('PartDesign::Body','Body'); p.body.Label=p.name; p.body.Label2=ref; p.out=RACINE+codes.fichier(c)+'.FCStd'
    def cote(p,n,v,desc): p.var.addProperty('App::PropertyLength',n,'Main dimensions',desc); setattr(p.var,n,float(v)); return D(v,'Dimensions.'+n)
    def report(p,label,k):
        if k.o.DoF or k.o.solve(): p.bad.append(f'{label}: DoF {k.o.DoF}, solve {k.o.solve()}')
    def _shapes(p,s): return [x for y in (s if isinstance(s,(list,tuple)) else [s]) for x in (y if isinstance(y,(list,tuple)) else [y])]
    def esquisse(p,label,plane,shapes,why=''): return Esquisse(p,label,plane,p._shapes(shapes),why)
    def _check(p,f,before=None):
        p.doc.recompute(); sh=p.body.Shape
        if 'Invalid' in f.State or 'Error' in f.State or sh.isNull() or not sh.isValid() or (len(sh.Solids)!=1 and not getattr(p.body,'AllowCompound',False)): p.bad.append(f'{f.Label}: {f.State} {f.getStatusString()} solides {0 if sh.isNull() else len(sh.Solids)}')
        if before is not None and abs(sh.Volume-before)<1e-6: p.bad.append(f'{f.Label}: no effect')
        p.feats[f.Label]=f; return f
    def _vol(p): return p.body.Shape.Volume if p.body.Tip and not p.body.Shape.isNull() else 0
    def _solid(p,t,name,label,plane,shapes,why,num=True):
        v=p._vol(); p.n+=1; k=p.esquisse(f'Sketch {p.n} - {label}',plane,shapes,why); f=p.body.newObject('PartDesign::'+t,name); f.Label=f'{"Pad" if t=="Pad" else "Pocket" if t=="Pocket" else "Revolution"} {p.n} - {label}'; f.Label2=why; f.Profile=k.o; return f,k,v
    def pad(p,label,plane,shapes,h,down=False,both=False,why=''):
        """material on the side of the normal of the plane; down = the other side; both = half on each side"""
        f,k,v=p._solid('Pad','Pad',label,plane,shapes,why); f.Length=float(h); f.Reversed=down
        if both: f.SideType='Symmetric'
        if expr(h): f.setExpression('Length',expr(h))
        return p._check(f,v)
    def cut(p,label,plane,shapes,h=None,both=False,up=False,why=''):
        """removal behind the plane (against its normal); without depth: through everything, on both sides"""
        f,k,v=p._solid('Pocket','Enlevement',label,plane,shapes,why); f.Reversed=up
        if h is None: f.Type='ThroughAll'; f.SideType='Symmetric'
        else:
            f.Length=float(h)
            if both: f.SideType='Symmetric'
            if expr(h): f.setExpression('Length',expr(h))
        return p._check(f,v)
    def tour(p,label,plane,shapes,axe='V_Axis',cut=False,why=''):
        f,k,v=p._solid('Groove' if cut else 'Revolution','Revolution',label,plane,shapes,why); f.ReferenceAxis=(k.o,[axe]); f.Angle=360; return p._check(f,v)
    def trous(p,label,plane,pts,d=None,filet=None,h=None,tete=None,fraise=None,lamage=None,prof_lamage=None,fond='Flat',why='',up=False,filet_h=None,avant=None):
        """holes: d or thread, depth h (None = through), countersink diameter or counterbore diameter and depth"""
        v=p._vol(); p.n+=1; name=filet or f'Ø{float(d):g}'; k=p.esquisse(f'Sketch {p.n} - {label}',plane,rep(rond(d or avant or 3),pts),why)
        f=p.body.newObject('PartDesign::Hole','Percage'); f.Label=f'{"Threads" if filet else "Holes"} {p.n} {name} - {label}'; f.Label2=why; f.Profile=k.o
        if filet:
            f.ThreadType='ISOMetricProfile'; S=f.getEnumerationsOfProperty('ThreadSize'); f.Threaded=True; f.ThreadSize=next(s for s in S if s==filet or s.startswith(filet+'x')); p.doc.recompute()
            p.log.append(f'{f.Label}: pilot hole {f.Diameter.Value}')
        else: f.ThreadType='None'; f.Diameter=float(d); (f.setExpression('Diameter',expr(d)) if expr(d) else None)
        f.DepthType='ThroughAll' if h is None else 'Dimension'
        if h is not None: f.Depth=float(h); (f.setExpression('Depth',expr(h)) if expr(h) else None)
        if filet and filet_h: f.ThreadDepthType='Dimension'; f.ThreadDepth=float(filet_h)
        f.DrillPoint=fond; f.Reversed=up
        if fraise: f.HoleCutType='Countersink'; f.HoleCutCustomValues=True; f.HoleCutDiameter=float(fraise); f.HoleCutCountersinkAngle=90
        if lamage:
            f.HoleCutType='Counterbore'; f.HoleCutCustomValues=True; f.HoleCutDiameter=float(lamage); f.HoleCutDepth=float(prof_lamage)
            if expr(prof_lamage): f.setExpression('HoleCutDepth',expr(prof_lamage))
        return p._check(f,v)
    def _dress(p,t,label,sel,size,n,why):
        v=p._vol(); names=sel(p.body.Tip.Shape); base=p.body.Tip
        if n and len(names)!=n: p.bad.append(f'{label}: {len(names)} edges instead of {n}')
        f=p.body.newObject('PartDesign::'+t,'Conge' if t=='Fillet' else 'Chamfer'); f.Label=label; f.Label2=why; f.Base=(base,names); setattr(f,'Radius' if t=='Fillet' else 'Size',float(size))
        return p._check(f,v)
    def conge(p,label,sel,r,n=None,why=''): return p._dress('Fillet',f'Fillet R{float(r):g} - {label}',sel,r,n,why)
    def chanfrein(p,label,sel,c,n=None,why=''): return p._dress('Chamfer',f'Chamfer {float(c):g} - {label}',sel,c,n,why)
    def coque(p,label,faces,t,why=''):
        """hollows the part: walls of t inside the outer faces, open on the flat faces chosen by the functions of faces"""
        v=p._vol(); base=p.body.Tip; names=[f'Face{i}' for i,q in enumerate(base.Shape.Faces,1) if any(g(q) for g in faces)]
        if len(names)!=len(faces): p.bad.append(f'{label}: {len(names)} faces instead of {len(faces)}')
        f=p.body.newObject('PartDesign::Thickness','Coque'); f.Label=f'Shell {float(t):g} - {label}'; f.Label2=why; f.Base=(base,names); f.Value=float(t); f.Reversed=True; f.Mode='Skin'; f.Join='Intersection'
        if expr(t): f.setExpression('Value',expr(t))
        return p._check(f,v)
    def avant_gravure(p,place=None):
        """compare before the engravings: what is too much must be the letters only"""
        if not os.environ.get('RAPIDE'): p.compare(p.step,'before engraving',place)
        p.grave=True
    def repete(p,label,feats,axe,longueur,nb,why=''):
        v=p._vol(); f=p.body.newObject('PartDesign::LinearPattern','Repetition'); f.Label=label; f.Label2=why; f.Originals=feats; f.Direction=(next(x for x in p.body.Origin.OriginFeatures if x.Role==axe),['']); f.Length=float(longueur); f.Occurrences=nb; p.body.Tip=f; return p._check(f,v)
    def polaire(p,label,feat,nb,why=''):
        """repeats a feature round the origin of its own sketch"""
        v=p._vol(); f=p.body.newObject('PartDesign::PolarPattern','Repetition'); f.Label=label; f.Label2=why; f.Originals=[feat]; f.Axis=(feat.Profile[0],['N_Axis']); f.Angle=360; f.Occurrences=nb; p.body.Tip=f; return p._check(f,v)
    def texte(p,label,plane,lignes,h,police=GRAS,why='',up=False,pad=False):
        """engraving: real sketch text, it can be edited. lignes = (text, height, (x,y) of the middle of the base line)"""
        v=p._vol(); p.n+=1; o=Esquisse(p,f'Sketch {p.n} - {label}',plane,[],why or 'Editable text: double-click on the sketch, then on the text').o
        for t,H,(x,y) in lignes:
            i=o.addGeometry(Part.LineSegment(V(x,y,0),V(x,y+H,0)),True); g0=o.GeometryCount; c=o.addConstraint(C('Text',[i,0],t,police,True)); o.setTextAndFont(c,t,police,True,False); o.solve()
            X=[q for g in o.Geometry[g0:] if not isinstance(g,Part.Point) for q in(lambda b:(b.XMin,b.XMax))(g.toShape().BoundBox)]; w=(max(X)+min(X))/2-x
            for con in(C('Vertical',i),C('DistanceY',i,1,i,2,float(H))): o.addConstraint(con)
            for ax,val in(('X',x-w),('Y',y)): o.addConstraint(C('PointOnObject',i,1,-2 if ax=='X' else -1) if abs(val)<EPS else (C('Distance'+ax,-1,1,i,1,val) if val>0 else C('Distance'+ax,i,1,-1,1,-val)))
            r=o.solve(); p.bad+= [f'texte {t}: solve {r}'] if r else []
        f=p.body.newObject('PartDesign::'+('Pad' if pad else 'Pocket'),'Gravure'); f.Label=f'{"Pad" if pad else "Engraving"} {p.n} - {label}'; f.Label2=why; f.Profile=o; f.Length=float(h); f.Reversed=up or pad
        return p._check(f,v)
    def gravure_ronde(p,label,r,h,groupes,why=''):
        """letters that follow a cylinder: a second body (the tool) holds the letters, cut to the radius of the bottom, then it is removed from the part"""
        v=p._vol(); main=p.body; t=p.doc.addObject('PartDesign::Body','Outil'); t.Label='Engraving tool (letters along the outline)'; t.Label2='Helper body: its letters, with a rounded bottom, are removed from the part by the "Engraving" feature'; t.AllowCompound=True; p.body=t; z=[]
        for nom,a,H,T in groupes:
            u=(math.cos(math.radians(a)),math.sin(math.radians(a)),0); n0=p.n; p.texte(nom,PL((u[0]*(r+1),u[1]*(r+1),H),u,(-u[1],u[0],0)),T,3,pad=True); z.append(H)
        p.cut(f'bottom of the letters, Ø{2*(r-h):g}',XY(0),rond(2*(r-h))); p.body=main; b=main.newObject('PartDesign::Boolean','Gravure'); p.n+=1; b.Label=f'Engraving {p.n} - {label}'; b.Label2=why; b.Type='Cut'; b.addObjects([t]); main.Tip=b; t.Visibility=False; return p._check(b,v)
    def miroir(p,label,feats,plan): m=p.body.newObject('PartDesign::Mirrored','Symetrie'); m.Label=label; m.Originals=feats; m.MirrorPlane=(next(x for x in p.body.Origin.OriginFeatures if x.Role==plan),['']); p.body.Tip=m; return p._check(m)
    def compare(p,step,quand,place=None):
        try:
            sh=p.body.Shape; r=Part.Shape(); r.read(step if step.startswith('/') else STEPS+step); r=r.Solids[0].copy() if len(r.Solids)==1 else r
            if place: r.transformShape(place.toMatrix(),True)
            ex,ma=sh.cut(r),r.cut(sh); a,b=sh.optimalBoundingBox(False,False),r.optimalBoundingBox(False,False); gap=max(abs(getattr(a,q)-getattr(b,q)) for q in('XMin','XMax','YMin','YMax','ZMin','ZMax'))
            if ex.Volume>.5*sh.Volume or ma.Volume>.5*r.Volume or ex.Volume<-1e-3: co=max(sh.common(r,t).Volume for t in(1e-5,1e-3)); ex,ma=(type('E',(),{'Volume':v-co,'Solids':[]})() for v in(sh.Volume,r.Volume))
            msg=f'vol {sh.Volume:.3f} / {r.Volume:.3f}  excess {ex.Volume:.4f}  manque {ma.Volume:.4f}  encombrement {gap:.5f}  faces {len(sh.Faces)}/{len(r.Faces)}'
            if os.environ.get('DIAG'):
                for n,q in(('EXCES',ex),('MANQUE',ma)):
                    for s in sorted(q.Solids,key=lambda s:-s.Volume)[:int(os.environ['DIAG'])]: B=s.BoundBox; print(f'    {n} {s.Volume:.4f} x {B.XMin:.2f}..{B.XMax:.2f} y {B.YMin:.2f}..{B.YMax:.2f} z {B.ZMin:.2f}..{B.ZMax:.2f}')
        except Exception as e: msg=f'comparison not possible: {e}'
        if quand: print(f'    {p.name} {quand}: {msg}')
        return msg
    def fin(p,place=None,save=True,sans=()):
        """clean the tree, compare with the published STEP file, save"""
        for o in p.doc.Objects:
            if o.TypeId.startswith(('Sketcher','PartDesign')) and o not in(p.body,p.body.Tip) or o.TypeId=='App::Origin': o.Visibility=False
        p.doc.recompute(); p.body.Visibility=True
        msg=p.compare(p.step,'',place) if not getattr(p,'grave',False) else f'engravings added after the comparison, volume {p.body.Shape.Volume:.2f}'
        print(f'{"OK " if not p.bad else "A VOIR"} {p.name} | {len([o for o in p.doc.Objects if o.TypeId.startswith("PartDesign") ])-1} features | {msg}',flush=True)
        for b in p.bad: print('    !',b)
        if os.environ.get('LOGS'): print('   ',p.log)
        if save: os.makedirs(os.path.dirname(p.out),exist_ok=True); p.doc.saveAs(p.out)
        return p
# ---- helpers of polar_base.py and of sealed_body*.py
bte=lambda a,b,c,d,r=0:rect(round(b-a,6),round(d-c,6),(round((a+b)/2,6),round((c+d)/2,6)),r)      # rectangle given by its four sides
def droites(ax,*xy):
    """straight edges parallel to an axis, through the given points of the plane across it"""
    def f(sh):
        out=[]
        for i,e in enumerate(sh.Edges,1):
            if e.Curve.TypeId=='Part::GeomLine' and abs(abs(getattr(e.Curve.Direction,ax))-1)<1e-6:
                c=e.CenterOfMass; q=tuple(getattr(c,a) for a in 'xyz' if a!=ax)
                if any(math.dist(q,w)<2e-3 for w in xy): out.append(f'Edge{i}')
        return out
    return f
def contour(ax,val,where=lambda m:True):
    """edges that lie in the plane ax = val"""
    def f(sh):
        out=[]
        for i,e in enumerate(sh.Edges,1):
            if all(abs(getattr(q,ax)-float(val))<1e-4 for q in e.discretize(5)) and where(e.valueAt((e.FirstParameter+e.LastParameter)/2)): out.append(f'Edge{i}')
        return out
    return f
def entete(f,nom):
    """neutral header: no date, no name of a person or of a folder"""
    t=open(f,encoding='utf-8').read(); t=re.sub(r"FILE_NAME\(.*?\);",f"FILE_NAME('{nom}.step','2000-01-01T00:00:00',('Author'),(\n    'Open CASCADE'),'Open CASCADE STEP processor','Open CASCADE','Unknown');",t,count=1,flags=re.S); open(f,'w',encoding='utf-8').write(t)

def lance(parts):
    """run the functions of the list; PIECE=<part of the name> limits the list"""
    if os.environ.get('KIT_DONE'): return
    os.environ['KIT_DONE']='1'; sys.stdout.reconfigure(encoding='utf-8')
    for f in parts:
        if os.environ.get('PIECE') and os.environ['PIECE'] not in f.__name__: continue
        try: f()
        except Exception: print('ECHEC',f.__name__); traceback.print_exc(file=sys.stdout)
    sys.stdout.flush(); os._exit(0)
