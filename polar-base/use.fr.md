# Utiliser la Polar Base

[Accueil](../README.fr.md) · [Polar Base](README.fr.md) · [Pièces](parts.fr.md) · [Acheter](buy.fr.md) · [Construire](build.fr.md) · **Utiliser** · *[In English](use.md)*

> [!WARNING]
> <!-- same: dec -->
> **L'axe DEC n'a pas de frein.** Équilibrez le tube. Tenez-le de la mise sous tension jusqu'au début du suivi, et quand vous coupez le courant.
>
> **Télescope monté, ne soulevez, ne traînez et ne tournez jamais le trépied.** Sur le trépied, ne desserrez jamais la tige filetée, une vis conique ou une vis du pivot : rien d'autre ne tient la monture.

## Sur le trépied

<img src="pictures/tripod.jpg" width="700" alt="La base sur un trépied, vue de dessus : un pied au sud, sous les moteurs">

Télescope démonté. La monture et la base restent ensemble. **Une deuxième personne les tient jusqu'au serrage de la vis :** elles peuvent basculer.

1. **Un pied vers le sud,** sous les moteurs, à l'opposé du pôle. Mettez la tête de niveau. **À la main, sans la plaque rehausse :** une tête de 130 mm de large au plus, car la molette d'azimut descend 1,7 mm plus bas que la base. Une tête plus large ? Ajoutez la plaque rehausse PL-B08 et ses quatre entretoises.
2. Serrez la vis 3/8" **à la clé,** 12 N·m. Avec les moteurs, 10 à 12 mm de prise, **jamais plus :** une vis plus longue touche la carte. À la main : 10 à 16 mm. Ou bien, si votre trépied les a, trois M6 : 5 N·m, 6 à 9 mm de prise, jamais plus.
3. Tracez un trait à cheval sur la plaque du bas et la tête : il montre si la base tourne. Attachez le câble de sécurité entre la monture et la tête.
4. **Essai de basculement,** à chaque nouveau télescope. Une personne le tient, tourné sur le côté. L'autre le tire doucement vers l'extérieur, entre deux pieds, avec un peson. Un pied s'allège avant 3 kg ? Suspendez un poids sous le trépied. Trépied léger de 6 kg, pieds à 45 cm du centre : prévoyez 2 à 6 kg à suspendre. Pieds à 60 cm : sans doute rien (calculé).

Ne sautez jamais l'étape 4 : avec les moteurs, la monture est 41 mm plus haut.

## Première visée

1. **Azimut au milieu :** tournez la molette jusqu'à ce que les côtés des deux plaques sous les joues, PL-B02 et PL-B01, soient alignés. L'ongle, passé sur le joint, sent une marche de 0,1 mm : c'est 0,15°.
2. **Altitude :** tournez la molette jusqu'à ce que la réglette PL-P21 montre votre latitude. Lisez-la bien en face, par le sud, là où le bord du haut de l'étrier PL-B05 croise les graduations : à gauche, un trait vaut un degré. C'est juste à un demi-degré près environ, assez pour commencer.

   **Plus fin, et pour la carte :** la cote de ce tableau, au pied à coulisse le long de la tige filetée, de l'écrou sous la barre PL-B06 jusqu'au métal de l'étrier ([vue en coupe](pictures/section.png) : *altitude bar* = barre, *yoke* = étrier). Le côté droit de la réglette la montre à un demi-millimètre près.

   | Latitude | 31° | 33° | 35° | 38° | 40° | 43° | 45° | 48° | 50° | 55° | 60° |
   |---|---|---|---|---|---|---|---|---|---|---|---|
   | Cote, mm | 39,2 | 36,8 | 34,3 | 30,6 | 28,0 | 24,2 | 21,6 | 17,7 | 15,0 | 8,3 | 1,5 |

3. **Nord :** tournez le trépied jusqu'à ce que l'axe AD (RA en anglais, le nom gravé et imprimé) vise le pôle, à 1° près. Ensuite, montez le télescope.

