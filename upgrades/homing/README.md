[Home](../../README.md) · [All upgrades](../README.md) · **Homing kit** · [Buy](buy.md) · [Build](build.md) · [Use](use.md) · *[En français](README.fr.md)*

# Homing kit: the mount finds its start position alone

You click **Find Home** on the web page. The mount turns, finds its start position ("home") and stops there, even after a power cut. Home is: saddle on top, its groove parallel to the RA axis.

> [!NOTE]
> <!-- same: state -->
> **Designed, drawn and checked in 3D. Nobody has built one yet:** please wait for the first prototype before you order parts. An idea, a remark? [Tell us](https://github.com/polvinc/HEMY/issues).

<img src="pictures/homing.png" width="760" alt="The Homing kit in 3D, on the RA axis on the left and on the DEC axis on the right. A black half disc sits on the end of the orange cable tube. A white bracket, clamped on a brass spacer, holds the green sensor board at the edge of this disc">

*Left: RA, the axis that follows the sky. Right: DEC, the axis that chooses the target. 1: cable tube. 2: half disc, called the flag. 3: sensor board. 4: bracket. 5: clamp bar.*

## What it brings

- **No more setting by eye** at the start of the night.
- **A power cut is no longer a problem:** one click, and the mount knows again where it is.
- **Remote use:** with a camera that shows the mount, you can start the night from indoors.
- **Untwisted cables:** the mount turns back the right way, up to 135° from home.
- **It checks itself:** if a sensor and the memory of the mount disagree, nothing moves.

Homing brings the target near the centre of the camera. Plate solving, which finds the position from a picture of the stars, does the rest. The precision of the gotos and of the guiding does not change.

## What it needs

| | |
|---|---|
| Your mount | a HEMY v2.0 with the [Power kit](../power/README.md) **and** the [Saddle kit](../saddle/README.md): the flags sit on their cable tubes |
| Goes with | the [Quiet kit](../quiet/README.md). Change a motor or a belt before this kit, not after |
| You give up | the encoder inputs of the main board (pads `H1`) |
| Work | expert: six thin wires to solder, 1.27 mm apart, and small gaps to set with two printed gauges |
| Price | 60 to 90 EUR, first guess, on top of the two other kits |

## Figures

| Calculated | |
|---|---|
| Precision, from one homing to the next | about 0.1° (estimate). About 0.1° more between summer and winter |
| Time for one axis | about 25 s from 20°, 1 minute from 90° |
| Search after **Home (Reset)** | RA, then DEC, 30° each at most |
| Parts in the mount | 6 small printed parts, 2 sensor boards, 2 cables |
| Supply of the sensors | 5 V from the main board, 15 mA each |

## How it works

On one side of home, the half disc blocks the light of the sensor. On the other side, the light passes. So the mount always knows which way to turn. It crosses the edge three times, slower each time.

> [!WARNING]
> **While it looks for home, the mount ignores its limits, and both axes can turn together.** Look at the path of the tube before each homing, and keep a finger on **STOP**.

The payload does not change: 10.7 kg at most at 48° of latitude, 9.8 kg at 43°, telescope, camera and accessories together, until your own mount has passed the [brake test](../../hemy-v2.0/assembly.md#step-18-test-the-brake-without-a-telescope).

**Next:** [buy the parts](buy.md), [build it](build.md), [use it](use.md). To change the design: [boards](boards/README.md) and [FreeCAD](../../freecad/README.md).
