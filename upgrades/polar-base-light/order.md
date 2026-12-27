# Order the Polar Base Light

[All upgrades](../README.md) · [Polar Base Light](README.md) · **Order** · [Build](build.md) · [Use](use.md) · [Motors](motors/README.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

This page is for **one base**, by hand.

| | You get | About, EUR paid | File to send |
|---|---|---|---|
| [1. Machining](#1-machining) | 7 parts in aluminium, from 6 files | 240, [not asked again for this shape](README.md#price) | [zip](downloads/HEMY-Polar-Base-Light_NOT-TESTED_1-machining.zip?raw=true) |
| [2. Printing](#2-printing) | 2 small printed parts | filament: in the 185 | [STL](downloads/HEMY-Polar-Base-Light_NOT-TESTED_2-printing_STL.zip?raw=true), [STEP](downloads/HEMY-Polar-Base-Light_NOT-TESTED_2-printing_STEP.zip?raw=true) |
| 3. Boards | none | - | - |
| [4. Shops](#4-shops) | wheels, bearings, bushes, screws, springs | 185 | - |

With tax, shipping and duty. How sure these prices are: [Price](README.md#price). The [motors](motors/order.md) have an order page of their own.

<img src="pictures/exploded.png" width="900" alt="Exploded view of the base, with the numbers of the parts list">

The pictures leave PL- out: `H14` in a picture is PL-H14 in the tables. All numbers, with the place of each part: [parts list](cad/PARTS.md).

> [!CAUTION]
> **You have files or parts of the first, second or third issue?** The base has another shape since the fourth issue, and the machined parts kept their numbers. Old files and old machined parts do not fit. The issue is written on each drawing. [What became of each old part](cad/PARTS.md#old-number-new-number).

## 0. Before you order

1. Check that the base [fits your tripod and your mount](README.md#will-it-fit), and look at the [tools](build.md#tools) that you need.
2. **Upload the machined parts first** and look at the total, with shipping, duty and tax. Buy the rest only if this total suits you.
3. **Some sizes of the bought parts are assumed:** the shops do not give them all. So buy the two wheels, the bearing, the bushes, the pivot screws and the barrel nut first, and [measure them](#measure-the-bought-parts). **Order the machining only after that:** the window of the yoke PL-B05 depends on the height of the wheel.
4. **Order one set, not five.** Build and test it first: a mistake would be in every set.

## 1. Machining

6 models, 7 pieces. [Download the zip](downloads/HEMY-Polar-Base-Light_NOT-TESTED_1-machining.zip?raw=true)

### Machined parts

1. Download the zip and unpack it: six STEP files and six PDF drawings. A part and its drawing have the same name.
2. Upload the STEP files one by one, not the zip. **Two pieces of PL-B03,** one of each other part.
3. **Look at the threads that the shop has found, part by part.** They must be those of the table. In the STEP file, a thread is a plain hole of the tap-drill size. **Three places can be missed:** the three M6 threads in the foot of PL-B03, the M4 threads of the clamp screws in the narrow sides of PL-B01 and PL-B03, and the thread 3/8-16 UNC in the middle of PL-B01. Nobody has asked the shop about this last one. If the shop does not find a thread, order the part all the same, and cut it at home: the hole already has the right size.
4. **At the normal price,** choose 6061 and the finish *as machined*, tolerance ISO 2768-m, and add the PDF drawings.
5. **For the low price,** upload the files on the page of the [monthly special](https://jlccnc.com/events/monthly-cnc-prototyping-subsidy), not in the normal quote: the normal basket shows the normal price. 2 or 7 USD for each piece, 20 pieces a month at most (read on 26 December 2026): this base needs 7. This number changes: read it in your account after the upload. **PL-B01 breaks one rule of this offer:** the thread 3/8-16 UNC in a boss 16.4 mm high. It may be refused, or need the normal price. The finish is blasted and anodised: good for this base, but turn a tap through the threads M8 before the screws go in. No drawing goes to the shop, so [measure the threads](#when-the-parts-arrive) yourself.

**The price of this shape is not known yet.** A real basket at JLCCNC, 26 December 2026, for the shape before: 149.34 EUR for the seven pieces, plus 28 EUR of shipping to France, before tax and duty. 6061, no finish, ISO 2768-m.

<!-- zip: 1-machining -->
| | Ref | Qty | Part | Material | Stock, mm | Text for the shop | Files |
|---|---|---|---|---|---|---|---|
| <img src="pictures/parts/PL-B01.png" width="110" alt="Tripod plate"> | PL-B01 | 1 | Tripod plate | 6061-T6 | 97 × 90 × 16.4 | Through: 6 threads M6, 1 thread 3/8-16 UNC in the middle. In the top of the boss: 3 threads M3, hole 8 deep, thread 6. In the narrow south side: 1 thread M4 behind the slit. **The 14.1 mm hole stays plain** | [STEP](step/PL-B01%20Tripod%20plate.step?raw=true), [drawing](drawings/PL-B01%20Tripod%20plate.pdf) |
| <img src="pictures/parts/PL-B02.png" width="110" alt="Azimuth plate"> | PL-B02 | 1 | Azimuth plate | 6061-T6 | 97 × 70 × 8 | 3 threads M3, in the small pockets round the bore | [STEP](step/PL-B02%20Azimuth%20plate.step?raw=true), [drawing](drawings/PL-B02%20Azimuth%20plate.pdf) |
| <img src="pictures/parts/PL-B03.png" width="110" alt="Cheek"> | PL-B03 | 2 | Cheek | 6061-T6 | 98.5 × 46.6 × 10 | Through: 1 thread M8, 3 threads M4. In the foot: 3 threads M6, hole 13.2 deep, full thread 10.2 at least. In the narrow north side: 1 thread M4 behind the slit. **The holes of 12.1 and 10.1 mm stay plain** | [STEP](step/PL-B03%20Cheek.step?raw=true), [drawing](drawings/PL-B03%20Cheek.pdf) |
| <img src="pictures/parts/PL-B04.png" width="110" alt="Tilt plate"> | PL-B04 | 1 | Tilt plate | 6061-T6 | 99.5 × 69 × 14 | 4 threads M8 from the narrow sides: 2 through the arms of the fork, 2 blind, 17 deep, full thread 14 at least | [STEP](step/PL-B04%20Tilt%20plate.step?raw=true), [drawing](drawings/PL-B04%20Tilt%20plate.pdf) |
| <img src="pictures/parts/PL-B05.png" width="110" alt="Yoke"> | PL-B05 | 1 | Yoke | 6061-T6 | 69.4 × 46.5 × 18 | No thread | [STEP](step/PL-B05%20Yoke.step?raw=true), [drawing](drawings/PL-B05%20Yoke.pdf) |
| <img src="pictures/parts/PL-B06.png" width="110" alt="Altitude bar"> | PL-B06 | 1 | Altitude bar | 6061-T6 | 26 × 12 × 12 | 1 thread M6, through | [STEP](step/PL-B06%20Altitude%20bar.step?raw=true), [drawing](drawings/PL-B06%20Altitude%20bar.pdf) |

One thing is not for the shop, and the STEP file does not show it: two M5 threads in PL-B05, only if you add the motors. [You make them at home](build.md#work-at-home).

**You can make PL-B06 at home** and save about 15 EUR: a piece of bar 26 × 12 × 12, one M6 thread through the middle, and in each end a hole of 4.5 mm with a 90° countersink. Then order six pieces.

**If the shop refuses a part:** PL-B03 and PL-B04 are possible with a saw, a file and a drill stand. PL-B01, PL-B02 and PL-B05 need a milling machine or a CNC router.

### What to tell the machining shop

<!-- text: 1-machining -->
```text
Prototype. PL-B03: 2 pieces, all others: 1 piece. Aluminium 6061-T6, ISO 2768-m, no tight fits.
Threads are plain holes of the tap-drill size in the STEP file: 2.5 mm = M3, 3.3 = M4, 5.0 = M6, 6.8 = M8.
PL-B01: the hole of 8.0 mm in the middle = 3/8-16 UNC. No tap for it? Leave it plain and tell us.
All other holes are plain. PL-B05: no thread.
Finish: as machined. If the PDF and the STEP file differ, please ask.
```

### When the parts arrive

1. Count seven parts. Screw an M3, an M4, an M6, an M8 and a 3/8-16 screw into every thread of that size by hand.
2. **Look at the six foot threads of PL-B03:** screw a PL-H06 straight into each one, without PL-B02. At most **3 mm** may stay between its head and the cheek. More: cut the thread deeper with an M6 bottoming tap. If a thread is too short, the screw feels tight although the cheek is loose.
3. The same for the two blind threads M8 of PL-B04: the **shoulder** of a PL-H44 must touch the plate.
4. Lay PL-B02 and PL-B04 on a glass plate: a 0.1 mm feeler gauge must not go under them.
5. Both clamps: with a screw PL-H28 in each slit, the slit must close by a few hundredths when you tighten it lightly. If nothing moves, there is a chip in it.

## 2. Printing

2 models, 2 pieces. Download the [STL files](downloads/HEMY-Polar-Base-Light_NOT-TESTED_2-printing_STL.zip?raw=true): they lie the right way for the print. The [STEP files](downloads/HEMY-Polar-Base-Light_NOT-TESTED_2-printing_STEP.zip?raw=true) do not.

### Printed parts

PETG or ASA, solid, no support. No printed part carries the telescope.

<!-- zip: 2-printing -->
| | Ref | Qty | Part | Material | Size, mm | How to print | Files |
|---|---|---|---|---|---|---|---|
| <img src="pictures/parts/PL-P04.png" width="110" alt="Nut clip"> | PL-P04 | 1 | Nut clip | PETG or ASA | 28 × 27 × 11 | Closed face down. Another colour helps: it must be there | [STL](stl/PL-P04%20Nut%20clip.stl?raw=true), [STEP](step/PL-P04%20Nut%20clip.step?raw=true) |
| <img src="pictures/parts/PL-P05.png" width="110" alt="Stop sleeve"> | PL-P05 | 1 | Stop sleeve | PETG or ASA | 13 × 13 × 16.3 | Upright. **Only for the rod of 120 mm:** 30.5 to 47.8° | [STL](stl/PL-P05%20Stop%20sleeve.stl?raw=true), [STEP](step/PL-P05%20Stop%20sleeve.step?raw=true) |

Text for a printing service:

<!-- text: 2-printing -->
```text
One piece of each STL file, printed as it lies, without support. PETG or ASA, solid.
```

## 4. Shops

Prices in EUR with French VAT, read on 27 December 2026, for the pack in the column *Buy*. They change every day. *Need* is the number for one base. **Three orders:** a screw shop, a bearing shop, and AliExpress for the four things that the others do not have. The links are only the pages where we found the part: in another country, take any shop with the same size.

### Screws and springs

[Vis Express](https://www.vis-express.fr/), a French shop: single pieces or small packs, the class of each screw is given, no duty. Delivery to a pickup point is [free from 59 EUR](https://www.vis-express.fr/content/1-livraison-retours-et-remboursements).

| Ref | Need | Buy | Part, exact size | EUR |
|---|---|---|---|---|
| PL-H05 | 6 | 10 | [Socket screw M5 × 20](https://www.vis-express.fr/vis-metaux-chc-btr-filetage-total-classe-12-9-din-912-iso-4762/32829-2602273-vis-metaux-chc-btr-cle-de-4-hc4-m5x20-filetage-total-classe-129-acier-brut.html), DIN 912, 12.9 | 4.44 |
| PL-H06 | 6 | 10 | [**Low head** screw M6 × 12](https://www.vis-express.fr/vis-metaux-chc-btr-hexagonal-creux-filetage-total-classe-109-tete-basse-din-7984/31790-2465817-vis-metaux-chc-btr-cle-de-4-hc4-m6x12-filetage-total-classe-109-tete-basse-acier-brut.html), DIN 7984, 10.9: head **10 across and 4 high.** A wider head does not go into PL-B02 | 10.14 |
| PL-H07 | 4 | 10 | [Set screw M8 × 20 with a cone point of 90°](https://www.vis-express.fr/vis-metaux-sans-tete-six-pans-creux-sthc-hexagonal-creux-bout-pointeau-din-914/32368-2470786-vis-metaux-sans-tete-six-pans-creux-sthc-cle-de-4-hc4-m8x20-bout-pointeau-acier-brut.html), DIN 914, black. Not stainless | 10.14 |
| PL-H08 | 4 | 10 | [Thin nut M8](https://www.vis-express.fr/ecrou-hexagonal-bas-hm-contre-ecrou-din-439-b/31185-2443384-ecrou-hexagonal-bas-hm-contre-ecrou-m8-acier-zingue.html), DIN 439, 4 high | 1.20 |
| PL-H21 | 1 | 1 | [Thin nut M6](https://www.vis-express.fr/ecrou-hexagonal-bas-hm-contre-ecrou-din-439-b/31183-2601630-ecrou-hexagonal-bas-hm-contre-ecrou-m6-acier-zingue.html), DIN 439, 3.2 high | 2.22 |
| PL-H12 | 12 | 30 | [Disc spring 12.5 × 6.2 × 0.7](https://www.vis-express.fr/rondelle-belleville-din-2093/29802-2390698-rondelle-belleville-62x125x07-acier-brut.html). The shop writes the bore first. Check all three figures | 12.24 |
| PL-H25 | 2 | 10 | [Disc spring 16 × 8.2 × 0.9](https://www.vis-express.fr/rondelle-belleville-din-2093/29818-2425267-rondelle-belleville-82x16x09-acier-brut.html). Two single ones cost the same | 10.14 |
| PL-H14 | 1 | 1 | [Threaded rod M6, 1 m](https://www.vis-express.fr/tige-filetee-longueur-1-metre-classe-48-din-975-din-975vs3347vs0104/4225-2418618-tige-filetee-m6-longueur-1-metre-classe-48-acier-zingue.html), class 4.8. [You saw it](build.md#the-rod-for-your-latitude) to 100 or 120 mm: one bar is enough for eight rods | 1.62 |
| PL-H18 | 1 | 1 | [**Hexagon** screw M8 × 90](https://www.vis-express.fr/vis-metaux-tete-hexagonale-th-classe-8-8-iso-4017/6580-2605385-vis-metaux-tete-hexagonale-th-m8x90-classe-88-acier-zingue.html), **ISO 4017, thread over the full length,** 8.8. The same shop sells one with a part of the thread only (ISO 4014): it does not fit | 2.22 |
| PL-H03 | 2 | 10 | [Socket screw M6 × 25](https://www.vis-express.fr/vis-metaux-chc-btr-filetage-total-classe-12-9-din-912-iso-4762/14790-2605805-vis-metaux-chc-btr-cle-de-5-hc5-m6x25-filetee-sur-24-classe-129-acier-brut.html), DIN 912, 12.9 | 4.44 |
| PL-H19 | 1 | 1 | [Hexagon screw M6 × 25](https://www.vis-express.fr/vis-metaux-tete-hexagonale-th-classe-8-8-iso-4017/6464-2445430-vis-metaux-tete-hexagonale-th-m6x25-classe-88-acier-zingue.html), 8.8 | 0.60 |
| PL-H28 | 3 | 3 | [Socket screw M4 × 16](https://www.vis-express.fr/vis-metaux-chc-btr-filetage-total-inox-a2-din-912-iso-4762/36748-2505731-vis-metaux-inox-a2-chc-btr-cle-de-3-hc3-m4x16-filetage-total.html), stainless: the three clamps | 1.80 |
| PL-H47 | 6 | 10 | [Button screw M3 × 6](https://www.vis-express.fr/vis-metaux-bhc-tete-bombee-hexagonal-creux-filetage-total-classe-109-hexagonal-creux-iso-7380-filetage-total/31798-2618171-vis-metaux-bhc-tete-bombee-hexagonal-creux-m3x6-filetage-total-classe-109-cle-de-2-hc2-acier-zingue.html), ISO 7380: they hold the ball bearing. The other four fit the bracket of the motor kit | 4.44 |
| PL-H48 | 2 | 10 | [Button screw M4 × 10](https://www.vis-express.fr/vis-metaux-bhc-tete-bombee-hexagonal-creux-filetage-total-classe-109-hexagonal-creux-iso-7380-filetage-total/31823-2608720-vis-metaux-bhc-tete-bombee-hexagonal-creux-m4x10-filetage-total-classe-109-cle-de-25-hc25-acier-zingue.html): the clip | 4.44 |
| PL-H45 | 2 | 10 | [Shim ring 10 × 16 × **1**](https://www.vis-express.fr/rondelle-d-ajustage-inox-a2-din-988-din988/56024-2595781-rondelle-dajustage-inox-a2-10x16x1.html), DIN 988. Two single ones cost the same | 4.44 |
| PL-H11 | 14 | 20 | [Washer M6, 12 × **1.2**](https://www.vis-express.fr/rondelle-plate-z-nfe-25513-nfe-25513vs-nfe25513-grade-c/29471-2420070-rondelle-plate-m6x12x12-z-acier-zingue.html), series Z | 0.26 |
| PL-H04 | 3 | 10 | [Large washer M6, 18 × **1.2**](https://www.vis-express.fr/rondelle-plate-l-nfe-25513-nfe-25513vs-nfe25513-grade-c/29538-2382454-rondelle-plate-m6x18x12-l-acier-zingue.html), series L | 0.13 |
| PL-H10 | 1 | 10 | [Nut M6](https://www.vis-express.fr/ecrou-hexagonal-classe-8-iso-4032-nfe-24032-4032/31135-2445511-ecrou-hexagonal-hu-m6-classe-8-acier-zingue.html), 5 high. Two more are a tool | 0.13 |
| PL-H16 | 2 | 10 | [Self-locking nut M6](https://www.vis-express.fr/ecrou-frein-din-985-din-985vs4325/31304-2474061-ecrou-frein-m6-acier-zingue.html), DIN 985 | 0.13 |
| PL-H31 | 1 | 1 | [Self-locking nut M8](https://www.vis-express.fr/ecrou-frein-din-985-din-985vs4325/31317-2448967-ecrou-frein-m8-acier-zingue.html), DIN 985 | 0.08 |
| PL-H35 | 2 | 2 | [Socket screw M6 × 20](https://www.vis-express.fr/vis-metaux-chc-btr-filetage-total-classe-12-9-din-912-iso-4762/14783-2606114-vis-metaux-chc-btr-cle-de-5-hc5-m6x20-filetage-total-classe-129-acier-brut.html), 12.9. **Only with the flange of the [Power kit](../power/README.md)** | (4.44) |

**Sum: 75.25 EUR,** without PL-H35.

**The washers are 1.2 mm thick,** as French shops sell them. DIN 125 and DIN 9021 are 1.6. With those, take three PL-H11 in place of four on each hold-down screw, and print the stop sleeve 0.4 mm shorter.

### Bearings and bushes

[123roulement](https://www.123roulement.com/), a French shop. Search for the name in bold.

| Ref | Need | Buy | Part, exact size | EUR |
|---|---|---|---|---|
| PL-H15 | 2 | 2 + 4 | [Needle bearing **AXK0619**](https://www.123roulement.com/roulement-palier/roulement-aiguilles/butee-aiguille/axk0619), 6 × 19 × 2, and four washers **AS0619**, 1 thick | 9.80 |
| PL-H36 | 1 | 1 + 3 | Needle bearing **AXK0821**, 8 × 21 × 2, and **three** washers **AS0821** | 5.07 |
| PL-H30 | 1 | 1 | Ball thrust bearing **F8-16M**, 8 × 16 × 5 | 7.07 |
| PL-H23 | 1 | 1 | Ball bearing **61705-2RS,** the same as 6705-2RS, 25 × 32 × 4 | 7.73 |
| PL-H46 | 2 | 2 | Bush **PAP1010**, 10 × 12 × 10, the same as SF-1 | 2.04 |
| PL-H43 | 1 | 1 | Bush **PAP1210**, 12 × 14 × 10. 8 to 10 days | 4.81 |
| PL-H24 | 2 | 2 | Bush 8 × 10 × 5, bronze | 6.44 |

**Sum: 42.96 EUR,** before shipping, about 5 (our estimate: the shop shows it only at the end of the order).

### AliExpress

Choose the size in the listing: one page sells many of them.

| Ref | Need | Buy | Part, exact size | EUR |
|---|---|---|---|---|
| PL-H37 | 1 | 1 | [GT2 pulley with hub](https://www.aliexpress.com/item/1005007829058925.html), **60 teeth, bore 5**, belt 6: the altitude wheel. [You tap its bore M6](build.md#work-at-home) | 3.29 |
| PL-H41 | 1 | 1 | The same page, **48 teeth, bore 8**, belt 6: the azimuth wheel | 2.96 |
| PL-H26 | 1 | 1 | [Barrel nut M8](https://www.aliexpress.com/item/1005012641139560.html), stainless, diameter 12, 40 long, thread across the middle | 2.12 |
| PL-H44 | 2 | 2 | [Shoulder screw](https://www.aliexpress.com/item/1005012680441481.html), ISO 7379, **shoulder 10 across and 12 long, thread M8**, class 12.9: the altitude pivot | 2.79 |

**Sum: 11.16 EUR,** plus 10.43 of shipping, read in the basket, and about 15 of duty. France asks 3 EUR of duty and 2 EUR of processing for **each category of goods** from outside the EU, for orders up to 150 EUR ([French customs](https://www.douane.gouv.fr/petits-colis-ce-qui-change-pour-vos-achats-en-ligne), read on 26 December 2026). We count three.

**Nothing proves the class of a screw sold without a brand.** Here, this is only PL-H44: look for the class on its head.

### Elsewhere

| Ref | Need | Part, exact size | EUR, estimate |
|---|---|---|---|
| PL-H13 | 1 | Baking sheet in glass cloth with PTFE, from a supermarket, **0.13 to 0.14 thick:** measure it. You cut a piece of 97 × 67 mm and three discs | 5 |
| PL-H42 | 6 | Washer M3, DIN 125, **7 × 0.5**. A box of mixed washers has them. The French series is 6 or 8 across: too small, or too large for its pocket | 3 |
| - | 1 | Safety cable, steel, 2 mm, a loop at each end, **0.75 to 1 m**. [What for?](build.md#on-the-tripod) | 5 |
| PL-H20 | - | Medium thread lock (8.3), grease, paint pen, 10 g of filament. **No glue** | 12 |

**All together: about 185 EUR.** That is 75 for the screws, 48 for the bearings, 37 at AliExpress and 25 elsewhere.

**Not in the sum:**

- three M6 screws for your tripod: [6 to 9 mm of thread](build.md#on-the-tripod) must go into PL-B01, never more. Measure the head of your tripod first;
- the [things for the load tests](build.md#tools): six screws M5 × 30 with nuts, a board, a plate, a bar, weights;
- a weight to hang under a light tripod, if the [tipping check](build.md#tipping-check) asks for it;
- tools that you do not have. You need a tap M6, and a tap 3/8-16 UNC if the shop does not cut this thread.

### Measure the bought parts

Nobody has held these parts yet. The drawings of the shops do not give every size, and the base is drawn with these:

| Ref | Must be, mm | If not |
|---|---|---|
| PL-H37 | **16 to 17.3 high in all,** hub 20 across, two threads M4 in the hub at a quarter turn, flanges 44 across at most, bore 5.0 | **Higher: the window of PL-B05, 32 high, must grow by the same.** Another hub: the clip PL-P04 must change |
| PL-H41 | 16 to 18 high in all, **flanges 35 across at most,** bore 8 | Wider flanges come near the tripod |
| PL-H23 | 25 inside, 32 outside, 4 high | The seat in PL-B02 is 32.1, the boss of PL-B01 24.9 |
| PL-H44 | shoulder 10 across and 12.0 long, head 16 across | It must turn in PL-H46 without play that you can feel |
| PL-H46, PL-H43 | 12 and 14 outside, 10 long | The holes are 12.1 and 14.1 |
| PL-H26 | 12 across, thread 20 mm from the end that goes down | [The other end is sawn](build.md#work-at-home): measure 20 mm from the middle of the thread |
| PL-H11, PL-H04 | 1.2 thick | [Another thickness](#screws-and-springs) changes their number |
| PL-H05 | head 8.5 across and 5 high | - |
| PL-H06 | head 10 across and 4 high | - |

A size is different? Do not order the machining. Please open an [issue](https://github.com/polvinc/HEMY/issues).

**Next:** [Build the Polar Base Light](build.md).
