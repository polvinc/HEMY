#!/bin/sh
# build.sh OUTDIR : film.js of the page, three.js included. MODULES: a node_modules folder with esbuild and three
O="$1"; cd "$(dirname "$0")" && mkdir -p "$O/src/scenes" && cp app/index.html "$O/" && cp app/*.js "$O/src/" && cp app/scenes/*.js "$O/src/scenes/"
cd "$O/src" && NODE_PATH="$MODULES" "$MODULES/.bin/esbuild" film.js --bundle --format=iife --target=es2022 --legal-comments=inline --outfile="$O/film.js" --log-level=warning
