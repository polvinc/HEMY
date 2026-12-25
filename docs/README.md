# HEMY documentation

New to the project? Read the [project page](../README.md) first, in particular its [limits and safety](../README.md#limits-and-safety) section.

## Build a v2.0 mount

Follow these guides in order.

| Step | Guide | What you find in it |
|---|---|---|
| 1 | [Parts list](v2/BOM.md) | Machined, printed and purchased parts, boards, screws and tools |
| 2 | [Assembly guide](v2/Assembly.md) – [en français](v2/Assembly.fr.md) | Mechanical assembly, step by step, with photos |
| 3 | [Wiring guide](v2/Wiring.md) | Boards, connectors and cables |
| 4 | [Firmware guide](../software/software.md) | Installing the tools and flashing OnStepX |
| 5 | [First power-up](#first-power-up) and [first night](#first-night) | Checks to do before and with the telescope |
| 6 | [KStars and Ekos](../software/kstars.md) – [en français](../software/kstars.fr.md) | Drivers, settings, meridian flip, polar alignment |

## Upgrade a v2.0 mount

The kits bolt onto an existing v2.0 mount. You can fit one without the others, except v2.5. They are designed and calculated, but not built or tested yet. Start with the [overview of the kits](kits/README.md).

| Kit | What it changes | Guide |
|---|---|---|
| v2.1 | New RA base flange with a high-current power inlet, and fuses | [English](kits/v2.1-base-flange.md) – [français](kits/v2.1-base-flange.fr.md) |
| v2.2 | New dovetail saddle with better connectors | [English](kits/v2.2-saddle.md) – [français](kits/v2.2-saddle.fr.md) |
| v2.3 | Quieter slews: settings, optional motor and damping | [English](kits/v2.3-quiet.md) – [français](kits/v2.3-quiet.fr.md) |
| v2.4 | New alt/az base for polar alignment, by hand or with two motors | [English](kits/v2.4-altaz-base.md) – [français](kits/v2.4-altaz-base.fr.md)<br>Motor controller: [English](kits/v2.4-controller.md) – [français](kits/v2.4-controller.fr.md)<br>Its firmware: [English](../software/v2.4/PolarBase/README.md) – [français](../software/v2.4/PolarBase/README.fr.md)<br>Tripod adapter, Vixen option, home-made nut and pin: [English](kits/v2.4-options.md) – [français](kits/v2.4-options.fr.md) |
| v2.5 | Home sensors on both axes. Needs v2.1 and v2.2 | [English](kits/v2.5-homing.md) – [français](kits/v2.5-homing.fr.md) |
| v2.6 | Counterweight of 5 kg at most: about half the torque on RA. Does not raise the payload | [English](kits/v2.6-counterweight.md) – [français](kits/v2.6-counterweight.fr.md) |

Every wire of kits v2.1 and v2.2, with its length and its pins, is on the wiring diagram: [English](kits/wiring.md) – [français](kits/wiring.fr.md). To print it: [PDF in English](kits/wiring-diagram-en.pdf) – [PDF en français](kits/wiring-diagram.pdf).

## Hardware files, v2.0

| Files | Contents |
|---|---|
| [hardware/step/v2.0](../hardware/step/v2.0) | One STEP file per part, the complete assembly, and the tapping drawings of the saddle and the base flange |
| [hardware/drawings/v2.0](../hardware/drawings/v2.0) | General drawing, as [PDF](../hardware/drawings/v2.0/pdf/HEMY2-MainDrawing.pdf) and pictures |
| [hardware/pcb/v2.0/gerbers](../hardware/pcb/v2.0/gerbers) | Production files and schematics of the boards. The `old` folder holds earlier versions: do not order them |
| [hardware/pcb/v2.0/easyEDA](../hardware/pcb/v2.0/easyEDA) | EasyEDA project files |
| [Onshape](https://cad.onshape.com/documents/5bb7abe94ccc1dfccd880b05/w/c4dcfbc560d188dfaca97350/e/5198383ed1b9d7f502f35102?renderMode=0&uiState=6808b73883ed3655f234ab55) | 3D model to open in a web browser |

## Hardware files, upgrade kits

Prototypes: never made, never tested.

| Files | Contents |
|---|---|
| [hardware/step/v2.1](../hardware/step/v2.1) | Kit v2.1: base flange, cable tube, connector cover, inlet fuse box with its roof and its cap, two sizes of the cradle of the fuse board, wire guard, two spacers for the assembly, insulating sheet, complete kit |
| [hardware/drawings/v2.1](../hardware/drawings/v2.1) | Kit v2.1: two-page plan of the base flange for the workshop, in English and in French |
| [hardware/pcb/v2.1](../hardware/pcb/v2.1/README.md) | Kit v2.1: fuse board, small board of the inlet fuse, and IN1 plug board |
| [hardware/step/v2.2](../hardware/step/v2.2) | Kit v2.2: saddle, stop plate, cable tube, trial tube, connector drawer, complete kit |
| [hardware/drawings/v2.2](../hardware/drawings/v2.2) | Kit v2.2: two-page plan of the saddle for the workshop, in English and in French |
| [hardware/pcb/v2.2](../hardware/pcb/v2.2/README.md) | Kit v2.2: 12 V board and USB board of the saddle, and link board (also for v2.5) |
| [hardware/step/v2.4](../hardware/step/v2.4) | Kit v2.4: all parts of the base, of the motor kit and of the options, and two assemblies |
| [hardware/drawings/v2.4](../hardware/drawings/v2.4) | Kit v2.4: one PDF drawing for each machined part. Always send it with the STEP file |
| [hardware/stl/v2.4](../hardware/stl/v2.4) | Kit v2.4: printed parts |
| [hardware/cad/v2.4](../hardware/cad/v2.4/README.md) | Kit v2.4: source of the 3D model, with every dimension and calculation |
| [hardware/step/v2.5](../hardware/step/v2.5) | Kit v2.5: flags, sensor brackets, clamp bar, gauge, complete kit |
| [hardware/pcb/v2.5](../hardware/pcb/v2.5/README.md) | Kit v2.5: home sensor boards |
| [hardware/step/v2.6](../hardware/step/v2.6) | Kit v2.6: counterweight plate, with and without its text, complete kit, and the volume to keep free around the mount |
| [hardware/drawings/v2.6](../hardware/drawings/v2.6) | Kit v2.6: drawing of the plate for the workshop, in English and in French |
| [hardware/wiring](../hardware/wiring/README.md) | Kits v2.1 and v2.2: source of the wiring diagram |

## Background

| Document | Contents |
|---|---|
| [Changelog](../CHANGELOG.md) | What changed, and when |
| [Engineering notes](../analysis/README.md) (in French) | Model of the mount: torque, stiffness, tracking error, points to check. Calculated, not measured |
| [Improvement notes](../analysis/PROPOSITIONS.md) (in French) | Safety fixes, cost savings and possible improvements, with their price |
| [v1 archive](v1/README.md) | Drawings, parts list and settings of v1.0 and v1.1 |

## First power-up

Do this **without a telescope**, once the mount is assembled, wired and flashed.

1. Check the power supply: 12 V, correct polarity. Never use more than 19 V, or 15 V with a v2.1 or v2.2 kit.
2. Switch the mount on.
3. Connect to it by Wi-Fi or by USB. Use one USB socket at a time.
4. Wait for the date and time. They come from the GPS or from your app. Until then the mount refuses to move: this is normal.
5. Send `:GX97#` to read the slew speed. The answer must be `2.0#` (degrees per second). If it is not, an older value is still in memory: send `:SX93,3#`, then check again.
6. Put the mount in its home position: saddle above the mount, its groove pointing at the celestial pole. In the OnStep web page, click **Home (Reset)**, or send `:hF#`. With [kit v2.5](kits/v2.5-homing.md#6-check-the-flags), follow its guide instead.
7. Start tracking. This switches the motors on, and you should hear the RA brake release. Before that, the direction buttons do nothing.
8. Move RA slowly in both directions, then DEC. The right axis must move, in the right direction, and stop when you release the button.
9. Slew each axis at full speed and watch the cables. The RA software limits are ±180° in hour angle, so they still leave 270° on one side of home and do not protect the cables on that side. With kit v2.1, set `HEMY_KIT_BASE_FLANGE` to `ON`. In all cases, keep the meridian limits at 15° or less, never more: they are what stops RA first, about 105° from home with the standard 15°.
10. Switch the mount off. The RA brake must hold the axis. DEC has no brake: only friction holds it.

The holding torque of the RA brake has not been measured yet. The test to do is described in the [improvement notes](../analysis/PROPOSITIONS.md) (item S2, in French). Until it is done, keep to the [payload limit](../README.md#limits-and-safety).

## First night

1. Set up the base and polar-align it.
2. With the power off, fit the telescope and balance it in DEC, as explained at the end of the [assembly guide](v2/Assembly.md).
3. Put the mount in its home position: telescope above the mount, pointing at the celestial pole.
4. Hold the tube and switch the mount on. The RA brake may release for about 1.5 s at that moment (calculated), and DEC has no brake at all.
5. Wait for the date and time.
6. In the OnStep web page, click **Home (Reset)**. The mount restores its last known position, and that position is wrong if you turned an axis by hand. With kit v2.5, start tracking and click **Find Home** instead: see [Every night](kits/v2.5-homing.md#every-night).
7. Start tracking, or launch a first goto. Hold the tube until the motors are on: DEC has no brake.

If the stars drift steadily in RA, by about 9 arcmin per hour without guiding, your reducers may have a true ratio of 101:1 instead of 100:1. The [engineering notes](../analysis/README.md) explain how to check it and which settings to change (item 2, in French).

## Help improve these guides

Something is missing or unclear? Open an [issue](https://github.com/polvinc/HEMY/issues), send a pull request, or ask on the [Discord server](https://discord.gg/SYYkTSaXZt). The English and French assembly guides are both maintained by hand: when you change one, please change the other.
