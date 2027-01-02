"""Rebuilds the FreeCAD parts of HEMY as SolidCraft parts, with their sketches, dimensions and features.
python3 convert.py <folder of fc_dump.py> [number of a part ...]        TMP=<folder> keeps the command scripts
The volume is compared with FreeCAD after every feature, and the volume, box, faces and centre of mass at the end.
A sketch keeps its dimensions (named after the sketch: s2_d5), its constraints, and its links to the sketches it refers to."""
import json, sys, os, re, math, subprocess, glob, tempfile
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); PARTS=os.path.join(HERE,'..','parts'); CLI=os.environ.get('SOLIDCRAFT','solidcraft-cli')
sys.path.insert(1,os.path.join(HERE,'..','..','freecad','tools'))
from properties import values, home, opened
NONE=-2000; TOL=1e-6
near=lambda a,b,t=1e-5:all(abs(x-y)<t for x,y in zip(a,b))
def num(v): r=repr(round(v,10)+0.0); return r[:-2] if r.endswith('.0') else r
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def column(m,j): return [m[i][j] for i in range(3)]
def clean(v): return [0.0 if abs(x)<1e-12 else (round(x) if abs(x-round(x))<1e-12 else x)+0.0 for x in v]

# Parts that differ a little on purpose: number -> (largest difference of volume, of area, why). MOVE: feature -> the feature it goes in front of.
KNOWN={'A10':(1e-4,1e-3,'the fillet R2.1 is made before the 0.5 mm chamfer: SolidCraft refuses it after'),
       'C10':(1e-4,5e-4,'the chamfers meet in a point at the corners; FreeCAD cuts a small triangle there'),
       'PW-09':(1e-4,2e-4,'the chamfers meet in a point at the corners; FreeCAD cuts a small triangle there'),
       'PL-P04':(1e-4,1e-4,'the same faces; the two programs measure this volume 0.004 % apart'),
       'PL-P20':(1e-4,1e-4,'the same faces; the two programs measure this volume 0.002 % apart'),
       'PL-P25':(1e-4,1e-4,'the same faces; the two programs measure this volume 0.002 % apart'),
       'PW-04':(1e-4,1e-4,'the same faces; the two programs measure this volume 0.008 % apart')}
