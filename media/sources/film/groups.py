"""the base for the film: one mesh per part, with the group it moves with (found by comparing two positions of the model)"""
import sys; N='HEMY_WORK/film2/'; sys.path.insert(0,N); sys.path.insert(0,'HEMY_REPO/polar-base/cad')
import numpy as np, model as m, motors as k, electronics_box as e, hood as h, mech_run as M, re, json
m.TEETH=False
def pts(lat,az):
    D=[]
    for f in (m.assembly(lat,az,rod=None),k.assembly(lat,az),e.assembly(lat,az),h.assembly(lat,az)):
        for x in f: v,_=x[0].tessellate(.3,.5); D.append((x[0].label,np.array([tuple(q) for q in v]),x[1]))
    return D
A=pts(48.,0.); out={}
for lat,az in ((52.,5.),(37.,-6.)):
    G=M.groups(lat,az)
    for (n,a,g),(n2,b,_) in zip(A,pts(lat,az)):
        assert n==n2; r={}
        for q,X in G.items():
            c=(X[:3,:3]@a.T).T+X[:3,3]; r[q]=np.linalg.norm(c-b,axis=1).max() if len(a)==len(b) else np.abs(np.r_[c.min(0)-b.min(0),c.max(0)-b.max(0)]).max()
        out.setdefault((n,g),{}); [out[(n,g)].__setitem__(q,max(out[(n,g)].get(q,0),v)) for q,v in r.items()]
res={}
for (n,g),r in out.items():
    b=min(r,key=r.get); res[n]=b
    if r[b]>.02: print('not rigid',n,g,b,round(r[b],3))
json.dump(res,open(N+'groups.json','w'),indent=0)
import collections; q=collections.defaultdict(list); [q[b].append(n) for n,b in res.items()]
for b,L in q.items(): print(b,len(L),[re.sub('PL-','',x)[:26] for x in L][:40])
