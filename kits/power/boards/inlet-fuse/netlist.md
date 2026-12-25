# Inlet fuse board of the Power kit

One 15 A MINI blade fuse, F3, right behind the 12 V inlet of the base flange. Two nets only, IN and OUT, joined by the fuse.

**Prototype: never made, never tested.** Everything below is computed or compared with drawings. Have it reviewed by a qualified person before use.

## Netlist, read back from inlet.kicad_pcb

Positions in mm, seen from the parts side: u to the right, v up, from the lower left corner.

| Net | Pad | Function | u | v | Hole |
|---|---|---|---|---|---|
| IN | F3.1 | left contact of the fuse holder | 3.05 | 8.45 | 1.75 plated |
| IN | F3.1 | left contact of the fuse holder | 3.05 | 5.05 | 1.75 plated |
| IN | W1.1 | wire from the + of the XT60 | 3.05 | 11.70 | 2.00 plated |
| OUT | F3.2 | right contact of the fuse holder | 12.95 | 8.45 | 1.75 plated |
| OUT | F3.2 | right contact of the fuse holder | 12.95 | 5.05 | 1.75 plated |
| OUT | W2.1 | wire to the RA tube | 12.95 | 1.80 | 2.00 plated |

The two pads F3.1 are the two legs of the same contact, and so are the two pads F3.2. Unconnected items reported by KiCad: 0.

## Interface with the printed box, read back from the file

| What | Value |
|---|---|
| Outline | 16.0 x 13.5 x 1.6 mm, corners 0.5. Usual tolerances of a maker: 0.2 mm on the outline, 10 % on the thickness |
| Holder body | 16.00 x 6.73 x 7.37 mm, centre at u 8.00, v 6.75: it covers v 3.39 to 10.11 over the full length of the board. It can stand out a little beyond the two short edges |
| Fuse in place (MINI, 8.8 mm of body) | top of the fuse 16.2 mm above the parts side, 17.8 mm above the back, if the body of the fuse sits on the holder. Not checked on real parts: leave 1 mm more |
| Ends of the wires on the parts side | 1.5 mm above the board, up to 2 mm with the solder, bare and live |
| Wires behind the board | 3.0 mm outside: the insulation comes to 0.3 mm from the long edge of the board and 0.35 mm from the nearest leg pad |
| Legs behind the board | 2.79 - 1.60 = 1.19 mm, holder pushed flat (1.03 to 1.35 mm with the tolerance of the board). Limit with the solder: 1.5 mm |
| Height in inlet.step | the board is drawn 1.44 mm thick there (its core, without copper and mask) and the parts start at 1.56: take 1.6 mm for the box |
| Smallest distance between IN and OUT copper | 2.00 mm |
| Smallest distance from copper to the board edge | 0.50 mm |
| Copper left round the wire holes, on the side of the board edge | 0.30 mm. JLCPCB asks for 0.254 mm with 2 oz copper. On the other sides the hole is in solid copper |

**Direction of the legs.** On the maker's drawing (Keystone catalogue page 42, box 3568, "Mounting Detail" and end view), the two legs of one contact are 3.4 mm apart **across** the holder, on its 6.73 mm side: here along v, at v 5.05 and 8.45. The 9.9 mm between the contacts is along the holder, on u.

**Leg holes.** The maker draws 1.60 mm. This board has 1.75 mm on purpose: a leg of 1.57 x 0.41 mm is 1.62 mm across its corners, and a plated hole can come out 0.08 mm smaller than ordered.

## How to solder it

General advice, not tried on a real board. There is no thermal relief: every joint sits in solid copper on both faces and needs a strong iron.

