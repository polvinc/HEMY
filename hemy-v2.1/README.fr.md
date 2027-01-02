# HEMY v2.1 : la prochaine monture

[Accueil](../README.fr.md) · **HEMY v2.1** · [Pièces](parts.fr.md) · [Acheter](buy.fr.md) · [Construire](build.fr.md) · [Câblage](wiring.fr.md) · [Utiliser](use.fr.md) · *[In English](README.md)*

<img src="pictures/hero.jpg" width="900" alt="HEMY v2.1 sur sa Polar Base et un trépied, avec un télescope, de nuit">

> [!NOTE]
> <!-- same: state -->
> **Conçu, dessiné et vérifié en 3D. Personne n'en a encore construit :** attendez le premier prototype avant de commander des pièces. Une idée, une remarque ? [Écrivez-nous](https://github.com/polvinc/HEMY/issues).

Une **monture équatoriale** porte un télescope et le fait tourner lentement autour d'un axe parallèle à celui de la Terre : l'étoile reste dans l'image. HEMY entraîne ses deux axes avec des **réducteurs harmoniques**, les petits réducteurs très forts des robots industriels : la monture reste légère, et la plupart des télescopes se passent de contrepoids.

L'axe qui suit le ciel s'appelle **AD**, pour ascension droite (RA en anglais, le nom gravé et imprimé). Celui qui choisit la cible s'appelle **DEC**, pour déclinaison.

## Ce qu'elle fait pour vous

