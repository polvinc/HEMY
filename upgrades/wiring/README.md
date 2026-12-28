# Wiring diagram

[All upgrades](../README.md) · **Wiring diagram** · [Rules for every upgrade](../rules.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.
>
> Before you connect anything, do all the multimeter checks of this page and of the guides, and have your work checked too. What is not known is marked "to be confirmed".

This page shows every wire of a HEMY v2.0 mount with the Power and Saddle kits: sizes, lengths, pins and fuses. The steps are in the guides: [Power kit](../power/build.md), [Saddle kit](../saddle/build.md) and [wiring of the v2.0 mount](../../hemy-v2.0/wiring.md).

The settings of the Quiet kit change no wire. Its new RA motor can have other colours: see the note below the table of the [motors](#motors). The sensors of the Homing kit have their own drawing, [below](#sensors).

**To print for the workshop:** [all the drawings, the cutting list and the checks in one A3 PDF](wiring-diagram.pdf).

**On this page:** [overview](#overview) · [fuses and currents](#power-according-to-the-kits-fitted) · [paths and ties](#where-the-cables-go) · [lengths](#lengths-marks-and-sleeves) · [cutting list](#cutting-list) · [contacts](#contacts) · [multimeter check](#multimeter-check) · [not known](#what-is-not-known)

## Overview

<img src="pictures/wiring-overview.svg" width="900" alt="Complete wiring diagram: saddle at the top, main board and fuse board in the middle, flange and supply cable at the bottom, with the number, colour, size and length of each wire">

> [!CAUTION]
> **Trap of the PCB09 USB adapter.** If it was made from the file of 23 April 2025, its `GND` pad is joined to nothing: the copper area of the ground is missing. The file of March 2025 is right. Check before you solder the cable: the `GND` pad (cable side) must beep with pin 3, on the back: the **round** one at the end of the board, in the same row as the square one. It is the pin that goes into contact 1 of U13. No beep: solder an insulated wire between the two, then check that `GND` does not beep with `V.USB`. **Never on pin 1, the square one: it is the +5 V.** This repair is essential with the new saddle, because its USB ground is separate from the 12 V ground. See the next drawing and the [known issues of the boards](../../hemy-v2.0/wiring.md#known-issues-of-the-boards).

> [!CAUTION]
> **The IN1 plug has two bare pins.** With the Power kit the power arrives through them: this is the only exception to the rule "the live side is female". Never unplug it with the supply on. It has the same pitch as U13 (USB) and H2 (Wi-Fi): never put this plug there.

## Main board and USB adapter

<img src="pictures/wiring-main-board.svg" width="900" alt="Map of the main board with the place of each connector and of the USB adapter, both faces of this adapter, and the pins of IN1, U13, MOT1, MOT2 and P3">

The adapter goes into `U13` both ways round. The right way round, its pads are above `MOT2` and its hole faces the 11 mm spacer (C23), fitted in the corner of the board in place of the screw. If the hole does not face it, the adapter is the wrong way round: connect nothing. The edge of the adapter passes about 0.1 mm from the DEC motor (calculated): stick polyimide tape on the motor. If it touches, file this edge by 0.2 mm at most.

## Connectors of the kits and of the saddles

<img src="pictures/wiring-connectors.svg" width="900" alt="Twelve connectors of the kits and of the saddles, drawn as you see them when you wire them, with their pins, signals and colours">

The full list of contacts is [below](#contacts). Take care, a square pad does not mean the same thing everywhere: it is − on the fuse board and on IN1, but + on the outlets of the saddle (XT60 and jacks), and +5 V on the pins of the USB adapter. Fuses `F4` and `F5` are soldered on the 12 V board of the new saddle: 5 A each, `F4` for jack J3 and `F5` for jack J4.

## Power, according to the kits fitted

<img src="pictures/wiring-power-variants.svg" width="900" alt="The four ways to feed the mount, with their fuses and currents">

<!-- same: supply-kits -->
**With the Power or the Saddle kit: 11 to 15 V only.** The sockets of the saddle give the voltage of your supply: 19 V would go into your camera.

| Arrangement | F0, cable | F3, inlet | F1, saddle | F2, mount | Saddle, continuous | Total |
|---|---|---|---|---|---|---|
| v2.0 mount alone (built) | **5 A** | – | **3 A**, in line | – | 2.4 A | 5.4 A |
| Power kit with the v2.0 saddle | **15 A** | **15 A** | **3 A** | **5 A** | 2.4 A | 5.4 A |
| Saddle kit without the Power kit | **5 A** | – | **3 A**, in line | – | 2.4 A | 5.4 A |
| The Power and Saddle kits together | **15 A** | **15 A** | **10 A** | **5 A** | 7.5 A | 10.5 A |

Without the Power kit, the total of both is above the 5 A of F0 and of the jack: stay below 5 A in all. The role of each fuse is explained in [the rules](../rules.md#which-fuses-which-current).

At full load, about 0.8 to 0.9 V is lost between the battery and the saddle (calculated, 10.5 A in all, cable of 1.5 m). With an 11 V supply, a device can draw more current: the limits of the table stay the same.

### What changes with each kit

| Point | v2.0 mount alone (built) | Power kit with the v2.0 saddle | Saddle kit without the Power kit | The Power and Saddle kits together |
|---|---|---|---|---|
| **12 V inlet** | `DC1` jack of the main board | XT60 of the flange, then fuse board | `DC1` jack of the main board | XT60 of the flange, then fuse board |
| **Flange wires (5, 6)** | – | white tape 40 mm from the RA tube, cut at 85 mm | – | white tape 40 mm from the RA tube, cut at 85 mm |
| **12 V wires of the saddle** | 35 and 36, up to the IN1 plug | 35 and 36: yellow tape 47 mm from the DEC pulley, cut at 90 mm | 13 and 14: yellow tape 65 mm from the DEC tube, cut at 110 mm | 13 and 14: yellow tape 43 mm from the DEC tube, cut at 85 mm |
| **Tie of this pair** | see the [v2.0 guide](../../hemy-v2.0/wiring.md) | B, slot 3 of the guard | at the tape, on the front brass spacer of the brake: the one nearest to the RA motor | B, slot 3 of the guard |
| **Its connector** | IN1 plug | XT30, on its edge, under the guard | XT30, flat behind the DEC motor, with the F1 holder | XT30, on its edge, under the guard |
| **Braided sleeve** | wires 35 and 36, through the whole DEC shaft | end of the RA tube; wires 35 and 36, through the whole DEC shaft | end of the DEC tube | ends of both tubes |
| **USB cable of the saddle** | v2.0 harness, 37 to 40 | v2.0 harness, 37 to 40, behind the RA motor | 15 to 19, with its loop and the two long ties | 15 to 19, with its loop and the two long ties |
| **Brake wires (28, 29)** | up, between the two motors, with a thin tie | through the window of the cradle, with a small tie | up, between the two motors, with a thin tie | through the window of the cradle, with a small tie |

## Where the cables go

<img src="pictures/wiring-paths.svg" width="900" alt="Section of the mount with the path of the cables, the passages, the zip ties and the lengths">

### Zip ties

Letters A to D are those of the [Power kit guide](../power/build.md#tie-the-wires-and-push-the-cradle-in). The guides give no letter to the other ties. Slot 1, the nearest to the shafts, stays empty.

| Tie | Place | Size | Use |
|---|---|---|---|
| **A** | Slot 2 of the guard | 2.5 × 100 mm | on the bench, tight round the four leads of the fuse board (7 to 10). 37 mm of visible wire is left to INPUT, 29 mm to SADDLE |
| **B** | Slot 3 of the guard | 2.5 × 150 mm | cradle 10 mm out, both tapes at the slot: tight round all **eight** wires, head down |
| **C** | Slot 4 of the guard | 2.5 × 150 mm | loose (1 mm of slack), round the two pairs INPUT and SADDLE only, head up, on the RA motor side. Never below: the RA belt turns there |
| **D** | Brass spacer of the RA motor | 2.5 × 100 mm | cradle fully in: the two flange wires (5 and 6), just before INPUT, above the belt |
| **Brake** | Front of the cradle leg | 2.5 × 100 mm | the two brake wires (28 and 29), flat. They go through the window of the cradle |
| **USB** | Body of the RA motor, one below the other | 3.6 × 300 mm | **two** long ties: both legs of the USB cable. Fit them **before** the cradle, one at mid height of the motor, the other 5 to 7 mm lower, heads in the corner between the bottom plate and lateral plate A. Tighten the upper one first |
| **Motors** | Above the RA motor, under the Teensy | 2.5 × 100 mm | the slack of the motor cables (20 to 27), folded flat, head on the side. Close it once the top plate is screwed on, cut it before you open this plate again. Another tie holds these cables to the spacer of the USB adapter |
| **Drawer** | Under the shelf of the saddle drawer | 2.5 × 100 mm | the jacket of the USB cable alone, tight. The 12 V wires pass in a loop, at least 5 mm below the shelf; a second tie, loose, links them to the USB cable |
| **Arm** | Arm of the flange, in the groove under it | 4 mm at most | supply cable: the tie takes the pull, not the inlet |
| **No Power kit** | Front brass spacer of the brake | 2.5 × 100 mm | only without the Power kit: the 12 V pair (13 and 14), at its yellow tape, above the belt. Of the two front spacers, it is **the one nearest to the RA motor** |

**To tie the wires:** join the connectors with the cradle 35 mm at most from its place. Tighten B with the cradle **10 mm** out, on its two spacers. **To take it apart:** first open the top plate, as in step 15 of the [Power kit guide](../power/build.md#prepare-the-wires-inside-the-mount): without this, a screwdriver does not reach P3. Then cut D and the small tie of the brake wires, pull the cradle out by 10 mm, then cut B and C.

## Lengths, marks and sleeves

For the wires that come out of a tube, two lengths count: the tape, which goes to slot 3 of the guard, and the cut. Measure with the wires straight. The ends to strip are included.

| Wires | Measure from | Tape, middle | Cut at | Accepted | Tie |
|---|---|---|---|---|---|
| 5 and 6, flange | end of the RA tube | white, 40 mm | **85 mm** | mark 39 to 41, cut 84 to 86 mm | B, slot 3 |
| 13 and 14, new saddle with the Power kit | end of the DEC tube | yellow, 43 mm | **85 mm** | mark 42 to 44, cut 84 to 86 mm | B, slot 3 |
| 13 and 14, new saddle without the Power kit | end of the DEC tube | yellow, 65 mm | **110 mm** | no calculated range | front spacer of the brake, the one nearest to the RA motor |
| 35 and 36, v2.0 saddle with the Power kit | face of the DEC pulley | yellow, 47 mm | **90 mm** | the wires rub, at every length | B, slot 3 |
| 15 to 19, USB cable | end of the DEC tube | 44 mm from the end of the jacket | **130 mm**, 10 mm of it stripped | from the upper long tie to the end of the jacket: 44 to 45 mm | two long ties, round the RA motor |
| 7 and 8, fuse board to INPUT | pad of the board | – | **107 mm** | 104 to 110 mm | A, slot 2: 37 mm visible after it |
| 9 and 10, fuse board to SADDLE | pad of the board | – | **92 mm** | 90 to 93 mm | A, slot 2: 29 mm visible after it |
| 11 and 12, fuse board to IN1 | pad of the board | – | **100 mm** | shape not calculated | – |

**Braided sleeve,** PET, 6 mm: one for each 12 V pair, from 20 mm before to 20 mm after the end of the tube. It is compulsory with the Homing kit, and advised without it. Do not put one on the USB cable.

> [!WARNING]
> **With the v2.0 saddle, wires 35 and 36 rub.** This saddle has no tube. At every length calculated, its wires lie on the edge of the bore of the DEC pulley, which turns 100 times faster than the axis. This is already so on the original v2.0 mount. We recommend the Saddle kit. If not, put a braided sleeve on these wires through the whole shaft, and look at them regularly.

The third of the next four drawings is at true size in the PDF. Print that sheet at 100 %, check the 100 mm line with a ruler, then lay your wires on it.

<img src="pictures/wiring-lengths-1.svg" width="900" alt="The wires under the guard, seen from lateral plate A: on the left, cradle 10 mm out and tie B at slot 3; on the right, cradle fully in">

<img src="pictures/wiring-lengths-2.svg" width="900" alt="The eight wires in place, seen from lateral plate A, from the bottom plate and from above, with the ties and the connectors">

<img src="pictures/wiring-lengths-3.svg" width="900" alt="Marks and cuts of each wire: flange 40 and 85 mm, saddle 43 and 85 mm, USB cable 130 mm, leads of the fuse board 107, 92 and 100 mm">

<img src="pictures/wiring-lengths-4.svg" width="900" alt="The USB cable against the RA motor: it leaves the DEC tube, passes under the two long ties, makes a loop at the bottom, passes under both ties again and goes up to the adapter">

<a name="sensors"></a>

## Sensors of the Homing kit (optional)

<img src="pictures/wiring-homing.svg" width="900" alt="Pads H1 of the main board and sensor board of the Homing kit, with the wires of the RA and DEC cables">

These two cables are only for the [Homing kit](../homing/README.md). Without it, leave H1 empty: nothing else changes on this page.

> [!CAUTION]
> **These cables carry 5 V.** Never plug a 3.3 V "Qwiic" module into them. Trust the contacts, not the colours: some cables use other colours.

## Cutting list

The numbers are those of the drawings. Strip, slide the heat-shrink on, then solder, in this order. Copper wire with silicone insulation rated 200 °C, never copper-clad aluminium.

Why 200 °C: inside the mount, eight wires pass together at the foot of the guard. There, an ordinary 16 AWG wire (105 °C) may carry only 12.5 A, less than F3 (15 A). Rated 200 °C, it may carry 17.5 A ([33 CFR 183.425](https://www.law.cornell.edu/cfr/text/33/183.425), table 5 and note 2). F3 protects against a short circuit, not against a small overload: a 15 A fuse does not open at 16.5 A. **Never go above 10.5 A in all**: the printed parts are made for this current.

### Supply cable (Power kit)

| No. | Wire | From | To | Cut to | Heat-shrink | Fuse |
|---|---|---|---|---|---|---|
| 1 | red, 14 AWG | battery, +: to be confirmed | F0 holder, contact 1: as the holder needs | **0.20 m**: at most, as short as possible | 1 piece per joint, plus a sleeve over the whole length | nothing protects it: it is before F0 |
| 2 | red, 14 AWG | F0 holder, contact 2: as the holder needs | XT60H-F plug, +: solder in the cup, strip to its depth | **1.5 m**: at most, wire 1 included | 1 piece per joint | F0 |
| 3 | black, 14 AWG | battery, −: to be confirmed | XT60H-F plug, −: solder in the cup, strip to its depth | **1.5 m**: at most | 1 piece per joint | F0 |

### Flange (Power kit)

| No. | Wire | From | To | Cut to | Heat-shrink | Fuse |
|---|---|---|---|---|---|---|
| 4 | red, 16 AWG | XT60E1-M inlet, +: strip 4 mm, solder in line with the pin | F3 board, IN: strip 4 mm, enter from the back | **42 mm**: 34 mm between the bare ends. Calculated margin: 1 mm at most. Try first with a scrap of the same wire; 44 mm if it pulls | 1 piece, XT60 end | F0 |
| 5 | red, 16 AWG | F3 board, OUT: strip 4 mm, enter from the back | INPUT, MR30-FB, contact 1: strip 4 mm | **0.26 m**: then **white** tape **40 mm** from the end of the RA tube (39 to 41 mm), and cut at **85 mm** (84 to 86 mm) | 1 piece, connector end | F3 |
| 6 | black, 16 AWG | XT60E1-M inlet, −: solder along the pin, not in line with it; length to strip: to be confirmed | INPUT, MR30-FB, contact 3: strip 4 mm | **0.24 m**: then **white** tape **40 mm** from the end of the RA tube (39 to 41 mm), and cut at **85 mm** (84 to 86 mm) | 1 piece at each end | F3 |

Wire 4 is the only + wire behind the inlet that F3 does not protect: do not make it longer than 44 mm.

**Before you solder the MR30,** pass wires 5 and 6 through the RA tube. Slide 40 mm of braided sleeve on, half of it inside the tube. Stick the white tape, cut the wires, then slide the black cap and the heat-shrink on. Keep the other half of the pair plugged in while you solder: it holds the contacts straight.

### Fuse board (Power kit)

| No. | Wire | From | To | Cut to | Heat-shrink | Fuse |
|---|---|---|---|---|---|---|
| 7 | red, 16 AWG | INPUT, MR30-M, contact 1: solder in the cup, strip to its depth | fuse board, `IN` +: strip about 5 mm, bend by 90° | **107 mm**: 104 to 110 mm accepted. Bend **up** by about 30°, right at the cap of INPUT | 1 piece, connector end: the first 10 mm of the wire | F3 |
| 8 | black, 16 AWG | INPUT, MR30-M, contact 3: solder in the cup, strip to its depth | fuse board, `IN` −: strip about 5 mm, bend by 90° | **107 mm**: 104 to 110 mm accepted. Bend **up** by about 30°, right at the cap of INPUT | 1 piece, connector end: the first 10 mm of the wire | F3 |
| 9 | red, 16 AWG | fuse board, `SADDLE` +: strip about 5 mm, bend by 90° | SADDLE, XT30U-F, +: solder in the cup, strip to its depth | **92 mm**: 90 to 93 mm accepted | 1 piece, connector end | F1 |
| 10 | black, 16 AWG | fuse board, `SADDLE` −: strip about 5 mm, bend by 90° | SADDLE, XT30U-F, −: solder in the cup, strip to its depth | **92 mm**: 90 to 93 mm accepted | 1 piece, connector end | F1 |
| 11 | red, 18 AWG | fuse board, `IN1` +: strip about 5 mm, bend by 90° | IN1 plug, contact 2: solder to the plug, with the two capacitors; length to strip: to be confirmed | **100 mm**: top plate open by 60 mm at most, like a door | 1 piece, connector end | F2 |
| 12 | black, 18 AWG | fuse board, `IN1` −: strip about 5 mm, bend by 90° | IN1 plug, contact 1: solder to the plug, with the two capacitors; length to strip: to be confirmed | **100 mm**: top plate open by 60 mm at most, like a door | 1 piece, connector end | F2 |

**Before you solder the MR30,** put the black cap and the heat-shrink on wires 7 and 8, the other half plugged in. Between wires 11 and 12, at the plug: 100 µF 35 V (striped leg on the −) and 10 µF 50 V.

With wires 11 and 12 plugged in, open the top plate by **60 mm** at most, like a door with its hinge on the saddle side (calculated). To open it more, first unplug the supply, free the wires from their clip, under the screw of the Teensy, then unplug the IN1 plug.

**With the [IN1 plug board](../power/in1-plug.md)** (option, prototype), wires 11 and 12 are another lead: 20 AWG, 110 mm, without capacitors, because they are on the board. Follow its page.

### Saddle, 12 V (Saddle kit)

| No. | Wire | From | To | Cut to | Heat-shrink | Fuse |
|---|---|---|---|---|---|---|
| 13 | red, 16 AWG | SADDLE, XT30U-M, +: solder in the cup, strip to its depth | 12 V board, W1: strip 3 mm, enter from below, solder on top, 1.4 mm at most above the board | **0.30 m**: then, with the Power kit, **yellow** tape **43 mm** from the end of the DEC tube (42 to 44 mm), and cut at **85 mm** (84 to 86 mm). Without this kit: start from 0.35 m, tape at 65 mm, cut at 110 mm | 1 piece, connector end | F1 |
| 14 | black, 16 AWG | SADDLE, XT30U-M, −: solder in the cup, strip to its depth | 12 V board, W2: strip 3 mm, enter from below, solder on top, 1.4 mm at most above the board | **0.30 m**: then, with the Power kit, **yellow** tape **43 mm** from the end of the DEC tube (42 to 44 mm), and cut at **85 mm** (84 to 86 mm). Without this kit: start from 0.35 m, tape at 65 mm, cut at 110 mm | 1 piece, connector end | F1 |

**In this order:** solder the wires to the 12 V board, pass them through the DEC tube, slide 40 mm of braided sleeve on, half of it inside the tube, stick the yellow tape, cut the wires, slide the heat-shrink on, then solder the XT30. The boards do not go through the tube.

**Before you pull the drawer out,** unplug the supply and free the wires: it needs 25 mm of travel, and the tied wires do not give it. See [Take the drawer out](../saddle/use.md#take-the-drawer-out-with-the-power-kit), in the Saddle kit guide.

### Saddle, USB (Saddle kit)

| No. | Wire | From | To | Cut to | Heat-shrink | Fuse |
|---|---|---|---|---|---|---|
| 15 | braid, 28 AWG | USB board, P1 `BRAID`: cut flush under the board | PCB09 adapter, `GND`: on the same pad as wire 16 | **0.30 m**: one shielded cable, 28AWG/1P + 28AWG/2C, 4.7 mm in diameter at most. Pass it through the DEC tube, then cut it **130 mm** from the end of the tube, 10 mm of it stripped | 1 piece over the braid, at each end | no current in normal use |
| 16 | black, 28 AWG | USB board, P2 `GND`: cut flush under the board | PCB09 adapter, `GND`: strip 10 mm | same cable | to be confirmed | no fuse: if wire 14 breaks, the current of the saddle can go through here |
| 17 | green, 28 AWG | USB board, P3 `D+`: cut flush under the board | PCB09 adapter, `D+`: strip 10 mm | same cable | to be confirmed | signal |
| 18 | white, 28 AWG | USB board, P4 `D-`: cut flush under the board | PCB09 adapter, `D-`: strip 10 mm | same cable | to be confirmed | signal |
| 19 | red, 28 AWG | USB board, P5 `+5V`: cut flush under the board | PCB09 adapter, `V.USB`: strip 10 mm | same cable | to be confirmed | no fuse: only the computer limits the current |

**First check the colours of your cable with a multimeter:** some cables do not follow the standard. Pass the cable through the DEC tube before you solder its second end.

Between the long ties and the adapter, the cable has no slack: cut both ties before you open the top plate.

At the USB board, remove about 20 mm of jacket (calculated), then trim each wire to its pad. For the shield, use the bare drain wire if there is one. If not, solder a short insulated 28 AWG wire to the braid: twisted, it is about 1 mm thick, and the hole is only 0.9 mm. At the adapter (1.1 mm holes), join it to the black wire before the hole.

<a name="motors"></a>

### Motors, brake and antennas (all mounts)

| No. | Wire | From | To | Cut to | Heat-shrink | Fuse |
|---|---|---|---|---|---|---|
| 20 | blue, size to be confirmed | RA motor, B−: comes out of the motor | MOT1, contact 1: terminal screw; length to strip: to be confirmed | **≈ 150 mm**: wire supplied with the motor (300 mm according to sellers). 150 mm is enough with the plate lifted by 100 mm (calculated). To rest it beside the mount, you need more (not calculated) | none | limited by the TMC5160 driver |
| 21 | red, size to be confirmed | RA motor, B+: comes out of the motor | MOT1, contact 2: terminal screw; length to strip: to be confirmed | as wire 20 | none | limited by the TMC5160 driver |
| 22 | black, size to be confirmed | RA motor, A+: comes out of the motor | MOT1, contact 3: terminal screw; length to strip: to be confirmed | as wire 20 | none | limited by the TMC5160 driver |
| 23 | green, size to be confirmed | RA motor, A−: comes out of the motor | MOT1, contact 4: terminal screw; length to strip: to be confirmed | as wire 20 | none | limited by the TMC5160 driver |
| 24 | blue, size to be confirmed | DEC motor, B−: comes out of the motor | MOT2, contact 1: terminal screw; length to strip: to be confirmed | as wire 20 | none | limited by the TMC5160 driver |
| 25 | red, size to be confirmed | DEC motor, B+: comes out of the motor | MOT2, contact 2: terminal screw; length to strip: to be confirmed | as wire 20 | none | limited by the TMC5160 driver |
| 26 | black, size to be confirmed | DEC motor, A+: comes out of the motor | MOT2, contact 3: terminal screw; length to strip: to be confirmed | as wire 20 | none | limited by the TMC5160 driver |
| 27 | green, size to be confirmed | DEC motor, A−: comes out of the motor | MOT2, contact 4: terminal screw; length to strip: to be confirmed | as wire 20 | none | limited by the TMC5160 driver |
| 28 | yellow, size to be confirmed | brake, contact 1: comes out of the brake | P3, contact 1: terminal screw, either way round | wire supplied with the brake: do not shorten it. 120 mm at least to open the plate by 60 mm like a door, 135 mm to pull the cradle out by 35 mm with the plate closed (calculated) | 1 piece of 15 mm over both wires together, where they leave the brake. In an assembled mount: soft sleeve, no heat | limited by the brake driver |
| 29 | yellow, size to be confirmed | brake, contact 2: comes out of the brake | P3, contact 2: terminal screw, either way round | as wire 28 | the same as for wire 28 | limited by the brake driver |
| 30 | coaxial, supplied | GPS antenna: fixed to the antenna | JP1: clip the U.FL before the Wi-Fi module | cable of the antenna: 100 mm according to the distributor | none | signal |
| 31 | coaxial, supplied | SMA socket: SMA nut | Wi-Fi module: clip the U.FL on the module, not on JP1 | cable C16: 150 mm, ready made | none | signal |

With the new RA motor of the Quiet kit, the colours of wires 20 to 23 can differ. Find its two coils with a multimeter, as in [its guide](../quiet/motor.md#replace-the-ra-motor): one goes to contacts 1 and 2 of MOT1, the other to contacts 3 and 4.

### Lead from IN1 to the XT30 (Saddle kit without the Power kit)

| No. | Wire | From | To | Cut to | Heat-shrink | Fuse |
|---|---|---|---|---|---|---|
| 32 | red, 18 AWG | IN1 plug, contact 2: length to strip: to be confirmed | F1 holder, contact 1: as the holder needs | to be confirmed: F1 as close to the plug as possible | 1 piece per joint | F0 |
| 33 | red, 18 AWG | F1 holder, contact 2: as the holder needs | SADDLE, XT30U-F, +: solder in the cup, strip to its depth | to be measured: just long enough to plug IN1 in with the top plate open beside the mount | 1 piece per joint | F1 |
| 34 | black, 18 AWG | IN1 plug, contact 1: length to strip: to be confirmed | SADDLE, XT30U-F, −: solder in the cup, strip to its depth | to be measured: just long enough to plug IN1 in with the top plate open beside the mount | 1 piece per joint | F1 |

### Harness of the v2.0 saddle

| No. | Wire | From | To | Cut to | Heat-shrink | Fuse |
|---|---|---|---|---|---|---|
| 35 | colour to be confirmed, size to be confirmed | old saddle, H1, contact 4 | IN1 plug, contact 2 | existing. With the Power kit: yellow tape **47 mm** from the face of the DEC pulley, cut at **90 mm**. See the warning below the table | – | F1, in line, to be added |
| 36 | colour to be confirmed, size to be confirmed | old saddle, H1, contact 1 | IN1 plug, contact 1 | existing. With the Power kit: yellow tape **47 mm** from the face of the DEC pulley, cut at **90 mm**. See the warning below the table | – | F1 |
| 37 | colour to be confirmed, size to be confirmed | old saddle, H1, contact 2 | PCB09 adapter, `GND` | existing, to be measured | – | no fuse: if wire 36 breaks, the current of the saddle goes through here |
| 38 | blue, size to be confirmed | old saddle, H1, contact 3 | PCB09 adapter, `D+` | existing, to be measured | – | signal |
| 39 | yellow, size to be confirmed | old saddle, H1, contact 6 | PCB09 adapter, `D-` | existing, to be measured | – | signal |
| 40 | colour to be confirmed, size to be confirmed | old saddle, H1, contact 5 | PCB09 adapter, `V.USB` | existing, to be measured | – | no fuse: only the computer limits the current |

**These wires rub** on the edge of the bore of the DEC pulley, at every length (calculated). We recommend the Saddle kit. If not, put a braided sleeve on wires 35 and 36 through the whole shaft, and look at them regularly.

With the Power kit, wires 35 and 36 no longer go to the IN1 plug: they end on the XT30U-M of the SADDLE pair, and F1 is on the fuse board.

### Home sensors (Homing kit, optional)

| No. | Wire | From | To | Cut to | Heat-shrink | Fuse |
|---|---|---|---|---|---|---|
| 41 | black, size to be confirmed | RA sensor, J1, contact 1: plug already fitted | H1, main board, contact 1: solder | **0.25 m**: cable with a JST SH plug, cut to 250 mm | 1 piece of 1 mm | 5 V of the main board |
| 42 | red, size to be confirmed | RA sensor, J1, contact 2: plug already fitted | H1, main board, contact 7: solder | **0.25 m**: cable with a JST SH plug, cut to 250 mm | 1 piece of 1 mm | 5 V of the main board |
| 43 | yellow, size to be confirmed | RA sensor, J1, contact 4: plug already fitted | H1, main board, contact 3: solder | **0.25 m**: cable with a JST SH plug, cut to 250 mm | 1 piece of 1 mm | 5 V of the main board |
| 44 | black, size to be confirmed | DEC sensor, J1, contact 1: plug already fitted | H1, main board, contact 2: solder | **0.20 m**: cable with a JST SH plug, cut to 200 mm | 1 piece of 1 mm | 5 V of the main board |
| 45 | red, size to be confirmed | DEC sensor, J1, contact 2: plug already fitted | H1, main board, contact 8: solder | **0.20 m**: cable with a JST SH plug, cut to 200 mm | 1 piece of 1 mm | 5 V of the main board |
| 46 | yellow, size to be confirmed | DEC sensor, J1, contact 4: plug already fitted | H1, main board, contact 4: solder | **0.20 m**: cable with a JST SH plug, cut to 200 mm | 1 piece of 1 mm | 5 V of the main board |

Cut the plug off one end of each cable and keep 250 mm for RA, 200 mm for DEC. The fourth wire, often blue, is not used: cut it short and insulate it.

**Total of the lengths to cut,** with no spare. The 14 AWG wires are for the supply cable:

| Wire | Power kit alone | Saddle kit alone, without wires 32 to 34 | Power + Saddle |
|---|---|---|---|
| 14 AWG, red | 1.5 m at most | – | 1.5 m at most |
| 14 AWG, black | 1.5 m at most | – | 1.5 m at most |
| 16 AWG, red | 0.51 m | 0.35 m | 0.81 m |
| 16 AWG, black | 0.44 m | 0.35 m | 0.74 m |
| 18 AWG, red | 100 mm | – | 100 mm |
| 18 AWG, black | 100 mm | – | 100 mm |
| shielded USB cable | – | 0.30 m | 0.30 m |

<a name="contacts"></a>

## All the contacts

**IN1, main board**<br>female, 2 contacts, 2.54 mm pitch, no key. Seen: as on the map of the board: motor terminals on the left, power switch at the bottom right.

| Contact | Signal | Wire |
|---|---|---|
| 2, on the left | +12 V | 11, red; 32, red |
| 1, on the right, square pad, switch side | ground | 12, black; 34, black |

**U13, main board**<br>female, 2 × 2 contacts, 2.54 mm pitch. Seen: as on the map of the board: motor terminals on the left, power switch at the bottom right.

| Contact | Signal | Wire |
|---|---|---|
| 1, top left | ground | 15, braid; 16, black |
| 2, top right | D+ | 17, green |
| 3, bottom left | +5 V | 19, red |
| 4, bottom right | D− | 18, white |

**USB adapter PCB09, cable pads**<br>4 holes of 1.1 mm (USB2), soldered wires. Seen: face marked USB2, text the right way up: GND is at the bottom left, square.

| Contact | Signal | Wire |
|---|---|---|
| GND | USB ground | 15, braid; 16, black |
| D+ | D+ | 17, green |
| V.USB | +5 V | 19, red |
| D- | D− | 18, white |

**USB adapter PCB09, pins to U13**<br>4 male pins (H1), on the back, 2.54 mm pitch. Their numbers are not those of U13. Seen: from the back, face marked H1, text the right way up.

| Contact | Signal | Wire |
|---|---|---|
| 3, round, bottom right, at the end of the board | USB ground | 15, braid; 16, black |
| 4, top right | D+ | 17, green |
| 1, **square**, bottom left | +5 V | 19, red |
| 2, top left | D− | 18, white |

**MOT1 (RA), main board**<br>screw terminal, 4 ways, 2.54 mm pitch, 18 to 26 AWG wire. Seen: as on the map of the board: motor terminals on the left, power switch at the bottom right.

| Contact | Signal | Wire |
|---|---|---|
| 4, at the top | A− (1B) | 23, green |
| 3 | A+ (1A) | 22, black |
| 2 | B+ (2A) | 21, red |
| 1, at the bottom, square pad | B− (2B) | 20, blue |

**MOT2 (DEC), main board**<br>screw terminal, 4 ways, 2.54 mm pitch, 18 to 26 AWG wire. Seen: as on the map of the board: motor terminals on the left, power switch at the bottom right.

| Contact | Signal | Wire |
|---|---|---|
| 4, at the top | A− (1B) | 27, green |
| 3 | A+ (1A) | 26, black |
| 2 | B+ (2A) | 25, red |
| 1, at the bottom, square pad | B− (2B) | 24, blue |

**P3, Brake Driver 1.1 board**<br>screw terminal, 2 ways, 2.54 mm pitch, 18 to 24 AWG wire. Seen: as on the map of the board: motor terminals on the left, power switch at the bottom right.

| Contact | Signal | Wire |
|---|---|---|
| 2, on the left | switched output | 29, yellow |
| 1, on the right | about 23 V | 28, yellow |

**Supply cable plug**<br>XT60H-F, female: the live side. Seen: face where the other half goes in.

| Contact | Signal | Wire |
|---|---|---|
| square end | +12 V | 2, red |
| chamfered end | ground | 3, black |

**Flange inlet**<br>XT60E1-M, male. Seen: from outside, mount above the flange.

| Contact | Signal | Wire |
|---|---|---|
| square end, towards the centre of the flange | +12 V | 4, red |
| chamfered end, towards the outside | ground | 6, black |

**Inlet fuse board F3**<br>2.0 mm holes, soldered wires. Seen: parts side, IN mark at the top left.

| Contact | Signal | Wire |
|---|---|---|
| IN | + from the XT60 | 4, red |
| F3, left | input contact | – |
| F3, right | output contact | – |
| OUT | + to the RA tube | 5, red |

**INPUT, flange half**<br>MR30-FB, female: the live side. Seen: face where the other half goes in.

| Contact | Signal | Wire |
|---|---|---|
| 1, alone, beyond the groove | +12 V | 5, red |
| 2, in the middle | empty | – |
| 3, at the other end | ground | 6, black |

**INPUT, fuse board half**<br>MR30-M, male. Seen: face where the other half goes in.

| Contact | Signal | Wire |
|---|---|---|
| 1, alone, beyond the groove | +12 V | 7, red |
| 2, in the middle | empty | – |
| 3, at the other end | ground | 8, black |

**Fuse board**<br>2.0 mm holes (SADDLE, IN) and 1.5 mm holes (IN1), soldered wires. Seen: parts towards you, fuses at the bottom, the six pads on the left edge.

| Contact | Signal | Wire |
|---|---|---|
| SADDLE + | + of the saddle, after F1 | 9, red |
| SADDLE − | ground | 10, black |
| IN − | ground | 8, black |
| IN + | + from the flange | 7, red |
| IN1 − | ground | 12, black |
| IN1 + | + of the mount, after F2 | 11, red |
| F1, left | output to SADDLE + | – |
| F1, right | power arrives here | – |
| F2, left | output to IN1 + | – |
| F2, right | power arrives here | – |

**SADDLE, supply half**<br>XT30U-F, female: the live side. Seen: face where the other half goes in.

| Contact | Signal | Wire |
|---|---|---|
| square end, moulded + | +12 V | 9, red; 33, red |
| chamfered end | ground | 10, black; 34, black |

**SADDLE, saddle half**<br>XT30U-M, male. Seen: face where the other half goes in.

| Contact | Signal | Wire |
|---|---|---|
| square end | +12 V | 13, red |
| chamfered end | ground | 14, black |

**12 V board of the new saddle**<br>2.0 mm holes, soldered wires. Seen: top face, front edge (outlets) towards you.

| Contact | Signal | Wire |
|---|---|---|
| W1, on the left | +12 V | 13, red |
| W2, on the right | ground | 14, black |

**XT60 outlet of the new saddle (J2)**<br>XT60PW-F, female. Seen: from outside.

| Contact | Signal | Wire |
|---|---|---|
| square end, on the left | +12 V | – |
| rounded end, on the right | ground | – |

**Jack J3 of the new saddle**<br>5.5 × 2.1 mm, 4 A at most. Seen: from outside, next to the XT60.

| Contact | Signal | Wire |
|---|---|---|
| centre | +12 V | – |
| sleeve | ground | – |

**Jack J4 of the new saddle**<br>5.5 × 2.1 mm, 4 A at most. Seen: from outside, at the right end.

| Contact | Signal | Wire |
|---|---|---|
| centre | +12 V | – |
| sleeve | ground | – |

**USB board of the new saddle**<br>0.9 mm holes, 2.0 mm pitch, soldered wires. Seen: parts side, USB-C at the front, row of pads on the left.

| Contact | Signal | Wire |
|---|---|---|
| BRAID | shield | 15, braid |
| GND | USB ground | 16, black |
| D+ | D+ | 17, green |
| D- | D− | 18, white |
| +5V | +5 V | 19, red |
| metal shell of the USB-C socket | USB ground | – |

**Old v2.0 saddle (PCB07), H1**<br>2 × 3 holes, 2.54 mm pitch, on the back of the board. Seen: back of the board, sockets at the bottom.

| Contact | Signal | Wire |
|---|---|---|
| 1, top left, square pad | ground | 36, to be confirmed |
| 2, top right | ground | 37, to be confirmed |
| 3, middle left | D+ | 38, blue |
| 4, middle right | +12 V | 35, to be confirmed |
| 5, bottom left | +5 V | 40, to be confirmed |
| 6, bottom right | D− | 39, yellow |

**H1, main board**<br>8 pads to solder, between the terminals of both motors. Seen: as on the map of the board: motor terminals on the left, power switch at the bottom right.

| Contact | Signal | Wire |
|---|---|---|
| 1, the only square one | ground | 41, black |
| 2 | ground | 44, black |
| 3 | signal, RA sensor | 43, yellow |
| 4 | signal, DEC sensor | 46, yellow |
| 5 | empty | – |
| 6 | empty | – |
| 7 | +5 V | 42, red |
| 8 | +5 V | 45, red |

**RA sensor board, J1**<br>JST SH, 4 contacts, 1.0 mm pitch. Seen: parts side, contact 1 next to the end of the board.

| Contact | Signal | Wire |
|---|---|---|
| 1 | ground | 41, black |
| 2 | +5 V | 42, red |
| 3 | empty | – |
| 4 | signal | 43, yellow |

**DEC sensor board, J1**<br>JST SH, 4 contacts, 1.0 mm pitch. Seen: parts side, contact 1 next to the end of the board.

| Contact | Signal | Wire |
|---|---|---|
| 1 | ground | 44, black |
| 2 | +5 V | 45, red |
| 3 | empty | – |
| 4 | signal | 46, yellow |

## Multimeter check

Supply unplugged, multimeter on "continuity". The expected answers are worked out from the cutting list. The guides also give the checks with the power on.

### Supply cable

Battery unplugged, F0 in place.

| Between | and | Expected | Remark |
|---|---|---|---|
| battery, + | XT60H-F plug, + | **beep** | without the fuse, the beep must stop |
| battery, − | XT60H-F plug, − | **beep** |  |
| battery, + | XT60H-F plug, − | no beep |  |
| XT60H-F plug, + | XT60H-F plug, − | no beep |  |

Battery: touch the terminal or the plug of the cable, never the battery itself.

### Flange on the bench, without F3

F3 is out.

| Between | and | Expected | Remark |
|---|---|---|---|
| XT60E1-M inlet, + | INPUT, MR30-FB, contact 1 | no beep | a beep: F3 is bypassed, do not go on |
| XT60E1-M inlet, − | INPUT, MR30-FB, contact 3 | **beep** |  |
| XT60E1-M inlet, + | XT60E1-M inlet, − | no beep |  |
| INPUT, MR30-FB, contact 2 | INPUT, MR30-FB, contact 1 | no beep |  |
| INPUT, MR30-FB, contact 2 | INPUT, MR30-FB, contact 3 | no beep |  |
| F3, left contact | bare metal of the flange | no beep | touch the flange inside a threaded M5 hole |
| F3, right contact | bare metal of the flange | no beep |  |
| XT60E1-M inlet, − | bare metal of the flange | no beep |  |

### Flange on the bench, with F3

F3 is in place.

| Between | and | Expected | Remark |
|---|---|---|---|
| XT60E1-M inlet, + | INPUT, MR30-FB, contact 1 | **beep** |  |

### Fuse board and its leads, without F1 and F2

Nothing is plugged in, F1 and F2 are out.

| Between | and | Expected | Remark |
|---|---|---|---|
| INPUT, MR30-M, contact 1 | fuse board, `IN` + | **beep** |  |
| INPUT, MR30-M, contact 3 | fuse board, `IN` − | **beep** |  |
| INPUT, MR30-M, contact 2 | INPUT, MR30-M, contact 1 | no beep |  |
| INPUT, MR30-M, contact 2 | INPUT, MR30-M, contact 3 | no beep |  |
| INPUT, MR30-M, contact 1 | INPUT, MR30-M, contact 3 | no beep |  |
| INPUT, MR30-M, contact 1 | F1, right contact | no beep | and not 0 Ω: otherwise the Pololu module is the wrong way round |
| INPUT, MR30-M, contact 3 | SADDLE, XT30U-F, − | **beep** |  |
| INPUT, MR30-M, contact 3 | IN1 plug, contact 1 | **beep** |  |
| F1, left contact | SADDLE, XT30U-F, + | **beep** |  |
| F2, left contact | IN1 plug, contact 2 | **beep** |  |
| F1, left contact | F1, right contact | no beep |  |
| F2, left contact | F2, right contact | no beep |  |
| SADDLE, XT30U-F, + | SADDLE, XT30U-F, − | no beep |  |
| IN1 plug, contact 2 | IN1 plug, contact 1 | no beep | a very short beep is normal: the capacitors charge |

Then set the multimeter to "diode": red lead on `IN` +, black lead on the right-hand contact of F1. Expected: about 0.4 to 0.7 V, and nothing with the leads swapped. This proves that the Pololu module is the right way round.

### New saddle, USB wires

Lid of the drawer still off, adapter soldered, nothing plugged in. These are the only checks that show two swapped USB wires.

| Between | and | Expected | Remark |
|---|---|---|---|
| USB board, P2 `GND` | PCB09 adapter, `GND` | **beep** |  |
| USB board, P3 `D+` | PCB09 adapter, `D+` | **beep** |  |
| USB board, P4 `D-` | PCB09 adapter, `D-` | **beep** |  |
| USB board, P5 `+5V` | PCB09 adapter, `V.USB` | **beep** |  |
| USB board, P1 `BRAID` | PCB09 adapter, `GND` | **beep** |  |
| PCB09 adapter, `GND` | PCB09 adapter, back side, contact 3 | **beep** | no beep: adapter without ground, see the PCB09 trap |
| PCB09 adapter, `V.USB` | PCB09 adapter, `GND` | no beep |  |
| PCB09 adapter, `D+` | PCB09 adapter, `D-` | no beep |  |
| PCB09 adapter, `D+` | PCB09 adapter, `GND` | no beep |  |
| PCB09 adapter, `D-` | PCB09 adapter, `GND` | no beep |  |
| PCB09 adapter, `V.USB` | PCB09 adapter, `D+` | no beep |  |
| PCB09 adapter, `V.USB` | PCB09 adapter, `D-` | no beep |  |

The braid and the black wire join the same pads: the multimeter does not show if one of the two is cut. Pull gently on each.

### New saddle, 12 V

Drawer closed, adapter soldered, nothing plugged in.

| Between | and | Expected | Remark |
|---|---|---|---|
| SADDLE, XT30U-M, + | XT60 outlet, + | **beep** |  |
| SADDLE, XT30U-M, + | jack J3, centre | **beep** |  |
| SADDLE, XT30U-M, + | jack J4, centre | **beep** |  |
| SADDLE, XT30U-M, − | XT60 outlet, − | **beep** |  |
| SADDLE, XT30U-M, − | jack J3, sleeve | **beep** |  |
| SADDLE, XT30U-M, − | jack J4, sleeve | **beep** |  |
| SADDLE, XT30U-M, + | SADDLE, XT30U-M, − | no beep |  |
| shell of the USB-C socket of the saddle | PCB09 adapter, `GND` | **beep** |  |
| SADDLE, XT30U-M, + | PCB09 adapter, `V.USB` | no beep | a beep: 12 V would go into the Teensy, do not plug it in |
| SADDLE, XT30U-M, + | PCB09 adapter, `D+` | no beep |  |
| SADDLE, XT30U-M, + | PCB09 adapter, `D-` | no beep |  |
| SADDLE, XT30U-M, + | PCB09 adapter, `GND` | no beep |  |
| SADDLE, XT30U-M, − | PCB09 adapter, `GND` | no beep | here, the two grounds are separate |

### Lead from IN1 to the XT30 (Saddle kit without the Power kit)

Nothing is plugged in, 3 A fuse in place.

| Between | and | Expected | Remark |
|---|---|---|---|
| IN1 plug, contact 2 | SADDLE, XT30U-F, + | **beep** | without the fuse, the beep must stop |
| IN1 plug, contact 1 | SADDLE, XT30U-F, − | **beep** |  |
| IN1 plug, contact 2 | IN1 plug, contact 1 | no beep |  |

Then plug in the XT30 and the IN1 plug, without the USB adapter. The centre of the `DC1` jack must beep with the + of the XT60 outlet of the saddle, and its sleeve with the −. This centre must beep with no pad of the adapter.

### v2.0 saddle with its new XT30 (Power kit without the Saddle kit)

Nothing is plugged in. For the v2.0 mount alone, see the [v2.0 wiring guide](../../hemy-v2.0/wiring.md#saddle-harness).

| Between | and | Expected | Remark |
|---|---|---|---|
| SADDLE, XT30U-M, + | old jack, centre | **beep** |  |
| SADDLE, XT30U-M, − | old jack, sleeve | **beep** |  |
| SADDLE, XT30U-M, + | SADDLE, XT30U-M, − | no beep |  |
| SADDLE, XT30U-M, + | PCB09 adapter, `V.USB` | no beep | a beep: 12 V would go into the Teensy, do not plug it in |
| SADDLE, XT30U-M, + | PCB09 adapter, `D+` | no beep |  |
| SADDLE, XT30U-M, + | PCB09 adapter, `D-` | no beep |  |
| SADDLE, XT30U-M, + | PCB09 adapter, `GND` | no beep |  |
| PCB09 adapter, `GND` | old jack, sleeve | **beep** | here, the two grounds are joined |
| old saddle, H1, contact 3 | PCB09 adapter, `D+` | **beep** |  |
| old saddle, H1, contact 5 | PCB09 adapter, `V.USB` | **beep** |  |
| old saddle, H1, contact 6 | PCB09 adapter, `D-` | **beep** |  |
| PCB09 adapter, `GND` | PCB09 adapter, back side, contact 3 | **beep** | no beep: adapter without ground, see the PCB09 trap |
| PCB09 adapter, `V.USB` | PCB09 adapter, `GND` | no beep |  |
| PCB09 adapter, `D+` | PCB09 adapter, `D-` | no beep |  |
| PCB09 adapter, `D+` | PCB09 adapter, `GND` | no beep |  |
| PCB09 adapter, `D-` | PCB09 adapter, `GND` | no beep |  |
| PCB09 adapter, `V.USB` | PCB09 adapter, `D+` | no beep |  |
| PCB09 adapter, `V.USB` | PCB09 adapter, `D-` | no beep |  |

### Whole harness, the Power and Saddle kits

F1, F2 and F3 are in place. Everything is plugged in, except the USB adapter, which stays out of U13. The supply stays unplugged. Do it again after you turn DEC from −180° to +180°, and just before you plug the adapter in: in the Saddle kit guide, between steps 29 and 30.

| Between | and | Expected | Remark |
|---|---|---|---|
| XT60E1-M inlet, − | XT60 outlet, − | **beep** |  |
| F1, right contact | XT60 outlet, + | **beep** |  |
| F2, right contact | DC1, centre | **beep** |  |
| XT60E1-M inlet, + | XT60 outlet, + | no beep | normal: the Pololu module is between them |
| XT60E1-M inlet, + | XT60E1-M inlet, − | no beep |  |
| F1, right contact | XT60E1-M inlet, − | no beep | a very short beep is normal: the capacitors charge |
| F1, right contact | PCB09 adapter, `V.USB` | no beep | a beep: 12 V would go into the Teensy, do not plug it in |
| F1, right contact | PCB09 adapter, `D+` | no beep |  |
| F1, right contact | PCB09 adapter, `D-` | no beep |  |
| F1, right contact | PCB09 adapter, `GND` | no beep |  |
| XT60E1-M inlet, − | PCB09 adapter, `GND` | no beep | here, the two grounds are separate |
| XT60E1-M inlet, + | bare metal of the mount | no beep | touch a brass spacer or a threaded hole |
| F1, right contact | bare metal of the mount | no beep |  |
| XT60E1-M inlet, − | bare metal of the mount | to be confirmed | a beep is possible: the ground of the main board may touch the metal |

With the v2.0 saddle, do the same checks on its jack. Only one answer changes: the − of the inlet beeps with `GND` of the adapter.

### Sensors of the Homing kit

Supply unplugged. Each cable is soldered to H1 and plugged into its sensor board. Touch the tails of `J1`, on the sensor board.

| Between | and | Expected | Remark |
|---|---|---|---|
| RA sensor, J1, contact 1 | H1, main board, contact 1 | **beep** |  |
| RA sensor, J1, contact 2 | H1, main board, contact 7 | **beep** |  |
| RA sensor, J1, contact 3 | H1, main board, contact 1 | no beep |  |
| RA sensor, J1, contact 3 | H1, main board, contact 7 | no beep |  |
| RA sensor, J1, contact 3 | H1, main board, contact 3 | no beep |  |
| RA sensor, J1, contact 4 | H1, main board, contact 3 | **beep** |  |
| DEC sensor, J1, contact 1 | H1, main board, contact 2 | **beep** |  |
| DEC sensor, J1, contact 2 | H1, main board, contact 8 | **beep** |  |
| DEC sensor, J1, contact 3 | H1, main board, contact 2 | no beep |  |
| DEC sensor, J1, contact 3 | H1, main board, contact 8 | no beep |  |
| DEC sensor, J1, contact 3 | H1, main board, contact 4 | no beep |  |
| DEC sensor, J1, contact 4 | H1, main board, contact 4 | **beep** |  |
| H1, main board, contact 1 | H1, main board, contact 2 | **beep** | normal: both are ground |
| H1, main board, contact 7 | H1, main board, contact 8 | **beep** | normal: both are +5 V |
| H1, main board, contact 1 | H1, main board, contact 7 | no beep |  |
| H1, main board, contact 1 | H1, main board, contact 3 | no beep |  |
| H1, main board, contact 3 | H1, main board, contact 4 | no beep |  |
| H1, main board, contact 3 | H1, main board, contact 5 | no beep |  |
| H1, main board, contact 2 | H1, main board, contact 4 | no beep |  |
| H1, main board, contact 4 | H1, main board, contact 6 | no beep |  |
| H1, main board, contact 5 | H1, main board, contact 7 | no beep |  |
| H1, main board, contact 6 | H1, main board, contact 8 | no beep |  |

If a contact does not beep with its pad, the colours of this cable are different: trust the contacts, not the colours.

## What is not known

| Point | What to measure or check |
|---|---|
| Shape of the wires in the mount | Calculated for silicone wires of 3 mm. Yours may be stiffer or softer. Do the checks: strip of 1 mm above the large RA pulley, strip of paper in front of the bottom plate, and about 3.4 mm between a wire and a pulley. |
| Wires 13 and 14 without the Power kit | The 65 mm and 110 mm have no calculated range. Try the path with a string before you cut. |
| USB cable, wires 15 to 19 | To read in the data sheet of the cable you buy: its diameter (4.7 mm at most) and the twist of ±180° that it accepts. How long it lasts when twisted is not known: look at it every year. |
| Wires 11 and 12 | Their path is calculated, not their shape: 100 mm of live wire, with the capacitors. Check that they stay away from the DEC belt with the top plate closed. |
| IN1 and its plug | Reference and allowed current. They carry up to 3 A behind a 5 A fuse. Measure their temperature after one hour at 3 A. |
| + and − marks of the XT60 and XT30 | A moulded + was seen only on the XT30U-F. On the others, check with a multimeter, both halves joined. |
| MR30 | Amass marks no polarity: + on the contact alone is a choice of this project. On a real pair, check that the groove faces the same contact on both halves, and that a 16 AWG wire enters the cup. |
| Lengths to strip and heat-shrink | Marked "to be confirmed" in the list. The diameter of the heat-shrink depends on the cups: try it on the part before you solder. |
| Diameter of the 14 and 18 AWG wires | 3.5 mm and 2.3 mm are assumed. Measure your wires. |
| Wires of the motors and of the brake | Real size and length, and resistance of the brake coil (between the two yellow wires). |
| Harness of the v2.0 saddle, wires 35 to 40 | Size, length, and which of the white and black wires is +. Measure from the IN1 plug to the centre of the saddle jack. |
| Lead from IN1 to the XT30, wires 32 to 34 | Length: to be measured in the mount. The size (18 AWG) and the colours are the choice of this diagram: two 16 AWG wires (3.0 mm) are too thick for a plug with a 2.54 mm pitch. |
| Supply cable with a jack plug, and adapter to the XT60 | Wire size: no guide gives it. The wire must bear more than its 5 A fuse. |
| Old v2.0 flange (PCB08) | Its cable to the main board is documented nowhere. The Power kit removes it. |
| Ground and metal of the mount | The ground of the main board may touch the metal through its screws. Measure between pin 1 of IN1 and bare metal, supply unplugged. |
| Wire 16, USB ground | No fuse protects it if wire 14 breaks: the current of the saddle can then go through this thin wire. The Saddle kit guide gives the check to repeat every year. |
| Tight bends | Calculated radii: about 4 mm for wire 6 behind the XT60 inlet (bend it before you solder it, and do not pull it afterwards), 7 mm for wire 4, 6 to 8 mm for the USB cable in its loop. At the ends of INPUT and SADDLE, the wires turn tighter than 4 times their diameter: keep the heat-shrink short, and check that the bottom plate does not press on them. |

The drawings and the tables of this page come from one data table: [upgrades/wiring/source](source/README.md). To correct a value, change it there.