CLEAR={'SB-31':dict(color='#d6e8f2',opacity=.3)}      # clear plastic: seen through
RESERVED={'floor':'floor_height'}                # names of FreeCAD that are functions in SolidCraft
V21=os.path.join(HERE,'hemy-v2.1.json'); V21=json.load(open(V21)) if os.path.exists(V21) else {}      # HEMY v2.1: colours of the made parts, written by fc_sealed.py
PIECES={'Pocket 30 - bottom of the letters, Ø63.2':9}   # a tool in several pieces: how many there are when this feature comes
MOVE={('A10','Fillet R2.1 - edges'):('Chamfer 0.5 mm - edges',[[-11.420486,-1.35,27.0]])}
class Part:
    def __init__(s,J):
        s.J=J; s.cmd=[]; s.n=0; s.check=[]; s.warn=[]; s.dims=set(); s.byname={}; s.sk={}; s.feat={}; s.pieces=1
    def run(s,c,**p): s.cmd.append(dict(command=c,params=p)); return len(s.cmd)-1
    # ---- expressions
    def expr(s,e):
        """expression of FreeCAD -> expression of SolidCraft"""
        def ref(m):
            o,p=m[1],m[2]
            if s.J.get('varset') and o in s.J['varset']: return RESERVED.get(p,p)
            f=s.feat.get(o)
            if f and p=='Length': return '('+s.size(f,'Length')+')'
            raise ValueError(f'unknown name in {e}')
        t=re.sub(r'([A-Za-z_]\w*)\.([A-Za-z_]\w*)',ref,e); t=re.sub(r'^0 mm \+ ','',t); t=t.replace('-1 * -1 * ','')
        t=re.sub(r' \* 1$','',t); t=re.sub(r'^\(([\w. ]+)\)$',r'\1',t); return t.strip()
    def size(s,f,k,unit=' mm'):
        return s.expr(f['exprs'][k]) if f['exprs'].get(k) else num(f['p'][k])+unit
    # ---- planes
    def plane(s,k):
        P=k['place']; o=clean(column(P,3)); x=clean(column(P,0)); y=clean(column(P,1)); n=clean(column(P,2)); off=k['offset']
        e=k['exprs'].get('AttachmentOffset.Base.z'); inplane=abs(off[0][3])+abs(off[1][3])>1e-9; z=off[2][3]
        d=s.expr(e) if e else num(z)+' mm'; neg=lambda t: num(-z)+' mm' if not e else f'-({t})'
        def at(base): return base if abs(z)<1e-12 and not e else None
        O=lambda name:dict(type='origin',name=name)
        if not inplane:
            if near(x,[1,0,0]) and near(y,[0,1,0]): b=O('XY'); return b if at(1) else dict(type='offset',base=b,distance=d)
            if near(x,[0,1,0]) and near(y,[0,0,1]): b=O('YZ'); return b if at(1) else dict(type='offset',base=b,distance=d)
            if near(x,[1,0,0]) and near(y,[0,0,1]):                                   # XZ plane of FreeCAD: seen from the front
                b=O('XZ'); sup=[0,-1,0]; w=dot(o,[0,1,0]); D=neg(d) if abs(w+z)<1e-9 else d
                return dict(type='flipped',base=b if at(1) else dict(type='offset',base=b,distance=D))
        org=list(o)
        if e:                                                                          # the offset follows its table entry: one world axis
            i=max(range(3),key=lambda i:abs(o[i]-0) if not inplane else -1); sup={'XY':2,'XZ':1,'YZ':0}[k['support'][0][0][:2]]
            sign={'XY':1,'XZ':-1,'YZ':1}[k['support'][0][0][:2]]
            if abs(o[sup]-sign*z)<1e-9: org[sup]=d if sign>0 else f'-({d})'
            else: s.warn.append('offset of a plane kept as a number')
        return dict(type='placed',origin=org,x_dir=x,y_dir=y)
    # ---- sketches
    def sketch(s,f):
        k=f['sketch']; s.n+=1; me=s.n; tag=f's{me}'; pts=[dict(id='origin',pos=[0.0,0.0],fixed=True)]; cur=[]; con=[]; links=[]; par=[]
        cnt=dict(p=0,l=0,c=0,a=0,j=0,k=0,s=0); geo=k['geo']; world=lambda q:[k['place'][i][0]*q[0]+k['place'][i][1]*q[1]+k['place'][i][3] for i in range(3)]
        def nid(t): cnt[t]+=1; return f'{t}{cnt[t]}'
        # points of FreeCAD that are one point: joined ends, tangent ends
        par_={}
        def find(a):
            while par_.setdefault(a,a)!=a: a=par_[a]
            return a
        def key(g,p): return 'O' if g in(-1,-2) and p==1 else (g,1 if g>=0 and geo[g]['t']=='point' else p)
        def join(a,b): a,b=find(a),find(b); par_[b if b!='O' else a]=a if b!='O' else b
        def where(g,p):
            if g in(-1,-2): return [0,0]
            q=geo[g] if g>=0 else k['ext'][-3-g]; return q['a'] if q['t']=='point' else {1:q.get('a'),2:q.get('b'),3:q.get('c')}[p]
        ext_=lambda a:a!='O' and a[0]<=-3
        late=[]
        for c in k['cons']:
            if (c['t']=='Coincident' or c['t'] in('Tangent','Perpendicular')) and c['fp'] and c['sp']:
                a,b=key(c['f'],c['fp']),key(c['s'],c['sp'])
                if ext_(a) or ext_(b): late.append((a,b))
                else: join(a,b)
        P={}
        def point(a,build=False):
            """index of a point of the sketch"""
            if a!='O' and ext_(a): return extpt(a)
            r=find(a)
            if r=='O': return 0
            if r not in P:
                g=a[0]; pts.append(dict(id=nid('p'),pos=[x+0.0 for x in where(*a)],fixed=False)); P[r]=len(pts)-1
            return P[r]
        # curves
        poles={c['f']:c['s'] for c in k['cons'] if c['t']=='InternalAlignment'}      # helpers of a spline: circle or point -> spline
        C={}; fixed=set(c['f'] for c in k['cons'] if c['t']=='Block')
        for i,g in enumerate(geo):
            K=dict(construction=bool(g['k']))
            if i in poles:
                if g['t']=='point':                                                     # an end of the spline
                    h=geo[poles[i]]; j=point((poles[i],1 if near(g['a'],h['a']) else 2)); P[find((i,1))]=j
                continue
            if i in fixed: K['fixed']=True
            if g['t']=='line': cur.append(dict(type='line',id=nid('l'),a=point((i,1)),b=point((i,2)),**K))
            elif g['t']=='circle': cur.append(dict(type='circle',id=nid('c'),c=point((i,3)),r=g['r'],**K))
            elif g['t']=='arc':
                cur.append(dict(type='arc',id=nid('a'),c=point((i,3)),a=point((i,1)),b=point((i,2)),**K))
            elif g['t']=='point':
                q=point((i,1)); 
                if g['k'] and q and not any(z.get('c')==q or z.get('a')==q or z.get('b')==q for z in cur): pts[q]['construction']=True
                continue
            elif g['t']=='spline':
                n=len(g['poles'])
                q=[point((i,1))]
                for x in g['poles'][1:-1]:
                    pts.append(dict(id=nid('p'),pos=x,fixed=i in fixed)); q.append(len(pts)-1)
                    for z,y in poles.items():
                        if y==i and geo[z]['t']=='circle' and near(geo[z]['c'],x): P[find((z,3))]=q[-1]
                q.append(point((i,2)))
                for z,y in poles.items():
                    if y==i and geo[z]['t']=='circle':
                        for w,j in((g['poles'][0],q[0]),(g['poles'][-1],q[-1])):
                            if near(geo[z]['c'],w): P[find((z,3))]=j
                if i in fixed:
                    for j in(q[0],q[-1]): pts[j]['fixed']=True
                kn=[t for t,m in zip(g['knots'],g['mults']) for _ in range(m)]
                plain=len(q)==g['degree']+1 and all(abs(w-1)<1e-12 for w in g['weights'])
                cur.append(dict(type='spline',id=nid('s'),pts=q,control=True,degree=g['degree'],**({} if plain else dict(nurbs=dict(knots=kn,weights=g['weights']))),**K))
            else: raise ValueError('curve '+g['t'])
            C[i]=len(cur)-1
        # axes and geometry of other sketches: links
        E={}; EP={}
        def axis(g):
            if g not in E:
                j=nid('j'); links.append(dict(id=j,kind='project',source=dict(type='sketch_axis',name='x' if g==-1 else 'y')))
                q=[[-100.0,0.0],[100.0,0.0]] if g==-1 else [[0.0,-100.0],[0.0,100.0]]
                for z in q: pts.append(dict(id=nid('p'),pos=z,fixed=True,link=j))
                cur.append(dict(type='line',id=nid('l'),a=len(pts)-2,b=len(pts)-1,construction=True,link=j)); E[g]=len(cur)-1
            return E[g]
        def source(i):
            """what an outside reference points at: a curve or a point of another sketch, else an edge or a corner of the part"""
            g=k['ext'][i]; o,u,at=k['extsrc'][i]
            if o in s.sk:
                B=s.sk[o]; w=B['world']; nrm=column(k['place'],2); org=column(k['place'],3)
                flat=lambda q:(lambda v:[v[0],v[1]])([dot([q[z]-org[z] for z in range(3)],column(k['place'],c)) for c in(0,1)])
                if g['t']=='point':
                    for j,p in enumerate(B['pts']):
                        if near(flat(w(p['pos'])),g['a']): return dict(type='sketch_point',sketch=B['id'],point=p['id'])
                else:
                    for c in B['cur']:
                        if c['type']!=g['t'] : continue
                        if g['t']=='line':
                            a,b=flat(w(B['pts'][c['a']]['pos'])),flat(w(B['pts'][c['b']]['pos']))
                            if near(a+b,g['a']+g['b']) or near(b+a,g['a']+g['b']): return dict(type='sketch_curve',sketch=B['id'],curve=c['id'])
                        else:
                            r=c['r'] if g['t']=='circle' else math.dist(B['pts'][c['c']]['pos'],B['pts'][c['a']]['pos'])
                            if abs(r-g['r'])<1e-5 and near(flat(w(B['pts'][c['c']]['pos'])),g['c']) and (g['t']=='circle' or near(flat(w(B['pts'][c['a']]['pos'])),g['a']) or near(flat(w(B['pts'][c['a']]['pos'])),g['b'])): return dict(type='sketch_curve',sketch=B['id'],curve=c['id'])
                s.warn.append(f'{f["label"]}: outside reference {o}.{u} not found')
            elif at: return dict(type='vertex' if g['t']=='point' else 'edge',at=at,body=s.body)
            return None
        def extcurve(g):
            if g in E: return E[g]
            i=-3-g; q=k['ext'][i]; S=source(i); L={}
            if S: L=dict(link=nid('j')); links.append(dict(id=L['link'],kind='project',source=S))
            else: s.warn.append(f'{f["label"]}: edge of the part taken as a fixed line'); 
            def P_(z): pts.append(dict(id=nid('p'),pos=[v+0.0 for v in z],fixed=True,**L)); return len(pts)-1
            if q['t']=='line': cur.append(dict(type='line',id=nid('l'),a=P_(q['a']),b=P_(q['b']),construction=True,**L))
            elif q['t']=='circle': cur.append(dict(type='circle',id=nid('c'),c=P_(q['c']),r=q['r'],construction=True,**L, **({} if S else dict(fixed=True))))
            elif q['t']=='arc': cur.append(dict(type='arc',id=nid('a'),c=P_(q['c']),a=P_(q['a']),b=P_(q['b']),construction=True,**L))
            E[g]=len(cur)-1; return E[g]
        def extpt(a):
            g,p=a; q=k['ext'][-3-g]
            if q['t']=='point':
                if g not in EP:
                    S=source(-3-g); L={}
                    if S: L=dict(link=nid('j')); links.append(dict(id=L['link'],kind='project',source=S))
                    else: s.warn.append(f'{f["label"]}: corner of the part taken as a fixed point')
                    pts.append(dict(id=nid('p'),pos=[v+0.0 for v in q['a']],fixed=True,construction=True,**L)); EP[g]=len(pts)-1
                return EP[g]
            c=cur[extcurve(g)]
            if p==3: return c['c']
            t=q['a'] if p==1 else q['b']; return min((c['a'],c['b']),key=lambda i:math.dist(pts[i]['pos'],t))
        def curve(g): return C[g] if g>=0 else axis(g) if g>-3 else extcurve(g)
        def add(t,**a): con.append(dict(id=nid('k'),type=t,**a)); return con[-1]
        def dim(src,t,v,e,ang=False,**a):
            nm=f'{tag}_d{len(par)+1}'; x=e if e else num(math.degrees(v) if ang else v)+(' deg' if ang else ' mm')
            par.append(dict(name=nm,expression=x,unit='deg' if ang else 'mm',**(dict(comment=src["name"]) if src["name"] else {}))); add(t,param=nm,value=v,**a)
        for a,b in late:
            a,b=(a,b) if ext_(b) else (b,a); i,j=point(a),point(b)
            if i==0 or i==j: continue
            add('coincident',p=i,q=j)
        line=lambda g:(g in(-1,-2)) or (geo[g] if g>=0 else k['ext'][-3-g])['t']=='line'
        for c in k['cons']:
            t,F,S,H=c['t'],c['f'],c['s'],c['h']
            if not c['on'] or t in('Coincident','Block','InternalAlignment','Weight','Text') or (t=='Equal' and F in poles): continue
            e=s.expr(c['e']) if c.get('e') else None; v=c.get('v')
            if t in('Horizontal','Vertical'):
                if c['fp']: add('horizontal_points' if t=='Horizontal' else 'vertical_points',p=point(key(F,c['fp'])),q=point(key(S,c['sp'])))
                else: add(t.lower(),l=curve(F))
            elif t=='PointOnObject':
                p=point(key(F,c['fp']))
                if S==-1: add('horizontal_points',p=p,q=0)
                elif S==-2: add('vertical_points',p=p,q=0)
                else: add('point_on_curve',p=p,c=curve(S))
            elif t in('Parallel','Perpendicular') and S in(-1,-2): add('horizontal' if (t=='Parallel')==(S==-1) else 'vertical',l=curve(F))
            elif t in('Parallel','Perpendicular','Equal'): add(t.lower(),a=curve(F),b=curve(S))
            elif t=='Tangent':
                if c['fp'] and not c['sp']: add('point_on_curve',p=point(key(F,c['fp'])),c=curve(S))
                if line(F) and line(S): add('parallel' if c['sp'] else 'collinear',a=curve(F),b=curve(S))
                else: add('tangent',a=curve(F),b=curve(S))
            elif t=='Symmetric':
                p,q=point(key(F,c['fp'])),point(key(S,c['sp']))
                if c['hp']:
                    m=point(key(H,c['hp'])); L=next((i for i,z in enumerate(cur) if z['type']=='line' and {z['a'],z['b']}=={p,q}),None)
                    if L is None: cur.append(dict(type='line',id=nid('l'),a=p,b=q,construction=True)); L=len(cur)-1
                    add('midpoint',p=m,l=L)
                else: add('symmetric',p=p,q=q,l=curve(H))
            elif t in('Radius','Diameter'): dim(c,t.lower(),v,e,c=curve(F))
            elif t in('DistanceX','DistanceY'):
                a,b=key(F,c['fp']),key(S,c['sp']); u=0 if t=='DistanceX' else 1; r=where(S,c['sp'])[u]-where(F,c['fp'])[u]
                if abs(abs(r)-abs(v))>1e-4: s.warn.append(f'{f["label"]}: {t} {v} measures {r}')
                p,q=point(a),point(b)
                if r<0: p,q=q,p
                if v<0: v=-v; e=f'-({e})' if e else None
                if abs(v)<1e-12 and not e: add('vertical_points' if u==0 else 'horizontal_points',p=p,q=q)
                else: dim(c,'distance_x' if u==0 else 'distance_y',v,e,p=p,q=q)
            elif t=='Distance':
                if v<0: v=-v; e=f'-({e})' if e else None
                if S==NONE: dim(c,'length',v,e,l=curve(F))
                elif c['fp'] and c['sp']: dim(c,'distance',v,e,p=point(key(F,c['fp'])),q=point(key(S,c['sp'])))
                elif c['fp'] and line(S): dim(c,'point_line_distance',v,e,p=point(key(F,c['fp'])),l=curve(S))
                elif not c['fp']:
                    A,B=[geo[g] if g>=0 else k['ext'][-3-g] for g in(F,S)]
                    if 'line' in(A['t'],B['t']): raise ValueError('distance line to circle')
                    d=math.dist(A['c'],B['c']); ra,rb=A['r'],B['r']
                    m=[('apart',d-ra-rb),('crossing',ra+rb-d),('nested',abs(ra-rb)-d),('overall',d+ra+rb),('far_a',d+ra-rb),('far_b',d-ra+rb)]
                    w=[n for n,x in m if abs(x-v)<1e-5]
                    if not w: s.warn.append(f'{f["label"]}: distance between circles {v}: {m}'); continue
                    if d<1e-9 and w[0]=='nested' and cur[curve(F)].get('c')==cur[curve(S)].get('c'):       # same centre: a gap between two radii
                        pass
                    dim(c,'circle_circle_distance',v,e,a=curve(F),b=curve(S),**({} if w[0]=='apart' else dict(circles=w[0])))
                else:
                    A=geo[S] if S>=0 else k['ext'][-3-S]; d=math.dist(where(F,c['fp']),A['c']); w=[z for z,x in((dict(),d-A['r']),(dict(inside=True),A['r']-d),(dict(far=True),d+A['r'])) if abs(x-v)<1e-5]
                    if not w: s.warn.append(f'{f["label"]}: distance point to circle {v}: {d} {A["r"]}'); continue
                    dim(c,'point_circle_distance',v,e,p=point(key(F,c['fp'])),c=curve(S),**w[0])
            elif t=='Angle':
                def way(g,p):
                    if g in(-1,-2): w=-1 if p==2 else 1; return ([w,0] if g==-1 else [0,w]),w
                    q=geo[g] if g>=0 else k['ext'][-3-g]; z=cur[curve(g)]; a,b=pts[z['a']]['pos'],pts[z['b']]['pos']; d=[b[0]-a[0],b[1]-a[1]]
                    r=[q['b'][0]-q['a'][0],q['b'][1]-q['a'][1]]; r=[-x for x in r] if p==2 else r; return r,1 if d[0]*r[0]+d[1]*r[1]>0 else -1
                (a,i),(b,j)=way(F,c['fp']),way(S,c['sp']); r=math.atan2(a[0]*b[1]-a[1]*b[0],a[0]*b[0]+a[1]*b[1]); A,B=F,S
                if abs(math.remainder(r-v,2*math.pi))>1e-5:
                    if abs(math.remainder(r+v,2*math.pi))<1e-5: A,B,i,j=S,F,j,i
                    else: s.warn.append(f'{f["label"]}: angle {math.degrees(v)} measures {math.degrees(r)}')
                if v<0: A,B=B,A; v=-v; e=f'-({e})' if e else None
                dim(c,'angle',v,e,True,a=curve(A),b=curve(B),**(dict(flip=True) if i*j<0 else {}))
            else: raise ValueError('constraint '+t)
        if any(c['t']=='Text' and c['on'] for c in k['cons']):   # letters: only their outline comes over, so it stays where it is
            for x in pts: x['fixed']=True
        counters={x:y for x,y in cnt.items() if y}
        sk=dict(points=pts,curves=cur,constraints=con,counters=counters); 
        if links: sk['links']=links
        s.run('timeline.add',feature=dict(type='sketch',id=me,name=f['label'],plane=s.plane(k),suppressed=False,sketch=sk),params=par)
        s.sk[f['name']]=dict(id=me,label=f['label'],pts=pts,cur=cur,world=world,k=k,C=C,point=point,geo=geo)
    # ---- features
    def way(s,f,S):
        n=column(S['k']['place'],2); d=f['p']['Direction']; w=dot(n,d)
        if abs(abs(w)-1)>1e-6: s.warn.append(f'{f["label"]}: slanted extrusion')
        return 'positive' if (w>0)!=bool(f['p'].get('Reversed')) else 'negative'
    def extrude(s,f):
        p=f['p']; S=s.sk[p['Profile'][0]['obj']]; cut=f['type']=='Pocket'; q=dict(sketch=S['label'],name=f['label'])
        q['operation']='cut' if cut else 'join' if s.solid else 'new'
        if not s.solid: q['body_name']=s.body
        else: q['targets']=[s.body]+[f'{s.body} ({i})' for i in range(2,s.pieces+1)]
        R=[r for r in f.get('regions',[]) if not isinstance(r,str)]
        if R: q['profiles']=[dict(point=r[:2]) for r in R]; q['exact_regions']=True
        q['direction']=s.way(f,S); sym=p['SideType']=='Symmetric'
        if sym: q['direction']='symmetric'
        if p['Type']=='ThroughAll': q['through_all']=True
        elif p['Type']=='UpToFace':
            u=f['UpToFace']; q['to']=u['p'] if 'p' in u else dict(plane=u['obj'][:2])
        else: q['distance']=s.size(f,'Length')
        if p['SideType']=='Two sides':
            if p['Type2']=='ThroughAll': q['through_all2']=True
            else: q['distance2']=s.size(f,'Length2')
        if p['TaperAngle']: q['taper']=s.size(f,'TaperAngle',' deg'); q['corner']='preserve_curvature'
        s.solidf('solid.extrude',f,q)
    def hole(s,f):
        p=f['p']; S=s.sk[p['Profile'][0]['obj']]; q=dict(sketch=S['label'],name=f['label']); ids=[]
        for i,g in enumerate(S['geo']):
            if g['k'] or g['t'] not in('circle','point','arc'): continue
            j=S['point']((i,1 if g['t']=='point' else 3)); n=S['pts'][j]['id']
            if n not in ids: ids.append(n)
        q['points']=ids; q['diameter']=s.size(f,'Diameter')
        if p['Threaded']:
            m=re.match(r'(M[\d.]+)x([\d.]+)',p['ThreadSize']); coarse={'M2':'0.4','M2.5':'0.45','M3':'0.5','M4':'0.7','M5':'0.8','M6':'1','M8':'1.25','M10':'1.5','M12':'1.75'}
            q['thread']=m[1] if coarse.get(m[1])==num(float(m[2])) else f'{m[1]}x{m[2]}'
            if p['ThreadDepthType']=='Dimension': q['thread_depth']=s.size(f,'ThreadDepth')
        if p['DepthType']!='ThroughAll': q['depth']=s.size(f,'Depth')
        ty='simple'
        if p['DrillPoint']=='Angled': ty='drilled'; q['tip_angle']=num(p['DrillPointAngle'])+' deg'
        if p['HoleCutType']=='Counterbore': ty='counterbore'; q['cb_diameter']=s.size(f,'HoleCutDiameter'); q['cb_depth']=s.size(f,'HoleCutDepth')
        if p['HoleCutType']=='Countersink': ty='countersink'; q['cs_diameter']=s.size(f,'HoleCutDiameter'); q['cs_angle']=num(p['HoleCutCountersinkAngle'])+' deg'
        q['type']=ty
        q['flip_']=p['Reversed']; q.pop('flip_'); s.solidf('solid.hole',f,q)
    def solidf(s,c,f,q):
        s.n+=1; s.run(c,**q); s.solid=True; i=s.run('inspect.measure'); s.check.append((i,f)); s.feat[f['name']]=f
    def pick(s,f):
        p=f['p']; e=[x['p'] for x in f['picks'] if 'p' in x]; faces=[x for x in f['picks'] if 'face' in x]
        for x in faces: e+=[y['p'] for y in x['edges']]
        if f['type']=='Fillet': s.solidf('solid.fillet',f,dict(edges=e,radius=s.size(f,'Radius'),name=f['label']))
        else:
            q=dict(edges=e,distance=s.size(f,'Size'),name=f['label'],**({} if f.get('chain',True) else dict(tangent_chain=False)))
            if p['ChamferType']=='Distance and Angle': q['angle']=s.size(f,'Angle',' deg'); q['flip']=bool(p.get('FlipDirection'))
            if p['ChamferType']=='Two distances': q['distance2']=s.size(f,'Size2')
            s.solidf('solid.chamfer',f,q)
    def axis(s,r):
        o,u=r[0]['obj'],r[1][0] if r[1] else ''
        if o in s.sk:
            K=s.sk[o]['k']; j={'H_Axis':0,'V_Axis':1,'N_Axis':2}[u]; return column(K['place'],3),clean(column(K['place'],j))
        return [0.0,0.0,0.0],{'X':[1.0,0.0,0.0],'Y':[0.0,1.0,0.0],'Z':[0.0,0.0,1.0]}[o[0]]
    def feature(s,f):
        t=f['type']; p=f.get('p',{})
        if p.get('Suppressed'): s.warn.append('suppressed '+f['label']); return
        if t=='SketchObject': return s.sketch(f)
        if t in('Pad','Pocket'): return s.extrude(f)
        if t=='Hole': return s.hole(f)
        if t in('Fillet','Chamfer'): return s.pick(f)
        name=dict(name=f['label'])
        if t in('Revolution','Groove'):
            S=s.sk[p['Profile'][0]['obj']]; o,d=s.axis(p['ReferenceAxis']); q=dict(sketch=S['label'],axis=dict(origin=o,dir=d),operation='cut' if t=='Groove' else 'join' if s.solid else 'new',**name)
            if s.solid: q['targets']=[s.body]
            else: q['body_name']=s.body
            if abs(p['Angle']-360)>1e-9: q['angle']=s.size(f,'Angle',' deg')
            return s.solidf('solid.revolve',f,q)
        if t=='Mirrored':
            pl=p['MirrorPlane'][0]['obj'][:2]
            if p['TransformMode']=='Whole shape': return s.solidf('solid.mirror',f,dict(bodies=[s.body],combine=True,plane=pl,**name))
            return s.solidf('solid.mirror',f,dict(features=[s.feat[x['obj']]['label'] for x in p['Originals']],plane=pl,**name))
        if t=='PolarPattern':
            o,d=s.axis(p['Axis']); return s.solidf('solid.pattern.circular',f,dict(features=[s.feat[x['obj']]['label'] for x in p['Originals']],axis=dict(origin=o,dir=d),count=s.size(f,'Occurrences',''),**name))
        if t=='LinearPattern':
            o,d=s.axis(p['Direction']); d=[-x for x in d] if p['Reversed'] else d; n=p['Occurrences']
            return s.solidf('solid.pattern.rectangular',f,dict(features=[s.feat[x['obj']]['label'] for x in p['Originals']],dir1=d,count1=str(n),spacing1=num(p['Length']/(n-1))+' mm' if p['Mode']=='Extent' else num(p['Offset'])+' mm',**name))
        if t=='Draft':
            if not p['Reversed']: s.warn.append(f['label']+': draft that is not reversed, never tried')
            q=dict(faces=[x['face'] for x in f['picks']],angle=s.size(f,'Angle',' deg'),neutral=dict(origin=clean(f['neutral']['p']),normal=clean(f['neutral']['n'])),body=s.body,**name)
            return s.solidf('solid.draft',f,q)
        if t=='Thickness':
            if p['Mode']!='Skin' or not p['Reversed']: s.warn.append(f['label']+': shell that is not a skin toward the inside, never tried')
            return s.solidf('solid.shell',f,dict(faces=[x['face'] for x in f['picks']],thickness=s.size(f,'Value'),direction='inside',body=s.body,**name))
        if t=='Boolean': return s.boolean(f)
        raise ValueError('feature '+t)
    def boolean(s,f):
        main,solid=s.body,s.solid
        T=next(b for b in s.J['bodies'] if b['name']==f['p']['Group'][0]['obj']); s.body=T['label']; s.solid=False; chk=s.check; s.check=[]
        for o in T['features']: s.pieces=PIECES.get(o['label'],1); s.feature(o)
        tools=[s.body]+[f'{s.body} ({i})' for i in range(2,s.pieces+1)]; s.pieces=1; s.check=chk; s.body,s.solid=main,solid
        s.solidf('solid.combine',f,dict(target=main,tools=tools,operation='cut',name=f['label']))
    def build(s,B):
        for d in s.J.get('dims',[]):
            u='mm' if 'Length' in d['unit'] else 'deg' if 'Angle' in d['unit'] else ''; e=s.expr(d['e'].replace('Dimensions.','')) if d['e'] else num(d['value'])+(' '+u if u else '')
            s.run('parameters.add',name=RESERVED.get(d['name'],d['name']),expression=e,unit=u,**(dict(comment=d['doc']) if d['doc'] else {}))
        # an expression of the table may name an entry that comes later in the list
        P=[c for c in s.cmd if c['command']=='parameters.add']; names=[c['params']['name'] for c in P]; done=[]
        while P:
            c=next(c for c in P if all(w in done for w in re.findall(r'[A-Za-z_]\w*',c['params']['expression']) if w in names)); done.append(c['params']['name']); P.remove(c); s.cmd.remove(c); s.cmd.append(c)
        s.body=B['label']; s.solid=False; F=list(B['features']); n=B['label'].split(' ')[0]
        for (c,a),(b,picks) in MOVE.items():
            if c==n:
                f=next(o for o in F if o['label']==a); F.remove(f); i=next(i for i,o in enumerate(F) if o['label']==b); f['picks']=[dict(p=x) for x in picks]; f['volume']=F[i]['volume']=None; F[i]['chain']=False; F.insert(i,f)
        for o in F: s.feature(o)
        return s

