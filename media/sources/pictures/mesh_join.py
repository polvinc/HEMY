"""mesh/base-pic.npz: the base of the guide (guide/b48.npz, made by base_mesh.py 48) with the three cables of the FreeCAD model"""
import numpy as np,re
R='HEMY_WORK/'
g=np.load(R+'guide/b48.npz'); n=np.load(R+'mesh/base.npz'); drop=re.compile(r'Box: (altitude lead|azimuth lead|cable of the mount)'); keep=[j for j,x in enumerate(g['N']) if not drop.match(str(x))]; add=[j for j,x in enumerate(n['N']) if re.match('Cable of the Polar|Lead of the',str(x))]
P=[];T=[];K=[];N=[];C=[];o=0
for z,L in ((g,keep),(n,add)):
    for j in L: t=z['T'][z['K']==j]; u,i=np.unique(t,return_inverse=True); P.append(z['P'][u]); T.append(i.reshape(-1,3)+o); K+=[len(N)]*len(t); o+=len(u); N.append(str(z['N'][j])); C.append(z['C'][j])
np.savez(R+'mesh/base-pic.npz',P=np.concatenate(P).astype('f4'),T=np.concatenate(T).astype('i4'),K=np.array(K),N=np.array(N),C=np.array(C,dtype='f4')); print(len(N))
