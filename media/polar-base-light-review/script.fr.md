# Polar Base Light : explication et justification mécanique, le texte du film

Le film explique les choix mécaniques de la [Polar Base Light](../../upgrades/polar-base-light/README.md) : efforts, liaisons, jeu, résistance, raideur, fabrication et essais. Il montre la base des pages, au 27 décembre 2026. **Base calculée, jamais construite :** aucun chiffre n’est mesuré.

| | |
|---|---|
| Durée | 12:58, 10 chapitres, 23 scènes |
| Image | calculée à partir du modèle 3D de la base, 1280 x 720, 30 images/s |
| Voix | voix de synthèse (Kyutai TTS 1.6B, voix 5790 du corpus CML-TTS, CC-BY 4.0) : celle de personne du projet |
| Sous-titres | dans la vidéo, à activer dans le lecteur, et dans le fichier `.srt` |

Ce fichier est écrit par `sources/text.mjs`. Le texte se corrige dans `sources/app/script.js`.

## 0. Objet

### 0:00 Polar Base Light : pourquoi elle est faite ainsi

Voici la Polar Base Light. Elle se place entre le trépied et la monture HEMY, et elle règle l’axe de la monture sur le pôle : en hauteur, puis en azimut. Cette vidéo explique les choix mécaniques : les efforts, les liaisons, le jeu, la résistance, la raideur, puis la fabrication et les essais. Tous les chiffres sont calculés. Rien n’est encore construit, ni mesuré.

*Image : La base seule tourne lentement. Ses chiffres principaux, puis le plan du film.*

## 1. Charges

### 0:26 Ce que la base doit porter

La base porte la monture, et un télescope de 10,7 kg au plus, à 48° de latitude. Il n’y a pas de contrepoids : tout le poids est du même côté. Quand le télescope passe à l’est ou à l’ouest, il fait un moment de 30 N·m sur la base. C’est cet effort qui dimensionne presque tout. On y ajoute une rafale de 7 N·m, et un accident : quelqu’un s’appuie au bout du tube, soit 150 N·m.

*Image : Monture et télescope sur le trépied, le télescope passe sur le côté. Les trois moments à la même échelle.*

## 2. Architecture

### 0:57 Quatre ensembles rigides

En bas, la plaque de trépied ne bouge pas. Au-dessus, le plateau d’azimut et ses deux joues tournent autour de la verticale. Entre les joues, le plateau basculant porte la monture. À l’arrière, l’étrier tient la molette d’altitude et sa tige filetée. Il n’y a aucun ajustement serré, et pas de colle : seulement du frein-filet sur les vis. Le jeu est repris par des serrages, des cônes et des ressorts. Un atelier ordinaire peut donc faire les pièces, et tout se démonte.

*Image : La base en couleurs par ensemble rigide. Chaque ensemble s’allume quand on le nomme.*

### 1:30 Un triangle dont un seul côté change de longueur

Vue de côté, la base est un triangle. Un sommet est le pivot du plateau basculant. Les deux autres sont les articulations de la tige filetée : en haut sur la barre, en bas sur l’étrier. On change la longueur d’un seul côté, et la latitude suit. Un triangle ne se déforme pas. Il n’y a donc aucun frein à serrer, et rien ne bouge quand on lâche la molette. La tige est articulée à ses deux bouts. Elle travaille donc en traction ou en compression : 370 N au plus, avec un bras de levier de 75 mm environ.

*Image : Coupe de profil, pâle. Le triangle est tracé dessus et bouge avec la latitude. Puis l’effort dans la tige.*

## 3. Altitude

### 2:08 Le pivot d’altitude : un palier lisse

Voici le pivot, en coupe. Deux vis épaulées sont bloquées dans le plateau basculant. Leur épaulement de 10 mm tourne dans deux bagues lisses, dans les joues. Une fente et une petite vis referment chaque joue sur sa bague. Le jeu disparaît. Et quand la bague s’use, on resserre un peu. Pourquoi pas des roulements ? Ce pivot tourne de quelques degrés, lentement, et sous une forte charge. Une bague lisse fait cela très bien : 6 MPa au plus, alors qu’elle en supporte plus de 100. Un roulement serait plus cher, et garderait son jeu interne. La vis épaulée travaille en flexion, à la base de son épaulement : 145 MPa, pour une limite de 1 080.

