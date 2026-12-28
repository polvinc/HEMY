# Link board of HEMY v2.1

> [!IMPORTANT]
> **Prototype: never made, never tested.** Everything here was calculated or checked on the files and on the 3D model.

One board that takes the loose wires away. It is for HEMY v2.1 only: the link board of the Saddle and Homing kits of v2.0 is another board. It stands on two 11 mm spacers in front of the main board and plugs into `U13` (USB), `IN1` (12 V) and `H1` (home sensors and serial link). It also switches the 12 V of the mount for the push button. Of its 25 parts, 15 go through the board; the others are large enough for an iron.

<img src="linkboard-back.png" width="720" alt="Back of the board, the side of the main board: J9 and J8 on the left, J3 and J1 at the top, J5, J4, J6 and J7 on the right edge, J2 and the key pin K1 beside the capacitor C1">
<img src="linkboard-front.png" width="720" alt="Front of the board, the side of the motors: U1, the resistors, Q1, D1, RT1 and the solder joints of the connectors">
<img src="linkboard-plugs.png" width="520" alt="The board in the mount with its plugs: red plug in J7, black plug in J6, white plugs in J4 and J5, push button in the middle, USB cable held by a tie">

## Connectors

Contact 1 has the square pad. **A 12 V plug cannot go into a USB or signal connector, nor the other way round:** the pitch of the contacts is not the same, so two contacts never go in together. This is calculated from the sizes of JST, nobody has tried to force one.

| | For | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| **J7**, JST XH 2.5 mm, **red plug** | 12 V, from fuse F2 | ground | + 12 V | | | |
| **J6**, JST XH 2.5 mm, **black plug** | push button | ground, and lamp − | lamp + | contact | | |
| **J4**, JST PA 2.0 mm | USB cable of the saddle | + 5 V | D− | D+ | ground | shield |
| **J5**, JST PA 2.0 mm | wires of the base | TXD, to the base | RXD, from the base | | | |
| **J8**, JST ZH 1.5 mm | RA home sensor | ground | + 5 V | signal | | |
| **J9**, JST PH 2.0 mm | DEC home sensor | ground | + 5 V | empty | signal | |

J1, J2 and J3 have the numbers of `U13`, `IN1` and `H1` on the main board. All the connectors of the mount, with their plugs, contacts and wires: [connectors-v2.1.csv](connectors-v2.1.csv).

- **J6 and J7 are of the same family.** The 2-contact plug in the 3-contact connector would only meet two resistors: nothing burns, and the mount stays off.
- **J8 and J9 are not the same,** and that matters: with its sensor swapped, "home" turns an axis by 161°. But the small SH plugs at the two sensors are the same. **Mark the two leads RA and DEC,** and before the first homing, pass a card in each sensor by hand and read which axis answers.
- **The shield of the USB cable never touches its ground wire** in the plug of J4.
- **RXD rests at about 5 V, through 23 kΩ (R3 and R2), when nothing drives it.** The ERB V2.0 board of the Polar Base Light is made for 3.3 V. Proposed, not decided and not tried: solder **39 kΩ between contacts 2 (ground) and 4 (RXD) of the GX12 socket** in the housing SB-13. RXD then rests at 3.1 V, and U1 still reads it as 1 (calculated: 3.2 V, it asks for 2.0). The board does not change. Do not connect the base before this is settled.
- **J5 has no ground.** The thick black 12 V wire is the reference. A thin ground wire would carry the current of the whole mount if the black one came loose.

## Push button

