# Firmware of the motorized Polar Base

[Polar Base](../README.md) · [Motors](../motors/README.md) · [Build](../motors/build.md) · [Use](../motors/use.md) · **Firmware** · [KStars](../kstars.md)

This firmware turns the two motors of the [Polar Base](../README.md). It runs on a FYSETC E4 board (ESP32, two TMC2209 drivers). KStars and N.I.N.A. talk to it by USB or Wi-Fi.

> [!IMPORTANT]
> **Compiled and simulated, never run on a real board.** It was tried on a computer, with the real driver of KStars 3.8.6. Do the [first power-up](../motors/build.md#first-power-up-without-load) with the motors on the table.

It is a fork of the [OAPA firmware](https://github.com/michelebergo/oapa-firmware) 1.3.7 by Michele Bergo, under the MIT licence ([LICENSE-OAPA](LICENSE-OAPA)). The library AccelStepper, which is compiled in, is under the GPL version 3. So the compiled program follows the GPL version 3.

## Compile and load

**When?** At step 6 of the [first power-up](../motors/build.md#first-power-up-without-load), not before.

You need [PlatformIO](https://platformio.org/install/cli) and a USB-B cable. **Read the version printed on your board first: V1.3 or V1.0.**

**Before you compile:** if the small resistors beside the motor sockets are marked R220, change `HEMY_R_SENSE=0.11f` to `0.22f` in `platformio.ini`.

1. Main switch of the box OFF, motors unplugged. With a V1.0, then main switch ON and push START: this board gets no power from the USB cable (read in its schematic).
2. Open a terminal in the folder `upgrades/polar-base/firmware`.
3. Compile and load, with the line of **your** board:

   ```bash
   pio run -e hemy_base_e4_v13 -t upload
   ```

   ```bash
   pio run -e hemy_base_e4_v10 -t upload
   ```

4. Open the serial terminal at 115200 baud (`pio device monitor`). After a restart the board writes its name, version 2.4.0, and one line with the name of its Wi-Fi network. Type `$BASE?wifi` to read the key.

## The page of the base

Join the network `hemy-base-…` with its key, then open `http://192.168.4.1/base`. There, or on the first page, you can also give the name and password of a network of yours. The base then leaves its own network, and its page is `http://hemy-base-….local`. If it does not find your network for 30 s, it opens its own again.

| Tab | Use |
|---|---|
| **Base** | position, "on the marks", load of the telescope, direction of the motors, bench mode |
| **Move** | arrows, with the soft limits |
| **ASIAIR** | correction with an ASIAIR, taken from OAPA. We have not tried it, not even in the simulator |
| **System** | largest correction, update by Wi-Fi, list of events, network |

**STOP** is on every tab. It is sent again until the base answers. If the page says "STOP NOT RECEIVED", use the main switch.

An update by Wi-Fi takes only a file made for your board: `firmware.bin` of `hemy_base_e4_v13` or of `hemy_base_e4_v10`.

## The small program

[`tools/hemy_base.py`](tools/hemy_base.py) does the same from a computer with Python 3. Close KStars and N.I.N.A. first.

```bash
python3 tools/hemy_base.py --port /dev/cu.usbserial-10 status
```

```bash
python3 tools/hemy_base.py --host 192.168.4.1 middle 48.5
```

On Windows, the port is `COM5` for example, and USB needs `python -m pip install pyserial` once. `--help` gives the list of commands. The ones that you need:

| Command | Meaning |
|---|---|
| `status` | position, soft limits, load, state of the drivers, and why it refuses to move |
| `middle 48.5` | "both wheels are on the marks", with the latitude on the scale |
| `confirm` | "nobody touched the wheels": keep the saved position |
| `start marks`, `start ask` | at each power-up: take the marks for granted, or ask |
| `load light`, `load heavy` | up to 10 kg, or 10 to 15 kg |
| `invert x 1` | turn the azimuth motor the other way (`y`: altitude). Then tell the marks again |
| `service on`, then `motor x 1` or `turn y -0.5` | bench mode: turns of the motor or of the hand wheel, **without soft limits**. It ends after 10 minutes |
| `wifi`, `wifi off`, `wifi-join "network"` | Wi-Fi, by USB only |

## What is different from OAPA

- **One fixed scale:** 300 units per arcmin on both axes, at every latitude. The board calculates the motor steps from the geometry of the base.
- **Soft limits** of ± 7° and 21 to 64°. A refused move answers `error: …`, and KStars shows the reason.
- **Moves always end from the same side,** with a small move back at the end. The compensation of the programs is ignored.
- One motor at a time. No current at power-up and 5 s after each move.
- It refuses to move when it does not know the position: after a power cut, or when the 12 V was cut during a move.
- It keeps its own current and hold values. It reads the heat of the drivers if the board allows it.
- It stops when the PC is silent for 5 s during a move, or 20 s when the board calibrates itself with the images of N.I.N.A. It also stops when a network link closes. After a STOP, an alignment that the board calculates (N.I.N.A., "Controller aligns") starts again only when N.I.N.A. connects again.
- It answers `error: unknown command` to what it does not know. The word `stop` stops.
- Its Wi-Fi network has a key. The page and port 2323 refuse orders that come from another web page.
- Removed: homing with end-stop inputs, calibration of the steps, simulation, online update check.

The commands of the OAPA protocol are in [PROTOCOL-OAPA.md](PROTOCOL-OAPA.md). Ours begin with `$BASE`: `$BASE?` for the state, `$BASE=middle,48.5` for an order, with commas instead of spaces.

## Tests

No board is needed: a C++ compiler and Python 3 are enough.

```bash
pio pkg install -e hemy_base_e4_v13
```

```bash
./tests/run_tests.sh
```

It runs the 225 tests of OAPA, the tests of our rules, a comparison with the [3D model](../cad/params.py), and the **whole firmware on a simulated board**: motors, dead zone, drivers, end switches, power cuts, network.

With KStars installed, this one adds its real driver. It does not touch your settings:

```bash
python3 tests/check_kstars_driver.py /Applications/kstars.app/Contents/MacOS
```

`tests/build/base-sim` is the simulated base alone: KStars can connect to it at `localhost`, port 2323.

**What these tests cannot show:** the real friction, the heat, the noise on the wires, the real serial line of the drivers, and everything about a V1.3 board.
