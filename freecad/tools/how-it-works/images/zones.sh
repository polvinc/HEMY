#!/bin/zsh
# maps of the scenes: zones.sh <folder of the pictures> v2-front,v2-drive v2-blocks ...   (one FreeCAD without window per list, at most 3 lists)
H=${0:a:h}; O=${1:a}; shift; for l in "$@"; do (OUT=$O SCENES=$l T=${T:-110} $H/../../fc.sh $H/zones.py 2>&1 | grep -v UUID) & done; wait
