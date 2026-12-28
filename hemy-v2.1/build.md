# Build the sealed body

[All upgrades](../upgrades/README.md) · [Sealed body](README.md) · [Order](order.md) · **Build**

> [!CAUTION]
> **DO NOT ORDER AND DO NOT BUILD FROM THIS PAGE.** It still describes the first body, of the morning of 28 December 2026: 9 mm longer, a flange 26 thick, the parts SB-14 to SB-16 that no longer exist, and prices of these old parts.
> **HEMY v2.1 has replaced it.** Its STEP files and its drawings are in the folders [step](step) and [drawings](drawings); the two zips of the folder downloads are still the old ones. The order of the steps has changed too: with the case closed, no tool reaches the motor terminals and the GPS plug, and the DEC sensor bracket does not go in.
> This page will be written again. HEMY v2.1 is drawn and calculated only: nobody has built or tested it.

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.
>
> Nobody has followed these 37 steps yet. They come from the 3D model.

**The whole order in one line:** solder and test on the bench, close the ring, fit the two axes, plug, test, let it cure for a night, tighten again, close the doors.

<!-- same: supply-kits -->
**With the Power or the Saddle kit: 11 to 15 V only.** The sockets of the saddle give the voltage of your supply: 19 V would go into your camera.

> [!CAUTION]
> - **The supply stays unplugged until step 31.**
> - **Never a telescope or a counterweight on the mount when a door is off or not tightened.** Without its doors, the body is 6 to 9 times softer (calculated).
> - **The fuse box under the flange is not a handle.** Never lift or turn the mount by it.

