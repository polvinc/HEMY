# Weather kit, study: geometry of the leaks

Nothing here is built or tested. Unless said otherwise, every dimension is **measured in the 3D model** (FreeCAD files of this branch, v2.0 as published). (C) = calculated, (R) = read in the repository, (P) = seen on a photo of the real mount, (W) = web, (E) = estimated.
Data for CAD: `dimensions.json`. Scripts: `export_shapes.py`, then `01` to `15` with `run.sh`. Pictures: `sec_*.png` (joints), `wall_depth.png` (free depth).

**Axes used.** RA = Z, foot at −Z. DEC = line X at y=0, z=70, saddle at −X. Connectors at +X. Home position. For the two rotating joints: r = radius from the axis, **a = distance outward from the outer face of the frame** (RA: a = −z; DEC: a = −54 − x).

## 1. In short

1. The box is a good base: 106 x 104 x 122 mm, flat faces, flush edges, nominal gaps of 0.0 mm, few parts, no fan. In alt-az use only **one** face looks up (A05); the connector face A06 is vertical in alt-az and looks down at the equatorial home position.
2. Both rotating joints have the **same cross-section**: one seal design does both. A smooth, whole cylinder of Ø64 x 7.1 mm turns 0.5 mm inside a Ø65 bore, with 8.5 mm between the frame and the saddle or flange.
3. What blocks an off-the-shelf V-ring is not the axial room, it is **the ten M3 heads at r = 34.15 to 39.85**, exactly where the lip should run. A flat ring that covers these heads solves the running face, the annular gap and the ten screw holes together. It goes on from outside: only the saddle and the flange come off, the reducers stay in place.
4. The worst openings are not the plate joints: they are the saddle (three holes and two sockets that lead to the hollow DEC shaft), the two slots of A03, the four openings of A06.
5. On the DEC face, **the knobs C20 limit any cover to 3.2 mm** (5.2 mm with SD-01). Nothing else does.

## 2. Inventory of the ways in

Severity: A = open hole or funnel, B = will leak in steady rain, C = seepage by capillarity.

| # | Where | Position and size | Behind it | Sev. |
|---|---|---|---|---|
| 1 | **Centre hole of saddle A09** (M3, drawn Ø2.5, through; open on the photos (P)) | y=4, z=70, from the groove floor x=−78.5 to −71.5 | Straight into the Ø19 hollow shaft (r=4 < 9.5), then the DEC pulley, belt, boards | **A** |
| 2 | **Sockets of the saddle board** PCB07 | side −Y, x −79 to −66, z 58 to 83. 189 mm² open in A09 + B01; about 127 mm² left with the board | Pocket, cable slot (floor x=−75.5), hollow shaft | **A** |
| 3 | Two M3 holes of cover B01, through to the groove | y=−29.5, z=63 and 78, x −87 to −67.5 | Pocket of PCB07. A screw is in each | B |
| 4 | **S06 holes in the groove floor**: 11 holes, 9 screws (R) → **2 stay open**, Ø3.0 to 3.2 in Ø6 | circle r=27 | Face between saddle and output ring | A |
| 5 | Cover B01 | dry plastic edge, 1 to 5 mm wide | Pocket of PCB07 | B |
| 6 | **DEC annular gap** (section 3) | Ø64 in Ø65, narrowest 0.85 mm | Face of the big reducer seal, then the frame/reducer seat | **A** in equatorial, B in alt-az |
| 7 | RA annular gap | the same, looks down | the same | C |
| 8 | Screws of the reducers S14/S15: 10 per axis | circle r=37, heads stand out 1.65 mm (2.15 for the two brake screws, washer under head (R)) | Nuts **inside the box**: each clear hole is a direct channel | B (DEC), C (RA) |
| 9 | **Two slots in A03** | 4.5 x 41 mm each, x=−20.75 and 18.75, z 56.5 to 97.5 | RA motor, DEC reducer. The viewfinder support C21 (optional) plugs them with 0.2 to 0.4 mm of play. **Without it: 369 mm² wide open** | **A** |
| 10 | Four Ø5 holes in A03 | around x=−1, z=77 | the same; open without C21 | A |
| 11 | **Openings of A06** | USB-C 9.5 x 3.8 (y −43, z 107.7); 3.5 mm jack Ø6 (−31, 106.9); 12 V 9.3 x 11.5 (−10.35, 103.85); switch 6 x 8.5 (−1, 105.15). Total 221 mm² | Main board, 1 to 2 mm behind | **A** if it looks up, B sideways |
| 12 | GPS window of A05 | 25.3 x 25.3, centre x −28.35, y −24.35. Cover B02 lies dry on it: only **1.85 mm of land** on the two X sides, 8.35 mm on the Y sides | GPS antenna, then the board | **A** |
| 13 | Wi-Fi hole of A05 | Ø6.5 at x −39, y 30, thin washer Ø9.1 | Cable, then DEC belt | B |
| 14 | Handle C14 | two holes Ø4 at x −12.5, y ±44, feet Ø12 | DEC reducer | B |
| 15 | Board spacers and GPS screws in A05 | 3 holes Ø3.2, 2 holes Ø3 | **the main board itself** | B |
| 16 | The 28 frame screws | A01 6, A02 6, A03 4, A04 4, A05 4, A06 4 | Corner cubes: threads through, crossing holes | C (B on A05) |
| 17 | Joints between plates | about 1270 mm in all, see below | Inside of the box | B on top, C elsewhere |
| 18 | Foot A11 | 8 holes Ø4.2 (M5), 4 without a screw; 2 holes Ø2.5; side window 13 x 17 mm for the jack at +Y | Hollow RA shaft, whose end is 0.5 mm above the floor. Opens downward: no rain, but humid air and insects | C |

