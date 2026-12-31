# The two lists that JLCPCB needs to solder the small parts itself: power-jlc-parts.csv and power-jlc-places.csv.
# Called by export.sh with the positions written by KiCad.  python3 jlc_files.py POSITIONS.csv
import csv, sys
rows = [r for r in csv.DictReader(open("power-bom.csv", encoding="utf-8")) if r["Side"] == "front"]
where = {}
for r in rows:
    for ref in r["Designator"].split(", "): where[ref] = r
places = [p for p in csv.DictReader(open(sys.argv[1], encoding="utf-8")) if p["Ref"] in where]
assert {p["Ref"] for p in places} == set(where), "a part of power-bom.csv has no place on the board"
assert all(p["Side"] == "top" for p in places)
with open("power-jlc-parts.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["Comment", "Designator", "Footprint", "LCSC Part #"])
    for r in rows: w.writerow([r["Comment"], r["Designator"].replace(", ", ","), r["Footprint"], r["LCSC Part #"]])
with open("power-jlc-places.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"])
    for p in sorted(places, key=lambda p: (p["Ref"][0], int(p["Ref"][1:]))):
        w.writerow([p["Ref"], "%.3fmm" % float(p["PosX"]), "%.3fmm" % float(p["PosY"]), "Top", "%g" % (float(p["Rot"]) % 360)])
print(len(places), "parts for JLCPCB")
