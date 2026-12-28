#!/bin/bash
# The tests that need no board. macOS or Linux, a C++17 compiler.
set -euo pipefail
cd "$(dirname "$0")"
out="$(mktemp -d)"; trap 'rm -rf "$out"' EXIT
F="-std=c++17 -O1 -g -Wall -Wextra -fsanitize=address,undefined -fno-sanitize-recover=undefined -I../../../firmware/src"
"${CXX:-c++}" $F -o "$out/bench" test_bench.cpp & a=$!
"${CXX:-c++}" $F -Istubs -pthread -o "$out/sim" sim.cpp & b=$!
wait $a; wait $b
"$out/bench"
"$out/sim"
