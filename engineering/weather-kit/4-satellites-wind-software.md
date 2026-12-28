# Weather kit, study "satellites, wind, software"

State: calculations and tests of the real HEMY firmware sources **on a simulated mount**. Nothing was built, nothing ran on a real mount, the real Hamlib and Gpredict were not run (only their source code was read).
How a figure is known: **[3D]** measured in the FreeCAD assembly, **[C]** calculated, **[SIM]** real firmware code (OnStepX 10.25i of this repository) on the simulator of `mount/firmware/tests`, **[R]** read in the repository, **[W]** read on a web page (S.. = list at the end), **[S]** seen only in a search result, page not opened, **[E]** estimated.

## 0. Answers

| Question | Answer |
|---|---|
| Is 2 deg/s enough? | **Yes, keep it.** The azimuth is too slow in 21 % of the ISS passes, for 22 s on average and 29 s at most. With a tracker that starts the turn early, the worst loss is 0.9 dB at 145 MHz and 1.8 dB at 435 MHz [C] |
| What really costs passes? | **The +-180 deg limit of the azimuth:** 51 % of the ISS passes cross it. With +-270 deg: none, if the tracker chooses the right turn [C] |
| Flip mode (elevation 0 to 180)? | The firmware can do it, the antennas cannot: they hit the mast beyond 118 to 134 deg. Not needed [C] |
| Wind 25 m/s (90 km/h) | **Held with power on**, about 16.5 to 19.4 N.m on azimuth and 11 to 13 N.m on elevation, for 28.9 N.m available. **Only with a balanced antenna:** the usual "rear mount on the axis" needs 29.5 N.m for its weight alone [C] |
| Power off | Azimuth: the brake holds to 25 to 28 m/s. Elevation: 16 to 24 m/s with the low friction estimate, not measured |
| Software | A small adapter (rotctld protocol to LX200) is needed. A prototype follows a 64 deg ISS pass within 0.4 deg on the simulated mount [SIM]. The Meade backend of Hamlib works on paper, but badly |
| Reflash for alt-az? | **No:** two commands and a restart switch GEM to ALTAZM and back [SIM] |

## 1. Passes and slew speed

`passes.py`: real orbits of 27 December 2026 (CelesTrak, S1), J2 drift, one year, site 48 N, passes above 5 deg. Good for statistics, not to predict one pass. Axis: 2 deg/s and 0.8 deg/s2 (`Config.h`: `SLEW_RATE_BASE_DESIRED 2.0`, `SLEW_ACCELERATION_DIST 2.5` [R]). The satellites are on the AMSAT status page of 27 December 2026 (S2); the page gave no readable status, so "active" is not proven for each one.

| Satellite | Height km | Passes/year | Azimuth faster than 2 deg/s | Mean s | Highest elevation speed | Passes with > 1 dB at 435 MHz, early turn / late turn |
|---|---|---|---|---|---|---|
| ISS | 424 | 2100 | 436 (20.8 %) | 22 | 0.98 deg/s | 77 / 217 |
| JO-97 | 454 | 1636 | 179 (10.9 %) | 22 | 0.97 | 34 / 88 |
| AO-123 | 458 | 1636 | 176 (10.8 %) | 23 | 0.96 | 32 / 86 |
| AO-91 | 527 | 1774 | 172 (9.7 %) | 22 | 0.99 | 16 / 85 |
| AO-73 | 538 | 1787 | 168 (9.4 %) | 23 | 0.80 | 18 / 77 |
| PO-101 | 571 | 1849 | 183 (9.9 %) | 22 | 0.77 | 14 / 88 |
| SO-50 | 626 | 2632 | 228 (8.7 %) | 23 | 0.71 | 2 / 112 |
| FO-29 | 1067 | 2445 | 140 (5.7 %) | 22 | 0.52 | 0 / 27 |
| RS-44 | 1350 | 2572 | 117 (4.5 %) | 23 | 0.35 | 0 / 11 |
| **All nine** | | 18431 | 1799 (9.8 %) | | | **193 (1.0 %) / 791** |

