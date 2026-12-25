# Counterweight kit – half the torque on RA

*[En français](README.fr.md) · [All kits](../README.md)*

This kit puts a weight of 5 kg at most on the side opposite the telescope. One machined plate is bolted from outside over the bottom plate (A06), which stays in place. A 20 mm bar that you buy screws into this plate. Two collars and the knob of the weight hold the weight on the bar.

<img src="pictures/counterweight.png" width="760" alt="3D view of the mount with the counterweight kit: a yellow plate on the bottom plate, a grey bar screwed into its centre, a black round weight with its knob, and a collar against the outer face of the weight">

*Yellow: the new plate. Grey and black: bar, collars and weight, which you buy. Blue and red: The Saddle and Power kits. This kit does not need them.*

> [!IMPORTANT]
> **Designed and calculated, never built or tested.** A plate, four small screws and a bar hold 5 kg in the air, close to your hands and your feet. Before you use this kit, have the design and your work checked by a qualified person.

> [!WARNING]
> **This kit does not raise the payload of the mount.** The limit of the [kits page](../README.md) stays the first condition: **10.7 kg at most at 48° of latitude, 9.8 kg at 43°**, until your own mount has passed the [brake test](../../mount/assembly.md#step-18-test-the-brake-without-a-telescope). Never carry a telescope of more than 15 kg: this figure is itself only a design target. If the weight is missing or falls off, the RA brake must still hold the telescope alone.

## What it does, and what it does not do

| | With the Counterweight kit |
|---|---|
| RA axis | the torque of the telescope is about halved. The motor, the brake and the reducer work less |
| Tripod | more stable when the tube is on one side, because the weight is on the other side |
| DEC axis | **nothing changes.** You still balance the tube in DEC, and DEC still has no brake |
| Guiding | no promise: nothing has been measured |
| Payload | **unchanged** |
| Weight on the tripod | about 1.2 kg more for the plate, the bar and the collars, plus the weight itself. Check what your tripod and your wedge can carry |

## What changes

| | v2.0 mount | With the Counterweight kit |
|---|---|---|
| Bottom plate A06 | held by 2 M4x6 and 2 M3x5 screws | stays in place, under the new plate. 2 **M4x12** and 2 **M3x12** screws hold both |
| Connectors and switch | in the openings of A06 | same place, at the bottom of a window 66.5 × 18 mm and 14 mm deep. The lever of the switch is about 13 mm below the surface |
| Drilling in the mount | – | none. You may have to open the four holes of A06 a little |
| Untwisted mark of the Power kit | – | still visible: the plate stops 5 mm above the underside of main frame A |
| Behind the mount | nothing | a bar of 230 mm and a weight that turn with RA. They sweep a circle with a radius of **33 cm** |

### Calculated margins

A margin of 2 means that the metal would start to bend under twice this load. These margins are for the plate only.

| Load | Margin of the plate | Goal |
|---|---|---|
| Normal use: 5 kg, its middle 18 cm from the boss, the round raised face on which the bar rests | 15.1 | 4 |
| Normal use, one M4 screw lost | 7.9 | 4 |
| Push of 300 N (about 30 kg) at the end of the bar: somebody leans on it | 2.0 | 2 |
| Same push, one M4 screw lost | **about 1: the plate may start to bend** | – |

The plate is not the weakest part. All these values are calculated too:

- **The bar is the first part that bends.** If it is made of annealed 304 stainless steel, its neck, the thin part next to the thread, starts to bend under a push of about 210 to 245 N at its end. This is less than the 300 N of the table: somebody who leans on the bar can bend it.
- **But the screwed joints of the frame can slip before that,** from about 100 to 170 N (10 to 17 kg) at the end of the bar, and earlier if screws are not tight. By calculation, nothing breaks, but the frame can stay shifted, and the polar alignment must be done again. These values depend on the assumed friction: the real ones can be about half or twice as high. If somebody pushes sideways, the RA axis can turn first, from about 87 N.
- **Bearing of the RA reducer.** With a 10.7 kg telescope, the 5 kg counterweight reduces the moment that tilts this bearing, from about 28 to 20 N·m, but increases the total force, from about 140 to 200 N. This moment is not the torque on the RA axis, whose limit is given lower down. Somebody who pushes with 300 N at the end of the bar, along the RA axis, adds about 90 N·m. The limit of this reducer is not known: 124 N·m is the value of a similar model. Almost no margin would be left.
- **Screws.** In the 300 N push, the most loaded M4 screw is pulled with 652 N, and the most loaded M3 with 601 N. In corner cubes of soft aluminium, the threads then have a margin of about 3.2 (M4) and 2.2 (M3) with the shortest screws that this guide accepts.
- **Tightening loads the threads more than leaning.** At the torques of this guide, the margin of the same threads is only about 1.2 to 1.8 (M4) and 1.2 to 1.7 (M3). It depends on the friction and on the length of the screw. Never go above these torques.
- **Setting the mount down hard is worse than leaning.** With the weight on, a drop of only 1.3 cm on hard ground can load the bar with up to about 800 N.

So: **never lift the mount by the bar, never lean on it, and take the weight off before you move the tripod.**

**Do you need thicker lateral plates?** No. In two calculations, 5 mm instead of 3 mm would reduce the bending of the frame by only 3 to 16 %, and would not take load off the screws. But these plates must always be there: without them, the frame would bend at least 8 times more. If a lateral plate, or even one of the [28 screws of the frame](../../mount/assembly.md#the-28-screws-of-the-frame), is missing, fit **neither a telescope nor a counterweight**.

## Is it for my telescope?

### Three conditions first

The telescope must meet all three **without** the counterweight.

1. **The weight limit of the kits page:** 10.7 kg at most at 48°, 9.8 kg at 43°, until your mount has passed the brake test. Passed means that RA holds at 87 N in both directions. Do this test **without the counterweight and without the bar**: they would give a false result. Do it again after any work on the RA belt: this belt also carries the brake. Between 43 and 48°, use 9.8 kg. Above 48°, keep 10.7 kg. Closer to the equator, use less: the same calculation gives 9.3 kg at 40° and 8.2 kg at 30°.
2. **The telescope alone stays below 20 N·m.** You calculate it below. A passed brake test removes condition 1. **It never removes this one.**
3. **Never more than 15 kg,** whatever the calculation says.

### The rule

Weights in kg, distances in cm.

1. [Balance the tube in DEC](../../mount/assembly.md#before-every-session-balance-the-tube-in-dec).
2. Weigh the telescope as you use it: camera, finder, rings and dovetail bar included.
3. Measure the height of its centre of gravity above the saddle, starting from the face on which the dovetail bar rests. On a refractor, it is about at the height of the centre line of the tube, a little higher if there is equipment on top. If you are not sure, use the larger figure: 1 cm changes the result.
4. Calculate **T = weight of the telescope × (height + 7.85) + 7**. With the new saddle, use 8.05 instead of 7.85.
5. Multiply T by the factor of your latitude: this is the torque of the telescope alone, in N·m. It must stay below 20. If your latitude is between two lines, use the line closer to the equator.

   | Latitude, north or south | Factor | Largest T allowed |
   |---|---|---|
   | 0° | 0.0981 | 203 |
   | 30° | 0.0850 | 235 |
   | 40° | 0.0751 | 266 |
   | 43° | 0.0717 | 278 |
   | 45° | 0.0694 | 288 |
   | 48° | 0.0656 | 304 |
   | 60° | 0.0491 | 407 |

6. Calculate **C = counterweight × distance + 14**. The distance goes from the RA axis to the middle of the weight. **Aim for C = half of T. Never let C go above T:** the weight would then be the heavy side.
7. On the mount, you cannot measure from the RA axis. Measure from the **boss**, the round raised face of the plate on which the bar rests. It is 7 cm from the RA axis. So: distance from the boss = (T ÷ 2 − 14) ÷ counterweight − 7.
8. Multiply T − C by the same factor: this is the torque that is left with the weight.

### Example: 9 kg, 12 cm, 45° of latitude

| Step | Calculation | Result |
|---|---|---|
| Weight limit | 9 kg, for 9.8 kg allowed | allowed |
| T | 9 × (12 + 7.85) + 7 | 186 |
| Telescope alone | 186 × 0.0694 | 12.9 N·m, below 20: allowed |
| Goal for C | 186 ÷ 2 | 93 |
| Distance to the RA axis, with 3.5 kg | (93 − 14) ÷ 3.5 | 22.6 cm |
| Distance from the boss | 22.6 − 7 | **15.6 cm**, to the middle of the weight |
| Torque with the weight | C = 3.5 × 22.6 + 14 = 93.1, then (186 − 93.1) × 0.0694 | 6.4 N·m, half as much |

### Where the weight may sit

Always measure from the boss:

- near face of the weight: **42 mm at least**. Closer, it would crush the plugs;
- middle of the weight: **180 mm at most**;
- with a wide weight, also leave room for the outer collar. On a 230 mm bar, the middle may be at 215 mm minus half the width of the weight, at most.

**Light telescopes:** if T is below 160, a 5 kg weight is too heavy, even as close as it can go. Take 2 to 3 kg, or no counterweight at all.

### Positions for a few telescopes

Calculated for the v2.0 saddle and a weight 40 mm wide, rounded to 0.5 cm. The heights are examples: measure yours. The torques of the telescope alone agree with the [model of the mount](../../engineering/hemy_model.py).

| Telescope, equipped | Height of the centre of gravity | T | Telescope alone at 43° / 45° / 48° | Allowed? | Counterweight, and its middle from the boss | With the weight, at 45° |
|---|---|---|---|---|---|---|
| Small refractor, 5 kg | 8 cm | 86 | 6.2 / 6.0 / 5.7 N·m | Yes, but the kit brings little | 2 kg at 7.5 cm, or none | 3.0 N·m |
| 80 mm refractor, 7 kg | 10 cm | 132 | 9.5 / 9.2 / 8.7 N·m | Yes, but the kit brings little | 3 kg at 10.5 cm, or none | 4.5 N·m |
| 100 mm refractor, 9 kg | 12 cm | 186 | 13.3 / 12.9 / 12.2 N·m | Yes | 3.5 kg at 15.5 cm, or 5 kg at 9 cm | 6.4 N·m |
| 100 mm refractor, 9 kg | 15 cm | 213 | 15.3 / 14.8 / 14.0 N·m | Yes | 5 kg at 11.5 cm | 7.4 N·m |
| 100 mm refractor, 10 kg | 12 cm | 206 | 14.7 / 14.3 / 13.5 N·m | At 48°: yes. At 43 and 45°: **only after a passed brake test** | 5 kg at 11 cm | 7.0 N·m |
| 100 mm refractor, 11 kg | 12 cm | 225 | 16.2 / 15.6 / 14.8 N·m | **Only after a passed brake test** | 5 kg at 12.5 cm | 7.9 N·m |
| 100 mm refractor, 12 kg | 12 cm | 245 | 17.6 / 17.0 / 16.1 N·m | **Only after a passed brake test** | 5 kg at 14.5 cm | 8.6 N·m |
| 100 mm refractor, 13 kg | 12 cm | 265 | 19.0 / 18.4 / 17.4 N·m | **Only after a passed brake test**, and close to the limit | 5 kg at 16.5 cm | 9.3 N·m |
| 100 mm refractor, 13 kg | 15 cm | 304 | **21.8 / 21.1 / 20.0 N·m** | **NO** | – | – |
| 100 mm refractor, 13 kg | 18 cm | 343 | **24.6 / 23.8 / 22.5 N·m** | **NO** | – | – |
| Any telescope, 15 kg | 18 cm | 395 | **28.3 / 27.4 / 25.9 N·m** | **NO** | – | – |

> [!WARNING]
> **Do not be misled by the torque with the weight.** For the last three lines, 5 kg at 18 cm would bring the torque down to between 11 and 18 N·m at 45°. This looks good, but it is **not allowed**: the telescope alone is too much for the brake.
> At 48°, the 13 kg refractor with its centre of gravity at 15 cm is right at the limit of 20 N·m. An error of 1 cm on this height is enough to go over it: count it as not allowed.
> Closer to the equator, the torque is higher. The 13 kg refractor with its centre of gravity at 12 cm gives 22.5 N·m at 30° of latitude: not allowed there.

## Before you order

**Order nothing before these five checks.**

1. Your telescope meets the [three conditions](#three-conditions-first), and you know the weight you need and its position.
2. There is room for the bar and the weight: see [Volume to keep free](#volume-to-keep-free).
3. With no telescope on the mount, look at the twelve M4 screws of the two main frames. Take out one screw at a time, measure it and put it back: 1.0 N·m at most for an M4x10.
   - The six under main frame A must be **M4x10, each with a 0.8 mm M4 washer under its head**, as in [step 2 of the assembly guide](../../mount/assembly.md#step-2-mount-the-ra-reducer-on-main-frame-a). Without this washer, the tip of the screw touches the other screws in the cube.
   - The six of main frame B must be **M4x10 without a washer**: [how to reach them](#check-the-six-screws-of-main-frame-b).
   - An M4x8 has only 2 to 3 mm of thread in its cube: put it back by hand, without force. Buy a new M4x10 for each M4x8, and the washers that are missing. Fit them before you put a telescope back on.
4. Measure your plugs. The window accepts, according to the 3D model:

   | Plug | Largest size | Remark |
   |---|---|---|
   | USB-C, straight | 12.35 × 6.5 mm | an angled plug probably does not fit |
   | Hand controller, 3.5 mm jack | 11 mm in diameter | an 11 mm plug passes only 0.3 mm from the USB-C plug: a thinner one is better |
   | Power, 5.5 × 2.1 mm jack | 14 mm in diameter | beside a 10 mm plug, 21.4 mm are free for your finger on the switch. Beside a 14 mm plug, 19.4 mm, and this plug passes less than 1 mm from the switch |

5. If you can, print the plate in plastic first, from its [STEP file](step/HEMY%20Counterweight%20-%20Counterweight%20plate.step). Hold it against the bottom plate, then try your plugs and the switch. **The printed plate must never carry a weight.**

<img src="pictures/window.png" width="640" alt="Front view of the yellow plate without the bar. In the window, from left to right: USB-C plug in white, 3.5 mm plug in blue, power plug in green, and the switch. Below: the round boss with its threaded hole, then the engraved text">

*The window with plugs of the largest size. White: USB-C. Blue: hand controller. Green: power. The switch is on the right.*

## Order the parts

### Machined part

| Part | Quantity | Material | Files |
|---|---|---|---|
| Counterweight plate | 1 | 6061-T6, 116 × 117 × 18 mm, about 450 g. As machined, or anodised with its M12 thread plugged | **[Drawing for the workshop](drawings/HEMY%20Counterweight%20-%20Counterweight%20plate.pdf)** ([in French](drawings/HEMY%20Counterweight%20-%20Counterweight%20plate.fr.pdf)), [STEP](step/HEMY%20Counterweight%20-%20Counterweight%20plate.step), [STEP without text](step/HEMY%20Counterweight%20-%20Counterweight%20plate%20without%20text.step) |

The [complete kit](step/HEMY%20Counterweight%20-%20Counterweight%20kit.step) is also there, with every part in place.

**Always send the drawing with the STEP file:** a STEP file does not say which hole is threaded. Both describe the same part, even if the drawing gives another name for the STEP file. Ask the workshop to confirm these points:

- only **one** hole is threaded, the one in the middle: M12 × 1.75, milled after the entry chamfer, with at least 13.5 mm of full thread;
- the bottom of this hole is **flat**, 15.2 mm below the boss face (+0/−0.2 mm). An ordinary pointed drill would go too deep: at least 1.8 mm of metal must remain;
- the other four holes are plain. Their screw heads rest at **6.4 mm** (M4) and **7.0 mm** (M3) from the face of the pads, ±0.1 mm. These two depths set how far the screws go into the mount;
- the four pads on the back lie in one plane, within 0.05 mm, with a fillet of 0.7 mm at their foot. Do not accept a smaller fillet;
- the text is engraved 0.4 mm deep, or marked with a laser. For laser marking, send the STEP file without text.

The text is in English, for builders of all countries:

| On the plate | Meaning |
|---|---|
| `MAX 5 kg` | never a heavier weight |
| `CENTRE 180 mm FROM BOSS` | middle of the weight at 180 mm from the boss, at most |
| `BAR M12 x 1.75, STUD 10-14 mm` | the only thread that fits, and the length of the threaded end |
| `OUTER COLLAR ALWAYS` | never without the outer collar |
| `DO NOT LIFT OR LEAN` | do not lift the mount by the bar, do not lean on it |
| `TELESCOPE LAST ON, FIRST OFF` | the telescope goes on last and comes off first |

### Parts to buy

| Part | Quantity | What to check |
|---|---|---|
| Counterweight bar, 20 mm in diameter, 230 mm long without its threaded end | 1 | **M12 × 1.75** thread, flat shoulder, threaded end of **10 to 14 mm**. Bars in M12 × 1.25 and M12 × 1.5 also exist: they do not fit |
| M12 washer, steel, 2.5 mm thick | 1 | only if the threaded end measures more than 14 mm, up to 16 mm |
| Shaft collar DIN 705 A20: 20 × 32 × 14 mm, with an M6x8 set screw | 2 | one on each side of the weight |
| Counterweight sold as 5 kg or less | 1 | **real 20 mm bore**: the same models also exist in 18 and 25 mm. 150 mm in diameter at most, 30 to 80 mm wide, with a clamping knob |
| End cap for the bar | 1 | if your bar takes one |
| Socket head screw **M4x12**, ISO 4762, class 8.8 or higher | 2, buy about 10 | you choose by measuring |
| Socket head screw **M3x12**, ISO 4762, class 8.8 or higher | 2, buy about 10 | same |
| Button head screw **M4x10** | up to 12 | only in place of the M4x8 of the two main frames: see [Before you order](#before-you-order) |
| M4 washer, **0.8 mm** thick | up to 6 | only those missing under the heads of the six M4x10 of main frame A |
| Corner cube C10, 12 mm, M4 | 1 spare | to test the threads. Same seller as those of the mount |
| Corner cube C09, 10 × 10 × 6 mm, M3 | 1 spare | same |
| Medium threadlocker, grease, paint marker | – | |
| Label for the top plate (A05, the side with the handle) | 1 | same lines as on the plate, plus `PAYLOAD NOT INCREASED`. In the home position, the plate faces down and nobody sees its text |

The ZWO BC230 bar has the right diameter and the right length. One owner measured 12 mm on its threaded end. The maker does not give this value: **measure yours.** A bar with one M12 end and one M16 end may also fit. For the TS-Optics G25M12, the text and the photo of the shop do not agree about the threaded end: ask before you buy.

A "5 kg" weight often weighs 5.1 kg. This is accepted, up to **5.2 kg** on your scale.

### Tools

- Hex keys 2, 2.5 and 3 mm.
- A torque screwdriver from 0.3 to 1.3 N·m, with 2, 2.5 and 3 mm bits. The 2.5 mm bit must be long: at least 45 mm outside the handle, 8 mm in diameter at most, to pass beside the saddle. A bit of 75 to 100 mm is right. Its tip must be slimmer, 6 mm in diameter at most over 5 mm: the pocket of the M3 screws is only 6.2 mm wide.
- A strap wrench, a luggage scale, a strap for the pull test, a scale to weigh the telescope and the weight.
- A caliper with a depth rod, a 30 cm ruler, a 0.4 mm feeler gauge, an M12 nut, a magnet.
- A plastic hook, a drill with 3.2 and 4.3 mm bits, a deburring tool, a fine file.
- A small vice or pliers to hold a spare cube. Screws or two strong clamps to fix your wedge to a bench.

## Check the parts you receive

1. **Plate:** put its back on a sheet of glass. It must not rock on its four pads.
2. **Thread of the bar:** screw an ordinary M12 nut onto it by hand. It must turn freely over the whole length. If it jams, the pitch is wrong: do not use this bar.
3. **Threaded end of the bar:** measure it from the shoulder.
   - From 10 to 14 mm: good.
   - More than 14 mm, up to 16 mm: put **one** steel M12 washer, 2.5 mm thick, under the shoulder, so that 14 mm at most go into the plate.
   - Less than 10 mm, or more than 16 mm: do not use this bar. Never stack washers. A threaded end that is too long pushes on the bottom of the hole, where only about 2 mm of metal is left.
4. **Weight:** put it on the scale, 5.2 kg at most. It must slide on the bar without play that you can see.
5. **Strap wrench:** try it on the bar. If it slips on the smooth steel, you cannot tighten the bar: find another one before you go on.

## Fit it on the mount

Follow the [rules for every kit](../README.md#rules-for-every-kit).

### Check the six screws of main frame B

These six M4x10 are on the outside of main frame B, behind the saddle. By calculation, they are among the most loaded screws of the frame. Check them now: from step 1, the mount lies on its saddle, which hides them.

- **a.** Take the telescope off: DEC has no brake. No counterweight either. Leave the mount on its tripod, in its home position.
- **b.** With the new saddle, wrap the 2.5 mm bit in insulating tape: at 90°, it passes 5 mm from the connector drawer, where the 12 V arrives.
- **c.** Switch the mount on, wait until the date and the time are known, then start tracking: the motors now hold both axes.
- **d.** Stand behind the mount, on the side of its base. With the direction buttons, turn DEC to the position of the table. The angles start from the home position. "To the right" means that the front of the saddle, on the handle side, points to the right.

  | Saddle | Position of DEC | Screws you can reach |
  |---|---|---|
  | v2.0 | **45°** (38 to 51°), knobs towards the handle | all six |
  | Saddle kit | **45° to the right** (32 to 57°) | the left one, on the handle side |
  | Saddle kit | **90°** (86 to 94°), knobs towards the handle | the four along main frame A |
  | Saddle kit | **45° to the left** (32 to 57°) | the right one, on the handle side |

  These angles are read in the 3D model. If a head stays behind the edge of the saddle, correct with the buttons. Never put the key in at an angle.
- **e.** Wait until the axis stops. **The first time, take out each of these screws, one at a time, and measure it: it must be an M4x10.** There, an M4x8 has only 2 mm of thread: do not tighten it to 1.0 N·m, replace it with an M4x10. Then check the screws at **1.0 N·m**, as explained with the [table of the 28 screws](../../mount/assembly.md#the-28-screws-of-the-frame). **Nobody touches the controls while a tool or a finger is behind the saddle.** Count the heads: there must be six, all sitting flat.
- **f.** Bring DEC back to the home position with the buttons.
- **g. Only with the Power kit:** one of the six screws under main frame A is hidden by the small box of fuse F3. If you did not check it when you fitted the new flange, turn RA by 60 to 90° with the buttons, so that the saddle leans **to the right**. Unplug the supply and the cables, take the mount off the tripod and check this screw at 1.0 N·m. Put the mount back on the tripod and plug it in again. Then bring RA back to the home position: steps 3 to 6 of [Switch on](#switch-on-always-in-this-order).

### Open the mount

1. Bring the mount to its home position with the motors: saddle on top, its groove parallel to the RA axis. Take the telescope off. Unplug the supply, then the USB cables. Lay the mount on something soft, on its saddle, **with the bottom plate facing up**.
2. Remove the four screws of the bottom plate A06: 2 M4x6 and 2 M3x5. **Keep them:** you need them again if you take the kit off.
3. Lift A06 by the edge of one of its openings, with the plastic hook. **No metal tool:** with the Power kit, the fuse board is just behind.

### Prepare the screws, with A06 off the mount

<img src="pictures/screws.png" width="560" alt="Section through the yellow plate and the bottom plate. At the top, an M3 screw in its small corner cube. At the bottom, an M4 screw in its larger cube, just above the tip of another screw that comes from below, through main frame A">

*Section through an M3 screw, at the top, and an M4 screw, at the bottom. Yellow: the new plate. Thin grey plate: A06. The screw that comes from below is the M4x10 of main frame A: an M4 that goes 4.0 mm behind A06 hits it.*

4. Check the four holes of A06. Each new screw must fall through its hole by its own weight. If it does not, open the hole to 4.3 mm (M4) or 3.2 mm (M3). Then remove the burrs on both faces, and all the metal chips.
5. Choose the screws by measuring. Hold the plate and A06 together, push a screw fully in, and measure what comes out **behind A06**:

   | Screw | Behind A06 | On the plate alone, from the face of the pads |
   |---|---|---|
   | M4x12 | **3.3 to 3.8 mm** | 5.3 to 5.8 mm |
   | M3x12 | **2.8 to 3.2 mm** | 4.8 to 5.2 mm |

   The last column is only for an A06 of exactly 2.0 mm. **Too long:** the screw stops on another screw inside the cube. It feels tight but clamps nothing. Shorten it. **Too short:** the thread can strip. Take another screw. Inside the range, prefer the longest screws: the thread holds better.

   For each screw, also write down how deep its head is below the front face of the plate. Put the depth rod on the rim of the head, not in its hollow. **Keep each screw for its own hole:** you need this depth in step 10.
6. Test the threads on the **spare** corner cubes, never on those of the mount. Hold the plate and A06 together, and pass a screw that you chose through both, into the spare cube, held in a small vice or with pliers. Tighten it three times, to **1.3 N·m for the M4** and **0.65 N·m for the M3**. If a thread turns soft, do not fit the kit on cubes of this kind: put A06 back with its old screws. A magnet tells you whether a cube is steel.

### Check the eighteen other screws

7. Each corner cube that will hold the plate is itself held by two other screws. The other screws of the frame count too: if they are not tight, the frame can slip. Check these eighteen screws with the torque screwdriver, and never go above these values:

   | Screws | Where | Torque, at most |
   |---|---|---|
   | 2 M4x10, each with its 0.8 mm washer | under main frame A, on the A06 side | 1.0 N·m |
   | 2 M4x6 | lateral plates, next to A06, on the main frame A side | 1.0 N·m |
   | 2 M3x5 (M3x6 on some existing mounts) | lateral plates, next to A06, on the top plate side | 0.5 N·m |
   | 2 M3x5 | top plate, next to A06 | **0.3 N·m**: only 2 mm of thread hold them |
   | 4 M4x10, each with its 0.8 mm washer | under main frame A, on the saddle side | 1.0 N·m |
   | 4 M4x6 | lateral plates, on the saddle side | 1.0 N·m |
   | 2 M4x6 | top plate, on the saddle side | **0.7 N·m**: only 3 mm of thread hold them |

   These torques are calculated, not tested. If the screwdriver does not reach a screw, use an ordinary hex key, with its short arm in the screw and the forces given below the table of the [28 screws of the frame](../../mount/assembly.md#the-28-screws-of-the-frame). With the Power kit, one of the four M4x10 on the saddle side is hidden. Do not check it here, but with the mount closed, as in [point g](#check-the-six-screws-of-main-frame-b).

   If your lateral plates have M3x6 screws, look at their heads: they must sit flat. If one does not, its tip stops on the screw of the top plate, inside the small cube, and it clamps nothing. Shorten it by 1 mm or use an M3x5.

### Fit the plate

8. **With the Power or Saddle kit,** first lay a strip of paper on the wires, near the opening, and hold A06 in its place. The paper must still slide. If not, bend back the wire that presses. Then put A06 back. Lay the plate on it, with the window in front of the connectors. Put one drop of threadlocker on each screw, and start all four by hand, each in its own hole: the M4x12 next to main frame A, the M3x12 next to the top plate.
9. Tighten in a cross pattern, a little at a time: **1.0 N·m for the M4x12, 0.5 N·m for the M3x12. Not more.** If a screw turns without getting tight, stop: its thread has gone. Replace the corner cube.
10. Measure again how deep the heads are below the front face of the plate. You must find the depth that you wrote down in step 5, within 0.1 mm: about **3.6 mm** for the M4, **4.0 mm** for the M3. A head that is higher means that the screw stops on something: take it out and measure it again.
11. Slide the 0.4 mm feeler gauge between the plate and the edges of the mount, all around. It must pass everywhere, except at the four corners, where it stops against the pads: this is normal. The plate may touch A06 only with these four pads.
12. With the supply still unplugged, push every plug fully in and move the switch both ways. Then take the plugs out.

### Fit the bar

> [!CAUTION]
> **Never tighten or loosen the bar on a tripod, today or later.** The pull, 75 N or more, can tip it over. Take off the telescope, then the weight, and unplug the supply. Put the mount on a bench or on the ground, and fix it or have a second person hold it.

13. Fix the mount to a bench. The simplest way: put it on its wedge, the base with the Vixen clamp, and fix the wedge to the edge of the bench with screws or two strong clamps. Turn the wedge so that the bar will be over the edge. Do not put the clamps on the mount itself.
14. Clean the thread of the bar and of the plate, and put a little grease on it. Screw the bar in by hand until its shoulder touches the boss, or the washer, **all around**. If it stops before, take it out and [measure its threaded end](#check-the-parts-you-receive) again.
15. Tighten the bar to **15 N·m, 18 N·m at most**. Put the strap wrench on the bar, close to the boss. Hook the luggage scale **onto the handle of the wrench, 20 cm from the centre line of the bar**, and pull at a right angle to the handle until it reads **7.5 kg**, 9 kg at most. If somebody holds the mount, it must be by its body, not by the saddle. By hand you only reach about 2 N·m, and the bar could come loose.
16. Draw a paint line across the bar and the boss. If the line is broken one day, the bar has turned.

## Check it with the mount on a bench

### Pull on the bar

> [!CAUTION]
> **Fix the mount firmly to a bench, as in step 13. Never do this test on a free tripod:** the pull can tip it over, on you.

1. Do this test only after you have checked the 28 screws of the frame. Also wait until the threadlocker has set: follow the time given on the bottle, often 24 hours.
2. No telescope, no weight, supply unplugged. Nobody stands next to the bar or below it.
3. Tighten a collar at the end of the bar. Put a strap around the bar, just before this collar, so that it cannot slip off. Hook the luggage scale to the other end of the strap, and pull from there.
4. Pull **in the direction of the RA axis**, which goes through the centre of the base flange. Pull slowly, up to **10 kg** on the scale, never more: first away from the wedge, then towards it.
5. You must hear no click, and see no gap under the shoulder of the bar or at the corners of the plate. A click means that a joint has moved: check the 28 screws and do the test again.
6. Check the 28 screws again. To check means: set the torque screwdriver to the same torque as before and turn in the tightening direction. The screw must not move.
   - First the four screws of the plate. If one of them turns, take it out, clean it, put new threadlocker and tighten it again.
   - Then the twelve screws of the lateral plates and of the top plate. If one of them turns, tighten it to its torque and check the other screws of the same cube.
   - Next the six of main frame B, [as before](#check-the-six-screws-of-main-frame-b). You have to plug the supply in for this check: unplug it again afterwards. With the Power kit, first turn RA as in [point g](#check-the-six-screws-of-main-frame-b): in the home position, one of the screws of the next point is hidden.
   - Last the six under main frame A, when the mount comes off the wedge. Before that, the torque screwdriver has no room.
7. Tighten the bar to 15 N·m again: the parts settle under the first load. Draw a new paint line if the old one has moved.

### Put the weight on, always in this order

**Before you touch the weight:**

- The mount must already be where the bar will turn. The [first turn](#first-turn) needs a free circle with a radius of 33 cm around the RA axis. If your bench does not leave this room, put the mount on its tripod **now**, set up as in [Use at each session](#use-at-each-session). **Never carry the mount with the weight on:** if the weight is already there, take it off first.
- Leave the supply unplugged at the battery or power supply end. Plug the cables into the window, and set the switch of the mount to on. Once the weight is there, your hand has almost no room left.
- Tie the cables. Those that go into the window turn with the mount: tie them to the side of the mount, with enough length for the whole turn. The supply cable of the Power kit does not turn: tie it along the wedge.
- Put the outer collar, its screw already loose, and the hex key within reach. It is easier with two people.

In the home position, the bar slopes down. **A weight of 5 kg slides off by itself.** Never put a foot under it, and let nobody else do so.

1. Slide the **inner collar** on. Its outer face must be at: distance of the middle of the weight − half its width. Example with a weight 4 cm wide: 15.6 − 2 = 13.6 cm from the boss. Never less than 4.2 cm. Mark this place on the bar with the paint marker, then tighten the collar with the hex key.
2. Slide the **weight** against it, and **keep holding it**.
3. Turn its **knob** towards the side with the handle (top plate A05), away from the base flange, and tighten it.
4. Slide the **outer collar** against the weight, and tighten it. Fit the end cap if you have one.
5. Only now, let go of the weight, slowly.

Tighten the set screws of the collars to about 4 N·m (calculated): firmly, with a normal hex key. Then check the distances from the boss: 42 mm at least to the near face, 180 mm at most to the middle.

### Take the weight off, always in this order

The telescope is already off, and the power is off at the supply end.

1. Put one hand under the weight. **Its knob stays tight.** Take off the end cap, then the outer collar.
2. Hold the weight against the inner collar. With two people, one of them holds it with both hands.
3. Loosen the knob **last**, then slide the weight off the bar with both hands.

### Switch on, always in this order

The switch of the mount is behind the weight, and the RA brake opens for about 1.5 s at power-up. So you switch on from the other end of the supply cable.

1. With a telescope, **hold the tube now, and until the end of this list** (except in step 5): DEC has no brake.
2. Leave the switch of the mount on. Switch on **at the battery or power supply**, never with a hand behind the weight. Choose a supply that has its own switch. If yours has none, plug the cable in at that end, but only with a 12 V supply: see "No capacitor at the input" in the [known issues of the boards](../../mount/wiring.md#known-issues-of-the-boards).
3. Look at the mount. The saddle must be on top, its groove parallel to the RA axis. With the Power kit, the two paint marks must face each other. The firmware does not see a movement made by hand or during power-up.
4. Wait for the date and the time: until then, the mount refuses to move.
5. If an axis is not in its place, start tracking: the motors now hold both axes. **Let go of the tube and of the bar,** bring the axis back with the direction buttons, then hold the tube again.
6. Reset the home position: **Home (Reset)** on the web page, or `:hF#`. This also switches the motors off.
7. Start tracking: this is what switches the motors on. Only then can you let go of the tube.

### First turn

Do it without a telescope, with the weight on. Stay next to the mount the whole time.

1. Mount in its home position, cables plugged in and tied. Put the battery or the power supply outside a circle with a radius of 33 cm around the RA axis.
2. [Switch on, in this order](#switch-on-always-in-this-order). Then keep one hand on the supply plug **at the battery or power supply end**. **Never keep a hand on the switch of the mount:** it turns with the mount, and it faces the weight.
3. Move RA slowly with the direction buttons until the bar is **horizontal**: this is 90° from home. Then do the same on the other side. Nothing may touch, and no cable may pull.
4. On one of the two sides, RA can go on to about 105°: the bar is then about 10° above horizontal. We do not know yet which side it is. Go on slowly on each side, and never further than that.
5. **There is no mechanical stop.** The firmware may stop RA by itself near these angles, but nobody has tried it on a mount, and a mount with an older firmware has RA limits of ±360°. Do not count on it. If the axis goes further, pull the plug.
6. If you have pulled the plug, stay outside the 33 cm circle when you plug it in again: the bar can suddenly swing down. Then start again from step 3 of [Switch on](#switch-on-always-in-this-order).
7. Come back to the home position, switch off at the supply end, then [take the weight off](#take-the-weight-off-always-in-this-order): it must not stay on the mount without a telescope.
8. Do this first turn again at each new latitude: the weight then passes in another place above the tripod.

### Before you put a telescope on it

- [ ] Heads of the four screws at the depth that you wrote down, 0.4 mm gauge passes everywhere except at the pads
- [ ] Threadlocker set, then pull test done on a bench, in both directions: no click, no gap
- [ ] The [28 screws of the frame](../../mount/assembly.md#the-28-screws-of-the-frame) checked and the bar tightened again after this test
- [ ] Paint line across the bar and the boss
- [ ] Weight between two collars, distances measured from the boss
- [ ] First turn done: the bar, the weight and the cables pass everywhere
- [ ] Label stuck on the top plate (A05)
- [ ] Telescope alone below 20 N·m, and weight limit or [brake test](../../mount/assembly.md#step-18-test-the-brake-without-a-telescope) respected

## Use at each session

**Set up**

1. Look at the bar: paint line in place, shoulder closed all around. If you have to fit it or tighten it, do it now, **before** the mount goes on the tripod: see [Move and transport the mount](#move-and-transport-the-mount).
2. Put **one leg of the tripod towards the pole**, under the weight: north in the northern hemisphere, south in the southern one. Hang a heavy bag on the tripod. Below 30° of latitude, add a pier extension: the weight comes close to this leg.
3. Put the mount on the tripod, in its home position, supply unplugged at the battery or power supply end. If the mount is not at home, first bring it back with the motors, without a weight or a telescope, then unplug the supply again.
4. Plug in and tie the cables, then put on the inner collar, the weight and the outer collar, [in this order](#put-the-weight-on-always-in-this-order).
5. Put the telescope on **last**, straight after the weight. [Balance it in DEC](../../mount/assembly.md#before-every-session-balance-the-tube-in-dec), with the power off, then come back to the home position.
6. **Hold the tube.** Then switch on, reset the home position and start tracking, [in this order](#switch-on-always-in-this-order).
7. Let go of the tube only when tracking runs, and before you start a goto. **Then hands off the bar, the weight and the head of the tripod while RA moves.** Nothing detects a contact, and the motor can push with about 200 N at the end of the bar (calculated). With the Homing kit, the path of the weight must also be clear before each homing.

**Take down**

1. Bring the mount to its home position with the motors. **Hold the tube,** then switch off at the supply end: DEC has no brake. Do not take off the camera or any accessory before the telescope: the tube would no longer be balanced.
2. Take the telescope off **first**.
3. Then take the weight off, [in this order](#take-the-weight-off-always-in-this-order).
4. The bar can stay on the mount if the mount does not travel. This is better for its thread.

> [!CAUTION]
> **Never leave the mount with the weight on and the telescope off.** On a light tripod with its leg on the wrong side, a sideways push of about 7 N at the end of the bar can be enough to tip it over. This is less than the weight of 1 kg (calculated, for an assumed tripod).

**After the first night,** take off the telescope and the weight, check the [28 screws of the frame](../../mount/assembly.md#the-28-screws-of-the-frame), those of the plate included, and tighten the bar to 15 N·m again, [never on the tripod](#fit-the-bar). Check the 28 screws again once a year.

### If the power fails or the motors stop

**Hold the tube at once:** DEC has no brake. Switch off at the supply end, so that the power does not come back by surprise. If the mount is in its home position, take it down as usual.

**If it is not in its home position, do not act alone.** One side is heavier than the other, and the RA brake opens for about 1.5 s when the power comes back: the bar or the tube can swing.

- **The power comes back:** one person holds the tube with one hand and the bar with the other, standing beside their path, never below. The other person switches on at the supply end. Then go on from step 3 of [Switch on](#switch-on-always-in-this-order).
- **The power does not come back, or the motors no longer work:** one person holds the tripod and the bar. The other takes off the telescope, then at once the weight, [in this order](#take-the-weight-off-always-in-this-order).

## Move and transport the mount

- Take the **telescope** off, then the **weight**, before you move the tripod or set it down again, **even by one metre**.
- For a journey by car, take the bar off too, [never on the tripod](#fit-the-bar).
- Never lift the mount by the bar.
- Each time you fit the bar again, do steps 13 to 16 of [Fit the bar](#fit-the-bar) **before** the mount goes on the tripod. Without a bench, a second person holds the mount. Wipe off the old paint line and draw a new one. After the first session, tighten the bar to 15 N·m again: the parts settle.

**After a knock, a fall, or if somebody leaned on the bar,** follow the steps below. Follow them too if the bar or the weight has hit something with the motors running: the motor can push with about 200 N, more than what can make the joints slip.

1. Take off the telescope, then the weight, [in this order](#take-the-weight-off-always-in-this-order).
2. Replace a bent bar.
3. Check the [28 screws of the frame](../../mount/assembly.md#the-28-screws-of-the-frame) and the play of the RA axis. Check that all the plates lie flat.
4. If a screw is missing, or if a thread is damaged, fit **neither a telescope nor a counterweight** until it is repaired.
5. Do the polar alignment again.

## Open the mount later

To change fuse F1 or F2 (Power kit), to [check the cables](../README.md#check-the-cables-before-you-close) once a year, or for any other work inside, the order is:

1. If the motors work, first bring the mount to its home position. **If they no longer work and the mount is not at home, do not act alone:** see [If the power fails or the motors stop](#if-the-power-fails-or-the-motors-stop).
2. Hold the tube, because DEC has no brake. Switch off, then unplug the supply at the battery or power supply end.
3. Take off the telescope, then the weight, [in this order](#take-the-weight-off-always-in-this-order). If the motors work, now check the six screws of main frame B, [as before](#check-the-six-screws-of-main-frame-b): the pull test at the end asks for it, and the saddle will hide them. Then unplug the supply again.
4. Unplug all the cables of the mount. Take the mount off the tripod and lay it on something soft, on its saddle, **with the plate facing up**. A second person holds its body while you take the bar off.
5. Remove the four screws of the plate, 2 M4x12 and 2 M3x12. They also held A06: keep the mount lying down. **The plate comes off alone.**
6. Lift A06 by the edge of an opening, with the plastic hook. No metal tool.

To close, do steps 5 and 7 to 16 of [Fit it on the mount](#fit-it-on-the-mount) again: measure the screws, check the others, then tighten at the same torques, with new threadlocker. Then do the whole [Pull on the bar](#pull-on-the-bar) test again, before you put the weight on. If you took out the cradle of the Power kit, first check that its two 10 mm spacers are on the table. Do the paper-strip test and the multimeter checks of the [Power kit guide](../power/README.md#check-before-you-put-a-telescope-on-it) again too.

> [!CAUTION]
> **Each set of screws has its plate.** The M4x12 and M3x12 go only through the new plate. Without this plate, fit A06 with its old M4x6 and M3x5 screws: the long ones would hit the other screws inside the cubes, or go too far into the mount.

## Volume to keep free

The bar and the weight turn with RA. Keep this ring free around the RA axis, over the whole turn. It is also there as a [STEP file](step/HEMY%20Counterweight%20-%20Swept%20volume.step).

| | From | To |
|---|---|---|
| Distance from the RA axis | 85 mm | **330 mm** |
| Height, measured along the RA axis from the underside of main frame A | 15 mm **below** | 180 mm above |

- About 1 cm of margin is included. The ring is right for a 230 mm bar, or 250 mm with its end cap, and for a weight of 150 mm in diameter at most, with its knob turned towards the side with the handle (top plate A05).
- In practice: between 8.5 and 33 cm from the RA axis, nothing fixed may rise more than 15.5 mm above the underside of the new flange, or 12.5 mm above the underside of the v2.0 flange.
- Look at everything that does not turn: the wedge and its knobs, a motorised base, the head and the legs of the tripod, the supply cable, a polar alignment camera.
- **If you design or buy a motorised base,** keep this volume free from the start. The clearance with a motorised base has not been checked.
- This ring is only for the bar and the weight. The saddle, its knobs and the telescope need their own room.
