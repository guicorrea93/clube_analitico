# Campeonato Australiano (1ª divisão) — coleta de dados

Gerado por `python coleta/aus-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/aus-1/pacote/`.

**Edições:** 49, de 1977 a 2025/26 (escopo aprovado pelo Guilherme em 16/12/2026): National Soccer League (1977 a
2003/04) e A-League (2005/06 em diante); 2004/05 sem liga. Campeão: a lista da RSSSF (`auschamp.html`), o vencedor da
Grand Final desde 1984 (antes, o primeiro da tabela); a melhor campanha da fase regular (Premier) na observação. Vice:
o perdedor da Grand Final (RSSSF e Wikipédia; até 1983, o 2º da tabela). Títulos: Sydney FC 5, Hakoah Sydney City East 4, Marconi Stallions 4, South Melbourne 4, Melbourne Victory 4, Adelaide City 3, Brisbane Roar 3, Central Coast Mariners 3, Sydney Olympic 2, Melbourne Knights 2, Wollongong Wolves 2, Perth Glory 2, Melbourne City 2, West Adelaide 1, St George 1, Brunswick Zebras 1, APIA Leichhardt 1, Brisbane Strikers 1, Newcastle Jets 1, Adelaide United 1, Western United de Melbourne 1, Auckland FC 1.

**Fora do pacote:** as ligas estaduais, as copas (NSL Cup, FFA Cup / Australia Cup), o Australian Championship, a
W-League / A-League Women e os campeonatos de antes de 1977.

**Fontes:** RSSSF (`data/coleta/aus-1/rsssf/`, pasta `tablesa/`: uma página por temporada, menos 1986, 1989/90 e
1990/91, que vêm das tabelas finais `aushist.html`; jogos da fase regular de 1987 em parte e de 1996/97 a 2003/04, e da
fase final de todas); ogol (competição "liga-australiana", jogos da fase regular de 1977 a 1983 e de 2005/06 em diante:
`data/coleta/aus-1/ogol/` e `data/cache/ogol-aus-1/`); Wikipédia em inglês (lista de campeões com o vice, artigos das
temporadas e dos clubes, em `data/coleta/aus-1/wikipedia/`). A ESPN e o transfermarkt não foram usados.

