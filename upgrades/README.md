# HEMY upgrades: which one for me?

[The mount v2.0](../mount/README.md) · [Rules for every upgrade](rules.md) · [In pictures (PDF)](upgrades-in-pictures.pdf)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

**You need none of them to build a HEMY.** Each one changes a few parts of a mount v2.0 that already works. Not sure? Start with the [settings of the Quiet kit](quiet/README.md#a-settings): they are free.

**No upgrade lets the mount carry more:**

<!-- same: payload -->
**Weight: 10.7 kg at most at 48° of latitude, 9.8 kg at 43°,** telescope, camera and accessories together, until your own mount has passed the brake test. Calculated.

A 15 kg telescope needs more torque than the best value calculated for the brake: it could swing down when the power is cut. See [your latitude](../mount/order/README.md#how-much-it-can-carry) and the [brake test](../mount/assembly.md#step-18-test-the-brake-without-a-telescope).

| [Quiet kit](quiet/README.md) | [Power kit](power/README.md) | [Saddle kit](saddle/README.md) |
|:---:|:---:|:---:|
| <img src="pictures/kit-quiet.png" width="260" alt="Quiet kit"> | <img src="pictures/kit-power.png" width="260" alt="Power kit"> | <img src="pictures/kit-saddle.png" width="260" alt="Saddle kit"> |
| **[Homing kit](homing/README.md)** | **[Counterweight kit](counterweight/README.md)** | **[Polar Base Light](polar-base-light/README.md)** |
| <img src="pictures/kit-homing.png" width="260" alt="Homing kit"> | <img src="pictures/kit-counterweight.png" width="260" alt="Counterweight kit"> | <img src="pictures/polar-base-light.png" width="260" alt="Polar Base Light"> |

## Choose

RA is the axis that follows the sky, DEC is the other one.

| You would like | Upgrade | What you change | Needs | Work | Price |
|---|---|---|---|---|---|
| Less noise in fast moves | [Quiet](quiet/README.md) | One line of the firmware. Then, if you want, the RA motor and damping sheet | nothing | Settings: easy. Motor: medium to hard. Damping: easy to medium | **0.** Motor about 10 EUR, damping about 5 EUR |
| A strong 12 V inlet, with fuses | [Power](power/README.md) | The flange under the mount, and a small fuse board inside | nothing | Hard | First guess 160 EUR (the flange alone: about 50 EUR, quoted) |
| 12 V and USB-C sockets beside the telescope, stops for a Losmandy bar | [Saddle](saddle/README.md) | The saddle | nothing | Hard | No quote yet, first guess 220 EUR |
| A mount that finds its start position (home) alone, to about 0.1° (estimate) | [Homing](homing/README.md) | One optical sensor per axis | **Power and Saddle kits** | Expert | No quote yet, 60 to 90 EUR, plus the two kits |
| About half the torque on RA: less work for motor and brake | [Counterweight](counterweight/README.md) | A plate over the bottom plate, a bar, a weight of 5 kg at most | nothing | Medium, then a fixed order every night | No quote yet, first guess 150 EUR |
| A finer polar alignment that stays, from 30.5 to 60.5° of latitude | [Polar Base Light](polar-base-light/README.md) | The base between tripod and mount, 1.07 kg. You only take the Vixen plate off. By hand, or with [motors](polar-base-light/motors/README.md): both from 40 to 50° | nothing | Medium | About 425 EUR (estimate), or 280 to 295 EUR if a [monthly offer](polar-base-light/README.md#price) takes the machined parts. Motors: about 150 EUR more |
| To leave a mount v2.0 outside in the rain, and follow satellites | [Weather kit](weather/README.md), **a study, not to order yet** | A white printed hood over the closed mount, one rubber seal | nothing. Not with the Power, Saddle, Homing and Counterweight kits | 15 places to seal by hand | About 190 EUR (estimate) |
| To make a new HEMY that stays outside | [Sealed body](sealed-body/README.md), **a study** | The whole case: four thick plates and two doors in place of the six plates and the corner cubes, with the saddle and the flange | Boards, tubes and fuses of the **Power and Saddle kits** | Hard | 331.47 EUR for its seven metal parts, read on 28 December 2026, before tax and shipping. [The rest](sealed-body/README.md#price) |

"Work" is our own judgement. **What you open:** nothing for the Quiet settings and the Polar Base Light. The bottom plate for the Counterweight kit. The bottom plate, the top plate and lateral plate A for the Power kit, the Saddle kit and a new RA motor; also lateral plate B for the Homing kit. One plate at a time for the damping.

## Which kit first?

1. **Settings of the Quiet kit.** You can go back in two minutes.
2. **New RA motor,** if you want one: before the Power kit or at the same time. Later, a cable of the Power kit runs through the belt, and its fuse board must come out first.
3. **Power and Saddle kits, [on the same day](same-day.md) if you can:** you tie the wires only once. On two days, either one can go first.
4. **Homing kit** last, or together with these two. Its sensors sit next to the motors and the belts: change the motor and tension the belts first.
5. **Counterweight kit** after the kits that open the mount: its plate, its bar and the weight come off each time you open it.
6. **Polar Base Light** at any time.

### Which kits work together?

| Together | Does it work? | What to know |
|---|---|---|
| Power + Saddle | **Yes, the best pair** | 7.5 A at the saddle, [about 2.4 A](rules.md#which-fuses-which-current) with only one of them |
| Power + v2.0 saddle | Yes, but the Saddle kit is better | Its wires rub on the DEC pulley, as on every v2.0 (calculated): [what to do](power/build.md#prepare-the-wires-inside-the-mount) |
| Saddle + v2.0 flange | Yes | The 12 V wires have [another length and another tie](saddle/build.md#fit-it-on-the-mount) |
| Quiet settings + any kit | Yes | They change no part |
| New RA motor + Power or Saddle | Yes | Wires of these kits are tied to [this motor](quiet/motor.md#replace-the-ra-motor) |
| Damping + Power or Homing | In part | [Smaller patches](quiet/damping.md#c-damping-option), none on the bottom plate |
| Counterweight + any kit | Yes | Its plate goes on last and comes off first |
| Sealed body + Power, Saddle | It contains them | Its saddle and its flange are those of these two kits, with a collar for a seal. Do not order SD-01 and PW-01 too |
| Sealed body + Counterweight | Not as it is | It has four threads for a bar, but the plate CW-01 does not fit them |
| Polar Base Light + any kit | Yes, one doubt | **Better with the flange of the Power kit:** two more screws, and the base is stiffer. Its fuse box is [close to a nut](polar-base-light/README.md#will-it-fit). Room for the Counterweight kit: not checked |

**Two optional boards,** also prototypes. [IN1 plug](power/in1-plug.md), for the Power kit: a 12 V plug that cannot go in the wrong way. [Link board](saddle/link-board.md), for the Saddle and Homing kits: both USB sockets stay usable, and the home sensors get plugs.

All the wires: [wiring diagram](wiring/README.md). All the parts: [FreeCAD](../freecad/README.md).

## For a larger mount, one day

The first Polar Base weighs 2.7 kg and costs about 630 EUR by hand, 810 EUR with motors (estimates). That is too much for a light mount like v2.0, and it was never made. All its files are in the Git branch `polar-base`, as a study for a larger HEMY v3. No such mount exists.

## If you want to be the first

Strength, clearances, currents, temperatures and noise are calculated or read in the 3D model. Nobody has measured them.

1. Read the whole guide. Do its measurements **before** you order. Make one set, not five.
2. For a machined part, send the STEP file **and** the drawing. Only the drawing gives the threads and the tolerances.
3. Have the design and your work checked by a qualified person.
4. Do every check without a telescope. Keep the old parts, to go back.
5. [Tell us](https://github.com/polvinc/HEMY/issues) what you measured, what did not fit, what you paid, and which step was not clear.

## Old numbers of the kits

Used until December 2026, in the video and in old messages. They were never versions of the mount.

| v2.1 | v2.2 | v2.3 | v2.4 | v2.5 | v2.6 |
|---|---|---|---|---|---|
| Power | Saddle | Quiet | Polar Base | Homing | Counterweight |
