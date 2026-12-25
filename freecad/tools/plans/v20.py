"""Drawings of the machined and printed parts of HEMY v2.0"""
from mep import *
ALU='Aluminium 6061-T6 (conseillé)'; ETAT='v2.0 : PLAN TIRÉ DU MODÈLE 3D. LA MONTURE v2.0 A ÉTÉ CONSTRUITE'; BRUT='brute ou anodisée'; IMP='PETG ou équivalent, imprimé'
STEP='La forme vient du fichier STEP du même nom. Ce plan donne les cotes principales et les perçages.'; TAR=STEP.replace(' et les perçages',', les perçages et les taraudages')
def jeu(*v): PASSE.update({i:{2:2.2,3:3.2,4:4.3,5:5.3}[i] for i in v}); return 'Trous des vis : percer au diamètre de la table. Le modèle et le STEP les montrent à la cote exacte de la vis ('+', '.join(f'Ø{i}' for i in v)+').'
ARETES='Casser les arêtes de 0,2 à 0,4. Sans bavure.'; IMPR='Pièce imprimée en 3D, qui ne porte aucun effort. Le fichier STEP donne la forme.'
P={}
def piece(ref,modele,**k):
    def d(f): P[ref]=(f,modele,k); return f
    return d
def plan(ref):
    PASSE.clear(); f,modele,k=P[ref]; p=Plan(modele,RACINE+'drawings/mount/'+f'{ref} - {os.path.basename(modele)[8:-6]}'); f(p,**k); return p
def F(p,ref,titre,mat,ech,notes,**k): return p.feuille('HEMY2-'+ref,titre,mat,ech,k.pop('fmt','A3'),k.pop('fini',BRUT),etat=ETAT,notes=notes,**k)

@piece('A01','parts/mount/HEMY2 - Main frame A.FCStd')
def a01(p):
    f=F(p,'A01','CHÂSSIS PRINCIPAL A',ALU,'1:1',[STEP,'Origine des cotes : axe de l\'alésage Ø65, qui est l\'axe AD.',jeu(3,4),'Ø80,5 : logement du réducteur ZXK17-100, qui doit y entrer à la main.','Logements des cubes : fond plat à 5 de la face de dessous. Chanfreins de 0,5 dans les angles.',ARETES])
    v=f.vue('dessus',(102,165),label='VUE DE DESSUS'); a=f.coupe(v,'A',(0,0,0),(0,-1,0),(102,262),label_at=(180,262),long=-5); b=f.coupe(v,'B',(-42,0,0),(-1,0,0),(205,165))
    v.origine(); v.cercle(0,0,37); v.dia(0,0,74,(60,60),'Ø<> (perçage)')
    v.suite([-48,0,52],'B',0); v.h(-48,52,'B',1); v.dep(0,[-36],'H',0); v.dep(0,[38],'H',0); v.h(0,50,'H',1)
    v.w(-50,50,'G',3); v.dep(0,[20.7,33.3,37.7],'G',0); v.w(0,37.7,'D',0); v.w(0,48.5,'D',1)
    a.h(-40.25,40.25,'H',0,'Ø<>'); a.h(-32.5,32.5,'B',0,'Ø<>'); a.w(0,9,'G',0); a.w(4,9,'D',0); a.rep(51,1,(10,-6),'2 × 45°'); a.rep(-47.75,.25,(-6,-9),'0,5 × 45°')
    b.h(0,5,'H',0); b.h(0,9,'B',0)
    v.table_trous(238,210); f.iso((362,240),.62); f.notes(22,72,200)
