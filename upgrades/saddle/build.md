[Home](../../README.md) · [All upgrades](../README.md) · [Saddle kit](README.md) · [Buy](buy.md) · **Build** · [Use](use.md) · *[En français](build.fr.md)*

# Build the Saddle kit

Bench work, then about half a day on the mount (estimate), with a second person for the top plate. Read the [rules and tools](../rules.md) first. Add 0.5 mm card, a torque driver for 3 N·m, 12 V lamps on an XT60 plug: 35 and 90 W, or 30 W without the Power kit.

> [!CAUTION]
> **Never pull on a wire of the saddle, never push its tube sideways.** The shaft around it turns 100 times faster than the axis.

## 1. On the bench

**USB adapter still soldered to the old saddle, or Power kit already in the mount?** First do steps 13 to 18: you need the adapter and both halves of the XT30 here.

1. [Check the parts](buy.md#when-the-parts-arrive).
2. Solder [both boards](boards/README.md). `JP1` of the USB board stays open.
3. Fit the cable tube from the telescope side, open side of its rim towards the drawer: three M3x8, lightly. Centre it: 14.3 mm all round to the edge of the bore.
4. Solder 0.30 m of red and of black wire to the 12 V board, from below (0.35 m without the Power kit). Cut the tails on top: 1.1 mm at most at the XT60, 1.4 mm elsewhere.
5. Remove 20 mm of jacket from the USB cable. Pass it up through the tube and the shelf of the drawer. Solder it on top of the USB board, cut flush below.
6. 12 V board under the shelf, USB board on top: two M2x8, nuts on the USB board, **no washer**. The screws must touch neither +12 V nor the USB ground.
7. Pass the 12 V wires down the tube, with a loop at least 5 mm below the shelf. Tie the USB jacket, alone, under the shelf.
8. Lower the drawer into its pocket, lid off.
9. Slide 40 mm of braided sleeve over both 12 V wires, half inside the tube. Polyimide tape at its end.
10. Mark and cut these wires (table below). Heat-shrink on, solder the **male** XT30, its female half plugged in: **square end = +, red**.
11. USB adapter PCB09. Yours? Note which wire goes to which name, take a photo, then unsolder the old cable. Keep the old saddle with its cable: you need both to go back. If it is new, solder its pins on the face marked `H1`. `GND` must beep with the round pin at the end of the other face. If not, [repair it](../../hemy-v2.0/wiring.md#known-issues-of-the-boards). Solder the USB cable by the **names** on the adapter.
12. Do the checks below, then fit the lid: two M3x25, 0.3 N·m at most.

### The wires

Lengths from the free end of the cable tube. USB colours can differ: check them with the multimeter.

| Wire | From | To | Length |
|---|---|---|---|
| Red 16 AWG, **+** | 12 V board `W1` | male XT30, square end | **With the Power kit:** yellow mark at 43 mm, cut at **85 mm** (± 1). **Without:** 65 and **110 mm** |
| Black 16 AWG, **−** | `W2` | chamfered end | same |
| USB shield, bare | USB board `P1` | adapter `GND` | cut at **130 mm**, last 10 mm without jacket. Mark 44 mm from the end of the jacket |
| USB black, ground | `P2` | `GND` | same |
| USB green, D+ | `P3` | `D+` | same |
| USB white, D− | `P4` | `D-` | same |
| USB red, +5 V | `P5` | `V.USB` | same |
| **Without the Power kit:** 18 AWG, red and black | plug of `IN1`, **3 A fuse** on the + | **female** XT30, square end = + | reaches `IN1` with the top plate beside the mount |

## 2. Checks with the multimeter

Nothing connected. +5 V and ground swapped can destroy your computer.

| Between | Result |
|---|---|
| `P1` and `P2` with `GND`, `P3` with `D+`, `P4` with `D-`, `P5` with `V.USB` | beep |
| + of the XT30, + of the XT60, centre of both jacks | beep |
| − of the XT30, − of the XT60, outside of both jacks | beep |
| Any two of: + of the 12 V, − of the 12 V, +5 V, D+, D−, USB ground | **no beep** |
| Lid fitted: metal shell of the USB-C with `GND` | beep |
| Lead without the Power kit: + of the `IN1` plug with the square end, − with the chamfered end | beep |

## 3. On the mount

**[Power kit](../power/build.md) on the same day:** its [flange](../power/build.md#fit-the-flange), steps 13 to 35 here with its [fuse board](../power/build.md#tie-the-wires-and-push-the-cradle-in) at step 26, its [bottom plate](../power/build.md#fuses-vixen-plate-and-bottom-plate), step 37, the tests of both.

### Open the mount

13. Home position: saddle on top, groove parallel to the RA axis. Telescope off, supply and USB unplugged. Remove knobs, springs and clamps.
14. Lay the mount on the saddle side. Remove the bottom plate, then lateral plate A, beside the RA motor.
15. Cut the tie of the folded motor cables. Remove the two M4x6 of the top plate and the small M3x5 at the top of lateral plate B, **not the two M3x5 of the top plate**. Open it like a door, hinge on the saddle side, **6 cm at most**.
16. Mark the + of the plug of `IN1`. Unplug it, and the USB adapter from `U13`. Free the cable under the screw of the Teensy, put the screw back. Undo the yellow brake wires from `P3`, tape them to the RA motor. Cut the last ties. Rest the plate beside the mount, insulated.
17. Power kit already fitted: take out the [cradle of its fuse board](../power/use.md#take-the-cradle-out).

### Fit the saddle and do the card test

18. Lay the mount on lateral plate B. Unscrew the old saddle and keep it. Hold the `TRIAL` tube in the shaft, collar 2 mm from its end, and turn the large pulley by hand. If it rubs, a set screw stands out: correct it.
19. Pass the adapter, then the XT30, through the shaft. Set the saddle on the ring, groove parallel to the RA axis. **Note the side of the drawer:** it is your mark for home.
20. A screw head in one of the 12 holes? Turn the large pulley: five turns move the ring by one hole. **Never remove that screw.**
21. Fit 4 of the 12 M3x30 lightly. Every head must be marked **12.9**.
22. **Card test.** From inside, pass the card all round between tube and large pulley, in four positions.
23. **If it binds, do not run the motors.** Loosen the tube and slide 0.2 mm of paper under the tab opposite the side that touches (drawer side: under both side tabs), or fit the spare tube and repeat part 2.
24. Fit the 12 screws with threadlocker, in a cross pattern: **1.8 N·m**. Card test again.

### Lay the cables

25. Two 3.6 × 300 mm ties round the RA motor, one at mid height, one 5 to 7 mm lower, heads in the corner between bottom plate and lateral plate A. The USB cable goes down under both, loops, comes back up under both. Wrap the adapter in tape.
26. Follow the column of your mount.

| | With the Power kit | Without it |
|---|---|---|
| Fuse near the battery | 15 A | **5 A** |
| Fuse of the saddle | fit F1, **10 A** | **3 A,** on the lead |
| Fuse of the mount | F2, 5 A, **out until step 29** | none |
| 12 V wires | its guide ties them. Yellow mark on `SADDLE`, never on `INPUT` | tie the mark to the brass spacer of the brake nearest to the RA motor. Pass below the DEC motor, never between the motors |
| Brake wires, yellow | through the window of the cradle | 15 mm of soft sleeve at the brake, up between the motors, clear of the DEC pulley |
| XT30 | on the fuse board | flat behind the DEC motor, with the fuse, under polyimide tape |
| `IN1` | free until step 30 | lead plugged in, mount switched off. Insulate the cable of the old flange: supply on the jack of the main board |

> [!CAUTION]
> **The plug of `IN1` can go in backwards.** Pin 1, square pad, on the side of the bottom plate, is −. Pin 2 is +. It also fits `U13` and `H2`: 12 V there destroys the electronics. Check every time.

27. **First 12 V test,** adapter still in its tape:
    - [ ] Supply unplugged: + of the XT60 beeps neither with − nor with a brass spacer. Very short beep: normal.
    - [ ] Supply limited to 1 A: 12 V on the XT60, + on the square end, and on both jacks, + in the centre.
    - [ ] Limit at 5 A: the XT60 gives 3 A for 10 minutes (2.5 A without the Power kit). This proves the black wire: if it breaks, the thin USB wire carries the current and no fuse blows.

### Close the mount

28. **Unplug the supply.** Power kit: tape in front of the cradle. Adapter away from the pulley, turn DEC by hand from −180° to +180° and back. Unwrap the adapter: no beep between its pads and + of the XT60.
29. Fit the 11 mm spacer on the main board, in place of the screw next to the DEC motor terminal. Stick polyimide tape on this motor, facing the adapter. Power kit: fit F2 (with the IN1 plug board, only after step 30).
30. Top plate held open by 6 cm: tie the motor cables to the spacer, connect the yellow wires to `P3`, the plug to `IN1` (Power kit: lead clipped under the screw of the Teensy), the adapter to `U13` with its M3x6. Its hole must face the spacer.
31. Lay the slack flat above the RA motor, away from the DEC belt and the motor drivers. Close the plate gently, lateral plate B side first: its two M4x6 at **0.7 N·m**, [the others here](../../hemy-v2.0/assembly.md#the-28-screws-of-the-frame). Tie the motor cables again.

<img src="pictures/usb-loop.png" width="820" alt="The USB cable against the RA motor, from the side and from above: out of the DEC tube, under the two long ties, a loop at the bottom, under both ties again, then up to the adapter">

32. **USB loop.** Put the mark under the upper tie: **44 mm, 45 at most,** to the end of the jacket. All the slack goes into the loop. Tighten the upper tie, then the lower one.
33. Turn DEC by hand from −180° to +180°, 20 times: **more than 2 mm** between cable and pulley. Card test again: if it binds, a wire pulls, redo its tie. At least 1 mm between the upper tie and the end of the cable tube (and the Homing flag) over a full DEC turn. If not, press the cable flatter against the motor or lower the upper tie, then set the mark again. Finish at home, drawer on the side you noted.
34. [Check the cables](../rules.md#check-the-cables-before-you-close). Fit lateral plate A. It must close without pressing on the ties.
35. Grease the clamp holes, not the threads of the knobs. Fit clamps, springs, knobs.
36. Bottom plate: a strip of paper must slide between it and the wires.
37. **Stop plates,** for a Losmandy bar only: one at each end of the lower seat, two M5x16 each, threadlocker, 3 N·m (not calculated). For every bar, a **screw that stands out 3 to 8 mm under each end** meets the plate, or the end of the saddle. Without it, nothing stops the telescope.

## 4. Before the telescope

- [ ] Supply limited to 1 A, then 5 A. Start tracking: **you hear the RA brake release.** If not, check `P3`.
- [ ] For both USB sockets, set `HEMY_USB_FULL_SPEED` to `ON` and [flash](../../firmware/README.md) through the saddle.
- [ ] **One-hour test:** 7.5 A on the XT60, from a supply of 11 A (2.4 A without the Power kit). Connectors warm at most. Power kit: [measure its fuses](../power/build.md#before-the-telescope) too. Until then, 5 A in all.
- [ ] Full turn of DEC, knobs tight, then open by 8 mm: nothing touches.
- [ ] [Brake test](../../hemy-v2.0/assembly.md#step-18-test-the-brake-without-a-telescope) passed. DEC balanced again.
- [ ] Telescope held by hand: go slowly to each RA limit and all round DEC. 30 mm must stay free between camera and tripod.
