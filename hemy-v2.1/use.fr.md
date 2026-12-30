# Utiliser la HEMY v2.1

[Accueil](../README.fr.md) · [HEMY v2.1](README.fr.md) · [Pièces](parts.fr.md) · [Acheter](buy.fr.md) · [Construire](build.fr.md) · [Câblage](wiring.fr.md) · **Utiliser** · *[In English](use.md)*

> [!WARNING]
> <!-- same: dec -->
> **L'axe DEC n'a pas de frein.** Équilibrez le tube. Tenez-le de la mise sous tension jusqu'au début du suivi, et quand vous coupez le courant.

## L'essai du frein

Courant coupé, un frein retient l'axe AD (RA en anglais, le nom gravé et imprimé), celui qui suit le ciel. Cet essai dit ce que votre propre monture peut porter.

<img src="pictures/brake-test.svg" width="760" alt="L'essai du frein vu de dessus : une barre dans la platine, un peson à 0,30 m de son milieu">

1. Portes fermées, monture fixée à un établi, courant coupé. Ni télescope ni contrepoids.
2. Serrez dans la platine une queue d'aronde rigide, le même rail que sous un télescope, qui dépasse 30 cm d'un côté, depuis le milieu. Tournez DEC jusqu'à ce que la barre soit d'équerre avec l'axe AD.
3. Accrochez un peson à la barre, à **0,30 m** du milieu de la platine.
4. Écartez-vous. Tirez doucement, d'équerre avec la barre, pour faire tourner AD : jusqu'à **87 N, soit 8,9 kg au peson** (26 N·m). Puis dans l'autre sens.

| AD | Ce que vous pouvez faire |
|---|---|
| tient à 87 N dans les deux sens | réussi : les lignes « réussi » plus bas |
| glisse entre 67 et 87 N | la ligne « avant l'essai » |
| glisse sous 67 N (6,8 kg) | **pas de télescope.** Contrôlez le frein, ses vis de pression, les poulies et la courroie AD |

Distance = de la platine au point où le tube s'équilibre avec sa caméra, **plus 1 cm.**

| Poids maximal, selon la latitude | 48° | 43° | 35° | 30° | 0° |
|---|---|---|---|---|---|
| **Avant l'essai,** distance de 20 cm au plus | 10,7 kg | 9,8 kg | 8,7 kg | 8,2 kg | 7,0 kg |
| **Réussi,** 15 cm au plus | 13 kg | 11,8 kg | 10,5 kg | 9,9 kg | 8,6 kg |
| **Réussi,** 12 cm au plus | 13 kg | 13 kg | 12,1 kg | 11,5 kg | 9,9 kg |

De 15 à 20 cm : toujours la première ligne. Au-delà de 20 cm : ne le montez pas. Entre deux colonnes : le poids le plus faible. Au-delà de 48° : celui de 48°. Refaites l'essai après tout travail sur le frein ou la courroie AD.

## L'essai d'une heure

Le boîtier fermé garde sa chaleur : quel courant la platine peut-elle donner ? **Avant cet essai : 5 A en tout, et pas en plein soleil.**

1. Alimentation débranchée, collez une sonde de thermomètre isolée sur la carte à fusibles. Sortez son fil par l'un des deux trous d'écoulement (retirez sa vis), loin des courroies. Fermez les portes.
2. Lancez le suivi, avec une alimentation de 11 A ou plus. Chargez la prise XT60 de la platine, par exemple avec des lampes 12 V : 2 A, puis 3,5, 5 et 7,5 A (90 W). À chaque fois, attendez que la température monte de moins de 1 °C en 10 minutes.
3. **Arrêtez à 60 °C.** Pour chaque courant, notez l'écart entre la carte et l'air du dehors.
4. L'air du dehors + cet écart doit rester sous 60 °C. En plein soleil, ajoutez 17 °C (calculé).

**Jamais plus de 7,5 A.** Un ordinateur qui demande 10 A a besoin de son propre câble.

## Le contrepoids, pour les tubes lourds

Il soulage de moitié le moteur et le frein AD. Il ne change ni le poids permis, ni DEC. **Barre de 20 mm, poids de 5 kg au plus.**

| Milieu d'un poids de 5 kg, depuis son support | distance de 12 cm | 15 cm | 20 cm |
|---|---|---|---|
| Télescope de 9 kg | 75 mm | 100 mm | 145 mm |
| 10,7 kg | 105 mm | 140 mm | 180 mm |
| 13 kg, si le premier tableau le permet | 155 mm | 180 mm | jamais |

- **Jamais au-delà de 180 mm.** Télescope de moins de 8 kg : un poids de 2 à 3 kg, ou aucun.
- **Toujours une bague de chaque côté du poids.** En position de départ, la barre descend.
- **Le télescope se monte en dernier et s'enlève en premier.** Avec le poids seul, un trépied léger peut basculer : un pied vers le pôle, sous le poids.
- Gardez 33 cm libres tout autour de l'axe AD. Ne soulevez pas la monture par la barre, ne vous appuyez pas dessus. Enlevez le poids avant de déplacer le trépied. Serrez la barre sur un établi, jamais sur le trépied.

