# Weather kit, check of the protection, round 3

28 December 2026. I did not draw the kit. **Nothing here is built or tested.** Units: mm, mL, degrees C.
How a figure is known: **[3D]** measured on `kit_placed.step` of 06:08 and the corrected v2.0 set, **[C]** calculated, **[R]** read, **[X]** search extract, **[E]** estimated.
Axes: RA = Z, foot at -Z; DEC = X at z = 70, saddle at -X. a = distance outward from a frame face, r = radius. All amounts are for **10 mm/h of rain**. "Tilt" = angle of the RA axis above the horizon.

## 1. Verdict

**For satellites, RA axis upright, I find no water at the boards or at a reducer:** 0 in straight rain, running water and splashes, up to 25 m/s of wind. This needs the sealants of the list to be in place.

**For astronomy there is one blocking point, and I missed it in rounds 1 and 2.** The foot A11 has a slot for the optional board PCB08. It is open above the umbrella. At a tilt of 30 to 40, with the slot on the high side, the water of the umbrella runs into the closed foot, onto the end of the RA input shaft. A small printed plug closes it: 0 in my model.

A second point is worth correcting before the print: a leak at the washer of the rod would now drip on the top plate.

## 2. What became of round 2

| Point of round 2 | Now |
|---|---|
| 1 slot of WX-05 | Gone, channel filled. No way in is left but sealed joints. **Solved** |
| 2 strip and dams | Drawn over the full width; dams 2 high in the list. Side seams 0, low seams 0 in calm rain. **Solved** |
| 3 two M3 holes of the front rail | In the list. Worth it: without the dab **4 to 5 mL/h** run through them (12 in the worst direction) |
| 4 sealant 1 on the USB side | Described, with sizes. **Solved** |
| 5, 6 wax in the sockets, hold point 10 | Done |
| 8 old summary | Still handed on (V-75A, M5 insert, rod of 148). **The files are right, the summary is not** |

## 3. Straight rain [C]

New meshes of the kit, same volumes as the STEP files of the repository. 25 positions, eight DEC angles, 24 wind directions, then 720 for the narrow gaps and eight angles of the foot.

| Place | v2.0, worst case at 0 / 10 / 25 m/s | With the kit |
|---|---|---|
| Sockets of A06 | 1.9 / 6.0 / 13.9 mL/h | **0**. No cable and no foam at all: 0.08 at 25 m/s, one direction |
| Slots of A03 | 3.2 / 9.9 / 23.1 | **0**. Without foam 0.26 at 25 m/s |
| Top plate A05, whole | 81 / 218 / 466 | **0**, also without foam |
| DEC gap; face behind the V-ring | up to 44 and 69 % of the rays | **0; 0** |
| RA gap; end of the RA shaft | up to 24 %; 0 | **0; 0** |
| End of the DEC shaft | 0 / 0.2 / 0.4 | **0** |
| Mouth of the RA collar | 0 / 7.1 / 21.5 | 0 / 1.2 / 2.9 |
| Joint ring / foot | 30 %, 58 in the worst direction | 6 %, 58 in the worst direction |
| Side seams of A02 | 100 / 44 / 37 % | **0** with the dams; 1.4 / 4.4 / 5.4 % without |
| Two high screws of A02 | 100 % | **0** |
| Four low screws of A02 | 1.1 / 4.6 / 10.7 | the same: ring and wax no. 6 |
| Six screws under frame A | 0 / 4.3 / 12.7 | the same: ring and wax no. 8 |

Wind that rises by 10 deg: 0.06 mL/h at the sockets, RA at 135 only.

**Splashes, new in this round** [C; share and speed of the small drops are estimates]: from the mast plate, a plate of 200 x 200, the umbrella and the hood itself, with and without drag by the wind. Sockets, slots and top plate: 0.01 mL/h or less. Mouth of the collar: 0.6 at most, water that runs there afterwards included.

## 4. Running water, followed on the real shapes [C]

Largest of the two extremes, "clings to everything" and "falls from each edge", over 58 positions and up to eight DEC angles. v2.0: figures of round 2, its parts have not changed.

| Place | v2.0: calm / 10 m/s, mL/h | Kit |
|---|---|---|
| Sockets, back seams | 21 to 67 / 28 to 134 | **0 / 0** |
| Slots of A03; top plate; behind the V-ring | 17; 101; 34 / 41; 123; 44 | **0; 0; 0**, also at 25 m/s upright |
| Two high screws, front rib, tape no. 14, foam of the slots, all seams of A05 | not looked at | **0** |
| Side seams of A02 | wet | **0** |
| Low seams A01 / A03, A04 | 151 / 381 | **0 / 5** |
| Mouth of the RA joint | 76 / 97 | 0 / 6 |
| **Joint ring / foot, bead no. 10** | 69 / 89 | **24 / 35** tilted, 0 upright |
| **Inside of the foot** | not looked at | **up to 25 / 43 at tilt 30, 0 upright: problem 1** |

