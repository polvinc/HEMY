# WX study: how others keep water out, and what to buy

Study of 27-28 December 2026 for the HEMY Weather kit. **Nothing here is built or tested on a HEMY.** Units: mm, N, N·m, EUR.

How each figure is known: **[3D]** read in the 3D model (sections and `holes.json` of the geometry study, `../geometry`), **[calc]** calculated here (`calc.py` in this folder), **[repo]** read in the repository, **[R]** web page or PDF opened and read, **[X]** seen only in the extract of a search engine (page refused or price not visible): check it before you order, **[est]** our estimate.

## 1. Short answer

1. **Shed, seal, breathe, drain: do all four.** Amateur rotators leak a little and drain. Industrial pan-tilt units are sealed (IP67) and tested in a factory. A home-made kit cannot promise the second, so it must survive a failure of its own seals.
2. **Both axes have the same joint, and it fits a standard part.** The steel-coloured output ring of the reducer is 64.0 in diameter, 8.5 long, in a 65.0 hole of the frame [3D]. That is a **V-ring VA65** (shafts 63 to 68). In **FKM**, because nitrile cracks in ozone: 12 EUR with VAT for one [R].
3. **The V-ring cannot run on the bare frame.** Its lip needs a smooth face from 66 to 79 in diameter, and the button heads of the M3 screws sit there: circle of 74, 1.65 proud [3D]. Each axis needs a thin **counterface ring**.
4. **Friction is small:** 0.1 to 0.2 N·m running, 0.4 at most at start [calc/est], for 28.9 N·m available at 2°/s [repo]. An O-ring in rotation takes 0.8 running and up to 2.4 at start: refused.
5. **Never put a gasket under the 28 screws of the frame.** They hold by friction, metal on metal. Seal beside the joints or over them, not in them.
6. **Honest claim:** "splash-tested at home, by the method of IPX4", with the result in grams. Never "IP65", never "waterproof".

## 2. State of the art

| Machine | Principle | What is known |
|---|---|---|
| Yaesu G-800DXA, G-1000DXC | Bell housing, no shaft hole in the top, bearing gap below | Maker, for the G-800DXA: this shape "practically eliminates" water entry [R1]. Owner of a G-1000DXC/2800DXC: rain came in by the bearing gap; he had drilled holes in the bottom; wire and potentiometer corroded [R2] |
| Yaesu G-5500/G-5400 (az + el) | Two die-cast half shells, factory grease, **drain hole**. "Weatherproof melamine resin" paint, rubber caps on the connectors [R3] | Owners: use liquid gasket between the shells, **enlarge the drain hole**, change the outside screws for stainless with anti-seize [R4]. "Not weather sealed", elevation unit most often repaired [X, mailman.amsat.org] |
| FLIR PTU-5, D100E | Fully sealed, **IP67**, -20 to +60 °C (PTU-5) [X] | Price and factory tests are not ours. How the shaft is sealed is not published |
| Harmonic Drive FHA-C | **IP44 as standard, IP65 with an optional output seal** [X, flyer] | Good news: a harmonic joint is sealed with one lip seal on the output |
| SatNOGS v3 | Box and shaft seals, left to the builder | One builder: printed housings for hydraulic shaft seals, O-rings round the screws, "watertight since installation" [R5]. No long-term result published [R6] |
| Discovery Drive (KrakenRF, 2026) | IP55, 699 USD, 12.25 N·m, 5 kg, worm gears [R7] | **The nearest competitor.** Seals not described |
| Astronomy mounts outside | Cover, open at the bottom | Condensation under the cover is called the main enemy, before rain [X, astrobin, iceinspace]. No mount with an IP rating was found |

**What fails after years outside**

| Failure | Seen on | Lesson for WX |
|---|---|---|
| Position sensor and its wires corrode, helped by a voltage always present | G-1000 [R2], G-5500 [R8] | Coat the boards and the plugs inside. Power off does not mean safe if 12 V stays on a wet plug |
| Grease dries, gearbox seizes in winter | G-5500 [R8] | A yearly service, and a movement every week |
| Outside screws rust | G-5400 [R4] | Stainless and paste, section 6 |
| Solid-core wire breaks where it bends | SatNOGS [R9] | Stranded wire only |
| Sealed boxes fill up: warm air goes out, wet air or water comes in | Gore [R10], AMSAT [X] | A vent, always |
| Spiders, wasps, corrosion near the sea | outdoor cameras [X] | Mesh on every opening over 1 mm |

