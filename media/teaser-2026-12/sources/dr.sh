#!/bin/zsh
# dr.sh mode shots... : several shots in one background lane
cd ${0:A:h}; M=$1; for x in ${@:2}; do rm -rf out/$M/$x; bl/run.sh bl/film.py $x $M; done
