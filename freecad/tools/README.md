# Scripts of the FreeCAD models

You do not need them to open or change a model. They make the parts, the assemblies, the STL files, the small pictures of the order pages and the two PDF files again.

**`codes.py` holds the name and the number of every part. Rename a part there.** `monture.py` describes the rest, without FreeCAD: colours, positions, groups, kits, and the lines of the tree (`HAUT`). These two files are the ones to change.

`fc.sh` runs a script in FreeCAD without a window, `gui.sh` in a separate window. Both use a copy of your FreeCAD settings and stop after `T` seconds. Paths below start from this folder.

## Make everything again

```bash
./tout.sh                                         # cables, groups, then the four complete files
```

Then the colours, in a window, in this order: `LOT=pieces`, `LOT=se`, `LOT=haut`.

```bash
LOT=pieces T=600 ./gui.sh $PWD/couleurs.py
```

Last, with every FreeCAD window closed, `python3 properties.py` writes the licence in every file, and "never built" in the files of the upgrades.

- One group only: `SE=frame ./fc.sh $PWD/monter.py`. One complete file: `HAUT=v20`, `kits`, `base` or `tout`.
- After a change in a part, make its group again: the joints use its edges.
- The lines of the tree are `App::Part`. With simple folders, FreeCAD 26.3 counts their parts twice in a STEP export.

## Parts

| Script | What it does |
|---|---|
| `extract.py`, `extract_all.sh` | Read the Onshape model of v2.0 (read only) into `json/`. The key stays in `~/.config/hemy/onshape.env`, never in the project |
| `parts.py`, `build.py`, `run.sh` | Make the parts of v2.0. Example: `OUTDIR=/tmp/try ./run.sh dove gps`. Without `OUTDIR`, the files of `parts/` are replaced |
| `pulley.py` | The pulley with 70 teeth, drawn from the GT2 profile |
| `kitlib.py` | A small language to write a part with sketches and features |
| `kit_power.py`, `kit_saddle.py`, `kit_homing.py`, `kit_counterweight.py` | The 24 parts of the kits. `PIECE=<name>` limits to one |
| `base_pieces.py`, `base_pieces_options.py` | The 26 parts of the Polar Base and its 5 optional parts. `PIECE=` takes the name of the function: `b03e` for the east cheek |
| `verify.py` | Compares a part of v2.0 with its published STEP file |
| `check.py` | Changes each main dimension, then puts it back |
| `stl.py` | STL files of the printed parts of the mount and the kits, laid on the bed |
| `thumbnails.py` | In a window: the small pictures of the order pages |
| `api.py`, `dump.py`, `trees.py`, `notes.py` | Helpers: read Onshape, sum up a part, list its features, sum up the build logs |

Each part of a kit is compared with its published STEP file when it is made.

## Assemblies

| Script | What it does |
|---|---|
| `commerce.py`, `base_commerce.py` | Libraries of bought parts. They need the STEP files cut by `step_decoupe.py`, in `$HEMY_STEP` |
| `cables.py` | Makes the cables from `json/cables.json`. **It replaces the paths that you moved by hand in FreeCAD** |
| `monter.py` | Makes a group or a complete file |
| `couleurs.py`, `noms.py` | In a window: colours, clear names of the features, icons of the joints |
| `images_asm.py`, `images.py` | In a window: pictures |
| `cable-paths/` | Drafts: they looked for free ways for the cables and measured the gaps |
| `saddle-strength/` | Strength of the clamps of the saddle, v2.0 and Saddle kit: `geo.py` with FreeCAD, then `maille.sh v22 1.6`, then `cont.py v22 1.6 1700 0 losmandy .1 .2`. Working files in `$HEMY_CALCUL` |

## Checks

| Command | What it proves |
|---|---|
| `HAUT=kits QUOI=axes ./fc.sh $PWD/controle.py` | Both axes turn, their limits work, and each line of the tree stays with its body |
| `HAUT=kits QUOI=collisions ./fc.sh $PWD/controle.py` | No part goes into another one |
| `HAUT=tout ./fc.sh $PWD/base_reglages.py` | The table `Settings` puts every group at its calculated place |
| `./fc.sh $PWD/base_declenche.py` | Angles at which the end switches of the Polar Base open |
| `base_controle.py`, `base_jeux.py` | Collisions and smallest gaps at any latitude (`LAT`, `AZ`, `AD` = RA, `DEC`). `FAUX=8` proves that collisions are seen |
| `base_positions.py` | Each solid of the base against its source. It needs the working folder of the design, given by `HEMY_BASE`: it is not in the project |

The positions and the formulas of `Settings` are in `monture.py`: `pose24`, `CALCUL24`, `EXPR24`.

## Old numbers inside the scripts

Before December 2026 the kits had numbers, v2.1 to v2.6. Some short names still use the last two digits: 21 = Power, 22 = Saddle, 23 = Quiet, 24 = Polar Base, 25 = Homing, 26 = Counterweight. Many variables have French names.

## PDF files

`how-it-works/` writes [How it works](../../mount/how-it-works.pdf) and [Upgrades in pictures](../../upgrades/upgrades-in-pictures.pdf): see [its page](how-it-works/README.md).
