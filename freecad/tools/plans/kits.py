"""Drawings of the parts of the Power, Saddle, Homing and Counterweight kits"""
from auto import *
import codes
ETAT='CALCULÉ, JAMAIS FABRIQUÉ NI ESSAYÉ'; IMPR='Pièce imprimée en 3D. La forme vient du fichier STEP du même nom. Ce plan donne les cotes utiles, pour le contrôle.'
SLS='PA12, imprimé par SLS'; MJF='PA12, imprimé par MJF'; ASA='ASA, imprimé en filament'; P={}
def piece(ref,modele,**k):
    def d(f): P[ref]=(f,modele,k); return f
    return d
def plan(ref):
    f,modele,k=P[ref]; kit=ref[:2]; p=Plan(codes.modele(kit,modele)+'.FCStd',RACINE+codes.plans(kit)+f'{ref[3:]} - {modele}',**k); p.ref='HEMY-'+ref; p.kit=kit; f(p); return p
def S(p,titre,mat,notes,**k): return Std(p,p.ref,titre,mat,notes,ETAT,projet='HEMY '+codes.nom(p.kit),**k)
YZ=dict(sens=(-1,1),noms='YZ')

@piece('PW-02','Cable tube')
def f2102(p):
    s=S(p,'TUBE PASSE-CÂBLE',SLS+', ou POM tourné',['La forme vient du fichier STEP du même nom.','Quantité : 2, dont une de rechange. Jamais imprimé avec du filament.','Alésage lisse, sans bavure : les fils y frottent. Arêtes intérieures rondes aux deux bouts.','Bout du haut : Ø15,8 à 16,1. Encoche : un foret de 1,8 y entre, un foret de 2,0 n\'y entre pas ; profondeur 3,3 à 3,5. Elle sert au kit Home.','Trous A : vis M3x6 à tête fraisée, sans frein-filet.'],face=0,densite=1.01,taps={})
    d,a=s.dessus,s.face; d.cercle(0,0,17.8); d.dia(0,0,35.6,(40,31),'Ø<>')
    a.h(-8,8,'H',0,'Ø<>'); a.h(-6.6,6.6,'B',0,'Ø<>'); a.w(0,2,'D',0); a.w(0,20,'D',1); s.gauche.h(-.95,.95,'H',0); s.fin()
@piece('PW-03','Connector cover')
def f2103(p):
    s=S(p,'COUVERCLE DE LA PRISE','PA12 ou ASA',[IMPR,'Quantité : 1. Se pose dans la feuillure de la bride, sous la face R. À imprimer à l\'envers, le dessus plat sur le plateau, sans support.'],densite=1.05)
    d,a=s.dessus,s.face; d.origine(-26.7,25) if False else None; a.w(0,2,'D',0); a.w(-3.3,0,'D',1); d.h(-26.7,-16.4,'H',0); d.w(25,47.1,'D',0); s.fin()
@piece('PW-04','Inlet fuse box')
def f2104(p):
    s=S(p,'BOÎTIER DU FUSIBLE D\'ENTRÉE',SLS+', sinon ASA',[IMPR,'Quantité : 1. Table : trous vus de gauche. Les deux trous reçoivent les vis M3 qui tiennent le boîtier sur la bride (repère H6 du plan HEMY-PW-01).','Ce boîtier n\'est pas une poignée : ne jamais soulever la monture par lui.'],densite=1.01,table='gauche')
    d,a,g_=s.dessus,s.face,s.gauche; a.w(-18.6,-16.9,'D',0); g_.h(3.3,-18.4,'H',0) ; s.fin(**YZ)
@piece('PW-05','Inlet fuse box roof')
def f2105(p):
    s=S(p,'TOIT DU BOÎTIER DU FUSIBLE D\'ENTRÉE',SLS+', sinon ASA',[IMPR,'Quantité : 1. La vis M3 du haut du boîtier passe aussi dans la patte du toit.'],densite=1.01,table='gauche')
    a,g_=s.face,s.gauche; a.h(-42.5,-34.5,'H',0); a.w(-2.1,-.5,'D',0); g_.h(-22.7,-14.1,'H',0); s.fin(**YZ)
