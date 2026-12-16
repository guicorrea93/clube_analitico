# Campeonato Australiano (`aus-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/aus-1/pacote/`, do código `coleta/aus-1/` e do relatório `docs/coleta/aus-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 49, de 1977 a 2025/26; 3 sem jogos.
- **Jogos:** 6121 (6121 com placar); **gols:** 17644; **gols com autor:** 280 (2%); **cartões:** 0.
- **Clubes:** 55; **artilheiros:** 4 edições com artilheiro (6 linhas, com empates).
- **Classificação final:** 49 edições; **tabelas publicadas guardadas para conferência:** 642 linhas.
- **No banco:** ainda não; **último commit do pacote:** 480d940d.
- **Observação da competição:** National Soccer League (1977-2003/04) e A-League (2005/06 em diante; A-League Men desde 2021/22); campeão = vencedor da Grand Final desde 1984

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 49, de 1977 a 2025/26 (escopo aprovado pelo Guilherme em 16/12/2026): National Soccer League (1977 a 2003/04) e A-League (2005/06 em diante); 2004/05 sem liga. Campeão: a lista da RSSSF (`auschamp.html`), o vencedor da Grand Final desde 1984 (antes, o primeiro da tabela); a melhor campanha da fase regular (Premier) na observação. Vice: o perdedor da Grand Final (RSSSF e Wikipédia; até 1983, o 2º da tabela). Títulos: Sydney FC 5, Hakoah Sydney City East 4, Marconi Stallions 4, South Melbourne 4, Melbourne Victory 4, Adelaide City 3, Brisbane Roar 3, Central Coast Mariners 3, Sydney Olympic 2, Melbourne Knights 2, Wollongong Wolves 2, Perth Glory 2, Melbourne City 2, West Adelaide 1, St George 1, Brunswick Zebras 1, APIA Leichhardt 1, Brisbane Strikers 1, Newcastle Jets 1, Adelaide United 1, Western United de Melbourne 1, Auckland FC 1.

**Fontes:** RSSSF (`data/coleta/aus-1/rsssf/`, pasta `tablesa/`: uma página por temporada, menos 1986, 1989/90 e 1990/91, que vêm das tabelas finais `aushist.html`; jogos da fase regular de 1987 em parte e de 1996/97 a 2003/04, e da fase final de todas); ogol (competição "liga-australiana", jogos da fase regular de 1977 a 1983 e de 2005/06 em diante: `data/coleta/aus-1/ogol/` e `data/cache/ogol-aus-1/`); Wikipédia em inglês (lista de campeões com o vice, artigos das temporadas e dos clubes, em `data/coleta/aus-1/wikipedia/`). A ESPN e o transfermarkt não foram usados.

**Clubes:** 55, com o país (os da Nova Zelândia: Football Kingz, New Zealand Knights, Wellington Phoenix e Auckland FC). Nome atual (ou o último); homônimos de outro país com a cidade (Western United de Melbourne, Carlton de Melbourne, Western Suburbs de Sydney). Identidade pela regra D-29 a, pelos artigos dos clubes (motivos no `coleta/aus-1/clubes_aus.py`): trocas de nome (Hakoah Sydney City East = Eastern Suburbs = Sydney City; South Melbourne; Melbourne Knights = Melbourne Croatia; Sydney United = Sydney Croatia; Brisbane Roar = Queensland Roar; Melbourne City = Melbourne Heart; Newcastle Jets = o Newcastle United da NSL...); separados: Newcastle KB United, Rosebud United, Breakers e Jets; Football Kingz e New Zealand Knights; Brisbane Lions e Brisbane Roar.

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação (2000/01: todos os jogos do Carlton, que desistiu). A fase final em fases próprias ("Eliminatória", "Semifinal maior", "Semifinal menor", "Preliminar da Grand Final", "Final"...), na ordem das datas; 2002/03 com o "Grupo do título" dos 6 primeiros; 1984 e 1985 com a "Decisão da conferência" e a final nacional em ida e volta. Jogos: do ogol onde ele tem, da RSSSF nos outros anos; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol discorda da RSSSF ou da matriz da Wikipédia, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do ogol é a do dia seguinte ou põe um clube em dois jogos no dia. Correções com prova em `coleta/aus-1/explicacoes.py`. Classificação: o campeão e o vice em cima, os demais pela tabela da fase regular (1984 a 1986: as duas conferências, pela posição e pelos pontos).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 34.
- **Edições com alguma tabela divergente** (2; motivo no relatório, na edição): 1983, 1997/98.
- **Edições sem tabela para conferir** (13): 1984, 1985, 1986, 1987, 1988, 1989, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96.
- **Edições com menos jogos que o esperado:** 1987 (30 de 156), 1996/97 (191 de 182), 1999/00 (279 de 272), 2000/01 (244 de 225), 2001/02 (165 de 156), 2002/03 (186 de 156), 2003/04 (165 de 156), 2005/06 (90 de 84), 2006/07 (90 de 84), 2007/08 (90 de 84), 2008/09 (90 de 84), 2009/10 (142 de 135), 2010/11 (172 de 165), 2011/12 (142 de 135), 2012/13 (140 de 135), 2013/14 (140 de 135), 2014/15 (140 de 135), 2015/16 (140 de 135), 2016/17 (140 de 135), 2017/18 (140 de 135), 2018/19 (140 de 135), 2019/20 (148 de 143), 2020/21 (161 de 156), 2021/22 (163 de 156), 2022/23 (163 de 156), 2023/24 (169 de 162), 2024/25 (176 de 169), 2025/26 (163 de 156).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 3 | 546 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 11 | 972 | 94% | 0% | 96% | 0% | 0% | 0% | 1% | 0.0 |
| 1990s | 10 | 904 | 58% | 0% | 94% | 0% | 0% | 0% | 5% | 0.0 |
| 2000s | 9 | 1262 | 100% | 37% | 93% | 0% | 0% | 0% | 4% | 0.0 |
| 2010s | 10 | 1442 | 100% | 95% | 96% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 995 | 100% | 96% | 96% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1977 a 1980: 14 clubes
- 1981 a 1983: 16 clubes
- 1984 a 1986: 24 clubes
- 1987: 13 clubes
- 1988 a 1993/94: 14 clubes
- 1994/95: 13 clubes
- 1995/96: 12 clubes
- 1996/97 a 1997/98: 14 clubes
- 1998/99: 15 clubes
- 1999/00: 16 clubes
- 2000/01: 15 clubes
- 2001/02 a 2003/04: 13 clubes
- 2005/06 a 2008/09: 8 clubes
- 2009/10: 10 clubes
- 2010/11: 11 clubes
- 2011/12 a 2018/19: 10 clubes
- 2019/20: 11 clubes
- 2020/21 a 2023/24: 12 clubes
- 2024/25: 13 clubes
- 2025/26: 12 clubes

