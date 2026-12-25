# HEMY in FreeCAD

*[En français, plus complet](../archive/french-guides-2026-12/freecad/LISEZ-MOI.md)*

The whole mount, the Polar Base and the kits, as native FreeCAD models: parts with their sketches and features, and assemblies whose axes turn. **The names in the files are in French.** Made with FreeCAD 26.3.

> [!IMPORTANT]
> The mount v2.0 has been built. The Polar Base and the kits are calculated, but not built or tested yet.

## Open this

| File | What it is |
|---|---|
| `HEMY - Monture v2.0.FCStd` | The mount |
| `HEMY - Monture v2.0 + 5 kits.FCStd` | The mount with the five kits, on its Vixen plate |
| `HEMY - Monture v2.0 + 5 kits + base polaire.FCStd` | The same, on the Polar Base |
| `HEMY - Base polaire.FCStd` | The Polar Base alone |

Download the whole `freecad` folder, and do not move files inside it: the assemblies look for their parts at their place.

- **One file at a time in the tree:** menu View > Tree view actions > Single document. If not, FreeCAD also lists every part file that it opened.
- **No FreeCAD?** [`pdf/HEMY - Comprendre la monture.pdf`](../archive/french-guides-2026-12/freecad/HEMY%20-%20Comprendre%20la%20monture.pdf) shows in 10 pages of pictures, in French, how the mount, its base and its kits work.
- **To order a part,** take the STEP file and the published drawing from [`mount/`](../mount/README.md), [`polar-base/`](../upgrades/polar-base/README.md) or the folder of the [kit](../upgrades/README.md).

## The folders

| Folder | Contents |
|---|---|
| `parts/` | One file per part: `mount`, `polar-base`, one folder per kit, `bought` (screws, bearings, motors, boards) and `cables` |
| `assemblies/` | The groups of parts that the four files above put together |
| `pdf/` | The short explanation in pictures |
| `pictures/` | Pictures of the parts and of the assemblies |
| `tools/` | The Python scripts that make all this. You do not need them to open or change a model |

The kits have their French names in these files:

| In the files | Kit | Numbers of its parts |
|---|---|---|
| Alimentation | [Power kit](../upgrades/power/README.md) | `PW-..` |
| Platine | [Saddle kit](../upgrades/saddle/README.md) | `SD-..` |
| Silence | [Quiet kit](../upgrades/quiet/README.md) | `QT` |
| Home | [Homing kit](../upgrades/homing/README.md) | `HM-..` |
| Contrepoids | [Counterweight kit](../upgrades/counterweight/README.md) | `CW-..` |
| Base polaire | [Polar Base](../upgrades/polar-base/README.md) | `PB-..` |

## The names

A part has one name: its number, then what it is, such as `PW-01 Bride d'accouplement`. It is the same in the tree and for its file, but file names have no accents.

- Parts of the mount keep the numbers of the [parts list](../mount/parts-list.md): `A..` machined, `B..` printed, `C..` bought, `PCB..` boards, `S..` screws.
- A bought part of a kit has the letters of the kit and no number: `PW Fusible F3`.
- A group of parts that belongs to a kit says so at the end: `Platine [kit Platine]`.
- The English name of each part, the one of its STEP file, is in [`tools/codes.py`](tools/codes.py).