- **Time above 2 deg/s: never more than 28.7 s per pass,** for any satellite: it is 1/omega, with omega = 2 deg/s in rad/s. The simulation finds the same.
- **Elevation is easy:** 1 deg/s at most.
- Azimuth speed is about (1 deg/s)/cos(elevation) for the ISS: over 2 deg/s above 60 deg. At an exact zenith pass it has no limit; the acceleration needed too. No rotator follows it.

Pointing error and loss for the ISS. Loss = 12 (error/beam)^2 dB; beams: 60 deg = M2 2MCP8A, 42 deg = M2 436CP16 (S3, S4), 30 deg = long Tonna 2x19 (S5). Above about 10 dB the formula is only a sign that the satellite is lost.

| Top of the pass | Passes/year touched | Late turn: error, loss 60/42/30 deg | Early turn: error, loss 60/42/30 deg |
|---|---|---|---|
| 60-70 deg | 130 | 4 deg, 0.1/0.1/0.2 dB | 2.5 deg, 0 dB |
| 70-80 | 153 | 17 deg, 1.0/2.0/4.0 | 8.5 deg, 0.2/0.5/1.0 |
| 80-85 | 76 | 27 deg, 2.4/4.9/9.6 | 12 deg, 0.5/1.0/1.9 |
| 85-90 | 77 | 44 deg, 6.4/13/25 | **16 deg, 0.9/1.8/3.6** |

**Other speeds** (ISS, passes above 60 deg, 120 days): over 1 dB at 435 MHz in 124 of 167 passes at 1 deg/s, 25 at 2 deg/s, 8 at 2.5, 0 at 3. But the motor gives 28.9 N.m at 2 deg/s, 23.6 at 2.5, 20.0 at 3 and 12.2 at 5 (`hemy_model.py`, 12 V, 30 % margin kept): the wind needs this torque. **2 deg/s is the right setting.**

**Equatorial instead of alt-az: no.** For the ISS, RA would be too slow in 37 % of the passes against 21 %, 464 passes a year need more than 180 deg of RA, and the azimuth loses its big advantage, no gravity torque.

## 2. Range of azimuth

In ALTAZM the axis goes from -180 to +180 with 0 = north, so the limit is due **south**, where the passes of a site at 48 N culminate. Passes that need a full turn back on the way (180 s at 2 deg/s, so a lost pass):

| Range | ISS | SO-50 | 98 deg orbits | Remark |
|---|---|---|---|---|
| +-180, limit south (today) | **51 %** | 22 % | 10 to 12 % | |
| 0 to 360, limit north | 42 % | 62 % | 25 to 49 % | no gain |
| +-225 (450 deg, like the Yaesu) | 19 % | 0 % | 0 % | if the tracker starts on the right turn |
| **+-270** | **0 %** | 0 % | 0 % | same condition. On the nearest turn: ISS 26 %, others 2 to 11 % |

- `AXIS1_LIMIT_MIN -270` and `AXIS1_LIMIT_MAX 270` are allowed by `Validate.h` (90 to 360) [R]. Tried: goto to 200 deg, stop at 271 deg, way back accepted [SIM].
- **`HEMY_KIT_POWER ON` forces +-180** because of the cable in the axis [R]. All cables of the satellite set-up should therefore go outside, or prove +-270 deg.
- **Loop around the mast:** 4 loose turns of 60 mm radius (1.5 m of cable), like a spring, go from 51 to 74 mm of radius over +-270 deg [C]. Fixed point on the mast at least 0.75 m under the mount. Use a flexible coax there (5 to 6 mm), not RG-213 [E].

## 3. Geometry and fixing of the antennas

Mount frame [3D]: azimuth = Z, elevation axis = X at 70 mm above the lower face of main frame A. Box: X -57 to 54, Y +-57, Z -2 to 122 (handle 156). Vixen bar C18 under it: Z -26 to -44. **Saddle seat at X = -78.5 mm, outer face -93.5 mm: 0.08 m beside the azimuth axis.** The bar of the saddle is parallel to the pointing direction.