def looks(s,B,code):
    """material and colour, the same colours as in FreeCAD (freecad/tools/monture.py)"""
    import monture as m
    n=B['label']; t=B['note'] or ''; c=next((q[2] for k,q in m.P20.items() if k==code),None) or next((c for f,c in m.PK.values() if os.path.basename(f).startswith(code+' ')),None) or dict(A05b='plaque',A13='mobile').get(code,'v27c' if code.startswith('PL-P') else 'v27')
    w=next((w for x,w in (('7075-T6 only',('Aluminium 7075-T6',2.81)),('PETG',('PETG',1.27)),('6061',('Aluminium 6061-T6',2.70)),('luminium',('Aluminium',2.70)),('ASA',('ASA',1.07)),('PA12',('PA12, sintered',1.01)),('Polycarbonate (PC)',('Polycarbonate, clear',1.20)),('Polycarbonate',('Polycarbonate, UV grade',1.20)),('Polyester',('Polyester',1.38))) if x in t.replace('never PETG','')),None)
    if w: s.run('material.create',name=w[0],density_g_cm3=w[1]); s.run('material.assign',bodies=[n],material=w[0])
    else: s.warn.append('no material written in FreeCAD: '+t[:60])
    s.run('appearance.assign',bodies=[n],**(CLEAR.get(code) or dict(color='#%02x%02x%02x'%tuple(round(255*x) for x in (V21['colours'].get(code,V21['print']) if code.startswith('SB-') else m.C[c])))))
