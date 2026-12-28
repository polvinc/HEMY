# Weather kit: critic's report, ranking and specification of the best kit

28 December 2026. **Nothing here is built or tested.** Units: mm, N, N.m, degrees, EUR.
How a figure is known: **[M]** measured by me in FreeCAD, partly on the published STEP of the whole mount and not on the BREPs of the geometry study (`a2.py`, `a3.py`, `a5.py`); **[C]** calculated by me (`calc.py`, `passes_check.py`); **[R]** read in the repository; **[W]** web page opened by me; **[study]** taken from a study or concept, not rechecked; **[X]** seen by a study only in a search extract; **[E]** estimated.
Axes: RA = Z, foot at -Z; DEC = X at z = 70, saddle at -X. a = distance outward from the frame face, r = radius.

## 1. Verdict

| Rank | Concept | Score /10 | In one line |
|---|---|---|---|
| **1** | **simple** (hood, one V-ring, grease) | **7.5** | Right idea in the right places. Its clearances are too small, and five details can hurt the mount or the seal |
| 2 | shell (bell, no rubbing seal) | 6 | Best analysis of the water paths. DEC joint not tight, ten prints, about 35 h of printing |
| 3 | sealed (new plates, beads) | 5.5 | Neatest look and least volume. Depends on 1.4 m of hand-laid beads; about 340 EUR delivered |

**Build "simple", with the clearances and 25 mm knobs of "shell", its umbrella under the RA joint, the drip strip of "sealed", and the ring + V-ring of "sealed" kept as an option on RA.** About 155 EUR of parts, about 190 delivered, 250 with Ethernet, for somebody who has a printer for ASA.

## 2. What I rechecked

| Dimension or claim | Result | Verdict |
|---|---|---|
| Output ring D64, bore D65, reducer seat D80.5 | 64.00, 65.0, 80.5 [M] | confirmed |
| Ring starts at a = 0 with a 0.7 chamfer, so it does not enter the bore | chamfer from r 31.3 at a = 0 to r 32 at a = 0.7 [M] | **shell is right.** "0.5 gap that holds grease" (seals, sealed, simple) is wrong: the gap is 0.85 on the slant, with a pocket behind |
| Frame face to saddle: 8.5 | 8.50 at r 31.5 to 32.5, then a cone to 11.5 at r 35 [M] | confirmed |
| Back of the saddle outside the cover B01 | **Two ribs of A09 itself stand at a = 8.5**, each side of the pocket, at every radius from 33 to 48.5 [M] | new: with A09, no V-ring can be wider than 8.5 all round, even without B01 |
| M3 heads | r 37, top at a = 1.65; at r 38.75 still 1.39, at r 39.0 1.20, at r 39.5 0.65 [M] | simple's V-ring body starts at a = 1.7: **only 0.3 of air** (it says 0.33) |
| V-75A: body 6.8, free 11.0, fitted 9.0 +/-1.2, smooth face from d+3 to d+18 | read in the Trelleborg table, page 152 of the PDF kept by "sealed" | confirmed. The lip clears the heads: the best idea of the three concepts |
| V-65A: body 5.5, free 9.0, fitted 7.0 +/-1.0 | same table | "sealed" at 6.2 is allowed; 0.7 is left between body and ring |
| M4 heads of frame B | r 61.5, 64.9, 73.6, top 2.20; **only 2.2 of flat between them and the corner seams** (heads to y 47.8, seam at 50) [M] | the 75 mm tape of "simple" cannot lie flat there |
| Hood of "simple" to these heads | **0.40** [M] | too tight for a 166 mm ASA print: 0.5 % of shrink is already 0.6 to 0.8 [C] |
| Hood of "simple" to knobs | 28: **1.3** (it says 1.5); 25: 2.8; 32.5 as drawn: contact [M] | use 25 |
| Drawn knobs to the M4 heads; roof of "sealed" to the drawn knobs | 1.30 and 1.50 [M] | confirmed |
| ISS passes a year, share too fast at 2 deg/s | 2097, 21.0 %, 23 s mean, 30 s max (steps of 2 s) [C, other code] | study says 2100, 20.8 %, 22 s: **confirmed**. SO-50 and AO-73 also within 2 points |
| Passes across due south | ISS 45 %, SO-50 17 %, AO-73 9 % [C] | study: 51, 22, 10 to 12 %. Same conclusion: +/-270 deg is needed |
| `AXIS1_LIMIT` allowed to +/-360, forced to +/-180 by the Power kit | `Validate.h` 188-192, `Config.h` 462-466 [R] | confirmed |
| Wi-Fi lost after a power cut | `WifiManager.cpp`: 8 tries of 1 s, then `stationEnabled = false` until the next restart. The reconnect task starts only after a first success [R] | confirmed, and serious |
| Hamlib Meade drops moves while `:D#` says "moving" | `meade.c` on GitHub [W] | confirmed by reading only |
| Prices: V-75A FKM 12.00; ASA 17.46; Goobay 66504 19.95; EAP110-Outdoor 59.95; DC pair 1.90 | pages opened today [W] | confirmed. The DC pair is marked "last items" with no current given; the Goobay page does not say which way its plug bends |

