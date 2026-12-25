# HEMY upgrade kits

*[En français](README.fr.md)*

These kits improve an existing HEMY v2.0 mount. You keep your mount and change only a few parts. You can fit one kit without the others, except the Homing kit, which needs the Power and Saddle kits. The [Polar Base](../polar-base/README.md) is a product of its own: it goes under the mount and changes nothing in it.

Each kit has a name and its own folder, with its guide, parts, drawings and boards. **The order of the kits means nothing, and a kit is not a new version of the mount**: the mount is v2.0, with or without kits.

> [!IMPORTANT]
> **These kits are designs. None of them has been built or tested yet.** Strength, clearances, currents, temperatures and noise are calculated or read in the 3D model. The first builders are prototype builders: do every check in the guides, without a telescope, and [report what you find](https://github.com/polvinc/HEMY/issues).
> The parts that hold the telescope and the 12 V wiring should be reviewed by a qualified person before use.

> [!WARNING]
> **These kits do not raise the payload of the mount.** Carry **10.7 kg at most at 48° of latitude, 9.8 kg at 43°**, until your own mount has passed the [brake test](../mount/assembly.md#step-18-test-the-brake-without-a-telescope). A 15 kg telescope needs more torque than the best value calculated for the RA brake: it could swing down when the power is cut.

| Kit | What you change | What it is meant to improve | Mount to open |
|---|---|---|---|
| [Power kit](power/README.md) | The flange under the mount, with a fuse in a small box on its side, plus a small fuse board inside | High-current power inlet (XT60) on the part that does not turn, with an arm that holds the cable; a fuse right behind the inlet, one for the saddle and one for the mount | Bottom and top plates, lateral plate A |
| [Saddle kit](saddle/README.md) | The dovetail saddle | Real 12 V outlets, USB-C for cables that lock with screws, stops for the telescope bar, saddle fixed by all its screws | Bottom and top plates, lateral plate A |
| [Quiet kit](quiet/README.md) | Settings; then, if you want, the RA motor and some damping sheet | No more whistle during slews, weaker motor tone | Nothing for the settings. For the RA motor: bottom plate, top plate and lateral plate A. For the damping: lateral plates A and B, one at a time |
| [Polar Base](../polar-base/README.md) | The base between the tripod and the mount: by hand, with a [motor kit](../polar-base/controller.md) later if you want. [Options](../polar-base/options.md) for Sky-Watcher tripods, for a Vixen clamp, and for two small parts made at home | Finer polar alignment (about 39 arcmin per turn of the wheel) that stays where you put it, for latitudes from 20 to 65° | Nothing. You only take the Vixen plate off |
| [Homing kit](homing/README.md) | One optical sensor per axis, on the cable tubes of the other kits. **Needs the Power and Saddle kits** | The mount finds its home position by itself, to about 0.1° (estimate) | Bottom and top plates, lateral plates A and B, one at a time |
| [Counterweight kit](counterweight/README.md) | A plate bolted from outside over the bottom plate, with a bar and a weight of 5 kg at most | About half the torque on the RA axis, so less work for the motor and the brake. **It does not raise the payload** | Bottom plate |

**Wiring:** the [wiring diagram](wiring/README.md) shows every wire of the Power and Saddle kits, with its size, its length, its pins and its checks. To print it for the workshop: [PDF, A3](wiring/wiring-diagram.pdf).

**Option for the Saddle and Homing kits:** the [link board](saddle/link-board.md), a prototype, keeps both USB sockets usable and gives plugs to the home sensors.

**Option for the Power kit:** the [IN1 plug board](power/in1-plug.md), a prototype, gives the 12 V lead of the main board a plug that cannot go in the wrong way.

## Which kit first?

- **Settings of the Quiet kit first:** they are free, need no part, and you can go back in two minutes.
- **New RA motor (option of the Quiet kit):** fit it before the Power kit or at the same time. With the Power kit, a cable runs through the RA axis and through the belt. You must then take the fuse board out, cut the ties and free this cable before you can take the belt off.
- **Then the Power and Saddle kits, on the same day if you can.** The new saddle gives its full current only when the new flange is fitted. Fit the flange, then the saddle, and put the fuse board in last: this way you join and tie the wires only once. If you fit them on two days, either one can go first.
- **The Homing kit last, or together with the Power and Saddle kits.** Its sensors sit next to the motors and the belts: fit the Quiet kit and tension the belts first. With the Quiet kit, damping patch 1 must be cut shorter.
- **The Polar Base is independent.** Fit it before or after the others: it takes the v2.0 flange and the one of the Power kit. It costs about 630 EUR by hand and 810 EUR with motors and end switches (estimates). Nobody has built one yet: wait for the first report, or be the one who writes it. Start by hand: the firmware of the two motors has only run in a simulator, and nobody has tried their end switches. Do not buy the motor board before you know [its version](../polar-base/controller.md#before-you-buy-which-board-version).
- **The Counterweight kit after the kits that open the mount.** It needs none of them. But its plate sits over the bottom plate: each time you open the mount, the telescope, the weight, the bar and this plate must come off first.

### Which kits work together?

| Together | Does it work? | What to know |
|---|---|---|
| Power and Saddle kits | **Yes, the best pair** | 7.5 A at the saddle. The 12 V wires go through two fixed tubes, then along the wire guard |
| Power kit with the v2.0 saddle | Yes, but the Saddle kit is better | F1 stays at 3 A. The wires of the old saddle rub on the edge of the DEC pulley, which turns 100 times faster than the axis. No length of wire avoids this (calculated), and the v2.0 mount already has this fault. At the very least, put them in a braided sleeve through the whole shaft, and look at it regularly |
| Saddle kit with the v2.0 flange | Yes | F1 is a 3 A in-line fuse and F0 stays at 5 A, so about 2.4 A at the saddle. The 12 V wires have another length and another tie: see the [Saddle kit guide](saddle/README.md#fit-it-on-the-mount) |
| Settings of the Quiet kit with any of these kits | Yes | They change no part |
| New RA motor with the Power or Saddle kit | Yes | Wires of these kits are tied to this motor: see the [Quiet kit guide](quiet/README.md#replace-the-ra-motor) |
| Damping sheet with the Power kit | In part | Never patch 2, and a shorter patch 1: see the [Quiet kit guide](quiet/README.md#c-damping-option) |
| Counterweight kit with any of these kits | Yes | Its plate goes on last and comes off first |

## What to send to the workshop

For these three machined parts, always send the STEP file **and** the plan. The STEP file gives the shape. Only the plan gives the threads and the tolerances.

| Kit | Part | STEP | Plan |
|---|---|---|---|
| Power kit | Base flange | [STEP](power/step/HEMY%20Power%20-%20Base%20flange.step) | [PDF, two pages](power/drawings/HEMY%20Power%20-%20Base%20flange.pdf), revision A |
| Saddle kit | Saddle | [STEP](saddle/step/HEMY%20Saddle%20-%20Saddle.step) | [PDF, two pages](saddle/drawings/HEMY%20Saddle%20-%20Saddle.pdf), revision B |
| Counterweight kit | Counterweight plate | [STEP](counterweight/step/HEMY%20Counterweight%20-%20Counterweight%20plate.step) | [PDF, one page](counterweight/drawings/HEMY%20Counterweight%20-%20Counterweight%20plate.pdf) |

Before you order, do the measurements that the guide of the kit asks for.

## Which fuses, which current?

- **F0** is on the supply cable, less than 20 cm from the + of the battery.
- **F1** protects the saddle. With the Power kit, it is on the fuse board, inside the mount. Without this kit, it is an in-line fuse on the + wire between the saddle and IN1, the internal 12 V connector of the main board.
- **F2** protects the mount. It is also on the fuse board. Without the Power kit there is no F2: F0 does this job.
- **F3** exists only with the Power kit. It is right behind the inlet, in a small box with a blue cap on the side of the flange. It protects the wires inside the mount, up to the fuse board. It does not protect the supply cable: **F3 does not replace F0.**

| Your mount | Inlet | F0, supply cable | F3, inlet | F1, saddle | F2, mount | Saddle, continuous |
|---|---|---|---|---|---|---|
| v2.0 | 5.5 × 2.1 mm jack | 5 A | – | 3 A, in line | – | about 2.4 A |
| Power kit only | XT60 | 15 A | 15 A | **3 A** | 5 A | about 2.4 A |
| Saddle kit only | 5.5 × 2.1 mm jack | **5 A** | – | **3 A, in line** | – | about 2.4 A |
| Power + Saddle kits | XT60 | 15 A | 15 A | **10 A** | 5 A | **7.5 A** |

The Quiet and Homing kits change nothing in this table. The Polar Base does not either: by hand it needs no power.

**The motors of the Polar Base have their own 12 V cable, with their own 3 A fuse** less than 20 cm from the + of the battery. Never take this 12 V from the saddle or from the inlet of the mount, and never feed the mount through the controller box of the base. See the [controller guide](../polar-base/controller.md#wiring).

Why only 3 A while one old part remains: the old flange board and the old saddle board have 1 mm tracks, and the old saddle harness ends on a small connector. They would overheat before a 10 A fuse opens.

Without the Power kit, keep the total below 5 A: 2.4 A for the saddle and 3 A for the mount make 5.4 A, and F0 can blow.

> [!WARNING]
> - **12 V systems only, 11 to 15 V.** With these kits the saddle outlets receive the supply voltage directly. A 19 V supply would send 19 V to your camera.
> - **F0 is not optional.** It is the only fuse that protects the supply cable, even with the Power kit. Without this kit, it is also the only fuse in front of the main board.
> - **Never plug a battery pack straight into the mount.** Many model-aircraft packs have an XT60 that fits the inlet. With the Power kit, F3 limits the damage, but in a short circuit a very strong pack can give more than the 1000 A that this fuse can break. LiPo and Li-ion packs of four cells or more in series also exceed 15 V: a charged four-cell pack gives 16.8 V, and a fuse does not stop a voltage that is too high.
> - Always unplug the supply before you open the mount. The mount switch does not cut the saddle.

## Firmware options

The Power, Saddle, Quiet and Homing kits use the same firmware as v2.0. Four settings at the top of [`Config.h`](../mount/firmware/OnStepX/Config.h) switch on what you need. Then flash, as explained in the [firmware guide](../mount/firmware/README.md).

| Line | Set it to | When |
|---|---|---|
| `HEMY_KIT_POWER` | `ON` | The Power kit is fitted. The RA limits are ±180° in hour angle, because a cable twists in the axis. Also keep the meridian limits at **15° or less, never more**: see the [Power kit guide](power/README.md#firmware) |
| `HEMY_USB_FULL_SPEED` | `ON` | Any saddle harness is plugged into the main board, old or new. USB then runs at 12 Mbit/s, and both USB sockets should work, **one computer at a time**. Read the [USB section](../mount/wiring.md#usb) first. With the [link board](saddle/link-board.md), leave it `OFF` |
| `HEMY_KIT_QUIET` | `1`, `2` or `3` | Quiet kit. The value depends on your motors: see the [guide](quiet/README.md) |
| `HEMY_KIT_HOMING` | `ON` | The Homing kit is fitted, with **both** sensors connected. Never without them: after **Home (Reset)**, both axes could turn by about 160° |

With `OFF`, `OFF`, `0` and `OFF`, the firmware is the one of a v2.0 mount without kits. What has changed in it since the first v2.0 is in the [changelog](../CHANGELOG.md). All the options compile. They have not been run on a mount.

The Polar Base changes nothing in the firmware of the mount. Its two motors have their own board, with [its own firmware](../polar-base/firmware/README.md), **compiled and simulated, never run on a real board**. Three [end switches](../polar-base/controller.md#end-switches) are meant to cut the 12 V of the motors before the metal stops, whatever the firmware does. They are calculated, not tested. See [what the firmware does](../polar-base/controller.md#what-the-firmware-does).

**KStars and Ekos** work with the mount and with this base: see the [KStars guide](../kstars/README.md).

## Rules for every kit

1. Take the telescope and the counterweight off. For the Power, Saddle and Homing kits, bring the mount to its home position with the motors: saddle on top, its groove parallel to the RA axis. For the Homing kit, then turn both axes as its guide says. Only then unplug the supply and the USB cables. Lay the mount on something soft.
2. **DEC has no brake.** It can turn on its own when the motors are off. The RA brake also opens for about 1.5 s at power-up. With a telescope on the mount, always hold the tube when you switch on.
3. **Never touch the 4 cap screws in the output ring of a reducer.** They are 90° apart and they hold the reducer closed. The new parts are drawn to avoid them.
4. Never fit an M3 screw longer than 30 mm in the output ring.
5. Take photos of the wiring before you unplug anything.
6. **With the Counterweight kit, the bottom plate is under the counterweight plate.** Bring the mount to its home position before you take off the telescope and the weight. Then follow rule 1, and take off the bar and the counterweight plate before the bottom plate. The [Counterweight kit guide](counterweight/README.md#open-the-mount-later) gives the whole order, and says what to do if the motors no longer work.
7. **After the Power, Saddle or Counterweight kit, do the last two points of the [final checklist](../mount/assembly.md#final-checklist) again,** with the telescope, the camera and the cables, and the tube held by hand. At each RA limit, 30 mm must stay free between the camera and the tripod, and nothing fixed may stand in the path of the saddle.
8. **After any work on the RA belt, do the [brake test](../mount/assembly.md#step-18-test-the-brake-without-a-telescope) again,** without a telescope. This belt also carries the RA brake: a test passed before this work no longer counts.
9. **Before you put lateral plate A back to close the mount, do the [check of the cables](#check-the-cables-before-you-close).** Do it again after the first night, then once a year.
10. **Tie the cable of the Wi-Fi antenna if it is loose.** On a mount that is already built, it can fall onto the DEC belt. Do it when a kit makes you rest the top plate beside the mount: with the plate open by only 6 cm, there is no room. You need one adhesive tie base, 12 × 12 mm and 5 mm high at most, and one 2.5 × 100 mm zip tie. [Step 15 of the assembly guide](../mount/assembly.md#step-15-fit-the-electronics-wire-them-and-test-them) says where to stick the base and where the cable goes: at least 8 mm from the DEC belt.
11. **When you put a plate back, tighten its screws to the torques of the table [The 28 screws of the frame](../mount/assembly.md#the-28-screws-of-the-frame)** in the assembly guide. Take care with the top plate: **0.7 N·m** for its two M4x6, not 1.0. Below the table, the guide also says what to do without a torque screwdriver. These torques are calculated, not tested. Check the 28 screws after the first night, then once a year.
12. **Polar Base:** the base carries everything. With the telescope on, never loosen a pivot, a ring screw, a cone screw or the clamp collar, and never take the arc brake screw out.

Tools for any work inside the mount: hex keys 1.5, 2, 2.5 and 3 mm (the 2 mm one with an arm of 16 mm or less), medium threadlocker, a multimeter, a paint marker, a small lamp, a small mirror, a flat wooden stick, and a torque screwdriver from 0.3 to 1.0 N·m, with a 2 mm bit and a 2.5 mm one. The thin part of the 2.5 mm bit, 8 mm in diameter at most, must stand out of the handle by at least 45 mm. The Power and Saddle kits also need a torque driver that covers 1.8 N·m, with a 2.5 mm bit **whose thin part, 6 mm in diameter at most, is at least 10 mm long** (the screw heads sit in deep wells, 6.2 mm wide), a soldering iron of 60 W or more, and a bench supply with an adjustable current limit. The Polar Base needs other tools, up to 25 N·m. Each guide lists the rest.

### Check the cables before you close

A belt can pull in a cable that touches it, and a piece of tie left inside can jam it. Do this check just before you put lateral plate A back.

1. Unplug the supply at the battery end, then the USB cables. There is no telescope and no counterweight on the mount.
2. With the lamp, look at each tie, each piece of tape and each adhesive base. No tie may be broken or yellowed. No tape and no base may have come unstuck. Only tie C of the Power kit is a little loose, on purpose.
3. With the stick, push each cable lightly towards the nearest belt or pulley. None may reach it.
4. Turn each large pulley by hand, one turn one way, then one turn the other way. Nothing may rub, and no cable may move with it. One turn moves the axis by only 3.6°. RA resists: its brake is closed, this is normal.
5. Pick up each cut or broken tie, and each cut-off end. Count them: there must be as many cut-off ends as closed ties.

**After the first night, then once a year,** lay the mount on the saddle side, opening upwards. Remove only the bottom plate and do this check again with the lamp and the mirror. With the Counterweight kit, take the bar and its plate off first, as [its guide](counterweight/README.md#open-the-mount-later) says. From there you can see the two long ties of the USB cable, the ties of the 12 V wires and the brake wires. With the Power or Saddle kit, do the paper-strip test again before you close: step 52 of the [Power kit guide](power/README.md#fuses-vixen-plate-and-bottom-plate), or step 39 of the [Saddle kit guide](saddle/README.md#close-the-mount) without the Power kit.

**Do not use the mount until a broken or yellowed tie is replaced.** With the Power kit, the cradle must come out before you can replace one of the two long ties: steps 2 to 6, then 12 to 15, of [Take the drawer out](saddle/README.md#take-the-drawer-out-with-the-power-kit).

## The files of each kit

Each folder is built the same way: `README.md` is the guide, `step/` the parts, `drawings/` the plans for the workshop, `boards/` the electronics.

| Kit | Folders |
|---|---|
| Power kit | [step](power/step), [drawings](power/drawings), [boards](power/boards/README.md) (fuse board, inlet fuse board, IN1 plug board) |
| Saddle kit | [step](saddle/step), [drawings](saddle/drawings), [boards](saddle/boards/README.md) (12 V board, USB board, link board) |
| Quiet kit | No file: settings, and parts to buy |
| Homing kit | [step](homing/step), [cad](homing/cad), [boards](homing/boards/README.md) (sensor boards) |
| Counterweight kit | [step](counterweight/step), [drawings](counterweight/drawings) |
| Wires of all the kits | [wiring diagram](wiring/README.md) and its [source](wiring/source/README.md) |

All the parts are also in [FreeCAD](../freecad/README.md), alone and in the mount.

## Old numbers of the kits

Until December 2026 the kits had numbers that looked like versions of the mount. You can still meet them in the video, in old messages and in old files.

| Old number | Name now |
|---|---|
| v2.1 | [Power kit](power/README.md) |
| v2.2 | [Saddle kit](saddle/README.md) |
| v2.3 | [Quiet kit](quiet/README.md) |
| v2.4 | [Polar Base](../polar-base/README.md) |
| v2.5 | [Homing kit](homing/README.md) |
| v2.6 | [Counterweight kit](counterweight/README.md) |
