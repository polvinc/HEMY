# Kit Alimentation – bride de base et fusibles

*[In English](../../../../upgrades/power/README.md) · [Tous les kits](../README.fr.md)*

Ce kit remplace la bride de sortie (A11), la pièce qui relie l'axe AD à la plaque Vixen. Il ajoute aussi un fusible de 15 A juste derrière la prise d'alimentation, et une petite carte à fusibles dans la monture.

<img src="../../../../upgrades/power/pictures/base-flange.png" width="760" alt="Quatre vues de la nouvelle bride de base, en rouge : prise XT60 avec son câble, bras qui retient ce câble, boîtier blanc à capot bleu du fusible d'entrée, plaque Vixen en dessous, et tube fixe au centre avec une encoche à son bout">

<img src="../../../../upgrades/power/pictures/fuse-board.png" width="640" alt="Vue 3D de la monture sans sa plaque inférieure ni son moteur AD : la carte à fusibles, verte, est posée dans un berceau blanc imprimé, avec les deux fusibles en bas. Des fils de couleur en partent, sont attachés à l'écran des fils et se terminent sur deux paires de connecteurs jaunes, ENTRÉE et PLATINE, côte à côte au-dessus de la grande poulie">

> [!IMPORTANT]
> **Conçu et calculé, jamais construit ni essayé.** La bride porte toute la monture et votre télescope. Le fusible d'entrée et la carte à fusibles conduisent jusqu'à 10,5 A. Avant d'utiliser ce kit, faites vérifier la conception et votre travail par une personne qualifiée.

> [!WARNING]
> **Ces kits n'augmentent pas la charge que la monture peut porter.** Ne dépassez pas **10,7 kg à 48° de latitude, 9,8 kg à 43°**, tant que votre propre monture n'a pas réussi l'[essai du frein](../../../../hemy-v2.0/assembly.fr.md#etape-18). Un télescope de 15 kg demande plus de couple que la meilleure valeur calculée pour le frein AD : il pourrait basculer vers le bas quand le courant est coupé.

## Ce qui change

| | Bride v2.0 | Kit Alimentation |
|---|---|---|
| Prise d'alimentation | jack 5,5 × 2,1 mm, 5 A, sur une petite carte | **XT60**, vissée au métal, fils soudés directement dessus |
| Câble quand l'axe AD tourne | la prise est sur la partie fixe, mais son câblage n'a jamais été documenté | prise sur la partie fixe, avec un bras pour un collier plastique : c'est le collier qui retient le câble, pas le connecteur |
| Fils dans l'axe AD | libres dans un arbre qui tourne 100 fois plus vite | dans un tube fixe |
| Protection | aucune avant la carte principale | inversion de polarité, pointes de tension, **un fusible juste derrière la prise, un pour la platine et un pour la monture** |
| Connecteurs dans la monture | une fiche à 2 broches | `ENTRÉE` a trois contacts et `PLATINE` en a deux : ils sont prévus pour ne pas entrer l'un dans l'autre |
| Courant | 3 A pour la monture et environ 2,4 A pour la platine | 3 A pour la monture et **7,5 A pour la platine** (avec le kit Platine) |
| Perçage dans la monture | – | aucun : le berceau de la carte à fusibles se clipse sur deux entretoises en laiton |
| Hauteur | 19 mm | 22 mm : la monture est 3 mm plus haute |

### Marges calculées

Une marge de 2 veut dire que, d'après le calcul, la pièce tient deux fois la charge. Le projet vise 2, et 4 pour la bride.

| Pièce | Charge | Marge |
|---|---|---|
| Bride | télescope de 15 kg | 7,8, et elle bouge de 0,013 mm |
| Bras du câble | traction de 150 N | 5,4 |
| Tube passe-câble, en PA12 par SLS | 20 N de côté à son bout, trois directions | 2,40 / 2,29 / 2,31 |
| Boîtier du fusible d'entrée | fusible tiré avec 50 N, boîtier à 70 °C | 2,1 |
| Boîtier du fusible d'entrée | fusible poussé, boîtier à 70 °C | 3,5 |
| Boîtier du fusible d'entrée | monture soulevée par le boîtier avec 100 N | 3,0 |
| Boîtier du fusible d'entrée | boîtier tiré vers l'extérieur avec 100 N | 2,04 |
| Capot du boîtier du fusible d'entrée | choc de 100 N | 2,0, estimation grossière |
| Berceau de 12 mm | ses écrous serrés, à 70 °C / fil tiré / fusible tiré | 2,2 / 4,6 / 2,75 |
| Berceau de 11 mm | les trois mêmes charges | 2,1 / 4,45 / 2,36 |
| Écran des fils | fil tiré | 2,6, estimation grossière |

- La charge de la bride n'est pas la charge que la monture peut porter : voir la limite ci-dessus.
- **Une mauvaise impression change tout.** Si les couches tiennent mal, le calcul donne la casse du tube à 17 N. Il donne celle du boîtier du fusible vers 32 N quand vous tirez le fusible, à 61 N quand on tire le boîtier vers l'extérieur, et à 67 N pour un choc sur son capot. C'est pour cela que le PA12 par SLS est le premier choix pour ces pièces. Le boîtier n'est pas une poignée : **ne soulevez jamais la monture par lui.**
- **Les 20 N du tube sont un chiffre de résistance, pas une charge à utiliser.** Avec 20 N, son bout bouge d'environ 1,2 mm. Il n'a que 1,5 mm d'air autour de lui, dans un arbre qui tourne 100 fois plus vite que l'axe. **Ne tirez jamais sur un fil ou un câble, surtout moteurs en marche, et jamais de côté au bout du tube.**

Dans le modèle 3D, avec des molettes de 32 mm, la nouvelle platine passe à 4,6 mm de la pièce du kit la plus proche, et à 5,0 mm du boîtier du fusible, capot fermé. La platine v2.0, avec ses molettes ouvertes de 8 mm, ne passe qu'à 2,6 mm. Des molettes plus grandes pourraient toucher : restez en dessous de 28 mm, comme le demande le guide de montage v2.

## Avant de commander : mesurez

