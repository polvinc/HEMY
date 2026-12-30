[Accueil](../../README.fr.md) · [Toutes les améliorations](../README.fr.md) · [Kit Platine](README.fr.md) · **Acheter** · [Construire](build.fr.md) · [Utiliser](use.fr.md) · *[In English](buy.md)*

# Acheter le kit Platine

Environ 220 EUR pour le kit complet : première estimation, port et taxes compris. La platine n'a pas encore de devis en 7075. Quatre commandes :

| Commande | Vous recevez | Fichier à envoyer |
|---|---|---|
| [1. Usinage](#1-usinage) | 2 modèles, 3 pièces en aluminium | [zip](downloads/HEMY-Saddle-kit_NOT-TESTED_1-machining.zip?raw=true) |
| [2. Impression](#2-impression) | 3 modèles, 4 pièces, et 2 pièces d'essai | [STEP](downloads/HEMY-Saddle-kit_NOT-TESTED_2-printing_STEP.zip?raw=true) pour un service, [STL](downloads/HEMY-Saddle-kit_NOT-TESTED_2-printing_STL.zip?raw=true) pour votre imprimante |
| [3. Cartes](#3-cartes) | 2 cartes | [zip](downloads/HEMY-Saddle-kit_NOT-TESTED_3-boards.zip?raw=true) |
| [4. Magasins](#4-magasins) | connecteurs, fils, vis | - |

## Mesurer d'abord, acheter le métal en dernier

Achetez d'abord les deux [pièces d'essai](#pièces-dessai) et les vis. Elles servent à contrôler votre monture avant de payer le métal.

1. Retirez l'ancienne platine : étapes 13 à 18 de [Construire](build.fr.md#ouvrir-la-monture).
2. Comptez les trous de la couronne de sortie DEC : **16 taraudages libres et 4 vis noyées.**
3. Mesurez l'arbre creux : 19 mm à l'intérieur. Il dépasse de la couronne de 8,5 mm, **8,7 mm au plus**.
4. Mesurez le bossage du réducteur DEC, la partie ronde qui dépasse : 45,0 mm. Mesurez le corps rond des deux mâchoires : 23,0 mm. Si l'une des vôtres est plus grosse, demandez à l'atelier un alésage égal à votre mesure + 0,10 mm.
5. Montez la platine en plastique avec ses 12 vis, les mâchoires et les molettes. Tournez DEC à la main sur un tour complet, molettes serrées, puis ouvertes de 8 mm. Rien ne doit toucher.

Un compte différent, un arbre plus petit ou qui dépasse davantage : ne commandez pas, [écrivez-nous](https://github.com/polvinc/HEMY/issues). En attendant, l'ancienne platine peut reprendre sa place. **Ne mettez jamais de télescope sur la platine en plastique.**

## 1. Usinage

> [!WARNING]
> **SD-01 tient le télescope : aluminium 7075-T6 seulement, jamais 6061.** En 6061-T6, la marge calculée tombe à 1,0 dans le pire cas : la platine pourrait se déformer. JLCCNC choisit `Aluminum 6061` d'office : mettez 7075, et collez le texte ci-dessous dans la remarque.

| Ref | Qté | Pièce | Matière | Taille, mm | À savoir | Fichiers | |
|---|---|---|---|---|---|---|---|
| SD-01 | 1 | Platine | 7075-T6 SEULEMENT, anodisé | 120 x 100 x 32,2 | 15 taraudages : voir le plan. Alésages de 45,1 et 23,1 mm : +0,05/0 après anodisation | [STEP](step/SD-01%20Saddle.step?raw=true), [plan](drawings/SD-01%20Saddle.pdf) | <img src="pictures/parts/SD-01.png" width="110" alt="Platine"> |
| SD-02 | 2 | Plaque d'arrêt | 6061-T6, 8 mm | 40 x 12 x 8 | Pour une queue d'aronde Losmandy seulement. Facile à faire soi-même dans du plat de 12 x 8 : deux trous fraisés, à 30 mm l'un de l'autre | [STEP](step/SD-02%20Stop%20plate.step?raw=true) | <img src="pictures/parts/SD-02.png" width="110" alt="Plaque d'arrêt"> |

Chez [JLCCNC](https://jlccnc.com), les choix faits sur la page web comptent plus que le plan :

| Pièce | Matière | Taraudages | Finition |
|---|---|---|---|
| SD-01 | **7075** | **Oui,** avec le plan PDF | microbillage et anodisation, naturelle ou noire |
| SD-02 | 6061 | Non | brut d'usinage, ou anodisation |

Collez chaque texte tel quel, en anglais, dans la case `CNC Remark` de sa pièce. Si vous avez mesuré un alésage plus grand, changez-le dans le texte.

```text
SD-01 Saddle, 1 piece, never built before. Aluminium 7075-T6 ONLY. Not 6061, not 6082.
Please follow the two-page drawing, revision C, for the 15 threads (H4 to H8), depths and tolerances: the STEP file shows threads as plain holes.
After anodising: bores 45.1 mm and 23.1 mm (two), +0.05/0.
Anodising, natural or black, 10 to 20 micrometres. Plug the threads.
Right file: 184 256 mm3, nothing engraved.
Please confirm the drawing.
```

```text
SD-02 Stop plate, 2 pieces: aluminium 6061-T6, 40 x 12 x 8 mm. Two holes of 5.5 mm, countersunk to 11 mm at 90 degrees on one face, for M5 flat head screws. No thread, no drawing. As machined, or anodised.
```

## 2. Impression

**Dans un service d'impression, en SLS** (un laser fond de la poudre de nylon)

| Ref | Qté | Pièce | Matière | Taille, mm | Comment l'imprimer | Fichiers | |
|---|---|---|---|---|---|---|---|
| SD-03 | 2 | Tube passe-câble | PA12 en SLS, jamais en filament | 62,4 x 53,5 x 70,5 | Un à monter, un de rechange. En filament, son pied casserait si on tirait sur les fils | [STL](stl/SD-03%20Cable%20tube.stl?raw=true), [STEP](step/SD-03%20Cable%20tube.step?raw=true) | <img src="pictures/parts/SD-03.png" width="110" alt="Tube passe-câble"> |

**Sur votre imprimante, ou dans le même service**

| Ref | Qté | Pièce | Matière | Taille, mm | Comment l'imprimer | Fichiers | |
|---|---|---|---|---|---|---|---|
| SD-05 | 1 | Tiroir | PETG ou PA12 | 66,4 x 24,8 x 23,7 | Façade sur le plateau, 4 parois, remplissage 60 % ou plus, sans support | [STL](stl/SD-05%20Drawer.stl?raw=true), [STEP](step/SD-05%20Drawer.step?raw=true) | <img src="pictures/parts/SD-05.png" width="110" alt="Tiroir des connecteurs"> |
| SD-06 | 1 | Couvercle du tiroir | PETG ou PA12, comme le tiroir | 66,4 x 25,2 x 9,5 | Pareil | [STL](stl/SD-06%20Drawer%20lid.stl?raw=true), [STEP](step/SD-06%20Drawer%20lid.step?raw=true) | <img src="pictures/parts/SD-06.png" width="110" alt="Couvercle du tiroir"> |

```text
The quantity is in the name of each file: 2 pieces of SD-03.
SD-03: nylon PA12, by SLS only, never filament. Please remove all the powder, also from the two notches at the free end.
SD-05 and SD-06: nylon PA12, by SLS. Or PETG with filament: front face on the bed, 4 walls, 60 % infill or more, no support.
```

Chez [JLC3DP](../../hemy-v2.0/order/2-printing.md#at-jlc3dp), commandez les trois en nylon SLS, et demandez lequel de leurs nylons est du PA12 : leurs pages ne le disent pas. Les pièces d'essai peuvent être en PLA.

### Pièces d'essai

Elles ne sont pas dans les zips. **Ne les utilisez jamais avec un télescope.**

| Ref | Qté | Pièce | Matière | Taille, mm | Comment l'imprimer | Fichiers | |
|---|---|---|---|---|---|---|---|
| SD-04 | 1 | Tube d'essai | PETG ou PLA | 62,4 x 53,5 x 70,0 | Debout sur ses trois pattes, supports dans le rebord. Il porte la marque `TRIAL` | [STL](stl/SD-04%20Trial%20tube.stl?raw=true), [STEP](step/SD-04%20Trial%20tube.step?raw=true) | <img src="pictures/parts/SD-04.png" width="110" alt="Tube d'essai"> |
| SD-01 | 1 | Platine en plastique | n'importe quel plastique | 120 x 100 x 32,2 | Environ 184 cm³ si elle est pleine. Taraudez les trous des molettes en M6, ou percez-les à 6,3 mm et tenez les molettes avec du ruban | [STEP](step/SD-01%20Saddle.step?raw=true) | <img src="pictures/parts/SD-01.png" width="110" alt="Platine d'essai en plastique"> |

## 3. Cartes

Une de chaque. Le 12 V et l'USB ont chacun leur carte : le 12 V ne peut jamais atteindre un contact USB par un connecteur.

| Ref | Qté | Carte | Réglages | Taille, mm | À savoir | Fichiers | |
|---|---|---|---|---|---|---|---|
| SD-12V | 1 | Carte 12 V | 2 couches - 1,6 mm - 2 oz | 47,4 x 17,6 | **Cuivre 2 oz (70 µm), deux faces.** En 1 oz, elle chauffe trois fois plus | [gerber](boards/saddle12v/saddle12v-gerbers.zip?raw=true), [composants](boards/saddle12v/saddle12v-bom.csv), [positions](boards/saddle12v/saddle12v-pos.csv) | <img src="boards/saddle12v/render/saddle12v-top.png" width="110" alt="Carte 12 V"> |
| SD-USB | 1 | Carte USB | 2 couches - 1,0 mm - 1 oz | 24,0 x 17,6 | **Épaisseur 1,0 mm,** pas 1,6 | [gerber](boards/saddleusb/saddleusb-gerbers.zip?raw=true), [composants](boards/saddleusb/saddleusb-bom.csv), [positions](boards/saddleusb/saddleusb-pos.csv) | <img src="boards/saddleusb/saddleusb-top.png" width="110" alt="Carte USB"> |

```text
Two different boards. Bare boards, no assembly: the parts and position files are for a later order.

SD-12V: 2 layers, 1.6 mm, surface finish HAL lead-free.
Copper: 2 oz (70 micrometres) on BOTH faces. Please confirm it.
Please accept: plated slots 0.6 mm wide, and 0.5 mm of board left between two holes of 1.6 mm and the edge.

SD-USB: 2 layers, thickness 1.0 mm, NOT 1.6 mm. Copper 1 oz. Surface finish: any.
Please accept: plated slots 0.6 mm wide that end 0.58 mm from the edge.
```

- **Polarité de la XT60 : contrôlez-la avant de commander.** Imprimez la carte 12 V à l'échelle 1:1. Tenez la vraie XT60PW-F **sous** la feuille, broches en haut, nez vers l'avant : son + moulé tombe sur la pastille carrée marquée +, à gauche.
- Les contacts du connecteur USB sont espacés de 0,5 mm. Sans air chaud, commandez la carte USB assemblée, avec USB4105-GF-A-060 pour J1, et contrôlez le sens de U1, D1 et J1 dans l'aperçu.
- **Adaptateur USB PCB09, 1 pièce.** Reprenez le vôtre : il est soudé au câble de l'ancienne platine. Ou commandez-en [un neuf](../../hemy-v2.0/order/3-boards.md#options), avec le fichier de **mars 2025**.

### Option : carte de liaison

Elle remplace PCB09 et permet d'utiliser les deux prises USB : voir [sa page](link-board.fr.md), et [comment la commander](boards/linkboard/README.md#order) (en anglais).

| Ref | Qté | Carte | Réglages | Taille, mm | À savoir | Fichiers | |
|---|---|---|---|---|---|---|---|
| SD-link | 1 | Carte de liaison | 4 couches - 1,6 mm - 1 oz | 31,6 x 11,9 | Plus petit trou 0,3 mm, isolement 0,15 mm. Chez JLCPCB, empilage JLC04161H-7628. Assemblage du dos seulement | [gerber](boards/linkboard/linkboard-gerbers.zip?raw=true), [composants](boards/linkboard/linkboard-bom.csv), [positions](boards/linkboard/linkboard-pos-back.csv) | <img src="boards/linkboard/linkboard-front.png" width="110" alt="Carte de liaison"> |

| Acheter | Pour la carte de liaison | Lien |
|---|---|---|
| 5 | Embase JST GH, 5 contacts, SM05B-GHS-TB (J2) | [C189896](https://www.lcsc.com/product-detail/C189896.html) |
| 5 | Embase JST SH, 4 contacts, SM04B-SRSS-TB (J3, J4) | [C160404](https://www.lcsc.com/product-detail/C160404.html) |
| 20 | Barrette 2 × 2 broches, 2,54 mm, PZ254V-12-4P (J1) | [C492419](https://www.lcsc.com/product-detail/C492419.html) |
| 1 | Boîtier JST GHR-05V-S, et 5 fils 28 AWG déjà sertis pour lui | boîtier : [C160419](https://www.lcsc.com/product-detail/C160419.html). Fils : chercher : JST GH pre-crimped wire |
| 1 | Câble « Qwiic », 100 mm, une ou deux fiches JST SH à 4 contacts | chercher : Qwiic cable 100 mm |
| 1 de chaque | Câbles Qwiic de 300 et 200 mm, **deux** fiches. Avec le kit Home seulement | chercher : Qwiic cable |

## 4. Magasins

LCSC pour l'électronique. Le reste vient des magasins où vous avez pris les pièces et les vis de votre monture. « Acheter » compte les pièces de rechange.

### LCSC

| Acheter | Quoi | Choisir | Lien |
|---|---|---|---|
| 1 | Prise XT60 J2 | Amass XT60PW-F. Ses broches doivent traverser une carte de 1,6 mm | [C428722](https://www.lcsc.com/product-detail/C428722.html) |
| 2 | Prises jack 12 V J3 et J4 | Same Sky PJ-063AH, 5,5 × 2,1 mm, 8 A | [C22434582](https://www.lcsc.com/product-detail/C22434582.html). Épuisé le 29 décembre 2026 : [DigiKey](https://www.digikey.fr/en/products/result?keywords=PJ-063AH) en a |
| 4 | Fusibles F4 et F5, à souder | 5 A **temporisé**, 1206, 63 V : SF-1206SA500M-2, temporisé d'après sa fiche Bourns | [C3177555](https://www.lcsc.com/product-detail/C3177555.html). 36 en stock (30 déc.) |
| 5 | Fusible F1, **avec** le kit Alimentation | fusible MINI **10 A**. Déjà dans la liste du kit Alimentation : achetez-le une seule fois | [C151094](https://www.lcsc.com/product-detail/C151094.html) |
| 5 | Fusible F1, **sans** lui | fusible MINI **3 A** | [C151092](https://www.lcsc.com/product-detail/C151092.html) |
| 20 | Barrette, pour un PCB09 neuf seulement | 2 × 2 broches, 2,54 mm | [C492419](https://www.lcsc.com/product-detail/C492419.html) |
| 1 de chaque | Composants de la carte USB, si vous la soudez vous-même | - | [sa liste](boards/saddleusb/saddleusb-bom.csv). J1 en rupture chez LCSC (30 déc.) : prenez [C3020560](https://www.lcsc.com/product-detail/C3020560.html) et limez ses picots à ras sous la carte |

### Vis

La plupart des références Bricovis sont celles de la [liste de la HEMY v2.1](../../hemy-v2.1/buy.fr.md).

| Acheter | Quoi | Usage |
|---|---|---|
| 12 | Tête cylindrique M3x30, **classe 12.9** : [`TCHC03/030A12NOPF`](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-acier-12-9-noir-filetage-partiel-din-912-tchca12nopf/#TCHC03/030A12NOPF) | Platine. Reprenez les vôtres si les têtes portent la marque 12.9 |
| 3 | Tête fraisée M3x8, ISO 10642 : [`TFHC03/008A2EF`](https://www.bricovis.fr/produit-vis-a-tete-fraisee-hexagonale-creuse-filetage-total-inox-a2-din-7991-tfhca2/#TFHC03/008A2EF) (DIN 7991) | Tube passe-câble |
| 2 | Tête bombée M3x25, ISO 7380 : [`TBHC03/025A2`](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/025A2) | Tiroir et couvercle |
| 4 | Tête fraisée M5x16, ISO 10642, **acier 8.8 ou plus** : [`TFHC05/016A10NOEF`](https://www.bricovis.fr/produit-vis-a-tete-fraisee-hexagonale-creuse-filetage-total-acier-10-9-noir-din-7991-tfhca10noef/#TFHC05/016A10NOEF) (DIN 7991, classe 10.9) | Plaques d'arrêt |
| 2 | M2x8 avec écrou, tête de 4 mm au plus : [`TCHC02/008A2EF`](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-inox-a2-filetage-total-din-912-tchca2ef/#TCHC02/008A2EF), écrou [`ECRHU02A2`](https://www.bricovis.fr/produit-ecrou-hu-inox-a2-din-934-ecrhua2/#ECRHU02A2) | Cartes |
| 2 | Vis pour votre queue d'aronde, qui dépasse de 3 à 8 mm | Butées |
| 1 | Entretoise hexagonale M3, 11 mm, mâle-femelle, filetage de 6 mm | Adaptateur USB, si le vôtre n'en a pas |
| 2 | Option : insert laiton M2x3, 3,2 mm | Dans le tiroir, pour les câbles USB-C à vis |

### Fils et colliers

| Acheter | Quoi | Usage |
|---|---|---|
| 0,4 m de chaque | Fil silicone **16 AWG**, rouge et noir, cuivre, 200 °C : DFRobot [`FIT0584`](https://www.digikey.fr/en/products/detail/dfrobot/FIT0584/9559253), 1 m de chaque | 12 V |
| 0,6 m | Câble USB 2.0 blindé, **28AWG/1P + 28AWG/2C**, aussi souple que possible, 4,7 mm d'épaisseur au plus | USB |
| 0,1 m | Gaine tressée, PET, 6 mm : [GAIT06](https://www.gotronic.fr/art-gaine-tressee-gait06-15337.htm) | Fils 12 V |
| 4 | Collier 3,6 × 300 mm, bande de 1,2 mm d'épaisseur au plus | Câble USB |
| 8 | Collier 2,5 × 100 mm : [`COLSER02.5/98NYLNO`](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER02.5/98NYLNO) (98 mm) | Tiroir, câbles moteurs |
| 4 | Collier 2,5 × 150 mm, si le kit Alimentation est déjà monté : [`COLSER02.6/160NYLN`](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER02.6/160NYLN) (160 mm) | Pour rattacher ses fils |
| - | Ruban polyimide, ruban jaune 3 mm, gaine thermorétractable ([assortiment GT40N](https://www.gotronic.fr/art-pochette-de-gaine-thermo-noire-gt40n-5175.htm)), frein-filet ([Loctite 243](https://www.bricovis.fr/produit-frein-filet-moyen-loctite-243-5ml-loc2435ml/)), carton 0,5 mm | - |

**Avec le kit Alimentation, pas de XT30 :** la paire est dans la liste de ce kit, moitié femelle sur la carte à fusibles, moitié mâle pour la platine. Ne gardez jamais une XT30 en trop près de la monture : elle ne doit jamais aller sur `INPUT`.

**Sans le kit Alimentation, ajoutez :** 1 paire de connecteurs XT30U ([LCSC C99101](https://www.lcsc.com/product-detail/C99101.html), [LCSC C99102](https://www.lcsc.com/product-detail/C99102.html)), 1 porte-fusible en ligne pour F1, 10 mm d'épaisseur au plus, 1 fusible de 5 A ([LCSC C151093](https://www.lcsc.com/product-detail/C151093.html)) avec son porte-fusible pour le câble d'alimentation, 1 fiche à 2 broches au pas de 2,54 mm (broches mâles : [LCSC C492401](https://www.lcsc.com/product-detail/C492401.html)) pour `IN1`, du fil 18 AWG rouge et noir, 15 mm de gaine souple, 3 à 3,5 mm à l'intérieur, pour les fils du frein.

## À la réception

| Pièce | Bon | Sinon |
|---|---|---|
| Platine, alésages | 45,10 à 45,15 mm, et 23,10 à 23,15 mm. Les mâchoires coulissent librement | renvoyez-la |
| Platine, taraudages | chaque vis et les deux molettes entrent à la main. 3 petits taraudages M3 entre les 12 trous lisses | renvoyez-la |
| Platine, passage du câble et alésage central | aucune arête vive | lime fine |
| Tube passe-câble, longueur totale | 70,5 mm, ± 0,3 | essayez l'autre tube. Les deux faux : demandez-en de neufs à l'atelier |
| Tube passe-câble, bout libre | 16,2 à 16,5 mm à l'extérieur | poncez-le |
| Ses deux encoches | un foret de 1,8 mm entre, un de 2,0 mm n'entre pas. 3,3 à 3,5 mm de profondeur, sans poudre | trop petites : limez. Trop grandes : prenez l'autre tube |

**Ensuite :** [construire le kit](build.fr.md).
