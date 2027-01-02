# Utiliser la HEMY v2.1

[Accueil](../README.fr.md) · [HEMY v2.1](README.fr.md) · [Pièces](parts.fr.md) · [Acheter](buy.fr.md) · [Construire](build.fr.md) · [Câblage](wiring.fr.md) · **Utiliser** · *[In English](use.md)*

> [!WARNING]
> <!-- same: dec -->
> **L'axe DEC n'a pas de frein.** Équilibrez le tube. Tenez-le de la mise sous tension jusqu'au début du suivi, et quand vous coupez le courant.

## Ce qu'elle peut porter

<!-- same: payload -->
**Poids : 15 kg au plus à 48° de latitude,** télescope, caméra et accessoires compris, avec leur centre de gravité à 15 cm au plus de la platine. C'est moins s'il est plus loin, ou si vous êtes plus près de l'équateur. Valeur calculée.

Distance = de la platine au point où le tube s'équilibre avec sa caméra, **plus 1 cm.**

| Poids maximal, selon la latitude | 48° | 43° | 35° | 30° | 0° |
|---|---|---|---|---|---|
| Distance de **12 cm** au plus | 15 kg | 15 kg | 15 kg | 14,4 kg | 12,4 kg |
| Distance de **15 cm** au plus | 15 kg | 14,9 kg | 13,3 kg | 12,5 kg | 10,8 kg |
| Distance de **20 cm** au plus | 13,4 kg | 12,2 kg | 10,9 kg | 10,3 kg | 8,8 kg |

Jamais plus de 15 kg. Au-delà de 20 cm : ne le montez pas. Entre deux lignes ou deux colonnes : le poids le plus faible. Au-delà de 48° : celui de 48°.

