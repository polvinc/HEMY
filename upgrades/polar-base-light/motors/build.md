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

**Tools:** hex keys 1.5, 2.5 and 3 mm (the 3 mm one at least 100 mm long), soldering iron, multimeter, luggage scale, thin cord, caliper, paint pen, small flat and cross-head screwdrivers, wire stripper, a thermometer up to 100 °C, five strips of copy paper, and the [tools of the base](../build.md#tools). For the small screws (0.2 to 0.6 N·m), a torque screwdriver. Or pull the key with the luggage scale: force = torque / arm. On an arm of 20 mm, 0.6 N·m is 30 N (3 kg).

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
   | E4 `MOT X` | azimuth motor |
   | E4 `MOT Y` | altitude motor |

5. **The two coils of a motor:** find them with the multimeter, 2 to 3 Ω inside a coil, no contact between the coils. On the board, the pins A2 and A1 belong to one coil, B1 and B2 to the other. Do not trust the colours.
6. A V1.0 board needs two jumper caps for the serial line: see [the board versions](../../polar-base/motors/order.md#before-you-buy-which-board-version).
7. Red paint beside the switch on the side ON.

## First power-up, motors on the table

Motors unplugged, nothing on the base.

1. USB unplugged. Multimeter at the fuse holder, switch ON, battery unplugged: no lasting contact between + and −. **Switch OFF.** Plug the battery in. Measure from the battery side of the main switch (red probe) to the screw GND of the board (black probe): **+12 V. If it shows −12 V, + and − are swapped: unplug.** Only then switch ON, and measure + on Vin.
2. [Load the firmware](../../polar-base/firmware/README.md#the-polar-base-light), with the build of **this base and of your board**: `hemy_light_e4_v13` or `hemy_light_e4_v10`. The one of the large base has other gears and other limits.
3. Switch OFF, wait 10 s, plug both motors in, switch ON. Send `service on`, then `motor x 1` and `motor y 1`, with the [small program](../../polar-base/firmware/README.md#the-small-program). **Each motor must make exactly one turn.** If the **azimuth** motor makes half a turn, the settings do not reach the drivers: wrong build, or jumper caps missing. Stop there, even if the altitude motor makes one turn: it does so without its settings, too.
4. **Direction.** For a positive number, both motors must turn **clockwise, seen on the end of the shaft**. If not: `invert x 1` or `invert y 1`.
5. **Check the real current, once per motor.** Fix the pulley PL-K02 on the shaft, wind a cord round it, and hang the luggage scale on the cord. Send `service on 600`, then `motor x 10`, about one minute (`motor y 10` for the other motor). Read the scale **while the motor turns**: at rest it holds almost nothing. It must slip at about **3 kg**. About 1.8 kg: the resistors are R220, [too weak for the altitude](order.md#which-board). About 6 kg: the motor gets twice the current, because the firmware is set to 0.22 and the resistors are R110. In both cases, stop there.
6. **Heat.** Lid closed, altitude motor: it gets the larger [current](#currents). Send `service off`, `rod 104` and `gap 30 middle`. On the page of the board, tab **Move**, type 180 as the step and press ALT + and ALT − in turn for 5 minutes, about 30 s for each move. Open: the heat sink must stay below 70 °C (our limit). Hotter: fit the fan under the lid, blowing in, on the 12 V pins beside `MOT X`.

### Currents

| Motor | Altitude | Azimuth |
|---|---|---|
| 0.42 to 0.45 N·m at 1.5 A | **1200 mA** (the firmware starts with it) | **700 mA** |
| 0.41 N·m at 1.7 A | 1350 mA | 800 mA |

Set them with `current 700 1200`: azimuth first. The firmware refuses more than 800 and 1350 mA. These limits come from the force at a stop, not from the label of the motor. **Never more than 1200 mA with a motor of 0.42 to 0.45 N·m:** if it is blocked, a tooth of the pinion can break (calculated).

## Altitude motor

Telescope off. Mount and base off the tripod, on a table, base near 48°. **South side over the edge of the table: the altitude motor hangs up to 7.5 mm lower than the base.** Edge of the table 50 to 65 mm south of the centre. **A second person holds the mount.** Main switch OFF.

<img src="../pictures/motors-exploded.png" width="900" alt="The motor kit taken apart">

1. **On the bench.** Motor under the bracket PL-P08, **plug to the east** (to the north it touches the tripod, to the south it comes too close to the telescope), two screws M3x8 with washers in the two slots, loose. Push the nut M3 into the pinion PL-P07 from below. Push the pinion on the shaft, hand knob up, with **0.5 mm** (five strips of copy paper) between pinion and bracket. Its flat must meet the flat of the shaft. The set screw only keeps it from sliding: 0.2 N·m, just tight.
2. **Nut strip PL-P09.** Two nuts M4 in its pockets, with a little grease so that they stay in. Pockets toward the yoke. Bring it in **from above, between the yoke and the tilt plate,** to the north face of the yoke, below the wheel. Press **one end** of it with a finger, close to a cheek.
3. Bracket on the south face of the yoke. Two screws M4x30 from the south, 3 mm key, **0.6 N·m**: first the one at the end that you press, then the other.
4. **Play of the gear.** Push the altitude wheel to the north, away from the motor. Put a strip of copy paper between the teeth. Push the motor in until the paper is held, tighten the two screws M3x8 from above, 2.5 mm key. Turn the paper out by hand.
5. Turn the wheel by the pinion knob over the whole range. **You must feel the play of the teeth everywhere, and no hard spot.** If not, do step 4 again at the tightest place.
6. Cable tie through the hole in the rib of the bracket, round the lead.

**Only from 20 to 50° of latitude,** with the rod of 104 or 122 mm and **its washer and its sleeve on it**: PL-P05 or PL-P06. The sleeve is the stop that keeps this motor away from the telescope.

## Azimuth motor

1. **On the bench.** Pulley PL-K02 on the shaft, teeth away from the motor: **19.5 mm** from the motor face to the outer end of the pulley. Tighten both set screws, one of them on the flat if the flat is long enough.
2. Push two nuts M4 to the bottom of the two hexagon holes of the bracket PL-P10. **Pull each one into its seat with a screw M4 from the other side, put a small drop of glue behind it, not on the thread, and take the screw out when the glue is dry.** Without glue, the screw pushes the nut away later. Hold the belt in the gap of the bracket. Push the motor in, plug to the south, so that its pulley goes through the belt. Four screws M3x8.
3. Bracket on the outside of the **west** cheek. Clamp plate PL-P11 inside, behind the north window. Two screws M4x35 from inside: the long 3 mm key goes through the window of the other cheek. Only finger tight.
4. Lay the belt over the azimuth knob, from outside.
5. **Turn the base to its +6° end:** pole end toward the **east**, knob anticlockwise. Hook the luggage scale to the motor, pull away from the knob with **1 kg**, and tighten the two screws, **0.5 N·m**: more breaks the plastic. **Tighten them again to 0.5 N·m after one day.** Never set the belt in the middle: at the +6° end it would then be far too tight.
6. Turn the knob by hand from stop to stop, five times. It must turn easily, and the belt must stay in the middle of the pulley. Go back to the +6° end and **set the belt again with 1 kg:** the azimuth screw can slide a little in its hole.
7. **At the west end the belt is at its loosest.** There, you must not be able to lift it over a tooth of the pulley with your fingers. If you can, set it again.
8. The nut of the west pivot must stay free for a 13 mm spanner, and its paint line visible.

## Box and leads on the tripod

1. Box on a tripod leg, cable slots up, lid to the outside, two straps. **Main switch within reach of your hand** when you stand beside the telescope.
2. Each lead hangs in a loop below the slots before it goes in, so that dew drops off.
3. Turn the azimuth from stop to stop by hand: belt and motors must not touch the tripod head or a leg. On the west side, look at the hinge and the clamp of the leg under the azimuth motor: this motor is only 0.25 mm above the plane of the tripod top.
4. Turn both wheels over the whole range by hand, and RA and DEC over theirs. No lead may pull, or come near the gear, the belt or the saddle.

## Room for the telescope

Main switch of the box OFF. Telescope on, balanced in DEC, a hand on the tube. Move the mount with its own buttons, slowly.

1. Bring the telescope to the **west** side, RA step by step up to the end that you will use.
2. At each step, turn DEC through its whole range. Look at the tube, the dovetail plate, the camera and their cables.
3. **Nothing may come closer than 5 mm** (our choice) to the azimuth motor, its plug or its belt. If something does: [what to do](README.md#if-the-telescope-comes-too-close).

Do it again with each new telescope or camera.

## Tests with power

**Telescope and counterweight off.** Hand on the main switch.

1. Put the base in its middle, measure the gap, and [tell the firmware](use.md#tell-the-base-where-it-stands).
2. In KStars, or with the arrows of the page: move 1° up, down, east and west. The base goes the right way, and comes back to the marks within the play.
3. **Soft limits.** Go step by step to each end. The motor must stop before the end: about 1.5 turns of the altitude wheel are left, and ½ turn or more of the azimuth knob. Measure it by hand, switch OFF.
4. **With the telescope on, tube held:** the same moves in small steps, between 43 and 48° for example. Look at the tube and at the tripod legs all the time.
5. Paint lines on the two screws M4 of each bracket.

## Take the motors off

Main switch OFF, leads out, two screws M4 per motor. The base works by hand as before. You can take off one motor alone. When the azimuth motor goes on again, [set its belt again](#azimuth-motor).

**Next:** [Use the motors](use.md).
