# How the SolidCraft models were made

The scripts read the FreeCAD models of [`freecad/`](../../freecad/README.md), without changing them, and write native SolidCraft files. They need macOS, FreeCAD 26.3, Python 3 and `solidcraft-cli`, which comes with SolidCraft. `W` is a work folder of your choice.

**They stop at a file that exists. With `FORCE=1` they write it again, and what was changed in SolidCraft is lost.**

| Step | Command | What it does |
|---|---|---|
| 1 | `./dump.sh W/dump` | Writes every FreeCAD part as JSON: sketches, constraints, dimensions, features, and the volume after each feature |
| 2 | `python3 convert.py W/dump [A09 ...]` | Builds the 54 parts and compares them with FreeCAD after each feature. `DRY=1` checks without saving |
| 3 | `./bought.sh W/bought v20,kits,light,all "PW SD HM CW PL QT"` | Writes the bought parts as STEP files, with the colour of every solid |
| 4 | `python3 bought.py W/bought [name ...]` | Makes the bought parts and draws the cables. Also writes `bought.json`, the list that the assemblies use |
| 5 | `python3 assemble.py v20` (or `kits`, `light`, `all`, `sealed`) | Builds the sub-assemblies and a complete file |
| 6 | `python3 compare.py places.json "../HEMY v2.0 mount.scasm"` | Compares the place of every part with FreeCAD. `fc_places.py` writes `places.json` |
| 7 | `python3 properties.py` | Checks the licence and the warning "never built" in every file |

- The positions, names and colours come from [`freecad/tools/monture.py`](../../freecad/tools/monture.py), the same description as for FreeCAD.
- The sealed body has its own description, [`freecad/tools/sealed_body_assembly.py`](../../freecad/tools/sealed_body_assembly.py). Before steps 4 and 5, `OUT=W/bought ../../freecad/tools/fc.sh $PWD/fc_sealed.py` writes it as `sealed.json`, with the bought parts of the body. For step 1, use `PARTS='sealed-body/*'` with `fc_dump.py`.
- The parts that differ a little on purpose are in the table `KNOWN` of `convert.py`, each with the reason.
- `fc_*.py` run inside FreeCAD, through `freecad/tools/fc.sh`.

## To read changes in Git

The files are ZIP archives. `.gitattributes` tells Git to show them as text. Once per computer:

```bash
git config --global diff.solidcraft.textconv "solidcraft-cli textconv"
```
