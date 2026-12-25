# Outils : pièces, kits et assemblages HEMY dans FreeCAD

On n'en a pas besoin pour ouvrir ou modifier un modèle : ces scripts refont les pièces, les assemblages et le PDF « Comprendre la monture ».

`codes.py` donne les noms et les numéros de toutes les pièces et de leurs fichiers. **C'est là qu'on renomme une pièce.** Codes des kits : (`PW` = Alimentation, `SD` = Platine, `QT` = Silence, `PB` = base polaire, `HM` = Home, `CW` = Contrepoids). Avant décembre 2026, les kits avaient des numéros, v2.1 à v2.6. Les noms courts à l'intérieur des scripts gardent les deux derniers chiffres : `k21`, `pied21` et `v21` désignent le kit Alimentation, `22` le kit Platine, `23` le kit Silence, `24` la base polaire, `25` le kit Home, `26` le kit Contrepoids.

## Pièces de la v2.0

- `extract.py`, `extract_all.sh` : lisent l'arbre Onshape (lecture seule) et l'écrivent dans `json/`. La clé reste dans `~/.config/hemy/onshape.env`.
- `parts.py`, `build.py`, `run.sh` : fabriquent les pièces. Exemple : `OUTDIR=/tmp/essai ./run.sh dove gps`. Sans `OUTDIR`, les fichiers du dossier parent sont remplacés.
- `pulley.py` : poulie 70 dents, refaite à partir du profil GT2 (Onshape n'a qu'un STEP importé).
- `verify.py` : compare un fichier au STEP publié. `check.py` : change chaque cote principale puis la remet.
- `images.py` : couleurs et images.
- Le cube M4 de 12 mm (`C10 Cube d'angle M4.FCStd`) vient d'un essai retiré du projet : son script est dans l'historique Git, `wip-freecad/outils/essai/build.py`, commit 19a6db4.

## Pièces des kits

- `kitlib.py` : petit langage pour écrire une pièce avec esquisses et fonctions. `kit_power.py`, `kit_saddle.py`, `kit_homing.py`, `kit_counterweight.py` : les 24 pièces. `base_pieces.py` : les 26 pièces de la base polaire. `base_pieces_options.py` : ses cinq pièces en option. `PIECE=<nom>` limite à une pièce.

## Assemblages

- `monture.py` : **tout est décrit ici**, sans FreeCAD : couleurs, références, positions, sous-ensembles, kits, et l'ordre de l'arbre (`ARBRE`). C'est le fichier à modifier.
- `commerce.py` : bibliothèques des pièces du commerce. Il lui faut les STEP découpés : `step_decoupe.py <fichier.step> <dossier>` (avec OCP), un dossier `comp`, `kit_power`... dans `$HEMY_STEP`.
- `cables.py` : fabrique les câbles à partir de `json/cables.json` (points, diamètres, couleurs). **Le relancer efface les trajets modifiés à la main dans FreeCAD.**
- `trajets/` : les scripts qui ont cherché les chemins libres et mesuré les jeux. Brouillons : ils demandent un maillage de la monture (`maille.py`) dans `$HEMY_TRAJETS`.
- `monter.py` : un sous-ensemble (`SE=chassis`) ou une monture (`HAUT=v20`, `kits`, `base` ou `tout`). `tout.sh` : tout, dans l'ordre.
- `couleurs.py` (dans une fenêtre FreeCAD) : couleurs, noms clairs des fonctions (`noms.py`), icônes des liaisons. À lancer après `monter.py`, dans l'ordre `LOT=pieces`, `LOT=se`, `LOT=haut`.
- `controle.py` : `QUOI=positions`, `collisions` ou `axes`. `AVEC='Collier|Ressort'` limite les collisions à ces pièces. `images_asm.py` : images.
- `calcul-platine/` : tenue des mors de la platine, v2.0 et kit Platine (`geo.py` avec FreeCAD, puis `maille.sh v22 1.6`, puis `cont.py v22 1.6 1700 0 losmandy .1 .2`). Les fichiers de travail vont dans `$HEMY_CALCUL`. Schéma : `pictures/platine-serrage.png`.
- Les blocs de l'arbre (`Bloc`) sont des `App::Part`. Avec de simples dossiers, FreeCAD 26.3 compte leurs pièces deux fois dans un export STEP.
- `fc.sh`, `gui.sh` : lancent FreeCAD sans fenêtre, ou dans une fenêtre à part, avec une copie des réglages : ceux du propriétaire ne changent pas.

