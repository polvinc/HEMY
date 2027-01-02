# Electronics of HEMY v2.1

[HEMY v2.1](../../README.md) · [Buy](../../buy.md) · [Build](../../build.md) · [Wiring](../../wiring.md) · **Electronics** · [Power board](../power/README.md)

One bought board of about 26 EUR, the **FYSETC ERB V2.0**, turns both axes, listens to the computer and to the phone, and passes the orders to the Polar Base. The [Polar Base](../../../polar-base/erb/README.md) has the same board. No GPS: the computer or the phone gives the date, the time and the place.

> [!IMPORTANT]
> **Never tried on a real board.** The program was compiled, then run on an emulated processor with imitated motor drivers, brake, memory and Polar Base, and with the real drivers of KStars. Do the [first tests](#first-tests) with the motors on the table.

## What is in the mount

| | Part | Job |
|---|---|---|
| 1 | Board FYSETC ERB V2.0 | processor RP2040, two motor drivers TMC2209 |
| 1 | [Power board](../power/README.md) | fuses F1 and F2, protection against a reversed supply, soft start by the push button |
| 1 | Module MT3608 | makes the 24 V of the brake |
| 1 | Module D4184 | opens the brake |
| 1 | Module FRAM MB85RC256V, 3.3 V | remembers the settings and the position |
| 1 | Module LilyGO T-01 C3 | Wi-Fi and web page |
| 2 | [Home sensor boards](../../../upgrades/homing/boards/README.md) | find the start position |

The other parts of the ERB stay unused: `ENCODER`, `RGB`, and the 24 V socket, whose plug is not needed.

## Buy

Read on 30 and 31 December 2026, before shipping. "~" = generic part, the price of a small pack.

| Qty | Part | Look at | About |
|---|---|---|---|
| 1 | Board FYSETC ERB **V2.0** | two TMC2209 on it, green 12 V plug, heat sink. [AliExpress](https://fr.aliexpress.com/item/1005007210910993.html), the same listing as for the Polar Base: two boards, one order | 26 EUR |
| 1 | Power board | its own [page](../power/README.md#order): five bare boards, and its parts at LCSC | 36 + 13 USD |
| 1 | Module MT3608 | 36 × 17 × 14 mm, small screw to set the voltage, four pads. Not the version with a USB socket. [AliExpress](https://fr.aliexpress.com/item/1005006361814667.html) | 1.06 EUR |
| 1 | Module D4184 | 34 × 17 × 12 mm, 5 to 36 V, **screw terminals,** `TRIG` and `GND` pads, driven by 3.3 to 20 V. Sold as "MOS FET 15 A 400 W": [AliExpress](https://fr.aliexpress.com/item/1005012485208886.html). Not the `HW-532A` | 0.50 EUR, 3.75 shipping |
| 1 | FRAM MB85RC256V, I2C | Adafruit [1895](https://www.digikey.fr/en/products/detail/adafruit-industries-llc/1895/4990784), or the same chip on another small board | 8.50 EUR |
| 1 | Diode 1N4007 | on the brake | - |
| 2 + 1 | Resistor 1 kΩ, resistor 10 kΩ, both 1/4 W | data wires of the base, reset of the Wi-Fi module | - |
| 1 + 1 + 2 | Female strips, 2.54 mm, 8.5 mm high: 1 × 4, 1 × 12, 1 × 5 | `J8`, signals, ground and 3.3 V. Cut them from longer ones | - |
| 1 m each | Wire 22 AWG red and black, **1.5 mm thick at most** with its insulation (UL1061, not UL1007), and 26 AWG in five colours | the contacts of the plugs take no thicker wire | - |
| 5 + 1 | Ties 2.5 mm wide, adhesive tie base 13 × 13 mm | in the mount | - |
| 15 cm | Double-sided foam tape, 1 mm thick, 15 mm wide | under the three modules | - |
| 15 cm | Polyimide tape | on the metal, under the foam tape | - |
| 2 + 3 | JST XHP-4, XHP-3, 16 contacts SXH-001T-P0.6 | motors, sensors, brake | - |
| 1 + 1 + 3 + 1 | JST PAP-02V-S, PAP-03V-S, PAP-04V-S, PAP-05V-S, 22 contacts SPHD-001T-P0.5 and 3 SPHD-002T-P0.5 | plugs in the cables, female side | - |
| 1 + 1 + 3 + 1 | JST PALR-02VF, PALR-03VF, PALR-04VF, PALR-05VF, 25 contacts SPAL-001T-P0.5 | plugs in the cables, male side | - |

Where each plug goes: [connectors-v2.1.csv](connectors-v2.1.csv). Take a third more contacts than you need: some crimps fail.

**No longer needed,** if you started with the former list: main board PCB01, Teensy PCB04, brake driver PCB05, two drivers PCB06, link board SB-link and its parts, fuse board PW-fuse, the Pololu modules 5388 and 2811, GPS antenna C17 with its bracket B03, window SB-09 with its O-ring 38 × 2, four screws M3×10 and four washers, spacers C23, screw M3×5. In the smallest quantities, that was about 300 EUR of electronics. This list comes to about 100. All of it is already in the [shopping page](../../buy.md).

## Connections

| On the ERB | Goes to | Wires |
|---|---|---|
| Under the green socket, contact 1 `24V` | power board, MOUNT + (12 V) | 22 AWG red |
| Under the green socket, contact 2 `GND` | power board, MOUNT − | 22 AWG black |
| The same two points | MT3608, `IN+` and `IN−` | 24 AWG |
| `GEAR MOTOR` | RA motor | 4 |
| `SELECTOR MOTOR` | DEC motor | 4 |
| `ENDSTOP` | RA home sensor | S, −, + |
| `SENSOR` | DEC home sensor | S, −, + |
| `SERVO` | D4184, signal and ground | S, − only. **The + of this socket stays empty** |
| Four pins behind the USB socket (`J8`) | USB cable of the saddle | D−, D+, ground. **The 5 V stays empty** |
| Pins `4` and `5` | Polar Base: orders, answers | one 1 kΩ resistor in each wire |
| Pins `28` and `29` | Wi-Fi module, its `RX` and its `TX` | |
| Pins `2` and `3` | FRAM, `SDA` and `SCL` | |
| 3.3 V and ground rows beside these pins | Wi-Fi module, FRAM | |

**The pins.** Three rows: 3.3 V at the edge of the board, ground in the middle, signals inside. Glue three strips side by side: 12 contacts for the signals, 5 and 5 for the others. In one block they cannot go one pin too far, and turned round nothing burns, because the ground is in the middle.

**`J8`.** The drawing of the maker gives 1 ground, 2 D+, 3 D−, 4 5 V. **Find the end with the multimeter:** ground beeps with the metal of the USB socket. Without the 5 V wire, a plug put the wrong way round breaks nothing.

**The four sockets of 3 contacts** all have S, −, + in this order. `ENDSTOP` and `SENSOR` give 3.3 V. **`SERVO` gives 5 V: a home sensor plugged there would destroy its input.** Mark the plugs RA, DEC and BRAKE.

**Wi-Fi module:** its contact 1 is RX, 2 is 3.3 V, 7 is ground, 8 is TX. Solder one 10 kΩ resistor between 2 and 4 (reset). Contact 3 stays free.

### The brake

12 V → MT3608 (24 V) → D4184 → brake. A diode 1N4007 across the two wires of the brake, its band on the side of the +.

Without 24 V the spring holds the axis. So a cut wire, a blown fuse, a stopped program or a dead module all **close** the brake. Only a D4184 that fails short would leave it open: the [first tests](#first-tests) and each evening show it, the brake must click when tracking starts.

### Caps on the board

| Cap | Position |
|---|---|
| **JP2,** 5 V of the USB | **off,** always, once the board is in the mount |
| JP1, JP3, JP4 | off |

## Prepare the modules

1. **MT3608, before the brake is connected.** 12 V on `IN`, multimeter on `OUT`. Turn the small screw anticlockwise, up to 20 turns before anything moves, until it shows **24.0 V**. One drop of nail varnish on the screw.
2. **Program of the ERB,** on the table, nothing else connected: [two minutes](../../../firmware/README.md#hemy-v21).
3. **Program of the Wi-Fi module,** with its adapter: [how](../../../firmware/README.md#wi-fi-module).
4. **FRAM:** pins `A0`, `A1`, `A2` and `WP` not connected.
5. **Back of the MT3608, the D4184 and the FRAM,** once their wires are soldered: cut the solder tails flush. Only 1 mm of foam tape separates them from the metal plate, and the D4184 carries 24 V. Polyimide tape on the plate under them, then the test of step 13 of the [guide](../../build.md): no beep between the metal and the four terminals of the D4184.

## Tests without power

Power board not connected yet. "Beep" = joined.

| Between | Expected |
|---|---|
| Contacts 1 and 2 under the green socket | no lasting beep |
| 3.3 V row and ground row | no lasting beep |
| 3.3 V row and contact 1 under the green socket | no beep |
| `J8`, the two middle pins, then each with the ground | no beep |
| `GEAR MOTOR`, motor plugged in: contacts 1 and 2, then 3 and 4 | about 6 Ω: the two coils. The same on `SELECTOR MOTOR` |
| `GEAR MOTOR`, contacts 2 and 3 | no beep |
| Contact 1 of the round socket of the Polar Base (12 V) and pins `4`, `5` | **no beep** |

A motor that turns the wrong way does no harm here, it is put right [below](#first-tests). A motor with its coils mixed only hums.

## First tests

Bench supply on 13 V, **limited to 0.5 A.** Motors on the table or belts off. Brake connected.

1. **Button pressed:** the lamp of the button lights, less than 0.2 A, the green light of the board flashes. The very first start takes 40 seconds: it cleans the memory.
2. **The brake stays closed.** Turn the shaft of the brake by hand: it holds.
3. Limit at 2 A. Computer on the USB of the saddle: two serial ports appear. On the first one, `:GVP#` gives `On-Step#`.
4. `:GXU1#`, then `:GXU2#`: the answer must **not** contain `GF`. `GF` = this driver does not answer, or has no 12 V: nothing will turn.
5. Give the [date, time and place](../../../firmware/settings.md#date-time-and-place), then `:hF#`, then `:Te#`. **The brake clicks,** the RA motor holds.
6. `:Mw#`, then `:Q#` to stop. The same with `:Mn#`. Then compare with the sky directions of the [guide](../../build.md). Wrong way: `:hF#`, then `:XR1,1#` for RA or `:XR2,1#` for DEC. The same on the phone: **Settings > Direction of the motors**. The mount remembers it.
7. `:Td#`, then `:hF#`: the brake clicks again and the motors are free.
8. Pull the plug of the RA home sensor out and push it in, 12 V **off** each time: `:hD#` changes its first figure when you put a paper in the slot. The same for DEC, second figure.
9. Switch off and on 20 times: it starts 20 times.

> [!WARNING]
> **Never plug or unplug a motor with the 12 V on:** it kills the driver.

## What protects what

| If | Then |
|---|---|
| The supply is reversed | the power board blocks it |
| Short circuit in the mount | F2, 3 A |
| Short circuit in the Polar Base | its own fuse, 2 A, under the mount |
| The mount stops answering, or is switched off, while the Polar Base moves | the base stops by itself: the mount gives it a sign every 20 ms, and after 100 ms without one it stops. Its motors stand still after 0.3 to 0.7 s, depending on their speed (simulated) |
| The mount goes to a target or moves by hand | the Polar Base refuses to move, and stops if it was moving |
| The program stops working | no more steps after 0.5 s in a fast move, brake closed after 7 s, then the chip restarts by itself: motors off |
| The 12 V drops for a moment, and a motor driver forgets its settings | the mount sees it within 2 s, stops, closes the brake, shows error 1 |
| A driver is too hot, or a motor wire touches another one | the driver cuts its motor. On RA the brake gets its order within 0.25 s. Then the mount stops, shows error 1, and does not open the brake before the fault is gone |
| A driver does not answer | the mount refuses to move |
| The memory does not answer | the mount works with its default settings, says it, and refuses the gotos |
| The computer hangs, or its cable is pulled out | tracking goes on, up to the limits. STOP from the phone still works |
| The phone is gone during a move by hand | the move stops after about one second |
| A home sensor is missing or swapped | an axis never turns more than 30° in search of it |
| You press STOP | mount and Polar Base stop, whoever gave the order |

What it does **not** do:

- **DEC has no brake.** Without power, only its reducer holds it: balance the telescope.
- **Nothing feels a collision.** The motor drivers have a function for that, StallGuard, but it feels nothing while the mount follows the sky, and a harmonic reducer pushes very hard before the motor gives up. It exists as an [option](../../../firmware/settings.md#stallguard), off. The limits and your eyes protect the telescope.
- **The push button does not cut the saddle.** It cuts the mount and the Polar Base. Camera and computer on the saddle stay on until you unplug the supply.

## Calculated margins

`python3 check.py` prints them all.

| | Calculated | Limit |
|---|---|---|
| Current of the mount, both motors in a slew | 1.5 A at 10.5 V | 3 A (F2) |
| The mount stands or tracks, the Polar Base moves | 2.2 A at most | 2.25 A (75 % of F2) |
| Current of the brake | 0.06 A | 1 A |
| Home sensors at 3.3 V | 2.3 times the light they need | 1 |
| 3.3 V of the board, Wi-Fi at its peak | 0.43 A | 0.8 A |
| Motor current | 0.71 A RMS in slews | 0.9 A for the motor, 1.4 A for the board |

[check.py](check.py) · [connectors](connectors-v2.1.csv)
