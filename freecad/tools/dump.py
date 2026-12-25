"""Compact, readable dump of a Part Studio: sketches (mm), constraints, features."""
import sys, math
from api import get
D='/d/5bb7abe94ccc1dfccd880b05/w/c4dcfbc560d188dfaca97350'
def qs(p): return ['/'.join(q.get('deterministicIds') or ['-'])+('' if q.get('deterministicIds') else ':'+(q.get('queryString') or '')[:90]) for q in p.get('queries',[])]
def r(v): return round(v*1000,4)
def dump(eid):
    f=get('/partstudios'+D+f'/e/{eid}/features')
    for x in f['features']:
        P={p['parameterId']:p for p in x['parameters']}
        print(f"\n== {x['name']} [{x['featureType']}] {x['featureId']}{' SUPPRESSED' if x['suppressed'] else ''}")
        if x['featureType']=='newSketch':
            print('  plane',qs(P['sketchPlane']))
            for e in x['entities']:
                g=e.get('geometry'); c=' constr' if e.get('isConstruction') else ''
                if e['btType'].startswith('BTMSketchPoint'): print('  pt',e['entityId'],r(e['x']),r(e['y']),c); continue
                t=g['btType'].split('-')[0].replace('BTCurveGeometry','')
                if t=='Line':
                    a,b=e['startParam'],e['endParam']
                    print('  line',e['entityId'],[r(g['pntX']+s*g['dirX']) for s in (a,)]+[r(g['pntY']+a*g['dirY'])],[r(g['pntX']+b*g['dirX']),r(g['pntY']+b*g['dirY'])],c)
                elif t in('Circle',):
                    full=e['btType'].startswith('BTMSketchCurve-')
                    print('  circ' if full else '  arc',e['entityId'],'c',r(g['xCenter']),r(g['yCenter']),'r',r(g['radius']),'' if full else (round(e['startParam'],5),round(e['endParam'],5)),'xdir',(round(g['xDir'],4),round(g['yDir'],4)),'cw' if g.get('clockwise') else '',c)
                else: print('  ??',t,str(g)[:200])
            for k in x['constraints']:
                a=[]
                for p in k['parameters']:
                    i=p['parameterId']
                    if i.startswith('label') or i in('nodeId',): continue
                    if 'queries' in p: a.append(i+'='+','.join(qs(p)))
                    elif p.get('expression'): a.append(i+'='+p['expression'])
                    elif p.get('value') not in (None,'',False): a.append((i+'=' if not i.startswith('local') else '')+str(p['value']))
                print('   ',k['constraintType'],' '.join(a))
        else:
            keep={}
            for i,p in P.items():
                if 'queries' in p:
                    if p['queries']: keep[i]=qs(p)
                elif p.get('expression') and i in('depth','width','angle','holeDiameterV2','holeDiameter','radius','tapDrillDiameter','tappedDepth','holeDepth'): keep[i]=p['expression']
                elif p.get('value') not in (None,'',False) and i in('operationType','endBound','oppositeDirection','chamferType','hasSecondDirection','symmetric','style','styleV2','featureName','endStyle','endStyleV2','secondDirectionBound','hasOffset'): keep[i]=p['value']
            print('  ',keep)
if __name__=='__main__': [dump(e) for e in sys.argv[1:]]