@piece('A02','parts/mount/HEMY2 - Main frame B.FCStd')
def a02(p):
    f=F(p,'A02','CHÂSSIS PRINCIPAL B',ALU,'1:1',[STEP,'Origine des cotes : axe de l\'alésage Ø65, qui est l\'axe DEC.',jeu(3,4),'Ø80,5 : logement du réducteur ZXK17-100, qui doit y entrer à la main.','Logements des cubes : fond plat à 6 de la face de dessous. Chanfreins de 0,5 dans les angles.',ARETES])
    v=f.vue('dessus',(114,165),label='VUE DE DESSUS'); a=f.coupe(v,'A',(0,0,0),(0,-1,0),(114,262),label_at=(202,262)); b=f.coupe(v,'B',(59,0,0),(-1,0,0),(218,165))
    v.origine(); v.cercle(0,0,37); v.dia(0,0,74,(-62,58),'Ø<> (perçage)')
    v.suite([-52,0,68],'B',0); v.h(-52,68,'B',1); v.h(0,-37,'H',0); v.h(0,53,'H',0); v.h(0,-49,'H',1); v.h(0,61,'H',1)
    v.w(-50,50,'G',2); v.w(0,37.7,'G',0); v.w(0,48.5,'G',1); v.w(0,21,'D',0)
    a.h(-40.25,40.25,'H',0,'Ø<>'); a.h(-32.5,32.5,'B',0,'Ø<>'); a.w(0,9,'G',0); a.w(4,9,'D',0); a.rep(65.5,2.5,(10,-6),'5 × 45°'); a.rep(-51,1,(-6,-9),'2 × 45°')
    b.h(0,6,'H',0); b.h(0,9,'B',0)
    v.table_trous(246,212); f.iso((361,240),.55); f.notes(22,72,200)
def laterale(p,ref):
    A_=ref=='A03'; f=F(p,ref,'PLAQUE LATÉRALE '+ref[-1].translate({51:'A',52:'B'}),ALU,'1:1',[STEP,'Origine des cotes : milieu de la plaque.' if not A_ else 'Origine des cotes : milieu de la plaque. Dans cette vue, X va vers la droite.',jeu(3,4,5) if A_ else jeu(3,4),'Le bossage de 1 entre dans le châssis et cale la plaque : ne pas le supprimer.']+(['Trous A : support de chercheur Neewer LS-15. Lumières : passage de ses brides.'] if A_ else [])+[ARETES],fini='anodisée noire (v2.0)')
    s=-1 if A_ else 1; v=f.vue('dessous' if A_ else 'dessus',(102,158),label='VUE INTÉRIEURE'); z=1 if A_ else 2
    a=f.coupe(v,'A',(0,16 if A_ else -20,0),(0,-1,0),(102,267),R=(s,0,0),U=(0,0,-1) if A_ else (0,0,1),label_at=(182,267))
    v.origine(l=13 if A_ else 9.,saut=(2.4,10.4) if A_ else None); q=lambda *L:sorted(s*i for i in L)
    v.h(-53,53,'B',1)
    lo,hi=q(-47,51); v.h(0,lo,'B',0); v.h(0,hi,'B',0)
    l1=[s*-35,s*39]; [v.h(0,i,'H',0) for i in l1]; v.h(0,s*41,'H',1)
    v.w(0,-44,'D',1); v.w(0,46,'D',1); v.w(0,-56,'D',2); v.w(0,58,'D',2); v.w(0,52,'G',0)
    v.rep(s*-49.5,-57.5,(-9 if s>0 else 9,-10),'7 × 45°'); v.rep(52,60,(9,7),'3 angles : 2 × 45°')
    if A_: v.w(-4.5,36.5,'G',1); v.h(17.5,22,'H',2,pa=0,pb=0); v.h(-22,-17.5,'H',2,pa=0,pb=0); a.h(-17.5,17.5,'H',0)
    v.w(-61,61,'G',2); a.w(*( (-3,0) if A_ else (0,3)),'G',0); a.w(*((-1,0) if A_ else (2,3)),'D',0)
    v.table_trous(238,205); f.iso((345,232),.62,(1,-1,-.8) if A_ else (1,-1,.8)); f.notes(22,60,200)
