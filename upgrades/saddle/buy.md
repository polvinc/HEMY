[Home](../../README.md) · [All upgrades](../README.md) · [Saddle kit](README.md) · **Buy** · [Build](build.md) · [Use](use.md) · *[En français](buy.fr.md)*

# Buy the Saddle kit

About 220 EUR for the whole kit: first guess, shipping and tax included. The saddle has no quote in 7075 yet. Four orders:

| Order | You get | File to send |
|---|---|---|
| [1. Machining](#1-machining) | 2 models, 3 aluminium parts | [zip](downloads/HEMY-Saddle-kit_NOT-TESTED_1-machining.zip?raw=true) |
| [2. Printing](#2-printing) | 3 models, 4 pieces, and 2 trial parts | [STEP](downloads/HEMY-Saddle-kit_NOT-TESTED_2-printing_STEP.zip?raw=true) for a service, [STL](downloads/HEMY-Saddle-kit_NOT-TESTED_2-printing_STL.zip?raw=true) for your printer |
| [3. Boards](#3-boards) | 2 boards | [zip](downloads/HEMY-Saddle-kit_NOT-TESTED_3-boards.zip?raw=true) |
| [4. Shops](#4-shops) | connectors, wires, screws | - |

## Measure first, buy the metal last

Buy the two [trial parts](#trial-parts) and the screws first. With them, you check your mount before you pay for the metal.

1. Take the old saddle off: steps 13 to 18 of [Build](build.md#open-the-mount).
2. Count the threads in the DEC output ring: **16 free threads and 4 recessed screws.**
3. Measure the hollow shaft: 19 mm inside. It stands out of the ring by 8.5 mm, **8.7 mm at most**.
4. Measure the boss of the DEC reducer, the round part that stands out: 45.0 mm. Measure the round body of both clamps: 23.0 mm. If yours is larger, ask the workshop for a bore of your measure + 0.10 mm.
5. Fit the plastic saddle with its 12 screws, the clamps and the knobs. Turn DEC by hand through a full turn, knobs tight, then open by 8 mm. Nothing may touch.

Another count, a smaller shaft or one that stands out more: do not order, [write to us](https://github.com/polvinc/HEMY/issues). Meanwhile, the old saddle can go back on. **Never put a telescope on the plastic saddle.**

## 1. Machining

> [!WARNING]
> **SD-01 holds the telescope: aluminium 7075-T6 only, never 6061.** In 6061-T6, the calculated margin falls to 1.0 in the worst case: the saddle could bend. JLCCNC selects `Aluminum 6061` by default: change it to 7075, and paste the text below into the remark.

<!-- zip: 1-machining -->
| Ref | Qty | Part | Material | Size, mm | To know | Files | |
|---|---|---|---|---|---|---|---|
| SD-01 | 1 | Saddle | 7075-T6 ONLY, anodised | 120 x 100 x 32.2 | 15 threads: see the drawing. Bores of 45.1 and 23.1 mm: +0.05/0 after anodising | [STEP](step/SD-01%20Saddle.step?raw=true), [drawing](drawings/SD-01%20Saddle.pdf) | <img src="pictures/parts/SD-01.png" width="110" alt="Saddle"> |
| SD-02 | 2 | Stop plate | 6061-T6, 8 mm thick | 40 x 12 x 8 | For a Losmandy bar only. Easy to make at home from flat bar 12 x 8: two countersunk holes, 30 mm apart | [STEP](step/SD-02%20Stop%20plate.step?raw=true) | <img src="pictures/parts/SD-02.png" width="110" alt="Stop plate"> |

At [JLCCNC](https://jlccnc.com), the choices of the web page count more than the drawing:

| Part | Material | Threads | Finish |
|---|---|---|---|
| SD-01 | **7075** | **Yes,** and add the PDF drawing | bead blasting and anodising, natural or black |
| SD-02 | 6061 | No | as machined, or anodising |

Paste each text into the box `CNC Remark` of its part. If you measured a larger bore, change it in the text.

<!-- text: 1-machining -->
```text
SD-01 Saddle, 1 piece, never built before. Aluminium 7075-T6 ONLY. Not 6061, not 6082.
Please follow the two-page drawing, revision C, for the 15 threads (H4 to H8), depths and tolerances: the STEP file shows threads as plain holes.
After anodising: bores 45.1 mm and 23.1 mm (two), +0.05/0.
Anodising, natural or black, 10 to 20 micrometres. Plug the threads.
Right file: 184 256 mm3, nothing engraved.
Please confirm the drawing.
```

<!-- text: 1-machining -->
```text
SD-02 Stop plate, 2 pieces: aluminium 6061-T6, 40 x 12 x 8 mm. Two holes of 5.5 mm, countersunk to 11 mm at 90 degrees on one face, for M5 flat head screws. No thread, no drawing. As machined, or anodised.
```

## 2. Printing

**From a printing service, in SLS** (a laser melts nylon powder)

<!-- zip: 2-printing -->
| Ref | Qty | Part | Material | Size, mm | How to print | Files | |
|---|---|---|---|---|---|---|---|
| SD-03 | 2 | Cable tube | SLS PA12, never filament | 62.4 x 53.5 x 70.5 | One to fit, one spare. With filament, its foot would break if the wires were pulled | [STL](stl/SD-03%20Cable%20tube.stl?raw=true), [STEP](step/SD-03%20Cable%20tube.step?raw=true) | <img src="pictures/parts/SD-03.png" width="110" alt="Cable tube"> |

**On your printer, or from the same service**

<!-- zip: 2-printing -->
| Ref | Qty | Part | Material | Size, mm | How to print | Files | |
|---|---|---|---|---|---|---|---|
| SD-05 | 1 | Drawer | PETG or PA12 | 66.4 x 24.8 x 23.7 | Front face on the bed, 4 walls, 60 % infill or more, no support | [STL](stl/SD-05%20Drawer.stl?raw=true), [STEP](step/SD-05%20Drawer.step?raw=true) | <img src="pictures/parts/SD-05.png" width="110" alt="Connector drawer"> |
| SD-06 | 1 | Drawer lid | PETG or PA12, as the drawer | 66.4 x 25.2 x 9.5 | The same | [STL](stl/SD-06%20Drawer%20lid.stl?raw=true), [STEP](step/SD-06%20Drawer%20lid.step?raw=true) | <img src="pictures/parts/SD-06.png" width="110" alt="Lid of the connector drawer"> |

<!-- text: 2-printing -->
```text
The quantity is in the name of each file: 2 pieces of SD-03.
SD-03: nylon PA12, by SLS only, never filament. Please remove all the powder, also from the two notches at the free end.
SD-05 and SD-06: nylon PA12, by SLS. Or PETG with filament: front face on the bed, 4 walls, 60 % infill or more, no support.
```

At [JLC3DP](../../hemy-v2.0/order/2-printing.md#at-jlc3dp), order the three in SLS nylon, and ask which of its nylons is PA12: its pages do not say it. The trial parts can be in PLA.

### Trial parts

They are not in the zips. **Never use them with a telescope.**

<!-- links: 2-printing -->
| Ref | Qty | Part | Material | Size, mm | How to print | Files | |
|---|---|---|---|---|---|---|---|
| SD-04 | 1 | Trial tube | PETG or PLA | 62.4 x 53.5 x 70.0 | Standing on its three tabs, supports inside the rim. It is marked `TRIAL` | [STL](stl/SD-04%20Trial%20tube.stl?raw=true), [STEP](step/SD-04%20Trial%20tube.step?raw=true) | <img src="pictures/parts/SD-04.png" width="110" alt="Trial tube"> |
| SD-01 | 1 | Saddle in plastic | any plastic | 120 x 100 x 32.2 | About 184 cm³ if solid. Cut an M6 thread in the knob holes, or drill them to 6.3 mm and hold the knobs with tape | [STEP](step/SD-01%20Saddle.step?raw=true) | <img src="pictures/parts/SD-01.png" width="110" alt="Saddle, trial in plastic"> |

## 3. Boards

One of each. The 12 V and the USB have separate boards: 12 V can never reach a USB contact through a connector.

<!-- zip: 3-boards -->
| Ref | Qty | Board | Settings | Size, mm | To know | Files | |
|---|---|---|---|---|---|---|---|
| SD-12V | 1 | 12 V board | 2 layers - 1.6 mm - 2 oz | 47.4 x 17.6 | **2 oz (70 µm) copper, both faces.** With 1 oz, it heats three times more | [gerber](boards/saddle12v/saddle12v-gerbers.zip?raw=true), [parts](boards/saddle12v/saddle12v-bom.csv), [positions](boards/saddle12v/saddle12v-pos.csv) | <img src="boards/saddle12v/render/saddle12v-top.png" width="110" alt="12 V board"> |
| SD-USB | 1 | USB board | 2 layers - 1.0 mm - 1 oz | 24.0 x 17.6 | **1.0 mm thick,** not 1.6 | [gerber](boards/saddleusb/saddleusb-gerbers.zip?raw=true), [parts](boards/saddleusb/saddleusb-bom.csv), [positions](boards/saddleusb/saddleusb-pos.csv) | <img src="boards/saddleusb/saddleusb-top.png" width="110" alt="USB board"> |

<!-- text: 3-boards -->
```text
Two different boards. Bare boards, no assembly: the parts and position files are for a later order.

SD-12V: 2 layers, 1.6 mm, surface finish HAL lead-free.
Copper: 2 oz (70 micrometres) on BOTH faces. Please confirm it.
Please accept: plated slots 0.6 mm wide, and 0.5 mm of board left between two holes of 1.6 mm and the edge.

SD-USB: 2 layers, thickness 1.0 mm, NOT 1.6 mm. Copper 1 oz. Surface finish: any.
Please accept: plated slots 0.6 mm wide that end 0.58 mm from the edge.
```

- **Polarity of the XT60: check it before you order.** Print the 12 V board at 1:1. Hold the real XT60PW-F **under** the paper, pins up, nose to the front: its moulded + falls on the square pad marked +, on the left.
- The contacts of the USB connector are 0.5 mm apart. If you have no hot air, order the USB board assembled, with USB4105-GF-A-060 for J1, and check the direction of U1, D1 and J1 in the preview.
- **USB adapter PCB09, 1 piece.** Reuse yours: it is soldered to the cable of the old saddle. Or order [a new one](../../hemy-v2.0/order/3-boards.md#options), with the file of **March 2025**.

### Option: link board

It replaces PCB09 and lets both USB sockets work: see [its page](link-board.md), and [how to order it](boards/linkboard/README.md#order).

<!-- links: 3-boards -->
| Ref | Qty | Board | Settings | Size, mm | To know | Files | |
|---|---|---|---|---|---|---|---|
| SD-link | 1 | Link board | 4 layers - 1.6 mm - 1 oz | 31.6 x 11.9 | Smallest hole 0.3 mm, gap 0.15 mm. At JLCPCB, stack-up JLC04161H-7628. Assembly of the back only | [gerber](boards/linkboard/linkboard-gerbers.zip?raw=true), [parts](boards/linkboard/linkboard-bom.csv), [positions](boards/linkboard/linkboard-pos-back.csv) | <img src="boards/linkboard/linkboard-front.png" width="110" alt="Link board"> |

| Buy | For the link board | Link |
|---|---|---|
| 5 | Socket JST GH, 5 contacts, SM05B-GHS-TB (J2) | [C189896](https://www.lcsc.com/product-detail/C189896.html) |
| 5 | Socket JST SH, 4 contacts, SM04B-SRSS-TB (J3, J4) | [C160404](https://www.lcsc.com/product-detail/C160404.html) |
| 20 | Pin header 2 × 2, 2.54 mm, PZ254V-12-4P (J1) | [C492419](https://www.lcsc.com/product-detail/C492419.html) |
| 1 | Housing JST GHR-05V-S, and 5 wires 28 AWG already crimped for it | housing: [C160419](https://www.lcsc.com/product-detail/C160419.html). Wires: search for: JST GH pre-crimped wire |
| 1 | "Qwiic" cable, 100 mm, one JST SH 4-pin plug or two | search for: Qwiic cable 100 mm |
| 1 of each | Qwiic cables 300 mm and 200 mm, **two** plugs. With the Homing kit only | search for: Qwiic cable |

## 4. Shops

LCSC for the electronics. The rest comes from the shops where you bought the parts and the screws of your mount. "Buy" counts the spares.

### LCSC

| Buy | What | Select this | Link |
|---|---|---|---|
| 1 | XT60 socket J2 | Amass XT60PW-F. Its pins must come through a board of 1.6 mm | [C428722](https://www.lcsc.com/product-detail/C428722.html) |
| 2 | 12 V jacks J3 and J4 | Same Sky PJ-063AH, 5.5 × 2.1 mm, 8 A | [C22434582](https://www.lcsc.com/product-detail/C22434582.html). None left on 29 December 2026: [DigiKey](https://www.digikey.fr/en/products/result?keywords=PJ-063AH) has it |
| 4 | Fuses F4 and F5, soldered | 5 A **slow-blow**, 1206, 63 V: SF-1206SA500M-2, slow blow by its Bourns data sheet | [C3177555](https://www.lcsc.com/product-detail/C3177555.html). 36 in stock (30 Dec) |
| 5 | Fuse F1, **with** the Power kit | MINI fuse **10 A**. Already in the list of the Power kit: buy it once | [C151094](https://www.lcsc.com/product-detail/C151094.html) |
| 5 | Fuse F1, **without** it | MINI fuse **3 A** | [C151092](https://www.lcsc.com/product-detail/C151092.html) |
| 20 | Pin header, for a new PCB09 only | 2 × 2, 2.54 mm | [C492419](https://www.lcsc.com/product-detail/C492419.html) |
| 1 of each | Parts of the USB board, if you solder it yourself | - | [its list](boards/saddleusb/saddleusb-bom.csv). J1 out of stock at LCSC (30 Dec): take [C3020560](https://www.lcsc.com/product-detail/C3020560.html) and file its stakes flush under the board |

### Screws

Most of the Bricovis references are those of the [HEMY v2.1 list](../../hemy-v2.1/buy.md).

| Buy | What | Use |
|---|---|---|
| 12 | Socket head M3x30, **class 12.9**: [`TCHC03/030A12NOPF`](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-acier-12-9-noir-filetage-partiel-din-912-tchca12nopf/#TCHC03/030A12NOPF) | Saddle. Reuse yours if the heads are marked 12.9 |
| 3 | Countersunk M3x8, ISO 10642: [`TFHC03/008A2EF`](https://www.bricovis.fr/produit-vis-a-tete-fraisee-hexagonale-creuse-filetage-total-inox-a2-din-7991-tfhca2/#TFHC03/008A2EF) (DIN 7991) | Cable tube |
| 2 | Button head M3x25, ISO 7380: [`TBHC03/025A2`](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/025A2) | Drawer and lid |
| 4 | Countersunk M5x16, ISO 10642, **steel 8.8 or higher**: [`TFHC05/016A10NOEF`](https://www.bricovis.fr/produit-vis-a-tete-fraisee-hexagonale-creuse-filetage-total-acier-10-9-noir-din-7991-tfhca10noef/#TFHC05/016A10NOEF) (DIN 7991, class 10.9) | Stop plates |
| 2 | M2x8 with nut, head of 4 mm at most: [`TCHC02/008A2EF`](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-inox-a2-filetage-total-din-912-tchca2ef/#TCHC02/008A2EF), nut [`ECRHU02A2`](https://www.bricovis.fr/produit-ecrou-hu-inox-a2-din-934-ecrhua2/#ECRHU02A2) | Boards |
| 2 | Screw for your telescope bar, standing out 3 to 8 mm | Stops |
| 1 | Hex spacer M3, 11 mm, male-female, 6 mm thread | USB adapter, if yours has none |
| 2 | Option: brass insert M2x3, 3.2 mm | In the drawer, for USB-C cables with screws |

### Wires and ties

| Buy | What | Use |
|---|---|---|
| 0.4 m of each | Silicone wire **16 AWG**, red and black, copper, 200 °C: DFRobot [`FIT0584`](https://www.digikey.fr/en/products/detail/dfrobot/FIT0584/9559253), 1 m of each | 12 V |
| 0.6 m | Shielded USB 2.0 cable, **28AWG/1P + 28AWG/2C**, as soft as possible, 4.7 mm thick at most | USB |
| 0.1 m | Braided sleeve, PET, 6 mm: [GAIT06](https://www.gotronic.fr/art-gaine-tressee-gait06-15337.htm) | 12 V wires |
| 4 | Zip tie 3.6 × 300 mm, band 1.2 mm thick at most | USB cable |
| 8 | Zip tie 2.5 × 100 mm: [`COLSER02.5/98NYLNO`](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER02.5/98NYLNO) (98 mm) | Drawer, motor cables |
| 4 | Zip tie 2.5 × 150 mm, if the Power kit is already fitted: [`COLSER02.6/160NYLN`](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER02.6/160NYLN) (160 mm) | To tie its wires again |
| - | Polyimide tape, yellow tape 3 mm, heat-shrink ([set GT40N](https://www.gotronic.fr/art-pochette-de-gaine-thermo-noire-gt40n-5175.htm)), threadlocker ([Loctite 243](https://www.bricovis.fr/produit-frein-filet-moyen-loctite-243-5ml-loc2435ml/)), 0.5 mm card | - |

**With the Power kit, no XT30:** the pair is in the list of that kit, female half on the fuse board, male half for the saddle. Never keep a spare XT30 near the mount: it must never go on `INPUT`.

**Without the Power kit, add:** 1 pair of XT30U connectors ([LCSC C99101](https://www.lcsc.com/product-detail/C99101.html), [LCSC C99102](https://www.lcsc.com/product-detail/C99102.html)), 1 in-line holder for F1, 10 mm thick at most, 1 fuse of 5 A ([LCSC C151093](https://www.lcsc.com/product-detail/C151093.html)) with its holder for the supply cable, 1 plug with 2 pins, 2.54 mm pitch (male pins: [LCSC C492401](https://www.lcsc.com/product-detail/C492401.html)), for `IN1`, 18 AWG wire, red and black, 15 mm of soft sleeve, 3 to 3.5 mm inside, for the brake wires.

## When the parts arrive

| Part | Good | If not |
|---|---|---|
| Saddle, bores | 45.10 to 45.15 mm, and 23.10 to 23.15 mm. The clamps run freely | send it back |
| Saddle, threads | every screw and both knobs go in by hand. 3 small M3 threads between the 12 plain holes | send it back |
| Saddle, cable channel and central bore | no sharp edge | fine file |
| Cable tube, total length | 70.5 mm, ± 0.3 | try the other tube. Both wrong: ask the shop for new ones |
| Cable tube, free end | 16.2 to 16.5 mm outside | sand it |
| Its two notches | a 1.8 mm drill goes in, a 2.0 mm one does not. 3.3 to 3.5 mm deep, no powder | too small: file. Too large: use the other tube |

**Next:** [build the kit](build.md).
