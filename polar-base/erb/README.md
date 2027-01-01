# The board of the Polar Base: wiring and bench test

[Home](../../README.md) · [Polar Base](../README.md) · [Parts](../parts.md) · [Buy](../buy.md) · [Build](../build.md) · [Use](../use.md) · **Board**

One small board turns both motors: the **FYSETC ERB V2.0**, with an RP2040 processor and two TMC2209 drivers. It has no Wi-Fi: orders come through the mount or by USB-C.

**Do this test when the board arrives,** before you print its box. This test program has only run on a simulated board so far, and so has [the one that moves the base](firmware/README.md): load it after this test.

## Wiring

| On the board | What goes there |
|---|---|
| Green plug, `24V` | **+12 V,** through the main switch |
| Green plug, `GND` | ground |
| `GEAR MOTOR` | azimuth motor |
| `SELECTOR MOTOR` | altitude motor |
| `ENDSTOP` | option: home sensor of the azimuth |
| `SENSOR` | option: home sensor of the altitude |
| `GPIO5` | orders from the mount |
| `GPIO4` | answers to the mount |
| USB-C | computer: to load a program, or to give orders without the cable of the mount |

> [!CAUTION]
> **The board has no fuse and no protection against a wrong polarity.** Measure + and − at the green plug before you push it in. **Fuse of 3 A at most** in the 12 V. **Never plug or unplug a motor with the 12 V on:** it kills the driver.

**Never plug a home sensor into `SERVO`:** its 5 V kill it. Nobody has written the program of these two sensors yet.

Leave the jumper **JP2** (5 V of the USB) off.

## Bench test

You need the board, both motors with their plugs, a USB-C cable, a multimeter and a 12 V supply with its fuse, best from 10 to 15 V. **Motors on the table, not on the base:** this program knows no end of travel.

### Load the program

With [PlatformIO](https://platformio.org/install/cli):

1. 12 V on. Hold `BOOT`, press and release `RST`, release `BOOT`. The board shows up as a USB drive.
2. In the folder `polar-base/erb/firmware-test`:

   ```bash
   pio run -t upload
   pio device monitor
   ```

3. Type `help` for the orders. **Any key stops a motor.**

### Four questions

`x` is the azimuth motor, `y` the altitude motor. Test both.

| | Do | Good if |
|---|---|---|
| 1. **Can the drivers be read?** The main doubt: this wire is weak | `read`, ten times, then again after `heat` | GOOD for both, every time |
| 2. **Does it start on a low battery?** | supply at 11.0 V, switch on ten times. Then 10.5 V | it starts ten times out of ten at 11.0 V. Note what it does at 10.5 V |
| 3. **Does it feel a brake?** | `sweep x`, then `sg x 3000 30`: brake the pulley with a folded cloth, never with the fingers. The program gives a threshold. Then `stall x 3000 50`, with your threshold in place of 50 | it stops ten times out of ten when you brake, never in one minute without |
| 4. **How warm does it get?** | `current x 1000`, `heat x 10`. Then `current y 1350`, `heat y 10` | no warning after ten minutes. Do it again later in the closed box |

Question 3 uses StallGuard4, a function of the driver. It needs about 1300 steps per second (calculated). **It is a help, not a safety device:** the main switch is the emergency stop.

### Settings

| | Azimuth, `x` | Altitude, `y` |
|---|---|---|
| Current | 1000 mA | 1350 mA |
| Pins: enable, direction, step, driver, stall | 8, 9, 10, 11, 13 | 14, 15, 16, 17, 19 |

16 microsteps. The program refuses more than 1350 mA. In use, never more than 1100 mA in azimuth: a motor that runs into a stop would bend a hold-down screw.

## The cable of the mount

HEMY v2.1 feeds and drives the board through one cable: four wires, 5 mm thick at most, a GX12-4 plug on the side of the mount. Cut it at 0.40 m. It goes straight into the south wall of the electronics box, on the east side, and a tie holds it there. About 25 cm stay free between the plug and the box: this is enough for every latitude from 30.5 to 60.5°.

| Contact | From the mount | To |
|---|---|---|
| 1 | +12 V, after the push button of the mount and its 2 A fuse | main switch, then `24V` |
| 2 | ground | `GND` |
| 3 | TXD | `GPIO5` |
| 4 | RXD | `GPIO4` |

The same console answers on these two pins: 115200 baud, 3.3 V. **Before you connect them, measure both against ground: never more than 3.4 V.** Contacts 3 and 4 swapped: nothing breaks, the board does not answer.

Under a HEMY v2.0, the 12 V come from the battery by a cable of their own, with its 3 A fuse close to the battery. Never take them from the mount or from the saddle.

## In the box

The board lies in the box PL-P18, upright on the outer face of the east cheek. Two screws hold the box. It turns with the base, so the lead of the azimuth motor never bends. One screw opens the cover PL-P17, with the base and the mount in place. Assembly: [build guide](../build.md#c-with-motors-the-electronics-on-the-bench).

- **South wall,** from bottom to top: USB-C, cable of the mount, altitude motor, azimuth motor. The main switch is beside the two motor leads, on the outside. Two small ties on the longer back hold the cables.
- **Air** comes in through the slots of the lower wall and goes out high up, behind, where the cheek keeps the rain off. The leads of the home sensors come in there too.
- **Measure first, then push the green plug in.**
- Main switch off, cable of the mount plugged in: the light of the board must be dark. If it glows, current comes in through the data wires: stop there and [tell us](https://github.com/polvinc/HEMY/issues).

**Measure before you print.** The board was drawn from the files of its maker. What you add is assumed:

| What | At most, mm |
|---|---|
| Motor plug with its bent wires, above the board | 15 |
| Socket on GPIO 4 and 5 with its wires, above the board | 14. A usual black crimp housing is higher |
| End of your USB-C plug | 10.5 × 7.5 |
| Body of the main switch, with its terminals | 18 × 13 × 8, neck of 6 |

Another size: change the lines marked `[H]` in [electronics_box.py](../cad/electronics_box.py), then run it.
