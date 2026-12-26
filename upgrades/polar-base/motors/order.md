# Order the motors of the Polar Base

[All upgrades](../../README.md) · [Polar Base](../README.md) · [Motors](README.md) · **Order** · [Build](build.md) · [Use](use.md) · [Firmware](../firmware/README.md) · [KStars](../kstars.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

**In this order: know the version of the board, buy, measure, then print.**

| | What | About, EUR | File to send |
|---|---|---|---|
| 1 | [Ask which version of the board](#before-you-buy-which-board-version) the shop sells | - | - |
| 2 | [Buy the parts](#shops): one board, motors, belts, end switches, relay, connectors, screws, filament | 177 | - |
| 3 | [Measure](#measure-the-board-and-the-bought-parts) the board, the bought parts and one end switch | - | - |
| 4 | [Print](#printing) 10 parts | in the 177 | [STL](../downloads/HEMY-Polar-Base_NOT-TESTED_2-printing-motors_STL.zip?raw=true) for PETG and ASA, [STEP](../downloads/HEMY-Polar-Base_NOT-TESTED_2-printing-motors_STEP.zip?raw=true) for nylon |

No metal part and no board to have made.

## Before you buy: which board version?

> [!CAUTION]
> **Ask for the version before you order.** The firmware has one build for a board **V1.3** and one for a **V1.0**. With the wrong one, the settings of the motors do not reach the drivers. The maker's page still gives V1.0 as the latest version, and we have seen no drawing of a V1.3.

The version is printed large in the middle of the board, for example "E4 V1.0".

| | V1.0 | V1.3 |
|---|---|---|
| Where our facts come from | drawing, schematic and photo of the maker | only the name and one pin, in the source of OAPA. We found no drawing and no schematic |
| Serial line to the drivers | GPIO 21 and 22, **and two jumper caps** that join SCL and SDA to the pins beside them, near the ESP32 | GPIO 15, as in OAPA 1.3.7 |
| Build of the firmware | `hemy_base_e4_v10` | `hemy_base_e4_v13` |
| Small resistors beside the motor sockets | the schematic says 0.22 Ω. The photo looks like 0.11 Ω, but it is blurred | not known |
| Works from the USB cable alone | no | not known |

**Ask the seller before you order:**

> Which version is printed on the board, V1.0 or V1.3? Please send a photo of the board you will ship. Are the resistors beside the motor sockets marked R110 or R220? Is the antenna on the board?

- R110 means 0.11 Ω, R220 means 0.22 Ω. Read your own board. The firmware counts with 0.11 Ω. With R220, change `HEMY_R_SENSE=0.11f` to `0.22f` in `platformio.ini` before you compile: otherwise the motors get about half of the current.
- With R220, the drivers cannot give more than 0.96 A rms: the setting of 1400 mA for 10 to 15 kg is not possible.
- To compile and load the firmware, follow [its page](../firmware/README.md#compile-and-load).

## Shops

Prices are **estimates, not quotes**, in EUR with VAT, for one kit. No shop link is known: search for the exact name. "Seen" means that a shop page or a search result showed this part or price in December 2026.

**The board and its cooling**

| Ref | Buy | Part, exact size | Where it goes, note | EUR |
|---|---|---|---|---|
| PB-K03 | 1 | Board **FYSETC E4**, with the antenna on the board. Seen from 20 to 47 EUR in search results, 104 EUR at one reseller. Stock not checked | Controller box. **[Which version?](#before-you-buy-which-board-version)** | 33 |
| PB-K03 | 1 | Fan 40 × 40 × 10 mm, **12 V**, 0.1 A at most. Seen from 4 to 14 EUR | Lid | 6.5 |
| PB-K03 | 2 | Heat sink 9 × 9 × 5 mm, with thermal tape | Drivers X and Y. Some boards come with them | 1.5 |

**Motors, belts and their screws**

| Ref | Buy | Part, exact size | Where it goes, note | EUR |
|---|---|---|---|---|
| PB-K01 | 2 | Motor NEMA 17, 40 mm long, 0.40 N·m or more, **1.5 A**, shaft 5 × 24 mm with a flat. Seen at steppermotor.fr and BerryBase | One per axis | 28 |
| PB-K02 | 2 | GT2 pulley, 20 teeth, bore 5 mm, for a belt 6 mm wide, 16 mm long, 18 mm outside, two set screws. Standard, seen at DHM | On the motors | 6.4 |
| PB-K04 | 1 | Closed GT2 belt, 6 mm wide, **200 mm**. Seen at DHM | Altitude | 7.1 for both |
| PB-K04 | 1 | Closed GT2 belt, 6 mm wide, **180 mm**. In stock at one shop only: buy a spare | Azimuth | included |
| PB-K05 | 4 | Screw M3x16 | Motors, cover PB-P05 | 3 for all PB-K05 |
| PB-K05 | 1 | Screw M3x12 | Altitude motor, north | included |
| PB-K05 | 3 | Screw M3x8 | Covers | included |
| PB-K05 | 4 | Small washer M3, 6 mm outside, ISO 7092 | Motors | included |
| PB-K05 | 3 | Set screw M3x6, and 3 nuts M3 | Pulley PB-P04 | included |

**Motors:** take 1.5 A motors. Many cheap motors of the same size give 0.40 N·m only at 1.7 A. They work, with less margin: see [the table of currents](build.md#set-the-motor-current).

**End switches and their relay**

| Ref | Buy | Part, exact size | Where it goes, note | EUR |
|---|---|---|---|---|
| PB-K09 | 3 | End switch **Omron D2SW-3L2H**, roller lever, silver contacts. **Not a D2SW-01: its gold contacts take 0.1 A only.** Seen at RS and TME, search results only. A spare costs about 6 EUR more: it fits at all three places | On PB-P05 and PB-P15 | 22 for all PB-K09 |
| PB-K09 | 5 | Socket screw ISO 4762, M2x12 | Azimuth switches | included |
| PB-K09 | 2 | Socket screw ISO 4762, M2x10 | Altitude switch | included |
| PB-K09 | 6 | Nut M2 | Switches | included |
| PB-K09 | 3 | Socket screw ISO 4762, M3x12, and 3 nuts M3 | PB-P15 (2), PB-P18 (1) | included |
| PB-K10 | 1 | Car relay, **12 V**, 30/40 A, 4 blades, with its plug-in socket. **Coil of about 85 Ω: measure 75 to 95 Ω between the blades 85 and 86** | Not a small relay for circuit boards: its coil takes too little current for the contacts of the end switches | 5 |
| PB-K10 | 1 | START button: closed only while you push it. 12 mm hole, 12 V, 0.5 A or more | Box | 2 |
| PB-K10 | 1 | Round connector GX12, socket and plug, **2 pins** | For END. It does not fit into the motor sockets | 1.5 |
| PB-K10 | 2 pairs | In-line plug with 2 pins (JST-SM) | One for each switch lead | 1.5 |
| PB-K10 | 1 set | 3 diodes 1N4007, 1 resistor 330 Ω, 2 W, 1 resettable fuse (PTC) of 0.4 A hold, 0.8 A trip, 30 V or more | D2 and two spare, R1, F2 | 1 |
| PB-K10 | 1 set | 3 m of cable 2 × 0.25 mm², glue-lined heat-shrink, cable ties: 2 of 200 mm, 4.8 mm wide at most, and some of 2.5 mm | Leads of the end switches, relay | 4 |

**12 V, cables and connectors**

| Ref | Buy | Part, exact size | Where it goes, note | EUR |
|---|---|---|---|---|
| PB-K06 | 1 set | 1.5 m of round cable 2 × 0.75 mm² (18 AWG), in-line MINI fuse holder, 3 A fuses, plug for your battery **that fits only one way round** (XT60 or car plug, never clips) | 12 V lead | 10 |
| PB-K06 | 1.2 m | Round cable 4 × 0.35 mm², 5 mm outside at most | 0.6 m per motor. The lead sold with the motor may do | 3 |
| PB-K06 | 1 | Round connector GX12, socket and plug, **4 pins** | Azimuth motor | 3 for both |
| PB-K06 | 1 | Round connector GX12, socket and plug, **5 pins** | Altitude motor. A different number of pins, so you cannot swap the motors | included |
| PB-K06 | 1 | Main switch: miniature on-off switch, M6 neck, 3 A or more in DC | Box | 1.5 |
| PB-K06 | 1 | Cable gland PG7, for cables of 3 to 6.5 mm | 12 V lead | 1 |
| PB-K06 | 1 | USB cable, A to B, 2 to 3 m | To the PC | 4 |
| PB-K06 | 2 + 1 | Hook-and-loop straps 25 mm (2), foam strip 3 to 5 mm (1) | Box on the tripod leg | 2 |

**Small parts of the box, filament**

| Ref | Buy | Part, exact size | Where it goes, note | EUR |
|---|---|---|---|---|
| PB-K08 | 8 | Brass insert M3, 5.7 mm long, 4.6 mm outside | 4 for the board, 4 for the lid | 1.5 |
| PB-K08 | 4 | Screw M3x8 | Board | 1 for all these screws |
| PB-K08 | 4 | Screw M3x10 | Lid | included |
| PB-K08 | 4 | Screw M3x16 with nut | Fan | included |
| PB-K08 | 2 | JST-XH lead, 4 pins, 2.54 mm, 0.35 mm² (22 AWG), **200 mm or longer** | From MOT X and MOT Y to the sockets | 1 |
| PB-K07 | - | Filament. Box and lid: 161 g if printed solid (calculated), 4 EUR | All the printed parts | 5.5 |

**Sum: about 177 EUR,** with 21 EUR for the shipping of two or three orders (assumed). The range is wide: 120 to 335 EUR.

- The end switches with their relay, button, plugs, cable and 1 EUR of filament are 38 EUR of the 177. Without them it would be 139 EUR. We advise against that.
- Not in the price: the 12 V battery or supply, the PC, the tools.

## Measure the board and the bought parts

The box was drawn from the maker's drawing of the board marked V1.0. The holes of a V1.3 may be elsewhere. All the sizes are at the top of [`controller_box.py`](../cad/controller_box.py).

| Size | In the box | Where it comes from |
|---|---|---|
| Board | 90.0 × 67.0 mm | figure on the maker's drawing |
| Holes | 4 of 3.2 mm, on 83.5 × 60.5 mm | figure on the maker's drawing |
| USB socket, USB-B | middle at 13.8 mm from the edge of the MOT connectors | figure on the maker's drawing |
| USB socket and antenna stick out of the board | 2.1 and 6.1 mm | read by eye on the drawing, ± 0.5 mm |
| Place of the connectors and drivers | see the picture of the [open box](build.md#wiring) | read by eye on the drawing, ± 0.5 mm |
| Board thickness | 1.6 mm | **assumed** |
| Height of the parts and plugs above the board | 15 mm at most, 16 mm free under the fan | **assumed** |
| Height of the two upright blade fuses beside `PWR IN`, under the corner of the fan | 16 mm at most, or the lid stays open. 14 to 21 mm | **estimated** from a photo of a V1.0. This box was drawn without them |
| Moulded end of your USB-B plug | opening 18 mm wide, 15 mm high at full width | **assumed** |
| Holes for the sockets AZ, ALT and END | 12.3 mm | 12 mm on a shop page |
| Hole for the gland | 12.8 mm | 12.5 to 12.7 mm on shop pages |
| Hole for the main switch | 6.3 mm | **assumed** |
| Hole for the START button | 12.3 mm. The button may be 17.5 mm wide outside and 22 mm deep behind the wall | hole 12 mm on a shop page, depth **assumed** |
| Relay | 28.5 mm wide and high at most | data sheets: 22 to 26.2 mm |
| Socket of the relay | 34 mm wide and 28 mm high at most. **Relay and socket together: 52 mm long at most** | data sheets, the length together is **assumed** |
| Hole for the inserts | 4.0 mm | **assumed**, follow the maker of your inserts |

### Measure one end switch

Measure one real switch PB-K09 with the caliper **before you print PB-P05, PB-P15, PB-P16 and PB-P18.** Two of its sizes, the hinge of the lever and the height of the lever sheet, are not in the data sheet: we read them off its picture. "High" means above the middle of the two holes, toward the lever. "Along" means from the middle of the hole nearer the hinge.

| Size of the switch | In our parts | Still good |
|---|---|---|
| Middle to middle of the two holes | 9.5 mm | ± 0.2 mm (estimate) |
| Body, length × thickness | 19.8 × 6.4 mm | ± 0.2 mm (estimate) |
| Middle of the roller, along the body | 14.5 mm | ± 0.5 mm |
| Diameter of the roller | 4.8 mm | ± 0.4 mm |
| Top of the roller when the contact clicks | 14.5 mm high | 13.7 to 15.3 mm |
| Outer side of the lever sheet, when it lies parallel to the body | 8.5 mm high | 8.3 to 8.6 mm |
| Hinge of the lever | 3.3 mm behind the hole, 5.95 mm high | ± 1 mm |

The last column is calculated with one wrong size at a time. If a size of yours is outside, change it at the top of [`end_switches.py`](../cad/end_switches.py) and export the parts again. If you cannot do that, open an [issue](https://github.com/polvinc/HEMY/issues) with your sizes before you print.

## Printing

10 models, 10 pieces, about 5.5 EUR of filament. Download the [STL files](../downloads/HEMY-Polar-Base_NOT-TESTED_2-printing-motors_STL.zip?raw=true), for your own printer or for a service that prints with filament. They lie the right way for the print. The [STEP files](../downloads/HEMY-Polar-Base_NOT-TESTED_2-printing-motors_STEP.zip?raw=true) do not: they are for nylon powder, which has no print direction.

**Print last:** first [measure the board and the bought parts](#measure-the-board-and-the-bought-parts) and [one end switch](#measure-one-end-switch).

PETG or ASA, 5 walls, except the box and its lid. No layer height and no infill are given for the others. "As the file lies" speaks of the STL file.

<!-- zip: 2-printing-motors -->
| | Ref | Qty | Part | Material | Size, mm | How to print | Files |
|---|---|---|---|---|---|---|---|
| <img src="../pictures/parts/PB-P04.png" width="110" alt="Azimuth pulley"> | PB-P04 | 1 | Azimuth pulley | PETG or ASA | 30.0 × 30.0 × 10.2 | 48 belt teeth. As the file lies. Try the belt first | [STL](../stl/PB-P04%20Azimuth%20pulley.stl?raw=true), [STEP](../step/PB-P04%20Azimuth%20pulley.step?raw=true) |
| <img src="../pictures/parts/PB-P05.png" width="110" alt="Azimuth belt cover"> | PB-P05 | 1 | Azimuth belt cover | PETG or ASA | 55.3 × 62.5 × 12.0 | As the file lies. It also carries the altitude switch | [STL](../stl/PB-P05%20Azimuth%20belt%20cover.stl?raw=true), [STEP](../step/PB-P05%20Azimuth%20belt%20cover.step?raw=true) |
| <img src="../pictures/parts/PB-P06.png" width="110" alt="Altitude belt cover"> | PB-P06 | 1 | Altitude belt cover | PETG or ASA | 42.7 × 44.6 × 15.0 | As the file lies | [STL](../stl/PB-P06%20Altitude%20belt%20cover.stl?raw=true), [STEP](../step/PB-P06%20Altitude%20belt%20cover.step?raw=true) |
| <img src="../pictures/parts/PB-P08.png" width="110" alt="Tension hook"> | PB-P08 | 1 | Tension hook | PETG or ASA | 38.0 × 24.4 × 3.3 | A tool, for the luggage scale. As the file lies | [STL](../stl/PB-P08%20Tension%20hook.stl?raw=true), [STEP](../step/PB-P08%20Tension%20hook.step?raw=true) |
| <img src="../pictures/parts/PB-P13.png" width="110" alt="Controller box"> | PB-P13 | 1 | Controller box | PETG or ASA. In the sun: ASA | 180 × 113 × 36 | Floor down. 0.2 mm layers, 6 walls of 0.4 mm, **no support** | [STL](../stl/PB-P13%20Controller%20box.stl?raw=true), [STEP](../step/PB-P13%20Controller%20box.step?raw=true) |
| <img src="../pictures/parts/PB-P14.png" width="110" alt="Controller lid"> | PB-P14 | 1 | Controller lid | PETG or ASA. In the sun: ASA | 180 × 89 × 4.9 | **Outer face down.** 0.2 mm layers, 6 walls of 0.4 mm, **no support** | [STL](../stl/PB-P14%20Controller%20lid.stl?raw=true), [STEP](../step/PB-P14%20Controller%20lid.step?raw=true) |
| <img src="../pictures/parts/PB-P15.png" width="110" alt="Azimuth switch block"> | PB-P15 | 1 | Azimuth switch block | PETG or ASA | 44.6 × 27.9 × 28.9 | South face down, as in the file. No support | [STL](../stl/PB-P15%20Azimuth%20switch%20block.stl?raw=true), [STEP](../step/PB-P15%20Azimuth%20switch%20block.step?raw=true) |
| <img src="../pictures/parts/PB-P16.png" width="110" alt="Nut bar"> | PB-P16 | 1 | Nut bar | PETG or ASA | 16.3 × 6.2 × 2.8 | For PB-P15. Nut pockets up | [STL](../stl/PB-P16%20Nut%20bar.stl?raw=true), [STEP](../step/PB-P16%20Nut%20bar.step?raw=true) |
| <img src="../pictures/parts/PB-P17.png" width="110" alt="Pressure pad"> | PB-P17 | 1 | Pressure pad | PETG or ASA | 9.5 × 17.7 × 2.0 | For PB-P15. As the file lies | [STL](../stl/PB-P17%20Pressure%20pad.stl?raw=true), [STEP](../step/PB-P17%20Pressure%20pad.step?raw=true) |
| <img src="../pictures/parts/PB-P18.png" width="110" alt="Switch cam with pointer"> | PB-P18 | 1 | Switch cam with pointer | PETG or ASA | 57.4 × 55.0 × 15.6 | Outer face down | [STL](../stl/PB-P18%20Switch%20cam%20with%20pointer.stl?raw=true), [STEP](../step/PB-P18%20Switch%20cam%20with%20pointer.step?raw=true) |

**At JLC3DP** there is no PETG, and [small parts are refused in ASA](../../../mount/order/2-printing.md#at-jlc3dp) (read in December 2026):

| Parts of the motors | At JLC3DP |
|---|---|
| PB-P05, PB-P06, PB-P13, PB-P18 | ASA |
| PB-P15 | 44.6 × 27.9 × 28.9 mm, just under the rule for ASA. Try it: if the web page refuses it, print it yourself |
| PB-P04 | print it yourself: a service gives ± 0.3 mm, and the belt teeth need better |
| PB-P08, PB-P14, PB-P16 | refused in ASA: less than 10 mm thick. Nylon is accepted, but nobody has checked these parts in nylon. The lid PB-P14 is large and thin: it could bend |
| PB-P17 | refused in ASA and in nylon: a little less than 2 mm thick. It is a plain rectangle: cut it from a plastic sheet of 2 mm, 9.5 × 17.7 mm |

**Your own printer is the simplest:** all ten parts fit on it, in PETG or ASA.

- **No carbon or metal in the filament of the box:** the Wi-Fi antenna is behind the wall.
- The box fits an Ultimaker 2, S7 or S8.
- PB-P04 has belt teeth like PB-P01: before you print it, do the [belt test](../order.md#motors-one-day-test-the-belt-teeth-first) with the belt of 180 mm.

Text for a printing service:

<!-- text: 2-printing-motors -->
```text
One piece of each STL file, printed as it lies. PETG or ASA, 5 walls. No support for PB-P15.
PB-P13 and PB-P14 (box and lid): 0.2 mm layers, 6 walls of 0.4 mm, no support, no carbon or metal in the filament.
```

**Next:** [Build the motors](build.md), starting with the [box](build.md#print-the-box).