### Joints between the plates

All nominal gaps are 0.0 mm: **there is no room for a flat gasket**, a gasket moves the plates. Land = length that water must cross. The 0.5 mm steps behind the lands are not a seal.

| Joint | Line seen outside | Length | Land | Which covers which |
|---|---|---|---|---|
| A05 / A03 and A04 | top face, y=±50, **looks straight up** | 2 x 100 | 3 mm down + 1 mm ledge | butt joint, laterals flush with the top |
| A05 / A02 | top face, x=−48, **looks up** | 100 | 3 down + 3 ledge (not at the cubes) | top plate sits on a step of A02 |
| A05 / A06 | front face, z=119 | 100 | 2 mm | **A05 covers A06**: good, but no drip edge |
| A06 / A03 and A04 | front face, y=±50 | 2 x 114 | 2 + 1 | laterals cover the edges of A06 |
| A06 / A01 | front face, z=5 | 100 | 2 + 4 | A06 stands on a step of A01: water can rest there |
| A02 / A03 and A04 | saddle face, y=±50 | 2 x 120 | 6 + 1 | laterals cover the edges |
| A02 / A01 | underneath, x=−48 | 100 | 7 + 3 | A02 hangs over A01: the best joint of the box |
| A01 / A03 and A04 | underneath, y=±50 | 2 x 100 | 5 + 1 | laterals cover the edges |

- The outside edges are flush (z=122, x=−54, x=52): a tape or a cap can bridge every seam. Free strip between a seam and the nearest screw head: 2.2 mm (M4 heads of A05).
- A cap over A05 with a skirt meets the lateral heads at z = 116.8 (M4) and 118.85 (M3): skirt of 3 mm at most against the plates, or a skirt set off by more than 2.2 mm that also covers these heads.
- Room for sealing washers: OD 12 on A05 and A06, but **OD 8 on the four lower screws of A02** (a chamfer starts 4 mm from their axis). The top plate screws have only 2 mm (M3) and 3 mm (M4) of thread in the cubes (R): a washer there needs a longer screw.
- Do not put soft gaskets under A03 and A04, nor between the output ring and the saddle: these joints carry load. Without the laterals, the force on the frame screws is about 11 times higher (R, assembly.md).
- A04 is a plain plate with only its four screws. It cannot replace A03: the hole pattern is not symmetrical (11 mm from the bottom, 9 mm from the top). A plain A03 is a new, simple part.

## 3. The two rotating joints

Same section for RA and DEC. See `sec_ra_0.png` and `sec_dec_180.png`.

| Element | r (mm) | a (mm) | Moves with |
|---|---|---|---|
| Frame lip (A01, A02), bore Ø65 | 32.5 outward | −4 to **0** | frame |
| Frame seat Ø80.5 for the reducer body Ø80 | 40.25 | −9 to −4 | frame. Metal contact r 32.5–40, 888 mm², crossed by 10 clear holes |
| **Output ring, cylinder Ø64**, whole, no hole | **32.0** | **0.7 to 7.8** (0.7 mm chamfers) | output |
| Face of the output ring | 22.5 to 31.3 | **8.5** | output |
| Inner ring | 30.0 | −3 to 0 | output |
| Hub Ø45 | 22.5 | 8.5 to 17 | output |
| Hollow shaft, bore Ø19 (Ø19.5 further in) | 9.5 | **−39.5 to 17** | wave generator, 100 times faster |
| M3 heads, ten | **34.15 to 39.85** | 1.65 (RA: 2.15 at 30° and 60°) | frame |
| M4 heads, RA | from **46.1** (about 45.4 with a washer of OD 9 (E)) | 2.2 (3.0 with the washer) | frame |
| M4 heads, DEC | from **57.7** | 2.2 | frame |

