# Fuse board of the Power kit, version for the printed cradle

**Prototype: never made, never tested.** Everything below is computed or compared with drawings. Have it reviewed by a qualified person before use.

## Netlist, read back from fuse.kicad_pcb

Positions in mm, seen from the parts side: u to the right, w up, from the lower left corner. The parts face the bottom plate of the mount, the soldered back faces the DEC motor.

| Net | Part and pad | Function | u | w | Type |
|---|---|---|---|---|---|
| VIN_RAW | U1.1 | VIN | 10.77 | 34.50 | plated hole 2.20 |
| VIN_RAW | U1.1 | VIN | 11.22 | 34.50 | SMD |
| VIN_RAW | W1.1 | wire IN + | 3.25 | 18.40 | plated hole 2.00 |
| VSTAR | D1.1 | cathode (band) | 28.15 | 33.50 | SMD |
| VSTAR | F1.1 | fuse input clip | 17.75 | 8.90 | plated hole 1.93 |
| VSTAR | F1.1 | fuse input clip | 17.75 | 19.10 | plated hole 1.17 |
| VSTAR | F2.1 | fuse input clip | 35.85 | 8.90 | plated hole 1.93 |
| VSTAR | F2.1 | fuse input clip | 35.85 | 19.10 | plated hole 1.17 |
| VSTAR | U1.3 | VOUT | 23.78 | 34.50 | SMD |
| VSTAR | U1.3 | VOUT | 24.23 | 34.50 | plated hole 2.20 |
| V_SADDLE | F1.2 | fuse output clip | 10.25 | 8.90 | plated hole 1.93 |
| V_SADDLE | F1.2 | fuse output clip | 10.25 | 19.10 | plated hole 1.17 |
| V_SADDLE | W2.1 | wire SADDLE + | 3.25 | 8.10 | plated hole 2.00 |
| V_MOUNT | F2.2 | fuse output clip | 28.35 | 8.90 | plated hole 1.93 |
| V_MOUNT | F2.2 | fuse output clip | 28.35 | 19.10 | plated hole 1.17 |
| V_MOUNT | W3.1 | wire IN1 + | 2.90 | 26.05 | plated hole 1.50 |
| GND | D1.2 | anode | 32.45 | 33.50 | SMD |
| GND | U1.2 | GND, input side | 10.77 | 29.50 | plated hole 2.20 |
| GND | U1.2 | GND, input side | 11.22 | 29.50 | SMD |
| GND | U1.4 | GND, output side | 23.78 | 29.50 | SMD |
| GND | U1.4 | GND, output side | 24.23 | 29.50 | plated hole 2.20 |
| GND | W1.2 | wire IN - | 3.25 | 14.80 | plated hole 2.00 |
| GND | W2.2 | wire SADDLE - | 3.25 | 11.70 | plated hole 2.00 |
| GND | W3.2 | wire IN1 - | 2.90 | 22.75 | plated hole 1.50 |

The two M3 holes H1 and H2 and the 1.2 mm light hole under U1 are unplated and carry no net. Pads with the same number on one part are the same contact.

Unconnected items reported by KiCad: 0.

## How to solder it

