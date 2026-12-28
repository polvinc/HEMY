"""How a picture is described: which sub-assemblies, seen from where, what is see-through, and how the parts come apart. No FreeCAD here.
A step of an exploded view = (direction, what, options): the parts of `what` move together along the direction, just far enough to be clear of the parts
already placed. `what` = regular expression on "sub-assembly/label". Options: where = test on the box (x0,y0,z0,x1,y1,z1), gap = mm, extra = more distance,
by = exact distance, like = start from the place where this other part went."""
import json, math, os, re, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(os.path.dirname(HERE)))
BOXES=json.load(open(HERE+'/boxes.json')); ISO=(1,1.1,-.7)          # direction in which we look
LOOSE='^(?!.*([Cc]able (tube|tie)|plug)).*[Cc]able|^PW .*[Ww]ires'   # cables and wires: their boxes are too large
def quantity(p): q=re.search(r'\(×(\d+)\)',p['label']); return int(q[1]) if q else len(p['M'])
def mul(a,b): return b if a is None else [[sum(a[i][k]*b[k][j] for k in range(3))+(a[i][3] if j==3 else 0) for j in range(4)] for i in range(3)]
def move_box(M,b):
    """box moved by a matrix (only its corners)"""
    if M is None: return b
    P=[(b[i],b[j],b[k]) for i in(0,3) for j in(1,4) for k in(2,5)]; Q=[[sum(M[r][c]*p[c] for c in range(3))+M[r][3] for r in range(3)] for p in P]
    return [min(q[r] for q in Q) for r in range(3)]+[max(q[r] for q in Q) for r in range(3)]
def shape_to_draw(App,Part,shape,i):
    """the brake has holes that touch the edge of a plate: FreeCAD draws a square instead of this face. 0.005 mm less and it is right"""
    if not i.get('repair'): return shape
    L=[]
    for s in shape.Solids:
        if not s.isValid(): b=s.BoundBox; s=s.copy(); s.fixTolerance(1e-3); s=s.common(Part.makeBox(b.XLength+4,b.YLength+4,b.ZLength+1-.005,App.Vector(b.XMin-2,b.YMin-2,b.ZMin-1))).Solids[0]
        L.append(s)
    return Part.Compound(L)
def simple(App,Part,p):
    """a simple solid that is not a part of the model: cube (x0,y0,z0,x1,y1,z1), cut = the same with a slope on both sides (dovetail bar), cylinder (start, axis, radius, length)"""
    V=App.Vector
    if 'cube' in p: a=p['cube']; s=Part.makeBox(a[3]-a[0],a[4]-a[1],a[5]-a[2],V(*a[:3]))
    elif 'cut' in p: (x0,y0,z0,x1,y1,z1),t=p['cut']; s=Part.Face(Part.makePolygon([V(x0,y0,z0),V(x0,y1,z0),V(x1,y1-t,z0),V(x1,y0+t,z0),V(x0,y0,z0)])).extrude(V(0,0,z1-z0))
    else: b,z,r,l=p['cylinder']; s=Part.makeCylinder(r,l,V(*b),V(*z)); s=s.makeChamfer(min(3,r/8),[e for e in s.Edges if len(e.Vertexes)==1])
    s.transformShape(App.Matrix(*[c for q in p['M'] for c in q],0,0,0,1)); b=s.BoundBox; return dict(sub=p['sub'],name=p['sub']+'/'+p['label'],label=p['label'],box=(b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax),shift=[0,0,0],ghost=False,solid=s)
def build(sc):
    """all the parts of a scene with their final places"""
    I=[]
    def add(k,M):
        for p in BOXES[k]['parts']:
            if 'without' in sc and re.search(sc['without'],k+'/'+p['label']): continue
            for n,(m,b) in enumerate(zip(p['M'],p['boxes'])):
                I.append(dict(sub=k,name=k+'/'+p['label'],label=p['label'],key=p['key'],n=n,M=mul(M,m),box=move_box(M,b),shift=[0,0,0],placed=False,ghost=False,qty=quantity(p),file=p['file'],object=p['object'],repair=p['object']=='frein'))
        for a,m in BOXES[k]['sub']: add(a,mul(M,m))
    for s in sc['subs']: k,M=s if isinstance(s,(tuple,list)) else (s,None); add(k,M)
    for what,M in sc.get('turned',[]):      # a lid drawn open: (what, matrix in the axes of the mount)
        for i in I:
            if re.search(what,i['name']): i['M']=mul(M,i['M']); i['box']=move_box(M,i['box'])
    for i in I: i['ghost']=bool(sc.get('ghost') and re.search(sc['ghost'],i['name'])); i['placed']=bool(re.search(sc.get('fixed','$^'),i['name']))
    now=lambda i:[i['box'][r]+i['shift'][r%3] for r in range(6)]
    for step in sc.get('explode',[]):
        d,what,o=(*step,{})[:3]; n=math.sqrt(sum(c*c for c in d)); d=[c/n for c in d]; gap=o.get('gap',sc.get('gap',8)); a=max(range(3),key=lambda r:abs(d[r])); sign=1 if d[a]>0 else -1; other=[r for r in range(3) if r!=a]
        G=[i for i in I if not i['placed'] and re.search(what,i['name']) and (o.get('where') is None or o['where'](i['box']))]
        if not G: raise SystemExit(f'nothing for {what}')
        if o.get('like'):
            z=next(i for i in I if re.search(o['like'],i['name']) and i['placed'])['shift']
            for i in G: i['shift']=list(z)
        q=0.
        for i in G:
            b=now(i)
            for j in I:
                if not j['placed']: continue
                c=now(j)
                if all(b[r]<c[r+3]-.3 and b[r+3]>c[r]+.3 for r in other): q=max(q,(c[a+3]-b[a]+gap) if sign>0 else (b[a+3]-c[a]+gap))
        q=o.get('by',q+o.get('extra',0))
        for i in G: i['shift']=[u+q*c for u,c in zip(i['shift'],d)]; i['placed']=True
    if sc.get('explode'):
        for i in I:
            if not i['placed']: raise SystemExit(f'no rule for {i["name"]}')
    return I
def parts(sc):
    """the parts of a scene that are not see-through; k = number of the part in the map of zones.py"""
    return [dict(i,k=k) for k,i in enumerate(build(sc)) if not i['ghost']]
