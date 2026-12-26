// The words of the film, scene by scene. A sentence is what the subtitle shows; speak.js turns it into what the voice reads.
// {t, v}: subtitle and voice, when they must differ. vis: what the picture shows. Every figure is calculated, none is measured
export const SCRIPT = [
  // ------------------------------------------------------------------ 0. Objet de la revue
  { id: 'objet', ch: 0, title: 'Polar Base Light : revue de conception', say: [
    'Voici la Polar Base Light, la base de mise en station de la monture HEMY version 2.',
    'Cette vidéo s’adresse à la personne qui doit vérifier cette conception, et dire si l’on peut en fabriquer un exemplaire.',
    'Un point d’abord : cette base est dessinée et calculée, mais personne ne l’a construite. Les chiffres qui suivent sont des calculs, pas des mesures.'],
    vis: 'La base seule tourne lentement. Puis la liste des dix chapitres.' },
  { id: 'fonction', ch: 0, title: 'À quoi sert cette base', say: [
    'Une monture équatoriale suit les étoiles en tournant autour d’un axe parallèle à celui de la Terre. Cet axe doit pointer vers le pôle céleste.',
    'C’est le rôle de la base, entre le trépied et la monture. Elle règle l’inclinaison de cet axe, appelée altitude, et sa direction autour de la verticale, appelée azimut.',
    'On la règle au début de la nuit : c’est la mise en station. Ensuite, elle ne doit plus bouger, alors que le télescope tourne au-dessus d’elle pendant des heures.',
    'Il faut donc un réglage fin, et en même temps un support rigide. Ces deux exigences s’opposent, et toute la conception vient de là.'],
    vis: 'Monture, télescope et trépied. Axe polaire en rouge, prolongé vers le pôle. La base bouge en altitude puis en azimut, puis reste fixe pendant que la monture tourne.' },
  // ------------------------------------------------------------------ 1. Cahier des charges
  { id: 'exigences', ch: 1, title: 'Ce qui était demandé, ce qui est obtenu', say: [
    'Les objectifs ont été écrits avant le dessin. Quatre sont tenus : la masse, 1,05 kg ; la hauteur, 71 mm jusqu’à la bride, la face de fixation de la monture ; le nombre de pièces ; et la plage de latitude.',
    'Quatre autres ne le sont pas : la raideur, la finesse de l’azimut, l’effort à la molette, trop fort de 12 %, et le prix sans offre spéciale.',
    'C’est à vous de dire si ces quatre écarts sont acceptables.'],
    vis: 'Tableau : exigence, objectif, obtenu, tenu ou non.' },
  { id: 'fabrication', ch: 1, title: 'Une contrainte forte : aucun ajustement', say: [
    'Les pièces suivent les règles d’une offre d’usinage à bas prix : aluminium 6061, poches sur une seule face, et tolérances générales de 0,2 à 0,3 mm. Donc aucun ajustement précis.',
    'Or 0,2 mm de jeu, dans deux pivots écartés de 70 mm, donnerait déjà 10 minutes d’arc de basculement, soit un sixième de degré.',
    'D’où la règle : on supprime les jeux avec des cônes, des ressorts et une bague imprimée, jamais avec un ajustement. Une seule exception : l’azimut, dont le filet garde du jeu.'],
    vis: 'Schéma de deux pivots écartés de 70 mm avec un jeu de 0,2 mm, qui basculent ; puis les trois moyens de rattraper le jeu.' },
  { id: 'charges', ch: 1, title: 'Ce que la base doit porter', say: [
    'La base porte la monture, 4,5 kg, et le télescope, dont le centre de gravité est à 20 cm de sa fixation : 10,7 kg au plus à 48° de latitude, un peu moins plus au sud.',
    'Il n’y a pas de contrepoids. Quand le télescope passe sur le côté, tout son poids est en porte-à-faux.',
    'On ajoute une rafale de vent, comptée comme un couple de 7 N·m dans toutes les directions. C’est à peu près un vent de 55 à 65 km/h sur une lunette ordinaire.',
    'Enfin, un accident : quelqu’un s’appuie sur le bout du tube, avec 200 N. Cela fait 150 N·m de plus.'],
    vis: 'Monture et télescope sur le côté, vus de face. Masses, distances, flèches de poids, couple de rafale, poussée de 200 N.' },
  // ------------------------------------------------------------------ 2. Architecture
  { id: 'ensemble', ch: 2, title: 'Cinq ensembles et une molette', say: [
    'En bas, la plaque de trépied. Elle ne bouge pas.',
    'Au-dessus, le plateau d’azimut et ses deux joues. Vissés ensemble, ils tournent autour de l’axe vertical.',
    'Entre les joues, le plateau basculant. C’est lui qui reçoit la monture, et qui s’incline.',
    'À l’arrière, l’étrier, qui pivote entre les joues, et une tige filetée M6, accrochée au plateau basculant par une petite barre. La molette fait monter ou descendre cette tige.'],
    vis: 'La base en couleurs par ensemble rigide. Chaque ensemble apparaît ou s’allume quand on le nomme.' },
  { id: 'eclate', ch: 2, title: 'Les pièces', say: [
    'Sept pièces usinées en aluminium, six pièces imprimées. Le reste se trouve dans le commerce : visserie, rondelles Belleville, trois butées à aiguilles et un embout à rotule.',
    'Aucune pièce imprimée ne porte le poids du télescope. Ce sont la molette, le bouton, le clip, l’entretoise, une petite bague sous l’embout à rotule, et la bague de centrage, qui reçoit la poussée de la vis d’azimut.'],
    vis: 'Vue éclatée animée, repères des pièces.' },
  { id: 'chemin', ch: 2, title: 'Le chemin des efforts', say: [
    'Suivons le poids. Il entre par les six vis de la bride, dans le plateau basculant.',
    'Là, il se partage, selon la position du télescope. Une partie passe par les deux pointes du pivot. L’autre passe par la barre, la tige filetée et l’étrier.',
    'Les deux se rejoignent dans les joues, puis descendent dans le plateau d’azimut, la plaque, et le trépied.',
    'Retenez deux endroits : la tige M6, seule à tenir l’altitude, et le pied des joues, par où tout passe.'],
    vis: 'Coupe de la base en gris, les pièces traversées par l’effort s’allument une à une, avec des flèches.' },
  // ------------------------------------------------------------------ 3. Cinématique
  { id: 'schema', ch: 3, title: 'Altitude : un triangle dont un côté change', say: [
    'En altitude, le mécanisme est un triangle. Deux côtés sont fixes : 82,6 mm et 80 mm. Le troisième est la tige filetée, dont la molette change la longueur utile.',
    'Trois pivots et une vis : dans le plan, il reste un seul mouvement, celui de la molette. Quand elle est arrêtée, le triangle est figé.',
    'Dans l’espace, il reste 4 degrés d’hyperstatisme. Trois disparaissent au montage, quand on règle les pointes. Le dernier est l’équerrage de la tige : un trou de 7 mm autour d’une tige de 6 mm l’absorbe.'],
    vis: 'Coupe de côté pâle, avec le schéma cinématique normalisé par-dessus : P, B, A, longueurs. Puis bilan de mobilité.' },
  { id: 'altitude', ch: 3, title: 'Altitude : la tige monte ou descend, sans tourner', say: [
    'Voici le mouvement, en coupe. La molette fait tourner deux écrous. La tige ne tourne pas : elle monte ou descend de 1 mm par tour.',
    'L’étrier pivote pour suivre la tige : il s’incline de 20° d’un bout à l’autre de la plage. Sans ce pivot, la tige plierait.',
    'À 48° de latitude, un tour de molette vaut 46 minutes d’arc. La molette a 46 dents : une dent, une minute d’arc.'],
    vis: 'Coupe par le plan de la tige, animée de 35 à 51 degrés et retour. Compteur de latitude et de tours.' },
  { id: 'loi', ch: 3, title: 'Altitude : la sensibilité et la marge avant le point mort', say: [
    'La sensibilité change avec la latitude. À 20°, un tour vaut 54 minutes d’arc ; à 65°, il en vaut 44. Sur quelques degrés, elle est pratiquement constante.',
    'L’angle entre la tige et son bras de levier reste entre 53 et 77°. Le mécanisme est loin de tout point mort.'],
    vis: 'Courbe minutes d’arc par tour selon la latitude, avec un point mobile ; à côté le triangle qui se déforme, angle affiché.' },
  { id: 'tiges', ch: 3, title: 'Trois longueurs de tige, et une butée à chaque bout', say: [
    'Pour aller de 20 à 65°, il faut 56 mm de course. Mais l’étrier est très bas : une tige unique, assez longue pour toute la plage, descendrait plus bas que le dessus du trépied.',
    'Il y a donc trois longueurs de tige, une par tranche de 15° environ. C’est le prix d’une base basse : pour en changer, il faut descendre télescope et monture.',
    'En bas de la plage, l’écrou au bout de la tige touche l’étrier. En haut, c’est une entretoise imprimée, ou l’écrou de la barre. Avec la bonne tige et son entretoise, on ne sort pas de la plage.'],
    vis: 'Trois coupes côte à côte ou barres des plages par tige. Cercles rouges aux contacts des butées.' },
  { id: 'azimut', ch: 3, title: 'Azimut : une vis pousse la joue autour du centre', say: [
    'En azimut, vu de dessus, c’est encore un triangle. Une vis M6, tenue dans la joue, tire ou pousse un embout à rotule, fixé à la plaque de trépied.',
    'Le bras mesure 40 mm. Un tour de bouton fait donc tourner la base de 86 minutes d’arc. C’est moins fin que l’objectif de 60.',
    'La course est de 6° de chaque côté. Au-delà, l’une des trois vis qui pressent le plateau touche le bout de sa lumière, métal contre métal.'],
    vis: 'Coupe horizontale vue de dessus, animée de -6 à +6 degrés. Triangle et bras de 40 mm. Butée en rouge.' },
  { id: 'travers', ch: 3, title: 'Azimut : la vis se met un peu de travers', say: [
    'Un point à connaître : ce triangle a une articulation de moins que celui de l’altitude. La vis traverse la joue dans un simple trou.',
    'Quand la base tourne, la vis penche dans ce trou, jusqu’à 1,5° en fin de course vers l’est. Le jeu et deux rondelles Belleville le permettent, mais de justesse : les aiguilles portent sur un bord, la vis plie, et le bouton peut durcir.',
    'Au même endroit, il ne reste que 2,8 mm de filet dans la rotule. C’est assez pour l’effort de réglage, mais mieux vaut travailler près du milieu.'],
    vis: 'Gros plan de la vis d’azimut dans la joue, angle exagéré et dit comme tel ; longueur de filet en prise selon l’angle.' },
  // ------------------------------------------------------------------ 4. Jeux et liaisons
  { id: 'cones', ch: 4, title: 'Trois articulations, sur six pointes', say: [
    'Chaque articulation d’altitude est faite de deux vis pointeau, serrées dans des cônes. Une pointe appuyée n’a pas de jeu, même si l’entraxe est faux de 0,2 mm.',
    'Au pivot, on serre à 1,5 N·m. Chaque pointe appuie alors avec environ 1 000 N. Un contre-écrou mince la bloque.',
    'La joue sert de ressort : elle s’écarte de 0,05 à 0,2 mm. Un tassement d’un centième fait donc perdre 5 à 20 % du serrage, selon le modèle.',
    'En contrepartie, les pointes écartent les joues en permanence. Leur pied est déjà près de s’ouvrir, avec un facteur 3 avant de basculer. Les six vis au pied des joues sont donc les plus importantes de la base.'],
    vis: 'Coupe par l’axe du pivot : deux pointes, cônes, joues, contre-écrous, vis de pied. Flèches de 1 000 N, joue qui s’écarte (exagéré).' },
  { id: 'molette', ch: 4, title: 'La molette : deux écrous et quatre rondelles Belleville', say: [
    'La tige tire ou pousse, selon la position du télescope. Il faut donc supprimer le jeu dans les deux sens.',
    'La molette porte deux écrous M6 ordinaires. Des rondelles Belleville repoussent l’écrou supérieur vers le bas, et il entraîne la tige avec lui.',
    'La tige appuie à son tour sur l’écrou inférieur, et celui-ci sur la butée à aiguilles. Un seul empilage de rondelles reprend ainsi le jeu du filet et celui de la butée.',
    'On règle ces ressorts en comptant les pans de l’écrou, après le premier contact : 3 pans donnent 386 N, 4 pans donnent 503 N.'],
    vis: 'Coupe agrandie de la fenêtre de l’étrier. Les flèches de force s’enchaînent : ressorts, écrou 2, tige, écrou 1, butée.' },
  { id: 'frein', ch: 4, title: 'Pas de vis de blocage : le filet tient seul', say: [
    'Il n’y a pas de vis de blocage. En serrer une pourrait faire bouger la visée que l’on vient de régler.',
    'C’est le filet qui tient. Son angle d’hélice n’est que de 3,4°. L’angle de frottement est supposé d’au moins 5,3°, avec une graisse ordinaire. À l’arrêt, la charge ne fait donc pas tourner la molette.',
    'Les ressorts suppriment aussi le jeu qui permettrait un desserrage par vibration. Cette tenue reste à vérifier par un essai.'],
    vis: 'Filet déroulé : plan incliné à 3,4 degrés, cône de frottement à 5,3 degrés. Bloc qui ne glisse pas.' },
  { id: 'glissement', ch: 4, title: 'L’azimut glisse sur une toile, pressée par des ressorts', say: [
    'Le plateau d’azimut glisse sur une toile de verre enduite de PTFE, épaisse de 0,12 mm. Trois vis à rondelles Belleville le pressent, avec 800 N chacune.',
    'La toile frotte à deux endroits : sous le plateau, et sous la grande rondelle de chaque vis, qui ne tourne pas avec lui.',
    'C’est ce frottement qui tient la visée en azimut. Les pointes du pivot bombent un peu le plateau : en réalité, il appuie surtout sous ses deux joues.'],
    vis: 'Coupe verticale par une vis de maintien. Toile surlignée sous le plateau et sous la rondelle. Flèches de 800 N.' },
  { id: 'visazimut', ch: 4, title: 'La vis d’azimut : un compromis assumé', say: [
    'La joue est prise entre deux butées à aiguilles. Avec de simples rondelles, le bouton serait environ 4 fois plus dur.',
    'Quand le bouton change de sens, la base ne suit pas tout de suite. Le filet M6 a du jeu : 1 à 14 minutes d’arc. La bille de la rotule en ajoute 0 à 3. Et la vis fléchit : 3 à 8.',
    'L’embout pouvait aussi rouler autour de la vis, et perdre 5 minutes d’arc de plus. Une bague imprimée, posée sous lui, l’en empêche : il en reste une au plus.',
    'Au total, on attend environ 16 minutes d’arc, et 31 au pire. Il faut donc revenir d’un demi-tour, puis toujours finir dans le même sens. Cet embout du commerce évite d’usiner deux pièces : c’est un compromis.'],
    vis: 'Coupe horizontale agrandie de la vis d’azimut. Jeu du filet montré en exagérant. Flèche « toujours finir dans ce sens ».' },
  // ------------------------------------------------------------------ 5. Efforts
  { id: 'equilibre', ch: 5, title: 'L’équilibre, à 48° de latitude', say: [
    'Prenons 48° de latitude, et le télescope de 10,7 kg. Avec la monture, la base porte 15,2 kg, soit 149 N.',
    'Quand le télescope est en haut, le centre de gravité passe derrière le pivot, du côté de la tige. Elle est poussée, avec 204 N.',
    'Quand le télescope est sur le côté, ce centre passe devant, du côté du pôle. La tige est tirée, avec 98 N.',
    'L’effort change donc de sens pendant la nuit. C’est la raison d’être des ressorts.'],
    vis: 'Vue de côté : centre de gravité, poids, pivot, bras de levier, force dans la tige. Calcul du moment affiché.' },
  { id: 'courbe', ch: 5, title: 'L’effort dans la tige pendant que la monture tourne', say: [
    'Voici cet effort quand l’axe de la monture tourne. Sans vent, il va de 176 N en traction à 204 N en compression.',
    'À 48°, avec la rafale, la traction monte à 271 N. Les ressorts en donnent 386 : la marge est de 1,4. Un peu plus au sud, elle descend à 1,3, et un seul pan oublié au réglage la supprime.',
    'Si les ressorts étaient dépassés, la molette décollerait de 0,7 mm au plus, puis reviendrait. Rien ne se détacherait.',
    'En service, la tige travaille à environ 150 MPa, flexion comprise. C’est une estimation à la main. Sa limite est de 640.'],
    vis: 'La monture tourne, à côté la courbe force / angle se trace. Bande de rafale. Ligne des ressorts à -386 N.' },
  { id: 'pointes', ch: 5, title: 'L’effort sur les pointes du pivot', say: [
    'Avec le télescope sur le côté, le porte-à-faux donne 30 N·m. Les deux pointes du pivot, écartées de 70 mm, reprennent ce couple.',
    'L’une est poussée vers le bas avec 549 N, l’autre vers le haut avec 308. Avec la rafale, la plus chargée atteint 718 N.',
    'Un cône à 45° repousse la vis d’autant. C’est moins que les 1 000 N de serrage, mais de peu : il faut un outil dynamométrique, et des pointes graissées.'],
    vis: 'Vue de face des deux joues et du plateau basculant : moment de 30 N·m, forces sur les pointes.' },
  { id: 'vent', ch: 5, title: 'Le vent, en azimut', say: [
    'En azimut, la rafale pousse le plateau avec un couple de 7 N·m. Tant que la vis n’a pas repris son jeu, seul le frottement s’y oppose.',
    'Le calcul donne 9 à 18 N·m, pour un coefficient de frottement de 0,06 à 0,12. Mais ce coefficient est supposé : personne ne l’a mesuré.',
    'Il faudra donc le mesurer, en tirant au peson sur un levier, à 0,5 m du centre. On attend 18 à 37 N. À 14 N, il ne reste aucune marge sur la rafale.'],
    vis: 'Vue de dessus : couple de rafale, deux surfaces frottantes, jauge 7 / 9 à 18. Puis le peson à 0,5 m.' },
  { id: 'moteurs', ch: 5, title: 'Deux moteurs, en option', say: [
    'Deux moteurs sont prévus, en option, jusqu’à 50° de latitude, sans changer de pièce usinée. Ils n’ont pas de fin de course : on ne les monte qu’après les essais à la main.',
    'Au pire, chaque moteur n’a que 10 % de couple en réserve. Avec un frottement normal, il a environ 1,5 fois le couple nécessaire en altitude, et jusqu’à 2,5 fois en azimut.'],
    vis: 'La base avec son kit moteur, pignon et courroie en mouvement.' },
  // ------------------------------------------------------------------ 6. Déformations et contraintes
  { id: 'modele', ch: 6, title: 'Le calcul par éléments finis', say: [
    'Les déformations sont calculées par éléments finis, à 48°, avec les pièces en aluminium, les pointes et la tige.',
    'On suppose le trépied rigide, et les pièces soudées là où elles se touchent : c’est favorable. La monture, elle, n’appuie qu’autour de ses six vis : c’est défavorable.',
    'On applique 70 N·m à la bride, soit environ deux fois le plus grand moment de service, rafale comprise.'],
    vis: 'Le modèle : pièces, points fixes en bas, couple de 70 N·m en haut. Hypothèses en liste.' },
  { id: 'defalt', ch: 6, title: 'Déformation en altitude', say: [
    'Premier cas : le moment agit en altitude. Le mouvement est grossi 250 fois. Pour 1 N·m, la bride tourne de 4,5 secondes d’arc.',
    'Le filet, les aiguilles et l’appui réel des cônes manquent dans ce modèle. En les estimant à la main, on arrive à environ 5 secondes d’arc, soit 40 000 N·m/rad. L’objectif était de 50 000 : il n’est pas tenu.'],
    vis: 'Déformée animée du cas altitude, couleurs de déplacement, échelle.' },
  { id: 'deflat', ch: 6, title: 'Déformation sur le côté', say: [
    'Deuxième cas : le moment agit sur le côté, comme le fait le télescope en porte-à-faux.',
    'Cette fois, tout passe par les deux pointes du pivot. Pour 1 N·m, la bride tourne d’un peu plus de 5 secondes d’arc, sans compter la souplesse des cônes. Là non plus, l’objectif n’est pas tenu.',
    'Si la monture appuyait sur toute la face, et pas seulement autour des vis, ce serait jusqu’à 2,7 fois plus raide. D’où l’intérêt de bien dresser cette face, et de contrôler celle de la monture.'],
    vis: 'Déformée animée du cas latéral. Comparaison 40 700 contre 110 000 N·m/rad.' },
  { id: 'repartition', ch: 6, title: 'Quelle pièce est la plus souple', say: [
    'D’où vient cette souplesse ? En altitude, du plateau basculant surtout : 43 %. La tige ne compte que pour 9 %. Sur le côté, le plateau fait 63 %, et le contact avec la bride 18 %.',
    'Une tige plus grosse n’apporterait donc presque rien. Il faudrait un meilleur contact de la bride, ou un plateau plus épais. Mais 14 mm est le maximum de l’offre d’usinage pour une pièce filetée.'],
    vis: 'Barres horizontales : part de chaque pièce, pour les deux cas ; la pièce s’allume dans la vue 3D.' },
  { id: 'pole', ch: 6, title: 'Ce que cela change pour la nuit', say: [
    'Pendant la nuit, le poids du télescope passe d’un côté à l’autre. La base plie, et l’axe polaire suit.',
    'Avec 10,7 kg, à 48°, l’axe se déplace de 1 à 2 minutes d’arc de chaque côté, selon l’appui réel de la bride. C’est lent, et l’autoguidage le corrige.',
    'La base n’est sans doute pas le maillon le plus souple. Pour 1 N·m, elle tourne de 5 à 6 secondes d’arc. Un réducteur de même taille, d’après le catalogue d’une autre marque, tourne de 13 à 21.',
    'En pratique, on fait la mise en station avec le télescope près de la position où il va travailler.'],
    vis: 'L’axe de la monture tourne de -90 à 90 degrés, la base se déforme en direct (mélange des cas), la trace de l’axe polaire se dessine sur une cible en minutes d’arc.' },
  { id: 'contraintes', ch: 6, title: 'Les contraintes', say: [
    'Pour ces 70 N·m, l’aluminium monte à 143 MPa au plus, au bord du trou du pivot, là où le modèle simplifie la pointe. Ailleurs, le plateau reste sous 60 environ. Sa limite élastique est d’au moins 240.',
    'Avec le vrai télescope, à 48°, le calcul donne 58 MPa sans vent, et environ 71 avec la rafale. Il reste un facteur 3 à 4, sans compter le serrage des pointes, absent de ce calcul.',
    'Ces pièces sont dimensionnées en raideur, et non en résistance.'],
    vis: 'Contraintes de von Mises en couleurs, point maximal désigné, barre 58 / 71 / 143 / 240 à 276.' },
  { id: 'accident', ch: 6, title: 'L’accident : 200 N au bout du tube', say: [
    'Reste l’accident : 150 N·m, ajoutés au poids du télescope.',
    'La tige prend 2 600 N au plus. Si le choc vient de côté, elle plie aussi : on estime jusqu’à 350 MPa, pour une limite de 640. Elle garde un facteur 2 avant de flamber.',
    'Ce n’est pas elle qui cède. L’aluminium du plateau basculant et de l’étrier dépasse par endroits sa limite élastique, et les cônes sont marqués.',
    'La géométrie devrait retenir les pièces, avec peu de marge au pied des joues. Il faut ensuite démonter la base et tout contrôler. Ce cas est estimé, et non simulé.'],
    vis: 'Télescope poussé. Trois barres : tige 350/640, plateau 340/276, étrier 354/276. Zones marquées en rouge.' },
  // ------------------------------------------------------------------ 7. Fabrication et montage
  { id: 'pieces', ch: 7, title: 'Sept pièces, à tolérances larges', say: [
    'Voici les sept pièces usinées. La plus grande mesure 98 mm. La tolérance générale est large, 0,2 à 0,3 mm en plus ou en moins. À prix réduit, l’usineur ne lit pas les plans : c’est donc à nous de contrôler les trous et la planéité.',
    'Le plateau basculant est une simple plaque de 14 mm : c’est le maximum de l’offre d’usinage pour une pièce filetée. Il coûte environ 22 € hors taxes.',
    'Au prix normal, le site de l’usineur affiche 166 € hors taxes pour ces pièces. La base complète revient à environ 340 €, avec le port, les taxes et la visserie.'],
    vis: 'Les pièces usinées, une par une, avec leurs cotes hors tout.' },
  { id: 'reception', ch: 7, title: 'À la réception des pièces', say: [
    'On visse une vis à la main dans chaque trou taraudé. On pose les plateaux sur une plaque de verre : une cale de 0,1 mm ne doit pas passer dessous.',
    'Puis on dresse trois faces au papier abrasif : deux sur le verre, la troisième avec une petite cale plane. C’est le moyen le moins cher d’obtenir une base raide.'],
    vis: 'Les trois faces à dresser, surlignées sur les pièces.' },
  { id: 'montage1', ch: 7, title: 'Montage : l’azimut', say: [
    'On commence par les joues : six vis serrées à 8 N·m, avec du frein-filet. Une fois la base fermée, on ne verra plus ces vis.',
    'Puis viennent la vis d’azimut, la plaque, la bague, la toile, et les trois vis à ressorts, serrées de 0,4 tour après le premier contact. C’est là que l’on mesure le frottement. Ensuite seulement, on fixe la rotule, avec sa petite bague.'],
    vis: 'Assemblage animé des étapes 1 à 5, couples affichés.' },
  { id: 'montage2', ch: 7, title: 'Montage : l’altitude', say: [
    'L’étrier se pose entre les joues, sur ses deux pointes. La tige se visse dans la barre jusqu’à affleurer le dessus, puis un écrou la bloque, à 6 N·m.',
    'La butée, la molette, les écrous et les ressorts se glissent dans la fenêtre de l’étrier, et la tige les traverse. On règle les ressorts, puis on pose le clip, qui lie l’écrou supérieur à la molette.'],
    vis: 'Assemblage animé des étapes 6 à 9.' },
  { id: 'montage3', ch: 7, title: 'Montage : la monture', say: [
    'Le plateau basculant se visse d’abord sous la monture, à l’établi : six vis M5, serrées à 5,5 N·m. Ensuite seulement, on ferme la base.',
    'Serrer les pointes du pivot écarte les joues, et détend les pointes de l’étrier. On resserre donc celles-ci en dernier, à 0,7 N·m, avant de tracer les repères de peinture.',
    'Sur le trépied, il faut être deux : tant que la vis centrale n’est pas serrée, la monture et sa base peuvent basculer vers le pôle.'],
    vis: 'Étapes 10 et 11, puis pose sur le trépied, avec le centre de gravité qui dépasse.' },
  // ------------------------------------------------------------------ 8. Risques et essais
  { id: 'defaillances', ch: 8, title: 'Et si une pièce se desserre ?', say: [
    'Si une seule pointe se desserre, le télescope ne tombe pas. Le plateau basculant n’a que 0,5 mm de jeu entre les joues, et la pointe ne quitte son cône qu’après deux tours.',
    'Les vis au pied des joues ne peuvent pas tomber, mais on ne les voit plus. On les contrôle avec une cale de 0,05 mm : elle ne doit pas passer sous les joues, du côté intérieur.',
    'Le point le plus sérieux est la tige : rien ne la double. Si son écrou se desserre, elle peut tourner avec la molette et sortir peu à peu de la barre, sans que rien ne paraisse anormal.',
    'Son bout doit donc rester à fleur de la barre : à vérifier après la première nuit, à chaque saison, et avant de changer de latitude. Un écrou-frein au-dessus de la barre supprimerait ce risque. Il est proposé, mais pas encore dessiné.'],
    vis: 'Coupe : pointe qui recule ; pied de joue et cale ; tige qui se dévisse de la barre, 11 mm de filet.' },
  { id: 'bascule', ch: 8, title: 'Le premier danger : le trépied qui bascule', say: [
    'Le premier danger n’est pas la rupture, c’est la chute. Avec 10,7 kg, un trépied carbone de taille moyenne bascule pour 20 N, à 25 cm au-dessus de sa tête. Un vent de 40 à 50 km/h pousse déjà avec 13 à 20 N.',
    'Il faut mettre un pied à l’opposé du pôle. Dans l’autre sens, 9 N suffisent.',
    'Avec un trépied en acier, plus large et plus lourd, il faut 34 N. Notre critère : si un pied s’allège avant 30 N au peson, on change de trépied, ou on le leste.'],
    vis: 'Vue de dessus : triangle des pieds, centre de gravité, bras de levier. Trois tableaux de poussée.' },
  { id: 'faibles', ch: 8, title: 'Les points faibles, dits clairement', say: [
    'Voici ce qui reste discutable. Le frottement en azimut est supposé, et la vis d’azimut a du jeu. La raideur est 20 à 40 % sous l’objectif, selon la latitude, et une partie de ce chiffre est estimée à la main.',
    'Les rondelles Belleville de la molette sont guidées par le filet de la tige. En atelier, on préfère un guide lisse : il faudra surveiller l’apparition d’un point dur.',
    'Enfin, avec la rosée, l’aluminium se corrode au contact de l’acier : il faut des vis zinguées, sauf les vis pointeau, et une base gardée au sec.'],
    vis: 'Liste numérotée, avec pour chaque point ce qui le rend acceptable ou l’essai qui tranche.' },
  { id: 'relectures', ch: 8, title: 'Ce que les relectures ont déjà trouvé', say: [
    'Quatre relectures, faites par des agents d’intelligence artificielle, avaient trouvé quatre défauts qui empêchaient le montage. Ils sont corrigés.',
    'Pour cette vidéo, tout a été recalculé à part. Trois défauts de plus sont apparus : un frottement oublié sous les grandes rondelles, une molette qui touchait presque l’étrier, et des pointes qui se détendaient au montage. Ils sont corrigés aussi.',
    'Le propriétaire du projet a ensuite vu un huitième défaut : l’embout de la vis d’azimut pouvait rouler. Mais personne d’extérieur n’a encore relu cette base. C’est pourquoi votre avis compte.'],
    vis: 'Tableau avant / après des sept défauts.' },
  { id: 'essais', ch: 8, title: 'Les essais, dans l’ordre', say: [
    'On fait ces essais dans l’ordre, et on s’arrête au premier qui échoue. D’abord la planéité, le frottement en azimut, et la course entière des deux axes, sans point dur.',
    'Puis la charge : 1,5 fois le poids réel au-dessus de la base, puis 45 N·m en porte-à-faux, sur chacun des quatre côtés. Pour cet essai, la base est vissée sur un établi, jamais sur son trépied. Et personne dessous.',
    'Enfin la raideur, au comparateur, et le basculement du trépied, avec le vrai télescope tenu à la main. Après un transport en voiture, on contrôle de nouveau les serrages et le frottement.'],
    vis: 'Liste d’essais avec critère chiffré, qui se coche.' },
  // ------------------------------------------------------------------ 9. Décision
  { id: 'synthese', ch: 9, title: 'Synthèse', say: [
    'En résumé : en service, l’aluminium et la tige restent loin de leur limite. La vis d’azimut s’en approche seulement en bout de course. Les marges faibles sont dans les serrages : 1,4 aux pointes du pivot, 1,3 aux ressorts. Elles supposent une clé dynamométrique et des filets graissés.',
    'La base est moins raide que prévu, mais sans doute plus raide que les réducteurs qu’elle porte. En azimut, la vis perd environ 16 minutes d’arc quand on change de sens. Une fois le réglage fini, c’est le frottement qui tient.',
    'Les principales inconnues sont le frottement réel, la raideur réelle, et la tenue des serrages dans le temps.'],
    vis: 'Tableau : exigence, calcul, marge, à confirmer par quel essai.' },
  { id: 'decision', ch: 9, title: 'Ce qui vous est demandé', say: [
    'Il ne s’agit pas d’accepter une série. Il s’agit d’accepter un seul prototype, pour le mesurer.',
    'Trois conditions : un seul jeu de pièces, les essais faits dans l’ordre, et aucun télescope avant l’essai de charge sur le côté.',
    'Si vous refusez, dites quelle pièce ou quel chiffre vous arrête. Les plans, le modèle et les calculs sont dans le dossier du projet.'],
    vis: 'Trois réponses possibles : accepté pour un prototype, accepté avec réserves, refusé. Conditions listées.' },
  { id: 'fin', ch: 9, title: 'Sources', bare: true, say: [
    'Images calculées à partir du modèle de la base. Voix de synthèse. Merci pour votre relecture.'],
    vis: 'Chemins des fichiers dans le dépôt, avertissement : jamais construit, à faire vérifier par une personne qualifiée.' },
];
