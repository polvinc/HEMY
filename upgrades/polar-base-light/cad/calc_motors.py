#!/usr/bin/env python3
"""Motor kit: torque in hand, speed, and what happens when a motor runs into a stop. python calc_motors.py
Calculated, never measured. Friction 0.12 and 0.08, 70 % of the holding torque usable, gear 0.90 and belt 0.95: assumed."""
import math

import calc as c
import motors as k
import params as p

MOTORS = {"0.42 N.m at 1.5 A": (0.42, 1.5), "0.45 N.m at 1.5 A": (0.45, 1.5), "0.41 N.m at 1.7 A": (0.41, 1.7)}
USABLE, ETA_GEAR, ETA_BELT = 0.70, 0.90, 0.95
I_ALT, I_AZ = (1.2, 1.35), (0.7, 0.8)          # A: setting, most
R_ALT, R_AZ = p.GEAR["zw"] / p.GEAR["zp"], p.Z_KNOB / k.Z_PUL
RAW = 3200                                     # steps of 1/16 per motor turn


def screw_force(torque, mu, pre, two=True):
    """N on the rod for a torque N.m at the wheel, thread friction mu. pre: the springs press on the second nut"""
    rho = math.atan(mu / math.cos(math.radians(30)))
    t = 1000 * torque - (pre * c.R2 * math.tan(rho - c.LEAD) if two else 0) - pre * 0.026
    return t / (c.R2 * math.tan(rho + c.LEAD) + 0.026)


if __name__ == "__main__":
    print("ALTITUDE, gear", f"{R_ALT:.1f}")
    for name, (T, I) in MOTORS.items():
        row = []
        for lat in (20, 30, 35, 43, 48):
            need = c.wheel_torque(c.strut_forces(lat)[3], c.preload(3 if lat >= 43 else 4))
            row.append(f"{lat}: {T * I_ALT[0] / I * USABLE * R_ALT * ETA_GEAR / need:.2f}")
        s = [T * i / I * R_ALT for i in I_ALT]
        print(f"  {name}: margin at {I_ALT[0]} A with the largest load and a gust: ", ", ".join(row), f"; stall at the wheel {s[0]:.2f} / {s[1]:.2f} N.m at {I_ALT[0]} / {I_ALT[1]} A")
        for i, t in zip(I_ALT, s):
            f = [screw_force(t, mu, c.preload(3)) for mu in (0.12, 0.08)]
            print(f"      stall at {i} A: {f[0]:.0f} to {f[1]:.0f} N in the rod, {f[1] / 20.1:.0f} MPa at most (class 8.8: 640)")
    print("AZIMUTH, belt", f"{R_AZ:.1f}")
    low, up = c.ring_table(c.hold_force(p.S_SPR_HOLD))[0][0][2], c.washer_face(c.hold_force(p.S_SPR_HOLD))
    FR = 0.06 * (low + up), 0.12 * (low + up), 0.12 * (1.5 * low + up)        # least, most, most with the plate bent by the cones
    for name, (T, I) in MOTORS.items():
        need = [c.knob_torque(q) for q in FR]
        s = [T * i / I * R_AZ for i in I_AZ]
        print(f"  {name}: knob {need[0]:.2f} / {need[1]:.2f} / {need[2]:.2f} N.m for a plate friction of {FR[0]:.0f} / {FR[1]:.0f} / {FR[2]:.0f} N.m; margin at {I_AZ[0]} A " + " / ".join(f"{T * I_AZ[0] / I * USABLE * R_AZ * ETA_BELT / n:.1f}" for n in need))
        for i, t in zip(I_AZ, s):
            f = [screw_force(t, mu, p.spring_force('12.5x6.2x0.7', p.S_SPR_AZ), two=False) for mu in (0.12, 0.08)]
            grip = [mu * 8000 / (0.2 * 6) for mu in (0.12, 0.15)]           # screw PL-H02 of the rod end, 8 N.m, friction under the ball assumed
            print(f"      grip of the rod end screw PL-H02: {grip[0]:.0f} to {grip[1]:.0f} N, so it can slip a few hundredths of a mm in a stall")
            h = [q * abs(p.Y_AZ) / 31.0 for q in f]                        # the north hold-down screw stops the plate, plate friction left out
            print(f"      stall at {i} A: {f[0]:.0f} to {f[1]:.0f} N in the azimuth screw, {h[0]:.0f} to {h[1]:.0f} N on one hold-down screw: bending {h[1] * 2.0 / (math.pi * 4.77**3 / 32):.0f} MPa with a lever of 2 mm (class 8.8: 640)")
    top = 3000
    print(f"SPEED at {top} steps/s: altitude {top / RAW / R_ALT:.2f} turn/s of the wheel = {top / RAW / R_ALT * 46.5:.0f} arcmin/s at 48 deg; azimuth {top / RAW / R_AZ:.2f} turn/s = {top / RAW / R_AZ * 85.9:.0f} arcmin/s")
    print(f"One full step: altitude {46.5 * 60 / (200 * R_ALT):.1f} arcsec, azimuth {85.9 * 60 / (200 * R_AZ):.1f} arcsec")
