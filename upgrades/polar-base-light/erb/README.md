# ERB V2.0 board for the motors – bench test and box for HEMY v2.1

[All upgrades](../../README.md) · [Polar Base Light](../README.md) · [Motors](../motors/README.md) · **ERB V2.0 board**

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

A small board, the FYSETC ERB V2.0 (RP2040, two TMC2209 drivers), in place of the E4 board of the [motor kit](../motors/README.md). It is for **HEMY v2.1**: 12 V and orders come from the mount, through one cable of four wires.

| | ERB V2.0 | E4 (present kit) |
|---|---|---|
| Place | flat on the east cheek of the base, 116 × 44 × 27 mm, no new hole in the metal | on a tripod leg |
| Cables that bend when the azimuth moves | none: box, motors and mount turn together | the leads of both motors |
| Orders | through the saddle of the mount, or by USB-C | USB or Wi-Fi |
| Wi-Fi | **no** | yes |
| Firmware for the base | **still to be written.** Here is only the bench test | written, never run on a real board |

**Do the bench test first. Buy the rest only if the board passes.**

## Bench test

You need the board, the two motors with their plugs, a 12 V supply with a fuse of 3 A at most, a USB-C cable and a multimeter. Best with a supply that you can set from 10 to 15 V. **Motors on the table, not on the base:** this program knows no end of travel.

### Wiring on the table

| Socket of the board | What goes there |
|---|---|
| Green plug, `24V` | + of the 12 V supply |
| Green plug, `GND` | - of the supply |
| `GEAR MOTOR` | azimuth motor |
| `SELECTOR MOTOR` | altitude motor |

