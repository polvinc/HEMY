[Home](../../README.md) · [All upgrades](../README.md) · [Power kit](README.md) · **Buy** · [Build](build.md) · [Use](use.md) · *[En français](buy.fr.md)*

# Buy the Power kit

About 160 EUR for the whole kit: first guess, shipping and tax included. Only PW-01 is quoted (49.82 EUR before tax).

**In this order:** the connectors and your own measures first, then boards and small parts, then printing, and the metal last.

| | You get | Send |
|---|---|---|
| [1. Machining](#1-machining) | 1 aluminium part | [zip](downloads/HEMY-Power-kit_NOT-TESTED_1-machining.zip?raw=true) |
| [2. Printing](#2-printing) | 8 models, 10 pieces, and one cradle that you choose | [STEP](downloads/HEMY-Power-kit_NOT-TESTED_2-printing_STEP.zip?raw=true) for nylon, [STL](downloads/HEMY-Power-kit_NOT-TESTED_2-printing_STL.zip?raw=true) for ASA and PETG |
| [3. Boards](#3-boards) | 2 bare boards and their parts | [zip](downloads/HEMY-Power-kit_NOT-TESTED_3-boards.zip?raw=true) |
| [4. Small parts](#4-small-parts) | connectors, fuses, wire, screws, ties | three or four shops |

## 0. Measure your mount first

Telescope off, supply unplugged: see the [rules](../rules.md). If a measure is not good, do not order: [write to us](https://github.com/polvinc/HEMY/issues).

| Where | Measure | Good |
|---|---|---|
| Bottom plate off | from the edge of the lateral plates to the back of the DEC motor, screw heads included, **minus the thickness of the bottom plate** (2 mm) | 11.6 mm or more: cradle **PW-07**. From 10.9 to 11.6 mm: cradle **PW-08**. Less: do not order |
| | brass spacers of the brake, across flats | 5 mm |
| | `IN1` on the main board | note if it is a socket or has pins |
| RA axis, old flange off: [steps 18 and 19](build.md#fit-the-flange) | output ring | 16 free threads and 4 recessed screws |
| | round boss in its centre | 45.0 mm, 45.05 at most, measured in two directions. Larger: in the order text, replace 45.1 by your measure + 0.10 |
| | hollow shaft, inside | 19 mm |
| | hollow shaft, how far it stands out of the ring | 8.5 mm, never more than 8.7 |
| Connector XT60E1-M | its two ears | 3.8 to 4.2 mm thick, 29 mm from end to end at most |
| | its front collar | 15.8 mm wide, 8.4 mm high at most |
| Loose connectors | MR30 into XT30, XT30 into MR30, both ways round | must **not** go in |

The four recessed screws hold the reducer closed: never remove them. To use the mount while you wait, put the old flange back with [step 17 of the v2.0 guide](../../hemy-v2.0/assembly.md#step-17-fit-the-output-flange-and-the-vixen-plate).

## 1. Machining

Price read at JLCCNC on 28 December 2026: 49.82 EUR before tax. The part has changed a little since: expect about the same.

<!-- zip: 1-machining -->
| Ref | Qty | | Part | Material | Size, mm | Files |
|---|---|---|---|---|---|---|
| PW-01 | 1 | <img src="pictures/parts/PW-01.png" width="110" alt="PW-01"> | Base flange | 6061-T6, anodised | 78.8 x 86 x 22 | [STEP](step/PW-01%20Base%20flange.step?raw=true), [drawing](drawings/PW-01%20Base%20flange.pdf) |

- **Send the STEP file and the drawing together.** Only the drawing gives the threads and the tolerances.
- At JLCCNC: `Aluminum 6061`, *Threads* on *Yes* with the drawing, bead blasting, then natural or black anodising. The margins are calculated for 6061-T6.

<!-- text: 1-machining -->
```text
1 piece, never built before. Aluminium 6061-T6 only, as in note 2.
Please follow the two-page drawing, revision G, for the 21 threads (H2 to H6, H10), depths and tolerances: the STEP file shows threads as plain holes.
After anodising: centre bore 45.1 mm +0.05/0, depth 11.5 +/-0.05 mm.
Anodising, natural or black, 10 to 20 micrometres. Plug the threads. Mask the centre bore if needed.
Right file: 48 979 mm3, nothing engraved, no hole in the sides.
Please confirm the drawing.
```

## 2. Printing

8 models, 10 pieces, and **one cradle, PW-07 or PW-08,** from your measure. SLS: a laser melts nylon powder, at a printing service.

<!-- zip: 2-printing -->
| Ref | Qty | | Part | Material | Size, mm | How to print | Files |
|---|---|---|---|---|---|---|---|
| PW-02 | **2** | <img src="pictures/parts/PW-02.png" width="110" alt="PW-02"> | Cable tube | SLS PA12 | 44.4 x 44.4 x 66.5 | One spare. **Never with filament** | [STL](stl/PW-02%20Cable%20tube.stl?raw=true), [STEP](step/PW-02%20Cable%20tube.step?raw=true) |
| PW-03 | 1 | <img src="pictures/parts/PW-03.png" width="110" alt="PW-03"> | Connector cover | SLS PA12, or ASA | 25.8 x 33.9 x 16.5 | In ASA: no supports | [STL](stl/PW-03%20Connector%20cover.stl?raw=true), [STEP](step/PW-03%20Connector%20cover.step?raw=true) |
| PW-04 | 1 | <img src="pictures/parts/PW-04.png" width="110" alt="PW-04"> | Inlet fuse box | SLS PA12, or else ASA | 22.5 x 49.3 x 18.1 | In ASA: supports under the front face and the spout | [STL](stl/PW-04%20Inlet%20fuse%20box.stl?raw=true), [STEP](step/PW-04%20Inlet%20fuse%20box.step?raw=true) |
| PW-05 | 1 | <img src="pictures/parts/PW-05.png" width="110" alt="PW-05"> | Inlet fuse box roof | SLS PA12, same as the box | 22.4 x 36.9 x 12.7 | In ASA: supports under its tongue | [STL](stl/PW-05%20Inlet%20fuse%20box%20roof.stl?raw=true), [STEP](step/PW-05%20Inlet%20fuse%20box%20roof.step?raw=true) |
| PW-06 | **2** | <img src="pictures/parts/PW-06.png" width="110" alt="PW-06"> | Inlet fuse box cap | SLS PA12, same as the box | 22.3 x 18.1 x 12.2 | One spare. Blue if you can. In ASA: supports under the hinge and the lip | [STL](stl/PW-06%20Inlet%20fuse%20box%20cap.stl?raw=true), [STEP](step/PW-06%20Inlet%20fuse%20box%20cap.step?raw=true) |
| PW-09 | 1 | <img src="pictures/parts/PW-09.png" width="110" alt="PW-09"> | Wire guard | ASA solid | 8.0 x 31.0 x 15.7 | No supports | [STL](stl/PW-09%20Wire%20guard.stl?raw=true), [STEP](step/PW-09%20Wire%20guard.step?raw=true) |
| PW-10 | 1 | <img src="pictures/parts/PW-10.png" width="110" alt="PW-10"> | Upper spacer 10 mm | PETG or ASA | 38.7 x 6.9 x 28.0 | A tool. 3 walls, 40 % | [STL](stl/PW-10%20Upper%20spacer%2010%20mm.stl?raw=true), [STEP](step/PW-10%20Upper%20spacer%2010%20mm.step?raw=true) |
| PW-11 | 1 | <img src="pictures/parts/PW-11.png" width="110" alt="PW-11"> | Lower spacer 10 mm | PETG or ASA | 17.0 x 42.0 x 7.4 | A tool. 3 walls, 40 % | [STL](stl/PW-11%20Lower%20spacer%2010%20mm.stl?raw=true), [STEP](step/PW-11%20Lower%20spacer%2010%20mm.step?raw=true) |

**One of these two, not in the zips:**

<!-- links: 2-printing -->
| Ref | Qty | | Part | Material | Size, mm | How to print | Files |
|---|---|---|---|---|---|---|---|
| PW-07 | 1 | <img src="pictures/parts/PW-07.png" width="110" alt="PW-07"> | Fuse board cradle 12 mm | ASA solid | 45.2 x 11.9 x 80.1 | Brim of 5 mm. Supports everywhere | [STL](stl/PW-07%20Fuse%20board%20cradle%2012%20mm.stl?raw=true), [STEP](step/PW-07%20Fuse%20board%20cradle%2012%20mm.step?raw=true) |
| PW-08 | 1 | <img src="pictures/parts/PW-08.png" width="110" alt="PW-08"> | Fuse board cradle 11 mm | ASA solid | 45.2 x 11.8 x 80.1 | The same, but **no supports in the pockets behind the board** | [STL](stl/PW-08%20Fuse%20board%20cradle%2011%20mm.stl?raw=true), [STEP](step/PW-08%20Fuse%20board%20cradle%2011%20mm.step?raw=true) |

- **Never PETG near the fuses:** it softens at about 75 °C. In ASA, print solid. The STL files already lie the right way.
- At JLC3DP: PW-02 to PW-06 in SLS nylon (ask which one is PA12), the cradle in ASA with 100 % infill. PW-09 to PW-11 are too small for its ASA: print them yourself, from the STL files, as they lie. PW-09 in solid ASA, never PETG. PW-10 and PW-11 in PETG or ASA, 3 walls, 40 % infill. They are not in the text below.
- **When the tube PW-02 arrives,** measure its total length: 66.5 mm, ± 0.3. If not: try the other tube. Both wrong: ask the shop for new ones.

<!-- text: 2-printing -->
```text
The quantity is in the name of each file: 2 pieces of PW-02 and PW-06.
PW-02 to PW-06, STEP files: nylon PA12, by SLS. PW-02: no other process. PW-06 in blue if you can.
PW-07 or PW-08, STL file: ASA, 100 % solid, printed as the file lies. No PETG.
PW-08: no supports inside the pockets behind the board.
```

## 3. Boards

Any board maker. **Ask for 2 oz copper in words:** the usual 1 oz would heat too much. You solder the parts yourself. Print the boards at 1:1 first and lay the real parts on the paper.

<!-- zip: 3-boards -->
| Ref | Qty | | Board | Settings | Size, mm | Files |
|---|---|---|---|---|---|---|
| PW-fuse | 1 | <img src="boards/fuse/render-top.png" width="110" alt="Fuse board"> | Fuse board, bare board | 2 layers - 1.6 mm - 2 oz | 42 x 39 | [gerber](boards/fuse/fuse-gerbers.zip?raw=true), [parts](boards/fuse/parts.csv) |
| PW-inlet | 1 | <img src="boards/inlet-fuse/render-top.png" width="110" alt="Inlet fuse board"> | Inlet fuse board, bare board | 2 layers - 1.6 mm - 2 oz | 16 x 13.5 | [gerber](boards/inlet-fuse/inlet-gerbers.zip?raw=true), [parts](boards/inlet-fuse/parts.csv) |

<!-- text: 3-boards -->
```text
Two different bare boards, no assembly. 2 layers, 1.6 mm, surface finish HAL lead-free.
Copper: 2 oz (70 micrometres) on BOTH faces, for both boards. Please confirm it.
Inlet fuse board: only 0.30 mm of copper is left around the two wire holes, on the side of the board edge. Please accept it.
```

| Buy | Part to solder | Select this | Shop |
|---|---|---|---|
| 2 | Holders of F1 and F2 | **Keystone 3549-2** | [LCSC C3206081](https://www.lcsc.com/product-detail/C3206081.html), or [DigiKey 36-3549-2-ND](https://www.digikey.fr/en/products/result?keywords=36-3549-2-ND) (1.46 EUR, 29 Dec) |
| 1 | Holder of F3 | **Keystone 3568** (or 3568-15) | [LCSC C5249699](https://www.lcsc.com/product-detail/C5249699.html) |
| 10 | Surge clamp D1. 1 used | **SMBJ18A**, not SMBJ18CA | [LCSC C168805](https://www.lcsc.com/product-detail/C168805.html) |
| 1 | Ideal diode module: it stops a reversed supply | **Pololu 5388** | [Go Tronic 39792](https://www.gotronic.fr/art-protection-inv-polarite-50075.htm), 6.95 EUR (30 Dec) |

Also four pieces of bare solid copper wire, 1.6 to 1.8 mm thick, 5 mm long, for the Pololu module.

**Option:** the [IN1 plug board](in1-plug.md), a plug for the main board that cannot go in backwards.

<!-- links: 3-boards -->
| Ref | Qty | | Board | Settings | Size, mm | Files |
|---|---|---|---|---|---|---|
| PW-IN1 | 1 | <img src="boards/in1-plug/in1plug-front.png" width="110" alt="IN1 plug board"> | IN1 plug board, bare board | 2 layers - 1.6 mm - 1 oz | 14.6 x 15.2 | [gerber](boards/in1-plug/in1plug-gerbers.zip?raw=true), [parts](boards/in1-plug/in1plug-bom.csv) |

## 4. Small parts

### Connectors, wire, fuses

A shop for model aircraft has the connectors and the silicone wire, a car shop has the fuses. Copper wire only, never copper-clad aluminium.

| Buy | What | Use |
|---|---|---|
| 1 | Amass **XT60E1-M**, male, with two flat ears ([LCSC C3040679](https://www.lcsc.com/product-detail/C3040679.html)) | plug of the flange |
| 1 | Amass **XT60H-F**, female ([LCSC C30170202](https://www.lcsc.com/product-detail/C30170202.html)) | supply cable |
| **1 pair, no more** | Amass **XT30U**, male and female (male [LCSC C99101](https://www.lcsc.com/product-detail/C99101.html), female [LCSC C99102](https://www.lcsc.com/product-detail/C99102.html)) | saddle. A spare one could end up on `INPUT`. LCSC sells 5: put the spares away |
| 2 pairs | Amass **MR30-FB** and **MR30-M**, 3 contacts ([LCSC C99875](https://www.lcsc.com/product-detail/C99875.html), [LCSC C99873](https://www.lcsc.com/product-detail/C99873.html)) | `INPUT`. One pair is a spare |
| 1 | 2-pin plug, 2.54 mm: male pins if `IN1` is a socket (male pins: [LCSC C492401](https://www.lcsc.com/product-detail/C492401.html)) | `IN1`. Not with the IN1 plug board |
| 1.5 m each | Silicone wire **14 AWG**, red and black ([DigiKey FIT0583](https://www.digikey.fr/en/products/result?keywords=DFRobot%20silicone%20wire%2014AWG): 2 packs of 1 m red + 1 m black) | supply cable |
| 1 m each | Silicone wire **16 AWG**, red and black, 200 °C ([DigiKey FIT0584](https://www.digikey.fr/en/products/detail/dfrobot/FIT0584/9559253): 1 m red + 1 m black) | inside the mount |
| 0.3 m each | Silicone wire **18 AWG**, red and black, 200 °C | to `IN1`. Not with the IN1 plug board |
| 4 | MINI fuse **15 A** ([LCSC](https://www.lcsc.com/product-detail/C207027.html)) | supply cable and plug, 2 spares |
| 5 | MINI fuse **5 A** ([LCSC](https://www.lcsc.com/product-detail/C151093.html)) | mount, 4 spares |
| 5 | MINI fuse **3 A** ([LCSC](https://www.lcsc.com/product-detail/C151092.html)), or **10 A** ([LCSC](https://www.lcsc.com/product-detail/C151094.html)) **only with the Saddle kit** | saddle, 4 spares |
| 1 | In-line MINI fuse holder, 14 AWG | supply cable |
| 1 each | Capacitors 100 µF 35 V (8 mm wide, 12 mm long at most; [LCSC C109392](https://www.lcsc.com/product-detail/C109392.html), sold by 10) and 10 µF 50 V ceramic | on the `IN1` plug. Not with the IN1 plug board |
| 1 each | Plug for your battery. Cap for a 5.5 mm jack | supply cable. Jack of the main board |

Links opened from 25 to 30 December 2026. Check the stock in your cart.

### Screws

Button heads without a flange (ISO 7380-1). Most of the Bricovis references are those of the [v2.1 list](../../hemy-v2.1/buy.md).

| Buy | What | Use |
|---|---|---|
| 12 | Socket head M3x30, **class 12.9** ([Bricovis `TCHC03/030A12NOPF`](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-acier-12-9-noir-filetage-partiel-din-912-tchca12nopf/#TCHC03/030A12NOPF)) | flange. Yours are good if each head is marked 12.9 |
| 4 | Button head M5x12, **class 8.8 or more** ([Bricovis `TBHC05/012NO`](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-acier-10-9-noir-iso-7380-tbhcno/#TBHC05/012NO)) | Vixen plate. Yours are good if they are marked 8.8 or more |
| 6 and 2 | Countersunk M3x6 and M3x8 (Torx T10: [Bricovis `TFX03/006A2ISO`](https://www.bricovis.fr/produit-vis-a-tete-fraisee-torx-inox-a2-iso-14581-tfxisoa2/#TFX03/006A2ISO), [Bricovis `TFX03/008A2`](https://www.bricovis.fr/produit-vis-a-tete-fraisee-torx-inox-a2-iso-14581-tfxisoa2/#TFX03/008A2)) | cable tube, connector cover |
| 1 and 1 | Button head M3x20, socket head M2x12 ([Bricovis `TBHC03/020A2`](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/020A2), [Bricovis `TCHC02/012A2EF`](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-inox-a2-filetage-total-din-912-tchca2ef/#TCHC02/012A2EF)) | fuse box, hinge of its cap |
| 2 and 3 | Button head M3x4, thin **square** nut M3 (DIN 562) ([Bricovis `TBHC03/004A2`](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/004A2), [Bricovis `ECRCAR03/05/05A2`](https://www.bricovis.fr/produit-ecrou-carre-inox-a2-din-562-ecrcar562a2/#ECRCAR03/05/05A2)) | fuse board |
| 2 and 2 | Button head M3x8, thin nut M3 ([Bricovis `TBHC03/008A2`](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/008A2), [Bricovis `ECRHM03A2`](https://www.bricovis.fr/produit-ecrou-hm-inox-a2-din-439-ecrhma2/#ECRHM03A2)) | wire guard |
| 1 and 1 | Button head M3x6 ([Bricovis `TBHC03/006A2`](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/006A2)), insulated clip for a 5 mm cable | lead to `IN1` |
| 2 | Washer M3, 0.5 mm thick, 7 mm wide at most ([Bricovis `RON03.2/006/0.5A2`](https://www.bricovis.fr/produit-rondelle-inox-a2-din-433-ron433a2/#RON03.2/006/0.5A2)) | only with cradle PW-08 |

### Ties, sleeves, tape

| Buy | What |
|---|---|
| 8 and 4 | Zip ties 2.5 × 100 mm ([Bricovis `COLSER02.5/98NYLNO`](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER02.5/98NYLNO)) and 2.5 × 150 mm (2.5 × 160: [Bricovis `COLSER02.6/160NYLN`](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER02.6/160NYLN)), spares included |
| 1 | Zip tie 4 mm wide at most, for the supply cable (3.6 × 140: [Bricovis `COLSER03.6/140NYLN`](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER03.6/140NYLN)) |
| 1 | Adhesive tie base, 12 × 12 mm, only if the cable of the Wi-Fi antenna is loose |
| 2 | Zip ties 3.6 × 300 mm, only if the new saddle is already on the mount (3.6 × 290: [Bricovis `COLSER03.6/290NYLN`](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER03.6/290NYLN)) |
| 1, or 2 with cradle PW-08 | Insulating sheet 0.25 mm, polycarbonate or polyester, 45 × 40.5 mm ([PW-12](step/PW-12%20Insulating%20sheet.step?raw=true)). With cradle PW-08, cut the second one to 45 × 39.5 mm |
| 0.1 m, or 0.2 m with the v2.0 saddle | Braided sleeve, 6 mm ([Go Tronic GAIT06](https://www.gotronic.fr/art-gaine-tressee-gait06-15337.htm)) |
| 15 mm | Soft sleeve, 3 to 3.5 mm inside, for the brake wires |
| 2 dots | Adhesive foam 1 mm, only with cradle PW-07 |
| a little | Tape 3 mm wide, white and yellow. Polyimide tape. Thin double-sided tape. Heat-shrink tubing ([Go Tronic GT40N](https://www.gotronic.fr/art-pochette-de-gaine-thermo-noire-gt40n-5175.htm)). Medium threadlocker ([Bricovis `LOC243/5ML`](https://www.bricovis.fr/produit-frein-filet-moyen-loctite-243-5ml-loc2435ml/#LOC243/5ML)). String |

### Tools

Those of [every kit](../rules.md#tools-for-any-work-inside-the-mount), and: torque wrench for 4 N·m, small fuse puller (10 mm wide at most), small flat screwdriver (handle 20 mm thick at most), card 0.5 mm and 1 mm thick, thermometer for small parts. For the last test, a 12 V supply of 11 A and 90 W of 12 V lamps, or 6 A and 30 W with the v2.0 saddle.

**Next:** [build the kit](build.md).