*Image : Coupe dans le plan du plateau basculant, puis la fente de la joue vue de côté. Pression sur la bague et contrainte dans la vis.*

### 2:53 L’entraînement : la molette est l’écrou

La tige filetée ne tourne pas. C’est la molette qui tourne : une poulie du commerce, avec un taraudage M6 dans son alésage. Elle est prise dans l’étrier, entre deux butées à aiguilles. Un tour de molette déplace la tige de 1 mm, et la visée de 46 minutes d’arc. Une dent de la molette donne moins d’une minute. À chaque bout, une butée arrête la course avant que la tige ne sorte de la molette. En bas, c’est l’écrou du bout de tige. En haut, c’est une douille. Avec deux longueurs de tige, on va de 30 à 60° de latitude.

*Image : Coupe de profil qui bouge avec les vraies équations. Puis les deux butées.*

### 3:33 Pas de jeu, et rien ne redescend

Un filet a toujours du jeu. Ici, un second écrou tourne avec la molette, tenu par un clip imprimé. Trois rondelles ressorts le poussent vers le bas. Le filet reste donc plaqué du même côté. Ces ressorts poussent avec 500 N. La plus forte traction dans la tige, avec une rafale, est de 311 N. En service, le filet ne décolle jamais. Et la charge ne peut pas faire tourner la molette. L’angle d’hélice du filet est d’environ 3°. L’angle de frottement est d’au moins 7° : la vis est irréversible.

*Image : Zoom sur la molette, son second écrou et ses ressorts. Puis le filet déroulé : l’angle d’hélice et l’angle de frottement.*

### 4:10 La tige et ses deux articulations

En haut, la tige est vissée dans la barre d’altitude. L’écrou du dessous l’empêche de tourner. L’écrou-frein du dessus l’empêche de sortir, si le premier se desserre. La barre et l’étrier pivotent entre des vis à pointe conique. Le cône centre la pièce et supprime le jeu, en même temps. On serre doucement, puis on bloque le contre-écrou. Une seule tige M6 porte donc le télescope. En service, elle voit environ 150 MPa, avec la flexion. Une tige ordinaire, de classe 4.8, en tient 340.

*Image : Coupe sur la barre d’altitude, puis coupe dans l’axe des vis à pointe conique. Contrainte dans la tige et sa limite.*

## 4. Azimut

### 4:47 Azimut : un roulement pour centrer, du PTFE pour glisser

En azimut, chacun a son rôle. Un roulement à billes mince centre la rotation. Quatre patins portent la charge, loin du centre, avec une feuille de PTFE entre les deux plaques. Trois vis à ressorts pressent le plateau, avec 650 N chacune. Les patins restent ainsi appuyés, même quand le télescope tire d’un côté, avec une rafale. Le frottement du PTFE est faible et régulier, donc le plateau démarre sans à-coup. Il suffit aussi pour tenir : la rafale demande 7 N·m, et il en retient au moins 10.

*Image : Coupe vue de dessus, puis de côté : roulement, patins, feuille de PTFE et vis à ressorts. Moment retenu et moment de la rafale.*

### 5:25 Pourquoi des ressorts sous ces trois vis

Sans ressort, une vis serre tout ou rien. Un centième de millimètre en moins, et l’effort s’effondre. Avec trois rondelles ressorts l’une sur l’autre, il ne change presque pas quand la feuille s’use, ou quand il gèle. On serre chaque vis de quatre pans après le contact, soit deux tiers de tour. Si on se trompe d’un demi-pan, l’effort ne change que de 11 %. Des ressorts plus forts n’apporteraient rien : la molette serait plus dure, le réglage plus délicat, et le plateau tient déjà.

