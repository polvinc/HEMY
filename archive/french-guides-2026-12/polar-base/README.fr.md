# Base polaire – base alt/az pour la mise en station

*[In English](../../../upgrades/polar-base/README.md) · [Tous les kits](../kits/README.fr.md)*

Cette base se place entre le trépied et la monture. Elle incline et tourne toute la monture, pour pointer l'axe AD vers le pôle céleste. Vous la réglez à la main, avec un volant par axe. Vous pouvez ajouter deux moteurs plus tard, sans changer aucune pièce en métal.

<img src="../../../upgrades/polar-base/pictures/overview-hand.png" width="820" alt="La base à la main, vue du sud-est, avec le numéro de chaque pièce principale">

> [!IMPORTANT]
> **Conçue et calculée, jamais construite ni essayée.** Cette base porte toute la monture et votre télescope, au-dessus de personnes et de matériel. Avant de la fabriquer ou de l'utiliser, faites vérifier par une personne qualifiée la conception des pièces qui portent la charge, les plans et votre travail.

> [!WARNING]
> **Cette base n'augmente pas la charge que la monture peut porter.** Ne dépassez pas **10,7 kg à 48° de latitude, 9,8 kg à 43°**, tant que votre propre monture n'a pas réussi l'[essai du frein](../../../mount/assembly.fr.md#etape-18). Plus au sud, c'est moins : **8,7 kg à 35°, 8,2 kg à 30°, 7,5 kg à 20°**, car le frein de l'axe AD doit retenir plus. Au-dessus de ce poids, le télescope peut tomber en tournant quand le courant est coupé. Les valeurs jusqu'à 15 kg de cette page sont celles de la base seule.

