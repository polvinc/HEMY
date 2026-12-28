# Order the motors of the Polar Base Light

[All upgrades](../../upgrades/README.md) · [Polar Base Light](../README.md) · [Motors](README.md) · **Order** · [Build](build.md) · [Use](use.md) · [Firmware](../firmware/README.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

| | What | About, EUR | File to send |
|---|---|---|---|
| 0 | **Measure your tripod head and your telescope:** [will the motors have room?](README.md#is-it-for-me) Then [both wheels of the base](../build.md#measure-both-wheels): 30 N at most on the cord | - | - |
| 1 | [Ask which version of the board](#which-board) the shop sells | - | - |
| 2 | [Print](#printing) the box and the sleeve | filament: in the 150 | [STL](../downloads/HEMY-Polar-Base-Light_NOT-TESTED_3-printing-motors_STL.zip?raw=true), [STEP](../downloads/HEMY-Polar-Base-Light_NOT-TESTED_3-printing-motors_STEP.zip?raw=true) |
| 3 | [Buy the parts](#shops) | 150 | - |

No metal part to have made. The base must be the present one: drawings of the fourth issue.

**Order the motors, the bracket, the plate and the belts together with the base if you can:** the yoke needs two threads at the places of the real bracket, and the belt of the altitude goes in when you build the yoke.

**For the altitude motor above 47.8° of latitude,** saw one more rod PL-H14 from the same bar of 1 m: **113 mm.** Its name is 104.

## Which board?

> [!CAUTION]
> **Ask before you order.** The firmware has one build for a board **V1.3** and one for a **V1.0**. With the wrong one, the settings of the motors do not reach the drivers. The maker's page still gives V1.0 as the latest version, and we have seen no drawing of a V1.3.

The version is printed large in the middle of the board, for example "E4 V1.0".

| | V1.0 | V1.3 |
|---|---|---|
| Where our facts come from | drawing, schematic and photo of the maker | only the name and one pin, in the source of OAPA. We found no drawing and no schematic |
| Serial line to the drivers | GPIO 21 and 22, **and two jumper caps** that join SCL and SDA to the pins beside them, near the ESP32 | GPIO 15, as in OAPA 1.3.7 |
| Build of the firmware | `hemy_light_e4_v10` | `hemy_light_e4_v13` |
| Small resistors beside the motor sockets | the schematic says 0.22 Ω. The photo looks like 0.11 Ω, but it is blurred | not known |
| Works from the USB cable alone | no | not known |

**Ask the seller before you order:**

> Which version is printed on the board, V1.0 or V1.3? Please send a photo of the board you will ship. Are the resistors beside the motor sockets marked R110 or R220? Is the antenna on the board?

**The small resistors beside the motor sockets must be marked R110.** With R220, the drivers give 0.96 A at most: not enough. The schematic of the V1.0 says 0.22 Ω, its photo looks like 0.11 Ω: only the seller can tell.

**Cheaper, not tested, not drawn:** an ESP32 board (9 EUR) with two plug-in drivers BIGTREETECH TMC2209 (7 EUR each) on a carrier board that you solder. On paper it takes the build for V1.0 without a change. About 15 EUR less.

## Printing

3 models, 3 pieces. PETG or ASA, 5 walls, no support. Nothing printed holds a motor. The sleeve PL-P16 is only for the rod 104: print it solid.

<!-- zip: 3-printing-motors -->
| | Ref | Qty | Part | Material | Size, mm | How to print | Files |
|---|---|---|---|---|---|---|---|
| <img src="../pictures/parts/PL-P13.png" width="110" alt="Controller box"> | PL-P13 | 1 | Controller box | PETG or ASA | 124 × 110 × 34 | Floor down. **[Measure your board first](build.md#box-and-wiring)** | [STL](../stl/PL-P13%20Controller%20box.stl?raw=true), [STEP](../step/PL-P13%20Controller%20box.step?raw=true) |
| <img src="../pictures/parts/PL-P14.png" width="110" alt="Controller lid"> | PL-P14 | 1 | Controller lid | PETG or ASA | 124 × 88.8 × 4.9 | Outer face down | [STL](../stl/PL-P14%20Controller%20lid.stl?raw=true), [STEP](../step/PL-P14%20Controller%20lid.step?raw=true) |
| <img src="../pictures/parts/PL-P16.png" width="110" alt="Motor stop sleeve"> | PL-P16 | 1 | Motor stop sleeve | PETG or ASA | 13 × 13 × 12.2 | Upright, solid | [STL](../stl/PL-P16%20Motor%20stop%20sleeve.stl?raw=true), [STEP](../step/PL-P16%20Motor%20stop%20sleeve.step?raw=true) |

Text for a printing service:

<!-- text: 3-printing-motors -->
```text
One piece of each STL file, printed as it lies, without support. PETG or ASA, no carbon filler, 5 walls. The small sleeve: solid.
```

## Shops

EUR with French VAT. "Read" = on the page of the shop on 26 December 2026. The others are our estimates.

### Motors, belts and what holds them

| Ref | Buy | Part, exact size | Where it goes | EUR |
|---|---|---|---|---|
| PL-K01 | 2 | Motor NEMA 17, body 40, **0.45 N·m at 1.5 A**, 1.8° per step, shaft 5 × 24 with a flat of 15, lead of 1 m fixed to it: [StepperOnline 17HS15-1504S-X1](https://www.omc-stepperonline.com/fr/nema-17-bipolaire-45ncm-63-74oz-in-1-5a-42x42x39mm-4fils-17hs15-1504s-x1). Read: 11.30 each from the warehouse in Germany, without customs, or 8.31 from China. **[Not the one of the Quiet kit](README.md#main-figures-calculated)** | One per axis | 22.6 |
| PL-K02 | 2 | [GT2 pulley](https://www.aliexpress.com/item/1005008534249669.html), **16 teeth, bore 5**, belt 6, 16 long, 13 outside, two set screws. Read | On the motors | 2.0 |
| PL-K03 | 1 | [Closed GT2 belt](https://www.aliexpress.com/item/1005007183774308.html), 6 wide, **188 mm**. Read | Azimuth | 1.7 |
| PL-K24 | 1 | [Closed GT2 belt](https://www.aliexpress.com/item/1005004685071461.html), 6 wide, **144 mm**, sold by two. Read | Altitude | 1.7 |
| PL-K21 | 1 | [L bracket for a NEMA 17 motor](https://www.aliexpress.com/item/1005006692606173.html), machined aluminium, 42.5 × 42.5, two screws 20 apart through its foot. Read | Altitude motor on the yoke | 4.5 |
| PL-K23 | 1 | [Flat plate for a NEMA 17 motor](https://www.aliexpress.com/item/1005005479621698.html), OpenBuilds type, 82 × 39.5 × 3. Read | Azimuth motor | 3.5 |
| PL-K18 | 3 | [Aluminium spacer](https://www.aliexpress.com/item/1005003491862942.html), 8 outside, **25 long,** for M4, sold by ten. Read | Between plate and west cheek | 4.9 |
| PL-K19 | 3 | [Screw M4 × 35](https://www.aliexpress.com/item/1005002320975566.html), 12.9, sold by twenty. Read. Not longer: it would come out inside the cheek | Plate on the west cheek | 4.1 |
| PL-K22 | 2 | Screw M5 × 16, same page, sold by ten. Read | Bracket on the yoke | 3.4 |
| PL-K20 | 9 | Washer M4, 0.8 thick | Between plate and spacer | 0.5 |
| PL-K27 | 4 | **Small** washer M5, 9 outside, 1 thick (DIN 433). One of 10 touches the bracket | Under PL-K22 | 0.5 |
| PL-K25 | 2 | Shims 5 × 10, 0.7 to 0.8 mm in all: cut them from sheet or from thin washers | Between bracket and yoke | 0.5 |
| PL-K26, PL-K07 | 4 + 4 | Button screws, M3 × 6 for the bracket and M3 × 8 for the plate. Your bracket may come with some. The pack PL-H47 of the base has four M3 × 6 left | Motors | 1 |

### Board, box and cables

Search for the exact size: no shop link is known.

| Ref | Buy | Part, exact size | Where it goes | EUR |
|---|---|---|---|---|
| PL-K04 | 1 | Board **FYSETC E4**, antenna on the board. Read from 39 to 51 EUR. **[Which one?](#which-board)** | Controller box | 42 |
| PL-K10 | 1 | Small toggle switch, 3 A or more at 12 V, neck M6 | Main switch, in the box | 3 |
| PL-K11 | 1 | 12 V lead, 2 × 0.75 mm², about 2 m, with an in-line fuse holder, a **3 A** fuse, and a plug for your battery that fits **only one way round** | Battery to box | 12 |
| PL-K12 | 8 | Self-tapping screw for plastic, 3 mm: 4 of 8 mm for the board, 4 of 10 mm for the lid | Controller box | 1 |
| PL-K13 | 2 | Hook-and-loop strap, 25 mm wide, long enough for your tripod leg | Box on the leg | 2 |
| PL-K14 | 10 | Cable tie, 2.5 mm wide, and 3 of 3.6 mm | Leads | 1 |
| PL-K15 | 2 | Heat sink 9 × 9 × 5 mm with thermal tape. Some boards come with them | Drivers X and Y | 1.5 |
| PL-K16 | 1 | USB cable, type A to B | PC to box | 4 |
| PL-K17 | 2 | Jumper cap, 2.54 mm. **Only for a board V1.0,** not in the sum | [Serial line of the drivers](#which-board) | - |
| - | - | Two plugs JST-XH, 4 pins, for the leads of the motors, if your board has these sockets | Motor to board | 2 |
| - | - | 150 g of filament, wire, heat-shrink tubing | - | 5 |

**Sum: about 150 EUR,** with about 28 for shipping and duty (our estimate). [Each category of goods from outside the EU costs 5 EUR](../order.md#aliexpress). You may have the lead, the fuse and the USB cable already.

**The lead of the motors is 1 m long.** From the motors to the box, count 0.8 m with a loop for the dew. Longer: solder a piece of cable of 4 × 0.5 mm² in between, and never leave a joint hanging free.

**Only if the [heat test](build.md#first-power-up-motors-on-the-table) asks for it:** a fan 40 × 40 × 10 mm, 12 V, with four screws M3x16 and nuts. About 7 EUR.

### Measure the bought parts

| Ref | Must be, mm | If not |
|---|---|---|
| PL-K21 | From the middle of the motor to the face of the foot: 21.25. From the face of the motor to the screws of the foot: 9 | Another thickness of the shims PL-K25: the belt decides. More than 1 mm of difference: ask in an [issue](https://github.com/polvinc/HEMY/issues) |
| PL-K23 | Holes 5.1 in rows, at 32.5 and 52.5 from the middle of the motor. Slots for the motor screws | Lay it on the west cheek first: three of its holes must meet the three M4 threads |
| PL-K01 | Shaft 24 long, body 40 | A longer body hangs lower beside the tripod head |

**Next:** [Build and test the motors](build.md).
