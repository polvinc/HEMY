#!/bin/zsh
# runs a macro in a separate FreeCAD window with a private copy of the settings; stops it after $T seconds
export HEMY_OUTILS="${0:a:h}" PYTHONUTF8=1 LC_ALL=en_US.UTF-8; D=$(mktemp -d); cp ~/Library/Preferences/FreeCAD/v26-3/user.cfg $D/user.cfg 2>/dev/null
perl -0pi -e 's/<FCText Name="Language">[^<]*<\/FCText>|<FCInt Name="UseLocaleFormatting"[^>]*>//g; s/(<FCParamGroup Name="Preferences">.*?<FCParamGroup Name="General">)/$1<FCText Name="Language">English<\/FCText><FCInt Name="UseLocaleFormatting" Value="2"\/>/s' $D/user.cfg 2>/dev/null      # in this copy only: English, decimal point
perl -e "alarm ${T:-110}; exec @ARGV" /Applications/FreeCAD.app/Contents/Resources/bin/freecad -u $D/user.cfg -s $D/system.cfg "$@"; rm -r $D
