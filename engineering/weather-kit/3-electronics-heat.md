# Weather kit study: electronics, connections, heat, condensation

27-28 December 2026. **Nothing here is built or tested.** How each figure is known: **[3D]** measured in `freecad/HEMY v2.0 mount.FCStd`, **[calc]** calculated (`scripts/heat.py`, results in `heat.txt`), **[repo]** read in a file, **[web]** page opened, **[snippet]** seen only in a search result (page refused or not opened), **[est]** estimated.
Axes of the 3D model: Z = RA axis (+Z = away from the flange), X = DEC axis, saddle at -X, bottom plate A06 at X = 50 to 52.

## 1. Answer in short

1. **No board has to change.** Leave the present sockets of PCB01 as they are, and cover them with a small sealed **connection box of plastic** on the A06 side. Short leads go from the old sockets to sealed connectors in the box.
2. **Put every connector on the wall of the box that looks at the flange (-Z).** This wall points straight down in alt-az, and stays 30 to 60 degrees below the horizon in equatorial, *whatever the RA angle*, because -Z is the RA axis itself. No other side of the mount has this property.
3. **12 V:** 2-pin SP13 connector. **USB:** IP67 USB-C panel lead with cap, for set-up and astronomy, not for a permanent link. **Ethernet:** no socket on the mount. An outdoor access point at the foot of the mast carries the Ethernet cable, and the last metre is Wi-Fi.
4. **Wi-Fi antenna: inside the plastic box.** C19 is IP65 and can stay, but its hole is in the top plate, the face that takes all the rain.
5. **Heat is fine in use; the sun is the real load.** A dark box in still air at 35 C can reach about 63 C at the wall. A light colour or a light cover brings it to about 48 C.
6. **Humid air is a small problem, sucked-in rain is the big one.** Breathing brings less than 1 g of water a year. One cold shower on a hot box with a wet leak can suck in up to about 100 g. So: **one membrane vent, placed where water never stands**, and no reliance on desiccant.
7. **Leave the mount powered, motors off:** about 1.6 W [est], about 16 kWh a year. It keeps the boards dry and keeps the processor above 0 C.

**Strong points of v2.0 for this job:** all the sockets sit in one 50 x 12 mm zone; the volume is small (0.7 L of air); the aluminium box sheds heat well; idle power is very low; 12 V only, so no mains at the mast; the RA brake closes by itself when the power goes.

## 2. What shows outside today

| Item | Where (mm) | Opening | Sealed today? |
|---|---|---|---|
| Switch PS1 | A06, y -4.0 to 2.0, z 100.9 to 109.4 [3D] | 6.0 x 8.5 | No. Sticks out 1.2 mm from A06 |
| 12 V jack DC1, 5.5 x 2.1 | A06, y -15.0 to -5.7, z 98.1 to 109.6 | 9.3 x 11.5 | No |
| SHC jack CN1 | A06, y -34 to -28, z 103.9 to 109.9 | round 6.0 | No. Unused, carries 5 V [repo] |
| USB-C CN2 | A06, y -47.75 to -38.25, z 105.8 to 109.6 | 9.5 x 3.8 | No. **Only 2.25 mm from the edge of the plate** |
| Wi-Fi SMA C16 | A05, x -39, y 30 | round 6.5 | No seal listed. A05 is the top face |
| GPS antenna C17 | A05, 25.3 x 25.3 | square | Printed cover B02, no gasket |
| Saddle sockets PCB07 (option) | A09, side y = -50 | jack + USB-C | No. They lead to the hollow DEC shaft |
| Flange jack PCB08 (option) | A11 | jack | No. It leads to the hollow RA shaft |

Consequences:

- The USB opening leaves a 2.25 mm land: **a gasket cannot seal between this opening and the edge of the present A06.** The new rear plate must overlap the edges of A03/A04/A05, or the box must seal on a wider plate.
- PCB07 and PCB08 have no place on an outdoor mount: remove them and blank their openings. The Power kit's XT60 inlet is not sealed either (no IP figure in its pages).
- PS1 stays ON inside the box. The real switch is the plug of the 12 V supply, indoors.

