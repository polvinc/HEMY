[Accueil](../../README.fr.md) · [Toutes les améliorations](../README.fr.md) · [Kit Alimentation](README.fr.md) · [Acheter](buy.fr.md) · **Construire** · [Utiliser](use.fr.md) · *[In English](build.md)*

# Construire le kit Alimentation

À l'établi, puis 3 heures ou plus sur la monture (estimation), à deux pour la plaque supérieure. Lisez d'abord les [règles](../rules.fr.md).

> [!CAUTION]
> **Ne tirez jamais sur un fil, ne poussez jamais le tube passe-câble de côté.** L'arbre qui l'entoure tourne 100 fois plus vite que l'axe AD (RA en anglais, le nom gravé et imprimé).

## Les fils

Le rouge est le +. « Tube » : le bout du tube passe-câble. Ruban et coupe à 1 mm près. Fiches : [page câblage](../wiring/README.md) (en anglais). F0 à F3 : les [quatre fusibles](../rules.fr.md#which-fuses-which-current). Sur la carte principale : `IN1` 12 V, `P3` frein, `U13` USB.

| Fil | De | À | Longueur |
|---|---|---|---|
| Rouge 16 AWG | XT60 de la bride, **bout carré** | petite carte `IN` | **42 mm,** 44 au plus : aucun fusible de la monture ne le protège |
| Rouge 16 AWG | petite carte `OUT` | MR30 **femelle**, contact seul à un bout | 0,26 m, puis ruban blanc à 40 mm du tube, coupe à **85 mm** |
| Noir 16 AWG | XT60, bout biseauté | même MR30, autre bout. Milieu vide | 0,24 m, puis de même |
| Paire 16 AWG | carte à fusibles `IN` | MR30 **mâle**, mêmes contacts | **107 mm** |
| Paire 16 AWG | carte à fusibles `SADDLE` | XT30 **femelle**, + au bout carré | **92 mm** |
| Paire 18 AWG | carte à fusibles `IN1` | fiche à 2 broches | **100 mm** |
| Paire 12 V | nouvelle platine | XT30 **mâle** | ruban jaune à 43 mm du tube, coupe à **85 mm** |
| | platine v2.0 | XT30 **mâle** | ruban jaune à 47 mm de la poulie DEC, coupe à **90 mm** |
| Paire 14 AWG | batterie, + à travers le fusible F0 | XT60 **femelle**, + au bout carré | 1,5 m au plus, F0 à moins de 20 cm de la batterie |

## À l'établi

<a name="flange-and-inlet-fuse"></a>

### Bride et fusible d'entrée

<img src="pictures/inlet-fuse.png" width="520" alt="La bride rouge, la XT60 jaune dans sa rainure, le boîtier du fusible ouvert et le tube passe-câble">

1. Bride : six taraudages M3 au fond, une M5x12 traverse à la main chaque M5. Bout du tube : Ø 15,8 à 16,1 mm, sans bavure.
2. Petite carte : soudez les deux fils rouges, puis le porte-fusible ([méthode](boards/inlet-fuse/netlist.md#how-to-solder-it)).
3. Boîtier à plat sur l'oreille de la bride, son bec dans l'encoche.
4. Soudez la XT60 : rouge dans l'axe de la broche, noir le long de la sienne.
5. Descendez ensemble la XT60 et la petite carte, **le + vers le centre de la bride**. Oreilles dans la rainure, fils dans le bec.
6. Fils longs dans la gorge. Montez le toit (M3x20) et le couvercle (deux M3x8). **Jamais de vis plus longues, pas de frein-filet.** 0,3 N·m au plus.
7. Fils dans le tube. Semelle à plat, aucun fil dessous. Six M3x6, en croix, 0,3 N·m.
8. Glissez 40 mm de gaine tressée sur les deux fils, moitié dans le tube. Ruban sur l'autre bout.
9. Ruban, coupe, puis soudez la MR30. Écrivez `INPUT` dessus.
10. Sans F3, aucun bip : + de la XT60 avec + d'`INPUT`, + avec −, chaque contact avec un filetage de la bride. Montez F3, **15 A, jamais plus** : le + bipe avec le +.
11. Montez le capot bleu (M2x12, pas serrée). Fermez-le 20 fois. Plus de clic ? Montez l'autre.

<a name="fuse-board"></a>

### Carte à fusibles

12. Essayez le berceau vide dans la monture, sur les entretoises en laiton du frein. Limez où il force.
13. Soudez les composants ([méthode](boards/fuse/netlist.md#how-to-solder-it)). **À l'envers, le module Pololu ne protège rien :** le jour doit passer par le trou `LIGHT HOLE`.
14. Soudez les trois paires : pastille ronde +, pastille carrée −. Les deux condensateurs vont sur la fiche à 2 broches, **patte rayée au − :** à l'envers, risque d'éclatement.
15. Coupez les queues de soudure au dos : 2,1 mm au plus, **1,5 mm** avec le berceau 11.
16. Fixez la carte : deux écrous carrés, deux M3x4, **jamais plus longues**, clé tenue à deux doigts. Berceau 12 : mousse derrière. Berceau 11 : rondelles minces sous les têtes et, derrière, **la deuxième feuille isolante, 45 × 39,5 mm, obligatoire.**
17. Vissez l'écran des fils (deux M3x8). Fermez le collier A, enfilez B et C ([tableau](#tie-the-wires-and-push-the-cradle-in)).

<a name="check-the-fuse-board-without-f1-and-f2"></a>

### Essai de la carte à fusibles, sans F1 ni F2

Composants vers vous, porte-fusibles en bas.

| Essai | Bon |
|---|---|
| + et − de chaque paire | aucun bip, sauf un bref sur `IN1` |
| + d'`IN` et contact droit de F1 | **pas 0 Ω :** 0 Ω veut dire que le module est à l'envers |
| 13 V sur `IN`, limités à 0,5 A | 13 V sur les contacts droits, moins de 5 mA |
| 13 V inversés | ni courant, ni tension |
| Contact gauche de F1, de F2 | bipe avec le + de `SADDLE`, de la fiche à 2 broches |

**Jamais de XT30 sur `INPUT` :** branchée sur `SADDLE`, elle contournerait F1.

## Sur la monture

**Avec le kit Platine, le même jour :** étapes 18 à 24 ici, [13 à 25 de la platine](../saddle/build.fr.md#3-sur-la-monture), 29 à 34 ici, 26 à 35 de la platine : F1 se met à son étape 26, F2 à son étape 29, ou après l'étape 30 avec la carte-fiche IN1. Puis 39 à 44 ici, et les plaques d'arrêt, étape 37 de la platine.

<a name="fit-the-flange"></a>

### Monter la bride

18. Position de départ, télescope retiré, alimentation débranchée. Avant de retirer la plaque Vixen, regardez : au départ, elle doit aller de la plaque inférieure vers la platine. Si la vôtre est en travers, elle tournera de 90° avec la nouvelle bride : contrôlez la mâchoire de votre trépied. Retirez plaque Vixen et plaque inférieure. Une M5x12 doit dépasser de la plaque Vixen de 6,5 à 10 mm : sinon, arrêtez-vous.
19. Repérez le + de la fiche sur `IN1`, puis débranchez-la. Retirez les 12 M3x30 et l'ancienne bride. Contrôlez les six M4x10 sous le châssis A, **1,0 N·m** : le boîtier en cachera une. Ancienne bride avec un jack 12 V (PCB08) ? Notez où vont ses deux fils sur la carte principale, débranchez-les là, et sortez-les de l'arbre avec la bride.
20. Tube de rechange dans l'arbre, semelle à 2 mm du bout : tournez la grande poulie à la main. S'il frotte, une vis de pression dépasse : corrigez.
21. Ficelle attachée aux fils, pas à la fiche : montez-les dans l'axe avec la bride. **Le boîtier du fusible va côté platine.**
22. Une tête de vis dans un des 12 trous ? Tournez la grande poulie : cinq tours décalent la couronne d'un trou. **Ne retirez jamais cette vis.** Montez 4 M3x30 marquées **12.9**, à peine serrées.
23. **Essai du carton, obligatoire.** Un carton de 0,5 mm passe entre tube et grande poulie, tout autour, à chaque quart de tour. **S'il coince, ne lancez pas les moteurs :** recentrez le tube, ou changez-le.
24. Les 12 vis au frein-filet, en croix, **1,8 N·m**. Marquez les têtes. Nouvel essai du carton. Ramenez AD au départ.

<a name="prepare-the-wires-inside-the-mount"></a>

### Préparer les fils dans la monture

25. Couchez la monture côté platine. Retirez la plaque latérale A. Coupez le collier des câbles moteur, et ceux d'une nouvelle platine.
26. Retirez les deux M4x6 de la plaque supérieure, **pas ses deux M3x5**, et la petite M3x5 en haut de la plaque latérale B. Ouvrez la plaque supérieure comme une porte, charnière côté platine, **6 cm au plus**.
27. Débranchez `U13`. Libérez le câble sous la vis du Teensy. Dévissez de `P3` les fils jaunes du frein. Coupez le dernier collier. Posez la plaque à côté, isolée.
28. Platine v2.0 : trouvez le + (il bipe avec le centre du jack), coupez fiche et fusible, **glissez une gaine tressée dans tout l'arbre :** ces fils frottent sur la poulie (calculé). Montez la XT30. Nouvelle platine : retirez son câble à fusible de 3 A, raccourcissez ses fils (tableau), passez ses [deux longs colliers](../saddle/build.fr.md#poser-les-câbles).

<a name="tie-the-wires-and-push-the-cradle-in"></a>

### Attacher les fils et pousser le berceau

<img src="pictures/wire-guard-ties.png" width="760" alt="Le berceau et les fils vus de deux côtés : les connecteurs sous l'écran, les colliers en vert, la grande poulie en dessous">

*Rouge : bride. Bleu foncé : platine. Orange, bleu clair : carte à fusibles. Jaune : frein.*

| Collier | Fente de l'écran | Tient |
|---|---|---|
| A | 2 | les fils d'`IN` et de `SADDLE`, serré |
| B, long | 3 | les huit fils, serré, tête en bas |
| C, long | 4 | les deux connecteurs branchés, 1 mm de jeu, **tête en haut : la courroie tourne dessous** |
| D | entretoise en laiton du moteur AD | les deux fils de la bride |

29. Fils du frein : 15 mm de gaine souple jusqu'au frein, sans air chaud. Passez-les par la fenêtre du berceau.
30. Berceau à 35 mm de sa place au plus : passez les fils des deux tubes dans le collier B, **jamais côté frein**. Branchez `INPUT` sur `INPUT`, `SADDLE` sur `SADDLE`. Ruban polyimide autour d'`INPUT`.
31. Poussez le berceau contre les deux cales de 10 mm ([image](pictures/cradle-spacers.png)). Amenez les deux rubans à la fente 3, sans tirer. Fermez le collier B.
32. Couchez `INPUT` à plat côté moteur AD, `SADDLE` sur la tranche. Pliez les fils d'`IN` vers le haut de 30°, au ras du capuchon. Fermez le collier C.
33. Retirez les cales, poussez doucement le berceau. Fermez le collier D. Fils du frein attachés au pied du berceau.
34. Nouvel essai du carton. Une bande de 1 mm doit passer entre connecteurs et grande poulie. Chaque fil à 3 mm des poulies et courroies.

<a name="close-the-top"></a>

### Fermer le haut

> [!CAUTION]
> **La fiche d'`IN1` peut entrer à l'envers.** Broche 1, pastille carrée, côté plaque inférieure : le −. Broche 2 : le +. Multimètre à chaque fois : à l'envers, elle peut détruire la carte principale. Jamais dans `U13` ni `H2`.

35. Plaque supérieure ouverte de 6 cm : câbles moteur attachés à l'entretoise de l'adaptateur USB, fils jaunes vissés dans `P3`, `IN1` branché. Son câble dans l'attache isolée, sous la vis du Teensy (M3x6).
36. Aucun bip entre l'adaptateur USB et le + de la platine ? Branchez-le dans `U13`.
37. Couchez le mou à plat entre moteur AD et Teensy. Fermez la plaque supérieure, côté plaque latérale B d'abord. M4x6 : **0,7 N·m**. Attachez les câbles moteur.
38. [Contrôlez les câbles](../rules.fr.md#check-the-cables-before-you-close), remontez la plaque latérale A.

<a name="fuses-vixen-plate-and-bottom-plate"></a>

### Fusibles, plaque Vixen et plaque inférieure

39. F1 : **3 A avec la platine v2.0, jamais plus. 10 A seulement avec la nouvelle.** F2 : 5 A. Un bouchon sur le jack de la carte principale : il est sous tension.
40. Plaque Vixen : quatre **M5x12, jamais plus longues**, frein-filet, **4 N·m**. Elles portent tout. **Avec la Polar Base :** pas de plaque Vixen. Passez d'abord le collier du câble d'alimentation dans les deux trous du bras, dans la gorge sous le bras. Montez ensuite le plateau basculant comme à l'[étape 18 de son guide](../../polar-base/build.fr.md#18-le-plateau-basculant-sur-la-monture), avec les huit vis.
41. AD au départ, fils non vrillés : **tracez un trait à cheval sur bride et châssis**, le repère de [chaque nuit](use.fr.md#every-night).
42. Feuille isolante dans la plaque inférieure : 7 mm du bord haut, 1,5 mm du bord côté plaque latérale B. Notez F1 et F2 à côté.
43. Une bande de papier doit glisser entre fils et plaque. **Les deux cales doivent être sur la table.** Laissez la plaque ouverte.
44. Attachez le câble d'alimentation au bras : la XT60 n'a pas de verrou. La mâchoire du trépied ne dépasse pas le dessus de la plaque Vixen.

<a name="before-the-telescope"></a>

## Avant le télescope

**Alimentation débranchée, rien sur la platine**

- [ ] + et − de la XT60 : aucun bip.
- [ ] − de la XT60 avec F1, puis F2 : aucun bip qui dure.
- [ ] Entretoise en laiton avec le + de la XT60, F1, F2 : aucun bip.

**Sous tension, plaque inférieure retirée,** berceau tenu par du ruban, mains éloignées

- [ ] Câble d'alimentation : 11 à 15 V, + au bout carré.
- [ ] Limite à 1 A : 12 V à la prise de la platine, bonne polarité.
- [ ] `HEMY_KIT_POWER` sur `ON`, puis [flashez](../../firmware/README.fr.md). [Limites au méridien](../../firmware/settings.md#limits) : 60 minutes au plus, elles protègent les fils.
- [ ] Débranchez, fixez la monture debout par sa plaque Vixen, ou sur la Polar Base. Rebranchez, limite à 5 A, donnez [la date et l'heure](../../firmware/settings.md#date-time-and-place), lancez le suivi : **vous entendez le frein AD se libérer.** Sinon, contrôlez `P3` sans bouger AD.
- [ ] Les deux axes sur toute leur course, deux fois : rien ne frotte. AD s'arrête seul avant un demi-tour.

**Position de départ, alimentation débranchée, ruban retiré, essai du papier, plaque inférieure fermée**

- [ ] **Une heure** à 7,5 A sur la nouvelle platine, 2,4 A sur l'ancienne. Débranchez, mesurez aussitôt : **80 °C au plus sur le porte-fusible de F3, 60 °C sur la carte.** Plus chaud : moins de courant.
- [ ] La platine, molettes ouvertes de 8 mm, passe partout.
- [ ] [Essai du frein](../../hemy-v2.0/assembly.fr.md#etape-18) réussi. Puis le télescope, tenu à la main, lentement jusqu'aux limites : 30 mm libres entre caméra et trépied.
