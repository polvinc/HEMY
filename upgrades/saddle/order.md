# Order the Saddle kit

[All upgrades](../README.md) · [Saddle kit](README.md) · **Order** · [Build](build.md) · [Use](use.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

**In this order:** the two trial parts and the screws first. Then measure your mount and try the plastic saddle (section 0). Then the other printed parts, the boards and the shops. The metal last.

| | You get | File to send |
|---|---|---|
| [1. Machining](#1-machining) | 2 models, 3 aluminium parts | [zip](downloads/HEMY-Saddle-kit_NOT-TESTED_1-machining.zip?raw=true) |
| [2. Printing](#2-printing) | 3 models, 4 pieces, and 2 trial parts | [STEP](downloads/HEMY-Saddle-kit_NOT-TESTED_2-printing_STEP.zip?raw=true) for a service, [STL](downloads/HEMY-Saddle-kit_NOT-TESTED_2-printing_STL.zip?raw=true) for your printer |
| [3. Boards](#3-boards) | 2 boards, and their parts | [zip](downloads/HEMY-Saddle-kit_NOT-TESTED_3-boards.zip?raw=true) |
| [4. Shops](#4-shops) | screws, wire, connectors, fuses, ties | - |

No quote yet: the price that JLCCNC shows first for the saddle is for 6061, which must not be used. First guess for the whole kit: 220 EUR, shipping and tax included. Some [tools](build.md#tools) are special: read their list too.

## 0. Measure first

### Before you order the metal

Do this with the **old saddle off**: follow the [rules for every kit](../rules.md#rules-for-every-kit), then steps 1 to 10 of [Fit it on the mount](build.md#fit-it-on-the-mount).

1. Look at the DEC output ring, from the saddle side. Count **16 free threads and 4 recessed screws**, 90° apart.
2. Measure the inside of the hollow shaft: 19 mm expected.
3. Measure how far the hollow shaft stands out of the ring: 8.5 mm expected, **8.7 mm at most**. If the count of step 1 is different, if the shaft is smaller inside or if it stands out more, do not order: [write to us](https://github.com/polvinc/HEMY/issues).
4. Measure the boss of the DEC reducer, the round part that stands out: 45.0 mm expected. Measure the round body of both clamps: 23.0 mm expected. If a part is larger, ask the workshop for this bore: your measure + 0.10 mm.
5. Compare your two clamps with the clamp bores of the [drawing](drawings/SD-01%20Saddle.pdf). In the 3D model, their flat is 1.35 mm below the axis of the round body, and their hole 6.45 mm below it.
6. Print the saddle in plastic: SD-01 of the [two trial parts](#two-trial-parts). Fit it with its 12 screws, tightened by hand, then with its clamps and its knobs. In this part, the knob holes are plain, 5.0 mm: cut an M6 thread in the plastic. Without a tap, drill them to 6.3 mm and hold each knob with a little tape. Turn DEC by hand through a full turn with the knobs in their tight position, then again with the knobs open by 8 mm. Nothing must touch.
7. **To use the mount while you wait for the metal,** put the old saddle back as in steps 4 to 9 of [Go back to v2.0](use.md#go-back-to-v20). Never put a telescope on the plastic saddle.

## 1. Machining

2 models, 3 pieces. [Download the zip](downloads/HEMY-Saddle-kit_NOT-TESTED_1-machining.zip?raw=true)

> [!WARNING]
> **SD-01 holds the telescope: 7075-T6 only, never 6061.** In 6061-T6 it could start to bend: see the [margins](README.md#metal-7075-t6-only). JLCCNC selects `Aluminum 6061` by default: change it to 7075 for SD-01. The text to paste below asks for the exact metal, 7075-T6: do not leave it out.

<!-- zip: 1-machining -->
| | Ref | Qty | Part | Material | Size, mm | Text for the shop | Files |
|---|---|---|---|---|---|---|---|
| <img src="pictures/parts/SD-01.png" width="110" alt="Saddle"> | SD-01 | 1 | Saddle | 7075-T6 ONLY, anodised | 120 x 100 x 32.2 | **15 threads: see the drawing.** Bores of 45.1 and 23.1 mm: +0.05/0 after anodising | [STEP](step/SD-01%20Saddle.step?raw=true), [drawing](drawings/SD-01%20Saddle.pdf) |
| <img src="pictures/parts/SD-02.png" width="110" alt="Stop plate"> | SD-02 | **2** | Stop plate | 6061-T6, 8 mm thick | 40 x 12 x 8 | Two holes of 5.5 mm, countersunk to 11 mm, no thread. As machined, or anodised | [STEP](step/SD-02%20Stop%20plate.step?raw=true) |

**For the saddle, send the STEP file and the two-page drawing together.** The STEP file gives the shape. The drawing gives the threads, the depths and the tolerances, which the STEP file does not hold. Ask the workshop to confirm that it has read the drawing. The right file is revision C: **184 256 mm³**, and 3 small threads M3 on the floor of the round pocket. The printed parts of this page do not fit a saddle of revision A or B.

**You can make the two stop plates at home:** they are two pieces of flat bar, 12 x 8 mm, with two countersunk holes 30 mm apart. You need them for a Losmandy bar only.

If a measure of [section 0](#0-measure-first) asks for a larger bore, change the size in the text of SD-01 first, and tell the workshop that it replaces the one of the drawing.

At JLCCNC, set this on the web page, because its choices count more than the drawing and the text:

| Part | Material | Threads | Finish | Quantity |
|---|---|---|---|---|
| SD-01 | **7075** | **Yes,** with the PDF drawing | bead blasting and anodising, natural or black | 1 |
| SD-02 | 6061 | No | as machined, or anodising | **2** |

Then paste each text into the box `CNC Remark` of its part:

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

The [complete kit](step/Saddle%20kit%20complete.step?raw=true) is also there, with every part in place. The 12 M3x30 screws, the clamps and the knobs are not in it.

## 2. Printing

3 models, 4 pieces: one is a spare. Download the [STEP files](downloads/HEMY-Saddle-kit_NOT-TESTED_2-printing_STEP.zip?raw=true) for a printing service, or the [STL files](downloads/HEMY-Saddle-kit_NOT-TESTED_2-printing_STL.zip?raw=true) for your own printer. **SD-03 is in both zips, but never print it with filament.**

**And 2 trial parts: print them first.** They are not in the zips: take their files in [their table](#two-trial-parts).

**From an SLS printing service** (SLS: a laser melts nylon powder)

<!-- zip: 2-printing -->
| | Ref | Qty | Part | Material | Size, mm | How to print | Files |
|---|---|---|---|---|---|---|---|
| <img src="pictures/parts/SD-03.png" width="110" alt="Cable tube"> | SD-03 | **2** | Cable tube | SLS PA12, never filament | 62.4 x 53.5 x 70.5 | One to fit, one spare. No support and no print direction to choose: by calculation, standing and lying both suit | [STL](stl/SD-03%20Cable%20tube.stl?raw=true), [STEP](step/SD-03%20Cable%20tube.step?raw=true) |

Order two, because the usual tolerance of SLS, about ±0.3 mm, is wider than what this tube accepts. In PETG, PLA or ASA, its foot would break too early if the wires were pulled.

**On your printer, or from a service**

<!-- zip: 2-printing -->
| | Ref | Qty | Part | Material | Size, mm | How to print | Files |
|---|---|---|---|---|---|---|---|
| <img src="pictures/parts/SD-05.png" width="110" alt="Connector drawer"> | SD-05 | 1 | Drawer | PETG or PA12 | 66.4 x 24.8 x 23.7 | Front face on the bed, 4 walls, 60 % infill or more, no support | [STL](stl/SD-05%20Drawer.stl?raw=true), [STEP](step/SD-05%20Drawer.step?raw=true) |
| <img src="pictures/parts/SD-06.png" width="110" alt="Lid of the connector drawer"> | SD-06 | 1 | Drawer lid | PETG or PA12, as the drawer | 66.4 x 25.2 x 9.5 | Front face on the bed, 4 walls, 60 % infill or more, no support. Its engraved scale is then on the side | [STL](stl/SD-06%20Drawer%20lid.stl?raw=true), [STEP](step/SD-06%20Drawer%20lid.step?raw=true) |

#### Two trial parts

They check the fit. **Never use them with a telescope.**

<!-- links: 2-printing -->
| | Ref | Qty | Part | Material | Size, mm | How to print | Files |
|---|---|---|---|---|---|---|---|
| <img src="pictures/parts/SD-04.png" width="110" alt="Trial tube"> | SD-04 | 1 | Trial tube | PETG or PLA | 62.4 x 53.5 x 70.0 | Standing, its three tabs on the bed. Supports inside the rim. It is marked `TRIAL` | [STL](stl/SD-04%20Trial%20tube.stl?raw=true), [STEP](step/SD-04%20Trial%20tube.step?raw=true) |
| <img src="pictures/parts/SD-01.png" width="110" alt="Saddle, trial in plastic"> | SD-01 | 1 | Saddle in plastic | any plastic | 120 x 100 x 32.2 | No settings are given. About 184 cm³ if solid. No STL: open the STEP file in your slicer | [STEP](step/SD-01%20Saddle.step?raw=true) |

<!-- text: 2-printing -->
```text
The quantity is in the name of each file: 2 pieces of SD-03.
SD-03: nylon PA12, by SLS only, never filament. Please remove all the powder, also from the two notches at the free end.
SD-05 and SD-06: nylon PA12, by SLS. Or PETG with filament: front face on the bed, 4 walls, 60 % infill or more, no support.
```

**At JLC3DP** ([its rules](../../hemy-v2.0/order/2-printing.md#at-jlc3dp), read in December 2026):

| Parts | What to choose |
|---|---|
| SD-03 | SLS nylon. Its pages do not say which of its SLS nylons is PA12: ask before you order, because the tube is calculated for PA12 |
| SD-05 and SD-06 | the same nylon. There is no PETG, and ASA is refused: too small |
| SD-01 and SD-04, the trial parts | PLA |

**With filament, use the STL files:** they already lie on the bed in the right direction, and the STEP files do not. Only the plastic SD-01 has no STL: use its STEP file.

## 3. Boards

2 boards, one of each. [Download the zip](downloads/HEMY-Saddle-kit_NOT-TESTED_3-boards.zip?raw=true)

One is for 12 V and one for USB, so that 12 V can never reach a USB contact through a shared connector.

<!-- zip: 3-boards -->
| | Ref | Qty | Board | Settings | Size, mm | Text for the shop | Files |
|---|---|---|---|---|---|---|---|
| <img src="boards/saddle12v/render/saddle12v-top.png" width="110" alt="12 V board"> | SD-12V | 1 | 12 V board | 2 layers - 1.6 mm - 2 oz | 47.4 x 17.6 | **2 oz (70 µm) copper, both faces** | [gerber](boards/saddle12v/saddle12v-gerbers.zip?raw=true), [parts](boards/saddle12v/saddle12v-bom.csv), [positions](boards/saddle12v/saddle12v-pos.csv) |
| <img src="boards/saddleusb/saddleusb-top.png" width="110" alt="USB board"> | SD-USB | 1 | USB board | 2 layers - 1.0 mm - 1 oz | 24.0 x 17.6 | **1.0 mm thick,** not 1.6 | [gerber](boards/saddleusb/saddleusb-gerbers.zip?raw=true), [parts](boards/saddleusb/saddleusb-bom.csv), [positions](boards/saddleusb/saddleusb-pos.csv) |

<!-- text: 3-boards -->
```text
Two different boards. Bare boards, no assembly: the parts and position files are for a later order.

SD-12V: 2 layers, 1.6 mm, surface finish HAL lead-free.
Copper: 2 oz (70 micrometres) on BOTH faces. Please confirm it.
Please accept: plated slots 0.6 mm wide, and 0.5 mm of board left between two holes of 1.6 mm and the edge.

SD-USB: 2 layers, thickness 1.0 mm, NOT 1.6 mm. Copper 1 oz. Surface finish: any.
Please accept: plated slots 0.6 mm wide that end 0.58 mm from the edge.
```

1. Order a few bare boards first, not assembled ones. Before you order them, buy the parts of the table below, print the boards at 1:1 and lay the real parts on the print.
2. **Polarity of the XT60: check it before you order.** Hold the real XT60PW-F **under** the 1:1 print of the 12 V board, pins up, nose to the front. The moulded + and the square side must fall on the square pad marked +, on the left.
3. Do not accept 1 oz copper for the 12 V board: it would heat about three times more at 10 A.
4. For the USB connector, prefer **USB4105-GF-A-060**. Its legs stay inside a 1.0 mm board. Those of USB4105-GF-A must be filed flush.
5. The contacts of the USB connector are 0.5 mm apart. After the trial with bare boards, order this board assembled (change the first line of the text), or use solder paste and hot air. Leave out the rows of the parts list that have no LCSC number. The parts list decides the exact parts, not the position file: J1 is USB4105-GF-A-060. Check the direction of U1, D1 and J1 in the preview.
6. If the 12 V board is assembled by the maker, check F4, F5, J2, J3 and J4 in the preview too: they are on the back, and the position file gives the angles of KiCad, which the maker may read turned.

### Parts to solder on the 12 V board

| Buy | What | Select this | Link |
|---|---|---|---|
| 1 | XT60 socket J2 | **Amass XT60PW-F**. Some are moulded XT60PW-F20 (2 mm pins): check that they come through a 1.6 mm board | [C428722](https://www.lcsc.com/product-detail/C428722.html) |
| 2 | 12 V jacks J3 and J4 | **Same Sky PJ-063AH**, 5.5 × 2.1 mm, 8 A | [C22434582](https://www.lcsc.com/product-detail/C22434582.html) |
| 4 (2 spare) | Fuses F4 and F5, soldered | 5 A **slow-blow**, 1206, 63 V: **Yageo JB12S5001R** | search for: Yageo JB12S5001R. Not found at LCSC on 23 December 2026 |

The links go to the shop LCSC. They were opened on 25 December 2026. The stock was not checked. The parts of the USB board are in its [parts list](boards/saddleusb/saddleusb-bom.csv), with their LCSC numbers: the maker fits them if you order it assembled. Pin tables and soldering: [boards of the Saddle kit](boards/README.md).

### USB adapter PCB09

1 piece. It joins the USB cable of the saddle to the main board. Reuse yours, or order a bare one with the **March 2025** file: it is with the [options of the mount](../../hemy-v2.0/order/3-boards.md#options), PCB09. A new one also needs a 2 × 2 pin header, 2.54 mm pitch: [C492419](https://www.lcsc.com/product-detail/C492419.html).

An adapter made from the April 2025 file has **no ground**: check it with the multimeter, and repair it as in the [known issues](../../hemy-v2.0/wiring.md#known-issues-of-the-boards).

### Option: link board

**Option, prototype:** the [link board](link-board.md) replaces the USB adapter PCB09. Both USB sockets then stay usable, and the USB cable has a plug. It changes the steps marked "PCB09" of the [build page](build.md). Its page lists [its parts](link-board.md#parts). Read [how to order it](boards/linkboard/README.md#order) first.

<!-- links: 3-boards -->
| | Ref | Qty | Board | Settings | Size, mm | Text for the shop | Files |
|---|---|---|---|---|---|---|---|
| <img src="boards/linkboard/linkboard-front.png" width="110" alt="Link board"> | SD-link | 1 | Link board | 4 layers - 1.6 mm - 1 oz | 31.6 x 11.9 | Smallest hole 0.3 mm, smallest gap 0.15 mm. At JLCPCB, stack-up JLC04161H-7628. Assembly of the back only | [gerber](boards/linkboard/linkboard-gerbers.zip?raw=true), [parts](boards/linkboard/linkboard-bom.csv), [positions](boards/linkboard/linkboard-pos-back.csv) |

## 4. Shops

No shop link is known yet, except for the fuses: search for the exact name. "Buy" counts the spares.

<!-- same: supply-kits -->
**With the Power or the Saddle kit: 11 to 15 V only.** The sockets of the saddle give the voltage of your supply: 19 V would go into your camera.

### Screws

| Buy | What | Use |
|---|---|---|
| 12 | Socket head screw M3x30, **class 12.9** | Saddle. You already have 9 to 11 of them: reuse them only if the head is marked **12.9** |
| 3 | Countersunk screw M3x8, ISO 10642 | Cable tube |
| 2 | Button head screw M3x25, ISO 7380. A socket head also fits | Drawer and its lid |
| 4 | Countersunk screw M5x16, ISO 10642, **steel class 8.8 or higher** | Stop plates |
| 2 of each | Screw M2x8, head of 4 mm at most, and nut | Boards |
| 2 | Screw for your telescope bar, standing out 3 to 8 mm under it | [Stop plates](build.md#stop-plates) |
| 1 | Hex spacer M3, 11 mm, male-female, 6 mm male thread, 5.5 mm across flats (C23) | Holds the USB adapter. Not needed if your adapter already has its spacer |
| 2, option | Brass insert M2x3, 3.2 mm | Locking USB-C cables |

### Wire, ties and tape

| Buy | What | Use |
|---|---|---|
| 0.4 m of each | Silicone wire **16 AWG**, red and black, insulation rated 200 °C | 12 V. Copper, not copper-clad aluminium |
| 0.6 m | Shielded USB 2.0 cable marked **28AWG/1P + 28AWG/2C**, 4.7 mm thick at most | USB. You use about 0.25 m |
| 0.1 m | Braided sleeve, PET, 6 mm | 12 V wires at the end of the tube. Compulsory with the [Homing kit](../homing/README.md), advised without it |
| 4 (2 spare) | Zip tie 3.6 × 300 mm | USB cable, round the RA motor |
| 8 (2 spare) | Zip tie 2.5 × 100 mm | Drawer and small ties |
| 1 of each | Adhesive tie base, 12 × 12 mm and 5 mm high at most, and one more 2.5 × 100 mm zip tie, **only if the cable of the Wi-Fi antenna is loose** | Rule 10 of the [rules for every kit](../rules.md#rules-for-every-kit) |
| a few cm | Polyimide tape | On the DEC motor, facing the USB adapter, and on the end of the braided sleeve. Without the Power kit, also on the XT30, the fuse holder and their lead, and on the sleeve of the brake wires |
| - | Yellow tape 3 mm wide, insulating tape, heat-shrink tubing, threadlocker, card 0.5 mm thick | - |

### Only with the Power kit

| Buy | What | Use | Link |
|---|---|---|---|
| 2 (1 spare) | MINI fuse **10 A** | F1, if you did not buy them with that kit | [C151094](https://www.lcsc.com/product-detail/C151094.html) |
| 4 (2 spare) | Zip tie 2.5 × 150 mm, **if the Power kit is already in the mount** | New ties B and C of the wire guard | - |

**No XT30U connector with the Power kit.** The female one is already on the fuse board: use the male one of the pair bought for that kit. If it is on your old saddle, unsolder it, or buy a male one alone. Do not keep a spare XT30 near the mount: it must never go on `INPUT`.

### Only without the Power kit

| Buy | What | Use | Link |
|---|---|---|---|
| 1 pair | Cable connector Amass **XT30U**, male + female | 12 V, inside the mount | - |
| 2 (1 spare) | MINI fuse **3 A** | F1, protects the saddle | [C151092](https://www.lcsc.com/product-detail/C151092.html) |
| 1 | In-line holder for it, **10 mm thick at most** (11 mm if the depth of [step 22](build.md#connect-the-12-v) is 12 mm) | Same use | - |
| 1 | 5 A fuse with its holder | F0, on the supply cable, if yours has none | - |
| 1 | 2-pin plug, 2.54 mm pitch | Lead to IN1. You can reuse the one of the old saddle, but you then need a new one to [go back to v2.0](use.md#go-back-to-v20) | - |
| measure in the mount | Silicone wire **18 AWG**, red and black | Lead to IN1 | - |
| 15 mm | Soft sleeve, 3 to 3.5 mm inside | Yellow brake wires, where they leave the brake. If they end in ferrules that do not pass through it: two new ferrules and a crimping tool | - |

**Next:** [Build the Saddle kit](build.md), starting with the check of the parts.