**Proposal: "the cross boom behind".** For Yagis that are held by their rear end (M2 LEO-Pack and others):

1. a Losmandy or Vixen bar in the saddle, with a 40x40 aluminium profile along the pointing direction, about 0.75 m, going **backwards**;
2. at its rear end, 0.55 m behind the elevation axis, a stand-off and a cross boom of 1.3 m (aluminium tube 35x2; metal is acceptable there, it is behind the reflectors);
3. one antenna at each end, 0.6 m from the axis, pointing forwards: they pass on both sides of the mount and **their centre of gravity comes back on the elevation axis. No counterweight.** Fine balance: slide the profile in the saddle and one antenna on the boom;
4. 70 cm antenna on the side that is low at elevation 0, 2 m antenna on the high side.

| Pair | Antennas | On the saddle, all included | Rear end | Notes |
|---|---|---|---|---|
| **M2 LEO-Pack** 2MCP8A + 436CP16 | 1.81 + 1.81 kg, booms 1.63 and 1.67 m, 0.046 + 0.037 m2 (S3, S4), 723.99 USD (S6) | 6.4 kg [C, profile and tubes estimated] | -0.55 m | circular, rear mount, "survival 100 mph" |
| **WiMo X-Quad** 2 m + 70 cm | 2.59 kg [S] + 1.59 kg (S7), 1.46 and 1.27 to 1.47 m, wind area not given | 6.8 kg | -0.49 m | dual polarisation, 47 and 36 deg [S, S7]. May accept a metal tube at its centre: then a plain cross boom on the saddle, no profile (to check with WiMo) |
| **Diamond** A144S5 + A430S10 | 0.81 kg, 0.95 m (S8) + 0.64 kg, 1.09 m [S] | 3.8 kg | -0.25 m | cheap and light, linear |

Another real product, over the 5 kg of the brief if its 7.8 kg [S] are net: Antennas-Amplifiers LEO kit, 693.84 EUR with tax (S9).

**Clearances** (M2 pair, elevation 0 to 90, `wind.py`):

| Between | Clearance | Condition |
|---|---|---|
| 70 cm elements and a 50 mm mast | 38 mm | antenna booms 0.24 m from the azimuth axis, elements "+" |
| same | 68 mm (the profile is then the nearest) | 0.28 m with elements "+", **or 0.24 m with elements turned 45 deg ("x"): chosen** |
| same | **contact** | under 0.20 m with "+": the lower elements sweep through the mast |
| Profile and box, handle, finder shoe | 37, 48, 58 mm | |
| **Profile and what is under the mount** | **19 mm** | only if clamp, top plate, skirt and cable loop stay **inside a radius of 75 mm**, down to 0.55 m below the axis |
| Beyond 90 deg | contact with the mast at 118 deg ("x") or 134 deg ("+") | a flip needs the antennas 0.45 to 0.60 m away: too much torque |
| Below the horizon | free to -90 deg | a DEC axis that slips backwards does not hit the mast |

- Lowest point: 0.8 m under the elevation axis. A mast of 1 m is just enough, 1.5 to 2 m is comfortable. No guy wire and no tripod in the first 0.8 m.
- **Coax:** along the cross boom, along the profile, loop at the saddle (90 deg), fixed on the box, then the loop of paragraph 2. M2 asks for a coax loop behind the boom, at least 12 inches beyond the element tips (S3): it fits, the cross boom is behind.
- Near field: the mount and the profile are 0.3 wavelength from the 2 m antenna. Effect on the pattern not known.

**On the mast.** Loads at the clamp under C18, 25 m/s: 112 to 116 N sideways, 19 N.m from the wind, 12 to 14 N.m from the offset weight, 16 to 19 N.m of torsion. **Size the interface for 50 N.m in bending and 40 N.m in torsion** (the motor at rest can hold about 40).

