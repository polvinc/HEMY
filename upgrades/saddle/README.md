# Saddle kit – a new saddle

[All upgrades](../README.md) · **Saddle kit** · [Order](order.md) · [Build](build.md) · [Use](use.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

The saddle is the part that clamps your telescope on the mount. This one replaces the v2.0 saddle (A09), on the DEC axis. You keep your two clamps, their springs and their knobs.

<img src="pictures/saddle.png" width="560" alt="3D view of the new saddle: connector drawer at the front with its lid, two clamps with their knobs, a stop plate inside the seat at both ends, cable tube underneath with a notch in its end">

## Is it for me?

| | |
|---|---|
| **You get** | 12 V sockets with fuses beside the telescope: one XT60 (a strong connector with two pins), two 5.5 × 2.1 mm jacks. A USB-C socket in a drawer. Two stops for a Losmandy bar |
| **It does not** | raise the payload |
| **You take off** | The saddle A09, its board, its printed cover and its cables. Keep all of it |
| **You add** | 1 saddle, 2 stop plates, 1 cable tube, 1 drawer and its lid, 2 small boards, wire, connectors, screws |
| **Needs** | No other kit. The [Homing kit](../homing/README.md) needs this one |
| **Fits with** | All the others. Best with the [Power kit](../power/README.md), [on the same day](../same-day.md) |
| **Work** | Hard. 28 steps on the bench, 40 on the mount: about half a day for the mount alone (estimate), with a second person. You solder 12 V and USB wires |
| **Price** | No quote yet. First guess: 220 EUR, shipping and tax included |
| **Limits** | 7.5 A with the Power kit, about 2.4 A without it. 11 to 15 V |

**Next:** [order the parts](order.md), the metal last. Then [build it](build.md) and [use it](use.md). Option: the [link board](link-board.md), to use both USB sockets.

This part holds your telescope. Print it in plastic first and try it without a telescope. Before you use the metal part, have the design and your assembly checked by a qualified person.

> [!WARNING]
> <!-- same: payload -->
> **Weight: 10.7 kg at most at 48° of latitude, 9.8 kg at 43°,** telescope, camera and accessories together, until your own mount has passed the brake test. Calculated.
>
> A 15 kg telescope needs more torque than the best value calculated for the RA brake: it could swing down when the power is cut. See the [brake test](../../hemy-v2.0/assembly.md#step-18-test-the-brake-without-a-telescope).

<!-- same: supply-kits -->
**With the Power or the Saddle kit: 11 to 15 V only.** The sockets of the saddle give the voltage of your supply: 19 V would go into your camera.

## What changes

| | v2.0 saddle | New saddle |
|---|---|---|
| Screws on the reducer | 11 holes, 9 usable | **12 holes, 12 usable**, in 4 orientations |
| 12 V outlets | one 5.5 × 2.1 mm jack | **one XT60** and **two 5.5 × 2.1 mm jacks**, with one soldered 5 A fuse per jack (F4 and F5). F1 protects the XT60 |
| USB | USB-C held by its solder joints | USB-C in a drawer, with two M2 holes for cables that lock with screws |
| Current, continuous | about 2.4 A | **7.5 A** with the Power kit, about 2.4 A without it |
| Cables in the axis | loose in a shaft that turns 100 times faster | in a tube fixed to the saddle, 1.3 mm away from this shaft |
| Repair | open the mount | [free the wires inside the mount](use.md#take-the-drawer-out-with-the-power-kit), then take off the lid (2 screws) and pull out the drawer. The tube comes out from the top, without taking the saddle off |
| Distance between clamps | 60 mm | 72 mm |
| Stops for the telescope bar | none | two stop plates, for a Losmandy bar |
| M5 threads for accessories | on the front | four on the top, on both sides of the drawer |
| Scale, to find the balance of the tube again | none | engraved on the lid of the drawer, 25 mm on each side of the centre |
| Length, seat height | 100 mm, 16 mm | 120 mm, 18 mm |

It takes the same Vixen and Losmandy bars as before. The knobs stop against the saddle 1.0 mm tighter than the position drawn, exactly as on the v2.0 saddle (measured on the 3D files). So it clamps Vixen bars from **41 mm** wide at the base, their widest side, and Losmandy bars from **71.5 mm**. **Measure a narrow bar first.**

A Vixen bar must be at least **15 mm thick**. If it is thinner, keep the tube rings outside the saddle: more than 60 mm from its centre (50 mm with the v2.0 saddle). A sheet of paper must pass between the rings and the clamps.

## Metal: 7075-T6 only

| Calculated margin around the clamps | 7075-T6 | 6061-T6 |
|---|---|---|
| 76 mm Losmandy bar, knobs at 2 N·m | 2.9 | 1.6 |
| 44 mm Vixen bar, knobs at 2 N·m | 3.2 | 1.8 |
| Worst case: 76 mm bar, slippery threads, telescope pulling sideways | 1.8 | **1.0** |

The project aims for a margin of 2. In 6061-T6 the saddle could start to bend, and nobody can feel a torque limit by hand on a knob. **Do not make this part in 6061-T6.** Even in 7075-T6, the worst case (1.8) stays below this target: tighten by hand only, never with a tool.

## Margin of the cable tube

The calculated margin of the tube is about 2.8, or 1.9 with the strictest model. It is for a pull of 20 N at the end of the tube, against breaking between the layers: a short pull, dry, at 20 °C. **These 20 N are not a working load.** The tube bends and touches the fast shaft at about 12 N, and at about 5 N if the card of the [card test](build.md#fit-the-saddle-and-do-the-card-test) only just passes.

## Not known yet

- Everything that only a real part can show: strength, gaps and currents are calculated or read in the 3D model.
- The + side of the XT60 on the 12 V board: checked on drawings and on a photo, not on a real part. [Check it before you order](order.md#3-boards).
- Whether `HEMY_USB_FULL_SPEED` makes both USB sockets usable: calculated, not tried on a mount.
- How long the USB cable lasts when DEC twists it.

You built one? [Tell us what you found](https://github.com/polvinc/HEMY/issues).
