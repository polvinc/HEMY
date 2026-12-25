# Polar Base – options: Sky-Watcher tripods, Vixen clamp, home-made nut and pin

[All upgrades](../README.md) · [Polar Base](README.md) · [Order](order.md) · [Build](build.md) · [Use](use.md) · [Motors, an option](motors/README.md) · **Other options** · [KStars](kstars.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.
>
> These parts carry the whole mount and your telescope. Before anybody makes them or uses them, a qualified person must check the design, the drawings and your work.

You need none of these three options if your tripod has a 3/8" screw and three M6 holes, if you bolt the mount straight to the base, and if you order all the machined parts.

| Option | What for | Price, estimate |
|---|---|---|
| [Adapter for Sky-Watcher tripods](#adapter-for-sky-watcher-tripods) | EQ5, HEQ5 and EQ6 | about 86 EUR |
| [Vixen option](#vixen-option) | Take the mount off without reaching for the six screws under it. **10 kg of equipment at most** | about 116 EUR |
| [Nut PB-B08 and pin PB-B07 from bar](#nut-pb-b08-and-pin-pb-b07-from-bar-without-a-lathe) | Make two small parts at home with a pillar drill, without a lathe | saves about 30 EUR |

**[Download the zip](downloads/HEMY-Polar-Base_NOT-TESTED_4-options.zip?raw=true)** with the files of the three options, one folder for each.

> [!WARNING]
> <!-- same: payload -->
> **Weight: 10.7 kg at most at 48° of latitude, 9.8 kg at 43°,** telescope, camera and accessories together, until your own mount has passed the brake test. Calculated.
>
> **These parts do not raise the payload of the mount.** Nearer the equator it is less: see [the table of weights](../../mount/order/README.md#how-much-it-can-carry). Above this weight the telescope can swing down when the power is cut.

The prices of the first two options are **estimates**, ± 30 %, with tax, in the same parcel as the base. A parcel of its own costs about 56 EUR more. Send the STEP file **and** the drawing of each part: the STEP files show every thread as a plain hole.

Text to send with the metal parts:

<!-- text: 4-options -->
```text
One STEP file and one PDF drawing for each part. The STEP files show every thread as a plain hole: the drawing gives the threads. If they differ, please ask.
Bush of the Sky-Watcher adapter: PB-B10A or PB-B10B, never both.
The drill guides and the file plate are for a 3D printer, not for the machining shop.
```

The pictures leave PB- out: `B10` in a picture is PB-B10 on this page. They show the base before a small change of the red brake flag: its stop arm is missing here. The parts of the three options are not concerned.

## Adapter for Sky-Watcher tripods

<img src="pictures/adapter.png" width="900" alt="The base on an EQ5 tripod head with the adapter plate PB-B10, and the parts of the adapter">

### Measure your tripod first

No drawing from Sky-Watcher was found. These sizes come from shops and forums. **Measure yours before you order the bush.**

| | EQ5, HEQ5 | EQ6 | How the adapter deals with it |
|---|---|---|---|
| Recess in the head, width × depth | 60 to 61 × 20 mm | 65 × 4.4 to 5 mm | the plate is flat, it does not enter |
| Second bore | – | about 30 mm | the nose of the bush is 28.8 mm |
| Azimuth peg, from the centre | 38 to 40 mm | 44 to 47 mm | open slot, 15 mm wide |
| Peg, size | 9 × 9 mm, 24 mm high | 10 mm, 30 to 50 mm high | slot and spacers (EQ5), or take it off |
| Centre screw | M10, **pitch not confirmed** | M12, pitch 1.75 | one bush per size |

- **Try the thread** of the centre screw with a nut: M10 × 1.5 or M12 × 1.75.
- **Measure how far the screw rises above the head.** It must stop **14 mm above the face at most**: longer, it lifts the base. It needs 12 mm of thread in the bush, and the bush starts 17 mm below the face.
- EQ8 and EQ6 "Wave" tripods are not covered.

### Parts of the adapter

The plate, for all these tripods:

<!-- zip: 4-options / Sky-Watcher adapter -->
| | Ref | Qty | Part | Material | Size | Files |
|---|---|---|---|---|---|---|
| <img src="pictures/parts/PB-B10.png" width="110" alt="Tripod adapter EQ5-EQ6"> | PB-B10 | 1 | Tripod adapter EQ5-EQ6 | 6061-T6, as machined, both faces flat | 120 mm wide, 15 mm thick, 0.38 kg | [STEP](step/PB-B10%20Tripod%20adapter%20EQ5-EQ6.step?raw=true), [drawing](drawings/PB-B10%20Tripod%20adapter%20EQ5-EQ6.pdf) |

**One of these two bushes,** the one of your centre screw:

<!-- zip: 4-options / CHOOSE ONE bush for the Sky-Watcher adapter - measure first -->
| | Ref | Qty | Part | Material | Size | Files |
|---|---|---|---|---|---|---|
| <img src="pictures/parts/PB-B10A.png" width="110" alt="Adapter bush M10 (EQ5)"> | PB-B10A | 1 | Adapter bush M10 (EQ5) | Steel S235 or better, turned, as machined | M10 × 1.5, for EQ5 and HEQ5, 0.19 kg | [STEP](step/PB-B10A%20Adapter%20bush%20M10%20%28EQ5%29.step?raw=true), [drawing](drawings/PB-B10A%20Adapter%20bush%20M10%20%28EQ5%29.pdf) |
| <img src="pictures/parts/PB-B10B.png" width="110" alt="Adapter bush M12 (EQ6)"> | PB-B10B | 1 | Adapter bush M12 (EQ6) | Steel S235 or better, turned, as machined | M12 × 1.75, for EQ6, 0.19 kg | [STEP](step/PB-B10B%20Adapter%20bush%20M12%20%28EQ6%29.step?raw=true), [drawing](drawings/PB-B10B%20Adapter%20bush%20M12%20%28EQ6%29.pdf) |

Bare steel rusts: oil the bush, or have it blackened.

| Buy | Standard part | When |
|---|---|---|
| 4 | Socket screw M6x20, class 8.8 | always, except with the EQ5 peg |
| 2 | Countersunk screw M3x10 | always |
| 4 | Steel tube, 12 mm outside, 6.4 mm inside, 15 mm long | **only if the EQ5 peg stays** |
| 4 | Socket screw M6x35, class 8.8, in place of M6x20 | **only if the EQ5 peg stays** |

Price: plate about 31 EUR and bush about 32 EUR of goods, **about 86 EUR paid** with tax, a reserve of 10 % and the screws, for one tripod.

### Fit the adapter

1. **EQ6: take the azimuth peg off.** With the peg in, the adapter does not fit, even with spacers. EQ5: take it off too, or keep it with the four spacers (peg up to 28 mm high).
2. Put the bush in the plate from above, with the two M3x10. They only stop it from turning.
3. Screw the plate under the tripod plate PB-B01 of the base with the four M6x20, **8 N·m**. They go 11.8 mm into the base. With spacers: one tube on each M6x35, between the two plates.
4. Put the base on the tripod. Tighten the centre screw to **8 N·m or more, with a tool**. By hand is not enough.
5. **One leg still has to point toward the pole.** A peg that stays in place fixes the direction of the legs: check it.
6. Pull on the base from all sides. Nothing may move.

<img src="pictures/adapter-section.png" width="560" alt="Two sections of the adapter: peg taken off, and peg left in with 15 mm spacers">

### What changes for the base

- The base is 15 mm higher, or 30 mm with spacers. The azimuth wheel is then 18.5 mm above the tripod head, so a wide head no longer touches it.
- The travel in azimuth stays complete.
- No loss of stiffness without spacers. With spacers: about 5 % less east-west and 7 to 11 % less north-south.

| Calculated | EQ5 | EQ6 |
|---|---|---|
| The joint starts to open, centre screw at 6 N·m (by hand) | 54 N·m, no reserve | 53 N·m, no reserve |
| Same, at 8 N·m | 71 N·m | 69 N·m |
| Same, at 12 N·m | 105 N·m | 101 N·m |
| Load to compare: 15 kg and a gust | about 53 N·m | about 53 N·m |
| Load to compare: 10 kg and a gust | 29 N·m | 29 N·m |

## Vixen option

> [!WARNING]
> **10 kg of equipment at most with a Vixen dovetail.** Above that, bolt the mount straight to the base: it is stiffer, lower and free. At 15 kg this option is not allowed: the azimuth ring would open. Between 10 and 13 kg it holds only by calculation, only if the centre of mass is within 105 mm of the saddle and the clamp is tightened with a key to 3000 N: we do not recommend it.

<img src="pictures/vixen.png" width="900" alt="The base with the Vixen option: saddle plate PB-B11, bought saddle, bar PB-B12 under the mount flange">

The bar lies **east-west**. The fixed jaw of the saddle is on the **low side** and carries the weight. The two clamp screws are on the upper side.

### Parts of the Vixen option

<!-- zip: 4-options / Vixen clamp - buy and measure the saddle first -->
| | Ref | Qty | Part | Material | Size | Files |
|---|---|---|---|---|---|---|
| <img src="pictures/parts/PB-B11.png" width="110" alt="Saddle plate (Vixen option)"> | PB-B11 | 1 | Saddle plate (Vixen option) | 6061-T6, as machined | 79 × 64 × 10 mm, 0.11 kg | [STEP](step/PB-B11%20Saddle%20plate%20%28Vixen%20option%29.step?raw=true), [drawing](drawings/PB-B11%20Saddle%20plate%20%28Vixen%20option%29.pdf) |
| <img src="pictures/parts/PB-B12.png" width="110" alt="Dovetail bar (Vixen option)"> | PB-B12 | 1 | Dovetail bar (Vixen option) | 6061-T6, as machined | 44 × 15 × 110 mm, 0.17 kg | [STEP](step/PB-B12%20Dovetail%20bar%20%28Vixen%20option%29.step?raw=true), [drawing](drawings/PB-B12%20Dovetail%20bar%20%28Vixen%20option%29.pdf) |

| Buy | Part | Note |
|---|---|---|
| 1 | Saddle, **two clamp screws**, rated 15 kg or more, 90 mm long at most | drawn after the TS-Optics TSPKV, 87 × 87 mm, 60.80 EUR in December 2026 |
| 10 | Socket screw M5x16, class 8.8 | six for PB-B11 (those of the base), four for PB-B12 |
| 1 | Socket screw M6x16 | PB-B12, only with the flange of the Power kit |
| 2 | Button head screw M5x10 | stop screws, under the ends of the bar |
| - | Socket screws M6 for the saddle | 6 to 10 mm of thread in PB-B11 |
| 2 | Socket head screws in place of the two hand knobs of the saddle | same thread as the knobs |
| 1 | Short steel cable | safety cable, step 8 below |

> [!CAUTION]
> **Buy the saddle first and measure it.** Its holes, its height and the travel of its jaw come from shop figures, not from a drawing. Change the dimensions in [`adapters.py`](cad/adapters.py) if yours is different, and only then order PB-B11 and PB-B12.

- **The hand knobs do not fit:** the telescope would hit them. Use socket head screws.
- Never take a saddle that reaches lower than its own base face, and keep the plate PB-B11 at 79 mm or less: only 2 mm are free beside the east cheek.
- The Vixen plate of the v2.0 mount cannot replace PB-B12: its holes turn the bar the wrong way.

Price: PB-B11 and PB-B12 about 51 EUR, saddle 61 EUR, screws 4 EUR: **about 116 EUR**.

### Fit the Vixen option

1. Base at 20° of latitude, mount off. Put PB-B11 on the cradle PB-B04, between the three pins. Six M5x16 from below, 4 mm key, **5.5 N·m**, thread lock, 6.5 mm in PB-B11.
2. Screw the saddle on PB-B11, **fixed jaw on the low side**, 8 N·m.
3. Telescope off. Screw the bar PB-B12 under the mount flange, wide side away from the mount: four M5x16, **5.5 N·m**, thread lock, **6.5 mm in the flange, never more**. With the flange of the Power kit, add the M6x16, 8 N·m.
4. **Mark one side of the bar "UP":** it also fits upside down. The power inlet of the mount must be on the west side.
5. Fit a stop screw M5x10 under each end of the bar. They only stop the bar from sliding out toward the east or the west. **They do not hold the mount if the clamp loosens:** the bar can then tip out of the low jaw, and the mount falls with the telescope.
6. Hook the bar on the low jaw, lay it down, and tighten both clamp screws in turn: **1.5 N·m each for M6, 2 N·m each for M8**. This gives about 2500 N together.
7. Pull hard on the mount by hand, in all directions, before you put the telescope on it. Do this each time.
8. **Fit a safety cable:** a short steel cable from the mount to the cradle PB-B04, short enough to stop a fall at once and loose enough for the whole range. It is not drawn and not calculated. Check both clamp screws with the key before each night.

<img src="pictures/vixen-section.png" width="480" alt="Section across the bar: cradle, plate PB-B11, saddle, bar PB-B12 and mount flange">

### What it costs the base

| Calculated | Bolted on | Vixen |
|---|---|---|
| Height of the mount | – | **43 mm higher** along the RA axis |
| Stiffness | – | **19 to 29 % less** |
| Load on the azimuth ring, 10 kg and a gust | 29 N·m | 34 N·m |
| Same, 15 kg | 53 N·m | **58 N·m: the ring opens at 56** |
| Torque on the altitude wheel, 10 kg, 20° | 0.64 N·m | 0.69 N·m |
| Margin of the altitude motor, 10 kg, 20°, 1.0 A, motor of 1.5 A / 1.7 A | 1.28 / 1.13 | 1.19 / **1.05** |

- With a 1.7 A motor, set 1.1 A below about 35° of latitude, or open the arc brake.
- With the motor kit, the altitude belt is only 0.07 mm away from the space of the telescope at 65°. Never go beyond 65°.
- The strength of the jaws of a bought saddle is not known.
- **Losmandy:** a 76 mm bar needs three to four times less clamp force and is the better dovetail above 10 kg. It is calculated only, not drawn.

## Nut PB-B08 and pin PB-B07 from bar, without a lathe

The normal way is to order the azimuth nut PB-B08 and the cross pin PB-B07 from the shop: **about 66 EUR paid** for both. With a pillar drill and hand tools you can make them from two pieces of bar. No lathe is needed. **This saves about 30 EUR.** The rest of the base stays the same, and the hub PB-B06 still comes from the shop.

> [!WARNING]
> Nobody has made these two parts, printed the guides or tested them. They are calculated only. The screws in these two parts hold the telescope in place. If the level test below is not good, do not use the nut.

<img src="pictures/home-made.png" width="900" alt="Nine drawings: flat and marks on the hexagon bar, cross hole on the drill table, hole of the spring screw, shape of the nut with its sizes, emery paper in the V-way, level test, flat of the pin, hole of the pin, sizes of the pin">

**How the nut works.** Two faces of a hexagon bar make 120°, like the V-way of PB-B01. So the bar sits in the V-way on its corner. Emery paper makes the two lower faces slightly round, so that the nut can also turn a little.

### When not to do it

- You have only a drill held by hand. A pillar drill or a solid drill stand is a must.
- You want only one of the two parts. The parcel with the bar eats the saving: 12 EUR are left for the nut alone, 5 EUR for the pin alone, before any tool.
- You have never cut an M6 thread by hand, or you want to save time. This is slow, careful work.

> [!TIP]
> **Make the pin and two nuts up to step 6 before you order the other parts.** If they are good, leave PB-B07 and PB-B08 out of the order. If not, order them with the rest. A parcel of its own later costs about 56 EUR more. Only the emery paper and the level test need the real plate PB-B01.

### What to buy

| What | EUR | Notes |
|---|---|---|
| Brass hexagon bar, 22 mm across the flats, CuZn39Pb3, tolerance h11, 60 mm long | 7 | Enough for three tries |
| Stainless round bar 1.4305 (303), **14 mm h9**, 60 mm long | 3.5 | Enough for two tries |
| Shipping of both bars | 20 | Seen at Metall-Nord, Germany, in December 2026. Their page lists France. Nobody has asked them |
| Emery paper 120, 240 and 600, a 5.0 mm drill in cobalt steel, a spare M6x100 screw, filament | 6 | Assumed |
| **Sum** | **about 36** | against 66 from the shop |

The prices of the bars are estimates between the shortest and the longest piece of the shop.

**Tools:** pillar drill with a vice and a clamp, bench vice with soft jaws, hacksaw, flat file, a file 12 mm wide or less, drills 2.5, 3.3, 3.4, 5.0 and 6.5 mm, taps M3, M4 and M6 (for M6 also the finishing tap), square, caliper, dial gauge with a stand, 0.05 mm feeler gauge, a thick piece of glass.

### Print the guides

PETG or PLA, 5 walls, no support. The files lie the right way for the print.

<!-- zip: 4-options / home-made nut and pin -->
| Ref | Qty | Part | Material | What it does | Files |
|---|---|---|---|---|---|
| PB-B08 | 1 | Drill guide, home-made | PETG or PLA | For the nut. Goes on the end of the hexagon bar. Shows the place of both M6 holes | [STL](stl/PB-B08%20Drill%20guide,%20home-made.stl?raw=true), [STEP](step/PB-B08%20Drill%20guide,%20home-made.step?raw=true) |
| PB-B07 | 1 | Drill guide, home-made | PETG or PLA | For the pin. Holds the round bar for the file and for the drill | [STL](stl/PB-B07%20Drill%20guide,%20home-made.stl?raw=true), [STEP](step/PB-B07%20Drill%20guide,%20home-made.step?raw=true) |

**Useful for everybody,** for step 1 of [Work at home](build.md#work-at-home):

<!-- zip: 4-options / file plate for the ring washers -->
| Ref | Qty | Part | Material | What it does | Files |
|---|---|---|---|---|---|
| PB-H04 | 1 | File plate, home-made | PETG or PLA | Holds the four sawn flanges PB-H04, grey side down, while you file | [STL](stl/PB-H04%20File%20plate,%20home-made.stl?raw=true), [STEP](step/PB-H04%20File%20plate,%20home-made.step?raw=true) |

- **Printed holes come out small.** The drill holes are printed at 4.6 mm on purpose. Open them once with the 5.0 mm drill that will make the part. Open the M4 holes with 3.3 mm and cut the thread. A set screw M4x6 (PB-H21) holds the bar.
- If a bar does not go in, file the print. Do not use force.
- **A printed guide shows only the place of a hole.** It does not make the hole square: with its play, a drill can lean by 0.4 to 0.5°. The nut needs 0.25° or better. The table of the pillar drill gives that. So a bought drill bush is not needed.
- Brush the file plate clean before you lay the flanges in. A chip scratches the grey side.

### Before you drill

> [!CAUTION]
> - **Safety glasses. No gloves, no loose sleeves, no long hair near a turning drill.**
> - **Brass grabs the drill and pulls it down.** Take the sharp edge off both cutting lips of the drill with a fine stone. Go down slowly, about 1000 turns per minute, and use the depth stop.
> - **Clamp the part for every hole.** Never hold the small nut or the pin by hand.
> - Pull the plug before you turn the chuck by hand with a tap in it.
> - Stainless steel makes long, sharp chips: use a brush, never your fingers.
> - This brass contains lead. Do not blow the dust away, and wash your hands before you eat.

**Is the drill square to its table?** Put a straight 5 mm rod in the chuck and a square next to it, once from the front and once from the side. The gap must stay under 0.35 mm over 80 mm of height: this is 0.25°. If it is more, set the table first.

### Make the nut PB-B08

All heights are measured from the flat bottom. They are the same as on the drawing of PB-B08. The finished shape: [STEP](step/PB-B08%20Azimuth%20cross%20nut,%20home-made.step?raw=true).

1. **Flat and marks.** File one end of the bar square. Saw and file one corner down to a flat **13.7 mm wide** (13.5 to 13.9), about 25 mm long. Then mark the cross hole on a side face: **11.3 mm above the flat, 6.5 mm from the end**. The hole is 0.2 mm too high on purpose. The emery paper takes this off again in step 7.
2. **Cross hole M6.** Lay the bar with a **side face directly on the drill table**, over a hole of the table. No burr and no chip under it: 0.05 mm there tilt the hole by 0.2°. Push the guide on the end up to its stop and tighten its M4 screw lightly. Bring the drill into the guide, then clamp the bar. Start the hole, 1 mm deep, and compare it with your mark. Take the guide off. Drill 5.0 mm right through. Leave the bar clamped, put the M6 tap in the chuck, pull the plug and cut the thread by hand, at least 12 mm deep. A short hand tap does not reach through all 22 mm: the rest comes in step 4.
   - **First test:** wind PTFE tape round an M6x100 screw and turn it in. Put a square on the table next to it, once from the front and once from the side: 0.35 mm of gap over 80 mm at most. If it is more, saw this piece off and start again.
3. **Hole of the spring screw.** Bar in the vice, flat on top and level. Start the hole through the guide, take the guide off, then drill 5.0 mm, **6.5 mm deep and never deeper**: the cross thread is only 0.3 mm away. The 6.5 mm are without the tip of the drill. So touch the flat with the tip and set the depth stop 8.0 mm lower. Tap M6, at the end with the finishing tap. The screw PB-H22, cut to 12 mm, must go in 5 mm.
4. **Shape.** Saw the piece off at 13.5 mm and file the sawn end until **13.0 mm** are left. Saw 4.5 mm off each side, down to **4.2 mm above the flat**: the upper part is then 13 mm wide. File the top corner until the nut is **20.3 mm high**. Do not leave any of these sizes bigger: the cover PB-P07 and, at 65° of latitude, the altitude screw pass close to the nut. Then run the M6 tap right through the cross hole: only 13 mm are left now.
5. **Slit and pinch screw,** like step 3 of [Work at home](build.md#work-at-home), with two differences: there is no small flat to file, and **the pinch screw is an M3x12**. Cut the M3x16 to 12 mm in place of 10. Its head is on the south side. Mark the north side.
6. **Bevel.** File the lower **north** edge: 1 mm at the bottom, running out 4 mm higher. Without it, the nut touches the end of the V-way, and the level test is wrong.
7. **Round the two lower faces.** First file them lightly toward both ends: 0.5 mm off at the ends, nothing on the 3 mm in the middle. This is a slope of about 6°. Then lay emery paper 120 in the V-way of PB-B01, its back on the aluminium. Fold it down over the south end and tape it there. Put the nut on it, **about 5 mm south of its place**, its south face 2 mm from the south end of PB-B01. Farther north, the V-way ends in a cone. Turn the spare M6x100 into the nut, press the nut down and swing the screw **12° to each side**, 10 mm at 45 mm from the nut. Less is not enough. Go on with 240 and 600 until both faces shine over their full width.
8. **[Level test](#level-test-of-the-nut).** Go back to step 7 until it is good.
9. **Clean** the V-way and the nut: no grain of emery may stay. Draw on both sides of the V-way with a felt pen, put the nut in its place and turn it by 8° to each side. The two lines that it rubs clean must be at least 3 mm long, of 4.6 possible. Then clean again, and grease as in the main guide. Do not use the spare screw in the base: it has emery in its thread.

### Level test of the nut

**This test is a must.** It is also good for the nut from the shop.

1. Take the emery paper out and clean everything. Lay PB-B01 on a thick piece of glass or on the drill table. Put the nut in its place, its south face 7 mm from the south end of PB-B01. Pull it down from below with its washer, springs and screw, as in [step 11](build.md#steps-11-to-15-azimuth-screw-mount-first-test), but without thread lock.
2. Turn a straight, clean M6x100 through the nut, the same length on both sides. Close the pinch screw until you feel a light drag. With the pinch screw open, the play of the thread spoils the test.
3. Stand the dial gauge on the glass. Touch the top of the screw **45 mm to the left and 45 mm to the right** of the middle of the nut. The tip of the gauge falls between the threads: take the highest reading at each place. Turn the screw by half a turn, measure again and take the mean: so a bent screw does no harm. **Left and right must be the same within 0.2 mm.**
4. Next to the nut, measure with the caliper from the top of the screw down to PB-B01. Take off half of the measured diameter of the screw. **The middle of the screw must be 9.0 mm above PB-B01, ± 0.1.**

| You find | Do this |
|---|---|
| One side is higher | Back to the emery paper. Press on the **high** end of the screw while you swing. It takes little: 0.4 mm of difference is only 0.02 mm of brass |
| The middle is higher than 9.1 mm | Go on with the emery paper |
| The middle is lower than 8.9 mm | This nut is spoiled. Make a new one, and no shim under the old one |

### Make the pin PB-B07

The finished shape: [STEP](step/PB-B07%20Cross%20pin,%20home-made.step?raw=true). The drawing of PB-B07 forbids drawn bar. This bar is an exception, **only if you measure 13.96 to 14.00 mm** all round and along its length. A thinner bar has too much play in the cradle.

1. File one end square and break its edge, 0.5 mm. No burr.
2. **Flat.** Push the bar into the guide up to its stop. Hold it with a set screw M4x6 on 3 mm of copper wire. If the bar still has play in the print, wrap one layer of thin tape round it: it must not move under the drill. Put the guide in the vice, window on top. File in the window, right across the bar, until **12.5 mm** are left (± 0.1). The floor of the window stops the file, but the caliper decides.
3. **Hole M6.** Leave the bar in the guide. Turn the guide over: it stands on its two feet in the vice of the pillar drill. Drill 5.0 mm right through, about 600 turns per minute, with cutting oil. Press firmly and lift the drill often: stainless steel gets hard when the drill only rubs. Then open the hole of the guide to 6.5 mm, just down to the steel: without this, a short tap does not reach through. Tap M6 without moving the part, also with oil.
4. **Test.** Turn the clean M6x100 of the base in until its head sits on the flat. A 0.05 mm feeler gauge must not go under the head on any side. If it does, file the flat. A head that sits crooked by 0.5° bends the screw with about 330 MPa.
5. **Length.** Take the pin out and saw it to **27.5 mm**: 13 mm from the middle of the hole to the first end, 14.5 mm to the other. Break the edges, clean the thread. The pin must slide into the fork of the cradle by hand, without play that you can feel. **Grease it well:** dry stainless steel can seize in aluminium.

### If a try is spoiled

- **Nut:** saw the bad piece off and start again on the same bar. 60 mm are enough for three tries. The last piece is short: hold it in the vice, with its side face on a flat block.
- **Pin:** 60 mm are enough for two tries.
- **Never repair** a bad hole or a low nut with glue, solder, a shim or a thread insert. The screws in these two parts hold the telescope.
- Both bars used up: order PB-B07 and PB-B08 from the shop, if you can together with the other parts.

### What changes in the main guide

- The order has seven machined parts, not nine.
- Work at home: do step 3 for this nut, as written above. In step 4, the M3x16 is cut to 12 mm, not 10.
- Step 11 of the assembly: the head of the pinch screw is on the south side, the bevel on the north side.
- After a hard push from the side, look at the two contact lines of the nut and make a new one.
- Everything else stays the same: springs, forces, travel and care.

## Not checked

- No real tripod head and no real saddle was measured.
- The check for collisions used the base before its last small changes. None of them is near these parts (assumption).
- With the Vixen option at 65°, the base was not checked against the fuse box and the power plug of the Power kit, nor against the weight of the Counterweight kit.
- Home-made nut and pin: nobody has cut, drilled or printed anything. Not known: the real angle of the bar, how square your holes get, how long the emery work takes, and if the shop of the bars delivers to you.
- Fatigue, tolerances, real cables, and a real test: nothing of this was done.
