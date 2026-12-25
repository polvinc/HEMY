# Saddle 12 V board, Saddle kit - netlist

**Prototype. Never made, never tested.** Tables written by `check_board.py`, which reads `saddle12v.kicad_pcb`.

Coordinates: saddle axes in mm. x to the right seen from outside, y to the rear, front face of the saddle at y = -50.

F4 and F5 are the soldered 5 A fuses of the two jacks. F1, F2 and F3 are fuses inside the mount, and F0 is on the supply cable.

## By net

| Net | Pads |
|---|---|
| +12V | F4.1, F5.1, J2.+, W1.1 |
| GND | J2.-, J3.2, J3.MP1, J3.MP2, J4.2, J4.MP1, J4.MP2, W2.1 |
| J3P | F4.2, J3.1 |
| J4P | F5.2, J4.1 |
| unconnected-(J2-MP1) | J2.MP1 |
| unconnected-(J2-MP2) | J2.MP2 |

## By pad

| Ref | Pad | Function | Net | x | y | Hole | Pad size | Part is on |
|---|---|---|---|---|---|---|---|---|
| F4 | 1 | fuse, 12 V side | +12V | -0.02 | -33.75 | - | 1.52 x 2.03 | bottom |
| F4 | 2 | fuse, jack side | J3P | 3.02 | -33.75 | - | 1.52 x 2.03 | bottom |
| F5 | 1 | fuse, 12 V side | +12V | 15.98 | -33.70 | - | 1.52 x 2.03 | bottom |
| F5 | 2 | fuse, jack side | J4P | 19.02 | -33.70 | - | 1.52 x 2.03 | bottom |
| H1 | - | M2 screw | none (not plated) | -4.00 | -33.00 | dia 2.3 | - | both faces |
| H2 | - | M2 screw | none (not plated) | 10.00 | -33.00 | dia 2.3 | - | both faces |
| J2 | + | XT60 + (square side) | +12V | -17.60 | -34.35 | dia 2.7 | 3.70 x 3.70 | bottom |
| J2 | - | XT60 - (round side) | GND | -10.40 | -34.35 | dia 2.7 | 3.70 x 3.70 | bottom |
| J2 | MP1 | retention leg, isolated | unconnected-(J2-MP1) | -20.75 | -40.35 | slot 0.6 x 1.7 | 1.20 x 2.30 | bottom |
| J2 | MP2 | retention leg, isolated | unconnected-(J2-MP2) | -7.25 | -40.35 | slot 0.6 x 1.7 | 1.20 x 2.30 | bottom |
| J3 | - | plastic peg | none (not plated) | 3.00 | -45.30 | dia 1.6 | - | bottom |
| J3 | 1 | centre pin | J3P | 3.00 | -36.30 | slot 3.0 x 1.0 | 4.00 x 2.00 | bottom |
| J3 | 2 | sleeve | GND | 3.00 | -42.30 | slot 2.3 x 1.0 | 3.30 x 2.00 | bottom |
| J3 | MP1 | shield tab | GND | 7.50 | -43.30 | slot 1.0 x 2.5 | 2.00 x 3.50 | bottom |
| J3 | MP2 | shield tab | GND | -1.50 | -43.30 | slot 1.0 x 2.5 | 2.00 x 3.50 | bottom |
| J4 | - | plastic peg | none (not plated) | 16.00 | -45.30 | dia 1.6 | - | bottom |
| J4 | 1 | centre pin | J4P | 16.00 | -36.30 | slot 3.0 x 1.0 | 4.00 x 2.00 | bottom |
| J4 | 2 | sleeve | GND | 16.00 | -42.30 | slot 2.3 x 1.0 | 3.30 x 2.00 | bottom |
| J4 | MP1 | shield tab | GND | 20.50 | -43.30 | slot 1.0 x 2.5 | 2.00 x 3.50 | bottom |
| J4 | MP2 | shield tab | GND | 11.50 | -43.30 | slot 1.0 x 2.5 | 2.00 x 3.50 | bottom |
| W1 | 1 | red wire | +12V | 0.40 | -31.00 | dia 2.0 | 3.00 x 3.00 | both faces |
| W2 | 1 | black wire | GND | 5.00 | -31.00 | dia 2.0 | 3.00 x 3.00 | both faces |

