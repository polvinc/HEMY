# Weather kit: check of the fit, round 3

28 December 2026. **Nothing of this kit is built or tested.** Units: mm, degrees.
**[M]** measured by me in FreeCAD on the published STEP of the complete v2.0 (byte for byte the one of the repository) and on the ten STEP files and the placed kit of 06:08. **[M2]** same measure by a second method without FreeCAD: meshes or point clouds, whole turn at once. **[C]** calculated. **[R]** read. **[E]** estimated.
a = distance outward from the frame face, r = radius. Bulge = the side of the foot A11 that holds the small 12 V inlet board.

## 1. Verdict

**No blocking problem. The kit fits v2.0, both axes turn free, and the saddle sits on its ring only.** All corrections of round 2 are drawn or written, and the three parts that changed most (strip WX-07, plug WX-05, carrier WX-02) fit.

**The parts are ready for a trial print after one change of 0.3 on WX-05 (A2).** What is left is mainly the order of assembly: three steps would stop a person at the bench, although the parts are right (A1, A3, A4).

The summary handed on with this task still describes round 1. The files are right, the summary is not:

| | Summary | Files [M, R] |
|---|---|---|
| Rod | 148 | **147, +0 / -1.5** |
| Thread in front | M5 insert, hole 6.4 | **plain M5 nut in a slot 8.4 wide** |
| V-ring | V-75A on 78.0, 0.40 from the heads | **V-80A on 79.0, 0.71 from the heads** |
| Carrier inside r 36 | a = 8.2 | **a = 7.9** |
| Drip strip | 94 long | **105.2 long** |

## 2. Round 2: what became of it

| | Now | |
|---|---|---|
| B1 collar, heads with washers (3.0 high) | sloping way written, 0.7 to the heads [M2] | works, but its rule names the wrong thing: **A1** |
| B2 screws checked every year | wax in the socket; notch 9.4 wide | solved, window of 1 deg for a bit of 8: **C1** |
| B3 nut slot | 8.4 wide; the nut turns by 5 to 8 deg, then stops [M] | solved |
| B4 holes of the viewfinder support | item 14 of the sealing list | solved, but see **A3** |
| B5 ledge printed over air | wall to break off in the STL: 0.5 thick, 0.2 under the ledge, 0.5 from the seat [M] | solved |
| B6 sealant near the ring | bead from r 34: 22 mm3 pushed away instead of 121 [M]; ring wiped, feeler | solved |
| C1 to C5 | roofed rod hole, rod length, DOWN, switch, V-80A | solved |

## 3. Measures