**Sealed or drained?** Gore says that even a fully sealed box ends up letting liquid in, by its seals, its plugs or through plastic [R10]. So: the box is closed against splashes, equalised by a membrane, **and** has an open low point.

## 3. Rotating joint

### What the 3D model gives, for both axes

| | RA (frame A01) | DEC (frame A02) |
|---|---|---|
| Turning part | output ring, **64.0** | the same, **64.0** |
| Hole in the frame | 65.0, so a gap of 0.5 all round | the same |
| Free length of the 64.0 cylinder | 8.5, then A11: also 64 wide, but with a flat on the side of the plug | 8.5 up to the boss of the saddle; 11.5 up to its flat back, beyond a diameter of 70 |
| Screws round it | circle of 74, heads 5.7 wide and 1.65 high | the same |
| With the Power kit (PW-01) or the Saddle kit (SD-01) | the same 8.5 | the same 8.5 |

**Strong point: the reducer already has its own shaft seals.** The brown seal marked "25 35 5" is visible in the photo `mount/pictures/2025-HEMY2-ASM-STEP02-02.jpg`, and the 3D model shows a second U-shaped ring, 59 x 68 x 5, behind the 0.5 gap. The kit only has to keep rain away from them. The model comes from the seller: look at a real reducer before you count on it.

**The 0.5 gap is a water trap as it is:** it can lift water by 29 mm by capillarity [calc].

### Which seal, for a 64 shaft

| Type | Friction | Smooth at 15"/s? | Water | Life outside | Misalignment | Verdict |
|---|---|---|---|---|---|---|
| **V-ring VA65** | **0.1 to 0.2 running, 0.15 to 0.4 at start** [calc from R11, est] | yes, see below | splashes and running water, no pressure | FKM: good. NBR: consumable | 1° [R12], fitted width ±1.0 | **Main seal** |
| **Drip ring + skirt** (labyrinth) | 0 | yes | sheds most of it. Not enough alone in wind | that of the plastic | gaps of 3 | **In front of the V-ring** |
| **Grease in the 0.5 gap** | 0.005 to 0.03 [calc] | yes | good, stops capillarity | top up each year | free | **Behind the V-ring.** Costs nothing |
| O-ring in rotation | **0.8 running, up to 2.4 at start** [calc from R13] | no: jumps of 21 to 33" | best | good in FKM | poor | Refused |
| X-ring | about half an O-ring [est] | doubtful | very good | good | poor | Refused |
| Radial oil seal | more than a V-ring [R11] | medium | very good | good | poor | No room: needs a bore and more than 8.5 |
| Felt ring | 0.05 to 0.1 [est] | yes | holds water, freezes. For dust and grease [R14] | poor | good | Refused |
| Foam or sponge ring that rubs | about 1.2 [calc] | no | medium | wears | good | Refused |
| Brush | very low | yes | none | good | good | Only against insects |
| Printed TPU lip | not known: 10 times stiffer than rubber, parts at ±0.3 | doubtful | Prusa: printed gaskets **failed completely** under pressure [R15] | not known | poor | Only as a soft skirt |

**Astronomy.** The reducer turns by 13 to 21" for 1 N·m [repo].

- Tracking: the drag is constant, so it is a constant offset. If the whole lip slipped at once by 0.1 N·m, the aim would jump by 1.3 to 2.1" [calc]. This is the worst case, not the expected one.
- Guiding: 1" is 0.18 µm at the lip. The rubber bends by about 0.1 mm before it slides [est], that is 9 arcmin. So small corrections do not make it slide at all.
- After a long move, the change of direction costs 2.6 to 8.4", spread over these 9 arcmin [calc]. To lower it: fit the ring at its largest width, dry lubricant on the counterface, no grease on the lip [R11].
- For an antenna, all this is far below what counts. The drag even helps DEC, which has no brake.

