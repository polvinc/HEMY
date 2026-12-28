# HEMY firmware guide

*[Home](../README.md) · **Step 5 of 6**, during [step 15.3 of the assembly](../hemy-v2.0/assembly.md#step-15-fit-the-electronics-wire-them-and-test-them) · Next: [first power-up](../hemy-v2.0/first-night.md#first-power-up)*

This page tells you how to install the program of the mount. The program is called **OnStepX**. It runs on the **Teensy**, the small processor board that you plugged into the main board. To "flash" means to copy the program into it, through a USB cable. You do it at step 15.3 of the assembly guide, before you close the mount.

- **First flash:** do sections 1 to 5, then go back to step 15.3. It sends you to the [first power-up](../hemy-v2.0/first-night.md#first-power-up), and [section 6](#6-first-settings) gives the commands for it.
- **With the Wi-Fi option:** flash the [Wi-Fi module](#wi-fi-module) before you fit it at step 15.2. You can do it on another day, before the assembly.
- **For later:** [troubleshooting](#troubleshooting), [update](#update-a-mount-that-already-works), [all the settings](#settings-made-for-hemy).

You need:

- a computer with Windows, macOS or Linux;
- a USB-C cable that carries data, not only power;
- the main board, wired and checked with the [wiring guide](../hemy-v2.0/wiring.md);
- your 12 V supply with its fuse.

> [!WARNING]
> <!-- same: supply -->
> **12 V only, plus in the centre of the plug, with a 5 A fuse on the cable.** Never more than 19 V, never 24 V. A reversed supply can destroy the electronics.
>
> - Remove the telescope before you flash or test. This firmware ran in a simulator: it has **not been tested on a mount** yet.
> - Do not use the official version of OnStepX. Its current version rejects the HEMY settings.

## 1. Install the tools

| Tool | Version checked | Where |
|---|---|---|
| Arduino IDE | 2.3.8 | [arduino.cc/en/software](https://www.arduino.cc/en/software) |
| Board package "Teensy" | 1.59.0 | Boards Manager |
| Library TMCStepper, by teemuatlut | 0.7.3 | Library Manager |
| Library TinyGPSPlus, by Mikal Hart | 1.0.3 | Library Manager |

No other library is needed.

1. Install the Arduino IDE and start it.
2. Open the preferences: **File > Preferences** on Windows and Linux, **Arduino IDE > Settings** on macOS.
3. In **Additional boards manager URLs**, paste this address. If the field already contains one, separate them with a comma.

   ```text
   https://www.pjrc.com/teensy/package_teensy_index.json
   ```

4. Click **OK**.
5. Open **Tools > Board > Boards Manager**. Search for `teensy`, choose version 1.59.0 and install it.
6. Open **Tools > Manage Libraries**. Search for `TMCStepper`, choose version 0.7.3 and install it.
7. Do the same for `TinyGPSPlus`, version 1.0.3.
8. On Linux only: install the file `00-teensy.rules`, as explained on the [PJRC page](https://www.pjrc.com/teensy/td_download.html). Without it, the upload fails.

## 2. Get the firmware

1. [Download the firmware](../hemy-v2.0/downloads/HEMY-v2.0_5-firmware.zip?raw=true) (zip, about 1 MB) and unpack it. You get two folders: `OnStepX` for the mount, `SmartWebServer` for the Wi-Fi module.
2. Do not rename these folders: the Arduino IDE needs a folder and a file with the same name.
3. In the folder `OnStepX`, open `OnStepX.ino` with the Arduino IDE. The HEMY settings are already in place, in the `Config.h` tab.
4. **Only if you counted 101 turns** at [step 5 of the assembly](../hemy-v2.0/assembly.md#step-5-check-the-dec-reducer): in `Config.h`, set `AXIS1_STEPS_PER_DEGREE` and `AXIS2_STEPS_PER_DEGREE` to `25137.778`. Do not change `PEC_STEPS_PER_WORM_ROTATION`.

## 3. Connect the board

1. Only with the sockets on the saddle (option): unplug their USB adapter (PCB09) from the main board. The USB socket of the main board does not work with it.
2. Connect the 12 V supply and switch the board on. USB alone does not power it. The white LED must light up.
3. Connect the USB-C socket of the main board to your computer. Never connect the saddle USB socket at the same time.

## 4. Compile and flash

1. Choose the board: **Tools > Board > Teensy > Teensy MicroMod**. The menu name can include "(for Arduino IDE 2.0.4 or later)".
2. Leave the other options at their default values: USB Type "Serial", CPU Speed "600 MHz", Optimize "Faster".
3. Click **Verify** (the tick mark). The first time takes several minutes. At the end you must see a memory summary close to this one:

   ```text
   Memory Usage on Teensy MicroMod:
     FLASH: code:155680, data:20744, headers:8916   free for files:16329732
   ```

   A warning about `strncpy` in `TinyGPS++.cpp` is normal.
4. Choose the port: **Tools > Port**, then the line that names the Teensy.
5. Click **Upload** (the arrow). A small Teensy window opens, and the board restarts at the end.

<details>
<summary>The same thing from a command line</summary>

With [arduino-cli](https://arduino.github.io/arduino-cli/) (1.4.1 checked), from the folder that contains `OnStepX`, once the board package and the two libraries are installed:

```bash
arduino-cli compile -b teensy:avr:teensyMM OnStepX
```

</details>

## 5. Check

1. Open **Tools > Serial Monitor**. Choose **No Line Ending** and 9600 baud.
2. Send these commands one by one. Each one starts with `:` and ends with `#`.

| Command | Expected answer | Meaning |
|---|---|---|
| `:GVP#` | `On-Step#` | The firmware is running |
| `:GVN#` | `10.25i#` | Firmware version |
| `:GXA0#` | `0` | The motor settings of `Config.h` are in use |
| `:GX97#` | `2.0#` | Slew speed, in degrees per second |
| `:GX89#` | `1`, then `0` | `1`: the date and time are not known yet. `0`: they are known |

Close the Serial Monitor before you open another program that uses the same USB port.

**The mount is flashed.** Go back to [step 15.3 of the assembly](../hemy-v2.0/assembly.md#step-15-fit-the-electronics-wire-them-and-test-them), point 6.

## 6. First settings

Control the mount with one of these:

| You have | Use |
|---|---|
| The Wi-Fi option | The web page of the mount: [how to connect](#wi-fi-module) |
| Linux or macOS | [KStars](../hemy-v2.0/kstars.md). Its driver for OnStep is included |
| Windows | A program that uses ASCOM, with the OnStep driver: see the [OnStep wiki](https://groups.io/g/onstep/wiki/home). Not tried for this guide |
| No program yet | The Serial Monitor of [section 5](#5-check), with the commands of this page |

In the Serial Monitor, these commands are the direction buttons. They work once tracking runs:

| West | East | North | South | Stop |
|---|---|---|---|---|
| `:Mw#` | `:Me#` | `:Mn#` | `:Ms#` | `:Q#` |

A move goes on until you send `:Q#`, or until it stops by itself after 120 s or 60°. It is slow at first, 5° per minute. `:RS#` chooses 1° per second, `:RM#` the slow speed again.

Goto, slew, home: see the [ten words](../hemy-v2.0/how-it-works.md#10-ten-words).

### Date, time and place

**Nothing moves until the date and time are known. This is a safety setting, not a fault.**

- **With the GPS:** go outside and wait. The mount takes the date, the time and the position from it. It stops searching 10 minutes after power-up. If it found nothing, switch off and on again, or enter the values by hand.
- **From your application:** most programs send the date and time when they connect.
- **By hand:** send the four settings below. Each command must answer `1`.

| Command | Example | Meaning |
|---|---|---|
| `:SG...#` | `:SG-01#` | Hours to **add to local time to get UTC**. France: `-01` in winter, `-02` in summer |
| `:SC...#` | `:SC12/31/26#` | Local date, month first: MM/DD/YY. Two or four digits for the year |
| `:SL...#` | `:SL22:30:00#` | Local time, 24 hours |
| `:St...#` and `:Sg...#` | `:St+48*51#` and `:Sg-002*21#` | Latitude and longitude. **East is negative.** The example is Paris |

Set the UTC offset first. The offset and the place stay in memory. The date and time do not: they must be known again after each power-up.

### Slew speed

The board remembers the last speed used. A board that was already in service can therefore keep an old value.

1. Send `:SX93,3#`. This selects the speed of `Config.h`. There is no answer.
2. Send `:GX97#`. The answer must be `2.0#`.

For a heavy telescope, `:SX93,4#` gives about 1.3 deg/s and `:SX93,5#` gives 1.0 deg/s. Do not use `:SX93,2#` or `:SX93,1#`, which go faster than the setting: the motors may stall under 12 V.

### Limits

The limits are active as soon as the date and time are known. Before that, nothing moves. These are the values of a new board:

| Limit | Value | Read | Change (example) |
|---|---|---|---|
| Horizon, lowest altitude | −10° | `:Gh#` | `:Sh+10#` for 10° |
| Overhead, highest altitude | 80° | `:Go#` | `:So85#` for 85°. `:So90#` switches it off |
| Past the meridian, east side | 60 minutes (15°) | `:GXE9#` | `:SXE9,30#` for 30 minutes |
| Past the meridian, west side | 60 minutes (15°) | `:GXEA#` | `:SXEA,30#` for 30 minutes |

A target that has passed the meridian is reached from the other side of the mount: this is the meridian flip. A goto goes around the overhead limit when its way would pass above it. Tracking also stops 12 hours after the meridian, for a target near the pole that passes under it (error 6): send the goto again and the mount changes side. When tracking has stopped at a limit, a goto or a park may leave it, but not go further. The direction buttons are different: a second press can still move the mount further into the zone above 80°, so look at the tube.

> [!WARNING]
> The limits only know the position that the firmware believes. They are wrong if the mount was not in its home position when you reset it. The RA limits (±180° in hour angle) leave 270° on one side of home, where only the meridian limit stops the axis earlier. Watch the cables during the first slews.

### Home position and direction of the axes

1. Put the mount in its home position: the telescope above the mount, pointing at the celestial pole. RA does not turn by hand: see point 6 of the [first power-up](../hemy-v2.0/first-night.md#first-power-up).
2. If a telescope is fitted, hold it. Send `:hF#`, or use **Home (Reset)** on the web page: tab **Move**, *Park and home positions*. There is no answer. This also switches the motors off.
3. Start tracking with `:Te#`. This switches the motors on. To stop tracking, send `:Td#`. Each command answers `1`. `:Te#` answers `0` while the date and time are unknown.
4. Move each axis slowly with the direction buttons ([which direction is right](../hemy-v2.0/first-night.md#first-power-up), point 8). If RA turns the wrong way, change `AXIS1_REVERSE` to `ON` in `Config.h`. For DEC, change `AXIS2_REVERSE`. Then flash again.

Tracking never starts by itself: it starts with this command, from your application, or with a goto.

After a power-up, the motors stay off. Until you start tracking or launch a goto, the direction buttons do nothing. **As soon as the date and time are known, a goto switches the motors on, also away from home,** for example after a power cut. The mount then trusts the position that it has in memory, **even if somebody has turned an axis by hand**, and it can go to a wrong place. So start tracking first, then do a plate solve and a sync before the first goto.

<!-- same: dec -->
**The DEC axis has no brake.** Balance the tube. Hold it from switch-on until the mount tracks, and when you switch off.

Next: [first power-up, brake test and first night](../hemy-v2.0/first-night.md).

## Wi-Fi module

The module is a **LilyGO T-01 C3**, built around an ESP32-C3. It has the same connector as an ESP-01S. A new module does not contain the Smart Web Server: flash it once, **before you fit it on the main board**.

> [!NOTE]
> The program compiles for this module (December 2026). The procedure below follows the documents of the module. It was not tested for this guide.

First do sections [1](#1-install-the-tools) and [2](#2-get-the-firmware) of this page: the Arduino IDE and the firmware.

You need a USB to serial adapter **with 3.3 V logic and supply**, for example an ESP-01 programmer. 5 V destroys the module.

1. In the Arduino IDE preferences, add this address after the Teensy one, separated by a comma:

   ```text
   https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
   ```

2. In the Boards Manager, search for `esp32` by Espressif and install version **3.3.0**, the one that was checked.
3. In the folder `SmartWebServer`, open `SmartWebServer.ino`. No extra library is needed.
4. **Change the passwords.** Open the `Extended.config.h` tab. Replace `password` in the `AP_PASSWORD` line by your own, with 8 characters or more: it is the key of the Wi-Fi network. Do the same in the `PASSWORD_DEFAULT` line: it protects the settings of the module. These values are read at the first flash only. Later, change them on the web page: **Settings > Wi-Fi**.
5. Choose **Tools > Board > esp32 > ESP32C3 Dev Module**. Leave the other options at their default values.
6. Put the module on the adapter. Hold the **BOOT** button of the adapter while you connect it to the computer, then release it. The module itself has no button. If the adapter has none either, connect pin IO9 of the module to GND while you plug the adapter in.
7. Choose the port of the adapter and click **Upload**. The program uses 92 % of the available space: this is normal.
8. Disconnect everything. Fit the module on the main board, as shown in the [wiring guide](../hemy-v2.0/wiring.md#fit-the-modules).

### Connect

1. Switch the mount on and wait about 30 seconds.
2. On your phone or computer, join the Wi-Fi network **HEMY-SWS** with your password. A phone may say that this network has no Internet: stay connected.
3. Open `http://192.168.0.1` in a web browser.
4. The first time, open **Settings > Place and time**: paste the coordinates of your place, then send the time of the device. With the GPS, the mount finds both by itself, outside.

For programs that connect by network, use the address `192.168.0.1` and a port from 9996 to 9999. The page and one program can work at the same time.

### The web page

It is made for HEMY, in English and in French, for a phone, a tablet or a computer. It needs no Internet: the stars and the objects are in the module.

| Tab | What you do there |
|---|---|
| **Move** | Direction buttons and their speed, tracking, park and home, goto to typed coordinates, meridian flip |
| **Sky** | A map of the sky, with the place where the telescope points. Touch an object to see its height during the night, then go there |
| **Objects** | Search among the planets, the bright stars and the Messier, Caldwell, NGC and IC objects of the module. Your own list stays in the mount |
| **Align** | Alignment on 1 to 9 stars, error of the polar axis, periodic error (PEC) |
| **Settings** | Place and time, speeds, limits, backlash, night colours, Wi-Fi, commands, update of the module |

- **STOP** is always on the screen. The key **Escape** does the same on a computer.
- The mount moves only while you hold a direction button. If the phone loses the Wi-Fi during this, the module stops the movement after about one second.
- For the polar axis, align on six stars. With three or four, the measured error can be wrong by several minutes of arc (simulated).
- The mount takes up to 4 seconds to read your own list of objects, and it does not hear STOP during this time. So the page reads this list only while the mount is still.

> [!NOTE]
> The page ran in a browser with a [simulated mount](tests/README.md) and an imitation of the module. It has **never run on a real module**. For the first test, take the telescope off, try **STOP** and the four direction buttons, and keep a hand on the switch of the supply.

### Update the module by Wi-Fi

Once this page is in the module, you no longer need the adapter.

1. In the Arduino IDE, do steps 1 to 5 above, then **Sketch > Export Compiled Binary**.
2. On the web page, open **Settings > Update of the module**. Choose the file `SmartWebServer.ino.bin`, in the folder `build` of the sketch, and click **Update**.
3. Keep the 12 V on until the page is back. If the new program does not start, the module goes back to the old one.

### Settings of the module

| Setting | Value | Meaning |
|---|---|---|
| `HOST_NAME` | `HEMY-SWS` | Name of the Wi-Fi network |
| `OPERATIONAL_MODE` | `WIFI` | Wi-Fi, not a cable. The page works only with Wi-Fi |
| `SERIAL_BAUD_DEFAULT` and `SERIAL_BAUD` | 9600 and 115200 | The link with the Teensy starts at 9600 baud, then goes to 115200 |

**Flashing through the main board:** OnStepX has a command for this (`:ESPFLASH#`), made for another module, the ESP8266. It is switched off in the HEMY settings. Whether it works with the T-01 C3 is to be confirmed.

## Troubleshooting

### Red LED of the main board

At start-up, the red LED shows the most serious problem. It flashes, pauses, then repeats. Once the motors have been on, it shows the movement of the mount instead.

| Red LED at start-up | Meaning |
|---|---|
| Steady | No error |
| 1 flash | The settings memory (FRAM) does not answer, or could not be read well at power-up. Gotos are blocked, and nothing is written, so your settings are kept. Switch off and on again. If the memory fails later, during use, the mount goes on working and shows error 15 (NV): your new settings and the position are no longer saved. See the [known issues of the boards](../hemy-v2.0/wiring.md#known-issues-of-the-boards) |
| 2 flashes | A stored value is out of range |
| 4 flashes | A motor axis did not start |
| 5 flashes | The GPS receiver does not answer, or it found nothing in 10 minutes. Enter the date and time by hand. This error does not show if a program has given them |

### Common problems

| Problem | What to check |
|---|---|
| The computer does not see the Teensy | Is the 12 V supply on? Does the cable carry data? Is the saddle adapter unplugged from the main board? Is only one USB socket connected? On Linux, is `00-teensy.rules` installed? |
| The upload asks you to press the button of the Teensy | The HEMY main board has no such button. Switch the board off and on while the Teensy window is open. If it still fails, flash the Teensy once on a MicroMod carrier board that has a BOOT button, then put it back |
| Error `TMCStepper.h` or `TinyGPSPlus.h: No such file` | Install the two libraries of [section 1](#1-install-the-tools) |
| Many errors about `Config.h` | You are using the official OnStepX. Use the firmware of [section 2](#2-get-the-firmware) |
| `:GVP#` gives no answer | Choose the right port and **No Line Ending**. Close any other program that uses the port |
| The mount answers but nothing moves | Send `:GX89#`. If the answer is `1`, the date and time are not known. If the answer is `0`, start tracking first: the direction buttons do nothing while the motors are off. Check also that the mount is not parked: `:hR#` releases it |
| The GPS never finds the time | Go outside, with the antenna towards the sky. Check that the antenna is on the main board and not on the Wi-Fi module |
| The slew speed is not 2 deg/s | See [Slew speed](#slew-speed) |
| A motor vibrates and does not turn | Switch off. Check the two pairs of wires: blue with red, black with green |
| A motor stalls during a slew | Reduce the speed with `:SX93,4#`. Check the belt tension, the balance and the load |
| The Wi-Fi network HEMY-SWS does not appear | Has the module been flashed? Is it fitted the right way round? |
| The web page opens but shows no mount | The module does not talk to the Teensy. Check that `:GVP#` works by USB, then refit the module |
| The page asks for a password that you have forgotten | Flash the module again with the adapter, and choose **Tools > Erase All Flash Before Sketch Upload > Enabled**. It then takes the passwords of `Extended.config.h` |

Still stuck? Ask in the [Discussions](https://github.com/polvinc/HEMY/discussions) or on the [Discord server](https://discord.gg/SYYkTSaXZt).

---

## Update a mount that already works

Flashing keeps the values stored in the memory of the board: place, limits, speed. So the new settings of `Config.h` do not all apply by themselves.

1. Remove the telescope.
2. Flash the firmware: sections 2 to 4 above.
3. Send `:SX93,3#`, then `:GX97#`. The answer must be `2.0#`.
4. Send `:GXA0#`. If the answer is `1`, the motor settings come from the memory instead of `Config.h`: send `:SXAC,1#` (answer `1`), then `:ERESET#` to restart.
5. Check the [limits](#limits).
6. If you use PEC or the object library of the mount, record the PEC again and upload the library again: their places in the memory have changed.
7. The speed of the guiding pulses can now be changed only while tracking is off. Choose 0.5x or 1x on the web page before you start tracking, then calibrate the guiding.

Before you switch the mount off, wait about 10 s after a park or a changed setting: the memory is written little by little.

What changes in use: the mount no longer tracks at power-up, it waits for the date and time, and it changes side with a goto past the meridian. The list is in the [changelog](../CHANGELOG.md).

## Settings made for HEMY

These are the lines of [`Config.h`](OnStepX/Config.h) that differ from a standard OnStepX, or that matter for safety. After any change, compile and flash again.

The `HEMY_...` lines at the top of the file are options. For a plain v2.0 mount, leave them as they are. `HEMY_USB_FULL_SPEED` is explained in the [wiring guide](../hemy-v2.0/wiring.md#usb). The three `HEMY_KIT_...` lines are for upgrades that nobody has built: see their [rules](../upgrades/rules.md). `HEMY_V21` is only for HEMY v2.1.

### HEMY v2.1: one setting

> [!IMPORTANT]
> **Never tried on a real mount.** It compiles, and it was tested on a simulated mount.

For a HEMY v2.1, change one line and one menu:

1. in `Config.h`, set `HEMY_V21` to `ON`;
2. in the Arduino IDE, choose **Tools > USB Type > Dual Serial**.

This one line sets all that belongs together. The lines `HEMY_KIT_POWER` and `HEMY_KIT_HOMING` then change nothing.

| `HEMY_V21` switches on | What it means |
|---|---|
| Power kit | RA turns by 180° at most on each side of the meridian, because of its cables |
| Homing kit, on the pins of the link board | RA sensor on pad 5 of `H1` (plug J8), DEC sensor on pad 6 (plug J9) |
| Polar Base Light | on a second USB port, through pads 3 and 4 of `H1` |

`HEMY_KIT_QUIET` stays your choice: it depends on your motors.

If you forget the line or the menu, the program does not compile, and the message says which one. A v2.0 mount keeps `OFF`: its program is then the same as before, instruction by instruction.

### Find Home with sensors: what protects the mount

A sensor only says "flag" or "no flag". When the plugs of the two sensors are swapped, or when one is unplugged or dead, the firmware cannot see it at once: it only sees it when an axis turns. So it does this:

| When | What the mount does |
|---|---|
| A sensor and the position in memory do not agree | **Nothing moves.** In the usual positions, swapped plugs are seen here |
| After **Home (Reset)** | **RA turns alone, then DEC alone, each one by 30° at most** |
| At the first homing after a power-up, near home or far below the pole | RA alone, then DEC alone. They stop about 20° after the place where home should be |
| All other homings | Both axes turn together. The same 20° |

A sensor only counts if its own axis, turning alone, makes it change. If it does not, the axis stops, the program shows **Limit sense** (error 3), and gotos, park and homing are refused until **Home (Reset)**.

**After such an error, look before you click again.** Did the axis turn towards home?

- **Yes:** the mount was perhaps too far away. Bring it nearer with the direction buttons. Then **Home (Reset)**, tracking, **Find Home**.
- **No, or it went past home:** a sensor is unplugged, dead or swapped. Send `:hD#`: it gives the two sensors, RA first, `1` = flag. Turn one axis across home with the buttons: only its own figure may change.

What it does not see: an axis that was turned by hand while the mount was off **and** a dead sensor at the same time. The homing can then be as long as a goto from a wrong position. So stay near **Stop!** when you use **Find Home**.

### Mechanics and motors

| Setting | Value | Meaning |
|---|---|---|
| `MOUNT_TYPE` | `GEM` | Equatorial mount with meridian flips |
| `AXIS1_...` and `AXIS2_DRIVER_MODEL` | `TMC5160` | Type of the two drivers. `AXIS1` is RA, `AXIS2` is DEC |
| `AXIS1_...` and `AXIS2_STEPS_PER_DEGREE` | 24888.889 | 400 steps × 64 microsteps × 350 reduction ÷ 360. One microstep is about 0.145″ |
| `..._DRIVER_MICROSTEPS` | 64 | Fine steps for tracking |
| `..._DRIVER_MICROSTEPS_GOTO` | 4 | Larger steps for slews |
| `..._DRIVER_IRUN` | 800 | Motor current for tracking, in mA |
| `..._DRIVER_IGOTO` | 1000 | Motor current for slews, in mA |
| `..._DRIVER_IHOLD` | `OFF` | At standstill, half of the tracking current |
| `..._DRIVER_STATUS` | `OFF` | Leave it off: with this firmware, a simple temperature warning would switch off both motors, and DEC has no brake |
| `AXIS1_REVERSE`, `AXIS2_REVERSE` | `OFF` | Set to `ON` if the axis turns the wrong way |
| `PEC_STEPS_PER_WORM_ROTATION` | 89600 | One turn of the input of the RA reducer, about 862 s |

The reduction of 350 assumes that the reducer is an exact 100:1. It could be 101:1 with the way it is mounted. The test is at [step 5 of the assembly guide](../hemy-v2.0/assembly.md#step-5-check-the-dec-reducer), the values for 101:1 in [section 2](#2-get-the-firmware).

### Safety

| Setting | Value | Meaning |
|---|---|---|
| `LIMIT_STRICT` | `ON` | Nothing moves until the date and time are known. The limits are active from that moment |
| `TRACK_AUTOSTART` | `OFF` | Tracking never starts by itself |
| `TIME_LOCATION_SOURCE_FALLBACK` | `OFF` | Without GPS, the firmware does not invent a date |
| `GUIDE_TIME_LIMIT` | 120 | A movement with the direction buttons stops after 120 s at most. The polar alignment of Ekos needs more than 30 s at some speeds |
| `GUIDE_ANGLE_LIMIT` | 60 | Our own setting. The same movement also stops after 60°, that is 30 s at full speed. It limits what a stuck button or a lost Wi-Fi link can do |
| `PARK_STRICT` | `ON` | **Un-Park** works only on a parked mount. Otherwise it could bring back an old park position |
| `MFLIP_GOTO_PAST_MERIDIAN` | `ON` | A goto to a target that has passed the meridian changes side, as Ekos expects |
| `PIER_SIDE_SYNC_CHANGE_SIDES` | `OFF` | A sync near the meridian does not change the side that the mount believes |
| `AXIS1_LIMIT_MIN`, `AXIS1_LIMIT_MAX` | −180, 180 | Range of RA, in degrees of hour angle. Never more: with the ±360 of before, RA could turn the wrong way round, past the meridian, for example with a goto after a sync near the meridian limit |
| `AXIS2_LIMIT_MIN`, `AXIS2_LIMIT_MAX` | −90, 90 | Range of DEC, in degrees |

Keep the first three together: they were chosen as a set.

### Speed

| Setting | Value | Meaning |
|---|---|---|
| `SLEW_RATE_BASE_DESIRED` | 2.0 | Slew speed in degrees per second. More speed means less torque under 12 V |
| `SLEW_RATE_MEMORY` | `ON` | The last speed used stays in memory. See [Slew speed](#slew-speed) |
| `SLEW_ACCELERATION_DIST` | 2.5 | Distance used to speed up and slow down, in degrees |
| `SLEW_RAPID_STOP_DIST` | 1.5 | Distance needed to stop when a slew is cancelled, in degrees |

### Electronics

| Setting | Value | Meaning |
|---|---|---|
| `PINMAP` | `OFF` | The pins of the HEMY board are listed at the top of `Config.h`. Do not change them |
| `NV_DRIVER` | `NV_MB85RC64` | Type of the memory chip that keeps the settings |
| `MOUNT_COORDS_MEMORY` | `ON` | The mount remembers its position when it is off. That position is wrong if you turn an axis by hand: use **Home (Reset)** |
| `TIME_LOCATION_SOURCE` | `GPS` | Date, time and position from the GPS |
| `SERIAL_GPS_BAUD` | 115200 | Speed of the ATGM336H-6N-74 receiver of the main board |
| `TIME_LOCATION_PPS_SENSE` | `HIGH` | Uses the precise pulse of the GPS |

## Hand controller

The main board has a 3.5 mm socket marked "SHC", for a Smart Hand Controller. **Never plug anything into it with the power on:** it carries [5 V](../hemy-v2.0/wiring.md#main-board-connectors). The firmware is ready for it: the socket is connected to serial port C (`Serial1`, 9600 baud), and `ST4_HAND_CONTROL` is `ON`.

This repository contains no hand controller for v2.0, neither a board nor a program. The board files of an [older one](../archive/v1/boards/v1.1/obsolete) (SHC Redux 1.5.2) are marked as obsolete. The use of a hand controller with HEMY v2 is therefore **not documented yet**. Use the web page or an application. If you made one work, tell us in the [Discussions](https://github.com/polvinc/HEMY/discussions).

## The two programs

| Program | Runs on | Role | Folder |
|---|---|---|---|
| [OnStepX](https://github.com/hjd1964/OnStepX) 10.25i | Teensy, on the main board | Controls the mount | [OnStepX](OnStepX) |
| Smart Web Server 2.08r, with the page of HEMY | LilyGO T-01 C3 Wi-Fi module | Web page and Wi-Fi link (optional) | [SmartWebServer](SmartWebServer) |

Both are free software written by Howard Dutton, under the GPL version 3. The web page and the program that serves it were rewritten for HEMY: see [what changed](SmartWebServer/README.md). The [OnStep wiki](https://groups.io/g/onstep/wiki/home) gives more detail.

**What was checked,** in December 2026: both programs compile from clean copies of this repository, with the versions given on this page. The firmware also ran in a [simulator](tests/README.md), with the real drivers of KStars 3.8.6.
