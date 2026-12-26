# Order the Polar Base Light

[All upgrades](../README.md) · [Polar Base Light](README.md) · **Order** · [Build](build.md) · [Use](use.md) · [Motors](motors/README.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

This page is for **one base**.

| | You get | About, EUR paid | File to send |
|---|---|---|---|
| [1. Machining](#1-machining) | 7 parts in aluminium, from 6 files | 265, or 95 to 111 with the offer | [zip](downloads/HEMY-Polar-Base-Light_NOT-TESTED_1-machining.zip?raw=true) |
| [2. Printing](#2-printing) | 6 printed parts | filament: in the 76 | [STL](downloads/HEMY-Polar-Base-Light_NOT-TESTED_2-printing_STL.zip?raw=true), [STEP](downloads/HEMY-Polar-Base-Light_NOT-TESTED_2-printing_STEP.zip?raw=true) |
| 3. Boards | none | - | - |
| [4. Shops](#4-shops) | screws, springs, bearings, rod end | 76 | - |

With tax and shipping. How sure these prices are: [Price](README.md#price). The [motors](motors/order.md) have an order page of their own.

<img src="pictures/exploded.png" width="900" alt="Exploded view of the base, with the numbers of the parts list">

The pictures leave PL- out: `H14` in a picture is PL-H14 in the tables.

## 0. Before you order

1. Check that the base [fits your tripod and your mount](README.md#will-it-fit).
2. **Upload the machined parts first** and look at the total, with shipping, duty and tax. Buy the rest only if this total suits you.
3. **Order one set, not five.** Build and test it first: a mistake would be in every set.

## 1. Machining

6 models, 7 pieces. [Download the zip](downloads/HEMY-Polar-Base-Light_NOT-TESTED_1-machining.zip?raw=true)

### Machined parts

1. Download the zip and unpack it: six STEP files and six PDF drawings. A part and its drawing have the same name.
2. Upload the STEP files, not the zip. **Two pieces of PL-B03,** one of each other part.
3. **Look at the threads that the shop has found, part by part.** They must be those of the table. The threads are plain holes of the tap-drill size in the STEP file, and no other hole has such a size.
4. **For the low price,** upload the files on the page of the [monthly special](https://jlccnc.com/events/monthly-cnc-prototyping-subsidy), not in the normal quote: the normal basket shows the normal price. At most 6 pieces a month there, and 4 more in the JLCONE app: this base needs 7. No drawing, finish blasted and anodised: good for this base. The screws PL-H07 may need a turn with an M8 tap before they go in.
5. **At the normal price,** add the PDF drawings, choose 6061 and the finish *as machined*, and set *Threads* to *Yes*.

<!-- zip: 1-machining -->
| | Ref | Qty | Part | Material | Stock, mm | Text for the shop | Files |
|---|---|---|---|---|---|---|---|
| <img src="pictures/parts/PL-B01.png" width="110" alt="Tripod plate"> | PL-B01 | 1 | Tripod plate | 6061-T6 | 95 × 89.5 × 14 | 7 threads M6, through | [STEP](step/PL-B01%20Tripod%20plate.step?raw=true), [drawing](drawings/PL-B01%20Tripod%20plate.pdf) |
| <img src="pictures/parts/PL-B02.png" width="110" alt="Azimuth plate"> | PL-B02 | 1 | Azimuth plate | 6061-T6 | 97 × 77 × 10 | No thread | [STEP](step/PL-B02%20Azimuth%20plate.step?raw=true), [drawing](drawings/PL-B02%20Azimuth%20plate.pdf) |
| <img src="pictures/parts/PL-B03.png" width="110" alt="Cheek"> | PL-B03 | 2 | Cheek | 6061-T6 | 98 × 47.6 × 12 | 2 threads M8, through. 3 threads M6: hole 17.5 deep, full thread 11.5 at least. The 7 mm hole is plain | [STEP](step/PL-B03%20Cheek.step?raw=true), [drawing](drawings/PL-B03%20Cheek.pdf) |
| <img src="pictures/parts/PL-B04.png" width="110" alt="Tilt plate"> | PL-B04 | 1 | Tilt plate | 6061-T6 | 97 × 70 × 14 | 2 threads M8, through the arms of the fork | [STEP](step/PL-B04%20Tilt%20plate.step?raw=true), [drawing](drawings/PL-B04%20Tilt%20plate.pdf) |
| <img src="pictures/parts/PL-B05.png" width="110" alt="Yoke"> | PL-B05 | 1 | Yoke | 6061-T6 | 69.4 × 40.4 × 20 | No thread | [STEP](step/PL-B05%20Yoke.step?raw=true), [drawing](drawings/PL-B05%20Yoke.pdf) |
| <img src="pictures/parts/PL-B06.png" width="110" alt="Altitude bar"> | PL-B06 | 1 | Altitude bar | 6061-T6 | 26 × 13 × 11 | 1 thread M6, through | [STEP](step/PL-B06%20Altitude%20bar.step?raw=true), [drawing](drawings/PL-B06%20Altitude%20bar.pdf) |

The pictures show PL-B06 in brass colour, only to tell it apart. It is aluminium.

**If the shop refuses a part:** PL-B06 is the easy one to make at home: a piece of bar, one M6 thread, and at each end a 4.5 mm hole with a 90° countersink. PL-B03 and PL-B04 are possible with a saw, a file and a drill stand. PL-B01, PL-B02 and PL-B05 need a milling machine or a CNC router.

### What to tell the machining shop

<!-- text: 1-machining -->
```text
Prototype. PL-B03: 2 pieces, all others: 1 piece. Aluminium 6061-T6, tolerances ISO 2768-m, no tight fits.
Threads are plain holes of the tap-drill size in the STEP file: 5.0 mm = M6, 6.8 mm = M8. All other holes are plain: 4.5, 5.5, 6.6, 7.0 and 10.5 mm.
Finish: as machined, or bead blasted and anodised.
If the PDF drawing and the STEP file differ, please ask.
```

### When the parts arrive

Count seven parts. Screw an M8 and an M6 screw into every thread by hand. Lay PL-B02 and PL-B04 on a glass plate: a 0.1 mm feeler gauge must not go under them.

## 2. Printing

6 models, 6 pieces. Download the [STL files](downloads/HEMY-Polar-Base-Light_NOT-TESTED_2-printing_STL.zip?raw=true): they lie the right way for the print. The [STEP files](downloads/HEMY-Polar-Base-Light_NOT-TESTED_2-printing_STEP.zip?raw=true) do not.

### Printed parts

PETG or ASA, 5 walls, no support. No printed part carries the telescope.

<!-- zip: 2-printing -->
| | Ref | Qty | Part | Material | Size, mm | How to print | Files |
|---|---|---|---|---|---|---|---|
| <img src="pictures/parts/PL-P01.png" width="110" alt="Altitude wheel"> | PL-P01 | 1 | Altitude wheel | PETG or ASA | 47.6 × 47.5 × 11.3 | As the file lies: hexagon up. Its 46 teeth are the grip, and the gear for the motors | [STL](stl/PL-P01%20Altitude%20wheel.stl?raw=true), [STEP](step/PL-P01%20Altitude%20wheel.step?raw=true) |
| <img src="pictures/parts/PL-P02.png" width="110" alt="Azimuth knob"> | PL-P02 | 1 | Azimuth knob | PETG or ASA | 30 × 30 × 16 | As the file lies: thin neck up. Its 48 teeth fit a GT2 belt | [STL](stl/PL-P02%20Azimuth%20knob.stl?raw=true), [STEP](step/PL-P02%20Azimuth%20knob.step?raw=true) |
| <img src="pictures/parts/PL-P03.png" width="110" alt="Centre ring"> | PL-P03 | 1 | Centre ring | PETG or ASA | 34 × 34 × 9 | It must turn without play. Adjust the horizontal size in your slicer by 0.05 mm at a time | [STL](stl/PL-P03%20Centre%20ring.stl?raw=true), [STEP](step/PL-P03%20Centre%20ring.step?raw=true) |
| <img src="pictures/parts/PL-P04.png" width="110" alt="Nut clip"> | PL-P04 | 1 | Nut clip | PETG or ASA | 35.3 × 36 × 4.5 | Another colour helps: it must be there | [STL](stl/PL-P04%20Nut%20clip.stl?raw=true), [STEP](step/PL-P04%20Nut%20clip.step?raw=true) |
| <img src="pictures/parts/PL-P05.png" width="110" alt="Stop sleeve"> | PL-P05 | 1 | Short stop sleeve | PETG or ASA | 13 × 13 × 17.9 | Solid. For the rod of 104 mm: 36 to 50° | [STL](stl/PL-P05%20Short%20stop%20sleeve.stl?raw=true), [STEP](step/PL-P05%20Short%20stop%20sleeve.step?raw=true) |
| <img src="pictures/parts/PL-P15.png" width="110" alt="Rod end ring"> | PL-P15 | 1 | Rod end ring | PETG or ASA | 16 × 16 × 4.2 | **Measure two washers PL-H11 first:** height of the ring = the two washers + 1.0 mm. Change the height in your slicer if it is not 4.2 | [STL](stl/PL-P15%20Rod%20end%20ring.stl?raw=true), [STEP](step/PL-P15%20Rod%20end%20ring.step?raw=true) |

**Below 36° of latitude,** print the long sleeve in its place. **Above 50°,** print none. The long one is not in the zip:

<!-- links: 2-printing -->
| | Ref | Qty | Part | Material | Size, mm | How to print | Files |
|---|---|---|---|---|---|---|---|
| <img src="pictures/parts/PL-P05.png" width="110" alt="Stop sleeve"> | PL-P06 | 1 | Long stop sleeve | PETG or ASA | 13 × 13 × 33.4 | Solid. For the rod of 122 mm: 20 to 36° | [STL](stl/PL-P06%20Long%20stop%20sleeve.stl?raw=true), [STEP](step/PL-P06%20Long%20stop%20sleeve.step?raw=true) |

Print them yourself if you can: PL-P03 needs a few tries. Text for a printing service:

<!-- text: 2-printing -->
```text
One piece of each STL file, printed as it lies, without support. PETG or ASA, 5 walls.
```

## 4. Shops

Search for the exact size: no shop link is known. Prices are estimates in EUR with French VAT, read on 26 December 2026 for most of the parts, for the pieces used. All steel screws in class 8.8 or higher, zinc-plated if you can choose: they get dew. **But not the cone screws PL-H07:** black, or stainless. A hard screw can crack after electroplating.

**Bearing shop (seen at 123roulement)**

| Ref | Buy | Part, exact size | Where it goes | EUR |
|---|---|---|---|---|
| PL-H09 | 1 | Rod end with **female** thread M6, right hand, bore 6, **ball 9 mm wide**, thread at least 12 mm deep, 30 mm from ball to end. Names: SI 6 T/K, GIKR 6-PB, "series K". **Never SI 6 E or GIR 6:** their ball is 6 mm wide. The makers allow up to 0.035 mm of play in the ball: [check it](build.md#work-at-home) | Azimuth screw | 10.8 |
| PL-H15 | 3 | Needle thrust bearing AXK0619, 6 × 19 × 2 | Altitude wheel 1, azimuth screw 2 | 8.7 |
| PL-H15 | 6 | Washer AS0619, 6 × 19 × 1 | Both sides of each bearing | 6.0 |

**Screw shop (seen at Bricovis)**

| Ref | Buy | Part, exact size | Where it goes | EUR |
|---|---|---|---|---|
| PL-H01 | 1 | Hexagon nut 3/8"-16 UNC, steel, 14.3 mm across flats | Centre of PL-B01 | 0.4 |
| PL-H02 | 1 | Socket screw ISO 4762, M6x20 | Rod end | 0.3 |
| PL-H03 | 2 | Socket screw ISO 4762, M6x25 | Hold-down, south | 0.8 |
| PL-H04 | 4 | Large washer DIN 9021 M6, 18 × 1.6 | Hold-down 3, altitude wheel 1 | 1.0 |
| PL-H05 | 6 | Socket screw ISO 4762, M5x16 | Mount on PL-B04 | 1.5 |
| PL-H06 | 6 | **Low head** screw DIN 7984, M6x16 | Feet of the cheeks | 2.3 |
| PL-H07 | 6 | Set screw with **cone point 90°**, ISO 4027, M8x20 | Pivots, yoke, bar | 3.5 |
| PL-H08 | 6 | **Thin** nut M8, ISO 4035 or DIN 439, 4 mm high | On these set screws | 1.1 |
| PL-H10 | 5 | Nut M6 DIN 934, 5 mm high. Three in the base, two as a tool | Altitude | 0.6 |
| PL-H11 | 8 | Washer DIN 125 M6, 12 × 1.6 | Rod end 3, hold-down 3, altitude wheel 1, stop sleeve 1 | 0.7 |
| PL-H12 | 24 | Disc spring DIN 2093, 12.5 × 6.2 × 0.7. Check all three figures. Buy 30 | Hold-down 18, altitude 4, azimuth 2 | 3 |
| PL-H14 | 1 | Threaded rod M6, class 8.8. [Your length](build.md#work-at-home): 86, 104 or 122 mm | Altitude | 1.9 |
| PL-H16 | 2 | Self-locking nut M6, DIN 985 | Tip of the rod, azimuth screw | 0.4 |
| PL-H17 | 2 | Socket screw M3x8 | Clip PL-P04 | 0.4 |
| PL-H18 | 1 | Hexagon screw ISO 4017, **thread to the head**, M6x40 | Azimuth | 0.4 |
| PL-H19 | 1 | Hexagon screw ISO 4017, M6x25 | Hold-down, north | 0.4 |

**Elsewhere**

| Ref | Buy | Part, exact size | Where it goes | EUR |
|---|---|---|---|---|
| PL-H13 | 1 | Glass cloth coated with PTFE, 0.11 to 0.13 mm thick, 120 × 100 mm or more: a baking sheet or a heat-press sheet | Between PL-B01 and PL-B02, and four small discs: under the three hold-down washers, and under the ceiling of the yoke | 8 |
| PL-H20 | - | Medium thread lock (8.3), grease, glue for PETG on steel, paint pen, 40 g of filament | - | 10 |

**Sum: about 76 EUR,** with 14 EUR for the shipping of two small orders.

**Before you buy outside the European Union** (AliExpress for example): count the duty first. France asks 3 EUR of duty and 2 EUR of processing for **each category of goods in each parcel,** for orders up to 150 EUR ([French customs](https://www.douane.gouv.fr/petits-colis-ce-qui-change-pour-vos-achats-en-ligne), read on 26 December 2026). We put this whole list in a basket that day: 75 EUR with shipping, and about 45 EUR more for the duty, our estimate. The two parts that can still pay off there are the rod end PL-H09 and the needle bearings PL-H15, because our price for them is the highest of the list. Take the screws, the thin nuts and the threaded rod from a screw shop: they hold the telescope, and nothing proves the class of a screw sold without a brand.

**Not in the sum:** three M6 screws for your tripod: [5 to 7 mm of thread](build.md#on-the-tripod) must go into PL-B01, never more than 8.

**Next:** [Build the Polar Base Light](build.md).
