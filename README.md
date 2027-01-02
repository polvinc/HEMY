# HEMY: a telescope mount that you build yourself

*[En français](README.fr.md)*

<img src="hemy-v2.1/pictures/hero.jpg" width="100%" alt="HEMY v2.1 at dusk: a small metal mount on a tripod, with its motorised base, a telescope, a camera and a counterweight">

**HEMY carries a telescope, points it at a star, then turns slowly to follow the sky.** You order the parts, then put them together at home with hand tools and a soldering iron. No machine tools. Everything is open: drawings, 3D models, boards, program.

| I want to build a mount | I own a HEMY v2.0 |
|---|---|
| **[HEMY v2.1](hemy-v2.1/README.md)** is the next one, not built yet. Wait for its first prototype before you order. | **[The upgrades](upgrades/README.md)** say what you can add, what it brings, and what it costs. |
| [Parts](hemy-v2.1/parts.md) · [Buy](hemy-v2.1/buy.md) · [Build](hemy-v2.1/build.md) · [Use](hemy-v2.1/use.md) | [Your guide with photos](hemy-v2.0/README.md) · [New program and web page](firmware/README.md) |

> [!NOTE]
> <!-- same: state -->
> **Designed, drawn and checked in 3D. Nobody has built one yet:** please wait for the first prototype before you order parts. An idea, a remark? [Tell us](https://github.com/polvinc/HEMY/issues).

*This is about v2.1, its base and the upgrades. HEMY v2.0, the mount of 2025, was built by about thirty people.*

## What HEMY v2.1 does for you

- **It follows the sky all night.** For long exposures, a small guide camera corrects the tracking ([settings](firmware/guiding.md)). Two harmonic reducers, the small and strong gears of industrial robots, keep it small. Most telescopes need no counterweight.
- **One cable at the bottom.** 12 V and USB-C come out beside the telescope: nothing hangs, nothing winds up.
- **It aims itself at the pole.** Its [motorised base](polar-base/README.md) tilts and turns the mount for you (simulated, not yet tried on a real one).
- **It finds its start position alone** when you switch it on.
- **You control it from your phone,** by a [web page](firmware/README.md) that needs no Internet, or from your computer with KStars, N.I.N.A. and other astronomy programs.
- **A closed metal case,** with a seal at every opening, about 1.5 times stiffer than v2.0 (calculated).

<img src="hemy-v2.1/pictures/exploded.jpg" width="100%" alt="All parts of HEMY v2.1 apart: metal plates, two doors, reducers, motors, boards">

**Which part is it, and where does it go?** Exploded views with the number of every part: [HEMY v2.1](hemy-v2.1/parts.md), [Polar Base](polar-base/parts.md).

▶ **[Watch the film](media/hemy-v2.1-film/HEMY-v2.1-film-en.mp4)** (4 min): it is put together piece by piece, then you see how it moves. Also [in French](media/hemy-v2.1-film/HEMY-v2.1-film-fr.mp4). Or the [teaser](media/hemy-v2.1-film/HEMY-v2.1-teaser.mp4), 1 min.

## The Polar Base

<img src="polar-base/pictures/hero.jpg" width="100%" alt="The Polar Base: a small tilting base, a hood over its two motors, and the electronics in a box on its east side">

Before a night of photos, the mount must point exactly at the celestial pole. By hand, this takes patience. The [Polar Base](polar-base/README.md) sits between tripod and mount. The computer looks at the stars, and two motors correct the aim. Springs hold it: nothing to lock. It weighs about 2.6 kg with its motors and fits under a v2.0 too. It needs a camera and a computer. The program of its motors is in progress; until then, you set it by hand.

## From the order to the first star

| | You do | You need |
|---|---|---|
| 1 | **[Buy](hemy-v2.1/buy.md)** | five shops and one DIY shop. About 1200 EUR for the mount, about 455 EUR more for the Polar Base with its motors, before shipping and tax (December 2026 and January 2027). Less for two or five at once. One list for each shop; the files for the metal, the prints and the boards are ready to send |
| 2 | **[Build](hemy-v2.1/build.md)** | hex keys, a soldering iron, a multimeter. One 3D picture for each step |
| 3 | **[Load the program](firmware/README.md)** | a computer, a USB cable, and a small adapter for the Wi-Fi module, to program **before** you fit it |
| 4 | **[Test, then observe](hemy-v2.1/use.md)** | a one-hour test on the bench, then a clear night |

**You also need,** not in the price: a sturdy tripod (for the Polar Base: a 3/8" screw or three M6 on a circle of 60 mm), a 12 V battery or supply of 11 to 15 V, the tools, your telescope; for photos, a guide camera and a computer.

Never built anything like this? Read the [guide](hemy-v2.1/build.md) once before you order. If you can follow its pictures, you can build HEMY. You solder several small boards and wires, and crimp small plugs. Main tools: hex keys, soldering iron, crimping tool, torque screwdrivers, caliper, multimeter, bench supply, luggage scale. New to soldering? Practise on an old board first, or ask for help. Questions are welcome on [Discord](https://discord.gg/SYYkTSaXZt).

> [!WARNING]
> <!-- same: payload -->
> **Weight: 15 kg at most at 48° of latitude,** telescope, camera and accessories together, with their centre of gravity 15 cm at most from the saddle. Less if it is further out, or if you live nearer the equator. Calculated.
>
> <!-- same: dec -->
> **The DEC axis has no brake.** Balance the tube. Hold it from switch-on until the mount tracks, and when you switch off.

## The program

HEMY runs on **[OnStepX](https://github.com/hjd1964/OnStepX)** by Howard Dutton, a free program for telescope mounts, set for HEMY. The [web page](firmware/README.md#the-web-page) is made for it: map of the sky, search, alignment, red colours for the night.

<p>
<img src="media/web-page-2026-12/en/3-sky-object.png" width="23%" alt="Web page on a phone: map of the sky with the card of M 42">
<img src="media/web-page-2026-12/en/2-objects.png" width="23%" alt="List of the objects that are high in the sky now">
<img src="media/web-page-2026-12/en/1-move.png" width="23%" alt="Direction buttons and speed">
<img src="media/web-page-2026-12/en/8-sky-red.png" width="23%" alt="The same map in red for the night">
</p>

## Where is what

| | |
|---|---|
| [hemy-v2.1](hemy-v2.1/README.md) | the next mount, not built yet |
| [polar-base](polar-base/README.md) | its motorised base |
| [firmware](firmware/README.md) | program and web page |
| [upgrades](upgrades/README.md) | for owners of a v2.0 |
| [hemy-v2.0](hemy-v2.0/README.md) | the mount of 2025, with its photo guide |
| [freecad](freecad/README.md), [solidcraft](solidcraft/README.md) | the 3D models, to change the design |
| [engineering](engineering/README.md), [archive](archive/README.md) | calculations, older versions |

## Help, licence, thanks

Questions and photos: [Discord](https://discord.gg/SYYkTSaXZt), [discussions](https://github.com/polvinc/HEMY/discussions). A mistake: [issues](https://github.com/polvinc/HEMY/issues), [how to contribute](CONTRIBUTING.md). HEMY is free; if it helped you, you can [buy me a coffee](https://www.buymeacoffee.com/polvinc).

[GNU GPL v3.0](LICENSE): use it, change it, share it, keep it open. Made by [@polvinc](https://github.com/polvinc). Thanks to Howard Dutton for OnStepX, to Michele Bergo for [OAPA](https://github.com/michelebergo/oapa-firmware), the origin of the program of the base, to [dgedgedge](https://github.com/dgedgedge), [nicomor2](https://github.com/nicomor2) and [danb35](https://github.com/danb35) for the guides, the lists and the settings, and to lordzurp for the [TeenAstro Redux](https://oshwlab.com/lordzurp/teenastro-redux) board.
