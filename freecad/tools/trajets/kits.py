"""cables of the kits, in three groups that do not touch one another: saddle (p), base flange (b), housing (h)"""
import os
import sys,json,pickle,io,contextlib; from cab import *; g=sys.argv[1]; ORD=int(sys.argv[2]) if len(sys.argv)>2 else 1; J=lambda n:np.array(json.load(open(S+f'k_{n}.json')))
D=json.load(open(S+'axes.json')); d16,d18=3.0,2.2
def coupe(s,lo,hi):
    k=np.all((s.Q>np.array(lo))&(s.Q<np.array(hi)),1); s.Q,s.K=s.Q[k],s.K[k]; s.t=cKDTree(s.Q); mm=s.mob[np.minimum(s.K,len(s.mob)-1)]&(s.K<len(s.mob)); s.tm=cKDTree(s.Q[mm]) if mm.any() else cKDTree(np.array([[999.,999,999]])); return s
if g=='p':
    s=coupe(Scene('kits',sans=('Fils',)),(-92,-52,45),(-20,20,95)); F=[]
    # 12 V: from below the board, a loop, one above the other in the groove, then the tube
    for n,z,za,y,ig in(('+',75.0,73.7,-2.2,0),('-',70.4,70.5,-4.4,0)):
        P=arrondi([(-79.6,-31.2,z),(-71.3,-31.2,z),(-72.4,-24.5,za),(-76,-16.5,za),(-76,-8,za-.4),(-73.5,-4,70.9 if n=='+' else 67.9),(-60,-3.6 if n=='+' else -3.2,70.9 if n=='+' else 67.5),(-40,-3.3 if n=='+' else -1.4,70.9 if n=='+' else 66.9)],[3.6,5,5,4,4,8,10]); F.append(Fil('platine 12 V '+n,P,d16,5.6,4,('Carte 12 V',),0,'p12'))
    P=arrondi([(-76.3,-26.5,60),(-76.1,-21,62.5),(-76,-14.5,66.6),(-75.9,-8,66.9),(-73,-2,68),(-62,1.5,69.6),(-40,2.6,70.2)],[5,5,5,5,8,8]); F.append(Fil('platine USB',P,4.2,2,4,(),0,'usbp'))
    for i,(c,y) in enumerate((('blindage',-32),('masse',-34),('D+',-36),('D-',-38),('+5 V',-40))):
        a=np.pi*2*i/5; zz=59.4+.95*i; h=-83.4; F.append(Fil('platine USB '+c,arrondi([(-81.0,y,59.6),(h,y,59.6),(h,y+1.5,zz),(h,-30.2,zz),(-78.6,-29.9,zz),(-76.6+1.0*np.cos(a),-27.6,60+1.0*np.sin(a)),(-76.2+.9*np.cos(a),-25.6,60.4+.9*np.sin(a))],[.7,.8,1.2,3,2]),.9,1.2,2,('Carte USB','Carte 12 V'),0,'usbp'))
def cote(P,k):
    P=np.array(P,float); w=np.clip((26-P[:,1])/4,0,1)*np.clip((P[:,1]-3)/4,0,1)*np.clip((-17-P[:,2])/2,0,1)*np.clip((P[:,0]+22)/4,0,1); n=np.array([.891,.4537,0]); return P+((k-P@n)*w)[:,None]*n
if g=='p20':
    s=coupe(Scene('v20'),(-92,-52,45),(-20,20,95)); F=[]
    y={1:-26.46,3:-29.0,5:-31.54}; z={0:71.27,1:68.73}; pin=lambda n:(-66.2,y[n if n%2 else n-1],z[(n+1)%2])
    for n,p,za,yy in(('+',4,67.9,1.2),('-',1,70.2,-1.2)):   # in the groove one above the other: USB, -, +
        a=pin(p); F.append(Fil('platine 12 V '+n,arrondi([a,(-70.6,a[1],a[2]),(-73.3,-22,za),(-73.6,-4.6,za),(-64,yy,68.2),(-40,yy,68.4)],[1.8,6,5,8]),2.2,3,4,('PCB07',),0,'p12'))
    F.append(Fil('platine USB',arrondi([(-73.1,-23,73.5),(-73.5,-3.9,73.0),(-64,0,72.2),(-40,0,72.2)],[3.9,10]),3.8,2,4,(),0,'usbp'))
    for i,(c,p) in enumerate((('masse',2),('D+',3),('+5 V',5),('D-',6))):
        a=pin(p); t=np.pi/2*i+.6; F.append(Fil('platine USB '+c,arrondi([a,(-69.6-.35*i,a[1],a[2]),(-73.1+.8*np.cos(t),-24.2,73.5+.8*np.sin(t)),(-73.1+.8*np.cos(t),-22,73.5+.8*np.sin(t))],[1.4,2]),.9,2.2,2,('PCB07',),0,'usbp'))
