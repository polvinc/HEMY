# Tests of the mount firmware on a simulated mount

These tests compile the real OnStepX sources of [`mount/firmware/OnStepX`](../OnStepX) as a normal program for a Mac, and connect them to a simulated mount: motors, memory (FRAM), GPS, home sensors, USB port. Then a Python program sends the same commands as KStars and checks what the axes really do.

Nothing here talks to a real mount, and **a test that passes here is not a test on a real mount**. See [What it cannot show](#what-it-cannot-show).

## Run the tests

You need a Mac with:

- the Apple command line tools (`xcode-select --install`), for `clang++`;
- Python 3.12 or newer;
- the Arduino library TinyGPSPlus, that the firmware needs anyway. If it is not in `~/Documents/Arduino/libraries/TinyGPSPlus`, give its `src` folder: `export TINYGPS=/path/to/TinyGPSPlus/src`.

```
./run_tests.py
```

It builds the firmware five times (default settings, the Power kit, the Homing kit, HEMY v2.1 with the Polar Base Light behind the mount, and one with a limit switch), runs all the tests in parallel and takes one to two minutes. The exit code is 0 only if everything is as expected.

| Command | What it does |
|---|---|
| `./run_tests.py park` | only the tests whose name contains `park` |
| `./run_tests.py --list` | the list of the tests |
| `./run_tests.py --no-build` | uses the programs of the last build |
| `./run_tests.py --jobs 2` | two tests, or two compilers, at the same time. Otherwise as many as the Mac can do |
| `./run_tests.py --compare 04f1ee9` | runs the tests also on the firmware of commit `04f1ee9`, the last one before the changes for Ekos. Each test must fail there, or be marked as "worked before too": this proves that the tests see the faults |

Everything that is built goes to the folder `build`, which git ignores. The sources of the firmware are copied there first, they are never modified.

## Test with the real INDI driver (optional)

`indi_check.py` starts an INDI server with the driver `indi_lx200_OnStep`, connects it to the simulated mount and does a short Ekos session: time and place, goto, meridian flip, pulses, park during a goto, stop during a park. It uses its own temporary home folder, your INDI settings are not touched. Run `run_tests.py` first, then give the folder that contains `indiserver` and the driver, for example the one inside KStars:

```
./indi_check.py /Applications/kstars.app/Contents/MacOS
```

## Test of HEMY v2.1 with two INDI drivers (optional)

`indi_base_link.py` puts the simulated [Polar Base Light](../../../upgrades/polar-base-light/firmware/README.md) behind a mount built with `HEMY_V21`, and connects the two real drivers of KStars to the two serial ports of the mount: ports exchanged, corrections of the pole while the mount tracks and during a goto, base unplugged. Run the tests of both firmwares first. It takes about two minutes:

```
./indi_base_link.py /Applications/kstars.app/Contents/MacOS
```

## Files

| File | Content |
|---|---|
| `run_tests.py` | the tests |
| `indi_check.py` | the optional test with INDI |
| `indi_base_link.py` | the optional test of HEMY v2.1 with two INDI drivers |
| `build.sh` | builds one simulator. `NAME=VALUE` changes a setting of a copy of `Config.h`, for example `./build.sh -o build/quiet HEMY_KIT_QUIET=1` |
| `sim_core.cpp`, `sim_prefix.h`, `shim/` | the simulator: clock, step pulses, pins, serial ports, FRAM, GPS, motor drivers, and small copies of the Teensy libraries |
| `web/module_sim.cpp`, `web/esp/` | the program of the Wi-Fi module on a Mac, with an imitation of the libraries of the ESP32 |
| `web/page_tests.py` | the tests of the web page, called by `run_tests.py`: commands, direction buttons, STOP, lost link, passwords, update |
| `web/sky_check.py` | optional: compares the positions computed by the page with those of astropy. It needs astropy and Node.js |

You can also start the simulator alone and connect KStars to it: `build/new/default --usb 9999`, then a network connection to `127.0.0.1`, port 9999. A wrong option, for example `build/new/default --help`, prints the list of the options. If it starts with an empty memory on a Mac that is very busy, it may show error 15 (settings memory) and refuse the gotos: the clean-up of the memory took too long. Start it again. The control port (9990) gives the true angles of the axes (`pos`), and can move a pin, break a home sensor, reset the board and more.

To see the web page with a simulated mount, start both programs, then open `http://127.0.0.1:8088`:

```
build/new/default --usb 9999 --wifi 9998
```

```
build/new/web-module/module 8088 9998 build/module.nv
```

## What it cannot show

- Anything mechanical or electrical: lost steps, vibrations, backlash, flexure, noise, currents, temperatures, the wiring, the polarity of a sensor.
- The timing of the real processor. The simulated firmware runs on a much faster computer with a virtual clock, interrupts never collide, and the USB, SPI and I2C drivers of the Teensy are replaced.
- Real home sensors. The simulated ones are perfect, or swapped, or dead: a loose contact that comes and goes, or a slipping flag, is not tested.
- The link to the Polar Base Light (`HEMY_V21`): the pins, the levels, the crossbar and the FlexIO of the chip, the noise on the wires. The simulator only knows which pins the firmware asks for, the speed of the line and the size of the buffers.
- The real GPS, the Wi-Fi module and the hand controller. The program of the module runs with an imitation of its libraries: neither the radio, nor its memory, nor its speed are tested. The tests send the same messages as the page, but they do not open a browser.
- Faults that nobody thought of: each test looks at one situation.
