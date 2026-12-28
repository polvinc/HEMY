# Kits d'évolution HEMY

*[In English](../../../upgrades/README.md)*

Ces kits améliorent une monture HEMY v2.0 existante. Vous gardez votre monture et vous ne changez que quelques pièces. Vous pouvez monter un kit sans les autres, sauf le kit Home, qui demande les kits Alimentation et Platine. La [base polaire](../polar-base/README.fr.md) est un produit à part : elle se place sous la monture et n'y change rien.

Chaque kit a un nom et son propre dossier, avec son guide, ses pièces, ses plans et ses cartes. **L'ordre des kits n'a pas de sens particulier, et un kit n'est pas une nouvelle version de la monture** : la monture est la v2.0, avec ou sans kits.

> [!IMPORTANT]
> **Ces kits sont des études. Aucun n'a encore été construit ni essayé.** La résistance, les jeux, les courants, les températures et le bruit sont calculés ou lus dans le modèle 3D. Les premiers constructeurs montent donc des prototypes : faites tous les contrôles des guides, sans télescope, et [dites-nous ce que vous constatez](https://github.com/polvinc/HEMY/issues).
> Avant de les utiliser, faites vérifier par une personne qualifiée les pièces qui tiennent le télescope, ainsi que le câblage 12 V.

> [!WARNING]
> **Ces kits n'augmentent pas la charge que la monture peut porter.** Ne dépassez pas **10,7 kg à 48° de latitude, 9,8 kg à 43°**, tant que votre propre monture n'a pas réussi l'[essai du frein](../../../hemy-v2.0/assembly.fr.md#etape-18). Un télescope de 15 kg demande plus de couple que la meilleure valeur calculée pour le frein AD : il pourrait basculer vers le bas quand le courant est coupé.

