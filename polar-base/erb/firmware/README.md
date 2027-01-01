# Firmware of the Polar Base for the board FYSETC ERB V2.0

[Home](../../../README.md) · [Polar Base](../../README.md) · [Board: wiring and bench test](../README.md) · **Firmware 3.0.0**

> [!WARNING]
> **This firmware was compiled and simulated. It has never run on a real board, nor moved a real base.** Do the [bench test](../README.md#bench-test) first, then the first start below, with the motors on the table.

It turns the two motors of the base from KStars (driver OAPA of INDI), from N.I.N.A. (Three Point Polar Alignment, "Controller aligns") and from any program that sends lines of text. It has two ports with the same orders: **USB-C**, and the **line of the mount** (GPIO 4 and 5, 3.3 V). Both: 115200 baud. There is no Wi-Fi on this board.

## Load

The board lives on the 12 V, not on the USB cable.

1. 12 V on. Hold `BOOT`, press and release `RST`, release `BOOT`. The board shows up as the USB drive `RPI-RP2`.
2. Copy [HEMY-Polar-Base.uf2](../../../firmware/ready/HEMY-Polar-Base.uf2?raw=true) onto it.
3. Open a serial terminal at 115200 baud. The board says nothing by itself: type `$BASE?`.

To change the program, [PlatformIO](https://platformio.org/install/cli) is needed: in this folder, `pio run -t upload`, then `pio device monitor`.

## First start

Motors on the table. Each line is answered by `ok` or by `error: <reason>`.

| Send | What must happen |
|---|---|
| `$BASE?` | `drivers:ok`. If it says `lost`, nothing will turn: look at the 12 V |
| `$BASE=service,on` | bench mode: small current, no limits, 10 minutes |
| `$BASE=motor,x,1` | one turn of the azimuth motor, **anticlockwise** seen on the end of its shaft |
| `$BASE=motor,y,1` | one turn of the altitude motor, **anticlockwise** too |
| `$BASE=invert,x,1` | only if that motor went the other way (`y` for the altitude) |
| `$BASE=service,off` | end of the bench mode |

Then, on the base: `$BASE=rod,104` (your rod: 91, 104 or 111). Put the azimuth in its middle, measure the gap in mm and send `$BASE=gap,17.7,middle`.

## Everyday orders

| Send | Meaning |
|---|---|
| `!` | **STOP both motors.** From either port, whoever asked for the move |
| `$J=G91G21X300F2000` | azimuth, 1 arcmin clockwise seen from above. 300 units are 1 arcmin on both axes, everywhere. `Y` is the altitude, `-` the other way, `F` the speed, 50 to 3000 units per second |
| `$BASE?short` | state in one line of 79 characters at most: `<B\|pos:known\|az:-0.123\|alt:48.000\|rod:104\|gap:17.7\|run:off\|block:-\|>` |
| `$BASE?` | everything, in one line of about 300 characters |
| `$BASE=confirm` | after a power-up: "nobody has touched the wheels" |
| `$BASE=gap,17.7` or `$BASE=gap,17.7,middle` | the altitude from the gap; `middle` also says that the azimuth is in its middle |
| `$BASE=start,marks` | at each power-up, take the base as standing where `gap,..,middle` was told |
| `$BASE=current,1000,1350` | currents in mA. More than 1100 in azimuth or 1350 in altitude is refused |

`pos` is `known`, `to-confirm` or `unknown`. `run` is `moving`, `on` (current, no move) or `off`. `block` says why no move is possible: `drivers`, `memory`, `hot`, `service`, `rod`, `confirm`, `unknown`, `mount` (the mount is moving), or `-` for nothing.

The other orders are those of the [E4 firmware](../../firmware/README.md) and of the [OAPA protocol](../../firmware/PROTOCOL-OAPA.md). Those of the Wi-Fi are refused. In KStars and N.I.N.A., type **300 steps per arcminute** on both axes.

## What it takes care of

- **Limits:** azimuth ±6°, altitude by rod: 91 mm 46.4 to 60.5°, 104 mm 36.1 to 52.5°, 111 mm 30.5 to 47.8°. There are no end switches: a wrong gap or a wrong rod makes the limits wrong.
- **Position:** never guessed. A power cut during a move, or a driver that stopped, makes it unknown: no move until you tell it again.
- **Silence:** the program that asked for a move must say something every 5 seconds, `?` for example. Otherwise the motors stop.
- **The mount moves:** a HEMY v2.1 on the board FYSETC ERB says every 20 ms, on the two data wires, what it is doing: one byte, `1` = it stands or tracks, `2` = it goes to a target or moves by hand. While it is `2`, the base refuses every move, on both ports, with `error: the mount is moving`. A move under way stops. Guiding does not count as a move.
- **The mount is off, or its program hangs:** 100 ms without this byte, and a move asked by the mount (phone, web page, computer on the saddle) stops. The motors stand still after 0.3 to 0.7 s, depending on their speed. A move asked through the USB socket of the base goes on: the 5 seconds of silence above still apply. Without a v2.1 on the data wires, nothing changes.
- **Play:** each move ends from the same side. In azimuth the base may first go 15 arcmin too far, then come back.
- **Current:** one motor at a time, and none 5 seconds after a move. The driver has steps of about 55 mA: the one below your value is used.
- **Memory:** written just before a move ("on its way"), after it, and when a setting changes. Never while a motor turns.
- **If the program hangs:** the motors stop after a quarter of a second plus their ramp, and the board restarts after 4 seconds.

STOP is an order like another: **the main switch is the emergency stop.**

## What was simulated

`tests/run_tests.sh` needs a C++17 compiler and Python 3, no board. It runs the real sources on a simulated board, with its drivers, its play, its metal stops and its power cuts:

- 234 answers compared with those of the E4 firmware, byte for byte. The seven differences are listed in the test: version, rod of 104 mm, dead zone and limits;
- both ports, STOP from the other port, limits, silence, restarts, memory, drivers that do not answer, a program that hangs, N.I.N.A. aligning;
- the formulas against the 3D model;
- the real file of the board on an [emulated RP2040](../../../firmware/tests/README.md#the-real-program-on-an-emulated-board-optional), with its two cores: start, move, STOP, memory after a power cut;
- the real driver of KStars 3.8.6 on both ports, with `KSTARS=/Applications/kstars.app/Contents/MacOS tests/run_tests.sh`.

**Only a real board can tell:** whether the drivers can be read (the wire is weak), what the enable pins do during a reset, the direction of your motors, the heat, the real play of the screws.

## Licences

`src/loop`, `src/motion`, `src/nina_bridge`, `src/loop_service` and the grammar of the moves come from the [OAPA firmware](https://github.com/michelebergo/oapa-firmware) 1.3.7 by **Michele Bergo**, MIT: [LICENSE-OAPA](LICENSE-OAPA). AccelStepper is not used any more. The rest follows the licence of HEMY.
