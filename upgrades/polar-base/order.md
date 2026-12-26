# Order the Polar Base

[All upgrades](../README.md) · [Polar Base](README.md) · **Order** · [Build](build.md) · [Use](use.md) · [Motors, an option](motors/README.md) · [Other options](options.md) · [KStars](kstars.md)

> [!NOTE]
> **Not the base for a HEMY v2.0.** It was never made: it is almost as big as the mount itself, and too expensive. For v2.0, take the [Polar Base Light](../polar-base-light/order.md), the reference base. This one stays here as a study for a larger mount, a possible HEMY v3, which does not exist.

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

This page is for **one base, turned by hand**. The motors have [their own order page](motors/order.md).

| | You get | About, EUR paid | File to send |
|---|---|---|---|
| [1. Machining](#1-machining) | 9 metal parts: 6 in aluminium, 3 in brass | 440 | [zip](downloads/HEMY-Polar-Base_NOT-TESTED_1-machining.zip?raw=true) |
| [2. Printing](#2-printing) | 7 printed parts, and 2 sheets on paper | filament: in the 190 | [STL](downloads/HEMY-Polar-Base_NOT-TESTED_2-printing_STL.zip?raw=true) for PETG and ASA, [STEP](downloads/HEMY-Polar-Base_NOT-TESTED_2-printing_STEP.zip?raw=true) for nylon |
| 3. Boards | none. Only the motors need one | - | - |
| [4. Shops](#4-shops) | screws, springs, bearings, sliding washers | 190 | - |

These are estimates, with tax and shipping. How sure they are: [Price](README.md#price).

<img src="pictures/exploded.png" width="900" alt="Exploded view of the base by hand, with the numbers of the parts list">

The pictures leave PB- out: `H16` in a picture is PB-H16 in the tables.

## 0. Before you order

1. Check that the base [fits your tripod](README.md#will-it-fit) and your latitude.
2. Choose your [options](options.md) now:
   - [adapter](options.md#adapter-for-sky-watcher-tripods) for a Sky-Watcher EQ5, HEQ5 or EQ6 tripod: measure your tripod first;
   - [Vixen clamp](options.md#vixen-option): buy its saddle first and measure it;
   - [nut and pin made at home](options.md#nut-pb-b08-and-pin-pb-b07-from-bar-without-a-lathe), without a lathe: it saves about 30 EUR.
3. A second person should read the nine drawings.
4. **Order one set, not five.** Build and test it first: a mistake would be in every set.

## 1. Machining

9 models, 9 pieces. [Download the zip](downloads/HEMY-Polar-Base_NOT-TESTED_1-machining.zip?raw=true)

### Machined parts

1. Download the zip and unpack it: nine STEP files and nine PDF drawings. A part and its drawing have the same name.
2. Upload the files, not the zip, one piece of each part, **each with its PDF drawing**. JLCCNC takes 10 files at a time: do it in two rounds. An order without the drawings gives parts without threads and without fits.
3. **Change the default options of the web shop for each part:** the material of the table, finish **as machined**, and *Threads* on *Yes*.
4. Paste the [text for the shop](#what-to-tell-the-machining-shop) into the remark of each part. Wait for its answer about the fits before it starts.

<!-- zip: 1-machining -->
| | Ref | Qty | Part | Material | Stock, mm | Text for the shop | Files |
|---|---|---|---|---|---|---|---|
| <img src="pictures/parts/PB-B01.png" width="110" alt="Tripod plate"> | PB-B01 | 1 | Tripod plate | 6061-T6 | 132 × 155 × 15 | 8 threads, one of them 3/8"-16 UNC. Post 20 h6 | [STEP](step/PB-B01%20Tripod%20plate.step?raw=true), [drawing](drawings/PB-B01%20Tripod%20plate.pdf) |
| <img src="pictures/parts/PB-B02.png" width="110" alt="Azimuth plate"> | PB-B02 | 1 | Azimuth plate | 6061-T6 | 111 × 156 × 12 | 5 threads. Bore 32 H7 | [STEP](step/PB-B02%20Azimuth%20plate.step?raw=true), [drawing](drawings/PB-B02%20Azimuth%20plate.pdf) |
| <img src="pictures/parts/PB-B03E.png" width="110" alt="Cheek east"> | PB-B03E | 1 | Cheek east | 6061-T6 | 131.5 × 77 × 15 | 6 threads. Bore 18 H7 | [STEP](step/PB-B03E%20Cheek%20east.step?raw=true), [drawing](drawings/PB-B03E%20Cheek%20east.pdf) |
| <img src="pictures/parts/PB-B03W.png" width="110" alt="Cheek west"> | PB-B03W | 1 | Cheek west | 6061-T6 | 149 × 56 × 15 | 10 threads. Bore 18 H7 | [STEP](step/PB-B03W%20Cheek%20west.step?raw=true), [drawing](drawings/PB-B03W%20Cheek%20west.pdf) |
| <img src="pictures/parts/PB-B04.png" width="110" alt="Cradle"> | PB-B04 | 1 | Cradle | 6061-T6 | one block, 80 × 121 × 44.6 | 5 threads. Bore 14 H7. The drawing has 2 pages | [STEP](step/PB-B04%20Cradle.step?raw=true), [drawing](drawings/PB-B04%20Cradle.pdf) |
| <img src="pictures/parts/PB-B05.png" width="110" alt="Yoke"> | PB-B05 | 1 | Yoke | 6061-T6 | 78.6 × 42 × 12 | 2 threads. Bore 12 H7 | [STEP](step/PB-B05%20Yoke.step?raw=true), [drawing](drawings/PB-B05%20Yoke.pdf) |
| <img src="pictures/parts/PB-B06.png" width="110" alt="Altitude hub"> | PB-B06 | 1 | Altitude hub, with saw cuts | Brass H59, or CuZn39Pb3 | 26 mm bar, 54 long | 2 threads, one of them outside: M12 × 1. Two saw cuts. Seat 12 h6 | [STEP](step/PB-B06%20Altitude%20hub%20with%20saw%20cuts.step?raw=true), [drawing](drawings/PB-B06%20Altitude%20hub%20with%20saw%20cuts.pdf) |
| <img src="pictures/parts/PB-B07.png" width="110" alt="Cross pin"> | PB-B07 | 1 | Cross pin | Brass H59, or CuZn39Pb3 | 14 mm bar, 27.5 long | 1 thread. Outside 14 f7 | [STEP](step/PB-B07%20Cross%20pin.step?raw=true), [drawing](drawings/PB-B07%20Cross%20pin.pdf) |
| <img src="pictures/parts/PB-B08.png" width="110" alt="Azimuth cross nut"> | PB-B08 | 1 | Azimuth cross nut, with slit | Brass H59, or CuZn39Pb3 | 22 mm bar, 20.3 long | 3 threads. One slit, with its pinch screw | [STEP](step/PB-B08%20Azimuth%20cross%20nut%20with%20slit.step?raw=true), [drawing](drawings/PB-B08%20Azimuth%20cross%20nut%20with%20slit.pdf) |

The hub PB-B06 and the nut PB-B08 come **finished**, with their cuts. Nothing is then left to saw on them.

**Only if the finished hub or nut costs too much,** order the plain one in its place, never both. You then [make the cuts at home](build.md#work-at-home), in steps 2 and 3.

They are not in the zip:

<!-- links: 1-machining -->
| | Ref | Qty | Part | Material | Stock, mm | Text for the shop | Files |
|---|---|---|---|---|---|---|---|
| <img src="pictures/parts/PB-B06.png" width="110" alt="Altitude hub"> | PB-B06 | 1 | Altitude hub, plain | Brass H59, or CuZn39Pb3 | 26 mm bar, 54 long | 2 threads. No saw cuts: the customer makes them | [STEP](step/PB-B06%20Altitude%20hub%20plain.step?raw=true), [drawing](drawings/PB-B06%20Altitude%20hub%20plain.pdf) |
| <img src="pictures/parts/PB-B08.png" width="110" alt="Azimuth cross nut"> | PB-B08 | 1 | Azimuth cross nut, plain | Brass H59, or CuZn39Pb3 | 22 mm bar, 20.3 long | 2 threads. No slit: the customer makes it | [STEP](step/PB-B08%20Azimuth%20cross%20nut%20plain.step?raw=true), [drawing](drawings/PB-B08%20Azimuth%20cross%20nut%20plain.pdf) |

### What to tell the machining shop

<!-- text: 1-machining -->
```text
Prototype, 1 piece. Please follow the PDF drawing for the threads, depths, fits, flat faces and roughness: the STEP file shows threads as plain holes. If they differ, please ask.
Material: PB-B01 to PB-B05 in aluminium 6061-T6. PB-B06, PB-B07 and PB-B08 in brass H59 (or CuZn39Pb3).
Finish: as machined. No bead blasting, no anodising.
Please confirm: fits H7, h6 and f7; outside thread M12 x 1 on PB-B06; thread 3/8"-16 UNC in PB-B01.
```

Why this text:

- A STEP file does not say which holes are threaded. In these files, all the threads are plain holes or plain cylinders: 42, or 41 with the plain nut. JLCCNC writes that it reads threads, tolerances and roughness only on a 2D drawing.
- On 24 December 2026, the web shop of JLCCNC put all nine parts in 6061, bead blasted and anodised. This is wrong for this base.
- If you do anodise, all bores and sliding faces must stay bare. We found no JLCCNC page that offers this masking.
- H59 is the only brass on the JLCCNC list.
- The shop publishes ± 0.02 mm, and the fits H7, h6 and f7 are tighter.
- **If the shop refuses the tight fits,** ask for the bores slightly small and ream them at home (12, 14 and 18 mm, H7). The 12 mm seat of PB-B06 is also good between 11.94 and 11.98 mm. A 32 mm reamer is rare: insist on this bore, in PB-B02. PB-B06 and PB-B07 must then be made to fit the real bores.

### When the parts arrive

Count nine parts. Then try these fits, by hand and dry: bearing in PB-B02, bushes in the cheeks, hub in the yoke, pin in the cradle, lock nut on the hub.

## 2. Printing

7 models, 7 pieces. Download the [STL files](downloads/HEMY-Polar-Base_NOT-TESTED_2-printing_STL.zip?raw=true), for your own printer or for a service that prints with filament. They lie the right way for the print. The [STEP files](downloads/HEMY-Polar-Base_NOT-TESTED_2-printing_STEP.zip?raw=true) do not: they are for nylon powder, which has no print direction.

### Printed parts

PETG or ASA, 5 walls. "As the file lies" speaks of the STL file. No layer height and no infill are given. In the picture, *(kit)* means: for the motors, not on this page.

Motors one day? [Test the belt teeth](#motors-one-day-test-the-belt-teeth-first) before you print PB-P01.

<img src="pictures/printed-parts.png" width="640" alt="All printed parts with their numbers, lying as they are printed">

<!-- zip: 2-printing -->
| | Ref | Qty | Part | Material | Size, mm | How to print | Files |
|---|---|---|---|---|---|---|---|
| <img src="pictures/parts/PB-P01.png" width="110" alt="Altitude wheel"> | PB-P01 | 1 | Altitude wheel | PETG or ASA | 56.8 × 56.8 × 16.5 | 90 belt teeth. **Teeth down.** Support inside only. Print it well: it is hard to change later | [STL](stl/PB-P01%20Altitude%20wheel.stl?raw=true), [STEP](step/PB-P01%20Altitude%20wheel.step?raw=true) |
| <img src="pictures/parts/PB-P02.png" width="110" alt="Azimuth wheel"> | PB-P02 | 1 | Azimuth wheel | PETG or ASA | 40.8 × 40.8 × 12.8 | As the file lies | [STL](stl/PB-P02%20Azimuth%20wheel.stl?raw=true), [STEP](step/PB-P02%20Azimuth%20wheel.step?raw=true) |
| <img src="pictures/parts/PB-P03.png" width="110" alt="Brake flag"> | PB-P03 | 1 | Brake flag | PETG or ASA | 38.5 × 32.3 × 6.5 | **Red.** Arrow and stop arm on the arc brake | [STL](stl/PB-P03%20Brake%20flag.stl?raw=true), [STEP](step/PB-P03%20Brake%20flag.step?raw=true) |
| <img src="pictures/parts/PB-P07.png" width="110" alt="Azimuth cover"> | PB-P07 | 1 | Azimuth cover | PETG or ASA | 24.5 × 16.5 × 17.9 | Dust cover of the azimuth nut | [STL](stl/PB-P07%20Azimuth%20cover.stl?raw=true), [STEP](step/PB-P07%20Azimuth%20cover.step?raw=true) |
| <img src="pictures/parts/PB-P10.png" width="110" alt="Latitude scale"> | PB-P10 | 1 | Latitude scale | PETG or ASA | 15.0 × 39.7 × 1.6 | A plain plate, without figures: you glue the paper scale on it | [STL](stl/PB-P10%20Latitude%20scale.stl?raw=true), [STEP](step/PB-P10%20Latitude%20scale.step?raw=true) |
| <img src="pictures/parts/PB-P11.png" width="110" alt="Latitude pointer"> | PB-P11 | 1 | Latitude pointer | PETG or ASA | 34.0 × 22.4 × 9.7 | With the motors, PB-P18 replaces it. Keep it | [STL](stl/PB-P11%20Latitude%20pointer.stl?raw=true), [STEP](step/PB-P11%20Latitude%20pointer.step?raw=true) |
| <img src="pictures/parts/PB-P12.png" width="110" alt="Centring rings"> | PB-P12 | 1 | Centring rings | PETG or ASA | 56.1 × 43.3 × 2.8, the set | One file, 11 rings: 5 small, 4 thin, 2 large | [STL](stl/PB-P12%20Centring%20rings.stl?raw=true), [STEP](step/PB-P12%20Centring%20rings.step?raw=true) |

### Your printer, or a service?

**Your own printer is the simplest.** Another good way: a service that prints PETG or ASA with filament, without a smallest size.

At JLC3DP there is no PETG, and [small parts are refused in ASA](../../mount/order/2-printing.md#at-jlc3dp) (read in December 2026):

| Parts by hand | At JLC3DP |
|---|---|
| PB-P01, PB-P02 | ASA. For motors one day, print PB-P01 yourself: a service gives ± 0.3 mm, and its belt teeth need better |
| PB-P03, PB-P07, PB-P11 | refused in ASA. Nylon is accepted, but nobody has checked these parts in nylon |
| PB-P12 | print it yourself: one file with 11 loose rings, and a service wants one part in each file |
| PB-P10 | refused in ASA and in nylon: 1.6 mm thick. Print it yourself, or cut it from a plastic sheet of 1.6 mm: the paper scale has the same outline |

### Two sheets for a paper printer

<!-- links: 2-printing -->
| Ref | Qty | Part | Material | What to do | Files |
|---|---|---|---|---|---|
| PB-P10 | 1 | Latitude scale on paper | paper | Print at 100 %. Cut it out and glue it on the printed plate PB-P10 | [PDF](pictures/latitude-scale.pdf) |
| PB-H03 | 1 | Sliding sheet, cutting pattern | paper | Print at 100 %. It is the pattern to cut the PTFE sheet PB-H03 | [PDF](pictures/sliding-sheet.pdf) |

The parts of the [motors](motors/order.md#printing) have their own page and their own zips.

Text for a printing service:

<!-- text: 2-printing -->
```text
One piece of each STL file, printed as it lies. PETG or ASA, 5 walls.
PB-P01: teeth down, support inside only. PB-P03: red.
```

### Motors one day? Test the belt teeth first

By hand, nothing uses the belt teeth of PB-P01. But this wheel is hard to change later. So if you may want motors one day, buy the belt of 200 mm ([PB-K04](motors/order.md#shops)) and do this test **before you print PB-P01**:

1. Print a piece of 60° of the wheel. There is no file for this piece: cut the wheel in your slicer.
2. Try the belt on it. Set the horizontal correction of your printer until the belt sits down fully.

The grooves are only 0.02 to 0.04 mm wider on each side than a belt tooth, and a printer is good to about 0.1 mm. Printed belt teeth have not been tested.

## 4. Shops

### Bought parts, by hand

Search for the exact size: no shop link is known. Where a shop is named, we saw the part there in December 2026, on its page or in a search result. Stock and prices change. "Standard" means that any screw or bearing shop has it. Prices are estimates in EUR with French VAT, for the pieces used or the smallest pack.

**For a disc spring, check three figures:** outside, inside and thickness.

**123roulement: bearings and bushes**

| Ref | Buy | Part, exact size | Where it goes | Standard | EUR |
|---|---|---|---|---|---|
| PB-H02 | 1 | Ball bearing 6804-2RS, 20 × 32 × 7 | Centre of the azimuth ring | yes | 3.4 |
| PB-H04 | 2 | Sliding washer 12 × 24 × 1.5, steel with a PTFE-bronze layer on **one** side | Arc brake | - | 35.3 for all PB-H04 |
| PB-H04 | 4 | Flanged bush of the same material, bore 8, tube 10, **flange 15 × 1**: PAF08075 or PAF08055. The tube is sawn off at home | Azimuth ring | - | included |
| PB-H09 | 2 | Needle thrust bearing AXK1226 | Hub, both sides of the yoke | yes | 7.8 for all PB-H09 |
| PB-H09 | 4 | Washer AS1226 for them | Hub | yes | included |
| PB-H11 | 2 | Inner ring IR 12 × 16 × 20 | Pivots | - | 15.2 for all PB-H11 |
| PB-H14 | 2 | PTFE-lined bush 16 × 18 × 10 (PAP1610) | Cheeks | - | 5.5 for all PB-H14 |
| PB-H14 | 1 | PTFE-lined bush 6 × 8 × 10 (seen as PAP0608). **Check that it is 10 mm long:** by the logic of this name, it could be 8 mm | Azimuth screw, in PB-B02 | - | included |
| PB-H18 | 1 | Bearing lock nut KM1, M12 × 1 | Springs of the hub | yes | 2.6 |

**Bricovis: springs, shims and special screws**

| Ref | Buy | Part, exact size | Where it goes | Standard | EUR |
|---|---|---|---|---|---|
| PB-H01 | 1 | Tap 3/8"-16 UNC | Centre thread of PB-B01. **Not needed if the shop cuts this thread** | - | 15 |
| PB-H05 | 10 | Disc spring DIN 2093, 16 × 8.2 × 0.9 | Ring 8, azimuth nut 2 | yes | 2.2 |
| PB-H06 | 2 | Disc spring DIN 2093, 12.5 × 6.2 × 0.7 | Azimuth screw | yes | 0.4 |
| PB-H07 | 4 | Disc spring DIN 2093, 25 × 12.2 × 1.5 | Hub 2, arc brake 2 | yes | 1 |
| PB-H08 | 4 | Disc spring DIN 2093, 31.5 × 16.3 × 1.25 | Pivots, two each side | yes | 1.3 |
| PB-H11 | 2 | Low head screw DIN 7984, M12x35 | Pivots | - | included |
| PB-H13 | 4 | Shim DIN 988, 16 × 22 × 0.5 | Pivots | - | 3 for all PB-H13 |
| PB-H13 | 4 | Shim DIN 988, 16 × 22 × 0.1 | Pivots | - | included |
| PB-H13 | 2 | Shim DIN 988, 12 × 18 × 0.5 | Arc brake | - | included |
| PB-H13 | 8 | Shim DIN 988, 12 × 18 × 0.1 | Arc brake | - | included |
| PB-H15 | 2 | Cone-point set screw ISO 4027, M8x25 | Yoke | yes | 0.9 for all PB-H15 |
| PB-H15 | 2 | Nut DIN 934 M8 | Yoke | yes | included |
| PB-H16 | 2 | Hexagon screw ISO 4017, class 8.8, thread to the head, M6x100 | Altitude screw, and azimuth screw (cut to 90) | yes | 1.4 |
| PB-H22 | 5 | Low head screw DIN 7984, class 8.8, M6x20 | Ring 4, azimuth nut 1 (cut to 12) | yes | 3 for all PB-H22 |

**Amazon**

| Ref | Buy | Part, exact size | Where it goes | EUR |
|---|---|---|---|---|
| PB-H03 | 1 | PTFE sheet 0.5 mm, plain, **no glue**, 150 × 150 mm or more | Between PB-B01 and PB-B02 | 12 |
| PB-H10 | 2 | Ball thrust bearing F6-14M, 6 × 14 × 5. Sold in tens. One page had only one left | Azimuth screw | 13.8 |
| PB-H19 | 1 | Clamp collar 10 × 24 × 9, steel, one piece, screw M3. Sold in twos | Top of the hub | 13.9 |

**Two parts elsewhere**

| Ref | Buy | Part, exact size | Where it goes | EUR |
|---|---|---|---|---|
| PB-H04 | 4 | Sliding washer 20 × 36 × 1.5, steel with a PTFE-bronze layer on **one** side. Seen at Klium | Pivots, two each side | included |
| PB-H11 | 1 | Shoulder screw ISO 7379, 12 × 20, thread **M10** pitch 1.5, **6 mm key**. Seen at Vis-Express, or ask. **One shop page shows key 8 and pitch 1.75 for it: that is the next size** | Arc brake | included |

**Any screw shop: standard parts**

| Ref | Buy | Part, exact size | Where it goes | EUR |
|---|---|---|---|---|
| PB-H12 | 2 | Steel washer DIN 125 M18, 19 × 34 × 3 | Pivots | 2.3 for all PB-H12 |
| PB-H12 | 3 | Steel washer DIN 125 M12 | Pivots 2, arc brake 1 | included |
| PB-H12 | 4 | Steel washer DIN 125 M8, 16 × 8.4 × 1.6 | Azimuth ring, under the flanges PB-H04 | included |
| PB-H12 | 7 | Steel washer DIN 125 M6 | Ring 4, azimuth screw 3 | included |
| PB-H12 | 1 | Large steel washer DIN 9021 M6, 18 × 1.6 | Azimuth nut | included |
| PB-H17 | 3 | Nut M6 DIN 934 | Wheel PB-P02 1, two as a tool | 0.5 for all PB-H17 |
| PB-H17 | 1 | Thin nut M6 ISO 4035 | Azimuth screw | included |
| PB-H17 | 3 | Nut M4 | Wheel PB-P01 | included |
| PB-H20 | 3 | Dowel pin ISO 8734, 4 × 8 | Centre the mount on PB-B04 | 0.5 |
| PB-H21 | 5 | Set screw M4x6 | Wheel PB-P01 (3), cross pin PB-B07 (2) | 0.5 |
| PB-H22 | 10 | Socket screw ISO 4762, class 8.8, M6x16 | Feet of the cheeks | included |
| PB-H23 | 7 | Socket screw ISO 4762, **class 8.8**, M5x16 | Mount 6, cable clip 1 (cut to 10) | 1.6 for all PB-H23 |
| PB-H23 | 2 | Socket screw ISO 4762, class 8.8, M4x16 | Clamps of the bushes | included |
| PB-H23 | 1 | Socket screw ISO 4762, class 8.8, M3x16 (cut to 10) | Pinch screw of the azimuth nut | included |
| PB-H25 | - | Filament (110 g), medium thread lock, grease, cable clip, double tape. You also need a drop of glue and 6 mm of copper wire, about 3 mm thick | - | 17 |

**Sum: 190 EUR,** with 30 EUR for the shipping of four small orders (assumed).

**Not in the sum:**

- three M6 screws for your tripod. Their length depends on it: [9 to 15 mm of thread](build.md#fix-it-on-the-tripod) must go into PB-B01;
- for the friction test: two M5x30 screws with nuts, six M5 washers, and the steel bar of the list of [tools](build.md#tools);
- for the [load test](build.md#load-test): a strong plate or bar with holes for M5, six M5 screws with nuts (their length depends on the plate), three M5 washers for each screw, and a load of 1.5 times the weight of your telescope;
- one M3 nut, which helps you to cut the M3x16.

**Next:** [Build the Polar Base](build.md).
