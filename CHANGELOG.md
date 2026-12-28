# Changelog

This file lists the changes that matter to people who build or use HEMY. The format is inspired by [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Dates are those of the changes in this repository (merge date for a pull request). Numbers such as #66 are pull requests.

## Unreleased

### Added

- Design of five upgrade kits for existing v2.0 mounts. They can be fitted independently, except the Homing kit, and they have not been built or tested yet. See the [kits overview](upgrades/README.md).
  - **Power kit:** new RA base flange with a high-current power inlet, a 15 A fuse right behind this inlet, and a fuse board that clips behind the bottom plate. The fuse of the supply cable stays mandatory. Inside the mount, the input connector has three contacts and the saddle connector has two: they are meant not to fit together.
  - **Saddle kit:** new dovetail saddle with better connectors, in 7075-T6 aluminium.
  - **Quiet kit:** quieter slews, with settings, an optional motor and damping.
  - **Homing kit:** an optical home sensor on each axis, so that the mount finds its home position by itself. It needs the Power and Saddle kits. Tried in a simulator only.
  - **Counterweight kit:** a counterweight of 5 kg at most, on a bar held by one machined plate that is bolted from outside over the bottom plate. It halves the torque on the RA axis, but the telescope alone must still stay below 20 N·m. It needs no other kit.
  - The kits do **not** raise the payload of the mount. The Power and Saddle kits accept 15 V at most, never 19 V.
- Design of **the Polar Base Light,** the reference base for v2.0: a small [alt/az base](upgrades/polar-base-light/README.md). 1.07 kg, seven machined parts in aluminium without any tight fit, latitude 30.5 to 60.5°, azimuth ± 6°. About 425 EUR, or 280 to 295 EUR if a monthly offer takes the machined parts (estimates). Nobody has built or tested it. A [presentation in pictures](upgrades/polar-base-light/presentation.pdf), 10 pages.
- **Fourth issue of the Polar Base Light, another shape.** The altitude pivot is now two bought shoulder screws in dry bushes that a slit and a screw clamp. No glue any more, nothing hard to drill, and two lengths of threaded rod as the shops sell them. The altitude wheel is a bought toothed pulley whose bore you tap: it is the nut. A PTFE sheet replaces the tape. The price: latitude 30.5 to 60.5° in place of 20 to 65°, and more play when you turn the azimuth wheel back, 13 arcmin in place of 7 (calculated). The machined parts keep their numbers, but **old files and old parts do not fit:** [old and new numbers](upgrades/polar-base-light/cad/PARTS.md#old-number-new-number).
- Design of [motors for the Polar Base Light](upgrades/polar-base-light/motors/README.md), an option: two small motors with toothed belts on the same two wheels, both from 40 to 50° of latitude, about 150 EUR (estimate). They sit on bought metal brackets.
  - [Firmware for these two motors](upgrades/polar-base-light/firmware/README.md), a fork of OAPA 1.3.7: soft limits, moves that always end from the same side against the dead zone, no current at rest, refusal to move when the position is not known, Wi-Fi network with a key. The page of the board and a small program give it its orders. **Compiled for the boards V1.3 and V1.0, tried in a simulator, never run on a real board.** Ask for the version of the board before you buy.
- Design of a first, larger **Polar Base,** 2.7 kg and about 630 EUR: too big and too expensive for v2.0, never made. All its files, its motor kit with end switches and its firmware are in the Git branch `polar-base`, as a study for a larger mount.
- Design of a [link board](upgrades/saddle/link-board.md) for the Saddle and Homing kits. It replaces the USB adapter PCB09: both USB sockets stay usable, with priority to the main board, the USB cable of the saddle and the home sensors have plugs, and a small resettable fuse protects the USB ground. Schematic, board and production files made with KiCad. Calculated, never made or tested.
- Design of an [IN1 plug board](upgrades/power/in1-plug.md) for the Power kit. It gives the lead of the fuse board a plug that cannot go into the 12 V socket of the main board the wrong way round, nor send 12 V into the USB and Wi-Fi sockets. It carries the two input capacitors, and a diode as a last resort against a lead soldered the wrong way round. The empty sockets of the motor drivers are not protected. Calculated, never made or tested.
- Study of a **[sealed body](upgrades/sealed-body/README.md)**, to leave a mount outside all year: a ring of four aluminium plates and two identical doors in place of the six plates and the corner cubes, an O-ring or a V-ring at every opening, and the saddle and the flange of the Saddle and Power kits with a collar for the seal. For a mount that is not made yet. Seven metal parts, 1.93 kg (calculated). **331.47 EUR** for them at JLCCNC, read on 28 December 2026, before tax and shipping. Order page, 37 steps of assembly, drawings, FreeCAD and SolidCraft files. Never built or tested.
- **A new web page for the Wi-Fi module,** made for HEMY: [what it does](mount/firmware/README.md#the-web-page). Map of the sky, search, alignment, all the usual settings, night colours, English and French, on a phone or a computer, without Internet. STOP is always on the screen, and a lost link stops a movement made with the buttons. The module can be updated by Wi-Fi. It replaces the pages of the Smart Web Server; those for focusers, rotators, encoders and the Bluetooth gamepad are gone. Tried with a simulated mount, never on a real module.
- KStars and Ekos guides, for [the mount](mount/kstars.md) and for [the motorized base](upgrades/polar-base-light/kstars.md). It needs KStars 3.8.6 or later.
- [Patches for INDI and KStars](engineering/kstars-patches/README.md): corrections of faults found in their drivers. HEMY works without them. They were tried in a simulator only, and **not sent** to the two projects.
- Four firmware options for the Power, Saddle, Quiet and Homing kits, at the top of `Config.h`: `HEMY_KIT_POWER`, `HEMY_USB_FULL_SPEED`, `HEMY_KIT_QUIET` and `HEMY_KIT_HOMING`. They are off by default. They compile, but they have not been tested on a mount.
- The mount, the kits and the Polar Base Light [in FreeCAD](freecad/README.md): parts and assemblies whose axes turn. The base is set by typing a latitude and an azimuth. In the tree, one line belongs to one product only: the mount v2.0 and an upgrade never share a line. The complete files that show the upgrades have NOT BUILT in their names.
- The same models [in SolidCraft](solidcraft/README.md), next to the FreeCAD ones: 53 parts with their sketches and features, the bought parts, the cables and the four complete files. RA and DEC turn. The Polar Base Light is drawn at one latitude and does not move there. A change in one program does not reach the other.
- [How HEMY works](mount/how-it-works.md), in pictures, and as a [PDF](mount/how-it-works.pdf). The upgrades have [their own PDF](upgrades/upgrades-in-pictures.pdf).
- **One page for each supplier, with its files to send:** [machining, printing, boards, shops](mount/order/README.md). `tools/make_downloads.py` makes these files from the tables of the pages. GitHub checks them, the links and the safety sentences on each pull request.
  - The zips hold only files to upload, with names of less than 50 characters that JLC3DP, JLCCNC and JLCPCB accept. Printed parts have two zips: STEP for a service, STL for your own printer.
- STL files of every printed part, already lying the right way for the printer.
- New pages: [first night](mount/first-night.md), [check an older mount](mount/older-mounts.md), [what nobody has measured yet](mount/open-points.md), [how to contribute](CONTRIBUTING.md).
- [Video](media/README.md) of the kits and of the first Polar Base.
- Workshop drawings, in English: [base flange](upgrades/power/drawings) of the Power kit, [saddle](upgrades/saddle/drawings) of the Saddle kit and [counterweight plate](upgrades/counterweight/drawings) of the Counterweight kit.
- [Wiring diagram](upgrades/wiring/README.md) of the Power and Saddle kits, with a PDF to print.
- [Wiring guide](mount/wiring.md). It replaces `pcb_assembly.md`, which the assembly guide cited but which did not exist.
- [Engineering notes](engineering/notes.fr.md) and [improvement notes](engineering/improvements.fr.md), in French. They are calculated, not measured.
- This changelog.

### Changed

- **The upgrade kits have names, and no longer version numbers.** The mount is v2.0, with or without kits. v2.1 is now the Power kit, v2.2 the Saddle kit, v2.3 the Quiet kit, v2.4 the Polar Base, v2.5 the Homing kit and v2.6 the Counterweight kit: see the [table](upgrades/README.md#old-numbers-of-the-kits). In the firmware, the option of the Power kit is `HEMY_KIT_POWER` (before: `HEMY_KIT_BASE_FLANGE`).
- **The repository is easier to follow.** The [home page](README.md) leads to six steps: understand, order, assemble, wire, flash, first night.
  - `mount/` holds HEMY v2.0, which is built. `upgrades/` holds the five kits and the Polar Base Light, which nobody has built or tested.
  - A part has one name everywhere, for example `A09 Saddle`: page, file, drawing, 3D model.
  - The guide of each kit is cut into four pages: is it for me, order, build, use.
  - 3D models, drawings and PDF files are in English only. The home page, "how it works" and the assembly guide also exist in French. The French copies of the guides of the upgrades are frozen in `archive/french-guides-2026-12/`.
  - HEMY v1 is in `archive/v1/`, next to the files that must not be ordered. The folders `hardware/`, `software/`, `scripts/` and `images/` no longer exist. The old addresses of the assembly guide and of the parts lists in `docs/` lead to the new pages.
- **2026-12-28. The two metal parts of the Power and Saddle kits are easier to machine.** Their use stays the same. In the calculations, the inlet fuse box, now held by one screw, keeps a margin of 2.0 or more in every case (2.04 before); it is lower than before when the fuse is pushed in (2.1, was 3.5) and when the mount is lifted by the box (2.5, was 3.0). Nobody has built these parts. Order all the parts of a kit from the same version of the files.
  - **Base flange PW-01, revision F, 48 979 mm³:** milled from the top, all the pockets at one depth. Below, only holes and one groove for the cable tie. Nothing in the sides, nothing engraved. It has a wider lug under the inlet fuse box, and one more M6 thread, H10, for the second rim screw of the Polar Base Light;
  - the XT60 inlet has no screws any more: the metal and the new cover PW-03 hold it. The cover carries the marks "12 V" and "11-15 V". The inlet fuse box PW-04 and its roof PW-05 have one screw from above instead of two from the side;
  - **Saddle SD-01, revision C, 184 256 mm³:** milled from the top, two bores and two threads from the back, flat underneath. The knobs go straight into the aluminium, without steel inserts. Still in 7075-T6 only;
  - the cable tube SD-03 and the drawer SD-05 now go in from the top of the saddle. New part: the drawer lid SD-06, with the scale for the balance;
  - the stop plates SD-02 are two short bars inside the lower seat, for a Losmandy bar only. The four M5 threads for accessories are on the top.
- Five boards of the kits carry the name of their kit instead of its number, and the lid of the controller box of the Polar Base is engraved "HEMY" without a number. Their electronics and their dimensions do not change.
- PCB09: the good production file, of March 2025, is back with the others. The faulty one, of April 2025, is in `archive/v2.0-not-to-order/`.
- **OnStepX, for KStars and Ekos.** The changed lines are marked `HEMY`. 79 [tests on a simulated mount](mount/firmware/tests/README.md), of which 63 fail with the firmware of before, and a short session with the real driver of KStars 3.8.6. **Never tried on a mount.**
  - **a goto to a target that has passed the meridian changes side,** as Ekos expects for its meridian flip. Before, the mount stayed on its side and stopped one hour later (`MFLIP_GOTO_PAST_MERIDIAN`);
  - after a stop at the meridian limit or at the overhead limit, a goto, a park or a move to home may leave the limit. Before, they were all stopped at once. A goto also goes around the 80° limit when its way would pass above it;
  - **RA no longer turns the wrong way round.** The RA limits are ±180° instead of ±360° on every mount. With ±360°, a sync just after the stop at the meridian limit, then a goto, could turn RA further past the meridian. The firmware now refuses such a turn even if the old limits are still in its memory. Tracking now stops 12 hours after the meridian too: send the goto again, the mount changes side;
  - a park asked for during a goto or a move is done once the axes have stopped. Before, it was refused without a word, and the mount stayed unparked. A power cut during a park no longer makes the next goto end as a park;
  - a guiding pulse that met a faster move could make an axis run on and ignore the stop: this cannot happen any more, and a late pulse no longer stops a goto;
  - a stop during a park or a move to home leaves tracking off;
  - one bad read of the settings memory no longer wipes all the settings, and a memory that stops answering during a move no longer delays the stop command. What could not be written is written later;
  - GPS: no more lost data, the right altitude, and no change of place or time while a program uses the mount;
  - `:Te#` answers `0` when tracking cannot start, four-digit years are read well, and a homing is shown as a movement;
  - moves with the direction buttons: 120 s at most instead of 30 s, but never more than 60° (`GUIDE_ANGLE_LIMIT`);
  - **Un-Park** works only on a parked mount, a sync near the meridian no longer changes the side, and the speed of the guiding pulses changes only while tracking is off;
  - the PEC table and the object library no longer share the same place in the memory: record and upload them again.
- Smart Web Server: two programs connected at the same time no longer mix their commands.
- OnStepX, search of the home position with sensors (used by the Homing kit only). The changed lines are marked `HEMY`:
  - a homing that is stopped, or that does not find a sensor, is no longer shown as "At Home", and the mount goes back to the position that it believed before;
  - after a homing that failed, or that was refused because a sensor and the memory disagree, homings, gotos and parks are refused until **Home (Reset)**;
  - the mount refuses to move if a sensor and its memory disagree more than 10° from home, and stops about 20° after the expected place;
  - a power cut during a homing no longer spoils the position in memory;
  - homing is refused while the mount is parked, also without the kit;
  - new command `:hD#`: state of the two sensors.
- **Power and Saddle kits: new files for the flange, the saddle, both cable tubes and several printed parts.** The earlier files do not go with them. Order and print all the parts from the same version of the files.
- Guides of the Power, Saddle and Quiet kits: new order of assembly, new wire lengths and ties, and the right screws to remove before you lift the top plate.
- v2.0 assembly guide: a 0.8 mm washer under the six M4x10 screws of main frame A, M3x5 screws instead of M3x6 in the lateral plates, and an 11 mm spacer under the USB adapter.
- v2.0 assembly guide: calculated torques for the 28 screws of the frame, a check of the cables before you close the mount, a sleeve on the wires of the brake, and ties on the Wi-Fi cable and on the spare length of the motor cables. **If your mount has M4x8 screws on main frame B, replace them with M4x10:** an M4x8 has only 2 mm of thread there.
- Guides of the kits: a second long tie on the USB cable of the new saddle, tape on the DEC sensor cable of the Homing kit, and a check of the 28 screws of the frame with the Counterweight kit, not only 12.
- The README, the parts list, the assembly guide and the firmware guide have been cleaned up.
- The French assembly guide is now [assembly.fr.md](mount/assembly.fr.md), maintained by hand.
- Published values corrected in the README:
  - payload: 15 kg is a design target, with a provisional limit of 10.7 kg at 48° of latitude;
  - slew speed: 2°/s;
  - Bluetooth removed: the firmware does not use it;
  - "sensorless homing" replaced by what it really is: the last position is saved in memory.
- **Weight that the mount can carry:** after a passed brake test, a telescope close to the saddle may weigh up to 13 kg. The [table](mount/order/README.md#how-much-it-can-carry) gives the weight for each latitude and each distance, always for 20 N·m on the RA axis. Before the test, nothing changes: 10.7 kg at 48°. The Counterweight kit now stops at 13 kg too, instead of 15 kg.

### Fixed

- **Wi-Fi antenna C19:** the lists named RS 124-8672, which is RP-SMA. The cable C16 is plain SMA, so the contacts would not touch. The list now names the antenna of the 3D model, Taoglas GW.26.0112, in plain SMA. See [the antenna pair](mount/order/4-shopping.md#the-antenna-pair).
- The 74 broken links and pictures of the [v1 page](archive/v1/README.md).
- The motor references and a lost link in the [v1 parts list](archive/v1/BOM.md).

### Removed

- The machine translation of the assembly guide. Its old address leads to [assembly.fr.md](mount/assembly.fr.md).

## v2.0 corrections – 2026-12-23

### Firmware

These settings compile, but they have not been tested on a mount. Flash the firmware to use them: see the [firmware guide](mount/firmware/README.md).

- The mount no longer starts tracking at power-up (`TRACK_AUTOSTART OFF`).
- The limits are active as soon as the date and time are known (`LIMIT_STRICT ON`).
- Nothing moves until the date and time are known, from the GPS or from an app (`TIME_LOCATION_SOURCE_FALLBACK OFF`).
- The motors stay off until you start tracking or launch a goto. **DEC has no brake: balance the tube.**
- Slew speed reduced from 2.5 to 2.0°/s, to keep enough torque under 12 V. A mount that was already flashed can keep its old speed: send `:SX93,3#`, then check with `:GX97#`.
- Motor current: 800 mA for tracking and 1000 mA for slews, instead of 1000 mA for both.
- Guide commands are limited to 30 s instead of 120 s (`GUIDE_TIME_LIMIT`). Changed again since: see above.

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

Upgrade of v1. See the [v1 page](archive/v1/README.md).

- Extra support bearing at the output of the harmonic reducer, in a 3D-printed housing.
- Electronics inside the mount: TeenAstro Redux board and brake driver.
- New drawings, STEP files and board files.
- 2025-02-02 to 2025-02-04: parts list completed (danb35, #13, #14 and #16).
- 2025-02-03: board files of December 2024 marked as obsolete, because of an error in the M.2 connector footprint and of a wrong resistor value.
- 2025-02-15: `Config.h` and firmware guide (danb35, #19).

## v1.0 – 2024-07-09

First publication: drawings, STEP files and parts list of the mount and of its alt/az base.