| Part | What | Known |
|---|---|---|
| Mast | galvanised tube 48.3x3.2 (or 50 mm) | 2 m free: 301 N.m at the foot, 63 MPa, 0.7 deg of tilt. 3 m: 469 N.m, 98 MPa, 1.6 deg [C]. Aluminium 50x2: from 35.50 EUR [S] |
| Head | bought handrail flange "131" for 48.3 mm tube, turned over on the top: galvanised cast iron, 0.85 kg, 4 holes, stainless grub screws | 5.22 GBP with tax (S10). About 108 x 85 mm [S]: inside the 75 mm radius. **Hole pattern not found: measure one before drilling.** Suppliers do not recommend it as a base for guard rails |
| Plate | one machined plate 6061 (WX part), inside a radius of 75 mm | between the 131 flange and a Vixen clamp |
| Clamp | bought Vixen clamp of 80 mm | 59 to 71 USD [S]: heavy for the budget. Other way: screw the plate directly into A11, which has 4 free M5 at +-11.69, +-6.75 mm beside the 4 used by C18 [3D] |

**To astronomy:** remove the profile, open the Vixen clamp, put the mount on the tilting base. The sealing is not touched. Then `:SXEM,1#` and a restart.

## 4. Wind

Model: each boom and element is a cylinder (Cd 1.2, profile 2.0), force across its axis, air 1.25 kg/m3, all wind directions, +-10 deg of slope; "gust on one side" = the parts that help get only half the pressure. Areas come out 30 to 48 % above the figures of M2, so the result is on the careful side.

| At 25 m/s | Azimuth N.m | Elevation N.m | Force N | Foot of a 2 m mast N.m (without its own wind) |
|---|---|---|---|---|
| M2, balanced | 16.5 | 11.2 | 112 | 243 |
| X-Quad, balanced | 19.4 | 13.3 | 116 | 250 |
| Diamond, balanced | 14.2 | 11.7 | 78 | 175 |
| M2, rear mount on the axis, no counterweight | **44.5** | **44.2 + 29.5 of weight** | 95 | 245 |

**In normal use** (8 m/s, 29 km/h) the balanced M2 pair asks 1.7 N.m on azimuth and 1.2 on elevation, about 6 % of the motor torque.

**Gravity on azimuth, alt-az: zero,** checked: the axis is vertical. The offset weight only tilts the bearing (12.5 N.m). A mast that leans by 2 deg gives 0.4 N.m.

| What resists | Value | M2 holds to | X-Quad holds to |
|---|---|---|---|
| Motor, moving at 2 deg/s, 12 V | 28.9 N.m [R, C] | 33 m/s (119 km/h) | 31 m/s (110 km/h) |
| Motor, stopped, 0.4 A | 39.6 N.m without friction [C] | 39 m/s | 36 m/s |
| RA brake, project limit / best | 20 / 26.2 N.m [R] | **28 / 32 m/s** (99 / 114 km/h) | **25 / 29 m/s** (91 / 105 km/h) |
| DEC, no power, low estimate | 7.0 N.m | 20 m/s in any position, **24 m/s (86 km/h) parked at 0 deg** | 16 m/s, 17 parked (1.3 N.m of unbalance counted) |
| DEC, no power, high estimate | 34 N.m | 44 m/s | 39 m/s |

- **DEC without power** = reducer driven backwards + detent torque of the motor x 350. Reducer, size 17, ratio 100: 2.8 to 3.3 N.m for open parts, 7.8 for some units, 29 for a closed hollow unit with seals (Hiwin, S11). The ZXK17 is not in any table. Detent: 0.012 to 0.015 N.m on similar NEMA 17 motors (S12), so 4.2 to 5.2 N.m at the axis. **One measure with a spring scale settles it: at 0.5 m, the low estimate is 14 N.**
- If DEC slips, the balanced antenna turns like a slow weathercock. It hits nothing between -90 and 118 deg, but **the elevation is lost** until a new home.
- **Other parts, all far from their limit:** tilt on the azimuth bearing 32 N.m for about 124 (analogy with Hiwin size 17 [R]); DEC bearing about 30; screws of the flange slip at about 97 N.m (12 screws, scaled from the 73 N.m of 9 in `notes.fr.md`); Vixen plate C18, 4 M5 at 4 N.m: opens at about 350 N.m [C].

