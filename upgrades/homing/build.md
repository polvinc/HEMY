[Home](../../README.md) · [All upgrades](../README.md) · [Homing kit](README.md) · [Buy](buy.md) · **Build** · [Use](use.md) · *[En français](build.fr.md)*

# Build the Homing kit

The [Power](../power/README.md) and [Saddle](../saddle/README.md) kits are already in the mount. No telescope until the end.

**Tools:** those of the two kits, a 1.5 mm hex key, a fine soldering iron, a magnifier.

## 1. Open the mount

1. With the motors, bring the mount home: saddle on top, groove parallel to the RA axis.
2. Seen from behind, base side, **turn both axes 45 to 55° to the right** ([picture](#6-first-homing)): the flags will then clear the sensors.
3. Unplug the supply and USB. Lay the mount on its saddle side, axes unmoved.
4. Mark the + of `IN1` and the motor plugs. With a second person, open the top plate, by 6 cm at most, and [take the cradle out](../power/use.md#take-the-cradle-out). Unplug the motors, take the top plate away.
5. Put lateral plate A back, then take lateral plate B off: the frame always keeps one.

## 2. Solder and test the sensors

<img src="pictures/wiring.svg" width="800" alt="Top: pads H1 of the main board, between the two motor terminals, with the wires of the RA and DEC cables. Bottom: the sensor board, its slot, its red LED and the four contacts of its connector J1">

**With the [link board](../saddle/link-board.md),** follow its page in place of steps 6 and 7.

6. Cut the plug off one end of each cable. Keep 250 mm for RA, 200 mm for DEC. Solder them to the pads `H1`. Pin 1 is the only square pad.

   | Contact of the plug | Usual colour | RA cable | DEC cable |
   |---|---|---|---|
   | 1, ground | black | pin 1 | pin 2 |
   | 2, 5 V | red | pin 7 | pin 8 |
   | 3, unused: insulate | blue | – | – |
   | 4, signal | yellow | pin 3 | pin 4 |

7. Check with a multimeter: trust the contacts, not the colours. These pairs must **not** beep: 1-7, 1-3, 3-4, 3-5, 2-4, 4-6, 5-7, 6-8.
8. Main board on an insulating surface, without motors, brake or `IN1`: feed its round jack with 12 V, limited to **1 A**. On each plug, measure **5 V** between contacts 2 (+) and 1 (−).
9. Switch off, plug in the sensor boards, switch on. The red LED is **off** when the slot is empty, **on** with the edge of a flag in it. Unplug everything.

## 3. Prepare the brackets

10. Screw each board to its bracket, sensor towards the axis: two M2x5, gently.
11. Centre two M2 nuts in each clamp bar with an M2x10, glue their sides, take the screws out.
12. Plug in the **DEC** cable, glue on the side of the plug. Lay its wires flat on the arm, facing the DEC motor, under one turn of polyimide tape 25 to 30 mm from the plug. Mark the cable 42 mm after the tape.
13. Try each flag on the spare tube of its kit: its tongue enters the notch with a light push.

## 4. Fit the parts

<img src="pictures/fit.png" width="900" alt="Order of the movements. Left, RA: the bracket slides towards the axis, then sideways onto its brass spacer, and the clamp bar closes it. Right, DEC: the bracket goes down, then sideways onto its spacer, and the clamp bar goes down on the side of the motor">

*Left: RA, through the opening of lateral plate B. Right: DEC, from the top.*

14. Do the card test of both kits one last time: the flags will hide this gap.
15. **RA flag:** pass it over the wires, half disc towards the bottom plate, tongue above the notch. Press it down with a wooden stick. The thin end of the gauge (0.6 mm) slides between flag and pulley, all around.
16. **RA cable:** lay the main board less than 5 cm from the mount. Pass the plug between the RA motor and the large DEC pulley, under the DEC motor, out through the opening of lateral plate B. Plug it in, glue on its side.
17. **RA bracket:** take the free spacer of the brake, on the saddle side. Slide the bracket towards the axis, 3 mm beside it, then sideways onto it. Clamp bar, two M2x10.
18. **Set it with both gauges:** the thin end flat between bracket and pulley, the thick end (1.6 mm) upright between the tips of the sensor and the hub. Tighten by turns, with two fingers. About 1 mm must stay open between the halves.
19. **DEC flag:** over the wires and the USB adapter, half disc towards the RA motor.
20. **DEC bracket:** take the spacer near the top plate, next to the pivot screw of the DEC motor: the others move with the belt tension. Set it as in step 18.

## 5. Check, glue, close

21. Gauges out. Turn the large RA pulley by hand, 12 turns further from home. The DEC belt must pass above the flag, 0.6 mm away.
22. Bring each axis back past home: 32 turns for RA, 20 for DEC. **The slot is empty before home, holds the half disc after it.** If DEC does the opposite, turn its flag by half a turn.
23. Glue each hub to its tube with one drop, never on the disc or the wires. When it is dry, bring both axes home by eye.
24. Tape the RA cable flat under the DEC motor. Mark it 68 mm after the tape, then lead it up between the motors, never beside lateral plate B.
25. Put lateral plate B back: it must not touch the RA bracket. If it touches, loosen the clamp, turn the bracket slightly away from the plate and set both gauges again (step 18). Take lateral plate A off. Put back the [USB cable](../saddle/build.md#lay-the-cables), then the [cradle](../power/build.md#tie-the-wires-and-push-the-cradle-in). Keep 2 mm between flags and wires. The card no longer passes: check by eye that the hubs are centred in the pulleys.
26. Tie both sensor cables with the motor cables, **marks under the tie**. Longer, they could touch the DEC pulley. Tie pulled tight, its head on the side away from the DEC bracket. **Check the + of `IN1` before you plug it in:** reversed, it can destroy the board. [Close the top](../saddle/build.md#close-the-mount) and lateral plate A.

## 6. First homing

> [!WARNING]
> Without the bottom plate, **the fuse board is live and bare:** hands away. Supply limited to 1 A, then to 5 A before tracking.

27. Do the [multimeter checks](../power/build.md#before-the-telescope). Stand the mount up on its Vixen plate, the cradle held with tape.
28. Set `HEMY_KIT_HOMING` to `ON` (never without the sensors) and [flash](../../firmware/README.md).
29. Put the mount home by eye, switch on, wait for the date and time. Click **Home (Reset)**, then start tracking. **You must hear the RA brake release.** If not, do not move RA: unplug, check `P3`.
30. Turn both axes by 20°, then send `:hD#` in the Serial Monitor. To the right: `0,0`. To the left: `1,1`.

    <img src="pictures/flags.svg" width="800" alt="The mount seen from behind. Axis to the right: LED off, 0. Axis to the left: LED on, 1. The same for RA and DEC">

31. Turn RA, then DEC, by 90° on each side. Nothing may rub.
32. From 20°, click **Find Home**, finger on **STOP**. Each axis must turn towards home and stop there. Start tracking again, try the other side, then 90°.
33. **Test the guard.** Turn RA 20° to the right with the buttons, unplug, then turn it by hand to 20° on the left: 11 turns of its large pulley. Switch on, start tracking, click **Find Home**: nothing may move. After **Home (Reset)** and tracking, it works.
34. Unplug, take the tape off, close the bottom plate: a strip of paper must slide between it and the wires.

## If a sensor does not answer

| You see | Look at |
|---|---|
| LED always off | sun, halogen lamp, no 5 V, flag that lets infrared through: aluminium tape |
| LED always on | dust or a wire in the slot, sensor soldered the wrong way round |
| `:hD#` never changes | signal wire, or RA and DEC swapped on `H1` |
| `:hD#` gives the opposite | flag, or home itself, wrong by half a turn |
| `:hD#` answers a single `0` | `HEMY_KIT_HOMING` is not `ON` |
