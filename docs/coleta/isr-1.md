# Campeonato Israelense — coleta de dados

Gerado por `python coleta/isr-1/importar.py`. Pacote em `data/coleta/isr-1/pacote/`.

**Edições:** 74: os campeões do Estado de Israel, a Israeli League (1949/50), a Liga Alef (1951/52 a 1954/55), a Liga Leumit (1955/56 a 1998/99) e a Israeli Premier League (desde 1999/00); sem campeonato em 1950/51 e 1952/53; 1966/68, uma edição de duas temporadas. Ficam de fora a Liga da Palestina (1931/32 a 1946/47, no Mandato Britânico), as barragens com a 2ª divisão e 2026/27.

**Total:** 16314 jogos (8355 com data, 5580 com a hora local), 40670 gols, 51 clubes. ESPN de 2016/17 a 2024/25 (os lances, com os autores dos gols e os cartões, só em 2020/21).

**Hora:** a hora local de Israel (PE-T1, `coleta/comum-europa/fuso.py`): 3439 pelo ogol e 2141 pela ESPN (2106 delas iguais à do ogol). Ordem da PE-57 (Guilherme, 25/12/2026): duas fontes que concordam valem contra uma; sem isso, a ESPN, depois o football-data (que não tem a liga), depois o ogol. A ESPN e o ogol dão horas diferentes em 29 jogos (fica a da ESPN; lista nas ocorrências da temporada). A hora desconhecida do ogol e a hora local antes das 08:00 não entram.

**W.O. pela nota (item 4 do parecer de 26/12/2026, fora_de_campo.py):** 3 jogos cuja nota (da matriz da Wikipédia ou da RSSSF) diz que o resultado foi dado fora de campo ganham a marca "awd", com "W.O.: vitória dada ao ..." na observação (o placar fica o da matriz, que as tabelas contam): 1954/55 3.

**Fontes:**
- ogol (zerozero, "liga-israelita"): base dos jogos desde 1985/86, com data, hora (no horário de Brasília; no pacote, a hora local de Israel) e rodada (as edições de antes vêm vazias); calendários em `data/cache/ogol-isr-1/`;
- Wikipédia (en): matriz de resultados (base dos jogos de 1949/50 a 1984/85, sem datas; depois, conferência jogo a jogo) e tabelas (ordem oficial, punições, notas);
- RSSSF: as tabelas (israhist.html até 1987/88 e a página de cada temporada), a lista de campeões (israchamp.html) e a de artilheiros (isratops.html);
- ESPN ("isr.1"): estádio, público e, em 2020/21, os gols e os cartões.

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Pontos 2-1-0 até 1981/82 e 3-1-0 desde 1982/83. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (a matriz tem blocos de três e quatro turnos que às vezes trocam clubes). Quando a matriz não fecha com as tabelas, a classificação fica com os números publicados. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo.

**Formatos:** pontos corridos em dois, três ou quatro turnos; desde 2009/10, fase regular e depois os grupos do título e de rebaixamento (em 2009/10 e 2010/11 com a metade dos pontos da fase regular).

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 115 tabelas, confronto direto em 2, número de vitórias em 2).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1949/50 | 13 | 156 | 674 | 0 | 0 / 2 | Maccabi Tel Aviv | Hapoel Petah Tikva -1 pontos; Beitar Tel Aviv -1 pontos |
| 1951/52 | 12 | 132 | 484 | 0 | 2 / 0 | Maccabi Tel Aviv | — |
| 1953/54 | 12 | 132 | 405 | 0 | 1 / 1 | Maccabi Tel Aviv | — |
| 1954/55 | 14 | 182 | 677 | 0 | 2 / 0 | Hapoel Petah Tikva | — |
| 1955/56 | 12 | 132 | 462 | 0 | 0 / 2 | Maccabi Tel Aviv | — |
| 1956/57 | 10 | 90 | 293 | 0 | 1 / 1 | Hapoel Tel Aviv | — |
| 1957/58 | 12 | 132 | 380 | 0 | 2 / 0 | Maccabi Tel Aviv | — |
| 1958/59 | 12 | 132 | 375 | 0 | 2 / 0 | Hapoel Petah Tikva | — |
| 1959/60 | 12 | 132 | 416 | 0 | 2 / 0 | Hapoel Petah Tikva | — |
| 1960/61 | 12 | 132 | 357 | 0 | 2 / 0 | Hapoel Petah Tikva | — |
| 1961/62 | 12 | 132 | 360 | 0 | 0 / 2 | Hapoel Petah Tikva | — |
| 1962/63 | 12 | 132 | 329 | 0 | 0 / 2 | Hapoel Petah Tikva | — |
| 1963/64 | 15 | 210 | 589 | 0 | 2 / 0 | Hapoel Ramat Gan Givatayim | — |
| 1964/65 | 16 | 240 | 654 | 0 | 0 / 2 | Hakoah Amidar Ramat Gan | — |
| 1965/66 | 16 | 240 | 546 | 0 | 0 / 2 | Hapoel Tel Aviv | — |
| 1966/68 | 16 | 480 | 1041 | 0 | 0 / 2 | Maccabi Tel Aviv | — |
| 1968/69 | 16 | 240 | 568 | 0 | 2 / 0 | Hapoel Tel Aviv | — |
| 1969/70 | 16 | 240 | 472 | 0 | 0 / 2 | Maccabi Tel Aviv | — |
| 1970/71 | 16 | 240 | 467 | 0 | 2 / 0 | Maccabi Netanya | — |
| 1971/72 | 16 | 240 | 483 | 0 | 2 / 0 | Maccabi Tel Aviv | — |
| 1972/73 | 16 | 240 | 513 | 0 | 2 / 0 | Hakoah Amidar Ramat Gan | — |
| 1973/74 | 16 | 240 | 468 | 0 | 0 / 2 | Maccabi Netanya | — |
| 1974/75 | 16 | 240 | 463 | 0 | 2 / 0 | Hapoel Be'er Sheva | — |
| 1975/76 | 18 | 306 | 608 | 0 | 2 / 0 | Hapoel Be'er Sheva | — |
| 1976/77 | 16 | 240 | 492 | 0 | 0 / 2 | Maccabi Tel Aviv | — |
| 1977/78 | 14 | 182 | 404 | 0 | 2 / 0 | Maccabi Netanya | — |
| 1978/79 | 16 | 240 | 515 | 0 | 0 / 2 | Maccabi Tel Aviv | Hapoel Rishon LeZion -2 pontos |
| 1979/80 | 16 | 240 | 462 | 0 | 2 / 0 | Maccabi Netanya | — |
| 1980/81 | 16 | 240 | 510 | 0 | 0 / 2 | Hapoel Tel Aviv | — |
| 1981/82 | 16 | 240 | 508 | 0 | 2 / 0 | Hapoel Kfar Saba | — |
| 1982/83 | 16 | 240 | 473 | 0 | 2 / 0 | Maccabi Netanya | — |
| 1983/84 | 16 | 240 | 569 | 0 | 0 / 2 | Maccabi Haifa | — |
| 1984/85 | 16 | 240 | 537 | 0 | 2 / 0 | Maccabi Haifa | — |
| 1985/86 | 16 | 240 | 551 | 0 | 2 / 1 | Maccabi Haifa | — |
| 1986/87 | 16 | 240 | 522 | 0 | 2 / 0 | Beitar Jerusalem | — |
| 1987/88 | 14 | 225 | 518 | 0 | 5 / 0 | Hapoel Tel Aviv | — |
| 1988/89 | 14 | 225 | 477 | 0 | 4 / 1 | Maccabi Haifa | Maccabi Haifa -2 pontos; Hapoel Petah Tikva -2 pontos; Hapoel Jerusalem -1 pontos; Maccabi Tel Aviv -2 pontos; Hapoel Tzafririm Holon -2 pontos; Hapoel Tel Aviv -4 pontos |
| 1989/90 | 12 | 192 | 395 | 0 | 5 / 0 | Bnei Yehuda Tel Aviv | — |
| 1990/91 | 12 | 192 | 478 | 0 | 5 / 0 | Maccabi Haifa | — |
| 1991/92 | 12 | 192 | 532 | 0 | 5 / 0 | Maccabi Tel Aviv | — |
| 1992/93 | 12 | 198 | 601 | 0 | 2 / 0 | Beitar Jerusalem | — |
| 1993/94 | 14 | 273 | 788 | 0 | 2 / 0 | Maccabi Haifa | — |
| 1994/95 | 16 | 240 | 706 | 0 | 1 / 0 | Maccabi Tel Aviv | — |
| 1995/96 | 16 | 240 | 664 | 0 | 1 / 0 | Maccabi Tel Aviv | — |
| 1996/97 | 16 | 240 | 575 | 0 | 1 / 0 | Beitar Jerusalem | — |
| 1997/98 | 16 | 240 | 650 | 0 | 1 / 0 | Beitar Jerusalem | Hapoel Ironi Ashkelon -2 pontos |
| 1998/99 | 16 | 240 | 745 | 0 | 1 / 0 | Hapoel Haifa | — |
| 1999/00 | 14 | 273 | 754 | 0 | 1 / 0 | Hapoel Tel Aviv | Maccabi Tel Aviv -4 pontos |
| 2000/01 | 12 | 228 | 617 | 0 | 0 / 2 | Maccabi Haifa | Beitar Jerusalem -1 pontos |
| 2001/02 | 12 | 198 | 524 | 0 | 0 / 1 | Maccabi Haifa | — |
| 2002/03 | 12 | 198 | 581 | 0 | 1 / 0 | Maccabi Tel Aviv | Hapoel Kfar Saba -3 pontos |
| 2003/04 | 12 | 198 | 492 | 0 | 1 / 1 | Maccabi Haifa | Maccabi Ahi Nazareth -3 pontos |
| 2004/05 | 12 | 198 | 505 | 0 | 2 / 0 | Maccabi Haifa | — |
| 2005/06 | 12 | 198 | 483 | 0 | 1 / 1 | Maccabi Haifa | — |
| 2006/07 | 12 | 198 | 492 | 0 | 2 / 0 | Beitar Jerusalem | Maccabi Tel Aviv -2 pontos; Hapoel Petah Tikva -3 pontos |
| 2007/08 | 12 | 198 | 459 | 0 | 2 / 0 | Beitar Jerusalem | — |
| 2008/09 | 12 | 198 | 432 | 0 | 2 / 0 | Maccabi Haifa | Beitar Jerusalem -3 pontos |
| 2009/10 | 16 | 261 | 682 | 0 | 6 / 0 | Hapoel Tel Aviv | Hapoel Tel Aviv -35 pontos; Maccabi Haifa -38 pontos; Maccabi Tel Aviv -26 pontos; Bnei Yehuda Tel Aviv -22 pontos; Beitar Jerusalem -23 pontos; F.C. Ashdod -21 pontos; Bnei Sakhnin -20 pontos; Maccabi Petah Tikva -17 pontos; Hapoel Be'er Sheva -20 pontos; Maccabi Netanya -18 pontos |
| 2010/11 | 16 | 261 | 689 | 0 | 6 / 0 | Maccabi Haifa | Hapoel Ramat Gan Givatayim -4 pontos; Maccabi Haifa -35 pontos; Hapoel Tel Aviv -32 pontos; Maccabi Tel Aviv -25 pontos; Bnei Yehuda Tel Aviv -24 pontos; Hapoel Ironi Kiryat Shmona -24 pontos; Maccabi Netanya -22 pontos; Maccabi Petah Tikva -21 pontos; Hapoel Acre -20 pontos; Hapoel Be'er Sheva -19 pontos; Hapoel Haifa -22 pontos |
| 2011/12 | 16 | 296 | 746 | 0 | 0 / 6 | Hapoel Ironi Kiryat Shmona | Hapoel Tel Aviv -3 pontos; Bnei Sakhnin -2 pontos; Beitar Jerusalem -2 pontos; Hapoel Petah Tikva -9 pontos; Maccabi Petah Tikva -3 pontos |
| 2012/13 | 14 | 240 | 608 | 0 | 5 / 1 | Maccabi Tel Aviv | — |
| 2013/14 | 14 | 240 | 606 | 0 | 0 / 6 | Maccabi Tel Aviv | — |
| 2014/15 | 14 | 240 | 604 | 0 | 5 / 1 | Maccabi Tel Aviv | Maccabi Tel Aviv -2 pontos; Hapoel Tel Aviv -2 pontos; Beitar Jerusalem -1 pontos |
| 2015/16 | 14 | 240 | 552 | 0 | 5 / 1 | Hapoel Be'er Sheva | Beitar Jerusalem -2 pontos |
| 2016/17 | 14 | 240 | 524 | 0 | 6 / 0 | Hapoel Be'er Sheva | Hapoel Tel Aviv -9 pontos |
| 2017/18 | 14 | 240 | 622 | 0 | 6 / 0 | Hapoel Be'er Sheva | Hapoel Acre -2 pontos |
| 2018/19 | 14 | 240 | 599 | 0 | 6 / 0 | Maccabi Tel Aviv | — |
| 2019/20 | 14 | 240 | 565 | 0 | 6 / 0 | Maccabi Tel Aviv | — |
| 2020/21 | 14 | 240 | 561 | 301 | 6 / 0 | Maccabi Haifa | — |
| 2021/22 | 14 | 240 | 593 | 0 | 6 / 0 | Maccabi Haifa | — |
| 2022/23 | 14 | 240 | 634 | 0 | 6 / 0 | Maccabi Haifa | Maccabi Haifa -3 pontos; Hapoel Be'er Sheva -3 pontos; Beitar Jerusalem -3 pontos; Hapoel Tel Aviv -1 pontos |
| 2023/24 | 14 | 240 | 610 | 0 | 6 / 0 | Maccabi Tel Aviv | Maccabi Haifa -2 pontos; Bnei Sakhnin -1 pontos; Hapoel Tel Aviv -1 pontos; Beitar Jerusalem -5 pontos |
| 2024/25 | 14 | 240 | 668 | 0 | 3 / 3 | Maccabi Tel Aviv | Hapoel Be'er Sheva -2 pontos; Maccabi Haifa -1 pontos; Bnei Sakhnin -1 pontos; Beitar Jerusalem -1 pontos |
| 2025/26 | 14 | 240 | 712 | 0 | 5 / 1 | Hapoel Be'er Sheva | Hapoel Tel Aviv -2 pontos; Ironi Tiberias -8 pontos |

