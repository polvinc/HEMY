# Order the sealed body

[All upgrades](../upgrades/README.md) · [Sealed body](README.md) · **Order** · [Build](build.md)

> [!CAUTION]
> **DO NOT ORDER AND DO NOT BUILD FROM THIS PAGE.** It still describes the first body, of the morning of 28 December 2026: 9 mm longer, a flange 26 thick, the parts SB-14 to SB-16 that no longer exist, and prices of these old parts.
> **HEMY v2.1 has replaced it.** Its STEP files and its drawings are in the folders [step](step) and [drawings](drawings); the two zips of the folder downloads are still the old ones. In the folder step, SB-12, SB-13 Inlet cover, SB-14, SB-15 and SB-16 are old parts: do not order them.
> This page will be written again. HEMY v2.1 is drawn and calculated only: nobody has built or tested it.

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.
>
> The drawings say "for quotation only": nobody has made these parts yet. Make one set, not five.

**In this order:** the reducers, the connectors and the push button first, then [measure](#0-before-you-order). Then the boards and the shops, then the printed parts, and the metal last.

| | You get | File to send |
|---|---|---|
| [1. Machining](#1-machining) | 7 models, 8 pieces, and a plastic window | [zip](downloads/HEMY-Sealed-body_NOT-TESTED_1-machining.zip?raw=true) |
| [2. Printing](#2-printing) | 9 models, 12 pieces | [zip](downloads/HEMY-Sealed-body_NOT-TESTED_2-printing_STEP.zip?raw=true) |
| [3. Boards](#3-boards) | 4 boards of the Power and Saddle kits | on the pages of these kits |
| [4. Shops](#4-shops) | seals, push button, connectors, screws | - |

**You make a new mount?** Order the [mount v2.0](../hemy-v2.0/order/README.md) too, **without** these parts:

| Not needed | Because |
|---|---|
| A01 to A06, corner cubes C09 and C10, and the 28 screws of the frame | the ring and the two doors replace them |
| A09, B01, board PCB07 | the saddle SB-10 and its drawer |
| A11, board PCB08 | the flange SB-11 and its inlet |
| handle C14, finder support C21, GPS cover B02, spacers C13 | another handle, the window SB-09, posts in the rear plate |
| battery E10 (ML1220) | it takes 60 °C at most. The GPS gives the time |

## 0. Before you order

1. **USB-C lead and push button: buy them, measure them, then order SB-04.** In the file, the hole of the USB-C is 16.0 mm and the hole of the button 16.2 mm. The [button of the list](#push-button-and-connectors) needs **13.6 mm**. If your parts are different, tell the shop the diameters in the remark, and that they replace the file. Behind the 3 mm of metal there is room for 26.3 mm (USB-C) and 28.1 mm (button), cable included.
2. **XT60E1-M:** [measure it](../upgrades/power/order.md#connectors-buy-them-first-and-measure-them) as for the Power kit, before you order SB-11.
3. **Both reducers.** The seat of the V-ring goes round their output ring:

   | Measure | Expected | If not |
   |---|---|---|
   | Outside of the output ring | 64.0 mm | the collars are 64.6 mm inside. Larger ring: do not order |
   | Round boss in the centre of the ring | 45.0 mm | ask for your measure + 0.10 mm in place of 45.1 |
   | Hollow shaft, inside | 19 mm | smaller: do not order |
   | Hollow shaft, how far it stands out | 8.5 mm | above 8.7 mm: do not order |
   | Heads of the ten M3 screws round the ring | 1.65 mm high | higher: do not order, the collar turns only 1.05 mm above them |

   Something else? [Write to us](https://github.com/polvinc/HEMY/issues).
4. **Clamps A10:** 23.0 mm. The two bores of SB-10 are 23.1 mm.

## 1. Machining

7 models, 8 pieces: **2 of SB-05**, 1 of each other part. [Download the zip](downloads/HEMY-Sealed-body_NOT-TESTED_1-machining.zip?raw=true)

> [!WARNING]
> **SB-10 holds the telescope: 7075-T6 only, never 6061.** JLCCNC selects `Aluminum 6061` by default: change it to 7075 for SB-10.

<!-- zip: 1-machining -->
| Ref | Qty | Part | Material | Size, mm | Volume, mm³ | Mass | Price read, EUR | Files |
|---|---|---|---|---|---|---|---|---|
| SB-01 | 1 | RA plate | 6061-T6 | 120 x 104 x 10 | 78 361 | 212 g | 26.69 | [STEP](step/SB-01%20RA%20plate.step?raw=true), [drawing](drawings/SB-01%20RA%20plate.pdf) |
| SB-02 | 1 | DEC plate | 6061-T6 | 129 x 104 x 10 | 78 115 | 211 g | 27.07 | [STEP](step/SB-02%20DEC%20plate.step?raw=true), [drawing](drawings/SB-02%20DEC%20plate.pdf) |
| SB-03 | 1 | Top plate | 6061-T6 | 120 x 104 x 10 | 99 544 | 269 g | 27.68 | [STEP](step/SB-03%20Top%20plate.step?raw=true), [drawing](drawings/SB-03%20Top%20plate.pdf) |
| SB-04 | 1 | Rear plate | 6061-T6 | 129 x 104 x 12 | 81 736 | 221 g | 43.66 | [STEP](step/SB-04%20Rear%20plate.step?raw=true), [drawing](drawings/SB-04%20Rear%20plate.pdf) |
| SB-05 | **2** | Door | 6061-T6 | 130 x 129 x 4 | 48 080 | 130 g each | 44.71 for the two | [STEP](step/SB-05%20Door.step?raw=true), [drawing](drawings/SB-05%20Door.pdf) |
| SB-10 | 1 | Saddle | 7075-T6 ONLY | 120 x 100 x 38 | 194 066 | 545 g | 84.88 | [STEP](step/SB-10%20Saddle.step?raw=true), [drawing](drawings/SB-10%20Saddle.pdf) |
| SB-11 | 1 | Output flange | 6061-T6 | 87 x 98.1 x 31.8 | 77 463 | 209 g | 76.78 | [STEP](step/SB-11%20Output%20flange.step?raw=true), [drawing](drawings/SB-11%20Output%20flange.pdf) |

**Total: 331.47 EUR,** read on the page of JLCCNC on 28 December 2026 with these files, for one body, before tax and shipping. It is not an order: the shop can still correct a price when its engineer looks at the drawings. Shipping was about 37 EUR with an earlier set of these parts. Volumes and masses come from the 3D models.

At JLCCNC, set this on the web page. Its choices count more than the drawing and the text:

| Part | Material | Threads | Finish | Quantity |
|---|---|---|---|---|
| SB-01 to SB-04, SB-11 | 6061 | **Yes,** with the PDF drawing | natural matte anodising, **no bead blasting** | 1 |
| SB-05 | 6061 | No, but attach the PDF drawing | natural matte anodising, **no bead blasting** | **2** |
| SB-10 | **7075** | **Yes,** with the PDF drawing | natural matte anodising. The price above was read **with** bead blasting: see below | 1 |

- **Never black outside:** in the sun it would be about 12 °C hotter than natural anodising (calculated).
- **No blasting where a seal lies or rubs.** The V-rings and the O-rings need smooth metal.
- **SB-10:** its drawing asks for no blasting on the collar and on the flat back. Either the shop masks these two places, or you take the finish without blasting. That second price was not read.

Then paste each text into the box `CNC Remark` of its part:

<!-- remarks: 1-machining -->
| Ref | Copy this into the remark of the part |
|---|---|
| SB-01 | Threads as on the PDF, 6H. Open the 7 plain holes from 3.0 to 3.2. Another part must go by hand into the 80.5 seat after anodising. Outside face (with the 65 bore): Ra 1.6 between dia 80 and 100, a rubber lip runs there. Width 104 +-0.05, thickness 10 +-0.05. Machine the two ends with those of SB-03: length 120 equal within 0.03, square within 0.02. Break edges 0.3 to 0.5, except those of the two ends within 15 mm of the four corners: sharp, no burr. |
| SB-02 | Threads as on the PDF, 6H. Open the 9 plain holes from 3.0 to 3.2. Another part must go by hand into the 80.5 seat after anodising. Outside face: Ra 1.6 between dia 80 and 100, a rubber lip runs there. Width 104 +-0.05. Machine the two rebates with those of SB-04: 109 between them, equal within 0.03, square within 0.02. Break edges 0.3 to 0.5, except those of the rebates within 15 mm of the four corners: sharp, no burr. |
| SB-03 | Threads as on the PDF, 6H. Blind threads must not come through. Round groove 37.3 / 42.7 x 1.5: Ra 1.6. Width 104 +-0.05, thickness 10 +-0.05. Please machine the two ends together with those of SB-01: length 120 equal within 0.03, ends square within 0.02. Break outside edges 0.3 to 0.5, except the edges of the two ends within 15 mm of the four corners on the long sides: keep them sharp, no burr. |
| SB-04 | Threads as on the PDF, 6H. Blind threads must not come through: the part must stay tight. Floor of the pocket 3 mm. Width 104 +-0.05. Please machine the two rebates together with those of SB-02: 109 between them, equal within 0.03, square within 0.02. Break outside edges 0.3 to 0.5, except the edges of the rebates within 15 mm of the four corners on the long sides: keep them sharp, no burr. |
| SB-05 | Quantity 2, both identical. See the PDF. O-ring groove 2.7 wide +0.1/0, 1.5 deep +0.05/0, Ra 1.6. The flat face round it: flat within 0.05. All work is on one side. Other side: break the outside edges 0.5 all round, no burr, hands touch them. |
| SB-10 | 7075-T6 only, not 6061. Threads as on the PDF, 6H. Bores 45.1 and 2 x 23.1: +0.05/0 after anodising, another part goes in by hand. Collar dia 79 and the flat back round it up to dia 95: Ra 1.6, no blasting there, a rubber ring sits there. Collar on the axis of the 45.1 bore within 0.1. No burr in the bore and in the channel: cables rub there. Break all outside edges 0.5. |
| SB-11 | Threads as on the PDF, 6H, all blind: they must not come through, the part must stay tight. The only hole through the middle is dia 12.6. Bore 45.1: another part must go in by hand. Collar dia 79 and the face behind it: Ra 1.6, a rubber ring sits there. Contact face and foot face parallel within 0.05. Break outside edges 0.5 and the edges of the pockets 0.3, no burr: wires pass there. |

If the equal lengths and the 0.02 raise the price, ask for a price without them: you can still set the ring square on its [diagonals](build.md#c-the-ring).

**When the parts arrive:** try one screw in every thread, slide a reducer into both 80.5 mm seats, and look at the smooth rings with a lamp. A scratch across them is a way in for the water.

### Window and stop plates

Not in the zip.

<!-- links: 1-machining -->
| Ref | Qty | Part | Material | Size, mm | Note | Files |
|---|---|---|---|---|---|---|
| SB-09 | 1 | GPS window | Polycarbonate with UV protection, or black POM | 46 x 46 x 4 | Cut it from a sheet of 4 mm, corners of 6, four holes of 3.4 at 35.2 from each other. Never metal: the GPS would not work. White POM ages in the sun | [STEP](step/SB-09%20GPS%20window.step?raw=true) |
| SD-02 | 2 | Stop plate | 6061-T6 | 40 x 12 x 8 | From the Saddle kit, only for a Losmandy bar. [How to order it](../upgrades/saddle/order.md#1-machining) | [STEP](../upgrades/saddle/step/SD-02%20Stop%20plate.step?raw=true) |

## 2. Printing

9 models, 12 pieces, three of them spares. [Download the STEP files](downloads/HEMY-Sealed-body_NOT-TESTED_2-printing_STEP.zip?raw=true)

<!-- zip: 2-printing -->
| Ref | Qty | Part | Material | Size, mm | Note | Files |
|---|---|---|---|---|---|---|
| SB-13 | 1 | Inlet cover | SLS PA12, or ASA | 38 x 60.6 x 19.8 | Under the flange, closes the 12 V inlet | [STEP](step/SB-13%20Inlet%20cover.step?raw=true) |
| SB-14 | 1 | Inlet fuse box | SLS PA12, or ASA | 23.8 x 49.3 x 18.1 | Fuse F3 | [STEP](step/SB-14%20Inlet%20fuse%20box.step?raw=true) |
| SB-15 | 1 | Inlet fuse box lid | SLS PA12, or ASA | 22.4 x 36.9 x 13 | From the same version of the files as SB-14 | [STEP](step/SB-15%20Inlet%20fuse%20box%20lid.step?raw=true) |
| SB-16 | **2** | Inlet fuse box cap | SLS PA12, or ASA | 22.3 x 12.2 x 17.7 | One to fit, one spare. In blue if you can: the colour of a 15 A fuse | [STEP](step/SB-16%20Inlet%20fuse%20box%20cap.step?raw=true) |
| SB-17 | 1 | Fuse board cradle | SLS PA12, or ASA | 66 x 42.2 x 24.9 | In ASA: flat side down, 4 walls, solid, supports only under the two ears | [STEP](step/SB-17%20Fuse%20board%20cradle.step?raw=true) |
| SB-18 | **2** | DEC cable tube | SLS PA12, never filament | 62.4 x 53.5 x 70.5 | One to fit, one spare. In place of SD-03 | [STEP](step/SB-18%20DEC%20cable%20tube.step?raw=true) |
| PW-02 | **2** | Cable tube | SLS PA12, never filament | 44.4 x 44.4 x 66.5 | One to fit, one spare. The part of the Power kit, in the RA shaft | [STEP](../upgrades/power/step/PW-02%20Cable%20tube.step?raw=true) |
| SD-05 | 1 | Drawer | SLS PA12, or PETG | 66.4 x 24.8 x 23.7 | The part of the Saddle kit | [STEP](../upgrades/saddle/step/SD-05%20Drawer.step?raw=true) |
| SD-06 | 1 | Drawer lid | SLS PA12, or PETG | 66.4 x 25.2 x 9.5 | The part of the Saddle kit | [STEP](../upgrades/saddle/step/SD-06%20Drawer%20lid.step?raw=true) |

- **Never PETG for SB-14 to SB-17:** they sit beside the fuses and get hot.
- SLS (a laser melts nylon powder) is the first choice: these parts have no weak layers. The two tubes are never printed with filament.
- No STL files yet for the SB parts. For ASA at home, open the STEP file in your slicer.
- At JLC3DP, ask which SLS nylon is PA12. It refuses small parts in ASA: see [its rules](../hemy-v2.0/order/2-printing.md#at-jlc3dp).

<!-- text: 2-printing -->
```text
The quantity is in the name of each file: 2 pieces of SB-16, SB-18 and PW-02.
All parts: nylon PA12, by SLS, no other process. Please confirm that it is PA12.
SB-16 in blue if you can.
Please remove all the powder, also from the narrow channels, the notches at the end of the two tubes and the small holes.
No smoothing: other parts slide in.
```

**Only for a saddle without its drawer and without any cable,** in place of SB-18:

<!-- links: 2-printing -->
| Ref | Qty | Part | Material | Size, mm | Note | Files |
|---|---|---|---|---|---|---|
| SB-12 | 1 | Blind foot | SLS PA12, or ASA | 62.4 x 53.5 x 6.1 | Closes the DEC shaft | [STEP](step/SB-12%20Blind%20foot.step?raw=true) |

## 3. Boards

No new board. Order these four, with their parts, on the pages of the kits:

| Board | Where | Change for the sealed body |
|---|---|---|
| Fuse board, inlet fuse board | [Power kit, boards](../upgrades/power/order.md#3-boards) | the leads have [other lengths](build.md#b-bench-solder-everything). The IN1 plug board is not used |
| 12 V board, USB board | [Saddle kit, boards](../upgrades/saddle/order.md#3-boards) | none |
| USB adapter PCB09 | [Saddle kit](../upgrades/saddle/order.md#usb-adapter-pcb09) | none. The link board: its place was not checked here |

## 4. Shops

**Prices read on 28 December 2026,** tax included, unless a line says otherwise. "Buy" counts the spares.

### Seals

| Buy | What | Use | Price | Link |
|---|---|---|---|---|
| 1 pack of 2 | O-ring **141 × 2**, NBR: choose `OD145xID141-2pcs` | Doors | 1.42 EUR | [1005008504835171](https://fr.aliexpress.com/item/1005008504835171.html) |
| 1 pack of 10 | O-ring **38 × 2**, NBR: on the same page, choose `OD42xID38-10pcs` | GPS window | 1.15 EUR | [the same](https://fr.aliexpress.com/item/1005008504835171.html) |
| 1 pack of 5 | V-ring **VA80** (V-80A), NBR: choose `5PC` | DEC and RA: 2 needed | 4.29 EUR + 2.97 delivery | [1005006737047454](https://fr.aliexpress.com/item/1005006737047454.html) |
| 1 | O-ring **6 × 1**, NBR | Wi-Fi socket | 1.02 EUR | [123roulement](https://www.123roulement.com/joint-etancheite/joint/joint-torique/or-6x1-nbr70) |
| 1 pack of 2 | Membrane vent **M12 × 1.5**, Delock 60480 | Under the body | 3.63 EUR | [Reichelt](https://www.reichelt.com/fr/fr/shop/produit/bouchon_de_ventilation_m12_gris_2_unites-371155) |
| 2 | Drain: tube with an M6 thread, 4 mm inside, and a mesh of 1 mm or coarser. Or two M6x8 screws with sealing washers | Under the body | not read | any shop |

- **Other sources:** O-rings 140 × 2 at Tameson, S27G9-X10, 7.80 EUR for ten + 5.94 delivery. V-ring SKF 80 VAR at Acorn, 5.01 EUR. V-ring in FKM: [18.89 EUR](https://www.123roulement.com/joint-etancheite/joint/v-ring/va80-fpm) each, or [12.14 EUR](https://sealingtechnologies.eu/v-ring-va-080-suitable-for-shaft-78-83-72x84x11-60-fkm-fp603401-dichtomatik-67037260).
- 140 × 2 and 141 × 2 both fit the groove of the doors: they stretch by 1.4 and 0.7 % (calculated).
- **NBR is the cheap choice.** Sun and ozone age it faster than FKM or EPDM (general knowledge). Nearly all of it is hidden in grooves here, but the lips of the V-rings are not: keep the spare ones.
- Silicone grease only. Mineral grease makes EPDM swell.

### Push button and connectors

| Buy | What | Select this | Price | Link |
|---|---|---|---|---|
| 1 | **Push button that stays pressed** | **APEM IPR1SAD2:** 4 A at 12 V DC, IP67 at the front, 19.1 mm deep. **Hole 13.6 mm** | 25.20 GBP before tax, back in stock on 11 January | [Rapid](https://www.rapidonline.com/apem-ipr1sad2-ip-series-pushbutton-switch-12v-dc-4a-on-off-latch-12x20mm-13-6566) |
| | | the same, other shops. Prices seen in a search page only | 17.39 EUR; 16.22 USD before tax | [Bürklin](https://www.buerklin.com/en/Pressure-switch-IPR1SAD2/p/12G1000), [TME](https://www.tme.com/us/en-us/details/ipr1sad2/standard-switches/apem/) |
| 1 | USB-C lead with a sealed socket and a cap, hole 16 mm | **0.2 m or less,** flat cable, or a cable that leaves sideways | 11.99 EUR for one of 0.5 m, too long. A short one was not found | [Voelkner](https://www.voelkner.de/search/search.html?keywords=USB-C+wasserdicht+Kabel+Buchse), delivers in Germany |
| 1 | Bent USB-C adapter, plug to socket, if the lead ends with a straight plug | small: the 3D model keeps 12 × 10 × 7.5 mm for it (estimate) | 7.99 EUR | [Reichelt](https://www.reichelt.com/fr/fr/shop/produit/adaptateur_usb_c_male_c_femelle_40gb_s_coude_240w_8k60hz-427527) |
| 1 | Lead with a bent plug 5.5 × 2.1 mm, to cut | 5 A | 7.26 EUR | [Reichelt](https://www.reichelt.com/fr/fr/shop/produit/fiche_coudee_pour_cable_dc_2_1_5_5_mm_2_0_m_48_v_noir-422207) |
| 2 pairs (1 spare) | `MOUNT` plug: Molex **Micro-Fit 3.0**, 2 ways, 43025-0200 with sockets and 43020-0200 with pins | with wires already crimped, or the crimp tool | not read | any electronics shop |

**Why this button:** the ordinary steel buttons of 16 mm that we read give no current for 12 V **DC**, or only 2 A. The mount takes 3 A.

### Case and screws

| Buy | What | Use |
|---|---|---|
| 1 | Furniture handle, **solid stainless steel 304, 96 mm between holes, M4,** about 32 mm high | Carries the whole mount: not hollow, not zinc. Found in DIY shops in Europe, North America, Australia and New Zealand |
| 20 | Button head screw **M4x12**, A2-70 | Ring 13, handle 2 |
| 50 | Button head screw **M3x10**, A2-70 | Doors 32, GPS bracket 2, cradle 2 |
| 25 | Socket head screw **M3x30, class 12.9** (S06 of the mount) | Saddle 12, flange 12 |
| 5 | Button head screw M3x8, A2 | GPS window: 4 |
| 10 | Countersunk screw M3x8, ISO 10642 | Inlet cover 2, DEC tube 3 |
| 6 | Countersunk screw M3x6 | RA cable tube |
| 2 | Button head screw M3x25 | Drawer and its lid |
| 1 of each | Button head screw M3x16 (S13 of the mount), socket head screw M2x12 | Inlet fuse box, its cap |
| 2 of each | Button head screw M3x4, thin **square** nut M3, DIN 562 | Fuse board on its cradle |
| 2 of each | Screw M2x8, head of 4 mm at most, and nut | Boards of the drawer |
| 4 | Button head screw M5x12, class 8.8 or higher (S25 of the mount) | Vixen plate. **Never longer than 9 mm inside the flange** |
| 15 | Washer M3, 6 mm outside, 0.5 mm thick (S02 of the mount) | 13 needed: window, long screws, bracket, cradle, fuse box |
| 2 | Sealing washer M4, steel and rubber, 10 mm outside at most | Handle, inside |
| 1 | Flat washer 6.4 × 12 | Wi-Fi socket |
| 1 | M5 eye screw | Safety cord of the telescope |
| 2 | Knob M6 x 40, **head of 28 mm at most** (C20 of the mount) | Saddle clamps |

The four **M3x35** (S15), the M3x5 (S16) and the spacer C23 are in the lists of the [mount](../hemy-v2.0/order/4-shopping.md#screws-nuts-and-washers).

### Wires, fuses and connectors of the kits

Buy them on the pages of the [Power kit](../upgrades/power/order.md#4-shops) and of the [Saddle kit](../upgrades/saddle/order.md#4-shops): XT60E1-M, XT60H-F, MR30, XT30U, fuses F0 to F3, capacitors, wires, the two long ties. With these changes:

- 0.5 m of each colour of **18 AWG** wire, not 0.3;
- **not needed:** the plug of IN1, PW-03 to PW-11, the ties A to D, the M3x20 screw, SD-03 and SD-04.

### Sealants and small things

| What | Use |
|---|---|
| Joint sealant that **does not set,** Hylomar type | The four joints of the ring, about 1 mL |
| **Neutral** silicone, small tube. Never the kind that smells of vinegar: it attacks metal and boards | Corks of the two shafts |
| Closed-cell foam rod, for holes of about 13 mm | The same corks |
| Glue-lined heat-shrink | Every joint outside the body: XT60, F3, drawer |
| Silicone grease, contact grease, medium threadlocker, conformal varnish | Seals, sockets, screws, boards |
| Self-fusing tape | Thread of the Wi-Fi antenna |
| Insulating sheet 0.25 mm, 42 × 38.5 mm | Over the fuse board |
| Caps for the XT60 and for the sockets of the drawer | When nothing is plugged in |

No price was read for these lines.

**Next:** [Build the sealed body](build.md).
