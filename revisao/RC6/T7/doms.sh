#!/bin/sh
# RC6/T7: dump-dom das telas de Participantes conferidas (computador). Uso: sh revisao/RC6/T7/doms.sh
U="https://clubeanalitico.pages.dev/?c="
while read nome slug ed; do
  sh revisao/RC6/T7/telas.sh "$nome" 1400 "$U$slug#campeonato/participantes/$ed" dom
done <<'L'
c1981 bra-serie-c 1981
c1987a bra-serie-c 1987%20Azul
c1987b bra-serie-c 1987%20Branco
c1988 bra-serie-c 1988
c1990 bra-serie-c 1990
c1992 bra-serie-c 1992
c1999 bra-serie-c 1999
c2000 bra-serie-c 2000
tah0809 tah-2 2008%2F09
tah0910 tah-2 2009%2F10
tah1819 tah-2 2018%2F19
per2020 per-1 2020
per2022 per-1 2022
per1928 per-1 1928
per1930 per-1 1930
arg1925 arg-1 1925%20Asociaci%C3%B3n
arg2_1927 arg-2 1927
hai2013 hai-1 2013
nzl9798 nzl-1 1997%2F98
nzl1999 nzl-1 1999
van1415 van-2 2014%2F15
van2016 van-2 2016
van2024 van-2 2024
van202425 van-2 2024%2F25
pur2024c pur-1 2024%20Clausura
L
