#!/usr/bin/env python3
"""Makes sky.bin, the stars and objects of the web page, from the data of KStars.

  python3 make_sky.py [KSTARS DATA FOLDER]

Needed only to change the choice of objects: sky.bin is in the repository.
Sources: positions of the stars from Hipparcos and Tycho-2 (ESA), as packed by KStars; objects from OpenNGC by
Mattia Verga (CC BY-SA 4.0); figures.txt, drawn for HEMY; planets from VSOP87 (Bretagnon and Francou), Moon from ELP-2000/82
(Chapront), in the form of J. Meeus, both as packed by KStars.

sky.bin: uint32 length of the JSON, the JSON, then the tables announced by the JSON, all little endian:
  stars  RA uint24 (turn/2^24), Dec uint24 (half turn/2^24 from the south pole), magnitude uint8 ((m+2)*20), colour B-V uint8 ((bv+0.5)*50)
  dso    number uint16 (NGC n, or 8000 + IC n), type uint8, RA uint24, Dec uint24, magnitude uint8 (m*10, 255 = unknown), size uint8 (see size())
  lines  pairs of uint16: two stars to join
Positions are J2000. Those of the stars include the proper motion until EPOCH.
"""
import json, math, sqlite3, struct, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EPOCH = 2028.0
STAR_LIMIT = 5.25
KSTARS = Path(sys.argv[1] if len(sys.argv) > 1 else "/Applications/kstars.app/Contents/Resources/kstars")

def read_stars(name):
    """One entry per star of a KStars file: ra (h), dec (deg), proper motions (mas/year), HD, magnitude, B-V, spectral type, flags"""
    d = (KSTARS / name).read_bytes()
    fields = struct.unpack_from("<H", d, 127)[0]; q = 129 + 16*fields
    n = struct.unpack_from("<I", d, q)[0]; q += 4
    first = min(struct.unpack_from("<III", d, q + 12*i)[1] for i in range(n))
    size = sum(struct.unpack_from("<10sBBi", d, 129 + 16*i)[1] for i in range(fields))
    assert size == 32, f"{name}: records of {size} bytes"
    out = []
    for p in range(first, len(d) - 31, 32):
        ra, dec, dra, ddec, _plx, hd, mag, bv, sp, fl, _ = struct.unpack_from("<iiiiiihh2sBB", d, p)
        out.append([ra/1e6, dec/1e5, dra/10, ddec/10, hd, mag/100, bv/100, sp.decode("latin1"), fl])
    return out

def names():
    d = (KSTARS / "starnames.dat").read_bytes()
    for p in range(177, len(d) - 39, 40):
        yield d[p:p+8].split(b"\0")[0].decode("latin1"), d[p+8:p+40].split(b"\0")[0].decode("utf8")

def u24(x): return struct.pack("<I", max(0, min(0xFFFFFF, round(x*0x1000000))))[:3]

# ---- stars
named, unnamed = read_stars("namedstars.dat"), read_stars("unnamedstars.dat")
it = iter(names()); stars = []
for s in named: stars.append((s, next(it) if s[8] & 1 else ("", "")))
for s in unnamed:
    if s[5] <= STAR_LIMIT: stars.append((s, ("", "")))
wanted, figures = set(), []
bayer = {}
for i, (s, (b, _)) in enumerate(stars):
    if b: bayer.setdefault((b[:-3].replace(" ", ""), b[-3:]), i)
def find(token, con):
    if "." in token: token, con = token.split(".")
    for t in (token, token.rstrip("0123456789") or token, *((token.rstrip("0123456789") or token) + n for n in "123")):
        if (t, con) in bayer: return bayer[(t, con)]
    raise SystemExit(f"figures.txt: no star {token} {con}")
