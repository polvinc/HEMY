# Boards of HEMY v2.0

**To order, use the [order page](../order/3-boards.md).** It gives the files, the settings and the text to paste. This page is for those who study or repair a board. What each connector does: [wiring guide](../wiring.md).

| Folder | Board | Name in the files | Date | What is in the folder |
|---|---|---|---|---|
| [PCB01-main-board](PCB01-main-board) | Main board | HEMY Redux v2.6.5M | June 2025 | Order files, [schematic](PCB01-main-board/SCH_HEMY%20Redux%20v2.6.5M_2025-04-23.pdf), 3D |
| [PCB05-brake-driver](PCB05-brake-driver) | Brake driver | HEMY Brake Driver 1.1 | April 2025 | Order files, [schematic](PCB05-brake-driver/SCH_HEMY%20Brake%20Driver%201.1_2025-04-23.pdf), 3D |
| [PCB07-saddle-board-option](PCB07-saddle-board-option) | Saddle board, 12 V and USB-C. Option, experimental | PCB5_2, DC & USB Dovetail | April 2025 | Order files, 3D |
| [PCB08-flange-inlet-option](PCB08-flange-inlet-option) | 12 V inlet of the output flange. Option | PCB5_1, Base flange DC | April 2025 | Gerber, 3D |
| [PCB09-usb-adapter-option](PCB09-usb-adapter-option) | USB adapter. Option | PCB2_1, USB pin extender | March 2025 | Gerber |
| [easyEDA](easyEDA) | All five boards | ProPrj_HEMY 2.0 | April 2025 | EasyEDA project, to change the boards |

- **Files:** `Gerber` = drawing of the bare board. `BOM` = parts that the maker fits. `PickAndPlace` = their positions. `SCH` = schematic.
- **PCB01:** older documents call it "TeenAstro HEMY v2.6.5M", because it derives from the TeenAstro Redux board. It is the same board, and it runs OnStepX. The schematic, the 3D file and the project are of April 2025. In June 2025, only copper areas and the reference of two parts (C78, C79) changed.
- **PCB02, PCB04 and PCB06** are bought modules: Wi-Fi, processor, motor drivers. They have no files here.
- The boards are also on [OSHWLab](https://oshwlab.com/pololamag/hemy-2-0).

> [!WARNING]
> **PCB09: only the file of March 2025 is good.** In the file of April 2025, the ground area is missing. That file is now in the [archive](../../archive/v2.0-not-to-order), with two others that you must not order. See the [known issues](../wiring.md#known-issues-of-the-boards).