Suivez les [règles pour tous les kits](../README.fr.md#regles) : télescope retiré, alimentation débranchée. Ne commandez pas le métal et n'imprimez rien avant d'avoir ces mesures.

### Derrière le moteur DEC : choisir le berceau

1. Retirez la plaque inférieure.
2. Posez un réglet en acier en travers de l'ouverture, sur la tranche des deux plaques latérales. Avec la tige de profondeur d'un pied à coulisse, mesurez du dessus du réglet jusqu'au point le plus haut du dos du moteur DEC, têtes de vis comprises. Mesurez à trois endroits et gardez la plus petite valeur.
3. **Retirez de cette valeur l'épaisseur du réglet, puis l'épaisseur de la plaque inférieure** (2,0 mm dans le modèle 3D : mesurez la vôtre), car cette plaque s'appuie plus bas que la tranche. Exemple : 14,9 mm lus, moins 0,9 mm de réglet, moins 2,0 mm de plaque, font 12,0 mm. Le résultat est la profondeur, c'est-à-dire la place entre le moteur et l'intérieur de la plaque.
4. Choisissez le berceau :

   | Profondeur obtenue à l'étape 3 | Ce qu'il faut imprimer |
   |---|---|
   | **11,6 mm ou plus** | Le berceau gravé **12**. 12 mm est la profondeur du modèle 3D |
   | **de 10,9 à 11,6 mm** | Le berceau gravé **11**. Il demande une deuxième feuille isolante, des queues de soudure plus courtes et pas de mousse : chaque étape concernée le dit plus bas |
   | **moins de 10,9 mm** | Aucun des deux. **Ne montez pas la carte à fusibles à cet endroit**, et [écrivez-nous](https://github.com/polvinc/HEMY/issues) |

5. Vérifiez qu'aucun fil de moteur ne passe dans cet espace. Si les deux fils jaunes du frein ou le câble 12 V de la nouvelle platine y passent, vous les déplacerez en montant le berceau.
6. Mesurez les entretoises en laiton du frein : **5 mm** sur plats. Si elles sont différentes, n'imprimez pas le berceau : écrivez-nous.
7. Regardez ce qui est branché sur IN1, et prenez une photo. Notez si IN1 est une prise femelle, comme sur les photos du guide v2.0, ou s'il a des broches : la fiche à acheter en dépend.

### Réducteur AD : ancienne bride retirée

1. Si un câble sort de l'axe AD, débranchez-le d'abord de IN1, comme à l'étape 4 du [montage](#montage).
2. Retirez la plaque Vixen, puis les 12 vis M3x30 et l'ancienne bride.
3. Regardez la couronne de sortie. Comptez **16 trous taraudés libres et 4 vis noyées**, à 90° l'une de l'autre. Ne touchez jamais à ces quatre vis. Si vous comptez autre chose, ne commandez pas : écrivez-nous.
4. Mesurez le bossage rond au centre de la couronne : **45,0 mm** attendus. L'alésage de la nouvelle bride fait 45,1 mm +0,05/0. Si votre bossage est plus grand, ne commandez pas : écrivez-nous.
5. Mesurez l'arbre creux : **19 mm** à l'intérieur. S'il est plus petit, ne commandez pas : il tourne autour du tube avec 1,5 mm d'air seulement.
6. Mesurez de combien l'arbre creux dépasse de la couronne : **8,5 mm** attendus. Au-dessus de 8,7 mm, ne commandez pas : l'arbre ne tourne qu'à 1 mm au-dessus de la plaque du tube passe-câble.
7. Regardez la tête de chaque vis M3x30. Vous ne pouvez la reprendre que si elle porte la marque **12.9**.

### Connecteurs : à acheter d'abord, et à mesurer

1. **XT60E1-M.** Vissez une vis M2,5 à la main dans chaque oreille : elle doit prendre dans un **écrou en métal**. La XT60E-M, sans le 1, lui ressemble, mais elle n'a pas d'écrous et ne convient pas.
2. Mesurez-la : 20,0 à 20,5 mm entre les deux vis, oreilles d'environ 4 mm d'épaisseur, col avant de 15,8 mm de large et 8,4 mm de haut au plus.
3. Essayez les connecteurs tant qu'ils sont libres. La MR30 femelle ne doit pas entrer dans la XT30 mâle, et la XT30 femelle ne doit pas entrer dans la MR30 mâle. Essayez chaque paire dans les deux sens. Si l'une d'elles entre, n'utilisez pas ces connecteurs.

## Commander les pièces

### Pièces usinées et imprimées

| Pièce | Quantité | Matière | Fichier |
|---|---|---|---|
| Bride de base | 1 | 6061-T6, anodisée, filetages et alésage central masqués | [STEP](../../../../upgrades/power/step/PW-01%20Base%20flange.step) et [plan, en anglais](../../../../upgrades/power/drawings/PW-01%20Base%20flange.pdf) |
| Tube passe-câble | **2** : un à monter, un de rechange | **PA12 par SLS**, ou tourné en POM. Jamais imprimé avec du filament | [STEP](../../../../upgrades/power/step/PW-02%20Cable%20tube.step) |
| Couvercle de la prise | 1 | PA12 ou ASA | [STEP](../../../../upgrades/power/step/PW-03%20Connector%20cover.step) |
| Boîtier du fusible d'entrée | 1 | **PA12 par SLS**, sinon ASA | [STEP](../../../../upgrades/power/step/PW-04%20Inlet%20fuse%20box.step) |
| Toit du boîtier du fusible d'entrée | 1 | comme le boîtier | [STEP](../../../../upgrades/power/step/PW-05%20Inlet%20fuse%20box%20roof.step) |
| Capot du boîtier du fusible d'entrée | **2** : un à monter, un de rechange | comme le boîtier, en bleu si possible : c'est la couleur d'un fusible de 15 A | [STEP](../../../../upgrades/power/step/PW-06%20Inlet%20fuse%20box%20cap.step) |
| Berceau de la carte à fusibles, gravé **12** | 1, pour une profondeur de 11,6 mm ou plus | ASA | [STEP](../../../../upgrades/power/step/PW-07%20Fuse%20board%20cradle%2012%20mm.step) |
| Berceau de la carte à fusibles, gravé **11** | 1 **à la place de l'autre**, pour une profondeur de 10,9 à 11,6 mm | ASA | [STEP](../../../../upgrades/power/step/PW-08%20Fuse%20board%20cradle%2011%20mm.step) |
| Écran des fils | 1 | ASA | [STEP](../../../../upgrades/power/step/PW-09%20Wire%20guard.step) |
| Cale haute, 10 mm | 1 | PETG ou ASA. Un outil : elle ne reste pas dans la monture | [STEP](../../../../upgrades/power/step/PW-10%20Upper%20spacer%2010%20mm.step) |
| Cale basse, 10 mm | 1 | PETG ou ASA. Un outil : elle ne reste pas dans la monture | [STEP](../../../../upgrades/power/step/PW-11%20Lower%20spacer%2010%20mm.step) |
| Feuille isolante, 45 × 40,5 mm | 1, ou **2** avec le berceau de 11 mm : la deuxième est coupée à 45 × 39,5 mm | polycarbonate ou polyester, 0,25 mm | [STEP](../../../../upgrades/power/step/PW-12%20Insulating%20sheet.step) |

Pas de PETG pour les pièces proches du fusible d'entrée ou de la carte à fusibles. Il ramollit vers 75 °C et, à plein courant, la carte à fusibles peut être environ 45 °C plus chaude que l'air qui l'entoure (estimation grossière).

Le [kit complet](../../../../upgrades/power/step/Power%20kit%20-%20base%20flange,%20complete.step) s'y trouve aussi, avec chaque pièce à sa place, sauf les deux cales. Il montre aussi les fils et les colliers.

> [!IMPORTANT]
> **Pour la bride, envoyez ensemble le fichier STEP et le plan de deux pages :** [plan, en anglais](../../../../upgrades/power/drawings/PW-01%20Base%20flange.pdf). Le fichier STEP ne dit pas quels trous sont taraudés. Le plan donne les filetages, les profondeurs et les tolérances. L'atelier doit trouver **6 trous** au fond du logement rond et un volume de **46 693 mm³** : cela montre qu'il a le bon fichier.

### Comment les imprimer

Le SLS ne demande ni supports ni sens d'impression. Sa tolérance courante est d'environ ±0,3 mm : c'est pour cela que vous commandez deux tubes. En ASA, imprimez les pièces pleines, dans le sens de ce tableau : les marges sont calculées pour lui.

| Pièce, en ASA | Sens | Supports |
|---|---|---|
| Boîtier du fusible d'entrée | à l'endroit, le dessous sur le plateau | sous la face avant, et sous le bec (le petit conduit des fils) |
| Toit du boîtier | à l'envers | sous sa languette |
| Capot du boîtier | les trois bords posés sur le plateau, la grande face gravée en haut | sous le moyeu de la charnière, et sous la lèvre |
| Berceau de la carte à fusibles | debout sur son bord haut, les fourches en haut, avec une bordure (brim) de 5 mm | partout, y compris sous les deux petites lèvres qui tiennent la carte. **Berceau de 11 mm : aucun dans les poches derrière la carte.** Bloquez-les dans le logiciel d'impression |
| Couvercle de la prise | à l'envers, le dessus plat sur le plateau | aucun |
| Écran des fils | debout sur son grand bord | aucun |
| Deux cales, PETG ou ASA, 3 parois, 40 % | la haute sur le côté, la basse à plat | aucun |

### Cartes à fusibles

Il y en a deux : la carte à fusibles, dans la monture, et une toute petite carte pour le fusible d'entrée. Les fichiers, les listes de composants et les tableaux des broches sont dans [kits/power/boards](../../../../upgrades/power/boards/README.md) (en anglais). Commandez les composants des cartes d'après ces listes : seuls les fusibles et les pièces de la petite carte sont répétés plus bas.

La carte à fusibles porte :

- un module Pololu 5388 : il bloque une alimentation inversée, et empêche les broches de la prise d'être sous tension si quelqu'un alimente la monture par un autre chemin ;
- une diode contre les pointes de tension (SMBJ18A) ;
- **F1**, platine, et **F2**, monture : des fusibles à lame MINI, en vente dans tous les magasins de pièces automobiles.

La petite carte porte **F3**, un fusible MINI de 15 A que vous atteignez de l'extérieur, sous le capot bleu. F3 protège les fils qui viennent après la prise. Il ne remplace pas **F0**, le fusible du câble d'alimentation.

**Option, prototype :** la [carte-fiche IN1](in1-plug.fr.md) donne au câble de la carte principale une fiche qui ne peut pas entrer à l'envers. Elle porte les deux condensateurs. Elle change les étapes 32 et 34 de l'établi, et les étapes 42 et 43 du montage.

Tous les fils, avec leurs broches, sont sur le [schéma de câblage](../wiring/README.fr.md). Il existe aussi en [PDF à imprimer](../wiring/wiring-diagram.fr.pdf).

### Autres pièces

Têtes bombées : ISO 7380-1, **sans collerette**. Têtes fraisées M3 : ISO 10642.

| Pièce | Quantité | Usage |
|---|---|---|
| Amass XT60E1-M, connecteur de panneau, **broches mâles, avec un écrou en métal dans chaque oreille** | 1 | Prise d'alimentation. Pas la XT60E-M |
| Amass XT60H-F, connecteur de câble, **contacts femelles** | 1 | Câble d'alimentation |
| Amass XT30U, mâle + femelle, 2 contacts | **1 paire, pas plus** | Fils `PLATINE` dans la monture. Une XT30 en trop pourrait finir sur `ENTRÉE` |
| Amass MR30-FB (femelle) + MR30-M (mâle), 3 contacts | 1 paire, plus 1 de rechange | Fils `ENTRÉE` dans la monture |
| Fiche pour IN1 : une barrette mâle 1 × 2, au pas de 2,54 mm, si IN1 est une prise femelle. Si IN1 a des broches : une fiche femelle à 2 voies, 3 A ou plus | 1 | Câble vers la carte principale. La fiche de la platine v2.0 sert encore quand vous préparez la carte |
| Fusibles MINI 3 A et 5 A | 2 de chaque | F1 avec une platine v2.0, et F2. Un en service, un de rechange |
| Fusibles MINI 15 A, bleus, d'une marque connue | 4 | F0 et F3, plus deux de rechange |
| Fusibles MINI 10 A | 2 | F1, **seulement avec la nouvelle platine**. Sinon, n'en achetez pas |
| Porte-fusible Keystone 3568-15, bleu (ou 3568, noir) | 1 | F3 |
| Petite carte du fusible d'entrée, 16 × 13,5 × 1,6 mm, cuivre 2 oz (70 µm) | 1 | F3 |
| Vis à tête cylindrique M3x30, **classe 12.9** | 12 | Bride. Ne reprenez les vôtres que si chaque tête porte la marque 12.9 |
| Vis à tête bombée M5x12, **acier de classe 8.8 ou plus** | 4 | Plaque Vixen. Elles remplacent des vis M5x10 |
| Porte-fusible MINI en ligne, 14 AWG | 1 | F0, sur le câble d'alimentation |
| Fiche ou cosses adaptées à votre batterie | 1 jeu | Autre bout du câble d'alimentation |
| Fil silicone 14 AWG, rouge et noir | 1,5 m de chaque | Câble d'alimentation |
| Fil silicone 16 AWG, rouge et noir, isolant prévu pour 200 °C | 1 m de chaque | Dans la monture |
| Fil silicone 18 AWG, rouge et noir, isolant prévu pour 200 °C | 0,3 m de chaque | Vers la carte principale |
| Condensateur électrolytique 100 µF 35 V, 8 mm de diamètre et 12 mm de long au plus, et condensateur céramique 10 µF 50 V | 1 de chaque | Soudés sur le câble vers la carte principale, près de la fiche IN1 |
| Vis à tête fraisée M3x6 | 8 | 6 pour le tube passe-câble, 2 pour le couvercle |
| Vis à tête bombée M3x20 | 1 | Boîtier du fusible d'entrée, à l'arrière. Une tête cylindrique convient aussi. **Jamais plus longue** |
| Vis à tête fraisée M3x8 | 1 | Boîtier du fusible d'entrée, à l'avant. **Jamais plus longue** : elle toucherait le fond de son trou avant de serrer le boîtier |
| Vis à tête cylindrique M2x12 | 1 | Charnière du capot bleu |
| Vis à tête fraisée M2,5x8, **ISO 14581, Torx T8** | 2 | XT60. Tête de **4,7 mm au plus : mesurez-la**, sinon elle touche la fiche du câble |
| Vis à tête bombée M3x4 | 2 | Carte à fusibles sur son berceau |
| Écrou **carré** bas M3, DIN 562, 5,5 × 5,5 × 1,8 mm | 2, plus 1 de rechange | Carte à fusibles sur son berceau. Pas d'écrou à six pans ici : à chaud, il écraserait le plastique |
| Rondelle M3, 0,5 mm d'épaisseur, **7 mm de diamètre au plus** (ISO 7089) | 2, **seulement avec le berceau de 11 mm** | Sous la tête de ces deux vis M3x4. Jamais une rondelle large : elle toucherait les pistes 12 V |
| Vis à tête bombée M3x8 et écrou bas M3 | 2 de chaque | Écran des fils sur le berceau |
| Mousse adhésive, 1 mm | 2 pastilles de 10 mm, **seulement avec le berceau de 12 mm** | Entre le berceau et le moteur DEC |
| Collier plastique 2,5 × 100 mm | 5, plus 3 de rechange | Colliers A et D, fils du frein, et câbles des moteurs (2) |
| Collier plastique 2,5 × 150 mm | 2, plus 2 de rechange | Colliers B et C. Un collier de 4 mm ne passe pas dans les fentes de l'écran |
| Collier plastique 3,6 × 300 mm | 2, plus 2 de rechange, **seulement si la nouvelle platine est déjà montée** | Câble USB, autour du moteur AD |
| Embase adhésive pour collier, 12 × 12 mm et 5 mm de haut au plus | 1 **si le câble de l'antenne Wi-Fi est libre**, avec un collier de 2,5 × 100 mm de plus. 1 **sans l'entretoise de l'adaptateur USB** | Câble Wi-Fi : règle 10 des [règles pour tous les kits](../README.fr.md#regles). Câbles des moteurs : étape 40 du montage |
| Collier plastique, 4 mm de large au plus | 1 | Câble d'alimentation, sur le bras de la bride |
| Gaine tressée extensible, PET, 6 mm | 0,1 m, ou **0,2 m** si vous gardez la platine v2.0 : l'arbre DEC fait environ 60 mm de long, poulie comprise | Autour des deux fils de la bride, au bout du tube. Avec la platine v2.0, aussi autour de ses fils 12 V |
| Gaine souple, 3 à 3,5 mm de diamètre intérieur | 15 mm | Fils jaunes du frein, à la sortie du frein |
| Ruban de 3 mm de large, blanc et jaune | quelques cm de chaque | Repères sur les fils : blanc pour la paire de la bride, jaune pour celle de la platine |
| Ruban polyimide | quelques cm | Jonction `ENTRÉE`, bout de la gaine tressée, gaine des fils du frein |
| Ruban double face, 0,1 mm d'épaisseur au plus | quelques cm | Feuille isolante |
| Cordelette de couleur vive | 0,3 m | Elle attache les deux cales ensemble |
| Attache isolée pour câble de 5 mm, trou M3, et vis à tête bombée M3x6 | 1 de chaque | Câble vers IN1, sous la tête de la vis du Teensy. La M3x6 remplace la M3x5 du Teensy |
| Bouchon pour jack de 5,5 mm | 1 | Prise jack de la carte principale, qui ne doit plus servir |
| Gaine thermorétractable, frein-filet moyen | – | |

Prenez du fil en cuivre, pas en aluminium cuivré. Vous gardez la plaque Vixen.

Outils : ceux de [tous les kits](../README.fr.md#regles), et :

- un pied à coulisse avec tige de profondeur, un réglet en acier, et une bande de carton de **0,5 mm** d'épaisseur et d'environ 10 mm de large ;
- une bande de plastique ou de carton de **1 mm** d'épaisseur, une bande de papier et du ruban adhésif ;
- des forets de 1,8, 2,0 et 2,2 mm, tenus à la main comme calibres ;
- un tournevis ou une clé dynamométrique couvrant 4 N·m, pour la plaque Vixen ;
- une clé Torx T8, une clé plate de 5,5 mm, une pince à bec long et une petite pince coupante ;
- un petit tournevis plat, au manche de 20 mm d'épaisseur au plus, pour la borne P3 du frein ;
- une pince à dénuder, une petite lime ronde et une lime plate fine ;
- une petite pince à fusibles MINI ou une pince plate, de 10 mm de large au plus ;
- 0,5 m de ficelle, une petite lampe, un petit miroir et une fine baguette en bois ;
- un thermomètre capable de mesurer une petite pièce (infrarouge ou à sonde) ;
- pour l'essai d'une heure, une alimentation 12 V qui donne au moins 11 A (6 A avec la platine v2.0), et une charge 12 V, charge électronique réglable ou lampes : environ 30 W avec une fiche 5,5 × 2,1 mm pour la platine v2.0, environ 90 W avec une fiche XT60 mâle pour la nouvelle platine.

## Préparer les pièces sur l'établi

### Contrôler les pièces reçues

**La bride,** tant qu'elle est nue :

- Regardez le fond du logement rond : il doit y avoir **6 trous taraudés**. S'il y en a moins, la bride ne correspond pas au plan et le tube ne peut pas s'y monter : renvoyez-la à l'atelier.
- Vissez une vis M5x12 propre à la main, sans forcer, dans chacun des quatre trous M5 alignés, sous la bride. Mesurez ensuite ce qui reste dehors, entre sa tête et le métal : **4,5 mm au plus**. La vis est alors entrée d'au moins 7,5 mm.
- Faites de même avec la vis M3x20 dans les deux trous prévus pour le boîtier du fusible : **15 mm au plus** restent dehors. La vis est alors entrée d'au moins 5 mm.

S'il en reste plus dehors, le filetage est trop court : faites-le corriger avant de continuer.

**Les deux tubes passe-câble :**

- Retirez toute la poudre et toutes les bavures, surtout dans l'encoche et sur les bords aux deux bouts : les fils s'y tordent.
- Mesurez le diamètre extérieur au bout qui porte l'encoche : 15,8 à 16,1 mm. S'il est plus grand, poncez.
- Essayez l'encoche avec la queue lisse d'un foret : le foret de **1,8 mm** y entre, celui de **2,0 mm** n'y entre pas. Mesurez ensuite sa profondeur : 3,3 à 3,5 mm. Limez une encoche trop étroite ou pas assez profonde. Si elle est trop large ou trop profonde, prenez l'autre tube. Seul le [kit Home](../homing/README.fr.md) se sert de cette encoche, mais un fil peut se prendre dans une encoche trop large.

**Les pièces imprimées :**

- Essayez de plier et d'ouvrir chaque pièce à la main. Refusez une pièce qui craque ou qui s'ouvre entre ses couches.
- Enlevez les supports. Regardez surtout sous les deux petites lèvres du berceau.
- **Berceau de 11 mm :** nettoyez les poches derrière la carte sans gratter leur fond. Placez ensuite le berceau devant une lampe forte. Si un point de lumière traverse le fond d'une poche, réimprimez-le.
- Lisez le numéro gravé sur le berceau, sous la place des fusibles. Ce doit être celui que vous avez choisi : **12** ou **11**.
- Ébavurez les 8 fentes de l'écran des fils, puis passez un collier de 2,5 mm dans chacune.

### Bride et fusible d'entrée

<img src="../../../../upgrades/power/pictures/inlet-fuse.png" width="640" alt="Vue 3D de la bride nue, en rouge, avec son tube et le boîtier ouvert de son fusible d'entrée : le capot bleu est tourné jusqu'à toucher presque la bride, et montre le fusible bleu F3 dans son boîtier blanc. Le tube a une petite encoche à son bout, du côté du boîtier">

1. Posez le porte-fusible sur la petite carte nue et glissez les deux dans le boîtier du fusible. Ils doivent descendre tout seuls. Sinon, limez les deux rebords derrière la carte, jamais la paroi avant. Ressortez-les.
2. Coupez deux fils rouges 16 AWG pour la petite carte : **42 mm** pour sa pastille `IN` (entrée), **0,26 m** pour sa pastille `OUT` (sortie). Dénudez 4 mm à chaque bout. **Le fil `IN` est le seul fil + derrière la prise que F3 ne protège pas : ne le faites pas plus long.** Il reste 34 mm entre ses deux bouts dénudés, avec environ 1 mm de marge seulement : essayez d'abord le chemin avec une chute du même fil. S'il tire, coupez 44 mm, jamais plus.
3. Soudez ces deux fils sur la petite carte, avec les conseils de [ses notes](../../../../upgrades/power/boards/inlet-fuse/netlist.md#how-to-solder-it) (en anglais). Ils entrent par le dos de la carte et se soudent du côté des composants. Soudez seulement ensuite le porte-fusible. Au dos, rien ne doit dépasser de plus de 1,5 mm.
4. Posez le boîtier du fusible contre le côté plat de la bride, par le dessus. Son bec, le petit conduit en plastique des fils, entre dans la fente sur le côté de la bride.
5. Mettez la vis avant du boîtier, M3x8 à tête fraisée, sans frein-filet : il attaque l'ASA. Tenez la clé entre deux doigts et arrêtez dès que la vis résiste (0,3 N·m au plus).
6. Contrôlez cette vis :
    - sa tête doit arriver au fond de sa fraisure, le creux en cône prévu pour elle. Elle peut alors dépasser d'un demi-millimètre : c'est normal. Si elle dépasse plus, elle frotterait sur le fusible F3 : creusez un peu la fraisure à la main ;
    - la paroi du boîtier est tout près de sa tête : si la tête frotte, limez un peu le plastique ;
    - le boîtier ne doit plus bouger. S'il bouge alors que la vis est serrée, la tête frotte contre la paroi, ou la vis est trop longue.
7. Sur la table, enfilez un morceau de gaine thermorétractable sur chaque fil. Soudez le fil `IN` de la petite carte sur le + de la XT60, dans le prolongement de la broche. Soudez un fil noir 16 AWG, long de **0,24 m**, sur le côté de la broche −, pas dans son prolongement : il ne reste qu'environ 5 mm derrière. **Le bout carré est le +, le bout biseauté est le −.** Si votre connecteur a des repères, ils doivent dire la même chose. Isolez chaque broche avec la gaine thermorétractable.
8. Tournez le bout carré de la XT60 (+) **vers le centre de la bride**, et le bout biseauté vers l'extérieur. Le logement l'accepte aussi dans l'autre sens, mais le fil `IN` est alors trop court.
9. Descendez la XT60 dans son logement et la petite carte dans le boîtier, les deux ensemble. Le porte-fusible est tourné vers l'ouverture que le capot bleu fermera. **Le contact `IN` va contre la bride, le contact `OUT` au bout extérieur du boîtier.** Le fil `IN` passe en bas, le fil `OUT` en haut, et les deux dans le bec en plastique : aucun ne doit toucher le métal de la fente.
10. Limez une vis M2,5x8 à **7,5 mm**. Elle est pour le trou **extérieur** de la XT60, le plus loin du logement rond : à 8 mm, elle peut toucher la paroi derrière elle avant de serrer.
11. Mettez les deux vis de la XT60 par l'extérieur, avec la clé T8. Ne les forcez pas. Les deux têtes doivent être à ras.
12. Couchez le fil `OUT` et le fil noir dans la rainure, jusqu'au centre.
13. Posez le toit du boîtier. Son pilier descend entre le fil `IN` et le fil `OUT`, et les pince.
14. Mettez la vis arrière, M3x20, par le trou sur le côté du boîtier. Serrez-la comme la vis avant, sans frein-filet. Le toit ne doit plus bouger. Tirez doucement sur le fil `OUT` : la carte ne doit pas bouger. Ne tirez pas sur le fil `IN` : il est trop court, et vous tireriez sur sa soudure.
15. Passez les deux fils dans le tube passe-câble. Posez la plaque du tube **bien à plat** au fond du logement. Les fils restent dans leur rainure : aucun ne doit être pincé sous la plaque. Les six trous ne tombent en face que dans une seule position, et l'encoche du bout du tube est alors du côté du boîtier du fusible, à l'opposé du mot `BAS`.
16. Mettez les six vis M3x6 à tête fraisée, sans frein-filet. Laissez le même jeu tout autour de la plaque, environ 0,35 mm. Serrez en croix à **0,3 N·m**, la clé tenue entre deux doigts. Les têtes peuvent dépasser d'un demi-millimètre : elles sont en face de la couronne de sortie, qui est vissée à la bride. Mais la plaque doit être bien à plat : l'arbre tourne 1 mm au-dessus de son centre.
17. Coupez 40 mm de gaine tressée. Enfilez-la sur les deux fils ensemble, à moitié dans le tube : **20 mm dans le tube, 20 mm dehors**. Tenez son bout du dehors sur les fils avec un tour de ruban polyimide. L'autre bout, dans le tube, reste libre. Les fils se tordent à cet endroit quand l'axe AD tourne. Cette gaine est **obligatoire avec le kit Home**, et conseillée sans lui.
18. Tirez les deux fils droits, doucement. Mettez un ruban **blanc** de 3 mm de large autour des deux. Son milieu doit être à **40 mm** du bout du tube (39 à 41 mm).
19. Coupez les deux fils à **85 mm** du bout du tube (84 à 86 mm). Les bouts dénudés sont compris. Plus longs, ils appuient sur la plaque inférieure.
20. Dénudez les deux bouts sur 4 mm environ : comparez avec la profondeur des fûts à souder du connecteur. Passez les fils dans le capuchon noir de la MR30 **femelle**, et enfilez un morceau de gaine thermorétractable sur chacun.
21. Regardez la face avant du connecteur : un étranglement montre le contact qui est tout seul. Marquez ce contact au feutre côté soudure, car l'étranglement ne s'y voit pas.
22. Soudez le connecteur : **le + sur le contact qui est tout seul, le − sur le contact de l'autre bout, rien sur celui du milieu**. Gardez la moitié mâle branchée pendant la soudure : elle tient les contacts droits. **Sur `ENTRÉE` et sur `PLATINE`, le côté qui vient de la batterie est toujours femelle : ses contacts sont en retrait dans le plastique. N'échangez jamais les deux moitiés :** les contrôles au multimètre ne le montreraient pas.
23. Isolez chaque soudure avec la gaine, puis enfoncez le capuchon noir. Si le capuchon ne passe pas sur les fils, ne le mettez pas : la gaine suffit. Marquez le connecteur `ENTRÉE`, sur un ruban blanc.
24. Montez le couvercle avec ses deux vis M3x6 à tête fraisée, serrées légèrement, sans frein-filet. L'une de ses languettes ferme l'ouverture au-dessus de la prise. L'autre ferme la fente de la bride et tient le toit du boîtier du fusible.
25. Contrôlez au multimètre, **sans le fusible F3** :
    - aucun bip entre le + et le − de la XT60, ni entre les deux contacts des bouts de la MR30 ;
    - aucun bip entre le + de la XT60 et le + de `ENTRÉE`. S'il y en a un, le fusible est contourné : ne continuez pas ;
    - aucun bip entre le contact du milieu de la MR30 et quoi que ce soit d'autre ;
    - touchez du **métal nu**, dans un trou taraudé M5 sous la bride, car l'anodisation est un isolant. Vérifiez d'abord qu'il y a un bip entre deux de ces trous. Il ne doit ensuite y avoir aucun bip entre ce métal et chacun des deux contacts du porte-fusible, ni entre ce métal et le − de la XT60.
26. Mettez F3, **15 A, bleu, jamais plus**. Cette fois, il y a un bip entre le + de la XT60 et le + de `ENTRÉE`. Il y en a un aussi entre leurs deux −, et toujours aucun entre + et −.
27. Passez un foret de 2,2 mm à la main dans le trou du capot bleu : la vis M2x12 doit ensuite y tomber librement. Montez le capot avec cette vis, sans la serrer : le capot doit tourner. Fermez-le jusqu'au clic. Le boîtier et le capot portent les gravures « 15 A MAX » et « UNPLUG FIRST » (débrancher d'abord).
28. Ouvrez et fermez le capot 20 fois. S'il ne fait plus clic, montez celui de rechange **maintenant** : plus tard, il faudra démonter la bride de la monture pour le changer.

### Carte à fusibles

29. Avant toute soudure, essayez la carte nue dans le berceau. Limez le berceau là où il serre. **Avec le berceau de 11 mm,** mesurez la profondeur de chaque poche derrière la carte : 1,7 mm au moins.
30. Si la nouvelle platine est déjà montée, faites d'abord l'étape 5 du [montage](#montage) : ses fils gênent le berceau. Essayez ensuite le berceau vide dans la monture, alimentation débranchée, plaque inférieure retirée : clipsez-le sur les deux entretoises en laiton du frein, les fourches vers la bride. Limez ce qui serre. S'il frotte sur le bord de la carte principale, limez le coin du berceau, jamais la carte. Ressortez le berceau.
31. Assemblez la carte comme l'explique [sa page](../../../../upgrades/power/boards/README.md) (en anglais). Faites attention au sens du module Pololu.
32. Coupez les fils et soudez-les à la carte, rouge sur le + et noir sur le − :

    | Pastilles | Fils | Section | À couper à | Accepté | Se terminent par |
    |---|---|---|---|---|---|
    | `IN` (entrée) + et − | depuis la bride | 16 AWG | **107 mm** | 104 à 110 mm | MR30 **mâle**, + et − sur les mêmes contacts que la femelle, marquée `ENTRÉE`, sur ruban blanc |
    | `SADDLE` (platine) + et − | vers la platine | 16 AWG | **92 mm** | 90 à 93 mm | XT30 **femelle**, marquée `PLATINE`, sur ruban jaune |
    | `IN1` + et − | vers la carte principale | 18 AWG | **100 mm** | non contrôlé dans le calcul des fils | la fiche neuve à 2 broches, pour IN1. **Avec la carte-fiche IN1 :** un autre câble, voir [sa page](in1-plug.fr.md#à-létabli) |

    Ne confondez pas `IN`, qui vient de la batterie, et `IN1`, qui va à la carte principale. Sur la carte, la pastille arrondie est le + et la pastille carrée est le −.

33. Soudez les connecteurs. Enfilez d'abord un morceau de gaine thermorétractable sur chaque fil et, pour la MR30, son capuchon noir sur les deux fils. Gardez l'autre moitié branchée pendant la soudure. Isolez ensuite chaque soudure : aucun métal nu ne doit se voir. **Sur les deux fils `IN`, la gaine couvre aussi les 10 premiers millimètres de fil derrière le capuchon.**
34. (Pas avec la [carte-fiche IN1](in1-plug.fr.md) : elle les porte.) Soudez les deux condensateurs entre + et −, aussi près que possible de la fiche à 2 broches. La patte rayée du condensateur électrolytique va sur le **−**. À l'envers, il peut éclater. Isolez les pattes. Repérez le côté + de la fiche.
35. Regardez le dos de la carte, et coupez ce qui est trop long :
    - **berceau de 12 mm :** aucune queue de soudure de plus de 2,1 mm ;
    - **berceau de 11 mm :** aucune queue de soudure de plus de **1,5 mm**. Les broches des porte-fusibles sont plus longues : coupez-les aussi. Aucune soudure ne doit dépasser du bord de sa pastille.
36. Mettez deux écrous **carrés** M3 au dos du berceau, puis glissez le bas de la carte sous les deux lèvres. **Avec le berceau de 11 mm, contrôlez maintenant, sans les vis :** la carte doit poser à plat, et une bande de papier ne doit pas glisser dessous près des deux trous de vis. Sinon, cherchez la queue ou la soudure qui touche. Ne plaquez jamais la carte avec les vis.
37. Fixez la carte avec deux vis M3x4, **jamais plus longues** : elles dépasseraient vers le moteur DEC. **Avec le berceau de 11 mm, mettez une rondelle de 0,5 mm sous chaque tête.** Tenez la clé entre deux doigts (environ 0,1 N·m) : plus serré, le plastique s'écrase. Pas de frein-filet ici, il attaque l'ASA. Soulevez ensuite doucement le bord haut de la carte : il ne doit pas quitter le berceau.
38. Préparez le dos du berceau, le côté tourné vers le moteur DEC :
    - **berceau de 12 mm :** collez-y les deux pastilles de mousse, à plus de 6 mm sous son bord haut, et pas sur les deux écrous. Ne les mettez pas si la profondeur est de moins de 11,8 mm ;
    - **berceau de 11 mm :** pas de mousse. Coupez la **deuxième feuille isolante** à 45 × 39,5 mm. Collez-la au dos du berceau avec le ruban double face fin, par-dessus les deux écrous, son bord bas contre la petite marche. Elle ne va pas sur le moteur. **Ne montez jamais ce berceau sans cette feuille :** il ne reste que 0,55 mm de plastique derrière les broches 12 V, devant le métal du moteur.
39. Vissez l'écran des fils sous le berceau avec deux vis M3x8 par l'arrière, écrous du côté de la plaque. Tenez les écrous avec une pince et serrez légèrement, sans frein-filet. L'écran tient les fils loin du frein AD. Ses fentes sont numérotées : **la fente 1 est la plus proche des arbres, la fente 4 la plus proche de la plaque inférieure**.
40. Posez les quatre fils `IN` et `SADDLE` à plat contre l'écran, du côté des numéros. Chaque numéro a deux ouvertures, l'une au-dessus de l'autre ([image](../../../../upgrades/power/pictures/cradle-spacers.png)) : le collier entre par l'une, passe derrière l'écran et ressort par l'autre. Fermez le **collier A**, 2,5 × 100 mm, dans la **fente 2**, serré autour de ces quatre fils. Il doit rester environ 37 mm de fil visible entre le collier et le connecteur `ENTRÉE`, et environ 29 mm jusqu'au connecteur `PLATINE`. Coupez le bout du collier.
41. Enfilez les deux colliers de 2,5 × 150 mm sans les fermer, en grandes boucles :
    - **collier B** dans la **fente 3**, tête **en bas**, du côté des fourches. Les quatre fils `IN` et `SADDLE` passent déjà dans sa boucle ;
    - **collier C** dans la **fente 4**, tête **en haut**, du côté de la carte. Aucun fil ne passe dans sa boucle.

    **La fente 1 reste vide.**

> [!CAUTION]
> **Essayez encore une fois les connecteurs, maintenant soudés, sans alimentation :** la MR30 femelle de `ENTRÉE` ne doit pas entrer dans la XT30 mâle prévue pour la platine, et la XT30 femelle de `PLATINE` ne doit pas entrer dans la MR30 mâle. Essayez dans les deux sens. Si l'une d'elles entre, n'utilisez pas ces connecteurs.
>
> **Ne mettez jamais de XT30 sur `ENTRÉE` :** quelqu'un pourrait alors relier `ENTRÉE` à `PLATINE`, et la platine perdrait son fusible F1 et la protection contre une alimentation inversée. Marquez les deux moitiés de chaque paire, et lisez les marques chaque fois que vous les branchez.

### Contrôler la carte à fusibles, sans F1 ni F2

Tenez la carte avec les composants vers vous et les porte-fusibles en bas. Le courant arrive sur le contact de **droite** de chaque porte-fusible.

42. Au multimètre, aucun bip entre + et −, au bout des trois paires de fils. Sur la paire `IN1`, un bip très court est normal : les condensateurs se chargent.
43. Mesurez la résistance entre `IN` + et le contact de droite de F1. Elle ne doit **pas** être de 0 Ω. Si c'est le cas, le module Pololu est à l'envers : ne mettez pas la carte sous tension.
44. Alimentation de laboratoire, 13 V limités à 0,5 A, sur `IN` : 13 V sur le contact de droite de chaque porte-fusible, moins de 5 mA.
45. Même alimentation, **inversée** : aucun courant, et aucune tension sur ces contacts. Sinon, le module Pololu est à l'envers, ou abîmé.
46. Débranchez l'alimentation. Avec F3 en place, reliez la paire `ENTRÉE`, et contrôlez de la XT60 à la carte à fusibles : + sur +, − sur −. Contrôlez ensuite les deux sorties : contact de gauche de F1 vers le + de la XT30 `PLATINE`, contact de gauche de F2 vers le + de la fiche à 2 broches. Séparez ensuite la paire `ENTRÉE` : le connecteur de la bride doit passer seul dans l'axe AD.

<a name="montage"></a>

## Monter le kit sur la monture

Suivez les [règles pour tous les kits](../README.fr.md#regles). Durée : 3 heures ou plus pour cette partie seulement (estimation). Le travail sur l'établi vient en plus : faites-le un autre jour. Il faut une deuxième personne pour ouvrir et refermer la plaque supérieure, et pour les étapes avec le berceau.

**Si vous montez le kit Platine le même jour,** suivez l'ordre donné dans le [guide du kit Platine](../saddle/README.fr.md#montage) : faites les étapes 1 à 14 ci-dessous, puis passez à ce guide. Il vous renvoie ici pour le berceau, puis pour la fin.

### Monter la bride

1. Vérifiez que la monture est en position home : platine en haut, sa rainure parallèle à l'axe AD. Télescope retiré, alimentation débranchée, monture couchée.
2. Retirez la plaque Vixen, puis la plaque inférieure A06 (2 M4x6 et 2 M3x5).
3. Mettez chaque vis M5x12 neuve dans son trou de la plaque Vixen, et mesurez le filetage qui sort de l'autre côté : **7 mm attendus, 7,5 mm au plus**. S'il en sort plus, n'utilisez pas ces vis avec cette plaque : elles toucheraient le fond des trous de la bride avant de la serrer. S'il en sort moins de 6,5 mm, ne continuez pas non plus : le kit est dessiné pour 7 mm.
4. Si un câble sort de l'axe AD, débranchez-le de IN1. La fiche est juste derrière l'interrupteur. Prenez-la avec la pince à bec long et tirez **vers la bride**, pas vers vous. Son + est le contact le plus loin de l'ouverture : repérez-le avant de sortir la fiche. Si elle ne vient pas, ne tirez pas sur les fils : ouvrez la plaque supérieure comme à l'étape 15. Retirez ensuite les 12 vis M3x30 et sortez l'ancienne bride avec sa carte. Cette carte ne sert plus : **ses pistes fines ne doivent pas rester dans le circuit.** Gardez les deux pour revenir à la v2.0.
5. **Si la nouvelle platine est déjà montée :**
    - coupez le collier qui tient les deux fils 12 V à l'entretoise en laiton du frein : le berceau se clipse là ;
    - retirez le câble avec le fusible en ligne de 3 A entre IN1 et la platine : débranchez-le comme à l'étape 4. F1 le remplace. Ne gardez pas ce câble, ni aucune XT30 en trop, près de la monture : une XT30 ne doit jamais aller sur `ENTRÉE`.
6. Glissez le tube passe-câble de rechange dans l'arbre AD, par le dessous. Tenez sa plaque à 2 mm du bout de l'arbre, et tournez la grande poulie à la main. Le frein AD résiste : c'est normal. Cet essai ne trouve qu'une chose : une vis sans tête de la poulie qui dépasse. Plus de 1,5 mm entaillerait le tube : corrigez-la d'abord. Ressortez le tube de rechange. **Tant qu'aucune bride n'est montée,** contrôlez aussi les six vis M4x10 sous le châssis principal A, chacune avec sa rondelle de 0,8 mm : **1,0 N·m**, comme l'explique le tableau [Les 28 vis du châssis](../../../../hemy-v2.0/assembly.fr.md#vis-du-chassis). Une fois la nouvelle bride montée, le boîtier du fusible d'entrée en cache une.
7. Faites descendre une ficelle dans l'axe AD. Nouez-la **sur les fils, derrière la MR30, jamais sur le connecteur**. Soulevez le câble avec la ficelle pendant que vous montez la bride. Ne tirez pas de côté : le tube plierait.
8. Tournez la bride jusqu'à ce que le côté gravé `BAS` soit du même côté que la plaque inférieure, à l'opposé de la platine. Dans ce sens, les fils ne sont pas tordus en position home, et ils se tordent ensuite autant dans un sens que dans l'autre.
9. Regardez à travers les 12 trous : chacun doit être en face d'un trou taraudé libre. La bride ne se monte que **tous les 90°**. Si un trou tombe en face d'une vis noyée, laissez le côté `BAS` où il est et tournez la grande poulie à la main : cinq tours font avancer la couronne d'un trou. **Ne retirez jamais une vis noyée.**
10. Regardez la tête des 12 vis M3x30 : chacune doit porter la marque **12.9**. Ne serrez jamais une autre classe à 1,8 N·m : elle s'allongerait. N'utilisez jamais de vis plus longues.
11. Mettez **4** de ces vis, en croix, **sans frein-filet**. Serrez-les juste assez pour plaquer la bride contre la couronne.
12. **Essai au carton, obligatoire.** Couchez la monture pour voir le bout de l'arbre par l'ouverture de la plaque inférieure. Passez la bande de carton, 0,5 mm d'épaisseur, entre le tube passe-câble et le bord de la grande poulie, **tout autour du tube**. Tournez la grande poulie d'un quart de tour et recommencez, jusqu'à avoir fait **quatre positions**. Servez-vous de la lampe.
    - **Le carton passe partout :** continuez à l'étape 13.
    - **Le carton coince : ne faites pas tourner les moteurs.** Démontez la bride. Desserrez les six vis du tube, centrez sa plaque, resserrez, et recommencez à l'étape 11.
    - **Il coince encore :** mesurez le tube (15,8 à 16,1 mm), puis cherchez un copeau dans l'arbre et une vis de poulie qui dépasse. Montez ensuite le tube de rechange. Si le connecteur `ENTRÉE` ne passe pas dans le tube, dessoudez-le d'abord. Les repères sur les fils ne changent pas.
13. Mettez les 8 autres vis avec du frein-filet. Ressortez ensuite les 4 premières, une par une, mettez du frein-filet et remettez-les. Serrez les 12 en croix à **1,8 N·m**. Repérez chaque tête à la peinture.
14. **Refaites l'essai au carton de l'étape 12.** Tournez ensuite la grande poulie en sens inverse, d'autant de tours que pendant les deux essais. L'axe AD est alors revenu en position home : le mot `BAS` est au milieu, du côté de la plaque inférieure.

### Préparer les fils dans la monture

15. Couchez la monture sur le côté platine, ouverture vers le haut, et **ouvrez la plaque supérieure.** Les fils jaunes du frein arrivent sur la borne P3, dont les vis regardent le moteur AD, à 5 mm seulement (lu dans le modèle 3D). Aucun tournevis n'y entre tant que cette plaque est en place.
    - **retirez d'abord la plaque latérale A** (3 M4x6 et sa petite vis M3x5) : la carte principale passe à moins de 0,1 mm d'elle (calculé) et peut s'y accrocher. La plaque latérale B reste en place ;
    - **avec la nouvelle platine, coupez les deux colliers longs de son câble USB**, autour du moteur AD : au-dessus d'eux, le câble n'a pas de mou ;
    - **coupez le collier qui serre les câbles des moteurs repliés, au-dessus du moteur AD**, s'il y en a un : sinon, ces câbles tirent sur leurs borniers quand la plaque s'ouvre ;
    - retirez les 2 vis M4x6 de la plaque supérieure et la petite vis M3x5 en haut de la plaque latérale B. Laissez les 2 vis M3x5 de la plaque supérieure : elles tiennent les deux petits cubes ;
    - ouvrez la plaque **comme une porte, charnière du côté platine**. Son bord de ce côté reste à environ 5 mm de sa place. Son bord du côté de l'ouverture s'écarte de **6 cm, pas plus**, moins si un fil se tend. Une deuxième personne la tient ainsi. Cette position est calculée, personne ne l'a essayée ;
    - ensuite, dans cet ordre :
        - s'il y a un adaptateur USB, retirez sa vis et débranchez-le de U13. Avec la [carte de liaison](../saddle/link-board.fr.md), débranchez d'abord sa fiche USB (J2) et les deux fiches des capteurs ;
        - si un câble est tenu sous la vis du Teensy (celui de ce kit, ou souvent le faisceau de la platine v2.0), retirez cette vis, libérez le câble, puis remettez la vis. Tenez le Teensy à plat avec un doigt : sans sa vis, il peut se soulever ;
        - s'il y a encore une fiche sur IN1, repérez son côté + et débranchez-la ;
        - dévissez les deux fils jaunes de P3. Le tournevis vient de l'ouverture, au-dessus du moteur AD ;
        - coupez le collier qui tient les câbles des moteurs à l'entretoise de l'adaptateur USB et, s'il y en a un, le collier fin des fils du frein, entre les deux moteurs ;
    - posez la plaque à côté de la monture, sur une surface qui ne conduit pas, sans tirer sur les câbles des moteurs. Elle y reste jusqu'à [Refermer le haut](#refermer-le-haut). Si le câble de l'antenne Wi-Fi est libre, attachez-le maintenant : règle 10 des [règles pour tous les kits](../README.fr.md#regles) ;
    - **avec la nouvelle platine,** passez deux colliers longs neufs, de 3,6 × 300 mm, et posez le câble, comme aux étapes 19 et 20 du [guide du kit Platine](../saddle/README.fr.md#poser-le-câble-usb-sous-ses-deux-colliers). Une fois le berceau en place, vous ne pouvez plus le faire ;
    - **avec la platine v2.0,** faites monter son câble USB derrière le moteur AD. L'écran des fils se place entre ce moteur et le frein.

> [!WARNING]
> **Avec la platine v2.0, ses fils 12 V frottent.** Cette platine n'a pas de tube passe-câble. À toutes les longueurs calculées, ces deux fils s'appuient sur le bord de l'alésage de la poulie DEC, qui tourne 100 fois plus vite que l'axe. C'est déjà le cas sur la monture v2.0 d'origine. Le kit Platine supprime ce défaut : nous vous le conseillons. Si vous gardez la platine v2.0, mettez une gaine tressée sur ces fils dans tout l'arbre, comme à l'étape 16, et regardez-les régulièrement. Remplacez-les dès que l'isolant est marqué.

16. Préparez les fils 12 V de la platine :
    - **nouvelle platine :** ils portent déjà un ruban jaune et une XT30 **mâle**. Contrôlez-les avec un réglet, depuis le bout du tube DEC : le milieu du ruban à **43 mm** (42 à 44 mm), le bout coupé des fils à **85 mm** (84 à 86 mm). Si le ruban est à 65 mm, déplacez-le à 43 mm. Si les fils sont plus longs, coupez-les et ressoudez la XT30, le + sur le bout carré, chaque soudure isolée. Refaites alors les étapes 26 et 27 du [guide du kit Platine](../saddle/README.fr.md#controles-multimetre) ;
    - **platine v2.0, sa fiche :** repérez au multimètre le fil + de la fiche à 2 broches : il bipe avec le centre du jack de la platine. Marquez-le. Coupez ensuite la fiche, et le fusible en ligne de 3 A s'il y en a un : F1 le remplace. Gardez-les pour revenir à la v2.0 ;
    - **platine v2.0, sa gaine et ses repères : avant de souder, glissez une gaine tressée sur ces deux fils, dans tout l'arbre DEC.** Elle doit sortir de la grande poulie DEC. Tenez le bout qui sort avec un tour de ruban polyimide. Depuis la face extérieure de la grande poulie DEC, mettez le ruban jaune à **47 mm** et coupez les deux fils à **90 mm** ;
    - **platine v2.0, son connecteur :** enfilez un morceau de gaine thermorétractable sur chaque fil, puis soudez la XT30 **mâle**, le + sur le bout carré. Isolez chaque soudure. Marquez-la `PLATINE`, sur ruban jaune. Faites ensuite tous les [contrôles au multimètre](../wiring/README.fr.md#contrôle-au-multimètre) du schéma de câblage pour cette platine et sa nouvelle XT30 ;
    - **platine v2.0 sans sa carte :** ne mettez pas F1, et isolez le connecteur `PLATINE` de la carte à fusibles.

### Attacher les fils et pousser le berceau

Une fois le berceau en place, vous n'atteignez plus les fentes de l'écran. Vous reliez donc les fils avec le berceau dehors, vous les attachez avec le berceau à **10 mm** de sa place, et seulement ensuite vous le poussez à fond.

<img src="../../../../upgrades/power/pictures/wire-guard-ties.png" width="760" alt="Deux vues 3D du berceau, de l'écran des fils et des fils, sans la monture. À gauche, du côté de la plaque inférieure : les deux paires de connecteurs côte à côte sous l'écran, ENTRÉE à plat, PLATINE sur son côté étroit, et les fils jaunes du frein qui traversent la fenêtre du berceau. À droite, en perspective : les colliers A, B et C sur les fentes numérotées, le collier D sur une entretoise en laiton, le tout au-dessus de la grande poulie">

*Rouge : fils de la bride. Bleu foncé : fils de la platine. Orange : fils `IN` de la carte à fusibles. Bleu clair : ses fils `SADDLE`. Jaune : fils du frein. Vert : les colliers, et la grande poulie AD. Le numéro du berceau, ici 12, est gravé sous le fusible de droite.*

| Collier | Taille | Où | Ce qu'il tient | Comment |
|---|---|---|---|---|
| **A** | 2,5 × 100 mm | fente 2 | les 4 fils `IN` et `SADDLE` de la carte à fusibles | serré, fermé sur l'établi |
| **B** | 2,5 × 150 mm | fente 3 | les **8** fils | serré, tête **en bas**, berceau sorti de 10 mm |
| **C** | 2,5 × 150 mm | fente 4 | seulement les deux paires reliées, pas les fils au-dessus | lâche de 1 mm au plus, tête **en haut**, du côté du moteur AD |
| **D** | 2,5 × 100 mm | entretoise en laiton du moteur AD | les deux fils de la bride | une fois le berceau en place |
| Frein | 2,5 × 100 mm | avant de la jambe du berceau | les deux fils jaunes du frein | une fois le berceau en place |

Dans cette partie, **en haut** veut dire vers la plaque supérieure et **en bas** vers la bride, comme quand la monture est posée sur sa base.

<img src="../../../../upgrades/power/pictures/cradle-spacers.png" width="760" alt="Deux vues 3D du berceau sorti de 10 mm. À gauche, vu du côté du moteur AD : la cale haute, orange, est entre le dos du moteur DEC et le haut du berceau, et la cale basse, orange, est posée contre les entretoises en laiton du frein. À droite, en perspective : la carte à fusibles, le numéro 12 gravé sur le berceau et les quatre numéros de l'écran des fils, avec deux ouvertures par numéro">

*Le berceau sorti de 10 mm, posé sur les deux cales, en orange. Les fils, la cordelette et le moteur AD ne sont pas dessinés. Sur la vue de gauche, l'ouverture de la monture est à droite.*

17. Couchez la monture **sur le côté platine**, sur une surface souple, l'ouverture vers le haut. Les deux axes sont en position home, et aucun fil n'est tordu dans les tubes. Attachez les deux cales de 10 mm ensemble avec la cordelette de couleur vive, longue d'environ 30 cm, passée dans leurs trous de 3 mm.
18. Tenez le berceau devant l'ouverture, à **35 mm au plus** de sa place. Plus loin, les fils se plient trop court.
19. **Laissez pour l'instant la fiche de IN1 débranchée,** entourée de ruban isolant. Vous la branchez en refermant le haut.
20. **Fils jaunes du frein.** La fente où tourne le disque du frein est juste à côté de leur sortie :
    - s'ils n'ont pas encore de gaine à cet endroit, enfilez 15 mm de gaine souple sur les deux fils ensemble, par leurs bouts libres. Si les embouts de câblage ne passent pas, retirez-les et mettez-en des neufs ensuite ;
    - poussez cette gaine jusqu'au frein, et tenez son autre bout avec un tour de ruban polyimide. **Ne la chauffez pas :** jamais d'air chaud dans la monture ;
    - pliez les fils dès leur sortie, à l'opposé de la fente du disque ;
    - passez-les dans la fenêtre du berceau, au-dessus de la traverse, vers l'ouverture. Ramenez leurs bouts vers la carte du frein, sans les visser pour l'instant.
21. Vérifiez qu'aucun fil ne reste entre le moteur DEC et le berceau.
22. Passez les quatre fils qui sortent des tubes dans la boucle ouverte du collier B, du côté numéroté de l'écran, celui qui regarde le moteur AD. **Jamais du côté du frein.** L'ordre dans la boucle : la paire de la bride en bas, la paire de la platine au-dessus.
23. **Seulement avec le kit Home :** le câble de son capteur AD doit être en place maintenant : étape 18 de [son guide](../homing/README.fr.md#les-deux-axes). La paire `PLATINE` passe en dessous.
24. Lisez les marques, puis reliez `ENTRÉE` à `ENTRÉE` (trois contacts), et `PLATINE` à `PLATINE` (deux contacts). Entourez la jonction `ENTRÉE` de ruban polyimide : elle n'a pas de verrou.
25. Posez la **cale basse** à plat contre les deux entretoises en laiton du frein, son doigt vers vous, du côté du moteur AD. Tenez-la là.
26. Accrochez la **cale haute** sur le bord haut du berceau : son bout épais va derrière, entre le berceau et le moteur DEC, et son petit crochet va devant.
27. Poussez le berceau jusqu'à ce qu'il repose sur les deux cales. Le trait gravé « 10 mm », sur le côté du berceau tourné vers la plaque latérale B, à l'opposé du moteur AD, est alors **au ras du bord de cette plaque**, à un demi-millimètre près. Sinon, cherchez ce qui arrête le berceau.
28. Amenez chaque paire à la fente 3, jusqu'à ce que le milieu de son ruban soit à la fente : blanc pour la bride, jaune pour la platine. Si un ruban n'arrive pas à la fente, **ne tirez pas** : contrôlez les 10 mm et la place du ruban.
29. **Collier B.** Tenez les connecteurs reliés à l'écart, vers le moteur AD. Avec la pince à bec long, serrez le collier autour des huit fils, tête en bas. Aucun fil ne doit y glisser. Coupez son bout.
30. **Placez les connecteurs** côte à côte sous l'écran, leur milieu à la fente 4 : `ENTRÉE` **à plat**, du côté du moteur AD, et `PLATINE` **sur son côté étroit**, du côté du frein. Les fils de la bride et ceux de la platine dépassent les connecteurs, font demi-tour près de l'ouverture, et y entrent par ce côté. Pliez-les un par un, avec un rayon d'environ 5 mm. Les fils de la carte à fusibles entrent par le côté des arbres. **Le fil − de la platine doit rester souple.** S'il est tendu, ne tirez pas : contrôlez le ruban et la longueur de cette paire, comme à l'étape 16.
31. **Pliez les deux fils `IN` vers le haut, d'environ 30°, juste à la sortie de leur capuchon.** Sans ce pli, il ne reste que 1,3 mm environ jusqu'au disque AD du kit Home, au lieu de 3 mm environ.
32. **Collier C.** Fermez-le autour des deux paires de connecteurs seulement. Les huit fils restent au-dessus, hors de la boucle. Laissez 1 mm de mou au plus : il soutient, il ne pince pas. Sa tête va en haut, au-dessus des connecteurs, du côté du moteur AD. **Jamais dessous : la courroie AD tourne là.** Coupez son bout.
33. Tenez le berceau, et sortez les cales. Soulevez la haute de 3,5 mm, puis tirez-la dehors. Glissez la basse vers le moteur AD, puis tirez-la dehors aussi. Les deux doivent venir avec la cordelette. Posez-les sur la table.
34. Poussez doucement le berceau à fond, en regardant les demi-tours des fils. Rien ne doit se coincer. Si vous sentez une résistance, ressortez-le de 10 mm et cherchez le fil pris. Les deux fourches peuvent cliquer ou non sur les entretoises en laiton : la plaque inférieure les retient.
35. **Collier D.** Attachez les deux fils de la bride, juste avant `ENTRÉE`, à l'entretoise en laiton **du moteur AD** : la plus proche de la plaque inférieure et du milieu de la monture, entre la courroie et le moteur. Pas à une entretoise du frein : le berceau les couvre. Ne tirez pas sur les fils.
36. Vérifiez que la gaine des fils jaunes est toujours contre le frein, et que ces fils s'écartent de la fente du disque. Couchez-les ensuite **à plat contre l'avant de la jambe** du berceau, l'un au-dessus de l'autre, et tenez-les là avec un petit collier. Dans la fenêtre, ils passent juste sous F1, qui sort vers le bas : laissez-leur là quelques millimètres de mou, pour pouvoir les écarter.
37. **Refaites l'essai au carton de l'étape 12, fils attachés,** partout où vous pouvez encore atteindre le tube : les connecteurs et le moteur AD en cachent une partie. Regardez le reste avec la lampe et le miroir : il doit rester un vide tout autour du tube. Si le carton coince, ou si le tube touche la poulie d'un côté, les fils tirent dessus : coupez le collier D, refaites-le sans tirer, et recommencez l'essai. Remettez ensuite la grande poulie où elle était, comme à l'étape 14. **Avec les drapeaux du kit Home,** le carton ne passe plus : faites le contrôle à l'œil de l'étape 19 de [son guide](../homing/README.fr.md#les-deux-axes).
38. Regardez les fils avec la lampe et le miroir :
    - une bande de 1 mm d'épaisseur doit passer entre les connecteurs et la grande poulie AD ;
    - aucun fil ne doit être à moins de 3 mm environ d'une poulie ou d'une courroie (3,4 mm au moins, valeur calculée). Les fils d'une platine v2.0 sont l'exception : voir l'avertissement plus haut ;
    - poussez légèrement chaque arc de fil vers les poulies avec la baguette en bois, puis lâchez : il doit revenir sans toucher.

### Refermer le haut

39. Alimentation débranchée, monture toujours couchée sur le côté platine, plaque latérale A retirée. Une deuxième personne tient la plaque supérieure **ouverte de 6 cm, comme une porte**, comme à l'étape 15, jusqu'à la fin de l'étape 44. Si un fil ou un câble se tend, refermez un peu la porte. Ne tirez jamais dessus.
40. Attachez de nouveau les câbles des moteurs à l'entretoise de l'adaptateur USB, la tête du collier du côté opposé au moteur DEC. Sans cette entretoise, prenez une petite embase adhésive pour collier, sur la plaque supérieure. **Avec le kit Home,** attachez-y aussi les câbles de ses deux capteurs, chacun à son repère : étape 21 de [son guide](../homing/README.fr.md#les-deux-axes).
41. Vissez les deux fils jaunes du frein sur P3, dans un sens ou dans l'autre. Le tournevis vient de l'ouverture, au-dessus du moteur AD.
42. (Avec la carte-fiche IN1, suivez [sa page](in1-plug.fr.md#dans-la-monture) au lieu des étapes 42 et 43.) Retirez le ruban de la fiche de la carte à fusibles et contrôlez son + au multimètre. **Enfoncez-la ensuite sur IN1** :
    - **la broche 1, à pastille carrée, du côté de la plaque inférieure, est la masse. La broche 2 est le +12 V.** La carte est marquée + et − au-dessus de IN1 ;
    - la fiche n'a pas de détrompeur : faites ce contrôle à chaque fois. À l'envers, elle peut détruire la carte principale ;
    - cette fiche entre aussi dans U13 (USB) et dans H2 (sous le module Wi-Fi). Ne l'y mettez jamais : du 12 V irait dans le Teensy ou dans le module Wi-Fi ;
    - ses broches nues sont sous tension dès que F2 est en place et que l'alimentation est branchée : ne la débranchez jamais sous tension.
43. Couchez le condensateur à côté de cette fiche, du côté de la carte du frein, jamais sous la fiche. Tenez le câble avec l'attache isolée, sous la tête de la vis du Teensy : la M3x6 va là, à la place de la M3x5.
44. En dernier, s'il y a un adaptateur USB, vérifiez au multimètre qu'aucune de ses quatre pastilles ne bipe avec le + de la sortie de la platine. Branchez-le ensuite sur U13 et fixez-le sur son entretoise avec sa vis M3x6. Si son trou n'est pas en face de l'entretoise, il est à l'envers : retirez-le.
45. Fermez la plaque supérieure :
    - refermez la porte jusqu'à ce que la plaque soit parallèle à sa place, à environ 5 mm ;
    - regardez avec la lampe, par l'ouverture et par le côté de la plaque latérale A. Le mou des fils du frein, du câble de IN1 et des câbles des moteurs doit être à plat **au-dessus du moteur AD, sous le Teensy** : il y a là environ 12 mm. Aucun fil sous le module Wi-Fi (3 mm), sous les deux cartes de puissance des moteurs (1 mm si elles ont un radiateur), ni vers la courroie DEC ;
    - poussez la plaque bien droite à sa place. Si elle penche, son bord du côté de la plaque latérale B doit arriver le premier, jamais l'autre : l'adaptateur USB toucherait le moteur DEC. Si elle s'arrête, rouvrez-la et cherchez pourquoi. Ne forcez pas ;
    - mettez ses 2 vis M4x6 et la petite vis M3x5 de la plaque latérale B. Si la vôtre est une M3x6, vérifiez que sa tête est bien à plat ;
    - **attachez ensuite le mou des câbles des moteurs,** par l'ouverture de la plaque latérale A. Sortez un peu les câbles repliés, passez autour un collier de 2,5 × 100 mm et fermez-le sans les écraser, sa tête sur le côté, jamais au-dessus. Coupez son bout, puis repoussez le paquet à plat sous le Teensy, à 14 mm au moins du bord du moteur AD qui est du côté du moteur DEC. Il doit faire 15 mm de large et 7 mm de haut au plus. S'il est plus gros, raccourcissez les câbles des moteurs, mais gardez assez de longueur pour poser la plaque à côté de la monture ;
    - le mou des câbles des capteurs du kit Home peut aller dans ce collier. Jamais le câble USB, celui de IN1, celui de l'antenne Wi-Fi, ni les fils du frein. Couchez le mou des fils du frein à plat à côté du paquet, loin de la courroie DEC : il faut tout ce mou pour sortir le berceau de 35 mm quand la plaque supérieure est fermée. **Ce collier bloque le mou : coupez-le chaque fois, avant d'ouvrir cette plaque.**
46. Remettez la plaque latérale A :
    - **avec la nouvelle platine, d'abord,** retenez le berceau avec du ruban adhésif et couchez la monture sur la plaque latérale B, comme à l'étape 24 du [guide du kit Platine](../saddle/README.fr.md#fermer-le-haut). [Réglez ensuite la boucle du câble USB](../saddle/README.fr.md#boucle-usb) et faites les contrôles de cette section ;
    - faites le [contrôle des câbles](../README.fr.md#controle-cables) ;
    - montez la plaque avec ses 3 vis M4x6 et sa petite vis M3x5. Vérifiez l'équerrage avant de serrer ;
    - **avec la nouvelle platine,** recouchez la monture sur le côté platine, puis retirez le ruban.

### Fusibles, plaque Vixen et plaque inférieure

47. Mettez les fusibles. F1 et F2 entrent par le bas. Écartez d'abord les fils du frein, sous F1.

    | Fusible | Platine v2.0 | Nouvelle platine |
    |---|---|---|
    | F1, platine | **3 A, jamais plus** | **10 A** |
    | F2, monture | 5 A | 5 A |
    | F3, entrée, déjà en place | **15 A, jamais plus** | **15 A, jamais plus** |

    Ne mettez jamais un fusible de 10 A avec la platine v2.0 : ses pistes fines surchaufferaient avant que le fusible ne fonde. De même, le porte-fusible de F3 accepte des fusibles jusqu'à 30 A, mais les fils pourraient surchauffer avant qu'un tel fusible ne fonde.
48. Mettez un bouchon sur la prise jack de la carte principale et écrivez à côté « Ne pas utiliser : alimentation par la base ». Cette prise est sous tension quand la base est alimentée.
49. Montez la plaque Vixen avec les quatre vis **M5x12**, dans les quatre trous alignés que vous avez contrôlés sur l'établi, avec du frein-filet. Serrez-les régulièrement à 4 N·m (valeur calculée, pour des vis en acier de classe 8.8 ou plus). Repérez chaque tête à la peinture. Ces quatre vis portent toute la monture. **N'utilisez jamais de vis plus longues que M5x12** : elles toucheraient le fond des trous avant de serrer la plaque.
50. Vérifiez que l'axe AD est toujours en position home et que les fils dans l'axe ne sont pas du tout tordus. **Tracez un trait en travers de la bride et du châssis principal**, à la peinture ou par une rayure. Vous aurez besoin de ce repère à chaque fois : voir [plus bas](#repere).
51. Collez la feuille isolante à l'intérieur de la plaque inférieure avec le ruban double face fin, ses 45 mm dans la largeur de la plaque. Placez-la à environ **7 mm** du bord haut, celui des deux vis M3x5, et à **1,5 mm** du bord qui va du côté de la plaque latérale B. Elle couvre alors toute la carte à fusibles et ne passe pas sous les appuis des coins. Écrivez à côté : « Débrancher d'abord. F1 platine : 3 A avec la platine v2.0, 10 A seulement avec la nouvelle platine. F2 monture : 5 A ».
52. **Bande de papier.** Posez une bande de papier sur les demi-tours des fils, près de l'ouverture. Tenez la plaque inférieure à sa place. Le papier doit encore glisser. Sinon, un fil appuie sur la plaque : repliez-le et recommencez. Le calcul ne donne que 0,7 mm à cet endroit.
53. **Regardez la table : les deux cales de 10 mm doivent y être.** L'une d'elles peut se cacher dans la monture, devant le réducteur, et la plaque inférieure se fermerait par-dessus.
54. Posez la plaque inférieure et ses quatre vis à côté de la monture. Les premiers [contrôles](#controles) demandent de voir les fusibles : vous fermez la plaque après.

### Sortir le berceau

Il le faut avant de changer la platine, une courroie ou un moteur, et pour revenir à la v2.0.

1. Suivez les [règles pour tous les kits](../README.fr.md#regles) : télescope retiré, position home, alimentation débranchée. Couchez la monture sur le côté platine, ouverture vers le haut, et retirez la plaque inférieure.
2. Ouvrez la plaque supérieure et posez-la à côté de la monture, comme aux sept premiers points de l'étape 15 du [montage](#montage). Les fils du frein quittent P3, et le câble de IN1 quitte son attache, puis IN1. Avec la [carte-fiche IN1](in1-plug.fr.md#ensuite), retirez la carte en la tenant par ses bords, avec son câble.
3. **Coupez le collier D et le petit collier des fils du frein.** Sinon, le berceau tire sur le frein.
4. Sortez le berceau de **10 mm, pas plus**, puis coupez les colliers B et C. Laissez le collier A.
5. Sortez le berceau de **35 mm au plus**. Lisez les marques, puis débranchez `ENTRÉE` et `PLATINE`. Sortez les fils du frein de la fenêtre. Retirez le berceau.

Pour le remettre :

- enfilez deux colliers neufs B et C, comme à l'étape 41 de l'établi. Avec la nouvelle platine, passez aussi deux colliers longs neufs, comme à l'étape 15 ;
- refaites les étapes 17 à 46, avec des colliers neufs pour D, pour les fils du frein et pour les câbles des moteurs (2). Laissez les rubans blanc et jaune en place ;
- avant de fermer la plaque inférieure, refaites les étapes 52 et 53, puis les [contrôles](#controles) « Avant toute mise sous tension » ;
- à la première mise sous tension, limitez l'alimentation à 1 A et contrôlez la tension à la sortie de la platine. Montez ensuite la limite à 5 A et lancez le suivi. **Vous devez entendre le frein AD se libérer** avant de déplacer l'axe AD.

### Câble d'alimentation

- 12 V, **de 11 à 15 V. Jamais 19 V.** De préférence entre 13,0 et 13,8 V : à pleine charge, environ 0,9 V se perd entre la batterie et la platine (valeur calculée).
- XT60 à contacts femelles, fil 14 AWG, 1,5 m au plus. Rouge sur le bout carré (+), noir sur le bout biseauté (−), chaque soudure isolée.
- **F0, 15 A, à moins de 20 cm du + de la batterie. Il est obligatoire :** F3 ne protège pas ce câble. F0 et F3 ne savent couper que 1000 A au plus. Avec un pack très puissant, un court-circuit juste à côté de la batterie peut donner plus (estimation) : protégez les premiers centimètres du câble avec une gaine, et demandez à une personne qualifiée quel fusible utiliser.
- **Avant de brancher ce câble sur la monture,** F0 en place, mesurez la tension sur sa XT60 au multimètre : 11 à 15 V, le + du côté du bout carré.
- **Ne branchez jamais un pack de batterie directement sur la monture.** Beaucoup de packs de modélisme ont une XT60 qui entre dans la prise. F3 limite les dégâts, mais il n'arrête pas une tension trop élevée : un pack de quatre éléments chargé donne 16,8 V.
- **Écrivez ou gravez « Fusible 15 A à la batterie » à côté de la prise.** La bride porte les gravures « 12 V » et « 11-15 V », mais rien n'y parle de ce fusible.
- Les boîtiers d'alimentation Pegasus UPBv2 et UPBv3 ont aussi une entrée XT60 à broches mâles, d'après leurs notices : le même câble convient. Pour tout autre appareil, regardez d'abord les contacts. Contrôlez la polarité avant la première utilisation.
- Si vous n'avez qu'une alimentation avec une fiche 5,5 × 2,1 mm, faites un adaptateur court qui se termine par une XT60 à contacts femelles. Mettez un fusible de **5 A** sur ce câble et restez en dessous de 5 A. **Seulement avec une alimentation 12 V :** une alimentation 19 V qui convenait à la monture v2.0 ne doit pas servir ici, et rien dans le kit ne l'arrête.

### Attacher le câble

Tournez le côté gravé `BAS` vers le bas de votre table équatoriale, le support incliné qui porte la monture. Passez un collier dans les deux trous du bras, autour du câble. Mettez la tête du collier au-dessus ou sur le côté, jamais sous le bras. La XT60 n'a pas de verrouillage. Le câble doit ensuite descendre plus bas que le bras, pour que la platine et ses molettes passent au-dessus.

La partie la plus basse est le bras du câble : il n'est qu'à **2,0 mm** au-dessus de la plaque Vixen, et le collier passe dessous. Le boîtier du fusible d'entrée est à 3,4 mm au-dessus de la plaque (lu dans le modèle 3D). La mâchoire de votre table équatoriale ne doit donc pas dépasser le dessus de la plaque Vixen. Vérifiez-le, et vérifiez que le capot bleu s'ouvre en entier.

<a name="repere"></a>

### Le repère des fils non tordus

Sans le kit Home, la monture n'a pas de capteur de position home. Le firmware compte les limites AD à partir de la position home. Si vous tournez l'axe AD à la main puis réinitialisez la position home, les limites se déplacent avec elle, et les fils peuvent se tordre de plus en plus. Le [kit Home](../homing/README.fr.md) retrouve home, mais il ne compte pas les tours : vous avez besoin de ce repère avec lui aussi.

- Avant d'allumer, et avant de réinitialiser la position home (`:hF#`), mettez l'axe AD en position home. Vérifiez que le trait de la bride et celui du châssis sont en face l'un de l'autre, **sans un tour complet entre les deux**. En cas de doute, regardez les fils.
- Si vous avez tourné l'axe AD à la main, ramenez-le par le même chemin.

## Firmware

L'USB n'alimente pas la carte : il vous faut donc l'alimentation 12 V pour flasher. Faites avant cela les cinq premiers [contrôles](#controles).

Mettez `HEMY_KIT_POWER` sur `ON` dans [`Config.h`](../../../../firmware/OnStepX/Config.h) et [flashez](../../../../firmware/README.md) (guide en anglais). Les limites AD sont alors de ±180°, quoi qu'il soit écrit plus bas dans le fichier. Elles sont comptées en angle horaire, et la position home est à +90°. Elles permettent donc 90° d'un côté de la position home, mais 270° de l'autre, ce qui est trop pour les fils. De ce côté, ce sont les **limites de méridien** qui arrêtent l'axe en premier, à environ 105° de la position home avec le réglage standard de 15°. **Gardez ces limites à 15° ou moins, jamais plus** (15° font 60 minutes dans les applications qui comptent en minutes). Un télescope long peut demander une valeur plus petite. Si le faisceau de la platine est branché sur la carte principale, flashez par la prise USB de la platine : voir le [guide de câblage](../../../../hemy-v2.0/wiring.md#usb) (en anglais).

Si votre monture a déjà fonctionné avec un autre firmware, envoyez `:GXA0#` : la réponse doit être `0`, pour que les limites viennent de `Config.h`. Si c'est `1`, suivez [Update a mount that already works](../../../../firmware/README.md#update-a-mount-that-already-works) (mettre à jour une monture qui fonctionne déjà, en anglais).

<a name="controles"></a>

## Contrôles avant de monter un télescope

**Avant toute mise sous tension, plaque inférieure encore ouverte :**

- [ ] Alimentation débranchée, F3 et son capot en place : aucun bip entre le + et le − de la XT60
- [ ] Toujours débranchée, rien de branché sur la platine. Pointe noire sur le − de la XT60, pointe rouge sur F1, puis sur F2 : un fusible à lame a deux petits points de métal nu à son bout extérieur. Aucun bip qui dure. Un bip très court est normal : les condensateurs se chargent. **Ne sautez pas ce contrôle :** le module Pololu cache au multimètre tout ce qui vient après lui
- [ ] Toujours débranchée : aucun bip entre le métal nu de la monture et le + de la XT60, puis F1, puis F2. Touchez l'entretoise en laiton du moteur AD, sous le collier D, puis l'intérieur du trou M6 libre à côté de la plaque Vixen. Du métal anodisé cacherait un défaut

**Sous tension, plaque inférieure encore ouverte.** La carte à fusibles est sous tension : gardez les outils, vos manches et vos doigts à distance.

- [ ] Première mise sous tension en 12 V, limitée à 1 A
- [ ] 12 V et bonne polarité à la sortie de la platine. Montez ensuite la limite de l'alimentation à 5 A : les moteurs peuvent demander plus de 1 A
- [ ] **Débranchez l'alimentation.** Relevez la monture et fixez-la solidement par sa plaque Vixen, à un établi ou à un trépied que quelqu'un tient, l'axe AD à peu près vertical. La platine et le corps de la monture doivent pouvoir tourner sans rien toucher. La plaque inférieure, qui retient le berceau, est encore ouverte : tendez un ruban adhésif devant les deux jambes du berceau, d'une plaque latérale à l'autre, loin des fusibles. Là où il passe devant les fils, doublez-le d'un autre morceau, colle contre colle. Rebranchez l'alimentation
- [ ] Réglez la date, l'heure et votre position, ou attendez le GPS, puis lancez le suivi. Avant cela, les boutons n'ont aucun effet. **Vous devez entendre le frein AD se libérer.** Sinon, ne déplacez pas l'axe AD : débranchez l'alimentation et contrôlez les deux fils du frein sur P3
- [ ] Les deux axes sur toute leur course, deux fois, avec les boutons : rien ne frotte, aucun fil ne tire, aucun ne passe derrière l'écran. Revenez ensuite en position home avec les moteurs, débranchez l'alimentation et regardez le bout du tube passe-câble avec la lampe : une trace brillante veut dire que la poulie le touche. Rebranchez l'alimentation pour le point suivant
- [ ] L'axe AD s'arrête tout seul de chaque côté, avant un demi-tour depuis la position home. Avec les limites standard, attendez-vous à une valeur entre 90 et 105° (lu dans le code, pas essayé)

**Ramenez les deux axes en position home avec les moteurs, puis débranchez l'alimentation.** Couchez la monture sur le côté platine, ouverture vers le haut, et retirez le ruban adhésif. Regardez encore une fois : les deux cales de 10 mm sont sur la table. Refaites l'essai de la bande de papier, étape 52 du [montage](#montage). Fermez ensuite la plaque inférieure avec ses quatre vis.

- [ ] Une heure au plein courant annoncé, **2,4 A** à la platine v2.0 ou **7,5 A** à la nouvelle platine, monture couchée, plaque inférieure vers le haut. La monture peut prendre 3 A de plus : réglez la limite de l'alimentation à 6 A avec la platine v2.0, à **11 A** avec la nouvelle platine, ou prenez votre batterie avec F0. Connecteurs et fils tièdes au plus. Les fusibles chauffent davantage. Débranchez, ouvrez le capot bleu et mesurez aussitôt le porte-fusible de F3. Retirez ensuite la plaque inférieure et mesurez la carte à fusibles, sans attendre. **Au-dessus de 80 °C sur le porte-fusible de F3, ou de 60 °C sur la carte à fusibles, n'utilisez pas la monture à ce courant.** À 10,5 A, l'estimation grossière donne déjà 60 °C sur la carte à fusibles quand l'air de la monture est à 15 °C : vous devrez peut-être utiliser moins de courant. Laissez ensuite refroidir, alimentation débranchée, et vérifiez avec deux doigts que les deux vis M3x4 de la carte à fusibles sont encore serrées. Refermez la plaque inférieure
- [ ] La platine, molettes ouvertes de 8 mm, passe au-dessus de la bride, du boîtier du fusible d'entrée et du câble dans toutes les positions
- [ ] Les 12 vis de la bride et les 4 vis de la plaque Vixen repérées à la peinture, et le repère des fils non tordus tracé
- [ ] [Essai du frein](../../../../hemy-v2.0/assembly.fr.md#etape-18) réussi, ou télescope dans la limite donnée en haut de cette page
- [ ] Première fois avec le télescope : tube tenu à la main à la mise sous tension. Le frein AD s'ouvre pendant environ 1,5 s, et l'axe DEC n'a pas de frein
- [ ] Avec le télescope, la caméra et les câbles, tube tenu à la main : allez lentement à chaque limite AD et tournez l'axe DEC sur toute sa course. Gardez 30 mm entre la caméra et le trépied. S'il y a moins, réduisez les limites de méridien de 60 à 30 minutes (`:SXE9,30#` et `:SXEA,30#`). Ne les réglez jamais au-dessus de 60 minutes (15°). Faites aussi la dernière ligne de la [liste de contrôle finale](../../../../hemy-v2.0/assembly.fr.md#controle-final), sur la place libre autour de l'axe AD
- [ ] Après la première nuit, puis une fois par an : [contrôle des câbles](../README.fr.md#controle-cables)

## Changer un fusible

Si les moteurs marchent encore, ramenez d'abord la monture en position home : c'est le cas quand seul F1 a fondu. Soutenez ensuite le télescope et débranchez la XT60 : l'axe DEC n'a pas de frein. Attendez que les fusibles soient froids.

- **F3, à l'entrée.** Pas besoin d'ouvrir la monture. Glissez le pouce le long du boîtier blanc, vers le capot bleu : il accroche la lèvre du capot et l'ouvre. N'appuyez pas sur la grande face du capot : cela le ferme. Le capot tourne vers la bride et reste attaché. Ouvrez-le jusqu'à ce qu'il touche presque la bride. Tirez le fusible tout droit avec une petite pince à fusibles MINI en plastique ou une pince plate, **de 10 mm de large au plus** : une pince plus large bute sur le boîtier, et les doigts ont trop peu de place. Mettez-en un neuf de **15 A, jamais plus**, et appuyez sur le capot jusqu'au clic.
- **F1 et F2, dans la monture.** Le berceau en plastique est moins solide à chaud : attendez que la carte soit froide. Retirez le télescope. Descendez la monture de son support et couchez-la, **la plaque inférieure vers le haut** : cette plaque est la seule pièce qui retient le berceau, et en position home, sur la table équatoriale, elle regarde vers le bas. Retirez ensuite ses quatre vis. **Écartez d'abord les deux fils jaunes du frein : ils passent juste sous F1, du côté où il sort.** S'ils ne s'écartent pas assez, coupez leur petit collier et mettez-en un neuf à la fin. Tenez la carte d'une main et, de l'autre, tirez le fusible **vers la bride**. Il y a peu de place sous F1 : avec une petite pince, il faut peut-être s'y prendre en deux fois. Remplacez le fusible par un fusible de **la même valeur**. Refaites l'essai de la bande de papier, étape 52 du [montage](#montage), puis refermez la plaque inférieure avant de relever la monture.
- **Avec le kit Contrepoids, avant d'ouvrir la monture pour F1 ou F2.** La plaque inférieure est sous la plaque du contrepoids. Suivez [Ouvrir la monture plus tard](../counterweight/README.fr.md#ouvrir) dans le guide du kit Contrepoids, pour ouvrir et pour refermer, dans l'ordre qu'il donne : le télescope s'enlève en premier, puis le contrepoids. Si les moteurs ne marchent plus et que la monture n'est pas en position home, **n'agissez pas seul**.

Si un fusible fond de nouveau, arrêtez et cherchez le court-circuit.

Si rien ne fonctionne, regardez d'abord F0 et F3. Les deux font 15 A : l'un ou l'autre peut fondre, ou les deux. Regardez ensuite F1 et F2.

## Revenir à la v2.0

Il vous faut l'ancienne bride avec sa carte, la fiche à 2 broches de IN1, la XT30 femelle de la carte à fusibles, un porte-fusible en ligne avec un fusible de 3 A, du fil 18 AWG, du ruban polyimide, et un câble d'alimentation avec une fiche 5,5 × 2,1 mm. Il vous faut aussi quatre colliers neufs de 2,5 × 100 mm, pour la paire 12 V, les câbles des moteurs (2) et les fils du frein. Si vous gardez la nouvelle platine, ajoutez-en deux de 3,6 × 300 mm.

1. [Sortez le berceau](#sortir-le-berceau). La plaque supérieure reste ouverte jusqu'à l'étape 7. Si vous avez la carte-fiche IN1, retirez-la aussi de IN1 : il vous faut alors une fiche à 2 broches.
2. Retirez la plaque Vixen, les 12 vis M3x30 et la nouvelle bride. Ses fils sortent avec elle.
3. Remontez l'ancienne bride avec ses 12 vis M3x30 de **classe 12.9**, puis la plaque Vixen, comme à l'[étape 17 du guide v2.0](../../../../hemy-v2.0/assembly.fr.md#etape-17).
4. Faites un câble en fil 18 AWG entre IN1 et la platine : la fiche à 2 broches, un fusible en ligne de **3 A** sur le fil +, près de cette fiche, et la XT30 femelle. L'étape 22 du [guide du kit Platine](../saddle/README.fr.md#montage) donne sa longueur, son contrôle, son collier et sa place. Avec la platine v2.0, le ruban jaune ne sert plus de repère : attachez la paire là où elle arrive à l'entretoise, sans tirer. **IN1 ne reçoit qu'une seule fiche :** si le câble de l'ancienne bride y allait, isolez son bout et branchez l'alimentation sur la prise jack de la carte principale.
5. **F0, sur le câble d'alimentation, doit être de nouveau de 5 A.** Un fusible de 15 A ne protège pas les pistes fines des anciennes cartes.
6. Retirez le bouchon de la prise jack de la carte principale. Effacez ce que vous avez écrit à côté de cette prise et dans la plaque inférieure.
7. Refermez la monture, alimentation débranchée :
    - avant de brancher quoi que ce soit sur IN1 ou U13, faites les contrôles au multimètre du [faisceau de la platine](../../../../hemy-v2.0/wiring.md#saddle-harness) du guide de câblage v2.0 (en anglais). Il ne doit pas y avoir de bip non plus entre le + et le − de la sortie de la platine. Avec la nouvelle platine, faites plutôt les contrôles de son propre guide ;
    - faites les étapes 39 à 46 de [Refermer le haut](#refermer-le-haut), sans l'étape 43 et sans le ruban du berceau. Les fils du frein montent entre les deux moteurs, côte à côte : tenez-les là avec un collier fin, sans boucle du côté de la poulie DEC. La fiche de IN1 est celle du nouveau câble, sans condensateurs. Avant l'étape 45, repliez le mou de ce câble à plat derrière le moteur DEC et collez-le avec du ruban polyimide ;
    - faites l'essai de la bande de papier sur la XT30 et le porte-fusible, comme à l'étape 39 du [guide du kit Platine](../saddle/README.fr.md#fermer-la-monture), puis fermez la plaque inférieure.
8. Contrôlez la polarité de l'alimentation au multimètre : plus rien ne protège la monture contre une alimentation inversée. À la première mise sous tension, limitez l'alimentation à 1 A et contrôlez la polarité à la sortie de la platine. Seulement ensuite, mettez `HEMY_KIT_POWER` sur `OFF` et flashez.

**Si vous gardez la nouvelle platine :** les fusibles de chaque combinaison sont dans le [tableau des kits](../README.fr.md#quels-fusibles-quel-courant). F1 redevient un fusible en ligne de 3 A. De plus :

- **avant l'étape 4,** refaites les fils 12 V de la platine, comme dans le [guide du kit Platine](../saddle/README.fr.md) : sans ce kit, ils sont trop courts, 85 mm au lieu de 110 mm ;
- **avant l'étape 7,** passez deux colliers longs neufs autour du moteur AD et posez le câble USB, comme aux étapes 19 et 20 du même guide : l'étape 1 a coupé les anciens colliers.