for line in (HERE / "figures.txt").read_text().splitlines():
    if not line or line[0] == "#": continue
    con, text = line.split(":")
    for stroke in text.split("|"):
        t = [find(x, con) for x in stroke.split()]
        for a, b in zip(t, t[1:]):
            A, B = stars[a][0], stars[b][0]
            r = math.radians
            c = math.sin(r(A[1]))*math.sin(r(B[1])) + math.cos(r(A[1]))*math.cos(r(B[1]))*math.cos(r(15*(A[0] - B[0])))
            deg = math.degrees(math.acos(min(1, c)))
            if deg > 24: print(f"figures.txt: {con}, segment of {deg:.0f} deg between {stars[a][1]} and {stars[b][1]}")
            figures.append((a, b)); wanted |= {a, b}
keep = [i for i, (s, n) in enumerate(stars) if s[5] <= STAR_LIMIT or n[1] and s[5] < 6 or i in wanted]
keep.sort(key=lambda i: stars[i][0][5])
index = {i: k for k, i in enumerate(keep)}
star_table = b""; star_names = {}
for k, i in enumerate(keep):
    s, (b, long) = stars[i]; years = EPOCH - 2000
    dec = s[1] + s[3]*years/3.6e6
    ra = s[0]*15 + s[2]*years/3.6e6/math.cos(math.radians(s[1]))
    star_table += u24((ra % 360)/360) + u24((dec + 90)/180) + bytes([max(0, min(255, round((s[5] + 2)*20))), max(0, min(255, round((s[6] + .5)*50)))])
    short = f"{b[:-3].replace(' ', '')} {b[-3:]}" if b else ""
    if long or short: star_names[k] = short + ("|" + long if long else "")
lines = b"".join(struct.pack("<HH", index[a], index[b]) for a, b in figures)

# ---- objects
CALDWELL = """188 40 4236 7023 I342 6543 2403 559 - 663 7635 6946 457 869 6826 7243 147 185 I5146 7000 4449 7662 891 1275 2419 4244 6888 752 5005
7331 I405 4631 6992 6960 4889 4559 6885 4565 2392 3626 - 7006 7814 7479 5248 2261 6934 2775 2237 2244 I1613 4697 3115 2506 7009 246 6822 2360
3242 4038 4039 247 7293 2362 253 5694 1097 6729 6302 300 2477 55 1851 3132 6124 6231 5128 6541 3201 5139 6352 6193 4945 5286 I2391 6397 1261
5823 6087 2867 3532 3372 6752 4755 6025 2516 3766 4609 - I2944 6744 I2602 2070 362 4833 104 6101 4372 3195""".split()
FIX = {"M 15": 6.2, "M 10": 6.6, "M 4": 5.6}      # wrong in this release of OpenNGC
def size(arcmin):    # logarithmic: 0 = unknown, then 0.1' to 600'
    return 0 if not arcmin else max(1, min(255, round(1 + 254*math.log(max(arcmin, .1)/.1)/math.log(6000))))
db = sqlite3.connect(f"file:{KSTARS/'OpenNGC.kscat'}?mode=ro", uri=True)
objects = {}
for typ, ra, dec, mag, name, long, ident, major in db.execute("select type, ra, dec, magnitude, name, long_name, catalog_identifier, major_axis from cat"):
    if ident[:3] == "NGC" and ident[3:].isdigit(): number = int(ident[3:])
    elif ident[:2] == "IC" and ident[2:].isdigit(): number = 8000 + int(ident[2:])
    else: number = None
    messier = int(name[2:]) if name[:2] == "M " else 0
    if messier and number is None: number = 7900 + messier      # M 40, M 45: no NGC number
    if number is None: continue
    common = [x.strip() for x in (long or "").split(",")]
    common = [x for x in common if x and x.split()[0] not in ("NGC", "IC", "PGC", "UGC", "M", "ESO", "MCG", "Caldwell", "C")]
    cal = f"I{number - 8000}" if number > 8000 else str(number)
    caldwell = CALDWELL.index(cal) + 1 if cal in CALDWELL else 0
    if typ in (0, 1, 17, 255) and not messier and not caldwell: continue
    mag = FIX.get(name, mag)
    bright = mag is not None and mag <= 12.6 or major and major >= 10
    if not (bright or messier or caldwell or common): continue
    objects[number] = (number, typ, ra, dec, mag, major, messier, caldwell, common)
