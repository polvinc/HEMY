[Accueil](../../README.fr.md) · [Toutes les améliorations](../README.fr.md) · [Kit Platine](README.fr.md) · [Acheter](buy.fr.md) · [Construire](build.fr.md) · [Utiliser](use.fr.md) · **Carte de liaison** · *[In English](link-board.md)*

# Carte de liaison : les deux prises USB restent utilisables

En option, elle remplace l'adaptateur USB PCB09. Le câble USB de la platine et les deux capteurs du [kit Home](../homing/README.fr.md) reçoivent une fiche. [Achetez la carte](buy.fr.md#option--carte-de-liaison), et faites ses [essais à l'établi](boards/linkboard/README.md#bench-tests) (en anglais) avant de la monter. Les longueurs sont de premières valeurs.

<img src="pictures/link-board-mounted.png" width="720" alt="La carte de liaison branchée sous la carte principale, vue de dessous, avec ses prises J2 à J5, près de la grande poulie DEC">

*1 : bornier du moteur AD (RA en anglais, le nom gravé et imprimé). 2 : bornier du moteur DEC. 3 : grande poulie DEC.*

Avant de commander, mesurez la hauteur du pilote du moteur DEC au-dessus de la carte principale : 11 mm attendus. Plus haut : écrivez-nous. Pas de grand radiateur sur les pilotes.

## Ce qui change au montage

- **`JP1` de la carte USB : fermez-le** avec une goutte de soudure. Avec PCB09, il reste ouvert : sinon, les 5 V de deux ordinateurs se rejoignent.
- **Câble USB, à la place de l'étape 11.** Coupez-le à 97 mm du tube, 15 derniers mm sans gaine. Raccordez les fils sertis, arrière de la fiche à 110 mm du tube. Marquez la gaine à 34 mm de l'arrière de la fiche. À l'étape 32, laissez 32 à 36 mm entre le collier du haut et l'arrière de la fiche.

| Contact de J2 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Câble USB | +5 V, rouge | D−, blanc | D+, vert | masse, noir | blindage |

- **Quatre fils sur `H1` de la carte principale,** 60 à 70 mm, pour J5. Soudez-les, carte sur la table, même sans le kit Home.

| Contact de J5 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Couleur habituelle | noir | rouge | bleu | jaune |
| Broche de `H1` | 1, pastille carrée | 7 | 3 | 4 |

- **Multimètre :** chaque contact bipe avec son seul fil. **Jamais 4 avec 5,** ni broche 1 avec 7 de `H1`, ni J2 avec le + de la XT60.
- **Aux étapes 25 à 28,** emballez et contrôlez la fiche de J2 : elle remplace l'adaptateur.
- **Avant l'étape 30,** plaque supérieure à côté de la monture : serrez les fils du moteur DEC, écartez les câbles d'antenne, collez du ruban polyimide sur le `F1` de la carte de liaison : en cas de défaut, il chauffe fort.
- **À l'étape 30 :** les fils de `H1` sur J5, la carte sur `U13` avec sa M3x6, le capteur AD sur J3, le capteur DEC sur J4. Pliez les fils des capteurs vers le haut : la poulie DEC tourne 2,6 mm dessous. Branchez J2 une fois la plaque fermée.

## Deux ordinateurs

Celui de la carte principale gagne toujours. Quand vous le débranchez, la platine reprend la main.

> [!WARNING]
> **Avant de brancher un ordinateur sur la carte principale, débranchez le câble USB de la platine.** Attendez que cet ordinateur voie la monture, puis rebranchez la platine. Si les deux la perdent, débranchez tout et commencez par la carte principale.

- Laissez `HEMY_USB_FULL_SPEED` sur `OFF`.
- Un hub doit avoir sa propre alimentation.
- À la fin, débranchez côté monture, pas côté ordinateur.

## Limites

- Portable sur batterie, branché sur la platine : alimentation de la monture à **14 V au plus**.
- **La platine perd l'USB et le 12 V en même temps : coupez l'alimentation.** Son fil noir est peut-être cassé.
- Retour à PCB09 : ouvrez `JP1`, retirez les quatre fils de `H1`.
