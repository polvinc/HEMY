#!/bin/zsh
# everything, in the right order: make.sh <work folder> <folder for the results> [step]     without a step: all of them, about 7 minutes. See README.md
H=${0:a:h}; I=$H/images; W=${1:a}; O=${2:a}; S=${3:-all}; mkdir -p $W $O; step(){ [[ $S == all || $S == $1 ]] && echo "step $1: $2" }
step 1 'boxes of the parts' && T=110 $H/../fc.sh $I/boxes.py | grep -v UUID
step 2 'pictures, first part' && $I/render.sh $W v2-telescope,v2-front,v2-blocks v2-exploded,v2-drive,v2-lat20,v2-lat48,v2-lat65 v2-ra-a,v2-ra-b,v2-ra-c
step 3 'pictures, second part' && $I/render.sh $W v2-dec-a,v2-dec-b,v2-dec-c,kit-quiet kit-power,kit-saddle kit-homing,kit-counterweight,all-kits
step 4 'pictures, third part' && $I/render.sh $W polar-base,polar-base-mount polar-base-exploded,base-latitude,base-azimuth base-lat20,base-lat48,base-lat65,base-az-left,base-az-middle,base-az-right
step 5 'maps, first part' && $I/zones.sh $W v2-front,v2-telescope v2-exploded,v2-drive v2-blocks,v2-lat20
step 6 'maps, second part' && $I/zones.sh $W v2-lat48,v2-lat65,v2-ra-a v2-ra-b,v2-ra-c,v2-dec-a v2-dec-b,v2-dec-c
step 7 'maps, third part' && $I/zones.sh $W polar-base polar-base-mount polar-base-exploded,base-latitude,base-azimuth
step 8 'shadows' && python3 $H/layout.py $W
step 9 'PDF and web pictures' && python3 $H/how_it_works.py $W $O
grep -s ERROR -A3 $W/log.txt || true
