# HEMY v2 – Harmonic Equatorial Mount Yourself

**HEMY** is an open-source equatorial telescope mount that you build yourself. It uses **harmonic reducers**, the compact gearboxes found in industrial robots. They give a lot of torque with almost no backlash, so the mount stays small and needs no counterweight.

It is made for astrophotographers and visual observers who want an affordable mount that they can understand, repair and improve.

<img src="images/ASM_HEMY2_Base_Screw_all_views.png" width="900" alt="Five CAD views of HEMY v2.0 on its alt/az base; the last one is a section">

## Project status

**v2.0 is the current version.** It has been built, as the photos of the [assembly guide](docs/v2/Assembly.md) show, and it is still being improved.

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
| Cost of parts | About $830 to $855 in the [parts list](docs/v2/BOM.md), before shipping, tax and screws. Plan for about $1000 if you build a single mount, because the board maker assembles at least two of each board |

This table replaces the older one printed on the [v2.0 drawing](hardware/drawings/v2.0/pdf/HEMY2-MainDrawing.pdf) (5 kg, 5°/s, Bluetooth, TeenAstro).

## Versions and upgrade kits

The kits bolt onto an existing v2.0 mount. You can fit one without the others, except v2.5.

| Version | What it is | Status |
|---|---|---|
| [v1.0 and v1.1](docs/v1/README.md) | First generation, 2024 | Archived |
| **[v2.0](docs/v2/Assembly.md)** | Base mount | **Current version** |
| [Kit v2.1](docs/kits/v2.1-base-flange.md) | New RA base flange with a high-current power inlet, and fuses | Designed, not built or tested yet |
| [Kit v2.2](docs/kits/v2.2-saddle.md) | New dovetail saddle with better connectors | Designed, not built or tested yet |
| [Kit v2.3](docs/kits/v2.3-quiet.md) | Quieter slews: settings, optional motor and damping | Designed, not built or tested yet |
| [Kit v2.4](docs/kits/v2.4-altaz-base.md) | New alt/az base for polar alignment, by hand or with two motors | Designed, not built or tested yet. The firmware of its motors has only run in a simulator |
| [Kit v2.5](docs/kits/v2.5-homing.md) | Home sensors on both axes. Needs kits v2.1 and v2.2 | Designed, not built or tested yet |
| [Kit v2.6](docs/kits/v2.6-counterweight.md) | Counterweight of 5 kg at most: about half the torque on RA. Does not raise the payload | Designed, not built or tested yet |

## 🔧 Getting started

You need basic tools and some patience, but no machine tools: the aluminium parts are ordered from a CNC service. No ready-made kit of parts is available for now.

1. **Order the parts:** [parts list](docs/v2/BOM.md).
2. **Assemble the mount:** [assembly guide](docs/v2/Assembly.md) ([en français](docs/v2/Assembly.fr.md)). Keep the [3D model on Onshape](https://cad.onshape.com/documents/5bb7abe94ccc1dfccd880b05/w/c4dcfbc560d188dfaca97350/e/5198383ed1b9d7f502f35102?renderMode=0&uiState=6808b73883ed3655f234ab55) open next to it.
3. **Connect the electronics:** [wiring guide](docs/v2/Wiring.md).
4. **Flash the firmware:** [firmware guide](software/software.md). Use the version in this repository: the official OnStepX rejects the HEMY settings.
5. **Try the mount, first without a telescope:** [first power-up and first night](docs/README.md#first-power-up).

The mount fits on the HEMY v1 alt/az base, or on a commercial alt/az base with a Vixen clamp (for example Proxisky).

## Limits and safety

- **Payload: 10.7 kg at most at 48° of latitude, 9.8 kg at 43°,** with the centre of gravity of the telescope 20 cm from the saddle. This limit is calculated: at 15 kg under 12 V, the motors have almost no margin left and the RA brake may not hold. It applies until the brake is tested (item S2 of the [improvement notes](analysis/PROPOSITIONS.md), in French).
- **DEC has no brake.** Balance the tube before each session, and hold it until the motors are on.
- **Secure the telescope:** tighten both saddle knobs, and fit a stop screw at each end of its dovetail bar.
- **Power: 12 V. Never more than 19 V (15 V with a v2.1 or v2.2 kit), and never 24 V.** Check the polarity first: the input is not protected against a reversed supply. The saddle outlet passes the input voltage straight through.
- **Use one USB socket at a time.** When the saddle harness is fitted, the main socket stops working. A [link board](docs/kits/link-board.md) that removes this limit is designed for kit v2.2. It has never been made or tested.

## Documentation

The [documentation index](docs/README.md) lists every guide. The hardware files are here:

- [CAD files](hardware/step/v2.0) (STEP) and [drawings](hardware/drawings/v2.0);
- [board files](hardware/pcb/v2.0): EasyEDA projects, schematics and production files, also on [OSHWLab](https://oshwlab.com/pololamag/hemy-2-0).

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
