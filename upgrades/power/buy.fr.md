[Accueil](../../README.fr.md) · [Toutes les améliorations](../README.fr.md) · [Kit Alimentation](README.fr.md) · **Acheter** · [Construire](build.fr.md) · [Utiliser](use.fr.md) · *[In English](buy.md)*

# Acheter le kit Alimentation

**Dans cet ordre :** d'abord les connecteurs et vos propres mesures, puis les cartes et la petite fourniture, puis l'impression, et le métal en dernier.

| | Vous recevez | À envoyer |
|---|---|---|
| [1. Usinage](#1-usinage) | 1 pièce en aluminium | [zip](downloads/HEMY-Power-kit_NOT-TESTED_1-machining.zip?raw=true) |
| [2. Impression](#2-impression) | 8 modèles, 10 pièces, et un berceau à choisir | [STEP](downloads/HEMY-Power-kit_NOT-TESTED_2-printing_STEP.zip?raw=true) pour le nylon, [STL](downloads/HEMY-Power-kit_NOT-TESTED_2-printing_STL.zip?raw=true) pour l'ASA et le PETG |
| [3. Cartes](#3-cartes) | 2 circuits nus et leurs composants | [zip](downloads/HEMY-Power-kit_NOT-TESTED_3-boards.zip?raw=true) |
| [4. Petite fourniture](#4-petite-fourniture) | connecteurs, fusibles, fil, visserie, colliers | trois ou quatre magasins |

Les plans et les textes à coller sur le site des ateliers sont en anglais.

## 0. Mesurez d'abord votre monture

Télescope retiré, alimentation débranchée : voyez les [règles](../rules.fr.md). Si une mesure n'est pas bonne, ne commandez pas : [écrivez-nous](https://github.com/polvinc/HEMY/issues).

| Où | Mesure | Bon |
|---|---|---|
| Plaque inférieure retirée | du bord des plaques latérales au dos du moteur DEC, têtes de vis comprises, **moins l'épaisseur de la plaque inférieure** (2 mm) | 11,6 mm ou plus : berceau **PW-07**. De 10,9 à 11,6 mm : berceau **PW-08**. Moins : ne commandez pas |
| | entretoises en laiton du frein, sur plats | 5 mm |
| | `IN1` sur la carte principale | notez si c'est une prise femelle ou des broches |
| Axe AD (RA en anglais, le nom gravé et imprimé), ancienne bride retirée : [étapes 18 et 19](build.fr.md#fit-the-flange) | couronne de sortie | 16 taraudages libres et 4 vis noyées |
| | bossage rond en son centre | 45,0 mm |
| | arbre creux, intérieur | 19 mm |
| | arbre creux, dépassement de la couronne | 8,5 mm, jamais plus de 8,7 |
| Connecteur XT60E1-M | ses deux oreilles | 3,8 à 4,2 mm d'épaisseur, 29 mm au plus d'un bout à l'autre |
| | son col avant | 15,8 mm de large, 8,4 mm de haut au plus |
| Connecteurs non montés | MR30 dans XT30, XT30 dans MR30, dans les deux sens | ne doit **pas** entrer |

Les quatre vis noyées tiennent le réducteur fermé : ne les enlevez jamais. Pour vous servir de la monture en attendant, remontez l'ancienne bride avec l'[étape 17 du guide v2.0](../../hemy-v2.0/assembly.fr.md#etape-17).

## 1. Usinage

Prix lu chez JLCCNC le 28 décembre 2026 : 49,82 EUR hors taxes. La pièce a un peu changé depuis : comptez à peu près le même prix.

| Ref | Qté | | Pièce | Matière | Taille, mm | Fichiers |
|---|---|---|---|---|---|---|
| PW-01 | 1 | <img src="pictures/parts/PW-01.png" width="110" alt="PW-01"> | Bride de base | 6061-T6, anodisé | 78,8 x 86 x 22 | [STEP](step/PW-01%20Base%20flange.step?raw=true), [plan](drawings/PW-01%20Base%20flange.pdf) |

- **Envoyez ensemble le fichier STEP et le plan.** Seul le plan donne les filetages et les tolérances.
- Chez JLCCNC : `Aluminum 6061`, *Threads* sur *Yes* avec le plan, microbillage (*bead blasting*), puis anodisation naturelle ou noire. Les marges sont calculées pour le 6061-T6.
- [Texte à coller](buy.md#1-machining) dans la case des remarques.

## 2. Impression

8 modèles, 10 pièces, et **un berceau, PW-07 ou PW-08,** selon votre mesure. Le SLS : un laser fond de la poudre de nylon, chez un service d'impression.

| Ref | Qté | | Pièce | Matière | Taille, mm | Impression | Fichiers |
|---|---|---|---|---|---|---|---|
| PW-02 | **2** | <img src="pictures/parts/PW-02.png" width="110" alt="PW-02"> | Tube passe-câble | PA12 en SLS | 44,4 x 44,4 x 66,5 | Un de rechange. **Jamais en filament** | [STL](stl/PW-02%20Cable%20tube.stl?raw=true), [STEP](step/PW-02%20Cable%20tube.step?raw=true) |
| PW-03 | 1 | <img src="pictures/parts/PW-03.png" width="110" alt="PW-03"> | Couvercle de la prise | PA12 en SLS, ou ASA | 25,8 x 33,9 x 16,5 | En ASA : sans supports | [STL](stl/PW-03%20Connector%20cover.stl?raw=true), [STEP](step/PW-03%20Connector%20cover.step?raw=true) |
| PW-04 | 1 | <img src="pictures/parts/PW-04.png" width="110" alt="PW-04"> | Boîtier du fusible d'entrée | PA12 en SLS, sinon ASA | 22,5 x 49,3 x 18,1 | En ASA : supports sous la face avant et sous le bec | [STL](stl/PW-04%20Inlet%20fuse%20box.stl?raw=true), [STEP](step/PW-04%20Inlet%20fuse%20box.step?raw=true) |
| PW-05 | 1 | <img src="pictures/parts/PW-05.png" width="110" alt="PW-05"> | Toit du boîtier | comme le boîtier | 22,4 x 36,9 x 12,7 | En ASA : supports sous sa languette | [STL](stl/PW-05%20Inlet%20fuse%20box%20roof.stl?raw=true), [STEP](step/PW-05%20Inlet%20fuse%20box%20roof.step?raw=true) |
| PW-06 | **2** | <img src="pictures/parts/PW-06.png" width="110" alt="PW-06"> | Capot du boîtier | comme le boîtier | 22,3 x 18,1 x 12,2 | Un de rechange. En bleu si possible. En ASA : supports sous la charnière et sous la lèvre | [STL](stl/PW-06%20Inlet%20fuse%20box%20cap.stl?raw=true), [STEP](step/PW-06%20Inlet%20fuse%20box%20cap.step?raw=true) |
| PW-09 | 1 | <img src="pictures/parts/PW-09.png" width="110" alt="PW-09"> | Écran des fils | ASA plein | 8,0 x 31,0 x 15,7 | Sans supports | [STL](stl/PW-09%20Wire%20guard.stl?raw=true), [STEP](step/PW-09%20Wire%20guard.step?raw=true) |
| PW-10 | 1 | <img src="pictures/parts/PW-10.png" width="110" alt="PW-10"> | Cale haute 10 mm | PETG ou ASA | 38,7 x 6,9 x 28,0 | Un outil. 3 parois, 40 % | [STL](stl/PW-10%20Upper%20spacer%2010%20mm.stl?raw=true), [STEP](step/PW-10%20Upper%20spacer%2010%20mm.step?raw=true) |
| PW-11 | 1 | <img src="pictures/parts/PW-11.png" width="110" alt="PW-11"> | Cale basse 10 mm | PETG ou ASA | 17,0 x 42,0 x 7,4 | Un outil. 3 parois, 40 % | [STL](stl/PW-11%20Lower%20spacer%2010%20mm.stl?raw=true), [STEP](step/PW-11%20Lower%20spacer%2010%20mm.step?raw=true) |

**L'un de ces deux berceaux, absents des zips :**

| Ref | Qté | | Pièce | Matière | Taille, mm | Impression | Fichiers |
|---|---|---|---|---|---|---|---|
| PW-07 | 1 | <img src="pictures/parts/PW-07.png" width="110" alt="PW-07"> | Berceau de la carte à fusibles, 12 mm | ASA plein | 45,2 x 11,9 x 80,1 | Bordure (*brim*) de 5 mm. Supports partout | [STL](stl/PW-07%20Fuse%20board%20cradle%2012%20mm.stl?raw=true), [STEP](step/PW-07%20Fuse%20board%20cradle%2012%20mm.step?raw=true) |
| PW-08 | 1 | <img src="pictures/parts/PW-08.png" width="110" alt="PW-08"> | Berceau de la carte à fusibles, 11 mm | ASA plein | 45,2 x 11,8 x 80,1 | Pareil, mais **aucun support dans les poches derrière la carte** | [STL](stl/PW-08%20Fuse%20board%20cradle%2011%20mm.stl?raw=true), [STEP](step/PW-08%20Fuse%20board%20cradle%2011%20mm.step?raw=true) |

- **Jamais de PETG près des fusibles :** il ramollit vers 75 °C. En ASA, imprimez plein. Les fichiers STL sont déjà posés dans le bon sens.
- Chez JLC3DP : PW-02 à PW-06 en nylon SLS (demandez lequel est du PA12), le berceau en ASA, remplissage 100 %. PW-09 à PW-11 sont trop petits pour son ASA : imprimez-les vous-même et retirez leurs lignes du [texte à coller](buy.md#2-printing).

## 3. Cartes

Chez n'importe quel fabricant de circuits. **Demandez du cuivre de 2 oz, par écrit :** le 1 oz habituel chaufferait trop. Vous soudez les composants vous-même. Imprimez d'abord les cartes à l'échelle 1 et posez les vraies pièces sur le papier. [Texte à coller](buy.md#3-boards).

| Ref | Qté | | Carte | Réglages | Taille, mm | Fichiers |
|---|---|---|---|---|---|---|
| PW-fuse | 1 | <img src="boards/fuse/render-top.png" width="110" alt="Carte à fusibles"> | Carte à fusibles, circuit nu | 2 couches - 1,6 mm - 2 oz | 42 x 39 | [gerber](boards/fuse/fuse-gerbers.zip?raw=true), [composants](boards/fuse/parts.csv) |
| PW-inlet | 1 | <img src="boards/inlet-fuse/render-top.png" width="110" alt="Carte du fusible d'entrée"> | Carte du fusible d'entrée, circuit nu | 2 couches - 1,6 mm - 2 oz | 16 x 13,5 | [gerber](boards/inlet-fuse/inlet-gerbers.zip?raw=true), [composants](boards/inlet-fuse/parts.csv) |

| Acheter | Composant à souder | Choisir | Magasin |
|---|---|---|---|
| 2 | Porte-fusibles de F1 et F2 | **Keystone 3549-2** | [LCSC C3206081](https://www.lcsc.com/product-detail/C3206081.html) |
| 1 | Porte-fusible de F3 | **Keystone 3568-15**, ou 3568 | [LCSC C3205432](https://www.lcsc.com/product-detail/C3205432.html) |
| 1 | Diode D1 contre les pointes de tension | **SMBJ18A**, pas SMBJ18CA | [LCSC C168805](https://www.lcsc.com/product-detail/C168805.html) |
| 1 | Module « diode idéale » : il bloque une alimentation inversée | **Pololu 5388** | [Pololu](https://www.pololu.com/product/5388) |

Et quatre bouts de fil de cuivre nu rigide, 1,6 à 1,8 mm de diamètre, 5 mm de long, pour le module Pololu.

**En option :** la [carte-fiche IN1](in1-plug.fr.md), une fiche pour la carte principale qui n'entre pas à l'envers.

| Ref | Qté | | Carte | Réglages | Taille, mm | Fichiers |
|---|---|---|---|---|---|---|
| PW-IN1 | 1 | <img src="boards/in1-plug/in1plug-front.png" width="110" alt="Carte-fiche IN1"> | Carte-fiche IN1, circuit nu | 2 couches - 1,6 mm - 1 oz | 14,6 x 15,2 | [gerber](boards/in1-plug/in1plug-gerbers.zip?raw=true), [composants](boards/in1-plug/in1plug-bom.csv) |

## 4. Petite fourniture

### Connecteurs, fil, fusibles

Un magasin de modélisme a les connecteurs et le fil silicone, un magasin de pièces automobiles a les fusibles. Du fil en cuivre, jamais en aluminium cuivré.

| Acheter | Quoi | Pour |
|---|---|---|
| 1 | Amass **XT60E1-M**, mâle, à deux oreilles plates | prise de la bride |
| 1 | Amass **XT60H-F**, femelle | câble d'alimentation |
| **1 paire, pas plus** | Amass **XT30U**, mâle et femelle | platine. Une paire en trop pourrait finir sur `INPUT` |
| 2 paires | Amass **MR30-FB** et **MR30-M**, 3 contacts | `INPUT`. Une paire de rechange |
| 1 | Fiche à 2 broches, 2,54 mm : mâle si `IN1` est une prise femelle | `IN1`. Pas avec la carte-fiche IN1 |
| 1,5 m de chaque | Fil silicone **14 AWG**, rouge et noir | câble d'alimentation |
| 1 m de chaque | Fil silicone **16 AWG**, rouge et noir, 200 °C | dans la monture |
| 0,3 m de chaque | Fil silicone **18 AWG**, rouge et noir, 200 °C | vers `IN1`. Pas avec la carte-fiche IN1 |
| 4 | Fusible MINI **15 A** ([LCSC](https://www.lcsc.com/product-detail/C178941.html)) | câble d'alimentation et prise, 2 de rechange |
| 2 | Fusible MINI **5 A** ([LCSC](https://www.lcsc.com/product-detail/C151093.html)) | monture, 1 de rechange |
| 2 | Fusible MINI **3 A** ([LCSC](https://www.lcsc.com/product-detail/C151092.html)), ou **10 A** ([LCSC](https://www.lcsc.com/product-detail/C151094.html)) **seulement avec le kit Platine** | platine, 1 de rechange |
| 1 | Porte-fusible MINI à fils, 14 AWG | câble d'alimentation |
| 1 de chaque | Condensateurs 100 µF 35 V (8 mm de diamètre, 12 mm de long au plus) et 10 µF 50 V céramique | sur la fiche `IN1`. Pas avec la carte-fiche IN1 |
| 1 de chaque | Fiche pour votre batterie. Bouchon pour jack de 5,5 mm | câble d'alimentation. Jack de la carte principale |

Liens ouverts le 25 décembre 2026, stock non vérifié.

### Visserie

Têtes bombées sans collerette (ISO 7380-1).

| Acheter | Quoi | Pour |
|---|---|---|
| 12 | Vis M3x30 à tête cylindrique, **classe 12.9** | bride. Les vôtres conviennent si chaque tête porte la marque 12.9 |
| 4 | Vis M5x12 à tête bombée, **classe 8.8 ou plus** | plaque Vixen |
| 6 et 2 | Vis fraisées M3x6 et M3x8 | tube passe-câble, couvercle de la prise |
| 1 et 1 | Vis M3x20 à tête bombée, vis M2x12 à tête cylindrique | boîtier du fusible, charnière de son capot |
| 2 et 3 | Vis M3x4 à tête bombée, écrou M3 **carré** mince (DIN 562) | carte à fusibles |
| 2 et 2 | Vis M3x8 à tête bombée, écrou M3 mince | écran des fils |
| 1 et 1 | Vis M3x6 à tête bombée, bride isolée pour câble de 5 mm | fil vers `IN1` |
| 2 | Rondelle M3, 0,5 mm d'épaisseur, 7 mm de diamètre au plus | seulement avec le berceau PW-08 |

### Colliers, gaines, ruban

| Acheter | Quoi |
|---|---|
| 8 et 4 | Colliers 2,5 × 100 mm et 2,5 × 150 mm, rechanges compris |
| 1 | Collier de 4 mm de large au plus, pour le câble d'alimentation |
| 1 | Embase adhésive pour collier, 12 × 12 mm, seulement si le câble de l'antenne Wi-Fi est libre |
| 2 | Colliers 3,6 × 300 mm, seulement si la nouvelle platine est déjà sur la monture |
| 1, ou 2 avec le berceau PW-08 | Feuille isolante 0,25 mm, polycarbonate ou polyester, 45 × 40,5 mm ([PW-12](step/PW-12%20Insulating%20sheet.step?raw=true)) |
| 0,1 m, ou 0,2 m avec la platine v2.0 | Gaine tressée, 6 mm |
| 15 mm | Gaine souple, 3 à 3,5 mm intérieur, pour les fils du frein |
| 2 pastilles | Mousse adhésive 1 mm, seulement avec le berceau PW-07 |
| un peu | Ruban de 3 mm de large, blanc et jaune. Ruban polyimide. Double face mince. Gaine thermorétractable. Frein-filet moyen. Ficelle |

### Outils

Ceux de [tous les kits](../rules.fr.md#tools-for-any-work-inside-the-mount), plus : clé dynamométrique pour 4 N·m, petite pince à fusibles (10 mm de large au plus), petit tournevis plat (manche de 20 mm au plus), cartons de 0,5 et 1 mm, thermomètre pour petites pièces. Pour le dernier essai, une alimentation 12 V de 11 A et 90 W de lampes 12 V, ou 6 A et 30 W avec la platine v2.0.

**Ensuite :** [construire le kit](build.fr.md).
