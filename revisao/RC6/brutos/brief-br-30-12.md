# Reconferência Brasil (30/12/2026): o 2º parecer de 29/12 (d372daa31, 5d8e9cac6, f0a64d701)

Siga o roteiro projeto/revisao/RC6/brutos/brief-br-29-12-b.md (regras, pastas, saídas, fontes, formato), com estas trocas.
Hoje é 30/12/2026. Faça o trabalho VOCÊ MESMO, sem lançar subagentes.

- **Pacote no commit f0a64d701** (`git show f0a64d701:data/coleta/<slug>/pacote/<arquivo>.csv`), não o disco.
  **Base da regressão = o que está no site:** 6121ddd97 para quase todos; bra-sp-1 e bra-to-1 em fa589a5a9; bra-rn-1 e bra-ro-1
  em dfd9b513. Compare também com fa589a5a9 (o que a revisão de 29/12 viu) para separar o que é novo.
- O que a coleta diz ter feito: o fim de docs/coleta/pedidos.md, seções "Parecer da revisão de 29/12 (2º, Brasil): parte 1",
  "parte 2" e "parte 3". O que ela recebeu: docs/revisao/recado-rc6-2026-12-15.md, seção "Agente 2, coleta Brasil (29/12, 2)".
  Decisões: D-01 a D-265; em especial D-02, D-07, D-74, D-247, D-262 (a D-247 não vale para o vice), D-263 (a ordem: fase
  alcançada; pontos por jogo só entre os eliminados na mesma fase de liga com grupos de tamanhos diferentes; desempate oficial;
  a classificação final da página quando houver), D-264 (PR 1926 vice Athletico-PR), D-265 (SE 1999 vice Lagartense).
- Não feitos (confira só se o motivo é verdadeiro): RC5-014 em parte (CE 1994 e 1948; o leitor de turnos do CE não está ligado),
  BRPI1-018 (PI 1961 e 1963), RC5-430 em parte (SC 2015 o 2º rebaixado), RC5-436 (RN 2018).
- Regressão: toda mudança contra a base tem de ter id, decisão ou recado. Campeões (nenhum pode mudar), vices (só PR 1926 e SE
  1999), terceiros (a coleta diz 72 contra o site; lista na parte 2 do pedidos.md) e rebaixados (a coleta lista: AL 2025 Igaci,
  BA 2022 Vitória da Conquista, PE 2020 Decisão e Petrolina, RN 2026 Potyguar Seridoense, SC 2015 Marcílio Dias, SC 2016 Guarani-SC):
  confira cada um contra a página. Jogos que entraram ou saíram; nenhum jogo certo sumido; nenhum clube novo com 2 jogos no dia;
  os partida_id que mudaram de jogo (a coleta lista 1.585: confira a lista).
- No fim, diga por liga se pode ser recarregada pelo f0a64d701 (só altos abertos e regressões impedem).

## Grupos
- **BR21:** estaduais antigos e nacionais (bra-sc-1, sp-1, pa-1, al-1, am-1, ba-1, go-1, mg-1, pe-1, pr-1, rs-1, rj-1, ce-1, mt-1,
  bra-sp-2, bra-serie-c, bra-serie-d, bra-copa-do-brasil; ids de abertos_BR21.csv). Em especial: RC5-445 (BA 2022), RC5-447
  (AM 2019), RC5-449 (PR 1926: os 7 jogos novos, o 13-1 anulado, 31 jogos e 128 gols, a tabela fecha com a da página, vice
  Athletico-PR), RC5-427 (RS 2003), RC5-365? (é SE: BR23), RC5-279 (AL 1927 e 2008), RC5-429 (autores com letra quebrada),
  RC5-430 (PE 2020, SC 2015).
- **BR22:** bra-rn-1, bra-pb-1, bra-ma-1 (abertos_BR22.csv). Em especial: RC5-432 (os 3 jogos que voltaram), RC5-433 (os
  interrompidos viram "abd"), RC5-431, RC5-434.
- **BR23:** bra-se-1, bra-df-1, bra-ms-1 (abertos_BR23.csv). Em especial: RC5-450 (SE 1999: o jogo repetido sai, vice Lagartense),
  RC5-365 (SE 1997 Vasco-SE sem o +3), BRSE1-013 (artilheiros de 2022 e 2023).
- **BR24:** bra-rr-1, bra-ro-1, bra-pi-1, bra-ac-1, bra-es-1, bra-to-1, bra-ap-1 (abertos_BR24.csv). Em especial: BRAC1-007 (AC
  2003), BRPI1-018, RC5-371, RC5-443, RC5-444.
- **BR25 (a ordem, todas as 27):** os ids de abertos_BR25.csv (RC5-014, 435, 437 a 442, 446, 448) e os 72 terceiros que mudam
  contra o site, um a um, contra a classificação final da página (quando houver) ou contra a D-263; nenhum clube com poucos
  jogos no pódio; o desempate por vitórias no lugar; as edições que a parte C tinha estragado (131 terceiros) voltaram? E a
  regra nova da coleta: "um grupo só conta como liga quando o clube enfrentou dois ou mais nele; a chave de 2 do interior é
  mata-mata": está certa pela D-02 e pela D-263?
