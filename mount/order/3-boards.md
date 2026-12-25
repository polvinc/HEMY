# Order 3 of 4: circuit boards

[Before you order](README.md) · [1. Machining](1-machining.md) · [2. Printing](2-printing.md) · **3. Boards** · [4. Shops](4-shopping.md)

**2 models, 2 boards, about $41.** The small parts are already soldered. **[Download the zip](../downloads/HEMY-v2.0_3-boards.zip?raw=true)**

**You order for one mount only? Add about $125:** [jlcpcb.com](https://jlcpcb.com/) assembles at least two copies of each board (calculated in December 2026). Share the order if you can.

## Do this

1. **Check the stock of four chips:** [DPS1135](https://jlcpcb.com/partdetail/C2150216) and [AP63203](https://jlcpcb.com/partdetail/C780769) for PCB01, [SDB628](https://jlcpcb.com/partdetail/C77805) and [DRV103H](https://jlcpcb.com/partdetail/C544418) for PCB05. All four seemed to be out of stock on 23 December 2026.
2. Download the zip and unpack it. There is one folder per board: do steps 3 to 7 for each one. Leave the folder `OPTIONS` closed.
3. Upload `1 Gerber.zip`, the drawing of the bare board.
4. Type the settings of the table. The usual thickness of a form is 1.6 mm: **PCB05 needs 0.8 mm, in green, with the finish HASL.** Another colour loses the cheaper assembly. For PCB01, take the colour and the finish that you like. For the quantity, take the smallest number that the form accepts, and 2 assembled boards.
5. Turn assembly on, for the top side. Upload `2 Parts.xlsx`, then `3 Positions.xlsx`.
6. The form leaves some parts out. They must be exactly those of [this list](#parts-to-solder-on-the-boards). Another part is missing? Stop, and [ask](https://discord.gg/SYYkTSaXZt).
7. Paste the [text](#text-to-paste) into the note of the order.

## Files to order the boards

<!-- zip: 3-boards -->
| | Ref | Qty | Board | Settings | Size, mm | Each | Files |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <img src="../pictures/2025-HEMY2-WIRING-01.jpg" width="110" alt="Main board with its modules"> | PCB01 | 1 | Main board | 4 layers - 1.6 mm, 1 oz | 52 x 57 | $25 | [gerber](../boards/PCB01-main-board/Gerber_HEMY_Redux_v2.6.5M_2025-06-23.zip?raw=true), [parts](../boards/PCB01-main-board/BOM_HEMY%20TeenAstro%20Redux%20v2.6.5M_HEMY%20Redux%20v2.6.5M_2025-06-23.xlsx?raw=true), [positions](../boards/PCB01-main-board/PickAndPlace_HEMY%20Redux%20v2.6.5M_2025-06-23.xlsx?raw=true) |
| <img src="../pictures/parts/PCB05.png" width="110" alt="Brake driver: a small green board with a green screw terminal and a black 2 x 2 socket"> | PCB05 | 1 | Brake driver | 2 layers - 0.8 mm, 1 oz | 23 x 17.5 | $16 | [gerber](../boards/PCB05-brake-driver/Gerber_HEMY_Brake_Driver_1.1_2025-04-23.zip?raw=true), [parts](../boards/PCB05-brake-driver/BOM_HEMY%20Brake%20Driver%201.1_HEMY%20Brake%20Driver%201.1_2025-04-23.xlsx?raw=true), [positions](../boards/PCB05-brake-driver/PickAndPlace_HEMY%20Brake%20Driver%201.1_2025-04-23.xlsx?raw=true) |

<img src="../pictures/2025-HEMY2-WIRING-01.jpg" width="420" alt="The black main board. On it, the small green brake driver, number 8, and the bought modules">

*PCB01 is the black board under everything. PCB05 is the small green board, number 8: it makes 24 V for the brake, and opens it. You [buy the modules 4 to 7 ready-made](4-shopping.md).*

## Parts to solder on the boards

The board maker does not fit these parts. You buy them with [order 4](4-shopping.md), and solder them yourself.

| Board | Name on the board | Ref | What it is |
|---|---|---|---|
| PCB01 | PS1 | E01 | Power switch. The board does not start without it |
| PCB01 | DC1 | E02 | 12 V jack |
| PCB01 | MOT1, MOT2 | E03 | Screw terminals of the motors |
| PCB01 | IN1 | E04 | Female socket for the internal 12 V cable of the saddle sockets. You also measure the supply there |
| PCB01 | RA_TMC, DEC_TMC | E05 | Sockets of the two motor drivers |
| PCB01 | H2 | E06 | Socket of the Wi-Fi module |
| PCB01 | U13 | E07 | Socket of the USB adapter PCB09: used only with the saddle sockets |
| PCB01 | B1 | E09, E10 | Battery holder, on the back, and its cell |
| PCB01 | H1 | - | Nothing. This encoder header stays empty on v2.0 |
| PCB05 | P1 | E11 | Small socket, 2.00 mm. You can also ask JLCPCB to fit it |
| PCB05 | FAULT | - | Nothing. It is a test point |

**All these parts go on the side of the small soldered parts,** E11 too: the pins of the main board come up to it through the holes of PCB05. Only the battery holder goes on the back.

This list and these sides were read in the order files, not on the form.

## Text to paste

<!-- text: 3-boards -->
```text
HEMY v2.0 telescope mount: 2 different boards, 1 oz copper, assembly on the top side.
Quantity of each: the smallest number of boards of the order form, 2 of them assembled. One mount needs 1.
PCB01 Main board: 4 layers, 1.6 mm thick.
PCB05 Brake driver: 2 layers, 0.8 mm thick, NOT 1.6 mm. Green, finish HASL.
Please leave these places empty, we solder them ourselves:
PCB01: PS1, DC1, MOT1, MOT2, IN1, RA_TMC, DEC_TMC, H1, H2, U13, B1.
PCB05: P1. FAULT is only a test point.
```

## When it arrives

> [!CAUTION]
> **Before the first use of the main board:**
> - **Bridge pins 3 and 4 of the memory chip U11 with solder, before the processor covers it.** Pin 4 is not connected to ground. This was found in the production files, not on a board: see the [known issues](../wiring.md#known-issues-of-the-boards). Where are these pins? See [Fit the modules](../wiring.md#fit-the-modules), point 1.
> - **Fit a rechargeable ML1220 cell, never a CR1220.** The board charges the battery, and a CR1220 is not rechargeable.

1. Measure the thickness of PCB05: 0.8 mm expected.
2. Solder the parts of the list above.
3. Do the [checks before the first power-up](../wiring.md#checks-before-the-first-power-up) when the [assembly guide](../assembly.md#step-15-fit-the-electronics-wire-them-and-test-them) asks for them.

## Options

You do not need these three boards. Their prices are not known.

<!-- zip: 3-boards / OPTIONS - only if the page tells you -->
| | Ref | Qty | Board | Settings | Size, mm | Files |
| --- | --- | --- | --- | --- | --- | --- |
| <img src="../pictures/2025-HEMY2-ASM-STEP11-01.jpg" width="110" alt="Saddle, saddle board and its cables"> | PCB07 | 1 | Saddle board 12 V and USB-C | 2 layers - 1.6 mm, 1 oz | 23 x 25.5 | [gerber](../boards/PCB07-saddle-board-option/Gerber_PCB5_2_2025-04-23.zip?raw=true), [parts](../boards/PCB07-saddle-board-option/BOM_ZZ%20-%20DC%20&%20USB%20Dovetail_PCB5_2_2025-04-23.xlsx?raw=true), [positions](../boards/PCB07-saddle-board-option/PickAndPlace_PCB5_2_2025-04-23.xlsx?raw=true) |
| <img src="../pictures/parts/PCB09.png" width="110" alt="USB adapter: a small bare board, four pads named D+, D-, GND and V.USB"> | PCB09 | 1 | USB adapter | 2 layers - 1.6 mm, 1 oz | 26 x 8.5 | [gerber](../boards/PCB09-usb-adapter-option/Gerber_PCB2_1_2025-03-09.zip?raw=true) |
| <img src="../pictures/2025-HEMY2-ASM-STEP17-01.jpg" width="110" alt="12 V board in the output flange"> | PCB08 | 1 | Flange 12 V inlet | 2 layers - 1.6 mm, 1 oz | 12 x 37.5 | [gerber](../boards/PCB08-flange-inlet-option/Gerber_PCB5_1_2025-04-23.zip?raw=true) |

- **PCB07 gives 12 V and USB-C beside the telescope.** Experimental. It needs PCB09 and a 3 A fuse. The maker fits the USB-C socket and two resistors. You solder the jack DC1 (E02) and a 2 x 3 pin header H1, on the back.
- **PCB09 joins the USB cable of PCB07 to the main board.** Bare board, without assembly: you solder the pins (E08). Order only the file of March 2025: in the file of April 2025, the ground area is missing.
- **PCB08 puts the 12 V jack under the mount.** Bare board: you solder the jack (E02). Never use this jack and the jack of the main board at the same time. They are wired together.
- What to buy for them: [order 4](4-shopping.md#only-with-the-saddle-sockets).

## Details

- **Settings.** Layers, thickness and copper (1 oz = 35 µm) were read in the order files, the 3D files and the EasyEDA project. No file gives a colour or a finish. The author has a black main board and a green brake driver.
- **Why green for PCB05.** In its cheaper assembly, "Economic", JLCPCB accepts boards of 0.8 mm [in green only, with the finish HASL](https://jlcpcb.com/capabilities/pcb-assembly-capabilities) (read on 25 December 2026).
- **GPS.** The receiver, an ATGM336H-6N-74 chip, is already on the main board. You only buy its antenna (C17).
- **Schematics, 3D files, EasyEDA project:** [folder of the boards](../boards/README.md).

Next: [Order 4 of 4: online shops](4-shopping.md)