**Parking position: elevation 0 to 30 deg,** any azimuth (12.9 N.m and 7.6 at 0 deg, against 16.5 and 11.1 at the zenith). **Not with the Park command:** it switches both motors off, so DEC keeps only its friction [SIM]. The right state is "stopped, motors on": still on after 400 s [SIM]. Cost: about 1 W of copper loss per motor [C], which also keeps the box a little warm. After a power cut the motors stay off until a command comes: the adapter must send `:Te#` then `:Td#` by itself. Tried: both motors come on and stay on. `:Te#` is refused as long as the date and time are not known (GPS or a program) [SIM].

## 5. Software

### What the firmware does in ALTAZM

| Point | Result |
|---|---|
| Compiles with `MOUNT_TYPE ALTAZM`; goto to az 90, el 30 | yes [SIM] |
| Change without a new flash: `:SXAC,0#`, `:SXEM,3#`, restart. Back: `:SXEM,1#` | both ways tried from the delivered GEM firmware [SIM]. With `:SXAC,0#` the axis settings come from the memory, not from `Config.h`: read them again |
| **Overhead limit is 80 deg by default** | send `:So90#` once (saved). The guard "87 deg for ALTAZM" in `Limits.command.cpp` compares radians with 87 and never acts [R, SIM] |
| Home position | az 0, el 0: antenna level, pointing north, then Home (Reset). A compass and a level are enough for a beam of 40 deg |
| Date and time | needed before any move (`LIMIT_STRICT ON`): GPS or a program |
| Flip | `MOUNT_ALTERNATE_ORIENTATION ON` exists for ALTAZM and compiles; not used here |
| Settings of `Config.h` with no effect in ALTAZM | PEC, meridian flip, pier side, `GOTO_OFFSET`, horizon avoidance. The Homing kit is written for the GEM home: not checked in ALTAZM |
| Native satellite functions, TLE | **none** in this source. `:SXTR` and `:SXTD` offset the tracking, but by 0.5 deg/s at most: too slow for the ISS |
| **Speed commands** `:RA` `:RE` (deg/s) with `:Mw` `:Me` `:Mn` `:Ms` | speed changes on the move, both axes together [SIM]. `w` = azimuth increases. A lost link stops the axis after 60 deg at most (`GUIDE_ANGLE_LIMIT`) |

### Which chain

**Gpredict, SatDump, Look4Sat and SatNOGS all speak to `rotctld` on TCP 4533:** `P az el` and `p` in the sources of Gpredict (S13) and SatDump (S14), a text with `$AZ $EL` that the user writes in Look4Sat (S15). OnStepX does not know this protocol. Two ways to join them:

| Way | On paper | Result on the simulated mount, ISS |
|---|---|---|
| **A. Hamlib, "Meade" backend** (model 1801), serial or TCP `192.168.0.1:9998` | Sends `:GVP#`, `:AL#:So00#:Sh90#`, `:D#`, `:Sz DDD*MM#:Sa+DD*MM#:MA#`, `:GZ#:GA#`, `:Q#` (S16). OnStepX answers all that is needed: "110" for a goto, `:GZ :GA` in the right form. `:AL`, `:So00`, `:Sh90` are refused without harm | It moves by gotos, with 1.5 s of settling each time. **Hamlib 4.5.5, 4.6.5, 4.7.0 and master would do worse, by reading their source:** `iofunc.c` returns a time-out when the answer has no line end, so `:D#` never says "moving", and OnStepX **stops** a goto when a second one comes. Largest error if `:D#` is understood: 7 deg (pass at 44 deg), 15 (64), 31 (81). With the time-out, my copy of this logic gives 9, 31 and 57 deg. To confirm with the real program |
| **B. Small adapter** `rotctld_onstep.py`, 97 lines, Python without library | Speaks rotctld on one side, speed commands on the other. From the positions received it predicts the straight way of the satellite and starts the zenith turn early, without TLE | **Mean 0.04 to 0.05 deg, worst 0.4 deg (44 and 64 deg). Worst 6, 10 and 15 deg for tops of 75, 81 and 88 deg.** Same figures as `passes.py`, by another way |
| C. INDI: Hamlib model 2001 to the INDI driver | possible, gotos only, same weakness | not tried |

