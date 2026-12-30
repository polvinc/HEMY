# Open points of HEMY v2.0

What nobody has measured or confirmed yet. **Your build can answer some of these questions.** Send your result, with a photo if you can, to the [Discussions](https://github.com/polvinc/HEMY/discussions) or to [Discord](https://discord.gg/SYYkTSaXZt).

The mount has been built. But nobody wrote down which version of each file was used, and no measurement of v2.0 has been published. "Calculated" means: from the 3D files, the schematics and the firmware.

## To measure on a mount

| What | Known today | How you can help |
|---|---|---|
| **Holding torque of the RA brake** | 26 N·m at best, calculated. The author tested the brake in another way than step 18, and it works. This mount has carried about 11 kg. No force is published, so the [weight limit](order/README.md#how-much-it-can-carry) stays | Do [step 18](assembly.md#step-18-test-the-brake-without-a-telescope) and send the force at which RA slips |
| **Ratio of the reducers, 100 or 101** | The firmware expects 100. The notes of the author call 101 "very probable" | Count the turns in [step 5](assembly.md#step-5-check-the-dec-reducer) |
| **Periodic error** | About ±10 arcsec, figure of the author | Send a guiding log of 30 minutes, without corrections |
| **Guiding** | Under 1 arcsec with 13 kg, reported on v1 only | Send a guiding log, with the weight of your telescope |
| **Weight of the mount** | 3.99 kg without its base, calculated. The 2025 drawing says 5 kg | Weigh it |
| **Opening of the brake at switch-on** | 0.3 to 0.5 s, then about 1 s, calculated | Oscilloscope on P3 of the brake driver, without a telescope |

## To confirm

| What | Known today |
|---|---|
| Thickness of PCB05 | 0.8 mm in the 3D file and in the EasyEDA project. A board measured with a caliper should confirm it |
| Files used for the author's boards | Not noted. The order page gives those of June 2025 for PCB01, April 2025 for PCB05 |
| Body of the motors C07 | 39 mm in one place of the maker's page, 40 mm in another |
| Wi-Fi module PCB02 | Does it need a change to use the external antenna? |
| E04, E05, C23 | No exact part number, no price |
| Battery holder E09 | Out of stock at JLCPCB, not listed at LCSC. Which other shop has it? |
| Prices of A05b, A13, PCB07, PCB08, PCB09, and of the screws | Not known |
| Brass washers S22 | Seen on a photo. Size not known |
| Screws S11 of the saddle cover, S17 of the flange board | Lengths read in the 3D model only |
| Screws and nuts of the viewfinder support C21 and of the handle C14 | Are they supplied? |
| Fixing of the main board | 5 S17: three under the 8 mm spacers, two at the corners. One S16 for the Teensy, or an M3x6 with a cable clip under its head. The photos also show washers, hex nuts or short spacers, and a cable clip |
| Coil of the brake C15 | Its resistance is not known |
| Direction of the axes | Read in the firmware. The author thinks, from memory, that **West** is right. Still to check on a mount: West, **South**, the southern hemisphere, and both `REVERSE` settings on `OFF`. The test is point 8 of the [first power-up](first-night.md#first-power-up) |
| Pins 3 and 4 of the memory U11 | Their [place](wiring.md#fit-the-modules) was read in the order files. A close photo of a bare board would help |
| Heat sinks on the drivers | The 3D model and [one photo](wiring.md#fit-the-modules) show them, the photos of the assembly guide do not. Are they needed? |
| Wires to the saddle and to the flange | [Lengths, size and connection of one mount](wiring.md#example-the-harness-of-one-mount). To confirm on a second one, with the piece of board used as junction |
| Socket "SHC" (CN1) | Which signal is on which ring of the plug |
| Links to the shops | They date from 2025, except the one of C19, which comes from a search result of December 2026. Only the pages of LCSC and of the four chips were opened again, on 25 December 2026 |
| Print directions of B02 and B03 | Proposed, not noted by the author |
| Time to build a mount | Not known |

## To correct in the files one day

Until then, the guides say what to do.

| What | Problem | Today |
|---|---|---|
| STEP files of the machined parts | The screw holes have the exact size of the screw | A [remark for the shop](order/1-machining.md#remark-for-each-part), or a drill. The best next step: draw them at 2.2, 3.2, 4.3, 5.3 and 6.4 mm |
| STEP files and drawings of A09 and A11 | The STEP files do not show the threads. The drawings show the screw holes at the size of the screw | Send both, with the remark for the shop |
| 3D model of 2025 (Onshape and complete STEP) | M4x8 on the main frames, M5x10 under the Vixen plate and on the handle, 11 screws in the saddle | Follow the [shopping page](order/4-shopping.md#screws-nuts-and-washers) and the assembly guide |
| Main board PCB01 | Pin 4 of the memory U11 is not connected to ground | Bridge pins 3 and 4 with solder |
| Main board PCB01 | No protection against a reversed supply, no capacitor at the input | 12 V only. Check the polarity |
| Brake driver PCB05 | The RA brake opens for a moment at switch-on | Switch on in the home position, or hold the tube |

The boards are explained in the [known issues](wiring.md#known-issues-of-the-boards). The calculations are in the [engineering notes](../engineering/README.md), in French.
