# Order the Polar Base Light

[All upgrades](../README.md) · [Polar Base Light](README.md) · **Order** · [Build](build.md) · [Use](use.md) · [Motors](motors/README.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

This page is for **one base**, by hand.

| | You get | About, EUR paid | File to send |
|---|---|---|---|
| [1. Machining](#1-machining) | 7 parts in aluminium, from 6 files | 240, [not asked again for this shape](README.md#price) | [zip](downloads/HEMY-Polar-Base-Light_NOT-TESTED_1-machining.zip?raw=true) |
| [2. Printing](#2-printing) | 2 small printed parts | filament: in the 195 | [STL](downloads/HEMY-Polar-Base-Light_NOT-TESTED_2-printing_STL.zip?raw=true), [STEP](downloads/HEMY-Polar-Base-Light_NOT-TESTED_2-printing_STEP.zip?raw=true) |
| 3. Boards | none | - | - |
| [4. Shops](#4-shops) | wheels, bearings, bushes, screws, springs | 195 | - |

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

**If the shop refuses a part:** PL-B06 is the easy one to make at home: a piece of bar, one M6 thread, and at each end a 4.5 mm hole with a 90° countersink. PL-B03 and PL-B04 are possible with a saw, a file and a drill stand. PL-B01, PL-B02 and PL-B05 need a milling machine or a CNC router.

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
| <img src="pictures/parts/PL-P05.png" width="110" alt="Stop sleeve"> | PL-P05 | 1 | Stop sleeve | PETG or ASA | 13 × 13 × 15.9 | Upright. **Only for the rod of 120 mm:** 30.5 to 47.8° | [STL](stl/PL-P05%20Stop%20sleeve.stl?raw=true), [STEP](step/PL-P05%20Stop%20sleeve.step?raw=true) |

Text for a printing service:

<!-- text: 2-printing -->
```text
One piece of each STL file, printed as it lies, without support. PETG or ASA, solid.
```

## 4. Shops

Prices in EUR with French VAT, for the pack in the column *Buy*, read on 26 December 2026. They change every day. *Need* is the number for one base. The links are only the pages where we found the part: any shop with the same size will do.

### AliExpress

Choose the size in the listing: one page sells many of them.

| Ref | Need | Buy | Part, exact size | EUR |
|---|---|---|---|---|
| PL-H37 | 1 | 1 | [GT2 pulley with hub](https://www.aliexpress.com/item/1005007829058925.html), **60 teeth, bore 5**, belt 6: the altitude wheel. [You tap its bore M6](build.md#work-at-home) | 3.29 |
| PL-H41 | 1 | 1 | The same page, **48 teeth, bore 8**, belt 6: the azimuth wheel | 2.96 |
| PL-H26 | 1 | 1 | [Barrel nut M8](https://www.aliexpress.com/item/1005012641139560.html), stainless, diameter 12, 40 long, thread across the middle | 2.12 |
| PL-H23 | 1 | 2 | [Ball bearing 6705-2RS](https://www.aliexpress.com/item/1005012807825734.html), 25 × 32 × 4 | 4.49 |
| PL-H44 | 2 | 2 | [Shoulder screw](https://www.aliexpress.com/item/1005012680441481.html), ISO 7379, **shoulder 10 across and 12 long, thread M8**, class 12.9: the altitude pivot | 2.79 |
| PL-H46 | 2 | 10 | [Bush SF-1](https://www.aliexpress.com/item/1005012224836378.html), 10 × 12 × 10 | 2.20 |
| PL-H43 | 1 | 10 | The same page, 12 × 14 × 10 | 2.44 |
| PL-H45 | 2 | 10 | [Shim ring](https://www.aliexpress.com/item/1005009955947850.html), 10 × 16 × **1.0** | 1.26 |
| PL-H15 | 2 | 10 | [Needle bearing AXK0619 with two washers](https://www.aliexpress.com/item/32902463737.html), 6 × 19 | 4.99 |
| PL-H36 | 1 | 4 | [Needle bearing AXK0821 with two washers](https://www.aliexpress.com/item/1005006870557071.html), 8 × 21. One bearing takes **three** washers: the third comes from the second set | 4.39 |
| PL-H30 | 1 | 2 | [Ball thrust bearing F8-16M](https://www.aliexpress.com/item/4000803101862.html), 8 × 16 × 5 | 2.12 |
| PL-H24 | 2 | 10 | [Bush SF-1](https://www.aliexpress.com/item/1005003840623967.html), 8 × 10 × 5 | 3.49 |
| PL-H08 | 4 | 10 | [Thin nut M8](https://www.aliexpress.com/item/1005011754318072.html), DIN 439, 4 high | 1.74 |
| PL-H21 | 1 | 20 | The same page, thin nut M6, 3.2 high, stainless | 1.91 |
| PL-H07 | 4 | 10 | [Set screw M8 × 20 with a cone point of 90°](https://www.aliexpress.com/item/1005006995327942.html), DIN 914, black, 12.9. Not stainless | 2.74 |
| PL-H14 | 1 | 10 | [Threaded rod M6 × 120](https://www.aliexpress.com/item/1005013393266694.html), class 10.9. [For your latitude](build.md#the-rod-for-your-latitude): 120 as it is up to 47.8°, **sawn to 100 above.** The same page sells M6 × 100, only by 20 for 13.39 | 8.89 |
| PL-H05 | 6 | 10 | [Socket screw M5 × 20](https://www.aliexpress.com/item/1005012779468585.html), DIN 912, black, 12.9 | 4.99 |
| PL-H06 | 6 | 10 | [**Low head** screw M6 × 12](https://www.aliexpress.com/item/1005012812186276.html), DIN 7984: head **10 across and 4 high.** A wider head does not go into PL-B02 | 3.79 |
| PL-H03 | 2 | 10 | [Socket screw M6 × 25](https://www.aliexpress.com/item/1005002320975566.html), DIN 912, black, 12.9 | 3.99 |
| PL-H28 | 3 | 20 | The same page, M4 × 16: the three clamps | 2.89 |
| PL-H35 | 2 | 10 | The same page, M6 × 20. **Only with the flange of the [Power kit](../power/README.md)** | (2.99) |
| PL-H47 | 6 | 100 | [Button screw M3 × 6](https://www.aliexpress.com/item/1005008512900059.html), ISO 7380: they hold the ball bearing | 3.79 |
| PL-H48 | 2 | 30 | The same page, M4 × 10: the clip | 3.49 |
| PL-H42 | 6 | 30 | [Washer M3](https://www.aliexpress.com/item/1005012655179326.html), 7 × 0.5 | 2.43 |
| PL-H19 | 1 | 5 | [Hexagon screw M6 × 25](https://www.aliexpress.com/item/1005012065562344.html), class 8.8 | 2.19 |
| PL-H12 | 21 | 30 | [Disc spring 12.5 × 6.2 × 0.7](https://www.aliexpress.com/item/1005007676507366.html), three packs of ten. Check all three figures | 3.72 |
| PL-H25 | 2 | 5 | The same page, 16 × 8.2 × 0.9 | 0.91 |
| PL-H31 | 1 | 20 | [Self-locking nut M8](https://www.aliexpress.com/item/1005009685011165.html), DIN 985 | 4.19 |
| PL-H16 | 2 | 20 | The same page, M6 | 2.60 |
| PL-H10 | 1 | 20 | [Nut M6](https://www.aliexpress.com/item/1005007694230467.html), DIN 934, 5 high. Two more are a tool | 2.63 |
| PL-H04 | 3 | 10 | [Large washer M6](https://www.aliexpress.com/item/1005012887713680.html), DIN 9021, 18 × 1.6 | 1.83 |
| PL-H11 | 5 | 50 | [Washer M6](https://www.aliexpress.com/item/1005013169732468.html), DIN 125, 12 × 1.5 or 1.6 | 3.29 |
| PL-H13 | 1 | 1 | [Glass cloth sheet with PTFE](https://www.aliexpress.com/item/1005008096912030.html), a baking sheet, **0.13 thick,** round, 38 cm. You cut a piece of 97 × 67 mm and three discs | 2.42 |
| - | 1 | 1 | [Safety cable](https://www.aliexpress.com/item/1005010314010982.html), steel, 2 mm, a loop at each end, **0.75 to 1 m**. [What for?](build.md#on-the-tripod) The price is the one of 0.5 m, which is probably too short | 3.29 |

**Sum: 104.26 EUR,** without PL-H35 and before shipping and duty.

### Elsewhere

| Ref | Need | Part, exact size | EUR |
|---|---|---|---|
| PL-H18 | 1 | **Hexagon** screw M8 × 90, ISO 4017, **thread over the full length,** class 8.8, zinc plated. A screw shop: we did not find it on AliExpress | 2, estimate |
| PL-H20 | - | Medium thread lock (8.3), grease, paint pen, 10 g of filament. **No glue** | 12, estimate |

**All together: about 195 EUR.** That is 104 at AliExpress, 14 elsewhere, about 27 of shipping, and about 50 of duty (both our estimates).

**Count the duty before you order outside the EU.** France asks 3 EUR of duty and 2 EUR of processing for **each category of goods,** for orders up to 150 EUR ([French customs](https://www.douane.gouv.fr/petits-colis-ce-qui-change-pour-vos-achats-en-ligne), read on 26 December 2026). We count about ten categories in this list: about 50 EUR. A screw shop and a bearing shop in your own country can be cheaper for the common parts, and they sell smaller packs. The wheels and the barrel nut are hard to find there.

**Nothing proves the class of a screw sold without a brand.** These carry the telescope: PL-H05, PL-H06, PL-H07, PL-H14 and PL-H44. Look for the class on the head, or buy them in a shop that gives it on the invoice.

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
| PL-H05 | head 8.5 across and 5 high | - |
| PL-H06 | head 10 across and 4 high | - |

A size is different? Do not order the machining. Please open an [issue](https://github.com/polvinc/HEMY/issues).

**Next:** [Build the Polar Base Light](build.md).
