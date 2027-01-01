[Home](../README.md) · [HEMY v2.0](../hemy-v2.0/README.md) · **Upgrades** · [Rules](rules.md) · [Wiring](wiring/README.md) · *[En français](README.fr.md)*

# Upgrades for your HEMY v2.0

Your mount works well without them. Take what helps you, keep the old parts.

> [!NOTE]
> <!-- same: state -->
> **Designed, drawn and checked in 3D. Nobody has built one yet:** please wait for the first prototype before you order parts. An idea, a remark? [Tell us](https://github.com/polvinc/HEMY/issues).

| [Quiet](quiet/README.md) | [Power](power/README.md) | [Saddle](saddle/README.md) | [Homing](homing/README.md) |
|:---:|:---:|:---:|:---:|
| <img src="pictures/kit-quiet.png" width="200" alt="HEMY v2.0 seen through. In green: a motor and two damping sheets"> | <img src="pictures/kit-power.png" width="200" alt="In red: the new flange under the mount, its cable tube and the fuse board"> | <img src="pictures/kit-saddle.png" width="200" alt="In blue: the new saddle, with its sockets in green"> | <img src="pictures/kit-homing.png" width="200" alt="In violet: the two small sensors, one on each axis"> |

## What would you like?

RA is the axis that follows the sky, DEC the one that chooses the target. A goto is a fast move to a target.

| I would like... | Upgrade | What it brings | Price | Work | It needs |
|---|---|---|---|---|---|
| **easier nights with KStars** | [New firmware](../firmware/README.md#update-a-mount-that-already-works) | Once a target has crossed the north-south line, the next goto moves the telescope to the other side by itself | **free** | easy | computer, USB-C cable |
| **my phone as hand controller** | [New web page](../firmware/README.md#the-web-page) | Map of the sky, search, alignment, night colours, STOP always visible | **free**, or 18 USD if you do not have the module yet | easy, mount open once | Wi-Fi module, 3.3 V USB adapter |
| **less noise, now** | [Quiet: the setting](quiet/README.md#1-the-setting-free) | No more whistle, a lower hum. Gotos at 1.25°/s, not 1.33 | **free** | easy | the new firmware |
| **even less noise** | Quiet: [damping](quiet/README.md#2-damp-the-panels), [softer motor](quiet/README.md#3-a-softer-motor) | Quieter panels. More torque in reserve on RA | 5 EUR, motor 10 EUR | easy to medium; motor: medium to hard, 2 to 4 h | - |
| **one strong 12 V plug** | [Power](power/README.md) | At the foot, where nothing turns. Three fuses, protection against a reversed supply | 160 EUR | hard: solder, then 3 h or more, two people | best with Saddle |
| **12 V and USB-C beside the telescope** | [Saddle](saddle/README.md) | Three 12 V outlets, one USB-C socket, cables protected in the axis | 220 EUR | hard: solder, then half a day, two people | best with Power: up to 3 times more current |
| **a mount that finds its start position alone** | [Homing](homing/README.md) | One click, even after a power cut. To about 0.1° (estimate) | 60 to 90 EUR | expert: very thin wires | **Power and Saddle** |
| **the pole, without nudging the tripod** | [Polar Base](../polar-base/README.md) | Two wheels aim RA. With motors, the computer does it (simulated only) | 255 EUR by hand, motors 67 more | medium | motors: USB, 12 V with a 3 A fuse |

*Kits: first guesses, December 2026, shipping and tax included. [Polar Base](../polar-base/buy.md) and [v2.1](../hemy-v2.1/buy.md): 29 December 2026, before shipping and part of the tax, without the parts not priced yet (for the motors: two metal plates, four prints).*

**Firmware and web page:** tried with a simulated mount. First test without a telescope.

> [!WARNING]
> <!-- same: payload -->
> **Weight: 15 kg at most at 48° of latitude,** telescope, camera and accessories together, with their centre of gravity 15 cm at most from the saddle. Less if it is further out, or if you live nearer the equator. Calculated.
>
> No upgrade raises this limit.

## The Polar Base goes with you

<img src="../polar-base/pictures/hero.jpg" width="600" alt="The Polar Base with the hood over its two motors">

Under a v2.0, it replaces the Vixen plate. With the flange of the Power kit: about 1.6 times stiffer to the side. The same base goes under a v2.1.

## In which order?

**First, [check your mount](../hemy-v2.0/older-mounts.md), telescope off.** The guide of 2025 was corrected: the saddle needs 9 screws, not 2.

1. **What is free:** firmware and quiet setting in one go, then web page.
2. **The softer motor,** if you want it: later, the wires of the next kits are in the way.
3. **Power and Saddle,** together if you can: you tie the wires once.
4. **Homing:** it sits on their cable tubes.

The Polar Base: at any time. Before a kit, the [rules](rules.md). After it, its [line in the firmware](../firmware/settings.md#options-of-your-mount).

## Or go to v2.1

[HEMY v2.1](../hemy-v2.1/README.md) has all this in a closed metal case with seals, about 1.5 times stiffer (calculated). A complete one costs about 1200 EUR, before shipping and part of the tax. Your v2.0 already holds about half of that.

| You use again | You buy or make |
|---|---|
| reducers, motors, brake, belts, all the pulleys | the case: four plates, two doors, seals |
| main board, brake driver, Teensy, motor drivers | fuse board, link board (not the one of the Saddle kit), saddle boards, home sensors |
| GPS antenna, Wi-Fi module | cables with plugs, push button |
| supports of motors and brake | saddle, flange, printed parts |
| clamps, knobs and springs of the saddle, Vixen plate | handle, some screws |

**You hesitate?** Begin with what is free and the Polar Base: v2.1 uses them too. The four kits cost about 470 EUR, most of it with shipping and tax; v2.1 takes the sensors and printed parts of Homing again, but of Power and Saddle only three boards (fuses, 12 V, USB), the RA cable tube and the stop plates.