**Pontos por vitória:**

- 1977 a 1978: 2
- 1979: 
- 1980 a 1982: 2
- 1983: 3
- 1984 a 1991/92: 2
- 1992/93 a 2025/26: 3

**Nome oficial:**

- 1977 a 2003/04: National Soccer League <ano>
- 2005/06 a 2025/26: A-League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1977 a 1980: pontos corridos, 14 clubes
- 1981 a 1983: pontos corridos, 16 clubes
- 1984 a 1986: duas conferências (norte e sul), 24 clubes, e fase final (Grand Final) (sem os jogos da fase regular)
- 1987: pontos corridos, 13 clubes, e fase final (Grand Final) (jogos incompletos)
- 1988 a 1993/94: pontos corridos, 14 clubes, e fase final (Grand Final) (sem os jogos da fase regular)
- 1994/95: pontos corridos, 13 clubes, e fase final (Grand Final) (sem os jogos da fase regular)
- 1995/96: pontos corridos, 12 clubes, e fase final (Grand Final) (sem os jogos da fase regular)
- 1996/97 a 1997/98: pontos corridos, 14 clubes, e fase final (Grand Final)
- 1998/99: pontos corridos, 15 clubes, e fase final (Grand Final)
- 1999/00: pontos corridos, 16 clubes, e fase final (Grand Final)
- 2000/01: pontos corridos, 15 clubes, e fase final (Grand Final)
- 2001/02: pontos corridos, 13 clubes, e fase final (Grand Final)
- 2002/03: pontos corridos, 13 clubes, grupo dos 6 primeiros e Grand Final
- 2003/04: pontos corridos, 13 clubes, e fase final (Grand Final)
- 2005/06 a 2008/09: pontos corridos, 8 clubes, e fase final (Grand Final)
- 2009/10: pontos corridos, 10 clubes, e fase final (Grand Final)
- 2010/11: pontos corridos, 11 clubes, e fase final (Grand Final)
- 2011/12 a 2018/19: pontos corridos, 10 clubes, e fase final (Grand Final)
- 2019/20: pontos corridos, 11 clubes, e fase final (Grand Final)
- 2020/21 a 2023/24: pontos corridos, 12 clubes, e fase final (Grand Final)
- 2024/25: pontos corridos, 13 clubes, e fase final (Grand Final)
- 2025/26: pontos corridos, 12 clubes, e fase final (Grand Final)

**Fases e grupos de cada edição com mais de uma fase:**