## 3. A drop of water, a year, and a frost, for each concept

### 3.1 sealed

| Test | What happens |
|---|---|
| Alt-az, rain | Good. The roof covers its joints; the connection box is closed |
| Equatorial, home | Good at DEC (V-ring + saddle). Water that clings under A01 is caught by the drip strip |
| **Equatorial, RA +/-90** | A lateral plate becomes the roof. Two seams of 120 mm are then held by **one bead and nothing behind it**. The concept says so itself |
| Humid air | Two open drains and a vent: it breathes. Correct |
| Frost | V-ring ice only: fine [study] |
| Sun | No shade. 52 to 58 C at the wall with 3.5 W [study]; more with both motors holding (4.9 W) |
| Friction | Two V-rings squeezed near their limit: the only concept that puts a rubbing seal on the axis that tracks the stars |
| Hobbyist | 11 h over 4 days, whole mount open, brake screws shortened, six CNC parts. A bead with a hole looks like a good one |
| Open again | Knife, clean, new bead, one day |
| Price | 250 + 40 to 60 shipping + 20 to 30 tax: **310 to 340, 370 to 400 with Ethernet**. Over the budget |

Keep: ring WX-05 with blind pockets and V-65A as the RA option; drip strip; drains; wax on S06; test T2 with a U tube.

### 3.2 shell

| Test | What happens |
|---|---|
| Alt-az, rain | Very good: its ray test gives 0 on sockets, top, slots and both gaps |
| Equatorial, home, tilt 30 | DEC looks up by 60 deg. No straight drop reaches the gap, but 1 to 2 % reach the chamber before the coaming. Splashes have an overlap of 2.0 and gaps of 2.0 to 3.5 to pass. Then only grease remains |
| RA joint | The best of the three: floor, sleeve and disc |
| Humid air | Breathes freely; warm |
| Frost | The turning cup can freeze to the curb: 1.4 to 8.5 N.m with mean ice [study]. It can start; not guaranteed |
| Sun | Best shade, but it keeps heat in: +16 K with both motors holding [study]; I find 12 to 16 [C] |
| Hobbyist | 10 prints, two parts bedded in sealant round a joint, floor in two halves with 10 screws from below at each opening |
| Price | 185 + 25 to 45: about 220, 280 with Ethernet. Fair |

Keep: the hood wall further out with 25 mm knobs, the RA umbrella, the plug in the pocket of the saddle, the cable comb, the warning on the 0.5 gap, the ray test.

### 3.3 simple