**Clubes:** 55, com o país (os da Nova Zelândia: Football Kingz, New Zealand Knights, Wellington Phoenix e Auckland
FC). Nome atual (ou o último); homônimos de outro país com a cidade (Western United de Melbourne, Carlton de Melbourne,
Western Suburbs de Sydney). Identidade pela regra D-29 a, pelos artigos dos clubes (motivos no
`coleta/aus-1/clubes_aus.py`): trocas de nome (Hakoah Sydney City East = Eastern Suburbs = Sydney City; South Melbourne;
Melbourne Knights = Melbourne Croatia; Sydney United = Sydney Croatia; Brisbane Roar = Queensland Roar; Melbourne City =
Melbourne Heart; Newcastle Jets = o Newcastle United da NSL...); separados: Newcastle KB United, Rosebud United,
Breakers e Jets; Football Kingz e New Zealand Knights; Brisbane Lions e Brisbane Roar.

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação (2000/01:
todos os jogos do Carlton, que desistiu). A fase final em fases próprias ("Eliminatória", "Semifinal maior", "Semifinal
menor", "Preliminar da Grand Final", "Final"...), na ordem das datas; 2002/03 com o "Grupo do título" dos 6 primeiros;
1984 e 1985 com a "Decisão da conferência" e a final nacional em ida e volta. Jogos: do ogol onde ele tem, da RSSSF nos
outros anos; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol discorda da RSSSF ou da matriz da
Wikipédia, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do ogol é a do dia seguinte ou põe
um clube em dois jogos no dia. Correções com prova em `coleta/aus-1/explicacoes.py`. Classificação: o campeão e o vice
em cima, os demais pela tabela da fase regular (1984 a 1986: as duas conferências, pela posição e pelos pontos).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
do ogol contra os da RSSSF e os que ficam contra a matriz da Wikipédia.

**Edições sem os jogos da fase regular:** 12 (1984, 1985, 1986, 1988, 1989, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96).

**Resumo:** 6121 jogos, 280 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1977 | 14 | 182 | 498 | 0 | ogol | Hakoah Sydney City East | Marconi Stallions |
| 1978 | 14 | 182 | 532 | 0 | ogol | West Adelaide | Hakoah Sydney City East |
| 1979 | 14 | 182 | 488 | 0 | ogol | Marconi Stallions | Heidelberg United |
| 1980 | 14 | 182 | 513 | 0 | ogol | Hakoah Sydney City East | Heidelberg United |
| 1981 | 16 | 240 | 626 | 0 | ogol | Hakoah Sydney City East | South Melbourne |
| 1982 | 16 | 240 | 701 | 0 | ogol | Hakoah Sydney City East | St George |
| 1983 | 16 | 240 | 638 | 0 | ogol | St George | Hakoah Sydney City East |
| 1984 | 24 | 14 | 51 | 0 | RSSSF | South Melbourne | Sydney Olympic |
| 1985 | 24 | 14 | 35 | 0 | RSSSF | Brunswick Zebras | Hakoah Sydney City East |
| 1986 | 24 | 0 | 0 | 0 | nenhuma | Adelaide City | Sydney Olympic |
| 1987 | 13 | 30 | 78 | 0 | RSSSF | APIA Leichhardt | Preston Lions |
| 1988 | 14 | 6 | 16 | 16 | RSSSF | Marconi Stallions | Sydney United |
| 1989 | 14 | 6 | 11 | 0 | RSSSF | Marconi Stallions | Sydney Olympic |
| 1989/90 | 14 | 0 | 0 | 0 | nenhuma | Sydney Olympic | Marconi Stallions |
| 1990/91 | 14 | 0 | 0 | 0 | nenhuma | South Melbourne | Melbourne Knights |
| 1991/92 | 14 | 6 | 8 | 8 | RSSSF | Adelaide City | Melbourne Knights |
| 1992/93 | 14 | 9 | 27 | 27 | RSSSF | Marconi Stallions | Adelaide City |
| 1993/94 | 14 | 9 | 24 | 24 | RSSSF | Adelaide City | Melbourne Knights |
| 1994/95 | 13 | 9 | 25 | 21 | RSSSF | Melbourne Knights | Adelaide City |
| 1995/96 | 12 | 9 | 22 | 18 | RSSSF | Melbourne Knights | Marconi Stallions |
| 1996/97 | 14 | 191 | 598 | 5 | RSSSF | Brisbane Strikers | Sydney United |
| 1997/98 | 14 | 182 | 517 | 12 | RSSSF | South Melbourne | Carlton de Melbourne |
| 1998/99 | 15 | 210 | 607 | 0 | RSSSF | South Melbourne | Sydney United |
| 1999/00 | 16 | 279 | 799 | 7 | RSSSF | Wollongong Wolves | Perth Glory |
| 2000/01 | 15 | 244 | 797 | 0 | RSSSF | Wollongong Wolves | South Melbourne |
| 2001/02 | 13 | 165 | 471 | 1 | RSSSF | Sydney Olympic | Perth Glory |
| 2002/03 | 13 | 186 | 572 | 64 | RSSSF | Perth Glory | Sydney Olympic |
| 2003/04 | 13 | 165 | 438 | 27 | RSSSF | Perth Glory | Parramatta Power |
| 2005/06 | 8 | 90 | 244 | 12 | ogol | Sydney FC | Central Coast Mariners |
| 2006/07 | 8 | 90 | 234 | 0 | ogol | Melbourne Victory | Adelaide United |
| 2007/08 | 8 | 90 | 233 | 0 | ogol | Newcastle Jets | Central Coast Mariners |
| 2008/09 | 8 | 90 | 262 | 13 | ogol | Melbourne Victory | Adelaide United |
| 2009/10 | 10 | 142 | 369 | 21 | ogol | Sydney FC | Melbourne Victory |
| 2010/11 | 11 | 172 | 452 | 0 | ogol | Brisbane Roar | Central Coast Mariners |
| 2011/12 | 10 | 142 | 390 | 3 | ogol | Brisbane Roar | Perth Glory |
| 2012/13 | 10 | 140 | 381 | 0 | ogol | Central Coast Mariners | Western Sydney Wanderers |
| 2013/14 | 10 | 140 | 381 | 0 | ogol | Brisbane Roar | Western Sydney Wanderers |
| 2014/15 | 10 | 140 | 417 | 0 | ogol | Melbourne Victory | Sydney FC |
| 2015/16 | 10 | 140 | 444 | 0 | ogol | Adelaide United | Western Sydney Wanderers |
| 2016/17 | 10 | 140 | 419 | 0 | ogol | Sydney FC | Melbourne Victory |
| 2017/18 | 10 | 140 | 422 | 0 | ogol | Melbourne Victory | Newcastle Jets |
| 2018/19 | 10 | 140 | 440 | 0 | ogol | Sydney FC | Perth Glory |
| 2019/20 | 11 | 148 | 431 | 1 | ogol | Sydney FC | Melbourne City |
| 2020/21 | 12 | 161 | 471 | 0 | ogol | Melbourne City | Sydney FC |
| 2021/22 | 12 | 163 | 473 | 0 | ogol | Western United de Melbourne | Melbourne City |
| 2022/23 | 12 | 163 | 500 | 0 | ogol | Central Coast Mariners | Melbourne City |
| 2023/24 | 12 | 169 | 556 | 0 | ogol | Central Coast Mariners | Melbourne Victory |
| 2024/25 | 13 | 176 | 573 | 0 | ogol | Melbourne City | Melbourne Victory |
| 2025/26 | 12 | 163 | 460 | 0 | ogol | Auckland FC | Sydney FC |

## Conferência e observações, edição a edição

### 1977

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- primeira edição da liga nacional; até 1983 o campeão é o primeiro da tabela.
- Wikipédia: 173 placares iguais, 6 diferentes.
- Diferenças: 1977-04-11 West Adelaide 0-1 Western Suburbs de Sydney (Wikipédia 0-3); 1977-05-23 West Adelaide 3-3 St George (Wikipédia 2-0); 1977-06-06 West Adelaide 1-1 South Melbourne (Wikipédia 0-2); 1977-06-27 St George 2-2 Heidelberg United (Wikipédia 1-2); 1977-07-11 St George 2-0 Footscray JUST (Wikipédia 2-2); 1977-07-25 West Adelaide 1-0 Sydney Olympic (Wikipédia 0-4).

### 1978

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Wikipédia: 182 placares iguais, 0 diferentes.

### 1979

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Wikipédia: 181 placares iguais, 1 diferentes.
- Diferenças: 1979-06-24 APIA Leichhardt 1-2 Brisbane City (Wikipédia 1-1).

### 1980

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Wikipédia: 178 placares iguais, 1 diferentes.
- Diferenças: 1980-03-16 Adelaide City 0-0 Brisbane City (Wikipédia 1-1).

### 1981

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.

### 1982

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Wikipédia: 240 placares iguais, 0 diferentes.

### 1983

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Wikipédia: 236 placares iguais, 2 diferentes.
- Diferenças: 1983-03-26 St George 1-1 Preston Lions (Wikipédia 1-2); 1983-04-24 Brisbane City 3-0 South Melbourne (Wikipédia 2-0); tabela, APIA Leichhardt: RSSSF {'jogos': 30, 'vitorias': 11, 'empates': 6, 'derrotas': 13, 'gols_pro': 42, 'gols_contra': 36}, jogos {'jogos': 30, 'vitorias': 11, 'empates': 6, 'derrotas': 13, 'gols_pro': 43, 'gols_contra': 36}; tabela, West Adelaide: RSSSF {'jogos': 30, 'vitorias': 7, 'empates': 12, 'derrotas': 11, 'gols_pro': 25, 'gols_contra': 36}, jogos {'jogos': 30, 'vitorias': 7, 'empates': 12, 'derrotas': 11, 'gols_pro': 25, 'gols_contra': 37}; tabela RSSSF x Wikipédia, APIA Leichhardt: 30 11-6-13 42-36 x 30 11-6-13 43-36; tabela RSSSF x Wikipédia, West Adelaide: 30 7-12-11 25-36 x 30 7-12-11 25-37.

### 1984

- Formato: duas conferências (norte e sul), 24 clubes, e fase final (Grand Final) (sem os jogos da fase regular).
- Jogos: RSSSF.
- duas conferências (norte e sul), cada uma com a sua fase final, e a final nacional em ida e volta.
- melhor campanha da fase regular (Premier): Hakoah Sydney City East; o campeão é o vencedor da Grand Final.

### 1985

- Formato: duas conferências (norte e sul), 24 clubes, e fase final (Grand Final) (sem os jogos da fase regular).
- Jogos: RSSSF.
- duas conferências (norte e sul), cada uma com a sua fase final, e a final nacional em ida e volta.
- melhor campanha da fase regular (Premier): Hakoah Sydney City East; o campeão é o vencedor da Grand Final.

### 1986

- Formato: duas conferências (norte e sul), 24 clubes, e fase final (Grand Final) (sem os jogos da fase regular).
- Jogos: nenhuma.
- duas conferências (norte e sul); a RSSSF não tem a página da temporada (tabela das tabelas finais, aushist.html) e os jogos da fase final não entram.

### 1987

- Formato: pontos corridos, 13 clubes, e fase final (Grand Final) (jogos incompletos).
- Jogos: RSSSF.
- Wikipédia: 29 placares iguais, 1 diferentes.
- Diferenças: None Heidelberg United 3-0 Footscray JUST (Wikipédia 0-3).

### 1988

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final) (sem os jogos da fase regular).
- Jogos: RSSSF.
- melhor campanha da fase regular (Premier): Wollongong Wolves; o campeão é o vencedor da Grand Final.
- Artilheiro: Nastevski (Marconi Stallions), 3.