@piece('A03','parts/mount/HEMY2 - Lateral A.FCStd')
def a03(p): laterale(p,'A03')
@piece('A04','parts/mount/HEMY2 - Lateral B.FCStd')
def a04(p): laterale(p,'A04')
def dessus(p,ref):
    A_=ref=='A05'; f=F(p,ref,'PLAQUE SUPÉRIEURE'+('' if A_ else ', SANS ANTENNES'),ALU,'1:1',[STEP,'Origine des cotes : milieu de la plaque.',jeu(3,4)]+(['Ouverture 25,3 × 25,3 : module GPS. Ø6,5 : prise SMA de l\'antenne Wi-Fi.'] if A_ else ['Variante de A05, sans l\'ouverture du GPS ni le trou de l\'antenne Wi-Fi.'])+[ARETES],fini='anodisée rouge (v2.0)')
    v=f.vue('dessus',(102,165),label='VUE DE DESSUS'); a=f.coupe(v,'A',(-24 if A_ else -21.5,0,0),(-1,0,0),(190,165),long=12 if A_ else 0); v.origine(l=11,saut=(3.4,7.8))
    v.h(-50,50,'B',0); v.w(-50,50,'G',1)
    if A_: v.h(0,-37,'H',1); v.h(0,-11.7,'H',0); v.w(17.7,43,'G',0); v.w(0,43,'D',0); v.rep(-13.7+2*math.cos(.785),41+2*math.sin(.785),(8,-9),'4 × R2')
    a.h(0,3,'H',0); a.rep(1,-49,(9,-7),'2 × 45°')
    v.table_trous(230,212); f.iso((358,232),.62); f.notes(22,72,200)
@piece('A05','parts/mount/HEMY2 - Top plate.FCStd')
def a05(p): dessus(p,'A05')
@piece('A05b','parts/mount/HEMY2 - Top plate without antennas.FCStd')
def a05b(p): dessus(p,'A05b')
@piece('A06','parts/mount/HEMY2 - Bottom plate.FCStd')
def a06(p):
    f=F(p,'A06','PLAQUE INFÉRIEURE',ALU,'1:1',[STEP,'Origine des cotes : milieu de la plaque.',jeu(3,4),'Ouvertures : USB-C (avec un dégagement de 1), voyant Ø6, prise 12 V et interrupteur.' if False else 'Ouvertures des prises de la carte principale. Le dégagement de 1 autour de la première est sur la face du dessus.',ARETES],fini='anodisée rouge (v2.0)')
    v=f.vue('dessus',(92,158),label='VUE DE DESSUS'); a=f.coupe(v,'A',(-41,0,0),(-1,0,0),(172,158),label_at=(172,88)); v.origine()
    v.h(-50,50,'B',1); v.w(-57,57,'G',0); a.h(0,2,'H',0); a.h(1,2,'H',1,pa=50,pb=50)
    d=f.detail(v,'B',(-22,45),27,(300,206),2,axes=False)
    d.h(-47.75,-38.25,'B',0); d.h(-15,-5.7,'B',0); d.h(-4,2,'B',0); d.h(-50,-36,'H',1) if False else None
    d.w(43.8,47.6,'G',0); d.w(38.9,47.4,'D',0); d.w(36.1,47.6,'D',1)
    v.w(0,36.1,'D',0); v.w(0,47.6,'D',1); v.h(0,-5.7,'H',0); v.h(0,2,'H',1); v.h(0,-15,'H',2); v.h(0,-38.25,'H',3)
    v.table_trous(180,128,ligne=4.8); f.iso((368,105),.5); f.notes(22,66,200)