| Test | What happens |
|---|---|
| Alt-az, rain | Good. Water falls from the arch on the V-ring, runs round it and drops |
| Equatorial, home | Good at DEC: a V-ring is made for running water without pressure. The slot of the hood leaves the low 20 mm of frame B in the rain: water reaches its lower edge and clings under A01. A bead alone is a poor drip edge |
| Equatorial, RA +/-90 | Water runs behind the front wall of the hood, crosses the corner seam, and leaves by the open bottom. It passes in front of the seam, so a bead there is needed, but there is no pressure |
| **Rain at the foot side** | At 25 m/s the drops come at 39 to 45 deg from the RA axis for a tilt of 30, 54 to 60 for 45, 69 to 75 for 60 [C]. **They hit the grease of the RA joint directly.** With an umbrella of r 50, only directions beyond 78 deg get in [C]: nothing at 25 m/s |
| Humid air | Breathes. A little dew can drip from the cold roof on A05: its GPS cover and screws need a dab |
| Frost | V-ring lip 0.6 to 3.8 N.m [study]: fine. RA collar: 6 to 37 N.m if the grease is gone [study]. The umbrella removes most of the water |
| Sun | 51 C announced for 3.5 W. **With both motors holding, 56 C new white, about 62 C when the white has aged** [C, +/-30 %] |
| Friction | Only on DEC. The best answer for astronomy |
| Insects | The pocket behind A06 is an open hole of 25 x 109: wasps and spiders like such places [E]. A foam flap alone looks weak |
| Open again | 2 screws, 2 minutes. The best of the three |
| Price | 135 + 25 to 30. About half of it from search extracts. Real for somebody who can print ASA; **unknown** for the others |

**Five faults that must be corrected before any drawing:**

1. **Carrier and sealant at a = 8.5 can hold the saddle off the ring.** The nine S06 screws clamp the saddle on the ring at exactly a = 8.5. A carrier 0.1 too high, or a bead "at r 32", goes into the joint that carries the telescope. Stop the carrier at 8.2 and put the bead on the cone (r 33 to 35), never on the flat.
2. V-ring body 0.3 from the M3 heads.
3. Hood 0.4 from the M4 heads and knob at 1.3.
4. Tape over the corner seams: no room for it beside the heads.
5. The two hood screws go through the roof, the only face that always takes the rain, straight above A05.

## 4. Claims that are wrong or weak

| Claim | Where | Correction |
|---|---|---|
| "The 0.5 gap: 29 mm of capillary lift, fill it with grease" | seals, sealed, simple | The ring does not enter the bore [M]. Narrowest passage 0.85 on the slant. Grease does not stay there by itself: fill the whole pocket, and let a part hold it |
| "Leave the mount powered, motors off, 1.6 W" and "motors on are the elevation brake" | electronics against satellites | They exclude each other. For an antenna nobody touches, motors on wins: 4.9 W, about 50 kWh a year with the supply [C], and all heat figures must use 4.9 W |
| 51 C (simple), 48 C (electronics) in full sun | simple 5, electronics 7 | Both use 3.5 W. With 4.9 W: 56 to 62 C for the box in a hood [C]. The clock cell ML1220 (60 C [X]) is at its limit |
| "No new flash for alt-az" | satellites 5 | True for the mount type only. +/-270 deg, Wi-Fi retry and passwords all need a flash. Say "one flash, then no more" |
| Motor 28.9 N.m, holding 39.6 N.m | satellites 4 | Calculated, never measured, without friction for the second. Do not print a wind limit before a test. The wind side looks careful: the maker's areas give 7 to 13 N.m for the antennas alone [C], plus the cross boom, against 16.5 |
| DEC holds 7 to 34 N.m without power | satellites 4 | A factor of 5, and the 7 comes from other makers' reducers. It decides if elevation is lost in a power cut. One spring scale answers |
| V-ring friction 0.1 to 0.3 N.m | seals, simple | Extended from a curve that starts near 1 m/s. With a lip force of 10 to 30 N and mu 0.3 to 1: **0.13 to 1.3 N.m** [C]. No problem for the motor (28.9). For stars: on DEC only |
| "Small guide corrections do not make the lip slide" | seals | Plausible, rests on an estimated 0.1 mm of bending |
| FKM fits all winters | all | The shop gives -25 C [W], other sheets -20. The lip is stiff near -15. EPDM or chloroprene would be better, but no shop was found |
| IP65, 6 kV for the EAP110-Outdoor | electronics | Read on the maker's page, not on the shop page. Its Ethernet joins the access point: the last metre is Wi-Fi. Say it plainly to the owner |
| JLCCNC monthly offer, 2 to 7 USD | seals | Never tried; refuses parts that are too simple. Do not count on it |
| "Knobs of 25: 0.99 USD" | shell | US shop, search extract. I found no European price either. Two stainless M6x40 screws with a washer do the job |
| "Works with the Polar Base Light" | all | By dimensions only. The hood is new: check it as an assembly |
| Price of the kit | all | None includes the mast head, the antenna carrier, the mast, the earth wire. Without them no antenna turns. Give this second list early |