### 1989

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final) (sem os jogos da fase regular).
- Jogos: RSSSF.

### 1989/90

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final) (sem os jogos da fase regular).
- Jogos: nenhuma.
- a RSSSF não tem a página da temporada (tabela das tabelas finais, aushist.html); sem os jogos.

### 1990/91

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final) (sem os jogos da fase regular).
- Jogos: nenhuma.
- a RSSSF não tem a página da temporada (tabela das tabelas finais, aushist.html); sem os jogos.

### 1991/92

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final) (sem os jogos da fase regular).
- Jogos: RSSSF.
- melhor campanha da fase regular (Premier): Melbourne Knights; o campeão é o vencedor da Grand Final.
- Artilheiro: Veart (Adelaide City), 3.

### 1992/93

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final) (sem os jogos da fase regular).
- Jogos: RSSSF.
- melhor campanha da fase regular (Premier): South Melbourne; o campeão é o vencedor da Grand Final.
- Preston Lions: -4 ponto(s) na tabela (RSSSF; punição ou bônus).
- Artilheiro: S Maxwell (Adelaide City), 3; A Harper (Marconi Stallions), 3; D Mori (Adelaide City), 3.

### 1993/94

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final) (sem os jogos da fase regular).
- Jogos: RSSSF.
- melhor campanha da fase regular (Premier): Melbourne Knights; o campeão é o vencedor da Grand Final.
- Artilheiro: Brad Hassell (Adelaide City), 3.

