# Antenna carrier and mast head for HEMY v2.0 with the Weather kit

28 December 2026. **Nothing here is built or tested.** Not in the price of the kit: this is the second list. Units: mm, kg, N.m, EUR with tax.
How a figure is known: **[3D]** checked with solids in FreeCAD (`check.txt`), **[C]** calculated (`loads.py`, `loads.txt`), **[W]** page opened on 28.12.2026, **[X]** seen in a search extract only, **[R]** read in the repository, **[study]** satellites report, **[E]** estimated.
Frame: t = pointing direction, u = across (up at elevation 0). World at elevation 0: the antennas point to **-Y**. This side puts the sockets of the saddle **down** when parked, as the geometry study asks; elevation 90 is the drawn home position of the saddle.

## 1. The answer
**One carrier, two lengths of profile, all bought parts, no drilling** (the bar has its two holes for M6 [W]). The heads of its two M6x25 stay proud of the bar, on washers: they are also the stop screws that the assembly guide asks for.

```
saddle > Vixen bar 200 > slot-8 profile > pipe clamp DIN 3015 > cross tube 40x2 > two Yagis, 2 m on top, 70 cm below
```

| | Light pair, Diamond A144S5R + A430S10R2 | Better pair, WiMo X-Quad 2 m + 70 cm |
|---|---|---|
| Principle | **Cross tube on the elevation axis**, antennas held at their middle | **Cross boom behind**, antennas held behind the reflector, as WiMo wants with a metal tube |
| Why it works | Elements lie flat, at a right angle to the metal tube. Diamond's manual allows this mounting for horizontal polarisation [study] | The maker allows the middle of the boom only on a glass-fibre tube (manual [W]) |
| Profile | 40x80 slot 8, **200 long**, 80 outward | 40x40 slot 8, **600 long**, 100 forward, the rest backward |
| Cross tube | 1200, t = 0 | 1400, t = -446 |
| Antennas at u | +552 and -548 | +555 and -745 |
| On the saddle | **3.3 kg** | **6.2 kg** |
| Polarisation | Linear: a circular satellite costs 3 dB and there is some fading | Circular, with the two phase lines |

- **The change from the satellites report:** for light Yagis the long profile is not needed. For the X-Quad, M2 or any circular antenna it stays.
- **2 m antenna on the mount side of the tube, 70 cm on the outer side.** The first takes 76 off its lever arm; the second must pass beside the mast.
- With a glass-fibre tube 40x4 the X-Quads could be held by the middle, on the 200 profile. WiMo no longer sells its own [W] and I found no other price: not the first choice. M2 LEO-Pack: same carrier as the X-Quad, its clamps take 1.5 to 2 inch [study]; not drawn.

## 2. Balance
Centre of gravity on the elevation axis within 0.1 mm in t and u **on paper**, with the makers' masses (0.63 and 0.64; 2.3 and 1.6 kg [W]) and estimated ones for profile, clamps and the balance point of the X-Quads. The weight then loads only the azimuth bearing: 5.8 and 8.9 N.m of tilt [C], no torque on either motor.
**Real balance, 10 minutes:** saddle free or DEC off, coax fitted. Slide the profile in the saddle for t, the cross tube in its clamp for u. Test at elevation 0 and 90.

## 3. Clearances, elevation 0 to 90, all azimuths

| Between | Light | X-Quad |
|---|---|---|
| Hood of the specification: bar / screw heads of the bar | 18.5 / 14.4 | the same [3D] |
| Umbrella r 50 / mast head | 23.6 / 18.3 | the same [3D] |
| **Mast 48.3** | **28** (tip of the 70 cm reflector, elevation 46) [3D] | 52 (screw heads), 67 (elements) [3D] |
| Cable coil, r 75 at most | 25 | 18 [C] |
| Cables tied on the mast, r 35 at most | 15 | 52 [C] |
| Profile to saddle / jaws / knobs of 25 | 6.0 / 5.5 / 32 | the same [3D] |
| Lowest point under the elevation axis / radius swept | 0.81 / 1.01 m | 0.95 / 1.18 m [C] |

- Free from -90 deg up to 136 (light) or 121 (X-Quad) [C]: an elevation that slips without power touches nothing.
- The bar is 14 thick, the assembly guide asks for 15 or a sheet of paper that passes: the profile starts 1.0 outside the jaws, so it passes.
- No guy wire, tripod or box in the first 1.0 m under the elevation axis. The hood still lifts 175 off with the antennas in place at elevation 0: 58 or more to the 2 m elements [C].