**Wear is not a subject:** 20 turns a day make 1.7 km a year under the lip [calc].

### V-ring sizes (Trelleborg catalogue [R11])

`d` = real shaft. The counterface must be smooth from `d2` to `d3`.

| Shaft d | Type A | d2 max | d3 min | Fitted width A | Free A | Fitted width S | Free S |
|---|---|---|---|---|---|---|---|
| 53 - 58 | VA55 | d + 2 | d + 15 | 7.0 ±1.0 | 9.0 | 11.0 ±1.0 | 13.0 |
| 58 - 63 | VA60 | d + 2 | d + 15 | 7.0 ±1.0 | 9.0 | 11.0 ±1.0 | 13.0 |
| **63 - 68** | **VA65** | **d + 2 = 66** | **d + 15 = 79** | **7.0 ±1.0** | 9.0 | 11.0 ±1.0 | 13.0 |
| 68 - 73 | VA70 | d + 3 | d + 18 | 9.0 ±1.2 | 11.0 | 13.5 ±1.2 | 15.5 |
| 73 - 78 | VA75 | d + 3 | d + 18 | 9.0 ±1.2 | 11.0 | 13.5 ±1.2 | 15.5 |
| 78 - 83 | VA80 | d + 3 | d + 18 | 9.0 ±1.2 | 11.0 | 13.5 ±1.2 | 15.5 |
| 83 - 88, 88 - 93, 93 - 98, 98 - 105 | VA85, 90, 95, 100 | d + 3 | d + 18 | 9.0 ±1.2 | 11.0 | 13.5 ±1.2 | 15.5 |
| 105 - 115 | VA110 | d + 4 | d + 21 | 10.5 ±1.5 | 12.8 | 15.5 ±1.5 | 18.0 |

- **Type L does not exist below 105** [R11, SKF: R16]. Do not draw it.
- Type S does not fit: 11.0 for 8.5 free.
- A shaft of 64 is in the lower half of the range 63 - 68: this gives the lowest friction and wear [R11].
- Counterface: flat to 0.4 per 100, Ra 2 to 2.5 or better, not below 0.05 (too smooth sticks) [R11]. No scratches in aluminium [R12]. Bead blasting under the lip: ask for none, or polish it with fine emery cloth.
- Material: NBR -40 to +100 °C, FKM -20 to +200 °C [R17], or -25 [R18]. Ozone: NBR "unsatisfactory" [R13]. EPDM is the best for weather, but we found it only on order (65 GBP for a VA100 [X]).

### The stack that fits, per axis

Free height 8.5 = counterface ring + V-ring. Ring of **2.3** with blind pockets of 1.8 for the screw heads: 6.2 stay for the V-ring, inside 7.0 ±1.0, near its tight end. Ring of 1.5: ideal for the V-ring, but too thin to hide heads of 1.65. Other way: a flat stainless washer of 0.5 on a pierced spacer of 1.8.

- Ring: bore 65.5, outside about 84, 6061 anodised, machined from one side.
- Bed it on the frame with a neutral sealant. This also closes the screw holes round the reducer. No drilling, and it comes off with a wire.
- The V-ring goes on in one piece: take off the foot (12 screws) and the saddle (9 screws). Torques and threadlocker as in steps 12 and 17 of the assembly guide.
- **DEC is the tight one.** The design engineer must check 6.2 with the real parts: nobody has measured the 8.5 on a mount.
- **No shoulder behind the ring on DEC:** the boss of the saddle is bevelled from 64 outwards [3D], and the catalogue wants a support 66.5 wide for type A [R11]. At our speed the ring holds by its own stretch, but it can creep and it accepts less misalignment [X, SKF]. A thin support washer solves it if the height allows; if not, a paint mark and a look once a year.

### Drip ring and skirt: three numbers

| Trap | Figure [calc] | Rule |
|---|---|---|
| Narrow gaps lift water | 0.5: 29 mm. 1: 15. 3: 5 | Gaps of **3 or more**, or full of grease |
| Wind pushes water up | gust of 25 m/s = 390 Pa = 40 mm of water | A lip of 5 does not stop driven rain alone: keep the V-ring behind it |
| **Ice glues the axis** | ice in a skirt of 8 overlap, diameter 90: 15 to 90 N·m, for 28.9 available. On a V-ring lip: 0.6 to 3.8. Ice on aluminium: 0.15 to 3.9 MPa, mean 0.88 [R19] | No closed pocket. Every gap drains in both working positions |

