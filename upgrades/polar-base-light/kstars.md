# Polar Base Light with KStars and Ekos

[Polar Base Light](README.md) · [Motors: every night](motors/use.md) · [Firmware](firmware/README.md) · **KStars** · [KStars for the mount](../../mount/kstars.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

This page is for the base **with its two motors**. KStars moves it with its own driver **OAPA**. This was tried in a simulator only, with the real drivers of KStars 3.8.6. Do the first tests by day, without a telescope.

**You need KStars 3.8.6 or later.** Versions 3.8.2 to 3.8.5 send the corrections **the wrong way round**. Older ones do not know motorized bases. On Linux, INDI must be 2.2.6 or later.

## Prepare the driver, once

1. Prepare [the driver of the mount](../../mount/kstars.md#prepare-the-driver-once).
2. In the same way, add the driver `OAPA` with the label `HEMY Polar Base`. Start KStars again.
3. In your Ekos profile, add the auxiliary device `HEMY Polar Base`.
4. In the INDI control panel, tab **Connection** of the base, choose **one** link:
   - **USB:** the port that does not name the Teensy, 115200 baud;
   - **Wi-Fi:** port 2323, address of the base: see [its page](firmware/README.md#the-page-of-the-base).
5. **Switch `Auto Search` off,** for the mount and for the base. Otherwise a driver tries all the ports, also the one of the other device.
6. Save with **Options > Save** of each device.

A computer joins one Wi-Fi network at a time. With both devices in the field, use USB for at least one of them, or let the base join the network of the mount.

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

1. Base in the middle of its azimuth and at your latitude, by hand, main switch OFF. Do the [checks of the evening](motors/use.md#every-night). Main switch ON.
2. [Tell the base where it stands](motors/use.md#tell-the-base-where-it-stands), on its page. Then make one move of the azimuth.
3. Turn the tripod by hand until the mount points to the pole within about 1°.
4. Start Ekos. Point near the pole. **Align > Polar Alignment**, method **Plate Solve**. Press **Start** and wait for the three images.
5. Read the error. **More than about 3°: turn the tripod and start again.** The base has only ± 6° in azimuth, and a move can only end between 5.5° west and 6° east.
6. Press **Refresh**. KStars takes an image, sends a correction, and starts again until the error is below 2 arcmin. One to three corrections are normal. Each one turns the azimuth first, then the altitude, often to and fro.
7. After a first correction of more than 1°, **do the three images again**: far from the pole, the measure of the refresh is less exact.
8. Main switch of the base OFF, then finish as in the [guide of the base](motors/use.md#every-night).

**Stop** in Ekos stops the motors. **The main switch of the box stays the emergency stop.**

### When KStars says "Correction failed"

The reason is in the log of the INDI control panel, after `not acknowledged:`.

| Message | Do this |
|---|---|
| `rod not known` | send the name of the [threaded rod](motors/use.md#tell-the-base-where-it-stands) |
| `position unknown` or `position to confirm` | [tell the base where it stands](motors/use.md#tell-the-base-where-it-stands) |
| `beyond the soft limits` | the error is too large for the base: turn the tripod |
| `by hand only` | this axis has no motor at [this latitude or with this rod](motors/README.md#which-motor-at-which-latitude). KStars asks for both axes at once, so it cannot correct alone |
| `the drivers do not answer` | no 12 V: main switch or fuse |
| `too hot` | wait 30 s. Look at the fan and at the heat sinks |
| `service mode is on` | switch the bench mode off |

If nothing moves and KStars waits for ever, press **Stop**, then connect the base again.

## A trap in the driver of today

Seen in the simulator, with INDI 2.2.6. In the panel **Main Control** of the base, with a step above 10 degrees, or with only one axis filled in, **the driver repeats the move before it**. Stay below 10 degrees and always fill in both axes, with 0 for the one that must not move.

The [patches](../../engineering/kstars-patches/README.md) correct this fault. You do not need them if you know the trap.
