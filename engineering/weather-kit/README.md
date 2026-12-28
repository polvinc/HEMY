# Weather kit: the studies behind it

Summary, in French: [`weather-kit.fr.md`](../weather-kit.fr.md). Parts and pictures: [`upgrades/weather`](../../upgrades/weather/README.md). The metal body that came out of this study: [`upgrades/sealed-body`](../../upgrades/sealed-body/README.md).

**Nothing here was built or tested.** Each report says how a figure is known: measured in the 3D model, calculated, simulated, read on a page, or estimated. The reports are working papers of 27 and 28 December 2026: they name scripts that are not all kept here.

| File | What it is |
|---|---|
| [`1-openings-of-v2.md`](1-openings-of-v2.md) | Every opening of the mount v2.0, and the two rotating joints |
| [`2-seals.md`](2-seals.md) | How others keep water out, seals, prices |
| [`3-electronics-heat.md`](3-electronics-heat.md) | Sockets, Ethernet, heat, dew, cold, lightning |
| [`4-satellites-wind-software.md`](4-satellites-wind-software.md) | Passes, speed, range of azimuth, wind, firmware, tracking programs, other rotators |
| [`5-choice-and-specification.md`](5-choice-and-specification.md) | Three concepts compared, faults found, specification |
| [`6-antenna-carrier.md`](6-antenna-carrier.md) | Antennas, their carrier, head of the mast, prices |
| [`7-check-of-the-fit.md`](7-check-of-the-fit.md), [`8-check-of-the-rain.md`](8-check-of-the-rain.md) | Last independent checks of the 3D model |
| [`mast_plate.step`](mast_plate.step) | The plate between the foot A11 and the mast |
| [`passes.py`](passes.py), [`wind.py`](wind.py), [`antenna_loads.py`](antenna_loads.py) with [`params.py`](params.py) | Calculations. `passes.py` needs the list of amateur satellites of CelesTrak in `web/celestrak/amateur.csv` |
| [`rotctld_onstep.py`](rotctld_onstep.py) | **Prototype.** It speaks `rotctld` with the tracking program, and the commands of OnStepX with the mount. Tried on a simulated mount only |

## Where the reports are out of date

The drawn kit differs from the reports 2 to 5. **The files of the kit are right, not the reports:**

- V-ring V-80A on a seat of 79, not V-65A or V-75A;
- one M5 rod under the handle holds the hood: no screw through the roof, no handle block. WX-09 is now a gauge;
- the light antennas sit on the elevation axis; the long profile stays for the X-Quads only;
- after reports 7 and 8, all their points were corrected in the files, except one: the notch of the umbrella keeps its width. New part WX-10 for the slot of the foot, a window under the back boss of the hood, the plug WX-05 set back by 0.3, and the order of assembly. The clearances at home were measured again. The water was not calculated again on the final files, but these parts have the sizes tried in report 8.
