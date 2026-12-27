#!/bin/zsh
# writes the JSON of every FreeCAD part into the folder $1, five FreeCAD at a time
cd ${0:a:h}; for p in 'mount/A0*' 'mount/A1*,mount/B*,mount/C*' 'power/PW-*' 'saddle/SD-*,homing/HM-*,counterweight/CW-*' 'polar-base-light/PL-*'; do OUT=$1 PARTS="$p" T=${T:-120} ../../freecad/tools/fc.sh $PWD/fc_dump.py & done; wait
