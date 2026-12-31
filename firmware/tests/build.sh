#!/bin/bash
# Build the HEMY OnStepX firmware as a macOS program.
#   ./build.sh [-o OUTPUT] [-s SKETCH_DIR] [NAME=VALUE ...]     e.g.  ./build.sh -o build/hemy-homing HEMY_KIT_HOMING=ON HEMY_KIT_POWER=ON
# NAME=VALUE replaces that #define in a private copy of Config.h, +NAME=VALUE adds a new one. The sketch itself is never modified.
# ERB=ON builds HEMY v2.1 for the board FYSETC ERB V2.0.
# JOBS=N in front of the command: N compilers at the same time, otherwise one for each processor.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
SKETCH="$HERE/../OnStepX"
GPSLIB="${TINYGPS:-$HOME/Documents/Arduino/libraries/TinyGPSPlus/src}"
OUT="$HERE/build/hemy-sim"
[ -f "$GPSLIB/TinyGPS++.cpp" ] || { echo "build.sh: the Arduino library TinyGPSPlus is missing, give its src folder in TINYGPS" >&2; exit 1; }
while getopts "o:s:" o; do case $o in o) OUT="$OPTARG";; s) SKETCH="$OPTARG";; *) exit 2;; esac; done; shift $((OPTIND-1))
case "$OUT" in /*) ;; *) OUT="$PWD/$OUT";; esac
SKETCH="$(cd "$SKETCH" && pwd)"
W="$OUT.work"; rm -rf "$W"; mkdir -p "$W/obj" "$W/sketch"
cp -R "$SKETCH/src" "$SKETCH"/*.h "$SKETCH"/*.ino "$W/sketch/"
# With 32-bit "long", write(long) and write(int) are the same overload: drop the duplicates (2 files of the copy)
sed -i '' -E '/inline size_t write\((unsigned )?long n\)/d' "$W/sketch/src/lib/commands/SerialWrapper.h" "$W/sketch/src/lib/serial/Serial_Local.h"
ERB=""
for kv in "$@"; do n="${kv%%=*}"; v="${kv#*=}"
  if [ "$n=$v" = ERB=ON ]; then ERB=1; echo "the board FYSETC ERB V2.0"; continue; fi                       # not a setting: Config.h sees it from the processor
  case "$n" in +*) echo "#define ${n#+} $v" >> "$W/sketch/Config.h"; echo "Config.h: added ${n#+} = $v"; continue;; esac
  if [ "$n=$v" = HEMY_V21=ON ] && ! grep -q "define HEMY_V21" "$W/sketch/Config.h"; then   # the three settings of a v2.1 until December 2026
    sed -i '' -E "s/^(#define HEMY_(KIT_POWER|KIT_HOMING|BASE_LINK) +)OFF/\1ON /" "$W/sketch/Config.h"; echo "Config.h: the settings of HEMY v2.1"; continue; fi
  if [ "$n" = HEMY_KIT_POWER ] && grep -q "define HEMY_KIT_BASE_FLANGE" "$W/sketch/Config.h"; then n=HEMY_KIT_BASE_FLANGE; fi   # its name until December 2026
  grep -qE "^ *#define +$n( |$)" "$W/sketch/Config.h" || { echo "build.sh: no #define $n in Config.h" >&2; exit 1; }
  sed -i '' -E "s|^( *#define +$n) +[^ ]+|\1 $v|" "$W/sketch/Config.h"; echo "Config.h: $n = $v"; done
CXX="${CXX:-clang++}"
BASE="-std=gnu++17 -O2 -I$HERE/shim -Wno-everything"
# like the Teensy compiler: unsigned char, small enums
FW="$BASE -funsigned-char -fshort-enums -fno-rtti -fno-strict-aliasing -include $HERE/sim_prefix.h -I$W/sketch -I$GPSLIB ${SANITIZE:-}"
if grep -qE "^#define +HEMY_(V21|BASE_LINK) +ON" "$W/sketch/Config.h"; then FW="$FW -DUSB_DUAL_SERIAL"; fi   # Tools > USB Type > Dual Serial
if [ -n "$ERB" ]; then FW="$FW -DHEMY_ERB_SIMULATED"; BASE="$BASE -DSIM_ERB"; fi
cd "$W/sketch"
find src -name '*.cpp' > "$W/files"; echo "$GPSLIB/TinyGPS++.cpp" >> "$W/files"
export CXX FW W
cat > "$W/cc1.sh" <<'EOS'
o="$W/obj/$(echo "$1" | tr "/ +" "___").o"; $CXX $FW -c "$1" -o "$o" || { echo "FAILED: $1" >&2; exit 1; }
EOS
tr '\n' '\0' < "$W/files" | xargs -0 -n1 -P "${JOBS:-$(sysctl -n hw.ncpu)}" bash "$W/cc1.sh"
$CXX $FW -x c++ -c OnStepX.ino -o "$W/obj/OnStepX.ino.o"
$CXX $BASE ${SANITIZE:-} -c "$HERE/sim_core.cpp" -o "$W/obj/sim_core.o"
$CXX ${SANITIZE:-} -Wl,-dead_strip "$W"/obj/*.o -o "$OUT"
echo "built $OUT"
