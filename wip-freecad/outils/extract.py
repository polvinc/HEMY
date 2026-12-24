"""Onshape Part Studio -> neutral JSON (mm): sketches, constraints with resolved external references, features with
resolved edges and faces, and the area and face count expected after each feature.
usage: extract.py <element id> <out.json> <body id>"""
import json, math, re, sys, concurrent.futures as cf
from api import get
D='/d/5bb7abe94ccc1dfccd880b05/w/c4dcfbc560d188dfaca97350'
mm=lambda v:[v['x']*1e3,v['y']*1e3,v['z']*1e3]
ax=lambda v:[v['x'],v['y'],v['z']]
def value(expr):
    e=re.sub(r'(?<=[\d)])\s*\*?\s*(mm|deg|cm|rad|m)\b',r'*\1',expr)
    return eval(e,{'mm':1.0,'cm':10.0,'m':1000.0,'deg':math.pi/180,'rad':1.0,'__builtins__':{}})
def state(eid,i):
    """ids of the edges, vertices and faces of every body once the first i features are done"""
    ids={}; edges=[]; bodies={}
    if i==0: return ids,edges,bodies
    for b in get('/partstudios'+D+f'/e/{eid}/bodydetails',rollbackBarIndex=i)['bodies']:
        if b.get('type') not in(None,'SOLID','solid'): continue
        bodies[b['id']]={'area':sum(f['area'] for f in b['faces'])*1e6,'faces':len(b['faces'])}
        for e in b['edges']:
            g=e['geometry']; c=e.get('curve') or {}
            r={'kind':'edge','a':mm(g['startPoint']),'b':mm(g['endPoint']),'m':mm(g['midPoint']),'q':mm(g['quarterPoint']),'body':b['id'],'len':g.get('length',0)*1e3,'curve':c.get('type')}
            if c.get('origin') and c.get('radius'): r['c']=mm(c['origin']); r['r']=c['radius']*1e3; n=c.get('normal') or c.get('axis'); r['n']=ax(n) if n else None
            ids[e['id']]=r; edges.append(r)
        for v in b.get('vertices',[]): ids[v['id']]={'kind':'vertex','a':mm(v['point']),'body':b['id']}
        for f in b['faces']:
            s=f.get('surface') or {}; r={'kind':'face','body':b['id'],'surf':s.get('type'),'area':f['area']*1e6}
            if s.get('origin'): r['o']=mm(s['origin'])
            n=s.get('normal') or s.get('axis')
            if n: r['n']=ax(n)
            if s.get('radius'): r['r']=s['radius']*1e3
            if f.get('box'): r['box']=[mm(f['box']['minCorner']),mm(f['box']['maxCorner'])]
            ids.setdefault(f['id'],r)
    return ids,edges,bodies
def solved(o,sv):
    xy=lambda i:[sv[i]['position2d']['x']*1e3,sv[i]['position2d']['y']*1e3]
    if o['id'] not in sv: return o|{'empty':True}              # nothing left of it after the solve
    o['free']=sv[o['id']].get('entitySolveStatus')!='WELL_DEFINED'
    if o['t']=='point': o['p']=xy(o['id'])
    elif o['t']=='line': o['a'],o['b']=xy(o['sid']),xy(o['eid'])
    elif o['t']=='conic': g=sv[o['id']]['geometry']; o|={'a':xy(o['sid']),'b':xy(o['eid']),'k':[g['controlPoint2d']['x']*1e3,g['controlPoint2d']['y']*1e3],'rho':g['rho']}
    elif o['t']!='text':
        g=sv[o['id']]['geometry']; o['c']=[g['center2d']['x']*1e3,g['center2d']['y']*1e3]; o['r']=g['radius']*1e3
        if o['t']=='arc':
            a,b=xy(o['sid']),xy(o['eid']); o['cw']=bool(g.get('clockWise'))
            o['a0'],o['a1']=(math.atan2(q[1]-o['c'][1],q[0]-o['c'][0]) for q in(a,b)); o['empty']=math.dist(a,b)<1e-6
    return o
