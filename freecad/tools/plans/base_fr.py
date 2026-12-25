"""French texts of the drawings of the Polar Base. '#' = a number, taken in the same order; {0}, {1}... = in another order"""
import re
NB=r'(?<![\w])[-±+]?\s?\d+(?:\.\d+)?(?![\w.]*°?[A-Za-z])|\d+(?:\.\d+)?'
FR={}
def _(en,fr): FR[en]=fr
for l in '''Tripod plate|PLAQUE DE TRÉPIED
Azimuth plate|PLATEAU D'AZIMUT
Cheek east|JOUE EST
Cheek west|JOUE OUEST
Cradle|BERCEAU
Yoke|TRAVERSE
Altitude hub|MOYEU D'ALTITUDE
Altitude hub, with saw cuts|MOYEU D'ALTITUDE, TRAITS DE SCIE
Cross pin|TOURILLON
Azimuth cross nut|ÉCROU D'AZIMUT
Azimuth cross nut, with slit|ÉCROU D'AZIMUT, FENDU
Tripod adapter EQ#-EQ#|ADAPTATEUR DE TRÉPIED EQ5-EQ6
Adapter bush M10 (EQ5)|DOUILLE M10 (EQ5)
Adapter bush M12 (EQ6)|DOUILLE M12 (EQ6)
Saddle plate (Vixen option)|PLAQUE PORTE-PLATINE (OPTION VIXEN)
Dovetail bar (Vixen option)|QUEUE D'ARONDE (OPTION VIXEN)
ALUMINIUM 6061-T6|6061-T6
BRASS H59 (CuZn39Pb3 also good)|laiton H59 ou CuZn39Pb3
STEEL (S235 or better)|acier S235 ou mieux
AS MACHINED, NO COATING|brute, sans revêtement
AS MACHINED|brute d'usinage
TOP VIEW|VUE DE DESSUS
VIEW FROM BELOW|VUE DE DESSOUS
OUTER SIDE|CÔTÉ EXTÉRIEUR
INNER SIDE|CÔTÉ INTÉRIEUR
FOOT FACE, FROM BELOW|FACE DU PIED, DE DESSOUS
EAST SIDE|CÔTÉ EST
WEST SIDE|CÔTÉ OUEST
END VIEW|VUE DU BOUT
SIDE VIEW FROM THE WEST|VUE DE L'OUEST
FROM BELOW|VUE 3D, DE DESSOUS
3D VIEW, NOT TO SCALE|VUE 3D
VIEW FROM BELOW (SIDE OF THE COUNTERBORE)|VUE DE DESSOUS (côté du lamage)
VIEW FROM BELOW (WIDE FACE)|VUE DE DESSOUS (face large)
No.|N°
drill|perçage
depth|profondeur
thread|taraudage
on|sur
at|à
face|face
side|côté
foot|pied
full|plein
both|deux
east|est
fork|fourche
width|largeur
length|longueur
line|droite
through|débouchant
from below|par-dessous
counterbore|lamage
thread length|filet utile
to the next point|jusqu'au point suivant
H7, no coating|H7, sans revêtement
OUTLINE POINTS|POINTS DU CONTOUR
HOLES|TROUS
both sides|des deux côtés
also at both pivots|aussi aux deux pivots
both sides of the tongue|deux côtés de la languette
then straight up|puis tout droit vers le haut
Its centre line:|Sa ligne moyenne :
through, into the pocket|débouchant, dans la poche
through, into the Ø14 bore|débouchant, dans l'alésage Ø14
round every three holes Ø5.5,|autour de trois trous Ø5,5,
SLOTS WITH ROUND ENDS, MIDDLES|LUMIÈRES À BOUTS RONDS, MILIEUX
SLOTS WITH ROUND ENDS, MIDDLES FROM DATUM B|LUMIÈRES À BOUTS RONDS, MILIEUX DEPUIS B
HOLES, FROM THE POST AXIS (DATUM B)|TROUS, DEPUIS L'AXE DU PIVOT (RÉFÉRENCE B)
HOLES, FROM THE AXIS OF THE BORE (DATUM B)|TROUS, DEPUIS L'AXE DE L'ALÉSAGE (RÉFÉRENCE B)
HOLES, FROM THE AXIS OF THE PIVOT BORE (DATUM B)|TROUS, DEPUIS L'AXE DU PIVOT (RÉFÉRENCE B)
HOLES, FROM THE AXIS OF THE PLATE (DATUM B)|TROUS, DEPUIS L'AXE DE LA PLAQUE (RÉFÉRENCE B)
HOLES, FROM THE MIDDLE OF THE PLATE|TROUS, DEPUIS LE MILIEU DE LA PLAQUE
HOLES, FROM THE MIDDLE OF THE BAR|TROUS, DEPUIS LE MILIEU DE LA BARRE
HOLES IN THE TOP FACE, FROM DATUMS A AND M|TROUS DE LA FACE DU DESSUS, DEPUIS A ET M
CROSS HOLES, ALONG X, FROM DATUM A|TROUS TRANSVERSAUX, LE LONG DE X, DEPUIS A
OUTLINE, EAST WALL|CONTOUR DE LA PAROI EST
OUTLINE, WEST WALL|CONTOUR DE LA PAROI OUEST
counterbore in the wide face|lamage dans la face large
<> before the chamfer|<> avant le chanfrein
<> from datum B|<> depuis B
# from datum A|# depuis A
OUTLINE (#:#)|CONTOUR (#:#)
OUTLINE BEFORE RECESSES AND SLIT (#:#)|CONTOUR AVANT LES CHAMBRAGES ET LA FENTE (#:#)
OUTLINE OF THE TOP FACE (#:#)|CONTOUR DE LA FACE DU DESSUS (#:#)
EAST WALL (#:#)|PAROI EST (#:#)
WEST WALL (#:#)|PAROI OUEST (#:#)
slot # × # through, pocket # × #|lumière # × # débouchante, poche # × #
both round at the ends, middle at Y #|bouts ronds, milieu à Y #
# × pocket # wide|# × poche de #
# × pocket # wide,|# × poche de #,
see section B-B, note #|voir coupe B-B, note #
# × #° to the top face  <Ra #>|# × #° avec le dessus  <Ra #>
#°  <Ra #>|#°  <Ra #>
Ø<> × # deep|Ø<> ↧#
arc slot #{+#|#} wide, through, on R#|lumière en arc de #{+#|#}, débouchante, sur R#
centres of the ends at #° and #° from north|centres des bouts à #° et #° depuis le nord
band # wide round it, # ±# deep here,|bande de # autour, ↧# ±# de ce côté,
# ±# deep on the outer side|↧# ±# côté extérieur
# or more full|filet plein # mini
# or more|# ou plus
# from outside|# par l'extérieur
# from inside|# par l'intérieur
# from below|# par-dessous
groove # wide, # deep, open to the top.|rainure de #, ↧#, ouverte en haut.
from Y #, Z #|de Y #, Z #
to Y #, Z #,|à Y #, Z #,
floor # below the top face|fond à # sous le dessus
slot #{+#|#} wide, through|lumière de #{+#|#}, débouchante
Ø# × #°, both ends  [[=A]]|Ø# × #°, aux deux bouts  [[=A]]
[[COAX|Ø#]] one seat to the other  <Ra #>|[[COAX|Ø#]] d'un siège à l'autre  <Ra #>
# × #°, both ends|# × #°, aux deux bouts
#°, both sides|#°, des deux côtés
slot # wide, through|lumière de #, débouchante
end centre on R#|centre du bout sur R#
relief # wide, # deep|dégagement de #, ↧#
countersink Ø# × #°|fraisure Ø# × #°
counterbore Ø# × #|lamage Ø# × #
Ø# × # from above|Ø# × # par-dessus
Ø# × # from below|Ø# × # par-dessous
R#, centre (#, #)|R#, centre (#, #)
The STEP file gives the shape. Threads are plain holes of the tap-drill size there: this sheet gives threads, depths, fits, flat faces and roughness.|La forme vient du modèle et du fichier STEP du même nom. Les trous taraudés y sont lisses, au diamètre de perçage : ce plan donne les taraudages, les profondeurs, les ajustements, la planéité et la rugosité.
The STEP file gives the shape. Threads are plain holes or cylinders there: this sheet gives threads, depths, fits and roughness.|La forme vient du modèle et du fichier STEP du même nom. Les filets y sont des trous ou des cylindres lisses : ce plan donne les filetages, les profondeurs, les ajustements et la rugosité.
Break all edges # to #. Chamfer # × #° on the outline of the large faces, as in the STEP file.|Casser toutes les arêtes de # à #. Chanfrein de # × #° sur le contour des grandes faces, comme dans le modèle.
Break all edges # to #. Chamfer # × #° on the outline of the large faces, as in the STEP file. In the inside corners of the top outline, a chamfer that follows the R6 is good.|Casser toutes les arêtes de # à #. Chanfrein de # × #° sur le contour des grandes faces, comme dans le modèle. Dans les angles rentrants du contour du dessus, un chanfrein qui suit le R6 convient.
Break all edges # to #.|Casser toutes les arêtes de # à #.
Break all edges # to #. Chamfer # × #° on the rim of both faces.|Casser toutes les arêtes de # à #. Chanfrein de # × #° au bord des deux faces.
Break all edges # to #. Chamfer # × #° along the two long edges of the wide face.|Casser toutes les arêtes de # à #. Chanfrein de # × #° le long des deux grandes arêtes de la face large.
Break all edges # to # where no chamfer is drawn. No burrs in the threads.|Casser les arêtes de # à # là où aucun chanfrein n'est dessiné. Filets sans bavure.
All positions are measured from the axis of the post (datum B): X to the east, Y to the north.|Toutes les positions partent de l'axe du pivot (référence B) : X vers l'est, Y vers le nord.
All positions are measured from the axis of the bore (datum B): X to the east, Y to the north.|Toutes les positions partent de l'axe de l'alésage (référence B) : X vers l'est, Y vers le nord.
All positions are measured from the axis of the pivot bore (datum B): Y to the north, Z up.|Toutes les positions partent de l'axe de l'alésage du pivot (référence B) : Y vers le nord, Z vers le haut.
All positions are measured from the axis of the plate (datum B).|Toutes les positions partent de l'axe de la plaque (référence B).
All positions are measured from the middle of the plate. X to the east, Y down the slope, away from the zenith side: the part is symmetrical.|Toutes les positions partent du milieu de la plaque. X vers l'est, Y vers le bas de la pente : la pièce est symétrique.
All positions are measured from the middle of the bar. The counterbores are in the wide face.|Toutes les positions partent du milieu de la barre. Les lamages sont dans la face large.
All positions are measured from the axis of the bore Ø12 H7 in X and from the line of the two cone seats in Y (datum A). X is positive to the right in the top view. The middle of the part is at X #.|Toutes les positions partent de l'axe de l'alésage Ø12 H7 en X et de la ligne des deux sièges coniques en Y (référence A). X est positif vers la droite dans la vue de dessus. Le milieu de la pièce est à X #.
Positions of holes and slots: ± #. Other sizes without a tolerance: ISO #-m.|Positions des trous et des lumières : ±#. Autres cotes sans tolérance : ISO 2768-m.
Top face (datum A): flat #, Ra #. Bottom face: flat #. No coating on the top face, on the post and in the V-way.|Dessus (référence A) : plan à #, Ra #. Dessous : plan à #. Pas de revêtement sur le dessus, sur le pivot ni dans la glissière en V.
# arc slots on R#, middles at #°, #°, #° and #°. Centres of the ends: slot ± #° from the middle, pocket below ± #° from the middle. The ends of the slots are the azimuth stops.|# lumières en arc sur R#, milieux à #°, #°, #° et #°. Centres des bouts : lumière à ±#° du milieu, poche de dessous à ±#° du milieu. Les bouts des lumières sont les butées d'azimut.
V-way: two flat sides at #° to the top face, flat floor, round north end (half cone), open to the south. The sizes # (section A-A) and # (top view) are those before the edge chamfer.|Glissière en V : deux flancs plans à #° du dessus, fond plat, bout nord rond (demi-cône), ouverte au sud. Les cotes # (coupe A-A) et # (vue de dessus) sont celles avant le chanfrein.
The fits marked h6, H7, f7 are tighter than ± #. If the shop cannot hold them: ask before making.|Les ajustements h6, H7 et f7 sont plus serrés que ±#. Si l'atelier ne peut pas les tenir : demander avant de faire la pièce.
Bottom face (datum A): flat #, Ra #. No coating on it, in the bore and on the two sides of the tongue at the groove.|Dessous (référence A) : plan à #, Ra #. Pas de revêtement sur cette face, ni dans l'alésage, ni sur les deux côtés de la languette à la rainure.
Both sides of the tongue at the groove (Ø14 round it) are bearing seats: square to the groove (its floor, datum C, and its sides) within #, Ra #.|Les deux côtés de la languette à la rainure (Ø14 autour) sont des appuis de butée : perpendiculaires à la rainure (son fond, référence C, et ses flancs) à #, Ra #.
The groove is open to the top. Its floor is flat, # ±# above the bottom face. It goes through the tongue only (X # to #).|La rainure est ouverte en haut. Son fond est plat, à # ±# du dessous. Elle ne traverse que la languette (X # à #).
Foot face (datum A) and inner face: flat #. Inner face square to datum A within #. Pivot bore square to the inner face within #.|Face du pied (référence A) et face intérieure : planes à #. Face intérieure perpendiculaire à A à #. Alésage du pivot perpendiculaire à la face intérieure à #.
Pivot bore Ø18 H7 through. Round recess Ø# round it on both sides: # ±# deep outside, # ±# deep inside, floors Ra #. No coating in the bore and on the floors.|Alésage du pivot Ø18 H7 débouchant. Chambrage Ø# autour, des deux côtés : ↧# ±# à l'extérieur, ↧# ±# à l'intérieur, fonds Ra #. Pas de revêtement dans l'alésage ni sur les fonds.
Clamp slit # wide from the bore to the north end. Clamp screw: M4 × # – 6H below the slit, hole # deep, # or more of full thread; Ø# above the slit; flat seat # above the axis of the bore, upright wall beside it at Y #.|Fente de serrage de #, de l'alésage au bout nord. Vis de serrage : M4 × # – 6H sous la fente, perçage ↧#, # ou plus de filet plein ; Ø# au-dessus de la fente ; appui plat à # au-dessus de l'axe de l'alésage, paroi verticale à côté, à Y #.
Arc slot # wide, through, on R# round the bore. Its ends are the altitude stops. A band # wide goes round it on both sides, as deep as the recesses.|Lumière en arc de #, débouchante, sur R# autour de l'alésage. Ses bouts sont les butées d'altitude. Une bande de # l'entoure des deux côtés, aussi profonde que les chambrages.
The recesses run out to the edge of the part: above Z # from Y # to #; above Z # from Y # to #.|Les chambrages vont jusqu'au bord de la pièce : au-dessus de Z # de Y # à # ; au-dessus de Z # de Y # à #.
Slots of the motor seat: all # longer than wide, along Y. Cut them also if you do not buy the motor kit.|Lumières du siège du moteur : toutes plus longues que larges de #, le long de Y. Les faire aussi sans le kit moteur.
Slots of the motor seat: all # longer than wide, along X. Cut them also if you do not buy the motor kit.|Lumières du siège du moteur : toutes plus longues que larges de #, le long de X. Les faire aussi sans le kit moteur.
Relief R# × # deep on both sides round Y #, Z #, and a relief # deep, # wide in the foot face above it.|Dégagement R# ↧# des deux côtés autour de Y #, Z #, et un dégagement ↧#, large de #, dans la face du pied au-dessus.
Datum A: common axis of the two counterbores Ø# (pivot axis). All positions are measured from it and from the middle of the part in X (datum M). Z up, Y as in the top view.|Référence A : axe commun des deux lamages Ø# (axe des pivots). Toutes les positions partent de lui, et du milieu de la pièce en X (référence M). Z vers le haut, Y comme dans la vue de dessus.
Top face (datum B): flat #. No coating in the counterbores and in the Ø14 bore.|Dessus (référence B) : plan à #. Pas de revêtement dans les lamages ni dans l'alésage Ø14.
RA axis of the mount: X #, Y #. The six holes Ø# lie round it at X, Y = (#, #) and (#, #). The three pin holes lie round it on R#.|Axe AD de la monture : X #, Y #. Les six trous Ø# sont autour, à X, Y = (#, #) et (#, #). Les trois trous de goupille sont autour, sur R#.
Inside corners: R6 in the deep channel, but R# in one corner (centre X #, Y #). R3 at the outline of the side walls.|Angles rentrants : R6 dans le canal profond, mais R# dans un angle (centre X #, Y #). R3 au contour des parois.
Pivots, both sides alike: M12 through the wall. Counterbore Ø# from outside, # deep, for the hardened ring.|Pivots, les deux côtés pareils : M12 à travers la paroi. Lamage Ø# par l'extérieur, ↧#, pour la bague trempée.
Arc brake, east side only: M10 through the wall. Counterbore Ø# from outside, # deep, for the shoulder screw.|Frein en arc, côté est seulement : M10 à travers la paroi. Lamage Ø# par l'extérieur, ↧#, pour la vis épaulée.
The floors of these three counterbores are square to datum A within #. The two counterbores Ø# lie on one line within #, the two M12 threads on the same axis.|Les fonds de ces trois lamages sont perpendiculaires à A à #. Les deux lamages Ø# sont alignés à #, les deux filets M12 sur le même axe.
Notes of sheet # apply too.|Les notes de la feuille # valent aussi.
Cone seats in both ends: Ø# × #°, # deep to a flat Ø#, in the middle of the thickness, on one line within #, Ra #.|Sièges coniques aux deux bouts : Ø# × #°, ↧# jusqu'à un fond plat Ø#, au milieu de l'épaisseur, alignés à #, Ra #.
Both large faces are bearing seats round the bore Ø12 H7: square to it within #.|Les deux grandes faces sont des appuis de butée autour de l'alésage Ø12 H7 : perpendiculaires à lui à #.
Only the north slot c has a counterbore. The wall beside it is thin: do not cut the counterbore wider.|Seule la lumière nord c a un lamage. La paroi à côté est mince : ne pas élargir le lamage.
Turned part. Heights are measured from the top face of the flange (datum B).|Pièce tournée. Les hauteurs partent du dessus de la collerette (référence B).
M12 × # – 6g outside from height # to #. Below it Ø12 h6 down to the flange. In the STEP file both are one cylinder Ø12.|M12 × # – 6g à l'extérieur, de la hauteur # à #. En dessous, Ø12 h6 jusqu'à la collerette. Dans le modèle, les deux sont un seul cylindre Ø12.
M6 × # – 6H inside from the top down to height #: # long. Below it a bore Ø#.|M6 × # – 6H à l'intérieur, du haut jusqu'à la hauteur # : # de long. En dessous, perçage Ø#.
All round faces on one axis (datum A) within #. The four drawn chamfers are # × #°.|Toutes les faces rondes sur un seul axe (référence A) à #. Les quatre chanfreins dessinés : # × #°.
Two crossed saw cuts at the top are made later by the builder. If the shop makes them: use the drawing and the file "with saw cuts".|Deux traits de scie en croix sont faits plus tard, à la maison. Si l'atelier les fait : prendre le plan et le fichier « with saw cuts ».
Two crossed saw cuts # wide, # deep from the top. Make them last. Then clean the M6 thread with a tap.|Deux traits de scie en croix, larges de #, ↧# depuis le haut. Les faire en dernier, puis repasser le filet M6 au taraud.
Fit of the pin: Ø14 f7. The round flat Ø12 is the seat of a screw head. It is square to the M6 thread within #.|Ajustement de l'axe : Ø14 f7. Le méplat rond Ø12 est l'appui d'une tête de vis. Il est perpendiculaire au filet M6 à #.
The part may also be made from ground silver steel Ø14 h8. Do not use a drawn bar.|La pièce peut aussi être faite en acier stub rectifié Ø14 h8. Ne pas prendre une barre étirée.
Turned part with cross holes. Heights are measured from the bottom face.|Pièce tournée avec trous transversaux. Les hauteurs partent du dessous.
M6 from below: drill # deep to the full diameter, not deeper (the cross thread is just above it), # full thread or more.|M6 par-dessous : perçage ↧# au plein diamètre, pas plus (le filet transversal est juste au-dessus), # ou plus de filet plein.
Cross thread M6: its axis meets the axis of the part (datum A) within # and is square to it within #.|Filet transversal M6 : son axe coupe l'axe de la pièce (référence A) à # près et lui est perpendiculaire à #.
Cone: #° to the bottom face (#° in all), Ra #.|Cône : #° avec le dessous (#° en tout), Ra #.
A slit and a pinch screw are made later by the builder. If the shop makes them: use the drawing and the file "with slit".|La fente et la vis de pincement sont faites plus tard, à la maison. Si l'atelier les fait : prendre le plan et le fichier « with slit ».
Slit # wide along the cross thread, from the top down to height #. Square to it at height #: M3 in the north half, Ø# in the south half. Flat # deep on the south side, from height # to the top.|Fente de # le long du filet transversal, du haut jusqu'à la hauteur #. Perpendiculaire à elle, à la hauteur # : M3 dans la moitié nord, Ø# dans la moitié sud. Méplat ↧# côté sud, de la hauteur # jusqu'en haut.
Optional part. Measure your tripod head before you order: no drawing of the maker was found.|Pièce en option. Mesurer la tête du trépied avant de commander : aucun plan du fabricant n'a été trouvé.
Optional part. Measure the centre screw of your tripod before you order: thread and pitch are not confirmed.|Pièce en option. Mesurer la vis centrale du trépied avant de commander : filet et pas ne sont pas confirmés.
Optional part. Buy the saddle first and measure it: the pattern of holes # to # comes from shop pages, not from a drawing.|Pièce en option. Acheter d'abord la platine et la mesurer : l'implantation des trous # à # vient de pages de magasins, pas d'un plan.
Optional part. Limit of the Vixen option: # kg of equipment.|Pièce en option. Limite de l'option Vixen : # kg de matériel.
Both faces flat within #.|Les deux faces planes à #.
Peg slot at #°: # wide, through, round inner end centred on R#, open to the rim. From below on the same axis a relief # wide, # deep.|Lumière du plot à #° : large de #, débouchante, bout intérieur rond centré sur R#, ouverte au bord. Par-dessous, sur le même axe, un dégagement large de #, ↧#.
Turned part, thread M10 right through. The STEP file has a plain hole Ø# there.|Pièce tournée, filet M10 sur toute la longueur. Le modèle a un trou lisse Ø#.
Turned part, thread M12 right through. The STEP file has a plain hole Ø# there.|Pièce tournée, filet M12 sur toute la longueur. Le modèle a un trou lisse Ø#.
Two countersunk holes for screws M3, #°.|Deux trous fraisés pour des vis M3, #°.
Bare steel rusts: oil it, or have it blackened. No thick coating in the thread.|L'acier nu rouille : l'huiler, ou le faire brunir. Pas de revêtement épais dans le filet.
The rim Ø64 sits between three pins with # of play: # / #.|Le tour Ø64 se place entre trois goupilles avec # de jeu : # / #.
Hole # is used only with the flange of the Power kit.|Le trou # ne sert qu'avec la bride du kit Alimentation.
Flanks #°. Narrow face (top): flat #.|Flancs à #°. Face étroite (dessus) : plane à #.'''.split('\n'):
    a,b=l.split('|',1) if l.count('|')==1 else (None,None)
    if a is None:       # texts with | inside a tolerance frame: cut in the middle
        p=l.split('|'); a,b='|'.join(p[:len(p)//2]),'|'.join(p[len(p)//2:])
    FR[a]=b
N=re.compile(r'(?<![A-Za-zØ\d.])[-±]?\d+(?:\.\d+)?|(?<=[ØR])\d+(?:\.\d+)?')
def virgule(t): return re.sub(r'(?<!v\d)(?<=\d)\.(?=\d)',',',t)      # but v2.0 is a name
def tol(t): return re.sub(r'\{([^|}]*)\|([^}]*)\}',r' \1/\2',t)
manque=set()
def fr(t):
    """French text of an English one; the numbers are carried over"""
    if t in FR: return tol(virgule(FR[t]))
    if not re.search(r'[A-Za-z]{2,}',re.sub(r'\[\[[^\]]*\]\]|<Ra[^>]*>|UNC|6[Hg]','',t)): return tol(virgule(t))
    m=re.match(r'^SECTION (\w)-(\w)(.*)$',t)
    if m: return f'COUPE {m[1]}-{m[2]}'+m[3].replace('PIVOTS','pivots').replace(', EAST OF HOLE 5',", à l'est du trou 5")
    for a,b in PAT:
        q=a.fullmatch(t)
        if q:
            v=iter(q.groups()); return tol(virgule(re.sub('#',lambda _:next(v),b)))
    if re.search(r', (\d+) or more$',t): return tol(virgule(re.sub(r', (\d+) or more$',r', \1 ou plus',t)))
    if re.search(r' – 6[Hg], ',t): return tol(virgule(t.replace(', through',', débouchant').replace(', from below',', par-dessous').replace(', both sides',', des deux côtés')))
    manque.add(t); return tol(virgule(t))
PAT=[(re.compile(re.escape(a).replace(r'\#',r'([-±]?\s?\d+(?:\.\d+)?)')),b) for a,b in FR.items() if '#' in a]
if __name__=='__main__':
    import json
    J=json.load(open('v24.json')); vu={}
    for k,d in J.items():
        for s in d['sheets']:
            L=[s[a] for a in ('name','material','finish')]
            for v in s['views']: L+=[v['label']]+[r for o in v['ops'] if o['op']=='note' for r in o['rows']]+[o['text'] for o in v['ops'] if o.get('text')]
            for o in s['ops']: L+=o['L'] if o['op']=='notes' else [o['title'],*o['head'],*[c for r in o['rows'] for c in r]] if o['op']=='table' else [o['name']] if o['op']=='contour' else []
            for t in L: vu[t]=fr(t)
    print(len(vu),'textes,',len(manque),'sans traduction'); [print('  ??',t) for t in sorted(manque)]
    import sys
    if 'tout' in sys.argv: [print(a,'\n     ->',b) for a,b in vu.items() if re.search('[A-Za-z]{3}',a)]
