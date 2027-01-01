# Power board of HEMY v2.1

[HEMY v2.1](../../README.md) · [Buy](../../buy.md) · [Build](../../build.md) · [Wiring](../../wiring.md) · **Power board**

**Never made, only calculated and simulated.** The 12 V of the battery comes in here and goes to the saddle through F1, to the mount and the Polar Base through F2. It is for v2.1 only and takes the place of the fuse board of v2.0, in the same cradle SB-17. No Pololu module any more.

- **Supply turned round:** Q1 and Q5 stay closed, nothing behind them is live.
- **Push button:** it gives an order of 1 to 3 mA, Q2 carries the current. The mount starts softly, with 3 A in place of 55 A.
- **Short circuit in the mount:** Q3 and Q4 open Q2 fully, so that F2 blows and Q2 stays alive.

<img src="power-top.png" width="760" alt="Parts side: Q1, Q5 and R1 at the top left, small parts at the top right, D1 and Q2 in the middle, two fuses at the bottom, wires on the left edge">
<img src="power-bottom.png" width="760" alt="Back: wire holes on the right edge, pins of the fuse holders to cut">

**Limits:** 12 V systems only (10.5 to 14.4 V), 7.5 A for the saddle, 2.25 A without a pause on `MOUNT` for the mount and the Polar Base together (75 % of F2). The mount takes 1.5 A at most in a slew, the base 1.35 A at most while it moves (calculated). Their programs never move both at once. A 15 A fuse near the battery, always.

## Order

**Board:** send [power-gerbers.zip](power-gerbers.zip) to JLCPCB. 2 layers, 42 × 39 mm, 1.6 mm, HASL lead-free, 5 pieces, **copper 2 oz.** With 1 oz it gets too hot. Expect the price of the old fuse board, 35.70 USD for five: same size, same settings.

**Parts:** 12.65 USD at LCSC with the smallest quantities, read on 2026-12-31. One board uses 7.47 USD of them. List with links: [power-bom.csv](power-bom.csv).