- The adapter was also started as a program: `P 20 15`, `p`, `P 350 10`, `S` through TCP, on the simulated Wi-Fi port: right answers, right axes [SIM].
- **Still to write:** serial port, choice of the turn for +-270 deg (needs the direction of the pass: from a TLE, or a "next pass" command), start at boot, motors on after a power cut, wind stop by hand, packages, tests in `mount/firmware/tests`. About 300 to 500 lines in all [E]. It can run on the PC of the shack or on a small computer near the mount.
- **Even simpler for users, later:** the same logic in the firmware or in the Smart Web Server (a TCP port 4533 in the mount). Nothing to install, Look4Sat on a telephone works directly. Bigger work, not sized.
- Settings to give: Gpredict threshold 0.5 to 1 deg (its default is 5 deg [R in S13]), azimuth type "0 - 360", elevation 0 to 90.

## 6. What radio amateurs buy today

| Rotator | Price | Speed | Torque: turn / hold | For and against |
|---|---|---|---|---|
| **Yaesu G-5500DC** | 949 EUR with tax, "no longer available" (S17); 989.95 EUR [S]. Computer interface GS-232B: 569 EUR more (S17) | az 6.2, el 2.7 deg/s (S18) | az 59, el 137 N.m / 392 N.m (S18) | the reference; az 450 deg, el 180 deg, 1 m2 of antenna; not made for fine steps |
| **SPID RAS** | 1240 EUR with tax [S] | 4 to 8 deg/s (S19) | about 200 / 1580 N.m (S19, table in in-lb by my reading) | very strong, 19 kg |
| SPID BIG-RAS/HR | 2485 EUR [S] | **1.5 to 2.5 deg/s** (S19) | about 900 / 2700 N.m | shows that 2 deg/s is accepted by professionals |
| **SatNOGS v3** (to build) | 300 to 400 USD (S20) | 5 to 7 deg/s | about 30 N.m | open source, 5 kg, one side of the axis free on both ends |
| **AntRunner / Pro** | 325 to 375 USD [S] / 450 USD (S21) | not given | not given; Pro: 10 kg | 1 deg of play; Pro: "waterproof", Ethernet |
| **Discovery Drive** (KrakenRF, 2026) | 799 USD, plus shipping [S] | az 7.2, el 2.4 deg/s [S] | 12 N.m [S] | weatherproof, Wi-Fi, speaks rotctld itself [S] |
| **HEMY v2.0 + Weather kit** | 820 to 850 USD of parts [R] + 150 to 300 EUR | 2 deg/s | 29 / 20 to 26 on az, 7 to 34 on el (not measured) | see below |

**Strong points of HEMY:** two uses in one machine, telescope and antennas, which none of the others has; steps of 0.145 arcsec, no play to speak of, so it is ready for narrow beams (dishes, 1.2 and 2.4 GHz); USB, Wi-Fi and GPS inside, no separate control box; speed really continuous; open source, parts to order one by one.
**Limits, to say clearly:** more expensive than a SatNOGS; 2 to 5 times less turning torque than a Yaesu and 15 times less holding torque, so light and balanced antennas only; no elevation brake; +-180 deg today; the antennas sit on one side.
**A fair message:** "a telescope mount that also follows satellites, with light Yagis", not "a Yaesu replacement".

## 7. For the kit

