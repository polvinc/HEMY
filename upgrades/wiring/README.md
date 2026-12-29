[Home](../../README.md) · [All upgrades](../README.md) · [Power kit](../power/README.md) · [Saddle kit](../saddle/README.md) · [Homing kit](../homing/README.md) · [Rules](../rules.md) · **Wiring**

# Wiring of the upgrades

Every wire and every pin of a HEMY v2.0 with its kits. The lengths are calculated: nobody has built these kits yet. The steps are in the guide of each kit. Mount without a kit: [wiring of v2.0](../../hemy-v2.0/wiring.md).

RA is the axis that follows the sky, DEC the one that chooses the target. XT60, XT30 and MR30 are plugs. AWG is the size of a wire: 14 is thicker than 18.

**For the workshop: [everything in one A3 PDF](wiring-diagram.pdf),** with the lengths to strip, the heat-shrink, the zip ties and every check with the multimeter.

<!-- same: supply-kits -->
**With the Power or the Saddle kit: 11 to 15 V only.** The sockets of the saddle give the voltage of your supply: 19 V would go into your camera.

## The whole diagram

<img src="pictures/wiring-overview.svg" width="900" alt="Complete wiring diagram: saddle at the top, main board and fuse board in the middle, flange and supply cable at the bottom">

## Before you connect

