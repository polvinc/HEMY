# Que contrôler sur une HEMY v2.0 déjà construite

*[HEMY v2.0](README.fr.md) · [In English](older-mounts.md) · [Guide d'assemblage](assembly.fr.md) · En anglais : [première nuit](first-night.md), [ce que personne n'a encore mesuré](open-points.md)*

Le guide et quelques pièces ont changé depuis la publication de la HEMY v2.0 en avril 2025. **Retirez le télescope, débranchez l'alimentation, puis suivez les quatre tableaux dans l'ordre,** le plus urgent d'abord. Cet ordre est notre conseil. Les valeurs sont calculées ou lues sur le modèle 3D. Les étapes citées sont celles du [guide d'assemblage](assembly.fr.md).

## 1. Avant de remettre un télescope

| Contrôle | Comment le voir | Que faire |
|---|---|---|
| **Vis de la platine.** L'ancien guide n'en demandait que 2 | Comptez les M3x30 | Mettez toutes les vis que le réducteur accepte : **9** sur la platine actuelle, qui a 11 trous. Une platine à 6 trous vient d'un fichier plus ancien. Ne retirez jamais une vis noyée du réducteur : voir l'[étape 12](assembly.fr.md#etape-12) |
| **Classe des 21 M3x30,** 9 dans la platine et 12 dans la bride | **12.9** est marqué sur la tête ou sur la boîte | Remplacez les autres : classe 12.9, frein-filet, 1,8 N·m |
| **Vis de la plaque Vixen** | Une M5x10 ne prend que dans 5 mm d'aluminium | Quatre **M5x12**, classe 8.8, frein-filet, 4 N·m : voir l'[étape 17](assembly.fr.md#etape-17), points 6 et 7 |
| **Six vis du châssis B,** derrière la platine | [Mesurez-les](#contrôler-les-vis-du-châssis). Une M4x8 n'a que 2 mm de filet dans son cube | Remplacez chaque M4x8 par une **M4x10**, sans rondelle, 1,0 N·m. **Ne serrez jamais ici une M4x8 à 1,0 N·m :** son filet s'arracherait sans doute |
| **Six vis du châssis A,** dessous | M4x8, pas de rondelle, ou une tête qui ne porte pas à plat | **M4x10** avec une rondelle de **0,8 mm** sous chaque tête, 1,0 N·m |

## 2. Avant de rallumer

Les trois premiers contrôles demandent d'ouvrir le boîtier : voir la [partie 3](#3-la-prochaine-fois-que-le-boîtier-est-ouvert).

| Contrôle | Comment le voir | Que faire |
|---|---|---|
| **Pile** de la carte principale | Une CR1220, au dos de la carte | Mettez une **ML1220, rechargeable**. La carte charge la pile, et une CR1220 ne se recharge pas |
| **Adaptateur USB PCB09** (option), fait avec le fichier d'avril 2025 | Aucun bip entre sa pastille `GND` et la broche 3, la ronde, au bout | Il lui manque son plan de masse. Soudez un petit fil : voir les [défauts connus](wiring.md#known-issues-of-the-boards) |
| **PCB09 et le moteur DEC** | Environ 0,1 mm seulement entre les deux | Ruban polyimide sur le moteur. S'ils se touchent, voir l'[étape 16](assembly.fr.md#etape-16), point 1 |
| **Prise jack dans la bride, PCB08** (option) | Dans deux positions de la bride, la platine passe au-dessus de la prise | Le jack doit s'ouvrir vers la plaque inférieure : [étape 17](assembly.fr.md#etape-17), point 3 |

## 3. La prochaine fois que le boîtier est ouvert

Retirez la plaque latérale A, puis coupez le collier des câbles des moteurs, s'il y en a un. Ouvrez ensuite la plaque supérieure et posez-la à côté de la monture.

| Contrôle | Comment le voir | Que faire |
|---|---|---|
| **Courroie AD** et les deux vis M3x35 du frein | Moins de **0,8 mm** entre elles, sur un tour complet | Raccourcissez ces vis de 0,5 mm au plus : [étape 4](assembly.fr.md#etape-4), point 17 |
| **Axe du frein** de 45 mm, de l'ancien guide | Il dépasse d'environ 2 mm derrière le frein et pourrait toucher le moteur DEC | Raccourcissez-le pour qu'il s'arrête juste à l'intérieur du frein : **40 mm** |
| **Fils du frein** | Pas de gaine à la sortie du frein | Débranchez-les. Enfilez 15 mm de gaine, 3 à 3,5 mm intérieur, jusqu'au frein. Tenez l'autre bout avec un tour de ruban polyimide. **Pas d'air chaud dans la monture :** il peut abîmer les pièces imprimées, les rubans et les fils |
| **Câble du Wi-Fi** | Il est libre et peut tomber sur la courroie DEC | Collez une embase et attachez-le : [étapes 15.1 et 15.2](assembly.fr.md#etape-15). La carte principale peut rester en place |
| **Câbles des moteurs** | Un fil pend plus bas que les bornes du moteur, à côté de la poulie DEC | Attachez-les : étape 15.2, point 9, et étape 16, point 5 |
| **Vis des plaques** | M3x6 dans une plaque latérale, avec une tête qui ne porte pas à plat. M4x8 : son bout peut toucher les autres vis du cube | M3x5, ou une M3x6 raccourcie de 1 mm. **M4x6** à la place de M4x8 |
| **Mémoire U11,** sous le Teensy | Les broches 3 et 4 ne sont pas reliées | Reliez-les par une goutte de soudure ([où elles sont](wiring.md#fit-the-modules), point 1) : une mauvaise lecture au démarrage peut effacer les réglages. Voir les [défauts connus](wiring.md#known-issues-of-the-boards) |
| **Pilotes des moteurs** TMC5160, version 1.3 seulement | Lisez la version sur le module | Reliez sa broche 6 à `GND`. Jamais sur une v1.4 ou une v1.5 : voir [les modules](wiring.md#fit-the-modules) |

Deux choses peuvent rester : une M3x6 sur le Teensy qui ne bouge pas, et un frein tourné comme sur les photos de l'étape 3.

Après tout travail sur le frein ou sur la courroie AD, qui le porte : sans télescope, courant coupé, tournez la sortie AD à la main. Elle doit résister fermement.

## 4. Firmware

| Contrôle | Comment le voir | Que faire |
|---|---|---|
| **Firmware** d'avant décembre 2026 | La monture suit le ciel dès qu'elle est allumée | [Mettez à jour une monture qui marche](../firmware/README.fr.md#mettre-à-jour-une-monture-qui-marche-déjà) |
| **Vitesse de pointage** gardée en mémoire | `:GX97#` ne répond pas `1.3#` : une monture programmée avant janvier 2027 garde 2° par seconde | Envoyez `:SX93,3#`, puis encore `:GX97#` |
| **Sorties des moteurs,** échangées dans le firmware en novembre 2025 | Après la mise à jour, c'est le mauvais axe qui bouge | Moteur AD sur `MOT1`, moteur DEC sur `MOT2` : voir [Motors](wiring.md#motors) |
| **Rapport** des réducteurs | Les étoiles dérivent en AD d'environ 9 minutes d'arc par heure, sans guidage | Comptez les tours : [étape 5](assembly.fr.md#etape-5) |

## Contrôler les vis du châssis

1. Pas de télescope. Retirez une vis, mesurez-la et remettez-la avant de passer à la suivante. **Jamais deux vis du même cube en même temps.**
2. Une vis se bloque avant que sa tête touche ? Retirez-la et raccourcissez-la de 0,5 mm.
3. Serrez chacune au couple des [28 vis du châssis](assembly.fr.md#les-28-vis-du-châssis). Pour les atteindre toutes : [contrôler les 28 vis](assembly.fr.md#contrôler-les-28-vis).