| Ref | Part | Qty | LCSC | USD each | Mark on it |
|---|---|---|---|---|---|
| Q1, Q5, Q2 | IPD90P04P4L-04 | 3 | [C3289172](https://www.lcsc.com/product-detail/C3289172.html) | 1.54 | 4P04L04 |
| D1 | SMBJ18A, not CA | 1 | [C168805](https://www.lcsc.com/product-detail/C168805.html) | 0.059 | band |
| D2, D3 | BZT52C12 | 2 | [C173429](https://www.lcsc.com/product-detail/C173429.html) | 0.016 | band |
| R1 | 470 Ω, size 0805 | 1 | [C17710](https://www.lcsc.com/product-detail/C17710.html) | 0.003 | the only small one |
| R2 to R6 | 10 kΩ, size 1206 | 5 | [C17902](https://www.lcsc.com/product-detail/C17902.html) | 0.006 | 1002 |
| C1 | 2.2 µF 50 V, size 1206 | 1 | [C133050](https://www.lcsc.com/product-detail/C133050.html) | 0.096 | none, the big one |
| C2 | 220 nF 50 V, size 0805 | 1 | [C107131](https://www.lcsc.com/product-detail/C107131.html) | 0.014 | none, the small one |
| Q3 | MMBT3906 | 1 | [C84105](https://www.lcsc.com/product-detail/C84105.html) | 0.011 | 2A |
| Q4 | MMBT3904 | 1 | [C84104](https://www.lcsc.com/product-detail/C84104.html) | 0.012 | 1AM |
| F1 | MINI fuse **10 A**, red | 1 | [C151094](https://www.lcsc.com/product-detail/C151094.html) | 0.10 | 10 |
| F2 | MINI fuse **3 A**, violet | 1 | [C151092](https://www.lcsc.com/product-detail/C151092.html) | 0.11 | 3 |
| F1, F2 | Holder Keystone 3549-2 | 2 | [C3206081](https://www.lcsc.com/product-detail/C3206081.html) | 1.19 | - |

LCSC had only 3 fuse holders left. DigiKey has them too: [36-3549-2-ND](https://www.digikey.fr/en/products/result?keywords=36-3549-2-ND), 1.46 EUR.

**You would rather not solder the small parts?** On the same order choose *PCB Assembly*, top side, and give [power-jlc-parts.csv](power-jlc-parts.csv) and [power-jlc-places.csv](power-jlc-places.csv). Before you pay, compare their preview with the first picture: the bands of D1, D2 and D3, the tabs of Q1, Q2 and Q5, the direction of Q3 and Q4. The fuse holders and the wires stay for you. Price not asked yet.

## Solder

You need a 60 to 80 W iron at about 380 °C with a flat tip of 3 to 4 mm, a fine tip, solder of 0.5 to 0.7 mm, flux, tweezers. The copper is thick and takes the heat away: warm the board to about 100 °C if you can.

**One small part:** put a little solder on one pad. Hold the part with the tweezers, melt that solder again and push the part in. Solder the other side, then do the first side once more with fresh solder. A good joint shines and climbs up the end of the part.

1. **Q1 and Q5, then Q2.** In this order: once Q2 is there, the iron cannot reach the tabs of Q1 and Q5. Flux and a thin layer of solder on the large pad, hold the part, then flat tip on the metal tab **and** on the pad until the solder runs, 5 to 10 s. The two thin legs last.
2. **R1,** the small resistor.
3. **D1, D2, D3:** the band of each goes on the side of the white line.
4. **R2, R3, Q4, R6, Q3, R5, R4.** Q3 and Q4 look the same: read the marks with a magnifier.
5. **C1,** the big one, then **C2,** the small one. They have no mark: take them out of their bags one at a time.
6. **Fuse holders,** from the back only, mouth towards the edge of the board. Cut their pins, then file them to 1.7 mm at most: in the cradle only 0.3 mm is free below them.
7. **Test** the board now (below), before the wires.
8. **Wires last,** from the parts side, soldered on the back. They leave over the left edge. `IN` and `SADDLE` 16 AWG, `MOUNT` 22 AWG, button 26 AWG. In the hole `MOUNT +`, **two** red 22 AWG wires twisted together: one for the mount, one that goes back to the Polar Base through the middle contact of the plug INPUT. Round pad = plus, square pad = ground. Read the marks: + and - of `IN` and `MOUNT` are not in the same order as on the fuse board of v2.0. Cut every tail to 1.7 mm at most.

Button: `C` and `G` to its two contacts, either way round; `L+` and `L-` to its lamp. **No solder bridge between `L+` and `MOUNT +`:** it burns the lamp.

## Test without power

Fuses out, nothing connected. "Diode" is the range of the multimeter with the arrow. Left, right, up: as on the first picture.

| Between | Expected |
|---|---|
| `IN -` and `SADDLE -`, `MOUNT -`, `L-`, `G` | beep |
| `IN +` and the tabs of Q1 and Q5 | beep |
| right contact of F1, and: right contact of F2, left leg of Q1, left leg of Q5 | beep |
| left contact of F1 and `SADDLE +` · left contact of F2 and upper leg of Q2 · tab of Q2 and `MOUNT +` | beep |
| + and - of `IN`, of `SADDLE`, of `MOUNT` · `L+` and `MOUNT +` | no beep |
| diode, red on `IN +`, black on the right contact of F1 | 0.3 to 0.7 V. Leads swapped: nothing |
| diode, red on the right contact of F1, black on `IN -` | **nothing.** A figure: D1 or D2 is turned round |
| diode, red on the lower leg of Q2, black on the left contact of F2 | 0.5 to 0.8 V. Leads swapped: nothing. Otherwise D3 is turned round |
| right leg of Q1 and `IN -` | 470 Ω |
| `C` and the right contact of F1 · `C` and the lower leg of Q2 · `L+` and `MOUNT +` | 10 kΩ |

Touch the legs themselves, not the pads: this finds a leg that is not soldered.

## First power

Bench supply at 13 V, **limited to 0.5 A.** Saddle and mount not connected.

1. **No fuse.** 13 V on the right contact of F1 and F2, less than 5 mA. Between `IN +` and the right contact of F1: less than 0.05 V. With 0.4 V or more, Q1 and Q5 stay closed: look at D2 and R1.
2. **Swap + and -.** No current, 0 V on the right contacts. If not, stop.
3. **Right way again, F2 still out, button pressed:** 11 to 13 V across R6. If not, look at Q3 and Q4: they may be swapped.
4. **F2 in, button released:** less than 3 V on `MOUNT +`. **Pressed:** 13 V, and the lamp lights.
5. **F1 in:** 13 V on `SADDLE +`.
6. **In the mount,** after one hour with the current you really use: the board stays below 60 °C.

## What if

Calculated and simulated at 14.4 V, with a cable of 1.5 m.

| What happens | Result |
|---|---|
| + and - swapped | nothing works, nothing breaks |
| pulled out while it runs, put back the wrong way at once | nothing breaks. The saddle sees -1 V for a few millionths of a second |
| short circuit in the mount | F2 blows. Q2 reaches about 71 °C, or 117 °C if the button is pressed on the short circuit |
| short circuit in the saddle | F1 blows in 4 to 8 ms, the mount restarts |
| **5 A or 10 A in F2** | **the next short circuit can destroy Q2.** v2.0 has 5 A there, v2.1 has 3 A |
| two wires of the button touch, or one touches the mount | nothing breaks. The mount stays on or the lamp stays dark |
| a wire of the button is cut | the mount stays off, or the lamp stays dark |
| lamp wires swapped | the lamp stays dark. Swap them |
| Q3 and Q4 swapped | the mount works, but the next short circuit can destroy Q2: test 3 finds it |
| 24 V (not simulated) | expect a dead D1 and a blown 15 A fuse near the battery. Then replace D1 and test everything |

**Heat:** 1.1 W on the whole board with 7.5 A in the saddle and 1.6 A in the mount. That is about 35 °C above the air around it and 42 °C at the hottest place, the same as the old board. Calculated the same way for both, good to a factor of 1.5 at best: measure.

## Change the board

[Schematic](power-schematic.pdf). `schematic.py`, `build.py`, `placement.py` and `texts.py` make the KiCad files, `export.sh` does all in one minute. Change the scripts, not the board. The reports: [electrical](erc-report.txt), [design rules](drc-report.txt), [nets and cradle](check-report.txt), [current and heat](current-report.txt), [simulation](sim/results.txt).

`sim/simulate.py -v` runs the simulation again (ngspice). The models are ours, made from the figures of the data sheets: none comes from a maker. 3D models of the parts: KiCad, CC-BY-SA 4.0 with its exception for designs.