if g=='b':
    s=coupe(Scene('kits',sans=('Fils',)),(-54,-26,-30),(10,52,60)); F=[]
    P=J('g4'); F.append(Fil('XT60 + vers F3',np.vstack([[(-36.1,10.4,-22.6)],P[:-3],arrondi([P[-3],(-30,34.3,-18.5),(-21.5,33.4,-18.5)],4)]),d16,3,4,('Carte du fusible','Prise XT60'),0,'xf'))
    e=D['fils_bride0']; P=cote(J('f1')[3:-4],ORD*-1.6); F.append(Fil('F3 vers tube +',np.vstack([[(-46,10.4,-13.4),(-46,13,-13.2)],P,arrondi([P[-1],(-1.7,0,-8),(-1.7,0,28),(-5.6,-.3,40.6),tuple(e[0])],[4,8,8])]),d16,3,2,('Carte du fusible',),0,'bride'))
    e=D['fils_bride1']; P=cote(J('xt60b')[4:-4],ORD*1.6); F.append(Fil('XT60 - vers tube',np.vstack([arrondi([(-21.5,40.6,-18.5),(-25.3,40.4,-18.5),(-25.6,36,-17),tuple(P[0])],[1.8,3]),P[1:],arrondi([P[-1],(1.7,-.6,-8),(1.7,-1,28),(-4.7,-3.1,41.5),tuple(e[0])],[4,8,8])]),d16,3,2,('Prise XT60',),0,'bride'))
