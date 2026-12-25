# Polar Base – controller box and wiring of the motor kit

*[En français](controller.fr.md) · [All kits](../kits/README.md)*

The motor kit of the [Polar Base](README.md) is optional. By hand, the base works without any of this. This page covers the electric half of the kit: one bought board drives the two motors, azimuth and altitude. The board is a **FYSETC E4** (ESP32 processor and TMC2209 drivers). It sits in a printed box, strapped to a tripod leg. Three end switches on the base are meant to cut the 12 V of the motors before the metal stops. KStars and N.I.N.A. talk to it by USB or Wi-Fi: KStars with its driver OAPA, N.I.N.A. with the plug-in Three Point Polar Alignment (TPPA).

<img src="pictures/box-open.png" width="760" alt="The open box: E4 board, relay in its socket under two cable ties, fan under the lid. On the short side the round motor sockets AZ and ALT, the main switch and the cable gland. On the long side the START button and the socket END">

<img src="pictures/box-closed.png" width="760" alt="The closed box with its four strap ears, air grille, and the marks AZ, ALT, ON, 12V, START, END and USB on the lid">

> [!IMPORTANT]
> **Designed and calculated, never built or tested.** The box was never printed. The wiring and the end switches were never tried. Have your 12 V wiring checked by a qualified person.

