#!/bin/sh
# RC6/T10: telas (cópia do T9) (Chrome sem janela, perfil próprio). Uso: sh revisao/RC6/T10/telas.sh nome largura "url" [dom]
S="C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/RC6/T10"
mkdir -p "$S/telas"
C="C:/Program Files/Google/Chrome/Application/chrome.exe"
if [ "$4" = "dom" ]; then
  "$C" --headless=new --disable-gpu --user-data-dir="$S/chrome-perfil" --window-size=$2,${5:-900} --virtual-time-budget=8000 --dump-dom "$3" > "$S/telas/$1.html" 2>/dev/null
else
  "$C" --headless=new --disable-gpu --user-data-dir="$S/chrome-perfil" --window-size=$2,${5:-900} --virtual-time-budget=8000 --screenshot="$S/telas/$1.png" "$3" 2>/dev/null
fi
