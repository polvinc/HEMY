# HEMY v2.0, the mount

New to the project? Read the [project page](../README.md) first, in particular its [limits and safety](../README.md#limits-and-safety) section.

## Build the mount

Follow these guides in order.

| Step | Guide | What you find in it |
|---|---|---|
| 1 | [Parts list](parts-list.md) | Machined, printed and purchased parts, boards, screws and tools |
| 2 | [Assembly guide](assembly.md) – [en français](assembly.fr.md) | Mechanical assembly, step by step, with photos |
| 3 | [Wiring guide](wiring.md) | Boards, connectors and cables |
| 4 | [Firmware guide](firmware/README.md) | Installing the tools and flashing OnStepX |
| 5 | [First power-up](#first-power-up) and [first night](#first-night) | Checks to do before and with the telescope |
| 6 | [KStars and Ekos](kstars.md) – [en français](../archive/french-guides-2026-12/kstars/README.fr.md) | Drivers, settings, meridian flip, polar alignment |

## Files of the mount

| Files | Contents |
|---|---|
| [`step/`](step) | One STEP file per part, the complete assembly, and the tapping drawings of the saddle and the base flange |
| [`drawings/`](../archive/v2.0-drawing-2025) | General drawing, as [PDF](../archive/v2.0-drawing-2025/HEMY2-MainDrawing.pdf) and pictures |
| [`boards/`](boards/README.md) | Production files, schematics and EasyEDA projects of the boards. Read this page before you order |
| [`firmware/`](firmware/README.md) | OnStepX with the HEMY settings, the web page of the Wi-Fi module, and [tests on a simulated mount](firmware/tests/README.md) |
| [Onshape](https://cad.onshape.com/documents/5bb7abe94ccc1dfccd880b05/w/c4dcfbc560d188dfaca97350/e/5198383ed1b9d7f502f35102?renderMode=0&uiState=6808b73883ed3655f234ab55) | 3D model to open in a web browser. The same model is in [FreeCAD](../freecad/README.md) |

## Go further

- [Upgrade kits](../upgrades/README.md): five sets of parts that improve this mount.
- [Polar Base](../upgrades/polar-base/README.md): a base for polar alignment, under the mount.
- [Improvement notes](../engineering/improvements.fr.md) (in French): safety fixes, cost savings and possible improvements.

## First power-up

Do this **without a telescope**, once the mount is assembled, wired and flashed.

1. Check the power supply: 12 V, correct polarity. Never use more than 19 V, or 15 V with a Power or Saddle kit.
2. Switch the mount on.
3. Connect to it by Wi-Fi or by USB. Use one USB socket at a time.
4. Wait for the date and time. They come from the GPS or from your app. Until then the mount refuses to move: this is normal.
5. Send `:GX97#` to read the slew speed. The answer must be `2.0#` (degrees per second). If it is not, an older value is still in memory: send `:SX93,3#`, then check again.
6. Put the mount in its home position: saddle above the mount, its groove pointing at the celestial pole. In the OnStep web page, click **Home (Reset)**, or send `:hF#`. With the [Homing kit](../upgrades/homing/README.md#6-check-the-flags), follow its guide instead.
7. Start tracking. This switches the motors on, and you should hear the RA brake release. Before that, the direction buttons do nothing.
8. Move RA slowly in both directions, then DEC. The right axis must move, in the right direction, and stop when you release the button.
9. Slew each axis at full speed and watch the cables. The RA software limits are ±180° in hour angle, so they still leave 270° on one side of home and do not protect the cables on that side. With the Power kit, set `HEMY_KIT_POWER` to `ON`. In all cases, keep the meridian limits at 15° or less, never more: they are what stops RA first, about 105° from home with the standard 15°.
10. Switch the mount off. The RA brake must hold the axis. DEC has no brake: only friction holds it.

The holding torque of the RA brake has not been measured yet. The test to do is described in the [improvement notes](../engineering/improvements.fr.md) (item S2, in French). Until it is done, keep to the [payload limit](../README.md#limits-and-safety).

## First night

1. Set up the base and polar-align it.
2. With the power off, fit the telescope and balance it in DEC, as explained at the end of the [assembly guide](assembly.md).
3. Put the mount in its home position: telescope above the mount, pointing at the celestial pole.
4. Hold the tube and switch the mount on. The RA brake may release for about 1.5 s at that moment (calculated), and DEC has no brake at all.
5. Wait for the date and time.
6. In the OnStep web page, click **Home (Reset)**. The mount restores its last known position, and that position is wrong if you turned an axis by hand. With the Homing kit, start tracking and click **Find Home** instead: see [Every night](../upgrades/homing/README.md#every-night).
7. Start tracking, or launch a first goto. Hold the tube until the motors are on: DEC has no brake.

If the stars drift steadily in RA, by about 9 arcmin per hour without guiding, your reducers may have a true ratio of 101:1 instead of 100:1. The [engineering notes](../engineering/notes.fr.md) explain how to check it and which settings to change (item 2, in French).

## Help improve these guides

Something is missing or unclear? Open an [issue](https://github.com/polvinc/HEMY/issues), send a pull request, or ask on the [Discord server](https://discord.gg/SYYkTSaXZt). The English and French assembly guides are both maintained by hand: when you change one, please change the other.
