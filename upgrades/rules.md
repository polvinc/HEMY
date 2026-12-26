# Rules for every upgrade

[All upgrades](README.md) · [Wiring diagram](wiring/README.md), [to print, A3](wiring/wiring-diagram.pdf) · [Firmware guide](../mount/firmware/README.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

Read this page before you open the mount. Keep it open on the bench: the guides cite these rules by their number.

**On this page:** [the 12 rules](#rules-for-every-kit) · [fuses and voltage](#which-fuses-which-current) · [firmware options](#firmware-options) · [tools](#tools-for-any-work-inside-the-mount) · [check of the cables](#check-the-cables-before-you-close)

## Rules for every kit

> [!WARNING]
> <!-- same: dec -->
> **The DEC axis has no brake.** Balance the tube. Hold it from switch-on until the mount tracks, and when you switch off.

1. **Prepare the mount, then unplug it.** In this order:
   - take the telescope and the counterweight off;
   - for the Power, Saddle and Homing kits, bring the mount to its home position with the motors: saddle on top, its groove parallel to the RA axis;
   - for the Homing kit, then turn both axes [as its guide says](homing/build.md#1-bring-the-mount-to-the-right-position-then-open-it);
   - only then unplug the supply and the USB cables;
   - lay the mount on something soft.
2. **DEC has no brake:** it can turn on its own when the motors are off. The RA brake also opens for about 1.5 s at power-up. With a telescope on the mount, always hold the tube when you switch on.
3. **Never touch the 4 cap screws in the output ring of a reducer.** They are 90° apart and they hold the reducer closed. The new parts are drawn to avoid them.
4. **Never fit an M3 screw longer than 30 mm in the output ring.**
5. **Take photos of the wiring** before you unplug anything.
6. **With the Counterweight kit, the bottom plate is under the counterweight plate.** Bring the mount to its home position before you take off the telescope and the weight. Then follow rule 1, and take off the bar and the counterweight plate before the bottom plate. [Open the mount later](counterweight/use.md#open-the-mount-later) gives the whole order, and says what to do if the motors no longer work.
7. **After the Power, Saddle or Counterweight kit, do the last two points of the [final checklist](../mount/assembly.md#final-checklist) again,** with the telescope, the camera and the cables, and the tube held by hand. At each RA limit, 30 mm must stay free between the camera and the tripod, and nothing fixed may stand in the path of the saddle.
8. **After any work on the RA belt, do the [brake test](../mount/assembly.md#step-18-test-the-brake-without-a-telescope) again,** without a telescope. This belt also carries the RA brake: a test passed before this work no longer counts.
9. **Before you put lateral plate A back to close the mount, do the [check of the cables](#check-the-cables-before-you-close).** Do it again after the first night, then once a year.
10. **Tie the cable of the Wi-Fi antenna if it is loose.** On a mount that is already built, it can fall onto the DEC belt.
    - When: when a kit makes you rest the top plate beside the mount. With the plate open by only 6 cm, there is no room.
    - With what: one adhesive tie base, 12 × 12 mm and 5 mm high at most, and one 2.5 × 100 mm zip tie.
    - Where: [step 15 of the assembly guide](../mount/assembly.md#step-15-fit-the-electronics-wire-them-and-test-them) says where to stick the base and where the cable goes, at least 8 mm from the DEC belt.
11. **When you put a plate back, tighten its screws to the torques of the table [The 28 screws of the frame](../mount/assembly.md#the-28-screws-of-the-frame)** in the assembly guide. Take care with the top plate: **0.7 N·m** for its two M4x6, not 1.0. Below the table, the guide also says what to do without a torque screwdriver. These torques are calculated, not tested. Check the 28 screws after the first night, then once a year. **With the Power or Saddle kit, the new parts hide some of them:** [how to reach them](counterweight/build.md#check-the-six-screws-of-main-frame-b), points a to g. You do not need the Counterweight kit for this.
12. **Polar Base Light: the base carries everything.** Telescope off, mount and base on a table, and a second person who holds the mount, before you loosen a cone screw, the pivot shaft or the threaded rod. **Polar Base** (the large one): with the telescope on, never loosen a pivot, a ring screw, a cone screw or the clamp collar, and never take the arc brake screw out.

## Which fuses, which current?

> [!WARNING]
> <!-- same: supply-kits -->
> **With the Power or the Saddle kit: 11 to 15 V only.** The sockets of the saddle give the voltage of your supply: 19 V would go into your camera.

The inlet is the socket where you plug the 12 V supply: a small round jack on v2.0, an XT60 (a strong connector with two pins) with the Power kit.

| Fuse | Where it is | What it protects |
|---|---|---|
| **F0** | On the supply cable, less than 20 cm from the + of the battery | The supply cable. Without the Power kit, also the main board |
| **F3** | Only with the Power kit: right behind the inlet, in a small box with a blue cap on the side of the flange | The wires inside the mount, up to the fuse board. Not the supply cable: **F3 does not replace F0** |
| **F1** | With the Power kit: on the fuse board, inside the mount. Without it: in line, on the + wire between the saddle and IN1, the internal 12 V connector of the main board | The saddle |
| **F2** | Only with the Power kit: on the fuse board. Without this kit, F0 does this job | The mount |

| Your mount | Inlet | F0, supply cable | F3, inlet | F1, saddle | F2, mount | Saddle, continuous |
|---|---|---|---|---|---|---|
| v2.0 | 5.5 × 2.1 mm jack | 5 A | none | 3 A, in line | none | about 2.4 A |
| Power kit only | XT60 | 15 A | 15 A | **3 A** | 5 A | about 2.4 A |
| Saddle kit only | 5.5 × 2.1 mm jack | **5 A** | none | **3 A, in line** | none | about 2.4 A |
| Power + Saddle kits | XT60 | 15 A | 15 A | **10 A** | 5 A | **7.5 A** |

The Quiet and Homing kits change nothing in this table. The Polar Base Light does not either: by hand it needs no power, and its motors have their own lead.

- **F0 is not optional.** It is the only fuse that protects the supply cable, even with the Power kit. Without this kit, it is also the only fuse in front of the main board.
- **Never plug a battery pack straight into the mount.** Many model-aircraft packs have an XT60 that fits the inlet. With the Power kit, F3 limits the damage, but in a short circuit a very strong pack can give more than the 1000 A that this fuse can break. LiPo and Li-ion packs of four cells or more in series also exceed 15 V: a charged four-cell pack gives 16.8 V, and a fuse does not stop a voltage that is too high.
- **Always unplug the supply before you open the mount.** The mount switch does not cut the saddle.
- **Why only 3 A while one old part remains?** The old flange board and the old saddle board have 1 mm tracks, and the old saddle harness ends on a small connector. They would overheat before a 10 A fuse opens.
- **Without the Power kit, keep the total below 5 A.** 2.4 A for the saddle and 3 A for the mount make 5.4 A, and F0 can blow.
- **The motors of the Polar Base and of the Polar Base Light have their own 12 V cable, with their own 3 A fuse** less than 20 cm from the + of the battery. Never take this 12 V from the saddle or from the inlet of the mount. Never feed the mount through the controller box of a base. Wiring: [Polar Base](polar-base/motors/build.md#wiring), [Polar Base Light](polar-base-light/motors/build.md#box-and-wiring).

## Firmware options

The Power, Saddle, Quiet and Homing kits use the same firmware as v2.0. Four settings at the top of [`Config.h`](../mount/firmware/OnStepX/Config.h) switch on what you need. Then flash, as explained in the [firmware guide](../mount/firmware/README.md).

| Line | Set it to | When |
|---|---|---|
| `HEMY_KIT_POWER` | `ON` | The Power kit is fitted. The RA limits are then ±180° in hour angle, whatever is written further down in the file, because a cable twists in the axis. Also keep the meridian limits at **15° or less, never more**: see [Firmware](power/build.md#firmware) of the Power kit |
| `HEMY_USB_FULL_SPEED` | `ON` | Any saddle harness is plugged into the main board, old or new. USB then runs at 12 Mbit/s, and both USB sockets should work, **one computer at a time**. Read the [USB section](../mount/wiring.md#usb) first. With the [link board](saddle/link-board.md), leave it `OFF` |
| `HEMY_KIT_QUIET` | `1`, `2` or `3` | Quiet kit. The value depends on your motors: see [Settings](quiet/README.md#a-settings) |
| `HEMY_KIT_HOMING` | `ON` | The Homing kit is fitted, with **both** sensors connected. Never without them: after **Home (Reset)**, both axes could turn by about 160° |

With `OFF`, `OFF`, `0` and `OFF`, the firmware is the one of a v2.0 mount without kits. What has changed in it since the first v2.0 is in the [changelog](../CHANGELOG.md). All the options compile. They have not been run on a mount.

The **Polar Base** changes nothing in the firmware of the mount. Its two motors, and those of the [Polar Base Light](polar-base-light/motors/README.md), have their own board, with [its own firmware](polar-base/firmware/README.md), **compiled and simulated, never run on a real board**: see [what it does](polar-base/motors/README.md#what-the-firmware-does). Three [end switches](polar-base/motors/build.md#end-switches) are meant to cut the 12 V of the motors before the metal stops, whatever the firmware does. They are calculated, not tested. **The motors of the Polar Base Light have no end switches:** [stay beside them](polar-base-light/motors/README.md#safety).

**KStars and Ekos** work with [the mount](../mount/kstars.md) and with [this base](polar-base/kstars.md).

## Tools for any work inside the mount

| Tool | For which upgrade | Take care |
|---|---|---|
| Hex keys 1.5, 2, 2.5 and 3 mm | All | The 2 mm one has an arm of 16 mm or less |
| Torque screwdriver from 0.3 to 1.0 N·m, with a 2 mm bit and a 2.5 mm one | All | The thin part of the 2.5 mm bit, 8 mm in diameter at most, must stand out of the handle by at least 45 mm |
| Medium threadlocker, multimeter, paint marker, small lamp, small mirror, flat wooden stick | All | |
| Torque driver that covers 1.8 N·m, with a 2.5 mm bit | Power and Saddle kits | The thin part of the bit, **6 mm in diameter at most, is at least 10 mm long**: the screw heads sit in deep wells, 6.2 mm wide |
| Soldering iron of 60 W or more | Power and Saddle kits | |
| Bench supply with an adjustable current limit | Power and Saddle kits | |

The Polar Base Light needs [other tools](polar-base-light/build.md#tools), up to 12 N·m. Each guide lists the rest.

## Check the cables before you close

A belt can pull in a cable that touches it, and a piece of tie left inside can jam it. Do this check just before you put lateral plate A back.

1. Unplug the supply at the battery end, then the USB cables. There is no telescope and no counterweight on the mount.
2. With the lamp, look at each tie, each piece of tape and each adhesive base. No tie may be broken or yellowed. No tape and no base may have come unstuck. Only tie C of the Power kit is a little loose, on purpose.
3. With the stick, push each cable lightly towards the nearest belt or pulley. None may reach it.
4. Turn each large pulley by hand, one turn one way, then one turn the other way. Nothing may rub, and no cable may move with it. One turn moves the axis by only 3.6°. RA resists: its brake is closed, this is normal.
5. Pick up each cut or broken tie, and each cut-off end. Count them: there must be as many cut-off ends as closed ties.

**Do not use the mount until a broken or yellowed tie is replaced.** With the Power kit, the cradle must come out before you can replace one of the two long ties: steps 2 to 6, then 12 to 15, of [Take the drawer out](saddle/use.md#take-the-drawer-out-with-the-power-kit).

**After the first night, then once a year,** do this check again:

1. Lay the mount on the saddle side, opening upwards.
2. Remove only the bottom plate. With the Counterweight kit, take the bar and its plate off first: [Open the mount later](counterweight/use.md#open-the-mount-later).
3. Do the check above again with the lamp and the mirror. From there you can see the two long ties of the USB cable, the ties of the 12 V wires and the brake wires.
4. With the Power or Saddle kit, do the paper-strip test again before you close: step 52 of [Build the Power kit](power/build.md#fuses-vixen-plate-and-bottom-plate) or, without the Power kit, step 39 of [Build the Saddle kit](saddle/build.md#close-the-mount).
