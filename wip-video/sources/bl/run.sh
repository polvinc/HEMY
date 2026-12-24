#!/bin/zsh
# run.sh script.py args... : Blender without window
exec /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P $1 -- ${@:2} 2>&1 | grep -v "^$\|Saved:\|Fra:\|Blender quit\|^Blender 5\|Time: "