**Seals of the reducer.** The model has three lip seals. The names look like sizes: `G25355` twice (25x35x5) on the hollow shaft, at both ends, and `G59685` (59x68x5) between the inner ring and the body, at r 29.5–34, 4.5 to 9.5 mm behind the frame face.
- Confirmed on a photo (P, STEP02-02): a brown seal marked "SC 25 35 5" on the output side.
- **Not confirmed:** the big seal. On the photos only a black gap is visible (P, STEP10-03, STEP11-02). No data sheet and no IP rating of the ZXK17-100 was found (W).
- If it is there, water that enters the gap lands on this seal and in the cup between lip and ring: about 2.5 cm³ if the axis pointed up (C). In equatorial use the DEC joint looks up at 30 to 60°: standing water, then ice, against the bearing. **The kit must stop the water before the gap, not count on this seal.**

### Room for a seal

| | RA, flange A11 | RA, PW-01 | DEC, saddle A09 | DEC, SD-01 |
|---|---|---|---|---|
| First obstacle, r 32–40 | a = 8.5: bump to r 35.9, over 50° only (58–108°); elsewhere the flange is Ø64 too | a = 8.5; ears to r 54.9 from a = 9.0, over about 100° (97–198°) | a = 8.5 (cone to 11.5 at r = 35); flat at 8.5 where cover B01 is | a = 8.5 to r = 32.5, then 9.5 |
| r 40 to 54 | free to a = 27.5 (Vixen plate, r ≤ 43) | 9.0 | 8.5 (B01), else 11.5 | 9.5 |
| r 54 to 66 | free | free beyond r = 55 | 11.5 | 9.5 |
| r 66 to 80 | free | free | **3.2: knobs** (they pass 1.0 to 1.3 mm from two M4 heads; the repository says 1.3) | **5.2: knobs** |
| Ring plate on the frame, largest OD | Ø90 | Ø90 | Ø100 (frame edges) | Ø100 |

So the same seal fits with A11, PW-01, A09 and SD-01 if it stays **within r < 45 and a < 8.5**.

| Solution | Fits? | What limits it |
|---|---|---|
| V-ring straight on the frame face | **No** | The heads. For shafts of 63 to 68 mm, type A: fitted width 7 ± 1, face needed from Ø67 to Ø79 (W, dealer data seen in a search result, to check with the maker). The free band is only r 32.5–34.15 |
| **V-ring on the Ø64, running on an added ring plate** | **Yes, tight** | Plate 2.5 mm thick with pockets for the heads: 6.0 mm left, the minimum of 7 ± 1. With countersunk screws and a plate of 1 mm: 7.5 mm left. Countersinking leaves about 2.3 mm of the 4 mm lip (E) |
| Felt ring, O-ring or X-ring used as a wiper, in a carrier fixed to the frame | **Yes, the most room** | Carrier ID 65, OD to Ø90, up to about 6.5 mm thick (2 mm of air to the saddle), groove open on the Ø64 |
| Standard rotary lip seal, 8 mm wide | No | 8.5 mm in all, minus the heads: 6.85. And Ø64 is not a common shaft size (not checked in catalogues) |
| Labyrinth: fixed collar, moving collar | Yes | Free ring for both: r 40 to 45 (RA), r 40 to 57 (DEC), 8.5 mm deep. Good first barrier in front of a V-ring or felt |

- The Ø64 and the frame faces look bead-blasted (P). A V-ring does not turn on its shaft, so this suits the Ø64. A lip that rubs on it would wear. An added plate can have a smooth face.
- Speed of the Ø64 at 2°/s: 0.0011 m/s (C). No heat, and slow enough for any seal; friction torque is for the drive study.
- The ring plate, bedded in sealant, also closes the ten screw holes and the annular seat (rows 6, 7, 8).
- Fitting: take off the saddle (9 screws) or the flange (12 screws). The V-ring goes over the Ø45 hub, then on the Ø64.
- Between ring and saddle or flange, the land outside the screw holes is only 2.6 mm wide (r 28.7–31.3): a thin bead of sealant, no gasket.