## Conferência e ocorrências, temporada a temporada

### 1949/50

- tabela da Wikipédia x jogos — Maccabi Tel Aviv tabela [24, 21, 1, 2, 103, 18, 43] jogos [24, 21, 1, 2, 102, 18, 43]
- tabela da Wikipédia x jogos — Maccabi Petah Tikva tabela [24, 13, 5, 6, 84, 47, 31] jogos [24, 13, 5, 6, 84, 46, 31]
- tabela da Wikipédia x jogos — Maccabi Rehovot tabela [24, 11, 2, 11, 52, 41, 24] jogos [24, 11, 2, 11, 52, 40, 24]
- tabela da Wikipédia x jogos — Maccabi Rishon LeZion tabela [24, 3, 2, 19, 20, 111, 8] jogos [24, 3, 2, 19, 20, 112, 8]
- tabela da RSSSF x jogos — Maccabi Tel Aviv tabela [24, 21, 1, 2, 103, 18, 43] jogos [24, 21, 1, 2, 102, 18, 43]
- tabela da RSSSF x jogos — Hapoel Petah Tikva tabela [23, 15, 3, 5, 62, 31, 33] jogos [24, 15, 4, 5, 63, 31, 33] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Maccabi Petah Tikva tabela [24, 13, 5, 6, 91, 46, 31] jogos [24, 13, 5, 6, 84, 46, 31]
- tabela da RSSSF x jogos — Beitar Tel Aviv tabela [23, 12, 2, 9, 57, 41, 26] jogos [24, 12, 3, 9, 57, 41, 26] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Maccabi Rehovot tabela [24, 11, 2, 11, 53, 41, 24] jogos [24, 11, 2, 11, 52, 40, 24]
- tabela da RSSSF x jogos — Maccabi Netanya tabela [24, 7, 3, 14, 42, 73, 17] jogos [24, 7, 3, 14, 43, 73, 17] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Hapoel Ramat Gan Givatayim tabela [24, 8, 0, 16, 47, 64, 16] jogos [24, 8, 0, 16, 47, 62, 16] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Hapoel Rishon LeZion tabela [24, 6, 2, 16, 28, 63, 14] jogos [24, 6, 2, 16, 27, 65, 14] (a tabela da Wikipédia fecha com os jogos)
- os jogos da matriz não fecham com as tabelas publicadas em 1 clubes: a classificação final fica com os números publicados (observação na linha)

### 1951/52

- sem ocorrências

### 1953/54

- tabela da RSSSF x jogos — Maccabi Petah Tikva tabela [22, 13, 6, 3, 51, 21, 32] jogos [22, 13, 6, 3, 50, 22, 32] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Maccabi Haifa tabela [22, 8, 3, 11, 25, 52, 19] jogos [22, 8, 3, 11, 26, 51, 19] (a tabela da Wikipédia fecha com os jogos)

### 1954/55

- rebaixados (Beitar Jerusalem, Hapoel Balfouria, Hapoel Hadera) diferentes da marca da Wikipédia (Hapoel Balfouria, Hapoel Hadera)

### 1955/56

