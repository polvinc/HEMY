#!/usr/bin/env python3
"""Optional: compares the positions that the web page computes with those of astropy.

    ./sky_check.py          needs astropy and Node.js (node), nothing is downloaded

Prints the largest differences over five dates from 2026 to 2036, in arcseconds. Exit code 0 if all are below 60."""
import json, os, subprocess, sys, warnings
import numpy as np
warnings.filterwarnings("ignore")
from astropy.utils import iers
iers.conf.auto_download, iers.conf.auto_max_age, iers.conf.iers_degraded_accuracy = False, None, "ignore"
from astropy import units as u
from astropy.coordinates import AltAz, CIRS, EarthLocation, SkyCoord, get_body
from astropy.time import Time
from erfa import eo06a

WEB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../SmartWebServer/web")
LAT, LON = 48.5, -70.0
TIMES = ["2026-12-28T20:00", "2027-06-15T02:30", "2028-03-20T11:00", "2031-09-09T23:00", "2036-01-02T05:00"]
PLANETS = ["sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune"]
read = lambda name: open(os.path.join(WEB, "js", name + ".js"), encoding="utf-8").read()
script = ("globalThis.document={documentElement:{}};globalThis.localStorage={getItem(){return null},setItem(){}};"
    + read("util") + read("words") + "const M={};const now=()=>0;const place=()=>[%r*DEG,%r*DEG];" % (LAT, LON) + read("astro") + read("catalog")
    + "const b=require('fs').readFileSync(process.argv[1]);readSky(b.buffer.slice(b.byteOffset,b.byteOffset+b.length));const out=[];"
    + "for(const ms of %s){const r={ms};for(const o of [...sky.planets,search('vega')[0],search('polaris')[0],search('m31')[0]]){const q=heightOf(o,ms);r[o.id||o.name]=[q.ra,q.dec,q.az,q.alt]}out.push(r)}console.log(JSON.stringify(out))"
    % json.dumps([int(Time(t).unix*1000) for t in TIMES]))
r = subprocess.run(["node", "-e", script, os.path.join(WEB, "sky.bin")], capture_output=True, text=True)
if r.returncode: sys.exit(r.stderr)
place = EarthLocation(lat=LAT*u.deg, lon=LON*u.deg)
fixed = {"Vega": SkyCoord(ra="18h36m56.336s", dec="+38d47m01.28s", pm_ra_cosdec=200.94*u.mas/u.yr, pm_dec=286.23*u.mas/u.yr, obstime=Time("J2000"), distance=7.68*u.pc),
         "Polaris": SkyCoord(ra="02h31m49.095s", dec="+89d15m50.79s"), "M 31": SkyCoord(ra="00h42m44.33s", dec="+41d16m07.5s")}
angle = lambda a, b: (a - b + np.pi) % (2*np.pi) - np.pi
worst = {}
for row in json.loads(r.stdout):
    t = Time(row["ms"]/1000, format="unix")
    t.delta_ut1_utc = 0
    for name, (ra, dec, az, alt) in ((k, v) for k, v in row.items() if k != "ms"):
        c = get_body(name, t, place, ephemeris="builtin") if name in PLANETS else fixed[name].apply_space_motion(t) if name == "Vega" else fixed[name]
        e, h = c.transform_to(CIRS(obstime=t, location=place)), c.transform_to(AltAz(obstime=t, location=place))
        d1 = np.hypot(angle(ra, e.ra.rad - eo06a(t.tt.jd1, t.tt.jd2))*np.cos(dec), dec - e.dec.rad)
        d2 = np.hypot(angle(az, h.az.rad)*np.cos(alt), alt - h.alt.rad)
        worst[name] = max(worst.get(name, 0), float(max(d1, d2))*206265)
for name, d in worst.items(): print("%-8s %5.1f arcsec" % (name, d))
sys.exit(max(worst.values()) > 60)
