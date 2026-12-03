# Revisão — Campeonato Goiano (`bra-go-1`)

4ª rodada, grupo BRB, 03/12/2026. Ids `BRAGO1-001` a `BRAGO1-010` (achados em `SCRATCH/achados_BRB.csv`).

**Resumo:** campeões certos nas 83 edições; jogos muito bons (99,8% dos placares batem com o Futebol Nacional). O erro grande
é **1990**: faltam os play-offs, o grupo do rebaixamento virou "Fase final" e o pódio no ar mostra Goiânia e Vila Nova (o vice
é o Mineiros). Os rebaixados vêm da marca "Relegation group" da RSSSF; vices de 1958 e 1985 em dúvida.

## A. Edições e títulos

- Conferido: campeão e vice das 83 edições contra Futebol Nacional (FN), Wikipédia en e a lista da RSSSF (`gocamp.htm`).
- Campeões: ok. O FN dá União Operária (1947) e América (1957): é o campeonato estadual amador (capital x interior), que o
  escopo deixou fora; a RSSSF, a pt e a en dão o Atlético. Não é erro.
- **BRAGO1-001** (1990: vice Mineiros, não Goiânia), **BRAGO1-003** (1958: Vila Nova pela tabela da RSSSF; Atlético pela pt,
  en e FN; decisão), **BRAGO1-004** (1985: Goiânia, 2º do hexagonal; Goiás na tabela geral, en e FN; decisão).
- 1959, 1963, 1967 e 2000: o pacote bate com a en (o FN diverge sozinho); ficam.

## B. Classificação

- Conferido: campeão/vice x 1º/2º em todas (ok, menos 1990); rebaixados em 1982, 1990, 1999, 2000, 2001 e 2009 contra a RSSSF e a pt.
- **BRAGO1-001** (1990: 6 rebaixados, eram 2) e **BRAGO1-002** (2000: faltam Aparecida e Vila Nova). 1982, 1999, 2001 e
  2009 ok. A marca "rebaixado" não aparece no painel; o erro está no banco.

## C. Jogos

- Amostra: todos os jogos contra o FN: 8.482 casados, 8.466 com o mesmo placar. Por década, casados / placar igual: 1940s
  68/68, 1950s 323/323, 1960s 496/496, 1970s 1.148/1.146, 1980s 1.773/1.770, 1990s 2.136/2.131, 2000s 1.152/1.150, 2010s
  849/845, 2020s 537/537.
- Datas: 685 jogos sem data no pacote têm data no FN (1970s e 1990s; 1996 inteiro). Diferenças maiores que 1 dia: 54, quase
  todas sem ogol para desempatar.
- **BRAGO1-007** (1994: final repetida), **BRAGO1-008** (2007 Goiânia 1-2 Rioverdense: FN e ogol dão 0-2).
- **BRAGO1-010:** o FN tem 14 jogos de 1945 (sem jogos no pacote) e 44 a mais em 1995.
- Varredura: 53 avisos de clube com 2 jogos no mesmo dia (amostra: datas de página), 2018 Vila Nova x Aparecidense com o
  jogo da 1ª fase na data da semifinal (ogol).

## D. Artilheiros

- 80 edições contra o FN: 79 nomes e 77 números batem. **BRAGO1-009** (1953 Foca 26 x 23; 1959 Laílson 8 x Élson 5).

## E. Clubes

- 62 clubes. Goiás, Atlético-GO, Vila Nova-GO, CRAC, Anápolis, Aparecidense: mesmo cadastro das Séries e da Copa (ok).
  Vila Nova = Araguaia nos anos 1940 (o FN escreve "Araguaia"): ok.
- **BRAGO1-005** (São Luís de Montes Belos em dois cadastros), **BRAGO1-006** (nomes com barra: "Botafogo/BA", "São Luís/G").

## F. Painel

- Telas no site: Resumo 1990 (pódio errado, BRAGO1-001). Site e arquivo local iguais.

## Fontes

- https://rsssfbrasil.com/tablesfq/go1990.htm , go2000.htm , go1958.htm , go1985.htm , go1964.htm , go1970.htm
- Futebol Nacional: https://futebolnacional.com.br/siteapp/controller.jsp?module=championshipfederationyear&state=GO&country=BR&lang=pt-br
- https://en.wikipedia.org/wiki/Campeonato_Goiano ; https://pt.wikipedia.org/wiki/Campeonato_Goiano_de_Futebol_de_2009
- Scripts e saídas: `revisao/BRB/`.

## Perguntas ao Guilherme

- **D-BRB-02:** vice de 1958: Atlético (pt, en, FN) ou Vila Nova (tabela da RSSSF)? Recomendação: Atlético, com nota.
- **D-BRB-03:** vice de 1985: Goiânia (2º do hexagonal final, pt) ou Goiás (tabela geral, en, FN)? Recomendação: Goiânia, com nota.
