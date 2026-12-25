"""Homing kit: home sensors. Local axes of each pulley: z = 0 on its outer face, x from the axis to the sensor. PIECE=... freecadcmd kit_homing.py"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kitlib import *
CALE=.6; TIGE_RA,TIGE_DEC=16.0,16.4
def drapeau(nom,titre,tube,fente,cote):
    p=Piece(f'kits/homing/step/HEMY Homing - {nom}.step',titre,'homing','PA12 fritté noir · se pose sur le bout du tube passe-câble'); T=p.cote('tube_diametre',tube,'Diamètre extérieur du passe-câble'); al=T+.3; Z=3.1
    p.pad('moyeu',XY(.8),[rond(18.8),rond(al)],3.2,why='Alésage 0,3 mm plus large que le tube : ce sont les trois nervures qui serrent')
    p.chanfrein('bord du moyeu',entre(plan('z',4),cyl(9.4)),.25,1)
    demi=Contour((rond(25.8)&rect(60,30,(0,15*cote))).f.cut(rond(tube+1).face())); p.pad('demi-disque du capteur',XY(Z),demi,.8,why='Son arête droite, sur l\'axe du capteur, est la position home : elle reste vive')
    p.chanfrein('bord rond du disque',entre(plan('z',3.9),cyl(12.9)),.3,1,why='Arête cassée du côté des fils, pour ne pas les user')
    r=tube/2; c=lambda a,d:(d*math.cos(math.radians(a)),d*math.sin(math.radians(a)))
    p.pad('languette',XY(CALE),rect(1.4,1.5,c(fente,r-.1),turn=fente),3.4,why='Elle entre dans l\'encoche du passe-câble : une seule position possible')
    p.pad('trois nervures de serrage',XY(1.4),[rect(.75,1,c(fente+k,r+.225),turn=fente+k) for k in(60,160,300)],2.6,why='0,15 mm de serrage sur le rayon ; aucune en face de la seconde encoche du tube DEC')
    p.fin()
def drapeau_ad(): drapeau('RA flag','Drapeau AD',TIGE_RA,90,-1)
def drapeau_dec(): drapeau('DEC flag','Drapeau DEC',TIGE_DEC,200,1)
def tourne(point,pivot,deg):
    a=math.radians(deg); x,y=point[0]-pivot[0],point[1]-pivot[1]; return (pivot[0]+x*math.cos(a)-y*math.sin(a),pivot[1]+x*math.sin(a)+y*math.cos(a))
E_AD=(16.33,42.09); E_DEC=tourne((10.88,42.11),(9.58,35.74),-4.07)
def support(nom,titre,a,e,bras):
    p=Piece(f'kits/homing/step/HEMY Homing - {nom}.step',titre,'homing','PA12 fritté · serré sur une entretoise en laiton par la contre-mâchoire'); sx,sy=e; t=math.radians(a); X,Y=(math.cos(t),-math.sin(t),0),(math.sin(t),math.cos(t),0)
    haut=p.cote('hauteur',8,'Dessus du support, au-dessus de la poulie'); W=lambda z:PL((0,0,z),(0,0,1),X)                      # drawing axes = axes of the mount
    at=lambda x:PL((X[0]*x,X[1]*x,0),(-X[0],-X[1],0),(-Y[0],-Y[1],0)); S=lambda y:(-(sy+y),4.2)                                 # planes across the clamp screws, seen from the heads
    k='Dessiné dans les axes de la monture'
    p.pad('bras',W(CALE),poly(bras(sx-7.1,sx-.6,sy-7.9)),haut-CALE,why=k); p.pad('demi-collier',W(CALE),rect(6.5,13.8,(sx-3.85,sy-1)),haut-CALE,why='L\'autre moitié du collier est la contre-mâchoire')
    p.cut('logement de l\'entretoise',W(0),rond(5.8,e),why='Une entretoise hexagonale de 5 mm passe tout juste')
    p.cut('dégagement entre les lèvres, bas',W(0),rect(2.4,3,(sx,sy-1.5))); p.cut('dégagement entre les lèvres, haut',W(0),rect(3.4,4.3,(sx,sy+2.15)))
    p.cut('passage des deux vis M2x10',at(sx),[rond(2.2,S(-4.95)),rond(2.2,S(4.3))]); p.cut('logement des deux têtes',at(sx-5),[rond(4.2,S(-4.95)),rond(4.2,S(4.3))],20,up=True)
    p.cut('ouverture de la vis du haut',at(sx),rect(20,2.2,(-(sy+14.3),4.2)),40,both=True,why='Pas la place pour une paroi : la vis entre par le côté'); p.cut('ouverture de la tête du haut',at(sx-5),rect(20,4.2,(-(sy+14.3),4.2)),15,up=True)
    p.pad('plaque de la carte',XY(CALE),rect(3,24.4,(18.1,-2)),haut-CALE,why='La carte du capteur se visse sur cette face')
    p.cut('place de la carte',XY(-1),rect(106.6,104.6,(-36.7,37.7)),31,up=True,why='Rien ne dépasse devant la face de la carte')
    p.trous('deux vis M2x5 de la carte',PL((16.6,0,0),(-1,0,0),(0,-1,0)),[(-8.4,6.2),(4.3,6.2)],d=1.7,h=4,why='La vis taraude elle-même le plastique')
    p.fin()
def support_ad(): support('RA sensor bracket','Support du capteur AD',90,E_AD,lambda x0,x1,y:[(x0,y+1),(2,21),(2,15),(12.8,15),(12.8,28),(x1,y),(x1,y+1)])
def support_dec(): support('DEC sensor bracket','Support du capteur DEC',70,E_DEC,lambda x0,x1,y:[(x0,y+1),(x0,23.5),(.5,20.5),(.5,15),(13.4,12),(13.4,31),(x1,y),(x1,y+1)])
def contreplaque():
    p=Piece('kits/homing/step/HEMY Homing - Clamp bar.step','Contre-mâchoire','homing','PA12 fritté · la même pour les deux axes'); f=lambda x:PL((x,0,0),(1,0,0),(0,1,0))
    p.pad('barre',XY(),rect(5.3,13.8,(3.25,-1)),7.4); p.cut('logement de l\'entretoise',XY(),rond(5.8)); p.cut('dégagement entre les lèvres, bas',XY(),rect(2.4,3,(0,-1.5))); p.cut('dégagement entre les lèvres, haut',XY(),rect(3.4,4.3,(0,2.15)))
    p.cut('passage des deux vis M2x10',f(0),[rond(2.2,(-4.95,3.6)),rond(2.2,(4.3,3.6))]); p.cut('ouverture de la vis du haut',f(0),rect(20,2.2,(14.3,3.6)))
    p.cut('logement de l\'écrou du bas',f(3.1),rect(12.5,4.4,(-8.75,3.6)),1.9,up=True,why='L\'écrou M2 glisse par le côté ; la vis le centre'); p.cut('logement de l\'écrou du haut',f(3.1),rect(12.5,4.4,(8.3,3.6)),1.9,up=True,why='L\'écrou M2 glisse par le côté ; la vis le centre')
    p.cut('dégagement du roulement du frein',XY(5.7),poly([(3.1,-9),(9,-9),(9,-5.6),(5.9,-5.6),(3.1,-7.9)]),20,up=True); p.cut('dégagement de l\'écrou du frein',XY(6.2),rect(3.6,18,(7.2,0)),20,up=True,why='Pour poser la contre-mâchoire côté AD')
    p.fin()
def jauge():
    p=Piece('kits/homing/step/HEMY Homing - Gauge.step','Jauge 0,6 - 1,6 mm','homing','Impression 3D · outil de réglage, à garder'); a=p.cote('bout_mince',.6,'Bout mince : hauteur des supports au-dessus de la poulie'); b=p.cote('bout_epais',1.6,'Bout épais : distance du capteur au moyeu')
    p.pad('lame mince',XY(),rect(45,6,(22.5,3)),a,why='Règle la hauteur des supports'); p.pad('bout épais',XY(),rect(15,6,(37.5,3)),b,why='Règle la distance du capteur au moyeu'); p.fin()
lance([drapeau_ad,drapeau_dec,support_ad,support_dec,contreplaque,jauge])
