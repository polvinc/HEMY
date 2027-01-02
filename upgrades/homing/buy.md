[Home](../../README.md) · [All upgrades](../README.md) · [Homing kit](README.md) · **Buy** · [Build](build.md) · [Use](use.md) · *[En français](buy.fr.md)*

# Buy the Homing kit

Nothing to machine. Two orders on the web, and a few small parts. First guess: 60 to 90 EUR in all, mostly printing, assembly of the boards and shipping.

| | You get | Files | Where |
|---|---|---|---|
| [1. Printing](#1-printing) | 6 models, 8 pieces | [STEP](downloads/HEMY-Homing-kit_NOT-TESTED_2-printing_STEP.zip?raw=true), [STL](downloads/HEMY-Homing-kit_NOT-TESTED_2-printing_STL.zip?raw=true) for the two gauges only | JLC3DP, or another printing service |
| [2. Boards](#2-boards) | the two sensor boards, parts soldered | [zip](downloads/HEMY-Homing-kit_NOT-TESTED_3-boards.zip?raw=true) | JLCPCB |
| [3. Small parts](#3-small-parts) | screws, two cables, ties | | any screw shop and electronics shop |

## Before you order

Open your mount, or look when you fit the Power and Saddle kits:

1. **The inner end of the cable tubes has notches:** one on RA, two on DEC. Without them, the tube comes from an older file, and the flag does not hold.
2. **The brass spacers of the brake and of the DEC motor measure 5 or 5.5 mm across their flats.** The clamps are drawn for these two sizes. With another one, stop here.
3. **From the outer face of the large pulley:** RA to DEC belt 4.7 mm, RA to upper brake support 8.5 mm, DEC to DEC motor 8.5 mm. More than 0.3 mm less: do not order, [write to us](https://github.com/polvinc/HEMY/issues).

## 1. Printing

**One process for all: MJF (Multi Jet Fusion) in nylon PA12, black or grey.**

<!-- zip: 2-printing -->
| Ref | Qty | Part | Picture | Material | Size, mm | Good to know | Files |
|---|---|---|---|---|---|---|---|
| HM-01 | 1 | RA flag | <img src="pictures/parts/HM-01.png" width="100" alt="RA flag, a half disc on a ring"> | MJF PA12, black or grey | 25.8 x 22.3 x 3.5 | **MJF,** or another nylon with aluminium tape, see below. The one with the smaller hole | [STL](stl/HM-01%20RA%20flag.stl?raw=true), [STEP](step/HM-01%20RA%20flag.step?raw=true) |
| HM-02 | 1 | DEC flag | <img src="pictures/parts/HM-02.png" width="100" alt="DEC flag, a half disc on a ring"> | MJF PA12, black or grey | 25.8 x 22.3 x 3.5 | **MJF,** or another nylon with aluminium tape, see below. The one with the larger hole | [STL](stl/HM-02%20DEC%20flag.stl?raw=true), [STEP](step/HM-02%20DEC%20flag.step?raw=true) |
| HM-03 | 1 | RA sensor bracket | <img src="pictures/parts/HM-03.png" width="100" alt="RA sensor bracket"> | MJF PA12, or SLS PA12 | 31.4 x 25.9 x 7.4 | | [STL](stl/HM-03%20RA%20sensor%20bracket.stl?raw=true), [STEP](step/HM-03%20RA%20sensor%20bracket.step?raw=true) |
| HM-04 | 1 | DEC sensor bracket | <img src="pictures/parts/HM-04.png" width="100" alt="DEC sensor bracket"> | MJF PA12, or SLS PA12 | 32.1 x 26.6 x 7.4 | | [STL](stl/HM-04%20DEC%20sensor%20bracket.stl?raw=true), [STEP](step/HM-04%20DEC%20sensor%20bracket.step?raw=true) |
| HM-05 | 2 | Clamp bar | <img src="pictures/parts/HM-05.png" width="100" alt="Clamp bar"> | MJF PA12, or SLS PA12 | 5.3 x 13.8 x 7.4 | One per axis | [STL](stl/HM-05%20Clamp%20bar.stl?raw=true), [STEP](step/HM-05%20Clamp%20bar.step?raw=true) |
| HM-06 | 2 | Gauge | <img src="pictures/parts/HM-06.png" width="100" alt="Gauge, thin at one end"> | MJF PA12, or any plastic | 45.0 x 6.0 x 1.6 | A tool: 0.6 mm thick at one end, 1.6 mm at the other | [STL](stl/HM-06%20Gauge.stl?raw=true), [STEP](step/HM-06%20Gauge.step?raw=true) |

> [!CAUTION]
> **The flags must stop infrared light.** MJF powder contains carbon and should do it. White or dyed plastic may not: stick aluminium tape on one face of the half disc, up to its edges. Never print the flags with filament.

**At JLC3DP:** choose the MJF nylon `PA12-HP`, grey. Upload five files, without HM-06: 1.6 mm is too thin for this shop. Print the two gauges on any printer, in any plastic. On 28 December 2026, each piece cost 1.05 USD in another nylon (SLS, `3201PA-F`), before tax and shipping.

Text for the shop:

<!-- text: 2-printing -->
```text
The quantity is in the name of each file.
All in PA12 by MJF (Multi Jet Fusion), black or grey.
HM-01 and HM-02 must stop infrared light: no other process, no white plastic, no plastic that is only dyed black.
The other parts: ask me before you use another process.
```

## 2. Boards

Two identical boards come in **one small panel that you break in two**. One panel is enough for a mount. The smallest order is 5 panels, 2 of them with their parts.

<!-- zip: 3-boards -->
| Ref | Qty | Board | Picture | Settings | Size, mm | Files |
|---|---|---|---|---|---|---|
| HM-sensor | 1 | Panel of two sensor boards | <img src="boards/homesensor/homesensor-top.png" width="160" alt="Panel of two sensor boards, the second one turned by half a turn"> | 2 layers - 1.6 mm - 1 oz - green or black only | 24.0 x 19.2 | [gerber](boards/homesensor/homesensor-gerbers.zip?raw=true), [parts](boards/homesensor/homesensor-bom.csv), [positions](boards/homesensor/homesensor-pos.csv) |

Text for the shop:

<!-- text: 3-boards -->
```text
One design, already in a panel of two boards: 24.0 x 19.2 mm, 2 layers, 1.6 mm.
Copper 1 oz (35 micrometres). Surface finish: any. Colour: green or black only.
Please make 5 panels, 2 of them assembled (the smallest order: one mount needs 1). The quantity is the number of panels.
Economic assembly, top side. Panel by customer. Tooling holes: added by customer.
Please confirm the direction of U1, U2 and D1 with me before the assembly.
```

1. At JLCPCB, choose **Economic** assembly, *top side*, *Panel by customer*, *Tooling holes: added by customer*. *Standard* assembly refuses a panel this small.
2. Check that every part is in stock. Do not take another reference without checking its size and its pins. The chip SN74LVC1G17DBVR (C7836, U2 and U12) is out of stock (30 Dec): choose C19829662, the same number from another maker, after you compare the two data sheets.
3. **Compare the preview with this table before you pay.** Look at the lower board. The upper one is the same, turned by half a turn.

   | Part | In the preview, lower board |
   |---|---|
   | U1, the sensor | slot parallel to the long side, pin 1 (white dot) at the **lower left**. Turned by half a turn, it fits too, but nothing works |
   | U2, 5 pins | pin 1 (white triangle) at the **upper left** |
   | D1, the LED | cathode (closed end of the white frame) on the **right** |
   | J1, the connector | opening towards the **upper edge** |

4. When the panel arrives, hold each board with flat pliers next to the line of small holes, never by its parts. Break it, then file the edge flat.

## 3. Small parts

Two spare ties of each size are counted, no spare screw: take a few more. Most of the references with a link are those of the [HEMY v2.1 list](../../hemy-v2.1/buy.md).

| Buy | What | Use |
|---|---|---|
| 4 | Socket head screw M2x10: [`TCHC02/010A2EF`](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-inox-a2-filetage-total-din-912-tchca2ef/#TCHC02/010A2EF) | Clamps |
| 4 | Nut M2: [`ECRHU02A2`](https://www.bricovis.fr/produit-ecrou-hu-inox-a2-din-934-ecrhua2/#ECRHU02A2) | Clamps |
| 4 | Socket head screw M2x5: [`TCHC02/005A2EF`](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-inox-a2-filetage-total-din-912-tchca2ef/#TCHC02/005A2EF) | Boards |
| 2 | Cable with a **JST SH 4-pin plug**, 1.0 mm pitch, 300 mm or more: search for "Qwiic" or "STEMMA QT" | From the sensors to the main board |
| 4 | Zip tie 2.5 × 150 mm: [`COLSER02.6/160NYLN`](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER02.6/160NYLN) (160 mm) | In place of those that you cut |
| 6 | Zip tie 2.5 × 100 mm: [`COLSER02.5/98NYLNO`](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER02.5/98NYLNO) (98 mm) | The same |
| 4 | Zip tie 3.6 × 300 mm: [`COLSER03.6/290NYLN`](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER03.6/290NYLN) (290 mm) | The same |
| 10 cm | Polyimide tape ("Kapton"), 10 mm wide | Sensor cables |
| 1 | Thick cyanoacrylate glue, or epoxy: [`LOC454/5G`](https://www.bricovis.fr/produit-adhesif-multi-usage-loctite-454-5g-loc4545g/#LOC454/5G) | Nuts, then flags |
| a little | Heat-shrink tubing, 1 mm | Cables |

With the optional [link board](../saddle/link-board.md) of the Saddle kit, the sensors get plugs, and only four wires are soldered to the main board. Take the cables of [its list](../saddle/buy.md#option-link-board) instead.

**Next:** [build the kit](build.md).
