#!/usr/bin/env python3
"""Motor kit: torque in hand, speed, and what happens when a motor runs into a stop. python calc_motors.py
Calculated, never measured. Assumed: friction in the thread and on the PTFE cloth of the altitude 0.12 and 0.08, or 0.15 and 0.12 with ordinary
grease and a dirty cloth; 70 % of the holding torque usable; gear 0.90 and belt 0.95. Gust: 7 N.m, see calc.py."""
import math

import calc as c
import motors as k
import params as p

# holding torque, its current, the settings of motors/build.md for the altitude and for the azimuth
MOTORS = {"0.42 N.m at 1.5 A": (0.42, 1.5, 1.2, 0.7), "0.45 N.m at 1.5 A": (0.45, 1.5, 1.2, 0.7), "0.41 N.m at 1.7 A": (0.41, 1.7, 1.35, 0.8)}
USABLE, ETA_GEAR, ETA_BELT = 0.70, 0.90, 0.95
I_MAX_ALT, I_MAX_AZ = 1.35, 0.8                # A: the most that the firmware takes
FRICTION = ((c.MU_THREAD, c.MU_PTFE), c.MU_HIGH)
R_ALT, R_AZ = p.GEAR["zw"] / p.GEAR["zp"], p.Z_KNOB / k.Z_PUL
RAW = 3200                                     # steps of 1/16 per motor turn


def flats(lat):
    return 3 if lat >= 43 else 4


def screw_force(torque, mu, pre, two=True):
    """N on the rod for a torque N.m at the wheel, thread friction mu. pre: the springs press on the second nut"""
    rho = math.atan(mu / math.cos(math.radians(30)))
    t = 1000 * torque - (pre * c.R2 * math.tan(rho - c.LEAD) if two else 0) - pre * 0.026
    return t / (c.R2 * math.tan(rho + c.LEAD) + 0.026)


if __name__ == "__main__":
    print("ALTITUDE, gear", f"{R_ALT:.1f}")
    for name, (T, I, i_alt, i_az) in MOTORS.items():
        for mu in FRICTION:
            row = [T * i_alt / I * USABLE * R_ALT * ETA_GEAR / c.wheel_torque(c.strut_forces(lat)[3], c.preload(flats(lat)), *mu) for lat in (20, 30, 35, 43, 48)]
            print(f"  {name}: margin at {i_alt} A with the largest load and a gust, friction {mu[0]} and {mu[1]}: " + ", ".join(f"{lat}: {q:.2f}" for lat, q in zip((20, 30, 35, 43, 48), row)))
        for i in sorted({i_alt, I_MAX_ALT}):
            t = T * i / I * R_ALT
            f = [screw_force(t, mu, c.preload(3)) for mu in (0.12, 0.08)]
            print(f"      stall at {i} A: {t:.2f} N.m at the wheel, {f[0]:.0f} to {f[1]:.0f} N in the rod, {f[1] / 20.1:.0f} MPa at most (class 8.8: 640)")
    r = p.R_WHEEL + 0.5                            # mm, a cord of 1 mm round the wheel
    for n in (3, 4):
        q = [c.wheel_torque(0, c.preload(n), *mu) for mu in FRICTION]
        print(f"  measured by hand, nothing on the base, springs at {n} flats: {q[0]:.2f} to {q[1]:.2f} N.m at the wheel, {1000 * q[0] / r:.0f} to {1000 * q[1] / r:.0f} N on a cord round it")
    print("AZIMUTH, belt", f"{R_AZ:.1f}")
    low, up = c.ring_table(c.hold_force(p.S_SPR_HOLD))[0][0][2], c.washer_face(c.hold_force(p.S_SPR_HOLD))
    FR = 0.06 * (low + up), 0.12 * (low + up), 0.12 * (1.5 * low + up)        # least, most, most with the plate bent by the cones
    for name, (T, I, i_alt, i_az) in MOTORS.items():
        need, give = [c.knob_torque(q) for q in FR], T * i_az / I * USABLE * R_AZ * ETA_BELT
        print(f"  {name}: knob {need[0]:.2f} / {need[1]:.2f} / {need[2]:.2f} N.m for a plate friction of {FR[0]:.0f} / {FR[1]:.0f} / {FR[2]:.0f} N.m; margin at {i_az} A " + " / ".join(f"{give / n:.1f}" for n in need))
        print("      margin after a reading on the scale at 0.5 m, before the cones bend the plate: " + ", ".join(f"{q} N: {give / c.knob_torque(0.5 * q * FR[2] / FR[1]):.2f}" for q in (20, 30, 35, 40)))
        for i in sorted({i_az, I_MAX_AZ}):
            t = T * i / I * R_AZ
            f = [screw_force(t, mu, p.spring_force('12.5x6.2x0.7', p.S_SPR_AZ), two=False) for mu in (0.12, 0.08)]
            grip = [mu * 8000 / (0.2 * 6) for mu in (0.12, 0.15)]           # screw PL-H02 of the rod end, 8 N.m, friction under the ball assumed
            print(f"      grip of the rod end screw PL-H02: {grip[0]:.0f} to {grip[1]:.0f} N, so it can slip a few hundredths of a mm in a stall")
            h = [q * abs(p.Y_AZ) / 31.0 for q in f]                        # the north hold-down screw stops the plate, plate friction left out
            print(f"      stall at {i} A: {f[0]:.0f} to {f[1]:.0f} N in the azimuth screw, {h[0]:.0f} to {h[1]:.0f} N on one hold-down screw: bending {h[1] * 2.0 / (math.pi * 4.77**3 / 32):.0f} MPa with a lever of 2 mm (class 8.8: 640)")
    top = 3000
    print(f"SPEED at {top} steps/s: altitude {top / RAW / R_ALT:.2f} turn/s of the wheel = {top / RAW / R_ALT * 46.5:.0f} arcmin/s at 48 deg; azimuth {top / RAW / R_AZ:.2f} turn/s = {top / RAW / R_AZ * 85.9:.0f} arcmin/s")
    print(f"One full step: altitude {46.5 * 60 / (200 * R_ALT):.1f} arcsec, azimuth {85.9 * 60 / (200 * R_AZ):.1f} arcsec")