| What | Found | Needed | |
|---|---|---|---|
| Printed parts against all solids of v2.0, home | volume in common 0 for WX-01 to WX-08 [M] | 0 | ok |
| Kit against itself | 0, except inserts and O-ring, on purpose [M] | 0 | ok |
| **Saddle on the ring at a = 8.5** | 1033 mm2 of contact, nothing else touches the saddle [M] | ring only | ok |
| Carrier to saddle / ring / M3 heads | 0.60 / 0.31 / 0.55 [M] | free | ok |
| Carrier turned from its place | free to 12 deg each side, touches at 15 [M] | a mark: drawn | ok |
| **Saddle plug WX-05 to the clamped face of the ring** | **0.20**, over 125 mm2 [M] | 0.5 | **A2** |
| V-ring: seat / fitted width / running face | 79.0 (78 to 83) / 8.45 (7.8 to 10.2) / whole metal to r 50, 48.5 needed [M, R] | in the table | ok |
| V-ring: M3 heads / hood / saddle | 0.71 / 3.5 / 0.05 at the ribs, rubber only [M] | free | ok |
| DEC, whole turn: hood to saddle / clamps / plug | 2.5 / 8.45 / 2.7 [M, M2] | 1.5 | ok |
| **DEC, whole turn: knobs of 25** to hood / strip / M4 heads / rod | **1.8** / 3.7 / 4.8 / 6.4, also with the clamps opened by 10 [M, M2] | 1.5 | ok |
| Knobs of 26 / 27 / 28 to the hood | 1.3 / 0.8 / **0.3**; 28 touches when the hood is lifted [M, M2] | 1.5 | 25 is a real limit (D3) |
| RA, whole turn: collar to ring / foot / umbrella | 2.1 / 2.7 / 4.2 [M, M2] | 1.5 | ok |
| RA, whole turn: strip / grid / hood to umbrella | 6.3 / 6.5 / 7.6 [M, M2] | 1.5 | ok |
| RA, whole turn: Vixen plate / mast head | 19.9 / 20.0 at least; umbrella 3.5 above both [M, M2] | 1.5 | ok |
| Hood lifted 0 to 185, DEC every 15 deg | knobs 1.0, saddle 2.5, M4 heads 1.0 and 1.5, handle 0.4, Wi-Fi antenna 4.8, GPS cover 4.95 [M] | free | ok |
| Losmandy bar in the saddle, hood lifted | 27 [M] | free | ok |
| Antenna carriers of the antenna study | 14.4 turning, 13.6 with the hood lifted [M] | 1.5 | ok |
| Rod: bar / Wi-Fi antenna / GPS cover | 0.5 / 5.7 / 17.8 on the whole way in [M] | free | ok |
| Rod: free end in the blind hole | 1.7; 0.5 with 0.5 % of shrink and the EPDM pressed [C from M] | more than 0 | ok |
| Drip strip: plates A02, A03, A04 / hood / M4 heads | 0.3 / 1.6, also lifted / 1.4 [M] | 0.3 for sealant | ok |
| Dams of sealant no. 5, 2.0 high, to the hood | 1.2, also lifted [M] | free | ok |
| Everything 0.5 % smaller | front heads 0.78, side heads 1.22, knobs 2.0, carrier 0.15, umbrella 0.19 [M] | free | ok |
| **Collar on the sloping way, bulge toward a side plate** | 0.4 to 1.9 to the foot [M2] | free | ok |
| **Collar on the same way, bulge toward the saddle or the bottom plate** | **0.04: it hits** [M2] | free | **A1** |
| Umbrella halves, foot and Vixen plate in place | free, 0.35 at the end [M] | free | ok |
| FreeCAD file, STEP and STL of the ten parts | same solids, meshes closed; volumes within 0.15 %, WX-02 +5 % for its wall [M] | same | ok |
| PW-01 (D4), RA turn | all free but the umbrella; strip 1.8, collar 2.95, grid 3.0 [M2]. Collar goes in with 2 or more, when the boxes of PW-01 are on the other side [M2] | said | ok |

## 4. Problems

**Blocking: none.**

### Should be corrected before the guide, A2 before printing

**A1. The way in of the collar is tied to "RA at home". The home position does not say where the foot is.** The flange A11 goes on in four positions, a quarter of a turn apart (`mount/assembly.md`, step 17, point 2). The kit was drawn and measured with the bulge toward +Y. The guide itself asks for another position when the 12 V inlet is used. Least distance to the foot on the way written in step 9 [M2]:

| Bulge toward | +Y half | -Y half |
|---|---|---|
| +Y (3D model) | 0.4 to 1.0 | 1.9 |
| -Y | 1.9 | 0.4 to 1.0 |
| -X, saddle | **0.04, hits** | 0.05 to 0.2 |
| +X, bottom plate | 0.05 to 0.2 | **0.04, hits** |

*Correction, step 9:* "Turn RA until **the bulge of the foot looks at a side plate**, never at the saddle or the bottom plate. First the half on the other side (1.9 free), then the half on the side of the bulge (0.4 to 1.0), or turn RA by half a turn for it (1.9)." Delete "RA at home". Power is needed: without it the RA brake is closed.

