# Power kit – base flange and fuses

*[En français](README.fr.md) · [All kits](../README.md)*

This kit replaces the output flange (A11), the part that joins the RA axis to the Vixen plate. It also adds a 15 A fuse right behind the power inlet, and a small fuse board inside the mount.

<img src="pictures/base-flange.png" width="760" alt="Four views of the new base flange, in red: XT60 inlet with its cable, arm that holds this cable, white inlet fuse box with its blue cap, Vixen plate underneath, and fixed tube in the centre with a notch at its end">

<img src="pictures/fuse-board.png" width="640" alt="3D view of the mount without its bottom plate and its RA motor: the green fuse board sits in a white printed cradle, with the two fuses at the bottom. Coloured wires leave it, are tied to the wire guard, and end on two yellow connector pairs, INPUT and SADDLE, side by side above the large pulley">

> [!IMPORTANT]
> **Designed and calculated, never built or tested.** The flange carries the whole mount and your telescope. The inlet fuse and the fuse board carry up to 10.5 A. Before you use this kit, have the design and your work checked by a qualified person.

> [!WARNING]
> **These kits do not raise the payload of the mount.** Carry **10.7 kg at most at 48° of latitude, 9.8 kg at 43°**, until your own mount has passed the [brake test](../../mount/assembly.md#step-18-test-the-brake-without-a-telescope). A 15 kg telescope needs more torque than the best value calculated for the RA brake: it could swing down when the power is cut.

## What changes

| | v2.0 flange | Power kit |
|---|---|---|
| Power inlet | 5.5 × 2.1 mm jack, 5 A, on a small board | **XT60**, screwed to the metal, wires soldered directly to it |
| Cable when RA turns | the inlet is on the fixed part, but its wiring was never documented | inlet on the fixed part, with an arm for a zip tie: the tie takes the pull, not the connector |
| Wires in the RA axis | loose in a shaft that turns 100 times faster | in a fixed tube |
| Protection | none before the main board | reversed polarity, voltage peaks, **one fuse right behind the inlet, one for the saddle and one for the mount** |
| Connectors inside the mount | one 2-pin plug | `INPUT` has three contacts and `SADDLE` has two: they are meant not to fit together |
| Current | 3 A for the mount and about 2.4 A for the saddle | 3 A for the mount and **7.5 A for the saddle** (with the Saddle kit) |
| Drilling in the mount | – | none: the cradle of the fuse board clips onto two brass spacers |
| Height | 19 mm | 22 mm: the mount is 3 mm higher |

### Calculated margins

A margin of 2 means that, by calculation, the part holds twice the load. The project aims for 2, and for 4 on the flange.

| Part | Load | Margin |
|---|---|---|
| Flange | telescope of 15 kg | 7.8, and it moves by 0.013 mm |
| Cable arm | pull of 150 N | 5.4 |
| Cable tube, in SLS PA12 | 20 N sideways at its end, three directions | 2.40 / 2.29 / 2.31 |
| Inlet fuse box | fuse pulled with 50 N, box at 70 °C | 2.1 |
| Inlet fuse box | fuse pushed in, box at 70 °C | 3.5 |
| Inlet fuse box | mount lifted by the box with 100 N | 3.0 |
| Inlet fuse box | box pulled outwards with 100 N | 2.04 |
| Cap of the inlet fuse box | knock of 100 N | 2.0, rough estimate |
| Cradle of 12 mm | its nuts tightened, at 70 °C / wire pulled / fuse pulled | 2.2 / 4.6 / 2.75 |
| Cradle of 11 mm | the same three loads | 2.1 / 4.45 / 2.36 |
| Wire guard | wire pulled | 2.6, rough estimate |

- The load of the flange is not the payload of the mount: see the limit above.
- **A bad print changes everything.** If the layers hold badly, the calculation breaks the tube at 17 N. It breaks the fuse box at about 32 N when you pull the fuse, at 61 N when it is pulled outwards, and at 67 N for a knock on its cap. This is why SLS PA12 is the first choice for these parts. The box is not a handle: **never lift the mount by it.**
- **The 20 N of the tube is a figure for strength, not a load to use.** With 20 N, its end moves by about 1.2 mm. It has only 1.5 mm of air around it, in a shaft that turns 100 times faster than the axis. **Never pull a wire or a cable, above all with the motors running, and never sideways at the tube.**

In the 3D model, with knobs of 32 mm, the new saddle passes 4.6 mm from the nearest part of the kit, and 5.0 mm from the fuse box with its cap shut. The v2.0 saddle, with its knobs open by 8 mm, passes only 2.6 mm away. Larger knobs could touch: stay under 28 mm, as the v2 assembly guide asks.

## Before you order: measure

Follow the [rules for every kit](../README.md#rules-for-every-kit): telescope off, supply unplugged. Do not order the metal and print nothing before you have these measures.

### Behind the DEC motor: choose the cradle

1. Remove the bottom plate.
2. Lay a steel ruler across the opening, on the edges of the two lateral plates. With the depth rod of a caliper, measure from the top of the ruler to the highest point of the back of the DEC motor, screw heads included. Measure in three places and keep the smallest value.
3. **Subtract from this value the thickness of the ruler, then the thickness of the bottom plate** (2.0 mm in the 3D model: measure yours), because this plate rests lower than the edges. Example: 14.9 mm read, less 0.9 mm of ruler, less 2.0 mm of plate, gives 12.0 mm. The result is the depth, that is, the room between the motor and the inside of the plate.
4. Choose the cradle:

   | Depth found in step 3 | What to print |
   |---|---|
   | **11.6 mm or more** | The cradle engraved **12**. 12 mm is the depth of the 3D model |
   | **from 10.9 to 11.6 mm** | The cradle engraved **11**. It needs a second insulating sheet, shorter solder tails and no foam: each step below says it |
   | **less than 10.9 mm** | Neither. **Do not fit the fuse board there**, and [write to us](https://github.com/polvinc/HEMY/issues) |

5. Check that no motor wire passes in that space. If the two yellow wires of the brake or the 12 V lead of the new saddle pass there, you will move them when you fit the cradle.
6. Measure the brass spacers of the brake: **5 mm** across flats. If they are different, do not print the cradle: write to us.
7. Look at what is plugged into IN1, and take a photo. Note whether IN1 is a socket, as in the photos of the v2.0 guide, or has pins: the plug to buy depends on it.

### RA reducer: old flange off

1. If a cable comes out of the RA axis, unplug it from IN1 first, as in step 4 of the [fitting on the mount](#fit-it-on-the-mount).
2. Remove the Vixen plate, then the 12 M3x30 screws and the old flange.
3. Look at the output ring. Count **16 free threads and 4 recessed screws**, 90° apart. Never touch these four. If you count anything else, do not order: write to us.
4. Measure the round boss in the centre of the ring: **45.0 mm** expected. The bore of the new flange is 45.1 mm +0.05/0. If your boss is larger, do not order: write to us.
5. Measure the hollow shaft: **19 mm** inside. If it is smaller, do not order: it turns round the tube with only 1.5 mm of air.
6. Measure how far the hollow shaft stands out of the ring: **8.5 mm** expected. Above 8.7 mm, do not order: the shaft turns only 1 mm above the plate of the cable tube.
7. Look at the head of each M3x30 screw. You can use it again only if it is marked **12.9**.

### Connectors: buy them first, and measure them

1. **XT60E1-M.** Turn an M2.5 screw by hand into each ear: it must grip in a **metal nut**. The XT60E-M, without the 1, looks the same, but has no nuts and does not fit.
2. Measure it: 20.0 to 20.5 mm between the two screws, ears about 4 mm thick, front collar 15.8 mm wide and 8.4 mm high at most.
3. Try the connectors while they are loose. The female MR30 must not go into the male XT30, and the female XT30 must not go into the male MR30. Try each pair both ways round. If one goes in, do not use these connectors.

## Order the parts

### Machined and printed parts

| Part | Quantity | Material | File |
|---|---|---|---|
| Base flange | 1 | 6061-T6, anodised, threads and centre bore masked | [STEP](step/HEMY%20Power%20-%20Base%20flange.step) and [plan](drawings/HEMY%20Power%20-%20Base%20flange.pdf) |
| Cable tube | **2**: one to fit, one spare | **SLS PA12**, or turned in POM. Never printed with filament | [STEP](step/HEMY%20Power%20-%20Cable%20tube.step) |
| Connector cover | 1 | PA12 or ASA | [STEP](step/HEMY%20Power%20-%20Connector%20cover.step) |
| Inlet fuse box | 1 | **SLS PA12**, or else ASA | [STEP](step/HEMY%20Power%20-%20Inlet%20fuse%20box.step) |
| Roof of the inlet fuse box | 1 | same as the box | [STEP](step/HEMY%20Power%20-%20Inlet%20fuse%20box%20roof.step) |
| Cap of the inlet fuse box | **2**: one to fit, one spare | same as the box, in blue if you can: it is the colour of a 15 A fuse | [STEP](step/HEMY%20Power%20-%20Inlet%20fuse%20box%20cap.step) |
| Fuse board cradle, engraved **12** | 1, for a depth of 11.6 mm or more | ASA | [STEP](step/HEMY%20Power%20-%20Fuse%20board%20cradle.step) |
| Fuse board cradle, engraved **11** | 1 **instead of the other**, for a depth of 10.9 to 11.6 mm | ASA | [STEP](step/HEMY%20Power%20-%20Fuse%20board%20cradle%2011%20mm.step) |
| Wire guard | 1 | ASA | [STEP](step/HEMY%20Power%20-%20Wire%20guard.step) |
| Upper spacer, 10 mm | 1 | PETG or ASA. A tool: it does not stay in the mount | [STEP](step/HEMY%20Power%20-%20Upper%20spacer%2010%20mm.step) |
| Lower spacer, 10 mm | 1 | PETG or ASA. A tool: it does not stay in the mount | [STEP](step/HEMY%20Power%20-%20Lower%20spacer%2010%20mm.step) |
| Insulating sheet, 45 × 40.5 mm | 1, or **2** with the cradle of 11 mm: the second one is cut to 45 × 39.5 mm | polycarbonate or polyester, 0.25 mm | [STEP](step/HEMY%20Power%20-%20Insulating%20sheet.step) |

No PETG for the parts near the inlet fuse or the fuse board. It softens at about 75 °C, and at full current the fuse board may run about 45 °C hotter than the air around it (rough estimate).

The [complete kit](step/HEMY%20Power%20-%20Base%20flange%20kit.step) is also there, with every part in place, except the two spacers. It shows the wires and the ties too.

> [!IMPORTANT]
> **For the flange, send the STEP file and the two-page plan together:** [plan in English](drawings/HEMY%20Power%20-%20Base%20flange.pdf), [plan in French](drawings/HEMY%20Power%20-%20Base%20flange.fr.pdf). The STEP file does not say which holes are threaded. The plan gives the threads, the depths and the tolerances. The workshop must find **6 holes** at the bottom of the round recess and a volume of **46 693 mm³**: this shows that it has the right file.

### How to print them

SLS needs no supports and no print direction. The usual tolerance of SLS is about ±0.3 mm: this is why you order two tubes. In ASA, print the parts solid, in the direction of this table: the margins are calculated for it.

| Part, in ASA | Direction | Supports |
|---|---|---|
| Inlet fuse box | the right way up, its underside on the bed | under the front face, and under the spout (the small channel for the wires) |
| Roof of the box | upside down | under its tongue |
| Cap of the box | its three edges on the bed, the large engraved face on top | under the hub of the hinge, and under the lip |
| Fuse board cradle | standing on its top edge, forks up, with a brim of 5 mm | everywhere, also under the two small lips that hold the board. **Cradle of 11 mm: none inside the pockets behind the board.** Block them in the slicer |
| Connector cover | upside down, its flat top on the bed | none |
| Wire guard | standing on its long edge | none |
| Two spacers, PETG or ASA, 3 walls, 40 % | upper one on its side, lower one flat | none |

### Fuse boards

There are two: the fuse board, inside the mount, and a very small one for the inlet fuse. The files, the parts lists and the pin tables are in [kits/power/boards](boards/README.md). Order the parts of the boards from those lists: only the fuses and the parts of the small board are repeated below.

The fuse board carries:

- a Pololu 5388 module: it blocks a reversed supply, and stops the inlet pins from becoming live if someone feeds the mount another way;
- a surge clamp (SMBJ18A);
- **F1**, saddle, and **F2**, mount: MINI blade fuses that you can buy at any car shop.

The small board carries **F3**, a 15 A MINI fuse that you reach from outside, under the blue cap. F3 protects the wires that come after the inlet. It does not replace **F0**, the fuse of the supply cable.

**Option, prototype:** the [IN1 plug board](in1-plug.md) gives the lead to the main board a plug that cannot go in the wrong way. It carries the two capacitors. It changes steps 32 and 34 of the bench, and steps 42 and 43 on the mount.

Every wire, with its pins, is on the [wiring diagram](../wiring/README.md). There is also a [PDF to print](../wiring/wiring-diagram.pdf).

### Other parts

Button heads: ISO 7380-1, **without flange**. M3 countersunk heads: ISO 10642.

| Part | Quantity | Use |
|---|---|---|
| Amass XT60E1-M, panel connector, **male pins, with a metal nut in each ear** | 1 | Inlet. Not the XT60E-M |
| Amass XT60H-F, cable connector, **female contacts** | 1 | Supply cable |
| Amass XT30U, male + female, 2 contacts | **1 pair, no more** | `SADDLE` leads inside the mount. A spare XT30 could end up on `INPUT` |
| Amass MR30-FB (female) + MR30-M (male), 3 contacts | 1 pair, and 1 spare | `INPUT` leads inside the mount |
| Plug for IN1: a 1 × 2 male pin header, 2.54 mm pitch, if IN1 is a socket. If IN1 has pins: a 2-way female plug, 3 A or more | 1 | Lead to the main board. The plug of the v2.0 saddle is still in use when you prepare the board |
| MINI fuses 3 A and 5 A | 2 of each | F1 with a v2.0 saddle, and F2. One in use, one spare |
| MINI fuses 15 A, blue, from a known brand | 4 | F0 and F3, plus two spares |
| MINI fuses 10 A | 2 | F1, **only with the new saddle**. Do not buy them otherwise |
| Fuse holder Keystone 3568-15, blue (or 3568, black) | 1 | F3 |
| Small inlet fuse board, 16 × 13.5 × 1.6 mm, 2 oz (70 µm) copper | 1 | F3 |
| Socket head screw M3x30, **class 12.9** | 12 | Flange. Use yours again only if each head is marked 12.9 |
| Button head screw M5x12, **steel class 8.8 or higher** | 4 | Vixen plate. They replace M5x10 screws |
| In-line MINI fuse holder, 14 AWG | 1 | F0, on the supply cable |
| Plug or terminals that fit your battery | 1 set | Other end of the supply cable |
| Silicone wire 14 AWG, red and black | 1.5 m of each | Supply cable |
| Silicone wire 16 AWG, red and black, insulation rated 200 °C | 1 m of each | Inside the mount |
| Silicone wire 18 AWG, red and black, insulation rated 200 °C | 0.3 m of each | To the main board |
| 100 µF 35 V electrolytic capacitor, 8 mm in diameter and 12 mm long at most, and 10 µF 50 V ceramic capacitor | 1 of each | Soldered on the lead to the main board, next to the IN1 plug |
| Countersunk screw M3x6 | 8 | 6 for the cable tube, 2 for the cover |
| Button head screw M3x20 | 1 | Inlet fuse box, at the back. A socket head also fits. **Never longer** |
| Countersunk screw M3x8 | 1 | Inlet fuse box, at the front. **Never longer**: it would touch the bottom of its hole before it clamps the box |
| Socket head screw M2x12 | 1 | Hinge of the blue cap |
| Countersunk screw M2.5x8, **ISO 14581, Torx T8** | 2 | XT60. Head of **4.7 mm at most: measure it**, or it touches the cable plug |
| Button head screw M3x4 | 2 | Fuse board on its cradle |
| Thin **square** nut M3, DIN 562, 5.5 × 5.5 × 1.8 mm | 2, and 1 spare | Fuse board on its cradle. No hexagon nut here: when hot, it would crush the plastic |
| Washer M3, 0.5 mm thick, **7 mm in diameter at most** (ISO 7089) | 2, **only with the cradle of 11 mm** | Under the heads of these two M3x4 screws. Never a large washer: it would touch the 12 V tracks |
| Button head screw M3x8 and thin nut M3 | 2 of each | Wire guard on the cradle |
| Adhesive foam, 1 mm | 2 dots of 10 mm, **only with the cradle of 12 mm** | Between the cradle and the DEC motor |
| Zip tie 2.5 × 100 mm | 5, and 3 spare | Ties A and D, the brake wires, and the motor cables (2) |
| Zip tie 2.5 × 150 mm | 2, and 2 spare | Ties B and C. A tie of 4 mm does not go through the slots of the guard |
| Zip tie 3.6 × 300 mm | 2, and 2 spare, **only if the new saddle is already fitted** | USB cable, round the RA motor |
| Adhesive tie base, 12 × 12 mm and 5 mm high at most | 1 **if the cable of the Wi-Fi antenna is loose**, with one more 2.5 × 100 mm zip tie. 1 **without the spacer of the USB adapter** | Wi-Fi cable: rule 10 of the [rules for every kit](../README.md#rules-for-every-kit). Motor cables: step 40 of the fitting on the mount |
| Zip tie, 4 mm wide at most | 1 | Supply cable, on the arm of the flange |
| Braided sleeve, expandable, PET, 6 mm | 0.1 m, or **0.2 m** if you keep the v2.0 saddle: the DEC shaft is about 60 mm long, pulley included | Round the two flange wires, at the end of the tube. With the v2.0 saddle, also round its 12 V wires |
| Soft sleeve, 3 to 3.5 mm inside | 15 mm | Yellow brake wires, where they leave the brake |
| Tape 3 mm wide, white and yellow | a few cm of each | Marks on the wires: white for the flange pair, yellow for the saddle pair |
| Polyimide tape | a few cm | `INPUT` joint, end of the braided sleeve, sleeve of the brake wires |
| Double-sided tape, 0.1 mm thick at most | a few cm | Insulating sheet |
| Bright cord | 0.3 m | It ties the two spacers together |
| Insulated clip for a 5 mm cable, M3 hole, and button head screw M3x6 | 1 of each | Lead to IN1, under the head of the Teensy screw. The M3x6 replaces the M3x5 of the Teensy |
| Cap for a 5.5 mm jack | 1 | DC jack of the main board, which must no longer be used |
| Heat-shrink tubing, medium threadlocker | – | |

Use copper wire, not copper-clad aluminium. You keep the Vixen plate.

Tools: those of [all the kits](../README.md#rules-for-every-kit), and:

- a caliper with a depth rod, a steel ruler, and a strip of card **0.5 mm** thick and about 10 mm wide;
- a strip of plastic or card **1 mm** thick, a strip of paper and adhesive tape;
- drills of 1.8, 2.0 and 2.2 mm, used by hand as gauges;
- a torque driver or wrench that covers 4 N·m, for the Vixen plate;
- a Torx T8 key, a 5.5 mm spanner, long-nose pliers and small cutters;
- a small flat screwdriver, its handle 20 mm thick at most, for terminal P3 of the brake;
- a wire stripper, a small round file and a fine flat file;
- a small puller for MINI fuses or flat pliers, 10 mm wide at most;
- 0.5 m of string, a small lamp, a small mirror and a thin wooden stick;
- a thermometer that can measure a small part (infrared or with a probe);
- for the one-hour test, a 12 V supply that gives at least 11 A (6 A with the v2.0 saddle), and a 12 V load, adjustable electronic load or lamps: about 30 W with a 5.5 × 2.1 mm plug for the v2.0 saddle, about 90 W with a male XT60 plug for the new saddle.

## Prepare the parts on the bench

### Check the parts you receive

**Flange,** while it is still bare:

- Look at the bottom of the round recess: there must be **6 threaded holes**. If there are fewer, the flange does not match the plan and the tube cannot be fitted: send it back to the workshop.
- Turn a clean M5x12 screw by hand, without force, into each of the four M5 holes in line, under the flange. Then measure what stays outside, between its head and the metal: **4.5 mm at most**. The screw is then in by at least 7.5 mm.
- Do the same with the M3x20 screw in the two holes made for the fuse box: **15 mm at most** stays outside. The screw is then in by at least 5 mm.

If more stays outside, the thread is too short: have it corrected before you go on.

**The two cable tubes:**

- Remove all the powder and all the burrs, above all in the notch and on the edges at both ends: the wires twist there.
- Measure the outside diameter at the end with the notch: 15.8 to 16.1 mm. If it is larger, sand it.
- Try the notch with the smooth shank of a drill: the **1.8 mm** drill goes in, the **2.0 mm** drill does not. Then measure its depth: 3.3 to 3.5 mm. File a notch that is too narrow or not deep enough. If it is too wide or too deep, use the other tube. Only the [Homing kit](../homing/README.md) uses this notch, but a wire can catch in a notch that is too wide.

**The printed parts:**

- Try to bend and to open each part by hand. Refuse a part that cracks or splits between its layers.
- Remove the supports. Look above all under the two small lips of the cradle.
- **Cradle of 11 mm:** clean the pockets behind the board without scraping their floor. Then hold the cradle in front of a strong lamp. If a point of light shows through the floor of a pocket, print it again.
- Read the number engraved on the cradle, below the place of the fuses. It must be the one you chose: **12** or **11**.
- Remove the burrs from the 8 slots of the wire guard, then pass a 2.5 mm zip tie through each.

### Flange and inlet fuse

<img src="pictures/inlet-fuse.png" width="640" alt="3D view of the bare flange, in red, with its tube and its open inlet fuse box: the blue cap is turned until it almost touches the flange, and shows the blue fuse F3 in its white box. The tube has a small notch at its end, on the side of the box">

1. Lay the fuse holder on the bare small board and slide both into the fuse box. They must go down by themselves. If not, file the two ledges behind the board, never the front wall. Take them out.
2. Cut two red 16 AWG wires for the small board: **42 mm** for its `IN` pad, **0.26 m** for its `OUT` pad. Strip 4 mm at each end. **The `IN` wire is the only + wire behind the inlet that F3 does not protect: do not make it longer.** It leaves 34 mm between its two bare ends, with only about 1 mm to spare: try the path first with a scrap of the same wire. If it pulls, cut 44 mm, never more.
3. Solder these two wires to the small board, with the advice of [its notes](boards/inlet-fuse/netlist.md#how-to-solder-it). They go in from the back of the board and are soldered on the parts side. Only then solder the fuse holder. At the back, nothing may stick out by more than 1.5 mm.
4. Put the fuse box against the flat side of the flange, from above. Its spout, the small plastic channel for the wires, goes into the slot in the side of the flange.
5. Fit the front screw of the box, countersunk M3x8, without threadlocker: it attacks ASA. Hold the key between two fingers and stop as soon as the screw resists (0.3 N·m at most).
6. Check this screw:
    - its head must reach the bottom of its countersink, the cone-shaped hollow made for it. It may then stick out by half a millimetre: this is normal. If it sticks out more, it would rub on fuse F3: deepen the countersink a little by hand;
    - the wall of the box is very close to its head: if the head rubs, file the plastic a little;
    - the box must no longer move. If it moves while the screw is tight, the head rubs on the wall, or the screw is too long.
7. On the table, slide a piece of heat-shrink tubing onto each wire. Solder the `IN` wire of the small board to the + of the XT60, in line with the pin. Solder a black 16 AWG wire, **0.24 m** long, along the side of the − pin, not in line with it: only about 5 mm is free behind. **The square end is +, the chamfered end is −.** If your connector has marks, they must agree. Insulate each pin with the heat-shrink tubing.
8. Turn the square end of the XT60 (+) **towards the centre of the flange**, and the chamfered end outwards. The housing also takes it the other way round, but the `IN` wire is then too short.
9. Lower the XT60 into its housing and the small board into the box, both together. The fuse holder faces the opening that the blue cap will close. **The `IN` contact goes next to the flange, the `OUT` contact at the outer end of the box.** The `IN` wire runs low, the `OUT` wire runs high, and both go through the plastic spout: neither may touch the metal of the slot.
10. File one M2.5x8 screw down to **7.5 mm**. It is for the **outer** hole of the XT60, the one farthest from the round recess: at 8 mm it can touch the wall behind it before it clamps.
11. Fit the two screws of the XT60 from the outside with the T8 key. Do not force them. Both heads must be flush.
12. Lay the `OUT` wire and the black wire in the groove, up to the centre.
13. Fit the roof of the box. Its pillar goes down between the `IN` wire and the `OUT` wire and clamps them.
14. Fit the rear screw, M3x20, through the hole in the side of the box. Tighten it in the same way as the front one, without threadlocker. The roof must no longer move. Pull the `OUT` wire gently: the board must not move. Do not pull the `IN` wire: it is too short, and you would pull on its joint.
15. Pass the two wires through the cable tube. Lay the plate of the tube **flat** at the bottom of the recess. The wires stay in their groove: none may be pinched under the plate. The six holes match in one position only, and the notch at the end of the tube is then on the side of the fuse box, opposite the word `BAS`.
16. Fit the six countersunk M3x6 screws, without threadlocker. Leave the same gap all round the plate, about 0.35 mm. Tighten crosswise to **0.3 N·m**, with the key held between two fingers. The heads may stick out by half a millimetre: they face the output ring, which is screwed to the flange. But the plate must lie flat: the shaft turns 1 mm above its centre.
17. Cut 40 mm of braided sleeve. Slide it over the two wires together, half into the tube: **20 mm inside the tube, 20 mm outside**. Hold its outer end on the wires with a turn of polyimide tape. The other end, inside the tube, stays free. The wires twist at this place when RA turns. This sleeve is **compulsory with the Homing kit**, and advised without it.
18. Pull both wires straight, gently. Put a strip of **white** tape, 3 mm wide, round both. Its middle must be **40 mm** from the end of the tube (39 to 41 mm).
19. Cut both wires **85 mm** from the end of the tube (84 to 86 mm). The stripped ends are included. Longer, they press on the bottom plate.
20. Strip both ends by about 4 mm: compare with the depth of the solder cups of the connector. Pass the wires through the black cap of the **female** MR30, and slide a piece of heat-shrink tubing onto each.
21. Look at the front face of the connector: a groove shows which contact stands alone. Mark this contact with a pen on the solder side, because the groove does not show there.
22. Solder the connector: **+ on the contact that stands alone, − on the contact at the other end, nothing on the middle one**. Keep the male half plugged in while you solder: it holds the contacts straight. **On `INPUT` and on `SADDLE`, the side that comes from the battery is always the female one: its contacts are set back in the plastic. Never swap the two halves:** the checks with the multimeter would not show it.
23. Insulate each joint with the tubing, then push the black cap on. If the cap does not go over the wires, leave it off: the tubing is enough. Mark the connector `INPUT`, on white tape.
24. Fit the cover with its two countersunk M3x6 screws, lightly tightened, without threadlocker. One of its tongues closes the opening above the inlet. The other one closes the slot of the flange and holds the roof of the fuse box.
25. Check with a multimeter, **without fuse F3**:
    - no beep between the + and the − of the XT60, nor between the two end contacts of the MR30;
    - no beep between the + of the XT60 and the + of `INPUT`. If there is one, the fuse is bypassed: do not go on;
    - no beep between the middle contact of the MR30 and anything else;
    - touch **bare metal**, inside a threaded M5 hole under the flange, because anodising is an insulator. Check first that two of these holes beep together. Then there must be no beep between this metal and each of the two contacts of the fuse holder, nor between this metal and the − of the XT60.
26. Fit F3, **15 A, blue, never more**. This time there is a beep between the + of the XT60 and the + of `INPUT`. There is one too between their two −, and still none between + and −.
27. Pass a 2.2 mm drill through the hole of the blue cap, by hand: the M2x12 screw must then fall through it. Fit the cap with this screw, not tight: the cap must turn. Close it until it clicks. The box and the cap are engraved "15 A MAX" and "UNPLUG FIRST".
28. Open and close the cap 20 times. If it no longer clicks, fit the spare one **now**: later, the flange must come off the mount to change it.

### Fuse board

29. Before you solder anything, try the bare board in the cradle. File the cradle where it is tight. **With the cradle of 11 mm,** measure the depth of each pocket behind the board: 1.7 mm at least.
30. If the new saddle is already fitted, first do step 5 of the [fitting on the mount](#fit-it-on-the-mount): its wires are in the way of the cradle. Then try the empty cradle in the mount, supply unplugged, bottom plate off: clip it onto the two brass spacers of the brake, forks towards the flange. File what is tight. If it rubs on the edge of the main board, file the corner of the cradle, never the board. Take the cradle out.
31. Assemble the board as explained in [its page](boards/README.md). Pay attention to the direction of the Pololu module.
32. Cut the leads and solder them to the board, red on + and black on −:

    | Pads | Lead | Wire | Cut to | Accepted | Ends on |
    |---|---|---|---|---|---|
    | `IN` + and − | from the flange | 16 AWG | **107 mm** | 104 to 110 mm | **male** MR30, + and − on the same contacts as the female one, marked `INPUT`, on white tape |
    | `SADDLE` + and − | to the saddle | 16 AWG | **92 mm** | 90 to 93 mm | **female** XT30, marked `SADDLE`, on yellow tape |
    | `IN1` + and − | to the main board | 18 AWG | **100 mm** | not checked in the wire calculation | the new 2-pin plug, for IN1. **With the IN1 plug board:** another lead, see [its page](in1-plug.md#on-the-bench) |

    Do not confuse `IN`, which comes from the battery, with `IN1`, which goes to the main board. On the board, the rounded pad is + and the square pad is −.

33. Solder the connectors. First slide a piece of heat-shrink tubing onto each wire and, for the MR30, its black cap onto both wires. Keep the other half plugged in while you solder. Then insulate each joint: no bare metal may show. **On the two `IN` leads, the tubing also covers the first 10 mm of wire behind the cap.**
34. (Not with the [IN1 plug board](in1-plug.md): it carries them.) Solder the two capacitors between + and −, as close as possible to the 2-pin plug. The striped leg of the electrolytic one goes to **−**. Reversed, it can burst. Insulate the legs. Mark the + side of the plug.
35. Look at the back of the board, and cut what is too long:
    - **cradle of 12 mm:** no solder tail longer than 2.1 mm;
    - **cradle of 11 mm:** no solder tail longer than **1.5 mm**. The pins of the fuse holders are longer than that: cut them too. No solder may go beyond the edge of its pad.
36. Put two **square** M3 nuts in the back of the cradle, then the bottom of the board under the two lips. **With the cradle of 11 mm, check now, without the screws:** the board must lie flat, and a strip of paper must not slide under it beside the two screw holes. If it does, find the tail or the solder that touches. Never pull the board down with the screws.
37. Fix the board with two M3x4 screws, **never longer**: they would stick out towards the DEC motor. **With the cradle of 11 mm, put a 0.5 mm washer under each head.** Hold the key between two fingers (about 0.1 N·m): tighter, the plastic crushes. Use no threadlocker here, it attacks ASA. Then lift the top edge of the board gently: it must not leave the cradle.
38. Prepare the back of the cradle, the side that faces the DEC motor:
    - **cradle of 12 mm:** stick the two foam dots on it, more than 6 mm below its top edge, and not on the two nuts. Leave them out if the depth is less than 11.8 mm;
    - **cradle of 11 mm:** no foam. Cut the **second insulating sheet** to 45 × 39.5 mm. Stick it on the back of the cradle with the thin double-sided tape, over the two nuts, its lower edge against the small step. It does not go on the motor. **Never fit this cradle without this sheet:** only 0.55 mm of plastic is left behind the 12 V pins, in front of the metal of the motor.
39. Screw the wire guard under the cradle with two M3x8 screws from the back, nuts on the plate side. Hold the nuts with pliers and tighten lightly, without threadlocker. The guard keeps the wires away from the RA brake. Its slots are numbered: **slot 1 is the nearest to the shafts, slot 4 the nearest to the bottom plate**.
40. Lay the four wires `IN` and `SADDLE` flat against the guard, on the side of the numbers. Each number has two openings, one above the other ([picture](pictures/cradle-spacers.png)): the tie goes in through one, passes behind the guard and comes out through the other. Close **tie A**, 2.5 × 100 mm, in **slot 2**, tight round these four wires. About 37 mm of wire must stay visible between the tie and the `INPUT` connector, and about 29 mm up to the `SADDLE` connector. Cut the end of the tie.
41. Thread the two ties of 2.5 × 150 mm without closing them, in large loops:
    - **tie B** in **slot 3**, its head **down**, on the side of the forks. The four wires `IN` and `SADDLE` already pass through its loop;
    - **tie C** in **slot 4**, its head **up**, on the side of the board. No wire passes through its loop.

    **Slot 1 stays empty.**

> [!CAUTION]
> **Try the soldered connectors once more, with no supply:** the female MR30 of `INPUT` must not go into the male XT30 meant for the saddle, and the female XT30 of `SADDLE` must not go into the male MR30. Try both ways round. If one goes in, do not use these connectors.
>
> **Never put an XT30 on `INPUT`:** someone could then join `INPUT` to `SADDLE`, and the saddle would lose its fuse F1 and the protection against a reversed supply. Mark both halves of each pair, and read the marks each time you plug them.

### Check the fuse board, without F1 and F2

Hold the board with the parts towards you and the fuse holders at the bottom. The power arrives on the **right-hand** contact of each fuse holder.

42. With a multimeter, no beep between + and −, at the ends of the three leads. At the `IN1` lead, a very short beep is normal: the capacitors charge.
43. Measure the resistance between `IN` + and the right-hand contact of F1. It must **not** be 0 Ω. If it is, the Pololu module is the wrong way round: do not power the board.
44. Bench supply, 13 V limited to 0.5 A, on `IN`: 13 V on the right-hand contact of each fuse holder, less than 5 mA.
45. Same supply **reversed**: no current, and no voltage on these contacts. If there is, the Pololu module is the wrong way round, or damaged.
46. Unplug the supply. With F3 in place, join the `INPUT` pair, and check from the XT60 to the fuse board: + to +, − to −. Then check the two outputs: left-hand contact of F1 to the + of the `SADDLE` XT30, left-hand contact of F2 to the + of the 2-pin plug. Then unplug the `INPUT` pair: the connector of the flange must go through the RA axis alone.

## Fit it on the mount

Follow the [rules for every kit](../README.md#rules-for-every-kit). Time: 3 hours or more for this part only (estimate). The work on the bench comes on top: do it on another day. You need a second person to open and close the top plate, and for the steps with the cradle.

**If you fit the Saddle kit on the same day,** follow the order given in the [Saddle kit guide](../saddle/README.md#fit-it-on-the-mount): do steps 1 to 14 below, then go there. It sends you back here for the cradle, then for the end.

### Fit the flange

1. Check that the mount is in its home position: saddle on top, its groove parallel to the RA axis. Telescope off, supply unplugged, mount lying down.
2. Remove the Vixen plate, then the bottom plate A06 (2 M4x6 and 2 M3x5).
3. Put each new M5x12 screw in its hole of the Vixen plate, and measure the thread that comes out on the other side: **7 mm expected, 7.5 mm at most**. If more comes out, do not use these screws with this plate: they would touch the bottom of the holes in the flange before they clamp it. If less than 6.5 mm comes out, do not go on either: the kit is drawn for 7 mm.
4. If a cable comes out of the RA axis, unplug it from IN1. The plug is just behind the power switch. Take it with long-nose pliers and pull **towards the flange**, not towards you. Its + is the contact farthest from the opening: mark it before the plug comes out. If it does not come, do not pull on the wires: open the top plate as in step 15. Then remove the 12 M3x30 screws and take the old flange off with its board. This board is no longer used: **its thin tracks must not stay in the circuit.** Keep both to go back to v2.0.
5. **If the new saddle is already fitted:**
    - cut the tie that holds the two 12 V wires to the brass spacer of the brake: the cradle clips there;
    - remove the lead with the 3 A in-line fuse between IN1 and the saddle: unplug it as in step 4. F1 replaces it. Do not keep this lead, or any spare XT30, near the mount: an XT30 must never go on `INPUT`.
6. Slide the spare cable tube into the RA shaft, from below. Hold its plate 2 mm away from the end of the shaft, and turn the large pulley by hand. The RA brake resists: this is normal. This trial finds one thing only: a pulley set screw that sticks out. More than 1.5 mm would cut into the tube: correct it first. Take the spare tube out. **While no flange is fitted,** also check the six M4x10 screws under main frame A, each with its 0.8 mm washer: **1.0 N·m**, as explained with the table [The 28 screws of the frame](../../mount/assembly.md#the-28-screws-of-the-frame). Once the new flange is on, the inlet fuse box hides one of them.
7. Drop a string through the RA axis. Tie it **to the wires, behind the MR30, never to the connector**. Lift the cable with the string while you raise the flange. Do not pull it sideways: the tube would bend.
8. Turn the flange until the side engraved `BAS` is on the same side as the bottom plate, opposite the saddle. With this direction, the wires are not twisted in the home position, and they then twist equally both ways.
9. Look through the 12 holes: each one must face a free thread. The flange fits **every 90° only**. If a hole faces a recessed screw, keep the `BAS` side where it is and turn the large pulley by hand: five turns move the ring by one hole. **Never remove a recessed screw.**
10. Look at the heads of the 12 M3x30 screws: each must be marked **12.9**. Never tighten another class to 1.8 N·m: it would stretch. Never use longer screws.
11. Fit **4** of these screws, in a cross, **without threadlocker**. Tighten them just enough to bring the flange flat against the ring.
12. **Card test, compulsory.** Lay the mount so that you see the end of the shaft through the opening of the bottom plate. Pass the strip of card, 0.5 mm thick, between the cable tube and the edge of the large pulley, **all round the tube**. Turn the large pulley by a quarter turn and do it again, until you have done **four positions**. Use the lamp.
    - **The card passes everywhere:** go on with step 13.
    - **The card binds: do not switch the motors on.** Take the flange off. Loosen the six screws of the tube, centre its plate, tighten again, and start again at step 11.
    - **It still binds:** measure the tube (15.8 to 16.1 mm), then look for a chip in the shaft and for a pulley screw that sticks out. Then fit the spare tube. If the `INPUT` connector does not pass through the tube, unsolder it first. The marks on the wires stay the same.
13. Fit the other 8 screws with threadlocker. Then take the first 4 out, one by one, add threadlocker and put them back. Tighten the 12 in a cross pattern to **1.8 N·m**. Mark each head with paint.
14. **Do the card test of step 12 again.** Then turn the large pulley back by as many turns as during the two tests. RA is then back in its home position: the word `BAS` is in the middle, on the side of the bottom plate.

### Prepare the wires inside the mount

15. Lay the mount on the saddle side, opening upwards, and **open the top plate.** The yellow wires of the brake end on terminal P3, whose screws face the RA motor, only 5 mm away (read in the 3D model). No screwdriver goes in while this plate is in place.
    - **first remove lateral plate A** (3 M4x6 and its small M3x5 screw): the main board passes less than 0.1 mm from it (calculated) and can catch on it. Lateral plate B stays in place;
    - **with the new saddle, cut the two long ties of its USB cable**, round the RA motor: above them, the cable has no slack;
    - **cut the tie round the folded motor cables, above the RA motor**, if there is one: otherwise these cables pull on their terminals when the plate opens;
    - remove the 2 M4x6 of the top plate and the small M3x5 screw at the top of lateral plate B. Leave the 2 M3x5 of the top plate: they hold the two small cubes;
    - open the plate **like a door with its hinge on the saddle side**. Its edge on that side stays about 5 mm from its place. Its edge on the side of the opening moves out by **6 cm, no more**, less if a wire goes tight. A second person holds it there. This position is calculated, nobody has tried it;
    - then, in this order:
        - if there is a USB adapter, remove its screw and unplug it from U13. With the [link board](../saddle/link-board.md), unplug its USB plug (J2) and both sensor plugs first;
        - if a cable is held under the screw of the Teensy (the lead of this kit, or often the harness of the v2.0 saddle), take this screw out, free the cable, then put the screw back. Hold the Teensy flat with a finger: without its screw, it can lift;
        - if a plug is still on IN1, mark its + side and unplug it;
        - unscrew the two yellow wires from P3. The screwdriver comes from the opening, above the RA motor;
        - cut the tie that holds the motor cables to the spacer of the USB adapter and, if there is one, the thin tie of the brake wires, between the two motors;
    - rest the plate beside the mount, on something that does not conduct, without pulling on the motor cables. It stays there until [Close the top](#close-the-top). If the cable of the Wi-Fi antenna is loose, tie it now: rule 10 of the [rules for every kit](../README.md#rules-for-every-kit);
    - **with the new saddle,** pass two new long ties, 3.6 × 300 mm, and lay the cable, as in steps 19 and 20 of the [Saddle kit guide](../saddle/README.md#lay-the-usb-cable-under-its-two-ties). With the cradle in place, you can no longer do it;
    - **with the v2.0 saddle,** lead its USB cable up behind the RA motor. The wire guard goes between this motor and the brake.

> [!WARNING]
> **With the v2.0 saddle, its 12 V wires rub.** This saddle has no cable tube. At every length calculated, these two wires lie on the edge of the bore of the DEC pulley, which turns 100 times faster than the axis. This is already so on the original v2.0 mount. The Saddle kit removes this fault: we recommend it. If you keep the v2.0 saddle, put a braided sleeve on these wires through the whole shaft, as in step 16, and look at them regularly. Replace them as soon as the insulation is marked.

16. Prepare the 12 V wires of the saddle:
    - **new saddle:** they already carry a yellow tape and a **male** XT30. Check them with a ruler, from the end of the DEC tube: the middle of the tape at **43 mm** (42 to 44 mm), the cut end of the wires at **85 mm** (84 to 86 mm). If the tape is at 65 mm, move it to 43 mm. If the wires are longer, cut them and solder the XT30 again, + on the square end, each joint insulated. Then do steps 26 and 27 of the [Saddle kit guide](../saddle/README.md#checks-with-the-multimeter) again;
    - **v2.0 saddle, its plug:** find the + wire of the 2-pin plug with a multimeter: it beeps with the centre of the saddle jack. Mark it. Then cut off the plug, and the 3 A in-line fuse if there is one: F1 replaces it. Keep them to go back to v2.0;
    - **v2.0 saddle, its sleeve and its marks: before you solder, slide a braided sleeve over these two wires, through the whole DEC shaft.** It must come out of the large DEC pulley. Hold the end that comes out with a turn of polyimide tape. From the outer face of the large DEC pulley, put the yellow tape at **47 mm** and cut both wires at **90 mm**;
    - **v2.0 saddle, its connector:** slide a piece of heat-shrink tubing onto each wire, then solder the **male** XT30, + on the square end. Insulate each joint. Mark it `SADDLE`, on yellow tape. Then do all the [multimeter checks](../wiring/README.md#multimeter-check) of the wiring diagram for this saddle and its new XT30;
    - **v2.0 saddle without its board:** do not fit F1, and insulate the `SADDLE` connector of the fuse board.

### Tie the wires and push the cradle in

Once the cradle is in place, you can no longer reach the slots of the guard. So you join the wires with the cradle outside, you tie them with the cradle **10 mm** from its place, and only then you push it in.

<img src="pictures/wire-guard-ties.png" width="760" alt="Two 3D views of the cradle, the wire guard and the wires, without the mount. Left, from the side of the bottom plate: the two connector pairs side by side under the guard, INPUT lying flat, SADDLE on its narrow edge, and the yellow brake wires that cross the window of the cradle. Right, in perspective: ties A, B and C on the numbered slots, tie D on a brass spacer, all above the large pulley">

*Red: flange wires. Dark blue: saddle wires. Orange: `IN` leads of the fuse board. Light blue: its `SADDLE` leads. Yellow: brake wires. Green: the ties, and the large RA pulley. The number of the cradle, here 12, is engraved below the right-hand fuse.*

| Tie | Size | Where | What it holds | How |
|---|---|---|---|---|
| **A** | 2.5 × 100 mm | slot 2 | the 4 wires `IN` and `SADDLE` of the fuse board | tight, closed on the bench |
| **B** | 2.5 × 150 mm | slot 3 | all **8** wires | tight, head **down**, cradle 10 mm out |
| **C** | 2.5 × 150 mm | slot 4 | the two joined pairs only, not the wires above them | loose by 1 mm at most, head **up**, on the side of the RA motor |
| **D** | 2.5 × 100 mm | brass spacer of the RA motor | the two flange wires | once the cradle is in place |
| Brake | 2.5 × 100 mm | front of the leg of the cradle | the two yellow wires of the brake | once the cradle is in place |

In this part, **up** means towards the top plate and **down** towards the flange, as when the mount stands on its base.

<img src="pictures/cradle-spacers.png" width="760" alt="Two 3D views of the cradle pulled out by 10 mm. Left, seen from the side of the RA motor: the upper spacer, orange, is between the back of the DEC motor and the top of the cradle, and the lower spacer, orange, lies against the brass spacers of the brake. Right, in perspective: the fuse board, the number 12 engraved on the cradle and the four numbers of the wire guard, with two openings for each number">

*The cradle pulled out by 10 mm, resting on the two spacers, in orange. The wires, the cord and the RA motor are not drawn. In the left view, the opening of the mount is on the right.*

17. Lay the mount **on the saddle side**, on something soft, with the opening upwards. Both axes are in the home position, and no wire is twisted in the tubes. Tie the two 10 mm spacers together with the bright cord, about 30 cm long, through their 3 mm holes.
18. Hold the cradle in front of the opening, **35 mm at most** from its place. Further out, the wires bend too tightly.
19. **Leave the plug of IN1 free for now,** with insulating tape round it. You connect it when you close the top.
20. **Yellow wires of the brake.** The slot where the brake disc turns is right beside the place where they come out:
    - if they have no sleeve there yet, slide 15 mm of soft sleeve over both wires together, from their free ends. If the ferrules do not pass, take them off, and fit new ones afterwards;
    - push this sleeve up to the brake, and hold its other end with a turn of polyimide tape. **Do not heat it:** never any hot air inside the mount;
    - bend the wires right where they come out, away from the slot of the disc;
    - pass them through the window of the cradle, above the strut, towards the opening. Lead their ends back towards the brake driver, without screwing them in yet.
21. Check that no wire stays between the DEC motor and the cradle.
22. Pass the four wires that come out of the tubes through the open loop of tie B, on the numbered side of the guard, the one that faces the RA motor. **Never on the side of the brake.** The order in the loop: the flange pair at the bottom, the saddle pair above it.
23. **Only with the Homing kit:** the cable of its RA sensor must be in place now: step 18 of [its guide](../homing/README.md#both-axes). The `SADDLE` pair passes below it.
24. Read the marks, then join `INPUT` to `INPUT` (three contacts), and `SADDLE` to `SADDLE` (two contacts). Wrap the `INPUT` joint in polyimide tape: it has no lock.
25. Put the **lower spacer** flat against the two brass spacers of the brake, its finger towards you, on the side of the RA motor. Hold it there.
26. Hang the **upper spacer** over the top edge of the cradle: its thick end goes behind, between the cradle and the DEC motor, and its small hook goes in front.
27. Push the cradle in until it rests on both spacers. The line engraved "10 mm", on the side of the cradle that faces lateral plate B, opposite the RA motor, is then **flush with the edge of this plate**, to within half a millimetre. If it is not, look for what stops the cradle.
28. Bring each pair to slot 3, until the middle of its tape is at the slot: white for the flange, yellow for the saddle. If a tape does not reach the slot, **do not pull**: check the 10 mm and the place of the tape.
29. **Tie B.** Hold the joined connectors aside, towards the RA motor. With long-nose pliers, close the tie tightly round the eight wires, head down. No wire may slide in it. Cut its end.
30. **Place the connectors** side by side under the guard, their middle at slot 4: `INPUT` **flat**, on the side of the RA motor, and `SADDLE` **on its narrow edge**, on the side of the brake. The flange wires and the saddle wires go on past the connectors, turn back near the opening, and go into them from that side. Bend them one at a time, with a radius of about 5 mm. The wires of the fuse board go in from the side of the shafts. **The − wire of the saddle must stay loose.** If it is tight, do not pull: check the tape and the length of this pair, as in step 16.
31. **Bend the two `IN` leads up by about 30°, right where they leave their cap.** Without this bend, only about 1.3 mm is left to the RA disc of the Homing kit, instead of about 3 mm.
32. **Tie C.** Close it round the two connector pairs only. The eight wires stay above it, outside the loop. Leave 1 mm of slack at most: it supports, it does not pinch. Its head goes up, above the connectors, on the side of the RA motor. **Never below them: the RA belt turns there.** Cut its end.
33. Hold the cradle, and take the spacers out. Lift the upper one by 3.5 mm, then pull it out. Slide the lower one towards the RA motor, then pull it out too. Both must come with the cord. Put them on the table.
34. Push the cradle in gently, and watch the turns of the wires. Nothing may catch. If you feel resistance, pull it back by 10 mm and look for the trapped wire. The two forks may click on the brass spacers or not: the bottom plate holds them.
35. **Tie D.** Tie the two flange wires, just before `INPUT`, to the brass spacer **of the RA motor**: the one nearest to the bottom plate and to the middle of the mount, between the belt and the motor. Not to a spacer of the brake: the cradle covers them. Do not pull on the wires.
36. Check that the sleeve of the yellow wires is still against the brake, and that these wires lead away from the slot of the disc. Then lay them **flat against the front of the leg** of the cradle, one above the other, and hold them there with a small tie. In the window, they pass just below F1, which comes out downwards: leave them a few millimetres of slack there, so that you can move them aside.
37. **Do the card test of step 12 again, with the wires tied,** wherever you can still reach the tube: the connectors and the RA motor hide part of it. Look at the rest with the lamp and the mirror: there must be a gap all round the tube. If the card binds, or if the tube touches the pulley on one side, the wires pull on it: cut tie D, make it again without pulling, and do the test again. Then turn the large pulley back to where it was, as in step 14. **With the flags of the Homing kit,** the card no longer goes in: do the check by eye of step 19 of [its guide](../homing/README.md#both-axes).
38. Look at the wires with the lamp and the mirror:
    - a strip 1 mm thick must pass between the connectors and the large RA pulley;
    - no wire may be less than about 3 mm from a pulley or a belt (3.4 mm at least, calculated). The wires of a v2.0 saddle are the exception: see the warning above;
    - push each arc of wire lightly towards the pulleys with the wooden stick, then let go: it must come back without touching.

### Close the top

39. Supply unplugged, mount still lying on the saddle side, lateral plate A off. A second person holds the top plate **open like a door by 6 cm**, as in step 15, until the end of step 44. If a wire or a cable goes tight, close the door a little. Never pull on it.
40. Tie the motor cables to the spacer of the USB adapter again, the head of the tie away from the DEC motor. Without this spacer, use a small adhesive tie base on the top plate. **With the Homing kit,** also tie the cables of its two sensors there, each at its mark: step 21 of [its guide](../homing/README.md#both-axes).
41. Screw the two yellow brake wires into P3, either way round. The screwdriver comes from the opening, above the RA motor.
42. (With the IN1 plug board, follow [its page](in1-plug.md#in-the-mount) instead of steps 42 and 43.) Take the tape off the plug of the fuse board and check its + with a multimeter. Then **push it into IN1**:
    - **pin 1, with the square pad, on the side of the bottom plate, is ground. Pin 2 is +12 V.** The board is marked + and − above IN1;
    - the plug has no key: do this check every time. Reversed, it can destroy the main board;
    - this plug also fits U13 (USB) and H2 (under the Wi-Fi module). Never put it there: 12 V would go into the Teensy or the Wi-Fi module;
    - its bare pins are live as soon as F2 is fitted and the supply is connected: never unplug it with the supply on.
43. Lay the capacitor beside this plug, on the side of the brake driver, never under the plug. Hold the lead with the insulated clip, under the head of the Teensy screw: the M3x6 goes there, in place of the M3x5.
44. Last, if there is a USB adapter, check with a multimeter that none of its four pads beeps with the + of the saddle outlet. Then plug it into U13 and fix it on its spacer with its M3x6 screw. If its hole does not face the spacer, it is the wrong way round: take it out.
45. Close the top plate:
    - close the door until the plate is parallel to its place, about 5 mm away;
    - look with the lamp, through the opening and through the side of lateral plate A. The slack of the brake wires, of the lead to IN1 and of the motor cables must lie flat **above the RA motor, under the Teensy**: there is about 12 mm there. No wire may be under the Wi-Fi module (3 mm), under the two motor driver boards (1 mm if they have heat sinks), or towards the DEC belt;
    - push the plate straight home. If it tilts, its edge on the side of lateral plate B must arrive first, never the other one: the USB adapter would touch the DEC motor. If it stops, open it again and look for the cause. Do not force it;
    - fit its 2 M4x6 and the small M3x5 screw of lateral plate B. If yours is an M3x6, check that its head sits flat;
    - **then tie the slack of the motor cables,** through the opening of lateral plate A. Draw the folded cables out a little, pass a 2.5 × 100 mm zip tie round them and close it without crushing them, its head on the side, never on top. Cut its end, then push the bundle back flat under the Teensy, at least 14 mm from the edge of the RA motor that is on the side of the DEC motor. It must be 15 mm wide and 7 mm high at most. If it is larger, shorten the motor cables, but keep them long enough to rest the plate beside the mount;
    - the slack of the sensor cables of the Homing kit can go in this tie. Never the USB cable, the lead to IN1, the cable of the Wi-Fi antenna or the brake wires. Lay the slack of the brake wires flat beside the bundle, away from the DEC belt: all this slack is needed to pull the cradle out by 35 mm when the top plate is closed. **This tie locks the slack: cut it every time, before you open this plate.**
46. Put lateral plate A back:
    - **with the new saddle, first** hold the cradle with adhesive tape and lay the mount on lateral plate B, as in step 24 of the [Saddle kit guide](../saddle/README.md#plug-the-usb-adapter-in-and-close-the-top). Then [set the USB loop](../saddle/README.md#set-the-usb-loop) and do the checks of that section;
    - do the [check of the cables](../README.md#check-the-cables-before-you-close);
    - fit the plate with its 3 M4x6 and its small M3x5 screw. Check that the frame is square before you tighten;
    - **with the new saddle,** lay the mount on the saddle side again, then take the tape off.

### Fuses, Vixen plate and bottom plate

47. Fit the fuses. F1 and F2 go in from below. First move the brake wires aside, below F1.

    | Fuse | v2.0 saddle | New saddle |
    |---|---|---|
    | F1, saddle | **3 A, never more** | **10 A** |
    | F2, mount | 5 A | 5 A |
    | F3, inlet, already in place | **15 A, never more** | **15 A, never more** |

    Never fit a 10 A fuse with the v2.0 saddle: its thin tracks would overheat before the fuse blows. In the same way, the holder of F3 accepts fuses up to 30 A, but the wires could overheat before such a fuse blows.
48. Put a cap on the DC jack of the main board and mark it "Do not use: power at the base". This jack is live when the base is powered.
49. Fit the Vixen plate with the four **M5x12** screws, in the four holes in line that you checked on the bench, with threadlocker, tightened evenly to 4 N·m (calculated, for steel screws of class 8.8 or higher). Mark each head with paint. These four screws carry the whole mount. **Never use screws longer than M5x12**: they would touch the bottom of the holes before they clamp the plate.
50. Check that RA is still in its home position and that the wires in the axis are not twisted at all. **Draw a line across the flange and the main frame**, with paint or a scratch. You will need this mark every time: see [below](#the-untwisted-mark).
51. Stick the insulating sheet inside the bottom plate with the thin double-sided tape, its 45 mm across the plate. Place it about **7 mm** from the top edge, the one with the two M3x5 screws, and **1.5 mm** from the edge that goes on the side of lateral plate B. It then covers the whole fuse board and does not go under the corner seats. Write next to it: "Unplug first. F1 saddle: 3 A with v2.0 saddle, 10 A only with new saddle. F2 mount: 5 A".
52. **Paper strip.** Lay a strip of paper on the turns of the wires, near the opening. Hold the bottom plate in its place. The paper must still slide. If not, a wire presses on the plate: bend it back and start again. Only 0.7 mm is calculated there.
53. **Look at the table: both 10 mm spacers must be there.** One of them can hide inside the mount, in front of the reducer, and the bottom plate would close over it.
54. Put the bottom plate and its four screws beside the mount. The first [checks](#check-before-you-put-a-telescope-on-it) need the fuses in view: you close the plate after them.

### Take the cradle out

You need this before you change the saddle, a belt or a motor, and to go back to v2.0.

1. Follow the [rules for every kit](../README.md#rules-for-every-kit): telescope off, home position, supply unplugged. Lay the mount on the saddle side, opening upwards, and remove the bottom plate.
2. Open the top plate and rest it beside the mount, as in the first seven points of step 15 of the [fitting on the mount](#fit-it-on-the-mount). The brake wires come off P3, and the lead to IN1 comes out of its clip and off IN1. With the [IN1 plug board](in1-plug.md#afterwards), pull the board out by its edges, with its lead.
3. **Cut tie D and the small tie of the brake wires.** Otherwise the cradle pulls on the brake.
4. Pull the cradle out by **10 mm, no more**, then cut ties B and C. Leave tie A.
5. Pull the cradle out by **35 mm at most**. Read the marks, then unplug `INPUT` and `SADDLE`. Pull the brake wires out of the window. Take the cradle out.

To put it back:

- thread two new ties B and C, as in bench step 41. With the new saddle, also pass two new long ties, as in step 15;
- do steps 17 to 46 again, with new ties for D, for the brake wires and for the motor cables (2). Leave the white and yellow tapes in place;
- before you close the bottom plate, do steps 52 and 53 again, then the [checks](#check-before-you-put-a-telescope-on-it) "Before any power";
- for the first power-up, limit the supply to 1 A and check the voltage at the saddle outlet. Then raise the limit to 5 A and start tracking. **You must hear the RA brake release** before you move RA.

### Supply cable

- 12 V, **11 to 15 V. Never 19 V.** Best between 13.0 and 13.8 V: at full load, about 0.9 V is lost between the battery and the saddle (calculated).
- XT60 with female contacts, 14 AWG wire, 1.5 m at most. Red on the square end (+), black on the chamfered end (−), each joint insulated.
- **F0, 15 A, less than 20 cm from the + of the battery. It is not optional:** F3 does not protect this cable. F0 and F3 break 1000 A at most. With a very strong pack, a short circuit right next to the battery can give more (estimate): protect the first centimetres of the cable with a sleeve, and ask a qualified person which fuse to use.
- **Before you plug this cable into the mount,** with F0 in place, measure the voltage on its XT60 with a multimeter: 11 to 15 V, + on the side of the square end.
- **Never plug a battery pack straight into the mount.** Many model-aircraft packs have an XT60 that fits. F3 limits the damage, but it does not stop a voltage that is too high: a charged four-cell pack gives 16.8 V.
- **Write or engrave "15 A fuse at the battery" next to the inlet.** The flange is engraved "12 V" and "11-15 V", but nothing on it speaks of this fuse.
- The Pegasus UPBv2 and UPBv3 power boxes also have an XT60 inlet with male pins, according to their manuals: the same cable fits. On any other device, look at the contacts first. Check the polarity before the first use.
- If you only have a supply with a 5.5 × 2.1 mm plug, make a short adapter that ends on an XT60 with female contacts. Put a **5 A** fuse in this cable and keep below 5 A. **Only with a 12 V supply:** a 19 V supply that worked with the v2.0 mount must not be used here, and nothing in the kit stops it.

### Tie the cable

Turn the side engraved `BAS` (bottom) towards the lower side of your wedge. Pass a zip tie through the two holes of the arm, around the cable. Put the head of the tie on top or on the side, never under the arm. The XT60 has no lock. The cable must then go down below the arm, so that the saddle and its knobs pass over it.

The lowest part is the cable arm: only **2.0 mm** above the Vixen plate, and the tie passes under it. The inlet fuse box is 3.4 mm above the plate (read in the 3D model). So the clamp of your wedge must not rise above the top of the Vixen plate. Check it, and check that the blue cap opens fully.

### The untwisted mark

Without the Homing kit, the mount has no home sensor. The firmware counts the RA limits from the home position. If you turn RA by hand and then reset the home position, the limits move with it, and the wires can twist more and more. [Homing kit](../homing/README.md) finds home again, but it does not count the turns: you need this mark with it too.

- Before you switch on, and before you reset home (`:hF#`), put RA in its home position. Check that the line on the flange and the one on the frame face each other **without a full turn in between**. Look at the wires if you are not sure.
- If you have turned RA by hand, turn it back the same way.

## Firmware

USB does not power the board, so you need the 12 V supply to flash. Do the first five [checks](#check-before-you-put-a-telescope-on-it) before that.

Set `HEMY_KIT_POWER` to `ON` in [`Config.h`](../../mount/firmware/OnStepX/Config.h) and [flash](../../mount/firmware/README.md). The RA limits are then ±180°, whatever is written further down in the file. They are counted in hour angle, and the home position is at +90°. So they allow 90° on one side of home, but 270° on the other, which is too much for the wires. On that side, the **meridian limits** stop the axis first, about 105° from home with the standard setting of 15°. **Keep these limits at 15° or less, never more** (15° is 60 minutes in the apps that count in minutes). A long telescope may need a smaller value. If the saddle harness is plugged into the main board, flash from the saddle USB socket: see the [wiring guide](../../mount/wiring.md#usb).

If your mount already ran with another firmware, send `:GXA0#`: the answer must be `0`, so that the limits come from `Config.h`. If it is `1`, follow [Update a mount that already works](../../mount/firmware/README.md#update-a-mount-that-already-works).

## Check before you put a telescope on it

**Before any power, bottom plate still open:**

- [ ] Supply unplugged, F3 and its cap in place: no beep between the + and the − of the XT60
- [ ] Still unplugged, nothing plugged into the saddle. Black probe on the − of the XT60, red probe on F1, then on F2: a blade fuse has two small bare points at its outer end. No beep that lasts. A very short one is normal: the capacitors charge. **Do not skip this check:** the Pololu module hides from the multimeter everything that comes after it
- [ ] Still unplugged: no beep between the bare metal of the mount and the + of the XT60, then F1, then F2. Touch the brass spacer of the RA motor, below tie D, then the inside of the free M6 hole beside the Vixen plate. Anodised metal would hide a fault

**With power, bottom plate still open.** The fuse board is live: keep tools, sleeves and fingers away from it.

- [ ] First power-up at 12 V, limited to 1 A
- [ ] 12 V and correct polarity at the saddle outlet. Then raise the limit of the supply to 5 A: the motors can ask for more than 1 A
- [ ] **Unplug the supply.** Stand the mount up and fix it firmly by its Vixen plate, to a bench or to a tripod that someone holds, with the RA axis roughly vertical. The saddle and the body of the mount must be free to turn without touching anything. The bottom plate, which holds the cradle, is still open: stretch a strip of adhesive tape in front of the two legs of the cradle, from one lateral plate to the other, away from the fuses. Where it passes in front of the wires, double it with another piece, sticky side to sticky side. Plug the supply in again
- [ ] Set the date, the time and your location, or wait for the GPS, then start tracking. Before that, the buttons do nothing. **You must hear the RA brake release.** If you do not, do not move RA: unplug the supply and check the two brake wires on P3
- [ ] Both axes over their whole range, twice, with the buttons: nothing rubs, no wire pulls, none goes behind the guard. Then go back to the home position with the motors, unplug the supply and look at the end of the cable tube with the lamp: a shiny mark means that the pulley touches it. Plug the supply in again for the next point
- [ ] RA stops by itself on each side, before half a turn from the home position. With the standard limits, expect 90 to 105° (read in the code, not tried)

**Bring both axes back to the home position with the motors, then unplug the supply.** Lay the mount on the saddle side, opening upwards, and take the adhesive tape off. Look once more: both 10 mm spacers are on the table. Do the paper strip test again, step 52 of the [fitting on the mount](#fit-it-on-the-mount). Then close the bottom plate with its four screws.

- [ ] One hour at full announced current, **2.4 A** at the v2.0 saddle or **7.5 A** at the new saddle, mount lying down, bottom plate facing up. The mount can take 3 A more: set the limit of the supply to 6 A with the v2.0 saddle, **11 A** with the new saddle, or use your battery with F0. Connectors and wires warm at most. The fuses run hotter. Unplug, open the blue cap and measure the holder of F3 at once. Then remove the bottom plate and measure the fuse board, without waiting. **Above 80 °C on the holder of F3, or 60 °C on the fuse board, do not use the mount at this current.** At 10.5 A, the rough estimate already gives 60 °C on the fuse board when the air in the mount is at 15 °C: you may have to use less current. Then let it cool, supply unplugged, and check with two fingers that the two M3x4 screws of the fuse board are still tight. Close the bottom plate again
- [ ] The saddle, knobs open by 8 mm, passes over the flange, the inlet fuse box and the cable in every position
- [ ] All 12 flange screws and the 4 screws of the Vixen plate marked with paint, and the untwisted mark drawn
- [ ] [Brake test](../../mount/assembly.md#step-18-test-the-brake-without-a-telescope) passed, or telescope within the limit given at the top of this page
- [ ] First time with the telescope: tube held by hand at power-up. The RA brake opens for about 1.5 s, and DEC has no brake
- [ ] With the telescope, the camera and the cables, tube held by hand: move slowly to each RA limit and turn DEC through its whole range. Keep 30 mm between the camera and the tripod. If there is less, reduce the meridian limits from 60 to 30 minutes (`:SXE9,30#` and `:SXEA,30#`). Never set them above 60 minutes (15°). Also do the last line of the [final checklist](../../mount/assembly.md#final-checklist), about the room around the RA axis
- [ ] After the first night, then once a year: [check of the cables](../README.md#check-the-cables-before-you-close)

## Change a fuse

If the motors still work, first bring the mount to its home position: this is the case when only F1 has blown. Then support the telescope and unplug the XT60: DEC has no brake. Wait until the fuses are cool.

- **F3, at the inlet.** You do not need to open the mount. Slide your thumb along the white box, towards the blue cap: it catches the lip of the cap and opens it. Do not press on the large face of the cap: this closes it. The cap turns towards the flange and stays attached. Open it until it almost touches the flange. Pull the fuse straight out with a small plastic puller for MINI fuses or flat pliers, **10 mm wide at most**: wider ones hit the box, and fingers have too little room. Fit a new one of **15 A, never more**, and press the cap until it clicks.
- **F1 and F2, inside the mount.** The plastic cradle is weaker when hot: wait until the board is cool. Take the telescope off. Take the mount off its support and lay it down **with the bottom plate facing up**: this plate is the only part that holds the cradle, and in the home position, on the wedge, it faces down. Then remove its four screws. **First move the two yellow brake wires aside: they pass just below F1, on the side where it comes out.** If they do not move far enough, cut their small tie and fit a new one at the end. Hold the board with one hand and, with the other, pull the fuse **towards the flange**. There is little room below F1: small pliers may need two bites. Replace the fuse with **the same value**. Do the paper strip test again, step 52 of the [fitting on the mount](#fit-it-on-the-mount), then close the bottom plate before you stand the mount up.
- **With the Counterweight kit, before you open the mount for F1 or F2.** The bottom plate is under the counterweight plate. Follow [Open the mount later](../counterweight/README.md#open-the-mount-later) in the Counterweight kit guide, to open and to close, in the order it gives: the telescope comes off first, then the weight. If the motors no longer work and the mount is not in its home position, **do not act alone**.

If a fuse blows again, stop and look for the short circuit.

If nothing works, look at F0 and F3 first. Both are 15 A: either one can blow, or both. Then look at F1 and F2.

## Go back to v2.0

You need the old flange with its board, the 2-pin plug of IN1, the female XT30 of the fuse board, an in-line fuse holder with a 3 A fuse, some 18 AWG wire, polyimide tape, and a supply cable with a 5.5 × 2.1 mm plug. You also need four new zip ties of 2.5 × 100 mm, for the 12 V pair, the motor cables (2) and the brake wires. If you keep the new saddle, add two of 3.6 × 300 mm.

1. [Take the cradle out](#take-the-cradle-out). The top plate stays open until step 7. If you have the IN1 plug board, pull it out of IN1 too: you then need a 2-pin plug.
2. Remove the Vixen plate, the 12 M3x30 screws and the new flange. Its wires come out with it.
3. Fit the old flange with its 12 M3x30 screws of **class 12.9**, then the Vixen plate, as in [step 17 of the v2.0 guide](../../mount/assembly.md#step-17-fit-the-output-flange-and-the-vixen-plate).
4. Make a lead in 18 AWG wire between IN1 and the saddle: the 2-pin plug, a **3 A** in-line fuse on the + wire, close to this plug, and the female XT30. Step 22 of the [Saddle kit guide](../saddle/README.md#fit-it-on-the-mount) gives its length, its check, its tie and its place. With the v2.0 saddle, the yellow tape is no longer the mark: tie the pair where it reaches the spacer, without pulling. **IN1 takes only one plug:** if the cable of the old flange went there, insulate its end and plug the supply into the DC jack of the main board.
5. **F0, on the supply cable, must be 5 A again.** A 15 A fuse does not protect the thin tracks of the old boards.
6. Take the cap off the DC jack of the main board. Remove what you wrote beside this jack and inside the bottom plate.
7. Close the mount, supply unplugged:
    - before you plug anything into IN1 or U13, do the multimeter checks of the [saddle harness](../../mount/wiring.md#saddle-harness) of the v2.0 wiring guide. The + and the − of the saddle outlet must not beep either. With the new saddle, do the checks of its own guide instead;
    - do steps 39 to 46 of [Close the top](#close-the-top), without step 43 and without the tape of the cradle. The brake wires go up between the two motors, side by side: hold them there with a thin tie, with no loop on the side of the DEC pulley. The plug of IN1 is the one of the new lead, without capacitors. Before step 45, fold the slack of this lead flat behind the DEC motor and stick it there with polyimide tape;
    - do the paper strip test on the XT30 and the fuse holder, as in step 39 of the [Saddle kit guide](../saddle/README.md#close-the-mount), then close the bottom plate.
8. Check the polarity of the supply with a multimeter: nothing protects the mount against a reversed supply any more. For the first power-up, limit the supply to 1 A and check the polarity at the saddle outlet. Only then, set `HEMY_KIT_POWER` to `OFF` and flash.

**If you keep the new saddle:** the fuses of each combination are in the [table of the kits](../README.md#which-fuses-which-current). F1 then goes back to a 3 A in-line fuse. Also:

- **before step 4,** make the 12 V wires of the saddle again, as in the [Saddle kit guide](../saddle/README.md): without this kit they are too short, 85 mm instead of 110 mm;
- **before step 7,** pass two new long ties round the RA motor and lay the USB cable, as in steps 19 and 20 of the same guide: step 1 cut the old ties.
