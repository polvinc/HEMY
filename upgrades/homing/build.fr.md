[Accueil](../../README.fr.md) · [Toutes les améliorations](../README.fr.md) · [Kit Home](README.fr.md) · [Acheter](buy.fr.md) · **Construire** · [Utiliser](use.fr.md) · *[In English](build.md)*

# Construire le kit Home

Les kits [Alimentation](../power/README.fr.md) et [Platine](../saddle/README.fr.md) sont déjà dans la monture. Pas de télescope avant la fin.

**Outils :** ceux des deux kits, une clé Allen de 1,5 mm, un fer à souder fin, une loupe.

## 1. Ouvrir la monture

1. Avec les moteurs, amenez la monture au départ : platine en haut, rainure parallèle à l'axe AD (RA en anglais, le nom gravé et imprimé).
2. Vu de derrière, côté pied, **tournez les deux axes de 45 à 55° vers la droite** ([image](#6-première-recherche-du-départ)) : les drapeaux ne gêneront pas les capteurs.
3. Débranchez l'alimentation et l'USB. Couchez la monture côté platine, sans bouger les axes.
4. Repérez le + de `IN1` et les fiches des moteurs. À deux, ouvrez la plaque supérieure, de 6 cm au plus, et [sortez le berceau](../power/use.fr.md#take-the-cradle-out). Débranchez les moteurs, retirez cette plaque.
5. Remettez la plaque latérale A, puis retirez la B : le châssis en garde toujours une.

## 2. Souder et essayer les capteurs

<img src="pictures/wiring.svg" width="800" alt="En haut : pastilles H1 de la carte principale, entre les deux borniers des moteurs, avec les fils des câbles AD et DEC. En bas : la carte du capteur, sa fente, sa LED rouge et les quatre contacts de son connecteur J1">

**Avec la [carte de liaison](../saddle/link-board.fr.md),** suivez sa page au lieu des étapes 6 et 7.

6. Coupez la fiche à un bout de chaque câble. Gardez 250 mm pour AD, 200 mm pour DEC. Soudez-les aux pastilles `H1`. Broche 1 : la seule pastille carrée.

   | Contact de la fiche | Couleur habituelle | Câble AD | Câble DEC |
   |---|---|---|---|
   | 1, masse | noir | broche 1 | broche 2 |
   | 2, 5 V | rouge | broche 7 | broche 8 |
   | 3, à isoler | bleu | – | – |
   | 4, signal | jaune | broche 3 | broche 4 |

7. Contrôlez au multimètre : fiez-vous aux contacts, pas aux couleurs. Ces paires ne doivent **pas** biper : 1-7, 1-3, 3-4, 3-5, 2-4, 4-6, 5-7, 6-8.
8. Carte principale sur un isolant, sans moteurs, frein ni `IN1` : alimentez sa prise ronde en 12 V, limité à **1 A**. Sur chaque fiche, mesurez **5 V** entre les contacts 2 (+) et 1 (−).
9. Éteignez, branchez les cartes des capteurs, rallumez. La LED rouge est **éteinte** quand la fente est vide, **allumée** avec le bord d'un drapeau dedans. Débranchez tout.

## 3. Préparer les supports

10. Vissez chaque carte sur son support, capteur vers l'axe : deux M2x5, doucement.
11. Centrez deux écrous M2 dans chaque contre-mâchoire avec une M2x10, collez leurs côtés, retirez les vis.
12. Branchez le câble **DEC**, avec de la colle sur le côté de la fiche. Posez ses fils à plat sur le bras, face au moteur DEC, sous un tour de ruban polyimide, 25 à 30 mm après la fiche. Repère sur le câble : 42 mm après le ruban.
13. Essayez chaque drapeau sur le tube de rechange de son kit : sa languette entre dans l'encoche, sans forcer.

## 4. Monter les pièces

<img src="pictures/fit.png" width="900" alt="Ordre des mouvements. À gauche, AD : le support glisse vers l'axe, puis de côté sur son entretoise en laiton, et la contre-mâchoire le ferme. À droite, DEC : le support descend, puis va de côté sur son entretoise, et la contre-mâchoire descend du côté du moteur">

*À gauche : AD, par l'ouverture de la plaque latérale B. À droite : DEC, par le dessus.*

14. Refaites l'essai au carton des deux kits : ensuite, les drapeaux cachent cet espace.
15. **Drapeau AD :** passez-le par-dessus les fils, demi-disque vers la plaque inférieure, languette au-dessus de l'encoche. Enfoncez-le avec un bâtonnet. Le bout mince de la jauge (0,6 mm) glisse entre drapeau et poulie, tout autour.
16. **Câble AD :** posez la carte principale à moins de 5 cm de la monture. Passez la fiche entre le moteur AD et la grande poulie DEC, sous le moteur DEC, puis dehors par l'ouverture de la plaque latérale B. Branchez-la, colle sur le côté.
17. **Support AD :** prenez l'entretoise libre du frein, côté platine. Glissez le support vers l'axe, 3 mm à côté d'elle, puis décalez-le dessus. Contre-mâchoire, deux M2x10.
18. **Réglez-le avec les deux jauges :** le bout mince à plat entre support et poulie, le bout épais (1,6 mm) debout entre les pointes du capteur et le moyeu. Serrez tour à tour, à deux doigts. Il doit rester environ 1 mm entre les moitiés.
19. **Drapeau DEC :** par-dessus les fils et l'adaptateur USB, demi-disque vers le moteur AD.
20. **Support DEC :** prenez l'entretoise près de la plaque supérieure, à côté de la vis de pivot du moteur DEC : les autres bougent avec la courroie. Réglez-le comme à l'étape 18.

## 5. Contrôler, coller, refermer

21. Jauges retirées, tournez à la main la grande poulie AD, 12 tours en s'éloignant du départ. La courroie DEC doit passer 0,6 mm au-dessus du drapeau.
22. Ramenez chaque axe un peu après le départ : 32 tours pour AD, 20 pour DEC. **La fente est vide avant le départ, et tient le demi-disque après.** Si DEC fait l'inverse, tournez son drapeau d'un demi-tour.
23. Collez chaque moyeu à son tube avec une goutte, jamais sur le disque ni les fils. Une fois sec, ramenez les axes au départ, à l'œil.
24. Collez le câble AD à plat sous le moteur DEC, au ruban. Repère 68 mm après le ruban. Il monte entre les moteurs, jamais le long de la plaque latérale B.
25. Remettez la plaque latérale B : elle ne doit pas toucher le support AD. Si elle le touche, desserrez la pince, écartez un peu le support de la plaque et réglez de nouveau avec les deux jauges (étape 18). Retirez la plaque latérale A. Remettez le [câble USB](../saddle/build.fr.md#poser-les-câbles), puis le [berceau](../power/build.fr.md#tie-the-wires-and-push-the-cradle-in). Gardez 2 mm entre drapeaux et fils. Le carton ne passe plus : vérifiez à l'œil que les moyeux sont centrés dans les poulies.
26. Attachez les câbles des capteurs avec ceux des moteurs, **repères sous le collier**. Plus longs, ils pourraient toucher la poulie DEC. Serrez bien le collier, tête du côté opposé au support DEC. **Contrôlez le + de `IN1` avant de le brancher :** inversé, il peut détruire la carte. [Refermez le haut](../saddle/build.fr.md#fermer-la-monture) et la plaque latérale A.

## 6. Première recherche du départ

> [!WARNING]
> Sans la plaque inférieure, **la carte à fusibles est nue et sous tension :** n'y touchez pas. Alimentation limitée à 1 A, puis à 5 A avant le suivi.

27. Faites les [contrôles au multimètre](../power/build.fr.md#before-the-telescope). Monture debout sur sa plaque Vixen, berceau tenu par du ruban.
28. Mettez `HEMY_KIT_HOMING` à `ON` (jamais sans les capteurs) et [flashez](../../firmware/README.fr.md).
29. Mettez la monture au départ à l'œil, allumez, attendez la date et l'heure. Cliquez sur **La monture est au départ**, puis lancez le suivi. **Vous devez entendre le frein AD se libérer.** Sinon, ne bougez pas AD : débranchez, contrôlez `P3`.
30. Tournez les deux axes de 20°, puis envoyez `:hD#` dans le moniteur série. À droite : `0,0`. À gauche : `1,1`.

    <img src="pictures/flags.svg" width="800" alt="La monture vue de derrière. Axe à droite : LED éteinte, 0. Axe à gauche : LED allumée, 1. Pareil pour AD et DEC">

31. Tournez AD, puis DEC, de 90° de chaque côté. Rien ne doit frotter.
32. Depuis 20°, cliquez sur **Chercher le départ**, doigt sur **STOP**. Chaque axe doit revenir au départ et s'y arrêter. Relancez le suivi, essayez l'autre côté, puis 90°.
33. **Essayez la sécurité.** Avec les touches, tournez AD de 20° à droite, débranchez, puis tournez-le à la main à 20° à gauche : 11 tours de grande poulie. Allumez, lancez le suivi, **Chercher le départ** : rien ne doit bouger. Après **La monture est au départ** et le suivi, la recherche marche.
34. Débranchez, retirez le ruban, fermez la plaque inférieure : une bande de papier doit passer entre elle et les fils.

## Si un capteur ne répond pas

| Vous voyez | Regardez |
|---|---|
| LED toujours éteinte | soleil, halogène, pas de 5 V, drapeau qui laisse passer l'infrarouge : ruban aluminium |
| LED toujours allumée | poussière ou fil dans la fente, capteur soudé à l'envers |
| `:hD#` ne change jamais | fil du signal, ou AD et DEC inversés sur `H1` |
| `:hD#` donne l'inverse | drapeau, ou départ lui-même, faux d'un demi-tour |
| `:hD#` répond un seul `0` | `HEMY_KIT_HOMING` n'est pas à `ON` |
