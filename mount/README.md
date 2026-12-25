# HEMY documentation

New to the project? Read the [project page](../README.md) first, in particular its [limits and safety](../README.md#limits-and-safety) section.

## Build a v2.0 mount

Follow these guides in order.

| Step | Guide | What you find in it |
|---|---|---|
| 1 | [Parts list](parts-list.md) | Machined, printed and purchased parts, boards, screws and tools |
| 2 | [Assembly guide](assembly.md) – [en français](assembly.fr.md) | Mechanical assembly, step by step, with photos |
| 3 | [Wiring guide](wiring.md) | Boards, connectors and cables |
| 4 | [Firmware guide](firmware/README.md) | Installing the tools and flashing OnStepX |
| 5 | [First power-up](#first-power-up) and [first night](#first-night) | Checks to do before and with the telescope |
| 6 | [KStars and Ekos](../kstars/README.md) – [en français](../kstars/README.fr.md) | Drivers, settings, meridian flip, polar alignment |

## Upgrade a v2.0 mount

The kits bolt onto an existing v2.0 mount. You can fit one without the others, except the Homing kit. They are designed and calculated, but not built or tested yet. Start with the [overview of the kits](../kits/README.md).

| Kit | What it changes | Guide |
|---|---|---|
| Power kit | New RA base flange with a high-current power inlet, and fuses | [English](../kits/power/README.md) – [français](../kits/power/README.fr.md) |
| Saddle kit | New dovetail saddle with better connectors | [English](../kits/saddle/README.md) – [français](../kits/saddle/README.fr.md) |
| Quiet kit | Quieter slews: settings, optional motor and damping | [English](../kits/quiet/README.md) – [français](../kits/quiet/README.fr.md) |
| Polar Base | New alt/az base for polar alignment, by hand or with two motors | [English](../polar-base/README.md) – [français](../polar-base/README.fr.md)<br>Motor controller: [English](../polar-base/controller.md) – [français](../polar-base/controller.fr.md)<br>Its firmware: [English](../polar-base/firmware/README.md) – [français](../polar-base/firmware/README.fr.md)<br>Tripod adapter, Vixen option, home-made nut and pin: [English](../polar-base/options.md) – [français](../polar-base/options.fr.md) |
| Homing kit | Home sensors on both axes. Needs the Power and Saddle kits | [English](../kits/homing/README.md) – [français](../kits/homing/README.fr.md) |
| Counterweight kit | Counterweight of 5 kg at most: about half the torque on RA. Does not raise the payload | [English](../kits/counterweight/README.md) – [français](../kits/counterweight/README.fr.md) |

Every wire of the Power and Saddle kits, with its length and its pins, is on the wiring diagram: [English](../kits/wiring/README.md) – [français](../kits/wiring/README.fr.md). To print it: [PDF in English](../kits/wiring/wiring-diagram.pdf) – [PDF en français](../kits/wiring/wiring-diagram.fr.pdf).

## Hardware files, v2.0

| Files | Contents |
|---|---|
| [mount/step](step) | One STEP file per part, the complete assembly, and the tapping drawings of the saddle and the base flange |
| [mount/drawings](drawings) | General drawing, as [PDF](drawings/HEMY2-MainDrawing.pdf) and pictures |
| [mount/boards/gerbers](boards/gerbers) | Production files and schematics of the boards. The `old` folder holds earlier versions: do not order them |
| [mount/boards/easyEDA](boards/easyEDA) | EasyEDA project files |
| [Onshape](https://cad.onshape.com/documents/5bb7abe94ccc1dfccd880b05/w/c4dcfbc560d188dfaca97350/e/5198383ed1b9d7f502f35102?renderMode=0&uiState=6808b73883ed3655f234ab55) | 3D model to open in a web browser |

## Hardware files, upgrade kits

Prototypes: never made, never tested.

| Files | Contents |
|---|---|
| [kits/power/step](../kits/power/step) | Power kit: base flange, cable tube, connector cover, inlet fuse box with its roof and its cap, two sizes of the cradle of the fuse board, wire guard, two spacers for the assembly, insulating sheet, complete kit |
| [kits/power/drawings](../kits/power/drawings) | Power kit: two-page plan of the base flange for the workshop, in English and in French |
| [kits/power/boards](../kits/power/boards/README.md) | Power kit: fuse board, small board of the inlet fuse, and IN1 plug board |
| [kits/saddle/step](../kits/saddle/step) | Saddle kit: saddle, stop plate, cable tube, trial tube, connector drawer, complete kit |
| [kits/saddle/drawings](../kits/saddle/drawings) | Saddle kit: two-page plan of the saddle for the workshop, in English and in French |
| [kits/saddle/boards](../kits/saddle/boards/README.md) | Saddle kit: 12 V board and USB board of the saddle, and link board (also for the Homing kit) |
| [polar-base/step](../polar-base/step) | Polar Base: all parts of the base, of the motor kit and of the options, and two assemblies |
| [polar-base/drawings](../polar-base/drawings) | Polar Base: one PDF drawing for each machined part. Always send it with the STEP file |
| [polar-base/stl](../polar-base/stl) | Polar Base: printed parts |
| [polar-base/cad](../polar-base/cad/README.md) | Polar Base: source of the 3D model, with every dimension and calculation |
| [kits/homing/step](../kits/homing/step) | Homing kit: flags, sensor brackets, clamp bar, gauge, complete kit |
| [kits/homing/boards](../kits/homing/boards/README.md) | Homing kit: home sensor boards |
| [kits/counterweight/step](../kits/counterweight/step) | Counterweight kit: counterweight plate, with and without its text, complete kit, and the volume to keep free around the mount |
| [kits/counterweight/drawings](../kits/counterweight/drawings) | Counterweight kit: drawing of the plate for the workshop, in English and in French |
| [kits/wiring/source](../kits/wiring/source/README.md) | Power and Saddle kits: source of the wiring diagram |

## Background

| Document | Contents |
|---|---|
| [Changelog](../CHANGELOG.md) | What changed, and when |
| [Engineering notes](../engineering/README.md) (in French) | Model of the mount: torque, stiffness, tracking error, points to check. Calculated, not measured |
| [Improvement notes](../engineering/PROPOSITIONS.md) (in French) | Safety fixes, cost savings and possible improvements, with their price |
| [v1 archive](../archive/v1/README.md) | Drawings, parts list and settings of v1.0 and v1.1 |

## First power-up

Do this **without a telescope**, once the mount is assembled, wired and flashed.

1. Check the power supply: 12 V, correct polarity. Never use more than 19 V, or 15 V with a Power or Saddle kit.
2. Switch the mount on.
3. Connect to it by Wi-Fi or by USB. Use one USB socket at a time.
4. Wait for the date and time. They come from the GPS or from your app. Until then the mount refuses to move: this is normal.
5. Send `:GX97#` to read the slew speed. The answer must be `2.0#` (degrees per second). If it is not, an older value is still in memory: send `:SX93,3#`, then check again.
6. Put the mount in its home position: saddle above the mount, its groove pointing at the celestial pole. In the OnStep web page, click **Home (Reset)**, or send `:hF#`. With the [Homing kit](../kits/homing/README.md#6-check-the-flags), follow its guide instead.
7. Start tracking. This switches the motors on, and you should hear the RA brake release. Before that, the direction buttons do nothing.
8. Move RA slowly in both directions, then DEC. The right axis must move, in the right direction, and stop when you release the button.
9. Slew each axis at full speed and watch the cables. The RA software limits are ±180° in hour angle, so they still leave 270° on one side of home and do not protect the cables on that side. With the Power kit, set `HEMY_KIT_POWER` to `ON`. In all cases, keep the meridian limits at 15° or less, never more: they are what stops RA first, about 105° from home with the standard 15°.
10. Switch the mount off. The RA brake must hold the axis. DEC has no brake: only friction holds it.

The holding torque of the RA brake has not been measured yet. The test to do is described in the [improvement notes](../engineering/PROPOSITIONS.md) (item S2, in French). Until it is done, keep to the [payload limit](../README.md#limits-and-safety).

## First night

1. Set up the base and polar-align it.
2. With the power off, fit the telescope and balance it in DEC, as explained at the end of the [assembly guide](assembly.md).
3. Put the mount in its home position: telescope above the mount, pointing at the celestial pole.
4. Hold the tube and switch the mount on. The RA brake may release for about 1.5 s at that moment (calculated), and DEC has no brake at all.
5. Wait for the date and time.
6. In the OnStep web page, click **Home (Reset)**. The mount restores its last known position, and that position is wrong if you turned an axis by hand. With the Homing kit, start tracking and click **Find Home** instead: see [Every night](../kits/homing/README.md#every-night).
7. Start tracking, or launch a first goto. Hold the tube until the motors are on: DEC has no brake.

If the stars drift steadily in RA, by about 9 arcmin per hour without guiding, your reducers may have a true ratio of 101:1 instead of 100:1. The [engineering notes](../engineering/README.md) explain how to check it and which settings to change (item 2, in French).

## Help improve these guides

Something is missing or unclear? Open an [issue](https://github.com/polvinc/HEMY/issues), send a pull request, or ask on the [Discord server](https://discord.gg/SYYkTSaXZt). The English and French assembly guides are both maintained by hand: when you change one, please change the other.
