# Build the motors of the Polar Base

[All upgrades](../../README.md) · [Polar Base](../README.md) · [Motors](README.md) · [Order](order.md) · **Build** · [Use](use.md) · [Firmware](../firmware/README.md) · [KStars](../kstars.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.
>
> The box was never printed. The wiring and the end switches were never tried.

Read [Safety](README.md#safety) first. Then go through this page from top to bottom. **First everything on the table, then on the base. The telescope comes last.**

1. **On the table:** [print the box](#print-the-box), [prepare the end switches](#prepare-the-end-switches), [wire the box](#wiring), [choose the current](#set-the-motor-current), then the [first power-up](#first-power-up-without-load)
2. **On the base, power off:** [fit the kit](#fit-it), [set the end switches](#set-the-end-switches), [box on the tripod, cables, zero](#put-the-box-on-the-tripod)
3. **On the base, power on, no telescope:** [tests 1 and 2](#test-them-with-power), [direction check](#direction-check), [test 3](#test-3-with-the-motors)

**Tools,** with those of the [base](../build.md#tools): about 30 cm of thin, strong cord, between the hook PB-P08 and the luggage scale. Soldering iron, small pliers, multimeter with a beeper. A thin 4 mm spanner for the M2 nuts. Two spacers of 1.5 mm, for example two 1.5 mm drills.

The pictures leave PB- out: `P15` in a picture is PB-P15 on this page.

## Print the box

<img src="../pictures/box-closed.png" width="760" alt="The closed box with its four strap ears, air grille, and the marks AZ, ALT, ON, 12V, START, END and USB on the lid">

Files and settings: [Printing](order.md#printing). Measure the board and the bought parts first.

- Size: 180 × 89 mm, 113 mm over the strap ears, 38.4 mm high with the lid.
- The side holes have a small pointed roof, so they print without support. The flat bridges are 5 mm at most.
- Melt the 8 inserts in with a soldering iron, straight, flush with the plastic.

## Prepare the end switches

On the bench, before you fit the kit on the base.

<img src="../pictures/end-switches.png" width="900" alt="Left: cam PB-P18 on the west pivot screw and the altitude switch on the cover PB-P05. Right: block PB-P15 on the east cheek, with the switches for the minus end and the plus end of the azimuth, the nut bar PB-P16 and the pad PB-P17">

1. **Find the terminals** COM, NC and NO of each switch with the multimeter. Do not trust our drawing.
2. **Bend, then solder.** First bend the terminals of AZ+ and AZ− once, as in the picture, with small pliers close to the body: straight, they come too close to the telescope and to the altitude wheel. Cut off the unused terminal of AZ− (NC). Then solder two leads of 0.6 m, 2 × 0.25 mm², each with an in-line plug. West lead: ALT, on COM and **NC**. East lead: AZ− on COM and **NO**, in series with AZ+ on COM and **NC**. Glue-lined heat-shrink on every terminal, also on the unused ones: they can carry 12 V.
   - **AZ− lies under the altitude wheel, with only about 2 mm of room.** Solder its wires on the under side or toward the south. Nothing may stand more than 1 mm above the bare terminal.
3. **Lead from the box.** It starts at the plug END and splits into two branches, one for each in-line plug. The branches are **in series**: from END, pin 1, through the east branch, then through the west branch, back to END, pin 2. About 1.8 m of the 3 m of cable is left for it: choose the lengths on your tripod, with loops for the full travel. The plug halves with the covered contacts (female) go on this lead, because it carries 12 V.
4. **ALT on PB-P05:** two M2x10 with nuts, heads outside, loose.
5. **AZ+ under PB-P15:** two M2x12 with nuts, heads on top, loose.
6. **AZ− on the south face of PB-P15:** first the two nuts M3 of the clamp screws into their pockets in PB-P15. Start both M3x12 two turns into them: this holds the nuts, and no screw stands out on the inside. Then two nuts M2 in the bar PB-P16, the bar into PB-P15 from above, two M2x12, loose. Then screw one more M2x12 into the small hole below the switch, until **6 mm** stay free between PB-P15 and its head. It holds the lever when the roller has fallen off.
7. **Height of AZ−.** First slide the switch fully to the west. Stand PB-P15 at the **edge of a table**: its wall on the two 1.5 mm spacers with 3 or 4 sheets of paper, the rest hanging in front of the edge. Lay the spacers side by side, about 6 mm apart, so that PB-P15 stands upright and cannot rock. Lower the switch until its contact closes (beep). Tighten lightly. **Draw a thin pencil line on PB-P15 along the top edge of the switch,** at its east end, where PB-P15 is higher: you need this line for the setting.
8. Leave everything on the table: the wiring and the [first power-up](#first-power-up-without-load) come first.

## Wiring

<img src="../pictures/box-open.png" width="760" alt="The open box: E4 board, relay in its socket under two cable ties, fan under the lid. On the short side the round motor sockets AZ and ALT, the main switch and the cable gland. On the long side the START button and the socket END">

<img src="../pictures/wiring.svg" width="900" alt="Wiring diagram: 12 V source, 3 A fuse, gland, main switch, relay with diode D2, resistor R1 and small fuse F2, START button, E4 board, fan, two motor sockets with two motors, socket END with the three end switches in series, USB or Wi-Fi to the PC">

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
- The lead from END to the two in-line plugs is a Y, with its two branches in series: step 3 of [Prepare the end switches](#prepare-the-end-switches). The two in-line plugs may be swapped.

**How the end switches cut the power**

1. The 12 V of the board goes through the relay. START pulls the relay in. Then the relay holds itself, through D2 and the three switches.
2. A switch that opens, a pulled plug or a broken wire makes the relay drop. Board, fan and both motors lose the 12 V.
3. Nothing starts again by itself. Only START brings the 12 V back, and only when all three switches are closed.
4. **Push START, then let go.** Never hold it, never wedge it. With a good D2 it does not bypass the end switches.

## Set the motor current

Choose the load now. You set it once, after step 6 of the first power-up, on the `Base` tab of the [page of the board](../firmware/README.md#the-page-of-the-base): **up to 10 kg** or **10 to 15 kg**. The board keeps it. This sets the current of both motors, 10 % hold, and the way it goes round [the dead zone](use.md#the-dead-zone-when-you-reverse). A new board starts with "up to 10 kg".

The values come from the torque calculation of the base, with a gust of 30 km/h. Margin 1.15 is our goal.

| Telescope | Arc brake of the base | Run current, both motors | Fan | Margin in altitude, worst latitude: 1.5 A motor / 1.7 A motor | Margin in azimuth |
|---|---|---|---|---|---|
| **up to 10 kg** | light setting | **1000 mA** | not needed, but it runs | 1.29 / 1.13 at 9.5 kg | 1.43 / 1.26 |
| **10 to 15 kg** | heavy setting | **1400 mA** | **needed** | 1.43 / 1.26 | 2.00 / 1.77 |

- The azimuth values are for sliding washers with a friction of 0.06. With a friction of 0.10, 1000 mA gives only 1.04 in azimuth, and 1400 mA gives 1.45. **Set 1400 mA for azimuth if you measured a high friction, or if this motor loses steps on a cold night.**
- With a 1.7 A motor and a telescope near 10 kg, set 1100 mA.
- With the Vixen option (mount 43 mm higher, 10 kg at most), the altitude margin at 20° of latitude falls to 1.19 with a 1.5 A motor. With a 1.7 A motor it is 1.05: set 1100 mA.
- Never set more than the current on the label of the motor. Above 15 kg nothing is calculated. The base itself takes 15 kg only up to about 55° of latitude, and about 14 kg at 65°.
- With the arc brake open, the altitude margin is larger: 1.50 at 1000 mA with 9.5 kg, 1.87 at 1400 mA with 15 kg (1.5 A motor).
- The 3 A fuse is made for [one motor at a time](#one-axis-at-a-time). Never fit a bigger one.

## First power-up, without load

Telescope off, mount off. **Motors on the table, not on the base.**

1. **Prepare the end switches.** Plug both switch leads and the plug END in. The roller of the switch AZ− hangs free on the table, so its contact is open: hold its lever pressed with a rubber band. **Take the band off before the block PB-P15 goes on the base.**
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

   If not: see [What you see, what it means](use.md#what-you-see-what-it-means).
6. Main switch OFF. [Load the firmware](../firmware/README.md#compile-and-load) with the PC, with the build of **your** board version. A V1.0 gets no power from the USB cable (read in its schematic): switch ON and push START first. For a V1.3 we do not know.
7. Main switch OFF, wait 10 s, plug in both motors, main switch ON, START. On the [page of the board](../firmware/README.md#the-page-of-the-base), set the [load](#set-the-motor-current) of your telescope.
8. **Bench mode.** It turns the motors slowly, at 600 mA, **without soft limits**. Use the page of the board, or the small program `hemy_base.py` with these words (its page tells you [how to start it](../firmware/README.md#the-small-program)). If a motor shakes and does not turn, switch off: one wire of a coil is in the wrong place.

   | Send | Must give |
   |---|---|
   | `status` | a line `drivers: ok`. `not-read` or `lost`: see below |
   | `service on` | `ok` |
   | `motor x 1` | exactly one turn of the **azimuth** motor, in about 6 s |
   | `motor y 1` | exactly one turn of the **altitude** motor |

   **If the azimuth motor makes half a turn, the settings do not reach the drivers.** The altitude motor makes one turn even without them. Do not go on: see [the board version](order.md#before-you-buy-which-board-version). With `drivers: not-read` and one exact turn, the settings arrive but the board cannot read the drivers. The motors work, but the firmware then sees neither their heat nor a power cut, and it asks you to confirm the position at each start.
9. Send `service on,1000`, or `1400` for the heavy setting. Same moves. The motor must be much harder to stop by hand (pinch the bare shaft with two fingers: no pulley, no cloth, no glove).
10. **End switches with a turning motor.** Still on the table: send `motor x 10` and press the lever ALT. The motor and the fan must stop, and after a few seconds `status` must say `drivers: lost`. Push START, wait 10 s, and do the same with `motor y 10` and the lever AZ+.
11. **Heat test.** Lid closed, one motor turning to and fro for 5 minutes at your current (`motor x 10`, then `motor x -10`). Switch off, open, and measure the heat sink: it should stay below 70 °C (our limit, an assumption). Hotter, or if the motor stops by itself: larger heat sink, or less current. Then leave the relay on for 30 minutes and measure the relay and R1: 60 °C at most where they are close to printed plastic (our limit, an assumption). Keep F2 away from the plastic too: it gets hot when it trips.
12. Close the lid. Only now fit the motors and the end switches on the base: next section.

## Fit it

<img src="../pictures/belts.png" width="820" alt="The two belts alone: 200 mm belt from the altitude motor to the wheel PB-P01, 180 mm belt from the azimuth motor to the pulley PB-P04">

| | Altitude | Azimuth |
|---|---|---|
| Large pulley | the hand wheel PB-P01, 90 teeth | PB-P04, 48 teeth, on the head of the azimuth screw |
| Small pulley PB-K02 | 20 teeth | 20 teeth |
| Closed belt PB-K04, 6 mm wide | **200 mm** | **180 mm** |
| Ratio | 4.5 | 2.4 |
| One motor turn at the telescope | about 9 arcmin | about 16 arcmin |
| Pull on the luggage scale | **2.8 kg** | **2.8 kg** |
| Sound of the free part of the belt | 719 Hz, too short to be sure | 373 Hz |

Telescope and counterweight off, 12 V and USB unplugged. The mount may stay on. **Belts and pulleys pinch fingers:** nobody turns a wheel while your hand is on a belt, and the 12 V stays unplugged until both covers PB-P05 and PB-P06 are on and the end switches are set.

<img src="../pictures/kit-steps.png" width="900" alt="Eight drawings: azimuth motor from above, belt and pulley PB-P04 from the west, altitude motor from above, altitude belt from below, tension hook, belt covers, switch cam PB-P18, switch block PB-P15">

1. **On the bench:** push the pulleys PB-K02 on both shafts, hub toward the motor. **24.5 mm from the motor face to the outer face of the pulley**, the same on both: use the caliper. One set screw on the flat of the shaft.
2. Turn the base **down to its low stop** (19.7°). At 20.5° the way of the next step is already closed. From 48° this is about 40 turns.
3. **Azimuth motor**, before the altitude motor. Pulley to the west, plug to the north. Lower it from above between the cheeks, 20 mm away from the west cheek. At the bottom, go 7 mm to the south, 16 mm down in the groove, then west into its seat. Two M3x16 with small washers from the west, 2.5 mm key, finger tight.
4. **Azimuth pulley PB-P04**, with the 180 mm belt already round it. Push the motor toward the azimuth screw. Lay the belt round the small pulley and push PB-P04 onto the head of the screw. Tighten its three M3x6 (1.5 mm key, 0.2 N·m) in turns, until PB-P04 runs true: goal 0.1 mm.
5. **Tension of the azimuth belt.** Put the hook PB-P08 over the outer flange of the small pulley, its flat side toward the large pulley. Tie the luggage scale to it with the cord. Pull away from the azimuth screw, in line with the belt or up to 20° steeper. Flatter, the cord touches the pivot screw. Turn the wheel one full turn and find the place where the belt is tightest. There, pull **2.8 kg** and tighten the two motor screws to **0.5 N·m**: only 3.5 mm of thread are in the motor. Check the sound half a turn further.
6. Cover PB-P05, with the switch ALT on it: M3x16 at the south end, M3x8 at the north end.
7. **Altitude motor**, from above, along the screw. Pulley down through the slot of the yoke, plug to the west. Two screws with small washers from below, on the west side of the yoke: **south M3x16, north M3x12**. 2.5 mm key, finger tight.
8. **Altitude belt.** Push the motor toward the wheel. Put the 200 mm belt round the small pulley first. Then **roll it onto PB-P01**: turn the hand wheel and lead the belt over its lower edge, from the east side. Do not use a screwdriver. The motor has 2.4 mm of travel and the belt needs 2.1: if it does not go on, try another belt.
9. Check that PB-P01 still runs true (0.1 mm). If not, correct its three M4x6.
10. **Tension of the altitude belt**, as in step 5, **between 20 and 30° of latitude only**. Turn the hook **15 to 20° from straight west toward the south**. At 10° it hits the cheek, at 25° it is in the way of the key. Pull 2.8 kg at the tightest place, tighten to 0.5 N·m.
11. Cover PB-P06: from the south, 4.5 mm low, then up. Two M3x8.
12. **Cam PB-P18.** Read the latitude on the pointer PB-P11 and write it down. Then pull PB-P11 off and keep it. Put a nut M3 in PB-P18 and push PB-P18 onto the round head of the west pivot screw, up to its stop. Turn it until its pointer shows the same latitude on the scale. M3x12 from above, 2.5 mm key, lightly: the cam must not turn by itself. You tighten it at the end of the setting.
13. **Block PB-P15,** after the altitude belt: it is in the way of the belt.
    - Turn the base up to **45° of latitude or more**, azimuth in the middle. Lower down, the altitude wheel is in the way.
    - Is the rubber band of the first power-up off?
    - Stick the pad PB-P17 to the outer face of the east cheek with a small piece of thin double tape: its south end at the south edge of the cheek, its under side 1 mm above the plate PB-B02. Nothing else holds it before the screws are tight.
    - Slide PB-P15 from the south over the edge of the cheek and over the pad, until its wall touches the edge. Meanwhile, press the lever of AZ− up with a finger (about 1.4 mm), so that its roller goes onto PB-B01.
    - Lay the two 1.5 mm spacers on PB-B01, about 6 mm apart, **without** the paper, and rest the wall of PB-P15 on them. It must stand upright.
    - Tighten the two M3x12 in turns, 2.5 mm key: until the pad touches, **then half a turn, not more**. A stronger pull can break PB-P15 (calculated). Take the spacers out.

Step 14 is the next section: **without it, the switches protect nothing.**

## End switches

Three identical switches guard the four ends of travel. Each one opens before the metal stop and **is meant to stop both motors**. All the figures are calculated on the 3D model. Nothing was built or tested.

<img src="../pictures/end-switch-trips.png" width="900" alt="The four trip points. Altitude: the ramps at both ends of the cam PB-P18 push the roller of the switch. Azimuth plus: the edge of the tripod plate PB-B01 pushes the roller. Azimuth minus: the roller falls off the same edge">

| End | Switch | Opens at | Metal stop | You set it, in turns of the wheel before the metal | Still left after all errors |
|---|---|---|---|---|---|
| Altitude, low | ALT, pushed by the cam PB-P18 | about 20.4° | 19.7° | **1 turn** | 0.42° |
| Altitude, high | the same switch, other end of the cam | about 64.7° | 65.3° | **1 turn** | **0.22°** |
| Azimuth plus: base turned **clockwise**, seen from above | AZ+, pushed by the edge of PB-B01 | about +7.8° | +8.29° | **¾ turn** | 0.25° |
| Azimuth minus: base turned **counter-clockwise** | AZ−, its roller falls off the edge of PB-B01 | about −7.6° | −8.29° | **1 turn** | 0.35° |

> [!NOTE]
> The marks AZ+ and AZ− count like the compass and like OAPA: **AZ + turns the base clockwise, toward the switch AZ+**. Only the 3D model and the CAD files count the azimuth the other way.

**What they do not do**

- They do not replace the main switch. It stays the emergency stop, and somebody stays beside the base.
- They do not stop your hand: with the wheels you can still go to the metal.
- **They do not see their own faults:** a relay with a welded contact, the two wires of END crushed together, a cam or a block that has slipped, a broken lever. Only the tests on this page find these.

### Set the end switches

This is step 14 of the fitting.

Once, with the switches on the base. **Telescope and counterweight off, 12 V and USB unplugged.** 1.5 mm key for the M2 screws, tightened lightly. Pull the in-line plugs apart and put a multimeter with a beeper on the side of the switches: plug **west** for ALT, plug **east** for AZ+ and AZ−. It beeps while the contacts are closed. Turn the wheels gently near the metal.

**First slide ALT and AZ+ back as far as they go:** ALT away from the cam, AZ+ away from the plate PB-B01. AZ− is already fully to the west and its height is set: do not loosen it yet. **Then come to each point from the middle:** a contact that has opened closes again only ½ to 2 turns further back (calculated).

1. **Altitude, low end.** Turn down to the metal. Go back 3 turns, then down again 2 turns. You are now **1 turn** before the metal, and it beeps. Slide the switch ALT toward the cam until the beep stops. Tighten its two screws.
2. **Altitude, high end.** Come from the middle and turn up until the beep stops. From there, count the turns to the metal. It must be **1 turn** too, ± ¼. If not, the cam PB-P18 must turn a little on the pivot screw:
   - More than 1 turn: loosen the screw of the cam, hold the cam still, turn the wheel **up** by half of the difference, close the screw. Less than 1 turn: the same, but turn the wheel **down**.
   - Slide ALT back and do 1 and 2 again.
   - When both ends are good, tighten the screw of PB-P18 until you cannot turn the cam with two fingers on its pointer. The slit of PB-P18 must not be closed. Then paint a line across the notch of the cam and the head of the pivot screw.
3. **Azimuth plus.** Turn the base clockwise to the metal. Go back 3 turns, then clockwise again 2 ¼ turns: **¾ turn** before the metal. Slide the switch AZ+ toward the plate PB-B01 until the beep stops. Tighten, and **hold each nut from below with the thin 4 mm spanner**: nothing else holds it. The base must stand on its tripod or on blocks, because the nuts are only 2 mm above the tripod plane.
4. **Azimuth minus.** Turn the base counter-clockwise to the metal. Go back 3 turns, then counter-clockwise again 2 turns: **1 turn** before the metal. Loosen the screws of AZ− only a little. **Hold the switch down on its pencil line** and slide it to the east until the beep stops: its lever pushes it up, and only 0.35 mm are in reserve. Tighten. Turn back to the middle: **it must beep.** No beep means that the height is lost: take PB-P15 off and set the [height of AZ−](#prepare-the-end-switches) again.
5. **Check all four ends, twice.** Come from the middle, and count the turns from the click to the metal. Good: ¾ to 1 ¼ turn, and ½ to 1 turn for AZ+. Outside: set it again. **Write the four values down.**
6. Try AZ− 20 times by hand: past the click, then back. The roller must climb back onto PB-B01 each time, and the beep must come back. Its reserve is very small by calculation. If it hangs, do not use the motors.
7. Paint a line across PB-P15 and the east cheek, and a dot from the head of each M2 screw onto the part beside it. A broken line shows later that something has slipped.
8. Plug the leads together. Tie them down.

No beep at the point where you want to set a switch, although it is fully back? Then your switch differs too much from the one that we drew. Measure it, and [print the parts again](order.md#measure-one-end-switch).

## Put the box on the tripod

1. Stick two strips of foam on the back of the box, across it. They hold it on the leg and leave the air slots free.
2. Put it on a leg with the **sockets up and the USB down**, lid to the outside. Pass the two straps through the ears and around the leg.
3. Not on the leg toward the pole: the counterweight of the Counterweight kit is above it. Check that the telescope never reaches the box.
4. The plug of the altitude motor points to the west, the plug of the azimuth motor to the north. The cables are not drawn in the 3D model.
5. The box is **not rainproof**. Bring it in with the mount.

### Cables and zero

Steps 15 and 16 of the fitting.

15. **Cables.** Leave a loop in each motor cable and in the two leads of the end switches. No cable may pull at 20° or 65° of latitude, nor at both ends of the azimuth travel. The plug of the altitude motor and its bend may stand out **10 mm at most**: tie the cable down along the motor. More than that, and the telescope can touch it above about 52° of latitude. Tie the leads of the switches to the slots of PB-P05 and PB-P15, then straight down outside PB-B01, not round the north end. Then turn the altitude wheel one full turn at 20, 25, 30 and 48° of latitude: **it must not touch a wire of AZ−**. A worn wire there can bypass this switch, and the evening test does not see it.
16. **Set the zero by hand, before the first move:** [find the middle](#find-the-middle-once), just below. With the motors the travel is shorter: the switches open at about 20.4 and 64.7°, and at about −7.6 and +7.8°. Then, before the telescope goes on and in this order: tests 1 and 2 of the [test with power](#test-them-with-power), the [direction check](#direction-check), and test 3. They are the next sections.

### Find the middle, once

By hand, telescope off, main switch OFF:

1. Azimuth: turn the wheel gently to one stop. Come back by **12 ¾ turns**. This is the middle. Draw a thin line across the edges of the two round plates.
2. Altitude: the scale has one mark every degree, good to about 1°. More exact: turn gently to the 65.3° stop and come back by **27 turns for 48°**, 34 ¾ for 43°, 31 ¾ for 45° or 16 ¼ for 55° (calculated).

## Test them with power

Telescope and counterweight still off. After the setting, do **tests 1 and 2 before the [direction check](#direction-check), and [test 3](#test-3-with-the-motors) after it**.

1. Do the evening test: step 2 of [Every night](use.md#every-night).
2. **All four ends, without a motor.** Main switch OFF. Turn one wheel by hand past the click. Main switch ON, push START: the fan must stay still. Main switch OFF, turn back. Do it at each end. This is the only test for AZ−, because you cannot press its lever.

## Direction check

Motors on the base, **telescope and counterweight still off**, base in the middle of its azimuth travel and at 45 to 50° of latitude. One hand on the main switch. **First do tests 1 and 2, just above.** On the base, the end switches have not yet stopped a turning motor.

OAPA has a fixed rule: **AZ + turns the base clockwise seen from above. ALT + raises the polar axis.**

Turn the bench mode on, as in step 8 of [the first power-up](#first-power-up-without-load):

| Send | Must give |
|---|---|
| `motor x 1` | one motor turn, 150° of the azimuth wheel, the base turns **clockwise** by about 16 arcmin |
| `motor y 1` | one motor turn, 80° of the altitude wheel, the polar axis **rises** by about 9 arcmin at 48° |

The first move after a change of direction gives less: that is [the dead zone](use.md#the-dead-zone-when-you-reverse). If an axis goes the wrong way, invert it on the `Base` tab of the page of the board, or send `invert x 1` (`invert y 1` for the altitude). Do not change the wires. The board then forgets its position, because it counted the wrong way: put the base on its marks and [tell it](use.md#tell-the-base-where-it-stands) again. Then go through the travel slowly with `turn`, with the hand on the main switch, and look at the belts and the cables. Stop 2 turns of the wheel before each end: the ends come in test 3, just below.

## Test 3, with the motors

3. **With the motors,** one end after the other:
   - Main switch OFF. By hand, turn to the metal, then back by the value that you wrote down **plus 2 ½ turns**. Mark the wheel.
   - Main switch ON, START. Send `service on`: 600 mA, so a push of less than half of that at 1400 mA. If the motor does not turn with it, send `service on,1000`.
   - Drive toward the end with `turn x 3`, `turn x -3`, `turn y 3` or `turn y -3` (turns of the hand wheel, about one in 15 to 29 s), one hand on the main switch. After about 2 ½ turns of the wheel, the motor and the fan must stop.
   - **If the wheel has turned 2 ¾ turns and the motor still runs, main switch OFF at once:** the metal is only ¼ to 1 turn further. Do not use the motors before you have found the fault.
   - Main switch OFF, then count the turns to the metal: at least ½ turn must be left.
   - After the last end, send `service off`, put the base back on its marks and send `middle` with the latitude: see [Tell the base where it stands](use.md#tell-the-base-where-it-stands).

The motors are ready. **Next:** [Use the motors](use.md).

## Take the kit off

**If you take the kit off one day:** PB-P05, PB-P15 and PB-P18 come off too, and the pointer PB-P11 goes back on.

## More about the currents

To look up. You do not need this for the build.

### KStars and N.I.N.A. do not change the motors

Both programs send a run current and a hold current each time they connect, often 600 mA. The public OAPA firmware obeys. With 600 mA the altitude motor can stall: the margin is 0.6 to 0.8. **This firmware answers "ok" and keeps its own values.** So you can leave the fields for current, hold and microsteps as they are.

You can still set another current between 400 and 1500 mA on the page of the board. More is refused.

- The values are in mA **rms**. 1000 mA rms is 1.4 A at the peak, 1400 is 2.0 A. The highest value the drivers can give with 0.11 Ω sense resistors is 1.77 A rms.
- The hold current can be low, because the screws hold the base alone. At 1400 mA and 10 %, each motor makes 0.1 W of heat. At 50 % it makes 2.3 W (calculated).
- **Why the fan:** Watterott, who sells TMC2209 modules, says that a small heat sink is enough up to 1 A rms only, and that a fan is needed above. No figure was found for the E4 board. So do the heat test, step 11 of the [first power-up](#first-power-up-without-load).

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

The microsteps are much finer than what the base can follow. The limit is the friction: see [the dead zone](use.md#the-dead-zone-when-you-reverse).
