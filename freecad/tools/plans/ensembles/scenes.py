"""The assembly pictures: which sub-assemblies, seen from where, and how they come apart. No FreeCAD here.
A step = (direction, what, options): the parts of `what` go together along the direction, just far enough to be clear of what is already placed.
`what` = regular expression on "sub-assembly/label"; options: ou = test on the box (x0,y0,z0,x1,y1,z1), jeu = gap in mm, plus = extra distance."""
import json, os, re, math, sys
ICI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(os.path.dirname(ICI))); import codes
R=json.load(open(ICI+'/boites.json'))
X,Y,Z=(1,0,0),(0,1,0),(0,0,1); mX,mY,mZ=(-1,0,0),(0,-1,0),(0,0,-1); ISO=(1,1.1,-.7)
def qte(p): q=re.search(r'\(×(\d+)\)',p['label']); return int(q[1]) if q else len(p['M'])
def boite(M,b):
    """box moved by a matrix (only its corners)"""
    if M is None: return b
    P=[(b[i],b[j],b[k]) for i in(0,3) for j in(1,4) for k in(2,5)]; Q=[[sum(M[r][c]*p[c] for c in range(3))+M[r][3] for r in range(3)] for p in P]; return [min(q[r] for q in Q) for r in range(3)]+[max(q[r] for q in Q) for r in range(3)]
def mul(a,b): return b if a is None else [[sum(a[i][k]*b[k][j] for k in range(3))+(a[i][3] if j==3 else 0) for j in range(4)] for i in range(3)]
# the M2 screws of the Homing kit are drawn as one block with their nut: here they come apart. Box of the block in its own axes (the screw lies along X)
SEP={'m2x10a':((9.33,34.83,2.2),(21.33,48.7,6.2)),'m2x10d':((4.33,34.74,2.2),(16.33,48.61,6.2))}
def forme(App,Part,sh,i):
    """the shape to draw: the whole part, or only the screw or the nut of a block of SEP"""
    q=i.get('forme')
    if not q: return sh
    if q=='frein':      # holes that touch the edge of a plate: FreeCAD draws a square instead of this face. 0.005 mm less and it is right
        L=[]
        for s in sh.Solids:
            if not s.isValid(): b=s.BoundBox; s=s.copy(); s.fixTolerance(1e-3); s=s.common(Part.makeBox(b.XLength+4,b.YLength+4,b.ZLength+1-.005,App.Vector(b.XMin-2,b.YMin-2,b.ZMin-1))).Solids[0]
            L.append(s)
        return Part.Compound(L)
    L=[]
    for s in sh.Solids:
        b=s.BoundBox; x,c=b.XMin,App.Vector(b.XMin,b.Center.y,b.Center.z); X=App.Vector(1,0,0); bte=lambda a,e:Part.makeBox(e-a,20,20,App.Vector(x+a,c.y-10,c.z-10)); cyl=lambda r,a,e:Part.makeCylinder(r,e-a,c+X*a,X)
        L.append(s.common(bte(-1,9)).fuse(cyl(1,8.9,12)).removeSplitter() if q=='vis' else s.common(bte(10.25,11.85)).cut(cyl(.95,9,13)))
    return Part.Compound(L)
