#!/bin/sh
# RC6/T7: segunda leva de dump-dom (as que viraram 0 em liga de nível 1). Uso: sh revisao/RC6/T7/doms2.sh
U="https://clubeanalitico.pages.dev/?c="
while read nome slug ed; do
  sh revisao/RC6/T7/telas.sh "$nome" 1400 "$U$slug#campeonato/participantes/$ed" dom
done <<'L'
hai2015o hai-1 2015%20Ouverture
hai2025 hai-1 2025%20Sp%C3%A9cial
hai2020 hai-1 2020%20Ouverture
asa2016 asa-1 2016
cuw1921 cuw-1 1921
tri2009 tri-1 2009
sur1928 sur-1 1928
L
