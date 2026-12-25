# Outils : pièces, kits et assemblages HEMY dans FreeCAD

## Pièces de la v2.0

- `extract.py`, `extract_all.sh` : lisent l'arbre Onshape (lecture seule) et l'écrivent dans `json/`. La clé reste dans `~/.config/hemy/onshape.env`.
- `parts.py`, `build.py`, `run.sh` : fabriquent les pièces. Exemple : `OUTDIR=/tmp/essai ./run.sh dove gps`. Sans `OUTDIR`, les fichiers du dossier parent sont remplacés.
- `pulley.py` : poulie 70 dents, refaite à partir du profil GT2 (Onshape n'a qu'un STEP importé).
- `verify.py` : compare un fichier au STEP publié. `check.py` : change chaque cote principale puis la remet.
- `images.py` : couleurs et images. `assemblage.py` : petit assemblage d'essai.
- `essai/` : première version de l'outil, celle qui a fait les 4 pièces de l'essai.

## Pièces des kits

- `kitlib.py` : petit langage pour écrire une pièce avec esquisses et fonctions. `kit_v21.py`, `kit_v22.py`, `kit_v25.py`, `kit_v26.py` : les 24 pièces. `kit_v24.py` : les 26 pièces de la base v2.4. `PIECE=<nom>` limite à une pièce.

## Assemblages

- `monture.py` : **tout est décrit ici**, sans FreeCAD : couleurs, noms, références, positions, sous-ensembles, kits. C'est le fichier à modifier.
- `commerce.py` : bibliothèques des pièces du commerce. Il lui faut les STEP découpés : `step_decoupe.py <fichier.step> <dossier>` (avec OCP), un dossier `comp`, `kit_v2.1`... dans `$HEMY_STEP`.
- `cables.py` : fabrique les câbles à partir de `json/cables.json` (points, diamètres, couleurs). **Le relancer efface les trajets modifiés à la main dans FreeCAD.**
- `trajets/` : les scripts qui ont cherché les chemins libres et mesuré les jeux. Brouillons : ils demandent un maillage de la monture (`maille.py`) dans `$HEMY_TRAJETS`.
- `monter.py` : un sous-ensemble (`SE=chassis`) ou une monture (`HAUT=v20`, `kits`, `base` ou `tout`). `tout.sh` : tout, dans l'ordre.
- `couleurs.py` (dans une fenêtre FreeCAD) : couleurs, noms clairs des fonctions (`noms.py`), icônes des liaisons. À lancer après `monter.py`, dans l'ordre `LOT=pieces`, `LOT=se`, `LOT=haut`.
- `controle.py` : `QUOI=positions`, `collisions` ou `axes`. `AVEC='Collier|Ressort'` limite les collisions à ces pièces. `images_asm.py` : images.
- `calcul-platine/` : tenue des mors de la platine, v2.0 et v2.2 (`geo.py` avec FreeCAD, puis `maille.sh v22 1.6`, puis `cont.py v22 1.6 1700 0 losmandy .1 .2`). Les fichiers de travail vont dans `$HEMY_CALCUL`. Schéma : `images/platine-serrage.png`.
- `fc.sh`, `gui.sh` : lancent FreeCAD sans fenêtre, ou dans une fenêtre à part, avec une copie des réglages : ceux du propriétaire ne changent pas.

## Base v2.4

Le dossier source est `pour-freecad`, fait par la session qui conçoit la base. `HEMY_BASE` donne son chemin ; il se lit seulement.

1. `LIRE=1 base24.py` : coupe les 7 groupes STEP et trouve les pièces identiques (`json/positions/base24.json`). Sans `LIRE`, écrit la bibliothèque du commerce.
2. `kit_v24.py` : les pièces avec esquisses et fonctions, comparées à leur STEP.
3. `monter.py` : `SE=b1`, `b2`, `b3`, `b3v`, `b4`, `b4m`, `b5` à `b7`, `bk1` à `bk6`, `pied24`, puis `HAUT=base` et `HAUT=tout`. `couleurs.py` ensuite.

