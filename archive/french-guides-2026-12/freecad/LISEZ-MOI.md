# HEMY dans FreeCAD

*[In English](../../../freecad/README.md)*

Quatre fichiers à ouvrir :

- **`HEMY - Monture v2.0.FCStd`** : la monture d'origine.
- **`HEMY - Monture v2.0 + 5 kits.FCStd`** : la même avec les cinq kits, sur sa plaque Vixen.
- **`HEMY - Monture v2.0 + 5 kits + base polaire.FCStd`** : la même, vissée sur la base polaire. La plaque Vixen C18 et ses vis n'y sont plus.
- **`HEMY - Base polaire.FCStd`** : la base seule.

Les kits et la base sont calculés, mais ils n'ont jamais été fabriqués ni essayés.

**Pour un arbre clair :** menu Affichage > Actions dans l'arborescence > Afficher un seul document. Sinon, FreeCAD montre aussi tous les fichiers de pièces qu'il a ouverts.

## Régler la base polaire

1. Ouvrez un des deux fichiers avec la base.
2. Cliquez sur « **Réglages** », tout en haut de l'arbre.
3. Dans l'onglet « Données », tapez `Latitude` (19,7 à 65,3°) ou `Azimut` (-8,29 à +8,29°). Dans la monture complète, tapez aussi `AD` (-105 à +90°) et `DEC`.

Tout se place, et les deux volants tournent du bon nombre de tours : 1 mm de vis par tour. Un angle trop grand s'arrête à la butée.

- **La souris ne tire rien dans ces deux fichiers :** le berceau, le bras et la vis forment une boucle fermée, et FreeCAD ne sait pas la déplacer à la souris. Pour tirer AD et DEC à la souris, ouvrez la monture sans la base.
- **Base réglée à la main :** masquez le bloc « Moteurs de la base polaire (option) ». Affichez ensuite « Aiguille de latitude (base sans moteurs) » : avec les moteurs, la came la remplace.
- **Fins de course :** ils coupent les moteurs à 20,4 et 64,7° de latitude, et à 7,8° (AZ+) et 7,6° (AZ-) d'azimut, avant les butées. Leurs leviers sont dessinés à mi-course et ne bougent pas. Tout près des bouts, un galet entre donc dans la came ou dans la plaque de trépied : en vrai, le levier s'écarte.
- **AZ+ et AZ-, attention au sens :** AZ+ veut dire sens horaire, vu de dessus. L'angle `Azimut` de la table compte dans l'autre sens.
- **Boîtier de commande :** sa place est indicative. En vrai, une sangle le tient sur un pied du trépied.
- **Pas dessinés :** le trépied, les câbles des moteurs et des fins de course, ce que contient le boîtier (carte, relais, prises) et les dents des courroies.

## Les plans et le PDF

- **Plans pour l'atelier :** ils sont en anglais, dans [`mount/drawings`](../../v2.0-drawing-2025), [`polar-base/drawings`](../../../upgrades/polar-base/drawings) et `kits/<kit>/drawings`. Il n'y a pas de plan dans ce dossier.
- **[`pdf/HEMY - Comprendre la monture.pdf`](HEMY%20-%20Comprendre%20la%20monture.pdf)** : dix pages d'images, avec des mots simples, pour comprendre ce qui bouge et à quoi sert chaque kit.

## L'arbre

Du trépied au télescope :

| Dans l'arbre | Rôle |
|---|---|
| **Base polaire** | entre le trépied et la monture : un sous-ensemble par groupe qui bouge |
| **Moteurs de la base polaire (option)** | moteurs, poulie, fins de course, came et boîtier de commande |
| Aiguille de latitude (base sans moteurs) | masquée au départ, elle remplace la came quand on règle à la main |
| Pied AD | fixe sur la base ou sur le trépied |
| **Corps (tourne en AD)** | tout ce qui tourne autour du pied : châssis, moteurs, frein, électronique, câbles, et ce que les kits ajoutent |
| Platine | tourne en DEC, porte le télescope |

- Les lignes en gras sont des blocs : un clic sur l'œil cache ou montre tout le bloc.
- **Une pièce a un seul nom : son numéro, puis ce que c'est.** Exemple : « PW-01 Bride d'accouplement ». Son fichier a le même nom, sans accents.
- Pièces de la monture : numéros de la nomenclature. `A..` usinage, `B..` impression 3D, `C..` commerce, `PCB..` cartes, `S..` vis.
- Pièces des kits et de la base : deux lettres devant. `PW` Alimentation, `SD` Platine, `QT` Silence, `HM` Home, `CW` Contrepoids, `PB` base polaire. Dans la base : `PB-B..` usinage, `PB-P..` impression 3D, `PB-H..` commerce, `PB-K..` moteurs.
- Une pièce achetée pour un kit a les lettres du kit, sans numéro : « PW Fusible F3 ».
- Un sous-ensemble qui vient d'un kit le dit à la fin : « Carte à fusibles [kit Alimentation] ».
- Le nom anglais de chaque pièce, celui de son fichier STEP, est dans [`tools/codes.py`](../../../freecad/tools/codes.py).
- Les vis sont dans un dossier « Visserie » par sous-ensemble, en séries : « S14 Vis bombée M3x30 - réducteur AD (×7) ».
- La colonne « Description » donne la fonction de l'élément, sa matière ou son nom dans Onshape. Elle est masquée au départ : clic droit dans l'arbre, puis « Show Description » (ou sa traduction).