**A2. The saddle plug stands 0.20 from the face that carries the telescope, and no step checks it.** Front face of WX-05 at a = 8.7, ring at 8.5, 125 mm2 face to face [M]. The carrier was given 0.60 for this same reason in round 1. Nothing hard sets the height of the plug: there is 0.3 of sealant behind it everywhere. A film left 0.5 thick, or a crumb, and the plug holds the saddle off the ring (D5). The dry trial is done with WX-05 *out*, and later the plug closes the only place where a feeler can go.
*Correction:* front face at **x = -63.0 (a = 9.0)** instead of -62.7, everything else unchanged. In `kit_weather.py`: a lower front face, not a pocket, because this face lies on the bed. Tried in 3D: one solid, 0.5 in front of the clamped face (0.4 beside the hub of the ring), 0.55 to the V-ring, which the two ribs of the saddle still hold at 8.5; counterbores 2.0 deep for heads of 1.65; bead no. 1 pressed to 1.1 instead of 0.8. *In the guide:* "plug screwed down: a steel rule laid across the back of the saddle must touch metal on both sides and show light over the plug". The metal stands at 8.5 on both sides at y -26 [M].

**A3. No step opens the housing, but three things must be done inside, and step 6 then closes it with sealant.**
- The cables of the board PCB07 go through the hollow DEC shaft to the main board (step 11, point 5 [R]). WX-06 fills this shaft: 18.6 in 19.0. The cables must be unplugged *inside* and drawn out first. If they stay plugged in, the USB socket of A06 does not work either (step 11, "one socket only" [R]).
- The clock cell ML1220 must come out (rule 2 of the kit).
- The inner nuts of the viewfinder support must come out (item 14).

After step 6, plate A03, the one the mount guide opens first, is held by a dam 113 long and by the end of the strip.
*Correction:* new step 1b: "**Open the housing: plate A03 first, then the tie of the motor cables, then the top plate (guide of the mount, step 16).** Unplug the cables of PCB07 and draw them out through the shaft. Take out the clock cell and the inner nuts of the viewfinder support. Coating and repairs of the boards now. Close it, turn both axes, check the 28 screws, test the USB socket of A06." And in the rules: "to open the housing later: cut the dam and the end of the strip with a thin blade, and lay them again."

**A4. The knobs come off in step 1 and never go back on.** Step 6 then says "turn DEC once by hand before the sealant sets". This turn is there to find a strip bonded upside down. Such a strip touches the knobs (0.0), but stays 5.8 from the saddle [M]: without knobs the test passes and shows nothing.
*Correction:* at the end of step 5: "**fit the two knobs of 25 at most, with their washers and springs**". Step 6: "turn DEC through a full turn, the knobs must pass 3.7 from the strip".

### Minor

**C1. Two hidden screws: the angles "57 and 123 deg from home" are true only for the foot as in the model.** With the bulge toward -Y they become -123 and -57; for the two other positions, -33 and 33, or 147 and 213 [C]. The window is 1.0 deg for a bit of 8, 3.5 for one of 6 [M]. *Correction:* "turn RA with the buttons until the screw stands in the middle of the notch, then switch off". If the notch is drawn again: 11 wide gives 3 deg for a bit of 8 (tried in 3D, one solid; effect on the rain not checked).

**C2. The umbrella closes the 12 V inlet of the foot (PCB08), and no text says so.** A straight plug of 10 cuts 980 mm3 of WX-04a [M]. The text of WX-04a calls it "3.5 mm jack": it is a 5.5 x 2.1 DC socket (DC-005 in the model). *Correction:* "side of the 12 V inlet of the foot", and one line in the guide: "the inlet of the foot cannot be used with this kit: feed the mount by the jack of A06, never by both".

**C3. Two DEC positions that help a hand.** Hood on or off: 1.0 to the knobs at most positions, **11 with the knobs down** (DEC 270) [M]. Dams no. 5: about 40 % of each lies behind the saddle at most positions, **none at DEC 90** [M], nor at 270 by symmetry. *Correction:* add both to steps 6 and 12.

**C4. The summary of round 1 is still the one handed on** (section 1). *Correction:* write the guide and the order list from `kit_weather.py`, not from the summary.

## 5. Order of assembly, checked in 3D

