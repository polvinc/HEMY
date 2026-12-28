# Kit Platine – une nouvelle platine

*[In English](../../../../upgrades/saddle/README.md) · [Tous les kits](../README.fr.md) · [Schéma de câblage](../wiring/README.fr.md)*

Cette platine remplace celle de la v2.0 (A09) sur l'axe DEC. Vous gardez vos deux mâchoires, leurs ressorts et leurs molettes.

<img src="../../../../upgrades/saddle/pictures/saddle.png" width="760" alt="Vue 3D de la nouvelle platine : tiroir des connecteurs à l'avant, deux mâchoires rouges, plaques d'arrêt aux deux bouts, tube passe-câble en dessous avec une encoche au bout">

> [!IMPORTANT]
> **Conçue et calculée, jamais construite ni essayée.** Cette pièce tient votre télescope. Imprimez-la d'abord en plastique et essayez-la sans télescope. Avant d'utiliser la pièce en métal, faites vérifier la conception et votre assemblage par une personne qualifiée.

> [!WARNING]
> **Ces kits n'augmentent pas la charge que la monture peut porter.** Ne dépassez pas **10,7 kg à 48° de latitude, 9,8 kg à 43°**, tant que votre propre monture n'a pas réussi l'[essai du frein](../../../../hemy-v2.0/assembly.fr.md#etape-18). Un télescope de 15 kg demande plus de couple que la meilleure valeur calculée pour le frein AD : il pourrait basculer vers le bas quand le courant est coupé.

## Ce qui change

