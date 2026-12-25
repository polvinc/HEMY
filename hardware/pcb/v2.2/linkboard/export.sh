#!/bin/bash
# Rebuild everything: schematic, board, checks, Gerbers + drill (zip), positions, STEP, pictures, PDF of the schematic.
# The parts list (linkboard-bom.csv) is written by hand; check.py compares it with the board.
# linkboard-pos-back.csv holds the parts of the back only, without J1: assembly on one side, the cheaper way.
# PROTOTYPE: this board has never been made or tested.
set -euo pipefail
cd "$(dirname "$0")"
APP=/Applications/KiCad/KiCad.app/Contents
CLI=$APP/MacOS/kicad-cli
PY=$APP/Frameworks/Python.framework/Versions/Current/bin/python3
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
export KICAD_CONFIG_HOME=$TMP/cfg; mkdir -p "$KICAD_CONFIG_HOME"      # leaves the user's KiCad settings alone
export KICAD10_FOOTPRINT_DIR=$APP/SharedSupport/footprints KICAD10_3DMODEL_DIR=$APP/SharedSupport/3dmodels KICAD10_SYMBOL_DIR=$APP/SharedSupport/symbols PYTHONDONTWRITEBYTECODE=1
N=linkboard; B=$N.kicad_pcb
"$PY" schematic.py
"$CLI" sch export netlist -o $N.net $N.kicad_sch > /dev/null 2>&1
sed -i '' -e '/(source "\//d' -e '/^\t\t(date /d' $N.net                   # no path and no clock time of this computer
"$PY" build.py
"$PY" check.py
"$CLI" sch erc --severity-all --exit-code-violations -o erc-report.txt $N.kicad_sch 2> /dev/null
"$CLI" pcb drc --severity-all --schematic-parity --exit-code-violations -o drc-report.txt $B 2> /dev/null
G=$TMP/g; mkdir "$G"
"$CLI" pcb export gerbers --layers F.Cu,In1.Cu,In2.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.SilkS,B.SilkS,Edge.Cuts \
  --subtract-soldermask --use-drill-file-origin --no-x2 -o "$G/" $B > /dev/null 2>&1
"$CLI" pcb export drill --format excellon --drill-origin plot --excellon-separate-th --excellon-units mm -o "$G/" $B > /dev/null 2>&1
rm -f "$G"/*.gbrjob
cat > "$G/fabrication.txt" <<T
Link board, kits v2.2 and v2.5, rev A. PROTOTYPE: never made, never tested.
31.6 x 11.9 mm, L-shaped. 4 layers, 1.6 mm, FR-4, 35 um copper outside. Order of the layers: F.Cu, In1.Cu, In2.Cu, B.Cu.
Stack-up JLC04161H-7628 or the like: 0.21 mm between an outer layer and the next inner layer.
USB pair on F.Cu: 0.26 mm tracks, 0.20 mm gap, about 93 ohm differential by calculation. No impedance test needed.
Smallest track 0.20 mm, smallest gap 0.15 mm, smallest hole 0.30 mm, vias 0.50 mm, tented.
T
rm -f $N-gerbers.zip; (cd "$G" && zip -q -X "$OLDPWD/$N-gerbers.zip" *)
"$CLI" pcb export pos --format csv --units mm --side both --exclude-dnp --use-drill-file-origin -o "$TMP/pos.csv" $B > /dev/null 2>&1
"$PY" - "$TMP/pos.csv" <<'P'
import csv, sys
# Angles for JLCPCB. Back side: 180 - angle of KiCad, as in files exported by EasyEDA. OFF: parts that the library of
# JLCPCB draws turned (public table of JLCKicadTools; not known for the JST SH). The rule was changed more than once
# by JLCPCB: the preview of the order decides, see README.md.
OFF = {"Q1": 180, "U1": -90, "U2": -90, "J2": 180}
r = [x for x in csv.DictReader(open(sys.argv[1])) if x["Ref"][0] not in "HT"]
for name, keep in (("linkboard-pos.csv", lambda x: True), ("linkboard-pos-back.csv", lambda x: x["Side"] == "bottom" and x["Ref"] != "J1")):
    w = csv.writer(open(name, "w", newline="")); w.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"])
    for x in filter(keep, r):
        a = float(x["Rot"]); a = (180 - a if x["Side"] == "bottom" else a) + OFF.get(x["Ref"], 0)
        w.writerow([x["Ref"], f'{float(x["PosX"]):.3f}mm', f'{float(x["PosY"]):.3f}mm', x["Side"].capitalize(), f"{a % 360:.0f}"])
P
"$CLI" pcb export step --force --subst-models --drill-origin -o $N.step $B > /dev/null 2>&1
"$CLI" sch export pdf -o $N-schematic.pdf $N.kicad_sch > /dev/null 2>&1
"$CLI" pcb render --side top    -w 2000 --height 1000 --zoom 1.55 --background opaque --quality high -o $N-front.png $B > /dev/null 2>&1
"$CLI" pcb render --side bottom -w 2000 --height 1000 --zoom 1.55 --background opaque --quality high -o $N-back.png $B > /dev/null 2>&1
rm -f $N.kicad_prl fp-info-cache
unzip -l $N-gerbers.zip | tail -n +4
