# HEMY v1 (archived)

> **v1 is archived.** This page keeps the drawings, the parts list and the settings of v1.0 and v1.1 for the people who built one. To build a mount today, go to [HEMY v2](../../README.md).

HEMY v1 is the first generation of the Harmonic Equatorial Mount *Yourself*: an open-source mount for observation and astrophotography, made of CNC aluminium plates, aluminium profiles, belts and two harmonic reducers.

**Reported result.** Before the v1.1 upgrade, the author guided an equipped telescope (13 kg in total) at less than 1 arcsec. The v1.1 upgrade was meant to improve guiding. No measurement of v1.1 has been published here.

## Specifications

These values are printed on the [v1.1 drawing](../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Mount.pdf). They are design values.

| | HEMY v1.1 |
|---|---|
| Payload | 13 to 15 kg without counterweight, 20 kg with a counterweight |
| Weight | 5 kg |
| Total price | About $800 (2024) |
| Latitude range of the base | 0° to 90° |
| Azimuth range of the base | ±5° |
| Polar scope | None (optional viewfinder or laser) |
| Power supply | 3 A, 5.5 × 2.1 mm jack. The drawing says 12 to 25 V; this range has not been checked |

**Check your reduction ratio on DEC.** The drawing gives a 300:1 ratio, but the pulleys that were fitted have 16 and 60 teeth, which gives 375:1. The archived firmware settings use 375:1.

| | On the v1.1 drawing | In the archived `Config.h` |
|---|---|---|
| RA reduction | 500:1 | 500:1 |
| DEC reduction | 300:1 | 375:1 |
| RA resolution, per microstep | 0.10 arcsec (64 microsteps) | 0.20 arcsec (32 microsteps) |
| DEC resolution, per microstep | 0.17 arcsec (64 microsteps) | 0.27 arcsec (32 microsteps) |
| Slew speed | 5°/s | 2.5°/s |

## Files

| Files | v1.0 | v1.1 |
|---|---|---|
| Drawings | [PDF and pictures](../../hardware/drawings/v1.0) | [PDF](../../hardware/drawings/v1.1/pdf) and [pictures](../../hardware/drawings/v1.1/jpg) |
| STEP files | [hardware/step/v1.0](../../hardware/step/v1.0) | [Parts](../../hardware/step/v1.1/parts) and [assemblies](../../hardware/step/v1.1/asm) |
| Boards | [Links](../../hardware/pcb/v1.0/README.md) | [Links and warnings](../../hardware/pcb/v1.1/readme.md) |
| Parts list | [Mount](../../images/BOM_1.png) and [base](../../images/BOM_2.png) | [BOM.md](BOM.md) |
| Firmware settings | None | [software/v1.1/Config.h](../../software/v1.1/Config.h) |

## Assembly

No step-by-step guide was written for v1. Use these sheets of the mount drawing instead:

- sheets 7 and 8: exploded views;
- sheet 9: order of the parts on the RA and DEC axes;
- sheet 10: boards and connectors;
- sheet 11: parts list, with the numbers used on the other sheets.

## Mount drawings

Click a sheet to open the PDF.

<p align="center">
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Mount.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_mount_drawing_00001.jpeg" width="49%" alt="HEMY v1.1 mount, sheet 1: Specifications"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Mount.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_mount_drawing_00002.jpeg" width="49%" alt="HEMY v1.1 mount, sheet 2: Overview with a telescope"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Mount.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_mount_drawing_00003.jpeg" width="49%" alt="HEMY v1.1 mount, sheet 3: Section view"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Mount.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_mount_drawing_00004.jpeg" width="49%" alt="HEMY v1.1 mount, sheet 4: Option 1: on the HEMY base"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Mount.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_mount_drawing_00005.jpeg" width="49%" alt="HEMY v1.1 mount, sheet 5: Option 2: on a Vixen plate"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Mount.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_mount_drawing_00006.jpeg" width="49%" alt="HEMY v1.1 mount, sheet 6: Sections and pulleys"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Mount.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_mount_drawing_00007.jpeg" width="49%" alt="HEMY v1.1 mount, sheet 7: Exploded view"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Mount.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_mount_drawing_00008.jpeg" width="49%" alt="HEMY v1.1 mount, sheet 8: Numbered exploded view"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Mount.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_mount_drawing_00009.jpeg" width="49%" alt="HEMY v1.1 mount, sheet 9: RA and DEC gears"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Mount.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_mount_drawing_00010.jpeg" width="49%" alt="HEMY v1.1 mount, sheet 10: Boards and connectors"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Mount.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_mount_drawing_00011.jpeg" width="49%" alt="HEMY v1.1 mount, sheet 11: Parts list"></a>
</p>

## Base drawings

This alt/az base also fits HEMY v2.0.

