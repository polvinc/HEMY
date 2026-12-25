# HEMY with KStars and Ekos

*[En français](../archive/french-guides-2026-12/kstars/README.fr.md) · [Firmware of the mount](firmware/README.md) · [Firmware of the polar base](../upgrades/polar-base/firmware/README.md)*

KStars needs no extra program for HEMY. Its own drivers do the work: **LX200 OnStep** for the mount, **OAPA** for the [motorized Polar Base](../upgrades/polar-base/controller.md).

> [!IMPORTANT]
> **Tried in a simulator only.** The two firmwares ran on a computer, with the real drivers of KStars 3.8.6. No mount and no base was used. Do the first tests by day, without a telescope.

## Versions

| What | Version | Why |
|---|---|---|
| KStars | **3.8.6 or later** | 3.8.2 to 3.8.5 send the corrections of the base **the wrong way round**. Older ones do not know motorized bases |
| INDI, on Linux | **2.2.6 or later** | on macOS and Windows, KStars brings it along |
| Firmware of the mount | the one of this repository | earlier ones never made the meridian flip that Ekos asks for |

## Prepare the two drivers, once

1. In KStars, open **Tools > Devices > Custom Drivers…**
2. Choose the driver `LX200 OnStep`. Change **only the label**, to `HEMY`. Press **Add New**.
3. Do the same with the driver `OAPA`, and the label `HEMY Polar Base`. Leave this out if you have no motorized base.
4. **Close KStars and start it again.** The names now appear in the lists of drivers.

You can skip this and use `LX200 OnStep` and `OAPA` directly: only the names change.

5. Set your place in KStars: **Settings > Geographic…** It is sent to the mount.
6. In Ekos, make a profile: mount `HEMY`, auxiliary device `HEMY Polar Base`, and your cameras.

## Connect

In the INDI control panel, tab **Connection** of each device:

