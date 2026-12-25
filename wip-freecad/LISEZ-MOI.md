# HEMY dans FreeCAD

Quatre fichiers à ouvrir :

- **`HEMY v2.0 - Monture complete.FCStd`** : la monture d'origine.
- **`HEMY v2.0 + kits - Monture complete.FCStd`** : la même avec les kits v2.1, v2.2, v2.3, v2.5 et v2.6, sur sa plaque Vixen.
- **`HEMY v2.0 + kits + base v2.4 - Monture complete.FCStd`** : la même, vissée sur la base polaire v2.4. La plaque Vixen C18 et ses vis n'y sont plus.
- **`HEMY v2.4 - Base polaire.FCStd`** : la base seule.

Les kits et la base sont calculés, mais ils n'ont jamais été fabriqués ni essayés.

## Régler la base v2.4

1. Ouvrez un des deux fichiers avec la base.
2. Cliquez sur « **Réglages** », tout en haut de l'arbre.
3. Dans l'onglet « Données », tapez `Latitude` (19,7 à 65,3°) ou `Azimut` (-8,29 à +8,29°). Dans la monture complète, tapez aussi `AD` (-105 à +90°) et `DEC`.

Tout se place, et les deux volants tournent du bon nombre de tours : 1 mm de vis par tour. Un angle trop grand s'arrête à la butée.

- **La souris ne tire rien dans ces deux fichiers :** le berceau, le bras et la vis forment une boucle fermée, et FreeCAD ne sait pas la déplacer à la souris. Pour tirer AD et DEC à la souris, ouvrez la monture sans la base.
- **Base réglée à la main :** masquez « Base K1 » à « Base K6 », c'est le kit moteurs. Affichez ensuite « Base 4b », l'aiguille de latitude : avec les moteurs, la came le remplace.
- **Fins de course :** ils coupent les moteurs à 20,4 et 64,7° de latitude, et à 7,8° (AZ+) et 7,6° (AZ-) d'azimut, avant les butées. Leurs leviers sont dessinés à mi-course et ne bougent pas. Tout près des bouts, un galet entre donc dans la came ou dans la plaque de trépied : en vrai, le levier s'écarte.
- **AZ+ et AZ-, attention au sens :** AZ+ veut dire sens horaire, vu de dessus. L'angle `Azimut` de la table compte dans l'autre sens.
- **Boîtier de commande :** sa place est indicative. En vrai, une sangle le tient sur un pied du trépied.
- **Pas dessinés :** le trépied, les câbles des moteurs et des fins de course, ce que contient le boîtier (carte, relais, prises) et les dents des courroies.

## Les plans et le dossier PDF

