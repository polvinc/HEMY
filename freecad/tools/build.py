"""Neutral JSON (extract.py) -> native FreeCAD part: constrained sketches, pads, pockets, holes, chamfers, fillets.
After each feature the area and the face count are compared with those of Onshape at the same point of the history."""
import itertools, json, math, os, re
import FreeCAD as App, Part, Sketcher
V=App.Vector; EPS=1e-5; C=Sketcher.Constraint
GEOM=['COINCIDENT','CONCENTRIC','HORIZONTAL','VERTICAL','PERPENDICULAR','PARALLEL','TANGENT','EQUAL','MIDPOINT','SYMMETRIC']
DIMS=['DIAMETER','RADIUS','LENGTH','DISTANCE','ANGLE']
def fc_expr(e): return re.sub(r'(?<=[\d)])\s*\*?\s*(mm|deg)\b',r' * 1 \1',e)          # '(22-5) mm' -> '(22-5) * 1 mm'
def near(p,q,t=EPS): return abs(p[0]-q[0])<t and abs(p[1]-q[1])<t
def off_line(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; return abs((p[0]-a[0])*dy-(p[1]-a[1])*dx)/math.hypot(dx,dy)

class SketchBuilder:
    def __init__(s,body,data,label,prev,report,keep=None,solid=None,to_root=(),matrix=None,note=None,texts=None):
        s.body,s.d,s.prev,s.fixed_to_root=body,data,prev,to_root
        s.solid=body.Tip if body.Tip and hasattr(body.Tip,'Shape') and not body.Tip.Shape.isNull() else None
        s.o=o=body.newObject('Sketcher::SketchObject','Esquisse'); o.Label=label; o.Label2=note or 'Onshape: '+data['name']
        s.report={'name':label,'dropped':[],'ref_dims':[],'failed':[],'pinned':[]}; report.append(s.report)
        s.m=m=matrix or data['matrix']; s.pl=App.Placement(App.Matrix(*m)); s.inv=s.pl.inverse(); s.n=V(m[2],m[6],m[10])
        role=max(('YZ_Plane','XZ_Plane','XY_Plane'),key=lambda r:abs({'YZ_Plane':s.n.x,'XZ_Plane':s.n.y,'XY_Plane':s.n.z}[r]))
        o.AttachmentSupport=[(next(f for f in body.Origin.OriginFeatures if f.Role==role),'')]; o.MapMode='FlatFace'; o.Document.recompute([o])
        o.AttachmentOffset=o.Placement.inverse()*s.pl; o.Document.recompute([o])
        q=o.AttachmentOffset; o.AttachmentOffset=App.Placement(V(*(round(x,9) for x in q.Base)),q.Rotation)
        s.g={}; s.p={}; s.alias={}; s.ext={}; s.seen={}; s.start={}; s.pole={}
        geo=[g for g in data['geo'] if keep is None or keep(g)]
        for g in geo:
            gid=g['id']
            if g.get('empty'): s.alias[gid]=g; continue          # empty arc left by a split: only its points matter
            if g['t']=='text': continue
            c=bool(g['constr']) if not solid else not solid(g)
            if g['t']=='line': i=o.addGeometry(Part.LineSegment(V(*g['a']),V(*g['b'])),c); s.p[g['sid']]=(i,1); s.p[g['eid']]=(i,2)
            elif g['t']=='point': i=o.addGeometry(Part.Point(V(*g['p'])),True); s.p[gid]=(i,1)
            elif g['t']=='conic':                                # rational Bezier of degree 2 = the exact conic
                w=g['rho']/(1-g['rho']); b=Part.BSplineCurve(); b.buildFromPolesMultsKnots([V(*g['a']),V(*g['k']),V(*g['b'])],[3,3],[0.,1.],False,2,[1.,w,1.])
                i=o.addGeometry(b,c); s.p[g['sid']]=(i,1); s.p[g['eid']]=(i,2); n=o.GeometryCount; o.exposeInternalGeometry(i)
                s.pole[gid]=[(k,3) for k in range(n,o.GeometryCount) if type(o.Geometry[k]).__name__=='Circle']
            else:
                k=Part.Circle(V(*g['c']),V(0,0,1),g['r'])
                if g['t']=='arc':
                    a,b=(g['a1'],g['a0']) if g['cw'] else (g['a0'],g['a1'])
                    while b<a: b+=2*math.pi
                    k=Part.ArcOfCircle(k,a,b)
                i=o.addGeometry(k,c); s.p[gid+'.center']=(i,3)
                if g['t']=='arc': s.p[g['sid']]=(i,2 if g['cw'] else 1); s.p[g['eid']]=(i,1 if g['cw'] else 2)
            s.g[gid]=i; s.start[i]=g
            if g['t']=='circle' and data.get('seam') and not c: q=o.Geometry[i]; q.AngleXU=math.radians(data['seam']); o.delGeometries([i]); i2=o.addGeometry(q,False); assert i2==i
        for t in texts or (): i=o.addGeometry(t,False); o.addConstraint(C('Block',i))
        for gid,g in s.alias.items():                            # points of an empty arc -> the points they coincide with
            for pid in (g.get('sid'),g.get('eid')):
                for c in data['cons']:
                    if pid and c['t']=='COINCIDENT' and pid in c['loc']:
                        other=[l for l in c['loc'] if l!=pid]
                        if other and other[0] in s.p: s.p[pid]=s.p[other[0]]
            q=s.p.get(g.get('sid')) or s.p.get(g.get('eid'))
            if q: s.p.setdefault(g['sid'],q); s.p.setdefault(g['eid'],q)
        for pid in to_root: s.p[pid]=(-1,1)
        s.constrain(bool(texts))
    # ---- helpers
    def pt(s,r): return s.o.getPoint(*r)
    def loc(s,q): v=s.inv.multVec(V(*q)); return (v.x,v.y)
    def where(s,l):
        if l in s.p: return ('pt',)+s.p[l]
        if l in s.g: return ('cv',s.g[l],0)
        return None
    def geom(s,i): return s.o.Geometry[i] if i>=0 else s.o.ExternalGeo[-i-1]
    def kind(s,i): return 'line' if i in(-1,-2) else {'LineSegment':'line','Circle':'circ','ArcOfCircle':'circ','Point':'point'}.get(type(s.geom(i)).__name__,'other')
    def add(s,con,tag,dim=None):
        """add one constraint; keep it only when it brings something"""
        o=s.o
        try: i=o.addConstraint(con)
        except Exception as e: s.report['failed'].append(f'{tag}: {e}'); return False
        r=o.solve()
        if r==0 and not o.RedundantConstraints and not o.ConflictingConstraints:
            if dim and re.search(r'\d\s*[-+/]\s*\d',dim): o.setExpression(f'Constraints[{i}]',fc_expr(dim))
            return True
        o.delConstraint(i); o.solve()
        (s.report['ref_dims'] if dim else s.report['dropped']).append(f'{tag} ({r})'); return False
    # ---- external references
    def target(s,e,at):
        k=e.get('kind')
        if e['id']=='IB': return ('pt',s.loc((0,0,0)))
        if k=='vertex': return ('pt',s.loc(e['a']))
        if k=='edge':
            a,b=s.loc(e['a']),s.loc(e['b'])
            if e.get('r'):
                if e.get('n') and abs(abs(V(*e['n']).dot(s.n))-1)>1e-6: return None if near(a,b) else ('line',a,b)
                return ('circ',s.loc(e['c']),e['r'])
            return ('pt',a) if near(a,b) else ('line',a,b)
        if k=='face' and e.get('n'):
            n=V(*e['n'])
            if e.get('r'): return ('circ',s.loc(e['o']),e['r']) if abs(abs(n.dot(s.n))-1)<1e-6 else None
            if abs(n.dot(s.n))>1e-6: return None
            o,d=V(*e['o']),n.cross(s.n); return ('line',s.loc(o),s.loc(o+d*10))
        if k is None and at is not None: return ('pt',(at.x,at.y))
        return None
    def bring(s,src,edge):
        """index of an outside edge in this sketch, added once"""
        if (src.Name,edge) not in s.seen:
            n=len(s.o.ExternalGeo)
            try: s.o.addExternal(src.Name,edge); s.seen[src.Name,edge]=-len(s.o.ExternalGeo) if len(s.o.ExternalGeo)>n else None
            except Exception:                                    # same line as one that is already there
                e=src.Shape.getElement(edge); s.seen[src.Name,edge]=None
                for k,g in enumerate(s.o.ExternalGeo):
                    if k>1 and type(g).__name__=='LineSegment' and e.Curve.TypeId=='Part::GeomLine':
                        a,b=(s.loc(v.Point) for v in(e.Vertexes[0],e.Vertexes[-1])); u,v=((g.StartPoint.x,g.StartPoint.y),(g.EndPoint.x,g.EndPoint.y))
                        if off_line(a,u,v)<1e-6 and off_line(b,u,v)<1e-6: s.seen[src.Name,edge]=-k-1
                    if k>1 and type(g).__name__ in('Circle','ArcOfCircle') and e.Curve.TypeId=='Part::GeomCircle' and near(s.loc(e.Curve.Center),(g.Center.x,g.Center.y)) and abs(g.Radius-e.Curve.Radius)<1e-6: s.seen[src.Name,edge]=-k-1
        return s.seen[src.Name,edge]
    def lookup(s,t):
        """matching line, circle or point: earlier parallel sketches first (stable names), then the solid"""
        key=str(t)
        if key in s.ext: return s.ext[key]
        if t[0]=='pt' and near(t[1],(0,0)): return ('pt',-1,1)
        if t[0]=='line':
            if off_line((0,0),*t[1:])<EPS and abs(t[1][1]-t[2][1])<EPS: return ('cv',-1,0)
            if off_line((0,0),*t[1:])<EPS and abs(t[1][0]-t[2][0])<EPS: return ('cv',-2,0)
        par=[k for k in reversed(s.prev) if abs(abs(k.n.dot(s.n))-1)<1e-9]
        for src in [k.o for k in par]+([s.solid] if s.solid else []):
            sh=src.Shape; flat=src is not s.solid; best=None
            for n,e in enumerate(sh.Edges,1):
                c=e.Curve
                if c.TypeId=='Part::GeomLine' and t[0]=='line':
                    a,b=(s.loc(v.Point) for v in(e.Vertexes[0],e.Vertexes[-1]))
                    if not near(a,b) and off_line(t[1],a,b)<1e-4 and off_line(t[2],a,b)<1e-4:
                        full=(near(a,t[1],1e-3) and near(b,t[2],1e-3)) or (near(b,t[1],1e-3) and near(a,t[2],1e-3))
                        if full or best is None: best=(f'Edge{n}','cv',0)
                        if full: break
                if c.TypeId=='Part::GeomCircle' and t[0] in('circ','pt') and abs(abs(c.Axis.dot(s.n))-1)<1e-6 and near(s.loc(c.Center),t[1],1e-4) and best is None: best=(f'Edge{n}','pt',3)
            if t[0]=='pt' and best is None:
                for n,v in enumerate(sh.Vertexes,1):
                    if near(s.loc(v.Point),t[1],1e-4): best=(f'Vertex{n}','pt',1); break
            if best:
                x=s.bring(src,best[0])
                if x is None: s.report['failed'].append(f'external {src.Label}.{best[0]}'); continue
                s.ext[key]=(best[1],x,best[2]); s.report.setdefault('refs',[]).append(('esquisse' if flat else 'solide')); return s.ext[key]
        return None
    # ---- constraints
    def constrain(s,has_text):
        cons=[c for c in s.d['cons'] if ('PATTERN' in c['t'] and any(l in s.g for l in c['loc'])) or (all(l in s.p or l in s.g or l in s.alias for l in c['loc']) and c['t'] not in('RHO','OFFSET') and not c['opt'].get('driven'))]
        ends={}                                                  # shared end points, for end-to-end tangency
        for c in cons:
            if c['t']=='COINCIDENT' and len(c['loc'])==2 and all(l in s.p and s.p[l][1] in(1,2) for l in c['loc']):
                a,b=s.p[c['loc'][0]],s.p[c['loc'][1]]; ends.setdefault(frozenset((a[0],b[0])),[]).append((a,b))
        order={t:i for i,t in enumerate(GEOM+DIMS+['CIRCULAR_PATTERN'])}; done=set()
        for c in cons:                                           # tangency at a common end point also gives the coincidence
            if c['t']!='TANGENT': continue
            if any(l in s.pole for l in c['loc']):               # conic: its middle pole lies on both tangents
                other=[l for l in c['loc'] if l not in s.pole]; pole=s.pole[[l for l in c['loc'] if l in s.pole][0]]
                mid=min(pole,key=lambda p:s.pt(p).distanceToPoint(V(*[g for g in s.d['geo'] if g['t']=='conic'][0]['k'])))
                if other: s.add(C('PointOnObject',mid[0],3,s.g[other[0]]),'TANGENT conic')
                c['done']=True; continue
            k=frozenset(s.g[l] for l in c['loc'] if l in s.g)
            for a,b in ends.get(k,[])[:1]:
                if (k not in done) and s.add(C('Tangent',a[0],a[1],b[0],b[1]),'TANGENT '+' '.join(c['loc'])): done.add(k); c['done']=True; ends[k].pop(0)
        for pole in s.pole.values():
            for a,b in zip(pole,pole[1:]): s.add(C('Equal',a[0],b[0]),'conic weights')
        def rank(c):
            n=sum(l in s.g for l in c['loc'])                    # curves among the operands
            if c['t']=='COINCIDENT' and len(c['loc'])==2 and n: return .5 if n==1 else order['SYMMETRIC']+.5
            return order.get(c['t'],99)
        for c in cons:                                           # tangent at the very end of a line or arc: one constraint for both facts
            if c['t']!='TANGENT' or c.get('done') or len(c['loc'])!=2: continue
            for k in cons:
                if k['t']!='COINCIDENT' or k.get('done') or len(k['loc'])!=2: continue
                pt=[l for l in k['loc'] if l in s.p and s.p[l][1] in(1,2)]; cv=[l for l in k['loc'] if l in s.g and l in c['loc']]
                if len(pt)==1 and len(cv)==1 and s.p[pt[0]][0]==s.g.get([l for l in c['loc'] if l!=cv[0]][0]):
                    if s.add(C('Tangent',s.p[pt[0]][0],s.p[pt[0]][1],s.g[cv[0]]),'TANGENT end '+' '.join(c['loc'])): c['done']=k['done']=True
                    break
        for c in sorted(cons,key=rank):                          # points first, then trimmed curves lying on each other, then dimensions
            if not c.get('done') and s.one(c): c['done']=True
        if s.o.DoF:                                              # second chance for what looked redundant too early
            n,m,f=(len(s.report[k]) for k in('dropped','ref_dims','failed'))
            for c in sorted(cons,key=rank):
                if not c.get('done') and s.o.DoF and s.one(c): c['done']=True
            for k,l in zip(('dropped','ref_dims','failed'),(n,m,f)): s.report[k]=s.report[k][:l]
        s.o.solve()
        if s.o.DoF and not has_text: s.pin()
        for pole in s.pole.values():
            if s.o.DoF: s.add(C('Weight',pole[0][0],1.0),'conic weight')
        for pole in s.pole.values():                             # middle pole of the conic
            mid=min(pole,key=lambda p:s.pt(p).distanceToPoint(V(*[g for g in s.d['geo'] if g['t']=='conic'][0]['k']))); q=s.pt(mid)
            for t,w in(('DistanceX',q.x),('DistanceY',q.y)):
                if s.o.DoF and s.add(C(t,-1,1,mid[0],3,w) if w>0 else C(t,mid[0],3,-1,1,-w),'pin pole'): s.report['pinned'].append(f'pole {t} {w:.4g}')
        s.o.solve(); worst=0
        for i,g in s.start.items():
            n=s.o.Geometry[i]
            if g['t']=='line': worst=max(worst,n.StartPoint.distanceToPoint(V(*g['a'])),n.EndPoint.distanceToPoint(V(*g['b'])))
            elif g['t'] in('circle','arc'): worst=max(worst,n.Center.distanceToPoint(V(*g['c'])),abs(n.Radius-g['r']))
        s.report['undone']=[c['t']+' '+' '.join(l[-14:] for l in c['loc'])+(' ext' if c['ext'] else '')+(' '+c['expr'] if c.get('expr') else '') for c in cons if not c.get('done') and c['t'] in DIMS]
        s.report|={'geo':s.o.GeometryCount,'cons':s.o.ConstraintCount,'dof':s.o.DoF,'moved_mm':round(worst,7),'free':[(s.start.get(i,{}).get('id','?')[-12:],p) for i,p in s.o.getGeometryWithDependentParameters()][:8] if s.o.DoF else []}
    def on_earlier(s,q,i,k):
        """what the point (i,k) lies on in the earlier parallel sketches: same point, then line or circle"""
        pts,cur=[],[]
        for b in reversed(s.prev):
            if abs(abs(b.n.dot(s.n))-1)>1e-9: continue
            for m,e in enumerate(b.o.Shape.Edges,1):
                c=e.Curve
                if c.TypeId=='Part::GeomCircle':
                    o=s.loc(c.Center)
                    if near(o,q,1e-5): pts.append((b,f'Edge{m}',3))
                    elif k!=3 and abs(math.hypot(q.x-o[0],q.y-o[1])-c.Radius)<1e-5: cur.append((b,f'Edge{m}',0))
                elif c.TypeId=='Part::GeomLine' and k!=3:
                    u,v=(s.loc(x.Point) for x in(e.Vertexes[0],e.Vertexes[-1])); L=math.dist(u,v)
                    if near(u,v): continue
                    if off_line((q.x,q.y),u,v)<1e-5 and max(math.dist(u,(q.x,q.y)),math.dist(v,(q.x,q.y)))<L+1e-5: cur.append((b,f'Edge{m}',0))
        for b,n,pos in pts[:1]+cur[:3]:
            x=s.bring(b.o,n)
            if x is None: continue
            yield (C('Coincident',i,k,x,3) if pos else C('PointOnObject',i,k,x)),f'sur {b.o.Label}'
    def guess(s,t,r,v,opt):
        """outside reference that Onshape does not give back: the earlier sketch line or centre that fits the constraint"""
        if r[0]!='pt': return None
        q=s.pt(r[1:])
        for b in reversed(s.prev):
            if abs(abs(b.n.dot(s.n))-1)>1e-9: continue
            for e in b.o.Shape.Edges:
                c=e.Curve
                if c.TypeId=='Part::GeomCircle' and t in('VERTICAL','HORIZONTAL'):
                    o=s.loc(c.Center)
                    if abs((o[0]-q.x) if t=='VERTICAL' else (o[1]-q.y))<1e-5: return s.lookup(('pt',o))
                if c.TypeId=='Part::GeomLine' and t=='DISTANCE' and v:
                    a,z=(s.loc(x.Point) for x in(e.Vertexes[0],e.Vertexes[-1]))
                    if not near(a,z) and abs(off_line((q.x,q.y),a,z)-abs(v))<1e-5 and (abs(a[0]-z[0])<EPS or abs(a[1]-z[1])<EPS): return s.lookup(('line',a,z))
    def pin(s):
        """references that could not be carried over become plain dimensions from the origin (never on what Onshape leaves free)"""
        for _ in range(40):
            todo=[(i,p) for i,p in s.o.getGeometryWithDependentParameters() if i in s.start and not s.start[i].get('free')]; hit=False
            for i,p in todo:
                g=s.o.Geometry[i]; n=type(g).__name__
                ps=[3] if n=='Circle' else [1] if n=='Point' else [3,1,2] if n=='ArcOfCircle' else [1,2]
                if n=='LineSegment' and s.o.DoF:
                    w=g.EndPoint-g.StartPoint; t='Vertical' if abs(w.x)<EPS else 'Horizontal' if abs(w.y)<EPS else None; d=s.o.DoF
                    if t and s.add(C(t,i),'pin') and s.o.DoF<d: s.report.setdefault('linked',[]).append(f'{s.start[i]["id"][-12:]} {t}'); hit=True; break
                for k in ps:
                    for con,txt in s.on_earlier(s.pt((i,k)),i,k):
                        if s.o.DoF and s.add(con,'pin'): s.report.setdefault('linked',[]).append(f'{s.start[i]["id"][-12:]}.{k} {txt}'); hit=True
                if hit: break
                for k in ps:
                    q=s.pt((i,k))
                    for t,w,axis in(('DistanceX',q.x,-2),('DistanceY',q.y,-1)):
                        d=s.o.DoF
                        if d and s.add(C('PointOnObject',i,k,axis) if abs(w)<EPS else C(t,-1,1,i,k,w) if w>0 else C(t,i,k,-1,1,-w),'pin'): s.report['pinned'].append(f'{s.start[i]["id"][-12:]}.{k} {t} {w:.4g}'); hit=True
                if s.o.DoF and n in('Circle','ArcOfCircle') and s.add(C('Diameter' if n=='Circle' else 'Radius',i,g.Radius*(2 if n=='Circle' else 1)),'pin'): s.report['pinned'].append(f'{s.start[i]["id"][-12:]} R {g.Radius:.4g}'); hit=True
                if hit: break
            if not hit or not s.o.DoF: break
        s.report['dropped']=[x for x in s.report['dropped'] if not x.startswith('pin')]
    def one(s,c):
        t=c['t']; tag=t+' '+' '.join(l[-14:] for l in c['loc'])+(' ext' if c['ext'] else ''); v=c.get('val'); ex=c.get('expr')
        if t=='CIRCULAR_PATTERN': return s.pattern(c)
        if any(l in s.pole for l in c['loc']) and t not in('COINCIDENT',): return False
        R=[s.where(l) for l in c['loc']]
        if any(r is None for r in R): return s.report['failed'].append(tag+': lost entity')
        for e in c['ext']:
            at=s.pt(R[0][1:]) if R and R[0][0]=='pt' and t in('COINCIDENT','CONCENTRIC','MIDPOINT') else None
            g=s.target(e,at); x=s.lookup(g) if g else None
            if x is None and 'kind' not in e and e['id']!='IB' and t in('DISTANCE','ANGLE','PARALLEL','PERPENDICULAR') and R: x=s.axis(t,R[0],v)   # default plane seen as a line
            if x is None and 'kind' not in e and e['id']!='IB' and R and t in('VERTICAL','HORIZONTAL','DISTANCE'):
                x=s.guess(t,R[0],v,c['opt']); s.report.setdefault('linked',[]).append(tag+' (référence retrouvée)') if x and not c.get('seen') else None; c['seen']=True
                if x and t=='DISTANCE': c=c|{'opt':{}}
            if x is None: return s.report.setdefault('unmatched',[]).append(tag) if tag not in s.report.get('unmatched',[]) else False
            if g and g[0]=='circ' and x[0]=='pt' and x[2]==3 and t!='CONCENTRIC' and not(R and R[0][0]=='pt' and near(tuple(s.pt(R[0][1:]))[:2],g[1],1e-4)): x=('cv',x[1],0)
            R.append(x)
        P=[r for r in R if r[0]=='pt']; K=[r for r in R if r[0]=='cv']
        if t in('COINCIDENT','CONCENTRIC'):
            if len(P)==2: return P[0][1:]==P[1][1:] or s.add(C('Coincident',P[0][1],P[0][2],P[1][1],P[1][2]),tag)
            if len(P)==1 and K: return s.add(C('PointOnObject',P[0][1],P[0][2],K[0][1]),tag) if not(t=='CONCENTRIC' and s.kind(K[0][1])=='circ') else s.add(C('Coincident',P[0][1],P[0][2],K[0][1],3),tag)
            if len(K)<2: return False
            if s.kind(K[0][1])=='line': return s.add(C('Tangent',K[0][1],K[1][1]),tag)
            a=s.add(C('Coincident',K[0][1],3,K[1][1],3),tag); return a if t=='CONCENTRIC' else s.add(C('Equal',K[0][1],K[1][1]),tag) or a
        if t in('HORIZONTAL','VERTICAL'):
            n=t.capitalize()
            if K: return s.add(C(n,K[0][1]),tag)
            return len(P)==2 and s.add(C(n,P[0][1],P[0][2],P[1][1],P[1][2]),tag)
        if t in('PERPENDICULAR','PARALLEL','TANGENT','EQUAL'):
            if len(K)<2: return False
            ax=[k for k in K if k[1] in(-1,-2)]; ot=[k for k in K if k[1] not in(-1,-2)]
            if ax and ot and t in('PERPENDICULAR','PARALLEL'): return s.add(C('Horizontal' if (ax[0][1]==-1)==(t=='PARALLEL') else 'Vertical',ot[0][1]),tag)
            return s.add(C(t.capitalize(),K[0][1],K[1][1]),tag)
        if t in('MIDPOINT','SYMMETRIC'):
            if len(P)==3: return s.add(C('Symmetric',P[1][1],P[1][2],P[2][1],P[2][2],P[0][1],P[0][2]),tag)
            if P and K and K[0][1] not in(-1,-2): return s.add(C('Symmetric',K[0][1],1,K[0][1],2,P[0][1],P[0][2]),tag)
            if len(P)==2 and c['ext']: return s.add(C('Coincident',P[0][1],P[0][2],P[1][1],P[1][2]),tag)
            return False
        if t=='DIAMETER': return s.add(C('Diameter',K[0][1],v),tag,ex)
        if t=='RADIUS': return s.add(C('Radius',K[0][1],v),tag,ex)
        if t=='LENGTH': return s.add(C('Distance',K[0][1],v),tag,ex)
        if t=='DISTANCE':
            d=c['opt'].get('direction')
            if abs(v)<1e-9: return False
            if len(P)==2:
                if d in(None,'MINIMUM'): return s.add(C('Distance',P[0][1],P[0][2],P[1][1],P[1][2],v),tag,ex)
                a,b=s.pt(P[0][1:]),s.pt(P[1][1:]); n,w=('DistanceX',b.x-a.x) if d=='HORIZONTAL' else ('DistanceY',b.y-a.y)
                if w<0: P.reverse()
                return s.add(C(n,P[0][1],P[0][2],P[1][1],P[1][2],v),tag,ex)
            if len(P)==1: return s.add(C('Distance',P[0][1],P[0][2],K[0][1],v),tag,ex)
            if s.kind(K[0][1])=='line' and s.kind(K[1][1])=='line':
                if K[0][1]<0: K.reverse()
                return s.add(C('Distance',K[0][1],1,K[1][1],v),tag,ex)
            return s.add(C('Distance',K[0][1],K[1][1],v),tag,ex)
        if t=='ANGLE':
            f=s.angle(K[0][1],K[1][1],v)
            return s.add(C('Angle',*f,v),tag,ex) if f else s.report['failed'].append(tag+': angle not found')
        s.report['failed'].append(tag+': type not handled')
    def dirv(s,i,p):
        g=None if i in(-1,-2) else s.geom(i); d=V(1,0) if i==-1 else V(0,1) if i==-2 else g.EndPoint-g.StartPoint
        return d if p==1 else d*-1
    def angle(s,i,j,v):
        for a,b in((i,j),(j,i)):
            for p in(1,2):
                for q in(1,2):
                    x,y=s.dirv(a,p),s.dirv(b,q); w=(math.atan2(y.y,y.x)-math.atan2(x.y,x.x))%(2*math.pi)
                    if abs(w-v)<1e-6: return a,p,b,q
    def axis(s,t,r,v):
        for i in(-1,-2):
            if t=='ANGLE' and r[0]=='cv' and s.angle(i,r[1],v): return ('cv',i,0)
            if t=='DISTANCE':
                q=s.pt((r[1],1 if r[0]=='cv' and s.kind(r[1])=='line' else 3)) if r[0]=='cv' else s.pt(r[1:])
                if abs(abs(q.y if i==-1 else q.x)-abs(v))<EPS: return ('cv',i,0)
            if t in('PARALLEL','PERPENDICULAR') and r[0]=='cv':
                d=s.dirv(r[1],1); u=(abs(d.y) if i==-1 else abs(d.x))/d.Length
                if u<1e-9 if t=='PARALLEL' else abs(u-1)<1e-9: return ('cv',i,0)
    def pattern(s,c):
        """circular pattern -> equal circles on construction spokes, each 360/n further"""
        o=s.o; n=int(float(c['opt']['patternc1'])); ids=[l for l in dict.fromkeys(c['loc']) if l in s.g and s.start[s.g[l]]['t']=='circle']
        ctrs=[l for l in c['loc'] if l and l not in s.g and l in s.p and not any(l==i+'.center' for i in ids)]
        root=s.p[ctrs[-1]] if ctrs else (-1,1); O=s.pt(root); ok=True; prev=None; step=2*math.pi/n
        ang=lambda i:math.atan2(s.pt((i,3)).y-O.y,s.pt((i,3)).x-O.x)%(2*math.pi)
        ids=sorted(ids,key=lambda l:ang(s.g[l])); seed=[l for l in ids if not re.search(r'\.0\.\d+\.0$',l)]
        if seed: k=ids.index(seed[0]); ids=ids[k:]+ids[:k]
        R=(s.pt((s.g[ids[0]],3))-O).Length
        ring=[i for i,g in s.start.items() if g['t']=='circle' and abs(g['r']-R)<EPS and near(g['c'],(O.x,O.y))]
        for l in ids:
            i=s.g[l]; ctr=s.pt((i,3)); spoke=None
            for j,g in enumerate(o.Geometry):
                if type(g).__name__=='LineSegment' and any((a-O).Length<EPS and (b-ctr).Length<EPS for a,b in((g.StartPoint,g.EndPoint),(g.EndPoint,g.StartPoint))): spoke=j
            if spoke is None:
                spoke=o.addGeometry(Part.LineSegment(O,ctr),True); s.add(C('Coincident',spoke,1,*root),'spoke'); s.add(C('Coincident',spoke,2,i,3),'spoke')
            if ring: s.add(C('PointOnObject',i,3,ring[0]),'pattern ring')
            elif prev: s.add(C('Equal',prev[1],spoke),'pattern ring')
            if prev:
                s.add(C('Equal',prev[0],i),'pattern equal'); p=1 if (s.pt((prev[1],1))-O).Length<EPS else 2; q=1 if (s.pt((spoke,1))-O).Length<EPS else 2
                m=round(((ang(i)-ang(prev[0]))%(2*math.pi))/step); s.add(C('Angle',prev[1],p,spoke,q,m*step),'pattern angle')
            prev=(i,spoke)
        return True

def at_origin(r,gone):
    out=[]
    for g in r['geo']:
        if gone(g) and not g.get('empty'):
            if g['t'] in('circle','arc') and near(g['c'],(0,0)): out.append(g['id']+'.center')
            for i,k in(('sid','a'),('eid','b')):
                if g['t']=='line' and near(g[k],(0,0)): out.append(g[i])
    return out

def find_edges(shape,wanted):
    names,miss=[],[]
    for w in wanted:
        hit=[]
        if w['kind']=='face':
            for n,f in enumerate(shape.Faces,1):
                if abs(f.Area-w['area'])<1e-3 and (V(*w['box'][0])-V(f.optimalBoundingBox(False,False).XMin,f.optimalBoundingBox(False,False).YMin,f.optimalBoundingBox(False,False).ZMin)).Length<1e-2: hit.append(f'Face{n}'); break
        else:
            for n,e in enumerate(shape.Edges,1):
                k=e.Curve.TypeId=='Part::GeomCircle'
                if w.get('r') and V(*w['a']).distanceToPoint(V(*w['b']))<1e-6: ok=k and (e.Curve.Center-V(*w['c'])).Length<1e-3 and abs(e.Curve.Radius-w['r'])<1e-3
                else: ok=(e.valueAt((e.FirstParameter+e.LastParameter)/2)-V(*w['m'])).Length<1e-3
                if ok: hit.append(f'Edge{n}')
            if not hit and w.get('len'):                         # one Onshape edge, several pieces here (cylinder seam)
                for n,e in enumerate(shape.Edges,1):
                    p=e.valueAt((e.FirstParameter+e.LastParameter)/2); m=V(*w['m'])
                    if e.Length>w['len']+1e-3: continue
                    if w.get('r'):
                        c=V(*w['c']); ok=e.Curve.TypeId=='Part::GeomCircle' and (e.Curve.Center-c).Length<1e-3 and abs(e.Curve.Radius-w['r'])<1e-3 and (p-c).getAngle(m-c)*w['r']<w['len']/2
                    else: ok=e.Curve.TypeId=='Part::GeomLine' and (p-m).Length<w['len']/2 and Part.LineSegment(V(*w['a']),V(*w['b'])).toShape().distToShape(Part.Vertex(p))[0]<1e-3
                    if ok: hit.append(f'Edge{n}')
            if not hit:                                          # same edge cut at another place
                P=[Part.Vertex(V(*w[k])) for k in('m','q')]
                for n,e in enumerate(shape.Edges,1):
                    if all(e.distToShape(p)[0]<1e-4 for p in P): hit.append(f'Edge{n}'); break
        names+=[h for h in hit if h not in names]
        if not hit: miss.append(w)
    return names,miss

def shift(data,dz):
    """move a part along Z (Onshape had two plates in one studio)"""
    def mv(p): p[2]+=dz
    for r in data:
        if 'matrix' in r: r['matrix'][11]+=dz
        for e in r.get('edges',[])+[x for c in r.get('cons',[]) for x in c['ext']]+[u for u in r.get('upto',[]) if u]:
            for k in('a','b','m','q','c','o'):
                if isinstance(e.get(k),list): mv(e[k])
            for q in e.get('box',[]): mv(q)

def build(src,cfg,out,log=print):
    data=json.load(open(src)); doc=App.newDocument(cfg['doc']); doc.Label=cfg.get('nom',cfg['title']); rep=[]; steps=[]
    if cfg.get('shift'): shift(data,cfg['shift'])
    for n,z in cfg.get('plane_z',{}).items(): next(r for r in data if r['name']==n)['matrix'][11]=z
    var=doc.addObject('App::VarSet','Cotes'); var.Label='Cotes'
    for n,(val,desc) in cfg.get('vars',{}).items(): var.addProperty('App::PropertyLength',n,'Cotes principales',desc); setattr(var,n,val)
    body=doc.addObject('PartDesign::Body','Corps'); body.Label=cfg.get('nom',cfg['title']); sk={}; made=[]; levels={0.0:None}; bad=0
    D=cfg.get('labels',{}); count={}
    def label(kind,r):
        n=r['name'].split()[-1] if r['name'].split()[-1].isdigit() else ''; base=f'{kind} {n}'.strip(); d=D.get(r['name']) or D.get(r['name'].replace('Sketch','S').replace('Extrude','E')); base=base+(f' - {d}' if d else '')
        return base
    # hole positions given by the construction circles of a sketch: that sketch is split in two
    split={}
    for r in data:
        if r['type']=='hole':
            for q in data:
                if q['type']=='newSketch' and q['index']<r['index']:
                    pl=App.Placement(App.Matrix(*q['matrix'])); on=lambda g:any((pl.multVec(V(*g['c']))-V(*a['o'])).cross(V(*a['n'])).Length<1e-3 for a in r['axes'])
                    cir=[g for g in q['geo'] if g['t']=='circle']; hit=[g for g in cir if on(g)]
                    if len(hit)==len(r['axes']): r['src']=q['id']; r['hit']=[g['id'] for g in hit]; r['exact']=len(hit)==len([g for g in q['geo'] if not g['constr'] and g['t']!='point'])
            q=next((q for q in data if q['id']==r.get('src')),None)
            if q and all(g['constr'] for g in q['geo'] if g['id'] in r['hit']): split[q['id']]=r
    def check(r):
        a,n=body.Shape.Area,len(body.Shape.Faces); return abs(a-r['after']['area'])<cfg.get('tol',max(.004,2e-7*a)) and n==r['after']['faces']+cfg.get('more_faces',{}).get(r['name'],0),a,n
    def attempt(f,r,variants):
        """try the readings of a feature until the area and the face count are those of Onshape"""
        best=None
        for name,setter in variants:
            try: setter(); doc.recompute()
            except Exception as e: continue
            if 'Invalid' in f.State or body.Shape.isNull() or not body.Shape.isValid(): continue
            ok,a,n=check(r)
            if best is None or abs(a-r['after']['area'])<best[0]: best=(abs(a-r['after']['area']),name,setter)
            if ok: return name
        if best: best[2](); doc.recompute(); return '?'+best[1]
        raise RuntimeError(f'{f.Label}: {f.State} {f.getStatusString()}')
    def new_dress(r,names,part=''):
        ch=r['type']=='chamfer'; base=body.Tip; f=body.newObject('PartDesign::'+r['type'].capitalize(),'Chanfrein' if ch else 'Conge')
        f.Label=label('Chanfrein' if ch else 'Congé',r)+part; f.Label2='Onshape: '+r['name']; f.Base=(base,names)
        if ch: f.Size=r['width_v']
        else: f.Radius=r['radius_v']
        return f
    def readings(f,r):
        """equal distances, or distance and angle seen from either face"""
        def da(flip): f.ChamferType='Distance and Angle'; f.Angle=math.degrees(r.get('angle_v',math.pi/4)); f.FlipDirection=flip
        return [('',lambda:None)]+([('distance et angle',lambda:da(False)),('distance et angle inversé',lambda:da(True))] if r['type']=='chamfer' else [])
    def by_setback(r,f,base):
        """one chamfer feature per pair of setbacks, read on the faces that Onshape made"""
        groups={}; lost=0
        for e in r['edges']:
            n,_=find_edges(base.Shape,[e])
            if not n: lost+=1; continue
            E=base.Shape.getElement(n[0]); u=(E.FirstParameter+E.LastParameter)/2; m=E.valueAt(u); t=E.tangentAt(u); d=None
            F=base.Shape.ancestorsOfType(E,Part.Face)
            if len(F)==2:
                T=[]
                for q in F:
                    a,b=q.Surface.parameter(m); k=q.normalAt(a,b).cross(t); k.normalize()
                    T.append(k if q.isInside(m+k*.02,1e-3,True) or q.distToShape(Part.Vertex(m+k*.02))[0]<1e-2 else k*-1)
                for q in r['newfaces']:
                    N=V(*q['n']); h=(V(*q['o'])-m).dot(N); lo,hi=(V(*c) for c in q['box'])
                    if abs(N.dot(t))>1e-3 or not all(l-1.5*r['width_v']<=c<=g+1.5*r['width_v'] for l,c,g in zip(lo,m,hi)): continue
                    c=[N.dot(k) for k in T]
                    if min(abs(x) for x in c)<1e-6: continue
                    c=[h/x for x in c]
                    if all(0<x<4*r['width_v'] for x in c) and (d is None or sum(c)<sum(d)): d=c
            groups.setdefault(tuple(round(x,4) for x in d) if d else (r['width_v'],)*2,[]).append(e)
        if lost: return None
        body.removeObject(f); doc.removeObject(f.Name); made_=[]; keys=sorted(groups,key=lambda k:-len(groups[k])); flat={}
        for k in keys: flat.setdefault(tuple(sorted(k)),[]).extend((e,k) for e in groups[k])
        sub=[(k,[e for e,_ in v]) if k[0]==k[1] else (kk,[e for e,q in v if q==kk]) for k,v in flat.items() for kk in ([k] if k[0]==k[1] else sorted({q for _,q in v}))]
        for i,(k,es) in enumerate(sub):
            n,miss=find_edges(body.Tip.Shape,es); g=new_dress(r,n,f' ({"abcdefgh"[i]})' if len(sub)>1 else ''); made_.append(g); g.Size=k[0]
            if k[0]!=k[1]: g.ChamferType='Two distances'; g.Size2=k[1]
            doc.recompute()
        two=[g for g in made_ if g.ChamferType=='Two distances']; best=None
        for flips in itertools.product((False,True),repeat=len(two)):
            for g,v in zip(two,flips): g.FlipDirection=v
            doc.recompute()
            if any('Invalid' in g.State for g in made_) or not body.Shape.isValid(): continue
            ok,a,n=check(r)
            if best is None or abs(a-r['after']['area'])<best[0]: best=(abs(a-r['after']['area']),flips)
            if ok: return made_[-1],f'retraits {[k for k,_ in sub]}'
        log('RETRAITS',r['name'],[(k,len(e)) for k,e in sub],'reste',best)
        for g in reversed(made_): body.removeObject(g); doc.removeObject(g.Name)
        return None
    def drafts(r,tr):
        """chamfer as deep as the wall: the walls are drafted at 45 degrees around the bottom of the pocket"""
        P=body.Tip; sh=P.Shape; names,_=find_edges(sh,r['edges']); z=tr['z']; walls=[]
        for n in names:
            for q in sh.ancestorsOfType(sh.getElement(n),Part.Face):
                u=q.ParameterRange
                if abs(q.normalAt((u[0]+u[1])/2,(u[2]+u[3])/2).z)<1e-6 and not any(q.isSame(w) for w in walls): walls.append(q)
        low=[(type(w.Surface).__name__,[e for e in w.Edges if all(abs(v.Z-z)<1e-6 for v in e.Vertexes)][0]) for w in walls]; low=[(t,e.valueAt((e.FirstParameter+e.LastParameter)/2)) for t,e in low]; made_=[]
        for kind,txt in(('Plane','parois droites'),('Cylinder','paroi ronde')):
            tip=body.Tip; T=tip.Shape; pick=[f'Face{n}' for n,g in enumerate(T.Faces,1) for t,m in low if t==kind and type(g.Surface).__name__==t and g.BoundBox.ZLength>1e-3 and g.BoundBox.ZMax<z+1e-3 and g.distToShape(Part.Vertex(m))[0]<1e-5]
            if os.environ.get('DIAG'): log('SOL',tip.Label,tip.State,len(T.Faces),pick,[(n,round(g.Area,1),g.CenterOfMass.z) for n,g in enumerate(T.Faces,1) if g.Area>5000],[(t,tuple(m)) for t,m in low])
            flat=max((g.Area,n) for n,g in enumerate(T.Faces,1) if type(g.Surface).__name__=='Plane' and g.optimalBoundingBox(False,False).ZLength<1e-4 and abs(g.CenterOfMass.z-z)<1e-4)[1]
            f=body.newObject('PartDesign::Draft','Depouille'); f.Label=f'{label("Chanfrein",r)} (dépouille 45°, {txt})'; f.Label2='Onshape: '+r['name']; f.Base=(tip,pick); f.NeutralPlane=(tip,[f'Face{flat}']); f.Angle=45; f.Reversed=True; doc.recompute(); made_.append(f)
            if 'Invalid' in f.State: f.touch(); doc.recompute()     # refused once right after its creation, accepted afterwards
            if 'Invalid' in f.State: raise RuntimeError(f'{f.Label}: {f.getStatusString()}')
        for rv in itertools.product((True,False),repeat=2):
            for f,v in zip(made_,rv): f.Reversed=v
            doc.recompute()
            if body.Shape.isValid() and check(r)[0]: break
        return made_[-1],'2 dépouilles'
    def by_half(r):
        """FreeCAD refuses the fillet on one side of a symmetric part: fillet on one side, half part, mirror"""
        n,miss=find_edges(body.Tip.Shape,[e for e in r['edges'] if e['m'][0]<0]); f=new_dress(r,n); doc.recompute(); bb=body.Shape.BoundBox; h=math.ceil(max(abs(bb.YMin),abs(bb.YMax)))+5.
        q=body.newObject('Sketcher::SketchObject','Esquisse'); q.Label='Esquisse - demi-pièce'; q.AttachmentSupport=[(next(x for x in body.Origin.OriginFeatures if x.Role=='XY_Plane'),'')]; q.MapMode='FlatFace'
        P=[V(0,-h),V(2*h,-h),V(2*h,h),V(0,h)]
        for i in range(4): q.addGeometry(Part.LineSegment(P[i],P[(i+1)%4]),False)
        for c in [C('Coincident',i,2,(i+1)%4,1) for i in range(4)]+[C('Horizontal',0),C('Vertical',1),C('Horizontal',2),C('PointOnObject',0,1,-2),C('Symmetric',0,1,2,2,-1,1),C('DistanceY',1,1,1,2,2*h),C('DistanceX',0,1,0,2,2*h)]: q.addConstraint(c)
        k=body.newObject('PartDesign::Pocket','Enlevement'); k.Label='Enlèvement - demi-pièce'; k.Profile=q; k.Type='ThroughAll'; k.SideType='Symmetric'; doc.recompute()
        m=body.newObject('PartDesign::Mirrored','Symetrie'); m.Label='Symétrie de la pièce'
        for t in m.getEnumerationsOfProperty('TransformMode') if 'TransformMode' in m.PropertiesList else (): log('MODE',t)
        m.TransformMode=[t for t in m.getEnumerationsOfProperty('TransformMode') if 'ody' in t or 'hape' in t][0]; m.MirrorPlane=(next(x for x in body.Origin.OriginFeatures if x.Role=='YZ_Plane'),['']); m.Refine=True; body.Tip=m; doc.recompute()
        rep.append({'name':q.Label,'dof':q.solve() or q.DoF}); return m,'demi-pièce et symétrie'
    def full_round(r,t):
        """a fillet whose radius is half the width of the tab: FreeCAD refuses it, the corners are cut by a sketch"""
        q=body.newObject('Sketcher::SketchObject','Esquisse'); q.Label='Esquisse - arrondi des pattes'; q.Label2='Onshape: '+r['name']; q.AttachmentSupport=[(next(x for x in body.Origin.OriginFeatures if x.Role=='XY_Plane'),'')]; q.MapMode='FlatFace'
        R,y,a,h=t['r'],t['y'],2.,2.; first=None
        for s in(1,-1):
            n=q.GeometryCount; P=[V(R,s*y),V(R+a,s*y),V(R+a,s*(y+R+h)),V(-R-a,s*(y+R+h)),V(-R-a,s*y),V(-R,s*y)]
            q.addGeometry(Part.Arc(P[0],V(0,s*(y+R)),P[5]),False); st=1 if q.getPoint(n,1).distanceToPoint(P[0])<1e-6 else 2
            for i in range(5): q.addGeometry(Part.LineSegment(P[i],P[i+1]),False)
            K=[C('Coincident',n,st,n+1,1)]+[C('Coincident',n+i,2,n+i+1,1) for i in range(1,5)]+[C('Coincident',n+5,2,n,3-st)]+[C('Horizontal' if i%2 else 'Vertical',n+i) for i in range(1,6)]+([C('PointOnObject',n,3,-2)] if s==1 else [])+[C('Horizontal',n,3,n,st),C('Horizontal',n,3,n,3-st)]
            K+=[C('Radius',n,R),C('DistanceY',-1,1,n,3,y),C('DistanceX',n+1,1,n+1,2,a),C('DistanceY',n+2,1,n+2,2,R+h),C('Equal',n+1,n+5)] if s==1 else [C('Equal',n,0),C('Symmetric',n,3,0,3,-1,1),C('Equal',n+1,1),C('Equal',n+2,2),C('Equal',n+5,5)]
            for c in K:
                i=q.addConstraint(c)
                if q.solve()!=0 or q.RedundantConstraints: q.delConstraint(i); q.solve()
        f=body.newObject('PartDesign::Pocket','Enlevement'); f.Label=label('Congé',r)+' (enlèvement en arrondi complet)'; f.Label2='Onshape: '+r['name']; f.Profile=q; f.Type='ThroughAll'; f.SideType='Symmetric'
        rep.append({'name':q.Label,'dof':q.solve() or q.DoF}); return f,attempt(f,r,[('arrondi complet',lambda:None)])
    def dress(r):
        if r['name'] in cfg.get('half',()): return by_half(r)
        if r['name'] in cfg.get('round',{}): return full_round(r,cfg['round'][r['name']])
        base=body.Tip; tr=cfg.get('taper',{}).get(r['name'])
        if tr:                                                   # the chamfer eats the whole wall: same shape with a 45 degree draft
            if tr['how']=='drafts': return drafts(r,tr)
            o=next(x for x in doc.Objects if getattr(x,'Label2','')=='Onshape: '+tr['of']); S=o.Profile[0]
            if tr['how']=='draft': f=o; f.Label+=f' et {label("chanfrein",r).lower()} (dépouille 45°)'; VR=[('dépouille',lambda:setattr(f,'TaperAngle',45)),('dépouille inversée',lambda:setattr(f,'TaperAngle',-45))]
            else: return drafts(r,tr)
            return f,attempt(f,r,VR)
        names,miss=find_edges(base.Shape,r['edges'])
        if miss: rep.append({'name':r['name'],'missing_edges':[(m.get('curve') or m.get('surf'),m.get('m') or m.get('box')) for m in miss]})
        f=new_dress(r,names); first=None
        try: first=attempt(f,r,readings(f,r))
        except RuntimeError as e: err=e
        if first is not None and not first.startswith('?'): return f,f'{len(names)}/{len(r["edges"])} arêtes {first}'.strip()
        def drop(x):
            body.removeObject(x); doc.removeObject(x.Name)
        if first is not None and len(r['edges'])==1: return f,first
        fname=f.Name; g=by_setback(r,f,base) if r['type']=='chamfer' and r.get('newfaces') else None
        if g: return g
        if doc.getObject(fname) is None: f=new_dress(r,names)
        # several features instead of one: as many edges as FreeCAD accepts in each
        for order in ([0,-1] if len(r['edges'])<9 else [0]):
            todo=list(r['edges'])[::-1 if order else 1]
            if body.Tip is f: drop(f)
            made_=[]; stuck=False
            while todo and not stuck:
                grp=[]; g=None; tip=body.Tip
                for e in list(todo):
                    n,m=find_edges(tip.Shape,grp+[e])
                    if m: continue
                    if g is None: g=new_dress(r,n,f' ({"abcdefgh"[len(made_)]})')
                    else: g.Base=(tip,n)
                    doc.recompute()
                    if 'Invalid' in g.State or not body.Shape.isValid(): g.Base=(tip,find_edges(tip.Shape,grp)[0]) if grp else (tip,n); doc.recompute()
                    else: grp.append(e)
                if grp: made_.append(g); todo=[e for e in todo if e not in grp]
                else:
                    stuck=True
                    if g is not None: drop(g)
            if not todo:
                for combo in itertools.product((None,False,True),repeat=len(made_)) if r['type']=='chamfer' and len(made_)<4 else [()]:
                    for g,c in zip(made_,combo):
                        g.ChamferType='Equal distance' if c is None else 'Distance and Angle'
                        if c is not None: g.Angle=45; g.FlipDirection=c
                    doc.recompute()
                    if body.Shape.isValid() and check(r)[0]: return made_[-1],f'{len(made_)} fonctions au lieu d\'une'
                return made_[-1],f'?{len(made_)} fonctions'
            for g in reversed(made_): drop(g)
            f=new_dress(r,names)
        raise RuntimeError(f'{f.Label}: FreeCAD refuse {len(todo)} arêtes sur {len(r["edges"])}')
    for r in data:
        if r['name'] in cfg.get('skip',()): continue
        f=None; how=''
        try:
            if r['type']=='newSketch':
                r['seam']=cfg.get('seam',{}).get(r['name']); sp=split.get(r['id']); texts=cfg['texts'](r) if any(g['t']=='text' for g in r['geo']) else None
                contour=[g for g in r['geo'] if not g['constr']]
                if sp and not contour: continue                 # only hole positions: built with the hole itself
                b=SketchBuilder(body,r,label('Esquisse',r),list(made),rep,keep=(lambda g:not g['constr']) if sp else None,texts=texts,to_root=at_origin(r,lambda g:g['constr']) if sp else ()); sk[r['id']]=b; made.append(b)
                z=round(r['matrix'][11],6)
                if abs(abs(b.n.z)-1)<1e-9 and levels.get(z): b.o.setExpression('AttachmentOffset.Base.z',levels[z])
                doc.recompute(); continue
            if r['type']=='extrude':
                add=r['operationType'] in('NEW','ADD'); s=sk[r['sketch'][0]]; f=body.newObject('PartDesign::'+('Pad' if add else 'Pocket'),'Extrusion' if add else 'Enlevement')
                f.Label=label('Extrusion' if add else 'Enlèvement',r); f.Label2='Onshape: '+r['name']; f.Profile=s.o; rev=bool(r.get('oppositeDirection'))==add
                if r['endBound']=='THROUGH_ALL': f.Type='ThroughAll' if not add else 'UpToLast'
                elif r['endBound']=='UP_TO_SURFACE':
                    u=r['upto'][0]; base=f.BaseFeature; hit=[n for n,x in sorted(enumerate(base.Shape.Faces,1),key=lambda k:-k[1].Area) if u and u.get('n') and x.Surface.TypeId=='Part::GeomPlane' and abs(abs(x.normalAt(0,0).dot(V(*u['n'])))-1)<1e-6 and abs((x.CenterOfMass-V(*u['o'])).dot(V(*u['n'])))<1e-4]
                    if not hit: raise RuntimeError(f'{f.Label}: end face not found {u}')
                    zero=abs(abs(u['n'][2])-1)<1e-9 and abs(u['o'][2])<1e-9
                    f.Type='UpToFace'; f.UpToFace=(next(x for x in body.Origin.OriginFeatures if x.Role=='XY_Plane'),['']) if zero else (base,[f'Face{hit[0]}'])
                else: f.Length=r['depth_v']
                if r.get('symmetric'): f.SideType='Symmetric'
                elif r.get('hasSecondDirection'): f.SideType='Two sides'; f.Type2='Length'; f.Length2=r['secondDirectionDepth_v']
                def plain(v,f=f,s=s): f.Reversed=v; f.Profile=s.o
                def inner(v,pick=None,f=f,s=s):
                    s.o.MakeInternals=True; doc.recompute(); n=len(s.o.InternalShape.Faces); f.Reversed=v; f.Profile=(s.o,[f'InternalFace{i+1}' for i in (pick if pick is not None else range(n))])
                V1=[('contour',lambda:plain(rev)),('régions',lambda:inner(rev)),('contour inversé',lambda:plain(not rev)),('régions inversées',lambda:inner(not rev))]
                if r['name'] in cfg.get('regions',{}): V1=[('régions '+str(cfg['regions'][r['name']]),lambda:inner(rev,[i-1 for i in cfg['regions'][r['name']]]))]+V1
                how=attempt(f,r,V1)
                if how.startswith('?'):                          # only some regions of the sketch
                    s.o.MakeInternals=True; doc.recompute(); n=len(s.o.InternalShape.Faces)
                    if 1<n<=9: how=attempt(f,r,V1+[(f'régions {[i+1 for i in q]}',lambda q=q,v=v:inner(v,q)) for k in range(1,n) for q in itertools.combinations(range(n),k) for v in(rev,not rev)])
                z=round(s.m[11],6)
                if abs(abs(s.n.z)-1)<1e-9 and f.Type=='Length' and f.SideType in('One side','Two sides') and z in levels:
                    d=s.n.z*(1 if add else -1)*(-1 if f.Reversed else 1); q=round(z+d*f.Length.Value,6); log('NIVEAU',f.Label,z,'->',q) if os.environ.get('DIAG') else None; levels.setdefault(q,f'{(levels[z] or "0 mm")} {"+" if d>0 else "-"} {f.Name}.Length')
            elif r['type']=='hole':
                q=next((x for x in data if x['id']==r.get('src')),None); d=D.get(r['name']); lab=f'Esquisse - {d or "positions des trous"}'
                if q is None:
                    near_z=lambda x:abs(abs(V(x['matrix'][2],x['matrix'][6],x['matrix'][10]).dot(V(*r['axes'][0]['n'])))-1)<1e-9
                    q=next(x for x in reversed(data[:data.index(r)]) if x['type']=='newSketch' and near_z(x)); nn=V(q['matrix'][2],q['matrix'][6],q['matrix'][10]); top=max(nn.dot(V(*c)) for a in r['axes'] for c in a['box']); o0=V(q['matrix'][3],q['matrix'][7],q['matrix'][11]); o0=o0+nn*(top-nn.dot(o0))
                    q=q|{'matrix':[{3:o0.x,7:o0.y,11:o0.z}.get(k,x) for k,x in enumerate(q['matrix'])]}; iv=App.Placement(App.Matrix(*q['matrix'])).inverse(); G=[]
                    for k,a in enumerate(r['axes']): c=iv.multVec(V(*a['o'])); G.append({'id':f'trou{k+1}','t':'circle','constr':False,'c':[c.x,c.y],'r':r['holeDiameterV2_v']/2})
                    hs=SketchBuilder(body,{'name':q['name'],'matrix':q['matrix'],'geo':G,'cons':[{'t':'CONCENTRIC','loc':[g['id']+'.center'],'ext':[{'id':None}],'opt':{}} for g in G]+[{'t':'DIAMETER','loc':[g['id']],'ext':[],'opt':{},'val':2*g['r'],'expr':f'{2*g["r"]:g} mm'} for g in G]},lab,list(made),rep,note='Onshape: points de plusieurs esquisses')
                elif r['src'] in split: hs=SketchBuilder(body,q,lab,list(made),rep,keep=lambda g:g['constr'],solid=lambda g:g['id'] in r['hit'],to_root=at_origin(q,lambda g:not g['constr']),note=f'Onshape: {q["name"]} (constructions)')
                elif r['exact']: hs=sk[r['src']]
                else:
                    G=[g for g in q['geo'] if g['id'] in r['hit']]; pl=App.Placement(App.Matrix(*q['matrix']))
                    hs=SketchBuilder(body,{'name':q['name'],'matrix':q['matrix'],'geo':[g|{'constr':False} for g in G],'cons':[{'t':'CONCENTRIC','loc':[g['id']+'.center'],'ext':[{'id':None}],'opt':{}} for g in G]+[{'t':'DIAMETER','loc':[g['id']],'ext':[],'opt':{},'val':2*g['r'],'expr':f'{2*g["r"]:g} mm'} for g in G]},lab,list(made),rep,note=f'Onshape: {q["name"]} (positions)')
                if hs not in made: made.append(hs)
                doc.recompute(); f=body.newObject('PartDesign::Hole','Percage'); f.Label='Perçages '+(r['featureName'].split()[0] if r['featureName'].startswith('M') else f'Ø{r["holeDiameterV2_v"]:g}')+(f' - {d}' if d else ''); f.Label2='Onshape: '+r['name']; f.Profile=hs.o
                m=re.match(r'M([\d.]+)x([\d.]+)',r['featureName']); f.ThreadType='None'
                if m:
                    f.ThreadType='ISOMetricProfile'; size=f'M{m[1]}x{float(m[2]):g}'
                    if size in f.getEnumerationsOfProperty('ThreadSize'): f.Threaded=True; f.ThreadSize=size; doc.recompute()
                    if abs(f.Diameter.Value-r['holeDiameterV2_v'])>1e-6: f.Threaded=False; f.ThreadType='None'
                if f.ThreadType=='None': f.Diameter=r['holeDiameterV2_v']
                thru='THROUGH' in str(r['endStyle']); f.DepthType='ThroughAll' if thru else 'Dimension'
                if not thru: f.Depth=r['holeDepth_v']
                def hv(v,pt,f=f): f.Reversed=v; f.DrillPoint=pt; f.DrillPointAngle=118 if pt=='Angled' else f.DrillPointAngle
                how=attempt(f,r,[(f'{p}{" inversé" if v else ""}',lambda v=v,p=p:hv(v,p)) for p in(('Flat',) if thru else('Angled','Flat')) for v in(False,True)])
            elif r['type'] in('chamfer','fillet'): f,how=dress(r)
            else: raise RuntimeError('feature '+r['type'])
        except Exception as e:
            if os.environ.get('DIAG'): import traceback; log(traceback.format_exc())
            log(f'ARRET sur {r["name"]}: {type(e).__name__} {e}'); bad+=1; doc.saveAs(out.replace('.FCStd','.echec.FCStd')); break
        if os.environ.get('VOL'):
            S=body.Shape.copy(); mm=S.tessellate(.02); mv=sum(mm[0][a].dot(mm[0][b].cross(mm[0][c])) for a,b,c in mm[1])/6; log(f'VOL {f.Label[:40]:42} {S.Volume:12.3f} maillage {mv:12.2f} valide {S.isValid()} solides {len(S.Solids)} coques {len(S.Shells)}')
        ok,a,n=check(r); bad+=not ok; steps.append((f.Label,how,'ok' if ok else f'ECART aire {a:.3f} / {r["after"]["area"]:.3f}, faces {n} / {r["after"]["faces"]}'))
    byname={}
    for o in doc.Objects:
        if getattr(o,'Label2','').startswith('Onshape'): byname.setdefault(o.Label2.replace('Onshape: ',''),o)
    for n,uses in cfg.get('links',{}).items():
        for feat,what in uses:
            o=byname.get(feat)
            if o is None: rep.append({'name':feat,'link_failed':(n,what)}); continue
            if isinstance(what,str): o.setExpression(what,f'Cotes.{n}'); continue
            ty,val,way,ex=(*what,None,None)[:4]; hit=0
            for i,c in enumerate(o.Constraints):
                if c.Type==ty and abs(c.Value-val)<1e-6 and (way is None or abs((o.getPoint(c.First,2)-o.getPoint(c.First,1)).dot(V(0,1) if way=='H' else V(1,0)))<1e-6) and c.Driving and (ex or not any(p==f'Constraints[{i}]' for p,_ in o.ExpressionEngine)): o.setExpression(f'Constraints[{i}]',ex or f'Cotes.{n}'); hit+=1
            if not hit: rep.append({'name':feat,'link_failed':(n,what)})
    for o in doc.Objects:
        if o.TypeId.startswith(('Sketcher','PartDesign')) and o is not body and o is not body.Tip: o.Visibility=False
        if o.TypeId=='App::Origin': o.Visibility=False
    doc.recompute(); body.Visibility=True
    if body.Tip: body.Tip.Visibility=True
    doc.saveAs(out if not bad else out.replace('.FCStd','.echec.FCStd'))
    return doc,body,rep,steps,bad

def outlines(step,z,z0):
    """letters engraved from a font: their exact outline, read at the bottom of the engraving in the STEP file"""
    def f(r):
        ref=Part.Shape(); ref.read(step); out=[]; seen=[]
        def snap(p):
            w=next((q for q in seen if near(p,q,1e-4)),None)
            if w is None: w=V(round(p.x,7),round(p.y,7),0); seen.append(w)
            return w
        for q in ref.Solids[0].Faces:
            if type(q.Surface).__name__=='Plane' and abs(q.CenterOfMass.z-z)<1e-6 and abs(abs(q.normalAt(0,0).z)-1)<1e-6:
                for e in q.Edges:                                # the two edges that meet get strictly the same end point
                    p,q_=(e.valueAt(t) for t in(e.FirstParameter,e.LastParameter)); vs=[v.Point for v in e.Vertexes]; a,b=(snap(min(vs,key=lambda v:v.distanceToPoint(t))) for t in(p,q_))
                    if type(e.Curve).__name__=='Line': out.append(Part.LineSegment(a,b)); continue
                    if type(e.Curve).__name__=='Circle':         # arc through its middle, ends on the common points
                        m=e.valueAt((e.FirstParameter+e.LastParameter)/2); out.append(Part.Arc(a,V(m.x,m.y),b)); continue
                    c=e.Curve.toBSpline(e.FirstParameter,e.LastParameter); P=[V(p.x,p.y,0) for p in c.getPoles()]; P[0],P[-1]=a,b
                    k=Part.BSplineCurve(); k.buildFromPolesMultsKnots(P,c.getMultiplicities(),c.getKnots(),False,c.Degree,c.getWeights()); out.append(k)
        return out
    return f

def compare(body,step,dz=0):
    ref=Part.Shape(); ref.read(step); a=body.Shape; r=ref.Solids[0]
    if dz: r=r.translated(V(0,0,dz))
    def left(x,y):
        """volume of x outside y; when the boolean cut fails, the same thing from the common volume"""
        try: return round(x.cut(y).Volume,5)
        except Exception: return f'{x.Volume-a.common(r).Volume:.4f} (par volume commun)'
    ba,br=a.optimalBoundingBox(False,False),r.optimalBoundingBox(False,False)
    return {'volume':round(a.Volume,3),'volume_step':round(r.Volume,3),'faces':(len(a.Faces),len(r.Faces)),'aire':(round(a.Area,3),round(r.Area,3)),
            'exces':left(a,r),'manque':left(r,a),'encombrement_ecart':round(max(abs(getattr(ba,k)-getattr(br,k)) for k in('XMin','XMax','YMin','YMax','ZMin','ZMax')),6)}
