"""Drawings of the two big machined parts: v2.2 saddle and v2.6 counterweight plate"""
from kits import *
P=dict(P); P.clear()
def piece(ref,modele,**k):
    def d(f): P[ref]=(f,modele,k); return f
    return d
def plan(ref):
    f,modele,k=P[ref]; kit=ref.split('-')[0]; p=Plan(f'Kit v{kit}/HEMY{kit} - {modele}.FCStd',RACINE+f'Plans/Kit v{kit}/{ref[len(kit)+1:]} - {modele}',**k); p.ref='HEMY'+ref; p.kit=kit; f(p); return p

@piece('2.2-01','Saddle')
def f2201(p):
    f=p.feuille(p.ref,"PLATINE À QUEUE D'ARONDE (1/2)",'7075-T6 SEULEMENT','1:1','A2','anodisée noire, 10 à 20 µm',etat=ETAT,projet='HEMY v2.2',densite=2.795,notes=[
     'Pas de 6061 ni de 6082 : la marge calculée tomberait à 1,0. Quantité : 1. Masse finie : environ 533 g. Référence R : la face R, contre le réducteur.',
     'Cotes serrées, mesurées APRÈS anodisation : alésage Ø45,1 +0,05/0 et deux alésages H2 Ø23,1 +0,05/0.',
     '20 trous sont filetés (H4 à H8). Le modèle et le fichier STEP ne montrent pas les longueurs de filet : la table fait foi. Profondeurs au plein diamètre ; la pointe du foret vient en plus, sauf pour H8.',
     'H8 : fond plat. Il ne reste que 1,7 de métal au-dessus : jamais plus de 5,0 de profondeur, pointe d\'outil comprise. Parois minces : 0,9 entre H3 et le plan Z 18 ; 1,5 sous le logement du tiroir ; 1,7 au-dessus du passage des câbles.',
     'H4 : trou pour filet rapporté (taraud spécial STI M6 × 1), pas un taraud M6 ordinaire. Filets livrés à part.',
     'Position des 12 trous H1 et des 4 trous H8 : Ø0,2 par rapport à l\'axe de l\'alésage Ø45,1. 0° = +X, sens inverse des aiguilles d\'une montre, vu de dessus. Bord du Ø3,2 de H1 au fond du lamage : ébavurer seulement, 0,1 au plus.',
     'Queues d\'aronde : fraise de 60° (mâchoire haute) et de 75° (mâchoire basse). Fond des deux angles : R0,4 au plus, sans gorge.',
     'H2, bord du plan Z 18 (X ±24,5 et ±47,5) : R2 au plus, fraise de Ø4 au plus, 26 de sortie, depuis l\'arrière. Un rayon plus grand toucherait le mors. Axes de H2, H3 et H4 alignés en X à 0,05.',
     'Règle gravée : 0,3 de profondeur, traits de 0,5 et 0,7 de large. Logement du tiroir : coins R2 jusqu\'à 25 de la face avant. Tunnel des câbles : R2,5, 32 de profondeur.',
     'Arêtes cassées à 0,3, sauf cotes et note 6. Chanfreins du modèle : 0,5 dessus, 0,6 dessous, 1 aux bords des mors. Passage des câbles : R0,5, sans bavure ; son arête intérieure basse se fait à la main ou à la fraise boule, R0,3 à 0,8.',
     'Boucher les 20 filetages H4 à H8 pendant l\'anodisation. Rugosité : Ra 3,2 partout ; Ra 1,6 pour H2, l\'alésage Ø45,1 et la face R.'])
    v=f.vue('dessus',(112,340),1,'VUE DE DESSUS (côté télescope)'); b=f.vue('dessous',(275,340),1,'VUE DE DESSOUS (côté réducteur)')
    a=f.coupe(v,'A',(0,0,0),(1,0,0),(400,362),1,R=(0,1,0)); h=f.coupe(v,'B',(36,0,0),(1,0,0),(400,278),1,R=(0,1,0))
    c=f.coupe(b,'C',(25.679,0,0),(1,0,0),(528,362),1,R=(0,1,0),hach=True); e=f.coupe(b,'E',(-16,0,0),(1,0,0),(528,278),1,R=(0,1,0),hach=True)
    g_=f.vue('face',(112,200),1,'VUE AVANT (côté tiroir)'); r_=f.vue('arriere',(275,200),1,'VUE ARRIÈRE (côté molettes)'); d=f.vue('droite',(400,195),1,'VUE DE DROITE')
    v.origine(); v.cercle(0,0,27); v.h(-60,60,'B',1); v.w(-50,50,'G',0); v.rep(58,48,(8,8),'4 × 45°'); v.rep(0,45.75,(-16,14),'H9'); v.rep(25.679,8.343,(42,10),'H1'); v.rep(-40,-46,(4,-11),'règle gravée, 0,3')
    b.cercle(0,0,27); b.dia(0,0,45.1,(-46,64),'Ø<> +0,05/0'); b.dia(0,0,40.4,(56,56)); b.w(0,5,'G',0,pb=-16); b.w(-7.5,0,'G',1,pa=-15); b.h(-12,12,'B',1,dec=-6); b.h(0,16,'B',2); b.h(0,15,'B',3)
    b.rep(16,5,(45,4),'H8'); b.rep(15,-7.5,(46,-6),'H8'); b.rep(21.843,-15.87,(16,-42),'H1 (Ø54)'); b.rep(-22,-22,(-30,-36),'Face R, Ø64')
    a.h(-50,-47,'H',0); a.h(-50,-25,'B',0); a.h(-50,-18,'B',1); a.w(0,11,'D',1,'<> ±0,1'); a.w(0,9,'D',0,'<> ±0,1'); a.rep(49.75,31.95,(8,8),'0,5 × 45°')
    h.h(29,50,'H',0); h.h(6,26,'B',0); h.h(26,29,'B',1); h.w(0,13,'D',0); h.w(0,19.45,'D',1)
    g_.h(-33.4,33.4,'B',0); g_.h(-25.7,25.7,'B',1); g_.h(-29,29,'B',2); g_.h(0,37.5,'H',0); g_.h(37.5,49.5,'H',0); g_.w(0,9,'D',0); g_.w(9,19,'D',0); g_.w(0,14,'G',0); g_.rep(-49.5,19,(-3,22),'H6'); g_.rep(-29,14,(-4,28),'H7'); g_.rep(31,20,(44,20),'façade : 3 de creux')
    r_.h(-36,36,'B',0,'<> ±0,1'); r_.rep(36+11.2,16.5,(14,-26),'H2'); r_.rep(-36,13,(-34,-24),'H3, H4')
    d.w(0,18,'G',0); d.w(0,10,'D',0); d.w(0,26.5,'D',1); d.w(0,32.2,'D',2); d.h(-15,15,'B',0); d.rep(15,10,(24,-20),'H5'); d.rep(49.7,1.3,(9,-15),'0,6 × 45°')
    f.tableau(262,132,'TROUS',['Rep.','Nb','Position','Trou','Profondeur de perçage','Filetage utile'],[
     ['H1',12,'sur Ø54, à 18, 36, 54, 72, 108, 126, 144, 162, 198, 216, 324, 342°','Ø3,2 débouchant, lamage Ø6,2 dessus','fond à 12,5 ±0,1 de R','lisse'],
     ['H2',2,'X ±36, Z 19,45','Ø23,1 +0,05/0, fond plat','21 depuis l\'arrière','lisse'],
     ['H3',2,'X ±36, Z 13','Ø8,2, fond plat','3 depuis le fond de H2','lisse'],
     ['H4',2,'X ±36, Z 13','Ø6,3, pour filet rapporté M6 × 1','20 depuis le fond de H3','taraud STI, 14 mini'],
     ['H5',4,'aux deux bouts : Y ±15, Z 10','M5 × 0,8 – 6H (Ø4,2)','13','10 mini'],
     ['H6',8,'face avant : X ±37,5 et ±49,5, Z 9 et 19','M5 × 0,8 – 6H (Ø4,2)','18','15 mini'],
     ['H7',2,'fond de façade : X ±29, Z 14','M3 × 0,5 – 6H (Ø2,5)','9','7 mini'],
     ['H8',4,'fond Ø40,4 : (±16, 5), (±15, -7,5)','M2,5 × 0,45 – 6H (Ø2,05)','5,0 +0/-0,1, fond plat','3,8 mini'],
     ['H9',1,'X 0, Y 45,75','Ø5 débouchant','–','lisse']],h=2.2,ligne=4.4)
    rep_iso(c,-28,0,(6,-15),['<PLAN|0,03>','<Ra 1,6>']); reference(c,29,0,(0,-1),'R'); rep_iso(d,0,18,(-6,26),['<PARA|0,05|R>'])
    f.notes(20,128,222)
    f=p.feuille(p.ref,"PLATINE À QUEUE D'ARONDE (2/2)",'7075-T6 SEULEMENT','1:1','A2','anodisée noire, 10 à 20 µm',etat=ETAT,projet='HEMY v2.2',densite=2.795,notes=[])
    k1=f.detail(d,'F',(-36,23.5),17.5,(95,310),3); k1.w(26.5,32.2,'D',0); k1.w(18,26.5,'D',0); k1.h(-50,-37.5,'B',0); k1.h(-50,-22.5,'B',1); k1.angle((-37.5,26.5),(-33,26.5),(-36,29.098076),13,'60°'); k1.angle((-22.5,18),(-20,18),(-21.9,20.239230),11,'75°')
    k2=f.detail(h,'G',(29,16),21.5,(235,310),2,'DÉTAIL G, logement de mors (2:1)');  k2.w(9.85,16.15,'G',0,'Ø<>'); k2.rep(14,16.15,(-8,24),'STI M6 × 1, 14 mini')
    k3=f.detail(r_,'L',(-36,16.5),17,(365,310),2,'DÉTAIL L, vu de l\'arrière (2:1)'); k3.w(18,19.45,'G',0,'<> +0,1/0',pb=-36); k3.w(13,19.45,'D',0,'<> ±0,05',pa=-36,pb=-36); k3.dia(-36,19.45,23.1,(-30,-26),'Ø<> +0,05/0'); k3.h(-47.46,-24.54,'B',0); k3.rep(-24.6,18,(16,-14),'R2 au plus')
    k4=f.detail(c,'J',(8.343,9),9.5,(90,130),3,'DÉTAIL J, trou H1 (3:1)',pref=90); k4.w(0,12.5,'D',0,'<> ±0,1'); k4.h(5.243,11.443,'H',0,'Ø<>'); k4.h(6.743,9.943,'B',0,'Ø<>')
    k5=f.detail(e,'K',(8,10),9.5,(215,130),3,'DÉTAIL K, trou H8 (3:1)'); k5.w(11,16,'G',0,'<> +0/-0,1'); k5.w(16,17.7,'G',1,pa=5); k5.rep(5,13,(30,24),'M2,5')
    f.iso((350,130),.85); f.iso((505,310),.85,(-1,-1,-.8),'VUE 3D, DE DESSOUS')