| Kit | Ce que vous changez | Ce qu'il doit améliorer | Ce qu'il faut ouvrir |
|---|---|---|---|
| [Kit Alimentation](power/README.fr.md) | La bride sous la monture, avec un fusible dans un petit boîtier sur son côté, plus une petite carte à fusibles à l'intérieur | Une prise d'alimentation pour courant élevé (XT60) sur la partie qui ne tourne pas, avec un bras qui retient le câble ; un fusible juste derrière la prise, un pour la platine et un pour la monture | Plaques inférieure et supérieure, plaque latérale A |
| [Kit Platine](saddle/README.fr.md) | La platine à queue d'aronde | De vraies sorties 12 V, une prise USB-C pour les câbles qui se verrouillent par des vis, des butées pour la queue d'aronde du télescope, une platine tenue par toutes ses vis | Plaques inférieure et supérieure, plaque latérale A |
| [Kit Silence](quiet/README.fr.md) | Des réglages ; puis, si vous le voulez, le moteur AD et un peu de feuille amortissante | Plus de sifflement pendant les pointages, un son des moteurs plus faible | Rien pour les réglages. Pour le moteur AD : plaque inférieure, plaque supérieure et plaque latérale A. Pour l'amortissement : plaques latérales A et B, une à la fois |
| [Base polaire](../polar-base/README.fr.md) | La base entre le trépied et la monture : à la main, avec un [kit moteurs](../polar-base/controller.fr.md) plus tard si vous voulez. [Options](../polar-base/options.fr.md) pour les trépieds Sky-Watcher, pour une pince Vixen et pour deux petites pièces faites à la maison | Une mise en station plus fine (environ 39 minutes d'arc par tour de volant), qui reste où vous l'avez réglée, pour des latitudes de 20 à 65° | Rien. Vous enlevez seulement la plaque Vixen |
| [Kit Home](homing/README.fr.md) | Un capteur optique par axe, sur les tubes passe-câble des autres kits. **Demande les kits Alimentation et Platine** | La monture retrouve seule sa position home, à environ 0,1° (estimation) | Plaques inférieure et supérieure, plaques latérales A et B, l'une après l'autre |
| [Kit Contrepoids](counterweight/README.fr.md) | Une plaque vissée par l'extérieur sur la plaque inférieure, avec une barre et un contrepoids de 5 kg au plus | Environ deux fois moins de couple sur l'axe AD, donc moins de travail pour le moteur et le frein. **Il n'augmente pas la charge permise** | Plaque inférieure |

**Câblage :** le [schéma de câblage](wiring/README.fr.md) montre chaque fil des kits Alimentation et Platine, avec sa taille, sa longueur, ses broches et ses contrôles. Pour l'imprimer pour l'atelier : [PDF, format A3](wiring/wiring-diagram.fr.pdf).

**Option pour le kit Platine et le kit Home :** la [carte de liaison](saddle/link-board.fr.md), un prototype, garde les deux prises USB utilisables et donne des fiches aux capteurs.

**Option pour le kit Alimentation :** la [carte-fiche IN1](power/in1-plug.fr.md), un prototype, donne au câble 12 V de la carte principale une fiche qui ne peut pas entrer à l'envers.

## Par quel kit commencer ?

- **D'abord les réglages du kit Silence :** ils sont gratuits, ne demandent aucune pièce, et vous pouvez revenir en arrière en deux minutes.
- **Nouveau moteur AD (option du kit Silence) :** montez-le avant le kit Alimentation, ou en même temps. Avec le kit Alimentation, un câble passe dans l'axe AD et à travers la boucle de la courroie. Vous devrez alors sortir la carte à fusibles, couper les colliers et dégager ce câble avant de pouvoir retirer la courroie.
- **Ensuite le kit Alimentation et le kit Platine, le même jour si vous pouvez.** La nouvelle platine ne donne tout son courant qu'avec la nouvelle bride. Montez la bride, puis la platine, et mettez la carte à fusibles en dernier : vous ne reliez et n'attachez les fils qu'une fois. Si vous les montez en deux jours, l'un ou l'autre peut passer en premier.
- **Le kit Home en dernier, ou en même temps que le kit Alimentation et le kit Platine.** Ses capteurs sont à côté des moteurs et des courroies : montez d'abord le kit Silence et tendez les courroies. Avec le kit Silence, la plaque amortissante n° 1 doit être raccourcie.
- **La base polaire est indépendante.** Montez-la avant ou après les kits : elle prend la bride v2.0 et celle du kit Alimentation. Elle coûte environ 630 EUR à la main et 810 EUR avec les moteurs et leurs fins de course (estimations). Personne n'en a encore construit une : attendez le premier retour, ou soyez celui qui l'écrit. Commencez à la main : le firmware des deux moteurs n'a tourné que dans un simulateur, et personne n'a essayé leurs fins de course. N'achetez pas la carte des moteurs avant de connaître [sa version](../polar-base/controller.fr.md#version-carte).
- **Le kit Contrepoids après les kits qui ouvrent la monture.** Il n'en demande aucun. Mais sa plaque se pose sur la plaque inférieure : chaque fois que vous ouvrez la monture, il faut d'abord retirer le télescope, le contrepoids, la barre et cette plaque.

### Quels kits vont ensemble ?

| Ensemble | Est-ce que ça marche ? | À savoir |
|---|---|---|
| Kits Alimentation et Platine | **Oui, la meilleure paire** | 7,5 A à la platine. Les fils 12 V passent dans deux tubes fixes, puis le long de l'écran des fils |
| Kit Alimentation avec la platine v2.0 | Oui, mais le kit Platine est préférable | F1 reste à 3 A. Les fils de l'ancienne platine frottent sur le bord de la poulie DEC, qui tourne 100 fois plus vite que l'axe. Aucune longueur de fil ne l'évite (calculé), et la monture v2.0 a déjà ce défaut. Mettez-les au moins dans une gaine tressée sur toute la longueur de l'arbre, et regardez-la régulièrement |
| Kit Platine avec la bride v2.0 | Oui | F1 est un fusible en ligne de 3 A et F0 reste à 5 A, donc environ 2,4 A à la platine. Les fils 12 V ont une autre longueur et un autre collier : voir le [guide du kit Platine](saddle/README.fr.md#monter-la-platine-sur-la-monture) |
| Réglages du kit Silence avec n'importe lequel de ces kits | Oui | Ils ne changent aucune pièce |
| Nouveau moteur AD avec le kit Alimentation ou le kit Platine | Oui | Des fils de ces kits sont attachés à ce moteur : voir le [guide du kit Silence](quiet/README.fr.md#remplacer-le-moteur-ad) |
| Feuille amortissante avec le kit Alimentation | En partie | Jamais le morceau 2, et un morceau 1 plus court : voir le [guide du kit Silence](quiet/README.fr.md#amortissement) |
| Kit Contrepoids avec n'importe lequel de ces kits | Oui | Sa plaque se monte en dernier et se retire en premier |

## Que faut-il envoyer à l'atelier ?

Pour ces trois pièces usinées, envoyez toujours le fichier STEP **et** le plan. Le fichier STEP donne la forme. Seul le plan donne les filetages et les tolérances.

| Kit | Pièce | STEP | Plan |
|---|---|---|---|
| Kit Alimentation | Bride de base | [STEP](../../../upgrades/power/step/PW-01%20Base%20flange.step) | [PDF en anglais, deux pages](../../../upgrades/power/drawings/PW-01%20Base%20flange.pdf), révision A |
| Kit Platine | Platine | [STEP](../../../upgrades/saddle/step/SD-01%20Saddle.step) | [PDF en anglais, deux pages](../../../upgrades/saddle/drawings/SD-01%20Saddle.pdf), révision B |
| Kit Contrepoids | Plaque du contrepoids | [STEP](../../../upgrades/counterweight/step/CW-01%20Counterweight%20plate.step) | [PDF en anglais, une page](../../../upgrades/counterweight/drawings/CW-01%20Counterweight%20plate.pdf) |

Avant de commander, faites les mesures que demande le guide du kit.

## Quels fusibles, quel courant ?

- **F0** est sur le câble d'alimentation, à moins de 20 cm du + de la batterie.
- **F1** protège la platine. Avec le kit Alimentation, il est sur la carte à fusibles, dans la monture. Sans ce kit, c'est un fusible en ligne, monté sur le fil + entre la platine et IN1, le connecteur 12 V interne de la carte principale.
- **F2** protège la monture. Il est aussi sur la carte à fusibles. Sans le kit Alimentation, il n'y a pas de F2 : c'est F0 qui joue ce rôle.
- **F3** n'existe qu'avec le kit Alimentation. Il est juste derrière la prise, dans un petit boîtier à capot bleu, sur le côté de la bride. Il protège les fils dans la monture, jusqu'à la carte à fusibles. Il ne protège pas le câble d'alimentation : **F3 ne remplace pas F0.**

| Votre monture | Prise d'alimentation | F0, câble d'alimentation | F3, entrée | F1, platine | F2, monture | Platine, en continu |
|---|---|---|---|---|---|---|
| v2.0 | jack 5,5 × 2,1 mm | 5 A | – | 3 A, en ligne | – | environ 2,4 A |
| Kit Alimentation seul | XT60 | 15 A | 15 A | **3 A** | 5 A | environ 2,4 A |
| Kit Platine seul | jack 5,5 × 2,1 mm | **5 A** | – | **3 A, en ligne** | – | environ 2,4 A |
| Kits Alimentation + Platine | XT60 | 15 A | 15 A | **10 A** | 5 A | **7,5 A** |

Les kits Silence et Home ne changent rien à ce tableau. La base polaire non plus : à la main, elle n'a pas besoin de courant.

**Les moteurs de la base polaire ont leur propre câble 12 V, avec leur propre fusible de 3 A** à moins de 20 cm du + de la batterie. Ne prenez jamais ce 12 V sur la platine ou sur la prise de la monture, et n'alimentez jamais la monture à travers le boîtier de commande de la base. Voir le [guide de la commande](../polar-base/controller.fr.md#cablage).

Pourquoi seulement 3 A tant qu'il reste une ancienne pièce : l'ancienne carte de la bride et l'ancienne carte de la platine ont des pistes de cuivre de 1 mm, et l'ancien faisceau de la platine se termine par un petit connecteur. Tout cela surchaufferait avant qu'un fusible de 10 A ne fonde.

Sans le kit Alimentation, restez sous 5 A en tout : 2,4 A pour la platine et 3 A pour la monture font 5,4 A, et F0 peut fondre.

> [!WARNING]
> - **Alimentation 12 V seulement, de 11 à 15 V.** Avec ces kits, les sorties de la platine reçoivent directement la tension d'alimentation. Une alimentation de 19 V enverrait 19 V à votre caméra.
> - **F0 est obligatoire.** C'est le seul fusible qui protège le câble d'alimentation, même avec le kit Alimentation. Sans ce kit, c'est aussi le seul fusible avant la carte principale.
> - **Ne branchez jamais un pack de batterie directement sur la monture.** Beaucoup de packs de modélisme ont une XT60 qui entre dans la prise. Avec le kit Alimentation, F3 limite les dégâts, mais en court-circuit un pack très puissant peut donner plus que les 1000 A que ce fusible sait couper. Les packs LiPo et Li-ion de quatre éléments ou plus en série dépassent aussi 15 V : un pack de quatre éléments chargé donne 16,8 V, et un fusible n'arrête pas une tension trop élevée.
> - Débranchez toujours l'alimentation avant d'ouvrir la monture. L'interrupteur de la monture ne coupe pas la platine.

## Options du firmware

Les kits Alimentation, Platine, Silence et Home utilisent le même firmware que la v2.0. Quatre réglages en haut de [`Config.h`](../../../firmware/OnStepX/Config.h) activent ce dont vous avez besoin. Flashez ensuite, comme l'explique le [guide du firmware](../../../firmware/README.md) (en anglais).

| Ligne | Valeur à mettre | Quand |
|---|---|---|
| `HEMY_KIT_POWER` | `ON` | Le kit Alimentation est monté. Les limites AD sont de ±180° en angle horaire, car un câble se tord dans l'axe. Gardez aussi les limites de méridien à **15° ou moins, jamais plus** : voir le [guide du kit Alimentation](power/README.fr.md#firmware) |
| `HEMY_USB_FULL_SPEED` | `ON` | Un faisceau de platine est branché sur la carte principale, ancien ou nouveau. L'USB fonctionne alors à 12 Mbit/s, et les deux prises USB devraient marcher, **un seul ordinateur à la fois**. Lisez d'abord la [section USB](../../../hemy-v2.0/wiring.md#usb) (en anglais). Avec la [carte de liaison](saddle/link-board.fr.md), laissez `OFF` |
| `HEMY_KIT_QUIET` | `1`, `2` ou `3` | Kit Silence. La valeur dépend de vos moteurs : voir le [guide](quiet/README.fr.md) |
| `HEMY_KIT_HOMING` | `ON` | Le kit Home est monté, avec ses **deux** capteurs branchés. Jamais sans eux : après **Home (Reset)**, les deux axes pourraient tourner d'environ 160° |

Avec `OFF`, `OFF`, `0` et `OFF`, le firmware est celui d'une monture v2.0 sans kit. Ce qui a changé depuis la première v2.0 est dans le [journal des changements](../../../CHANGELOG.md) (en anglais). Toutes les options compilent. Elles n'ont pas été essayées sur une monture.

La base polaire ne change rien au firmware de la monture. Ses deux moteurs ont leur propre carte, avec [son propre firmware](../polar-base/firmware/README.fr.md), **compilé et simulé, jamais lancé sur une vraie carte**. Trois [fins de course](../polar-base/controller.fr.md#fins-de-course) sont censés couper le 12 V des moteurs avant la butée en métal, quoi que fasse le firmware. Ils sont calculés, pas essayés. Voir [ce que fait le firmware](../polar-base/controller.fr.md#firmware-public).

**KStars et Ekos** marchent avec la monture et avec cette base : voir le [guide KStars](../kstars/README.fr.md).

<a name="regles"></a>

## Règles pour tous les kits

1. Retirez le télescope et le contrepoids. Pour les kits Alimentation, Platine et Home, amenez la monture en position home avec les moteurs : platine en haut, sa rainure parallèle à l'axe AD. Pour le kit Home, tournez ensuite les deux axes comme l'indique son guide. Débranchez seulement ensuite l'alimentation et les câbles USB. Couchez la monture sur une surface souple.
2. **L'axe DEC n'a pas de frein.** Il peut tourner tout seul quand les moteurs sont coupés. Le frein AD s'ouvre aussi pendant environ 1,5 s à la mise sous tension. Avec un télescope sur la monture, tenez toujours le tube quand vous allumez.
3. **Ne touchez jamais aux 4 vis à tête cylindrique noyées dans la couronne de sortie d'un réducteur.** Elles sont à 90° l'une de l'autre et tiennent le réducteur fermé. Les nouvelles pièces sont dessinées pour les éviter.
4. Ne mettez jamais de vis M3 de plus de 30 mm dans la couronne de sortie.
5. Prenez des photos du câblage avant de débrancher quoi que ce soit.
6. **Avec le kit Contrepoids, la plaque inférieure est sous la plaque du contrepoids.** Amenez la monture en position home avant de retirer le télescope et le contrepoids. Suivez ensuite la règle 1, puis retirez la barre et la plaque du contrepoids avant la plaque inférieure. Le [guide du kit Contrepoids](counterweight/README.fr.md#ouvrir) donne l'ordre complet, et dit que faire si les moteurs ne marchent plus.
7. **Après le kit Alimentation, Platine ou Contrepoids, refaites les deux derniers points de la [liste de contrôle finale](../../../hemy-v2.0/assembly.fr.md#controle-final),** avec le télescope, la caméra et les câbles, tube tenu à la main. À chaque limite AD, il doit rester 30 mm entre la caméra et le trépied, et rien de fixe ne doit se trouver sur le passage de la platine.
8. **Après tout travail sur la courroie AD, refaites l'[essai du frein](../../../hemy-v2.0/assembly.fr.md#etape-18),** sans télescope. Cette courroie porte aussi le frein AD : un essai réussi avant ce travail ne compte plus.
9. **Avant de remettre la plaque latérale A pour fermer la monture, faites le [contrôle des câbles](#controle-cables).** Refaites-le après la première nuit, puis une fois par an.
10. **Attachez le câble de l'antenne Wi-Fi s'il est libre.** Sur une monture déjà construite, il peut tomber sur la courroie DEC. Faites-le quand un kit vous fait poser la plaque supérieure à côté de la monture : avec la plaque ouverte de 6 cm seulement, il n'y a pas la place. Il vous faut une embase adhésive, 12 × 12 mm et 5 mm de haut au plus, et un collier de 2,5 × 100 mm. L'[étape 15 du guide d'assemblage](../../../hemy-v2.0/assembly.fr.md#etape-15) dit où coller l'embase et où passe le câble : à 8 mm au moins de la courroie DEC.
11. **Quand vous remettez une plaque, serrez ses vis aux couples du tableau [Les 28 vis du châssis](../../../hemy-v2.0/assembly.fr.md#vis-du-chassis)** du guide d'assemblage. Attention à la plaque supérieure : **0,7 N·m** pour ses deux M4x6, pas 1,0. Sous le tableau, le guide dit aussi comment faire sans tournevis dynamométrique. Ces couples sont calculés, pas essayés. Contrôlez les 28 vis après la première nuit, puis une fois par an.
12. **Base polaire :** la base porte tout. Avec le télescope monté, ne desserrez jamais un pivot, une vis de la couronne, une vis à bout conique ou la bague de serrage, et n'enlevez jamais la vis du frein en arc.

Outils pour tout travail dans la monture : clés Allen de 1,5 ; 2 ; 2,5 et 3 mm (celle de 2 mm avec un bras de 16 mm ou moins), frein-filet moyen, multimètre, feutre peinture, petite lampe, petit miroir, baguette en bois plate, et un tournevis dynamométrique de 0,3 à 1,0 N·m, avec un embout de 2 mm et un de 2,5 mm. La partie fine de celui de 2,5 mm, 8 mm de diamètre au plus, doit dépasser du manche d'au moins 45 mm. Les kits Alimentation et Platine demandent aussi un tournevis dynamométrique couvrant 1,8 N·m, avec un embout de 2,5 mm **dont la partie fine, 6 mm de diamètre au plus, fait au moins 10 mm de long** (les têtes de vis sont au fond de logements larges de 6,2 mm), un fer à souder de 60 W ou plus, et une alimentation de laboratoire dont la limite de courant se règle. La base polaire demande d'autres outils, jusqu'à 25 N·m. Chaque guide donne le reste de la liste.

<a name="controle-cables"></a>

### Contrôler les câbles avant de fermer

Une courroie peut entraîner un câble qui la touche, et un bout de collier oublié peut la bloquer. Faites ce contrôle juste avant de remettre la plaque latérale A.

1. Débranchez l'alimentation du côté de la batterie, puis les câbles USB. Il n'y a ni télescope ni contrepoids sur la monture.
2. Avec la lampe, regardez chaque collier, chaque ruban et chaque embase adhésive. Aucun collier ne doit être cassé ou jauni. Aucun ruban et aucune embase ne doivent se décoller. Seul le collier C du kit Alimentation est un peu lâche, exprès.
3. Avec la baguette, poussez légèrement chaque câble vers la courroie ou la poulie la plus proche. Aucun ne doit l'atteindre.
4. Tournez chaque grande poulie à la main, un tour dans un sens, puis un tour dans l'autre. Rien ne doit frotter, et aucun câble ne doit bouger avec elle. Un tour ne fait tourner l'axe que de 3,6°. AD résiste : son frein est fermé, c'est normal.
5. Ramassez chaque collier coupé ou cassé, et chaque bout coupé. Comptez-les : il faut autant de bouts coupés que de colliers fermés.

**Après la première nuit, puis une fois par an,** couchez la monture sur le côté platine, ouverture vers le haut. Retirez seulement la plaque inférieure et refaites ce contrôle avec la lampe et le miroir. Avec le kit Contrepoids, retirez d'abord la barre et sa plaque, comme le dit [son guide](counterweight/README.fr.md#ouvrir). Vous voyez de là les deux colliers longs du câble USB, les colliers des fils 12 V et les fils du frein. Avec le kit Alimentation ou Platine, refaites l'essai de la bande de papier avant de refermer : étape 52 du [guide du kit Alimentation](power/README.fr.md#fusibles-plaque-vixen-et-plaque-inférieure), ou étape 39 du [guide du kit Platine](saddle/README.fr.md#fermer-la-monture) sans le kit Alimentation.

**N'utilisez pas la monture tant qu'un collier cassé ou jauni n'est pas remplacé.** Avec le kit Alimentation, il faut sortir le berceau pour remplacer un des deux colliers longs : étapes 2 à 6, puis 12 à 15, de [Sortir le tiroir](saddle/README.fr.md#sortir-le-tiroir).

## Les fichiers de chaque kit

Tous les dossiers sont rangés de la même façon : `README.fr.md` est le guide, `step/` contient les pièces, `drawings/` les plans pour l'atelier, `boards/` l'électronique.

| Kit | Dossiers |
|---|---|
| Kit Alimentation | [step](../../../upgrades/power/step), [drawings](../../../upgrades/power/drawings), [boards](../../../upgrades/power/boards/README.md) (carte à fusibles, carte du fusible d'entrée, carte de la prise IN1) |
| Kit Platine | [step](../../../upgrades/saddle/step), [drawings](../../../upgrades/saddle/drawings), [boards](../../../upgrades/saddle/boards/README.md) (carte 12 V, carte USB, carte de liaison) |
| Kit Silence | Aucun fichier : des réglages, et des pièces à acheter |
| Kit Home | [step](../../../upgrades/homing/step), [cad](../../../upgrades/homing/cad), [boards](../../../upgrades/homing/boards/README.md) (cartes des capteurs) |
| Kit Contrepoids | [step](../../../upgrades/counterweight/step), [drawings](../../../upgrades/counterweight/drawings) |
| Fils de tous les kits | [plan de câblage](wiring/README.fr.md) et sa [source](../../../upgrades/wiring/source/README.md) |

Toutes les pièces sont aussi dans [FreeCAD](../freecad/LISEZ-MOI.md), seules et montées.

## Les anciens numéros des kits

Jusqu'en décembre 2026, les kits portaient des numéros qui ressemblaient à des versions de la monture. On les trouve encore dans la vidéo, dans d'anciens messages et dans d'anciens fichiers.

| Ancien numéro | Nom actuel |
|---|---|
| v2.1 | [Kit Alimentation](power/README.fr.md) |
| v2.2 | [Kit Platine](saddle/README.fr.md) |
| v2.3 | [Kit Silence](quiet/README.fr.md) |
| v2.4 | [Base polaire](../polar-base/README.fr.md) |
| v2.5 | [Kit Home](homing/README.fr.md) |
| v2.6 | [Kit Contrepoids](counterweight/README.fr.md) |