> [!CAUTION]
> **Un trépied léger peut se renverser avec le télescope monté.** Cette monture n'a pas de contrepoids : le télescope pend d'un côté. Faites le [contrôle du renversement](#renversement) avant la première nuit, et après chaque changement de trépied ou de télescope.

**Sur cette page :** [ce que c'est](#description) · [compatibilité](#compatibilite) · [prix](#prix) · [pièces](#pieces) · [commander le métal](#usinage) · [travail à la maison](#travail-maison) · [montage](#montage) · [essai de frottement](#frottement) · [premiers contrôles](#controles) · [trépied](#trepied) · [monture](#monture) · [mise en station](#mise-en-station) · [kit moteurs](#kit-moteurs) · [entretien](#entretien) · [points faibles](#limites)

<a name="description"></a>

## Ce que c'est, et ce que ce n'est pas

- **C'est** une table équatoriale avec deux vis fines. Un frottement sous ressorts tient la visée en permanence, même pendant que vous tournez les volants.
- **Ce n'est pas** un moyen de porter plus lourd. Elle n'est pas bon marché. Elle n'est pas finie : personne n'en a encore fabriqué.
- **Le firmware de ses moteurs n'a jamais tourné sur une vraie carte.** Il a seulement été essayé dans un simulateur. Des fins de course sont censés arrêter les moteurs avant le métal, mais personne ne les a essayés. À la main, la base fonctionne toute seule.

| Valeurs principales, calculées | |
|---|---|
| Latitude | 20 à 65°, butées en métal à 19,7 et 65,3°. Avec les moteurs, les fins de course s'ouvrent vers 20,4 et 64,7° |
| Azimut | ± 8°, butées en métal à ± 8,29°. Avec les moteurs, les fins de course s'ouvrent vers −7,6 et +7,8° |
| Un tour de volant | environ 39 minutes d'arc (altitude 37,5 à 44,7, azimut 38,4 à 39,3) |
| Un creux pour le doigt sur un volant | environ 2 minutes d'arc. Un point, tous les 5 creux : environ 10 minutes d'arc |
| Couple au volant d'altitude, télescope de 9,5 kg, 48°, rafale de 30 km/h | 0,54 N·m, ou 0,46 N·m avec le frein en arc ouvert |
| Charge sur la base | réglage léger du frein jusqu'à 10 kg, réglage lourd de 10 à 15 kg. **15 kg seulement jusqu'à environ 55° de latitude, environ 14 kg à 65°** |
| Hauteur, du trépied au dessous de la bride de la monture, à 48° | 110 mm au milieu de la bride |
| Masse | 2,7 kg à la main, 3,3 kg avec le kit moteurs, sans les câbles ni la commande |
| Pièces en métal à commander | 9 : cinq plaques, un bloc, trois petites pièces en laiton |

| Ce qui n'est pas atteint | But | Résultat, calculé |
|---|---|---|
| Course morte quand on change de sens, azimut | 1,5 minute d'arc | **1,9 à 2,3 minutes d'arc** pour un frottement supposé de 0,06 |
| Idem, altitude à 43° de latitude, frein en arc ouvert | 1,5 minute d'arc | **1,8 minute d'arc** (2,3 à 20°). Fermé : 2,1 (réglage léger) ou 2,8 (lourd) ; à 20° avec le réglage lourd, 3,5 |
| 15 kg à toutes les latitudes | 1 minute d'arc de glissement lent par nuit, au plus | 1,12 minute d'arc à 65° : les 15 kg s'arrêtent donc vers 55° |
| Couple au volant d'altitude, 15 kg, pire cas, rafale | 0,80 N·m | 0,81 N·m |
| Rigidité est-ouest, freins fermés | 2,1 × 10⁵ N·m/rad | 2,0 à 2,1 × 10⁵ à 20°, un peu plus au-dessus. De vrais assemblages sont sans doute environ 20 % plus souples (supposé) |
| Prix à la main, sans le port | 250 à 300 EUR | **environ 546 EUR**. Payé, port compris : environ 630 EUR |
| Firmware des moteurs | – | [écrit](firmware/README.fr.md), seulement simulé |
| Fins de course du kit moteurs | – | conçus et calculés, **jamais essayés** |

**Qu'est-ce que la course morte ?** Quand vous tournez un volant dans l'autre sens, le télescope reste d'abord immobile. Le frottement qui tient la visée doit d'abord faire fléchir le métal dans l'autre sens. Ce n'est pas du jeu. **Une courroie ou un moteur ne la supprime pas.** Mais elle ne gêne pas si vous arrivez toujours sur la cible **du même côté** : le métal est alors toujours fléchi dans le même sens quand vous vous arrêtez.

<a name="compatibilite"></a>

## Est-ce compatible ?

| Votre matériel | Compatible ? |
|---|---|
| Trépied avec trois trous ou lumières M6 sur un cercle de 60 mm (30 mm du centre), comme celui de la base HEMY v1 ou du type ZWO AM5 | Oui : trois M6 et la vis centrale 3/8" |
| Trépied avec seulement une vis centrale 3/8"-16 | Oui, avec un télescope léger et la vis serrée **avec une clé**. Pas suffisant seul à 15 kg |
| Trépied Sky-Watcher EQ5, HEQ5 ou EQ6 | Oui, avec l'[adaptateur](options.fr.md#adaptateur). EQ8 et EQ6 « Wave » ne sont pas prévus |
| Tête de trépied qui dépasse 60 mm depuis son centre, vers le sud-ouest | À vérifier d'abord : le volant d'azimut descend à cet endroit, à seulement **3,5 mm** au-dessus du plan du trépied |
| Pareil vers le sud-est, avec le kit moteurs | À vérifier aussi : le fin de course AZ+ tourne à cet endroit, entre 78 et 100 mm du centre. Ses vis les plus basses ne sont qu'à **1,7 mm** au-dessus du plan du trépied |
| Latitude en dessous de 20° ou au-dessus de 65° | Non |
| Hémisphère sud | Sur cette page, « nord » veut dire « vers le pôle ». Pointez la base vers le pôle sud : l'est et l'ouest s'échangent alors. Pas étudié en détail |
| HEMY avec la bride v2.0 | Oui, vissée directement |
| HEMY avec la [nouvelle bride](../kits/power/README.fr.md) | Oui. Son câble d'alimentation ne peut pas descendre tout droit : faites-le passer par le côté nord-ouest |
| Vous voulez une queue d'aronde Vixen, pour enlever la monture rapidement | Possible avec l'[option Vixen](options.fr.md#option-vixen), **10 kg de matériel au plus**. Vissée, la monture est plus rigide, plus basse, et cela ne coûte rien |

La monture se pose sur la base par sa bride. La plaque Vixen de la monture v2.0 ne sert pas : gardez-la.

<a name="prix"></a>

## Prix

Chaque chiffre est une **estimation en EUR, taxes et port compris**. Deux vrais paniers JLCCNC du 24 décembre 2026 servent de repère. Aucun des deux n'a été commandé :

- **Cette version :** les neuf pièces en métal, une de chaque, dans les bonnes matières, étaient à **300,53 EUR avant taxes et port**. Avec le port et les taxes de l'autre panier, cela fait environ 420 à 455 EUR à payer.
- La version précédente : 441 EUR à payer, tout compris, pour un jeu. 315 par jeu pour cinq.

L'atelier peut demander plus après avoir lu les filetages et les ajustements serrés sur les plans. La fourchette montre de combien l'estimation peut se tromper.

| Payé, par jeu | Un jeu | Fourchette | Cinq jeux ensemble |
|---|---|---|---|
| Neuf pièces usinées | 440 | 420 à 500 | 316 |
| Pièces achetées et imprimées, à la main | 190 | 150 à 285 | 110 |
| **Base à la main** | **environ 630** | 570 à 785 | **environ 430** |
| Kit moteurs avec sa commande et ses fins de course | 177 | 120 à 335 | 140 |
| **Base avec moteurs** | **environ 810** | 690 à 1120 | **environ 570** |

Pas dans le prix : les outils que vous n'avez pas, la source 12 V, le trépied, une courroie de rechange, l'adaptateur de trépied (environ 86 EUR), l'option Vixen (environ 116 EUR). La seule vraie économie est une commande groupée. **Mais construisez et essayez d'abord une seule base :** une erreur serait dans tous les jeux.

<a name="pieces"></a>

## Pièces

<img src="../../../upgrades/polar-base/pictures/exploded.png" width="900" alt="Vue éclatée de la base à la main, avec les numéros de la liste des pièces">

B = usinée, P = imprimée, H = achetée pour la version à la main, K = achetée pour le kit moteurs. Les images utilisent les mêmes numéros.

Les légendes des images sont en anglais. Voici les mots qui reviennent :

| Anglais | Français | Anglais | Français |
|---|---|---|---|
| azimuth nut | écrou d'azimut | plug | fiche |
| bearing | roulement ou butée | pointer | aiguille |
| belt, pulley | courroie, poulie | ring | bague |
| brake flag | drapeau du frein | shims | cales |
| bush | coussinet | slot | lumière |
| cheek | joue | spring | rondelle ressort |
| clamp collar | bague de serrage | strut | jambe de force |
| cover | capot | thin nut | écrou bas |
| cradle | berceau | V-way | glissière en V |
| cross pin | tourillon | washer | rondelle |
| flange | bride | wheel | volant |
| hub | moyeu | yoke | traverse |
| from the side | par le côté | one each side | une de chaque côté |
| plain plate | plaque lisse | upside down | à l'envers |
| end switch | fin de course | nut bar | barrette à écrous |
| switch cam | came des fins de course | pressure pad | patin de pression |
| switch block | bloc des fins de course | cable tie | serre-câble |
| lever, roller | levier, galet | notch, paint line | encoche, trait de peinture |

### Pièces usinées

Neuf pièces. Commandez-en une de chaque. **Finition : brut d'usinage.** Envoyez le fichier STEP **et** le plan.

| N° | Pièce | Matière, taille du brut | Fichiers |
|---|---|---|---|
| B01 | Plaque de trépied | 6061-T6, 132 × 155 × 15 mm | [STEP](../../../upgrades/polar-base/step/PB-B01%20Tripod%20plate.step) · [plan](../../../upgrades/polar-base/drawings/PB-B01%20Tripod%20plate.pdf) |
| B02 | Plaque d'azimut | 6061-T6, 111 × 156 × 12 mm | [STEP](../../../upgrades/polar-base/step/PB-B02%20Azimuth%20plate.step) · [plan](../../../upgrades/polar-base/drawings/PB-B02%20Azimuth%20plate.pdf) |
| B03E | Joue est | 6061-T6, 131,5 × 77 × 15 mm | [STEP](../../../upgrades/polar-base/step/PB-B03E%20Cheek%20east.step) · [plan](../../../upgrades/polar-base/drawings/PB-B03E%20Cheek%20east.pdf) |
| B03W | Joue ouest | 6061-T6, 149 × 56 × 15 mm | [STEP](../../../upgrades/polar-base/step/PB-B03W%20Cheek%20west.step) · [plan](../../../upgrades/polar-base/drawings/PB-B03W%20Cheek%20west.pdf) |
| B04 | Berceau | 6061-T6, un bloc de 80 × 121 × 44,6 mm | [STEP](../../../upgrades/polar-base/step/PB-B04%20Cradle.step) · [plan](../../../upgrades/polar-base/drawings/PB-B04%20Cradle.pdf) |
| B05 | Traverse | 6061-T6, 78,6 × 42 × 12 mm | [STEP](../../../upgrades/polar-base/step/PB-B05%20Yoke.step) · [plan](../../../upgrades/polar-base/drawings/PB-B05%20Yoke.pdf) |
| B06 | Moyeu d'altitude | laiton H59 ou CuZn39Pb3, barre de 26 mm, 54 mm de long | sans les traits de scie, à faire à la maison : [STEP](../../../upgrades/polar-base/step/PB-B06%20Altitude%20hub,%20plain.step) · [plan](../../../upgrades/polar-base/drawings/PB-B06%20Altitude%20hub,%20plain.pdf)<br>fini : [STEP](../../../upgrades/polar-base/step/PB-B06%20Altitude%20hub,%20with%20saw%20cuts.step) · [plan](../../../upgrades/polar-base/drawings/PB-B06%20Altitude%20hub,%20with%20saw%20cuts.pdf) |
| B07 | Tourillon | même laiton, barre de 14 mm, 27,5 mm de long | [STEP](../../../upgrades/polar-base/step/PB-B07%20Cross%20pin.step) · [plan](../../../upgrades/polar-base/drawings/PB-B07%20Cross%20pin.pdf) |
| B08 | Écrou d'azimut | même laiton, barre de 22 mm, 20,3 mm de long | sans la fente, à faire à la maison : [STEP](../../../upgrades/polar-base/step/PB-B08%20Azimuth%20cross%20nut,%20plain.step) · [plan](../../../upgrades/polar-base/drawings/PB-B08%20Azimuth%20cross%20nut,%20plain.pdf)<br>fini : [STEP](../../../upgrades/polar-base/step/PB-B08%20Azimuth%20cross%20nut,%20with%20slit.step) · [plan](../../../upgrades/polar-base/drawings/PB-B08%20Azimuth%20cross%20nut,%20with%20slit.pdf) |

La [base complète à la main](../../../upgrades/polar-base/step/Polar%20Base%20at%2048%20deg,%20by%20hand,%20complete.step) et [avec le kit moteurs](../../../upgrades/polar-base/step/Polar%20Base%20at%2048%20deg,%20with%20motor%20kit,%20complete.step) s'y trouvent aussi. Le [modèle CAO source](../../../upgrades/polar-base/cad/README.md) (en anglais) donne toutes les cotes.

<a name="pieces-imprimees"></a>

### Pièces imprimées

PETG ou ASA, 5 parois. Tous les fichiers sont dans [polar-base/stl](../../../upgrades/polar-base/stl), déjà posés dans le bon sens pour l'impression.

<img src="../../../upgrades/polar-base/pictures/printed-parts.png" width="820" alt="Toutes les pièces imprimées avec leurs numéros, posées comme à l'impression">

P10 est une plaque lisse. Les chiffres sont sur une échelle en papier que vous collez dessus : voir le tableau.

| N° | Pièce | Pour | Remarques |
|---|---|---|---|
| P01 | Volant d'altitude, 90 dents de courroie | à la main et kit | **Dents en bas.** Support à l'intérieur seulement. Imprimez-le bien : il est difficile à changer plus tard |
| P02 | Volant d'azimut | à la main et kit | |
| P03 | Drapeau du frein, rouge | à la main | Flèche et bras de butée du frein en arc |
| P04 | Poulie d'azimut, 48 dents de courroie | kit | |
| P05, P06 | Capots de courroie, azimut et altitude | kit | P05 porte aussi le fin de course d'altitude |
| P07 | Cache-poussière de l'écrou d'azimut | à la main | |
| P08 | Crochet de tension | kit, outil | Pour le peson à bagages |
| P10 | Échelle de latitude | à la main | Le STL est une plaque lisse. Collez dessus l'[échelle en papier](../../../upgrades/polar-base/pictures/latitude-scale.pdf), imprimée à 100 % |
| P11 | Aiguille | à la main | Avec le kit, P18 la remplace. Gardez-la |
| P12 | Jeu de bagues de centrage | à la main | 11 bagues : 5 petites, 4 minces, 2 grandes |
| P13, P14 | Boîtier et couvercle de la commande | kit | Voir le [guide de la commande](controller.fr.md) |
| P15 | Bloc des fins de course d'azimut | kit | Face sud en bas, comme dans le fichier. Sans support |
| P16, P17 | Barrette à écrous et patin de pression de P15 | kit | P16 : logements des écrous en haut |
| P18 | Came des fins de course avec aiguille de latitude | kit | Face extérieure en bas |

**Avant d'imprimer P05, P15, P16 et P18, mesurez un vrai fin de course K09** au pied à coulisse. Deux de ses cotes, l'articulation du levier et la hauteur de sa tôle, ne sont pas dans la fiche technique : nous les avons lues sur son dessin. « Hauteur » veut dire au-dessus du milieu des deux trous, vers le levier. « Le long » veut dire à partir du milieu du trou le plus proche de l'articulation.

| Cote du fin de course | Dans nos pièces | Encore bon |
|---|---|---|
| Entraxe des deux trous | 9,5 mm | ± 0,2 mm (estimation) |
| Corps, longueur × épaisseur | 19,8 × 6,4 mm | ± 0,2 mm (estimation) |
| Milieu du galet, le long du corps | 14,5 mm | ± 0,5 mm |
| Diamètre du galet | 4,8 mm | ± 0,4 mm |
| Haut du galet au moment du déclic | hauteur 14,5 mm | 13,7 à 15,3 mm |
| Face extérieure de la tôle du levier, quand elle est parallèle au corps | hauteur 8,5 mm | 8,3 à 8,6 mm |
| Articulation du levier | 3,3 mm derrière le trou, hauteur 5,95 mm | ± 1 mm |

La dernière colonne est calculée avec une seule cote fausse à la fois. Si une de vos cotes est en dehors, changez-la en haut de [`end_switches.py`](../../../upgrades/polar-base/cad/end_switches.py) et exportez de nouveau les pièces. Si vous ne pouvez pas le faire, ouvrez un [ticket](https://github.com/polvinc/HEMY/issues) avec vos cotes avant d'imprimer.

**Avant d'imprimer P01 et P04, imprimez un secteur de 60° du volant et essayez la courroie.** Les creux ne sont plus larges qu'une dent de courroie que de 0,02 à 0,04 mm de chaque côté, et une imprimante est précise à environ 0,1 mm. Réglez la correction horizontale de votre imprimante jusqu'à ce que la courroie descende à fond. Les dents de courroie imprimées n'ont pas été essayées.

### Pièces achetées, version à la main

Les prix sont des estimations en EUR TTC, pour les pièces utilisées ou le plus petit paquet. « Vu chez » veut dire qu'une page de vendeur ou un résultat de recherche montrait cette pièce en décembre 2026 : le stock et les prix changent. « Standard » veut dire que tout magasin de visserie ou de roulements l'a.

| N° | Pièce, dimension exacte | Qté | Où elle va | Vu chez | EUR |
|---|---|---|---|---|---|
| H01 | Taraud 3/8"-16 UNC | 1 | Taraudage central de B01. **Inutile si l'atelier fait ce taraudage** | Bricovis | 15 |
| H02 | Roulement à billes 6804-2RS, 20 × 32 × 7 | 1 | Centre de la couronne d'azimut | 123roulement, standard | 3,4 |
| H03 | Feuille de PTFE de 0,5 mm, simple, **sans colle**, 150 × 150 mm ou plus | 1 | Entre B01 et B02 | Amazon | 12 |
| H04 | Rondelles de glissement, acier avec une couche PTFE-bronze sur **une** face : | | | | 35,3 le tout |
| | 20 × 36 × 1,5 | 4 | Pivots, deux de chaque côté | Klium | |
| | 12 × 24 × 1,5 | 2 | Frein en arc | 123roulement | |
| | Coussinet à collerette, alésage 8, tube 10, **collerette 15 × 1** : PAF08075 ou PAF08055. Le tube se scie à la maison | 4 | Couronne d'azimut | 123roulement | |
| H05 | Rondelle ressort (Belleville) DIN 2093, 16 × 8,2 × 0,9 | 10 | Couronne 8, écrou d'azimut 2 | Bricovis, standard | 2,2 |
| H06 | Rondelle ressort DIN 2093, 12,5 × 6,2 × 0,7 | 2 | Vis d'azimut | Bricovis, standard | 0,4 |
| H07 | Rondelle ressort DIN 2093, 25 × 12,2 × 1,5 | 4 | Moyeu 2, frein en arc 2 | Bricovis, standard | 1 |
| H08 | Rondelle ressort DIN 2093, 31,5 × 16,3 × 1,25 | 4 | Pivots, deux de chaque côté | Bricovis, standard | 1,3 |
| H09 | Butée à aiguilles AXK1226 (2) et rondelles AS1226 (4) | 6 | Moyeu, des deux côtés de la traverse | 123roulement, standard | 7,8 |
| H10 | Butée à billes F6-14M, 6 × 14 × 5 | 2 | Vis d'azimut | Amazon, par dix. Une page n'en avait plus qu'une | 13,8 |
| H11 | Bague intérieure IR 12 × 16 × 20 | 2 | Pivots | 123roulement | 15,2 le tout |
| | Vis CHC à tête basse DIN 7984, M12x35 | 2 | Pivots | Bricovis | |
| | Vis épaulée ISO 7379, 12 × 20, filetage **M10** au pas de 1,5, **clé de 6 mm** | 1 | Frein en arc | Vis-Express, ou demandez. **Une page de vendeur lui donne une clé de 8 et un pas de 1,75 : c'est la taille au-dessus** | |
| H12 | Rondelles en acier DIN 125 : M18, 19 × 34 × 3 | 2 | Pivots | standard | 2,3 le tout |
| | DIN 125 M12 | 3 | Pivots 2, frein en arc 1 | standard | |
| | DIN 125 M8, 16 × 8,4 × 1,6 | 4 | Couronne d'azimut, sous les collerettes H04 | standard | |
| | DIN 125 M6 | 7 | Couronne 4, vis d'azimut 3 | standard | |
| | DIN 9021 M6, 18 × 1,6 | 1 | Écrou d'azimut | standard | |
| H13 | Cales DIN 988 : 16 × 22 × 0,5 (4) et × 0,1 (4) | 8 | Pivots | Bricovis | 3 le tout |
| | 12 × 18 × 0,5 (2) et × 0,1 (8) | 10 | Frein en arc | Bricovis | |
| H14 | Coussinets revêtus de PTFE 16 × 18 × 10 | 2 | Joues | 123roulement (PAP1610) | 5,5 le tout |
| | 6 × 8 × 10 | 1 | Vis d'azimut, dans B02 | 123roulement (PAP0608) | |
| H15 | Vis sans tête à bout conique ISO 4027, M8x25 (2), écrou DIN 934 M8 (2) | 4 | Traverse | Bricovis, standard | 0,9 |
| H16 | Vis à tête hexagonale ISO 4017, classe 8.8, filetée jusqu'à la tête, M6x100 | 2 | Vis d'altitude, et vis d'azimut (coupée à 90) | Bricovis, standard | 1,4 |
| H17 | Écrou M6 DIN 934 (3), écrou bas M6 ISO 4035 (1), écrou M4 (3) | 7 | Volant P02 et deux comme outil ; vis d'azimut ; volant P01 | standard | 0,5 |
| H18 | Écrou à encoches KM1, M12 × 1 | 1 | Rondelles ressort du moyeu | 123roulement, standard | 2,6 |
| H19 | Bague de serrage fendue 10 × 24 × 9, acier, en une pièce, vis M3 | 1 | Haut du moyeu | Amazon, par deux | 13,9 |
| H20 | Goupille cylindrique ISO 8734, 4 × 8 | 3 | Centrent la monture sur B04 | standard | 0,5 |
| H21 | Vis sans tête M4x6 | 5 | Volant P01 (3), tourillon B07 (2) | standard | 0,5 |
| H22 | Vis CHC à tête basse DIN 7984, classe 8.8, M6x20 | 5 | Couronne 4, écrou d'azimut 1 (coupée à 12) | Bricovis, standard | 3 le tout |
| | Vis CHC ISO 4762, classe 8.8, M6x16 | 10 | Pieds des joues | standard | |
| H23 | Vis CHC ISO 4762, classe 8.8 : M5x16 | 7 | Monture 6, attache de câble 1 (coupée à 10) | standard | 1,6 le tout |
| | M4x16 | 2 | Pincement des coussinets | standard | |
| | M3x16 (coupée à 10) | 1 | Vis de pincement de l'écrou d'azimut | standard | |
| H25 | Filament (110 g), frein-filet moyen, graisse, attache de câble, ruban double face | – | Il vous faut aussi une goutte de colle et 6 mm de fil de cuivre, d'environ 3 mm de diamètre | standard | 17 |
| | Port de quatre petites commandes (supposé) | | | | 30 |
| | **Somme** | | | | **190** |

Pas dans la somme : trois vis M6 pour votre trépied, deux vis M5x30 avec écrous et six rondelles M5 pour l'essai de frottement, et un écrou M3 qui vous aide à couper la M3x16.

### Pièces achetées, kit moteurs

| N° | Pièce, dimension exacte | Qté | Où elle va | Vu chez | EUR |
|---|---|---|---|---|---|
| K01 | Moteur NEMA 17, 40 mm de long, 0,40 N·m ou plus, **1,5 A** (1,7 A marche aussi, avec moins de marge), axe de 5 × 24 mm avec un méplat | 2 | Un par axe | steppermotor.fr, BerryBase | 28 |
| K02 | Poulie GT2, 20 dents, alésage 5 mm, pour courroie de 6 mm, 16 mm de long, 18 mm de diamètre, deux vis sans tête | 2 | Sur les moteurs | DHM, standard | 6,4 |
| K03 | Carte FYSETC E4 avec dissipateurs, ventilateur 40 × 10 mm | 1 | Boîtier de commande | résultats de recherche seulement | 41 |
| K04 | Courroie GT2 fermée, largeur 6 mm, **200 mm** (altitude) et **180 mm** (azimut) | 1 + 1 | | DHM. Celle de 180 mm n'était en stock que dans un seul magasin : achetez-en une de rechange | 7,1 |
| K05 | Vis M3x16 (4), M3x12 (1), M3x8 (3) ; petites rondelles M3, diamètre 6 mm, ISO 7092 (4) ; vis sans tête M3x6 (3) avec écrous M3 (3) | – | Moteurs, capots, P04 | standard | 3 |
| K06 | Câble 12 V avec fusible de 3 A, câble des moteurs, fiches GX12, interrupteur, presse-étoupe, câble USB, sangles | – | | voir le guide de la commande | 24,5 |
| K07 | Filament pour P04 à P06, P08, P13 à P18 | – | | | 5,5 |
| K08 | Petites pièces du boîtier de commande | – | | voir le guide de la commande | 3,5 |
| K09 | Fin de course **Omron D2SW-3L2H**, levier à galet, contacts en argent (3). **Pas un D2SW-01 : ses contacts en or ne supportent que 0,1 A.** Vis à tête cylindrique ISO 4762 : M2x12 (5), M2x10 (2), écrous M2 (6) ; M3x12 (3), écrous M3 (3) | – | P05, P15, P18 | RS, TME : résultats de recherche seulement | 22 |
| K10 | Relais automobile 12 V avec support, bouton START, fiche GX12 à 2 broches, petites fiches, diodes, résistance, fusible réarmable, câble | – | Boîtier de commande, fins de course | voir le guide de la commande | 15 |
| | Port de deux ou trois commandes (supposé) | | | | 21 |
| | **Somme** | | | | **177** |

Sans les fins de course (K09, K10 et 1 EUR de filament), ce serait 139 EUR. Nous le déconseillons. **N'achetez pas la carte K03 avant de connaître sa version :** voir [quelle version de la carte](controller.fr.md#version-carte). Le boîtier, le câblage et les réglages sont aussi dans le [guide de la commande](controller.fr.md).

<a name="usinage"></a>

## Ce qu'il faut dire à l'atelier d'usinage

Un fichier STEP ne dit pas quels trous sont taraudés : dans ces fichiers, les 41 filetages sont des trous lisses ou des cylindres lisses. **Une commande sans les plans donne des pièces sans filetages et sans ajustements.** JLCCNC écrit qu'il lit les filetages, les tolérances et la rugosité seulement sur un plan 2D.

Envoyez ceci avec la commande. Le texte anglais, prêt à copier, est dans la [page en anglais](../../../upgrades/polar-base/README.md#what-to-tell-the-machining-shop) :

- « Un fichier STEP et un plan PDF pour chaque pièce. Le plan donne les filetages, les profondeurs, les ajustements, les faces planes et la rugosité. S'ils ne disent pas la même chose, merci de nous poser la question. »
- **Changez les options par défaut de la boutique en ligne pour chaque pièce.** Le 24 décembre 2026, JLCCNC mettait les neuf pièces en 6061, microbillées et anodisées. Cela ne convient pas à cette base.
- « Finition : brut d'usinage. Pas d'anodisation. » Si vous anodisez quand même, tous les alésages et toutes les faces de glissement doivent rester nus. Nous n'avons trouvé aucune page de JLCCNC qui propose ce masquage.
- « B06, B07 et B08 en laiton H59. » C'est le seul laiton de la liste de JLCCNC. Le CuZn39Pb3 est aussi bon.
- « Merci de confirmer avant de commencer : ajustements H7, h6 et f7 ; filetage extérieur M12 × 1 sur B06 ; taraudage 3/8"-16 UNC dans B01. » L'atelier annonce ± 0,02 mm, et ces ajustements sont plus serrés.
- Pour B06 et B08, demandez les deux prix : sans les traits de scie et la fente, ou fini.

Si l'atelier refuse les ajustements serrés, demandez des alésages un peu trop petits et finissez-les à l'alésoir chez vous (12, 14 et 18 mm, H7). La portée de 12 mm de B06 est encore bonne entre 11,94 et 11,98 mm. Un alésoir de 32 mm est rare : insistez pour cet alésage, dans B02. B06 et B07 doivent alors être ajustés aux alésages réels.

Avant la commande, une deuxième personne doit relire les neuf plans. Quand les pièces arrivent, essayez d'abord ces ajustements, à la main et à sec : roulement dans B02, coussinets dans les joues, moyeu dans la traverse, tourillon dans le berceau, écrou à encoches sur le moyeu.

<a name="travail-maison"></a>

## Travail à la maison

Il vous faut un étau avec des mordaches tendres, un support de perceuse et une lime avec un manche.

Avec une perceuse à colonne, vous pouvez aussi [tirer l'écrou B08 et le tourillon B07 de deux barres](options.fr.md#fait-maison), sans tour. L'économie est d'environ 30 EUR. Décidez-le avant de commander.

> [!CAUTION]
> Portez des lunettes de sécurité. Bridez chaque pièce, ne la tenez jamais à la main sous un foret. **Pas de gants, pas de manches larges et pas de cheveux longs près d'une perceuse qui tourne.** Le laiton happe le foret : descendez lentement, à basse vitesse. Les copeaux de laiton et d'aluminium coupent : prenez un pinceau.

1. **Quatre rondelles de la couronne, tirées de coussinets à collerette (H04).** Pas besoin de tour ni de perceuse. Tenez le **tube** du coussinet dans les mordaches tendres, la collerette juste à l'extérieur. Sciez le tube au ras de la collerette. Posez la collerette, **face grise de glissement en bas**, sur du papier propre posé sur une planche plane. Limez jusqu'à ce que la lime touche tout juste le dos de la collerette sur tout le tour : il ne doit rien rester du tube. Cassez l'arête intérieure. Ne poncez, ne rayez et ne graissez jamais la face grise.
2. **Moyeu B06, deux traits de scie en croix.** Tenez-le par son bout de 16 mm dans les mordaches tendres, bout fin en haut. Une lame de scie à métaux, 1,0 mm de large. Deux traits en travers du bout, à l'équerre l'un de l'autre, 8,6 mm de profondeur. Ne mettez **rien** dans le taraudage. Ébavurez, puis passez une fois le taraud M6 à la main.
3. **Écrou B08, fente et vis de pincement.** Suivez le plan [avec la fente](../../../upgrades/polar-base/drawings/PB-B08%20Azimuth%20cross%20nut,%20with%20slit.pdf), même si vous avez commandé la pièce sans la fente : lui seul donne la place de la vis de pincement, à 17,2 mm au-dessus de la face inférieure. Sciez la fente avec **deux lames de scie à métaux côte à côte** (1,5 mm), le long du taraudage transversal, depuis le haut jusqu'à 1,1 mm au-dessus de la collerette (15 mm de profondeur). Limez le petit méplat, 1 mm de profondeur, du côté sud. Au support de perceuse, percez à 2,5 mm de part en part, puis à 3,4 mm dans la moitié sud seulement. Taraudez M3 dans la moitié nord. Il ne reste que 1,4 mm de métal à côté du taraudage M6 : ne percez pas cela à main levée. Nettoyez le taraudage M6 avec le taraud.
4. **Vis à couper :** une M6x100 à 90 mm (H16), une M6x20 à 12 mm (H22), une M5x16 à 10 mm et la M3x16 à 10 mm (H23). Vissez d'abord un écrou, coupez, limez le bout, puis dévissez l'écrou : il nettoie le filetage. **La vis d'azimut ne doit pas dépasser 90 mm de long.**
5. **Feuille de PTFE H03.** Imprimez le [gabarit de découpe](../../../upgrades/polar-base/pictures/sliding-sheet.pdf) à 100 % et contrôlez son trait de 100 mm ([fichier STEP](../../../upgrades/polar-base/step/PB-H03%20Sliding%20sheet,%20cutting%20pattern.step) pour une machine de découpe). Fixez la feuille de PTFE dessus avec du ruban et coupez le long des traits, avec une lame neuve sur une planche tendre. Pas de pli, pas de rayure, pas de graisse.
6. **Trois goupilles H20.** Collez-les dans la face supérieure du berceau B04. Elles dépassent de **2,3 mm**.
7. **Taraudage 3/8"-16** dans B01, si l'atelier ne l'a pas fait : support de perceuse pour engager le taraud bien droit, huile de coupe, un demi-tour en avant, un quart en arrière.
8. Nettoyez chaque filetage. Enlevez chaque bavure. Essayez tous les ajustements à la main, à sec.

<a name="outils"></a>

## Outils

- Clés Allen de 1,5 ; 2 ; 2,5 ; 3 ; 4 ; 5 ; 6 et 8 mm. Une **clé de 6 mm ou une clé en T d'environ 250 mm de long** pour le frein en arc.
- Clés plates de 10 mm (une normale, une mince) et de 13 mm. Clé à ergot pour l'écrou à encoches KM1.
- Clé dynamométrique, ou plusieurs, qui couvrent de 0,2 à 30 N·m.
- Pied à coulisse, petites cales d'épaisseur si vous en avez, comparateur (ou un crayon fixe), **peson à bagages**.
- Pour l'essai de frottement : barre d'acier 20 × 10 mm, 450 mm de long, avec deux trous de 5,5 mm à 40 mm l'un de l'autre, le premier à 10 mm du bout.
- Pour le kit moteurs : environ 30 cm de ficelle fine et solide, entre le crochet P08 et le peson à bagages. Fer à souder, petite pince, multimètre qui bipe. Une clé plate mince de 4 mm pour les écrous M2. Deux cales de 1,5 mm, par exemple deux forets de 1,5 mm.
- Pour le travail à la maison : lime plate, scie à métaux avec deux lames fines, support de perceuse, forets de 2,5 et 3,4 mm, tarauds M3 et M6. Si l'atelier n'a pas fait le taraudage central : taraud H01 et foret de 8,0 mm.

<a name="montage"></a>

## Montage

Personne ne l'a encore fait : la durée n'est donc pas connue. La couronne doit reposer une semaine avant son dernier serrage ; l'essai de charge et la monture viennent seulement après. Travaillez sur un établi propre. Lisez chaque étape jusqu'au bout avant de la commencer.

> [!CAUTION]
> **Doigts coincés.** Il n'y a que 0,3 mm entre le berceau et les joues, et la vis d'altitude peut pousser avec environ 1000 N en usage normal (calculé). Ne mettez pas les doigts dans cet espace, ni dans la lumière en arc, ni dans les 3,5 mm entre le volant P02 et la tête du trépied. Tenez le berceau chaque fois que ses pivots ou la vis d'altitude ne sont pas en place : il tombe ou bascule tout seul.

**Trois règles**

- **Les rondelles de glissement (H04) ont du PTFE sur une seule face.** La face PTFE glisse, la face acier reste immobile. Le tableau plus bas donne le sens à chaque endroit.
- **Les rondelles ressort ont un petit bord et un grand bord.** Dans toutes les paires, sauf aux pivots, les **grands bords se touchent** et les petits bords sont vers l'extérieur. Aux pivots, les deux rondelles ressort sont **dans le même sens**, l'une dans l'autre, grand bord vers la joue.
- **Graissez seulement là où cette page le dit.** Jamais sur la feuille de PTFE H03, jamais sur les rondelles de glissement H04 : les freins glisseraient.

<img src="../../../upgrades/polar-base/pictures/section-pivot.png" width="900" alt="Coupes du pivot, du frein en arc et du moyeu, avec le sens de chaque rondelle ressort et de chaque rondelle de glissement">

<img src="../../../upgrades/polar-base/pictures/section-ring.png" width="900" alt="Coupes de la couronne d'azimut, de l'écrou d'azimut et de la vis d'azimut, avec le sens de chaque rondelle ressort et de chaque rondelle de glissement">

| Endroit | Face PTFE vers | Face acier contre |
|---|---|---|
| Pivot, rondelle intérieure, 20 × 36 | le berceau B04 | le lamage de la joue |
| Pivot, rondelle extérieure, 20 × 36 | la rondelle M18 | le lamage de la joue |
| Frein en arc, rondelle intérieure, 12 × 24 | la joue B03E | le berceau B04 |
| Frein en arc, rondelle extérieure, 12 × 24 | la joue B03E | la rondelle M12 |
| Couronne d'azimut, collerette 15 × 1 | le haut, la plaque B01 | la rondelle M8 |

| Graisse, un film mince | Frein-filet | Ni l'un ni l'autre |
|---|---|---|
| les deux vis M6 H16, la glissière en V de B01, le tourillon B07, les butées à aiguilles H09, **le filetage et le dessous de la tête de la vis du frein en arc** | vis des pivots, vis des pieds, écrou à encoches KM1, liaison A, écrou bas de la vis d'azimut, vis à ressorts de B08 ; vis de la couronne **seulement après une semaine** ; les six vis de la monture H23 | feuille de PTFE H03, toutes les rondelles H04, coussinets H14. **Pas de frein-filet sur la vis du frein en arc** |

### Étapes 1 à 5 : plaque, joues, berceau, pivots, frein

<img src="../../../upgrades/polar-base/pictures/steps-1.png" width="900" alt="Quatre dessins : joues et berceau sur la plaque retournée, empilage d'un pivot, empilage du frein en arc, mesure du frottement">

1. Faites d'abord le [travail à la maison](#travail-maison). Les goupilles H20 sont collées et sèches.
2. **Joues et berceau, tout à l'envers.** Les étapes 2, 3 et 4 se font ainsi.
   - Avant de retourner la plaque B02 : fixez l'attache de câble (H25) sur sa face supérieure, avec la M5x10 (H23), clé de 4 mm, dans le trou M5 au nord-est du grand alésage. Elle est pour le câble 12 V. Elle doit faire moins de 16 mm de haut : le berceau passe au-dessus. Plus tard, vous ne pouvez plus l'atteindre.
   - Enfoncez les coussinets H14 (16 × 18 × 10) dans les deux joues. Retournez B02, sa face inférieure en haut. Montez B03E et B03W dessous avec les dix vis M6x16 (H22) par le dessus, **sans les serrer**. Soutenez les deux joues avec des blocs de bois, pour que rien ne bascule. Le berceau descendra jusqu'à 65 mm plus bas que la joue est.
   - Posez les rondelles intérieures dans leurs lamages : 20 × 36 des deux côtés, 12 × 24 du côté est seulement. Contrôlez la face PTFE. Elles sont debout et ne doivent pas tomber. La graisse est interdite ici. Une solution, pas encore essayée : couvrez-les d'une bande de papier fin, fixée à la joue avec du ruban, en dehors du lamage.
   - Glissez le berceau B04 par le nord, **à l'envers lui aussi** : sa fourche vers le sud et vers le bas, sa face supérieure avec les trois goupilles vers le nord et vers le bas. Tirez ensuite le papier. Les trois rondelles doivent être encore dans leurs lamages.
3. **Pivots**, toujours à l'envers. Le dessin montre cette étape à l'endroit, seulement pour être plus lisible. De chaque côté, mesurez d'abord, montez ensuite :
   - Poussez la bague H11 (12 × 16 × 20) à travers le coussinet, jusque dans son logement du berceau. Ajoutez la rondelle extérieure H04, la rondelle M18 avec sa grande bague P12 à l'intérieur, la rondelle M12 et la vis M12x35. **Pas encore de rondelles ressort ni de cales.** Serrez à la main.
   - Mesurez l'espace libre entre la rondelle M18 et la rondelle M12. Le plan donne 3,70 mm.
   - **Épaisseur de cales = espace − 2,73 mm.** C'est normalement 2 × 0,5 mm. Corrigez avec les cales de 0,1 mm. Cela règle 3800 N dans les rondelles ressort.
   - Enlevez la vis. Ajoutez les deux rondelles ressort H08, grand bord vers la rondelle M18, puis les cales H13, la rondelle M12, et la vis avec du frein-filet : **25 N·m**, clé de 8 mm.
4. **Pieds**, toujours à l'envers : les têtes de vis sont en haut. Serrez les dix vis des pieds. Sortez-les **une par une**, mettez du frein-filet, remettez-les : **8 N·m**, clé de 5 mm. Plus tard, elles sont cachées : contrôlez chacune deux fois, et repérez-la à la peinture.
5. **Remettez maintenant la base à l'endroit**, sur sa plaque B02. Tenez le berceau : il bascule librement. Serrez le pincement de chaque coussinet (M4x16, clé de 3 mm) juste assez pour supprimer son jeu, environ 0,4 N·m.

   **Frein en arc**, côté est seulement. Regardez par la lumière en arc : la rondelle intérieure 12 × 24 doit être en face du trou M10 du berceau. Sinon, poussez-la avec une tige fine. Mesurez d'abord l'espace sous la tête, avec la rondelle de glissement et la rondelle M12, sans rondelles ressort ni cales. Le plan donne 4,20 mm.

   | Réglage | Télescope | Épaisseur de cales | Cales habituelles | Force | Couple de la vis |
   |---|---|---|---|---|---|
   | léger | jusqu'à 10 kg | espace − 3,70 mm | 0,5 | 1487 N | **7 N·m** |
   | lourd | 10 à 15 kg | espace − 3,20 mm | 0,5 + 0,5 | 3172 N | **10 N·m** |

   Montez ensuite : rondelle de glissement H04, rondelle M12, cales, deux rondelles ressort H07 grands bords l'un contre l'autre, vis épaulée H11 avec un **film mince de graisse sur le filetage et sous la tête**. Vissez-la jusqu'à sa butée franche avec la clé de 6 mm.

   Faites maintenant la [mesure du frottement](#frottement). Elle n'est possible qu'à ce moment. Puis :
   - Emmanchez le drapeau P03 sur la tête de la vis du frein, frein fermé. **La flèche montre la vis du pivot.** Le bras de butée est du côté vers lequel la vis s'ouvre. Une goutte de colle entre le drapeau et la tête, rien sur les rondelles ressort.
   - Ouvrez le frein jusqu'à ce que le bras touche la vis du pivot, puis refermez-le. La flèche doit revenir en face de la vis du pivot.

<a name="frottement"></a>

### Mesurer le frottement

Tous les chiffres pour 15 kg de cette page dépendent d'une valeur que personne ne connaît encore : le frottement des rondelles. Mesurez-le sur votre base.

1. **Bridez la plaque B02 sur l'établi.** Vous allez tirer jusqu'à 12 kg au bout d'une longue barre. **Le berceau lâche d'un coup :** pas de doigts entre le berceau et les joues, et pas de visage près du bout de la barre.
2. Vissez la barre d'acier sur la face supérieure du berceau, sur deux trous alignés, à 40 mm l'un de l'autre, avec des vis M5x30 par le dessous. Mettez trois rondelles M5 (3 mm) sous la barre à chaque vis : la barre doit passer au-dessus des petites goupilles. Le long bout va vers la fourche.
3. Faites un repère sur la barre **à 40 cm de l'axe des pivots**. C'est à 37,4 cm du premier des deux trous, le plus proche des pivots.
4. Frein fermé. Bougez quelques fois le berceau de butée à butée avec la barre, pour mettre les rondelles en place.
5. Accrochez le peson à bagages au repère. Tirez lentement, **à l'équerre de la barre**. Lisez la valeur au moment où le berceau **commence** à bouger.
6. Faites-le trois fois dans chaque sens. Prenez la moyenne de toutes les mesures : elle élimine le poids de la barre. Enlevez la barre.

| Frottement | 0,04 | 0,05 | **0,06** | 0,07 | 0,08 | 0,10 |
|---|---|---|---|---|---|---|
| Réglage léger, le peson indique | 3,7 kg | 4,5 kg | **5,3 kg** | 6,2 kg | 7,0 kg | 8,6 kg |
| Réglage lourd, le peson indique | 4,9 kg | 6,0 kg | **7,2 kg** | 8,3 kg | 9,5 kg | 11,7 kg |
| Course morte, altitude à 43°, frein ouvert | 1,3 minute d'arc | 1,5 | 1,8 | 2,1 | 2,4 | 2,9 |
| Glissement lent par nuit, 15 kg, réglage lourd, 65° | 1,6 minute d'arc | 1,4 | 1,1 | 0,9 | 0,8 | 0,5 |

Tout est calculé. Que faire :

| Vous lisez | Cela veut dire | Faites ceci |
|---|---|---|
| **Moins de 0,06** (moins de 5,3 kg en léger, moins de 7,2 kg en lourd) | Les freins tiennent moins que prévu | **N'utilisez pas cette base avec 15 kg.** Cherchez de la graisse sur les rondelles, une rondelle à l'envers, un frein qui n'est pas sur sa butée franche, trop peu de cales. Nettoyez à l'alcool, mesurez de nouveau les espaces, puis le frottement. S'il reste faible, limitez-vous à des télescopes de 10 kg ou moins, avec le réglage lourd |
| 0,06 à 0,07 | Comme prévu | 15 kg jusqu'à environ 55° de latitude, environ 14 kg à 65° |
| 0,07 à 0,10 | La base tient mieux. La course morte est plus grande | 15 kg sont alors possibles sur toute la plage, par calcul. Arrivez toujours sur la cible du même côté |
| **Plus de 0,10** (plus de 8,6 kg en léger, plus de 11,7 kg en lourd) | Quelque chose frotte, ou les rondelles ressort appuient trop | Desserrez un peu le pincement des coussinets et mesurez de nouveau. Cherchez une rondelle à l'envers, une bavure, de la saleté, trop de cales. Ne continuez pas avant d'avoir trouvé : les volants et les moteurs seraient trop faibles |

Les limites de la monture elle-même restent les mêmes, quoi que vous mesuriez : 10,7 kg à 48°, 9,8 kg à 43°, 8,7 kg à 35°, 8,2 kg à 30°, 7,5 kg à 20°.

Notez la valeur. C'est la chose la plus utile que vous puissiez [nous dire](#retour).

### Étapes 6 à 10 : couronne, liaison A, jambe de force

<img src="../../../upgrades/polar-base/pictures/steps-2.png" width="900" alt="Quatre dessins : couronne d'azimut, liaison A, jambe de force sur l'établi, jambe de force entre les joues">

6. **Couronne d'azimut.** Emmanchez le roulement H02 sur le téton de B01, à la main, en appuyant sur sa bague intérieure. Posez la feuille de PTFE H03, sèche, sur B01, trous en face, sans pli. Posez la partie supérieure. Laissez dépasser la moitié de B01 du bord de l'établi, pour atteindre les vis par le dessous. Sur chacune des quatre vis M6x20 (H22), par le dessous : deux rondelles ressort H05 sur une petite bague P12, rondelle M6, rondelle M8, puis la collerette H04, face PTFE grise vers le haut. Une bague mince P12 (7,9 × 6,1 × 2,0) centre la rondelle M8 et la collerette. Tournez la fente de la collerette vers la lumière de B01. Clé de 4 mm. Vissez jusqu'à ce que les rondelles ressort touchent juste, puis **un demi-tour de plus** (0,49 mm, 950 N).
   - **Après une semaine, avant l'essai de charge et avant de monter la monture, réglez de nouveau les quatre vis** à partir du point où les rondelles ressort touchent, cette fois avec du frein-filet, l'une après l'autre. Télescope et trépied démontés. La feuille de PTFE flue : 0,05 mm de moins font 9 % de force en moins. Si une rondelle ressort manque ou casse, la couronne s'ouvre tout de suite sous la charge.
   - Aucune tête ne doit dépasser de la face inférieure de B01.
7. **Liaison A.** Graissez l'extérieur du tourillon B07. Glissez-le dans la fourche du berceau, méplat en haut, **son côté court (13 mm depuis la vis) vers l'ouest**, son côté long (14,5 mm) vers l'est. Mettez du frein-filet dans son taraudage. Vissez ensuite la M6x100 (H16) par le dessus jusqu'à ce que sa tête porte sur le méplat. Mettez deux écrous M6 (H17) sur le bout libre, en bas, et bloquez-les l'un contre l'autre. Tournez l'écrou du **haut** avec la clé plate de 10 mm à **6 N·m**, **dans le sens inverse des aiguilles d'une montre, vu de dessous** : l'autre sens dévisse la vis. Enlevez les écrous. Mettez ensuite 3 mm de fil de cuivre et une vis sans tête M4x6 (H21) dans chacun des deux petits trous du dessus, clé de 2 mm, 0,2 N·m. Faites-le maintenant : plus tard, le moyeu gêne.
8. **Jambe de force, sur l'établi.** Sur le moyeu B06, en montant depuis sa collerette : rondelle AS, butée à aiguilles, rondelle AS, traverse B05 **avec son lamage en bas, vers la collerette**, rondelle AS, butée à aiguilles, rondelle AS, deux rondelles ressort H07 grands bords l'un contre l'autre, écrou à encoches KM1. Tenez le moyeu par son bout de 16 mm dans les mordaches tendres : il n'a pas de méplat. Tournez l'écrou à encoches jusqu'à ce que les rondelles ressort touchent, puis **115° de plus** (environ 3 N·m, 1200 N), avec du frein-filet. Posez la bague de serrage H19 sur le bout fin, sans la serrer.
   - **Regardez la traverse avant que le frein-filet ne prenne.** Dans la base, son lamage est en bas, ses deux coins coupés sont au sud et son alésage est du côté est. Dans l'autre sens, elle se monte aussi, mais le moteur d'altitude ne va plus, et le télescope peut toucher un coin.
   - Emmanchez le volant P01 par le bas, avec ses trois écrous M4 et ses trois vis sans tête M4x6 (clé de 2 mm, 0,3 N·m, chacune à son tour). **Il doit tourner rond, but : 0,1 mm.** Prenez un comparateur ou un crayon fixe.
   - **Si vous voulez des moteurs un jour, essayez maintenant la courroie de 200 mm, une petite poulie et un moteur sur ce volant.** Le moteur n'a que 0,3 mm de course en réserve, et plus tard le volant ne sort plus sans la jambe de force.
9. **Jambe de force dans la base, en dessous de 50° de latitude.** À 65°, la bague de serrage touche le berceau. Vissez le moyeu sur la vis d'altitude graissée et faites basculer la traverse entre les joues. Montez les deux vis à bout conique H15 par l'extérieur, clé de 4 mm. **L'espace entre la traverse et la joue doit être le même à gauche et à droite, environ 1 mm :** vissez les deux vis autant l'une que l'autre, puis serrez-les à **2,5 N·m**. Une traverse décalée d'un côté pousse sur la vis d'altitude. Tenez la clé et serrez chaque écrou à **10 N·m**, clé plate de 13 mm. La traverse doit basculer librement, sans jeu.
10. **Serrez la bague H19**, clé de 2,5 mm, un peu de graisse sur son filetage, jusqu'à sentir un léger frottement au volant (environ 0,05 N·m). **Ne laissez jamais cette bague desserrée :** les quatre doigts du moyeu porteraient alors la charge, et ils sont trop faibles pour cela.

### Étapes 11 à 15 : vis d'azimut, monture, premier essai

<img src="../../../upgrades/polar-base/pictures/steps-3.png" width="900" alt="Quatre dessins : écrou d'azimut, vis d'azimut, monture à 20 degrés de latitude, échelle de latitude. Dans le deuxième, la joue ouest n'est pas dessinée, et les pièces de devant sont dessinées en avant de leur vraie place">

11. **Écrou d'azimut.** Mettez un film mince de graisse sur la glissière en V de B01. Posez-y B08, côté plat vers le sud. Par le dessous : rondelle 18 × 1,6, deux rondelles ressort H05 sur une petite bague P12, la vis M6x12 (H22). Vissez jusqu'à ce que les rondelles ressort touchent, puis **un demi-tour de plus** (950 N), frein-filet.
12. **Vis d'azimut**, par l'ouest. Sur la vis M6x90 (H16) : rondelle M6, butée à billes H10. Poussez le coussinet H14 (6 × 8 × 10) dans la rainure de B02 **par le côté**, depuis l'ouest : la joue ouest couvre la rainure. Passez la vis à travers. Puis, à l'intérieur : butée à billes H10, rondelle M6, deux rondelles ressort H06 grands bords l'un contre l'autre, rondelle M6, le volant P02 avec son écrou M6 (H17), l'écrou bas. Continuez à visser la vis à travers B08.
    - Tenez la tête de la vis avec la clé plate normale de 10 mm. Tournez le volant jusqu'à ce que les rondelles ressort touchent, puis **0,41 mm de plus**, environ 150° (600 N). Bloquez avec l'écrou bas, clé plate mince de 10 mm, frein-filet. Tenez le volant à la main : son écrou est à l'intérieur.
    - Serrez la vis de pincement M3x10 de B08 (H23), clé de 2,5 mm, jusqu'à sentir un léger frottement (0,05 N·m). Ne la forcez pas.
    - Les deux butées à billes appuient sur B02 seulement. Elles ne doivent pas toucher la joue ouest.
    - Glissez le capot P07 par le sud, tenu haut, puis descendez-le.
13. **Monture : pas encore.** Faites d'abord les étapes 14 et 15 : les contrôles, la semaine de repos, les vis de la couronne et l'essai de charge. Voyez ensuite [Monter la monture](#monture).
14. **Échelle de latitude.** La [feuille de l'échelle en papier](../../../upgrades/polar-base/pictures/latitude-scale.pdf) montre sa place à l'échelle 1:1. Collez l'échelle en papier sur P10, et P10 sur l'extérieur de la joue ouest avec du ruban double face : à 2 mm au-dessus de la plaque B02 et à 3,7 mm du lamage rond, le chiffre 20 vers le sud. Emmanchez l'aiguille P11 sur la tête de la vis du pivot ouest. Descendez avec le volant d'altitude **jusqu'à la butée basse** (19,7°) et réglez l'aiguille juste avant le trait 20. Ne prenez pas une application de niveau pour cela : elle se trompe si la base n'est pas de niveau.
15. **Premier essai :** voir la section suivante.

<a name="controles"></a>

## Premiers contrôles, sans télescope

- [ ] Les dix vis des pieds sont repérées à la peinture. Vis des pivots et écrous des vis à bout conique serrés
- [ ] Frein fermé : la flèche est à moins de 5° de la vis du pivot, et la clé ne bouge pas à deux doigts
- [ ] Frein ouvert : le bras de butée touche la vis du pivot. Il ne la dépasse jamais
- [ ] Altitude de 20 à 65° et retour, puis azimut de butée à butée et retour, lentement : rien ne frotte, aucun point dur, le même léger frottement partout
- [ ] Prenez le berceau et secouez-le, frein fermé : pas de jeu, pas de claquement
- [ ] Une règle sur la face inférieure de B01 : aucune tête de vis ne dépasse
- [ ] **Une semaine de repos** depuis l'étape 6. Ensuite, vis de la couronne réglées de nouveau, avec du frein-filet, trépied démonté
- [ ] **Essai de charge, seulement après cette semaine et avant de monter la monture :** elle ne doit jamais porter ce poids. Base [sur son trépied](#trepied), au-dessus d'un sol mou, **personne en dessous**, **frein en arc fermé**. Vissez une plaque ou une barre solide sur les six trous de monture du berceau B04, avec des vis M5 par le dessous et des écrous. Elle ne doit pas appuyer sur les trois goupilles : mettez des rondelles dessous, comme pour l'essai de frottement. Fixez dessus **1,5 fois le poids de votre télescope**, pour que rien ne puisse glisser. Parcourez lentement toute la course. Enlevez ensuite le poids et regardez de nouveau chaque vis

**Cet essai de charge est plus faible que l'usage réel.** Un poids sur le berceau est presque au-dessus des pivots. Par calcul, il donne à l'axe d'altitude un cinquième, ou moins, du moment d'un vrai télescope dans une rafale. Demandez un essai plus sévère à la personne qui vérifie la conception. Prenez aussi les premières nuits pour un essai : restez à côté de la base, et tenez le tube quand vous changez quelque chose.

Si quelque chose claque, glisse ou bouge tout seul, arrêtez. Enlevez la charge avant de chercher la cause.

<a name="trepied"></a>

## Fixer la base sur le trépied

1. **Un pied du trépied vers le pôle.** La monture penche de ce côté. Le guide du futur kit Contrepoids demandera le même pied : contrepoids monté et télescope démonté, une poussée d'environ 7 N (0,7 kg) au bout de sa barre peut renverser un trépied léger (calculé).
2. **En dessous de 30° de latitude, prenez une rallonge de colonne,** pour que le contrepoids reste loin des pieds. Sans contrepoids, vérifiez à la main que ni la monture ni le télescope ne peuvent toucher un pied.
3. Écartez les pieds à fond, **et sortez-les : n'utilisez jamais cette monture sur des pieds rentrés**, ils sont alors trop près les uns des autres. Mettez la tête du trépied à peu près de niveau : si elle penche, bouger un axe bouge aussi un peu l'autre.
4. Posez la base sur le trépied, large languette de B01 vers le sud. Serrez la vis centrale 3/8" **avec une clé**, environ 12 N·m. Ajoutez les **trois vis M6** du cercle de 60 mm chaque fois que votre trépied a les trous, 8 N·m chacune. Mettez-les toujours au-dessus de 10 kg : la vis centrale seule ne suffit pas à 15 kg.
5. **Aucune vis ne doit entrer de plus de 15 mm dans la plaque B01.** Une vis plus longue soulève la plaque du dessus. Les trois vis M6 ont besoin d'**au moins 9 mm** de filet dans cette plaque, sinon le taraudage en aluminium peut s'arracher.
6. Regardez sous le volant d'azimut P02, du côté sud-ouest : il doit tourner librement au-dessus de la tête du trépied. Sur une tête large et plate, vous n'atteignez qu'une petite partie de son bord : tournez par petits coups.

<a name="renversement"></a>

### Contrôle du renversement

Sans contrepoids, le télescope pend d'un côté du trépied. Ce tableau donne la poussée de côté, à la hauteur du télescope, qui soulève un pied. Elle est calculée pour 48° de latitude, sur un sol dur et de niveau, avec un pied vers le pôle et le télescope à la pire place. Les trépieds sont des exemples : mesurez le vôtre.

| Trépied, cercle qui passe par ses trois pieds | Télescope de 9,5 kg, court et près de la platine | Télescope de 10,7 kg, centre de gravité à 20 cm de la platine |
|---|---|---|
| Trépied large en acier, 1100 mm | 43 N (4,4 kg) | 36 N (3,7 kg) |
| Trépied léger en carbone, 950 mm | 24 N (2,4 kg) | **15 N (1,5 kg)** |
| Trépied photo, 800 mm | 16 N (1,6 kg) | **7 N (0,7 kg)** |
| Trépied léger, pieds rentrés, 560 mm | 8 N (0,8 kg) | **se renverse tout seul** |

Une rafale de 30 km/h pousse déjà avec environ 13 à 20 N. L'[essai de charge](#controles) ne montre pas ce danger, car son poids est presque au-dessus du trépied.

1. Faites ce contrôle une fois la monture en place, avec votre vrai télescope. Une personne tient le télescope pendant tout le contrôle.
2. Tournez le télescope sur le côté, d'abord à l'est, puis à l'ouest. Tenez-le toujours.
3. L'autre personne le tire doucement de côté avec le peson, à la hauteur du tube, vers l'extérieur, entre deux pieds.
4. **Arrêtez dès qu'un pied devient léger.** Si cela arrive en dessous de 3 kg (30 N), n'utilisez pas ce trépied tel quel. Ces 3 kg sont notre choix, pas la règle d'une norme.
5. Prenez alors un trépied plus large ou plus lourd, suspendez un poids sous son centre, ou mettez un contrepoids sur la monture. Refaites le contrôle.

Avec un trépied EQ5 ou EQ6, montez d'abord l'[adaptateur](options.fr.md#adaptateur).

<a name="monture"></a>

## Monter la monture

Seulement après la semaine de repos et l'essai de charge. Télescope démonté, alimentation débranchée.

1. Enlevez la plaque Vixen de la bride de la monture. Gardez-la avec ses vis.
2. Descendez la base **jusqu'à 20° de latitude**, à la main. À la main, il y a alors 70 mm libres sous les six vis. Avec le kit moteurs, 46 mm ou plus. À 48° avec le kit, il n'y a que 22 mm : trop peu pour la clé.
3. **Dans quel sens :** plaque inférieure de la monture vers le sol, platine en haut. La prise d'alimentation est alors du côté **ouest**. Avec la nouvelle bride, le côté gravé `BAS` est en bas. Les six trous vont aussi après un demi-tour : ce sens est faux.
4. Posez la bride entre les trois goupilles du berceau. Une deuxième personne tient la monture.
5. Six vis M5x16 (H23) par le dessous, clé Allen coudée de 4 mm, en croix, **5,5 N·m**, avec du frein-filet moyen et un repère de peinture sur chaque tête : ces six vis portent toute la monture. (Les quatre M5x12 du kit Alimentation n'ont que 4 N·m : elles ont une tête bombée, qui tient moins.) Les six vis entrent de 6,5 mm dans la bride. **N'en mettez jamais de plus longues :** il reste moins de 1 mm de métal à côté d'un des trous.
6. Nouvelle bride : faites passer le câble XT60 par le côté nord-ouest, pas tout droit vers le bas. Parcourez toute la course de la base en regardant le câble.
7. Remontez la latitude. De 20 à 48°, c'est environ 40 tours de volant.

<a name="mise-en-station"></a>

## Mise en station à la main

Il vous faut un moyen de mesurer l'erreur : une caméra avec le Three Point Polar Alignment de N.I.N.A., ou tout autre outil qui montre l'erreur en minutes d'arc. Télescope monté, équilibré en DEC, tube tenu à la main quand vous allumez la monture.

<img src="../../../upgrades/polar-base/pictures/brake-arrow.png" width="820" alt="Frein en arc fermé : la flèche rouge montre la vis du pivot. Frein en arc ouvert : le bras de butée touche la vis du pivot">

**Le frein en arc et sa flèche rouge.** Le frein est du côté est.

- **Fermé :** la flèche montre la vis du pivot.
- **Ouvert :** le bras de butée touche la vis du pivot. Ne tournez pas plus loin : le bras est seulement imprimé.
- Un frein ouvert ne laisse pas tomber le télescope : la vis d'altitude le tient. Mais si vous l'oubliez, un télescope de 15 kg peut glisser de 1,5 à 1,9 minute d'arc en une nuit, un de 9,5 kg de 0,25 à 0,5.
- **N'enlevez jamais la vis du frein avec le télescope monté.** C'est aussi la butée d'altitude.

**Réglage léger ou lourd ?** Léger jusqu'à 10 kg, lourd de 10 à 15 kg. Avec le réglage léger, vous pouvez laisser le frein toujours fermé : l'ouvrir ne gagne qu'environ 0,3 minute d'arc, et vous ne pouvez pas oublier de le refermer. Avec le réglage lourd, ouvrez-le pour la partie fine.

### Réglage grossier

1. Pointez la base à peu près vers le nord, un pied vers le pôle. Réglez la latitude sur l'échelle.
2. Frein fermé. Tournez les deux volants jusqu'à une erreur inférieure à environ 10 minutes d'arc.

### Réglage fin

3. Réglage lourd : **ouvrez le frein en arc.** Clé de 6 mm, tournez en arrière jusqu'à ce que le bras de butée touche la vis du pivot, 0,83 tour. Un quart de tour ne suffit pas : la flèche est déjà à l'équerre, mais les rondelles ressort appuient encore.
4. **Altitude : arrivez sur la cible en relevant le pôle.** Vu de dessous, tournez le volant dans le sens des aiguilles d'une montre. Si vous allez trop loin, revenez d'**au moins un demi-tour**, puis remontez. Un creux pour le doigt fait environ 2 minutes d'arc.
5. **Azimut : pareil.** Choisissez un sens et finissez toujours dans ce sens.
6. **Laissez les vis se détendre.** Tournez le volant d'altitude d'environ 8° en arrière et le volant d'azimut de 8 à 10°, jusqu'à ce qu'ils soient légers. Le télescope ne bouge pas : c'est la moitié de la course morte.
7. **Refermez le frein**, si vous l'avez ouvert : un seul serrage lent jusqu'à la butée franche, **10 N·m** en lourd, 7 N·m en léger. La flèche doit de nouveau montrer la vis du pivot, à 5° près. Pendant que vous serrez, le pôle descend de 0,8 minute d'arc au plus, et 0,6 au plus peut rester.
8. Mesurez de nouveau. Si l'erreur est plus grande que ce que vous acceptez, notez-la, ouvrez le frein, visez plus haut de cette valeur, et refermez-le. **Ne corrigez pas avec le frein fermé :** la course morte y est plus grande.

Si la flèche s'arrête à plus de 5°, le frein n'est **pas** fermé. Nettoyez le filetage et mettez-y un film mince de graisse. Ne serrez pas plus fort.

Ne réglez pas par vent fort. Le calcul va jusqu'à des rafales de 30 km/h.

**Passer de léger à lourd, ou l'inverse :** télescope démonté. Allez au bout de la course, côté 65°, et soutenez le berceau. Enlevez la vis du frein, ajoutez ou retirez une cale de 0,5 mm, refermez au couple prévu. Regardez la flèche. Si elle a bougé, décollez P03 et recollez-le.

<a name="kit-moteurs"></a>

## Kit moteurs

Le kit tourne les deux mêmes vis. Une courroie par axe va du moteur directement à la vis. Rien n'est réusiné, et aucune vis qui porte la charge ne s'enlève. Les volants servent toujours quand le courant est coupé.

**Le [firmware](firmware/README.fr.md) de ces deux moteurs est écrit, mais il n'a jamais tourné sur une vraie carte.** Il a des limites logicielles, qui ne sont justes que si vous lui dites où est la base. Trois **fins de course** (de petits interrupteurs à levier) sont donc censés couper le 12 V des deux moteurs avant la butée en métal. Ils sont calculés, jamais essayés. Ils ne remplacent ni l'interrupteur général, ni quelqu'un à côté de la base. Lisez le [guide de la commande](controller.fr.md) avant d'acheter quoi que ce soit : carte, boîtier, câblage, courants, réglages.

<img src="../../../upgrades/polar-base/pictures/overview-motors.png" width="820" alt="La base avec le kit moteurs et ses fins de course, vue du sud-ouest, avec le numéro de chaque pièce">

<img src="../../../upgrades/polar-base/pictures/belts.png" width="820" alt="Les deux courroies seules : courroie de 200 mm du moteur d'altitude au volant P01, courroie de 180 mm du moteur d'azimut à la poulie P04">

| | Altitude | Azimut |
|---|---|---|
| Grande poulie | le volant P01, 90 dents | P04, 48 dents, sur la tête de la vis d'azimut |
| Petite poulie K02 | 20 dents | 20 dents |
| Courroie fermée K04, largeur 6 mm | **200 mm** | **180 mm** |
| Rapport | 4,5 | 2,4 |
| Un tour de moteur, au télescope | environ 9 minutes d'arc | environ 16 minutes d'arc |
| Traction au peson à bagages | **2,8 kg** | **2,8 kg** |
| Son du brin libre de la courroie | 719 Hz, trop court pour être sûr | 373 Hz |

**La courroie ne supprime pas la course morte.** Elle ajoute 0,13 minute d'arc au plus et n'enlève rien : le frottement et le métal sont les mêmes qu'à la main. Avec les moteurs aussi, vous finissez du même côté.

<a name="preparer-fins-de-course"></a>

### Préparer les fins de course

Sur l'établi, avant de poser le kit.

<img src="../../../upgrades/polar-base/pictures/end-switches.png" width="900" alt="À gauche : la came P18 sur la vis du pivot ouest et le fin de course d'altitude sur le capot P05. À droite : le bloc P15 sur la joue est, avec les fins de course du côté plus et du côté moins de l'azimut, la barrette à écrous P16 et le patin P17">

1. **Repérez les bornes** COM, NC et NO de chaque fin de course au multimètre. Ne vous fiez pas à notre dessin.
2. **Pliez, puis soudez.** Pliez d'abord une seule fois les bornes de AZ+ et de AZ− comme sur l'image, avec une petite pince, tout près du corps : droites, elles passent trop près du télescope et du volant d'altitude. Coupez la borne inutilisée de AZ− (NC). Soudez ensuite deux câbles de 0,6 m, 2 × 0,25 mm², chacun avec une fiche en ligne. Câble ouest : ALT, sur COM et **NC**. Câble est : AZ− sur COM et **NO**, en série avec AZ+ sur COM et **NC**. Gaine thermorétractable avec colle sur chaque borne, même inutilisée : elle peut porter 12 V.
   - **AZ− est sous le volant d'altitude, avec environ 2 mm de place seulement.** Soudez ses fils par le dessous ou vers le sud. Rien ne doit dépasser de plus de 1 mm au-dessus de la borne nue.
3. **Câble du boîtier.** Il part de la fiche END et se sépare en deux branches, une pour chaque fiche en ligne. Les branches sont **en série** : de END, broche 1, par la branche est, puis par la branche ouest, et retour à END, broche 2. Il reste environ 1,8 m des 3 m de câble : choisissez les longueurs sur votre trépied, avec des boucles pour toute la course. Les moitiés de fiche aux contacts protégés (femelles) vont sur ce câble, car il porte 12 V.
4. **ALT sur P05 :** deux M2x10 avec écrous, têtes à l'extérieur, sans serrer.
5. **AZ+ sous P15 :** deux M2x12 avec écrous, têtes en haut, sans serrer.
6. **AZ− sur la face sud de P15 :** d'abord les deux écrous M3 des vis de serrage dans leurs logements de P15. Engagez-y les deux M3x12 de deux tours : cela tient les écrous, et aucune vis ne dépasse à l'intérieur. Puis deux écrous M2 dans la barrette P16, la barrette dans P15 par le dessus, deux M2x12, sans serrer. Vissez ensuite une autre M2x12 dans le petit trou sous le fin de course, jusqu'à ce qu'il reste **6 mm** entre P15 et sa tête. Elle retient le levier quand le galet est tombé.
7. **Hauteur de AZ−.** Poussez d'abord le fin de course à fond vers l'ouest. Posez P15 au **bord d'une table** : sa paroi sur les deux cales de 1,5 mm avec 3 ou 4 feuilles de papier, le reste dans le vide devant le bord. Mettez les cales côte à côte, à environ 6 mm l'une de l'autre, pour que P15 soit bien droit et ne bascule pas. Descendez le fin de course jusqu'à ce que son contact se ferme (bip). Serrez légèrement. **Tracez un trait de crayon fin sur P15 le long du bord supérieur du fin de course,** à son bout est, là où P15 est plus haut : ce trait sert pour le réglage.
8. Faites maintenant la [première mise sous tension](controller.fr.md#premiere-mise-sous-tension), moteurs et fins de course sur la table.

<a name="pose-kit"></a>

### Poser le kit

Télescope et contrepoids démontés, 12 V et USB débranchés. La monture peut rester en place. **Les courroies et les poulies coincent les doigts :** personne ne tourne un volant quand vous avez la main sur une courroie, et le 12 V reste débranché tant que les deux capots P05 et P06 ne sont pas montés et que les fins de course ne sont pas réglés.

<img src="../../../upgrades/polar-base/pictures/kit-steps.png" width="900" alt="Huit dessins : moteur d'azimut par le dessus, courroie et poulie P04 par l'ouest, moteur d'altitude par le dessus, courroie d'altitude par le dessous, crochet de tension, capots de courroie, came P18, bloc P15">

1. **Sur l'établi :** enfilez les poulies K02 sur les deux axes, moyeu vers le moteur. **24,5 mm de la face du moteur à la face extérieure de la poulie**, pareil sur les deux : prenez le pied à coulisse. Une vis sans tête sur le méplat de l'axe.
2. Descendez la base **jusqu'à sa butée basse** (19,7°). À 20,5°, le passage de l'étape suivante est déjà fermé. Depuis 48°, c'est environ 40 tours.
3. **Moteur d'azimut**, avant le moteur d'altitude. Poulie vers l'ouest, fiche vers le nord. Descendez-le par le dessus entre les joues, à 20 mm de la joue ouest. En bas, avancez de 7 mm vers le sud, descendez de 16 mm dans la rainure, puis poussez vers l'ouest dans son logement. Deux M3x16 avec petites rondelles par l'ouest, clé de 2,5 mm, à la main.
4. **Poulie d'azimut P04**, avec la courroie de 180 mm déjà autour. Poussez le moteur vers la vis d'azimut. Passez la courroie autour de la petite poulie et emmanchez P04 sur la tête de la vis. Serrez ses trois M3x6 (clé de 1,5 mm, 0,2 N·m) chacune à son tour, jusqu'à ce que P04 tourne rond : but 0,1 mm.
5. **Tension de la courroie d'azimut.** Passez le crochet P08 sur le flasque extérieur de la petite poulie, côté plat vers la grande poulie. Attachez-y le peson à bagages avec la ficelle. Tirez à l'opposé de la vis d'azimut, dans l'alignement de la courroie ou jusqu'à 20° plus raide. Plus à plat, la ficelle touche la vis du pivot. Tournez le volant d'un tour complet et trouvez l'endroit où la courroie est la plus tendue. Là, tirez **2,8 kg** et serrez les deux vis du moteur à **0,5 N·m** : il n'y a que 3,5 mm de filetage dans le moteur. Contrôlez le son un demi-tour plus loin.
6. Capot P05, avec le fin de course ALT dessus : M3x16 au bout sud, M3x8 au bout nord.
7. **Moteur d'altitude**, par le dessus, le long de la vis. Poulie vers le bas à travers la lumière de la traverse, fiche vers l'ouest. Deux vis avec petites rondelles par le dessous, du côté ouest de la traverse : **M3x16 au sud, M3x12 au nord**. Clé de 2,5 mm, à la main.
8. **Courroie d'altitude.** Poussez le moteur vers le volant. Passez d'abord la courroie de 200 mm autour de la petite poulie. Puis **faites-la rouler sur P01** : tournez le volant et guidez la courroie par-dessus son bord inférieur, depuis le côté est. Ne prenez pas de tournevis. Le moteur a 2,4 mm de course et la courroie en demande 2,1 : si elle ne passe pas, essayez une autre courroie.
9. Vérifiez que P01 tourne toujours rond (0,1 mm). Sinon, corrigez avec ses trois M4x6.
10. **Tension de la courroie d'altitude**, comme à l'étape 5, **entre 20 et 30° de latitude seulement**. Tournez le crochet de **15 à 20° à partir de l'ouest franc, vers le sud**. À 10°, il touche la joue ; à 25°, il gêne la clé. Tirez 2,8 kg à l'endroit le plus tendu, serrez à 0,5 N·m.
11. Capot P06 : par le sud, 4,5 mm trop bas, puis vers le haut. Deux M3x8.
12. **Came P18.** Lisez la latitude sur l'aiguille P11 et notez-la. Enlevez ensuite P11 et gardez-la. Mettez un écrou M3 dans P18 et poussez P18 à fond sur la tête ronde de la vis du pivot ouest. Tournez-la jusqu'à ce que son aiguille montre la même latitude sur l'échelle. M3x12 par le dessus, clé de 2,5 mm, légèrement : la came ne doit pas tourner toute seule. Vous la serrez à la fin du réglage.
13. **Bloc P15,** après la courroie d'altitude : il gêne son passage.
    - Montez la base à **45° de latitude ou plus**, azimut au milieu. Plus bas, le volant d'altitude gêne.
    - L'élastique de la première mise sous tension est-il enlevé ?
    - Collez le patin P17 sur la face extérieure de la joue est avec un petit morceau de ruban double face mince : son bout sud au bord sud de la joue, son dessous 1 mm au-dessus de la plaque B02. Rien d'autre ne le tient avant le serrage des vis.
    - Glissez P15 par le sud sur le bord de la joue et sur le patin, jusqu'à ce que sa paroi touche le bord. En même temps, poussez du doigt le levier de AZ− vers le haut (environ 1,4 mm), pour que son galet monte sur B01.
    - Posez les deux cales de 1,5 mm sur B01, à environ 6 mm l'une de l'autre, **sans** le papier, et appuyez la paroi de P15 dessus. Il doit être bien droit.
    - Serrez les deux M3x12 chacune à son tour, clé de 2,5 mm : jusqu'à ce que le patin touche, **puis un demi-tour, pas plus**. Un serrage plus fort peut casser P15 (calculé). Retirez les cales.
14. **Réglez les quatre bouts :** voir [Régler les fins de course](controller.fr.md#regler-fins-de-course). Sans cela, les fins de course ne protègent rien.
15. **Câbles.** Laissez une boucle pour toute la course. La fiche du moteur d'altitude et son coude peuvent dépasser de **10 mm au plus** : attachez le câble vers le bas, le long du moteur. Au-delà, le télescope peut la toucher au-dessus d'environ 52° de latitude. Attachez les câbles des fins de course aux fentes de P05 et de P15, puis tout droit vers le bas à l'extérieur de B01, pas par le bout nord. Tournez ensuite le volant d'altitude d'un tour complet à 20, 25, 30 et 48° de latitude : **il ne doit toucher aucun fil de AZ−**. Un fil usé à cet endroit peut contourner ce fin de course, et l'essai du soir ne le voit pas.
16. **Réglez le zéro à la main, avant le premier mouvement.** Le [guide de la commande](controller.fr.md#limites-de-course) dit comment compter les tours. Avec les moteurs, la course est plus courte : les fins de course s'ouvrent vers 20,4 et 64,7°, et vers −7,6 et +7,8°. Ensuite, avant de monter le télescope et dans cet ordre : les essais 1 et 2 de l'[essai sous tension](controller.fr.md#essai-fins-de-course), la [vérification du sens](controller.fr.md#verifier-le-sens), et l'essai 3.

**Si vous démontez le kit un jour :** P05, P15 et P18 s'enlèvent aussi, et l'aiguille P11 reprend sa place.

### Limites des moteurs

> [!WARNING]
> **Un moteur qui arrive en butée est assez fort pour faire des dégâts.** Les fins de course sont censés l'arrêter avant, mais ils n'ont jamais été essayés. À 1,4 A, le moteur d'altitude peut pousser avec 2540 à 3320 N, et la jambe de force est calculée pour 3000 N. Le moteur d'azimut peut pousser avec 1360 à 1770 N, et l'écrou B08 se soulève déjà vers 550 N. Restez à côté de la base, une main sur l'interrupteur général.
>
> **Les butées sont des vis qui tiennent aussi la base :** les quatre vis de la couronne en azimut, la vis du frein en arc en altitude. Un seul blocage ne devrait pas les casser, mais la marge est petite et rien n'est calculé pour plusieurs blocages. Après un blocage, démontez le télescope et mettez des vis neuves avant de continuer.

- **Jusqu'à 10 kg, réglage léger :** 1,0 A efficace, marge de 1,29 avec un moteur de 1,5 A.
- **10 à 15 kg, réglage lourd :** 1,4 A efficace **et le ventilateur**, marge de 1,43. HEMY s'arrête elle-même vers 10,7 kg, vous ne devriez donc pas avoir besoin de ce réglage : à 1,0 A, un blocage charge les butées d'environ un tiers de moins. Bougez l'altitude avec le frein en arc ouvert quand vous le pouvez : la courroie tire alors 21 N au lieu de 28.
- **Azimut :** 1,0 A suffit seulement tant que le frottement est proche de 0,06 (marge de 1,43). À 0,10, la marge n'est que de 1,04 : mettez 1,4 A sur cet axe si vous avez mesuré un frottement élevé, ou si le moteur perd des pas par une nuit froide.
- Avec un moteur de 1,7 A, les marges sont plus faibles : 1,13 à 1,0 A. Mettez 1,1 A.
- La courroie peut être molle à un endroit de chaque tour, car un volant imprimé n'est jamais parfaitement rond. Cela ne gêne pas la visée.
- **À 65°, la courroie d'altitude n'est qu'à 0,09 mm de l'espace du télescope.** **Avec le télescope monté, n'allez jamais au-delà de 65°.** Seuls le réglage et les essais des fins de course vont plus loin, télescope démonté.
- **Pour changer une courroie : télescope et contrepoids démontés, 12 V et USB débranchés.** Altitude : P06 enlevé, moteur desserré, courroie par le bas. Azimut : P05 enlevé, moteur desserré, P04 sortie avec sa courroie. Avec les deux moteurs en place, changez la courroie d'azimut à 30° ou plus : plus bas, les deux moteurs se touchent. Réglez la tension de la courroie d'altitude entre 20 et 30°, comme à l'étape 10. Pour la courroie d'altitude, enlevez aussi P15. **Après la courroie d'altitude (P15 enlevé), réglez de nouveau AZ+ et AZ−. Après la courroie d'azimut (P05 enlevé), réglez de nouveau les deux bouts de l'altitude.** Refaites ensuite les essais 1 et 2 de l'[essai sous tension](controller.fr.md#essai-fins-de-course).

<a name="entretien"></a>

## Entretien

Une fois par saison, télescope démonté :

- [ ] Les deux volants ont le même léger frottement que le premier jour. Sinon, resserrez un peu la bague de serrage H19 ou la vis de pincement de B08
- [ ] Vis sans tête de P01 et P04, vis à bout conique H15 et leurs écrous, pincement des coussinets
- [ ] Vis de la couronne : les rondelles ressort appuient toujours
- [ ] P01 et P04 tournent rond, les deux courroies sont entières et tendues, aucune fissure dans une pièce imprimée
- [ ] Fins de course : le contact s'ouvre aux quatre bouts, et les tours jusqu'au métal sont toujours les valeurs que vous avez notées. Aucun trait de peinture n'est coupé (P18, P15, vis M2), et les leviers bougent librement. Si P15 est desserré : ouvrez ses deux vis, refermez-les jusqu'à ce que le patin touche, puis un demi-tour, et réglez de nouveau AZ+ et AZ−. Regardez aussi P15 après les premières semaines : le plastique cède lentement
- [ ] **Vis du frein en arc :** nettoyez-la, un nouveau film mince de graisse sur le filetage et sous la tête. La flèche revient à moins de 5°. Le bras de butée n'est pas fissuré
- [ ] Un film mince de graisse sur les deux vis M6 et sur la glissière en V. Rien sur H03 ni H04

**Une fois par an,** sortez la vis du frein (télescope démonté, berceau soutenu) et regardez le taraudage dans le berceau : il est en aluminium, et vous vous en servez chaque nuit.

Gardez la base au sec. Ne la laissez pas dehors sans housse.

## Après un choc

Si le trépied est tombé, ou si quelqu'un a heurté le télescope : enlevez d'abord le télescope, puis regardez ces endroits.

- la vis d'altitude H16 et la vis du frein H11 : droites, aucun filet abîmé ;
- la glissière en V sous B08, et le cône de B08 : marques. **Après une forte poussée de côté, changez B08** ;
- les butées à billes H10 de la vis d'azimut : elles doivent tourner sans accrocher ;
- les logements coniques aux bouts de la traverse B05, et les vis à bout conique H15 ;
- les rondelles ressort des quatre vis de la couronne et celles des pivots ;
- les fins de course : [essayez de nouveau les quatre bouts](controller.fr.md#essai-fins-de-course).

De petites marques à ces endroits sont attendues après un vrai accident, par calcul. Une vis tordue, une fissure ou un pied desserré veut dire : n'utilisez plus la base.

**Contrôlez ensuite la visée.** Après une poussée de côté, l'écrou B08 peut sortir un instant de sa glissière en V, et la visée peut sauter de 14 minutes d'arc environ, au plus.

<a name="limites"></a>

## Limites et points faibles connus

**Limites**

- Jusqu'à 10 kg : réglage léger. 10 à 15 kg : réglage lourd. **15 kg seulement jusqu'à environ 55° de latitude, environ 14 kg à 65°,** tant que vous n'avez pas mesuré un frottement de 0,07 ou plus. Au-delà de 15 kg, rien n'est calculé.
- **La monture a sa propre limite, plus basse :** 10,7 kg à 48°, 9,8 kg à 43°, 8,7 kg à 35°, 8,2 kg à 30°, 7,5 kg à 20°.
- **Le trépied peut être le point le plus faible.** Faites le [contrôle du renversement](#renversement).
- **Ne desserrez jamais un pivot, une vis à bout conique, la bague de serrage H19 ou une vis de la couronne avec le télescope monté.**
- Rafales jusqu'à 30 km/h.

**Points faibles que nous connaissons**

1. **Le frottement est supposé (0,06), pas mesuré.** La tenue, la course morte et la marge des moteurs en dépendent toutes.
2. **La course morte** est d'environ 2 minutes d'arc. Les pièces les plus souples sont le berceau, la joue est et la plaque d'azimut. Un vrai progrès demande une autre conception.
3. **Le prix** est environ le double du but.
4. **La feuille de PTFE H03 flue.** La couronne s'ouvre à 56 N·m, mais à 44,5 N·m si une rondelle ressort est 20 % trop faible. La charge va jusqu'à 53 N·m avec 15 kg et une rafale. Il faut donc régler de nouveau les vis de la couronne après une semaine.
5. **La vis du frein travaille dans un taraudage en aluminium,** chaque nuit avec le réglage lourd.
6. **P01 est prisonnier.** Pour le changer, il faut sortir les vis à bout conique, télescope démonté.
7. **La courroie d'altitude n'a que 0,3 mm de réserve** dans la course de son moteur. C'est la tolérance d'une courroie bon marché.
8. **Dents de courroie imprimées, bras de butée imprimé, crochet imprimé :** personne n'a essayé leur résistance.
9. **Un firmware et des fins de course que personne n'a essayés sur une base.** Un seul garde les deux bouts de l'altitude. La came P18 et le bloc P15 tiennent par frottement : si l'un glisse, rien ne le signale. Au bout haut de l'altitude, il ne reste que 0,22° après toutes les erreurs (calculé). Seuls les [essais](controller.fr.md#essai-fins-de-course) montrent une panne.
10. **Peu de magasins** pour la courroie de 180 mm, la butée à billes H10 et la carte K03. La version de la carte n'est pas sûre.

<a name="retour"></a>

## Ce qu'il faut nous dire après en avoir construit une

La première base sera l'essai de cette conception. Ouvrez un [ticket](https://github.com/polvinc/HEMY/issues) avec :

- le **frottement** que vous avez mesuré, avec le réglage et les valeurs du peson ;
- la **course morte** des deux axes : arrivez d'un côté, changez de sens, et comptez l'angle du volant jusqu'à ce que l'image bouge. Un degré de volant fait environ 0,11 minute d'arc ;
- la dérive de la visée en une nuit, avec le poids de votre télescope et votre latitude ;
- le déplacement de la visée quand vous fermez le frein ;
- les **fins de course** : les cotes d'un vrai fin de course, l'angle où chaque contact s'ouvre, et combien de tours restent jusqu'au métal après un arrêt avec le moteur ;
- les pièces qui n'allaient pas, avec la cote mesurée, et ce que l'atelier a dit des ajustements ;
- le prix que vous avez vraiment payé ;
- des photos, et chaque étape de cette page qui était fausse ou pas claire.

**Avant que quelqu'un commande cinq jeux, il faut construire une base et la mesurer.**

## Fichiers

| Fichiers | Contenu |
|---|---|
| [polar-base/step](../../../upgrades/polar-base/step) | Toutes les pièces et deux assemblages, STEP |
| [polar-base/drawings](../../../upgrades/polar-base/drawings) | Un plan PDF pour chaque pièce usinée |
| [polar-base/stl](../../../upgrades/polar-base/stl) | Pièces imprimées |
| [polar-base/cad](../../../upgrades/polar-base/cad/README.md) | Source du modèle et tous les calculs (en anglais) |
| [Guide de la commande](controller.fr.md) | Carte, boîtier, câblage, courants, réglages, fins de course, limites du kit moteurs |
| [Options](options.fr.md) | Adaptateur pour trépieds Sky-Watcher, option Vixen, écrou et tourillon faits maison |