### Room behind A06 [3D, 1 mm grid, cables not counted]

| Zone on A06 | Free depth | Largest circle |
|---|---|---|
| y 1 to 49, z 71 to 118 (behind it: DEC motor) | **12 mm** | diameter 48 at (25.5 ; 94.5) |
| Between the motors, around (6.5 ; 65.5) | more than 30 mm | diameter 18. The motor cable fold and brake wires are near |
| y -45 to -10, z 55 to 92 (behind it: RA motor) | 2 to 10 mm | none |
| Around the present sockets | 0: they touch the plate | none |

So there is **no room for sealed connectors behind a flat plate**, except one small one between the motors. A box outside is simpler, and nothing is soldered on the main board.

## 3. Connections: recommendation

### 3.1 Two ways compared

| | A. Panel connectors on the box (**recommended**) | B. Cable glands on the box |
|---|---|---|
| 12 V | DC plug 5.5 x 2.1 with leads, soldered to an SP13 socket | cable straight through an M16 gland to a DC plug |
| USB | USB-C lead ending in a sealed socket with cap | gland for ready-made USB cables (M25) |
| Take the mount away for astronomy | unscrew two connectors, sealing untouched | open the box, or drag the cables along |
| Soldering | 2 wires | none, or one plug |
| Weak point | the cap must be screwed on when nothing is plugged in | the seal is disturbed at each opening |

### 3.2 Parts

