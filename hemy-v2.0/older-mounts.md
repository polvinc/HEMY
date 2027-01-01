# What to check on a HEMY v2.0 that is already built

*[En français](older-mounts.fr.md) · [Assembly guide](assembly.md) · [First night](first-night.md) · [What nobody has measured yet](open-points.md)*

The guide and some parts have changed since HEMY v2.0 was published in April 2025. **Take the telescope off, unplug the supply, then follow the four tables in order,** the most urgent first. This order is our advice. The values are calculated or read in the 3D model.

## 1. Before you put a telescope on again

| Check | How to see it | What to do |
|---|---|---|
| **Screws of the saddle.** The old guide asked for only 2 | Count the M3x30 | Fit every screw that the reducer accepts: **9** on the current saddle, which has 11 holes. A saddle with 6 holes comes from an earlier file. Never remove a recessed screw of the reducer: see [step 12](assembly.md#step-12-bolt-the-saddle-to-the-dec-reducer) |
| **Class of the 21 M3x30,** 9 in the saddle and 12 in the flange | **12.9** is marked on the head or on the box | Replace the others: class 12.9, threadlocker, 1.8 N·m |
| **Screws of the Vixen plate** | An M5x10 grips only 5 mm of aluminium | Four **M5x12**, class 8.8, threadlocker, 4 N·m: see [step 17](assembly.md#step-17-fit-the-output-flange-and-the-vixen-plate), points 6 and 7 |
| **Six screws of frame B,** behind the saddle | [Measure them](#how-to-check-the-screws-of-the-frame). An M4x8 has only 2 mm of thread in its cube | Replace each M4x8 with an **M4x10**, no washer, 1.0 N·m. **Never tighten an M4x8 to 1.0 N·m here:** its thread would probably strip |
| **Six screws of frame A,** underneath | M4x8, no washer, or a head that does not sit flat | **M4x10** with a **0.8 mm** washer under each head, 1.0 N·m |

## 2. Before you switch on again

The first three checks need the housing open: see how in [section 3](#3-the-next-time-the-housing-is-open).

| Check | How to see it | What to do |
|---|---|---|
| **Battery** of the main board | A CR1220, on the back of the board | Fit an **ML1220, rechargeable**. The board charges the battery, and a CR1220 is not rechargeable |
| **USB adapter PCB09** (option), made from the file of April 2025 | No beep between its `GND` pad and pin 3, the round one at the end | Its ground area is missing. Solder a short wire: see the [known issues](wiring.md#known-issues-of-the-boards) |
| **PCB09 and the DEC motor** | Only about 0.1 mm between them | Polyimide tape on the motor. If they touch, see [step 16](assembly.md#step-16-close-the-housing), point 1 |
| **Jack in the flange, PCB08** (option) | In two positions of the flange, the saddle passes over the plug | The jack must open towards the bottom plate: [step 17](assembly.md#step-17-fit-the-output-flange-and-the-vixen-plate), point 3 |

## 3. The next time the housing is open

Take off lateral plate A, then cut the tie of the motor cables, if there is one. Then open the top plate, and rest it beside the mount.

| Check | How to see it | What to do |
|---|---|---|
| **RA belt** and the two M3x35 screws of the brake | Less than **0.8 mm** between them, over a full turn | Shorten these screws by 0.5 mm at most: [step 4](assembly.md#step-4-fit-the-ra-motor-the-brake-unit-and-the-belt), point 17 |
| **Brake shaft** of 45 mm, from the old guide | It sticks out about 2 mm behind the brake, and could touch the DEC motor | Shorten it to end just inside the brake: **40 mm** |
| **Wires of the brake** | No sleeve where they leave the brake | Disconnect them. Slide on 15 mm of sleeve, 3 to 3.5 mm inside, up to the brake. Hold its other end with one turn of polyimide tape. **No hot air inside the mount:** it can damage the printed parts, the tapes and the wires |
| **Wi-Fi cable** | It is loose, and can fall onto the DEC belt | Stick a tie base and tie it: [steps 15.1 and 15.2](assembly.md#step-15-fit-the-electronics-wire-them-and-test-them). The main board can stay in place |
| **Motor cables** | A wire hangs lower than the motor terminals, beside the DEC pulley | Tie them: step 15.2, point 9, and step 16, point 5 |
| **Screws of the plates** | M3x6 in a lateral plate, with a head that does not sit flat. M4x8: its tip can touch the other screws of the cube | M3x5, or an M3x6 shortened by 1 mm. **M4x6** in place of M4x8 |
| **Memory chip U11,** under the Teensy | Pins 3 and 4 are not joined | Bridge them with solder ([where they are](wiring.md#fit-the-modules), point 1): a bad reading at start-up can erase the settings. See the [known issues](wiring.md#known-issues-of-the-boards) |
| **Motor drivers** TMC5160, version 1.3 only | Read the version on the module | Join its pin 6 to `GND`. Never on a v1.4 or v1.5: see [Fit the modules](wiring.md#fit-the-modules) |

Two things can stay: an M3x6 on the Teensy that does not move, and a brake turned as in the photos of step 3.

After any work on the brake or on the RA belt, which carries it: no telescope, power off, turn the RA output by hand. It must resist firmly.

## 4. Firmware

| Check | How to see it | What to do |
|---|---|---|
| **Firmware** from before December 2026 | The mount tracks as soon as it is switched on | [Update a mount that already works](../firmware/README.md#update-a-mount-that-already-works) |
| **Slew speed** kept in the memory | `:GX97#` does not answer `1.3#`: a mount flashed before January 2027 keeps 2° per second | Send `:SX93,3#`, then `:GX97#` again |
| **Motor outputs,** swapped in the firmware in November 2025 | After the update, the wrong axis moves | RA motor on `MOT1`, DEC motor on `MOT2`: see [Motors](wiring.md#motors) |
| **Ratio** of the reducers | The stars drift in RA by about 9 arcmin per hour, without guiding | Count the turns: [step 5](assembly.md#step-5-check-the-dec-reducer) |

## How to check the screws of the frame

1. No telescope. Take out one screw, measure it and put it back before you go on to the next. **Never two screws of the same cube at the same time.**
2. If a screw goes tight before its head touches, take it out and shorten it by 0.5 mm.
3. Tighten each one to the torque of [the 28 screws of the frame](assembly.md#the-28-screws-of-the-frame). How to reach them all: [check the 28 screws](assembly.md#check-the-28-screws).
