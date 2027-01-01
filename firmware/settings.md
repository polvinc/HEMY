[Home](../README.md) · [Firmware](README.md) · **Settings** · [Guiding](guiding.md)

# Firmware settings

The reference for people who change something. To install the firmware, see [Firmware](README.md).

[Options](#options-of-your-mount) · [Commands](#send-a-command) · [Date and place](#date-time-and-place) · [Speed](#slew-speed) · [Limits](#limits) · [Home](#home-position-and-direction-of-the-axes) · [Home sensors](#find-home-with-sensors) · [After an update](#after-an-update) · [Troubleshooting](#troubleshooting) · [Values](#settings-made-for-hemy) · [Pins](#pins) · [Board of v2.1](#board-of-hemy-v21) · [Wi-Fi module](#settings-of-the-wi-fi-module) · [Build and test](#build-from-a-command-line) · [Known limits](#known-limits)

## Options of your mount

They are at the top of [`Config.h`](OnStepX/Config.h). After a change, flash again. **For a HEMY v2.1, and for a v2.0 without kits, change nothing.**

| Line | Value | For |
|---|---|---|
| `HEMY_V21` | `ON` | only a v2.1 with the large board and the [link board](../hemy-v2.1/boards/linkboard/README.md). **Never a v2.0, even with every kit:** the pads of `H1` are used differently. Choose also **Tools > USB Type > Dual Serial**. If you forget one of the two, the program does not compile and says which. On the board FYSETC ERB it is on by itself |
| `HEMY_KIT_POWER` | `ON` | v2.0 with the Power kit: RA stays within ±180°, because a cable twists in the axis. Keep the meridian limits at 15° or less |
| `HEMY_KIT_HOMING` | `ON` | v2.0 with the Homing kit. **Never without both sensors** |
| `HEMY_KIT_QUIET` | `AUTO`, `0` to `3` | quiet mode of the motors, see below. `AUTO`: `1` on a v2.1, `0` on a v2.0. A v2.0 with the Quiet kit takes `1`, `2` or `3` |
| `HEMY_STALL_GUARD` | `AUTO`, `0` to `255` | v2.1 on the board FYSETC ERB only: [StallGuard](#stallguard). `AUTO`: `1`, it measures and never stops a move |
| `HEMY_USB_FULL_SPEED` | `ON` | v2.0 with a saddle harness on the USB adapter PCB09: USB at 12 Mbit/s. `OFF` with a link board. See the [wiring guide](../hemy-v2.0/wiring.md#usb) |

`HEMY_V21` sets three things together. `HEMY_KIT_POWER` and `HEMY_KIT_HOMING` then change nothing.

- RA within ±180°.
- The two home sensors.
- A second serial port on the same USB cable, for the [Polar Base](../polar-base/README.md), 115200 baud. The computer shows the mount first, then the base.

| `HEMY_KIT_QUIET` | RA motor | DEC motor | Current |
|---|---|---|---|
| `0` | 17HM15-0904S | 17HM15-0904S | 0.8 A in tracking, 1.0 A in slews |
| `1` | 17HM15-0904S | 17HM15-0904S | 0.8 A |
| `2` | 17HM15-1684S | 17HM15-0904S | 1.68 A in RA, 0.8 A in DEC |
| `3` | 17HM15-1684S | 17HM15-1684S | 1.68 A |

**Never set 1.68 A for a 17HM15-0904S:** it is made for 0.9 A and would overheat. Values `1` to `3` also set StealthChop, 16 microsteps and 1.25° per second in slews.

The currents on this page are peak values: 1.0 A peak is 0.71 A RMS, below the 0.9 A of the 17HM15-0904S. 1.68 A peak is 1.19 A RMS, too much for it.

**Reducers of 101:1.** If you counted 101 turns at [step 5 of the v2.0 assembly](../hemy-v2.0/assembly.md#step-5-check-the-dec-reducer), or at [steps 1 and 8 of v2.1](../hemy-v2.1/build.md#1-ra-reducer-fit-the-large-pulley), set `AXIS1_STEPS_PER_DEGREE` and `AXIS2_STEPS_PER_DEGREE` to `25137.778`. Leave `PEC_STEPS_PER_WORM_ROTATION`.

## Send a command

Use the Serial Monitor (**No Line Ending**, 9600 baud) or, on the web page, **Settings > Commands**. A command starts with `:` and ends with `#`. Only one program can use the USB port: close the Serial Monitor before you open another one.

| Command | Answer | Meaning |
|---|---|---|
| `:GVP#` | `On-Step#` | the firmware runs |
| `:GVN#` | `10.25i#` | version |
| `:GX89#` | `0` or `1` | `0`: date and time known. `1`: not yet |
| `:GXA0#` | `0` | the motor settings of `Config.h` are in use |
| `:GX97#` | `1.3#`, v2.1: `1.2#` | slew speed, degrees per second, cut after one decimal: 1.33 and 1.25 |
| `:GXE4#`, `:GXE5#` | `24889#` | steps per degree, RA and DEC. `25138#` with 101:1 |
| `:Te#`, `:Td#` | `1` | start, stop tracking. `:Te#` answers `0` without the date and time |
| `:Mw#` `:Me#` `:Mn#` `:Ms#` | none | move west, east, north, south, once tracking runs |
| `:Q#` | none | **stop** |
| `:RS#`, `:RM#` | none | these moves at 1° per second, or slow (5° per minute) |
| `:hF#` | none | Home (Reset): "the mount is at home". **Switches the motors off** |
| `:hC#` | none | go home, or search for home with the sensors |
| `:hP#`, `:hR#` | `1` if accepted | park, un-park |
| `:hD#` | two figures | home sensors, RA first. `1` = flag seen |
| `:ERESET#` | none | restart the board |
| `:GXU1#`, `:GXU2#` | a list | state of the motor driver, RA and DEC. `GF`: fault, or no answer. `ST`: at rest |
| `:XR#` | `0,1` for example | v2.1: direction of the motors, RA then DEC. `1` = the other way than in `Config.h` |
| `:XR1,1#`, `:XR2,1#` | `1` = done | v2.1: turn RA or DEC round, `0` in place of the second `1` = back. Only with the motors off, after `:hF#`. Remembered |
| `:EUPDATE#` | none | v2.1: the board becomes the USB drive `RPI-RP2`, for a [new program](README.md#hemy-v21) |

## Date, time and place

**Nothing moves until the date and time are known.** This is a safety setting.

- **GPS, v2.0 only:** outside, it gives everything. It stops searching 10 minutes after power-up: then switch off and on.
- **Your program or the web page** can send them.
- **By hand,** in this order. Each command answers `1`:

| Command | Example | Meaning |
|---|---|---|
| `:SG...#` | `:SG-01#` | hours to **add to local time to get UTC**. France: `-01` in winter, `-02` in summer |
| `:SC...#` | `:SC12/31/26#` | local date, month first |
| `:SL...#` | `:SL22:30:00#` | local time |
| `:St...#`, `:Sg...#` | `:St+48*51#`, `:Sg-002*21#` | latitude and longitude, here Paris. **East is negative** |

The offset and the place stay in memory. The date and time do not.

## Slew speed

The board remembers the last speed.

| Command | v2.0 | v2.1, or v2.0 with the Quiet kit |
|---|---|---|
| `:SX93,3#`, the value of `Config.h` | **1.33° per second** | **1.25° per second** |
| `:SX93,4#` | 0.9 | 0.8 |
| `:SX93,5#` | 0.7 | 0.6 |
| `:SX93,2#` | 2.0, the speed of v2.0 before January 2027 | 1.9 |
| `:SX93,1#` | 2.7: **do not use**, the motors can stall under 12 V | 2.5: **do not use** |

**Why slower:** the slower a motor turns, the more torque it has. RA torque left with 30 % kept in reserve, calculated, nobody has measured it: 36 N·m at 1.33° per second and 34 N·m at 1.25 in quiet mode, against 26 at 2°, all with 11 V. The heaviest telescope allowed asks for 24. A goto of 180° takes 2 min 15 s, or 2 min 24 s at 1.25, in place of 1 min 30 s.

There is no answer. Check with `:GX97#`.

## Limits

| Limit | New board | Read | Change, for example |
|---|---|---|---|
| Lowest altitude | −10° | `:Gh#` | `:Sh+10#` |
| Highest altitude | 80° | `:Go#` | `:So85#`. `:So90#` switches it off: only if the tube passes freely above the tripod |
| Past the meridian, east side | 60 min (15°) | `:GXE9#` | `:SXE9,30#` for 30 min |
| Past the meridian, west side | 60 min (15°) | `:GXEA#` | `:SXEA,30#` for 30 min |

- **Never set the meridian limits above 60 minutes:** the cables would be pulled.
- At a limit, tracking stops. A goto or a park may leave the limit. Past the meridian, send the goto again: the mount changes side.
- Tracking also stops 12 hours after the meridian, near the pole (error 6): send the goto again.
- A direction button can still push the mount further above 80°: look at the tube.
- The limits trust the position in memory. If somebody turned an axis by hand, they are wrong until you put the mount [at home](#home-position-and-direction-of-the-axes) and press **Home (Reset)**.

## Home position and direction of the axes

Home: the saddle above the mount, its groove pointing at the celestial pole.

<!-- same: dec -->
**The DEC axis has no brake.** Balance the tube. Hold it from switch-on until the mount tracks, and when you switch off.

1. Put the mount at home. DEC turns by hand. RA does not, its brake is closed: start tracking with `:Te#`, which switches the motors on, then use the direction buttons.
2. Send `:hF#`, or press **Home (Reset)** on the web page, tab **Move**. This switches the motors off.
3. Start tracking again: without it, the direction buttons do nothing.
4. Move each axis slowly. If one turns the wrong way ([how to see it](../hemy-v2.0/first-night.md#first-power-up)), set `AXIS1_REVERSE` (RA) or `AXIS2_REVERSE` (DEC) to `ON` and flash again. **On HEMY v2.1 no new program is needed:** **Home (Reset)**, then **Settings > Direction of the motors** on the web page, or `:XR1,1#` (RA), `:XR2,1#` (DEC).

After a power cut, the mount trusts its last position and accepts a goto, even if an axis was turned by hand. So start tracking, then do a plate solve and a sync, or a **Find Home**, before the first goto.

## Find Home with sensors

For HEMY v2.1 and the Homing kit. Both axes move, and the limits do not apply: look at the path of the tube and stay near **STOP**.

| When | What the mount does |
|---|---|
| A sensor and the memory disagree, more than 10° from home | nothing moves |
| After **Home (Reset)** | RA alone, then DEC alone, each by 30° at most |
| First search after a power-up, near home or far below the pole | RA alone, then DEC alone, at most about 20° past the expected place |
| All other searches | both together, the same 20° |
| More than 135° from home | refused |

If a search fails, the web page shows **Limit or home sensor** (other programs: **Limit sense**, error 3), and gotos, park and search are refused until **Home (Reset)**. Look before you press again:

- **The axis turned towards home:** it was perhaps too far. Bring it nearer with the buttons, then **Home (Reset)**, tracking, **Find Home**.
- **It turned away, or went past:** a sensor is unplugged, dead or swapped with the other. Turn one axis across home and send `:hD#`: only its own figure may change.

A dead sensor **and** an axis turned by hand with the power off are not detected together. Leave **Look for home at each start** off.

## After an update

Flashing keeps the values in memory. Take the telescope off, then:

1. Send `:SX93,3#`, **otherwise a v2.0 keeps its former speed of 2° per second.** Then `:GX97#`: the answer is `1.3#`. HEMY v2.1, or the Quiet kit: `1.2#`, and `:GX92#` gives about `32.143`, or `31.825` with reducers of 101:1.
2. Send `:GXA0#`. If the answer is `1`, send `:SXAC,1#`, then `:ERESET#`.
3. Check the [limits](#limits).
4. Coming from a firmware older than December 2026: record the PEC again, upload your object list again, and choose the guiding speed while tracking is off.

After a park or a changed setting, wait 10 s before you switch off: the memory is written little by little.

## Troubleshooting

| Problem | Check |
|---|---|
| The computer does not see the mount | 12 V on? Cable with data? Only one USB cable? If the saddle has a USB socket, use that one. To use the one of the main board, first unplug the USB adapter PCB09 (v2.0). HEMY v2.1: the USB-C socket of the ERB and the one of the saddle are the same line, never use both. On Linux, `00-teensy.rules` |
| The upload asks for the button of the Teensy | the main board has none. Switch off and on while the Teensy window is open. If it still fails, flash the Teensy on a MicroMod carrier board with a BOOT button |
| `TMCStepper.h` or `TinyGPSPlus.h: No such file` | install the two libraries |
| Many errors about `Config.h` | this is the official OnStepX: it rejects the HEMY settings. Use the one of this repository |
| Warning about `strncpy` in `TinyGPS++.cpp` | normal |
| No answer to `:GVP#` | the port, **No Line Ending**, another program on the same port |
| The mount answers, nothing moves | `:GX89#` answers `1`: date and time missing. `0`: start tracking. Parked: `:hR#` |
| The GPS never finds the time | go outside. Is the antenna on the main board, not on the Wi-Fi module? |
| A motor vibrates without turning | switch off, then check its wires: blue with red, black with green |
| A motor stalls in a slew | `:SX93,4#`, belt tension, balance, weight |
| No network `HEMY-SWS` | wait 30 s. Module flashed? The right way round? |
| The page opens but shows no mount | test `:GVP#` by USB, then refit the module |
| Password forgotten | flash the module with the adapter and **Tools > Erase All Flash Before Sketch Upload > Enabled** |

**LED at start-up,** red on the main board of v2.0, on v2.1 the one near the processor:

| Flashes | Meaning |
|---|---|
| Steady | no error |
| 1 | the settings memory does not answer. Gotos are blocked, your settings are kept. Switch off and on. See the [known issues](../hemy-v2.0/wiring.md#known-issues-of-the-boards) |
| 2 | a stored value is out of range |
| 4 | a motor axis did not start |
| 5 | v2.0: no GPS, or nothing found in 10 minutes: enter the date and time |

Once the motors have been on, this LED shows the movement of the mount.

Still stuck? [Discussions](https://github.com/polvinc/HEMY/discussions) or [Discord](https://discord.gg/SYYkTSaXZt).

## Settings made for HEMY

The other lines of [`Config.h`](OnStepX/Config.h) that matter. `AXIS1` is RA, `AXIS2` is DEC.

### Motors

| Setting | Value | Meaning |
|---|---|---|
| `MOUNT_TYPE` | `GEM` | equatorial mount with meridian flip |
| `AXISn_DRIVER_MODEL` | `TMC5160` | motor drivers |
| `AXISn_STEPS_PER_DEGREE` | 24888.889 | 400 steps × 64 × 350 ÷ 360. One microstep: 0.145″ |
| `AXISn_DRIVER_MICROSTEPS`, `_GOTO` | 64, 4 | tracking, slews |
| `AXISn_DRIVER_IRUN`, `_IGOTO` | 800, 1000 | current in mA, tracking, slews |
| `AXISn_DRIVER_IHOLD` | `OFF` | at rest, half of the tracking current |
| `AXISn_DRIVER_STATUS` | `OFF` | **leave it off:** a temperature warning would switch both motors off, and DEC has no brake |
| `PEC_STEPS_PER_WORM_ROTATION` | 89600 | one turn of the input of the RA reducer, about 862 s |
| `SLEW_RATE_BASE_DESIRED` | 1.33, quiet mode 1.25 | degrees per second. Faster means less torque under 12 V |
| `SLEW_ACCELERATION_DIST` | 1.1, quiet mode 1.0 | degrees to speed up or slow down. Change it with the speed: these values keep the acceleration of 2° per second with 2.5° |
| `SLEW_RAPID_STOP_DIST` | 0.7, quiet mode 0.6 | degrees to stop a cancelled slew |

### Safety

| Setting | Value | Meaning |
|---|---|---|
| `LIMIT_STRICT` | `ON` | no movement without the date and time, then the limits are active |
| `TRACK_AUTOSTART` | `OFF` | tracking never starts by itself |
| `TIME_LOCATION_SOURCE_FALLBACK` | `OFF` | without GPS, no invented date |
| `GUIDE_TIME_LIMIT`, `GUIDE_ANGLE_LIMIT` | 120, 60 | a move with the buttons stops after 120 s or 60° |
| `PARK_STRICT` | `ON` | **Un-Park** only on a parked mount |
| `MFLIP_GOTO_PAST_MERIDIAN` | `ON` | a goto past the meridian changes side |
| `PIER_SIDE_SYNC_CHANGE_SIDES` | `OFF` | a sync near the meridian does not change the side |
| `AXIS1_LIMIT_MIN`, `_MAX` | −180, 180 | RA, in hour angle. **Never more:** RA could turn the wrong way round |
| `AXIS2_LIMIT_MIN`, `_MAX` | −90, 90 | DEC |

Keep the first three together.

### Electronics

| Setting | Value | Meaning |
|---|---|---|
| `PINMAP` | `OFF` | the pins are listed at the top of `Config.h` |
| `NV_DRIVER` | `NV_MB85RC64` | memory of the settings (FRAM) |
| `MOUNT_COORDS_MEMORY` | `ON` | the position is kept with the power off |
| `TIME_LOCATION_SOURCE` | `GPS` | receiver ATGM336H-6N-74, 115200 baud |
| `TIME_LOCATION_PPS_SENSE` | `HIGH` | uses the precise pulse of the GPS |

## Pins

Pins of the Teensy MicroMod. Do not change them.

| Signal | RA | DEC |
|---|---|---|
| Enable | 24 | 42 |
| Step | 22 | 40 |
| Direction | 25 | 41 |
| Driver select (SPI CS) | 10 | 43 |
| Home sensor, HEMY v2.1 | 30 (`H1` pad 5) | 31 (`H1` pad 6) |
| Home sensor, Homing kit of v2.0 | 2 (`H1` pad 3) | 33 (`H1` pad 4) |

| Shared | Pin or port |
|---|---|
| SPI of the drivers | MOSI 11, MISO 12, SCK 13 |
| GPS | `Serial2`, 115200 baud. Pulse on 5 |
| Wi-Fi module | `Serial4`. Boot 36, reset 23 |
| Hand controller, socket "SHC" | `Serial1`, 9600 baud |
| Polar Base, HEMY v2.1 | from the base 2 (`H1` pad 3), to the base 33 (`H1` pad 4), 115200 baud |
| Status LED | 37 |

## Board of HEMY v2.1

The board FYSETC ERB V2.0. Wiring and first tests: [electronics of HEMY v2.1](../hemy-v2.1/boards/erb/README.md). What differs from the tables above:

| | HEMY v2.1 |
|---|---|
| Processor, drivers | RP2040, two TMC2209 |
| Current | the same values. The driver has steps of about 55 mA and takes the one below |
| Memory | FRAM MB85RC256V. Any FRAM of 8 KB or more at the address 0x50 works too |
| Date, time, place | the computer or the web page. No GPS |
| `AXISn_DRIVER_STATUS` | not used. A hot driver, a short circuit, or lost settings stop both motors and close the brake |
| If the program hangs | in a fast move, no more steps after 0.5 seconds. After 7 seconds the brake closes, after 8 the board restarts: motors off |
| If a motor driver cuts its motor | the brake of RA closes at once, error 1. `:Te#` answers `0` as long as the fault is there |
| `AXIS1_POWER_DOWN` | must stay `OFF`, the compiler refuses the rest |

| Signal | RA, `GEAR MOTOR` | DEC, `SELECTOR MOTOR` |
|---|---|---|
| Enable, direction, step | 8, 9, 10 | 14, 15, 16 |
| Driver, UART | 11 | 17 |
| Stall, `DIAG` | 13 | 19 |
| Home sensor | 24, `ENDSTOP` | 25, `SENSOR` |

| Shared | Pin |
|---|---|
| Brake | 23, `SERVO` |
| Polar Base | to the base 4, from the base 5 |
| Wi-Fi module | to the module 28, from the module 29 |
| FRAM | SDA 2, SCL 3 |
| Status LED | 20 |

After a fault of a driver, the mount can start again after three seconds. **But it has perhaps lost its place, and does not know it:** first a plate solve and a sync, or **Find Home**.

### StallGuard

The TMC2209 can feel that its motor is about to stall. HEMY can then stop the move. **As delivered, it only measures (`HEMY_STALL_GUARD` at `1`) and stops nothing:** the right value depends on your telescope and on your motors, nobody can give it in advance. And it is not a protection against a collision:

- it feels nothing below 1° per second, so nothing while the mount follows the sky;
- a harmonic reducer turns one hundred times slower than its input, and pushes that much harder: the tube would bend before the motor stalls;
- it needs StealthChop: `HEMY_KIT_QUIET` at `1` or more, as on every v2.1.

What it is good for: a goto that stalls because of the cold or of a cable no longer loses the position without a word. To set it, with the telescope on and balanced:

1. Change nothing in the program: it measures already.
2. Send `:GXU1S#` and `:GXU2S#` once: this empties them. Do ten long gotos in every direction, on a cold night if you can.
3. Send them again. Each answers its lowest load value, from 0 to 510, then `0` or `1`. **A small number is a heavy load.**
4. Take the smaller of the two, and write one quarter of it in `HEMY_STALL_GUARD`: the driver stops the move at twice the number that you write. [Compile](#build-from-a-command-line) and flash.
5. Ten more gotos. If one stops for nothing (the second figure is `1`), take a smaller number. If the lowest value was under 40, go back to `AUTO`: it only measures again.

When RA stalls, its brake closes at once. DEC has no brake.

After a stop by StallGuard, the place is lost: plate solve and sync, or **Find Home**, before the next goto.

## Settings of the Wi-Fi module

| Setting | Value | Meaning |
|---|---|---|
| `HOST_NAME` | `HEMY-SWS` | name of the network |
| `AP_PASSWORD`, `PASSWORD_DEFAULT` | `password` | **change both.** Read at the first flash only; later, **Settings > Wi-Fi** on the web page |
| `AP_IP_ADDR` | 192.168.0.1 | address of the page. Programs: ports 9996 to 9998 stay open, 9999 closes after one second |
| `OPERATIONAL_MODE` | `WIFI` | the page works only with Wi-Fi |
| `SERIAL_BAUD_DEFAULT`, `SERIAL_BAUD` | 9600, 115200 | link with the Teensy: starts slow, then fast |

The module can also join your own Wi-Fi network: **Settings > Wi-Fi**. If this network does not answer, the module opens its own again. How the page is made: [SmartWebServer](SmartWebServer/README.md).

## Hand controller

v2.0 only. The socket "SHC" of the main board is for a Smart Hand Controller. **Never plug anything in with the power on: it carries 5 V.** The firmware is ready (`ST4_HAND_CONTROL` is `ON`), but this repository has no hand controller for it. Use the web page.

## Build from a command line

With [arduino-cli](https://arduino.github.io/arduino-cli/), in the folder that holds `OnStepX` and `SmartWebServer`:

| For | Command |
|---|---|
| Mount v2.0 | `arduino-cli compile -b teensy:avr:teensyMM OnStepX` |
| HEMY v2.1 on the ERB, with [PlatformIO](https://platformio.org/install/cli) | `pio run -c platformio-erb.ini`. The file is `.pio/build/erb/firmware.uf2` |
| HEMY v2.1 on the large board, after `HEMY_V21` on `ON` | `arduino-cli compile -b teensy:avr:teensyMM:usb=serial2 OnStepX` |
| Wi-Fi module | `arduino-cli compile -b esp32:esp32:esp32c3 SmartWebServer` |

Versions checked: Arduino IDE 2.3.8, arduino-cli 1.4.1, Teensy 1.59.0, esp32 3.3.0, TMCStepper 0.7.3, TinyGPSPlus 1.0.3. The mount program takes about 160 kB of code (168 kB for v2.1 on the large board, 184 kB of 2 MB on the ERB), the Wi-Fi program 92 % of its space.

## Tests

They run the real sources on a simulated mount, on a Mac, in one to two minutes. All about them: [tests](tests/README.md).

```bash
cd firmware/tests
./run_tests.py
```

| Program | Checks |
|---|---|
| `run_tests.py` | the firmware with each option, the program of the Wi-Fi module |
| `indi_check.py` | a short Ekos session with the real INDI driver of KStars |
| `indi_base_link.py` | HEMY v2.1 and the Polar Base, two INDI drivers on one USB cable |
| `erb_board/test_erb.js` | the real file of the board, on an emulated RP2040 |

## Known limits

- The simulator shows nothing mechanical or electrical: lost steps, currents, heat, noise, wiring, radio.
- The mount takes up to 4 s to read your own list of objects, and does not hear STOP meanwhile. The page reads this list only while the mount is still.
- With an alignment on three or four stars, the measured error of the polar axis can be wrong by several arcmin (simulated). Take six.
- The mount cannot flash the Wi-Fi module: the command `:ESPFLASH#` of OnStepX is for another module, the ESP8266, and is off.
- What changed from one version to the next: [changelog](../CHANGELOG.md).