Courant coupé, un frein retient l'axe AD (RA en anglais, le nom gravé et imprimé), celui qui suit le ciel. Sur la v2.0 de l'auteur, qui a le même, il a tenu [59 N·m](../hemy-v2.0/order/README.md#what-was-measured) sans glisser (page en anglais). Le tableau est fait pour 25 N·m. À 1,25° par seconde, le moteur AD donne 34 N·m sous 11 V, avec 30 % gardés en réserve (calculé, jamais mesuré).

Le boîtier a été recalculé à 15 kg, centre de gravité à 15 cm de la platine : les plaques et la platine restent loin de leur limite, et la vis la plus chargée garde une marge de 2,5 contre le glissement. **Cette marge vient du serrage :** respectez les couples du guide de montage. [Les chiffres](../engineering/notes.fr.md#hemy-v21-à-15-kg-janvier-2027).

**Après tout travail sur le frein ou la courroie AD :** sans télescope, courant coupé, tournez l'axe AD à la main. Il doit résister fermement.

## L'essai d'une heure

Le boîtier fermé garde sa chaleur : quel courant la platine peut-elle donner ? **Avant cet essai : 5 A en tout, et pas en plein soleil.**

1. Alimentation débranchée, collez une sonde de thermomètre isolée sur la carte d'alimentation. Sortez son fil par le trou de l'évent, dans la plaque arrière (dévissez l'évent), loin des courroies. Fermez les portes.
2. Lancez le suivi, avec une alimentation de 11 A ou plus. Chargez la prise XT60 de la platine, par exemple avec des lampes 12 V : 2 A, puis 3,5, 5 et 7,5 A (90 W). À chaque fois, attendez que la température monte de moins de 1 °C en 10 minutes.
3. **Arrêtez à 60 °C.** Pour chaque courant, notez l'écart entre la carte et l'air du dehors.
4. L'air du dehors + cet écart doit rester sous 60 °C. En plein soleil, ajoutez 17 °C (calculé).

**Jamais plus de 7,5 A.** Un ordinateur qui demande 10 A a besoin de son propre câble.

## Le contrepoids, pour les tubes lourds

Il soulage de moitié le moteur et le frein AD, un peu moins là où le tableau dit 180 mm. Il ne change ni le poids permis, ni DEC. **Barre de 20 mm, poids de 5 kg au plus.**

| Milieu d'un poids de 5 kg, depuis son support | distance de 12 cm | 15 cm | 20 cm |
|---|---|---|---|
| Télescope de 9 kg | 75 mm | 100 mm | 145 mm |
| 10,7 kg | 105 mm | 140 mm | 180 mm |
| 13 kg, si le premier tableau le permet | 155 mm | 180 mm | 180 mm |
| 15 kg, si le premier tableau le permet | 180 mm | 180 mm | jamais |

- **Jamais au-delà de 180 mm.** Télescope de moins de 8 kg : un poids de 2 à 3 kg, ou aucun.
- **Toujours une bague de chaque côté du poids.** En position de départ, la barre descend.
- **Le télescope se monte en dernier et s'enlève en premier.** Avec le poids seul, un trépied léger peut basculer : un pied vers le pôle, sous le poids.
- Gardez 33 cm libres tout autour de l'axe AD. Ne soulevez pas la monture par la barre, ne vous appuyez pas dessus. Enlevez le poids avant de déplacer le trépied. Serrez la barre sur un établi, jamais sur le trépied.

## Les branchements

| Où | Quoi |
|---|---|
| Pied, XT60 | arrivée du 12 V : **de 11 à 15 V,** câble avec son fusible de 15 A |
| Pied, prise ronde | la Polar Base. Le bouton la coupe avec la monture : branchez-la bouton relevé. Sans la base : bouchon en place, fusible de 2 A enlevé |
| Platine, XT60 et deux jacks | 12 V pour la caméra et l'ordinateur, 4 A au plus par jack |
| Platine, USB-C | l'ordinateur : deux ports, d'abord la monture (9600 bauds), puis la Polar Base (115200) |
| Téléphone | Wi-Fi `HEMY-SWS`, puis la [page web](../firmware/README.fr.md#la-page-web) |

La platine donne 0,4 à 0,6 V de moins que la batterie (calculé). Si votre caméra demande 11 V, arrêtez à 11,6 V à la batterie. Un câble d'alimentation plus court aide.

Le câble que vous branchez sur la XT60 de la platine doit être en 16 AWG ou plus gros, ou avoir son propre fusible. Les câbles fins vont sur les jacks. Après un court-circuit dans un jack, contrôlez F1 et regardez la carte 12 V de la platine avant de la réutiliser.

## Chaque nuit

**Position de départ :** platine au-dessus, sa rainure vers le pôle céleste. AD ne tourne qu'avec les touches de direction, jamais à la main : son frein est serré.

1. La monture sur un trépied stable, en position de départ, courant coupé.
2. Le contrepoids s'il y en a un. Puis le télescope : les deux molettes serrées à la main, une vis d'arrêt à chaque bout de sa queue d'aronde, un cordon de sécurité de 3 mm entre le trou de la platine et un collier du tube. Une petite marque là où une mâchoire appuie est normale.
3. **Équilibrez DEC.** Tenez le tube et laissez-le tourner doucement. S'il part d'un côté, faites glisser sa queue d'aronde dans la platine et resserrez les deux molettes. **Le point d'équilibre du tube doit tomber à 4 cm au plus du milieu de la platine à 11 kg, à 3 cm au plus à 15 kg.** Sans courant, DEC commence à tourner vers 9 N·m (mesuré sur une v2.0), soit 8 cm à 11 kg et 6 cm à 15 kg : gardez la moitié. **Ramenez-le en position de départ.**
4. Branchez la caméra et l'ordinateur. **Tenez le tube,** puis mettez sous tension. Le frein AD reste fermé jusqu'au début du suivi.
5. Donnez la date et l'heure : sur la page web, touchez **Envoyer l'heure de cet appareil.** KStars le fait tout seul. **Sortir du parking** si la page le demande, puis lancez le suivi. Lâchez le tube.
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
| Portes | jamais de télescope avec une porte ouverte : le boîtier est 6 à 9 fois plus souple (calculé). [Portes transparentes](buy.fr.md#portes-transparentes) : vis à 0,3 N·m, eau et savon seulement |

## Pluie et entretien

Les joints sont dessinés pour la pluie, pas pour un jet d'eau ni pour l'air salin. **La Polar Base n'est pas étanche :** rentrez-la.

| Quand | Quoi |
|---|---|
| La monture reste dehors | télescope enlevé, AD à un quart de tour du départ, prises de la platine vers le bas avec leurs bouchons, 12 V coupé. Essayez d'abord : cinq minutes de douche, un papier sec dedans |
| Après un mois | ouvrez une porte. De la buée est normale, des gouttes non |
| Deux fois par an | regardez les joints en caoutchouc des deux axes et l'évent ; retirez la porte -Y (Torx T10) : pas d'eau dedans. Remettez-la comme à l'[étape 30](build.fr.md#30-les-deux-portes) |
| Une fois par an | regardez les câbles et les fils noirs du 12 V : si l'un casse, son courant passe par le fil fin de l'USB. Un peu de graisse sur les vis extérieures |
