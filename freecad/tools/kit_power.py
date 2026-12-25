"""Power kit: base flange, inlet fuse, fuse board. PIECE=... freecadcmd kit_power.py
The flange, its fuse box, the roof, the cap and the cover share the axes of the flange: z = 0 is the face against the reducer."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kitlib import *
FRONT,MUR,CONN,BAIE,LOBE_FIN,LOBE_R=-6,3,-10,-15,53.3,22
VIS_COUVERCLE=[(-16.4,47.1),(-26.7,25)]; VIS_GUIDE=[(0,-17.8),(8.9,15.4),(-17.11,4.91),(17.07,5.06),(-12.8,-12.36),(12.91,-12.25)]; VIS_BOITE=[(18.4,-10.6),(-3.3,-8)]; ENC_Y=(30,37.5)
def feuillure(): return arrondi(poly([(-30.4,20),(FRONT-1.6,20),(FRONT-1.6,LOBE_FIN-1.6),(-30.4,LOBE_FIN-1.6)],[0,0,0,LOBE_R-1.6])-rond(65.2),1.5)

def bride():
    p=Piece('kits/power/step/HEMY Power - Base flange.step','Bride d\'accouplement','power','Aluminium 6061-T6 ou 7075-T6, usinage et gravure · remplace la bride de sortie AD de la v2.0')
    e=p.cote('epaisseur',22,'Épaisseur du disque'); c=p.cote('centrage',45.1,'Centrage sur le réducteur'); y=p.cote('prise_y',37,'Distance de la prise à l\'axe'); t5=p.cote('m5_profondeur',8.8,'Profondeur des taraudages M5, à fond plat'); m3=p.cote('passage_m3',3.4,'Passage des vis M3 du réducteur'); rec=11.5
    p.pad('disque',XY(),rond(64),e,down=True,why='22 mm au lieu de 19, pour garder 10 mm de matière sous le logement du réducteur')
    p.pad('boîtier de la prise',XY(-.5),poly([(-32,0),(FRONT,0),(FRONT,LOBE_FIN),(-32,LOBE_FIN)],[0,0,2.5,LOBE_R]),18.1,down=True,why='Dessus 0,5 mm sous la face d\'appui : seul l\'anneau du disque porte sur le réducteur')
    p.cut('baie devant la prise',XY(),poly([(FRONT,23.8),(60,23.8),(60,80),(FRONT,80)],[1.5,0,0,0]),-BAIE,why='Pour les doigts')
    p.conge('entre le boîtier et le disque',entre(plan('x',FRONT),cyl(32),lambda m:m.z<BAIE),1.5,1,why='Sinon la fraise ne peut pas finir l\'angle')
    p.pad('bras du câble',XY(BAIE),poly([(12,15),(28.75,11),(26.5,y+10),(17.8,y+10)],[0,0,4.2,4.2]),5,down=True,why='Un collier y retient le câble : la prise ne porte plus l\'effort')
    p.conge('pied du bras',entre(cyl(32),lambda q:type(q.Surface).__name__=='Plane' and abs(q.Surface.Axis.z)<1e-6,lambda m:-20<m.z<-15 and m.x>5 and m.y>5),2,2)
    p.cut('logement du réducteur',XY(),rond(c),rec,why='C\'est lui qui centre la bride. 3 mm de marge sous le générateur d\'onde pour la plaque du passe-câble')
    k='Logement de la prise XT60, fraisé par le dessus dans la même prise de pièce'
    p.cut('prise XT60, oreilles',XY(),rect(5,27.5,(FRONT-MUR-2.5,y),1.5),16.3,why=k); p.cut('prise XT60, dégagements d\'outil',XY(),[rond(3,(FRONT-MUR-1,y-12.6)),rond(3,(FRONT-MUR-1,y+12.6))],16.3,why=k)
    p.cut('prise XT60, corps',XY(),arrondi(rect(18.1,16,(-20.55,37))&rond(40.2,(LOBE_R-32,LOBE_FIN-LOBE_R)),3),16.3,why=k)
    p.cut('prise XT60, départ des fils',XY(),fente((-11.2,22),(-17,y-4),8),16.3); p.cut('prise XT60, virage des fils',XY(),fente((-14.8,25.5),(-23,33.2),8),16.3,why='Sans cet élargissement, il ne reste que 1,7 mm entre l\'angle et la prise, pour des fils de 3 mm')
    p.cut('rainure des fils',XY(),fente((0,0),(-11.2,22),7.6),17.4,why='7,6 mm et non 8, pour garder du métal à côté du taraudage M5 voisin'); p.cut('puits central',XY(),rond(12),17.4)
    p.cut('encoche de la prise, avant',XY(),rect(3.6,16,(FRONT-1.4,y)),14.5,why='Se fraise par le dessus avec le logement ; le couvercle la ferme')
    p.cut('encoche des fils du fusible, arrière',XY(),rect(6,7.5,(-30.5,33.75)),14,why='La prise, ses fils soudés et la carte du fusible descendent d\'un bloc')
    p.trous('deux vis M2,5 de la prise',YZ(FRONT),[(y-10.25,CONN),(y+10.25,CONN)],d=3,h=3.2,fraise=5.5,why='Ø3, car l\'entraxe annoncé est de 20,0 ou 20,5 mm selon la source'); p.cut('dégagement de la tête de vis',YZ(FRONT+2),rond(5.8,(y-10.25,CONN)),2)
    p.cut('évacuation de l\'eau',XY(),rond(3,(-25,y+1)),why='Eau de condensation'); p.cut('feuillure du couvercle',XY(),feuillure(),2.6,why='Hors de la face d\'appui du réducteur'); p.trous('deux vis M3 du couvercle',XY(-2.6),VIS_COUVERCLE,filet='M3',h=6)
    A=[18,36,144,162,198,216,234,252,288,306,324,342]; bas=PL((0,0,-22),(0,0,-1),(1,0,0))
    p.trous('douze vis M3x30 du réducteur',bas,[(round(27*math.cos(math.radians(a)),6),round(-27*math.sin(math.radians(a)),6)) for a in A],d=m3,lamage=6.2,prof_lamage=e-12.8,why='Les 12 vis de la v2.0, aux mêmes places')
    p.trous('huit M5 de la plaque Vixen',bas,[(10,0),(-10,0),(20,0),(-20,0),(11.69,6.75),(-11.69,6.75),(11.69,-6.75),(-11.69,-6.75)],filet='M5',h=t5,why='Borgnes à fond plat, pour qu\'une vis trop longue ne touche pas le générateur d\'onde')
    p.trous('trois M6 pour une tête ou un coin',bas,[(26.87,0),(0,26.87),(-26.87,0)],filet='M6',h=10,why='Sur un carré de 38 mm. Pas de quatrième : il ne reste que 7 mm de métal sous la baie')
    p.trous('six M3 du passe-câble',XY(-rec),VIS_GUIDE,filet='M3',h=6,why='Écart inégal : une seule position possible, donc l\'encoche du tube tombe du bon côté')
    p.trous('deux M3 du boîtier de fusible',PL((-32,0,0),(-1,0,0),(0,-1,0)),[(-a,b) for a,b in VIS_BOITE],filet='M3',h=7); p.trous('collier du câble',XY(BAIE),[(22,y-5.8),(22,y+5.8)],d=4.5)
    p.chanfrein('bord du dessous',entre(plan('z',-22),cyl(32)),.8)
    p.avant_gravure(); p.texte('tension, près de la prise',XY(BAIE),[('12 V',2.6,(8.5,25.2))],.3)
    p.gravure_ronde('tour du disque',32,.4,[('tension, sur le tour',-42,-11,[('12 V',6,(0,.8)),('11-15 V',3.6,(0,-5.6))]),('côté à tourner vers le bas',0,-9,[('BAS',5,(0,-2.5))])],why='La gravure suit le tour du disque'); p.fin()

def passe_cable():
    p=Piece('kits/power/step/HEMY Power - Cable tube.step','Tube passe-câble','power','PA12 fritté (SLS), jamais en PLA ni en PETG · fixé à la bride, au milieu de l\'arbre creux AD qui tourne')
    d=p.cote('tube_diametre',16,'Diamètre extérieur du tube'); b=p.cote('alesage',13.2,'Passage des fils et de la fiche MR30'); L=p.cote('longueur',66.5,'Longueur totale')
    p.pad('plaque',XY(),rond(44.4),2,why='Garde les fils dans leur rainure'); p.tour('tube et son pied',XZ(),poly([(12,0),(12,2),(8.5,2),(d/2,20),(d/2,L),(4,L),(4,0)],[0,0,1,0,0,0,0]),why='Congé de 1 mm et pied de 17 mm : c\'est là que le tube casserait')
    p.cut('alésage',XY(L),rond(b),why='La fiche MR30 (11,90 mm) passe déjà soudée'); p.trous('six vis M3 fraisées',XY(2),VIS_GUIDE,d=3.4,fraise=6)
    p.cut('encoche du drapeau du kit Home',PL((-12,0,66.5),(-1,0,0),(0,-1,0)),rect(1.9,6.8),12,why='Le drapeau AD du kit Home s\'y pose, sans rouvrir la bride')
    p.conge('bords de l\'alésage',union(entre(plan('z',66.5),cyl(6.6)),entre(plan('z',0),cyl(6.6))),.6,why='Les fils glissent dessus')
    en=lambda q:q.BoundBox.ZMin>60 and (plan('y',.95)(q) or plan('y',-.95)(q) or plan('z',63.1)(q)); p.conge('bords de l\'encoche',entre(en,lambda q:not en(q)),.4,why='Aucune arête vive côté fils'); p.fin()

def couvercle():
    p=Piece('kits/power/step/HEMY Power - Connector cover.step','Couvercle de la prise','power','ASA imprimé ou PA12 · ferme aussi le boîtier du fusible d\'entrée')
    p.pad('couvercle',XY(),decale(feuillure(),-.2),2,why='0,2 mm de jeu tout autour dans la feuillure'); p.pad('languette de la prise',XY(2),rect(2.6,15.6,(FRONT-1.4,37)),5.3,down=True,why='Ferme l\'encoche au-dessus de la prise')
    p.pad('languette arrière',XY(),poly([(-28,30.2),(-31.8,30.2),(-31.8,33),(-31.1,37.3),(-28,37.3)]),2,why='Ferme l\'encoche arrière et tient le toit du boîtier'); p.trous('deux vis M3 fraisées',XY(2),VIS_COUVERCLE,d=3.3,fraise=6); p.fin()

CONT=[(-28,1.7),(-51.1,1.7),(-51.1,18.5),(-47.2,27),(-42.3,34),(-38.2,38.6),(-28,38.6)]; CONT_R=[0,.8,1.5,3,3,2,0]; B,H,F=-18.6,-2.1,1.7; CAPOT=(-33.4,-8.6)
def empreinte(g): return poly([(-32-g,0),(0,0),(0,53.3+g),(-32-g,53.3+g)],[0,0,0,22+g])+rond(64+2*g)
def tour_(g): return poly(CONT,CONT_R)-empreinte(g)
def boitier_fusible():
    p=Piece('kits/power/step/HEMY Power - Inlet fuse box.step','Boîtier du fusible d\'entrée','power','ASA imprimé ou PA12, jamais en PETG (il chauffe) · contre le boîtier de la prise de la bride'); X=lambda x:PL((x,0,0),(-1,0,0),(0,-1,0))
    p.pad('corps',XY(B),tour_(.1),H-B,why='0,1 mm de jeu contre la bride')
    p.pad('face avant',XY(B+F),rect(15,3.4,(-41.9,1.2)),H-.1-B-F,why='Retient le porte-fusible quand on tire sur le fusible')
    p.pad('joue contre le disque',XY(B),poly([(-35,-6.7),(-34.2,-6.25),(-28,-6.25),(-28,1.6),(-35,1.6)])-empreinte(.1),-.5-B,why='Porte la vis avant et la charnière'); p.pad('montant renforcé',YZ(-49.4),poly([(0,-16.9),(-.5,-16.6),(-1,-16.1),(-1,-2.2),(0,-2.2)]),2.6,why='C\'est lui qui casserait d\'abord quand on tire le boîtier vers l\'extérieur')
    p.cut('logement de la carte',XY(H),rect(16.5,9.6,(-41.1,7.7)),H-B-F)
    ch=(((decale(tour_(.1),-1.7)&poly([(-20,12),(-60,12),(-60,60),(-20,60)]))-poly([(-34.3,0),(-20,0),(-20,22.8),(-34.3,22.8)]))-poly([(-60,0),(-47.8,0),(-47.8,15),(-60,15)])); p.cut('chambre des fils',XY(H),ch,H-B-F,why='Deux rebords arrêtent la carte quand on pousse le fusible')
    p.pad('bloc de la vis arrière',XY(B+1),poly([(-42.6,14.3),(-49.8,14.3),(-49.8,23.1),(-42.6,23.1)])&tour_(.1),11.2,why='Le fil OUT passe dessus, le fil IN entre lui et la bride'); p.pad('nervure qui pince le fil IN',XY(B+1),rect(4.6,2,(-36.2,18.4)),1.8,why='Une traction n\'arrive pas à la soudure')
    p.pad('bec dans l\'encoche de la bride',XY(-13.85),rect(4.6,7.2,(-30.9,33.75)),7.85,why='Aucun fil ne touche le métal'); p.cut('ouverture au-dessus du bec',XY(H),rect(6.2,7.4,(-31.1,33.75)),3.9); p.cut('passage des fils dans le bec',XY(H),rect(8,5.4,(-31.9,33.75)),10.85)
    p.cut('fenêtre du fusible',XZ(-3),rect(11.6,4.8,(-41,-10),1),14,both=True); p.trous('vis arrière M3x20',X(-51.1),[(-18.4,-10.6)],d=3.4,lamage=6.2,prof_lamage=3.6,why='Tête au fond d\'un puits, hors de portée des fils'); p.trous('vis avant M3x8',X(-35),[(3.3,-8)],d=3.4,fraise=6,why='Sous le capot')
    p.cut('passage de la tête et du tournevis',X(-45),rond(7,(3.3,-8)),10); p.cut('accès du tournevis',X(-45),rond(6,(3.3,-8)),10,up=True); p.trous('trou évasé contre la bride',YZ(-31.9),[(-3.3,-8)],d=3.4,fraise=5.4,why='Une rive vive se déchirerait la première')
    p.pad('charnière du capot',XY(B),rond(4.2,CAPOT)+poly([(-35,-6),(-35.4,-8.6),(-31.5,-8.6),(-32,-6)]),8.9,why='Le capot tourne vers le disque : ouvert ou fermé, il reste dans le rayon de 55 mm'); p.cut('trou du pivot',XY(-9.7),rond(1.7,CAPOT),7)
    p.cut('cran du capot',XY(-5),poly([(-49.5,.3),(-48.7,.3),(-48.2,.7),(-48.2,1.2),(-48.7,1.7),(-49.5,1.7)]),10); p.cut('trois trous d\'eau et d\'air',XY(B),[rond(2.5,(-34.6,4.4)),rond(2.5,(-47.6,4.4)),rond(2.5,(-35.4,25))],6,both=True,why='Tournés vers le bas et loin des soudures')
    p.avant_gravure(); p.texte('consigne',PL((-51.1,2.2,-10.35),(-1,0,0),(0,0,1)),[('15 A MAX',2.4,(0,8.4)),('UNPLUG',2.7,(0,4.4)),('FIRST',2.7,(0,.6))],.4); p.fin()

def toit():
    p=Piece('kits/power/step/HEMY Power - Inlet fuse box roof.step','Toit du boîtier du fusible d\'entrée','power','ASA imprimé ou PA12 · descend par le dessus, tenu par la vis arrière et le couvercle de la prise')
    p.pad('toit',XY(H),(poly(CONT,CONT_R)-poly([(-32.15,0),(0,0),(0,53.45),(-32.15,53.45)],[0,0,0,22.15]))-rond(64.3),1.6); p.pad('appui sur la carte',XY(H),rect(16,8.9,(-41.1,7.55)),1,down=True,why='Garde la carte au fond de son logement')
    p.pad('pilier de la vis arrière',XY(H),rect(8,8.6,(-38.5,18.4)),11.1,down=True,why='Entre les deux fils'); p.pad('nervure qui pince le fil OUT',XY(H),rect(6.3,2,(-45.15,18.4)),1.7,down=True,why='Une traction n\'arrive pas à la soudure')
    p.pad('bouchon au-dessus des fils',XY(-5.85),rect(1.9,7,(-33.15,33.75)),3.95); p.pad('languette dans l\'encoche de la bride',XY(-5.85),rect(3.8,7,(-30.6,33.75)),3.05); p.trous('vis arrière M3x20',PL((-42.5,0,0),(-1,0,0),(0,-1,0)),[(-18.4,-10.6)],d=3.4); p.fin()

def capot():
    p=Piece('kits/power/step/HEMY Power - Inlet fuse box cap.step','Capot du boîtier du fusible d\'entrée','power','ASA imprimé ou PA12 · tourne sur la charnière du boîtier, s\'ouvre au pouce'); h=CAPOT; D1,D2,b=-.5,-18.6,1.5
    p.pad('plaque avant',XY(D2),poly([(-51.1,-9.3),(-35.8,-9.3),(-35.8,-7.3),(-51.1,-7.3)],[1.2,0,0,0]),D1-D2); p.pad('joue du haut',XY(D1),poly([(-51.1,-9.3),(-35.3,-9.3),(-35.3,b),(-51.1,b)],[1.2,0,0,.5]),1.5,down=True)
    p.pad('joue du bas',XY(D2),poly([(-51.1,-9.3),(-35.8,-9.3),(-35.8,-7.3),(-35.3,-6.8),(-35.3,b),(-51.1,b)],[1.2,0,0,0,0,.5]),1.5); p.pad('flanc',XY(D2),poly([(-51.1,-8.5),(-49.6,-8.5),(-49.6,b),(-51.1,b)],[0,0,0,.5]),D1-D2)
    p.cut('deux fentes de la languette élastique',YZ(-49),rep(rect(8.6,.6,(-2.6,0)),[(0,-13.6),(0,-5.6)]),3); p.pad('bosse du cran',XY(-13.1),poly([(-50,.3),(-49.6,.3),(-48.45,.8),(-48.45,1),(-49.6,1.5),(-50,1.5)]),7,why='Force de 0,45 mm au passage : c\'est elle qui tient le capot fermé')
    p.pad('lèvre pour le pouce',XY(D2),poly([(-49.9,-9.3),(-51.2,-10.6),(-53.1,-10.6),(-53.6,-10.1),(-53.6,-8),(-52.4,-8),(-51.1,-6.7),(-50.3,-6.7),(-50.3,-9)]),D1-D2,why='S\'ouvre même avec des gants ; pied à 45° imprimable sans support')
    p.pad('moyeu de la charnière',XY(-9.5),rond(4.2,h)+poly([(-37,-9.3),(-33.4,-10.4),(-33.4,-6.8),(-37,-7.3)]),6.8); p.cut('trou de l\'axe',XY(-2.7),rond(2.2,h),7); p.cut('évacuation de l\'eau',XY(D2),rond(2.5,(-37.6,-4.4)),5,both=True,why='Au point le plus bas en usage')
    p.avant_gravure(); p.texte('consigne',PL((-36.8,-9.3,-9.55),(0,-1,0),(0,0,1)),[('FIRST',3,(0,.2)),('UNPLUG',3,(0,4.4)),('15 A MAX',3,(0,8.6))],.4); p.fin()

def isolant():
    p=Piece('kits/power/step/HEMY Power - Insulating sheet.step','Feuille isolante','power','Polyester 0,25 mm, à découper · collée dans la plaque inférieure, face aux fusibles'); e=p.cote('epaisseur',.25,'Épaisseur de la feuille'); p.pad('feuille',XY(),rect(45,40.5,(21,19.5),2),e); p.fin()

TROUS=[(4.2,34.4),(38,33.4)]; ENT=(11.33,37.09)
def berceau(mince=False):
    n='HEMY Power - Fuse board cradle'+(' 11 mm' if mince else ''); p=Piece(f'kits/power/step/{n}.step','Berceau de la carte à fusibles'+(' - 11 mm, moteur DEC de 40 mm' if mince else ''),'power','ASA imprimé · tient la carte derrière la plaque inférieure, sans vis ni perçage dans la monture')
    fond,ap,ht,voile=(1.5,3.3,10.9,.5) if mince else (.8,3.2,11,.8); haut=p.cote('hauteur',ht,'Épaisseur totale, du moteur DEC à la plaque inférieure'); des=ap+1.6; face=des+.25; som,pied,bas=40.2,1.6,-39.9; u=42
    p.pad('fond isolant',XY(),rect(45.2,41.8,(21,19.3)),fond,why='Isole la carte du moteur DEC')
    if mince:
        P=[poly([(1.2,5.8),(5.6,5.8),(5.6,28.4),(1.2,28.4)],.8)]+rep(rect(12.2,4.4,(0,8.9),.8),[(14,0),(32.1,0)])+rep(rect(11.6,3.8,(0,19.1),.8),[(14,0),(32.1,0)])+rep(rect(4.2,9.2,(0,32),.8),[(10.8,0),(24.2,0)])
        p.pad('rebord qui porte la carte',XY(),[rect(45.2,41.8,(21,19.3))]+P,ap,why='Une poche derrière chaque groupe de soudures : fils, porte-fusibles, module U1')
    else: p.pad('rebord qui porte la carte',XY(),poly([(-1.6,-1.6),(43.6,-1.6),(43.6,som),(40.8,som),(40.8,1.2),(1.2,1.2),(1.2,som),(-1.6,som)]),ap,why='Laisse 2,4 mm aux soudures')
    p.pad('semelle sous les fusibles',XY(),rect(u,6,(21,3)),ap,why='Raidit la racine des jambes ; aucune soudure sous la carte dans cette bande')
    p.pad('muret du bas',XY(),rect(45.2,1.4,(21,-.9)),des); p.pad('muret de gauche',XY(),rect(1.4,41.8,(-.9,19.3)),des,why='Au ras de la carte : les fils passent par-dessus')
    p.pad('murs hauts',XY(),[rect(1.4,41.8,(42.9,19.3)),rect(1.4,11.7,(-.9,34.35))],haut); p.cut('coin allégé',XY(),poly([(-3,33.9),(-1.6,33.9),(-1,34.5),(-1,som+1),(-3,som+1)]),30,both=True,why='La carte mère n\'est qu\'à 0,41 mm du mur')
    p.pad('talon des deux lèvres',XY(),[rect(2.6,1.4,(6.5,-.9)),rect(5.4,1.4,(23,-.9))],face+.8); p.pad('deux lèvres du bas',XY(face),[rect(2.6,2.6,(6.5,-.3)),rect(5.4,2.6,(23,-.3))],.8,why='La carte s\'y engage de face, puis deux vis la tiennent en haut')
    z=6.8; w='Devant le support de frein, qui s\'arrête à x = 44,9 dans la monture'
    p.pad('jambe droite',XY(z),poly([(38.6,-.3),(42.2,-.3),(42.2,10),(43.6,10),(43.6,-20),(41.9,-22.5),(41.9,bas),(32.3,bas),(32.3,-22.5),(38.6,-14)]),haut-z,why=w); p.pad('traverse entre les jambes',XY(z),poly([(14,-20),(43,-20),(43,-11.5),(21,-11.5)]),haut-z,why='Les deux jambes travaillent ensemble'); p.pad('jambe du centre',XY(z),poly([(20.3,-.2),(25.7,-.2),(25.7,-9),(16.1,-22),(16.1,bas),(6.5,bas),(6.5,-25),(20.3,-9)]),haut-z,why=w)
    g=(-13.9,4.9) if mince else (-13.8,4.8); p.pad('gousset du centre',YZ(20.3),poly([(-.2,0),(-.2,haut),(-20,haut),(-20,6.8),(-15.8,6.8),g,(-1.6,g[1]),(-1.6,0)]),5.4); p.pad('gousset de droite',YZ(38.6),poly([(-.3,0),(-.3,haut),(-15,haut),(-15,6.8),(-10.5,6.8),(-9,5.3),(-9,0)]),5)
    p.pad('contre-jambe, base',XY(),rect(5.8,12,(11.1,-7)),4.2,why='Derrière F1, entre le frein et les fils'); p.pad('contre-jambe, montant',XY(),rect(5.8,3.6,(11.1,-11.2)),haut); p.pad('contre-jambe, liaison',XY(4.9),rect(13.8,3.6,(15.1,-11.2)),haut-4.9)
    p.pad('joues de la fourche gauche',YZ(6.5),poly([(bas,-.9),(-37.2,-.9),(-29.5,6.8),(-29.5,8),(bas,8)]),9.6); p.pad('joues de la fourche droite',YZ(32.3),poly([(bas,-.9),(-30.2,-.9),(-22.5,6.8),(-22.5,8),(bas,8)]),9.6)
    p.cut('gorges des entretoises',XY(6.35),rep(rect(5.95,30,(0,-33)),[(ENT[0],0),(ENT[1],0)]),5.95,why='Les fourches enfourchent les entretoises en laiton de la monture'); p.cut('entrées plus étroites des fourches',XY(6.35),rep(rect(5.5,30,(0,-33)),[(ENT[0],0),(ENT[1],0)]),10,why='La fourche se clipse légèrement derrière l\'entretoise')
    if not mince: p.pad('deux plots de vissage',XY(),rep(rect(7.8,7.8,r=1.05),TROUS),ap)
    p.cut('sièges des écrous carrés M3',XY(ap-voile),rep(rect(5.7,5.7),TROUS),ap-voile,why='Écrous DIN 562, posés par l\'arrière ; le voile reste entre l\'écrou et la carte'); p.trous('deux vis M3 de la carte',PL((0,0,0),(0,0,-1),(1,0,0)),[(a,-b) for a,b in TROUS],d=3.4)
    p.pad('patte de l\'écran des fils',XY(),rect(8.6,12.2,(4.7,-7.1)),2.4)
    if mince: p.cut('creux du moteur de 40 mm',XY(.95),poly([(-9,-.35),(15,-.35),(17,-2.6),(36.4,-2.6),(38.4,-.35),(51,-.35),(51,60),(-9,60)]),2,why='Avec la courroie de 166 mm, le moteur est tourné de 3,97° et son coin descend plus bas')
    p.cut('deux vis M3 de l\'écran des fils',XY(2.4),rep(rond(3.4),[(3.4,-4.5),(3.4,-10.4)]),2.4); p.cut('pan coupé des fils du frein',XZ(13.2),poly([(11,-.1),(14.1,-.1),(14.1,3.1),(14,3),(11,0)]),11.6,why='Les deux fils jaunes du frein passent là')
    T=PL((43.6,20,0),(1,0,0),(0,1,0)); w='Au ras du bord de la plaque latérale quand le berceau est sorti de 10 mm'; p.cut('trait de montage',T,rect(34,.5,(0,3.3)),.4,why=w); p.avant_gravure(); p.texte('repère du trait',T,[('10 mm',4,(0,5.2))],.4); p.texte('numéro du berceau',XY(haut),[('11' if mince else '12',5.6,(32,-18.5))],.4,why='Deux berceaux existent, selon la longueur du moteur DEC'); p.fin()
def berceau_12(): berceau()
def berceau_11(): berceau(True)

def garde_fils():
    p=Piece('kits/power/step/HEMY Power - Wire guard.step','Écran des fils','power','ASA imprimé debout, sans support · empêche les fils d\'atteindre le frein'); L=p.cote('portee',31,'Longueur de l\'écran')
    p.pad('semelle',XY(-.1),rect(8,15.7,(4.4,-8.25)),2.4,down=True); p.pad('écran',XY(-.1),rect(2,15.7,(7.4,-8.25)),L,down=True,why='Ferme le passage entre le support de frein et le moteur DEC'); p.cut('deux vis M3',XY(-.1),rep(rond(3.4),[(3.4,-4.5),(3.4,-10.4)]))
    p.cut('quatre rangées de fentes pour colliers',YZ(8.4),rep(rect(1.8,3.2),[(-2.6,-27),(-11.9,-27),(-2.6,-21),(-11.9,-21),(-2.6,-15),(-11.9,-15),(-7.2,-9),(-11.9,-9)]),2,why='Colliers de 2,5 mm ; la dernière rangée tient les connecteurs'); p.cut('creux de la tête de vis du frein',XY(-.1),rect(.4,3.6,(8.2,-14.3)),why='Sans lui, il ne resterait que 0,18 mm')
    A=union(pres((6.4,-.4,-15),(6.4,-16.1,-15)),entre(plan('z',-31.1),tout)); Q=pres((.4,-8,-2.5),(.4,-.4,-1.3),(.4,-16.1,-1.3),(3,-.4,-2.5),(3,-16.1,-2.5))
    p.chanfrein('arêtes de la semelle',Q,.5); p.chanfrein('arêtes où glissent les fils',A,.5)
    p.chanfrein('bouches des fentes',entre(plan('x',6.4),lambda q:q.BoundBox.XLength>.3 and q.BoundBox.YLength<3.3 and q.BoundBox.ZLength<3.3 and not plan('z',-31.1)(q)),.5)
    p.avant_gravure(); p.texte('numéros des fentes',PL((6.4,0,0),(-1,0,0),(0,0,1)),[('1',3.6,(-27,-9.05)),('2',3.6,(-21,-9.05)),('3',3.6,(-15,-9.05)),('4',3.2,(-9,-4.95))],.3,why='Un collier au mauvais endroit laisse un fil à 0,3 mm de la poulie DEC'); p.fin()

def cale_basse():
    p=Piece('kits/power/step/HEMY Power - Lower spacer 10 mm.step','Cale basse 10 mm','power','Impression 3D · outil de montage, posé sous les deux fourches du berceau'); e=p.cote('epaisseur',2.85,'Épaisseur de la barre'); d=44.95
    p.pad('barre',XY(32.6),poly([(d,2),(d+17,2),(d+17,4.8),(d+e,4.8),(d+e,43),(d+e-1,44),(d,44)]),7.4); p.cut('trou du cordon',XZ(-2),rond(3,(58.25,36.3)),4,why='Relie les deux cales'); p.fin()
def cale_haute():
    p=Piece('kits/power/step/HEMY Power - Upper spacer 10 mm.step','Cale haute 10 mm','power','Impression 3D · outil de montage, entre le moteur DEC et le berceau'); s=p.cote('sortie',10,'Sortie du berceau'); e=s+.7; h=40.2; f=11.3
    p.pad('profil',YZ(3),poly([(h-3.3,-e),(h+2.4,-e),(h+2.4,28),(h+.2,28),(h+.2,f+2.4),(h-4.5,f+2.4),(h-4.5,f),(h+.2,f),(h+.2,0),(h-3.3,0)]),28,why='0,7 mm séparent déjà le moteur et le berceau : 10,7 mm d\'épaisseur font 10,0 mm de sortie')
    p.cut('trou du cordon',PL((0,42.6,0),(0,1,0),(1,0,0)),rond(3,(26.5,-23.5)),4,why='Sans lui, une cale tombée au fond de la monture peut y rester'); p.avant_gravure(); p.texte('sortie',PL((0,42.6,0),(0,1,0),(-1,0,0)),[('10 mm',5,(-17,6))],.4); p.fin()
lance([bride,passe_cable,couvercle,boitier_fusible,toit,capot,isolant,berceau_12,berceau_11,garde_fils,cale_basse,cale_haute])
