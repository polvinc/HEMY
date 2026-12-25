# Homing kit – the mount finds its home position by itself

*[En français](README.fr.md) · [All kits](../README.md)*

Two small optical sensors, one per axis. When you click **Find Home**, the mount goes to its home position on its own and stops there, even after a power cut.

<img src="pictures/homing.png" width="900" alt="3D view of the homing kit. Left: RA axis, right: DEC axis. On each axis: the orange end of the cable tube with its notch, the black flag, the green sensor board, the white bracket and its clamp bar on a brass spacer">

*Left: RA. Right: DEC. 1: cable tube of the Power or Saddle kit. 2: half disc, the "flag". 3: sensor board. 4: bracket. 5: clamp bar.*

> [!IMPORTANT]
> **Designed and calculated, never built or tested.** The gaps are read in the 3D model and the precision is an estimate. The firmware was tried in a simulator on a computer, not on a mount. Do every check below without a telescope.

> [!WARNING]
> **Homing turns both axes at the same time, and the firmware ignores the limits while it does so.** Before each homing, look at the path of the tube, and keep a finger on **Stop!**.

## What it does, and what it does not do

| | v2.0 | With the Homing kit |
|---|---|---|
| Home position | you set it by eye, then **Home (Reset)** | the mount finds it |
| After a power cut in mid-session | the mount trusts its memory | one homing, about 1 minute, and you are sure |
| Remote use | somebody must set the mount | possible, with a camera that shows the mount |
| Twist of the cables | you must remember which way you turned | homing turns back the right way, if the axis is less than about 160° from home |
| Repeatability | your eye | **about 0.1°** (estimate) |

- **It does not make gotos more precise.** The mount already counts its motor steps, which is much finer. Homing puts the target near the centre of the camera; plate solving then does the rest.
- **It does not improve guiding.** The sensors are read only during homing.
- **It does not count turns.** If somebody turned an axis by hand by more than half a turn, homing stops at the right place, but with the cables twisted by one full turn. Look at the wires if you are not sure.

The 0.1° is for one homing after another at the same temperature. Between a summer night and a winter night, expect about 0.1° more.

## How it works

A half disc sits on the end of each cable tube. It does not turn with the motors. The sensor turns around it with the mount. On one side of home the disc blocks the light, on the other side it does not. So the mount always knows which way to turn. It then crosses the edge of the disc three times, slower each time.

The firmware compares the sensors with its memory before it moves:

- **They agree:** the mount goes home. If an axis does not find home 20° after the expected place, it stops and tells you.
- **They disagree:** nothing moves. A sensor is broken, or somebody turned an axis by hand.
- **The memory says that the mount is less than 10° from home**, for example after a park at home: there is nothing to compare. With a broken sensor, an axis can then turn by 20 to 30° before it gives up, and stop up to 40° from home.
- **You clicked Home (Reset) just before:** the mount forgets its memory and trusts the sensors only. It can then turn up to 160° to find home.

After a homing that failed, or that was refused because the sensors and the memory disagree, the mount is no longer sure of its position. It then refuses homings, gotos and parks until you click **Home (Reset)**.

## Before you start

- **the [Power](../power/README.md) and [Saddle](../saddle/README.md) kits are required.** The flags sit on their cable tubes. Look at the inner end of each tube: **one notch on RA, two on DEC**. A tube without a notch comes from an older file. Flange, saddle and tubes must come from the same version of the files.
- You solder six thin wires on pads that are 1.27 mm apart. If you have never done this, ask somebody who has.
- The motors and the belts must already be in place and tight. To change a motor or a belt later, take the brackets off first.
- If you stuck damping patch 1 of the [Quiet kit](../quiet/README.md) inside lateral plate B, cut it at **40 mm high** and keep only the lower part (20 to 40 mm): the RA bracket comes within 0.5 mm of this lateral plate.
- With the [Counterweight kit](../counterweight/README.md), take off the telescope, then the weight, the bar and the plate, before you open the mount. Run the first homings without them.
- Measure the hexagonal brass spacers of the brake unit and of the DEC motor across their flats. The clamps are drawn for **5 mm**. With another size, do not go on.

