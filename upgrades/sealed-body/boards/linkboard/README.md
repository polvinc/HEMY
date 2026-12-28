# Link board of HEMY v2.1

> [!IMPORTANT]
> **Prototype: never made, never tested.** Everything here was calculated or checked on the files and on the 3D model.

One board that takes the loose wires away. It stands on two 11 mm spacers in front of the main board and plugs into `U13` (USB), `IN1` (12 V) and `H1` (home sensors and serial link). Of its 19 parts, 15 go through the board. The other four are large ones, 3.2 mm long or more.

<img src="linkboard-back.png" width="720" alt="Back of the board, the side of the main board: J9 and J8 on the left, J3 and J1 at the top, J5, J4, J6 and J7 on the right edge, J2 and the key pin K1 beside the capacitor C1">
<img src="linkboard-front.png" width="720" alt="Front of the board, the side of the motors: U1, the three resistors, D1, RT1 and the solder joints of the connectors">

## Connectors

Contact 1 has the square pad. The plugs of J4 to J7 lock, and each one has another number of contacts. **Mark them all the same:** nobody has tried whether a small plug can be forced into a larger connector, and the 12 V plug must never touch J4.

| | For | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| **J4**, JST PA | USB cable of the saddle | + 5 V | D− | D+ | ground | shield |
| **J5**, JST PA | wires of the base | TXD, to the base | RXD, from the base | | | |
| **J6**, JST PA | push button | + 12 V to it | + 12 V back | ground, lamp | +, lamp | |
| **J7**, JST PA | 12 V, from fuse F2 | + 12 V | empty | ground | | |
| **J8**, JST PH | RA home sensor | ground | + 5 V | empty | signal | |
| **J9**, JST PH | DEC home sensor | ground | + 5 V | empty | signal | |

J1, J2 and J3 have the numbers of `U13`, `IN1` and `H1` on the main board.

- **J8 and J9 are the same:** if they are swapped, the axes exchange their sensors. Nothing breaks. Mark the leads.
- **The shield of the USB cable never touches its ground wire** in the plug of J4.
- **J5 has no ground.** The thick black 12 V wire is the reference. A thin ground wire would carry the current of the whole mount if the black one came loose.

## Order

2 layers, 1.6 mm, 81.6 × 60.4 mm, copper 1 oz, smallest hole 0.3 mm: send [linkboard-gerbers.zip](linkboard-gerbers.zip). Parts: [linkboard-bom.csv](linkboard-bom.csv), with links, prices and stocks read on 28 December 2026.

## Solder it

**On the main board first,** supply and USB unplugged:

1. Tighten the screws of the two motor terminals `MOT1` and `MOT2`: the link board covers them.
2. Solder one 2 × 4 socket of 1.27 mm on `H1`, on the side of the terminals. If wires of the Homing kit are there, take them out.
3. Two spacers C23 hold the main board on its upper posts, one screw M3x5 on the lower one.

**Then the link board,** in this order. Cut every tail to 1 mm.

4. **C2, C3** on the back; **RT1, D1** on the front. The band of D1 is on the side of the white line.
5. **R1, R2** (1k), **R3** (22k), then **U1**, flat on the board, notch at the top. **No socket for U1:** there is no room for one.
6. **J4 to J9**, on the back.
7. **C1**, flat on the board, + in the square pad. Cut its tails to **0.5 mm**: the brake is about 1 mm in front of them. Polyimide tape on them.
8. **J1, J2, J3:** push the three into the main board, with the small 2 × 4 header between J3 and the socket of `H1`, its short pins in J3. Lay the link board on them, screw it on the two spacers, and solder one contact of each. Take the board off and solder the rest.
9. **K1**, square to the board. Its pin must not be shorter than those of J2.

## Check it with a multimeter

**The board alone, nothing plugged in.** Look first: + of C1, band of D1, notch of U1. No measurement below finds a reversed C1.

| Between | Expected |
|---|---|
| J7-1 and J6-1 · J6-2, J6-4 and J2-2 · J7-3, J6-3, J2-1, J1-1, J3-1, J8-1 and J9-1 | beep |
| J7-1 and J6-2 | **no beep:** this is the push button |
| J2-1 and J2-2 | no lasting beep. A short one is normal: C1 charges |
| J7-3 and J7-1, diode test, red on 3 | 0.1 to 0.4 V, never 0.00 (estimate) |
| J4-1 and J1-3 · J4-2 and J1-4 · J4-3 and J1-2 | beep |
| each contact of J4 and the next one, 1 to 4 | no beep |
| J4-4 and J4-5 | RT1: less than 2 Ω. On the USB cable alone: **no beep** |
| J5-1 and J3-4 | 1.0 kΩ |
| J5-2 and J3-7 | 23 kΩ |
| J8-2, J9-2 and J3-7 · J8-4 and J3-5 · J9-4 and J3-6 | beep |
| J3-7 and J3-1 | no beep |
| K1 and anything | no beep |

