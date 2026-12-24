import io,contextlib
from t20 import *
z=np.load(S+'maille_v20.npz'); N=z['N']; P,T,K=z['P'],z['T'],z['K']; st=[]
for i,n in enumerate(N):
    if 'C15 Frein' in n and P[T[K==i]].reshape(-1,3)[:,0].min()<0: st.append(n)
st+=[n for n in N if 'C17' in n]; print('retirés',st)
def scene(h,sans):
    s=Scene(h,sans=sans)
    if h=='v20':
        g=np.stack(np.meshgrid(np.arange(-8,-.9,.3),np.arange(-23,3.1,.3),[96.8,98.4],indexing='ij'),-1).reshape(-1,3); a=np.linspace(0,2*np.pi,16); e=np.array([(-3.5+2.9*np.cos(t),2.9*np.sin(t),zz) for t in a for zz in np.arange(98.4,109.4,.4)]); s.N=np.append(s.N,'PCB09'); g=np.concatenate([g,e]); s.Q=np.concatenate([s.Q,g.astype('f4')]); s.K=np.append(s.K,np.full(len(g),len(s.N)-1)); s.t=cKDTree(s.Q)
    return s
if __name__=='__main__':
    s=scene('v20',st); F=[]; mc=('#119','#128')
    with contextlib.redirect_stdout(io.StringIO()):
        _,D=moteur('d',ED,nD,uD,[(35,-3.2,96.4),(24,-2.6,96.2),(12,-.6,95.4),(3,.2,94.4),(-10.9,.2,94.2),(-10.9,-1,106)],[5,9,9,9,3,3],-10.9,106,-10.5,s,mc)
        _,M=moteur('a',EA,nA,uA,[(27.95,.1,88.6),(27.6,-.4,93.2),(19,-4.4,94.1),(3,-3.5,94.2),(-10.9,-4.5,94.2),(-10.9,-4.7,102.4),(-10.9,-20,102.4),(-10.9,-27,106)],[2.9,3.4,9,9,3,2.2,8,6],-10.9,106,-35.5,s,mc)
    for q,c in zip(D,MOTy): F.append(Fil('moteur DEC '+c,q,dm,2.2,2.4,mc+('C07 Moteur DEC','PCB09 '),2,'mot_dec'))
    for q,c in zip(M,MOTy): F.append(Fil('moteur AD '+c,q,dm,2.2,2.4,mc+('C07 Moteur AD',),2,'mot_ad'))
    # brake: out of the brake towards frame B, folded back at once, up between the two motors, into P3
    C=arrondi([(19.2,25.5,63.3),(19.2,24.6,60.8),(16.5,19,60.8),(17.5,12,62),(24,5,66),(31.4,-.6,76),(31.4,-.6,93.3),(31.2,-15,93.4),(28.4,-24.2,97),(28.4,-24.2,103.4),(28.4,-20,103.4)],[1.6,4,4,6,8,2.6,6,4,3]); W=faisceau(C,1.3,[(19.8,25.9,64.5),(19.3,27.8,64.5)],[(27.1,-20,103.4),(29.7,-20,103.4)],6,6)
    for q,x in zip(W,(27.1,29.7)): F.append(Fil('frein',np.vstack([q,(x,-16.5,103.4)]),1.3,1.5,3.2,('#18','#11','C15 Frein','S04','S01'),2,'frein'))
    # saddle: USB and 12 V, from the hollow shaft of DEC to the main board
    C=arrondi([(-40,0,72.2),(-13,.3,72.8),(-4.5,-1.5,79),(-4.5,-8.5,86),(-4.5,-8.5,91.5)],[9,6,6]); F.append(Fil('USB',C,3.8,8,2,(),.5,'usb'))
    C=arrondi([(-40,0,68.4),(-13,-1,68.8),(-.4,-5,76),(-.7,-7.2,85),(-.7,-7,94.7),(12,-7,94.7),(25,-6.9,95.6),(32,-6.7,97),(40.55,-4,97),(40.55,-2.55,101.2)],[9,8,6,3.6,8,8,8,3.2]); W=faisceau(C,2.2,[(-40,1.2,68.4),(-40,-1.2,68.4)],[(39.28,-2.55,101.2),(41.82,-2.55,101.2)],14,4)
    for q,c in zip(W,('+','-')): F.append(Fil('12 V '+c,q,2.2,8,1.6,('#90','#91','PCB01'),.5,'p12'))
    # antennas
    F.append(Fil('GPS',arrondi([(-16.3,-24.5,117.4),(-13.2,-24.5,117.4),(-14.5,-24.7,108),(-14.2,-26,97),(-5,-30.6,95.2),(6,-30.4,95.4),(24,-29,100.4),(36,-27,102.8),(42.5,-24.2,103.4),(42.5,-24.2,107.2)],[1.5,6,4,8,8,8,6,2.5]),1.13,1.5,1.5,('PCB01','C17'),2,'gps'))
    F.append(Fil('Wi-Fi',arrondi([(-39,30,113),(-39,30,107.5),(-41,17,111.3),(-41,-10,111.3),(-30,-32,108.5),(-14,-30.5,103),(-6,-29.5,97.8),(14,-27,97),(33,-30,95.8),(39.5,-32,94.4)],[4,6,10,10,10,8,14,14,8]),1.8,3,1.5,('#2 ','C16'),3,'wifi'))
    import time; t=time.time(); relaxe(s,F); print(round(time.time()-t),'s'); import pickle; pickle.dump(F,open(S+'F20.pkl','wb'))
