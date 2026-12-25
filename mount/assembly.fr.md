# Guide d'assemblage de la HEMY v2.0

Ce guide vous mène d'une boîte de pièces à une monture qui fonctionne. Il s'adresse à un bricoleur soigneux qui n'en a jamais construit. Suivez les étapes dans l'ordre : certaines pièces ne sont plus accessibles une fois les suivantes en place.

*English version: [Assembly guide](assembly.md)*

Les étapes ont été comparées au modèle CAO v2.0 et aux photos de l'auteur. Les mots **à confirmer** signalent les points que ni l'un ni les autres ne permettent de trancher. Si vous pouvez en trancher un, ou si une étape n'est pas claire, dites-le-nous dans les [Discussions](https://github.com/polvinc/HEMY/discussions).

La [liste des pièces](parts-list.md), le [guide de câblage](wiring.md) et le [guide du firmware](firmware/README.md) sont en anglais.

## Sommaire

- [Sécurité](#securite)
- [Outils et fournitures](#outils)
- [Vue d'ensemble des pièces](#pieces)
- [Avant de commencer](#avant-de-commencer)
  - [Les 28 vis du châssis](#vis-du-chassis)
- **Axe AD**
  - [Étape 1 : Monter les poulies 70 dents sur les deux réducteurs](#etape-1)
  - [Étape 2 : Monter le réducteur AD sur le châssis A](#etape-2)
  - [Étape 3 : Assembler le bloc frein](#etape-3)
  - [Étape 4 : Monter le moteur AD, le bloc frein et la courroie](#etape-4)
- **Axe DEC**
  - [Étape 5 : Contrôler le réducteur DEC](#etape-5)
  - [Étape 6 : Monter les cubes d'angle sur le châssis B](#etape-6)
  - [Étape 7 : Monter le réducteur DEC sur le châssis B](#etape-7)
  - [Étape 8 : Préparer le moteur DEC](#etape-8)
  - [Étape 9 : Monter le moteur DEC et tendre la courroie](#etape-9)
- **Châssis et platine**
  - [Étape 10 : Assembler les deux axes](#etape-10)
  - [Étape 11 : Monter la carte de la platine et passer ses câbles](#etape-11)
  - [Étape 12 : Visser la platine sur le réducteur DEC](#etape-12)
  - [Étape 13 : Monter les mâchoires](#etape-13)
  - [Étape 14 : Monter la plaque latérale B et mettre le châssis d'équerre](#etape-14)
- **Électronique et fermeture**
  - [Étape 15 : Monter l'électronique, la câbler et l'essayer](#etape-15)
  - [Étape 16 : Fermer le boîtier](#etape-16)
    - [Contrôler les câbles](#controle-cables)
  - [Étape 17 : Monter la bride de sortie et la plaque Vixen](#etape-17)
- **Avant la première nuit**
  - [Étape 18 : Essayer le frein sans télescope](#etape-18)
  - [Liste de contrôle finale](#controle-final)
  - [Avant chaque session : équilibrer le tube en DEC](#equilibrage)
  - [Et ensuite](#et-ensuite)

<a name="securite"></a>

## Sécurité

Un télescope qui tombe peut blesser quelqu'un. Lisez ces points avant de commencer.

> [!WARNING]
> - **L'axe DEC n'a pas de frein.** Moteur coupé, seul le frottement retient le tube. Équilibrez le tube avant chaque session.
> - **Le frein AD n'a pas été mesuré.** Le calcul donne au plus 26 N·m, soit à peu près ce que demande un télescope de 15 kg. Ne dépassez pas la charge indiquée à l'[étape 18](#etape-18) tant que votre propre monture n'a pas réussi l'essai.
> - **Alimentez la monture en 12 V.** Le maximum est de 19 V, ou 15 V avec un [kit Alimentation ou Platine](../archive/french-guides-2026-12/kits/README.fr.md). N'utilisez jamais de 24 V.
> - **La prise de la platine délivre la tension que vous fournissez à la monture.** Avec une alimentation de 19 V, une caméra 12 V branchée sur la platine reçoit 19 V.

- Coupez l'alimentation avant de toucher un fil, une courroie ou une vis.
- Ne branchez et ne débranchez jamais un moteur quand la carte est sous tension.
- Faites tous les premiers essais sans télescope.
- Ne chargez jamais la monture sans ses deux plaques latérales (A03 et A04), ni s'il manque une des [28 vis du châssis](#vis-du-chassis). Sans ces plaques, l'effort calculé sur les vis qui relient les deux châssis est environ 11 fois plus grand.

<a name="outils"></a>

## Outils et fournitures

| Outil | Usage |
|---|---|
| Clé Allen 1,5 mm à **bout sphérique** (T01) | Vis sans tête M3 dans l'arbre du réducteur ; vis M2 à tête cylindrique |
| Clé Allen 2 mm en L, **bras court de 16 mm au plus** | Vis M3 à tête bombée. Sous chaque moteur, seul un bras court passe |
| Clé Allen 2,5 mm | Vis M3 à tête cylindrique et vis M4 à tête bombée |
| Clé Allen 3 mm | Vis M5 à tête bombée |
| Tournevis dynamométrique couvrant 1,8 et 4 N·m, avec un embout six pans **long** de 2,5 mm et un de 3 mm | Les 21 vis de la platine et de la bride de sortie ; les quatre vis de la plaque Vixen |
| Tournevis dynamométrique de 0,3 à 1,0 N·m ou plus, avec un embout six pans de 2 mm et un de 2,5 mm. La partie fine de celui de 2,5 mm, 8 mm de diamètre au plus, doit dépasser du manche d'au moins 45 mm | Les [28 vis du châssis](#vis-du-chassis) |
| Clés plates de 4 mm, 5,5 mm et 8 mm | Écrous M2 et M3 ; écrous M5 et écrou de l'antenne |
| Bon tournevis cruciforme | Les trois vis très serrées du frein |
| Lime fine (une petite meuleuse convient aussi pour l'arbre du frein) | Les méplats de l'arbre du frein et des arbres des moteurs ; vis à raccourcir |
| Brucelles (pince fine) | Rondelles et écrous dans les endroits étroits |
| Pied à coulisse | Jeux et longueurs de vis |
| Cale d'épaisseur de 0,8 mm (ou huit feuilles de papier ordinaire) | Espace entre la courroie AD et les vis du frein |
| Multimètre | Contrôle de la polarité et des tensions |
| Pèse-bagages (10 kg ou plus) et barre rigide | Essai du frein |
| Perceuse avec forets de 2,2 ; 3,2 ; 4,3 et 5,3 mm | Trous de vis trop justes |
| Fer à souder, petit tournevis plat, pince à dénuder, petit pistolet à air chaud | Câbles et cartes, voir le [guide de câblage](wiring.md) |

Il vous faut aussi du papier, de petites boîtes pour les vis, un feutre peinture pour repérer les vis serrées et du frein-filet moyen (démontable). Pour les câbles : au moins quatre colliers plastiques fins de 2,5 x 100 mm et quelques-uns de rechange, 15 mm de gaine thermorétractable de 4 mm de diamètre, du ruban polyimide et une petite embase adhésive pour collier (12 x 12 mm au plus). Prenez une seconde embase si vous ne montez pas la carte de la platine. Pour le contrôle des câbles : un bâtonnet de bois plat, une lampe et un petit miroir. Mettez du frein-filet sur les vis sans tête des poulies, sur le moyeu du frein, sur les vis M3x30 de la platine et de la bride de sortie et sur les vis M5x12 de la plaque Vixen. N'en mettez pas sur les pièces imprimées en 3D.

<a name="pieces"></a>

## Vue d'ensemble des pièces

<img src="pictures/2025-HEMY_disassembled-01.jpg" width="720" alt="Toutes les pièces d'une monture HEMY v2, rangées par sous-ensemble">

[Ouvrir la photo en taille réelle](pictures/2025-HEMY_disassembled-01.jpg)

Chaque pièce porte une référence, utilisée dans la [liste des pièces](parts-list.md), sur les plans et dans ce guide :

| Référence | Signification |
|---|---|
| A01 à A13 | Pièces en aluminium usinées par CNC |
| B01 à B03 | Pièces imprimées en 3D |
| C01 à C23 | Pièces mécaniques du commerce, moteurs, frein, antennes |
| PCB01 à PCB09 | Cartes électroniques |
| S01 à S25 | Vis, écrous et rondelles |
| E01 à E11 | Petits composants à souder sur les cartes, et la pile |

Gardez ces deux documents ouverts pendant le montage :

- La [vue éclatée](../archive/v2.0-drawing-2025/HEMY2-MainDrawing_03.jpeg) avec les pièces numérotées, aussi en [PDF](../archive/v2.0-drawing-2025/HEMY2-MainDrawing.pdf).
- Le [modèle 3D Onshape](https://cad.onshape.com/documents/5bb7abe94ccc1dfccd880b05/w/c4dcfbc560d188dfaca97350/e/5198383ed1b9d7f502f35102?renderMode=0&uiState=6808b73883ed3655f234ab55), que vous pouvez tourner et démonter à l'écran.

<a name="avant-de-commencer"></a>

## Avant de commencer

1. Comptez les pièces de chaque étape d'après son tableau.
2. Essayez chaque vis dans son trou avant d'assembler quoi que ce soit. La plupart des trous lisses sont dessinés exactement au diamètre de la vis : certains peuvent être trop justes. Agrandissez un trou trop juste à 2,2 mm (M2), 3,2 mm (M3), 4,3 mm (M4) ou 5,3 mm (M5). Ne forcez pas la vis, et ne percez jamais un trou taraudé.
3. N'utilisez pas de vis plus longues que celles indiquées. Dans chaque cube d'angle, des vis entrent par deux ou trois côtés, et leurs bouts se touchent presque dans la CAO. Si une vis devient dure avant que sa tête touche le métal, ne forcez pas : retirez-la, raccourcissez-la de 0,5 mm et réessayez.
4. Vérifiez l'arbre du frein (C08). La liste des pièces et la CAO donnent 5 x 40 mm. Une ancienne version de ce guide indiquait 45 mm. Voir le contrôle à la fin de l'[étape 3](#etape-3).

Ce guide donne un couple de serrage pour les vis du châssis (tableau ci-dessous) et pour celles de la platine, de la bride et de la plaque Vixen (étapes 12 et 17). Ces couples sont calculés, pas essayés. Ailleurs, serrez à la main avec le petit bras de la clé, régulièrement et en croix.

<a name="vis-du-chassis"></a>

### Les 28 vis du châssis

Ces vis tiennent ensemble les deux châssis et les quatre plaques, par dix cubes d'angle. Elles se vissent toutes par l'extérieur. Si elles sont mal serrées, les assemblages peuvent glisser, et l'alignement polaire est à refaire.

| Vis | Où | Montées à l'étape | Couple |
|---|---|---|---|
| 2 M4x10, chacune avec une rondelle de 0,8 mm | sous le châssis A, du côté de la plaque inférieure | 2 | 1,0 N·m |
| 4 M4x10, chacune avec une rondelle de 0,8 mm | sous le châssis A, du côté de la platine | 10 et 14 | 1,0 N·m |
| 6 M4x10, sans rondelle | à l'extérieur du châssis B : quatre le long du châssis A, deux près de la plaque supérieure | 6 | 1,0 N·m |
| 6 M4x6 | plaques latérales, trois par plaque | 14 et 16 | 1,0 N·m |
| 2 M3x5 | plaques latérales, une par plaque : c'est la plus petite | 16 | 0,5 N·m |
| 2 M4x6 | plaque supérieure, du côté de la platine | 16 | **0,7 N·m** |
| 2 M3x5 | plaque supérieure, du côté de la plaque inférieure | 15.1 | **0,3 N·m au plus** |
| 2 M4x6 | plaque inférieure, du côté du châssis A | 16 | 1,0 N·m |
| 2 M3x5 | plaque inférieure, du côté de la plaque supérieure | 16 | 0,5 N·m |

Ne dépassez jamais ces couples. Les vis de la plaque supérieure se serrent moins, car elles n'ont que 3 mm (M4) et 2 mm (M3) de filetage dans leur cube. Partout, une M4 qui n'a que 3 mm de filetage dans son cube se serre à 0,7 N·m au plus. Avec le [kit Contrepoids](../archive/french-guides-2026-12/kits/counterweight/README.fr.md), deux M4x12 (1,0 N·m) et deux M3x12 (0,5 N·m) remplacent les quatre vis de la plaque inférieure.

- **Sur une monture déjà construite, regardez d'abord la longueur des vis.** Certaines montures ont des M4x8 à la place de ces vis, ou n'ont pas les rondelles. Sans télescope, sortez une vis, mesurez-la et remettez-la avant de passer à la suivante : jamais deux vis du même cube en même temps.
  - Châssis B : une M4x8 n'a que 2 mm de filetage dans son cube. **Ne la serrez pas à 1,0 N·m : le filetage s'arracherait probablement** (calculé). Remplacez-la par une M4x10 avant de remonter un télescope.
  - Châssis A : remplacez une M4x8 par une M4x10 avec sa rondelle de 0,8 mm. Ajoutez la rondelle si elle manque.
  - Plaques : une M4x8 est trop longue, son bout peut toucher les autres vis du cube. Mettez une M4x6.
- **Contrôler une vis :** réglez le tournevis dynamométrique à la valeur du tableau et tournez dans le sens du serrage. La vis ne doit pas bouger. Si elle tourne, l'assemblage a peut-être bougé : serrez-la à son couple et contrôlez les autres vis du même cube. Si elle tourne sans se serrer, arrêtez : le filetage du cube est abîmé, remplacez le cube. Ne desserrez jamais toutes les vis d'un cube en même temps.
- **Sans tournevis dynamométrique :** mettez le bras court d'une clé Allen ordinaire dans la vis et poussez au bout du bras long. Avec une clé de 2,5 mm (bras long de 56 mm), poussez avec 1,8 kg pour 1,0 N·m et 1,3 kg pour 0,7 N·m. Avec une clé de 2 mm (bras long de 50 mm), 1 kg pour 0,5 N·m et 0,6 kg pour 0,3 N·m. Ces forces sont calculées. Appuyez d'abord du doigt sur une balance de cuisine pour les sentir. Dans l'autre sens, le bras long dans la vis, vous sentez seulement si une vis est desserrée.
- **Quand contrôler les 28 vis :** à la fin de l'étape 16, après la première nuit, puis une fois par an. Coupez le courant, et retirez d'abord le télescope, puis le contrepoids s'il y en a un. Sur le trépied, vous atteignez 22 vis. Pour les six du châssis B, tournez l'axe DEC comme au point 9 de l'étape 16. Contrôlez les six vis sous le châssis A quand la monture quitte le trépied. Avec la nouvelle platine ou la nouvelle bride, d'autres pièces cachent ces vis : voir le [guide du kit Contrepoids](../archive/french-guides-2026-12/kits/counterweight/README.fr.md#vis-chassis-b).

---

## Axe AD

<a name="etape-1"></a>

### Étape 1 : Monter les poulies 70 dents sur les deux réducteurs

Faites-le dès maintenant pour les **deux** réducteurs. L'un sert à l'axe AD, l'autre à l'axe DEC.

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP01-01.jpg" width="320" alt="Réducteur harmonique et sa poulie de 70 dents">
  <img src="pictures/2025-HEMY2-ASM-STEP01-02.jpg" width="320" alt="Vis sans tête visibles à l'intérieur de l'arbre creux du réducteur">
</p>

| Réf. | Pièce | Qté |
|---|---|---|
| C06 | Réducteur harmonique ZXK17-100 | 2 |
| A12 | Poulie principale, 70 dents | 2 |
| S07 | Vis sans tête M3x3 à bout conique | 6 (3 par réducteur) |

Outil : clé Allen de 1,5 mm à bout sphérique.

1. Retirez les trois vis sans tête d'origine de l'arbre creux du réducteur. Elles sont trop longues.
2. Mettez les trois vis M3x3 (S07) par l'**intérieur** de l'arbre, la pointe vers l'extérieur. Ne les laissez pas encore dépasser.
3. Regardez la poulie (A12). Un côté a un alésage large, l'autre un rebord plus étroit. Tournez le **côté large vers le réducteur**.
4. Enfoncez la poulie sur l'arbre jusqu'à ce que le rebord s'appuie sur le bout de l'arbre.
5. Serrez les trois vis sans tête peu à peu, l'une après l'autre. Elles poussent vers l'extérieur et bloquent la poulie par l'intérieur.
6. Tournez la poulie à la main. Elle doit tourner rond et ne pas frotter sur le couvercle du réducteur.
7. Recommencez avec le second réducteur.

<a name="etape-2"></a>

### Étape 2 : Monter le réducteur AD sur le châssis A

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP02-01.jpg" width="320" alt="Réducteur sur le châssis A vu côté poulie, deux vis du réducteur entourées en bleu">
  <img src="pictures/2025-HEMY2-ASM-STEP02-02.jpg" width="320" alt="Châssis A vu côté sortie">
</p>

| Réf. | Pièce | Qté |
|---|---|---|
| A01 | Châssis principal A | 1 |
| C06 + A12 | Réducteur avec sa poulie, de l'étape 1 | 1 |
| C10 | Cube d'angle 12x12x12, M4 | 2 |
| S18 | Vis à tête bombée M4x10 | 2 |
| S24 | Rondelle M4 de 0,8 mm | 2 |
| S14 | Vis à tête bombée M3x30 | 7 |
| S02 | Rondelle M3 | 7 |
| S10 | Écrou bas M3 | 7 |

1. Vissez les deux cubes d'angle (C10) sur le bord lisse du châssis A, à l'opposé du bord à encoches. Mettez une vis M4x10 par cube, depuis l'extérieur, avec une **rondelle M4 de 0,8 mm** (S24) sous sa tête. Serrez à **1,0 N·m**. Sans cette rondelle, le bout de la vis touche les vis qui entrent dans le même cube aux étapes 14 et 16. Si une vis des étapes 14 ou 16 devient dure dans l'un de ces deux cubes avant que sa tête touche, retirez cette M4x10 et raccourcissez-la de 0,5 mm. La CAO montre des vis M4x8 (S20) sur le châssis A, mais elles n'ont que 3 mm de prise. Les vis M4x10 avec la rondelle en ont environ 4 mm.
2. Placez le réducteur dans le châssis, la poulie du même côté que les cubes.
3. Tournez le réducteur jusqu'à ce que ses quatre grosses vis noyées soient placées comme sur la photo de gauche. Elles sont à 90° l'une de l'autre : quatre positions sont donc équivalentes. Si le réducteur est décalé de 30°, le moteur ne se montera pas plus tard.
4. Centrez le réducteur. Le jeu autour de lui n'est que d'environ 0,25 mm. Glissez la même bande de papier pliée sur quatre côtés pour le répartir.
5. Mettez sept vis M3x30, **têtes à l'extérieur du châssis**. Mettez une rondelle puis un écrou côté poulie.
6. Laissez vides trois trous voisins du châssis. Avec le bord à encoches en haut, comme sur la photo de gauche, ce sont le trou du bas au centre et les deux suivants à sa droite, en remontant. Le trou situé au milieu du côté droit reçoit bien une vis. Les trois trous vides servent à l'étape 4.
7. Serrez les sept écrous en croix, puis retirez le papier.
8. Seulement maintenant, retirez les deux vis du réducteur entourées en bleu. Le support du moteur AD se vissera là à l'étape 4.

> [!IMPORTANT]
> Les vis noyées tiennent le réducteur lui-même assemblé. Ne les retirez jamais avant que le réducteur soit vissé au châssis, et ne retirez jamais que les deux vis entourées.

<a name="etape-3"></a>

### Étape 3 : Assembler le bloc frein

Le frein se ferme quand le courant est coupé et bloque l'axe AD par la courroie. Ce bloc comprend deux supports, trois entretoises, l'arbre et sa poulie, avec le frein par-dessus.

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP03-03.jpg" width="240" alt="Arbre du frein assemblé sans sa courroie : deux supports verts, entretoises en laiton, poulie et moyeu carré">
  <img src="pictures/2025-HEMY2-ASM-STEP03-06.jpg" width="300" alt="Bloc frein terminé, avec la courroie en place">
  <img src="pictures/2025-HEMY2-ASM-STEP03-01.jpg" width="300" alt="Frein fixé à son support, vis et écrous M2 côté poulie">
</p>

| Réf. | Pièce | Qté |
|---|---|---|
| C15 | Frein SWB-003 | 1 |
| A07 | Support de frein | 2 |
| C08 | Arbre de 5 mm de diamètre, avec un méplat | 1 |
| C05 | Roulement 625ZZ | 2 |
| S03 | Rondelle M5 | 2 |
| C01 | Poulie GT2, 16 dents, alésage 5 mm | 1 |
| C04 | Courroie GT2, 200 mm | 1 |
| C12 | Entretoise M3x19 mm, femelle-femelle | 3 |
| S05 | Vis à tête cylindrique M3x10 | 6 |
| S04 | Vis à tête cylindrique M2x10 | 3 |
| S01 | Rondelle M2 | 3 |
| S09 | Écrou bas M2 | 3 |

#### 3.1 Préparer le frein

Le frein est livré avec des vis M2 trop courtes pour traverser le support. Elles sont prises entre deux plaques : il faut donc ouvrir le frein.

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP03-04.jpg" width="280" alt="Vis de fixation M2 d'origine, prise entre les plaques du frein, entourée en bleu">
  <img src="pictures/2025-HEMY2-ASM-STEP03-05.jpg" width="280" alt="Les trois vis cruciformes qui ferment le frein, entourées en bleu">
</p>

1. Retirez les trois vis cruciformes entourées sur la photo de droite. Elles sont très serrées : prenez un tournevis bien adapté.
2. Soulevez la plaque doucement en gardant le frein à plat. Il y a des ressorts à l'intérieur, et ils doivent rester dans leurs logements.
3. Remplacez les trois vis M2 prisonnières (photo de gauche) par les vis M2x10 (S04).
4. Remettez la plaque et resserrez les trois vis cruciformes.
5. Enfilez une gaine thermorétractable sur les deux fils du frein **ensemble**, depuis leurs bouts libres, jusqu'à la sortie du frein : 15 mm de long, 4 mm de diamètre intérieur avant chauffage. Les fils sortent juste à côté de la fente où tourne le disque du frein : la gaine les protège. Si les bouts des fils ont des embouts qui ne passent pas, retirez-les et mettez-en des neufs ensuite.
6. Couvrez le frein avec du carton et du papier d'aluminium. Chauffez peu, l'air chaud tourné à l'opposé du frein, et arrêtez dès que la gaine serre les fils. Le frein doit rester à peine tiède. Rien ne doit entrer dans la fente du disque.
7. Pliez les fils à l'opposé de cette fente.

**Sur une monture déjà assemblée, pas d'air chaud à l'intérieur :** il peut abîmer les pièces imprimées, les rubans et les fils. Quand les fils du frein sont débranchés, enfilez dessus une gaine de même longueur, de 3 à 3,5 mm de diamètre intérieur, sans la chauffer. Poussez-la jusqu'au frein, et tenez son autre bout avec un tour de ruban polyimide.

#### 3.2 Préparer l'arbre

Le moyeu carré relie l'arbre au frein. Il y a deux façons de le monter :

| Choix | Que faire | Remarques |
|---|---|---|
| **Moyeu d'origine**, tenu par sa vis de pression (conseillé, comme sur les photos) | Approfondissez le méplat de 0,5 mm par meulage, sur toute la longueur de l'arbre. Le moyeu demande 4,0 mm entre le méplat et le côté opposé. L'arbre est vendu avec 4,5 mm. | La vis de pression empêche le moyeu de glisser. |
| **Accouplement A13** | Utilisez l'arbre tel que livré. | A13 n'a pas de vis de pression et peut glisser jusqu'à ce que le frein ne tienne plus. Mettez une entretoise de 2,5 mm (jamais plus de 3 mm) entre le roulement et A13, et du frein-filet. Cette entretoise n'est pas dans la liste des pièces. |

Meulez peu à la fois et essayez souvent le moyeu. Enlevez les bavures et essuyez l'arbre.

#### 3.3 Assembler l'arbre et les supports

1. Vissez les trois entretoises (C12) sur un support (A07) avec trois vis M3x10. Le logement rond du roulement doit être du côté des entretoises.
2. Enfilez les pièces sur l'arbre dans cet ordre, en partant de ce support :

   | Ordre | Pièce |
   |---|---|
   | 1 | Support de frein (A07) |
   | 2 | Roulement (C05), dans son logement |
   | 3 | Rondelle M5 (S03) |
   | 4 | Poulie 16 dents (C01), **avec la courroie (C04) autour** |
   | 5 | Rondelle M5 (S03) |
   | 6 | Roulement (C05), dans son logement |
   | 7 | Second support de frein (A07) |

3. Vérifiez le sens de la poulie : ses dents sont du côté du support qui se posera sur le réducteur (le support inférieur), et ses vis sans tête du côté du frein.
4. Vissez le second support sur les entretoises avec les trois autres vis M3x10.
5. Faites glisser l'arbre jusqu'à ce que son bout soit juste en retrait dans le support inférieur. Il ne doit pas dépasser en dessous, sinon il touchera le réducteur.
6. Serrez les vis sans tête de la poulie, dont une sur le méplat de l'arbre. Mettez du frein-filet.
7. Tournez l'arbre. Il doit tourner librement, presque sans jeu axial.

> [!NOTE]
> La courroie est une boucle fermée. Si vous l'oubliez maintenant, vous devrez rouvrir le bloc.

#### 3.4 Monter le moyeu et le frein

1. Enfilez le moyeu sur le bout long de l'arbre, aussi près que possible du support sans le toucher (1 mm au plus).
2. Serrez la vis de pression du moyeu sur le méplat, avec du frein-filet.
3. Placez le frein sur l'arbre et engagez le trou carré de son disque sur le moyeu.
4. Tournez le frein pour que ses deux fils sortent à côté du coin du support qui n'a **pas d'entretoise**. Sur la monture, ils sortent alors **du côté du châssis B**. Une seule des trois positions convient. Les photos en montrent une autre : ne copiez pas ce point. Sur une monture existante, cela ne compte que si vous ajoutez le kit Alimentation : sa carte de fusibles prend la place où les fils sortent sur les photos.
5. Passez les trois vis M2x10 dans le support. Mettez sur chacune une rondelle M2 et un écrou M2, côté poulie.
6. Vérifiez que le moyeu est bien engagé dans le disque, puis tournez la poulie à la main. Vous devez sentir une résistance nette, car le frein est fermé sans courant.
7. Regardez l'arrière du frein. L'arbre ne doit **pas dépasser** : dans la CAO, il s'arrête juste en retrait. Le moteur DEC passe à seulement 0,5 mm environ derrière le frein (calculé avec la courroie de 166 mm). Sur la photo du bloc terminé, l'arbre dépasse d'environ 2 mm : ne copiez pas ce point. Raccourcissez l'arbre si nécessaire.

<a name="etape-4"></a>

### Étape 4 : Monter le moteur AD, le bloc frein et la courroie

C'est l'étape la plus délicate. Prenez votre temps.

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP04-01.jpg" width="280" alt="Toutes les pièces de l'étape 4">
  <img src="pictures/2025-HEMY2-ASM-STEP04-05.jpg" width="280" alt="Moteur, poulie, entretoises et support moteur avant l'assemblage">
  <img src="pictures/2025-HEMY2-ASM-STEP04-06.jpg" width="280" alt="Support moteur vissé sur le moteur">
</p>
<p>
  <img src="pictures/2025-HEMY2-ASM-STEP04-02.jpg" width="280" alt="Moteur et frein posés sur le réducteur, vus de dessus">
  <img src="pictures/2025-HEMY2-ASM-STEP04-03.jpg" width="280" alt="Fixation du support moteur sur le réducteur">
  <img src="pictures/2025-HEMY2-ASM-STEP04-04.jpg" width="280" alt="Courroie autour des poulies du réducteur, du moteur et du frein">
</p>
<p>
  <img src="pictures/2025-HEMY2-ASM-STEP04-07.jpg" width="240" alt="Vue de côté du bloc frein monté près du réducteur">
</p>

Trois différences avec les photos. La première montre le bloc frein encore ouvert, alors que le vôtre est déjà fermé avec la courroie à l'intérieur. Elles montrent aussi des vis M3x16 à tête cylindrique. Prenez plutôt des têtes bombées : l'une de ces vis est sous le moteur, où seule une clé de 2 mm à bras court passe. Enfin, elles montrent les rondelles des deux vis du frein (M3x35) sous les écrous : mettez-les sous les têtes, comme au point 10.

| Réf. | Pièce | Qté |
|---|---|---|
| C07 | Moteur NEMA 17 (17HM15-0904S) | 1 |
| C02 | Poulie GT2, 20 dents, alésage 5 mm | 1 |
| C11 | Entretoise M3x21 mm, mâle-femelle | 3 |
| A08 | Support moteur | 1 |
| S12 | Vis à tête bombée M3x12 | 3 |
| S13 | Vis à tête bombée M3x16 | 2 |
| S15 | Vis à tête bombée M3x35 | 3 |
| S02 | Rondelle M3 | 5 (2 sous les têtes des M3x35 du frein, 1 sous l'écrou de la troisième M3x35, 2 sous les têtes des M3x16) |
| S10 | Écrou bas M3 | 3 |
| | Bloc frein avec sa courroie, de l'étape 3 | 1 |

**Préparer le moteur**

1. Enfilez la poulie 20 dents sur l'arbre du moteur, ses vis sans tête côté moteur et ses dents au bout de l'arbre. Laissez environ 2,5 mm entre la face du moteur et la poulie. Retirez une vis sans tête, tournez son trou vers le méplat de l'arbre et regardez dedans : le méplat doit remplir le trou. Sinon, retirez la poulie et allongez le méplat à la lime fine, jusqu'à 4,5 mm de la face du moteur et pas plus profond qu'il ne l'est déjà. Gardez l'arbre vers le bas et le roulement protégé, pour qu'aucune limaille n'entre. Remettez ensuite la vis sans tête et serrez légèrement les vis sans tête pour l'instant.
2. Présentez le support moteur (A08) au-dessus du moteur pour voir quel coin du moteur reste libre. C'est celui du côté de la grande découpe courbe. Le câble du moteur doit sortir du côté du trou rond et de la lumière courte, comme sur la photo du support vissé sur le moteur. Sur la monture, le câble du moteur AD sort alors **du côté du moteur DEC**, et jamais vers la plaque inférieure.
3. Vissez les trois entretoises (C11) dans les trois autres coins. Leur filetage mâle doit mesurer environ 4 mm. Si une entretoise s'arrête avant de toucher le moteur, le filetage est trop long : raccourcissez-le, ne forcez pas.
4. Passez la courroie du bloc frein sur la poulie du moteur. Les deux brins de la courroie doivent sortir par le coin libre. À partir de maintenant, le moteur et le bloc frein sont liés : manipulez-les ensemble.
5. Vissez le support moteur sur les entretoises avec trois vis M3x12. Les têtes doivent rentrer entièrement dans leurs logements, car ce côté s'appuie sur le réducteur.

**Monter le moteur et le bloc frein**

6. Repérez les trois points de fixation du support moteur : un trou rond, une lumière courte juste à côté, et une lumière longue à l'autre bout.
7. Posez le moteur sur le réducteur. Passez en même temps la courroie sur la poulie 70 dents.
8. Mettez une vis M3x16 avec une rondelle dans le **trou rond**, jusque dans le trou du réducteur entouré en bas sur la photo de gauche de l'étape 2. Serrez juste assez pour que le moteur puisse pivoter autour.
9. Posez le bloc frein sur le réducteur, au-dessus des deux trous libres situés à droite du trou du bas au centre, sur la même photo.
10. Depuis l'extérieur du châssis, passez deux vis M3x35 à travers le châssis, le réducteur et le support de frein inférieur. Pour ces deux vis, mettez la rondelle **sous la tête, à l'extérieur du châssis**, et l'écrou directement sur le support, à l'intérieur du bloc frein : la courroie passe juste au-dessus de leurs bouts. Serrez-les. Le frein ne bouge plus ensuite.
11. Passez la troisième vis M3x35 à travers le châssis, le réducteur (trou du bas au centre) et la **lumière courte** du support moteur. Mettez une rondelle et un écrou. Ne les serrez pas.
12. Mettez la seconde vis M3x16 avec une rondelle dans la **lumière longue**, jusque dans l'autre trou entouré. Ne la serrez pas.

**Placer et tendre la courroie**

13. Vérifiez que la courroie passe autour des trois poulies : 70 dents, moteur et frein. Toutes les trois sont à l'intérieur de la boucle, comme sur la photo avec la courroie.
14. Vérifiez que la courroie est à la même hauteur sur les trois poulies. Si nécessaire, déplacez la poulie du moteur, puis serrez ses vis sans tête, dont une sur le méplat de l'arbre. Mettez du frein-filet.
15. Faites pivoter le moteur vers l'extérieur pour tendre la courroie. Serrez les deux fixations des lumières, puis la vis de pivot.
16. Contrôlez la tension comme indiqué ci-dessous.
17. Une fois la courroie tendue, tournez la poulie 70 dents à la main sur un tour complet. Il doit rester au moins **0,8 mm** entre le bord de la courroie et le bout des deux vis M3x35 du frein. Utilisez une cale d'épaisseur, ou huit feuilles de papier ordinaire (environ 0,1 mm chacune). S'il y a moins, raccourcissez ces deux vis de 0,5 mm au plus, l'une après l'autre. Cette courroie porte aussi le frein : sur une monture existante, faites ce contrôle la prochaine fois que le boîtier est ouvert.

**Quelle tension donner à la courroie ?** Aucune valeur n'a encore été mesurée sur HEMY : le chiffre en newtons est à confirmer. En attendant, faites ces contrôles :

- Les brins droits de la courroie ne pendent pas.
- Bloquez la poulie du moteur et essayez de tourner la poulie 70 dents à la main. La courroie ne doit pas sauter de dent.
- La courroie n'est pas plus tendue que cela. Trop de tension charge le roulement du moteur et fait siffler la courroie.

L'axe AD est maintenant complet. Le plus dur est fait !

---

## Axe DEC

<a name="etape-5"></a>

### Étape 5 : Contrôler le réducteur DEC

Aucune pièce nouvelle ici. Prenez le second réducteur de l'étape 1 et vérifiez que sa poulie 70 dents est bien en butée et que ses trois vis sans tête sont serrées.

C'est le bon moment pour vérifier le rapport de vos réducteurs. C'est facile maintenant, car rien d'autre n'est relié à la poulie :

1. Faites un repère sur la poulie, un sur la couronne de sortie et un sur le corps.
2. Tournez la poulie à la main et comptez ses tours jusqu'à ce que la sortie ait fait exactement un tour.
3. Le firmware attend **100** tours. Si vous en comptez **101**, notez-le : il faut changer deux valeurs de `Config.h` avant d'utiliser la monture. Elles sont données au point 2 des [notes techniques](../engineering/notes.fr.md).

<a name="etape-6"></a>

### Étape 6 : Monter les cubes d'angle sur le châssis B

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP06-01.jpg" width="320" alt="Extérieur du châssis B avec six vis M4">
  <img src="pictures/2025-HEMY2-ASM-STEP06-02.jpg" width="320" alt="Intérieur du châssis B avec six cubes d'angle">
</p>

| Réf. | Pièce | Qté |
|---|---|---|
| A02 | Châssis principal B | 1 |
| C10 | Cube d'angle 12x12x12, M4 | 6 |
| S18 | Vis à tête bombée M4x10 | 6 |

1. Placez quatre cubes le long d'un bord et deux dans les coins opposés, sur la face intérieure.
2. Fixez chaque cube avec une vis M4x10, depuis l'extérieur.
3. Alignez les cubes avec les bords du châssis, puis serrez à **1,0 N·m**. Ensuite, la platine cachera ces six vis.

<a name="etape-7"></a>

### Étape 7 : Monter le réducteur DEC sur le châssis B

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP07-01.jpg" width="320" alt="Réducteur posé dans le châssis B avant le vissage">
  <img src="pictures/2025-HEMY2-ASM-STEP07-02-blue.jpg" width="320" alt="Réducteur fixé par neuf vis, deux vis du réducteur entourées en bleu">
</p>

| Réf. | Pièce | Qté |
|---|---|---|
| | Châssis B avec ses cubes, de l'étape 6 | 1 |
| C06 + A12 | Second réducteur avec sa poulie | 1 |
| S14 | Vis à tête bombée M3x30 | 9 |
| S02 | Rondelle M3 | 9 |
| S10 | Écrou bas M3 | 9 |

1. Placez le réducteur dans le châssis, la poulie du même côté que les cubes.
2. Tournez-le jusqu'à ce que ses quatre vis noyées soient placées comme sur la photo de droite, les quatre cubes en haut.
3. Centrez-le avec quatre bandes de papier pliées, comme à l'étape 2.
4. Mettez neuf vis M3x30 depuis l'extérieur. Mettez une rondelle et un écrou sur chacune, côté poulie.
5. Laissez un trou du châssis vide : avec les quatre cubes en haut, c'est celui du bas au centre. Il sert à l'étape 9.
6. Serrez les neuf écrous en croix, puis retirez le papier.
7. Seulement maintenant, retirez les deux vis du réducteur entourées en bleu.

<a name="etape-8"></a>

### Étape 8 : Préparer le moteur DEC

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP08-01.jpg" width="320" alt="Moteur, poulie, courroie, entretoises et support moteur">
  <img src="pictures/2025-HEMY2-ASM-STEP08-02.jpg" width="320" alt="Support moteur vissé sur le moteur, avec la courroie autour de la poulie">
</p>

| Réf. | Pièce | Qté |
|---|---|---|
| C07 | Moteur NEMA 17 (17HM15-0904S) | 1 |
| C02 | Poulie GT2, 20 dents, alésage 5 mm | 1 |
| C11 | Entretoise M3x21 mm, mâle-femelle | 3 |
| A08 | Support moteur | 1 |
| S12 | Vis à tête bombée M3x12 | 3 |
| C03 | Courroie GT2, 166 mm | 1 |

1. Montez la poulie 20 dents et les trois entretoises exactement comme pour le moteur AD (étape 4, points 1 à 3). Contrôlez aussi le méplat de l'arbre. Le câble sort du même côté du support : sur la monture, il part alors **du côté du moteur AD**, et jamais vers la plaque inférieure.
2. Passez la courroie de 166 mm sur la poulie du moteur. Les deux brins de la courroie doivent sortir par le coin libre du moteur.
3. Vissez le support moteur sur les entretoises avec trois vis M3x12. Les têtes doivent rentrer entièrement dans leurs logements.

<a name="etape-9"></a>

### Étape 9 : Monter le moteur DEC et tendre la courroie

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP09-01.jpg" width="280" alt="Courroie autour de la poulie 70 dents de l'axe DEC">
  <img src="pictures/2025-HEMY2-ASM-STEP09-02.jpg" width="280" alt="Moteur DEC monté sur le réducteur, vu de dessus">
  <img src="pictures/2025-HEMY2-ASM-STEP09-03.jpg" width="340" alt="Les trois points de fixation du support moteur DEC">
</p>

| Réf. | Pièce | Qté |
|---|---|---|
| | Moteur DEC avec son support, de l'étape 8 | 1 |
| S13 | Vis à tête bombée M3x16 | 2 |
| S15 | Vis à tête bombée M3x35 | 1 |
| S02 | Rondelle M3 | 3 (1 sous l'écrou, 2 sous les têtes des M3x16) |
| S10 | Écrou bas M3 | 1 |

1. Posez le moteur sur le réducteur et passez la courroie sur la poulie 70 dents.
2. Mettez une vis M3x16 avec une rondelle dans le trou rond, jusque dans le trou du réducteur entouré en bas sur la photo de droite de l'étape 7. Ne la serrez pas trop : le moteur doit pouvoir pivoter.
3. Passez la vis M3x35 depuis l'extérieur, à travers le châssis, le réducteur et la lumière courte. Mettez une rondelle et un écrou. Ne les serrez pas.
4. Mettez la seconde vis M3x16 avec une rondelle dans la lumière longue, jusque dans l'autre trou entouré.
5. Alignez les poulies, puis serrez les vis sans tête de la poulie du moteur avec du frein-filet.
6. Faites pivoter le moteur vers l'extérieur pour tendre la courroie, puis serrez les trois fixations. Avec une courroie de 166 mm, le moteur est environ 1,3 mm plus près de la poulie 70 dents que dans le modèle 3D. C'est normal, mais cela rapproche aussi le moteur du frein. Vous contrôlerez cet espace à l'étape 10.
7. Contrôlez la tension comme à l'étape 4.
8. Tournez la poulie 70 dents à la main sur plusieurs tours. La courroie doit rester centrée sur les deux poulies.

L'axe DEC est maintenant complet.

---

## Châssis et platine

<a name="etape-10"></a>

### Étape 10 : Assembler les deux axes

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP10-01.jpg" width="280" alt="Sous-ensembles AD et DEC côte à côte avant l'assemblage">
  <img src="pictures/2025-HEMY2-ASM-STEP10-02.jpg" width="280" alt="Cubes du châssis B posés sur le bord à encoches du châssis A">
  <img src="pictures/2025-HEMY2-ASM-STEP10-03.jpg" width="280" alt="Châssis A vissé sur les quatre cubes">
</p>

| Réf. | Pièce | Qté |
|---|---|---|
| | Ensemble AD, de l'étape 4 | 1 |
| | Ensemble DEC, de l'étape 9 | 1 |
| S18 | Vis à tête bombée M4x10 | 4 |
| S24 | Rondelle M4 de 0,8 mm | 4 |

1. Dressez le châssis B à 90° du châssis A, ses quatre cubes sur le bord à encoches du châssis A. Les deux moteurs sont à l'intérieur de l'angle, et le moteur DEC passe au-dessus du frein.
2. Assurez-vous qu'aucun fil n'est pincé entre les châssis.
3. Mettez les quatre vis M4x10 depuis l'extérieur du châssis A, deux de chaque côté, chacune avec une **rondelle M4 de 0,8 mm** (S24) sous sa tête. N'utilisez pas de vis M4x8 ici : ces quatre vis tiennent les deux axes ensemble. Si une vis devient dure avant que sa tête touche, raccourcissez-la de 0,5 mm. Sur une monture existante, vérifiez que les têtes des six vis M4 du châssis A sont bien à plat. Si l'une ne l'est pas, ajoutez la rondelle.
4. Ne serrez pas complètement les quatre vis. Vous les serrerez à l'étape 14.
5. Contrôlez l'espace entre le moteur DEC et l'arrière du frein. Il est faible : environ 0,5 mm d'après le calcul. Rien ne doit se toucher, car l'arbre du frein tourne. Si quelque chose touche, vérifiez d'abord que l'arbre du frein ne dépasse pas (étape 3.4).

<a name="etape-11"></a>

### Étape 11 : Monter la carte de la platine et passer ses câbles

La carte de la platine amène l'alimentation et l'USB jusqu'au télescope. Elle est facultative et encore expérimentale. Si vous ne l'utilisez pas, montez seulement le capot et passez à l'étape 12.

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP11-01.jpg" width="320" alt="Platine, capot, mâchoires et câbles de la carte de la platine">
  <img src="pictures/2025-HEMY2-ASM-STEP11-02.jpg" width="320" alt="Câbles de la platine passant dans l'arbre creux DEC">
</p>

| Réf. | Pièce | Qté |
|---|---|---|
| A09 | Platine (queue d'aronde Vixen/Losmandy) | 1 |
| PCB07 | Carte de la platine, alimentation et USB (expérimentale) | 1 |
| PCB09 | Adaptateur USB, à l'autre bout du câble USB | 1 |
| B01 | Capot de la carte de la platine, imprimé en 3D | 1 |
| S11 | Vis à tête bombée M3x10 | 2 |

1. Soudez et contrôlez d'abord les câbles de la carte. Suivez le [guide de câblage](wiring.md).
2. Placez la carte dans son logement, les connecteurs vers l'ouverture latérale.
3. Placez les câbles dans la rainure qui mène au centre de la platine.
4. Montez le capot (B01) avec les deux vis M3. Les deux trous de A09 sont taraudés. Serrez doucement : le capot est en plastique.
5. Passez les bouts libres des câbles dans l'arbre creux DEC, de l'extérieur vers l'intérieur du boîtier. L'ouverture fait 19 mm dans la CAO : passez les connecteurs un par un.

> [!WARNING]
> L'arbre creux tourne 100 fois plus vite que l'axe DEC. Un câble qui frotte dessus finira par s'user, et la ligne 12 V de la platine n'a pas de fusible. Mettez les câbles dans une gaine tressée et ajoutez un fusible de 3 A sur la ligne de la platine, comme indiqué dans le [guide de câblage](wiring.md).

**USB : une seule prise.** La prise de la platine et celle de la carte principale partagent les mêmes fils : une seule peut fonctionner à la fois. Une fois le câble de la platine branché sur la carte principale, la prise de la carte principale ne fonctionne plus.

<a name="etape-12"></a>

### Étape 12 : Visser la platine sur le réducteur DEC

<img src="pictures/2025-HEMY2-ASM-STEP12-01.jpg" width="320" alt="Platine vissée sur le réducteur DEC ; cette ancienne version a six vis">

| Réf. | Pièce | Qté |
|---|---|---|
| S06 | Vis à tête cylindrique M3x30 | 9 |

> [!WARNING]
> Cette liaison porte le télescope. **Mettez neuf vis.** La version actuelle de A09 a 11 trous ([plan](drawings/A09%20Saddle.pdf)), mais deux d'entre eux au moins tombent toujours en face d'une vis noyée du réducteur. Laissez ces deux trous vides. **Ne retirez jamais une vis noyée pour faire de la place :** ces quatre vis tiennent le réducteur assemblé. La platine de la photo est une version antérieure, qui a 6 trous.

1. Regardez la couronne de sortie du réducteur. Elle a 20 positions sur un cercle : 16 trous taraudés libres et les quatre vis noyées. Pour tourner la couronne, tournez la poulie 70 dents à la main, depuis l'intérieur du boîtier. Cinq tours de poulie font avancer la couronne d'un trou. Mesurez ensuite de combien l'arbre creux dépasse de la face de cette couronne : 8,5 mm attendus. Au-dessus de 8,8 mm, ne montez pas la platine : l'arbre tournerait trop près du fond de son logement.
2. Présentez la platine contre la couronne, la rainure du télescope parallèle à l'axe AD. C'est la position home : à partir de là, les câbles se tordent autant dans un sens que dans l'autre. La platine peut se monter dans les deux sens : la CAO et les photos montrent des sens opposés.
3. Comptez les trous de la platine qui tombent en face d'un trou libre. Il en faut **neuf**. Si vous n'en comptez que huit, tournez la couronne d'un trou et recomptez.
4. Tirez doucement les câbles à travers l'arbre pendant que vous approchez la platine du réducteur. Dans la CAO, l'arbre s'arrête à seulement 0,5 mm du fond du logement de la platine : les câbles doivent rester dans leur rainure.
5. Engagez les neuf vis à la main avant d'en serrer une seule. Si une vis n'entre pas, ne forcez pas : elle est sans doute en face d'une vis noyée.
6. Ressortez les vis une par une, mettez du frein-filet et remettez-les.
7. Serrez-les en croix, en deux passes. Les notes techniques conseillent des vis de classe 12.9 serrées à 1,8 N·m. C'est une valeur calculée, qui n'a pas été essayée sur une monture.
8. Repérez chaque vis serrée par un trait de peinture. Vous verrez tout de suite si l'une d'elles tourne.
9. Tournez l'axe DEC à la main. Les câbles ne doivent pas être entraînés par l'arbre.

<a name="etape-13"></a>

### Étape 13 : Monter les mâchoires

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP13-01.jpg" width="320" alt="Molette, rondelle, mâchoire et ressort dans le bon ordre">
  <img src="pictures/2025-HEMY2-ASM-STEP13-02.jpg" width="320" alt="Les deux mâchoires montées dans la platine">
</p>

| Réf. | Pièce | Qté |
|---|---|---|
| A10 | Mâchoire de la platine | 2 |
| C20 | Molette avec vis M6x40, diamètre de la molette inférieur à 28 mm | 2 |
| C22 | Ressort, 8 mm de diamètre extérieur, 25 mm de long | 2 |
| S22 | Rondelle en laiton pour M6 (visible sur la photo, dimensions à confirmer) | 2 |

1. Enfilez une rondelle sur la vis de la molette. Passez ensuite la vis dans la mâchoire, par sa face ronde et plate.
2. Enfilez le ressort sur le bout de la vis. Il se loge dans le creux de la mâchoire.
3. Poussez la mâchoire dans son trou rond de la platine, le mors vers la rainure du télescope, et vissez la molette.
4. Recommencez avec la seconde mâchoire.
5. Serrez et desserrez les deux molettes. Les ressorts doivent repousser les mâchoires et les ouvrir.
6. Faites faire un tour complet à l'axe DEC, à la main. Les molettes ne doivent pas toucher les têtes de vis du châssis B. L'espace est faible, et une molette de plus de 28 mm le réduit encore.
7. Regardez la queue d'aronde de votre télescope. Une queue d'aronde Vixen doit avoir au moins 15 mm d'épaisseur. Sinon, gardez les colliers du tube hors de la platine : à plus de 50 mm de son centre (60 mm avec la nouvelle platine). Une feuille de papier doit passer entre les colliers et les mors.

<a name="etape-14"></a>

### Étape 14 : Monter la plaque latérale B et mettre le châssis d'équerre

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP14-01.jpg" width="320" alt="Plaque latérale B vue de l'extérieur">
  <img src="pictures/2025-HEMY2-ASM-STEP14-02.jpg" width="320" alt="Intérieur du boîtier avec la plaque latérale B montée côté frein">
</p>

| Réf. | Pièce | Qté |
|---|---|---|
| A04 | Plaque latérale B | 1 |
| S19 | Vis à tête bombée M4x6 | 3 |

1. Placez la plaque latérale B **côté frein**. Les creux de ses coins s'emboîtent sur les cubes.
2. Mettez les trois vis M4x6 et serrez-les légèrement. Si celle qui entre dans un cube du châssis A devient dure avant que sa tête touche, voir l'étape 2, point 1. Le quatrième trou est plus petit (M3). Il sert à l'étape 16.
3. Vérifiez que les deux châssis sont d'équerre contre la plaque.
4. Serrez à **1,0 N·m** les quatre vis non serrées de l'étape 10, puis les trois vis de la plaque.

---

## Électronique et fermeture

<a name="etape-15"></a>

### Étape 15 : Monter l'électronique, la câbler et l'essayer

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP15-01.jpg" width="320" alt="Intérieur de la plaque supérieure : carte principale, antenne GPS, câble Wi-Fi et un cube d'angle">
  <img src="pictures/2025-HEMY2-ASM-STEP15-02.jpg" width="320" alt="Bord de la carte principale : interrupteur, prise d'alimentation, prise de raquette et USB-C">
</p>
<p>
  <img src="pictures/2025-HEMY2-ASM-STEP15-03.jpg" width="320" alt="Plaque supérieure vue de côté, avec l'antenne Wi-Fi">
  <img src="pictures/2025-HEMY2-ASM-STEP15-04.jpg" width="320" alt="Extérieur de la plaque supérieure avec le capot GPS et l'antenne Wi-Fi">
</p>

| Réf. | Pièce | Qté |
|---|---|---|
| A05 | Plaque supérieure | 1 |
| C14 | Poignée, avec ses propres vis et rondelles | 1 |
| C09 | Cube d'angle 10x10x6, M3 | 2 |
| S16 | Vis à tête bombée M3x5 | 3 (2 pour les cubes d'angle, 1 pour le Teensy) |
| C17 | Antenne GPS, 25x25 mm | 1 |
| B03 | Support de l'antenne GPS, imprimé en 3D | 1 |
| B02 | Capot GPS, imprimé en 3D | 1 |
| S11 | Vis à tête bombée M3x10 | 2 |
| S10 | Écrou bas M3 | 2 |
| C16 | Câble SMA vers U.FL | 1 |
| C19 | Antenne Wi-Fi | 1 |
| C13 | Entretoise M3x8 mm, femelle-femelle | 3 |
| C23 | Entretoise M3x11 mm, mâle-femelle, filetage mâle de 6 mm, pour l'adaptateur USB (PCB09) | 1 |
| S17 | Vis à tête bombée M3x6 | 5 (3 côté plaque, 2 pour la carte) |
| PCB01 | Carte principale, sans ses modules | 1 |
| E10 | Pile rechargeable ML1220 | 1 |
| PCB04 | Teensy MicroMod, monté en 15.2 | 1 |
| PCB06 | Driver TMC5160, monté en 15.2 | 2 |
| PCB05 | Carte du frein, montée en 15.2 | 1 |
| PCB02 | Module Wi-Fi, monté en 15.2 | 1 |

#### 15.1 Préparer la plaque supérieure

1. Montez d'abord la poignée, tant que ses vis sont faciles d'accès. Utilisez les vis et les rondelles livrées avec elle, depuis l'intérieur de la plaque. Les trous de la plaque font 4 mm : les vis M5 dessinées dans la CAO ne passent pas.
2. Fixez les deux petits cubes (C09) dans les deux coins du côté des connecteurs, avec une vis M3x5 chacun, depuis l'extérieur. Serrez à **0,3 N·m au plus** : ces deux vis n'ont que 2 mm de filetage dans le cube.
3. Placez l'antenne GPS dans l'ouverture de la plaque, la face plate en céramique vers l'extérieur. Mettez le capot (B02) à l'extérieur et le support (B03) à l'intérieur. Fixez-les ensemble avec les deux vis M3x10 depuis l'extérieur et les deux écrous à l'intérieur.
4. Passez la prise SMA du câble (C16) dans son trou et serrez son écrou. Vissez l'antenne Wi-Fi depuis l'extérieur. Les deux connecteurs doivent être du même type, SMA ou RP-SMA (voir la [liste des pièces](parts-list.md)). Orientez l'antenne **le long de la poignée, vers le capot GPS**, jamais vers la platine : les molettes la toucheraient quand l'axe DEC tourne.

   Collez ensuite l'embase adhésive qui tiendra le câble Wi-Fi, à l'intérieur de la plaque. C'est plus facile maintenant, tant que la plaque est vide. Sur une monture existante, la carte principale peut rester en place.
   - Taille : 12 x 12 mm au plus, et 5 mm de haut au plus avec son collier.
   - Place : le centre de l'embase est à **12 mm** (11 à 13) du bord de la plaque du côté du châssis B, et à environ 18 mm de l'axe de la prise SMA, vers l'antenne GPS. Les 3 premiers millimètres de la plaque reposent sur le châssis B : plus près du bord, l'embase empêcherait la plaque de se fermer.
   - Dégraissez le métal, puis appuyez pendant 30 s.
5. Fixez les trois entretoises (C13) sur la plaque avec trois vis M3x6, depuis l'extérieur.
6. Préparez maintenant la carte principale, car certains endroits ne seront plus accessibles ensuite :
   - Vérifiez que les [composants à souder](parts-list.md#parts-to-solder-on-the-boards) sont en place : interrupteur, prise d'alimentation, borniers et supports.
   - Faites la petite réparation décrite dans la [liste des pièces](parts-list.md#files-to-order-the-boards) : reliez par une goutte de soudure les broches 3 et 4 de la puce mémoire U11. Cette puce est sous le Teensy.
   - Mettez la pile **rechargeable ML1220** (E10) dans son support, au dos de la carte. N'utilisez jamais de CR1220.
7. Posez la carte principale sur les entretoises, ses connecteurs vers le bord situé entre les deux cubes. Fixez ses deux coins avec deux vis M3x6. La troisième entretoise est sous le bord du Teensy : sa vis se monte en 15.2. Les photos montrent aussi des rondelles et des écrous ou de courtes entretoises sur la carte. Ils ne sont pas dans la CAO : la fixation exacte est à confirmer.
8. Si vous utilisez la carte de la platine, préparez la place de son adaptateur USB (PCB09). Retirez la vis M3x6 du coin situé près du bornier du moteur DEC. Branchez l'adaptateur dans sa prise U13, entre les deux borniers des moteurs (voir le [guide de câblage](wiring.md#main-board-connectors)), son trou de vis au-dessus de ce coin. Mesurez l'espace entre les deux cartes à ce coin : 11,2 mm attendus. Débranchez-le, puis montez l'**entretoise M3 de 11 mm** (C23) à la place de la vis. Si votre mesure est différente, prenez une entretoise de la bonne longueur. Gardez la vis : elle tient l'adaptateur sur l'entretoise à l'étape 16.

#### 15.2 Câbler la monture

Faites le câblage alimentation débranchée. Le détail de chaque branchement est dans le [guide de câblage](wiring.md).

1. Branchez les deux moteurs sur la carte principale. Laissez les modules de côté pour l'instant (Teensy, drivers, carte du frein, Wi-Fi).
2. Si vous montez la carte d'alimentation dans la bride de sortie (étape 17), passez son câble dans l'arbre creux AD maintenant.
3. Faites les parties 1 et 2 des [contrôles avant la première mise sous tension](wiring.md#checks-before-the-first-power-up). Elles se font sans les modules.
4. Débranchez l'alimentation, puis [montez les modules](wiring.md#fit-the-modules) : le Teensy avec une vis **M3x5** (M3x6 si vous mettez un collier de câble sous sa tête), les deux drivers et la carte du frein. Sur une monture existante, une M3x6 peut rester si le Teensy ne bouge pas. Un driver monté à l'envers est détruit à la mise sous tension : vérifiez son sens deux fois.
5. Branchez les deux fils du frein sur la carte du frein. Avec le frein tourné comme à l'étape 3.4, ils pointent vers la grande poulie DEC, à environ 3 cm seulement dans le modèle 3D. Dès la sortie du frein, repliez-les vers le moteur AD, à l'opposé de la fente du disque. Leur gaine (étape 3.1) doit rester contre le frein. Montez-les ensuite jusqu'à la carte du frein par l'espace entre les deux moteurs, côte à côte et sans les croiser : d'après le calcul, cet espace ne fait qu'un peu plus de 2 mm au plus étroit. Ne laissez aucune boucle du côté de la poulie, et maintenez-les avec un collier plastique fin. Tournez ensuite la poulie 70 dents de DEC à la main sur un tour complet : elle ne doit pas toucher les fils. Le passage exact est à confirmer sur une monture.
6. Branchez l'antenne GPS **avant** d'enficher le module Wi-Fi (PCB02) : la prise GPS est sous ce module. Flashez d'abord le module, voir le [guide du firmware](firmware/README.md#wi-fi-module). Branchez ensuite dessus le câble de l'antenne Wi-Fi (C16).

   Attachez ce câble sous la plaque supérieure : libre, il peut tomber sur la courroie DEC. Les photos le montrent libre : ne copiez pas ce point.
   - Chemin : de la prise SMA à l'embase, puis le long du bord du côté du châssis B. Ensuite par-dessus le support GPS (B03), dans sa moitié **du côté de la plaque latérale A**. Puis entre les deux borniers des moteurs, entre les deux drivers sans toucher leurs dissipateurs, et par-dessus le Teensy jusqu'au module Wi-Fi. L'adaptateur USB (PCB09) doit pouvoir se brancher à côté du câble, sans le coincer.
   - Fermez un collier de 2,5 x 100 mm sur l'embase. Ce chemin demande 122 à 130 mm de câble et passe à 19 mm ou plus de la courroie DEC (calculé).
   - Ne passez jamais sur l'autre moitié du support GPS, du côté du moteur DEC : il n'y a qu'environ 2 mm, et la plaque pincerait le câble.
   - Si vous prenez un autre chemin, gardez au moins **8 mm** entre le câble et la courroie DEC. Le câble ne doit jamais pendre plus bas que les borniers des moteurs.
   - Si le câble mesure plus de 150 mm, faites **une seule** boucle à plat entre la prise et l'embase, de 8 mm de rayon ou plus, tenue par le même collier.
   - Sur une monture existante, faites ce travail quand la plaque supérieure est posée à côté de la monture. Ouverte de quelques centimètres seulement, elle ne laisse pas la place de coller l'embase.
7. Laissez pour l'instant l'adaptateur USB de la platine (PCB09) **débranché**, pour que la prise USB de la carte principale fonctionne.
8. Laissez assez de câble pour pouvoir rouvrir la plaque supérieure plus tard sans tirer sur un connecteur. Pliez à plat la longueur en trop des câbles des moteurs, au-dessus du moteur AD. Si elle ne tient pas, raccourcissez les fils, mais la plaque supérieure ouverte doit toujours pouvoir reposer à côté de la monture. N'attachez pas encore ce pli : son collier se ferme à l'étape 16, une fois la plaque vissée.
9. Attachez les deux câbles des moteurs à l'entretoise de l'adaptateur USB (C23), avec un collier plastique fin. Mettez la tête du collier du côté opposé au moteur DEC. Ne laissez pas de longueur en trop entre ce collier et les borniers. Sans cette entretoise, utilisez une seconde petite embase adhésive sur la plaque supérieure, près du même coin de la carte. Une fois la plaque en place, aucun fil ne doit pendre plus bas que les borniers des moteurs du côté de la poulie DEC : sa courroie est juste en dessous. Contrôlez-le aussi sur une monture existante.
10. Terminez par la partie 3 des mêmes contrôles.

#### 15.3 Flasher le firmware et mettre sous tension pour la première fois

Faites-le avant de fermer le boîtier, **sans télescope**.

1. Posez la plaque supérieure sur une surface isolante. Aucune carte ne doit toucher du métal.
2. Tenez les fils, vos manches et vos doigts loin des courroies et des poulies.
3. Contrôlez la polarité et la tension de votre alimentation au multimètre. L'entrée n'est pas protégée contre l'inversion de polarité. Mettez un fusible de 5 A sur le câble d'alimentation.
4. Flashez le firmware de ce dépôt. Suivez le [guide du firmware](firmware/README.md) : il explique aussi quand allumer la carte.
5. Éteignez la monture, puis rallumez-la. La LED blanche de la carte principale doit s'allumer.
6. Envoyez `:GVP#`. La monture doit répondre `On-Step#`.
7. Réglez la date, l'heure et votre position depuis l'application, ou attendez le GPS. **Rien ne bouge tant que la date et l'heure ne sont pas connues.** C'est un réglage de sécurité, pas une panne.
8. Lancez le suivi. Il ne démarre pas tout seul. Cela met les moteurs sous tension, et vous devez entendre le frein se libérer. Avant cela, les boutons de direction n'ont aucun effet.
9. Déplacez un peu chaque axe avec les boutons de direction, à faible vitesse.
10. Vérifiez que chaque axe tourne dans le bon sens. Sinon, changez `AXIS1_REVERSE` (AD) ou `AXIS2_REVERSE` (DEC) dans `Config.h` et flashez de nouveau.
11. Observez les deux courroies sur plusieurs tours de poulie. Elles doivent rester centrées et ne pas sauter de dent.
12. Si la monture a déjà servi avec un autre firmware, vérifiez la vitesse de pointage. La carte peut en garder une ancienne en mémoire. Envoyez `:SX93,3#`, puis vérifiez avec `:GX97#`. Voir le [guide du firmware](firmware/README.md).
13. Éteignez la monture. Le frein doit se fermer. Essayez de tourner la sortie AD à la main : elle doit résister fermement.

> [!NOTE]
> Le frein AD peut s'ouvrir un instant quand vous allumez la monture. Le calcul donne 0,3 à 0,5 s sans alimentation du moteur, puis environ 1 s de plus pendant la calibration du driver. Une fois un télescope monté, allumez toujours la monture en position home, ou tenez le tube.

<a name="etape-16"></a>

### Étape 16 : Fermer le boîtier

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP16-01.jpg" width="320" alt="Plaque supérieure avec tous les câbles branchés">
  <img src="pictures/2025-HEMY2-ASM-STEP16-02.jpg" width="320" alt="Boîtier fermé sur trois côtés, avant la pose de la plaque inférieure">
</p>
<p>
  <img src="pictures/2025-HEMY2-ASM-STEP16-03.jpg" width="320" alt="Extérieur du boîtier avec sa poignée et le support de chercheur">
  <img src="pictures/2025-HEMY2-ASM-STEP16-04.jpg" width="320" alt="Monture terminée sur un trépied">
</p>

| Réf. | Pièce | Qté |
|---|---|---|
| | Plaque supérieure avec son électronique, de l'étape 15 | 1 |
| A03 | Plaque latérale A | 1 |
| A06 | Plaque inférieure, avec les ouvertures des connecteurs | 1 |
| S19 | Vis à tête bombée M4x6 | 7 (2 en haut, 3 sur la plaque latérale A, 2 en bas) |
| S16 | Vis à tête bombée M3x5 | 4 (1 par plaque latérale, 2 pour la plaque inférieure) |
| C21 | Support de chercheur (facultatif) | 1 |
| S08 | Vis à tête bombée M5x10, pour C21 | 2 |
| S23 | Vis à tête bombée M5x8, pour C21 | 2 |
| S21 | Écrou bas M5, pour C21, si nécessaire | 4 au plus |

1. Si vous utilisez la carte de la platine, débranchez l'alimentation et refaites le contrôle au multimètre du [faisceau de la platine](wiring.md#saddle-harness). Branchez ensuite son adaptateur USB et fixez-le sur son entretoise de 11 mm avec la vis M3x6 gardée à l'étape 15.1. Branchez sa fiche d'alimentation à 2 broches sur **IN1**, sur la carte principale, son côté + sur le repère +. Cette fiche n'a pas de détrompeur : ne la mettez jamais dans U13 ni dans H2, car le 12 V irait dans le Teensy ou dans le module Wi-Fi. À partir de là, la prise USB de la carte principale ne fonctionne plus. L'adaptateur passe à environ 0,1 mm seulement du moteur DEC (calculé avec la courroie de 166 mm) : avant de fermer, collez du ruban polyimide sur le moteur, en face de l'adaptateur. Si l'adaptateur touche le moteur quand vous posez la plaque supérieure (point 4), ne forcez pas. Débranchez l'adaptateur et limez son bord près du trou de vis, de 0,2 mm au plus : le cuivre commence à environ 0,25 mm de ce bord. Sur une monture existante qui a cet adaptateur, regardez aussi cet endroit.
2. Si vous utilisez le support de chercheur (C21), fixez-le sur la plaque latérale A avant de fermer le boîtier. Mettez les vis M5x10 dans les trous du haut et du bas, et les vis M5x8, plus courtes, dans les trous des côtés : le moteur AD est juste derrière. Les trous de A03 sont lisses, vous aurez donc peut-être besoin d'écrous bas M5 à l'intérieur. Ce point est à confirmer : les photos ne le montrent pas clairement.
3. Rangez les câbles. Tenez-les loin des courroies, des poulies et des arbres creux. Ne passez pas de câble entre un moteur et une plaque : dans la CAO, l'espace n'y est que de 1 à 2 mm.
4. Posez la plaque supérieure sur le châssis B et fixez-la avec deux vis M4x6, serrées à **0,7 N·m, pas plus** : elles n'ont que 3 mm de filetage dans les cubes.
5. Fixez la plaque latérale B à la plaque supérieure avec une vis M3x5, dans le petit trou laissé libre à l'étape 14. Serrez-la à **0,5 N·m**. Une vis M3x6 touche la vis de la plaque supérieure, à l'intérieur du petit cube, avant que sa tête soit serrée.

   Travaillez maintenant par l'ouverture de la plaque latérale A :
   - Tirez un peu vers vous le pli des câbles des moteurs. Fermez un collier de 2,5 x 100 mm autour, sans écraser les fils, et coupez ce qui dépasse. N'y prenez ni le câble USB, ni le câble de IN1, ni le câble Wi-Fi.
   - Repoussez le paquet à plat sur le moteur AD, sous le Teensy et la carte du frein. Laissez au moins 14 mm entre le paquet et le bord du moteur AD du côté du moteur DEC. Ne le mettez pas sous les dissipateurs des drivers ni sous le module Wi-Fi.
   - Le paquet doit faire 15 mm de large et 7 mm de haut au plus, la tête du collier sur le côté : il n'y a qu'environ 12 mm au-dessus du moteur. S'il est plus gros, raccourcissez les fils, sans forcer la plaque.
   - **Pour rouvrir plus tard :** retirez d'abord la plaque latérale A, puis coupez ce collier, et seulement ensuite ouvrez la plaque supérieure. Ce collier bloque la longueur en trop : si vous l'oubliez, les câbles tirent sur la carte.
   - [Contrôlez les câbles](#controle-cables) avant de continuer.
6. Montez la plaque latérale A avec trois vis M4x6 (**1,0 N·m**) et une vis M3x5 (**0,5 N·m**). Si une vis M4x6 qui entre dans un cube du châssis A devient dure avant que sa tête touche, ici ou au point 7, voir l'étape 2, point 1. Sur une monture existante qui a des vis M3x6 dans les plaques latérales, vérifiez que leurs têtes sont bien à plat. Sinon, raccourcissez-les de 1 mm ou mettez des vis M3x5.
7. Montez la plaque inférieure en dernier. Guidez l'interrupteur, la prise d'alimentation, la prise de raquette et la prise USB-C dans leurs ouvertures. Fixez-la avec deux vis M4x6 côté châssis A (**1,0 N·m**) et deux vis M3x5 côté plaque supérieure (**0,5 N·m**).
8. Tournez lentement les deux axes à la main, ou avec les boutons de direction. Rien ne doit frotter.
9. Débranchez l'alimentation et contrôlez une fois les [28 vis du châssis](#vis-du-chassis). Les six vis sous le châssis A sont encore libres, car la bride n'est pas montée. Pour voir les six du châssis B, tournez l'axe DEC de 45° à la main, **les molettes vers la poignée**, puis ramenez-le dans l'autre sens. Comptez les têtes : 28, toutes bien à plat.

<a name="controle-cables"></a>

#### Contrôler les câbles

Faites ce contrôle avant de monter la plaque latérale A, après la première nuit, puis une fois par an. Un câble pris dans une courroie peut casser, ou la faire sortir de ses poulies. Celle de l'axe AD porte aussi le frein.

1. Débranchez l'alimentation du côté de la batterie ou de l'alimentation, puis les câbles USB. Pas de télescope, pas de contrepoids.
2. Avec la lampe, regardez chaque collier, chaque ruban et chaque embase adhésive.
3. Avec le bâtonnet de bois, poussez légèrement chaque câble vers la courroie ou la poulie la plus proche. Aucun ne doit l'atteindre.
4. Tournez chaque grande poulie à la main, un tour dans un sens, puis un tour dans l'autre. Rien ne doit frotter, et aucun câble ne doit bouger avec elle. Un tour ne fait que 3,6° de l'axe. L'axe AD résiste, car son frein est fermé : c'est normal.
5. Ramassez tous les morceaux de colliers coupés ou cassés, et comptez-les : autant de bouts coupés que de colliers fermés. Un morceau oublié peut bloquer une courroie.

Après la première nuit, puis une fois par an, retirez seulement la plaque inférieure et regardez avec la lampe et un petit miroir. Remplacez un collier cassé ou jauni avant d'utiliser la monture. Avec un kit, suivez plutôt le contrôle de la [page des kits](../archive/french-guides-2026-12/kits/README.fr.md#controle-cables) : les kits ont d'autres colliers à regarder.

<a name="etape-17"></a>

### Étape 17 : Monter la bride de sortie et la plaque Vixen

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP17-01.jpg" width="320" alt="Intérieur de la bride de sortie avec sa carte d'alimentation facultative">
  <img src="pictures/2025-HEMY2-ASM-STEP17-02.jpg" width="320" alt="Bride de sortie fixée sous la monture par douze vis">
</p>

| Réf. | Pièce | Qté |
|---|---|---|
| A11 | Bride de sortie | 1 |
| S06 | Vis à tête cylindrique M3x30 | 12 |
| C18 | Plaque Vixen, 80 mm | 1 |
| S25 | Vis à tête bombée M5x12, classe 8.8 | 4 |
| PCB08 | Carte d'alimentation de la bride (facultative) | 1 |
| S17 | Vis à tête bombée M3x6, pour cette carte | 1 |

1. Si vous montez la carte d'alimentation, branchez d'abord son câble ([guide de câblage](wiring.md)). Fixez ensuite la carte dans la bride avec **une vis M3x6**. Une vis plus longue ressortirait en dessous et empêcherait la plaque Vixen de s'appuyer à plat.
2. Mesurez de combien l'arbre creux dépasse de la face de la couronne de sortie : 8,5 mm attendus. Au-dessus de 8,8 mm, ne montez pas la bride : l'arbre tournerait trop près du fond de son logement. Posez ensuite la bride sur la sortie AD. Tournez-la jusqu'à ce que ses 12 trous tombent tous en face d'un trou taraudé libre du réducteur. Seules quatre positions conviennent, à un quart de tour l'une de l'autre : dans les autres, des trous tombent en face des vis noyées du réducteur. Ne retirez jamais ces vis. Ne pincez pas le câble : dans la CAO, l'arbre creux s'arrête à seulement 0,5 mm du fond du logement de la bride.
3. Si vous montez la carte d'alimentation, choisissez celle des quatre positions où la prise s'ouvre **du côté de la plaque inférieure**, à l'opposé de la platine quand l'axe AD est en position home. Dans deux des autres positions, la platine passe au-dessus de la fiche. Utilisez une fiche coudée, et attachez le câble d'alimentation à moins de 55 mm de l'axe AD. Sur une monture existante qui a cette carte, vérifiez de quel côté la prise s'ouvre.
4. Engagez les 12 vis M3x30 à la main. Mettez ensuite du frein-filet, serrez-les et repérez-les comme à l'étape 12 (1,8 N·m, valeur calculée, vis de classe 12.9).
5. Vérifiez que les 12 vis sont serrées. La plaque Vixen en cache la plupart.
6. Mettez une vis M5x12 dans la plaque Vixen et mesurez : environ 7 mm de filetage doivent sortir de l'autre côté. S'il en sort nettement moins, prenez une vis plus longue. Ne dépassez jamais 9 mm : les trous traversent la bride (10 mm), et l'arbre creux tourne juste derrière.
7. Fixez la plaque Vixen avec les quatre vis **M5x12**, classe 8.8, avec du frein-filet. Serrez-les régulièrement à **4 N·m** (calculé pour une bride en 6061-T6). Ces quatre vis portent toute la monture. Sur une monture existante, remplacez les vis M5x10 : elles n'ont que 5 mm de prise dans l'aluminium.
8. Tirez sur la monture à la main en tenant la plaque. Il ne doit y avoir aucun jeu.

L'assemblage mécanique est maintenant terminé. Félicitations !

---

## Avant la première nuit

<a name="etape-18"></a>

### Étape 18 : Essayer le frein sans télescope

Quand le courant est coupé, c'est le frein AD qui retient le tube en AD. Son couple de maintien n'a jamais été mesuré : essayez donc votre propre monture.

**Tant que l'essai n'est pas réussi, ne dépassez pas ces masses de télescope.** Elles sont calculées pour 20 N·m, avec le centre de gravité du tube à 20 cm de la platine :

| Votre latitude | Masse maximale du télescope |
|---|---|
| 48° | 10,7 kg |
| 43° | 9,8 kg |

La charge de 15 kg est un objectif de conception. D'après le calcul, elle est à la limite de ce que permet une alimentation de 12 V.

**Comment faire l'essai**

1. Fixez solidement la monture à un établi, ou à un trépied que quelqu'un tient : la traction peut la faire basculer. Pas de télescope, courant **coupé**.
2. Serrez une barre rigide dans la platine, avec les deux molettes.
3. Tournez l'axe DEC jusqu'à ce que la barre soit perpendiculaire à l'axe AD.
4. Accrochez un pèse-bagages à la barre, à 0,30 m du milieu de la platine.
5. Tenez-vous hors de la trajectoire de la barre. Tirez lentement, perpendiculairement à la face de la platine, pour essayer de faire tourner l'axe AD.
6. Augmentez la traction jusqu'à 87 N, soit environ 8,9 kg affichés sur le pèse-bagages. Cela fait 26 N·m.
7. L'axe AD ne doit pas glisser. Recommencez dans l'autre sens.

**Ce que signifie le résultat**

| Résultat | Que faire |
|---|---|
| L'axe AD tient à 87 N dans les deux sens | Le frein atteint la meilleure valeur du calcul. Cela ne laisse toujours aucune marge pour 15 kg, qui demandent 26 à 30 N·m selon le tube et la latitude. |
| L'axe AD glisse entre 67 N et 87 N | Tenez-vous-en aux masses du tableau ci-dessus. |
| L'axe AD glisse en dessous de 67 N | Ne montez pas de télescope. Ouvrez le boîtier et contrôlez le moyeu du frein, sa vis de pression, les vis sans tête des poulies et la courroie. |

Pour obtenir le couple de maintien en N·m, multipliez la force en newtons par 0,30. Partagez votre résultat dans les [Discussions](https://github.com/polvinc/HEMY/discussions) : il aidera tous les constructeurs. Refaites l'essai chaque fois que le frein a été ouvert, et après tout travail sur la courroie AD : c'est elle qui porte le frein.

<a name="controle-final"></a>

### Liste de contrôle finale

**Mécanique**

- [ ] Neuf vis sur la platine et douze sur la bride de sortie, serrées et repérées à la peinture
- [ ] Les deux plaques latérales montées, les [28 vis du châssis](#vis-du-chassis) contrôlées au tournevis dynamométrique
- [ ] Toutes les poulies alignées, leurs vis sans tête serrées avec du frein-filet
- [ ] Les deux courroies tendues et centrées
- [ ] Les mâchoires et les molettes bougent librement, et les molettes ne touchent pas le châssis sur un tour DEC complet
- [ ] Plaque Vixen tenue par quatre vis M5x12, serrée, sans jeu
- [ ] Antenne Wi-Fi le long de la poignée

**Électricité**

- [ ] Alimentation 12 V, polarité contrôlée
- [ ] Câbles attachés loin des courroies, des poulies et des arbres creux, et [contrôlés](#controle-cables) avec le bâtonnet de bois
- [ ] Antennes GPS et Wi-Fi branchées
- [ ] Firmware de ce dépôt flashé, vitesse de pointage vérifiée
- [ ] Une seule prise USB utilisée

**Essais sans télescope**

- [ ] Les deux axes tournent sans à-coups et dans le bon sens
- [ ] Le frein se libère avant que l'axe AD bouge et se ferme quand le courant est coupé
- [ ] Essai du frein fait, résultat noté

**Télescope**

- [ ] Masse dans la limite de l'étape 18
- [ ] Une vis d'arrêt à chaque bout de la queue d'aronde du télescope, pour qu'il ne puisse pas glisser hors de la platine si les deux molettes se desserrent
- [ ] Avec le télescope, la caméra et les câbles, tube tenu à la main : allez lentement à chaque limite AD et tournez l'axe DEC sur toute sa course. Gardez 30 mm entre la caméra et le trépied. Sinon, réduisez la limite de méridien de 60 à 30 minutes (`:SXE9,30#` et `:SXEA,30#`, voir le [guide du firmware](firmware/README.md))
- [ ] Tout ce qui ne tourne pas avec l'axe AD reste à moins de 55 mm de cet axe au-dessus de la plaque Vixen. Avec une queue d'aronde de 330 mm : aussi à moins de 75 mm, jusqu'à 70 mm sous la plaque. Tournez les molettes de la table équatoriale (le support incliné qui porte la monture) hors du passage

<a name="equilibrage"></a>

### Avant chaque session : équilibrer le tube en DEC

L'axe DEC n'a **pas de frein**, et les deux moteurs restent coupés après la mise sous tension jusqu'à ce que vous lanciez le suivi ou un goto. D'ici là, seul le frottement retient le tube.

1. Laissez le courant coupé.
2. Tenez le tube et laissez l'axe DEC tourner doucement à la main.
3. Si le tube part d'un côté, ramenez-le à la verticale et **tenez-le fermement**.
4. Desserrez les molettes, faites glisser un peu le tube, puis resserrez **les deux** molettes.
5. Recommencez jusqu'à ce que le tube reste en place dans toutes les positions.
6. Mettez la monture en position home : tube au-dessus de la monture, pointé vers le pôle céleste.
7. Tenez le tube et allumez la monture. Attendez que la date et l'heure soient connues.
8. Réinitialisez la position home dans l'application (commande `:hF#`). La monture se souvient de sa dernière position, qui est fausse dès que vous avez tourné un axe à la main.
9. Lancez le suivi. Ne lâchez le tube que lorsque le suivi fonctionne.

> [!WARNING]
> Ne desserrez jamais les molettes sans tenir le tube.

<a name="et-ensuite"></a>

### Et ensuite

- **Après la première nuit, puis une fois par an :** contrôlez de nouveau les [28 vis du châssis](#vis-du-chassis) et [les câbles](#controle-cables).
- **Firmware :** l'installation, les réglages et les commandes sont dans le [guide du firmware](firmware/README.md) (en anglais).
- **Kits d'évolution :** plusieurs kits se montent sur une monture v2.0, par exemple une nouvelle bride de base ([kit Alimentation](../archive/french-guides-2026-12/kits/power/README.fr.md)), une nouvelle platine ([kit Platine](../archive/french-guides-2026-12/kits/saddle/README.fr.md)) et des pointages plus silencieux ([kit Silence](../archive/french-guides-2026-12/kits/quiet/README.fr.md)). Ils sont conçus et calculés, mais pas encore construits ni essayés. Voir la [page des kits](../archive/french-guides-2026-12/kits/README.fr.md) : elle dit quels kits en demandent un autre.
- **Notes techniques :** les calculs cités ici sont dans [engineering/README.md](../engineering/notes.fr.md) et [engineering/PROPOSITIONS.md](../engineering/improvements.fr.md).
- **Aide et retours :** partagez votre montage, vos questions et vos corrections dans les [Discussions](https://github.com/polvinc/HEMY/discussions).