- Les positions et les formules de « Réglages » sont dans `monture.py` : `pose24`, `CALCUL24`, `EXPR24`. `pose24` donne les mêmes matrices que `poses.json`.
- Version de la source : 24 décembre 2026, 20 h 45 (commit 74214d6 : fins de course du kit moteurs). `declenche24.py` retrouve leurs quatre angles sur les pièces FreeCAD.
- `PIECE=` prend ici le nom de la fonction : `PIECE=b03e` pour la joue est. Après une pièce modifiée, refaire son sous-ensemble : ses liaisons visent des arêtes.
- `positions24.py` : chaque solide contre les STEP. `reglages24.py` : la table « Réglages ». `controle24.py` : collisions à toute latitude (`LAT`, `AZ`, `AD`, `DEC` ; `FAUX=8` prouve qu'il les voit). `jeux24.py` : les plus petits jeux.

## Plans et dossier PDF (`plans/`)

1. Plans de pièces : `T=170 plans/fais.sh v20:A01,A02 kits:2.1-02 kits2:2.2-01 v24:B01 v24p:P01`. Un FreeCAD par argument, neuf au plus à la fois. Les gros plans (`kits2`, `v24p:P01`, `v24p:P14`) demandent `T=300`.
2. Vues d'ensemble : `ICI_ENS=$PWD/plans/ensembles T=115 ./fc.sh plans/ensembles/boites.py` relit les sous-ensembles, `plans/ensembles/rendu.sh <dossier> pied,ad dec` fait les images (vraie fenêtre FreeCAD). `ICI_ENS=$PWD/plans/ensembles SORTIE=<dossier> SCENES=pied,ad T=110 ./fc.sh plans/ensembles/zones.py` calcule quelle pièce se voit à quel endroit (`SCENES=tailles:v20,tailles:base,tailles:tout` : dimensions hors tout ; `cables` : ajouter `TOL=.5`). Enfin `RENDUS=<dossier> plans/fais.sh ensembles:pied,ad,G-v20` fait les plans.
3. Dossier : `python3 plans/dossier.py <dossier des images>` (il lui faut `pymupdf`). Un deuxième argument limite aux fichiers dont le nom correspond.
4. PDF court « Comprendre la monture » : faire d'abord les images `mv-*` avec `rendu.sh`, puis leurs cartes avec `zones.py` (`SCENES=mv-titre`, `mv-visaz,mv-visalt`, `mv-moteur`, `mv-eclate`), puis `python3 plans/comprendre.py <dossier des images>` (il lui faut `pymupdf`, `pillow`, `scipy` et `fonttools`). Les textes sont dans `comprendre.py`.

- `mep.py` : petit langage pour écrire un plan (vues, coupes, détails, cotes, tableaux). Il mesure chaque cote sur le modèle et signale un écart. `gabarit.py` : cadres et cartouche.
- `v20.py`, `kits.py`, `kits2.py`, `v24.py`, `v24p.py` : les plans. `auto.py` : mise en page des pièces imprimées. `releve_v24.py` et `v24.json` : cotes et notes des plans v2.4 publiés, `fr24.py` : leur traduction.
- `ensembles/scenes.py` : ce que montre chaque vue éclatée, et dans quel sens part chaque pièce. C'est le fichier à modifier. `python3 ensembles/scenes.py` contrôle qu'aucune pièce n'est oubliée.
- `ensembles/mouvements.py` : les images du PDF court, une couleur par bloc qui bouge, dans plusieurs positions. Les poses viennent de `monture.py`. Le télescope est un exemple, dessiné dans ce fichier.
- `ensembles/reperes.py` : place les repères numérotés, le point au milieu de la partie visible, le trait à l'écart des autres pièces. Trait interrompu : pièce cachée.
- `verif.py *.pdf` : textes superposés, traits sur un texte, éléments hors du cadre. `HEMY_DATE` : date des cartouches.
- `kit_v24_options.py` (dans `outils/`) : les cinq pièces optionnelles de la base, avec leurs fonctions.