*Image : Coupe d’une vis à ressorts. Courbe de l’effort en fonction du serrage, avec le réglage choisi et son erreur.*

### 5:57 Une vis qui reste toujours dans son axe

La molette d’azimut fait tourner une vis M8, à 43 mm du centre. Un tour de molette donne 99 minutes d’arc. Une dent en donne environ 2. Quand le plateau tourne, la direction de la vis change. Avec un écrou fixe, elle plierait. Ici, l’écrou est rond, et il pivote dans la plaque de trépied. La vis vise donc toujours son centre. Dans la joue, la vis est tenue entre deux butées, serrées par deux rondelles ressorts. Même si le plateau glissait sans aucun frottement, une rafale tirerait 160 N sur la vis. Ces ressorts en tiennent quatre fois plus.

*Image : Coupe vue de dessus. Le plateau tourne, l’écrou rond pivote. Puis les deux butées de la vis dans la joue.*

### 6:38 Le jeu en azimut, et pourquoi il ne gêne pas

Au changement de sens, on perd environ 15 minutes d’arc. La moitié vient du jeu du filet, l’autre moitié de la flexion de la vis et de la joue. On pourrait l’annuler, avec un second écrou et des ressorts, comme en altitude. C’est inutile. On finit toujours dans le même sens, et le jeu est déjà rattrapé. Ensuite, le frottement du plateau tient la position. Pendant la nuit, ce jeu ne revient pas.

*Image : La visée en fonction de la molette, à l’aller et au retour. Les parts du jeu en barres.*

## 5. Résistance

### 7:05 La résistance des pièces

Voici la base sous 70 N·m, plus de deux fois le moment du télescope. Les couleurs montrent la contrainte. Presque partout, l’aluminium reste sous 130 MPa, pour une limite de 240. Un seul point monte à 228 : un bord de la plaque de trépied, au ras de son appui. C’est un pic très local, et il reste sous la limite. Dans l’accident, la tige monte à 118 MPa. Les vis du pivot montent à 534, la moitié de leur limite. Le plateau d’azimut se soulève sur ses ressorts, puis ses trois vis le retiennent. C’est une estimation : les pièces plient, mais rien ne devrait se détacher. Ensuite, il faut tout démonter et tout contrôler.

*Image : Contraintes par éléments finis, en altitude puis sur le côté. Tableau des pièces, puis l’accident.*

## 6. Raideur et précision

### 7:53 La raideur

Les éléments finis donnent 45 000 N·m par radian en altitude, et 41 000 sur le côté. Mais ce calcul suppose des pièces soudées entre elles. En vrai, chaque filet, chaque butée, chaque cône s’écrase un peu. Ces souplesses s’ajoutent, comme des ressorts en série. Il reste environ 35 000 en altitude, et 31 000 sur le côté. Concrètement, un coup de vent de 1 N·m déplace la visée de 6 à 7 secondes d’arc. D’après le catalogue d’une autre marque, un réducteur de cette taille bouge déjà deux à trois fois plus. La base n’est donc pas le maillon faible. Avec la bride du kit Power et ses deux vis de plus, le côté monte à 51 000.

*Image : Déformée par éléments finis, en altitude puis sur le côté, mouvements grossis. Barres de raideur, avec et sans les jonctions.*

### 8:40 Ce que l’on verra au télescope

En altitude, le jeu est nul, ou d’une demi-minute d’arc, si les cônes et les serrages sont bien réglés. Un seul oubli peut en coûter trois ou quatre. Quand le télescope passe sur le côté, la base fléchit un peu. La visée bouge de 2,5 minutes d’arc avec le plus gros télescope, et du double d’un côté à l’autre. Ce mouvement est lent, et l’autoguidage le corrige. Il vaut donc mieux faire la mise en station avec le télescope du côté où il sera pendant les photos.

*Image : Le pôle dans l’oculaire : la visée bouge quand le télescope passe d’un côté à l’autre. Tableau du jeu bien réglé et mal réglé.*

## 7. Moteurs

### 9:11 Les moteurs, en option