| | Platine v2.0 | Nouvelle platine |
|---|---|---|
| Vis sur le réducteur | 11 trous, 9 utilisables | **12 trous, 12 utilisables**, dans 4 orientations |
| Sorties 12 V | une prise jack 5,5 × 2,1 mm | **une prise XT60** et **deux prises jack 5,5 × 2,1 mm**, avec un fusible soudé de 5 A par prise jack (F4 et F5). F1 protège la prise XT60 |
| USB | prise USB-C tenue par ses soudures | prise USB-C dans un tiroir, avec deux trous M2 pour les câbles qui se verrouillent par des vis |
| Courant, en continu | environ 2,4 A | **7,5 A** avec le kit Alimentation, environ 2,4 A sans lui |
| Câbles dans l'axe | libres dans un arbre qui tourne 100 fois plus vite | dans un tube fixé à la platine, à 1,3 mm de cet arbre |
| Réparation | ouvrir la monture | [libérer les fils dans la monture](#sortir-le-tiroir), puis sortir le tiroir (2 vis) |
| Distance entre les mâchoires | 60 mm | 72 mm |
| Butées pour la queue d'aronde du télescope | aucune | deux plaques d'arrêt |
| Longueur, hauteur d'assise | 100 mm, 16 mm | 120 mm, 18 mm |

Elle accepte les mêmes queues d'aronde Vixen et Losmandy qu'avant. Les molettes butent contre la platine 1,0 mm plus serrées que la position dessinée, exactement comme sur la platine v2.0 (mesuré sur les fichiers 3D). Elle serre donc les queues d'aronde Vixen à partir de **41 mm** de large à la base, leur côté le plus large, et les Losmandy à partir de **71,5 mm**. **Mesurez d'abord une queue d'aronde étroite.**

Une queue d'aronde Vixen doit faire au moins **15 mm d'épaisseur**. Si elle est plus mince, gardez les colliers du tube hors de la platine : à plus de 60 mm de son centre (50 mm avec la platine v2.0). Une feuille de papier doit passer entre les colliers et les mâchoires.

## Métal : 7075-T6 seulement

| Marge calculée autour des mâchoires | 7075-T6 | 6061-T6 |
|---|---|---|
| Queue d'aronde Losmandy de 76 mm, molettes serrées à 2 N·m | 2,9 | 1,6 |
| Queue d'aronde Vixen de 44 mm, molettes serrées à 2 N·m | 3,2 | 1,8 |
| Pire cas : queue d'aronde de 76 mm, filetages glissants, télescope qui tire de côté | 1,8 | **1,0** |

Le projet vise une marge de 2. En 6061-T6, la platine pourrait commencer à se déformer, et personne ne peut sentir à la main une limite de couple sur une molette. **Ne faites pas cette pièce en 6061-T6.** Même en 7075-T6, le pire cas (1,8) reste en dessous de cet objectif : serrez à la main seulement, jamais avec un outil.

## Commander les pièces

### Pièces usinées et imprimées

| Pièce | Quantité | Matière | Fichier |
|---|---|---|---|
| Platine | 1 | 7075-T6, anodisé noir | [STEP](../../../../upgrades/saddle/step/SD-01%20Saddle.step) **et** [plan de deux pages, en anglais](../../../../upgrades/saddle/drawings/SD-01%20Saddle.pdf) |
| Plaque d'arrêt | 2 | 6061-T6, 4 mm | [STEP](../../../../upgrades/saddle/step/SD-02%20Stop%20plate.step) |
| Tube passe-câble | **2**, dont un de rechange | **PA12 imprimé par SLS**, jamais en filament | [STEP](../../../../upgrades/saddle/step/SD-03%20Cable%20tube.step) |
| Tube d'essai, marqué `TRIAL` | 1 | PETG ou PLA. Debout, collerette sur le plateau, sans support | [STEP](../../../../upgrades/saddle/step/SD-04%20Trial%20tube.step) |
| Tiroir des connecteurs | 1 | PETG ou PA12. Façade sur le plateau, 4 parois, remplissage de 60 % ou plus, sans support | [STEP](../../../../upgrades/saddle/step/SD-05%20Drawer.step) |

Le [kit complet](../../../../upgrades/saddle/step/Saddle%20kit,%20complete.step) s'y trouve aussi, avec chaque pièce à sa place. Les 12 vis M3x30, les mâchoires et les molettes n'y sont pas.

**Pour la platine, envoyez ensemble le fichier STEP et le plan de deux pages.** Le fichier STEP donne la forme. Le plan donne les filetages, les profondeurs et les tolérances, que le fichier STEP ne contient pas. Demandez à l'atelier de confirmer qu'il a lu le plan.

**Pour le tube passe-câble, passez par un service d'impression SLS.** Il n'y a ni support ni sens d'impression à choisir : d'après le calcul, debout et couché conviennent. Commandez-en deux, car la tolérance courante du SLS, environ ±0,3 mm, est plus large que ce que ce tube accepte. En PETG, en PLA ou en ASA, sa collerette casserait trop tôt si on tirait sur les fils.

La marge calculée du tube est d'environ 2,8, ou 1,9 avec le modèle le plus sévère. Elle vaut pour une traction de 20 N au bout du tube, contre la casse entre les couches : traction courte, à sec, à 20 °C. **Ces 20 N ne sont pas une charge de travail.** Le tube plie et touche l'arbre rapide vers 12 N, et vers 5 N si le carton de l'[essai au carton](#essai-au-carton) passe tout juste.

> [!CAUTION]
> **Ne tirez jamais sur un fil ou un câble de la platine, surtout moteurs en marche.** Ne poussez jamais le tube de côté. L'arbre qui l'entoure tourne 100 fois plus vite que l'axe.

### Cartes

Il y a deux petites cartes, une pour le 12 V et une pour l'USB. Ainsi, le 12 V ne peut jamais atteindre un contact USB par un connecteur commun. Les fichiers, les listes de composants et les tableaux de broches sont dans [kits/saddle/boards](../../../../upgrades/saddle/boards/README.md) (en anglais). Commandez les connecteurs et les fusibles des cartes d'après ces listes.

**Option, prototype :** la [carte de liaison](link-board.fr.md) remplace l'adaptateur USB PCB09. Les deux prises USB restent alors utilisables, et le câble USB se débranche. Elle change les étapes marquées « PCB09 » plus bas.

### Autres pièces

| Pièce | Quantité | Usage |
|---|---|---|
| Vis à tête cylindrique M3x30, classe 12.9 | 12 | Platine. Vous en avez déjà 9 à 11 : reprenez-les seulement si la tête porte la marque **12.9** |
| Filet rapporté en acier M6 × 1, 12 mm, sans languette si possible | 2 | Molettes |
| Vis à tête fraisée M3x8, ISO 10642 | 2 | Tiroir |
| Vis à tête fraisée M2,5x5, Torx T8, ISO 14581 | **4** | Tube passe-câble |
| Vis à tête bombée M5x12, ISO 7380, acier de classe 8.8 ou plus | 4 | Plaques d'arrêt |
| Vis M2x8, tête de 4 mm au plus, et écrou | 2 de chaque | Cartes |
| Insert en laiton M2x3, 3,2 mm | 2 | Câbles USB-C à vis de verrouillage (option) |
| Vis pour la queue d'aronde de votre télescope, qui dépasse de 3 à 8 mm dessous | 2 | [Plaques d'arrêt](#plaques-arret) |
| Fil silicone 16 AWG, rouge et noir, isolant prévu pour 200 °C | 0,4 m de chaque | 12 V. En cuivre, pas en aluminium cuivré |
| Connecteur de câble XT30U, mâle + femelle | 1 paire sans le kit Alimentation, **aucune avec lui** | 12 V, à l'intérieur de la monture. Avec le kit Alimentation, le connecteur femelle est déjà sur la carte à fusibles : utilisez le mâle de la paire achetée pour ce kit. S'il est sur votre ancienne platine, dessoudez-le, ou achetez un mâle seul. Ne gardez pas de XT30 en trop près de la monture : elle ne doit jamais aller sur `ENTRÉE` |
| Câble USB 2.0 blindé marqué 28AWG/1P + 28AWG/2C, 4,7 mm d'épaisseur au plus | 0,6 m | USB. Vous en utilisez environ 0,25 m |
| Adaptateur USB PCB09 | 1 | Reprenez le vôtre, ou commandez-en un nu avec le fichier de **mars 2025** de la [liste des pièces](../../../../mount/parts-list.md#files-to-order-the-boards) (en anglais), plus une barrette de 2 × 2 broches, au pas de 2,54 mm. Un adaptateur fabriqué avec le fichier d'avril 2025 n'a **pas de masse** : contrôlez-le au multimètre, et réparez-le comme dans les [défauts connus](../../../../hemy-v2.0/wiring.md#known-issues-of-the-boards) (en anglais) |
| Entretoise hexagonale M3, 11 mm, mâle-femelle, filetage mâle de 6 mm, 5,5 mm sur plats (C23) | 1 | Tient l'adaptateur USB. Inutile si votre adaptateur a déjà son entretoise |
| Ruban polyimide | quelques cm | Sur le moteur DEC, en face de l'adaptateur USB, et sur le bout de la gaine tressée. Sans le kit Alimentation, aussi sur la XT30, le porte-fusible et leur câble, et sur la gaine des fils du frein |
| Gaine tressée, PET, 6 mm | 0,1 m | Fils 12 V au bout du tube. Obligatoire avec le [kit Home](../homing/README.fr.md), conseillée sans lui |
| Collier plastique 3,6 × 300 mm | 2, plus 2 de rechange | Câble USB, autour du moteur AD |
| Collier plastique 2,5 × 100 mm | 6, plus 2 de rechange | Tiroir et petits colliers |
| **Si le câble de l'antenne Wi-Fi est libre :** embase adhésive pour collier, 12 × 12 mm et 5 mm de haut au plus, et un collier de 2,5 × 100 mm de plus | 1 de chaque | Règle 10 des [règles pour tous les kits](../README.fr.md#regles) |
| **Sans le kit Alimentation :** gaine souple, 3 à 3,5 mm de diamètre intérieur | 15 mm | Fils jaunes du frein, à la sortie du frein |
| **Si le kit Alimentation est déjà dans la monture :** collier plastique 2,5 × 150 mm | 2, plus 2 de rechange | Colliers B et C neufs de l'écran des fils |
| Fusible 1206 temporisé de 5 A | 2 de rechange | F4 et F5. Les deux de la carte sont soudés |
| **Avec le kit Alimentation :** fusible MINI de 10 A | 2 | F1, et un de rechange, si vous ne les avez pas achetés avec ce kit |
| **Sans le kit Alimentation :** fusible MINI de 3 A avec un porte-fusible en ligne, **de 10 mm d'épaisseur au plus** (11 mm si la profondeur de l'étape 22 est de 12 mm) | 1, plus 1 fusible de rechange | F1, protège la platine |
| **Sans le kit Alimentation :** fiche à 2 broches, au pas de 2,54 mm | 1 | Câble vers IN1. Vous pouvez reprendre celle de l'ancienne platine, mais il vous en faudra alors une neuve pour [revenir à la v2.0](#retour) |
| **Sans le kit Alimentation :** fil silicone 18 AWG, rouge et noir | longueur à mesurer dans la monture | Câble vers IN1 |
| **Sans le kit Alimentation :** fusible de 5 A avec son porte-fusible | 1 | F0, sur le câble d'alimentation, si le vôtre n'en a pas |
| Ruban jaune de 3 mm de large, ruban isolant, gaine thermorétractable, frein-filet, carton de 0,5 mm d'épaisseur | – | |

Outils : ceux de [tous les kits](../README.fr.md#regles), et :

- un tournevis **Torx T8** à lame de 70 mm ou plus, pour les 4 vis du tube ;
- pour le tournevis dynamométrique, un embout six pans de 2,5 mm **dont la partie fine, 6 mm au plus, fait au moins 10 mm de long** : les têtes de vis sont au fond de lamages de 6,2 mm de diamètre ;
- un outil de pose pour les filets rapportés M6. Le taraud spécial de ces filets n'est nécessaire que si l'atelier n'a pas taraudé les deux trous ;
- un pied à coulisse, un foret de 1,8 mm et un de 2,0 mm, une petite lime ;
- une clé plate de 4 mm pour les écrous M2, une de 5,5 mm pour l'entretoise C23, et un peu de graisse ;
- un tournevis ou une clé dynamométrique qui couvre 4 N·m, pour les plaques d'arrêt ;
- une petite pince coupante, une pince à dénuder, une petite lampe, et un petit tournevis plat, au manche de 20 mm d'épaisseur au plus, pour la borne P3 du frein ;
- pour les essais, une charge 12 V avec une fiche XT60 mâle : une charge électronique réglable, ou des lampes 12 V, environ 35 W pour 3 A (30 W pour 2,5 A sans le kit Alimentation) et environ 90 W pour 7,5 A ;
- avec le kit Alimentation, un thermomètre capable de mesurer une petite pièce (infrarouge ou à sonde), et une alimentation 12 V qui donne au moins 11 A.

## Avant de commander le métal

Faites ceci **ancienne platine retirée** : suivez les [règles pour tous les kits](../README.fr.md#regles), puis les étapes 1 à 10 de [Monter la platine sur la monture](#montage).

1. Regardez la couronne de sortie DEC, côté platine. Comptez **16 trous taraudés libres et 4 vis noyées**, à 90° l'une de l'autre.
2. Mesurez l'intérieur de l'arbre creux : 19 mm attendus.
3. Mesurez de combien l'arbre creux dépasse de la couronne : 8,5 mm attendus, **8,7 mm au plus**. Si le compte de l'étape 1 est différent, si l'arbre est plus petit à l'intérieur ou s'il dépasse plus, ne commandez pas : [écrivez-nous](https://github.com/polvinc/HEMY/issues).
4. Mesurez le bossage du réducteur DEC, la partie ronde qui dépasse : 45,0 mm attendus. Mesurez le corps rond des deux mâchoires : 23,0 mm attendus. Si une pièce est plus grande, demandez cet alésage à l'atelier : votre mesure + 0,10 mm.
5. Comparez vos deux mâchoires avec la note 9 du plan, qui les appelle « mors ». Dans le modèle 3D, leur méplat est à 1,35 mm sous l'axe du corps rond, et leur trou à 6,45 mm sous cet axe.
6. Imprimez la platine en plastique. Montez-la avec ses 12 vis, serrées à la main, puis avec ses mâchoires et ses molettes. Dans cette pièce, les trous des molettes sont lisses (6,3 mm) : tenez chaque molette avec un peu de ruban. Faites faire un tour complet à l'axe DEC, à la main, molettes en position serrée, puis un autre avec les molettes ouvertes de 8 mm. Rien ne doit se toucher.

## Contrôler les pièces à la réception

**Platine**

1. Mesurez les trois alésages : 45,10 à 45,15 mm pour le grand, 23,10 à 23,15 mm pour ceux des mâchoires.
2. Glissez chaque mâchoire dans son alésage, sans son ressort. Elle doit coulisser librement sur toute sa course. Si elle se coince, l'alésage est trop bas : renvoyez la platine avec la note 9 du plan.
3. Regardez sous la platine. Il doit y avoir **4 petits trous taraudés M2,5** autour du centre. S'il en manque un, renvoyez la platine.
4. Vissez chaque vis dans son trou à la main : 4 M2,5x5, 2 M3x8, 4 M5x12. Aucune ne doit forcer. Les M5x12 s'arrêtent avant que leur tête touche : 8 mm de vis dans le trou suffisent.
5. Passez le doigt sur les bords du passage des câbles. Aucun ne doit être vif. Sinon, arrondissez-le à la lime fine, de 0,3 à 0,8 mm.

**Chaque tube passe-câble**

6. Mesurez le diamètre extérieur au bout libre : **16,2 à 16,5 mm**. Au-dessus de 16,5 mm, poncez.
7. Essayez les deux encoches du bout libre avec la queue lisse de deux forets. **Celle de 1,8 mm doit entrer, celle de 2,0 mm ne doit pas entrer.** Trop étroite : limez. Trop large : n'utilisez pas ce tube.
8. Mesurez la profondeur des encoches : **3,3 à 3,5 mm, fond plat**. Pas assez profonde : limez à plat. Trop profonde : n'utilisez pas ce tube.
9. Retirez toute la poudre et toutes les bavures des encoches : les fils s'y tordent chaque fois que l'axe DEC tourne.

## Préparer la platine sur l'établi

**Des pièces dont vous avez besoin ici sont peut-être encore dans la monture.** Sortez-les d'abord, avec les étapes de [Monter la platine sur la monture](#montage) :

- **la XT30 femelle du kit Alimentation,** utile à l'étape 18, est sur la carte à fusibles. Si ce kit est déjà dans la monture, faites les étapes 1 à 8 et posez le berceau sur l'établi ;
- **votre XT30 mâle** est peut-être sur l'ancienne platine. Faites les étapes 1 à 10, puis dessoudez-la ;
- **votre adaptateur USB,** si vous le reprenez, est soudé au câble de l'ancienne platine. Faites les étapes 1 à 10, notez les couleurs, dessoudez-le et nettoyez ses quatre trous. Avec un adaptateur neuf, vous gardez l'ancien faisceau entier : c'est plus simple si vous revenez à la v2.0.

### Tube, cartes et tiroir

1. Posez les deux filets rapportés M6, un quart de tour sous la surface. S'ils ont une languette, cassez-la et retirez-la.
2. Vissez chaque molette à la main sur toute sa longueur. Elle ne doit pas buter en chemin.
3. Posez le tube passe-câble sous la platine. Le côté ouvert de son rebord regarde le tiroir. Engagez les quatre vis M2,5x5 avec le tournevis T8.
4. Centrez le tube : **14,3 mm** tout autour entre le tube et le bord de l'alésage de 45,1 mm. Serrez les quatre vis légèrement, en croix. Ne les forcez pas.
5. Option : enfoncez les deux inserts en laiton M2, par l'avant, dans les deux petits trous à côté de l'ouverture USB du tiroir.
6. Assemblez les deux cartes comme l'explique [leur page](../../../../upgrades/saddle/boards/README.md) (en anglais).
7. Coupez 0,30 m de fil 16 AWG de chaque couleur, ou 0,35 m sans le kit Alimentation. Dénudez un bout de chacun sur 3 mm. Soudez-les à la carte 12 V : **rouge sur W1 (+)**, **noir sur W2 (−)**. Les fils entrent par-dessous et se soudent sur le dessus.
8. Coupez les ergots en plastique et toutes les queues de soudure du dessus, aussi court que l'indiquent les notes de la carte. Faites-le maintenant : plus tard, la tablette du tiroir cache ces soudures.
9. Retirez environ 20 mm de gaine au bout du câble USB. Faites monter ce bout dans le tube, puis ses fils, dénudés à leur extrémité, par l'ouverture à l'arrière de la tablette du tiroir. Soudez-les sur le dessus de la carte USB, de l'avant vers l'arrière :

   | Pastille | Signal | Fil |
   |---|---|---|
   | P1 | Blindage | fil de drain nu du câble. S'il n'y en a pas, soudez un petit fil isolé de 28 AWG sur la tresse : tordue, la tresse est trop épaisse pour le trou |
   | P2 | Masse | noir |
   | P3 | D+ | vert |
   | P4 | D− | blanc |
   | P5 | +5 V | rouge |

   Coupez les bouts à ras sous la carte : il n'y a que 0,5 mm de libre à cet endroit.

   > [!CAUTION]
   > Vérifiez les couleurs de votre câble au multimètre : certains câbles ne suivent pas la norme.

10. Placez la carte 12 V sous la tablette du tiroir et la carte USB dessus. Deux vis M2x8 tiennent les deux cartes, avec les écrous sur la carte USB. **Ne mettez pas de rondelle**, et vérifiez au multimètre que les vis ne touchent ni le +12 V ni la masse USB.
11. Faites descendre les deux fils 12 V dans le tube.
12. Serrez la gaine du câble USB, **seule**, sous la tablette, avec un collier de 2,5 mm de large. Passez ce collier dans les **deux petites fentes à l'arrière de la tablette**.
13. Laissez les deux fils 12 V passer plus bas, en boucle, **à 5 mm au moins sous la tablette**. Reliez-les à la gaine du câble USB avec un deuxième collier, laissé **lâche**. Serrés contre la tablette, ils tireraient sur leurs soudures.
14. Enfoncez le tiroir, sans ses vis.

### Fils 12 V

15. Tirez les deux fils droits, doucement : la boucle sous la tablette doit rester.
16. Coupez 40 mm de gaine tressée. Enfilez-la sur les deux fils ensemble, à moitié dans le tube : elle doit les couvrir de **20 mm avant à 20 mm après le bout du tube**. Tenez son bout extérieur sur les fils avec un tour de ruban polyimide, pour qu'elle ne glisse pas. N'y mettez pas le câble USB. Cette gaine est obligatoire avec le kit Home, et conseillée sans lui.
17. Collez une bande de **ruban jaune** de 3 mm de large autour des deux fils, puis coupez les deux fils à la même longueur. Mesurez depuis le bout du tube :

    | | Milieu du ruban | Coupe |
    |---|---|---|
    | **Avec le kit Alimentation** | **43 mm** (42 à 44) | **85 mm** (84 à 86) |
    | **Sans le kit Alimentation** | **65 mm** | **110 mm** |

    Les bouts dénudés sont compris dans la coupe. Ces longueurs comptent. Trop courts, les fils n'atteignent pas leur collier. Trop longs, ils approchent des poulies ou appuient sur la plaque inférieure. Si vous montez le kit Alimentation plus tard, déplacez le ruban à 43 mm et recoupez les fils.
18. Enfilez un morceau de gaine thermorétractable sur chaque fil. Dénudez les bouts sur la profondeur des fûts à souder. Soudez la XT30 **mâle** : **le bout carré est le +, rouge ; le bout biseauté est le −, noir.** Si votre connecteur a des repères, ils doivent dire la même chose. Gardez la moitié femelle branchée pendant la soudure : elle tient les contacts droits.
19. Isolez chaque soudure avec la gaine. Marquez le connecteur `PLATINE`, sur du ruban jaune.

### Câble USB et adaptateur

> **Ces étapes et ces longueurs sont pour l'adaptateur PCB09 seulement.** Avec la carte de liaison, suivez [sa page](link-board.fr.md#câble-usb) à la place des étapes 20 à 25, puis continuez à l'étape 26. À l'étape 28, mesurez sur le contact 4 de la fiche GH au lieu de `GND`. Avec PCB09, `JP1` de la carte USB doit être **ouvert**.

20. Coupez le câble USB **130 mm après le bout du tube**. Dénudez les **10 derniers millimètres**.
21. Collez une bande de ruban autour de la gaine du câble, son milieu à **44 mm** de la fin de cette gaine.
22. Adaptateur neuf : soudez la barrette de 2 × 2 broches sur la face marquée `H1`.
23. Contrôlez la masse de l'adaptateur. Il doit y avoir un bip entre la pastille `GND` et la broche 3 de l'autre face : la ronde, au bout de la carte. Sinon, réparez l'adaptateur avant de continuer, comme dans le [schéma de câblage](../wiring/README.fr.md).
24. Soudez le câble USB à l'adaptateur :

    | Signal | Fil | Nom sur l'adaptateur |
    |---|---|---|
    | Masse, et blindage | noir, fil de drain ou tresse | `GND` |
    | D+ | vert | `D+` |
    | D− | blanc | `D-` |
    | +5 V | rouge | `V.USB` |

    Suivez les **noms** inscrits sur l'adaptateur, pas les numéros de broche : ils ne sont pas les mêmes que ceux de U13.

<a name="controles-multimetre"></a>

### Contrôles au multimètre

Rien n'est branché. Sortez le tiroir de 25 mm pour atteindre les pastilles de la carte USB.

25. Il doit y avoir un bip, un à un : P1 et P2 avec `GND`, P3 avec `D+`, P4 avec `D-`, P5 avec `V.USB`. **Ne sautez pas ce contrôle :** si le +5 V et la masse sont échangés, vous pouvez détruire le port USB de votre ordinateur ou la carte principale.
26. **Aucun** bip entre le + et le − de la XT30 : c'est le contrôle du court-circuit. **Aucun** bip non plus entre les points suivants, quelle que soit la combinaison : +12 V, +5 V, D+, D− et masse USB. Aucun bip enfin entre le − du 12 V et la masse USB : ici, les deux masses sont séparées.
27. Il doit y avoir un bip entre le + de la XT30, le + de la prise XT60 et le centre des deux prises jack. Il doit aussi y en avoir un entre le − de la XT30, le − de la prise XT60 et le contact extérieur des deux prises jack.
28. Enfoncez le tiroir et mettez ses deux vis M3x8. Il doit y avoir un bip entre la coque métallique de la prise USB-C et `GND` de l'adaptateur.

<a name="montage"></a>

## Monter la platine sur la monture

Suivez les [règles pour tous les kits](../README.fr.md#regles). Durée : une demi-journée environ (estimation). Il faut une deuxième personne pour ouvrir et refermer la plaque supérieure.

**Kits Alimentation et Platine le même jour :**

- préparez à l'avance le [câble d'alimentation](../power/README.fr.md#câble-dalimentation) du guide du kit Alimentation : il vous le faut à l'étape 23 ;
- faites les étapes 1 à 14 du guide du kit Alimentation, [Monter le kit sur la monture](../power/README.fr.md#montage) ;
- faites les étapes 1 à 37 de cette page, sans l'étape 8. L'étape 21 vous envoie au guide du kit Alimentation pour le berceau, qui n'entre qu'une fois ;
- couchez de nouveau la monture sur le côté platine, ouverture vers le haut, puis retirez le ruban du berceau. Continuez avec le guide du kit Alimentation à partir de son étape 47, [Fusibles, plaque Vixen et plaque inférieure](../power/README.fr.md#fusibles-plaque-vixen-et-plaque-inférieure). N'oubliez pas la **feuille isolante**. Faites ensuite son réglage de [firmware](../power/README.fr.md#firmware) et ses [contrôles](../power/README.fr.md#controles), jusqu'à ce que la plaque inférieure soit fermée. Cela remplace les étapes 38 à 40 de cette page ;
- finissez les contrôles des deux guides. Ce qui est dans les deux se fait une seule fois.

<a name="ouvrir"></a>

### Ouvrir la monture

1. Vérifiez que la monture est en position home : platine en haut, sa rainure parallèle à l'axe AD. Télescope retiré, alimentation débranchée.
2. Retirez les molettes, leurs rondelles, les ressorts et les mâchoires. Gardez-les.
3. Couchez la monture côté platine, sur une surface souple, ouverture vers le haut. Retirez la plaque inférieure A06 : 2 M4x6 et 2 M3x5.
4. Retirez la plaque latérale A, celle du côté du moteur AD : 3 M4x6 et la petite vis M3x5 de son coin haut (M3x6 sur certaines montures). Vous avez besoin de cette ouverture pour l'essai au carton et pour le câble USB. De plus, la carte principale pourrait s'accrocher à cette plaque quand la plaque supérieure bouge.
5. **Coupez d'abord le collier qui serre les câbles des moteurs repliés, au-dessus du moteur AD,** s'il y en a un : sinon, ces câbles tirent sur leurs borniers quand la plaque s'ouvre. Retirez ensuite les 2 vis M4x6 de la plaque supérieure A05 et la petite vis M3x5 dans le coin haut de la plaque latérale B. **Laissez les 2 vis M3x5 de la plaque supérieure :** elles tiennent les deux petits cubes, qui doivent monter avec elle. Laissez aussi les vis de la carte et de la poignée.
6. **Si la monture a déjà la nouvelle platine, coupez d'abord les deux colliers longs de son câble USB,** autour du moteur AD : au-dessus d'eux, le câble n'a pas de mou. Sans le kit Alimentation, décollez aussi le mou du câble de IN1, derrière le moteur DEC. Ouvrez ensuite la plaque supérieure **comme une porte, charnière du côté platine**. Son bord de ce côté reste à environ 5 mm de sa place. Son bord du côté de l'ouverture s'écarte de **6 cm, pas plus**, moins si un fil se tend. Une deuxième personne la tient ainsi. Cette position est calculée, personne ne l'a essayée.
7. Dans cet ordre :
    - s'il y a un adaptateur USB, retirez sa vis et débranchez-le de U13. Avec la [carte de liaison](link-board.fr.md), débranchez d'abord sa fiche USB (J2) et les deux fiches des capteurs ;
    - si un câble est tenu sous la vis du Teensy (celui de IN1 avec le kit Alimentation, ou souvent le faisceau de l'ancienne platine), retirez cette vis, libérez le câble, puis remettez la vis. Tenez le Teensy à plat avec un doigt : sans sa vis, il peut se soulever ;
    - s'il y a encore une fiche sur IN1, repérez son côté + et débranchez-la ;
    - dévissez les deux fils jaunes du frein de P3, sur la carte du frein. Le tournevis vient de l'ouverture, au-dessus du moteur AD ;
    - coupez le collier qui tient les câbles des moteurs à l'entretoise de l'adaptateur et, s'il y en a un, le collier fin des fils du frein, entre les deux moteurs ;
    - posez la plaque supérieure ouverte à côté de la monture, sur une surface qui ne conduit pas. Ne tirez pas sur les câbles des moteurs. Si le câble de l'antenne Wi-Fi est libre, attachez-le maintenant : règle 10 des [règles pour tous les kits](../README.fr.md#regles).
8. **Si le kit Alimentation est déjà dans la monture,** sortez le berceau de la carte à fusibles : faites les étapes 3 à 5 de [Sortir le berceau](../power/README.fr.md#sortir-le-berceau), dans le guide du kit Alimentation.
9. **Avec ou sans le kit Alimentation,** collez les deux fils jaunes du frein contre le moteur AD avec un bout de ruban : ils pointent vers la grande poulie DEC, que vous allez tourner à la main. **Sans ce kit,** mettez d'abord leur gaine, s'ils n'en ont pas encore, comme aux trois premiers points de l'étape 20 du [guide du kit Alimentation](../power/README.fr.md#attacher-les-fils-et-pousser-le-berceau).

### Retirer l'ancienne platine

10. **Tournez la monture et couchez-la sur la plaque latérale B,** sur une surface souple : la platine est alors sur le côté. Chaque fois que vous tournez la monture, déplacez la plaque supérieure en même temps, sans tirer sur les câbles des moteurs : une deuxième personne aide. La monture reste ainsi jusqu'à l'étape 20. Retirez les vis M3x30 de l'ancienne platine (clé de 2,5 mm) et sortez-la avec ses câbles. Gardez le tout, avec sa fiche à 2 broches : il vous le faut pour [revenir à la v2.0](#retour).
11. Glissez le tube `TRIAL` dans l'arbre DEC, côté platine. Tenez sa collerette **à 2 mm du bout de l'arbre**, au milieu de l'arbre, et tournez la grande poulie à la main. Rien ne doit frotter. Cet essai ne cherche qu'une vis sans tête de la poulie qui dépasse : corrigez-la d'abord. Ressortez le tube d'essai.

<a name="essai-au-carton"></a>

### Monter la platine et faire l'essai au carton

12. Passez l'adaptateur USB, puis la XT30, dans l'arbre. Amenez la platine contre la couronne, sa rainure parallèle à l'axe AD. Le tiroir peut regarder d'un côté ou de l'autre : notez lequel, c'est votre repère de la position home. Ne poussez pas le tube de côté.
13. Regardez dans les **12 trous** : chacun doit montrer un trou taraudé vide. La platine ne se monte que tous les 90°. Si vous voyez la tête d'une vis noyée dans un trou, tournez la grande poulie à la main : cinq tours font avancer la couronne d'un trou. **Ne retirez jamais cette vis.**
14. Regardez la tête de vos 12 vis M3x30 : chacune doit porter la marque **12.9**. Ne serrez jamais une autre classe à 1,8 N·m.
15. Mettez **4 des 12 vis**, réparties sur la couronne, **sans frein-filet**. Serrez-les légèrement, en croix.
16. **Essai au carton, obligatoire.** Depuis l'intérieur de la monture, passez une bande de **carton de 0,5 mm** entre le tube et la grande poulie, tout autour du tube. Tournez la poulie d'un quart de tour et recommencez, dans quatre positions. L'espace devrait être de 1,3 mm, mais de petites erreurs qui s'ajoutent peuvent le prendre en entier. Seul cet essai le montre.
17. Si le carton ne passe pas partout, **ne faites pas tourner les moteurs** :
    - notez de quel côté le tube touche, et retirez la platine ;
    - desserrez les quatre vis du tube. Glissez une cale de papier de 0,2 mm d'épaisseur entre la collerette et la platine, **du côté qui touche** : le bout du tube s'éloigne de ce côté d'environ 0,3 mm. Vous pouvez aussi poncer un peu le tube de ce côté ;
    - resserrez les quatre vis et reprenez à l'étape 12 ;
    - si le carton ne passe toujours pas, montez le tube de rechange. Faites glisser le premier hors des câbles, **d'abord par-dessus la XT30, puis par-dessus l'adaptateur**. D'après le calcul, l'adaptateur passe seul s'il fait **9,8 mm de haut au plus**, broches comprises. À côté des fils 12 V, 8,2 mm seulement passeraient. S'il est plus haut, dessoudez-le d'abord. Enfilez le tube de rechange dans l'ordre inverse, vissez-le et centrez-le comme aux étapes 3 et 4 de l'établi, puis reprenez à l'étape 12. Si vous avez dessoudé un fil, refaites les [contrôles au multimètre](#controles-multimetre).
18. Quand le carton passe, engagez les 12 vis à la main. Ressortez-les une par une, mettez du frein-filet et remettez-les. Serrez-les en croix à **1,8 N·m**. Repérez chaque tête à la peinture. **Refaites l'essai au carton.**

### Poser le câble USB sous ses deux colliers

19. Passez **deux** colliers de 3,6 × 300 mm autour du corps du moteur AD, sous le moteur DEC. Ici, « haut » veut dire du côté de la plaque supérieure :
    - **le collier du haut** va à mi-hauteur du moteur : son milieu est à 19 mm sous le dessus du moteur. Jusqu'à 22 mm conviennent, mais jamais plus haut que la mi-hauteur ;
    - **le collier du bas** va 5 à 7 mm plus bas, de milieu à milieu : il reste 1,5 à 3,5 mm entre les deux ;
    - mettez leurs têtes l'une sous l'autre, dans le coin entre la plaque inférieure et la plaque latérale A. Ailleurs, il n'y a pas la place ;
    - ils ne tiennent que le câble USB : laissez en dehors les fils jaunes du frein, collés à l'étape 9, et, avec le kit Home, le câble du capteur AD ;
    - fermez-les de quelques crans seulement. Avec le kit Alimentation, faites-le avant d'entrer le berceau : ensuite, vous ne pouvez plus.

    Si l'un des deux casse, l'autre tient encore le câble, mais moins bien : il peut alors toucher la poulie DEC. **Mettez toujours les deux.**
20. Entourez l'adaptateur USB de ruban isolant : il reste débranché jusqu'à la fin des contrôles du 12 V. Plaquez le câble contre le moteur AD, du côté de la poulie DEC. Il passe sous les deux colliers, descend, fait une seule boucle en bas, puis remonte sous les deux colliers. La partie qui remonte est la plus proche de la plaque latérale A : à environ 10 mm de la place de cette plaque. L'autre est environ 25 mm plus loin. Vous réglerez la boucle et serrerez ces colliers aux étapes 32 et 33.

### Brancher le 12 V

> [!CAUTION]
> **La fiche de IN1 n'a pas de détrompeur.** Avec le kit Alimentation, ses broches nues sont sous tension dès que F2 est en place et que l'alimentation est branchée. La broche 1 de IN1, avec la pastille carrée, du côté de la plaque inférieure, est la masse. La broche 2 est le +. La carte est marquée + et − au-dessus de IN1. Contrôlez la fiche au multimètre à chaque fois, alimentation débranchée. Elle entre aussi dans U13 (USB) et dans H2 (sous le module Wi-Fi) : ne l'y mettez jamais, du 12 V irait dans le Teensy ou dans le module Wi-Fi.

**IN1 ne reçoit qu'une seule fiche.** Sans le kit Alimentation, si un câble de l'ancienne bride de sortie utilise déjà IN1, débranchez-le et isolez son bout. Branchez alors l'alimentation sur la prise jack de la carte principale. Le câblage de l'ancienne bride de sortie n'est pas documenté.

21. **Avec le kit Alimentation :**
    - sur la carte à fusibles, mettez F1, un fusible de **10 A**, à la place de celui de 3 A s'il y en a un. **F2 reste dehors jusqu'à l'étape 28 :** s'il est en place, retirez-le ;
    - si ce kit était déjà dans la monture, enfilez deux colliers neufs B et C dans l'écran des fils, comme à l'étape 41 de l'établi de son guide ;
    - faites les étapes 17 à 38 du guide du kit Alimentation, [Attacher les fils et pousser le berceau](../power/README.fr.md#attacher-les-fils-et-pousser-le-berceau). À son étape 20, retirez le ruban des fils du frein. La paire au ruban jaune va sur `PLATINE`, jamais sur `ENTRÉE` ;
    - arrêtez-vous là : la fiche de IN1 et les fils du frein restent débranchés jusqu'à l'étape 29.
22. **Sans le kit Alimentation :**
    - faites un câble en fil 18 AWG avec la fiche à 2 broches de IN1, le fusible en ligne de **3 A** sur le fil + rouge, près de cette fiche, et la XT30 **femelle**. Donnez-lui juste la longueur qu'il faut pour le brancher avec la plaque supérieure ouverte à côté de la monture. Sur la XT30, **le bout carré est le +** ;
    - contrôlez ce câble au multimètre, fusible en place : un bip entre la broche + de la fiche et le bout carré, un bip entre la broche − et le bout biseauté, **aucun bip entre le + et le −** ;
    - à l'endroit du ruban jaune, attachez la paire avec un collier de 2,5 × 100 mm à l'entretoise avant du frein, en laiton, au-dessus de la courroie. Des deux entretoises du frein qui sont juste derrière la plaque inférieure, c'est **la plus proche du moteur AD**. Il reste ainsi 65 mm de fil libre. Si le ruban n'y arrive pas sans tirer, ce n'est pas la bonne entretoise ;
    - faites passer la paire sous le moteur DEC, le long du moteur AD. Ne passez pas entre les deux moteurs : il n'y a que 2 mm ;
    - mesurez la profondeur derrière le moteur DEC, jusqu'à l'intérieur de la plaque inférieure : 12 mm attendus, 11 mm avec un moteur de 40 mm. Si vous mesurez depuis la tranche de la plaque latérale B, retirez l'épaisseur de la plaque inférieure, 2 mm : cette plaque s'appuie plus bas. Rien de ce que vous mettez là ne doit être plus épais que cette profondeur moins 1 mm ;
    - reliez la XT30. Posez-la à plat à cet endroit avec le porte-fusible, et **collez les deux au dos du moteur avec du ruban polyimide** : sinon, ils peuvent glisser jusqu'à la courroie AD ;
    - branchez le câble sur IN1.
23. Faites la première partie des [contrôles](#controles) : « Monture encore ouverte ». **Débranchez ensuite l'alimentation.**

<a name="fermer-le-haut"></a>

### Brancher l'adaptateur USB et fermer le haut

24. Alimentation débranchée :
    - **avec le kit Alimentation, retenez d'abord le berceau :** la plaque inférieure, la seule pièce qui le retient, est retirée. Tendez un ruban adhésif devant les deux jambes du berceau, en bas, loin des fusibles. La plaque latérale A est retirée aussi : le ruban va donc de l'extérieur de la plaque latérale B jusqu'au moteur AD. Entre la jambe et ce moteur, il passe contre les fils de la bride : doublez-le à cet endroit d'un autre morceau, colle contre colle. Laissez-le jusqu'à la fermeture de la plaque inférieure ;
    - recouchez la monture sur la plaque latérale B, la platine au-delà du bord de la table : elle doit tourner librement. Tenez l'adaptateur USB et son câble à l'écart de la grande poulie DEC. Tournez l'axe DEC à la main, lentement, de −180° à +180°, puis revenez en position home ;
    - **retirez le ruban isolant de l'adaptateur.** Contrôlez de nouveau qu'il n'y a aucun bip entre le + de la prise XT60 et chacune des quatre pastilles de l'adaptateur.
25. Si l'entretoise de 11 mm est déjà sur la carte principale, passez à l'étape 27. Sinon, retirez la vis M3x6 du coin de cette carte, près du bornier du moteur DEC. Approchez la plaque supérieure de la monture, sans tirer sur les câbles. Branchez l'adaptateur sur U13, son trou au-dessus de ce coin, et mesurez l'espace entre les deux cartes : 11,2 mm attendus. Débranchez-le.
26. Mettez l'**entretoise de 11 mm** (C23) à la place de la vis. Si votre mesure est différente, prenez une entretoise de la bonne longueur.
27. Collez du ruban polyimide sur le moteur DEC, en face de l'adaptateur : d'après le calcul, il ne reste que 0,1 mm à cet endroit.
28. Avec le kit Alimentation, mettez F2 : 5 A.
29. Une deuxième personne tient la plaque supérieure **ouverte de 6 cm, comme une porte**, comme à l'étape 6, jusqu'à la fin de l'étape 30. Si un fil ou un câble se tend, refermez un peu la porte : ne tirez jamais dessus. Dans cet ordre :
    - attachez de nouveau les câbles des moteurs à l'entretoise, la tête du collier du côté opposé au moteur DEC ;
    - revissez les deux fils jaunes du frein sur P3, dans un sens ou dans l'autre. Avec le kit Alimentation, ils passent dans la fenêtre du berceau. Sans ce kit, retirez d'abord le ruban de l'étape 9 et faites-les monter entre les deux moteurs, côte à côte, sans boucle du côté de la poulie DEC. Tenez-les là avec un collier fin ;
    - avec le kit Alimentation, retirez le ruban de la fiche de IN1, puis faites les étapes 42 et 43 du [guide du kit Alimentation](../power/README.fr.md#refermer-le-haut) : contrôlez le +, branchez la fiche, couchez le condensateur, tenez le câble dans son attache. Avec la [carte-fiche IN1](../power/in1-plug.fr.md#dans-la-monture), suivez sa page.
30. Branchez l'adaptateur sur U13 et vissez-le sur son entretoise avec la vis M3x6. Si son trou n'est pas en face de l'entretoise, l'adaptateur est à l'envers : retirez-le.
31. Fermez la plaque supérieure comme à l'étape 45 du [guide du kit Alimentation](../power/README.fr.md#refermer-le-haut), avec ou sans ce kit : elle dit où va le mou des fils, quel bord doit arriver le premier, et comment attacher les câbles des moteurs. Ici, la petite vis M3x5 de la plaque latérale B est contre la table : mettez d'abord les 2 M4x6, puis couchez un moment la monture sur le côté platine pour mettre cette vis. Revenez ensuite sur la plaque latérale B. **Sans le kit Alimentation,** repliez d'abord le mou du câble de IN1 à plat derrière le moteur DEC, et collez-le aussi avec du ruban polyimide. Si l'adaptateur touche le moteur DEC, ne forcez pas : débranchez-le et limez son bord près du trou de vis, de **0,2 mm au plus**.

<a name="boucle-usb"></a>

### Régler la boucle du câble USB

<img src="pictures/usb-loop.fr.png" width="820" alt="Deux vues du câble USB contre le moteur AD : il sort du tube DEC, passe sous les deux colliers longs, fait une boucle en bas, repasse sous les deux colliers et monte à l'adaptateur">

32. (PCB09. Avec la carte de liaison, prenez les longueurs de [sa page](link-board.fr.md#sur-la-monture).) Réglez d'abord le câble sous le **collier du haut**. Du bout des doigts, faites-le glisser jusqu'à ce que son ruban soit sous ce collier, sur la partie qui monte vers l'adaptateur. Ne tirez ni sur le tube ni sur l'adaptateur. Du collier du haut à la fin de la gaine : **44 mm, 45 mm au plus, jamais moins de 44**. À 46 mm, il ne reste parfois que 1,2 mm jusqu'à la poulie DEC (calculé). Au-dessus de ce collier, il n'y a pas de mou. Tout le mou va dans la boucle du bas, environ 52 mm de câble. Entre le tube et ce collier, environ 24 mm.
33. Serrez les colliers l'un après l'autre, sans écraser la gaine :
    - serrez **le collier du haut** et coupez son bout ;
    - fermez ensuite **le collier du bas** sur le câble, là où il passe déjà, et coupez son bout. Ne redressez pas le câble et ne tirez pas dessus : ses deux brins penchent de quelques millimètres vers la plaque latérale A, c'est normal.
34. Avec le kit Alimentation, vérifiez que le ruban de l'étape 24 retient toujours le berceau. Tournez l'axe DEC à la main de −180° à +180°, lentement, 20 fois, et regardez la boucle. Il doit rester plus de **2 mm** entre le câble et la grande poulie DEC, partout. S'il reste moins, refaites les deux colliers longs avec des neufs : l'étape 35 dit comment, avec et sans le kit Alimentation. Avec le kit Home, le câble passe à environ 1 mm du moyeu du drapeau : ce moyeu tourne avec le tube. **Finissez en position home :** la rainure parallèle à l'axe AD, et le tiroir du même côté qu'avant l'essai. À −180° ou à +180°, la platine paraît bien placée, mais le tiroir est de l'autre côté et les fils sont tordus d'un demi-tour.
35. Passez encore une fois le carton de 0,5 mm entre le tube DEC et la grande poulie, partout où vous pouvez l'atteindre, maintenant que les fils sont attachés. **S'il coince, ne faites pas tourner les moteurs :** les fils 12 V ou le câble USB tirent sur le tube. **Avec les drapeaux du kit Home,** le carton ne passe plus : faites le contrôle à l'œil de l'étape 19 de [son guide](../homing/README.fr.md#les-deux-axes).
    - **Avec le kit Alimentation,** une fois le berceau en place, vous ne pouvez refaire ni le collier B ni les deux colliers longs. Faites les étapes 2 à 6, puis 12 à 14, de [Sortir le tiroir](#sortir-le-tiroir) : elles libèrent les fils, les attachent de nouveau sans tirer, et finissent par cet essai.
    - **Sans ce kit,** coupez le collier qui tire, refaites-le sans tirer, et recommencez l'essai. Pour le câble USB, coupez les deux colliers longs, passez-en deux neufs comme à l'étape 19, puis reprenez à l'étape 32.

### Fermer la monture

36. Faites le [contrôle des câbles](../README.fr.md#controle-cables). Remettez ensuite la plaque latérale A : 3 M4x6 et sa petite vis M3x5. Si la vôtre est une M3x6, vérifiez que sa tête est bien à plat. Vérifiez l'équerrage avant de serrer.
37. Mettez un peu de graisse dans les trous où glissent les mâchoires. **N'en mettez pas sur le filetage des molettes :** un filetage gras serre beaucoup plus fort pour le même effort. Remettez les mâchoires, les ressorts, les rondelles et les molettes. Des molettes de moins de 28 mm sont préférables.
38. Couchez la monture sur le côté platine, ouverture vers le haut. **Avec le kit Alimentation :**
    - retirez le ruban du berceau ;
    - les deux cales du berceau doivent être sur la table, pas dans la monture ;
    - F2 et IN1 sont de nouveau branchés. Alimentation toujours débranchée, refaites les contrôles au multimètre « Avant toute mise sous tension » du [guide du kit Alimentation](../power/README.fr.md#controles), cette fois avec F2.
39. Posez une bande de papier sur les demi-tours des fils et présentez la plaque inférieure. **Sans le kit Alimentation,** posez-la sur la XT30 et le porte-fusible, derrière le moteur DEC. Le papier doit encore glisser. Sinon, repliez le fil ou déplacez la pièce qui appuie.
40. Montez la plaque inférieure : 2 M4x6 et 2 M3x5. Faites ensuite le reste des [contrôles](#controles).

**Si vous gardez la bride de sortie v2.0 et utilisez sa prise d'alimentation :** les molettes passent maintenant plus bas. Utilisez une fiche d'alimentation coudée et attachez le câble d'alimentation à moins de 55 mm de l'axe AD.

<a name="plaques-arret"></a>

### Plaques d'arrêt

Elles retiennent le télescope si les deux molettes se desserrent, mais seulement avec une **vis qui dépasse de 3 à 8 mm sous chaque bout de la queue d'aronde du télescope**.

- **Queue d'aronde Losmandy :** montez les deux plaques, chacune avec deux vis M5x12 (clé de 3 mm), avec du frein-filet, serrées à 4 N·m. C'est la valeur du guide du kit Alimentation pour la même vis : elle n'est pas calculée pour cet endroit. La vis placée sous la queue d'aronde bute contre la plaque.
- **Queue d'aronde Vixen :** retirez les plaques. La vis placée sous la queue d'aronde bute contre le bout de la platine.

## Firmware

Quand un faisceau de platine est branché, la prise USB de la carte principale ne fonctionne plus. Mettre `HEMY_USB_FULL_SPEED` sur `ON` devrait rendre les deux prises utilisables : c'est calculé, pas essayé sur une monture. Lisez d'abord la [section USB du guide de câblage](../../../../hemy-v2.0/wiring.md#usb) (en anglais). **Un seul ordinateur à la fois, sur l'une ou l'autre prise.** Avec la [carte de liaison](link-board.fr.md), laissez cette option sur `OFF` : les deux prises marchent, et la carte mère a la priorité.

L'USB n'alimente pas la carte : il vous faut donc l'alimentation 12 V pour flasher. Faites d'abord les [contrôles](#controles) du 12 V. Pour flasher avec le faisceau branché, utilisez la prise de la platine.

<a name="controles"></a>

## Contrôles avant de monter un télescope

**Monture encore ouverte, adaptateur USB encore débranché de U13.** Avec le kit Alimentation, F2 est retiré et IN1 débranché. Sans lui, laissez l'interrupteur de la monture éteint. Dès que l'alimentation est branchée, les cartes sont sous tension : gardez les outils, vos manches et vos doigts à distance.

- [ ] **Alimentation débranchée, rien de branché sur la platine.** Multimètre sur la prise XT60 de la platine : aucun bip qui dure entre son + et son −, ni entre son + et du métal nu de la monture (une entretoise en laiton). Un bip très court est normal : des condensateurs se chargent. Si le bip dure, ne mettez rien sous tension et cherchez le court-circuit. **Avec le kit Alimentation,** faites aussi les contrôles « Avant toute mise sous tension » de [son guide](../power/README.fr.md#controles), sauf sur F2, qui est encore retiré
- [ ] Fusible sur le câble d'alimentation, près de la batterie : 15 A avec le kit Alimentation, **5 A sans lui**
- [ ] Première mise sous tension avec une alimentation 12 V limitée à 1 A
- [ ] 12 V et bonne polarité sur la prise XT60 et sur les deux prises jack
- [ ] Montez la limite de l'alimentation à 5 A. La prise XT60 fournit 3 A pendant 10 minutes (2,5 A sans le kit Alimentation, à cause de son fusible de 3 A) : cela prouve que le gros fil de masse est bon. Si ce fil casse, tout le courant revient par le fil de masse USB, très fin, qui surchaufferait, et aucun fusible ne fondrait

**Débranchez l'alimentation, puis finissez le montage à partir de l'[étape 24](#fermer-le-haut).** Les contrôles suivants se font monture fermée.

- [ ] Alimentation limitée d'abord à 1 A, puis à 5 A. Réglez la date, l'heure et votre position, ou attendez le GPS, puis lancez le suivi. **Vous devez entendre le frein AD se libérer :** vous avez débranché ses fils. Sinon, ne déplacez pas l'axe AD : débranchez l'alimentation et contrôlez les deux fils sur P3
- [ ] Ordinateur sur la prise principale seulement : moins de 0,8 V sur la prise USB-C de la platine
- [ ] Chaque prise USB seule, pendant une heure, avec l'axe DEC en mouvement
- [ ] Une heure au plein courant annoncé : connecteurs tièdes au plus. **Avec le kit Alimentation**, cette platine amène F3 et la carte à fusibles à leur courant le plus élevé. Mesurez les deux, même si vous l'avez fait avec l'ancienne platine : les [contrôles du guide du kit Alimentation](../power/README.fr.md#controles) disent comment, et donnent les limites
- [ ] Tour DEC complet, molettes serrées, puis ouvertes de 8 mm : rien ne se touche
- [ ] Les 12 vis repérées, les mâchoires bougent librement, une vis montée sous chaque bout de la queue d'aronde du télescope
- [ ] Axe DEC équilibré : l'assise est 2 mm plus loin qu'avant
- [ ] [Essai du frein](../../../../hemy-v2.0/assembly.fr.md#etape-18) réussi, ou télescope dans la limite donnée en haut de cette page
- [ ] Première fois avec le télescope : tube tenu à la main à la mise sous tension. Le frein AD s'ouvre pendant environ 1,5 s, et l'axe DEC n'a pas de frein
- [ ] Avec le télescope, la caméra et les câbles, tube tenu à la main : allez lentement à chaque limite AD et tournez l'axe DEC sur toute sa course. Gardez 30 mm entre la caméra et le trépied. S'il y a moins, réduisez les limites de méridien de 60 à 30 minutes (`:SXE9,30#` et `:SXEA,30#`). Ne les réglez jamais au-dessus de 60 minutes (15°). Faites aussi la dernière ligne de la [liste de contrôle finale](../../../../hemy-v2.0/assembly.fr.md#controle-final), sur la place libre autour de l'axe AD

## Utilisation

- **Avant d'allumer, regardez aussi l'axe DEC :** rainure parallèle à l'axe AD, tiroir du côté noté à l'étape 12 du montage. S'il est de l'autre côté, ramenez l'axe d'un demi-tour par le même chemin.
- **Alimentation : 12 V, de 11 à 15 V, jamais 19 V.** Les prises de la platine la reçoivent directement.
- **Prise XT60 :** boîtier d'alimentation, résistances chauffantes contre la buée, tout ce qui dépasse 4 A. Le + est du côté du bout carré du connecteur, à gauche vu de l'extérieur. Contrôlez-le au multimètre avant de brancher un appareil.
- **Prises jack 5,5 × 2,1 mm :** 4 A au plus chacune, + au centre. Sans le kit Alimentation, restez en dessous d'environ 2,4 A pour toute la platine : son fusible n'est que de 3 A. Utilisez des fiches dont le corps fait moins de 11,5 mm d'épaisseur. N'utilisez pas de fiches 5,5 × 2,5 mm : elles entrent, mais font mauvais contact.
- **Les prises sont sous tension dès que l'alimentation est branchée**, même quand l'interrupteur de la monture est éteint.
- **Ne tirez jamais sur les câbles branchés sur la platine.** Attachez-les au télescope ou à la platine, avec un peu de mou.
- **Après la première nuit, puis une fois par an,** faites le [contrôle des câbles](../README.fr.md#controle-cables), plaque inférieure retirée.
- **Une fois par an, refaites l'essai à 3 A** des [contrôles](#controles), monture ouverte comme la première fois : faites les étapes 1 et 3 à 7 du montage. Avec le kit Alimentation, retirez F2. Sans lui, contrôlez le + du câble de IN1 et rebranchez-le. Préparez avant les colliers neufs de [Sortir le tiroir](#sortir-le-tiroir), pour le cas où la plaque supérieure est ouverte. Après l'essai :
  - **avec le kit Alimentation,** remettez F2 (5 A), puis faites les étapes 3 à 5 et 12 à 15 de [Sortir le tiroir](#sortir-le-tiroir) : il faut sortir le berceau avant de pouvoir poser deux colliers longs neufs ;
  - **sans ce kit,** faites les étapes 19, 20, 29 à 36 et 38 à 40 du montage.

<a name="sortir-le-tiroir"></a>

## Sortir le tiroir avec le kit Alimentation

Le tiroir demande **25 mm de course** devant la platine. Les fils attachés ne le permettent pas : libérez-les d'abord. Il vous faut deux colliers neufs de 2,5 × 150 mm (B et C), deux de 2,5 × 100 mm (D et fils du frein), et deux de 3,6 × 300 mm (câble USB). Si vous ouvrez la plaque supérieure, ajoutez-en deux de 2,5 × 100 mm (câbles des moteurs).

1. Télescope retiré, les deux axes en position home. Débranchez l'alimentation et les câbles USB.
2. Couchez la monture côté platine, ouverture vers le haut. Retirez la plaque inférieure, puis la plaque latérale A. **Si vous allez toucher à la carte USB, à son câble ou à l'adaptateur,** ouvrez aussi la plaque supérieure maintenant, comme aux étapes 5 à 7 du montage.
3. Coupez le collier D, sur l'entretoise en laiton du moteur AD, et le petit collier des fils du frein.
4. Sortez le berceau de 10 mm. Coupez les colliers B et C.
5. Sortez le berceau de 35 mm au plus. Séparez `PLATINE`. Laissez `ENTRÉE` reliée.
6. Coupez les deux colliers longs du câble USB, autour du moteur AD, s'ils y sont encore. Si la plaque supérieure est fermée, laissez l'adaptateur sur U13.
7. Retirez les deux vis M3x8 du tiroir. Sortez le tiroir de 25 mm, et poussez en même temps les fils 12 V et le câble USB dans le tube, depuis l'intérieur de la monture. Ne tirez jamais sur les fils.
8. Faites votre réparation. F4 et F5 se changent par-dessous. **Si vous avez touché à la carte USB, à son câble ou à l'adaptateur,** faites les étapes 25 et 26 de l'établi maintenant, tant que le tiroir est sorti. La plaque supérieure doit être ouverte pour cela. Si elle est encore fermée, remettez d'abord le berceau à sa place : quand il est sorti de 35 mm, les fils du frein et le câble de IN1 sont trop courts pour ouvrir la plaque.
9. Enfoncez le tiroir. Vérifiez que les deux fils 12 V font toujours leur boucle, à 5 mm au moins sous la tablette. Mettez les deux vis M3x8.
10. Vérifiez que le ruban jaune est toujours à 43 mm du bout du tube, et la gaine tressée à moitié dans le tube.
11. Refaites les [contrôles au multimètre](#controles-multimetre) du côté 12 V. Il ne doit pas y avoir de bip non plus entre le + de la prise XT60 et la coque métallique de la prise USB-C.
12. Passez deux colliers longs neufs autour du moteur AD et du câble USB, comme aux étapes 19 et 20 du montage. Ne les serrez pas encore.
13. Enfilez deux colliers neufs B et C dans l'écran des fils, puis faites les étapes 17 à 38 du [guide du kit Alimentation](../power/README.fr.md#attacher-les-fils-et-pousser-le-berceau) :
    - **si la plaque supérieure est encore fermée,** sautez les étapes 19 et 20 : IN1 et les fils du frein sont encore branchés ;
    - **si vous l'avez ouverte,** faites toutes ces étapes, puis les étapes 39 à 45 de ce guide : elles rebranchent tout et referment le haut.
14. Retenez le berceau avec du ruban et couchez la monture comme à l'étape 24 du montage. Puis [réglez de nouveau la boucle du câble USB](#boucle-usb) et refaites son essai au carton.
15. Fermez la monture, comme aux étapes 36 et 38 à 40 du montage.

**Sans le kit Alimentation,** le travail est le même, sans le berceau : coupez le collier de l'entretoise du frein et séparez la XT30. Il vous faut seulement trois colliers neufs : un de 2,5 × 100 mm et deux de 3,6 × 300 mm. Si vous ouvrez la plaque supérieure, ajoutez-en trois de 2,5 × 100 mm, pour les câbles des moteurs (2) et les fils du frein, et refermez-la comme aux étapes 29 à 31 du montage. Le ruban jaune est à 65 mm, et vous attachez de nouveau la paire comme à l'étape 22 du montage. Avant de brancher l'alimentation, refaites le premier des [contrôles](#controles).

**Pour enlever tout à fait le tiroir,** il y a deux moyens, tous deux avec l'adaptateur débranché de U13, donc plaque supérieure ouverte :

- dessoudez l'adaptateur USB **et** la XT30 : ni l'un ni l'autre ne passe entre le tube et le tiroir ;
- ou retirez la platine, dévissez le tube et faites-le glisser hors des câbles, comme à l'étape 17 du montage.

Si vous avez dessoudé un fil, refaites **tous** les [contrôles au multimètre](#controles-multimetre) avant de brancher l'adaptateur sur U13.

<a name="retour"></a>

## Revenir à la v2.0

Gardez l'ancienne platine avec sa carte, ses câbles et sa fiche à 2 broches. Il vous faut aussi trois colliers neufs de 2,5 × 100 mm, pour les câbles des moteurs (2) et les fils du frein. Si vous gardez le kit Alimentation, ajoutez-en un de 2,5 × 100 mm (D) et deux de 2,5 × 150 mm (B et C).

1. Ouvrez la monture comme aux [étapes 1 à 9](#ouvrir). N'oubliez pas les deux colliers longs du câble USB, à l'étape 6.
2. Coupez les colliers de la paire 12 V s'ils y sont encore. Sans le kit Alimentation, retirez aussi le câble de IN1.
3. Couchez la monture sur la plaque latérale B, comme à l'étape 10 du montage. Retirez les 12 vis M3x30. Sortez la nouvelle platine avec son tube et ses câbles, sans tirer dessus.
4. Si vous aviez repris l'adaptateur USB de l'ancienne platine, dessoudez-le du câble de la nouvelle platine et ressoudez-le à l'ancien câble, d'après les **noms** des pastilles. Remontez ensuite l'ancienne platine avec ses vis M3x30 de classe 12.9, comme à l'[étape 12 du guide v2.0](../../../../hemy-v2.0/assembly.fr.md#etape-12) : 9 vis, 1,8 N·m.
5. L'ancienne platine n'a pas de tube : ses fils 12 V frottent, à toutes les longueurs, sur le bord de l'alésage de la poulie DEC, qui tourne 100 fois plus vite que l'axe. Avant de les souder ou de les brancher, glissez une gaine tressée dessus, dans tout l'arbre. Regardez-les régulièrement.
6. Branchez ses fils 12 V :
   - **vous n'avez pas le kit Alimentation, ou vous le retirez aussi :** fiche à 2 broches, avec un fusible en ligne de **3 A** sur le +, puis IN1. F0 fait **5 A** ;
   - **vous gardez le kit Alimentation :** XT30 mâle, comme dans le guide du kit Alimentation : [Préparer les fils dans la monture](../power/README.fr.md#préparer-les-fils-dans-la-monture). **Remettez F1 à 3 A :** les pistes fines de l'ancienne platine surchaufferaient avant qu'un fusible de 10 A ne fonde. F0, F2 et F3 ne changent pas.

   Avant de brancher quoi que ce soit sur IN1, `PLATINE` ou U13, faites les contrôles au multimètre de ce faisceau : avec la fiche à 2 broches, ceux du [guide de câblage v2.0](../../../../hemy-v2.0/wiring.md#saddle-harness) (en anglais) ; avec la XT30, ceux du [schéma de câblage](../wiring/README.fr.md#contrôle-au-multimètre). Contrôlez aussi qu'il n'y a aucun bip entre le + et le − de la prise jack de la platine.
7. Refermez la monture, alimentation débranchée :
   - **vous gardez le kit Alimentation :** enfilez deux colliers neufs B et C, comme à l'étape 41 de l'établi de son guide, puis faites ses étapes 17 à 46, à partir de [Attacher les fils et pousser le berceau](../power/README.fr.md#attacher-les-fils-et-pousser-le-berceau). Avant de fermer la plaque inférieure, faites ses étapes 52 et 53, puis ses [contrôles](../power/README.fr.md#controles) « Avant toute mise sous tension » ;
   - **sans ce kit :** attachez les câbles des moteurs et branchez les fils du frein comme à l'étape 29 du montage, puis fermez comme à l'[étape 16 du guide v2.0](../../../../hemy-v2.0/assembly.fr.md#etape-16) ;
   - remettez les mâchoires, les ressorts, les rondelles et les molettes.
8. Comparez tous vos fusibles avec le [tableau des kits](../README.fr.md#quels-fusibles-quel-courant). À la première mise sous tension, limitez l'alimentation à 1 A. Avant de déplacer l'axe AD, vous devez entendre son frein se libérer.
9. Équilibrez de nouveau l'axe DEC : l'assise est 2 mm plus bas. Faites ensuite la [liste de contrôle finale](../../../../hemy-v2.0/assembly.fr.md#controle-final) du guide v2.0.

Ce kit n'a pas de réglage de firmware à lui. Pour retirer aussi le kit Alimentation, suivez également [Revenir à la v2.0](../power/README.fr.md#revenir-à-la-v20) dans son guide.
