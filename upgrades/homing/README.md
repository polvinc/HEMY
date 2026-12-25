# Homing kit – the mount finds its home position by itself

[All upgrades](../README.md) · **Homing kit** · [Order](order.md) · [Build](build.md) · [Use](use.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

Two small optical sensors, one per axis. When you click **Find Home** on its web page, the mount goes to its home position on its own and stops there, even after a power cut. Home position: saddle on top, its groove parallel to the RA axis.

<img src="pictures/homing.png" width="760" alt="3D view of the homing kit. Left: RA axis, right: DEC axis. On each axis: the orange end of the cable tube with its notch, the black flag, the green sensor board, the white bracket and its clamp bar on a brass spacer">

*Left: RA. Right: DEC. 1: cable tube of the Power or Saddle kit. 2: half disc, the "flag". 3: sensor board. 4: bracket. 5: clamp bar.*

## Is it for me?

| | |
|---|---|
| **You get** | A home position that the mount finds alone, in about 1 minute, to about 0.1° (estimate) |
| **It does not** | make gotos more precise, improve guiding, or raise the payload |
| **You take off** | Nothing. But the kit uses the pads `H1` of the main board: no encoder can be connected |
| **You add** | 6 small printed pieces, 2 sensor boards, 2 cables. And 2 printed gauges, which are tools |
| **Needs** | **The [Power kit](../power/README.md) and the [Saddle kit](../saddle/README.md)** |
| **Fits with** | The [Quiet kit](../quiet/README.md) and the [Counterweight kit](../counterweight/README.md): see [Before you start](#before-you-start) |
| **Work** | Expert. You open the mount on four sides, solder six thin wires 1.27 mm apart, and set small gaps with two gauges |
| **Price** | No quote yet. Rough budget: 60 to 90 EUR, on top of the two other kits |
| **Limits** | 11 to 15 V only, as with the Power and Saddle kits. With a telescope, before a homing: tube above the horizon, RA less than about 60° from home. It does not count turns |

**Next:** [order the parts](order.md). Then [build it](build.md) and [use it](use.md).

> [!WARNING]
> **Homing turns both axes at the same time, and the firmware ignores the limits while it does so.** Before each homing, look at the path of the tube, and keep a finger on **Stop!**.

<!-- same: payload -->
**Weight: 10.7 kg at most at 48° of latitude, 9.8 kg at 43°,** telescope, camera and accessories together, until your own mount has passed the brake test. Calculated.

## Before you start

- **The [Power](../power/README.md) and [Saddle](../saddle/README.md) kits are required.** The flags sit on their cable tubes. Two measures come first: see [Measure first](order.md#0-measure-first).
- You solder six thin wires on pads that are 1.27 mm apart. If you have never done this, ask somebody who has.
- The motors and the belts must already be in place and tight. To change a motor or a belt later, take the brackets off first.
- If you stuck damping patch 1 of the [Quiet kit](../quiet/damping.md) inside lateral plate B, cut it at **40 mm high** and keep only the lower part (20 to 40 mm): the RA bracket comes within 0.5 mm of this lateral plate.
- With the [Counterweight kit](../counterweight/README.md), take off the telescope, then the weight, the bar and the plate, before you open the mount. Run the first homings without them.

## What it does, and what it does not do

| | v2.0 | With the Homing kit |
|---|---|---|
| Home position | you set it by eye, then **Home (Reset)** | the mount finds it |
| After a power cut in mid-session | the mount trusts its memory | one homing, about 1 minute, and you are sure |
| Remote use | somebody must set the mount | possible, with a camera that shows the mount |
| Twist of the cables | you must remember which way you turned | homing turns back the right way, if the axis is less than about 160° from home |
| Repeatability | your eye | **about 0.1°** (estimate) |

- **It does not make gotos more precise.** The mount already counts its motor steps, which is much finer. Homing puts the target near the centre of the camera; plate solving then does the rest.
- **It does not improve guiding.** The sensors are read only during homing.
- **It does not count turns.** If somebody turned an axis by hand by more than half a turn, homing stops at the right place, but with the cables twisted by one full turn. Look at the wires if you are not sure.

The 0.1° is for one homing after another at the same temperature. Between a summer night and a winter night, expect about 0.1° more.

## How it works

A half disc sits on the end of each cable tube. It does not turn with the motors. The sensor turns around it with the mount. On one side of home the disc blocks the light, on the other side it does not. So the mount always knows which way to turn. It then crosses the edge of the disc three times, slower each time.

The firmware compares the sensors with its memory before it moves:

- **They agree:** the mount goes home. If an axis does not find home 20° after the expected place, it stops and tells you.
- **They disagree:** nothing moves. A sensor is broken, or somebody turned an axis by hand.
- **The memory says that the mount is less than 10° from home**, for example after a park at home: there is nothing to compare. With a broken sensor, an axis can then turn by 20 to 30° before it gives up, and stop up to 40° from home.
- **You clicked Home (Reset) just before:** the mount forgets its memory and trusts the sensors only. It can then turn up to 160° to find home.

After a homing that failed, or that was refused because the sensors and the memory disagree, the mount is no longer sure of its position. It then refuses homings, gotos and parks until you click **Home (Reset)**.

## Not known yet

The gaps are read in the 3D model and the precision is an estimate. The firmware was tried in a simulator on a computer, not on a mount. You built one? [Tell us what you found](https://github.com/polvinc/HEMY/issues).
