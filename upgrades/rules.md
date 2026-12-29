[Home](../README.md) · [All upgrades](README.md) · **Rules** · [Wiring](wiring/README.md) · [Firmware](../firmware/README.md) · *[En français](rules.fr.md)*

# Rules for every kit

Read this page before you open the mount.

## Which fuses, which current

<!-- same: supply-kits -->
**With the Power or the Saddle kit: 11 to 15 V only.** The sockets of the saddle give the voltage of your supply: 19 V would go into your camera.

| Your mount | F0, supply cable | F3, plug | F1, saddle | F2, mount | Current for the saddle |
|---|---|---|---|---|---|
| v2.0 | 5 A | none | 3 A in line | none | about 2.4 A |
| Power kit | 15 A | 15 A | **3 A** | 5 A | 2.4 A |
| Saddle kit | **5 A** | none | **3 A in line** | none | 2.4 A |
| Power + Saddle | 15 A | 15 A | 10 A | 5 A | 5 A, then 7.5 A after the [one-hour test](power/build.md#before-the-telescope) |

- **F0 is never optional.** It sits less than 20 cm from the + of the battery.
- **Never plug a battery pack straight into the mount.** A charged four-cell pack gives 16.8 V.
- Without the Power kit, stay below 5 A in all.

## Which kits go together

All of them. Power and Saddle: best on the same day. Homing needs both. Order: Quiet (settings, then motor), Power and Saddle, Homing. Set the [options of the firmware](../firmware/settings.md#options-of-your-mount) for each kit.

## Before you open the mount

1. Telescope off. Go to the home position with the motors: saddle (the part that holds the telescope) on top, its groove parallel to RA, the axis that follows the sky.
2. **Unplug the supply and the USB cables.** The switch does not cut the saddle.
3. Take photos of the wires. Mark the + of the plug on `IN1`, the 12 V input of the main board.
4. **Never remove the 4 recessed screws in the output ring of a reducer:** they hold it closed. No M3 longer than 30 mm in this ring.
5. Close with the [right torques](../hemy-v2.0/assembly.md#the-28-screws-of-the-frame). Top plate: 0.7 N·m, not 1.0.
6. RA belt touched? Do the [brake test](../hemy-v2.0/assembly.md#step-18-test-the-brake-without-a-telescope) again.

<!-- same: dec -->
**The DEC axis has no brake.** Balance the tube. Hold it from switch-on until the mount tracks, and when you switch off.

## Solder and crimp

1. Copper wire, silicone insulation, 200 °C inside the mount.
2. Pass the wire through its tube and slide the heat-shrink on **before** you solder.
3. Plug the other half in: it holds the contacts straight.
4. Red is +. XT60 and XT30: + on the **square end**.
5. The female half is always on the side of the battery.
6. Insulate each joint. No bare metal shows.
7. Crimp only with the tool made for the contact. Then pull: the wire must not move.
8. No threadlocker on printed parts: it attacks ASA.
9. Before power: no beep between + and −.
10. To test the metal of the mount, touch a thread or a brass spacer: anodising does not conduct.

## Tools for any work inside the mount

Hex keys 1.5 to 3 mm. Torque screwdriver 0.3 to 1.0 N·m. Torque driver for 1.8 N·m, 2.5 mm bit, 6 mm thick at most over its last 10 mm. Spanner 5.5 mm. Multimeter. Medium threadlocker, paint marker, lamp, small mirror, wooden stick. To solder: iron of 60 W or more, and a bench supply with an adjustable current limit.

## Check the cables before you close

Supply unplugged. Again after the first night, then once a year.

1. No tie broken or yellowed, no tape or base unstuck. The cable of the Wi-Fi antenna is tied, 8 mm or more from the DEC belt.
2. Push each cable with the stick towards the nearest belt: it must not reach it.
3. Turn each large pulley by hand, one turn each way: nothing rubs, no cable moves.
4. Count the cut ends of ties: none stays inside.