## 4. Wind, 25 m/s (90 km/h), worst direction, gust on one side

| | Light | X-Quad |
|---|---|---|
| Azimuth, N.m | 17.4 | 14.4 |
| Elevation, N.m | 14.8 | 20.4 |
| Bending at the mast head / torsion | 21 / 17 | 27 / 14 |
| Holds, motors on (28.9 N.m [R], calculated, never measured) | 32 m/s | 30 m/s |
| Holds, no power: azimuth brake 20 N.m / elevation, low estimate 7 N.m | 27 / 17 m/s | 29 / 15 m/s |

[C], with the larger of two areas: the maker's (Diamond 0.10 and 0.07 m2; WiMo 74 and 48 N at 160 km/h [W]) or that of the drawn parts. So the makers' figures alone give 14.0 and 8.8 N.m for the X-Quad.

| Part | Load | Holds |
|---|---|---|
| Pipe clamp, tube turning in it | 1 (light), 32 N.m (X-Quad) | 1.9 kN x 20 mm = 38 in polypropylene, 7.3 kN = **146 in aluminium** (Hansa-Flex table [W], M6 at 8 and 12 N.m). **X-Quad: aluminium body** |
| Cross tube 40x2 / Vixen bar in the saddle, 33 N.m across it | 46 N.m / 0.9 kN per knob | 21 MPa, 2.8 of bending / M6 at 2 N.m: 1.7 kN |

## 5. Mast head
```
A11 > plate 100x100x8 (4 x M5x16) > wall flange "131" turned over (4 x M6x16 from below) > tube 48.3x3.2
```

**The plate is the only part to make:** aluminium 6082 or 5083, 100x100x8, corners sawn off at 61 from the centre. `mast_plate.step`. Hand tools and pillar drill:

| Holes (from the centre) | Size | For |
|---|---|---|
| (+-11.69, +-6.75), four | 5.5, countersunk 11 from **below** | M5x16 into the four free M5 of A11 [3D]. They come 8 out: under the limit of 9 of the guide |
| (+-31.5, +-31.5), four | tapped M6 | the flange, holes of 7 on a circle of 89 (sheet Q Clamp 131-4 [W]; I read size 4 as 48.3) |
| (0, +-10) and (0, +-20), four | tapped M5 | **the present Vixen plate C18, for astronomy** |

- **Two uses without touching the sealing:** the plate stays on the mount. Mast: four M6. Telescope: undo them, screw C18 under the plate with its own M5x12 at 4 N.m. C18 is then turned by 90 deg and the mount stands 8 higher: set the home position again. With the Homing kit: not checked.
- Largest radius 61.8, so inside 75 [3D]. Hood, collar and umbrella are not touched.
- **At 50 N.m of bending and 40 of torsion** [C]: joint on A11 starts to open at 128 N.m, friction holds 68 N.m, then the screws in shear (0.7 kN each); flange screws 250 N; set screw 900 kg of slip (shop page [W]), so about 210 N.m on the tube. Mast at the foot, 2 m free: 293 N.m, 61 MPa.
- The flange is made for handrails; its sheet advises against it as the foot of a guard rail, which loads it far more than this [E]. Drill a 2 deep dimple in the tube under the set screw. **Measure the flange before drilling the plate:** castings vary. Washers under it correct a mast that leans.
- **A Vixen clamp instead** (Starway DX, 37.90 [W]) is quicker, but it has one knob: 50 N.m asks 2.8 kN on it and a hand gives about 1.9 kN [C]. For calm days only. With PW-01 this plate does not fit; with SD-01 the carrier is not checked.

## 6. Cables, +-270 deg
1. **Coax:** from each antenna along the boom, then along the cross tube, to its clamp. Free loop of about 0.4 m, 60 radius or more, to a hook-and-loop strap low on the side wall of the hood: it takes the 90 deg of elevation. Then under the edge of the hood to the tail grid. X-Quad: leave the antenna **backwards**.
2. **At the tail grid** the coax joins the 12 V (and USB). All go down at r 70, on the socket side: they turn with the hood, so they never meet the profile.
3. **Coil round the mast:** 5 loose turns at r 58, 1.9 m, z -60 to -430. Over +-270 deg the radius goes from 50 to 68 [C]. Start with the azimuth in the middle of its range.
4. **Below z = -430:** tied flat on the mast, r 35 at most, down to 1.0 m, because the 70 cm elements pass there. N joints under this zone, then a thicker coax to the house.
5. Coax of 5 to 6 only (Hyperflex 5, 5.4). H07RN-F 2x1.5 is stiff: try it at -5 C. Drip loop before each plug. Earth the mast.