## Les branchements

| Où | Quoi |
|---|---|
| Pied, XT60 | arrivée du 12 V : **de 11 à 15 V,** câble avec son fusible de 15 A |
| Pied, prise ronde | la Polar Base. Branchez-la avec le 12 V débranché. Sans la base : bouchon en place, fusible 3 A enlevé |
| Platine, XT60 et deux jacks | 12 V pour la caméra et l'ordinateur, 4 A au plus par jack |
| Platine, USB-C | l'ordinateur : deux ports, d'abord la monture (9600 bauds), puis la Polar Base (115200) |
| Téléphone | Wi-Fi `HEMY-SWS`, puis la [page web](../firmware/README.fr.md#la-page-web) |

La platine donne 0,4 à 0,6 V de moins que la batterie (calculé). Si votre caméra demande 11 V, arrêtez à 11,6 V à la batterie. Un câble d'alimentation plus court aide.

Le câble que vous branchez sur la XT60 de la platine doit être en 16 AWG ou plus gros, ou avoir son propre fusible. Les câbles fins vont sur les jacks. Après un court-circuit dans un jack, contrôlez F1 et regardez la carte 12 V de la platine avant de la réutiliser.

## Chaque nuit

**Position de départ :** platine au-dessus, sa rainure vers le pôle céleste. AD ne tourne qu'avec les touches de direction, jamais à la main : son frein est serré.

1. La monture sur un trépied stable, en position de départ, courant coupé.
2. Le contrepoids s'il y en a un. Puis le télescope : les deux molettes serrées à la main, une vis d'arrêt à chaque bout de sa queue d'aronde, un cordon de sécurité de 3 mm entre le trou de la platine et un collier du tube. Une petite marque là où une mâchoire appuie est normale.
3. **Équilibrez DEC.** Tenez le tube et laissez-le tourner doucement. S'il part d'un côté, faites glisser sa queue d'aronde dans la platine et resserrez les deux molettes. **Ramenez-le en position de départ.**
4. Branchez la caméra et l'ordinateur. **Tenez le tube,** puis mettez sous tension : le frein AD s'ouvre pendant 1,5 s environ. Avec un contrepoids, laissez le bouton enfoncé et allumez du côté de la batterie.
5. Attendez la date et l'heure : dehors, le GPS les donne. **Sortir du parking** si la page le demande, puis lancez le suivi. Lâchez le tube.
6. Regardez le chemin du tube, puis **Chercher le départ** (Find Home), un doigt sur **STOP :** aucune limite n'agit à ce moment-là. Relancez le suivi. La monture s'arrête avant le départ ? Voir [Find Home with sensors](../firmware/settings.md#find-home-with-sensors) (en anglais).
7. Visez le pôle avec la [Polar Base](../polar-base/use.fr.md). Choisissez votre cible.

**À la fin :** garez la monture, attendez 10 s, tenez le tube, coupez.

**Après une coupure de courant :** tenez le tube, lancez le suivi, revenez près de la position de départ, puis **Chercher le départ**.

Avec un ordinateur : [logiciels et ports](../firmware/README.fr.md#avec-quels-logiciels), [KStars](../hemy-v2.0/kstars.md) (en anglais), **[autoguidage avec PHD2](../firmware/guiding.fr.md)**. Quelque chose ne va pas ? [Dépannage](../firmware/settings.md#troubleshooting) (en anglais).

## Les limites

| | |
|---|---|
| AD | s'arrête 15° après le méridien, la ligne nord-sud du ciel : à 105° environ du départ. **Ne réglez jamais plus :** les câbles se tordraient |
| Hauteur de la cible | de −10 à 80°, voir les [réglages](../firmware/settings.md#limits) (en anglais) |
| Portes | jamais de télescope avec une porte ouverte : le boîtier est 6 à 9 fois plus souple (calculé) |

## Pluie et entretien

Les joints sont dessinés pour la pluie, pas pour un jet d'eau ni pour l'air salin. **La Polar Base n'est pas étanche :** rentrez-la.

| Quand | Quoi |
|---|---|
| La monture reste dehors | télescope enlevé, AD à un quart de tour du départ, prises de la platine vers le bas avec leurs bouchons, 12 V coupé. Essayez d'abord : cinq minutes de douche, un papier sec dedans |
| Après un mois | ouvrez une porte. De la buée est normale, des gouttes non |
| Deux fois par an | regardez les joints en caoutchouc des deux axes et l'évent ; retirez les deux vis des trous d'écoulement sous le boîtier (clé six pans de 4) : aucune eau ne doit sortir. Remettez-les avec leurs rondelles étanches |
| Une fois par an | regardez les câbles et les fils noirs du 12 V : si l'un casse, son courant passe par le fil fin de l'USB. Un peu de graisse sur les vis extérieures |
