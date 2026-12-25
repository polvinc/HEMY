"""gathers all the cables in one json for tools/cables.py"""
import pickle,json,sys; from cab import *; from scipy.spatial import ConvexHull
F={k:pickle.load(open(S+f'G{"k_bm" if k=="k_b" else k}.pkl','rb')) for k in('20','k_p','k_b','k_h','k_p20')}
COL=dict(bleu='bleu',rouge='rouge',noir='noir',vert='vert',jaune='jaune')
def cable(src,cle,label,note,L):
    """L = (name of the wire in the calculation, name shown, colour)"""
    W=[]
    for n,mot,c in L:
        K=[f for f in F[src] if f.nom==n]; assert K,n
        for i,f in enumerate(K):
            P,e=noeuds(f.P,.06); W.append(dict(nom=mot+(f' {i+1}' if len(K)>1 else '')+' ('+n.replace(' '+c,'').replace(' +','').replace(' -','')+')',couleur=c,d=f.d,points=P)); mx.append(e)
    lon=[np.linalg.norm(np.diff(np.array(f.P),axis=0),axis=1).sum() for n,_,_ in L for f in F[src] if f.nom==n]; return dict(cle=cle,label=label,note=note+f'. Drawn length: {max(lon):.0f} mm, without slack',fils=W)
mx=[]; Q=lambda n:[(n+' '+c,'wire '+c,c) for c in('bleu','rouge','noir','vert')]; C3=lambda n:[(n+' '+c,'wire '+c,c) for c in('noir','jaune','rouge')]
COM=lambda s:[cable(s,'cab_motad','C07 Cable of the RA motor (4 wires)','Va au bornier MOT1',Q('RA motor')),cable(s,'cab_motdec','C07 Cable of the DEC motor (4 wires)','Va au bornier MOT2',Q('DEC motor')),
 cable(s,'cab_frein','C15 Cable of the brake (2 yellow wires)','Va au bornier P3',[('frein','yellow wire','jaune')]),cable(s,'cab_gps','C17 Cable of the GPS antenna','Thin coaxial cable to JP1',[('GPS','coaxial','noir')]),cable(s,'cab_wifi','C16 Wi-Fi cable (SMA to U.FL)','Coaxial cable to the Wi-Fi module. Suggested path',[('Wi-Fi','coaxial','beige')])]
D={'parts/cables/Cables v2.0':COM('20')+[cable('20','cab_usb','USB cable, from the DEC shaft to PCB09','Fixed part, in the main frame',[('USB','shielded cable','gris')]),cable('20','cab_12v','12 V cable, from the DEC shaft to IN1 (2 wires)','Fixed part, in the main frame',[('12 V +','white wire +','blanc'),('12 V -','black wire -','noir')]),
  cable('k_p20','cab_usb_p','USB cable, from PCB07 to the DEC shaft','Part that turns with the saddle',[('saddle USB','shielded cable','gris'),('saddle USB ground','ground wire','noir'),('saddle USB D+','wire D+','vert'),('saddle USB +5 V','wire +5 V','rouge'),('saddle USB D-','wire D-','blanc')]),cable('k_p20','cab_12v_p','12 V cable, from PCB07 to the DEC shaft (2 wires)','Part that turns with the saddle',[('saddle 12 V +','white wire +','blanc'),('saddle 12 V -','black wire -','noir')])],
 'parts/cables/Cables with the kits':COM('k_h')+[cable('k_h','cab_usb','SD USB cable, from the DEC tube to PCB09','Fixed part: makes a loop beside the RA motor',[('USB','shielded cable','gris')]),cable('k_h','cab_12v','SD 12 V cable, in the DEC tube (2 wires)','Fixed part, joins the wires "saddle to SADDLE"',[('12 V +','red wire +','rouge'),('12 V -','black wire -','noir')]),
  cable('k_h','cab_in1','PW IN1 cable, from the fuse board to the main board (2 wires)','18 AWG',[('IN1 +','red wire +','rouge'),('IN1 -','black wire -','noir')]),cable('k_h','cab_capad','HM RA sensor cable (3 wires)','Va aux pastilles H1',C3('RA sensor')),cable('k_h','cab_capdec','HM DEC sensor cable (3 wires)','Va aux pastilles H1',C3('DEC sensor')),
  cable('k_p','cab_usb_p','SD USB cable, from the USB-C board to the DEC tube','Part that turns with the saddle',[('saddle USB','shielded cable','gris'),('saddle USB shield','shield wire','acier'),('saddle USB ground','ground wire','noir'),('saddle USB D+','wire D+','vert'),('saddle USB D-','wire D-','blanc'),('saddle USB +5 V','wire +5 V','rouge')]),cable('k_p','cab_12v_p','SD 12 V cable, from the 12 V board to the DEC tube (2 wires)','Part that turns with the saddle. 16 AWG',[('saddle 12 V +','red wire +','rouge'),('saddle 12 V -','black wire -','noir')]),
  cable('k_b','cab_bride','PW Flange wires (3 wires)','XT60, F3 and RA tube. Part fixed to the ground. 16 AWG',[('XT60 + to F3','red wire +, inlet to F3','rouge'),('F3 to tube +','red wire +, F3 to tube','rouge'),('XT60 - to tube','black wire -, inlet to tube','noir')])]}