- tabela da Wikipédia x jogos — Maccabi Tel Aviv tabela [22, 13, 6, 3, 47, 16, 32] jogos [22, 12, 6, 4, 44, 19, 30]
- tabela da Wikipédia x jogos — Hapoel Tel Aviv tabela [22, 12, 5, 5, 49, 29, 29] jogos [22, 13, 5, 4, 52, 25, 31]
- tabela da Wikipédia x jogos — Maccabi Petah Tikva tabela [22, 10, 7, 5, 43, 34, 27] jogos [22, 10, 7, 5, 47, 34, 27] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Maccabi Haifa tabela [22, 11, 3, 8, 53, 27, 25] jogos [22, 11, 3, 8, 51, 29, 25] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Beitar Tel Aviv tabela [22, 10, 0, 12, 41, 48, 20] jogos [22, 9, 0, 13, 39, 45, 18]
- tabela da Wikipédia x jogos — Maccabi Jaffa tabela [22, 6, 5, 11, 39, 44, 17] jogos [22, 6, 5, 11, 38, 48, 17]
- tabela da Wikipédia x jogos — Maccabi Rehovot tabela [22, 6, 1, 15, 25, 62, 13] jogos [22, 6, 1, 15, 25, 64, 13] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Hapoel Kfar Saba tabela [22, 3, 6, 13, 20, 48, 12] jogos [22, 4, 6, 12, 21, 45, 14]
- tabela da RSSSF x jogos — Maccabi Tel Aviv tabela [22, 13, 6, 3, 47, 16, 32] jogos [22, 12, 6, 4, 44, 19, 30]
- tabela da RSSSF x jogos — Hapoel Tel Aviv tabela [22, 12, 5, 5, 49, 29, 29] jogos [22, 13, 5, 4, 52, 25, 31]
- tabela da RSSSF x jogos — Beitar Tel Aviv tabela [22, 10, 0, 12, 42, 44, 20] jogos [22, 9, 0, 13, 39, 45, 18]
- tabela da RSSSF x jogos — Maccabi Jaffa tabela [22, 6, 5, 11, 39, 48, 17] jogos [22, 6, 5, 11, 38, 48, 17]
- tabela da RSSSF x jogos — Hapoel Kfar Saba tabela [22, 3, 6, 13, 20, 48, 12] jogos [22, 4, 6, 12, 21, 45, 14]
- os jogos da matriz não fecham com as tabelas publicadas em 3 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 7 posições (ex.: ['Maccabi Tel Aviv', 'Hapoel Petah Tikva'])

### 1956/57

- tabela da RSSSF x jogos — Hapoel Petah Tikva tabela [18, 10, 4, 2, 42, 25, 24] jogos [18, 10, 4, 4, 42, 25, 24] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Maccabi Netanya tabela [18, 6, 2, 10, 20, 27, 14] jogos [18, 5, 4, 9, 20, 27, 14] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Maccabi Jaffa tabela [18, 4, 2, 14, 19, 39, 10] jogos [18, 4, 2, 12, 19, 39, 10] (a tabela da Wikipédia fecha com os jogos)

### 1957/58

- sem ocorrências

### 1958/59

- sem ocorrências

### 1959/60

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Maccabi Petah Tikva', 'Beitar Tel Aviv'])

### 1960/61

- sem ocorrências

### 1961/62

- tabela da Wikipédia x jogos — Hapoel Tiberias tabela [22, 11, 3, 8, 43, 31, 25] jogos [22, 11, 3, 8, 43, 30, 25]
- tabela da Wikipédia x jogos — Hapoel Haifa tabela [22, 8, 6, 8, 34, 27, 22] jogos [22, 8, 6, 8, 33, 27, 22]
- tabela da Wikipédia x jogos — Maccabi Netanya tabela [22, 4, 5, 13, 23, 41, 13] jogos [22, 4, 5, 13, 22, 40, 13]
- tabela da RSSSF x jogos — Hapoel Tiberias tabela [22, 11, 3, 8, 43, 31, 25] jogos [22, 11, 3, 8, 43, 30, 25]
- tabela da RSSSF x jogos — Hapoel Haifa tabela [22, 8, 6, 8, 34, 27, 22] jogos [22, 8, 6, 8, 33, 27, 22]
- tabela da RSSSF x jogos — Maccabi Netanya tabela [22, 4, 5, 13, 23, 41, 13] jogos [22, 4, 5, 13, 22, 40, 13]
- os jogos da matriz não fecham com as tabelas publicadas em 3 clubes: a classificação final fica com os números publicados (observação na linha)

### 1962/63

- tabela da Wikipédia x jogos — Maccabi Jaffa tabela [22, 10, 4, 8, 36, 27, 24] jogos [22, 10, 5, 7, 35, 24, 25]
- tabela da Wikipédia x jogos — Shimshon Tel Aviv tabela [22, 9, 6, 7, 32, 33, 24] jogos [22, 9, 6, 7, 32, 32, 24]
- tabela da Wikipédia x jogos — Maccabi Petah Tikva tabela [22, 7, 5, 10, 22, 31, 19] jogos [22, 6, 6, 10, 18, 30, 18]
- tabela da RSSSF x jogos — Maccabi Jaffa tabela [22, 10, 4, 8, 35, 24, 24] jogos [22, 10, 5, 7, 35, 24, 25]
- tabela da RSSSF x jogos — Shimshon Tel Aviv tabela [22, 9, 6, 7, 32, 33, 24] jogos [22, 9, 6, 7, 32, 32, 24]
- tabela da RSSSF x jogos — Maccabi Petah Tikva tabela [22, 6, 5, 11, 19, 30, 17] jogos [22, 6, 6, 10, 18, 30, 18]
- os jogos da matriz não fecham com as tabelas publicadas em 1 clubes: a classificação final fica com os números publicados (observação na linha)

### 1963/64

- sem ocorrências

### 1964/65

- tabela da Wikipédia x jogos — Hapoel Tel Aviv tabela [30, 15, 6, 9, 48, 30, 36] jogos [30, 14, 8, 8, 48, 30, 36]
- tabela da Wikipédia x jogos — Hapoel Ramat Gan Givatayim tabela [30, 12, 6, 12, 34, 34, 30] jogos [30, 12, 6, 12, 33, 33, 30]
- tabela da Wikipédia x jogos — Beitar Tel Aviv tabela [30, 10, 7, 13, 33, 39, 27] jogos [30, 10, 7, 13, 32, 38, 27]
- tabela da Wikipédia x jogos — Hapoel Tiberias tabela [30, 6, 7, 17, 34, 69, 19] jogos [30, 7, 5, 18, 34, 69, 19]
- tabela da RSSSF x jogos — Hapoel Tel Aviv tabela [30, 15, 6, 9, 48, 30, 36] jogos [30, 14, 8, 8, 48, 30, 36]
- tabela da RSSSF x jogos — Hapoel Ramat Gan Givatayim tabela [30, 12, 6, 12, 34, 34, 30] jogos [30, 12, 6, 12, 33, 33, 30]
- tabela da RSSSF x jogos — Beitar Tel Aviv tabela [30, 10, 7, 13, 33, 39, 27] jogos [30, 10, 7, 13, 32, 38, 27]
- tabela da RSSSF x jogos — Hapoel Tiberias tabela [30, 6, 7, 17, 34, 69, 19] jogos [30, 7, 5, 18, 34, 69, 19]
- os jogos da matriz não fecham com as tabelas publicadas em 4 clubes: a classificação final fica com os números publicados (observação na linha)

### 1965/66

- tabela da Wikipédia x jogos — Hapoel Petah Tikva tabela [30, 10, 14, 6, 42, 29, 34] jogos [30, 11, 13, 6, 43, 27, 35]
- tabela da Wikipédia x jogos — Maccabi Jaffa tabela [30, 9, 10, 11, 33, 41, 28] jogos [30, 9, 9, 12, 31, 42, 27]
- tabela da RSSSF x jogos — Hapoel Petah Tikva tabela [30, 10, 14, 6, 42, 29, 34] jogos [30, 11, 13, 6, 43, 27, 35]
- tabela da RSSSF x jogos — Maccabi Jaffa tabela [30, 9, 10, 11, 33, 41, 28] jogos [30, 9, 9, 12, 31, 42, 27]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (vitorias) difere em 5 posições (ex.: ['Maccabi Tel Aviv', 'Hapoel Petah Tikva'])

### 1966/68

- tabela da Wikipédia x jogos — Hapoel Be'er Sheva tabela [60, 21, 18, 21, 71, 62, 60] jogos [60, 21, 18, 21, 72, 63, 60]
- tabela da RSSSF x jogos — Hapoel Be'er Sheva tabela [60, 21, 18, 21, 71, 62, 60] jogos [60, 21, 18, 21, 72, 63, 60]
- os jogos da matriz não fecham com as tabelas publicadas em 1 clubes: a classificação final fica com os números publicados (observação na linha)

### 1968/69

- sem ocorrências

### 1969/70

- tabela da Wikipédia x jogos — Hapoel Jerusalem tabela [30, 10, 10, 10, 35, 37, 30] jogos [30, 10, 10, 10, 34, 37, 30]
- tabela da Wikipédia x jogos — Beitar Tel Aviv tabela [30, 8, 13, 9, 28, 34, 29] jogos [30, 8, 13, 9, 28, 33, 29]
- tabela da RSSSF x jogos — Hapoel Jerusalem tabela [30, 10, 10, 10, 35, 37, 30] jogos [30, 10, 10, 10, 34, 37, 30]
- tabela da RSSSF x jogos — Beitar Tel Aviv tabela [30, 8, 13, 9, 28, 34, 29] jogos [30, 8, 13, 9, 28, 33, 29]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Hakoah Amidar Ramat Gan', 'Beitar Tel Aviv'])