# screws of the original 3D model that the assembly guide has replaced since: the lists give the ones of the guide
GUIDE={'S18 Vis bombée M4x8 - châssis A sur cubes':'S18 Vis bombée M4x10 - châssis A sur cubes, rondelle M4 de 0,8 mm S24 sous la tête','S06 Vis CHC M3x30 - bride sur réducteur AD':'S06 Vis CHC M3x30 - bride sur réducteur AD, classe 12.9','PCB08 Carte 12 V de la bride':'PCB08 Carte 12 V de la bride (facultative)','C21 Support de chercheur':'C21 Support de chercheur (facultatif)','S08 Vis bombée M5x10 - support de chercheur':'S08 Vis bombée M5x10 - support de chercheur, trous du haut et du bas','S23 Vis bombée M5x8 - support de chercheur':'S23 Vis bombée M5x8 - support de chercheur, trous des côtés : jamais plus longue','C08 Arbre du frein Ø5x40':'C08 Arbre du frein Ø5x40, avec un méplat','Alimentation : Connecteur ENTRÉE MR30':'Alimentation : Paire de connecteurs ENTRÉE, MR30','Alimentation : Connecteur PLATINE XT30U':'Alimentation : Paire de connecteurs PLATINE, XT30U','S08 Vis bombée M5x10 - poignée':'Vis M4 - poignée, livrées avec elle','S17 Vis bombée M3x6 - plaques latérales':'S16 Vis bombée M3x5 - plaques latérales','S08 Vis bombée M5x10 - plaque Vixen':'S25 Vis bombée M5x12 - plaque Vixen, classe 8.8 ou plus'}
GN='Visserie : la liste suit le guide de montage. Le modèle 3D montre encore '
def guide(l): m=re.match(r'(.*?)( ?\(×\d+\))?$',l); return GUIDE.get(m[1],m[1])+(m[2] or '')
def monte(sc):
    """all the parts of a scene with their final places"""
    I=[]
    def met(k,M):
        for p in R[k]['pieces']:
            if 'sans' in sc and re.search(sc['sans'],k+'/'+p['label']): continue
            if p['objet'] in SEP:
                (a0,b0,c0),(a1,b1,c1)=SEP[p['objet']]
                for t,f,q in(('Vis M2x10','vis',(a0,b0,c0,a1,b1,c1)),('Écrou M2','ecrou',(a0+10.25,b0,c0,a0+11.85,b1,c1))):
                    for n,m in enumerate(p['M']): l=p['label'].replace('Vis M2x10',t); I.append(dict(se=k,nom=k+'/'+l,key=p['key']+f,n=n,M=mul(M,m),b=boite(mul(M,m),q),dep=[0,0,0],mis=False,fant=False,label=l,qte=qte(p),fichier=p['fichier'],objet=p['objet'],note=p['note'],g=p['g'],forme=f))
                continue
            for n,(m,b) in enumerate(zip(p['M'],p['boites'])): I.append(dict(forme='frein' if p['objet']=='frein' else None,se=k,nom=k+'/'+p['label'],key=p['key'],n=n,M=mul(M,m),b=boite(M,b),dep=[0,0,0],mis=False,fant=False,label=guide(p['label']),qte=qte(p),fichier=p['fichier'],objet=p['objet'],note=p['note'],g=p['g']))
        for a,m in R[k]['sub']: met(a,mul(M,m))
    for s in sc['se']: k,M=s if isinstance(s,(tuple,list)) else (s,None); met(k,M)
    for i in I: i['fant']=bool(sc.get('fantome') and re.search(sc['fantome'],i['nom']))
    fixes=sc.get('fixe','$^'); plus=lambda i,d,q:[a+q*c for a,c in zip(i['dep'],d)]
    for i in I: i['mis']=bool(re.search(fixes,i['nom']))
    def reel(i): return [i['b'][r]+i['dep'][r%3] for r in range(6)]
    for et in sc.get('eclate',[]):
        d,quoi,o=(*et,{})[:3] if len(et)<4 else et; n=math.sqrt(sum(c*c for c in d)); d=[c/n for c in d]; jeu=o.get('jeu',sc.get('jeu',8)); a=max(range(3),key=lambda r:abs(d[r])); sg=1 if d[a]>0 else -1; ot=[r for r in range(3) if r!=a]
        G=[i for i in I if not i['mis'] and re.search(quoi,i['nom']) and (o.get('ou') is None or o['ou'](i['b']))]
        if not G: raise SystemExit(f'{sc["titre"]}: rien pour {quoi}')
        if o.get('avec'):      # starts from where this other part went
            z=next(i for i in I if re.search(o['avec'],i['nom']) and i['mis'] and (o.get('ou') is None or not o.get('meme') or o['ou'](i['b'])))['dep']
            for i in G: i['dep']=list(z)
        q=0.
        for i in G:
            b=reel(i)
            for j in I:
                if not j['mis']: continue
                c=reel(j)
                if all(b[r]<c[r+3]-.3 and b[r+3]>c[r]+.3 for r in ot): q=max(q,(c[a+3]-b[a]+jeu) if sg>0 else (b[a+3]-c[a]+jeu))
        q+=o.get('plus',0); q=o.get('de',q)
        for i in G: i['dep']=plus(i,d,q); i['mis']=True
    for i in I:
        if not i['mis'] and sc.get('eclate'): raise SystemExit(f'{sc["titre"]}: pas de règle pour {i["nom"]}')
    return I
haut=lambda b:b[5]>115; bas=lambda b:b[2]<20; gy=lambda b:b[1]<-30; dy=lambda b:b[4]>30
S={}
# ---------------------------------------------------------------- v2.0
S['pied']=dict(ref='HEMY2-E1',titre='Pied AD',se=['pied'],vue=(1,1.3,-.75),fixe='red_sortie|Bride de sortie du réducteur',eclate=[(mZ,'PCB08'),(mZ,'A11'),(mZ,'S06'),(mZ,'Vixen 80'),(mZ,'S08')],notes=[GN+'des M5x10 sous la plaque Vixen, trop courtes.','La carte 12 V se fixe par le dessus avec une vis M3x6 (S17), pas dessinée. Jamais plus longue : elle toucherait la plaque Vixen.'])
S['chassis']=dict(ref='HEMY2-E2',titre='Châssis et plaques',se=['chassis','fermeture'],vue=(1,1.1,-.7),jeu=14,fixe='A01',eclate=[(Z,'C10',dict(ou=bas,jeu=10)),(mZ,'M4x8 - châssis A'),(mX,'A02',dict(plus=22)),(X,'C10|C09',dict(plus=0,de=0)),(mX,'M4x10 - châssis B'),
  (X,'A06',dict(plus=46)),(X,'2b|plaque inférieure',dict()),(Z,'A05',dict(plus=26)),(Z,'plaque supérieure'),(Z,'Poignée'),(mZ,'M5x10 - poignée',dict(avec='A05',de=16)),(mY,'A03',dict(plus=26)),(mY,'latérale A \\(|M3x6 - plaques',dict(ou=gy)),(Y,'A04',dict(plus=26)),(Y,'latérale B \\(|M3x6 - plaques',dict(ou=dy)),(mY,'Support de chercheur$|C21'),(mY,'M5x10 - support|M5x8 - support')],notes=[GN+'des M4x8 sous le châssis A, des M5x10 pour la poignée et des M3x6 aux plaques latérales : ne pas les monter.'])