<p align="center">
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Base.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_base_drawing_00001.jpeg" width="49%" alt="HEMY v1.1 base, sheet 1: Views and sections"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Base.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_base_drawing_00002.jpeg" width="49%" alt="HEMY v1.1 base, sheet 2: Detailed views"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Base.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_base_drawing_00003.jpeg" width="49%" alt="HEMY v1.1 base, sheet 3: Range: 0° to 90° in altitude, ±5° in azimuth"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Base.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_base_drawing_00004.jpeg" width="49%" alt="HEMY v1.1 base, sheet 4: Exploded view"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Base.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_base_drawing_00005.jpeg" width="49%" alt="HEMY v1.1 base, sheet 5: Parts list"></a>
</p>

## Parts to machine and to print

The catalogue covers 20 machined parts (C01 to C20) and 8 printed parts (I01 to I08). For C08, C12 and C17, the drawing asks you to machine from the STEP file.

<details>
<summary>Show the 20 sheets of the parts catalogue</summary>

<p align="center">
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00001.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 1: cover"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00002.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 2: list of the parts"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00003.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 3: C01 main plate"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00004.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 4: C02 R plate"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00005.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 5: C03 L plate"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00006.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 6: C04 B plate"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00007.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 7: C05 T plate"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00008.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 8: C06 bearing housing"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00009.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 9: C07 pulley spacer and C09 motor pivot spacer"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00010.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 10: C08 motor support"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00011.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 11: C10 counterweight support and C20 barrel"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00012.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 12: C11 harmonic/Vixen plug"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00013.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 13: C12 shaft bearing plate"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00014.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 14: C13 base tripod"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00015.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 15: C14 base Az"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00016.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 16: C15 lateral R"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00017.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 17: C16 lateral L"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00018.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 18: C17 rotation Alt"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00019.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 19: C18 base Az hold and C19 setting Alt"></a>
  <a href="../../hardware/drawings/v1.1/pdf/Drawing_HEMY_Parts.pdf"><img src="../../hardware/drawings/v1.1/jpg/HEMY_v1.1_parts_drawing_00020.jpeg" width="24%" alt="HEMY v1.1 parts catalogue, sheet 20: I01 to I08 printed parts"></a>
</p>

</details>

## Electronics and firmware

v1.1 uses the TeenAstro Redux board with a Teensy MicroMod, a brake driver board and an ESP-01S Wi-Fi module.

The archived settings are in [software/v1.1/Config.h](../../software/v1.1/Config.h). The [firmware guide](../../software/software.md) explains how to install the tools and flash the board, but it is written for v2.0: its `Config.h` does not suit v1.

To use the archived settings:

1. Copy `software/v1.1/Config.h` over the `Config.h` of the [software/v2.0/OnStepX](../../software/v2.0/OnStepX) folder. This combination compiles, but it has not been tried on a v1 mount.
2. Correct the PEC setting if you use PEC. The file has `PEC_STEPS_PER_WORM_ROTATION 76800`, but a 5:1 belt ratio and 32 microsteps give 64000 steps per turn of the reducer input.
3. Try the mount without a telescope first. These settings start tracking at power-up, and their limits stay off until the first goto, sync or unpark.

## Why a harmonic drive?

<img align="right" src="https://upload.wikimedia.org/wikipedia/commons/thumb/2/21/HarmonicDriveAni.gif/250px-HarmonicDriveAni.gif" width="150" alt="Animation of a strain wave gear">

A harmonic drive, or [strain wave gear](https://en.wikipedia.org/wiki/Strain_wave_gearing), transmits much more torque than an ordinary gear of the same size, because many teeth are engaged at once. It has almost no backlash, because it works by bending a thin steel ring that stays pressed against the outer teeth.

For a telescope mount, this means a small and light mechanism that carries a heavy load without a counterweight. The mount looks undersized and unbalanced at first glance, but it is stiff and strong.

The model used in v1 is a size 17 reducer with a 100:1 ratio. The first choice was the CSF-17-100-2UH, as in [Alan's DIY mount](https://alanz.info/blog/alkaid-mount.html). HEMY was built with the HBS-17, which is much cheaper. The [CSF catalogue](https://www.slideshare.net/Electromate/harmonic-csf-csgcatalog) gives 24 N·m of rated torque and 54 N·m of repeated peak torque for this size and ratio. The HBS-17 may differ: no data sheet has been checked.

A belt and a pair of pulleys between the motor and the reducer bring the resolution and the slew speed to the right level. They were chosen with the [OnStep configuration calculator](http://o.baheyeldin.com:1111).

## Questions and support

Ask on the [Discord server](https://discord.gg/SYYkTSaXZt) or in the [Discussions](https://github.com/polvinc/HEMY/discussions). To support the project, see the [project page](../../README.md#support).
