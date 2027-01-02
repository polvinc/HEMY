# Fewer different parts, fewer shops: the choices and the checks

*[Home](../README.md) · [Calculations](README.md)*

HEMY v2.1 and the Polar Base, 31 December 2026. **Calculated and checked in 3D, nothing built.** The shopping lists are in [HEMY v2.1](../hemy-v2.1/buy.md) and [Polar Base](../polar-base/buy.md).

## Result

| | Before | Now |
|---|---|---|
| Lines at the screw shop, mount and base together, options not counted | 67 | 42. Two more on 2 January 2027: the spacers, until then at AliExpress |
| Lines in all, both products, electronics and options included | 222 | 171, of which 53 at LCSC. The new [electronics](../hemy-v2.1/boards/erb/README.md) of v2.1 take 19 away |
| Online shops for both | 9 | 5: AliExpress, DigiKey, JLC with LCSC, Bricovis, 123roulement |
| Online shops for the base alone | 6 | 4: the same without DigiKey |
| Printed parts of the base | 9 | 7 |
| Parts of the GPS on the mount: antenna, bracket, window, seal, screws and washers | 14 | none: the phone or the computer gives the time and the place |
| Glue | Loctite 401 | none |
| Parts to cut to length on the mount | 4 screws | none |

## Rules

1. The joints that hold the telescope keep the class, the number and the torque of their screws.
2. No play is added. The parts that set the play did not change: reducers, bearings, belts, springs, shoulder screws, barrel nut.
3. The eight metal parts of the base did not change.
4. A screw replaces another one only if its thread holds as much, or more than the joint needs.

## What was merged

| Place | Before | Now | Check |
|---|---|---|---|
| Flange SB-11 on the RA reducer | 12 × M3x30, class 12.9 | 12 × M3x25, class 12.9, the screw of the saddle | The heads sit 5 deeper: 17.2 of screw past the face in both cases, so the same thread in the reducer |
| Motor supports and brake | 4 × M3x35 cut to 32 | M3x35 as bought, two washers | 4 of thread in the plate in place of 3.5. The tip stands 2.0 out, 0.7 from the collar that turns: look at it when you assemble |
| Motors on their spacers | M3x12 | M3x8, the screw of the Wi-Fi bracket | 5 of thread in brass. Not M3x10: the data sheet gives 6 of thread in the spacer |
| Spacers of the motors and of the brake (2 January 2027) | 21 and 19, rarely sold | 20 and 18, each with two washers M3 of 0.5 | Same heights, nothing else moves. At 20 without washers, the brake would go 0.5 into the DEC motor, and the motor pulleys 0.5 into their motor. 4 of thread in the motor, whose holes are 4.5 deep in its 3D file: measure them |
| Brake supports | M3x10 socket head | M3x10 button head | 5 of thread in brass above, 4 below, under the two washers |
| Covers of the V-rings, cable tube | M3x6 countersunk | M3x8 countersunk, the screw of the doors | 6 and 5.6 of thread in place of 4. 2.0 of metal left behind |
| Saddle cap | M3x10 countersunk | M3x10 button head | 3.6 of thread, 1.9 of plastic under the head |
| Handle | M4x12 | M4x10 low head, the screw of the case | 4.5 of thread in steel. See below |
| Flange ring SB-30 | M3x5, washers of 9 | M3x6, two washers of 7 | 5 of thread in nylon in place of 4.2. The washers still hold 1.0 of metal |
| Power board | M3x4 and square nuts | M3x6 and the thin nuts of the reducers | 1.0 of plastic round the nuts |
| Boards of the saddle | M2x8 | M2x10, the screw of the brake | Two hollows in the lid for the tips |
| Every washer M3 | 6 and 9 across | 7 across, DIN 125 A, as on the base | |
| Drain holes of SB-01 | 2 × M6x8 with seals | no hole | The vent and the door do it. Two threads less to machine |
| Base, low stop of the rod | printed sleeves PL-P05, PL-P16 | two or three nuts M6 locked together | See below |
| Base, spacers of both motors | turned spacers M4 and M5 | stacks of washers M5, 9 across | A washer is 0.9 to 1.1 thick: the guide makes you compare the stacks. See below |
| Base, clamps | socket head M4x16 | button head M4x16, the screw of the motor plate | Same thread, 1.5 N·m |

