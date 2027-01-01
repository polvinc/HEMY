# Comment fonctionne HEMY

*[Accueil](../README.fr.md) · **Étape 1 sur 6** · Ensuite : [commander les pièces](order/README.md) (en anglais) · À imprimer : [PDF](how-it-works.pdf) (en anglais) · [In English](how-it-works.md)*

Surtout des images. À la fin, vous savez ce qui bouge, ce qui le fait bouger, et quel axe a un frein. Si les deux langues diffèrent, la page anglaise a raison.

## 1. Le ciel tourne, la monture tourne avec lui

<img src="pictures/how-it-works/v2-telescope.png" width="250" alt="Vue 3D de HEMY v2.0 sur son pied incliné, avec un télescope sur le côté">

Vu de la Terre, tout le ciel tourne autour d'un point fixe, le **pôle céleste**. Au nord, l'étoile Polaire est tout près. Chaque étoile fait un tour en un peu moins de 24 heures.

La monture a donc un axe qui vise le pôle et qui tourne à la vitesse du ciel. L'étoile reste alors presque immobile dans l'image. Pour les longues poses, une petite caméra corrige les derniers écarts.

La [base sous la monture](order/README.md#the-base-under-the-mount) donne l'inclinaison : autant de degrés que votre latitude. Elle ne fait pas partie de HEMY v2.0.

## 2. Trois blocs, deux axes

<img src="pictures/how-it-works/v2-blocks.png" width="250" alt="La même vue en trois couleurs : pied gris, boîtier orange, platine et télescope violets">

Chaque bloc porte le suivant.

| Bloc | Couleur | Son rôle |
|---|---|---|
| **Pied** | gris | Fixé sur la base. Il ne tourne jamais |
| **Boîtier** | orange | La caisse avec les moteurs et l'électronique. Il tourne sur le pied |
| **Platine** | violet | Elle serre la barre du télescope. Elle tourne sur le boîtier |

### L'axe AD suit l'étoile

<img src="pictures/how-it-works/v2-ra.png" width="640" alt="Trois positions de l'axe AD : le boîtier, la platine et le télescope tournent ensemble, le pied reste immobile">

- L'axe AD (ascension droite, *RA* en anglais) est celui qui vise le pôle. Dans cette image, tout ce qui est en orange tourne.
- Il tourne de 15° par heure pour suivre une étoile, et jusqu'à 1,33° par seconde (réglage du logiciel) pour aller vers une autre.
- Des câbles suivent le mouvement : il ne doit donc pas tourner sans fin. Le logiciel a des limites, essayées dans un simulateur seulement. Il n'y a pas de butée en métal.

### L'axe DEC choisit la cible

<img src="pictures/how-it-works/v2-dec.png" width="640" alt="Trois positions de l'axe DEC : seuls la platine et le télescope tournent, le boîtier reste immobile">

- L'axe DEC (déclinaison) fait tourner seulement la platine et le télescope, en violet ici.
- Avec les deux axes, le télescope peut viser presque tout le ciel.
- Une étoile est au plus haut quand elle passe au **méridien**, la ligne nord-sud du ciel. Une heure après, le suivi s'arrête. Redemandez la cible : le télescope passe de l'autre côté de la monture. C'est le **retournement au méridien** (*meridian flip*), essayé dans un simulateur seulement.

## 3. Un petit moteur fait tourner un gros télescope

<img src="pictures/how-it-works/v2-drive.png" width="400" alt="Un entraînement : moteur rouge, courroie noire, poulie jaune, réducteur gris, et le frein noir derrière">

Un moteur est rapide mais a peu de force. Une courroie, puis un réducteur, divisent sa vitesse et multiplient sa force. C'est pareil sur les deux axes.

| Pièce | Son rôle |
|---|---|
| **Moteur** (rouge) | Il avance par petits pas, 400 pour un tour. Sa poulie a 20 dents |
| **Courroie** (noire) | Elle a des dents : elle ne glisse pas |
| **Poulie principale** (jaune, la grande) | 70 dents : elle tourne 3,5 fois moins vite que le moteur |
| **Réducteur** (gris) | Il divise par 100 |
| **Frein** (noir, derrière) | Sur l'axe AD seulement. Il bloque la courroie |

3,5 x 100 = **350 tours du moteur pour un tour de l'axe.** Pour suivre une étoile, le moteur fait un tour en 4 minutes environ. Sur vos réducteurs, 100 peut être 101 : vous le comptez à [l'étape 5 du guide d'assemblage](assembly.fr.md#etape-5).

Sur l'axe AD, la sortie du réducteur est vissée au pied : c'est le boîtier qui tourne autour. Sur l'axe DEC, le boîtier ne bouge pas : la sortie fait tourner la platine.

## 4. Pourquoi des réducteurs harmoniques, et pas de contrepoids

Dans le réducteur, un anneau d'acier mince se déforme et reste appuyé sur les dents qui l'entourent ([le voir bouger](https://en.wikipedia.org/wiki/Strain_wave_gearing), en anglais). Beaucoup de dents travaillent en même temps. Il est donc petit et fort, presque sans jeu quand il change de sens.

C'est pour cela que la monture peut tenir un télescope d'un côté, sans rien de l'autre. Elle a l'air déséquilibrée, et elle l'est :

- L'axe AD travaille contre le poids du télescope. **Respectez la limite de poids :** à 15 kg, le moteur n'a presque plus de marge, et le frein peut ne pas tenir (calculé).
- Un trépied léger peut se renverser. Prenez-en un large et lourd.

## 5. Un seul frein, sur l'axe AD

Sans courant, seul le frottement retient les moteurs. Sur l'axe AD, un frein se ferme tout seul quand le courant est coupé. Il s'ouvre quand le moteur AD est mis en marche. Il peut aussi s'ouvrir environ 1,5 s quand vous allumez la monture (calculé).

> [!WARNING]
> **L'axe DEC n'a pas de frein.** Équilibrez le tube. Tenez-le de l'allumage jusqu'au départ du suivi, et quand vous éteignez.

## 6. L'électronique en une image

```mermaid
flowchart LR
  power["Alimentation 12 V"] --> board
  you["Téléphone ou ordinateur<br>Wi-Fi ou USB"] <--> board
  gps["Antenne GPS<br>date, heure, lieu"] --> board
  board["Carte principale<br>avec son processeur"] --> d1["Driver AD"] --> m1["Moteur AD"]
  board --> d2["Driver DEC"] --> m2["Moteur DEC"]
  board --> d3["Carte du frein"] --> m3["Frein AD"]
```

Le programme du processeur s'appelle OnStepX. Il transforme « va vers cette étoile » en pas de moteur. Toutes les prises et tous les fils sont dans le [guide de câblage](wiring.md) (en anglais).

## 7. Deux choses qui surprennent

- **Rien ne bouge tant que la date et l'heure ne sont pas connues.** Elles viennent du GPS ou de votre application. C'est une sécurité, pas une panne.
- **Aucun capteur ne trouve la position de départ.** Avant de commencer, vous placez le télescope au-dessus de la monture, vers le pôle, puis vous dites à la monture qu'elle y est : **La monture est au départ** dans sa page web (**Home (Reset)** en anglais), ou la commande `:hF#` par USB. La monture garde sa dernière position en mémoire, mais cette mémoire est fausse si quelqu'un tourne un axe à la main.

## 8. Toutes les pièces

<img src="pictures/how-it-works/v2-exploded.png" width="800" alt="Vue éclatée de HEMY v2.0, avec le numéro de chaque pièce">

Les numéros sont les mêmes partout : pages de commande, guides, fichiers. **A** = usinée, **B** = imprimée, **C** = achetée, **PCB** = carte. La même image avec les noms, en anglais : page 6 du [PDF](how-it-works.pdf). C19, C21, PCB07 et PCB08 sont des options.

## 9. Les chiffres

Une seconde d'arc est 1/3600 de degré.

| Quoi | Valeur | D'où vient ce chiffre |
|---|---|---|
| Poids porté | 15 kg au plus à 48° de latitude | calculé, avec le centre de gravité à 15 cm au plus de la platine : [le tableau](order/README.md#how-much-it-can-carry), en anglais |
| Couple tenu sans courant | AD au moins 59 N·m, DEC environ 9 N·m | [mesuré](order/README.md#what-was-measured) par l'auteur sur une v2.0 |
| Guidage | 13 kg à moins de 1 seconde d'arc | rapporté par l'auteur sur HEMY **v1**. Rien n'est encore publié pour la v2.0 |
| Poids de la monture | 3,99 kg sans sa base | calculé, pas pesé |
| Plus petit pas | 0,145 seconde d'arc | calculé |
| Erreur périodique | environ ±10 secondes d'arc, période principale 430,8 s | taille : auteur, à confirmer. Période : calculée |
| Usage altazimutal, sans alignement polaire | OnStepX a ce mode | jamais essayé sur HEMY |

## 10. Dix mots

| Mot | Sens |
|---|---|
| **AD** (*RA*) | L'axe qui vise le pôle et suit les étoiles |
| **DEC** | L'axe qui fait tourner la platine |
| **Pôle céleste**, **méridien** | Le point du ciel qui ne bouge pas, et la ligne nord-sud qui passe par lui |
| **Latitude** | 0° à l'équateur, 90° aux pôles |
| **Platine** (*saddle*) | Elle serre la barre fixée sous le télescope |
| **Bride** (*flange*) | La pièce ronde du pied |
| **Réducteur** | Il ralentit la rotation et augmente la force |
| **Goto** ou *slew* | Un mouvement rapide vers une autre cible |
| **Guidage** | De petites corrections avec une deuxième caméra |
| **Home** | Position de départ : télescope au-dessus, vers le pôle |

**Ensuite : [étape 2, commander les pièces](order/README.md)** (page en anglais).
