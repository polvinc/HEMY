# Use the Power kit

[All upgrades](../README.md) · [Power kit](README.md) · [Order](order.md) · [Build](build.md) · **Use**

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

| You want to | Go to |
|---|---|
| start a night | [Every night](#every-night) |
| find why nothing works, or change a fuse | [Change a fuse](#change-a-fuse) |
| work on the saddle, a belt or a motor | [Take the cradle out](#take-the-cradle-out) |
| remove the kit | [Go back to v2.0](#go-back-to-v20) |

## Every night

<!-- same: supply-kits -->
**With the Power or the Saddle kit: 11 to 15 V only.** The sockets of the saddle give the voltage of your supply: 19 V would go into your camera.

<!-- same: dec -->
**The DEC axis has no brake.** Balance the tube. Hold it from switch-on until the mount tracks, and when you switch off.

This kit adds three things to [Every night](../../hemy-v2.0/first-night.md#every-night) of the mount:

1. Check that RA is in its home position and that its two lines face each other, without a full turn in between: [the untwisted mark](build.md#the-untwisted-mark).
2. Look at the [tie of the supply cable](build.md#tie-the-cable) on the arm of the flange, then plug the cable in. The 15 A fuse F0 stays on this cable.
3. Hold the tube when you switch on: the RA brake also opens for about 1.5 s.

**After the first night, then once a year:** do the [check of the cables](../rules.md#check-the-cables-before-you-close).

## Change a fuse

F0 is on the supply cable, F3 under the blue cap at the inlet. F1 (saddle) and F2 (mount) are inside the mount.

If nothing works, look at F0 and F3 first. Both are 15 A: either one can blow, or both. Then look at F1 and F2.

If the motors still work, first bring the mount to its home position: this is the case when only F1 has blown. Then support the telescope and unplug the XT60: DEC has no brake. Wait until the fuses are cool.

If a fuse blows again, stop and look for the short circuit.

**F3, at the inlet: 15 A, never more.** You do not need to open the mount.

1. Slide your thumb along the white box, towards the blue cap: it catches the lip of the cap and opens it. Do not press on the large face of the cap: this closes it.
2. The cap turns towards the flange and stays attached. Open it until it almost touches the flange.
3. Pull the fuse straight out with a small plastic puller for MINI fuses or flat pliers, **10 mm wide at most**: wider ones hit the box, and fingers have too little room.
4. Fit a new one of **15 A, never more**, and press the cap until it clicks.

**F1 and F2, inside the mount: the same value as before.**

**With the Counterweight kit, before you open the mount for F1 or F2.** The bottom plate is under the counterweight plate. Follow [Open the mount later](../counterweight/use.md#open-the-mount-later) in the Counterweight kit guide, to open and to close, in the order it gives: the telescope comes off first, then the weight. If the motors no longer work and the mount is not in its home position, **do not act alone**.

Then, on every mount:

1. The plastic cradle is weaker when hot: wait until the board is cool. Take the telescope off.
2. Take the mount off its support and lay it down **with the bottom plate facing up**: this plate is the only part that holds the cradle, and in the home position, on the wedge, it faces down. Then remove its four screws.
3. **First move the two yellow brake wires aside: they pass just below F1, on the side where it comes out.** If they do not move far enough, cut their small tie and fit a new one at the end.
4. Hold the board with one hand and, with the other, pull the fuse **towards the flange**. There is little room below F1: small pliers may need two bites.
5. Replace the fuse with **the same value**.
6. Do the paper strip test again, step 52 of [Build the Power kit](build.md#fuses-vixen-plate-and-bottom-plate), then close the bottom plate before you stand the mount up.

## Take the cradle out

You need this before you change the saddle, a belt or a motor, and to go back to v2.0.

1. Follow the [rules for every kit](../rules.md#rules-for-every-kit): telescope off, home position, supply unplugged. Lay the mount on the saddle side, opening upwards, and remove the bottom plate.
2. Open the top plate and rest it beside the mount, as in the first seven points of step 15 of [Build the Power kit](build.md#prepare-the-wires-inside-the-mount). The brake wires come off P3, and the lead to IN1 comes out of its clip and off IN1. With the [IN1 plug board](in1-plug.md#afterwards), pull the board out by its edges, with its lead.
3. **Cut tie D and the small tie of the brake wires.** Otherwise the cradle pulls on the brake.
4. Pull the cradle out by **10 mm, no more**, then cut ties B and C. Leave tie A.
5. Pull the cradle out by **35 mm at most**. Read the marks, then unplug `INPUT` and `SADDLE`. Pull the brake wires out of the window. Take the cradle out.

**To put it back,** with the steps of [Build the Power kit](build.md):

- thread two new ties B and C, as in [bench step 41](build.md#fuse-board). With the new saddle, also pass two new long ties, as in step 15;
- do steps [17 to 46](build.md#tie-the-wires-and-push-the-cradle-in) again, with new ties for D, for the brake wires and for the motor cables (2). Leave the white and yellow tapes in place;
- before you close the bottom plate, do steps [52 and 53](build.md#fuses-vixen-plate-and-bottom-plate) again, then the [checks](build.md#check-before-you-put-a-telescope-on-it) "Before any power";
- for the first power-up, limit the supply to 1 A and check the voltage at the saddle outlet. Then raise the limit to 5 A and start tracking. **You must hear the RA brake release** before you move RA.

## Go back to v2.0

**You need:**

- the old flange with its board, the 2-pin plug of IN1 and the female XT30 of the fuse board;
- an in-line fuse holder with a 3 A fuse, some 18 AWG wire and polyimide tape;
- a supply cable with a 5.5 × 2.1 mm plug;
- four new zip ties of 2.5 × 100 mm, for the 12 V pair, the motor cables (2) and the brake wires. If you keep the new saddle, add two of 3.6 × 300 mm.

**If you keep the new saddle,** the fuses of each combination are in the [table of the kits](../rules.md#which-fuses-which-current). F1 then goes back to a 3 A in-line fuse. Also:

- **before step 4,** make the 12 V wires of the saddle again, as in the [Saddle kit guide](../saddle/build.md#12-v-wires): without this kit they are too short, 85 mm instead of 110 mm;
- **before step 7,** pass two new long ties round the RA motor and lay the USB cable, as in steps 19 and 20 of [the same guide](../saddle/build.md#lay-the-usb-cable-under-its-two-ties): step 1 cut the old ties.

**Steps**

1. [Take the cradle out](#take-the-cradle-out). The top plate stays open until step 7. If you have the IN1 plug board, pull it out of IN1 too: you then need a 2-pin plug.
2. Remove the Vixen plate, the 12 M3x30 screws and the new flange. Its wires come out with it.
3. Fit the old flange with its 12 M3x30 screws of **class 12.9**, then the Vixen plate, as in [step 17 of the v2.0 guide](../../hemy-v2.0/assembly.md#step-17-fit-the-output-flange-and-the-vixen-plate).
4. Make a lead in 18 AWG wire between IN1 and the saddle: the 2-pin plug, a **3 A** in-line fuse on the + wire, close to this plug, and the female XT30.
    - Step 22 of the [Saddle kit guide](../saddle/build.md#connect-the-12-v) gives its length, its check, its tie and its place. With the v2.0 saddle, the yellow tape is no longer the mark: tie the pair where it reaches the spacer, without pulling.
    - **IN1 takes only one plug:** if the cable of the old flange went there, insulate its end and plug the supply into the DC jack of the main board.
5. **F0, on the supply cable, must be 5 A again.** A 15 A fuse does not protect the thin tracks of the old boards.
6. Take the cap off the DC jack of the main board. Remove what you wrote beside this jack and inside the bottom plate.
7. Close the mount, supply unplugged:
    - before you plug anything into IN1 or U13, do the multimeter checks of the [saddle harness](../../hemy-v2.0/wiring.md#saddle-harness) of the v2.0 wiring guide. The + and the − of the saddle outlet must not beep either. With the new saddle, do the checks of its own guide instead;
    - do steps 39 to 46 of [Close the top](build.md#close-the-top), without step 43 and without the tape of the cradle. The brake wires go up between the two motors, side by side: hold them there with a thin tie, with no loop on the side of the DEC pulley. The plug of IN1 is the one of the new lead, without capacitors. Before step 45, fold the slack of this lead flat behind the DEC motor and stick it there with polyimide tape;
    - do the paper strip test on the XT30 and the fuse holder, as in step 39 of the [Saddle kit guide](../saddle/build.md#close-the-mount), then close the bottom plate.
8. Check the polarity of the supply with a multimeter: nothing protects the mount against a reversed supply any more. For the first power-up, limit the supply to 1 A and check the polarity at the saddle outlet. Only then, set `HEMY_KIT_POWER` to `OFF` and flash.
