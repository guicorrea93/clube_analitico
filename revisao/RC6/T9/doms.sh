#!/bin/sh
# RC6/T9: dump-dom (computador) das telas conferidas no 82cbcee8. Uso: sh revisao/RC6/T9/doms.sh
U="https://clubeanalitico.pages.dev/?c="
while read nome slug hash; do
  sh revisao/RC6/T9/telas.sh "$nome" 1400 "$U$slug#$hash" dom
done <<'L'
ncaxil nca-1 clube/resumo/xilotepelt
ncapart nca-1 historia/participacoes
surxer sur-1 clube/resumo/xerxes-de-paramaribo
surpro sur-1 clube/resumo/producers
surpart sur-1 historia/participacoes
sur71c sur-1 campeonato/classificacao/1971
sur71r sur-1 campeonato/resumo/1971
crc8889 crc-1 campeonato/classificacao/1988%2F89
sdn74a sdn-1 campeonato/resumo/1974%20(1)
sdn74b sdn-1 campeonato/resumo/1974%20(2)
hai2021 hai-1 campeonato/participantes/2020%2F21%20Ouverture
hai2526 hai-1 campeonato/participantes/2025%2F26%20Ouverture
hai8889 hai-1 campeonato/participantes/1988%2F89
arg8687 arg-2 campeonato/participantes/1986%2F87
msrcur msr-1 historia/curiosidades
msrres msr-1 campeonato/resumo/2024
botres bot-1 campeonato/resumo/2024%2F25
gui0809 gui-1 campeonato/classificacao/2008%2F09
mtn2425 mtn-1 campeonato/classificacao/2024%2F25
L
# (rodadas depois, uma a uma: mtn2425r mtn-1 campeonato/resumo/2024%2F25; sdnpod sdn-1 historia/podio; nca9798 nca-1 campeonato/classificacao/1997%2F98)