## Les couleurs

| v2.0 | Kits (foncé = métal, clair = impression 3D) |
|---|---|
| châssis : gris-bleu ; cubes d'angle : doré | rouge : kit Alimentation |
| plaques : gris clair ; pièces mobiles : gris-bleu foncé | bleu : kit Platine |
| impressions 3D : sable ; entretoises : laiton | vert : kit Silence (options) |
| réducteurs : gris acier ; moteurs et courroies : noir | violet : kit Home |
| cartes : vert ou noir ; vis : presque noires | jaune : kit Contrepoids |
| | turquoise : base polaire |

Les fils ont leur vraie couleur : bleu, rouge, noir et vert pour les moteurs, jaune pour le frein, gris pour l'USB. Le 12 V est blanc et noir dans la v2.0, rouge et noir avec les kits. Les couleurs des fils fins de l'USB sont un choix du dessin.

## Si vous venez de SolidWorks ou d'Onshape

| Vous voulez | Dans FreeCAD |
|---|---|
| Faire tourner un axe | double-clic sur l'assemblage dans l'arbre, puis tirer la pièce à la souris. AD s'arrête à -105° et +90° |
| Revenir à la position home | fermer sans enregistrer |
| Voir l'intérieur | clic sur l'œil de « A05 Plaque supérieure », « A03 Plaque latérale A » ou « Plaque inférieure » |
| Modifier une pièce | ouvrir son fichier, puis double-clic sur « Cotes » (dimensions principales) ou sur une esquisse |
| Mettre à jour l'assemblage | enregistrer la pièce, puis recalculer l'assemblage (flèches bleues) |
| Voir les contraintes | dossier « Liaisons » : « Base », « Fixe - ... », « AD - pivot », « DEC - pivot » |

## Les câbles

- **Où ils sont :** `parts/cables/Cables v2.0.FCStd` et `parts/cables/Cables kits.FCStd`. Chaque fil a un trajet, une section et un balayage, comme dans SolidWorks.
- **Déplacer un fil :** ouvrez ce fichier, affichez « Trajet - ... » avec son œil, puis double-clic : ses points se tirent à la souris. Le diamètre est dans « Section - ... ».
- **Faire tourner un axe :** les câbles sont dessinés en position home. Ceux de l'axe DEC sont coupés au milieu du tube : la partie de la platine tourne avec elle, l'autre reste au châssis. Les deux bouts ne sont donc en face qu'en position home. Il en va de même en haut du tube AD, avec les kits.
- **Longueurs :** dessinées sans mou. Pour couper un vrai câble, prenez les longueurs des guides.
- **Ce qui vient des guides et des photos :** les prises, les couleurs, le collier sur l'entretoise C23, le chemin du frein, la boucle USB et ses deux colliers.
- **Ce que j'ai choisi, à vérifier sur la vraie monture :** le chemin du câble Wi-Fi et sa prise sur le module, celui du câble GPS, celui du 12 V de la v2.0 sous la carte, l'ordre des broches au dos de PCB07, et le diamètre du câble USB de la v2.0 (3,8 mm).

## Les dossiers

- `parts/` : les pièces, un dossier pour la monture (`mount`), un pour la base (`polar-base`) et un par kit (`power` = Alimentation, `saddle` = Platine, `quiet` = Silence, `homing` = Home, `counterweight` = Contrepoids). Toutes ont leurs esquisses et leurs fonctions.
- `parts/bought/` et `.. Pieces du commerce.FCStd` dans chaque dossier : formes seules, sans fonctions.
- `parts/cables/` : tous les câbles, avec leurs trajets.
- `assemblies/`, avec `mount/`, `kits/` et `polar-base/` : ce que les assemblages contiennent.
- `pdf/` : voir plus haut.
- `pictures/`, `tools/` : images et scripts.

Ne déplacez pas ces fichiers séparément : les assemblages les cherchent à leur place.

## Différences connues

- Le moteur DEC est tourné de 3,97° par rapport à Onshape : avec le dessin d'Onshape, la courroie devrait mesurer 168,3 mm, et la vraie mesure 166 mm.
- Un écrou M3 était dessiné deux fois dans Onshape, un seul est gardé.
- Dans la v2.0, les vis M4x8 du châssis A sont celles du dessin. La nomenclature demande des M4x10 avec une rondelle de 0,8 mm. De même, M5x12 au lieu de M5x10 sous la plaque Vixen.
- Les lettres gravées des kits sont en Arial. Elles diffèrent un peu des fichiers STEP publiés, mais leur texte se modifie.
- Le frein : ses fils sortent du côté du châssis B, comme dans Onshape et dans les deux guides. Seul le STEP publié du kit Alimentation les dessine ailleurs.
- Le connecteur H1 dessiné sur la carte principale est un ancien modèle. Les câbles des capteurs home vont aux vraies pastilles.
- Les fils de la carte 12 V de la bride v2.0 (PCB08) ne sont pas dessinés : le guide ne dit pas où va leur autre bout. La fiche de IN1, les gaines et les petits colliers du frein ne sont pas dessinés non plus.
- Les ressorts C22 sont dessinés comprimés. Le nombre de spires et le diamètre du fil sont supposés.
- Les très petits composants de la carte principale (moins de 1,5 mm³) ne sont pas dessinés.
- Base polaire : les filetages sont des trous lisses au diamètre de perçage, comme dans ses STEP. Les dents des deux poulies imprimées sont un peu simplifiées.
