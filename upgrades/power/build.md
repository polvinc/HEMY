[Home](../../README.md) · [All upgrades](../README.md) · [Power kit](README.md) · [Buy](buy.md) · **Build** · [Use](use.md) · *[En français](build.fr.md)*

# Build the Power kit

First the bench, then 3 hours or more on the mount (estimate), two people for the top plate. Read the [rules](../rules.md) first.

> [!CAUTION]
> **Never pull on a wire, never push the cable tube sideways.** The shaft around it turns 100 times faster than the axis.

## The wires

Red is +. "Tube" is the end of the cable tube. Tape and cut: to 1 mm. Plugs: see the [wiring page](../wiring/README.md). F0 to F3: the [four fuses](../rules.md#which-fuses-which-current). On the main board: `IN1` 12 V, `P3` brake, `U13` USB.

| Wire | From | To | Length |
|---|---|---|---|
| Red 16 AWG | XT60 of the flange, **square end** | small board `IN` | **42 mm,** 44 at most: no fuse of the mount protects it |
| Red 16 AWG | small board `OUT` | **female** MR30, contact standing alone | 0.26 m, then white tape 40 mm from the tube, cut at **85 mm** |
| Black 16 AWG | XT60, chamfered end | same MR30, other end. Middle empty | 0.24 m, then the same |
| Pair 16 AWG | fuse board `IN` | **male** MR30, same contacts | **107 mm** |
| Pair 16 AWG | fuse board `SADDLE` | **female** XT30, + square end | **92 mm** |
| Pair 18 AWG | fuse board `IN1` | 2-pin plug | **100 mm** |
| 12 V pair | new saddle | **male** XT30 | yellow tape 43 mm from the tube, cut at **85 mm** |
| | v2.0 saddle | **male** XT30 | yellow tape 47 mm from the DEC pulley, cut at **90 mm** |
| Pair 14 AWG | battery, + through fuse F0 | **female** XT60, + square end | 1.5 m at most, F0 within 20 cm of the battery |

## On the bench

### Flange and inlet fuse

<img src="pictures/inlet-fuse.png" width="520" alt="The red flange with the yellow XT60 in its slot, the open fuse box, and the cable tube">

1. Flange: six M3 threads in the recess, and an M5x12 goes by hand through each M5 thread. End of the tube: 15.8 to 16.1 mm wide, no burrs.
2. Small board: solder the two red wires, then the fuse holder, [how](boards/inlet-fuse/netlist.md#how-to-solder-it).
3. Put the fuse box flat on the lug of the flange, its spout in the notch.
4. Solder the XT60: red in line with the pin, black along its side.
5. Lower the XT60 and the small board together, **+ towards the centre of the flange**. Ears in the slot, wires in the spout.
6. Lay the long wires in the groove. Fit the roof (M3x20) and the cover (two M3x8). **Never longer screws, no threadlocker.** 0.3 N·m at most.
7. Pass the wires through the tube. Lay its plate flat, no wire under it. Six M3x6, crosswise, 0.3 N·m.
8. Slide 40 mm of braided sleeve over both wires, half inside the tube. Tape its outer end.
9. Mark, cut and solder the MR30. Write `INPUT` on it.
10. Without F3, no beep: + of the XT60 with + of `INPUT`, + with −, any contact with a thread of the flange. Fit F3, **15 A, never more**: + beeps with +.
11. Fit the blue cap (M2x12, not tight). Close it 20 times. No click left? Fit the spare.

### Fuse board

12. Try the empty cradle in the mount, on the brass spacers of the brake. File where it is tight.
13. Solder the parts: [how](boards/fuse/netlist.md#how-to-solder-it). **Turned round, the Pololu module protects nothing:** light must show through `LIGHT HOLE`.
14. Solder the three pairs: rounded pad +, square pad −. Both capacitors go on the 2-pin plug, **striped leg on −:** reversed, it can burst.
15. Cut the tails at the back: 2.1 mm at most, **1.5 mm** with cradle 11.
16. Fit the board: two square nuts, two M3x4, **never longer**, two fingers on the key. Cradle 12: foam dots behind it. Cradle 11: thin washers under the heads and, behind it, **the second insulating sheet, 45 × 39.5 mm, compulsory.**
17. Screw the wire guard on (two M3x8). Close tie A, thread ties B and C ([table](#tie-the-wires-and-push-the-cradle-in)).

### Check the fuse board, without F1 and F2

Parts towards you, fuse holders at the bottom.

| Test | Good |
|---|---|
| + and − of each pair | no beep, except a short one on `IN1` |
| `IN` + and right-hand contact of F1 | **not 0 Ω:** 0 means module turned round |
| 13 V on `IN`, limited to 0.5 A | 13 V on the right-hand contacts, less than 5 mA |
| 13 V reversed | no current, no voltage |
| Left-hand contact of F1, of F2 | beeps with + of `SADDLE`, of the 2-pin plug |

**Never put an XT30 on `INPUT`:** joined to `SADDLE`, it would bypass fuse F1.

## On the mount

**With the Saddle kit, on the same day:** steps 18 to 24 here, [13 to 25 of the saddle](../saddle/build.md#3-on-the-mount), 29 to 34 here, 26 to 35 of the saddle: F1 goes in at its step 26, F2 at its step 29, or after step 30 with the IN1 plug board. Then 39 to 44 here, and the stop plates, step 37 of the saddle.

### Fit the flange

18. Home position, telescope off, supply unplugged. Before you remove the Vixen plate, look: at home, it should point from the bottom plate to the saddle. If yours lies across, it will turn by 90° with the new flange: check your tripod clamp. Remove the Vixen plate and the bottom plate. An M5x12 must stand out of the Vixen plate by 6.5 to 10 mm: otherwise, stop.
19. Mark the + of the plug on `IN1`, then unplug it. Remove the 12 M3x30 and the old flange. Check the six M4x10 under main frame A, **1.0 N·m**: the fuse box will hide one. Old flange with a 12 V jack (PCB08)? Note where its two wires go on the main board, disconnect them there, and pull them out of the shaft with the flange.
20. Hold the spare tube in the shaft, its plate 2 mm from the end. Turn the large pulley by hand. If it rubs, a set screw stands out: correct it.
21. Tie a string to the wires, not to the plug, and lift them through the axis with the flange. **The fuse box is on the side of the saddle.**
22. Look through the 12 holes. A screw head shows? Turn the large pulley: five turns move the ring by one hole. **Never remove that screw.** Fit 4 M3x30 marked **12.9**, lightly.
23. **Card test, compulsory.** Pass 0.5 mm card between tube and large pulley, all round, every quarter turn. **If it binds, do not run the motors:** centre the tube, or fit the spare.
24. Fit all 12 with threadlocker, crosswise, **1.8 N·m**. Mark the heads. Card test again. Turn RA back home.

### Prepare the wires inside the mount

25. Lay the mount on the saddle side. Remove lateral plate A. Cut the tie of the folded motor cables, and those of a new saddle.
26. Remove the two M4x6 of the top plate, **not its two M3x5**, and the small M3x5 at the top of lateral plate B. Open the top plate like a door, hinge on the saddle side, **6 cm at most**.
27. Unplug `U13`. Free the cable under the Teensy screw. Undo the yellow brake wires from `P3`. Cut the last motor cable tie. Rest the plate beside the mount, insulated.
28. v2.0 saddle: find the + (it beeps with the centre of the jack), cut off the plug and the old fuse, **slide a braided sleeve through the whole shaft:** these wires rub on the pulley (calculated). Fit the XT30. New saddle: remove its lead with the 3 A fuse, shorten its wires (table), pass its [two long ties](../saddle/build.md#lay-the-cables).

### Tie the wires and push the cradle in

<img src="pictures/wire-guard-ties.png" width="760" alt="The cradle and the wires from two sides: the connectors under the guard, the ties in green, the large pulley below">

*Red: flange. Dark blue: saddle. Orange, light blue: fuse board. Yellow: brake.*

| Tie | Slot of the guard | Holds |
|---|---|---|
| A | 2 | wires of `IN` and `SADDLE`, tight |
| B, long | 3 | all eight wires, tight, head down |
| C, long | 4 | both joined connectors, 1 mm loose, **head up: the belt turns below** |
| D | brass spacer of the RA motor | the two flange wires |

29. Slide 15 mm of soft sleeve over the brake wires, up to the brake, without hot air. Pass them through the window of the cradle.
30. Cradle 35 mm from its place at most: pass the wires of both tubes through tie B, **never on the side of the brake**. Join `INPUT` to `INPUT`, `SADDLE` to `SADDLE`. Wrap `INPUT` in polyimide tape.
31. Push the cradle against the two 10 mm spacers ([picture](pictures/cradle-spacers.png)). Bring both tapes to slot 3, without pulling. Close tie B.
32. Lay `INPUT` flat on the side of the RA motor, `SADDLE` on its narrow edge. Bend the `IN` leads up by 30° at their cap. Close tie C.
33. Take both spacers out, push the cradle in gently. Close tie D. Tie the brake wires to the leg of the cradle.
34. Card test again. A strip 1 mm thick must pass between connectors and large pulley. Every wire stays 3 mm from pulleys and belts.

### Close the top

> [!CAUTION]
> **The plug of `IN1` can go in backwards.** Pin 1, square pad, bottom plate side: −. Pin 2: +. Multimeter each time: reversed, it can destroy the main board. Never in `U13` or `H2`.

35. Top plate held open by 6 cm: tie the motor cables to the spacer of the USB adapter, screw the yellow wires into `P3`, plug `IN1` in. Clip its lead under the Teensy screw (M3x6).
36. No beep between the USB adapter and + of the saddle outlet? Plug it into `U13`.
37. Lay the slack flat between the RA motor and the Teensy. Close the top plate, lateral plate B side first. M4x6: **0.7 N·m**. Tie the folded motor cables.
38. [Check the cables](../rules.md#check-the-cables-before-you-close), then fit lateral plate A.

### Fuses, Vixen plate and bottom plate

39. F1: **3 A with the v2.0 saddle, never more. 10 A only with the new one.** F2: 5 A. Put a cap on the jack of the main board: it is live.
40. Vixen plate: four **M5x12, never longer**, threadlocker, **4 N·m**. They carry the whole mount. **With the Polar Base:** no Vixen plate. First pass the tie of the supply cable through both holes of the cable arm, in the groove under the arm. Then fit the tilt plate as in [step 18 of its guide](../../polar-base/build.md#18-the-tilt-plate-on-the-mount), all eight screws.
41. RA home, wires not twisted: **draw a line across flange and frame**, your mark for [every night](use.md#every-night).
42. Insulating sheet inside the bottom plate, 7 mm from the top edge, 1.5 mm from the lateral plate B edge. Write F1 and F2 beside it.
43. A strip of paper must slide between wires and plate. **Both spacers must be on the table.** Leave the plate off.
44. Tie the supply cable to the arm: the XT60 has no lock. The tripod clamp must stay below the top of the Vixen plate.

## Before the telescope

**Supply unplugged, nothing on the saddle**

- [ ] + and − of the XT60: no beep.
- [ ] − of the XT60 with F1, then F2: no lasting beep.
- [ ] Brass spacer with + of the XT60, F1, F2: no beep.

**Power on, bottom plate off,** cradle held with tape, hands away

- [ ] Supply cable: 11 to 15 V, + on the square end.
- [ ] Limit 1 A: 12 V on the saddle outlet, right polarity.
- [ ] `HEMY_KIT_POWER` on `ON`, then [flash](../../firmware/README.md). [Meridian limits](../../firmware/settings.md#limits): 60 minutes at most, they protect the wires.
- [ ] Unplug, fix the mount upright by its Vixen plate, or on the Polar Base. Power on, limit 5 A, set the [date and time](../../firmware/settings.md#date-time-and-place), start tracking: **you hear the RA brake release.** If not, do not move RA: check `P3`.
- [ ] Both axes over their whole range, twice: nothing rubs. RA stops by itself before half a turn.

**Home, supply unplugged, tape off, paper test again, bottom plate closed**

- [ ] **One hour** at 7.5 A on the new saddle, 2.4 A on the v2.0 one. Unplug and measure at once: **80 °C at most on the holder of F3, 60 °C on the fuse board.** Hotter: use less current.
- [ ] The saddle, knobs open by 8 mm, passes everywhere.
- [ ] [Brake test](../../hemy-v2.0/assembly.md#step-18-test-the-brake-without-a-telescope) passed. Then the telescope, held by hand, slowly to each limit: 30 mm free between camera and tripod.