| Tige, à changer [sur l'établi](build.fr.md) | Latitude |
|---|---|
| **104,** 113 mm de long, avec sa butée de deux écrous | **36,1 à 52,5°**, toute la France |
| **91,** 100 mm de long | 46,4 à 60,5° |
| **111,** 120 mm de long, avec sa butée de trois écrous | 30,5 à 47,8° |

**Poids au plus :** 15 kg à partir de 48° de latitude, 14,9 kg à 43°, 13,3 kg à 35°, 12,5 kg à 30°, avec le centre de gravité à 15 cm au plus de la platine. Autres distances : [le tableau de la monture](../hemy-v2.1/use.fr.md#ce-quelle-peut-porter).

## À la main

KStars ou N.I.N.A. mesure l'erreur, vous tournez les molettes.

1. Lancez la mise en station. KStars : module Align, Polar Alignment. N.I.N.A. : Three Point Polar Alignment.
2. Après trois images, lisez les deux erreurs.
3. L'altitude d'abord, puis l'azimut. L'azimut finit dans le sens horaire.
4. Nouvelle image. Recommencez jusqu'à 2 ou 3 minutes d'arc.
5. Mesurez encore une fois depuis le début.

**Moteurs en place, ça marche aussi, sans outil et sans retirer le capot.** Coupez d'abord l'interrupteur : des courroies tournent derrière les encoches. Un doigt pousse les dents de la couronne, comme la molette d'un cadenas à chiffres :

| Réglage | Encoche dans le capot | Poussez | Une poussée |
|---|---|---|---|
| **Altitude,** couronne PL-P04 | sur le toit | vers la droite quand vous regardez le nord, `LAT +` : la latitude monte. Vers la gauche : elle descend | environ 0,15° |
| **Azimut,** couronne PL-P20 | sur le côté ouest | vers le haut, `W` : l'axe va vers l'ouest. Vers le bas, `E` : vers l'est | environ 0,25° |

Un nouveau lieu, 5° de latitude plus loin ? Environ 35 poussées. Ensuite, la carte ne sait plus où est la base : [redites-le-lui](#avec-les-moteurs).

| Molette | Un tour | Une dent | Dans le sens horaire |
|---|---|---|---|
| **Altitude** | 44 à 49 minutes d'arc | moins de 1 | vue de dessus : l'axe **descend** |
| **Azimut** | 99 minutes d'arc | 1,6 | vue du côté de la molette : l'axe va vers l'**ouest** |

**Azimut : finissez toujours dans le sens horaire.** Trop loin ? Reculez d'un tiers de tour et revenez : le jeu disparaît. Arrêtez-vous à 2 ou 3 minutes d'arc : l'autoguidage fait le reste.

## Avec les moteurs

> [!CAUTION]
> **Pas de fin de course : la base ne sait que ce que vous lui dites.** Gardez une main sur l'interrupteur, côté sud : c'est votre arrêt d'urgence. Coupez-le dès que le pôle est trouvé. Ne branchez et ne débranchez jamais un moteur sous 12 V.
>
> **Avec HEMY v2.1, la base ne bouge jamais en même temps que la monture :** pendant un pointage ou un déplacement aux touches, elle refuse, et s'arrête si elle bougeait. Elle s'arrête aussi, en moins d'une seconde, si la monture s'éteint. Le bouton de la monture coupe les deux : à l'allumage suivant, confirmez la place de la base.

Le programme de la carte n'a été essayé que sur une base simulée : faites son [premier démarrage](erb/firmware/README.md#first-start) (en anglais) moteurs sur la table.

**D'abord, dites à la base où elle est.** Avec HEMY v2.1, sur votre téléphone : [page web de la monture](../firmware/README.fr.md#la-page-web), onglet **Base.** Il a aussi des flèches pour bouger la base, et STOP. Sans lui, KStars fermé, utilisez [hemy_base.py](firmware/tools/hemy_base.py) dans un terminal (il faut Python 3). NOM est le port USB de la base, ou le deuxième port de la monture, `COM5` par exemple. Sous Windows, tapez une fois `python -m pip install pyserial` :

| Quand | `python3 hemy_base.py --port NOM` et |
|---|---|
| Une fois, et à chaque nouvelle tige | `rod 104`, `rod 91` ou `rod 111` |
| Chaque soir | `gap 17.7 middle`, avec **votre** cote, à 0,3 mm près, un point à la place de la virgule |
| Molettes pas touchées | `confirm` |

Puis les réglages. Ceux de KStars ont été essayés avec une base simulée :

| | KStars, module Align | N.I.N.A., Three Point Polar Alignment |
|---|---|---|
| Version | **3.8.6 ou plus :** de 3.8.2 à 3.8.5, la correction part à l'envers. Sous Linux, INDI 2.2.6 ou plus | – |
| Appareil | auxiliaire `OAPA`, 115200 bauds, `Auto Search` désactivé | panneau OAPA, monture connectée d'abord |
| Calibration, vitesse | **300** et **300**, 2000 | **300** deux fois, `Steps/arcmin`, 2000 |
| Correction | automatique, `Auto Change Direction` **désactivé**, `Success Threshold` **2**, délai 300 s | backlash `Off`, move cap 30 |

Port : le deuxième de HEMY v2.1, sinon l'USB de la base.

**Dans KStars :** Polar Alignment, méthode Plate Solve, **Start.** Après les trois images, **Refresh :** la base corrige jusqu'à 2 minutes d'arc. Elle a bougé de plus de 1° ? Recommencez.

Mouvement isolé dans KStars : remplissez les deux axes, 10° au plus. Sinon, il répète le dernier.

| Vous voyez | À faire |
|---|---|
| plus de 3° d'erreur, `beyond the soft limits` | télescope démonté, tournez le trépied |
| `rod not known`, `position unknown` | dites à la base où elle est |
| `the drivers do not answer` | regardez l'interrupteur et le fusible |
| **un moteur bourdonne** | **coupez tout de suite l'interrupteur.** Ramenez la molette à la main, cherchez ce qui touche, mesurez de nouveau la cote |

## Un gros tube

Le capot des moteurs dépasse un peu la face de la platine, de plus en plus quand la latitude augmente. Laissez cette place entre le tube et cette face :

| Latitude | HEMY v2.1 | HEMY v2.0 |
|---|---|---|
| jusqu'à 48° | **10 mm** | **20 mm** |
| de 48 à 57° | **20 mm** | **30 mm** |
| au-dessus de 57° | **25 mm** | **35 mm** |

5 mm de marge sont compris. La queue d'aronde et les colliers d'un télescope donnent souvent assez de place. Attachez le câble comme à [l'étape 21](build.fr.md#21-le-capot-sur-les-moteurs). De jour, tournez doucement la monture des deux côtés et regardez.

## Transport et entretien

Télescope démonté, 12 V coupé. À deux, retirez la monture et la base ensemble, et couchez-les. À l'arrivée, mesurez de nouveau la cote.

À chaque saison, et après un choc :

- [ ] traits de peinture alignés, couronne de la molette d'altitude et câble de sécurité intacts
- [ ] aucun jeu quand vous poussez le plateau basculant
- [ ] courroies tendues et entières, connecteurs secs
- [ ] graisse sur les deux filetages, pas sur la feuille de PTFE

**Après une chute,** démontez la base. Ne réutilisez jamais une pièce tordue ou fendue.