- **IN1 has no key.** Contact 1, square pad, on the side of the switch, is ground. Contact 2 is +12 V. Reversed, it can destroy the main board. Its plug also fits `U13` (USB) and `H2` (Wi-Fi): never put it there.
- **The bare pins of the IN1 plug are live** with the Power kit. Unplug the supply first, always.
- **On `INPUT` and `SADDLE`, the female half is on the side of the battery.** Never swap the halves.
- **A square pad is not always ground.** It is − on the fuse board and on IN1, but + on the outlets of the new saddle, and +5 V on the pins of the USB adapter.
- **USB adapter PCB09:** `GND` must beep with the round pin at the end of the other face. No beep (file of 23 April 2025): join them with an insulated wire. Never to the square pin: it is +5 V.
- **Never more than 10.5 A in all.** Fuses protect against a short circuit, not against a small overload. The value of each fuse is in the [rules](../rules.md#which-fuses-which-current).

## All the wires

Copper wire, silicone insulation rated 200 °C, because eight wires run together. "Tape 40, cut 85" means: pass the wires through their tube, pull them straight, put the middle of a strip of tape 40 mm from the end of the tube, and cut at 85 mm. The ends to strip are included.

| No. | Wire | From | To | Cut | Fuse |
|---|---|---|---|---|---|
|  | **Supply cable, Power kit** |  |  |  |  |
| 1 | red 14 AWG | battery + | F0 holder 1 | 200 mm at most | – |
| 2 | red 14 AWG | F0 holder 2 | XT60H-F plug + | 1.5 m at most, wire 1 included | F0 |
| 3 | black 14 AWG | battery − | XT60H-F plug − | 1.5 m at most | F0 |
|  | **Flange, Power kit** |  |  |  |  |
| 4 | red 16 AWG | XT60E1-M inlet + | F3 board `IN` | 42 mm, 44 at most | F0 |
| 5 | red 16 AWG | F3 board `OUT` | INPUT, MR30-FB 1 | 260 mm, then tape 40, cut 85 | F3 |
| 6 | black 16 AWG | XT60E1-M inlet − | INPUT, MR30-FB 3 | 240 mm, then tape 40, cut 85 | F3 |
|  | **Fuse board, Power kit** |  |  |  |  |
| 7, 8 | red / black 16 AWG | INPUT, MR30-M 1 / 3 | fuse board `IN` + / `IN` − | 107 mm (104 to 110 mm) | F3 |
| 9, 10 | red / black 16 AWG | fuse board `SADDLE` + / `SADDLE` − | SADDLE, XT30U-F + / − | 92 mm (90 to 93 mm) | F1 |
| 11, 12 | red / black 18 AWG | fuse board `IN1` + / `IN1` − | IN1 plug 2 / 1 | 100 mm | F2 |
|  | **Saddle kit** |  |  |  |  |
| 13, 14 | red / black 16 AWG | SADDLE, XT30U-M + / − | 12 V board W1 / W2 | 300 mm, then tape 43, cut 85. Without Power kit: 350 mm, tape 65, cut 110 | F1 |
| 15 | braid 28 AWG | USB board `BRAID` | PCB09 adapter `GND` | one shielded cable: 300 mm, then cut 130 | – |
| 16 | black 28 AWG | USB board `GND` | PCB09 adapter `GND` | same cable | – |
| 17 | green 28 AWG | USB board `D+` | PCB09 adapter `D+` | same cable | – |
| 18 | white 28 AWG | USB board `D-` | PCB09 adapter `D-` | same cable | – |
| 19 | red 28 AWG | USB board `+5V` | PCB09 adapter `V.USB` | same cable | – |
|  | **Every mount** |  |  |  |  |
| 20, 24 | blue | RA motor / DEC motor B− | MOT1 / MOT2 1 | supplied, 150 mm at least | – |
| 21, 25 | red | RA motor / DEC motor B+ | MOT1 / MOT2 2 | supplied, 150 mm at least | – |
| 22, 26 | black | RA motor / DEC motor A+ | MOT1 / MOT2 3 | supplied, 150 mm at least | – |
| 23, 27 | green | RA motor / DEC motor A− | MOT1 / MOT2 4 | supplied, 150 mm at least | – |
| 28, 29 | yellow | brake | P3 1 / 2 | supplied, do not shorten | – |
| 30 | coaxial | GPS antenna | JP1 | supplied | – |
| 31 | coaxial | SMA socket | Wi-Fi module | supplied, 150 mm | – |
|  | **Lead to IN1, Saddle kit without the Power kit** |  |  |  |  |
| 32 | red 18 AWG | IN1 plug 2 | F1 holder 1 | short | F0 |
| 33 | red 18 AWG | F1 holder 2 | SADDLE, XT30U-F + | measure in the mount | F1 |
| 34 | black 18 AWG | IN1 plug 1 | SADDLE, XT30U-F − | measure in the mount | F1 |
|  | **Harness of the v2.0 saddle** |  |  |  |  |
| 35, 36 | ? | old saddle, H1 4 / 1 | IN1 plug 2 / 1 | existing. With Power kit: tape 47, cut 90, then XT30 | F1 |
| 37 | ? | old saddle, H1 2 | PCB09 adapter `GND` | existing | – |
| 38 | blue | old saddle, H1 3 | PCB09 adapter `D+` | existing | – |
| 39 | yellow | old saddle, H1 6 | PCB09 adapter `D-` | existing | – |
| 40 | ? | old saddle, H1 5 | PCB09 adapter `V.USB` | existing | – |
|  | **Homing kit** |  |  |  |  |
| 41, 44 | black | RA sensor / DEC sensor 1 | H1 1 / 2 | 250 mm RA, 200 mm DEC | – |
| 42, 45 | red | RA sensor / DEC sensor 2 | H1 7 / 8 | same cables | – |
| 43, 46 | yellow | RA sensor / DEC sensor 4 | H1 3 / 4 | same cables | – |

- **Tape and cut:** good to 1 mm. With the Power kit, the two strips of tape go to slot 3 of the wire guard.
- **Wires 11 and 12:** at the plug, 100 µF 35 V (striped leg on −) and 10 µF 50 V between + and −. With the [IN1 plug board](../power/in1-plug.md): another lead, 110 mm.
- **Wires 15 to 19:** first check the colours of your cable with the multimeter. Some do not follow the standard.
- **Wires 20 to 23:** the RA motor of the Quiet kit can have other colours. One coil goes to contacts 1 and 2, the other to 3 and 4.
- **Wires 35 and 36** have no tube: they rub on the DEC pulley (calculated). Put a braided sleeve on them through the whole shaft, and look at them every year.
- **"?":** the colour is not known. Find the wire with the multimeter.

At true size in the PDF, to lay your wires on it:

<img src="pictures/wiring-lengths-3.svg" width="900" alt="Marks and cuts: flange 40 and 85 mm, saddle 43 and 85 mm, USB cable 130 mm, leads of the fuse board 107, 92 and 100 mm">

## Where the cables go

<img src="pictures/wiring-paths.svg" width="900" alt="Section of the mount with the path of the cables, the passages, the zip ties and the lengths">

<a name="contacts"></a>

## Connectors and pins

<img src="pictures/wiring-main-board.svg" width="900" alt="Map of the main board, both faces of the USB adapter, and the pins of IN1, U13, MOT1, MOT2 and P3">

<img src="pictures/wiring-connectors.svg" width="900" alt="Twelve connectors, front face and solder side, with their pins, signals and colours">

| Connector | Contacts |
|---|---|
| **IN1, main board**, female, 2 contacts | 2, on the left: **+12 V**; 1, on the right, square pad, switch side: ground |
| **U13, main board**, female, 2 × 2 contacts | 1, top left: ground; 2, top right: D+; 3, bottom left: **+5 V**; 4, bottom right: D− |
| **USB adapter PCB09, cable pads**, 4 holes of 1.1 mm (USB2) | GND: USB ground; D+; V.USB: **+5 V**; D− |
| **USB adapter PCB09, pins to U13**, 4 male pins (H1), on the back | 3, round, bottom right, at the end of the board: USB ground; 4, top right: D+; 1, square, bottom left: **+5 V**; 2, top left: D− |
| **MOT1 (RA) and MOT2 (DEC)**, screw terminal, 4 ways | 4, at the top: A− (1B); 3: A+ (1A); 2: B+ (2A); 1, at the bottom, square pad: B− (2B) |
| **P3, Brake Driver 1.1 board**, screw terminal, 2 ways | 2, on the left: switched output; 1, on the right: about 23 V |
| **Supply cable plug**, XT60H-F, female: the live side | square end: **+12 V**; chamfered end: ground |
| **Flange inlet**, XT60E1-M, male | square end, towards the centre of the flange: **+12 V**; chamfered end, towards the outside: ground |
| **Inlet fuse board F3**, 2.0 mm holes | IN: + from the XT60; F3, left: input contact; F3, right: output contact; OUT: + to the RA tube |
| **INPUT, both halves**, MR30-FB on the battery side, MR30-M | 1, alone, beyond the groove: **+12 V**; 2, in the middle: empty; 3, at the other end: ground |
| **Fuse board**, 2.0 and 1.5 mm holes | SADDLE +: + of the saddle, after F1; SADDLE −: ground; IN −: ground; IN +: + from the flange; IN1 −: ground; IN1 +: + of the mount, after F2; F1, left: output to SADDLE +; F1, right: power arrives here; F2, left: output to IN1 +; F2, right: power arrives here |
| **SADDLE, both halves**, XT30U-F on the battery side, XT30U-M | square end: **+12 V**; chamfered end: ground |
| **12 V board of the new saddle**, 2.0 mm holes | W1, on the left: **+12 V**; W2, on the right: ground |
| **XT60 outlet of the new saddle (J2)**, XT60PW-F, female | square end, on the left: **+12 V**; rounded end, on the right: ground |
| **Jacks J3 and J4 of the new saddle**, 5.5 × 2.1 mm, 4 A at most | centre: **+12 V**; sleeve: ground |
| **USB board of the new saddle**, 0.9 mm holes | BRAID: shield; GND: USB ground; D+; D−; +5V: **+5 V**; metal shell of the USB-C socket: USB ground |
| **Old v2.0 saddle (PCB07), H1**, 2 × 3 holes | 1, top left, square pad: ground; 2, top right: ground; 3, middle left: D+; 4, middle right: **+12 V**; 5, bottom left: **+5 V**; 6, bottom right: D− |
| **H1, main board**, 8 pads to solder, between the terminals of both motors | 1, the only square one: ground; 2: ground; 3: signal, RA sensor; 4: signal, DEC sensor; 5: empty; 6: empty; 7: **+5 V**; 8: **+5 V** |
| **RA and DEC sensor boards, J1**, JST SH, 4 contacts, 1.0 mm pitch | 1: ground; 2: **+5 V**; 3: empty; 4: signal |

<a name="sensors"></a>

## Home sensors

<img src="pictures/wiring-homing.svg" width="900" alt="Pads H1 of the main board and sensor board of the Homing kit, with the wires of the RA and DEC cables">

**These cables carry 5 V.** Never plug a 3.3 V "Qwiic" module into them. Trust the contacts, not the colours.

## Multimeter check

Supply unplugged, before the first power-up. All the pairs are in the PDF. These five protect your equipment:

| Between | And | Expected |
|---|---|---|
| + of the XT60 inlet | its − | no beep |
| each fuse, F1 and F2 in place | − of the inlet | no lasting beep. A short one is normal: the capacitors charge |
| `IN` + of the fuse board | right-hand contact of F1, fuse out | **not 0 Ω**: otherwise the Pololu module is the wrong way round |
| + of the saddle outlet | each of the four pads of the USB adapter | no beep: 12 V would go into the Teensy |
| + of the inlet, F1, F2 | bare metal: a thread or a brass spacer, never anodised metal | no beep |

The drawings, the tables and the PDF come from one file: [source](source/README.md). To correct a value, change it there.