@piece('A07','parts/mount/HEMY2 - Brake support.FCStd')
def a07(p):
    f=F(p,'A07','SUPPORT DE FREIN',ALU,'2:1',[STEP,'Quantité : 2.','Origine des cotes : axe de l\'alésage Ø11.',jeu(2,3),'Trous A : entretoises et vis du réducteur. L\'axe AD est à X -29,91 et Y +29,91.','Lamage Ø16 : logement du roulement 625ZZ, à monter à la main.',ARETES])
    x,y=29.914,-29.914; v=f.vue('dessus',(100,160),2,label='VUE DE DESSUS'); a=f.coupe(v,'A',(x,y,0),(0,-1,0),(100,250),2,label_at=(165,250)); v.origine(x,y)
    v.h(13.5,44.914,'B',1); v.h(x,44.914,'B',0); v.h(13.5,x,'B',0); v.w(-44.914,-13.5,'G',2); v.w(y,-13.5,'G',1); v.w(-44.914,y,'G',1)
    v.rep(24*math.cos(math.radians(-45)),24*math.sin(math.radians(-45)),(-14,14),'R24, centré sur l\'axe AD'); v.rep(43.9,-43.9,(9,-6),'3 angles : 2 × 45°')
    a.h(x-8,x+8,'H',0,'Ø<> H8'); a.h(x-5.5,x+5.5,'B',0,'Ø<>'); a.w(0,5,'G',0); a.w(1.5,5,'D',0)
    v.table_trous(205,215,zero=(x,y)); f.iso((355,215),1.7); f.notes(22,72,200)
@piece('A08','parts/mount/HEMY2 - Motor Support.FCStd')
def a08(p):
    f=F(p,'A08','SUPPORT MOTEUR',ALU,'2:1',[STEP,'Quantité : 2.','Origine des cotes : axe du réducteur.','Trou B : pivot, sur le cercle Ø74 du réducteur. Les deux lumières sont des arcs centrés sur lui, pour tendre la courroie.','Trous A : moteur NEMA 17, entraxe 31.',jeu(3),ARETES])
    v=f.vue('dessus',(112,158),2,label='VUE DE DESSUS'); a=f.coupe(v,'A',(0,-43.5,0),(0,-1,0),(112,254),2)
    v.origine(0,0); v.cercle(0,0,37,170,300); v.cercle(0,-37,52.326,125,152); v.cercle(0,-37,9.577,-20,48); v.ligne((0,0),(0,-43.5)) if False else None
    a.w(0,5,'G',0); a.w(0,2,'D',0)
    v.ajoute(0,0); v.w(0,-37,'G',1,pa=0); v.w(0,-43.5,'G',2,pa=0)
    v.ray(0.8,5.3,31,(-6,-26),'R<>'); v.rep(*[c+52.326*q for c,q in ((0,math.cos(math.radians(139))),(-37,math.sin(math.radians(139))))],(-12,24),'lumière 3,1\nR52,3 depuis le pivot'); v.rep(*[c+9.577*q for c,q in ((0,math.cos(math.radians(10))),(-37,math.sin(math.radians(10))))],(26,34),'lumière 3,1\nR9,6 depuis le pivot')
    v.table_trous(238,150); f.iso((330,215),1.3); f.notes(22,66,200)
