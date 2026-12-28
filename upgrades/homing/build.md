# Build the Homing kit

[All upgrades](../README.md) · [Homing kit](README.md) · [Order](order.md) · **Build** · [Use](use.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

Read [Before you start](README.md#before-you-start) first. You need everything of the [order page](order.md) on your table, and the Power and Saddle kits in the mount. **Do every check below without a telescope.**

| Chapter | What you do |
|---|---|
| [1](#1-bring-the-mount-to-the-right-position-then-open-it) | Turn both axes to the right position, open the mount |
| [2](#2-solder-the-cables-to-the-main-board) | Solder two cables to the main board |
| [3](#3-test-the-boards-on-the-bench) | Test the two sensors on the table |
| [4](#4-fit-the-parts-on-the-mount) | Fit the parts, tie the cables, close the top |
| [5](#5-firmware) | Set the firmware |
| [6](#6-check-the-flags) | Check the flags |
| [7](#7-first-homing) | First homing, then close the bottom plate |
| [After](#correct-what-is-left-optional) | Correct what is left (optional), then the [final checklist](#final-checklist) |

Each chapter has its own step numbers.

## Tools

Hex key 1.5 mm in L shape, tweezers, a flat wooden stick, a fine soldering iron with 0.5 mm solder and flux, a magnifier, a multimeter, a 12 V supply with an adjustable current limit, a strip of 0.5 mm card, adhesive tape, a lamp, a small mirror, and those of [all the kits](../rules.md#tools-for-any-work-inside-the-mount).

## 1. Bring the mount to the right position, then open it

1. With the motors, bring the mount to its home position: saddle on top, its groove parallel to the RA axis. Take the telescope and the counterweight off.
2. Stand **behind the mount**, on the side of its base. With the direction buttons, turn **both axes by 45 to 55° to the right**: the saddle leans to the right, then the front of the saddle points to the right. In this position, the open side of each flag will face its sensor. At less than 45°, the gauge of step 11 would hit the flag. Close to home, the connector of the RA board would hit it too.
3. Unplug the supply and the USB cables. Follow the [rules for every kit](../rules.md#rules-for-every-kit), but **leave the axes where they are**: do not bring them back to home.
4. Lay the mount on the saddle side, opening upwards, and take off the bottom plate A06.
5. Open the top plate A05 as in step 15 of [Build the Power kit](../power/build.md#prepare-the-wires-inside-the-mount), up to the point where the plate rests beside the mount. Lateral plate A comes off first, and the plate opens **like a door, by 6 cm at most**, while a second person holds it. Take a photo before you unplug anything, and mark the + wire of `IN1`.
6. Mark the plugs of both motors, then unplug them from the main board. Take the top plate away with its board. Wrap the USB adapter in insulating tape.
7. Take the cradle of the fuse board out: steps 3 to 5 of [Take the cradle out](../power/use.md#take-the-cradle-out), in the pages of the Power kit. They ask for the home position, but the angle of step 2 does not matter here.
8. Put lateral plate A back with its 3 M4x6 screws, then take off lateral plate B A04, the one on the brake side. The frame always keeps one of these two plates.

## 2. Solder the cables to the main board

The `H1` pads are between the two motor terminals: two rows of four holes. **Pin 1 is the only square pad.** They are the encoder inputs of the board: with this kit, no encoder can be connected.

<img src="pictures/wiring.svg" width="820" alt="Top: pads H1 of the main board. RA cable: black on pin 1, yellow on pin 3, red on pin 7. DEC cable: black on pin 2, yellow on pin 4, red on pin 8. Bottom: sensor board with the contacts 1 to 4 of its connector J1, contact 1 next to the end of the board">

> **With the [link board](../saddle/link-board.md) (prototype), do not solder these two cables:** the sensors plug into it, and only four wires go to `H1`. Follow [its page](../saddle/link-board.md#wires-to-h1): steps 5, 9 and 10. Step 10 connects the board for chapter 3.

Cut the plug off one end of each cable. Keep **250 mm for RA and 200 mm for DEC**. Then solder:

| Wire, usual colour | Signal | RA: H1 pin | DEC: H1 pin |
|---|---|---|---|
| 1, black | ground | **1** | **2** |
| 2, red | 5 V | **7** | **8** |
| 3, blue | not used: cut it short and insulate it | – | – |
| 4, yellow | sensor signal | **3** | **4** |

> [!CAUTION]
> - **Trust the contacts, not the colours:** some cables use other colours.
> - These two cables carry **5 V**. Never plug a 3.3 V "Qwiic" module into them.
> - There is almost no varnish between the pads: solder bridges form easily. Use little solder and look with a magnifier.

Mark the cables `RA` and `DEC`. Plug each one into a sensor board and check with a multimeter, supply unplugged. Touch the solder tails of `J1` on the sensor board:

| Tail of J1 | Must beep with, RA cable | Must beep with, DEC cable |
|---|---|---|
| 1 | H1 pin 1 | H1 pin 2 |
| 2 | H1 pin 7 | H1 pin 8 |
| 3 | nothing | nothing |
| 4 | H1 pin 3 | H1 pin 4 |

Then, on H1, these pairs must **not** beep: 1-7, 1-3, 3-4, 3-5, 2-4, 4-6, 5-7, 6-8. Pins 1 and 2 beep together: both are ground. So do 7 and 8: both are 5 V.

## 3. Test the boards on the bench

Do this with the main board **out of the mount**, on something that does not conduct electricity. Only the sensors are connected: no motor, no brake, no `IN1`.

1. Unplug both sensor boards. Feed the main board through its round jack with 12 V, **limited to 1 A**. With the Power kit, this is the only time you use this jack.
2. On the plug of each sensor cable, measure 5 V between contact 2 (+) and contact 1 (−). If the sign is wrong, stop and correct the wires.
3. Switch off. Plug in the sensor boards. Switch on.
4. The small red LED of each board must be **off** with nothing in the slot of the sensor. Keep away from the sun and from halogen lamps: their infrared light can fool the sensor.
   If an LED stays on with a clean, empty slot, do not fit this board: see [the table of faults](use.md#if-something-goes-wrong).
5. Put the edge of the **printed flag** in the slot: the LED must light up. Do not test with a finger or with paper. If the LED stays off, the flag lets infrared through: add aluminium tape.
6. Measure between pin 3 (RA) or 4 (DEC) and ground: less than 0.3 V with the LED off, 4.5 to 5.2 V with the LED on.
7. Switch off and unplug everything.

## 4. Fit the parts on the mount

<img src="pictures/fit.png" width="900" alt="Two views with numbered arrows. Left, RA: 1, the bracket slides towards the axis; 2, it moves sideways onto its brass spacer; 3, the clamp bar closes it from the other side. Right, DEC: 1, the bracket goes down; 2, it moves sideways onto its spacer; 3, the clamp bar goes down on the side of the motor">

*Left: RA, seen from the side of the bottom plate; the opening of lateral plate B is on the right. Right: DEC. The arrows give the order. The two long screws of each clamp go in last.*

### On the bench

1. Screw each board onto its bracket with two M2x5 screws, sensor on the side of the axis, red LED at the bottom. Tighten very gently: the plastic strips easily. **Do not plug the RA cable in yet:** see step 7. Plug in and fix the **DEC** cable now:
    - a drop of glue on the side of the plug keeps it there;
    - bend its four wires flat, right where they leave the plug, and lead them along the front of the board towards the sensor, not over the edge of the board: the motor will be only 2 mm away from the plug;
    - lay them on the flat face of the arm, the one that will face the DEC motor: the wires leave the plug on this side. They lie side by side, never crossed, on the half of the arm that is furthest from the clamp bar;
    - hold them there with **one turn of polyimide tape, 10 mm wide,** round the arm, just before the clamp. The tape covers neither the clamp nor its screws. From the plug to the tape: **25 to 30 mm** of cable, with no loop towards the pulley. If there is slack, peel the tape off and use a new piece;
    - make a mark on the cable **42 mm** (40 to 45) after this tape: the tie of step 21 goes there.
2. Put two M2 nuts into each clamp bar. Screw an M2x10 through the bar into each nut to centre it, then put a small drop of glue on the side of the nut, not on the thread. Take the screws out when the glue is dry. If a nut does not go in, scrape its pocket a little.
3. Try each flag on the **second printed tube** of its kit, the one with the notches. The trial tube of the Saddle kit has none. The tongue inside the hub goes into the notch, and three small ribs grip the tube. It must go on with a light push. Tongue too wide: file it. Ribs too tight: scrape them with a knife. Too loose: glue will hold the flag later. Rub the round edges lightly with fine sandpaper, so that they cannot wear a wire. Leave the straight edge of the half disc sharp: the sensor reads this edge.

### RA, through the opening of lateral plate B

4. **Do the card test one last time on both tubes,** as in step 12 of [Build the Power kit](../power/build.md#fit-the-flange) and step 16 of [Build the Saddle kit](../saddle/build.md#fit-the-saddle-and-do-the-card-test): the flags will hide this gap. Then pull the `INPUT` wires out through the opening of lateral plate B, and push the `SADDLE` wires away from the RA tube.
5. Slide the **RA flag** over the wires. Bring it above the tube, half disc towards the bottom plate. There are only a few millimetres there: keep it flat. Turn it until the tongue is above the notch, then press the hub down with the wooden stick, on one side then on the other.
6. The flag is right when the **thin end** of the gauge just slides between the flag and the pulley, all around.
7. First bring the **RA cable** into place. Hold the top plate about 5 cm away from its place. Pass the free plug in from that side, in the space between the RA motor and the large DEC pulley: it does not pass where the two motors face each other. Lead it under the DEC motor and out through the opening of lateral plate B. Plug it into the RA board, with a drop of glue on the side of the plug. Lay the top plate beside the mount, less than 5 cm from it, on something that does not conduct. Do not pull on the cable.
8. Hold the bracket flat, sensor first. Slide it straight towards the axis, **3 mm beside** the brass spacer, on the side of the saddle. Two spacers of the brake unit are next to lateral plate B: take the **free one, on the side of the saddle**. The other one, near the bottom plate, holds the cradle of the fuse board. At the end, move the bracket sideways until its notch takes the spacer.
9. Slide the clamp bar in from the same opening, on the other side of the spacer, nuts away from the bracket.
10. Start the two M2x10 screws, from the side of the saddle. The long arm of the key comes out through the opening. Do not tighten yet.
11. Set the bracket with **two gauges at the same time**: the **thin end** of one lies flat between the bracket and the pulley, the **thick end** of the other stands upright between the tips of the sensor and the hub of the flag. They come in from the opening of the bottom plate. Both must slide without play. Leave them in while you tighten.
12. Tighten the two screws by turns, with two fingers on the key, until the bracket no longer moves. **A gap of about 1 mm must stay open between the two halves.** If it closes, the spacer is not held. Take both gauges out.

### DEC, from the top

13. Bring the wires of the DEC tube and the USB adapter out through the top.
14. Slide the **DEC flag** over the wires and the USB adapter, then onto its tube. Two positions are possible. The right one: half disc on the side **of the RA motor**, away from the DEC motor. Check with the thin end of the gauge.
15. The right spacer is one of the DEC motor, near the top plate, **in the middle of the mount**: the one next to the screw around which the motor swings. Lower the bracket about 12 mm beside its final place, on the side of the RA motor. When the board is level with the edge of the flag, move it down and sideways at the same time, until the notch takes the spacer. The cable taped to the arm then faces the DEC motor.
16. Lower the clamp bar on the other side of the spacer, without catching the cable in it. Then do steps 10 to 12 again. Here the screws go in from the side of the RA motor. The flat gauge comes from the top, the upright one through the opening of lateral plate B.

> [!NOTE]
> **Do not use another spacer of the DEC motor.** The others move by up to 3 mm when you tension the belt, and the sensor would hit the flag. If you change the tension of the DEC belt, do steps 11 and 12 again.

### Both axes

17. Check the flags by hand, then glue them. **100 turns of the large pulley make one turn of the axis.** RA resists: its brake is closed.
    - **RA only:** first turn it about 12 turns further away from home. The belt of the DEC axis then passes over the flag, only 0.6 mm away (measured in the 3D model). Look with the lamp through the opening of lateral plate B. If the belt touches, press the flag down again and do steps 6, 11 and 12 once more;
    - turn each axis back to home and a little past it: about 32 turns for RA, 20 for DEC. **The slot of the sensor must be empty before home, and hold the half disc after home.** If it is the other way round on DEC, the flag is on the wrong notch: turn it by half a turn. The half disc must not touch the sensor, and its rim must go about 2 mm into the slot;
    - put a drop of glue between the hub of each flag and its tube. No glue on the disc, in the slot or on the wires: they must stay free in the tube. Let it dry;
    - bring both axes back to home by eye, before you tie the wires.
18. Put the **RA sensor cable** in its place **before the cradle goes back**. From its plug, it goes towards the saddle until it is level with the sensor, then up, then flat against the underside of the DEC motor, then up through the gap between the two motors. Hold it under the motor with a strip of polyimide tape, without a loop. Make a mark on the cable **68 mm** (65 to 70) after the edge of this tape, where it starts to go up: the tie of step 21 goes there. The inner end of the wire guard will come about 3 mm beside it, and the `SADDLE` wires must pass **under** it, because they move when DEC turns. The gap between the motors is only 2 mm wide: lay the wires side by side. Never leave the cable between the DEC motor and lateral plate B, where there is only 1.3 mm.
19. Put the cradle back:
    - put lateral plate B back with its 3 M4x6 screws. It must not touch the RA bracket: only 0.3 mm is calculated there. Then take lateral plate A off again;
    - plug both motors into the main board, which stays beside the mount;
    - pass two new long ties and lay the USB cable, as in steps 19 and 20 of [Build the Saddle kit](../saddle/build.md#lay-the-usb-cable-under-its-two-ties). With the cradle in place, you can no longer do it;
    - thread two new ties B and C in the wire guard, then do steps 17 to 38 of [Build the Power kit](../power/build.md#tie-the-wires-and-push-the-cradle-in). Its step 23 is already done;
    - **the RA flag now turns 4 mm above the pulley.** Keep about 2 mm free between each flag and every wire, above it and beside it. A sleeved wire may brush a black flag, but not press on it. No wire may stand in front of a sensor;
    - **the card of step 37 does not pass any more.** Instead, check with a finger that no wire is tight between each tube and its tie. A tube touches the pulley only if something pulls on it with about 20 N, the weight of 2 kg (estimate). Then look with the lamp and the mirror, wherever you can. On the side without the half disc, the edge of the hub must be just above the edge of the hole of the pulley: 18.8 mm against 19 mm. If it is about 1 mm off, a wire pulls: cut the tie and make it again without pulling.
20. Lead the DEC sensor cable up, from the tape on its arm to the spacer of the USB adapter, with no loop, away from the belts and the pulleys.
21. Close the top: steps 39 to 46 of [Build the Power kit](../power/build.md#close-the-top), in their order, with the USB adapter last. For this kit:
    - at step 40, tie both sensor cables together with the motor cables, **their two marks under the tie**. If they are longer, they come closer to the DEC pulley: at 75 mm, the RA cable can touch it (calculated). The top plate is then open like a door: no cable may be tight. If the RA cable goes tight, open the plate by 5 cm only. Do not tie them to the USB cable, which must stay free to form its loop;
    - if there is slack between a tape and this tie, cut the tie, slide the slack towards the main board and close a new tie on the marks. Do not pull on the tapes;
    - at step 45, fold what is left of the sensor cables flat with the other slack, above the RA motor, under the Teensy, away from the DEC belt. The tie of the folded motor cables holds them too. The DEC bracket must touch neither the plate nor the board;
    - at step 46, you set the USB loop with [Build the Saddle kit](../saddle/build.md#set-the-usb-loop). Its card test does not work any more either: look at the hub of the DEC flag, as in step 19.

## 5. Firmware

USB does not power the board: you need the 12 V supply to flash. **First do the checks "Before any power" of [Build the Power kit](../power/build.md#check-before-you-put-a-telescope-on-it):** you have unplugged both pairs and `IN1`. **Before you switch on, read the warning of [chapter 6](#6-check-the-flags):** the mount is open, the fuse board is live and bare, and the supply must be limited to **1 A**.

1. In [`Config.h`](../../mount/firmware/OnStepX/Config.h), set `HEMY_KIT_HOMING` to `ON`, then flash as in the [firmware guide](../../mount/firmware/README.md). Use the firmware of this repository: plain OnStepX 10.25i can say "At Home" when it has not found home.
2. Send `:h?#` in the [Serial Monitor](../../mount/firmware/README.md#5-check), like all the commands of this page. The answer must be `1,0,0#`. If it starts with `0`, the option is not active. If the last two numbers are not 0, send `:hC1,0#`, then `:hC2,0#`.
3. On the web page, leave **Automatically home at startup** on **Off**, or send `:hA0#`. On `On`, both axes start by themselves as soon as the GPS gives the time, and nobody watches the tube.

> [!CAUTION]
> **Never use `ON` without the two sensors.** After **Home (Reset)**, an axis with a missing sensor can turn by 160° before it gives up.

## 6. Check the flags

No telescope, no counterweight, bottom plate still off. Both lateral plates are back.

> [!WARNING]
> The mount is now live and open. The fuse board of the Power kit is live and **bare**: its insulating sheet is on the bottom plate, which is off. Keep tools, sleeves and fingers away from it, and away from the pulleys, which turn fast.
>
> Switch on with the supply limited to **1 A**. If nothing gets warm, raise the limit to **5 A** before you start tracking: the two motors together can ask for more than 1 A, and the board could restart in the middle of a homing.

1. Supply unplugged, stand the mount up, fix it by its Vixen plate and **hold the cradle with adhesive tape**, as in the [checks of the Power kit](../power/build.md#check-before-you-put-a-telescope-on-it), "With power, bottom plate still open". Without the bottom plate, nothing else holds the cradle.
2. Put the mount in its home position by eye, with the pulleys. Switch on and wait for the date and time. Click **Home (Reset)**, then start tracking: this switches the motors on. **You must hear the RA brake release:** you have disconnected its wires. If you do not, do not move RA: unplug the supply and check the two wires on P3.
3. Send `:hD#`. It gives the state of the two sensors, RA first: `1` = flag in the sensor, LED on; `0` = no flag. This way you do not have to see the LEDs.
4. Turn each axis by about 20° with the buttons, then send `:hD#` again:

<img src="pictures/flags.svg" width="820" alt="The mount seen from behind. RA leaning to the right: LED off, 0. RA leaning to the left: LED on, 1. Front of the saddle turned to the right: LED off, 0. Front of the saddle turned to the left: LED on, 1">

| Seen from behind the mount | RA, first figure | DEC, second figure |
|---|---|---|
| Axis turned to the **right** | `0` | `0` |
| Axis turned to the **left** | `1` | `1` |

This table is the same in both hemispheres. If a figure is the opposite, or if it never changes, stop and look at [the table of faults](use.md#if-something-goes-wrong).

5. With the second highest speed of the buttons, turn RA to about 90° on each side of home, then DEC. Listen, and look through the opening of the bottom plate with the lamp. Nothing may rub: the belt of the DEC axis passes only 0.6 mm above the RA flag (measured in the 3D model). If something rubs, stop and unplug the supply. The flag must then come off its tube and go back on straight, as in steps 5 and 6 of [chapter 4](#4-fit-the-parts-on-the-mount).
6. Bring both axes back to home.

## 7. First homing

> [!WARNING]
> **Homing turns both axes at the same time, and the firmware ignores the limits while it does so.** Before each homing, look at the path of the tube, and keep a finger on **Stop!**.

No telescope, no counterweight, supply limit at 5 A, one hand on the power switch.

1. Click **Home (Reset)** with the mount set by eye, then start tracking. Use the highest speed of the buttons: each press stops after 60°, that is 30 s at 2°/s. Press again if needed. If a second press brings DEC back towards home, this is normal: past the pole, the DEC buttons work the other way round. Use the other DEC button to go further.
2. Move each axis by about 20°.
3. On the web page, open **Mount**. In the tile *Homing and Parking*, click **Find Home** once, or send `:hC#`. **It starts at once, without asking.** A second click stops it. **Each axis must turn back towards home.** If one goes away from home, click **Stop!** in the tile *Goto*.
4. Each axis crosses the edge, comes back slowly, then very slowly, and stops. The page shows **At Home**. It takes about 25 s from 20° and 1 minute from 90°, a little more with the Quiet kit.
5. Start again from the other side, then with RA and DEC on opposite sides. The mount must always stop in the same place.
6. Move both axes by about 90° and start again. Watch the wires during the whole move: nothing may rub.
7. **Check that the mount refuses a wrong memory.** With the buttons, turn RA by about 20° to the right, then unplug the supply. Turn RA by hand to about 20° on the left: 11 turns of its large pulley. Plug the supply in, wait for the date and time, start tracking and click **Find Home**. **Nothing may move**, and the page shows **Limit sense**. Then click **Home (Reset)**, start tracking and click **Find Home**: this time the mount finds home.
8. With the mount at home, unplug the supply. Lay the mount on the saddle side, opening upwards, and take the adhesive tape off the cradle. Do steps 52 and 53 of [Build the Power kit](../power/build.md#fuses-vixen-plate-and-bottom-plate), then close the bottom plate with its four screws. Never load the mount without its bottom plate and its two lateral plates.

## Correct what is left (optional)

The edge of the flag can be a few degrees away from the real home position. If you always plate solve, you can skip this. Otherwise the firmware can add an offset to each axis, in arcseconds (3600 = 1°). You set it once.

1. Align the mount on the pole. Run a homing, then start tracking.
2. Go to a star **in the west**, not far from the meridian and from the celestial equator. Do not synchronise.
3. Plate solve, and compare the real position with the one that the mount shows:
   - RA offset = 15 × (RA of the mount − real RA, in **seconds of time**). In the southern hemisphere, change its sign;
   - DEC offset = real declination − declination of the mount, in arcseconds.
   - Use the **coordinates of today** (JNow) on both sides. A mix of J2000 and JNow gives a false error of 0.35°.
4. Send `:hC1,n#` for RA and `:hC2,n#` for DEC, with these numbers in place of `n`. `:h?#` reads them back. The mount keeps them when it is off. The web page accepts 7200 at most, the commands more.
5. Run a homing and measure again. If the error has doubled instead of vanishing, change the sign of that offset. If you correct a second time, **add** the new error to the old offset.

## Final checklist

- [ ] Both gauges out of the mount
- [ ] A gap is left between the two halves of each clamp
- [ ] Flags glued, after the hand test of step 17
- [ ] `:hD#` gives `0,0` to the right and `1,1` to the left
- [ ] Both axes over their whole range, twice: nothing rubs, no wire on a flag
- [ ] Ten homings in a row from different places, no telescope: always the same position
- [ ] The mount refused the homing with a wrong memory: step 7 of [First homing](#7-first-homing)
- [ ] First homing with the telescope: finger on **Stop!**
- [ ] After the first night, then once a year: [check of the cables](../rules.md#check-the-cables-before-you-close), with the tapes of both sensor cables

All good? Read [Use the Homing kit](use.md) before the first night.
