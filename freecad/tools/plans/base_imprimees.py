"""Drawings of the printed parts of the Polar Base: they check the main sizes, the printer works from the 3D file"""
from auto import *
from base_usinees import ETAT
IMPR='Pièce imprimée en 3D, PETG ou ASA, 5 parois. La forme vient des fichiers STEP et STL du même nom. Ce plan donne les cotes utiles, pour le contrôle.'
FDC='AVANT D\'IMPRIMER : mesurer un vrai fin de course K09 et comparer avec le tableau du guide de la base polaire.'
SEC='AVANT D\'IMPRIMER la pièce entière : imprimer un secteur de 60° et essayer la courroie. Dents GT2, pas de 2. Dents de courroie imprimées : jamais essayées.'
MAIN,KIT='Version à la main et kit moteurs.','Kit moteurs.'; P={}
def piece(ref,modele):
    def d(f): P[ref]=(f,modele,{}); return f
    return d
def plan(ref):
    f,modele,k=P[ref]; p=Plan(f'parts/polar-base/HEMY Polar Base - {modele}.FCStd',RACINE+f'drawings/polar-base/{ref} - {modele}'); p.taps={}; f(p,ref); return p
def S(p,ref,titre,notes,**k): return Std(p,'HEMY-PB-'+ref,titre,'PETG ou ASA, imprimé',[IMPR]+notes,ETAT,projet='HEMY base polaire',**{**dict(taps={},table=None),**k})
Q='Quantité : 1. '
def fines(*L):
    for v in L: v.v.ViewObject.LineWidth=.13      # the lines of the teeth are very close
@piece('P01','Altitude wheel')
def p01(p,r):
    s=S(p,r,'VOLANT D\'ALTITUDE, 90 DENTS',[Q+MAIN,SEC,'À imprimer les dents en bas, support à l\'intérieur seulement. Trois logements d\'écrou M4 et trois passages Ø4,4 à 120° : ses vis sans tête le centrent sur le moyeu B06.'],face=0,axes=(False,True,False))
    a=s.face; a.h(25-8.1,25+8.1,'B',0,'Ø<>'); a.h(25-28.394,25+28.394,'B',1,'Ø<>'); a.h(25-13.4,25+13.4,'H',0,'Ø<>'); a.w(-27,-14.2,'D',0); a.w(-17.3,-10.5,'D',1); a.w(-27,-21,'D',2); s.fin(L=False,P=False); fines(s.gauche,*s.vues3d)
@piece('P02','Azimuth wheel')
def p02(p,r):
    s=S(p,r,'VOLANT D\'AZIMUT',[Q+MAIN,'Il se met directement sur la vis d\'azimut. L\'écrou M6 se loge dans l\'hexagone de 10,1 sur plats, la butée à billes et les rondelles ressort dans le Ø15,2.','Côté moyeu : quatre points Ø2,4, profonds de 0,8. Ils montrent un quart de tour.'],face=-87.5,axes=(False,False,True))
    a=s.face; a.w(24-7.6,24+7.6,'G',0,'Ø<>'); s.gauche.dia(87.5,24,41,(36,-36),'Ø<>'); a.w(24-8.4,24+8.4,'D',1,'Ø<>'); a.h(-38.3,-30.505,'B',0); a.h(-38.3,-28,'H',0); a.h(-38.3,-25.505,'B',1); s.fin(L=False,P=False,H=False)
@piece('P03','Brake flag')
def p03(p,r):
    s=S(p,r,'DRAPEAU DU FREIN',[Q+'Version à la main. En rouge.','Se serre sur la tête de la vis du frein en arc. Quand la flèche montre le pivot, le frein est serré. Le bras touche la tête de la vis du pivot avant un tour complet.'])
    g_=s.gauche; g_.dia(34.2,-11.1,18.06,(30,-24),'Ø<>'); g_.dia(34.2,-11.1,22.8,(-34,-20),'Ø<>'); s.face.h(61,62,'H',0); s.fin(P=False)
