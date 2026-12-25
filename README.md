# HEMY v2 – Harmonic Equatorial Mount Yourself

**HEMY** is an open-source equatorial telescope mount that you build yourself. It uses **harmonic reducers**, the compact gearboxes found in industrial robots. They give a lot of torque with almost no backlash, so the mount stays small and needs no counterweight.

It is made for astrophotographers and visual observers who want an affordable mount that they can understand, repair and improve.

<img src="mount/pictures/ASM_HEMY2_Base_Screw_all_views.png" width="900" alt="Five CAD views of HEMY v2.0 on its alt/az base; the last one is a section">

## Project status

**v2.0 is the current version.** It has been built, as the photos of the [assembly guide](mount/assembly.md) show, and it is still being improved.

- **Reported by the author, on v1:** 13 kg of equipment guided at less than 1 arcsec.
- **Not published yet:** measurements on v2.0. Values marked "calculated" come from the CAD files, the schematics and the firmware.
- **Not tested on a mount yet:** the firmware settings of December 2026 ([changelog](CHANGELOG.md)).

## ✨ Key features

| Feature | HEMY v2.0 |
|---|---|
| Mount type | Equatorial. OnStepX also has an alt-az mode, not tried on HEMY |
| Drive, both axes | NEMA 17 motor (0.9° per step), GT2 belt, size 17 harmonic reducer: 350:1 in total (nominal) |
| Resolution | 0.145 arcsec per microstep (calculated) |
| Payload | Design target: 15 kg. For now, **10.7 kg at most**: see [Limits and safety](#limits-and-safety) |
| Slew speed | 2°/s, as set in the firmware |
| Periodic error | About ±10 arcsec (author's figure, to be confirmed). Main period: 430.8 s (calculated) |
| Controller | Custom board, derived from [TeenAstro Redux](https://oshwlab.com/lordzurp/teenastro-redux), with a SparkFun MicroMod Teensy processor and two TMC5160 drivers |
| Firmware | [OnStepX](https://github.com/hjd1964/OnStepX) 10.25i: web page, ASCOM or INDI |
| Connections | USB-C, Wi-Fi, GPS with PPS |
| Brake | On RA only; it holds the axis when the motor is off |
| Homing | No home sensors. The last position is saved in FRAM and restored at power-up |
| Saddle | Vixen and Losmandy, with a power outlet and a USB-C socket (experimental) |
| Power supply | 12 V, 3 A, 5.5 × 2.1 mm plug |
| Weight | 3.99 kg without the base (calculated, not weighed) |
| Cost of parts | About $830 to $855 in the [parts list](mount/parts-list.md), before shipping, tax and screws. Plan for about $1000 if you build a single mount, because the board maker assembles at least two of each board |

This table replaces the older one printed on the [v2.0 drawing](archive/v2.0-drawing-2025/HEMY2-MainDrawing.pdf) (5 kg, 5°/s, Bluetooth, TeenAstro).

## The mount, its base and its kits

HEMY is three things, and only the first one is needed:

- **[The mount, HEMY v2.0](mount/README.md):** built, and the current version. Only the mount has a version number.
- **[The Polar Base](upgrades/polar-base/README.md):** goes between the tripod and the mount, to aim at the celestial pole, by hand or with two motors.
- **[Five upgrade kits](upgrades/README.md):** each one adds or changes a few parts of a v2.0 mount. Each has a name, and their order means nothing.

> [!IMPORTANT]
> The Polar Base and the kits are designed and calculated, but **not built or tested yet**.

### Which kit for me?

| You want | Take | Good to know |
|---|---|---|
| A quieter mount | [Quiet kit](upgrades/quiet/README.md) | Starts with settings that are free. Motor and damping are options |
| A stronger power inlet, and fuses | [Power kit](upgrades/power/README.md) | New flange under the mount |
| Real 12 V and USB-C outlets next to the telescope | [Saddle kit](upgrades/saddle/README.md) | Best with the Power kit |
| A mount that finds its home position by itself | [Homing kit](upgrades/homing/README.md) | **Needs the Power and Saddle kits** |
| Less work for the RA motor and brake | [Counterweight kit](upgrades/counterweight/README.md) | 5 kg at most, about half the torque on RA. Does not raise the payload |
| An easy and precise polar alignment | [Polar Base](upgrades/polar-base/README.md) | Changes nothing in the mount. The firmware of its motors has only run in a simulator |

The first generation of the mount, v1.0 and v1.1, is in the [archive](archive/v1/README.md).

## 🔧 Getting started

You need basic tools and some patience, but no machine tools: the aluminium parts are ordered from a CNC service. No ready-made kit of parts is available for now.

1. **Order the parts:** [parts list](mount/parts-list.md).
2. **Assemble the mount:** [assembly guide](mount/assembly.md) ([en français](mount/assembly.fr.md)). Keep the [3D model on Onshape](https://cad.onshape.com/documents/5bb7abe94ccc1dfccd880b05/w/c4dcfbc560d188dfaca97350/e/5198383ed1b9d7f502f35102?renderMode=0&uiState=6808b73883ed3655f234ab55) open next to it.
3. **Connect the electronics:** [wiring guide](mount/wiring.md).
4. **Flash the firmware:** [firmware guide](mount/firmware/README.md). Use the version in this repository: the official OnStepX rejects the HEMY settings.
5. **Try the mount, first without a telescope:** [first power-up and first night](mount/README.md#first-power-up).

The mount fits on the HEMY v1 alt/az base, or on a commercial alt/az base with a Vixen clamp (for example Proxisky).

## Limits and safety

- **Payload: 10.7 kg at most at 48° of latitude, 9.8 kg at 43°,** with the centre of gravity of the telescope 20 cm from the saddle. This limit is calculated: at 15 kg under 12 V, the motors have almost no margin left and the RA brake may not hold. It applies until the brake is tested (item S2 of the [improvement notes](engineering/improvements.fr.md), in French).
- **DEC has no brake.** Balance the tube before each session, and hold it until the motors are on.
- **Secure the telescope:** tighten both saddle knobs, and fit a stop screw at each end of its dovetail bar.
- **Power: 12 V. Never more than 19 V (15 V with a Power or Saddle kit), and never 24 V.** Check the polarity first: the input is not protected against a reversed supply. The saddle outlet passes the input voltage straight through.
- **Use one USB socket at a time.** When the saddle harness is fitted, the main socket stops working. A [link board](upgrades/saddle/link-board.md) that removes this limit is designed for the Saddle kit. It has never been made or tested.

## What is in this repository

| Folder | Contents |
|---|---|
| [`mount/`](mount/README.md) | The v2.0 mount: parts list, assembly, wiring, firmware, STEP files, drawings, boards |
| [`polar-base/`](upgrades/polar-base/README.md) | The Polar Base: guides, STEP and STL files, drawings, firmware of its motors |
| [`kits/`](upgrades/README.md) | The five upgrade kits, one folder each, and their [wiring diagram](upgrades/wiring/README.md) |
| [`kstars/`](mount/kstars.md) | Using the mount and the Polar Base with KStars and Ekos |
| [`freecad/`](freecad/README.md) | The mount, the base and the kits in FreeCAD (names in French) |
| [`engineering/`](engineering/notes.fr.md) | Calculations and ideas for improvements (in French) |
| [`media/`](media/README.md) | Video of the kits |
| [`archive/`](archive/v1/README.md) | HEMY v1.0 and v1.1 |

In `mount/`, in `polar-base/` and in each kit, files have the same place: `README.md` is the guide, `step/` the parts, `drawings/` the plans for the workshop, `boards/` the electronics. What changed, and when: [changelog](CHANGELOG.md).

The board files of the mount are also on [OSHWLab](https://oshwlab.com/pololamag/hemy-2-0).

## Community

Join builders and users on the [**HEMY Discord server**](https://discord.gg/SYYkTSaXZt). The [GitHub Discussions](https://github.com/polvinc/HEMY/discussions) are open for questions, build logs and photos.

## 🧩 Related project

[**AstrAlim**](https://github.com/dgedgedge/AstraDIY) is a companion project: an open-source power and control hub for astrophotography, built around a Raspberry Pi. It distributes power, drives dew heaters, provides GPS time and works with INDI.

## 🤝 Contributing

Contributions are more than welcome: corrections to the guides, hardware ideas, code. Open an [issue](https://github.com/polvinc/HEMY/issues) or a pull request. Measurements on a real v2.0 mount are especially useful: guiding logs, weight, brake holding torque.

## Support

HEMY is free to use, but developing it is not free: several prototypes, many failed attempts and countless nights of testing under the stars. Help me out for a couple of :beers: !

<a href="https://www.buymeacoffee.com/polvinc"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-green.png" width="217" alt="Buy Me A Coffee"></a>

## 📜 Licence and credits

HEMY is published under the [GNU General Public License v3.0](LICENSE). Use it, modify it, improve it and share it: just keep it open.

Made with curiosity, solder fumes and a deep love for the stars, by [@polvinc](https://github.com/polvinc). Thanks to [dgedgedge](https://github.com/dgedgedge), [nicomor2](https://github.com/nicomor2) and [danb35](https://github.com/danb35) for the guides, the parts lists and the firmware settings, to lordzurp for the TeenAstro Redux board, and to the OnStepX project.