@piece('2.6-01','Counterweight plate')
def f2601(p):
    p.taps={10.2:'M12'}
    f=p.feuille(p.ref,'PLAQUE CONTREPOIDS','6061-T6, brut de 20','1,5:1','A2','brute ou anodisée',etat=ETAT,projet='HEMY v2.6',densite=2.7,notes=[
     'Quantité : 1. Masse finie : environ 450 g.','Un seul trou est fileté : B1, M12 × 1,75 – 6H, fraisé APRÈS le chanfrein d\'entrée. 13,5 de filet complet au moins. Fond PLAT à 15,2 +0/-0,2 de la face du bossage. Pas de foret à pointe : il doit rester 1,8 de matière au fond, au moins.',
     'Les quatre trous B2 et B3 sont lisses. Entraxes entre les quatre trous : ±0,1. Chanfrein de 0,3 × 45° côté appuis.','Les quatre appuis du dos sont dans un même plan, à 0,05 près. Congé R0,7 à leur pied : ne pas réduire.','Autres arêtes : cassées à 0,2. Si la plaque est anodisée : boucher B1.','Texte gravé à 0,4, ou marqué au laser. Il existe un fichier STEP sans le texte.','Origine des cotes : axe du trou B1.'])
    v=f.vue('dessus',(125,287),1.5,'VUE DE FACE (côté barre)'); lisse=p.src.getObject('Chanfrein004'); b=f.vue('dessous',(338,287),1.5,'VUE ARRIÈRE (côté appuis)',src=lisse); a=f.coupe(b,'A',(0,0,0),(-1,0,0),(475,287),1.5,R=(0,0,1),U=(0,1,0),label_at=(538,300))
    v.origine(); v.h(-58,58,'B',0); v.w(-65,52,'G',1); v.w(0,52,'G',0); v.h(-50.5,0,'H',0); v.h(0,16,'H',0); v.w(24,42,'D',0) if False else None; v.w(0,24,'D',0,pb=16); v.w(24,42,'D',0,pa=16,pb=16)
    v.dia(0,0,40,(78,-34)); v.rep(0,0,(-44,-14),'B1'); v.rep(45,46,(22,26),'B3'); v.rep(44,-59,(24,8),'B2'); v.rep(-28,42.43,(6,-8),'dégagement Ø12,6\ncentre (-31, 36,9)'); v.rep(56.8,-63.8,(10,-8),'4 × R4'); v.rep(13+2.12,39+2.12,(70,24),'fenêtre : 4 × R3, chanfrein avant 0,3 × 45°') if False else None
    b.h(0,-40,'H',0) if False else None; b.h(-40,40,'H',1); b.h(-38,38,'B',1); b.h(-49.5,49.5,'B',2); b.w(43,48.5,'D',0); b.w(48.5,52,'D',1); b.w(-65,-64,'D',1); b.w(-64,-53,'D',0); b.rep(38.73,-53.73,(-54,50),'4 appuis, coins R2,5')
    a.h(0,14,'B',0,'<> ±0,1'); a.h(0,18,'B',1,'<> ±0,1'); a.h(0,.8,'H',0,'<> ±0,1'); a.rep(13.6,-64.6,(12,-10),'0,8 × 45°'); a.rep(14.9,-22,(16,-10),'R3')
    c=f.coupe(b,'C',(44.01,0,0),(1,0,0),(492,156),1.5,'COUPE C-C, dans l\'axe d\'un trou B2',R=(0,1,0)); c.w(0,6.4,'G',0,'<> ±0,1'); c.h(-63,-55,'H',0,'Ø<>',dec=12); c.h(-61.25,-56.75,'B',0,'Ø<>'); e=f.coupe(b,'E',(45,0,0),(1,0,0),(545,90),1,'COUPE E-E (1:1)',R=(0,1,0)) if False else None
    k1=f.detail(a,'F',(9,0),12,(75,122),3,'DÉTAIL F, filet B1 (3:1)'); k1.w(-6.5,6.5,'D',0,'Ø<>'); k1.h(2.8,18,'B',0,'<> +0/-0,2'); k1.rep(1.8,3,(-20,24),'1,8 mini')
    f.iso((212,115),.7) ; f.iso((335,115),.7,(-1,1,-.8),'VUE 3D, DE DOS',src=lisse)
    f.tableau(345,60,'TROUS',['Rep.','Nb','X','Y','Trou','Logement ou entrée'],[['B1',1,0,0,'M12 × 1,75 – 6H, borgne : SEUL FILETÉ','entrée Ø13 à 45°'],['B2',2,'±44','-59','Ø4,5 débouchant','lamage Ø8, fond à 6,4 ±0,1 du plan des appuis'],['B3',2,'±45','46','Ø3,4 débouchant','lamage Ø6,2, fond à 7,0 ±0,1 du plan des appuis']]) if False else None
    f.tableau(22,60,'TROUS',['Rep.','Nb','X','Y','Trou','Logement ou entrée'],[['B1',1,0,0,'M12 × 1,75 – 6H, borgne : SEUL FILETÉ','entrée Ø13 à 45°'],['B2',2,'±44','-59','Ø4,5 débouchant','lamage Ø8, fond à 6,4 ±0,1 du plan des appuis'],['B3',2,'±45','46','Ø3,4 débouchant','lamage Ø6,2, fond à 7,0 ±0,1 du plan des appuis']])
    f.notes(405,110,178)
