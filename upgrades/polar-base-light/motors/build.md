# Build the motors of the Polar Base Light

[All upgrades](../../README.md) · [Polar Base Light](../README.md) · [Motors](README.md) · [Order](order.md) · **Build** · [Use](use.md) · [Firmware](../../polar-base/firmware/README.md#the-polar-base-light)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

First build the [base](../build.md), and use it by hand. Nobody has built this kit yet, so the time is not known.

1. [Box and wiring](#box-and-wiring)
2. [First power-up, motors on the table](#first-power-up-motors-on-the-table)
3. [Altitude motor](#altitude-motor), [azimuth motor](#azimuth-motor)
4. [Box and leads on the tripod](#box-and-leads-on-the-tripod)
5. [Room for the telescope](#room-for-the-telescope), [tests with power](#tests-with-power)

**Tools:** hex keys 1.5, 2, 2.5, 3 and 4 mm, soldering iron, multimeter, luggage scale, thin cord, caliper, paint pen, small flat and cross-head screwdrivers, wire stripper, a thermometer up to 100 °C, and the [tools of the base](../build.md#tools). For the small screws, a torque screwdriver. Or pull the key with the luggage scale: force = torque / arm. On an arm of 20 mm, 0.6 N·m is 30 N (3 kg).

## Box and wiring

<img src="../pictures/motors-box.png" width="760" alt="The open controller box: board, main switch, three leads in their slots with cable ties, USB cable, ears for two straps">

> [!CAUTION]
> - 12 V **and** USB unplugged during all this work.
> - Nothing on this board protects against swapped + and −. Check with the multimeter. The fuse is in the + wire only.
> - The base has its own 12 V lead and its own fuse. Never feed the mount through this box.

1. **Measure your board before you print the box:** 90 × 67 mm, holes 83.5 × 60.5 mm, and the two upright blade fuses beside `PWR IN`: **21 mm above the board at most.** We only saw them on a photo. If they are higher, change `H_FUSE` in [`controller_box.py`](../cad/README.md). Try one self-tapping screw in one post first.
2. Put three cable ties through the pillars behind the cable slots, their heads **at the side, toward the 12 V slot, never on top:** the lid would not close. Then the main switch, then the board on its four posts, four screws of 8 mm. The switch does not go in after the board.
3. Stick the heat sinks on the drivers X and Y.
4. **Wires.** Each lead lies in its slot, and its tie takes the pull. Seen with the slots at the top, one dot marks the azimuth, two dots the altitude.

   | From | To |
   |---|---|
   | Battery + | fuse 3 A, less than 20 cm from the battery, then the main switch |
   | Main switch | E4 `PWR IN`, **Vin**: the screw nearest the corner of the board |
   | Battery − | E4 `PWR IN`, **GND**: the second screw |
   | E4 `MOT X` | azimuth motor, four wires |
   | E4 `MOT Y` | altitude motor, four wires |

5. **The two coils of a motor:** find them with the multimeter, 2 to 3 Ω inside a coil, no contact between the coils. On the board, the pins A2 and A1 belong to one coil, B1 and B2 to the other. Do not trust the colours. The lead is fixed to the motor: the plug goes on its free end.
6. A V1.0 board needs two jumper caps for the serial line: see [the board versions](../../polar-base/motors/order.md#before-you-buy-which-board-version).
7. Red paint beside the switch on the side ON.

## First power-up, motors on the table

Motors unplugged, nothing on the base.

1. USB unplugged. Multimeter at the fuse holder, switch ON, battery unplugged: no lasting contact between + and −. **Switch OFF.** Plug the battery in. Measure from the battery side of the main switch (red probe) to the screw GND of the board (black probe): **+12 V. If it shows −12 V, + and − are swapped: unplug.** Only then switch ON, and measure + on Vin.
2. [Load the firmware](../../polar-base/firmware/README.md#the-polar-base-light), with the build of **this base and of your board**: `hemy_light_e4_v13` or `hemy_light_e4_v10`. The one of the large base has other gears and other limits.
3. Switch OFF, wait 10 s, plug both motors in, switch ON. Send `service on`, then `motor x 1` and `motor y 1`, with the [small program](../../polar-base/firmware/README.md#the-small-program). **Each motor must make exactly one turn.** If the **azimuth** motor makes half a turn, the settings do not reach the drivers: wrong build, or jumper caps missing. Stop there, even if the altitude motor makes one turn: it does so without its settings, too.
4. **Direction,** seen on the end of the shaft: `motor x 1` must turn the azimuth motor **clockwise**, and `motor y 1` the altitude motor **anticlockwise**. If they do not: `invert x 1` or `invert y 1`. With two equal motors and equal leads, both are wrong or none.
5. **Check the real current, once per motor.** Fix the pulley PL-K02 on the shaft, wind a cord round it, and hang the luggage scale on the cord. Send `service on 600`, then `motor x 10`, about one minute (`motor y 10` for the other motor). Read the scale **while the motor turns**: at rest it holds almost nothing. It must slip at about **3 kg**. About 1.8 kg: the resistors are R220, [too weak](order.md#which-board). About 6 kg: the motor gets twice the current, because the firmware is set to 0.22 and the resistors are R110. In both cases, stop there.
6. **Heat.** Lid closed, altitude motor: it gets the larger [current](#currents). Send `service off`, `rod 104` and `gap 24 middle`. On the page of the board, tab **Move**, type 180 as the step and press ALT + and ALT − in turn for 5 minutes, about 30 s for each move. Open: the heat sink must stay below 70 °C (our limit). Hotter: fit the fan under the lid, blowing in, on the 12 V pins beside `MOT X`.

### Currents

| Motor | Altitude | Azimuth |
|---|---|---|
| 0.45 N·m at 1.5 A | **1200 mA** | **1000 mA** |

The firmware starts with them. `current 1000 1200` sets them: azimuth first. It refuses more than 1100 and 1350 mA. These limits come from the force at a metal stop, not from the label of the motor.

## Altitude motor

The yoke has its [two M5 threads](../build.md#work-at-home), and the belt PL-K24 already hangs round the altitude wheel. If not, the yoke must come out first: [another rod](../use.md#another-latitude) tells how.

Telescope off. Mount and base off the tripod, on a table, base near 48°. **South side over the edge of the table: the motor hangs up to 9 mm lower than the base.** Edge of the table 50 to 70 mm south of the centre. **A second person holds the mount.** Main switch OFF.

<img src="../pictures/motors-exploded.png" width="900" alt="The motor kit taken apart">

1. **On the bench.** Motor under the bracket PL-K21, shaft up, **lead to the east**, four screws PL-K26, 0.6 N·m. Pulley PL-K02 on the shaft, set screws toward the motor: **27.4 mm** from the face of the motor to the upper end of the pulley. The shaft then goes 12 mm into it. One set screw on the flat, tighten both.
2. Two washers PL-K27 on each screw PL-K22.
3. Bring the motor up from below, and lay the belt round its pulley. Foot of the bracket against the south face of the yoke, one shim PL-K25 behind each screw, two screws PL-K22, 3 mm key, **3 N·m**.
4. **Belt.** Turn the altitude wheel by hand over one full turn. The belt must be tight everywhere, and the wheel must not get hard at any place. Under a finger, the belt gives about 1 mm. Too loose: thicker shims. Too tight: thinner ones. Set it where the wheel feels hardest.
5. Turn over the whole range. The motor and the bracket touch nothing.
6. Paint line across both screws. Cable tie round the lead, on the bracket.

**Only with a rod that has its washer and its sleeve on it:** rod 111 with PL-P05 up to 47.8° of latitude, rod 104 with PL-P16 up to 50.9°. The sleeve is the stop that keeps this motor away from the telescope. **Never with the rod 91.** To make the rod 104: a rod of 120 mm, sawn to 113, as in [the rod for your latitude](../build.md#the-rod-for-your-latitude).

## Azimuth motor

**Only from 40° of latitude.** Below, it stands in the way of the saddle knobs.

1. **On the bench.** Motor on the plate PL-K23, four screws PL-K07 through the slots, from the other side, loose. The two rows of holes point away from the lead. Pulley PL-K02 on the shaft, set screws toward the motor: **18.9 mm** from the face of the motor to the outer end of the pulley. One set screw on the flat, tighten both.
2. Lay the belt PL-K03 over the azimuth wheel and over the pulley of the motor.
3. Plate on the outside of the **west** cheek, motor to the outside, lead down. On each of the three screws PL-K19, from outside to inside: plate, **three washers PL-K20,** spacer PL-K18, cheek. **1.5 N·m, not more:** only 4.6 mm of thread hold. Never forget the washers: the head of the azimuth screw turns 1 mm behind the plate.
4. **Belt.** Hook the luggage scale to the motor and pull it away from the wheel, along the plate, with **2.5 kg** (our choice). Tighten the four screws PL-K07, 0.6 N·m.
5. Turn the wheel by hand from stop to stop, five times. It must turn easily, and the belt must stay in the middle of the pulley. At both ends, you must not be able to lift the belt over a tooth with your fingers.
6. Paint line across the three screws PL-K19.

## Box and leads on the tripod

1. Box on a tripod leg, cable slots up, lid to the outside, two straps. **Main switch within reach of your hand** when you stand beside the telescope.
2. Each lead hangs in a loop below the slots before it goes in, so that dew drops off.
3. Turn the azimuth from stop to stop by hand: belt and motors must not touch the tripod head or a leg. West and south, look at the hinges and the clamps of the legs: the altitude motor hangs up to 9 mm below the plane of the tripod top, and so does the lead of the azimuth motor.
4. Turn both wheels over the whole range by hand, and RA and DEC over theirs. No lead may pull, or come near a belt or the saddle.

## Room for the telescope

Main switch of the box OFF. Telescope on, balanced in DEC, a hand on the tube. Move the mount with its own buttons, slowly.

1. Bring the telescope to the **west** side, RA step by step up to the end that you will use.
2. At each step, turn DEC through its whole range. Look at the tube, the dovetail plate, the camera and their cables.
3. **Nothing may come closer than 5 mm** (our choice) to the azimuth motor, its lead or its belt. If something does: [what to do](README.md#if-the-telescope-comes-too-close).

Do it again with each new telescope or camera.

## Tests with power

**Telescope and counterweight off.** Hand on the main switch.

1. Put the base in its middle, measure the gap, and [tell the firmware](use.md#tell-the-base-where-it-stands).
2. In KStars, or with the arrows of the page: move 1° up, down, east and west. The base goes the right way, and comes back to the marks within the play.
3. **Soft limits.** Go step by step to each end. The motor must stop before the metal. What is left is small: about 0.4 turn of the altitude wheel at the upper end, 1 turn at the lower end, and 0.3 turn of the azimuth wheel. Measure it by hand, switch OFF. Nothing left: [measure the gap again](use.md#tell-the-base-where-it-stands).
4. **With the telescope on, tube held:** the same moves in small steps, between 43 and 48° for example. Look at the tube and at the tripod legs all the time.
5. Look at every paint line.

## Take the motors off

Main switch OFF, leads out of the board. Two screws PL-K22 for the altitude, three screws PL-K19 for the azimuth. Hold the motor: it falls. The belt of the altitude stays round its wheel: tie it to the yoke so that it does not catch anything. The base works by hand as before. You can take off one motor alone. When a motor goes on again, look at its belt.

**Next:** [Use the motors](use.md).