**Positions.** With a vertical RA axis (satellites), the box covers the RA joint, and DEC is horizontal: easy. With a tilted RA axis, water on the foot runs away from the box: good too. But the drops that cling under the sloping face of frame A run down to the joint: the drip ring must catch them and lead them round. **The bad case is the home position of astronomy: saddle on top, water lies on frame B round the DEC joint.** So the rain park position must be "saddle at the side", in the firmware and in the guide.

## 4. Static joints

**The rule that decides:** the 28 M3 and M4 screws (0.3 to 1.0 N·m) hold the box by friction through ten cubes, and without the lateral plates the force on the screws of the frames is about 11 times higher [repo, assembly guide]. A soft layer in these joints removes the clamping. They are also checked once a year, so the seal must not stop a key.

Plate as a band of 10 between screws 86 to 88 apart; "fixed" and "free" are the two limits [calc]:

| Seal | Pressure | Plate of 3 bends by | Plate of 2 bends by | Verdict |
|---|---|---|---|---|
| Closed-cell EPDM foam, 9 wide, 25 % | 40 kPa [R20] | 0.03 to 0.17 | 0.12 to 0.6 | **Good** with foam of 3 thick. 31 N per screw |
| The same, 50 % | 105 kPa [R20] | 0.09 to 0.43 | 0.3 to 1.6 | Good on 3, limit on 2 |
| Solid EPDM of 1, 6 wide, 10 % | about 4 MPa [est] | 2 to 11 | 8 to 41 | **Impossible:** these plates are too thin |
| O-ring cord 1.8 in a groove | 1 to 4 N/mm [est] | 0.1 to 1.8 | 0.3 to 7 | Too soft a plate between the screws |
| Liquid sealant, bead outside the seam | 0 | 0 | 0 | **Good.** To open: cut, clean, new bead |
| Aluminium-butyl roof tape over the seam | 0 | 0 | 0 | **Good and quick,** not pretty. Keep off GPS and Wi-Fi |

- **Best for a box opened once a year:** a second skin (cap or shell) that overlaps the seams like roof tiles, with foam between skin and box, on its own screws. Second choice: beads outside.
- Compress foam by 25 to 50 %. Its set after 22 h at 50 % is up to 35 % [R20]: give it a metal stop, and change it at each opening. No joint of foam ends at the top: overlap on a vertical face.
- **Sealant: never one that smells of vinegar** (acetic: corrodes copper, brass, zinc [X, cameo.mfa.org]). Loctite SI 5699 is sold as an oxime type [X, Farnell], and an oxime sealant can stain and corrode copper in a closed box [X, Wacker N 198]. Near boards: alkoxy silicone or MS polymer, and let it cure with the box open.
- **Under screw heads:** no rubber washer on the 28 screws of the frame, for the same reason as above. A dab of sealant on the head after the yearly check, or let the second skin cover them. On the screws of the kit itself: EPDM-backed stainless washers. We found none in M3 or M4 at a readable price; a nylon washer with a dab of sealant does the job.

## 5. Vent, desiccant, drain

- **Why a vent:** a closed box that cools from 40 to 20 °C in a shower goes down by 6.5 kPa [calc]. Gore: from 7 kPa, repeated cycles make seals leak [X, gore.com]. One litre breathes 64 mL each time; a vent of 450 mL/min [R21] passes that in under a minute.
- **Where:** on a flat **vertical** face, where water does not stand [R21], under the skirt. Hole 12.2 [X], thread M12 x 1.5, or a nut inside.
- **Desiccant: no, not as the solution.** Through one vent, about 0.02 to 0.05 g of water come in per day [calc], so 10 g of silica gel is full in 2 to 4 months. Useful for transport and for the test month.
- **Heat instead:** the box loses about 0.6 W per degree [calc]. **3 W inside keep it 4 to 5 °C warmer, and the air inside near 70 to 75 % when it is 100 % outside.** So leave the electronics powered in winter: free, and better than any bag.
- **Drain:** a hole of 3 holds 10 mm of water by surface tension, 6 holds 5 [calc]. Take **6 or a slot of 10,** at the low point of **each** working position, with a stainless mesh and a small roof. Without drilling: leave 10 mm of a low seam without sealant. An open drain also equalises the pressure, until a drop closes it: that is why the vent stays, for 2 to 8 EUR.

