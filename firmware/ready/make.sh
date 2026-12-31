#!/bin/bash
# Compiles the two programs of HEMY v2.1 for the board FYSETC ERB V2.0 and puts them here. Needs PlatformIO.
# Run it again after each change in firmware/OnStepX or polar-base/erb/firmware.
set -e
cd "$(dirname "$0")"; here=$PWD; pio=$(command -v pio || echo ~/.platformio/penv/bin/pio)
work=${PLATFORMIO_BUILD_DIR:-$(mktemp -d)}
(cd .. && PLATFORMIO_BUILD_DIR="$work/mount" "$pio" run -s -c platformio-erb.ini)
(cd ../../polar-base/erb/firmware && PLATFORMIO_BUILD_DIR="$work/base" "$pio" run -s)
cp "$work/mount/erb/firmware.uf2" "$here/HEMY-v2.1-mount.uf2"
cp "$work/base/erb_v20/firmware.uf2" "$here/HEMY-Polar-Base.uf2"
ls -l "$here"/*.uf2