| | What you do | Steps |
|---|---|---|
| A | [Bench: metal](#a-bench-metal) | 1 to 6 |
| B | [Bench: solder everything](#b-bench-solder-everything) | 7 to 14 |
| C | [The ring](#c-the-ring) | 15 to 21 |
| D | [The two axes, doors still off](#d-the-two-axes-doors-still-off) | 22 to 26 |
| E | [Plug, test, close](#e-plug-test-close) | 27 to 37, with a night of waiting |
| | [Open it later](#open-it-later), [rain and upkeep](#rain-and-upkeep) | |

**Words of this page.** The two doors have names: the door **-Y** is beside the RA motor, with the fuses and the strong plugs; the door **+Y** is beside the brake. **"Foot"** is the side of the Vixen plate. The codes A, B, C, S are parts of the mount v2.0, PW of the Power kit, SD of the Saddle kit.

**Where the figures come from:** torques and forces are calculated, clearances are read in the 3D model. A length marked "estimate" must be tried first with a scrap of wire.

## Tools and torques

The tools of [all the kits](../upgrades/rules.md#tools-for-any-work-inside-the-mount), a caliper of 200 mm, and **a second hex key of 2 mm with its short arm cut to 13 mm, only for the screw of the USB adapter.** The slot screws of the two motors take the ordinary key of 2 mm, arm of 16 mm, or a ball-end key.

| Screw | Where | Torque | On the thread |
|---|---|---|---|
| M4x12 button head, A2-70 | ring, 13 | 1.8 N·m | sealant that does not set |
| M4x12 button head | handle, 2 | 1.5 N·m | dry, sealing washer |
| M3x10 button head, A2-70 | doors, 16 each | **0.8 N·m** | **a trace of grease** |
| M3x30, class **12.9** | saddle 12, flange 12 | 1.8 N·m, as in the kits | threadlocker, a trace of sealant under the heads |
| M3x35 cut to 32, with a washer S02 | slots of the motors 2, brake 2 | 0.8 N·m | medium threadlocker, sealant on the tip |
| M3x5 | main board, 2 | 0.5 N·m | dry |
| M3x8 with a washer | GPS window, 4 | 0.25 N·m | dry |
| M3x10 with a washer | GPS bracket B03, 2. Cradle SB-17, 2 | 0.25 N·m | dry |
| M3x4 | fuse board, 2 | 0.1 N·m, key between two fingers | dry |
| M3x6 countersunk | tube PW-02, 6 | 0.3 N·m | dry |
| M3x8 countersunk; M3x16 with a washer S02; M3x25 | cover SB-13, 2, and tube SB-18, 3; fuse box, 1; drawer, 2 | 0.3 N·m at most | dry: threadlocker attacks ASA |

## A. Bench: metal

The motors, the reducers and the brake go together as in the [guide of the mount](../hemy-v2.0/assembly.md#ra-axis), steps 1 to 5 and 7 to 9, with SB-01 in place of A01 and SB-02 in place of A02. No corner cubes. What changes is here.

1. **Cut four screws M3x35 to 32 mm** (31.5 to 32.5). They go in from the inside: washer and head inside, tip in the M3 thread of SB-01 or SB-02, no nut. The tip then stops 0.5 mm under the outside face.
2. **RA module on SB-01.** Seven M3x30 as on the mount, heads bedded in sealant.
   - Brake: open the unit (three upper M3x10). Fit its lower half on the reducer with two of the cut screws, straight driver from above. Then close it, with the belt round its pulley.
   - Motor: put the third cut screw, with its washer, in the short slot of A08 **before** you screw the motor on A08.
   - Tension the belt. **Put the two long ties (3.6 × 300 mm) round the RA motor now,** 5 to 7 mm apart, the upper one at mid height. Close them by a few teeth only.
3. **DEC module on SB-02.** Nine M3x30, and the last cut screw in the short slot. Tension the belt.
4. A little sealant over the four tips, outside, wiped level. No plug in the shafts: the two cable tubes pass there.
5. **SB-01:** the vent M12 × 1.5 from below, then the two drains M6. Their tube stands 5 mm out, its outside end cut at 45°, with a mesh of 1 mm or coarser: a fine one holds the water back. Or close them with two M6x8 and sealing washers.
6. **SB-03:** the GPS antenna C17 on its bracket B03, two M3x10 with washers. Then the O-ring 38 × 2, the window SB-09 and its four M3x8 with washers. Then the handle: two M4x12 from inside, a sealing washer under each head.

## B. Bench: solder everything

No soldering in the mount, only plugs. Slide the heat-shrink on before each joint. **Glue-lined for every joint outside the body** (XT60, F3, drawer): water can creep along the strands inside a wire.

7. **Short leads on the main board PCB01:** 4-pin plugs for the two motors, 2 pins for the brake, a small coaxial plug for the GPS. Leave out the cell ML1220. Varnish the board.
8. **Fuse board.** Build it as in the [Power kit](../upgrades/power/boards/README.md). Then solder its three leads, tails of 2.1 mm at most at the back:

   | Pads | Wire | Cut (estimate) | Ends on |
   |---|---|---|---|
   | `IN` | 16 AWG | 80 mm | **male MR30**, marked `INPUT`, white tape |
   | `SADDLE` | 16 AWG | 80 mm | **female XT30**, marked `SADDLE`, yellow tape |
   | `IN1`, to the mount | 18 AWG | 170 mm | **Micro-Fit plug, 2 ways,** the half with the sockets, marked `MOUNT` |

   Test the board [as in the kit](../upgrades/power/build.md#check-the-fuse-board-without-f1-and-f2), without F1 and F2: 13 V, 0.5 A, then the supply reversed: no current.
9. **Cradle SB-17.** Varnish the back of the board first: a drop can fall from the GPS window, and the four holes in the floor let it out. Two square nuts from below. The board goes in tilted, its front edge under the three lips, then two M3x4. The leads leave over the low wall, on the side of the pillar. F1 = 10 A, saddle. F2 = 5 A, mount. Both names are on its edge. **Leave the two fuses out for now.**
10. **Cradle under SB-03.** First the insulating sheet, 42 × 38.5 mm, taped under the bracket B03. Then the cradle, fuses toward the door -Y: **two M3x10, each with a washer.** Without the washer the tip touches the end of the thread. The left screw goes in straight from below, through the hollow of the pillar.
11. **Rear plate SB-04.**
    - The USB-C lead, 0.2 m or less, in the hole under the USB-C socket of the board.
    - The push button, **only on the + of the mount:** `MOUNT` plug (the half with the pins), button, bent plug 5.5 × 2.1. 18 AWG wire, 90 mm each (estimate). The − goes straight through. The two capacitors, 100 µF and 10 µF, sit at the `MOUNT` plug, before the button.
    - The Wi-Fi socket: O-ring 6 × 1 in the cone, flat washer, nut. Self-fusing tape over the thread of the antenna.
    - Insulating film on the floor of the pocket. The board on its three posts: **two M3x5, and the spacer C23 on the post near the door +Y,** for the USB adapter. The stud of C23 goes 4.4 mm into a thread of 4.5: if it stops before the board is held, shorten it by 0.5 mm.
    - The bent 12 V plug in DC1, the bent USB-C plug, the Wi-Fi lead. **The switch PS1 stays on ON. IN1 stays empty, with tape on it:** it is joined to DC1 on the board, so its pins are live.
12. **Flange SB-11: tube, then wires.** Work with the foot side up.
    - A thin coat of varnish or neutral silicone on the foot of PW-02, because printed nylon is slightly porous. Let it dry. Then a film of sealant under it, and six M3x6 from the reducer side. It fits in one position only.
    - Fuse box SB-14 under the plate. Make the small board of F3 [as in the Power kit](../upgrades/power/build.md#flange-and-inlet-fuse), with its two red wires: **`IN` 42 mm, never longer,** and `OUT` 0.28 m. In the box, `IN` is the deep hole, near the outside wall: its wire goes straight back between the block and that wall. The `OUT` wire passes over the block. Black wire: 0.26 m (estimate). Solder them to the XT60, **square end = +**, turned toward the centre.
    - Lower the XT60 and the small board together, from the foot side. The wires go in the groove, through the well of 12.6 mm and up the tube.
    - Lid SB-15: **one M3x16 on a washer S02.** Without the washer, the screw could stop before it holds. Try it by hand first. Do not fit the cover yet.
    - Braided sleeve, 20 mm in the tube and 20 mm outside. Cut both wires **85 mm from the end of the tube.** Solder the **female MR30,** + on the contact that stands alone, marked `INPUT`.
    - Multimeter, without F3: no beep between + and −, none from the + of the XT60 to the + of `INPUT`, none to bare metal.
    - **RA cork:** 10 mm of foam rod, slit for the wires, pushed from below into the foot of the tube. Then neutral silicone over it, **until it stands 6.5 mm above the bottom of the wire groove,** which is 5.5 mm below the foot face. No water then stays on the cork when the axis is tilted. No silicone may pass to the reducer side: the shaft turns there.
    - Cover SB-13, two countersunk M3x8. Its tongue closes the groove. Nothing may press on the wires. Then F3 = 15 A, and the blue cap SB-16, its M2x12 not tight.
    - Push an XT60 plug in and out five times: the inlet must not move.
13. **Drawer of the saddle, with its tube SB-18.** Two 16 AWG wires on the 12 V board first, then the USB cable on the USB board, through the tube and the drawer. Tie the wires in the drawer as in the [Saddle kit](../upgrades/saddle/build.md#tube-boards-and-drawer), steps 9 to 13.
    - Lay tube and drawer in SB-10 to set the lengths. 12 V wires: cut **85 mm** past the end of the tube, sleeve, **male XT30** marked `SADDLE`. USB cable: from **150 mm** past the tube (estimate), then the [adapter PCB09](../upgrades/saddle/build.md#usb-cable-and-adapter), with the checks of that page.
    - Close the cut end of the USB jacket with a dab of neutral silicone. Varnish the two boards, not their contacts.
    - Take tube, drawer and cables out of the saddle again, in one piece.
14. **Try all the plugs with no supply.** `INPUT` (MR30), `SADDLE` (XT30) and `MOUNT` (Micro-Fit) must not go into one another, either way round.

## C. The ring

15. A dry trial first. No burr round the recesses of the ring screws. Then degrease. Do not break the edges of the joints near the four corners.
16. A thin film of the sealant that does not set on the two ends of SB-01 and SB-03. None on the side faces, where the doors sit. A little on the thread and under the head of each ring screw.
17. SB-01 into the lower step of SB-02: four M4x12, finger tight.
18. **SB-03, with the cradle and the fuse board under it, straight down** on its step: three M4x12. Hold the three leads toward the door -Y.
19. SB-04 last, with its board, straight along the DEC axis: six M4x12, finger tight.
20. **Square the ring.** Lay it on a flat surface, on one side. Measure the two outside diagonals with the 200 mm caliper, jaws on the chamfers, near both sides: **182.0 mm each** (calculated). Push on the longer one until they are equal within 0.1 mm. Tighten the 13 screws in a cross, then measure again.
21. Wipe the sealant off the two side faces. Put a small dab where the O-ring will cross each of the four joints, level with the metal.

## D. The two axes, doors still off

22. **Flange.** V-ring V-80A on its collar, against the shoulder, lip toward the case. Silicone grease on the lip and in the small gap behind it. A film of sealant on the bolted face. Pass `INPUT`, then the tube, through the RA shaft. Twelve M3x30: with the inlet complete, you can still reach them all from below.
23. **Saddle SB-10 alone.** V-ring the same way, film of sealant on the bolted face, twelve M3x30. Look through the holes first: each must show an empty thread, never the head of a recessed screw.
24. **Tube, drawer and cables, from above.** The first try is dry, without silicone.
    - Pass the USB adapter, then the XT30, through the DEC shaft. Lower the tube and the drawer. Three countersunk M3x8, the same gap all round.
    - **Card test, on both axes:** a strip of 0.5 mm card between each tube and its large pulley, in four positions of the pulley. **Do not run a motor if it does not pass.**
    - Once only: a thin coat of varnish or silicone on the foot of SB-18, left to dry. It is part of the seal.
    - Lift the tube a little. **A bead of 2 mm of neutral silicone on the end of the reducer, 20 mm from the axis, not nearer the shaft.** Thin grease under the foot of the tube, so that it comes off again. Lower it and tighten the three M3x8. The small dam of SB-18 keeps the silicone away from the shaft.
    - **DEC cork,** from above, with the cables at their final place: 10 mm of foam rod, slit for the three cables, then 7 mm of neutral silicone.
    - Lid SD-06, two M3x25.
25. Clamps A10, springs, knobs. **Knobs of 28 mm at most:** they pass about 2.9 mm from the arm of the cable tie (calculated). With 32 mm, only 0.94 mm would stay, knobs open and RA far outside its usual limits. The stop plates SD-02 are for a Losmandy bar only.
    - **The safety cord has no hole here,** because it would open behind the seal. Tie it to an M5 eye screw in one of the four accessory threads, 12 mm deep.
26. Turn each axis by hand first: no jerks. **String test:** a string wound on the V-ring, 91 mm across, should pull at 6.6 N at most (calculated). More friction would disturb the tracking on RA.

## E. Plug, test, close

27. **By the door -Y: `SADDLE` first, then `INPUT`,** because `SADDLE` stands behind. Both stand on end against the side of the RA motor.
28. **By the door +Y:** the two motors, the brake, the GPS, `MOUNT`. Tie `MOUNT` beside the brake.
29. The USB cable of the saddle goes under the two long ties, makes one loop, then the adapter PCB09 goes on U13 and on the spacer C23: M3x6, with the key cut to 13. Tighten the two long ties: they hold `INPUT`, `SADDLE` and the USB cable. **No wire toward the pulleys, except the two pairs on their way to the tubes.**
30. **Turn DEC, then RA, by hand over the whole range.** The `SADDLE` pair bends tightly where it leaves its tube: the two wires one above the other, sleeve on. Do the [check of the cables](../upgrades/rules.md#check-the-cables-before-you-close).
31. **First power, nothing on the mount.** F1 and F2 out, 13 V limited to 0.5 A on the XT60. Then F2 and the push button: the board starts. Then F1: check + and − at the sockets of the drawer. Then both motors.
32. **Earth.** Anodising insulates. Scrape it under the head of one inside screw of the handle, and put a ring terminal there. Under 1 ohm to each plate.
33. **Leave the body open for a night.** The silicone cures with the moisture of the air, and its vapour must go out.
34. **The next day, tighten the 13 ring screws again,** same torque: as the joints settle, a short screw loses much of its pull. Measure the diagonals again.
35. **Two doors SB-05,** each with its O-ring. Silicone grease on the O-ring only: the metal faces stay dry and clean. Sixteen M3x10 each, in a cross, in two rounds. Under 1 ohm to each door. **Tighten the 32 screws again the next day,** before any telescope.
36. Vixen plate: four M5x12, threadlocker, 4 N·m. **A longer screw may go in 9 mm at most: the threads are blind.**
    - **Cable of the XT60:** one tie, **3.6 mm wide at most,** through the two holes of the arm of SB-11. Strap on top, **head under the arm or on its side,** the opposite of the Power kit: only 3.5 mm is free above the arm, under the vent. The cable then goes down.
37. Set the [firmware options](../upgrades/rules.md#firmware-options) of the Power and Saddle kits, do the [brake test](../hemy-v2.0/assembly.md#step-18-test-the-brake-without-a-telescope), then the one-hour test.

### The one-hour test

Doors closed, insulating sheet in place, both motors on. Probes on the fuse board, on F1, on the `INPUT` plug, in the air beside the board, on the wall, and in the air outside.

1. 2 A at the saddle, then 3.5, 5 and 7.5 A. Note the temperatures every 5 minutes, until they rise by less than 1 °C in 10 minutes. The body is heavy: it can take two hours.
2. **Stop at 60 °C on the fuse board, or at 80 °C on the holder of F3.**
3. Keep the **rise above the outside air** for each current. Outside air + rise must stay below 60 °C. Add 8 to 9 °C for the sun (calculated).

> [!WARNING]
> **Until this test, at the saddle: 5 A at night, 3.5 A in the sun up to about 20 °C outside, 2 A above** (calculated). By the same calculation, 7.5 A would put the fuse board at 60 to 75 °C in a night at 15 °C.

## Open it later

Telescope off, supply unplugged.

| To do | Take off or unplug |
|---|---|
| Change F1 or F2 | door -Y. **Hold the board with a finger while you pull the fuse** |
| Change F3 | nothing: the blue cap under the flange, XT60 unplugged first |
| Tension the RA belt | door -Y. Push the wires aside |
| Tension the DEC belt | both doors |
| Cradle SB-17 | door -Y: `INPUT` and `SADDLE`. Door +Y: `MOUNT`. Two screws, 4.5 mm down, then straight out |
| Rear plate with its board | both doors; the two motors, the brake, the GPS, `MOUNT` and the adapter PCB09. **`INPUT` and `SADDLE` stay.** Then its six ring screws. To close: new film of sealant, diagonals, second tightening |
| Drawer and tube SB-18 | `SADDLE` and PCB09, then the lid and three M3x8. Cut round the DEC cork with a thin blade. The greased foot should let go of the silicone (never tried) |
| Flange | `INPUT`, by the door -Y. The MR30 goes through the shaft |
| V-ring of DEC or RA | saddle or flange off |
| RA motor | door -Y; the two long ties, `INPUT` and `SADDLE`; **then the cradle SB-17:** only 6 mm are free above the motor, it needs 9. Two M3x16 out, motor 9 mm up, then out |
| DEC motor | both doors, `MOUNT` aside. 9 mm along its shaft, then out by the door +Y |
| Brake | DEC motor out, three upper M3x10, belt loose, upper half 9 mm up and out by the door +Y |

- The ways out of the motors and of the brake were checked in the 3D model, without the wires.
- After any work on the RA belt, do the [brake test](../hemy-v2.0/assembly.md#step-18-test-the-brake-without-a-telescope) again.
- Three screws have little room at the end of their thread: M3x16 of the fuse box (0.6 mm), M3x8 of its cover (0.3), spacer C23 (0.1). Try each one by hand before the final assembly.

## Rain and upkeep

- **When it rains:** DEC axis level, drawer down, its sockets empty with their caps on, 12 V off. **Never park with RA near 180°.**
- **A mount that always stays tilted** (option): one hole of 4 mm in the 3 mm floor of SB-04 lets the last few millilitres out, 37 mm to the +Y side of the middle and 16 mm above the bottom edge. Check it with the real button and lead first.
- **First month:** open a door once and look for drops. A mist on the walls is normal, drops mean a leak.
- **Twice a year:** lips of the V-rings, vent, the two corks, the inlet cover.
- **Once a year:** wax or grease on the heads of the outside screws, floor dry, drains open.
- After a knock, or a hard push on the counterweight bar, look at the four joints of the ring for water.

**Before you say that it keeps the rain out,** test it: soap on the joints and a little air pressure through the vent hole, drains closed for this test. Then a shower of 5 minutes in each position, upright and tilted, with weighed dry paper inside. It should weigh the same after.

**A saddle without drawer and without any cable:** SB-12 in place of SB-18, with the same bead of silicone and the same three M3x8. No cork.

[Tell us](https://github.com/polvinc/HEMY/issues) which step was not clear.
