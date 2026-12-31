[Home](../../README.md) · [All upgrades](../README.md) · **Saddle kit** · [Buy](buy.md) · [Build](build.md) · [Use](use.md) · *[En français](README.fr.md)*

# Saddle kit: 12 V and USB-C beside the telescope

The saddle is the part that holds your telescope on the mount. This new one takes the place of the saddle of your HEMY v2.0. Camera, dew heater and computer plug in right beside the telescope, with short cables.

> [!NOTE]
> <!-- same: state -->
> **Designed, drawn and checked in 3D. Nobody has built one yet:** please wait for the first prototype before you order parts. An idea, a remark? [Tell us](https://github.com/polvinc/HEMY/issues).

<img src="pictures/saddle.png" width="520" alt="The new saddle in 3D: two clamps with their knobs on the left, a stop plate at each end of the seat, the screws of the reducer in the middle, the drawer with its sockets and its engraved scale on the right, the cable tube behind">

*In green, on the drawer: two 12 V jacks, the USB-C socket and the XT60. Behind: the tube that protects the cables in the axis.*

## What it brings

- **Three 12 V outlets:** one XT60, a strong connector with two pins, and two 5.5 × 2.1 mm jacks, each with its own fuse.
- **A USB-C socket** in a drawer. It takes cables that lock with two screws.
- **Protected cables:** they run in a tube fixed to the saddle. On the v2.0 saddle, by calculation, they rub on a pulley.
- **Vixen and Losmandy bars,** as before. A bar is the rail under the telescope.
- **Two stops** that hold a Losmandy bar if the knobs come loose, with a screw under each end of the bar.
- **Easy balance:** a scale engraved on the drawer shows where the tube was last time.
- **Four M5 threads** for your accessories.

You keep your two clamps, their springs and their knobs.

## What it needs

| | |
|---|---|
| Your mount | a HEMY v2.0. No other kit |
| Best with | the [Power kit](../power/README.md), on the same day: up to three times more current, and you tie the wires only once |
| Opens the way to | the [Homing kit](../homing/README.md), which needs this saddle |
| Work | hard: you solder 12 V and USB wires. Some bench work, then about half a day on the mount with a second person (estimate) |
| Price | about 220 EUR, first guess, shipping and tax included |

## Figures

| Calculated | v2.0 saddle | New saddle |
|---|---|---|
| 12 V outlets | one jack | one XT60 and two jacks |
| Current, all outlets together | about 2.4 A | **5 A,** then 7.5 A after the [one-hour test](build.md#4-before-the-telescope). Without the Power kit: about 2.4 A |
| Current of one jack | about 2.4 A | 4 A |
| Screws on the reducer, the gearbox of the axis | 9 | 12 |
| Distance between the clamps | 60 mm | 72 mm |
| Length, height of the seat | 100 mm, 16 mm | 120 mm, 18 mm |
| Vixen bar | from 41 mm wide at the base | the same |
| Losmandy bar | from 71.5 mm wide | the same |
| Strength margin around the clamps, knobs at 2 N·m | – | 2.9 or more, 1.8 in the worst case (target: 2) |

## Limits

- <!-- same: supply-kits -->
  **With the Power or the Saddle kit: 11 to 15 V only.** The sockets of the saddle give the voltage of your supply: 19 V would go into your camera.
- **Payload: the kit does not change it.** 10.7 kg at most at 48° of latitude, 9.8 kg at 43°, telescope, camera and accessories together, until your own mount has passed the [brake test](../../hemy-v2.0/assembly.md#step-18-test-the-brake-without-a-telescope).
- **Tighten the knobs by hand only,** never with a tool.
- **Measure your bar first.** If a Vixen bar is thinner than 15 mm, keep the tube rings more than 60 mm away from the centre of the saddle.
- **USB: one computer at a time,** on the saddle or on the main board. An optional [link board](link-board.md) makes both sockets easier to share.

**Next:** [buy the parts](buy.md), [build it](build.md), [use it](use.md). To change the design: [boards](boards/README.md) and [FreeCAD](../../freecad/README.md).