1. Telescope, saddle, viewfinder support, knobs off. **Housing open: A3.** Close it. Ten M3 of the DEC reducer, 28 screws.
2. Dry trial: carrier, "USB SIDE" toward the USB socket of the saddle, saddle on, feeler of 0.05. Mark ring and saddle.
3. Break off the wall under the ledge of the carrier. Three gauges, carrier in sealant, ring wiped bare, 24 h. The gauges come out straight; the least distance is 0.19, to an M4 head, at 225 deg [M].
4. V-ring over the shoulder, **lip toward the frame**.
5. WX-06. WX-05 with the M3x10 **button** heads: a socket head, 3.0 high, touches the ring [M]. Rule across the back (A2). Saddle, nine screws, bead 1. **Knobs (A4).**
6. Strip, DOWN on the side of the lip. Full turn of DEC. Dams with DEC at 90 or 270.
7. Collar with the bulge toward a side plate (A1), rings 8, bead 10, umbrella.
8. Hood standing on its roof: drop the M5 nut into its slot, flats against the walls, sealant beside it.
9. Plugs in (USB 17.2 at most [M]), switch ON, hood from above, press, rod from the back: 148 free behind, 8 mm spanner, 10 of free height round the nut [M].
10. Tail grid: cables tied first, then two M3x8 from below. A tool of 8 passes 25 from the mast head [M].

To open: grid, rod, hood straight up by 185, knobs down. **No DEC move with the grid off:** a swing of 0.5 deg about the bar leaves 0.8 to the knobs [M].

**Wrong way round possible:** strip (marked), carrier (marked), V-ring. Not the collar halves, the umbrella (it cuts 550 mm3 or more of the foot at any other place [M]), WX-05 or WX-08.

## 6. Printing

| Point | Judgement |
|---|---|
| Bed | WX-01: 142.4 x 116.2 x 168.4, 163 x 137 with a brim of 10. Fits the Ultimaker 2, S7 and S8 |
| Supports | No island in any part [M]. None needed. WX-02 has its own wall in the STL: look in the preview of the slicer that this wall of 0.5 is there (nozzle of 0.4) |
| Bridges | Drip groove of WX-03: 2.0. Counterbores of WX-05: 6.3 round, closed layer. Top of the rod hole: 1.1 wide, now over 45 deg |
| New shape of WX-07 | Stands on its bonded face, 6.8 x 105, 12.3 high, no face beyond 46 deg but the letters. Good |
| Thin | Walls 2.0 and 2.4; 2.3 beside the nut, 2.6 under the rod hole, 2.8 round the M3 inserts, 2.9 in front of the blind hole. Under 0.8 only tips, and the skin of the spare slot on purpose |
| Holes against layers | Rod hole and nut slot pull on layers that lie along the rod: good direction. M3 inserts from below, across the layers: usual |
| Warping of WX-01 | Still the highest risk: roof of 157 cm2, 168 high. The clearances accept 0.5 % (0.84 in height, 0.71 in length). Closed printer, brim, slow cooling, a PLA trial first |
| Inserts M3 | 4.0 for 4.6 x 5.7: usual value [E], follow the maker |

## 7. Not checked

SD-01 and the Polar Base Light: designer's figures, not repeated. Strength, stiffness, force of the foam. Slicing and print time: no slicer here. The free width of the notch in rain (C1). Real knobs, handle, plugs, heads: to be measured on a mount. The way of the collar was tested with point clouds (error about 0.1). The eight M3x16 inside the two reducers, and one inner part, give a false distance of 0 in FreeCAD, with no volume in common; they are at r 31 or less.

## 8. Files

In `check-fit/r3/`: `k0.py`, `k.py` import of the present files; `s1` to `s12`, `n1` to `n4`, `rx.py`, `rz.py` as in round 2, on the new parts; new: `t1` to `t3` (foot, plug, nut, strip, dams), `t4` (hood lifted at each DEC position, back of the saddle), `t5`, `t7` (corrections tried), `t6` (what the saddle hides), `n7`, `n8` (collar and position of the foot), `n9` (collar with PW-01), `p1.txt` layers. Results in the `.txt` files.