S['ad']=dict(ref='HEMY2-E3',titre='Axe AD, motorisation',se=['ad'],sans='^frein/',vue=(1,1.3,-.8),jeu=7,fixe='Réducteur AD, corps',eclate=[(mZ,'M3x30 - réducteur|M3x35'),(Z,'S02'),(Z,'S10'),(Z,'générateur',dict(plus=6)),(Z,'S07',dict(jeu=12)),(Z,'A12',dict(jeu=10)),(Z,'C04'),(Z,'S13'),(Z,'S12'),(Z,'A08'),(Z,'C11'),(Z,'C02'),(Z,'Moteur AD')])
S['frein']=dict(ref='HEMY2-E3b',titre='Bloc frein',se=['frein'],vue=(1,1.3,-.8),jeu=6,fixe='côté châssis',eclate=[(mZ,'S05',dict(ou=lambda b:b[2]<40)),(Z,'C05',dict(ou=lambda b:b[2]<40)),(Z,'S03',dict(ou=lambda b:b[2]<40)),(Z,'C01'),(Z,'S03'),(Z,'C08'),(Z,'C05'),(Z,'C12'),(Z,'S09'),(Z,'S01',dict(jeu=3)),(Z,'côté frein'),(Z,'S05'),(Z,'C15'),(Z,'S04')],notes=['Passer la courroie AD (C04, plan HEMY2-E3) autour de la poulie avant de fermer le bloc : c\'est une boucle fermée.','Les vis M2x10 se montent à l\'intérieur du frein, à la place des siennes : il faut l\'ouvrir. Voir l\'étape 3.1 du guide de montage.','La petite vis qui reste sur la bride du frein fait partie du frein acheté.'])
S['dec']=dict(ref='HEMY2-E4',titre='Axe DEC, motorisation',se=['dec'],vue=(-1,1.2,-.75),jeu=7,fixe='Réducteur DEC, corps',eclate=[(mX,'M3x30 - réducteur|M3x35'),(X,'S02'),(X,'S10'),(X,'générateur',dict(plus=6)),(X,'A12',dict(jeu=6)),(Z,'S07',dict(avec='A12',de=26)),(X,'C03'),(X,'S13'),(X,'S12'),(X,'A08'),(X,'C11'),(X,'C02'),(X,'Moteur DEC')])
S['elec']=dict(ref='HEMY2-E5',titre='Électronique et GPS',se=['elec','usb'],vue=(1,1.3,-.8),jeu=9,fixe='PCB01',eclate=[(Z,'C13'),(Z,'M3x6 - carte'),(mZ,'C23',dict(jeu=7)),(mZ,'PCB09',dict(jeu=7)),(mZ,'M3x6 - adaptateur',dict(jeu=7)),(Z,'S10',dict(de=0)),(Z,'B03',dict(jeu=6)),(Z,'C17'),(Z,'B02'),(Z,'S11'),(Z,'C16',dict(de=0)),(Z,'C19')],notes=['Pas dessinées : une vis M3x6 (S17) dans l\'autre coin de la carte, et une vis M3x5 (S16) sur le Teensy.','Sans l\'adaptateur USB, la vis qui le tient va dans le coin de la carte, à la place de l\'entretoise M3x11.'])
S['platine']=dict(ref='HEMY2-E6',titre='Platine DEC',se=['platine'],vue=(1,1.0,-.65),jeu=9,fixe='A09',eclate=[(X,'Bride de sortie du réducteur',dict(plus=8)),(X,'PCB07 Carte'),(X,'Câble',dict(jeu=4)),(X,'B01'),(mX,'S06'),(Y,'C22',dict(jeu=16)),(Y,'A10',dict(jeu=14)),(Y,'C20')],notes=['Vis M3x30, classe 12.9 : en monter 9. Deux trous restent vides, voir l\'étape 12 du guide de montage.'])
# general exploded view: whole sub-assemblies, numbered like their sheets
S['v20-eclate']=dict(ref='HEMY2-E0',plans='E1 à E7',titre='Vue éclatée générale',se=['pied','chassis','fermeture','ad','dec','elec','platine','usb'],par_se=True,vue=(1,1.1,-.7),jeu=16,fixe='^ad/|^frein/',eclate=[(mZ,'chassis/(A01|S18 Vis bombée M4x8)|C10',dict(ou=lambda b:b[2]<20)),(mZ,'pied/',dict(jeu=22)),(Z,'^dec/',dict(plus=6)),(mX,'A02|châssis B|C10',dict(ou=lambda b:b[0]<-40)),(mX,'platine/',dict(jeu=22)),(X,'C10|C09',dict(de=0)),(X,'fermeture/',dict(plus=70)),(Z,'elec/|usb/'),(Z,'A05|plaque supérieure|oignée'),(mY,'A03|latérale A|chercheur|M3x6 - plaques',dict(plus=30,ou=lambda b:b[1]<0)),(Y,'A04|latérale B|M3x6 - plaques',dict(plus=30))],
  num=dict(pied='1',chassis='2',fermeture='2b',ad='3',frein='3b',dec='4',elec='5',usb='5b',platine='6'),se_nom={'1':('Pied AD, fixe sur le trépied ou la base','HEMY2-E1'),'2':('Châssis et plaques','HEMY2-E2'),'2b':('Plaque inférieure, ferme la monture','HEMY2-E2'),'3':('Axe AD, motorisation','HEMY2-E3'),'3b':('Bloc frein','HEMY2-E3b'),'4':('Axe DEC, motorisation','HEMY2-E4'),'5':('Électronique et GPS','HEMY2-E5'),'5b':('Adaptateur USB PCB09','HEMY2-E5'),'6':('Platine DEC','HEMY2-E6')},
  notes=['La monture est dessinée en position home. Axe AD vertical, axe DEC horizontal.','Les câbles ont leur propre plan : HEMY2-E7.','Couleurs : châssis bleu-gris, cubes dorés, impressions 3D sable, visserie noire.'])
