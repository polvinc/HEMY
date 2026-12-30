# HEMY with KStars and Ekos

*[Home](../README.md) · [First night](first-night.md) · [Firmware](../firmware/README.md)*

KStars is a free sky map for the computer. **Ekos**, inside it, runs the mount and the cameras. **INDI** is the set of drivers that they use. Nothing extra to install for HEMY: the driver **LX200 OnStep** comes with them. This page gives the settings of the mount.

> [!IMPORTANT]
> **Tried in a simulator only.** The firmware ran on a computer, with the real drivers of KStars 3.8.6. No mount was used. Do the first tests by day, without a telescope.

## Versions

| What | Version | Why |
|---|---|---|
| KStars | **3.8.6 or later** | this is the version that we tried |
| INDI, on Linux | **2.2.6 or later** | on macOS and Windows, KStars brings it along |
| Firmware of the mount | the one of this repository: [firmware guide](../firmware/README.md) | earlier ones never made the meridian flip that Ekos asks for |

## Prepare the driver, once

1. In KStars, open **Tools > Devices > Custom Drivers…**
2. Choose the driver `LX200 OnStep`. Change **only the label**, to `HEMY`. Press **Add New**.
3. **Close KStars and start it again.** The name now appears in the lists of drivers.

   You can skip steps 1 to 3 and use `LX200 OnStep` directly: only the name changes.
4. Set your place in KStars: **Settings > Geographic…** It is sent to the mount.
5. In Ekos, make a profile: mount `HEMY`, and your cameras.

## Connect

In the INDI control panel, open the tab **Connection** of the mount:

| Link | Choose |
|---|---|
| **USB** | the port that names the Teensy, 9600 baud. HEMY v2.1 shows two: the first is the mount, the second the [Polar Base](../polar-base/README.md) (115200 baud) |
| **Wi-Fi** | `192.168.0.1`, port 9998, on the network `HEMY-SWS` |

- **Choose the port by hand and switch `Auto Search` off.** Otherwise the driver tries all the ports, also those of your other devices.
- Save with **Options > Save**.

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
| Guide, with PHD2 in place of the guider of Ekos | Settings | the [page for HEMY](../firmware/guiding.md) |
| Guiding with AI, if you use it | Type of the mount | **Harmonic Drive**, when it asks |
| Scheduler or shutdown list | Time allowed to park | **240 s** |

**The 80° limit.** From 48° of latitude, targets with a declination of about 39 to 59° pass above 80° near the meridian: M31 and M51, for example. The mount then stops tracking. If your tube and camera pass freely above the tripod, **on both sides, checked by hand**, send `:So90#` to switch this limit off. Then switch off **Max. Alt** in Ekos too.

### At the start of a night

<!-- same: dec -->
**The DEC axis has no brake.** Balance the tube. Hold it from switch-on until the mount tracks, and when you switch off.

| The mount is | Do this |
|---|---|
| parked | **UnPark** |
| in its home position, not parked | nothing: a goto starts the motors |
| anywhere else, for example after a power cut | **Tracking ON**, then **Capture & Solve** with **Sync**, before any goto. The mount does not refuse a goto, but it can go to a wrong place |

### The meridian flip

Ekos sends the same target again once it has passed the meridian, and expects the mount to change side. The firmware does this now: **a goto to a target that has passed the meridian goes to the other side of the mount.** Before, it stayed on its side, and stopped one hour later. Watch the first flip with the hand on the power switch.

## Traps in the drivers of today

These faults are in the drivers of INDI 2.2.6, for every mount with OnStep. We saw them in the simulator.

| You see | What is true | Do this |
|---|---|---|
| "Parking" for minutes, nothing moves | the mount has refused to park | look at `OnStep Status`. **Switch off only when it says `Parked`** |
| A goto during another goto ends at the wrong place | the second one was refused | wait for the end, or press **Abort** and wait 2 s |
| **Home > Go** stays yellow | the driver does not see the end | `OnStep Status` says `At Home` when it is there |
| **Home > Set** | it also switches the motors off. An axis out of balance can turn | hold the telescope |
| **Tracking ON** goes back to off, `Goto Below Horizon` | the date and time are missing | set the sources to KStars, connect again |

For developers: the [KStars patches](../engineering/kstars-patches/README.md) correct these faults and put the name HEMY in the lists. **They were not sent to the two projects, and you do not need them** if you know the traps.

---

[Upgrades](../upgrades/README.md) are in another folder and nobody has built them. The motors of the Polar Base with KStars: [use the Polar Base](../polar-base/use.md#with-the-motors).
