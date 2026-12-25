#!/bin/zsh
# pictures of the scenes: render.sh <folder> v2-front,v2-drive v2-blocks ...   (one FreeCAD window per list, at most 3 lists; each stops by itself after $T seconds)
H=${0:a:h}; O=${1:a}; shift; mkdir -p $O; i=0
for l in "$@"; do i=$((i+1)); (sleep $((i*0.5)); OUT=$O SCENES=$l T=${T:-110} $H/../../gui.sh $H/render.py > $O/window$i.txt 2>&1) & done; wait