### 1994/95

- Formato: pontos corridos, 13 clubes, e fase final (Grand Final) (sem os jogos da fase regular).
- Jogos: RSSSF.
- tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira).

### 1995/96

- Formato: pontos corridos, 12 clubes, e fase final (Grand Final) (sem os jogos da fase regular).
- Jogos: RSSSF.
- melhor campanha da fase regular (Premier): Marconi Stallions; o campeão é o vencedor da Grand Final.

### 1996/97

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final).
- Jogos: RSSSF.
- melhor campanha da fase regular (Premier): Sydney United; o campeão é o vencedor da Grand Final.

### 1997/98

- Formato: pontos corridos, 14 clubes, e fase final (Grand Final).
- Jogos: RSSSF.
- Diferenças: tabela, Sydney Olympic: RSSSF {'jogos': 26, 'vitorias': 10, 'empates': 5, 'derrotas': 11, 'gols_pro': 37, 'gols_contra': 43}, jogos {'jogos': 26, 'vitorias': 9, 'empates': 5, 'derrotas': 12, 'gols_pro': 36, 'gols_contra': 44}; tabela, Newcastle Breakers: RSSSF {'jogos': 26, 'vitorias': 4, 'empates': 9, 'derrotas': 13, 'gols_pro': 30, 'gols_contra': 50}, jogos {'jogos': 26, 'vitorias': 5, 'empates': 9, 'derrotas': 12, 'gols_pro': 31, 'gols_contra': 49}.

### 1998/99

- Formato: pontos corridos, 15 clubes, e fase final (Grand Final).
- Jogos: RSSSF.

### 1999/00

- Formato: pontos corridos, 16 clubes, e fase final (Grand Final).
- Jogos: RSSSF.
- melhor campanha da fase regular (Premier): Perth Glory; o campeão é o vencedor da Grand Final.

### 2000/01

- Formato: pontos corridos, 15 clubes, e fase final (Grand Final).
- Jogos: RSSSF.
- O Carlton desistiu depois da rodada 8 e o Eastern Pride (Falcons 2000) também saiu no meio da temporada; a RSSSF dá todos os jogos do Carlton como 3-0 para o adversário ("all matches vs Carlton awarded 3-0 to opponents") e tira o Carlton da tabela; os jogos ficam como "awd".
- Falcons 2000: -20 ponto(s) na tabela (RSSSF; punição ou bônus).

### 2001/02

- Formato: pontos corridos, 13 clubes, e fase final (Grand Final).
- Jogos: RSSSF.
- melhor campanha da fase regular (Premier): Perth Glory; o campeão é o vencedor da Grand Final.