## 5. Specification of the recommended kit

**Principle.** The foot side (-Z) is the only one that never looks up. One hood open only there covers the box. DEC is sealed by one V-ring that runs outside the screw heads. RA is drained under an umbrella, with nothing that rubs. The mount is not drilled, and no gasket goes into a frame joint.

I drew trial solids with these dimensions (`trial_*.step`) and checked them against the parts of v2.0 (`a4.txt`).

| Ref | Part | Qty | Process, material | Dimensions | EUR |
|---|---|---|---|---|---|
| **WX-01** | **Hood** | 1 | FDM, white ASA, roof on the bed, 4 walls | Outside x -59.2 to 82.4, y +/-58.1, z -6 to 162.4 (141.6 x 116.2 x 168.4). Side, back and roof walls 2.4. Front wall 2.0 at a = 3.2 to 5.2. Arch r 49 round DEC, slot 98 wide down to the bottom, brow to a = 6.0. Rib over the front edge of A05. 28 free behind A06. Two screws in bosses 8 high outside, EPDM-backed washers | 17.5 the spool of 1 kg, all prints (about 0.32 kg [E]) |
| **WX-02** | **V-ring carrier with shoulder** | 1 | ASA, axis vertical | Bore 64.3, outside **78.0**, a = 2.2 to **8.2**. Shoulder behind the V-ring: r 36 to 41, a = 8.5 to 10.5, open over 80 deg at the pocket of the saddle | spool |
| WX-03 | RA collar, two halves | 1 | ASA | Outside 89, 6.5 high, bore 68 to 72, twelve pockets 6.8 x 2.5 on D74, drip groove | spool |
| **WX-04** | **RA umbrella, two halves** | 1 | ASA | Sleeve on A11, r 32.3 to 36.5 (39 over the jack window), a = 10 to 24; disc r 50, a = 10 to 12; two M3x16 | spool |
| WX-05 | Saddle plug, in place of B01 | 1 | ASA | Fills the pocket of PCB07 and closes its side opening, about 26 x 31.5 x 13; same two M3 screws; outer face at a = 8.5 or behind; drain 4 | spool |
| WX-06 | Plug of the hollow DEC shaft | 1 | ASA + O-ring | 18.6 x 10, one O-ring of 2.0 (about 15 x 2, groove to give 10 % of squeeze in 19.0), M3 hole to pull it out; 1 mm below the end of the shaft | spool + 1 |
| WX-07 | Drip strip | 1 | ASA | 94 x 5.6 x 12.7, hangs 6 below frame A, bonded on the chamfer of A02 (shape of WX-09 of "sealed") | spool |
| **WX-08** | **Tail grid** | 1 | ASA | 25.3 x 110.8 x 3 across the back pocket; slots 1.5 wide against insects; three cable slots with a clamp; two M3 into the hood | spool |
| WX-09 | Handle block | 1 | ASA | 31 x 24 x 11.6, half-round 8.3, two M4 nuts; height to be fitted to the real handle | spool |
| WX-10 | V-ring **V-75A, FKM** (Dichtomatik 67035345) | 1 | bought | 67 x 79 x 11 free, on 78.0, fitted width 8.5 (7.8 to 10.2 allowed) | 12.00 [W] |
| WX-11 | 25 mm star grip M6x40, or M6x40 A2 screws with washers | 2 | bought | head 25 at most | 5 [E] |
| - | MS polymer 290 mL | 1 | bought | -40 to +90 C | 11 [X] |
| - | Water-resistant grease that is safe for rubber | 1 | bought | 100 to 150 g; the sheet must name rubber or EPDM/FKM | 9 [W price; the page says nothing on rubber] |
| - | EPDM foam 40 x 3, adhesive | 1 | bought | rib strip, pads, over the slots of A03 | 10 [X] |
| - | Angled 5.5 x 2.1 lead + IP67 DC pair | 1 | bought | check 2 A at least | 6.4 [W, study] |
| - | Cable H07RN-F 2 x 1.5, 10 m | 1 | bought | 0.30 V of drop at 14.9 W [study] | 22 [X] |
| - | USB-C cable, plug bent **towards the flat side** (up/down) | 1 | bought | 3 m; the socket is flat along y, so the cable must leave along z | 20 [W], type to check |
| - | Coating spray | 1 | bought | acrylic | 14 [study] |
| - | Screws A2, inserts, EPDM washers, emery 400, O-ring, resistor of PCB05, ferrites, earth lug, syringe | 1 | bought | | 27 [E] |
| | **Total, home printer** | | | | **about 155** |
| | Shipping, 4 to 6 shops | | | | 30 to 40 [E] |
| Option E | Outdoor access point EAP110-Outdoor: Ethernet to the mast | 1 | bought | own 24 V injector | 59.95 [W] |
| Option R | RA V-ring: ring 65.5 / 84 x 2.3 in 6061 with ten blind pockets 6.8 x 1.8, V-65A FKM; foot off, washers of the two brake screws off. Replaces WX-03 | 1 | JLCCNC + bought | 6.2 left for the V-ring | about 50 with shipping [E] |