### 1970/71

- sem ocorrências

### 1971/72

- sem ocorrências

### 1972/73

- sem ocorrências

### 1973/74

- tabela da Wikipédia x jogos — Hapoel Kfar Saba tabela [30, 10, 11, 9, 31, 26, 31] jogos [30, 10, 11, 9, 32, 26, 31]
- tabela da Wikipédia x jogos — Hapoel Tel Aviv tabela [30, 7, 12, 11, 25, 24, 26] jogos [30, 7, 12, 11, 25, 25, 26]
- tabela da RSSSF x jogos — Hapoel Kfar Saba tabela [30, 10, 11, 9, 31, 26, 31] jogos [30, 10, 11, 9, 32, 26, 31]
- tabela da RSSSF x jogos — Hapoel Tel Aviv tabela [30, 7, 12, 11, 25, 24, 26] jogos [30, 7, 12, 11, 25, 25, 26]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1974/75

- sem ocorrências

### 1975/76

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Hapoel Kfar Saba', 'Shimshon Tel Aviv'])

### 1976/77

- tabela da Wikipédia x jogos — Beitar Tel Aviv tabela [30, 13, 7, 10, 32, 26, 33] jogos [30, 12, 9, 9, 40, 34, 33]
- tabela da Wikipédia x jogos — Maccabi Netanya tabela [30, 12, 9, 9, 40, 34, 33] jogos [30, 13, 7, 10, 32, 26, 33]
- tabela da RSSSF x jogos — Beitar Tel Aviv tabela [30, 13, 7, 10, 32, 26, 33] jogos [30, 12, 9, 9, 40, 34, 33]
- tabela da RSSSF x jogos — Maccabi Netanya tabela [30, 12, 9, 9, 40, 34, 33] jogos [30, 13, 7, 10, 32, 26, 33]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1977/78

- sem ocorrências

### 1978/79

- tabela da Wikipédia x jogos — Maccabi Petah Tikva tabela [30, 8, 11, 11, 25, 46, 27] jogos [30, 10, 7, 13, 25, 46, 27]
- tabela da RSSSF x jogos — Maccabi Petah Tikva tabela [30, 8, 11, 11, 25, 46, 27] jogos [30, 10, 7, 13, 25, 46, 27]
- os jogos da matriz não fecham com as tabelas publicadas em 1 clubes: a classificação final fica com os números publicados (observação na linha)

### 1979/80

- sem ocorrências

### 1980/81

- tabela da Wikipédia x jogos — Maccabi Petah Tikva tabela [30, 12, 9, 9, 49, 39, 33] jogos [30, 11, 11, 8, 49, 39, 33]
- tabela da RSSSF x jogos — Maccabi Petah Tikva tabela [30, 12, 9, 9, 49, 39, 33] jogos [30, 11, 11, 8, 49, 39, 33]
- os jogos da matriz não fecham com as tabelas publicadas em 1 clubes: a classificação final fica com os números publicados (observação na linha)

### 1981/82

- sem ocorrências

### 1982/83

- sem ocorrências

### 1983/84

- tabela da Wikipédia x jogos — Beitar Tel Aviv tabela [30, 11, 7, 12, 41, 40, 40] jogos [30, 10, 7, 13, 39, 42, 37]
- tabela da Wikipédia x jogos — Hakoah Amidar Ramat Gan tabela [30, 10, 7, 13, 29, 38, 37] jogos [30, 11, 7, 12, 30, 37, 40]
- tabela da Wikipédia x jogos — Maccabi Yavne tabela [30, 9, 9, 12, 26, 34, 36] jogos [30, 9, 9, 12, 27, 33, 36]
- tabela da Wikipédia x jogos — Bnei Yehuda Tel Aviv tabela [35, 8, 10, 17, 27, 36, 34] jogos [30, 8, 10, 12, 27, 36, 34] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Maccabi Ramat Amidar tabela [35, 7, 11, 17, 31, 42, 32] jogos [30, 7, 11, 12, 31, 42, 32] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Hapoel Yehud tabela [34, 7, 10, 17, 28, 38, 31] jogos [30, 7, 10, 13, 28, 38, 31] (a tabela da RSSSF fecha com os jogos)
- tabela da RSSSF x jogos — Beitar Tel Aviv tabela [30, 11, 7, 12, 41, 40, 40] jogos [30, 10, 7, 13, 39, 42, 37]
- tabela da RSSSF x jogos — Hakoah Amidar Ramat Gan tabela [30, 10, 7, 13, 29, 38, 37] jogos [30, 11, 7, 12, 30, 37, 40]
- tabela da RSSSF x jogos — Maccabi Yavne tabela [30, 9, 9, 12, 26, 34, 36] jogos [30, 9, 9, 12, 27, 33, 36]
- os jogos da matriz não fecham com as tabelas publicadas em 3 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Beitar Tel Aviv', 'Hakoah Amidar Ramat Gan'])
- 240 jogos para 16 clubes (esperados 247)

### 1984/85

- sem ocorrências

### 1985/86

- tabela da Wikipédia x jogos — Maccabi Haifa tabela [29, 16, 9, 4, 47, 17, 57] jogos [30, 16, 9, 5, 47, 18, 57]
- tabela da Wikipédia x jogos — Hapoel Tel Aviv tabela [29, 16, 8, 5, 51, 26, 56] jogos [30, 17, 8, 5, 52, 26, 59]
- tabela da Wikipédia x jogos — Maccabi Tel Aviv tabela [29, 15, 9, 5, 42, 24, 54] jogos [30, 16, 9, 5, 48, 27, 57]
- tabela da Wikipédia x jogos — Beitar Jerusalem tabela [29, 14, 7, 8, 43, 31, 49] jogos [30, 15, 7, 8, 48, 33, 52]
- tabela da Wikipédia x jogos — Bnei Yehuda Tel Aviv tabela [29, 12, 10, 7, 26, 17, 46] jogos [30, 12, 10, 8, 27, 19, 46]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Maccabi Haifa', 'Hapoel Tel Aviv'])
- campeão diferente na lista de campeões da RSSSF: Hapoel Tel-Aviv (classificação: Maccabi Haifa)
- 3 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Hapoel Kfar Saba x Hapoel Jerusalem (1985-12-07, 21:00 no ogol); Maccabi Jaffa x Bnei Yehuda Tel Aviv (1985-12-07, 21:00 no ogol); Hapoel Haifa x Maccabi Petah Tikva (1986-01-07, 21:00 no ogol)

### 1986/87

- sem ocorrências

### 1987/88

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)

### 1988/89

- tabela da RSSSF x jogos — Shimshon Tel Aviv tabela [26, 8, 12, 6, 26, 30, 36] jogos [26, 8, 12, 6, 25, 20, 36] (a tabela da Wikipédia fecha com os jogos)

### 1989/90

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Hapoel Jerusalem x Beitar Jerusalem: ogol 0-2, 1-1; Wikipédia 1-0, 1-1
- placar diferente na matriz da Wikipédia — Beitar Jerusalem x Hapoel Jerusalem: ogol 0-1, 1-1; Wikipédia 2-0, 1-1
- 7 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Bnei Yehuda Tel Aviv x Hapoel Ramat Gan Givatayim (1989-09-16, 19:00 no ogol); Hapoel Kfar Saba x Beitar Tel Aviv (1989-09-16, 19:00 no ogol); Maccabi Netanya x Beitar Jerusalem (1989-09-16, 19:00 no ogol); Beitar Jerusalem x Maccabi Haifa (1990-02-17, 20:00 no ogol); Beitar Tel Aviv x Shimshon Tel Aviv (1990-02-17, 20:00 no ogol); e mais 2

### 1990/91

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)
- 192 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Hapoel Tzafririm Holon x Bnei Yehuda Tel Aviv (1990-10-05, 20:00 no ogol); Beitar Jerusalem x Hapoel Kfar Saba (1990-10-06, 20:00 no ogol); Hapoel Be'er Sheva x Hapoel Jerusalem (1990-10-06, 20:00 no ogol); Hapoel Petah Tikva x Maccabi Netanya (1990-10-06, 20:00 no ogol); Maccabi Haifa x Hapoel Tel Aviv (1990-10-06, 20:00 no ogol); e mais 187

### 1991/92

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)
- 192 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Maccabi Netanya x Maccabi Petah Tikva (1991-09-13, 19:00 no ogol); Maccabi Yavne x Hapoel Tzafririm Holon (1991-09-13, 19:00 no ogol); Bnei Yehuda Tel Aviv x Maccabi Haifa (1991-09-14, 19:00 no ogol); Hapoel Jerusalem x Hapoel Tel Aviv (1991-09-14, 19:00 no ogol); Hapoel Petah Tikva x Hapoel Be'er Sheva (1991-09-14, 19:00 no ogol); e mais 187

### 1992/93