def convert(f,tmp):
    J=json.load(open(f)); n=os.path.basename(f)[:-5]; B=J['bodies'][0]; s=Part(J); log=[]
    plain=any(o['type']=='FeatureBase' for o in B['features']); s.warn+=['a plain solid, as in FreeCAD: it is drawn in another program'] if plain else []
    try: s.build(dict(B,features=[]) if plain else B)
    except Exception as x: import traceback; return n,False,['  not written: '+repr(x)+' '+traceback.format_exc().splitlines()[-3].strip()]
    out=os.path.normpath(os.path.join(PARTS,home(os.path.dirname(J['file'])),n+'.scprt')); s.run('document.metadata.set',values=values(out,B['note'],part_number=n.split(' ')[0]))
    looks(s,B,n.split(' ')[0]); end=s.run('inspect.measure'); s.check+=[(end,dict(label='Solid',volume=B['volume'],com=B['com']))] if plain else []; ins=s.run('document.inspect',measure=False)
    dry=os.environ.get('DRY')
    if not dry:
        if os.path.exists(out) and not os.environ.get('FORCE'): return n,False,['  the file is there already: FORCE=1 makes it again, and loses what was changed in SolidCraft']
        if opened(out): return n,False,['  the file is open in SolidCraft: close it there first']
        os.makedirs(os.path.dirname(out),exist_ok=True); s.run('file.save_as',path=os.path.normpath(out),compression='compact',cache_level=9)
    js=os.path.join(tmp,n+'.json'); json.dump(dict(commands=s.cmd),open(js,'w'),ensure_ascii=False)
    res=os.path.join(tmp,n+'.result.json')
    if os.path.exists(res): os.remove(res)
    r=subprocess.run([CLI,'run',js,'--results','--quiet','--allow-errors','--json-out',res]+(['--in',f[:-5]+'.step'] if plain else []),capture_output=True,text=True,timeout=300)
    R=json.load(open(res)) if os.path.exists(res) else {}; R=dict(results=R) if isinstance(R,list) else R; T=[x.get('result',x) if isinstance(x,dict) else x for x in R.get('results',[])]; ok=r.returncode==0
    if r.stderr.strip(): log+=['  '+l[:600] for l in r.stderr.strip().splitlines()[:6]]
    if R.get('error'): e=R['error']; ok=False; log.append(f"  step {e['step']} {e['command']} {json.dumps(s.cmd[e['step']-1]['params'],ensure_ascii=False)[:500]}: {str(e['error'])[:700]}")
    dv,da,why=KNOWN.get(n.split(' ')[0],(2e-5,1e-4,None)); s.warn+=['known difference: '+why] if why else []
    for i,g in s.check:
        if i>=len(T): break
        M=[b for b in T[i].get('bodies',[]) if b['name']==s.J['bodies'][0]['label']]
        V=sum(b.get('volume_mm3') or 0 for b in T[i].get('bodies',[]) if b['name']==s.J['bodies'][0]['label']); W=g['volume']
        if W and M and g.get('com') and abs(V-W)/W<=dv and not near(M[0]['center_of_mass'],g['com'],2e-3): ok=False; log.append(f"  {g['label']}: centre of mass {M[0]['center_of_mass']}, FreeCAD {g['com']}"); break
        if W and abs(V-W)/W>dv: ok=False; log.append(f"  {g['label']}: {V:.3f} mm3, FreeCAD {W:.3f} ({(V-W):+.3f})"); break
    if len(T)>ins:
        D=T[ins]
        for x in D.get('timeline',[]):
            for w in('error','warning'):
                if x.get(w): ok=ok and w!='error'; log.append(f"  {w}: {x.get('name')}: {str(x[w])[:300]}")
        for x in D.get('sketches',[]):
            st=x.get('dof',x.get('solve',{}).get('dof') if isinstance(x.get('solve'),dict) else None); f0=next((o for o in B['features'] if o['label']==x.get('name')),None)
            if st not in(0,None): log.append(f"  {x.get('name')}: {st} degrees of freedom (FreeCAD {f0['sketch']['dof'] if f0 else '?'})")
        b=[y for y in T[end]['bodies'] if y['name']==B['label']]
        if len(T[end]['bodies'])!=1 or not b: ok=False; log.append('  bodies: '+str([y['name'] for y in T[end]['bodies']]))
        else:
            b=b[0]
            if not near(b['bbox']['min']+b['bbox']['max'],B['box'][0]+B['box'][1],2e-3 if not why else 0.03): ok=False; log.append(f"  box {b['bbox']} FreeCAD {B['box']}")
            if not near(b['center_of_mass'],B['com'],1e-3 if not why else 0.02): ok=False; log.append(f"  centre of mass {b['center_of_mass']} FreeCAD {B['com']}")
            if abs(b['area_mm2']-B['area'])/B['area']>da: ok=False; log.append(f"  area {b['area_mm2']} FreeCAD {B['area']}")
            log.insert(0,f"  {b['volume_mm3']:.3f} mm3 (FreeCAD {B['volume']:.3f}), {b['faces']} faces ({B['faces']}), {len([1 for o in B['features']])} steps")
    else: ok=False
    return n,ok,log+['  note: '+w for w in dict.fromkeys(s.warn)]
if __name__=='__main__':
    D=sys.argv[1]; W=sys.argv[2:]; F=[f for f in sorted(glob.glob(D+'/*.json')) if not W or any(os.path.basename(f).startswith(w+' ') or w in f.split('/')[-1] for w in W)]
    tmp=os.environ.get('TMP') or tempfile.mkdtemp(); os.makedirs(tmp,exist_ok=True); good=0
    with ThreadPoolExecutor(int(os.environ.get('JOBS',6))) as ex:
        for n,ok,log in ex.map(lambda f:convert(f,tmp),F): good+=ok; print(('OK   ' if ok else 'BAD  ')+n,*log,sep='\n',flush=True)
    print(f'{good} of {len(F)} parts the same as in FreeCAD')
