# Quiet kit: a quieter mount

[All upgrades](../README.md) · [Rules](../rules.md) · Options: [new RA motor](motor.md), [damping](damping.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

<img src="../pictures/kit-quiet.png" width="380" align="right" alt="Quiet kit on the mount">

With the v2.0 settings, a fast move to another target (a slew, or goto) makes two sounds:

- a **whistle** around 7 to 14 kHz, from the way the motor drivers switch the current;
- a **tone** near 780 Hz, from the steps of the motors.

This kit should remove the first and weaken the second. **Start with part A, on this page: it is free, and it may be enough.**

<br clear="right">

| Part | What you do | Cost | Work |
|---|---|---|---|
| **[A. Settings](#a-settings)** | Change one line of the firmware, the program inside the mount, and flash it. It compiles. Not tested on a mount | 0 | Easy |
| [B. Motors](motor.md), option | Replace the motor of RA, the axis that follows the sky. For the motor of DEC, the other axis, no procedure exists yet | about 10 EUR per motor | Medium to hard |
| [C. Damping](damping.md), option | Stick butyl sheet inside three panels at most | about 5 EUR | Easy to medium |

**The price of silence:** slews go from 2.0 to **1.25°/s**. A 90° goto takes about 76 s instead of 48 s. Tracking does not change. The settings work with every other kit: they change no part.

<!-- same: payload -->
**Weight: 10.7 kg at most at 48° of latitude, 9.8 kg at 43°,** telescope, camera and accessories together, until your own mount has passed the brake test. Calculated.

15 kg is not approved with these settings, any more than with v2.0. All torque and noise figures are calculated. Do not expect total silence, and do the [stall test](#stall-test) before you put a telescope on the mount.

## Listen first

Take a phone, a sound recorder and a spectrum application, for example the *Audio Spectrum* experiment of phyphox. Put the phone 1 m from the mount, on its own support. Always use the same place, the same room and the same settings. **No telescope on the mount.** Compare before and after only: a phone does not measure true decibels.

You send a command such as `:SX93,5#` from a computer: see [Check](../../mount/firmware/README.md#5-check) in the firmware guide.

1. Record 20 s with the mount off.
2. Record a 60° slew on each axis with your present firmware.
3. Send `:SX93,5#` (half speed, 1.0°/s) and record the same slews. The tone should become weaker; the whistle should stay.
4. Send `:SX93,3#` to go back to normal speed.

If step 3 already makes the mount much quieter, part A will help you.

## A. Settings

1. Open [`Config.h`](../../mount/firmware/OnStepX/Config.h) in [your copy of the firmware](../../mount/firmware/README.md#2-get-the-firmware). Near the top, find `HEMY_KIT_QUIET` and set the value for your motors:

   | Value | RA motor | DEC motor | Motor current |
   |---|---|---|---|
   | `0` | - | - | Kit off, v2.0 settings |
   | **`1`** | 17HM15-0904S (v2.0) | 17HM15-0904S (v2.0) | 0.8 A |
   | `2` | 17HM15-1684S | 17HM15-0904S (v2.0) | 1.68 A on RA, 0.8 A on DEC |
   | `3` | 17HM15-1684S | 17HM15-1684S | 1.68 A |

   **Never use `2` or `3` if an axis set to 1.68 A still has a v2.0 motor.** This motor is made for 0.9 A and would overheat.

2. Flash the firmware **without a telescope**: see the [firmware guide](../../mount/firmware/README.md).
3. Hold both axes and switch the mount on. The motors are powered one after the other for about one second each, and the RA brake opens for about 1.5 s.
4. Send `:GX92#`. The answer must be close to `32.143` (1.25°/s). Do not use `:GX97#` for this check: it has only one decimal and shows `1.2` or `1.3`.
   Then send `:GXA0#`. The answer must be `0`. If it is `1`, the motor currents come from the memory of the board and not from `Config.h`: follow [Update a mount that already works](../../mount/firmware/README.md#update-a-mount-that-already-works), but ignore its `2.0#` check.
5. Record the same slews again. The whistle should be gone, with a weaker tone near 490 Hz.
6. Do the [stall test](#stall-test).

What the option changes, on both axes:

| Setting | v2.0 | Quiet kit |
|---|---|---|
| Driver mode in slews | SpreadCycle | StealthChop, as in tracking |
| Microsteps in slews | 4 | 16 |
| Current in slews | 1000 mA | 800 mA (1680 mA with the new motor) |
| `SLEW_RATE_BASE_DESIRED` | 2.0 | 1.25 |
| `SLEW_RATE_MEMORY` | ON | OFF |

Calculated torque at the output is 44 to 45 N·m, against 20 N·m for the present payload limit.

### Stall test

A motor that stalls loses its position without any warning, and **the RA brake stays open**. This test checks that you have enough margin.

1. Fix a weight on the saddle that gives 1.3 times the torque of your telescope: for example, 1.3 times its mass at the same distance from the RA axis.
2. Clear the space around the mount. Put a solid prop under the arm: the brake may slip with this load.
3. Tape a laser pointer to the saddle, below eye level, and mark the spot on a wall 10 m away.
4. With cold motors, do 10 gotos of 60° in each direction, through the horizontal position. Come back to the mark each time.
5. Any lasting shift is a failure. One lost motor cycle moves the spot by only 1.8 mm: look closely.
6. Repeat on DEC, with its normal imbalance.

**If an axis stalls:** send `:Q#`, then **switch the power off**: the RA brake then locks. Hold the tube, because DEC has no brake. Align the mount again.

**If the test fails:** set `HEMY_KIT_QUIET` back to `0`, or use the fallback below.

<details>
<summary>Fallback: more torque, but the whistle is only reduced</summary>

In the `HEMY upgrade kits` section at the end of `Config.h`, with `HEMY_KIT_QUIET` set to `1`:

- set `AXIS1_DRIVER_DECAY_GOTO` and `AXIS2_DRIVER_DECAY_GOTO` to `SPREADCYCLE`;
- set `AXIS1_DRIVER_IGOTO` and `AXIS2_DRIVER_IGOTO` to `1000`. Each one is defined twice there: change the lines that read `800`, never those that read `1680`;
- set `SLEW_RATE_BASE_DESIRED` to `1.0`.

In `src/lib/axis/motor/stepDir/tmcStepper/StepperSPI.cpp`, in the TMC5160 part, add this line just after `((TMC5160Stepper*)driver)->begin();`:

```cpp
((TMC5160Stepper*)driver)->toff(3);
```

Flash. `:GX92#` must then answer about `40.179` (1.0°/s). Do the stall test again. This version compiles; it has not been tested on a mount either.

</details>

## Go back to v2.0

Set `HEMY_KIT_QUIET` to `0` and flash. Then send `:SX93,3#` and `:GX97#`: the answer must be `2.0#`. This is meant for the v2.0 motors. A 17HM15-1684S would then get only about half of its current, so it would be much weaker: use it without a telescope only, or [put the old motor back](motor.md#replace-the-ra-motor), with the same steps and the same tests.
