#!/bin/sh
# The six pictures of upgrades/sealed-body/pictures, from the FreeCAD parts to the PNG files (macOS).
#   ./make.sh [names]     names: closed open exploded connections joint before-after
#   WORK=<folder>         folder of the meshes and of the renders (default: a new temporary folder)
#   RESULT=<folder>       where the pictures go (default: upgrades/sealed-body/pictures)
#   SKIP=export           keeps the meshes that are already in WORK
#   Q=.5 SPP=24           half size and few samples, for a trial
# It uses the helpers of ../weather-pictures (scenes.py and layout.py) and the places of ../sealed_body_assembly.py.
set -e
cd "$(dirname "$0")"
WORK=${WORK:-$(mktemp -d)}; BLENDER=${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}
[ $# -gt 0 ] || set -- closed open exploded connections joint before-after
if [ "$SKIP" != export ]; then      # the two halves side by side
  OUT=$WORK DO=parts T=600 ../fc.sh "$PWD/export.py" & A=$!
  OUT=$WORK DO=cuts T=600 ../fc.sh "$PWD/export.py" & wait $A; wait $!
fi
OUT=$WORK "$BLENDER" -b -P scenes.py -- "$@"
python3 layout.py "$WORK" "${RESULT:-$PWD/../../../upgrades/sealed-body/pictures}" "$@"
echo "work folder: $WORK"