## Copper areas

| Area | Net | Face | mm2 | Pieces |
|---|---|---|---|---|
| +12V top | +12V | top | 261 | 1 |
| GND top front | GND | top | 160 | 1 |
| GND top W2 | GND | top | 45 | 1 |
| GND bottom | GND | bottom | 401 | 1 |
| +12V F5 | +12V | bottom | 9 | 1 |
| +12V W1-F4 | +12V | bottom | 13 | 1 |
| J4P | J4P | bottom | 12 | 1 |
| J3P | J3P | bottom | 17 | 1 |

Vias, 0.5 mm: 4 on +12V, 14 on GND.

## XT60 polarity: why + is the left hole

Seen from outside, connector under the board: **+ is on the left, x = -17.60, square pad, square side of the nose.**

- Seller's photo of the part (LCSC C428722), pins up and opening towards the viewer, which is our mounting: the moulded + is on the left, on the square side.
- Amass drawing V1.2, front view, turned so that the pins point up: square end left, round end right. The drawing itself carries no + or -.
- KiCad and EasyEDA footprints, connector on top, nose up: both put + on the left hole. The board is made by turning this part over, not by redrawing it.
- Not checked on a real part.

## Order the bare board with

- FR4, 2 layers, 1.6 mm, **2 oz (70 um) finished copper on both faces**. Plated slots 0.6 mm and 1.0 mm wide. Vias covered with solder mask.
- With 1 oz copper the narrowest place would heat about three times more. Do not use 1 oz at 10 A.
- Smallest plated ring 0.30 mm (vias and J2 slots). JLCPCB publishes 0.254 mm as the minimum for 2 oz copper. Plated slots: 0.6 mm wide, published minimum 0.5 mm.
- Only 0.5 mm of FR4 remains between the two 1.6 mm peg holes of J3 and J4 and the front edge. Ask the board maker to accept it.

## Assembly by hand

1. **Before ordering**, hold the real XT60PW-F **under** a 1:1 print of the top face, pins up, nose to the front. The moulded **+** and the square side of the nose must fall on the square pad marked +.
2. Solder F4 and F5 first, on the bottom face, while it is flat. The fuse side facing +12 V sits on wide copper: preheat the board to about 100 C, or use solder paste and a hot plate.
3. Fit J3 and J4 from the bottom face and solder on the top face. Sleeve and shield tabs have thermal spokes and solder normally.
   **Then cut the plastic peg of each jack flush with the top face.** The peg is 1.80 +/- 0.20 mm long and the board 1.6 mm thick: it stands about 0.2 mm proud (0.4 mm at worst, more on a thin board). The drawer has a pocket 0.6 mm deep for it, so cutting it is only a precaution.
4. Fit J2 from the bottom face, with a mating XT60 plugged in to hold the contacts straight. The two pins have **no thermal spokes**: use a 60 W iron or more, a wide chisel tip, extra flux, and preheat to about 100 C. The solder must fill the hole. Solder the two thin retention legs as well: they take the pull when a plug is removed.
5. W1 (red) and W2 (black), 16 AWG: enter from the bottom face, solder on the top face, same method. No spokes there either.
6. Cut everything on the top face so that nothing stands higher than **1.1 mm for J2** and **1.4 mm for J3, J4, W1 and W2**. The pockets of the shelf are 1.2 and 1.6 mm deep.
7. Screw at H2: use a plain M2 nut or a head of 4 mm or less, no washer. The J4 body is 2.5 mm from the screw axis.
8. Before the first power-up: XT60 +, W1 and the 12 V side of both fuses must be connected; + to - must read open; no contact between the two retention legs of J2 and + or -; the centre of each jack must show the fuse only (about 0.03 ohm) to W1, and its sleeve must be connected to W2.
9. First power-up with nothing plugged in and a supply limited to 0.5 A: measure +12 V on the **square** side of the XT60 against the round side, and on the **centre** of each jack against its sleeve. A minus sign on the meter means the polarity is reversed: stop.

To change F4 or F5, take the drawer out and work from below. With the Power kit, first free the SADDLE wires inside the mount.