**With a supply limited to 0.1 A,** the board still off the main board: + on J7-1, − on J7-3, a wire between J6-1 and J6-2. Between J2-2 (+) and J2-1: 12 V. Take the wire out: it falls slowly to 0.

**On the main board,** all the plugs of the link board out but J7 and J6, supply limited to 0.5 A, button pressed:

| Between | Expected |
|---|---|
| J8-2 and J8-1, J9-2 and J9-1 | 5 V |
| J5-2 and J5's ground (J7-3) | about 5 V, open |
| J5-1 and J7-3 | 0 V while the mount starts, then 3.3 V |

**Leads of the sensors.** Ready-made leads do not all have the same order at the PH end. Before you plug one in, find the ground, the + 5 V and the signal of the sensor board in its plug, and move the contacts to the order of J8.

## Fit and remove

- Supply and USB unplugged. **Hold the board level** and push it at J1 and J2 until it rests on the spacers. Then the two screws M3x6.
- To remove it, take the two screws out, then pull at J1 and J2. The small header may stay in `H1`: put it back, short pins in J3.
- **To use the USB socket of the main board** (door open), unplug J4 first. Never both: their 5 V are joined.
- The solder bridge JP1 of the USB board of the saddle stays **open**.

## Why these parts

- **U1** lifts the 3.3 V of the base to 5 V. The main board divides what enters `H1` by 1.5, and the Teensy would see 2.2 V when it asks for 2.31 V. U1 also feeds nothing back into a mount that is off.
- **R1, R2** limit the current of a fault on the thin wires. **R3** keeps the line quiet when the base is not there.
- **C1, C2** stop the voltage peak when the supply is connected, as on the IN1 plug board. Never C2 without C1.
- **D1** only conducts if + and − of J7 are swapped: F2 should then blow. A last resort, not a protection to count on.
- **RT1** opens if the current of the saddle comes back through the USB cable, after its thick ground wire has failed. It saves the thin wire. It does not save the USB port of the mount or of the computer: check the ground wires once a year.
- **K1** is joined to nothing. If the board is one contact too low, 12 V would meet the ground of `IN1`: K1 then lands on the plastic of `IN1` first.

| Calculated | |
|---|---|
| Voltage lost in the copper at 3 A | 16 mV, + and − together |
| Heat in the copper at 3 A | 0.05 W |
| Warmest copper at 3 A | about 8 °C above the board |
| USB pair, impedance | about 92 Ω for 90 wanted, 65 mm long, no via |

## Limits

- **3 A.** This is what JST gives for a PA contact with 22 AWG wire, and what `IN1` can carry. The mount takes 3 A at most. F2 is 5 A: a lasting overload between 3 and 5 A is not covered.
- JST gives −25 to + 85 °C for these connectors. Colder nights are outside its data sheet.
- The USB pair was calculated, not measured. The Teensy works at high speed, 480 Mbit/s: try it with the real cables before you close the mount.
- The places of the contacts come from the Gerber files of the main board. Its 3D model draws a wider socket on `U13`. The height of the sockets, 8.5 mm, was measured on one mount only.
- The board has not been tried against the real brake and motor: the smallest gaps in 3D are 0.4 mm to a screw head of the brake support and 0.9 mm to the RA motor.

## Wi-Fi module

It leaves the main board: the RA motor is now where it stood. The printed bracket [SB-25](<../../step/SB-25 Wi-Fi bracket.step>) holds it on the rear plate, under its antenna socket.

1. [Flash the module first](../../../../mount/firmware/README.md#wi-fi-module), and measure it: 24.75 × 14.8 mm at most, nothing within 1 mm of its long edges.
2. Take 100 mm of 28 AWG ribbon, six wires. At one end, solder them to a 2 × 4 male header of 2.54 mm; at the other, to the pins of the module, with a sleeve on each. **Contact to the same contact:** the header then takes the place of the module on `H2`. Contacts 5 and 6 of `H2` stay empty.
3. Multimeter: each pin of the header beeps with the same pin of the module, and with no other.
4. Slide the module into the bracket from below, pins toward the flat back, until the hook closes. Screw the bracket on the rear plate with two M3x6, button heads.
5. The ribbon goes down between the main board and the side of the pocket, then to `H2`. The antenna cable goes up to the socket.

## Files

`schematic.py` writes the schematic, `build.py` the board, from `placement.py`, `routes.py` and `texts.py`. `check.py` checks the connections, the places of the contacts and the parts list. `in_mount.py` puts the 3D model [in the axes of the mount](linkboard-in-mount.step). `export.sh` rebuilds everything. Change the scripts, not the board. [Schematic in PDF](linkboard-schematic.pdf). Electrical and design rule reports: zero defect ([erc](erc-report.txt), [drc](drc-report.txt)).