S['cables']=dict(ref='HEMY2-E7',titre='Câblage',se=['cables','pied','chassis','ad','dec','elec','platine','usb'],sans='A03|A05|S1[0-9]|S2[0-9]|S0[1-9]|C14|C21|C1[0-3]|C09|C22|C23|B0[1-3]',fantome='^(?!cables/).*/(?!Câble)',vue=(1,1.1,-.7),notes=['Câbles dessinés en position home, sans mou. Les autres pièces sont transparentes.','Les câbles de la platine tournent en DEC : ils passent par le centre du réducteur.'])
# ---------------------------------------------------------------- kits
KITS=['pied21','chassis','ferm26','ad23','dec','plat22','fus21','butyle','capt_ad','capt_dec']; PAS='S0[1-9]|S1[0-9]|S2[0-9]|A06|A03|A05|C14|C21|Vis |Écrou|Rondelle|oncentrepoids'
def place(kit,titre,garde,**k): KS=[x for x in KITS if x not in(['butyle'] if kit!='QT' else [])]; KS=KS if kit=='CW' else ['fermeture' if x=='ferm26' else x for x in KS]; S['p'+codes.KITS[kit][0]]={**dict(ref=f'HEMY-{kit}-E0',kit=kit,titre='Implantation du '+codes.nom(kit),se=KS,sans='S0[1-9]|S1[0-9]|S2[0-9]|C14|C21',fantome=f'^(?!.*(?:{garde}))',vue=(1,1.1,-.7),visibles=True,table=170,notes=['En couleur : les pièces du '+codes.nom(kit)+'. Transparent : la monture v2.0 et les autres kits.']+(['Les vis ne sont pas dans cette liste : voir les plans suivants du kit.'] if kit!='QT' else ['Morceau 2 de la feuille (plaque inférieure) : pas dessiné, car on ne le pose jamais avec le kit Alimentation.'])),**k}
place('PW','','Alimentation :'); place('SD','','Platine :'); place('QT','','Silence :'); place('HM','','Home :',vue=(1,-1.1,-.6)); place('CW','','Contrepoids :',vue=(-1,1.2,-.6))
bt="Boîtier du fusible d'entrée"
S['k21']=dict(ref='HEMY-PW-E1',kit='PW',titre="Pied AD, kit Alimentation",se=['pied21'],sans='Fils de la bride',vue=(.9,-1.2,-.75),fixe='Bride d\'accouplement',eclate=[(mZ,'S06'),(mZ,'C18'),(mZ,'M5x12'),(Z,'Alimentation : Tube',dict(de=34)),(Z,'tube passe-câble',dict(de=50)),(Z,'Drapeau',dict(de=48)),(Z,'C06',dict(de=125)),(Z,'Prise XT60',dict(de=24)),(X,'prise XT60',dict(avec='Prise XT60',de=16)),(Z,'Couvercle',dict(de=46)),(Z,'couvercle',dict(de=58)),(X,'Fiche',dict(de=34)),
  (mX,'Boîtier du',dict(de=34)),(Z,'Carte du fusible',dict(avec=bt,de=24)),(Z,'Toit',dict(avec=bt,de=46)),(mY,'Capot',dict(avec=bt,de=26)),(mY,'Fusible F3$',dict(avec=bt,de=14)),(Z,'charnière',dict(avec='Capot',de=20)),(mX,'M3x20',dict(de=64)),(mX,'M3x8 fraisée - boîtier',dict(de=58))],
  notes=['Les fils de la bride sont dessinés dans l\'assemblage, pas ici.','Le drapeau AD fait partie du kit Home.','Vis M3x30 : classe 12.9. Vis M5x12 : classe 8.8 ou plus.'])
