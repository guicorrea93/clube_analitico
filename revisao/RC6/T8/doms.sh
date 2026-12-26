#!/bin/sh
# RC6/T8: dump-dom (computador) das telas conferidas. Uso: sh revisao/RC6/T8/doms.sh
U="https://clubeanalitico.pages.dev/?c="
while read nome slug hash; do
  sh revisao/RC6/T8/telas.sh "$nome" 1400 "$U$slug#$hash" dom
done <<'L'
nca88c nca-1 campeonato/classificacao/1988
nca88p nca-1 campeonato/participantes/1988
nca88r nca-1 campeonato/resumo/1988
ncapod nca-1 historia/podio
nca26a nca-1 campeonato/classificacao/2026%20Apertura
nca26c nca-1 campeonato/classificacao/2026%20Clausura
nca9899 nca-1 campeonato/participantes/1998%2F99
ncaxil nca-1 clube/resumo/xilotepelt
sur53c sur-1 campeonato/classificacao/1953
sur53r sur-1 campeonato/resumo/1953
sur71c sur-1 campeonato/classificacao/1971
surpod sur-1 historia/podio
surxer sur-1 clube/resumo/xerxes-de-paramaribo
sur9293 sur-1 campeonato/participantes/1992%2F93
sur9192 sur-1 campeonato/classificacao/1991%2F92
sur28p sur-1 campeonato/participantes/1928
sur4750 sur-1 campeonato/resumo/1947-50
crc8889 crc-1 campeonato/classificacao/1988%2F89
crc8788 crc-1 campeonato/participantes/1987%2F88
crc8889r crc-1 campeonato/resumo/1988%2F89
bce91 bra-ce-1 campeonato/resumo/1991
bcepod bra-ce-1 historia/podio
mex86 mex-1 campeonato/resumo/1986%20M%C3%A9xico%2086
cuw4042 cuw-1 campeonato/resumo/1940-42
cuw21 cuw-1 campeonato/participantes/1921
col2_21 col-2 campeonato/resumo/2021-I
colcopa col-copa campeonato/resumo/1950-51
sdn74 sdn-1 campeonato/resumo/1974%20(2)
hai15o hai-1 campeonato/participantes/2015%20Ouverture
hai15c hai-1 campeonato/participantes/2015%20Cl%C3%B4ture
hai25 hai-1 campeonato/participantes/2025%20Sp%C3%A9cial
hai2526 hai-1 campeonato/participantes/2025%2F26%20Ouverture
hai13 hai-1 campeonato/participantes/2013
hai2021 hai-1 campeonato/participantes/2020%2F21%20Ouverture
per1930 per-1 campeonato/participantes/1930
per1928 per-1 campeonato/participantes/1928
per1990 per-1 campeonato/participantes/1990
per1992 per-1 campeonato/participantes/1992
asa2016 asa-1 campeonato/participantes/2016
c1992 bra-serie-c campeonato/participantes/1992
c1990 bra-serie-c campeonato/participantes/1990
tah0910 tah-2 campeonato/participantes/2009%2F10
arg1925 arg-1 campeonato/participantes/1925%20Asociaci%C3%B3n
arg1927 arg-1 campeonato/participantes/1927
tga2022 tga-1 campeonato/participantes/2022
bpr1918 bra-pr-1 campeonato/participantes/1918
dom2005 dom-1 campeonato/participantes/2005
L