| | USB | Wi-Fi |
|---|---|---|
| **Mount** | the port that names the Teensy, 9600 baud | `192.168.0.1`, port 9998, on the network `HEMY-SWS` |
| **Base** | the other port, 115200 baud | port 2323, address of the base: see [its page](../upgrades/polar-base/firmware/README.md#the-page-of-the-base) |

- **Choose each port by hand and switch `Auto Search` off.** Otherwise a driver tries all the ports, also the one of the other device.
- A computer joins one Wi-Fi network at a time. With both devices in the field, use USB for at least one of them, or let the base join the network of the mount.
- Save with **Options > Save** of each device.

## Settings of the mount in Ekos

| Where | Setting | Value |
|---|---|---|
| Mount, Sources | Time, Location | **KStars** for both. The mount then moves without waiting for the GPS |
| Mount, Meridian Flip | Flip if HA > | on, **2 deg**. At 15 deg the mount stops by itself |
| Mount, Limits | Max. Alt | **79**. The mount stops at 80. See below |
| Align | Settling time | 3000 ms |
| Align, polar alignment | Speed | `Max`, rotation 30 deg |
| Guide | Pulses, calibration | the values of KStars are right for HEMY |
| Mount control | Speed to centre a star | 2x or more |
| Guiding with AI, if you use it | Type of the mount | **Harmonic Drive**, when it asks |
| Scheduler or shutdown list | Time allowed to park | **240 s** |

**The 80° limit.** From 48° of latitude, targets with a declination of about 39 to 59° pass above 80° near the meridian: M31 and M51, for example. The mount then stops tracking. If your tube and camera pass freely above the tripod, **on both sides, checked by hand**, send `:So90#` to switch this limit off. Then switch off **Max. Alt** in Ekos too.

### At the start of a night

| The mount is | Do this |
|---|---|
| parked | **UnPark** |
| in its home position, not parked | nothing: a goto starts the motors |
| anywhere else, for example after a power cut | **Tracking ON**, slew, then **Capture & Solve** with **Sync** |

With the [Homing kit](../upgrades/homing/README.md): Ekos has no button for the home sensors. Use the INDI control panel, tab **Main Control**, **Home > Go**. Wait until the status says `At Home`.

### The meridian flip

Ekos sends the same target again once it has passed the meridian, and expects the mount to change side. The firmware does this now: **a goto to a target that has passed the meridian goes to the other side of the mount.** Before, it stayed on its side, and stopped one hour later. Watch the first flip with the hand on the power switch.

## Polar alignment with the motorized base

### Once

In the INDI control panel, device `HEMY Polar Base`:

| Setting | Value |
|---|---|
| Calibration, azimuth and altitude | **300** and **300** |
| Speed, both | **2000** |
| Run and hold current | leave them: the base ignores them |

Then **Options > Save**. Keep the polling period at 2000 ms or less.

In the options of the Align module, for the automatic polar correction:

| Setting | Value | Why |
|---|---|---|
| Automatic PAC Correction | on | |
| **Auto Change Direction** | **off** | it can take a small error for a wrong direction, and then turn an axis the wrong way until the end |
| **Success Threshold** | **2 arcmin** | the value of KStars is 30: it then says "successful" and moves nothing |
| Correction Timeout | 300 s | |

### Each evening

1. Base in the middle of its azimuth and at your latitude, by hand, main switch OFF. Do the [evening test](../upgrades/polar-base/controller.md#every-night). Main switch ON, START.
2. [Tell the base where it stands](../upgrades/polar-base/controller.md#tell-the-base-where-it-stands), on its page.
3. Turn the tripod by hand until the mount points to the pole within about 1°.
4. Start Ekos. Point near the pole. **Align > Polar Alignment**, method **Plate Solve**. Press **Start** and wait for the three images.
5. Read the error. **More than about 3°: turn the tripod and start again.** The base has only ± 7° in azimuth.
6. Press **Refresh**. KStars takes an image, sends a correction, and starts again until the error is below 2 arcmin. One to three corrections are normal. Each one turns the azimuth first, then the altitude, often to and fro.
7. After a first correction of more than 1°, **do the three images again**: far from the pole, the measure of the refresh is less exact.
8. Main switch of the base OFF, then finish as in the [guide of the base](../upgrades/polar-base/controller.md#every-night).

**Stop** in Ekos stops the motors. **The main switch of the box stays the emergency stop.**

### When KStars says "Correction failed"

The reason is in the log of the INDI control panel, after `not acknowledged:`.

| Message | Do this |
|---|---|
| `position unknown` or `position to confirm` | [tell the base where it stands](../upgrades/polar-base/controller.md#tell-the-base-where-it-stands) |
| `beyond the soft limits` | the error is too large for the base: turn the tripod |
| `the drivers do not answer` | no 12 V: main switch, START, or an [end switch has opened](../upgrades/polar-base/controller.md#after-a-trip) |
| `too hot` | wait 30 s. Look at the fan and at the heat sinks |
| `service mode is on` | switch the bench mode off |

If nothing moves and KStars waits for ever, press **Stop**, then connect the base again.

## Traps in the drivers of today

These faults are in the drivers of INDI 2.2.6, for every mount with OnStep and every OAPA base. We saw them in the simulator.

| You see | What is true | Do this |
|---|---|---|
| "Parking" for minutes, nothing moves | the mount has refused to park | look at `OnStep Status`. **Switch off only when it says `Parked`** |
| A goto during another goto ends at the wrong place | the second one was refused | wait for the end, or press **Abort** and wait 2 s |
| **Home > Go** stays yellow | the driver does not see the end | `OnStep Status` says `At Home` when it is there |
| **Home > Set** | it also switches the motors off. An axis out of balance can turn | hold the telescope |
| **Tracking ON** goes back to off, `Goto Below Horizon` | the date and time are missing | set the sources to KStars, connect again |
| Base, panel **Main Control**: a step above 10 degrees, or only one axis filled in | **the driver repeats the move before it** | stay below 10 degrees and always fill in both axes, with 0 for the one that must not move |

The folder [indi](../engineering/kstars-patches/README.md) has corrections for these faults, and the name HEMY for the lists. **They were not sent to the two projects, and you do not need them** if you know the traps.
