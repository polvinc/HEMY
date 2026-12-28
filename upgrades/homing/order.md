# Order the Homing kit

[All upgrades](../README.md) · [Homing kit](README.md) · **Order** · [Build](build.md) · [Use](use.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

**In this order:** look at your mount first (section 0). Then the printed parts, the boards and the shops.

| | You get | File to send |
|---|---|---|
| 1. Machining | nothing to machine | - |
| [2. Printing](#2-printing) | 6 models, 8 pieces | [STEP](downloads/HEMY-Homing-kit_NOT-TESTED_2-printing_STEP.zip?raw=true) for a service, [STL](downloads/HEMY-Homing-kit_NOT-TESTED_2-printing_STL.zip?raw=true) only for the gauges HM-06, if you print them yourself |
| [3. Boards](#3-boards) | 1 small panel: the two sensor boards | [zip](downloads/HEMY-Homing-kit_NOT-TESTED_3-boards.zip?raw=true) |
| [4. Shops](#4-shops) | screws, cables, ties, glue | - |

No quote yet. Rough budget: 60 to 90 EUR, mostly printing, board assembly and shipping. Some [tools](build.md#tools) are special: read their list too.

## 0. Measure first

1. Look at the inner end of each cable tube of the Power and Saddle kits: **one notch on RA, two on DEC**. A tube without a notch comes from an older file. Flange, saddle and tubes must come from the same version of the files.
2. Measure the hexagonal brass spacers of the brake unit and of the DEC motor across their flats. The clamps are drawn for **5 mm**. With another size, do not go on.

## 2. Printing

6 models, 8 pieces. Download the [STEP files](downloads/HEMY-Homing-kit_NOT-TESTED_2-printing_STEP.zip?raw=true): they are for a printing service. The [STL files](downloads/HEMY-Homing-kit_NOT-TESTED_2-printing_STL.zip?raw=true) are only for the gauges HM-06: **never print the flags HM-01 and HM-02 with filament.**

**One process for all of them: MJF (Multi Jet Fusion) in PA12, a nylon, black or grey,** from a printing service. There is no print direction to choose.

<!-- zip: 2-printing -->
| | Ref | Qty | Part | Material | Size, mm | How to print | Files |
|---|---|---|---|---|---|---|---|
| <img src="pictures/parts/HM-01.png" width="110" alt="RA flag"> | HM-01 | 1 | RA flag | MJF PA12, black or grey | 25.8 x 22.3 x 3.5 | **MJF only.** The one with the **smaller hole** | [STL](stl/HM-01%20RA%20flag.stl?raw=true), [STEP](step/HM-01%20RA%20flag.step?raw=true) |
| <img src="pictures/parts/HM-02.png" width="110" alt="DEC flag"> | HM-02 | 1 | DEC flag | MJF PA12, black or grey | 25.8 x 22.3 x 3.5 | **MJF only.** The one with the larger hole | [STL](stl/HM-02%20DEC%20flag.stl?raw=true), [STEP](step/HM-02%20DEC%20flag.step?raw=true) |
| <img src="pictures/parts/HM-03.png" width="110" alt="RA sensor bracket"> | HM-03 | 1 | RA sensor bracket | MJF PA12, or SLS PA12 | 31.4 x 25.9 x 7.4 | - | [STL](stl/HM-03%20RA%20sensor%20bracket.stl?raw=true), [STEP](step/HM-03%20RA%20sensor%20bracket.step?raw=true) |
| <img src="pictures/parts/HM-04.png" width="110" alt="DEC sensor bracket"> | HM-04 | 1 | DEC sensor bracket | MJF PA12, or SLS PA12 | 32.1 x 26.6 x 7.4 | - | [STL](stl/HM-04%20DEC%20sensor%20bracket.stl?raw=true), [STEP](step/HM-04%20DEC%20sensor%20bracket.step?raw=true) |
| <img src="pictures/parts/HM-05.png" width="110" alt="Clamp bar"> | HM-05 | **2** | Clamp bar | MJF PA12, or SLS PA12 | 5.3 x 13.8 x 7.4 | One per axis | [STL](stl/HM-05%20Clamp%20bar.stl?raw=true), [STEP](step/HM-05%20Clamp%20bar.step?raw=true) |
| <img src="pictures/parts/HM-06.png" width="110" alt="Gauge"> | HM-06 | **2** | Gauge | MJF PA12, or any plastic | 45.0 x 6.0 x 1.6 | A tool: 0.6 mm thick at one end and 1.6 mm at the other. You use both at the same time | [STL](stl/HM-06%20Gauge.stl?raw=true), [STEP](step/HM-06%20Gauge.step?raw=true) |

> [!CAUTION]
> **The flags must stop infrared light.** White plastic, and plastic that was only dyed black, can let it through. MJF powder contains carbon, so it should stop it. With any other plastic, stick aluminium tape on one face of the half disc, up to the edges.

<!-- text: 2-printing -->
```text
The quantity is in the name of each file: 2 for HM-05 and HM-06.
All in PA12 by MJF (Multi Jet Fusion), black or grey.
HM-01 and HM-02 must stop infrared light: no other process, no white plastic, no plastic that is only dyed black.
HM-03 to HM-06: ask me before you use another process.
```

**At JLC3DP** ([its rules](../../hemy-v2.0/order/2-printing.md#at-jlc3dp), read in December 2026): the MJF nylon is `PA12-HP`, grey, or black after dyeing: take the grey. **It refuses the gauge HM-06:** in nylon, a part must be at least 2 mm thick, and the gauge has 1.6 mm. Do not upload it: 5 files, 6 pieces. Take HM-06 out of the text above. Print the two gauges on your own printer, in any plastic.

The [complete kit](step/Homing%20kit%20complete.step?raw=true) is also there, with every part in place, and so is the [script](cad/homing_kit.py) that draws the parts.

## 3. Boards

1 panel for one mount, but the smallest order is 5 panels, 2 of them with parts. [Download the zip](downloads/HEMY-Homing-kit_NOT-TESTED_3-boards.zip?raw=true)

Two identical boards, joined in **one small panel that you break in two**. JLCPCB makes them and solders all the parts.

<!-- zip: 3-boards -->
| | Ref | Qty | Board | Settings | Size, mm | Text for the shop | Files |
|---|---|---|---|---|---|---|---|
| <img src="boards/homesensor/homesensor-top.png" width="110" alt="Panel of two sensor boards"> | HM-sensor | 1 | Panel of two sensor boards | 2 layers - 1.6 mm - 1 oz - green or black only | 24.0 x 19.2 | The quantity 1 is for one mount. **Order 5 panels, 2 of them assembled,** all the parts on the top side | [gerber](boards/homesensor/homesensor-gerbers.zip?raw=true), [parts](boards/homesensor/homesensor-bom.csv), [positions](boards/homesensor/homesensor-pos.csv) |

<!-- text: 3-boards -->
```text
One design, already in a panel of two boards: 24.0 x 19.2 mm, 2 layers, 1.6 mm.
Copper 1 oz (35 micrometres). Surface finish: any. Colour: green or black only.
Please make 5 panels, 2 of them assembled (the smallest order: one mount needs 1). The quantity is the number of panels.
Economic assembly, top side. Panel by customer. Tooling holes: added by customer.
Please confirm the direction of U1, U2 and D1 with me before the assembly.
```

1. Order at least 5 panels, 1.6 mm, **green or black**: another colour may let more infrared light through. Ask for the assembly of the **top side** of 2 panels or more. At JLCPCB, choose **Economic** assembly, *Panel by customer*, *Tooling holes: added by customer*. The quantity is the number of panels. *Standard* assembly asks for panels of at least 70 × 70 mm. If the maker asks: this is one design, already in a panel.
2. Check that all the parts are in stock. If one is missing, do not take another reference without checking its size and its pins.
3. **Compare the preview with this table before you pay.** Look at the lower board of the panel. The other one is the same, turned by half a turn.

| Part | In the preview, lower board |
|---|---|
| U1, the sensor | slot parallel to the long side of the board, pin 1 (contact A, with the white dot next to it) at the **lower left** |
| U2, 5 pins | pin 1 at the **upper left**, next to the white triangle |
| D1, the LED | cathode on the **right**, at the closed end of the white frame |
| J1, the connector | opening towards the **upper edge**, solder tails at the lower edge |

4. **U1 also fits turned by half a turn, and then nothing works.** In the order notes, ask the maker to confirm the direction of U1, U2 and D1 with you.
5. Break the two boards apart: hold each one with flat pliers next to the line of small holes, never by the parts. Then file the break lines flat.

[Parts, connector and calculations of these boards](boards/README.md).

**Option, prototype:** with the [link board](../saddle/link-board.md) of the Saddle kit, the sensors have plugs and both USB sockets stay usable. It needs other cables: see [its parts](../saddle/link-board.md#parts).

## 4. Shops

### Other parts

No shop link is known yet: search for the exact name. "Buy" counts the spares.

| Buy | What | Use |
|---|---|---|
| 4 | Socket head screw M2x10 | Clamps |
| 4 | Nut M2 | Clamps |
| 4 | Socket head screw M2x5 | Boards. They cut their own thread in the plastic |
| 2 | Cable with a **JST SH 4-pin plug**, 1.0 mm pitch, 300 mm or more ("Qwiic" or "STEMMA QT") | Sensors to the main board. Not with the link board |
| 4 (2 spare) | Zip tie 2.5 × 150 mm | In place of those that you cut to open the mount |
| 6 (2 spare) | Zip tie 2.5 × 100 mm | Same use |
| 4 (2 spare) | Zip tie 3.6 × 300 mm | Same use |
| about 10 cm | Polyimide tape ("Kapton"), 10 mm wide | RA cable, under the DEC motor; DEC cable, on the arm of its bracket |
| a few drops | Glue: thick cyanoacrylate, or epoxy | Nuts, then flags |
| - | Heat-shrink tubing 1 mm | Cables |
| - | Aluminium tape, **only if a flag lets infrared light through** | One face of the half disc |

**Next:** [Build the Homing kit](build.md).