**Delivered: about 190 EUR; about 250 with Ethernet; 300 with both options.** Printing by a service: no price, a quote is needed (JLC3DP: ASA white, walls 1.6 advised, +/-0.3 or 0.4 %, **30 x 30 x 10 at least** [W], so the hood passes and the flat parts do not).

### Clearances of these trial solids [M]

| Between | Value |
|---|---|
| Hood to M4 heads of frame B / side plates | 1.0 / 1.5 |
| Hood to the saddle / knobs of 25 / knobs of 28, DEC turning by 15 deg steps | 2.5 / **1.8** / 0.3 |
| Hood lifted 5 to 175, saddle at 0, 90, 180, 270 | free |
| V-ring body to the M3 heads (a = 1.7 against 1.20 at r 39.0) | 0.5 |
| Carrier to frame B heads / to the saddle A09 | 0.55 / 0.30 |
| Umbrella to collar / drip strip / hood / Vixen plate | 3.5 / 4.3 / 7.0 / 3.5 |
| Umbrella on A11 | my simple sleeve cuts 50 mm3 into the jack side of A11: follow the real shape |
| Hood, swept in RA | r 100.8, less than the 117 of the saddle |

### Each leak

| # (geometry study) | Closed by |
|---|---|
| 1 centre hole of the saddle | M3 set screw with sealant, and plug WX-06 behind |
| 2, 3, 5 sockets, two M3 holes, cover B01 | WX-05 bedded in sealant, board PCB07 and harness out |
| 4 S06 holes | sealant in the two empty ones, wax or grease in the nine wells. Screws stay class 12.9 |
| 6 DEC gap | V-ring WX-10 on WX-02; grease in the pocket; saddle in front |
| 7 RA gap | looks down; umbrella WX-04, collar WX-03, grease. Option R if the test asks |
| 8 reducer screws | DEC: inside the dry zone of the V-ring. RA: pockets of WX-03, in sealant |
| 9, 10 slots and holes of A03 | under the hood; foam strip against insects; viewfinder support off |
| 11 sockets of A06 | under the hood, 100 above its lower edge; tail grid WX-08 |
| 12 to 15 top plate | under the hood; bead round the GPS cover, dabs on screws against dew |
| 16 frame screws | under the hood; six of A02: dab, renewed each year. No washer, no gasket |
| 17 seams | hood; bead of 4 x 1 at A02/A03 and A02/A04, with masking tape, **not** butyl tape; A02/A01: bead under the drip strip |
| 18 foot | window covered by the sleeve of WX-04; free holes stay open as drains |

### Protection, honestly

