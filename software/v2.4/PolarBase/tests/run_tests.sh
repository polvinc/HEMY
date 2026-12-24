#!/bin/bash
# Every test that needs no board: ./tests/run_tests.sh      (macOS or Linux, a C++17 compiler and Python 3)
# The simulated board uses the real AccelStepper library: run "pio pkg install" once, or give its
# src folder in ACCELSTEPPER.
set -euo pipefail
cd "$(dirname "$0")"; B=build; mkdir -p $B; S=../src; CXX="${CXX:-c++}"
A="${ACCELSTEPPER:-$(ls -d ../.pio/libdeps/*/AccelStepper/src 2>/dev/null | head -1 || true)}"
[ -f "$A/AccelStepper.cpp" ] || { echo "AccelStepper not found: run 'pio pkg install' in PolarBase, or set ACCELSTEPPER"; exit 2; }
OAPA="$S/web_bridge.cpp $S/status_json.cpp $S/net_rules.cpp $(ls $S/loop/*.cpp $S/asiair/*.cpp) $S/json_util.cpp $S/device_config.cpp $S/page_json.cpp $S/ota_rules.cpp $S/motion/backlash_planner.cpp $S/nina_bridge.cpp"
BOARD="hemy/fakes.cpp $A/AccelStepper.cpp $S/hemy/base_service.cpp $S/loop_service.cpp $S/web_bridge.cpp $S/status_json.cpp $(ls $S/loop/*.cpp $S/asiair/*.cpp) $S/json_util.cpp $S/device_config.cpp $S/motion/backlash_planner.cpp $S/nina_bridge.cpp"
F="-std=c++17 -g ${SANITIZE:--fsanitize=address,undefined -fno-sanitize-recover=undefined}"
STUBS="-Ihemy/stubs -Ihemy -I$S -I$A -DARDUINO=200"
$CXX $F -O1 -Wall -Wextra -o $B/rules hemy/test_rules.cpp $S/net_rules.cpp $S/ota_rules.cpp & p1=$!
$CXX $F -O1 -o $B/oapa oapa/host_tests.cpp $OAPA & p2=$!
$CXX $F -O2 $STUBS -o $B/board hemy/test_board.cpp $BOARD & p3=$!
$CXX -std=c++17 -O2 $STUBS -o $B/base-sim hemy/base_sim.cpp $BOARD & p4=$!
wait $p1; wait $p2; wait $p3; wait $p4
bad=0
run() { local name=$1; shift; if "$@" > "$B/${name// /-}.txt" 2>&1; then echo "ok    $name: $(grep -E 'tests,' $B/${name// /-}.txt || tail -1 $B/${name// /-}.txt)"; else bad=1; echo "FAIL  $name"; grep -E 'FAIL|ERROR|error' "$B/${name// /-}.txt" | head -20; fi; }
(bad=0; run tool python3 -B check_tool.py; exit $bad) & tool=$!
run rules $B/rules
run oapa $B/oapa
run protocol python3 -I ../tools/check_verbatim.py
[ -f ../../../../hardware/cad/v2.4/params.py ] && run geometry python3 -B check_geometry.py
pids=""
for i in 0 1 2 3; do ( bad=0; run "board $i" $B/board $i 4; exit $bad ) & pids="$pids $!"; done
for p in $pids $tool; do wait $p || bad=1; done
exit $bad