APEM [IRR1S422L0G](https://apem.com/idec-apem/en_US/Panel-switches/IR---latching/p/IRR1S422L0G): it stays pressed, green lamp, sealed IP67 in front, −40 to + 85 °C, solder lugs, for the round 16.2 mm hole of the rear plate. It ends 17.7 mm behind the 3 mm of the plate. Tighten its nut to 0.8 N·m at most.

Its contact is made for 100 mA. The mount takes up to 3 A, so **the button does not carry this current:** it drives the transistor Q1, with 0.6 mA. The lamp takes 0.9 mA; for a brighter one, fit 1 kΩ in R6.

- Three wires of 26 AWG, a sleeve on each joint: **ground** on one lug and on the − lead of the lamp, **lamp +**, **contact** on the other lug.
- No plug in J6 = the mount is off.
- **Leave the rocker switch PS1 of the main board on ON for good.** It is inside the closed body.

## Order

2 layers, 1.6 mm, 81.6 × 60.4 mm, copper 1 oz, smallest hole 0.3 mm, revision B: send [linkboard-gerbers.zip](linkboard-gerbers.zip). Parts: [linkboard-bom.csv](linkboard-bom.csv), with links, prices and stocks read on 28 December 2026.

## Solder it

**On the main board first,** supply and USB unplugged:

1. Tighten the screws of the two motor terminals `MOT1` and `MOT2`: the link board covers them.
2. Solder one 2 × 4 socket of 1.27 mm on `H1`, on the side of the terminals. If wires of the Homing kit are there, take them out.
3. Two spacers C23 hold the main board on its upper posts, one screw M3x5 on the lower one.

**Then the link board,** in this order. Cut every tail to 1 mm.

4. On the front: **Q1**, its dot at the corner of the board, then **R4, R5, R6** (10k), **C4** (1 µF), **RT1**, **D1**. On the back: **C2** (10 µF), **C3** (100 nF), **D2**. The bands of D1 and D2 are on the side of the white line.
5. **R1, R2** (1k), **R3** (22k), then **U1**, flat on the board, notch at the top. **No socket for U1:** there is no room for one.
6. **J4 to J9**, on the back. The tails of J6 and J7 are 0.65 mm from the brake: 1 mm long at most, never more.
7. **C1**, flat on the board, + in the square pad. Cut its tails to **0.5 mm**: the brake is about 1 mm in front of them. Polyimide tape on them.
8. **J1, J2, J3:** push the three into the main board, with the small 2 × 4 header between J3 and the socket of `H1`, its short pins in J3. Lay the link board on them, screw it on the two spacers, and solder one contact of each. Take the board off and solder the rest.
9. **K1**, square to the board. Its pin must not be shorter than those of J2.

## Check it with a multimeter

**The board alone, nothing plugged in.** Look first: + of C1, band of D1, notch of U1. No measurement below finds a reversed C1.

| Between | Expected |
|---|---|
| J7-1, J6-1, J2-1, J1-1, J3-1, J8-1 and J9-1 | beep |
| J7-2 and J2-2 | **no beep:** this is Q1 |
| J2-1 and J2-2 | no lasting beep. A short one is normal: C1 charges |
| J7-1 and J7-2, diode test, red on 1 | 0.1 to 0.4 V, never 0.00 (estimate) |
| J7-2 and J6-3 | 20 kΩ |
| J2-2 and J6-2 | 10 kΩ |
| J4-1 and J1-3 · J4-2 and J1-4 · J4-3 and J1-2 | beep |
| each contact of J4 and the next one, 1 to 4 | no beep |
| J4-4 and J4-5 | RT1: less than 2 Ω. On the USB cable alone: **no beep** |
| J5-1 and J3-4 | 1.0 kΩ |
| J5-2 and J3-7 | 23 kΩ |
| J8-2, J9-2 and J3-7 · J8-3 and J3-5 · J9-4 and J3-6 | beep |
| J3-7 and J3-1 | no beep |
| K1 and anything | no beep |

**With a supply limited to 0.1 A,** the board still off the main board: + on J7-2, − on J7-1. Between J2-2 (+) and J2-1: less than 1 V. Join J6-3 and J6-1 with a wire: 12 V. Take the wire out: it falls slowly to 0.

**On the main board,** all the plugs of the link board out but J7 and J6, supply limited to 0.5 A, button pressed:

| Between | Expected |
|---|---|
| J8-2 and J8-1, J9-2 and J9-1 | 5 V |
| J5-2 and J7-1 | about 5 V, open; 3.1 V with the 39 kΩ and the plug of J5 in |
| J5-1 and J7-1 | 0 V while the mount starts, then 3.3 V |

**Leads of the sensors.** Cut the PH plug off, 120 mm of wire stay. RA: three contacts in a ZHR-3, the fourth wire is cut short at the sensor. DEC: four contacts in a PHR-4. Ready-made leads do not all have the same colours: find the ground, the + 5 V and the signal of the sensor board with the multimeter first.

## Fit and remove

- Supply and USB unplugged. **Hold the board level** and push it at J1 and J2 until it rests on the spacers. Then the two screws M3x6.
- Plug J4, then close a small tie, 2.5 mm wide, round the grey USB cable, through the hole beside J4. Leave the five thin wires loose.
- To remove it, take the two screws out, then pull at J1 and J2. The small header may stay in `H1`: put it back, short pins in J3.
- **To use the USB socket of the main board** (door open), unplug J4 first. Never both: their 5 V are joined.
- The solder bridge JP1 of the USB board of the saddle stays **open**.

## Why these parts

- **U1** lifts the 3.3 V of the base to 5 V. The main board divides what enters `H1` by 1.5, and the Teensy would see 2.2 V when it asks for 2.31 V. U1 also feeds nothing back into a mount that is off.
- **R1, R2** limit the current of a fault on the thin wires. **R3** keeps the line quiet when the base is not there.
- **C1, C2** stop the voltage peak when the supply is connected, as on the IN1 plug board. Never C2 without C1.
- **Q1** switches the 12 V. **R4** keeps it open when no button is there, **R5** and **C4** close it in about 10 ms, so that the capacitors of the mount do not wear anything: 5 to 9 A for half a millisecond, calculated.
- **D2** keeps the input of U1 under 5.1 V if a base wire touches 12 V. R2 then takes 7 mA.
- **D1** only conducts if + and − of J7 are swapped: F2 should then blow. A last resort, not a protection to count on.
- **RT1** opens if the current of the saddle comes back through the USB cable, after its thick ground wire has failed. It saves the thin wire. It does not save the USB port of the mount or of the computer: check the ground wires once a year.
- **K1** is joined to nothing. If the board is one contact too low, 12 V would meet the ground of `IN1`: K1 then lands on the plastic of `IN1` first.

| Calculated | |
|---|---|
| Voltage lost in the copper at 3 A | 17 mV, + and − together |
| Voltage lost in Q1 at 3 A | 60 mV at most, 0.18 W |
| Heat in the copper at 3 A | 0.05 W |
| Warmest copper at 3 A | about 10 °C above the board |
| Q1 at 3 A | about 20 °C above the board |
| USB pair, impedance | about 92 Ω for 90 wanted, 64 mm long, no via |

## Limits

- **3 A.** This is what JST gives for an XH contact with 22 AWG wire, and what `IN1` can carry. The mount takes 3 A at most. F2 is 5 A: a lasting overload between 3 and 5 A is not covered.
- JST gives −25 to + 85 °C for these connectors. Colder nights are outside its data sheet.
- The USB pair was calculated, not measured. The Teensy works at high speed, 480 Mbit/s: try it with the real cables before you close the mount.
- The places of the contacts come from the Gerber files of the main board. Its 3D model draws a wider socket on `U13`. The height of the sockets, 8.5 mm, was measured on one mount only.
- The board has not been tried against the real brake and motor: the smallest gaps in 3D are 0.4 mm to a screw head of the brake support and 0.65 mm between the brake and the tails of J6 and J7.

## Wi-Fi module

The header end of the module goes under two fixed corners of the bracket [SB-25](<../../step/SB-25 Wi-Fi bracket.step>), and the clamp [SB-29](<../../step/SB-29 Wi-Fi clamp.step>), under one of the two M3 screws, presses the other end. It cannot fall out upside down. Nothing clips, nothing to break.

<img src="wifi-module.png" width="520" alt="Wi-Fi module on the rear plate: bracket in beige, clamp in blue, six wires from the module to H2, antenna lead in one loop">

1. [Flash the module first](../../../../mount/firmware/README.md#wi-fi-module), and measure it: 14.5 × 24.5 mm, board 1.2 mm thick. Our sizes were read on a picture. If its board is thinner than 1.1 mm, put a layer of tape under the clamp.
2. **Plug of H2:** take a 2 × 4 male header of 2.54 mm, **cut its pins 5 and 6 short,** and put a bit of a pin or a drop of glue in **holes 5 and 6 of H2.** They are not used, and the plug now goes in one way only. White paint on contact 1, on both sides.
3. Six wires of 28 AWG, 100 mm long, a sleeve on each joint, from the header to the pins of the module, **each contact to the same contact:** 1 RX, 2 3.3 V, 3 IO9 (boot), 4 reset, 7 ground, 8 TX. Leave IO2 and IO8 of the module free. The wires leave the pins toward the main board.
4. Multimeter: each pin of the plug beeps with its pin of the module, and with no other.
5. Put the pins of the module through the window of the bracket, push the module up under the two corners. Bracket on the rear plate, upper screw, clamp, lower screw: two M3x8, button heads.
6. The wires go down between the main board and the side of the pocket, under the edge of the board, then up to `H2`. The antenna lead makes one flat loop in front of the clamp.

**To change it:** antenna plug off, lower screw out, clamp off, slide the module down by 2 mm, lift it.

## Files

`schematic.py` writes the schematic, `build.py` the board, from `placement.py`, `routes.py` and `texts.py`. `check.py` checks the connections, the places of the contacts and the parts list. `in_mount.py` puts the 3D model [in the axes of the mount](linkboard-in-mount.step). The plugs, the button and the Wi-Fi module come from [sealed_body_connectors.py](../../../../freecad/tools/sealed_body_connectors.py). The 3D models of the parts are those of KiCad, licence CC-BY-SA 4.0 with an exception for designs. `export.sh` rebuilds everything. Change the scripts, not the board. [Schematic in PDF](linkboard-schematic.pdf). Electrical and design rule reports: zero defect ([erc](erc-report.txt), [drc](drc-report.txt)).