### 2002/03

- Formato: pontos corridos, 13 clubes, grupo dos 6 primeiros e Grand Final.
- Jogos: RSSSF.
- depois da fase regular, os 6 primeiros jogaram um grupo em turno e returno ("Championship Playoff") e os 2 primeiros dele, a Grand Final.
- melhor campanha da fase regular (Premier): Sydney Olympic; o campeão é o vencedor da Grand Final.

### 2003/04

- Formato: pontos corridos, 13 clubes, e fase final (Grand Final).
- Jogos: RSSSF.

### 2005/06

- Formato: pontos corridos, 8 clubes, e fase final (Grand Final).
- Jogos: ogol.
- melhor campanha da fase regular (Premier): Adelaide United; o campeão é o vencedor da Grand Final.
- RSSSF: 84 placares iguais, 0 diferentes.

### 2006/07

- Formato: pontos corridos, 8 clubes, e fase final (Grand Final).
- Jogos: ogol.
- Sydney FC: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- RSSSF: 84 placares iguais, 0 diferentes.

### 2007/08

- Formato: pontos corridos, 8 clubes, e fase final (Grand Final).
- Jogos: ogol.
- melhor campanha da fase regular (Premier): Central Coast Mariners; o campeão é o vencedor da Grand Final.
- RSSSF: 84 placares iguais, 0 diferentes.

### 2008/09

- Formato: pontos corridos, 8 clubes, e fase final (Grand Final).
- Jogos: ogol.
- 14 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 84 placares iguais, 0 diferentes.

### 2009/10

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- 4 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 135 placares iguais, 0 diferentes.

### 2010/11

- Formato: pontos corridos, 11 clubes, e fase final (Grand Final).
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 165 placares iguais, 0 diferentes.

### 2011/12

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- melhor campanha da fase regular (Premier): Central Coast Mariners; o campeão é o vencedor da Grand Final.

### 2012/13

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- melhor campanha da fase regular (Premier): Western Sydney Wanderers; o campeão é o vencedor da Grand Final.
- RSSSF: 135 placares iguais, 0 diferentes.

### 2013/14

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 135 placares iguais, 0 diferentes.

### 2014/15

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- RSSSF: 134 placares iguais, 0 diferentes.

### 2015/16

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- RSSSF: 135 placares iguais, 0 diferentes.

### 2016/17

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- RSSSF: 135 placares iguais, 0 diferentes.

### 2017/18

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- melhor campanha da fase regular (Premier): Sydney FC; o campeão é o vencedor da Grand Final.
- RSSSF: 135 placares iguais, 0 diferentes.

### 2018/19

- Formato: pontos corridos, 10 clubes, e fase final (Grand Final).
- Jogos: ogol.
- melhor campanha da fase regular (Premier): Perth Glory; o campeão é o vencedor da Grand Final.
- RSSSF: 135 placares iguais, 0 diferentes.

### 2019/20

- Formato: pontos corridos, 11 clubes, e fase final (Grand Final).
- Jogos: ogol.
- temporada parada pela covid de março a julho de 2020 e terminada em agosto.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 143 placares iguais, 0 diferentes.

### 2020/21

- Formato: pontos corridos, 12 clubes, e fase final (Grand Final).
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 156 placares iguais, 0 diferentes.

### 2021/22

- Formato: pontos corridos, 12 clubes, e fase final (Grand Final).
- Jogos: ogol.
- 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- melhor campanha da fase regular (Premier): Melbourne City; o campeão é o vencedor da Grand Final.
- RSSSF: 154 placares iguais, 0 diferentes.

### 2022/23

- Formato: pontos corridos, 12 clubes, e fase final (Grand Final).
- Jogos: ogol.
- melhor campanha da fase regular (Premier): Melbourne City; o campeão é o vencedor da Grand Final.
- RSSSF: 156 placares iguais, 0 diferentes.

### 2023/24

- Formato: pontos corridos, 12 clubes, e fase final (Grand Final).
- Jogos: ogol.
- 3 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 162 placares iguais, 0 diferentes.

### 2024/25

- Formato: pontos corridos, 13 clubes, e fase final (Grand Final).
- Jogos: ogol.
- melhor campanha da fase regular (Premier): Auckland FC; o campeão é o vencedor da Grand Final.
- RSSSF: 169 placares iguais, 0 diferentes.

### 2025/26

- Formato: pontos corridos, 12 clubes, e fase final (Grand Final).
- Jogos: ogol.
- melhor campanha da fase regular (Premier): Newcastle Jets; o campeão é o vencedor da Grand Final.