S['f21']=dict(ref='HEMY-PW-E2',kit='PW',titre='Carte à fusibles, kit Alimentation',se=['fus21'],vue=(-1.1,1,-.55),jeu=9,fixe='Berceau',eclate=[(X,'Écrou bas',dict(jeu=5)),(X,'Carte à fusibles$'),(X,'M3x4'),(mZ,'Fusible',dict(avec='Carte à fusibles$',de=40)),(X,'Feuille'),(mX,'Écrou carré',dict(jeu=5)),(mX,'Écran des fils$'),(mX,'M3x8 bombée'),(mX,'Connecteur',dict(jeu=14))],notes=['Berceau gravé 12 (HEMY-PW-07) ou gravé 11 (HEMY-PW-08) : choisir selon la profondeur libre mesurée, voir le guide du kit Alimentation.','Avec le 12 : deux pastilles de mousse de 1 mm au dos, seulement si la profondeur est d\'au moins 11,8 mm.','Avec le 11 : pas de mousse, et une rondelle M3 de 0,5 mm (Ø7 au plus) sous la tête de chaque vis M3x4.','La feuille isolante se colle à l\'intérieur de la plaque inférieure, en face de la carte, pas sur le berceau.','Avec le 11, une deuxième feuille, coupée à 45 x 39,5, se colle au dos du berceau : obligatoire. Voir le plan HEMY-PW-12.','Fusibles MINI, par le bas de la carte. F1 : 3 A avec la platine v2.0, jamais plus ; 10 A seulement avec la nouvelle platine. F2 : 5 A.','Les fils ne sont pas dessinés. Côté carte : MR30 mâle (ENTRÉE) et XT30U femelle (PLATINE).'])
S['k22']=dict(ref='HEMY-SD-E1',kit='SD',titre='Platine DEC, kit Platine',se=['plat22'],sans='Câble',vue=(1,1.0,-.6),jeu=9,fixe='Platine à queue',eclate=[(X,'Platine : Tube',dict(de=36)),(X,'tube passe-câble',dict(de=58)),(X,'C06',dict(de=118)),(X,'Drapeau',dict(de=110)),(mX,'S06'),(mY,'Carte 12|Carte USB',dict(plus=4)),(Z,'M2x8',dict(avec='Carte USB',de=34)),(mX,'Écrou M2',dict(avec='Carte USB',de=26)),(mY,'Tiroir'),(mY,'M3x8 fraisée'),
  (Z,'Plaque d\'arrêt',dict(ou=lambda b:b[2]>70)),(mZ,'Plaque d\'arrêt',dict(ou=lambda b:b[2]<70)),(Z,'plaques d\'arrêt',dict(ou=lambda b:b[2]>70)),(mZ,'plaques d\'arrêt',dict(ou=lambda b:b[2]<70)),(Y,'Filet'),(Y,'C22'),(Y,'A10'),(Y,'C20')],notes=['Mâchoires, molettes, ressorts et rondelles en laiton M6 (S22, une sous chaque molette, pas dessinées) viennent de la monture v2.0.','Les vis M2x8 et les écrous M2 serrent les deux cartes sur la tablette du tiroir : têtes côté carte 12 V, écrous côté carte USB-C.','Le drapeau DEC fait partie du kit Home. Les câbles ne sont pas dessinés ici.','Les têtes de vis sont simplifiées : la nomenclature donne la vraie vis.','Vis M3x30 : classe 12.9. Vis M5x12 : classe 8.8 ou plus.'])
