#!/bin/bash
# Compiles the two programs of HEMY v2.1 for the board FYSETC ERB V2.0 and puts them here. Needs PlatformIO.
# Run it again after each change in firmware/OnStepX or polar-base/erb/firmware.
set -e
cd "$(dirname "$0")"; here=$PWD; pio=$(command -v pio || echo ~/.platformio/penv/bin/pio)
work=${PLATFORMIO_BUILD_DIR:-$(mktemp -d)}
# the error messages of the libraries hold the full name of their files: without this, the folders of your computer would be in the programs
core=${PLATFORMIO_CORE_DIR:-$HOME/.platformio}; root=$(cd ../.. && pwd)
export PLATFORMIO_BUILD_FLAGS="-fmacro-prefix-map=$core/packages/= -fmacro-prefix-map=$core/= -fmacro-prefix-map=$root/= -fmacro-prefix-map=$HOME/= ${PLATFORMIO_BUILD_FLAGS:-}"
(cd .. && PLATFORMIO_BUILD_DIR="$work/mount" "$pio" run -s -c platformio-erb.ini)
(cd ../../polar-base/erb/firmware && PLATFORMIO_BUILD_DIR="$work/base" "$pio" run -s)
for p in mount/erb base/erb_v20; do
  if LC_ALL=C grep -aqF -e "$HOME" -e "$root" -e "$work" "$work/$p/firmware.bin"; then echo "$p: a folder of this computer is still in the program, nothing was copied"; exit 1; fi
done
cp "$work/mount/erb/firmware.uf2" "$here/HEMY-v2.1-mount.uf2"
cp "$work/base/erb_v20/firmware.uf2" "$here/HEMY-Polar-Base.uf2"
ls -l "$here"/*.uf2
