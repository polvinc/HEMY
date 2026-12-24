# Kits d'évolution HEMY v2.x

*[In English](README.md)*

Ces kits améliorent une monture HEMY v2.0 existante. Vous gardez votre monture et vous ne changez que quelques pièces. Vous pouvez monter un kit sans les autres. Le kit v2.4 est une nouvelle base : elle se place sous la monture et n'y change rien.

> [!IMPORTANT]
> **Ces kits sont des études. Aucun n'a encore été construit ni essayé.** La résistance, les jeux, les courants, les températures et le bruit sont calculés ou lus dans le modèle 3D. Les premiers constructeurs montent donc des prototypes : faites tous les contrôles des guides, sans télescope, et [dites-nous ce que vous constatez](https://github.com/polvinc/HEMY/issues).
> Avant de les utiliser, faites vérifier par une personne qualifiée les pièces qui tiennent le télescope, ainsi que le câblage 12 V.

> [!WARNING]
> **Ces kits n'augmentent pas la charge que la monture peut porter.** Ne dépassez pas **10,7 kg à 48° de latitude, 9,8 kg à 43°**, tant que votre propre monture n'a pas réussi l'[essai du frein](../v2/Assembly.fr.md#etape-18). Un télescope de 15 kg demande plus de couple que la meilleure valeur calculée pour le frein AD : il pourrait basculer vers le bas quand le courant est coupé.

