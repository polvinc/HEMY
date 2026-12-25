# HEMY v2.0 assembly guide

This guide takes you from a box of parts to a working mount. It is written for a careful maker who has never built one. Follow the steps in order: some parts can no longer be reached once the next ones are in place.

*Version française : [Assembly.fr.md](assembly.fr.md)*

The steps were checked against the v2.0 CAD model and the author's photos. The words **to be confirmed** mark the points that neither of them settles. If you can settle one, or if a step is unclear, please tell us in the [Discussions](https://github.com/polvinc/HEMY/discussions).

## Contents

- [Safety](#safety)
- [Tools and supplies](#tools-and-supplies)
- [Parts overview](#parts-overview)
- [Before you start](#before-you-start)
  - [The 28 screws of the frame](#the-28-screws-of-the-frame)
- **RA axis**
  - [Step 1: Fit the 70T pulleys on both reducers](#step-1-fit-the-70t-pulleys-on-both-reducers)
  - [Step 2: Mount the RA reducer on main frame A](#step-2-mount-the-ra-reducer-on-main-frame-a)
  - [Step 3: Build the brake unit](#step-3-build-the-brake-unit)
  - [Step 4: Fit the RA motor, the brake unit and the belt](#step-4-fit-the-ra-motor-the-brake-unit-and-the-belt)
- **DEC axis**
  - [Step 5: Check the DEC reducer](#step-5-check-the-dec-reducer)
  - [Step 6: Fit the corner cubes on main frame B](#step-6-fit-the-corner-cubes-on-main-frame-b)
  - [Step 7: Mount the DEC reducer on main frame B](#step-7-mount-the-dec-reducer-on-main-frame-b)
  - [Step 8: Prepare the DEC motor](#step-8-prepare-the-dec-motor)
  - [Step 9: Fit the DEC motor and tension the belt](#step-9-fit-the-dec-motor-and-tension-the-belt)
- **Frame and saddle**
  - [Step 10: Join the two axes](#step-10-join-the-two-axes)
  - [Step 11: Fit the saddle board and route its cables](#step-11-fit-the-saddle-board-and-route-its-cables)
  - [Step 12: Bolt the saddle to the DEC reducer](#step-12-bolt-the-saddle-to-the-dec-reducer)
  - [Step 13: Fit the clamps](#step-13-fit-the-clamps)
  - [Step 14: Fit lateral plate B and square the frame](#step-14-fit-lateral-plate-b-and-square-the-frame)
- **Electronics and closing**
  - [Step 15: Fit the electronics, wire them and test them](#step-15-fit-the-electronics-wire-them-and-test-them)
  - [Step 16: Close the housing](#step-16-close-the-housing)
    - [Check the cables](#check-the-cables)
  - [Step 17: Fit the output flange and the Vixen plate](#step-17-fit-the-output-flange-and-the-vixen-plate)
- **Before the first night**
  - [Step 18: Test the brake without a telescope](#step-18-test-the-brake-without-a-telescope)
  - [Final checklist](#final-checklist)
  - [Before every session: balance the tube in DEC](#before-every-session-balance-the-tube-in-dec)
  - [Next steps](#next-steps)

## Safety

A telescope that falls can injure someone. Read these points before you begin.

> [!WARNING]
> - **DEC has no brake.** With the motor off, only friction holds the tube. Balance the tube before every session.
> - **The RA brake has not been measured.** The calculation gives at most 26 N·m, which is about what a 15 kg telescope needs. Carry no more than the weight given in [step 18](#step-18-test-the-brake-without-a-telescope) until your own mount has passed the test.
> - **Supply the mount with 12 V.** The maximum is 19 V, or 15 V with a [Power or Saddle kit](../upgrades/README.md). Never use 24 V.
> - **The saddle outlet gives whatever voltage you feed in.** With a 19 V supply, a 12 V camera plugged into the saddle receives 19 V.

- Disconnect the power before you touch a wire, a belt or a screw.
- Never plug or unplug a motor while the board is powered.
- Do all the first tests without a telescope.
- Never load the mount without its two lateral plates (A03 and A04), or if one of the [28 screws of the frame](#the-28-screws-of-the-frame) is missing. Without these plates, the calculated force on the screws that join the two frames is about 11 times higher.

## Tools and supplies

| Tool | Used for |
|---|---|
| Hex key 1.5 mm, **ball end** (T01) | M3 set screws inside the reducer shaft; also M2 socket head screws |
| Hex key 2 mm, L-shaped, **short arm of 16 mm at most** | M3 button head screws. Under each motor, only a short arm fits |
| Hex key 2.5 mm | M3 socket head screws and M4 button head screws |
| Hex key 3 mm | M5 button head screws |
| Torque screwdriver that covers 1.8 and 4 N·m, with a **long** 2.5 mm hex bit and a 3 mm one | The 21 screws of the saddle and the output flange; the four screws of the Vixen plate |
| Torque screwdriver from 0.3 to 1.0 N·m or more, with a 2 mm hex bit and a 2.5 mm one. The thin part of the 2.5 mm bit, 8 mm in diameter at most, must stand out of the handle by at least 45 mm | The [28 screws of the frame](#the-28-screws-of-the-frame) |
| Spanners 4, 5.5 and 8 mm | M2 and M3 nuts; M5 and antenna nuts |
| Good Phillips screwdriver | The three tight screws of the brake |
| Fine file (a small grinder also works for the brake shaft) | The flats of the brake shaft and of the motor shafts; screws to shorten |
| Tweezers | Washers and nuts in narrow places |
| Caliper | Gaps and screw lengths |
| Feeler gauge, 0.8 mm (or eight sheets of ordinary paper) | Gap between the RA belt and the screws of the brake |
| Multimeter | Polarity and voltage checks |
| Luggage scale (10 kg or more) and a stiff bar | Brake test |
| Drill with 2.2, 3.2, 4.3 and 5.3 mm bits | Screw holes that are too tight |
| Soldering iron, small flat screwdriver, wire stripper, small hot-air gun | Cables and boards, see the [wiring guide](wiring.md) |

You also need paper, small trays for the screws, a paint pen to mark tightened screws, and medium-strength threadlocker (removable type). For the cables: at least four thin cable ties of 2.5 x 100 mm and a few spares, 15 mm of heat-shrink tube 4 mm in diameter, polyimide tape, and one small adhesive tie base (12 x 12 mm at most). Get a second base if you do not fit the saddle board. For the check of the cables: a flat wooden stick, a lamp and a small mirror. Use threadlocker on the pulley set screws, on the brake hub, on the M3x30 screws of the saddle and the output flange, and on the M5x12 screws of the Vixen plate. Keep it off the 3D-printed parts.

## Parts overview

<img src="pictures/2025-HEMY_disassembled-01.jpg" width="720" alt="All the parts of a HEMY v2 mount laid out by assembly group">

[Open the photo in full size](pictures/2025-HEMY_disassembled-01.jpg)

Each part has a reference that is used in the [bill of materials](parts-list.md), in the drawings and in this guide:

| Reference | Meaning |
|---|---|
| A01 to A13 | CNC-machined aluminium parts |
| B01 to B03 | 3D-printed parts |
| C01 to C23 | Purchased mechanical parts, motors, brake, antennas |
| PCB01 to PCB09 | Electronic boards |
| S01 to S25 | Screws, nuts and washers |
| E01 to E11 | Small parts to solder on the boards, and the battery |

Keep these two documents open while you work:

- The [exploded view](../archive/v2.0-drawing-2025/HEMY2-MainDrawing_03.jpeg) with numbered parts, also in [PDF](../archive/v2.0-drawing-2025/HEMY2-MainDrawing.pdf).
- The [Onshape 3D model](https://cad.onshape.com/documents/5bb7abe94ccc1dfccd880b05/w/c4dcfbc560d188dfaca97350/e/5198383ed1b9d7f502f35102?renderMode=0&uiState=6808b73883ed3655f234ab55), which you can turn and take apart on screen.

## Before you start

1. Count the parts of each step against its table.
2. Try each screw in its hole before you assemble anything. Most plain holes are drawn at exactly the size of the screw, so some may be tight. Open a tight one to 2.2 mm (M2), 3.2 mm (M3), 4.3 mm (M4) or 5.3 mm (M5). Do not force the screw, and never drill a threaded hole.
3. Do not use screws longer than those listed. In each corner cube, screws come in from two or three sides, and their tips almost touch in the CAD. If a screw goes tight before its head touches the metal, do not force it: take it out, shorten it by 0.5 mm and try again.
4. Check your brake shaft (C08). The BOM and the CAD give 5 x 40 mm. An earlier version of this guide gave 45 mm. See the check at the end of [step 3](#step-3-build-the-brake-unit).

This guide gives a tightening torque for the screws of the frame (table below) and for those of the saddle, the flange and the Vixen plate (steps 12 and 17). These torques are calculated, not tested. Elsewhere, tighten by hand with the short arm of the key, evenly and in a cross pattern.

### The 28 screws of the frame

These screws hold the two main frames and the four plates together, through ten corner cubes. All of them go in from the outside. If they are not tight, the joints can slip, and the polar alignment must be done again.

| Screws | Where | Fitted in step | Torque |
|---|---|---|---|
| 2 M4x10, each with a 0.8 mm washer | under frame A, on the bottom plate side | 2 | 1.0 N·m |
| 4 M4x10, each with a 0.8 mm washer | under frame A, on the saddle side | 10 and 14 | 1.0 N·m |
| 6 M4x10, no washer | outside of frame B: four along frame A, two near the top plate | 6 | 1.0 N·m |
| 6 M4x6 | lateral plates, three per plate | 14 and 16 | 1.0 N·m |
| 2 M3x5 | lateral plates, one per plate: it is the smallest | 16 | 0.5 N·m |
| 2 M4x6 | top plate, on the saddle side | 16 | **0.7 N·m** |
| 2 M3x5 | top plate, on the bottom plate side | 15.1 | **0.3 N·m at most** |
| 2 M4x6 | bottom plate, on the frame A side | 16 | 1.0 N·m |
| 2 M3x5 | bottom plate, on the top plate side | 16 | 0.5 N·m |

Never go above these torques. The screws of the top plate get less, because only 3 mm (M4) and 2 mm (M3) of their thread are in the cube. Everywhere, an M4 with only 3 mm of thread in its cube gets 0.7 N·m at most. With the [Counterweight kit](../upgrades/counterweight/README.md), two M4x12 (1.0 N·m) and two M3x12 (0.5 N·m) replace the four screws of the bottom plate.

- **On a mount that is already built, first look at the length of the screws.** Some mounts have M4x8 in place of these screws, or do not have the washers. With no telescope, take out one screw, measure it and put it back before you go on to the next: never two screws of the same cube at the same time.
  - Frame B: an M4x8 has only 2 mm of thread in its cube. **Do not tighten it to 1.0 N·m: the thread would probably strip** (calculated). Replace it with an M4x10 before you put a telescope back on.
  - Frame A: replace an M4x8 with an M4x10 and its 0.8 mm washer. Add the washer if it is missing.
  - Plates: an M4x8 is too long, its tip can touch the other screws in the cube. Use an M4x6.
- **To check a screw:** set the torque screwdriver to the value of the table and turn in the tightening direction. The screw must not move. If it turns, the joint may have moved: tighten it to its torque and check the other screws of the same cube. If it turns without getting tight, stop: the thread of the cube is damaged, replace the cube. Never loosen all the screws of a cube at the same time.
- **Without a torque screwdriver:** put the short arm of an ordinary hex key in the screw and push at the end of the long arm. With a 2.5 mm key (long arm of 56 mm), push with 1.8 kg for 1.0 N·m and 1.3 kg for 0.7 N·m. With a 2 mm key (long arm of 50 mm), 1 kg for 0.5 N·m and 0.6 kg for 0.3 N·m. These forces are calculated. First press with a finger on a kitchen scale to feel them. The other way round, with the long arm in the screw, you only feel whether a screw is loose.
- **When to check the 28 screws:** at the end of step 16, after the first night, then once a year. Switch the power off, and first take off the telescope, then the counterweight if there is one. On the tripod, you can reach 22 screws. For the six of frame B, turn DEC as in point 9 of step 16. Check the six screws under frame A when the mount comes off the tripod. With the new saddle or the new flange, other parts hide these screws: see the [Counterweight kit guide](../upgrades/counterweight/README.md#check-the-six-screws-of-main-frame-b).

---

## RA axis

### Step 1: Fit the 70T pulleys on both reducers

Do this for **both** reducers now. One is for RA, the other for DEC.

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP01-01.jpg" width="320" alt="Harmonic reducer and its 70-tooth pulley">
  <img src="pictures/2025-HEMY2-ASM-STEP01-02.jpg" width="320" alt="Set screws seen inside the hollow shaft of the reducer">
</p>

| Ref | Part | Qty |
|---|---|---|
| C06 | Harmonic reducer ZXK17-100 | 2 |
| A12 | Main pulley, 70 teeth | 2 |
| S07 | Cone point set screw M3x3 | 6 (3 per reducer) |

Tool: 1.5 mm ball-end hex key.

1. Remove the three original set screws from the hollow shaft of the reducer. They are too long.
2. Put the three M3x3 screws (S07) in from the **inside** of the shaft, with the cone point towards the outside. Do not let them stick out yet.
3. Look at the pulley (A12). One side has a wide bore, the other a narrower lip. Turn the **wide side towards the reducer**.
4. Push the pulley onto the shaft until the lip rests on the end of the shaft.
5. Tighten the three set screws a little at a time, one after the other. They push outwards and grip the inside of the pulley.
6. Turn the pulley by hand. It must run true and must not rub on the reducer cover.
7. Repeat for the second reducer.

### Step 2: Mount the RA reducer on main frame A

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP02-01.jpg" width="320" alt="Reducer on main frame A seen from the pulley side, two reducer screws circled in blue">
  <img src="pictures/2025-HEMY2-ASM-STEP02-02.jpg" width="320" alt="Main frame A seen from the output side">
</p>

| Ref | Part | Qty |
|---|---|---|
| A01 | Main frame A | 1 |
| C06 + A12 | Reducer with its pulley, from step 1 | 1 |
| C10 | Corner cube 12x12x12, M4 | 2 |
| S18 | Button head screw M4x10 | 2 |
| S24 | Washer M4, 0.8 mm | 2 |
| S14 | Button head screw M3x30 | 7 |
| S02 | Washer M3 | 7 |
| S10 | Thin nut M3 | 7 |

1. Screw the two corner cubes (C10) onto the plain edge of frame A, opposite the edge with the notches. Use one M4x10 screw per cube, from the outside, with a **0.8 mm M4 washer** (S24) under its head. Tighten to **1.0 N·m**. Without this washer, the tip of the screw touches the screws that enter the same cube in steps 14 and 16. If a screw of steps 14 or 16 goes tight in one of these two cubes before its head touches, take out this M4x10 and shorten it by 0.5 mm. The CAD shows M4x8 screws (S20) on frame A, but they grip only 3 mm of thread. M4x10 screws with the washer grip about 4 mm.
2. Place the reducer in the frame, with the pulley on the same side as the cubes.
3. Turn the reducer until its four large recessed screws sit as in the left photo. They are 90° apart, so four positions are equivalent. If the reducer is 30° off, the motor will not fit later.
4. Centre the reducer. The gap around it is only about 0.25 mm. Slip the same folded strip of paper in at four sides to even it out.
5. Fit seven M3x30 screws, with the **heads on the outside of the frame**. Put a washer and then a nut on the pulley side.
6. Leave three neighbouring holes of the frame empty. With the notched edge at the top, as in the left photo, they are the hole at the bottom centre and the next two on its right, going up. The hole in the middle of the right side does take a screw. The three empty holes are used in step 4.
7. Tighten the seven nuts in a cross pattern, then remove the paper.
8. Only now, remove the two reducer screws circled in blue. The RA motor support will be screwed there in step 4.

> [!IMPORTANT]
> The recessed screws hold the reducer itself together. Never remove them before the reducer is bolted to the frame, and never remove more than the two circled ones.

### Step 3: Build the brake unit

The brake closes when the power is off and stops the RA axis through the belt. This unit has two supports, three spacers, the shaft and its pulley, with the brake on top.

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP03-03.jpg" width="240" alt="Brake shaft assembly without its belt: two green supports, brass spacers, pulley and square hub">
  <img src="pictures/2025-HEMY2-ASM-STEP03-06.jpg" width="300" alt="Finished brake unit with the belt in place">
  <img src="pictures/2025-HEMY2-ASM-STEP03-01.jpg" width="300" alt="Brake fixed to its support, with the M2 screws and nuts on the pulley side">
</p>

| Ref | Part | Qty |
|---|---|---|
| C15 | Brake SWB-003 | 1 |
| A07 | Brake support | 2 |
| C08 | Shaft, 5 mm diameter, with a flat | 1 |
| C05 | Bearing 625ZZ | 2 |
| S03 | Washer M5 | 2 |
| C01 | Pulley GT2, 16 teeth, 5 mm bore | 1 |
| C04 | Belt GT2, 200 mm | 1 |
| C12 | Spacer M3x19 mm, female-female | 3 |
| S05 | Socket head screw M3x10 | 6 |
| S04 | Socket head screw M2x10 | 3 |
| S01 | Washer M2 | 3 |
| S09 | Thin nut M2 | 3 |

#### 3.1 Prepare the brake

The brake comes with M2 screws that are too short to go through the support. They are trapped between two plates, so the brake must be opened.

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP03-04.jpg" width="280" alt="Original M2 mounting screw trapped between the plates of the brake, circled in blue">
  <img src="pictures/2025-HEMY2-ASM-STEP03-05.jpg" width="280" alt="The three Phillips screws that close the brake, circled in blue">
</p>

1. Remove the three Phillips screws circled in the right photo. They are very tight: use a screwdriver that fits well.
2. Lift the plate off slowly and keep the brake flat. There are springs inside, and they must stay in their housings.
3. Replace the three trapped M2 screws (left photo) with the M2x10 screws (S04).
4. Put the plate back and tighten the three Phillips screws.
5. Slide a piece of heat-shrink tube over the two wires of the brake **together**, from their free ends, up to where they leave the brake: 15 mm long, 4 mm inside diameter before shrinking. The wires leave right next to the slot where the brake disc turns: the sleeve protects them. If the wires end in ferrules that do not pass, take them off and fit new ones afterwards.
6. Cover the brake with cardboard and aluminium foil. Use little heat, with the hot air pointing away from the brake, and stop as soon as the sleeve grips the wires. The brake must stay barely warm. Nothing may enter the slot of the disc.
7. Bend the wires away from this slot.

**On a mount that is already assembled, no hot air inside:** it can damage the printed parts, the tapes and the wires. When the wires of the brake are disconnected, slide on a sleeve of the same length, 3 to 3.5 mm inside diameter, without heating it. Push it up to the brake, and hold its other end with one turn of polyimide tape.

#### 3.2 Prepare the shaft

The square hub joins the shaft to the brake. There are two ways to fit it:

| Choice | What to do | Remarks |
|---|---|---|
| **Original hub**, held by its set screw (recommended, as in the photos) | Grind the flat 0.5 mm deeper over the full length of the shaft. The hub needs 4.0 mm between the flat and the opposite side. The shaft is sold with 4.5 mm. | The set screw stops the hub from sliding. |
| **A13 coupling** | Use the shaft as sold. | A13 has no set screw and may slide until the brake no longer holds. Put a 2.5 mm spacer (never more than 3 mm) between the bearing and A13, and use threadlocker. The spacer is not in the BOM. |

Grind a little at a time and try the hub often. Remove the burrs and wipe the shaft clean.

#### 3.3 Assemble the shaft and the supports

1. Screw the three spacers (C12) to one support (A07) with three M3x10 screws. The round pocket for the bearing must face the spacers.
2. Slide the parts onto the shaft in this order, starting from this support:

   | Order | Part |
   |---|---|
   | 1 | Brake support (A07) |
   | 2 | Bearing (C05), in its pocket |
   | 3 | Washer M5 (S03) |
   | 4 | Pulley 16T (C01), **with the belt (C04) around it** |
   | 5 | Washer M5 (S03) |
   | 6 | Bearing (C05), in its pocket |
   | 7 | Second brake support (A07) |

3. Check the direction of the pulley: its teeth are next to the support that will sit on the reducer (the lower support), and its set screws are on the brake side.
4. Screw the second support to the spacers with the other three M3x10 screws.
5. Slide the shaft until its end is just inside the lower support. It must not stick out below, or it will touch the reducer.
6. Tighten the set screws of the pulley, one of them on the flat of the shaft. Use threadlocker.
7. Turn the shaft. It must turn freely, with almost no end play.

> [!NOTE]
> The belt is a closed loop. If you forget it now, you will have to open the unit again.

#### 3.4 Fit the hub and the brake

1. Slide the hub onto the long end of the shaft, as close as possible to the support without touching it (1 mm at most).
2. Tighten the hub set screw on the flat, with threadlocker.
3. Place the brake over the shaft and engage the square hole of its disc on the hub.
4. Turn the brake so that its two wires leave next to the corner of the support that has **no spacer**. On the mount, they then leave **towards main frame B**. Only one of the three positions does this. The photos show another one: do not copy this point. On an existing mount, it only matters if you add the Power kit: its fuse board goes where the wires leave in the photos.
5. Pass the three M2x10 screws through the support. Fit an M2 washer and an M2 nut on each, on the pulley side.
6. Check that the hub sits well inside the disc, then turn the pulley by hand. You must feel a clear resistance, because the brake is closed without power.
7. Look at the back of the brake. The shaft must **not stick out**: in the CAD, it ends just inside. The DEC motor passes only about 0.5 mm behind the brake (calculated with the 166 mm belt). In the photo of the finished unit, the shaft sticks out by about 2 mm: do not copy this. Shorten the shaft if needed.

### Step 4: Fit the RA motor, the brake unit and the belt

This is the most delicate step. Take your time.

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP04-01.jpg" width="280" alt="All the parts for step 4 laid out">
  <img src="pictures/2025-HEMY2-ASM-STEP04-05.jpg" width="280" alt="Motor, pulley, spacers and motor support before assembly">
  <img src="pictures/2025-HEMY2-ASM-STEP04-06.jpg" width="280" alt="Motor support screwed to the motor">
</p>
<p>
  <img src="pictures/2025-HEMY2-ASM-STEP04-02.jpg" width="280" alt="Motor and brake placed on the reducer, seen from above">
  <img src="pictures/2025-HEMY2-ASM-STEP04-03.jpg" width="280" alt="Motor support being fixed to the reducer">
  <img src="pictures/2025-HEMY2-ASM-STEP04-04.jpg" width="280" alt="Belt around the reducer, motor and brake pulleys">
</p>
<p>
  <img src="pictures/2025-HEMY2-ASM-STEP04-07.jpg" width="240" alt="Side view of the brake unit mounted next to the reducer">
</p>

Three differences with the photos. The first one shows the brake unit still open, while yours is already closed with the belt inside. They also show socket head M3x16 screws. Use button heads instead: one of these screws is under the motor, where only a 2 mm key with a short arm fits. Last, they show the washers of the two brake screws (M3x35) under the nuts: put them under the heads, as in point 10.

| Ref | Part | Qty |
|---|---|---|
| C07 | Motor NEMA 17 (17HM15-0904S) | 1 |
| C02 | Pulley GT2, 20 teeth, 5 mm bore | 1 |
| C11 | Spacer M3x21 mm, male-female | 3 |
| A08 | Motor support | 1 |
| S12 | Button head screw M3x12 | 3 |
| S13 | Button head screw M3x16 | 2 |
| S15 | Button head screw M3x35 | 3 |
| S02 | Washer M3 | 5 (2 under the heads of the M3x35 of the brake, 1 under the nut of the third M3x35, 2 under the M3x16 heads) |
| S10 | Thin nut M3 | 3 |
| | Brake unit with its belt, from step 3 | 1 |

**Prepare the motor**

1. Slide the 20T pulley onto the motor shaft, with its set screws on the motor side and its teeth at the end of the shaft. Leave about 2.5 mm between the motor face and the pulley. Take out one set screw, turn its hole to the flat of the shaft and look through it: the flat must fill the hole. If not, take the pulley off and lengthen the flat with a fine file, up to 4.5 mm from the motor face and no deeper than it is now. Keep the shaft pointing down and the bearing covered, so that no filings get in. Then put the set screw back and tighten the set screws lightly for now.
2. Hold the motor support (A08) over the motor to see which corner of the motor stays free. It is the one on the side of the large curved cut-out. The cable of the motor must leave on the side of the round hole and the short slot, as in the photo of the support screwed to the motor. On the mount, the cable of the RA motor then leaves **towards the DEC motor**, and never towards the bottom plate.
3. Screw the three spacers (C11) into the other three corners. Their male thread should be about 4 mm long. If a spacer stops before it touches the motor, the thread is too long: shorten it, do not force it.
4. Slip the belt of the brake unit over the motor pulley. Both sides of the belt must leave through the free corner. From now on, the motor and the brake unit are tied together: handle them as one.
5. Screw the motor support onto the spacers with three M3x12 screws. The heads must sit fully inside their recesses, because this side rests on the reducer.

**Mount the motor and the brake unit**

6. Find the three fixing points of the motor support: one round hole, one short slot next to it, and one long slot at the other end.
7. Place the motor on the reducer. Slip the belt over the 70T pulley at the same time.
8. Put an M3x16 screw with a washer through the **round hole**, into the reducer hole circled at the bottom of the left photo of step 2. Tighten it just enough for the motor to swing around it.
9. Place the brake unit on the reducer, over the two free holes to the right of the bottom centre hole in the same photo.
10. From the outside of the frame, push two M3x35 screws through the frame, the reducer and the lower brake support. For these two screws, put the washer **under the head, outside the frame**, and the nut directly on the support, inside the brake unit: the belt runs just above their tips. Tighten them. The brake does not move after this.
11. Push the third M3x35 screw through the frame, the reducer (bottom centre hole) and the **short slot** of the motor support. Fit a washer and a nut. Leave them loose.
12. Put the second M3x16 screw with a washer through the **long slot**, into the other circled hole. Leave it loose.

**Fit and tension the belt**

13. Check that the belt goes around the three pulleys: 70T, motor and brake. All three are inside the loop, as in the photo with the belt.
14. Check that the belt runs at the same height on the three pulleys. If needed, move the motor pulley, then tighten its set screws, one of them on the flat of the shaft. Use threadlocker.
15. Swing the motor outwards to tension the belt. Tighten the two slot fixings, then the pivot screw.
16. Check the tension as described below.
17. Once the belt is tensioned, turn the 70T pulley by hand over a full turn. At least **0.8 mm** must remain between the edge of the belt and the tips of the two M3x35 screws of the brake. Use a feeler gauge, or eight sheets of ordinary paper (about 0.1 mm each). If there is less, shorten these two screws by 0.5 mm at most, one at a time. This belt also carries the brake: on an existing mount, make this check the next time the housing is open.

**How tight should the belt be?** No value has been measured on HEMY yet: a figure in newtons is to be confirmed. Until then, use these checks:

- The straight parts of the belt show no sag.
- Hold the motor pulley still and try to turn the 70T pulley by hand. The belt must not jump a tooth.
- The belt is no tighter than that. Too much tension loads the motor bearing and makes the belt ring.

The RA axis is now complete. The hardest part is done!

---

## DEC axis

### Step 5: Check the DEC reducer

No new part here. Take the second reducer from step 1 and check that its 70T pulley is fully seated and its three set screws are tight.

This is a good moment to check the ratio of your reducers. It is easy now, because nothing else is connected to the pulley:

1. Make a mark on the pulley, one on the output ring and one on the body.
2. Turn the pulley by hand and count its turns until the output has made exactly one turn.
3. The firmware expects **100** turns. If you count **101**, write it down: two values of `Config.h` must be changed before you use the mount. They are given in item 2 of the [engineering notes](../engineering/notes.fr.md) (in French).

### Step 6: Fit the corner cubes on main frame B

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP06-01.jpg" width="320" alt="Outside of main frame B with six M4 screws">
  <img src="pictures/2025-HEMY2-ASM-STEP06-02.jpg" width="320" alt="Inside of main frame B with six corner cubes">
</p>

| Ref | Part | Qty |
|---|---|---|
| A02 | Main frame B | 1 |
| C10 | Corner cube 12x12x12, M4 | 6 |
| S18 | Button head screw M4x10 | 6 |

1. Place four cubes along one edge and two in the opposite corners, on the inside face.
2. Fix each cube with one M4x10 screw from the outside.
3. Line up the cubes with the edges of the frame, then tighten to **1.0 N·m**. Later, the saddle will hide these six screws.

### Step 7: Mount the DEC reducer on main frame B

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP07-01.jpg" width="320" alt="Reducer placed in main frame B before it is screwed">
  <img src="pictures/2025-HEMY2-ASM-STEP07-02-blue.jpg" width="320" alt="Reducer fixed with nine screws, two reducer screws circled in blue">
</p>

| Ref | Part | Qty |
|---|---|---|
| | Main frame B with its cubes, from step 6 | 1 |
| C06 + A12 | Second reducer with its pulley | 1 |
| S14 | Button head screw M3x30 | 9 |
| S02 | Washer M3 | 9 |
| S10 | Thin nut M3 | 9 |

1. Place the reducer in the frame, with the pulley on the same side as the cubes.
2. Turn it until its four recessed screws sit as in the right photo, with the four cubes at the top.
3. Centre it with four folded strips of paper, as in step 2.
4. Fit nine M3x30 screws from the outside. Put a washer and a nut on each, on the pulley side.
5. Leave one hole of the frame empty: with the four cubes at the top, it is the one at the bottom centre. It is used in step 9.
6. Tighten the nine nuts in a cross pattern, then remove the paper.
7. Only now, remove the two reducer screws circled in blue.

### Step 8: Prepare the DEC motor

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP08-01.jpg" width="320" alt="Motor, pulley, belt, spacers and motor support">
  <img src="pictures/2025-HEMY2-ASM-STEP08-02.jpg" width="320" alt="Motor support screwed to the motor, with the belt around the pulley">
</p>

| Ref | Part | Qty |
|---|---|---|
| C07 | Motor NEMA 17 (17HM15-0904S) | 1 |
| C02 | Pulley GT2, 20 teeth, 5 mm bore | 1 |
| C11 | Spacer M3x21 mm, male-female | 3 |
| A08 | Motor support | 1 |
| S12 | Button head screw M3x12 | 3 |
| C03 | Belt GT2, 166 mm | 1 |

1. Fit the 20T pulley and the three spacers, exactly as for the RA motor (step 4, points 1 to 3). Check the flat of the shaft too. The cable leaves on the same side of the support: on the mount, it then goes **towards the RA motor**, and never towards the bottom plate.
2. Slip the 166 mm belt over the motor pulley. Both sides of the belt must leave through the free corner of the motor.
3. Screw the motor support onto the spacers with three M3x12 screws. The heads must sit fully inside their recesses.

### Step 9: Fit the DEC motor and tension the belt

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP09-01.jpg" width="280" alt="Belt around the 70T pulley of the DEC axis">
  <img src="pictures/2025-HEMY2-ASM-STEP09-02.jpg" width="280" alt="DEC motor mounted on the reducer, seen from above">
  <img src="pictures/2025-HEMY2-ASM-STEP09-03.jpg" width="340" alt="The three fixing points of the DEC motor support">
</p>

| Ref | Part | Qty |
|---|---|---|
| | DEC motor with its support, from step 8 | 1 |
| S13 | Button head screw M3x16 | 2 |
| S15 | Button head screw M3x35 | 1 |
| S02 | Washer M3 | 3 (1 under the nut, 2 under the M3x16 heads) |
| S10 | Thin nut M3 | 1 |

1. Place the motor on the reducer and slip the belt over the 70T pulley.
2. Put an M3x16 screw with a washer through the round hole, into the reducer hole circled at the bottom of the right photo of step 7. Leave it loose enough for the motor to swing.
3. Push the M3x35 screw from the outside, through the frame, the reducer and the short slot. Fit a washer and a nut. Leave them loose.
4. Put the second M3x16 screw with a washer through the long slot, into the other circled hole.
5. Line up the pulleys, then tighten the set screws of the motor pulley with threadlocker.
6. Swing the motor outwards to tension the belt, then tighten the three fixings. With a 166 mm belt, the motor sits about 1.3 mm closer to the 70T pulley than in the 3D model. This is normal, but it also brings the motor closer to the brake. You will check that gap in step 10.
7. Check the tension as in step 4.
8. Turn the 70T pulley by hand for several turns. The belt must stay centred on both pulleys.

The DEC axis is now complete.

---

## Frame and saddle

### Step 10: Join the two axes

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP10-01.jpg" width="280" alt="RA and DEC assemblies side by side before they are joined">
  <img src="pictures/2025-HEMY2-ASM-STEP10-02.jpg" width="280" alt="Cubes of frame B resting on the notched edge of frame A">
  <img src="pictures/2025-HEMY2-ASM-STEP10-03.jpg" width="280" alt="Main frame A screwed to the four cubes">
</p>

| Ref | Part | Qty |
|---|---|---|
| | RA assembly, from step 4 | 1 |
| | DEC assembly, from step 9 | 1 |
| S18 | Button head screw M4x10 | 4 |
| S24 | Washer M4, 0.8 mm | 4 |

1. Stand frame B at 90° to frame A, with its four cubes on the notched edge of frame A. Both motors are inside the angle, and the DEC motor passes over the brake.
2. Make sure that no wire is trapped between the frames.
3. Fit the four M4x10 screws from the outside of frame A, two at each side, each with a **0.8 mm M4 washer** (S24) under its head. Do not use M4x8 screws here: these four screws hold the two axes together. If a screw goes tight before its head touches, shorten it by 0.5 mm. On an existing mount, check that the heads of the six M4 screws of frame A sit flat. If one does not, add the washer.
4. Leave the four screws slightly loose. You will tighten them in step 14.
5. Check the gap between the DEC motor and the back of the brake. It is small: about 0.5 mm according to the calculation. Nothing must touch, because the brake shaft turns. If something touches, check first that the brake shaft does not stick out (step 3.4).

### Step 11: Fit the saddle board and route its cables

The saddle board brings power and USB to the telescope. It is optional and still experimental. If you do not use it, fit only the cover and go to step 12.

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP11-01.jpg" width="320" alt="Saddle, cover, clamps and the saddle board with its cables">
  <img src="pictures/2025-HEMY2-ASM-STEP11-02.jpg" width="320" alt="Cables of the saddle passing through the hollow DEC shaft">
</p>

| Ref | Part | Qty |
|---|---|---|
| A09 | Saddle (Vixen/Losmandy dovetail) | 1 |
| PCB07 | Saddle board, DC and USB (experimental) | 1 |
| PCB09 | USB adapter, at the other end of the USB cable | 1 |
| B01 | Saddle board cover, 3D-printed | 1 |
| S11 | Button head screw M3x10 | 2 |

1. Solder and check the cables of the board first. Follow the [wiring guide](wiring.md).
2. Place the board in its pocket, with the connectors towards the side opening.
3. Lay the cables in the slot that leads to the centre of the saddle.
4. Fit the cover (B01) with the two M3 screws. The two holes in A09 are threaded. Tighten gently: the cover is plastic.
5. Pass the free ends of the cables through the hollow DEC shaft, from the outside to the inside of the housing. The opening is 19 mm wide in the CAD, so pass the connectors one at a time.

> [!WARNING]
> The hollow shaft turns 100 times faster than the DEC axis. A cable that rubs on it will wear through, and the 12 V line of the saddle has no fuse. Put the cables in a braided sleeve and add a 3 A fuse on the saddle line, as shown in the [wiring guide](wiring.md).

**USB: one socket only.** The saddle socket and the main board socket share the same wires, so only one can work at a time. Once the saddle cable is plugged into the main board, the main socket stops working.

### Step 12: Bolt the saddle to the DEC reducer

<img src="pictures/2025-HEMY2-ASM-STEP12-01.jpg" width="320" alt="Saddle screwed to the DEC reducer; this earlier version has six screws">

| Ref | Part | Qty |
|---|---|---|
| S06 | Socket head screw M3x30 | 9 |

> [!WARNING]
> This joint carries the telescope. **Fit nine screws.** The current A09 has 11 holes ([drawing](drawings/A09%20Saddle.pdf)), but at least two of them always face a recessed screw of the reducer. Leave those two holes empty. **Never remove a recessed screw to make room:** these four screws hold the reducer together. The saddle in the photo is an earlier version with 6 holes.

1. Look at the output ring of the reducer. It has 20 positions on a circle: 16 free threaded holes and the four recessed screws. To turn the ring, turn the 70T pulley by hand from inside the housing. Five turns of the pulley move the ring by one hole. Then measure how far the hollow shaft stands out of the face of this ring: 8.5 mm expected. Above 8.8 mm, do not fit the saddle: the shaft would turn too close to the bottom of its recess.
2. Hold the saddle against the ring, with the telescope groove parallel to the RA axis. This is the home position: from there, the cables twist equally both ways. The saddle can be fitted either way round: the CAD and the photos show opposite directions.
3. Count the holes of the saddle that face a free hole. You need **nine**. If you count only eight, turn the ring by one hole and count again.
4. Pull the cables gently through the shaft while you bring the saddle onto the reducer. In the CAD, the shaft ends only 0.5 mm from the bottom of the saddle recess, so the cables must stay in their slot.
5. Start the nine screws by hand before you tighten any of them. If a screw does not go in, do not force it: it is probably facing a recessed screw.
6. Take the screws out one by one, add threadlocker and put them back.
7. Tighten them in a cross pattern, in two passes. The engineering notes recommend class 12.9 screws tightened to 1.8 N·m. This is a calculated value that has not been tested on a mount.
8. Mark each tightened screw with a dot of paint. You will see at once if one turns.
9. Turn DEC by hand. The cables must not move with the shaft.

### Step 13: Fit the clamps

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP13-01.jpg" width="320" alt="Knob, washer, clamp and spring in the right order">
  <img src="pictures/2025-HEMY2-ASM-STEP13-02.jpg" width="320" alt="The two clamps fitted in the saddle">
</p>

| Ref | Part | Qty |
|---|---|---|
| A10 | Saddle clamp | 2 |
| C20 | Knob with M6x40 screw, knob diameter under 28 mm | 2 |
| C22 | Spring, 8 mm outside diameter, 25 mm long | 2 |
| S22 | Brass washer for M6 (seen in the photo, size to be confirmed) | 2 |

1. Slide a washer onto the screw of the knob. Then pass the screw through the clamp, from its flat round side.
2. Slide the spring onto the end of the screw. It sits in the recess of the clamp.
3. Push the clamp into its round hole in the saddle, with the jaw towards the telescope groove, and screw in the knob.
4. Repeat for the second clamp.
5. Tighten and loosen both knobs. The springs must push the clamps open.
6. Turn DEC by hand through a full turn. The knobs must clear the screw heads of frame B. The gap is small, and a knob larger than 28 mm reduces it further.
7. Look at the dovetail bar of your telescope. A Vixen bar must be at least 15 mm thick. If not, keep the tube rings outside the saddle: more than 50 mm from its centre (60 mm with the new saddle). A sheet of paper must pass between the rings and the jaws.

### Step 14: Fit lateral plate B and square the frame

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP14-01.jpg" width="320" alt="Lateral plate B seen from the outside">
  <img src="pictures/2025-HEMY2-ASM-STEP14-02.jpg" width="320" alt="Inside of the housing with lateral plate B fitted on the brake side">
</p>

| Ref | Part | Qty |
|---|---|---|
| A04 | Lateral plate B | 1 |
| S19 | Button head screw M4x6 | 3 |

1. Place lateral plate B on the **brake side** of the frame. The recesses in its corners fit over the cubes.
2. Fit the three M4x6 screws and tighten them lightly. If the one that enters a cube of frame A goes tight before its head touches, see step 2, point 1. The fourth hole is smaller (M3). It is used in step 16.
3. Check that the two frames are square against the plate.
4. Tighten to **1.0 N·m** the four screws left loose in step 10, then the three screws of the plate.

---

## Electronics and closing

### Step 15: Fit the electronics, wire them and test them

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP15-01.jpg" width="320" alt="Inside of the top plate: main board, GPS antenna, Wi-Fi cable and one corner cube">
  <img src="pictures/2025-HEMY2-ASM-STEP15-02.jpg" width="320" alt="Edge of the main board: switch, DC jack, remote socket and USB-C">
</p>
<p>
  <img src="pictures/2025-HEMY2-ASM-STEP15-03.jpg" width="320" alt="Top plate seen from the side, with the Wi-Fi antenna">
  <img src="pictures/2025-HEMY2-ASM-STEP15-04.jpg" width="320" alt="Outside of the top plate with the GPS cover and the Wi-Fi antenna">
</p>

| Ref | Part | Qty |
|---|---|---|
| A05 | Top plate | 1 |
| C14 | Handle, with its own screws and washers | 1 |
| C09 | Corner cube 10x10x6, M3 | 2 |
| S16 | Button head screw M3x5 | 3 (2 for the corner cubes, 1 for the Teensy) |
| C17 | GPS antenna, 25x25 mm | 1 |
| B03 | GPS antenna support, 3D-printed | 1 |
| B02 | GPS cover, 3D-printed | 1 |
| S11 | Button head screw M3x10 | 2 |
| S10 | Thin nut M3 | 2 |
| C16 | SMA to U.FL cable | 1 |
| C19 | Wi-Fi antenna | 1 |
| C13 | Spacer M3x8 mm, female-female | 3 |
| C23 | Spacer M3x11 mm, male-female, 6 mm male thread, for the USB adapter (PCB09) | 1 |
| S17 | Button head screw M3x6 | 5 (3 on the plate side, 2 for the board) |
| PCB01 | Main board, without its modules | 1 |
| E10 | Rechargeable cell ML1220 | 1 |
| PCB04 | Teensy MicroMod, fitted in 15.2 | 1 |
| PCB06 | TMC5160 driver, fitted in 15.2 | 2 |
| PCB05 | Brake driver, fitted in 15.2 | 1 |
| PCB02 | Wi-Fi module, fitted in 15.2 | 1 |

#### 15.1 Prepare the top plate

1. Fit the handle first, while its screws are easy to reach. Use the screws and washers supplied with it, from the inside of the plate. The holes in the plate are 4 mm, so the M5 screws shown in the CAD do not pass.
2. Fix the two small cubes (C09) in the two corners on the connector side, with one M3x5 screw each from the outside. Tighten to **0.3 N·m at most**: these two screws have only 2 mm of thread in the cube.
3. Place the GPS antenna in the opening of the plate, with the flat ceramic side facing outwards. Put the cover (B02) outside and the support (B03) inside. Fix them together with the two M3x10 screws from the outside and the two nuts inside.
4. Pass the SMA socket of the cable (C16) through its hole and tighten its nut. Screw the Wi-Fi antenna on from the outside. The two connectors must be of the same type, SMA or RP-SMA (see the [BOM](parts-list.md)). Point the antenna **along the handle, towards the GPS cover**, never towards the saddle: the knobs would hit it when DEC turns.

   Then stick on the adhesive base that will hold the Wi-Fi cable, on the inside of the plate. It is easier now, while the plate is empty. On an existing mount, the main board can stay in place.
   - Size: 12 x 12 mm at most, and 5 mm high at most with its tie.
   - Place: the centre of the base is **12 mm** (11 to 13) from the edge of the plate on the frame B side, and about 18 mm from the axis of the SMA socket, towards the GPS antenna. The first 3 mm of the plate rest on frame B: closer to the edge, the base would keep the plate from closing.
   - Degrease the metal, then press for 30 s.
5. Fix the three spacers (C13) to the plate with three M3x6 screws from the outside.
6. Prepare the main board now, because some places cannot be reached later:
   - Check that the [parts to solder](parts-list.md#parts-to-solder-on-the-boards) are in place: switch, DC jack, terminals and sockets.
   - Make the small repair described in the [BOM](parts-list.md#files-to-order-the-boards): bridge pins 3 and 4 of the memory chip U11 with solder. This chip is under the Teensy.
   - Put the **ML1220 rechargeable** cell (E10) in its holder, on the back of the board. Never use a CR1220.
7. Place the main board on the spacers, with its connectors towards the edge between the two cubes. Fix its two corners with two M3x6 screws. The third spacer is under the edge of the Teensy: its screw is fitted in 15.2. The photos also show washers and hex nuts or short spacers on the board. They are not in the CAD: the exact fixing is to be confirmed.
8. If you use the saddle board, prepare the place of its USB adapter (PCB09). Take out the M3x6 screw of the corner next to the DEC motor terminal. Plug the adapter into its socket U13, between the two motor terminals (see the [wiring guide](wiring.md#main-board-connectors)), with its screw hole over this corner. Measure the gap between the two boards at this corner: 11.2 mm expected. Unplug it, then fit the **11 mm M3 spacer** (C23) in place of the screw. If your gap is different, take a spacer of the right length. Keep the screw: it holds the adapter on the spacer in step 16.

#### 15.2 Wire the mount

Do the wiring with the power disconnected. The details of each connection are in the [wiring guide](wiring.md).

1. Connect the two motors to the main board. Leave the modules (Teensy, drivers, brake driver, Wi-Fi) off for now.
2. If you fit the DC board in the base flange (step 17), pass its cable through the hollow RA shaft now.
3. Do parts 1 and 2 of the [checks before the first power-up](wiring.md#checks-before-the-first-power-up). They are done without the modules.
4. Disconnect the supply, then [fit the modules](wiring.md#fit-the-modules): the Teensy with an **M3x5** screw (M3x6 if you put a cable clip under its head), the two drivers and the brake driver. On an existing mount, an M3x6 can stay if the Teensy does not move. A driver fitted the wrong way round is destroyed at power-up: check its direction twice.
5. Connect the two wires of the brake to the brake driver. With the brake turned as in step 3.4, they point towards the large DEC pulley, only about 3 cm away in the 3D model. Right at the brake, bend them back towards the RA motor, away from the slot of the disc. Their sleeve (step 3.1) must stay against the brake. Then lead them up to the brake driver through the gap between the two motors, side by side and not crossed: by calculation, this gap is only a little over 2 mm at its narrowest. Leave no loop on the pulley side, and hold them with a thin cable tie. Then turn the 70T pulley of DEC by hand over a full turn: it must not touch the wires. The exact route is to be confirmed on a mount.
6. Connect the GPS antenna **before** you plug in the Wi-Fi module (PCB02): the GPS socket is under this module. Flash the module first, see the [firmware guide](firmware/README.md#wi-fi-module). Then connect the Wi-Fi antenna cable (C16) to it.

   Tie this cable under the top plate: loose, it can fall onto the DEC belt. The photos show it loose: do not copy this point.
   - Route: from the SMA socket to the base, then along the edge on the frame B side. Next over the GPS support (B03), in its half **on the lateral plate A side**. Then between the two motor terminals, between the two drivers without touching their heat sinks, and over the Teensy to the Wi-Fi module. The USB adapter (PCB09) must be able to go in beside the cable, without trapping it.
   - Close a 2.5 x 100 mm tie on the base. This route needs 122 to 130 mm of cable and stays 19 mm or more from the DEC belt (calculated).
   - Never cross the other half of the GPS support, on the DEC motor side: there is only about 2 mm, and the plate would pinch the cable.
   - If you choose another route, keep at least **8 mm** between the cable and the DEC belt. The cable must never hang lower than the motor terminals.
   - If the cable is longer than 150 mm, make **one** flat loop between the socket and the base, with a radius of 8 mm or more, held by the same tie.
   - On an existing mount, do this when the top plate lies beside the mount. When it is only a few centimetres open, there is no room to stick the base on.
7. Leave the USB adapter of the saddle (PCB09) **unplugged** for now, so that the USB socket of the main board works.
8. Leave enough cable to open the top plate later without pulling on a connector. Fold the spare length of the motor cables flat above the RA motor. If it does not fit, shorten the wires, but the open top plate must still be able to rest beside the mount. Do not tie this fold yet: its tie is closed in step 16, once the plate is screwed on.
9. Tie both motor cables to the spacer of the USB adapter (C23), with a thin cable tie. Put the head of the tie on the side away from the DEC motor. Leave no spare length between this tie and the terminals. Without this spacer, use a second small adhesive tie base on the top plate, next to the same corner of the board. Once the plate is in place, no wire may hang lower than the motor terminals on the side of the DEC pulley: its belt is just below. Check this on an existing mount too.
10. Finish with part 3 of the same checks.

#### 15.3 Flash the firmware and power up for the first time

Do this before you close the housing, **without a telescope**.

1. Rest the top plate on something that does not conduct. No board may touch metal.
2. Keep the wires, your sleeves and your fingers away from the belts and pulleys.
3. Check the polarity and the voltage of your supply with a multimeter. The input has no protection against reversed polarity. Put a 5 A fuse on the supply cable.
4. Flash the firmware of this repository. Follow the [firmware guide](firmware/README.md): it also explains when to switch the board on.
5. Switch the mount off, then on again. The white LED of the main board must light up.
6. Send `:GVP#`. The mount must answer `On-Step#`.
7. Set the date, the time and your location from the application, or wait for the GPS. **Nothing moves until the date and time are known.** This is a safety setting, not a fault.
8. Start tracking. It does not start by itself. This switches the motors on, and you should hear the brake release. Before that, the direction buttons have no effect.
9. Move each axis a little with the direction buttons, at low speed.
10. Check that each axis moves in the right direction. If not, change `AXIS1_REVERSE` (RA) or `AXIS2_REVERSE` (DEC) in `Config.h` and flash again.
11. Watch both belts for several turns of the pulleys. They must stay centred and must not jump.
12. If the mount was used before with another firmware, check the slew speed. The board can remember an old one. Send `:SX93,3#`, then check with `:GX97#`. See the [firmware guide](firmware/README.md).
13. Switch the mount off. The brake must close. Try to turn the RA output by hand: it must resist firmly.

> [!NOTE]
> The RA brake can open for a moment when you switch the mount on. The calculation gives 0.3 to 0.5 s without motor power, then about 1 s more while the motor driver calibrates. Once a telescope is fitted, always switch on in the home position, or hold the tube.

### Step 16: Close the housing

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP16-01.jpg" width="320" alt="Top plate with all the cables connected">
  <img src="pictures/2025-HEMY2-ASM-STEP16-02.jpg" width="320" alt="Housing closed on three sides, before the bottom plate is fitted">
</p>
<p>
  <img src="pictures/2025-HEMY2-ASM-STEP16-03.jpg" width="320" alt="Outside of the housing with its handle and viewfinder support">
  <img src="pictures/2025-HEMY2-ASM-STEP16-04.jpg" width="320" alt="Finished mount on a tripod">
</p>

| Ref | Part | Qty |
|---|---|---|
| | Top plate with its electronics, from step 15 | 1 |
| A03 | Lateral plate A | 1 |
| A06 | Bottom plate, with the openings for the connectors | 1 |
| S19 | Button head screw M4x6 | 7 (2 top, 3 lateral A, 2 bottom) |
| S16 | Button head screw M3x5 | 4 (1 per lateral plate, 2 for the bottom plate) |
| C21 | Viewfinder support (optional) | 1 |
| S08 | Button head screw M5x10, for C21 | 2 |
| S23 | Button head screw M5x8, for C21 | 2 |
| S21 | Thin nut M5, for C21, if needed | up to 4 |

1. If you use the saddle board, disconnect the supply and repeat the multimeter test of the [saddle harness](wiring.md#saddle-harness). Then plug in its USB adapter and fix it on its 11 mm spacer with the M3x6 screw kept in step 15.1. Plug its 2-pin power plug into **IN1** of the main board, its + side on the + mark. This plug has no key: never put it in U13 or H2, where 12 V would go into the Teensy or the Wi-Fi module. From this moment the USB socket of the main board no longer works. The adapter passes only about 0.1 mm from the DEC motor (calculated with the 166 mm belt): before you close, stick polyimide tape on the motor, facing the adapter. If the adapter touches the motor when you fit the top plate (point 4), do not force it. Unplug the adapter and file its edge next to the screw hole by 0.2 mm at most: the copper starts about 0.25 mm from this edge. On an existing mount with this adapter, look at this place too.
2. If you use the viewfinder support (C21), fix it to lateral plate A before you close the housing. Put the M5x10 screws in the upper and lower holes, and the shorter M5x8 screws in the side holes: the RA motor is just behind. The holes of A03 are plain, so you may need thin M5 nuts inside. This point is to be confirmed: the photos do not show it clearly.
3. Tidy the cables. Keep them away from the belts, the pulleys and the hollow shafts. Do not lay a cable between a motor and a plate: in the CAD the gap there is only 1 to 2 mm.
4. Place the top plate on frame B and fix it with two M4x6 screws, tightened to **0.7 N·m, not more**: they have only 3 mm of thread in the cubes.
5. Fix lateral plate B to the top plate with one M3x5 screw, in the small hole left free in step 14. Tighten it to **0.5 N·m**. An M3x6 screw touches the screw of the top plate, inside the small cube, before its head is tight.

   Now work through the opening of lateral plate A:
   - Pull the fold of the motor cables a little towards you. Close a 2.5 x 100 mm tie around it, without crushing the wires, and cut off its end. Do not include the USB cable, the IN1 cable or the Wi-Fi cable.
   - Push the bundle back flat on the RA motor, under the Teensy and the brake driver. Leave at least 14 mm between the bundle and the edge of the RA motor on the DEC motor side. Do not put it under the heat sinks of the drivers or under the Wi-Fi module.
   - The bundle must be 15 mm wide and 7 mm high at most, with the head of the tie at the side: there are only about 12 mm above the motor. If it is larger, shorten the wires, do not force the plate.
   - **To open the mount later:** first take off lateral plate A, then cut this tie, and only then open the top plate. This tie locks the spare length: if you forget it, the cables pull on the board.
   - [Check the cables](#check-the-cables) before you go on.
6. Fit lateral plate A with three M4x6 screws (**1.0 N·m**) and one M3x5 screw (**0.5 N·m**). If an M4x6 screw that enters a cube of frame A goes tight before its head touches, here or in point 7, see step 2, point 1. On an existing mount with M3x6 screws in the lateral plates, check that their heads sit flat. If not, shorten them by 1 mm or use M3x5 screws.
7. Fit the bottom plate last. Guide the switch, the DC jack, the remote socket and the USB-C socket into their openings. Fix it with two M4x6 screws at the frame A side (**1.0 N·m**) and two M3x5 screws at the top plate side (**0.5 N·m**).
8. Turn both axes slowly by hand, or with the direction buttons. Nothing must rub.
9. Unplug the supply and check the [28 screws of the frame](#the-28-screws-of-the-frame) once. The six screws under frame A are still free, because the flange is not fitted. To see the six of frame B, turn DEC by 45° by hand, **with the knobs towards the handle**, then bring it back the other way. Count the heads: 28, all sitting flat.

#### Check the cables

Do this check before you fit lateral plate A, after the first night, then once a year. A cable caught in a belt can break, or push the belt off its pulleys. The RA belt also carries the brake.

1. Unplug the supply at the battery or power supply end, then the USB cables. No telescope, no counterweight.
2. With the lamp, look at every tie, every piece of tape and every adhesive base.
3. With the wooden stick, push each cable lightly towards the nearest belt or pulley. None may reach it.
4. Turn each large pulley by hand, one turn one way, then one turn the other way. Nothing may rub, and no cable may move with it. One turn is only 3.6° of the axis. RA resists, because its brake is closed: this is normal.
5. Pick up all the pieces of cut or broken ties, and count them: as many cut-off ends as closed ties. A piece left inside can jam a belt.

After the first night, then once a year, take off only the bottom plate and look with the lamp and a small mirror. Replace a broken or yellowed tie before you use the mount. With a kit, follow the check of the [kits page](../upgrades/README.md#check-the-cables-before-you-close) instead: the kits have other ties to look at.

### Step 17: Fit the output flange and the Vixen plate

<p>
  <img src="pictures/2025-HEMY2-ASM-STEP17-01.jpg" width="320" alt="Inside of the output flange with its optional DC board">
  <img src="pictures/2025-HEMY2-ASM-STEP17-02.jpg" width="320" alt="Output flange fixed under the mount with twelve screws">
</p>

| Ref | Part | Qty |
|---|---|---|
| A11 | Output flange | 1 |
| S06 | Socket head screw M3x30 | 12 |
| C18 | Vixen plate, 80 mm | 1 |
| S25 | Button head screw M5x12, class 8.8 | 4 |
| PCB08 | Base flange DC board (optional) | 1 |
| S17 | Button head screw M3x6, for this board | 1 |

1. If you fit the DC board, connect its cable first ([wiring guide](wiring.md)). Then fix the board in the flange with **one M3x6 screw**. A longer screw would come out underneath and stop the Vixen plate from sitting flat.
2. Measure how far the hollow shaft stands out of the face of the output ring: 8.5 mm expected. Above 8.8 mm, do not fit the flange: the shaft would turn too close to the bottom of its recess. Then place the flange on the RA output. Turn it until all 12 holes face a free threaded hole of the reducer. Only four positions work, a quarter of a turn apart: in the others, some holes face the recessed screws of the reducer. Never remove those screws. Do not trap the cable: in the CAD, the hollow shaft ends only 0.5 mm from the bottom of the flange recess.
3. If you fit the DC board, choose the one of the four positions where the jack opens **towards the bottom plate**, opposite the saddle when RA is in its home position. In two of the other positions, the saddle passes over the plug. Use a right-angle plug, and tie the supply cable within 55 mm of the RA axis. On an existing mount with this board, check where the jack opens.
4. Start all 12 M3x30 screws by hand. Then add threadlocker, tighten and mark them as in step 12 (1.8 N·m, calculated, class 12.9 screws).
5. Check that all 12 screws are tight. The Vixen plate hides most of them.
6. Put an M5x12 screw in the Vixen plate and measure: about 7 mm of thread must come out on the other side. If clearly less comes out, use a longer screw. Never let more than 9 mm come out: the holes go right through the flange (10 mm), and the hollow shaft turns just behind.
7. Fix the Vixen plate with the four **M5x12** screws, class 8.8, with threadlocker. Tighten them evenly to **4 N·m** (calculated for a flange in 6061-T6). These four screws carry the whole mount. On an existing mount, replace the M5x10 screws: they grip only 5 mm of aluminium.
8. Pull on the mount by hand while you hold the plate. There must be no play.

The mechanical assembly is now finished. Congratulations!

---

## Before the first night

### Step 18: Test the brake without a telescope

When the power is off, the RA brake is what holds the tube in RA. Its holding torque has never been measured, so test your own mount.

**Until the test has passed, stay under these telescope weights.** They are calculated for 20 N·m, with the centre of gravity of the tube 20 cm from the saddle:

| Your latitude | Maximum telescope weight |
|---|---|
| 48° | 10.7 kg |
| 43° | 9.8 kg |

The 15 kg payload is a design target. The calculation finds it marginal with a 12 V supply.

**How to test**

1. Fix the mount firmly to a bench, or to a tripod that someone holds: the pull can tip it over. No telescope, power **off**.
2. Clamp a stiff bar in the saddle and tighten both knobs.
3. Turn DEC until the bar is at a right angle to the RA axis.
4. Attach a luggage scale to the bar, 0.30 m from the middle of the saddle.
5. Stand clear of the path of the bar. Pull slowly, at a right angle to the face of the saddle, so that you try to turn RA.
6. Increase the pull to 87 N, which reads about 8.9 kg on the scale. This is 26 N·m.
7. RA must not slip. Repeat in the other direction.

**What the result means**

| Result | What to do |
|---|---|
| RA holds at 87 N in both directions | The brake reaches the best value of the calculation. This still leaves no margin for 15 kg, which needs 26 to 30 N·m depending on the tube and the latitude. |
| RA slips between 67 N and 87 N | Keep to the weights in the table above. |
| RA slips below 67 N | Do not mount a telescope. Open the housing and check the brake hub, its set screw, the pulley set screws and the belt. |

To get the holding torque in N·m, multiply the force in newtons by 0.30. Please share your result in the [Discussions](https://github.com/polvinc/HEMY/discussions): it will help every builder. Repeat the test each time the brake has been opened, and after any work on the RA belt: this belt carries the brake.

### Final checklist

**Mechanics**

- [ ] Nine screws in the saddle and twelve in the output flange, tightened and marked with paint
- [ ] Both lateral plates fitted, the [28 screws of the frame](#the-28-screws-of-the-frame) checked with the torque screwdriver
- [ ] All pulleys lined up, set screws tight with threadlocker
- [ ] Both belts tensioned and centred
- [ ] Clamps and knobs move freely, and the knobs clear the frame over a full DEC turn
- [ ] Vixen plate held by four M5x12 screws, tight, no play
- [ ] Wi-Fi antenna along the handle

**Electrics**

- [ ] 12 V supply, polarity checked
- [ ] Cables tied away from the belts, the pulleys and the hollow shafts, and [checked](#check-the-cables) with the wooden stick
- [ ] GPS and Wi-Fi antennas connected
- [ ] Firmware of this repository flashed, slew speed checked
- [ ] Only one USB socket in use

**Tests without a telescope**

- [ ] Both axes move smoothly in the right direction
- [ ] The brake releases before RA moves and closes when the power is cut
- [ ] Brake test done, result written down

**Telescope**

- [ ] Weight within the limit of step 18
- [ ] A stop screw at each end of the telescope's own dovetail bar, so that it cannot slide out if both knobs loosen
- [ ] With the telescope, the camera and the cables, tube held by hand: move slowly to each RA limit and turn DEC through its whole range. Keep 30 mm between the camera and the tripod. If not, reduce the meridian limit from 60 to 30 minutes (`:SXE9,30#` and `:SXEA,30#`, see the [firmware guide](firmware/README.md))
- [ ] Everything that does not turn with RA stays within 55 mm of the RA axis above the Vixen plate. With a 330 mm bar: also within 75 mm, down to 70 mm below the plate. Turn the knobs of the wedge (the tilted base that carries the mount) out of the way

### Before every session: balance the tube in DEC

DEC has **no brake**, and both motors stay off after power-up until you start tracking or launch a goto. Until then, only friction holds the tube.

1. Leave the power off.
2. Hold the tube and let DEC turn gently by hand.
3. If the tube swings to one side, bring it back upright and **hold it firmly**.
4. Loosen the knobs, slide the tube a little, then tighten **both** knobs.
5. Try again until the tube stays put in any direction.
6. Put the mount in its home position: tube above the mount, pointing at the celestial pole.
7. Hold the tube and switch the mount on. Wait until the date and time are known.
8. Reset the home position in the application (command `:hF#`). The mount remembers its last position, which is wrong once you have turned an axis by hand.
9. Start tracking. Let go of the tube only when tracking runs.

> [!WARNING]
> Never loosen the knobs without holding the tube.

### Next steps

- **After the first night, then once a year:** check the [28 screws of the frame](#the-28-screws-of-the-frame) and [the cables](#check-the-cables) again.
- **Firmware:** installation, settings and commands are in the [firmware guide](firmware/README.md).
- **Upgrade kits:** several kits bolt onto a v2.0 mount, for example a new base flange (the [Power kit](../upgrades/power/README.md)), a new saddle (the [Saddle kit](../upgrades/saddle/README.md)) and quieter slews (the [Quiet kit](../upgrades/quiet/README.md)). They are designed and calculated, but not yet built or tested. See the [kits page](../upgrades/README.md): it says which kits need another one.
- **Engineering notes:** the calculations quoted here are in [engineering/README.md](../engineering/notes.fr.md) and [engineering/PROPOSITIONS.md](../engineering/improvements.fr.md) (in French).
- **Help and feedback:** share your build, your questions and your corrections in the [Discussions](https://github.com/polvinc/HEMY/discussions).