@piece('A09','parts/mount/HEMY2 - Dovetail.FCStd')
def a09(p):
    n=[TAR,'Origine des cotes : axe du logement Ø45,1, qui est l\'axe DEC, et face d\'appui sur le réducteur (Z 0).','Taraudages, dessinés au diamètre de perçage : 8 × M5 ↧15 en façade (perçage ↧20), 2 × M6 ↧18 au fond des alésages (perçage ↧20), 3 × M3 débouchants (trous B).',jeu(3),'Queue d\'aronde double : Vixen et Losmandy. Flancs à 75° et 60°.','Alésages Ø23,1 : les mâchoires A10 y glissent à la main.',ARETES]
    p.taps={4.2:'M5',5:'M6',2.5:'M3'}; f=F(p,'A09','PLATINE VIXEN / LOSMANDY',ALU,'1:1',n,fini='anodisée noire (v2.0)'); Y=160
    v=f.vue('dessus',(92,Y),label='VUE DE DESSUS (CÔTÉ TÉLESCOPE)'); a=f.coupe(v,'A',(30.01,0,0),(-1,0,0),(192,Y)); b=f.coupe(v,'B',(0,0,0),(-1,0,0),(252,Y))
    e=f.vue('face',(92,247),label='VUE DE FACE (TARAUDAGES M5)',label_at=(188,247)); w=f.vue(((1,0,0),(0,0,-1)),(92,60),label='VUE DES ALÉSAGES',label_at=(180,60))
    v.origine(l=11,saut=(1.4,7.4)); v.h(-50,50,'B',1); v.w(-50,50,'G',1); v.w(0,50,'G',0); v.w(-50,0,'G',0)
    e.h(-34,34,'H',1); e.h(-22,22,'H',0); e.w(0,9,'G',0); e.w(0,19,'G',1); e.w(0,31,'D',0)
    w.h(-30,30,'B',0); w.w(0,-11,'D',0); w.dia(-30,-17.45,23.1,(-34,-17)); w.w(-31,0,'G',0)
    a.w(29,50,'D',0); a.w(26,29,'D',1); a.w(6,26,'D',0); a.h(0,31,'B',0); a.h(0,16,'H',0); a.h(0,24.5,'H',1)
    b.h(0,9,'B',0); b.h(0,16,'B',1); b.h(0,3,'H',0); b.ajoute(0,-22.55); b.ajoute(0,22.55); b.w(-22.55,22.55,'G',0,'Ø<>',pa=0,pb=0)
    v.table_trous(292,222)
    g_=F(p,'A09','PLATINE VIXEN / LOSMANDY',ALU,'1:1',n,fini='anodisée noire (v2.0)'); d=g_.vue('dessous',(100,190),label='VUE DE DESSOUS (CÔTÉ RÉDUCTEUR)')
    d.origine(l=11,sens=(-1,1),saut=(1.4,7.4)); d.dia(0,0,45.1,(58,40)); d.cercle(0,0,27); d.dia(0,0,54,(48,60),'Ø<> (perçage)')
    d.h(-5.5,0,'B',0); d.rep(-2,-40,(-34,-14),'rainure 10 × 45\nfond à Z 13')
    g_.iso((300,235),.95); g_.iso((300,128),.95,(1,-1,-.8),'VUE 3D, DE DESSOUS',label_at=(375,100)); g_.notes(22,85,200)
@piece('A10','parts/mount/HEMY2 - Dovetail Fix.FCStd')
def a10(p):
    f=F(p,'A10','MÂCHOIRE DE LA PLATINE',ALU,'2:1',[STEP,'Quantité : 2.','Origine des cotes : axe du cylindre Ø23 et face du dessous.','Ø23 : glisse dans l\'alésage Ø23,1 de la platine A09, sans point dur.','Lamage Ø8,2, ouvert vers l\'avant : guide du ressort C22.',ARETES])
    v=f.vue('dessus',(85,128),2,label='VUE DE DESSUS'); g_=f.vue('face',(85,222),2,label='VUE DE FACE'); a=f.coupe(v,'A',(0,0,0),(-1,0,0),(205,222),2,U=(0,0,1))
    v.h(-11.5,11.5,'B',0,'Ø<>') ; v.h(-4.1,4.1,'B',1,pa=-6.45,pb=-6.45) if False else None; v.w(0,-6.45,'D',0); v.w(0,7.05,'D',0); v.w(0,-1.35,'G',0)
    z=2; a.w(z,35.825,'G',1); a.w(z,18,'D',1); a.w(z,22,'D',2); a.w(z,33,'G',0) if False else None
    g_.h(-4.1,4.1,'B',0)
    a.h(3.45,9.45,'B',0,'Ø<>'); a.cache(6.4,17.9,6.5,22.1); f.iso((330,215),2.2); f.notes(22,72,200)