## 7. What to buy

| Item | Light | X-Quad | Page |
|---|---|---|---|
| 2 m antenna | A144S5R **53.94**, in stock | 18010 **232.00**, in stock | [W] moonrakeronline.com/eu/diamond-a144s5r-2m-5-element-yagi (duty paid); [W] wimo.com/en/x-quad |
| 70 cm antenna | A430S10R2 **53.49**, stock not shown | 18011 **229.00**, from 28.01.2027 | [W] same pages. K-PO: 69.95, 3 in stock [W] k-po.com/product/diamond-a430s10r2 |
| Phase lines 18047, 18049 | - | 63.00 + 63.00 | [W] wimo.com/en/18047, /18049 |
| Vixen bar 200x14, TSO-PS20 | 45.60 | 45.60 | [W] apm-telescopes.net/en/prismenschiene-vixen-eq5-level-l-200mm. Lunatico: 35.00, thickness not given [W] |
| Profile slot 8, cut | 6.50 | 10.20 | [W] motedis.es, 40x80L 26.97 and 40x40L 14.12 a metre before tax; 20 % added [C] |
| Four T-nuts M6 | 1.90 | 1.90 | [W] motedis.es, 0.40 before tax |
| Pipe clamp body, 40, size 5 | 3.10 (540-PP) | 17.20 (540-AL) | [W] stauff.fr 1130006051, 1130006048: 2.62 and 14.36 before tax. Shipping from 10: try a hydraulics shop |
| Tube 40x2, 1980 | 27.50 | 27.50 | [W] wimo.com/en/aluminum-tubes-40x2mm |
| Screws M6x25, M6x70, washers | 3 | 3 | [E] |
| **Carrier** | **88** | **105** | |
| Coax Hyperflex 5, 8 m, four plugs | 47.60 | 52.40 | [W] wimo.com/en/hyperflex-5 (from 2.43 a metre), 42002-155 (5.85), 42052-155 (8.25) |
| Flange 131, 48.3 | 17.30 | 17.30 | [X] RS 286-3601, Ireland. 5.22 GBP [W] scaffolding-direct.co.uk |
| Plate 100x100x8, screws | 13 | 13 | [E], no page found for one small piece |
| Tube 48.3x3.2 galvanised, 2.5 m | 41.48 | 41.48 | [W] tubeo.com, TG-48025, closed until 4 January |
| **Total** | **about 315** | **about 815** | |

Add 50 to 80 of shipping for five to seven shops [E]. Not counted: foot of the mast, earth, cable to the house, adapter for the software. **M2 LEO-Pack instead:** 723.99 USD [study], plus shipping and import tax.

## 8. Not known
- **Mast in the field of the 70 cm antenna.** Its boom passes 0.2 m from the mast. M2 asks for 0.3 m from any metal to the tips of a circular antenna: not reached here, nor in the satellites report. Effect not calculated. Moving only this antenna 0.24 m outward would do it, for about 4 to 6 N.m more on azimuth at 25 m/s [C].
- **Does the Diamond come with its mast clamp?** The shop gives a mast of 25 to 47, sells a support bracket apart, and says that horizontal use does not need this bracket [W]. Ask before ordering.
- Element positions: no maker gives them. Diamond: longest element, boom length and mass come from the shop and the manual (K-PO gives 2130 mm and 1100 g for the A430S10R2, against 1200 and 640 at Moonraker: weigh it); positions are the DK7ZB designs squeezed to these booms. X-Quad: length, height (730, 220) and mass are the maker's, positions from its photos. **Good for pictures and clearances, not to build an antenna.**
- Holes of the bar, flange casting, mass of the profiles, balance point of the X-Quads: measure on arrival. Ice; real torque of the motors; DEC friction without power.

## 9. Files
`antenna_el0.step` (light pair), `antenna_el0_xquad.step`, `mast.step` (plate, flange, screws, 1.5 m of tube), `mast_plate.step`. `params.py` dimensions, `build_antenna.py` solids, **`turn_antenna.py`** (`IN=antenna_el0.step EL=45 AZ=0 OUT=x.step fc.sh turn_antenna.py`): turns by **-EL** about X at z = 70; the saddle, drawn at home, turns by 90 - EL. `loads.py`, `check.py`, `limits.py` and their `.txt`. `web/`: four maker's sheets read (WiMo, Q Clamp, Stauff, Hansa-Flex) and a check view.