- **`Dossier mecanique/`** : les PDF à lire ou à imprimer. `HEMY - Dossier mecanique complet.pdf` contient tout (120 pages) ; les sept autres n'ont qu'un kit chacun. Le sommaire est cliquable, et le bas de chaque page y ramène. `HEMY - Comprendre la monture.pdf` est à part : dix pages d'images, avec des mots simples, pour comprendre ce qui bouge et à quoi sert chaque kit.
- **`Plans/`** : un fichier FreeCAD et un PDF par plan. `G` : encombrement, `E` : vues éclatées avec nomenclature, les autres : une pièce par plan.
- **Modifier un plan :** ouvrez son fichier `.FCStd`, puis double-cliquez sur la page dans l'arbre. Pour refaire le PDF : page affichée, menu Fichier, « Exporter en PDF » (ou sa traduction).
- **Plans de pièces :** les vues, les coupes et les cotes suivent le modèle. Après avoir changé une pièce, ouvrez son plan et recalculez (les deux flèches bleues de la barre d'outils, ou Cmd+R). Relisez les cotes : une cote peut se perdre si l'arête qu'elle mesure disparaît. Les notes et les tableaux de points sont du texte : ils ne changent pas tout seuls.
- **Plans d'ensemble (`E` et `G`) :** les vues en couleur sont des images. Elles ne suivent pas le modèle : il faut relancer les scripts, voir `outils/LISEZ-MOI.md`.
- **Les plans publiés** de `hardware/drawings` n'ont pas changé, et ils restent la référence pour commander une pièce usinée.

## L'arbre

| Sous-ensemble | Rôle |
|---|---|
| 1 Pied AD | fixe sur le trépied |
| 2 Châssis | tourne en AD, porte tout le reste |
| 2b Plaque inférieure | à retirer pour ouvrir la monture ; porte le contrepoids du kit v2.6 |
| 3 Axe AD (avec 3b Bloc frein) | moteur, courroie, réducteur, frein |
| 4 Axe DEC | moteur, courroie, réducteur |
| 5 Électronique et GPS | sous la plaque supérieure |
| 5b Adaptateur USB PCB09 | au coin de la carte principale |
| 6 Platine DEC | tourne en DEC, porte le télescope |
| 7 Câblage | câbles des moteurs, du frein, USB, 12 V, GPS, Wi-Fi, et des capteurs home avec les kits |
| Kit v2.x - ... | ce que le kit ajoute dans la monture |
| Base 1 à Base 7 | la base v2.4, un sous-ensemble par groupe qui bouge |
| Base 4b | l'aiguille de latitude, à la main seulement ; masqué au départ |
| Base K1 à K3 | le kit moteurs de la base |
| Base K4 et K5 | ses fins de course, et la came qui pousse celui d'altitude |
| Base K6 | son boîtier de commande |

- Les noms commencent par la référence de la nomenclature : `A..` pièces usinées, `B..` impressions 3D, `C..` commerce, `PCB..` cartes, `S..` vis. Les pièces des kits commencent par le numéro du kit. Dans la base v2.4, les références sont celles de son propre dossier : `B..` usinage, `P..` impression 3D, `H..` commerce, `K..` kit moteurs.
- Les vis sont dans un dossier « Visserie » par sous-ensemble, en séries : « S14 Vis bombée M3x30 - réducteur AD (×7) ».
- La colonne « Description » donne la fonction de l'élément, sa matière ou son nom dans Onshape. Elle est masquée au départ : clic droit dans l'arbre, puis « Show Description » (ou sa traduction).

## Les couleurs

| v2.0 | Kits (foncé = métal, clair = impression 3D) |
|---|---|
| châssis : gris-bleu ; cubes d'angle : doré | rouge : v2.1, bride et fusibles |
| plaques : gris clair ; pièces mobiles : gris-bleu foncé | bleu : v2.2, platine |
| impressions 3D : sable ; entretoises : laiton | vert : v2.3, silence (options) |
| réducteurs : gris acier ; moteurs et courroies : noir | violet : v2.5, home automatique |
| cartes : vert ou noir ; vis : presque noires | jaune : v2.6, contrepoids |
| | turquoise : v2.4, base polaire |

Les fils ont leur vraie couleur : bleu, rouge, noir et vert pour les moteurs, jaune pour le frein, gris pour l'USB. Le 12 V est blanc et noir dans la v2.0, rouge et noir avec les kits. Les couleurs des fils fins de l'USB sont un choix du dessin.

## Si vous venez de SolidWorks ou d'Onshape

| Vous voulez | Dans FreeCAD |
|---|---|
| Faire tourner un axe | double-clic sur l'assemblage dans l'arbre, puis tirer la pièce à la souris. AD s'arrête à -105° et +90° |
| Revenir à la position home | fermer sans enregistrer |
| Voir l'intérieur | clic sur l'œil de « A05 Plaque supérieure », « A03 Plaque latérale A » ou « 2b Plaque inférieure » |
| Modifier une pièce | ouvrir son fichier, puis double-clic sur « Cotes » (dimensions principales) ou sur une esquisse |
| Mettre à jour l'assemblage | enregistrer la pièce, puis recalculer l'assemblage (flèches bleues) |
| Voir les contraintes | dossier « Liaisons » : « Base », « Fixe - ... », « AD - pivot », « DEC - pivot » |

## Les câbles

- **Où ils sont :** `Cables/Cables v2.0.FCStd` et `Cables/Cables kits.FCStd`. Chaque fil a un trajet, une section et un balayage, comme dans SolidWorks.
- **Déplacer un fil :** ouvrez ce fichier, affichez « Trajet - ... » avec son œil, puis double-clic : ses points se tirent à la souris. Le diamètre est dans « Section - ... ».
- **Faire tourner un axe :** les câbles sont dessinés en position home. Ceux de l'axe DEC sont coupés au milieu du tube : la partie de la platine tourne avec elle, l'autre reste au châssis. Les deux bouts ne sont donc en face qu'en position home. Il en va de même en haut du tube AD, avec les kits.
- **Longueurs :** dessinées sans mou. Pour couper un vrai câble, prenez les longueurs des guides.
- **Ce qui vient des guides et des photos :** les prises, les couleurs, le collier sur l'entretoise C23, le chemin du frein, la boucle USB et ses deux colliers.
- **Ce que j'ai choisi, à vérifier sur la vraie monture :** le chemin du câble Wi-Fi et sa prise sur le module, celui du câble GPS, celui du 12 V de la v2.0 sous la carte, l'ordre des broches au dos de PCB07, et le diamètre du câble USB de la v2.0 (3,8 mm).

## Les dossiers

- Pièces de la v2.0 : ici, `HEMY2 - ....FCStd`. Pièces des kits : `Kit v2.x/`. Toutes ont leurs esquisses et leurs fonctions.
- `Commerce/` et `Kit v2.x/... - Pieces du commerce.FCStd` : formes seules, sans fonctions.
- `Cables/` : tous les câbles, avec leurs trajets.
- `Sous-ensembles/`, `Sous-ensembles kits/` et `Sous-ensembles base v2.4/` : ce que les assemblages contiennent.
- `Plans/` et `Dossier mecanique/` : voir plus haut.
- `images/`, `outils/` : images et scripts.

Ne déplacez pas ces fichiers séparément : les assemblages les cherchent à leur place.

## Différences connues

- Le moteur DEC est tourné de 3,97° par rapport à Onshape : avec le dessin d'Onshape, la courroie devrait mesurer 168,3 mm, et la vraie mesure 166 mm.
- Un écrou M3 était dessiné deux fois dans Onshape, un seul est gardé.
- Dans la v2.0, les vis M4x8 du châssis A sont celles du dessin. La nomenclature demande des M4x10 avec une rondelle de 0,8 mm. De même, M5x12 au lieu de M5x10 sous la plaque Vixen.
- Les lettres gravées des kits sont en Arial. Elles diffèrent un peu des fichiers STEP publiés, mais leur texte se modifie.
- Le frein : ses fils sortent du côté du châssis B, comme dans Onshape et dans les deux guides. Seul le STEP publié du kit v2.1 les dessine ailleurs.
- Le connecteur H1 dessiné sur la carte principale est un ancien modèle. Les câbles des capteurs home vont aux vraies pastilles.
- Les fils de la carte 12 V de la bride v2.0 (PCB08) ne sont pas dessinés : le guide ne dit pas où va leur autre bout. La fiche de IN1, les gaines et les petits colliers du frein ne sont pas dessinés non plus.
- Les ressorts C22 sont dessinés comprimés. Le nombre de spires et le diamètre du fil sont supposés.
- Les très petits composants de la carte principale (moins de 1,5 mm³) ne sont pas dessinés.
- Base v2.4 : les filetages sont des trous lisses au diamètre de perçage, comme dans ses STEP. Les dents des deux poulies imprimées sont un peu simplifiées.
