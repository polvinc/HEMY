"""movement of the Polar Base, from params.py: place of every rigid group, and turn of every wheel, for a latitude and an azimuth. World axes, mm, degrees"""
import math, sys
import numpy as np
sys.path.insert(0, 'HEMY_REPO/polar-base/cad')
import params as p
L0 = 48.
def T(x, y, z): m = np.eye(4); m[:3, 3] = (x, y, z); return m
def R(ax, a, o=(0, 0, 0)):
    """turn by a round the line through o along x, y or z"""
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); i, j = {'x': (1, 2), 'y': (2, 0), 'z': (0, 1)}[ax]; m = np.eye(4); m[i, i] = m[j, j] = c; m[i, j] = -s; m[j, i] = s
    return T(*o) @ m @ T(*(-q for q in o))
def groups(lat, az=0.):
    A = R('z', -az); L, _, a, _ = p.strut(lat); L48, _, a48, _ = p.strut(L0); st = R('x', -(a - a48), (0, p.Y_B, p.Z_B)); w = (0, math.sin(math.radians(a48)), math.cos(math.radians(a48)))
    s, s0 = p.az_screw(az), p.az_screw(0.); hx = -(p.X_OUT + p.X_CHEEK) / 2
    return dict(fixed=np.eye(4), az=A, tilt=A @ R('x', lat - L0, (0, p.Y_P, p.Z_P)), yoke=A @ st, rod=A @ st @ T(*(q * (L - L48) for q in w)), nut=R('z', s[3] - s0[3], (p.X_PIN, p.Y_NUT, 0)), screw=A @ R('z', s[4] - s0[4], (hx, p.Y_AZ, 0)))
def turns(lat, az=0.):
    """turns of the altitude wheel (+ = counter-clockwise seen from the top of the rod) and of the azimuth screw (round +X), from 48 degrees and azimuth 0. Right-hand threads.
    The motors turn 60/16 times more, both axes, the same way"""
    return -(p.strut(lat)[0] - p.strut(L0)[0]) / p.PITCH, (p.az_screw(0.)[2] - p.az_screw(az)[2]) / p.PITCH_AZ
