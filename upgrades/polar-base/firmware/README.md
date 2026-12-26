# Firmware of the motorized Polar Base

[Polar Base](../README.md) · [Motors](../motors/README.md) · [Build](../motors/build.md) · [Use](../motors/use.md) · **Firmware** · [KStars](../kstars.md)

This firmware turns the two motors of the [Polar Base](../README.md). It runs on a FYSETC E4 board (ESP32, two TMC2209 drivers). KStars and N.I.N.A. talk to it by USB or Wi-Fi.

**You have the small one, the [Polar Base Light](../../polar-base-light/README.md)?** It has its own builds and a few orders of its own: read [its section](#the-polar-base-light) first.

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

An update by Wi-Fi takes only a file made for your board and your base: `firmware.bin` of `hemy_base_e4_v13` or of `hemy_base_e4_v10`.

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

## The Polar Base Light

The same firmware, with other belts, other limits and **no end switches**. Everything above stays true, except what follows. The wiring and the evening are in the [guide of its motors](../../polar-base-light/motors/README.md).

> [!WARNING]
> Load the build of **this** base: `hemy_light_e4_v13` or `hemy_light_e4_v10`. With the build of the large base, the limits are wrong and the motor can run into a metal stop. By Wi-Fi, a board refuses the file of the other base. By USB, nothing stops you.

```bash
pio run -e hemy_light_e4_v13 -t upload
```

```bash
pio run -e hemy_light_e4_v10 -t upload
```

There is no START button and no `load` setting. The board must know two things before a motor moves:

| Command | Meaning |
|---|---|
| `rod 104` | name of the threaded rod: 87, 104 or 124. **It is not the sawn length,** which is 9 mm more: 96, 113 or 133 mm. It is saved. Another rod makes the position unknown |
| `gap 23.8 middle` | "the azimuth is in its middle", and the gap in mm between the nut under the bar and the yoke, from the [table](../../polar-base-light/use.md) |
| `gap 23.8` | only the altitude again. The azimuth must be known |
| `middle 48` | the same as `gap … middle`, with the latitude instead of the gap |

For KStars and for a serial terminal, these are `$BASE=rod,104` and `$BASE=gap,23.8,middle`. A gap that the rod cannot have is refused.

**Both motors work from 40 to 50.9° of latitude, with the rod of 104 mm.** Outside, one or both axes are for the hand, and the firmware refuses to turn their motor:

| Rod | Stops, calculated | Altitude motor | Azimuth motor |
|---|---|---|---|
| 87 | 48.5 and 65.5° | **no**: take it off the base | yes |
| 104, with a stop sleeve of 19.5 mm | 35.3 and 51.2° | 36.1 to 50.9° | from 40° |
| 124, with a stop sleeve of 36 mm | 18.4 and 38.5° | **no**: take it off the base | **no**: take it off the base |

- **Below 40°, the azimuth motor stands in the way of the saddle knobs.** The firmware only refuses to turn it. It does not know if the motor is still on the base: if you drive the altitude below 40°, take the azimuth motor off before the mount turns.
- **When one axis is for the hand,** ask for the other one alone: the arrows of the page, or an adjustment by hand in KStars with 0 for the first. The automatic correction of KStars asks for both axes in one order: it is refused, and nothing moves. `Controller aligns` of N.I.N.A. moves the free axis once or twice at most, then stops with the reason: it corrects nothing.

> [!WARNING]
> **At the top, only 0.4 mm of the rod is left between the soft limit and the metal,** 1 mm at the bottom. So measure the gap with a caliper, to 0.3 mm or better. If it is wrong by more than 0.4 mm, the altitude motor can run into the stop. The azimuth stops at ± 6.0°, about half a degree before the metal.
>
> These limits are only as good as the rod and the gap that you gave. The board does not notice a motor that slips. Stay beside it, with a hand near the main switch.

What the motors do, calculated from the [numbers of the 3D model](../../polar-base-light/cad/params.py):

| | Altitude, at 48° | Azimuth, in the middle |
|---|---|---|
| Belt | 60 teeth driven by 16: 3.75 | 48 teeth driven by 16: 3 |
| Thread | M6 x 1: the rod stands still, the nut turns with the wheel | M8 x 1.25: the screw turns with the wheel, the nut swivels on the tripod plate |
| One turn of the wheel | 45.5 arcmin, 12 000 steps of the board | 98.8 arcmin, 9 600 steps |
| Steps of the board | 4.4 for 1 arcsec | 1.6 for 1 arcsec |
| One full step of the motor | 3.6 arcsec | 9.9 arcsec |
| Highest step rate, 3000 per second | 11 arcmin per second | 31 arcmin per second, only on the hidden part of a move |
| 1°, simulated, at the speed that KStars asks for | 11 s | 8 s |

- **Currents:** 1000 mA in azimuth and 1200 mA in altitude. `current 1000 1200` changes them. More than 1100 and 1350 mA is refused: these limits come from the force at a metal stop, for motors of 0.42 to 0.45 N·m at 1.5 A. For another motor, calculate them again. With 700 mA in azimuth, the motor would stall when the friction is at its worst (calculated). With resistors marked R220, the driver gives about 960 mA at most, by calculation.
- **Direction:** seen on the end of the shaft, `motor x 1` must turn the azimuth motor **clockwise**, and `motor y 1` the altitude motor **anticlockwise**. We do not know the order of the coils of your motors. If they turn the other way, send `invert x 1` and `invert y 1`. If both motors are the same, with the same lead, both are wrong or none.
- **Play:** when it changes direction, the azimuth drive loses about 7 arcmin, 13 at worst, if its second nut is set (calculated). With this nut loose, up to 26. Each move ends clockwise seen from above. To go the other way, the base first goes 30 arcmin too far, then comes back. So the motor cannot stop below about −5.5°.
- **The first move of the azimuth** after `gap … middle`, after `middle` or after a STOP can be wrong by the whole play, because the screw stands anywhere in it. The next ones are right. When the board calculates the alignment itself, it takes up the play first.

**Assumed, to measure on the bench:** the currents, the play and the way of 30 and 1.6 arcmin that takes it up (`$BASE=deadzone,x,2915,78` and `$BASE=deadzone,y,422,0`, in steps), the ramp of 4000 steps/s² and the 3000 steps/s. The ramp and the step rate are those of the large base: a PC cannot prove that the real board keeps up.

**Not tested:** everything on a real board and a real base. It was compiled for both boards, and simulated with its play, its metal stops and the driver of KStars. The currents, the direction, the heat and the real play are still to be measured.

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

It runs the 225 tests of OAPA, the tests of our rules, a comparison with the 3D model ([large](../cad/params.py), [light](../../polar-base-light/cad/params.py)), and the **whole firmware on a simulated board**: motors, dead zone, drivers, end switches, power cuts, network. Our tests run once for each base. For the light one, [`check_geometry.py`](tests/check_geometry.py) calculates the base a second time from numbers of its own, and compares them with the 3D model.

With KStars installed, this one adds its real driver. It does not touch your settings:

```bash
python3 tests/check_kstars_driver.py /Applications/kstars.app/Contents/MacOS
```

Add `light` at the end for the Polar Base Light.

`tests/build/base-sim` is the simulated base alone: KStars can connect to it at `localhost`, port 2323. The light one is `tests/build/light/base-sim`.

**What these tests cannot show:** the real friction, the heat, the noise on the wires, the real serial line of the drivers, and everything about a V1.3 board.
