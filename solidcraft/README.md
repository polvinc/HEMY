# HEMY in SolidCraft

*[Home](../README.md) · [HEMY v2.1](../hemy-v2.1/README.md) · [Polar Base](../polar-base/README.md) · [The same in FreeCAD](../freecad/README.md)*

All of HEMY as native [SolidCraft](https://github.com/tangency-labs/solidcraft) models: parts with their sketches, dimensions and features, and assemblies whose axes turn. It works like SolidWorks. Made with SolidCraft 0.75 and 0.76.

You do not need this folder to build a mount. **Nothing links it to the [FreeCAD models](../freecad/README.md):** a part changed here does not change there.

## Which file to open

| File | What it shows |
|---|---|
| `HEMY v2.1 - NOT BUILT.scasm` | [HEMY v2.1](../hemy-v2.1/README.md) with its cables and its counterweight |
| `HEMY v2.1 on the Polar Base - NOT BUILT.scasm` | the same on the Polar Base. **Altitude, azimuth, RA and DEC all move** |
| `HEMY v2.1 with tripod and telescope - NOT BUILT.scasm` | the same with a tripod, a telescope and its equipment, as simple shapes, to see the room they need |
| `HEMY Polar Base - NOT BUILT.scasm` | the [Polar Base](../polar-base/README.md) alone, with its two movements |
| `HEMY v2.0 mount.scasm` | the mount of 2025. **This one is built** |
| `HEMY v2.0 mount with the kits - NOT BUILT.scasm` | the same with the [upgrades](../upgrades/README.md) Quiet, Power, Saddle and Homing |

Keep the whole folder together: the assemblies (`.scasm`) look for their parts (`.scprt`) at their place. The first opening is slow.

## Move it, change it

- **To see the inside of HEMY v2.1,** click the eye of the two lines `v2.1 - door`.
- **To see the [clear doors](../hemy-v2.1/buy.md#clear-doors),** an option: hide these two lines, then show the line `v2.1 - clear doors, option`.
- **To turn the axes,** drag the body (RA) or the saddle (DEC) in Assemble Mode. RA stops at -105° and +90°, like the firmware. **Cancel** puts everything back.
- **To move the Polar Base,** first hide the two lines `drawn at 48 deg`: the cables do not bend. Then, in Assemble Mode, drag the tilt plate (altitude) or a cheek (azimuth). For an exact angle, type it in the joint `Latitude` (30.5 to 60.5) or `Azimuth` (-6.5 to +6.5, + = east). The yoke, the rod, the screw and its nut follow, each on its own pivot. Wheels, pulleys and belts do not turn.
- **The rod 104 is drawn: it is for 36.1 to 52.5° of latitude.** Below or above, show the line `rod 111` or `rod 91`.
- **To see the motors,** click the eye of the line `Polar Base - motor hood`.
- **To change a part,** open its file in `parts/`. The main sizes are parameters with a name (`thickness`, `bore`...), the others are in the sketches. Save it, then open the assembly again.
- To move a wire, edit its sketch `Path`.

Numbers and colours: as [in FreeCAD](../freecad/README.md#names-and-colours).

## What differs from FreeCAD

The made parts were compared with FreeCAD after each feature: same volumes, same places. A few details:

- Bought parts and the electronics of the base are plain solids, without features. The hood of the motors has its features. The masses are right for the parts made for HEMY, the screws and the spacers only.
- Cables follow a path of their own, at most 0.7 mm away from the FreeCAD one. They do not twist in the shafts.
- Engraved letters are outlines: to change a text, delete its sketch and use the Text tool.
- `A10 Saddle clamp`: two short edges stay sharp.

What differs [from a real mount](../freecad/README.md#what-differs-from-a-real-mount) is the same in both.

## The folders

| Folder | Contents |
|---|---|
| `parts/` | One file per part, one folder per product |
| `assemblies/` | The groups of parts. The files above put them together |
| `tools/` | The [scripts](tools/README.md) that made all this from FreeCAD |
