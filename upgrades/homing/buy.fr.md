[Accueil](../../README.fr.md) · [Toutes les améliorations](../README.fr.md) · [Kit Home](README.fr.md) · **Acheter** · [Construire](build.fr.md) · [Utiliser](use.fr.md) · *[In English](buy.md)*

# Acheter le kit Home

Rien à usiner. Deux commandes sur Internet, et quelques petites pièces. Première estimation : 60 à 90 EUR en tout, surtout pour l'impression, l'assemblage des cartes et le port.

| | Vous recevez | Fichiers | Où |
|---|---|---|---|
| [1. Impression](#1-impression) | 6 modèles, 8 pièces | [STEP](downloads/HEMY-Homing-kit_NOT-TESTED_2-printing_STEP.zip?raw=true), [STL](downloads/HEMY-Homing-kit_NOT-TESTED_2-printing_STL.zip?raw=true) pour les deux jauges seulement | JLC3DP, ou un autre service d'impression |
| [2. Cartes](#2-cartes) | les deux cartes des capteurs, composants soudés | [zip](downloads/HEMY-Homing-kit_NOT-TESTED_3-boards.zip?raw=true) | JLCPCB |
| [3. Petites pièces](#3-petites-pièces) | vis, deux câbles, colliers | | un vendeur de vis et un vendeur d'électronique |

## Avant de commander

Ouvrez votre monture, ou regardez pendant le montage des kits Alimentation et Platine :

1. **Le bout intérieur des tubes passe-câble a des encoches :** une sur AD (RA en anglais, le nom gravé et imprimé), deux sur DEC. Sans elles, le tube vient d'un ancien fichier, et le drapeau ne tient pas.
2. **Les entretoises en laiton du frein et du moteur DEC mesurent 5 ou 5,5 mm sur plats.** Les pinces sont dessinées pour ces deux tailles. Avec une autre, arrêtez-vous là.
3. **Depuis la face extérieure de la grande poulie :** AD jusqu'à la courroie DEC 4,7 mm, AD jusqu'au support supérieur du frein 8,5 mm, DEC jusqu'au moteur DEC 8,5 mm. Plus de 0,3 mm de moins : ne commandez pas, [écrivez-nous](https://github.com/polvinc/HEMY/issues).

## 1. Impression

**Un seul procédé pour tout : MJF (Multi Jet Fusion), en nylon PA12, noir ou gris.**

| Réf. | Qté | Pièce | Image | Matière | Taille, mm | À savoir | Fichiers |
|---|---|---|---|---|---|---|---|
| HM-01 | 1 | Drapeau AD | <img src="pictures/parts/HM-01.png" width="100" alt="Drapeau AD, un demi-disque sur une bague"> | MJF PA12, noir ou gris | 25,8 x 22,3 x 3,5 | **MJF,** ou un autre nylon avec du ruban d'aluminium, voir plus bas. Celui qui a le plus petit trou | [STL](stl/HM-01%20RA%20flag.stl?raw=true), [STEP](step/HM-01%20RA%20flag.step?raw=true) |
| HM-02 | 1 | Drapeau DEC | <img src="pictures/parts/HM-02.png" width="100" alt="Drapeau DEC, un demi-disque sur une bague"> | MJF PA12, noir ou gris | 25,8 x 22,3 x 3,5 | **MJF,** ou un autre nylon avec du ruban d'aluminium, voir plus bas. Celui qui a le plus grand trou | [STL](stl/HM-02%20DEC%20flag.stl?raw=true), [STEP](step/HM-02%20DEC%20flag.step?raw=true) |
| HM-03 | 1 | Support de capteur AD | <img src="pictures/parts/HM-03.png" width="100" alt="Support de capteur AD"> | MJF PA12, ou SLS PA12 | 31,4 x 25,9 x 7,4 | | [STL](stl/HM-03%20RA%20sensor%20bracket.stl?raw=true), [STEP](step/HM-03%20RA%20sensor%20bracket.step?raw=true) |
| HM-04 | 1 | Support de capteur DEC | <img src="pictures/parts/HM-04.png" width="100" alt="Support de capteur DEC"> | MJF PA12, ou SLS PA12 | 32,1 x 26,6 x 7,4 | | [STL](stl/HM-04%20DEC%20sensor%20bracket.stl?raw=true), [STEP](step/HM-04%20DEC%20sensor%20bracket.step?raw=true) |
| HM-05 | 2 | Contre-mâchoire | <img src="pictures/parts/HM-05.png" width="100" alt="Contre-mâchoire"> | MJF PA12, ou SLS PA12 | 5,3 x 13,8 x 7,4 | Une par axe | [STL](stl/HM-05%20Clamp%20bar.stl?raw=true), [STEP](step/HM-05%20Clamp%20bar.step?raw=true) |
| HM-06 | 2 | Jauge | <img src="pictures/parts/HM-06.png" width="100" alt="Jauge, mince à un bout"> | MJF PA12, ou tout plastique | 45,0 x 6,0 x 1,6 | Un outil : 0,6 mm d'épaisseur à un bout, 1,6 mm à l'autre | [STL](stl/HM-06%20Gauge.stl?raw=true), [STEP](step/HM-06%20Gauge.step?raw=true) |

> [!CAUTION]
> **Les drapeaux doivent arrêter la lumière infrarouge.** La poudre MJF contient du carbone, elle devrait le faire. Un plastique blanc ou teint, pas forcément : dans ce cas, collez du ruban aluminium sur une face du demi-disque, jusqu'aux bords. N'imprimez jamais les drapeaux en filament.

**Chez JLC3DP :** choisissez le nylon MJF `PA12-HP`, gris. Envoyez cinq fichiers, sans HM-06 : 1,6 mm, c'est trop mince pour cet atelier. Imprimez les deux jauges sur n'importe quelle imprimante, dans n'importe quel plastique. Le 28 décembre 2026, chaque pièce coûtait 1,05 USD dans un autre nylon (SLS, `3201PA-F`), hors taxes et hors port.

Texte à copier pour l'atelier. Il demande du PA12 MJF noir ou gris, et des drapeaux qui arrêtent l'infrarouge :

```text
The quantity is in the name of each file.
All in PA12 by MJF (Multi Jet Fusion), black or grey.
HM-01 and HM-02 must stop infrared light: no other process, no white plastic, no plastic that is only dyed black.
The other parts: ask me before you use another process.
```

## 2. Cartes

Deux cartes identiques arrivent en **un petit panneau que vous cassez en deux**. Un panneau suffit pour une monture. La plus petite commande est de 5 panneaux, dont 2 avec leurs composants.

| Réf. | Qté | Carte | Image | Réglages | Taille, mm | Fichiers |
|---|---|---|---|---|---|---|
| HM-sensor | 1 | Panneau de deux cartes capteur | <img src="boards/homesensor/homesensor-top.png" width="160" alt="Panneau de deux cartes capteur, la seconde tournée d'un demi-tour"> | 2 couches - 1,6 mm - 1 oz - vert ou noir seulement | 24,0 x 19,2 | [gerber](boards/homesensor/homesensor-gerbers.zip?raw=true), [composants](boards/homesensor/homesensor-bom.csv), [positions](boards/homesensor/homesensor-pos.csv) |

Texte à copier pour l'atelier. Il demande 5 panneaux dont 2 assemblés, et de confirmer le sens de U1, U2 et D1 avant l'assemblage :

```text
One design, already in a panel of two boards: 24.0 x 19.2 mm, 2 layers, 1.6 mm.
Copper 1 oz (35 micrometres). Surface finish: any. Colour: green or black only.
Please make 5 panels, 2 of them assembled (the smallest order: one mount needs 1). The quantity is the number of panels.
Economic assembly, top side. Panel by customer. Tooling holes: added by customer.
Please confirm the direction of U1, U2 and D1 with me before the assembly.
```

1. Chez JLCPCB, choisissez l'assemblage **Economic**, *top side*, *Panel by customer*, *Tooling holes: added by customer*. L'assemblage *Standard* refuse un panneau aussi petit.
2. Vérifiez que tous les composants sont en stock. Ne prenez pas une autre référence sans contrôler sa taille et ses broches. La puce SN74LVC1G17DBVR (C7836, U2 et U12) est en rupture (30 déc.) : choisissez C19829662, la même référence d'un autre fabricant, après avoir comparé les deux fiches techniques.
3. **Comparez l'aperçu avec ce tableau avant de payer.** Regardez la carte du bas. Celle du haut est la même, tournée d'un demi-tour.

   | Composant | Dans l'aperçu, carte du bas |
   |---|---|
   | U1, le capteur | fente parallèle au grand côté, broche 1 (point blanc) **en bas à gauche**. Tourné d'un demi-tour, il se soude aussi, mais rien ne marche |
   | U2, 5 broches | broche 1 (triangle blanc) **en haut à gauche** |
   | D1, la LED | cathode (bout fermé du cadre blanc) **à droite** |
   | J1, le connecteur | ouverture vers le **bord du haut** |

4. À l'arrivée, tenez chaque carte avec une pince plate près de la ligne de petits trous, jamais par ses composants. Cassez, puis limez le bord.

## 3. Petites pièces

Deux colliers de rechange par taille sont comptés, mais aucune vis : prenez-en quelques-unes de plus. La plupart des références avec un lien sont celles de la [liste de la HEMY v2.1](../../hemy-v2.1/buy.fr.md).

| À acheter | Quoi | Pour |
|---|---|---|
| 4 | Vis à tête cylindrique M2x10 : [`TCHC02/010A2EF`](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-inox-a2-filetage-total-din-912-tchca2ef/#TCHC02/010A2EF) | Pinces |
| 4 | Écrou M2 : [`ECRHU02A2`](https://www.bricovis.fr/produit-ecrou-hu-inox-a2-din-934-ecrhua2/#ECRHU02A2) | Pinces |
| 4 | Vis à tête cylindrique M2x5 : [`TCHC02/005A2EF`](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-inox-a2-filetage-total-din-912-tchca2ef/#TCHC02/005A2EF) | Cartes |
| 2 | Câble avec une **fiche JST SH 4 broches**, au pas de 1,0 mm, 300 mm ou plus : cherchez « Qwiic » ou « STEMMA QT » | Des capteurs à la carte principale |
| 4 | Collier 2,5 × 150 mm : [`COLSER02.6/160NYLN`](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER02.6/160NYLN) (160 mm) | À la place de ceux que vous coupez |
| 6 | Collier 2,5 × 100 mm : [`COLSER02.5/98NYLNO`](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER02.5/98NYLNO) (98 mm) | Idem |
| 4 | Collier 3,6 × 300 mm : [`COLSER03.6/290NYLN`](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER03.6/290NYLN) (290 mm) | Idem |
| 10 cm | Ruban polyimide (« Kapton »), 10 mm de large | Câbles des capteurs |
| 1 | Colle cyanoacrylate épaisse, ou époxy : [`LOC454/5G`](https://www.bricovis.fr/produit-adhesif-multi-usage-loctite-454-5g-loc4545g/#LOC454/5G) | Écrous, puis drapeaux |
| un peu | Gaine thermorétractable de 1 mm | Câbles |

Avec la [carte de liaison](../saddle/link-board.fr.md) du kit Platine, en option, les capteurs ont des fiches, et quatre fils seulement se soudent sur la carte principale. Prenez alors les câbles de [sa liste](../saddle/buy.fr.md#option--carte-de-liaison).

**Ensuite :** [construire le kit](build.fr.md).