## 6. Finish, screws, corrosion

| Part | What we know | Do |
|---|---|---|
| Plates and frames 6061-T6, bare | The deepest pit after years outside was 0.13 mm in an ASTM study of 1968, and the attack slows after about 2 years [X]. No risk for the strength inland | Bare is ugly, not dangerous. **Order the new parts anodised** |
| Anodising | Type II 10 to 25 µm, Type III 25 to 75 [R22]. Half grows outwards [R23] | 15 to 20 µm, sealed, natural or light grey: less heat in the sun. **It insulates:** keep one bare point under a screw for the earth |
| Price of anodising at JLCCNC | **Not readable** without a quote | Monthly offer: **2 to 7 USD per part, 6061, blasted and anodised included,** up to 200 x 200 x 15 without side work, 20 parts a month [R24]. It refuses parts that are "too simple" and drawings are not sent. Never tried by this project |
| Screws A2 or A4 in aluminium | Small stainless screw, large aluminium: the good case. Limit: aluminium 10 times larger. Water that dries under a head is the risk [R25] | **A2 inland, A4 within 1 km of the sea** [X], with paste under the head |
| Paste | Duralac Green (no chromate), Tef-Gel | Only on screws **without** threadlocker and without a set torque: a paste changes the clamping |
| **S06 class 12.9, S25 class 8.8** | They carry the telescope and the mount. Black steel: they will rust. A2-70 has about 40 % of the yield strength of 12.9 (standard values) | **Never replace S06 by stainless.** Fill heads and wells with grease or wax, look every year, change at the first pit |
| Output ring and hub of the reducer | Bare metal, alloy not known (try a magnet) | Film of corrosion oil or grease outside, water-resistant grease in the gap. No solvent near the seals |
| Corner cubes | Black on the photos; "brass" is written nowhere in the repository | Try a magnet. Dry and coated, no problem in any metal |
| Grease of the reducer in frost | Type not known. Harmonic Drive gives its usual greases for **0 to +40 °C** [R26]. On a very small gear, the drag at -10 °C is about 5 times that at 20 °C [R26] | No fast slew below 0 °C: measure first. The 3 W inside help |

## 7. Printed parts outside

| Plastic | Outside | Water | JLC3DP [R27] |
|---|---|---|---|
| **ASA** | Best choice. After 98 days outside and after 100 h of UV: strength unchanged [R28] | Good barrier with 4 walls | 30 x 30 x 10 to 580 x 480 x 480, ±0.3, wall 2.0 for 100 |
| PETG | Also unchanged after 98 days [R28]; another test under UV-B: -36 % [X] | Leaks by its seams if not coated [R15] | Not offered [repo] |
| PA12 MJF black | No data on sun found: paint it | "Water- and airproof without further treatment", takes up 0.5 % [R29]; a paper of 2018 asks for a coating under pressure [X] | 370 x 276 x 360, wall 1.5 to 2 |
| PA12 SLS | as MJF | Porous skin: varnish it | 250 to 350 wide, by type |
| TPU | Not known in years. Polyether type for water, polyester for sun [X] | Not a seal, see section 3 | 250 x 250 x 300 |

- At home: ASA, **4 walls**, 0.2 layers, flow +5 %, nozzle +5 °C [R30], wall 2.4 or more. No infill seen from outside.
- **Skirts and caps stand on the bed with the axis vertical and the roof down.** The roof is then the solid first layers, and no layer line faces the sky.
- The lip of a V-ring never runs on a print. Leave 0.5 round each metal part.
- A plastic without carbon over GPS and Wi-Fi. Light colour.
- No threadlocker on ASA [repo].

## 8. Tests at home

