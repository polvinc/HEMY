# HEMY: a telescope mount that you build yourself

*[En français](README.fr.md)*

**HEMY carries a telescope, points it at a star, then turns slowly to follow the sky.** It is open source. You need no machine tools: you order the parts, then you put them together with hand tools and a soldering iron.

<p align="center">
  <img src="hemy-v2.0/pictures/how-it-works/v2-telescope.png" width="28%" alt="3D view of HEMY v2.0: a metal box with a handle, on a tilted foot, with a long telescope on its side">
  <img src="hemy-v2.0/pictures/2025-HEMY2-ASM-STEP16-04.jpg" width="43%" alt="Photo of a finished HEMY v2.0: black box, black saddle with two red clamps, handle and Wi-Fi antenna, on a tilting base">
  <br>
  <sub>Left: the 3D model, with a telescope. Right: a real HEMY v2.0.</sub>
</p>

| | HEMY v2.0, the mount | The upgrades |
|---|---|---|
| **State** | **Built.** This is the one to make | **Never built, never tested.** Drawings and calculations |
| **Do you need it?** | Yes, start here | No. HEMY v2.0 works without them |
| **Everything about it** | [`mount/`](hemy-v2.0/README.md) | [`upgrades/`](upgrades/README.md) |

**Go to:** [How it works](hemy-v2.0/how-it-works.md) · [Build it](#build-it-in-six-steps) · [What to order](#what-to-order) · [Files](#files-and-documents) · [Upgrades](#upgrades-designed-never-built) · [Help](#help-and-help-us)

## HEMY v2.0 in short

HEMY means *Harmonic Equatorial Mount Yourself*. Inside are two harmonic reducers, the small and strong gearboxes of industrial robots. Thanks to them, the mount stays small and needs no counterweight. It has two axes: **RA** follows the sky, **DEC** chooses the target.

| | HEMY v2.0 |
|---|---|
| **Carries** | **10.7 kg at most** at 48° of latitude, less if you live nearer the equator. After a passed brake test, up to 13 kg if the centre of gravity of the telescope is close to the saddle: [the table](hemy-v2.0/order/README.md#how-much-it-can-carry) |
| **Weighs** | about 4 kg without its base (calculated) |
| **Parts cost** | about $820 to $850, or about $1000 if you build only one. Shipping, tax, screws, tools and base are extra |
| **Stands on** | a tilting base and a tripod, not included: [which base](hemy-v2.0/order/README.md#the-base-under-the-mount) |
| **Holds** | the two usual bars under a telescope: Vixen and Losmandy |
| **You control it with** | a computer over USB, with the usual drivers of astronomy programs: ASCOM on Windows, INDI on Linux and macOS. Or a web page over Wi-Fi (option). GPS inside |
| **You must be able to** | follow a long guide with care, solder, install a program on a computer |
| **Not known yet** | no measurement of a v2.0 is published, and the firmware settings of December 2026 have only run in a simulator: [open points](hemy-v2.0/open-points.md) |

> [!WARNING]
> **A telescope that falls can hurt somebody.**
>
> <!-- same: payload -->
> **Weight: 10.7 kg at most at 48° of latitude, 9.8 kg at 43°,** telescope, camera and accessories together, until your own mount has passed the [brake test](hemy-v2.0/assembly.md#step-18-test-the-brake-without-a-telescope). Calculated.
>
> <!-- same: dec -->
> **The DEC axis has no brake.** Balance the tube. Hold it from switch-on until the mount tracks, and when you switch off.
>
> **Secure the telescope.** Tighten both knobs of the saddle, and fit a stop screw at each end of the telescope's bar.
>
> <!-- same: supply -->
> **12 V only, plus in the centre of the plug, with a 5 A fuse on the cable.** Never more than 19 V, never 24 V. A reversed supply can destroy the electronics.

## Build it in six steps

You do steps 4 and 5 during step 3: the assembly guide tells you when.

| | Step | You are ready for the next one when |
|---|---|---|
| <img src="hemy-v2.0/pictures/how-it-works/v2-blocks.png" width="60" alt="The three blocks of the mount in three colours"> | **1. [Understand how it works](hemy-v2.0/how-it-works.md)** | you know which axis follows the sky, and which one has a brake |
| <img src="hemy-v2.0/pictures/2025-HEMY_disassembled-01_small.jpg" width="110" alt="All the parts on a table"> | **2. [Order the parts](hemy-v2.0/order/README.md)** | every part is on your table, and counted |
| <img src="hemy-v2.0/pictures/2025-HEMY2-ASM-STEP04-04.jpg" width="110" alt="Motor, brake and pulley on a frame"> | **3. [Assemble](hemy-v2.0/assembly.md)**: 18 steps with photos ([en français](hemy-v2.0/assembly.fr.md)) | the mount is closed, and nothing rubs |
| <img src="hemy-v2.0/pictures/2025-HEMY2-ASM-STEP16-01.jpg" width="110" alt="Main board with its wires"> | **4. [Wire](hemy-v2.0/wiring.md)** | the checks with the multimeter are good |
| <img src="hemy-v2.0/pictures/2025-HEMY2-WIRING-01.jpg" width="110" alt="Main board with its processor"> | **5. [Flash the firmware](firmware/README.md)**: put the program into the mount | both motors turn, **without a telescope** |
| <img src="hemy-v2.0/pictures/how-it-works/v2-telescope.png" width="60" alt="Mount with a telescope"> | **6. [Test the brake, then spend your first night](hemy-v2.0/first-night.md)** | the brake holds, and your star stays in the picture |

## What to order

Four suppliers. **One page for each, with its files.** Nobody sells a ready-made kit of parts for now.

| Supplier | You get | About | How to order | File |
|---|---|---|---|---|
| **1. Machining service** | 16 aluminium parts (12 models) | $313 | [Machining](hemy-v2.0/order/1-machining.md) | [zip](hemy-v2.0/downloads/HEMY-v2.0_1-machining.zip?raw=true) |
| **2. 3D printer,** yours or a service | 3 small plastic parts | $3 | [Printing](hemy-v2.0/order/2-printing.md) | [STL](hemy-v2.0/downloads/HEMY-v2.0_2-printing_STL.zip?raw=true) for your printer, [STEP](hemy-v2.0/downloads/HEMY-v2.0_2-printing_STEP.zip?raw=true) for a service |
| **3. Board maker** | 2 circuit boards, small parts already soldered | $41 | [Boards](hemy-v2.0/order/3-boards.md) | [zip](hemy-v2.0/downloads/HEMY-v2.0_3-boards.zip?raw=true) |
| **4. Online shops** | motors, reducers, brake, belts, modules, screws | $464 to $492, plus screws | [Shopping list with links](hemy-v2.0/order/4-shopping.md) | [list](hemy-v2.0/downloads/HEMY-v2.0_4-shopping-list.csv?raw=true) |

**Pay nothing before you have read [Before you order](hemy-v2.0/order/README.md).** It says which base you need, what this price leaves out, and which chips were out of stock in December 2026.

## Files and documents

You do not need to download the whole project. Each link gives you one thing.

| You want | Open |
|---|---|
| How it works, to print | [PDF](hemy-v2.0/how-it-works.pdf) |
| The 3D model | [in your browser (Onshape)](https://cad.onshape.com/documents/5bb7abe94ccc1dfccd880b05/w/c4dcfbc560d188dfaca97350/e/5198383ed1b9d7f502f35102?renderMode=0&uiState=6808b73883ed3655f234ab55), [in FreeCAD](freecad/README.md), [in SolidCraft](solidcraft/README.md), [as one STEP file](hemy-v2.0/step/HEMY%20v2.0%20mount%20complete.step.zip?raw=true) |
| One part | [STEP](hemy-v2.0/step), [STL](hemy-v2.0/stl), [drawings](hemy-v2.0/drawings) |
| Schematics and board files | [boards](hemy-v2.0/boards/README.md), also on [OSHWLab](https://oshwlab.com/pololamag/hemy-2-0) |
| The firmware | [zip](hemy-v2.0/downloads/HEMY-v2.0_5-firmware.zip?raw=true), [guide and settings](firmware/README.md) |
| To control the mount from a computer | [guide for KStars and Ekos](hemy-v2.0/kstars.md), free programs |
| To check a HEMY v2.0 that is already built | [what to check](hemy-v2.0/older-mounts.md) |
| What nobody has measured yet | [open points](hemy-v2.0/open-points.md), [calculations](engineering/README.md) |

---

## Upgrades: designed, never built

> [!IMPORTANT]
> **Nobody has built or tested these upgrades yet.** They are drawings and calculations. You do not need them to build a HEMY, and none of them lets the mount carry more weight.

<img src="upgrades/pictures/all-kits.png" width="380" alt="3D view of the mount, transparent, with the parts of the five kits in five colours">

| You would like | Upgrade | In the picture |
|---|---|---|
| Less noise | [Quiet kit](upgrades/quiet/README.md): starts with a free setting | green |
| A stronger 12 V inlet, with fuses | [Power kit](upgrades/power/README.md) | red |
| 12 V and USB-C sockets beside the telescope | [Saddle kit](upgrades/saddle/README.md) | blue |
| A mount that finds its start position alone | [Homing kit](upgrades/homing/README.md): needs the Power and Saddle kits | purple |
| Less work for the RA motor and brake | [Counterweight kit](upgrades/counterweight/README.md) | yellow, and the black weight |
| An easier polar alignment | [Polar Base Light](polar-base/README.md): 1.07 kg, between the tripod and the mount | not shown |

Not sure? [Which upgrade for me?](upgrades/README.md)

---

## Help, and help us

- To ask a question, show your build or share an order with other builders: [Discord](https://discord.gg/SYYkTSaXZt) or [Discussions](https://github.com/polvinc/HEMY/discussions).
- A mistake or a dead link: [open an issue](https://github.com/polvinc/HEMY/issues), or read [how to contribute](CONTRIBUTING.md).
- The most useful gift is a measurement on a real v2.0: brake test, weight, guiding.
- What changed: [changelog](CHANGELOG.md). The first mount: [HEMY v1](archive/v1/README.md).
- Related project: [AstrAlim](https://github.com/dgedgedge/AstraDIY), an open-source hub for astrophotography, around a Raspberry Pi: power, dew heaters, GPS time, INDI.

HEMY is free. If it helped you, you can [buy me a coffee](https://www.buymeacoffee.com/polvinc).

## Licence and thanks

[GNU GPL v3.0](LICENSE): use it, change it, share it, and keep it open.

Made by [@polvinc](https://github.com/polvinc). Thanks to [dgedgedge](https://github.com/dgedgedge), [nicomor2](https://github.com/nicomor2) and [danb35](https://github.com/danb35) for the guides, the parts lists and the firmware settings, to lordzurp for the [TeenAstro Redux](https://oshwlab.com/lordzurp/teenastro-redux) board, and to the [OnStepX](https://github.com/hjd1964/OnStepX) project.
