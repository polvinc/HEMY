# Guide d'assemblage de la HEMY v2.0

*Ce guide suit la [page anglaise](assembly.md) du 29 décembre 2026. Si les deux diffèrent, la page anglaise a raison.*

*[Accueil](../README.fr.md) · **Étape 3 sur 6** · Avant : [commander les pièces](order/README.md) · Après : [première nuit](first-night.md) (ces deux pages sont en anglais)*

Ce guide vous mène d'une boîte de pièces à une monture qui fonctionne, en 18 étapes. Il s'adresse à un bricoleur soigneux qui n'en a jamais construit.

1. Lisez la partie [Sécurité](#securite), puis posez les [outils](#outils) sur la table.
2. Suivez les étapes dans l'ordre. Certaines pièces ne sont plus accessibles une fois les suivantes en place.
3. L'étape 15 vous envoie au [câblage](wiring.md), au [firmware](../firmware/README.fr.md) et à la [première mise sous tension](first-night.md#first-power-up), puis vous revenez ici.

Chaque étape donne les pièces, les outils, les photos, puis les actions. **Bon à savoir**, à la fin, donne les raisons et les cas rares. Les étapes ont été comparées au modèle 3D de la v2.0 (la « CAO ») et aux photos de l'auteur. **À confirmer** signale ce que ni l'un ni les autres ne permettent de trancher. Vous avez la réponse, ou une étape n'est pas claire ? Dites-le-nous dans les [Discussions](https://github.com/polvinc/HEMY/discussions).

AD, DEC, home, platine, bride, réducteur : voir les [dix mots](how-it-works.fr.md#10-dix-mots). Votre monture est déjà construite ? Lisez [cette page](older-mounts.fr.md).

## Sommaire

| Partie | Étapes |
|---|---|
| Avant les étapes | [Sécurité](#securite), [outils](#outils), [vue d'ensemble des pièces](#pieces), [avant de commencer](#avant-de-commencer), [les 28 vis du châssis](#vis-du-chassis) |
| Axe AD | [1 poulies](#etape-1), [2 réducteur AD](#etape-2), [3 bloc frein](#etape-3), [4 moteur AD et courroie](#etape-4) |
| Axe DEC | [5 contrôler le réducteur](#etape-5), [6 cubes d'angle](#etape-6), [7 réducteur DEC](#etape-7), [8 préparer le moteur](#etape-8), [9 monter le moteur et la courroie](#etape-9) |
| Châssis et platine | [10 assembler les axes](#etape-10), [11 carte de la platine](#etape-11), [12 platine](#etape-12), [13 mâchoires](#etape-13), [14 plaque latérale B](#etape-14) |
| Électronique et fermeture | [15 électronique](#etape-15), [16 fermer le boîtier](#etape-16), [contrôler les câbles](#controle-cables), [contrôler les 28 vis](#controle-vis), [17 bride et plaque Vixen](#etape-17) |
| Avant la première nuit | [18 essai du frein](#etape-18), [liste de contrôle finale](#controle-final), [équilibrer en DEC](#equilibrage), [et ensuite](#et-ensuite) |

<a name="securite"></a>

## Sécurité

Un télescope qui tombe peut blesser quelqu'un. Lisez ces points avant de commencer.

> [!WARNING]
> **L'axe DEC n'a pas de frein.** Équilibrez le tube. Tenez-le de l'allumage jusqu'au départ du suivi, et quand vous éteignez.
>
> **12 V seulement, le plus au centre de la fiche, avec un fusible de 5 A sur le câble.** Jamais plus de 19 V, jamais 24 V. Une alimentation inversée peut détruire l'électronique.
>
> **La force du frein AD n'est pas connue.** L'auteur a essayé ce frein et il fonctionne, mais aucune force n'est publiée. Le calcul donne au plus 26 N·m, soit à peu près ce que demande un télescope de 15 kg. Ne dépassez pas le poids indiqué à l'[étape 18](#etape-18).

- Coupez l'alimentation avant de toucher un fil, une courroie ou une vis.
- Ne branchez et ne débranchez jamais un moteur quand la carte est sous tension.
- Faites tous les premiers essais sans télescope.
- Avec la carte de la platine (option), la prise de la platine délivre la tension que vous fournissez à la monture. Avec une alimentation de 19 V, une caméra 12 V branchée dessus reçoit 19 V.
- Ne chargez jamais la monture sans ses deux plaques latérales (A03 et A04), ni s'il manque une des [28 vis du châssis](#vis-du-chassis). Sans ces plaques, l'effort calculé sur les vis qui relient les deux châssis est environ 11 fois plus grand.

<a name="outils"></a>

## Outils et fournitures

| Réf. | Outil | Usage |
|---|---|---|
| T01 | Clé Allen 1,5 mm à **bout sphérique** (photo ci-dessous) | Vis sans tête M3 dans l'arbre du réducteur (S07) ; vis M2 à tête cylindrique (S04) |
| T02 | Clé Allen 2 mm en L, **bras court de 16 mm au plus** | Vis M3 à tête bombée. Sous chaque moteur, seul un bras court passe |
| T03 | Clé Allen 2,5 mm | Vis M3 à tête cylindrique, vis M4 à tête bombée |
| T04 | Clé Allen 3 mm | Vis M5 à tête bombée |
| T05 | Tournevis dynamométrique couvrant 1,8 et 4 N·m, avec un embout six pans **long** de 2,5 mm et un de 3 mm | Les 21 vis de la platine et de la bride de sortie (S06) ; les quatre vis de la plaque Vixen (S25) |
| T06 | Clés plates de 4 mm, 5,5 mm et 8 mm | Écrous M2 et M3 ; écrous M5 et écrou de l'antenne |
| T07 | Tournevis cruciforme qui se tient bien en main | Les trois vis du frein, très serrées |
| T08 | Petit tournevis plat | Borniers à vis |
| T09 | Lime fine. Une petite meuleuse convient aussi pour l'arbre du frein | Les méplats de l'arbre du frein et des arbres des moteurs ; vis à raccourcir |
| T10 | Pied à coulisse | Méplat de l'arbre, entretoises, jeux, longueurs de vis, centrage des réducteurs |
| T11 | Perceuse avec forets de 2,2 ; 3,2 ; 4,3 ; 5,3 et 6,4 mm | Trous de vis trop justes |
| T12 | Fer à souder, soudure, gaine thermorétractable, petit pistolet à air chaud, pince à dénuder | Cartes et câbles. Gaine des fils du frein (étape 3) : 15 mm de gaine de 4 mm de diamètre. Embouts neufs et leur pince à sertir, seulement si ceux des fils du frein ne passent pas dans la gaine |
| T13 | Multimètre | Contrôle de la polarité et des tensions |
| T14 | Frein-filet moyen (démontable) et feutre peinture | Vis sans tête des poulies et du moyeu du frein ; S06 ; S25. La peinture repère les vis serrées |
| T15 | Ordinateur et câble USB-C de **données** | Flasher le firmware, étape 15 |
| T16 | Pèse-bagages (10 kg ou plus) et barre rigide | Essai du frein, étape 18 |
| T17 | Au moins quatre colliers plastiques fins de 2,5 x 100 mm et quelques-uns de rechange. Une embase adhésive pour collier, de 12 x 12 mm au plus, et une seconde si vous ne montez pas la carte de la platine. Ruban polyimide | Colliers : fils du frein, câble Wi-Fi, câbles des moteurs (étapes 15 et 16). Embase : câble Wi-Fi. Ruban : moteur DEC près de PCB09 (étape 16) |
| T18 | Cale d'épaisseur de 0,8 mm (ou huit feuilles de papier ordinaire) | Espace entre la courroie AD et les vis du frein, étape 4 |
| T19 | Tournevis dynamométrique de 0,3 à 1,0 N·m ou plus, avec un embout six pans de 2 mm et un de 2,5 mm. La partie fine de celui de 2,5 mm, 8 mm de diamètre au plus, doit dépasser du manche d'au moins 45 mm | Les [28 vis du châssis](#vis-du-chassis) : S16, S18, S19 |
| T20 | Bâtonnet de bois plat, lampe, petit miroir | Contrôle des câbles, étape 16 |
| - | Brucelles (pince fine), papier, petites boîtes | Rondelles et écrous dans les endroits étroits ; centrage des réducteurs ; tri des vis |

Ne mettez pas de frein-filet sur les pièces imprimées en 3D.

**Taille de clé à confirmer** pour trois sortes de vis : les vis d'origine des réducteurs, les vis sans tête des petites poulies (C01, C02) et celle du moyeu du frein. Trouvez la clé qui convient à chacune avant de commencer.

T01, avec son bout sphérique :

<img src="pictures/AllenKeyBall-endHex.jpg" width="60" alt="Clé Allen à bout sphérique">

<a name="pieces"></a>

## Vue d'ensemble des pièces

<img src="pictures/2025-HEMY_disassembled-01.jpg" width="720" alt="Toutes les pièces d'une monture HEMY v2, rangées par sous-ensemble">

[Ouvrir la photo en taille réelle](pictures/2025-HEMY_disassembled-01.jpg)

Chaque pièce porte une **référence**. C'est la même sur les [pages de commande](order/README.md), dans les noms des fichiers et dans ce guide : **A** pièces usinées, **B** pièces imprimées en 3D, **C** pièces du commerce, **PCB** cartes, **S** vis, écrous et rondelles, **E** petits composants à souder et pile, **T** outils. Il y a une image de chaque pièce usinée sur [sa page de commande](order/1-machining.md#parts-to-order).

Gardez ces documents ouverts pendant le montage :

- La **vue éclatée,** avec la référence et le nom des pièces principales : page 6 de [How it works (PDF)](how-it-works.pdf), en anglais.
- Pour voir où vont les vis : le [plan de 2025](../archive/v2.0-drawing-2025/HEMY2-MainDrawing_03.jpeg), aussi en [PDF](../archive/v2.0-drawing-2025/HEMY2-MainDrawing.pdf). Cherchez le numéro de la bulle dans sa liste : la référence est à côté. **Ses quantités, ses longueurs de vis et ses chiffres (15 kg, 5°/s) ne sont plus à jour :** suivez ce guide, et la limite de poids de l'[étape 18](#etape-18).
- Le [modèle 3D Onshape](https://cad.onshape.com/documents/5bb7abe94ccc1dfccd880b05/w/c4dcfbc560d188dfaca97350/e/5198383ed1b9d7f502f35102?renderMode=0&uiState=6808b73883ed3655f234ab55), que vous pouvez tourner et démonter à l'écran.

<a name="avant-de-commencer"></a>

## Avant de commencer

1. Comptez les pièces de chaque étape d'après son tableau.
2. Mettez dans des sachets séparés deux paires de vis qui se ressemblent : S06 et S14 (toutes deux M3x30), S05 et S11 (toutes deux M3x10).
3. Essayez chaque vis dans son trou avant d'assembler quoi que ce soit. La plupart des trous lisses sont dessinés exactement au diamètre de la vis : certains peuvent être trop justes. Agrandissez un trou trop juste à 2,2 mm (M2), 3,2 mm (M3), 4,3 mm (M4), 5,3 mm (M5) ou 6,4 mm (M6, mâchoires A10). Ne forcez pas la vis, et ne percez jamais un trou taraudé.
4. N'utilisez pas de vis plus longues que celles indiquées. Dans chaque cube d'angle, des vis entrent par deux ou trois côtés, et leurs bouts se touchent presque dans la CAO.
5. **Si une vis devient dure avant que sa tête touche le métal, ne forcez pas.** Retirez-la, raccourcissez-la de 0,5 mm et réessayez.
6. Mesurez l'arbre du frein (C08) : 5 x 40 mm. Une ancienne version de ce guide indiquait 45 mm. Le contrôle est à la fin de l'[étape 3](#etape-3).

Ce guide donne un couple de serrage pour les vis du châssis (tableau ci-dessous), de la platine, de la bride et de la plaque Vixen (étapes 12 et 17). Ces couples sont calculés, pas essayés. Serrez les autres à la main avec le petit bras de la clé, régulièrement et en croix.

<a name="vis-du-chassis"></a>

### Les 28 vis du châssis

Ces vis tiennent ensemble les deux châssis et les quatre plaques, par dix cubes d'angle. Elles se vissent toutes par l'extérieur. Si elles sont mal serrées, les assemblages peuvent glisser, et l'alignement polaire est à refaire. Vous les montez au fil des étapes : revenez à ce tableau à chaque fois.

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

**Ne dépassez jamais ces couples.** Les vis de la plaque supérieure se serrent moins, car elles n'ont que 3 mm (M4) et 2 mm (M3) de filetage dans leur cube. Partout, une M4 qui n'a que 3 mm de filetage dans son cube se serre à 0,7 N·m au plus.

**Sans tournevis dynamométrique,** mettez le bras court d'une clé Allen ordinaire dans la vis et poussez au bout du bras long :

| Clé | Pour 1,0 N·m | Pour 0,7 N·m | Pour 0,5 N·m | Pour 0,3 N·m |
|---|---|---|---|---|
| 2,5 mm, bras long de 56 mm | 1,8 kg | 1,3 kg | - | - |
| 2 mm, bras long de 50 mm | - | - | 1 kg | 0,6 kg |

Ces forces sont calculées. Appuyez d'abord du doigt sur une balance de cuisine pour les sentir. Dans l'autre sens, le bras long dans la vis, vous sentez seulement si une vis est desserrée.

Plus tard, vous [contrôlerez les 28 vis](#controle-vis) : à la fin de l'étape 16, après la première nuit, puis une fois par an.

---

## Axe AD

<a name="etape-1"></a>

### Étape 1 : Monter les poulies 70 dents sur les deux réducteurs

Faites-le dès maintenant pour les **deux** réducteurs. L'un sert à l'axe AD, l'autre à l'axe DEC. La poulie 70 dents est la poulie principale (A12).

| Réf. | Pièce | Qté |
|---|---|---|
| C06 | Réducteur harmonique ZXK17-100 | 2 |
| A12 | Poulie principale, 70 dents | 2 |
| S07 | Vis sans tête M3x3 à bout conique | 6 (3 par réducteur) |

**Outils :** T01 (clé Allen 1,5 mm à bout sphérique).

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP01-01.jpg" width="320" alt="Réducteur harmonique et sa poulie de 70 dents">
  <img src="pictures/2025-HEMY2-ASM-STEP01-02.jpg" width="320" alt="Vis sans tête visibles à l'intérieur de l'arbre creux du réducteur">
</p>

1. Retirez les trois vis sans tête d'origine de l'arbre creux du réducteur. Elles sont trop longues.
2. Mettez les trois vis M3x3 (S07) par l'**intérieur** de l'arbre, la pointe vers l'extérieur. Ne les laissez pas encore dépasser.
3. Regardez la poulie (A12). Un côté a un alésage large, l'autre un rebord plus étroit. Tournez le **côté large vers le réducteur**.
4. Enfoncez la poulie sur l'arbre jusqu'à ce que le rebord s'appuie sur le bout de l'arbre.
5. Serrez les trois vis sans tête peu à peu, l'une après l'autre. Elles poussent vers l'extérieur et bloquent la poulie par l'intérieur.
6. Tournez la poulie à la main. Elle doit tourner rond et ne pas frotter sur le couvercle du réducteur.
7. Recommencez avec le second réducteur.

<a name="etape-2"></a>

### Étape 2 : Monter le réducteur AD sur le châssis A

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

**Outils :** T19 (embout de 2,5 mm), T02, T06 (5,5 mm), une bande de papier.

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP02-01.jpg" width="320" alt="Réducteur sur le châssis A vu côté poulie, deux vis du réducteur entourées en bleu">
  <img src="pictures/2025-HEMY2-ASM-STEP02-02.jpg" width="320" alt="Châssis A vu côté sortie">
</p>

> [!IMPORTANT]
> Les quatre grosses vis noyées tiennent le réducteur lui-même assemblé. Ne les retirez jamais avant que le réducteur soit vissé au châssis, et ne retirez jamais que les deux vis entourées.

1. Vissez les deux cubes d'angle (C10) sur le bord lisse du châssis A, à l'opposé du bord à encoches. Mettez une vis M4x10 par cube, depuis l'extérieur, avec une **rondelle M4 de 0,8 mm** (S24) sous sa tête. Serrez à **1,0 N·m**.
   - Châssis commandé avant le 30 décembre 2026 ? La fraise a laissé arrondis les angles des logements carrés, et un cube peut ne pas descendre à plat. Reprenez ces angles avec une petite lime carrée.
2. Placez le réducteur dans le châssis, la poulie du même côté que les cubes.
3. Tournez le réducteur jusqu'à ce que ses quatre grosses vis noyées soient placées comme sur la photo de gauche. Elles sont à 90° l'une de l'autre : quatre positions sont donc équivalentes. Si le réducteur est décalé de 30°, le moteur ne se montera pas plus tard.
4. Centrez le réducteur. Le jeu autour de lui n'est que d'environ 0,25 mm. Glissez la même bande de papier pliée sur quatre côtés pour le répartir.
5. Mettez sept vis M3x30, **têtes à l'extérieur du châssis**. Mettez une rondelle puis un écrou côté poulie.
6. Laissez vides trois trous voisins du châssis. Ils servent à l'étape 4. Tenez le bord à encoches en haut, comme sur la photo de gauche :
   - les trois trous vides sont celui du bas au centre et les deux suivants à sa droite, en remontant ;
   - le trou situé au milieu du côté droit reçoit bien une vis.
7. Serrez les sept écrous en croix, puis retirez le papier.
8. Seulement maintenant, retirez les deux vis du réducteur entourées en bleu. Le support du moteur AD se vissera là à l'étape 4.

**Bon à savoir**

- **Pourquoi la rondelle (point 1) :** sans elle, le bout de la vis touche les vis qui entrent dans le même cube aux étapes 14 et 16.
- **Une vis de l'étape 14 ou 16 devient dure dans l'un de ces deux cubes avant que sa tête touche :** retirez cette M4x10 et raccourcissez-la de 0,5 mm.
- **Pourquoi pas de M4x8 :** la CAO en montre (S20), mais elles n'ont que 3 mm de prise. Une M4x10 avec sa rondelle en a environ 4 mm.

<a name="etape-3"></a>

### Étape 3 : Assembler le bloc frein

Le frein se ferme quand le courant est coupé et bloque l'axe AD par la courroie. Ce bloc comprend deux supports, trois entretoises, l'arbre et sa poulie, avec le frein par-dessus.

| Réf. | Pièce | Qté |
|---|---|---|
| C15 | Frein SWB-003 | 1 |
| A07 | Support de frein | 2 |
| C08 | Arbre de 5 mm de diamètre et 40 mm de long, avec un méplat | 1 |
| C05 | Roulement 625ZZ | 2 |
| S03 | Rondelle M5 | 2 |
| C01 | Poulie GT2, 16 dents, alésage 5 mm | 1 |
| C04 | Courroie GT2, 200 mm | 1 |
| C12 | Entretoise M3x19 mm, femelle-femelle | 3 |
| S05 | Vis à tête cylindrique M3x10 | 6 |
| S04 | Vis à tête cylindrique M2x10 | 3 |
| S01 | Rondelle M2 | 3 |
| S09 | Écrou bas M2 | 3 |

**Outils :** T07, T01, T03, T06 (4 mm), T09, T10, T12, T14, du carton et du papier d'aluminium.

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP03-03.jpg" width="240" alt="Arbre du frein assemblé sans sa courroie : deux supports verts, entretoises en laiton, poulie et moyeu carré">
  <img src="pictures/2025-HEMY2-ASM-STEP03-06.jpg" width="300" alt="Bloc frein terminé, avec la courroie en place">
  <img src="pictures/2025-HEMY2-ASM-STEP03-01.jpg" width="300" alt="Frein fixé à son support, vis et écrous M2 côté poulie">
</p>

Deux choses sur ces photos ne sont **pas** à copier : le sens des fils du frein (3.4, point 4) et l'arbre qui dépasse d'environ 2 mm (3.4, point 7).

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
5. Enfilez une gaine thermorétractable sur les deux fils du frein **ensemble**, depuis leurs bouts libres, jusqu'à la sortie du frein. La gaine fait 15 mm de long et 4 mm de diamètre intérieur avant chauffage. Si les bouts des fils ont des embouts qui ne passent pas, retirez-les et mettez-en des neufs ensuite.
6. Couvrez le frein avec du carton et du papier d'aluminium. Chauffez peu, l'air chaud tourné à l'opposé du frein. Arrêtez dès que la gaine serre les fils. Le frein doit rester à peine tiède, et rien ne doit entrer dans la fente du disque.
7. Pliez les fils à l'opposé de cette fente.

**Bon à savoir :** les fils sortent juste à côté de la fente où tourne le disque du frein. La gaine les protège.

#### 3.2 Préparer l'arbre

Le moyeu carré relie l'arbre au frein. Il y a deux façons de le monter :

| Choix | Que faire | Remarques |
|---|---|---|
| **Moyeu d'origine**, tenu par sa vis de pression (conseillé, comme sur les photos) | Approfondissez le méplat de 0,5 mm par meulage, sur toute la longueur de l'arbre. Le moyeu demande 4,0 mm entre le méplat et le côté opposé. L'arbre est vendu avec 4,5 mm. | La vis de pression empêche le moyeu de glisser. |
| **Accouplement A13** | Utilisez l'arbre tel que livré. Mettez une entretoise de 2,5 mm (jamais plus de 3 mm) entre le roulement et A13, et du frein-filet. | A13 n'a pas de vis de pression et peut glisser jusqu'à ce que le frein ne tienne plus. Personne n'a essayé ce choix. L'entretoise n'est pas dans les listes de commande. |

Meulez peu à la fois et essayez souvent le moyeu. Enlevez les bavures et essuyez l'arbre.

#### 3.3 Assembler l'arbre et les supports

> [!NOTE]
> La courroie est une boucle fermée. Si vous l'oubliez au point 2, vous devrez rouvrir le bloc.

1. Vissez les trois entretoises (C12) sur un support (A07) avec trois vis M3x10 (S05). Le logement rond du roulement doit être du côté des entretoises.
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

3. Vérifiez le sens de la poulie. Ses dents sont du côté du support qui se posera sur le réducteur (le support inférieur). Ses vis sans tête sont du côté du frein.
4. Vissez le second support sur les entretoises avec les trois autres vis M3x10.
5. Faites glisser l'arbre jusqu'à ce que son bout soit juste en retrait dans le support inférieur. Il ne doit pas dépasser en dessous, sinon il touchera le réducteur.
6. Serrez les vis sans tête de la poulie, dont une sur le méplat de l'arbre. Mettez du frein-filet.
7. Tournez l'arbre. Il doit tourner librement, presque sans jeu axial.

#### 3.4 Monter le moyeu et le frein

1. Enfilez le moyeu sur le bout long de l'arbre, aussi près que possible du support sans le toucher (1 mm au plus).
2. Serrez la vis de pression du moyeu sur le méplat, avec du frein-filet.
3. Placez le frein sur l'arbre et engagez le trou carré de son disque sur le moyeu.
4. Tournez le frein pour que ses deux fils sortent à côté du coin du support qui n'a **pas d'entretoise**. Une seule des trois positions convient. Sur la monture, les fils sortent alors **du côté du châssis B**. Les photos montrent une autre position : ne la copiez pas.
5. Passez les trois vis M2x10 dans le support. Mettez sur chacune une rondelle M2 et un écrou M2, côté poulie.
6. Vérifiez que le moyeu est bien engagé dans le disque, puis tournez la poulie à la main. Vous devez sentir une résistance nette, car le frein est fermé sans courant.
7. Regardez l'arrière du frein. L'arbre ne doit **pas dépasser** : dans la CAO, il s'arrête juste en retrait. Raccourcissez-le si nécessaire.

**Bon à savoir :** le moteur DEC passe à seulement 0,5 mm environ derrière le frein (calculé avec la courroie de 166 mm). Un arbre qui dépasse le toucherait.

<a name="etape-4"></a>

### Étape 4 : Monter le moteur AD, le bloc frein et la courroie

C'est l'étape la plus délicate. Prenez votre temps.

| Réf. | Pièce | Qté |
|---|---|---|
| C07 | Moteur NEMA 17 (17HM15-0904S) | 1 |
| C02 | Poulie GT2, 20 dents, alésage 5 mm | 1 |
| C11 | Entretoise M3x21 mm, mâle-femelle | 3 |
| A08 | Support moteur | 1 |
| S12 | Vis à tête bombée M3x12 | 3 |
| S13 | Vis à tête bombée M3x16 | 2 |
| S15 | Vis à tête bombée M3x35 | 3 |
| S02 | Rondelle M3 | 5 (2 sous les têtes des M3x35 du frein, 1 sous l'écrou de la troisième M3x35, 2 sous les têtes des M3x16) |
| S10 | Écrou bas M3 | 3 |
| | Bloc frein avec sa courroie, de l'étape 3 | 1 |

**Outils :** T02, T06 (5,5 mm), T09, T10, T14, T18.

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

Les photos diffèrent du texte sur trois points. Suivez le texte :

- la première photo montre le bloc frein encore ouvert. Le vôtre est déjà fermé, avec la courroie à l'intérieur ;
- les photos montrent des vis M3x16 à tête cylindrique. Prenez des têtes bombées : l'une de ces vis est sous le moteur, où seule une clé de 2 mm à bras court passe ;
- les photos montrent les rondelles des deux vis du frein (M3x35) sous les écrous. Mettez-les sous les têtes, comme au point 10.

**Préparer le moteur**

1. Enfilez la poulie 20 dents (C02) sur l'arbre du moteur, ses vis sans tête côté moteur et ses dents au bout de l'arbre. Laissez environ 2,5 mm entre la face du moteur et la poulie.
   - Retirez une vis sans tête, tournez son trou vers le méplat de l'arbre et regardez dedans : le méplat doit remplir le trou.
   - Sinon, retirez la poulie et allongez le méplat à la lime fine, jusqu'à 4,5 mm de la face du moteur et pas plus profond qu'il ne l'est déjà. Gardez l'arbre vers le bas et le roulement protégé, pour qu'aucune limaille n'entre.
   - Remettez la vis sans tête et serrez légèrement les vis sans tête pour l'instant.
2. Présentez le support moteur (A08) au-dessus du moteur pour voir quel coin du moteur reste libre. C'est celui du côté de la grande découpe courbe.
   - Le câble du moteur doit sortir du côté du trou rond et de la lumière courte, comme sur la photo du support vissé sur le moteur.
   - Sur la monture, le câble du moteur AD sort alors **du côté du moteur DEC**, et jamais vers la plaque inférieure.
3. Vissez les trois entretoises (C11) dans les trois autres coins. Leur filetage mâle doit mesurer environ 4 mm. Si une entretoise s'arrête avant de toucher le moteur, le filetage est trop long : raccourcissez-le, ne forcez pas.
4. Passez la courroie du bloc frein sur la poulie du moteur. Les deux brins de la courroie doivent sortir par le coin libre. À partir de maintenant, le moteur et le bloc frein sont liés : manipulez-les ensemble.
5. Vissez le support moteur sur les entretoises avec trois vis M3x12. Les têtes doivent rentrer entièrement dans leurs logements, car ce côté s'appuie sur le réducteur.

**Monter le moteur et le bloc frein**

6. Repérez les trois points de fixation du support moteur : un trou rond, une lumière courte juste à côté, et une lumière longue à l'autre bout.
7. Posez le moteur sur le réducteur. Passez en même temps la courroie sur la poulie 70 dents.
8. Mettez une vis M3x16 avec une rondelle dans le **trou rond**, jusque dans le trou du réducteur entouré en bas sur la photo de gauche de l'étape 2. Serrez juste assez pour que le moteur puisse pivoter autour.
9. Posez le bloc frein sur le réducteur, au-dessus des deux trous libres situés à droite du trou du bas au centre, sur la même photo.
10. Depuis l'extérieur du châssis, passez deux vis M3x35 à travers le châssis, le réducteur et le support de frein inférieur. Pour ces deux vis, mettez la rondelle **sous la tête, à l'extérieur du châssis**, et l'écrou directement sur le support, à l'intérieur du bloc frein. Serrez-les. Le frein ne bouge plus ensuite.
11. Passez la troisième vis M3x35 à travers le châssis, le réducteur (trou du bas au centre) et la **lumière courte** du support moteur. Mettez une rondelle et un écrou. Ne les serrez pas.
12. Mettez la seconde vis M3x16 avec une rondelle dans la **lumière longue**, jusque dans l'autre trou entouré. Ne la serrez pas.

**Placer et tendre la courroie**

13. Vérifiez que la courroie passe autour des trois poulies : 70 dents, moteur et frein. Toutes les trois sont à l'intérieur de la boucle, comme sur la photo avec la courroie.
14. Vérifiez que la courroie est à la même hauteur sur les trois poulies. Si nécessaire, déplacez la poulie du moteur. Serrez ensuite ses vis sans tête, dont une sur le méplat de l'arbre. Mettez du frein-filet.
15. Faites pivoter le moteur vers l'extérieur pour tendre la courroie. Serrez les deux fixations des lumières, puis la vis de pivot.
16. Contrôlez la tension comme indiqué ci-dessous.
17. Tournez la poulie 70 dents à la main sur un tour complet. Il doit rester au moins **0,8 mm** entre le bord de la courroie et le bout des deux vis M3x35 du frein. Utilisez une cale d'épaisseur, ou huit feuilles de papier ordinaire (environ 0,1 mm chacune). S'il y a moins, raccourcissez ces deux vis de 0,5 mm au plus, l'une après l'autre.

**Quelle tension donner à la courroie ?** Aucune valeur n'a encore été mesurée sur HEMY : le chiffre en newtons est à confirmer. En attendant, faites ces contrôles :

- Les brins droits de la courroie ne pendent pas.
- Bloquez la poulie du moteur et essayez de tourner la poulie 70 dents à la main. La courroie ne doit pas sauter de dent.
- La courroie n'est pas plus tendue que cela. Trop de tension charge le roulement du moteur et fait siffler la courroie.

**Bon à savoir :** la courroie passe juste au-dessus du bout des deux vis M3x35 du frein. C'est pourquoi leurs rondelles vont sous les têtes (point 10) et pourquoi vous mesurez l'espace (point 17). Cette courroie porte aussi le frein.

L'axe AD est maintenant complet. Le plus dur est fait !

---

## Axe DEC

<a name="etape-5"></a>

### Étape 5 : Contrôler le réducteur DEC

Aucune pièce nouvelle ici, seulement un feutre pour les repères.

1. Prenez le second réducteur de l'étape 1. Vérifiez que sa poulie 70 dents est bien en butée et que ses trois vis sans tête sont serrées.
2. Faites un repère sur la poulie, un sur la couronne de sortie et un sur le corps.
3. Tournez la poulie à la main et comptez ses tours jusqu'à ce que la sortie ait fait exactement un tour. Notez le nombre.

| Vous comptez | Que faire |
|---|---|
| **100 tours** | Rien. Le firmware attend 100 |
| **101 tours** | Changez deux valeurs de `Config.h` avant de flasher le firmware à l'étape 15.3 : voir ci-dessous |

**Si vous comptez 101 tours :**

1. Dans `Config.h`, mettez `AXIS1_STEPS_PER_DEGREE` et `AXIS2_STEPS_PER_DEGREE` à `25137.778`, à la place de `24888.889`. Les deux axes ont le même réducteur.
2. Ne changez pas `PEC_STEPS_PER_WORM_ROTATION`.
3. Après avoir flashé, [envoyez](../firmware/settings.md#send-a-command) `:GXE4#` et `:GXE5#`. Les deux doivent répondre `25138#`. Si l'ancienne valeur (24889) est encore là, envoyez `:SXAC,1#`, puis `:ERESET#`, et redemandez.

**Bon à savoir :** ne sautez pas ce comptage. C'est facile maintenant, car rien d'autre n'est relié à la poulie. Les notes de l'auteur jugent le rapport de 101 très probable, à cause de la façon dont le réducteur est monté. Avec 101 tours et les valeurs prévues pour 100, les étoiles dérivent en AD d'environ 9 minutes d'arc par heure, et un goto de 90° est faux de 0,89° (calculé).

<a name="etape-6"></a>

### Étape 6 : Monter les cubes d'angle sur le châssis B

| Réf. | Pièce | Qté |
|---|---|---|
| A02 | Châssis principal B | 1 |
| C10 | Cube d'angle 12x12x12, M4 | 6 |
| S18 | Vis à tête bombée M4x10 | 6 |

**Outils :** T19 (embout de 2,5 mm).

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP06-01.jpg" width="320" alt="Extérieur du châssis B avec six vis M4">
  <img src="pictures/2025-HEMY2-ASM-STEP06-02.jpg" width="320" alt="Intérieur du châssis B avec six cubes d'angle">
</p>

1. Placez quatre cubes le long d'un bord et deux dans les coins opposés, sur la face intérieure.
2. Fixez chaque cube avec une vis M4x10, depuis l'extérieur. Pas de rondelle ici.
3. Alignez les cubes avec les bords du châssis, puis serrez à **1,0 N·m**. Ensuite, la platine cachera ces six vis.

<a name="etape-7"></a>

### Étape 7 : Monter le réducteur DEC sur le châssis B

| Réf. | Pièce | Qté |
|---|---|---|
| | Châssis B avec ses cubes, de l'étape 6 | 1 |
| C06 + A12 | Second réducteur avec sa poulie | 1 |
| S14 | Vis à tête bombée M3x30 | 9 |
| S02 | Rondelle M3 | 9 |
| S10 | Écrou bas M3 | 9 |

**Outils :** T02, T06 (5,5 mm), quatre bandes de papier pliées.

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP07-01.jpg" width="320" alt="Réducteur posé dans le châssis B avant le vissage">
  <img src="pictures/2025-HEMY2-ASM-STEP07-02-blue.jpg" width="320" alt="Réducteur fixé par neuf vis, deux vis du réducteur entourées en bleu">
</p>

1. Placez le réducteur dans le châssis, la poulie du même côté que les cubes.
2. Tournez-le jusqu'à ce que ses quatre vis noyées soient placées comme sur la photo de droite, les quatre cubes en haut.
3. Centrez-le avec quatre bandes de papier pliées, comme à l'étape 2.
4. Mettez neuf vis M3x30 depuis l'extérieur. Mettez une rondelle et un écrou sur chacune, côté poulie.
5. Laissez un trou du châssis vide : avec les quatre cubes en haut, c'est celui du bas au centre. Il sert à l'étape 9.
6. Serrez les neuf écrous en croix, puis retirez le papier.
7. Seulement maintenant, retirez les deux vis du réducteur entourées en bleu.

<a name="etape-8"></a>

### Étape 8 : Préparer le moteur DEC

| Réf. | Pièce | Qté |
|---|---|---|
| C07 | Moteur NEMA 17 (17HM15-0904S) | 1 |
| C02 | Poulie GT2, 20 dents, alésage 5 mm | 1 |
| C11 | Entretoise M3x21 mm, mâle-femelle | 3 |
| A08 | Support moteur | 1 |
| S12 | Vis à tête bombée M3x12 | 3 |
| C03 | Courroie GT2, 166 mm | 1 |

**Outils :** T02, T09, T10.

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP04-05.jpg" width="320" alt="Moteur, poulie, courroie, entretoises et support moteur">
  <img src="pictures/2025-HEMY2-ASM-STEP04-06.jpg" width="320" alt="Support moteur vissé sur le moteur, avec la courroie autour de la poulie">
</p>

1. Montez la poulie 20 dents et les trois entretoises exactement comme pour le moteur AD (étape 4, points 1 à 3). Contrôlez aussi le méplat de l'arbre. Le câble sort du même côté du support : sur la monture, il part alors **du côté du moteur AD**, et jamais vers la plaque inférieure.
2. Passez la courroie de 166 mm sur la poulie du moteur. Les deux brins de la courroie doivent sortir par le coin libre du moteur.
3. Vissez le support moteur sur les entretoises avec trois vis M3x12. Les têtes doivent rentrer entièrement dans leurs logements.

<a name="etape-9"></a>

### Étape 9 : Monter le moteur DEC et tendre la courroie

| Réf. | Pièce | Qté |
|---|---|---|
| | Moteur DEC avec son support, de l'étape 8 | 1 |
| S13 | Vis à tête bombée M3x16 | 2 |
| S15 | Vis à tête bombée M3x35 | 1 |
| S02 | Rondelle M3 | 3 (1 sous l'écrou, 2 sous les têtes des M3x16) |
| S10 | Écrou bas M3 | 1 |

**Outils :** T02, T06 (5,5 mm), T14.

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP09-01.jpg" width="280" alt="Courroie autour de la poulie 70 dents de l'axe DEC">
  <img src="pictures/2025-HEMY2-ASM-STEP09-02.jpg" width="280" alt="Moteur DEC monté sur le réducteur, vu de dessus">
  <img src="pictures/2025-HEMY2-ASM-STEP09-03.jpg" width="340" alt="Les trois points de fixation du support moteur DEC">
</p>

1. Posez le moteur sur le réducteur et passez la courroie sur la poulie 70 dents.
2. Mettez une vis M3x16 avec une rondelle dans le trou rond, jusque dans le trou du réducteur entouré en bas sur la photo de droite de l'étape 7. Ne la serrez pas trop : le moteur doit pouvoir pivoter.
3. Passez la vis M3x35 depuis l'extérieur, à travers le châssis, le réducteur et la lumière courte. Mettez une rondelle et un écrou. Ne les serrez pas.
4. Mettez la seconde vis M3x16 avec une rondelle dans la lumière longue, jusque dans l'autre trou entouré.
5. Alignez les poulies, puis serrez les vis sans tête de la poulie du moteur avec du frein-filet.
6. Faites pivoter le moteur vers l'extérieur pour tendre la courroie, puis serrez les trois fixations.
7. Contrôlez la tension comme à l'étape 4.
8. Tournez la poulie 70 dents à la main sur plusieurs tours. La courroie doit rester centrée sur les deux poulies.

**Bon à savoir :** avec une courroie de 166 mm, le moteur est environ 1,3 mm plus près de la poulie 70 dents que dans le modèle 3D. C'est normal, mais cela rapproche aussi le moteur du frein. Vous contrôlerez cet espace à l'étape 10.

L'axe DEC est maintenant complet.

---

## Châssis et platine

<a name="etape-10"></a>

### Étape 10 : Assembler les deux axes

| Réf. | Pièce | Qté |
|---|---|---|
| | Ensemble AD, de l'étape 4 | 1 |
| | Ensemble DEC, de l'étape 9 | 1 |
| S18 | Vis à tête bombée M4x10 | 4 |
| S24 | Rondelle M4 de 0,8 mm | 4 |

**Outils :** T03.

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP10-01.jpg" width="280" alt="Sous-ensembles AD et DEC côte à côte avant l'assemblage">
  <img src="pictures/2025-HEMY2-ASM-STEP10-02.jpg" width="280" alt="Cubes du châssis B posés sur le bord à encoches du châssis A">
  <img src="pictures/2025-HEMY2-ASM-STEP10-03.jpg" width="280" alt="Châssis A vissé sur les quatre cubes">
</p>

1. Dressez le châssis B à 90° du châssis A, ses quatre cubes sur le bord à encoches du châssis A. Les deux moteurs sont à l'intérieur de l'angle, et le moteur DEC passe au-dessus du frein.
2. Assurez-vous qu'aucun fil n'est pincé entre les châssis.
3. Mettez les quatre vis M4x10 depuis l'extérieur du châssis A, deux de chaque côté, chacune avec une **rondelle M4 de 0,8 mm** (S24) sous sa tête. N'utilisez pas de vis M4x8 ici : ces quatre vis tiennent les deux axes ensemble. Si une vis devient dure avant que sa tête touche, raccourcissez-la de 0,5 mm.
4. Ne serrez pas complètement les quatre vis. Vous les serrerez à l'étape 14.
5. Contrôlez l'espace entre le moteur DEC et l'arrière du frein. Il est faible : environ 0,5 mm d'après le calcul. Rien ne doit se toucher, car l'arbre du frein tourne. Si quelque chose touche, vérifiez d'abord que l'arbre du frein ne dépasse pas (étape 3.4).

<a name="etape-11"></a>

### Étape 11 : Monter la carte de la platine et passer ses câbles

La carte de la platine amène l'alimentation et l'USB jusqu'au télescope. Elle est **facultative et encore expérimentale**. Si vous ne l'utilisez pas, montez seulement le capot (point 4) et passez à l'étape 12.

| Réf. | Pièce | Qté |
|---|---|---|
| A09 | Platine (Vixen et Losmandy) | 1 |
| PCB07 | Carte de la platine, alimentation et USB (facultative, expérimentale) | 1 |
| PCB09 | Adaptateur USB, à l'autre bout du câble USB (facultatif) | 1 |
| B01 | Capot de la carte de la platine, imprimé en 3D | 1 |
| S11 | Vis à tête bombée M3x10 | 2 |

**Outils :** T02. Pour les câbles : T12, T13.

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP11-01.jpg" width="320" alt="Platine, capot, mâchoires et câbles de la carte de la platine">
  <img src="pictures/2025-HEMY2-ASM-STEP11-02.jpg" width="320" alt="Câbles de la platine passant dans l'arbre creux DEC">
</p>

> [!WARNING]
> L'arbre creux tourne 100 fois plus vite que l'axe DEC. Un câble qui frotte dessus finira par s'user, et la ligne 12 V de la platine n'a pas de fusible. Mettez les câbles dans une gaine tressée et ajoutez un fusible de 3 A sur la ligne de la platine, comme indiqué dans le [guide de câblage](wiring.md#saddle-harness).

1. Soudez et contrôlez d'abord les câbles de la carte. Suivez le [guide de câblage](wiring.md#saddle-harness).
2. Placez la carte dans son logement, les connecteurs vers l'ouverture latérale.
3. Placez les câbles dans la rainure qui mène au centre de la platine.
4. Montez le capot (B01) avec les deux vis M3. Les deux trous de A09 sont taraudés. Serrez doucement : le capot est en plastique.
5. Passez les bouts libres des câbles dans l'arbre creux DEC, de l'extérieur vers l'intérieur du boîtier. L'ouverture fait 19 mm dans la CAO : passez les connecteurs un par un.

**USB : une seule prise.** La prise de la platine et celle de la carte principale partagent les mêmes fils : une seule peut fonctionner à la fois. Une fois le câble de la platine branché sur la carte principale, la prise de la carte principale ne fonctionne plus.

<a name="etape-12"></a>

### Étape 12 : Visser la platine sur le réducteur DEC

| Réf. | Pièce | Qté |
|---|---|---|
| S06 | Vis à tête cylindrique M3x30, classe 12.9 | 9 |
| | Platine, de l'étape 11 | 1 |

**Outils :** T05 (embout long de 2,5 mm), T10, T14.

<img src="pictures/2025-HEMY2-ASM-STEP12-01.jpg" width="320" alt="Platine vissée sur le réducteur DEC ; cette ancienne version a six vis">

> [!WARNING]
> Cette liaison porte le télescope. **Mettez neuf vis, de classe 12.9.** La version actuelle de A09 a 11 trous ([plan](drawings/A09%20Saddle.pdf)), mais deux d'entre eux au moins tombent toujours en face d'une vis noyée du réducteur. Laissez ces deux trous vides. **Ne retirez jamais une vis noyée pour faire de la place :** ces quatre vis tiennent le réducteur assemblé. La platine de la photo est une version antérieure, qui a 6 trous.

1. Regardez la couronne de sortie du réducteur. Elle a 20 positions sur un cercle : 16 trous taraudés libres et les quatre vis noyées.
   - Pour tourner la couronne, tournez la poulie 70 dents à la main, depuis l'intérieur du boîtier. Cinq tours de poulie font avancer la couronne d'un trou.
   - Mesurez de combien l'arbre creux dépasse de la face de cette couronne : 8,5 mm attendus. **Au-dessus de 8,8 mm, ne montez pas la platine :** l'arbre tournerait trop près du fond de son logement.
2. Présentez la platine contre la couronne, la rainure du télescope parallèle à l'axe AD. C'est la position home : à partir de là, les câbles se tordent autant dans un sens que dans l'autre. La platine peut se monter dans les deux sens : la CAO et les photos montrent des sens opposés.
3. Comptez les trous de la platine qui tombent en face d'un trou libre. Il en faut **neuf**. Si vous n'en comptez que huit, tournez la couronne d'un trou et recomptez.
4. Tirez doucement les câbles à travers l'arbre pendant que vous approchez la platine du réducteur. Les câbles doivent rester dans leur rainure : dans la CAO, l'arbre s'arrête à seulement 0,5 mm du fond du logement de la platine.
5. Engagez les neuf vis à la main avant d'en serrer une seule. Si une vis n'entre pas, ne forcez pas : elle est sans doute en face d'une vis noyée.
6. Ressortez les vis une par une, mettez du frein-filet et remettez-les.
7. Serrez-les en croix, en deux passes, à **1,8 N·m**. Cette valeur est calculée pour des vis de classe 12.9. Elle n'a pas été essayée sur une monture.
8. Repérez chaque vis serrée par un trait de peinture, sur la tête et sur la pièce. Vous verrez tout de suite si l'une d'elles tourne.
9. Tournez l'axe DEC à la main. Les câbles ne doivent pas être entraînés par l'arbre.

<a name="etape-13"></a>

### Étape 13 : Monter les mâchoires

| Réf. | Pièce | Qté |
|---|---|---|
| A10 | Mâchoire de la platine | 2 |
| C20 | Molette avec vis M6x40, diamètre de la molette de 25 à 28 mm | 2 |
| C22 | Ressort, 8 mm de diamètre extérieur, 25 mm de long | 2 |
| S22 | Rondelle en laiton pour M6 (visible sur la photo, dimensions à confirmer) | 2 |

**Outils :** T10.

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP13-01.jpg" width="320" alt="Molette, rondelle, mâchoire et ressort dans le bon ordre">
  <img src="pictures/2025-HEMY2-ASM-STEP13-02.jpg" width="320" alt="Les deux mâchoires montées dans la platine">
</p>

1. Enfilez une rondelle sur la vis de la molette. Passez ensuite la vis dans la mâchoire, par sa face ronde et plate.
2. Enfilez le ressort sur le bout de la vis. Il se loge dans le creux de la mâchoire.
3. Poussez la mâchoire dans son trou rond de la platine, le mors vers la rainure du télescope, et vissez la molette.
4. Recommencez avec la seconde mâchoire.
5. Serrez et desserrez les deux molettes. Les ressorts doivent repousser les mâchoires et les ouvrir.
6. Faites faire un tour complet à l'axe DEC, à la main. Les molettes ne doivent pas toucher les têtes de vis du châssis B. L'espace est faible, et une molette de plus de 28 mm le réduit encore.
7. Mesurez la queue d'aronde de votre télescope. Une queue d'aronde Vixen doit avoir au moins 15 mm d'épaisseur. Sinon, gardez les colliers du tube hors de la platine, à plus de 50 mm de son centre. Une feuille de papier doit passer entre les colliers et les mors.

<a name="etape-14"></a>

### Étape 14 : Monter la plaque latérale B et mettre le châssis d'équerre

| Réf. | Pièce | Qté |
|---|---|---|
| A04 | Plaque latérale B | 1 |
| S19 | Vis à tête bombée M4x6 | 3 |

**Outils :** T03, T19 (embout de 2,5 mm).

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP14-01.jpg" width="320" alt="Plaque latérale B vue de l'extérieur">
  <img src="pictures/2025-HEMY2-ASM-STEP14-02.jpg" width="320" alt="Intérieur du boîtier avec la plaque latérale B montée côté frein">
</p>

1. Placez la plaque latérale B **côté frein**. Les creux de ses coins s'emboîtent sur les cubes.
2. Mettez les trois vis M4x6 et serrez-les légèrement. Si celle qui entre dans un cube du châssis A devient dure avant que sa tête touche, voir l'[étape 2](#etape-2), « Bon à savoir ». Le quatrième trou est plus petit (M3). Il sert à l'étape 16.
3. Vérifiez que les deux châssis sont d'équerre contre la plaque.
4. Serrez à **1,0 N·m** les quatre vis non serrées de l'étape 10, puis les trois vis de la plaque.

---

## Électronique et fermeture

<a name="etape-15"></a>

### Étape 15 : Monter l'électronique, la câbler et l'essayer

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
| C16 | Câble U.FL vers SMA, pour le Wi-Fi (facultatif) | 1 |
| C19 | Antenne Wi-Fi (facultative) | 1 |
| C13 | Entretoise M3x8 mm, femelle-femelle | 3 |
| C23 | Entretoise M3x11 mm, mâle-femelle, filetage mâle de 6 mm, seulement pour l'adaptateur USB PCB09 (facultatif) | 1 |
| S17 | Vis à tête bombée M3x6 | 5 (3 côté plaque, 2 pour la carte) |
| PCB01 | Carte principale, sans ses modules | 1 |
| E10 | Pile rechargeable ML1220 | 1 |
| PCB04 | Teensy MicroMod, monté en 15.2 | 1 |
| PCB06 | Driver TMC5160, monté en 15.2 | 2 |
| PCB05 | Carte du frein, montée en 15.2 | 1 |
| PCB02 | Module Wi-Fi, monté en 15.2 (facultatif) | 1 |

**Outils :** T02, T06 (5,5 et 8 mm), T08, T10, T12, T13, T15, T17, T19 (embout de 2 mm).

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP15-01.jpg" width="320" alt="Intérieur de la plaque supérieure : carte principale, antenne GPS, câble Wi-Fi et un cube d'angle">
  <img src="pictures/2025-HEMY2-ASM-STEP15-02.jpg" width="320" alt="Bord de la carte principale : interrupteur, prise d'alimentation, prise ronde de 3,5 mm et USB-C">
</p>
<p>
  <img src="pictures/2025-HEMY2-ASM-STEP15-03.jpg" width="320" alt="Plaque supérieure vue de côté, avec l'antenne Wi-Fi">
  <img src="pictures/2025-HEMY2-ASM-STEP15-04.jpg" width="320" alt="Extérieur de la plaque supérieure avec le capot GPS et l'antenne Wi-Fi">
</p>

#### 15.1 Préparer la plaque supérieure

1. Montez d'abord la poignée, tant que ses vis sont faciles d'accès. Utilisez les vis et les rondelles livrées avec elle, depuis l'intérieur de la plaque. Les trous de la plaque font 4 mm : les vis M5 dessinées dans la CAO ne passent pas.
2. Fixez les deux petits cubes (C09) dans les deux coins du côté des connecteurs, avec une vis M3x5 chacun, depuis l'extérieur. Serrez à **0,3 N·m au plus** : ces deux vis n'ont que 2 mm de filetage dans le cube.
3. Placez l'antenne GPS dans l'ouverture de la plaque, la face plate en céramique vers l'extérieur. Mettez le capot (B02) à l'extérieur et le support (B03) à l'intérieur. Fixez-les ensemble avec les deux vis M3x10 depuis l'extérieur et les deux écrous à l'intérieur.
4. **Seulement avec le Wi-Fi :** montez l'antenne, puis l'embase adhésive de son câble.
   - Passez la prise ronde du câble (C16) dans son trou et serrez son écrou. Vissez l'antenne depuis l'extérieur. Les deux connecteurs sont en [SMA ordinaire, pas en RP-SMA](order/4-shopping.md#the-antenna-pair).
   - Orientez l'antenne **le long de la poignée, vers le capot GPS**, jamais vers la platine : les molettes la toucheraient quand l'axe DEC tourne.
   - Prenez une embase adhésive de 12 x 12 mm au plus, et de 5 mm de haut au plus avec son collier. Collez-la à l'intérieur de la plaque, tant que la plaque est vide.
   - Le centre de l'embase est à **12 mm** (11 à 13) du bord de la plaque du côté du châssis B, et à environ 18 mm de l'axe de cette prise, vers l'antenne GPS. Les 3 premiers millimètres de la plaque reposent sur le châssis B : plus près du bord, l'embase empêcherait la plaque de se fermer.
   - Dégraissez le métal, puis appuyez pendant 30 s.
5. Fixez les trois entretoises (C13) sur la plaque avec trois vis M3x6, depuis l'extérieur.
6. Préparez maintenant la carte principale, car certains endroits ne seront plus accessibles ensuite :
   - Vérifiez que les [composants à souder](order/3-boards.md#parts-to-solder-on-the-boards) sont en place : interrupteur, prise d'alimentation, borniers et supports.
   - Reliez par une goutte de soudure les broches 3 et 4 de la puce mémoire U11. Cette puce est sous le Teensy : voir [où elle est, et quelles broches](wiring.md#fit-the-modules), point 1. La raison est dans les [défauts connus des cartes](wiring.md#known-issues-of-the-boards).
   - Mettez la pile **rechargeable ML1220** (E10) dans son support, au dos de la carte. N'utilisez jamais de CR1220.
7. Posez la carte principale sur les entretoises, ses connecteurs vers le bord situé entre les deux cubes. Fixez ses deux coins avec deux vis M3x6. La troisième entretoise est sous le bord du Teensy : sa vis se monte en 15.2.
8. **Seulement avec la carte de la platine :** préparez la place de son adaptateur USB (PCB09).
   - Retirez la vis M3x6 du coin situé près du bornier du moteur DEC. Gardez-la : elle tient l'adaptateur à l'étape 16.
   - Branchez l'adaptateur dans sa prise U13, entre les deux borniers des moteurs (voir le [guide de câblage](wiring.md#main-board-connectors)), son trou de vis au-dessus de ce coin.
   - Mesurez l'espace entre les deux cartes à ce coin : 11,2 mm attendus. Débranchez l'adaptateur.
   - Montez l'**entretoise M3 de 11 mm** (C23) à la place de la vis. Si votre mesure est différente, prenez une entretoise de la bonne longueur.

**Bon à savoir :** les photos montrent aussi des rondelles et des écrous ou de courtes entretoises sur la carte principale. Ils ne sont pas dans la CAO : la fixation exacte est à confirmer.

#### 15.2 Câbler la monture

Faites le câblage alimentation débranchée. Le détail de chaque branchement est dans le [guide de câblage](wiring.md).

1. Branchez les deux moteurs sur la carte principale. Laissez les modules de côté pour l'instant (Teensy, drivers, carte du frein, Wi-Fi).
2. **Seulement avec la prise 12 V de la bride (PCB08, étape 17) :** passez son câble dans l'arbre creux AD maintenant.
3. Préparez votre [alimentation](wiring.md#power-supply) : un fusible de 5 A sur son fil +, tension et polarité contrôlées. Faites ensuite les parties 1 et 2 des [contrôles avant la première mise sous tension](wiring.md#checks-before-the-first-power-up). Elles se font sans les modules.
4. Débranchez l'alimentation, puis [montez les modules](wiring.md#fit-the-modules) : le Teensy avec une vis **M3x5** (M3x6 si vous mettez un collier de câble sous sa tête), les deux drivers (lisez d'abord leur version) et la carte du frein. **Un driver monté à l'envers est détruit à la mise sous tension : vérifiez son sens deux fois.**
5. Branchez les deux fils du frein sur la carte du frein.
   - Dès la sortie du frein, repliez-les vers le moteur AD, à l'opposé de la fente du disque. Leur gaine (étape 3.1) doit rester contre le frein.
   - Montez-les jusqu'à la carte du frein par l'espace entre les deux moteurs, côte à côte et sans les croiser. D'après le calcul, cet espace ne fait qu'un peu plus de 2 mm au plus étroit.
   - Ne laissez aucune boucle du côté de la grande poulie DEC : elle n'est qu'à environ 3 cm dans le modèle 3D. Maintenez les fils avec un collier plastique fin.
   - Tournez la poulie 70 dents de DEC à la main sur un tour complet : elle ne doit pas toucher les fils. Le passage exact est à confirmer sur une monture.
6. Branchez les antennes, dans cet ordre (sans Wi-Fi, seulement la première) :
   - l'antenne GPS **avant** le module Wi-Fi (PCB02) : la prise GPS est sous ce module ;
   - le module Wi-Fi. [Flashez-le d'abord](../firmware/README.fr.md#module-wi-fi) ;
   - le câble de l'antenne Wi-Fi (C16), sur le module.

   Attachez ce dernier câble sous la plaque supérieure : libre, il peut tomber sur la courroie DEC. Les photos le montrent libre : ne copiez pas ce point.
   - Chemin : de la prise de l'antenne à l'embase, puis le long du bord du côté du châssis B. Ensuite par-dessus le support GPS (B03), dans sa moitié **du côté de la plaque latérale A**. Puis entre les deux borniers des moteurs, entre les deux drivers sans les toucher, et par-dessus le Teensy jusqu'au module Wi-Fi. L'adaptateur USB (PCB09) doit pouvoir se brancher à côté du câble, sans le coincer.
   - Fermez un collier de 2,5 x 100 mm sur l'embase. Ce chemin demande 122 à 130 mm de câble et passe à 19 mm ou plus de la courroie DEC (calculé).
   - Ne passez jamais sur l'autre moitié du support GPS, du côté du moteur DEC : il n'y a qu'environ 2 mm, et la plaque pincerait le câble.
   - Si vous prenez un autre chemin, gardez au moins **8 mm** entre le câble et la courroie DEC. Le câble ne doit jamais pendre plus bas que les borniers des moteurs.
   - Si le câble mesure plus de 150 mm, faites **une seule** boucle à plat entre la prise et l'embase, de 8 mm de rayon ou plus, tenue par le même collier.
7. Laissez pour l'instant l'adaptateur USB de la platine (PCB09) **débranché**, pour que la prise USB de la carte principale fonctionne.
8. Laissez assez de câble pour pouvoir rouvrir la plaque supérieure plus tard sans tirer sur un connecteur : la plaque ouverte doit pouvoir reposer à côté de la monture. Pliez à plat la longueur en trop des câbles des moteurs, au-dessus du moteur AD. Si elle ne tient pas, raccourcissez les fils. N'attachez pas encore ce pli : son collier se ferme à l'étape 16, une fois la plaque vissée.
9. Attachez les deux câbles des moteurs à l'entretoise de l'adaptateur USB (C23), avec un collier plastique fin. Sans cette entretoise, utilisez une seconde petite embase adhésive sur la plaque supérieure, près du même coin de la carte.
   - Mettez la tête du collier du côté opposé au moteur DEC. Ne laissez pas de longueur en trop entre ce collier et les borniers.
   - Une fois la plaque en place, aucun fil ne doit pendre plus bas que les borniers des moteurs du côté de la poulie DEC : sa courroie est juste en dessous.
10. Terminez par la partie 3 des mêmes contrôles.

#### 15.3 Flasher le firmware et mettre sous tension pour la première fois

Faites-le avant de fermer le boîtier, **sans télescope**.

1. Posez la plaque supérieure sur une surface isolante. Aucune carte ne doit toucher du métal.
2. Tenez les fils, vos manches et vos doigts loin des courroies et des poulies.
3. Contrôlez encore une fois la polarité et la tension de votre alimentation au multimètre : l'entrée n'est pas protégée contre l'inversion de polarité. Son fusible de 5 A doit être en place.
4. Si vous avez compté 101 tours à l'[étape 5](#etape-5), changez d'abord les deux valeurs de `Config.h`. Vérifiez-les après avoir flashé.
5. Flashez le firmware de ce dépôt avec le [guide du firmware](../firmware/README.fr.md). Il dit aussi quand allumer la carte.
6. Faites la [première mise sous tension](first-night.md#first-power-up), sans ses points 6 et 9. Passez ensuite à l'étape 16.

<a name="etape-16"></a>

### Étape 16 : Fermer le boîtier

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

**Outils :** T19 (embouts de 2 et 2,5 mm), T17, T20. Avec le support de chercheur : T04, T06 (8 mm).

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP16-01.jpg" width="320" alt="Plaque supérieure avec tous les câbles branchés">
  <img src="pictures/2025-HEMY2-ASM-STEP16-02.jpg" width="320" alt="Boîtier fermé sur trois côtés, avant la pose de la plaque inférieure">
</p>
<p>
  <img src="pictures/2025-HEMY2-ASM-STEP16-03.jpg" width="320" alt="Extérieur du boîtier avec sa poignée et le support de chercheur">
  <img src="pictures/2025-HEMY2-ASM-STEP16-04.jpg" width="320" alt="Monture terminée sur un trépied">
</p>

1. **Seulement avec la carte de la platine :** branchez ses deux fiches.
   - Débranchez l'alimentation et refaites le contrôle au multimètre du [faisceau de la platine](wiring.md#saddle-harness).
   - Branchez l'adaptateur USB et fixez-le sur son entretoise de 11 mm avec la vis M3x6 gardée à l'étape 15.1. À partir de là, la prise USB de la carte principale ne fonctionne plus.
   - Branchez la fiche d'alimentation à 2 broches sur **IN1**, sur la carte principale, son côté + sur le repère +. Cette fiche n'a pas de détrompeur : ne la mettez jamais dans U13 ni dans H2, car le 12 V irait dans le Teensy ou dans le module Wi-Fi.
   - Collez du ruban polyimide sur le moteur DEC, en face de l'adaptateur : ils ne sont qu'à environ 0,1 mm l'un de l'autre (calculé avec la courroie de 166 mm).
   - Si l'adaptateur touche le moteur quand vous posez la plaque supérieure (point 4), ne forcez pas. Débranchez-le et limez son bord près du trou de vis, de 0,2 mm au plus : le cuivre commence à environ 0,25 mm de ce bord.
2. **Seulement avec le support de chercheur (C21) :** fixez-le sur la plaque latérale A avant de fermer le boîtier. Mettez les vis M5x10 dans les trous du haut et du bas, et les vis M5x8, plus courtes, dans les trous des côtés : le moteur AD est juste derrière. Les trous de A03 sont lisses, vous aurez donc peut-être besoin d'écrous bas M5 à l'intérieur. Ce point est à confirmer : les photos ne le montrent pas clairement.
3. Rangez les câbles. Tenez-les loin des courroies, des poulies et des arbres creux. Ne passez pas de câble entre un moteur et une plaque : dans la CAO, l'espace n'y est que de 1 à 2 mm.
4. Posez la plaque supérieure sur le châssis B et fixez-la avec deux vis M4x6, serrées à **0,7 N·m, pas plus** : elles n'ont que 3 mm de filetage dans les cubes.
5. Fixez la plaque latérale B à la plaque supérieure avec une vis M3x5, dans le petit trou laissé libre à l'étape 14. Serrez-la à **0,5 N·m**. Ne mettez pas de M3x6 ici.

   Travaillez maintenant par l'ouverture de la plaque latérale A :
   - Tirez un peu vers vous le pli des câbles des moteurs. Fermez un collier de 2,5 x 100 mm autour, sans écraser les fils, et coupez ce qui dépasse. N'y prenez ni le câble USB, ni le câble de IN1, ni le câble Wi-Fi.
   - Le paquet doit faire 15 mm de large et 7 mm de haut au plus, la tête du collier sur le côté : il n'y a qu'environ 12 mm au-dessus du moteur. S'il est plus gros, raccourcissez les fils, sans forcer la plaque.
   - Repoussez le paquet à plat sur le moteur AD, sous le Teensy et la carte du frein. Laissez au moins 14 mm entre le paquet et le bord du moteur AD du côté du moteur DEC. Ne le mettez pas sous les drivers ni sous le module Wi-Fi.
   - [Contrôlez les câbles](#controle-cables) avant de continuer.
6. Montez la plaque latérale A avec trois vis M4x6 (**1,0 N·m**) et une vis M3x5 (**0,5 N·m**). Si une vis M4x6 qui entre dans un cube du châssis A devient dure avant que sa tête touche, ici ou au point 7, voir l'[étape 2](#etape-2), « Bon à savoir ».
7. Montez la plaque inférieure en dernier. Guidez l'interrupteur, la prise d'alimentation, la prise ronde de 3,5 mm (marquée SHC) et la prise USB-C dans leurs ouvertures. Fixez-la avec deux vis M4x6 côté châssis A (**1,0 N·m**) et deux vis M3x5 côté plaque supérieure (**0,5 N·m**).
8. Tournez lentement l'axe DEC à la main. Tournez l'axe AD avec les boutons de direction, une fois le suivi lancé : sans courant, son frein est fermé. Rien ne doit frotter.
9. Débranchez l'alimentation et [contrôlez les 28 vis](#controle-vis) du châssis une fois.
   - Les six vis sous le châssis A sont encore libres, car la bride n'est pas montée.
   - Pour voir les six du châssis B, tournez l'axe DEC de 45° à la main, **les molettes vers la poignée**, puis ramenez-le dans l'autre sens.
   - Comptez les têtes : 28, toutes bien à plat.

**Bon à savoir**

- **Pour rouvrir plus tard :** retirez d'abord la plaque latérale A, puis coupez le collier des câbles des moteurs, et seulement ensuite ouvrez la plaque supérieure. Ce collier bloque la longueur en trop : si vous l'oubliez, les câbles tirent sur la carte.
- **Pourquoi pas de M3x6 dans les plaques latérales :** elle touche la vis de la plaque supérieure, à l'intérieur du petit cube, avant que sa tête soit serrée.

<a name="controle-cables"></a>

#### Contrôler les câbles

Faites ce contrôle avant de monter la plaque latérale A, après la première nuit, puis une fois par an. Un câble pris dans une courroie peut casser, ou la faire sortir de ses poulies. Celle de l'axe AD porte aussi le frein.

1. Débranchez l'alimentation du côté de la batterie ou de l'alimentation, puis les câbles USB. Pas de télescope.
2. Avec la lampe, regardez chaque collier, chaque ruban et chaque embase adhésive.
3. Avec le bâtonnet de bois, poussez légèrement chaque câble vers la courroie ou la poulie la plus proche. Aucun ne doit l'atteindre.
4. Tournez chaque grande poulie à la main, un tour dans un sens, puis un tour dans l'autre. Rien ne doit frotter, et aucun câble ne doit bouger avec elle. Un tour ne fait que 3,6° de l'axe. L'axe AD résiste, car son frein est fermé : c'est normal.
5. Ramassez tous les morceaux de colliers coupés ou cassés, et comptez-les : autant de bouts coupés que de colliers fermés. Un morceau oublié peut bloquer une courroie.

Après la première nuit, puis une fois par an, retirez seulement la plaque inférieure et regardez avec la lampe et un petit miroir. Remplacez un collier cassé ou jauni avant d'utiliser la monture.

<a name="controle-vis"></a>

#### Contrôler les 28 vis

**Quand :** à la fin de l'étape 16, après la première nuit, puis une fois par an. Les couples sont dans [le tableau](#vis-du-chassis).

1. Coupez le courant et retirez le télescope.
2. Sur le trépied, vous atteignez 22 vis. Pour les six du châssis B, tournez l'axe DEC comme au point 9 de l'étape 16.
3. Contrôlez les six vis sous le châssis A quand la monture quitte le trépied.

**Contrôler une vis :**

1. Réglez le tournevis dynamométrique à la valeur du tableau et tournez dans le sens du serrage. La vis ne doit pas bouger.
2. Si elle tourne, l'assemblage a peut-être bougé. Serrez-la à son couple et contrôlez les autres vis du même cube.
3. Si elle tourne sans se serrer, arrêtez. Le filetage du cube est abîmé : remplacez le cube.
4. Ne desserrez jamais toutes les vis d'un cube en même temps.

<a name="etape-17"></a>

### Étape 17 : Monter la bride de sortie et la plaque Vixen

| Réf. | Pièce | Qté |
|---|---|---|
| A11 | Bride de sortie | 1 |
| S06 | Vis à tête cylindrique M3x30, classe 12.9 | 12 |
| C18 | Plaque Vixen, 80 mm | 1 |
| S25 | Vis à tête bombée M5x12, classe 8.8 | 4 |
| PCB08 | Prise 12 V de la bride, une petite carte (facultative) | 1 |
| S17 | Vis à tête bombée M3x6, pour cette carte (facultative) | 1 |

**Outils :** T05 (embouts de 2,5 et 3 mm), T10, T14. Avec PCB08 : T02.

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP17-01.jpg" width="320" alt="Intérieur de la bride de sortie avec sa prise 12 V facultative">
  <img src="pictures/2025-HEMY2-ASM-STEP17-02.jpg" width="320" alt="Bride de sortie fixée sous la monture par douze vis">
</p>

1. **Seulement avec la prise 12 V de la bride (PCB08) :** branchez d'abord son câble ([guide de câblage](wiring.md#flange-12-v-inlet-pcb08)). Fixez ensuite la carte dans la bride avec **une vis M3x6**. Une vis plus longue ressortirait en dessous et empêcherait la plaque Vixen de s'appuyer à plat.
   - Bride commandée avant le 30 décembre 2026 ? La carte n'entre pas : son bout, près des six trous, est carré, et son logement est rond. Arrondissez les deux coins à la lime, jusqu'à 6 mm du trou du milieu. Vernissez ensuite le bord limé : son cuivre est la masse de la carte, et le métal de la monture ne doit pas porter le courant.
2. Mesurez de combien l'arbre creux dépasse de la face de la couronne de sortie : 8,5 mm attendus. **Au-dessus de 8,8 mm, ne montez pas la bride :** l'arbre tournerait trop près du fond de son logement.
   - Posez la bride sur la sortie AD. Tournez-la jusqu'à ce que ses 12 trous tombent tous en face d'un trou taraudé libre du réducteur. Seules quatre positions conviennent, à un quart de tour l'une de l'autre : dans les autres, des trous tombent en face des vis noyées du réducteur. **Ne retirez jamais ces vis.**
   - Ne pincez pas le câble : dans la CAO, l'arbre creux s'arrête à seulement 0,5 mm du fond du logement de la bride.
3. **Seulement avec la prise 12 V de la bride :** choisissez celle des quatre positions où la prise s'ouvre **du côté de la plaque inférieure**, à l'opposé de la platine quand l'axe AD est en position home. Dans deux des autres positions, la platine passe au-dessus de la fiche. Utilisez une fiche coudée, et attachez le câble d'alimentation à moins de 55 mm de l'axe AD. N'alimentez jamais cette prise et celle de la carte principale en même temps.
4. Engagez les 12 vis M3x30 à la main. Mettez ensuite du frein-filet, serrez-les et repérez-les comme à l'étape 12 (**1,8 N·m**, valeur calculée, vis de classe 12.9).
5. Vérifiez que les 12 vis sont serrées. La plaque Vixen en cache la plupart.
6. Mettez une vis M5x12 dans la plaque Vixen et mesurez : environ 7 mm de filetage doivent sortir de l'autre côté. S'il en sort nettement moins, prenez une vis plus longue. **Ne dépassez jamais 9 mm :** les trous traversent la bride (10 mm), et l'arbre creux tourne juste derrière.
7. Fixez la plaque Vixen avec les quatre vis **M5x12**, classe 8.8, avec du frein-filet. Serrez-les régulièrement à **4 N·m** (calculé pour une bride en 6061-T6). Ces quatre vis portent toute la monture.
8. Tirez sur la monture à la main en tenant la plaque. Il ne doit y avoir aucun jeu.

L'assemblage mécanique est maintenant terminé. Félicitations !

---

## Avant la première nuit

<a name="etape-18"></a>

### Étape 18 : Essayer le frein sans télescope

Quand le courant est coupé, c'est le frein AD qui retient le tube en AD. L'auteur a essayé le frein d'une monture, autrement qu'ici, et il fonctionne. Mais aucune force n'est publiée : essayez donc votre propre monture.

**Poids : 10,7 kg au plus à 48° de latitude, 9,8 kg à 43°,** télescope, caméra et accessoires compris, tant que votre monture n'a pas réussi l'essai du frein. Calculé.

Ces poids sont donnés pour 20 N·m, avec le centre de gravité du tube à 20 cm de la platine. Plus près de l'équateur, ils sont plus faibles : voir [ce que la monture peut porter](order/README.md#how-much-it-can-carry). La charge de 15 kg est un objectif de conception. D'après le calcul, elle est à la limite de ce que permet une alimentation de 12 V.

**Outils :** T16.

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
| L'axe AD tient à 87 N dans les deux sens | Bien : le frein atteint la meilleure valeur du calcul. **Gardez les poids ci-dessus, sauf** si le centre de gravité de votre télescope est à 15 cm ou moins de la platine. Il peut alors être plus lourd : voir [ce tableau](order/README.md#how-much-it-can-carry), en anglais, et la façon de le lire juste en dessous. 13 kg au plus. Il n'y a aucune marge pour 15 kg, qui demandent 26 à 30 N·m selon le tube et la latitude. |
| L'axe AD glisse entre 67 N et 87 N | Tenez-vous-en aux poids ci-dessus. |
| L'axe AD glisse en dessous de 67 N | Ne montez pas de télescope. Ouvrez le boîtier et contrôlez le moyeu du frein, sa vis de pression, les vis sans tête des poulies et la courroie. |

**Pour lire [le tableau](order/README.md#how-much-it-can-carry) des poids :**

- Prenez les lignes « After a passed test » (après un essai réussi) et la colonne de votre latitude.
- Mesurez la distance avec la caméra, le chercheur, les colliers et la barre montés. Partez de la face de la platine où pose la barre, à angle droit, jusqu'au centre de gravité : à peu près l'axe du tube, un peu plus loin avec du matériel au-dessus. **Ajoutez ensuite 1 cm, par sécurité.**
- Entre deux lignes ou deux colonnes, prenez le poids le plus faible.
- À plus de 20 cm, ne montez pas ce télescope : le tableau ne le couvre pas.

Pour obtenir le couple de maintien en N·m, multipliez la force en newtons par 0,30. Partagez votre résultat dans les [Discussions](https://github.com/polvinc/HEMY/discussions) : il aidera tous les constructeurs.

**Refaites l'essai** chaque fois que le frein a été ouvert, et après tout travail sur la courroie AD : c'est elle qui porte le frein.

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
- [ ] Antenne GPS branchée, et l'antenne Wi-Fi si vous en avez une
- [ ] Firmware de ce dépôt flashé, vitesse de pointage vérifiée, tours du réducteur comptés (étape 5)
- [ ] Une seule prise USB utilisée

**Essais sans télescope**

- [ ] Les deux axes tournent sans à-coups et dans le [bon sens](first-night.md#first-power-up)
- [ ] Le frein se libère avant que l'axe AD bouge et se ferme quand le courant est coupé
- [ ] Essai du frein fait, résultat noté : l'axe AD tient au moins 67 N dans les deux sens

**Télescope**

- [ ] Poids et distance à la platine dans les limites du [tableau](order/README.md#how-much-it-can-carry)
- [ ] Une vis d'arrêt à chaque bout de la queue d'aronde du télescope, pour qu'il ne puisse pas glisser hors de la platine si les deux molettes se desserrent
- [ ] Avec le télescope, la caméra et les câbles, tube tenu à la main : allez lentement à chaque limite AD et tournez l'axe DEC sur toute sa course. Gardez 30 mm entre la caméra et le trépied. Sinon, réduisez la limite de méridien de 60 à 30 minutes (`:SXE9,30#` et `:SXEA,30#`, voir le [guide du firmware](../firmware/settings.md#limits))
- [ ] Tout ce qui ne tourne pas avec l'axe AD reste à moins de 55 mm de cet axe au-dessus de la plaque Vixen. Avec une queue d'aronde de 330 mm : aussi à moins de 75 mm, jusqu'à 70 mm sous la plaque. Tournez les molettes de la base hors du passage

<a name="equilibrage"></a>

### Avant chaque session : équilibrer le tube en DEC

L'axe DEC n'a **pas de frein**. Les neuf points à faire avant chaque session sont sur la page à emporter dehors : [Every night](first-night.md#before-every-session-balance-the-tube-in-dec) (en anglais).

<a name="et-ensuite"></a>

### Et ensuite

- **Maintenant :** posez la monture sur sa base et faites les dix points de la [première mise sous tension](first-night.md#first-power-up). Vient ensuite la [première nuit](first-night.md#first-night).
- **Après la première nuit, puis une fois par an :** contrôlez de nouveau [les 28 vis](#controle-vis) et [les câbles](#controle-cables).
- **Calculs** cités ici : [notes techniques](../engineering/notes.fr.md).
- **Aide et retours :** partagez votre montage, vos questions et vos corrections dans les [Discussions](https://github.com/polvinc/HEMY/discussions).

Les améliorations sont dans [un autre dossier](../upgrades/README.fr.md), et personne ne les a construites.