IEC 60529, IPX4: water from every direction, spray nozzle without shield, **5 minutes at least** [R31], **10 L/min** [R32]. Distance: 300 to 500 mm [X]; one laboratory page says 200 [R32]. Its nozzle is a shower head of 102 with 121 holes of 0.5 [R33]. **A bathroom shower set to 10 L in 60 s in a bucket is close to it.**

| Test | How | Pass |
|---|---|---|
| T1 Leak finder | Vent and drains closed by tape. A 60 mL syringe and a U of clear tube with water. 10 mL per litre of box give 1 kPa = 10 cm of water. Soapy water on the seams. **Never above 2 kPa** | Bubbles found and closed. No figure to reach: a V-ring is not made to hold pressure |
| **T2 Shower** | Boards out. Kitchen paper weighed, talc on the seams inside. 3 positions: RA vertical; RA at 45° with saddle at the side; saddle on top. 5 min each at 30 to 50 cm, both axes moving | 0 g on the place of the boards; under 1 g in all, and it drains |
| T3 Cold shower on a hot box | 45 °C in the sun, then T2 | The same: shows the suction |
| T4 One month outside, without boards | Logger with a memory **inside** (metal stops Bluetooth), one outside. A resistor of 3 W in place of the boards | No drop. Inside under 80 % most of the time with 3 W |
| T5 Frost night | T2 at dusk, below -5 °C | Force to start each axis with a spring balance: at most 2 N·m more than dry at the same temperature [est] |
| T6 Friction and guiding | Spring balance before and after the V-rings; guiding log on the same star field | At most +0.4 N·m; no worse RMS |

**What you may write.** The standard leaves out corrosion, vermin, sun, ice and condensation [R31b]: these are just the dangers of a year outside. So no IP figure says "can stay outside".

- Before the tests: "Designed for rain. Not built, not tested."
- After T2: "**Splash-tested at home by the method of IPX4** (10 L/min, 5 minutes in three positions): x g of water. No laboratory, no certificate. Each mount must do its own test."
- Never: "IP65", "IP67", "waterproof", "maintenance-free". The first digit (dust) stays X.

## 9. To buy

| Item | Qty | Price | Where |
|---|---|---|---|
| V-ring VA-065 **FKM** 58x68x9, Dichtomatik 67037455 | 2 + 2 spare | 10 EUR for one (12 with VAT); 7.13 each from 2, before VAT. In stock, cart open | [R18] |
| Same in NBR, VA-070 as an example | | 3.70 before VAT [X], 123bearing.eu | needs a change every 2 or 3 years [est] |
| Two counterface rings, 6061 anodised | 2 | 2 to 7 USD each if the monthly offer takes them [R24] | JLCCNC |
| Vent M12, Delock 60479 or 60480, IP67/68, two pieces | 1 | **2.10 (black) or 3.60 (grey) with VAT.** The page does not name the membrane | [R34] |
| Or AGRO M12x1.5, membrane, IP66/68/69K | 1 | 8.30 with VAT | [R35] |
| EPDM foam 40 x 3 x 10 m, adhesive, -40 to +100 °C | 1 | 10.37 [X] | [R36] |
| MS polymer cartridge 290 mL | 1 | 7.49 to 13.90 [X] | DIY shops (Brico Dépôt, Bricoman, Castorama) |
| Or Loctite SI 5699, 80 mL | | 19.95 with VAT | [R37] |
| Aluminium-butyl tape 50 x 5 m; 100 x 10 m | option | 12.59; 36.90 [X] | ManoMano; Brico Dépôt |
| Duralac Green 115 mL, or Tef-Gel 10 g | 1 | 29.00 (this shop ships in Germany only) [R38]; 21.95 [X] | |
| ACF-50, 369 g | 1 | 19.50 [X] | wemoto.fr |

**Seals and consumables: about 100 EUR without shipping** [calc from the table]. That is a third to two thirds of the budget; the pastes and sprays, about half of it, serve for several mounts. AliExpress: V-rings and vents exist there, but no price could be read with certainty.

## 10. Not known

