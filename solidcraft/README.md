# HEMY in SolidCraft

The whole mount, its five kits and the Polar Base Light as native [SolidCraft](https://github.com/tangency-labs/solidcraft) models: parts with their sketches, dimensions and features, and assemblies whose axes turn. Made with SolidCraft 0.75.0. All the names are in English, and they are the same as in FreeCAD.

This folder lives next to the [FreeCAD one](../freecad/README.md) and does not replace it. **Nothing links the two: a part changed here does not change in FreeCAD, and the other way round.** You do not need this folder to build a mount. To order parts, use the [order pages](../mount/order/README.md).

## Which file to open

| File | What it shows | Built? |
|---|---|---|
| `HEMY v2.0 mount.scasm` | The mount, and nothing else | **Yes** |
| `HEMY v2.0 mount with the 5 kits - NOT BUILT.scasm` | The mount with the five [upgrade kits](../upgrades/README.md) | No |
| `HEMY v2.1 - NOT BUILT.scasm` | HEMY v2.1: the mount in its sealed metal body with all the kits, on its Vixen plate, with its cables and their plugs, and the counterweight. To see the inside, click on the eye of the two lines `v2.1 - door` | No |
| `HEMY v2.1 on the Polar Base Light - NOT BUILT.scasm` | The same mount on the Polar Base Light with its motors, at latitude 48°, with the controller ERB V2.0 in its box, the cable of the mount and the leads of both motors | No |
| `HEMY v2.1 with tripod and telescope - NOT BUILT.scasm` | The same again, on a ZWO TC40 tripod with its pier extension, with an Esprit 100ED, camera, StellarMate Pro, guide scope, heaters and cables. Only to see the room needed: these are simple shapes, not parts of HEMY | No |
| `HEMY v2.0 in the sealed body - NOT BUILT.scasm` | The first sealed body, before v2.1. Kept as it was, with its own parts in `parts/sealed-body/` | No |
| `HEMY Polar Base Light - NOT BUILT.scasm` | The [Polar Base Light](../upgrades/polar-base-light/README.md) alone, with its motors, at latitude 48° | No |
| `HEMY v2.0 mount with the 5 kits, on the Polar Base Light - NOT BUILT.scasm` | Everything together | No |

Keep the whole folder together, and do not move a file inside it: the assemblies look for their parts at their place. The first opening is slower than the next ones, because SolidCraft reads every part again.

## It works like SolidWorks

| File | What it is |
|---|---|
| `.scprt` | A part |
| `.scasm` | An assembly. It holds links to the parts, not copies |

- One line of the tree = one product, and what it turns with: `Mount v2.0 - foot (fixed)`, `- body (turns in RA)`, `- saddle (turns in DEC)`, then the lines of the kits. Each line is a rigid sub-assembly with a file of its own.
- **To turn the axes:** an assembly opens in Assemble Mode (if not, use Assemble > Start). Drag a main frame (RA) or the saddle (DEC) with the mouse. RA stops at -105° and +90°, like the firmware. The button Cancel puts everything back at the home position.
- **To change a part:** open its file in `parts/`. The main sizes are parameters with a name (`thickness`, `bore`, `screw_spacing`...). The other dimensions are in the sketches. Save the part, then open the assembly again.
- The yellow triangles in the history come from a few bought parts whose files are not perfect. They change nothing for the assembly.
- When the mouse first goes over the foot or the saddle, the window may freeze for about ten seconds, once: SolidCraft works out the edges of the reducer.
- The colours and the numbers are those of the [FreeCAD page](../freecad/README.md#names-numbers-and-colours).

## Differences from the FreeCAD models

Every part was compared with FreeCAD after each feature, and every assembly part by part: the same 245, 332, 124 and 453 parts, at the same places. What differs:

- **HEMY v2.1:** 372 parts alone and 509 on the base, at the same places as in FreeCAD. The 20 made parts have their sketches and features, in `parts/hemy-v2.1/`, with the volume of FreeCAD. The cables turn with the mount, the saddle or the foot, but the wires in the shafts do not twist. Each wire has a path that you can edit, within 0.15 mm of the FreeCAD one. The plugs at its ends are plain solids: they do not follow the path.
- **Controller box ERB:** `PL-P17` and `PL-P18` are plain solids here and in FreeCAD. They are drawn in `upgrades/polar-base-light/cad/controller_box_erb.py`.
- **First sealed body:** every part has the same volume as in FreeCAD, and the 640 solids are at the same places. The cables are not drawn. The connectors, the vent and the bent plugs have simple shapes with estimated depths. The reducers, one belt and a few chips of the main board are the parts that SolidCraft measures badly, as in the other files.
- **Polar Base Light: it does not move here.** It is drawn at latitude 48° and azimuth 0. To set another latitude, use FreeCAD. The rods 91 and 111 have their files in `assemblies/polar-base-light/`.
- `A10 Saddle clamp`: the fillet R2.1 comes before the 0.5 mm chamfer, because SolidCraft refuses the other order. Two short edges stay sharp. The volume is the same within 0.01 %.
- `C10 Corner cube M4` and `PW-09 Wire guard`: where three chamfers meet, FreeCAD cuts a small triangle and SolidCraft makes a point.
- `A08 Motor support`: its first sketch can still move in two ways, as in FreeCAD.
- The engraved letters are outlines that do not move. To change a text, delete its sketch and use the Text tool.
- The bought parts are plain solids, without features. SolidCraft cannot measure one very small component of the main board PCB01.
- The cables are drawn again with a path of their own, up to 0.7 mm away from the FreeCAD ones. To move a wire, edit its sketch `Path`. Four wires have one or two points less, because the bend was too sharp. `PW Flange wires` is a plain solid.
- The masses are right for the parts made for HEMY, the screws and the spacers only. The other bought parts have no material.
- Everything in [Differences from the real mount](../freecad/README.md#differences-from-the-real-mount) is true here too.

## The folders

| Folder | Contents |
|---|---|
| `parts/` | One file per part, one folder per product. `bought/` = screws, bearings, motors, boards. `cables/` = all the cables |
| `assemblies/` | The sub-assemblies, one folder per product. The files above put them together |
| `tools/` | The [Python scripts](tools/README.md) that made all this from FreeCAD. You do not need them to open or change a model |
