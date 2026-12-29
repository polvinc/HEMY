[Home](../../../README.md) · [Power kit](../README.md) · **Boards**

# Boards of the Power kit

For people who solder, repair or change these boards. To order them: [Buy](../buy.md#3-boards). Nobody has made one yet: have a qualified person look at them, they carry up to 10.5 A.

| | Fuse board | Inlet fuse board | IN1 plug board, option |
|---|---|---|---|
| Role | blocks a reversed supply, limits voltage peaks, fuses F1 (saddle) and F2 (mount) | fuse F3, right behind the plug | a plug for `IN1` that cannot go in backwards |
| Place | printed cradle, behind the DEC motor | printed box on the flange | on the main board |
| Size, copper | 42 × 39 mm, **2 oz on both faces** | 16 × 13.5 mm, **2 oz on both faces** | 14.6 × 15.2 mm, 1 oz |
| Files | [Gerbers](fuse/fuse-gerbers.zip), [parts](fuse/parts.csv) | [Gerbers](inlet-fuse/inlet-gerbers.zip), [parts](inlet-fuse/parts.csv) | [folder](in1-plug) |
| Pins, soldering, first checks | [notes](fuse/netlist.md) | [notes](inlet-fuse/netlist.md) | [notes](in1-plug/README.md) |

Drawn with KiCad 10. The fuse board and the inlet fuse board have tables of pins, but no schematic. The script `build.py` makes the `.kicad_pcb` file: change the script, not the board, then run `make.sh` (`export.sh` for the IN1 plug board).

## Fuses

| | v2.0 saddle | New saddle |
|---|---|---|
| F0, supply cable, less than 20 cm from the battery | 15 A | 15 A |
| F3, plug | **15 A, never more** | **15 A, never more** |
| F1, saddle | **3 A, never more** | 10 A |
| F2, mount | 5 A | 5 A |

F3 protects neither the supply cable nor the short wire between the plug and F3. In a short circuit, F0 or F3 can blow, or both.

## Before you solder

- **Pololu 5388 module:** it also fits turned round, and then protects nothing. Match `IN` and `OUT`. Light must show through `LIGHT HOLE` on the back.
- **Two pads are called `IN`.** On the inlet fuse board, it comes from the XT60. On the fuse board, it comes from F3, through the RA axis.
- **Tails on the back:** fuse board 2.1 mm at most with cradle 12, **1.5 mm** with cradle 11, pins of the fuse holders included. Inlet fuse board: 1.5 mm.
- **Inlet fuse board without its fuse:** no beep between `IN` and `OUT`.

## Heat at 10.5 A, rough estimate

| | Above the air around it | After one hour, never more than |
|---|---|---|
| Fuse board | about 45 °C | 60 °C |
| Fuse F3 and its holder | 35 to 50 °C | 80 °C |

Hotter: use less current. Print the cradle in ASA, the box in PA12 or ASA, never in PETG. With 1 oz copper, the input track of the fuse board would heat by 27 °C in place of 9.
