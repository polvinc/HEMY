"""Neutral JSON (extract.py) -> native FreeCAD part: constrained sketches, pads, pockets, holes, chamfers, fillets.
Run inside freecadcmd:  build.build(json_path, config, out_path) returns (document, body, report)."""
import json, math, re
import FreeCAD as App, Part, Sketcher
V=App.Vector; EPS=1e-5
C=Sketcher.Constraint
GEOM=['COINCIDENT','CONCENTRIC','HORIZONTAL','VERTICAL','PERPENDICULAR','PARALLEL','TANGENT','EQUAL','MIDPOINT','SYMMETRIC']
DIMS=['DIAMETER','RADIUS','LENGTH','DISTANCE','ANGLE']

def fc_expr(e):
    """'(22-5) mm' -> '(22-5) * 1 mm'"""
    return re.sub(r'(?<=[\d)])\s*\*?\s*(mm|deg)\b',r' * 1 \1',e)
def near(p,q,t=EPS): return abs(p[0]-q[0])<t and abs(p[1]-q[1])<t
def xy(v): return (v.x,v.y)

class SketchBuilder:
    def __init__(s,body,data,label,prev,report,keep=None,solid=None,to_root=()):
        s.d,s.prev,s.rep=data,prev,report
        s.o=o=body.newObject('Sketcher::SketchObject','Esquisse'); o.Label=label; o.Label2='Onshape: '+data['name']
        s.report={'name':label,'dropped':[],'ref_dims':[],'failed':[]}; report.append(s.report)
        m=data['matrix']; s.pl=App.Placement(App.Matrix(*m))
        o.AttachmentSupport=[(next(f for f in body.Origin.OriginFeatures if f.Role=='XY_Plane'),'')]; o.MapMode='FlatFace'; o.AttachmentOffset=s.pl
        s.g={}; s.p={}; s.alias={}; s.ext={}; s.start={}
        geo=[g for g in data['geo'] if keep is None or keep(g)]; s.ids={g['id'] for g in geo}
        for g in geo:
            gid=g['id']
            if g['t']=='arc' and g.get('empty'):     # empty arc left by a split: only its points matter
                s.alias[gid]=g; continue
            c=g['constr'] if not solid else not solid(g)
            if g['t']=='line': i=o.addGeometry(Part.LineSegment(V(*g['a']),V(*g['b'])),c); s.p[g['sid']]=(i,1); s.p[g['eid']]=(i,2)
            elif g['t']=='point': i=o.addGeometry(Part.Point(V(*g['p'])),True); s.p[gid]=(i,1)
            else:
                k=Part.Circle(V(*g['c']),V(0,0,1),g['r'])
                if g['t']=='arc':
                    a,b=(g['a1'],g['a0']) if g['cw'] else (g['a0'],g['a1'])
                    while b<a: b+=2*math.pi
                    k=Part.ArcOfCircle(k,a,b)
                i=o.addGeometry(k,c); s.p[gid+'.center']=(i,3)
                if g['t']=='arc': s.p[g['sid']]=(i,2 if g['cw'] else 1); s.p[g['eid']]=(i,1 if g['cw'] else 2)
            s.g[gid]=i; s.start[i]=g
        for gid,g in s.alias.items():                            # points of an empty arc -> the points they coincide with
            for pid in (g['sid'],g['eid']):
                for c in data['cons']:
                    if c['t']=='COINCIDENT' and pid in c['loc']:
                        other=[l for l in c['loc'] if l!=pid]
                        if other and other[0] in s.p: s.p[pid]=s.p[other[0]]
            for pid in (g['sid'],g['eid']): s.p.setdefault(pid,s.p.get(g['sid']) or s.p.get(g['eid']))
        for pid in to_root: s.p[pid]=(-1,1)
        s.constrain()
    # ---- helpers
    def pt(s,r): return s.o.getPoint(*r)
    def where(s,l):
        if l in s.p: return ('pt',)+s.p[l]
        if l in s.g: return ('cv',s.g[l],0)
        return None
    def kind(s,i):
        if i in(-1,-2): return 'line'
        g=s.o.Geometry[i] if i>=0 else s.o.ExternalGeo[-i-1]
        return {'LineSegment':'line','Circle':'circ','ArcOfCircle':'circ','Point':'point'}[type(g).__name__]
    def add(s,con,tag,dim=None):
        """add one constraint; keep it only when it brings something and moves nothing"""
        o=s.o
        try: i=o.addConstraint(con)
        except Exception as e: s.report['failed'].append(f'{tag}: {e}'); return False
        r=o.solve()
        if r==0 and not o.RedundantConstraints and not o.ConflictingConstraints:
            if dim: o.setExpression(f'Constraints[{i}]',fc_expr(dim)) if re.search(r'\d\s*[-+/]\s*\d',dim) else None
            s.last=i; return True
        o.delConstraint(i); o.solve()
        (s.report['ref_dims'] if dim else s.report['dropped']).append(f'{tag} ({r})'); return False
    def external(s,t,at=None):
        """use the matching line, circle or point of an earlier sketch (stable names), never a face or edge of the solid"""
        if abs(abs(s.d['matrix'][10])-1)>1e-9: return None       # plane not parallel to XY: no earlier sketch to lean on
        if t['id']=='IB': return ('pt',-1,1)
        P=(lambda q:(q[0],q[1]))
        if at is not None: g=s.pl.multVec(at); tgt=('pt',xy(g))
        elif t.get('kind')=='vertex': tgt=('pt',P(t['a']))
        elif t.get('kind')=='edge':
            tgt=('pt',P(t['a'])) if near(t['a'],t['b']) and not t.get('r') else ('circ',P(t['c'])) if t.get('r') else ('line',P(t['a']),P(t['b']))
        else: return None
        key=str(tgt)
        if key in s.ext: return s.ext[key]
        if tgt[0]=='pt' and near(tgt[1],(0,0)): return ('pt',-1,1)
        for sk in reversed(s.prev):
            sh=sk.Shape
            for n,e in enumerate(sh.Edges,1):
                c=e.Curve
                if tgt[0]=='line' and c.TypeId=='Part::GeomLine':
                    f=lambda q:App.Vector(q[0],q[1],e.Vertexes[0].Z).distanceToLine(e.Vertexes[0].Point,c.Direction)
                    if f(tgt[1])<EPS and f(tgt[2])<EPS: return s.link(key,sk,f'Edge{n}','cv',0)
                if tgt[0] in('circ','pt') and c.TypeId=='Part::GeomCircle' and near(xy(c.Center),tgt[1]): return s.link(key,sk,f'Edge{n}','pt',3)
            if tgt[0]=='pt':
                for n,v in enumerate(sh.Vertexes,1):
                    if near((v.X,v.Y),tgt[1]): return s.link(key,sk,f'Vertex{n}','pt',1)
        return None
    def link(s,key,sk,sub,k,pos):
        s.o.addExternal(sk.Name,sub); s.ext[key]=(k,-len(s.o.ExternalGeo),pos); return s.ext[key]
    # ---- constraints
    def constrain(s):
        cons=[c for c in s.d['cons'] if ('PATTERN' in c['t'] and any(l in s.g for l in c['loc'])) or all(l in s.p or l in s.g or l in s.alias for l in c['loc'])]
        ends={}                                                  # shared end points, for end-to-end tangency
        for c in cons:
            if c['t']=='COINCIDENT' and len(c['loc'])==2 and all(l in s.p and s.p[l][1] in(1,2) for l in c['loc']):
                a,b=s.p[c['loc'][0]],s.p[c['loc'][1]]; ends[frozenset((a[0],b[0]))]=ends.get(frozenset((a[0],b[0])),[])+[(a,b)]
        order={t:i for i,t in enumerate(GEOM+DIMS+['CIRCULAR_PATTERN'])}
        tang=[c for c in cons if c['t']=='TANGENT']; done=set()
        for c in tang:                                           # tangency at a common end point also gives the coincidence
            k=frozenset(s.g[l] for l in c['loc'] if l in s.g)
            for a,b in ends.get(k,[])[:1]:
                if (k not in done) and s.add(C('Tangent',a[0],a[1],b[0],b[1]),'TANGENT '+' '.join(c['loc'])): done.add(k); c['done']=True; ends[k].pop(0)
        def rank(c):
            n=sum(l in s.g for l in c['loc'])                    # curves among the operands
            if c['t']=='COINCIDENT' and len(c['loc'])==2 and n: return .5 if n==1 else order['SYMMETRIC']+.5
            return order.get(c['t'],99)
        for c in cons:                                           # tangent at the very end of a line or arc: one constraint for both facts
            if c['t']!='TANGENT' or c.get('done') or len(c['loc'])!=2: continue
            for k in cons:
                if k['t']!='COINCIDENT' or k.get('done') or len(k['loc'])!=2: continue
                pt=[l for l in k['loc'] if l in s.p and s.p[l][1] in(1,2)]; cv=[l for l in k['loc'] if l in s.g and l in c['loc']]
                if len(pt)==1 and len(cv)==1 and s.p[pt[0]][0]==s.g[[l for l in c['loc'] if l!=cv[0]][0]]:
                    if s.add(C('Tangent',s.p[pt[0]][0],s.p[pt[0]][1],s.g[cv[0]]),'TANGENT end '+' '.join(c['loc'])): c['done']=k['done']=True
                    break
        for c in sorted(cons,key=rank):                          # points first, then trimmed curves lying on each other, then dimensions
            if not c.get('done') and s.one(c): c['done']=True
        if s.o.DoF:                                              # second chance for what looked redundant too early
            n,m=len(s.report['dropped']),len(s.report['ref_dims'])
            for c in sorted(cons,key=rank):
                if not c.get('done') and s.o.DoF and s.one(c): c['done']=True
            s.report['dropped']=s.report['dropped'][:n]; s.report['ref_dims']=s.report['ref_dims'][:m]
        s.o.solve()
        worst=0
        for i,g in s.start.items():
            n=s.o.Geometry[i]
            if g['t']=='line': worst=max(worst,n.StartPoint.distanceToPoint(V(*g['a'])),n.EndPoint.distanceToPoint(V(*g['b'])))
            elif g['t']!='point': worst=max(worst,n.Center.distanceToPoint(V(*g['c'])),abs(n.Radius-g['r']))
        s.report|={'geo':s.o.GeometryCount,'cons':s.o.ConstraintCount,'dof':s.o.DoF,'free':[(i,s.start.get(i,{}).get('id','?')[-12:],p) for i,p in s.o.getGeometryWithDependentParameters()][:14] if s.o.DoF else [],'moved_mm':round(worst,7)}
    def one(s,c):
        t=c['t']; tag=t+' '+' '.join(l[-14:] for l in c['loc'])+(' ext' if c['ext'] else ''); v=c.get('val'); ex=c.get('expr')
        if t=='CIRCULAR_PATTERN': return s.pattern(c)
        R=[s.where(l) for l in c['loc']]
        if any(r is None for r in R): return s.report['failed'].append(tag+': lost entity')
        if t=='CIRCULAR_PATTERN': return s.pattern(c)
        for e in c['ext']:
            at=s.pt(R[0][1:]) if t in('COINCIDENT','CONCENTRIC') and R and R[0][0]=='pt' and not(e.get('kind')=='edge' and not e.get('r') and not near(e['a'],e['b'])) else None
            x=s.external(e,at)
            if x is None and e['id']!='IB' and 'kind' not in e:  # default plane seen as a line: pick the sketch axis that fits
                x=('cv',-1,0)
                if t=='DISTANCE' and abs(abs(s.edge_y(R[0]))-v)>EPS: x=('cv',-2,0)
            if x is None and t in('MIDPOINT','COINCIDENT','CONCENTRIC') and R[0][0]=='pt':   # replaced by two plain dimensions from the origin
                q=s.pt(R[0][1:]); i,k=R[0][1:]
                for n,w,ax in(('DistanceX',q.x,-2),('DistanceY',q.y,-1)):
                    if abs(w)<EPS: s.add(C('PointOnObject',i,k,ax),tag)
                    else: s.add(C(n,-1,1,i,k,w) if w>0 else C(n,i,k,-1,1,-w),tag)
                s.report.setdefault('ext_as_dims',[]).append(tag); continue
            if x is None: return s.report['failed'].append(tag+f': external {e["id"]} not found')
            R.append(x)
        if len(R)==1 and R[0][0]=='pt' and t in('MIDPOINT','COINCIDENT','CONCENTRIC'): return True
        P=[r for r in R if r[0]=='pt']; K=[r for r in R if r[0]=='cv']
        if t in('COINCIDENT','CONCENTRIC'):
            if len(P)==2: return P[0][1:]==P[1][1:] or s.add(C('Coincident',P[0][1],P[0][2],P[1][1],P[1][2]),tag)
            if len(P)==1: return s.add(C('PointOnObject',P[0][1],P[0][2],K[0][1]),tag)
            if s.kind(K[0][1])=='line': return s.add(C('Tangent',K[0][1],K[1][1]),tag)
            s.add(C('Coincident',K[0][1],3,K[1][1],3),tag); return t=='CONCENTRIC' or s.add(C('Equal',K[0][1],K[1][1]),tag)
        if t in('HORIZONTAL','VERTICAL'):
            n=t.capitalize(); return s.add(C(n,K[0][1]) if K else C(n,P[0][1],P[0][2],P[1][1],P[1][2]),tag)
        if t in('PERPENDICULAR','PARALLEL','TANGENT','EQUAL'): return s.add(C(t.capitalize(),K[0][1],K[1][1]),tag)
        if t=='MIDPOINT':
            if len(P)==3: return s.add(C('Symmetric',P[1][1],P[1][2],P[2][1],P[2][2],P[0][1],P[0][2]),tag)
            return s.add(C('Symmetric',K[0][1],1,K[0][1],2,P[0][1],P[0][2]),tag)
        if t=='DIAMETER': return s.add(C('Diameter',K[0][1],v),tag,ex)
        if t=='RADIUS': return s.add(C('Radius',K[0][1],v),tag,ex)
        if t=='LENGTH': return s.add(C('Distance',K[0][1],v),tag,ex)
        if t=='DISTANCE':
            d=c['opt'].get('direction')
            if len(P)==2:
                if d=='MINIMUM': return s.add(C('Distance',P[0][1],P[0][2],P[1][1],P[1][2],v),tag,ex)
                a,b=s.pt(P[0][1:]),s.pt(P[1][1:]); n,w=('DistanceX',b.x-a.x) if d=='HORIZONTAL' else ('DistanceY',b.y-a.y)
                if w<0: P.reverse()
                return s.add(C(n,P[0][1],P[0][2],P[1][1],P[1][2],v),tag,ex)
            if len(P)==1: return s.add(C('Distance',P[0][1],P[0][2],K[0][1],v),tag,ex)
            if s.kind(K[0][1])=='line' and s.kind(K[1][1])=='line':
                if K[0][1]<0: K.reverse()
                return s.add(C('Distance',K[0][1],1,K[1][1],v),tag,ex)
            return s.add(C('Distance',K[0][1],K[1][1],v),tag,ex)
        if t=='ANGLE':
            def dirv(i,p):
                if i in(-1,-2): d=V(1,0) if i==-1 else V(0,1)
                else: g=s.o.Geometry[i] if i>=0 else s.o.ExternalGeo[-i-1]; d=g.EndPoint-g.StartPoint
                return d if p==1 else d*-1
            for a,b in((K[0][1],K[1][1]),(K[1][1],K[0][1])):
                for p in(1,2):
                    for q in(1,2):
                        x,y=dirv(a,p),dirv(b,q); w=(math.atan2(y.y,y.x)-math.atan2(x.y,x.x))%(2*math.pi)
                        if abs(w-v)<1e-6: return s.add(C('Angle',a,p,b,q,v),tag,ex)
            return s.report['failed'].append(tag+': angle not found')
        s.report['failed'].append(tag+': type not handled')
    def edge_y(s,r): return (s.pt((r[1],1)) if r[0]=='cv' else s.pt(r[1:])).y
    def pattern(s,c):
        """circular pattern -> equal circles on construction spokes at 360/n"""
        o=s.o; n=int(float(c['opt']['patternc1'])); ids=[l for l in c['loc'] if l in s.g and s.start[s.g[l]]['t']=='circle' and re.search(r'\.0\.\d+\.0$',l)]
        ids=sorted(dict.fromkeys(ids),key=lambda l:int(l.split('.')[-2])); prev=None
        ring=[r for r in (s.g.get(l) for k in s.d['cons'] if k['t']=='COINCIDENT' for l in k['loc']) if r is not None and s.kind(r)=='circ' and any(abs(s.pt((s.g[ids[0]],3)).Length-s.start[r]['r'])<EPS for _ in (0,))]
        for l in ids:
            i=s.g[l]; ctr=o.getPoint(i,3); spoke=None
            for j,g in enumerate(o.Geometry):
                if type(g).__name__=='LineSegment' and any((a-V(0,0)).Length<EPS and (b-ctr).Length<EPS for a,b in((g.StartPoint,g.EndPoint),(g.EndPoint,g.StartPoint))): spoke=j
            if spoke is None:
                spoke=o.addGeometry(Part.LineSegment(V(0,0),ctr),True); s.add(C('Coincident',spoke,1,-1,1),'spoke'); s.add(C('Coincident',spoke,2,i,3),'spoke')
            if ring: s.add(C('PointOnObject',i,3,ring[0]),'pattern ring')
            if prev:
                s.add(C('Equal',prev[0],i),'pattern equal')
                p=1 if o.getPoint(prev[1],1).Length<EPS else 2; q=1 if o.getPoint(spoke,1).Length<EPS else 2
                s.add(C('Angle',prev[1],p,spoke,q,2*math.pi/n),'pattern angle')
            prev=(i,spoke)