@piece('PW-06','Inlet fuse box cap')
def f2106(p):
    s=S(p,'CAPOT DU BOÎTIER DU FUSIBLE D\'ENTRÉE',SLS+' ou ASA, bleu',[IMPR,'Quantité : 2, dont un de rechange. Bleu : couleur d\'un fusible de 15 A.','Le capot tourne sur une vis dans le trou Ø2,2. Texte gravé : 15 A MAX, UNPLUG FIRST. Comme dans le modèle, la première ligne va jusqu\'aux deux bords de la face.','Trou Ø2,5 dans la joue du bas, à X 16 et Y -5,9 depuis le repère rouge : évacuation de l\'eau. Il est caché sur la vue de dessus.'],densite=1.01,taps={})
    d,a,g_=s.dessus,s.face,s.gauche; a.w(-9.5,-2.7,'D',0); d.origine(-53.6,1.5,'XY',7.); s.fin(zero=(-53.6,1.5),titre='TROUS, DEPUIS LE REPÈRE ROUGE')
def berceau(p,titre,txt,z):
    s=S(p,titre,ASA,[IMPR,'Quantité : 1. '+txt,'Trous A1 et A2 : carte à fusibles, écrous dans les poches. Trous A3 et A4 : écran des fils, vis M3x8.','Se clipse sur deux entretoises en laiton. Aucun perçage dans la monture. Trait « 10 mm » sur le flanc : repère de montage, au ras de la plaque latérale quand le berceau est sorti de 10.'],densite=1.07,k=1)
    d,a=s.dessus,s.face; d.h(4.2,38,'H',0) ; s.fin(); return s
@piece('PW-07','Fuse board cradle')
def f2107(p): berceau(p,'BERCEAU DE LA CARTE À FUSIBLES, 12 mm','Le chiffre 12 est gravé dessus. Pour une profondeur libre de 11,6 mm ou plus.',11)
@piece('PW-08','Fuse board cradle 11 mm')
def f2108(p): berceau(p,'BERCEAU DE LA CARTE À FUSIBLES, 11 mm','Le chiffre 11 est gravé dessus. À la place du berceau gravé 12, pour une profondeur libre de 10,9 à 11,6 mm.',10.9)
@piece('PW-09','Wire guard')
def f2109(p):
    s=S(p,'ÉCRAN DES FILS',ASA,[IMPR,'Quantité : 1. Les fils sont attachés par des colliers à travers les fenêtres.','Se visse sur le berceau : 2 vis à tête bombée M3x8 et 2 écrous bas M3. À imprimer debout sur son grand bord, sans support.'],densite=1.07)
    a,g_,d=s.face,s.gauche,s.dessus; a.h(6.4,8.4,'B',0); a.w(-2.5,-.1,'D',0); g_.w(-28.6,-25.4,'D',0); g_.w(-22.6,-16.6,'D',0); s.fin()
@piece('PW-10','Upper spacer 10 mm')
def f2110(p):
    s=S(p,'CALE HAUTE, 10 mm','PETG ou ASA',[IMPR,'Quantité : 1. Outil : elle ne reste pas dans la monture. Elle tient le berceau sorti de 10 mm pendant le montage.','À imprimer sur le côté, 3 parois, 40 %, sans support. Trou : cordelette de couleur vive, qui attache les deux cales.'],densite=1.27,table='face',taps={})
    a,g_=s.face,s.gauche; g_.h(-42.6,-40.4,'H',0); g_.w(-10.7,0,'D',0); g_.w(11.3,13.7,'D',0); s.fin(noms='XZ')
@piece('PW-11','Lower spacer 10 mm')
def f2111(p):
    s=S(p,'CALE BASSE, 10 mm','PETG ou ASA',[IMPR,'Quantité : 1. Outil : elle ne reste pas dans la monture. Elle se pose contre les deux entretoises en laiton du frein.','À imprimer à plat, 3 parois, 40 %, sans support. Trou : cordelette de couleur vive, qui attache les deux cales.'],densite=1.27,table='face')
    d=s.dessus; d.w(2,4.8,'D',0); d.h(44.95,47.8,'H',0); s.fin(noms='XZ')