@piece('P04','Azimuth pulley (kit)')
def p04(p,r):
    s=S(p,r,'POULIE D\'AZIMUT, 48 DENTS',[Q+KIT,SEC,'Emmanchée sur la tête de la vis d\'azimut : hexagone de 10,15 sur plats. Trois vis sans tête M3 à 120°, leurs écrous dans les trois logements. Trou Ø4 : pour la chasser au démontage.'],face=-87.5,axes=(False,False,True))
    a=s.face; a.w(24-7.6,24+7.6,'D',0,'Ø<>'); a.h(-61.9,-56.3,'H',0); a.h(-63.5,-56.3,'H',1); a.h(-65.9,-61.9,'B',0); s.fin(P=False,H=False); s.gauche.dia(87.5,24,4,(24,-36),'Ø<>'); s.gauche.dia(87.5,24,20.8,(-34,-34),'Ø<>'); fines(s.dessus,*s.vues3d)
@piece('P05','Azimuth belt cover (kit)')
def p05(p,r):
    s=S(p,r,'CAPOT DE LA COURROIE D\'AZIMUT',[Q+KIT,FDC,'Il porte aussi le fin de course d\'altitude (repère ALT gravé). Contre la joue ouest, 2 vis M3.'],axes=(False,False,True),kmax=2)
    g_=s.gauche; g_.h(56,20,'B',0); g_.h(78.5,16,'B',1); g_.w(40.7,52,'D',0); g_.dia(56,40.7,6.2,(-26,30),'Ø<>, passage Ø3,4'); s.face.h(-67.6,-66,'H',0); s.fin(P=False)
@piece('P06','Altitude belt cover (kit)')
def p06(p,r):
    s=S(p,r,'CAPOT DE LA COURROIE D\'ALTITUDE',[Q+KIT,'Sous la traverse B05, 2 vis M3 par-dessous. Fond et parois de 1,6. Trou Ø7 : évacuation de l\'eau.'],axes=(False,True,False))
    d,a=s.dessus,s.face; d.h(-30.108,-13.108,'H',0); d.w(-19.9,-4,'D',0); a.w(-9.1,-6.1,'D',0); s.fin()
@piece('P07','Azimuth cover')
def p07(p,r):
    s=S(p,r,'CACHE-POUSSIÈRE DE L\'ÉCROU D\'AZIMUT',[Q+'Version à la main.','Posé sur l\'écrou d\'azimut B08, une fois fendu. La languette de 1,1 entre dans la fente de l\'écrou.'],axes=(False,False,False))
    d,a,g_=s.dessus,s.face,s.gauche; a.h(-8.3,6.5,'H',0); a.w(17,18.2,'D',0); g_.h(13.5,10.5,'B',0); s.fin()
@piece('P08','Tension hook (kit tool)')
def p08(p,r):
    s=S(p,r,'CROCHET DE TENSION',[Q+'Outil du kit moteurs : il ne reste pas dans la monture.','Un peson à bagages tire dessus, par le trou Ø6,4, pour tendre la courroie.'],face=0)
    d,a=s.dessus,s.face; d.h(0,24,'H',1); d.dia(0,0,18.5,(24,29),'Ø<>'); d.dia(24,0,6.4,(26,-20),'Ø<>'); a.w(0,2,'G',0); s.fin(H=False); a.w(p.sh.BoundBox.ZMin,p.sh.BoundBox.ZMax,'D',0)
@piece('P10','Latitude scale')
def p10(p,r):
    s=S(p,r,'ÉCHELLE DE LATITUDE',[Q+'Version à la main. Plaque lisse.','Coller dessus l\'échelle en papier du guide, imprimée à 100 %. Collée sur la joue ouest B03W, sous le pivot. Rayon moyen 27,5 autour de l\'axe du pivot.'],axes=(False,False,False))
    g_=s.gauche; g_.ray(-14,62.5,33,(30,-40),'R<>') ; s.fin()