> [!WARNING]
> **The [firmware](firmware/README.md) is written, but it has never run on a real board.** It compiles for both board versions, and it was tried in a simulator on a computer, with the real driver of KStars 3.8.6. It knows the ends of travel only if you tell it where the base stands. The [end switches](#end-switches) and the main switch stay your protection: stay beside the base, with a hand near the main switch.

## Before you buy: which board version?

> [!CAUTION]
> **Ask for the version before you order.** The firmware has one build for a board **V1.3** and one for a **V1.0**. With the wrong one, the settings of the motors do not reach the drivers. The maker's page still gives V1.0 as the latest version, and we have seen no drawing of a V1.3.

The version is printed large in the middle of the board, for example "E4 V1.0".

| | V1.0 | V1.3 |
|---|---|---|
| Where our facts come from | drawing, schematic and photo of the maker | only the name and one pin, in the source of OAPA. We found no drawing and no schematic |
| Serial line to the drivers | GPIO 21 and 22, **and two jumper caps** that join SCL and SDA to the pins beside them, near the ESP32 | GPIO 15, as in OAPA 1.3.7 |
| Build of the firmware | `hemy_base_e4_v10` | `hemy_base_e4_v13` |
| Small resistors beside the motor sockets | the schematic says 0.22 Ω. The photo looks like 0.11 Ω, but it is blurred | not known |
| Works from the USB cable alone | no | not known |

**Ask the seller before you order:**

> Which version is printed on the board, V1.0 or V1.3? Please send a photo of the board you will ship. Are the resistors beside the motor sockets marked R110 or R220? Is the antenna on the board?

- R110 means 0.11 Ω, R220 means 0.22 Ω. Read your own board. The firmware counts with 0.11 Ω. With R220, change `HEMY_R_SENSE=0.11f` to `0.22f` in `platformio.ini` before you compile: otherwise the motors get about half of the current.
- With R220, the drivers cannot give more than 0.96 A rms: the setting of 1400 mA for 10 to 15 kg is not possible.
- To compile and load the firmware, follow [its page](firmware/README.md#compile-and-load).

## Measure the board and the bought parts

The box was drawn from the maker's drawing of the board marked V1.0. The holes of a V1.3 may be elsewhere. **The order of work: know the version, buy, measure, then print.** All the sizes are at the top of [`controller_box.py`](cad/controller_box.py).

| Size | In the box | Where it comes from |
|---|---|---|
| Board | 90.0 × 67.0 mm | figure on the maker's drawing |
| Holes | 4 of 3.2 mm, on 83.5 × 60.5 mm | figure on the maker's drawing |
| USB socket, USB-B | middle at 13.8 mm from the edge of the MOT connectors | figure on the maker's drawing |
| USB socket and antenna stick out of the board | 2.1 and 6.1 mm | read by eye on the drawing, ± 0.5 mm |
| Place of the connectors and drivers | see the picture | read by eye on the drawing, ± 0.5 mm |
| Board thickness | 1.6 mm | **assumed** |
| Height of the parts and plugs above the board | 15 mm at most, 16 mm free under the fan | **assumed** |
| Moulded end of your USB-B plug | opening 18 mm wide, 15 mm high at full width | **assumed** |
| Holes for the sockets AZ, ALT and END | 12.3 mm | 12 mm on a shop page |
| Hole for the gland | 12.8 mm | 12.5 to 12.7 mm on shop pages |
| Hole for the main switch | 6.3 mm | **assumed** |
| Hole for the START button | 12.3 mm. The button may be 17.5 mm wide outside and 22 mm deep behind the wall | hole 12 mm on a shop page, depth **assumed** |
| Relay | 28.5 mm wide and high at most | data sheets: 22 to 26.2 mm |
| Socket of the relay | 34 mm wide and 28 mm high at most. **Relay and socket together: 52 mm long at most** | data sheets, the length together is **assumed** |
| Hole for the inserts | 4.0 mm | **assumed**, follow the maker of your inserts |

## Parts and price

Prices are **estimates, not quotes**, in EUR with VAT, for one kit. "Seen" means that a shop page or a search result showed this price on 24 December 2026.

### Parts on this page

| Part | Quantity | Est. EUR | Note |
|---|---|---|---|
| FYSETC E4 board, with the antenna on the board | 1 | 33 | 20 to 47 EUR in search results, 104 EUR at one reseller. Stock not checked |
| Fan 40 × 40 × 10 mm, **12 V**, 0.1 A at most | 1 | 6.5 | 4 to 14 EUR seen |
| Heat sink 9 × 9 × 5 mm, with thermal tape | 2 | 1.5 | for the drivers X and Y. Some boards come with them |
| Round cable 2 × 0.75 mm² (18 AWG), 1.5 m, in-line MINI fuse holder, 3 A fuses, plug for your battery **that fits only one way round** (XT60 or car plug, never clips) | 1 set | 10 | |
| Round cable 4 × 0.35 mm², 5 mm outside at most, 0.6 m per motor | 1.2 m | 3 | the lead sold with the motor may do |
| Round connectors GX12, socket and plug: **4 pins** for azimuth, **5 pins** for altitude | 1 + 1 | 3 | a different number of pins, so you cannot swap the motors |
| Main switch: miniature on-off switch, M6 neck, 3 A or more in DC | 1 | 1.5 | |
| Cable gland PG7, for cables of 3 to 6.5 mm | 1 | 1 | |
| USB cable, A to B, 2 to 3 m | 1 | 4 | |
| Hook-and-loop straps 25 mm, foam strip 3 to 5 mm | 2 + 1 | 2 | |
| Brass inserts M3, 5.7 mm long, 4.6 mm outside | 8 | 1.5 | 4 for the board, 4 for the lid |
| Screws M3: 4 of 8 mm (board), 4 of 10 mm (lid), 4 of 16 mm with nuts (fan) | 12 | 1 | |
| JST-XH leads, 4 pins, 2.54 mm, 0.35 mm² (22 AWG), **200 mm or longer** | 2 | 1 | from MOT X and MOT Y to the sockets |
| Car relay, **12 V**, 30/40 A, 4 blades, with its plug-in socket. **Coil of about 85 Ω: measure 75 to 95 Ω between the blades 85 and 86** | 1 | 5 | not a small relay for circuit boards: its coil takes too little current for the contacts of the end switches |
| START button: closed only while you push it. 12 mm hole, 12 V, 0.5 A or more | 1 | 2 | |
| Round connector GX12, socket and plug, **2 pins** | 1 | 1.5 | for END. It does not fit into the motor sockets |
| In-line plugs with 2 pins (JST-SM) | 2 pairs | 1.5 | one for each switch lead |
| Diode 1N4007 (3), resistor 330 Ω, 2 W (1), resettable fuse (PTC) of 0.4 A hold, 0.8 A trip, 30 V or more (1) | 1 set | 1 | D2 and two spare, R1, F2 |
| Cable 2 × 0.25 mm² (3 m), glue-lined heat-shrink, cable ties: 2 of 200 mm, 4.8 mm wide at most, and some of 2.5 mm | 1 set | 4 | leads of the end switches |
| PETG or ASA for box and lid, 161 g if printed solid | – | 4 | calculated from the model |
| **Sum of this page** | | **88** | |

### The whole motor kit, each part counted once

| Group | Est. EUR |
|---|---|
| Parts on this page | 88 |
| 3 end switches Omron D2SW-3L2H, with their small screws and nuts | 22 |
| 2 motors NEMA 17, 40 mm long, **0.40 N·m or more, 1.5 A**, shaft 5 × 24 mm with a flat | 28 |
| 2 pulleys GT2, 20 teeth, bore 5 mm, for a belt 6 mm wide | 6.4 |
| 2 closed belts GT2, 6 mm wide: 200 mm (altitude) and 180 mm (azimuth) | 7.1 |
| Screws of the motors, covers and azimuth pulley | 3 |
| Filament for the belt covers, the azimuth pulley, the tension hook and the parts of the end switches | 1.5 |
| Shipping of two or three orders (assumed) | 21 |
| **Motor kit, all in** | **about 177** |

- Do not add the 88 EUR to the 177 EUR: they are inside.
- The end switches with their relay, button, plugs and cable are 38 EUR of the 177. A spare switch costs about 6 EUR more: it fits at all three places.
- The range is wide: 120 to 335 EUR.
- Not in the price: the 12 V battery or supply, the PC, the tools.
- **Motors:** take 1.5 A motors. Many cheap motors of the same size give 0.40 N·m only at 1.7 A. They work, with less margin: see [the table of currents](#set-the-motor-current).

## Print the box

| Part | File | On the bed |
|---|---|---|
| P13, box | [STEP](step/HEMY%20Polar%20Base%20-%20Controller%20box.step) · [STL](stl/HEMY%20Polar%20Base%20-%20Controller%20box.stl) | floor down |
| P14, lid | [STEP](step/HEMY%20Polar%20Base%20-%20Controller%20lid.step) · [STL](stl/HEMY%20Polar%20Base%20-%20Controller%20lid.stl) | **outer face down**, as it is in the file |

- Size: 180 × 89 mm, 113 mm over the strap ears, 38.4 mm high with the lid. It fits an Ultimaker 2, S7 or S8.
- PETG, or ASA if the box stays in the sun. Layers 0.2 mm, 6 walls of 0.4 mm, **no support**. No carbon or metal in the filament: the Wi-Fi antenna is behind the wall.
- The side holes have a small pointed roof, so they print without support. The flat bridges are 5 mm at most.
- Melt the 8 inserts in with a soldering iron, straight, flush with the plastic.

## Wiring

<img src="pictures/wiring.svg" width="900" alt="Wiring diagram: 12 V source, 3 A fuse, gland, main switch, relay with diode D2, resistor R1 and small fuse F2, START button, E4 board, fan, two motor sockets with two motors, socket END with the three end switches in series, USB or Wi-Fi to the PC">

> [!CAUTION]
> - Do all the wiring with the 12 V **and** the USB unplugged.
> - **Never plug or unplug a motor with the 12 V on.** It can destroy the driver. Never put a switch in a motor wire.
> - We found nothing about a protection against reversed polarity on this board. Treat it as **not protected**: check + and − with a multimeter. The fuse and the main switch are in the + wire only. With + and − swapped, the battery current can go through the USB cables and the PC, and this fuse does not stop it.
> - The base has **its own 12 V cable and its own fuse**. Never feed the mount or the saddle through this box, and never take the 12 V of the base from the saddle.

| From | To | Wire |
|---|---|---|
| Source + | 3 A fuse, less than 20 cm from the + | 0.75 mm², red |
| Fuse | through the gland, to the main switch | 0.75 mm², red |
| Main switch | relay, blade **30** | 0.75 mm², red |
| Relay, blade **87** | E4 `PWR IN`, **Vin**: the screw nearest the corner of the board | 0.75 mm², red |
| Source − | through the gland, to E4 `PWR IN`, **GND**: the second screw | 0.75 mm², black |
| Relay, blade 30 | START button, first terminal | 0.25 mm² |
| START button, second terminal | resettable fuse **F2**, then socket **END** (2 pins), pin 1 | 0.25 mm² |
| Diode **D2** | from E4 `Vin` to the joint of START and F2. **Its ring is on the side of START and F2** | – |
| Socket END, pin 2 | relay, blade **86** | 0.25 mm² |
| Relay, blade **85** | E4 `PWR IN`, **GND** | 0.25 mm² |
| Resistor **R1**, 330 Ω, 2 W | across the blades 85 and 86, either way round | – |
| Relay, blade 87a, if there is one | nothing. **Insulate it:** it carries 12 V when the relay is off | – |
| Fan, red and black | E4, block of 2 × 3 pins beside MOT X: red on `24V`, black on `GND` | fan wires, 2-pin plug |
| E4 `MOT X`, pins A2, A1, B1, B2 | socket **AZ** (4 pins), pins 1, 2, 3, 4 | JST-XH lead |
| E4 `MOT Y`, pins A2, A1, B1, B2 | socket **ALT** (5 pins), pins 1, 2, 3, 4. Pin 5 stays free | JST-XH lead |
| Plug AZ, pins 1 and 2, then 3 and 4 | azimuth motor, first coil, then second coil | 0.35 mm² |
| Plug ALT, pins 1 and 2, then 3 and 4 | altitude motor, first coil, then second coil | 0.35 mm² |
| Plug END, pin 1 | in-line plug **east**: switch AZ− (COM and **NO**), then switch AZ+ (COM and **NC**) | 0.25 mm² |
| Back from the plug east | in-line plug **west**: switch ALT (COM and **NC**), then END, pin 2 | 0.25 mm² |
| E4 USB-B | PC | USB cable |

- The pins marked `24V` carry the voltage of your source, so 12 V here. The other outputs next to `PWR IN` (`HEATER`, `HOTBED`) stay empty, and so do `MOT Z`, `MOT E` and the end-stop inputs.
- **Find the two coils of each motor with a multimeter:** about 2 to 3 Ω inside a coil, no contact between the two coils. Red with blue and green with black is common, but do not trust the colours.
- Wire the fan to these pins and not to the `FAN` socket: the firmware does not drive that socket. So the fan runs as long as the board has its 12 V: **the fan shows you the state of the relay.**
- Turn the main switch so that ON is toward the lid, where the mark is. Mark it red, and try to find it in the dark, with gloves, all cables plugged in.
- Make every joint inside the box as short as you can, with heat-shrink tubing. No wire may touch the fan blades.
- Strip the sheath of the 12 V cable right behind the gland.
- **Relay:** measure the bare coil first (75 to 95 Ω), then solder R1. With R1 the meter shows about 61 to 74 Ω. R1 makes 0.4 to 0.6 W of heat (calculated): leave it free in the air, away from the printed plastic. Lay the relay on its rails, with its socket toward the START button. One cable tie round the relay, one round the socket. **Heads of the ties at the side, never on top:** only 1.8 mm are free under the lid.
- The lead from END to the two in-line plugs is a Y, with its two branches in series: see [Prepare the end switches](README.md#prepare-the-end-switches). The two in-line plugs may be swapped.

**How the end switches cut the power**

1. The 12 V of the board goes through the relay. START pulls the relay in. Then the relay holds itself, through D2 and the three switches.
2. A switch that opens, a pulled plug or a broken wire makes the relay drop. Board, fan and both motors lose the 12 V.
3. Nothing starts again by itself. Only START brings the 12 V back, and only when all three switches are closed.
4. **Push START, then let go.** Never hold it, never wedge it. With a good D2 it does not bypass the end switches.

### Put the box on the tripod

1. Stick two strips of foam on the back of the box, across it. They hold it on the leg and leave the air slots free.
2. Put it on a leg with the **sockets up and the USB down**, lid to the outside. Pass the two straps through the ears and around the leg.
3. Not on the leg toward the pole: the counterweight of the Counterweight kit is above it. Check that the telescope never reaches the box.
4. Leave a loop in each motor cable. Do the same with the two leads of the end switches. The plug of the altitude motor points to the west, the plug of the azimuth motor to the north. The altitude plug and its bend may stand out 10 mm at most: tie the cable down along the motor. No cable may pull at 20° or 65° of latitude, nor at both ends of the azimuth travel. The cables are not drawn in the 3D model.
5. The box is **not rainproof**. Bring it in with the mount.

## Set the motor current

Set the load once, on the `Base` tab of the [page of the board](firmware/README.md#the-page-of-the-base): **up to 10 kg** or **10 to 15 kg**. The board keeps it. This sets the current of both motors, 10 % hold, and the way it goes round [the dead zone](#the-dead-zone-when-you-reverse). A new board starts with "up to 10 kg".

The values come from the torque calculation of the base, with a gust of 30 km/h. Margin 1.15 is our goal.

| Telescope | Arc brake of the base | Run current, both motors | Fan | Margin in altitude, worst latitude: 1.5 A motor / 1.7 A motor | Margin in azimuth |
|---|---|---|---|---|---|
| **up to 10 kg** | light setting | **1000 mA** | not needed, but it runs | 1.29 / 1.13 at 9.5 kg | 1.43 / 1.26 |
| **10 to 15 kg** | heavy setting | **1400 mA** | **needed** | 1.43 / 1.26 | 2.00 / 1.77 |

- The azimuth values are for sliding washers with a friction of 0.06. With a friction of 0.10, 1000 mA gives only 1.04 in azimuth, and 1400 mA gives 1.45. **If the azimuth motor loses steps on a cold night, set 1400 mA for azimuth.**
- With a 1.7 A motor and a telescope near 10 kg, set 1100 mA.
- With the Vixen option (mount 43 mm higher, 10 kg at most), the altitude margin at 20° of latitude falls to 1.19 with a 1.5 A motor. With a 1.7 A motor it is 1.05: set 1100 mA.
- Never set more than the current on the label of the motor. Above 15 kg nothing is calculated. The base itself takes 15 kg only up to about 55° of latitude, and about 14 kg at 65°.
- With the arc brake open, the altitude margin is larger: 1.50 at 1000 mA with 9.5 kg, 1.87 at 1400 mA with 15 kg (1.5 A motor).

### KStars and N.I.N.A. do not change the motors

Both programs send a run current and a hold current each time they connect, often 600 mA. The public OAPA firmware obeys. With 600 mA the altitude motor can stall: the margin is 0.6 to 0.8. **This firmware answers "ok" and keeps its own values.** So you can leave the fields for current, hold and microsteps as they are.

You can still set another current between 400 and 1500 mA on the page of the board. More is refused.

- The values are in mA **rms**. 1000 mA rms is 1.4 A at the peak, 1400 is 2.0 A. The highest value the drivers can give with 0.11 Ω sense resistors is 1.77 A rms.
- The hold current can be low, because the screws hold the base alone. At 1400 mA and 10 %, each motor makes 0.1 W of heat. At 50 % it makes 2.3 W (calculated).
- **Why the fan:** Watterott, who sells TMC2209 modules, says that a small heat sink is enough up to 1 A rms only, and that a fan is needed above. No figure was found for the E4 board. So do the heat test below.

### One axis at a time

Current from the 12 V (calculated: 2.3 Ω per coil, warm motor, 2 W per driver at 1.5 A assumed, with 0.17 A for the relay and R1):

| Run current | One motor turning | Both motors turning |
|---|---|---|
| 1000 mA | 0.9 to 1.1 A | 1.6 to 1.8 A |
| 1400 mA | 1.5 to 1.7 A | **2.7 to 3.0 A: too close to the 3 A fuse** |

- **The 3 A fuse is made for one motor at a time.** Never fit a bigger fuse to hide this.
- The firmware never turns both motors together. When KStars asks for both axes, it moves azimuth first, then altitude.

## Ratios and steps

One closed belt per axis goes from the motor straight to the screw. The screw has a pitch of 1.0 mm. 16 microsteps make 3200 steps for one motor turn.

| | Azimuth | Altitude |
|---|---|---|
| Teeth, wheel to motor | 48 to 20 | 90 to 20 |
| **Ratio** | **2.4** motor turns for one turn of the hand wheel | **4.5** |
| One motor turn at the telescope | 16.4 arcmin | 8.7 arcmin at 48° |
| One full step (200 per turn) | 0.08 arcmin | 0.044 arcmin |
| One microstep (1/16) | 0.005 arcmin | 0.003 arcmin |
| Motor steps for 1 arcmin | 195 in the middle, 199 at the ends | 322 at 20°, 367 at 48°, 384 at 65° |

**The firmware does this calculation itself.** It knows the geometry of the base, so the scale that KStars and N.I.N.A. see is the same everywhere:

| | Azimuth | Altitude |
|---|---|---|
| **Units per arcmin** (`Calibration`, `Calibration Factor`) | **300** | **300** |
| Speed at 2000 units/s | 6.7 arcmin per second | 6.7 arcmin per second |

Type 300 and 300 once, in KStars or in TPPA, **before the first alignment**. Keep the speed between 1000 and 2500: 2000 is a good value. Do not use the automatic calibration of the programs: nothing is left to calibrate.

The microsteps are much finer than what the base can follow. The limit is the friction: see [the dead zone](#the-dead-zone-when-you-reverse).

## First power-up, without load

Telescope off, mount off. **Motors on the table, not on the base.**

1. **Prepare the end switches.** Plug both switch leads and the plug END in. The roller of the switch AZ− hangs free on the table, so its contact is open: hold its lever pressed with a rubber band. **Take the band off before the block P15 goes on the base.**
2. Multimeter, 12 V and USB unplugged, main switch ON: no contact between + and − at the fuse holder. Measure also between Vin and GND of the board: no lasting contact (a short beep is only the capacitors). Then hold START and measure at the fuse holder again: about 62 to 75 Ω, the relay coil with R1. Near 0 Ω means a short circuit. Look at the ring of D2 once more.
3. Leave the motors and the USB unplugged. Bench supply on 12 V, limited to 1 A, or your battery with the fuse. Main switch ON. **The fan must stand still.** **Measure + on the blade 30 of the relay before the first push on START:** with + and − swapped, the relay would feed the board the wrong way round.
4. **Push START, let go.** The relay clicks, the fan runs and goes on. Check: + on Vin, the fan blows **into** the box, nothing heats, nothing smells. If the relay rattles on a bench supply, its limit is too low: use the battery with the fuse.
5. Test the circuit of the end switches, before any motor is plugged in:

   | Do this | Must give |
   |---|---|
   | Press the lever ALT | the fan stops |
   | Keep it pressed, push START | the fan stays still, **also while you hold START** |
   | Let go of the lever | the fan stays still until you push START |
   | The same with the lever AZ+ | the same |
   | Take the rubber band off the lever AZ−, then put it back | the fan stops, and stays still |
   | Pull each in-line plug, then the plug END | the fan stops each time |

   If not: see [What you see, what it means](#what-you-see-what-it-means).
6. Main switch OFF. [Load the firmware](firmware/README.md#compile-and-load) with the PC, with the build of **your** board version. A V1.0 gets no power from the USB cable (read in its schematic): switch ON and push START first. For a V1.3 we do not know.
7. Main switch OFF, wait 10 s, plug in both motors, main switch ON, START.
8. **Bench mode.** It turns the motors slowly, at 600 mA, **without soft limits**. Use the page of the board, or the small program `hemy_base.py` with these words (its page tells you [how to start it](firmware/README.md#the-small-program)). If a motor shakes and does not turn, switch off: one wire of a coil is in the wrong place.

   | Send | Must give |
   |---|---|
   | `status` | a line `drivers: ok`. `not-read` or `lost`: see below |
   | `service on` | `ok` |
   | `motor x 1` | exactly one turn of the **azimuth** motor, in about 6 s |
   | `motor y 1` | exactly one turn of the **altitude** motor |

   **Two turns instead of one mean that the settings do not reach the drivers.** Do not go on: see [the board version](#before-you-buy-which-board-version). With `drivers: not-read` and one exact turn, the settings arrive but the board cannot read the drivers. The motors work, but the firmware then sees neither their heat nor a power cut, and it asks you to confirm the position at each start.
9. Send `service on,1000`, or `1400` for the heavy setting. Same moves. The motor must be much harder to stop by hand (pinch the bare shaft with two fingers: no pulley, no cloth, no glove).
10. **End switches with a turning motor.** Still on the table: send `motor x 10` and press the lever ALT. The motor and the fan must stop, and after a few seconds `status` must say `drivers: lost`. Push START, wait 10 s, and do the same with `motor y 10` and the lever AZ+.
11. **Heat test.** Lid closed, one motor turning to and fro for 5 minutes at your current (`motor x 10`, then `motor x -10`). Switch off, open, and measure the heat sink: it should stay below 70 °C (our limit, an assumption). Hotter, or if the motor stops by itself: larger heat sink, or less current. Then leave the relay on for 30 minutes and measure the relay and R1: 60 °C at most where they are close to printed plastic (our limit, an assumption). Keep F2 away from the plastic too: it gets hot when it trips.
12. Close the lid. Only now fit the motors and the end switches on the base: see [the motor kit](README.md#motor-kit).

## End switches

Three identical switches guard the four ends of travel. Each one opens before the metal stop and **is meant to stop both motors**. All the figures are calculated on the 3D model. Nothing was built or tested.

<img src="pictures/end-switch-trips.png" width="900" alt="The four trip points. Altitude: the ramps at both ends of the cam P18 push the roller of the switch. Azimuth plus: the edge of the tripod plate B01 pushes the roller. Azimuth minus: the roller falls off the same edge">

| End | Switch | Opens at | Metal stop | You set it, in turns of the wheel before the metal | Still left after all errors |
|---|---|---|---|---|---|
| Altitude, low | ALT, pushed by the cam P18 | about 20.4° | 19.7° | **1 turn** | 0.42° |
| Altitude, high | the same switch, other end of the cam | about 64.7° | 65.3° | **1 turn** | **0.22°** |
| Azimuth plus: base turned **clockwise**, seen from above | AZ+, pushed by the edge of B01 | about +7.8° | +8.29° | **¾ turn** | 0.25° |
| Azimuth minus: base turned **counter-clockwise** | AZ−, its roller falls off the edge of B01 | about −7.6° | −8.29° | **1 turn** | 0.35° |

> [!NOTE]
> The marks AZ+ and AZ− count like the compass and like OAPA: **AZ + turns the base clockwise, toward the switch AZ+**. Only the 3D model and the CAD files count the azimuth the other way.

**What they do not do**

- They do not replace the main switch. It stays the emergency stop, and somebody stays beside the base.
- They do not stop your hand: with the wheels you can still go to the metal.
- **They do not see their own faults:** a relay with a welded contact, the two wires of END crushed together, a cam or a block that has slipped, a broken lever. Only the tests on this page find these.

### Set the end switches

Once, with the switches on the base ([steps 12 and 13](README.md#fit-it) of the motor kit). **Telescope and counterweight off, 12 V and USB unplugged.** 1.5 mm key for the M2 screws, tightened lightly. Pull the in-line plugs apart and put a multimeter with a beeper on the side of the switches: plug **west** for ALT, plug **east** for AZ+ and AZ−. It beeps while the contacts are closed. Turn the wheels gently near the metal.

**First slide ALT and AZ+ back as far as they go:** ALT away from the cam, AZ+ away from the plate B01. AZ− is already fully to the west and its height is set: do not loosen it yet. **Then come to each point from the middle:** a contact that has opened closes again only ½ to 2 turns further back (calculated).

1. **Altitude, low end.** Turn down to the metal. Go back 3 turns, then down again 2 turns. You are now **1 turn** before the metal, and it beeps. Slide the switch ALT toward the cam until the beep stops. Tighten its two screws.
2. **Altitude, high end.** Come from the middle and turn up until the beep stops. From there, count the turns to the metal. It must be **1 turn** too, ± ¼. If not, the cam P18 must turn a little on the pivot screw:
   - More than 1 turn: loosen the screw of the cam, hold the cam still, turn the wheel **up** by half of the difference, close the screw. Less than 1 turn: the same, but turn the wheel **down**.
   - Slide ALT back and do 1 and 2 again.
   - When both ends are good, tighten the screw of P18 until you cannot turn the cam with two fingers on its pointer. The slit of P18 must not be closed. Then paint a line across the notch of the cam and the head of the pivot screw.
3. **Azimuth plus.** Turn the base clockwise to the metal. Go back 3 turns, then clockwise again 2 ¼ turns: **¾ turn** before the metal. Slide the switch AZ+ toward the plate B01 until the beep stops. Tighten, and **hold each nut from below with the thin 4 mm spanner**: nothing else holds it. The base must stand on its tripod or on blocks, because the nuts are only 2 mm above the tripod plane.
4. **Azimuth minus.** Turn the base counter-clockwise to the metal. Go back 3 turns, then counter-clockwise again 2 turns: **1 turn** before the metal. Loosen the screws of AZ− only a little. **Hold the switch down on its pencil line** and slide it to the east until the beep stops: its lever pushes it up, and only 0.35 mm are in reserve. Tighten. Turn back to the middle: **it must beep.** No beep means that the height is lost: take P15 off and set the [height of AZ−](README.md#prepare-the-end-switches) again.
5. **Check all four ends, twice.** Come from the middle, and count the turns from the click to the metal. Good: ¾ to 1 ¼ turn, and ½ to 1 turn for AZ+. Outside: set it again. **Write the four values down.**
6. Try AZ− 20 times by hand: past the click, then back. The roller must climb back onto B01 each time, and the beep must come back. Its reserve is very small by calculation. If it hangs, do not use the motors.
7. Paint a line across P15 and the east cheek, and a dot from the head of each M2 screw onto the part beside it. A broken line shows later that something has slipped.
8. Plug the leads together. Tie them down.

No beep at the point where you want to set a switch, although it is fully back? Then your switch differs too much from the one that we drew. Measure it, and [print the parts again](README.md#printed-parts).

### Test them with power

Telescope and counterweight still off. After the setting, do **tests 1 and 2 before the [direction check](#direction-check), and test 3 after it**.

1. Do the [evening test](#every-night).
2. **All four ends, without a motor.** Main switch OFF. Turn one wheel by hand past the click. Main switch ON, push START: the fan must stay still. Main switch OFF, turn back. Do it at each end. This is the only test for AZ−, because you cannot press its lever.
3. **With the motors,** one end after the other:
   - Main switch OFF. By hand, turn to the metal, then back by the value that you wrote down **plus 2 ½ turns**. Mark the wheel.
   - Main switch ON, START. Send `service on`: 600 mA, so a push of less than half of that at 1400 mA. If the motor does not turn with it, send `service on,1000`.
   - Drive toward the end with `turn x 3`, `turn x -3`, `turn y 3` or `turn y -3` (turns of the hand wheel, about one in 15 to 29 s), one hand on the main switch. After about 2 ½ turns of the wheel, the motor and the fan must stop.
   - **If the wheel has turned 2 ¾ turns and the motor still runs, main switch OFF at once:** the metal is only ¼ to 1 turn further. Do not use the motors before you have found the fault.
   - Main switch OFF, then count the turns to the metal: at least ½ turn must be left.
   - After the last end, send `service off`, put the base back on its marks and send `middle` with the latitude: see [Tell the base where it stands](#tell-the-base-where-it-stands).

**Telescope and counterweight off: do test 2 again once a month, after a shock and after each blown fuse.** It goes past the end switches, and at the high end the altitude belt can come into the space of the telescope. When you have taken off P05, P15 or P18, set that switch again and count its turns.

### After a trip

1. Both motors and the fan are off. The COM port may disappear. The telescope does not move: the screws and the brakes hold it.
2. Main switch **OFF**.
3. Which end? Look at the latitude pointer, and at the side to which the base is turned.
4. Turn that wheel by hand away from the stop: 1 turn, but 2 to 2 ½ turns at the high end of the altitude (calculated).
5. Main switch ON, push START, let go. If the fan does not start, turn a little further.
6. Put the base on its marks and [tell it where it stands](#tell-the-base-where-it-stands). The firmware has seen the power cut, and it refuses to move until then.
7. Find out why the motor went so far before you go on.

### What you see, what it means

| You see | It means | Do this |
|---|---|---|
| The fan runs as soon as the main switch is ON, without START | the contact of the relay is welded, or START is stuck | do not use the motors, change the part |
| The fan does not start, also while you hold START | a switch is open, a plug is out or a wire is broken | turn away from the end, look at the plugs |
| The fan runs only while you hold START | D2 is open or the wrong way round | change it |
| A lever is pressed, and the fan runs while you hold START | **D2 is a short circuit.** START then bypasses the end switches | change it, do not use the motors |
| A lever is pressed, and the fan goes on | the relay is welded, or the wires of END touch each other | do not use the motors |
| The fan does not start, and F2 is hot | a switch wire touches 0 V | find it, then wait until F2 is cold |
| The fuse blows when you push START | a short circuit behind the relay, or + and − are swapped | find it before you put a new fuse in |

> [!WARNING]
> **After a blown fuse, or when F2 was hot, do the evening test. Then, telescope and counterweight off, do [test 2](#test-them-with-power) at all four ends** before you use the motors. A short circuit can destroy D2 or weld a contact, and you would not see it in normal use. If you are not sure, put a new D2 in.

## Direction check

Motors on the base, **telescope and counterweight still off**, base in the middle of its azimuth travel and at 45 to 50° of latitude. One hand on the main switch. **First do tests 1 and 2 of [the test with power](#test-them-with-power).** On the base, the end switches have not yet stopped a turning motor.

OAPA has a fixed rule: **AZ + turns the base clockwise seen from above. ALT + raises the polar axis.**

Turn the bench mode on, as in [the first power-up](#first-power-up-without-load):

| Send | Must give |
|---|---|
| `motor x 1` | one motor turn, 150° of the azimuth wheel, the base turns **clockwise** by about 16 arcmin |
| `motor y 1` | one motor turn, 80° of the altitude wheel, the polar axis **rises** by about 9 arcmin at 48° |

The first move after a change of direction gives less: that is [the dead zone](#the-dead-zone-when-you-reverse). If an axis goes the wrong way, invert it on the `Base` tab of the page of the board, or send `invert x 1` (`invert y 1` for the altitude). Do not change the wires. The board then forgets its position, because it counted the wrong way: put the base on its marks and [tell it](#tell-the-base-where-it-stands) again. Then go through the travel slowly with `turn`, with the hand on the main switch, and look at the belts and the cables. Stop 2 turns of the wheel before each end: the ends come in [the test with power](#test-them-with-power).

## Limits of travel

The firmware refuses each move that would pass its **soft limits**, before the motor starts. KStars and N.I.N.A. show the reason. The [end switches](#end-switches) come after them, then the metal.

| Axis | Metal stops | End switches open at | Soft limits of the firmware |
|---|---|---|---|
| Azimuth | ± 8.29° | about −7.6 and +7.8° | **± 7°** from the middle |
| Altitude | 19.7 and 65.3° | about 20.4 and 64.7° | **21 and 64°** |

- **By hand,** the whole range of 20 to 65° and ± 8° stays free. Past an end switch, the motors have no power.
- The soft limits lie ¾ to 1 ¼ turn of the wheel before the switches, so that a switch never opens in normal use.
- The 65° limit matters: at the metal stop of 65.3° the altitude belt reaches 0.09 mm into the free zone of the telescope.
- The board counts steps only, and **it does not see the hand wheels.** A soft limit is only as good as the position that you give it.
- In bench mode there are no soft limits.
- If an end switch fails and a motor runs into a stop, it stalls and buzzes. **It is strong enough to do damage:** at 1.4 A altitude motor pushes with 2540 to 3320 N, and the screw train is calculated for 3000 N. The azimuth motor pushes with 1360 to 1770 N, and the nut B08 lifts at about 550 N. Stop it, switch off, turn the wheel back by hand. The stops are screws that also hold the base together: [change them after a stall](README.md#limits-of-the-motors), then start again from the middle.

### Tell the base where it stands

The firmware moves nothing until it knows the position. **The marks** are the middle line of the azimuth and one latitude on the scale, the one of your site.

1. Main switch OFF. Turn both wheels by hand to the marks. Main switch ON, START.
2. On the page of the board, type the latitude and press **On the marks**. Or send `middle 48` with the small program.

Two ways to do this less often:

- **Always on its marks.** Press this button of the page, or send `start marks`. At each power-up the board then takes for granted that you did step 1, and KStars can move the base at once. **It is a promise that you make each evening:** forget it once, and the soft limits are wrong by as much. If the last position in memory is up to 2° away from the marks, the firmware makes the soft limits narrower by the difference. The differences of several evenings add up, until you press **On the marks**. If the last position is further away, or if the sum passes 4°, it asks you.
- **Nobody touched the wheels.** The board remembers its last position. After a power-up it offers it, and you confirm it on the page or with `confirm`. After a power cut in the middle of a move it does not offer anything: use the marks.

When only the USB or the PC restarts, the board keeps its position by itself, if it can read the drivers.

**Find the middle once, by hand, telescope off, main switch OFF:**
1. Azimuth: turn the wheel gently to one stop. Come back by **12 ¾ turns**. This is the middle. Draw a thin line across the edges of the two round plates.
2. Altitude: the scale has one mark every degree, good to about 1°. More exact: turn gently to the 65.3° stop and come back by **27 turns for 48°**, 34 ¾ for 43°, 31 ¾ for 45° or 16 ¼ for 55° (calculated).

## The dead zone when you reverse

When a motor changes direction, the telescope first stays still. It is the *lost motion* of the [base guide](README.md#what-it-is-and-what-it-is-not), and the `Backlash` in the settings. This is **not** play in the belt: the belt gives 0.1 arcmin at most. The brakes hold the telescope by friction, and the screw must first wind up the springy metal the other way.

| Calculated dead zone, friction 0.06 (0.04 to 0.10) | Arcmin | Steps |
|---|---|---|
| Azimuth | **1.9 to 2.3** (1.2 to 3.8) | 370 to 450 (240 to 750) |
| Altitude at 48°, arc brake open | **1.8** (1.2 to 2.8) | 650 (450 to 1040) |
| Altitude at 48°, brake closed, light setting | 2.0 (1.4 to 3.3) | 740 (510 to 1210) |
| Altitude at 48°, brake closed, heavy setting | 2.7 (1.9 to 4.5) | 1000 (680 to 1640) |

The friction of your washers is not known, and the firmware does not need it. **It always ends a move from the same side:** clockwise in azimuth, pole rising in altitude. To go the other way, it first goes further than the largest dead zone of the table, then comes back up. So every correction starts and ends with the metal wound up the same way, and the dead zone drops out.

Then it does a **small move back**, a little less than the dead zone. The telescope does not move, but most of the force in the screw is gone.

- So one correction often makes the motor turn to and fro, for 2 to 9 s. This is normal.
- **Switch the compensation of the programs off,** or leave it: the firmware ignores it. It would be done twice.
- In the simulator, corrections arrive within 0.02 arcmin for every friction of the table. On a real base expect less: nobody has measured one.
- The very first move after you turned the wheels by hand can be wrong by up to the dead zone. The next one is right.
- If a correction in one direction always falls short, your friction is larger than calculated. Send `deadzone y 2500 320`: the first number is the way that it goes up, in motor steps (`x` for azimuth, 3000 at most), the second one the small move back.

## Every night

1. Main switch OFF, arc brake closed (its arrow points at the pivot screw). By hand: azimuth on the middle line, latitude to better than 2°.
2. **Evening test of the end switches, about 15 seconds:**

   | | Do this | The fan must |
   |---|---|---|
   | a | Main switch ON | stand still |
   | b | Push START, let go | start, and go on |
   | c | Press the lever ALT. Keep it pressed and push START | stop, and stay still |
   | d | Let go of both. Push START, then press the lever AZ+ | start, then stop |
   | e | Push START | start, and go on |

   **If one line is wrong, do not use the motors tonight.** Turn the wheels by hand, main switch OFF, and look at [the table of faults](#what-you-see-what-it-means). Keep your fingers away from the wheels and belts.

   Press the lever AZ+ with the tip of a pencil or with a 3 mm hex key, from the south, away from the plate B01: a finger does not fit there. Do the same for ALT if your finger does not reach it.

   **A good evening test does not prove that all four ends are guarded.** It does not test AZ−, nor the place of the cam P18 and of the block P15. Look at the paint lines, do [test 2](#test-them-with-power) once a month with the telescope off, and stay beside the base.
3. [Tell the base where it stands](#tell-the-base-where-it-stands).
4. Connect KStars or N.I.N.A. and align: the steps are in the [KStars guide](../kstars/README.md#polar-alignment-with-the-motorized-base), and [below for N.I.N.A.](#settings-in-nina) **Stay near the base, with the main switch in reach.**
5. Heavy setting: open the arc brake for the fine part. 6 mm key, turn back **until the stop arm of the red flag touches the pivot screw**. The altitude screw holds the telescope. With the light setting you may leave it closed.
6. Let the program finish. Wait until nothing moves, then **main switch OFF**.
7. Close the arc brake if you opened it: slowly to the hard stop, **10 N·m** (light setting: 7 N·m). The arrow must point at the pivot screw again, within 5°. This can move the aim by up to 0.8 arcmin while you pull, and 0.6 may stay.
8. Measure the error again, without automatic correction. If it is off, open the brake, aim higher by the amount you saw, and close it again. If it is good, **leave the box off**. The screws and the brakes hold. No more heat, no more noise.

Do not switch on again after the alignment: a motor can jump to its nearest step, up to 0.1 arcmin in altitude and 0.2 in azimuth (calculated).

### Settings in N.I.N.A.

In the OAPA panel of TPPA, once:

| Field | Value | Why |
|---|---|---|
| `Calibration Factor`, both axes | **300** | the fixed scale of this base |
| `Factor from` | `Steps/arcmin` | |
| `Speed (steps/s)` | 2000 | |
| `Backlash mode` | `Off` | the firmware does it. Another value is ignored |
| `Move cap (')` | 30 | the largest single correction |
| Run, hold, microsteps | leave them | the firmware ignores them |

Connect the mount first, then OAPA: TPPA looks for the board on all the COM ports, so it is better if the port of the mount is already taken (our advice, not tried). A refused move is only written in the log of N.I.N.A.: **if nothing moves, look at the page of the board.** `Controller aligns` works too, one axis at a time.

## Turn the wheels by hand

1. Stop any move in the program and wait until the motors stand still.
2. **Main switch OFF.** The firmware takes the current off the motors 5 s after each move, but only the main switch is sure.
3. Turn slowly, one turn in five seconds at most: the motor turns 2.4 or 4.5 times faster than your hand. You feel small steps: this is the magnet of the motor. A motor turned fast by hand makes a voltage and sends it into the driver.
4. After that, the position in the board is wrong. Put the base on its marks and [tell it](#tell-the-base-where-it-stands) before you use the motors.

## Safety

- **The hand wheels turn with the motors**, up to 0.4 turn per second. Keep fingers, hair, scarves and cables away from the wheels, belts and pulleys. Fit the belt covers.
- Fingers also stay out of the gap between the cradle and the cheeks: in normal use the screw pushes with up to about 1000 N (calculated).
- **Never take the arc brake screw out with the telescope on.** It is also the altitude stop. To open it, turn it back only until the stop arm touches the pivot screw.
- **The main switch is the emergency stop.** The end switches do not replace it, and START is not a stop button.
- **Never bypass the end switches:** no wire bridge in the plug END, no wedged START button.
- In normal use, stop the move first, then switch off. When the 12 V is cut with a motor turning, also by an end switch, we calculate 18 V at most on the driver, and it takes 29 V. Still, do not make it a habit.
- Never without the 3 A fuse, never more than 3 A, 11 to 15 V only. The board accepts 24 V, but this kit does not: the fan is a 12 V one.
- Never cover the grille or the slots. If the fan stops, stop using the motors.
- With the main switch ON, a motor can start at any moment, also from another PC or phone. Hands off the wheels.
- **Wi-Fi of the board.** It opens a network `hemy-base-…` with a key of its own, different on each board. Read it with `hemy_base.py … wifi` on the USB cable. Whoever has the key can move the base: the page and the port 2323 ask for no other password. If you only use USB, switch the Wi-Fi off: `wifi off`. Main switch OFF whenever your hands are on the base.
- **Outdoors, a 12 V battery is the best source.** A mains supply must be a closed, double-insulated one, 12 V, 3 A or more. Keep it and every mains plug out of dew and rain, behind a 30 mA residual current device. Never use a laboratory supply outside.
- This kit does not raise the payload of the mount: see the [kits page](../kits/README.md).

## What the firmware does

Everything is **calculated, compiled and simulated, never tried on a board**. The [page of the firmware](firmware/README.md) lists the tests.

| It must | How |
|---|---|
| use the current of the load | 1000 or 1400 mA, 10 % hold, set again before each move. More than 1500 mA is refused |
| release the motors | no current at power-up, and 5 s after each move |
| have soft limits | 21 and 64°, ± 7°. The whole path of a move is checked before it starts |
| know when the position is not sure | after a power cut, or a cut during a move, it refuses to move and says why |
| move one axis at a time | azimuth first, then altitude |
| let out the force in the screws | small move back at the end: 190 motor steps in azimuth, 320 in altitude (430 heavy). First values, to be set by a test |
| watch the heat of the drivers | it reads them every 2 s, and stops the move when they are too hot. **Only if the board can read them:** `drivers: ok` in `status` |
| stop when the PC is lost | after 5 s without a word during a move |
| keep the OAPA protocol 1 | KStars and TPPA work without a change |

## Not confirmed

- Everything about a V1.3 board: size, pins, jumpers, resistors. Whether the maker still sells the board.
- **The end switches:** their circuit, their trip points and their printed parts are calculated only. No real switch was measured.
- **R1 and F2** are calculated only. R1 lets the relay drop faster than a plain diode, which a relay maker (TE) advises against. F2 limits the current when a switch wire touches 0 V.
- The real sizes of the relay, its socket and the START button.
- The heat of the E4 drivers at 1.0 and 1.4 A rms.
- The friction of the base, so the real dead zone, the right size of the small move back and the real motor margin.
- Whether the USB socket alone powers a V1.3. Check it: main switch OFF, USB plugged in, no light may be on. If one is on, the relay could stay in: then plug the USB in only after START.
- Whether opening the port restarts the board. The firmware is made for it: it keeps its position if it can read that the drivers never lost their 12 V.
- Whether a V1.3 can read its drivers through its single wire (GPIO 15). If not, the firmware works without the watch of heat and power.
- The protection of the 12 V input. The board allows 12 to 24 V, but whether it still works at 11 V was not found.
- The depth of the GX12 sockets, of the main switch and of the gland behind the wall: 14, 18 and 8 mm are assumed, 39 mm are free in front of the relay.

## Sources

- Board, size, pins, voltage: https://fysetc.github.io/E4 and https://github.com/FYSETC/FYSETC-E4 (drawing and pin picture; a STEP file of the board is in its `hardware` folder, not used here).
- OAPA firmware 1.3.7, protocol, defaults, direction rule, backlash modes: https://github.com/michelebergo/oapa-firmware (read again on 24 December 2026).
- TPPA, version 2.2.9.0, names and defaults of the fields, values sent at the connection: https://github.com/isbeorn/nina.plugin.polaralignment (read again on 24 December 2026). Its change log says that automatic alignment with OAPA needs TPPA 2.2.7.0 and firmware 1.3.3 or later.
- Cooling of the TMC2209, no power cut on a turning motor: https://learn.watterott.com/silentstepstick/faq/
- Motors never plugged under power: https://www.farnell.com/datasheets/3119144.pdf
- End switches: Omron data sheet D2SW, https://omronfs.omron.com/en_US/ecb/products/pdf/en-d2sw.pdf
- Relays: data sheets Hongfa HFV4, Panasonic CB and TE F4 A. Diode across a relay coil: TE application note 13C3311.
- Pins, resistors and USB power of a V1.0: schematic "FYSETC E4_V1.0 SCH" in the `hardware` folder of the maker's page above.
- GX12: https://www.olimex.com/Products/Components/Connectors/CONNECTOR-GX12-4/ (12 mm hole, 5 A).
- Torque, ratios, limits, dead zone, prices: design calculation of the Polar Base, in [`params.py`](cad/params.py). End switches: [`end_switches.py`](cad/end_switches.py). Steps, currents and heat: our own calculation.