1. Use a 60-80 W iron with a 2 to 3 mm chisel tip. Add flux. Do not thread the wires through the printed box: it is open on top, and the finished board is lowered into it.
2. **Wires first, before the holder**, so that the iron cannot melt its body. Red 16 AWG silicone wire. Strip about 4 mm, twist, tin lightly.
3. The wires come **from the back**, the side marked TAILS MAX 1.5 mm. Push the bare end through until the insulation touches the board, and solder on the **parts side**, the side with the two long white lines. IN is the wire from the + of the XT60. OUT is the wire that goes to the RA tube.
4. Solder until the pad is wet all round. Cut the end of the wire at 1.5 mm above the board. **No solder on or beyond the white line**: the holder must sit flat there. No loose strand. Do it well now: once the holder is on, its side wall is only 0.3 mm from the pad. For a repair the iron can then only come from the edge of the board or from the two ends of the pad, tilted away from the holder.
5. **Holder** on the parts side, between the two white lines. Both directions are the same: it has no plus side. The legs go in with little play (1.62 mm across the corners, holes 1.75). Push straight and evenly until the body touches the board. If they do not enter, do not drill: a drill removes the copper inside the hole.
6. Turn the board over, so that it rests on the holder, and bend the two wires outwards, away from the legs. Solder the four legs from the back. **The wire joint is only 3.3 mm away in the same copper and can melt again: do not pull or move the wires, and let the board cool between two legs.** Then look at the two wire joints again. The legs stand 1.2 mm behind the board by themselves. With the solder, nothing may stand more than 1.5 mm: cut or file what is higher.
7. Remove the flux. Look at the six joints with a magnifier.
8. Lead both wires straight away from the board. No wire may press on the soldered legs: a sharp leg can cut the insulation. Fix the wires in the box, so that a pulled wire does not pull on its joint.

## Checks with a multimeter, supply unplugged

| Fuse | Between | Expected |
|---|---|---|
| out | IN and OUT | **no continuity**. If it beeps, something bypasses the fuse: do not use the board |
| out | wire IN and the left contact of the holder | 0 ohm |
| out | wire OUT and the right contact of the holder | 0 ohm |
| in | IN and OUT | 0 ohm (less than 0.1 ohm on most meters) |
| in, board in the mount | IN or OUT and the bare metal of the mount: a thread, a brass spacer. Anodising is an insulator and would hide a fault | no continuity |
| in, board in the mount | + of the XT60 and + of the connector after the RA tube | 0 ohm, and no continuity with the fuse out |

## First power-up

1. On a bench, supply set to 13 V and limited to 0.5 A, nothing connected to OUT. Fuse out: 13 V on IN, nothing on OUT. Fuse in: 13 V on both.
2. Load it step by step up to the current you will really use, 10.5 A at most. At 10.5 A expect about 50 to 70 mV across the fuse alone, and 60 to 100 mV between the ends of the wires IN and OUT on the board, contacts included (their part is assumed). More than 130 mV means a bad contact or a bad joint: stop, it would give off more than 1.3 W.
3. After one hour, box closed, measure the temperature on the holder. Stop if it is above 80 C. This limit is for a box in ASA or PA12.

## Limits

- **12 V systems only, 11 to 15 V. Never 19 V.**
- **15 A MINI fuse (blue), never more.** Fuses up to 30 A fit in the holder, but the wire could then overheat before the fuse opens. Never a piece of wire or foil.
- 10.5 A continuous. **A 15 A fuse does not open at 16.5 A**: the maker gives at least 100 hours at 110 %, and 0.75 to 600 seconds at 135 % (20 A).
- This fuse protects what comes after it. The short wire from the XT60 to IN is **not** protected by it: keep it as short as possible. The 15 A fuse F0 in the supply cable, close to the battery, stays mandatory. F0 and F3 have the same value: in a short circuit either one can open, or both. Check both.
- The joints on both faces are bare and live. Use the board only inside its closed plastic box, never against the metal of the mount.
- It does not protect against a reversed supply or a voltage that is too high.
- The IN side stays live with the fuse out. **Unplug the mount before you touch the fuse.**
- The fuse can break 1000 A at most (32 V). A strong battery pack plugged in without its cable can give more in a short circuit.

## Heat

The copper is not the problem: see current.txt. The fuse is. It gives off 0.5 to 0.7 W at 10.5 A and 1.2 to 1.8 W at 16.5 A (4.58 mohm cold, 98 mV at 15 A, Littelfuse 297 data sheet), and the contacts add to this. A rough estimate for this small part, cooled only by still air and by its two wires, is at the end of current.txt: about 35 to 50 K above the air round it at 10.5 A, and 90 to 130 K at 16.5 A. This is good to a factor of 1.5 at best. In a closed box the air round the part is itself warmer than the air outside. Print the box in ASA or PA12, never in PETG, which softens at about 75 to 80 C. At 16.5 A for hours the part could get too hot even for ASA: do not plan for it, and measure.