- placar diferente na matriz da Wikipédia — Maccabi Tel Aviv x Maccabi Netanya: ogol 0-1, 1-1; Wikipédia 1-1, 1-0
- placar diferente na matriz da Wikipédia — Hapoel Be'er Sheva x Hapoel Petah Tikva: ogol 1-1, 2-1; Wikipédia 2-1, 0-0
- placar diferente na matriz da Wikipédia — Maccabi Haifa x Bnei Yehuda Tel Aviv: ogol 1-1, 3-4; Wikipédia 3-4, 0-0
- 198 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Hapoel Tzafririm Holon x Hapoel Be'er Sheva (1992-08-28, 19:00 no ogol); Beitar Tel Aviv x Bnei Yehuda Tel Aviv (1992-08-29, 19:00 no ogol); Hapoel Petah Tikva x Maccabi Tel Aviv (1992-08-29, 19:00 no ogol); Hapoel Tel Aviv x Beitar Jerusalem (1992-08-29, 19:00 no ogol); Maccabi Haifa x Maccabi Petah Tikva (1992-08-29, 19:00 no ogol); e mais 193

### 1993/94

- 273 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Beitar Jerusalem x Maccabi Haifa (1993-08-28, 19:00 no ogol); Bnei Yehuda Tel Aviv x Maccabi Netanya (1993-08-28, 19:00 no ogol); Hapoel Haifa x Hapoel Be'er Sheva (1993-08-28, 19:00 no ogol); Hapoel Tel Aviv x Maccabi Petah Tikva (1993-08-28, 19:00 no ogol); Hapoel Tzafririm Holon x Hapoel Petah Tikva (1993-08-28, 19:00 no ogol); e mais 268

### 1994/95

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Hapoel Petah Tikva', 'Beitar Jerusalem'])
- 240 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Bnei Yehuda Tel Aviv x Hapoel Rishon LeZion (1994-08-27, 19:00 no ogol); Hapoel Be'er Sheva x Beitar Tel Aviv (1994-08-27, 19:00 no ogol); Hapoel Petah Tikva x Hapoel Beit She'an (1994-08-27, 19:00 no ogol); Hapoel Tel Aviv x Beitar Jerusalem (1994-08-27, 19:00 no ogol); Hapoel Tzafririm Holon x Hapoel Haifa (1994-08-27, 19:00 no ogol); e mais 235

### 1995/96

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida): Hapoel Taibe, Hapoel Jerusalem, Hapoel Bat-Yam, Maccabi Kiryat-Gat, Maccabi Ironi Ashdod, Hapoel Ramat-Gan, Hakoah Maccabi Ramat-Gan, Maccabi Acre, Maccabi Netanya, Maccabi Yavne, Hapoel Hadera, SK Nes-Ziona, Hapoel Ashdod, Hapoel Kiryat-Shmona, Shimshon Tel-Aviv, Hapoel Kfar-Shalem

### 1996/97

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida): Hapoel Ashkelon, Maccabi Ironi Ashdod, Maccabi Nethanya, Hakoah Maccabi Ramat-Gan, Hapoel Bat-Yam, Maccabi Jaffa, Maccabi Kfar-Kana, Hapoel Ramat-Gan, Beitar Tel-Aviv, Maccabi Acre, Maccabi Kiryat-Gat, Hapoel Ashdod, SK Nes-Ziona, Maccabi Yavne, Hapoel Kiryat-Shmona, Hapoel Hadera
- 1 jogo com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Hapoel Tel Aviv x Hapoel Petah Tikva (1997-05-31, 20:00 no ogol)

### 1997/98

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida): Maccabi Jaffa, Hapoel Tsafririm Holon, Hapoel Ashdod, Hakoah Maccabi Ramat-Gan, Maccabi Nethanya, Beitar Tel-Aviv, Hapoel Bat-Yam, Hapoel Taibe, Hapoel Bnei Sahnin, SK Nes-Ziona, Maccabi Acre, Maccabi Kiryat-Gat, Maccabi Kfar-Kana, Hapoel Lod, Hapoel Ramat-Gan, Maccabi Yavne

### 1998/99

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)
- Maccabi Ironi Ashdod não está na temporada seguinte, mas não caiu: fundiu-se com o Hapoel Ashdod no F.C. Ashdod, que ficou com a vaga dele em 1999/2000 (Wikipédia, 1999/2000)

### 1999/00

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)
- 154 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Beitar Jerusalem x F.C. Ashdod (2000-01-01, 21:00 no ogol); Bnei Yehuda Tel Aviv x Maccabi Herzliya (2000-01-01, 21:00 no ogol); Hapoel Kfar Saba x Maccabi Haifa (2000-01-01, 21:00 no ogol); Hapoel Petah Tikva x Maccabi Petah Tikva (2000-01-01, 21:00 no ogol); Hapoel Rishon LeZion x Maccabi Netanya (2000-01-01, 21:00 no ogol); e mais 149

### 2000/01

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Maccabi Haifa x Maccabi Tel Aviv: ogol 0-0, 0-3; Wikipédia 0-0, 0-2
- placar diferente na matriz da Wikipédia — Maccabi Haifa x Maccabi Netanya: ogol 1-0, 4-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Maccabi Haifa x Maccabi Petah Tikva: ogol 1-0; Wikipédia 4-1, 1-0
- placar diferente na matriz da Wikipédia — Hapoel Tel Aviv x Maccabi Netanya: ogol 3-2, 3-2; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Hapoel Tel Aviv x Maccabi Petah Tikva: ogol 1-0; Wikipédia 3-2, 3-2
- placar diferente na matriz da Wikipédia — Beitar Jerusalem x Maccabi Netanya: ogol 1-0; Wikipédia 2-0, 4-0
- placar diferente na matriz da Wikipédia — Beitar Jerusalem x Maccabi Petah Tikva: ogol 2-0, 4-0; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Hapoel Haifa x Hapoel Petah Tikva: ogol 1-0, 3-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Hapoel Haifa x Maccabi Netanya: ogol 3-3, 4-0; Wikipédia 1-0, 0-0
- placar diferente na matriz da Wikipédia — Hapoel Haifa x Maccabi Petah Tikva: ogol 0-0, 1-0; Wikipédia 3-3, 4-0
- placar diferente na matriz da Wikipédia — Maccabi Tel Aviv x Hapoel Petah Tikva: ogol 1-1, 2-0; Wikipédia 1-0, 2-0
- placar diferente na matriz da Wikipédia — Maccabi Tel Aviv x Maccabi Netanya: ogol 0-1, 1-0; Wikipédia 0-0, 2-1
- placar diferente na matriz da Wikipédia — Maccabi Tel Aviv x Maccabi Petah Tikva: ogol 0-0, 2-1; Wikipédia 0-1, 1-0
- placar diferente na matriz da Wikipédia — Hapoel Petah Tikva x Maccabi Netanya: ogol 2-1; Wikipédia 1-2, 2-1
- placar diferente na matriz da Wikipédia — Hapoel Petah Tikva x Maccabi Petah Tikva: ogol 1-2, 2-1; Wikipédia 2-1
- ... e mais 30 pares com placar diferente na matriz da Wikipédia
- tabela da Wikipédia x jogos — Maccabi Haifa tabela [38, 24, 10, 4, 68, 28, 82] jogos [38, 24, 10, 4, 68, 29, 82]
- tabela da Wikipédia x jogos — Maccabi Tel Aviv tabela [38, 19, 11, 8, 73, 33, 68] jogos [38, 19, 11, 8, 74, 33, 68]
- tabela da RSSSF x jogos — Maccabi Haifa tabela [33, 22, 10, 1, 61, 22, 76] jogos [38, 24, 10, 4, 68, 29, 82]
- tabela da RSSSF x jogos — Hapoel Tel Aviv tabela [33, 19, 10, 4, 51, 25, 67] jogos [38, 21, 12, 5, 55, 29, 75] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Beitar Jerusalem tabela [33, 18, 8, 7, 45, 27, 61] jogos [38, 18, 9, 11, 49, 42, 62] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Hapoel Haifa tabela [33, 16, 11, 6, 50, 32, 59] jogos [38, 20, 11, 7, 59, 38, 71] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Maccabi Tel Aviv tabela [33, 15, 10, 8, 57, 32, 55] jogos [38, 19, 11, 8, 74, 33, 68]
- tabela da RSSSF x jogos — Hapoel Petah Tikva tabela [33, 12, 8, 13, 52, 52, 44] jogos [38, 12, 10, 16, 58, 66, 46] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Maccabi Petah Tikva tabela [33, 10, 8, 15, 35, 40, 38] jogos [38, 13, 8, 17, 43, 52, 47] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Maccabi Netanya tabela [33, 10, 8, 15, 46, 52, 38] jogos [38, 13, 10, 15, 63, 61, 49] (a tabela da Wikipédia fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['Hapoel Petah Tikva', 'Maccabi Netanya'])
- 228 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: F.C. Ashdod x Hapoel Tel Aviv (2000-08-12, 19:00 no ogol); Hapoel Rishon LeZion x Hapoel Haifa (2000-08-12, 19:00 no ogol); Maccabi Petah Tikva x Maccabi Netanya (2000-08-12, 19:00 no ogol); Maccabi Tel Aviv x Bnei Yehuda Tel Aviv (2000-08-12, 19:00 no ogol); Beitar Jerusalem x Hapoel Petah Tikva (2000-08-13, 19:00 no ogol); e mais 223