En option, deux moteurs entraînent les mêmes molettes, par des courroies crantées. En altitude, le moteur a 1,5 fois le couple demandé. En azimut, tout dépend du frottement : le double, si le plateau glisse bien, et tout juste assez dans le pire des cas. Si un moteur arrive en butée, il cale avant de casser : 148 MPa dans la tige, pour une limite de 340. Les deux moteurs ensemble ne marchent que de 40 à 51° de latitude. Ailleurs, on en démonte un, et on tourne sa molette à la main.

*Image : La base avec ses deux moteurs et ses courroies, qui tournent. Marges de couple, plage de latitude.*

## 8. Fabrication

### 9:49 Sept pièces à usiner

Il y a sept pièces à usiner, en aluminium 6061, avec des tolérances courantes. Chaque logement est plus large d’un dixième que la pièce du commerce. Un serrage reprend ce jeu. Tout ce qui demande de la précision est acheté : les roulements, les bagues, les vis épaulées, les poulies. C’est moins cher, et plus précis que de le faire soi-même. À la maison, il reste peu de travail : tarauder une poulie, scier un écrou et une tige, frotter deux faces sur un abrasif, et découper la feuille de PTFE.

*Image : Les pièces usinées s’écartent, puis les pièces du commerce s’allument. Liste du travail à la maison.*

### 10:26 Ce que l’on achète, et à quel prix

Les vis et les ressorts viennent d’un magasin français, avec leur classe indiquée : 75 €. Les roulements et les bagues aussi : environ 48 €. AliExpress ne fournit que quatre articles : environ 37 €, avec la douane. Avec un usinage à 240 €, une base revient à environ 425 €. Ce prix d’usinage reste à confirmer : cette forme n’a pas encore eu de devis.

*Image : Les prix en barres, puis le total.*

### 10:54 Le montage, dans l’ordre

D’abord, les deux joues sur le plateau d’azimut. Le plateau basculant sert de gabarit : on serre les joues contre lui, et l’écartement est juste. Ensuite, le roulement, la vis d’azimut et son écrou rond. L’ensemble descend sur la plaque de trépied, et les trois vis à ressorts le tiennent. On prépare l’altitude sur l’établi : la barre, la tige, la molette et ses ressorts, dans l’étrier. Enfin, l’étrier se place entre les joues, le plateau basculant sur ses deux vis épaulées, et la barre dans sa fourche. Il ne faut ni presse, ni colle. Le frein-filet demande 24 heures avant le premier essai.

*Image : La base se monte étape par étape.*

## 9. Points faibles et essais

### 11:35 Les points faibles

Une seule tige M6 porte tout. Seul un câble de sécurité la double. Le filet taillé dans la poulie porte aussi le télescope, et il est en aluminium. Il est long, 17 mm, mais il faut le tarauder droit, et le garder gras. Le frottement du PTFE est supposé. S’il est plus fort que prévu, la molette d’azimut sera dure, et le moteur pourrait caler. Enfin, un trépied léger peut basculer bien avant que la base ne souffre.

*Image : La base pâle. Chaque point faible s’allume en rouge quand on le nomme.*

### 12:06 Les essais, avant le premier télescope

D’abord, l’effort sur les deux molettes, avec un fil et un peson : de 21 à 26 N en altitude, et de 17 à 35 N en azimut. Puis la charge, sur un établi : 7,6 kg sur une barre, à 60 cm de l’axe. Au comparateur, la base doit bouger de 0,4 à 0,5 mm, puis revenir à sa place. Enfin, le basculement du trépied, avec le câble de sécurité en place.

*Image : Liste des essais, et le montage de l’essai de charge sur le côté.*

### 12:37 En résumé

En résumé : un triangle qui ne se dérègle pas, un jeu repris partout où il gêne, et des pièces du commerce aux endroits précis. Il reste à la construire, et à la mesurer. Le premier exemplaire dira si ces calculs sont justes.

*Image : La base tourne lentement. Les choix, en une ligne chacun.*

### 12:54 



*Image : Sources et voix.*
