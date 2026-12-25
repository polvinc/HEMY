# HEMY in FreeCAD

*[En français, plus complet](LISEZ-MOI.md)*

The whole mount, the Polar Base and the kits, as native FreeCAD models: parts with their sketches and features, assemblies whose axes turn, and drawings. **The texts in the files are in French.** Made with FreeCAD 26.3.

> [!IMPORTANT]
> The mount v2.0 has been built. The Polar Base and the kits are calculated, but not built or tested yet.

## Open this

| File | What it is |
|---|---|
| `HEMY v2.0 - Monture complete.FCStd` | The mount |
| `HEMY v2.0 + kits - Monture complete.FCStd` | The mount with the five kits, on its Vixen plate |
| `HEMY v2.0 + kits + base polaire - Monture complete.FCStd` | The same, on the Polar Base |
| `HEMY Base polaire.FCStd` | The Polar Base alone |

Download the whole `freecad` folder, and do not move files inside it: the assemblies look for their parts at their place.

- **No FreeCAD?** The folder [`pdf/`](pdf) has every drawing and exploded view, ready to print. `HEMY - Comprendre la monture.pdf` explains how the mount, its base and its kits work, in 10 pages.
- **To order a part,** take the STEP file and the published drawing from [`mount/`](../mount/README.md), [`polar-base/`](../polar-base/README.md) or the folder of the [kit](../kits/README.md).

## The folders

| Folder | Contents |
|---|---|
| `parts/` | One file per part: `mount`, `polar-base`, one folder per kit, `bought` (screws, bearings, motors, boards) and `cables` |
| `assemblies/` | The groups of parts that the four files above put together |
| `drawings/` | One FreeCAD file and one PDF per drawing. `E`: exploded views, `G`: overall sizes, the others: one part each |
| `pdf/` | The drawings gathered in PDF files, one per kit, and one with everything |
| `pictures/` | Pictures of the parts and of the assemblies |
| `tools/` | The Python scripts that make all this. You do not need them to open or change a model |

The kits have their French names in these files:

| In the files | Kit | Drawing numbers |
|---|---|---|
| Alimentation | [Power kit](../kits/power/README.md) | HEMY-PW |
| Platine | [Saddle kit](../kits/saddle/README.md) | HEMY-SD |
| Silence | [Quiet kit](../kits/quiet/README.md) | HEMY-QT |
| Home | [Homing kit](../kits/homing/README.md) | HEMY-HM |
| Contrepoids | [Counterweight kit](../kits/counterweight/README.md) | HEMY-CW |
| Base polaire | [Polar Base](../polar-base/README.md) | HEMY-PB |

Drawings of the mount start with HEMY2.
