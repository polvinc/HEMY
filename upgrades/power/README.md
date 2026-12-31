[Home](../../README.md) · [All upgrades](../README.md) · **Power kit** · [Buy](buy.md) · [Build](build.md) · [Use](use.md) · *[En français](README.fr.md)*

# Power kit: one 12 V plug at the foot of the mount

The flange joins the RA axis, the one that follows the sky, to the plate on your tripod. This new one carries the 12 V plug. One cable feeds the mount and your equipment.

> [!NOTE]
> <!-- same: state -->
> **Designed, drawn and checked in 3D. Nobody has built one yet:** please wait for the first prototype before you order parts. An idea, a remark? [Tell us](https://github.com/polvinc/HEMY/issues).

<img src="pictures/base-flange.png" width="560" alt="The new flange seen from four sides: the yellow plug under its cover, the arm for the cable, the white fuse box with its blue cap, the cable tube in the centre">

*Red: the flange. Yellow: the plug. White and blue: the box of the inlet fuse. In the centre: the cable tube.*

## What it brings

- **One plug, XT60:** a strong connector with two pins, which goes in one way only. It sits on the part that does not turn: no cable winds round the tripod.
- **An arm for the cable:** a zip tie takes the pull, not the plug.
- **A fuse right behind the plug,** which you change from outside. Two more inside: one for the saddle, one for the mount.
- **Protection** against a reversed supply and against voltage peaks.
- **Up to three times more current at the saddle,** the part that holds the telescope, with the [Saddle kit](../saddle/README.md).
- **Wires in a fixed tube,** in the middle of a shaft that turns 100 times faster than the axis.
- **No hole to drill, nothing to solder on the main board.** You keep the old flange, and you can go back with a new 12 V lead.

<img src="pictures/fuse-board.png" width="480" alt="Inside of the open mount: the green fuse board in its white cradle, with its two fuses, behind the DEC motor">

*The fuse board, in its printed cradle, behind the motor of DEC, the axis that chooses the target.*

## What it needs

| | |
|---|---|
| Your mount | a HEMY v2.0. No other kit |
| Best with | the [Saddle kit](../saddle/README.md), on the same day: you tie the wires only once |
| Opens the way to | the [Homing kit](../homing/README.md), which needs both |
| With the [Quiet kit](../quiet/README.md) | change the RA motor first. Smaller damping sheets |
| Work | hard: you solder 12 V wires. Some bench work, then 3 hours or more on the mount, with a second person (estimate) |
| Price | about 160 EUR, first guess, shipping and tax included. The flange alone: 49.82 EUR before tax, read at JLCCNC on 28 December 2026 |

## Figures

| Calculated | v2.0 | With the Power kit |
|---|---|---|
| 12 V plug | round jack, 5 A | XT60 |
| Current of the mount | 3 A | 3 A |
| Current of the saddle | about 2.4 A | the same with the v2.0 saddle. **With the Saddle kit: 5 A,** then 7.5 A after the [one-hour test](build.md#before-the-telescope) |
| Fuses in the mount | 3 A on the saddle wire, if you added it | plug 15 A, mount 5 A, saddle 3 A, or 10 A with the Saddle kit |
| Fuse on the supply cable | 5 A | 15 A |
| Height of the flange | 19 mm | 22 mm |
| Strength margin (at 1, the part gives way) | – | flange 7.8, printed parts 2.0 or more |

## Limits

- <!-- same: supply-kits -->
  **With the Power or the Saddle kit: 11 to 15 V only.** The sockets of the saddle give the voltage of your supply: 19 V would go into your camera.
- **The fuse on the supply cable stays compulsory,** less than 20 cm from the + of the battery. The fuse of the mount does not protect the cable.
- **Payload: the kit does not change it.** 10.7 kg at most at 48° of latitude, 9.8 kg at 43°, telescope, camera and accessories together, until your own mount has passed the [brake test](../../hemy-v2.0/assembly.md#step-18-test-the-brake-without-a-telescope).
- **Never more than 10.5 A in all.** The fuse board may then be 45 °C hotter than the air around it (rough estimate): the one-hour test tells you.
- **Never lift the mount by the fuse box.**
- **Knobs of the saddle: under 28 mm.** Larger ones could touch the kit.

**Next:** [buy the parts](buy.md), [build it](build.md), [use it](use.md). To change the design: [boards](boards/README.md) and [FreeCAD](../../freecad/README.md).
