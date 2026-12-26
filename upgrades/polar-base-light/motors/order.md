# Order the motors of the Polar Base Light

[All upgrades](../../README.md) · [Polar Base Light](../README.md) · [Motors](README.md) · **Order** · [Build](build.md) · [Use](use.md) · [Firmware](../../polar-base/firmware/README.md#the-polar-base-light)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

| | What | About, EUR | File to send |
|---|---|---|---|
| 0 | **Measure your tripod head:** [will the motors fit above it?](README.md#is-it-for-me) | - | - |
| 1 | [Ask which version of the board](#which-board) the shop sells | - | - |
| 2 | [Print](#printing) the pinion first, then the other parts | filament: in the 135 | [STL](../downloads/HEMY-Polar-Base-Light_NOT-TESTED_3-printing-motors_STL.zip?raw=true), [STEP](../downloads/HEMY-Polar-Base-Light_NOT-TESTED_3-printing-motors_STEP.zip?raw=true) |
| 3 | [Buy the parts](#shops) | 135 | - |

No metal part to have made. The base itself must be the present one: the yoke PL-B05 with two 4.5 mm holes, the wheel PL-P01 and the knob PL-P02 with teeth.

## Which board?

> [!CAUTION]
> **Ask before you order.** The firmware has one build for a board **V1.3** and one for a **V1.0**. The [older order page](../../polar-base/motors/order.md#before-you-buy-which-board-version) explains the difference and gives the question for the seller.

**The small resistors beside the motor sockets must be marked R110.** With R220, the drivers give 0.96 A at most: not enough for the altitude. The schematic of the V1.0 says 0.22 Ω, its photo looks like 0.11 Ω: only the seller can tell.

**Cheaper, not tested, not drawn:** an ESP32 board (9 EUR) with two plug-in drivers BIGTREETECH TMC2209 (7 EUR each) on a carrier board that you solder. On paper it takes the build for V1.0 without a change. About 120 EUR in place of 135.

## Printing

7 models, 7 pieces. PETG or ASA, 5 walls, no support. No printed part of the kit holds the telescope.

<!-- zip: 3-printing-motors -->
| | Ref | Qty | Part | Material | Size, mm | How to print | Files |
|---|---|---|---|---|---|---|---|
| <img src="../pictures/parts/PL-P07.png" width="110" alt="Motor pinion"> | PL-P07 | 1 | Motor pinion | PETG or ASA | 18 × 18 × 31 | As the file lies: hand knob down. Layers of 0.12 mm, solid. PA12 (SLS) is good too | [STL](../stl/PL-P07%20Motor%20pinion.stl?raw=true), [STEP](../step/PL-P07%20Motor%20pinion.step?raw=true) |
| <img src="../pictures/parts/PL-P08.png" width="110" alt="Altitude motor bracket"> | PL-P08 | 1 | Altitude motor bracket | PETG or ASA | 68 × 36.5 × 34 | As the file lies: motor face down | [STL](../stl/PL-P08%20Altitude%20motor%20bracket.stl?raw=true), [STEP](../step/PL-P08%20Altitude%20motor%20bracket.step?raw=true) |
| <img src="../pictures/parts/PL-P09.png" width="110" alt="Nut strip"> | PL-P09 | 1 | Nut strip | PETG or ASA | 56 × 9.1 × 4.8 | As the file lies: nut pockets up | [STL](../stl/PL-P09%20Nut%20strip.stl?raw=true), [STEP](../step/PL-P09%20Nut%20strip.step?raw=true) |
| <img src="../pictures/parts/PL-P10.png" width="110" alt="Azimuth motor bracket"> | PL-P10 | 1 | Azimuth motor bracket | PETG or ASA | 24.8 × 42.7 × 41.3 | As the file lies: north side down | [STL](../stl/PL-P10%20Azimuth%20motor%20bracket.stl?raw=true), [STEP](../step/PL-P10%20Azimuth%20motor%20bracket.step?raw=true) |
| <img src="../pictures/parts/PL-P11.png" width="110" alt="Clamp plate"> | PL-P11 | 1 | Clamp plate | PETG or ASA | 20.5 × 16.6 × 8 | Flat, **solid** | [STL](../stl/PL-P11%20Clamp%20plate.stl?raw=true), [STEP](../step/PL-P11%20Clamp%20plate.step?raw=true) |
| <img src="../pictures/parts/PL-P13.png" width="110" alt="Controller box"> | PL-P13 | 1 | Controller box | PETG or ASA | 124 × 110 × 34 | Floor down. **[Measure your board first](build.md#box-and-wiring)** | [STL](../stl/PL-P13%20Controller%20box.stl?raw=true), [STEP](../step/PL-P13%20Controller%20box.step?raw=true) |
| <img src="../pictures/parts/PL-P14.png" width="110" alt="Controller lid"> | PL-P14 | 1 | Controller lid | PETG or ASA | 124 × 88.8 × 4.9 | Outer face down | [STL](../stl/PL-P14%20Controller%20lid.stl?raw=true), [STEP](../step/PL-P14%20Controller%20lid.step?raw=true) |

There is no PL-P12. Text for a printing service:

<!-- text: 3-printing-motors -->
```text
One piece of each STL file, printed as it lies, without support. PETG or ASA, no carbon filler, 5 walls. PL-P07 is a small gear: 0.12 mm layers, solid. PL-P11: solid.
```

## Shops

Search for the exact size: no shop link is known. EUR with French VAT. "Read" = on a shop page in December 2026, the others are our estimates.

| Ref | Buy | Part, exact size | Where it goes | EUR |
|---|---|---|---|---|
| PL-K01 | 2 | Motor NEMA 17, body 38 to 40 mm long, **0.42 to 0.45 N·m at 1.5 A**, shaft 5 mm, 22 to 24 mm long, **with a flat at least 15 mm long**, plug on the motor. Read: 0.41 N·m at 1.7 A for 10.50 EUR: it works too, with [other currents](build.md#currents) | One per axis | 22 |
| PL-K02 | 1 | GT2 pulley, 16 teeth, bore 5 mm, for a belt 6 mm wide, 14 mm long, 13 mm outside, two set screws. Read at 0.80 and 2.50 EUR | Azimuth motor | 2.5 |
| PL-K03 | 1 | Closed GT2 belt, 6 mm wide, **180 mm**. Read at three shops | Azimuth | 3.5 |
| PL-K04 | 1 | Board **FYSETC E4**, antenna on the board. Read from 39 to 51 EUR. **[Which one?](#which-board)** | Controller box | 42 |
| PL-K05 | 2 | Motor lead, 1 to 1.5 m, with the plug of your motor (often JST-PH, 6 pins) at one end and JST-XH, 4 pins, at the other | Motor to board | 5.5 |
| PL-K06 | 1 | Set screw M3x5, flat point, and 1 nut M3 | Pinion | 0.5 |
| PL-K07 | 6 | Socket screw M3x8, and 2 washers M3, 7 mm outside | Motors | 1 |
| PL-K08 | 4 | Socket screw M4, class 8.8: **2 of 30 mm and 2 of 35 mm** | 30 mm: yoke. 35 mm: west cheek | 1 |
| PL-K09 | 4 | Nut M4, 3.2 mm high | On these screws | 0.5 |
| PL-K10 | 1 | Small toggle switch, 3 A or more at 12 V, neck M6 | Main switch, in the box | 3 |
| PL-K11 | 1 | 12 V lead, 2 × 0.75 mm², about 2 m, with an in-line fuse holder, a **3 A** fuse, and a plug for your battery that fits **only one way round** | Battery to box | 12 |
| PL-K12 | 8 | Self-tapping screw for plastic, 3 mm: 4 of 8 mm for the board, 4 of 10 mm for the lid | Controller box | 1 |
| PL-K13 | 2 | Hook-and-loop strap, 25 mm wide, long enough for your tripod leg | Box on the leg | 2 |
| PL-K14 | 10 | Cable tie, 2.5 mm wide, and 3 of 3.6 mm | Leads | 1 |
| PL-K15 | 2 | Heat sink 9 × 9 × 5 mm with thermal tape. Some boards come with them | Drivers X and Y | 1.5 |
| PL-K16 | 1 | USB cable, type A to B | PC to box | 4 |
| - | - | 185 g of filament, wire, heat-shrink tubing | - | 6 |
| - | - | Shipping of about four small orders, and 3 EUR of customs duty | - | 26 |

**Sum: about 135 EUR.** You may have the lead, the fuse and the USB cable already.

**Only if the [heat test](build.md#first-power-up-motors-on-the-table) asks for it:** a fan 40 × 40 × 10 mm, 12 V, with four screws M3x16 and nuts. About 7 EUR.

**Next:** [Build and test the motors](build.md).
