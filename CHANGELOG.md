# Changelog

*[Home](README.md)*

The big steps only. Every detail is in the [history of Git](https://github.com/polvinc/HEMY/commits/main).

## January 2027

**2 January: [spacers of usual lengths](hemy-v2.1/buy.md#4-bricovis) under the motors and in the brake of HEMY v2.1.** 20 and 18 mm, each with two washers of 0.5 mm, in place of 21 and 19 mm, which are hard to find. Same heights: no metal part changes.

- The motors take M3x8 screws in place of M3x10.
- The clamps HM-03, HM-04 and HM-05 are new: they hold spacers of 5 and 5.5 mm across flats. Those already printed hold 5 mm only.
- v2.0: the same spacers, [as another choice](hemy-v2.0/order/4-shopping.md#screws-nuts-and-washers).
- Calculated and checked in 3D, not built yet.

**2 January: option [clear doors](hemy-v2.1/buy.md#clear-doors) for HEMY v2.1.** SB-31, in polycarbonate, in place of SB-05, to see the inside. Drawn and calculated, never made: with two of them the body bends 2.4 times more, the whole mount vibrates about 4 % slower.

**1 January: first torques measured on a v2.0,** by the author ([figures](hemy-v2.0/order/README.md#what-was-measured)).

- RA, brake closed: 10 kg at 0.60 m from the axis, 59 N·m, without slipping. The calculation gave 26 N·m. DEC, without a brake: it begins to turn at about 9 N·m.
- **Weight allowed: 15 kg at most at 48° of latitude,** in place of 10.7 kg, with the centre of gravity 15 cm at most from the saddle. The same for v2.0, v2.1 and the Polar Base.
- The guides no longer ask each builder to pull on the axis with a luggage scale. The v2.0 guide has 17 steps, the v2.1 guide 33.
- The motors now set the limit. Their torque is calculated, not measured yet.

**1 January: corrections of HEMY v2.1, of the Polar Base and of the program of v2.0.** Tried on simulated and emulated boards only.

- **Slower gotos, more torque:** 1.33° per second for every v2.0, 1.25 in quiet mode for v2.1, in place of 2. RA has 36 and 34 N·m at 11 V in place of 26 (calculated). A goto of 180° takes about 45 s more. **You have a v2.0?** Flash, then send `:SX93,3#`: [how](firmware/settings.md#after-an-update).
- **StallGuard corrected** (v2.1): when RA stalls, the brake closes at once, no longer after 3.4 to 3.9 s. As delivered, the function only measures: [how to set it](firmware/settings.md#stallguard).
- **The Polar Base is fed after the push button of the mount:** one more wire, and its fuse is now 2 A. The button and the protection against a reversed supply now cover both: [wiring](hemy-v2.1/wiring.md). SB-13 has the new value engraved. The wire and the fuse are in the 3D models.
- **The Polar Base no longer moves while the mount moves,** and it stops when the mount goes off: 0.1 s to notice it, 0.3 to 0.7 s in all.
- The body of v2.1 was calculated again at 15 kg, Stellarium was tried with the simulated mount, and the shopping page names a [second source](hemy-v2.1/buy.md#look-at-these-first) for the reducers.

## December 2026

### HEMY v2.1 and the Polar Base

Designed, drawn and checked in 3D. Nobody has built one yet.

- [HEMY v2.1](hemy-v2.1/README.md), the mount to build today: closed metal case, one cable, 12 V and USB-C beside the telescope, sensors that find the start position.
- [Polar Base](polar-base/README.md): two motors that aim the mount at the pole. Also by hand, and under a v2.0.

**31 December: much cheaper electronics for v2.1.** One [bought board](hemy-v2.1/boards/erb/README.md) of about 26 EUR, the same as in the Polar Base, replaces the main board, its processor, the two motor drivers and the link board. A new [power board](hemy-v2.1/boards/power/README.md) starts the mount softly and protects it. No GPS any more: the phone or the computer gives the time and the place. The Polar Base plugs into the mount: one USB cable for both. Compiled, and run on an emulated board: nobody has tried it on a real one.

**31 December: fewer different screws, fewer shops, prices for one, two or five** ([details](engineering/standard-parts.md)).

- Each STEP file has the colour of the finish to order: dark gray, red, natural, or the colour of the nylon.
- 42 lines at the screw shop for the mount and the base, in place of 67. No glue, no screw to cut on the mount. The screws that hold the telescope keep their class and their number.
- Five online shops in place of nine: [AliExpress, DigiKey, JLC with LCSC, Bricovis, 123roulement](hemy-v2.1/buy.md). DigiKey is not needed for the base alone.
- The Polar Base has two printed parts less: nuts locked together are the low stop. One rod of 113 mm now does 36.1 to 52.5°.
- SB-01 has no drain holes any more. **You ordered the metal before this date?** SB-01, SB-02, SB-03, SB-11 and the prints SB-17, SB-22 and SB-23 changed: keep the screws of the older list. SB-04 changed too, for the new board.
- The top plate SB-03 is closed: without a GPS it needs no window. One plastic part less (SB-09), with its seal, four screws and four washers. Two pockets inside in place of three, and the cradle SB-17 is 4 mm lower.

**30 December: the two large pulleys of v2.1 are the aluminium ones of v2.0 again** (A12), no longer printed. A printed pulley may turn less true, and the error goes into the guiding.

**30 December: the two reducers of v2.1 centre themselves.** Their seats in SB-01 and SB-02 are 80.2 mm wide in place of 80.5: no more strip of paper. It makes the assembly easier, it does not change the guiding. Measure the body of your reducers before you order the metal: 80.0 mm.

### Upgrades for a v2.0

Not built yet either: [Quiet, Power, Saddle and Homing](upgrades/README.md).

**The upgrades have names now, not numbers.** In older messages and in the [first teaser](archive/teaser-2026-12/README.md), "v2.1" to "v2.6" are Power, Saddle, Quiet, Polar Base, Homing and Counterweight. The Counterweight kit is gone: HEMY v2.1 has its own counterweight.

### Firmware

Tried with a simulated mount. How to [update a mount](firmware/README.md#update-a-mount-that-already-works).

- A new [web page](firmware/README.md#the-web-page) made for HEMY: map of the sky, search, alignment, settings, night colours, English and French.
- KStars and Ekos: a goto past the meridian changes side, and a park asked for during a goto is no longer lost. See the [guide](hemy-v2.0/kstars.md).
- Safer: no tracking at power-up, nothing moves without the date and time, limits active from the first movement, slews at 2.0° per second in place of 2.5.
- [How to guide HEMY with PHD2](firmware/guiding.md): settings drawn from eight nights of logs of a v2.0.
- Search of the start position with sensors, for v2.1 and the Homing kit.

### Pages and files

- **You own a v2.0?** Some parts and steps of its guide were corrected, among them the screws of the saddle: [check your mount](hemy-v2.0/older-mounts.md).
- One order page for each supplier, pages in English and in French, models in [FreeCAD](freecad/README.md) and [SolidCraft](solidcraft/README.md).

## v2.0, 2025

- **April 2025:** first publication of [HEMY v2.0](hemy-v2.0/README.md). Reduction of 350:1 on both axes, brake on RA, saddle for Vixen and Losmandy bars, OnStepX.
- **May to September 2025:** parts list completed, photos added to the guide, French translation, faster GPS, right period of the error correction (PEC).
- **November 2025:** outputs of the RA and DEC motors swapped in the firmware, as on the schematic.

Thank you to nicomor2 and dgedgedge for their work on v2.0.

## v1, 2024

- **July 2024:** v1.0, first publication.
- **December 2024:** v1.1, with one more bearing and the electronics inside the mount. Thank you to danb35 for the parts list and the firmware guide.

Drawings and parts list: [archive](archive/v1/README.md).
