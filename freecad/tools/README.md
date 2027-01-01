# Scripts of the FreeCAD models

*[Home](../../README.md) · [FreeCAD](../README.md)*

You do not need them to open or change a model. They make the parts, the assemblies, the STL files, the small pictures of the order pages and the PDF in pictures again.

**`codes.py` holds the name and the number of every part. Rename a part there.** `monture.py` describes the rest of v2.0, of its kits and of the Polar Base, without FreeCAD: colours, positions, groups, and the lines of the tree (`HAUT`). `sealed_body_assembly.py` does the same for HEMY v2.1. These three files are the ones to change.

`fc.sh` runs a script in FreeCAD without a window, `gui.sh` in a separate window. Both use a copy of your FreeCAD settings and stop after `T` seconds. Paths below start from this folder.

## Make everything again

```bash
./tout.sh                                         # cables, groups, then the five complete files
LOT=pieces T=600 ./gui.sh $PWD/couleurs.py        # colours, in a window. Then the same with LOT=se, and LOT=haut
LOT=pieces T=600 ./gui.sh $PWD/sealed_body_assembly.py      # colours of HEMY v2.1. Then LOT=se, and LOT=haut
python3 properties.py                             # last, with FreeCAD closed: the licence, and "never built" where it is true
```

- One group only: `SE=frame ./fc.sh $PWD/monter.py`. One complete file: `HAUT=v20`, `kits` or `base` with `monter.py`, `ONLY=v21` or `all` (on the Polar Base) with `sealed_body_assembly.py`.
- After a change in a part, make its group again: the joints use its edges.
- The lines of the tree are `App::Part`. With simple folders, FreeCAD 26.3 counts their parts twice in a STEP export.

## Parts

| Script | What it does |
|---|---|
| `extract.py`, `extract_all.sh` | Read the Onshape model of v2.0 (read only) into `json/`. The key stays in `~/.config/hemy/onshape.env`, never in the project |
| `parts.py`, `build.py`, `run.sh` | Make the parts of v2.0. Example: `OUTDIR=/tmp/try ./run.sh dove gps`. Without `OUTDIR`, the files of `parts/` are replaced |
| `pulley.py` | The pulley with 70 teeth, drawn from the GT2 profile |
| `changes.py` | What changed on A01, A02, A11 and A12 after the Onshape model. `parts.py` and `pulley.py` call it. `PIECES=A01,A12` puts the changes into the saved parts and writes their STEP files |
| `kitlib.py` | A small language to write a part with sketches and features |
| `kit_power.py`, `kit_saddle.py`, `kit_homing.py` | The made parts of the kits. `PIECE=<name>` limits to one |
| `sealed_body.py` | The case of HEMY v2.1. Its other parts: `sealed_body_saddle.py`, `_flange`, `_wifi`, `_counterweight` |
| `sealed_body_connectors.py`, `sealed_body_cables.py` | The connectors and the cables of HEMY v2.1, from `json/cables-v2.1.json` |
| `sealed_body_drawings.py`, `sealed_body_counterweight_drawing.py`, `sealed_body_quote.py` | Its PDF drawings, and the folder to ask for a price |
| `kit_drawings.py` | The PDF drawings of PW-01 and SD-01, from their published STEP files. In plain Python, with `build123d`: see the top of the file |
| `polar_base.py`, `polar_base_box.py` | The made parts of the Polar Base, hood included, then its electronics: box, cover, board and home sensors |
| `verify.py` | Compares a part of v2.0 with its published STEP file |
| `check.py` | Changes each main dimension, then puts it back |
| `stl.py` | STL files of the printed parts of the mount and the kits, laid on the bed |
| `thumbnails.py` | In a window: the small pictures of the order pages |
| `api.py`, `dump.py`, `trees.py`, `notes.py` | Helpers: read Onshape, sum up a part, list its features, sum up the build logs |

Each part of a kit or of the Polar Base is compared with its published STEP file when it is made.

## Assemblies

| Script | What it does |
|---|---|
| `commerce.py` | Libraries of bought parts. They need the STEP files cut by `step_decoupe.py`, in `$HEMY_STEP`. `ONLY=molette,molette32` makes only these two knobs again, without any STEP file |
| `polar_base_export.py`, `polar_base_library.py` | Polar Base: its bought parts, and the place of every part, from its Python model in `polar-base/cad` |
| `cables.py` | Makes the cables from `json/cables.json`. **It replaces the paths that you moved by hand in FreeCAD** |
| `monter.py` | Makes a group or a complete file |
| `couleurs.py`, `noms.py` | In a window: colours, clear names of the features, icons of the joints |
| `images_asm.py`, `images.py` | In a window: pictures |
| `observing_set.py` | A tripod, a telescope and a camera, only to see the room they need |
| `cable-paths/` | Drafts: they looked for free ways for the cables and measured the gaps |
| `saddle-strength/` | Strength of the clamps of the saddle, v2.0 and Saddle kit: `geo.py` with FreeCAD, then `maille.sh v22 1.6`, then `cont.py v22 1.6 1700 0 losmandy .1 .2`. Working files in `$HEMY_CALCUL` |

## Checks

| Command | What it proves |
|---|---|
| `HAUT=kits QUOI=axes ./fc.sh $PWD/controle.py` | Both axes turn, their limits work, and each line of the tree stays with its body |
| `HAUT=kits QUOI=collisions ./fc.sh $PWD/controle.py` | No part goes into another one |
| `HAUT=base HEMY_BASE=/tmp/base ./fc.sh $PWD/polar_base_check.py` | At several latitudes and azimuths, every part of the Polar Base is where its Python model puts it. The rods, the motors and the limits of `Settings` are right |
| `CHECK=places T=300 ./fc.sh $PWD/sealed_body_assembly.py` | HEMY v2.1: every part is at its place. Also `CHECK=base`, `axes`, `step`, and `settings` with `HEMY_BASE` for the mount on the base |

The positions and the formulas of `Settings` are in `monture.py`: `pose27`, `CALCUL27`, `EXPR27`, `VU27`.

## After a change of the Polar Base

Its dimensions are in `polar-base/cad/params.py`, `motors.py`, `electronics_box.py`, `sensors.py` and `hood.py`, and the order files come from there. **FreeCAD does not read all of them by itself:** change `polar_base.py` too, and `pose27` and `CALCUL27` in `monture.py` if an axis moves. Then:

```bash
python3.12 polar_base_export.py /tmp/base                              # needs build123d 0.13.0
REF=/tmp/base ./fc.sh $PWD/polar_base.py                               # says which part is not the same
./fc.sh $PWD/polar_base_box.py                                         # electronics: box, cover, board and home sensors
HEMY_BASE=/tmp/base ./fc.sh $PWD/polar_base_library.py
```

Then the groups `q1` to `qm7`, the file `base`, the two files of HEMY v2.1, the colours and the licence, as above. Last, the check of the table.

## Old numbers inside the scripts

Some short names still use the two digits of the first kit numbers: 21 = Power, 22 = Saddle, 23 = Quiet, 25 = Homing, 26 = counterweight of v2.1, 27 = Polar Base. As the name of a complete file, `v21` is HEMY v2.1. Many variables have French names.

## PDF in pictures

`how-it-works/` writes [How it works](../../hemy-v2.0/how-it-works.pdf) and the pictures of the kits: see [its page](how-it-works/README.md).
