[Accueil](../../README.fr.md) · [Toutes les améliorations](../README.fr.md) · [Kit Alimentation](README.fr.md) · [Acheter](buy.fr.md) · [Construire](build.fr.md) · **Utiliser** · *[In English](use.md)*

# Utiliser le kit Alimentation

<a name="every-night"></a>

## Chaque nuit

1. AD (RA en anglais, le nom gravé et imprimé) en position de départ : le trait de la bride fait face à celui du châssis, **sans un tour complet entre les deux**. AD tourné à la main ? Revenez par le même chemin, sinon les fils se vrillent.
2. Regardez le collier du câble d'alimentation, puis branchez-le : **11 à 15 V seulement**.
3. Tenez le télescope à l'allumage : le frein AD s'ouvre pendant 1,5 s, et DEC n'a pas de frein.

Après la première nuit, puis une fois par an : [contrôlez les câbles](../rules.fr.md#check-the-cables-before-you-close).

<a name="change-a-fuse"></a>

## Changer un fusible

| Ce qui ne marche plus | Fusible | Valeur |
|---|---|---|
| tout | F0, sur le câble d'alimentation, et F3, sous le capot bleu | **15 A, jamais plus** |
| la platine | F1, à l'intérieur | 3 A avec la platine v2.0, 10 A avec la nouvelle |
| la monture | F2, à l'intérieur | 5 A |

**Tenez le télescope et débranchez d'abord l'alimentation.** Le nouveau saute aussi ? Cherchez le court-circuit.

- **F3 :** poussez la lèvre du capot bleu. Tirez le fusible avec une pince de 10 mm de large au plus. Refermez le capot jusqu'au clic.
- **F1 et F2 :** télescope retiré, monture couchée **plaque inférieure en haut**. Retirez cette plaque : elle seule tient le berceau. Laissez refroidir la carte. Écartez les fils jaunes, puis tirez le fusible vers la bride. Avant de refermer, une bande de papier doit glisser entre fils et plaque.

<a name="take-the-cradle-out"></a>

## Sortir le berceau

1. Plaque inférieure retirée, faites les étapes 25 à 27 de [Construire](build.fr.md#prepare-the-wires-inside-the-mount). Débranchez `IN1`.
2. Coupez le collier D et celui des fils du frein.
3. Tirez le berceau de **10 mm, pas plus**, et coupez les colliers B et C. Laissez le A.
4. Tirez-le de **35 mm au plus**. Débranchez `INPUT` et `SADDLE`. Dégagez les fils du frein.

Pour le remettre : colliers neufs, [étapes 29 à 43](build.fr.md#tie-the-wires-and-push-the-cradle-in), puis les [essais](build.fr.md#before-the-telescope). Vous devez entendre le frein AD se libérer.

<a name="go-back-to-v20"></a>

## Revenir à la v2.0

**Kit Home monté ?** Mettez `HEMY_KIT_HOMING` sur `OFF`. Retirez le support du capteur AD, coupez la goutte de colle, puis retirez le drapeau AD du tube. La mise à l'origine ne marche pas sans le kit Alimentation.

1. Sortez le berceau, puis la bride. Remontez l'ancienne : [étape 17 du guide v2.0](../../hemy-v2.0/assembly.fr.md#etape-17).
2. Faites un câble entre `IN1` et la platine, avec un fusible de **3 A** près de la fiche : fils 32 à 34 de la [page câblage](../wiring/README.md#all-the-wires). Nouvelle platine : ses fils sont alors trop courts, 85 mm au lieu de 110.
3. Reprenez l'ancien câble d'alimentation : **F0 redevient un 5 A.** Rien n'arrête une alimentation inversée : contrôlez la polarité.
4. Mettez `HEMY_KIT_POWER` sur `OFF` et [flashez](../../firmware/README.fr.md).