@piece('PW-12','Insulating sheet')
def f2112(p):
    f=p.feuille(p.ref,'FEUILLE ISOLANTE','Polycarbonate ou polyester, 0,25 mm','2:1','A3','',etat=ETAT,densite=1.2,projet='HEMY kit Alimentation',notes=['Quantité : 1 avec le berceau gravé 12. Quantité : 2 avec le berceau gravé 11 ; la deuxième est coupée à 45 × 39,5.','À couper au cutter. Coins ronds, sans bavure. Aucun trou.','Se colle à l\'intérieur de la plaque inférieure, avec un ruban double face de 0,1 au plus. La deuxième se colle au dos du berceau 11.'])
    v=f.vue('dessus',(110,170),2,'VUE DE DESSUS'); g_=f.vue('gauche',(205,170),2,'ÉPAISSEUR',o=None) if False else None
    v.h(-1.5,43.5,'B',0); v.w(-.75,39.75,'G',0); v.rep(.5-1.4142,1.25-1.4142,(-8,-8),'4 × R2'); v.rep(20,18,(70,10),'épaisseur 0,25',bout='Dot'); f.iso((330,200),1.5); f.notes(22,36,190)

@piece('SD-02','Stop plate')
def f2202(p):
    s=S(p,'PLAQUE D\'ARRÊT','6061-T6, tôle de 4 mm',['Quantité : 2, une à chaque bout de la platine.','Trous Ø5,5 : vis à tête bombée M5x12. Origine des cotes : ligne des deux trous.','Arêtes du dessus : 0,5 × 45°. Autres arêtes cassées à 0,3.','Anodisation noire, 10 à 20 µm, ou brute.'],densite=2.7,fini='anodisée noire ou brute')
    d,a=s.dessus,s.face; d.origine(); d.suite([-15,0,15],'H',0); d.w(0,16,'D',0); d.w(-5,0,'D',0); d.rep(18+3*.7071,13+3*.7071,(10,8),'4 × R3'); a.rep(20.75,3.75,(8,8),'0,5 × 45°'); s.fin()
@piece('SD-03','Cable tube')
def f2203(p):
    s=S(p,'TUBE PASSE-CÂBLE',SLS,['La forme vient du fichier STEP du même nom.','Quantité : 2, dont une de rechange. Jamais imprimée avec du filament.','Trous A : 4 vis à tête fraisée M2,5x5, par-dessous.','Alésage lisse, arêtes rondes : les câbles y frottent. Le U du dessus guide les câbles vers l\'avant.','Bout libre : Ø16,2 à 16,5. Les deux encoches : un foret de 1,8 y entre, un foret de 2,0 n\'y entre pas ; profondeur 3,3 à 3,5, fond plat.'],face=0,densite=1.01)
    d,a=s.dessus,s.face; a.h(-8.2,8.2,'B',0,'Ø<>'); a.h(-7,7,'B',1,'Ø<>'); a.h(-11.7,11.7,'H',0,'Ø<>'); a.w(9.3,15.5,'D',0); a.w(9.3,11,'D',1); a.w(-55.001,11,'G',0); s.gauche.h(-.95,.95,'B',0); s.fin(texte=lambda t:txt_trou(t,{}).replace('↧55 dessous, fond conique','↧56 depuis le bout du bas, fond conique'))      # the 14 mm bore stops 1 mm before the end: rounding
@piece('SD-04','Trial tube')
def f2204(p):
    s=S(p,'TUBE D\'ESSAI','PETG ou PLA, imprimé en filament',[IMPR,'Quantité : 1. Outil : il montre si le tube passe-câble tournera sans toucher dans l\'arbre DEC.','À imprimer debout, collerette sur le plateau, sans support.'],face=0,densite=1.27)
    a=s.face; a.h(-8.2,8.2,'B',0,'Ø<>'); a.h(-7,7,'B',1,'Ø<>'); a.w(9.3,11,'D',0); s.fin()
@piece('SD-05','Drawer')
def f2205(p):
    s=S(p,'TIROIR DES CONNECTEURS','PETG ou PA12',[IMPR,'Quantité : 1. Façade sur le plateau, 4 parois, remplissage de 60 % ou plus, sans support.','Table : trous de la façade, vus de face. Trous Ø3,4 fraisés : vis M3 dans la platine.'],densite=1.27,table='face',kmax=1.5)
    d,a=s.dessus,s.face; d.w(-50,-47,'D',0); a.h(-29,29,'H',0); a.w(1.4,14,'D',0); a.v.ViewObject.LineWidth=.25; s.fin(noms='XZ')

def drapeau(p,titre,d_,axe):
    s=S(p,titre,MJF+', noir ou gris',[IMPR,'Quantité : 1. '+axe,'Le demi-disque coupe la lumière du capteur : il doit être opaque.','Alésage : la languette entre dans l\'encoche du tube passe-câble, trois petites nervures serrent le tube. Il entre en poussant légèrement.'],densite=1.01,k=3)
    d,a=s.dessus,s.face; d.dia(0,0,25.8,(48,18)) if False else None; a.h(-9.4,9.4,'B',0,'Ø<>'); a.w(3.1,3.9,'D',0); a.w(.6,.8,'D',1) if False else None; s.fin(H=True)
