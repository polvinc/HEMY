# HEMY v2.0 – Bill of materials (BOM)

Everything you need to build one HEMY v2.0 mount: machined parts, printed parts, purchased parts, boards, screws and tools.

**Total: about $830 to $855 for one mount**, before shipping, tax, screws and a few parts that have no price yet. See [Total cost](#total-cost).

<img src="pictures/2025-HEMY_disassembled-01.jpg" width="800" alt="All the parts of a HEMY v2.0 mount laid out before assembly">

*Parts of an early build. The current saddle (A09) has 11 screw holes, nine of which take a screw. The one in the photo is an earlier version with fewer holes.*

## Contents

- [Before you order](#before-you-order)
- [1. Machined parts](#1-machined-parts-aluminium)
- [2. 3D-printed parts](#2-3d-printed-parts)
- [3. Purchased parts](#3-purchased-parts)
- [4. Boards and electronics](#4-boards-and-electronics)
- [5. Screws, nuts and washers](#5-screws-nuts-and-washers)
- [6. Tools and consumables](#6-tools-and-consumables)
- [Total cost](#total-cost)
- [Still to be confirmed](#still-to-be-confirmed)

## Before you order

- **No.** is the balloon number on the [v2.0 drawing](../../hardware/drawings/v2.0/pdf/HEMY2-MainDrawing.pdf). A dash means that the part is not on the drawing.
- **Ref** is the name used in the [assembly guide](Assembly.md).
- **Prices** are in US dollars, without shipping or tax. *Unit* is for one piece, *Total* is for one mount. They are the author's estimates from March to June 2025, unless a line says otherwise.
- **Links** to AliExpress date from 2025. Check the size and the option that you select before you pay.
- **"To be confirmed"** marks what is not documented yet. If you know the answer, please [tell us](https://github.com/polvinc/HEMY/discussions).
- **Upgrade kits.** The [v2.x kits](../kits/README.md) replace some of these parts, such as the output flange (A11) or the saddle (A09). They are designed but not built or tested yet. This page describes the v2.0 base mount only.

## 1. Machined parts (aluminium)

Recommended supplier: [jlccnc.com](https://jlccnc.com/). The STEP files are in [hardware/step/v2.0](../../hardware/step/v2.0). The complete assembly is in [ASM_HEMY2.step.zip](../../hardware/step/v2.0/ASM_HEMY2.step.zip).

| No. | Ref | Qty | Description | Unit | Total | File |
|---|---|---|---|---|---|---|
| 1 | A01 | 1 | Main frame A (RA side) | $19 | $19 | [STEP](../../hardware/step/v2.0/HEMY2%20-%20Main%20frame%20A.step) |
| 2 | A02 | 1 | Main frame B (DEC side) | $21 | $21 | [STEP](../../hardware/step/v2.0/HEMY2%20-%20Main%20frame%20B.step) |
| 3 | A03 | 1 | Lateral plate A (with the viewfinder holes) | $10 | $10 | [STEP](../../hardware/step/v2.0/HEMY2%20-%20Lateral%20A.step) |
| 4 | A04 | 1 | Lateral plate B | $10 | $10 | [STEP](../../hardware/step/v2.0/HEMY2%20-%20Lateral%20B.step) |
| 5 | A05 | 1 | Top plate | $10 | $10 | [STEP](../../hardware/step/v2.0/HEMY2%20-%20Top%20plate.step) |
| 6 | A06 | 1 | Bottom plate | $10 | $10 | [STEP](../../hardware/step/v2.0/HEMY2%20-%20Bottom%20plate.step) |
| 7 | A07 | 2 | Brake support | $10 | $20 | [STEP](../../hardware/step/v2.0/HEMY2%20-%20Brake%20support.step) |
| 8 | A08 | 2 | Motor support | $17 | $34 | [STEP](../../hardware/step/v2.0/HEMY2%20-%20Motor%20Support.step) |
| 9 | A09 | 1 | Vixen/Losmandy saddle ("Dovetail") | $54 | $54 | [STEP](../../hardware/step/v2.0/HEMY2%20-%20Dovetail.step), [drawing](../../hardware/step/v2.0/HEMY2%20-%20Dovetail%20-%20Drawing.pdf) |
| 10 | A10 | 2 | Saddle clamp ("Dovetail Fix") | $17 | $34 | [STEP](../../hardware/step/v2.0/HEMY2%20-%20Dovetail%20Fix.step) |
| 11 | A11 | 1 | Output flange, the RA base ("Output DC base") | $31 | $31 | [STEP](../../hardware/step/v2.0/HEMY2%20-%20Output%20DC%20base.step), [drawing](../../hardware/step/v2.0/HEMY2%20-%20Output%20DC%20Base%20-%20Drawing.pdf) |
| 12 | A12 | 2 | Main pulley, GT2, 70 teeth | $30 | $60 | [STEP](../../hardware/step/v2.0/HEMY2%20-%20Pulley%2070Ts%20CNC.step) |
| – | A13 | 0 or 1 | Brake shaft coupling, optional: see [Brake shaft](#brake-shaft-and-coupling) | to be confirmed | – | [STEP](../../hardware/step/v2.0/HEMY2%20-%20SWB-003-shaft%20coupling.step) |
| | | | **Subtotal without A13** | | **$313** | |

When you order:

1. **Send the PDF drawing with A09 and A11.** The STEP files only show plain holes. The drawings show which ones are threaded (M3, M5 and M6).
2. **Mind the screw holes.** Most clearance holes are drawn at exactly the size of the screw, so a screw may not pass. Ask for 3.2 mm (M3), 4.3 mm (M4), 2.2 mm (the M2 holes of A07) and 5.3 mm (the M5 holes of A03), or open them with a drill.
3. **Choose the alloy.** The files do not give one. The calculations of this project assume 6061-T6.

A variant of A05 without the antenna holes is available: [Top plate without antennas](../../hardware/step/v2.0/HEMY2%20-%20Top%20plate%20without%20antennas.step).

## 2. 3D-printed parts

Covers and a small bracket. They carry no load, so any FDM or resin printer will do. You can also order them from [jlc3dp.com](https://jlc3dp.com/).

| No. | Ref | Qty | Description | Unit | Total | File |
|---|---|---|---|---|---|---|
| 13 | B01 | 1 | Saddle board cover | $1 | $1 | [STEP](../../hardware/step/v2.0/HEMY2%20-%20I3D%20-%20Dovetail%20PCB%20cover.step) |
| 14 | B02 | 1 | GPS cover | $1 | $1 | [STEP](../../hardware/step/v2.0/HEMY2%20-%20I3D%20-%20GPS%20cover.step) |
| 15 | B03 | 1 | GPS antenna bracket | $1 | $1 | [STEP](../../hardware/step/v2.0/HEMY2%20-%20I3D%20-%20Antenna%20Support.step) |
| | | | **Subtotal** | | **$3** | |

Do not print the aluminium parts of section 1: they carry the load.

## 3. Purchased parts

| No. | Ref | Qty | Description | Unit | Total | Where |
|---|---|---|---|---|---|---|
| 16 | C01 | 1 | GT2 pulley, 16 teeth, 5 mm bore, for 6 mm belt | < $1 | < $1 | [AliExpress](https://fr.aliexpress.com/item/32781681772.html) |
| 17 | C02 | 2 | GT2 pulley, 20 teeth, 5 mm bore, for 6 mm belt | < $1 | < $2 | [AliExpress](https://fr.aliexpress.com/item/32781681772.html) |
| 18 | C03 | 1 | GT2 closed belt, 166 mm, 6 mm wide (DEC) | $1 | $1 | [AliExpress](https://fr.aliexpress.com/item/1005007066821495.html) |
| 19 | C04 | 1 | GT2 closed belt, 200 mm, 6 mm wide (RA) | $1 | $1 | [AliExpress](https://fr.aliexpress.com/item/1005007066821495.html) |
| 20 | C05 | 2 | Ball bearing 625ZZ | < $1 | < $2 | [AliExpress](https://fr.aliexpress.com/item/1005006995866051.html) |
| 21 | C06 | 2 | Harmonic reducer ZXK17-100 | $115 | $230 | [AliExpress](https://fr.aliexpress.com/item/1005006525104869.html) |
| 22 | C07 | 2 | NEMA 17 motor 17HM15-0904S, 0.9° per step. Body 39 or 40 mm long: measure it | $20 | $40 | [AliExpress](https://fr.aliexpress.com/item/33017087864.html) |
| 23 | C08 | 1 | Shaft with ground flat, 5 x **40 mm**: see [Brake shaft](#brake-shaft-and-coupling) | < $1 | < $1 | [AliExpress](https://fr.aliexpress.com/item/1005004016804299.html) |
| 24 | C09 | 2 | Corner cube 10 x 10 x 6 mm, M3 threads | < $1 | < $2 | [AliExpress](https://fr.aliexpress.com/item/1005005387777809.html) |
| 25 | C10 | 8 | Corner cube 12 x 12 x 12 mm, M4 threads | < $1 | < $8 | [AliExpress](https://fr.aliexpress.com/item/1005007257652761.html) |
| 26 | C11 | 6 | Hex spacer M3, 21 mm, male-female, **4 mm** male thread | < $1 | < $6 | [AliExpress](https://fr.aliexpress.com/item/1005005462128073.html) |
| 27 | C12 | 3 | Hex spacer M3, 19 mm, female-female | < $1 | < $3 | [AliExpress](https://fr.aliexpress.com/item/1005006049595637.html) |
| 28 | C13 | 3 | Hex spacer M3, 8 mm, female-female | < $1 | < $3 | [AliExpress](https://fr.aliexpress.com/item/1005006049595637.html) |
| 29 | C14 | 1 | Carrying handle, 88 mm between holes, Mentor 3270.0883 | $15 | $15 | [Farnell 4216398](https://ie.farnell.com/mentor/3270-0883/handle-steel-88mm-ctrs-black/dp/4216398) |
| 30 | C15 | 1 | Brake SWB-003, NEMA 11 size, 24 V | $55 | $55 | [AliExpress](https://fr.aliexpress.com/item/1005006548662343.html) |
| 31 | C16 | 1 | Antenna cable, U.FL to SMA female, 15 cm | $2 | $2 | [AliExpress](https://fr.aliexpress.com/item/32806195194.html) |
| 32 | C17 | 1 | GPS antenna 25 x 25 mm with U.FL cable, TE 2108852-1 | $17 | $17 | [RS 235-1412](https://uk.rs-online.com/web/p/gps-antennas/2351412) |
| 33 | C18 | 1 | Vixen plate, 80 mm long | $10 | $10 | [AliExpress](https://fr.aliexpress.com/item/1005008496465572.html) |
| 34 | C19 | 1 | 2.4 GHz Wi-Fi antenna, right angle | $17 | $17 | [RS 124-8672](https://uk.rs-online.com/web/p/wifi-antennas/1248672) |
| 35 | C20 | 2 | Clamping knob M6 x 40 mm, less than 28 mm in diameter | $1 | $2 | [AliExpress](https://fr.aliexpress.com/item/1005003126830447.html) |
| 36 | C21 | 1 | Viewfinder support, Neewer LS-15 type (optional) | $16 | $16 | [AliExpress](https://fr.aliexpress.com/item/1005005998174975.html) |
| – | C22 | 2 | Spring, 8 mm outside, 0.8 mm wire, 25 mm long, one per knob | $1 | $2 | [AliExpress](https://fr.aliexpress.com/item/1005001408406253.html) |
| – | C23 | 1 | Hex spacer M3, 11 mm, male-female, 6 mm male thread, 5.5 mm across flats, for the USB adapter PCB09 | to be confirmed | – | – |
| | | | **Subtotal** | | **$408, plus at most $28** for the lines marked "<", without C23 | |

Points to check:

- **C11:** the 4 mm thread screws into the motor. A longer thread may touch the bottom of the hole before the spacer is tight.
- **C23:** only needed with PCB09. Measure the gap between the adapter and the main board first, as in step 15 of the guide: 11.2 mm expected.
- **C16 and C19: the two connectors must match.** RS 124-8672 is a *reverse-polarity* SMA antenna (RP-SMA). It screws onto a plain SMA cable, but the centre contacts do not touch. Choose both in SMA, or both in RP-SMA. One must have a pin in the centre, the other a hole.
- **C16:** 15 cm is long enough. The route given in step 15.2 of the guide needs 122 to 130 mm (calculated).
- **C20:** keep the diameter under 28 mm. In the CAD, a 32 mm knob passes only 1.3 mm above the screw heads of the frame.

### Brake shaft and coupling

This applies to parts C08, C15 and A13.

**Shaft length: 40 mm.** The CAD, the drawing and the latest version of this list agree. Older versions of the guide said 45 mm: such a shaft would stick out about 2 mm past the end of the brake and could touch the DEC motor (calculated).

**Shaft flat.** The hub supplied with the SWB-003 brake needs a flat that leaves 4.0 mm of shaft thickness. The shaft sold on AliExpress has 4.5 mm. There are two solutions:

1. **Keep the original hub (recommended).** Grind the flat 0.5 mm deeper, over the full length of the shaft. The hub has a pressure screw that stops it from sliding. You do not need A13.
2. **Use A13 with the shaft as delivered.** A13 has no screw, so it can slide along the shaft. According to the CAD, it could slide far enough for the brake to stop holding. Put a 2.5 mm spacer, never more than 3 mm, between the bearing and A13, and use threadlocker. This has not been tested. A printed A13 has not been tested either.

## 4. Boards and electronics

### Boards and modules

| No. | Ref | Qty | Description | Unit | Total | Where |
|---|---|---|---|---|---|---|
| 37 | PCB01 | 1 | HEMY main board, **HEMY Redux v2.6.5M**, assembled | $25 | $25 | [jlcpcb.com](https://jlcpcb.com/) |
| 38 | PCB02 | 1 | LilyGO T-01 C3, Wi-Fi module | $6 | $6 | [AliExpress](https://fr.aliexpress.com/item/1005007250044931.html) |
| 39 | PCB04 | 1 | SparkFun MicroMod Teensy processor, DEV-16402 | $21 | $21 | [SparkFun](https://www.sparkfun.com/sparkfun-micromod-teensy-processor.html) |
| 40 | PCB05 | 1 | HEMY Brake Driver 1.1, assembled | $16 | $16 | [jlcpcb.com](https://jlcpcb.com/) |
| 41 | PCB06 | 2 | TMC5160 SilentStepStick stepper driver | $14 | $28 | [Farnell 3019059](https://ch.farnell.com/en-CH/trinamic/tmc5160-silentstepstick/breakout-brd-stepper-motor-ctrl/dp/3019059) |
| – | PCB07 | 1 | Saddle board, 12 V and USB-C (**PCB5_2**), optional and experimental | to be confirmed | – | [jlcpcb.com](https://jlcpcb.com/) |
| – | PCB08 | 1 | Base flange DC board, 12 V input in A11 (**PCB5_1**), optional | to be confirmed | – | [jlcpcb.com](https://jlcpcb.com/) |
| – | PCB09 | 1 | USB adapter, connects the saddle USB cable to the main board (**PCB2_1**, "USB pin extender"), optional | to be confirmed | – | [jlcpcb.com](https://jlcpcb.com/) |
| | | | **Subtotal of the priced lines** | | **$96** | |

- **Main board name.** The drawing and older documents call it "TeenAstro HEMY v2.6.5M", because it derives from the TeenAstro Redux board. It is the same board. It runs OnStepX.
- **GPS receiver.** It is an ATGM336H-6N-74 chip, already soldered on the main board. You only buy its antenna (C17).
- **Optional boards.** PCB07 and PCB09 are only needed for the power and USB sockets of the saddle. PCB08 moves the 12 V input into the output flange. Without it, plug the supply into the main board. Never use both 12 V inputs at the same time: they are wired together.

### Files to order the boards

| Ref | Gerber | Parts to mount | Positions |
|---|---|---|---|
| PCB01 | [zip](../../hardware/pcb/v2.0/gerbers/Gerber_HEMY_Redux_v2.6.5M_2025-06-23.zip) | [xlsx](../../hardware/pcb/v2.0/gerbers/BOM_HEMY%20TeenAstro%20Redux%20v2.6.5M_HEMY%20Redux%20v2.6.5M_2025-06-23.xlsx) | [xlsx](../../hardware/pcb/v2.0/gerbers/PickAndPlace_HEMY%20Redux%20v2.6.5M_2025-06-23.xlsx) |
| PCB05 | [zip](../../hardware/pcb/v2.0/gerbers/Gerber_HEMY_Brake_Driver_1.1_2025-04-23.zip) | [xlsx](../../hardware/pcb/v2.0/gerbers/BOM_HEMY%20Brake%20Driver%201.1_HEMY%20Brake%20Driver%201.1_2025-04-23.xlsx) | [xlsx](../../hardware/pcb/v2.0/gerbers/PickAndPlace_HEMY%20Brake%20Driver%201.1_2025-04-23.xlsx) |
| PCB07 | [zip](../../hardware/pcb/v2.0/gerbers/Gerber_PCB5_2_2025-04-23.zip) | [xlsx](../../hardware/pcb/v2.0/gerbers/BOM_ZZ%20-%20DC%20%26%20USB%20Dovetail_PCB5_2_2025-04-23.xlsx) | [xlsx](../../hardware/pcb/v2.0/gerbers/PickAndPlace_PCB5_2_2025-04-23.xlsx) |
| PCB08 | [zip](../../hardware/pcb/v2.0/gerbers/Gerber_PCB5_1_2025-04-23.zip) | none: solder the jack yourself | – |
| PCB09 | [zip](../../hardware/pcb/v2.0/gerbers/old/Gerber_PCB2_1_2025-03-09.zip). **Do not use the April 2025 file:** its ground area is missing, see the [known issues](Wiring.md#known-issues-of-the-boards) | none: solder the pins yourself | – |

Before you pay:

1. **Share the order.** JLCPCB assembles at least two copies of a board. For a single mount, PCB01 and PCB05 cost about $125 more than the prices above (calculated in December 2026).
2. **Check the stock.** On 23 December 2026, four chips seemed to be out of stock at JLCPCB: DPS1135, AP63203, SDB628 and DRV103H.
3. **Plan one small repair.** On this version of the main board, pin 4 of the memory chip U11 is not connected to ground. Bridge pins 3 and 4 with solder before the first use. This was found in the production files, not on a board. Details: item S4 of the [improvement notes](../../analysis/PROPOSITIONS.md) (in French).

### Parts to solder on the boards

JLCPCB does not mount these parts with the files above. The label is the name printed in the schematic. Prices were seen on 23 December 2026, except the switch (2025).

| Ref | Qty | Label | Description | Unit | Total | Where |
|---|---|---|---|---|---|---|
| E01 | 1 | PS1 | Power switch, Multicomp 4US1R102M7RN. The board does not start without it | $3.14 | $3.14 | [Farnell 1550227](https://uk.farnell.com/multicomp/4us1r102m7rn/switch-rocker-spdt-on-on/dp/1550227) |
| E02 | 3 | DC1 | Power jack DC-005-5A-2.0, for a 5.5 x 2.1 mm plug. One each on PCB01, PCB07 and PCB08 | $0.23 | $0.68 | [C381116](https://jlcpcb.com/partdetail/C381116) |
| E03 | 2 | MOT1, MOT2 | Screw terminal, 4 ways, 2.54 mm, DB125-2.54-4P-GN-S | $0.46 | $0.91 | [C918122](https://jlcpcb.com/partdetail/C918122) |
| E04 | 1 | IN1 | **Female** socket, 1 x 2 ways, 2.54 mm, no key, for the internal 12 V cable | to be confirmed | – | – |
| E05 | 4 | RA_TMC, DEC_TMC | Female header, 1 x 8 ways, 2.54 mm, for the two drivers | to be confirmed | – | – |
| E06 | 1 | H2 | Female header, 2 x 4 ways, 2.54 mm, for the Wi-Fi module | $0.11 | $0.11 | [C92271](https://jlcpcb.com/partdetail/C92271) |
| E07 | 1 | U13 | Female header, 2 x 2 ways, 2.54 mm, for PCB09 | $0.08 | $0.08 | [C2977590](https://jlcpcb.com/partdetail/C2977590) |
| E08 | 1 | H1 (PCB09) | Pin header, 2 x 2 ways, 2.54 mm. The USB cable can be soldered directly to USB2 | $0.03 | $0.03 | [C492419](https://jlcpcb.com/partdetail/C492419) |
| E09 | 1 | B1 | Battery holder CR1220-2 (out of stock on 23 December 2026) | $0.24 | $0.24 | [C70381](https://jlcpcb.com/partdetail/C70381) |
| E10 | 1 | B1 | **ML1220 rechargeable** 3 V cell | about $1 | $1 | any supplier |
| E11 | 1 | P1 (PCB05) | Socket 2 x 2 ways, 2.00 mm, surface mount, Würth 62100421821. Send it to JLCPCB, or solder it yourself | about $1.50 | $1.50 | any supplier |
| | | | **Subtotal of the priced lines** | | **about $8** | |

> ⚠️ **Never fit a CR1220 cell in the battery holder.** The board charges the battery, and a CR1220 is not rechargeable.

The encoder header H1 of the main board is not used on v2.0.

### Cables

| Cable | What it needs |
|---|---|
| Motors and brake | Nothing: the wires are supplied with C07 and C15 |
| Saddle to main board | One shielded USB cable (4 wires) and two power wires, through the hollow DEC shaft. Add a braided sleeve and a 3 A fuse. Length and wire size: to be confirmed |
| Output flange to main board | Two power wires, through the hollow RA shaft. Length and wire size: to be confirmed |

The [wiring guide](Wiring.md) shows every connection.

### Not included

- **Power supply:** 12 V, 3 A or more, with a 5.5 x 2.1 mm plug (a right-angle one if you use PCB08). Add a 5 A fuse on the cable. **19 V is the maximum (15 V with a v2.1 or v2.2 kit), and never use 24 V.** The saddle outlet gives the same voltage as the supply.
- **Alt/az base:** the [HEMY v1 base](../v1/BOM.md), or a commercial base with a Vixen clamp.

## 5. Screws, nuts and washers

The quantities were counted one by one in the CAD assembly, then compared with the photos and the assembly guide. Order a few spares. "Step" is the step of the [assembly guide](Assembly.md).

| No. | Ref | Qty | Description | Hex key | Where it goes |
|---|---|---|---|---|---|
| 42 | S01 | 3 | Washer M2 | – | Step 3, brake |
| 43 | S02 | 24 | Washer M3 | – | Step 2: 7. Step 4: 5. Step 7: 9. Step 9: 3 |
| 44 | S03 | 2 | Washer M5 | – | Step 3, brake shaft |
| 45 | S04 | 3 | Socket head M2x10 | 1.5 mm | Step 3, brake |
| 46 | S05 | 6 | Socket head M3x10 | 2.5 mm | Step 3, brake supports |
| 47 | S06 | 21 | Socket head **M3x30, class 12.9** | 2.5 mm | Step 12, saddle: 9. Step 17, output flange: 12 |
| 48 | S07 | 6 | Set screw M3x3, cone point | 1.5 mm | Step 1, main pulleys: 3 per reducer |
| 49 | S08 | 2 | Button head M5x10 | 3 mm | Step 16, viewfinder support, upper and lower holes |
| 50 | S09 | 3 | Thin nut M2 | – | Step 3, brake |
| 51 | S10 | 22 | Thin nut M3 | – | Step 2: 7. Step 4: 3. Step 7: 9. Step 9: 1. Step 15, GPS cover: 2 |
| 52 | S11 | 4 | Button head M3x10 | 2 mm | Step 11, saddle board cover: 2. Step 15, GPS cover: 2 |
| 53 | S12 | 6 | Button head M3x12 | 2 mm | Motor spacers. Step 4: 3. Step 8: 3 |
| 54 | S13 | 4 | Button head M3x16 | 2 mm | Motor supports. Step 4: 2. Step 9: 2 |
| 55 | S14 | 16 | Button head M3x30 | 2 mm | Reducers. Step 2: 7. Step 7: 9 |
| 56 | S15 | 4 | Button head M3x35 | 2 mm | Step 4: 3. Step 9: 1 |
| 57 | S16 | 7 | Button head M3x5 | 2 mm | Step 15: 3 (corner cubes C09: 2, Teensy: 1). Step 16: 4 (lateral plates: 2, bottom plate: 2) |
| 58 | S17 | 6 | Button head M3x6 | 2 mm | Step 15, main board: 5. Step 17, base flange DC board: 1 |
| 59 | S18 | 12 | Button head **M4x10** | 2.5 mm | Main frames. Step 2: 2. Step 6: 6. Step 10: 4 |
| 60 | S19 | 10 | Button head M4x6 | 2.5 mm | Step 14, lateral plate B: 3. Step 16, other plates: 7 |
| – | S21 | up to 4 | Nut M5, thin | – | Step 16, viewfinder support, if none is supplied with it: the holes in A03 are plain |
| – | S22 | 2 | Brass washer for M6 | – | Step 13, under the knobs |
| – | S23 | 2 | Button head M5x8 | 3 mm | Step 16, viewfinder support, side holes (from the CAD) |
| – | S24 | 6 | Washer M4, **0.8 mm** thick | – | Under the S18 heads of main frame A only. Step 2: 2. Step 10: 4 |
| – | S25 | 4 | Button head **M5x12, class 8.8** or higher | 3 mm | Step 17, Vixen plate |

**S06: 21 screws, not 23.** The CAD shows a screw in each of the 11 holes of the saddle. On the real reducer, two of these holes always face a screw of the reducer itself and must stay empty.

**S20 (M4x8) is no longer used.** With an M4x8 screw, only 3 mm of thread (frame A) or 2 mm (frame B) holds the two main frames together. Use M4x10 (S18) everywhere on both frames, with a washer S24 under the six heads of frame A. Without it, the tips of the screws touch each other in the corner cubes.

**The handle (C14) uses two M4 screws**, normally supplied with it. The CAD shows M5x10 screws there, but the holes of the top plate are 4 mm wide.

### Screws that carry the telescope

The saddle (step 12) and the output flange (step 17) are each held only by M3 screws (S06). For these 21 screws:

1. Buy **class 12.9** screws. The class is marked on the head or on the box.
2. Fit **9 in the saddle and 12 in the flange**. The saddle has 11 holes: leave empty the two that face the recessed screws of the reducer, and never remove these screws. See step 12 of the [assembly guide](Assembly.md#step-12-bolt-the-saddle-to-the-dec-reducer).
3. Put a drop of medium-strength threadlocker on each screw.
4. Tighten to **1.8 N·m**, in a cross pattern. This value is calculated; it has not been tested on a mount.
5. Draw a paint line across the head and the part, so that you can see if a screw turns.

The four M5x12 screws of the Vixen plate (S25) carry the whole mount. Use class 8.8 or higher and threadlocker, and tighten them to **4 N·m** (calculated for a flange in 6061-T6, not tested). They grip 7 mm of aluminium. M5x10 screws grip only 5 mm: on an existing mount, replace them.

### Screws of the frame

28 screws hold the frame together: the 12 S18, the 10 S19 and 6 of the 7 S16. Their torques go from 0.3 to 1.0 N·m, and the two S19 of the top plate get less than the others. See [the 28 screws of the frame](Assembly.md#the-28-screws-of-the-frame) in the assembly guide. These values are calculated, not tested.

### Button heads or socket heads?

You may use socket heads instead of button heads where there is room, because their hex socket is stronger. **Do not do it on main frame B:** the saddle knobs pass very close to these screws.

This list is not optimized yet. Ideas for using fewer sizes are welcome.

## 6. Tools and consumables

| Ref | Tool | For |
|---|---|---|
| T01 | Hex key 1.5 mm, ball end | S04, S07 |
| T02 | Hex key 2 mm, L-shaped, **short arm of 16 mm at most** | M3 button heads. Under each motor, only a short arm fits |
| T03 | Hex key 2.5 mm | M3 socket heads, M4 button heads |
| T04 | Hex key 3 mm | M5 button heads |
| T05 | Torque screwdriver that covers 1.8 and 4 N·m, with a long 2.5 mm hex bit and a 3 mm one | S06, S25 |
| T06 | Spanners 4, 5.5 and 8 mm | M2, M3 and M5 nuts. The antenna nut is also 8 mm |
| T07 | Phillips screwdriver with a firm grip | Original screws of the brake, which are very tight |
| T08 | Small flat screwdriver | Screw terminals |
| T09 | Fine file (a bench grinder also works for the brake shaft) | Flats of the brake shaft and of the motor shafts. Screws to shorten |
| T10 | Caliper | Shaft flat, spacers, centring of the reducers |
| T11 | Drill, with 2.2, 3.2, 4.3 and 5.3 mm bits | Screw holes that are too tight |
| T12 | Soldering iron, solder, heat-shrink tube, small hot-air gun, wire stripper | Boards and cables. Sleeve on the wires of the brake, step 3: 15 mm of tube, 4 mm in diameter |
| T13 | Multimeter | Checking the polarity before you switch on |
| T14 | Medium-strength threadlocker and a paint marker | S06, S25, set screws of the pulleys and of the brake hub |
| T15 | Computer and USB-C **data** cable | [Flashing the firmware](../../software/software.md) |
| T16 | Luggage scale (10 kg or more) and a stiff bar | Brake test, step 18 of the guide |
| T17 | At least four thin cable ties, 2.5 x 100 mm, and a few spares. One adhesive tie base, 12 x 12 mm at most, and a second one if you do not fit the saddle board. Polyimide tape | Ties: brake wires, Wi-Fi cable and motor cables, step 15; spare length of the motor cables, step 16. Base: Wi-Fi cable, step 15. Tape: DEC motor next to PCB09, step 16 |
| T18 | Feeler gauge, 0.8 mm (or eight sheets of ordinary paper) | RA belt next to the screws of the brake, step 4 |
| T19 | Torque screwdriver from 0.3 to 1.0 N·m or more, with a 2 mm hex bit and a 2.5 mm one. The thin part of the 2.5 mm bit, 8 mm in diameter at most, must stand out of the handle by at least 45 mm | The 28 screws of the frame: S16, S18, S19 |
| T20 | Flat wooden stick, lamp, small mirror | Check of the cables, step 16 |

T01, with its ball end:

<img src="pictures/AllenKeyBall-endHex.jpg" width="60" alt="Hex key with a ball end">

## Total cost

| Group | Total |
|---|---|
| Machined parts, without A13 | $313 |
| 3D-printed parts | $3 |
| Purchased parts | $408 to $436 |
| Boards and modules | $96 |
| Parts to solder on the boards | about $8 |
| **Total for one mount** | **about $830 to $855** |

- **Not counted:** shipping, tax, screws and tools, A13, C23, the bare boards PCB07 to PCB09, E04, E05, the cables, the power supply and the base.
- **If you build only one mount,** add about $125, because assembled boards are sold in pairs at least.
- **Spending less.** Share the machining and board orders with other builders: it saves more than most part changes. The [improvement notes](../../analysis/PROPOSITIONS.md) (section 2, in French) list other ideas.

Most prices date from 2025. Ask for a new quote before you decide.

## Still to be confirmed

Your build can help to complete this list:

- price of A13, of C23 and of the boards PCB07, PCB08 and PCB09;
- length of the motor body (C07): the maker's page gives 39 mm in one place and 40 mm in another;
- alloy of the machined parts;
- exact references of E04, E05 and C23;
- length and wire size of the two internal cables;
- fixing of the main board: S17 counts three screws under the 8 mm spacers and two at the corners of the board. One S16 holds the Teensy, or an M3x6 if a cable clip is put under its head. The photos also show washers, hex nuts or short spacers, and a cable clip that are not in the CAD;
- heat sinks on the drivers: the CAD shows them, the photos do not;
- length of S11 for the saddle cover and of S17 for the base flange board: both are deduced from the CAD;
- screws and nuts supplied with the viewfinder support and with the handle;
- size of the brass washers S22.

## Contributions welcome

Found a better part? Optimized the screw selection? Help make this list easier to use and more accessible to everyone: feel free to open a pull request.