S['k25a']=dict(ref='HEMY-HM-E1',kit='HM',titre='Capteur home AD',se=['capt_ad','pied21'],sans='pied21/(?!Home :)',vue=(-1,1.1,-.7),jeu=8,fixe='Support du capteur',eclate=[(mY,'Carte du capteur|Capteur optique|JST'),(mY,'carte du capteur'),(X,'Contre-mâchoire'),(X,'Écrou M2'),(mX,'Vis M2x10'),(mZ,'Drapeau',dict(jeu=16))],emax=2.4,notes=['Le support se serre sur une entretoise hexagonale du bloc frein : celle qui est libre, du côté de la platine. Le drapeau se glisse sur le tube passe-câble du kit Alimentation.'])
S['k25d']=dict(ref='HEMY-HM-E2',kit='HM',titre='Capteur home DEC',se=['capt_dec','plat22'],sans='plat22/(?!Home :)',vue=(-1,-1.1,-.6),jeu=8,fixe='Support du capteur',eclate=[(mZ,'Carte du capteur|Capteur optique|JST'),(mZ,'carte du capteur'),(Y,'Contre-mâchoire'),(Y,'Écrou M2'),(mY,'Vis M2x10'),(mX,'Drapeau',dict(jeu=16))],emax=2.4,notes=['Le support se serre sur une entretoise hexagonale du moteur DEC. Le drapeau se glisse sur le tube passe-câble du kit Platine.'])
S['k26']=dict(ref='HEMY-CW-E1',kit='CW',titre='Plaque et contrepoids',se=['ferm26'],vue=(-1,1.2,-.5),jeu=16,fixe='A06',eclate=[(X,'Plaque contrepoids'),(X,'plaque contrepoids'),(X,'Barre'),(X,'Bagues',dict(ou=lambda b:b[0]<250,de=94)),(X,'Contrepoids de',dict(de=128)),(X,'Bagues',dict(de=150))],notes=['La plaque se visse par-dessus la plaque inférieure A06, avec quatre vis plus longues.','Vis M3x12 et M4x12 : classe 8.8 ou plus.','La bague extérieure est obligatoire. Le télescope se pose en dernier et s\'enlève en premier.'])
# ---------------------------------------------------------------- Polar Base
import monture as m
PO=m.pose24(48,0); L_=PO['b7']; import math as _m
est,ouest=lambda b:b[0]>0,lambda b:b[3]<0
def cote(sg,ou,j): return [((sg,0,0),j,dict(ou=ou,de=70)),((-sg,0,0),'H04 Rondelle PTFE',dict(avec=j,ou=lambda b:ou(b) and abs(b[0]+b[3])/2<45,de=14))]+[((sg,0,0),p,dict(ou=ou,avec=j,jeu=5)) for p in('H14 Coussinet 16','H11 Bague','H04 Rondelle PTFE','H12 Rondelle M18','P12 Grande bague de centrage','H08','H13','H12 Rondelle M12','H11 Vis')]+[((sg,0,0),'H15 Vis',dict(ou=ou,avec=j,de=26)),((sg,0,0),'H15 Écrou',dict(ou=ou,avec=j,de=14)),(Z,'H23 Vis M4',dict(ou=ou,avec=j,de=34))]
S['b12']=dict(ref='HEMY-PB-E1',kit='PB',titre='Base 1 et 2, pied et écrou d\'azimut',se=['b1',('b2',PO['b2'])],vue=(1,1.1,-.6),jeu=8,fixe='B01',eclate=[(Z,'H02'),(Z,'B08',dict(jeu=14)),(mY,'H23',dict(avec='B08',de=16)),(Z,'P07'),(mZ,'H12'),(mZ,'H05'),(mZ,'P12 Petite',dict(jeu=5)),(mZ,'H22')])
S['b3']=dict(ref='HEMY-PB-E2',kit='PB',titre='Base 3, plateau d\'azimut et joues',se=['b3'],vue=(1,1.3,-.75),jeu=8,fmt='A2',fixe='B02',eclate=[(mZ,'H03',dict(jeu=26))]+[(mZ,p,dict(jeu=18 if 'Collerette' in p else 14 if 'mince' in p or 'M8' in p else 5)) for p in('H04 Collerette','P12 Bague de centrage mince','H12 Rondelle M8','H12 Rondelle M6','H05','P12 Petite bague de centrage','H22 Vis M6x20')]+cote(1,est,'B03E')+cote(-1,ouest,'B03W')+[(mZ,'H22 Vis CHC M6x16',dict(de=30)),(mX,'P10',dict(avec='B03W',de=16)),(mX,'H14 Coussinet 6',dict(de=22))],notes=['Avant de monter les joues : fixer l\'attache du câble 12 V (H25) sur le plateau avec la vis M5x10 (H23). Elle n\'est pas dessinée, et on ne peut plus l\'atteindre ensuite.'])
S['b3v']=dict(ref='HEMY-PB-E3',kit='PB',titre='Base 3b, volant d\'azimut',se=['b3v'],vue=(1,1.1,-.6),jeu=7,fixe='P02',eclate=[(X,'H17 Écrou M6'),(X,'H17 Écrou bas'),(mX,'H06'),(mX,'H12',dict(ou=lambda b:b[0]>-45)),(mX,'H10',dict(ou=lambda b:b[0]>-45)),(mX,'H10'),(mX,'H12'),(mX,'H16')],notes=['Ordre de montage le long de la vis. La joue ouest B03W se place entre les deux butées H10.'])
S['b4']=dict(ref='HEMY-PB-E4',kit='PB',titre='Base 4, berceau',se=['b4','b4m','bk5'],vue=(-1,1.2,-.7),jeu=8,fixe='B04',eclate=[(Z,'H20'),(Z,'H21'),(mZ,'H23'),(X,'H04'),(X,'H12'),(X,'H13'),(X,'H07'),(X,'H11'),(X,'P03'),(mX,'P11',dict(jeu=22)),(mX,'P18',dict(jeu=26)),(mY,'K09 Vis',dict(avec='P18',de=18)),(Y,'K09 Écrou',dict(avec='P18',de=12))],notes=['P11 (version à la main) OU P18 (kit moteurs) : jamais les deux.','Les six vis M5x16 H23 tiennent la bride de la monture.'])
S['b567']=dict(ref='HEMY-PB-E5',kit='PB',titre='Base 5, 6 et 7, jambe de force',se=['b5','b6',('b7',m.M((0,0,_m.dist([PO['b7'][r][3] for r in range(3)],[PO['b5'][r][3] for r in range(3)]))))],vue=(1,1.2,-.6),jeu=7,fixe='B05',eclate=[(mZ,'H09',dict(ou=lambda b:b[2]<0)),(Z,'H09'),(Z,'H07'),(Z,'H18'),(Z,'H19'),(mZ,'B06',dict(plus=4)),(mZ,'H17',dict(jeu=4)),(mZ,'P01'),(mZ,'H21',dict(jeu=17)),(Z,'B07'),(Z,'H16')])
S['bk12']=dict(ref='HEMY-PB-E6',kit='PB',titre='Kit moteurs, azimut',se=['bk1','bk2'],vue=(1,1.1,-.6),jeu=8,fixe='K01',eclate=[(mX,'K05 Rondelle'),(mX,'K02'),(mX,'P04'),(mX,'K05 Écrou M3',dict(avec='P04',de=9)),(mY,'K05 Vis sans tête',dict(avec='P04',de=30)),(mX,'K04',dict(jeu=14)),(mX,'P05'),(mX,'K05 Vis')],notes=['Le repère « ALT » gravé sur le capot P05 montre la place du fin de course d\'altitude, plan HEMY-PB-E8.'])
S['bk3']=dict(ref='HEMY-PB-E7',kit='PB',titre='Kit moteurs, altitude',se=['bk3'],vue=(1,-.3,.6),jeu=8,fixe='K01',eclate=[(mZ,'K05 Rondelle'),(mZ,'moteur d\'altitude'),(mZ,'K02'),(mZ,'K04'),(mZ,'P06'),(mZ,'capot')],notes=['Vue de dessous. Le moteur se fixe sous la traverse B05, qui n\'est pas dessinée ici.'])
S['bk4']=dict(ref='HEMY-PB-E8',kit='PB',titre='Kit moteurs, fins de course',se=['bk4'],vue=(-1,1.2,-.55),jeu=8,fixe='P15 Bloc',eclate=[(Z,'P16',dict(de=30)),(Y,'Écrou M2 - fin de course AZ-',dict(avec='P16',de=9)),(Z,'P17',dict(de=22)),(X,'Écrou M3',dict(de=30)),(X,'M3x12',dict(de=42)),
  (mY,'Fin de course AZ-|galets',dict(ou=lambda b:b[4]<-69,de=16)),(mY,'M2x12',dict(ou=lambda b:b[1]<-72,de=32)),(mZ,'Fin de course AZ\\+|galets',dict(ou=lambda b:b[0]>45,de=20)),(mZ,'Écrou M2 - fin de course AZ\\+',dict(de=32)),(Z,'M2x12',dict(de=40)),
  (X,'Fin de course altitude|galets',dict(de=46)),(X,'M2x10',dict(de=26)),(X,'Écrou M2 - fin de course altitude',dict(de=58))],notes=['Le fin de course d\'altitude se visse sur le capot P05. Il est dessiné ici plus près du bloc P15.'])