### Hollow shafts

| | DEC | RA |
|---|---|---|
| Outer end | 0.5 mm from the floor of the saddle recess | 0.5 mm from the floor of A11 |
| Inner end | x = −14.5, **open into the box**, above the pulley | z = 39.5, open into the box |
| What passes | USB and 12 V of the saddle board (option) | cable of PCB08 (option) |
| With the kits | SD-03 tube, bore Ø13 to 14, turns with the saddle | PW-02 tube, bore Ø13.2, fixed |
| Leak path | rows 1 and 2, or the drawer SD-05 (0.2 mm of play round 66 x 21 mm) | only from below |

The owner wants nothing more through the axis. **Without the saddle board, a plug in the Ø19 bore, pushed in from outside with the saddle off, closes rows 1 to 5 from the electronics in one go.** It turns with the shaft: it must stay below the end face (0.5 mm of air). With SD-01 the groove floor is closed except its 12 screw holes: rows 1 and 3 disappear.

## 4. Which face looks where (C)

Alt-az: A05 up, A01 down, the four others vertical, at every azimuth. The DEC joint is horizontal: water that runs down A02 falls on the top of the gap, from a strip only 19.5 mm high above it.

**The saddle turns.** With the antenna at the horizon, the socket side (−Y at home) looks straight up or straight down, depending on the way DEC turned. Choose the way that puts **the sockets down when the antenna is parked level**, and the pocket drains.

Equatorial, angle of the outside normal above the horizon (+ = looks up):

| Latitude | RA from home | A05 | A02 + DEC joint | A06 connectors | Laterals | A01 + RA joint |
|---|---|---|---|---|---|---|
| 30° | 0 | +30 | **+60** | −60 | 0 / 0 | −30 |
| 30° | ±90° | +30 | 0 | 0 | **+60** / −60 | −30 |
| 45° | 0 | +45 | **+45** | −45 | 0 / 0 | −45 |
| 45° | ±45° | +45 | +30 | −30 | +30 / −30 | −45 |
| 45° | ±90° | +45 | 0 | 0 | +45 / −45 | −45 |
| 45° | 105° (limit) | +45 | −10 | **+10** | +43 / −43 | −45 |
| 60° | 0 | +60 | +30 | −30 | 0 / 0 | −60 |

- **Park for equatorial rain: home in RA.** A06 looks down. A05, A02 and the DEC joint take the rain; the highest seam is A05/A02.
- At home, water runs on A05 toward A06, and on A02 toward A01. It then turns round the lower edge and can cling to the underside A01, downhill toward +X: **straight across the RA joint**. A drip edge on A01 near x = −48 is needed, more at 30° than at 60°.
- At RA ±90° a lateral plate becomes the roof: A03 must be as tight as the top.
- So the kit cannot count on a simple roof. Faces A05, A02, A03 and A04 must each stand rain; A06 only spray; A01 only clinging water.

## 5. Room outside

| Face | Free thickness for a cover fixed to the box | Limit |
|---|---|---|
| A05 (top) | no limit for x > −56 | handle to z = 156.3, Wi-Fi antenna 139.7, GPS cover 126.5, heads 124.2 |
| A03, A04 | no limit from the mount; heads 2.2, viewfinder support to y = −75 | tripod or mast: the body sweeps r = 75.0 round RA (80.8 with C21) |
| A06 | no limit | the same. Best place for a sealed connector box outside |
| A02 | **3.2 mm** at r 66–80 round DEC (whole outer part of the face), 8.5 at r < 54, 11.5 at r 54–66 | knobs C20, drawn Ø32.5; the guide asks for less than 28 mm (R), so 5.5 mm or more with those (C). With SD-01: 5.2 / 8.5 to 9.5 |
| A01 | see below | foot and base |

- **Swept by DEC** (A09): r = 67.8 for the saddle, 82.7 for the knobs, from x = −57.2 outward. SD-01: 75.6 and 86.2. A bar in the groove goes further, but only for x < −78.5 (Vixen) or −87 (Losmandy). An eave above the saddle can therefore reach x ≈ −76 if it stays more than 85 mm from the DEC axis (z > 155), 90 mm with SD-01.
- Without knobs (an antenna clamp of its own, for example), a cover on A02 could be 8.5 to 11.5 mm thick everywhere.
- **Skirt under A01.** It turns with the box, the foot does not.

