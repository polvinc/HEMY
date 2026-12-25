"""Saddle kit. PIECE=... freecadcmd kit_saddle.py"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kitlib import *

def platine():
    p=Piece('kits/saddle/step/HEMY Saddle - Saddle.step','Platine à queue d\'aronde','saddle','Aluminium 7075-T6, usinage · remplace la platine v2.0')
    L=p.cote('longueur',120,'Longueur dans l\'axe du tube'); W=p.cote('largeur',100,'Largeur entre les deux bords'); v=p.cote('assise',18,'Hauteur de l\'assise Vixen'); pa=p.cote('passage',7,'Hauteur du passage des câbles'); E=p.cote('entraxe_mors',72,'Écart entre les deux mors')
    l=v+8.5; h=v+14.2; d=W/2; b=L/2; m=E/2
    p.pad('profil Vixen et Losmandy',YZ(),poly([(-d,3),(-d,h),(-35.07,h),(-34.64,h-.75),(-37.5,l),(-20.87,l),(-20.39,l-.63),(-22.5,v),(25.5,v),(25.5,l-.5),(26,l),(41.5,l),(41.5,h-.5),(42,h),(d,h),(d,1),(25,1),(23,3)]),L,both=True,why='Mâchoires fixes de la v2.0, 0,8 mm plus basses : une barre de 15 mm dépasse')
    p.tour('bossage du réducteur',XZ(),poly([(0,0),(32,0),(35,3),(35,4),(0,4)]),why='S\'appuie sur la sortie du réducteur DEC, en anneau complet')
    B,D_=b,d; p.cut('angles coupés',XY(h),[rect(L+40,W+40),poly([(-B,-D_+4),(-B+4,-D_),(B-4,-D_),(B,-D_+4),(B,D_-4),(B-4,D_),(-B+4,D_),(-B,D_-4)])],why='Ils restent dans le cercle que les molettes balaient déjà')
    q=[(25.679,8.343),(21.843,15.870),(15.870,21.843),(8.343,25.679),(-8.343,25.679),(-15.870,21.843),(-21.843,15.870),(-25.679,8.343),(-25.679,-8.343),(-21.843,-15.870),(21.843,-15.870),(25.679,-8.343)]
    p.trous('douze vis M3x30 du réducteur',XY(v),q,d=3.2,lamage=6.2,prof_lamage=v-12.5,why='Cercle de 54 mm ; 12,5 mm serrés comme en v2.0')
    p.cut('retrait au milieu, côté Losmandy',XY(h),rect(56,18.5,(0,-29.75),4),h-l+.4,why='La barre porte sur deux zones éloignées et ne peut pas basculer')
    p.cut('retrait au milieu, côté Vixen',XY(l),rect(56,48.25,(0,1.375),3),l-v+.3,why='La barre porte sur deux zones éloignées et ne peut pas basculer'); p.cut('retrait au milieu, suite vers les mors',XY(l),rect(30,20,(0,20.5),3),l-v+.3)
    p.cut('creux du bout du réducteur',XY(9),rond(45.1),10,why='Le réducteur dépasse de 8,5 mm'); p.cut('logement du tube passe-câble',XY(11),rond(40.4),3,why='Le tube passe-câble écarte les câbles de l\'arbre, qui tourne 100 fois plus vite que l\'axe')
    p.cut('passage des câbles, au centre',XY(pa+9),fente((0,0),(0,-14),24),pa); p.cut('passage des câbles, tunnel',XZ(d),rect(24,pa+2.5,(0,pa/2+7.75),2.5),d-18,why='De l\'arbre creux au tiroir de prises')
    p.cut('logement du tiroir',XZ(d),rect(51.4,18,(0,14),2),18.5,why='On change les prises sans démonter la platine'); p.cut('fond du logement du tiroir',XZ(d),rect(26,18,(0,14),2),25)
    p.cut('dégagement de la prise USB',XZ(d),rect(13,6,(0,21),2),9.5); p.cut('dégagement des prises rondes',XZ(d),rect(27,6,(9.5,7.5),2),15.5); p.cut('feuillure de la façade',XZ(d),rect(66.8,40,(0,5.3),3),3)
    tun=lambda q:(plan('x',12)(q) or plan('x',-12)(q) or plan('z',6.5)(q) or plan('z',16)(q) or cyl(2.5,ax='y')(q)) and q.BoundBox.YMax<-15
    p.conge('sortie des câbles',entre(plan('y',-25),tun),.5,why='Là où les câbles entrent dans le logement du tiroir')
    p.conge('seuil du passage des câbles',entre(lambda q:cyl(22.55)(q) or plan('z',9)(q),lambda q:tun(q) or q.BoundBox.YMax<-15),.5,why='Là où les câbles sortent de l\'arbre creux')
    p.trous('deux vis M3 du tiroir',XZ(d-3),[(-29,14),(29,14)],filet='M3',h=9,filet_h=7); p.trous('quatre vis M2,5 du tube passe-câble',XY(11),[(-16,5),(16,5),(-15,-7.5),(15,-7.5)],filet='M2.5',h=5,filet_h=3.8,up=True)
    K=PL((0,d,0),(0,1,0),(-1,0,0)); two=lambda f:[f(-1),f(1)]
    p.cut('logements des deux mors mobiles',K,two(lambda s:rond(23.1,(m*s,v+1.45))),21,why='Mors, molettes M6 et ressorts de la v2.0 réutilisés')
    p.cut('avant des logements des mors',K,two(lambda s:rond(23.1,(36*s,19.45))&rect(140,20,(0,28))),30); p.cut('ouvertures au-dessus des mors',XY(h),rep(rect(19,12,(0,46.5)),[(-36,0),(36,0)]),h-l+.5,why='0,5 mm sous l\'assise Losmandy : ne laisse pas de lame de métal au bord des logements')
    p.trous('deux ressorts',PL((0,29,0),(0,1,0),(-1,0,0)),[(-36,13),(36,13)],d=8.2,h=3); p.trous('deux molettes M6',PL((0,26,0),(0,1,0),(-1,0,0)),[(-36,13),(36,13)],d=6.3,h=20)
    lev=[]
    for c in(-36,36):
        for g in(-1,1):
            a=math.asin(7.05/11.55); b_=a-2*math.asin(.5/11.55); x,y,z=11.55*math.cos(a),11.55*math.cos(b_),19.45+11.55*math.sin(b_); lev.append(poly([(c+g*x,26.5),(c+g*(x+1),26.5),(c+g*y,z)]))
    p.cut('chanfrein 1 mm des lèvres des mors',PL((0,41.5,0),(0,1,0),(-1,0,0)),lev,16,why='Sans lui, les mors appuieraient sur une arête en lame de couteau')
    p.trous('huit filetages M5 pour les accessoires',XZ(d),[(x*s,z) for s in(-1,1) for x in(49.5,37.5) for z in(9,19)],filet='M5',h=18,filet_h=15,why='Écartés pour laisser la place aux prises ; mêmes pas de 12 et 10 mm')
    p.trous('plaque d\'arrêt droite',YZ(b),[(-15,10),(15,10)],filet='M5',h=13,filet_h=10); p.trous('plaque d\'arrêt gauche',PL((-b,0,0),(-1,0,0),(0,-1,0)),[(-15,10),(15,10)],filet='M5',h=13,filet_h=10)
    p.trous('dragonne',XY(h),[(0,45.75)],d=5,why='Une cordelette vers les colliers du tube, si les deux molettes se desserrent')
    w='Règle d\'équilibrage : on retrouve la position du tube d\'une nuit à l\'autre'
    f=p.cut('règle, trait court',XY(h),rect(.5,3,(-45,-47)),.3,why=w); p.repete('Répétition - traits courts tous les 10 mm',[f],'X_Axis',90,10); f=p.cut('règle, trait long',XY(h),rect(.7,5.5,(-50,-45.75)),.3,why=w); p.repete('Répétition - traits longs tous les 10 mm',[f],'X_Axis',100,11)
    p.cut('règle, repère du zéro',XY(h),poly([(-1.8,-40.6),(1.8,-40.6),(0,-42.4)]),.3,why=w)
    diag=lambda q:type(q.Surface).__name__=='Plane' and abs(abs(q.Surface.Axis.x)-abs(q.Surface.Axis.y))<1e-6 and abs(q.Surface.Axis.z)<1e-6 and abs(q.CenterOfMass.x)>50
    bout=lambda q:plan('x',60)(q) or plan('x',-60)(q) or plan('y',50)(q) or plan('y',-50)(q) or diag(q)
    if os.environ.get('CASSE')!='0': p.chanfrein('arêtes du haut',entre(plan('z',32.2),bout),.5); p.chanfrein('arêtes du bas',entre(plan('z',1),bout),.6)
    p.fin()

def cheminee():
    p=Piece('kits/saddle/step/HEMY Saddle - Cable tube.step','Tube passe-câble','saddle','PA12 fritté (SLS) · se visse sous la platine, dans l\'arbre creux DEC')
    L=p.cote('longueur',66,'Longueur sous la platine'); d=p.cote('passage',14,'Diamètre intérieur'); pa_=p.cote('paroi',1.2,'Épaisseur du tube'); k=p.cote('encoche_profondeur',3.4,'Profondeur des encoches'); w=p.cote('encoche_largeur',1.9,'Largeur des encoches')
    r=d/2; R=r+pa_
    p.pad('collerette',XY(9.3),rond(39.8),1.7,why='Se loge dans la platine, 0,8 mm au-dessus du bout de l\'arbre'); p.pad('tube',XY(10),rond(d+pa_*2),L-1,down=True,why='Finit 4 mm après la poulie, avec 1,3 mm d\'air tout autour')
    p.tour('alésage Ø13 puis Ø14',XZ(),poly([(0,12),(6.5,12),(6.5,4),(r,1),(r,-59),(0,-59)]),cut=True,why='Ø13 au pied, Ø14 dans le tube, avec un cône entre les deux')
    p.conge('bouche du canal',entre(plan('z',11),cyl(6.5)),1.6,1,why='Les gaines s\'y tordent à chaque tour de DEC')
    p.pad('renfort en U et canal vers le tiroir',XY(9.35),(((fente((0,0),(0,-30),23.4)&rect(40,40,(0,7)))-rect(13,30,(0,-15)))-rond(13))-poly([(-6.5,-11),(-8.5,-13.5),(8.5,-13.5),(6.5,-11)]),6.15,why='Porte la traction sur les câbles, que la collerette mince ne tient pas. Le canal s\'évase : pas d\'arête vive')
    mc=lambda q:plan('x',6.5)(q) or plan('x',-6.5)(q) or (type(q.Surface).__name__=='Plane' and abs(q.Surface.Axis.z)<1e-6 and .1<abs(q.Surface.Axis.x)<.99)
    p.conge('entrée des câbles',union(entre(plan('z',15.5),cyl(6.5)),entre(plan('z',15.5),mc)),1.6,why='Les gaines s\'y tordent à chaque tour de DEC')
    p.conge('pied du tube',entre(plan('z',9.3),cyl(8.2)),1.5,1,why='Le tube casserait là'); p.conge('bord de la collerette',entre(plan('z',11),cyl(19.9)),.8)
    en=lambda q:q.BoundBox.ZMax<-51 and (plan('y',.95)(q) or plan('y',-.95)(q) or plan('z',-51.6)(q)); wd='Le drapeau DEC du kit Home s\'y pose, sans rouvrir la platine'
    enc=lambda:p.cut('deux encoches du drapeau du kit Home',XY(k-L+11),rect(24,w),k+1,why=wd); fd=lambda z:entre(plan('z',-55),cyl(z)); dans=lambda q:not en(q) and not cyl(8.2)(q)
    p.conge('bout du tube, côté câbles',fd(7),1); enc(); p.conge('encoches, côté câbles',entre(en,dans),.3); p.conge('encoches, dehors',entre(cyl(8.2),lambda q:True,lambda m:m.z<-50),.19,why='0,19 et non 0,2 mm : FreeCAD refuse un congé qui mange toute la largeur du bord')
    p.trous('quatre vis M2,5 fraisées',PL((0,0,9.3),(0,0,-1),(1,0,0)),[(-16,-5),(16,-5),(-15,7.5),(15,7.5)],d=2.8,fraise=5.2); p.fin()

def tiroir():
    p=Piece('kits/saddle/step/HEMY Saddle - Drawer.step','Tiroir des connecteurs','saddle','PETG imprimé ou PA12 · se glisse dans la platine, on change les prises sans la démonter')
    F=XZ(50)
    p.pad('façade',F,rect(66.4,23.7,(0,13.25),2.8),3,down=True); p.pad('renfort derrière la prise USB',XZ(47),rect(50.8,6.6,(0,19.5),2),1.4,down=True,why='Peau épaisse pour les vis de verrouillage USB')
    p.pad('étagère, partie large',XY(15.8),rect(50.8,15.2,(0,-39.4)),2.6,why='La carte 12 V dessous, la carte USB dessus'); p.pad('étagère, fond',XY(15.8),rect(25.4,22,(0,-36.2)),2.6)
    p.pad('deux flancs',XY(7),rep(rect(1.3,15.2,(0,-39.4)),[(-24.75,0),(24.75,0)]),14,why='Ils guident le tiroir dans son logement')
    p.cut('prise XT60',F,rect(17,9.8,(-14,10),1.5),4.4); p.cut('deux prises rondes, fiche',F,rep(rond(11.8),[(3,9.2),(16,9.2)]),1.6); p.cut('deux prises rondes, corps',F,rep(rect(10.6,9.6,(0,9.7)),[(3,0),(16,0)]),4.4)
    p.cut('fente USB-C',F,rect(9.6,4,(0,21.13),1.95),4.4); p.cut('logement de la prise USB',XZ(48.8),rect(10.9,4.9,(0,20.75)),3.2,why='Derrière une peau de 1,2 mm'); p.trous('verrouillage USB',F,[(-7.5,21.13),(7.5,21.13)],d=2.2,h=4.4,lamage=3.1,prof_lamage=2.8)
    w='Creux autour des pattes soudées : il reste du plastique entre le 12 V et l\'USB'
    p.cut('creux des broches XT60',XY(17),rep(rect(4.4,4.4,(0,-34.35)),[(-17.6,0),(-10.4,0)]),1.2,why=w); p.cut('creux des ergots XT60',XY(17),rep(rect(2.2,3.2,(0,-40.35)),[(-20.75,0),(-7.25,0)]),1.2,why=w)
    p.cut('creux des blindages',XY(17.4),rep(rect(2.2,3.8,(0,-43.3)),[(-1.5,0),(7.5,0),(11.5,0),(20.5,0)]),1.6,why=w); p.cut('creux des masses',XY(17.4),rep(rect(3.6,2.2,(0,-42.3)),[(3,0),(16,0)]),1.6,why=w); p.cut('creux des contacts',XY(17.4),rep(rect(4.4,2.4,(0,-36.3)),[(3,0),(16,0)]),1.6,why=w); p.cut('creux des fils 12 V',XY(17.4),rect(9.2,3.5,(2.7,-31.1)),1.6,why=w)
    p.cut('deux pions des prises rondes',XY(16.4),rep(rond(2.2),[(3,-45.3),(16,-45.3)]),.6); p.cut('creux des soudures USB',XY(18.4),rect(2.6,10,(-10.4,-36)),.5)
    p.trous('deux vis M2 des cartes',XY(18.4),[(-4,-33),(10,-33)],d=2.3,why='Elles tiennent les deux cartes et l\'étagère ensemble'); p.cut('passage des cinq fils USB',XY(18.4),rect(5.1,4.8,(-9.15,-30.7),.5),2.6); p.cut('deux fentes du serre-câble',XY(18.4),rep(rect(1.8,2.7,(0,-27.55)),[(-4.7,0),(9.2,0)]),2.6,why='Un collier de 2,5 mm serre les gaines sous l\'étagère')
    p.trous('deux vis M3 de la façade',F,[(-29,14),(29,14)],d=3.4,fraise=6.8)
    p.cut('repère + (barre)',F,rect(2.4,.8,(-24.4,10)),.4); p.cut('repère + (montant)',F,rect(.8,2.4,(-24.4,10)),.4); p.cut('repère -',F,rect(1.5,.8,(-4.2,10)),.4)
    p.avant_gravure(); p.texte('marquages',F,[('12 V',3,(-14,16)),('5,5 x 2,1',2.6,(17.7,20.6)),('4 A max',2.6,(17.7,16.4))],.4,police=ARIAL); p.fin()

def plaque_arret():
    p=Piece('kits/saddle/step/HEMY Saddle - Stop plate.step','Plaque d\'arrêt','saddle','Aluminium 6061-T6 · une à chaque bout de la platine'); h=p.cote('depasse',8,'Hauteur au-dessus de l\'assise Vixen'); e=p.cote('epaisseur',4,'Épaisseur')
    p.pad('plaque',XY(),rect(42,h+13,(0,(h+3)/2),3),e,why='Empêche le tube de glisser si les molettes se desserrent'); p.trous('deux vis M5x12',XY(e),[(-15,0),(15,0)],d=5.5); p.chanfrein('arête avant',entre(plan('z',4),mur,lambda m:abs(m.x)>17.9 or m.y>14 or m.y<-3.5),.5); p.fin()

def tube_essai():
    p=Piece('kits/saddle/step/HEMY Saddle - Trial tube.step','Tube d\'essai','saddle','Impression 3D · pour essayer le passage des câbles avant de commander le tube passe-câble')
    p.pad('collerette',XY(9.3),rond(39.8),1.7); p.pad('tube',XY(10),rond(16.4),65,down=True); p.cut('alésage Ø14',XY(11),rond(14)); p.conge('pied du tube',entre(plan('z',9.3),cyl(8.2)),1.5,1); p.avant_gravure()
    p.texte('dessus',XY(11),[('TRIAL',5,(0,11.8))],.6); p.texte('dessous',PL((0,0,9.3),(0,0,-1),(1,0,0)),[('TRIAL',5,(0,11.8))],.6); p.fin()
lance([platine,cheminee,tiroir,plaque_arret,tube_essai])
