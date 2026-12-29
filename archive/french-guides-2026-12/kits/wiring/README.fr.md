# Schéma de câblage

*[In English](../../../../upgrades/wiring/README.md) · [Tous les kits](../../../../upgrades/README.fr.md)*

Ce schéma montre tous les fils de la monture HEMY v2, avec les kits Alimentation et Platine : tailles, longueurs, broches et fusibles. Les réglages du kit Silence ne changent aucun fil. Son nouveau moteur AD peut avoir d'autres couleurs : voir la note sous le tableau des [moteurs](#moteurs). Les capteurs du kit Home ont leur propre dessin, [plus bas](#capteurs). Le montage pas à pas est dans les guides : [kit Alimentation](../../../../upgrades/power/README.fr.md), [kit Platine](../../../../upgrades/saddle/README.fr.md) et [câblage de la monture v2.0](../../../../hemy-v2.0/wiring.md) (en anglais).

**À imprimer pour l'atelier :** [tous les dessins, la liste de coupe et les contrôles en PDF, format A3](wiring-diagram.fr.pdf).

> [!IMPORTANT]
> **Conçu et calculé, jamais construit ni essayé.** Avant de brancher, faites tous les contrôles au multimètre de cette page et des guides, et faites vérifier votre travail par une personne qualifiée. Ce qui n'est pas connu est marqué « à confirmer ».

## Vue d'ensemble

<img src="pictures/wiring-overview.fr.svg" width="900" alt="Schéma de câblage complet : la platine en haut, la carte principale et la carte à fusibles au milieu, la bride et le câble d'alimentation en bas, avec le numéro, la couleur, la taille et la longueur de chaque fil">

> [!CAUTION]
> **Piège de l'adaptateur USB PCB09.** S'il a été fabriqué avec le fichier du 23 avril 2025, sa pastille `GND` n'est reliée à rien : il manque la surface de cuivre de la masse. Le fichier de mars 2025 est bon. Contrôlez avant de souder le câble : la pastille `GND` (côté câble) doit biper avec la broche 3, au dos : la **ronde** au bout de la carte, sur la même rangée que la carrée. C'est la broche qui entre dans le contact 1 de U13. Aucun bip : soudez un fil isolé entre les deux, puis contrôlez que `GND` ne bipe pas avec `V.USB`. **Jamais sur la broche 1, la carrée : c'est le +5 V.** Cette réparation est indispensable avec la nouvelle platine, dont la masse USB est séparée de la masse du 12 V. Voir le dessin suivant et les [défauts connus des cartes](../../../../hemy-v2.0/wiring.md#known-issues-of-the-boards) (en anglais).

> [!CAUTION]
> **La fiche de IN1 a deux broches nues.** Avec le kit Alimentation, le courant arrive par elles : c'est la seule exception à la règle « le côté sous tension est femelle ». Ne la débranchez jamais sous tension. Elle a le même pas que U13 (USB) et H2 (Wi-Fi) : n'y mettez jamais cette fiche.

## Carte principale et adaptateur USB

<img src="pictures/wiring-main-board.fr.svg" width="900" alt="Plan de la carte principale avec la place de chaque connecteur et de l'adaptateur USB, les deux faces de cet adaptateur, et les broches de IN1, U13, MOT1, MOT2 et P3">

L'adaptateur entre dans `U13` dans les deux sens. Dans le bon sens, ses pastilles sont au-dessus de `MOT2` et son trou tombe en face de l'entretoise de 11 mm (C23), montée dans le coin de la carte à la place de la vis. Si le trou ne tombe pas en face, il est à l'envers : ne branchez rien. Le bord de l'adaptateur passe à environ 0,1 mm du moteur DEC (calculé) : collez du ruban polyimide sur le moteur. S'il touche, limez ce bord de 0,2 mm au plus.

## Connecteurs des kits et des platines

<img src="pictures/wiring-connectors.fr.svg" width="900" alt="Douze connecteurs des kits et des platines, dessinés comme on les voit en les câblant, avec leurs broches, leurs signaux et leurs couleurs">

