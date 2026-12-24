#!/bin/sh
# build the given parts in parallel (at most 4 at a time): OUTDIR=... ./run.sh bottom brake ...
export PYTHONUTF8=1 LC_ALL=en_US.UTF-8; cd "$(dirname "$0")"; L=${LOGS:-/private/tmp/claude-501/s/176021941330/scratchpad/logs}; mkdir -p "$L"; export L
printf '%s\n' "$@" | xargs -P 4 -I{} sh -c 'PIECE={} /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd parts.py > "$L/{}.log" 2>&1'
for k in "$@"; do grep -hE '^(BILAN|ARRET)|Exception' "$L/$k.log" | cut -c1-420; done
