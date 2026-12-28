# Build the Power kit

[All upgrades](../README.md) · [Power kit](README.md) · [Order](order.md) · **Build** · [Use](use.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

<!-- same: supply-kits -->
**With the Power or the Saddle kit: 11 to 15 V only.** The sockets of the saddle give the voltage of your supply: 19 V would go into your camera.

| | Steps | You end with |
|---|---|---|
| **Bench** | [Check the parts](#check-the-parts-you-receive) | parts that fit |
| | [1 to 28](#flange-and-inlet-fuse) | the flange, with its tube, fuse F3 and its `INPUT` plug |
| | [29 to 41](#fuse-board) | the fuse board in its cradle, its wires tied |
| | [42 to 46](#check-the-fuse-board-without-f1-and-f2) | a fuse board tested at 13 V, 0.5 A |
| **Mount** | [1 to 14](#fit-the-flange) | the new flange on the mount |
| | [15 and 16](#prepare-the-wires-inside-the-mount) | the top plate open, the saddle wires ready |
| | [17 to 38](#tie-the-wires-and-push-the-cradle-in) | the wires tied, the cradle in its place |
| | [39 to 46](#close-the-top) | the top closed |
| | [47 to 54](#fuses-vixen-plate-and-bottom-plate) | fuses and Vixen plate fitted, bottom plate still off |
| **Then** | [Supply cable](#supply-cable), [firmware](#firmware), [checks](#check-before-you-put-a-telescope-on-it) | a mount ready for its telescope |

**Some steps change with your parts.** Mark them before you start:

| If you have | Read with care |
|---|---|
| the cradle engraved **11** | bench 29, 35 to 38 |
| the [IN1 plug board](in1-plug.md) | bench 32, 34 and 46, mount 42 and 43. Its page adds one check with power |
| the new saddle, already fitted | bench 30, mount 5, 15, 16, 46 and 47 |
| the v2.0 saddle | mount 15, 16 and 47 |
| the Homing kit | bench 17, mount 23, 37, 40 and 45 |

**The four fuses:** F0 is on the supply cable, F3 behind the inlet. F1 (saddle) and F2 (mount) are on the fuse board.

Every wire, with its pins, is on the [wiring diagram](../wiring/README.md). There is also a [PDF to print](../wiring/wiring-diagram.pdf).

## Prepare the parts on the bench

### Check the parts you receive

**Flange,** while it is still bare:

- Look at the bottom of the round recess: there must be **6 small threaded holes, M3**, and the 8 M5 threads, which go right through. If one is missing, the flange does not match the drawing: send it back to the workshop.
- Turn a clean M5x12 screw by hand, without force, into each of the four M5 holes in line, from under the flange. It must go in freely, until its tip shows in the recess.
- Do the same with the M3x20 screw in the hole of the lug, the flat ear that carries the fuse box. It must go right through.
- Try one M3x8 screw in each of the two holes beside the place of the inlet: **2.5 mm at most** stays outside, between its head and the metal.

If a screw stops too early, the thread is too short or not clean: have it corrected before you go on.

**The two cable tubes:**

- Remove all the powder and all the burrs, above all in the notch and on the edges at both ends: the wires twist there.
- Measure the outside diameter at the end with the notch: 15.8 to 16.1 mm. If it is larger, sand it.
- Try the notch with the smooth shank of a drill: the **1.8 mm** drill goes in, the **2.0 mm** drill does not. Then measure its depth: 3.3 to 3.5 mm.
  - File a notch that is too narrow or not deep enough. If it is too wide or too deep, use the other tube.
  - Only the [Homing kit](../homing/README.md) uses this notch, but a wire can catch in a notch that is too wide.

**The printed parts:**

- Try to bend and to open each part by hand. Refuse a part that cracks or splits between its layers.
- Remove the supports. Look above all under the two small lips of the cradle.
- **Cradle of 11 mm:** clean the pockets behind the board without scraping their floor. Then hold the cradle in front of a strong lamp. If a point of light shows through the floor of a pocket, print it again.
- Read the number engraved on the cradle, below the place of the fuses. It must be the one you chose: **12** or **11**.
- Remove the burrs from the 8 slots of the wire guard, then pass a 2.5 mm zip tie through each.

### Flange and inlet fuse

<img src="pictures/inlet-fuse.png" width="640" alt="The bare flange, in red, with its cable tube, without the cover of the inlet and without the roof of the fuse box. The blue cap of the box is open and shows the blue fuse F3. The two ears of the yellow XT60 are in the long slot of the metal. The tube has a small notch at its end, on the side of the box">

**The small board and the fuse box**

1. Lay the fuse holder on the bare small board and slide both into the fuse box. They must go down by themselves. If not, file the two ledges behind the board, never the front wall. Take them out.
2. Cut two red 16 AWG wires for the small board: **42 mm** for its `IN` pad, **0.26 m** for its `OUT` pad. Strip 4 mm at each end.
    - **The `IN` wire is the only + wire behind the inlet that F3 does not protect: do not make it longer.**
    - It leaves 34 mm between its two bare ends, with only about 1 mm to spare: try the path first with a scrap of the same wire. If it pulls, cut 44 mm, never more.
3. Solder these two wires to the small board, with the advice of [its notes](boards/inlet-fuse/netlist.md#how-to-solder-it). They go in from the back of the board and are soldered on the parts side. Only then solder the fuse holder. At the back, nothing may stick out by more than 1.5 mm.
4. Put the fuse box on the lug of the flange, from above. Its spout, the small plastic channel for the wires, goes down into the notch in the side of the flange.
5. Put the roof on the box and try the M3x20 screw from above, by hand: it goes through the roof and the column of the box, then into the lug. It must start without force. Take the screw and the roof off again.
6. Check the box:
    - it must lie flat on the lug, without rocking. If it rocks, remove what is left of the supports under it;
    - the three small holes in its floor let water out: they must be open;
    - the blue cap must not touch the flange when you hold it in its place.

**The XT60 inlet**

7. On the table, slide a piece of heat-shrink tubing onto each wire, then solder both wires to the XT60. **The square end is +, the chamfered end is −.** If your connector has marks, they must agree.
    - **+ :** the `IN` wire of the small board, in line with the pin.
    - **− :** a black 16 AWG wire, **0.24 m** long, along the side of the pin, not in line with it: only about 5 mm is free behind.
    - Insulate each pin with the heat-shrink tubing.
8. Turn the square end of the XT60 (+) **towards the centre of the flange**, and the chamfered end outwards. The housing also takes it the other way round, but the `IN` wire is then too short.
9. Lower the XT60 into its housing and the small board into the box, both together. The fuse holder faces the opening that the blue cap will close.
    - **The `IN` contact goes next to the flange, the `OUT` contact at the outer end of the box.**
    - The `IN` wire runs low, the `OUT` wire runs high, and both go through the plastic spout: neither may touch the metal of the slot.
10. Push the XT60 down until it stops. Its two ears go into the long slot, behind the front wall of the flange. **It has no screws:** this wall holds it when you pull the plug, and the cover holds it from behind.
11. Press the wires down to the bottom of their pocket. A block of the cover goes down above them, behind the ear that is near the centre: nothing may stand in its way.
12. Lay the `OUT` wire and the black wire in the groove, up to the centre.
13. Fit the roof of the box. Its foot goes into the hollow on top of the column, and its pillar goes down between the `IN` wire and the `OUT` wire and clamps them.
14. Fit the two screws of this side, both without threadlocker: it attacks ASA. Hold the key between two fingers and stop as soon as the screw resists (0.3 N·m at most).
    - **The M3x20 screw,** from above, through the roof. It holds the roof, the box and the wires on the metal. The box must no longer move. Pull the `OUT` wire gently: the board must not move. Do not pull the `IN` wire: it is too short, and you would pull on its joint.
    - **The cover, with its two countersunk M3x8 screws.** It must first lie flat on the metal by itself. If it stays up, an ear of the XT60 is not at the bottom, or a wire is under the block. Its front tab closes the opening above the inlet, and its edge holds the tongue of the roof.

**The cable tube**

15. Pass the two wires through the cable tube. Lay the plate of the tube **flat** at the bottom of the recess. The wires stay in their groove: none may be pinched under the plate. The six holes match in one position only, and the notch at the end of the tube is then on the side of the fuse box.
16. Fit the six countersunk M3x6 screws, without threadlocker. Leave the same gap all round the plate, about 0.35 mm. Tighten crosswise to **0.3 N·m**, with the key held between two fingers. The heads may stick out by half a millimetre: they face the output ring, which is screwed to the flange. But the plate must lie flat: the shaft turns 1 mm above its centre.
17. Cut 40 mm of braided sleeve. Slide it over the two wires together, half into the tube: **20 mm inside the tube, 20 mm outside**.
    - Hold its outer end on the wires with a turn of polyimide tape. The other end, inside the tube, stays free.
    - The wires twist at this place when RA turns. This sleeve is **compulsory with the Homing kit**, and advised without it.

**The `INPUT` connector**

18. Pull both wires straight, gently. Put a strip of **white** tape, 3 mm wide, round both. Its middle must be **40 mm** from the end of the tube (39 to 41 mm).
19. Cut both wires **85 mm** from the end of the tube (84 to 86 mm). The stripped ends are included. Longer, they press on the bottom plate.
20. Strip both ends by about 4 mm: compare with the depth of the solder cups of the connector. Pass the wires through the black cap of the **female** MR30, and slide a piece of heat-shrink tubing onto each.
21. Look at the front face of the connector: a groove shows which contact stands alone. Mark this contact with a pen on the solder side, because the groove does not show there.
22. Solder the connector: **+ on the contact that stands alone, − on the contact at the other end, nothing on the middle one**.
    - Keep the male half plugged in while you solder: it holds the contacts straight.
    - **On `INPUT` and on `SADDLE`, the side that comes from the battery is always the female one: its contacts are set back in the plastic. Never swap the two halves:** the checks with the multimeter would not show it.
23. Insulate each joint with the tubing, then push the black cap on. If the cap does not go over the wires, leave it off: the tubing is enough. Mark the connector `INPUT`, on white tape.
24. Push an XT60 plug with female contacts, connected to nothing, into the inlet and pull it out, five times. The inlet must not move, and the cover must stay flat. If the inlet moves by more than half a millimetre, stick a layer of tape on the back of its ears: take the cover off for that.

**Checks, then the fuse and its cap**

25. Check with a multimeter, **without fuse F3**:
    - no beep between the + and the − of the XT60, nor between the two end contacts of the MR30;
    - no beep between the + of the XT60 and the + of `INPUT`. If there is one, the fuse is bypassed: do not go on;
    - no beep between the middle contact of the MR30 and anything else;
    - touch **bare metal**, inside a threaded M5 hole under the flange, because anodising is an insulator. Check first that two of these holes beep together. Then there must be no beep between this metal and each of the two contacts of the fuse holder, nor between this metal and the − of the XT60.
26. Fit F3, **15 A, blue, never more**. This time there is a beep between the + of the XT60 and the + of `INPUT`. There is one too between their two −, and still none between + and −.
27. Pass a 2.2 mm drill through the hole of the blue cap, by hand: the M2x12 screw must then fall through it. Fit the cap with this screw, not tight: the cap must turn. Close it until it clicks. The box and the cap are engraved "15 A MAX" and "UNPLUG FIRST".
28. Open and close the cap 20 times. If it no longer clicks, fit the spare one **now**: later, the flange must come off the mount to change it.

### Fuse board

**The board and its leads**

29. Before you solder anything, try the bare board in the cradle. File the cradle where it is tight. **With the cradle of 11 mm,** measure the depth of each pocket behind the board: 1.7 mm at least.
30. If the new saddle is already fitted, first do step 5 of [Fit it on the mount](#fit-the-flange): its wires are in the way of the cradle. Then try the empty cradle in the mount, supply unplugged, bottom plate off: clip it onto the two brass spacers of the brake, forks towards the flange. File what is tight. If it rubs on the edge of the main board, file the corner of the cradle, never the board. Take the cradle out.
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

**The board in its cradle**

36. Put two **square** M3 nuts in the back of the cradle, then the bottom of the board under the two lips.
    - **With the cradle of 11 mm, check now, without the screws:** the board must lie flat, and a strip of paper must not slide under it beside the two screw holes. If it does, find the tail or the solder that touches. Never pull the board down with the screws.
37. Fix the board with two M3x4 screws, **never longer**: they would stick out towards the DEC motor.
    - **With the cradle of 11 mm, put a 0.5 mm washer under each head.**
    - Hold the key between two fingers (about 0.1 N·m): tighter, the plastic crushes. Use no threadlocker here, it attacks ASA.
    - Then lift the top edge of the board gently: it must not leave the cradle.
38. Prepare the back of the cradle, the side that faces the DEC motor:
    - **cradle of 12 mm:** stick the two foam dots on it, more than 6 mm below its top edge, and not on the two nuts. Leave them out if the depth is less than 11.8 mm;
    - **cradle of 11 mm:** no foam. Cut the **second insulating sheet** to 45 × 39.5 mm. Stick it on the back of the cradle with the thin double-sided tape, over the two nuts, its lower edge against the small step. It does not go on the motor. **Never fit this cradle without this sheet:** only 0.55 mm of plastic is left behind the 12 V pins, in front of the metal of the motor.

**The wire guard and its ties**

39. Screw the wire guard under the cradle with two M3x8 screws from the back, nuts on the plate side. Hold the nuts with pliers and tighten lightly, without threadlocker. The guard keeps the wires away from the RA brake. Its slots are numbered: **slot 1 is the nearest to the shafts, slot 4 the nearest to the bottom plate**.
40. Lay the four wires `IN` and `SADDLE` flat against the guard, on the side of the numbers. Close **tie A**, 2.5 × 100 mm, in **slot 2**, tight round these four wires. Cut the end of the tie.
    - Each number has two openings, one above the other ([picture](pictures/cradle-spacers.png)): the tie goes in through one, passes behind the guard and comes out through the other.
    - About 37 mm of wire must stay visible between the tie and the `INPUT` connector, and about 29 mm up to the `SADDLE` connector.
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
46. Unplug the supply. With F3 in place, join the `INPUT` pair, and check with the multimeter:
    - from the XT60 to the fuse board: + to +, − to −;
    - left-hand contact of F1 to the + of the `SADDLE` XT30;
    - left-hand contact of F2 to the + of the 2-pin plug.

    Then unplug the `INPUT` pair: the connector of the flange must go through the RA axis alone.

## Fit it on the mount

Follow the [rules for every kit](../rules.md#rules-for-every-kit). Time: 3 hours or more for this part only (estimate). The work on the bench comes on top: do it on another day. You need a second person to open and close the top plate, and for the steps with the cradle.

**If you fit the Saddle kit on the same day,** follow the order given in the [Saddle kit guide](../saddle/build.md#fit-it-on-the-mount): do steps 1 to 14 below, then go there. It sends you back here for the cradle, then for the end. The same path as a list of links: [same day](../same-day.md).

### Fit the flange

**Take the old flange off**

1. Check that the mount is in its home position: saddle on top, its groove parallel to the RA axis. Telescope off, supply unplugged, mount lying down.
2. Remove the Vixen plate, then the bottom plate A06 (2 M4x6 and 2 M3x5).
3. Put each new M5x12 screw in its hole of the Vixen plate, and measure the thread that comes out on the other side: **7 mm expected, 10 mm at most**.
    - If more comes out, do not use these screws with this plate: the holes go right through the flange (10.5 mm), and the plate of the cable tube lies just behind.
    - If less than 6.5 mm comes out, do not go on either: the kit is drawn for 7 mm.
4. If a cable comes out of the RA axis, unplug it from IN1. The plug is just behind the power switch.
    - Its + is the contact farthest from the opening: mark it before the plug comes out.
    - Take it with long-nose pliers and pull **towards the flange**, not towards you. If it does not come, do not pull on the wires: open the top plate as in step 15.

    Then remove the 12 M3x30 screws and take the old flange off with its board. This board is no longer used: **its thin tracks must not stay in the circuit.** Keep both to go back to v2.0.
5. **If the new saddle is already fitted:**
    - cut the tie that holds the two 12 V wires to the brass spacer of the brake: the cradle clips there;
    - remove the lead with the 3 A in-line fuse between IN1 and the saddle: unplug it as in step 4. F1 replaces it. Do not keep this lead, or any spare XT30, near the mount: an XT30 must never go on `INPUT`.
6. Slide the spare cable tube into the RA shaft, from below. Hold its plate 2 mm away from the end of the shaft, and turn the large pulley by hand. The RA brake resists: this is normal.
    - This trial finds one thing only: a pulley set screw that sticks out. More than 1.5 mm would cut into the tube: correct it first. Take the spare tube out.
    - **While no flange is fitted,** also check the six M4x10 screws under main frame A, each with its 0.8 mm washer: **1.0 N·m**, as explained with the table [The 28 screws of the frame](../../hemy-v2.0/assembly.md#the-28-screws-of-the-frame). Once the new flange is on, the inlet fuse box hides one of them.

**Bring the new flange in**

7. Drop a string through the RA axis. Tie it **to the wires, behind the MR30, never to the connector**. Lift the cable with the string while you raise the flange. Do not pull it sideways: the tube would bend.
8. Turn the flange until its inlet fuse box is on the side of the saddle, opposite the bottom plate. With this direction, the wires are not twisted in the home position, and they then twist equally both ways.
9. Look through the 12 holes: each one must face a free thread. The flange fits **every 90° only**. If a hole faces a recessed screw, keep the fuse box on the side of the saddle and turn the large pulley by hand: five turns move the ring by one hole. **Never remove a recessed screw.**
10. Look at the heads of the 12 M3x30 screws: each must be marked **12.9**. Never tighten another class to 1.8 N·m: it would stretch. Never use longer screws.
11. Fit **4** of these screws, in a cross, **without threadlocker**. Tighten them just enough to bring the flange flat against the ring.

**Card test, then the 12 screws**

12. **Card test, compulsory.** Lay the mount so that you see the end of the shaft through the opening of the bottom plate. Pass the strip of card, 0.5 mm thick, between the cable tube and the edge of the large pulley, **all round the tube**. Turn the large pulley by a quarter turn and do it again, until you have done **four positions**. Use the lamp.
    - **The card passes everywhere:** go on with step 13.
    - **The card binds: do not switch the motors on.** Take the flange off. Loosen the six screws of the tube, centre its plate, tighten again, and start again at step 11.
    - **It still binds:** measure the tube (15.8 to 16.1 mm), then look for a chip in the shaft and for a pulley screw that sticks out. Then fit the spare tube. If the `INPUT` connector does not pass through the tube, unsolder it first. The marks on the wires stay the same.
13. Fit the other 8 screws with threadlocker. Then take the first 4 out, one by one, add threadlocker and put them back. Tighten the 12 in a cross pattern to **1.8 N·m**. Mark each head with paint.
14. **Do the card test of step 12 again.** Then turn the large pulley back by as many turns as during the two tests. RA is then back in its home position: the inlet fuse box is on the side of the saddle.

### Prepare the wires inside the mount

15. Lay the mount on the saddle side, opening upwards, and **open the top plate.** The yellow wires of the brake end on terminal P3, whose screws face the RA motor, only 5 mm away (read in the 3D model). No screwdriver goes in while this plate is in place.
    - **first remove lateral plate A** (3 M4x6 and its small M3x5 screw): the main board passes less than 0.1 mm from it (calculated) and can catch on it. Lateral plate B stays in place;
    - **with the new saddle, cut the two long ties of its USB cable**, round the RA motor: above them, the cable has no slack;
    - **cut the tie round the folded motor cables, above the RA motor**, if there is one: otherwise these cables pull on their terminals when the plate opens;
    - remove the 2 M4x6 of the top plate and the small M3x5 screw at the top of lateral plate B. Leave the 2 M3x5 of the top plate: they hold the two small cubes;
    - open the plate **like a door with its hinge on the saddle side**. Its edge on that side stays about 5 mm from its place. Its edge on the side of the opening moves out by **6 cm, no more**, less if a wire goes tight. A second person holds it there. This position is calculated, nobody has tried it;
    - then, in this order:
        - if there is a USB adapter, remove its screw and unplug it from U13, its socket on the main board. With the [link board](../saddle/link-board.md), unplug its USB plug (J2) and both sensor plugs first;
        - if a cable is held under the screw of the Teensy (the lead of this kit, or often the harness of the v2.0 saddle), take this screw out, free the cable, then put the screw back. Hold the Teensy flat with a finger: without its screw, it can lift;
        - if a plug is still on IN1, mark its + side and unplug it;
        - unscrew the two yellow wires from P3. The screwdriver comes from the opening, above the RA motor;
        - cut the tie that holds the motor cables to the spacer of the USB adapter and, if there is one, the thin tie of the brake wires, between the two motors;
    - rest the plate beside the mount, on something that does not conduct, without pulling on the motor cables. It stays there until [Close the top](#close-the-top). If the cable of the Wi-Fi antenna is loose, tie it now: rule 10 of the [rules for every kit](../rules.md#rules-for-every-kit);
    - **with the new saddle,** pass two new long ties, 3.6 × 300 mm, and lay the cable, as in steps 19 and 20 of the [Saddle kit guide](../saddle/build.md#lay-the-usb-cable-under-its-two-ties). With the cradle in place, you can no longer do it;
    - **with the v2.0 saddle,** lead its USB cable up behind the RA motor. The wire guard goes between this motor and the brake.

> [!WARNING]
> **With the v2.0 saddle, its 12 V wires rub.** This saddle has no cable tube. At every length calculated, these two wires lie on the edge of the bore of the DEC pulley, which turns 100 times faster than the axis. This is already so on the original v2.0 mount. The Saddle kit removes this fault: we recommend it. If you keep the v2.0 saddle, put a braided sleeve on these wires through the whole shaft, as in step 16, and look at them regularly. Replace them as soon as the insulation is marked.

16. Prepare the 12 V wires of the saddle.

    **New saddle:** they already carry a yellow tape and a **male** XT30. Check them with a ruler, from the end of the DEC tube: the middle of the tape at **43 mm** (42 to 44 mm), the cut end of the wires at **85 mm** (84 to 86 mm).
    - If the tape is at 65 mm, move it to 43 mm.
    - If the wires are longer, cut them and solder the XT30 again, + on the square end, each joint insulated. Then do steps 26 and 27 of the [Saddle kit guide](../saddle/build.md#checks-with-the-multimeter) again.

    **v2.0 saddle,** in this order:
    - its plug: find the + wire of the 2-pin plug with a multimeter: it beeps with the centre of the saddle jack. Mark it. Then cut off the plug, and the 3 A in-line fuse if there is one: F1 replaces it. Keep them to go back to v2.0;
    - its sleeve and its marks: **before you solder, slide a braided sleeve over these two wires, through the whole DEC shaft.** It must come out of the large DEC pulley. Hold the end that comes out with a turn of polyimide tape. From the outer face of the large DEC pulley, put the yellow tape at **47 mm** and cut both wires at **90 mm**;
    - its connector: slide a piece of heat-shrink tubing onto each wire, then solder the **male** XT30, + on the square end. Insulate each joint. Mark it `SADDLE`, on yellow tape. Then do all the [multimeter checks](../wiring/README.md#multimeter-check) of the wiring diagram for this saddle and its new XT30.

    **v2.0 saddle without its board:** do not fit F1, and insulate the `SADDLE` connector of the fuse board.

### Tie the wires and push the cradle in

Once the cradle is in place, you can no longer reach the slots of the guard. So you join the wires with the cradle outside, you tie them with the cradle **10 mm** from its place, and only then you push it in.

<img src="pictures/wire-guard-ties.png" width="760" alt="Two 3D views of the cradle, the wire guard and the wires, without the mount. Left, from the side of the bottom plate: the two connector pairs side by side under the guard, INPUT lying flat, SADDLE on its narrow edge. Right: ties A, B and C on the numbered slots, tie D on a brass spacer, all above the large pulley">

*Red: flange wires. Dark blue: saddle wires. Orange: `IN` leads of the fuse board. Light blue: its `SADDLE` leads. Yellow: brake wires. Green: the ties, and the large RA pulley. The number of the cradle, here 12, is engraved below the right-hand fuse.*

| Tie | Size | Where | What it holds | How |
|---|---|---|---|---|
| **A** | 2.5 × 100 mm | slot 2 | the 4 wires `IN` and `SADDLE` of the fuse board | tight, closed on the bench |
| **B** | 2.5 × 150 mm | slot 3 | all **8** wires | tight, head **down**, cradle 10 mm out |
| **C** | 2.5 × 150 mm | slot 4 | the two joined pairs only, not the wires above them | loose by 1 mm at most, head **up**, on the side of the RA motor |
| **D** | 2.5 × 100 mm | brass spacer of the RA motor | the two flange wires | once the cradle is in place |
| Brake | 2.5 × 100 mm | front of the leg of the cradle | the two yellow wires of the brake | once the cradle is in place |

In this part, **up** means towards the top plate and **down** towards the flange, as when the mount stands on its base.

<img src="pictures/cradle-spacers.png" width="760" alt="Two 3D views of the cradle pulled out by 10 mm. Left: the upper spacer, orange, is between the back of the DEC motor and the top of the cradle, and the lower spacer, orange, lies against the brass spacers of the brake. Right: the fuse board, the number 12 engraved on the cradle and the four numbers of the wire guard, with two openings for each number">

*The cradle pulled out by 10 mm, resting on the two spacers, in orange. The wires, the cord and the RA motor are not drawn. In the left view, the opening of the mount is on the right.*

**Cradle outside: join the wires**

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
23. **Only with the Homing kit:** the cable of its RA sensor must be in place now: step 18 of [its guide](../homing/build.md#both-axes). The `SADDLE` pair passes below it.
24. Read the marks, then join `INPUT` to `INPUT` (three contacts), and `SADDLE` to `SADDLE` (two contacts). Wrap the `INPUT` joint in polyimide tape: it has no lock.

**Cradle 10 mm out: tie them**

25. Put the **lower spacer** flat against the two brass spacers of the brake, its finger towards you, on the side of the RA motor. Hold it there.
26. Hang the **upper spacer** over the top edge of the cradle: its thick end goes behind, between the cradle and the DEC motor, and its small hook goes in front.
27. Push the cradle in until it rests on both spacers. The line engraved "10 mm", on the side of the cradle that faces lateral plate B, opposite the RA motor, is then **flush with the edge of this plate**, to within half a millimetre. If it is not, look for what stops the cradle.
28. Bring each pair to slot 3, until the middle of its tape is at the slot: white for the flange, yellow for the saddle. If a tape does not reach the slot, **do not pull**: check the 10 mm and the place of the tape.
29. **Tie B.** Hold the joined connectors aside, towards the RA motor. With long-nose pliers, close the tie tightly round the eight wires, head down. No wire may slide in it. Cut its end.
30. **Place the connectors** side by side under the guard, their middle at slot 4: `INPUT` **flat**, on the side of the RA motor, and `SADDLE` **on its narrow edge**, on the side of the brake.
    - The flange wires and the saddle wires go on past the connectors, turn back near the opening, and go into them from that side. Bend them one at a time, with a radius of about 5 mm.
    - The wires of the fuse board go in from the side of the shafts.
    - **The − wire of the saddle must stay loose.** If it is tight, do not pull: check the tape and the length of this pair, as in step 16.
31. **Bend the two `IN` leads up by about 30°, right where they leave their cap.** Without this bend, only about 1.3 mm is left to the RA disc of the Homing kit, instead of about 3 mm.
32. **Tie C.** Close it round the two connector pairs only. The eight wires stay above it, outside the loop. Leave 1 mm of slack at most: it supports, it does not pinch. Its head goes up, above the connectors, on the side of the RA motor. **Never below them: the RA belt turns there.** Cut its end.

**Cradle in its place**

33. Hold the cradle, and take the spacers out. Lift the upper one by 3.5 mm, then pull it out. Slide the lower one towards the RA motor, then pull it out too. Both must come with the cord. Put them on the table.
34. Push the cradle in gently, and watch the turns of the wires. Nothing may catch. If you feel resistance, pull it back by 10 mm and look for the trapped wire. The two forks may click on the brass spacers or not: the bottom plate holds them.
35. **Tie D.** Tie the two flange wires, just before `INPUT`, to the brass spacer **of the RA motor**: the one nearest to the bottom plate and to the middle of the mount, between the belt and the motor. Not to a spacer of the brake: the cradle covers them. Do not pull on the wires.
36. Check that the sleeve of the yellow wires is still against the brake, and that these wires lead away from the slot of the disc. Then lay them **flat against the front of the leg** of the cradle, one above the other, and hold them there with a small tie. In the window, they pass just below F1, which comes out downwards: leave them a few millimetres of slack there, so that you can move them aside.
37. **Do the card test of step 12 again, with the wires tied,** wherever you can still reach the tube: the connectors and the RA motor hide part of it. Look at the rest with the lamp and the mirror: there must be a gap all round the tube.
    - If the card binds, or if the tube touches the pulley on one side, the wires pull on it: cut tie D, make it again without pulling, and do the test again.
    - Then turn the large pulley back to where it was, as in step 14.
    - **With the flags of the Homing kit,** the card no longer goes in: do the check by eye of step 19 of [its guide](../homing/build.md#both-axes).
38. Look at the wires with the lamp and the mirror:
    - a strip 1 mm thick must pass between the connectors and the large RA pulley;
    - no wire may be less than about 3 mm from a pulley or a belt (3.4 mm at least, calculated). The wires of a v2.0 saddle are the exception: see the warning above;
    - push each arc of wire lightly towards the pulleys with the wooden stick, then let go: it must come back without touching.

### Close the top

39. Supply unplugged, mount still lying on the saddle side, lateral plate A off. A second person holds the top plate **open like a door by 6 cm**, as in step 15, until the end of step 44. If a wire or a cable goes tight, close the door a little. Never pull on it.
40. Tie the motor cables to the spacer of the USB adapter again, the head of the tie away from the DEC motor. Without this spacer, use a small adhesive tie base on the top plate. **With the Homing kit,** also tie the cables of its two sensors there, each at its mark: step 21 of [its guide](../homing/build.md#both-axes).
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
    - **then tie the slack of the motor cables,** through the opening of lateral plate A:
        - draw the folded cables out a little, pass a 2.5 × 100 mm zip tie round them and close it without crushing them, its head on the side, never on top;
        - cut its end, then push the bundle back flat under the Teensy, at least 14 mm from the edge of the RA motor that is on the side of the DEC motor;
        - it must be 15 mm wide and 7 mm high at most. If it is larger, shorten the motor cables, but keep them long enough to rest the plate beside the mount;
    - the slack of the sensor cables of the Homing kit can go in this tie. Never the USB cable, the lead to IN1, the cable of the Wi-Fi antenna or the brake wires. Lay the slack of the brake wires flat beside the bundle, away from the DEC belt: all this slack is needed to pull the cradle out by 35 mm when the top plate is closed. **This tie locks the slack: cut it every time, before you open this plate.**
46. Put lateral plate A back:
    - **with the new saddle, first** hold the cradle with adhesive tape and lay the mount on lateral plate B, as in step 24 of the [Saddle kit guide](../saddle/build.md#plug-the-usb-adapter-in-and-close-the-top). Then [set the USB loop](../saddle/build.md#set-the-usb-loop) and do the checks of that section;
    - do the [check of the cables](../rules.md#check-the-cables-before-you-close);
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
49. Fit the Vixen plate with the four **M5x12** screws, in the four holes in line that you checked on the bench, with threadlocker, tightened evenly to 4 N·m (calculated, for steel screws of class 8.8 or higher). Mark each head with paint. These four screws carry the whole mount. **Never use screws longer than M5x12**: the holes go right through, and a longer screw would push on the plate of the cable tube.
50. Check that RA is still in its home position and that the wires in the axis are not twisted at all. **Draw a line across the flange and the main frame**, with paint or a scratch. You will need this mark every time: see [below](#the-untwisted-mark).
51. Stick the insulating sheet inside the bottom plate with the thin double-sided tape, its 45 mm across the plate.
    - Place it about **7 mm** from the top edge, the one with the two M3x5 screws, and **1.5 mm** from the edge that goes on the side of lateral plate B. It then covers the whole fuse board and does not go under the corner seats.
    - Write next to it: "Unplug first. F1 saddle: 3 A with v2.0 saddle, 10 A only with new saddle. F2 mount: 5 A".
52. **Paper strip.** Lay a strip of paper on the turns of the wires, near the opening. Hold the bottom plate in its place. The paper must still slide. If not, a wire presses on the plate: bend it back and start again. Only 0.7 mm is calculated there.
53. **Look at the table: both 10 mm spacers must be there.** One of them can hide inside the mount, in front of the reducer, and the bottom plate would close over it.
54. Put the bottom plate and its four screws beside the mount. The first [checks](#check-before-you-put-a-telescope-on-it) need the fuses in view: you close the plate after them.

### Supply cable

**Make it**

- 12 V, **11 to 15 V. Never 19 V.** Best between 13.0 and 13.8 V: at full load, about 0.9 V is lost between the battery and the saddle (calculated).
- XT60 with female contacts, 14 AWG wire, 1.5 m at most. Red on the square end (+), black on the chamfered end (−), each joint insulated.
- **F0, 15 A, less than 20 cm from the + of the battery. It is not optional:** F3 does not protect this cable. F0 and F3 break 1000 A at most. With a very strong pack, a short circuit right next to the battery can give more (estimate): protect the first centimetres of the cable with a sleeve, and ask a qualified person which fuse to use.
- **Write or engrave "15 A fuse at the battery" next to the inlet.** The cover of the inlet is engraved "12 V" and "11-15 V", but nothing on it speaks of this fuse.

**Before you plug it in**

- With F0 in place, measure the voltage on its XT60 with a multimeter: 11 to 15 V, + on the side of the square end.
- **Never plug a battery pack straight into the mount.** Many model-aircraft packs have an XT60 that fits. F3 limits the damage, but it does not stop a voltage that is too high: a charged four-cell pack gives 16.8 V.

**Other supplies**

- The Pegasus UPBv2 and UPBv3 power boxes also have an XT60 inlet with male pins, according to their manuals: the same cable fits. On any other device, look at the contacts first. Check the polarity before the first use.
- If you only have a supply with a 5.5 × 2.1 mm plug, make a short adapter that ends on an XT60 with female contacts. Put a **5 A** fuse in this cable and keep below 5 A. **Only with a 12 V supply:** a 19 V supply that worked with the v2.0 mount must not be used here, and nothing in the kit stops it.

### Tie the cable

Turn the side opposite the inlet fuse box towards the lower side of your wedge. Pass a zip tie, 4 mm wide at most, through the two holes of the arm, around the cable. Under the arm, the tie lies in a groove. Put the head of the tie on top or on the side, never under the arm. The XT60 has no lock. The cable must then go down below the arm, so that the saddle and its knobs pass over it.

The arm, the housing of the inlet and the lug of the fuse box are **level with the top of the Vixen plate**: there is no room under them. So the clamp of your wedge must not rise above the top of the Vixen plate. Check it, and check that the blue cap opens fully.

### The untwisted mark

Without the Homing kit, the mount has no home sensor. The firmware counts the RA limits from the home position. If you turn RA by hand and then reset the home position, the limits move with it, and the wires can twist more and more. The [Homing kit](../homing/README.md) finds home again, but it does not count the turns: you need this mark with it too.

- Before you switch on, and before you reset home (`:hF#`), put RA in its home position. Check that the line on the flange and the one on the frame face each other **without a full turn in between**. Look at the wires if you are not sure.
- If you have turned RA by hand, turn it back the same way.

## Firmware

USB does not power the board, so you need the 12 V supply to flash. Do the first five [checks](#check-before-you-put-a-telescope-on-it) before that.

1. Set `HEMY_KIT_POWER` to `ON` in [`Config.h`](../../firmware/OnStepX/Config.h) and [flash](../../firmware/README.md). If the saddle harness is plugged into the main board, flash from the saddle USB socket: see the [wiring guide](../../hemy-v2.0/wiring.md#usb).
2. If your mount already ran with another firmware, send `:GXA0#`: the answer must be `0`, so that the limits come from `Config.h`. If it is `1`, follow [Update a mount that already works](../../firmware/README.md#update-a-mount-that-already-works).
3. **Keep the meridian limits at 15° or less, never more** (15° is 60 minutes in the apps that count in minutes). A long telescope may need a smaller value.

**Why the meridian limits matter here.** The firmware of December 2026 has RA limits of ±180° on every mount. This option keeps them at ±180°, whatever is written further down in the file. They are counted in hour angle, and the home position is at +90°. So they allow 90° on one side of home, but 270° on the other, which is too much for the wires. On that side, the **meridian limits** stop the axis first, about 105° from home with the standard setting of 15°.

## Check before you put a telescope on it

**Before any power, bottom plate still open:**

- [ ] Supply unplugged, F3 and its cap in place: no beep between the + and the − of the XT60
- [ ] Still unplugged, nothing plugged into the saddle. Black probe on the − of the XT60, red probe on F1, then on F2: a blade fuse has two small bare points at its outer end. No beep that lasts. A very short one is normal: the capacitors charge. **Do not skip this check:** the Pololu module hides from the multimeter everything that comes after it
- [ ] Still unplugged: no beep between the bare metal of the mount and the + of the XT60, then F1, then F2. Touch the brass spacer of the RA motor, below tie D, then the inside of the free M6 hole beside the Vixen plate. Anodised metal would hide a fault

**With power, bottom plate still open.** The fuse board is live: keep tools, sleeves and fingers away from it.

- [ ] First power-up at 12 V, limited to 1 A
- [ ] 12 V and correct polarity at the saddle outlet. Then raise the limit of the supply to 5 A: the motors can ask for more than 1 A
- [ ] **Unplug the supply,** and prepare the mount to turn:
  - stand the mount up and fix it firmly by its Vixen plate, to a bench or to a tripod that someone holds, with the RA axis roughly vertical. The saddle and the body of the mount must be free to turn without touching anything;
  - the bottom plate, which holds the cradle, is still open: stretch a strip of adhesive tape in front of the two legs of the cradle, from one lateral plate to the other, away from the fuses. Where it passes in front of the wires, double it with another piece, sticky side to sticky side;
  - plug the supply in again
- [ ] Set the date, the time and your location, or wait for the GPS, then start tracking. Before that, the buttons do nothing. **You must hear the RA brake release.** If you do not, do not move RA: unplug the supply and check the two brake wires on P3
- [ ] Both axes over their whole range, twice, with the buttons: nothing rubs, no wire pulls, none goes behind the guard. Then go back to the home position with the motors, unplug the supply and look at the end of the cable tube with the lamp: a shiny mark means that the pulley touches it. Plug the supply in again for the next point
- [ ] RA stops by itself on each side, before half a turn from the home position. With the standard limits, expect 90 to 105° (read in the code, not tried)

**Bring both axes back to the home position with the motors, then unplug the supply.** Lay the mount on the saddle side, opening upwards, and take the adhesive tape off. Look once more: both 10 mm spacers are on the table. Do the paper strip test again, step 52 of [Fit it on the mount](#fuses-vixen-plate-and-bottom-plate). Then close the bottom plate with its four screws.

**With the bottom plate closed:**

- [ ] One hour at full announced current, **2.4 A** at the v2.0 saddle or **7.5 A** at the new saddle, mount lying down, bottom plate facing up:
  - the mount can take 3 A more: set the limit of the supply to 6 A with the v2.0 saddle, **11 A** with the new saddle, or use your battery with F0;
  - connectors and wires warm at most. The fuses run hotter;
  - unplug, open the blue cap and measure the holder of F3 at once. Then remove the bottom plate and measure the fuse board, without waiting;
  - **above 80 °C on the holder of F3, or 60 °C on the fuse board, do not use the mount at this current.** At 10.5 A, the rough estimate already gives 60 °C on the fuse board when the air in the mount is at 15 °C: you may have to use less current;
  - then let it cool, supply unplugged, and check with two fingers that the two M3x4 screws of the fuse board are still tight. Close the bottom plate again
- [ ] The saddle, knobs open by 8 mm, passes over the flange, the inlet fuse box and the cable in every position
- [ ] All 12 flange screws and the 4 screws of the Vixen plate marked with paint, and the untwisted mark drawn
- [ ] [Brake test](../../hemy-v2.0/assembly.md#step-18-test-the-brake-without-a-telescope) done, RA holds at least 67 N in both directions, and telescope within [the table of weights](../../hemy-v2.0/order/README.md#how-much-it-can-carry)

**With the telescope:**

- [ ] First time with the telescope: tube held by hand at power-up. The RA brake opens for about 1.5 s, and DEC has no brake
- [ ] With the telescope, the camera and the cables, tube held by hand: move slowly to each RA limit and turn DEC through its whole range. Keep 30 mm between the camera and the tripod. If there is less, reduce the meridian limits from 60 to 30 minutes (`:SXE9,30#` and `:SXEA,30#`). Never set them above 60 minutes (15°). Also do the last line of the [final checklist](../../hemy-v2.0/assembly.md#final-checklist), about the room around the RA axis
- [ ] After the first night, then once a year: [check of the cables](../rules.md#check-the-cables-before-you-close)

**Next:** [Use the Power kit](use.md).