Designed for rain, frost, sun and damp air on a low garden mast. Good expected for satellites; good expected when tilted, now that the RA joint is behind an umbrella. Not tight: it drains and breathes. Not for jets, immersion, salt air, powder snow. No move in freezing rain. Before tests: "Designed for rain. Not built, not tested." After: "splash-tested at home by the method of IPX4", with the grams found.

## 6. What the CAD designer must check

1. Carrier never above a = 8.2 at r < 36: the saddle must sit on the ring and nowhere else.
2. Shoulder of the carrier open where the two ribs of A09 stand at 8.5 (140 to 220 deg from +Y towards +Z at DEC 0).
3. V-ring on 78.0: draw the real lip from a maker's drawing; body 0.5 from the heads. If it touches on a real mount: V-80A on 78.5 (body from r 39.25, face to r 48.3, same width).
4. A gauge of 2.2, in three tabs between the heads, to set the carrier.
5. Front wall 2.0 thick and 168 high: stiffness, print warp. Real clearance after 0.5 % of shrink.
6. Hood with drawn A11, PW-01, SD-01, Polar Base Light at 35, 48, 60 deg, and with a Vixen bar and a Losmandy bar in the groove.
7. Boss of the roof on the real handle; GPS cover, Wi-Fi antenna (z to 139.7) under the roof.
8. Room for the bent plugs: 28 mm. Measure the plugs first.
9. Umbrella halves on A11 with the jack side, fitted with the foot in place. Collar halves pass in 8.5 with heads of 2.15.
10. Cables: tail grid as near the axis as possible, +/-270 deg, inside r 75 under the mount.
11. Minimum of 1.5 round everything that is printed, except at the front wall (1.0).
12. Run the ray test of "shell" (`rays.py`) again on these parts, foot-side wind at 30 deg.

## 7. Unknown until measured on a real mount

| Measure | Tool | Decides |
|---|---|---|
| Frame to saddle face, 4 points, both axes (8.5) | caliper | V-ring width |
| Height and place of the M3 heads (1.65) | caliper | carrier diameter |
| Flatness and finish of frame B from r 40 to 49; bare or anodised | eye, straight edge | polish, or a thin glued ring |
| Knobs, height of the handle | caliper | hood |
| **Torque that turns DEC without power** | spring scale at 0.5 m | behaviour in a power cut |
| Friction with the V-ring | string and scale, before gluing | T1 |
| Box temperature, 4.9 W, summer sun | chip temperature on the web page | colour, hold current, clock cell |
| Real current, noise on 145 and 435 MHz, effect of the transmitter | ammeter, receiver | ferrites |
| Wi-Fi after a power cut | bench | firmware work |

## 8. Order of work

1. Measure the table above (one evening, only the saddle off).
2. Print WX-02, the gauge and WX-05: dry trial of the V-ring, friction test. **If the lip or the heads fail, change here, for 15 EUR.**
3. Print the hood in cheap PLA: clearances, both axes turning slowly by motor.
4. Firmware: alt-az, +/-270, Wi-Fi retry, passwords. Repairs of PCB05 and U11, coating.
5. ASA prints, gluing, 24 h of curing.
6. Shower, boards out, weighed paper: upright; 45 deg at home; 45 deg with the saddle at the side; from the foot side. 10 L/min, 5 min each. Pass: 0 g where the boards go.
7. Water at RA: fit option R. Water at DEC: look at the lip and the bead before anything else.
8. Hot box then cold shower. One frost night, spring scale on both axes.
9. One month outside, powered, no load, logger inside. Then guiding with and without the V-ring. Then brake test, dead weight, antennas in light wind.

## 9. Files

`a2.py`, `a3.py` (checks on the published STEP: unzip `mount/step/HEMY v2.0 mount complete.step.zip` into `step/` first), `a5.py`, `a4.txt`, `trial_*.step` (trial solids of section 5, simple shapes, not drawings to order from), `calc.py`, `passes_check.py`. Pages opened today: sealingtechnologies.eu (67035345), filament2print.com (3821), ldlc.com (PB00239159, PB00656288), audiophonics.fr (p-16616), bricodepot.fr (5032227006362), jlc3dp.com (ASA-Plastic), github.com/Hamlib (meade.c).
