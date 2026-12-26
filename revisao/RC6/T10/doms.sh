#!/bin/sh
# RC6/T10: dump-dom (computador, site no ar) de 3 telas de cada uma das 17 novas do 5a862453 e de 3 telas de achados.
# Uso: sh revisao/RC6/T10/doms.sh
U="https://clubeanalitico.pages.dev/?c="
for s in tha-1 mas-1 aus-1 uzb-1 bra-rn-1 bra-pb-1 bra-ma-1 bra-se-1 bra-df-1 bra-ms-1 bra-rr-1 bra-ro-1 bra-pi-1 bra-ac-1 bra-es-1 bra-to-1 bra-ap-1; do
  for r in historia/podio campeonato/resumo campeonato/classificacao; do
    sh revisao/RC6/T10/telas.sh "$s-$(echo $r | tr '/' '_')" 1400 "$U$s#$r" dom
  done
done
sh revisao/RC6/T10/telas.sh rs1918 1400 "${U}bra-rs-1#campeonato/resumo/1918" dom
sh revisao/RC6/T10/telas.sh rs1918c 1400 "${U}bra-rs-1#campeonato/classificacao/1918" dom
sh revisao/RC6/T10/telas.sh sc1931 1400 "${U}bra-sc-1#campeonato/resumo/1931" dom
sh revisao/RC6/T10/telas.sh ce1992 1400 "${U}bra-ce-1#campeonato/resumo/1992" dom
sh revisao/RC6/T10/telas.sh rn1920 1400 "${U}bra-rn-1#campeonato/resumo/1920" dom
sh revisao/RC6/T10/telas.sh ac1930 1400 "${U}bra-ac-1#campeonato/resumo/1930" dom