@piece('HM-01','RA flag')
def f2501(p): drapeau(p,'DRAPEAU AD',16.3,'Axe AD : c\'est celui qui a le plus petit trou (tube du kit Alimentation).')
@piece('HM-02','DEC flag')
def f2502(p): drapeau(p,'DRAPEAU DEC',16.7,'Axe DEC : c\'est celui qui a le plus grand trou (tube du kit Platine).')
def support(p,titre,c):
    s=S(p,titre,'PA12, imprimé par SLS ou MJF',[IMPR,'Quantité : 1. Trous Ø1,7 : vis M2x5 de la carte capteur. Elles taillent leur filet dans le plastique : serrer très doucement.','Creux R2,9 : pince sur une entretoise hexagonale en laiton de 5 sur plats, avec la contre-mâchoire.'],densite=1.01,table='gauche',monte=6)
    s.gauche.h(4.3,-8.4,'H',0); s.dessus.h(16.6,19.6,'H',0); s.gauche.w(.6,6.2,'D',0); d=s.dessus; d.ajoute(*c); d.h(16.6,c[0],'B',0,pb=c[1]); d.w(c[1],8.4,'D',0,pa=c[0]) if c[1]<8.4 and False else None; d.ray(c[0],c[1],2.9,(16,14 if c[1]<0 else -14)); s.fin(**YZ)
@piece('HM-03','RA sensor bracket')
def f2503(p): support(p,'SUPPORT DU CAPTEUR AD',(42.09,-16.33))
@piece('HM-04','DEC sensor bracket')
def f2504(p): support(p,'SUPPORT DU CAPTEUR DEC',(43.343,3.72))
@piece('HM-05','Clamp bar')
def f2505(p):
    s=S(p,'CONTRE-MÂCHOIRE','PA12, imprimé par SLS ou MJF',[IMPR,'Quantité : 2, une par capteur. 2 vis M2x10, 2 écrous M2 centrés par la vis puis collés.','Une fois serrée, un espace d\'environ 1 doit rester entre les deux moitiés.'],densite=1.01,table='gauche',kmax=5)
    s.dessus.w(-4.95,4.3,'D',0) if False else None; s.gauche.h(4.95,-4.3,'H',0); s.gauche.w(0,3.6,'D',0); s.face.h(.6,3.1,'H',0); s.fin(**YZ)
@piece('HM-06','Gauge')
def f2506(p):
    s=S(p,'JAUGE 0,6 – 1,6 mm','au choix',[IMPR,'Quantité : 2. Outil de réglage des drapeaux et des supports de capteur. Contrôler les deux épaisseurs au pied à coulisse.'],densite=1.2,table=None,kmax=3)
    a=s.face; a.w(0,.6,'G',0); a.h(30,45,'H',0); s.fin(H=False); a.w(0,1.6,'D',0)