@piece('A11','parts/mount/HEMY2 - Output DC base.FCStd')
def a11(p):
    p.taps={4.2:'M5',2.5:'M3'}; f=F(p,'A11','BRIDE DE SORTIE AD',ALU,'1:1',[TAR,'Origine des cotes : axe de la bride, qui est l\'axe AD.','Taraudages dessinés au diamètre de perçage : M5 (trous B) et M3 (trous C), débouchants.',jeu(3),'Le kit Alimentation remplace cette pièce : voir HEMY-PW-01.',ARETES],fini='anodisée rouge (v2.0)')
    v=f.vue('dessous',(98,120),label='VUE DE DESSOUS (LOGEMENT)') if False else None
    v=f.vue('dessus',(78,175),label='VUE DE DESSUS (CÔTÉ PIED)'); a=f.coupe(v,'A',(0,0,0),(0,-1,0),(78,255),label_at=(78,232)); d=f.vue('dessous',(185,175),label='VUE DE DESSOUS (CÔTÉ RÉDUCTEUR)'); b=f.coupe(v,'B',(0,0,0),(-1,0,0),(185,250),U=(0,0,1),label_at=(185,230))
    v.origine(l=6.); v.cercle(0,0,27); v.dia(0,0,54,(44,44),'Ø<> (perçage)'); v.dia(0,0,64,(-34,-40)); v.w(0,34.5,'G',0); v.w(-32,34.5,'G',1); v.h(0,10.5,'H',0); v.w(0,22,'D',1)
    d.dia(0,0,45.5,(-40,34)); d.h(-6.5,6.5,'B',0)
    a.w(0,19,'G',0); a.w(0,9,'D',0); a.w(9,17,'D',0); a.h(-22.75,22.75,'B',0,'Ø<>')
    b.w(0,19,'G',0)
    v.table_trous(262,215,ligne=4.8,coupe_en=None); f.iso((375,250),.75); f.notes(22,72,200)
@piece('A12','parts/mount/HEMY2 - Pulley 70Ts CNC.FCStd')
def a12(p):
    f=F(p,'A12','POULIE PRINCIPALE, 70 DENTS',ALU,'2:1',[STEP,'Quantité : 2.','Denture GT2, pas 2 mm, 70 dents : diamètre primitif 44,56, diamètre extérieur 44,06. Courroie de 6.','Alésage Ø25,1 : se monte sur l\'arbre creux du réducteur, côté large vers le réducteur. Trois vis sans tête M3x3 (S07) la bloquent depuis l\'intérieur de l\'arbre.','Rebord Ø19 : butée contre le bout de l\'arbre.',ARETES])
    v=f.vue('arriere',(95,160),2,label='VUE CÔTÉ RÉDUCTEUR',axes=True); a=f.coupe(v,'A',(0,0,0),(1,0,0),(200,160),2,U=(0,0,1))
    v.dia(0,0,25.1,(40,58)); v.dia(0,0,19,(-34,56)); a.w(-22.028,22.028,'G',0,'Ø<>',pa=9,pb=9); a.h(0,9,'B',1); a.h(0,3,'B',0); a.h(8.5,9,'H',0) if False else None
    f.iso((330,210),1.9,(1,1,.8)); f.notes(22,76,200)
@piece('A13','parts/mount/HEMY2 - SWB-003-shaft coupling.FCStd')
def a13(p):
    f=F(p,'A13','ACCOUPLEMENT DE L\'ARBRE DU FREIN','Laiton, ou aluminium (0,4 g)','5:1',[STEP,'Pièce facultative : voir « Brake shaft and coupling » dans la nomenclature de la v2.0. Elle n\'a jamais été essayée.','Méplat : à 4,5 du côté opposé de l\'alésage, pour l\'arbre C08 tel qu\'il est livré.',ARETES],densite=8.5,fini='brute')
    v=f.vue('dessus',(110,160),5,label='VUE DE DESSUS'); a=f.coupe(v,'A',(0,0,0),(0,-1,0),(110,245),5,label_at=(165,245),long=10)
    v.h(-4,4,'B',0); v.w(-4,4,'G',0); v.w(-2.5,2,'D',1); v.dia(0,0,5,(-35,-28)); v.rep(3.5,3.5,(12,8),'4 angles : 1 × 45°'); a.w(0,3.5,'G',0); f.iso((310,190),7); f.notes(22,72,200)
