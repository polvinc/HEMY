# Link board for the Saddle and Homing kits

> [!IMPORTANT]
> **Prototype: never made, never tested.** Everything here was calculated or checked on the files. Make one, do the [bench tests](#bench-tests), and only then fit it in a mount.

This board replaces the USB adapter `PCB09`. It plugs into `U13` of the main board, on the same 11 mm spacer.

- **The USB socket of the main board works again with the saddle connected.** A switch cuts the saddle cable off while a computer is on the main board. A USB hub would not do this: a hub shares one computer between several devices, and here two computers want the same device.
- The 5 V of the two computers are never joined.
- It has plugs for the two home sensors of the Homing kit. Only four wires are soldered to `H1`, once.
- The USB cable of the saddle has a plug. You no longer unsolder it to take the saddle off.

To fit it, see the [guide of the link board](../../link-board.md).

<img src="linkboard-front-marked.png" width="820" alt="Front of the board: J2 for the saddle USB cable on the left, solder joints of J1, two OFF pads, sensor sockets J3 (right ascension) and J4 (declination), M3 hole on the right">
<img src="linkboard-back-marked.png" width="820" alt="Back of the board: plug J1 in the middle, socket J5 for the wires to H1 on the right, data switch U2, regulator U1, resettable fuse F1, diodes D1 and D2">

The **front** looks at the motors. The **back** looks at the main board.

## Which computer has the mount

| Computers connected | Who has the mount |
|---|---|
| Main board only | that one |
| Saddle only | that one |
| Both | **always the one on the main board.** The other one sees nothing |
| The one on the main board is unplugged | the one on the saddle, by itself, in a second or two |

> [!WARNING]
> **Before you plug a computer into the main board, unplug the USB cable of the saddle.** Leave the mount switched on. Wait until this computer sees the mount. Then plug the saddle back in.
>
> Reason: with a USB-C to USB-C cable, a computer gives no 5 V if it finds 5 V already there. No circuit on this board can see it. Both computers would then lose the mount, without damage. If that happens, unplug both, and plug the main board side first.

- When you have finished, unplug the cable **at the main board**, not at the computer. A cable left there with a free end spoils the signal of the saddle. A computer that is switched off can draw current from the other one.
- Plug both sockets straight into a computer, or into a hub with its own supply. On the main board, a hub without a supply can give too little voltage to be recognised: both computers then lose the mount. On the saddle, it gives the Teensy too little voltage.

## Connectors

| | Contact 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **J1**, to `U13` | ground | D+ | 5 V USB | D− | |
| **J2**, saddle USB, JST GH | +5 V, red | D−, white | D+, green | ground, black | braid |
| **J3**, RA sensor, JST SH | ground | 5 V | – | signal | |
| **J4**, DEC sensor, JST SH | ground | 5 V | – | signal | |
| **J5**, wires to `H1`, JST SH | ground, to H1 pin 1 | 5 V, to H1 pin 7 | RA signal, to H1 pin 3 | DEC signal, to H1 pin 4 | |

- **J1, seen from the front, screw hole on the right:** pin 1 is the square pad, pin 2 is above it, pin 3 is to the right of pin 1, pin 4 is above pin 3.
- **Never join the braid (5) and the ground (4) of J2.** The fuse F1 would be bypassed.
- **Never plug a sensor in without the J5 wires.** It would have no supply, and the saddle USB might not start.
- J3, J4 and J5 are the same connector. A plug in the wrong socket breaks nothing, but the sensors do not work, or each axis reads the sensor of the other one.
- **OFF pads:** join them with solder to cut the saddle USB for good. The main board socket then stays free.

## JP1 of the saddle USB board

| Board on U13 | JP1 on the [saddle USB board](../saddleusb) |
|---|---|
| **Link board** of the v2.0 kit | **closed** with a drop of solder |
| Old adapter PCB09 | **open** |
| HEMY v2.1, with its own link board | **open** |

With the link board and JP1 open, the Teensy gets about 4.4 V, its lower limit. With PCB09 and JP1 closed, the 5 V of two computers can be joined.

To check, nothing plugged in, multimeter on beep: **red** probe on P5, **black** probe on the end of R3 nearest R2. It beeps: JP1 is closed.

## Order

4 layers, 1.6 mm, 31.6 × 11.9 mm, holes 0.3 mm, smallest gap 0.15 mm. At JLCPCB, stack-up `JLC04161H-7628`. Send [linkboard-gerbers.zip](linkboard-gerbers.zip).

**Cheaper way: let the maker assemble the back only.** All the small parts are there.

1. Economic assembly, **bottom side**, with [linkboard-bom.csv](linkboard-bom.csv) and [linkboard-pos-back.csv](linkboard-pos-back.csv). Leave out J1, J2, J3 and J4. Ask for board cleaning.
2. **Check the preview against the picture of the back above.** The rule for the angles on the back is not documented by JLCPCB, and it has changed before:
   - D1: band towards the notch of the board, away from U1;
   - D2: band towards J5;
   - dot of U2, U1 and Q1 beside the white triangle;
   - U1: three legs on the side of C1, two legs on the side of C2;
   - J5: opening towards the edge.
3. Solder J2, J3 and J4 on the front yourself, then J1 last, with the iron from the upper edge. Then look for a bridge between J1 and J3: only 0.37 mm separate them.

For both sides assembled, JLCPCB asks for a panel of at least 70 × 70 mm with rails. This folder has no panel. [linkboard-pos.csv](linkboard-pos.csv) holds the parts of both sides. In the preview of the front, J2 must open towards the left edge, J3 and J4 towards the lower edge.

The order can stop on **U2** (TMUX1072DGSR): 939 pieces in stock on 25 December 2026. Do not replace it by an ordinary USB switch: this one stands 18 V on the cable side.

## Bench tests

**1. Ohmmeter, nothing connected.** Red probe first.

| Between | Expected |
|---|---|
| J2 contact 4 and J1 pin 1 | less than 1.5 Ω, probes included |
| J1 pin 3 and J1 pin 1 | about 2.1 kΩ |
| J2 contact 1 and J1 pin 1 | about 10 kΩ |
| J3 contact 2 and J3 contact 1 | no short circuit |

**2. Feed.** 5.0 V limited to 100 mA on J2: + on contact 1, − on contact 4. J1 pin 3 must give 4.4 to 4.65 V. Join the OFF pads: it falls to zero.

**3. Priority.** Keep the 5.0 V on J2. Add a second supply, 5.0 V limited to 100 mA, on J1 pins 3 (+) and 1 (−). On the picture of the back, three small parts lie one above the other between U2 and the word HEMY: R4 is the top one. Black probe on J1 pin 1, red probe on the end of R4 nearest U2: it must fall from about 3.2 V to less than 0.2 V. Remove the second supply: it rises again.

**4. On the main board, on the table, with 12 V.** A computer on the saddle side alone, then on the main board alone, then both. Each time, let your software talk to the mount for ten minutes without an error. Then flash the Teensy from each socket. The bootloader was not checked with this switch.

**5. Optional: lower feed.** Main board on its 12 V, link board removed. Second supply limited to 200 mA: + on `U13` pin 3, − on `U13` pin 1 (ground). Check the polarity with the multimeter before you connect it: reversed, it can destroy the Teensy. Set 4.4, 4.3, 4.2 then 4.1 V, with a computer on the main board socket through a cable **without its 5 V wire**. If everything works, flashing included, R2 can become 10 kΩ 0.1 % (C190095): feed 4.22 V. Hubs without a supply are then recognised. This is below the 4.40 V that the maker of the processor asks for.

**6. Broken ground.** This test copies a broken ground wire of the saddle. No computer connected, saddle cable out of J2, link board on the main board.

- First supply: 12 V limited to 4 A, never more than 12 V, on the main board.
- Second supply: 5.0 V limited to 100 mA on J2, + on contact 1, − on contact 4. Its outputs must not be joined to earth.
- A 12 V lamp of about 30 W between + of the first supply and contact 4 of J2.
- A thick wire from contact 4 to − of the first supply: it stands for the ground wire of the saddle.

The lamp is on, and J1 pin 3 gives about 4.5 V. Open the thick wire. Within 10 seconds the lamp must go out and J1 pin 3 must fall to 0 V. Switch both supplies off within one minute. F1 is very hot, and the second supply is at +12 V during the test: it must touch nothing. With a smaller load, nothing shows.

## How it works

- **U1** makes 4.51 V from the 5 V of the saddle, for the USB pin of the Teensy. It measures the voltage *after* the diode D1. When a computer on the main board brings 4.7 V or more on the same pin, U1 sees too much and stops.
- **U2** joins the data wires of the saddle to the Teensy only while U1 works. Without supply, it is open.
- Why the cut is needed, by calculation: with an unused saddle cable of 0.35 m, only 6 mV of usable signal are left on the main board socket. With the cable cut off, 363 mV are left, against 368 mV with no saddle cable at all. USB 2.0 asks for 150 mV. (Computer cable of 1 m.)
- **Mount switched off:** with the J5 wires fitted, the feed stops, so that no 5 V reaches the Teensy.
- **F1 and Q1:** if the thick 12 V ground wire of the saddle breaks, its current looks for a way through the thin USB wire. F1 opens, and Q1 cuts the feed and the data.

| Value | Lowest | Normal | Highest | Limit |
|---|---|---|---|---|
| Feed of the Teensy USB pin | 4.39 V | 4.51 V | 4.63 V | 4.40 to 5.5 V |
| Computer on the main board, after 2 m of cable | 4.69 V | | | above the feed |
| Switch closed, at SEL | 3.0 V | 3.2 V | 3.4 V | 1.45 V at least |
| Switch open, at SEL | | 0.01 V | 0.20 V | 0.5 V at most |

The feed needs at least 4.8 V on J2. A computer port at its lowest legal voltage (4.75 V) gives only about 4.2 to 4.45 V on the Teensy.

## What it does not do

- **It does not replace the yearly check of the ground wires.** If the saddle ground breaks with only 1 A of load, nothing shows it.
- **If the ground wire of the main board breaks** (`IN1`), D2 protects the chips, but the current of the mount flows in the thin USB wire and nothing cuts it. Above about 3 A, D2 overheats.
- **With a laptop on its own battery on the saddle, use a supply of 14 V at most.** Above, U1 can go past its 20 V limit if the saddle ground breaks.
- When tripped, F1 reaches 125 °C. Keep the wires away from it.
- Nobody has measured U2 at 480 Mbit/s: its maker gives the bandwidth, not a USB result.

## Files

`schematic.py` writes the schematic, `build.py` the board, from `placement.py` and `routes.py`. `export.sh` rebuilds and checks everything, `pictures.py` marks the two pictures. Change the scripts, not the board. [Schematic in PDF](linkboard-schematic.pdf). Electrical and design rule reports: zero defect ([erc](erc-report.txt), [drc](drc-report.txt)).

Data sheets: [TPS7A24](https://www.ti.com/lit/ds/symlink/tps7a24.pdf), [TMUX1072](https://www.ti.com/lit/ds/symlink/tmux1072.pdf).
