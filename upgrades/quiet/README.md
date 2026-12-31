[Home](../../README.md) · [All upgrades](../README.md) · **Quiet kit** · *[En français](README.fr.md)*

# Quiet kit: less noise when the mount moves

> [!NOTE]
> <!-- same: state -->
> **Designed, drawn and checked in 3D. Nobody has built one yet:** please wait for the first prototype before you order parts. An idea, a remark? [Tell us](https://github.com/polvinc/HEMY/issues).

<img src="../pictures/kit-quiet.png" width="320" align="right" alt="HEMY v2.0 seen through. In green: the RA motor, and two damping sheets inside the case">

During a goto (a fast move to a target), a HEMY v2.0 whistles and hums. A free setting works on both: start there. Two ideas go further: **damp the panels**, or fit **a softer motor** on RA, the axis that follows the sky.

| | It should bring (calculated) | Price | Work |
|---|---|---|---|
| [1. Setting](#1-the-setting-free) | No more whistle, a lower and weaker hum | free | Easy |
| [2. Damping](#2-damp-the-panels) | A panel that sings calms down | about 5 EUR, before shipping | Easy to medium |
| [3. Softer motor](#3-a-softer-motor) | More torque in reserve | about 10 EUR, before shipping | Medium to hard, 2 to 4 h |

**The price of silence:** 1.25°/s instead of 2.0: a goto of 90° takes 76 s, not 48. Tracking and [payload](../README.md) do not change.

<br clear="right">

## 1. The setting, free

> [!CAUTION]
> **Never `2` with the v2.0 motor on RA, never `3`:** 1.68 A would overheat a v2.0 motor, made for 0.9 A.

1. In [`Config.h`](../../firmware/OnStepX/Config.h), set `HEMY_KIT_QUIET` to `1` (`2` with the softer motor on RA).
2. Take the telescope off and [flash](../../firmware/README.md).
3. In the Serial Monitor, `:GX92#` must answer about `32.143` (1.25°/s), or `31.825` with reducers of 101:1, and `:GXA0#` must answer `0`. If `1`, send `:SXAC,1#`, then `:ERESET#`.
4. Do the [stall test](#stall-test).

*Why: the motor drivers stay in their silent mode (StealthChop), with finer steps. Torque: 44 N·m, for 20 N·m at the payload limit (calculated).*

### Stall test

A motor that stalls loses its position without a warning, **and the RA brake stays open**.

1. On the saddle, fix 1.3 times the mass of your telescope, at the same distance from RA. Clear its path, with a solid prop below: the brake may slip.
2. Tape a laser pointer to the saddle, below eye level. Mark its spot on a wall 10 m away.
3. Motors cold, do 10 gotos of 60° each way, through the horizontal position. The spot must come back exactly: a lost motor cycle moves it 1.8 mm. Then the same on DEC.

If an axis stalls, hold the load, send `:Q#`, then **switch off** to lock the brake. Go back to `0`.

## 2. Damp the panels

During a goto, press some putty on one panel at a time. If one clearly sings, stick foil-backed butyl sheet inside it, 2 mm thick at most. **Buy:** 20 × 20 cm of self-adhesive butyl sheet with aluminium foil, 2 mm thick in all, and polyimide tape. Search for: butyl aluminium 2 mm ([British example](https://www.carinsulation.co.uk/products/sound-deadening-black-butyl-2mm-peacemat-for-car-or-camper-van-10-sheets)).

| Inside of | Patch | Above the outer face of main frame A | Side |
|---|---|---|---|
| Lateral plate B, first | 68 × 50 mm | 20 to 70 mm | 2 to 70 mm from the bottom plate |
| Bottom plate | 44 × 64 mm | 20 to 84 mm | 3 to 47 mm from lateral plate B |
| Lateral plate A | 40 × 34 mm | 20 to 54 mm | 3 to 43 mm from main frame B |

**With the Power kit or the Saddle kit:** nothing on the bottom plate. **With the Power kit:** 56 × 50 mm on lateral plate B, 14 mm from the bottom plate. **With the Homing kit too:** 56 × 20 mm, 20 to 40 mm high.

> [!CAUTION]
> **Keep 35 mm bare next to the top plate:** the boards almost touch the panels, and the foil conducts. Tape its cut edges.

Telescope off, supply unplugged, one plate at a time. No rubber under the motors: it softens the mount.

## 3. A softer motor

The [17HM15-1684S](https://www.omc-stepperonline.com/nema-17-bipolar-0-9deg-32ncm-45-32-oz-in-1-68a-42x42x39mm-4-wires-17hm15-1684s) (9.79 EUR before shipping) has the size and the 0.9° step of the v2.0 motor, but needs much less voltage. Add four ferrules and zip ties. RA only, for now.

**Fit it before the Power and Saddle kits:** later, their wires are in the way.

**Tools:** those of [every kit](../rules.md#tools-for-any-work-inside-the-mount), a fine file, a crimping tool for ferrules.

**Measure the body of the new motor:** 39 mm, and never longer than the old one by more than 0.5 mm. The main board is about 1 mm behind it (calculated).

1. Telescope off, supply unplugged, mount lying on its saddle side.
2. Take off the bottom plate and lateral plate A. Cut the tie of the motor cables. Remove the two M4x6 of the top plate, **not its two M3x5**, and the small M3 on top of lateral plate B. A second person opens the top plate like a door, hinge on the saddle side, **6 cm at most**.
3. Take photos, mark the + of `IN1`. Unplug it, the USB adapter, the brake (`P3`) and the motors. Rest the plate beside the mount.
4. Take the nut off the M3x35 of the motor support, pull this screw out by 10 mm. Remove the two M3x16. **They also close the reducer:** leave its other screws tight, refit these two the same day.
5. File the flat of the new shaft longer: up to **4.5 mm from the motor, 0.5 mm deep**. Shaft down, bearing covered.
6. Follow [step 4 of the v2.0 guide](../../hemy-v2.0/assembly.md#step-4-fit-the-ra-motor-the-brake-unit-and-the-belt), without points 9 and 10: the brake stays in place.
7. Cut the wires to the old length, fit ferrules. Two wires with 1.7 Ω between them are one coil: contacts 1 and 2 of the RA terminal. The other coil: 3 and 4.
8. Plug the rest in as on your photos. **Check the + of `IN1` first:** reversed, it can destroy the board. No cable may reach a belt. Close to the [right torques](../../hemy-v2.0/assembly.md#the-28-screws-of-the-frame).
9. Set `2` and flash. Start tracking: you must hear the brake release. If RA turns the wrong way, change `AXIS1_REVERSE`.
10. This belt also carries the brake: do the [brake test](../../hemy-v2.0/assembly.md#step-18-test-the-brake-without-a-telescope) again, then the [stall test](#stall-test).

## Go back

Set `0`, flash, send `:SX93,3#`: `:GX97#` must answer `2.0#`. With the new motor, first put the old one back. The butyl sheets can stay; to remove them, peel them off and clean the plate.