def find_edges(shape,wanted):
    names,miss=[],[]
    for w in wanted:
        hit=None
        for n,e in enumerate(shape.Edges,1):
            if len(e.Vertexes)==1 and w.get('r'): ok=(e.Curve.TypeId=='Part::GeomCircle' and (e.Curve.Center-V(*w['a'])).Length>0 and abs(e.Curve.Radius-w['r'])<1e-3 and abs(e.Curve.Center.z-w['a'][2])<1e-3 and near(xy(e.Curve.Center),w['c'],1e-3))
            else: ok=(e.valueAt((e.FirstParameter+e.LastParameter)/2)-V(*w['m'])).Length<1e-3
            if ok: hit=n; break
        (names.append(f'Edge{hit}') if hit else miss.append(w))
    return names,miss

def build(src,cfg,out,scope=None):
    data=json.load(open(src)); doc=App.newDocument(cfg['doc']); doc.Label=cfg['title']; rep=[]
    var=doc.addObject('App::VarSet','Cotes'); var.Label='Cotes'
    for n,(val,desc) in cfg['vars'].items(): var.addProperty('App::PropertyLength',n,'Cotes principales',desc); setattr(var,n,val)
    body=doc.addObject('PartDesign::Body','Corps'); body.Label=cfg['title']; sk={}; order=[]; L=cfg['labels']; thick=None
    def finish(f,what):
        doc.recompute()
        if 'Invalid' in f.State or not body.Shape.isValid(): print('ORDER',order); [print(json.dumps(r,ensure_ascii=False)[:1500]) for r in rep]; doc.saveAs(out.replace('.FCStd','.echec.FCStd')); raise RuntimeError(f'{what}: {f.State} {f.getStatusString()} base={getattr(f,"Base",None)}')
        order.append((what,round(body.Shape.Volume,3)))
    for r in data:
        if r['suppressed'] or r['name'] in cfg.get('skip',()): continue
        if scope and r['type'] in('extrude','hole') and r['scope'] and scope not in r['scope']: continue
        if r['type']=='newSketch':
            split=cfg.get('split',{}).get(r['name'])
            b=SketchBuilder(body,r,L[r['name']],[s.o for s in sk.values()],rep,keep=(lambda g:not g['constr']) if split else None); sk[r['id']]=b
            z=r['matrix'][11]
            if thick and abs(z-thick.Length.Value)<EPS and abs(abs(r['matrix'][10])-1)<1e-9: b.o.setExpression('AttachmentOffset.Base.z',f'{thick.Name}.Length')
            doc.recompute()
        elif r['type']=='extrude':
            new=r['operationType']=='NEW'; f=body.newObject('PartDesign::'+('Pad' if new else 'Pocket'),'Extrusion' if new else 'Enlevement'); s=sk[r['sketch'][0]].o
            f.Label=L[r['name']]; f.Label2='Onshape: '+r['name']; f.Profile=s; f.Reversed=bool(r.get('oppositeDirection'))==new
            if r['name'] in cfg.get('overlap',()): s.MakeInternals=True; doc.recompute(); f.Profile=(s,[f'InternalFace{i+1}' for i in range(len(s.InternalShape.Faces))])
            if r['endBound']=='THROUGH_ALL': f.Type='ThroughAll'
            else: f.Length=r['depth_v']
            finish(f,f.Label); thick=thick or f
        elif r['type']=='hole':
            src_s=next(x for x in data if x['name']==cfg['holes'][r['name']]['sketch']); cc=cfg['holes'][r['name']]
            b=SketchBuilder(body,src_s,cc['sketch_label'],[],rep,keep=lambda g:g['constr'],solid=lambda g:g['t']=='circle' and abs(g['r']-cc['r'])<EPS,to_root=cc['to_root']); b.o.Label2='Onshape: Sketch 1 (constructions)'; doc.recompute(); sk['hole']=b
            f=body.newObject('PartDesign::Hole','Percage'); f.Label=L[r['name']]; f.Label2='Onshape: hole'; f.Profile=b.o; f.ThreadType='None'; f.DepthType='ThroughAll'; f.Diameter=r['holeDiameterV2_v']; f.Reversed=True
            finish(f,f.Label)
        elif r['type'] in('chamfer','fillet'):
            base=body.Tip; want=[e for e in r['edges'] if not scope or e['body']==scope]; names,miss=find_edges(base.Shape,want)
            if miss: rep.append({'name':r['name'],'missing_edges':[m['m'] for m in miss]})
            f=body.newObject('PartDesign::'+r['type'].capitalize(),'Chanfrein' if r['type']=='chamfer' else 'Conge'); f.Label=L[r['name']]; f.Label2='Onshape: '+r['name']; f.Base=(base,names)
            if r['type']=='chamfer': f.Size=r['width_v']
            else: f.Radius=r['radius_v']
            finish(f,f'{f.Label} ({len(names)}/{len(want)} arêtes)')
    byname={o.Label2.replace('Onshape: ',''):o for o in reversed(doc.Objects) if getattr(o,'Label2','').startswith('Onshape')}
    for n,uses in cfg['links'].items():
        for feat,what in uses:
            o=byname[feat]
            if isinstance(what,str): o.setExpression(what,f'Cotes.{n}'); continue
            ty,val,way=(*what,None)[:3]; hit=0
            for i,c in enumerate(o.Constraints):
                if c.Type==ty and abs(c.Value-val)<1e-6 and (way is None or abs((o.getPoint(c.First,2)-o.getPoint(c.First,1)).dot(V(0,1) if way=='H' else V(1,0)))<1e-6) and c.Driving and not any(p==f'Constraints[{i}]' for p,_ in o.ExpressionEngine): o.setExpression(f'Constraints[{i}]',f'Cotes.{n}'); hit+=1
            if not hit: rep.append({'name':feat,'link_failed':(n,what)})
    for o in doc.Objects:
        if o.TypeId.startswith(('Sketcher','PartDesign')) and o is not body and o is not body.Tip: o.Visibility=False
    doc.recompute(); body.Visibility=True; body.Tip.Visibility=True
    doc.saveAs(out); return doc,body,rep,order

def compare(body,step):
    if not isinstance(step,str): return {'volume':round(body.Shape.Volume,3),'volume_onshape':step}
    ref=Part.Shape(); ref.read(step); a=body.Shape; r=ref.Solids[0]; ba,br=a.optimalBoundingBox(False,False),r.optimalBoundingBox(False,False)
    return {'volume':round(a.Volume,3),'volume_step':round(r.Volume,3),'faces':(len(a.Faces),len(r.Faces)),'aire':(round(a.Area,3),round(r.Area,3)),
            'exces':round(a.cut(r).Volume,5),'manque':round(r.cut(a).Volume,5),'encombrement_ecart':round(max(abs(getattr(ba,k)-getattr(br,k)) for k in('XMin','XMax','YMin','YMax','ZMin','ZMax')),6)}