@piece('B01','parts/mount/HEMY2 - I3D - Dovetail PCB cover.FCStd')
def b01(p):
    f=F(p,'B01','CAPOT DE LA CARTE DE LA PLATINE',IMP,'2:1',[IMPR,'Les deux trous Ø3 sont ceux des vis M3 du capot.','Imprimer la face plate sur le plateau.'],fini='brute d\'impression',densite=1.27)
    v=f.vue('dessus',(95,170),2,label='VUE DE DESSUS'); a=f.coupe(v,'A',(0,-29.5,0),(0,-1,0),(95,245),2,label_at=(150,245)); b=f.coupe(v,'B',(-7,0,0),(-1,0,0),(180,170),2)
    v.h(-12,13,'B',1); v.w(-50,-29.5,'G',0); v.h(-7,8,'H',1); a.w(0,3.4,'G',0); a.w(0,2,'D',0); b.h(0,5,'B',0); b.h(0,2,'H',0); v.dia(-7,-29.5,3,(47,-40),'2 × Ø<>, lamage\nØ6 ↧2 dessous')
    f.iso((330,215),3); f.iso((330,120),3,(1,-1,-.8),'VUE 3D, DE DESSOUS'); f.notes(22,72,200)
@piece('B02','parts/mount/HEMY2 - I3D - GPS cover.FCStd')
def b02(p):
    f=F(p,'B02','CAPOT GPS',IMP,'2:1',[IMPR,'Texte gravé de 0,2 sur le dessus.','Rayons extérieurs du boîtier : R3,5 aux angles, R1,5 sur le dessus.'],fini='brute d\'impression',densite=1.27)
    v=f.vue('dessus',(90,165),2,label='VUE DE DESSUS',doux=False); a=f.coupe(v,'A',(0,0,0),(-1,0,0),(175,165),2); d=f.vue('dessous',(250,165),2,label='VUE DE DESSOUS',label_at=(250,112)) 
    v.h(-14.5,14.5,'B',1); v.w(-21,21,'G',1); v.w(-17.75,17.75,'G',0); v.w(-14.5,14.5,'D',0); a.h(0,4.5,'B',0); a.h(0,2,'H',0); a.h(0,3.5,'H',1); v.dia(0,17.75,3,(26,12),'2 × Ø<>')
    d.h(-12.75,12.75,'H',0); d.w(-12.75,12.75,'D',0)
    f.iso((350,220),2.3); f.notes(22,72,200)
@piece('B03','parts/mount/HEMY2 - I3D - Antenna Support.FCStd')
def b03(p):
    f=F(p,'B03','SUPPORT DE L\'ANTENNE GPS',IMP,'2:1',[IMPR,'Trous Ø3,2 pour vis M3, à l\'entraxe des vis du capot B02.'],fini='brute d\'impression',densite=1.27)
    v=f.vue('face',(100,190),2,label='VUE DE FACE'); d=f.vue('dessus',(100,140),2,label='VUE DE DESSUS')
    v.h(-17.75,17.75,'H',0); v.h(-21.5,21.5,'H',1); v.w(0,10,'G',0); v.w(0,5,'D',0); v.dia(17.75,5,3.2,(26,-16),'2 × Ø<>') ; d.h(-12.5,12.5,'B',0); d.h(-7,7,'H',0) if False else None; d.w(0,6.6,'G',0); d.w(0,3,'D',1); d.w(0,1.2,'D',0)
    f.iso((310,190),2.3); f.notes(22,72,200)
