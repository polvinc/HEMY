# HEMY in FreeCAD

*[Home](../README.md) · [HEMY v2.1](../hemy-v2.1/README.md) · [Polar Base](../polar-base/README.md) · [The same in SolidCraft](../solidcraft/README.md)*

All of HEMY as native [FreeCAD](https://www.freecad.org/) models: parts with their sketches and features, and assemblies whose axes turn. Made with FreeCAD 26.3.

You do not need this folder to build a mount. It is for looking inside, measuring and changing.

## Which file to open

| File | What it shows |
|---|---|
| `HEMY v2.1 - NOT BUILT.FCStd` | [HEMY v2.1](../hemy-v2.1/README.md) with its cables and its counterweight |
| `HEMY v2.1 on the Polar Base - NOT BUILT.FCStd` | the same on the base, with its motors and their hood |
| `HEMY Polar Base - NOT BUILT.FCStd` | the [Polar Base](../polar-base/README.md) alone |
| `HEMY v2.0 mount.FCStd` | the mount of 2025. **This one is built** |
| `HEMY v2.0 mount with the kits - NOT BUILT.FCStd` | the same with the four [upgrades](../upgrades/README.md): Quiet, Power, Saddle, Homing |

1. Download the whole project, or the whole `freecad` folder. Do not move a file inside it: the assemblies look for their parts at their place.
2. Open one of the five files.
3. For a short tree: View > Tree view actions > Single document.

**To see the inside of HEMY v2.1,** click the eye of the two lines `v2.1 - door`. On v2.0, hide `A05 Top plate` and `A03 Lateral plate A`.

## Move it

| You want | Do this |
|---|---|
| To turn RA or DEC with the mouse | Double-click the assembly in the tree, then drag the body (RA) or the saddle (DEC). RA stops at -105° and +90°, like the firmware |
| To set the Polar Base | Click `Settings` at the top of the tree. In the Data tab, type `Latitude` (30.5 to 60.5°) or `Azimuth` (-6 to +6°, + = east). With the mount, also `RA` and `DEC` |
| To see the base without its motors | In `Settings`, set `Motors` to false |
| To go back to the start | Close without saving |

In the two files with the base, the mouse moves nothing: use `Settings`. The wheels turn by the right number of turns, and the right threaded rod is shown (104, 91 or 111).

## Names and colours

One line of the tree = one product, and what it turns with. A part has one name everywhere: its number, then what it is, as on the order pages.

| Number | Parts | Colour |
|---|---|---|
| `SB-..` | HEMY v2.1. `SB` without a number = bought part | dark grey, red rear plate, natural doors |
| `PL-..` | Polar Base: `B` machined, `P` printed, `H` `K` `E` bought | turquoise |
| `A..`, `B..`, `C..`, `S..`, `PCB..` | HEMY v2.0: machined, printed, bought, screws, boards | greys, sand, real colours |
| `PW-..`, `SD-..`, `QT`, `HM-..` | Power, Saddle, Quiet and Homing kits | red, blue, green, purple |

HEMY v2.1 also uses parts of v2.0 and of the kits: they keep their number.

## Change a part

1. Open its file in `parts/`.
2. Double-click `Dimensions` for the main sizes, or a sketch.
3. Save it, go back to the assembly and recompute (the blue arrows).

To publish the change, see [how to contribute](../CONTRIBUTING.md).

## What differs from a real mount

- **Cables** are drawn at the start position, without slack. Cut a real cable to the length of the guides, never of this model.
- The cables that bend with the latitude are drawn for 48° only, and hidden at the others.
- **12 V of the Polar Base, v2.1:** the wire that brings it back from the power board to the fuse under the mount is not drawn. That fuse is a 2 A one, in the tree it is still called `SB Fuse MINI 3 A`.
- Plugs, push button and Wi-Fi module of v2.1 are simple shapes with the sizes of the data sheets. The sealant and most cable ties are not drawn.
- **On v2.0, three sorts of screws are not the right ones.** The [shopping list](../hemy-v2.0/order/4-shopping.md) is right: 9 screws M3x30 in the saddle (11 drawn), M4x10 with a 0.8 mm washer on main frame A (M4x8 drawn), M5x12 under the Vixen plate (M5x10 drawn).

## The folders

| Folder | Contents |
|---|---|
| `parts/` | One file per part, one folder per product. HEMY v2.1 is in `sealed-body/` |
| `assemblies/` | The groups of parts. The five files put them together |
| `tools/` | The [Python scripts](tools/README.md) that make all this |
