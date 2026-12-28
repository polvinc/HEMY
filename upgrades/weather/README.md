# Weather kit – outside in the rain, and satellites

[All upgrades](../README.md) · **Weather kit**

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.
>
> This page is a study: **do not order yet.** There is no build guide. The first parts must be tried on a real mount.

A white hood, one seal and a few printed parts let the mount v2.0 stay outside all year, on a low mast in a garden. With two light Yagi antennas, it could then follow satellites, once the software is written. The same mount goes back to the telescope without any change to the sealing.

<img src="pictures/satellites.png" width="760" alt="3D view of the mount under its white hood, on a mast, with two Yagi antennas pointed at a satellite">

| | |
|---|---|
| **Designed for** | rain, frost and sun. Not for water jets, salt air or powder snow. No IP figure |
| **The mount** | is not drilled and not machined |
| **Price of the kit** | about 155 EUR of parts, 190 with shipping (estimate), if you print the parts yourself. The antennas, their carrier and the mast are not included |
| **Fits** | the mount v2.0 with its foot A11. Polar Base Light: free in 3D. Quiet kit: its settings are too slow for satellites. Not with the Power, Saddle, Homing and Counterweight kits |
| **Still missing** | firmware for ±270° of azimuth, a Wi-Fi that comes back after a power cut, other passwords than the default ones, a program between the tracking software and the mount, the build guide |

| Two uses | Hood off |
|:---:|:---:|
| <img src="pictures/two-uses.png" width="420" alt="Left: upright with antennas. Right: tilted with a telescope"> | <img src="pictures/hood-off.png" width="420" alt="Two screws, one rod, and the hood lifts off"> |

## How it keeps the water out

The foot is the only side of the mount that never looks at the sky. The hood is open only there.

| DEC: one rubber seal | RA: covered, nothing rubs |
|:---:|:---:|
| <img src="pictures/dec-joint.png" width="420" alt="Section of the DEC joint"> | <img src="pictures/ra-joint.png" width="420" alt="Section of the RA joint"> |

The rest is sealant and grease, by hand, in [15 places](pictures/sealing-places.png).

## Printed parts

<img src="pictures/exploded.png" width="900" alt="Exploded view of the kit, with the number of each part">

White ASA only: in the sun, a black hood would pass 80 °C (calculated).

<!-- links: 2-printing -->
| Ref | Qty | Part | Material | Size, mm | Note | Files |
|---|---|---|---|---|---|---|
| WX-01 | 1 | Hood | ASA, white | 142.4 × 116.2 × 168.4 | Roof on the bed, 4 walls, brim | [STEP](step/WX-01%20Hood.step?raw=true), [STL](stl/WX-01%20Hood.stl?raw=true) |
| WX-02 | 1 | V-ring carrier | ASA, white | 83.6 × 81.3 × 8.3 | The STL has a thin wall under the ledge: break it off. With the STEP: supports on | [STEP](step/WX-02%20V-ring%20carrier.step?raw=true), [STL](stl/WX-02%20V-ring%20carrier.stl?raw=true) |
| WX-03 | 2 | RA collar half | ASA, white | 88.5 × 55.1 × 5.8 | Two times the same part | [STEP](step/WX-03%20RA%20collar%20half.step?raw=true), [STL](stl/WX-03%20RA%20collar%20half.stl?raw=true) |
| WX-04a | 1 | RA umbrella jack half | ASA, white | 100 × 51.2 × 14 | Disc on the bed | [STEP](step/WX-04a%20RA%20umbrella%20jack%20half.step?raw=true), [STL](stl/WX-04a%20RA%20umbrella%20jack%20half.stl?raw=true) |
| WX-04b | 1 | RA umbrella plain half | ASA, white | 100 × 49.2 × 14 | Disc on the bed | [STEP](step/WX-04b%20RA%20umbrella%20plain%20half.step?raw=true), [STL](stl/WX-04b%20RA%20umbrella%20plain%20half.stl?raw=true) |
| WX-05 | 1 | Saddle plug | ASA, white | 24.4 × 30.6 × 15.7 | A closed layer in each counterbore: the screw goes through it | [STEP](step/WX-05%20Saddle%20plug.step?raw=true), [STL](stl/WX-05%20Saddle%20plug.stl?raw=true) |
| WX-06 | 1 | Shaft plug | ASA, white | 18.6 × 18.6 × 10 | With an O-ring 15 × 2 | [STEP](step/WX-06%20Shaft%20plug.step?raw=true), [STL](stl/WX-06%20Shaft%20plug.stl?raw=true) |
| WX-07 | 1 | Drip strip | ASA, white | 10.5 × 105.2 × 12.3 | On its bonded face | [STEP](step/WX-07%20Drip%20strip.step?raw=true), [STL](stl/WX-07%20Drip%20strip.stl?raw=true) |
| WX-08 | 1 | Tail grid | ASA, white | 24.5 × 110 × 17 | Flat side on the bed | [STEP](step/WX-08%20Tail%20grid.step?raw=true), [STL](stl/WX-08%20Tail%20grid.stl?raw=true) |
| WX-09 | 3 | Gauge | ASA, white | 22.8 × 14 × 2.2 | A tool. Any plastic | [STEP](step/WX-09%20Gauge.step?raw=true), [STL](stl/WX-09%20Gauge.stl?raw=true) |
| WX-10 | 1 | Foot plug | ASA, white | 16.9 × 9.2 × 12.2 |  | [STEP](step/WX-10%20Foot%20plug.step?raw=true), [STL](stl/WX-10%20Foot%20plug.stl?raw=true) |

**For a mount that you have not made yet,** there is another study: the [sealed body](../sealed-body/README.md), an all-metal case with the saddle and the inlet of the Saddle and Power kits. It costs more, and it needs no hood.

## More

- The study, in French: [`engineering/weather-kit.fr.md`](../../engineering/weather-kit.fr.md). The detailed reports, in English: [`engineering/weather-kit`](../../engineering/weather-kit/README.md).
- The 3D model: `freecad/HEMY v2.0 mount with the Weather kit - NOT BUILT.FCStd`. The parts, the order of assembly and the rules are in [`kit_weather.py`](../../freecad/tools/kit_weather.py).