## Calculations

**Flange.** 1.8 N·m on an M3 gives about 3000 N (friction 0.2). Twelve screws at 27 mm from the axis, friction 0.15 between the faces: the joint slips at 146 N·m. The RA axis is limited to 25 N·m. A mount that carries 15 kg at 250 mm pulls 228 N on the most loaded screw, 13 times less than its tension: the faces never part, so the shorter screw does not make the axis softer. Pressure under a head: 3000 N on 14.7 mm², 205 MPa, less than the 275 MPa where 6061-T6 yields.

**Handle.** A bar of 8 mm, 96 mm between its screws. Mount of 6 kg lifted with a jerk of 3 g: 177 N in the middle, 84 MPa in the bar if its ends could turn, less in reality. Stainless steel 304 yields at about 205 MPa. **It carries the mount, never the telescope.**

**Low stop.** If a motor runs into it, the wheel gives at most 0.45 × 60/16 = 1.7 N·m, about 1400 N along the rod. An M6 nut of class 8 holds 17 000 N. A printed sleeve took this load on plastic. Heights: 11.2 on the rod of 113 mm, 17.4 on the rod of 120 mm. The first rod now stops at 52.5° in place of 52.6.

**Stacks of washers.** Each washer M5 touches on 41 mm². With 2500 N in the screw: 60 MPa. Two stacks that differ by 0.1 lean the altitude motor by 0.3°, less for the azimuth one: the belt does not feel it.

**Every screw against its neighbours.** 343 fasteners of the two products, measured on the 3D models with the new electronics and all the cables: nothing overlaps, except the threads, and two places that were there before: the spring C22 drawn at its free length, and the M3x16 of the motor supports 1 mm into the bottom of their holes. The in-line plug `USB and BASE` touched a screw of the brake support by 0.3: it moved by 0.8 toward the door. It now passes 0.5 from this screw and 0.5 from the door.

## Price of the metal for one, two or five

JLCCNC, 6061-T6, blasted and anodised, *Economic, 11 days*, before VAT and shipping. In EUR **for the whole order,** 1 USD = 0.94 EUR. Read on 31 December 2026, or **~** = calculated with the discount of the other parts. Two parts changed after this reading: SB-03 has no opening, six threads less and two pockets in place of three, SB-04 a pocket 1.5 mm longer for the ERB board.

| Part | One mount | Two | Five |
|---|---|---|---|
| SB-01 | 25.8 | 43.2 | 95.7 |
| SB-02 | 27.8 | 46.9 | 104.0 |
| SB-03 | 26.3 | 44.1 | 98.0 |
| SB-04 | 43.8 | 73.4 | 165.1 |
| SB-05, two per mount | 44.3 | ~81 | ~164 |
| SB-10, 7075-T6 | 83.4 | 145.9 | 336.2 |
| SB-11 | 65.7 | ~115 | ~265 |
| A07, two per mount | 11.5 | ~21 | ~43 |
| A08, two per mount | 33.2 | 60.6 | 123.0 |
| A10, two per mount | 41.1 | ~76 | ~154 |
| A12, two per mount | 42.8 | 78.8 | 161.1 |
| **Each mount** | **446** | **393** | **342** |

The eight parts of the base: 207 EUR for one, 173 each for two, 151 each for five, from three quotes of the author.

## What was refused

| Idea | Why |
|---|---|
| A generic motor 17HS4401S for the base | 40 N·cm in place of 45: almost no reserve left in azimuth. A buyer of the cheap listing got a weaker motor still |
| M3x30 in place of the M3x35 for the supports, to have one length | Only 2 of thread would be left in the plate |
| Bearings from AliExpress, to drop 123roulement (17 EUR of goods for the mount) | They set the play, and nothing says what a cheap one measures |
