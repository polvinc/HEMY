[Home](../README.md) · **Firmware** · [Settings](settings.md) · [Guiding](guiding.md) · *[En français](README.fr.md)*

# Firmware of HEMY

The firmware is the program of the mount. HEMY runs **[OnStepX](https://github.com/hjd1964/OnStepX)**, the free telescope controller by **Howard Dutton**. Many thanks to him and to the [OnStep group](https://groups.io/g/onstep)!

## What runs where

| Board | Program | Role |
|---|---|---|
| Teensy MicroMod, the processor of the mount | **OnStepX** 10.25i, set for HEMY | moves both axes, follows the sky, reads the GPS, keeps the limits |
| LilyGO T-01 C3, the Wi-Fi module (ESP32-C3) | **Smart Web Server** 2.08r, also by Howard Dutton, with a page made for HEMY | Wi-Fi and web page |
| Board of the [Polar Base](../polar-base/README.md) | its own firmware, from [OAPA](https://github.com/michelebergo/oapa-firmware) by Michele Bergo. The version for the ERB board is in progress | aims the mount at the celestial pole |

HEMY sets or adds in OnStepX:

- motors, gears and pins: nothing to calculate;
- nothing moves without the date and time;
- a goto (automatic pointing) changes the side of the telescope once the target has passed the north-south line, as Ekos expects;
- on v2.1: two sensors find the start position (home), and the USB cable of the mount also drives the Polar Base.

Tried with a [simulated mount](tests/README.md), not yet with a real one: make the first test without a telescope.

## The web page

Your phone becomes the hand controller, without application or Internet: 2049 stars and 1743 objects are in the module.

| <img src="../media/web-page-2026-12/en/3-sky-object.png" width="185" alt="Map of the sky around Orion, card of M 42 with its height during the night and a yellow goto button"> | <img src="../media/web-page-2026-12/en/2-objects.png" width="185" alt="List of the objects that are well placed now, with a search field"> | <img src="../media/web-page-2026-12/en/1-move.png" width="185" alt="Four direction buttons in a circle, speed, tracking switch, park and home"> | <img src="../media/web-page-2026-12/en/8-sky-red.png" width="185" alt="The map of the sky, all in red on black"> |
|---|---|---|---|
| **Sky.** Touch an object, see its height tonight, go there | **Objects.** Search, or see what is well placed now | **Move.** Directions, speed, tracking, park, home | **Red colours** for the dark |

In English and in French. Two more tabs: **Settings**, and **Align** on 1 to 9 stars, which also measures the error of the polar axis.

**STOP is always on the screen.** A direction button works only while you hold it. If the phone loses the Wi-Fi, this movement stops after about one second.

1. Switch the mount on and wait 30 seconds.
2. Join the Wi-Fi network `HEMY-SWS` with your password. "No Internet" is normal: stay connected.
3. Open `http://192.168.0.1`.
4. The first time, send your time and place in **Settings > Place and time**. Outside, the GPS does it for you.

## Works with

| Program | How | State |
|---|---|---|
| KStars and Ekos | INDI driver LX200 OnStep: [guide](../hemy-v2.0/kstars.md) | tried with the simulated mount |
| N.I.N.A. and others on Windows | ASCOM driver of OnStep: [wiki](https://groups.io/g/onstep/wiki/home) | to be tried |
| Stellarium, SkySafari | LX200 protocol | to be tried |

- **USB:** 9600 baud. v2.1 shows two ports: first the mount, then the Polar Base.
- **Wi-Fi:** `192.168.0.1`, port 9998, or 9999 if it does not connect. The web page can stay open.

## Put the firmware in the mount

To **flash** is to copy a program into a board. You need a computer, a USB-C **data** cable and your 12 V supply.

> [!WARNING]
> **Take the telescope off. 12 V only, never 24 V, right polarity, fuse on the cable.** XT60 plug (v2.1, Power kit): 11 to 15 V, 15 A fuse. Round plug (v2.0): plus in the centre, 5 A fuse. A reversed supply can destroy the electronics.

1. Install the [Arduino IDE](https://www.arduino.cc/en/software) (2.3.8 checked).
2. Open **File > Preferences** (macOS: **Arduino IDE > Settings**). Paste this into **Additional boards manager URLs**:

   ```text
   https://www.pjrc.com/teensy/package_teensy_index.json,https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
   ```

3. In **Tools > Board > Boards Manager**, install `Teensy` 1.59.0 and `esp32` by Espressif 3.3.0.
4. In **Tools > Manage Libraries**, install `TMCStepper` 0.7.3 and `TinyGPSPlus` 1.0.3. On Linux, add the [Teensy rules](https://www.pjrc.com/teensy/td_download.html).
5. [Download the firmware](../hemy-v2.0/downloads/HEMY-v2.0_5-firmware.zip?raw=true), the same for all mounts, and unpack it. Do not rename the folders. Open `OnStepX/OnStepX.ino`.
6. Choose **Tools > Board > Teensy (…) > Teensy MicroMod**, then set your mount:

   | Your mount | Tab `Config.h` | Tools > USB Type |
   |---|---|---|
   | v2.1 | `HEMY_V21` on `ON` | Dual Serial |
   | v2.0 | no change | Serial |
   | v2.0 with upgrades | [lines of your kits](settings.md#options-of-your-mount) | Serial |

   If you counted 101 turns on a reducer, not 100, change [two more values](settings.md#options-of-your-mount).

7. Switch the 12 V on: USB alone does not power the board. Plug in one USB cable only: at the saddle if it has a USB socket, else at the main board.
8. In **Tools > Port**, choose the Teensy. Click **Upload**, the arrow: several minutes the first time.
9. Open **Tools > Serial Monitor**, choose **No Line Ending** and 9600 baud, send `:GVP#`. The mount answers `On-Step#`: it works. Back to your guide: [v2.1](../hemy-v2.1/build.md), [v2.0](../hemy-v2.0/assembly.md#step-15-fit-the-electronics-wire-them-and-test-them).

### Wi-Fi module

Flash it once, **before you fit it**, with a USB adapter for ESP-01 modules **in 3.3 V: 5 V destroys the module**.

1. Open `SmartWebServer/SmartWebServer.ino`. In the tab `Extended.config.h`, replace `password` in the lines `AP_PASSWORD` (Wi-Fi) and `PASSWORD_DEFAULT` (settings), with 8 characters or more.
2. Put the module on the adapter. Hold the **BOOT** button of the adapter while you plug it in. No button? Join pin IO9 of the module to GND.
3. Choose **Tools > Board > esp32 > ESP32C3 Dev Module**, the port, then **Upload**.
4. Unplug, then fit the module: [v2.1](../hemy-v2.1/wiring.md), [v2.0](../hemy-v2.0/wiring.md#fit-the-modules).

A problem? [Troubleshooting](settings.md#troubleshooting).

## Update a mount that already works

- **Mount:** steps 5 to 9 again, with your own changes of `Config.h`, then [four checks](settings.md#after-an-update). Older than December 2026? Tracking no longer starts by itself. Older than November 2025? RA and DEC may be exchanged: [RA motor on MOT1](../hemy-v2.0/older-mounts.md#4-firmware).
- **Wi-Fi module, older web page:** once more with the adapter, as above. The module is under the top plate: supply unplugged, [open the mount](../hemy-v2.0/older-mounts.md#3-the-next-time-the-housing-is-open).
- **Wi-Fi module, this web page:** no adapter. Choose the board as in step 3, then **Sketch > Export Compiled Binary**. In **Settings > Update of the module**, choose `SmartWebServer.ino.bin` from the folder `build`. Keep the 12 V on. If the new program does not start, the old one comes back.

## To change something

[Settings](settings.md): commands, limits, currents, pins. Both programs are free software (GPL version 3).
