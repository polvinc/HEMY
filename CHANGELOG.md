# Changelog

This file lists the changes that matter to people who build or use HEMY. The format is inspired by [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Dates are those of the changes in this repository (merge date for a pull request). Numbers such as #66 are pull requests.

## Unreleased

### Added

- Design of three upgrade kits for existing v2.0 mounts. They can be fitted independently, and they have not been built or tested yet. See the [kits overview](docs/kits/README.md).
  - **v2.1:** new RA base flange with a high-current power inlet, and a fuse board that clips behind the bottom plate.
  - **v2.2:** new dovetail saddle with better connectors, in 7075-T6 aluminium.
  - **v2.3:** quieter slews, with settings, an optional motor and damping.
  - The kits do **not** raise the payload of the mount. Kits v2.1 and v2.2 accept 15 V at most, never 19 V.
- Design of **kit v2.4:** a new [alt/az base](docs/kits/v2.4-altaz-base.md) for polar alignment, by hand or with a motor kit. Nobody has built or tested it.
  - Latitude 20 to 65°, azimuth ± 8°, about 39 arcmin per turn of the wheel. It takes the v2.0 flange and the v2.1 flange.
  - Nine machined parts, with STEP files and drawings, printed parts, and the source of the 3D model.
  - [Controller guide](docs/kits/v2.4-controller.md) for the two motors, and [options](docs/kits/v2.4-options.md): adapter for Sky-Watcher tripods, Vixen clamp for 10 kg at most, azimuth nut and cross pin made at home from bar without a lathe.
  - Motor kit with three [end switches](docs/kits/v2.4-controller.md#end-switches), for both ends of both axes. They are meant to cut the 12 V of the motors before the metal stops, through a relay in the controller box, and only a START button brings it back. New printed parts P15 to P18, belt cover P05 and controller box changed (box now 180 mm long). Calculated, never built or tested.
  - Dust cover P07: its fin is 0.4 mm shorter, because it touched the pinch screw of the nut B08 in the model.
  - Warning before the parts list of the motor kit: the public firmware is written for a board V1.3, and the maker's page shows a V1.0. Ask for the version before you buy.
  - Goals that it does not reach, by calculation: lost motion of 1.8 to 2.3 arcmin when you change direction, 15 kg only up to about 55° of latitude, about 630 EUR by hand and 810 EUR with motors and end switches. The firmware for its motors is not written.
  - It does **not** raise the payload of the mount.
- Three firmware options for kits v2.1, v2.2 and v2.3, at the top of `Config.h`: `HEMY_KIT_BASE_FLANGE`, `HEMY_USB_FULL_SPEED` and `HEMY_KIT_QUIET`. They are off by default and the firmware then behaves as before. They compile, but they have not been tested on a mount.
- [Documentation index](docs/README.md), with the checks for the first power-up and the first night.
- [Wiring guide](docs/v2/Wiring.md). It replaces `pcb_assembly.md`, which the assembly guide cited but which did not exist.
- [Engineering notes](analysis/README.md) and [improvement notes](analysis/PROPOSITIONS.md), in French. They are calculated, not measured.
- This changelog.

### Changed

- The README, the parts list, the assembly guide and the firmware guide have been cleaned up.
- The French assembly guide is now [Assembly.fr.md](docs/v2/Assembly.fr.md), maintained by hand.
- Published values corrected in the README:
  - payload: 15 kg is a design target, with a provisional limit of 10.7 kg at 48° of latitude;
  - slew speed: 2°/s;
  - Bluetooth removed: the firmware does not use it;
  - "sensorless homing" replaced by what it really is: the last position is saved in memory.

### Fixed

- The 74 broken links and pictures of the [v1 page](docs/v1/README.md).
- The motor references and a lost link in the [v1 parts list](docs/v1/BOM.md).

### Removed

- `docs/v2/Auto-Translate-Assemblage.md`, the machine translation of the assembly guide.

## v2.0 corrections – 2026-12-23

### Firmware

These settings compile, but they have not been tested on a mount. Flash the firmware to use them: see the [firmware guide](software/software.md).

- The mount no longer starts tracking at power-up (`TRACK_AUTOSTART OFF`).
- The limits are active as soon as the date and time are known (`LIMIT_STRICT ON`).
- Nothing moves until the date and time are known, from the GPS or from an app (`TIME_LOCATION_SOURCE_FALLBACK OFF`).
- The motors stay off until you start tracking or launch a goto. **DEC has no brake: balance the tube.**
- Slew speed reduced from 2.5 to 2.0°/s, to keep enough torque under 12 V. A mount that was already flashed can keep its old speed: send `:SX93,3#`, then check with `:GX97#`.
- Motor current: 800 mA for tracking and 1000 mA for slews, instead of 1000 mA for both.
- Guide commands are limited to 30 s instead of 120 s (`GUIDE_TIME_LIMIT`).

### Guides

- **Dovetail saddle: fit every screw that the reducer accepts, 9 on the current part.** The part has 11 holes, but the reducer's own screws always block at least 2 of them. Never remove those screws. The guide used to ask for 2 screws. If you built your mount with the old guide, check this joint: it carries the telescope.
- Screw references corrected in steps 2, 4, 6, 7, 8, 11, 12 and 14 of the assembly guide, to match the CAD.
- Use the firmware of this repository. The current official OnStepX version rejects the HEMY settings.
- New safety notes: balance the tube in DEC, fit stop screws on the telescope's dovetail bar, use 12 V (19 V at most, never 24 V).

## v2.0 updates – May 2025 to January 2026

### Firmware

- 2025-08-08: the GPS speed is now 115200 baud (nicomor2, #58).
- 2025-09-28: the periodic error correction uses 89600 steps per turn (nicomor2, #69).
- 2025-11-24: the RA and DEC motor outputs are swapped, so that RA is on motor output 1, as on the schematic (nicomor2, #66). The compiled files of the `build` folder are older than this change: do not flash them.

### Hardware

- 2025-06-11: brake shaft coupling (A13) added to the parts list (dgedgedge, #52).
- 2025-06-23: new production files for the main board, with components that were in stock.

### Guides

- 2025-05-09 to 2025-06-11: parts list completed (nicomor2, #41 and #42; dgedgedge, #44 and #52).
- 2025-05-28 to 2025-06-10: photos and details added to the assembly guide (dgedgedge, #45, #46 and #50).
- 2025-08-06 and 2025-08-07: automatic French translation and PDF export of the assembly guide (dgedgedge, #54 and #56).
- 2025-08-28: link to the Discord server added.
- 2025-08-31 and 2025-09-06: corrections to the assembly guide (nicomor2, #61, #62 and #65).
- 2026-01-07: warning about the USB socket of the main board when the saddle harness is connected (nicomor2, #75).

## v2.0 – 2025-04-23

New generation of the mount.

- Same reduction on both axes: 350:1, with a 70-tooth and a 20-tooth pulley in front of the harmonic reducer.
- Smaller brake (SWB-003) on the RA axis, driven by a belt.
- Vixen and Losmandy saddle, with a power outlet and a USB-C socket.
- New boards: HEMY Redux v2.6.5M, Brake Driver 1.1, and the small boards of the base flange and the saddle.
- Firmware: OnStepX 10.25i and SmartWebServer, both with the HEMY settings.

Main steps:

- 2025-03-19 to 2025-03-22: first drawing, STEP files, board projects and production files.
- 2025-04-08: firmware added.
- 2025-04-19: first assembly guide and parts list.
- 2025-04-21: new dovetail saddle (A09), with 11 screw holes instead of 6 for the DEC reducer. **If your saddle has 6 holes, it was made from an earlier file.** Small corrections to lateral plate A and to the top plate, and a version of the top plate without antennas.
- 2025-04-23: brake shaft coupling (A13), tapping drawings of the saddle and the base flange, updated production files, and hardware files moved to `hardware/`.

## v1.1 – 2024-12-05

Upgrade of v1. See the [v1 page](docs/v1/README.md).

- Extra support bearing at the output of the harmonic reducer, in a 3D-printed housing.
- Electronics inside the mount: TeenAstro Redux board and brake driver.
- New drawings, STEP files and board files.
- 2025-02-02 to 2025-02-04: parts list completed (danb35, #13, #14 and #16).
- 2025-02-03: board files of December 2024 marked as obsolete, because of an error in the M.2 connector footprint and of a wrong resistor value.
- 2025-02-15: `Config.h` and firmware guide (danb35, #19).

## v1.0 – 2024-07-09

First publication: drawings, STEP files and parts list of the mount and of its alt/az base.