## Order the parts

### Printed parts

| Part | Quantity | Material | File |
|---|---|---|---|
| RA flag, the one with the **smaller hole** | 1 | **MJF PA12, black or grey** | [STEP](step/HEMY%20Homing%20-%20RA%20flag.step) |
| DEC flag | 1 | **MJF PA12, black or grey** | [STEP](step/HEMY%20Homing%20-%20DEC%20flag.step) |
| RA sensor bracket | 1 | PA12 (SLS or MJF) | [STEP](step/HEMY%20Homing%20-%20RA%20sensor%20bracket.step) |
| DEC sensor bracket | 1 | PA12 (SLS or MJF) | [STEP](step/HEMY%20Homing%20-%20DEC%20sensor%20bracket.step) |
| Clamp bar | 2 | PA12 (SLS or MJF) | [STEP](step/HEMY%20Homing%20-%20Clamp%20bar.step) |
| Gauge, 0.6 mm at one end and 1.6 mm at the other | 2 | any | [STEP](step/HEMY%20Homing%20-%20Gauge.step) |

> [!CAUTION]
> **The flags must stop infrared light.** White plastic, and plastic that was only dyed black, can let it through. MJF powder contains carbon, so it should stop it. With any other plastic, stick aluminium tape on one face of the half disc, up to the edges.

The [complete kit](step/HEMY%20Homing%20-%20Homing%20kit.step) is also there, with every part in place, and so is the [script](cad/homing_kit.py) that draws the parts.

### Boards

Two identical boards, joined in **one small panel that you break in two**. One panel is enough for a mount. JLCPCB makes them and solders all the parts: see [kits/homing/boards](boards/README.md). The smallest order is 5 panels, 2 of them with parts.

### Other parts

| Part | Quantity | Use |
|---|---|---|
| Socket head screw M2x10 | 4 | Clamps |
| Nut M2 | 4 | Clamps |
| Socket head screw M2x5 | 4 | Boards. They cut their own thread in the plastic |
| Cable with a JST SH 4-pin plug, 1.0 mm pitch, 300 mm or more ("Qwiic" or "STEMMA QT") | 2 | Sensors to the main board |
| Heat-shrink tubing 1 mm | – | Cables |
| New zip ties: 2.5 × 150 mm, 2.5 × 100 mm, 3.6 × 300 mm | 2, 4 and 2, and 2 spare of each | In place of those that you cut to open the mount |
| Polyimide tape ("Kapton"), 10 mm wide | about 10 cm | RA cable, under the DEC motor; DEC cable, on the arm of its bracket |
| Glue: thick cyanoacrylate, or epoxy | a few drops | Nuts, then flags |

