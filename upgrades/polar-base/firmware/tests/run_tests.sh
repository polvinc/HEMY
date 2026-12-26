#!/bin/bash
# Every test that needs no board: ./tests/run_tests.sh      (macOS or Linux, a C++17 compiler and Python 3)
# The rules and the whole firmware are tested twice: once for the large base, once for the light one.
# The simulated board uses the real AccelStepper library: run "pio pkg install" once, or give its
# src folder in ACCELSTEPPER.
set -euo pipefail
cd "$(dirname "$0")"; B=build; mkdir -p $B/light; S=../src; CXX="${CXX:-c++}"
A="${ACCELSTEPPER:-$(ls -d ../.pio/libdeps/*/AccelStepper/src 2>/dev/null | head -1 || true)}"
[ -f "$A/AccelStepper.cpp" ] || { echo "AccelStepper not found: run 'pio pkg install' in upgrades/polar-base/firmware, or set ACCELSTEPPER"; exit 2; }
rm -f $B/*.txt $B/light/*.txt  # an old result must not pass for a new one
OAPA="$S/web_bridge.cpp $S/status_json.cpp $S/net_rules.cpp $(ls $S/loop/*.cpp $S/asiair/*.cpp) $S/json_util.cpp $S/device_config.cpp $S/page_json.cpp $S/ota_rules.cpp $S/motion/backlash_planner.cpp $S/nina_bridge.cpp"
BOARD="hemy/fakes.cpp $A/AccelStepper.cpp $S/hemy/base_service.cpp $S/loop_service.cpp $S/web_bridge.cpp $S/status_json.cpp $(ls $S/loop/*.cpp $S/asiair/*.cpp) $S/json_util.cpp $S/device_config.cpp $S/motion/backlash_planner.cpp $S/nina_bridge.cpp"
F="-std=c++17 -g ${SANITIZE:--fsanitize=address,undefined -fno-sanitize-recover=undefined}"
STUBS="-Ihemy/stubs -Ihemy -I$S -I$A -DARDUINO=200"
pids=""
$CXX $F -O1 -o $B/oapa oapa/host_tests.cpp $OAPA & pids="$pids $!"
for base in "$B 0" "$B/light 1"; do
  set -- $base
  $CXX $F -O1 -Wall -Wextra -DHEMY_BASE_LIGHT=$2 -o $1/rules hemy/test_rules.cpp $S/net_rules.cpp $S/ota_rules.cpp & pids="$pids $!"
  $CXX $F -O2 $STUBS -DHEMY_BASE_LIGHT=$2 -o $1/board hemy/test_board.cpp $BOARD & pids="$pids $!"
  $CXX -std=c++17 -O2 $STUBS -DHEMY_BASE_LIGHT=$2 -o $1/base-sim hemy/base_sim.cpp $BOARD & pids="$pids $!"
done
for p in $pids; do wait $p; done
# run <name> <command>: one line for each test, and what went wrong. Its result is 0 or 1, and it never ends this script.
run() {
  local name=$1 out="$B/${1// /-}.txt"; shift
  if "$@" > "$out" 2>&1; then echo "ok    $name: $(grep -E 'tests,' "$out" || tail -1 "$out")"; return 0; fi
  echo "FAIL  $name"; { grep -E 'FAIL|ERROR|Error:|runtime error' "$out" || tail -5 "$out"; } | head -20 || true
  return 1
}
pids=""; parts=4
run oapa $B/oapa & pids="$pids $!"
run protocol python3 -I ../tools/check_verbatim.py & pids="$pids $!"
for base in "large" "light"; do
  dir=$B; [ $base = light ] && dir=$B/light
  run "$base tool" python3 -B check_tool.py $base & pids="$pids $!"
  run "$base rules" $dir/rules & pids="$pids $!"
  run "$base geometry" python3 -B check_geometry.py ${base#large} & pids="$pids $!"
  for i in $(seq 0 $((parts - 1))); do run "$base board $i" $dir/board $i $parts & pids="$pids $!"; done
done
bad=0
for p in $pids; do wait $p || bad=1; done
# A part that never ran is a failure, too: all the tests written in the files must have been counted.
count() { cat "$@" 2>/dev/null | sed -n 's/^\([0-9][0-9]*\) tests, .*/\1/p' | awk '{n += $1} END {print n + 0}'; }
written() { cat "$@" | grep -c '^TEST('; }
for base in "large hemy/test_board.cpp" "light hemy/test_board.cpp hemy/test_light.h"; do
  set -- $base; name=$1; shift
  ran=$(count $B/$name-board-*.txt); all=$(written "$@")
  if [ "$ran" = "$all" ]; then echo "ok    $name board: all $all tests ran"; else echo "FAIL  $name board: $ran tests ran, $all are written"; bad=1; fi
done
exit $bad