def bande(cle,label,note,z,ronds,b,tete,e=1.1):
    """cable tie: contour around circles (x,y,r) at height z, width b, head at point tete"""
    a=np.linspace(0,2*np.pi,48,endpoint=False); X=np.concatenate([np.c_[x+(r+.05)*np.cos(a),y+(r+.05)*np.sin(a)] for x,y,r in ronds]); H=X[ConvexHull(X).vertices]
    # few points: keep the corners of the hull that matter
    K=[H[0]]
    for p in H[1:]:
        if np.linalg.norm(p-K[-1])>.45: K.append(p)
    return dict(cle=cle,label=label,note=note,z=z,b=b,e=e,contour=[[round(float(c),3) for c in p] for p in K],tete=tete)
def a_z(src,noms,z,cote=None):
    R=[]
    for f in F[src]:
        if f.nom.startswith(noms):
            P=ech(f.P,.2); k=np.flatnonzero(np.diff(np.sign(P[:,2]-z))); R+=[(P[i][0],P[i][1],f.d/2) for i in k if cote is None or cote(P[i])]
    return R
for key,src,no in(('parts/cables/Cables v2.0','20',('moteur',)),('parts/cables/Cables with the kits','k_h',('moteur',))):
    r=[q for zz in(98.45,99.7,100.95) for q in a_z(src,no,zz) if q[0]<-6 and q[1]>-8.5]; print(key,'wires at the C23 cable tie',np.round(r,1).tolist()); D[key].append(bande('col_mot','Cable tie 2.5 mm - motor cables on spacer C23','Holds the two motor cables',98.45,[(-3.5,0,3.2)]+r,2.5,None))
A8=np.radians(-8.585); c=np.array([24.38,-24.27]); u,v=np.array([np.cos(A8),np.sin(A8)]),np.array([-np.sin(A8),np.cos(A8)]); m4=[tuple(c+u*i*(21.1-2.3)+v*j*(21.1-2.3))+(2.35,) for i in(1,-1) for j in(1,-1)]
for k,z in(('col_usb1',73.),('col_usb2',67.)):
    r=a_z('k_h',('USB',),z,lambda p:p[0]>-8); print(k,np.round(r,1).tolist()); D['parts/cables/Cables with the kits'].append(bande(k,f'Cable tie 3.6 x 300 - USB cable on the RA motor ({"haut" if z>70 else "bas"})','Holds the USB cable against the RA motor',z-1.8,m4+r,3.6,None))
D['parts/bought/Spring']=[dict(cle='c22',label='C22 Spring Ø8 x 25 (compressed)',note='Between the saddle and the clamp. Free length 25 mm, drawn at 9 mm. Wire Ø0.8 and number of coils are assumed',haut=8.2,spires=8,r=3.6,d=.8)]
json.dump(D,open(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/json/cables.json','w'),ensure_ascii=False); print({k:[(c['cle'],[len(w['points']) for w in c.get('fils',[])]) for c in v] for k,v in D.items()},'max difference',round(max(mx),2))
