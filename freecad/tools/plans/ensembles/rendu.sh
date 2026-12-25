#!/bin/zsh
# pictures of the scenes: rendu.sh folder pied,ad dec,elec ...   (one FreeCAD window per list)
H=${0:a:h}; O=$1; shift; mkdir -p $O; i=0
for l in "$@"; do i=$((i+1)); (sleep $((i*0.5)); ICI_ENS=$H SORTIE=$O SCENES=$l T=${T:-110} $H/../../gui.sh $H/rendu.py > $O/fenetre$i.txt 2>&1) & done; wait
