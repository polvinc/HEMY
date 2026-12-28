# Use the Saddle kit

[All upgrades](../README.md) · [Saddle kit](README.md) · [Order](order.md) · [Build](build.md) · **Use**

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

[Every night](#use) · [Repair: take the drawer out](#take-the-drawer-out-with-the-power-kit) · [Go back to v2.0](#go-back-to-v20)

<!-- same: supply-kits -->
**With the Power or the Saddle kit: 11 to 15 V only.** The sockets of the saddle give the voltage of your supply: 19 V would go into your camera.

On this page, a "mount step" is a step of [Fit it on the mount](build.md#fit-it-on-the-mount), and a "bench step" is a step of [Prepare the saddle on the bench](build.md#prepare-the-saddle-on-the-bench).

## Use

- **Before you switch on, look at DEC too:** groove parallel to the RA axis, drawer on the side noted in mount step 12. If it is on the other side, turn the axis back by half a turn, the same way it came.
- **XT60:** power box, dew heaters, anything above 4 A. The + is on the square end of the connector, on the left seen from outside. Check it with a multimeter before you plug in a device.
- **5.5 × 2.1 mm jacks:** 4 A at most each, centre positive. Without the Power kit, keep the whole saddle below about 2.4 A: its fuse is only 3 A. Use plugs with a body thinner than 11.5 mm. Do not use 5.5 × 2.5 mm plugs: they fit, but make poor contact.
- **The outlets are live as soon as the supply is connected**, even when the mount switch is off.
- **Never pull on the cables plugged into the saddle.** Tie them to the telescope or to the saddle, with some slack.
- **After the first night, then once a year,** do the [check of the cables](../rules.md#check-the-cables-before-you-close), with the bottom plate off.
- **Once a year, repeat the 3 A test** of the [checks](build.md#check-before-you-put-a-telescope-on-it), with the mount open as the first time: do mount steps 1 and 3 to 7. With the Power kit, take F2 out. Without it, check the + of the lead to IN1 and plug it in again. First get the new ties of [Take the drawer out](#take-the-drawer-out-with-the-power-kit) ready, for the case where the top plate is open. After the test:
  - **with the Power kit,** put F2 back (5 A), then do steps 3 to 5 and 12 to 15 of [Take the drawer out](#take-the-drawer-out-with-the-power-kit): the cradle must come out before you can fit two new long ties;
  - **without this kit,** do mount steps 19, 20, 29 to 36 and 38 to 40.

## Take the drawer out with the Power kit

**If you only want to look at the USB board,** take the telescope off, unplug the supply, remove the two M3x25 screws and lift the lid off: you see its top without any other work.

For any other work, the drawer needs **25 mm of travel** in front of the saddle. The tied wires do not allow it: free them first. You need two new ties of 2.5 × 150 mm (B and C), two of 2.5 × 100 mm (D and brake wires), and two of 3.6 × 300 mm (USB cable). If you open the top plate, add two of 2.5 × 100 mm (motor cables).

1. Telescope off, both axes in their home position. Unplug the supply and the USB cables.
2. Lay the mount on the saddle side, opening upwards. Remove the bottom plate, then lateral plate A. **If you are going to touch the USB board, its cable or the adapter,** also open the top plate now, as in mount steps 5 to 7.
3. Cut tie D, on the brass spacer of the RA motor, and the small tie of the brake wires.
4. Pull the cradle out by 10 mm. Cut ties B and C.
5. Pull the cradle out by 35 mm at most. Separate `SADDLE`. Leave `INPUT` joined.
6. Cut the two long ties of the USB cable, round the RA motor, if they are still there. If the top plate is closed, leave the adapter on U13.
7. Remove the two M3x25 screws and take the lid off. Pull the drawer out by 25 mm, towards the front, and at the same time push the 12 V wires and the USB cable up into the tube, from inside the mount. Never pull on the wires. The tube stays in its place.
8. Do your repair. F4 and F5 are changed from below. **If you touched the USB board, its cable or the adapter,** do bench steps 25 and 26 now, while the drawer is out. The top plate must be open for this. If it is still closed, first push the cradle back to its place: when it is pulled out by 35 mm, the brake wires and the lead to IN1 are too short to open the plate.
9. Push the drawer back into its pocket. Check that the two 12 V wires still make their loop, at least 5 mm under the shelf. Put the lid back and fit the two M3x25 screws, 0.3 N·m at most.
10. Check that the yellow tape is still at 43 mm from the end of the tube, and the braided sleeve half inside the tube.
11. Do the [checks with the multimeter](build.md#checks-with-the-multimeter) again on the 12 V side. The + of the XT60 must not beep with the metal shell of the USB-C socket either.
12. Pass two new long ties round the RA motor and the USB cable, as in mount steps 19 and 20. Do not tighten them yet.
13. Thread two new ties B and C in the wire guard, then do steps 17 to 38 of [Build the Power kit](../power/build.md#tie-the-wires-and-push-the-cradle-in):
    - **if the top plate is still closed,** leave out steps 19 and 20: IN1 and the brake wires are still connected;
    - **if you opened it,** do all these steps, then steps 39 to 45 of that page: they connect everything again and close the top.
14. Hold the cradle with tape and lay the mount as in mount step 24. Then [set the USB loop](build.md#set-the-usb-loop) again and do its card test.
15. Close the mount, as in mount steps 36 and 38 to 40.

**Without the Power kit,** the work is the same without the cradle: cut the tie at the brake spacer and separate the XT30. You need only three new ties: one of 2.5 × 100 mm and two of 3.6 × 300 mm. If you open the top plate, add three of 2.5 × 100 mm, for the motor cables (2) and the brake wires, and close it as in mount steps 29 to 31. The yellow tape is at 65 mm, and you tie the pair again as in mount step 22. Before you connect the supply, do the first of the [checks](build.md#check-before-you-put-a-telescope-on-it) again.

**To take the drawer right off,** there are two ways, both with the adapter unplugged from U13, so with the top plate open:

- unsolder the USB adapter **and** the XT30, then draw the wires up through the tube;
- or unscrew the tube from the telescope side (three M3x8 screws), lift the drawer and the tube out together with their cables, then slide the tube off the cables, as in mount step 17. The saddle stays on the mount.

If you unsoldered a wire, do **all** the [checks with the multimeter](build.md#checks-with-the-multimeter) again before you plug the adapter into U13.

## Go back to v2.0

Keep the old saddle with its board, its cables and its 2-pin plug. You also need three new ties of 2.5 × 100 mm, for the motor cables (2) and the brake wires. If you keep the Power kit, add one of 2.5 × 100 mm (D) and two of 2.5 × 150 mm (B and C).

1. Open the mount as in [steps 1 to 9](build.md#open-the-mount). Do not forget the two long ties of the USB cable, in step 6.
2. Cut the ties of the 12 V pair if they are still there. Without the Power kit, also remove the lead of IN1.
3. Lay the mount on lateral plate B, as in mount step 10. Remove the 12 M3x30 screws. Take the new saddle off with its tube and its cables, without pulling on them.
4. If you had reused the USB adapter of the old saddle, unsolder it from the cable of the new saddle and solder it back to the old cable, following the **names** of the pads. Then put the old saddle back with its class 12.9 M3x30 screws, as in [step 12 of the v2.0 guide](../../hemy-v2.0/assembly.md#step-12-bolt-the-saddle-to-the-dec-reducer): 9 screws, 1.8 N·m.
5. The old saddle has no tube: its 12 V wires rub, at every length, on the edge of the bore of the DEC pulley, which turns 100 times faster than the axis. Before you solder or connect them, slide a braided sleeve over them, through the whole shaft. Look at them regularly.
6. Connect its 12 V wires:
   - **you have no Power kit, or you remove it too:** 2-pin plug, with an in-line fuse of **3 A** on the +, then IN1. F0 is **5 A**;
   - **you keep the Power kit:** male XT30, as in [Build the Power kit](../power/build.md#prepare-the-wires-inside-the-mount). **Put F1 back to 3 A:** the thin tracks of the old saddle would overheat before a 10 A fuse blows. F0, F2 and F3 do not change.

   Before you plug anything into IN1, `SADDLE` or U13, do the multimeter checks of this harness: with the 2-pin plug, those of the [v2.0 wiring guide](../../hemy-v2.0/wiring.md#saddle-harness); with the XT30, those of the [wiring diagram](../wiring/README.md#multimeter-check). Also check that the + and the − of the saddle jack do not beep.
7. Close the mount, supply unplugged:
   - **you keep the Power kit:** thread two new ties B and C, as in bench step 41 of Build the Power kit, then do steps 17 to 46 of its part on the mount, from [Tie the wires and push the cradle in](../power/build.md#tie-the-wires-and-push-the-cradle-in). Before you close the bottom plate, do its steps 52 and 53, then its [checks](../power/build.md#check-before-you-put-a-telescope-on-it) "Before any power";
   - **without this kit:** tie the motor cables and connect the brake wires as in mount step 29, then close as in [step 16 of the v2.0 guide](../../hemy-v2.0/assembly.md#step-16-close-the-housing);
   - put the clamps, the springs, the washers and the knobs back.
8. Compare all your fuses with the [table of the kits](../rules.md#which-fuses-which-current). For the first power-up, limit the supply to 1 A. Before you move RA, you must hear its brake release.
9. Balance DEC again: the seat is 2 mm lower. Then do the [final checklist](../../hemy-v2.0/assembly.md#final-checklist) of the v2.0 guide.

This kit has no firmware setting of its own. To remove the Power kit as well, also follow its own page, [Go back to v2.0](../power/use.md#go-back-to-v20).
