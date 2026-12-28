#!/bin/zsh
# HEMY v2.1 again, after a change in FreeCAD. It writes only the files of v2.1 (and a part of a kit when you name it), and loses what was changed in them in SolidCraft. Close them in SolidCraft first: an open file is never written, and "groups" does nothing while a complete file of v2.1 is open.
#   ./v21.sh W parts SB-10 SB-13      these made parts again (without a number: all the SB parts, PL-P17 and PL-P18). HM, PW, SD, CW and PL numbers work too, but these parts also belong to the kits of v2.0. The assemblies follow by themselves
#   ./v21.sh W bought ["SB Handle" ...]      bought parts and cables: the description is read again, then the files with these words in their name are made again (all of them without a word; the main board needs 3 minutes)
#   ./v21.sh W groups                 the groups and the two complete files: after a change of place, of the list of parts or of the tree
#   ./v21.sh W check                  places of all the parts against the two FreeCAD files, licence and warning, files of v2.1 that nothing uses any more
# W = a work folder. FREECAD=<folder> reads another copy of freecad/. JOBS=<how many files at a time> (2)
set -e; W=${1:a}; STEP=$2; shift 2; cd ${0:a:h}; FC=${${FREECAD:-../../freecad}:a}/tools/fc.sh; export JOBS=${JOBS:-2} T=${T:-600} PYTHONDONTWRITEBYTECODE=1; mkdir -p $W
describe(){ OUT=$W/bought $FC $PWD/fc_sealed.py | grep '^V21\|Error\|not valid' }
case $STEP in
 parts) typeset -A D=(SB sealed-body HM homing PW power SD saddle CW counterweight PL polar-base-light); P=(); for c in ${@:-SB- PL-P17 PL-P18}; do for x in ${=c}; do P+="$D[${x%%-*}]/$x*"; done; done; rm -rf $W/dump; OUT=$W/dump PARTS=${(j:,:)P} $FC $PWD/fc_dump.py | grep '^DUMP\|^FAIL'; for c in 'SB-13 Inlet cover' SB-12 SB-14 SB-15 SB-16; do rm -f $W/dump/$c*(N); done      # parts of the first sealed body
   TMP=$W/tmp FORCE=1 python3 convert.py $W/dump;;
 bought) rm -rf $W/bought; describe; TMP=$W/tmp FORCE=1 python3 bought.py $W/bought "$@"; [ $# = 0 ] || python3 bought.py $W/bought | grep -v 'there already\|^BAD\|of .* files made' || true;;      # the second time only for bought.json
 groups) python3 -c "import properties as p,sys; L=[f for f in ('HEMY v2.1 - NOT BUILT.scasm','HEMY v2.1 on the Polar Base Light - NOT BUILT.scasm') if p.opened('../'+f)]; print(*[f'{f}: open in SolidCraft, close it there first. Nothing was changed' for f in L],sep='\n',end='\n' if L else ''); sys.exit(bool(L))"
   describe; for t in v21 'v21base v_cab_base qerb qm1 qm2 top'; do TMP=$W/tmp FORCE=1 python3 assemble.py ${=t} | grep '^OK\|^BAD'; done;;
 check) for f in 'HEMY v2.1 - NOT BUILT' 'HEMY v2.1 on the Polar Base Light - NOT BUILT'; do ASM=$f OUT=$W/places.json $FC $PWD/fc_places.py | grep 'parts in FreeCAD'; python3 compare.py $W/places.json "../$f.scasm"; done; python3 properties.py; python3 compare.py unused;;
 *) echo "parts, bought, groups or check"; exit 1;;
esac
