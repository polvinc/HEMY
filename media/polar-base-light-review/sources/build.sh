#!/bin/sh
# build.sh OUTDIR [ch3 ...] : film.js of the page, three.js included. With names of chapters, only these: a test page.
# MODULES: a node_modules folder with esbuild and three
O="$1"; shift; cd "$(dirname "$0")" && mkdir -p "$O/src/scenes" && cp app/index.html "$O/" && cp app/*.js "$O/src/"
if [ $# -gt 0 ]; then
  : > "$O/src/scenes/index.js"; echo "import { SCRIPT } from '../script.js'; const D = {};" >> "$O/src/scenes/index.js"
  for c in "$@"; do cp "app/scenes/$c.js" "$O/src/scenes/"; echo "import $c from './$c.js'; Object.assign(D, $c);" >> "$O/src/scenes/index.js"; done
  echo "export default SCRIPT.filter(s => D[s.id]).map(s => ({ ...s, draw: D[s.id] }));" >> "$O/src/scenes/index.js"
else cp app/scenes/*.js "$O/src/scenes/"; fi
cd "$O/src" && NODE_PATH="$MODULES" "$MODULES/.bin/esbuild" film.js --bundle --format=iife --target=es2022 --legal-comments=inline --outfile="$O/film.js" --log-level=warning