def main(eid,out,body='JHD'):
    f=get('/partstudios'+D+f'/e/{eid}/features'); feats=f['features'][:f['rollbackIndex']]
    solid=[i for i,x in enumerate(feats) if not x['suppressed'] and x['featureType']!='newSketch']
    at=lambda i:max([j+1 for j in solid if j<i],default=0)     # a sketch changes no body: reuse the state before it
    with cf.ThreadPoolExecutor(6) as ex: list(ex.map(lambda i:state(eid,i),sorted({j+1 for j in solid})))
    s3=get('/partstudios'+D+f'/e/{eid}/sketches',output3D='true')['sketches']; mats={s['featureId']:s['sketchMatrix'] for s in s3}
    sol={k['featureId']:{e['sketchEntityId']:e for e in k['entities']} for k in get('/partstudios'+D+f'/e/{eid}/sketches',output3D='false')['sketches']}
    res=[]; used=set(); skipped=[]
    for i in solid:                                             # keep the features that change this body
        b,a=state(eid,at(i))[2].get(body),state(eid,i+1)[2].get(body); x=feats[i]
        if a==b: skipped.append(x['name']); continue
        used.add(x['featureId']); s=json.dumps([p for p in x['parameters'] if p['parameterId'] in('entities','locations')])
        used|={k['featureId'] for k in feats if k['featureType']=='newSketch' and k['featureId'] in s}
    for i,x in enumerate(feats):
        if x['suppressed'] or x['featureId'] not in used: continue
        P={p['parameterId']:p for p in x['parameters']}; val=lambda n:P[n].get('expression') or P[n].get('value') if n in P else None
        r={'id':x['featureId'],'name':x['name'] if x['featureType']!='hole' else 'Hole '+str(sum(k['featureType']=='hole' for k in feats[:i+1])),'type':x['featureType'],'suppressed':False,'index':i}
        ids,edges,before=state(eid,at(i))
        if x['featureType']=='newSketch':
            m=mats[x['featureId']]; r['matrix']=[v*1e3 if k in(3,7,11) else v for k,v in enumerate(m)]; r['geo']=[]
            for e in x['entities']:
                g=e.get('geometry'); o={'id':e['entityId'],'constr':bool(e.get('isConstruction'))}
                if 'Point' in e['btType']: o|={'t':'point'}
                elif 'Text' in e['btType']: o|={'t':'text','text':[p.get('value') for p in e['parameters'] if p['parameterId']=='text'][0]}
                elif 'Line' in g['btType']: o|={'t':'line','sid':e['startPointId'],'eid':e['endPointId']}
                elif 'Circle' in g['btType']:
                    o|={'t':'circle'}
                    if not e['btType'].startswith('BTMSketchCurve-'): o|={'t':'arc','sid':e['startPointId'],'eid':e['endPointId']}
                elif 'Conic' in g['btType']: o|={'t':'conic','sid':e['startPointId'],'eid':e['endPointId']}
                else: raise SystemExit('entity '+g['btType'])
                r['geo'].append(solved(o,sol[x['featureId']]))
            r['cons']=[]
            for c in x['constraints']:
                k={'t':c['constraintType'],'loc':[],'ext':[],'opt':{}}
                for p in c['parameters']:
                    n=p['parameterId']
                    if n.startswith('label'): continue
                    if 'queries' in p:
                        for q in p['queries']:
                            d=(q.get('deterministicIds') or [None])[0]; k['ext'].append({'id':d}|ids.get(d,{}))
                    elif n in('length','angle') and p.get('expression'): k['expr']=p['expression']; k['val']=value(p['expression'])
                    elif n.startswith('local'): k['loc'].append(p['value'])
                    elif p.get('expression') or p.get('value') not in(None,'',False): k['opt'][n]=p.get('expression') or p['value']
                r['cons'].append(k)
        else:
            r['before'],r['after']=before.get(body),state(eid,i+1)[2].get(body)
            for n in('operationType','endBound','chamferType','oppositeDirection','symmetric','hasSecondDirection','secondDirectionBound','style','styleV2','featureName','endStyle','endStyleV2','hasOffset','startOffset','filletType','threadStandard'): r[n]=val(n)
            for n in('depth','secondDirectionDepth','width','angle','radius','holeDiameterV2','holeDepth','tappedDepth','tipAngle'):
                if n in P and P[n].get('expression'): r[n]=P[n]['expression']; r[n+'_v']=value(P[n]['expression'])
            new=state(eid,i+1)
            if x['featureType'] in('chamfer','fillet'):
                want=[(q.get('deterministicIds') or [None])[0] for q in P['entities']['queries']]; r['edges']=[]
                for w in want:
                    t=ids.get(w)
                    if t and t['kind']=='edge': r['edges'].append(t)
                    elif t and t['kind']=='face': r['edges'].append(t)      # a face stands for all its edges
                    else: r['edges'].append({'kind':None,'id':w})
                if any(e['kind'] is None for e in r['edges']):   # no ids: keep the edges parallel to Z that this feature removes
                    after={tuple(round(v,3) for v in e['m']) for e in new[1]}
                    r['edges']=[e for e in edges if tuple(round(v,3) for v in e['m']) not in after and abs(e['a'][0]-e['b'][0])<1e-6 and abs(e['a'][1]-e['b'][1])<1e-6 and abs(e['a'][2]-e['b'][2])>1e-6]
                    r['edges_note']=f'{len(want)} asked, {len(r["edges"])} found by comparison'
                r['edges']=[e for e in r['edges'] if e.get('body')==body]
                if x['featureType']=='chamfer':                  # the faces it makes: they tell the real setbacks
                    key=lambda q:(tuple(round(v,4) for v in q['n']),round(sum(a*b for a,b in zip(q['n'],q['o'])),4))
                    old={key(q) for q in ids.values() if q['kind']=='face' and q.get('surf')=='PLANE'}
                    r['newfaces']=[{k:q[k] for k in('o','n','box','area')} for q in new[0].values() if q['kind']=='face' and q['body']==body and q.get('surf')=='PLANE' and key(q) not in old]
            if x['featureType']=='extrude':
                s=json.dumps(P['entities']); r['sketch']=[k['featureId'] for k in feats if k['featureType']=='newSketch' and k['featureId'] in s]
                r['all_regions']='qSketchRegion' in s
                if r['endBound']=='UP_TO_SURFACE': r['upto']=[ids.get((q.get('deterministicIds') or [None])[0]) for q in P['endBoundEntityFace']['queries']]
            if x['featureType']=='hole':
                old={(round(q['o'][0],3),round(q['o'][1],3),round(q['o'][2],3),round(q['r'],4)) for q in ids.values() if q['kind']=='face' and q.get('r')}
                r['axes']=[{'o':q['o'],'n':q['n'],'box':q['box']} for q in new[0].values() if q['kind']=='face' and q.get('surf')=='CYLINDER' and abs(q['r']-r['holeDiameterV2_v']/2)<1e-4 and (round(q['o'][0],3),round(q['o'][1],3),round(q['o'][2],3),round(q['r'],4)) not in old]
                r['asked']=len(P['locations']['queries'])
        res.append(r)
    json.dump(res,open(out,'w'),indent=1)
    unres=[(r['name'],c['t'],e['id']) for r in res for c in r.get('cons',[]) for e in c['ext'] if 'kind' not in e and e['id']!='IB']
    print(f'{out}: {len(res)} kept | not for this body: {skipped} | unresolved refs {len(unres)} {unres[:6]} | notes {[r["edges_note"] for r in res if "edges_note" in r]} | holes {[(r["name"],r["featureName"],r["asked"],len(r["axes"]),r.get("holeDepth")) for r in res if r["type"]=="hole"]}')
if __name__=='__main__': main(*sys.argv[1:])
