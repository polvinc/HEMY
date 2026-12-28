# Sealed body – an all-metal case to leave the mount outside

[All upgrades](../upgrades/README.md) · **Sealed body** · [Order](order.md) · [Build](build.md)

> [!CAUTION]
> **DO NOT ORDER AND DO NOT BUILD FROM THIS PAGE.** It still describes the first body, of the morning of 28 December 2026: 9 mm longer, a flange 26 thick, the parts SB-14 to SB-16 that no longer exist, and prices of these old parts.
> **HEMY v2.1 has replaced it.** Its STEP files and its drawings are in the folders [step](step) and [drawings](drawings); the two zips of the folder downloads are still the old ones. The limits of current in the sun are too high too: v2.1 is dark gray and red, and gets about 8 °C hotter than the natural aluminium of this page (calculated).
> This page will be written again. HEMY v2.1 is drawn and calculated only: nobody has built or tested it.

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.
>
> This is a study. The seven metal parts have real prices, but nobody has made one of them.

Four thick aluminium plates and two doors replace the six plates of the mount v2.0 and its corner cubes. Every joint has a seal. The aim: a mount that stays outside all year, for astronomy and for light antennas that follow satellites.

The motors, the reducers, the brake, the belts and the main board stay the same. The saddle and the flange are those of the [Saddle kit](../upgrades/saddle/README.md) and of the [Power kit](../upgrades/power/README.md), with one more collar for a rubber seal.

<img src="pictures/closed.png" width="900" alt="3D view of the mount in its closed aluminium body, with its handle and the white window of the GPS antenna on top">

## Is it for me?