### 2001/02

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)
- tabela da Wikipédia x jogos — Hapoel Petah Tikva tabela [33, 13, 8, 12, 39, 35, 47] jogos [33, 13, 8, 12, 40, 36, 47]
- tabela da Wikipédia x jogos — Maccabi Petah Tikva tabela [33, 8, 12, 13, 36, 47, 36] jogos [33, 8, 12, 13, 35, 46, 36]
- 198 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Hapoel Be'er Sheva x Maccabi Haifa (2001-08-25, 19:00 no ogol); Hapoel Haifa x Maccabi Kiryat Gat (2001-08-25, 19:00 no ogol); Hapoel Rishon LeZion x F.C. Ashdod (2001-08-25, 19:00 no ogol); Hapoel Petah Tikva x Hapoel Tel Aviv (2001-08-26, 19:00 no ogol); Maccabi Tel Aviv x Maccabi Petah Tikva (2001-08-27, 19:00 no ogol); e mais 193

### 2002/03

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)
- 198 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: F.C. Ashdod x Bnei Yehuda Tel Aviv (2002-09-13, 19:00 no ogol); Hapoel Petah Tikva x Hapoel Tel Aviv (2002-09-14, 19:00 no ogol); Hapoel Rishon LeZion x Hapoel Be'er Sheva (2002-09-14, 19:00 no ogol); Maccabi Haifa x Hapoel Kfar Saba (2002-09-14, 19:00 no ogol); Maccabi Netanya x Beitar Jerusalem (2002-09-14, 19:00 no ogol); e mais 193

### 2003/04

- tabela da RSSSF x jogos — Maccabi Ahi Nazareth tabela [33, 8, 6, 19, 40, 62, -22] jogos [33, 8, 6, 19, 40, 62, 27] (a tabela da Wikipédia fecha com os jogos)
- 198 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Bnei Sakhnin x Hapoel Tel Aviv (2003-09-13, 19:00 no ogol); Bnei Yehuda Tel Aviv x Maccabi Netanya (2003-09-13, 19:00 no ogol); F.C. Ashdod x Hapoel Petah Tikva (2003-09-13, 19:00 no ogol); Maccabi Petah Tikva x Hapoel Be'er Sheva (2003-09-13, 19:00 no ogol); Maccabi Tel Aviv x Maccabi Ahi Nazareth (2003-09-13, 19:00 no ogol); e mais 193

### 2004/05

- Maccabi Tel Aviv x Maccabi Petah Tikva (2005-04-30): fica 1-3 pela matriz da Wikipédia; o ogol dá 0-3, que fecha pior com as tabelas
- 198 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Bnei Sakhnin x Hapoel Be'er Sheva (2004-08-21, 20:00 no ogol); F.C. Ashdod x Hapoel Nof HaGalil (2004-08-21, 20:00 no ogol); Maccabi Haifa x Beitar Jerusalem (2004-08-21, 20:00 no ogol); Maccabi Petah Tikva x Maccabi Tel Aviv (2004-08-21, 20:00 no ogol); Hapoel Tel Aviv x Hapoel Petah Tikva (2004-08-22, 20:00 no ogol); e mais 193

### 2005/06

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Bnei Sakhnin x Beitar Jerusalem: ogol 0-0, 0-3; Wikipédia 0-0, 3-0
- tabela da RSSSF x jogos — Hapoel Petah Tikva tabela [33, 9, 10, 14, 38, 50, 36] jogos [33, 9, 10, 14, 38, 50, 37] (a tabela da Wikipédia fecha com os jogos)
- 144 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Hapoel Kfar Saba x Hapoel Petah Tikva (2005-08-26, 20:00 no ogol); Hapoel Tel Aviv x Bnei Yehuda Tel Aviv (2005-08-27, 20:00 no ogol); Maccabi Haifa x Bnei Sakhnin (2005-08-27, 20:00 no ogol); Beitar Jerusalem x Maccabi Tel Aviv (2005-08-28, 20:00 no ogol); Maccabi Petah Tikva x Maccabi Netanya (2005-08-28, 20:00 no ogol); e mais 139

### 2006/07

- sem ocorrências

### 2007/08

- placar diferente na matriz da Wikipédia — Bnei Yehuda Tel Aviv x Maccabi Tel Aviv: ogol 0-4, 1-0; Wikipédia 0-4, 0-1
- 7 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Bnei Sakhnin x Maccabi Haifa (2007-12-07, 21:00 no ogol); F.C. Ashdod x Maccabi Tel Aviv (2007-12-07, 21:00 no ogol); Hapoel Kfar Saba x Maccabi Petah Tikva (2007-12-07, 21:00 no ogol); Hapoel Tel Aviv x Maccabi Netanya (2007-12-07, 21:00 no ogol); Maccabi Herzliya x Hapoel Ironi Kiryat Shmona (2007-12-07, 21:00 no ogol); e mais 2

### 2008/09

- Bnei Sakhnin x Bnei Yehuda Tel Aviv: o ogol não tem o jogo; entra 3-1 pela matriz da Wikipédia, sem data
- Hakoah Amidar Ramat Gan x Hapoel Petah Tikva: o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Hapoel Tel Aviv x Maccabi Netanya: o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- Hapoel Ironi Kiryat Shmona x Maccabi Petah Tikva: o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- Maccabi Haifa x Beitar Jerusalem: o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Maccabi Tel Aviv x F.C. Ashdod: o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- 10 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Maccabi Netanya x Hakoah Amidar Ramat Gan (2009-03-14, 21:00 no ogol); Beitar Jerusalem x Hapoel Tel Aviv (2009-03-16, 21:00 no ogol); Maccabi Netanya x Beitar Jerusalem (2009-03-22, 21:00 no ogol); Beitar Jerusalem x Hakoah Amidar Ramat Gan (2009-04-04, 20:00 no ogol); Maccabi Netanya x Maccabi Petah Tikva (2009-04-11, 20:00 no ogol); e mais 5

### 2009/10

- 15 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Hapoel Haifa x Maccabi Ahi Nazareth (2010-04-17)
- placar diferente na matriz da Wikipédia — Hapoel Acre x Hapoel Haifa: ogol 2-2; Wikipédia 2-2, 1-0
- placar diferente na matriz da Wikipédia — Hapoel Acre x Maccabi Ahi Nazareth: ogol 0-1; Wikipédia 0-1, 3-1
- placar diferente na matriz da Wikipédia — Hapoel Haifa x Hapoel Ra'anana: ogol 3-1; Wikipédia 3-1, 1-0
- placar diferente na matriz da Wikipédia — Hapoel Petah Tikva x Hapoel Acre: ogol 1-1; Wikipédia 1-1, 1-2
- placar diferente na matriz da Wikipédia — Hapoel Petah Tikva x Hapoel Ramat Gan Givatayim: ogol 0-0; Wikipédia 0-0, 2-1
- placar diferente na matriz da Wikipédia — Hapoel Petah Tikva x Hapoel Ra'anana: ogol 2-1; Wikipédia 2-1, 0-0
- placar diferente na matriz da Wikipédia — Hapoel Ramat Gan Givatayim x Hapoel Acre: ogol 1-1; Wikipédia 1-1, 0-0
- placar diferente na matriz da Wikipédia — Hapoel Ramat Gan Givatayim x Hapoel Haifa: ogol 3-2; Wikipédia 3-2, 0-1
- placar diferente na matriz da Wikipédia — Hapoel Ramat Gan Givatayim x Hapoel Ra'anana: ogol 1-0; Wikipédia 1-0, 0-0
- placar diferente na matriz da Wikipédia — Hapoel Ra'anana x Hapoel Acre: ogol 0-1; Wikipédia 0-1, 4-0
- placar diferente na matriz da Wikipédia — Hapoel Ra'anana x Maccabi Ahi Nazareth: ogol 1-1; Wikipédia 1-1, 2-0
- placar diferente na matriz da Wikipédia — Maccabi Ahi Nazareth x Hapoel Petah Tikva: ogol 1-2; Wikipédia 1-2, 3-0
- placar diferente na matriz da Wikipédia — Maccabi Ahi Nazareth x Hapoel Ramat Gan Givatayim: ogol 0-1; Wikipédia 0-1, 0-7
- 1 jogo com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Beitar Jerusalem x Hapoel Tel Aviv (2010-05-15, 20:00 no ogol)

### 2010/11