- 1984: Liga (grupos, 2 grupos); Final (mata_mata, ida_volta); Eliminatória (mata_mata, jogo_unico); Semifinal maior (mata_mata, jogo_unico); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Decisão da conferência (mata_mata, jogo_unico)
- 1985: Liga (grupos, 2 grupos); Final (mata_mata, ida_volta); Eliminatória (mata_mata, jogo_unico); Semifinal maior (mata_mata, jogo_unico); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Decisão da conferência (mata_mata, jogo_unico)
- 1988: Liga (liga); Semifinal de classificação (mata_mata, jogo_unico); Eliminatória (mata_mata, jogo_unico); Semifinal maior (mata_mata, jogo_unico); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1989: Liga (liga); Semifinal de classificação (mata_mata, jogo_unico); Eliminatória (mata_mata, jogo_unico); Semifinal maior (mata_mata, jogo_unico); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1991/92: Liga (liga); Semifinal de classificação (mata_mata, jogo_unico); Eliminatória (mata_mata, jogo_unico); Semifinal maior (mata_mata, jogo_unico); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1992/93: Liga (liga); Final (mata_mata, jogo_unico); Semifinal de classificação (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico)
- 1993/94: Liga (liga); Semifinal de classificação (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1994/95: Liga (liga); Semifinal de classificação (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1995/96: Liga (liga); Semifinal de classificação (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1996/97: Liga (liga); Semifinal de classificação (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1999/00: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2000/01: Liga (liga); Eliminatória (mata_mata, ida_volta)
- 2001/02: Liga (liga); Eliminatória (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2002/03: Liga (liga); Grupo do título (liga); Final (mata_mata, jogo_unico)
- 2003/04: Liga (liga); Eliminatória (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005/06: Liga (liga); Semifinal menor (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2006/07: Liga (liga); Semifinal menor (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2007/08: Liga (liga); Semifinal menor (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2008/09: Liga (liga); Semifinal menor (mata_mata, ida_volta); Semifinal maior (mata_mata, ida_volta); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2009/10: Liga (liga); Semifinal maior (mata_mata, ida_volta); Eliminatória (mata_mata, jogo_unico); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2010/11: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2011/12: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinal maior (mata_mata, ida_volta); Semifinal menor (mata_mata, jogo_unico); Preliminar da Grand Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2012/13: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2013/14: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2014/15: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2015/16: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2016/17: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2017/18: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2018/19: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019/20: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2020/21: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2021/22: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2022/23: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2023/24: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2024/25: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2025/26: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 48 edições
- Wikipédia: 1 edições

**Observações das edições:**

- 1977: primeira edição da liga nacional; até 1983 o campeão é o primeiro da tabela
- 1984: duas conferências (norte e sul), cada uma com a sua fase final, e a final nacional em ida e volta; melhor campanha da fase regular (Premier): Hakoah Sydney City East; o campeão é o vencedor da Grand Final
- 1985: duas conferências (norte e sul), cada uma com a sua fase final, e a final nacional em ida e volta; melhor campanha da fase regular (Premier): Hakoah Sydney City East; o campeão é o vencedor da Grand Final
- 1986: duas conferências (norte e sul); a RSSSF não tem a página da temporada (tabela das tabelas finais, aushist.html) e os jogos da fase final não entram
- 1988: melhor campanha da fase regular (Premier): Wollongong Wolves; o campeão é o vencedor da Grand Final
- 1989/90: a RSSSF não tem a página da temporada (tabela das tabelas finais, aushist.html); sem os jogos
- 1990/91: a RSSSF não tem a página da temporada (tabela das tabelas finais, aushist.html); sem os jogos
- 1991/92: melhor campanha da fase regular (Premier): Melbourne Knights; o campeão é o vencedor da Grand Final
- 1992/93: melhor campanha da fase regular (Premier): South Melbourne; o campeão é o vencedor da Grand Final; Preston Lions: -4 ponto(s) na tabela (RSSSF; punição ou bônus)
- 1993/94: melhor campanha da fase regular (Premier): Melbourne Knights; o campeão é o vencedor da Grand Final
- 1994/95: tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira)
- 1995/96: melhor campanha da fase regular (Premier): Marconi Stallions; o campeão é o vencedor da Grand Final
- 1996/97: melhor campanha da fase regular (Premier): Sydney United; o campeão é o vencedor da Grand Final
- 1999/00: melhor campanha da fase regular (Premier): Perth Glory; o campeão é o vencedor da Grand Final
- 2000/01: O Carlton desistiu depois da rodada 8 e o Eastern Pride (Falcons 2000) também saiu no meio da temporada; a RSSSF dá todos os jogos do Carlton como 3-0 para o adversário ("all matches vs Carlton awarded 3-0 to opponents") e tira o Carlton da tabela; os jogos ficam como "awd".; Falcons 2000: -20 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2001/02: melhor campanha da fase regular (Premier): Perth Glory; o campeão é o vencedor da Grand Final
- 2002/03: depois da fase regular, os 6 primeiros jogaram um grupo em turno e returno ("Championship Playoff") e os 2 primeiros dele, a Grand Final; melhor campanha da fase regular (Premier): Sydney Olympic; o campeão é o vencedor da Grand Final
- 2005/06: melhor campanha da fase regular (Premier): Adelaide United; o campeão é o vencedor da Grand Final
- 2006/07: Sydney FC: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2007/08: melhor campanha da fase regular (Premier): Central Coast Mariners; o campeão é o vencedor da Grand Final
- 2008/09: 14 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2009/10: 4 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2010/11: 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2011/12: melhor campanha da fase regular (Premier): Central Coast Mariners; o campeão é o vencedor da Grand Final
- 2012/13: melhor campanha da fase regular (Premier): Western Sydney Wanderers; o campeão é o vencedor da Grand Final
- 2013/14: 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2017/18: melhor campanha da fase regular (Premier): Sydney FC; o campeão é o vencedor da Grand Final
- 2018/19: melhor campanha da fase regular (Premier): Perth Glory; o campeão é o vencedor da Grand Final
- 2019/20: temporada parada pela covid de março a julho de 2020 e terminada em agosto; 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2020/21: 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2021/22: 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); melhor campanha da fase regular (Premier): Melbourne City; o campeão é o vencedor da Grand Final
- 2022/23: melhor campanha da fase regular (Premier): Melbourne City; o campeão é o vencedor da Grand Final
- 2023/24: 3 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2024/25: melhor campanha da fase regular (Premier): Auckland FC; o campeão é o vencedor da Grand Final
- 2025/26: melhor campanha da fase regular (Premier): Newcastle Jets; o campeão é o vencedor da Grand Final

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Sydney FC: 5
- Hakoah Sydney City East: 4
- Marconi Stallions: 4
- South Melbourne: 4
- Melbourne Victory: 4
- Adelaide City: 3
- Brisbane Roar: 3
- Central Coast Mariners: 3
- Sydney Olympic: 2
- Melbourne Knights: 2
- Wollongong Wolves: 2
- Perth Glory: 2
- Melbourne City: 2
- West Adelaide: 1
- St George: 1
- Brunswick Zebras: 1
- APIA Leichhardt: 1
- Brisbane Strikers: 1
- Newcastle Jets: 1
- Adelaide United: 1
- Western United de Melbourne: 1
- Auckland FC: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1977 | Hakoah Sydney City East | Marconi Stallions |
| 1978 | West Adelaide | Hakoah Sydney City East |
| 1979 | Marconi Stallions | Heidelberg United |
| 1980 | Hakoah Sydney City East | Heidelberg United |
| 1981 | Hakoah Sydney City East | South Melbourne |
| 1982 | Hakoah Sydney City East | St George |
| 1983 | St George | Hakoah Sydney City East |
| 1984 | South Melbourne | Sydney Olympic |
| 1985 | Brunswick Zebras | Hakoah Sydney City East |
| 1986 | Adelaide City | Sydney Olympic |
| 1987 | APIA Leichhardt | Preston Lions |
| 1988 | Marconi Stallions | Sydney United |
| 1989 | Marconi Stallions | Sydney Olympic |
| 1989/90 | Sydney Olympic | Marconi Stallions |
| 1990/91 | South Melbourne | Melbourne Knights |
| 1991/92 | Adelaide City | Melbourne Knights |
| 1992/93 | Marconi Stallions | Adelaide City |
| 1993/94 | Adelaide City | Melbourne Knights |
| 1994/95 | Melbourne Knights | Adelaide City |
| 1995/96 | Melbourne Knights | Marconi Stallions |
| 1996/97 | Brisbane Strikers | Sydney United |
| 1997/98 | South Melbourne | Carlton de Melbourne |
| 1998/99 | South Melbourne | Sydney United |
| 1999/00 | Wollongong Wolves | Perth Glory |
| 2000/01 | Wollongong Wolves | South Melbourne |
| 2001/02 | Sydney Olympic | Perth Glory |
| 2002/03 | Perth Glory | Sydney Olympic |
| 2003/04 | Perth Glory | Parramatta Power |
| 2005/06 | Sydney FC | Central Coast Mariners |
| 2006/07 | Melbourne Victory | Adelaide United |
| 2007/08 | Newcastle Jets | Central Coast Mariners |
| 2008/09 | Melbourne Victory | Adelaide United |
| 2009/10 | Sydney FC | Melbourne Victory |
| 2010/11 | Brisbane Roar | Central Coast Mariners |
| 2011/12 | Brisbane Roar | Perth Glory |
| 2012/13 | Central Coast Mariners | Western Sydney Wanderers |
| 2013/14 | Brisbane Roar | Western Sydney Wanderers |
| 2014/15 | Melbourne Victory | Sydney FC |
| 2015/16 | Adelaide United | Western Sydney Wanderers |
| 2016/17 | Sydney FC | Melbourne Victory |
| 2017/18 | Melbourne Victory | Newcastle Jets |
| 2018/19 | Sydney FC | Perth Glory |
| 2019/20 | Sydney FC | Melbourne City |
| 2020/21 | Melbourne City | Sydney FC |
| 2021/22 | Western United de Melbourne | Melbourne City |
| 2022/23 | Central Coast Mariners | Melbourne City |
| 2023/24 | Central Coast Mariners | Melbourne Victory |
| 2024/25 | Melbourne City | Melbourne Victory |
| 2025/26 | Auckland FC | Sydney FC |

**Rebaixados marcados na classificação:** 7 em 5 edições (só onde a tabela publicada marca a queda); quem mais caiu: Heidelberg United (2), Mooroolbark (1), St George (1), Brunswick Zebras (1), Brisbane Lions (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1992/93: Preston Lions -4
- 2000/01: Falcons 2000 -20
- 2006/07: Sydney FC -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/aus-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 3)

- **1999/00 · 1:** «Major Semifinal [Jun 4]» → «Preliminary Final [Jun 4]»: a RSSSF (aus00) chama de "Major Semifinal" o Wollongong x Carlton de 04/06/2000: o Wollongong tinha perdido a semifinal maior para o Perth Glory (1-0 e 0-2) e o Carlton vencido a menor; é a Preliminary Final
- **1999/00 · 2:** «Grand Final [Perth, Jun 11;» → «Grand Final [Jun 11, Perth;»: com a cidade antes da data ("[Perth, Jun 11"), a data da Grand Final não era lida e o jogo ficava com a da Preliminary Final
- **2002/03 · 1:** «Round 25
[Feb 12]
South Melbourne     1-0 Brisbane Strikers
[Feb 7]
Adelaide Force      2-1 Wollongong Wolves  
Newcastle United    1-2 Football Kingz      
Northern Spirit     2-1 Marconi Stallions  
[Feb 8]
Perth Glory         3-1 Melbourne Knights  
[Feb 9]» → «Round 25
[Mar 12]
South Melbourne     1-0 Brisbane Strikers
[Mar 7]
Adelaide Force      2-1 Wollongong Wolves  
Newcastle United    1-2 Football Kingz      
Northern Spirit     2-1 Marconi Stallions  
[Mar 8]
Perth Glory         3-1 Melbourne Knights  
[Mar 9]»: a RSSSF (aus03) dá a rodada 25 em fevereiro ([Feb 7], [Feb 8], [Feb 9], [Feb 12]), entre a rodada 24 (28/02 a 02/03) e a 26: é março (com fevereiro, 5 clubes ficavam com 2 jogos no mesmo dia)

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 1)

- **2000/01:** O Carlton desistiu depois da rodada 8 e o Eastern Pride (Falcons 2000) também saiu no meio da temporada; a RSSSF dá todos os jogos do Carlton como 3-0 para o adversário ("all matches vs Carlton awarded 3-0 to opponents") e tira o Carlton da tabela; os jogos ficam como "awd".

### Jogos do ogol corrigidos (com a prova) (`OGOL_CORRIGE`, 10)

- **1977 · Brisbane Roar:** [clube = Brisbane Lions] o ogol põe o "Brisbane Roar" na NSL de 1977, mas o Roar só nasceu em 2004 (A-League); a tabela da RSSSF tem o Brisbane Lions (o Queensland Lions de hoje, que segue existindo à parte do Roar)
- **1978 · Brisbane Roar:** [clube = Brisbane Lions] o ogol põe o "Brisbane Roar" na NSL de 1978, mas o Roar só nasceu em 2004 (A-League); a tabela da RSSSF tem o Brisbane Lions (o Queensland Lions de hoje, que segue existindo à parte do Roar)
- **1979 · Brisbane Roar:** [clube = Brisbane Lions] o ogol põe o "Brisbane Roar" na NSL de 1979, mas o Roar só nasceu em 2004 (A-League); a tabela da RSSSF tem o Brisbane Lions (o Queensland Lions de hoje, que segue existindo à parte do Roar)
- **1980 · Brisbane Roar:** [clube = Brisbane Lions] o ogol põe o "Brisbane Roar" na NSL de 1980, mas o Roar só nasceu em 2004 (A-League); a tabela da RSSSF tem o Brisbane Lions (o Queensland Lions de hoje, que segue existindo à parte do Roar)
- **1981 · Brisbane Roar:** [clube = Brisbane Lions] o ogol põe o "Brisbane Roar" na NSL de 1981, mas o Roar só nasceu em 2004 (A-League); a tabela da RSSSF tem o Brisbane Lions (o Queensland Lions de hoje, que segue existindo à parte do Roar)
- **1982 · Brisbane Roar:** [clube = Brisbane Lions] o ogol põe o "Brisbane Roar" na NSL de 1982, mas o Roar só nasceu em 2004 (A-League); a tabela da RSSSF tem o Brisbane Lions (o Queensland Lions de hoje, que segue existindo à parte do Roar)
- **1983 · Brisbane Roar:** [clube = Brisbane Lions] o ogol põe o "Brisbane Roar" na NSL de 1983, mas o Roar só nasceu em 2004 (A-League); a tabela da RSSSF tem o Brisbane Lions (o Queensland Lions de hoje, que segue existindo à parte do Roar)
- **2009/10 · North Queensland Thunder:** [clube = North Queensland Fury] o ogol põe o "North Queensland Thunder" na A-League de 2009/10; quem jogou foi o North Queensland Fury (2009-2011, tabela da RSSSF)
- **2010/11 · North Queensland Thunder:** [clube = North Queensland Fury] o ogol põe o "North Queensland Thunder" na A-League de 2010/11; quem jogou foi o North Queensland Fury (2009-2011, tabela da RSSSF)
- **1983 · Sydney FC:** [clube = Hakoah Sydney City East] o ogol põe o "Sydney FC" (de 2004) na NSL de 1983; a tabela da RSSSF tem o Sydney City (o Hakoah Sydney City East de hoje)

### Identidade dos clubes

Regras em `coleta/aus-1/clubes_aus.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga australiana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome atual do clube (ou o último, se foi desfeito), na grafia da Wikipédia em inglês. Os da Nova
Zelândia entram com o país dele (NZL) e o mesmo nome que o agente da Oceania usa (Wellington Phoenix, Auckland FC).
Homônimo de clube de outro país leva a cidade: "Western United de Melbourne" (há o Western United das Ilhas Salomão;
plano 2.2), "Carlton de Melbourne" e "Western Suburbs de Sydney" (há o Carlton e o Western Suburbs da Nova Zelândia). As grafias curtas da RSSSF ("Sydney", "Newcastle", "Adelaide") dependem da época (POR_ANO).

Identidade (regra D-29 a: na mesma cidade, a troca de nome é o mesmo clube; a compra da vaga e a refundação geram
outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos artigos dos clubes
na Wikipédia em inglês (data/coleta/aus-1/wikipedia/clubes/, consulta de 16/12/2026):
- troca de nome: Hakoah Sydney City East = Eastern Suburbs = Sydney City; South Melbourne = South Melbourne Hellas =
  South Melbourne Lakers; Melbourne Knights = Melbourne Croatia = Melbourne CSC; Sydney United = Sydney Croatia = Sydney
  CSC; Sydney Olympic = UTS Olympic = Olympic Sharks; Marconi Stallions = Marconi Fairfield; Adelaide City = Adelaide
  Juventus (1977, o nome Adelaide City) = Adelaide City Force; West Adelaide = West Adelaide Hellas = Adelaide Sharks;
  Heidelberg United = Fitzroy United Alexander (o "Fitzroy" de 1977 a 1979); Wollongong Wolves = Wollongong City;
  Preston Lions = Preston Makedonia; Falcons 2000 = Morwell Falcons = Gippsland Falcons = Eastern Pride; Brunswick
  Zebras = Brunswick Juventus = Melbourne Zebras; Parramatta FC = Parramatta Melita Eagles ("Melita"); Canberra City =
  Canberra Arrows; Brisbane Strikers = Brisbane United ("founded 1991 as Brisbane United"); Brisbane Roar = Queensland
  Roar; Melbourne City = Melbourne Heart; Newcastle Jets = Newcastle United (NSL de 2000/01 a 2003/04; "founded 1
  August 1999");
- separados: Newcastle KB United (1977-1983) ≠ Newcastle Rosebud United (o Adamstown Rosebuds "took over" a vaga em
  1984) ≠ Newcastle Breakers (1991-2000) ≠ Newcastle Jets; Football Kingz (1999-2004) ≠ New Zealand Knights (2005-2007,
  "replaced" o Kingz) ≠ Wellington Phoenix ≠ Auckland FC; Canberra City ≠ Canberra Cosmos (1995-2001); Parramatta FC ≠
  Parramatta Power (1999-2004); Wollongong Wolves ≠ Wollongong United (o "Wollongong Macedonia"); North Queensland Fury
  (2009-2011) ≠ North Queensland Thunder;
- a confirmar: o "Newcastle United" de 1984 fica com o Rosebud United (que tomou a vaga do KB United em 1984); o
  Brisbane Lions (o Queensland Lions, 1957, ainda em atividade) fica separado do Brisbane Roar (2004), embora o artigo
  do Roar diga "founded 1957 as Hollandia-Inala".
```

## 8. O que não deu para coletar

- **Fora do pacote:** as ligas estaduais, as copas (NSL Cup, FFA Cup / Australia Cup), o Australian Championship, a W-League / A-League Women e os campeonatos de antes de 1977.
- **Edições sem jogos** (3): 1986, 1989/90, 1990/91.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Sem os jogos da fase regular de 1984 a 1995/96 (menos 1987, em parte): a RSSSF só tem as tabelas e a fase final, e o ogol só tem 1977 a 1983 e a A-League; 1986, 1989/90 e 1990/91 sem a página da temporada (só a tabela). Fonte que resolveria: o arquivo da Football Australia, o Ozfootball.net ou os jornais (Trove).
- Diferenças de placar com a matriz da Wikipédia em 1977 e 1983 (listadas em cada edição); 2000/01 com o Carlton fora da tabela e todos os jogos dele dados por 3-0 ao adversário.
- Identidade a confirmar: o Brisbane Lions (Queensland Lions, ainda em atividade) fica separado do Brisbane Roar, embora o artigo do Roar diga "founded 1957 as Hollandia-Inala"; o "Newcastle United" de 1984 fica com o Rosebud United (que tomou a vaga do KB United em 1984).
- Autores dos gols só nos jogos da RSSSF que os têm; sem cartões, estádio e público; o transfermarkt não foi baixado. Fonte que resolveria: o site da A-League (keepup.com.au) ou o FBref.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/aus-1.md`):

- AUS1-001 (alta) B classificação (D-02) — 1984 a 2025/26 (26 temporadas) e 2002/03: D-02 A (22/11): campeão e vice; depois a última fase de liga; depois os eliminados por fase alcançada e, na mesma fase, pelos pontos da campanha toda; números = soma de todos os jogos da edição (a usa-1, MLS, já faz assi
- AUS1-002 (alta) B classificação — 1994/95: Vitória 4, vitória nos pênaltis 2, derrota nos pênaltis 1. RSSSF (aushist, 1994/95): "Melbourne Knights 24 16 2 2 4 56 25 70; Adelaide City 24 16 1 3 4 41 20 69; Sydney United 24 15 3 2 4 34 19 68; Morwell Falcons 24 8 4
- AUS1-003 (media) C jogos (fase final) — 1997/98, 1998/99, 2000/01: As páginas da RSSSF têm a fase final inteira (aus98 9 jogos, aus99 9, aus01 9); o leitor marca os jogos como "fora" porque a seção "Topscorers Regular Season" vem antes da "Finals Series" (em 2000/01, depois do "Minor Se
- AUS1-004 (media) C datas — 1983, 1984, 1985, 1987, 1992/93, 1996/97, 1997/98, 1999/00: A RSSSF de 1996/97 e 1997/98 escreve a data "[11 Oct 96]" (dia, mês, ano de 2 dígitos), que o leitor não lê; o ozfootball dá as datas dos jogos de 1983 a 1993/94 e das rodadas de 1996/97 a 2000/01 (ex.: St George 2-1 API
- AUS1-005 (media) D artilheiros — 1988, 1991/92, 1992/93, 1993/94: Artilheiro da temporada (ozfootball "Top Goalscorers" e infobox da Wikipédia en): 1988 Frank Farina (Marconi) 17; 1991/92 Tim Bredbury (Sydney Olympic) e Kimon Taliadoros (South Melbourne) 15; 1992/93 Francis Awaritefe (
- AUS1-006 (media) B classificação — 1990/91: RSSSF aushist: "Wollongong Makedonia26     3        9      14       23-53   15" (o nome colado no número de jogos); ozfootball: 26 jogos 3-9-14 23-53 15 pts. | SUGESTÃO: 26, 3, 9, 14, 23, 53, 15; fonte: https://www.ozfoo
- AUS1-007 (media) B rebaixados — 1979, 1981, 1984, 1985, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94: RSSSF aushist: "Relegated: Blacktown" (1981), "Relegated: Blacktown and West Adelaide" (1989/90), "Relegated: Sunshine George Cross, Wollongong Makedonia and St. George" (1990/91); ozfootball (notas das tabelas): Sydney 
- AUS1-008 (baixa) B saídas sem nota — várias (1978 a 2024/25): ozfootball 1978: "Western Suburbs amalgamated with APIA Leichhardt"; Wikipédia en NSL: em 1987 "the league dumped 11 teams"; RSSSF aus99: "West Adelaide Sharks withdrew after the season"; Wikipédia en Newcastle Jets: os 
- AUS1-009 (baixa) B classificação (clube excluído) — 2000/01: RSSSF aus01: tabela sem o Carlton e, embaixo, "-.Carlton Blues 8 3 4 1 13- 9 13"; "all matches vs Carlton awarded 3-0 to opponents, also those already played". Regra comum RSA1-006 (pedidos-africa.md): o clube fica no fi
- AUS1-010 (baixa) B punições — 1992/93, 2000/01, 2006/07: Wikipédia en das temporadas (hth_): "Preston Makedonia deducted 4 points for crowd disturbances"; "Eastern Pride were stripped of all their points following a breach of regulations" (também na RSSSF aus01); "Sydney FC we
- AUS1-011 (media) C datas — 2010/11, 2013/14, 2018/19, 2021/22, 2023/24: transfermarkt (gesamtspielplan, fonte nova) e as fontes da coleta; lista em revisao/AUS1/datas_rsssf_tm.txt e comparar_tm.txt. Herdado de THA1-009 / MAS1-007. | SUGESTÃO: as 9 datas das duas fontes que concordam; regra: 
- AUS1-012 (media) C jogos decididos fora de campo — 1979, 1987: ozfootball: "Match awarded to Newcastle KB United 3-0 / Sydney Olympic 3-0 / Heidelberg United 3-0 as South Melbourne fielded an ineligible player (Tony Turner)" (de campo 2-1, 1-0 e 2-2); 1987: "Match awarded to Footscr
- AUS1-013 (baixa) C hora — 1977 a 2025/26 (jogos do ogol): ogol (os JSON da coleta: Brisbane Roar x Melbourne Victory 07/10/2016 "05:50" = 19:50 AEST). | SUGESTÃO: converter para a hora local (AEST/AEDT, AWST em Perth, NZ nos clubes da Nova Zelândia) ou deixar vazia; fonte: http
- AUS1-014 (baixa) A edições (pontos) — 1979: ozfootball e Wikipédia en: "1 bonus point for a win of 4 or more goals" (1979). | SUGESTÃO: pontos_vitoria 2, a regra na observação e o bônus em ajuste_pontos (Marconi +4, Heidelberg +1...); fonte: https://www.ozfootball
- AUS1-015 (baixa) A observação (Premier) — 1984, 1985, 1986, 1989/90, 1990/91, 1998/99, 2000/01: ozfootball (notas das tabelas): "Marconi were crowned 1989/90 National Soccer League Premiers", "Melbourne Croatia were crowned 1990/91 ... Premiers", "South Melbourne were crowned 1984 ... Southern Division Premiers", "
- AUS1-016 (baixa) A formato / fase pós-temporada — 1978, 1979, 1980, 1982, 1987: Wikipédia en (National Soccer League): "In 1978, 1979 (two-legged Grand Final), 1980 and 1982 a finals series was conducted but the winner of the Grand Final did not determine who won the title"; "the league also dispens
- AUS1-017 (baixa) B classificação — 1983: ozfootball (tabela de 1983): APIA 43-36 e West Adelaide 25-37; a Wikipédia en também (43-36 e 25-37): três contra um. | SUGESTÃO: 43 e 37; fonte: https://www.ozfootball.net/ark/NSL/1983/1983NSLTable.html ; mexer em: cole
- AUS1-018 (media) C cobertura (fonte nova) — 1984 a 1993/94; fases finais de 1986, 1989/90, 1990/91: ozfootball.net (Punshon e Stock, fonte "National Soccer League Season Guide"), uma página por temporada com TODOS os jogos: 2.259 da fase regular de 1984 a 1993/94 (data, estádio, árbitro, público, escalações e autores) 
- AUS1-019 (baixa) C datas (sem 3ª fonte) — 1977, 1979, 1981, 1982: ozfootball (Results de 1977, 1979, 1981, 1982). O infobox da Wikipédia en de 1977 fica com o ozfootball em 2 jogos e com o ogol em outros 2: não dá para decidir. | SUGESTÃO: não mudar até uma 3ª fonte (Trove, jornais do 
- AUS1-020 (baixa) C mando (fase final, sem 3ª fonte) — 1984, 1985, 1989, 1992/93: ozfootball dá o outro mando nos 5 (Melbourne Croatia 2-1 Heidelberg em 10/10/1984; Melbourne Croatia 1-2 Preston em 21/08/1985; Melbourne Croatia 2-3 Sydney Olympic em 30/07/1989; Adelaide City 0-1 West Adelaide em 25/04
- AUS1-021 (media) E identidade — 1977 a 1988 (NSL) e 2005/06 em diante: Wikipédia en Brisbane Roar: "founded 1957 as Hollandia-Inala"; "Lions FC entered the A-League as Queensland Roar as a foundation member"; "Queensland Lions ... withdrew their senior men's team from local competition to e
- AUS1-022 (baixa) E identidade — 1991/92 a 1999/00 e 2000/01 em diante: RSSSF aus01: "Newcastle Breakers were renamed Newcastle United"; Wikipédia en Newcastle Jets: "formed in 2000 by Con Constantine from the remnants of the Newcastle Breakers. The Breakers were dissolved when Soccer Austra
- AUS1-023 (baixa) E identidade — 1999/00 a 2003/04 e 2005/06 a 2006/07: Wikipédia en New Zealand Knights: "formed from the Football Kingz Football Club in 2004", "founded 2004 (from disestablished Football Kingz FC)"; Football Kingz: "dissolved 2004 (replaced by New Zealand Knights FC)". | S
- AUS1-024 (baixa) E nome de exibição — 1992/93 a 2000/01: Wikipédia en Falcons 2000 SC: "dissolved = 2001 as Eastern Pride"; "The club was re-established in 2001 as Falcons 2000 and rejoined the Tier 9 Latrobe Valley Soccer League". Pela D-29 a (2), refundação é outro clube; a 
- AUS1-025 (baixa) E identidade (troca no meio da temporada) — 1984: ozfootball 1984: "Adamstown Rosebud took over the running of Newcastle KB United and became Newcastle Rosebud United after round seven"; Wikipédia en KB United: jogou "from 1978 until early in the 1984 season". | SUGESTÃ
- AUS1-029 (baixa) C jogos decididos fora de campo (só uma fonte) — 2021/22: Só a RSSSF (aus2022) diz "awarded"; ogol e transfermarkt dão o placar de campo e nenhum outro registro achado fala de W.O. (o vencedor é o mesmo; mudam só os gols). | SUGESTÃO: confirmar com uma 3ª fonte (aleagues.com.au
- AUS1-031 (media) C mando (RSSSF) — 1998/99, 2000/01, 2001/02: ozfootball (páginas das rodadas, fonte nova) dá o outro mando, com o mesmo placar, nos 10 de 1998/99 e 2000/01 (ex.: Round 12 de 1998/99 "Brisbane Strikers 0-1 South Melbourne", "Wollongong Wolves 1-2 Newcastle Breakers"
- AUS1-032 (media) C datas (cabeçalho de vários dias) — 2000/01 (e 1996/97, 1998/99, 1999/00, 2001/02): RSSSF aus01 e aus99 (o próprio cabeçalho já diz que a data é "14 ou 15"); ozfootball, páginas das rodadas, com a data de cada jogo ("Played (15/10/2000)"). | SUGESTÃO: data do ozfootball quando ela cai dentro dos dias do

## 10. Arquivos e comandos

Código em `coleta/aus-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga australiana no ogol ("liga-australiana") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga australiana para data/coleta/aus-1/rsssf/: a lista de campeões (auschamp.html) e |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/aus-1/wikipedia/: |
| `campeoes.py` | Campeão e vice de cada temporada da liga australiana. |
| `clubes_aus.py` | Identidade dos clubes da liga australiana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube. |
| `explicacoes.py` | Correções e casos especiais da liga australiana, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga australiana, já com o nome de exibição dos clubes (clubes_aus.py). A temporada |
| `importar.py` | Monta o pacote do Campeonato Australiano (aus-1) em data/coleta/aus-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga australiana (data/coleta/aus-1/rsssf/ausNN.html e ausNNNN.html, uma por temporada; a |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/aus-1.md) a partir do pacote e de data/coleta/aus-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/aus-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-aus-1/`.
- Pacote: `data/coleta/aus-1/pacote/`; relatório: `docs/coleta/aus-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/aus-1/baixar_ogol.py
python coleta/aus-1/baixar_rsssf.py
python coleta/aus-1/baixar_wikipedia.py
python coleta/aus-1/importar.py
python coleta/aus-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py aus-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

