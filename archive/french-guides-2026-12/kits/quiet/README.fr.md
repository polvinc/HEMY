# Kit Silence – une monture plus silencieuse

*[In English](../../../../upgrades/quiet/README.md) · [Tous les kits](../README.fr.md)*

Avec les réglages de la v2.0, un pointage fait deux bruits : un **sifflement** entre 7 et 14 kHz environ, dû à la façon dont les drivers des moteurs découpent le courant, et une **note** vers 780 Hz, due aux pas des moteurs. Ce kit supprime le premier et affaiblit la seconde. Il a trois parties. Commencez par la première : elle est gratuite, et elle peut suffire.

| Partie | Ce que vous faites | Coût | État |
|---|---|---|---|
| [A. Réglages](#reglages) | Changer une ligne et flasher | 0 | Compile. Pas essayé sur une monture |
| [B. Moteurs](#moteurs) | Remplacer le moteur AD. Pour le moteur DEC, aucune procédure n'existe encore | environ 10 € par moteur | Calculé. Pas essayé |
| [C. Amortissement](#amortissement) | Coller une feuille de butyle à l'intérieur de trois plaques | environ 5 € | Calculé. Pas essayé |

Le prix du silence : les pointages passent de 2,0 à **1,25°/s**. Un goto de 90° prend environ 76 s au lieu de 48 s. Le suivi ne change pas.

> [!IMPORTANT]
> Tous les chiffres de couple et de bruit sont calculés. N'attendez pas un silence total, et faites l'[essai de décrochage](#essai-de-decrochage) avant de mettre un télescope sur la monture.
> **La charge de 15 kg n'est pas validée avec ces réglages**, pas plus qu'avec ceux de la v2.0 : respectez la [limite de charge](../../../../README.md#limits-and-safety) (en anglais).

## Écouter d'abord

Prenez un téléphone, un enregistreur de son et une application qui affiche le spectre du son, par exemple l'expérience *Audio Spectrum* de phyphox. Placez le téléphone à 1 m de la monture, sur son propre support. Gardez toujours la même place, la même pièce et les mêmes réglages. **Pas de télescope sur la monture.** Comparez seulement l'avant et l'après : un téléphone ne mesure pas de vrais décibels.

1. Enregistrez 20 s, monture éteinte.
2. Enregistrez un pointage de 60° sur chaque axe avec votre firmware actuel.
3. Envoyez `:SX93,5#` (moitié de la vitesse, 1,0°/s) et enregistrez les mêmes pointages. La note doit s'affaiblir ; le sifflement doit rester.
4. Envoyez `:SX93,3#` pour revenir à la vitesse normale.

Si le point 3 rend déjà la monture beaucoup plus silencieuse, la partie A vous aidera.

<a name="reglages"></a>

## A. Réglages

1. Ouvrez [`Config.h`](../../../../mount/firmware/OnStepX/Config.h). Vers le début, trouvez `HEMY_KIT_QUIET` et mettez la valeur qui correspond à vos moteurs :

   | Valeur | Moteur AD | Moteur DEC | Courant des moteurs |
   |---|---|---|---|
   | `0` | – | – | Kit désactivé, réglages de la v2.0 |
   | `1` | 17HM15-0904S (v2.0) | 17HM15-0904S (v2.0) | 0,8 A |
   | `2` | 17HM15-1684S | 17HM15-0904S (v2.0) | 1,68 A en AD, 0,8 A en DEC |
   | `3` | 17HM15-1684S | 17HM15-1684S | 1,68 A |

   > [!CAUTION]
   > N'utilisez jamais `2` ou `3` si un axe réglé à 1,68 A a encore un moteur v2.0. Ce moteur est fait pour 0,9 A et surchaufferait.

2. Flashez le firmware **sans télescope** : voir le [guide du firmware](../../../../mount/firmware/README.md) (en anglais).
3. Tenez les deux axes et allumez la monture. Les moteurs sont alimentés l'un après l'autre, pendant environ une seconde chacun, et le frein AD s'ouvre pendant environ 1,5 s.
4. Envoyez `:GX92#`. La réponse doit être proche de `32.143` (1,25°/s). N'utilisez pas `:GX97#` pour ce contrôle : cette commande n'a qu'une décimale et affiche `1.2` ou `1.3`.
   Envoyez ensuite `:GXA0#`. La réponse doit être `0`. Si c'est `1`, les courants des moteurs viennent de la mémoire de la carte et non de `Config.h` : suivez la partie [mettre à jour une monture qui fonctionne déjà](../../../../mount/firmware/README.md#update-a-mount-that-already-works) (en anglais), mais ignorez son contrôle `2.0#`.
5. Enregistrez de nouveau les mêmes pointages. Le sifflement doit avoir disparu, avec une note plus faible vers 490 Hz.
6. Faites l'[essai de décrochage](#essai-de-decrochage).

Ce que l'option change, sur les deux axes :

| Réglage | v2.0 | Kit Silence |
|---|---|---|
| Mode du driver pendant les pointages | SpreadCycle | StealthChop, comme en suivi |
| Micropas pendant les pointages | 4 | 16 |
| Courant pendant les pointages | 1000 mA | 800 mA (1680 mA avec le nouveau moteur) |
| `SLEW_RATE_BASE_DESIRED` | `2.0` | `1.25` |
| `SLEW_RATE_MEMORY` | `ON` | `OFF` |

Le couple calculé à la sortie est de 44 à 45 N·m, contre 20 N·m pour la limite de charge actuelle.

<a name="essai-de-decrochage"></a>

### Essai de décrochage

Un moteur décroche quand l'effort est trop grand : il ne suit plus la commande. Il perd alors sa position sans aucun avertissement, et **le frein AD reste ouvert**. Cet essai vérifie que vous avez assez de marge.

1. Fixez sur la platine un poids qui donne 1,3 fois le couple de votre télescope : par exemple, 1,3 fois sa masse à la même distance de l'axe AD.
2. Dégagez l'espace autour de la monture. Mettez un appui solide sous le bras : le frein peut glisser avec cette charge.
3. Fixez un pointeur laser sur la platine avec du ruban adhésif, plus bas que les yeux, et marquez le point sur un mur à 10 m.
4. Moteurs froids, faites 10 gotos de 60° dans chaque sens, en passant par la position horizontale. Revenez au repère à chaque fois.
5. Tout décalage qui reste est un échec. Un cycle moteur perdu ne déplace le point que de 1,8 mm : regardez de près.
6. Recommencez en DEC, avec son déséquilibre normal.

**Si un axe décroche :** envoyez `:Q#`, puis **coupez le courant** : le frein AD se bloque alors. Tenez le tube, car l'axe DEC n'a pas de frein. Refaites l'alignement de la monture.

**Si l'essai échoue :** remettez `HEMY_KIT_QUIET` à `0`, ou utilisez la solution de repli ci-dessous.

<details>
<summary>Solution de repli : plus de couple, mais le sifflement est seulement réduit</summary>

Dans la partie `HEMY upgrade kits` à la fin de `Config.h`, avec `HEMY_KIT_QUIET` à `1` :

- mettez `AXIS1_DRIVER_DECAY_GOTO` et `AXIS2_DRIVER_DECAY_GOTO` à `SPREADCYCLE` ;
- mettez `AXIS1_DRIVER_IGOTO` et `AXIS2_DRIVER_IGOTO` à `1000`. Chacun y est défini deux fois : changez les lignes qui contiennent `800`, jamais celles qui contiennent `1680` ;
- mettez `SLEW_RATE_BASE_DESIRED` à `1.0`, avec un point et non une virgule.

Dans `src/lib/axis/motor/stepDir/tmcStepper/StepperSPI.cpp`, dans la partie TMC5160, ajoutez cette ligne juste après `((TMC5160Stepper*)driver)->begin();` :

```cpp
((TMC5160Stepper*)driver)->toff(3);
```

Flashez. `:GX92#` doit alors répondre environ `40.179` (1,0°/s). Refaites l'essai de décrochage. Cette version compile ; elle n'a pas été essayée sur une monture non plus.

</details>

<a name="moteurs"></a>

## B. Moteurs (option)

Le **17HM15-1684S** a la même taille et le même pas de 0,9° que le moteur v2.0, mais son bobinage demande beaucoup moins de tension. Il redonne un peu de couple en réserve, et il permet d'aller plus vite en mode silencieux. Un seul moteur, en AD, est l'étape la plus utile.

| | v2.0 : 17HM15-0904S | Kit : 17HM15-1684S |
|---|---|---|
| Courant nominal | 0,9 A | 1,68 A |
| Inductance | 13 mH | 4,6 mH |
| Résistance | 5,3 Ω | 1,7 Ω |
| Arbre | 5 × 22 mm | 5 × 24 mm, méplat de 15 mm |
| Fils | environ 300 mm, à mesurer | 500 mm |

L'arbre est plus long de 2 mm : il reste environ 2 mm d'espace à son bout (modèle 3D). Le méplat commence 2 mm plus loin du moteur : il est **trop loin** pour les vis de la poulie. Vous l'allongez à la lime, à l'étape 15 ci-dessous.

### Remplacer le moteur AD

**Seul le moteur AD est décrit.** Pour le moteur DEC, il faut aussi retirer la platine et repasser ses câbles dans la courroie : aucune procédure n'existe encore.

Il faut ouvrir la plaque inférieure, la plaque latérale A, et la plaque supérieure avec la carte principale. Une deuxième personne doit tenir la plaque supérieure pendant que vous branchez les fils. Comptez 2 à 4 heures, et plus avec le kit Alimentation ou Platine (estimation).

Outils : ceux des [règles pour tous les kits](../README.fr.md#regles), un pied à coulisse, une lime plate fine, une clé plate de 5,5 mm, un petit tournevis plat pour les borniers (manche de 20 mm d'épaisseur au plus), une pince à dénuder, des embouts de câblage avec leur pince, et du ruban adhésif. Il vous faut aussi des colliers neufs : deux de 2,5 × 100 mm pour les câbles des moteurs ; sans le kit Alimentation, un petit pour les fils du frein ; avec le kit Alimentation, deux de 2,5 × 150 mm et deux de 2,5 × 100 mm, plus deux de rechange de chaque ; avec le kit Platine, deux de 3,6 × 300 mm, plus deux de rechange. Si le câble de l'antenne Wi-Fi est libre, ajoutez une embase adhésive pour collier, 12 × 12 mm et 5 mm de haut au plus, et un collier de 2,5 × 100 mm. Pour les fils du frein, s'ils n'en ont pas encore, prenez 15 mm de gaine souple, de 3 à 3,5 mm de diamètre intérieur, et du ruban polyimide. Avec le kit Alimentation, préparez aussi ses deux cales de 10 mm. Avec le kit Alimentation ou Platine, prenez aussi de quoi refaire leurs contrôles : carton de 0,5 mm, bande de 1 mm, bande de papier, lampe, petit miroir, baguette en bois, pince à bec long et ruban polyimide. Pour l'essai du frein, à la fin, il vous faut un pèse-bagages et une barre rigide.

**Ouvrir la monture**

1. Retirez le télescope et débranchez l'alimentation. Avec le kit Alimentation ou Platine, amenez d'abord la monture en position home avec les moteurs, pour qu'aucun fil ne soit tordu. Couchez la monture du côté de la platine, sur une surface souple, la plaque inférieure vers le haut.
   **Avec le kit Contrepoids,** faites plutôt les étapes 1 à 6 de [Ouvrir la monture plus tard](../counterweight/README.fr.md#ouvrir) dans le guide du kit Contrepoids : elles retirent le télescope, le contrepoids, la barre, la plaque du contrepoids et la plaque inférieure A06, dans cet ordre. Continuez ensuite ici à l'étape 3.
2. Retirez la plaque inférieure A06 (2 vis M4x6 et 2 vis M3x5).
3. Retirez la plaque latérale A (A03) : 3 vis M4x6 et la petite vis M3 en haut. La carte principale passe à moins de 0,1 mm d'elle (calculé) et peut s'y accrocher quand la plaque supérieure bouge.
4. **Coupez d'abord le collier qui serre les câbles des moteurs repliés, au-dessus du moteur AD,** s'il y en a un : sinon, ces câbles tirent sur leurs borniers quand la plaque s'ouvre. Retirez ensuite les 2 vis M4x6 de la plaque supérieure A05, et la petite vis M3 en haut de la plaque latérale B. **Laissez les 2 vis M3x5 de la plaque supérieure :** elles tiennent les deux petits cubes, qui doivent monter avec elle. Laissez aussi les vis de la carte et de la poignée. **Avec le kit Platine, coupez aussi les deux colliers longs du câble USB,** autour du corps du moteur AD : entre ces colliers et l'adaptateur, le câble n'a aucun mou. Avec le kit Platine mais sans le kit Alimentation, décollez aussi le mou du câble de IN1, derrière le moteur DEC.
5. Ouvrez la plaque supérieure **comme une porte, charnière du côté platine**. Son bord de ce côté reste à environ 5 mm de sa place. Son bord du côté de l'ouverture s'écarte de **6 cm, pas plus**, moins si un fil se tend. Une deuxième personne la tient ainsi. Cette position est calculée, personne ne l'a essayée. Prenez une photo.
6. Dans cet ordre :
    - s'il y a un adaptateur USB, retirez sa vis d'angle et débranchez-le de U13. Avec la [carte de liaison](../saddle/link-board.fr.md), débranchez d'abord sa fiche USB (J2) et les deux fiches des capteurs ;
    - si un câble est tenu sous la vis du Teensy, retirez cette vis, libérez le câble, puis remettez la vis. Tenez le Teensy à plat avec un doigt : sans sa vis, il peut se soulever ;
    - s'il y a encore une fiche sur IN1, repérez son côté + et débranchez-la ;
    - dévissez les 2 fils du frein de P3. Le tournevis vient de l'ouverture, au-dessus du moteur AD ;
    - coupez le collier qui tient les câbles des moteurs à l'entretoise de l'adaptateur et, s'il y en a un, le collier fin des fils du frein, entre les deux moteurs.
7. Posez la plaque supérieure ouverte à côté de la monture, sur une surface qui ne conduit pas. Dévissez les 8 fils des moteurs, en notant leur ordre. **Avec le kit Home,** les câbles des deux capteurs relient cette carte à leurs supports. Laissez alors la plaque à moins de 5 cm de la monture, faites l'étape 8, puis retirez les deux supports. Vous les remettrez et les réglerez avec le chapitre 4 de [son guide](../homing/README.fr.md#montage), avant l'étape 25. Retirez la plaque supérieure avec sa carte. Si le câble de l'antenne Wi-Fi est libre, attachez-le maintenant : règle 10 des [règles pour tous les kits](../README.fr.md#regles).
8. **Seulement avec le kit Alimentation,** sortez le berceau de la carte à fusibles : faites les étapes 3 à 5 de [Sortir le berceau](../power/README.fr.md#sortir-le-berceau), dans son guide.
9. Coupez les autres colliers qui tiennent un fil ou un câble au moteur AD, s'il y en a.
10. **Seulement avec le kit Alimentation,** ramenez le bout libre du câble `ENTRÉE` à travers la boucle de la courroie. Le reste du câble reste dans son tube, fixé à la bride.

**Changer le moteur**

11. **À partir d'ici, l'axe AD est libre : rien ne doit être sur la monture.** Desserrez la vis M3x35 (S15) du support moteur. Sa tête est dehors, sous le châssis principal A : prenez la clé de 2 mm à bras court. Tenez l'écrou, à l'intérieur, avec la clé plate de 5,5 mm. Retirez l'écrou et la rondelle, puis tirez la vis de 10 mm vers la plaque Vixen : le support est libre. Cette plaque empêche la vis de sortir en entier, c'est normal.
12. Retirez les 2 vis M3x16 (S13) du support moteur. L'une d'elles est sous le moteur.

    > [!WARNING]
    > Ces deux vis ferment aussi le corps du réducteur. Gardez toutes les autres vis du châssis serrées, ne tirez pas sur la grande poulie, et remettez ces deux vis le jour même.

13. Retirez la courroie de la poulie 70 dents et amenez le moteur vers l'ouverture.
14. Sur l'ancien moteur, mesurez l'espace entre la face du moteur et la poulie 20 dents (C02) : environ 2,5 mm attendus. Notez-le. Retirez ensuite le support, la courroie, la poulie et les 3 entretoises (C11).
15. Allongez le méplat du nouvel arbre avec une lime fine, jusqu'à 4,5 mm de la face du moteur et sur 0,5 mm de profondeur : il reste 4,5 mm de l'arbre. Tenez l'arbre vers le bas et couvrez le roulement de ruban : aucun copeau ne doit y entrer.
16. Mettez la poulie sur le nouvel arbre, avec l'espace que vous avez noté. Regardez par le trou d'une vis sans tête : le méplat doit remplir le trou. Serrez cette vis sur le méplat, avec du frein-filet.
17. Vissez les 3 entretoises sur le nouveau moteur. Son câble doit sortir du même côté qu'avant : sur la monture, vers le moteur DEC.
18. **Mettez la courroie autour de la poulie, puis** vissez le support (3 vis M3x12, S12) : après, la courroie n'entre plus. Voir l'[étape 4 du guide d'assemblage](../../../../mount/assembly.fr.md#etape-4).
19. Coupez les fils neufs à la longueur des anciens, dénudez 5 mm et mettez des embouts.
20. Repérez les deux bobines du nouveau moteur au multimètre : entre les deux fils d'une même bobine, il affiche environ 1,7 Ω. Marquez chaque paire.

**Refermer la monture**

21. **Seulement avec le kit Alimentation,** repassez le bout du câble `ENTRÉE` à travers la boucle de la courroie.
22. Remettez le moteur avec ses 2 vis M3x16 et sa vis M3x35, et la courroie sur la poulie 70 dents, comme dans la même étape 4, à partir du point 7. Sautez les points 9 et 10 : le frein est resté en place. Tendez la courroie régulièrement, juste assez pour qu'elle ne saute pas de dent, puis faites les contrôles de la fin de cette étape.
23. **Seulement avec le kit Platine,** passez deux colliers neufs de 3,6 × 300 mm autour du corps du moteur AD et du câble USB, comme dans son guide : [Poser le câble USB sous ses deux colliers](../saddle/README.fr.md#poser-le-câble-usb-sous-ses-deux-colliers). Fermez-les de quelques crans seulement : vous les serrez à l'étape 29.
24. Laissez la plaque latérale A de côté, avec ou sans le kit Platine : elle se remonte après la plaque supérieure.
25. **Seulement avec le kit Alimentation,** remettez l'axe AD en position home : les deux repères de peinture sont face à face, et les fils dans l'axe ne sont pas tordus. Remettez ensuite le berceau : enfilez deux colliers neufs B et C comme à l'étape 41 de l'établi de son guide, puis faites les étapes 17 à 38 de [Attacher les fils et pousser le berceau](../power/README.fr.md#attacher-les-fils-et-pousser-le-berceau).
26. Posez la plaque supérieure ouverte à côté de la monture, comme à l'étape 7. Branchez une bobine du nouveau moteur sur les broches 1 et 2 du bornier AD, et l'autre sur les broches 3 et 4. Les couleurs peuvent être différentes de celles de l'ancien moteur. Branchez le moteur DEC comme sur votre photo. **Sans le kit Alimentation,** mettez aussi la gaine des deux fils du frein, s'ils n'en ont pas encore, comme aux trois premiers points de l'étape 20 du [guide du kit Alimentation](../power/README.fr.md#attacher-les-fils-et-pousser-le-berceau).
27. Une deuxième personne tient la plaque supérieure **ouverte de 6 cm, comme une porte**, comme à l'étape 5. Si un fil ou un câble se tend, refermez un peu la porte : ne tirez jamais dessus. Dans cet ordre :
    - attachez de nouveau les câbles des moteurs à l'entretoise de l'adaptateur USB, avec un collier neuf, sa tête du côté opposé au moteur DEC. **Avec le kit Home,** attachez-y aussi les câbles de ses deux capteurs, chacun à son repère : étape 21 de [son guide](../homing/README.fr.md#les-deux-axes) ;
    - revissez les fils du frein sur P3, dans un sens ou dans l'autre. **Sans le kit Alimentation,** tenez-les entre les deux moteurs avec un collier fin neuf, sans boucle du côté de la poulie DEC ;
    - **contrôlez le + de IN1 au multimètre, puis enfoncez la fiche.** Remettez son câble dans l'attache, sous la vis du Teensy, s'il y était. **Avec le kit Alimentation,** faites plutôt les étapes 42 et 43 de son [guide](../power/README.fr.md#refermer-le-haut) ;
    - s'il y a un adaptateur USB, branchez-le sur U13 et remettez sa vis d'angle. Son trou doit être en face de son entretoise. Sinon, l'adaptateur est à l'envers : retirez-le et retournez-le.
28. Fermez la plaque supérieure comme à l'étape 45 du [guide du kit Alimentation](../power/README.fr.md#refermer-le-haut), avec ou sans ce kit : elle dit où va le mou des fils, quel bord doit arriver le premier, et comment attacher les câbles des moteurs. **Avec le kit Platine mais sans le kit Alimentation,** repliez d'abord de nouveau le mou du câble de IN1 à plat derrière le moteur DEC, et collez-le avec du ruban polyimide. Les petites vis M3 des plaques latérales sont des **M3x5**. Une monture existante peut avoir des M3x6 à cet endroit : si leurs têtes ne sont pas à plat, raccourcissez-les de 1 mm ou mettez des M3x5. **Sans le kit Platine,** faites ensuite le [contrôle des câbles](../README.fr.md#controle-cables), puis remettez la plaque latérale A avec ses 3 vis M4x6 et sa petite vis M3x5. Vérifiez l'équerrage avant de serrer.
29. **Seulement avec le kit Platine :**
    - **avec le kit Alimentation, retenez d'abord le berceau avec du ruban adhésif,** comme à l'étape 24 du [guide du kit Platine](../saddle/README.fr.md#fermer-le-haut) : rien d'autre ne le retient maintenant ;
    - couchez la monture sur la plaque latérale B, la platine au-delà du bord de la table : elle doit tourner librement ;
    - [réglez la boucle du câble USB](../saddle/README.fr.md#boucle-usb) : 44 mm entre le collier du haut et la fin de la gaine, 45 mm au plus (avec la carte de liaison, prenez plutôt les longueurs de [sa page](../saddle/link-board.fr.md#sur-la-monture)). Serrez le collier du haut, puis celui du bas, et faites les contrôles de cette section : une boucle mal réglée touche la poulie DEC ;
    - faites le [contrôle des câbles](../README.fr.md#controle-cables) ;
    - remettez la plaque latérale A avec ses 3 vis M4x6 et sa petite vis M3x5. Vérifiez l'équerrage avant de serrer.
30. **Avec le kit Alimentation ou Platine,** recouchez la monture du côté de la platine, l'ouverture vers le haut. Si vous avez retenu le berceau avec du ruban, retirez ce ruban. Faites ces contrôles avant de fermer, alimentation toujours débranchée :
    - posez une bande de papier sur les fils et les connecteurs près de l'ouverture, et tenez la plaque inférieure à sa place. Le papier doit encore glisser. Sinon, repliez le fil qui appuie ;
    - **seulement avec le kit Alimentation,** vérifiez que les deux cales de 10 mm sont sur la table. Faites ensuite les contrôles au multimètre « Avant toute mise sous tension » de son [guide](../power/README.fr.md#controles). Ne les sautez pas.
31. Remettez la plaque inférieure (2 vis M4x6 et 2 vis M3x5). **Avec le kit Contrepoids,** suivez plutôt la fin de [Ouvrir la monture plus tard](../counterweight/README.fr.md#ouvrir) : vis M4x12 et M3x12, à travers les deux plaques. Ne montez la barre qu'après l'essai du frein de l'étape 34.
32. Mettez `HEMY_KIT_QUIET` à `2` (ou à `3` si les deux moteurs sont nouveaux) et flashez **avant** de mettre une charge sur la monture.
33. Réglez la date, l'heure et votre position, ou attendez le GPS, puis lancez le suivi : avant cela, rien ne bouge. **Vous devez entendre le frein AD se libérer.** Sinon, ne déplacez pas l'axe AD : débranchez l'alimentation et contrôlez ses deux fils sur P3. Vérifiez ensuite le sens de rotation. Si l'axe AD tourne dans le mauvais sens, changez `AXIS1_REVERSE` dans `Config.h`.
34. **Refaites l'[essai du frein](../../../../mount/assembly.fr.md#etape-18), sans télescope.** La courroie que vous venez de tendre porte aussi le frein AD : un essai réussi avant ce travail ne compte plus.
35. Faites ensuite l'[essai de décrochage](#essai-de-decrochage).

### Aller plus vite avec de nouveaux moteurs sur les deux axes

Il faut pour cela aussi un nouveau moteur DEC, que ce guide ne décrit pas encore.

Commencez à 1,25°/s. Le courant réel de ce moteur en mode silencieux est incertain : un calcul pessimiste donne jusqu'à 3,5 A crête, pour 2,4 A permis.

1. Après 10 pointages, lisez le courant de l'alimentation et touchez les moteurs.
2. Si le courant est stable et si les moteurs sont seulement tièdes, mettez `SLEW_RATE_BASE_DESIRED` à `1.5` dans la partie `HEMY upgrade kits` à la fin de `Config.h`, flashez et recommencez.
3. Faites de même avec `2.0`. Près de la limite de charge, restez à `1.5`.

<a name="amortissement"></a>

## C. Amortissement (option)

Une plaque peut se comporter comme un haut-parleur. Vérifiez-le avant d'acheter quoi que ce soit :

- pendant un pointage, pressez un peu de pâte à fixer sur l'extérieur d'une seule plaque à la fois, et écoutez ;
- posez la monture sur de la mousse. Si elle devient beaucoup plus silencieuse, c'est le trépied ou la table qui fait le bruit, pas la monture.

Si une plaque chante nettement, collez sur sa face intérieure une feuille de butyle recouverte d'aluminium, **de 2 mm d'épaisseur au plus**. Les hauteurs se mesurent depuis la face extérieure du châssis A.

| Ordre | Plaque | Morceau | Position |
|---|---|---|---|
| 1 | Plaque latérale B | 68 × 50 mm. **Avec le kit Alimentation : 56 × 50 mm** | de 20 à 70 mm de hauteur, de 2 à 70 mm de la plaque inférieure. **Avec le kit Alimentation : de 14 à 70 mm**, sinon le morceau touche le pied du berceau |
| 2 | Plaque inférieure, côté frein. **Jamais avec le kit Alimentation** | 44 × 64 mm | de 20 à 84 mm de hauteur, de 3 à 47 mm de la plaque latérale B |
| 3 | Plaque latérale A | 40 × 34 mm | de 20 à 54 mm de hauteur, de 3 à 43 mm du châssis B |

> [!CAUTION]
> **Sur chaque plaque, laissez nus les 35 mm les plus proches de la plaque supérieure.** À cet endroit, les cartes électroniques sont à moins de 1 mm de la plaque inférieure et de la plaque latérale A, et l'aluminium conduit l'électricité. Couvrez les bords coupés avec du ruban polyimide. Si le kit Alimentation est monté ou prévu, ne posez pas le morceau 2 : le berceau de la carte à fusibles se trouve là, à seulement 0,3 mm de la plaque.

Pour coller un morceau, suivez les [règles pour tous les kits](../README.fr.md#regles) : sans télescope, sans contrepoids, alimentation débranchée. **Retirez une plaque à la fois, jamais les deux plaques latérales ensemble.**

1. Retirez la plaque :
   - morceau 1 : plaque latérale B, tenue par 3 vis M4x6 et 1 petite vis M3. Il ne peut pas se coller avec cette plaque en place : il n'y a que 4,1 mm de libre derrière le frein ;
   - morceau 2 : plaque inférieure A06, tenue par 2 vis M4x6 et 2 vis M3x5. Avec le kit Contrepoids, faites plutôt les étapes 1 à 6 de [Ouvrir la monture plus tard](../counterweight/README.fr.md#ouvrir), et refermez comme le dit la fin de cette section ;
   - morceau 3 : plaque latérale A, tenue par 3 vis M4x6 et 1 petite vis M3.
2. Collez le morceau à la place donnée dans le tableau, et couvrez ses bords.
3. Remettez la plaque. Vérifiez l'équerrage avant de serrer. La petite vis M3 d'une plaque latérale est une M3x5. Une M3x6 peut rester si sa tête est bien à plat.

Ne mettez pas de caoutchouc sous les moteurs ni entre les plaques du châssis : la monture deviendrait moins rigide.

## Pièces

| Pièce | Quantité | Prix, décembre 2026 | Lien |
|---|---|---|---|
| Moteur pas à pas 17HM15-1684S (option) | 1, pour l'axe AD | 9,79 € pièce, hors livraison | [StepperOnline](https://www.omc-stepperonline.com/nema-17-bipolar-0-9deg-32ncm-45-32-oz-in-1-68a-42x42x39mm-4-wires-17hm15-1684s) |
| Embouts de câblage pour les fils de ce moteur (option) | 4 | – | n'importe quel magasin d'électronique |
| Feuille de butyle recouverte d'aluminium, 2 mm, 20 × 20 cm (option) | 1 | 3,99 £, hors livraison | [exemple](https://www.carinsulation.co.uk/products/sound-deadening-black-butyl-2mm-peacemat-for-car-or-camper-van-10-sheets) |
| Ruban polyimide (option) | quelques cm | – | n'importe quel magasin d'électronique |

## Revenir à la v2.0

Mettez `HEMY_KIT_QUIET` à `0` et flashez. Envoyez ensuite `:SX93,3#` et `:GX97#` : la réponse doit être `2.0#`. Ce réglage est prévu pour les moteurs v2.0. Un 17HM15-1684S ne recevrait alors qu'environ la moitié de son courant, et serait donc beaucoup plus faible : utilisez-le seulement sans télescope, ou remettez l'ancien moteur, avec les mêmes étapes et les mêmes essais.
