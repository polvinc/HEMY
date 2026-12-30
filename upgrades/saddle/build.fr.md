[Accueil](../../README.fr.md) · [Toutes les améliorations](../README.fr.md) · [Kit Platine](README.fr.md) · [Acheter](buy.fr.md) · **Construire** · [Utiliser](use.fr.md) · *[In English](build.md)*

# Construire le kit Platine

Du travail d'établi, puis une demi-journée sur la monture (estimation), à deux pour la plaque supérieure. Lisez les [règles et outils](../rules.fr.md). Prévoyez aussi du carton de 0,5 mm, un tournevis dynamométrique pour 3 N·m, des lampes 12 V sur fiche XT60 : 35 et 90 W, ou 30 W sans le kit Alimentation.

> [!CAUTION]
> **Ne tirez jamais sur un fil de la platine, ne poussez jamais son tube de côté.** L'arbre qui l'entoure tourne 100 fois plus vite que l'axe.

## 1. À l'établi

**Adaptateur USB encore soudé à l'ancienne platine, ou kit Alimentation déjà monté ?** Faites d'abord les étapes 13 à 18 : il vous faut ici l'adaptateur et les deux moitiés de la XT30.

1. [Contrôlez les pièces](buy.fr.md#à-la-réception).
2. Soudez les [deux cartes](boards/README.md) (en anglais). `JP1` de la carte USB reste ouvert.
3. Montez le tube passe-câble côté télescope, ouverture du rebord vers le tiroir : trois M3x8, sans forcer. Centrez-le : 14,3 mm tout autour, jusqu'au bord de l'alésage.
4. Soudez 0,30 m de fil rouge et de fil noir à la carte 12 V, par-dessous (0,35 m sans le kit Alimentation). Coupez les queues sur le dessus : 1,1 mm au plus à la XT60, 1,4 mm ailleurs.
5. Retirez 20 mm de gaine au câble USB. Montez-le dans le tube, puis à travers la tablette du tiroir. Soudez-le sur le dessus de la carte USB, coupez à ras dessous.
6. Carte 12 V sous la tablette, carte USB dessus : deux M2x8, écrous sur la carte USB, **pas de rondelle**. Les vis ne touchent ni le +12 V ni la masse USB.
7. Descendez les fils 12 V dans le tube, avec une boucle à 5 mm au moins sous la tablette. Attachez la gaine USB, seule, sous la tablette.
8. Descendez le tiroir dans son logement, sans couvercle.
9. Enfilez 40 mm de gaine tressée sur les deux fils 12 V, à moitié dans le tube. Ruban polyimide au bout.
10. Marquez et coupez ces fils (tableau ci-dessous). Enfilez la gaine thermorétractable, puis soudez la XT30 **mâle**, sa moitié femelle branchée : **bout carré = +, rouge**.
11. Adaptateur USB PCB09. Le vôtre ? Notez quel fil va à quel nom, prenez une photo, puis dessoudez l'ancien câble. Gardez l'ancienne platine avec son câble : il vous faut les deux pour revenir en arrière. S'il est neuf, soudez ses broches sur la face marquée `H1`. `GND` doit biper avec la broche ronde au bout de l'autre face. Sinon, [réparez-le](../../hemy-v2.0/wiring.md#known-issues-of-the-boards) (en anglais). Soudez le câble USB d'après les **noms** inscrits.
12. Faites les contrôles ci-dessous, puis posez le couvercle : deux M3x25, 0,3 N·m au plus.

### Les fils

Longueurs depuis le bout libre du tube passe-câble. Les couleurs USB peuvent changer : contrôlez-les au multimètre.

| Fil | De | Vers | Longueur |
|---|---|---|---|
| Rouge 16 AWG, **+** | carte 12 V `W1` | XT30 mâle, bout carré | **Avec le kit Alimentation :** repère jaune à 43 mm, coupe à **85 mm** (± 1). **Sans :** 65 et **110 mm** |
| Noir 16 AWG, **−** | `W2` | bout biseauté | pareil |
| Blindage USB, nu | carte USB `P1` | adaptateur `GND` | coupe à **130 mm**, 10 derniers mm sans gaine. Repère à 44 mm de la fin de la gaine |
| USB noir, masse | `P2` | `GND` | pareil |
| USB vert, D+ | `P3` | `D+` | pareil |
| USB blanc, D− | `P4` | `D-` | pareil |
| USB rouge, +5 V | `P5` | `V.USB` | pareil |
| **Sans le kit Alimentation :** 18 AWG, rouge et noir | fiche de `IN1`, **fusible 3 A** sur le + | XT30 **femelle**, bout carré = + | atteint `IN1`, plaque supérieure à côté de la monture |

## 2. Contrôles au multimètre

Rien de branché. +5 V et masse échangés peuvent détruire votre ordinateur.

| Entre | Résultat |
|---|---|
| `P1` et `P2` avec `GND`, `P3` avec `D+`, `P4` avec `D-`, `P5` avec `V.USB` | bip |
| + de la XT30, + de la XT60, centre des deux prises jack | bip |
| − de la XT30, − de la XT60, extérieur des deux prises jack | bip |
| Deux points quelconques parmi : + du 12 V, − du 12 V, +5 V, D+, D−, masse USB | **aucun bip** |
| Couvercle posé : coque métallique de l'USB-C avec `GND` | bip |
| Câble sans le kit Alimentation : + de la fiche `IN1` avec le bout carré, − avec le bout biseauté | bip |

## 3. Sur la monture

**[Kit Alimentation](../power/build.fr.md) le même jour :** sa [bride](../power/build.fr.md#fit-the-flange), étapes 13 à 35 ici avec sa [carte à fusibles](../power/build.fr.md#tie-the-wires-and-push-the-cradle-in) à l'étape 26, sa [plaque inférieure](../power/build.fr.md#fuses-vixen-plate-and-bottom-plate), étape 37, essais des deux.

### Ouvrir la monture

13. Position de départ : platine en haut, rainure parallèle à l'axe AD (RA en anglais, le nom gravé et imprimé). Télescope retiré, alimentation et USB débranchés. Retirez molettes, ressorts et mâchoires.
14. Couchez la monture côté platine. Retirez la plaque inférieure, puis la plaque latérale A, près du moteur AD.
15. Coupez le collier des câbles moteurs. Retirez les deux M4x6 de la plaque supérieure et la petite M3x5 en haut de la plaque latérale B, **pas les deux M3x5 de la plaque supérieure**. Ouvrez-la comme une porte, charnière côté platine, de **6 cm au plus**.
16. Repérez le + de la fiche `IN1`, débranchez-la, puis l'adaptateur USB de `U13`. Libérez le câble sous la vis du Teensy, remettez-la. Dévissez de `P3` les fils jaunes du frein, collez-les au moteur AD. Coupez les derniers colliers. Posez la plaque à côté, isolée.
17. Kit Alimentation déjà monté : sortez le [berceau de sa carte à fusibles](../power/use.fr.md#take-the-cradle-out).

### Monter la platine et faire l'essai au carton

18. Couchez la monture sur la plaque latérale B. Dévissez l'ancienne platine, gardez-la. Tenez le tube `TRIAL` dans l'arbre, collerette à 2 mm de son bout, et tournez la grande poulie à la main. S'il frotte, une vis de pression dépasse : corrigez-la.
19. Passez l'adaptateur, puis la XT30, dans l'arbre. Posez la platine sur la couronne, rainure parallèle à l'axe AD. **Notez le côté du tiroir :** c'est votre repère de départ.
20. Une tête de vis dans l'un des 12 trous ? Tournez la grande poulie : cinq tours avancent la couronne d'un trou. **Ne retirez jamais cette vis.**
21. Mettez 4 des 12 M3x30, à peine serrées. Chaque tête doit porter la marque **12.9**.
22. **Essai au carton.** De l'intérieur, passez le carton entre tube et grande poulie, tout autour, en quatre positions.
23. **S'il coince, ne faites pas tourner les moteurs.** Desserrez le tube, glissez 0,2 mm de papier sous la patte opposée au côté qui touche (côté tiroir : sous les deux pattes de côté), ou montez le tube de rechange et refaites la partie 2.
24. Mettez les 12 vis avec du frein-filet, en croix : **1,8 N·m**. Refaites l'essai au carton.

### Poser les câbles

25. Deux colliers de 3,6 × 300 mm autour du moteur AD, l'un à mi-hauteur, l'autre 5 à 7 mm plus bas, têtes dans le coin entre plaque inférieure et plaque latérale A. Le câble USB descend sous les deux, fait une boucle, remonte sous les deux. Emballez l'adaptateur de ruban isolant.
26. Suivez la colonne de votre monture.

| | Avec le kit Alimentation | Sans lui |
|---|---|---|
| Fusible près de la batterie | 15 A | **5 A** |
| Fusible de la platine | mettez F1, **10 A** | **3 A,** sur le câble |
| Fusible de la monture | F2, 5 A, **retiré jusqu'à l'étape 29** | aucun |
| Fils 12 V | son guide les attache. Repère jaune sur `SADDLE`, jamais sur `INPUT` | repère attaché à l'entretoise en laiton du frein la plus proche du moteur AD. Passez sous le moteur DEC, jamais entre les moteurs |
| Fils jaunes du frein | par la fenêtre du berceau | 15 mm de gaine souple côté frein, montée entre les moteurs, loin de la poulie DEC |
| XT30 | sur la carte à fusibles | à plat derrière le moteur DEC, avec le fusible, sous du ruban polyimide |
| `IN1` | libre jusqu'à l'étape 30 | câble branché, monture éteinte. Isolez le câble de l'ancienne bride : alimentation sur le jack de la carte principale |

> [!CAUTION]
> **La fiche de `IN1` peut entrer à l'envers.** Broche 1, pastille carrée, côté plaque inférieure : −. Broche 2 : +. Elle entre aussi dans `U13` et `H2` : le 12 V y détruit l'électronique. Contrôlez à chaque fois.

27. **Premier essai du 12 V,** adaptateur encore emballé :
    - [ ] Alimentation débranchée : le + de la XT60 ne bipe ni avec le −, ni avec une entretoise en laiton. Bip très court : normal.
    - [ ] Alimentation limitée à 1 A : 12 V sur la XT60, + au bout carré, et sur les deux jacks, + au centre.
    - [ ] Limite à 5 A : la XT60 donne 3 A pendant 10 minutes (2,5 A sans le kit Alimentation). Cela prouve que le fil noir est bon : s'il casse, le courant passe par le petit fil USB et aucun fusible ne fond.

### Fermer la monture

28. **Débranchez l'alimentation.** Kit Alimentation : ruban devant le berceau. Adaptateur loin de la poulie, tournez DEC de −180° à +180° et retour. Déballez l'adaptateur : aucun bip entre ses pastilles et le + de la XT60.
29. Montez l'entretoise de 11 mm sur la carte principale, à la place de la vis près du bornier DEC. Ruban polyimide sur ce moteur, côté adaptateur. Kit Alimentation : mettez F2 (avec la carte à fiche IN1, seulement après l'étape 30).
30. Plaque supérieure tenue ouverte de 6 cm : attachez les câbles moteurs à l'entretoise, branchez les fils jaunes sur `P3`, la fiche sur `IN1` (kit Alimentation : câble pincé sous la vis du Teensy), l'adaptateur sur `U13` avec sa M3x6. Son trou doit tomber sur l'entretoise.
31. Couchez le mou à plat au-dessus du moteur AD, loin de la courroie DEC et des cartes des moteurs. Fermez doucement, côté plaque latérale B d'abord : ses deux M4x6 à **0,7 N·m**, [les autres ici](../../hemy-v2.0/assembly.fr.md#les-28-vis-du-châssis). Rattachez les câbles moteurs.

<img src="pictures/usb-loop.png" width="820" alt="Le câble USB contre le moteur AD, vu de côté et de dessus : il sort du tube DEC, passe sous les deux colliers longs, fait une boucle en bas, repasse sous les colliers et monte à l'adaptateur">

*À gauche, de côté ; au centre, de dessus. Rouge : poulie DEC. Gris clair : câble trop long.*

32. **Boucle USB.** Mettez le repère sous le collier du haut : **44 mm, 45 au plus,** jusqu'à la fin de la gaine. Tout le mou va dans la boucle. Serrez le collier du haut, puis celui du bas.
33. Tournez DEC à la main de −180° à +180°, 20 fois : **plus de 2 mm** entre câble et poulie. Nouvel essai au carton : s'il coince, un fil tire, refaites son collier. Au moins 1 mm entre le collier du haut et le bout du tube passe-câble (et le drapeau du kit Home) sur un tour complet de DEC. Sinon, plaquez mieux le câble contre le moteur ou descendez le collier du haut, puis refaites le repère. Finissez en position de départ, tiroir du côté noté.
34. [Contrôlez les câbles](../rules.fr.md#check-the-cables-before-you-close). Remettez la plaque latérale A. Elle doit se fermer sans appuyer sur les colliers.
35. Graissez les trous des mâchoires, pas le filetage des molettes. Remettez mâchoires, ressorts, molettes.
36. Plaque inférieure : une bande de papier doit glisser entre elle et les fils.
37. **Plaques d'arrêt,** pour une Losmandy seulement : une à chaque bout de l'assise basse, deux M5x16 chacune, frein-filet, 3 N·m (non calculé). Dans tous les cas, une **vis qui dépasse de 3 à 8 mm sous chaque bout de la queue d'aronde** bute sur la plaque, ou sur le bout de la platine. Sans elle, rien n'arrête le télescope.

## 4. Avant le télescope

- [ ] Alimentation limitée à 1 A, puis 5 A. Lancez le suivi : **vous entendez le frein AD se libérer.** Sinon, contrôlez `P3`.
- [ ] Pour les deux prises USB, mettez `HEMY_USB_FULL_SPEED` sur `ON` et [flashez](../../firmware/README.fr.md) par la platine.
- [ ] **Essai d'une heure :** 7,5 A sur la XT60, avec une alimentation de 11 A (2,4 A sans le kit Alimentation). Connecteurs tièdes au plus. Kit Alimentation : [mesurez aussi ses fusibles](../power/build.fr.md#before-the-telescope). D'ici là, 5 A en tout.
- [ ] Tour complet de DEC, molettes serrées, puis ouvertes de 8 mm : rien ne touche.
- [ ] [Essai du frein](../../hemy-v2.0/assembly.fr.md#etape-18) réussi. DEC rééquilibré.
- [ ] Télescope tenu à la main : allez lentement à chaque limite AD, et tout autour de DEC. 30 mm libres entre caméra et trépied.