| Kit | Ce que vous changez | Ce qu'il doit améliorer | Ce qu'il faut ouvrir |
|---|---|---|---|
| [v2.1 – bride de base](v2.1-base-flange.fr.md) | La bride sous la monture, plus une petite carte à fusibles à l'intérieur | Une prise d'alimentation pour courant élevé (XT60) sur la partie qui ne tourne pas, avec un bras qui retient le câble ; un fusible pour la platine et un pour la monture | Plaque inférieure |
| [v2.2 – platine](v2.2-saddle.fr.md) | La platine à queue d'aronde | De vraies sorties 12 V, une prise USB-C pour les câbles qui se verrouillent par des vis, des butées pour la queue d'aronde du télescope, une platine tenue par toutes ses vis | Plaques inférieure et supérieure |
| [v2.3 – silence](v2.3-quiet.fr.md) | Des réglages ; puis, si vous le voulez, les moteurs et un peu de feuille amortissante | Plus de sifflement pendant les pointages, un son des moteurs plus faible | Rien pour les réglages. Pour le moteur AD : plaque inférieure, plaque supérieure et plaque latérale A |
| [v2.4 – base alt/az](v2.4-altaz-base.fr.md) | La base entre le trépied et la monture : à la main, avec un [kit moteurs](v2.4-controller.fr.md) plus tard si vous voulez. [Options](v2.4-options.fr.md) pour les trépieds Sky-Watcher, pour une pince Vixen et pour deux petites pièces faites à la maison | Une mise en station plus fine (environ 39 minutes d'arc par tour de volant), qui reste où vous l'avez réglée, pour des latitudes de 20 à 65° | Rien. Vous enlevez seulement la plaque Vixen |

## Par quel kit commencer ?

- **D'abord les réglages du v2.3 :** ils sont gratuits, ne demandent aucune pièce, et vous pouvez revenir en arrière en deux minutes.
- **Ensuite le v2.1, puis le v2.2.** La nouvelle platine ne donne tout son courant qu'avec la nouvelle bride.
- **Nouveau moteur AD (option du v2.3) :** montez-le avant le v2.1, ou en même temps. Avec le v2.1, un câble passe dans l'axe AD et à travers la boucle de la courroie. Vous devrez alors le débrancher et le dégager avant de pouvoir retirer la courroie.
- **Le v2.4 est indépendant.** Montez-le avant ou après les autres : il prend la bride v2.0 et la bride v2.1. Il coûte environ 630 EUR à la main et 810 EUR avec les moteurs et leurs fins de course (estimations). Personne n'en a encore construit un : attendez le premier retour, ou soyez celui qui l'écrit. Commencez à la main : le firmware des deux moteurs n'existe pas encore, et personne n'a essayé leurs fins de course. N'achetez pas la carte des moteurs avant de connaître [sa version](v2.4-controller.fr.md#version-carte).

## Quels fusibles, quel courant ?

- **F0** est sur le câble d'alimentation, à moins de 20 cm du + de la batterie.
- **F1** protège la platine. Avec le kit v2.1, il est sur la carte à fusibles, dans le boîtier. Sans ce kit, c'est un fusible en ligne, monté sur le fil + entre la platine et IN1, le connecteur 12 V interne de la carte principale.
- **F2** protège la monture. Il est aussi sur la carte à fusibles. Sans le kit v2.1, il n'y a pas de F2 : c'est F0 qui joue ce rôle.

| Votre monture | Prise d'alimentation | F0, câble d'alimentation | F1, platine | F2, monture | Platine, en continu |
|---|---|---|---|---|---|
| v2.0 | jack 5,5 × 2,1 mm | 5 A | 3 A, en ligne | – | environ 2,4 A |
| v2.1 seul | XT60 | 15 A | **3 A** | 5 A | environ 2,4 A |
| v2.2 seul | jack 5,5 × 2,1 mm | **5 A** | **3 A, en ligne** | – | environ 2,4 A |
| v2.1 + v2.2 | XT60 | 15 A | **10 A** | 5 A | **7,5 A** |

Le kit v2.3 ne change rien à ce tableau. Le kit v2.4 non plus : à la main, il n'a pas besoin de courant.

**Les moteurs du kit v2.4 ont leur propre câble 12 V, avec leur propre fusible de 3 A** à moins de 20 cm du + de la batterie. Ne prenez jamais ce 12 V sur la platine ou sur la prise de la monture, et n'alimentez jamais la monture à travers le boîtier de commande de la base. Voir le [guide de la commande](v2.4-controller.fr.md#cablage).

Pourquoi seulement 3 A tant qu'il reste une ancienne pièce : l'ancienne carte de la bride et l'ancienne carte de la platine ont des pistes de cuivre de 1 mm, et l'ancien faisceau de la platine se termine par un petit connecteur. Tout cela surchaufferait avant qu'un fusible de 10 A ne fonde.

> [!WARNING]
> - **Alimentation 12 V seulement, de 11 à 15 V.** Avec ces kits, les sorties de la platine reçoivent directement la tension d'alimentation. Une alimentation de 19 V enverrait 19 V à votre caméra.
> - **F0 est obligatoire.** Dans la monture, les fils situés avant la carte à fusibles ne sont protégés que par F0.
> - **Ne branchez jamais un pack de batterie directement sur la monture.** Beaucoup de packs de modélisme ont une XT60 qui entre dans la prise. Sans F0, un court-circuit porterait les fils au rouge à l'intérieur de la monture. Les packs LiPo et Li-ion de quatre éléments ou plus en série dépassent aussi 15 V : un pack de quatre éléments chargé donne 16,8 V.
> - Débranchez toujours l'alimentation avant d'ouvrir la monture. L'interrupteur de la monture ne coupe pas la platine.

## Options du firmware

Les kits v2.1, v2.2 et v2.3 utilisent le même firmware que la v2.0. Trois lignes en haut de [`Config.h`](../../software/v2.0/OnStepX/Config.h) activent ce dont vous avez besoin. Flashez ensuite, comme l'explique le [guide du firmware](../../software/software.md) (en anglais).

| Ligne | Valeur à mettre | Quand |
|---|---|---|
| `HEMY_KIT_BASE_FLANGE` | `ON` | Le kit v2.1 est monté. Les limites AD passent à ±180° en angle horaire, car un câble se tord dans l'axe. Gardez aussi les limites de méridien à 15° : voir le [guide v2.1](v2.1-base-flange.fr.md#firmware) |
| `HEMY_USB_FULL_SPEED` | `ON` | Un faisceau de platine est branché sur la carte principale, ancien ou nouveau. L'USB fonctionne alors à 12 Mbit/s, et les deux prises USB devraient marcher, **un seul ordinateur à la fois**. Lisez d'abord la [section USB](../v2/Wiring.md#usb) (en anglais) |
| `HEMY_KIT_QUIET` | `1`, `2` ou `3` | Kit v2.3. La valeur dépend de vos moteurs : voir le [guide](v2.3-quiet.fr.md) |

Avec `OFF`, `OFF` et `0`, le firmware se comporte exactement comme en v2.0. Toutes les options compilent. Elles n'ont pas été essayées sur une monture.

Le kit v2.4 ne change rien au firmware de la monture. Ses deux moteurs ont leur propre carte, et **le firmware de cette carte n'est pas encore écrit**. Trois [fins de course](v2.4-controller.fr.md#fins-de-course) sont censés couper le 12 V des moteurs avant la butée en métal, quoi que fasse le firmware. Ils sont calculés, pas essayés. Voir [ce que le firmware public ne fait pas](v2.4-controller.fr.md#firmware-public).

<a name="regles"></a>

## Règles pour tous les kits

1. Retirez le télescope et le contrepoids. Pour les kits v2.1 et v2.2, amenez la monture en position home avec les moteurs : platine en haut, sa rainure parallèle à l'axe AD. Débranchez seulement ensuite l'alimentation et les câbles USB. Couchez la monture sur une surface souple.
2. **L'axe DEC n'a pas de frein.** Il peut tourner tout seul quand les moteurs sont coupés. Le frein AD s'ouvre aussi pendant environ 1,5 s à la mise sous tension. Avec un télescope sur la monture, tenez toujours le tube quand vous allumez.
3. **Ne touchez jamais aux 4 vis à tête cylindrique noyées dans la couronne de sortie d'un réducteur.** Elles sont à 90° l'une de l'autre et tiennent le réducteur fermé. Les nouvelles pièces sont dessinées pour les éviter.
4. Ne mettez jamais de vis M3 de plus de 30 mm dans la couronne de sortie.
5. Prenez des photos du câblage avant de débrancher quoi que ce soit.
6. **Kit v2.4 :** la base porte tout. Avec le télescope monté, ne desserrez jamais un pivot, une vis de la couronne, une vis à bout conique ou la bague de serrage, et n'enlevez jamais la vis du frein en arc.

Outils pour tout travail dans la monture : clés Allen de 1,5 ; 2 ; 2,5 et 3 mm (celle de 2 mm avec un bras de 16 mm ou moins), frein-filet moyen, multimètre et feutre peinture. Les kits v2.1 et v2.2 demandent aussi un tournevis dynamométrique couvrant 1,8 N·m, un fer à souder de 60 W ou plus, et une alimentation de laboratoire dont la limite de courant se règle. Le kit v2.4 demande d'autres outils, jusqu'à 25 N·m. Chaque guide donne le reste de la liste.
