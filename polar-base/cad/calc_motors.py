#!/usr/bin/env python3
"""Motor kit: torque in hand, speed, steps, and what happens when a motor runs into a stop. python calc_motors.py
Calculated, never measured. Assumed: friction 0.12 in the threads and in the bushes of the pivot, or 0.15 in the thread of the altitude with
ordinary grease; friction of the azimuth plate on its PTFE sheet 0.06 to 0.12; 70 % of the holding torque usable; belts 0.95. Gust: 7 N.m, see calc.py."""
import math

import calc as c
import motors as k
import params as p

# holding torque, its current, the settings of the firmware for the altitude and for the azimuth
MOTORS = {"17HS15-1504S-X1, 0.45 N.m at 1.5 A": (0.45, 1.5, 1.2, 1.0)}
USABLE, ETA = 0.70, 0.95
I_MAX_ALT, I_MAX_AZ = 1.35, 1.1                # A: the most that the firmware takes
FRICTION = c.MU_THREAD, c.MU_HIGH
R_ALT, R_AZ = p.WHEEL_ALT["z"] / k.Z_PUL, p.WHEEL_AZ["z"] / k.Z_PUL
RAW = 3200                                     # steps of 1/16 per motor turn
LATS_ALT = 30, 43, 48, 55, 60


def screw_force(torque, mu, r, lead, pre=0.0, second=0.0):
    """N in the screw for a torque N.m at the wheel, thread friction mu. pre: N on the bearings, second: N on a second nut that turns along"""
    rho = c.angle(mu)
    t = 1000 * torque - second * r * math.tan(rho - lead) - pre * c.K_ROLL * 6.5
    return t / (r * math.tan(rho + lead) + c.K_ROLL * 6.5)


def need_alt(lat, mu):
    """N.m at the altitude wheel: largest load, a gust, and the friction of the pivot"""
    return c.wheel_torque(c.strut_forces(lat)[3] + 1000 * c.pivot_friction() / p.strut(lat)[1], c.preload(), mu)


def arcmin_per_turn(axis, x):
    """altitude at the latitude x, or azimuth at the angle x"""
    if axis == "alt":
        return 60 * math.degrees(p.PITCH / p.strut(x)[1])
    return 60 * p.PITCH_AZ / abs(p.az_screw(x + 0.5)[2] - p.az_screw(x - 0.5)[2])


