# HEMY v2.x upgrade kits

*[En français](README.fr.md)*

These kits improve an existing HEMY v2.0 mount. You keep your mount and change only a few parts. You can fit one kit without the others. Kit v2.4 is a new base: it goes under the mount and changes nothing in it.

> [!IMPORTANT]
> **These kits are designs. None of them has been built or tested yet.** Strength, clearances, currents, temperatures and noise are calculated or read in the 3D model. The first builders are prototype builders: do every check in the guides, without a telescope, and [report what you find](https://github.com/polvinc/HEMY/issues).
> The parts that hold the telescope and the 12 V wiring should be reviewed by a qualified person before use.

> [!WARNING]
> **These kits do not raise the payload of the mount.** Carry **10.7 kg at most at 48° of latitude, 9.8 kg at 43°**, until your own mount has passed the [brake test](../v2/Assembly.md#step-18-test-the-brake-without-a-telescope). A 15 kg telescope needs more torque than the best value calculated for the RA brake: it could swing down when the power is cut.

| Kit | What you change | What it is meant to improve | Mount to open |
|---|---|---|---|
| [v2.1 – base flange](v2.1-base-flange.md) | The flange under the mount, plus a small fuse board inside | High-current power inlet (XT60) on the part that does not turn, with an arm that holds the cable; a fuse for the saddle and one for the mount | Bottom plate |
| [v2.2 – saddle](v2.2-saddle.md) | The dovetail saddle | Real 12 V outlets, USB-C for cables that lock with screws, stops for the telescope bar, saddle fixed by all its screws | Bottom and top plates |
| [v2.3 – quiet](v2.3-quiet.md) | Settings; then, if you want, the motors and some damping sheet | No more whistle during slews, weaker motor tone | Nothing for the settings. For the RA motor: bottom plate, top plate and lateral plate A |
| [v2.4 – alt/az base](v2.4-altaz-base.md) | The base between the tripod and the mount: by hand, with a [motor kit](v2.4-controller.md) later if you want. [Options](v2.4-options.md) for Sky-Watcher tripods, for a Vixen clamp, and for two small parts made at home | Finer polar alignment (about 39 arcmin per turn of the wheel) that stays where you put it, for latitudes from 20 to 65° | Nothing. You only take the Vixen plate off |

## Which kit first?

- **Settings of v2.3 first:** they are free, need no part, and you can go back in two minutes.
- **Then v2.1, then v2.2.** The new saddle gives its full current only when the new flange is fitted.
- **New RA motor (option of v2.3):** fit it before v2.1 or at the same time. With v2.1, a cable runs through the RA axis and through the belt. You must then unplug it and free it before you can take the belt off.
- **v2.4 is independent.** Fit it before or after the others: it takes the v2.0 flange and the v2.1 flange. It costs about 630 EUR by hand and 810 EUR with motors and end switches (estimates). Nobody has built one yet: wait for the first report, or be the one who writes it. Start by hand: the firmware of the two motors does not exist yet, and nobody has tried their end switches. Do not buy the motor board before you know [its version](v2.4-controller.md#before-you-buy-which-board-version).

## Which fuses, which current?

- **F0** is on the supply cable, less than 20 cm from the + of the battery.
- **F1** protects the saddle. With kit v2.1, it is on the fuse board, inside the body. Without this kit, it is an in-line fuse on the + wire between the saddle and IN1, the internal 12 V connector of the main board.
- **F2** protects the mount. It is also on the fuse board. Without kit v2.1 there is no F2: F0 does this job.

| Your mount | Inlet | F0, supply cable | F1, saddle | F2, mount | Saddle, continuous |
|---|---|---|---|---|---|
| v2.0 | 5.5 × 2.1 mm jack | 5 A | 3 A, in line | – | about 2.4 A |
| v2.1 only | XT60 | 15 A | **3 A** | 5 A | about 2.4 A |
| v2.2 only | 5.5 × 2.1 mm jack | **5 A** | **3 A, in line** | – | about 2.4 A |
| v2.1 + v2.2 | XT60 | 15 A | **10 A** | 5 A | **7.5 A** |

Kit v2.3 changes nothing in this table. Kit v2.4 does not either: by hand it needs no power.

**The motors of kit v2.4 have their own 12 V cable, with their own 3 A fuse** less than 20 cm from the + of the battery. Never take this 12 V from the saddle or from the inlet of the mount, and never feed the mount through the controller box of the base. See the [controller guide](v2.4-controller.md#wiring).

Why only 3 A while one old part remains: the old flange board and the old saddle board have 1 mm tracks, and the old saddle harness ends on a small connector. They would overheat before a 10 A fuse opens.

> [!WARNING]
> - **12 V systems only, 11 to 15 V.** With these kits the saddle outlets receive the supply voltage directly. A 19 V supply would send 19 V to your camera.
> - **F0 is not optional.** Inside the mount, the wires before the fuse board are protected by F0 alone.
> - **Never plug a battery pack straight into the mount.** Many model-aircraft packs have an XT60 that fits the inlet. Without F0, a short circuit would make the wires red hot inside the mount. LiPo and Li-ion packs of four cells or more in series also exceed 15 V: a charged four-cell pack gives 16.8 V.
> - Always unplug the supply before you open the mount. The mount switch does not cut the saddle.

## Firmware options

Kits v2.1, v2.2 and v2.3 use the same firmware as v2.0. Three lines at the top of [`Config.h`](../../software/v2.0/OnStepX/Config.h) switch on what you need. Then flash, as explained in the [firmware guide](../../software/software.md).

| Line | Set it to | When |
|---|---|---|
| `HEMY_KIT_BASE_FLANGE` | `ON` | Kit v2.1 is fitted. The RA limits become ±180° in hour angle, because a cable twists in the axis. Also keep the meridian limits at 15°: see the [v2.1 guide](v2.1-base-flange.md#firmware) |
| `HEMY_USB_FULL_SPEED` | `ON` | Any saddle harness is plugged into the main board, old or new. USB then runs at 12 Mbit/s, and both USB sockets should work, **one computer at a time**. Read the [USB section](../v2/Wiring.md#usb) first |
| `HEMY_KIT_QUIET` | `1`, `2` or `3` | Kit v2.3. The value depends on your motors: see the [guide](v2.3-quiet.md) |

With `OFF`, `OFF` and `0`, the firmware behaves exactly like v2.0. All the options compile. They have not been run on a mount.

Kit v2.4 changes nothing in the firmware of the mount. Its two motors have their own board, and **the firmware for it is not written yet**. Three [end switches](v2.4-controller.md#end-switches) are meant to cut the 12 V of the motors before the metal stops, whatever the firmware does. They are calculated, not tested. See [what the public firmware does not do](v2.4-controller.md#what-the-public-firmware-does-not-do).

## Rules for every kit

1. Take the telescope and the counterweight off. For kits v2.1 and v2.2, bring the mount to its home position with the motors: saddle on top, its groove parallel to the RA axis. Only then unplug the supply and the USB cables. Lay the mount on something soft.
2. **DEC has no brake.** It can turn on its own when the motors are off. The RA brake also opens for about 1.5 s at power-up. With a telescope on the mount, always hold the tube when you switch on.
3. **Never touch the 4 cap screws in the output ring of a reducer.** They are 90° apart and they hold the reducer closed. The new parts are drawn to avoid them.
4. Never fit an M3 screw longer than 30 mm in the output ring.
5. Take photos of the wiring before you unplug anything.
6. **Kit v2.4:** the base carries everything. With the telescope on, never loosen a pivot, a ring screw, a cone screw or the clamp collar, and never take the arc brake screw out.

Tools for any work inside the mount: hex keys 1.5, 2, 2.5 and 3 mm (the 2 mm one with an arm of 16 mm or less), medium threadlocker, a multimeter and a paint marker. Kits v2.1 and v2.2 also need a torque driver that covers 1.8 N·m, a soldering iron of 60 W or more, and a bench supply with an adjustable current limit. Kit v2.4 needs other tools, up to 25 N·m. Each guide lists the rest.
