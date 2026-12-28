# Polar Base Light – motors, an option

[All upgrades](../../upgrades/README.md) · [Polar Base Light](../README.md) · **Motors** · [Order](order.md) · [Build](build.md) · [Use](use.md) · [Firmware](../firmware/README.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.
>
> The firmware was only compiled and simulated on a computer. It has never run on a real board.

Two small motors turn the same two wheels as your hand, each with a toothed belt. No screw that holds the telescope comes off. KStars or N.I.N.A. then does the polar alignment: this is automatic polar alignment, or APA.

<img src="../pictures/motors.png" width="860" alt="The Polar Base Light with both motors, seen from the south-west: azimuth motor with its belt on the left, altitude motor with its belt on the right">

## Is it for me?

| | |
|---|---|
| **You get** | A polar alignment driven by KStars (driver OAPA) or by N.I.N.A. (plug-in TPPA), by USB or Wi-Fi |
| **Latitude** | **40 to 50° with both motors.** Elsewhere, one or both wheels are for the hand: [why?](#which-motor-at-which-latitude) |
| **Telescope** | **Measure it before you order.** On the west side of the mount, the telescope passes close to the azimuth motor. From the face of the saddle on which the dovetail plate lies, to the tube: **56 mm or more** is enough. Closer to this face, the plate and the rings may reach **95 mm** from the middle of the saddle toward the camera, not more. [What if it is less?](#if-the-telescope-comes-too-close) |
| **You add** | Two motors, two belts, two pulleys, a bought bracket and a bought plate, one bought board in a small box on a tripod leg. 3 printed parts: the box, its lid and a stop sleeve |
| **At home** | [Two M5 threads in the yoke](../build.md#work-at-home). Above 47.8° of latitude, a threaded rod sawn to 113 mm. The belt of the altitude goes round the threaded rod: **think of both before you close the base** |
| **Weight** | about 0.65 kg more on the base, and the box on the leg |
| **Size** | The base gets 169 mm wide and 163 mm long, in place of 125 × 114 mm |
| **Tripod head** | **Measure it before you order.** Both motors sit just outside of the flat top, at its height. South, above the leg: the altitude motor hangs up to 9 mm **below** it, from 76 to 122 mm from the centre. West: the azimuth motor stays less than 2 mm above it, from 76 to 119 mm, and its lead goes about 10 mm below (assumed). So the flat top must not reach further than **73 mm** from the centre on these two sides, and nothing beyond may stand higher than 12 mm below it: look at the hinges and the clamps of the legs. If something is in the way, put a pier extension or a flat spacer under the base |
| **Needs** | The [Polar Base Light](../README.md), built and tested by hand, with [both wheels measured](../build.md#measure-both-wheels). A 12 V battery |
| **Work** | Medium to hard (our judgement): 12 V wiring, a firmware to load, tests with a scale. Little soldering |
| **Price** | **About 150 EUR** (estimate; the parts of the motors and brackets are real prices) |

**Next:** 1. [Order](order.md): **measure first, then ask for the version of the board.** 2. [Build and test](build.md). 3. [Use](use.md).

## How it works

<img src="../pictures/motors-exploded.png" width="900" alt="The motor kit taken apart: motors, L bracket, motor plate, spacers, pulleys and belts">

- **Altitude.** A closed belt goes from a pulley of 16 teeth to the altitude wheel, which has 60. The motor hangs on an L bracket on the south face of the yoke and leans with it.
- **Azimuth.** The same, with 48 teeth on the wheel. The motor sits on a flat plate, on three spacers outside the west cheek.
- **Without power, nothing moves.** The two threads hold the base, not the motors. By hand, you still turn both wheels, main switch OFF.
- **All parts that hold a motor are bought metal parts.** Nothing printed carries a force.

### Which motor at which latitude

| Latitude | Rod | Altitude motor | Azimuth motor |
|---|---|---|---|
| 30.5 to 40° | 111 | on | **off:** it stands in the way of the saddle knobs |
| **40 to 47.8°** | 111 | **on** | **on** |
| **40 to 50.9°** | **104,** sawn to 113 mm, with the sleeve PL-P16 | **on** | **on** |
| 46.4 to 60.5° | 91 | **off:** from about 53° its bracket comes into the way of the telescope, and this rod has no stop before | on |

**The rod 104 is only for the motors.** You need it when you want the altitude motor above 47.8°.

[How it moves, and where it stops](../README.md#how-it-moves-and-where-it-stops): sections at each stop.

<img src="../pictures/motors-on-the-mount.png" width="560" alt="The mount v2.0 on the Polar Base Light with motors, at 48 degrees of latitude">

## If the telescope comes too close

Only the azimuth motor is in the way, only on the west side, also with the telescope pointed near the pole. Room that you need from the face of the saddle to the tube, calculated, with 5 mm to spare:

| Your latitude | RA up to 105° from home | RA within 70° of home |
|---|---|---|
| 40° | 56 mm | 32 mm |
| 48° | 55 mm | 33 mm |
| 60° | 53 mm | 34 mm |

- **Room only for 70°:** keep RA within 70° of home as long as this motor is on. Or [take it off](build.md#take-the-motors-off) after the alignment.
- **Less than that:** align with the telescope on the east side of the mount, then take the motor off.

In all cases, do the [slow test on the west side](build.md#room-for-the-telescope) before the first night.

## Safety

> [!WARNING]
> **This kit has no end switches.** The firmware stops before the ends only if you gave it the right rod and the right position. If they are wrong, the motor runs into a stop, buzzes and stands still. By calculation, nothing that holds the telescope breaks then. Nobody has tried it.
>
> **The motor is strong enough to do damage if the telescope or a cable touches the tripod or a motor.** Nothing in this kit sees that. **Stay beside the base with a hand on the main switch** as long as a motor can move.

- The main switch is the emergency stop. Put it where you find it in the dark.
- **Main switch OFF for the rest of the night** once the pole is found. A wrong order can then no longer move the base under the telescope.
- Fingers, hair, scarves and cables stay away from both belts.
- After a stall: main switch OFF, turn the wheel back by hand, look at every paint line, at the clip PL-P04, at the stop sleeve and at the three hold-down screws, [set the position again](use.md#tell-the-base-where-it-stands).
- **Never plug or unplug a motor with the 12 V on.** It can destroy the board.
- 12 V battery with a fuse of 3 A at most, close to it. Never take these 12 V from the saddle or from the mount.
- Wi-Fi: whoever has the key of the board can move the base. If you only use USB, switch it off.

The motors do not raise the payload of the mount:

<!-- same: payload -->
**Weight: 10.7 kg at most at 48° of latitude, 9.8 kg at 43°,** telescope, camera and accessories together, until your own mount has passed the brake test. Calculated.

Nearer to the equator it is less: 8.7 kg at 35°, 8.2 kg at 30°. See the [table of the mount](../../hemy-v2.0/order/README.md#how-much-it-can-carry).

## Main figures, calculated

Friction is assumed. For motors of 0.45 N·m at 1.5 A. Gust: 7 N·m, our design gust, about a wind of 55 to 65 km/h on a refractor of 100 to 130 mm.

| | Altitude | Azimuth |
|---|---|---|
| Ratio | 3.75 | 3.0 |
| Current | 1.2 A | 1.0 A |
| Torque in hand, 1.0 = the motor stalls | **1.3 to 1.5** at 48° with the largest telescope and a gust, by the friction of the thread | **1.4 to 2.2** by the friction of the PTFE sheet. [Measure the wheel](../build.md#measure-both-wheels): it tells you where yours is. The least good case is with the [calculations](../cad/README.md) |
| Fastest move | 11 arcmin per second | 31 arcmin per second |
| One full motor step | 3.6 arcsec | 9.9 arcsec |
| Soft limits of the firmware | rod 111: 30.5 to 47.8°. Rod 104: 36.1 to 50.9° | ± 6° |
| Stops of the metal | rod 111: 29.6 and 48.1°. Rod 104: 35.3 and 51.2° | about ± 6.5° |
| Play at a change of direction | 0 to 0.5 arcmin | 11 to 20 arcmin |
| A motor runs into a stop | 2200 to 3000 N in the threaded rod, 150 MPa at most. Class 4.8 yields at 340 | 1700 to 2200 N on one hold-down screw, about 410 MPa in bending |

**Why not the motor of the [Quiet kit](../../upgrades/quiet/motor.md)?** The 17HM15-1684S has the same size and would fit, but it is weaker: 0.32 N·m at 1.68 A. At 1.2 A, the altitude would stall at 48° (calculated: about 0.8 to 1.0). It also has twice as many steps for a turn, which this firmware does not know.

## Good to know

1. **Measure the bought bracket first.** [Some of its sizes](order.md#measure-the-bought-parts) are assumed.
2. **The limits are close to the metal.** At the upper end only 0.4 mm of the rod is left before the stop, 1 mm at the lower end. A gap measured wrong by more than that lets the altitude motor run into the stop. [Measure it with a caliper](use.md#tell-the-base-where-it-stands).
3. **The azimuth motor likes a plate that slides well.** [Measure the wheel](../build.md#measure-both-wheels): above 30 N on the cord, look for the reason before you add the motor.
4. **Below 40° the firmware refuses to turn the azimuth motor, but it does not know if you took it off.** Take it off before the mount turns.
5. **The stop of the azimuth is a hold-down screw,** hit from the side. It holds by calculation, about 410 MPa for a limit of 640. Look at it after each stall.
6. **Only 4.6 mm of the three screws PL-K19 are in the west cheek.** This is enough by calculation, for 1.5 N·m and not more.
7. **Dew.** The motors are not made for it. Cover them.
8. **The heat of the drivers** at 1.2 A, without a fan, was not measured. A [test](build.md#first-power-up-motors-on-the-table) decides if you need one.

## Files

[Base with motors, at 48°, STEP](../step/HEMY%20Polar%20Base%20Light%20with%20motors%20complete%20at%2048%20deg.step?raw=true). Shapes and calculations: [CAD sources](../cad/README.md), files `motors.py`, `controller_box.py` and `calc_motors.py`.