| | |
|---|---|
| **Best for** | A HEMY that you have **not made yet**, and that will stay outside. You then pay the difference with the normal plates, not both |
| **On a mount already built** | Possible, but you take everything apart, and the plates, the saddle and the flange of v2.0 are left over. The [Weather kit](../upgrades/weather/README.md), a printed hood, costs less |
| **You get** | One closed metal case, 12 V and USB-C sockets beside the telescope, an XT60 inlet with its fuses, two doors to reach everything, four M6 threads for a counterweight bar |
| **It does not** | raise the payload. No IP figure, and not for water jets, salt air or a dive |
| **You make or order** | 7 metal parts (8 pieces), 6 printed parts and a plastic window of its own, 3 printed parts and 4 boards of the two kits |
| **Fits with** | The [Polar Base Light](../polar-base/README.md), checked in the 3D model at 30, 48 and 60°. The [Homing kit](../upgrades/homing/README.md) fits in the 3D model, but its cables were not checked. **Not** with the Counterweight kit as it is: the plate CW-01 has other holes |
| **Work** | Hard (our judgement). [37 steps](build.md), 12 V wires to solder, sealant, and one night of waiting |
| **Price** | **331.47 EUR for the seven metal parts,** read at JLCCNC on 28 December 2026, before tax and shipping. [The rest](#price) |
| **Limits** | 11 to 15 V. Until the [one-hour test](build.md#the-one-hour-test): **5 A at the saddle at night, 3.5 A in the sun up to about 20 °C outside, 2 A above** (calculated) |

> [!WARNING]
> <!-- same: payload -->
> **Weight: 10.7 kg at most at 48° of latitude, 9.8 kg at 43°,** telescope, camera and accessories together, until your own mount has passed the brake test. Calculated.

<!-- same: supply-kits -->
**With the Power or the Saddle kit: 11 to 15 V only.** The sockets of the saddle give the voltage of your supply: 19 V would go into your camera.

## In use

| | Mount v2.0 | Sealed body | How we know |
|---|---|---|---|
| Size of the box | 106 × 104 × 122 mm | **130 × 112 × 129 mm** | 3D model |
| Frame, saddle and flange | 1.17 kg | **1.93 kg** | volumes of the 3D model |
| The whole mount, without its base | about 4.0 kg | about 4.8 kg | estimate: the line above, and all the rest taken as equal |
| Height of the flange | 19 mm | 26 mm, so the mount stands 7 mm higher | 3D model |
| Free room inside, cables not counted | 0.63 L | **0.93 L** | 3D model, before the last small changes |
| The frame bends under a telescope of 10.7 kg | 36 to 59 arcsec | **25 to 37 arcsec** | calculated |
| Wall in the sun: 35 °C, no wind, 4.9 W inside | about 65 °C, bare or black | **about 52 °C,** new natural anodising | calculated, ± 30 % on each rise |
| To reach the fuses F1 and F2 | - | one door, 16 screws | 3D model |

The reducers bend more than the frame, so on the sky the gain is smaller than in this table.

<img src="pictures/before-after.png" width="900" alt="The mount v2.0 and the sealed body side by side, at the same scale, with the sizes of both boxes">

## Strong points

- **Nearly all the sealing is done once, on the bench,** between machined faces. Later you open the doors as often as you like: their O-rings stay in their grooves. Only the rear plate, the saddle and the flange need new sealant when they come off.
- **One simple seal on each axis:** a rubber V-ring that you buy, on a collar of the saddle and of the flange. Its lip rubs on a smooth ring of metal. No part more for it.
- **About 1.5 times stiffer than the v2.0 frame** (calculated). The plates fit into steps, so they set each other square: no cubes, no pins.
- **Two identical doors.** Belts, plugs and fuses are behind them.
- **Simple to machine.** Plates milled on three axes, no tight fit, no special tool: the five files of the case cost 169.81 EUR before tax. The threads of the ring, the doors, the window and the counterweight are blind, so no water can follow them.
- **It can be checked before the rain:** soap on the joints, and a little air pressure through the hole of the vent, drains closed.
- **If water comes in, it goes out.** Two drains at the bottom, on the only side that never looks at the sky.

| Open | Exploded |
|:---:|:---:|
| <img src="pictures/open.png" width="440" alt="The body with one door off and the rear plate swung out: motors, brake, belts and main board"> | <img src="pictures/exploded.png" width="440" alt="All the parts pulled apart, with their numbers; the seals are red"> |

## How it keeps the water out

| Place | First barrier | Second barrier |
|---|---|---|
| Four joints of the ring | sealant that does not set | the steps of the plates |
| Doors | O-ring of 2 mm, metal on metal outside it | a dab of sealant where it crosses a joint |
| DEC and RA | V-ring V-80A | grease, then the screw heads bedded in sealant |
| Hollow shafts, where the cables pass | a cork of foam and silicone | sealant under the feet of the cable tubes |
| GPS window, Wi-Fi socket | O-ring | - |
| USB-C, push button | the seal of the maker | - |

<img src="pictures/joint.png" width="900" alt="Sections of the DEC joint and of the edge of a door, with the seals in red">

**What stays outside the sealed part:** the XT60 inlet, the box of the fuse F3 and the drawer of the saddle. They have holes to let the water out, not in. Grease their contacts, and put caps on the empty sockets.

## Connections

<img src="pictures/connections.png" width="900" alt="The rear plate from outside and from inside, and the underside of the body, with the name of each connection">

- **12 V:** one inlet only, the XT60 of the flange, with its fuse F3 behind a blue cap. The push button switches the mount off. **It does not switch off the sockets of the saddle.**
- **USB-C:** one socket on the rear plate, one in the saddle. Never two computers at the same time.
- **Wi-Fi:** the antenna stands on the rear plate. Behind the metal box the signal is weaker, by 10 to 20 dB (estimate): try it before you count on a distance.
- **Ethernet:** none. The boards of v2.0 have no network socket.

## Limits

- **Heat decides the current, not the wires.** The closed box warms its own air, and the fuse board should stay below 60 °C. The wires and the fuses are made for 7.5 A at the saddle, as in the kits: the one-hour test will say how much you may use.
- **The saddle is 7075-T6 only.** With a Losmandy bar and the knobs at 2 N·m, the margin is 1.6 at 2 mm from the contact of a clamp, and 1.1 at 1 mm. A small mark there is normal. By hand only, never with a tool.
- **Never a telescope with a door off:** without its two doors, the body is 6 to 9 times softer.
- **DEC level when it rains,** drawer down and 12 V off. Never park with RA near 180°: more than 300 mL could stay inside.
- **Seals age.** Look at the lips of the V-rings, the vent and the two corks twice a year.

## Strength, calculated

| Part | Load | Result |
|---|---|---|
| Flange SB-11 | 40 N·m and 220 N, on a Vixen plate | 43 MPa: **margin 5.6** |
| Saddle SB-10, away from the clamps | 40 N·m | below 9 MPa |
| Ring | telescope of 10.7 kg | the first screw would slip at **2.9 times** this load. With wet sealant, perhaps 1.5: the steps then carry |
| Doors | the same | first screw at 4.5 times |
| Handle | the whole lifted with 500 N | 11 MPa in the plates, first screw at 2.8 times |
| Inlet fuse box SB-14 | fuse pulled with 50 N | margin about 4 |
| Inlet fuse box SB-14 | box pulled outwards with 100 N | margin about 1.5: **it is not a handle** |
| Cradle SB-17, in ASA | fuse pulled with 50 N | margin about 1.2 to 2. **Hold the board with a finger when you pull a fuse** |

The stiffness, the ring and the doors were calculated on the shape before the last changes. Since then the top plate has more metal, the rear plate has one hole less, and the ring screws moved by 1 mm.

## Price

| For one body | EUR | How we know |
|---|---|---|
| Seven metal parts | **331.47** | read at JLCCNC on 28 December 2026, before tax and shipping |
| The same, delivered in France with tax | about 460 | estimate: the total was 1.39 times the parts in a real basket of the project |
| Parts of v2.0 that you do not make: A01 to A06, A09, A11 | about -183 | A09 and A11 read the same day, 107.83. The six plates from the list of 2025, 80 USD |
| **Extra for a mount not made yet, before tax and shipping** | **about 150** | from the lines above |
| Seals, vent, bent plugs, push button | about 60 to 75 | mostly [prices read](order.md#4-shops), without all the shipping |
| Handle, sealant, silicone, screws, window, printed parts | not known | no price read |
| Boards, connectors and fuses of the two kits | not known alone | see the pages of the [Power kit](../upgrades/power/order.md) and of the [Saddle kit](../upgrades/saddle/order.md) |

## Not known yet

- **Everything that only a real one can show:** water, heat, friction of the V-rings, life of the seals.
- **The real USB-C lead and the real push button.** Their holes in SB-04 are drawn for assumed sizes. [Buy and measure them first](order.md#0-before-you-order).
- **The room of the wires.** They are not in the 3D model. The lengths marked "estimate" must be tried with a scrap.
- **The friction of the seal on RA** while the mount follows a star. The [string test](build.md#d-the-two-axes-doors-still-off) tells you.

## Files

- [Order page](order.md): files, texts for the shop, seals. [Build page](build.md): 37 steps.
- 3D model: `freecad/HEMY v2.0 in the sealed body - NOT BUILT.FCStd`, see [FreeCAD](../freecad/README.md). The same in [SolidCraft](../solidcraft/README.md).
- The study, in French: [`engineering/weather-kit.fr.md`](../engineering/weather-kit.fr.md).

If you build it, [tell us what you measured](https://github.com/polvinc/HEMY/issues).