| Part | Data | Price and source |
|---|---|---|
| 12 V panel socket **Weipu SP1312/P2** (male pins on the mount) | hole **13 mm** [web Rapid, for the /S2 version], 13 A, IP68, -40 to 85 C [web DigiKey] | 3.07 EUR ex. VAT [snippet]; [DigiKey page](https://www.digikey.fr/en/products/detail/weipu-connector/SP1312-P2-C/24639200): sold by Weipu through the marketplace, about 27 EUR flat shipping |
| 12 V cable plug **SP1310/S2I** (female, so that no live pin is bare) | same family | **3.79 EUR incl. VAT** [web, [Voelkner](https://www.voelkner.de/hersteller/12913/weipu.html)] |
| Same pair, sexes swapped, one shop | SP1312/S2 + SP1310/P2I | 3.79 + 3.79 EUR incl. VAT, same page. The unplugged cable then shows live pins: switch off first |
| USB-C lead **TRU Components TC-E10T-FT3.1-..., Conrad 3385900** | plug to socket, 0.5 m, IP67, 3 A, -25 to 80 C, hole 15.8 mm [snippet] | price not read (Conrad refuses the reader). [Page](https://www.conrad.at/de/p/usb-c-3-1-stecker-auf-buchse-ip67-gewinde-kabel-0-5-m-tc-e10t-ft3-1-pwf-mt3-1-nwa-0-5pv-s-wasserdichtes-kunststoffka-3385900.html). RS sells an IP67 USB-C panel socket at 37.10 EUR incl. VAT [snippet] |
| Gland for a USB cable **Bopla MBF 25-USB** (way B) | M25 x 1.5, plug up to 18.5 mm passes, cable 3 to 8 mm, IP66/68 [snippet] | 8.19 EUR incl. VAT at RS Ireland [snippet] |
| Vent **Elmeko DEM12** | M12 x 1.5, IP68, 34 L/h at 70 mbar, -40 to 100 C, 1 N.m | **4.00 EUR ex. tax** [web, [Elmeko](https://www.elmeko.de/en/details/druckausgleichselement-dem12)]. Sale to private buyers not checked. Another: Amphenol M12, 5.89 EUR at RS [snippet] |
| Spare RJ45 passage Delock 88147, M20, IP68 | only for a future board | not needed now. Its sister 88149 (USB-A) needs a 20.8 mm hole [web, PDF] |
| Conformal coating Plastik 70, 200 mL | acrylic, can be soldered through | GBP 9.78 ex. VAT [web, [Rapid](https://www.rapidonline.com/kontakt-chemie-74309-ah-plastik-70-pcb-lacquer-200ml-87-0670)] |

**Depth of the SP1312 behind the panel: not found.** No drawing could be opened. Measure the part before the box is frozen; plan 25 mm [est].

### 3.3 Requirements for the connection box

| Need | Value | Known |
|---|---|---|
| Window over the sockets | y -48 to +3, z 97 to 111 | [3D] |
| Clear depth in front of A06 | 40 mm with straight plugs, about 25 mm with right-angle plugs | [est], measure the plugs |
| Lower wall (-Z) | holes 13 mm (12 V), 15.8 mm (USB), 12.5 mm (vent), centres at least 25 mm apart | [est] for the spacing |
| Inside size | about 90 (Y) x 50 (Z) x 40 (X) | [est] |
| Material | light-coloured ASA, PA12 or polycarbonate. **No metal and no carbon fibre:** the antenna is inside | - |
| Position | as high as possible (z above 60): the box turns with RA at a radius of about 108 mm | [calc] |

A bought box is possible: Spelsberg TK PC 99-6, polycarbonate, 94 x 94 x 57 mm, IP66, GBP 11.74 ex. VAT [snippet, Rapid]. It is deeper (radius about 119 mm [calc]) and its bottom must be cut open.

Inside the box, across the 12 V: one TVS diode of 15 V stand-off (type 1.5KE18A), + on the band. It softens surges. Data sheet not opened. It is not a sure protection against a reversed supply: a 3 A supply may never blow the 5 A fuse. The keyed SP13 plug is. The 5 A fuse stays at the supply.

**12 V cable:** outdoor rubber cable. Drop at 14.9 W: 0.30 V for 10 m of 2 x 1.5 mm2; 0.35 V for 20 m of 2 x 2.5 mm2 [calc]. The supply stays indoors. The motors have little margin under 12 V [repo], so do not accept more than 0.5 V.

## 4. Ethernet

### 4.1 What the firmware and the boards allow [repo]

| Way | In the source | On HEMY |
|---|---|---|
| OnStepX on the Teensy + W5500 | `src/lib/ethernet` supports W5100 and W5500; `SERIAL_IP_MODE ETHERNET_W5500` | W5500 needs SPI + 1 select pin. SPI pins 11, 12, 13 are the bus of the two TMC5160, and PCB01 brings them out **only on the driver sockets**. Free pins that can be reached: 36 and 23 on H2 (the Wi-Fi module must go), and the encoder pads H1, behind resistors. Soldering on driver sockets, shared bus, never tried: **no** |
| Ethernet built into the processor | `ETHERNET_TEENSY41` in SmartWebServer | needs the network chip and socket of a Teensy 4.1; PCB01 has neither: **no** |
| SmartWebServer on the T-01 C3 + W5500 | `Pins.Esp32c3.h`: no select pin defined, reset `OFF` | the module has 8 pins, no SPI on H2: **no** |
| SmartWebServer on a bigger ESP32 + W5500 in place of the T-01 C3 | `Pins.Esp32.h`: select 27, reset 26. **No LAN8720** (so no WT32-ETH01) | electrically possible on H2 (3.3 V, GND, TX, RX), but `OPERATIONAL_MODE` is Wi-Fi **or** Ethernet, never both. No room above H2. A project for later |

### 4.2 Outside solutions

| Solution | Price | Good | Less good |
|---|---|---|---|
| **0. Mount joins the home Wi-Fi** (station mode, on the Network page) | 0 | any wired PC of the house reaches it, ports 9996 to 9999 | needs home Wi-Fi in the garden |
| **1. Outdoor access point on the mast, TP-Link EAP110-Outdoor (recommended option)** | **59.95 EUR incl. VAT**, in stock [web, [LDLC](https://www.ldlc.com/en/product/PB00239159.html)] | IP65, -30 to 70 C, 2.55 W, 6 kV protection [web, [Omada](https://www.omadanetworks.com/en/business-networking/omada-wifi-outdoor/eap110-outdoor/)]. One Ethernet cable brings data and its power; injector included. **No copper data line enters the mount** | its power is 24 V passive: use its own injector, never an 802.3af switch |
| 2. Small router as Wi-Fi client, *indoors* near the window (GL.iNet Mango) | about 33 EUR [snippet] | the mount keeps its own network | 0 to 40 C [snippet]: not outdoors |
| 3. Raspberry Pi in a sealed box at the foot, USB to the mount | Pi 4 1 GB: 54.95 EUR, out of stock [web, [LDLC](https://www.ldlc.com/fiche/PB00273911.html)] + box, card, 5 V | wire all the way; can also run INDI or the tracking program | a computer to maintain outdoors |

**Recommend 0 in the kit, 1 as the "Ethernet option" (about 60 EUR), 3 for experts.** Network cable: up to 100 m, outdoor grade.

### 4.3 Three firmware points for a mount that nobody touches [repo]

- **After a power cut the mount can lose its network.** `WifiManager::init()` waits 8 s for the network, then falls back to its own access point until the next restart. A home router often needs longer to boot. By reading only: a retry must be added, or both modes switched on and tested.
- **Transmit power is fixed at 8.5 dBm** for the ESP32-C3 (three lines in `WifiManager.cpp`), when the chip can do about 20. Received level [calc]: -36 dBm at 2 m, -71 dBm at 20 m through one wall (15 dB), -82 dBm at 40 m through walls (20 dB): weak. This is another reason for option 1.
- **Passwords are `password` by default.** On a mount that is on the air all year, they must be changed before the first flash.

## 5. USB

- USB 2.0 cable: 5 m at most [web search, several makers]. The 0.5 m lead inside the box counts: **4 m outside at most**, better 3 m.
- Use it to flash, to set up, and for astronomy beside the mount. For a permanent wired link, use option 3 above.
- A permanent USB cable to the house joins the PC to the mast: surge and ground loop. Not recommended.
- Never connect the saddle USB at the same time [repo]. Without PCB07 this risk is gone.
- **Radio noise, not measured.** Harmonics of a 24 MHz crystal fall on 144.0 and 432.0 MHz [calc; crystal value from general knowledge], the bottom of both bands, not in the satellite parts (145.8 to 146, 435 to 438). The metal box helps. Put clip-on ferrites on the 12 V and USB cables, and unplug USB during contacts. The reverse (5 to 50 W transmitted near the boards) is not known either.

## 6. Wi-Fi antenna

| Question | Answer |
|---|---|
| Does C19 stand the weather? | IP65 [web, [DigiKey](https://www.digikey.fr/en/products/detail/taoglas-limited/GW-26-0112/2690255)], 10.68 EUR. Rain yes. Long sun exposure: not known |
| Does the cable C16 seal in its hole? | Not proven: 6.5 mm round hole [3D], the shopping list asks for no O-ring. Water can also creep in the thread. It needs a bulkhead with O-ring and self-fusing tape |
| Best place | a flexible stick-on antenna **inside the plastic box**, on the wall farthest from A06. The Wi-Fi module is right behind A06 (x up to 49.85 [3D]): 10 cm of cable is enough |
| Part | Taoglas FXP73.07.0100A, 100 mm U.FL cable, about 3.95 EUR ex. VAT [snippet, DigiKey] |
| Old SMA hole | M6 screw, sealing washer, nut |

Still open since v2.0: does the T-01 C3 need a small change to use its external socket? [repo, open points]

The **GPS** window must stay plastic (3 mm at most, no carbon, no metal foil) with a gasket. Keep the GPS: after a power cut it gives date and time alone, and nothing moves without them (`LIMIT_STRICT ON`).

## 7. Heat

Settings [repo]: run 800 mA, slew 1000 mA, hold = half of run = 400 mA. OnStepX multiplies by 0.707, so these are **peak** values. Coil: 6 ohm. Loss of a motor = I_peak2 x R.

| State | Heat inside | Wall above the air, still air, no sun |
|---|---|---|
| **Powered, motors off, brake closed** | 1.6 W [est] | +3 K |
| Both axes on, standing still | 4.9 W | +9 K |
| Astronomy: RA tracks, DEC stands | 7.7 W | +13 K |
| Satellite pass: both axes turn | 10.6 W | +18 K if it lasted for hours |
| Slew, both axes | 14.9 W | not reached: it lasts a minute |

Motors: 3.84 W each in run, 0.96 W in hold, 6.0 W in slew [calc]. Drivers 0.4 W each, boards 1.6 W, brake about 0.9 W [est]. Model: 0.058 m2 of useful surface, about 0.5 to 0.6 W/K. Inner air is some 40 to 100 % further up [est].

- **A pass of 12 min warms the box by about 3 K only** (time constant about 1 h). Satellite work is lighter for the mount than a night of astronomy.
- **Two motors at their rated 0.9 A on two phases would give 19 W.** The present settings are far below: keep them.

Sun (950 W/m2, air at 35 C, satellite duty, mean 3.5 W) [calc]:

| Outside | Wall, still air | Wall, light wind 1.5 m/s |
|---|---|---|
| Black anodised (the author's side plates) | **63 C** | 53 C |
| Red anodised [est] | 59 C | 50 C |
| White paint or light cover | **48 C** | 43 C |

Limits: processor 95 C at the chip [snippet], ML1220 cell 60 C [snippet], USB lead 80 C. At 63 C the cell is above its limit and the processor has little margin (its chip runs perhaps 25 K above the air [est]). **So a light colour, or a light cover with an air gap, is part of the kit, not decoration.** The firmware already reads the chip temperature and the web page can show it: a free thermometer for the first summer.

## 8. Condensation and pressure

Free air: box 1024 cm3 less 342 cm3 of parts = **0.68 L** [3D]; about 0.9 L with the connection box [est].

| Question | Result [calc] |
|---|---|
| Air exchanged by day/night (15 K mean) | about 0.05 L a day, 17 L a year |
| Water brought by this air | **0.14 g a year** at 8 g/m3, 0.3 g if always saturated at 20 C |
| Sealed box, 60 to 20 C in a shower | **-122 mbar**, 120 N on the top plate. Gore: about 70 mbar already makes seals leak after repeated cycles ([Gore](https://www.gore.com/resources/gore-protective-vents-telecommunication-systems) [snippet]) |
| Same shower, with a leak under water | sucks in up to **108 mL of water**: centuries of breathing in one go |
| Same shower, with one M12 vent | 0.7 L/h, **1.5 mbar** left |
| Vapour through the vent | the box follows the outside humidity within hours |
| Worst dew in one night | about 8 mg in the air of the box: a film of 0.1 micrometre, gone in the morning |

| Measure | Verdict |
|---|---|
| **Membrane vent M12** | **Yes, one**, on the -Z wall of the box. Never on the top plate: a film of water blocks it |
| **Stay powered** | **Yes.** +3 K on the walls, more on the boards: humidity near the parts falls from 100 % to about 80 % or less. 16 kWh a year, with the loss of the supply |
| **Conformal coating** | **Yes, recommended**, as insurance: PCB01, PCB05, drivers. Mask all sockets, U.FL plugs, switch, battery holder, M.2 connector, H1, and the metal back of the Wi-Fi shield if any. Do it after the repairs of U11 and PCB05 |
| **Desiccant** | Only a 10 g bag on closing day. With a vent it would take in about 49 g a year: it is full in a few weeks |
| Fully sealed box without vent | No |
| Heating resistor | Not needed. If a winter shows dew, 2 W is enough |

Clear night: an unpowered painted box falls about 5 K below the air, so dew forms on and in it. Powered at 1.6 W it stays about 1.5 K below; a cover above it also hides it from the sky [calc].

## 9. Cold, down to -15 C

| Part | Limit | Verdict |
|---|---|---|
| Processor MIMXRT1062**DVL6B** (read on `2025-HEMY2-ASM-STEP16-01.jpg`) | **0 to 95 C at the chip** [snippet, Future Electronics, NXP] | Consumer grade. Powered, it warms itself above 0 C [est]. **A start after a long cut at -15 C is outside its data sheet.** It may well work; nobody can promise it |
| Reducers, grease | Unknown for the ZXK17. Harmonic Drive's SK-1A: 0 to 40 C air ([data sheet](https://www.perma-tec.com/_Resources/Lubricants/Harmonic%20Drive%20AG/HARMONIC_GREASE_SK_1A_TDS_de.pdf) [snippet]) | Stiffer when cold: the motors can stall. Below about 0 C: slew at half speed (`:SX93,5#`), and warm up first |
| Belts GT2, neoprene | Gates: -34 to 82 C [snippet]; ours are unbranded | Good |
| Brake SWB-003 | no figure found | Risk is frost between the discs, so keep it dry. Powered box: good |
| ML1220 cell | -20 to 60 C [snippet] | Good |
| SP13, USB lead, vent | -40 / -25 / -40 C | Good |

**Free warm-up:** both motors on, standing still, give 4.9 W: about +9 K after two hours. The RA brake is then open, so only with a balanced antenna.

## 10. Repairs that this kit makes compulsory [repo]

An unattended mount restarts alone after each power cut, with an antenna in the wind.

1. **Resistor 1.5 to 2.2 kohm on PCB05, pins 1 and 3 of P1.** Without it, the RA brake opens for about 1.5 s at each restart, and also if the contact `M1_ENA` fails.
2. **Bridge pins 3 and 4 of the memory U11.** A bad reading at start-up can erase the settings.
3. **Polarity:** the SP13 plug goes in one way only. Check once, at the build.

## 11. Lightning, honest advice

- **Nothing in this kit survives a direct strike.** The aim is to protect people and the house, and to limit damage from strikes nearby.
- An antenna in the garden must be earthed. A Kathrein manual, after the antenna standard, exempts only antennas more than 2 m below the roof edge **and** less than 1.5 m from the building ([manual](https://www.manualslib.de/manual/49578/Kathrein-Ara-20.html?page=11) [web]). A garden mast is not in this case.
- Same source: earth wire of **16 mm2 copper** (or 25 mm2 aluminium, 50 mm2 steel), bonding 4 mm2 copper, coax screens bonded to the mast.
- So: metal mast in the ground, or earth rod at its foot; 16 mm2 wire; coax screen and mount bonded to the mast; this earth joined to the earth of the house. National rules differ: ask an electrician.
- Do not trust the reducers to carry this earth: use a flexible strap from the mast to the body, long enough for RA.
- **Before a storm, unplug at the house:** 12 V, coax, Ethernet. This is worth more than any arrester. With Wi-Fi on the last metre, only the 12 V and the coax reach the mount.
- Coax arrester at the house entry: useful, on the radio side, not counted in the kit.

## 12. Budget of this part

| Item | EUR incl. tax |
|---|---|
| SP13 pair, DC plug with leads, TVS | about 13 [est from 7.6 EUR read] |
| USB-C sealed lead | 15 to 37, price to be read |
| Vent, antenna, plugs for old holes | about 12 |
| Coating, small desiccant bag | about 18 |
| Outdoor cable 10 m, ferrites | about 20 [est] |
| **In the kit, without the box itself and shipping** | **about 80 to 100** |
| Option Ethernet: EAP110-Outdoor | 60 |

Five shops for small sums: shipping can exceed the parts. Group the order; DigiKey's flat fee alone is about 27 EUR.

## 13. Not known

- Depth of the SP1312 and of the USB lead behind the panel; real size of the plugs.
- Price of the USB-C lead. Prices marked [snippet] must be read again before an order.
- Real current of the mount: never measured [repo]. One ammeter reading would replace most estimates of section 7.
- Cold torque of the ZXK17 reducers. Test: one night at -5 C or below, or a freezer, without load.
- Reconnection of the Wi-Fi after a power cut: to try on the bench.
- Radio noise made by the mount on 145 and 435 MHz, and effect of the transmitter on it.
