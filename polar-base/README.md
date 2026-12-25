# Polar Base – alt/az base for polar alignment

*[En français](README.fr.md) · [All kits](../kits/README.md)*

This base goes between the tripod and the mount. It tilts and turns the whole mount, so that you can point the RA axis at the celestial pole. You turn it by hand, with one wheel per axis. You can add two motors later, without changing any metal part.

<img src="pictures/overview-hand.png" width="820" alt="The base by hand, seen from the south-east, with the number of each main part">

> [!IMPORTANT]
> **Designed and calculated, never built or tested.** This base carries the whole mount and your telescope, above people and equipment. Before anybody makes it or uses it, a qualified person must check the load-bearing design, the drawings and your work.

> [!WARNING]
> **This base does not raise the payload of the mount.** Carry **10.7 kg at most at 48° of latitude, 9.8 kg at 43°**, until your own mount has passed the [brake test](../mount/assembly.md#step-18-test-the-brake-without-a-telescope). Further south it is less: **8.7 kg at 35°, 8.2 kg at 30°, 7.5 kg at 20°**, because the brake of the RA axis has to hold more. Above this weight the telescope can swing down when the power is cut. The figures up to 15 kg on this page are for the base alone.

> [!CAUTION]
> **A light tripod can tip over with the telescope on.** This mount has no counterweight, so the telescope hangs to one side. Do the [tipping check](#tipping-check) before the first night, and after each change of tripod or telescope.

**On this page:** [what it is](#what-it-is-and-what-it-is-not) · [will it fit](#will-it-fit) · [price](#price) · [parts](#parts) · [order the metal](#what-to-tell-the-machining-shop) · [work at home](#work-at-home) · [assembly](#assembly) · [friction test](#measure-the-friction) · [first checks](#first-checks-without-a-telescope) · [tripod](#fix-it-on-the-tripod) · [mount](#fit-the-mount) · [polar alignment](#polar-alignment-by-hand) · [motor kit](#motor-kit) · [care](#care) · [weak points](#limits-and-known-weak-points)

## What it is, and what it is not

- **It is** a wedge with two fine screws. Friction under springs holds the aim all the time, also while you turn the wheels.
- **It is not** a way to carry more weight. It is not cheap. It is not finished: nobody has made one.
- **The firmware of its motors has never run on a real board.** It was only tried in a simulator. End switches are meant to stop the motors before the metal, but nobody has tried them. By hand the base works alone.

| Main figures, calculated | |
|---|---|
| Latitude | 20 to 65°, metal stops at 19.7 and 65.3°. With the motors, the end switches open at about 20.4 and 64.7° |
| Azimuth | ± 8°, metal stops at ± 8.29°. With the motors, the end switches open at about −7.6 and +7.8° |
| One turn of a wheel | about 39 arcmin (altitude 37.5 to 44.7, azimuth 38.4 to 39.3) |
| One finger groove of a wheel | about 2 arcmin. One dot, every 5 grooves: about 10 arcmin |
| Torque on the altitude wheel, 9.5 kg telescope, 48°, gust of 30 km/h | 0.54 N·m, or 0.46 N·m with the arc brake open |
| Load on the base | light brake setting up to 10 kg, heavy setting 10 to 15 kg. **15 kg only up to about 55° of latitude, about 14 kg at 65°** |
| Height, tripod to the underside of the mount flange, at 48° | 110 mm in the middle of the flange |
| Weight | 2.7 kg by hand, 3.3 kg with the motor kit, without cables and controller |
| Metal parts to order | 9: five plates, one block, three small brass parts |

| What is not reached | Goal | Result, calculated |
|---|---|---|
| Lost motion when you change direction, azimuth | 1.5 arcmin | **1.9 to 2.3 arcmin** at an assumed friction of 0.06 |
| Same, altitude at 43° of latitude, arc brake open | 1.5 arcmin | **1.8 arcmin** (2.3 at 20°). Closed: 2.1 (light setting) or 2.8 (heavy); at 20° with the heavy setting, 3.5 |
| 15 kg at every latitude | 1 arcmin of slow slip in a night at most | 1.12 arcmin at 65°: so 15 kg stops at about 55° |
| Torque on the altitude wheel, 15 kg, worst case, gust | 0.80 N·m | 0.81 N·m |
| Stiffness east-west, brakes closed | 2.1 × 10⁵ N·m/rad | 2.0 to 2.1 × 10⁵ at 20°, a little more above. Real joints are probably about 20 % softer (assumption) |
| Price by hand, without shipping | 250 to 300 EUR | **about 546 EUR**. Paid, with shipping: about 630 EUR |
| Motor firmware | – | [written](firmware/README.md), only simulated |
| End switches of the motor kit | – | designed and calculated, **never tried** |

**What is lost motion?** When you reverse a wheel, the telescope first stays still. The friction that holds the aim has to bend the metal the other way first. It is not play. **A belt or a motor does not remove it.** But it does no harm if you always come to the target **from the same side**: then the metal is always bent the same way when you stop.

## Will it fit

| Your equipment | Does it fit? |
|---|---|
| Tripod with three M6 holes or slots on a 60 mm circle (30 mm from the centre), such as the one for the HEMY v1 base or the ZWO AM5 type | Yes: three M6 and the 3/8" centre screw |
| Tripod with only a 3/8"-16 centre screw | Yes, with a light telescope and the screw tightened **with a key**. Not enough alone at 15 kg |
| Sky-Watcher EQ5, HEQ5 or EQ6 tripod | Yes, with the [adapter](options.md#adapter-for-sky-watcher-tripods). EQ8 and EQ6 "Wave" are not covered |
| Tripod head wider than 60 mm from its centre, toward the south-west | Check first: the azimuth wheel hangs there, only **3.5 mm** above the tripod plane |
| The same toward the south-east, with the motor kit | Check it too: the switch AZ+ turns there, 78 to 100 mm from the centre. Its lowest screws are only **1.7 mm** above the tripod plane |
| Latitude below 20° or above 65° | No |
| Southern hemisphere | On this page, "north" means "toward the pole". Point the base at the south pole: east and west then change places. Not studied in detail |
| HEMY with the v2.0 flange | Yes, bolted straight on |
| HEMY with the [new flange](../kits/power/README.md) | Yes. Its power cable cannot go straight down: lead it round the north-west side |
| You want a Vixen dovetail, to take the mount off quickly | Possible with the [Vixen option](options.md#vixen-option), **10 kg of equipment at most**. Bolted on is stiffer, lower and free |

The mount sits on the base by its flange. The Vixen plate of the v2.0 mount is not used: keep it.

## Price

Every figure is an **estimate in EUR, tax and shipping included**. Two real JLCCNC baskets help, both of 24 December 2026, neither ordered:

- **This version:** the nine metal parts, one of each, in the right materials, were **300.53 EUR before tax and shipping**. With the shipping and tax of the other basket, that is about 420 to 455 EUR paid.
- The version before this one: 441 EUR to pay, all in, for one set. 315 per set for five.

The shop may ask for more after it has read the threads and the tight fits on the drawings. The range shows how wrong the estimate can be.

| Paid, per set | One set | Range | Five sets together |
|---|---|---|---|
| Nine machined parts | 440 | 420 to 500 | 316 |
| Bought and printed parts, by hand | 190 | 150 to 285 | 110 |
| **Base by hand** | **about 630** | 570 to 785 | **about 430** |
| Motor kit with its controller and end switches | 177 | 120 to 335 | 140 |
| **Base with motors** | **about 810** | 690 to 1120 | **about 570** |

Not in the price: tools that you do not have, the 12 V source, the tripod, a spare belt, the tripod adapter (about 86 EUR), the Vixen option (about 116 EUR). The only real saving is a group order. **But build and test one first:** a mistake would be in every set.

## Parts

<img src="pictures/exploded.png" width="900" alt="Exploded view of the base by hand, with the numbers of the parts list">

B = machined, P = printed, H = bought for the version by hand, K = bought for the motor kit. The pictures use the same numbers.

### Machined parts

Nine pieces. Order one of each. **Finish: as machined.** Send the STEP file **and** the drawing.

| No. | Part | Material, size of the stock | Files |
|---|---|---|---|
| B01 | Tripod plate | 6061-T6, 132 × 155 × 15 mm | [STEP](step/HEMY%20Polar%20Base%20-%20Tripod%20plate.step) · [drawing](drawings/HEMY%20Polar%20Base%20-%20Tripod%20plate.pdf) |
| B02 | Azimuth plate | 6061-T6, 111 × 156 × 12 mm | [STEP](step/HEMY%20Polar%20Base%20-%20Azimuth%20plate.step) · [drawing](drawings/HEMY%20Polar%20Base%20-%20Azimuth%20plate.pdf) |
| B03E | East cheek | 6061-T6, 131.5 × 77 × 15 mm | [STEP](step/HEMY%20Polar%20Base%20-%20Cheek%20east.step) · [drawing](drawings/HEMY%20Polar%20Base%20-%20Cheek%20east.pdf) |
| B03W | West cheek | 6061-T6, 149 × 56 × 15 mm | [STEP](step/HEMY%20Polar%20Base%20-%20Cheek%20west.step) · [drawing](drawings/HEMY%20Polar%20Base%20-%20Cheek%20west.pdf) |
| B04 | Cradle | 6061-T6, one block of 80 × 121 × 44.6 mm | [STEP](step/HEMY%20Polar%20Base%20-%20Cradle.step) · [drawing](drawings/HEMY%20Polar%20Base%20-%20Cradle.pdf) |
| B05 | Yoke | 6061-T6, 78.6 × 42 × 12 mm | [STEP](step/HEMY%20Polar%20Base%20-%20Yoke.step) · [drawing](drawings/HEMY%20Polar%20Base%20-%20Yoke.pdf) |
| B06 | Altitude hub | brass H59 or CuZn39Pb3, 26 mm bar, 54 mm long | plain, saw cuts at home: [STEP](step/HEMY%20Polar%20Base%20-%20Altitude%20hub.step) · [drawing](drawings/HEMY%20Polar%20Base%20-%20Altitude%20hub.pdf)<br>finished: [STEP](step/HEMY%20Polar%20Base%20-%20Altitude%20hub%20%28with%20saw%20cuts%29.step) · [drawing](drawings/HEMY%20Polar%20Base%20-%20Altitude%20hub%20%28with%20saw%20cuts%29.pdf) |
| B07 | Cross pin | same brass, 14 mm bar, 27.5 mm long | [STEP](step/HEMY%20Polar%20Base%20-%20Cross%20pin.step) · [drawing](drawings/HEMY%20Polar%20Base%20-%20Cross%20pin.pdf) |
| B08 | Azimuth cross nut | same brass, 22 mm bar, 20.3 mm long | plain, slit at home: [STEP](step/HEMY%20Polar%20Base%20-%20Azimuth%20cross%20nut.step) · [drawing](drawings/HEMY%20Polar%20Base%20-%20Azimuth%20cross%20nut.pdf)<br>finished: [STEP](step/HEMY%20Polar%20Base%20-%20Azimuth%20cross%20nut%20%28with%20slit%29.step) · [drawing](drawings/HEMY%20Polar%20Base%20-%20Azimuth%20cross%20nut%20%28with%20slit%29.pdf) |

The [whole base by hand](step/HEMY%20Polar%20Base%20-%20Assembly%2048%20deg,%20by%20hand.step) and [with the motor kit](step/HEMY%20Polar%20Base%20-%20Assembly%2048%20deg,%20with%20motor%20kit.step) are also there. The [CAD source](cad/README.md) has every dimension.

### Printed parts

PETG or ASA, 5 walls. All files are in [polar-base/stl](stl) and lie the right way for the print.

<img src="pictures/printed-parts.png" width="820" alt="All printed parts with their numbers, lying as they are printed">

P10 is a plain plate. The figures are on a paper scale that you glue on it: see the table.

| No. | Part | For | Notes |
|---|---|---|---|
| P01 | Altitude wheel, 90 belt teeth | by hand and kit | **Teeth down.** Support inside only. Print it well: it is hard to change later |
| P02 | Azimuth wheel | by hand and kit | |
| P03 | Brake flag, red | by hand | Arrow and stop arm on the arc brake |
| P04 | Azimuth pulley, 48 belt teeth | kit | |
| P05, P06 | Belt covers, azimuth and altitude | kit | P05 also carries the altitude switch |
| P07 | Dust cover of the azimuth nut | by hand | |
| P08 | Tension hook | kit, tool | For the luggage scale |
| P10 | Latitude scale | by hand | The STL is a plain plate. Glue the [paper scale](pictures/latitude-scale.pdf) on it, printed at 100 % |
| P11 | Pointer | by hand | With the kit, P18 replaces it. Keep it |
| P12 | Set of centring rings | by hand | 11 rings: 5 small, 4 thin, 2 large |
| P13, P14 | Box and lid of the controller | kit | See the [controller guide](controller.md) |
| P15 | Azimuth switch block | kit | South face down, as in the file. No support |
| P16, P17 | Nut bar and pressure pad of P15 | kit | P16: nut pockets up |
| P18 | Switch cam with latitude pointer | kit | Outer face down |

**Before you print P05, P15, P16 and P18, measure one real switch K09** with the caliper. Two of its sizes, the hinge of the lever and the height of the lever sheet, are not in the data sheet: we read them off its picture. "High" means above the middle of the two holes, toward the lever. "Along" means from the middle of the hole nearer the hinge.

| Size of the switch | In our parts | Still good |
|---|---|---|
| Middle to middle of the two holes | 9.5 mm | ± 0.2 mm (estimate) |
| Body, length × thickness | 19.8 × 6.4 mm | ± 0.2 mm (estimate) |
| Middle of the roller, along the body | 14.5 mm | ± 0.5 mm |
| Diameter of the roller | 4.8 mm | ± 0.4 mm |
| Top of the roller when the contact clicks | 14.5 mm high | 13.7 to 15.3 mm |
| Outer side of the lever sheet, when it lies parallel to the body | 8.5 mm high | 8.3 to 8.6 mm |
| Hinge of the lever | 3.3 mm behind the hole, 5.95 mm high | ± 1 mm |

The last column is calculated with one wrong size at a time. If a size of yours is outside, change it at the top of [`end_switches.py`](cad/end_switches.py) and export the parts again. If you cannot do that, open an [issue](https://github.com/polvinc/HEMY/issues) with your sizes before you print.

**Before you print P01 and P04, print a piece of 60° of the wheel and try the belt.** The grooves are only 0.02 to 0.04 mm wider on each side than a belt tooth, and a printer is good to about 0.1 mm. Set the horizontal correction of your printer until the belt sits down fully. Printed belt teeth have not been tested.

### Bought parts, by hand

Prices are estimates in EUR with French VAT, for the pieces used or the smallest pack. "Seen at" means that a shop page or a search result showed this part in December 2026: stock and prices change. "Standard" means that any screw or bearing shop has it.

| No. | Part, exact size | Qty | Where it goes | Seen at | EUR |
|---|---|---|---|---|---|
| H01 | Tap 3/8"-16 UNC | 1 | Centre thread of B01. **Not needed if the shop cuts this thread** | Bricovis | 15 |
| H02 | Ball bearing 6804-2RS, 20 × 32 × 7 | 1 | Centre of the azimuth ring | 123roulement, standard | 3.4 |
| H03 | PTFE sheet 0.5 mm, plain, **no glue**, 150 × 150 mm or more | 1 | Between B01 and B02 | Amazon | 12 |
| H04 | Sliding washers, steel with a PTFE-bronze layer on **one** side: | | | | 35.3 for all |
| | 20 × 36 × 1.5 | 4 | Pivots, two each side | Klium | |
| | 12 × 24 × 1.5 | 2 | Arc brake | 123roulement | |
| | Flanged bush, bore 8, tube 10, **flange 15 × 1**: PAF08075 or PAF08055. The tube is sawn off at home | 4 | Azimuth ring | 123roulement | |
| H05 | Disc spring DIN 2093, 16 × 8.2 × 0.9 | 10 | Ring 8, azimuth nut 2 | Bricovis, standard | 2.2 |
| H06 | Disc spring DIN 2093, 12.5 × 6.2 × 0.7 | 2 | Azimuth screw | Bricovis, standard | 0.4 |
| H07 | Disc spring DIN 2093, 25 × 12.2 × 1.5 | 4 | Hub 2, arc brake 2 | Bricovis, standard | 1 |
| H08 | Disc spring DIN 2093, 31.5 × 16.3 × 1.25 | 4 | Pivots, two each side | Bricovis, standard | 1.3 |
| H09 | Needle thrust bearing AXK1226 (2) and washers AS1226 (4) | 6 | Hub, both sides of the yoke | 123roulement, standard | 7.8 |
| H10 | Ball thrust bearing F6-14M, 6 × 14 × 5 | 2 | Azimuth screw | Amazon, in tens. One page had only one left | 13.8 |
| H11 | Inner ring IR 12 × 16 × 20 | 2 | Pivots | 123roulement | 15.2 for all |
| | Low head screw DIN 7984, M12x35 | 2 | Pivots | Bricovis | |
| | Shoulder screw ISO 7379, 12 × 20, thread **M10** pitch 1.5, **6 mm key** | 1 | Arc brake | Vis-Express, or ask. **One shop page shows key 8 and pitch 1.75 for it: that is the next size** | |
| H12 | Steel washers DIN 125: M18, 19 × 34 × 3 | 2 | Pivots | standard | 2.3 for all |
| | DIN 125 M12 | 3 | Pivots 2, arc brake 1 | standard | |
| | DIN 125 M8, 16 × 8.4 × 1.6 | 4 | Azimuth ring, under the flanges H04 | standard | |
| | DIN 125 M6 | 7 | Ring 4, azimuth screw 3 | standard | |
| | DIN 9021 M6, 18 × 1.6 | 1 | Azimuth nut | standard | |
| H13 | Shims DIN 988: 16 × 22 × 0.5 (4) and × 0.1 (4) | 8 | Pivots | Bricovis | 3 for all |
| | 12 × 18 × 0.5 (2) and × 0.1 (8) | 10 | Arc brake | Bricovis | |
| H14 | PTFE-lined bushes 16 × 18 × 10 | 2 | Cheeks | 123roulement (PAP1610) | 5.5 for all |
| | 6 × 8 × 10 | 1 | Azimuth screw, in B02 | 123roulement (PAP0608) | |
| H15 | Cone-point set screw ISO 4027, M8x25 (2), nut DIN 934 M8 (2) | 4 | Yoke | Bricovis, standard | 0.9 |
| H16 | Hexagon screw ISO 4017, class 8.8, thread to the head, M6x100 | 2 | Altitude screw, and azimuth screw (cut to 90) | Bricovis, standard | 1.4 |
| H17 | Nut M6 DIN 934 (3), thin nut M6 ISO 4035 (1), nut M4 (3) | 7 | Wheel P02 and two as a tool; azimuth screw; wheel P01 | standard | 0.5 |
| H18 | Bearing lock nut KM1, M12 × 1 | 1 | Springs of the hub | 123roulement, standard | 2.6 |
| H19 | Clamp collar 10 × 24 × 9, steel, one piece, screw M3 | 1 | Top of the hub | Amazon, in twos | 13.9 |
| H20 | Dowel pin ISO 8734, 4 × 8 | 3 | Centre the mount on B04 | standard | 0.5 |
| H21 | Set screw M4x6 | 5 | Wheel P01 (3), cross pin B07 (2) | standard | 0.5 |
| H22 | Low head screw DIN 7984, class 8.8, M6x20 | 5 | Ring 4, azimuth nut 1 (cut to 12) | Bricovis, standard | 3 for all |
| | Socket screw ISO 4762, class 8.8, M6x16 | 10 | Feet of the cheeks | standard | |
| H23 | Socket screw ISO 4762, class 8.8: M5x16 | 7 | Mount 6, cable clip 1 (cut to 10) | standard | 1.6 for all |
| | M4x16 | 2 | Clamps of the bushes | standard | |
| | M3x16 (cut to 10) | 1 | Pinch screw of the azimuth nut | standard | |
| H25 | Filament (110 g), medium thread lock, grease, cable clip, double tape | – | You also need a drop of glue and 6 mm of copper wire, about 3 mm thick | standard | 17 |
| | Shipping of four small orders (assumed) | | | | 30 |
| | **Sum** | | | | **190** |

Not in the sum: three M6 screws for your tripod, two M5x30 screws with nuts and six M5 washers for the friction test, and one M3 nut that helps you to cut the M3x16.

### Bought parts, motor kit

| No. | Part, exact size | Qty | Where it goes | Seen at | EUR |
|---|---|---|---|---|---|
| K01 | Motor NEMA 17, 40 mm long, 0.40 N·m or more, **1.5 A** (1.7 A works, with less margin), shaft 5 × 24 mm with a flat | 2 | One per axis | steppermotor.fr, BerryBase | 28 |
| K02 | GT2 pulley, 20 teeth, bore 5 mm, for a belt 6 mm wide, 16 mm long, 18 mm outside, two set screws | 2 | On the motors | DHM, standard | 6.4 |
| K03 | Board FYSETC E4 with heat sinks, fan 40 × 10 mm | 1 | Controller box | search results only | 41 |
| K04 | Closed GT2 belt, 6 mm wide, **200 mm** (altitude) and **180 mm** (azimuth) | 1 + 1 | | DHM. The 180 mm one was in stock at one shop only: buy a spare | 7.1 |
| K05 | Screws M3x16 (4), M3x12 (1), M3x8 (3); small washers M3, 6 mm outside, ISO 7092 (4); set screws M3x6 (3) with nuts M3 (3) | – | Motors, covers, P04 | standard | 3 |
| K06 | 12 V lead with 3 A fuse, motor cable, GX12 plugs, switch, gland, USB cable, straps | – | | see the controller guide | 24.5 |
| K07 | Filament for P04 to P06, P08, P13 to P18 | – | | | 5.5 |
| K08 | Small parts of the controller box | – | | see the controller guide | 3.5 |
| K09 | End switch **Omron D2SW-3L2H**, roller lever, silver contacts (3). **Not a D2SW-01: its gold contacts take 0.1 A only.** Socket screws ISO 4762: M2x12 (5), M2x10 (2), nuts M2 (6); M3x12 (3), nuts M3 (3) | – | P05, P15, P18 | RS, TME: search results only | 22 |
| K10 | Car relay 12 V with socket, START button, GX12 plug with 2 pins, small plugs, diodes, resistor, resettable fuse, cable | – | Controller box, end switches | see the controller guide | 15 |
| | Shipping of two or three orders (assumed) | | | | 21 |
| | **Sum** | | | | **177** |

Without the end switches (K09, K10 and 1 EUR of filament) it would be 139 EUR. We advise against that. **Do not buy the board K03 before you know its version:** see [which board version](controller.md#before-you-buy-which-board-version). The box, the wiring and the settings are in the [controller guide](controller.md) too.

## What to tell the machining shop

A STEP file does not say which holes are threaded: in these files, all 41 threads are plain holes or plain cylinders. **An order without the drawings gives parts without threads and without fits.** JLCCNC writes that it reads threads, tolerances and roughness only on a 2D drawing.

Send this with the order:

- "One STEP file and one PDF drawing for each part. The drawing gives the threads, depths, fits, flat faces and roughness. If they differ, please ask."
- **Change the default options of the web shop for each part.** On 24 December 2026, JLCCNC put all nine parts in 6061, bead blasted and anodised. This is wrong for this base.
- "Finish: as machined. No anodising." If you do anodise, all bores and sliding faces must stay bare. We found no JLCCNC page that offers this masking.
- "B06, B07 and B08 in brass H59." It is the only brass on the JLCCNC list. CuZn39Pb3 is as good.
- "Please confirm before you start: fits H7, h6 and f7; outside thread M12 × 1 on B06; thread 3/8"-16 UNC in B01." The shop publishes ± 0.02 mm, and these fits are tighter.
- For B06 and B08, ask for the price both ways: plain, or finished with the cuts.

If the shop refuses the tight fits, ask for the bores slightly small and ream them at home (12, 14 and 18 mm, H7). The 12 mm seat of B06 is also good between 11.94 and 11.98 mm. A 32 mm reamer is rare: insist on this bore, in B02. B06 and B07 must then be made to fit the real bores.

Before the order, a second person should read the nine drawings. When the parts arrive, first try these fits, by hand and dry: bearing in B02, bushes in the cheeks, hub in the yoke, pin in the cradle, lock nut on the hub.

## Work at home

You need a vice with soft jaws, a drill stand and a file with a handle.

With a pillar drill, you can also [make the nut B08 and the pin B07 from bar](options.md#nut-b08-and-pin-b07-from-bar-without-a-lathe), without a lathe. This saves about 30 EUR. Decide it before you order.

> [!CAUTION]
> Wear safety glasses. Clamp every part, never hold it by hand under a drill. **No gloves, no loose sleeves and no long hair near a turning drill.** Brass grabs the drill: go in slowly, at low speed. Brass and aluminium chips cut: use a brush.

1. **Four ring washers from flanged bushes (H04).** No lathe and no drill needed. Hold the **tube** of the bush in soft jaws, with the flange just outside. Saw the tube off close to the flange. Lay the flange with its **grey sliding side down** on clean paper on a flat board. File until the file just touches the back of the flange all round: no rest of the tube may stay. Break the inner edge. Never sand, scratch or grease the grey side.
2. **Hub B06, two crossed saw cuts.** Hold it by its 16 mm end in soft jaws, thin end up. One hacksaw blade, 1.0 mm wide. Two cuts across the end, square to each other, 8.6 mm deep. Put **nothing** in the thread. Remove the burrs, then run the M6 tap through once by hand.
3. **Nut B08, slit and pinch screw.** Follow the drawing [with slit](drawings/HEMY%20Polar%20Base%20-%20Azimuth%20cross%20nut%20%28with%20slit%29.pdf), also if you ordered the plain part: only this one gives the place of the pinch screw, 17.2 mm above the bottom face. Saw the slit with **two hacksaw blades side by side** (1.5 mm), along the cross thread, from the top down to 1.1 mm above the collar (15 mm deep). File the small flat, 1 mm deep, on the south side. In the drill stand, drill 2.5 mm right through, then 3.4 mm on the south half only. Tap M3 on the north half. Only 1.4 mm of metal is left beside the M6 thread: do not drill this by hand. Clean the M6 thread with the tap.
4. **Screws to cut:** one M6x100 to 90 mm (H16), one M6x20 to 12 mm (H22), one M5x16 to 10 mm and the M3x16 to 10 mm (H23). Screw a nut on first, cut, file the end, then unscrew the nut: it cleans the thread. **The azimuth screw must not be longer than 90 mm.**
5. **PTFE sheet H03.** Print the [cutting pattern](pictures/sliding-sheet.pdf) at 100 % and check its 100 mm line ([STEP file](step/HEMY%20Polar%20Base%20-%20Sliding%20sheet%20%28cutting%20pattern%29.step) for a cutting machine). Tape the PTFE sheet on it and cut along the lines, with a new blade on a soft board. No fold, no scratch, no grease.
6. **Three pins H20.** Glue them into the top face of the cradle B04. They stand **2.3 mm** out.
7. **Thread 3/8"-16** in B01, if the shop did not cut it: drill stand to start the tap straight, cutting oil, half a turn forward, a quarter back.
8. Clean every thread. Remove every burr. Try all the fits by hand, dry.

## Tools

- Hex keys 1.5, 2, 2.5, 3, 4, 5, 6 and 8 mm. A **6 mm key or T handle about 250 mm long** for the arc brake.
- Spanners 10 mm (one normal, one thin) and 13 mm. Hook spanner for the lock nut KM1.
- Torque wrench or keys that cover 0.2 to 30 N·m.
- Caliper, small feeler gauges if you have them, dial gauge (or a fixed pencil), **luggage scale**.
- For the friction test: steel bar 20 × 10 mm, 450 mm long, with two 5.5 mm holes 40 mm apart, the first one 10 mm from the end.
- For the motor kit: about 30 cm of thin, strong cord, between the hook P08 and the luggage scale. Soldering iron, small pliers, multimeter with a beeper. A thin 4 mm spanner for the M2 nuts. Two spacers of 1.5 mm, for example two 1.5 mm drills.
- For the work at home: flat file, hacksaw with two fine blades, drill stand, drills 2.5 and 3.4 mm, taps M3 and M6. If the shop did not cut the centre thread: tap H01 and an 8.0 mm drill.

## Assembly

Nobody has done this yet, so the time is not known. The ring needs one week of rest before its last tightening, and only then come the load test and the mount. Work on a clean bench. Read each step to the end before you start it.

> [!CAUTION]
> **Pinched fingers.** The gap between the cradle and the cheeks is only 0.3 mm, and the altitude screw can push with about 1000 N in normal use (calculated). Keep your fingers out of this gap, out of the arc slot, and out of the 3.5 mm between the wheel P02 and the tripod head. Hold the cradle whenever its pivots or the altitude screw are not in: it falls or swings by itself.

**Three rules**

- **Sliding washers (H04) have PTFE on one side only.** The PTFE side slides, the steel side stays still. The table below gives the direction for each place.
- **Disc springs have a small edge and a large edge.** In every pair but the pivots, the **large edges touch each other** and the small edges point outward. In the pivots, both springs lie the **same way round**, one inside the other, large edge toward the cheek.
- **Grease only where this page says so.** Never on the PTFE sheet H03, never on the sliding washers H04: the brakes would slip.

<img src="pictures/section-pivot.png" width="900" alt="Sections of the pivot, the arc brake and the hub, with the direction of each spring and each sliding washer">

<img src="pictures/section-ring.png" width="900" alt="Sections of the azimuth ring, the azimuth nut and the azimuth screw, with the direction of each spring and each sliding washer">

| Place | PTFE side toward | Steel side against |
|---|---|---|
| Pivot, inside washer, 20 × 36 | the cradle B04 | the recess of the cheek |
| Pivot, outside washer, 20 × 36 | the washer M18 | the recess of the cheek |
| Arc brake, inside washer, 12 × 24 | the cheek B03E | the cradle B04 |
| Arc brake, outside washer, 12 × 24 | the cheek B03E | the washer M12 |
| Azimuth ring, flange 15 × 1 | up, the plate B01 | the washer M8 |

| Grease, a thin film | Thread lock | Neither |
|---|---|---|
| both M6 screws H16, V-way of B01, cross pin B07, needle bearings H09, **thread and underside of the head of the arc brake screw** | pivot screws, foot screws, lock nut KM1, joint A, thin nut of the azimuth screw, spring screw of B08; ring screws **only after one week**; the six mount screws H23 | PTFE sheet H03, all washers H04, bushes H14. **No thread lock on the arc brake screw** |

### Steps 1 to 5: plate, cheeks, cradle, pivots, brake

<img src="pictures/steps-1.png" width="900" alt="Four drawings: cheeks and cradle on the upside-down plate, stack of a pivot, stack of the arc brake, friction measurement">

1. Do the [work at home](#work-at-home) first. The pins H20 are glued and dry.
2. **Cheeks and cradle, everything upside down.** Steps 2, 3 and 4 are done like this.
   - Before you turn the plate B02 over: fix the cable clip (H25) on its top face, with the M5x10 (H23), 4 mm key, in the M5 hole north-east of the large bore. It is for the 12 V cable. It must be less than 16 mm high: the cradle passes above it. Later you cannot reach it.
   - Push the bushes H14 (16 × 18 × 10) into both cheeks. Turn B02 over, its underside up. Put B03E and B03W under it with the ten M6x16 screws (H22) from above, **loose**. Support both cheeks with blocks of wood, so that nothing tips. The cradle will hang up to 65 mm lower than the east cheek.
   - Lay the inside washers in their recesses: 20 × 36 on both sides, 12 × 24 on the east side only. Check the PTFE side. They stand upright and must not fall. Grease is forbidden here. One way, not tried yet: cover them with a strip of thin paper, taped to the cheek outside the recess.
   - Slide the cradle B04 in from the north, **upside down too**: its fork toward the south and down, its top face with the three pins toward the north and down. Then pull the paper out. All three washers must still be in their recesses.
3. **Pivots**, still upside down. The drawing shows this step upright, only to make it easier to read. On each side, first measure, then assemble:
   - Push the ring H11 (12 × 16 × 20) through the bush, into its seat in the cradle. Add the outside washer H04, the washer M18 with its large ring P12 inside, the washer M12 and the screw M12x35. **No springs and no shims yet.** Tighten by hand.
   - Measure the free room between the washer M18 and the washer M12. The drawing gives 3.70 mm.
   - **Thickness of shims = room − 2.73 mm.** This is normally 2 × 0.5 mm. Correct with 0.1 mm shims. This sets 3800 N in the springs.
   - Take the screw out. Add the two springs H08, large edge toward the washer M18, then the shims H13, the washer M12, and the screw with thread lock: **25 N·m**, 8 mm key.
4. **Feet**, still upside down: the screw heads are on top. Tighten the ten foot screws. Take them out **one by one**, add thread lock, put them back: **8 N·m**, 5 mm key. Later they are hidden: check each one twice, and mark it with paint.
5. **Turn the base upright now**, on its plate B02. Hold the cradle: it swings freely. Close the clamp of each bush (M4x16, 3 mm key) only until its free play is gone, about 0.4 N·m.

   **Arc brake**, east side only. Look through the arc slot: the inside washer 12 × 24 must lie in line with the M10 hole of the cradle. If not, push it there with a thin stick. First measure the room under the head, with the sliding washer and the washer M12, without springs and shims. The drawing gives 4.20 mm.

   | Setting | Telescope | Thickness of shims | Usual shims | Force | Torque of the screw |
   |---|---|---|---|---|---|
   | light | up to 10 kg | room − 3.70 mm | 0.5 | 1487 N | **7 N·m** |
   | heavy | 10 to 15 kg | room − 3.20 mm | 0.5 + 0.5 | 3172 N | **10 N·m** |

   Then fit: sliding washer H04, washer M12, shims, two springs H07 with their large edges together, shoulder screw H11 with a **thin film of grease on the thread and under the head**. Turn it to its hard stop with the 6 mm key.

   Now do the [friction measurement](#measure-the-friction). It is possible only at this moment. Then:
   - Press the flag P03 on the head of the brake screw, brake closed. **The arrow points at the pivot screw.** The stop arm is on the side toward which the screw opens. One drop of glue between the flag and the head, none on the springs.
   - Open the brake until the arm touches the pivot screw, then close it again. The arrow must come back to the pivot screw.

### Measure the friction

Every figure for 15 kg on this page depends on one value that nobody knows yet: the friction of the washers. Measure it on your base.

1. **Clamp the plate B02 to the bench.** You will pull with up to 12 kg at the end of a long bar. **The cradle lets go suddenly:** no fingers between the cradle and the cheeks, and no face near the end of the bar.
2. Bolt the steel bar to the top face of the cradle, on two holes in line, 40 mm apart, with M5x30 screws from below. Put three M5 washers (3 mm) under the bar at each screw: the bar must pass over the small pins. The long end goes toward the fork.
3. Make a mark on the bar **40 cm from the axis of the pivots**. This is 37.4 cm from the first of the two holes, the one nearer the pivots.
4. Brake closed. Move the cradle from stop to stop a few times with the bar, to settle the washers.
5. Hook the luggage scale at the mark. Pull slowly, **square to the bar**. Read the value at which the cradle **starts** to move.
6. Do it three times in each direction. Take the mean of all: this removes the weight of the bar. Take the bar off.

| Friction | 0.04 | 0.05 | **0.06** | 0.07 | 0.08 | 0.10 |
|---|---|---|---|---|---|---|
| Light setting, the scale shows | 3.7 kg | 4.5 kg | **5.3 kg** | 6.2 kg | 7.0 kg | 8.6 kg |
| Heavy setting, the scale shows | 4.9 kg | 6.0 kg | **7.2 kg** | 8.3 kg | 9.5 kg | 11.7 kg |
| Lost motion, altitude at 43°, brake open | 1.3 arcmin | 1.5 | 1.8 | 2.1 | 2.4 | 2.9 |
| Slow slip in a night, 15 kg, heavy, 65° | 1.6 arcmin | 1.4 | 1.1 | 0.9 | 0.8 | 0.5 |

All calculated. What to do:

| You read | It means | Do this |
|---|---|---|
| **Below 0.06** (under 5.3 kg light, under 7.2 kg heavy) | The brakes hold less than planned | **Do not use this base with 15 kg.** Look for grease on the washers, a washer the wrong way round, a brake that is not on its hard stop, too few shims. Clean with alcohol, measure the rooms again, measure again. If it stays low, keep to telescopes of 10 kg or less, with the heavy setting |
| 0.06 to 0.07 | As planned | 15 kg up to about 55° of latitude, about 14 kg at 65° |
| 0.07 to 0.10 | The base holds better. The lost motion is larger | 15 kg is then possible over the whole range, by calculation. Always come to the target from the same side |
| **Above 0.10** (over 8.6 kg light, over 11.7 kg heavy) | Something rubs, or the springs press too hard | Loosen the bush clamps a little and measure again. Look for a washer the wrong way round, a burr, dirt, too many shims. Do not go on until you have found it: the wheels and the motors would be too weak |

The limits of the mount itself stay, whatever you measure: 10.7 kg at 48°, 9.8 kg at 43°, 8.7 kg at 35°, 8.2 kg at 30°, 7.5 kg at 20°.

Write the value down. It is the most useful thing that you can [report](#what-to-report-after-you-have-built-one).

### Steps 6 to 10: ring, joint A, strut

<img src="pictures/steps-2.png" width="900" alt="Four drawings: azimuth ring, joint A, strut on the bench, strut between the cheeks">

6. **Azimuth ring.** Press the bearing H02 on the post of B01, by hand, on its inner ring. Lay the dry PTFE sheet H03 on B01, holes in line, no fold. Put the upper part on. Let half of B01 stand out over the edge of the bench, so that you reach the screws from below. On each of the four M6x20 screws (H22), from below: two springs H05 on a small ring P12, washer M6, washer M8, then the flange H04 with its grey PTFE side up. One thin ring P12 (7.9 × 6.1 × 2.0) centres the washer M8 and the flange. Turn the joint of the flange toward the slot of B01. 4 mm key. Turn until the springs just touch, then **half a turn more** (0.49 mm, 950 N).
   - **After one week, before the load test and before the mount goes on, set the four screws again** from the point where the springs touch, this time with thread lock, one after the other. Telescope and tripod off. The PTFE sheet creeps: 0.05 mm less means 9 % less force. If one spring is missing or broken, the ring opens at once under load.
   - No head may stand out of the lower face of B01.
7. **Joint A.** Grease the outside of the cross pin B07. Slide it into the fork of the cradle, its flat on top, **its short side (13 mm from the screw) to the west**, its long side (14.5 mm) to the east. Put thread lock in its thread. Then screw the M6x100 (H16) in from above until its head sits on the flat. Put two M6 nuts (H17) on the free lower end and lock them against each other. Turn the **upper** nut with the 10 mm spanner to **6 N·m**, **counter-clockwise seen from below**: the other way unscrews the screw. Take the nuts off. Then put 3 mm of copper wire and a set screw M4x6 (H21) in each of the two small holes on top, 2 mm key, 0.2 N·m. Do it now: later the hub is in the way.
8. **Strut, on the bench.** On the hub B06, from its flange upward: AS washer, needle bearing, AS washer, yoke B05 **with its counterbore down, toward the flange**, AS washer, needle bearing, AS washer, two springs H07 with their large edges together, lock nut KM1. Hold the hub by its 16 mm end in soft jaws: it has no flat. Turn the lock nut until the springs touch, then **115° more** (about 3 N·m, 1200 N), with thread lock. Put the collar H19 on the thin end, loose.
   - **Look at the yoke before the thread lock sets.** In the base, its counterbore is below, its two cut corners are to the south and its bore is on the east side. The other way up it also fits, but the altitude motor does not, and the telescope can touch a corner.
   - Push the wheel P01 up from below, with its three M4 nuts and three M4x6 set screws (2 mm key, 0.3 N·m, in turns). **It must run true, goal 0.1 mm.** Use a dial gauge or a fixed pencil.
   - **If you want motors one day, try the 200 mm belt, a small pulley and a motor on this wheel now.** The motor has only 0.3 mm of travel in reserve, and the wheel does not come off later without the strut.
9. **Strut into the base, below 50° of latitude.** At 65° the collar hits the cradle. Turn the hub onto the greased altitude screw and swing the yoke between the cheeks. Fit the two cone screws H15 from outside, 4 mm key. **The gap between the yoke and the cheek must be the same left and right, about 1 mm:** turn both screws in by the same amount, then tighten them to **2.5 N·m**. A yoke that stands to one side pushes on the altitude screw. Hold the key and tighten each nut to **10 N·m**, 13 mm spanner. The yoke must swing freely, without play.
10. **Close the collar H19**, 2.5 mm key, a little grease on its thread, until the wheel has a light drag (about 0.05 N·m). **Never leave the collar open:** the four fingers of the hub would then carry the load, and they are too weak for that.

### Steps 11 to 15: azimuth screw, mount, first test

<img src="pictures/steps-3.png" width="900" alt="Four drawings: azimuth nut, azimuth screw, mount at 20 degrees of latitude, latitude scale. In the second one, the west cheek is left out, and the parts at the front are drawn in front of their real place">

11. **Azimuth nut.** Put a thin film of grease on the V-way of B01. Set B08 into it, flat side to the south. From below: washer 18 × 1.6, two springs H05 on a small ring P12, the screw M6x12 (H22). Turn until the springs touch, then **half a turn more** (950 N), thread lock.
12. **Azimuth screw**, from the west. On the M6x90 screw (H16): washer M6, bearing H10. Push the bush H14 (6 × 8 × 10) into the groove of B02 **from the side**, from the west: the west cheek covers the groove. Push the screw through. Then on the inside: bearing H10, washer M6, two springs H06 with their large edges together, washer M6, the wheel P02 with its M6 nut (H17), the thin nut. Go on turning the screw through B08.
    - Hold the head of the screw with the normal 10 mm spanner. Turn the wheel until the springs touch, then **0.41 mm more**, about 150° (600 N). Lock it with the thin nut, thin 10 mm spanner, thread lock. Hold the wheel by hand: its nut is inside.
    - Close the pinch screw M3x10 of B08 (H23), 2.5 mm key, until you feel a light drag (0.05 N·m). Do not force it.
    - Both bearings press on B02 only. They must not touch the west cheek.
    - Slide the cover P07 on from the south, held high, then down.
13. **Mount: not yet.** First do steps 14 and 15: the checks, the week of rest, the ring screws and the load test. Then see [Fit the mount](#fit-the-mount).
14. **Latitude scale.** The [sheet with the paper scale](pictures/latitude-scale.pdf) shows the place at 1:1. Glue the paper scale on P10, and P10 on the outside of the west cheek with double tape: 2 mm above the plate B02 and 3.7 mm from the round recess, the figure 20 to the south. Press the pointer P11 on the head of the west pivot screw. Turn the altitude wheel **down to the low stop** (19.7°) and set the pointer just before the 20 line. Do not use a level app for this: it is wrong if the base is not level.
15. **First test:** see the next section.

## First checks, without a telescope

- [ ] Ten foot screws marked with paint. Pivot screws and cone nuts tight
- [ ] Brake closed: the arrow is within 5° of the pivot screw, and the key does not move with two fingers
- [ ] Brake open: the stop arm touches the pivot screw. It never passes it
- [ ] Altitude from 20 to 65° and back, then azimuth from stop to stop and back, slowly: nothing rubs, no hard point, the same light drag everywhere
- [ ] Take hold of the cradle and shake it, brake closed: no play, no click
- [ ] A straight edge on the lower face of B01: no screw head stands out
- [ ] **One week of rest** since step 6. Then the ring screws set again, with thread lock, tripod off
- [ ] **Load test, only after this week and before the mount goes on:** the mount must never carry this weight. Base [on its tripod](#fix-it-on-the-tripod), over a soft floor, **nobody below**, **arc brake closed**. Bolt a strong plate or bar on the six mount holes of the cradle B04, with M5 screws from below and nuts. It must not press on the three pins: put washers under it, as in the friction test. Fix **1.5 times the weight of your telescope** on it, so that nothing can slide off. Move slowly through the whole range. Then take the weight off and look at every screw again

**This load test is weaker than real use.** A weight on the cradle sits almost above the pivots. By calculation it gives the altitude axis a fifth, or less, of the moment of a real telescope in a gust. Ask the person who checks the design for a stronger test. Treat the first nights as a test too: stay next to the base, and hold the tube when you change anything.

If anything clicks, slips or moves by itself, stop. Take the load off before you look for the reason.

## Fix it on the tripod

1. **One tripod leg toward the pole.** The mount leans that way. The guide of the planned Counterweight kit will ask for the same leg: with the counterweight on and the telescope off, a push of about 7 N (0.7 kg) at the end of its bar can tip a light tripod over (calculated).
2. **Below 30° of latitude, use a pier extension,** so that the counterweight stays clear of the legs. Without a counterweight, check by hand that neither the mount nor the telescope can touch a leg.
3. Spread the legs fully, **and pull them out: never use this mount on short, pushed-in legs**, the feet are then too close together. Level the head of the tripod roughly: if it is tilted, moving one axis also moves the other one a little.
4. Put the base on the tripod, wide tongue of B01 to the south. Tighten the 3/8" centre screw **with a key**, about 12 N·m. Add the **three M6 screws** in the 60 mm circle whenever your tripod has the holes, 8 N·m each. Use them always above 10 kg: the centre screw alone is not enough at 15 kg.
5. **No screw may go more than 15 mm into the plate B01.** A longer one lifts the plate above it. The three M6 screws need **at least 9 mm** of thread in it, or the aluminium thread can strip.
6. Look under the azimuth wheel P02, on the south-west side: it must turn freely above the tripod head. On a wide flat head you reach only a small part of its rim: use short strokes.

### Tipping check

Without a counterweight, the telescope hangs to one side of the tripod. This table gives the sideways push, at the height of the telescope, that lifts a foot. It is calculated for 48° of latitude, on hard level ground, with one leg toward the pole and the telescope at its worst place. The tripods are examples: measure yours.

| Tripod, circle through its three feet | Telescope of 9.5 kg, short and close to the saddle | Telescope of 10.7 kg, centre of mass 20 cm from the saddle |
|---|---|---|
| Wide steel tripod, 1100 mm | 43 N (4.4 kg) | 36 N (3.7 kg) |
| Light carbon tripod, 950 mm | 24 N (2.4 kg) | **15 N (1.5 kg)** |
| Photo tripod, 800 mm | 16 N (1.6 kg) | **7 N (0.7 kg)** |
| Light tripod, legs pushed in, 560 mm | 8 N (0.8 kg) | **tips over by itself** |

A gust of 30 km/h alone pushes with about 13 to 20 N. The [load test](#first-checks-without-a-telescope) does not show this danger, because its weight sits almost above the tripod.

1. Do this once the mount is on, with your real telescope. One person holds the telescope during the whole check.
2. Turn the telescope to the side, first east, then west. Keep holding it.
3. The other person pulls it slowly sideways with the luggage scale, at the height of the tube, toward the outside, between two feet.
4. **Stop as soon as a foot gets light.** If this happens below 3 kg (30 N), do not use this tripod as it is. 3 kg is our choice, not a rule from a standard.
5. Then take a wider or heavier tripod, hang a weight under its centre, or use a counterweight on the mount. Do the check again.

With an EQ5 or EQ6 tripod, fit the [adapter](options.md#adapter-for-sky-watcher-tripods) first.

## Fit the mount

Only after the week of rest and the load test. Telescope off, supply unplugged.

1. Take the Vixen plate off the mount flange. Keep it with its screws.
2. Turn the base **down to 20° of latitude**, by hand. By hand, 70 mm are then free under the six screws. With the motor kit on, 46 mm or more. At 48° with the kit there are only 22 mm: too little for the key.
3. **Which way round:** bottom plate of the mount toward the ground, saddle side up. The power inlet is then on the **west** side. With the new flange, the side engraved `BAS` is down. The six holes also fit after half a turn: that is wrong.
4. Put the flange between the three pins of the cradle. A second person holds the mount.
5. Six M5x16 screws (H23) from below, 4 mm L-key, crosswise, **5.5 N·m**, with medium thread lock and a paint mark on each head: these six carry the whole mount. (The four M5x12 of the Power kit get only 4 N·m: they have button heads, which hold less.) The six screws go 6.5 mm into the flange. **Never use longer ones:** there is less than 1 mm of metal beside one of the holes.
6. new flange: lead the XT60 cable round the north-west side, not straight down. Turn the base through its whole range and look at the cable.
7. Turn the latitude back up. From 20 to 48° this is about 40 turns of the wheel.

## Polar alignment by hand

You need a way to measure the error: a camera with the polar alignment of KStars/Ekos or the Three Point Polar Alignment of N.I.N.A., or any other tool that shows the error in arcmin. Telescope on, balanced in DEC, tube held when you switch the mount on.

<img src="pictures/brake-arrow.png" width="820" alt="Arc brake closed: the red arrow points at the pivot screw. Arc brake open: the stop arm touches the pivot screw">

**The arc brake and its red arrow.** The brake is on the east side.

- **Closed:** the arrow points at the pivot screw.
- **Open:** the stop arm touches the pivot screw. Do not turn further: the arm is only printed.
- An open brake does not let the telescope fall: the altitude screw holds it. But if you forget it, a 15 kg telescope can slip by 1.5 to 1.9 arcmin in a night, a 9.5 kg one by 0.25 to 0.5.
- **Never take the brake screw out with the telescope on.** It is also the altitude stop.

**Light or heavy setting?** Light up to 10 kg, heavy from 10 to 15 kg. With the light setting, you may leave the brake closed all the time: opening it gains only about 0.3 arcmin, and you cannot forget to close it. With the heavy setting, open it for the fine part.

### Coarse

1. Point the base roughly north, one leg toward the pole. Set the latitude on the scale.
2. Brake closed. Turn both wheels until the error is below about 10 arcmin.

### Fine

3. Heavy setting: **open the arc brake.** 6 mm key, turn back until the stop arm touches the pivot screw, 0.83 turn. A quarter turn is not enough: the arrow is already square, but the springs still press.
4. **Altitude: come to the target by raising the pole.** Seen from below, turn the wheel clockwise. If you go too far, turn back by **at least half a turn**, then come up again. One finger groove is about 2 arcmin.
5. **Azimuth: the same.** Choose one direction and always finish in it.
6. **Let the screws relax.** Turn the altitude wheel back by about 8° and the azimuth wheel by 8 to 10°, until they feel light. The telescope does not move: this is half of the lost motion.
7. **Close the brake**, if you opened it: one slow pull to the hard stop, **10 N·m** heavy, 7 N·m light. The arrow must point at the pivot screw again, within 5°. While you pull, the pole goes down by up to 0.8 arcmin, and up to 0.6 may stay.
8. Measure again. If the error is more than you accept, write it down, open the brake, aim that much higher, and close it again. **Do not correct with the brake closed:** the lost motion is larger there.

If the arrow stops more than 5° away, the brake is **not** closed. Clean the thread and put a thin film of grease on it. Do not pull harder.

Do not adjust in strong wind. The calculation goes up to gusts of 30 km/h.

**Change from light to heavy, or back:** telescope off. Go to the 65° end and support the cradle. Take the brake screw out, add or remove one 0.5 mm shim, close it with its torque. Look at the arrow. If it has moved, take P03 off and glue it again.

## Motor kit

The kit turns the same two screws. One belt per axis goes from the motor straight to the screw. Nothing is machined again, and no load-bearing screw comes off. The hand wheels stay in use when the power is off.

**The [firmware](firmware/README.md) for these two motors is written, but it has never run on a real board.** It has soft limits, and they are only right if you tell it where the base stands. So three **end switches** are meant to cut the 12 V of both motors before the metal stops. They are calculated, never tried. They do not replace the main switch, nor somebody beside the base. Read the [controller guide](controller.md) before you buy anything: board, box, wiring, currents, settings.

<img src="pictures/overview-motors.png" width="820" alt="The base with the motor kit and its end switches, seen from the south-west, with the number of each part">

<img src="pictures/belts.png" width="820" alt="The two belts alone: 200 mm belt from the altitude motor to the wheel P01, 180 mm belt from the azimuth motor to the pulley P04">

| | Altitude | Azimuth |
|---|---|---|
| Large pulley | the hand wheel P01, 90 teeth | P04, 48 teeth, on the head of the azimuth screw |
| Small pulley K02 | 20 teeth | 20 teeth |
| Closed belt K04, 6 mm wide | **200 mm** | **180 mm** |
| Ratio | 4.5 | 2.4 |
| One motor turn at the telescope | about 9 arcmin | about 16 arcmin |
| Pull on the luggage scale | **2.8 kg** | **2.8 kg** |
| Sound of the free part of the belt | 719 Hz, too short to be sure | 373 Hz |

**The belt does not remove the lost motion.** It adds 0.13 arcmin at most and takes nothing away: the friction and the metal are the same as by hand. With motors too, you finish from the same side.

### Prepare the end switches

On the bench, before you fit the kit.

<img src="pictures/end-switches.png" width="900" alt="Left: cam P18 on the west pivot screw and the altitude switch on the cover P05. Right: block P15 on the east cheek, with the switches for the minus end and the plus end of the azimuth, the nut bar P16 and the pad P17">

1. **Find the terminals** COM, NC and NO of each switch with the multimeter. Do not trust our drawing.
2. **Bend, then solder.** First bend the terminals of AZ+ and AZ− once, as in the picture, with small pliers close to the body: straight, they come too close to the telescope and to the altitude wheel. Cut off the unused terminal of AZ− (NC). Then solder two leads of 0.6 m, 2 × 0.25 mm², each with an in-line plug. West lead: ALT, on COM and **NC**. East lead: AZ− on COM and **NO**, in series with AZ+ on COM and **NC**. Glue-lined heat-shrink on every terminal, also on the unused ones: they can carry 12 V.
   - **AZ− lies under the altitude wheel, with only about 2 mm of room.** Solder its wires on the under side or toward the south. Nothing may stand more than 1 mm above the bare terminal.
3. **Lead from the box.** It starts at the plug END and splits into two branches, one for each in-line plug. The branches are **in series**: from END, pin 1, through the east branch, then through the west branch, back to END, pin 2. About 1.8 m of the 3 m of cable is left for it: choose the lengths on your tripod, with loops for the full travel. The plug halves with the covered contacts (female) go on this lead, because it carries 12 V.
4. **ALT on P05:** two M2x10 with nuts, heads outside, loose.
5. **AZ+ under P15:** two M2x12 with nuts, heads on top, loose.
6. **AZ− on the south face of P15:** first the two nuts M3 of the clamp screws into their pockets in P15. Start both M3x12 two turns into them: this holds the nuts, and no screw stands out on the inside. Then two nuts M2 in the bar P16, the bar into P15 from above, two M2x12, loose. Then screw one more M2x12 into the small hole below the switch, until **6 mm** stay free between P15 and its head. It holds the lever when the roller has fallen off.
7. **Height of AZ−.** First slide the switch fully to the west. Stand P15 at the **edge of a table**: its wall on the two 1.5 mm spacers with 3 or 4 sheets of paper, the rest hanging in front of the edge. Lay the spacers side by side, about 6 mm apart, so that P15 stands upright and cannot rock. Lower the switch until its contact closes (beep). Tighten lightly. **Draw a thin pencil line on P15 along the top edge of the switch,** at its east end, where P15 is higher: you need this line for the setting.
8. Now do the [first power-up](controller.md#first-power-up-without-load), with the motors and the switches on the table.

### Fit it

Telescope and counterweight off, 12 V and USB unplugged. The mount may stay on. **Belts and pulleys pinch fingers:** nobody turns a wheel while your hand is on a belt, and the 12 V stays unplugged until both covers P05 and P06 are on and the end switches are set.

<img src="pictures/kit-steps.png" width="900" alt="Eight drawings: azimuth motor from above, belt and pulley P04 from the west, altitude motor from above, altitude belt from below, tension hook, belt covers, switch cam P18, switch block P15">

1. **On the bench:** push the pulleys K02 on both shafts, hub toward the motor. **24.5 mm from the motor face to the outer face of the pulley**, the same on both: use the caliper. One set screw on the flat of the shaft.
2. Turn the base **down to its low stop** (19.7°). At 20.5° the way of the next step is already closed. From 48° this is about 40 turns.
3. **Azimuth motor**, before the altitude motor. Pulley to the west, plug to the north. Lower it from above between the cheeks, 20 mm away from the west cheek. At the bottom, go 7 mm to the south, 16 mm down in the groove, then west into its seat. Two M3x16 with small washers from the west, 2.5 mm key, finger tight.
4. **Azimuth pulley P04**, with the 180 mm belt already round it. Push the motor toward the azimuth screw. Lay the belt round the small pulley and push P04 onto the head of the screw. Tighten its three M3x6 (1.5 mm key, 0.2 N·m) in turns, until P04 runs true: goal 0.1 mm.
5. **Tension of the azimuth belt.** Put the hook P08 over the outer flange of the small pulley, its flat side toward the large pulley. Tie the luggage scale to it with the cord. Pull away from the azimuth screw, in line with the belt or up to 20° steeper. Flatter, the cord touches the pivot screw. Turn the wheel one full turn and find the place where the belt is tightest. There, pull **2.8 kg** and tighten the two motor screws to **0.5 N·m**: only 3.5 mm of thread are in the motor. Check the sound half a turn further.
6. Cover P05, with the switch ALT on it: M3x16 at the south end, M3x8 at the north end.
7. **Altitude motor**, from above, along the screw. Pulley down through the slot of the yoke, plug to the west. Two screws with small washers from below, on the west side of the yoke: **south M3x16, north M3x12**. 2.5 mm key, finger tight.
8. **Altitude belt.** Push the motor toward the wheel. Put the 200 mm belt round the small pulley first. Then **roll it onto P01**: turn the hand wheel and lead the belt over its lower edge, from the east side. Do not use a screwdriver. The motor has 2.4 mm of travel and the belt needs 2.1: if it does not go on, try another belt.
9. Check that P01 still runs true (0.1 mm). If not, correct its three M4x6.
10. **Tension of the altitude belt**, as in step 5, **between 20 and 30° of latitude only**. Turn the hook **15 to 20° from straight west toward the south**. At 10° it hits the cheek, at 25° it is in the way of the key. Pull 2.8 kg at the tightest place, tighten to 0.5 N·m.
11. Cover P06: from the south, 4.5 mm low, then up. Two M3x8.
12. **Cam P18.** Read the latitude on the pointer P11 and write it down. Then pull P11 off and keep it. Put a nut M3 in P18 and push P18 onto the round head of the west pivot screw, up to its stop. Turn it until its pointer shows the same latitude on the scale. M3x12 from above, 2.5 mm key, lightly: the cam must not turn by itself. You tighten it at the end of the setting.
13. **Block P15,** after the altitude belt: it is in the way of the belt.
    - Turn the base up to **45° of latitude or more**, azimuth in the middle. Lower down, the altitude wheel is in the way.
    - Is the rubber band of the first power-up off?
    - Stick the pad P17 to the outer face of the east cheek with a small piece of thin double tape: its south end at the south edge of the cheek, its under side 1 mm above the plate B02. Nothing else holds it before the screws are tight.
    - Slide P15 from the south over the edge of the cheek and over the pad, until its wall touches the edge. Meanwhile, press the lever of AZ− up with a finger (about 1.4 mm), so that its roller goes onto B01.
    - Lay the two 1.5 mm spacers on B01, about 6 mm apart, **without** the paper, and rest the wall of P15 on them. It must stand upright.
    - Tighten the two M3x12 in turns, 2.5 mm key: until the pad touches, **then half a turn, not more**. A stronger pull can break P15 (calculated). Take the spacers out.
14. **Set the four ends:** see [Set the end switches](controller.md#set-the-end-switches). Without this, the switches protect nothing.
15. **Cables.** Leave a loop for the whole range. The plug of the altitude motor and its bend may stand out **10 mm at most**: tie the cable down along the motor. More than that, and the telescope can touch it above about 52° of latitude. Tie the leads of the switches to the slots of P05 and P15, then straight down outside B01, not round the north end. Then turn the altitude wheel one full turn at 20, 25, 30 and 48° of latitude: **it must not touch a wire of AZ−**. A worn wire there can bypass this switch, and the evening test does not see it.
16. **Set the zero by hand, before the first move.** The [controller guide](controller.md#limits-of-travel) says how to count the turns. With the motors the travel is shorter: the switches open at about 20.4 and 64.7°, and at about −7.6 and +7.8°. Then, before the telescope goes on and in this order: tests 1 and 2 of the [test with power](controller.md#test-them-with-power), the [direction check](controller.md#direction-check), and test 3.

**If you take the kit off one day:** P05, P15 and P18 come off too, and the pointer P11 goes back on.

### Limits of the motors

> [!WARNING]
> **A motor that runs into a stop is strong enough to do damage.** The end switches are meant to stop it before, but they were never tried. At 1.4 A altitude motor can push with 2540 to 3320 N, and the screw train is calculated for 3000 N. The azimuth motor can push with 1360 to 1770 N, and the nut B08 already lifts at about 550 N. Stay next to the base, one hand on the main switch.
>
> **The stops are screws that also hold the base together:** the four ring screws in azimuth, the arc brake screw in altitude. One stall should not break them, but the margin is small and nothing is calculated for several stalls. After a stall, take the telescope off and put new screws in before you go on.

- **Up to 10 kg, light setting:** 1.0 A rms, margin 1.29 with a 1.5 A motor.
- **10 to 15 kg, heavy setting:** 1.4 A rms **and the fan**, margin 1.43. HEMY itself stops at about 10.7 kg, so you should not need this setting: at 1.0 A a stall loads the stops about a third less. Drive the altitude with the arc brake open where you can: the belt pull is then 21 N in place of 28.
- **Azimuth:** 1.0 A is enough only while the friction is near 0.06 (margin 1.43). At 0.10 the margin is only 1.04: use 1.4 A for this axis if you measured a high friction, or if the motor loses steps on a cold night.
- With a 1.7 A motor the margins are lower: 1.13 at 1.0 A. Use 1.1 A.
- The belt can be slack at one place of each turn, because a printed wheel is never perfectly round. This does not hurt the aim.
- **At 65°, the altitude belt is only 0.09 mm away from the space of the telescope.** **With the telescope on, never go beyond 65°.** Only the setting and the tests of the end switches go further, telescope off.
- **To change a belt: telescope and counterweight off, 12 V and USB unplugged.** Altitude: P06 off, motor loose, belt down. Azimuth: P05 off, motor loose, P04 off with its belt. With both motors in, change the azimuth belt at 30° or more: lower, the two motors touch. Set the tension of the altitude belt between 20 and 30°, as in step 10. The altitude belt also needs P15 off. **After the altitude belt (P15 off), set AZ+ and AZ− again. After the azimuth belt (P05 off), set both ends of the altitude again.** Then do tests 1 and 2 of the [test with power](controller.md#test-them-with-power) again.

## Care

Once per season, telescope off:

- [ ] Both wheels have the same light drag as on the first day. If not, close the collar H19 or the pinch screw of B08 a little
- [ ] Set screws of P01 and P04, cone screws H15 and their nuts, clamps of the bushes
- [ ] Ring screws: the springs still press
- [ ] P01 and P04 run true, both belts whole and tight, no crack in a printed part
- [ ] End switches: all four ends open the contact, and the turns to the metal are still the values that you wrote down. No paint line is broken (P18, P15, M2 screws), and the levers move freely. If P15 is loose: open its two screws, close them until the pad touches, then half a turn, and set AZ+ and AZ− again. Look at P15 also after the first weeks: plastic gives way slowly
- [ ] **Arc brake screw:** clean it, a new thin film of grease on the thread and under the head. The arrow comes back within 5°. The stop arm is not cracked
- [ ] A thin film of grease on the two M6 screws and on the V-way. None on H03 and H04

**Once a year,** take the brake screw out (telescope off, cradle supported) and look at the thread in the cradle: it is aluminium, and you use it every night.

Keep the base dry. Do not leave it outside without a cover.

## After a shock

If the tripod fell, or somebody ran into the telescope: telescope off first, then look at these places.

- the altitude screw H16 and the brake screw H11: straight, no damaged thread;
- the V-way under B08, and the cone of B08: dents. **After a hard push from the side, change B08**;
- the bearings H10 of the azimuth screw: they must turn without catching;
- the cone seats in the ends of the yoke B05, and the cone screws H15;
- the four ring springs and the pivot springs;
- the end switches: [test all four ends](controller.md#test-them-with-power) again.

Small dents at these places are expected after a real accident, by calculation. A bent screw, a crack or a loose foot means: do not use the base.

**Then check the aim again.** After a push from the side, the nut B08 can climb out of its V-way for a moment, and the aim can jump by up to about 14 arcmin.

## Limits and known weak points

**Limits**

- Up to 10 kg: light setting. 10 to 15 kg: heavy setting. **15 kg only up to about 55° of latitude, about 14 kg at 65°,** until you have measured a friction of 0.07 or more. Above 15 kg nothing is calculated.
- **The mount has its own, lower limit:** 10.7 kg at 48°, 9.8 kg at 43°, 8.7 kg at 35°, 8.2 kg at 30°, 7.5 kg at 20°.
- **The tripod can be the weakest point.** Do the [tipping check](#tipping-check).
- **Never loosen a pivot, a cone screw, the collar H19 or a ring screw with the telescope on.**
- Gusts up to 30 km/h.

**Weak points that we know**

1. **The friction is assumed (0.06), not measured.** Holding, lost motion and motor margin all depend on it.
2. **The lost motion** is about 2 arcmin. The softest parts are the cradle, the east cheek and the azimuth plate. A real step forward needs another design.
3. **The price** is about twice the goal.
4. **The PTFE sheet H03 creeps.** The ring opens at 56 N·m, but at 44.5 N·m with one spring 20 % too weak. The load is up to 53 N·m with 15 kg and a gust. So the ring screws must be set again after a week.
5. **The brake screw works in an aluminium thread,** each night with the heavy setting.
6. **P01 is captive.** To change it, the cone screws must come out, telescope off.
7. **The altitude belt has only 0.3 mm of reserve** in the travel of its motor. This is the tolerance of a cheap belt.
8. **Printed belt teeth, printed stop arm, printed hook:** nobody has tested their strength.
9. **A firmware and end switches that nobody has tried on a base.** One switch guards both ends of the altitude. The cam P18 and the block P15 hold by friction: if one slips, nothing reports it. At the high end only 0.22° is left after all errors (calculated). Only the [tests](controller.md#test-them-with-power) show a fault.
10. **Few shops** for the 180 mm belt, the bearing H10 and the board K03. The version of the board is not sure.

## What to report after you have built one

The first base is the test of this design. Please open an [issue](https://github.com/polvinc/HEMY/issues) with:

- the **friction** that you measured, with the setting and the values of the scale;
- the **lost motion** of both axes: come from one side, reverse, and count the angle of the wheel until the image moves. One degree of the wheel is about 0.11 arcmin;
- the drift of the aim over one night, with your telescope weight and your latitude;
- the shift of the aim when you close the brake;
- the **end switches**: the sizes of a real switch, the angle at which each contact opens, and how many turns are left to the metal after a stop with the motor;
- the parts that did not fit, with the measured size, and what the shop said about the fits;
- the price that you really paid;
- photos, and every step of this page that was wrong or not clear.

**Before anybody orders five sets, one base must be built and measured.**

## Files

| Files | Contents |
|---|---|
| [polar-base/step](step) | All parts and two assemblies, STEP |
| [polar-base/drawings](drawings) | One PDF drawing for each machined part |
| [polar-base/stl](stl) | Printed parts |
| [polar-base/cad](cad/README.md) | Source of the model and all the calculations |
| [Controller guide](controller.md) | Board, box, wiring, currents, settings, end switches, limits of the motor kit |
| [Options](options.md) | Adapter for Sky-Watcher tripods, Vixen option, nut and pin made at home |
