# Polar Base Light – motors, an option

[All upgrades](../../README.md) · [Polar Base Light](../README.md) · **Motors** · [Order](order.md) · [Build](build.md) · [Use](use.md) · [Firmware](../../polar-base/firmware/README.md#the-polar-base-light)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.
>
> The firmware was only compiled and simulated on a computer. It has never run on a real board.

Two small motors turn the same two wheels as your hand. Nothing is machined again, and no screw that holds the telescope comes off. KStars or N.I.N.A. then does the polar alignment.

<img src="../pictures/motors.png" width="860" alt="The Polar Base Light with both motors, seen from the south-west: azimuth motor with its belt on the left, altitude motor with its pinion on the right">

## Is it for me?

| | |
|---|---|
| **You get** | A polar alignment driven by KStars (driver OAPA) or by N.I.N.A. (plug-in TPPA), by USB or Wi-Fi |
| **Latitude** | **20 to 50° by motor.** Above, the altitude motor would touch the telescope: take it off and turn this wheel by hand |
| **Telescope** | **Measure it before you order.** On the west side of the mount, the telescope passes close to the azimuth motor. From the face of the saddle on which the dovetail plate lies, to the tube: **54 mm or more** is enough at every latitude. Closer to this face, the plate and the rings may reach **95 mm** from the middle of the saddle toward the camera, not more. [What if it is less?](#if-the-telescope-comes-too-close) |
| **You add** | Two motors, a gear, a belt, one bought board in a small box on a tripod leg. 7 printed parts |
| **Weight** | about 0.7 kg more on the base, and the box on the leg |
| **Size** | The base gets 165 mm wide and 166 mm long, in place of 120 × 123 mm |
| **Tripod head** | **Measure it before you order.** Flat top 125 mm wide at most: the belt runs just above its plane. On the south side, above the leg, the altitude motor hangs up to 7.5 mm **below** this plane. There, from 70 to 110 mm from the centre and 35 mm to each side, nothing may stand higher than 10 mm below the top. **On the west side,** the azimuth motor turns only 0.25 mm above this plane: from 62 to 120 mm from the centre, nothing may stand higher than the flat top. A second leg is partly under this motor: look at its hinge and its clamp. If something is too high, put a pier extension or a flat spacer under the base |
| **Needs** | The [Polar Base Light](../README.md), built and tested by hand, with [both wheels measured](order.md#measure-both-wheels). A 12 V battery |
| **Work** | Medium to hard (our judgement): 12 V wiring, a firmware to load, tests with a scale. Little soldering |
| **Price** | **About 137 EUR** (estimate, no basket yet) |

**Next:** 1. [Order](order.md): **measure first, then ask for the version of the board.** 2. [Build and test](build.md). 3. [Use](use.md).

## How it works

<img src="../pictures/motors-exploded.png" width="900" alt="The motor kit taken apart: motors, brackets, pinion, pulley, belt and the two screws through the yoke">

- **Altitude.** A pinion of 10 teeth turns the altitude wheel, which has 46 teeth. The motor hangs on the yoke and leans with it. It goes in from the south: the threaded rod and the mount stay in place.
- **Azimuth.** A closed belt goes from a pulley of 16 teeth to the azimuth knob, which has 48. The motor sits outside the west cheek, held through its window.
- **Without power, nothing moves.** The two M6 threads hold the base, not the motors. By hand, you still turn both wheels, main switch OFF.
- **The pinion and the wheel are printed.** They do not hold the telescope: if a tooth breaks, the thread still holds it, and you turn the wheel by hand. [Will the teeth hold?](#the-printed-gear)

[How it moves, and where it stops](../README.md#how-it-moves-and-where-it-stops): sections at each stop.

<img src="../pictures/motors-on-the-mount.png" width="560" alt="The mount v2.0 on the Polar Base Light with motors, at 48 degrees of latitude">

## If the telescope comes too close

Only the azimuth motor is in the way, only on the west side, also with the telescope pointed near the pole. Room that you need from the face of the saddle to the tube, calculated, with 5 mm to spare:

| Your latitude | RA up to 105° from home | RA within 70° of home |
|---|---|---|
| 20° | 54 mm | 25 mm |
| 48° | 52 mm | 29 mm |
| 65° | 50 mm | 34 mm |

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
- Fingers, hair, scarves and cables stay away from the open gear and from the belt.
- After a stall: main switch OFF, turn the wheel back by hand, look at every paint line, at the clip PL-P04, at the stop sleeve and at the teeth, [set the position again](use.md#tell-the-base-where-it-stands).
- **Never plug or unplug a motor with the 12 V on.** It can destroy the board.
- 12 V battery with a fuse of 3 A at most, close to it. Never take these 12 V from the saddle or from the mount.
- Wi-Fi: whoever has the key of the board can move the base. If you only use USB, switch it off.

The motors do not raise the payload of the mount:

<!-- same: payload -->
**Weight: 10.7 kg at most at 48° of latitude, 9.8 kg at 43°,** telescope, camera and accessories together, until your own mount has passed the brake test. Calculated.

Nearer to the equator it is less: 8.7 kg at 35°, 8.2 kg at 30°, 7.5 kg at 20°. See the [table of the mount](../../../mount/order/README.md#how-much-it-can-carry).

## Main figures, calculated

Friction is assumed. For motors of 0.42 N·m at 1.5 A. Gust: 7 N·m, our design gust, about a wind of 55 to 65 km/h on a refractor of 100 to 130 mm.

| | Altitude | Azimuth |
|---|---|---|
| Ratio | 4.6 | 3.0 |
| Current | 1.2 A | 0.7 A |
| Torque in hand | **1.1 to 1.45 times** what the wheel needs, by the friction, at the worst latitude (35°) with a gust. Motor of 0.45 N·m: 1.2 to 1.55 | 1.1 times with the most friction that we expect, 2.5 times with the least |
| Fastest move | 9 arcmin per second | 27 arcmin per second |
| One full motor step | 3 arcsec | 9 arcsec |
| Soft limits of the firmware | rod of 104 mm: 35.6 to 50.3°. Rod of 122 mm: 20.2 to 38.1° | ± 5.5°. A move cannot end beyond 4.9° to the west |
| Stops | rod of 104 mm: 34.4 and 51.5°. Rod of 122 mm: 18.8 and 39.3° | about ± 6.5° |
| A motor runs into a stop | 2600 to 3500 N in the threaded rod, 172 MPa at most. Class 8.8 yields at 640 | 1300 to 1700 N on one hold-down screw, about 320 MPa in bending |

With the rod of 86 mm (50 to 65°), the firmware refuses to move the altitude.

## The printed gear

Force on the teeth, all of it on the tip of **one** tooth, and a sharp corner at its root: the worst case. We assume 45 MPa for printed PETG.

| | At the root of a tooth | Strength divided by stress |
|---|---|---|
| Telescope on, no wind, 48° | 13 MPa | 3.4 |
| Worst latitude (35°) with a gust | 20 to 26 MPa, by the friction | 2.2 to 1.7 |
| **Motor blocked at a stop,** 0.45 N·m at 1.2 A | 45 MPa | **1.0** |

So the teeth hold in normal use, and a blocked motor brings them to their limit. That is why you look at them after each stall, and why a motor of 0.42 to 0.45 N·m never gets more than 1200 mA. The wear stays small: 1° of altitude is about 1.3 turns of the wheel. Nothing is measured.

- Print the pinion **upright, solid, in layers of 0.12 mm:** the teeth then bend inside the layers, not between them. PA12 from a printing service (SLS) is tougher and wears less.
- The azimuth pulley and the belt are bought parts. Only the knob PL-P02 is printed, and about half of its 48 teeth share the load.
- Keep a spare pinion: it costs a few cents.

## Known weak points

1. **Nobody has built it.** Print the pinion PL-P07 and turn it on the wheel PL-P01 by hand before you buy the motors.
2. **The gear is open.** Dust and wear were not studied.
3. **The azimuth belt has no spring.** The azimuth screw leans by up to 1.5° when the base turns, so the way of the belt gets 1.4 mm shorter from the east end to the west end. If this screw also slides to the side in its 7 mm hole, the belt loses up to 1.3 mm more. About 2 mm are enough to jump over a tooth (calculated), and the firmware does not see it. That is why you [set the belt at the east end, twice,](build.md#azimuth-motor) and check it at the west end.
4. **The azimuth motor has little torque in hand** if the plate rubs hard. [Measure this friction](../build.md#measure-the-friction): above 30 N on the scale, do not add the motor. At 40 N it has nothing left (calculated).
5. **The altitude gear pulls on the free end of the motor shaft,** 22 mm from the motor: 23 N in calm use, 35 to 45 N with a gust at the worst latitude, 72 to 77 N when the motor is blocked (calculated). Data sheets of common NEMA 17 motors allow 28 N at 20 mm. The motor runs only for minutes, so we expect a worn front bearing one day, not a sudden break. [Feel its play](use.md#care) once per season.
6. **Dew.** The plugs of the motors are not made for it. Cover them.
7. **The heat of the drivers** at 1.2 A, without a fan, was not measured. A [test](build.md#first-power-up-motors-on-the-table) decides if you need one.
8. **The rod end screw PL-H02** can slip by a few hundredths of a millimetre when the azimuth motor stalls (calculated). Look at its paint line.
9. **The bracket of the azimuth motor** is held by two screws on plastic. Tighten them again after one day.
10. **The centre ring PL-P03** can get up to about 3000 N when the azimuth motor stalls (estimated by hand, 19 MPa on plastic). Look at it after a stall.

## Files

[Base with motors, at 48°, STEP](../step/HEMY%20Polar%20Base%20Light%20with%20motors%20complete%20at%2048%20deg.step?raw=true). Shapes and calculations: [CAD sources](../cad/README.md), files `motors.py`, `controller_box.py` and `calc_motors.py`.