## Base polaire

Les pièces sont comparées aux STEP publiés dans [`polar-base/step`](../../../../upgrades/polar-base/step). Seuls `base_commerce.py` et `base_positions.py` lisent aussi un dossier de travail, `pour-freecad`, avec les groupes de l'assemblage : il n'est pas dans le projet, `HEMY_BASE` donne son chemin.

1. `LIRE=1 base_commerce.py` : coupe les 7 groupes STEP et trouve les pièces identiques (`json/positions/base24.json`). Sans `LIRE`, écrit la bibliothèque du commerce.
2. `base_pieces.py` : les pièces avec esquisses et fonctions, comparées à leur STEP.
3. `monter.py` : `SE=b1`, `b2`, `b3`, `b3v`, `b4`, `b4m`, `b5` à `b7`, `bk1` à `bk6`, `pied24`, puis `HAUT=base` et `HAUT=tout`. `couleurs.py` ensuite.

- Les positions et les formules de « Réglages » sont dans `monture.py` : `pose24`, `CALCUL24`, `EXPR24`. `pose24` donne les mêmes matrices que `poses.json`.
- Version de la source : 24 décembre 2026, 20 h 45 (commit 74214d6 : fins de course du kit moteurs). `base_declenche.py` retrouve leurs quatre angles sur les pièces FreeCAD.
- `PIECE=` prend ici le nom de la fonction : `PIECE=b03e` pour la joue est. Après une pièce modifiée, refaire son sous-ensemble : ses liaisons visent des arêtes.
- `base_positions.py` : chaque solide contre les STEP. `base_reglages.py` : la table « Réglages ». `base_controle.py` : collisions à toute latitude (`LAT`, `AZ`, `AD`, `DEC` ; `FAUX=8` prouve qu'il les voit). `base_jeux.py` : les plus petits jeux.

## PDF « Comprendre la monture » (`comprendre/`)

Les textes sont dans `comprendre.py`, les images viennent du dossier `images/`. Dans l'ordre, depuis `tools/`, avec `ICI_ENS=$PWD/comprendre/images` :

1. `T=170 ./fc.sh comprendre/images/boites.py` relit les sous-ensembles.
2. `comprendre/images/rendu.sh <dossier> mv-titre,mv-blocs p21,p22 ...` fait les images, dans de vraies fenêtres FreeCAD. Il faut toutes les scènes de `mouvements.py`, et `p21`, `p22`, `p23`, `p25`, `p26`, `base` et `base-3d` de `scenes.py`.
3. `SORTIE=<dossier> SCENES=mv-titre,mv-moteur,mv-eclate,base T=110 ./fc.sh comprendre/images/zones.py` calcule quelle pièce se voit à quel endroit. Il le faut aussi pour `mv-visaz,mv-visalt`.
4. `python3 comprendre/comprendre.py <dossier>` écrit le PDF. Il lui faut `pymupdf`, `pillow`, `scipy` et `fonttools`.

- `mouvements.py` : une couleur par bloc qui bouge, dans plusieurs positions. Les poses viennent de `monture.py`. Le télescope est un exemple, dessiné dans ce fichier.
- `scenes.py` : comment une vue s'ouvre, et dans quel sens part chaque pièce. `reperes.py` : place les repères.