- Real play and runout of the 64.0 ring, and the 8.5: nobody has measured them. Alloy of the ring.
- Friction of a V-ring at 1.3 mm/s and below: the catalogue curve starts near 1 m/s. Our figure extends it. **T6 decides.**
- The text of IEC 60529 for distance and acceptance: not read, only its scope.
- Life of the V-ring outside, of ASA beyond 98 days, of TPU: no data of several years found.
- JLCCNC price of anodising; whether its offer accepts a ring of 2.3 with floors of 0.5.
- Grease inside the ZXK17-100 and its drag in frost.

## Sources read

R1 dxengineering.com/parts/YSU-G-800DXA-OB · R2 pa0o-jaap.blogspot.com/2025/11/prevent-your-yaesu-rotor-g-1000dxc-g.html · R3 woo.gpscentral.ca/wp-content/uploads/Yaesu_G-5500_IM.pdf · R4 mail.amsat.org/archives/pipermail/amsat-bb/2018-July/068799.html and 068841.html · R5 community.libre.space/t/mk-ii-rotor-question-about-shaft-seals/8518 · R6 community.libre.space/t/weatherproofing/1779 · R7 cnx-software.com/2026/03/13/discovery-drive-esp32-s3-based-azimuth-elevation-rotator-for-satellite-dishes-and-sdr-antennas/ · R8 hamradiooperator.blogspot.com/2014/05/yaesu-g-5500-elevation-rotator-repair.html · R9 community.libre.space/t/satnogs-rotator-long-term/7956 · R10 gore.com/resources/faq-gore-protective-vents
R11 allsealsinc.com/rotary_seals_vrings.pdf (Trelleborg catalogue, April 2007: fig. 54, tables of types A, S, L) · R12 allsealsinc.com/skf/skf_VRINGS.pdf · R13 nfc.arizona.edu/sites/default/files/2022-02/parker_o-ring_handbook.pdf (section 5.11, fig. 5-9; fluid table) · R14 medias-at.schaeffler.com/en/sealing-of-the-bearing-positions · R15 blog.prusa3d.com/watertight-3d-printing-part-2_53638/ · R16 cdn.skfmediahub.skf.com, PUB SE/P8 20074 · R17 fst.com, dichtomatik_v-rings.pdf · R18 sealingtechnologies.eu/v-ring-va-065-suitable-for-shaft-63-68-58x68x9-60-fkm-fp603401-dichtomatik-67037455
R19 ntrs.nasa.gov/citations/20200001019 · R20 cdn.shopify.com/s/files/1/2193/8595/files/sab_sponge_rubber_spec_sheet.pdf (EPDM/neoprene blend) · R21 kr.gore.com, gore-ptv-screwin-datasheet-en.pdf · R22 jlccnc.com/blog/how-to-anodize-aluminum · R23 jlccnc.com/blog/black-anodizing-aluminum · R24 jlccnc.com/events/monthly-cnc-prototyping-subsidy and /help/article/special-deal-design-guidelines · R25 assda.asn.au/publications/technical-faqs/galvanicdissimilar-metal-corrosion · R26 humanoid.guide/grease-lubrication-humanoid-robot-joints/ (quotes Harmonic Drive)
R27 jlc3dp.com/help/article/3d-printing-design-guideline · R28 pmc.ncbi.nlm.nih.gov/articles/PMC10146359/ · R29 protolabs.com/media/2u3dih2x/pa12-black-en-11_14_24.pdf · R30 help.prusa3d.com/article/watertight-prints_112324 · R31 en.wikipedia.org/wiki/IP_code · R31b nema.org, ANSI/IEC 60529-2020 contents and scope · R32 dlsemc.com/ipx3-and-ipx4-spraying-water-and-splashing-water/ · R33 its-gmbh.de, iTS_technical-description_spray-nozzle_IPX3_X4_2025.pdf · R34 reichelt.com/de/en/shop/product/ventilation_plug_m12_grey_2_pcs-371155 · R35 reichelt.com/de/en/shop/product/pressure_compensating_element_m12x1_5-285020 · R36 auchan.fr, "mousse noire adhésive caoutchouc EPDM 40x3mm" · R37 klium.nl/en/loctite-5699-silicone-sealant-grey-80ml-tube-2061022-156436 · R38 sailtec.de, Duralac Green
