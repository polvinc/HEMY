# Build the Saddle kit

[All upgrades](../README.md) · [Saddle kit](README.md) · [Order](order.md) · **Build** · [Use](use.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

Do the parts of this page in order. You need everything of the [order page](order.md) on your table first.

| | What you do | Steps |
|---|---|---|
| 1 | [Check the parts when they arrive](#check-the-parts-when-they-arrive) | 1 to 9 |
| 2 | [Prepare the saddle on the bench](#prepare-the-saddle-on-the-bench) | 1 to 28 |
| 3 | [Fit it on the mount](#fit-it-on-the-mount): about half a day, with a second person. Then the [stop plates](#stop-plates) | 1 to 40 |
| 4 | [Set the firmware](#firmware), if you want both USB sockets | - |
| 5 | [Check before you put a telescope on it](#check-before-you-put-a-telescope-on-it) | a list to tick: the first part at step 23 on the mount, the rest at the end |

<!-- same: supply-kits -->
**With the Power or the Saddle kit: 11 to 15 V only.** The sockets of the saddle give the voltage of your supply: 19 V would go into your camera.

> [!CAUTION]
> **Never pull on a wire or a cable of the saddle, above all with the motors running.** Never push the tube sideways. The shaft around it turns 100 times faster than the axis.

## Tools

Those of [all the kits](../rules.md#tools-for-any-work-inside-the-mount), and:

- a 2.5 mm hex bit for the torque driver, and hex keys of 2 mm (tube, lid) and 3 mm (stop plates);
- a caliper, a 1.8 mm and a 2.0 mm drill, a small file;
- a 4 mm spanner for the M2 nuts, a 5.5 mm spanner for the C23 spacer, and some grease;
- a torque driver or wrench that covers 3 N·m, for the stop plates;
- small cutters, a wire stripper, a small lamp, and a small flat screwdriver, its handle 20 mm thick at most, for terminal P3 of the brake;
- for the tests, a 12 V load with a male XT60 plug: an adjustable electronic load, or 12 V lamps, about 35 W for 3 A (30 W for 2.5 A without the Power kit) and about 90 W for 7.5 A;
- with the Power kit, a thermometer that can measure a small part (infrared or with a probe), and a 12 V supply that gives at least 11 A.

## Check the parts when they arrive

**Saddle**

1. Measure the three bores: 45.10 to 45.15 mm for the large one, 23.10 to 23.15 mm for those of the clamps.
2. Slide each clamp into its bore, without its spring. It must run freely over its whole travel. If it jams, the bore is too low or too small: send the saddle back with its [drawing](drawings/SD-01%20Saddle.pdf).
3. Look into the round pocket, from the telescope side. Between the 12 plain holes, there must be **3 small M3 threaded holes**. If one is missing, send the saddle back.
4. Turn each screw into its hole by hand: 3 M3x8 in the round pocket, 2 M3x25 in the pocket of the drawer, 4 M5x16 at the two ends of the lower seat. None may need force.
5. Feel the edges of the cable channel and of the central bore with a finger. None may be sharp. If one is, round it with a fine file, 0.3 to 0.8 mm.

**Each cable tube**

6. Measure the outside diameter at the free end: **16.2 to 16.5 mm**. Above 16.5 mm, sand it.
7. Try the two notches of the free end with the smooth shank of two drills. **The 1.8 mm one must go in, the 2.0 mm one must not.** Too narrow: file it. Too wide: do not use this tube.
8. Measure the depth of the notches: **3.3 to 3.5 mm, flat bottom**. Not deep enough: file it flat. Too deep: do not use this tube.
9. Remove all the powder and every burr from the notches: the wires twist there each time DEC turns.

## Prepare the saddle on the bench

**Part 1, on your table: steps 1 to 28.**

**Some parts that you need here may still be in the mount.** Take them out first, with the steps of [Fit it on the mount](#fit-it-on-the-mount):

- **the female XT30 of the Power kit,** which you need in step 18, is on the fuse board. If this kit is already in the mount, do steps 1 to 8 and put the cradle on the bench;
- **your male XT30** may be on the old saddle. Do steps 1 to 10, then unsolder it;
- **your USB adapter,** if you reuse it, is soldered to the cable of the old saddle. Do steps 1 to 10, note the colours, unsolder it and clean its four holes. With a new adapter, you keep the old harness whole: this is easier if you go back to v2.0.

### Tube, boards and drawer

1. Blow the chips out of the two M6 threads of the knobs, at the bottom of the clamp bores. There are no steel inserts: the knobs go straight into the aluminium, as on the v2.0 saddle.
2. Turn each knob in by hand over its full length. It must not stop on the way.
3. Put the cable tube in **from the top of the saddle**, the telescope side. The open side of its raised rim faces the pocket of the drawer, and its three tabs lie on the floor of the round pocket. Start the three countersunk M3x8 screws.
4. Centre the tube: the same small gap all round its foot, in the 45.1 mm bore. Check it from below: **14.3 mm** all round between the tube and the edge of this bore. Tighten the three screws lightly, one after the other. Do not force them.
5. Option: push the two M2 brass inserts, from the front, into the two small holes beside the USB opening of the drawer.
6. Assemble both boards as explained in [their page](boards/README.md).
7. Cut 0.30 m of 16 AWG wire of each colour, or 0.35 m without the Power kit. Strip one end of each by 3 mm. Solder them to the 12 V board: **red on W1 (+)**, **black on W2 (−)**. The wires come in from below and are soldered on top.
8. Cut the plastic pegs and all the solder tails on top as short as the [notes of the board](boards/saddle12v/saddle12v-netlist.md#assembly-by-hand) say. Do it now: later, the shelf of the drawer hides these joints.
9. Remove about 20 mm of jacket at the end of the USB cable. Pass this end up through the tube, then its wires, stripped at the tip, up through the opening at the back of the shelf of the drawer. Solder them on top of the USB board, from the front to the back:

   | Pad | Signal | Wire |
   |---|---|---|
   | P1 | Shield | bare drain wire of the cable. If there is none, solder a short insulated 28 AWG wire to the braid: twisted, the braid is too thick for the hole |
   | P2 | Ground | black |
   | P3 | D+ | green |
   | P4 | D− | white |
   | P5 | +5 V | red |

   Cut the ends flush under the board: only 0.5 mm is free there.

   > **Caution.**
   > Check the colours of your cable with a multimeter: some cables do not follow the standard.

10. Put the 12 V board under the shelf of the drawer and the USB board on top. Two M2x8 screws hold both, with the nuts on the USB board. **Use no washer**, and check with a multimeter that the screws touch neither +12 V nor the USB ground.
11. Pass the two 12 V wires down through the tube.
12. Tie the jacket of the USB cable, **alone**, tight under the shelf, with a zip tie 2.5 mm wide. Pass this tie through the **two small slots at the back of the shelf**.
13. Let the two 12 V wires pass below it in a loop, **at least 5 mm under the shelf**. Link them to the USB jacket with a second zip tie, left **loose**. Pulled tight against the shelf, they would pull on their solder joints.
14. Lower the drawer into its pocket, **from the top of the saddle**: its two columns stand on the floor of the pocket. Leave its lid off.

### 12 V wires

15. Pull both wires straight, gently: the loop under the shelf must stay.
16. Cut 40 mm of braided sleeve. Slide it over both wires together, half of it inside the tube: it must cover them from **20 mm before to 20 mm after the end of the tube**. Hold its outer end on the wires with a turn of polyimide tape, so that it cannot slide. Do not put the USB cable in it. This sleeve is compulsory with the Homing kit, and advised without it.
17. Put a strip of **yellow tape** round both wires, 3 mm wide, then cut both wires to the same length. Measure from the end of the tube:

    | | Middle of the tape | Cut |
    |---|---|---|
    | **With the Power kit** | **43 mm** (42 to 44) | **85 mm** (84 to 86) |
    | **Without the Power kit** | **65 mm** | **110 mm** |

    The stripped ends are included in the cut. These lengths matter. Too short, the wires do not reach their tie. Too long, they come near the pulleys or press on the bottom plate. If you fit the Power kit later, move the tape to 43 mm and cut the wires again.
18. Slide a piece of heat-shrink tubing onto each wire. Strip the ends to the depth of the solder cups. Solder the **male** XT30: **the square end is +, red; the chamfered end is −, black.** If your connector has marks, they must agree. Keep the female half plugged in while you solder: it holds the contacts straight.
19. Insulate each joint with the tubing. Mark the connector `SADDLE`, on yellow tape.

### USB cable and adapter

> **These steps and lengths are for the PCB09 adapter only.** With the link board, follow [its page](link-board.md#usb-cable) instead of steps 20 to 25, then go on with step 26. In step 28, measure on contact 4 of the GH plug instead of `GND`. With PCB09, `JP1` of the USB board must be **open**.

20. Cut the USB cable **130 mm past the end of the tube**. Strip the last **10 mm**.
21. Put a strip of tape round the jacket, its middle **44 mm** from the end of the jacket.
22. New adapter: solder the 2 × 2 pin header on the face marked `H1`.
23. Check the ground of the adapter. The `GND` pad must beep with pin 3 on the other face: the round one, at the end of the board. If it does not, repair the adapter before you go on, as in the [wiring diagram](../wiring/README.md).
24. Solder the USB cable to the adapter:

    | Signal | Wire | Name on the adapter |
    |---|---|---|
    | Ground, and shield | black, drain wire or braid | `GND` |
    | D+ | green | `D+` |
    | D− | white | `D-` |
    | +5 V | red | `V.USB` |

    Follow the **names** on the adapter, not the pin numbers: they are not the same as those of U13.

### Checks with the multimeter

Nothing is connected. The lid of the drawer is still off: you see the pads of the USB board from above.

25. These must beep, one to one: P1 and P2 with `GND`, P3 with `D+`, P4 with `D-`, P5 with `V.USB`. **Do not skip this check:** if +5 V and ground are swapped, you can destroy the USB port of your computer or the main board.
26. The + and the − of the XT30 must **not** beep: this is the short-circuit test. These must **not** beep either, in any combination: +12 V, +5 V, D+, D− and USB ground. Last, the − of the 12 V must not beep with the USB ground: here, the two grounds are separate.
27. These must beep: XT30 + with the + of the XT60 and with the centre of both jacks; XT30 − with the − of the XT60 and with the sleeve of both jacks.
28. Put the lid on the drawer, its engraved scale up. Fit the two M3x25 screws: they go through the lid and the drawer, into the saddle. Stop as soon as they resist (0.3 N·m at most). The metal shell of the USB-C socket must beep with `GND` of the adapter.

## Fit it on the mount

**Part 2, on the mount: steps 1 to 40.** Follow the [rules for every kit](../rules.md#rules-for-every-kit). Time: about half a day (estimate). You need a second person to open and close the top plate.

**The Power and Saddle kits on the same day** (also as a [list of links](../same-day.md)):

- have the [supply cable](../power/build.md#supply-cable) of the Power kit ready: you need it at step 23;
- do steps 1 to 14 of [Build the Power kit](../power/build.md#fit-it-on-the-mount), in its part on the mount;
- do steps 1 to 37 of this page, without step 8. Step 21 sends you to the page of the Power kit for the cradle, which goes in only once;
- lay the mount on the saddle side again, opening upwards, then take the tape off the cradle. Go on with [Build the Power kit](../power/build.md#fuses-vixen-plate-and-bottom-plate) from its step 47. Do not forget the **insulating sheet**. Then do its [firmware](../power/build.md#firmware) setting and its [checks](../power/build.md#check-before-you-put-a-telescope-on-it), until the bottom plate is closed. This replaces steps 38 to 40 of this page;
- finish the checks of both kits. What is in both is done once.

### Open the mount

1. Check that the mount is in its home position: saddle on top, its groove parallel to the RA axis. Telescope off, supply unplugged.
2. Remove the knobs, their washers, the springs and the clamps. Keep them.
3. Lay the mount on the saddle side, on something soft, opening upwards. Remove the bottom plate A06: 2 M4x6 and 2 M3x5.
4. Remove lateral plate A, the one on the side of the RA motor: 3 M4x6 and the small M3x5 screw at its top corner (M3x6 on some mounts). You need this opening for the card test and for the USB cable. The main board could also catch on this plate when the top plate moves.
5. **First cut the tie round the folded motor cables, above the RA motor,** if there is one: otherwise these cables pull on their terminals when the plate opens. Then remove the 2 M4x6 of the top plate A05 and the small M3x5 screw at the top corner of lateral plate B. **Leave the 2 M3x5 of the top plate:** they hold the two small cubes, which must come up with it. Also leave the screws of the board and of the handle.
6. **If the mount already has the new saddle, first cut the two long ties of its USB cable,** round the RA motor: above them, the cable has no slack. Without the Power kit, also unstick the slack of the lead to IN1, behind the DEC motor. Then open the top plate **like a door with its hinge on the saddle side**. Its edge on that side stays about 5 mm from its place. Its edge on the side of the opening moves out by **6 cm, no more**, less if a wire goes tight. A second person holds it there. This position is calculated, nobody has tried it.
7. In this order:
    - if there is a USB adapter, remove its screw and unplug it from U13. With the [link board](link-board.md), unplug its USB plug (J2) and both sensor plugs first;
    - if a cable is held under the screw of the Teensy (the lead to IN1 of the Power kit, or often the harness of the old saddle), take this screw out, free the cable, then put the screw back. Hold the Teensy flat with a finger: without its screw, it can lift;
    - if a plug is still on IN1, mark its + side and unplug it;
    - unscrew the two yellow brake wires from P3, on the brake driver. The screwdriver comes from the opening, above the RA motor;
    - cut the tie that holds the motor cables to the spacer of the adapter and, if there is one, the thin tie of the brake wires, between the two motors;
    - rest the top plate, open, beside the mount, on something that does not conduct. Do not pull on the motor cables. If the cable of the Wi-Fi antenna is loose, tie it now: rule 10 of the [rules for every kit](../rules.md#rules-for-every-kit).
8. **If the Power kit is already in the mount,** take the cradle of the fuse board out: do steps 3 to 5 of [Take the cradle out](../power/use.md#take-the-cradle-out), in the pages of the Power kit.
9. **With or without the Power kit,** stick the two yellow brake wires to the RA motor with a piece of tape: they point towards the large DEC pulley, which you are going to turn by hand. **Without this kit,** first fit their sleeve, if they have none yet, as in the first three points of step 20 of [Build the Power kit](../power/build.md#tie-the-wires-and-push-the-cradle-in).

### Take the old saddle off

10. **Turn the mount and lay it on lateral plate B,** on something soft: the saddle is then on the side. Each time you turn the mount, move the top plate along with it, without pulling on the motor cables: a second person helps. The mount stays like this up to step 20. Remove the M3x30 screws of the old saddle (2.5 mm key) and take it out with its cables. Keep all of it, with its 2-pin plug: you need it to [go back to v2.0](use.md#go-back-to-v20).
11. Slide the `TRIAL` tube into the DEC shaft, from the saddle side. Hold its collar **2 mm away from the end of the shaft**, in the middle of the shaft, and turn the large pulley by hand. Nothing must rub. This trial only finds a set screw of the pulley that sticks out: correct it first. Take the trial tube out.

### Fit the saddle and do the card test

12. Pass the USB adapter, then the XT30, through the shaft. Bring the saddle onto the ring, with its groove parallel to the RA axis. The drawer can face one side or the other: note which one, it is your mark for the home position. Do not push the tube sideways.
13. Look through the **12 holes**: each one must show an empty thread. The saddle fits every 90° only. If you see the head of a recessed screw in a hole, turn the large pulley by hand: five turns move the ring by one hole. **Never remove that screw.**
14. Look at the heads of your 12 M3x30 screws: each must be marked **12.9**. Never tighten another class to 1.8 N·m.
15. Fit **4 of the 12 screws**, spread round the ring, **without threadlocker**. Tighten them lightly, in a cross pattern.
16. **Card test, compulsory.** From inside the mount, slide a strip of **0.5 mm card** between the tube and the large pulley, all round the tube. Turn the pulley by a quarter turn and do it again, in four positions. The gap should be 1.3 mm, but small errors that add up can use all of it. Only this test shows it.
17. If the card does not pass everywhere, **do not run the motors**:
    - note which side of the tube touches. **The saddle stays on the mount:** you reach the three screws of the tube from the telescope side;
    - loosen these three screws. Slide a paper shim, 0.2 mm thick, under the tab that is **opposite the side that touches**: the end of the tube moves away from that side by about 0.3 mm (calculated). There is no tab on the side of the drawer: in its place, put a shim under each of the two side tabs. You can also sand the tube a little on the side that touches;
    - tighten the three screws again and do step 16 again;
    - if the card still does not pass, fit the spare tube. Lift the lid, the drawer and the tube out of the saddle together, and draw the cables up out of the shaft. Slide the first tube off the cables, **past the XT30 first, then past the adapter**. By calculation, the adapter passes alone if it is **9.8 mm high at most**, pins included. Beside the 12 V wires, only 8.2 mm would pass. If it is higher, unsolder it first. Put the spare tube on in the reverse order. Pass the adapter, then the XT30, through the shaft again. Screw the tube on and centre it as in steps 3 and 4 of the bench, put the drawer and its lid back, then do step 16 again. If you unsoldered a wire, do the [checks with the multimeter](#checks-with-the-multimeter) again.
18. When the card passes, start the 12 screws by hand. Take them out one by one, add threadlocker, put them back. Tighten in a cross pattern to **1.8 N·m**. Mark each head with paint. **Do the card test again.**

### Lay the USB cable under its two ties

19. Pass **two** 3.6 × 300 mm zip ties round the body of the RA motor, below the DEC motor. Here, "upper" means on the side of the top plate:
    - **the upper tie** goes at mid height of the motor: its middle is 19 mm below the top face of the motor. Up to 22 mm is fine, but never higher than mid height;
    - **the lower tie** goes 5 to 7 mm lower, middle to middle: 1.5 to 3.5 mm are left between the two;
    - put their heads one below the other, in the corner between the bottom plate and lateral plate A. There is no room anywhere else;
    - they hold only the USB cable: leave out the yellow brake wires, taped in step 9, and, with the Homing kit, the cable of the RA sensor;
    - close them by a few teeth only. With the Power kit, do it before the cradle goes in: afterwards, you no longer can.

    If one of the two breaks, the other still holds the cable, but less well: the cable can then touch the DEC pulley. **Always fit both.**
20. Wrap the USB adapter in insulating tape: it stays unplugged until the 12 V checks are done. Lay the cable against the RA motor, on the side of the DEC pulley. It goes under both ties, down, makes one loop at the bottom, and comes back up under both ties. The part that comes back up is the nearest to lateral plate A: about 10 mm from the place of this plate. The other one is about 25 mm further. You will set the loop and tighten these ties in steps 32 and 33.

### Connect the 12 V

> [!CAUTION]
> **The plug of IN1 has no key.** With the Power kit, its bare pins are live as soon as F2 is in place and the supply connected. Pin 1 of IN1, with the square pad, on the side of the bottom plate, is ground. Pin 2 is +. The board is marked + and − above IN1. Check the plug with a multimeter every time, with the supply unplugged. It also fits U13 (USB) and H2 (under the Wi-Fi module): never put it there, 12 V would go into the Teensy or the Wi-Fi module.

**IN1 takes only one plug.** Without the Power kit, if a cable from the old base flange already uses IN1, unplug it and insulate its end. Then plug the supply into the DC jack of the main board. How the old base flange was wired is not documented.

21. **With the Power kit:**
    - on the fuse board, fit F1, a **10 A** fuse, in place of the 3 A one if there is one. **F2 stays out until step 28:** if it is in place, take it out;
    - if this kit was already in the mount, thread two new ties B and C in the wire guard, as in bench step 41 of Build the Power kit;
    - do steps 17 to 38 of [Build the Power kit](../power/build.md#tie-the-wires-and-push-the-cradle-in). At its step 20, take the tape off the brake wires. The pair with the yellow tape goes on `SADDLE`, never on `INPUT`;
    - stop there: the plug of IN1 and the brake wires stay unconnected until step 29.
22. **Without the Power kit:**
    - make a lead in 18 AWG wire with the 2-pin plug of IN1, the **3 A** in-line fuse on the red + wire, close to this plug, and the **female** XT30. Make it just long enough to be plugged in with the top plate open beside the mount. On the XT30, **the square end is +**;
    - check this lead with the multimeter, fuse in place: a beep between the + pin of the plug and the square end, a beep between the − pin and the chamfered end, **no beep between + and −**;
    - at the yellow tape, tie the pair with a 2.5 × 100 mm zip tie to the front brass spacer of the brake, above the belt. Of the two brake spacers just behind the bottom plate, it is **the one nearest to the RA motor**. This leaves 65 mm of free wire. If the tape does not reach it without pulling, it is not the right spacer;
    - lead the pair below the DEC motor, along the RA motor. Do not go between the two motors: there are only 2 mm;
    - measure the depth behind the DEC motor, up to the inside of the bottom plate: 12 mm expected, 11 mm with a 40 mm motor. If you measure from the edge of lateral plate B, subtract the thickness of the bottom plate, 2 mm: this plate rests lower. Nothing that you put there may be thicker than this depth less 1 mm;
    - join the XT30. Lay it flat there with the fuse holder, and **stick both to the back of the motor with polyimide tape**: otherwise they can slide down to the RA belt;
    - plug the lead into IN1.
23. Do the first part of the [checks](#check-before-you-put-a-telescope-on-it): "Mount still open". **Then unplug the supply.**

### Plug the USB adapter in and close the top

24. Supply unplugged:
    - **with the Power kit, first hold the cradle:** the bottom plate, the only part that holds it, is off. Stretch a strip of adhesive tape in front of the two legs of the cradle, low down, away from the fuses. Lateral plate A is off too, so the tape goes from the outside of lateral plate B to the RA motor. Between the leg and this motor, it runs against the flange wires: double it there with another piece, sticky side to sticky side. Leave it there until you close the bottom plate;
    - lay the mount on lateral plate B again, with the saddle past the edge of the table: it must turn freely. Hold the USB adapter and its cable away from the large DEC pulley. Turn DEC by hand, slowly, from −180° to +180°, then back to home;
    - **take the insulating tape off the adapter.** Check again that the + of the XT60 outlet does not beep with any of the four pads of the adapter.
25. If the 11 mm spacer is already on the main board, go to step 27. If not, take out the M3x6 screw of the corner of this board, next to the terminal of the DEC motor. Bring the top plate close to the mount, without pulling on the cables. Plug the adapter into U13, with its hole over this corner, and measure the gap between the two boards: 11.2 mm expected. Unplug it.
26. Fit the **11 mm spacer** (C23) in place of the screw. If your gap is different, take a spacer of the right length.
27. Stick polyimide tape on the DEC motor, where it faces the adapter: by calculation, only 0.1 mm is left there.
28. With the Power kit, fit F2: 5 A.
29. A second person holds the top plate **open like a door by 6 cm**, as in step 6, until the end of step 30. If a wire or a cable goes tight, close the door a little: never pull on it. In this order:
    - tie the motor cables to the spacer again, the head of the tie away from the DEC motor;
    - screw the two yellow brake wires back to P3, either way round. With the Power kit, they pass through the window of the cradle. Without it, first take off the tape of step 9 and lead them up between the two motors, side by side, with no loop on the side of the DEC pulley. Hold them there with a thin tie;
    - with the Power kit, take the tape off the IN1 plug, then do steps 42 and 43 of [Build the Power kit](../power/build.md#close-the-top): check the +, plug it in, lay the capacitor, hold the lead in its clip. With the [IN1 plug board](../power/in1-plug.md#in-the-mount), follow its page.
30. Plug the adapter into U13 and fix it on its spacer with the M3x6 screw. If its hole does not face the spacer, the adapter is the wrong way round: take it out.
31. Close the top plate as in step 45 of [Build the Power kit](../power/build.md#close-the-top), with or without that kit: it says where the slack of the wires goes, which edge must arrive first, and how to tie the motor cables. Here, the small M3x5 of lateral plate B is against the table: first fit the 2 M4x6, then lay the mount on the saddle side for a moment to fit this screw. Then go back onto lateral plate B. **Without the Power kit,** first fold the slack of the IN1 lead flat behind the DEC motor, and stick it there with polyimide tape too. If the adapter touches the DEC motor, do not force it: unplug it and file its edge next to the screw hole, by **0.2 mm at most**.

### Set the USB loop

<img src="pictures/usb-loop.png" width="820" alt="Two views of the USB cable against the RA motor: it leaves the DEC tube, passes under the two long ties, makes a loop at the bottom, passes under both ties again and goes up to the adapter">

32. (PCB09. With the link board, use the lengths of [its page](link-board.md#in-the-mount).) First set the cable under the **upper tie**. With your fingertips, slide it until its tape is under this tie, on the part that goes up to the adapter. Pull neither on the tube nor on the adapter. From the upper tie to the end of the jacket: **44 mm, 45 mm at most, never less than 44**. At 46 mm, sometimes only 1.2 mm is left to the DEC pulley (calculated). Above this tie there is no slack. All the slack goes into the loop at the bottom, about 52 mm of cable. Between the tube and this tie, about 24 mm.
33. Tighten the ties one after the other, without crushing the jacket:
    - tighten **the upper tie** and cut its end;
    - then close **the lower tie** on the cable where it already lies, and cut its end. Do not straighten the cable and do not pull on it: its two legs lean by a few millimetres towards lateral plate A, this is normal.
34. With the Power kit, check that the tape of step 24 still holds the cradle. Turn DEC by hand from −180° to +180°, slowly, 20 times, and watch the loop. More than **2 mm** must stay between the cable and the large DEC pulley, everywhere. If less is left, make both long ties again with new ones: step 35 says how, with and without the Power kit. With the Homing kit, the cable passes about 1 mm from the hub of the flag: this hub turns with the tube. **Finish in the home position:** the groove parallel to the RA axis, and the drawer on the same side as before the test. At −180° or +180°, the saddle looks well placed, but the drawer is on the other side and the wires are twisted by half a turn.
35. Pass the 0.5 mm card once more between the DEC tube and the large pulley, wherever you can reach, now that the wires are tied. **If it binds, do not run the motors:** the 12 V wires or the USB cable pull the tube. **With the flags of the Homing kit,** the card no longer goes in: do the check by eye of step 19 of [Build the Homing kit](../homing/build.md#both-axes).
    - **With the Power kit,** once the cradle is in place, you can make neither tie B nor the two long ties again. Do steps 2 to 6, then 12 to 14, of [Take the drawer out](use.md#take-the-drawer-out-with-the-power-kit): they free the wires, then tie them again without pulling, and end with this test.
    - **Without this kit,** cut the tie that pulls, make it again without pulling, and repeat the test. For the USB cable, cut both long ties, pass two new ones as in step 19, then go on from step 32.

### Close the mount

36. Do the [check of the cables](../rules.md#check-the-cables-before-you-close). Then put lateral plate A back: 3 M4x6 and its small M3x5 screw. If yours is an M3x6, check that its head sits flat. Check that the frame is square before you tighten.
37. Put a little grease in the clamp holes. **Keep it off the threads of the knobs:** a greasy thread pulls much harder for the same effort. Put the clamps, springs, washers and knobs back. Knobs under 28 mm are best.
38. Lay the mount on the saddle side, opening upwards. **With the Power kit:**
    - take the tape off the cradle;
    - both spacers of the cradle must be on the table, not in the mount;
    - F2 and IN1 are connected again. Supply still unplugged, do the multimeter checks "Before any power" of [Build the Power kit](../power/build.md#check-before-you-put-a-telescope-on-it) once more, this time with F2.
39. Lay a strip of paper on the turns of the wires and offer up the bottom plate. **Without the Power kit,** lay it on the XT30 and the fuse holder, behind the DEC motor. The paper must still slide. If not, bend back the wire or move the part that presses.
40. Fit the bottom plate: 2 M4x6 and 2 M3x5. Then do the rest of the [checks](#check-before-you-put-a-telescope-on-it).

**If you keep the v2.0 base flange and use its power jack:** the knobs now sweep lower. Use a right-angle power plug and tie the supply cable within 55 mm of the RA axis.

### Stop plates

They hold the telescope if both knobs loosen, but only with a **screw that stands out by 3 to 8 mm under each end of your telescope bar**.

- **Losmandy bar:** fit both plates **inside the lower seat, the one for Vixen bars**, one at each end of the saddle. Each has two countersunk M5x16 screws (3 mm key), with threadlocker, tightened to 3 N·m: this value is not calculated for this place. Their top stays 0.5 mm below the bar. The screw under the bar meets the plate.
- **Vixen bar:** remove the plates: the bar lies in this seat. The screw under the bar meets the end of the saddle.

## Firmware

With a saddle harness plugged in, the USB socket of the main board stops working. Setting `HEMY_USB_FULL_SPEED` to `ON` should make both sockets usable: this is calculated, not tried on a mount. Read the [USB section of the wiring guide](../../hemy-v2.0/wiring.md#usb) first. **One computer at a time, on either socket.** With the [link board](link-board.md), leave this option `OFF`: both sockets work, and the main board has priority.

USB does not power the board, so you need the 12 V supply to flash. Do the 12 V [checks](#check-before-you-put-a-telescope-on-it) before that. To flash with the harness plugged in, use the saddle socket.

## Check before you put a telescope on it

**Mount still open, USB adapter still unplugged from U13.** With the Power kit, F2 is out and IN1 unplugged. Without it, leave the switch of the mount off. As soon as the supply is connected, the boards are live: keep tools, sleeves and fingers away.

- [ ] **Supply unplugged, nothing plugged into the saddle.** Multimeter on the XT60 of the saddle: no beep that lasts between its + and its −, nor between its + and bare metal of the mount (a brass spacer). A very short beep is normal: capacitors charge. If the beep lasts, do not power anything and look for the short circuit. **With the Power kit,** also do the checks "Before any power" of [Build the Power kit](../power/build.md#check-before-you-put-a-telescope-on-it), except on F2, which is still out
- [ ] Supply cable fused close to the battery: 15 A with the Power kit, **5 A without it**
- [ ] First power-up on a 12 V supply limited to 1 A
- [ ] 12 V and polarity correct on the XT60 and on both jacks
- [ ] Raise the limit of the supply to 5 A. The XT60 supplies 3 A for 10 minutes (2.5 A without the Power kit, because of its 3 A fuse): this proves that the thick ground wire is good. If that wire breaks, the whole current returns through the thin USB ground wire, which would overheat, and no fuse would blow

**Unplug the supply, then finish the assembly from [step 24](#plug-the-usb-adapter-in-and-close-the-top).** The next checks are done with the mount closed.

- [ ] Supply limited to 1 A at first, then to 5 A. Set the date, the time and your location, or wait for the GPS, then start tracking. **You must hear the RA brake release:** you have disconnected its wires. If you do not, do not move RA: unplug the supply and check the two wires on P3
- [ ] Computer on the main socket only: less than 0.8 V on the saddle USB-C
- [ ] Each USB socket alone, for one hour, with DEC moving
- [ ] Full announced current for one hour: connectors warm at most. **With the Power kit**, this saddle brings F3 and the fuse board to their highest current. Measure both, even if you did it with the old saddle: the [checks of the Power kit](../power/build.md#check-before-you-put-a-telescope-on-it) say how, and give the limits
- [ ] Full DEC turn, knobs tight, then open by 8 mm: nothing touches
- [ ] All 12 screws marked, clamps move freely, screw fitted under each end of the telescope bar
- [ ] DEC balanced: the seat is 2 mm further out than before
- [ ] [Brake test](../../hemy-v2.0/assembly.md#step-18-test-the-brake-without-a-telescope) done, RA holds at least 67 N in both directions, and telescope within [the table of weights](../../hemy-v2.0/order/README.md#how-much-it-can-carry)
- [ ] First time with the telescope: tube held by hand at power-up. The RA brake opens for about 1.5 s, and DEC has no brake
- [ ] With the telescope, the camera and the cables, tube held by hand: move slowly to each RA limit and turn DEC through its whole range. Keep 30 mm between the camera and the tripod. If there is less, reduce the meridian limits from 60 to 30 minutes (`:SXE9,30#` and `:SXEA,30#`). Never set them above 60 minutes (15°). Also do the last line of the [final checklist](../../hemy-v2.0/assembly.md#final-checklist), about the room around the RA axis

All good? Read [Use the Saddle kit](use.md) before the first night.
