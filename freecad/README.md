# HEMY in FreeCAD

The whole mount, its five kits and the Polar Base Light as native [FreeCAD](https://www.freecad.org/) models: parts with their sketches and features, and assemblies whose axes turn. Made with FreeCAD 26.3. All the names are in English.

You do not need this folder to build a mount. **To order parts, use the [order pages](../mount/order/README.md).**

## Which file to open

| File | What it shows | Built? |
|---|---|---|
| `HEMY v2.0 mount.FCStd` | The mount, and nothing else | **Yes** |
| `HEMY v2.0 mount with the 5 kits - NOT BUILT.FCStd` | The mount with the five [upgrade kits](../upgrades/README.md) | No |
| `HEMY Polar Base Light - NOT BUILT.FCStd` | The [Polar Base Light](../upgrades/polar-base-light/README.md) alone, with its motors | No |
| `HEMY v2.0 mount with the 5 kits, on the Polar Base Light - NOT BUILT.FCStd` | The mount, the five kits and the base | No |
| `HEMY v2.0 mount with the Weather kit - NOT BUILT.FCStd` | The mount under the white hood of the [Weather kit](../upgrades/weather/README.md), a study | No |
| `HEMY v2.0 in the sealed body - NOT BUILT.FCStd` | The mount in the closed metal case of the [sealed body](../upgrades/sealed-body/README.md), a study, with the saddle and the 12 V inlet of the Saddle and Power kits | No |

The first, large Polar Base is in the Git branch `polar-base`.

<img src="pictures/two-files.png" width="560" alt="The first two files: the mount v2.0, built, and the mount with the five kits in colour, not built">

1. Download the whole project, or the whole `freecad` folder. Do not move a file inside it: the assemblies look for their parts at their place.
2. Open one of the six files.
3. For a short tree, use the menu View > Tree view actions > Single document. If not, FreeCAD also lists every part file that it opened.

No FreeCAD? See [how the mount works](../mount/how-it-works.md), or the [3D model in your browser](https://cad.onshape.com/documents/5bb7abe94ccc1dfccd880b05/w/c4dcfbc560d188dfaca97350/e/5198383ed1b9d7f502f35102?renderMode=0&uiState=6808b73883ed3655f234ab55) (Onshape, v2.0).

## The tree

**One line = one product, and what it turns with.** So the mount and its upgrades never share a line.

Only the lines `Mount v2.0` show something that exists: nobody has built the kits.

| Lines | What they are |
|---|---|
| `Mount v2.0 - foot`, `- body`, `- saddle` | The mount. The foot does not move, the body turns in RA, the saddle turns in DEC |
| `Power kit - ...`, `Saddle kit - ...`, `Quiet kit - ...`, `Homing kit - ...`, `Counterweight kit` | One or more lines per kit, each with what it turns with |
| `Weather kit - ...` | Only in the file with the Weather kit |
| `Sealed body - ...` | Only in the file with the sealed body. To see the inside, click the eye of a door |
| `Polar Base Light`, `Polar Base Light - motors (option)` | The base between the tripod and the mount |

- Click the eye of a line to hide or show all of it.
- A line `foot, parts that stay` or `saddle, parts that stay` holds the parts of v2.0 that you keep when a kit replaces the others.
- The column Description says what each group does. It is hidden at first: right-click in the tree, then Show Description.

## Turn the axes

| You want | Do this |
|---|---|
| To turn RA or DEC with the mouse | Double-click the assembly in the tree, then drag the saddle (DEC) or a main frame (RA). RA stops at -105° and +90°, like the firmware |
| To set the Polar Base Light | Click `Settings` at the top of the tree. In the Data tab, type `Latitude` (30.5 to 60.5°) or `Azimuth` (-6 to +6°, + = toward the east). In the file with the mount, also `RA` and `DEC` |
| To see the base without its motors | In `Settings`, set `Motors` to false |
| To go back to the start position | Close without saving |
| To see inside | Hide `A05 Top plate`, `A03 Lateral plate A` or `A06 Bottom plate` |

In the two files with the Polar Base Light, the mouse moves nothing: FreeCAD cannot drag a closed loop. Use `Settings`. Then the two wheels turn by the right number of turns, and the file shows the right threaded rod (91, 104 or 111) and only the motors that may stay at this latitude.

## Names, numbers and colours

A part has one name everywhere: its number, then what it is. `A09 Saddle` is the name in the tree, of the FreeCAD file, of the STEP file, of the drawing and on the order page.

| Number | Parts | Colour |
|---|---|---|
| `A..` | Machined parts of the mount | main frames grey-blue, plates light grey, moving parts dark grey |
| `B..` | 3D printed parts of the mount | sand |
| `C..`, `S..`, `PCB..` | Bought parts, screws, boards of the mount | their real colour |
| `PW-..` | Power kit | red |
| `SD-..` | Saddle kit | blue |
| `QT` | Quiet kit | green |
| `HM-..` | Homing kit | purple |
| `CW-..` | Counterweight kit | yellow |
| `WX-..` | Weather kit, a study: only in its own complete file | white |
| `SB-..` | Sealed body, a study: only in its own complete file. `SB` without a number = bought part | natural aluminium, 3D prints sand, seals red |
| `PL-..` | Polar Base Light: `B` machined, `P` printed, `H` bought, `K` bought for the motors | turquoise, bought parts in their real colour |

For the kits, dark = metal and light = 3D printed. A bought part of a kit has the letters of the kit and no number.

## Change a part

1. Open its file in `parts/`.
2. Double-click `Dimensions` for the main sizes, or a sketch.
3. Save the part. Go back to the assembly and recompute it (the blue arrows).

After a change that you want to publish, the STEP file and the drawing must change too: see [how to contribute](../CONTRIBUTING.md).

## The cables

- They are in `parts/cables/`. Each wire has a path, a section and a sweep. To move a wire, show its `Path`, double-click it, then drag its points.
- They are drawn at the start position, without slack. **To cut a real cable, take the lengths of the guides, not of this model.**
- The cables of the DEC axis are cut in the middle of the shaft: one end turns with the saddle, the other stays in the body. Both ends meet at the start position only.
- Chosen for the drawing, to be checked on a real mount: the way of the Wi-Fi cable, of the GPS cable and of the 12 V cable of v2.0 below the board, the order of the pins on the back of PCB07, and the diameter of the USB cable of v2.0 (3.8 mm).

## Differences from the real mount

- **Three sorts of screws are drawn as in the first Onshape drawing.** The [shopping list](../mount/order/4-shopping.md) is right: 9 screws M3x30 in the saddle (11 are drawn), M4x10 with a 0.8 mm washer on main frame A (M4x8 is drawn), M5x12 under the Vixen plate (M5x10 is drawn).
- The DEC motor is turned by 3.97° compared with Onshape. With the Onshape drawing, the belt would be 168.3 mm long, and the real one is 166 mm.
- The springs C22 are drawn compressed. Their number of turns and their wire are assumed.
- The socket H1 drawn on the main board is an old model. The cables of the home sensors go to the real pads.
- Not drawn: the plug of IN1, the sleeves and small ties of the brake wires, the wires of the option PCB08, and the parts of the main board below 1.5 mm³.
- The engraved letters of the kits are in Arial, and differ a little from those of the STEP files.
- Polar Base Light: the wheels, the brackets and the motors are simplified, as in its STEP file. The two threads M5 of PL-B05 for the altitude motor are drawn, and you make them at home. The springs of the azimuth screw keep their length: on the real base they move by 0.03 mm.
- Sealed body: the cables, the sealant and the grease are not drawn. Its connectors have simple shapes, and their depth is an estimate.
- Polar Base Light, not drawn: the tripod, the controller board, its switch and all cables. The place of the controller box is only an example.

## The folders

| Folder | Contents |
|---|---|
| `parts/` | One file per part, one folder per product. `bought/` = screws, bearings, motors, boards. `cables/` = all the cables |
| `assemblies/` | The groups of parts, one folder per product. The complete files above put them together |
| `pictures/` | The pictures of this page |
| `tools/` | The [Python scripts](tools/README.md) that make all this. You do not need them to open or change a model |