S['bk6']=dict(ref='HEMY-PB-E9',kit='PB',titre='Kit moteurs, boîtier de commande',se=['bk6'],vue=(-1,-1.2,-.9),jeu=50,fixe='P13',eclate=[(Z,'P14')],notes=['Carte, relais, prises et ventilateur ne sont pas dessinés : voir le guide de la commande.','Une sangle tient le boîtier sur un pied du trépied.'],emax=1.2)
BG=['b1','b2','b3','b3v','b4','b5','b6','b7','bk1','bk2','bk3','bk4','bk5']; g_=lambda *L:'^('+'|'.join(L)+')/'
S['base']=dict(ref='HEMY-PB-E0',plans='E1 à E9',kit='PB',titre='Base polaire, vue éclatée générale',se=[(k,PO[k]) for k in BG],par_se=True,vue=(1,1.15,-.55),jeu=12,fixe=g_('b3'),eclate=[(mZ,g_('b1'),dict(jeu=26)),(mY,g_('b2'),dict(de=46)),(mX,g_('b3v'),dict(de=58)),(mX,g_('bk2'),dict(avec='^b3v/',de=22)),(mX,g_('bk1'),dict(de=120)),(Z,g_('b4'),dict(de=95)),(mX,g_('bk5'),dict(avec='^b4/',de=40)),(mY,g_('b5','b6','bk3'),dict(de=95)),(mY,g_('b7'),dict(de=60)),((.7,-1,0),g_('bk4'),dict(de=85))],
  but={'K1':'Moteur','K3':'Moteur','6':'P01','7':'H16','K4':'P15|Bloc'},num={**{k:k[1:] for k in BG if k[1]!='k'},'b3v':'3b',**{k:'K'+k[2:] for k in BG if k[1]=='k'}},se_nom={'1':('Pied, vissé sur le trépied','HEMY-PB-E1'),'2':('Écrou d\'azimut','HEMY-PB-E1'),'3':('Plateau d\'azimut et joues','HEMY-PB-E2'),'3b':('Volant d\'azimut','HEMY-PB-E3'),'4':('Berceau, porte la monture','HEMY-PB-E4'),'5':('Traverse, retient l\'écrou et le volant','HEMY-PB-E5'),'6':('Volant d\'altitude','HEMY-PB-E5'),'7':('Vis d\'altitude et son tourillon','HEMY-PB-E5'),'K1':('Moteur d\'azimut (option)','HEMY-PB-E6'),'K2':('Poulie d\'azimut (option)','HEMY-PB-E6'),'K3':('Moteur d\'altitude (option)','HEMY-PB-E7'),'K4':('Fins de course (option)','HEMY-PB-E8'),'K5':('Came et aiguille (option)','HEMY-PB-E4')},
  notes=['Dessinée à 48° de latitude. Réglages : 20 à 65° en latitude, ±8° en azimut. Butées en métal à 19,7 et 65,3°, et à ±8,29°.','Le petit fin de course noir dessiné au centre est celui d\'altitude (K4) : il se visse sur le capot du moteur d\'azimut K1, au repère ALT.','K1 à K5 : kit moteurs, en option. Boîtier de commande : plan HEMY-PB-E9.'])