**HEMY v2.1, cradle SB-17:** cut the tails to 1.7 mm at most, use 22 AWG wires on IN1, no washer under the M3x4 screws. See [step 11 of its guide](../../../../hemy-v2.1/build.md#11-fuse-board-in-its-cradle).

General advice, not tried on a real board. There is no thermal relief: the 10 A joints sit in solid copper on both faces.

1. Use a 60-80 W iron with a 3 to 5 mm chisel tip, and warm the board to about 100 C if you can. Add flux.
2. **D1 first**, its band to the left, where the board says BAND.
3. **U1**, flat on the board, parts up, its IN mark on the left, next to IN on the board, and its OUT mark next to OUT. **It also fits turned by 180 degrees. Its GND pins would then carry IN + straight to the fuses, with no protection at all.** Before soldering, hold the board against a lamp: light must show through LIGHT HOLE on the back, because the small test hole of the module sits just above it. If it is dark, the module is turned round, or its test hole is full of solder: look at the marks again.
4. Push four bare copper links (1.6 to 1.8 mm) through module and board. Solder them on both faces, then fill the two small holes beside each link, so that the solder reaches the flat pad below. Nothing may stand above 5.8 mm on the parts side.
5. **Fuse holders**, their two wide pins and their mouth towards the lower edge. Solder them from the back only. On the parts side their pads are covered with solder mask on purpose, except a narrow ring round each hole.
6. **Wires last, from the parts side, soldered on the back.** Strip about 5 mm, twist and tin lightly, bend the bare end by 90 degrees, push it through. The insulation lies flat on the board and leaves over the left edge. Solder until the solder shows round the wire on the parts side. From the lowest hole up: SADDLE +, SADDLE -, IN -, IN +, IN1 -, IN1 +. Rounded pad = plus, square pad = minus. The four lower wires are 16 AWG, the two upper ones 18 AWG. **IN is the battery side; IN1 is the lead to the connector IN1 of the main board.**
7. No loose strand and no solder bridge between the holes: SADDLE + and SADDLE -, then IN - and IN +, are only 0.8 mm apart, pad to pad. SADDLE - and IN - are the same net: a bridge between these two does no harm.
8. **Back:** cut every tail to **2.1 mm** or less above the board with the cradle engraved 12, to **1.5 mm** or less with the cradle engraved 11. The pins of the fuse holders are 2.1 mm by themselves if the holders sit flat: measure them, and with cradle 11 cut them too. With cradle 11, no solder may go beyond the edge of its pad on the back. No solder within 1.4 mm of the edges, below the white line, or within 4.7 mm of the centre of the two M3 holes: the cradle touches the board there. Remove the flux and look at every joint with a magnifier.
9. Fit the board in the cradle: two thin **square** M3 nuts (DIN 562) in the back of the cradle, lower edge of the board under the two lips, then two M3x4 screws, **never longer**. With cradle 11, first check without the screws that the board lies flat: a strip of paper must not slide under it beside the two screw holes. Then put a washer 0.5 mm thick, 7 mm in diameter at most, under each head. Hold the key between two fingers (about 0.1 N m): tighter, the plastic crushes. No threadlocker, it attacks ASA. **Then lift the upper edge of the board gently: it must not leave the cradle.** Tie the wires to the wire guard, below the board, so that a pulled wire does not pull on its joint.

## Before the first power-up, no fuse fitted

Multimeter, nothing connected:

| Between | Expected |
|---|---|
| IN + and IN - | no continuity |
| Input clip of F1 (right-hand clip) and IN - | no continuity |
| The two clips of F1, then the two clips of F2 | no continuity |
| IN + and the right-hand clip of F1, ohms | **not 0 ohm**. 0 ohm means that U1 is turned round: do not power the board |
| IN + (red lead) and the right-hand clip of F1 (black lead), diode range | about 0.4 to 0.7 V; nothing with the leads swapped |
| Right-hand clip of F1 and right-hand clip of F2 | 0 ohm |
| Left-hand clip of F1 and SADDLE +; left-hand clip of F2 and IN1 + | 0 ohm |
| IN -, SADDLE -, IN1 - | 0 ohm between them |
| Any wire and the chassis of the mount, once fitted. Touch **bare metal**, a thread or a brass spacer: anodised aluminium does not conduct and gives a false pass | no continuity |
| Once wired in the mount, F1 and F2 fitted, nothing plugged into the saddle: a contact of F1 and of F2 (red lead), and IN - (black lead) | no lasting beep. A test at the XT60 or at IN + does not see a short circuit after U1: the module hides it |

## First power-up

On a bench, with a supply set to 13 V and limited to 0.5 A, the saddle and the main board not connected.

1. No fuse. Correct polarity on IN: about 13 V on the right-hand clip of F1 and of F2, less than 5 mA drawn, nothing on SADDLE + and IN1 +.
2. No fuse. **Reversed** polarity on IN: no current, and the right-hand clips not more than 0.1 V below IN -. If current flows, U1 is turned round or damaged.
3. F2 (5 A) in: 13 V on IN1 +, plus on the wire that goes to pin 2 of IN1. Pin 1, the square one, is minus.
4. F1 in: 13 V on SADDLE +. **10 A only with the Saddle kit, 3 A with the v2.0 saddle.**
5. Unplug, connect the saddle and the main board, then load the saddle step by step. After one hour at the current you will really use, the board must stay below 60 C; stop if it goes above. By the rough estimate below, it already reaches 60 C at 10.5 A when the air around it is at 15 C: measure, and use less current if needed.
6. In use: 12 V systems only (11 to 15 V), never 19 V, and always a 15 A fuse in the supply cable, close to the battery. **Unplug the mount before touching a fuse.**

## Heat

Copper alone stays below +10 K at full load (see current.txt, 2 oz copper). The parts add much more: about 0.4 W in U1, 0.6 W in F1, 0.25 W in F2 and 0.3 W in the copper, 1.5 W in all at 10.5 A. A rough estimate for this small closed space (10 W per m2 and K on both faces) gives about +45 K for the whole board above the air around it, and about +15 to +20 K at 6.5 A. This is an estimate, good to a factor of 1.5 at best. PETG softens at about 75 to 80 C: print the cradle in ASA, as its CAD file now asks, and measure.