1. **Everything under the mount inside a radius of 75 mm** from the azimuth axis, down to 0.55 m below the elevation axis: rain skirt, clamp, plate, plugs, cable loop.
2. **On the saddle side, no cover beyond X = -93.5 mm** (the profile starts there), and no cover in the way of the saddle from 0 to 90 deg.
3. **Cables: +-270 deg.** Nothing new through the azimuth axis; exits of the box downwards, close to the axis.
4. **The mount stays powered all year:** the motors on are the elevation brake. The supply must allow it, with a backup if possible. The heat helps against condensation.
5. A **"satellite" page** in the guide: `:SXAC,0#`, `:SXEM,3#`, restart, `:So90#`, limits +-270, level and north, Home, adapter.
6. **Antenna carrier (bar, profile, cross boom): a separate list, not in the price of the kit.** Bought tubes and profiles, only drilling. Prices not checked.
7. **Radio near the box:** 50 W at 0.6 m gives fields of tens of volts per metre [E]. Metal cover joined to the box, ferrites on USB, Ethernet and 12 V. To test early: a plastic hood does not shield.
8. First measures on a real v2.0, without antennas: DEC friction without power (N at 0.5 m), RA brake, then the ALTAZM mode with the adapter.

## 8. Not known

Friction of the ZXK17 without power; its bearing limits; hole pattern of the "131" flange; wind areas of the WiMo and Diamond antennas (calculated here); effect of the mount on the antenna pattern; ice on the antennas; real Hamlib and Gpredict with a real mount; Homing kit in ALTAZM; if each satellite of the table is really in service. Prices marked [S] were not opened: WiMo, Crowd Supply and Antennas-Amplifiers refused the reading (403).

## Files (folder `satellites`)

`passes.py`, `passes.txt`: passes. `wind.py`, `wind.txt`: balance, clearances, wind. `extras.py`, `extras.txt`: parking, mast, loop, speeds. `rotctld_onstep.py`: adapter, prototype. `fw_probe.py`, `fw_switch.py`, `fw_check.py`, `fw_pass.py`, `fw_*.txt`: firmware on the simulator (copy in `fw/`). `geom.py`, `geom.txt`, `a11.py`: measures in 3D. `web/`: documents read.

## Sources

S1 https://celestrak.org/NORAD/elements/gp.php?GROUP=amateur&FORMAT=csv · S2 https://status.amsat.org/ · S3 https://www.m2inc.com/content/PDF%20MANUALS/2MANTS/FGMAN2MCP8A.G.pdf · S4 https://www.m2inc.com/content/PDF%20MANUALS/70CMANTS/436CP16MAN04-W.pdf · S5 https://www.leradioscope.fr/images/antennes/fiche_technique_tonna_2x19_elts_croises.pdf · S6 https://www.m2inc.com/FGLEOPACK · S7 https://www.dxengineering.com/part/wimo-antenennen-und-electronik/18011/6919640 · S8 https://woo.gpscentral.ca/wp-content/uploads/Diamond_Antenna_A144_Instructions.pdf · S9 https://passion-radio.com/leo/leo-pack-cross-2374.html · S10 https://scaffolding-direct.co.uk/wall-flange-131d-48-3mm-.aspx · S11 https://s3.amazonaws.com/www.motionusa.com/hiwin/2025/Datorker-Strain-Wave-Gear-Catalog_2025.pdf (tables "Reversed Starting Torque") · S12 https://people.ece.cornell.edu/land/courses/ece4760/FinalProjects/f2017/kmv48_rp625/kmv48_rp625/kmv48_rp625/NEMA17steppermotor.pdf · S13 https://github.com/csete/gpredict/blob/master/src/gtk-rot-ctrl.c · S14 https://github.com/SatDump/SatDump/blob/master/src-core/common/tracking/rotator/rotcl_handler.cpp · S15 https://github.com/rt-bishop/Look4Sat (NetworkReporter.kt) · S16 https://github.com/Hamlib/Hamlib/blob/master/rotators/meade/meade.c and src/iofunc.c · S17 https://www.passion-radio.com/antenna-rotors/g5500dc-1434.html · S18 https://www.universal-radio.com/catalog/hamrot/0180spec.html · S19 https://salsa.oso.chalmers.se/Manual-BIG-RAS-HR-EN.pdf · S20 https://wiki.satnogs.org/SatNOGS_Rotator_v3 · S21 https://www.tindie.com/products/johnnywu/the-antrunner-pro-rotator