Tools: hex key 1.5 mm in L shape, tweezers, a flat wooden stick, a fine soldering iron with 0.5 mm solder and flux, a magnifier, a multimeter, a 12 V supply with an adjustable current limit, a strip of 0.5 mm card, adhesive tape, a lamp, a small mirror, and those of the [rules for every kit](../README.md#rules-for-every-kit).

Rough budget: 60 to 90 €, mostly printing, board assembly and shipping. No quote has been asked for.

## 1. Bring the mount to the right position, then open it

1. With the motors, bring the mount to its home position: saddle on top, its groove parallel to the RA axis. Take the telescope and the counterweight off.
2. Stand **behind the mount**, on the side of its base. With the direction buttons, turn **both axes by 45 to 55° to the right**: the saddle leans to the right, then the front of the saddle points to the right. In this position, the open side of each flag will face its sensor. At less than 45°, the gauge of step 11 would hit the flag. Close to home, the connector of the RA board would hit it too.
3. Unplug the supply and the USB cables. Follow the [rules for every kit](../README.md#rules-for-every-kit), but **leave the axes where they are**: do not bring them back to home.
4. Lay the mount on the saddle side, opening upwards, and take off the bottom plate A06.
5. Open the top plate A05 as in step 15 of the [Power kit guide](../power/README.md#prepare-the-wires-inside-the-mount), up to the point where the plate rests beside the mount. Lateral plate A comes off first, and the plate opens **like a door, by 6 cm at most**, while a second person holds it. Take a photo before you unplug anything, and mark the + wire of `IN1`.
6. Mark the plugs of both motors, then unplug them from the main board. Take the top plate away with its board. Wrap the USB adapter in insulating tape.
7. Take the cradle of the fuse board out: steps 3 to 5 of [Take the cradle out](../power/README.md#take-the-cradle-out), in the Power kit guide. That guide asks for the home position, but the angle of step 2 does not matter here.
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
   If an LED stays on with a clean, empty slot, do not fit this board: see [the table of faults](#if-something-goes-wrong).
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

4. **Do the card test one last time on both tubes,** as in step 12 of the [Power kit guide](../power/README.md#fit-the-flange) and step 16 of the [Saddle kit guide](../saddle/README.md#fit-the-saddle-and-do-the-card-test): the flags will hide this gap. Then pull the `INPUT` wires out through the opening of lateral plate B, and push the `SADDLE` wires away from the RA tube.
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
    - **RA only:** first turn it about 12 turns further away from home. The belt of the DEC axis then passes over the flag, only 0.8 mm away (calculated). Look with the lamp through the opening of lateral plate B. If the belt touches, press the flag down again and do steps 6, 11 and 12 once more;
    - turn each axis back to home and a little past it: about 32 turns for RA, 20 for DEC. **The slot of the sensor must be empty before home, and hold the half disc after home.** If it is the other way round on DEC, the flag is on the wrong notch: turn it by half a turn. The half disc must not touch the sensor, and its rim must go about 2 mm into the slot;
    - put a drop of glue between the hub of each flag and its tube. No glue on the disc, in the slot or on the wires: they must stay free in the tube. Let it dry;
    - bring both axes back to home by eye, before you tie the wires.
18. Put the **RA sensor cable** in its place **before the cradle goes back**. From its plug, it goes towards the saddle until it is level with the sensor, then up, then flat against the underside of the DEC motor, then up through the gap between the two motors. Hold it under the motor with a strip of polyimide tape, without a loop. Make a mark on the cable **68 mm** (65 to 70) after the edge of this tape, where it starts to go up: the tie of step 21 goes there. The inner end of the wire guard will come about 3 mm beside it, and the `SADDLE` wires must pass **under** it, because they move when DEC turns. The gap between the motors is only 2 mm wide: lay the wires side by side. Never leave the cable between the DEC motor and lateral plate B, where there is only 1.3 mm.
19. Put the cradle back:
    - put lateral plate B back with its 3 M4x6 screws. It must not touch the RA bracket: only 0.3 mm is calculated there. Then take lateral plate A off again;
    - plug both motors into the main board, which stays beside the mount;
    - pass two new long ties and lay the USB cable, as in steps 19 and 20 of the [Saddle kit guide](../saddle/README.md#lay-the-usb-cable-under-its-two-ties). With the cradle in place, you can no longer do it;
    - thread two new ties B and C in the wire guard, then do steps 17 to 38 of the [Power kit guide](../power/README.md#tie-the-wires-and-push-the-cradle-in). Its step 23 is already done;
    - **the RA flag now turns 4 mm above the pulley.** Keep about 2 mm free between each flag and every wire, above it and beside it. A sleeved wire may brush a black flag, but not press on it. No wire may stand in front of a sensor;
    - **the card of step 37 does not pass any more.** Instead, check with a finger that no wire is tight between each tube and its tie. A tube touches the pulley only if something pulls on it with about 20 N, the weight of 2 kg (estimate). Then look with the lamp and the mirror, wherever you can. On the side without the half disc, the edge of the hub must be just above the edge of the hole of the pulley: 18.8 mm against 19 mm. If it is about 1 mm off, a wire pulls: cut the tie and make it again without pulling.
20. Lead the DEC sensor cable up, from the tape on its arm to the spacer of the USB adapter, with no loop, away from the belts and the pulleys.
21. Close the top: steps 39 to 46 of the [Power kit guide](../power/README.md#close-the-top), in their order, with the USB adapter last. For this kit:
    - at step 40, tie both sensor cables together with the motor cables, **their two marks under the tie**. If they are longer, they come closer to the DEC pulley: at 75 mm, the RA cable can touch it (calculated). The top plate is then open like a door: no cable may be tight. If the RA cable goes tight, open the plate by 5 cm only. Do not tie them to the USB cable, which must stay free to form its loop;
    - if there is slack between a tape and this tie, cut the tie, slide the slack towards the main board and close a new tie on the marks. Do not pull on the tapes;
    - at step 45, fold what is left of the sensor cables flat with the other slack, above the RA motor, under the Teensy, away from the DEC belt. The tie of the folded motor cables holds them too. The DEC bracket must touch neither the plate nor the board;
    - at step 46, you set the USB loop with the Saddle kit guide. Its card test does not work any more either: look at the hub of the DEC flag, as in step 19.

## 5. Firmware

USB does not power the board: you need the 12 V supply to flash. **First do the checks "Before any power" of the [Power kit guide](../power/README.md#check-before-you-put-a-telescope-on-it):** you have unplugged both pairs and `IN1`. **Before you switch on, read the warning of [chapter 6](#6-check-the-flags):** the mount is open, the fuse board is live and bare, and the supply must be limited to **1 A**.

1. In [`Config.h`](../../mount/firmware/OnStepX/Config.h), set `HEMY_KIT_HOMING` to `ON`, then flash as in the [firmware guide](../../mount/firmware/README.md). Use the firmware of this repository: plain OnStepX 10.25i can say "At Home" when it has not found home.
2. Send `:h?#`. The answer must be `1,0,0#`. If it starts with `0`, the option is not active. If the last two numbers are not 0, send `:hC1,0#`, then `:hC2,0#`.
3. On the web page, leave **Automatically home at startup** on **Off**, or send `:hA0#`. On `On`, both axes start by themselves as soon as the GPS gives the time, and nobody watches the tube.

> [!CAUTION]
> **Never use `ON` without the two sensors.** After **Home (Reset)**, an axis with a missing sensor can turn by 160° before it gives up.

## 6. Check the flags

No telescope, no counterweight, bottom plate still off. Both lateral plates are back.

> [!WARNING]
> The mount is now live and open. The fuse board of the Power kit is live and **bare**: its insulating sheet is on the bottom plate, which is off. Keep tools, sleeves and fingers away from it, and away from the pulleys, which turn fast.
>
> Switch on with the supply limited to **1 A**. If nothing gets warm, raise the limit to **5 A** before you start tracking: the two motors together can ask for more than 1 A, and the board could restart in the middle of a homing.

1. Supply unplugged, stand the mount up, fix it by its Vixen plate and **hold the cradle with adhesive tape**, as in the [checks of the Power kit guide](../power/README.md#check-before-you-put-a-telescope-on-it), "With power, bottom plate still open". Without the bottom plate, nothing else holds the cradle.
2. Put the mount in its home position by eye, with the pulleys. Switch on and wait for the date and time. Click **Home (Reset)**, then start tracking: this switches the motors on. **You must hear the RA brake release:** you have disconnected its wires. If you do not, do not move RA: unplug the supply and check the two wires on P3.
3. Send `:hD#`. It gives the state of the two sensors, RA first: `1` = flag in the sensor, LED on; `0` = no flag. This way you do not have to see the LEDs.
4. Turn each axis by about 20° with the buttons, then send `:hD#` again:

<img src="pictures/flags.svg" width="820" alt="The mount seen from behind. RA leaning to the right: LED off, 0. RA leaning to the left: LED on, 1. Front of the saddle turned to the right: LED off, 0. Front of the saddle turned to the left: LED on, 1">

| Seen from behind the mount | RA, first figure | DEC, second figure |
|---|---|---|
| Axis turned to the **right** | `0` | `0` |
| Axis turned to the **left** | `1` | `1` |

This table is the same in both hemispheres. If a figure is the opposite, or if it never changes, stop and look at [the table of faults](#if-something-goes-wrong).

5. With the second highest speed of the buttons, turn RA to about 90° on each side of home, then DEC. Listen, and look through the opening of the bottom plate with the lamp. Nothing may rub: the belt of the DEC axis passes only 0.8 mm above the RA flag (calculated). If something rubs, stop and unplug the supply. The flag must then come off its tube and go back on straight, as in steps 5 and 6 of [chapter 4](#4-fit-the-parts-on-the-mount).
6. Bring both axes back to home.

## 7. First homing

No telescope, no counterweight, supply limit at 5 A, one hand on the power switch.

1. Click **Home (Reset)** with the mount set by eye, then start tracking. Use the highest speed of the buttons: each press stops after 30 s, press again if needed. If a second press brings DEC back towards home, this is normal: past the pole, the DEC buttons work the other way round. Use the other DEC button to go further.
2. Move each axis by about 20°.
3. On the web page, open **Mount**. In the tile *Homing and Parking*, click **Find Home** once, or send `:hC#`. **It starts at once, without asking.** A second click stops it. **Each axis must turn back towards home.** If one goes away from home, click **Stop!** in the tile *Goto*.
4. Each axis crosses the edge, comes back slowly, then very slowly, and stops. The page shows **At Home**. It takes about 25 s from 20° and 1 minute from 90°, a little more with the Quiet kit.
5. Start again from the other side, then with RA and DEC on opposite sides. The mount must always stop in the same place.
6. Move both axes by about 90° and start again. Watch the wires during the whole move: nothing may rub.
7. **Check that the mount refuses a wrong memory.** With the buttons, turn RA by about 20° to the right, then unplug the supply. Turn RA by hand to about 20° on the left: 11 turns of its large pulley. Plug the supply in, wait for the date and time, start tracking and click **Find Home**. **Nothing may move**, and the page shows **Limit sense**. Then click **Home (Reset)**, start tracking and click **Find Home**: this time the mount finds home.
8. With the mount at home, unplug the supply. Lay the mount on the saddle side, opening upwards, and take the adhesive tape off the cradle. Do steps 52 and 53 of the [Power kit guide](../power/README.md#fuses-vixen-plate-and-bottom-plate), then close the bottom plate with its four screws. Never load the mount without its bottom plate and its two lateral plates.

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

## Every night

1. Balance the telescope, free the cables, clear the path. **Hold the tube and switch on:** DEC has no brake, and the RA brake opens for about 1.5 s. Keep holding it until tracking has started, or until **Un-Park**: the motors are off until then.
2. Wait for the date and time. If the page shows **Parked**, click **Un-Park**.
3. Start tracking, then click **Find Home** and watch. Wait for **At Home**.
4. Start tracking again: homing stops it. Go to a target, plate solve and synchronise. Homing erases the last synchronisation.
5. At the end, **Park**, then switch off.

- Before a homing with a telescope, the tube must be above the horizon and RA less than about 60° from home. Otherwise, come closer with the direction buttons.
- After a power cut, run a homing before any goto. The mount accepts a goto from the position in its memory, even if somebody has moved it.
- You do not need a homing after a meridian flip. If you use the periodic error correction (PEC), run one at the start of each session.
- With this kit, **Un-Park** works only on a parked mount. To switch the motors on, start tracking. Keep the park position at home.

### With N.I.N.A.

N.I.N.A. does nothing if the mount already believes that it is at home. Put these instructions at the start of the sequence, in this order: *Unpark Scope*, *Set Tracking* sidereal, *Wait* 5 seconds, *Find Home*, *Set Tracking* sidereal, *Slew and Center*. If the homing fails, the mount refuses the goto that follows.

### With KStars

Ekos has no button for this. In the INDI control panel, tab **Main Control**, choose **Home > Go**, and wait until the status says `At Home`. Then do a plate solve before the first target. More in the [KStars guide](../../kstars/README.md).

### From far away

You need a camera that shows the whole mount, and a tube that is well balanced in DEC. Look before and during each homing. **At Home** also shows after a power-up and after **Home (Reset)**, because the mount believes its memory. So start tracking first, and check that **At Home** disappears. Then click **Find Home**: the **At Home** that comes back after the movement means that both sensors were found. Then check with a plate solve.

Do not click **Home (Reset)** from far away: it switches the motors off, and nobody holds the tube.

## If homing stops before the end

**At Home** does not appear, and the web page shows **Limit sense**. The mount goes back to the position that it believed before. This position is wrong if somebody turned an axis by hand. That is why **Find Home, gotos and Park are refused until Home (Reset)**. Only the direction buttons still move the mount. Switching the mount off, or starting an alignment, also lifts this refusal, but the position is no better: do the three steps below to the end before any goto.

**If you stopped the homing yourself**, with **Stop!** or a second click, the page shows no error and nothing is refused. If you had clicked **Home (Reset)** just before, the position is wrong until a homing has ended: start no goto and no Park, bring the axes near home, then start again from **Home (Reset)**.

After a homing that failed or was refused:

1. **Do not click again.** With the direction buttons, bring both axes back near home.
2. Send `:hD#` and turn each axis from one side of home to the other. A figure that never changes shows the broken sensor. Repair it.
3. Set the mount near home by eye. **Hold the tube:** **Home (Reset)** switches the motors off, and DEC has no brake. Click **Home (Reset)**, start tracking, let go only when tracking has started, then click **Find Home**.

The web page does not give the reason of a refusal. To know it, send `:hC#` in the Serial Monitor, then `:GE#` as the very next command. Watch the mount: this `:hC#` can start a homing. After a click on the web page, `:GE#` only answers `00`.

| Answer to `:GE#` | Meaning | What to do |
|---|---|---|
| `17` | date or time unknown | wait for the GPS, or set them |
| `18` | the mount is parked | **Un-Park** |
| `20` | the mount believes that it is more than 135° from home | come closer with the direction buttons |
| `21` | a sensor and the memory disagree, or the last homing failed. Gotos give this answer too | the three steps above |
| `22` | the mount was already moving. This click stops a homing, **but not a goto, a Park or a move with the buttons** | for those, click **Stop!**. Wait, then click once |

A refusal leaves tracking as it was. After a homing that failed or was stopped, tracking is off: look at the page.

**Somebody turned an axis by hand, or the memory is lost:** look at the wires first, and untwist them if needed. **Hold the tube until tracking has started**, because this click switches the motors off: **Home (Reset)**, then tracking, then **Find Home**, with a finger on **Stop!**. The mount now searches over 160°.

## If something goes wrong

| What you see | Likely cause |
|---|---|
| LED always off, even with the flag in the slot | sun or halogen light on the sensor, flag that lets infrared through, or no 5 V |
| LED always on, even with an empty slot | dust or a wire in the slot, or sensor soldered half a turn wrong. Look with a magnifier: the side of the sensor whose middle contact is wider must be on the edge of the board with the solder tails of `J1` |
| LED correct, but the figure of `:hD#` never changes | signal wire broken, or RA and DEC cables swapped on H1 |
| The figure of `:hD#` is the opposite of the table, on DEC | flag on the wrong notch. Cut the glue with a knife, take the flag off and turn it by half a turn |
| The figure of `:hD#` is the opposite of the table, on RA | home position wrong by half a turn, or flange fitted the wrong way round. At home, its side engraved `BAS` must be opposite the saddle |
| `:hD#` answers a single `0`, without a comma | the option is not `ON`, or another firmware was flashed |
| An axis passes home by more than 5° in the normal case | stop: slipping flag or loose bracket |
| The position changes by more than 0.2° from one homing to the next | loose flag or bracket, or cables that push on a tube |

## Final checklist

- [ ] Both gauges out of the mount
- [ ] A gap is left between the two halves of each clamp
- [ ] Flags glued, after the hand test of step 17
- [ ] `:hD#` gives `0,0` to the right and `1,1` to the left
- [ ] Both axes over their whole range, twice: nothing rubs, no wire on a flag
- [ ] Ten homings in a row from different places, no telescope: always the same position
- [ ] The mount refused the homing with a wrong memory: step 7 of [First homing](#7-first-homing)
- [ ] First homing with the telescope: finger on **Stop!**
- [ ] After the first night, then once a year: [check of the cables](../README.md#check-the-cables-before-you-close), with the tapes of both sensor cables
