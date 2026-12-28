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

- One group only: `SE=frame ./fc.sh $PWD/monter.py`. One complete file: `HAUT=v20`, `kits`, `light` (Polar Base Light) or `all`.
- After a change in a part, make its group again: the joints use its edges.
- The lines of the tree are `App::Part`. With simple folders, FreeCAD 26.3 counts their parts twice in a STEP export.

## Parts

| Script | What it does |
|---|---|
| `extract.py`, `extract_all.sh` | Read the Onshape model of v2.0 (read only) into `json/`. The key stays in `~/.config/hemy/onshape.env`, never in the project |
| `parts.py`, `build.py`, `run.sh` | Make the parts of v2.0. Example: `OUTDIR=/tmp/try ./run.sh dove gps`. Without `OUTDIR`, the files of `parts/` are replaced |
| `pulley.py` | The pulley with 70 teeth, drawn from the GT2 profile |
| `kitlib.py` | A small language to write a part with sketches and features |
| `kit_power.py`, `kit_saddle.py`, `kit_homing.py`, `kit_counterweight.py` | The 25 parts of the kits. `PIECE=<name>` limits to one |
| `kit_drawings.py` | The PDF drawings of PW-01 and SD-01, from their published STEP files. In plain Python, with `build123d`: see the top of the file |
| `base_light.py` | The 11 made parts of the Polar Base Light |
| `verify.py` | Compares a part of v2.0 with its published STEP file |
| `check.py` | Changes each main dimension, then puts it back |
| `stl.py` | STL files of the printed parts of the mount and the kits, laid on the bed |
| `thumbnails.py` | In a window: the small pictures of the order pages |
| `api.py`, `dump.py`, `trees.py`, `notes.py` | Helpers: read Onshape, sum up a part, list its features, sum up the build logs |

Each part of a kit or of the Polar Base Light is compared with its published STEP file when it is made.

## Assemblies

| Script | What it does |
|---|---|
| `commerce.py` | Libraries of bought parts. They need the STEP files cut by `step_decoupe.py`, in `$HEMY_STEP` |
| `base_light_export.py`, `base_light_library.py` | Polar Base Light: its bought parts, and the place of every part, from its Python model in `upgrades/polar-base-light/cad` |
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
| `HAUT=light HEMY_LIGHT=/tmp/light ./fc.sh $PWD/base_light_check.py` | At 8 latitudes and azimuths, every part of the Polar Base Light is where its Python model puts it. The rods, the motors and the limits of `Settings` are right. `HAUT=all`: the mount follows |

The positions and the formulas of `Settings` are in `monture.py`: `pose27`, `CALCUL27`, `EXPR27`, `VU27`.

## After a change of the Polar Base Light

Its dimensions are in `upgrades/polar-base-light/cad/params.py`, and the order files come from there. **FreeCAD does not read them by itself:** change `base_light.py` too, and `pose27` and `CALCUL27` in `monture.py` if an axis moves. Then:

```bash
python3.12 base_light_export.py /tmp/light                             # needs build123d 0.13.0
REF=/tmp/light ./fc.sh $PWD/base_light.py                              # says which part is not the same
HEMY_LIGHT=/tmp/light ./fc.sh $PWD/base_light_library.py
```

Then the groups `q1` to `qm3`, the files `light` and `all`, the colours and the licence, as above. Last, the check of the table.

## Old numbers inside the scripts

Before December 2026 the kits had numbers, v2.1 to v2.6. Some short names still use the last two digits: 21 = Power, 22 = Saddle, 23 = Quiet, 24 = the large Polar Base (now in the Git branch `polar-base`), 25 = Homing, 26 = Counterweight, 27 = Polar Base Light. Many variables have French names.

## PDF files

`how-it-works/` writes [How it works](../../mount/how-it-works.pdf) and [Upgrades in pictures](../../upgrades/upgrades-in-pictures.pdf): see [its page](how-it-works/README.md).
