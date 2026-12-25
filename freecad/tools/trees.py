"""Summary of the feature tree of Part Studios (one line per feature)."""
import sys, concurrent.futures as cf
from api import get
D='/d/5bb7abe94ccc1dfccd880b05/w/c4dcfbc560d188dfaca97350'
PARTS={'bottom':'ef0d939f32d1ebc55661c41c','brake':'1227d642f819e1fedf5026d1','dovefix':'64404508eaee86e568e10a36','antenna':'de99a1d96867c7cdb1ca4389','dove':'6620a041d8e33bbd6bfc911a','gps':'7806d7b31694907e688a2832','lat':'53a09e3fd84139b8901df5c8','frameB':'aabc7e66333e92ae851d4da8','output':'a7052db1df35db31f619aec6','pulley':'7aeb7ba8fa241ecf2f4f14bb','coupling':'63f8a984556b9f60d400ce11','top':'878f365a23d70f60b53c7e9d'}
KEEP=('depth','width','angle','radius','holeDiameterV2','instanceCount','distance','operationType','endBound','oppositeDirection','chamferType','hasSecondDirection','symmetric','hasDraft','hasOffset','style','styleV2','secondDirectionBound','secondDirectionDepth','bodyType','patternType','surfaceOperationType','endStyle','revolveType','startOffset','isMultiBody','text')
def load(k):
    e=PARTS[k]; return k,get('/partstudios'+D+f'/e/{e}/features'),get('/partstudios'+D+f'/e/{e}/massproperties'),get('/parts'+D+f'/e/{e}')
if __name__=='__main__':
    with cf.ThreadPoolExecutor(4) as ex: R=list(ex.map(load,sys.argv[1:] or [k for k in PARTS if k!='lat']))
    for k,f,m,p in R:
        n=f['rollbackIndex']; print(f"\n##### {k}: {n}/{len(f['features'])} features | bodies {[(x['partId'],x['name']) for x in p]}")
        for x in f['features'][:n]:
            P={q['parameterId']:q for q in x['parameters']}; ps={}
            for i in KEEP:
                if i in P:
                    v=P[i].get('expression') or P[i].get('value')
                    if v not in (None,'',False): ps[i]=v
            if ps.get('secondDirectionBound') and not ps.get('hasSecondDirection'): ps.pop('secondDirectionBound'); ps.pop('secondDirectionDepth',None)
            t=x['featureType']; extra=''
            if t=='newSketch':
                from collections import Counter
                c=Counter((e.get('geometry') or {'btType':'point'})['btType'].split('-')[0].replace('BTCurveGeometry','') for e in x['entities']); extra=f"{dict(c)} cst {dict(Counter(y['constraintType'] for y in x['constraints']))}"
            else: extra=f"{ps} q={ {i:len(q['queries']) for i,q in P.items() if q.get('queries')} }"
            print(f"  {'(suppr) ' if x['suppressed'] else ''}{t} | {x['name']} | {extra}"[:560])