if g=='h':
    sys.argv=['x']; import t20; from t20 import moteur,ED,nD,uD,EA,nA,uA,MOTy,dm
    s=coupe(Scene('kits',sans=('Fils du frein','C17','Connecteur JST')),(-60,-52,30),(56,50,130)); F=[]; mc=('#119','#128')
    with contextlib.redirect_stdout(io.StringIO()):
        _,De=moteur('d',ED,nD,uD,[(35,-3.2,96.4),(24,-2.6,96.2),(12,-.6,95.4),(3,.2,94.4),(-10.9,.2,94.2),(-10.9,-1,106)],[5,9,9,9,3,3],-10.9,106,-10.5,s,mc)
        _,Ma=moteur('a',EA,nA,uA,[(27.95,.1,88.6),(27.6,-.4,93.2),(19,-5.6,94.1),(3,-4.8,94.2),(-10.9,-4.7,94.2),(-10.9,-4.7,102.4),(-10.9,-20,102.4),(-10.9,-27,106)],[2.9,3.4,9,9,3,2.2,8,6],-10.9,106,-35.5,s,mc)
    for q,c in zip(De,MOTy): F.append(Fil('moteur DEC '+c,q,dm,2.2,2.4,mc+('C07 Moteur DEC','PCB09 '),2,'mot_dec'))
    for q,c in zip(Ma,MOTy): F.append(Fil('moteur AD '+c,q,dm,2.2,2.4,mc+('Moteur AD 17HM',),2,'mot_ad'))
    # brake: folded back along the brake, then the window of the fuse board cradle, then over the AD motor
    k,k2=J('frein'),J('frein2'); k=k-np.array([0,0,.7])*np.clip((23-k[:,1])/3,0,1)[:,None]*np.clip((38-k[:,0])/4,0,1)[:,None]; C=np.vstack([arrondi([(19.2,25.5,63.3),tuple(k[0]),tuple(k[4])],1.6),k[5:-3],arrondi([k[-3],(42.4,21,64.8),(45.2,18,66),tuple(k2[2])],[2,3]),k2[3:-3],arrondi([k2[-3],(30.6,-15,94.2),(28.4,-24.2,97),(28.4,-24.2,103.4),(28.4,-20,103.4)],[6,4,4,3])]); W=faisceau(C,1.3,[(19.8,25.9,64.5),(19.3,27.8,64.5)],[(27.1,-20,103.4),(29.7,-20,103.4)],6,6)
    for q,x in zip(W,(27.1,29.7)): F.append(Fil('frein',np.vstack([q,(x,-16.5,103.4)]),1.3,1.5,3.2,('#18','#11','C15 Frein','S04','S01'),2,'frein'))
    C=arrondi([(42.0,7.9,96.9),(45,6.5,96.9),(45,1,96.9),(40.55,-2.55,96.4),(40.55,-2.55,101.2)],[1.5,3,2.6,2.4]); W=faisceau(C,d18,[(42.0,7.9,95.4),(42.0,7.9,98.3)],[(39.28,-2.55,101.2),(41.82,-2.55,101.2)],4,5)
    for q,c in zip(W,('+','-')): F.append(Fil('IN1 '+c,q,d18,1.5,1.6,('Carte à fusibles','PCB01'),0,'in1'))
    P=ech(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'usb-path-home.json')))['paths']['EI_300_home'],.5); F.append(Fil('USB',np.vstack([arrondi([(-40,2.6,70.2),(-20,2.9,70.4),tuple(P[0]),tuple(P[6])],[10,5]),P[7:]])[:-9],4.7,6,2,('PCB09',),.6,'usb'))
    e0,e1=np.array(D['fils_platine0']),np.array(D['fils_platine1'])
    F.append(Fil('12 V +',arrondi([(-40,-3.3,70.9),(-26,-3.2,71.4),(-17.5,1.6,74),tuple(e0[0])],[10,8]),d16,4,1.5,('platine vers PLATINE',),0,'p12')); F.append(Fil('12 V -',arrondi([(-40,-1.4,66.9),(-26,-3.2,66.4),(-17,-4.6,66.4),tuple(e1[0])],[10,8]),d16,4,1.5,('platine vers PLATINE',),0,'p12'))
    # home sensors: 3 wires each, to the pads H1
    H=lambda n:(-3.5 if n%2==0 else -1.5,-24.5-1.27*((n-1)//2),100.9); jst=lambda ly,a:(np.array(((10-ly,13.5,47.65+a))) if AXE=='ad' else np.array((a-6.35,-.94*ly+14.023,.342*ly+79.289)))
    AXE='ad'; X=J('capad'); X=X+np.array([.7,0,0])*np.sin(np.linspace(0,np.pi,len(X)))[:,None]; C=np.vstack([(10.2,13.5,49.8),X[1:-2],(-2.5,-26.4,98.4),(-2.5,-26.4,100.9)]); C=np.vstack([C[:1],s.detend(C[1:],1.0,.4,2.5,60)]); W=faisceau(C,.8,[jst(l,2.2) for l in(-1.5,1.5,-.5)],[H(1),H(3),H(7)],5,8)
    for q,c in zip(W,('noir','jaune','rouge')): F.append(Fil('capteur AD '+c,q,.8,1,2,('PCB01','PCB09','Connecteur JST'),2,'cap_ad'))
    AXE='dec'; C=arrondi([(-4.2,14,79.3),(-2.62,13.7,79.3),(-2.62,8,79.4),(-2.62,-1,80.6),(-2.2,-14,90),(-2.5,-26.4,96.6),(-2.5,-26.4,100.9)],[.9,6,8,8,8,2.4]); W=faisceau(C,.8,[jst(l,2.2) for l in(-1.5,1.5,-.5)],[H(2),H(4),H(8)],2.4,6,forme=[(-1,0),(0,0),(1,0)])
    for q,c in zip(W,('noir','jaune','rouge')): F.append(Fil('capteur DEC '+c,q,.8,1,2,('PCB01','PCB09','Connecteur JST'),2,'cap_dec'))
    v=pickle.load(open(S+'F20.pkl','rb'))
    for n in('GPS','Wi-Fi'):
        f=next(f for f in v if f.nom==n); f.P=f.P-np.array([.8,0,0])*(np.clip((-11-f.P[:,0])/2,0,1)*np.clip((112-f.P[:,2])/6,0,1)*(n=='GPS'))[:,None]; F.append(Fil(n,f.P,f.d,f.a,f.b,f.ign,f.mob,f.grp))
import time; t=time.time(); relaxe(s,F,it=600 if g=='h' else 780,laisse=2.5 if g=='h' else .5 if g=='p20' else 1.5,marge=.3); print(round(time.time()-t),'s'); pickle.dump(F,open(S+f'Fk_{g}{"m" if ORD<0 else ""}.pkl','wb'))