La liste complète des contacts est [plus bas](#contacts). Attention, une pastille carrée n'a pas le même sens partout : c'est le − sur la carte à fusibles et sur IN1, mais le + sur les sorties de la platine (XT60 et jacks), et le +5 V sur les broches de l'adaptateur USB. Les fusibles `F4` et `F5` sont soudés sur la carte 12 V de la nouvelle platine : 5 A chacun, `F4` pour le jack J3 et `F5` pour le jack J4.

## Alimentation selon les kits montés

<img src="pictures/wiring-power-variants.fr.svg" width="900" alt="Les quatre façons d'alimenter la monture, avec leurs fusibles et leurs courants">

| Montage | F0, câble | F3, entrée | F1, platine | F2, monture | Platine, en continu | Total |
|---|---|---|---|---|---|---|
| Monture v2.0 seule | **5 A** | – | **3 A**, en ligne | – | 2,4 A | 5,4 A |
| Kit Alimentation avec la platine v2.0 | **15 A** | **15 A** | **3 A** | **5 A** | 2,4 A | 5,4 A |
| Kit Platine sans le kit Alimentation | **5 A** | – | **3 A**, en ligne | – | 2,4 A | 5,4 A |
| Kits Alimentation et Platine ensemble | **15 A** | **15 A** | **10 A** | **5 A** | 7,5 A | 10,5 A |

Sans le kit Alimentation, le total des deux dépasse les 5 A de F0 et de la prise jack : restez en dessous de 5 A en tout. Le rôle de chaque fusible est expliqué dans [les règles des kits](../../../../upgrades/rules.fr.md#quels-fusibles-quel-courant).

À pleine charge, il se perd environ 0,8 à 0,9 V entre la batterie et la platine (calculé, 10,5 A en tout, câble de 1,5 m). Avec une alimentation de 11 V, un appareil peut tirer plus de courant : les limites du tableau restent les mêmes.

### Ce qui change avec chaque kit

| Point | Monture v2.0 seule | Kit Alimentation avec la platine v2.0 | Kit Platine sans le kit Alimentation | Kits Alimentation et Platine ensemble |
|---|---|---|---|---|
| **Arrivée du 12 V** | jack `DC1` de la carte principale | XT60 de la bride, puis carte à fusibles | jack `DC1` de la carte principale | XT60 de la bride, puis carte à fusibles |
| **Fils de la bride (5, 6)** | – | ruban blanc à 40 mm du tube AD, coupe à 85 mm | – | ruban blanc à 40 mm du tube AD, coupe à 85 mm |
| **Fils 12 V de la platine** | 35 et 36, jusqu'à la fiche de IN1 | 35 et 36 : ruban jaune à 47 mm de la poulie DEC, coupe à 90 mm | 13 et 14 : ruban jaune à 65 mm du tube DEC, coupe à 110 mm | 13 et 14 : ruban jaune à 43 mm du tube DEC, coupe à 85 mm |
| **Collier de cette paire** | voir le [guide v2.0](../../../../hemy-v2.0/wiring.md) (en anglais) | B, fente 3 de l'écran | au ruban, à l'entretoise avant du frein, en laiton : la plus proche du moteur AD | B, fente 3 de l'écran |
| **Son connecteur** | fiche de IN1 | XT30, sur chant, sous l'écran | XT30, à plat derrière le moteur DEC, avec le porte-fusible F1 | XT30, sur chant, sous l'écran |
| **Gaine tressée** | fils 35 et 36, dans tout l'arbre DEC | bout du tube AD ; fils 35 et 36, dans tout l'arbre DEC | bout du tube DEC | bouts des deux tubes |
| **Câble USB de la platine** | faisceau v2.0, 37 à 40 | faisceau v2.0, 37 à 40, derrière le moteur AD | 15 à 19, avec sa boucle et les deux colliers longs | 15 à 19, avec sa boucle et les deux colliers longs |
| **Fils du frein (28, 29)** | vers le haut, entre les deux moteurs, avec un collier fin | par la fenêtre du berceau, avec un petit collier | vers le haut, entre les deux moteurs, avec un collier fin | par la fenêtre du berceau, avec un petit collier |

## Passage des câbles

<img src="pictures/wiring-paths.fr.svg" width="900" alt="Coupe de la monture avec le chemin des câbles, les passages, les colliers et les longueurs">

### Colliers

Les lettres A à D sont celles du [guide du kit Alimentation](../../../../upgrades/power/build.fr.md). Les guides ne donnent pas de lettre aux autres colliers. La fente 1, la plus proche des arbres, reste vide.

| Collier | Place | Taille | Rôle |
|---|---|---|---|
| **A** | Fente 2 de l'écran | 2,5 × 100 mm | sur l'établi, serré sur les quatre fils de la carte à fusibles (7 à 10). Il reste 37 mm de fil visible jusqu'à ENTRÉE, 29 mm jusqu'à PLATINE |
| **B** | Fente 3 de l'écran | 2,5 × 150 mm | berceau sorti de 10 mm, les deux rubans à la fente : serré sur les **huit** fils, tête en bas |
| **C** | Fente 4 de l'écran | 2,5 × 150 mm | lâche (1 mm de jeu), autour des deux paires ENTRÉE et PLATINE seulement, tête en haut, côté moteur AD. Jamais dessous : la courroie AD y tourne |
| **D** | Entretoise en laiton du moteur AD | 2,5 × 100 mm | berceau à fond : les deux fils de la bride (5 et 6), juste avant ENTRÉE, au-dessus de la courroie |
| **Frein** | Devant la jambe du berceau | 2,5 × 100 mm | les deux fils du frein (28 et 29), à plat. Ils passent par la fenêtre du berceau |
| **USB** | Corps du moteur AD, l'un sous l'autre | 3,6 × 300 mm | **deux** colliers longs : les deux brins du câble USB. À poser **avant** le berceau, l'un à mi-hauteur du moteur, l'autre 5 à 7 mm plus bas, têtes dans le coin entre la plaque inférieure et la plaque latérale A. Serrer d'abord celui du haut |
| **Moteurs** | Au-dessus du moteur AD, sous le Teensy | 2,5 × 100 mm | le mou des câbles des moteurs (20 à 27), replié à plat, tête sur le côté. À fermer une fois la plaque supérieure vissée, à couper avant de la rouvrir. Un autre collier tient ces câbles à l'entretoise de l'adaptateur USB |
| **Tiroir** | Sous la tablette du tiroir de la platine | 2,5 × 100 mm | la gaine du câble USB seule, serrée. Les fils 12 V passent en boucle, 5 mm au moins sous la tablette ; un second collier, lâche, les relie au câble USB |
| **Bras** | Bras de la bride | 4 mm au plus | câble d'alimentation : le collier retient le câble, pas la prise |
| **Sans le kit** | Entretoise avant du frein, en laiton | 2,5 × 100 mm | seulement sans le kit Alimentation : la paire 12 V (13 et 14), à son ruban jaune, au-dessus de la courroie. Des deux entretoises avant, c'est **la plus proche du moteur AD** |

**Pour attacher les fils :** reliez les connecteurs avec le berceau à 35 mm au plus de sa place. Serrez B avec le berceau à **10 mm**, sur ses deux cales. **Pour démonter :** ouvrez d'abord la plaque supérieure, comme à l'étape 15 du [guide du kit Alimentation](../../../../upgrades/power/build.fr.md) : sans cela, un tournevis n'atteint pas P3. Coupez ensuite D et le petit collier du frein, sortez le berceau de 10 mm, puis coupez B et C.

## Longueurs, repères et gaines

Pour les fils qui sortent d'un tube, deux longueurs comptent : le ruban, qui va à la fente 3 de l'écran, et la coupe. Mesurez sur les fils bien droits. Les bouts à dénuder sont compris.

| Fils | Mesurer à partir de | Ruban, milieu | Couper à | Accepté | Collier |
|---|---|---|---|---|---|
| 5 et 6, bride | bout du tube AD | blanc, 40 mm | **85 mm** | repère 39 à 41, coupe 84 à 86 mm | B, fente 3 |
| 13 et 14, nouvelle platine avec le kit Alimentation | bout du tube DEC | jaune, 43 mm | **85 mm** | repère 42 à 44, coupe 84 à 86 mm | B, fente 3 |
| 13 et 14, nouvelle platine sans le kit Alimentation | bout du tube DEC | jaune, 65 mm | **110 mm** | pas de plage calculée | entretoise avant du frein, la plus proche du moteur AD |
| 35 et 36, platine v2.0 avec le kit Alimentation | face de la poulie DEC | jaune, 47 mm | **90 mm** | les fils frottent, à toutes les longueurs | B, fente 3 |
| 15 à 19, câble USB | bout du tube DEC | à 44 mm du bout de la gaine du câble | **130 mm**, dont 10 mm dénudés | du collier long du haut à la fin de la gaine : 44 à 45 mm | deux colliers longs, autour du moteur AD |
| 7 et 8, carte à fusibles vers ENTRÉE | pastille de la carte | – | **107 mm** | 104 à 110 mm | A, fente 2 : 37 mm visibles ensuite |
| 9 et 10, carte à fusibles vers PLATINE | pastille de la carte | – | **92 mm** | 90 à 93 mm | A, fente 2 : 29 mm visibles ensuite |
| 11 et 12, carte à fusibles vers IN1 | pastille de la carte | – | **100 mm** | forme non calculée | – |

**Gaine tressée,** PET, 6 mm : une par paire 12 V, de 20 mm avant à 20 mm après le bout du tube. Elle est obligatoire avec le kit Home, conseillée sans lui. N'en mettez pas sur le câble USB.

> [!WARNING]
> **Avec la platine v2.0, les fils 35 et 36 frottent.** Cette platine n'a pas de tube. À toutes les longueurs calculées, ses fils s'appuient sur le bord de l'alésage de la poulie DEC, qui tourne 100 fois plus vite que l'axe. C'est déjà le cas sur la monture v2.0 d'origine. Nous vous conseillons le kit Platine. Sinon, mettez une gaine tressée sur ces fils dans tout l'arbre, et regardez-les régulièrement.

Le troisième des quatre dessins suivants est à la taille réelle dans le PDF. Imprimez cette feuille à 100 %, contrôlez le trait de 100 mm avec un réglet, puis posez vos fils dessus.

<img src="pictures/wiring-lengths-1.fr.svg" width="900" alt="Les fils sous l'écran, vus de la plaque latérale A : à gauche, berceau sorti de 10 mm et collier B à la fente 3 ; à droite, berceau à fond">

<img src="pictures/wiring-lengths-2.fr.svg" width="900" alt="Les huit fils en place, vus de la plaque latérale A, de la plaque inférieure et de dessus, avec les colliers et les connecteurs">

<img src="pictures/wiring-lengths-3.fr.svg" width="900" alt="Repères et coupes de chaque fil : bride 40 et 85 mm, platine 43 et 85 mm, câble USB 130 mm, fils de la carte à fusibles 107, 92 et 100 mm">

<img src="pictures/wiring-lengths-4.fr.svg" width="900" alt="Le câble USB contre le moteur AD : il sort du tube DEC, passe sous les deux colliers longs, fait une boucle en bas, repasse sous les deux colliers et monte à l'adaptateur">

<a name="capteurs"></a>

## Capteurs du kit Home (facultatif)

<img src="pictures/wiring-homing.fr.svg" width="900" alt="Pastilles H1 de la carte principale et carte capteur du kit Home, avec les fils des câbles AD et DEC">

Ces deux câbles ne servent qu'avec le [kit Home](../../../../upgrades/homing/README.fr.md). Sans lui, laissez H1 vide : rien d'autre ne change sur cette page.

> [!CAUTION]
> **Ces câbles portent du 5 V.** N'y branchez jamais un module « Qwiic » de 3,3 V. Fiez-vous aux contacts, pas aux couleurs : certains câbles en ont d'autres.

## Liste de coupe

Les numéros sont ceux des dessins. Dénudez, enfilez la gaine, puis soudez, dans cet ordre. Fil en cuivre, à gaine silicone prévue pour 200 °C, jamais en aluminium cuivré.

Pourquoi 200 °C : dans la monture, huit fils passent ensemble au pied de l'écran. Un fil 16 AWG ordinaire (105 °C) n'y admet que 12,5 A, moins que F3 (15 A). En 200 °C, il admet 17,5 A ([33 CFR 183.425](https://www.law.cornell.edu/cfr/text/33/183.425), tableau 5 et note 2). F3 protège d'un court-circuit, pas d'une petite surcharge : un fusible de 15 A ne fond pas à 16,5 A. **Ne dépassez pas 10,5 A en tout** : les pièces imprimées sont prévues pour ce courant.

### Câble d'alimentation (kit Alimentation)

| N° | Fil | De | À | Couper à | Gaine thermo | Fusible |
|---|---|---|---|---|---|---|
| 1 | rouge, 14 AWG | batterie, + : à confirmer | porte-fusible F0, contact 1 : selon le porte-fusible | **0,20 m** : au plus, le plus court possible | 1 morceau par soudure, plus un manchon sur toute la longueur | rien ne le protège : il est avant F0 |
| 2 | rouge, 14 AWG | porte-fusible F0, contact 2 : selon le porte-fusible | fiche XT60H-F, + : fût à souder, dénuder selon sa profondeur | **1,5 m** : au plus, fil 1 compris | 1 morceau par soudure | F0 |
| 3 | noir, 14 AWG | batterie, − : à confirmer | fiche XT60H-F, − : fût à souder, dénuder selon sa profondeur | **1,5 m** : au plus | 1 morceau par soudure | F0 |

### Bride (kit Alimentation)

| N° | Fil | De | À | Couper à | Gaine thermo | Fusible |
|---|---|---|---|---|---|---|
| 4 | rouge, 16 AWG | prise XT60E1-M, + : dénuder 4 mm, souder dans l'axe de la broche | carte F3, IN : dénuder 4 mm, entrer par le dos | **42 mm** : 34 mm entre les bouts nus. Marge calculée : 1 mm au plus. Essayer d'abord avec un bout du même fil ; 44 mm s'il tire | 1 morceau, côté XT60 | F0 |
| 5 | rouge, 16 AWG | carte F3, OUT : dénuder 4 mm, entrer par le dos | ENTRÉE, MR30-FB, contact 1 : dénuder 4 mm | **0,26 m** : puis ruban **blanc** à **40 mm** du bout du tube AD (39 à 41 mm), et couper à **85 mm** (84 à 86 mm) | 1 morceau, côté connecteur | F3 |
| 6 | noir, 16 AWG | prise XT60E1-M, − : souder le long de la broche, pas dans son axe ; longueur à dénuder : à confirmer | ENTRÉE, MR30-FB, contact 3 : dénuder 4 mm | **0,24 m** : puis ruban **blanc** à **40 mm** du bout du tube AD (39 à 41 mm), et couper à **85 mm** (84 à 86 mm) | 1 morceau à chaque bout | F3 |

Le fil 4 est le seul fil + derrière la prise que F3 ne protège pas : ne le faites pas plus long que 44 mm.

**Avant de souder la MR30,** passez les fils 5 et 6 dans le tube AD. Enfilez 40 mm de gaine tressée, la moitié dans le tube. Posez le ruban blanc, coupez les fils, puis enfilez le capuchon noir et la gaine thermorétractable. Gardez l'autre moitié de la paire branchée pendant la soudure : elle tient les contacts droits.

### Carte à fusibles (kit Alimentation)

| N° | Fil | De | À | Couper à | Gaine thermo | Fusible |
|---|---|---|---|---|---|---|
| 7 | rouge, 16 AWG | ENTRÉE, MR30-M, contact 1 : fût à souder, dénuder selon sa profondeur | carte à fusibles, `IN` + : dénuder environ 5 mm, plier à 90° | **107 mm** : 104 à 110 mm acceptés. Plier **vers le haut** d'environ 30°, au ras du capuchon de ENTRÉE | 1 morceau, côté connecteur : les 10 premiers mm du fil | F3 |
| 8 | noir, 16 AWG | ENTRÉE, MR30-M, contact 3 : fût à souder, dénuder selon sa profondeur | carte à fusibles, `IN` − : dénuder environ 5 mm, plier à 90° | **107 mm** : 104 à 110 mm acceptés. Plier **vers le haut** d'environ 30°, au ras du capuchon de ENTRÉE | 1 morceau, côté connecteur : les 10 premiers mm du fil | F3 |
| 9 | rouge, 16 AWG | carte à fusibles, `SADDLE` + : dénuder environ 5 mm, plier à 90° | PLATINE, XT30U-F, + : fût à souder, dénuder selon sa profondeur | **92 mm** : 90 à 93 mm acceptés | 1 morceau, côté connecteur | F1 |
| 10 | noir, 16 AWG | carte à fusibles, `SADDLE` − : dénuder environ 5 mm, plier à 90° | PLATINE, XT30U-F, − : fût à souder, dénuder selon sa profondeur | **92 mm** : 90 à 93 mm acceptés | 1 morceau, côté connecteur | F1 |
| 11 | rouge, 18 AWG | carte à fusibles, `IN1` + : dénuder environ 5 mm, plier à 90° | fiche de IN1, contact 2 : souder sur la fiche, avec les deux condensateurs ; longueur à dénuder : à confirmer | **100 mm** : plaque supérieure ouverte de 60 mm au plus, comme une porte | 1 morceau, côté connecteur | F2 |
| 12 | noir, 18 AWG | carte à fusibles, `IN1` − : dénuder environ 5 mm, plier à 90° | fiche de IN1, contact 1 : souder sur la fiche, avec les deux condensateurs ; longueur à dénuder : à confirmer | **100 mm** : plaque supérieure ouverte de 60 mm au plus, comme une porte | 1 morceau, côté connecteur | F2 |

**Avant de souder la MR30,** enfilez le capuchon noir et la gaine sur les fils 7 et 8, l'autre moitié branchée. Entre les fils 11 et 12, à la fiche : 100 µF 35 V (patte rayée sur le −) et 10 µF 50 V.

Avec les fils 11 et 12 branchés, ouvrez la plaque supérieure de **60 mm** au plus, comme une porte, charnière du côté platine (calculé). Pour l'ouvrir plus, débranchez d'abord l'alimentation, sortez les fils de leur attache, sous la vis du Teensy, puis débranchez la fiche de IN1.

**Avec la [carte-fiche IN1](../../../../upgrades/power/in1-plug.fr.md)** (option, prototype), les fils 11 et 12 sont un autre câble : 20 AWG, 110 mm, sans condensateurs, car ils sont sur la carte. Suivez sa page.

### Platine, 12 V (kit Platine)

| N° | Fil | De | À | Couper à | Gaine thermo | Fusible |
|---|---|---|---|---|---|---|
| 13 | rouge, 16 AWG | PLATINE, XT30U-M, + : fût à souder, dénuder selon sa profondeur | carte 12 V, W1 : dénuder 3 mm, entrer par-dessous, souder dessus, 1,4 mm au plus au-dessus de la carte | **0,30 m** : puis, avec le kit Alimentation, ruban **jaune** à **43 mm** du bout du tube DEC (42 à 44 mm), et couper à **85 mm** (84 à 86 mm). Sans ce kit : partir de 0,35 m, ruban à 65 mm, couper à 110 mm | 1 morceau, côté connecteur | F1 |
| 14 | noir, 16 AWG | PLATINE, XT30U-M, − : fût à souder, dénuder selon sa profondeur | carte 12 V, W2 : dénuder 3 mm, entrer par-dessous, souder dessus, 1,4 mm au plus au-dessus de la carte | **0,30 m** : puis, avec le kit Alimentation, ruban **jaune** à **43 mm** du bout du tube DEC (42 à 44 mm), et couper à **85 mm** (84 à 86 mm). Sans ce kit : partir de 0,35 m, ruban à 65 mm, couper à 110 mm | 1 morceau, côté connecteur | F1 |

**Dans cet ordre :** souder les fils sur la carte 12 V, les passer dans le tube DEC, enfiler 40 mm de gaine tressée, la moitié dans le tube, poser le ruban jaune, couper les fils, enfiler la gaine thermorétractable, puis souder la XT30. Les cartes ne passent pas dans le tube.

**Avant de tirer le tiroir,** débranchez l'alimentation et libérez les fils : il faut 25 mm de course, et les fils attachés ne la donnent pas. Voir [Sortir le tiroir](../../../../upgrades/saddle/build.fr.md), dans le guide du kit Platine.

### Platine, USB (kit Platine)

| N° | Fil | De | À | Couper à | Gaine thermo | Fusible |
|---|---|---|---|---|---|---|
| 15 | tresse, 28 AWG | carte USB, P1 `BRAID` : couper à ras sous la carte | adaptateur PCB09, `GND` : sur la même pastille que le fil 16 | **0,30 m** : un seul câble blindé, 28AWG/1P + 28AWG/2C, 4,7 mm de diamètre au plus. Le passer dans le tube DEC, puis le couper à **130 mm** du bout du tube, dont 10 mm dénudés | 1 morceau sur la tresse, à chaque bout | aucun courant en usage normal |
| 16 | noir, 28 AWG | carte USB, P2 `GND` : couper à ras sous la carte | adaptateur PCB09, `GND` : dénuder 10 mm | même câble | à confirmer | pas de fusible : si le fil 14 casse, le courant de la platine peut passer par ici |
| 17 | vert, 28 AWG | carte USB, P3 `D+` : couper à ras sous la carte | adaptateur PCB09, `D+` : dénuder 10 mm | même câble | à confirmer | signal |
| 18 | blanc, 28 AWG | carte USB, P4 `D-` : couper à ras sous la carte | adaptateur PCB09, `D-` : dénuder 10 mm | même câble | à confirmer | signal |
| 19 | rouge, 28 AWG | carte USB, P5 `+5V` : couper à ras sous la carte | adaptateur PCB09, `V.USB` : dénuder 10 mm | même câble | à confirmer | pas de fusible : seul l'ordinateur limite le courant |

**Contrôlez d'abord les couleurs de votre câble au multimètre :** certains câbles ne suivent pas la norme. Passez le câble dans le tube DEC avant de souder son second bout.

Entre les colliers longs et l'adaptateur, le câble n'a aucun mou : coupez les deux colliers avant d'ouvrir la plaque supérieure.

À la carte USB, retirez environ 20 mm de gaine (calculé), puis coupez chaque fil à la longueur de sa pastille. Pour le blindage, prenez le fil de drain nu s'il y en a un. Sinon, soudez un petit fil 28 AWG isolé sur la tresse : tordue, elle fait environ 1 mm, et le trou n'a que 0,9 mm. À l'adaptateur (trous de 1,1 mm), joignez-le au fil noir avant le trou.

<a name="moteurs"></a>

### Moteurs, frein et antennes (toutes les montures)

| N° | Fil | De | À | Couper à | Gaine thermo | Fusible |
|---|---|---|---|---|---|---|
| 20 | bleu, taille à confirmer | moteur AD, B− : sort du moteur | MOT1, contact 1 : vis du bornier ; longueur à dénuder : à confirmer | **≈ 150 mm** : fil fourni avec le moteur (300 mm selon les vendeurs). 150 mm suffisent, plaque levée de 100 mm (calculé). Pour la poser à côté de la monture, il en faut plus (non calculé) | aucun | limité par la carte TMC5160 |
| 21 | rouge, taille à confirmer | moteur AD, B+ : sort du moteur | MOT1, contact 2 : vis du bornier ; longueur à dénuder : à confirmer | comme le fil 20 | aucun | limité par la carte TMC5160 |
| 22 | noir, taille à confirmer | moteur AD, A+ : sort du moteur | MOT1, contact 3 : vis du bornier ; longueur à dénuder : à confirmer | comme le fil 20 | aucun | limité par la carte TMC5160 |
| 23 | vert, taille à confirmer | moteur AD, A− : sort du moteur | MOT1, contact 4 : vis du bornier ; longueur à dénuder : à confirmer | comme le fil 20 | aucun | limité par la carte TMC5160 |
| 24 | bleu, taille à confirmer | moteur DEC, B− : sort du moteur | MOT2, contact 1 : vis du bornier ; longueur à dénuder : à confirmer | comme le fil 20 | aucun | limité par la carte TMC5160 |
| 25 | rouge, taille à confirmer | moteur DEC, B+ : sort du moteur | MOT2, contact 2 : vis du bornier ; longueur à dénuder : à confirmer | comme le fil 20 | aucun | limité par la carte TMC5160 |
| 26 | noir, taille à confirmer | moteur DEC, A+ : sort du moteur | MOT2, contact 3 : vis du bornier ; longueur à dénuder : à confirmer | comme le fil 20 | aucun | limité par la carte TMC5160 |
| 27 | vert, taille à confirmer | moteur DEC, A− : sort du moteur | MOT2, contact 4 : vis du bornier ; longueur à dénuder : à confirmer | comme le fil 20 | aucun | limité par la carte TMC5160 |
| 28 | jaune, taille à confirmer | frein, contact 1 : sort du frein | P3, contact 1 : vis du bornier, sens indifférent | fil fourni avec le frein : ne pas le raccourcir. 120 mm au moins pour ouvrir la plaque de 60 mm comme une porte, 135 mm pour sortir le berceau de 35 mm, plaque fermée (calculé) | 1 morceau de 15 mm sur les deux fils ensemble, à la sortie du frein. Dans une monture assemblée : gaine souple, sans chauffer | limité par la carte du frein |
| 29 | jaune, taille à confirmer | frein, contact 2 : sort du frein | P3, contact 2 : vis du bornier, sens indifférent | comme le fil 28 | le même que pour le fil 28 | limité par la carte du frein |
| 30 | coaxial, fourni | antenne GPS : fixé à l'antenne | JP1 : clipser U.FL avant le module Wi-Fi | câble de l'antenne : 100 mm selon le distributeur | aucun | signal |
| 31 | coaxial, fourni | prise SMA : écrou SMA | module Wi-Fi : clipser U.FL sur le module, pas sur JP1 | câble C16 : 150 mm, tout fait | aucun | signal |

Avec le nouveau moteur AD du kit Silence, les couleurs des fils 20 à 23 peuvent être différentes. Repérez ses deux bobines au multimètre, comme dans [son guide](../../../../upgrades/quiet/README.fr.md) : l'une va sur les contacts 1 et 2 de MOT1, l'autre sur les contacts 3 et 4.

### Câble de IN1 vers la XT30 (kit Platine sans le kit Alimentation)

| N° | Fil | De | À | Couper à | Gaine thermo | Fusible |
|---|---|---|---|---|---|---|
| 32 | rouge, 18 AWG | fiche de IN1, contact 2 : longueur à dénuder : à confirmer | porte-fusible F1, contact 1 : selon le porte-fusible | à confirmer : F1 le plus près possible de la fiche | 1 morceau par soudure | F0 |
| 33 | rouge, 18 AWG | porte-fusible F1, contact 2 : selon le porte-fusible | PLATINE, XT30U-F, + : fût à souder, dénuder selon sa profondeur | à mesurer : juste assez long pour brancher IN1, plaque supérieure ouverte à côté de la monture | 1 morceau par soudure | F1 |
| 34 | noir, 18 AWG | fiche de IN1, contact 1 : longueur à dénuder : à confirmer | PLATINE, XT30U-F, − : fût à souder, dénuder selon sa profondeur | à mesurer : juste assez long pour brancher IN1, plaque supérieure ouverte à côté de la monture | 1 morceau par soudure | F1 |

### Faisceau de la platine v2.0

| N° | Fil | De | À | Couper à | Gaine thermo | Fusible |
|---|---|---|---|---|---|---|
| 35 | couleur à confirmer, taille à confirmer | ancienne platine, H1, contact 4 | fiche de IN1, contact 2 | existant. Avec le kit Alimentation : ruban jaune à **47 mm** de la face de la poulie DEC, couper à **90 mm**. Voir l'avertissement sous le tableau | – | F1, en ligne, à ajouter |
| 36 | couleur à confirmer, taille à confirmer | ancienne platine, H1, contact 1 | fiche de IN1, contact 1 | existant. Avec le kit Alimentation : ruban jaune à **47 mm** de la face de la poulie DEC, couper à **90 mm**. Voir l'avertissement sous le tableau | – | F1 |
| 37 | couleur à confirmer, taille à confirmer | ancienne platine, H1, contact 2 | adaptateur PCB09, `GND` | existant, à mesurer | – | pas de fusible : si le fil 36 casse, le courant de la platine passe par ici |
| 38 | bleu, taille à confirmer | ancienne platine, H1, contact 3 | adaptateur PCB09, `D+` | existant, à mesurer | – | signal |
| 39 | jaune, taille à confirmer | ancienne platine, H1, contact 6 | adaptateur PCB09, `D-` | existant, à mesurer | – | signal |
| 40 | couleur à confirmer, taille à confirmer | ancienne platine, H1, contact 5 | adaptateur PCB09, `V.USB` | existant, à mesurer | – | pas de fusible : seul l'ordinateur limite le courant |

**Ces fils frottent** sur le bord de l'alésage de la poulie DEC, à toutes les longueurs (calculé). Nous vous conseillons le kit Platine. Sinon, mettez une gaine tressée sur les fils 35 et 36 dans tout l'arbre, et regardez-les régulièrement.

Avec le kit Alimentation, les fils 35 et 36 ne vont plus à la fiche de IN1 : ils se terminent sur la XT30U-M de la paire PLATINE, et F1 est sur la carte à fusibles.

### Capteurs de position home (kit Home, facultatif)

| N° | Fil | De | À | Couper à | Gaine thermo | Fusible |
|---|---|---|---|---|---|---|
| 41 | noir, taille à confirmer | capteur AD, J1, contact 1 : fiche déjà montée | H1, carte principale, contact 1 : souder | **0,25 m** : câble à fiche JST SH coupé à 250 mm | 1 morceau de 1 mm | 5 V de la carte principale |
| 42 | rouge, taille à confirmer | capteur AD, J1, contact 2 : fiche déjà montée | H1, carte principale, contact 7 : souder | **0,25 m** : câble à fiche JST SH coupé à 250 mm | 1 morceau de 1 mm | 5 V de la carte principale |
| 43 | jaune, taille à confirmer | capteur AD, J1, contact 4 : fiche déjà montée | H1, carte principale, contact 3 : souder | **0,25 m** : câble à fiche JST SH coupé à 250 mm | 1 morceau de 1 mm | 5 V de la carte principale |
| 44 | noir, taille à confirmer | capteur DEC, J1, contact 1 : fiche déjà montée | H1, carte principale, contact 2 : souder | **0,20 m** : câble à fiche JST SH coupé à 200 mm | 1 morceau de 1 mm | 5 V de la carte principale |
| 45 | rouge, taille à confirmer | capteur DEC, J1, contact 2 : fiche déjà montée | H1, carte principale, contact 8 : souder | **0,20 m** : câble à fiche JST SH coupé à 200 mm | 1 morceau de 1 mm | 5 V de la carte principale |
| 46 | jaune, taille à confirmer | capteur DEC, J1, contact 4 : fiche déjà montée | H1, carte principale, contact 4 : souder | **0,20 m** : câble à fiche JST SH coupé à 200 mm | 1 morceau de 1 mm | 5 V de la carte principale |

Coupez la fiche à un bout de chaque câble et gardez 250 mm pour AD, 200 mm pour DEC. Le quatrième fil, souvent bleu, ne sert pas : coupez-le court et isolez-le.

**Total des longueurs à couper,** sans réserve. Les 14 AWG sont pour le câble d'alimentation :

| Fil | Kit Alimentation seul | Kit Platine seul, sans les fils 32 à 34 | Alimentation + Platine |
|---|---|---|---|
| 14 AWG, rouge | 1,5 m au plus | – | 1,5 m au plus |
| 14 AWG, noir | 1,5 m au plus | – | 1,5 m au plus |
| 16 AWG, rouge | 0,51 m | 0,35 m | 0,81 m |
| 16 AWG, noir | 0,44 m | 0,35 m | 0,74 m |
| 18 AWG, rouge | 100 mm | – | 100 mm |
| 18 AWG, noir | 100 mm | – | 100 mm |
| câble USB blindé | – | 0,30 m | 0,30 m |

<a name="contacts"></a>

## Tous les contacts

**IN1, carte principale**<br>femelle, 2 contacts, pas de 2,54 mm, sans détrompeur. Vu : comme sur le plan de la carte : bornes des moteurs à gauche, interrupteur en bas à droite.

| Contact | Signal | Fil |
|---|---|---|
| 2, à gauche | +12 V | 11, rouge ; 32, rouge |
| 1, à droite, pastille carrée, côté interrupteur | masse | 12, noir ; 34, noir |

**U13, carte principale**<br>femelle, 2 × 2 contacts, pas de 2,54 mm. Vu : comme sur le plan de la carte : bornes des moteurs à gauche, interrupteur en bas à droite.

| Contact | Signal | Fil |
|---|---|---|
| 1, en haut à gauche | masse | 15, tresse ; 16, noir |
| 2, en haut à droite | D+ | 17, vert |
| 3, en bas à gauche | +5 V | 19, rouge |
| 4, en bas à droite | D− | 18, blanc |

**Adaptateur USB PCB09, pastilles du câble**<br>4 trous de 1,1 mm (USB2), fils soudés. Vu : face marquée USB2, texte à l'endroit : GND est en bas à gauche, carrée.

| Contact | Signal | Fil |
|---|---|---|
| GND | masse USB | 15, tresse ; 16, noir |
| D+ | D+ | 17, vert |
| V.USB | +5 V | 19, rouge |
| D- | D− | 18, blanc |

**Adaptateur USB PCB09, broches vers U13**<br>4 broches mâles (H1), au dos, pas de 2,54 mm. Leurs numéros ne sont pas ceux de U13. Vu : au dos, face marquée H1, texte à l'endroit.

| Contact | Signal | Fil |
|---|---|---|
| 3, ronde, en bas à droite, au bout de la carte | masse USB | 15, tresse ; 16, noir |
| 4, en haut à droite | D+ | 17, vert |
| 1, **carrée**, en bas à gauche | +5 V | 19, rouge |
| 2, en haut à gauche | D− | 18, blanc |

**MOT1 (AD), carte principale**<br>bornier à vis, 4 contacts, pas de 2,54 mm, fil de 18 à 26 AWG. Vu : comme sur le plan de la carte : bornes des moteurs à gauche, interrupteur en bas à droite.

| Contact | Signal | Fil |
|---|---|---|
| 4, en haut | A− (1B) | 23, vert |
| 3 | A+ (1A) | 22, noir |
| 2 | B+ (2A) | 21, rouge |
| 1, en bas, pastille carrée | B− (2B) | 20, bleu |

**MOT2 (DEC), carte principale**<br>bornier à vis, 4 contacts, pas de 2,54 mm, fil de 18 à 26 AWG. Vu : comme sur le plan de la carte : bornes des moteurs à gauche, interrupteur en bas à droite.

| Contact | Signal | Fil |
|---|---|---|
| 4, en haut | A− (1B) | 27, vert |
| 3 | A+ (1A) | 26, noir |
| 2 | B+ (2A) | 25, rouge |
| 1, en bas, pastille carrée | B− (2B) | 24, bleu |

**P3, carte Brake Driver 1.1**<br>bornier à vis, 2 contacts, pas de 2,54 mm, fil de 18 à 24 AWG. Vu : comme sur le plan de la carte : bornes des moteurs à gauche, interrupteur en bas à droite.

| Contact | Signal | Fil |
|---|---|---|
| 2, à gauche | sortie commandée | 29, jaune |
| 1, à droite | environ 23 V | 28, jaune |

**Fiche du câble d'alimentation**<br>XT60H-F, femelle : le côté sous tension. Vu : face où entre l'autre moitié.

| Contact | Signal | Fil |
|---|---|---|
| bout carré | +12 V | 2, rouge |
| bout biseauté | masse | 3, noir |

**Prise de la bride**<br>XT60E1-M, mâle. Vu : de l'extérieur, monture au-dessus de la bride.

| Contact | Signal | Fil |
|---|---|---|
| bout carré, vers le centre de la bride | +12 V | 4, rouge |
| bout biseauté, vers l'extérieur | masse | 6, noir |

**Carte du fusible d'entrée F3**<br>trous de 2,0 mm, fils soudés. Vu : côté des composants, marque IN en haut à gauche.

| Contact | Signal | Fil |
|---|---|---|
| IN | + venant de la XT60 | 4, rouge |
| F3, gauche | contact d'entrée | – |
| F3, droite | contact de sortie | – |
| OUT | + vers le tube AD | 5, rouge |

**ENTRÉE, moitié de la bride**<br>MR30-FB, femelle : le côté sous tension. Vu : face où entre l'autre moitié.

| Contact | Signal | Fil |
|---|---|---|
| 1, seul, après l'étranglement | +12 V | 5, rouge |
| 2, au milieu | vide | – |
| 3, à l'autre bout | masse | 6, noir |

**ENTRÉE, moitié de la carte à fusibles**<br>MR30-M, mâle. Vu : face où entre l'autre moitié.

| Contact | Signal | Fil |
|---|---|---|
| 1, seul, après l'étranglement | +12 V | 7, rouge |
| 2, au milieu | vide | – |
| 3, à l'autre bout | masse | 8, noir |

**Carte à fusibles**<br>trous de 2,0 mm (SADDLE, IN) et de 1,5 mm (IN1), fils soudés. Vu : composants vers vous, fusibles en bas, les six pastilles sur le bord gauche.

| Contact | Signal | Fil |
|---|---|---|
| SADDLE + | + de la platine, après F1 | 9, rouge |
| SADDLE − | masse | 10, noir |
| IN − | masse | 8, noir |
| IN + | + venant de la bride | 7, rouge |
| IN1 − | masse | 12, noir |
| IN1 + | + de la monture, après F2 | 11, rouge |
| F1, gauche | sortie vers SADDLE + | – |
| F1, droite | arrivée du courant | – |
| F2, gauche | sortie vers IN1 + | – |
| F2, droite | arrivée du courant | – |

**PLATINE, moitié alimentation**<br>XT30U-F, femelle : le côté sous tension. Vu : face où entre l'autre moitié.

| Contact | Signal | Fil |
|---|---|---|
| bout carré, + moulé | +12 V | 9, rouge ; 33, rouge |
| bout biseauté | masse | 10, noir ; 34, noir |

**PLATINE, moitié platine**<br>XT30U-M, mâle. Vu : face où entre l'autre moitié.

| Contact | Signal | Fil |
|---|---|---|
| bout carré | +12 V | 13, rouge |
| bout biseauté | masse | 14, noir |

**Carte 12 V de la nouvelle platine**<br>trous de 2,0 mm, fils soudés. Vu : dessus, bord avant (prises) vers vous.

| Contact | Signal | Fil |
|---|---|---|
| W1, à gauche | +12 V | 13, rouge |
| W2, à droite | masse | 14, noir |

**Sortie XT60 de la nouvelle platine (J2)**<br>XT60PW-F, femelle. Vu : de l'extérieur.

| Contact | Signal | Fil |
|---|---|---|
| bout carré, à gauche | +12 V | – |
| bout arrondi, à droite | masse | – |

**Jack J3 de la nouvelle platine**<br>5,5 × 2,1 mm, 4 A au plus. Vu : de l'extérieur, à côté de la XT60.

| Contact | Signal | Fil |
|---|---|---|
| centre | +12 V | – |
| corps | masse | – |

**Jack J4 de la nouvelle platine**<br>5,5 × 2,1 mm, 4 A au plus. Vu : de l'extérieur, au bout à droite.

| Contact | Signal | Fil |
|---|---|---|
| centre | +12 V | – |
| corps | masse | – |

**Carte USB de la nouvelle platine**<br>trous de 0,9 mm, au pas de 2,0 mm, fils soudés. Vu : composants vers vous, prise USB-C devant, rangée de pastilles à gauche.

| Contact | Signal | Fil |
|---|---|---|
| BRAID | blindage | 15, tresse |
| GND | masse USB | 16, noir |
| D+ | D+ | 17, vert |
| D- | D− | 18, blanc |
| +5V | +5 V | 19, rouge |
| coque métallique de la prise USB-C | masse USB | – |

**Ancienne platine v2.0 (PCB07), H1**<br>2 × 3 trous, pas de 2,54 mm, au dos de la carte. Vu : dos de la carte, prises vers le bas.

| Contact | Signal | Fil |
|---|---|---|
| 1, en haut à gauche, pastille carrée | masse | 36, à confirmer |
| 2, en haut à droite | masse | 37, à confirmer |
| 3, au milieu à gauche | D+ | 38, bleu |
| 4, au milieu à droite | +12 V | 35, à confirmer |
| 5, en bas à gauche | +5 V | 40, à confirmer |
| 6, en bas à droite | D− | 39, jaune |

**H1, carte principale**<br>8 pastilles à souder, entre les bornes des deux moteurs. Vu : comme sur le plan de la carte : bornes des moteurs à gauche, interrupteur en bas à droite.

| Contact | Signal | Fil |
|---|---|---|
| 1, la seule carrée | masse | 41, noir |
| 2 | masse | 44, noir |
| 3 | signal, capteur AD | 43, jaune |
| 4 | signal, capteur DEC | 46, jaune |
| 5 | vide | – |
| 6 | vide | – |
| 7 | +5 V | 42, rouge |
| 8 | +5 V | 45, rouge |

**Carte capteur AD, J1**<br>JST SH, 4 contacts, pas de 1,0 mm. Vu : côté des composants, contact 1 du côté du bout de la carte.

| Contact | Signal | Fil |
|---|---|---|
| 1 | masse | 41, noir |
| 2 | +5 V | 42, rouge |
| 3 | vide | – |
| 4 | signal | 43, jaune |

**Carte capteur DEC, J1**<br>JST SH, 4 contacts, pas de 1,0 mm. Vu : côté des composants, contact 1 du côté du bout de la carte.

| Contact | Signal | Fil |
|---|---|---|
| 1 | masse | 44, noir |
| 2 | +5 V | 45, rouge |
| 3 | vide | – |
| 4 | signal | 46, jaune |

## Contrôle au multimètre

Alimentation débranchée, multimètre sur « continuité ». Les réponses attendues sont calculées à partir de la liste de coupe. Les guides donnent en plus les contrôles sous tension.

### Câble d'alimentation

Batterie débranchée, F0 en place.

| Entre | et | Attendu | Remarque |
|---|---|---|---|
| batterie, + | fiche XT60H-F, + | **bip** | sans le fusible, le bip doit cesser |
| batterie, − | fiche XT60H-F, − | **bip** |  |
| batterie, + | fiche XT60H-F, − | aucun bip |  |
| fiche XT60H-F, + | fiche XT60H-F, − | aucun bip |  |

Batterie : touchez la borne ou la fiche du câble, jamais la batterie elle-même.

### Bride sur l'établi, sans F3

F3 est retiré.

| Entre | et | Attendu | Remarque |
|---|---|---|---|
| prise XT60E1-M, + | ENTRÉE, MR30-FB, contact 1 | aucun bip | un bip : F3 est contourné, ne pas continuer |
| prise XT60E1-M, − | ENTRÉE, MR30-FB, contact 3 | **bip** |  |
| prise XT60E1-M, + | prise XT60E1-M, − | aucun bip |  |
| ENTRÉE, MR30-FB, contact 2 | ENTRÉE, MR30-FB, contact 1 | aucun bip |  |
| ENTRÉE, MR30-FB, contact 2 | ENTRÉE, MR30-FB, contact 3 | aucun bip |  |
| F3, contact de gauche | métal nu de la bride | aucun bip | toucher la bride dans un trou taraudé M5 |
| F3, contact de droite | métal nu de la bride | aucun bip |  |
| prise XT60E1-M, − | métal nu de la bride | aucun bip |  |

### Bride sur l'établi, avec F3

F3 est en place.

| Entre | et | Attendu | Remarque |
|---|---|---|---|
| prise XT60E1-M, + | ENTRÉE, MR30-FB, contact 1 | **bip** |  |

### Carte à fusibles et ses câbles, sans F1 ni F2

Rien n'est branché, F1 et F2 sont retirés.

| Entre | et | Attendu | Remarque |
|---|---|---|---|
| ENTRÉE, MR30-M, contact 1 | carte à fusibles, `IN` + | **bip** |  |
| ENTRÉE, MR30-M, contact 3 | carte à fusibles, `IN` − | **bip** |  |
| ENTRÉE, MR30-M, contact 2 | ENTRÉE, MR30-M, contact 1 | aucun bip |  |
| ENTRÉE, MR30-M, contact 2 | ENTRÉE, MR30-M, contact 3 | aucun bip |  |
| ENTRÉE, MR30-M, contact 1 | ENTRÉE, MR30-M, contact 3 | aucun bip |  |
| ENTRÉE, MR30-M, contact 1 | F1, contact de droite | aucun bip | et pas 0 Ω : sinon le module Pololu est à l'envers |
| ENTRÉE, MR30-M, contact 3 | PLATINE, XT30U-F, − | **bip** |  |
| ENTRÉE, MR30-M, contact 3 | fiche de IN1, contact 1 | **bip** |  |
| F1, contact de gauche | PLATINE, XT30U-F, + | **bip** |  |
| F2, contact de gauche | fiche de IN1, contact 2 | **bip** |  |
| F1, contact de gauche | F1, contact de droite | aucun bip |  |
| F2, contact de gauche | F2, contact de droite | aucun bip |  |
| PLATINE, XT30U-F, + | PLATINE, XT30U-F, − | aucun bip |  |
| fiche de IN1, contact 2 | fiche de IN1, contact 1 | aucun bip | un bip très court est normal : les condensateurs se chargent |

Puis, multimètre sur « diode » : pointe rouge sur `IN` +, pointe noire sur le contact de droite de F1. Attendu : environ 0,4 à 0,7 V, et rien avec les pointes inversées. Cela prouve que le module Pololu est dans le bon sens.

### Nouvelle platine, fils USB

Tiroir encore ouvert, adaptateur soudé, rien n'est branché. Ce sont les seuls contrôles qui montrent deux fils USB échangés.

| Entre | et | Attendu | Remarque |
|---|---|---|---|
| carte USB, P2 `GND` | adaptateur PCB09, `GND` | **bip** |  |
| carte USB, P3 `D+` | adaptateur PCB09, `D+` | **bip** |  |
| carte USB, P4 `D-` | adaptateur PCB09, `D-` | **bip** |  |
| carte USB, P5 `+5V` | adaptateur PCB09, `V.USB` | **bip** |  |
| carte USB, P1 `BRAID` | adaptateur PCB09, `GND` | **bip** |  |
| adaptateur PCB09, `GND` | adaptateur PCB09, au dos, contact 3 | **bip** | aucun bip : adaptateur sans masse, voir le piège de PCB09 |
| adaptateur PCB09, `V.USB` | adaptateur PCB09, `GND` | aucun bip |  |
| adaptateur PCB09, `D+` | adaptateur PCB09, `D-` | aucun bip |  |
| adaptateur PCB09, `D+` | adaptateur PCB09, `GND` | aucun bip |  |
| adaptateur PCB09, `D-` | adaptateur PCB09, `GND` | aucun bip |  |
| adaptateur PCB09, `V.USB` | adaptateur PCB09, `D+` | aucun bip |  |
| adaptateur PCB09, `V.USB` | adaptateur PCB09, `D-` | aucun bip |  |

La tresse et le fil noir relient les mêmes pastilles : le multimètre ne voit pas si l'un des deux est coupé. Tirez doucement sur chacun.

### Nouvelle platine, 12 V

Tiroir fermé, adaptateur soudé, rien n'est branché.

| Entre | et | Attendu | Remarque |
|---|---|---|---|
| PLATINE, XT30U-M, + | sortie XT60, + | **bip** |  |
| PLATINE, XT30U-M, + | jack J3, centre | **bip** |  |
| PLATINE, XT30U-M, + | jack J4, centre | **bip** |  |
| PLATINE, XT30U-M, − | sortie XT60, − | **bip** |  |
| PLATINE, XT30U-M, − | jack J3, corps | **bip** |  |
| PLATINE, XT30U-M, − | jack J4, corps | **bip** |  |
| PLATINE, XT30U-M, + | PLATINE, XT30U-M, − | aucun bip |  |
| coque de la prise USB-C de la platine | adaptateur PCB09, `GND` | **bip** |  |
| PLATINE, XT30U-M, + | adaptateur PCB09, `V.USB` | aucun bip | un bip : du 12 V irait dans le Teensy, ne pas brancher |
| PLATINE, XT30U-M, + | adaptateur PCB09, `D+` | aucun bip |  |
| PLATINE, XT30U-M, + | adaptateur PCB09, `D-` | aucun bip |  |
| PLATINE, XT30U-M, + | adaptateur PCB09, `GND` | aucun bip |  |
| PLATINE, XT30U-M, − | adaptateur PCB09, `GND` | aucun bip | ici, les deux masses sont séparées |

### Câble de IN1 vers la XT30 (kit Platine sans le kit Alimentation)

Rien n'est branché, fusible de 3 A en place.

| Entre | et | Attendu | Remarque |
|---|---|---|---|
| fiche de IN1, contact 2 | PLATINE, XT30U-F, + | **bip** | sans le fusible, le bip doit cesser |
| fiche de IN1, contact 1 | PLATINE, XT30U-F, − | **bip** |  |
| fiche de IN1, contact 2 | fiche de IN1, contact 1 | aucun bip |  |

Puis branchez la XT30 et la fiche de IN1, sans l'adaptateur USB. Le centre de la prise jack `DC1` doit biper avec le + de la sortie XT60 de la platine, et son corps avec le −. Ce centre ne doit biper avec aucune pastille de l'adaptateur.

### Platine v2.0 avec sa nouvelle XT30 (kit Alimentation sans le kit Platine)

Rien n'est branché. Pour la monture v2.0 seule, voir le [guide de câblage v2.0](../../../../hemy-v2.0/wiring.md#saddle-harness) (en anglais).

| Entre | et | Attendu | Remarque |
|---|---|---|---|
| PLATINE, XT30U-M, + | ancien jack, centre | **bip** |  |
| PLATINE, XT30U-M, − | ancien jack, corps | **bip** |  |
| PLATINE, XT30U-M, + | PLATINE, XT30U-M, − | aucun bip |  |
| PLATINE, XT30U-M, + | adaptateur PCB09, `V.USB` | aucun bip | un bip : du 12 V irait dans le Teensy, ne pas brancher |
| PLATINE, XT30U-M, + | adaptateur PCB09, `D+` | aucun bip |  |
| PLATINE, XT30U-M, + | adaptateur PCB09, `D-` | aucun bip |  |
| PLATINE, XT30U-M, + | adaptateur PCB09, `GND` | aucun bip |  |
| adaptateur PCB09, `GND` | ancien jack, corps | **bip** | ici, les deux masses sont reliées |
| ancienne platine, H1, contact 3 | adaptateur PCB09, `D+` | **bip** |  |
| ancienne platine, H1, contact 5 | adaptateur PCB09, `V.USB` | **bip** |  |
| ancienne platine, H1, contact 6 | adaptateur PCB09, `D-` | **bip** |  |
| adaptateur PCB09, `GND` | adaptateur PCB09, au dos, contact 3 | **bip** | aucun bip : adaptateur sans masse, voir le piège de PCB09 |
| adaptateur PCB09, `V.USB` | adaptateur PCB09, `GND` | aucun bip |  |
| adaptateur PCB09, `D+` | adaptateur PCB09, `D-` | aucun bip |  |
| adaptateur PCB09, `D+` | adaptateur PCB09, `GND` | aucun bip |  |
| adaptateur PCB09, `D-` | adaptateur PCB09, `GND` | aucun bip |  |
| adaptateur PCB09, `V.USB` | adaptateur PCB09, `D+` | aucun bip |  |
| adaptateur PCB09, `V.USB` | adaptateur PCB09, `D-` | aucun bip |  |

### Faisceau complet, kits Alimentation et Platine

F1, F2 et F3 sont en place. Tout est branché, sauf l'adaptateur USB, qui reste hors de U13. L'alimentation reste débranchée. À refaire après avoir tourné DEC de −180° à +180°, et juste avant de brancher l'adaptateur : dans le guide du kit Platine, entre les étapes 29 et 30.

| Entre | et | Attendu | Remarque |
|---|---|---|---|
| prise XT60E1-M, − | sortie XT60, − | **bip** |  |
| F1, contact de droite | sortie XT60, + | **bip** |  |
| F2, contact de droite | DC1, centre | **bip** |  |
| prise XT60E1-M, + | sortie XT60, + | aucun bip | normal : le module Pololu est entre les deux |
| prise XT60E1-M, + | prise XT60E1-M, − | aucun bip |  |
| F1, contact de droite | prise XT60E1-M, − | aucun bip | un bip très court est normal : les condensateurs se chargent |
| F1, contact de droite | adaptateur PCB09, `V.USB` | aucun bip | un bip : du 12 V irait dans le Teensy, ne pas brancher |
| F1, contact de droite | adaptateur PCB09, `D+` | aucun bip |  |
| F1, contact de droite | adaptateur PCB09, `D-` | aucun bip |  |
| F1, contact de droite | adaptateur PCB09, `GND` | aucun bip |  |
| prise XT60E1-M, − | adaptateur PCB09, `GND` | aucun bip | ici, les deux masses sont séparées |
| prise XT60E1-M, + | métal nu de la monture | aucun bip | toucher une entretoise en laiton ou un trou taraudé |
| F1, contact de droite | métal nu de la monture | aucun bip |  |
| prise XT60E1-M, − | métal nu de la monture | à confirmer | un bip est possible : la masse de la carte principale touche peut-être le métal |

Avec la platine v2.0, faites les mêmes contrôles sur son jack. Une seule réponse change : le − de la prise bipe avec `GND` de l'adaptateur.

### Capteurs du kit Home

Alimentation débranchée. Chaque câble est soudé sur H1 et enfiché dans sa carte capteur. Touchez les pattes de `J1`, sur la carte capteur.

| Entre | et | Attendu | Remarque |
|---|---|---|---|
| capteur AD, J1, contact 1 | H1, carte principale, contact 1 | **bip** |  |
| capteur AD, J1, contact 2 | H1, carte principale, contact 7 | **bip** |  |
| capteur AD, J1, contact 3 | H1, carte principale, contact 1 | aucun bip |  |
| capteur AD, J1, contact 3 | H1, carte principale, contact 7 | aucun bip |  |
| capteur AD, J1, contact 3 | H1, carte principale, contact 3 | aucun bip |  |
| capteur AD, J1, contact 4 | H1, carte principale, contact 3 | **bip** |  |
| capteur DEC, J1, contact 1 | H1, carte principale, contact 2 | **bip** |  |
| capteur DEC, J1, contact 2 | H1, carte principale, contact 8 | **bip** |  |
| capteur DEC, J1, contact 3 | H1, carte principale, contact 2 | aucun bip |  |
| capteur DEC, J1, contact 3 | H1, carte principale, contact 8 | aucun bip |  |
| capteur DEC, J1, contact 3 | H1, carte principale, contact 4 | aucun bip |  |
| capteur DEC, J1, contact 4 | H1, carte principale, contact 4 | **bip** |  |
| H1, carte principale, contact 1 | H1, carte principale, contact 2 | **bip** | normal : les deux sont la masse |
| H1, carte principale, contact 7 | H1, carte principale, contact 8 | **bip** | normal : les deux sont le +5 V |
| H1, carte principale, contact 1 | H1, carte principale, contact 7 | aucun bip |  |
| H1, carte principale, contact 1 | H1, carte principale, contact 3 | aucun bip |  |
| H1, carte principale, contact 3 | H1, carte principale, contact 4 | aucun bip |  |
| H1, carte principale, contact 3 | H1, carte principale, contact 5 | aucun bip |  |
| H1, carte principale, contact 2 | H1, carte principale, contact 4 | aucun bip |  |
| H1, carte principale, contact 4 | H1, carte principale, contact 6 | aucun bip |  |
| H1, carte principale, contact 5 | H1, carte principale, contact 7 | aucun bip |  |
| H1, carte principale, contact 6 | H1, carte principale, contact 8 | aucun bip |  |

Si un contact ne bipe pas avec la pastille prévue, les couleurs de ce câble sont différentes : fiez-vous aux contacts, pas aux couleurs.

## Ce qui n'est pas connu

| Point | Ce qu'il faut mesurer ou vérifier |
|---|---|
| Forme des fils dans la monture | Calculée pour des fils silicone de 3 mm. Les vôtres peuvent être plus raides ou plus souples. Faites les contrôles : bande de 1 mm au-dessus de la grande poulie AD, bande de papier devant la plaque inférieure, et 3,4 mm environ entre un fil et une poulie. |
| Fils 13 et 14 sans le kit Alimentation | Les 65 mm et 110 mm n'ont pas de plage calculée. Essayez le chemin avec une ficelle avant de couper. |
| Câble USB, fils 15 à 19 | À lire sur la fiche du câble acheté : son diamètre (4,7 mm au plus) et la torsion de ±180° qu'il accepte. Sa durée de vie en torsion n'est pas connue : regardez-le chaque année. |
| Fils 11 et 12 | Leur chemin est calculé, pas leur forme : 100 mm de fil sous tension, avec les condensateurs. Vérifiez qu'ils restent loin de la courroie DEC, plaque supérieure fermée. |
| IN1 et sa fiche | Référence et courant admis. Ils portent jusqu'à 3 A derrière un fusible de 5 A. Mesurez leur température après une heure à 3 A. |
| Marques + et − des XT60 et XT30 | Un + moulé n'a été vu que sur la XT30U-F. Sur les autres, contrôlez au multimètre, les deux moitiés branchées. |
| MR30 | Amass ne marque aucune polarité : + sur le contact seul est un choix de ce projet. Sur une vraie paire, vérifiez que l'étranglement est en face du même contact sur les deux moitiés, et qu'un fil 16 AWG entre dans les fûts à souder. |
| Longueurs à dénuder et gaines | Marquées « à confirmer » dans la liste. Le diamètre de la gaine dépend des fûts à souder : essayez sur la pièce avant de souder. |
| Diamètre des fils 14 et 18 AWG | 3,5 mm et 2,3 mm sont supposés. Mesurez vos fils. |
| Fils des moteurs et du frein | Section et longueur réelles, et résistance de la bobine du frein (entre les deux fils jaunes). |
| Faisceau de la platine v2.0, fils 35 à 40 | Section, longueur, et lequel des fils blanc et noir est le +. Mesurez de la fiche de IN1 au centre du jack de la platine. |
| Câble de IN1 vers la XT30, fils 32 à 34 | Longueur : à mesurer dans la monture. La taille (18 AWG) et les couleurs sont le choix de ce schéma : deux fils 16 AWG (3,0 mm) sont trop gros pour une fiche au pas de 2,54 mm. |
| Câble d'alimentation à fiche jack, et adaptateur vers la XT60 | Section du fil : aucun guide ne la donne. Le fil doit supporter plus que son fusible de 5 A. |
| Ancienne bride v2.0 (PCB08) | Son câble vers la carte principale n'est documenté nulle part. Le kit Alimentation le supprime. |
| Masse et métal de la monture | La masse de la carte principale touche peut-être le métal par ses vis. Mesurez entre la broche 1 de IN1 et du métal nu, alimentation débranchée. |
| Fil 16, masse USB | Aucun fusible ne le protège si le fil 14 casse : le courant de la platine peut alors passer par ce fil fin. Le guide du kit Platine donne le contrôle à refaire chaque année. |
| Courbes serrées | Rayons calculés : environ 4 mm pour le fil 6 derrière la prise XT60 (pliez-le avant de le souder, ne tirez plus dessus ensuite), 7 mm pour le fil 4, 6 à 8 mm pour le câble USB dans sa boucle. Aux bouts de ENTRÉE et de PLATINE, les fils tournent plus court que 4 fois leur diamètre : gardez les gaines courtes, et vérifiez que la plaque inférieure n'appuie pas dessus. |

Les dessins et les tableaux de cette page viennent d'une seule table de données : [kits/wiring/source](../../../../upgrades/wiring/source/README.md) (en anglais). Pour corriger une valeur, changez-la là.
