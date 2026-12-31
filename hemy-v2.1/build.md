[Home](../README.md) · [HEMY v2.1](README.md) · [Parts](parts.md) · [Buy](buy.md) · **Build** · [Wiring](wiring.md) · [Use](use.md) · *[En français](build.fr.md)*

# Build HEMY v2.1

34 short steps, each with its picture. Take your time: count a few evenings, and two nights of waiting.

**How to read the pictures.** <b>Blue</b>: the parts of this step. <b>Orange</b>: the screws. <b>Pale</b>: what is already there. An arrow shows where a part goes. A number is a line of the table under the picture.

*This order was checked on the 3D model. Nobody has followed it with real parts yet. Something does not fit? Stop, and [ask us](https://discord.gg/SYYkTSaXZt).*

## Before you start

- **Read all the steps once.**
- **Prepare every wire and every board on your table,** with the list of the [cables](wiring.md#the-cables). Nothing is soldered inside the mount.
- **Electronics:** solder and test the [power board](boards/power/README.md) and prepare the [ERB with its modules](boards/erb/README.md) on the table. The two [programs](../firmware/README.md#hemy-v21) go in before step 13: into the ERB by copying a file, into the Wi-Fi module with its adapter.
- **Boards of the saddle:** [their page](../upgrades/saddle/boards/README.md) was written for v2.0. On v2.1, JP1 of the USB board stays open.
- **Three traps:** the MT3608 gives 24.0 V only after you have turned its small screw, do it before the brake is connected; a home sensor in the socket `SERVO` of the ERB is destroyed; a motor plugged or unplugged with the 12 V on kills its driver.
- **Four screws S15:** screw a nut on, saw to 32 mm under the head, file the end, unscrew the nut: it cleans the thread.
- **Two nights:** the sealant rests after step 17, the silicone dries in step 29.
- **The 12 V stays unplugged,** except where a test asks for it.

**RA** is the axis that follows the sky, **DEC** the one that chooses the target. **Front** is the side of the saddle, **rear** the red plate, **foot** the flange below. The door **−Y** is beside the RA motor, the door **+Y** beside the brake. **Home** is the start position: saddle toward the pole, wires at rest.

<details>
<summary><b>Tools and consumables</b></summary>

| | |
|---|---|
| Keys | hex 1.5 (ball end), 2 (and a short one, 16 mm at most), 2.5 (and a long bit), 3, 4, 5; Torx T10 and T20, also as bits for the torque tools; spanners 4, 5, 5.5, 8, and one for the push button; Phillips and small flat screwdrivers |
| Torque | a screwdriver for 0.1 to 1 N·m, another tool for 1.5 to 4 N·m |
| Measure | caliper of 200 mm, multimeter, luggage scale 10 kg, card of 0.5 mm, the two printed gauges HM-06 |
| Wires | soldering iron, crimping tool for JST contacts, hot air, bench supply with a current limit |
| Hands | tweezers, pliers, M3 tap, fine file, metal saw, lamp, paint pen, toothpick; a strap wrench for the counterweight |
| Consumables | medium threadlocker, glue Loctite 401 (cyanoacrylate: one tiny drop on the outside of the nut, with a toothpick), sealant that does not set, neutral silicone, silicone grease, foam rod, varnish for boards, heat-shrink, braided sleeve, polyimide tape, aluminium tape, white and yellow tape, cable ties |

"By hand" in a step: no torque was calculated for this screw. Tighten it as for a small aluminium part, without force. **No threadlocker on plastic:** it can crack it.

</details>

## A. The RA axis

### 1. RA reducer: fit the large pulley

<img src="build/01.jpg" width="760" alt="Step 1: RA reducer: fit the large pulley">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | RA reducer | C06 | 1 |
| **2** | RA main pulley 70 teeth | A12 | 1 |
| **3** | Set screw M3x3 | S07 | 3 |

1. Take the three set screws out of the hollow shaft.
2. Put the three M3x3 in from inside, cone outward, tips just below the surface of the shaft.
3. Wide side toward the reducer, push the pulley down to its stop. Tighten the three screws a little at a time, one after the other: they also centre it. Never a printed pulley here: it would turn less true, and guiding would suffer.
4. Mark the pulley, the output ring and the body. Count the turns of the pulley for one exact turn of the ring: 100 or 101? Write it down. 101 is likely, by the author's notes: two values then change in step 28, see the [settings](../firmware/settings.md#options-of-your-mount).

*Screws: 3 × M3x3 set screw, cone point: by hand, evenly.*

*Tools: hex 1.5, ball end, caliper.*

**Check:** The teeth run true within 0.2 mm; aim for 0.1. Where the teeth stand out most, loosen that screw and tighten the two others. 0.2 mm adds about ±9 arcsec of slow error (calculated), which guiding corrects. On the other side, the hollow shaft stands 8.5 mm out of the output ring. More than 8.7: stop, ask us.

> [!WARNING]
> Never touch the four recessed screws of the output ring: they hold the reducer closed.

### 2. RA reducer on its plate SB-01

<img src="build/02.jpg" width="760" alt="Step 2: RA reducer on its plate SB-01">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | RA plate | SB-01 | 1 |
| **2** | Button head screw M3x30 | S14 | 7 |
| **3** | Washer M3 | S02 | 7 |
| **4** | Thin nut M3 | S10 | 7 |
| **5** | Screw M6x8 with its sealing washer, closes a drain hole |  | 2 |

1. Close the two drain holes from outside: an M6x8 in each, on its sealing washer.
2. Wipe the seat of the plate. Push the reducer in by hand: the seat centres it, and it must not rock. Its four body screws (pulley side) as in the picture.
3. Seven M3x30 from outside, washer and nut inside. The three tapped holes stay empty.
4. Only then, take two body screws out: beside the middle rear hole, and on the side -Y.

*Screws: 7 × M3x30 button head: 0.6 N·m, sealant under the head; 2 × M6x8 button head: by hand, until the rubber of the washer is pressed.*

*Tools: hex 2, hex 4, spanner 5.5.*

**Check:** The three empty holes: middle of the rear edge and the next two toward +Y. The motor support takes the place of the two body screws in step 7.

> [!WARNING]
> Never before the M3x30 are tight, and never more than these two: the body screws hold the reducer closed.

### 3. Brake: longer screws, sleeve and plug

<img src="build/03.jpg" width="760" alt="Step 3: Brake: longer screws, sleeve and plug">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | Brake SWB-003 | C15 | 1 |
| **2** | Socket head screw M2x10 | S04 | 3 |
| **3** | Cable of the brake (2 yellow wires, in-line plug) |  | 1 |

1. Open the brake: three Phillips screws, very tight. Keep it flat, the springs stay in their holes.
2. Replace the three captive M2 screws by M2x10. Close the brake.
3. Heat-shrink sleeve of 15 mm over both wires, right up to the brake. Very little heat.
4. Crimp the in-line plug: housing of 3 contacts, the middle one stays empty.

*Screws: 3 × M2x10 socket head.*

*Tools: Phillips screwdriver, hot air, crimping tool.*

**Check:** No chip and no glue in the slot of the disc.

### 4. Brake: shaft, pulley and upper support

<img src="build/04.jpg" width="760" alt="Step 4: Brake: shaft, pulley and upper support">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | Brake support, brake side | A07 | 1 |
| **2** | Washer M2 | S01 | 3 |
| **3** | Thin nut M2 | S09 | 3 |
| **4** | Ball bearing 625ZZ | C05 | 1 |
| **5** | Brake shaft Ø5x40 | C08 | 1 |
| **6** | Washer M5 | S03 | 2 |
| **7** | GT2 pulley 16 teeth | C01 | 1 |

1. Grind the flat of the shaft 0.5 mm deeper, for the square hub.
2. Bearing in the support, shaft through it. Pulley between its two washers, teeth away from the brake.
3. Hub on the long end, 1 mm from the support, set screw on the flat.
4. Brake over the hub, wires at the corner without a spacer. M2 washers and nuts.

*Screws: 1 × set screw of the hub: medium threadlocker; 3 × M2 thin nut: by hand.*

*Tools: file or grinder, caliper, spanner 4, hex 1.5.*

**Check:** Turn the shaft by hand: it resists, without power the brake is closed. The pulley stays loose on it until step 5.

### 5. Brake: lower support on the reducer

<img src="build/05.jpg" width="760" alt="Step 5: Brake: lower support on the reducer">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | Brake support, frame side | A07 | 1 |
| **2** | Socket head screw M3x10 | S05 | 3 |
| **3** | Spacer M3x19 | C12 | 3 |
| **4** | Ball bearing 625ZZ | C05 | 1 |
| **5** | Washer M3 | S02 | 2 |
| **6** | Screw M3x35 cut to 32 |  | 2 |

1. On the bench: three spacers on the support, screws from below. Bearing in its pocket.
2. Try the brake unit on it: the shaft ends just inside the support and turns freely. Tighten the pulley on the flat.
3. Set the support alone on the reducer. Two M3x35 cut to 32 mm, heads inside, go into the thread of SB-01.
4. From outside, fill the small hollow over each of the two tips with sealant.

*Screws: 3 × M3x10 socket head: by hand; 2 × set screw of the 16-tooth pulley, one on the flat: by hand, medium threadlocker; 2 × M3x35 cut to 32 mm: 0.8 N·m, medium threadlocker.*

*Tools: hex 2.5, hex 2, hex 1.5, spanner 5.*

**Check:** The tips stay 0.5 mm under the outside face of SB-01.

### 6. RA motor on its support, with its belt

<img src="build/06.jpg" width="760" alt="Step 6: RA motor on its support, with its belt">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | RA motor 17HM15-0904S | C07 | 1 |
| **2** | Cable of the RA motor (4 wires, in-line plug) |  | 1 |
| **3** | RA motor pulley 20 teeth | C02 | 1 |
| **4** | Spacer M3x21 | C11 | 3 |
| **5** | RA belt GT2 200 mm | C04 | 1 |
| **6** | RA motor support | A08 | 1 |
| **7** | Screw M3x35 cut to 32 |  | 1 |
| **8** | Washer M3 | S02 | 1 |
| **9** | Button head screw M3x12 | S12 | 3 |

1. Pulley on the shaft, 2.5 mm from the motor, teeth toward the end of the shaft.
2. Turn the motor: cable on the side of the round hole and the short slot.
3. Three spacers: the corner at the large cut-out stays free. The belt leaves by it. Each spacer must touch the motor. If it stops before, shorten its thread to 4 mm, do not force it.
4. Cut screw and washer in the short slot now, then the support.

*Screws: 3 × M3x12 button head: by hand.*

*Tools: hex 2, hex 1.5.*

> [!WARNING]
> Forget the cut screw or the belt, and the support comes off again.

### 7. RA motor, belt and brake together

<img src="build/07.jpg" width="760" alt="Step 7: RA motor, belt and brake together">

| | Part | Ref | Qty |
|---|---|---|---|
| **+** | RA motor (already assembled) | | 1 |
| **+** | Brake unit (already assembled) | | 1 |
| **1** | Button head screw M3x16 | S13 | 2 |
| **2** | Socket head screw M3x10 | S05 | 3 |

1. Motor on the reducer, belt round the large pulley. Two M3x16, each on a washer S02 (not drawn), cut screw, not tight.
2. Belt round the brake pulley, brake closed on its spacers, three M3x10.
3. Set the motor pulley to the height of the two others. Tighten it.
4. Swing the motor outwards until the belt is straight. Tighten its screws. Two long ties, loose, round it.
5. From outside, fill the small hollow over the tip of the cut screw with sealant.

*Screws: 2 × M3x16 button head, with washer: by hand; 3 × M3x10 socket head: by hand; 1 × cut M3x35 of step 6: 0.8 N·m, medium threadlocker; 2 × set screw of the motor pulley, one on the flat: by hand, medium threadlocker.*

*Tools: hex 2, short arm, hex 2.5, hex 1.5, two ties 3.6 x 290.*

**Check:** Hold the motor pulley and turn the large one: no tooth jumps. Nothing rubs over a full turn.

**Belt tension.** Good: no sag, no tooth jumps, and the belt is no tighter than that. It sags or jumps: loosen the motor, swing it out, tighten. It rings, or the pulley turns hard: too tight, swing the motor back a little. No figure has been measured yet.

> [!WARNING]
> This belt carries the brake. After any work on it, do step 33 again.

## B. The DEC axis

### 8. DEC reducer on its plate SB-02

<img src="build/08.jpg" width="760" alt="Step 8: DEC reducer on its plate SB-02">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | DEC reducer | C06 | 1 |
| **2** | DEC main pulley 70 teeth | A12 | 1 |
| **3** | Set screw M3x3 | S07 | 3 |
| **4** | DEC plate | SB-02 | 1 |
| **5** | Button head screw M3x30 | S14 | 9 |
| **6** | Washer M3 | S02 | 9 |
| **7** | Thin nut M3 | S10 | 9 |

1. Fit the pulley, count and measure, as in step 1.
2. Wipe the seat of SB-02. Push the reducer in by hand: the seat centres it, and it must not rock. Its four body screws as in the picture.
3. Nine M3x30 from outside, washer and nut inside. The tapped hole, middle of the top, stays empty.
4. Only then, take two body screws out: beside the empty hole, and on the side +Y.

*Screws: 3 × M3x3 set screw, cone point: by hand, evenly; 9 × M3x30 button head: 0.6 N·m, sealant under the head.*

*Tools: hex 1.5, ball end, hex 2, spanner 5.5, caliper.*

> [!WARNING]
> As in step 2: only these two, and only once the M3x30 are tight.

### 9. DEC motor and its belt

<img src="build/09.jpg" width="760" alt="Step 9: DEC motor and its belt">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | DEC motor support | A08 | 1 |
| **2** | Button head screw M3x12 | S12 | 3 |
| **3** | Washer M3 | S02 | 1 |
| **4** | Screw M3x35 cut to 32 |  | 1 |
| **5** | Button head screw M3x16 | S13 | 2 |
| **6** | DEC belt GT2 166 mm | C03 | 1 |
| **7** | DEC motor pulley 20 teeth | C02 | 1 |
| **8** | Spacer M3x21 | C11 | 3 |
| **9** | DEC motor 17HM15-0904S | C07 | 1 |
| **10** | Cable of the DEC motor (4 wires, in-line plug) |  | 1 |

1. Motor prepared as in step 6, cut screw included, 166 mm belt. Its cable leaves toward the RA motor.
2. Belt over the large pulley. Two M3x16, each on a washer S02 (not drawn), then the cut screw into the plate: not tight.
3. Line up the pulleys, swing the motor outwards, tighten its three screws.
4. Polyimide tape on the motor face, where the sensor comes.
5. From outside, fill the small hollow over the tip of the cut screw with sealant.

*Screws: 3 × M3x12 button head: by hand; 2 × M3x16 button head, with washer: by hand; 1 × M3x35 cut to 32 mm: 0.8 N·m, medium threadlocker; 2 × set screw of the motor pulley, one on the flat: by hand, medium threadlocker.*

*Tools: hex 2, short arm, hex 1.5.*

**Check:** The belt stays centred on both pulleys over a few turns. Tension as in step 7.

### 10. Home sensor of DEC

<img src="build/10.jpg" width="760" alt="Step 10: Home sensor of DEC">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | DEC sensor bracket | HM-04 | 1 |
| **2** | Sensor board, DEC |  | 1 |
| **3** | Optical sensor, DEC |  | 1 |
| **4** | JST connector, DEC |  | 1 |
| **5** | Screw M2x5 |  | 2 |
| **6** | Lead of the DEC home sensor, to SENSOR |  | 1 |
| **7** | Clamp bar, DEC | HM-05 | 1 |
| **8** | Screw M2x10 |  | 2 |

1. Glue two M2 nuts in each bar HM-05, centred with an M2x10. Once dry, take the screws out.
2. Board on its bracket, gently. Cut its lead to 75 mm, fit its plug of 3 contacts ([order](wiring.md#contacts)), marked DEC SENSOR. Plug the lead in, tape it flat to the arm.
3. Bracket from the side away from the motor, onto the spacer beside the round hole. Bar down along the motor, then against it. Two M2x10.

*Screws: 2 × M2x5: two fingers; 4 × M2 nut, glued in the bars HM-05 (two for RA, step 25): Loctite 401, one tiny drop on the outside of the nut, with a toothpick, none in the thread; 2 × M2x10, into the glued nuts: loose until step 25.*

*Tools: hex 1.5, pliers, crimping tool for JST.*

**Check:** The plug of the lead is fully in: later, against the motor, it no longer goes in.

## C. Electronics, on the bench

### 11. Power board in its cradle

<img src="build/11.jpg" width="760" alt="Step 11: Power board in its cradle">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | Fuse board cradle | SB-17 | 1 |
| **2** | Square nut M3 |  | 2 |
| **3** | Power board |  | 1 |
| **4** | Button head screw M3x4 |  | 2 |
| **5** | Wires of the power board |  | 1 |
| **6** | Connector INPUT, MR30 |  | 1 |
| **7** | Connector SADDLE, XT30U |  | 1 |
| **8** | 12 V wires, power board to the board ERB (22 AWG, in-line plug) |  | 1 |
| **9** | Wires of the push button (4 wires, in-line plug) |  | 1 |

1. Solder the board and [test it](boards/power/README.md#solder) before its wires. Then ten wires: `IN`, `SADDLE`, `MOUNT`, and the four of `BUTTON`. File the tails at the back down to 1.7 mm at most: below them, only 0.3 mm is free. Varnish the back.
2. Two square nuts from below. Slide the front edge under the three lips, then two M3x4.
3. Mark the plugs: male MR30 INPUT, female XT30 SADDLE, small one MOUNT (2 contacts). Crimp the four contacts of BUTTON but leave their housing off: it does not pass between the motors. Two ties on the six thin wires.

*Screws: 2 × M3x4 button head: 0.1 N·m, two fingers, dry.*

*Tools: soldering iron, hex 2, multimeter.*

**Check:** The [first power test](boards/power/README.md#first-power) of the board, 13 V limited to 0.5 A. Supply reversed: no current.

> [!WARNING]
> F1 and F2 stay out until step 28, except F2 for the test of step 15.

### 12. Rear plate: vent, antenna and push button

<img src="build/12.jpg" width="760" alt="Step 12: Rear plate: vent, antenna and push button">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | Rear plate | SB-04 | 1 |
| **2** | Vent M12x1.5 |  | 1 |
| **3** | O-ring 6 x 1 |  | 1 |
| **4** | Washer 6.4 x 12 |  | 1 |
| **5** | Wi-Fi antenna | C19 | 1 |
| **6** | Antenna cable SMA to U.FL | C16 | 1 |
| **7** | Lead of C16, already on it |  | 1 |
| **8** | Push button E-Switch PVA6L |  | 1 |
| **9** | Wires of the push button (4 wires, in-line plug) |  | 1 |

The vent lets air pass, not water. Without it, warm air would push past the seals.

1. Screw the vent in by hand with its seal.
2. Antenna socket from inside. Outside: O-ring in its cone, flat washer, nut. Then the antenna, pointing up.
3. Push button from outside, nut inside. Its four wires are already soldered and end in the plug BUTTON.

*Screws: 1 × nut of the push button: 0.8 N·m at most.*

*Tools: spanner 8, spanner for the button.*

**Check:** Button pressed: its two contact lugs beep.

### 13. Rear plate: ERB board, modules and Wi-Fi

<img src="build/13.jpg" width="760" alt="Step 13: Rear plate: ERB board, modules and Wi-Fi">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | Wi-Fi bracket | SB-25 | 1 |
| **2** | Wi-Fi module LilyGO T-01 C3 |  | 1 |
| **3** | Wi-Fi clamp | SB-29 | 1 |
| **4** | Screw M3x8 button head |  | 2 |
| **5** | Boost converter MT3608 |  | 1 |
| **6** | MOSFET module D4184 |  | 1 |
| **7** | FRAM memory board |  | 1 |
| **8** | ERB V2.0 board |  | 1 |
| **9** | Button head screw M3x6 | S17 | 3 |
| **10** | ERB strip on J8 |  | 1 |
| **11** | ERB strips on the GPIO pins |  | 1 |
| **12** | Wires between the ERB and its modules: 12 V, 24 V, order of the brake, FRAM, Wi-Fi |  | 5 |
| **13** | Half cables with their plugs: 12 V, USB and base, RA motor, DEC motor, brake |  | 5 |

1. On the table, [prepare the modules](boards/erb/README.md#prepare-the-modules): 24.0 V on the MT3608, each program loaded, cap JP2 off. Solder the 12 V wires under the green socket of the ERB. Do the [tests without power](boards/erb/README.md#tests-without-power).
2. Wi-Fi module in its bracket, header end under the two corners. One screw at the top, the lower one through the clamp SB-29. Plug the antenna in.
3. Clean the metal with alcohol. Foam tape under the three small modules: MT3608 at the bottom, D4184 above it, FRAM at the top, its row of holes toward the ERB.
4. ERB on its three posts, USB end down: three M3x6.
5. Push the two blocks of strips on, then the plugs: RA in `GEAR`, DEC in `SELECTOR`, the order of the brake in `SERVO`. The brake wires go into `OUT` of the D4184. One adhesive tie base inside the plate, near the corner beside `ENDSTOP`, for the 12 V and USB wires.

*Screws: 2 × M3x8 button head: by hand, gently, dry; 3 × M3x6 button head, ERB: by hand, dry.*

*Tools: hex 2, small flat screwdriver.*

**Check:** Nothing metallic touches the back of the ERB: 5 mm of air behind it. The two 5 V contacts (the last one of `J8`, the `+` of `SERVO`) have no wire.

> [!WARNING]
> A home sensor never goes into `SERVO`: 5 V would destroy it.

### 14. Top plate: handle and window

<img src="build/14.jpg" width="760" alt="Step 14: Top plate: handle and window">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | Top plate | SB-03 | 1 |
| **2** | Handle 96 |  | 1 |
| **3** | Sealing washer M4 |  | 2 |
| **4** | Screw M4x12 |  | 2 |
| **5** | Insulating sheet |  | 1 |
| **6** | O-ring 38 x 2 |  | 1 |
| **7** | Window (named GPS window in the 3D file) | SB-09 | 1 |
| **8** | Washer M3 |  | 4 |
| **9** | Screw M3x8 |  | 4 |

1. Handle: two M4x12 from inside, a sealing washer under each head.
2. O-ring in its groove, window on top: four M3x8 with washers, crosswise, until the window touches. It only closes the opening: this mount has no GPS.
3. Tape the insulating sheet under the plate, above the place of the power board.

*Screws: 2 × M4x12, low head: 1.5 N·m, dry; 4 × M3x8 with washer, window: 0.25 N·m, dry.*

*Tools: hex 2, Torx T20.*

### 15. Join both plates, first test of the electronics

<img src="build/15.jpg" width="760" alt="Step 15: Join both plates, first test of the electronics">

| | Part | Ref | Qty |
|---|---|---|---|
| **+** | Top plate (already assembled) | | 1 |
| **1** | Screw M4x10 |  | 3 |

1. Film of non-setting sealant in the joint. Three M4x10, finger tight.
2. Lay the power board beside the plates on something that does not conduct. Join the plug MOUNT. Join the contacts `contact` and `ground` of the button wires with a crocodile clip: it is the same as a pressed button. The two others touch nothing. F2 in. Brake, motors and sensors stay unplugged.
3. 13 V limited to 0.5 A on INPUT: the green light of the ERB flashes after 8 seconds (40 the very first time).
4. Supply off, computer on the USB-C socket of the ERB, supply on: `:GVP#` gives `On-Step#`, and neither `:GXU1#` nor `:GXU2#` shows `GF`.

*Screws: 3 × M4x10, low head: finger tight for now, sealant.*

*Tools: hex 2, Torx T20, bench supply, multimeter.*

**Check:** With the multimeter: 24 V at the output of the MT3608, 3.2 to 3.4 V between the outer row of pins and the middle one. Phone: the network of the mount appears. Then unplug the supply and take F2 out.

> [!WARNING]
> Never a motor plugged or unplugged with the power on.

## D. The body

### 16. Stand the DEC plate on the RA plate

<img src="build/16.jpg" width="760" alt="Step 16: Stand the DEC plate on the RA plate">

| | Part | Ref | Qty |
|---|---|---|---|
| **+** | DEC module (already assembled) | | 1 |
| **1** | Screw M4x10 |  | 4 |

1. Dry trial first: no burr, clean joints.
2. Thin film of non-setting sealant on the front end of SB-01, none on the sides where the doors sit.
3. SB-01 goes into the lower step of SB-02. The DEC motor passes over the brake.
4. Four M4x10, finger tight.

*Screws: 4 × M4x10, low head: finger tight for now, sealant.*

*Tools: Torx T20.*

**Check:** The brake does not touch the DEC motor. Its lead comes out on the side +Y.

### 17. Close the ring and square it

<img src="build/17.jpg" width="760" alt="Step 17: Close the ring and square it">

| | Part | Ref | Qty |
|---|---|---|---|
| **+** | Rear plate (already assembled) | | 1 |
| **1** | Screw M4x10 |  | 6 |

1. Sealant on the last two joints. Slide both plates on together, straight along the DEC axis. Six M4x10.
2. Lay the body on a flat table. Measure both diagonals, jaws flat on the bevels: 169.3 mm, equal within 0.1.
3. Tighten the 13 screws crosswise. Measure again. Wipe the sides.
4. One night later, tighten the 13 again.

*Screws: 6 × M4x10, low head: 1.8 N·m, all 13, sealant.*

*Tools: Torx T20, torque screwdriver, caliper 200 mm.*

**Check:** All plugs hang free through the two openings: RA and DEC motors on the side -Y; MOUNT, BUTTON, USB, brake and DEC sensor on the side +Y.

> [!WARNING]
> The upper front screws must be tight before step 21: the saddle hides them.

## E. Flange and saddle

### 18. Flange: cable tube, ring and V-ring

<img src="build/18.jpg" width="760" alt="Step 18: Flange: cable tube, ring and V-ring">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | Output flange | SB-11 | 1 |
| **2** | Cable tube | PW-02 | 1 |
| **3** | Countersunk screw M3x6 |  | 6 |
| **4** | Flange ring | SB-30 | 1 |
| **5** | V-ring V-80A RA |  | 1 |

The V-ring turns with the flange. Its lip only brushes the fixed part in front of it and keeps the rain out.

1. Varnish the foot of the tube, let it dry. Film of sealant under it.
2. Tube in its recess, one position only. Six countersunk M3x6, the same gap all round.
3. Tap the five holes of the ring SB-30 to M3 by hand. Lay it on the metal.
4. Stretch the V-ring over the collar, lip up, down to the shoulder.

*Screws: 6 × M3x6 countersunk: 0.3 N·m, dry.*

*Tools: Torx T10, M3 tap.*

### 19. Inlet housing: 12 V in, connector of the Polar Base

<img src="build/19.jpg" width="760" alt="Step 19: Inlet housing: 12 V in, connector of the Polar Base">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | XT60 inlet of the flange |  | 1 |
| **2** | Fuse holder MINI |  | 1 |
| **3** | GX12-4 socket |  | 1 |
| **4** | Wires of the flange |  | 1 |
| **5** | 12 V wires, RA tube to the plug INPUT |  | 1 |
| **6** | Data wires of the base, RA tube to the plug USB and BASE |  | 1 |
| **7** | Inlet housing | SB-13 | 1 |
| **8** | Washer 9 x 0.8 |  | 3 |
| **9** | Screw M3x5 button head |  | 3 |
| **10** | Screw M3x10 button head |  | 2 |

1. Solder everything first. XT60: square end = +. Round socket: 1 = +12 V after the 3 A fuse.
2. Nut of the round socket in its slot. XT60 and fuse holder go in from above.
3. Wires through the groove and the tube, slit foam in its foot. Two M3x10, then three M3x5 with large washers.
4. Solder the female MR30, marked INPUT.

*Screws: 2 × M3x10 button head: by hand, gently, dry; 3 × M3x5 button head, washer 9 x 0.8: by hand, gently, dry.*

*Tools: soldering iron, hex 2, multimeter.*

**Check:** Without the 3 A fuse: no beep between + and -, nor between bare metal and either of them.

> [!WARNING]
> Nothing printed may stand out under the metal foot: lay a ruler on it. If it does, file SB-13, never the metal.

### 20. Flange on the RA reducer

<img src="build/20.jpg" width="760" alt="Step 20: Flange on the RA reducer">

| | Part | Ref | Qty |
|---|---|---|---|
| **+** | Flange (already assembled) | | 1 |
| **1** | V-ring cover | SB-19 | 1 |
| **2** | Screw M3x6 countersunk |  | 4 |
| **3** | Socket head screw M3x30 | S06 | 12 |

1. Cover SB-19 first, drains toward the rear plate, four M3x6.
2. Lip of the V-ring greased, film of sealant on the metal face. Plug and wires up through the shaft.
3. Four positions fit, one is right: mouth of the XT60 toward the rear plate, housing SB-13 on the side +Y. Free threads behind all 12 holes.
4. Twelve M3x30, crosswise. Paint marks.

*Screws: 4 × M3x6 countersunk: by hand, gently, dry; 12 × M3x30 socket head, class 12.9: 1.8 N·m, medium threadlocker, sealant under the head.*

*Tools: Torx T10, hex 2.5, long bit, torque screwdriver, card 0.5 mm.*

**Check:** Card test: a strip of 0.5 mm card passes all round between the tube and the large pulley, in four positions. If not, do not run the motor.

> [!WARNING]
> Never longer than 30 mm, and never remove a recessed screw of the output ring to free a hole.

### 21. Saddle on the DEC reducer

<img src="build/21.jpg" width="760" alt="Step 21: Saddle on the DEC reducer">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | V-ring cover | SB-19 | 1 |
| **2** | Screw M3x6 countersunk |  | 4 |
| **3** | V-ring V-80A DEC |  | 1 |
| **4** | Saddle | SB-10 | 1 |
| **5** | Screw M3x25 |  | 12 |

1. Are the 13 ring screws tightened again? The saddle hides three of them.
2. Cover SB-19, drains toward the foot, four M3x6.
3. V-ring on the collar of the saddle, lip toward the body, greased. Film of sealant on the metal face.
4. Groove parallel to the RA axis, pocket of the drawer on the side -Y. Twelve M3x25, crosswise. Paint.

*Screws: 4 × M3x6 countersunk: by hand, gently, dry; 12 × M3x25 socket head, class 12.9: 1.8 N·m, medium threadlocker, sealant under the head.*

*Tools: Torx T10, hex 2.5, torque screwdriver.*

**Check:** Turned by hand with the large pulley, DEC runs without a jerk.

> [!WARNING]
> This joint carries the telescope: class 12.9 only, and SB-10 in 7075-T6 only.

### 22. Drawer of the saddle, with its cable tube

<img src="build/22.jpg" width="760" alt="Step 22: Drawer of the saddle, with its cable tube">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | Saddle drawer | SB-21 | 1 |
| **2** | 12 V board |  | 1 |
| **3** | USB-C board |  | 1 |
| **4** | Nut M2 |  | 2 |
| **5** | Screw M2x8 |  | 2 |
| **6** | 12 V wires of the saddle, board to the DEC tube |  | 1 |
| **7** | USB cable, board of the saddle to the DEC tube |  | 1 |
| **8** | DEC cable tube | SB-18 | 1 |
| **9** | 12 V wires of the saddle, DEC tube to the plug SADDLE |  | 1 |
| **10** | USB cable, DEC tube to the plug USB and BASE |  | 1 |

1. Both boards are soldered to their cables. 12 V board under the shelf, USB board on top: two M2x8, no washer.
2. Tie the USB cable alone under the shelf. The two 12 V wires make a loose loop below it.
3. Pass everything through the tube. Male XT30 on the 12 V wires, marked SADDLE. Leave 300 mm of USB cable.

*Screws: 2 × M2x8 with nut: by hand, dry.*

*Tools: soldering iron, spanner 4, hex 1.5, multimeter.*

**Check:** No beep between +12 V, D+, D- and the ground, in any combination. Solder bridge JP1 of the USB board stays open. The red 5 V wire of the USB cable is cut and insulated at both ends.

### 23. Drawer and tube into the saddle

<img src="build/23.jpg" width="760" alt="Step 23: Drawer and tube into the saddle">

| | Part | Ref | Qty |
|---|---|---|---|
| **+** | Drawer (already assembled) | | 1 |
| **1** | Silicone ring |  | 1 |
| **2** | Saddle cap | SB-23 | 1 |
| **3** | Screw M3x10 countersunk |  | 3 |

1. Dry trial: USB cable, then SADDLE through the shaft, tube and drawer in place. Card test, as in step 20.
2. Lift a little. Bead of neutral silicone of 2 mm on the reducer, 20 mm from the axis, never nearer. Thin grease under the foot of the tube.
3. Lower. Cap SB-23 and three M3x10 hold the tube.

*Screws: 3 × M3x10 countersunk: 0.3 N·m, dry.*

*Tools: hex 2, card 0.5 mm, neutral silicone.*

**Check:** Try the three M3x10 by hand first: they stop 0.3 mm before the end of the thread.

> [!WARNING]
> No silicone on the shaft: it turns 100 times faster than the axis.

### 24. Home flags

<img src="build/24.jpg" width="760" alt="Step 24: Home flags">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | RA flag | HM-01 | 1 |
| **2** | DEC flag | HM-02 | 1 |

1. Aluminium tape on one face of the half disc of each flag, up to its edges: the nylon alone may let infrared light through.
2. Turn each large pulley by about 14 turns: the axis moves by 50°, and the flags pass beside the sensors. RA resists: its brake slips.
3. Right direction: the mouth of the XT60 and the upper end of the saddle groove go toward the door -Y.
4. Slide each flag over the wires and press it on its tube, tongue in the notch.

*Tools: wooden stick.*

**Check:** Each flag sits right down on its tube, and does not rub on the large pulley.

> [!WARNING]
> To take the flange off later, pull the RA flag off its tube first.

### 25. RA home sensor, then set both

<img src="build/25.jpg" width="760" alt="Step 25: RA home sensor, then set both">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | RA sensor bracket | HM-03 | 1 |
| **2** | Sensor board, RA |  | 1 |
| **3** | Optical sensor, RA |  | 1 |
| **4** | JST connector, RA |  | 1 |
| **5** | Screw M2x5 |  | 2 |
| **6** | Lead of the RA home sensor, to ENDSTOP |  | 1 |
| **7** | Clamp bar, RA | HM-05 | 1 |
| **8** | Screw M2x10 |  | 2 |

1. Board on its bracket, gently. Lead cut to 60 mm, with its plug of 3 contacts, marked RA SENSOR. It stays on the side of the door +Y.
2. By the door +Y, slide the bracket in, 3 mm beside the brake spacer nearest the saddle, then sideways onto it.
3. Bar HM-05 on the other side, two M2x10.
4. Set both sensors with the gauges HM-06, tighten. Turn both axes back home.

*Screws: 2 × M2x5: two fingers; 4 × M2x10, into the glued nuts, RA and DEC: two fingers.*

*Tools: hex 1.5, gauges HM-06, pliers.*

**Check:** Thin end of the gauge flat between bracket and pulley, thick end between sensor and hub of the flag. About 1 mm stays open between bracket and bar. Nothing rubs over a full turn of each pulley.

## F. Plug, test, seal

### 26. Door -Y: motors, then the power board

<img src="build/26.jpg" width="760" alt="Step 26: Door -Y: motors, then the power board">

| | Part | Ref | Qty |
|---|---|---|---|
| **+** | Power board (already assembled) | | 1 |
| **1** | Washer M3 cradle |  | 2 |
| **2** | Screw M3x10 |  | 2 |

1. Join the plugs of the DEC motor, then of the RA motor. Lay their leads flat on the RA motor.
2. First pass the six thin wires of the power board between the motors, to the door +Y: the plug MOUNT, then the four bare contacts of BUTTON, held together with a bit of tape.
3. Cradle in, lift it, two M3x10 with washers.
4. SADDLE first, then INPUT: tighten the two long ties on them.

*Screws: 2 × M3x10 button head, with washer: 0.25 N·m, dry.*

*Tools: hex 2, short arm, pliers.*

**Check:** With a lamp: no wire crosses another between the cradle and the motor. Only 1.5 mm is free while the cradle goes in.

### 27. Door +Y: sensors, 12 V, button, brake, USB and base

<img src="build/27.jpg" width="760" alt="Step 27: Door +Y: sensors, 12 V, button, brake, USB and base">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | 12 V wires, power board to the board ERB (22 AWG, in-line plug) |  | 1 |
| **2** | Wires of the push button (4 wires, in-line plug) |  | 1 |
| **3** | Cable of the brake (2 yellow wires, in-line plug) |  | 1 |
| **4** | USB cable, DEC tube to the plug USB and BASE |  | 1 |
| **5** | USB and base, plug to the board ERB (5 wires) |  | 1 |

1. Both axes at home. With pliers, push the sensors in: RA in `ENDSTOP`, DEC in `SENSOR`, **never in `SERVO`.** One tie on these two leads only.
2. Push the four contacts of BUTTON into their housing, in [their order](wiring.md#contacts), until they click. Join BUTTON, MOUNT and BRAKE: each has another number of contacts.
3. Lay the USB cable without pulling, mark it, cut it. Strip 20 mm. Crimp five contacts: ground, D+, D- of the USB, then the two data wires of the base, cut to length.
4. Push them into the housing USB, in the order below, then join the plug. One small tie beside it, round the USB cable and the two data wires.

*Tools: crimping tool for JST, multimeter, pliers, tie 2.5 x 100.*

**Check:** 1 = black, 2 = green (D+), 3 = white (D-), 4 = white of the base (contact 3 of the round socket), 5 = blue of the base (contact 4). Red wire and shield are cut and insulated.

> [!WARNING]
> Check with the multimeter: no beep between contact 1 of the round socket (+12 V) and any of the five contacts.

### 28. Turn by hand, then first power-up

<img src="build/28.jpg" width="760" alt="Step 28: Turn by hand, then first power-up">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | XT60 plug of the cable |  | 1 |
| **2** | Supply cable 12 V, first 13 cm |  | 1 |
| **3** | Fuse F2, MINI 3 A (mount) |  | 1 |
| **4** | Fuse F1, MINI 10 A (saddle) |  | 1 |

1. Supply unplugged. Turn each axis by its **large pulley**: RA 29 turns each side of home, DEC 25, never more. RA resists: its brake slips, that is normal. No wire touches a belt or flag. Then both back home.
2. First the [tests with the multimeter](wiring.md#tests-with-the-multimeter). Then, fuses out, 13 V limited to 0.5 A on the XT60: less than 5 mA. Unplug before you fit each fuse.
3. F2 (3 A), button: the mount starts, 8 seconds. F1 (10 A): check + and - at the sockets of the saddle. Computer on the USB of the saddle: two serial ports appear.
4. Limit at 3 A. [Web page](../firmware/README.md#the-web-page): send the date, time and place, press **Home (Reset)**, start tracking. Before that, nothing moves.
5. Move each axis slowly, one after the other. Right direction? [How to see it](../firmware/settings.md#home-position-and-direction-of-the-axes). Wrong way: **Home (Reset)**, then **Settings > Direction of the motors** on the page. Do it before the first **Find Home**.
6. Turn each axis by about 20° on each side of home, and [send](../firmware/settings.md#send-a-command) `:hD#` each time.

*Tools: bench supply, multimeter.*

**Check:** You hear the brake open before RA moves. The answer to `:hD#` is two figures, RA first: only the figure of the axis that crosses home changes.

> [!WARNING]
> 11 to 15 V only, + on the square end. The supply cable has its own 15 A fuse near the battery: never without it.

### 29. Silicone corks, a night of rest, then the lid

<img src="build/29.jpg" width="760" alt="Step 29: Silicone corks, a night of rest, then the lid">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | Silicone cork DEC |  | 1 |
| **2** | Silicone cork RA |  | 1 |
| **3** | Saddle drawer lid | SB-22 | 1 |
| **4** | Screw M3x25 |  | 2 |

1. Supply unplugged, both axes at home, wires at rest. Take the cap SB-23 off again.
2. DEC: slit foam round the cables, then neutral silicone, below the mouth of the tube. RA: silicone from below, through the hole in the housing SB-13.
3. One night, doors open.
4. Next day: cap back on, then the lid and two M3x25.

*Screws: 3 × M3x10 countersunk, cap SB-23: 0.3 N·m, dry; 2 × M3x25 socket head, lid SB-22: 0.3 N·m, dry.*

*Tools: neutral silicone, foam rod, hex 2, hex 2.5.*

**Check:** No silicone reached a shaft: each large pulley turns as freely as before.

## G. Close and check

### 30. The two doors

<img src="build/30.jpg" width="760" alt="Step 30: The two doors">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | O-ring 135 x 2 |  | 1 |
| **2** | Door, side -Y | SB-05 | 1 |
| **3** | Screw M3x8 countersunk |  | 16 |
| **4** | O-ring 135 x 2 |  | 1 |
| **5** | Door, side +Y | SB-05 | 1 |
| **6** | Screw M3x8 countersunk |  | 16 |

An O-ring that stands out of a corner gets pinched under the door: press it in again.

1. Look inside with a lamp: no tool, no cut end of a tie, no wire near a belt.
2. Grease the O-rings and press them into their grooves: start at the four corners.
3. Doors on clean, dry metal. Sixteen M3x8 each, crosswise, in two rounds.
4. Tighten the 32 screws again the next day, before any telescope.

*Screws: 32 × M3x8 countersunk, A2-70: 0.8 N·m, trace of grease.*

*Tools: Torx T10, torque screwdriver, silicone grease.*

> [!WARNING]
> Never a telescope with a door off or loose: the doors carry the load.

### 31. The foot: Vixen plate, or the Polar Base

<img src="build/31.jpg" width="760" alt="Step 31: The foot: Vixen plate, or the Polar Base">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | Vixen plate 80 mm | C18 | 1 |
| **2** | Washer 9 x 1 |  | 4 |
| **3** | Button head screw M5x12 | S25 | 4 |
| **4** | Fuse MINI 3 A |  | 1 |
| **5** | GX12-4 plug |  | 1 |

1. Head with a Vixen clamp: Vixen plate, four M5x12, each on its small washer 9 x 1. Before the threadlocker, put a screw with its washer through the plate: 5.5 to 6.4 mm must stand out.
2. Polar Base: no Vixen plate. First the 3 A fuse, then screw the round plug on, power off. Then follow the guide of the base.
3. Lead the supply cable down along the foot. One tie through the two holes of the ring SB-30 takes the pull.

*Screws: 4 × M5x12 button head, washer 9 x 1: 4 N·m, medium threadlocker.*

*Tools: hex 3, torque wrench, tie 3.6.*

**Check:** Hold the plate and pull on the mount: no play.

**Vixen head:** above 10 kg of telescope, its clamp may be the weak point; nobody has calculated it. Tighten it firmly, and pull on the mount by hand before you fit the telescope. Wide, heavy tripod.

> [!WARNING]
> Without these washers, the screws touch the end of their threads and hold nothing. No base: cap on the round socket, 3 A fuse out.

### 32. Clamps and knobs

<img src="build/32.jpg" width="760" alt="Step 32: Clamps and knobs">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | Spring Ø8 x 25 | C22 | 2 |
| **2** | Saddle clamp | A10 | 2 |
| **3** | Clamping knob M6 | C20 | 2 |
| **4** | Stop plate | SD-02 | 2 |
| **5** | Countersunk screw M5x16 |  | 4 |

1. Brass washer S22 (not drawn) on the screw of the knob, then the clamp, then the spring. Jaw toward the groove.
2. Turn the knobs in by hand, never with a tool.
3. Losmandy bar only: the two stop plates, four M5x16.

*Screws: 4 × M5x16 countersunk: 3 N·m, medium threadlocker.*

*Tools: hex 3.*

**Check:** Turn DEC by hand, half a turn one way, then the other. The knobs touch nothing: they pass about 3 mm from the case.

### 33. Brake test, before the first telescope

<img src="pictures/brake-test.svg" width="760" alt="Brake test seen from above: a bar in the saddle, a luggage scale at 0.30 m">

1. Mount held firmly, power off, no telescope, no counterweight. Stiff dovetail bar in the saddle. Turn DEC: bar square to the RA axis.
2. Luggage scale on the bar, 0.30 m from the middle of the saddle. Stand clear.
3. Pull slowly, square to the face of the saddle, up to 87 N (8.9 kg), in both directions.
4. RA must not slip.

*Tools: luggage scale 10 kg, stiff dovetail bar.*

**Check:** Holds 67 N (6.8 kg): 10.7 kg at most at 48° of latitude, 9.8 kg at 43°, telescope, camera and accessories together, **their centre of gravity 20 cm at most from the saddle.** Holds 87 N: up to 13 kg at 48°, only if their centre of gravity is 15 cm or less from the saddle. Slips below 67 N: no telescope, look at the hub, the set screws and the belt. Distance and other latitudes: page [Use](use.md#the-brake-test).

> [!WARNING]
> DEC has no brake: balance the telescope, and hold it when you switch on and off.

### 34. Option: the counterweight

<img src="build/34.jpg" width="760" alt="Step 34: Option: the counterweight">

| | Part | Ref | Qty |
|---|---|---|---|
| **1** | Counterweight support | SB-28 | 1 |
| **2** | Screw M6x16 socket head |  | 4 |
| **3** | Counterweight bar Ø20 |  | 1 |
| **4** | Shaft collar Ø20 |  | 2 |
| **5** | Counterweight, 5 kg at most |  | 1 |

1. Only if your telescope needs one. Mount fixed to a bench: support SB-28, four M6x16.
2. Bar: shoulder flat on the support, all round. 15 N·m with the strap wrench, then a paint line across the joint.
3. On the tripod: inner collar, weight with its knob on the handle side, outer collar. Hold the weight until both collars are tight.

*Screws: 4 × M6x16 socket head: 4 N·m, medium threadlocker; 1 × counterweight bar, thread M12: 15 N·m, 18 at most, clean, a little grease; 2 × set screw M6 of the collars: about 4 N·m, dry.*

*Tools: hex 5, hex 3, strap wrench, luggage scale 10 kg.*

**Check:** 15 N·m: the scale reads 7.5 kg, hooked to the wrench 20 cm from the middle of the bar. The page Use says where the weight goes.

> [!WARNING]
> 5 kg at most, its middle 180 mm at most from the support, outer collar always on. Never tighten the bar on a tripod, never lift the mount by it.


## Your mount is closed

1. Do the [brake test](use.md#the-brake-test): step 33 shows the bar and the scale. **No telescope before it.**
2. Then the [one-hour test](use.md#the-one-hour-test) of the electronics.
3. You have the [Polar Base](../polar-base/build.md)? The mount goes on it at its steps 18 and 19.
4. [Your first night](use.md#every-night).

**Show us your mount** on [Discord](https://discord.gg/SYYkTSaXZt): a photo, a weight, a torque that was wrong. The next builder will thank you.