- 15 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Beitar Jerusalem x Hapoel Ramat Gan Givatayim (2011-04-23)
- F.C. Ashdod x Hapoel Be'er Sheva (2010-10-17): WO no ogol; fica 0-3 pela matriz da Wikipédia
- Beitar Jerusalem x Maccabi Tel Aviv (2010-08-29): fica 0-1 pela matriz da Wikipédia; o ogol dá 1-2, que fecha pior com as tabelas
- Maccabi Tel Aviv x Hapoel Petah Tikva (2010-10-02): fica 2-1 pela matriz da Wikipédia; o ogol dá 2-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Beitar Jerusalem x Hapoel Ironi Ashkelon: ogol 4-0; Wikipédia 4-0, 0-1
- placar diferente na matriz da Wikipédia — Beitar Jerusalem x Hapoel Petah Tikva: ogol 0-2; Wikipédia 0-2, 3-0
- placar diferente na matriz da Wikipédia — Beitar Jerusalem x Hapoel Ramat Gan Givatayim: ogol 3-2; Wikipédia 3-2, 5-1
- placar diferente na matriz da Wikipédia — Bnei Sakhnin x F.C. Ashdod: ogol 0-2; Wikipédia 0-2, 1-0
- placar diferente na matriz da Wikipédia — F.C. Ashdod x Beitar Jerusalem: ogol 3-0; Wikipédia 3-0, 0-0
- placar diferente na matriz da Wikipédia — F.C. Ashdod x Hapoel Ironi Ashkelon: ogol 3-2; Wikipédia 3-2, 4-1
- placar diferente na matriz da Wikipédia — F.C. Ashdod x Hapoel Ramat Gan Givatayim: ogol 2-2; Wikipédia 2-2, 1-0
- placar diferente na matriz da Wikipédia — Hapoel Ironi Ashkelon x Bnei Sakhnin: ogol 1-0; Wikipédia 1-0, 2-1
- placar diferente na matriz da Wikipédia — Hapoel Ironi Ashkelon x Hapoel Petah Tikva: ogol 3-1; Wikipédia 3-1, 0-3
- placar diferente na matriz da Wikipédia — Hapoel Petah Tikva x Bnei Sakhnin: ogol 0-1; Wikipédia 0-1, 1-1
- placar diferente na matriz da Wikipédia — Hapoel Petah Tikva x F.C. Ashdod: ogol 3-1; Wikipédia 3-1, 1-1
- placar diferente na matriz da Wikipédia — Hapoel Petah Tikva x Hapoel Ramat Gan Givatayim: ogol 2-0; Wikipédia 2-0, 1-2
- placar diferente na matriz da Wikipédia — Hapoel Ramat Gan Givatayim x Hapoel Ironi Ashkelon: ogol 0-4; Wikipédia 0-4, 2-0
- placar diferente na matriz da Wikipédia — Hapoel Ramat Gan Givatayim x Hapoel Tel Aviv: ogol 1-2; Wikipédia 0-1
- 1 jogo com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Beitar Jerusalem x Hapoel Petah Tikva (2010-11-06, 22:00 no ogol)

### 2011/12

- Bnei Sakhnin x Hapoel Be'er Sheva (2011-08-27): fica 4-3 pela matriz da Wikipédia; o ogol dá 3-4, que fecha pior com as tabelas
- Hapoel Acre x Hapoel Be'er Sheva (2011-09-12): fica 2-0 pela matriz da Wikipédia; o ogol dá 0-2, que fecha pior com as tabelas
- Maccabi Haifa x Hapoel Nir Ramat HaSharon (2011-09-24): fica 5-0 pela matriz da Wikipédia; o ogol dá 3-0, que fecha pior com as tabelas
- Hapoel Haifa x Hapoel Tel Aviv (2012-01-16): fica 0-0 pela matriz da Wikipédia; o ogol dá 3-0, que fecha pior com as tabelas
- Hapoel Petah Tikva x Hapoel Tel Aviv (2012-01-29): fica 2-3 pela matriz da Wikipédia; o ogol dá 2-2, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Hapoel Haifa x Hapoel Be'er Sheva: ogol 2-0, 2-1; Wikipédia 0-2, 2-1
- placar diferente na matriz da Wikipédia — Hapoel Tel Aviv x Hapoel Be'er Sheva: ogol 0-2; Wikipédia 2-0
- tabela da Wikipédia x jogos — Hapoel Tel Aviv tabela [30, 14, 10, 6, 53, 27, 49] jogos [30, 13, 11, 6, 51, 26, 47]
- tabela da Wikipédia x jogos — Hapoel Haifa tabela [30, 8, 8, 14, 33, 38, 32] jogos [30, 8, 9, 13, 32, 36, 33]
- tabela da RSSSF x jogos — Hapoel Tel Aviv tabela [30, 14, 10, 6, 53, 27, 49] jogos [30, 13, 11, 6, 51, 26, 47]
- tabela da RSSSF x jogos — Hapoel Haifa tabela [30, 8, 8, 14, 33, 38, 32] jogos [30, 8, 9, 13, 32, 36, 33]
- tabela da Wikipédia x jogos — Hapoel Tel Aviv tabela [37, 16, 14, 7, 63, 35, 59] jogos [37, 15, 15, 7, 61, 34, 57]
- tabela da RSSSF x jogos — Hapoel Tel Aviv tabela [37, 16, 14, 7, 63, 35, 59] jogos [37, 15, 15, 7, 61, 34, 57]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 3 posições (ex.: ['Hapoel Tel Aviv', 'Maccabi Netanya'])
- tabela da Wikipédia x jogos — Hapoel Haifa tabela [37, 11, 11, 15, 41, 43, 44] jogos [37, 11, 12, 14, 40, 41, 45]
- tabela da RSSSF x jogos — Hapoel Haifa tabela [37, 11, 11, 15, 41, 43, 44] jogos [37, 11, 12, 14, 40, 41, 45]
- 2 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Beitar Jerusalem x Hapoel Acre (2011-08-27, 20:00 no ogol); Beitar Jerusalem x Hapoel Haifa (2011-09-17, 20:00 no ogol)

### 2012/13

- placar diferente na matriz da Wikipédia — Maccabi Netanya x Hapoel Acre: ogol 1-3; Wikipédia 3-1
- tabela da Wikipédia x jogos — Hapoel Ramat Gan Givatayim tabela [33, 7, 9, 17, 39, 48, 30] jogos [33, 7, 9, 17, 37, 47, 30] (a tabela da RSSSF fecha com os jogos)

### 2013/14

- Maccabi Haifa x Bnei Yehuda Tel Aviv (2014-03-09): fica 2-2 pela matriz da Wikipédia; o ogol dá 1-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Hapoel Be'er Sheva x Hapoel Tel Aviv: ogol 1-1, 2-0; Wikipédia 2-0, 1-2
- tabela da Wikipédia x jogos — Bnei Sakhnin tabela [26, 11, 7, 8, 30, 25, 40] jogos [26, 11, 7, 8, 29, 26, 40]
- tabela da Wikipédia x jogos — F.C. Ashdod tabela [26, 8, 7, 11, 28, 35, 31] jogos [26, 8, 7, 11, 29, 34, 31]
- tabela da RSSSF x jogos — Bnei Sakhnin tabela [26, 11, 7, 8, 30, 25, 40] jogos [26, 11, 7, 8, 29, 26, 40]
- tabela da RSSSF x jogos — F.C. Ashdod tabela [26, 8, 7, 11, 28, 35, 31] jogos [26, 8, 7, 11, 29, 34, 31]
- tabela da Wikipédia x jogos — Bnei Sakhnin tabela [36, 13, 8, 15, 37, 47, 47] jogos [36, 13, 8, 15, 36, 48, 47]
- tabela da RSSSF x jogos — Bnei Sakhnin tabela [36, 13, 8, 15, 37, 47, 47] jogos [36, 13, 8, 15, 36, 48, 47]
- tabela da Wikipédia x jogos — F.C. Ashdod tabela [33, 10, 9, 14, 35, 45, 39] jogos [33, 10, 9, 14, 36, 44, 39]
- tabela da RSSSF x jogos — F.C. Ashdod tabela [33, 10, 9, 14, 35, 45, 39] jogos [33, 10, 9, 14, 36, 44, 39]

### 2014/15

- Hapoel Tel Aviv x Maccabi Tel Aviv (2014-11-03): ANU no ogol; fica 0-0 pela matriz da Wikipédia
- Hapoel Tel Aviv x Maccabi Haifa (2015-02-23): fica 2-2 pela matriz da Wikipédia; o ogol dá 2-1, que fecha pior com as tabelas
- Hapoel Be'er Sheva x Maccabi Petah Tikva: o ogol dá 2016-01-17 (fora da temporada); fica 2015-01-17, o mesmo dia e mês no ano da temporada (perto dos outros jogos da rodada 18)
- tabela da RSSSF x jogos — Beitar Jerusalem tabela [36, 13, 13, 10, 48, 43, 52] jogos [36, 13, 13, 10, 48, 43, 51] (a tabela da Wikipédia fecha com os jogos)

### 2015/16

- 1 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Hapoel Ironi Kiryat Shmona x Maccabi Netanya (2016-05-07)
- Maccabi Tel Aviv x Hapoel Kfar Saba (2016-03-05): fica 5-0 pela matriz da Wikipédia; o ogol dá 2-0, que fecha pior com as tabelas
- Maccabi Petah Tikva x Maccabi Netanya (grupo de rebaixamento): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- tabela da RSSSF x jogos — Beitar Jerusalem tabela [36, 18, 6, 12, 46, 37, 60] jogos [36, 18, 6, 12, 46, 37, 58] (a tabela da Wikipédia fecha com os jogos)

### 2016/17

