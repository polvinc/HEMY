# Saddle USB-C board (Saddle kit): netlist read back from saddleusb.kicad_pcb

**Prototype. This board has never been made or tested.** Written by check.py from the saved board file.

## By net

| Net | Pads |
|---|---|
| VBUS_C | D1.2, J1.A4, J1.A9, J1.B4, J1.B9, JP1.1, R3.1 |
| VUSB | C1.1, D1.1, JP1.2, P5.1, R4.1, R4.2, U1.5 |
| D+ | J1.A6, J1.B6, P3.1, U1.1, U1.6 |
| D- | J1.A7, J1.B7, P4.1, U1.3, U1.4 |
| CC1 | J1.A5, R1.1 |
| CC2 | J1.B5, R2.1 |
| BRAID | C2.1, P1.1 |
| GND | C1.2, C2.2, J1.A1, J1.A12, J1.B1, J1.B12, J1.SH, P2.1, R1.2, R2.2, R3.2, U1.2 |
| not connected | J1.A8, J1.B8 |

R4 is a 0 ohm link: both pads are VUSB. It carries VUSB over the D+ track to U1 pin 5. **R4 must be fitted**: in copper alone, VUSB is two separate pieces.

## By part

| Ref | Value | Pads |
|---|---|---|
| C1 | 1uF 25V | 1 = VUSB, 2 = GND |
| C2 | 10nF | 1 = BRAID, 2 = GND |
| D1 | PMEG2010AEB | 1 = VUSB, 2 = VBUS_C |
| J1 | USB4105-GF-A | A1 = GND, A4 = VBUS_C, A5 = CC1, A6 = D+, A7 = D-, A8 = not connected, A9 = VBUS_C, A12 = GND, B1 = GND, B4 = VBUS_C, B5 = CC2, B6 = D+, B7 = D-, B8 = not connected, B9 = VBUS_C, B12 = GND, SH = GND |
| JP1 | open | 1 = VBUS_C, 2 = VUSB |
| P1 | BRAID | 1 = BRAID |
| P2 | GND | 1 = GND |
| P3 | D+ | 1 = D+ |
| P4 | D- | 1 = D- |
| P5 | VUSB | 1 = VUSB |
| R1 | 5.1k 1% | 1 = CC1, 2 = GND |
| R2 | 5.1k 1% | 1 = CC2, 2 = GND |
| R3 | 1k | 1 = VBUS_C, 2 = GND |
| R4 | 0R link | 1 = VUSB, 2 = VUSB |
| U1 | USBLC6-2SC6 | 1 = D+, 2 = GND, 3 = D-, 4 = D-, 5 = VUSB, 6 = D+ |

## Checks made on the board file

- PASS: U1 pin 5 is on VUSB (after the diode), not on VBUS_C
- PASS: U1: 1 and 6 = D+, 3 and 4 = D-, 2 = GND
- PASS: CC1: J1.A5 to R1 to GND, nothing else on the net
- PASS: CC2: J1.B5 to R2 to GND, nothing else on the net
- PASS: R1 and R2 are 5.1 kohm
- PASS: D1: anode (pin 2) on VBUS_C, cathode (pin 1) on VUSB
- PASS: D1: the bar printed on the board is on the cathode side
- PASS: BRAID: only P1 and C2.1; C2.2 on GND, so the capacitor is the only link
- PASS: Cable pads P1 BRAID, P2 GND, P3 D+, P4 D-, P5 VUSB at x = -10.4, y = -40, -38, -36, -34, -32
- PASS: J1: A6 and B6 on D+, A7 and B7 on D-
- PASS: J1: A4, A9, B4, B9 on VBUS_C
- PASS: J1: A1, A12, B1, B12 and shell on GND
- PASS: J1: A8 and B8 not connected
- PASS: JP1 sits across D1 (open unless bridged with solder)
- PASS: R3 (1 kohm) from VBUS_C to GND
- PASS: C1 from VUSB to GND
- PASS: No 12 V net on the board
- PASS: 0 unconnected items, with R4 counted as a closed link between its two pads
- PASS: R4 MUST BE FITTED: without it U1 pin 5 is joined to nothing. Every other net is one piece of copper
- PASS: No track on the bottom side: it is all ground plane
- PASS: No via on D+, D- or any other signal: all vias are GND
- PASS: Bottom ground plane is one single piece, area 298 mm2
- PASS: Ground plane present under the full width of D+ and D-, except within 1.25 mm of the centre of cable pads P2, P3, P4 (57 of 903 sample points, all at x < -9.35)
- PASS: Track length J1 to cable pads: D+ 21.1 mm, D- 19.6 mm from A7 and 18.6 mm from B7
- PASS: H1: nearest copper on the parts side is 2.74 mm from the screw axis (a 5 mm washer reaches 2.65 mm)
- PASS: H2: nearest copper on the parts side is 2.74 mm from the screw axis (a 5 mm washer reaches 2.65 mm)
- PASS: Parts list: quantity of J1 is 1
- PASS: Parts list: quantity of U1 is 1
- PASS: Parts list: quantity of D1 is 1
- PASS: Parts list: quantity of R1,R2 is 2
- PASS: Parts list: quantity of R3 is 1
- PASS: Parts list: quantity of R4 is 1
- PASS: Parts list: quantity of C1 is 1
- PASS: Parts list: quantity of C2 is 1
- PASS: Parts list: same parts as the board (C1, C2, D1, J1, R1, R2, R3, R4, U1)

## Soldering by hand

1. J1 first. Solder paste and a hot plate or hot air is the easy way. With an iron: flux, tack the shell stakes, then the contacts, then remove bridges with braid.
2. Then U1, D1 (bar towards the letter K), R1 to R4, C1, C2. The large ground areas are joined to the pads by thin spokes, so a normal iron is enough.
3. JP1: **leave it open with the PCB09 adapter**, because D1 is then the only part that blocks a 5 V coming back. **Close it with solder with the link board of the v2.0 kit** (../linkboard): the Teensy would otherwise get too little voltage. **HEMY v2.1: open.**
   Fit R4 too: it is a 0 ohm link, not an option. Without it U1 no longer clamps to the 5 V line.
4. The shell stakes of J1 must not stick out under the board, or it will not lie flat in the drawer. Cut and file the solder flush, or use the version with short stakes, USB4105-GF-A-060 (same pads).
5. Cable wires go in from the top (parts side). Solder on top and cut them flush underneath: the drawer in the CAD leaves only 0.5 mm there.
6. Before use, with an ohmmeter and nothing plugged in: +5V, D+, D-, GND and BRAID must not touch each other. VBUS_C (R3, end nearest R2) to GND reads about 1 kohm.
