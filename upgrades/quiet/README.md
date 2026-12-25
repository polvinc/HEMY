# Quiet kit – a quieter mount

*[En français](../../archive/french-guides-2026-12/kits/quiet/README.fr.md) · [All kits](../README.md)*

With the v2.0 settings, a slew makes two sounds: a **whistle** around 7 to 14 kHz, from the way the motor drivers switch the current, and a **tone** near 780 Hz, from the steps of the motors. This kit removes the first and weakens the second. It has three parts. Start with the first one: it is free, and it may be enough.

| Part | What you do | Cost | Status |
|---|---|---|---|
| [A. Settings](#a-settings) | Change one line and flash | 0 | Compiles. Not tested on a mount |
| [B. Motors](#b-motors-option) | Replace the RA motor. For the DEC motor, no procedure exists yet | about €10 per motor | Calculated. Not tested |
| [C. Damping](#c-damping-option) | Stick butyl sheet inside three panels | about €5 | Calculated. Not tested |

The price of silence: slews go from 2.0 to **1.25°/s**. A 90° goto takes about 76 s instead of 48 s. Tracking does not change.

> [!IMPORTANT]
> All torque and noise figures are calculated. Do not expect total silence, and do the [stall test](#stall-test) before you put a telescope on the mount.
> **15 kg is not approved with these settings**, any more than with v2.0: keep to the [payload limit](../../README.md#limits-and-safety).

## Listen first

Take a phone, a sound recorder and a spectrum application, for example the *Audio Spectrum* experiment of phyphox. Put the phone 1 m from the mount, on its own support. Always use the same place, the same room and the same settings. **No telescope on the mount.** Compare before and after only: a phone does not measure true decibels.

1. Record 20 s with the mount off.
2. Record a 60° slew on each axis with your present firmware.
3. Send `:SX93,5#` (half speed, 1.0°/s) and record the same slews. The tone should become weaker; the whistle should stay.
4. Send `:SX93,3#` to go back to normal speed.

If step 3 already makes the mount much quieter, part A will help you.

## A. Settings

1. Open [`Config.h`](../../mount/firmware/OnStepX/Config.h). Near the top, find `HEMY_KIT_QUIET` and set the value for your motors:

   | Value | RA motor | DEC motor | Motor current |
   |---|---|---|---|
   | `0` | – | – | Kit off, v2.0 settings |
   | `1` | 17HM15-0904S (v2.0) | 17HM15-0904S (v2.0) | 0.8 A |
   | `2` | 17HM15-1684S | 17HM15-0904S (v2.0) | 1.68 A on RA, 0.8 A on DEC |
   | `3` | 17HM15-1684S | 17HM15-1684S | 1.68 A |

   > [!CAUTION]
   > Never use `2` or `3` if an axis set to 1.68 A still has a v2.0 motor. This motor is made for 0.9 A and would overheat.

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

## B. Motors (option)

The **17HM15-1684S** has the same size and the same 0.9° step as the v2.0 motor, but a winding that needs much less voltage. It gives back some torque in reserve, and lets you go faster in quiet mode. One motor on RA is the most useful step.

| | v2.0: 17HM15-0904S | Kit: 17HM15-1684S |
|---|---|---|
| Rated current | 0.9 A | 1.68 A |
| Inductance | 13 mH | 4.6 mH |
| Resistance | 5.3 Ω | 1.7 Ω |
| Shaft | 5 × 22 mm | 5 × 24 mm, 15 mm flat |
| Wires | about 300 mm, measure yours | 500 mm |

The shaft is 2 mm longer: about 2 mm of space is left at its tip (3D model). The flat starts 2 mm further from the motor: it is **too far** for the pulley screws. You lengthen it with a file, in step 15 below.

### Replace the RA motor

**Only the RA motor is described.** For the DEC motor, the saddle must come off too, and its cables must go back through the belt: no procedure exists yet.

You need to open the bottom plate, lateral plate A, and the top plate with the main board. A second person must hold the top plate while you connect the wires. Plan for 2 to 4 hours, and more with the Power or Saddle kit (estimate).

Tools: those of the [rules for every kit](../README.md#rules-for-every-kit), a caliper, a fine flat file, a 5.5 mm spanner, a small flat screwdriver for the terminals (handle 20 mm thick at most), a wire stripper, ferrules with their pliers, and tape. You also need new zip ties: two of 2.5 × 100 mm for the motor cables; without the Power kit, a small one for the brake wires; with the Power kit, two of 2.5 × 150 mm and two of 2.5 × 100 mm, and two spare of each; with the Saddle kit, two of 3.6 × 300 mm, and two spare. If the cable of the Wi-Fi antenna is loose, add one adhesive tie base, 12 × 12 mm and 5 mm high at most, and one 2.5 × 100 mm tie. For the brake wires, if they have none yet, get 15 mm of soft sleeve, 3 to 3.5 mm inside, and polyimide tape. With the Power kit, get its two 10 mm spacers ready too. With the Power or Saddle kit, also get what you need to repeat their checks: 0.5 mm card, 1 mm strip, paper strip, lamp, small mirror, wooden stick, long-nose pliers and polyimide tape. For the brake test at the end, you need a luggage scale and a stiff bar.

**Open the mount**

1. Take the telescope off and unplug the supply. With the Power or Saddle kit, first bring the mount to its home position with the motors, so that no wire is twisted. Lay the mount on its saddle side, on something soft, with the bottom plate facing up.
   **With the Counterweight kit,** do steps 1 to 6 of [Open the mount later](../counterweight/README.md#open-the-mount-later) in the Counterweight kit guide instead: they take off the telescope, the weight, the bar, the counterweight plate and the bottom plate A06, in this order. Then go on here with step 3.
2. Remove the bottom plate A06 (2 M4x6 and 2 M3x5).
3. Remove lateral plate A (A03): 3 M4x6 and the small M3 screw at its top. The main board passes less than 0.1 mm from it (calculated) and can catch on it when the top plate moves.
4. **First cut the tie round the folded motor cables, above the RA motor,** if there is one: otherwise these cables pull on their terminals when the plate opens. Then remove the 2 M4x6 of the top plate A05, and the small M3 screw at the top of lateral plate B. **Leave the 2 M3x5 of the top plate:** they hold the two small cubes, which must come up with it. Also leave the screws of the board and of the handle. **With the Saddle kit, also cut the two long ties of the USB cable,** round the body of the RA motor: between these ties and the adapter, the cable has no slack. With the Saddle kit but without the Power kit, also unstick the slack of the lead to IN1, behind the DEC motor.
5. Open the top plate **like a door with its hinge on the saddle side**. Its edge on that side stays about 5 mm from its place. Its edge on the side of the opening moves out by **6 cm, no more**, less if a wire goes tight. A second person holds it there. This position is calculated, nobody has tried it. Take a photo.
6. In this order:
    - if there is a USB adapter, remove its corner screw and unplug it from U13. With the [link board](../saddle/link-board.md), unplug its USB plug (J2) and both sensor plugs first;
    - if a cable is held under the screw of the Teensy, take this screw out, free the cable, then put the screw back. Hold the Teensy flat with a finger: without its screw, it can lift;
    - if a plug is still on IN1, mark its + side and unplug it;
    - unscrew the 2 brake wires from P3. The screwdriver comes from the opening, above the RA motor;
    - cut the tie that holds the motor cables to the spacer of the adapter and, if there is one, the thin tie of the brake wires, between the two motors.
7. Rest the top plate, open, beside the mount, on something that does not conduct. Unscrew the 8 motor wires, and note their order. **With the Homing kit,** the cables of the two sensors join this board to their brackets. Then leave the plate less than 5 cm from the mount, do step 8, and take both brackets off. You will put them back and set them with chapter 4 of [its guide](../homing/README.md#4-fit-the-parts-on-the-mount), before step 25. Take the top plate away with its board. If the cable of the Wi-Fi antenna is loose, tie it now: rule 10 of the [rules for every kit](../README.md#rules-for-every-kit).
8. **Only with the Power kit,** take the cradle of the fuse board out: do steps 3 to 5 of [Take the cradle out](../power/README.md#take-the-cradle-out), in its guide.
9. Cut any other tie that holds a wire or a cable to the RA motor.
10. **Only with the Power kit,** bring the free end of the `INPUT` cable back through the loop of the belt. The rest of the cable stays in its tube, fixed to the flange.

**Change the motor**

11. **From here RA is free: nothing may be on the mount.** Loosen the M3x35 screw (S15) of the motor support. Its head is outside, under main frame A: use the 2 mm key with the short arm. Hold the nut, inside, with the 5.5 mm spanner. Take off the nut and the washer, then pull the screw 10 mm towards the Vixen plate: the support is free. This plate stops the screw from coming out completely, which is normal.
12. Remove the 2 M3x16 screws (S13) of the motor support. One is under the motor.

    > [!WARNING]
    > These two screws also close the reducer housing. Keep all the other screws of the main frame tight, do not pull on the large pulley, and refit these two the same day.

13. Take the belt off the 70-tooth pulley and bring the motor to the opening.
14. On the old motor, measure the gap between the motor face and the 20-tooth pulley (C02): about 2.5 mm expected. Write it down. Then take off the support, the belt, the pulley and the 3 spacers (C11).
15. Lengthen the flat of the new shaft with a fine file, up to 4.5 mm from the motor face and 0.5 mm deep: 4.5 mm of the shaft is left. Hold the shaft pointing down and cover the bearing with tape: no chip may enter it.
16. Put the pulley on the new shaft, with the gap that you wrote down. Look through the hole of one set screw: the flat must fill the hole. Tighten this screw on the flat, with threadlocker.
17. Screw the 3 spacers onto the new motor. Its cable must leave on the same side as before: on the mount, towards the DEC motor.
18. **Put the belt around the pulley, then** screw the support on (3 M3x12, S12): afterwards, the belt no longer goes in. See [step 4 of the assembly guide](../../mount/assembly.md#step-4-fit-the-ra-motor-the-brake-unit-and-the-belt).
19. Cut the new wires to the length of the old ones, strip 5 mm and fit ferrules.
20. Find the two coils of the new motor with a multimeter: the two wires of one coil read about 1.7 Ω. Mark each pair.

**Close the mount**

21. **Only with the Power kit,** pass the end of the `INPUT` cable through the loop of the belt again.
22. Put the motor back with its 2 M3x16 and its M3x35, and the belt on the 70-tooth pulley, as in the same step 4, from point 7. Skip points 9 and 10: the brake has stayed in place. Tighten the belt evenly, just enough for it not to skip teeth, then do the checks at the end of that step.
23. **Only with the Saddle kit,** pass two new 3.6 × 300 mm ties round the body of the RA motor and the USB cable, as in its guide: [Lay the USB cable under its two ties](../saddle/README.md#lay-the-usb-cable-under-its-two-ties). Close them by a few teeth only: you tighten them in step 29.
24. Leave lateral plate A off, with or without the Saddle kit: it goes back after the top plate.
25. **Only with the Power kit,** put RA back in its home position: the two paint marks face each other, and the wires in the axis are not twisted. Then put the cradle back: thread two new ties B and C as in bench step 41 of its guide, then do steps 17 to 38 of [Tie the wires and push the cradle in](../power/README.md#tie-the-wires-and-push-the-cradle-in).
26. Rest the top plate, open, beside the mount, as in step 7. Connect one coil of the new motor to pins 1 and 2 of the RA terminal, and the other to pins 3 and 4. The colours may differ from those of the old motor. Connect the DEC motor as on your photo. **Without the Power kit,** also fit the sleeve of the two brake wires, if they have none yet, as in the first three points of step 20 of the [Power kit guide](../power/README.md#tie-the-wires-and-push-the-cradle-in).
27. A second person holds the top plate **open like a door by 6 cm**, as in step 5. If a wire or a cable goes tight, close the door a little: never pull on it. In this order:
    - tie the motor cables to the spacer of the USB adapter again, with a new tie, its head away from the DEC motor. **With the Homing kit,** also tie the cables of its two sensors there, each at its mark: step 21 of [its guide](../homing/README.md#both-axes);
    - screw the brake wires back to P3, either way round. **Without the Power kit,** hold them between the two motors with a new thin tie, with no loop on the side of the DEC pulley;
    - **check the + of IN1 with a multimeter, then push the plug in.** Put its cable back in the clip, under the screw of the Teensy, if it was there. **With the Power kit,** do steps 42 and 43 of its [guide](../power/README.md#close-the-top) instead;
    - if there is a USB adapter, plug it into U13 and put its corner screw back. Its hole must face its spacer. If not, the adapter is the wrong way round: take it out and turn it round.
28. Close the top plate as in step 45 of the [Power kit guide](../power/README.md#close-the-top), with or without that kit: it says where the slack of the wires goes, which edge must arrive first, and how to tie the motor cables. **With the Saddle kit but without the Power kit,** first fold the slack of the lead to IN1 flat behind the DEC motor again, and stick it there with polyimide tape. The small M3 screws of the lateral plates are **M3x5**. An existing mount can have M3x6 there: if their heads do not sit flat, shorten them by 1 mm or use M3x5. **Without the Saddle kit,** then do the [check of the cables](../README.md#check-the-cables-before-you-close), and put lateral plate A back with its 3 M4x6 and its small M3x5. Check that the frame is square before you tighten.
29. **Only with the Saddle kit:**
    - **with the Power kit, first hold the cradle with adhesive tape,** as in step 24 of the [Saddle kit guide](../saddle/README.md#plug-the-usb-adapter-in-and-close-the-top): nothing else holds it now;
    - lay the mount on lateral plate B, with the saddle past the edge of the table: it must turn freely;
    - [set the loop of the USB cable](../saddle/README.md#set-the-usb-loop): 44 mm between the upper tie and the end of the jacket, 45 mm at most (with the link board, use the lengths of [its page](../saddle/link-board.md#in-the-mount) instead). Tighten the upper tie, then the lower one, and do the checks of that section: a bad loop touches the DEC pulley;
    - do the [check of the cables](../README.md#check-the-cables-before-you-close);
    - put lateral plate A back with its 3 M4x6 and its small M3x5. Check that the frame is square before you tighten.
30. **With the Power or Saddle kit,** lay the mount on its saddle side again, opening upwards. If you held the cradle with tape, take it off. Do these checks before you close, supply still unplugged:
    - lay a strip of paper on the wires and the connectors near the opening, and hold the bottom plate in its place. The paper must still slide. If not, bend back the wire that presses;
    - **only with the Power kit,** check that the two 10 mm spacers are on the table. Then do the multimeter checks "Before any power" of its [guide](../power/README.md#check-before-you-put-a-telescope-on-it). Do not skip them.
31. Put the bottom plate back (2 M4x6 and 2 M3x5). **With the Counterweight kit,** follow the end of [Open the mount later](../counterweight/README.md#open-the-mount-later) instead: M4x12 and M3x12, through both plates. Fit the bar only after the brake test of step 34.
32. Set `HEMY_KIT_QUIET` to `2` (or `3` if both motors are new) and flash **before** you put any load on the mount.
33. Set the date, the time and your location, or wait for the GPS, then start tracking: before that, nothing moves. **You must hear the RA brake release.** If you do not, do not move RA: unplug the supply and check its two wires on P3. Then check the direction of rotation. If RA turns the wrong way, change `AXIS1_REVERSE` in `Config.h`.
34. **Do the [brake test](../../mount/assembly.md#step-18-test-the-brake-without-a-telescope) again, without a telescope.** The belt that you have just tensioned also carries the RA brake: a test passed before this work no longer counts.
35. Then do the [stall test](#stall-test).

### Go faster with new motors on both axes

This also needs a new DEC motor, which this guide does not describe yet.

Start at 1.25°/s. The real current of this motor in quiet mode is uncertain: a pessimistic calculation gives up to 3.5 A peak, for 2.4 A allowed.

1. After 10 slews, read the supply current and touch the motors.
2. If the current is steady and the motors are only warm, set `SLEW_RATE_BASE_DESIRED` to `1.5` in the `HEMY upgrade kits` section at the end of `Config.h`, flash and repeat.
3. Do the same at `2.0`. Near the payload limit, stay at 1.5.

## C. Damping (option)

A panel can act like a loudspeaker. Check that before you buy anything:

- during a slew, press some putty on the outside of one panel at a time, and listen;
- put the mount on foam. If it becomes much quieter, the tripod or the table is making the noise, not the mount.

If one panel clearly sings, stick foil-backed butyl sheet, **2 mm thick at most**, on its inside face. Heights are measured from the outer face of main frame A.

| Order | Panel | Patch | Position |
|---|---|---|---|
| 1 | Lateral plate B | 68 × 50 mm. **With the Power kit: 56 × 50 mm** | 20 to 70 mm high, 2 to 70 mm from the bottom plate. **With the Power kit: 14 to 70 mm**, or the patch would touch the foot of the cradle |
| 2 | Bottom plate, brake side. **Never with the Power kit** | 44 × 64 mm | 20 to 84 mm high, 3 to 47 mm from lateral plate B |
| 3 | Lateral plate A | 40 × 34 mm | 20 to 54 mm high, 3 to 43 mm from main frame B |

> [!CAUTION]
> **Keep the 35 mm next to the top plate bare on every panel.** The circuit boards are less than 1 mm from the bottom plate and from lateral plate A there, and the foil conducts electricity. Cover the cut edges with polyimide tape. If the Power kit is fitted or planned, leave patch 2 out: the cradle of the fuse board sits there, only 0.3 mm from the plate.

To stick a patch, follow the [rules for every kit](../README.md#rules-for-every-kit): no telescope, no counterweight, supply unplugged. **Take off one plate at a time, never both lateral plates together.**

1. Take the plate off:
   - patch 1: lateral plate B, held by 3 M4x6 and 1 small M3 screw. It cannot be stuck with this plate in place: only 4.1 mm is free behind the brake;
   - patch 2: bottom plate A06, held by 2 M4x6 and 2 M3x5. With the Counterweight kit, do steps 1 to 6 of [Open the mount later](../counterweight/README.md#open-the-mount-later) instead, and close as the end of that section says;
   - patch 3: lateral plate A, held by 3 M4x6 and 1 small M3 screw.
2. Stick the patch at the place given in the table, and cover its edges.
3. Put the plate back. Check that the frame is square before you tighten. The small M3 screw of a lateral plate is an M3x5. An M3x6 can stay if its head sits flat.

Do not put rubber under the motors or between the plates of the frame: the mount would become softer.

## Parts

| Part | Quantity | Price, December 2026 | Link |
|---|---|---|---|
| Stepper motor 17HM15-1684S (option) | 1, for RA | €9.79 each, before shipping | [StepperOnline](https://www.omc-stepperonline.com/nema-17-bipolar-0-9deg-32ncm-45-32-oz-in-1-68a-42x42x39mm-4-wires-17hm15-1684s) |
| Ferrules for the wires of this motor (option) | 4 | – | any electronics shop |
| Foil-backed butyl sheet, 2 mm, 20 × 20 cm (option) | 1 | £3.99, before shipping | [example](https://www.carinsulation.co.uk/products/sound-deadening-black-butyl-2mm-peacemat-for-car-or-camper-van-10-sheets) |
| Polyimide tape (option) | a few cm | – | any electronics shop |

## Go back to v2.0

Set `HEMY_KIT_QUIET` to `0` and flash. Then send `:SX93,3#` and `:GX97#`: the answer must be `2.0#`. This is meant for the v2.0 motors. A 17HM15-1684S would then get only about half of its current, so it would be much weaker: use it without a telescope only, or put the old motor back, with the same steps and the same tests.