> [!CAUTION]
> **The board has no protection against a wrong polarity, and no fuse** (read in the maker's schematic). Measure + and - at the green plug before you push it in. **Never plug or unplug a motor with the 12 V on:** it kills the driver.

Leave the jumper for the 5 V of the USB off when the 12 V is on.

### Load the program

You need [PlatformIO](https://platformio.org/install/cli).

1. 12 V on. Hold the button `BOOT`, press and release `RST`, release `BOOT`. The board shows up as a USB drive.
2. In the folder `upgrades/polar-base-light/erb/firmware-test`:

   ```bash
   pio run -t upload
   ```

3. Open the console:

   ```bash
   pio device monitor
   ```

Type `help` for the list of orders. **Any key stops a motor.** No motor turns before the drivers have answered.

### The four questions

`x` is the azimuth motor, `y` the altitude motor. Do each test with both.

| | Do | The board is good if |
|---|---|---|
| 1. **Can the drivers be read?** The maker's board makes this wire weak: it is the main doubt | `read`, ten times, then again after `heat` | GOOD for both, every time |
| 2. **Does it start on a low battery?** | Supply at 11.0 V, switch on ten times. Then 10.5 V | At 11.0 V, it starts ten times out of ten. Note what it does at 10.5 V |
| 3. **Does StallGuard4 see a brake?** | `sweep x`, then `sg x 3000 30`: brake the pulley with a folded cloth, never with the fingers. The program gives a threshold. Then `stall x 3000 50`, with your threshold in place of 50 | It stops ten times out of ten when you brake, and never in one minute without a brake |
| 4. **How warm does it get?** | `current x 1000`, `heat x 10`. For `y`: `current y 1200` | No warning after ten minutes, in the closed box |

StallGuard4 needs speed: by calculation about 1300 steps per second or more. The azimuth motor now turns at 1000 with the settings of KStars, so the firmware of the base will have to turn it faster. **StallGuard4 is a help, not a safety device:** the main switch stays.

### The link with the mount

The same console is on the pins `GPIO4` (sends) and `GPIO5` (receives), 115200 baud, 3.3 V. Before you connect them to a mount, measure both against GND: **never more than 3.4 V.**

## The box

Both cheeks PL-B03 are the same part. On the west one, three M4 threads hold the azimuth motor. **On the east one the same three threads are free: they hold this box.**

- South side: USB-C. Below: the three cables, each in its notch. On top: the main switch, alone. It is the emergency stop.
- **One screw** from outside, at the south end; two hooks hold the north end. The box comes off with the board and all its cables. The back plate stays on the cheek.

### Will the telescope pass?

The box stands 27 mm out of the cheek. From the face of the saddle on which the dovetail plate lies, to the tube, with 5 mm to spare, telescope on the **east** side:

| Latitude | 30.5° | 40° | 48° | 55° | 60.5° |
|---|---|---|---|---|---|
| Room for the box, mm | 16 | 27 | 36 | 44 | 49 |

The azimuth motor already asks for 56 mm on the west side. **A telescope that has these 56 mm passes the box too.**

If yours does not have them and you use the [other ways](../motors/README.md#if-the-telescope-comes-too-close) for the motor, look at this table for the east side: the box counts at every position of RA, not only beyond 70°.

### Measure before you print

The sizes of the board come from the maker's files: the drawing for the outline and the holes, the 3D model for the heights. The highest parts are the pins, 8.3 mm above the board, then the heat sink, 8.0. **Nobody has measured a real board:** lay yours on the printed outline first.

**What you add is assumed.** Measure it, and change the lines marked `[H]` in [controller_box_erb.py](../cad/controller_box_erb.py):

| What | At most, mm |
|---|---|
| Motor plug with its bent wires, above the board. It is the highest part of all | 15 |
| Socket strip on GPIO 4 and 5 with its two wires, above the board | 14. A usual black crimp housing is higher: it does not fit |
| End of your USB-C plug | **10.5 × 7.5.** Wider: it does not go in beside the green plug, with or without this box |
| Main switch behind the wall, with its terminals | 18 × 13 × 8 |

### Print and buy

| Ref | Qty | What | File |
|---|---|---|---|
| PL-P17 | 1 | Box, 34 g. Outer face on the bed | [STEP](step/PL-P17%20Controller%20box%20ERB.step?raw=true), [STL](stl/PL-P17%20Controller%20box%20ERB.stl?raw=true) |
| PL-P18 | 1 | Back plate, 20 g. Side of the cheek on the bed | [STEP](step/PL-P18%20Controller%20back%20plate%20ERB.step?raw=true), [STL](stl/PL-P18%20Controller%20back%20plate%20ERB.stl?raw=true) |

PETG or ASA, 0.2 mm layers, 6 walls, no support.

| Qty | What | For |
|---|---|---|
| 3 | Countersunk screw **M4 × 10,** DIN 7991. Not longer than 12: it would come out inside the cheek | back plate on the cheek |
| 1 | Countersunk screw M3 × 25, DIN 7991, and one nut M3 | box on the back plate |
| 3 | Self-tapping screw for plastic, **3 × 6 mm.** Not longer: it would come out of the box | board |
| 1 | Toggle switch, 3 A or more at 12 V, neck M6, body 18 × 13 × 8 mm at most. Best with a rubber cap: it stands on top | main switch |
| 1 | Cable, 4 wires, 5 mm thick at most, 0.6 m, with a GX12-4 plug | mount to box. The path is 0.41 m at 48° |
| 2 | Plug JST-XH, 4 pins | motors |
| 1 | Socket strip 2.54 mm, 1 × 2 contacts, 8.5 mm high. Solder its two wires, shrink tube over them | GPIO 4 and 5 |
| 3 | Cable tie, 2.5 mm wide | one on each cable |

### Wiring in the box

| Contact of the mount | Goes to |
|---|---|
| 1, +12 V after the 3 A fuse of the mount | main switch, then `24V` of the green plug |
| 2, ground | `GND` of the green plug |
| 3, TXD of the mount | `GPIO5` |
| 4, RXD of the mount | `GPIO4` |

If the last two are swapped, nothing breaks: both sides are at 3.3 V, with a resistor of 1 kΩ in the mount. It just does not answer.

### Put it together

1. Set the yoke first: the end of its east screw goes under the dome of the back plate.
2. Press the nut M3 into the back plate, from the side of the cheek.
3. Back plate flat on the **east** cheek, three M4 × 10.
4. Push the green plug onto the board **first:** in the box, there is no room to push it in or to pull it out. Board into the box, three screws. Then the switch, with shrink tube on its terminals.
5. The three cables into their notches. From south to north: mount, altitude, azimuth. One tie on each, tight, against the inside of the wall: it keeps the cable from being pulled out.
6. Lay the wires **over** the low parts of the board, along the side of the cables. None may lie on the motor plugs: there is less than 1 mm under the back plate.
7. Lead of the azimuth motor and cable of the mount: together round the **south** side, behind the altitude motor. Leave a loop: the mount moves with the altitude.
8. Box still open, cable plugged into the mount, mount on, main switch OFF: the light of the board must be dark. If it glows, current comes in through the two data wires: tell us, and do not leave it like that.
9. Box: north end first, onto the two hooks, then turn the south end to the cheek. One screw M3 × 25, by hand, not hard.
10. Turn the base by hand from one end to the other, then the mount with the telescope, slowly, on both sides. Nothing may touch.

## What was checked, and what was not

- The box and the back plate, against the board, its plugs and the cables: no overlap. The 3D model of the maker, put in the box, stays 0.9 mm away from the walls at the closest point; walls of 1.2 mm at least, no support needed.
- On the base with both motors, from 30.5 to 60.5° of latitude and at both ends of the azimuth: nothing touches. The box stands 0.6 mm above the plate PL-B02, which turns with it, and 8 mm or more from everything else. It stays 7 mm or more below the plane of the mount flange, and the knobs of the v2.1 saddle 6 mm above it.
- Taking the box off its hooks: free, by calculation.
- The bench program: compiled, and run on a simulated board with two simulated drivers. **Never on a real one.**
- Not done: the firmware that moves the base, this box in the complete 3D models, any print.

The checks run again with `python controller_box_erb.py` and `python controller_box_erb.py LAT AZ`, in [cad](../cad/).