| Foot | Depth of a skirt that follows the outline of the box | Why |
|---|---|---|
| A11 + Vixen plate | about 25 mm | top of the Vixen plate at 27.5; the clamp of your tripod head is not in the model |
| PW-01 | **about 7.5 mm** | ears to r = 54.9 at a = 9.0, wider than the box (52) |
| Polar Base Light + A11 | about 18 mm | nut H16 at a = 20.4, r > 51.6; cheeks at a = 26, r > 43.6. Model placed for PW-01 (23.4 and 29), less 3 mm for A11 (C). 35, 48 and 60° checked, azimuth 0 |

- On the −X side the skirt must not pass x = −55.5: the knobs sweep down to z = −13 (−16 with SD-01).
- All of it turning in RA: r = 117 (A09), 121 (SD-01), z from −13 to 153, without telescope or antenna.

## 6. Room inside

Inner volume 1024 cm³. Checked with 1 mm grid, then each place below again against the exact parts: 0.9 mm of air or more, but 0.5 mm to A01 for K1 and K3. Cables are drawn without slack: **check on a real mount.**

| Place | Position | Size | v2.0 | With kits |
|---|---|---|---|---|
| E1 behind A06, top right | x 39–49.5, y 5–46, z 75–112 | **41 x 37 x 10.5** | yes | **no**: fuse board PW-07 |
| E2 middle of the box | x −9–11, y 1–48, z 45–68 | 20 x 47 x 23, 21 cm³ | yes | no |
| E2k same area, kits | x −18–5, y 31–48, z 32–69 | 23 x 17 x 37, 14 cm³ | – | yes |
| E3 beside the DEC reducer | x −22 to −4 (−8 with kits), y −43 to −25, z 36–93 | 18 x 18 x 57, 18 cm³ | yes | yes (14 wide) |
| V1 vent behind A04 | x −5.5, z 47.5 | Ø33 x 19 deep | yes | Ø28 x 19 at x −9.5, z 43.5 |
| V2 behind A03 | x −11, z 47 | Ø22 x 24 deep | yes | yes |
| K1 connector on A06 | y 27.5, z 18.5 | Ø18 x 11 deep | yes | yes |
| K2 connector on A06 | y −29.5, z 42 | Ø17 x 15 deep | yes | yes |
| K3 connector on A06 | y −28.5, z 17.5 | Ø16 x 11 deep | yes | yes |

- **Ethernet module:** E1 on a plain v2.0. With the Power kit it does not fit there: put it outside, in a box on A06.
- **Desiccant:** E3 exists in both cases. Keep it in a cage: the DEC pulley and both belts are close.
- **Vent:** V1 or V2, on a vertical face in alt-az. At equatorial RA ±90° one of the two looks up: put a hood over it, or place the vent on A06 (K1), which never looks up more than 13°.
- **Connectors:** behind A06 the depth is 11 to 15 mm at the free places: short bulkhead types only, or an outside box, which also covers the four present openings. The sockets of the board are 1 to 2 mm behind the plate, so A06 cannot be thickened inward.

## 7. Consequences for the kit

1. One ring plate + V-ring (or a carrier with felt), same part twice, within r < 45 and a < 8.5. Print a trial carrier first: the 0.5 mm annular gap and the real heads must be measured on a mount.
2. Close the hollow shafts with plugs when no cable passes; screw + sealant in the centre hole of A09 and in the two empty S06 holes.
3. New plain A03, or a tight blanking plate on the slots. Remove C21 outdoors.
4. One cover for the top: caps the three upward seams, the GPS window, seven board and handle holes and four frame screws. The GPS and Wi-Fi need plastic there, not aluminium.
5. Box on the outside of A06 with glands or sockets that look down in alt-az.
6. Drip edge under A01, 7.5 mm deep at most if it must also suit PW-01.
7. On A02: sealant or tape on the seams and heads, not a thick cover, unless the knobs go.

## 8. Not known

- Whether the big seal of the reducer (G59685) is in the real part, its state after years outside, and the tightness of the inner grease.
- Real roughness and run-out of the Ø64, real gaps between plates, real size of the knobs (C20) and of the free ends of the cables.
- V-ring sizes come from a dealer, seen through a search result, not from a maker's table.
- Slack of the cables when the box is opened, and the clamp of the tripod head or mast under the Vixen plate.
- Tightness of any joint: nothing was tried with water.
