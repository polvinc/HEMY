# Order the Power kit

[All upgrades](../README.md) · [Power kit](README.md) · **Order** · [Build](build.md) · [Use](use.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

**In this order:** buy the [connectors](#connectors) and measure your mount ([section 0](#0-measure-first)), then boards and shops, then the printed parts, and the metal last.

| | You get | File to send |
|---|---|---|
| [1. Machining](#1-machining) | 1 aluminium part | [zip](downloads/HEMY-Power-kit_NOT-TESTED_1-machining.zip?raw=true) |
| [2. Printing](#2-printing) | 8 models, 10 pieces, and one cradle that you choose | [STEP](downloads/HEMY-Power-kit_NOT-TESTED_2-printing_STEP.zip?raw=true) for nylon, [STL](downloads/HEMY-Power-kit_NOT-TESTED_2-printing_STL.zip?raw=true) for ASA and PETG |
| [3. Boards](#3-boards) | 2 bare boards, and their parts | [zip](downloads/HEMY-Power-kit_NOT-TESTED_3-boards.zip?raw=true) |
| [4. Shops](#4-shops) | connectors, fuses, wire, screws, ties | - |

Only the flange has a quote: 49.82 EUR at JLCCNC on 28 December 2026, for one piece alone, bead blasted, with natural matte anodising. It was for revision D: revision F, the one to order, has a slightly larger lug and one more groove, so expect about the same. First guess for the whole kit: 160 EUR, shipping and tax included.

## 0. Measure first

Follow the [rules for every kit](../rules.md#rules-for-every-kit): telescope off, supply unplugged. Do not order the metal and print nothing before you have these measures.

### Behind the DEC motor: choose the cradle

1. Remove the bottom plate.
2. Lay a steel ruler across the opening, on the edges of the two lateral plates. With the depth rod of a caliper, measure from the top of the ruler to the highest point of the back of the DEC motor, screw heads included. Measure in three places and keep the smallest value.
3. **Subtract from this value the thickness of the ruler, then the thickness of the bottom plate** (2.0 mm in the 3D model: measure yours), because this plate rests lower than the edges. Example: 14.9 mm read, less 0.9 mm of ruler, less 2.0 mm of plate, gives 12.0 mm. The result is the depth, that is, the room between the motor and the inside of the plate.
4. Choose the cradle:

   | Depth found in step 3 | What to print |
   |---|---|
   | **11.6 mm or more** | **PW-07**, the cradle engraved **12**. 12 mm is the depth of the 3D model |
   | **from 10.9 to 11.6 mm** | **PW-08**, the cradle engraved **11**. It needs a second insulating sheet, shorter solder tails and no foam: each step of the guide says it |
   | **less than 10.9 mm** | Neither. **Do not fit the fuse board there**, and [write to us](https://github.com/polvinc/HEMY/issues) |

5. Check that no motor wire passes in that space. If the two yellow wires of the brake or the 12 V lead of the new saddle pass there, you will move them when you fit the cradle.
6. Measure the brass spacers of the brake: **5 mm** across flats. If they are different, do not print the cradle: write to us.
7. Look at what is plugged into IN1, and take a photo. Note whether IN1 is a socket, as in the photos of the v2.0 guide, or has pins: the plug to buy depends on it.

### RA reducer: old flange off

1. If a cable comes out of the RA axis, unplug it from IN1 first, as in step 4 of [Fit it on the mount](build.md#fit-it-on-the-mount).
2. Remove the Vixen plate, then the 12 M3x30 screws and the old flange.
3. Look at the output ring. Count **16 free threads and 4 recessed screws**, 90° apart. Never touch these four. If you count anything else, do not order: write to us.
4. Measure the round boss in the centre of the ring: **45.0 mm** expected. The bore of the new flange is 45.1 mm +0.05/0. If your boss is larger, do not order: write to us.
5. Measure the hollow shaft: **19 mm** inside. If it is smaller, do not order: it turns round the tube with only 1.5 mm of air.
6. Measure how far the hollow shaft stands out of the ring: **8.5 mm** expected. Above 8.7 mm, do not order: the shaft turns only 1 mm above the plate of the cable tube.
7. Look at the head of each M3x30 screw. You can use it again only if it is marked **12.9**.
8. **To use the mount while you wait for the parts,** put the old flange and the Vixen plate back as in [step 17 of the assembly guide](../../hemy-v2.0/assembly.md#step-17-fit-the-output-flange-and-the-vixen-plate): 12 screws marked 12.9, threadlocker, **1.8 N·m**, then the plate at 4 N·m. These screws carry the whole mount. If you unplugged a cable from IN1, plug it in again, its + as you marked it.

### Connectors: buy them first, and measure them

The list is in [section 4](#connectors).

1. **XT60E1-M.** The kit no longer uses the two nuts in its ears: the flange and its cover hold it. So the XT60E-M, without the 1, should fit too, but nobody has checked it.
2. Measure it: ears **3.8 to 4.2 mm thick**, 29 mm at most from the end of one ear to the end of the other, front collar 15.8 mm wide and 8.4 mm high at most.
3. Try the connectors while they are loose. The female MR30 must not go into the male XT30, and the female XT30 must not go into the male MR30. Try each pair both ways round. If one goes in, do not use these connectors.

## 1. Machining

1 model, 1 piece. [Download the zip](downloads/HEMY-Power-kit_NOT-TESTED_1-machining.zip?raw=true)

<!-- zip: 1-machining -->
| | Ref | Qty | Part | Material | Size, mm | Text for the shop | Files |
|---|---|---|---|---|---|---|---|
| <img src="pictures/parts/PW-01.png" width="110" alt="PW-01"> | PW-01 | 1 | Base flange | 6061-T6, anodised | 78.8 x 86 x 22 | **21 threads: see the drawing.** Threads plugged. Centre bore masked if needed | [STEP](step/PW-01%20Base%20flange.step?raw=true), [drawing](drawings/PW-01%20Base%20flange.pdf) |

> [!IMPORTANT]
> **For the flange, send the STEP file and the two-page drawing together.** The STEP file does not say which holes are threaded. The drawing gives the threads, the depths and the tolerances. The workshop must find a volume of **48 979 mm³** and, at the bottom of the round recess, 6 threads M3 and the 8 threads M5 that go through: this shows that it has the right file, revision F. The printed parts of this page do not fit a flange of revision A, B or C.

The drawing also allows 7075-T6. Order 6061-T6: the margins are calculated for it.

**At JLCCNC,** set this on the web page, because its choices count more than the drawing and the text: `Aluminum 6061`, *Threads* on *Yes* with the PDF drawing, finish bead blasting and anodising, natural or black. Then paste this text into the box `CNC Remark`:

<!-- text: 1-machining -->
```text
1 piece, never built before. Aluminium 6061-T6 only, not 7075.
Please follow the two-page drawing, revision F, for the 21 threads (H2 to H6, H10), depths and tolerances: the STEP file shows threads as plain holes.
After anodising: centre bore 45.1 mm +0.05/0, depth 11.5 +/-0.05 mm.
Anodising, natural or black, 10 to 20 micrometres. Plug the threads. Mask the centre bore if needed.
Right file: 48 979 mm3, nothing engraved, no hole in the sides.
Please confirm the drawing.
```

## 2. Printing

8 models, 10 pieces: two are spares, two are tools. Download both zips, and take from each one the files of your material:

- **Nylon, from an SLS service:** the [STEP files](downloads/HEMY-Power-kit_NOT-TESTED_2-printing_STEP.zip?raw=true).
- **ASA or PETG, on your printer or from a service:** the [STL files](downloads/HEMY-Power-kit_NOT-TESTED_2-printing_STL.zip?raw=true). They lie the right way for the print, and the STEP files do not. PW-02 is there too, but **never print it with filament.**

**Add one cradle, PW-07 or PW-08.** It is not in the zips, because your measure decides: take its file in [its table](#one-of-these-two-cradles).

- SLS needs no supports and no print direction. The usual tolerance of SLS is about ±0.3 mm: this is why you order two tubes.
- **In ASA, print the parts solid, in the direction of these tables:** the margins are calculated for it. The STL files already lie on the bed in this direction.
- **No PETG for the parts near the inlet fuse or the fuse board.** It softens at about 75 °C, and at full current the fuse board may run about 45 °C hotter than the air around it (rough estimate).

**From an SLS printing service**

<!-- zip: 2-printing -->
| | Ref | Qty | Part | Material | Size, mm | How to print | Files |
|---|---|---|---|---|---|---|---|
| <img src="pictures/parts/PW-02.png" width="110" alt="PW-02"> | PW-02 | **2** | Cable tube | SLS PA12 | 44.4 x 44.4 x 66.5 | One to fit, one spare. Or turned in POM. **Never printed with filament** | [STL](stl/PW-02%20Cable%20tube.stl?raw=true), [STEP](step/PW-02%20Cable%20tube.step?raw=true) |
| <img src="pictures/parts/PW-03.png" width="110" alt="PW-03"> | PW-03 | 1 | Connector cover | SLS PA12, or ASA | 25.8 x 33.9 x 16.5 | In ASA: upside down, its flat top on the bed. No supports | [STL](stl/PW-03%20Connector%20cover.stl?raw=true), [STEP](step/PW-03%20Connector%20cover.step?raw=true) |
| <img src="pictures/parts/PW-04.png" width="110" alt="PW-04"> | PW-04 | 1 | Inlet fuse box | SLS PA12, or else ASA | 22.5 x 49.3 x 18.1 | In ASA: the right way up, its underside on the bed. Supports under the front face, and under the spout (the small channel for the wires) | [STL](stl/PW-04%20Inlet%20fuse%20box.stl?raw=true), [STEP](step/PW-04%20Inlet%20fuse%20box.step?raw=true) |
| <img src="pictures/parts/PW-05.png" width="110" alt="PW-05"> | PW-05 | 1 | Inlet fuse box roof | SLS PA12, same as the box | 22.4 x 36.9 x 12.7 | In ASA: upside down. Supports under its tongue | [STL](stl/PW-05%20Inlet%20fuse%20box%20roof.stl?raw=true), [STEP](step/PW-05%20Inlet%20fuse%20box%20roof.step?raw=true) |
| <img src="pictures/parts/PW-06.png" width="110" alt="PW-06"> | PW-06 | **2** | Inlet fuse box cap | SLS PA12, same as the box | 22.3 x 18.1 x 12.2 | One to fit, one spare. In blue if you can: it is the colour of a 15 A fuse. In ASA: its three edges on the bed, the large engraved face on top. Supports under the hub of the hinge, and under the lip | [STL](stl/PW-06%20Inlet%20fuse%20box%20cap.stl?raw=true), [STEP](step/PW-06%20Inlet%20fuse%20box%20cap.step?raw=true) |

**In ASA, solid**

<!-- zip: 2-printing -->
| | Ref | Qty | Part | Material | Size, mm | How to print | Files |
|---|---|---|---|---|---|---|---|
| <img src="pictures/parts/PW-09.png" width="110" alt="PW-09"> | PW-09 | 1 | Wire guard | ASA solid | 8.0 x 31.0 x 15.7 | Standing on its long edge. No supports | [STL](stl/PW-09%20Wire%20guard.stl?raw=true), [STEP](step/PW-09%20Wire%20guard.step?raw=true) |

#### One of these two cradles

In ASA, solid. Print the one of [your measure](#behind-the-dec-motor-choose-the-cradle), never both.

<!-- links: 2-printing -->
| | Ref | Qty | Part | Material | Size, mm | How to print | Files |
|---|---|---|---|---|---|---|---|
| <img src="pictures/parts/PW-07.png" width="110" alt="PW-07"> | PW-07 | 1 | Fuse board cradle 12 mm | ASA solid | 45.2 x 11.9 x 80.1 | **Depth of 11.6 mm or more.** Standing on its top edge, forks up, with a brim of 5 mm. Supports everywhere, also under the two small lips that hold the board | [STL](stl/PW-07%20Fuse%20board%20cradle%2012%20mm.stl?raw=true), [STEP](step/PW-07%20Fuse%20board%20cradle%2012%20mm.step?raw=true) |
| <img src="pictures/parts/PW-08.png" width="110" alt="PW-08"> | PW-08 | 1 | Fuse board cradle 11 mm | ASA solid | 45.2 x 11.8 x 80.1 | **Depth of 10.9 to 11.6 mm.** Standing on its top edge, forks up, with a brim of 5 mm. Supports everywhere, also under the two small lips, but **none inside the pockets behind the board:** block them in the slicer | [STL](stl/PW-08%20Fuse%20board%20cradle%2011%20mm.stl?raw=true), [STEP](step/PW-08%20Fuse%20board%20cradle%2011%20mm.step?raw=true) |

**Two tools: they do not stay in the mount**

<!-- zip: 2-printing -->
| | Ref | Qty | Part | Material | Size, mm | How to print | Files |
|---|---|---|---|---|---|---|---|
| <img src="pictures/parts/PW-10.png" width="110" alt="PW-10"> | PW-10 | 1 | Upper spacer 10 mm | PETG or ASA | 38.7 x 6.9 x 28.0 | On its side, 3 walls, 40 %. No supports | [STL](stl/PW-10%20Upper%20spacer%2010%20mm.stl?raw=true), [STEP](step/PW-10%20Upper%20spacer%2010%20mm.step?raw=true) |
| <img src="pictures/parts/PW-11.png" width="110" alt="PW-11"> | PW-11 | 1 | Lower spacer 10 mm | PETG or ASA | 17.0 x 42.0 x 7.4 | Flat, 3 walls, 40 %. No supports | [STL](stl/PW-11%20Lower%20spacer%2010%20mm.stl?raw=true), [STEP](step/PW-11%20Lower%20spacer%2010%20mm.step?raw=true) |

**At JLC3DP** ([its rules](../../hemy-v2.0/order/2-printing.md#at-jlc3dp), read in December 2026):

| Parts | What to choose |
|---|---|
| PW-02 to PW-06 | SLS nylon. Its pages do not say which of its SLS nylons is PA12: ask before you order, because the margins are calculated for PA12 |
| PW-07 or PW-08 | ASA, with the STL file. Ask for 100 % infill, printed as the file lies |
| PW-09, PW-10, PW-11 | **refused in ASA: too small.** Print them on your own printer, and take their lines out of the text below |

The [complete kit](step/Power%20kit%20-%20base%20flange%20complete.step?raw=true) is also there, with every part in place, except the two spacers. It shows the wires and the ties too.

<!-- text: 2-printing -->
```text
The quantity is in the name of each file: 2 pieces of PW-02 and PW-06.
PW-02 to PW-06, STEP files: nylon PA12, by SLS. PW-02: no other process. PW-06 in blue if you can.
PW-07 or PW-08, STL file: ASA, 100 % solid, printed as the file lies. No PETG.
PW-08: no supports inside the pockets behind the board.
PW-09, STL file: ASA, 100 % solid, printed as the file lies. No PETG.
PW-10 and PW-11, STL files: PETG or ASA, 3 walls, 40 % infill, as the file lies.
```

## 3. Boards

2 boards, one of each, from any board maker. [Download the zip](downloads/HEMY-Power-kit_NOT-TESTED_3-boards.zip?raw=true)

**Order bare boards:** you solder the parts yourself. First buy one fuse holder of each kind and one Pololu module, print the boards at 1:1, and lay the real parts on the print.

<!-- zip: 3-boards -->
| | Ref | Qty | Board | Settings | Size, mm | Text for the shop | Files |
|---|---|---|---|---|---|---|---|
| <img src="boards/fuse/render-top.png" width="110" alt="Fuse board"> | PW-fuse | 1 | Fuse board | 2 layers - 1.6 mm - 2 oz | 42 x 39 | **2 oz (70 µm) copper, both faces** | [gerber](boards/fuse/fuse-gerbers.zip?raw=true), [parts](boards/fuse/parts.csv) |
| <img src="boards/inlet-fuse/render-top.png" width="110" alt="Inlet fuse board"> | PW-inlet | 1 | Inlet fuse board | 2 layers - 1.6 mm - 2 oz | 16 x 13.5 | **2 oz (70 µm) copper, both faces.** Please accept the 0.30 mm of copper left around the two wire holes | [gerber](boards/inlet-fuse/inlet-gerbers.zip?raw=true), [parts](boards/inlet-fuse/parts.csv) |

**Ask for 2 oz copper in words.** With 1 oz, the input track of the fuse board would heat too much at 10.5 A: [the figures](boards/README.md#order).

<!-- text: 3-boards -->
```text
Two different bare boards, no assembly. 2 layers, 1.6 mm, surface finish HAL lead-free.
Copper: 2 oz (70 micrometres) on BOTH faces, for both boards. Please confirm it.
Inlet fuse board: only 0.30 mm of copper is left around the two wire holes, on the side of the board edge. Please accept it.
```

### Parts to solder on them

| Buy | What | Select this | Link |
|---|---|---|---|
| 2 | Fuse holders of F1 and F2 | **Keystone 3549-2**, horizontal, 20 A | [C3206081](https://www.lcsc.com/product-detail/C3206081.html) |
| 1 | Fuse holder of F3 | **Keystone 3568-15**, blue (or 3568, black) | [C3205432](https://www.lcsc.com/product-detail/C3205432.html) |
| 1 | Ideal diode module | **Pololu 5388**, 4 to 60 V, 20 A | [Pololu 5388](https://www.pololu.com/product/5388) |
| 1 | Surge clamp D1 | **SMBJ18A**. Not SMBJ18CA | [C168805](https://www.lcsc.com/product-detail/C168805.html) |
| 4 | Links for the Pololu module | bare solid copper wire, 1.6 to 1.8 mm in diameter, 5 mm long: offcuts of 14 AWG or 2.5 mm² house wire | any shop |

The links go to the shops LCSC and Pololu. They were opened on 25 December 2026. The stock was not checked. Pin tables and soldering: [boards of the Power kit](boards/README.md).

### Option: IN1 plug board

**Option, prototype:** the [IN1 plug board](in1-plug.md) gives the lead to the main board a plug that cannot go in the wrong way. It carries the two capacitors. It changes steps 32, 34 and 46 of the bench, and steps 42 and 43 on the mount. **[Measure your mount](in1-plug.md#measure-first) before you order it.** Its [page](in1-plug.md#parts) lists its parts.

<!-- links: 3-boards -->
| | Ref | Qty | Board | Settings | Size, mm | Text for the shop | Files |
|---|---|---|---|---|---|---|---|
| <img src="boards/in1-plug/in1plug-front.png" width="110" alt="IN1 plug board"> | PW-IN1 | 1 | IN1 plug board | 2 layers - 1.6 mm - 1 oz | 14.6 x 15.2 | Bare board, no assembly. Smallest hole 0.3 mm | [gerber](boards/in1-plug/in1plug-gerbers.zip?raw=true), [parts](boards/in1-plug/in1plug-bom.csv) |

## 4. Shops

No shop link is known yet, except for the fuses: search for the exact name. "Buy" counts the spares.

<!-- same: supply-kits -->
**With the Power or the Saddle kit: 11 to 15 V only.** The sockets of the saddle give the voltage of your supply: 19 V would go into your camera.

### Connectors

| Buy | What | Select this | Use |
|---|---|---|---|
| 1 | Amass **XT60E1-M**, panel connector | **male pins, with two flat ears**. [Measure it](#connectors-buy-them-first-and-measure-them) | Inlet |
| 1 | Amass **XT60H-F**, cable connector | **female contacts** | Supply cable |
| **1 pair, no more** | Amass **XT30U**, male + female | 2 contacts | `SADDLE` leads inside the mount. A spare XT30 could end up on `INPUT` |
| 2 pairs (1 spare) | Amass **MR30-FB** (female) + **MR30-M** (male) | 3 contacts | `INPUT` leads inside the mount |
| 1 | Plug for IN1. Not with the IN1 plug board | a 1 × 2 male pin header, 2.54 mm pitch, if IN1 is a socket. If IN1 has pins: a 2-way female plug, 3 A or more | Lead to the main board. The plug of the v2.0 saddle is still in use when you prepare the board |
| 1 set | Plug or terminals | that fit your battery | Other end of the supply cable |
| 1 | Cap for a 5.5 mm jack | - | DC jack of the main board, which must no longer be used |

### Fuses

F0 is on the supply cable, F3 behind the inlet. F1 (saddle) and F2 (mount) are on the fuse board. All are MINI blade fuses that you can buy at any car shop. LCSC, the shop of the links, may sell full bags only.

| Buy | What | Use | Link |
|---|---|---|---|
| 4 (2 spare) | MINI fuse **15 A**, blue, from a known brand | F0 and F3 | [C178941](https://www.lcsc.com/product-detail/C178941.html) |
| 2 (1 spare) | MINI fuse **5 A** | F2 | [C151093](https://www.lcsc.com/product-detail/C151093.html) |
| 2 (1 spare) | MINI fuse **3 A** | F1 with a v2.0 saddle | [C151092](https://www.lcsc.com/product-detail/C151092.html) |
| 2 (1 spare) | MINI fuse **10 A** | F1, **only with the new saddle**. Do not buy them otherwise | [C151094](https://www.lcsc.com/product-detail/C151094.html) |
| 1 | In-line MINI fuse holder, 14 AWG | F0, on the supply cable | - |

### Wire and capacitors

Use copper wire, not copper-clad aluminium.

| Buy | What | Use |
|---|---|---|
| 1.5 m of each | Silicone wire **14 AWG**, red and black | Supply cable |
| 1 m of each | Silicone wire **16 AWG**, red and black, insulation rated 200 °C | Inside the mount |
| 0.3 m of each | Silicone wire **18 AWG**, red and black, insulation rated 200 °C. Not with the IN1 plug board | To the main board |
| 1 of each | **100 µF 35 V** electrolytic capacitor, 8 mm in diameter and 12 mm long at most, and **10 µF 50 V** ceramic capacitor. Not with the IN1 plug board | Soldered on the lead to the main board, next to the IN1 plug |

### Screws and nuts

Button heads: ISO 7380-1, **without flange**. M3 countersunk heads: ISO 10642.

| Buy | What | Use |
|---|---|---|
| 12 | Socket head screw M3x30, **class 12.9** | Flange. Use yours again only if each head is marked 12.9 |
| 4 | Button head screw M5x12, **steel class 8.8 or higher** | Vixen plate, which you keep. They replace the M5x10 screws of older mounts |
| 6 | Countersunk screw M3x6 | Cable tube |
| 2 | Countersunk screw M3x8 | Cover of the inlet. **Never longer**: it would touch the bottom of its hole before it clamps the cover |
| 1 | Button head screw M3x20 | Inlet fuse box and its roof, from above. A socket head also fits. **Never longer**: it would come out under the flange |
| 1 | Socket head screw M2x12 | Hinge of the blue cap |
| 2 | Button head screw M3x4 | Fuse board on its cradle |
| 3 (1 spare) | Thin **square** nut M3, DIN 562, 5.5 × 5.5 × 1.8 mm | Fuse board on its cradle. No hexagon nut here: when hot, it would crush the plastic |
| 2 | Washer M3, 0.5 mm thick, **7 mm in diameter at most** (ISO 7089) | **Only with the cradle of 11 mm:** under the heads of these two M3x4 screws. Never a large washer: it would touch the 12 V tracks |
| 2 of each | Button head screw M3x8 and thin nut M3 | Wire guard on the cradle |
| 1 of each | Insulated clip for a 5 mm cable, M3 hole, and button head screw M3x6 | Lead to IN1, under the head of the Teensy screw. The M3x6 replaces the M3x5 of the Teensy |

### Ties, sleeves and tape

| Buy | What | Use |
|---|---|---|
| 8 (3 spare) | Zip tie 2.5 × 100 mm | Ties A and D, the brake wires, and the motor cables (2) |
| 4 (2 spare) | Zip tie 2.5 × 150 mm | Ties B and C. A tie of 4 mm does not go through the slots of the guard |
| 4 (2 spare) | Zip tie 3.6 × 300 mm, **only if the new saddle is already fitted** | USB cable, round the RA motor |
| 1 | Zip tie, 4 mm wide at most | Supply cable, on the arm of the flange. A wider one does not go into the groove under the arm |
| 1 | Adhesive tie base, 12 × 12 mm and 5 mm high at most, and one more 2.5 × 100 mm zip tie, **only if the cable of the Wi-Fi antenna is loose** | Wi-Fi cable: rule 10 of the [rules for every kit](../rules.md#rules-for-every-kit) |
| 1 | The same tie base, **only without the spacer of the USB adapter** | Motor cables: step 40 of the fitting on the mount |
| 1, or **2 with the cradle of 11 mm** | Insulating sheet, polycarbonate or polyester, 0.25 mm, 45 × 40.5 mm ([PW-12](step/PW-12%20Insulating%20sheet.step?raw=true)) | Inside the bottom plate. With the cradle of 11 mm, the second one is cut to 45 × 39.5 mm |
| 0.1 m, or **0.2 m** if you keep the v2.0 saddle | Braided sleeve, expandable, PET, 6 mm | Round the two flange wires, at the end of the tube. With the v2.0 saddle, also round its 12 V wires: the DEC shaft is about 60 mm long, pulley included |
| 15 mm | Soft sleeve, 3 to 3.5 mm inside | Yellow brake wires, where they leave the brake |
| 2 dots of 10 mm | Adhesive foam, 1 mm, **only with the cradle of 12 mm** | Between the cradle and the DEC motor |
| a few cm of each | Tape 3 mm wide, white and yellow | Marks on the wires: white for the flange pair, yellow for the saddle pair |
| a few cm | Polyimide tape | `INPUT` joint, end of the braided sleeve, sleeve of the brake wires |
| a few cm | Double-sided tape, 0.1 mm thick at most | Insulating sheet |
| 0.3 m | Bright cord | It ties the two spacers together |
| - | Heat-shrink tubing, medium threadlocker | Solder joints; screws of the flange and of the Vixen plate |

### Tools

Those of [all the kits](../rules.md#tools-for-any-work-inside-the-mount), and:

- a caliper with a depth rod, a steel ruler, and a strip of card **0.5 mm** thick and about 10 mm wide;
- a strip of plastic or card **1 mm** thick, a strip of paper and adhesive tape;
- drills of 1.8, 2.0 and 2.2 mm, used by hand as gauges;
- a torque driver or wrench that covers 4 N·m, for the Vixen plate;
- a 5.5 mm spanner, long-nose pliers and small cutters;
- a small flat screwdriver, its handle 20 mm thick at most, for terminal P3 of the brake;
- a wire stripper, a small round file and a fine flat file;
- two wire ferrules and a crimping tool, **only if the brake wires end in ferrules** that do not pass through the soft sleeve;
- a small puller for MINI fuses or flat pliers, 10 mm wide at most;
- 0.5 m of string, a small lamp, a small mirror and a thin wooden stick;
- a thermometer that can measure a small part (infrared or with a probe);
- for the one-hour test, a 12 V supply that gives at least 11 A (6 A with the v2.0 saddle), and a 12 V load, adjustable electronic load or lamps: about 30 W with a 5.5 × 2.1 mm plug for the v2.0 saddle, about 90 W with a male XT60 plug for the new saddle.

**Next:** [Build the Power kit](build.md), starting with the check of the parts that you receive.
