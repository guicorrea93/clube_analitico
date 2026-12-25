#!/bin/sh
# RC6/T7: prints (computador 1400 e celular 420) das telas de amostra. Uso: sh revisao/RC6/T7/prints.sh
U="https://clubeanalitico.pages.dev/?c="
while read nome slug ed; do
  sh revisao/RC6/T7/telas.sh "${nome}_pc" 1400 "$U$slug#campeonato/participantes/$ed" png 1500
  sh revisao/RC6/T7/telas.sh "${nome}_cel" 420 "$U$slug#campeonato/participantes/$ed" png 2400
done <<'L'
c1987a bra-serie-c 1987%20Azul
c1988 bra-serie-c 1988
tah0910 tah-2 2009%2F10
nzl1999 nzl-1 1999
L
