[Accueil](../../README.fr.md) · [Toutes les améliorations](../README.fr.md) · [Kit Platine](README.fr.md) · [Acheter](buy.fr.md) · [Construire](build.fr.md) · **Utiliser** · *[In English](use.md)*

# Utiliser le kit Platine

## Chaque nuit

- **Avant d'allumer :** rainure parallèle à l'axe AD (RA en anglais, le nom gravé et imprimé), tiroir du côté que vous avez noté. S'il est de l'autre côté, ramenez DEC d'un demi-tour, par le même chemin.
- **Tenez le télescope en allumant :** le frein AD s'ouvre pendant environ 1,5 s, et DEC n'a pas de frein.
- **Alimentation : de 11 à 15 V seulement.** Les prises sont sous tension même monture éteinte.
- **Attachez vos câbles au télescope,** avec un peu de mou. Ne tirez jamais dessus.
- **Avec le kit Alimentation,** seul le fusible de 10 A protège la XT60 : le câble que vous y branchez doit être en 16 AWG ou plus gros, ou avoir son propre fusible. Les câbles fins vont sur les jacks.

| Prise | Pour | Limite | Polarité |
|---|---|---|---|
| XT60 | boîtier d'alimentation, résistances chauffantes | 5 A pour toutes les prises ensemble, 7,5 A après l'[essai d'une heure](build.fr.md#4-avant-le-télescope). Environ 2,4 A sans le kit Alimentation | + au bout carré, à gauche vu de l'extérieur |
| Jacks 5,5 × 2,1 mm | caméra, petits appareils | 4 A chacune. Fiche de 5,5 × 2,1, jamais 2,5, corps de moins de 11,5 mm | + au centre |

**Après la première nuit, puis une fois par an :** [contrôlez les câbles](../rules.fr.md#check-the-cables-before-you-close). Une fois par an, ouvrez la monture et refaites l'essai à 3 A de l'[étape 27](build.fr.md#poser-les-câbles).

## Sortir le tiroir

Pour regarder la carte USB : télescope retiré, alimentation débranchée, retirez le couvercle (deux M3x25).

Pour une réparation, le tiroir sort de 25 mm, une fois ses fils libérés :

1. Faites les étapes 13 et 14 de [Construire](build.fr.md#ouvrir-la-monture). **Coupez les deux colliers longs du câble USB,** puis faites les étapes 15 à 17. Coupez les colliers des fils 12 V, séparez la XT30.
2. Retirez le couvercle. Tirez le tiroir, et poussez les fils vers le haut dans le tube, depuis l'intérieur de la monture.
3. Ensuite, repoussez le tiroir, faites les [contrôles au multimètre](build.fr.md#2-contrôles-au-multimètre), remettez le couvercle et reprenez les étapes 25 à 36 avec des colliers neufs.

## Revenir à la v2.0

Gardez l'ancienne platine, ses câbles et sa fiche.

1. Libérez les fils comme ci-dessus, puis retirez la nouvelle platine.
2. Vous aviez repris l'adaptateur USB ? Ressoudez-le à l'ancien câble, d'après les **noms**. Remontez l'ancienne platine avec [9 vis de classe 12.9](../../hemy-v2.0/assembly.fr.md#etape-12), 1,8 N·m. Gaine tressée sur ses fils 12 V, dans tout l'arbre : ils y frottent.
3. **Fusible de la platine : 3 A, jamais 10 A.** Les pistes fines de l'ancienne carte chaufferaient trop avant qu'il fonde.
4. Contrôlez [ses câbles](../../hemy-v2.0/wiring.md#saddle-harness) au multimètre (en anglais), fermez la monture, rééquilibrez DEC. Au premier démarrage, vous devez entendre le frein AD se libérer.
