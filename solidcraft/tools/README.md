# How the SolidCraft models were made

The scripts read the FreeCAD models of [`freecad/`](../../freecad/README.md), without changing them, and write native SolidCraft files. They need macOS, FreeCAD 26.3, Python 3 and `solidcraft-cli`, which comes with SolidCraft. `W` is a work folder of your choice.

**They stop at a file that exists. With `FORCE=1` they write it again, and what was changed in SolidCraft is lost.**

| Step | Command | What it does |
|---|---|---|
| 1 | `./dump.sh W/dump` | Writes every FreeCAD part as JSON: sketches, constraints, dimensions, features, and the volume after each feature |
| 2 | `python3 convert.py W/dump [A09 ...]` | Builds the made parts and compares them with FreeCAD after each feature. `DRY=1` checks without saving |
| 3 | `./bought.sh W/bought v20,kits,base "PW SD HM QT PL"` | Writes the bought parts as STEP files, with the colour of every solid |
| 4 | `python3 bought.py W/bought [name ...]` | Makes the bought parts and draws the cables. Also writes `bought.json`, the list that the assemblies use |
| 5 | `python3 assemble.py v20`, then `kits`, `base`, `v21`, `v21base` in this order | Builds the sub-assemblies and a complete file. `python3 observing.py W assembly` then makes the file with the tripod and the telescope |
| 6 | `python3 compare.py places.json "../HEMY v2.0 mount.scasm"` | Compares the place of every part with FreeCAD. `fc_places.py` writes `places.json` |
| 7 | `python3 moves.py "../HEMY Polar Base - NOT BUILT.scasm"` | Turns the joints `Latitude` and `Azimuth` to eleven positions, without saving, and compares every line with the place calculated by `monture.py` |
| 8 | `python3 properties.py` | Checks the licence and the warning "never built" in every file |

- The positions, names and colours come from [`freecad/tools/monture.py`](../../freecad/tools/monture.py), the same description as for FreeCAD.
- **HEMY v2.1** has its own description, [`freecad/tools/sealed_body_assembly.py`](../../freecad/tools/sealed_body_assembly.py). `fc_sealed.py` writes it as `hemy-v2.1.json`, and `v21.sh` does all the steps: `./v21.sh W parts SB-10` after a change of a part, `./v21.sh W bought "SB Handle"` for a bought part or a cable, `./v21.sh W groups` when a part moves, comes or goes, then `./v21.sh W check`. Without a name, `parts` and `bought` make everything again. `check` also lists the files of v2.1 that nothing uses any more. It writes only the files of v2.1, never those of the mount v2.0, of the kits or of the base, unless you name one of their parts (`HM-01`). Close the files of v2.1 in SolidCraft first: the scripts leave an open file alone.
- The FreeCAD folder `sealed-body` holds HEMY v2.1. Here its parts go in `parts/hemy-v2.1`.
- The paths of the v2.1 cables have a few points more than in FreeCAD: the two programs do not draw the same curve through the same points. `bought.py` adds a point where they would part by more than 0.05 mm.
- The parts that differ a little on purpose are in the table `KNOWN` of `convert.py`, each with the reason.
- `fc_*.py` run inside FreeCAD, through `freecad/tools/fc.sh`.

## To read changes in Git

The files are ZIP archives. `.gitattributes` tells Git to show them as text. Once per computer:

```bash
git config --global diff.solidcraft.textconv "solidcraft-cli textconv"
```
