# Boards of the HEMY v2 mount

Which files to send, and what each board does: see the [parts list](../parts-list.md) and the [wiring guide](../wiring.md).

| Board | Name in the files | What it is |
|---|---|---|
| PCB01 | HEMY Redux v2.6.5M | Main board |
| PCB05 | HEMY Brake Driver 1.1 | Brake driver |
| PCB07 | PCB5_2, DC & USB Dovetail | Power outlet and USB-C socket of the saddle |
| PCB08 | PCB5_1, Base flange DC | Power inlet of the base flange |
| PCB09 | PCB2_1 | USB adapter |

- `gerbers/`: production files, parts lists, placement files and schematics.
- `easyEDA/`: EasyEDA project files. The boards are also on [OSHWLab](https://oshwlab.com/pololamag/hemy-2-0).

> [!WARNING]
> **PCB09: order the file of March 2025,** `Gerber_PCB2_1_2025-03-09.zip`. The ground area is missing in the file of April 2025, whose name now starts with "DO NOT ORDER". See the [known issues](../wiring.md#known-issues-of-the-boards).
