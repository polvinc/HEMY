from cab import *
import os
Z=95.
# motor exits, in the axes of the mount
MA=np.array(m.comp()[201]['m']); MD=np.array(m.mul(m.CORR,m.comp()[353]['m']))
nA=A(.1493,.9888,0); uA=A(.9888,-.1493,0); EA=A(24.3777,-24.2712,88.6)+21.0*nA
nD=A(0,-.9874,.1585) if False else -MD[:3,0]*np.sign(MD[1,0]); uD=np.cross(A(1,0,0),nD); ED=A(35.0,MD[1,3],MD[2,3])+21.0*nD
print('sorties',EA.round(1),nA,ED.round(1),nD.round(3))
dm=1.4; MOTy=dict(bleu=0,rouge=1,noir=2,vert=3)
def moteur(nom,E,n,u,via,R,xb,zb,yt,s,ign,Rb=2.3):
    """motor -> screw terminal. The cable runs along the terminal, 2 by 2, and each wire turns into its own hole"""
    yT=[yt+3.81-2.54*i for i in range(4)]; y0=yT[0]+Rb+.6; e=dm*.515
    C=arrondi([E-1*n]+via+[(xb,y0,zb)],R); fin=[(xb+e,y0,zb-e),(xb+e,y0,zb+e),(xb-e,y0,zb-e),(xb-e,y0,zb+e)]; best=None
    for k in(1,-1):
        deb=[E-1*n+u*dm*1.05*(1.5-i) for i in range(4)][::k]; W=faisceau(C,dm,deb,fin,7,10); g=entre_fils(W,dm)
        if best is None or g>best[0]: best=(g,W)
    g,W=best; F=[]
    for q,f,y in zip(W,fin,yT):
        d=arrondi([f,(f[0],y,f[2]),(-5.3,y,f[2])],Rb); F.append(np.vstack([q,d[1:]]))
    g=entre_fils(F,dm); print(nom,'clearance between its wires',round(g,2)); s.bilan(nom+' (faisceau)',C,1.75,ign,3)
    for q,c in zip(F,MOTy): s.bilan('   '+c,q,dm/2,ign,4)
    return C,F
if __name__=='__main__':
    s=Scene('v20'); OUT={}
    P9=arrondi([(-8,-23,97.6),(-8,3,97.6)],1)   # PCB09 is not in the v2.0 mesh yet: a plate of points
    g=np.stack(np.meshgrid(np.arange(-8,-.9,.4),np.arange(-23,3.1,.4),[96.8,98.4],indexing='ij'),-1).reshape(-1,3); s.N=np.append(s.N,'PCB09'); s.Q=np.concatenate([s.Q,g.astype('f4')]); s.K=np.append(s.K,np.full(len(g),len(s.N)-1)); s.t=cKDTree(s.Q)
    mc=('#119','#128')
    C,W=moteur('DEC motor -> MOT2',ED,nD,uD,[(35,.4,97.2),(24,.5,96.9),(12,.4,96.6),(3,.4,94.5),(-9.95,.4,94.5),(-9.95,.3,106)],[2.6,8,8,8,3,3],-10.3,106,-10.5,s,mc+('C07 DEC motor',)); OUT['mot_dec']=W; s.ajoute('cable DEC',C,1.75)
    C,W=moteur('RA motor -> MOT1',EA,nA,uA,[(27.9,-.6,88.6),(27.6,-1.2,93.0),(20,-3.2,94.2),(-9.95,-3.4,94.4),(-9.95,-3.4,101.6),(-10,-20,101.9),(-10.3,-27,106)],[2.2,3,6,3,2.6,8,6],-10.3,106,-35.5,s,mc+('C07 RA motor',)); OUT['mot_ad']=W; s.ajoute('cable AD',C,1.75)
    json.dump({k:[noeuds(w)[0] for w in v] for k,v in OUT.items()},open(S+'t20.json','w')); print({k:[len(noeuds(w)[0]) for w in v] for k,v in OUT.items()})
