# Polar Base

[Accueil](../README.fr.md) · **Polar Base** · [Acheter](buy.fr.md) · [Construire](build.fr.md) · [Utiliser](use.fr.md) · *[In English](README.md)*

**L'ordinateur pointe votre monture vers le pôle. Fini, les petits coups dans le trépied.**

Une monture ne suit le ciel que si son axe AD (RA en anglais, le nom gravé et imprimé) vise le pôle céleste, le point autour duquel le ciel semble tourner. C'est la mise en station. La Polar Base se place entre le trépied et la monture. Deux petits moteurs inclinent et tournent l'ensemble. KStars ou N.I.N.A., deux logiciels gratuits, photographient le ciel et mesurent l'erreur. La base la corrige.

<img src="pictures/hero.jpg" width="900" alt="La Polar Base seule, vue du sud : le plateau qui porte la monture, les deux moteurs côte à côte et le boîtier électronique dessous">

> [!NOTE]
> <!-- same: state -->
> **Conçu, dessiné et vérifié en 3D. Personne n'en a encore construit :** soyez parmi les premiers, et [racontez-nous](https://github.com/polvinc/HEMY/issues).

## Ses atouts

- **Rien à bloquer.** Des ressorts tiennent le réglage : pôle trouvé, c'est fini.
- **Elle tient sans courant.** Deux filetages portent la charge, pas les moteurs.
- **De la place pour un gros tube.** Moteurs côte à côte au sud, électronique dessous. Avec HEMY v2.1, à 48° de latitude, rien ne dépasse la face de la platine, la pince qui tient le télescope.
- **Un seul câble** de HEMY v2.1 apporte le 12 V et les ordres.
- **Petite et légère :** 1,07 kg à la main, 1,85 kg avec moteurs et électronique.
- **Facile à fabriquer.** Ni colle ni ajustement serré, roues dentées du commerce, même courroie sur les deux axes. Tout se redémonte.
- **Elle marche aussi à la main,** une molette par axe. Les moteurs peuvent venir plus tard.

<img src="pictures/clearance.jpg" width="700" alt="Vue de côté avec un gros tube sur la monture : les moteurs et le boîtier restent derrière la face de la platine">

## Comment ça marche

<img src="pictures/motions.jpg" width="900" alt="Les deux mouvements avec des flèches : la molette d'altitude incline la monture, la molette d'azimut la tourne">

- **Altitude, de haut en bas :** la molette est l'écrou d'une tige filetée. Elle tourne, la tige monte ou descend, la monture s'incline.
- **Azimut, de gauche à droite :** la molette tourne une vis, qui pousse la partie haute autour d'un roulement à billes.

Chaque moteur entraîne sa molette par une courroie crantée.

<img src="pictures/overview.jpg" width="900" alt="La base avec des repères de 1 à 10">

| | | | |
|---|---|---|---|
| **1** | plaque de trépied | **6** | molette d'azimut |
| **2** | plateau d'azimut | **7** | moteur d'altitude |
| **3** | joues | **8** | moteur d'azimut |
| **4** | plateau basculant, porte la monture | **9** | boîtier électronique |
| **5** | molette d'altitude | **10** | ressorts sous le plateau |

## Les chiffres, calculés

1° = 60 minutes d'arc, 1 minute = 60 secondes d'arc.

| | |
|---|---|
| Latitude | 30,5 à 60,5°, avec deux tiges filetées sciées dans une barre |
| Azimut | ± 6° |
| Un tour de molette | altitude 44 à 50 minutes d'arc, azimut 99 |
| Un pas entier de moteur | altitude 3,6 secondes d'arc, azimut 9,9 |
| Jeu quand on repart en arrière | altitude 0 à 0,5 minute d'arc, azimut 11 à 20 : finissez toujours dans le même sens |
| 1 N·m sur le télescope déplace la visée de | 5,8 secondes d'arc en altitude, 4,0 sur le côté, sous HEMY v2.1 (huit vis) |
| Taille à 48° | avec moteurs 144 × 169 × 159 mm, à la main 125 × 114 × 118 |
| Pièces à faire | avec moteurs 8 en aluminium et 4 imprimées, à la main 7 et 1 ou 2 |

> [!WARNING]
> **La base porte ce que porte la monture : 10,7 kg au plus à 48° de latitude, 9,8 kg à 43°,** télescope, caméra et accessoires compris, tant que votre monture n'a pas passé l'essai du frein. Plus près de l'équateur, c'est [moins](use.fr.md#première-visée).

## Avec quel matériel

| Vous avez | |
|---|---|
| **HEMY v2.1** | Faite pour elle. Un seul câble, aucun autre fil sur le trépied |
| **HEMY v2.0** | Oui, à la place de la plaque Vixen. Ordres par USB, 12 V par un câble séparé avec un fusible de 3 A. Avec la bride du [kit Alimentation](../upgrades/power/README.fr.md), deux vis de plus : environ 1,6 fois plus rigide sur le côté. Son bras de câble passe à 0,6 mm de la joue ouest : attachez le câble à son trou intérieur |
| **Une autre monture** | Si vous redessinez le plateau PL-B04, avec les trous de son pied |
| **Un trépied** | Trois M6 sur un cercle de 60 mm, ou une vis 3/8". Tête de Ø 136 mm au plus |
| **Un gros tube** | Oui. Au-dessus de 50° de latitude, laissez [20 mm](use.fr.md#un-gros-tube) entre le tube et la platine |

La base n'est pas étanche : sortez-la pour la nuit, pas pour la saison.

## L'électronique

<img src="pictures/wiring.svg" width="800" alt="Schéma : la carte ERB, les deux moteurs, et le câble de la monture ou bien 12 V et USB">

Une carte commande les deux moteurs : la **FYSETC ERB V2.0**. Son programme vient d'[OAPA](https://github.com/michelebergo/oapa-firmware), de Michele Bergo : merci ! KStars et N.I.N.A. connaissent déjà OAPA. La version pour cette carte est en cours. En attendant, [essayez-la sur la table](erb/README.md) (en anglais).

## La suite

**[Acheter](buy.fr.md)** → **[Construire](build.fr.md)** → **[Utiliser](use.fr.md)**

De plus près : [base complète, STEP](step/HEMY%20Polar%20Base%20complete%20at%2048%20deg.step?raw=true) · [FreeCAD](../freecad/README.md) · [calculs et vérifications](cad/README.md) (en anglais)
