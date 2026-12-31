# Polar Base

[Accueil](../README.fr.md) · **Polar Base** · [Pièces](parts.fr.md) · [Acheter](buy.fr.md) · [Construire](build.fr.md) · [Utiliser](use.fr.md) · *[In English](README.md)*

**L'ordinateur pointe votre monture vers le pôle. Fini, les petits coups dans le trépied.**

Une monture ne suit le ciel que si son axe AD (RA en anglais, le nom gravé et imprimé) vise le pôle céleste, le point autour duquel le ciel semble tourner. C'est la mise en station. La Polar Base se place entre le trépied et la monture. Deux petits moteurs inclinent et tournent l'ensemble. KStars ou N.I.N.A., deux logiciels gratuits, photographient le ciel et mesurent l'erreur. La base la corrige.

<img src="pictures/hero.jpg" width="900" alt="La Polar Base seule, vue du sud : le plateau qui porte la monture, le capot sur les deux moteurs et l'électronique dessous">

> [!NOTE]
> <!-- same: state -->
> **Conçu, dessiné et vérifié en 3D. Personne n'en a encore construit :** attendez le premier prototype avant de commander des pièces. Une idée, une remarque ? [Écrivez-nous](https://github.com/polvinc/HEMY/issues).
>
> **Le [programme](erb/firmware/README.md) qui commande les moteurs est prêt, mais il n'a été essayé que sur une base simulée.** La base se règle aussi à la main : vous pouvez acheter les moteurs et la carte plus tard.

## Ses atouts

- **Rien à bloquer.** Des ressorts tiennent le réglage : pôle trouvé, c'est fini.
- **Elle tient sans courant.** Deux filetages portent la charge, pas les moteurs.
- **Tout est couvert.** Un seul capot sur les deux moteurs, leurs courroies et leurs poulies. L'électronique est dans un tiroir qui sort par le sud.
- **Rien ne pend sous la tête du trépied.** Avec les moteurs, la base repose sur quatre entretoises en acier, et l'électronique est logée entre elles.
- **De la place pour un gros tube.** Les deux moteurs sont côte à côte, au sud. Avec HEMY v2.1, à 48° de latitude, où que tourne la monture, le capot dépasse de moins de 5 mm la face de la platine, la pince qui tient le télescope.
- **Un seul câble** de HEMY v2.1 apporte le 12 V et les ordres.
- **Petite et légère :** 1,11 kg à la main, environ 2,2 kg avec moteurs, électronique et capot.
- **Facile à fabriquer.** Ni colle ni ajustement serré, roues dentées et courroies du commerce. Tout se redémonte.
- **Elle marche aussi à la main,** même avec ses moteurs : coupez l'interrupteur, et un doigt tourne les deux couronnes par les encoches du capot. Aucun outil. Une réglette montre la latitude.
- **Les moteurs peuvent venir plus tard.**

<img src="pictures/clearance.jpg" width="700" alt="Vue du sud, avec un gros tube sur la monture : le capot des moteurs reste à distance du tube">

## Comment ça marche

<img src="pictures/motions.jpg" width="900" alt="Les deux mouvements avec des flèches : la molette d'altitude incline la monture, la molette d'azimut la tourne">

- **Altitude, de haut en bas :** la molette est l'écrou d'une tige filetée. Elle tourne, la tige monte ou descend, la monture s'incline.
- **Azimut, de gauche à droite :** la molette tourne une vis, qui pousse la partie haute autour d'un roulement à billes.

Chaque moteur entraîne sa molette par une courroie crantée. **Voir tourner les molettes, les courroies et les pivots :** [film](../media/hemy-v2.1-film/HEMY-v2.1-film-fr.mp4), à partir de 2 min 01. **À la main, avec un doigt :** à partir de 3 min 07.

<img src="pictures/overview.jpg" width="900" alt="La base avec des repères de 1 à 12, à gauche avec son capot dessiné en verre">

| | | | |
|---|---|---|---|
| **1** | plaque de trépied | **6** | molette d'azimut |
| **2** | plateau d'azimut | **7** | moteur d'altitude |
| **3** | joues | **8** | moteur d'azimut |
| **4** | plateau basculant, porte la monture | **9** | électronique, dans son tiroir |
| **5** | molette d'altitude | **10** | ressorts des vis de maintien |
| **11** | plaque rehausse et ses quatre entretoises | **12** | capot des moteurs, dessiné en verre sur l'image de gauche |