rows = sorted(objects.values(), key=lambda o: (o[6] == 0, o[7] == 0, o[4] if o[4] is not None else 99))
dso_table = b""; messiers = {}; caldwells = {}; common_names = {}
for k, (number, typ, ra, dec, mag, major, m, c, common) in enumerate(rows):
    dso_table += struct.pack("<HB", number, typ) + u24((ra % 360)/360) + u24((dec + 90)/180)
    dso_table += bytes([255 if mag is None else max(0, min(254, round(mag*10))), size(major)])
    if m: messiers[m] = k
    if c: caldwells[c] = k
    if common: common_names[k] = ", ".join(common[:3])
messiers.setdefault(102, next(k for k, o in enumerate(rows) if o[0] == 5866))      # M 102 is most likely NGC 5866
missing = [m for m in range(1, 111) if m not in messiers]
print(f"{len(keep)} stars, {len(figures)} segments, {len(rows)} objects, Messier missing: {missing}, Caldwell missing: {[c for c in range(1, 110) if c not in caldwells]}")
# ---- planets and Moon
# VSOP87: longitude, latitude (1e-8 rad) and distance (1e-8 au) are sums of A cos(B + C t) t^n, t in thousands of years from 2000.
# Only the terms that matter for a telescope are kept. planets[name] = [L, B, R], each a list of powers, each a flat list A, B, C
def series(planet, what, limit):
    powers = []
    for n in range(6):
        f = KSTARS / f"{planet}.{what}{n}.vsop"; t = []
        if f.exists():
            for line in f.read_text().split("\n"):
                v = [float(x) for x in line.split()]
                # over 25 years from 2000 to 2050, t^n makes the terms of the higher powers small
                if len(v) == 3 and abs(v[0])*.05**n > limit: t += [round(v[0]*1e8), round(v[1], 4), round(v[2], 4)]
        powers.append(t)
    while powers and not powers[-1]: powers.pop()
    return powers
def term(x): return int(x) if x == int(x) else x
planets = {}
for p, limit in dict(earth=1.2e-6, mercury=6e-6, venus=5e-6, mars=6e-6, jupiter=1.2e-5, saturn=1.5e-5, uranus=2e-5, neptune=2e-5).items():
    planets[p] = [[[term(x) for x in t] for t in series(p, w, limit*(20 if w == "R" and p in ("uranus", "neptune", "saturn", "jupiter") else 1))] for w in "LBR"]
def table(name, column, limit):       # Moon: D M M' F and the amplitudes
    out = []
    for line in (KSTARS / name).read_text().split("\n"):
        v = [int(x) for x in line.split()]
        if len(v) > column and any(abs(x) >= limit for x in v[4:]): out += v
    return out
moon = [table("moonLR.dat", 5, 2000), table("moonB.dat", 4, 2000)]
head = {"planets": planets, "moon": moon, "epoch": EPOCH, "stars": len(keep), "dso": len(rows), "lines": len(figures), "starNames": star_names,
        "messier": [messiers.get(m, -1) for m in range(1, 111)], "caldwell": [caldwells.get(c, -1) for c in range(1, 110)], "names": common_names}
text = json.dumps(head, separators=(",", ":"), ensure_ascii=False).encode()
text += b" "*(-len(text) % 4)
out = struct.pack("<I", len(text)) + text + star_table + dso_table + lines
(HERE / "sky.bin").write_bytes(out)
import gzip; print(f"sky.bin: {len(out)} bytes, {len(gzip.compress(out, 9))} compressed (names {len(gzip.compress(text, 9))})")
