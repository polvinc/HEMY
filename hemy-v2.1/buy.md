# Buy HEMY v2.1

[Home](../README.md) · [HEMY v2.1](README.md) · [Parts](parts.md) · **Buy** · [Build](build.md) · [Wiring](wiring.md) · [Use](use.md) · *[En français](buy.fr.md)*

> [!NOTE]
> **The electronics have changed on 31 December 2026:** one bought board, the ERB, and a new power board. The lists below are up to date. What each part does, and what is no longer needed: [ERB board](boards/erb/README.md#buy). F2 is now 3 A.

Six orders and one small parcel, one after the other. Every line has its quantity, its exact choice and its link.

| Order | Shop | What | Lines | About |
|---|---|---|---|---|
| 1 | [AliExpress](#1-aliexpress) | ERB board, reducers, motors, brake, belts, Wi-Fi module | 28 | 355 EUR + 21 USD, 19 small lines without a price |
| 2 | [DigiKey](#2-digikey) | memory board, push button, wires | 11 | 75 EUR before VAT |
| 3 | [JLCPCB](#3-jlcpcb-and-lcsc), and its sister shop LCSC | four small boards, plugs, fuses | 4 + 46 | 73 USD the boards, 48 USD to assemble two of them (calculated), 42 USD at LCSC, all before VAT |
| 4 | [Bricovis](#4-bricovis) | screws, nuts, washers, glue | 41 | 56 EUR |
| 5 | [123roulement](#5-123roulement) | bearings, seals | 5 | 17 EUR |
| 6, **last** | [JLCCNC and JLC3DP](#6-jlccnc-and-jlc3dp-last) | metal and printed parts | 12 + 16 | 325 EUR + 168 USD before VAT, 7 printed pieces without a price |
| + | [One small parcel](#one-small-parcel), a [shop near you](#a-shop-near-you) | heat-shrink tube; handle, silicone | 1 + 15 | 20 EUR, 14 small lines without a price |

**In all, about 1200 EUR,** 1 USD counted as 1 EUR. Not included:

- shipping, and a [counterweight](#options);
- the VAT of DigiKey, LCSC and JLC: about 145 EUR (calculated);
- customs duty. From outside the EU, count [5 EUR of duty and fee](https://www.douane.gouv.fr/petits-colis-ce-qui-change-pour-vos-achats-en-ligne) for each kind of goods in a parcel up to 150 EUR. Above, ordinary duties plus 2 EUR for each kind (30 Dec);
- the 3 USD that [LCSC adds](https://www.lcsc.com/help-center/faq/handling-fee) to an order under 15 USD of goods;
- the lines without a price.

**Prices read on 29 December 2026,** builder in France. Another date stands beside its price. **~** = seen in a search page only. A dash = not read. All small parts in one list: [spreadsheet](downloads/HEMY-v2.1_4-shopping-list.csv?raw=true).

**You build the [Polar Base](../polar-base/buy.md) too?** The same shops: put both lists into the same baskets.

## Buy first, measure, then order the metal

1. **Place orders 1 to 5 and the small one.** A doubt? [Ask us](https://discord.gg/SYYkTSaXZt).
2. Measure what arrives, with this table: the metal is drawn round these parts.
3. All good? Place order 6. **One set, not five.**

| Measure | Good | If not |
|---|---|---|
| Reducers, outside of the output ring | 64.0 mm | larger: do not order |
| Reducers, body, the part that enters the plate | 80.0 mm | larger: in the remarks of SB-01 and SB-02, replace 80.2 by your measure + 0.20 |
| Reducers, round boss in the centre of the ring | 45.0 mm | larger: in the remarks of SB-10 and SB-11, replace 45.1 by your measure + 0.10 |
| Reducers, hollow shaft | 19 mm inside. It stands out by 8.5 mm, 8.7 at most | do not order |
| Reducers, output ring | 16 free threads, 4 recessed screws. **Never remove these four** | do not order |
| Motors C07, length of the body | 40 mm at most | do not order |
| Spacers C11, male thread | 4 mm | longer, it may touch the bottom of its hole in the motor: take other ones |
| Brake shaft C08 | 5 mm, 40 mm long, with its flat | take another one |
| Belts C03 and C04 | 6 mm wide, 83 and 100 teeth (166 and 200 mm) | take other ones |
| Pulleys C01 and C02 | 16 and 20 teeth, bore 5 mm | take other ones |
| Knobs C20 | head 32.5 mm at most, neck under it 3.4 mm at least, screw 40 mm | take other ones: a larger head passes too close to the case, a shorter neck stops against the saddle |
| Push button | goes through a hole of 16.2 mm, its nut into a round pocket of 23 mm | give your two sizes in the remark of SB-04 |
| XT60 inlet, its two ears | 3.8 to 4.2 mm thick, 27 mm from end to end at most | take another XT60E1-M |

Something does not fit? [Write to us](https://github.com/polvinc/HEMY/issues).

## Look at these first

| Part | What we found | What to do |
|---|---|---|
| HM-sensor, chip SN74LVC1G17 | JLCPCB has 3, two panels take 4 | C19829662 has the same number, from another maker: compare the data sheets |
| Reducers, motors, spacers C11, C12 | We could not open these pages. The one of the motor says 42 N·cm in its title: a mistake of the seller. Its price comes from an older page | Check ratio, number and length in the cart. The motor is also at [StepperOnline](https://www.omc-stepperonline.com/nema-17-bipolar-0-9deg-36ncm-51oz-in-0-9a-5-4v-42x42x40mm-4-wires-17hm15-0904s), ~10.78 USD |
| Fuses F4, F5 | Slow fuses, as they must be: the Bourns data sheet confirms it. Few in stock at LCSC: 36 on 30 December | Order them early |
| Handle | The page does not say if it is solid, nor its thread | Weigh it, try an M4 screw. In doubt, take another one |
| USB cable of the saddle | No sure source | Measure a thin ready-made one, then cut its plugs off |
| Two drains M6 for SB-01 | No tube with a hole of 4 mm found | Two screws M6x8 with sealing washers close the holes: they are in the lists. The air then passes through the vent of SB-04 |
| Ferrules for 26 AWG wires | Found with a plastic collar only | Pull the collars off |

## 1. AliExpress

AliExpress shows the lowest price of a page: the reducer of ratio 100 may cost more. A page is gone? Two other shops, read on 30 December 2026: the reducer at [Oyostepper](https://www.oyostepper.com/goods-1573-ZXK-Series-Hollow-Type-Harmonic-Drive-Ratio-30-1-160-1-Gearbox-Harmonic-Gear-Speed-Reducer-30-Arcsec.html), model ZXK17-84mm, ratio 100:1, 149 USD, to check with the table [Buy first, measure](#buy-first-measure-then-order-the-metal); the brake SWB-003 at [StepperOnline](https://www.omc-stepperonline.com/dc-electromagnetic-brake-24v-0-06nm-8-5oz-in-for-nema-11-14-stepper-motor-swb-003), 42.42 EUR, in stock in Germany.

<!-- csv: AliExpress -->
| Ref | Buy | Need | What | Select this | Each | Link |
|---|---|---|---|---|---|---|
| ERB | 1 | 1 | Board of the mount. Two if you also build the Polar Base | FYSETC **ERB V2.0:** two TMC2209 on it, green 12 V plug, heat sink | about 26 EUR (30 Dec) | [1005007210910993](https://fr.aliexpress.com/item/1005007210910993.html) |
| MT3608 | 1 | 1 | Boost converter: 24 V for the brake | 36 × 17 × 14 mm, small screw, four pads. Not the one with a USB socket | - | search for: MT3608 module |
| D4184 | 1 | 1 | MOSFET module: opens the brake | 34 × 17 × 12 mm, 5 to 36 V, **screw terminals,** driven by 3.3 V | - | search for: D4184 MOSFET module |
| C06 | 2 | 2 | Harmonic reducer | **ZXK17, ratio 100.** Not 30, 50 or 80 | 127.69 EUR | [1005006525104869](https://fr.aliexpress.com/item/1005006525104869.html) |
| C07 | 2 | 2 | Motor NEMA 17 | STEPPERONLINE **17HM15-0904S**, 0.9° per step | ~10.26 USD | [33017087864](https://fr.aliexpress.com/item/33017087864.html) |
| C15 | 1 | 1 | Brake, 24 V | STEPPERONLINE **SWB-003,** 0.06 N·m, for NEMA 11 and 14 | 54.69 EUR | [1005010468044672](https://fr.aliexpress.com/item/1005010468044672.html) |
| C03 | 1 | 1 | Closed belt GT2, DEC | **166 mm,** 6 mm wide | 8.89 EUR | [1005004811659526](https://fr.aliexpress.com/item/1005004811659526.html) |
| C04 | 1 | 1 | Closed belt GT2, RA | **200 mm,** 6 mm wide | 1.51 EUR | [1005007003281579](https://fr.aliexpress.com/item/1005007003281579.html) |
| C01 | 1 | 1 | Pulley GT2, brake | **16 teeth,** bore 5 mm, belt 6 mm | 1.10 EUR | [1005010499786326](https://fr.aliexpress.com/item/1005010499786326.html) |
| C02 | 2 | 2 | Pulley GT2, motors | **20 teeth,** bore 5 mm, belt 6 mm | 1.10 EUR | [1005010499786326](https://fr.aliexpress.com/item/1005010499786326.html) |
| PCB02 | 1 | 1 | Wi-Fi module LilyGO | **T-01 C3,** not ESP-01S | - | [1005007250044931](https://fr.aliexpress.com/item/1005007250044931.html) |

<details>
<summary><b>Small parts and tools: 16 lines</b></summary>

<!-- csv: AliExpress -->
| Ref | Buy | Need | What | Select this | Each | Link |
|---|---|---|---|---|---|---|
| C08 | 1 | 1 | Brake shaft, with a flat | 5 × **40 mm.** The listing showed only 5 × 60 and 5 × 30 (30 Dec): take a 5 × 60, saw it to 40 mm and keep its flat | - | [1005004016804299](https://fr.aliexpress.com/item/1005004016804299.html) |
| C11 | 6 | 6 | Hex spacer M3, male-female | **21 mm,** male thread 4 mm | - | [1005005462128073](https://fr.aliexpress.com/item/1005005462128073.html) |
| C12 | 3 | 3 | Hex spacer M3, female-female | **19 mm,** 5 mm across flats | - | [1005006049595637](https://fr.aliexpress.com/item/1005006049595637.html) |
| C20 | 5 | 2 | Clamping knob M6, star shape, sold by 5 | **M6 (Head 32mm)-5pcs, 40mm** | 5.59 EUR the 5 (30 Dec) | [1005012654707826](https://fr.aliexpress.com/item/1005012654707826.html) |
| C22 | 2 | 2 | Spring, one per knob | 8 mm outside, wire 0.8 mm, 25 mm long | - | [1005001408406253](https://fr.aliexpress.com/item/1005001408406253.html) |
| - | 2 | 2 | Sealing washer M4, handle | steel and rubber, 10 mm outside at most | - | search for: M4 bonded sealing washer |
| - | 2 | 2 | Sealing washer M6, the two drain holes of SB-01 | steel and rubber | - | search for: M6 bonded sealing washer |
| - | 1 | 1 | Insulating sheet, power board | polyester, 0.25 mm thick, 42 × 38.5 mm or more | - | search for: polyester sheet 0.25 mm |
| - | 1 | 1 | Braided sleeve | PET, 6 mm, 0.2 m or more | - | search for: PET braided sleeve 6 mm |
| - | 1 | 1 | Double-sided foam tape, under the three modules | 1 mm thick, 15 mm wide, 15 cm | - | search for: double sided foam tape 1 mm |
| - | 1 | 1 | Adhesive base for a tie | 13 × 13 mm | - | search for: cable tie mount 12.5 mm |
| - | 1 | 1 | Polyimide tape | any width | - | search for: polyimide tape |
| - | 1 | 1 | Self-fusing tape, Wi-Fi antenna | any width | - | search for: self-fusing silicone tape |
| - | 1 | 1 | Caps for the sockets | XT60, USB-C, two for the 5.5 × 2.1 jacks | - | search for: XT60 cap, USB-C cap, DC jack cap |
| - | 1 | 1 | USB adapter, to program the Wi-Fi module once | for ESP-01, **3.3 V,** never 5 V | - | search for: ESP-01 USB programmer 3.3V |
| - | 1 | 1 | Crimping tool for JST contacts | families PA, PAL, XH, wires 22 to 28 AWG | - | search for: JST crimping tool 28-22 AWG |
| C18 | 1 | 1 | Option: Vixen plate, without the Polar Base | **80 mm,** four M5 holes in line. The shortest plate of the listing was 100 mm (30 Dec): check the place of the four holes before you buy | - | [1005008496465572](https://fr.aliexpress.com/item/1005008496465572.html) |

**Knobs C20: take the large ones,** 32 mm and not 25. Two builders of a v2.0 could not tighten theirs enough by hand ([one](https://github.com/polvinc/HEMY/discussions/59), [the other](https://github.com/polvinc/HEMY/discussions/70)). Another shop? Halder 24740.0110 and KIPP K1848.43206X40 fit too. [ManoMano](https://www.manomano.fr/p/poignee-etoile-avec-boulon-filete-m6-x-40-forme-l-86419976) has one, price not read.

</details>

## 2. DigiKey

<!-- csv: DigiKey -->
| Ref | Buy | Need | What | Select this | Each | Link |
|---|---|---|---|---|---|---|
| FRAM | 1 | 1 | Memory board MB85RC256V, I2C | Adafruit **1895** | 8.46 EUR (30 Dec) | [Adafruit 1895](https://www.digikey.fr/en/products/result?keywords=Adafruit%201895) |
| - | 1 | 1 | Sealed push button that stays pressed | E-Switch **PVA6LRE21211,** red ring. The **L** matters: the PVA6 without it does not stay pressed | ~16 USD | [EG5507-ND](https://www.digikey.fr/en/products/detail/e-switch/PVA6LRE21211/7423420) |
| C19 | 1 | 1 | Wi-Fi antenna | Taoglas **GW.26.0112,** plain SMA | 10.68 EUR | [931-1119-ND](https://www.digikey.fr/en/products/detail/taoglas-limited/GW-26-0112/2690255) |
| C16 | 1 | 1 | Lead of the Wi-Fi antenna, 100 mm | Siretta **ASMG010XD113S11** | 4.53 EUR | [1679-ASMG010XD113S11-ND](https://www.digikey.fr/en/products/result?keywords=ASMG010XD113S11) |
| - | 2 | 2 | Lead of a home sensor, 200 mm | Adafruit **4424** | 0.87 EUR | [1528-4424-ND](https://www.digikey.fr/en/products/result?keywords=Adafruit%204424) |
| - | 2 | 2 | 12 V jack of the saddle | Same Sky **PJ-063AH** | 1.59 EUR | [CP-063AH-ND](https://www.digikey.fr/en/products/result?keywords=PJ-063AH) |
| - | 2 | 2 | Fuse holder on the power board | Keystone **3549-2** | 1.46 EUR | [36-3549-2-ND](https://www.digikey.fr/en/products/result?keywords=36-3549-2-ND) |
| - | 1 | 1 | Fuse holder of the supply cable | Littelfuse **0FHM0001ZXJ** | 9.66 EUR | [0FHM0001ZXJ](https://www.digikey.fr/en/products/result?keywords=0FHM0001ZXJ) |
| - | 2 | 2 | Silicone wire 14 AWG, 1 m red + 1 m black | DFRobot **FIT0583** | 5.62 EUR | [FIT0583](https://www.digikey.fr/en/products/result?keywords=DFRobot%20silicone%20wire%2014AWG) |
| - | 1 | 1 | Silicone wire 16 AWG, 1 m red + 1 m black | DFRobot **FIT0584** | 3.11 EUR | [FIT0584](https://www.digikey.fr/en/products/detail/dfrobot/FIT0584/9559253) |
| - | 1 | 1 | Membrane vent M12 × 1.5: air passes, water does not | Amphenol LTW **VENT-PS1YBK-N8001** | 3.13 EUR | [1754-1230-ND](https://www.digikey.fr/en/products/detail/amphenol-ltw/VENT-PS1YBK-N8001/7898285) |

## 3. JLCPCB and LCSC

### The boards

**4 models, 4 pieces for one mount:** [HEMY-v2.1_3-boards.zip](downloads/HEMY-v2.1_3-boards.zip?raw=true). The smallest order is five boards, two of them assembled: share it with another builder.

<!-- zip: 3-boards -->
| Ref | Qty | Board | Settings | Size, mm | To order | Price, USD | Files |
|---|---|---|---|---|---|---|---|
| SD-USB | 1 | USB-C board of the saddle | 2 layers - **1.0 mm** - 1 oz - green, HASL lead-free | 24 x 17.6 | 5, of which 2 assembled | 2.10 + about 23 | [gerber](../upgrades/saddle/boards/saddleusb/saddleusb-gerbers.zip?raw=true), [parts](../upgrades/saddle/boards/saddleusb/saddleusb-bom.csv?raw=true), [positions](../upgrades/saddle/boards/saddleusb/saddleusb-pos.csv?raw=true) |
| HM-sensor | 1 | Panel of the two home sensors | 2 layers - 1.6 mm - 1 oz - green or black | 24 x 19.2 | 5 panels, of which 2 assembled | not read + about 25 | [gerber](../upgrades/homing/boards/homesensor/homesensor-gerbers.zip?raw=true), [parts](../upgrades/homing/boards/homesensor/homesensor-bom.csv?raw=true), [positions](../upgrades/homing/boards/homesensor/homesensor-pos.csv?raw=true) |
| SB-power | 1 | Power board of the mount, bare board | 2 layers - 1.6 mm - **2 oz** - HASL lead-free | 42 x 39 | 5 bare | about 36 | [gerber](boards/power/power-gerbers.zip?raw=true) |
| SD-12V | 1 | 12 V board of the saddle, bare board | 2 layers - 1.6 mm - **2 oz** | 47.4 x 17.6 | 5 bare | 35.50 | [gerber](../upgrades/saddle/boards/saddle12v/saddle12v-gerbers.zip?raw=true) |

At [jlcpcb.com](https://jlcpcb.com/), one upload for each board:

1. Unpack our zip, but not the `Gerber` file inside: upload it as it is. Choose layers, thickness and copper as in the table.
2. For SD-USB and HM-sensor, turn on the assembly: top side, 2 pieces, `Economic`. Send the file `Parts` in the *BOM* field, then `Positions` in the *CPL* field. SB-power can be assembled too: [how](boards/power/README.md#order).
3. Paste the remark, and compare the preview: [what to look at on HM-sensor](../upgrades/homing/buy.md#2-boards).

**2 oz copper** (70 µm) for SB-power and SD-12V: thinner copper would heat too much.

<details>
<summary><b>Remark for each board, to paste</b></summary>

<!-- remarks: 3-boards -->
| Ref | Copy this into the remark of the board |
|---|---|
| SD-USB | 2 layers, 1.0 mm thick, NOT 1.6 mm, copper 1 oz, green, HASL lead-free. Please accept plated slots 0.6 mm wide that end 0.58 mm from the edge. 2 boards assembled, top side. J1 is USB4105-GF-A-060 (C3025063), no other. Leave the solder jumper JP1 open. Please confirm the direction of U1, D1 and J1 with me before the assembly. |
| HM-sensor | One design, already in a panel of two boards, 24.0 x 19.2 mm, copper 1 oz, green or black only. 5 panels, 2 of them assembled. Economic assembly, top side. Panel by customer. Tooling holes: added by customer. Please confirm the direction of U1, U2 and D1 with me before the assembly. |
| SB-power | Bare board, no assembly. 2 layers, 1.6 mm, HASL lead-free. Copper: 2 oz (70 micrometres) on BOTH faces. Please confirm it. |
| SD-12V | Bare board, no assembly. 2 layers, 1.6 mm, HASL. Copper: 2 oz (70 micrometres) on BOTH faces. Please confirm it. Please accept: plated slots 0.6 mm wide, and 0.5 mm of board left between two holes of 1.6 mm and the edge. |

</details>

### LCSC

"Buy" is the smallest order, or a few spares. LCSC can join its parcel to one JLCPCB order.

<details>
<summary><b>Connectors, fuses, wires: 17 lines</b></summary>

<!-- csv: LCSC -->
| Ref | Buy | Need | What | Select this | Each | Link |
|---|---|---|---|---|---|---|
| - | 1 | 1 | 12 V inlet XT60, male | XT60E1-M, reference XT60E-M.G.Y | 0.6166 USD | [C3040679](https://www.lcsc.com/product-detail/C3040679.html) |
| - | 1 | 1 | XT60 of the supply cable, female | XT60H-F.G.Y | 0.3389 USD | [C30170202](https://www.lcsc.com/product-detail/C30170202.html) |
| - | 1 | 1 | Round connector GX12-4, both halves, for the Polar Base | KH-GX12-4P | 1.8334 USD | [C18203262](https://www.lcsc.com/product-detail/C18203262.html) |
| - | 1 | 1 | Rubber cap for the GX12 socket, when the Polar Base is not there | GX12.FCM.XJ.ZB. Fit on the socket not confirmed: try it when it arrives | 0.475 USD (30 Dec) | [C46472717](https://www.lcsc.com/product-detail/C46472717.html) |
| SD-12V J2 | 1 | 1 | XT60 on the 12 V board of the saddle | XT60PW-F | 0.6517 USD | [C428722](https://www.lcsc.com/product-detail/C428722.html) |
| - | 2 | 1 | MR30, male half | MR30-M | 0.3585 USD | [C99873](https://www.lcsc.com/product-detail/C99873.html) |
| - | 2 | 1 | MR30, female half | MR30-FB | 0.3189 USD | [C99875](https://www.lcsc.com/product-detail/C99875.html) |
| - | 5 | 1 | XT30, male half. Put the spares away: never one on `INPUT` | XT30U-M | 0.231 USD | [C99101](https://www.lcsc.com/product-detail/C99101.html) |
| - | 5 | 1 | XT30, female half | XT30U-F | 0.208 USD | [C99102](https://www.lcsc.com/product-detail/C99102.html) |
| F0 | 2 | 1 | MINI fuse 15 A, blue: supply cable | Littelfuse 0997015.WXN | 0.61 USD (30 Dec) | [C207027](https://www.lcsc.com/product-detail/C207027.html) |
| F1 | 5 | 1 | MINI fuse 10 A, red: saddle | 0297010.WXNV | 0.0996 USD | [C151094](https://www.lcsc.com/product-detail/C151094.html) |
| F2 | 5 | 2 | MINI fuse 3 A, violet: mount, and Polar Base | 0297003.WXNV | 0.1136 USD | [C151092](https://www.lcsc.com/product-detail/C151092.html) |
| - | 1 | 1 | Holder of the 3 A fuse | 3568 | 1.6742 USD | [C5249699](https://www.lcsc.com/product-detail/C5249699.html) |
| SD-12V F4, F5 | 4 | 2 | Slow fuse 5 A, 1206, 12 V board of the saddle | SF-1206SA500M-2 | 1.5188 USD | [C3177555](https://www.lcsc.com/product-detail/C3177555.html) |
| - | 1 | 1 | Lead 22 AWG, 0.5 m, red and black, 1.5 mm thick at most: cut the plug off | X3025T-PSN-A22RB-L500-T3 | 0.2961 USD | [C5190096](https://www.lcsc.com/product-detail/C5190096.html) |
| - | 2 | 2 | Lead 26 AWG, 0.3 m, 11 wires: cut the plug off | S108510010 | 0.6849 USD | [C385821](https://www.lcsc.com/product-detail/C385821.html) |
| - | 1 | 1 | Lead 28 AWG, 0.3 m, 10 colours: cut the plugs off | X9821TF-PSN-A28RBYWGLPEN(YR)-L300-X9821TF-F | 0.7631 USD | [C5832271](https://www.lcsc.com/product-detail/C5832271.html) |

</details>

<details>
<summary><b>Plugs and small parts of the ERB board: 20 lines</b></summary>

<!-- csv: LCSC -->
| Ref | Buy | Need | What | Select this | Each | Link |
|---|---|---|---|---|---|---|
| - | 10 | 1 | Housing PA 2, 12 V | PAP-02V-S | 0.0488 USD | [C161863](https://www.lcsc.com/product-detail/C161863.html) |
| - | 10 | 1 | Housing PAL 2, 12 V | PALR-02VF | 0.092 USD | [C392068](https://www.lcsc.com/product-detail/C392068.html) |
| - | 10 | 1 | Housing PA 3, brake | PAP-03V-S | 0.0546 USD (31 Dec) | [C161864](https://www.lcsc.com/product-detail/C161864.html) |
| - | 10 | 1 | Housing PAL 3, brake | PALR-03VF | 0.0718 USD (31 Dec) | [C398507](https://www.lcsc.com/product-detail/C398507.html) |
| - | 10 | 3 | Housing PA 4, motors and button | PAP-04V-S | 0.0556 USD | [C161865](https://www.lcsc.com/product-detail/C161865.html) |
| - | 5 | 3 | Housing PAL 4, motors and button | PALR-04VF | 0.0824 USD | [C268097](https://www.lcsc.com/product-detail/C268097.html) |
| - | 10 | 1 | Housing PA 5, USB and base | PAP-05V-S | 0.0731 USD | [C161866](https://www.lcsc.com/product-detail/C161866.html) |
| - | 5 | 1 | Housing PAL 5, USB and base | PALR-05VF | 0.0869 USD (31 Dec) | [C594750](https://www.lcsc.com/product-detail/C594750.html) |
| - | 40 | 21 | Contact for PAL | SPAL-001T-P0.5 | 0.0231 USD | [C263993](https://www.lcsc.com/product-detail/C263993.html) |
| - | 100 | 18 | Contact for PA, 22 to 26 AWG | SPHD-001T-P0.5 | 0.0104 USD | [C246755](https://www.lcsc.com/product-detail/C246755.html) |
| - | 50 | 3 | Contact for PA, 24 to 28 AWG: USB cable | SPHD-002T-P0.5 | 0.0104 USD | [C111516](https://www.lcsc.com/product-detail/C111516.html) |
| - | 20 | 2 | Plug XH 4, motors | XHP-4 | 0.0241 USD | [C144403](https://www.lcsc.com/product-detail/C144403.html) |
| - | 20 | 3 | Plug XH 3, sensors and brake | XHP-3 | 0.0271 USD (31 Dec) | [C144402](https://www.lcsc.com/product-detail/C144402.html) |
| - | 100 | 16 | Contact for XH | SXH-001T-P0.6 | 0.0116 USD | [C140573](https://www.lcsc.com/product-detail/C140573.html) |
| - | 10 | 1 | Female strip 1 × 4, 8.5 mm high: USB | PM254V-11-04-H85 | 0.0694 USD (31 Dec) | [C541851](https://www.lcsc.com/product-detail/C541851.html) |
| - | 10 | 2 | Female strip 1 × 5, 8.5 mm high: ground, 3.3 V | PM254V-11-05-H85 | 0.0756 USD (31 Dec) | [C541852](https://www.lcsc.com/product-detail/C541852.html) |
| - | 5 | 1 | Female strip 1 × 12, 8.5 mm high: signals | PM2.54-1*12 | 0.1341 USD (31 Dec) | [C5224029](https://www.lcsc.com/product-detail/C5224029.html) |
| - | 50 | 2 | Resistor 1 kΩ, data wires of the base | MF1/4W-1KΩ±1% T | 0.0112 USD | [C119324](https://www.lcsc.com/product-detail/C119324.html) |
| - | 50 | 1 | Resistor 10 kΩ, Wi-Fi module | MF1/4W-10KΩ±1% T | 0.0114 USD (31 Dec) | [C119347](https://www.lcsc.com/product-detail/C119347.html) |
| - | 20 | 1 | Diode on the brake | 1N4007, DO-41 | 0.0261 USD (31 Dec) | [C106903](https://www.lcsc.com/product-detail/C106903.html) |

</details>

<details>
<summary><b>Power board: 9 lines. The names are printed on the board</b></summary>

<!-- csv: LCSC -->
| Ref | Buy | Need | What | Select this | Each | Link |
|---|---|---|---|---|---|---|
| Q1, Q2, Q5 | 3 | 3 | Transistor | IPD90P04P4L-04 | 1.5379 USD | [C3289172](https://www.lcsc.com/product-detail/C3289172.html) |
| D1 | 10 | 1 | Surge clamp. Not SMBJ18CA | SMBJ18A | 0.0593 USD | [C168805](https://www.lcsc.com/product-detail/C168805.html) |
| D2, D3 | 50 | 2 | Zener diode 12 V | BZT52C12 | 0.0164 USD | [C173429](https://www.lcsc.com/product-detail/C173429.html) |
| R1 | 100 | 1 | Resistor 470 Ω, 0805 | 0805W8F4700T5E | 0.0029 USD | [C17710](https://www.lcsc.com/product-detail/C17710.html) |
| R2 to R6 | 100 | 5 | Resistor 10 kΩ, 1206 | 1206W4F1002T5E | 0.0056 USD | [C17902](https://www.lcsc.com/product-detail/C17902.html) |
| C1 | 5 | 1 | Capacitor 2.2 µF 50 V | CC1206KKX7R9BB225 | 0.0961 USD | [C133050](https://www.lcsc.com/product-detail/C133050.html) |
| C2 | 50 | 1 | Capacitor 220 nF 50 V | CC0805KKX7R9BB224 | 0.0142 USD | [C107131](https://www.lcsc.com/product-detail/C107131.html) |
| Q3 | 50 | 1 | Transistor | MMBT3906 | 0.011 USD | [C84105](https://www.lcsc.com/product-detail/C84105.html) |
| Q4 | 50 | 1 | Transistor | MMBT3904 | 0.0115 USD | [C84104](https://www.lcsc.com/product-detail/C84104.html) |

</details>

## 4. Bricovis

Stainless steel A2, unless another material or a class is written. Where we write 21, they cost less than a few, or only cents more. Delivery to a Shop2Shop relay point (mainland France) is free from 60 EUR: the list of the Polar Base takes you over it. Without the Polar Base, add some spare small screws.

**These hold the telescope and the case. Never take them from an unknown seller:**

<!-- csv: Bricovis -->
| Ref | Buy | Need | What | Select this | Each | Link |
|---|---|---|---|---|---|---|
| S06 | 21 | 12 | Socket head M3x30, **class 12.9:** flange | `TCHC03/030A12NOPF`, DIN 912 | 0.293 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-acier-12-9-noir-filetage-partiel-din-912-tchca12nopf/#TCHC03/030A12NOPF) |
| - | 21 | 14 | Socket head M3x25, **class 12.9:** saddle, drawer | `TCHC03/025A12NOPF`, DIN 912 | 0.145 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-acier-12-9-noir-filetage-partiel-din-912-tchca12nopf/#TCHC03/025A12NOPF) |
| - | 21 | 13 | Low head M4x10, Torx T20: ring of the case | `TCZX04/010A2`, ISO 14580 | 0.088 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-torx-inox-a2-iso-14580-tcxisoa2/#TCZX04/010A2) |
| - | 2 | 2 | Low head M4x12, Torx T20: handle | `TCZX04/012A2`, ISO 14580 | 0.448 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-torx-inox-a2-iso-14580-tcxisoa2/#TCZX04/012A2) |

<details>
<summary><b>The other screws, nuts, washers, ties, glue: 33 lines</b></summary>

<!-- csv: Bricovis -->
| Ref | Buy | Need | What | Select this | Each | Link |
|---|---|---|---|---|---|---|
| S14 | 21 | 16 | Button head M3x30 | `TBHC03/030A2`, ISO 7380 | 0.054 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/030A2) |
| S15 | 4 | 4 | Button head M3x35, to cut to 32 | `TBHC03/035A2`, ISO 7380 | 0.469 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/035A2) |
| S13 | 4 | 4 | Button head M3x16 | `TBHC03/016A2`, ISO 7380 | 0.236 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/016A2) |
| S12 | 21 | 6 | Button head M3x12 | `TBHC03/012A2`, ISO 7380 | 0.047 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/012A2) |
| S11 | 21 | 4 | Button head M3x10 | `TBHC03/010A2`, ISO 7380 | 0.045 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/010A2) |
| - | 21 | 6 | Button head M3x8 | `TBHC03/008A2`, ISO 7380 | 0.044 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/008A2) |
| S17 | 21 | 4 | Button head M3x6 | `TBHC03/006A2`, ISO 7380 | 0.040 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/006A2) |
| S16 | 4 | 4 | Button head M3x5 | `TBHC03/005A2`, ISO 7380 | 0.172 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/005A2) |
| - | 2 | 2 | Button head M3x4 | `TBHC03/004A2`, ISO 7380 | 0.202 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/004A2) |
| S05 | 21 | 6 | Socket head M3x10 | `TCHC03/010A2EF`, DIN 912 | 0.031 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-inox-a2-filetage-total-din-912-tchca2ef/#TCHC03/010A2EF) |
| - | 40 | 32 | Countersunk M3x8, Torx T10: doors | `TFX03/008A2`, ISO 14581 | 0.024 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-fraisee-torx-inox-a2-iso-14581-tfxisoa2/#TFX03/008A2) |
| - | 21 | 14 | Countersunk M3x6, Torx T10 | `TFX03/006A2ISO`, ISO 14581 | 0.026 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-fraisee-torx-inox-a2-iso-14581-tfxisoa2/#TFX03/006A2ISO) |
| - | 3 | 3 | Countersunk M3x10 | `TFHC03/010A2EF`, DIN 7991 | 0.180 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-fraisee-hexagonale-creuse-filetage-total-inox-a2-din-7991-tfhca2/#TFHC03/010A2EF) |
| - | 2 | 2 | Button head M6x8: the two drain holes of SB-01 | `TBHC06/008A2`, ISO 7380 | 0.408 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC06/008A2) |
| S07 | 21 | 6 | Set screw M3x3, **cone point,** black steel 45H: large pulleys | `STHCPTO03/003NO`, DIN 914 | 0.054 EUR (30 Dec) | [page](https://www.bricovis.fr/produit-vis-sans-tete-hexagonale-creuse-bout-pointeau-acier-14-9-noir-din-914-sthcptono/#STHCPTO03/003NO) |
| S04 | 21 | 7 | Socket head M2x10 | `TCHC02/010A2EF`, DIN 912 | 0.067 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-inox-a2-filetage-total-din-912-tchca2ef/#TCHC02/010A2EF) |
| - | 2 | 2 | Socket head M2x8 | `TCHC02/008A2EF`, DIN 912 | 0.262 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-inox-a2-filetage-total-din-912-tchca2ef/#TCHC02/008A2EF) |
| - | 4 | 4 | Socket head M2x5 | `TCHC02/005A2EF`, DIN 912 | 0.287 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-inox-a2-filetage-total-din-912-tchca2ef/#TCHC02/005A2EF) |
| S10 | 21 | 16 | Thin nut M3 | `ECRHM03A2`, DIN 439 | 0.028 EUR | [page](https://www.bricovis.fr/produit-ecrou-hm-inox-a2-din-439-ecrhma2/#ECRHM03A2) |
| - | 2 | 2 | Thin square nut M3 | `ECRCAR03/05/05A2`, DIN 562 | 0.330 EUR | [page](https://www.bricovis.fr/produit-ecrou-carre-inox-a2-din-562-ecrcar562a2/#ECRCAR03/05/05A2) |
| S09 | 3 | 3 | Thin nut M2 | `ECRHM02A2`, DIN 439 | 0.299 EUR | [page](https://www.bricovis.fr/produit-ecrou-hm-inox-a2-din-439-ecrhma2/#ECRHM02A2) |
| - | 21 | 6 | Nut M2 | `ECRHU02A2`, DIN 934 | 0.030 EUR | [page](https://www.bricovis.fr/produit-ecrou-hu-inox-a2-din-934-ecrhua2/#ECRHU02A2) |
| S02 | 40 | 30 | Washer M3, 6 × 0.5 | `RON03.2/006/0.5A2`, DIN 433 | 0.008 EUR | [page](https://www.bricovis.fr/produit-rondelle-inox-a2-din-433-ron433a2/#RON03.2/006/0.5A2) |
| - | 3 | 3 | Large washer M3, 9 × 0.8 | `RON03.2/009/0.8A2`, DIN 9021 | 0.068 EUR | [page](https://www.bricovis.fr/produit-rondelle-inox-a2-din-9021-ron9021a2/#RON03.2/009/0.8A2) |
| S03 | 2 | 2 | Washer M5 | `RON05.3/10/1INOXA2`, DIN 125A | 0.061 EUR | [page](https://www.bricovis.fr/produit-rondelle-inox-a2-din-125a-ron125aa2/#RON05.3/10/1INOXA2) |
| S01 | 3 | 3 | Washer M2 | `RON02/005/000.3A2`, DIN 125A | 0.095 EUR | [page](https://www.bricovis.fr/produit-rondelle-inox-a2-din-125a-ron125aa2/#RON02/005/000.3A2) |
| - | 21 | 1 | Washer M6, 12 mm: Wi-Fi socket | `RONZ06A2`, NFE 25513 | 0.018 EUR | [page](https://www.bricovis.fr/produit-rondelle-z-inox-a2-nfe-25513-ronza2/#RONZ06A2) |
| S22 | 2 | 2 | Brass washer M6: knobs | `RONZU06LAI`, NFE 25513 | 0.709 EUR | [page](https://www.bricovis.fr/produit-rondelle-zu-laiton-brut-nfe-25513-laironzbr/#RONZU06LAI) |
| - | 1 | 1 | Threadlocker Loctite 243, 5 ml | `LOC243/5ML` | 9.93 EUR | [page](https://www.bricovis.fr/produit-frein-filet-moyen-loctite-243-5ml-loc2435ml/#LOC243/5ML) |
| - | 1 | 1 | Glue Loctite 401, 3 g | `LOC401/3G` | 6.81 EUR | [page](https://www.bricovis.fr/produit-adhesif-instantanee-loctite-401-3g-loc4013g/#LOC401/3G) |
| - | 21 | 10 | Cable tie 2.5 × 98 | `COLSER02.5/98NYLNO` | 0.028 EUR | [page](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER02.5/98NYLNO) |
| - | 1 | 1 | Cable tie 3.6 × 140 | `COLSER03.6/140NYLN` | 0.275 EUR | [page](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER03.6/140NYLN) |
| - | 2 | 2 | Cable tie 3.6 × 290, round the RA motor | `COLSER03.6/290NYLN` | 0.431 EUR | [page](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER03.6/290NYLN) |

</details>

<details>
<summary><b>Only with an option: 4 lines</b></summary>

<!-- csv: Bricovis -->
| Ref | Buy | Need | What | Select this | Each | Link |
|---|---|---|---|---|---|---|
| S25 | 4 | 4 | Option: button head M5x12, class 10.9, Vixen plate | `TBHC05/012NO`, ISO 7380 | 0.282 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-acier-10-9-noir-iso-7380-tbhcno/#TBHC05/012NO) |
| - | 21 | 4 | Option: washer M5, 9 × 1, Vixen plate | `RON05.3/09/01A2`, DIN 433 | 0.012 EUR | [page](https://www.bricovis.fr/produit-rondelle-inox-a2-din-433-ron433a2/#RON05.3/09/01A2) |
| - | 4 | 4 | Option: countersunk M5x16, class 10.9, Losmandy bar | `TFHC05/016A10NOEF`, DIN 7991 | 0.292 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-fraisee-hexagonale-creuse-filetage-total-acier-10-9-noir-din-7991-tfhca10noef/#TFHC05/016A10NOEF) |
| - | 4 | 4 | Option: socket head M6x16, counterweight | `TCHC06/016A2EF`, DIN 912 | 0.386 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-inox-a2-filetage-total-din-912-tchca2ef/#TCHC06/016A2EF) |

</details>

## 5. 123roulement

<!-- csv: 123roulement -->
| Ref | Buy | Need | What | Select this | Each | Link |
|---|---|---|---|---|---|---|
| C05 | 2 | 2 | Ball bearing 5 × 16 × 5, brake | 625-ZZ | 1.60 EUR (30 Dec) | [625-ZZ](https://www.123roulement.com/roulements-625-ZZ) |
| - | 2 | 2 | V-ring for a shaft of 80: one per axis | VA80-NBR | 4.18 EUR (30 Dec) | [VA80-NBR](https://www.123roulement.com/joint-etancheite/joint/v-ring/va80-nbr) |
| - | 2 | 2 | O-ring 135 × 2: one per door | OR-135X2-NBR70 | 1.48 EUR (30 Dec) | [OR-135X2-NBR70](https://www.123roulement.com/joint-etancheite/joint/joint-torique/or-135x2-nbr70) |
| - | 1 | 1 | O-ring 38 × 2: window | OR-38X2-NBR70 | 1.02 EUR (30 Dec) | [OR-38X2-NBR70](https://www.123roulement.com/joint-etancheite/joint/joint-torique/or-38x2-nbr70) |
| - | 1 | 1 | O-ring 6 × 1: Wi-Fi socket | OR-6X1-NBR70 | 1.02 EUR (30 Dec) | [OR-6X1-NBR70](https://www.123roulement.com/joint-etancheite/joint/joint-torique/or-6x1-nbr70) |

## One small parcel

Go Tronic:

<!-- csv: Go Tronic -->
| Ref | Buy | Need | What | Select this | Each | Link |
|---|---|---|---|---|---|---|
| - | 1 | 1 | Heat-shrink tube, set | **GT40N,** and 4 mm with glue inside: 15 mm of it, for the wires of the brake | 5.90 EUR (30 Dec) | [GT40N](https://www.gotronic.fr/art-pochette-de-gaine-thermo-noire-gt40n-5175.htm) |

## 6. JLCCNC and JLC3DP, last

One account, one cart. Send the files, not the zip, ten at a time.

### Metal, and the window

**12 models, 17 pieces:** [HEMY-v2.1_1-machining.zip](downloads/HEMY-v2.1_1-machining.zip?raw=true), STEP files and drawings.

> [!WARNING]
> **SB-10 holds the telescope: 7075-T6 only, never 6061.** JLCCNC selects `Aluminum 6061` by default.

<!-- zip: 1-machining -->
| Ref | Qty | Part | Material | Finish | Size, mm | Price each, EUR | Files |
|---|---|---|---|---|---|---|---|
| SB-01 | 1 | RA plate | 6061-T6 | blasted, anodised dark gray | 111 x 104 x 10 | 25.96 | [STEP](step/SB-01%20RA%20plate.step?raw=true), [drawing](drawings/SB-01%20RA%20plate.pdf) |
| SB-02 | 1 | DEC plate | 6061-T6 | blasted, anodised dark gray | 129 x 104 x 10 | 27.44 | [STEP](step/SB-02%20DEC%20plate.step?raw=true), [drawing](drawings/SB-02%20DEC%20plate.pdf) |
| SB-03 | 1 | Top plate | 6061-T6 | blasted, anodised dark gray | 111 x 104 x 10 | 26.25 | [STEP](step/SB-03%20Top%20plate.step?raw=true), [drawing](drawings/SB-03%20Top%20plate.pdf) |
| SB-04 | 1 | Rear plate | 6061-T6 | blasted, anodised red | 129 x 104 x 12 | 43.67 | [STEP](step/SB-04%20Rear%20plate.step?raw=true), [drawing](drawings/SB-04%20Rear%20plate.pdf) |
| SB-05 | **2** | Door | 6061-T6 | blasted, anodised natural | 129 x 121 x 4 | 25.94 | [STEP](step/SB-05%20Door.step?raw=true), [drawing](drawings/SB-05%20Door.pdf) |
| SB-10 | 1 | Saddle | **7075-T6 ONLY** | blasted, anodised dark gray | 120 x 97 x 36 | about 85, estimate | [STEP](step/SB-10%20Saddle.step?raw=true), [drawing](drawings/SB-10%20Saddle.pdf) |
| SB-11 | 1 | Output flange | 6061-T6 | blasted, anodised dark gray | 87 x 87 x 27.8 | 65.29 | [STEP](step/SB-11%20Output%20flange.step?raw=true), [drawing](drawings/SB-11%20Output%20flange.pdf) |
| A07 | **2** | Brake support | 6061-T6 | as machined | 31 x 31 x 5 | 10 USD (estimate, 2025) | [STEP](../hemy-v2.0/step/A07%20Brake%20support.step?raw=true) |
| A08 | **2** | Motor support | 6061-T6 | as machined | 59 x 58 x 5 | 17 USD (estimate, 2025) | [STEP](../hemy-v2.0/step/A08%20Motor%20support.step?raw=true) |
| A10 | **2** | Saddle clamp | 6061-T6 | as machined | 34 x 23 x 23 | 17 USD (estimate, 2025) | [STEP](../hemy-v2.0/step/A10%20Saddle%20clamp.step?raw=true) |
| A12 | **2** | Main pulley 70 teeth | 6061-T6 | as machined | 44 x 44 x 9 | 30 USD (estimate, 2025) | [STEP](../hemy-v2.0/step/A12%20Main%20pulley%2070%20teeth.step?raw=true) |
| SB-09 | 1 | Window, closes the opening of the top plate | Polycarbonate, or black POM | as machined | 46 x 46 x 4 | - | [STEP](step/SB-09%20GPS%20window.step?raw=true) |

**A12 stays in aluminium: never print it.** These two pulleys drive the reducers. A printed one may turn less true, and the telescope would follow the stars less well. The aluminium one proved itself on v2.0: over 27 hours of guiding, no error from its teeth can be seen in the logs.

Prices of 28 December 2026, before VAT, read with natural anodising: dark gray and red may differ. **SB-10: the 85 EUR are an estimate.** We read 71.65 EUR in 6061, and not yet the price in 7075. SB-03, SB-04 and SB-10 were made easier to machine on 30 December: their prices are those of the shape before.

At [jlccnc.com](https://jlccnc.com/), the choices on the web page count more than the drawing. Tolerance: ISO 2768 medium.

| Parts | Material | Threads | Finish |
|---|---|---|---|
| SB-01, SB-02, SB-03, SB-11 | 6061 | **Yes,** add the drawing | bead blasting + anodising, matte, dark gray |
| SB-04 | 6061 | **Yes,** add the drawing | the same, red |
| SB-10 | **7075** | **Yes,** add the drawing | the same, dark gray |
| SB-05 | 6061 | No, but add the drawing | the same, natural |
| A07, A08, A10, A12 | 6061 | No | none |
| SB-09 | polycarbonate | No | none |

- **Dark gray comes out light.** The author and [one builder](https://github.com/polvinc/HEMY/discussions/39) received a light gray from JLC. Our pictures show it darker. You want it dark? Choose black for SB-01, SB-02, SB-03, SB-10 and SB-11, and write `black` in place of `dark gray` in their remarks.
- **Plain anodising, never *Hardcoat*:** its layer is thicker, and some parts slide with only 0.1 mm of play.

<details>
<summary><b>Remark for each part, to paste into its box <code>CNC Remark</code></b></summary>

<!-- remarks: 1-machining -->
| Ref | Copy this into the remark of the part |
|---|---|
| SB-01 | Threads and depths as on the PDF, 6H. Whole part bead blasted, then anodised dark gray, matte. No masking. After the finish: seat 80.2 +0.1/0. Length 111, width 104, thickness 10: +-0.05. Machine the two ends with those of SB-03: equal within 0.03. Edges K sharp, see PDF. Places thinner than 1.5 are wanted: we accept the blasting there. |
| SB-02 | Threads and depths as on the PDF, 6H. Whole part bead blasted, then anodised dark gray, matte. No masking. After the finish: seat 80.2 +0.1/0. 109 between the rebates, width 104, thickness 10: +-0.05. Machine the rebates with those of SB-04: equal within 0.03. Corners of the rebates R0.5 at most. Edges K sharp, see PDF. Places thinner than 1.5 are wanted: we accept the blasting there. |
| SB-03 | Threads and depths as on the PDF, 6H. Whole part bead blasted, then anodised dark gray, matte. No masking. Length 111, width 104, thickness 10: +-0.05. Machine the two ends with those of SB-01: equal within 0.03. Round groove 2.7 +0.1/0 wide, 1.5 +0.05/0 deep. Edges K sharp, see PDF. Places thinner than 1.5 are wanted: we accept the blasting there. |
| SB-04 | Threads and depths as on the PDF, 6H. Whole part bead blasted, then anodised red, matte. No masking. Blind threads must not come through: the part must stay watertight. 109 between the rebates, width 104: +-0.05. Machine the rebates with those of SB-02: equal within 0.03, corners R0.5 at most. Edges K sharp, see PDF. Places thinner than 1.5 are wanted: we accept the blasting there. |
| SB-05 | Whole part bead blasted, then anodised natural, matte. No masking. QUANTITY 2, identical. No thread. Groove 2.7 +0.1/0 wide, 1.5 +0.05/0 deep. Inside face flat within 0.1 after the finish: blast the two faces alike. Places thinner than 1.5 are wanted: we accept the blasting there. |
| SB-10 | Threads and depths as on the PDF, 6H. Whole part bead blasted, then anodised dark gray, matte. No masking. 7075-T6 ONLY, not 6061. AFTER the finish: bore 45.1 +0.05/0 and two bores 23.1 +0.05/0, other parts slide there. End pocket E of these two bores, with its two flats: see PDF. Collar 79 +-0.1. No burr: cables pass there. Places thinner than 1.5 are wanted: we accept the blasting there. |
| SB-11 | Threads and depths as on the PDF, 6H. Whole part bead blasted, then anodised dark gray, matte. No masking. AFTER the finish: bore 45.1 +0.05/0. H2 to H5 are blind and must not come through; bottoming tap for H2 and H4. Collar 79 +-0.1. Step 83 +-0.1, 2 +-0.05 deep: a printed ring lies there. Round the edges W of the wire groove 0.5 to 0.8, no burr. Places thinner than 1.5 are wanted: we accept the blasting there. |
| A07 | Please open these plain holes, the file shows them at the size of the screw: 3 holes from 2.0 to 2.2 mm, 5 holes from 3.0 to 3.2 mm. Another part must go by hand into the 16 mm seat. No thread. As machined. Break sharp edges, no burrs. |
| A08 | Please open these plain holes, the file shows them at the size of the screw: 4 holes from 3.0 to 3.2 mm. No thread. As machined. Break sharp edges, no burrs. |
| A10 | Please open 1 hole from 6.0 to 6.4 mm (no thread), the file shows it at the size of the screw. The round body of 23.0 mm slides in a bore of 23.1 mm: never larger. As machined. Break sharp edges, no burrs. |
| A12 | GT2 belt teeth, 2 mm pitch: please confirm that you can cut them. No hole to open. Another part must go by hand into the 25.1 mm bore. Bore and teeth in one clamping if you can: the teeth must turn true with the bore. Break sharp edges, no burrs. |
| SB-09 | Plastic. Polycarbonate with UV protection, or black POM. Four plain holes of 3.4 mm, no thread. As machined. Both large faces flat and smooth: a rubber ring seals there. |

</details>

### Printed parts

**16 models, 18 pieces:** [STEP](downloads/HEMY-v2.1_2-printing_STEP.zip?raw=true) for JLC3DP, [STL](downloads/HEMY-v2.1_2-printing_STL.zip?raw=true) if another service asks for it.

At [jlc3dp.com](https://jlc3dp.com/), choose **SLS, nylon `3201PA-F`,** no finish. SLS: a laser melts nylon powder, layer by layer.

<details>
<summary><b>The 16 models one by one</b></summary>

<!-- zip: 2-printing -->
| Ref | Qty | Part | Material | Size, mm | Note | Price each, USD | Files |
|---|---|---|---|---|---|---|---|
| SB-13 | 1 | Inlet housing | SLS PA12 | 58.1 x 61.3 x 16.7 |  | 3.31, older shape | [STEP](step/SB-13%20Inlet%20housing.step?raw=true), [STL](stl/SB-13%20Inlet%20housing.stl?raw=true) |
| SB-17 | 1 | Fuse board cradle | SLS PA12 | 66 x 42.2 x 24.9 |  | 1.68 | [STEP](step/SB-17%20Fuse%20board%20cradle.step?raw=true), [STL](stl/SB-17%20Fuse%20board%20cradle.stl?raw=true) |
| SB-18 | 1 | DEC cable tube | SLS PA12 | 61.8 x 53.2 x 69.4 | never with filament | 2.68 | [STEP](step/SB-18%20DEC%20cable%20tube.step?raw=true), [STL](stl/SB-18%20DEC%20cable%20tube.stl?raw=true) |
| SB-19 | **2** | V-ring cover | SLS PA12 | 102 x 102 x 7.5 |  | - | [STEP](step/SB-19%20V-ring%20cover.step?raw=true), [STL](stl/SB-19%20V-ring%20cover.stl?raw=true) |
| SB-21 | 1 | Saddle drawer | SLS PA12 | 72.4 x 24.8 x 22.8 |  | - | [STEP](step/SB-21%20Saddle%20drawer.step?raw=true), [STL](stl/SB-21%20Saddle%20drawer.stl?raw=true) |
| SB-22 | 1 | Saddle drawer lid | SLS PA12 | 72.4 x 26.8 x 14.3 |  | - | [STEP](step/SB-22%20Saddle%20drawer%20lid.step?raw=true), [STL](stl/SB-22%20Saddle%20drawer%20lid.stl?raw=true) |
| SB-23 | 1 | Saddle cap | SLS PA12 | 61.6 x 55.7 x 3.6 |  | - | [STEP](step/SB-23%20Saddle%20cap.step?raw=true), [STL](stl/SB-23%20Saddle%20cap.stl?raw=true) |
| SB-25 | 1 | Wi-Fi bracket | SLS PA12 | 4.3 x 23.8 x 40.4 |  | - | [STEP](step/SB-25%20Wi-Fi%20bracket.step?raw=true), [STL](stl/SB-25%20Wi-Fi%20bracket.stl?raw=true) |
| SB-29 | 1 | Wi-Fi clamp | SLS PA12 | 3.4 x 23.8 x 16.6 |  | - | [STEP](step/SB-29%20Wi-Fi%20clamp.step?raw=true), [STL](stl/SB-29%20Wi-Fi%20clamp.stl?raw=true) |
| SB-30 | 1 | Flange ring | SLS PA12 | 107 x 107 x 5 |  | 3.77 | [STEP](step/SB-30%20Flange%20ring.step?raw=true), [STL](stl/SB-30%20Flange%20ring.stl?raw=true) |
| PW-02 | 1 | Cable tube | SLS PA12 | 44.4 x 44.4 x 66.5 | never with filament | 1.73 | [STEP](../upgrades/power/step/PW-02%20Cable%20tube.step?raw=true), [STL](../upgrades/power/stl/PW-02%20Cable%20tube.stl?raw=true) |
| HM-01 | 1 | RA flag | SLS PA12 | 25.8 x 22.3 x 3.5 | must stop infrared light | 1.05 | [STEP](../upgrades/homing/step/HM-01%20RA%20flag.step?raw=true), [STL](../upgrades/homing/stl/HM-01%20RA%20flag.stl?raw=true) |
| HM-02 | 1 | DEC flag | SLS PA12 | 25.8 x 22.3 x 3.5 | must stop infrared light | 1.05 | [STEP](../upgrades/homing/step/HM-02%20DEC%20flag.step?raw=true), [STL](../upgrades/homing/stl/HM-02%20DEC%20flag.stl?raw=true) |
| HM-03 | 1 | RA sensor bracket | SLS PA12 | 31.4 x 25.9 x 7.4 |  | 1.05 | [STEP](../upgrades/homing/step/HM-03%20RA%20sensor%20bracket.step?raw=true), [STL](../upgrades/homing/stl/HM-03%20RA%20sensor%20bracket.stl?raw=true) |
| HM-04 | 1 | DEC sensor bracket | SLS PA12 | 32.1 x 26.6 x 7.4 |  | 1.05 | [STEP](../upgrades/homing/step/HM-04%20DEC%20sensor%20bracket.step?raw=true), [STL](../upgrades/homing/stl/HM-04%20DEC%20sensor%20bracket.stl?raw=true) |
| HM-05 | **2** | Clamp bar | SLS PA12 | 5.3 x 13.8 x 7.4 |  | 1.05 | [STEP](../upgrades/homing/step/HM-05%20Clamp%20bar.step?raw=true), [STL](../upgrades/homing/stl/HM-05%20Clamp%20bar.stl?raw=true) |

</details>

Prices of 28 December 2026, before VAT. Text to paste:

<!-- text: 2-printing -->
```text
The quantity is in the name of each file: 2 pieces of SB-19 and HM-05.
All parts: nylon PA12 by SLS, 3201PA-F. No filament, no other process, no smoothing: other parts slide in.
Please remove all the powder, also from the two tubes SB-18 and PW-02 and from the small holes.
Thin places are wanted, please print them: half discs of 1.0 mm on HM-01 and HM-02, walls of 0.7 to 1.0 mm in SB-13, SB-17, SB-18, SB-21, HM-03, HM-04 and HM-05.
```

Too thin for this shop, print them on any printer:

<!-- links: 2-printing -->
| Ref | Qty | Part | Material | Size, mm | Files |
|---|---|---|---|---|---|
| HM-06 | **2** | Gauge | any plastic | 45 x 6 x 1.6 | [STL](../upgrades/homing/stl/HM-06%20Gauge.stl?raw=true), [STEP](../upgrades/homing/step/HM-06%20Gauge.step?raw=true) |

## A shop near you

<!-- csv: Shop near you -->
| Ref | Buy | Need | What | Select this | Each | Link |
|---|---|---|---|---|---|---|
| - | 1 | 1 | Handle, **it carries the whole mount** | solid stainless steel, M4, **96 mm** between holes | 14.22 EUR | [Häfele 155.01.231](https://www.e.leclerc/fp/poignee-de-meuble-inox-mat-diametre-10mm-entraxe-96mm-155-01-231-3598647615048) |
| - | 1 | 1 | Safety cord of the telescope | accessory cord 3 mm | - | climbing or sports shop |
| - | 2 | 2 | Stop screws for the two ends of your telescope bar | the thread of your bar | - | any screw shop |
| - | 1 | 1 | Plug for your battery | 15 A or more | - | car shop |
| - | 1 | 1 | Sealant that does not set | Hylomar type | - | car shop |
| - | 1 | 1 | **Neutral** silicone | never the kind that smells of vinegar | - | DIY shop |
| - | 1 | 1 | Closed-cell foam rod | 15 mm, 0.1 m is enough | - | DIY shop |
| - | 1 | 1 | Silicone grease | small tube, for seals | - | DIY shop |
| - | 1 | 1 | Copper house wire, solid | 2.5 mm², an offcut | - | DIY shop |
| - | 1 | 1 | Aluminium tape, for the flags HM-01 and HM-02 | a few cm | - | DIY shop |
| - | 1 | 1 | Clear varnish for circuits | any | - | electronics shop |
| - | 1 | 1 | Hand tap M3, for the ring SB-30 | M3 × 0.5 | - | DIY shop |
| - | 1 | 1 | Hex key 2 mm, short arm cut to 10 mm | any | - | DIY shop |
| - | 1 | 1 | USB 2.0 cable for the saddle, 0.6 m or more, shielded | **3.5 mm thick at most** | - | computer shop |
| - | 10 | 10 | Ferrule for wire 26 AWG (0.14 mm²) | without a plastic collar | - | electronics shop |

## Options

| You want | You add |
|---|---|
| The mount on a Vixen head, without the Polar Base | C18 (AliExpress), four S25 and four washers M5 (Bricovis) |
| A Losmandy bar under the telescope | two SD-02, four screws M5x16 (Bricovis) |
| A counterweight, for heavy tubes | SB-28, four screws M6x16 (Bricovis), and the bar, weight and collars below |

Metal, at JLCCNC, prices of 28 December 2026:

<!-- links: 1-machining -->
| Ref | Qty | Part | Material | Finish | Price each, EUR | Remark to paste | Files |
|---|---|---|---|---|---|---|---|
| SB-28 | 1 | Counterweight support | 6061-T6 | blasted, anodised red | 20.54 | One thread M12 x 1.75, 6H, through: a plain hole of 10.2 in the STEP file. The four other holes are plain. The part rests on two pads 17 wide: in one plane within 0.03. Foot of the band: radius 1, not smaller. Whole part bead blasted, then anodised red, matte. No masking. | [STEP](step/SB-28%20Counterweight%20support%20without%20text.step?raw=true), [drawing](drawings/SB-28%20Counterweight%20support.pdf). With its text engraved: [STEP](step/SB-28%20Counterweight%20support.step?raw=true) |
| SD-02 | **2** | Stop plate | 6061-T6 | as machined | 10.87 | Two holes of 5.5 mm, countersunk to 11 mm at 90 degrees on one face, for M5 flat head screws. No thread. As machined. | [STEP](../upgrades/saddle/step/SD-02%20Stop%20plate.step?raw=true) |

For the counterweight:

<!-- csv: Option - counterweight -->
| Ref | Buy | Need | What | Select this | Each | Link |
|---|---|---|---|---|---|---|
| - | 1 | 1 | Counterweight bar, 20 × 230 mm, M12 | ZWO **BC230** | 46.80 EUR (30 Dec) | [telescopes-et-accessoires.fr](https://www.telescopes-et-accessoires.fr/contrepoids/11104-barre-de-contrepoids-23cm-pour-monture-am5-zwo-6977641320610.html) |
| - | 1 | 1 | Counterweight, **5 kg at most,** bore 20 mm | Sky-Watcher, two weights of 1.5 and 3.5 kg, 24 and 45 mm thick. 150 mm across at most: the shop does not give it | 60 EUR (30 Dec) | [telescopes-et-accessoires.fr](https://www.telescopes-et-accessoires.fr/contrepoids/8346-contrepoids-5kg-sky-watcher-pour-eq5-eq3-2-15kg-35kg-3664055001657.html) |
| - | 2 | 2 | Shaft collar, both sides of the weight | DIN 705 **A20** | - | search for: shaft collar 20 mm DIN 705 |


## When the parcels arrive

- **Metal:** try one screw in every thread. A reducer goes by hand into both seats of 80.2 mm, a clamp A10 into the saddle.
- **A12:** the hollow shaft of a reducer goes in by hand, and the belt sits well in the teeth.
- **SB-13 and SB-21** fit closely: keep a fine file at hand.
- **GX12-4:** the half that stays on the mount must be the one with the pins.
- **HM-01 and HM-02:** SLS nylon may let infrared light through. Stick aluminium tape on one face of the half disc, up to its edges.

## Builder outside France

- **AliExpress, DigiKey, JLC, LCSC:** the same, on the site of your country.
- **Bricovis:** any screw shop. The DIN and ISO numbers are the same everywhere.
- **123roulement:** any bearing shop, with the same numbers.
- **Handle:** any solid M4 handle, 96 mm between holes.
- **Counterweight:** a bar of 20 mm with an M12 × 1.75 end, a weight of 5 kg at most.
- **Outside the EU,** expect the import taxes of your own country.

**Next:** [build the mount](build.md).
