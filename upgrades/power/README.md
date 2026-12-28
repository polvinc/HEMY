# Power kit – base flange and fuses

[All upgrades](../README.md) · **Power kit** · [Order](order.md) · [Build](build.md) · [Use](use.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

This kit replaces the output flange (A11), the part that joins the RA axis to the Vixen plate. It also adds a 15 A fuse right behind the power inlet, and a small fuse board inside the mount.

<img src="pictures/base-flange.png" width="560" alt="The new base flange, in red, seen from four sides: yellow XT60 plug under its cover, arm for the cable, white fuse box with its blue cap, cable tube in the centre">

## Is it for me?

| | |
|---|---|
| **You get** | A 12 V inlet screwed to the metal, and three fuses: F3 behind the inlet, F1 for the saddle, F2 for the mount |
| **It does not** | raise the payload, or stop a voltage that is too high |
| **You take off** | The output flange A11 and its 12 V board PCB08. Keep both |
| **You add** | 1 machined part, 9 printed parts, 2 small boards, wire, connectors, fuses, screws |
| **Needs** | No other kit. The [Homing kit](../homing/README.md) needs this one |
| **Fits with** | All the others. Best with the [Saddle kit](../saddle/README.md), on the same day. With the [Quiet kit](../quiet/README.md): never damping patch 2, and a shorter patch 1 |
| **Work** | Hard. 46 steps on the bench, 54 on the mount: 3 hours or more for the mount alone (estimate). You solder 12 V wires. A second person holds the top plate |
| **Price** | First guess: 160 EUR, shipping and tax included. Only the flange has a quote: about 50 EUR at JLCCNC, alone, on 28 December 2026 |
| **Limits** | 11 to 15 V. 10.5 A in all with the [Saddle kit](../saddle/README.md), "the new saddle" in these pages. The v2.0 saddle stays at about 2.4 A |

**Next:** [order the parts](order.md), starting with the measures. Then [build it](build.md) and [use it](use.md).

> [!WARNING]
> <!-- same: payload -->
> **Weight: 10.7 kg at most at 48° of latitude, 9.8 kg at 43°,** telescope, camera and accessories together, until your own mount has passed the brake test. Calculated.
>
> A 15 kg telescope needs more torque than the best value calculated for the RA brake: it could swing down when the power is cut. See the [brake test](../../hemy-v2.0/assembly.md#step-18-test-the-brake-without-a-telescope).

<!-- same: supply-kits -->
**With the Power or the Saddle kit: 11 to 15 V only.** The sockets of the saddle give the voltage of your supply: 19 V would go into your camera.

## What changes

| | v2.0 flange | Power kit |
|---|---|---|
| Power inlet | 5.5 × 2.1 mm jack, 5 A, on a small board | **XT60**, held between the metal of the flange and its cover, wires soldered directly to it |
| Cable when RA turns | the inlet is on the fixed part, but its wiring was never documented | inlet on the fixed part, with an arm for a zip tie: the tie takes the pull, not the connector |
| Wires in the RA axis | loose in a shaft that turns 100 times faster | in a fixed tube |
| Protection | none before the main board | reversed polarity, voltage peaks, **one fuse right behind the inlet, one for the saddle and one for the mount** |
| Connectors inside the mount | one 2-pin plug | `INPUT` has three contacts and `SADDLE` has two: they are meant not to fit together |
| Current | 3 A for the mount and about 2.4 A for the saddle | 3 A for the mount and **7.5 A for the saddle** (with the Saddle kit) |
| Drilling in the mount | none | none: the cradle of the fuse board clips onto two brass spacers |
| Height | 19 mm | 22 mm: the mount is 3 mm higher |

<img src="pictures/fuse-board.png" width="560" alt="The green fuse board in its white cradle inside the open mount, with its wires tied to the wire guard">

## Calculated margins

The flange carries the whole mount and your telescope. The inlet fuse and the fuse board carry up to 10.5 A. Have the design and your work checked by a qualified person before you use this kit.

A margin of 2 means that, by calculation, the part holds twice the load. The project aims for 2, and for 4 on the flange.

| Part | Load | Margin |
|---|---|---|
| Flange | telescope of 15 kg | 7.8, and it moves by 0.013 mm |
| Cable arm | pull of 150 N | 3.0, calculated by hand |
| Cable tube, in SLS PA12 | 20 N sideways at its end, three directions | 2.40 / 2.29 / 2.31 |
| Inlet fuse box | fuse pulled with 50 N, box at 70 °C | 2.3 |
| Inlet fuse box | fuse pushed in, box at 70 °C | 2.1 |
| Inlet fuse box | mount lifted by the box with 100 N | 2.5 |
| Inlet fuse box | box pulled outwards with 100 N | 2.0 |
| Cap of the inlet fuse box | knock of 100 N | 2.0, rough estimate |
| Cradle of 12 mm | its nuts tightened, at 70 °C / wire pulled / fuse pulled | 2.2 / 4.6 / 2.75 |
| Cradle of 11 mm | the same three loads | 2.1 / 4.45 / 2.36 |
| Wire guard | wire pulled | 2.6, rough estimate |

- The load of the flange is not the payload of the mount: see the limit above.
- **A bad print changes everything.** If the layers hold badly, the calculation breaks the tube at 17 N. It breaks the fuse box at about 23 N when you pull the fuse, at 48 N when it is pulled outwards, and at 67 N for a knock on its cap. This is why SLS PA12 is the first choice for these parts. The box is not a handle: **never lift the mount by it.**
- **The 20 N of the tube is a figure for strength, not a load to use.** With 20 N, its end moves by about 1.2 mm. It has only 1.5 mm of air around it, in a shaft that turns 100 times faster than the axis. **Never pull a wire or a cable, above all with the motors running, and never sideways at the tube.**
- **Room for the saddle.** In the 3D model, with knobs of 32 mm, the new saddle passes 4.0 mm from the nearest part of the kit, and 5.0 mm from the fuse box with its cap shut. The v2.0 saddle, with its knobs open by 8 mm, passes only about 2 mm away. Larger knobs could touch: stay under 28 mm, as the v2 assembly guide asks.

## Not known yet

- **Heat at full current:** a rough estimate. You may have to use less than 10.5 A. The [one-hour test](build.md#check-before-you-put-a-telescope-on-it) tells you.
- **Opening the top plate** with the wires in place: calculated, nobody has tried it.
- **The electronics:** a table of pins for the two boards, but no drawn schematic yet.
- [Wires and connectors](../wiring/README.md#what-is-not-known) still to be confirmed.

If you build it, [tell us what you measured](https://github.com/polvinc/HEMY/issues).
