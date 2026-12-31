#!/bin/bash
# Every test that needs no board: ./tests/run_tests.sh      (macOS or Linux, a C++17 compiler and Python 3)
# KSTARS=<folder with indiserver and indi_oapa> ./tests/run_tests.sh   also runs the real driver of KStars, about two minutes
set -euo pipefail
cd "$(dirname "$0")"; B=build; mkdir -p "$B"; S=../src; E4=../../../firmware; CXX="${CXX:-c++}"
rm -f "${B:?}"/*.txt  # an old result must not pass for a new one
SRC="$S/hemy/base_service.cpp $S/loop_service.cpp $S/protocol.cpp $S/events.cpp $S/steps.cpp $S/store.cpp $S/wire.cpp $S/nina_bridge.cpp $(ls $S/loop/*.cpp) $S/motion/backlash_planner.cpp"
F="-std=c++17 -g -Wall -Wextra ${SANITIZE:--fsanitize=address,undefined -fno-sanitize-recover=undefined}"
pids=""
$CXX $F -O1 -o $B/rules test_rules.cpp & pids="$pids $!"
$CXX $F -O2 -Istubs -o $B/board test_board.cpp $SRC & pids="$pids $!"
$CXX -std=c++17 -O2 -Istubs -o $B/base-sim base_sim.cpp $SRC & pids="$pids $!"
for p in $pids; do wait $p; done
# run <name> <command>: one line for each test, and what went wrong. Its result is 0 or 1, and it never ends this script.
run() {
  local name=$1 out="$B/${1// /-}.txt"; shift
  if "$@" > "$out" 2>&1; then echo "ok    $name: $(grep -E 'tests,' "$out" || tail -1 "$out")"; return 0; fi
  echo "FAIL  $name"; { grep -E 'FAIL|ERROR|Error:|runtime error' "$out" || tail -5 "$out"; } | head -20 || true
  return 1
}
# The parts that were copied from the E4 firmware without a change: its own tests are good for them, too.
same() {
  local n=0
  for f in hemy/axis_path.h hemy/position_policy.h hemy/tmc_link.h nina_bridge.h nina_bridge.cpp move_cap.h ring_buffer.h loop/observation.h motion/backlash_planner.h motion/backlash_planner.cpp \
           $(cd $S && ls loop/{adjust_controller,alignment_loop,calibration,convergence_monitor,relative_move}.{h,cpp}); do
    cmp "$S/$f" "$E4/src/$f" || { echo "ERROR: $f is not the file of the E4 firmware any more"; return 1; }; n=$((n + 1))
  done
  echo "$n files equal to those of the E4 firmware"
}
# The answers of the E4 firmware, asked again: only where its library AccelStepper is there ("pio pkg install" in polar-base/firmware, or its src folder in ACCELSTEPPER).
answers() {
  $CXX -std=c++17 -O1 -w -I$E4/tests/hemy/stubs -I$E4/tests/hemy -I$E4/src "-I$A" -DARDUINO=200 -o $B/e4-answers e4_answers.cpp $E4/tests/hemy/fakes.cpp "$A/AccelStepper.cpp" $E4/src/hemy/base_service.cpp \
    $E4/src/{loop_service,web_bridge,status_json,json_util,device_config,nina_bridge}.cpp $E4/src/loop/*.cpp $E4/src/asiair/*.cpp $E4/src/motion/backlash_planner.cpp || { echo "ERROR: not compiled"; return 1; }
  $B/e4-answers e4_answers.txt > $B/e4_answers.new || return 1
  cmp e4_answers.txt $B/e4_answers.new && echo "$(grep -c '^>' e4_answers.txt) answers of the E4 firmware, the same as in the file"
}
A="${ACCELSTEPPER:-$(ls -d $E4/.pio/libdeps/*/AccelStepper/src 2>/dev/null | head -1 || true)}"
pids=""; parts=4
[ -f "$A/AccelStepper.cpp" ] && { run answers answers & pids="$pids $!"; }
[ -d $E4/src ] && { run copies same & pids="$pids $!"; }
run rules $B/rules & pids="$pids $!"
run geometry python3 -B check_geometry.py & pids="$pids $!"
run tool python3 -B check_tool.py & pids="$pids $!"
for i in $(seq 0 $((parts - 1))); do run "board $i" $B/board $i $parts & pids="$pids $!"; done
[ -n "${KSTARS:-}" ] && for way in usb link; do run "kstars $way" python3 -B check_kstars_driver.py "$KSTARS" $way & pids="$pids $!"; done
bad=0
for p in $pids; do wait $p || bad=1; done
# A part that never ran is a failure, too: all the tests written in the files must have been counted.
ran=$(cat $B/board-*.txt 2>/dev/null | sed -n 's/^\([0-9][0-9]*\) tests, .*/\1/p' | awk '{n += $1} END {print n + 0}'); all=$(cat test_board.cpp test_base.h test_erb.h test_ports.h | grep -c '^TEST(')
if [ "$ran" = "$all" ]; then echo "ok    board: all $all tests ran"; else echo "FAIL  board: $ran tests ran, $all are written"; bad=1; fi
exit $bad