# whole mounts, not exploded: cover pages and overall sizes
V2=['pied','chassis','fermeture','ad','dec','elec','platine','usb']; mo=PO['monture']; TOUT=[(k,PO[k]) for k in BG]+[(k,mo) for k in('pied24','chassis','ferm26','ad23','dec','elec','plat22','fus21','usb','capt_ad','capt_dec')]
for n,d in dict(d3=(1,1.1,-.7),a3=(-1,1.0,-.6),avant=(1,0,0),arriere=(-1,0,0),droite=(0,1,0),gauche=(0,-1,0)).items(): S['v20-'+n]=dict(ref='',titre='',se=V2,vue=d,seule=True)
S['v20-haut']=dict(ref='',titre='',se=V2,vue=(0,0,-1),haut=(0,1,0),seule=True)
for n,d in dict(droite=((0,1,0),),avant=((1,0,0),),haut=((0,0,-1),(0,1,0))).items():
    for N,L in(('tout',TOUT),('base',[(k,PO[k]) for k in BG])): S[N+'-'+n]=dict(ref='',titre='',se=L,vue=d[0],haut=d[1] if len(d)>1 else (0,0,1),seule=True)
S['tout-a']=dict(ref='',titre='',se=TOUT,vue=(-1,1.15,-.45),seule=True); S['tout-b']=dict(ref='',titre='',se=TOUT,vue=(1,1.15,-.55),seule=True); S['base-3d']=dict(ref='',titre='',se=[(k,PO[k]) for k in BG],vue=(1,1.15,-.55),seule=True)
S['base-main']=dict(ref='',titre='',se=[(k,PO[k]) for k in BG if k[1]!='k']+[('b4m',PO['b4m'])],vue=(1,1.15,-.55),seule=True); S['kits-3d']=dict(ref='',titre='',se=KITS+['elec'],vue=(1,1.1,-.7),seule=True)
def singulier(t): return re.sub(r'^(Mâchoire|Bague|Roulement|Cube|Molette|Ressort)s(?= |$)',r'\1',t)
def pieces(nom):
    """the parts of a scene that are listed; k = number of the part in the map of zones.py"""
    return [dict(i,k=k) for k,i in enumerate(monte(S[nom])) if not i['fant']]
if __name__=='__main__':
    for k,s in S.items():
        if s.get('seule'): continue
        try: I=monte(s)
        except (SystemExit,StopIteration) as e: print('!!',k,repr(e)); continue
        b=[min(i['b'][r]+i['dep'][r] for i in I) for r in range(3)]+[max(i['b'][r+3]+i['dep'][r] for i in I) for r in range(3)]; print(k,len(I),[round(x) for x in b])