@piece('P12','Centring rings (set)')
def p12(p,r):
    s=S(p,r,'BAGUES DE CENTRAGE',['Quantité : 1 jeu de 11 bagues. Version à la main.','5 petites Ø8,1 × Ø6,1 × 1,7 pour les rondelles ressort. 4 minces Ø7,9 × Ø6,1 × 2 pour les collerettes de la couronne. 2 grandes Ø18,8 × Ø16,2 × 2,8 pour les rondelles M18.'])
    d,a=s.dessus,s.face; d.dia(48,0,8.1,(24,12),'5 × Ø<>'); d.dia(48,0,6.1,(24,-1),'5 × Ø<>'); d.dia(36,-12,7.9,(30,-6),'4 × Ø<>'); d.dia(36,-12,6.1,(26,-16),'4 × Ø<>'); d.dia(38,18,18.8,(30,14),'2 × Ø<>'); d.dia(38,18,16.2,(34,2),'2 × Ø<>'); a.w(0,1.7,'D',0,pb=60,pa=60); a.w(0,2,'G',0); a.w(0,2.8,'D',1); s.fin(L=False,P=False,H=False)
@piece('P13','Controller box')
def p13(p,r):
    s=S(p,r,'BOÎTIER DE COMMANDE',[Q+KIT+' Voir le guide de la commande.','Côté gauche : prises AZ et ALT Ø12,3, interrupteur ON Ø6,3, presse-étoupe de l\'arrivée 12 V Ø12,8. Grand côté : END et START Ø12,3. Bagues laiton M3 posées à chaud dans les 8 trous Ø4.','Oreilles : sangle auto-agrippante de 25.'],axes=(False,False,True),k=1,kmax=1,isos=(),noms=dict(dessus='VUE DE DESSUS (ouverte)'))
    d,a,g_=s.dessus,s.face,s.gauche; d.h(-66.25,94.05,'B',1); d.w(.25,77.75,'G',1); d.h(3.25,86.75,'H',0); d.w(3.25,63.75,'D',0); g_.w(0,19.5,'D',0); g_.suite([-13,-34,-51,-66],'B',0); s.dessus.label_at=(258,96); f=s.fin(); [f.texte(*g_.pap(-y,30.5),t,2.6) for y,t in((13,'AZ'),(34,'ALT'),(51,'ON'),(66,'12 V'))]; f.iso((325,155),.55,(-1,-1,1.3))
@piece('P14','Controller lid')
def p14(p,r):
    s=S(p,r,'COUVERCLE DU BOÎTIER DE COMMANDE',[Q+KIT+' Voir le guide de la commande.','Porte le ventilateur de 40 : 4 trous Ø3,4 à l\'entraxe 32 dans les deux sens. Les 4 trous Ø3,4 des coins reçoivent les vis M3 du boîtier. Repères gravés de 0,6 au-dessus des prises.'],axes=(False,True,False),k=1,kmax=1,monte=13,iso_k=.4,x_iso=362)
    d,a=s.dessus,s.face; d.h(-66.25,94.05,'B',1); d.w(.25,77.75,'G',1); d.h(3.4,35.4,'H',0); a.w(36,38.4,'D',0); s.fin()
@piece('P15','Azimuth switch block (kit)')
def p15(p,r):
    s=S(p,r,'BLOC DES FINS DE COURSE D\'AZIMUT',[Q+KIT,FDC,'À imprimer la face sud en bas, comme dans le fichier, sans support. Se serre sur le bord de la joue est B03E par 2 vis M3x12 : aucun perçage.','Trou Ø1,7 : la vis M2 y fait son filet. Fentes et fenêtres : réglage du déclic.'],axes=(False,False,False),kmax=2)
    d,a,g_=s.dessus,s.face,s.gauche; a.w(10.1,13.7,'D',0); a.w(16.5,27.15,'D',1); a.h(39.791,49.291,'H',0); d.w(-63,-53.5,'D',0); a.h(57.5,64.5,'B',0); s.fin(noms='XZ')