- **Un seul câble.** Il apporte le 12 V au pied de la monture et ne bouge pas de la nuit. Tout le reste passe dans les axes creux.
- **Du 12 V et de l'USB-C à côté du télescope.** La caméra et un petit ordinateur se fixent sur le tube et se branchent là.
- **Elle trouve seule sa position de départ :** un capteur par axe.
- **Elle marche avec ce que vous avez :** un téléphone, par sa [page web](../firmware/README.fr.md) et sans Internet, ou un ordinateur avec KStars, N.I.N.A. ou un autre logiciel d'astronomie.
- **Une électronique simple :** une petite carte du commerce, à 26 EUR environ, la même que dans la Polar Base. Pas de GPS : votre téléphone ou votre ordinateur donne l'heure et le lieu.
- **Elle vise le pôle à votre place,** avec la [Polar Base](#la-polar-base).

<img src="pictures/overview.jpg" width="900" alt="La monture fermée, avec neuf numéros">

**1** platine, la pince qui tient le télescope, et ses deux molettes · **2** prises 12 V et USB-C · **3** poignée · **4** porte · **5** plaque arrière avec le bouton-poussoir · **6** antenne Wi-Fi · **7** contrepoids (en option) · **8** prise du 12 V, type XT60 · **9** prise de la Polar Base

## Ses atouts

- **Un boîtier fermé, en métal,** avec un joint à chaque ouverture.
- **Rigide.** Sous le même télescope, son bâti fléchit environ 1,5 fois moins que celui de la HEMY v2.0.
- **Facile d'accès.** Derrière les deux portes : courroies, connecteurs et fusibles. Aucune soudure dans la monture.
- **Protégée.** Trois fusibles dans la monture, un sur le câble d'alimentation.
- **Simple à fabriquer.** Vous commandez le métal et le plastique en ligne. Des outils à main et un fer à souder suffisent ensuite.

<img src="pictures/inside.jpg" width="900" alt="La monture, portes ouvertes des deux côtés, avec le nom de ce que l'on voit">

*Sur l'image : power board = carte d'alimentation, avec les fusibles F1 et F2, reducer = réducteur, belt = courroie, brake = frein, plugs = connecteurs, button = bouton, plug = prise.*

<img src="pictures/clear-doors-dark.jpg" width="900" alt="La monture fermée, avec ses portes transparentes, sur fond sombre">

En option : des [portes transparentes](buy.fr.md#portes-transparentes) en polycarbonate, pour voir la monture travailler. Dessinées, jamais fabriquées.

## Les chiffres

| Calculés, ou lus dans le modèle 3D | |
|---|---|
| Masse de la monture, sans télescope, base ni contrepoids | environ 4,6 kg |
| Taille du boîtier | 121 × 112 × 129 mm |
| Queue d'aronde, le rail vissé sous le télescope | les deux types courants, Vixen et Losmandy |
| Réducteurs | taille 17, 1:100, 31 N·m nominal (donnée du vendeur) |
| Moteurs | NEMA 17, avec courroies crantées |
| Vitesse maximale | 1,25° par seconde, moteurs en mode silencieux |
| Position de départ | retrouvée à environ 0,1° (estimation) |
| Flexion du bâti, télescope de 10,7 kg | 25 à 37 secondes d'arc (1 seconde = 1/3600°). HEMY v2.0 : 36 à 59 |
| Alimentation | 12 V : **de 11 à 15 V seulement.** 10 A ou plus ; 12 A si la platine donne 7,5 A (calculé) |
| Courant à la platine | 5 A en tout au début, 7,5 A au plus après l'[essai d'une heure](use.fr.md#lessai-dune-heure) |
| Contrepoids, pour les tubes lourds | 5 kg au plus, barre de 20 mm |
| Prix des pièces, lu du 29 au 31 décembre 2026, hors port et taxes | environ 1200 EUR pour la monture, environ 455 EUR de plus pour la Polar Base avec ses moteurs ; [moins cher par deux ou par cinq](buy.fr.md#une-deux-ou-cinq-montures) |

Les réducteurs fléchissent plus que le bâti. Ce mouvement est lent et le guidage le corrige.

<img src="pictures/sizes.png" width="900" alt="La monture vue de deux côtés, cotes en millimètres">

> [!WARNING]
> <!-- same: payload -->
> **Poids : 15 kg au plus à 48° de latitude,** télescope, caméra et accessoires compris, avec leur centre de gravité à 15 cm au plus de la platine. C'est moins s'il est plus loin, ou si vous êtes plus près de l'équateur. Valeur calculée.
>
> <!-- same: dec -->
> **L'axe DEC n'a pas de frein.** Équilibrez le tube. Tenez-le de la mise sous tension jusqu'au début du suivi, et quand vous coupez le courant.

Autres distances et latitudes : [le tableau](use.fr.md#ce-quelle-peut-porter). Sur la v2.0 de l'auteur, qui a les mêmes réducteurs, moteurs et frein, l'axe AD a tenu [59 N·m](../hemy-v2.0/order/README.md#what-was-measured) sans glisser (page en anglais).

## Un seul câble

<img src="pictures/one-cable.svg" width="900" alt="Schéma : une batterie alimente la monture par un seul câble avec un fusible de 15 A. La platine donne le 12 V et l'USB à la caméra et à l'ordinateur posés sur le télescope. Une prise ronde alimente et commande la Polar Base">

*En rouge le 12 V, en bleu les données. En haut le télescope, en bas la Polar Base.*

Par un seul câble USB, l'ordinateur voit deux appareils : la monture et la Polar Base.

## La Polar Base

Avant une nuit de photos, l'axe AD doit viser exactement le pôle céleste, le point autour duquel le ciel semble tourner. La [Polar Base](../polar-base/README.fr.md) se place entre le trépied et la monture, et vise avec deux moteurs : KStars ou N.I.N.A. photographie le ciel, puis les commande. Des ressorts gardent la visée.

Elle pèse environ 2,6 kg avec ses moteurs, et un seul câble court la relie à HEMY v2.1. Votre ordinateur ou votre téléphone la commande, à travers la monture. Vous préférez une autre base ? La monture accepte aussi une queue d'aronde Vixen sous son pied.

## Par où commencer

| | Vous obtenez |
|---|---|
| 1. [**Acheter**](buy.fr.md) | les pièces, boutique par boutique, avec les fichiers à envoyer et le prix |
| 2. [**Construire**](build.fr.md) | la monture, étape par étape, en images 3D, avec ses [câbles](wiring.fr.md) et son [programme](../firmware/README.fr.md) |
| 3. [**Utiliser**](use.fr.md) | les essais avant le télescope, puis votre première nuit |

Lisez [À regarder d'abord](buy.fr.md#à-regarder-dabord) avant de commander quoi que ce soit, et [l'électronique](boards/erb/README.md) (en anglais) : essayez-la sur votre table avant la monture.

**Il vous faut aussi,** hors du prix : un trépied solide (pour la Polar Base : une vis 3/8" ou trois M6 sur un cercle de 60 mm), une batterie ou une alimentation 12 V de 11 à 15 V, les outils, votre télescope ; pour la photo, une caméra de guidage et un ordinateur.

Vous avez une HEMY v2.0 ? Voyez ses [améliorations](../upgrades/README.fr.md).

En 3D : [FreeCAD](../freecad/README.md), [SolidCraft](../solidcraft/README.md), [fichiers STEP](step). Sur papier : [plans](drawings). Une question : [Discord](https://discord.gg/SYYkTSaXZt).
