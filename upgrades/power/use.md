[Home](../../README.md) · [All upgrades](../README.md) · [Power kit](README.md) · [Buy](buy.md) · [Build](build.md) · **Use** · *[En français](use.fr.md)*

# Use the Power kit

## Every night

1. RA in home position: the line on the flange faces the line on the frame, **without a full turn in between**. Turned by hand? Turn it back the same way, or the wires twist more and more.
2. Look at the tie of the supply cable, then plug it in: **11 to 15 V only**.
3. Hold the telescope when you switch on: the RA brake opens for 1.5 s, and DEC has no brake.

After the first night, then once a year: [check the cables](../rules.md#check-the-cables-before-you-close).

## Change a fuse

| What is dead | Fuse | Value |
|---|---|---|
| everything | F0, on the supply cable, and F3, under the blue cap | **15 A, never more** |
| the saddle | F1, inside | 3 A with the v2.0 saddle, 10 A with the new one |
| the mount | F2, inside | 5 A |

**Hold the telescope and unplug the supply first.** The new fuse blows too? Look for the short circuit.

- **F3:** push the lip of the blue cap. Pull the fuse with a puller 10 mm wide at most. Press the cap until it clicks.
- **F1 and F2:** telescope off, mount lying **with the bottom plate up**. Remove this plate: it alone holds the cradle. Let the board cool. Move the yellow wires, then pull the fuse towards the flange. Before closing, a strip of paper must slide between wires and plate.

## Take the cradle out

1. Bottom plate off, then steps 25 to 27 of [Build](build.md#prepare-the-wires-inside-the-mount). Unplug `IN1`.
2. Cut tie D and the tie of the brake wires.
3. Pull the cradle out by **10 mm, no more**, and cut ties B and C. Leave A.
4. Pull it out by **35 mm at most**. Unplug `INPUT` and `SADDLE`. Free the brake wires.

To put it back: new ties, then [steps 29 to 43](build.md#tie-the-wires-and-push-the-cradle-in) and the [tests](build.md#before-the-telescope). You must hear the RA brake release.

## Go back to v2.0

**Homing kit fitted?** Set `HEMY_KIT_HOMING` to `OFF`. Take the RA sensor bracket off, cut the drop of glue, then take the RA flag off the tube. Homing does not work without the Power kit.

1. Take the cradle out, then the flange. Fit the old one: [step 17 of the v2.0 guide](../../hemy-v2.0/assembly.md#step-17-fit-the-output-flange-and-the-vixen-plate).
2. Make a lead between `IN1` and the saddle, with a **3 A** fuse near the plug: wires 32 to 34 of the [wiring page](../wiring/README.md#all-the-wires). New saddle: its wires are then too short, 85 mm in place of 110.
3. Take your old supply cable back: **F0 is 5 A again.** Nothing stops a reversed supply: check the polarity.
4. Set `HEMY_KIT_POWER` to `OFF` and [flash](../../firmware/README.md).