@piece('P16','Nut bar (kit)')
def p16(p,r):
    s=S(p,r,'BARRETTE À ÉCROUS',[Q+KIT,FDC,'Glisse dans le bloc P15 et tient les deux écrous M2 du fin de course AZ-. 2 trous Ø2,4, logements hexagonaux de 4,3 sur plats, profonds de 1,7, au dos, en haut pendant l\'impression.'],axes=(True,False,False))
    a=s.face; a.h(41.791,51.291,'H',0); a.w(25.85,29.15,'D',0); s.fin()
@piece('P17','Pressure pad (kit)')
def p17(p,r):
    s=S(p,r,'PATIN DE PRESSION',[Q+KIT,'Libre entre les deux vis de serrage du bloc P15 et la joue côté est. Il répartit la poussée, la joue n\'est pas marquée.'],axes=(False,)*3); s.fin()
# ---- the pointer and the cam are turned in the model: views along their own axes
def tourne(p,ref,titre,notes,k):
    import math as m; a=m.radians(-42.5); d,e=V(0,m.cos(a),m.sin(a)),V(0,-m.sin(a),m.cos(a)); p.taps={}
    f=p.feuille('HEMY-PB-'+ref,titre,'PETG ou ASA, imprimé, rouge',ech(k),'A3',etat=ETAT,densite=1.27,projet='HEMY base polaire',notes=[IMPR]+notes); return f,d,e
@piece('P11','Latitude pointer')
def p11(p,r):
    f,d,e=tourne(p,r,'AIGUILLE DE LATITUDE',[Q+'Version à la main. Avec le kit moteurs, la came P18 la remplace : la garder.','Serrée sur la tête de la vis du pivot ouest. La pointe passe à 0,4 de l\'échelle.'],4)
    v=f.vue((tuple(d),tuple(-e)),(103,205),4,'VUE DE L\'OUEST',o=(-67,*(d*5.8)[1:]),axes=False); w=f.vue((tuple(d),(1,0,0)),(103,105),4,'VUE DE DESSUS',o=(-62.15,*(d*5.8)[1:]),axes=False)
    v.dia(0,0,18.06,(-40,40),'Ø<>'); v.dia(0,0,22.4,(-44,-36),'Ø<>'); v.axe((-11.2,0),(11.2,0)); v.axe((0,-11.2),(0,11.2)); v.h(0,22.8,'B',0); w.w(-67,-61.35,'G',0); w.w(-67,-63.3,'D',0); w.w(-67,-57.3,'D',1); f.iso((310,215),4,(-1,-.6,.8)); f.notes(22,42,205)
@piece('P18','Switch cam with pointer (kit)')
def p18(p,r):
    f,d,e=tourne(p,r,'CAME DES FINS DE COURSE, AVEC AIGUILLE',[Q+KIT+' Elle remplace l\'aiguille P11.',FDC,'Serrée sur la tête de la vis du pivot ouest par une vis M3x12. Deux paliers à R45, un creux à R42,8 : le galet monte sur un palier un tour de volant avant chaque butée. À imprimer la face extérieure en bas.','Encoche de 2 : un trait de peinture y montre si la came a tourné.'],2)
    v=f.vue((tuple(d),tuple(-e)),(103,212),2,'VUE DE L\'OUEST',axes=False); w=f.vue((tuple(d),(1,0,0)),(103,112),2,'VUE DE DESSUS',axes=False)
    v.axe((-12.6,0),(12.6,0)); v.axe((0,-12.6),(0,12.6)); v.dia(0,0,25.2,(-38,26),'Ø<>'); v.dia(0,0,14,(-40,-22),'Ø<>'); w.w(-73,-68.6,'D',0); w.w(-73,-61.3,'D',1); w.w(-73,-57.4,'D',2); f.iso((240,210),1.5,(-1,-.6,.8)); f.iso((350,210),1.5,(1,.6,.8),'VUE 3D, CÔTÉ JOUE'); f.notes(22,52,205)
