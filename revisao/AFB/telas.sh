#!/bin/sh
# Prints do site (Chrome sem janela, perfil próprio). Uso: sh revisao/AFB/telas.sh <pasta_saida> <nome> <url> [largura]
OUT="$1"; N="$2"; U="$3"; W="${4:-1400}"
"C:/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --user-data-dir="$OUT/chrome-perfil" --window-size=$W,1800 --virtual-time-budget=9000 --screenshot="$OUT/$N.png" "$U" 2>/dev/null
