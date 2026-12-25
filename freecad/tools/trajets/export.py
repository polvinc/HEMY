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
    lon=[np.linalg.norm(np.diff(np.array(f.P),axis=0),axis=1).sum() for n,_,_ in L for f in F[src] if f.nom==n]; return dict(cle=cle,label=label,note=note+f'. Longueur dessinée : {max(lon):.0f} mm, sans mou',fils=W)
mx=[]; Q=lambda n:[(n+' '+c,'fil '+c,c) for c in('bleu','rouge','noir','vert')]; C3=lambda n:[(n+' '+c,'fil '+c,c) for c in('noir','jaune','rouge')]
COM=lambda s:[cable(s,'cab_motad','C07 Câble du moteur AD (4 fils)','Va au bornier MOT1',Q('moteur AD')),cable(s,'cab_motdec','C07 Câble du moteur DEC (4 fils)','Va au bornier MOT2',Q('moteur DEC')),
 cable(s,'cab_frein','C15 Câble du frein (2 fils jaunes)','Va au bornier P3',[('frein','fil jaune','jaune')]),cable(s,'cab_gps','C17 Câble de l\'antenne GPS','Coaxial fin vers JP1',[('GPS','coaxial','noir')]),cable(s,'cab_wifi','C16 Câble Wi-Fi (SMA vers U.FL)','Coaxial vers le module Wi-Fi. Trajet proposé',[('Wi-Fi','coaxial','beige')])]
D={'parts/cables/Cables v2.0':COM('20')+[cable('20','cab_usb','Câble USB, de l\'arbre DEC à PCB09','Partie fixe, dans le châssis',[('USB','câble blindé','gris')]),cable('20','cab_12v','Câble 12 V, de l\'arbre DEC à IN1 (2 fils)','Partie fixe, dans le châssis',[('12 V +','fil + blanc','blanc'),('12 V -','fil - noir','noir')]),
  cable('k_p20','cab_usb_p','Câble USB, de PCB07 à l\'arbre DEC','Partie qui tourne avec la platine',[('platine USB','câble blindé','gris'),('platine USB masse','fil masse','noir'),('platine USB D+','fil D+','vert'),('platine USB +5 V','fil +5 V','rouge'),('platine USB D-','fil D-','blanc')]),cable('k_p20','cab_12v_p','Câble 12 V, de PCB07 à l\'arbre DEC (2 fils)','Partie qui tourne avec la platine',[('platine 12 V +','fil + blanc','blanc'),('platine 12 V -','fil - noir','noir')])],
 'parts/cables/Cables kits':COM('k_h')+[cable('k_h','cab_usb','Platine : Câble USB, du tube DEC à PCB09','Partie fixe : fait une boucle à côté du moteur AD',[('USB','câble blindé','gris')]),cable('k_h','cab_12v','Platine : Câble 12 V, dans le tube DEC (2 fils)','Partie fixe, rejoint les fils « platine vers PLATINE »',[('12 V +','fil + rouge','rouge'),('12 V -','fil - noir','noir')]),
  cable('k_h','cab_in1','Alimentation : Câble IN1, de la carte à fusibles à la carte principale (2 fils)','18 AWG',[('IN1 +','fil + rouge','rouge'),('IN1 -','fil - noir','noir')]),cable('k_h','cab_capad','Home : Câble du capteur AD (3 fils)','Va aux pastilles H1',C3('capteur AD')),cable('k_h','cab_capdec','Home : Câble du capteur DEC (3 fils)','Va aux pastilles H1',C3('capteur DEC')),
  cable('k_p','cab_usb_p','Platine : Câble USB, de la carte USB-C au tube DEC','Partie qui tourne avec la platine',[('platine USB','câble blindé','gris'),('platine USB blindage','fil blindage','acier'),('platine USB masse','fil masse','noir'),('platine USB D+','fil D+','vert'),('platine USB D-','fil D-','blanc'),('platine USB +5 V','fil +5 V','rouge')]),cable('k_p','cab_12v_p','Platine : Câble 12 V, de la carte 12 V au tube DEC (2 fils)','Partie qui tourne avec la platine. 16 AWG',[('platine 12 V +','fil + rouge','rouge'),('platine 12 V -','fil - noir','noir')]),
  cable('k_b','cab_bride','Alimentation : Fils de la bride : XT60, F3 et tube AD (3 fils)','Partie fixe au sol. 16 AWG',[('XT60 + vers F3','fil + rouge, prise vers F3','rouge'),('F3 vers tube +','fil + rouge, F3 vers tube','rouge'),('XT60 - vers tube','fil - noir, prise vers tube','noir')])]}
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
for key,src,no in(('parts/cables/Cables v2.0','20',('moteur',)),('parts/cables/Cables kits','k_h',('moteur',))):
    r=[q for zz in(98.45,99.7,100.95) for q in a_z(src,no,zz) if q[0]<-6 and q[1]>-8.5]; print(key,'fils au collier C23',np.round(r,1).tolist()); D[key].append(bande('col_mot','Collier 2,5 mm - câbles des moteurs sur l\'entretoise C23','Tient les deux câbles des moteurs',98.45,[(-3.5,0,3.2)]+r,2.5,None))
A8=np.radians(-8.585); c=np.array([24.38,-24.27]); u,v=np.array([np.cos(A8),np.sin(A8)]),np.array([-np.sin(A8),np.cos(A8)]); m4=[tuple(c+u*i*(21.1-2.3)+v*j*(21.1-2.3))+(2.35,) for i in(1,-1) for j in(1,-1)]
for k,z in(('col_usb1',73.),('col_usb2',67.)):
    r=a_z('k_h',('USB',),z,lambda p:p[0]>-8); print(k,np.round(r,1).tolist()); D['parts/cables/Cables kits'].append(bande(k,f'Collier 3,6 x 300 - câble USB sur le moteur AD ({"haut" if z>70 else "bas"})','Tient le câble USB contre le moteur AD',z-1.8,m4+r,3.6,None))
D['parts/bought/Ressort']=[dict(cle='c22',label='C22 Ressort Ø8 x 25 (comprimé)',note='Entre la platine et la mâchoire. Longueur libre 25 mm, dessiné à 9 mm. Fil Ø0,8 et nombre de spires supposés',haut=8.2,spires=8,r=3.6,d=.8)]
json.dump(D,open(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/json/cables.json','w'),ensure_ascii=False); print({k:[(c['cle'],[len(w['points']) for w in c.get('fils',[])]) for c in v] for k,v in D.items()},'écart maxi',round(max(mx),2))