if __name__ == "__main__":
    print(f"ALTITUDE, belt {k.Z_PUL} on {p.WHEEL_ALT['z']} teeth = {R_ALT:.2f}, thread M6 x 1. Torque needed at the wheel, N.m, friction 0.12 / 0.15: "
          + ", ".join(f"{lat} deg {need_alt(lat, FRICTION[0]):.2f} / {need_alt(lat, FRICTION[1]):.2f}" for lat in LATS_ALT))
    for name, (T, I, i_alt, i_az) in MOTORS.items():
        for mu in FRICTION:
            print(f"  {name}: margin at {i_alt} A with the largest load, a gust and the pivot, thread {mu}: " + ", ".join(f"{lat}: {T * i_alt / I * USABLE * R_ALT * ETA / need_alt(lat, mu):.2f}" for lat in LATS_ALT))
        for i in sorted({i_alt, I_MAX_ALT}):
            t = T * i / I * R_ALT
            f = [screw_force(t, mu, c.R2, c.LEAD, c.preload(), c.preload()) for mu in (0.12, 0.08)]
            print(f"      stall at {i} A: {t:.2f} N.m at the wheel, {f[0]:.0f} to {f[1]:.0f} N in the rod, {f[1] / c.A6:.0f} MPa at most (class 4.8: 340); belt {1000 * t / (p.WHEEL_ALT['z'] / math.pi):.0f} N")
    r = p.WHEEL_ALT["od"] / 2 + 0.5              # mm, a cord of 1 mm round the teeth
    q = [c.wheel_torque(0, c.preload(), mu) for mu in FRICTION]
    print(f"  measured by hand, nothing on the base, springs at {p.FLATS_ALT} flats: {q[0]:.2f} to {q[1]:.2f} N.m at the wheel, {1000 * q[0] / r:.0f} to {1000 * q[1] / r:.0f} N on a cord round its teeth")
    print(f"AZIMUTH, belt {k.Z_PUL} on {p.WHEEL_AZ['z']} teeth = {R_AZ:.2f}, thread M8 x 1.25, arm {abs(p.Y_AZ):g} mm")
    low, up = c.ring_table(c.hold_force(p.S_SPR_HOLD))[0][0][2], c.washer_face(c.hold_force(p.S_SPR_HOLD))
    FR = 0.06 * (low + up), 0.08 * (low + up), 0.12 * (low + up), 0.12 * (1.5 * low + up)        # least, middle, most, most with the plate bent
    need = [c.knob_torque(q) for q in FR]
    print("  plate friction " + " / ".join(f"{q:.0f}" for q in FR) + f" N.m, and {c.swivel():.1f} N.m for the nut in its bush: " + " / ".join(f"{q:.2f}" for q in need) + " N.m at the wheel")
    r = p.WHEEL_AZ["od"] / 2 + 0.5
    print(f"  measured by hand, belt off: {1000 * need[0] / r:.0f} to {1000 * need[-1] / r:.0f} N on a cord round its teeth. The motor at 1.0 A keeps a margin of 1.3 up to {1000 * 0.45 / 1.5 * USABLE * R_AZ * ETA / 1.3 / r:.0f} N")
    for name, (T, I, i_alt, i_az) in MOTORS.items():
        for i in sorted({i_az, I_MAX_AZ}):
            give = T * i / I * USABLE * R_AZ * ETA
            print(f"  {name}: margin at {i} A " + " / ".join(f"{give / n:.2f}" for n in need) + "; after a reading on the scale at 0.5 m: " + ", ".join(f"{q} N: {give / c.knob_torque(0.5 * q * FR[3] / FR[2]):.2f}" for q in (20, 30, 40, 45)))
            t = T * i / I * R_AZ
            f = [screw_force(t, mu, c.R8, c.LEAD8, 2 * p.spring_force("16x8.2x0.9", p.S_SPR_AZ)) for mu in (0.12, 0.08)]
            h = [q * abs(p.Y_AZ) / math.dist((0, 0), p.HOLD[0]) for q in f]            # the north hold-down screw stops the plate, plate friction left out
            print(f"      stall: {f[0]:.0f} to {f[1]:.0f} N in the azimuth screw, {f[1] / c.A8:.0f} MPa; {h[0]:.0f} to {h[1]:.0f} N on one hold-down screw at the stop: bending {h[1] * 2.0 / (math.pi * 4.77**3 / 32):.0f} MPa with a lever of 2 mm (class 8.8: 640)")
    top = 3000
    a48, a0 = arcmin_per_turn("alt", 48), arcmin_per_turn("az", 0)
    print("STEPS")
    print(f"  altitude: {RAW * R_ALT / p.PITCH:.0f} steps of 1/16 per mm of rod = per turn of the wheel; one turn " + ", ".join(f"{arcmin_per_turn('alt', q):.2f} arcmin at {q} deg" for q in (20, 36, 48, 60)))
    print(f"  azimuth: {RAW * R_AZ / p.PITCH_AZ:.0f} steps of 1/16 per mm of screw, {RAW * R_AZ:.0f} per turn of the wheel; one turn " + ", ".join(f"{arcmin_per_turn('az', q):.2f} arcmin at {q} deg" for q in (-6, 0, 6)))
    for name, a, r in (("altitude at 48 deg", a48, R_ALT), ("azimuth at 0 deg", a0, R_AZ)):
        print(f"  {name}: one full step {a * 60 / (200 * r):.2f} arcsec, one step of 1/16 {a * 60 / (RAW * r):.3f} arcsec = {RAW * r / (a * 60):.3f} steps per arcsec; at {top} steps/s {top / RAW / r:.2f} turn/s of the wheel = {top / RAW / r * a:.0f} arcmin/s")
