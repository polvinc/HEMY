# HEMY v2.0 wiring guide

*[Home](../README.md) · **Step 4 of 6**, during [step 15 of the assembly](assembly.md#step-15-fit-the-electronics-wire-them-and-test-them) · Next: [firmware](../firmware/README.md)*

This page shows how to connect the motors, the brake, the antennas and the 12 V supply to the main board. You do it at [step 15 of the assembly guide](assembly.md#step-15-fit-the-electronics-wire-them-and-test-them), while the mount is still open.

<img src="pictures/wiring-v2.0.svg" width="900" alt="Wiring picture: motors on MOT1 and MOT2, brake on P3, GPS antenna on JP1, Wi-Fi antenna on the Wi-Fi module, computer on CN2, 12 V supply with its 5 A fuse on DC1">

Codes such as C07 or PCB05 are the part numbers of the [order pages](order/README.md). A plain mount needs nothing more. The sockets on the saddle and the jack in the flange are [options](#options-sockets-on-the-saddle-jack-in-the-flange).

> [!WARNING]
> <!-- same: supply -->
> **12 V only, plus in the centre of the plug, with a 5 A fuse on the cable.** Never more than 19 V, never 24 V. A reversed supply can destroy the electronics.
>
> - Always unplug the supply before you touch a wire. The power switch is not enough: the socket IN1 stays live when the switch is off.
> - Never connect or disconnect a motor while the board is powered. It can destroy the driver.

## In this order

The **modules** are the small boards that plug into the main board: the processor (Teensy), the two motor drivers, the brake driver and the Wi-Fi module.

1. Connect the two [motors](#motors). Leave all the modules off.
2. Prepare the [supply](#power-supply): fuse and polarity.
3. Do parts 1 and 2 of the [checks](#checks-before-the-first-power-up).
4. Unplug the supply. Do points 1 to 5 of [Fit the modules](#fit-the-modules): memory, Teensy, drivers, brake driver.
5. Connect the [brake](#brake).
6. Do points 6 and 7: GPS antenna, then Wi-Fi module. Connect the [Wi-Fi antenna](#antennas).
7. Do part 3 of the checks, then go to the [firmware guide](../firmware/README.md).

## Main board connectors

<img src="pictures/2025-HEMY2-WIRING-01.jpg" width="700" alt="Main board seen from the component side, with numbers on the connectors and modules">

In the rest of this guide, "the photo" is this view: motor terminals on the left, power switch at the bottom right.

| No. | Label | What it is | Connect |
|---|---|---|---|
| 1 | MOT1 (RA) | 4-way screw terminal | RA motor |
| 2 | MOT2 (DEC) | 4-way screw terminal | DEC motor |
| 3 | U13 | 2 x 2 socket, 2.54 mm | Nothing. Option: USB adapter PCB09, with the saddle board |
| 4 | RA_TMC | 2 rows of 8 sockets | RA driver, PCB06 |
| 5 | DEC_TMC | 2 rows of 8 sockets | DEC driver, PCB06 |
| 6 | U1 | M.2 socket | Teensy, PCB04: the processor, it runs OnStepX |
| 7 | H2 | 2 x 4 socket, 2.54 mm, under the module | Wi-Fi module, PCB02, optional |
| 8 | BRAKE | 2 x 2 pins, 2.00 mm, under the brake driver | Brake driver, PCB05 |
| 9 | P3 (on PCB05) | 2-way screw terminal | RA brake |
| 10 | DC1 | 5.5 mm jack, centre positive | 12 V supply |
| 11 | IN1 | Female 1 x 2 socket, 2.54 mm, no key | Nothing. Option: internal 12 V cable, to the saddle |
| 12 | PS1 | Power switch | – |
| 13 | JP1 | U.FL socket, under the Wi-Fi module | GPS antenna |
| 14 | CN2 | USB-C socket | Computer |
| – | CN1 | 3.5 mm socket marked "SHC", under the Wi-Fi module, between the DC jack and the USB-C socket | Nothing: there is no [hand controller](../firmware/settings.md#hand-controller) for v2.0 yet |
| – | H1 | 8 small pads between the two motor terminals | Nothing. These are the encoder inputs |
| – | B1 | Battery holder, on the back | **ML1220 rechargeable** cell |

- **Never fit a CR1220 cell.** The board charges the battery, and a CR1220 is not rechargeable. The back of the board is marked "Rechargeable only".
- **Never plug anything into the SHC socket (CN1) while the power is on.** This socket carries 5 V. While the plug goes in, the 5 V can touch the serial lines of the Teensy, which work at 3.3 V.

The main board (PCB01, HEMY Redux v2.6.5M) also carries the GPS receiver, the settings memory (FRAM) and the power supplies. Schematics: [main board](boards/PCB01-main-board/SCH_HEMY%20Redux%20v2.6.5M_2025-04-23.pdf), [brake driver](boards/PCB05-brake-driver/SCH_HEMY%20Brake%20Driver%201.1_2025-04-23.pdf). The [pin tables](#pin-tables) are at the end of this page.

## Motors

Both motors (C07, 17HM15-0904S) are wired the same way.

| Terminal pin | Wire | Motor phase | Printed on the back of the board |
|---|---|---|---|
| 1 | **Blue** | B− | `B`, 2B |
| 2 | **Red** | B+ | `R`, 2A |
| 3 | **Black** | A+ | `K`, 1A |
| 4 | **Green** | A− | `G`, 1B |

In the photo, pin 1 is at the **bottom** of each terminal. From bottom to top: blue, red, black, green.

1. Check the two coils with a multimeter before you connect them. Black to green, and red to blue, must each read about 6 Ω. Any other pair must read open.
2. Connect the RA motor to MOT1 and the DEC motor to MOT2. The RA motor is the one next to the brake.
3. Pull gently on each wire to check that it holds.

If an axis turns the wrong way ([how to see it](first-night.md#first-power-up), point 8), do not change the wires. Change `AXIS1_REVERSE` or `AXIS2_REVERSE` in the [firmware settings](../firmware/settings.md#settings-made-for-hemy).

<img src="pictures/2025-HEMY2-ASM-STEP16-01.jpg" width="500" alt="Wired main board: motor wires in the order blue, red, black, green from left to right">

This second photo is turned by 90° clockwise. The motor terminals are at the top, and the order is blue, red, black, green from **left to right**. The RA terminal is on the right.

Three sources agree on these colours: the letters printed on the back of the main board, this second photo, and the [wire colours given by the motor seller](https://www.tindie.com/products/stepperonline/nema-17-stepper-motor-36ncm51ozin-stepperonline/).

## Fit the modules

Do this with no power, on a surface that does not conduct. Touch a metal object connected to earth first.

1. **Memory U11, before the Teensy covers it.** Join its pins 3 and 4 with a drop of solder, before the first use. Why: see the [known issues](#known-issues-of-the-boards).
   - U11 is the small chip with 8 legs, right under number 6 of the photo. It is the only one with 8 legs there.
   - Hold the board as in the photo. The upper row of legs is 1 to 4, **from right to left**. So pin 4 is at the left end, and pin 3 is next to it.
   - Check with the multimeter, no power, one probe on pin 1 of IN1 (GND, next to the switch): pins 1, 2 and 3 beep, pin 4 does not. After the solder, pin 4 beeps too.

   These places were read in the order files, not on a board.
2. **Version of the two drivers.** Read it on each TMC5160. It decides what pin 6 needs. Count from `EN`, which is pin 1:

   | Version | Name of pin 6 | What to do |
   |---|---|---|
   | **v1.3** | `CLK`, an input | **Join it to `GND`, on the driver module** |
   | **v1.4** or **v1.5** | `DCO`, an output | Leave it free. Never join it to `GND` |

   For another brand, read the name printed beside the pin.
3. **Teensy.** Push it into the M.2 socket at an angle, lower it, and hold it with its M3 screw.
4. **Drivers.** Check the orientation twice: a driver fitted the wrong way round is destroyed at power-up. In the photo, the end with the `EN` and `VM` (or `VMOT`) pins is at the **bottom**, on the switch side, for both drivers. A white square marks the `EN` pin of these drivers, at the bottom right. The motor outputs (`1A`, `1B`, `2A`, `2B` or `A1`, `A2`, `B1`, `B2`) face the motor terminals.
5. **Brake driver.** Plug it onto the BRAKE pins, components facing you, with its screw terminal towards the Wi-Fi module.
6. **GPS antenna.** Connect it to JP1 now: this socket is under the Wi-Fi module.
7. **Wi-Fi module.** Flash it first, see the [firmware guide](../firmware/README.md#wi-fi-module). Then plug it in with its printed antenna towards the USB-C socket.

**Why pin 6 matters.** The main board joins this pin to the Teensy, but the firmware never sets it. So the clock input of a v1.3 floats, and the motor current or the microsteps can be irregular. Nobody has seen this yet. Never force pins 32 and 26 of the Teensy to 0 in the firmware: on a v1.4 or v1.5, two outputs would fight. Source: [Watterott](https://learn.watterott.com/silentstepstick/pinconfig/tmc5160/).

The photos of the assembly guide show a white paste on the driver chips, without heat sinks. The photo below shows black heat sinks on both drivers and on the Teensy (sent by [dgedgedge](https://github.com/polvinc/HEMY/pull/82)). Whether they are needed in the closed housing: to be confirmed.

<img src="pictures/ElectronicMount-3.jpeg" width="400" alt="Main board with black heat sinks on the two drivers and on the Teensy, cable clip under the screw of the Teensy">

## Brake

1. Connect the two yellow wires of the brake (C15, SWB-003, 24 V) to terminal P3 of the brake driver. The order does not matter: it is a simple coil.
2. Keep these wires away from the belts and pulleys. Cover their first 15 mm with a sleeve, and bend them away from the slot where the brake disc turns: see steps 3.1 and 15.2 of the [assembly guide](assembly.md#step-3-build-the-brake-unit).

The brake is closed when it has no power. The brake driver makes about 24 V and releases the brake each time the RA motor is switched on. It uses full power for about 0.1 s, then reduced power to limit heating.

<!-- same: dec -->
**The DEC axis has no brake.** Balance the tube. Hold it from switch-on until the mount tracks, and when you switch off.

## Antennas

| Antenna | Goes to | Remark |
|---|---|---|
| GPS (C17) | JP1 on the main board | Fit it before the Wi-Fi module |
| Wi-Fi (C16 cable, C19 antenna) | Small round socket on the Wi-Fi module | Do not use the GPS socket |

These sockets are fragile. Push the plug straight down, and lift it straight up with a flat tool.

Tie the Wi-Fi cable under the top plate, at least 8 mm from the DEC belt. Its route and its adhesive base are described in steps 15.1 and 15.2 of the [assembly guide](assembly.md#step-15-fit-the-electronics-wire-them-and-test-them).

The Wi-Fi module also has a printed antenna. Whether it needs a change to use the external antenna is to be confirmed. The GPS receiver needs a view of the sky: do not expect a position indoors.

## Power supply

1. Put a **5 A fuse** on the **+ wire** of the supply cable, near the supply. Unplug the supply, then cut only the + wire. Check it with the multimeter: its end on the plug side beeps with the centre of the plug. Solder the fuse holder between the two ends, and cover the joints with heat-shrink tube.
2. Check with a multimeter: 12 V, + in the centre of the plug. Nothing protects the input against reversed polarity.
3. Plug it into the DC jack of the main board (DC1) only when the checks below ask for it, with the switch off.

| Item | Limit |
|---|---|
| Input voltage | 12 V. 19 V maximum: the board cuts off at about 24.5 V, and its capacitors are rated 25 V |
| Main board | About 3 A, limited by an electronic fuse (U8). The board is marked "12V 3A" |
| DC jacks | 5 A, from their part number (DC-005-5A-2.0) |
| Power switch | It only controls the main board. IN1, the outlet for the saddle, stays live |

The 5 A of this fuse, and the 3 A of the saddle option, are calculated from the tracks of the boards, which are 1 mm wide.

## Checks before the first power-up

You need a multimeter. Do this without a telescope.

### 1. With no power

If the modules are already fitted, remove all five. Unplug the saddle harness, if you have one.

| Test | Expected |
|---|---|
| Your supply, alone | 12 V, + on the centre of the plug |
| IN1 pin 1 to pin 2 | No beep |
| H2 pin 2 (3.3 V) to pin 7 (GND) | No beep, except perhaps a short one while the capacitors charge |
| MOT1 and MOT2, pin 1 to pin 2, then pin 3 to pin 4 | About 6 Ω |
| MOT1 and MOT2, pin 2 to pin 3 | Open |
| Brake wires, one to the other | A stable resistance, neither open nor zero. Value to be confirmed |

### 2. With power, modules still removed

1. Connect the supply and leave the switch **off**. You must read the supply voltage between pins 1 and 2 of IN1.
2. Switch on. The white LED must light up.
3. Check these voltages:

| Measure between | Expected |
|---|---|
| BRAKE pin 3 (top right) and pin 1 (bottom right) | The supply voltage |
| H2 pin 2 (bottom right) and pin 7 (top left) | 3.3 V |
| The small H1 pads: top pair and bottom pair | 5 V |

4. If a value is wrong or if something gets hot, disconnect the supply at once and look for the fault.
5. Disconnect the supply and wait one minute. Fit the modules.

### 3. With power, modules fitted

1. Keep your fingers away from the belts. Switch on.
2. The white LED must light up. No part may get hot.
3. Put the black probe on pin 1 of IN1 (GND, next to the switch) and the red one on the + pole of P3 (right side in the photo): about 23 to 24 V. The probes must not touch two pins at once.
4. Go to the [firmware guide](../firmware/README.md) to flash the board and check that it answers.
5. Later, when the RA motor is on, you must hear the brake click.

---

## Options: sockets on the saddle, jack in the flange

**A plain mount does not need this part.** It is for the saddle board PCB07 (experimental) with its USB adapter PCB09, and for the flange board PCB08. To order them: [boards](order/3-boards.md). You make the harness before [step 11](assembly.md#step-11-fit-the-saddle-board-and-route-its-cables) of the assembly guide, and you plug it in at step 16. The flange board goes in at step 17.

### Saddle harness

The saddle board puts a power jack and a USB-C socket beside the telescope. Its harness goes to the main board through the hollow DEC shaft. It has two separate parts: a shielded USB cable that ends on the USB adapter (PCB09), and two power wires that end on a 2-pin plug for IN1.

> [!WARNING]
> **The saddle outlet has no limit and no fuse of its own, and the power switch does not cut it.** Put a **3 A fuse** on the + wire between IN1 and the saddle. The outlet gives the input voltage: with a 19 V supply, a 12 V accessory receives 19 V.

<img src="pictures/2025-HEMY2-ASM-STEP11-01.jpg" width="500" alt="Saddle harness: black DC jack of the saddle board, green USB adapter and two-pin power plug">

| Signal | Saddle board, connector H1 | Other end |
|---|---|---|
| Power GND | Pin 1 or 2 | IN1 pin 1 (GND) |
| **Power +** | **Pin 4** | **IN1 pin 2 (+)**, through the 3 A fuse |
| USB GND | Pin 2 or 1 | Adapter pad `GND` |
| USB 5 V | Pin 5 | Adapter pad `V.USB` |
| USB D+ | Pin 3 | Adapter pad `D+` |
| USB D− | Pin 6 | Adapter pad `D-` |

Pins 1 and 2 of the saddle board are the same ground. H1 has two rows: 1-3-5 and 2-4-6.

**Trap 1: 12 V sits next to the USB pins.** On the saddle board, pin 4 (+12 V) is surrounded by pins 2, 3 and 6. A plug shifted by one position sends 12 V into the Teensy or into your computer. Mark the plug, and check it with a multimeter.

**Trap 2: the numbers of the adapter are not those of the main board.** Follow the names printed on the adapter, never the pin numbers.

| Signal | Main board U13 | Adapter pins H1 | Adapter pads USB2 (cable side) |
|---|---|---|---|
| GND | 1 | 3 | 1 |
| D+ | 2 | 4 | 2 |
| USB 5 V | 3 | 1 | 3 |
| D− | 4 | 2 | 4 |

#### Example: the harness of one mount

Photos and lengths sent by [dgedgedge](https://github.com/polvinc/HEMY/pull/82). This harness also feeds the mount from the [flange inlet](#flange-12-v-inlet-pcb08): the three power cables meet on a small piece of board, the **junction**. Without PCB08 you need no junction: the power wires go straight from the saddle to IN1.

<img src="pictures/2025-WireLength.jpg" width="600" alt="Harness beside the saddle with its lengths: 17 cm to the USB adapter, 16 cm to the junction, then 11 cm to the IN1 plug and 11 cm to the round plug of the flange">

| Cable | Length | Colours on the photos |
|---|---|---|
| Saddle to the USB adapter | 17 cm | `GND` white, `D+` blue, `V.USB` brown, `D-` yellow |
| Saddle to the junction | 16 cm | + red, GND black |
| Junction to the IN1 plug | 11 cm | + **white**, GND black |
| Junction to the round plug of the flange | 11 cm | + red, GND black |

The power wires are **AWG 22**, about 0.33 mm². On the photo, the lengths start at the cover of the saddle: add what you need to reach the board under it. They come from one mount only, so try yours with a string before you cut.

**Do not copy three things:**

- **The white wire has two meanings here:** + in the power cable, GND in the USB cable. Take red for + everywhere.
- **The photos show no fuse.** With a junction, the 3 A fuse goes on the + wire **between the junction and the saddle**.
- **The USB wires are not shielded.** Take a shielded cable.

#### Build it

1. Cut the cables long enough to let the saddle turn freely. The lengths above are an example.
2. Solder the USB cable to the four pads of the adapter, following the printed names. The pins of the adapter are on the other face.
3. Solder the two power wires to the 2-pin plug of IN1. Insulate each joint with heat-shrink tubing.
4. Connect the harness to the saddle board. Check the position of pin 1.
5. Do the multimeter test below, **before** you plug anything into the main board.
6. Put the cables in a braided sleeve, through the whole hollow shaft. This shaft turns 100 times faster than the axis. By calculation, the cables rub on the edge of its pulley whatever their length, and it can wear them through. [One builder](https://github.com/polvinc/HEMY/discussions/59) saw the insulation scratched. A pulley ordered before 30 December 2026 has sharp edges: round the edge of its centre hole with fine sandpaper before you fit it in step 1. Look at the sleeve regularly.
7. Fit the saddle board, then pass the adapter and the 2-pin plug through the hollow DEC shaft, one at a time, as in step 11 of the assembly guide.

| Multimeter on "continuity", harness connected to the saddle board only | Expected |
|---|---|
| IN1 plug + to the centre pin of the saddle jack | Beep |
| IN1 plug GND to adapter `GND` | Beep |
| Saddle board H1 pin 3 to adapter `D+` | Beep |
| Saddle board H1 pin 5 to adapter `V.USB` | Beep |
| Saddle board H1 pin 6 to adapter `D-` | Beep |
| Adapter `GND` to its pin 3 on the other side: the round one, at the end of the board | Beep. If not, see the [known issues](#known-issues-of-the-boards) |
| IN1 plug + to adapter `V.USB`, `D+`, `D-` and `GND` | **No beep, on all four** |
| Adapter `V.USB`, `D+`, `D-` and `GND`, each pair | No beep |

Then connect the harness to the main board, with the supply unplugged:

<img src="pictures/ElectronicMount-2.jpeg" width="500" alt="USB adapter in place at the corner of the main board, and black and white power wires held by a cable clip before the IN1 plug">

1. The adapter sits on an **11 mm M3 spacer** (C23), in the corner of the main board next to the DEC motor terminal. If it is not there yet, fit it in place of the M3x6 screw of this corner, as in step 15.1 of the [assembly guide](assembly.md#step-15-fit-the-electronics-wire-them-and-test-them). Measure the gap first: 11.2 mm expected.
2. Plug the adapter into U13. Its hole must face the spacer. If it does not, the adapter is the wrong way round: do not connect anything.
3. Fix the adapter on the spacer with this M3x6 screw.
4. Stick polyimide tape on the DEC motor, facing the adapter: only about 0.1 mm is left between them (calculated). If they touch, unplug the adapter and file its edge next to the screw hole, by 0.2 mm at most.
5. Push the 2-pin plug onto IN1, with + on the left of the photo. Nothing stops you from fitting this plug the wrong way round, which would reverse the polarity of the saddle outlet: mark its + side. Never put it into U13 or H2.

### USB

The USB-C socket of the main board and the one of the saddle share the same wires, without any switch between them.

- **Never connect both sockets at the same time.** The 5 V of the two computers or chargers would be joined.
- **When the saddle harness is plugged in, the main board socket no longer works.** Use the saddle socket, or unplug the adapter from U13.
- USB does not power the board. The 12 V supply must be on, even to flash the firmware.

The likely cause is the length of the unused cable: it disturbs USB at 480 Mbit/s, the normal speed of the Teensy. According to the calculation, it does not disturb USB at 12 Mbit/s, which is far more than the mount needs.

**A cure to try:** set `HEMY_USB_FULL_SPEED` to `ON` in [`Config.h`](../firmware/OnStepX/Config.h) and flash. It compiles, but nobody has run it on a mount yet.

- Your computer must then report a 12 Mbit/s device (macOS: System Information > USB; Linux: `lsusb -t`).
- Flashing still runs at 480 Mbit/s. To flash, use the saddle socket, or unplug the adapter from U13.
- The rule stays the same: **one computer at a time**.
- The main board has no program button. If the computer no longer sees the mount after this change, take the Teensy MicroMod off the board and flash it on a carrier board that has a BOOT button.

### Flange 12 V inlet (PCB08)

**Never feed the jack of the flange and the jack of the main board at the same time.**

The jack of this board is connected to two pads of the 6-hole round footprint: pad 1 is +, pad 2 is GND. Pads 3 to 6 are not connected. Two wires go from there to the main board through the hollow RA shaft.

**How one mount does it.** The round 6-pin socket is soldered on PCB08. The board was drawn for the **KH-GX12-6P**, 5 A at most, sold with its plug. A cable with the matching plug goes through the RA shaft to the junction of the [saddle harness](#example-the-harness-of-one-mount), and from there to IN1. Wires: AWG 22, 11 cm from the plug to the junction.

<p>
  <img src="pictures/2025-WireOrganisation.jpg" width="600" alt="Harness with details: wires on the saddle board, on the USB adapter, and the two pins used in the round socket of the flange">
  <img src="pictures/ElectronicMount-1.jpeg" width="320" alt="Inside of the housing from the side of the connectors: the junction sits between the brake and the RA motor">
</p>

- **Which pins:** look at the pins with the jack on the right, as in the photo. Of the two lower pins, the one nearer to the jack is **+**, the other is **GND**. The order files of PCB08 say the same.
- **The plug shows them the other way round,** because you look at it from the front. Do not trust your eyes: with the harness finished, the round plug screwed on and the IN1 plug in the air, check that the centre pin of the flange jack beeps with the + of the IN1 plug, and not with its GND.
- **No bare metal:** cover the junction, so that it touches neither the motors nor the plates.
- Check that the round plug passes through the RA shaft before you solder it.

The piece of board used as junction is to be confirmed.

---

## Known issues of the boards

These points were read in the schematics and production files of the main board (v2.6.5M) and of the brake driver (1.1). They were not measured on a board, and the corrections have not been tested. The numbers are those of the [improvement notes](../engineering/improvements.fr.md) (in French).

| Issue | Effect | What you can do |
|---|---|---|
| **The memory U11 has no ground** (S4). Its pin 4 is not connected | A bad reading at start-up can erase all the settings | Bridge pins 3 and 4 of U11 with solder. Pin 3 is connected to ground |
| **The RA brake opens at power-up** (S5), for 0.3 to 0.5 s without motor power, then for about 1 s while the driver calibrates (calculated) | A telescope that is not balanced can start to turn | Switch on in the home position, or hold the tube. Repair: a resistor of 1.5 to 2.2 kΩ between pins **1 and 3** of P1 on the brake driver. **Never pin 2: it carries the supply voltage** |
| **No protection against reversed polarity** (S9) | A reversed supply can destroy the board | Check the polarity. Mark your cable |
| **No capacitor at the input** (S9) | A voltage peak can occur when you plug in the supply, mainly with 19 V | Stay at 12 V. Plug the supply in with the switch off. If you add capacitors near U8, use 100 µF / 35 V electrolytic **and** 10 µF ceramic, never the ceramic one alone |
| **The saddle outlet has no fuse** and ignores the switch (S10) | Only your supply limits a short circuit in the harness | 3 A fuse on the harness, 5 A fuse on the supply |
| **USB adapter PCB09 without ground.** In the file `Gerber_PCB2_1_2025-04-23.zip`, the ground area is missing: the `GND` pad of the cable goes nowhere. The file of March 2025 is right (both read in the files) | The USB ground returns through the 12 V wires | The `GND` pad must beep with pin 3 of the adapter: the round one at the end of the board, which goes into U13 pin 1. No beep: solder a short insulated wire between the two. Never use pin 1, the square one: it is the +5 V of the USB. Then check that `GND` does not beep with `V.USB` |
| **No program button** for the Teensy: that pin is not wired | A Teensy that does not answer cannot be forced into programming mode on this board | See the [troubleshooting](../firmware/settings.md#troubleshooting) section |

## Pin tables

For a check with a multimeter. "Position" refers to the [photo of the board](#main-board-connectors). These tables come from the schematics and the [production files](boards/README.md), not from a measurement on a board.

**IN1, internal 12 V**

| Pin | Signal | Position |
|---|---|---|
| 1 (square pad) | GND | Right, next to the switch |
| 2 | + input voltage | Left |

The board is marked + and − above IN1. The plug of IN1 also fits U13 and H2: never put it there, 12 V would go into the Teensy or the Wi-Fi module. IN1 and the DC jack are wired in parallel, before the switch and before the electronic fuse.

**U13, USB**

| Pin | Signal | Position |
|---|---|---|
| 1 | GND | Top left |
| 2 | D+ | Top right |
| 3 | USB 5 V | Bottom left |
| 4 | D− | Bottom right |

**BRAKE, to the brake driver**

| Main board pin | Signal | Position | Brake driver pin (P1) |
|---|---|---|---|
| 1 | GND | Bottom right | 4 |
| 2 | M1_ENA: at 3.3 V, the RA motor is off and the brake is closed | Bottom left | 3 |
| 3 | Supply after the switch | Top right | 2 |
| 4 | 3.3 V | Top left | 1 |

The pin numbers differ on the two boards, but the positions match.

**H2, Wi-Fi module**

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 1 | Teensy TX → module RX | 2 (bottom right) | 3.3 V |
| 3 | Module boot (IO0), from Teensy pin 36 | 4 | Module reset, from Teensy pin 23 |
| 5 | Not connected | 6 | Not connected |
| 7 (top left) | GND | 8 | Module TX → Teensy RX |

**CN1, hand controller:** GND, 5 V, TX and RX of the Teensy (Serial1). Which signal is on which ring of the plug: to be confirmed.

---

[Upgrades](../upgrades/README.md) are in another folder and nobody has built them. They have [their own wiring guide](../upgrades/wiring/README.md).
