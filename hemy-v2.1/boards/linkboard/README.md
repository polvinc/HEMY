# Link board of HEMY v2.1

[HEMY v2.1](../../README.md) · [Buy](../../buy.md) · [Build](../../build.md) · [Wiring](../../wiring.md) · **Link board**

> [!NOTE]
> **For the former large main board only.** HEMY v2.1 now has another board and needs no link board: [electronics of HEMY v2.1](../erb/README.md).

One small board in place of loose wires. Drawn and checked on the files: nobody has made one yet. It stands on two 11 mm spacers in front of the main board and plugs into `U13` (USB), `IN1` (12 V) and `H1` (home sensors, Polar Base). The push button switches the mount on through it. Solder it by hand: 26 parts.

<img src="linkboard-back.png" width="720" alt="Back of the board, the side of the main board: J9 and J8 on the left, J3 and J1 at the top, J5, J4, J6 and J7 on the right edge, J2 and the key pin K1 beside the capacitor C1">
<img src="linkboard-front.png" width="720" alt="Front of the board, the side of the motors: U1, the resistors, Q1, D1, RT1 and the solder joints of the connectors">
<img src="linkboard-plugs.png" width="520" alt="The board in the mount with its plugs: red plug in J7, black plug in J6, white plugs in J4 and J5, push button in the middle, USB cable held by a tie">

The contacts of J4 to J9 are on the page [Wiring](../../wiring.md#contacts). J1, J2 and J3 have the numbers of `U13`, `IN1` and `H1`.

## Order

Send [linkboard-gerbers.zip](linkboard-gerbers.zip): 2 layers, 81.6 × 60.4 mm, 1.6 mm thick, copper 1 oz, smallest hole 0.3 mm. Parts, with links: [linkboard-bom.csv](linkboard-bom.csv).

## Solder

**Main board first:** tighten the screws of `MOT1` and `MOT2`, the link board will cover them. Solder one 2 × 4 socket of 1.27 mm on `H1`, on the side of the terminals.

**Then the link board.** Cut every tail to 1 mm.

1. Front: Q1, its dot at the corner of the board, then R4, R5, R6 (10k), R7 (39k), C4 (1 µF), RT1, D1.
2. Back: C2 (10 µF), C3 (100 nF), D2. The bands of D1 and D2 go on the side of the white line.
3. R1, R2 (1k), R3 (22k), then U1 without a socket, notch at the top.
4. J4 to J9, on the back. The tails of J6 and J7 are 0.65 mm from the brake: never more than 1 mm.
5. C1 flat on the board, **+ in the square pad.** Tails of 0.5 mm, with polyimide tape on them.
6. J1, J2 and J3: push them into the main board first, with the small 2 × 4 header in `H1`, short pins in J3. Lay the board on them, screw it on its spacers, solder one contact of each, take it off, solder the rest.
7. K1, square to the board, not shorter than the pins of J2. It keeps you from plugging the board in one contact too low.

## Test

**Board alone, nothing plugged in.** Look at C1, D1 and U1 first: no measurement finds a reversed C1.

| Between | Expected |
|---|---|
| contact 1 of J1, J2, J3, J6, J7, J8, J9 | beep between all |
| J7-2 and J2-2 | no beep |
| J2-1 and J2-2 | no lasting beep |
| J7-1 and J7-2, "diode", red lead on 1 | 0.1 to 0.4 V, never 0 |
| J7-2 and J6-3 | 20 kΩ |
| J2-2 and J6-2 | 10 kΩ |
| J4-1 and J1-3 · J4-2 and J1-4 · J4-3 and J1-2 | beep |
| neighbours of J4, 1 to 4 | no beep |
| J4-4 and J4-5 | less than 2 Ω |
| J5-1 and J3-4 | 1 kΩ |
| J5-2 and J3-7 | 23 kΩ |
| J8-2, J9-2 and J3-7 · J8-3 and J3-5 · J9-4 and J3-6 | beep |
| J3-7 and J3-1 | no beep |

**Supply limited to 0.1 A,** + on J7-2, − on J7-1: less than 1 V on J2. Join J6-3 and J6-1: 12 V.

**On the main board,** J6 and J7 alone plugged in, supply limited to 0.5 A, button pressed: 5 V between contacts 2 and 1 of J8 and J9, **3.0 to 3.4 V on J5-2.** More than 3.4 V: look at R7, and do not plug the Polar Base in.

## Fit

- Supply and USB unplugged. Hold the board level, push at J1 and J2, then two screws M3x6.
- One small tie round the USB cable, through the hole beside J4. Its five thin wires stay loose.
- **USB socket of the main board:** unplug J4 first. The solder bridge JP1 on the USB board of the saddle stays open.
- **No plug in J6: the mount stays off.** The button only gives an order (0.6 mA); Q1 carries the current.
- **Limit: 3 A,** the most that the mount takes.

## Wi-Fi module

<img src="wifi-module.png" width="520" alt="Wi-Fi module on the rear plate: bracket in beige, clamp in blue, six wires from the module to H2, antenna lead in one loop">

Put its [program](../../../firmware/README.md) in first. Cut pins 5 and 6 of its plug and close holes 5 and 6 of `H2`: it then goes in one way only. The bracket and one clamp hold the module, with two M3x8.

## Change the board

[Schematic](linkboard-schematic.pdf). `schematic.py`, `build.py`, `placement.py` and `routes.py` make the KiCad files, `check.py` checks them, `export.sh` does all. Change the scripts, not the board. The [electrical](erc-report.txt) and [design rule](drc-report.txt) reports show no error. 3D models of the parts: KiCad, CC-BY-SA 4.0 with its exception for designs.
