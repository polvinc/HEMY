[Accueil](../../README.fr.md) · [Toutes les améliorations](../README.fr.md) · **Kit Silence** · *[In English](README.md)*

# Kit Silence : moins de bruit quand la monture bouge

> [!NOTE]
> <!-- same: state -->
> **Conçu, dessiné et vérifié en 3D. Personne n'en a encore construit :** attendez le premier prototype avant de commander des pièces. Une idée, une remarque ? [Écrivez-nous](https://github.com/polvinc/HEMY/issues).

<img src="../pictures/kit-quiet.png" width="320" align="right" alt="HEMY v2.0 vue par transparence. En vert : le moteur AD et deux feuilles amortissantes à l'intérieur du boîtier">

Pendant un pointage (déplacement rapide vers une cible), une HEMY v2.0 siffle et ronronne. Un réglage gratuit agit sur les deux : commencez par là. Deux idées vont plus loin : **amortir les plaques**, ou monter **un moteur plus souple** en AD (RA en anglais, le nom gravé et imprimé), l'axe qui suit le ciel.

| | Gain attendu (calculé) | Prix | Travail |
|---|---|---|---|
| [1. Réglage](#1-le-réglage-gratuit) | Plus de sifflement, ronronnement plus grave et plus faible | gratuit | Facile |
| [2. Amortissement](#2-amortir-les-plaques) | Une plaque qui résonne se calme | environ 5 EUR, hors port | Facile à moyen |
| [3. Moteur plus souple](#3-un-moteur-plus-souple) | Plus de couple en réserve | environ 10 EUR, hors port | Moyen à difficile, 2 à 4 h |

**Le prix du silence :** 1,25°/s au lieu de 1,33 : un pointage de 90° dure 74 s, pas 69. Suivi et [charge](../README.fr.md) restent les mêmes.

<br clear="right">

## 1. Le réglage, gratuit

> [!CAUTION]
> **Jamais `2` avec le moteur v2.0 en AD, jamais `3` :** 1,68 A ferait surchauffer un moteur v2.0, prévu pour 0,9 A.

1. Dans [`Config.h`](../../firmware/OnStepX/Config.h), mettez `HEMY_KIT_QUIET` à `1` (`2` avec le moteur plus souple).
2. Retirez le télescope et [flashez](../../firmware/README.fr.md).
3. Dans le moniteur série, `:GX92#` doit répondre environ `32.143`, ou `31.825` avec des réducteurs 101:1, et `:GXA0#`, `0`. Si `1`, envoyez `:SXAC,1#`, puis `:ERESET#`.
4. Faites l'[essai de décrochage](#essai-de-décrochage).

*Pourquoi : les pilotes des moteurs restent en mode silencieux (StealthChop), avec des pas plus fins. Couple : 44 N·m, pour 25 N·m à la charge limite (calculé).*

### Essai de décrochage

Un moteur qui décroche perd sa position sans prévenir, **et le frein AD reste ouvert**.

1. Fixez sur la platine 1,3 fois la masse de votre télescope, à la même distance de l'axe AD. Trajet dégagé, appui solide dessous : le frein peut glisser.
2. Fixez-y un laser, plus bas que les yeux. Marquez son point au mur, à 10 m.
3. Moteurs froids : 10 pointages de 60° dans chaque sens, par l'horizontale. Le point doit revenir exactement : un cycle moteur perdu le déplace de 1,8 mm. De même en DEC.

Si un axe décroche, tenez la charge, envoyez `:Q#`, puis **coupez le courant** pour bloquer le frein. Revenez à `0`.

## 2. Amortir les plaques

Pendant un pointage, pressez un peu de pâte à modeler sur une plaque à la fois. Si l'une résonne nettement, collez à l'intérieur du butyle aluminisé, 2 mm au plus. **À acheter :** 20 × 20 cm de butyle autocollant avec feuille d'aluminium, 2 mm d'épaisseur en tout, et du ruban polyimide. Cherchez : butyl aluminium 2 mm ([exemple britannique](https://www.carinsulation.co.uk/products/sound-deadening-black-butyl-2mm-peacemat-for-car-or-camper-van-10-sheets)).

| Intérieur de | Morceau | Au-dessus de la face extérieure du châssis A | Côté |
|---|---|---|---|
| Plaque latérale B, d'abord | 68 × 50 mm | 20 à 70 mm | 2 à 70 mm de la plaque inférieure |
| Plaque inférieure | 44 × 64 mm | 20 à 84 mm | 3 à 47 mm de la plaque latérale B |
| Plaque latérale A | 40 × 34 mm | 20 à 54 mm | 3 à 43 mm du châssis B |

**Avec le kit Alimentation ou le kit Platine :** rien sur la plaque inférieure. **Avec le kit Alimentation :** 56 × 50 mm sur la plaque latérale B, à 14 mm de la plaque inférieure. **Avec le kit Home en plus :** 56 × 20 mm, hauteur 20 à 40 mm.

> [!CAUTION]
> **Laissez 35 mm nus près de la plaque supérieure :** les cartes touchent presque les plaques, et l'aluminium est conducteur. Couvrez ses bords de ruban.

Télescope retiré, alimentation débranchée, une plaque à la fois. Pas de caoutchouc sous les moteurs : il assouplit la monture.

## 3. Un moteur plus souple

Le [17HM15-1684S](https://www.omc-stepperonline.com/nema-17-bipolar-0-9deg-32ncm-45-32-oz-in-1-68a-42x42x39mm-4-wires-17hm15-1684s) (9,79 EUR hors port) a la taille et le pas de 0,9° du moteur v2.0, mais demande bien moins de tension. Ajoutez quatre embouts de câblage et des colliers. AD seulement, pour l'instant.

**Montez-le avant les kits Alimentation et Platine :** ensuite, leurs fils gênent.

**Outils :** ceux de [tous les kits](../rules.fr.md#tools-for-any-work-inside-the-mount), une lime fine, une pince à sertir les embouts.

**Mesurez le corps du nouveau moteur :** 39 mm, et jamais plus de 0,5 mm de plus que l'ancien. La carte principale est à environ 1 mm derrière (calculé).

1. Télescope retiré, alimentation débranchée, monture couchée côté platine.
2. Retirez la plaque inférieure et la plaque latérale A. Coupez le collier des câbles moteurs. Retirez la petite M3 en haut de la plaque latérale B et les deux M4x6 de la plaque supérieure, **pas ses deux M3x5**. À deux, ouvrez-la comme une porte, charnière côté platine, **de 6 cm au plus**.
3. Prenez des photos, repérez le + de `IN1`. Débranchez `IN1`, l'adaptateur USB, le frein (`P3`), les moteurs. Posez la plaque à côté.
4. Retirez l'écrou de la M3x35 du support moteur, tirez cette vis de 10 mm. Retirez les deux M3x16. **Elles ferment aussi le réducteur :** laissez ses autres vis serrées, remontez ces deux-là le jour même.
5. Allongez à la lime le méplat du nouvel arbre : jusqu'à **4,5 mm du moteur, 0,5 mm de profondeur**. Arbre vers le bas, roulement protégé.
6. Suivez l'[étape 4 du guide v2.0](../../hemy-v2.0/assembly.fr.md#etape-4), sans les points 9 et 10 : le frein reste en place.
7. Coupez les fils à l'ancienne longueur, sertissez les embouts. Deux fils avec 1,7 Ω entre eux forment une bobine : contacts 1 et 2 du bornier AD. L'autre bobine : 3 et 4.
8. Rebranchez le reste d'après vos photos. **Contrôlez d'abord le + de `IN1` :** inversé, il peut détruire la carte. Aucun câble ne doit atteindre une courroie. Refermez aux [bons couples](../../hemy-v2.0/assembly.fr.md#vis-du-chassis).
9. Mettez `2` et flashez. Lancez le suivi : vous devez entendre le frein se libérer. Si AD tourne à l'envers, changez `AXIS1_REVERSE`.
10. Cette courroie porte aussi le frein : sans télescope, courant coupé, l'axe AD doit résister fermement à la main. Faites ensuite l'[essai de décrochage](#essai-de-décrochage).

## Revenir en arrière

Mettez `0`, flashez, envoyez `:SX93,3#` : `:GX97#` doit répondre `1.3#`. Moteur changé ? Remettez d'abord l'ancien. Les feuilles de butyle peuvent rester ; pour les enlever, décollez-les et nettoyez la plaque.