- 4 jogos com a hora da ESPN diferente da do ogol (fica a da ESPN, PE-57): Hapoel Be'er Sheva x Maccabi Tel Aviv (2016-10-30: ESPN 21:00, ogol 22:00; fica 21:00); Maccabi Petah Tikva x Hapoel Ironi Kiryat Shmona (2016-10-30: ESPN 19:00, ogol 20:00; fica 19:00); Beitar Jerusalem x Bnei Yehuda Tel Aviv (2016-10-31: ESPN 20:30, ogol 21:30; fica 20:30); Hapoel Tel Aviv x Bnei Yehuda Tel Aviv (2017-04-01: ESPN 18:05, ogol 18:00; fica 18:05)

### 2017/18

- Hapoel Acre x Maccabi Petah Tikva (2017-11-25): fica 0-3 pela matriz da Wikipédia; o ogol dá 0-1, que fecha pior com as tabelas
- placar diferente na ESPN — Hapoel Acre x Maccabi Petah Tikva (2017-11-25): 0-3, ESPN 0-1
- placar diferente na ESPN — Bnei Sakhnin x Hapoel Acre (2017-12-16): 2-1, ESPN 0-1
- placar diferente na ESPN — F.C. Ashdod x Hapoel Ironi Kiryat Shmona (2018-05-13): 1-2, ESPN 0-0
- 10 jogos com a hora da ESPN diferente da do ogol (fica a da ESPN, PE-57): Maccabi Netanya x Hapoel Acre (2017-08-26: ESPN 20:15, ogol 20:00; fica 20:15); Hapoel Ironi Ashkelon x Hapoel Acre (2017-09-16: ESPN 19:30, ogol 20:00; fica 19:30); Hapoel Acre x Bnei Yehuda Tel Aviv (2017-09-23: ESPN 18:00, ogol 20:00; fica 18:00); Maccabi Tel Aviv x Hapoel Acre (2017-10-29: ESPN 20:10, ogol 20:00; fica 20:10); Hapoel Acre x Maccabi Petah Tikva (2017-11-25: ESPN 20:30, ogol 18:00; fica 20:30); e mais 5

### 2018/19

- placar diferente na ESPN — Bnei Sakhnin x F.C. Ashdod (2018-11-12): 4-3, ESPN 4-1
- 5 jogos com a hora da ESPN diferente da do ogol (fica a da ESPN, PE-57): Hapoel Hadera x Hapoel Tel Aviv (2018-08-25: ESPN 18:45, ogol 18:00; fica 18:45); Bnei Sakhnin x Hapoel Hadera (2018-09-29: ESPN 18:45, ogol 21:45; fica 18:45); Beitar Jerusalem x Bnei Sakhnin (2019-03-31: ESPN 20:30, ogol 19:30; fica 20:30); Maccabi Petah Tikva x Hapoel Ra'anana (2019-03-31: ESPN 19:00, ogol 18:00; fica 19:00); Hapoel Haifa x Hapoel Tel Aviv (2019-04-01: ESPN 20:30, ogol 19:30; fica 20:30)

### 2019/20

- placar diferente na matriz da Wikipédia — F.C. Ashdod x Sektzia Ness Ziona: ogol 2-0, 2-2; Wikipédia 2-1, 2-0
- placar diferente na matriz da Wikipédia — Bnei Yehuda Tel Aviv x F.C. Ashdod: ogol 2-0, 3-3; Wikipédia 2-0, 0-0
- placar diferente na matriz da Wikipédia — Hapoel Hadera x Beitar Jerusalem: ogol 1-4; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Sektzia Ness Ziona x Hapoel Hadera: ogol 2-2; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Sektzia Ness Ziona x Hapoel Haifa: ogol 1-2; Wikipédia 2-2
- placar diferente na ESPN — Maccabi Netanya x Maccabi Haifa (2020-01-11): 0-2, ESPN 0-0
- placar diferente na ESPN — Hapoel Ra'anana x Hapoel Ironi Kiryat Shmona (2020-01-29): 1-1, ESPN 0-0
- placar diferente na ESPN — Hapoel Ironi Kiryat Shmona x Sektzia Ness Ziona (2020-07-02): 1-0, ESPN 0-0
- placar diferente na ESPN — Maccabi Netanya x Hapoel Kfar Saba (2020-07-02): 0-1, ESPN 0-0
- placar diferente na ESPN — F.C. Ashdod x Hapoel Hadera (2020-07-02): 3-1, ESPN 0-0
- 9 jogos com a hora da ESPN diferente da do ogol (fica a da ESPN, PE-57): Bnei Yehuda Tel Aviv x Beitar Jerusalem (2019-10-27: ESPN 20:15, ogol 21:15; fica 20:15); Sektzia Ness Ziona x Hapoel Hadera (2019-10-27: ESPN 19:00, ogol 20:00; fica 19:00); Maccabi Tel Aviv x Hapoel Be'er Sheva (2019-10-28: ESPN 20:15, ogol 21:15; fica 20:15); Beitar Jerusalem x Hapoel Be'er Sheva (2020-05-30: ESPN 20:45, ogol 20:15; fica 20:45); Bnei Yehuda Tel Aviv x Hapoel Kfar Saba (2020-06-01: ESPN 20:15, ogol 19:15; fica 20:15); e mais 4

### 2020/21

- placar diferente na ESPN — Maccabi Tel Aviv x Hapoel Kfar Saba (2020-11-29): 3-0, ESPN 1-1

### 2021/22

- Beitar Jerusalem x Hapoel Jerusalem (2021-12-26): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Bnei Sakhnin x Maccabi Haifa (2022-05-16): DA no ogol; fica 0-3 pela matriz da Wikipédia

### 2022/23

- placar diferente na ESPN — Maccabi Netanya x Maccabi Bnei Reineh (2022-10-29): 2-1, ESPN 1-1

### 2023/24

- placar diferente na matriz da Wikipédia — Hapoel Be'er Sheva x Hapoel Petah Tikva: ogol 2-0; Wikipédia 3-0

### 2024/25

- Maccabi Haifa x Beitar Jerusalem: data corrigida para 2024-10-22 (o ogol dá, na 4ª rodada, o jogo da 17ª (Maccabi Haifa 1-3 Beitar Jerusalem, 06/01/2025) repetido; a RSSSF dá a 4ª rodada em 22/10/2024, Beitar Jerusalem 3-2 Maccabi Haifa, como a matriz da Wikipédia)
- Maccabi Haifa x Maccabi Tel Aviv (2025-01-27): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Bnei Sakhnin x Maccabi Haifa (2025-01-18): fica 0-3 pela matriz da Wikipédia; o ogol dá 1-1, que fecha pior com as tabelas
- placar diferente na ESPN — Bnei Sakhnin x Maccabi Haifa (2025-01-18): 0-3, ESPN 0-0
- tabela da RSSSF x jogos — Hapoel Be'er Sheva tabela [25, 18, 5, 2, 52, 18, 58] jogos [26, 18, 6, 2, 52, 18, 58] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Bnei Sakhnin tabela [25, 6, 5, 14, 19, 37, 23] jogos [26, 6, 6, 14, 19, 37, 23] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Hapoel Be'er Sheva tabela [35, 24, 7, 4, 75, 28, 78] jogos [36, 24, 8, 4, 75, 28, 78] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Bnei Sakhnin tabela [32, 10, 6, 16, 26, 44, 36] jogos [33, 10, 7, 16, 26, 44, 36] (a tabela da Wikipédia fecha com os jogos)
- artilheiro por dois clubes na temporada (Hapoel H.\Maccabi H.): fica o primeiro, Hapoel Haifa
- 1 jogo com a hora da ESPN diferente da do ogol (fica a da ESPN, PE-57): Beitar Jerusalem x Maccabi Haifa (2024-10-22: ESPN 19:30, ogol 21:30; fica 19:30)

### 2025/26

- Hapoel Tel Aviv x Maccabi Tel Aviv (2025-10-19): DA no ogol; fica 0-3 pela matriz da Wikipédia
- tabela da Wikipédia x jogos — Maccabi Tel Aviv tabela [36, 19, 9, 8, 72, 46, 66] jogos [36, 19, 9, 8, 75, 46, 66] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Hapoel Tel Aviv tabela [36, 18, 8, 10, 55, 35, 60] jogos [36, 18, 8, 10, 55, 38, 60] (a tabela da RSSSF fecha com os jogos)

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_isr.py` (identidade 1, Guilherme, 16/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 16/12/2026. Hakoah Amidar Ramat Gan com o Hakoah Maccabi; Hapoel Ramat Gan Givatayim com o Hapoel Ramat Gan; F.C. Ashdod (desde 1999) separado do Maccabi Ironi Ashdod; o Hapoel Katamon do ogol é o Hapoel Jerusalem.
- Nas fontes sem link (ogol, RSSSF, ESPN), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`; os nomes da época, nas entradas `epoca:`.

## O que não deu para coletar

- **Datas de 1949/50 a 1984/85:** o ogol não tem os jogos; a Wikipédia e a RSSSF só têm a matriz e as tabelas.
- **Autores dos gols e cartões:** só em 2020/21 (a ESPN não tem os lances nos outros anos).
