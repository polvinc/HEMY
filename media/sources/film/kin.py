"""place of each part of the base at several latitudes, relative to 48 deg, rod 91: kin.py LAT OUT.json"""
import sys, json
sys.path.insert(0,'HEMY_REPO/polar-base/cad')
import numpy as np, model as m, motors as k, electronics_box as e
def pts(lat):
    D=[]
    for f in (m.assembly(lat,0,rod=91),k.assembly(lat,0),e.assembly(lat,0)):
        for x in f:
            v,_=x[0].tessellate(.5,.8); D.append((x[0].label,x[1],np.array([tuple(q) for q in v])))
    return D
lat=float(sys.argv[1]); A,B=pts(48.),pts(lat); out={}
for (n,g,a),(n2,g2,b) in zip(A,B):
    assert n==n2,(n,n2)
    if len(a)!=len(b): out[n]=None; continue
    ca,cb=a.mean(0),b.mean(0); U,S,Vt=np.linalg.svd((a-ca).T@(b-cb)); d=np.sign(np.linalg.det(Vt.T@U.T)); R=Vt.T@np.diag([1,1,d])@U.T; t=cb-R@ca; err=np.abs((R@a.T).T+t-b).max(); out[n]=dict(R=R.tolist(),t=t.tolist(),g=g,err=round(float(err),3))
json.dump(out,open(sys.argv[2],'w')); bad=[(n,v and v['err']) for n,v in out.items() if v is None or v['err']>.05]; print(lat,len(out),'not rigid:',bad[:12])
