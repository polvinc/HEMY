#!/bin/sh
# The six pictures of upgrades/weather/pictures, from the FreeCAD parts to the PNG files (macOS, about 6 minutes).
#   ./make.sh [names]     names: satellites two-uses exploded dec-joint ra-joint hood-off
#   WORK=<folder>         folder of the meshes and of the renders (default: a new temporary folder)
#   ANTENNA=<folder>      antenna_el0.step and mast.step, needed for satellites and two-uses (default: antenna, next to this file)
#   SKIP=export           keeps the meshes that are already in WORK
#   Q=.5 SPP=32           half size and few samples, for a trial
set -e
cd "$(dirname "$0")"
WORK=${WORK:-$(mktemp -d)}; ANTENNA=${ANTENNA:-$PWD/antenna}; BLENDER=${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}
[ $# -gt 0 ] || set -- satellites two-uses exploded dec-joint ra-joint hood-off
[ "$SKIP" = export ] || OUT=$WORK ANTENNA=$ANTENNA T=900 ../fc.sh "$PWD/export.py"
OUT=$WORK "$BLENDER" -b -P scenes.py -- "$@"
python3 layout.py "$WORK" "$PWD/../../../upgrades/weather/pictures" "$@"
echo "work folder: $WORK"