## Les chiffres, calculés

1° = 60 minutes d'arc, 1 minute = 60 secondes d'arc.

| | |
|---|---|
| Latitude | 30,5 à 60,5°. Une tige filetée fait 36,1 à 52,5°, toute la France ; deux autres, sciées dans la même barre, font le reste |
| Azimut | ± 6° |
| Un tour de molette | altitude 44 à 49 minutes d'arc, azimut 99 |
| Un pas entier de moteur | altitude 3,6 secondes d'arc, azimut 7,9 |
| Jeu quand on repart en arrière | altitude 0 à 0,5 minute d'arc, vis coniques et serrages réglés comme aux étapes 9 et 19 ; azimut 7 à 15, avec un contre-écrou à ressorts : finissez toujours dans le même sens |
| 1 N·m sur le télescope déplace la visée de | avec moteurs 6,3 secondes d'arc en altitude, 4,9 sur le côté ; à la main 5,8 et 4,0. Sous HEMY v2.1 (huit vis) |
| Taille à 48° | avec moteurs 134 × 185 × 159 mm, à la main 125 × 114 × 119 |
| Pièces à faire | avec moteurs 9 en aluminium et 8 imprimées, à la main 7 et 4 |

> [!WARNING]
> **La base porte ce que porte la monture : 10,7 kg au plus à 48° de latitude, 9,8 kg à 43°,** télescope, caméra et accessoires compris, tant que votre monture n'a pas passé l'essai du frein. Plus près de l'équateur, c'est [moins](use.fr.md#première-visée). Centre de gravité à 20 cm au plus de la platine, mesuré comme dans l'[essai du frein de votre monture](../hemy-v2.1/use.fr.md#lessai-du-frein).

## Avec quel matériel

| Vous avez | |
|---|---|
| **HEMY v2.1** | Faite pour elle. Un seul câble, aucun autre fil sur le trépied |
| **HEMY v2.0** | Oui, à la place de la plaque Vixen. Ordres par USB, 12 V par un câble séparé avec un fusible de 3 A. Avec la bride du [kit Alimentation](../upgrades/power/README.fr.md), deux vis de plus : environ 1,6 fois plus rigide sur le côté. |
| **Une autre monture** | Si vous redessinez le plateau PL-B04, avec les trous de son pied |
| **Un trépied** | Trois M6 sur un cercle de 60 mm, ou une vis 3/8". Avec les moteurs, n'importe quelle tête : rien ne pend sous la base. À la main, une tête de 130 mm de large au plus |
| **Un gros tube** | Oui. Laissez de la place entre le tube et la platine : à 48° de latitude, [10 mm avec HEMY v2.1, 20 mm avec la v2.0](use.fr.md#un-gros-tube). Davantage aux latitudes plus hautes |

La base n'est pas étanche, même avec son capot : sortez-la pour la nuit, pas pour la saison.

## L'électronique

<img src="pictures/wiring.svg" width="800" alt="Schéma : la carte ERB, les deux moteurs, et le câble de la monture ou bien 12 V et USB">

Une carte commande les deux moteurs : la **FYSETC ERB V2.0**. Son programme vient d'[OAPA](https://github.com/michelebergo/oapa-firmware), de Michele Bergo : merci ! KStars et N.I.N.A. connaissent déjà OAPA. [La version pour cette carte](erb/firmware/README.md) obéit aussi à votre téléphone, à travers HEMY v2.1. D'abord, [essayez la carte sur la table](erb/README.md) (pages en anglais).

## La suite

**[Voir chaque pièce avec son numéro](parts.fr.md)** → **[Acheter](buy.fr.md)** → **[Construire](build.fr.md)** → **[Utiliser](use.fr.md)**

De plus près : [base complète, STEP](step/HEMY%20Polar%20Base%20complete%20at%2048%20deg.step?raw=true) · [FreeCAD](../freecad/README.md) · [calculs et vérifications](cad/README.md) (en anglais)
