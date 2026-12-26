#!/bin/sh
# RC6/T8: prints (computador 1400 e celular 420) das telas de amostra. Uso: sh revisao/RC6/T8/prints.sh
U="https://clubeanalitico.pages.dev/?c="
while read nome slug hash; do
  sh revisao/RC6/T8/telas.sh "${nome}_pc" 1400 "$U$slug#$hash" png 1500
  sh revisao/RC6/T8/telas.sh "${nome}_cel" 420 "$U$slug#$hash" png 2400
done <<'L'
nca88 nca-1 campeonato/classificacao/1988
sur53 sur-1 campeonato/classificacao/1953
crc8889 crc-1 campeonato/classificacao/1988%2F89
bce91 bra-ce-1 campeonato/resumo/1991
mex86 mex-1 campeonato/resumo/1986%20M%C3%A9xico%2086
cuw4042 cuw-1 campeonato/resumo/1940-42
col2_21 col-2 campeonato/classificacao/2021-I
L