@piece('PW-01','Base flange',corps='Corps')
def f2101(p):
    f=p.feuille(p.ref,"BRIDE D'ACCOUPLEMENT",'6061-T6 ou 7075-T6','1,5:1','A2','anodisée noire, 10 à 20 µm',etat=ETAT,projet='HEMY kit Alimentation',densite=2.7,notes=[
     'Quantité : 1. Masse finie : environ 126 g en 6061, 131 g en 7075. Référence R : la face R, contre le réducteur.',
     'Cote serrée, mesurée APRÈS anodisation : logement Ø45,1 +0,05/0, profondeur 11,5 ±0,05. Rayon au fond du logement : 0,3 au plus.',
     '21 trous sont filetés (H2 à H6) : 8 M5, 3 M6 et 10 M3. Le modèle et le fichier STEP montrent des trous lisses : la table fait foi.',
     'H2 : ces huit trous portent toute la monture. Fond plat, plein diamètre sur 8,8 +0,2/0, aucune pointe de foret dessous. Filets fraisés, ou taraud à entrée de 1,5 filet. Il reste 1,3 de métal au moins au-dessus.',
     'H6 : 7 au plus depuis X -32, pointe comprise. Derrière celui de Y 18,4 passe une vis H1. Celui de Y -3,3 part sur le bord rond du disque : pointer au foret à centrer, ou faire un plat.',
     'Endroits minces : 1,25 entre le logement et la baie ; 1,06 entre la rainure et H2 en (-11,69, 6,75) ; 0,6 et 0,9 autour de H5 en (-16,4, 47,1) ; 0,75 entre chaque H7 et la fenêtre de la prise ; 1,01 entre H7 (Y 26,75) et le passage des fils ; 1,41 entre H3 et le logement ; 4,6 sous la rainure. Ébaucher la baie avant la finition du logement. Pas de taraud à refoulement.',
     'Face R, logement Ø45,1 et rainure : dans la même prise de pièce.',
     'Fraisage depuis la face R : logement de la prise 16,3, avec un seul dégagement Ø3 en (-10, 49,6). Coin arrière en (-12,5, 49,25) : R1,5 AU PLUS, sinon la prise XT60 n\'entre pas. Coin de la baie en (-4,5, 25,3) et feuillure : R1,5. Autres coins du logement de la prise : R3. Rainure de 7,6 : fraise de Ø6. Par le dessous : R1,5 entre boîtier et disque, R2 au pied du bras.',
     'H7 à Y 26,75 : outil à fraiser de Ø5,5 à Ø5,8 au plus, queue comprise, 28 de sortie, ou par interpolation. La tête M2,5 ISO 14581 (Ø4,7 réel) ne doit pas dépasser.',
     'Gravures sur le tour : 12 V, 11-15 V et BAS, 0,4 partout, en suivant l\'arrondi. Dans la baie : 12 V, 0,3. Fraise conique ou laser.',
     'Arêtes cassées à 0,3, sauf cotes. Dessous : 0,8 × 45°. Bords de la rainure et du logement de la prise : arrondis à 0,5, des fils y passent ; mais 0,2 AU PLUS à côté de H5 en (-16,4, 47,1).',
     'Anodisation : boucher les 21 filetages H2 à H6 et masquer le logement Ø45,1 si besoin. Aucun point du boîtier au-dessus de Z -0,5.'])
    v=f.vue('dessus',(98,330),1.5,'VUE DE DESSUS (côté réducteur)'); b=f.vue('dessous',(240,330),1.5,'VUE DE DESSOUS (côté pied)'); d=f.coupe(v,'D',(0,0,-10),(0,0,1),(385,330),1.5,'COUPE D-D (Z = -10)',U=(0,1,0)) if False else None
    a=f.coupe(v,'A',(0,0,0),(1,0,0),(105,203),1.5,R=(0,1,0)); c=f.coupe(v,'C',(0,0,0),(0,-1,0),(255,203),1.5); g_=f.vue('gauche',(105,140),1.5,'VUE DE GAUCHE'); e=f.coupe(v,'B',(0,34,0),(0,-1,0),(255,140),1.5); r_=f.vue('droite',(100,64),1.5,'VUE DE DROITE')
    d=f.coupe(r_,'D',(0,0,-10),(0,0,1),(385,330),1.5,'COUPE D-D (Z = -10)',R=(1,0,0),U=(0,1,0))
    v.origine(); v.cercle(0,0,27); b.cercle(0,0,27); v.h(-32,32,'B',0,'Ø<>'); v.w(0,53.3,'G',1); v.dia(0,0,45.1,(62,46),'Ø<> +0,05/0')
    for u,w,q,n in ((-16.4,47.1,(-20,8),'H5'),(-25,38,(-10,10),'H8'),(-26.7,25,(-7,-13),'H5'),(25.679,8.343,(16,8),'H1'),(17.07,5.06,(29,2),'H4'),(22,42.8,(12,10),'H9'),(27,-14,(14,-9),'Face R')): v.rep(u,w,q,n)
    v.rep(-7.6,8,(-43,-60),'rainure 7,6')
    b.h(-10,10,'B',0); b.h(-20,20,'B',1); b.h(-26.87,26.87,'B',2); b.w(-6.75,6.75,'G',0); b.w(-26.87,0,'D',0,pa=0)
    for u,w,q,n in ((25.679,8.343,(16,22),'H1'),(11.69,6.75,(36,34),'H2'),(-20,0,(-36,14),'H2'),(26.87,0,(14,8),'H3'),(-22,31.2,(-14,6),'H9'),(0,-26.87,(-14,-12),'H3')): b.rep(u,w,q,n)
    d.h(-32,-6,'B',0); d.w(26.75,47.25,'G',0,pa=-9,pb=-9); d.w(0,26.75,'G',0,pb=-9); d.rep(-28,18.4,(-20,10),'H6'); d.rep(-7,47.25,(20,8),'H7'); d.rep(-7,26.75,(32,16),'H7')
    a.w(-22,0,'G',0,'<> ±0,1'); a.h(-32,0,'B',0); a.h(0,53.3,'B',0); a.w(-11.5,0,'D',0,'<> ±0,05')
    c.w(-17.4,0,'D',0); c.w(-22,-13.2,'G',0,'<> +0,2/0')
    e.ligne((-36,0),(12,0)); e.rep(8,0,(8,8),'Face R'); e.ajoute(-33,0); e.ajoute(-8,0); e.w(-16.3,0,'G',0,pb=-33); e.w(-14,0,'G',1,pb=-33); e.w(-18.6,0,'G',2,pb=-33); e.w(-20,-15,'D',0); e.h(-9,-6,'B',0)
    g_.h(-18.4,0,'B',0); g_.h(0,3.3,'B',0); g_.w(-10.6,0,'G',0); g_.w(-8,0,'D',0); g_.h(-37.5,-30,'B',1); r_.w(-14.5,0,'D',1)
    k1=f.detail(d,'E',(-6.5,26.75),6.5,(212,56),4,'DÉTAIL E, trou H7 (4:1)',label_at=(197,15)); k1.w(25.25,28.25,'D',0,'Ø<>'); k1.h(-9,-6,'B',0); k1.rep(-6.3,24.3,(14,-24),'fraisure 90° Ø5,5\naccès Ø5,8');
    k2=f.detail(c,'F',(14,-15.5),8.5,(300,56),3,'DÉTAIL F, trous H2 (3:1)'); k2.w(-22,-13.2,'D',0,'<> +0,2/0'); k2.w(-22,-17.4,'G',0); k2.rep(10,-13.2,(-6,34),'fond plat, sans pointe de foret')
    f.iso((510,355),1.2); f.iso((510,270),1.2,(-1,1,-.8),'VUE 3D, DE DESSOUS')
    f.tableau(329,222,'TROUS',['Rep.','Nb','Position','Trou','Profondeur','Filetage utile'],[
     ['H1',12,'sur Ø54, à 18, 36, 144, 162, 198, 216, 234, 252, 288, 306, 324, 342°','Ø3,4 débouchant, lamage Ø6,2 dessous','fond à 12,8 ±0,1 de R','lisse'],
     ['H2',8,'dessous : (±10, 0), (±20, 0), (±11,69, ±6,75)','M5 × 0,8 – 6H (Ø4,2), fond plat','8,8 +0,2/0, sans pointe','7,5 mini, note 4'],
     ['H3',3,'dessous : (±26,87, 0), (0, -26,87)','M6 × 1 – 6H (Ø5)','10 ; 11,5 au plus','8 mini'],
     ['H4',6,'logement : (0, -17,8) (8,9, 15,4) (-17,11, 4,91) (17,07, 5,06) (-12,8, -12,36) (12,91, -12,25)','M3 × 0,5 – 6H (Ø2,5)','6 ; 7 au plus','5 mini, finisseur'],
     ['H5',2,'feuillure : (-16,4, 47,1), (-26,7, 25)','M3 × 0,5 – 6H (Ø2,5)','6 ; 7 au plus','5 mini, finisseur'],
     ['H6',2,'face gauche : (Y 18,4, Z -10,6), (Y -3,3, Z -8)','M3 × 0,5 – 6H (Ø2,5)','7 au plus, pointe comprise','5 mini, finisseur'],
     ['H7',2,'face avant (X -6) : Y 26,75 et 47,25, Z -10','Ø3 débouchant, fraisure 90° Ø5,5','paroi de 3','lisse'],
     ['H8',1,'(-25, 38)','Ø3 débouchant, évacuation d\'eau','–','lisse'],
     ['H9',2,'bras : (22, 31,2), (22, 42,8)','Ø4,5 débouchant','–','lisse']],h=2.2,ligne=4.4)
    rep_iso(a,20,0,(20,14),['<PLAN|0,03>','<Ra 1,6>']); reference(a,-28,0,(0,1),'R'); rep_iso(a,-20,-22,(-14,-22),['<PARA|0,05|R>','<Ra 1,6>'])
    f.notes(345,166,238)