- **Roof, front wall, arch:** falls from the brow on the V-ring and the back edge of the saddle. Good.
- **Dams:** they need not be perfect. Only 1 high, they still keep the seams dry and up to 26 mL/h pass over them. Without any dam 67 mL/h run over the seams. In both cases sockets and slots stay at 0.
- **Back wall:** 10 to 35 mL/h run over the washer of the rod (problem 2).
- **Lower edges and strip:** the strip clears the umbrella at home. From RA 15 off home, 25 to 55 mL/h fall on the umbrella and run round the foot.
- **Tail grid, cables:** 0 in calm rain, 2 at 10 m/s. Water cannot climb to the sockets, 100 higher.
- **RA at 135 and 180, back wall toward the sky:** boards still at 0.

## 5. Pockets and ice [3D, C]

| Pocket | Keeps | Remark |
|---|---|---|
| **Closed foot A11** | **3 to 7 mL** tilted, slot on the high side; less than 2 on the low side; 1.7 upright | Problem 1. Up to 2.4 mL of it stand in the hollow RA shaft |
| Above the V-ring | 0.2 at some DEC angles | Lip only: 0.6 to 3.8 N.m, the motor has 28.9 [study] |
| Tail | 0 at home, 0.6 with RA turned | Far from the sockets |
| Behind the plug WX-05 | closed space, about 1.4 (designer's figure) | Only if a bead fails. **It has no way out**: minor point 3 |

**Ice that matters:** at the end of an input shaft only about 0.29 N.m is there. Round 2 found 0.3 to 2.0 N.m for a thin ring of ice at the DEC shaft. In the foot, ice would hold the RA shaft in the same way: the axis would not start. "No move in freezing rain" stays in the guide.

## 6. Air, heat, dew

- Openings toward the foot: 666 mm2 in the tail, 256 at each side, 34 in front [3D]. Nothing is closed that could suck: the box breathes through its sockets, which are dry. **It breathes without drinking.** The top is closed, so heat leaves through the walls only.
- Sun 950 W/m2, 35 C, still air, 4.9 W inside. Each rise +/-30 %. First figure: no help from saddle and foot; second: with help [C]:

| | Box wall | Roof |
|---|---|---|
| White, new | 52 / 42 | 54 |
| White, aged | 55 / 44 | 62 |
| Black | 65 / 48 | 84 |
| v2.0 without hood | 62 | - |

- **Clock cell ML1220 (60 C at most [X]):** the air inside is 5 to 10 K above the wall [E], so 47 to 65. Leaving it out, as the rules say, is the simplest answer. The time comes from the GPS.
- **ASA** softens at 88 to 103 [X]: safe in white, too close in black. The rule "white only" is needed.
- Dew under the roof from about 79 % humidity on the bare strips, 85 % on the foam, at 1.6 W. Beads 12 and 13 stay necessary.

## 7. Problems

### Blocking

**1. The slot of the foot A11 is open above the umbrella.** Picture: `foot_slot.png`. The photo of step 17 of the assembly guide shows the slot on the real part.
- The slot is open up to the face of the ring, z = -8.5. The umbrella starts at z = -10. **Two ways in [3D]:** a crescent 1.0 to 2.6 wide between the ring (r 32) and the outer wall of the slot (y 33), open on top; and the mouth of the slot, 9.5 wide, 1.5 above the umbrella, with a pocket up to 1.8 wide beside it.
- **Inflow in calm rain [C]:** tilt 30, up to 23 mL/h; tilt 35, 20; tilt 40, 11; tilt 45 and more, 0. At 10 m/s: 26 at tilt 30, 1 at 45, 0.2 at 60. Foot turned by 45 deg on its support: up to 25 and 43. Upright 0, also at 25 m/s.
- It depends on how the foot sits on its support. Of four positions a quarter of a turn apart, two take water: mouth of the slot toward the high side (up to 14), outer wall of the slot toward the high side (up to 23). The two others stay at 0. The position that the assembly guide asks for with PCB08, jack toward the bottom plate, is a dry one at home. Nothing in the kit tells the owner.
- It happens at some RA angles, also at home. At these rates the foot is full in about 15 minutes. It has no drain: the Vixen plate covers its holes. The water stands at the seal and in the hollow end of the RA input shaft.
- Points 10 and 11 of the list do not cover it: a bead "all round" has nothing to lie on across the slot, and the sleeve starts 1.5 too low.
- **Correction, tried in 3D and with the water:** a printed plug, **16.9 x 9.2 x 12.2**. In the axes of the foot: x -10.5 to 6.35, y 23.65 to 32.85, z -20.85 to -8.65, corner of 2.6 at (6.35, 32.85), blind hole 2.5 in the mouth face for an M3 puller. It goes in from the mouth, along x, umbrella off, in MS polymer: 0.15 to foot and ring, 0.5 to the umbrella. Then bead no. 10 all round, *across the top of the plug*. Result: 0 in calm rain; 0 at 10 m/s at tilt 30, less than 0.1 at 45. Solid: `r3/foot_plug_proposed.step`. It must fill the whole slot: my first trial, 2.4 shorter, let the same 24 mL/h in.
- **In the texts:** a line in the sealing list, before no. 10. In the assembly, step 1: "PCB08, if fitted, comes out: foot off, one screw M3x6". Today only a note in the JSON says so.

### Should fix

**2. A leak at the rod washer would drip on the top plate.** Also missed in round 2.
- The back boss is a level tunnel from the back wall to x = 44, with a floor at z = 140.6, 0.6 lower than the hole in the wall. Water that passes the washer cannot go back. With the mast 2.5 deg out of level, it runs to x = 44 and **falls on A05** for half of the azimuths [C]. A05 ends at x = 52, and its side seams are not in the list.
- One EPDM washer, tightened by hand on printed layers and undone at each opening, is the only barrier.
- **Correction, tried in 3D (one solid, no support, rod still at 0.3):** a last cut under the boss, **x 66 to 80, y -6.5 to 6.5, z 136 to 144**, edge at x = 66 broken by 1. The leak then falls 14 or more behind the box, on the tail grid: 0 on A05 in all positions tried, upright and tilted, RA -90 to 90. In the guide: a ring of grease under the washer each time.

### Minor

| # | Point | Correction |
|---|---|---|
| 3 | WX-05 no longer drains, and nobody can look behind it | Close the centre hole of the saddle with an **M3x5 set screw in sealant**, not with sealant alone. Once a year: screw out, a strip of paper in. It is also the leak test of beads 1 and 3 |
| 4 | The dabs on the two M3 holes are the only barrier there | A drop of MS polymer on the threads of the two M3x10 as well |
| 5 | Grease and sealant within 12 of each other behind the saddle | "Beads first, grease last, grease only inside r 20" |
| 6 | "Grease in the collar" has no amount | "Flush with the lower face, about 4 mL" [C] |
| 7 | No. 10 says "water runs 1 mm below it" | "Up to 35 mL/h run over it when the axis is tilted" |
| 8 | PW-01 (D4) | Without umbrella the RA joint takes as much rain as on v2.0: 7.5 mL/h at 10 m/s, 22 at 25, shade of the flange not counted. Say: "with PW-01, not for a mount left tilted in the rain" |
| 9 | Old summary | Take texts and orders from the files |

## 8. What may be written today

**"Designed for rain, frost and sun on a low mast in a garden. Not built, not tested."**

- **Satellites, RA upright:** good protection expected. Nothing found against it in this round.
- **Astronomy, tilted, left outside:** good in falling rain **once problem 1 is corrected**, fair in long wind-driven rain. The RA joint sheds water. It is not tight: it lives on its grease and on bead 10. Before the correction, do not announce it for tilts under 45.
- Not for jets, immersion, salt air or powder snow. No move in freezing rain. No IP figure, never "waterproof".
- The printed shape alone keeps rain off the boards. The reducers rest on hand-laid sealant. The shower test with weighed paper stays part of the kit; **put one paper in the foot**.

## 9. Limits of this check

- No mist, no film pushed by the wind. The gap behind the front wall is closed on top by the foam rib, so the wind has no way through there. Amounts compare designs; they are not forecasts.
- A drop is a point in the running-water model, on cells of 0.5. The inflow of problem 1 is therefore known to a factor of about 2; the openings are measured.
- Whether the V-ring seals on the bare frame, and how much a clamped seam or the rod washer lets through, only a test can say.
- The heat model has one temperature for the whole box. The hood has not changed since round 2 in a way that matters for it.
- The two corrections are trial solids, not native parts. I did not check the plug with a real A11: its corners and its anodising may ask for a file.

Files, in `check-rain/r3/`: `mesh_kit.py`, `rain.py`, `go.py`, `fine.py`, `noumb.py` (rays); `splash.py`; `film.py`, `w1.py`, `wsum.py`, `high.py`, `up25.py`, `lat.py`, `t1.py`, `t2.py` (running water); `foot.py`, `foot2.py`, `footpool.py`, `foot3d.py`, `plug3d.py` (problem 1); `rod.py`, `rod2.py`, `window3d.py` (problem 2); `pockets2.py`, `air.py`, `heat.py`; `picture.py`. Results in the `.txt` files of the same names, `rays.txt` and `film3.txt`.
