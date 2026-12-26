# Campeonato Maltês — coleta de dados

Gerado por `python coleta/mlt-1/importar.py`. Pacote em `data/coleta/mlt-1/pacote/`.

**Edições:** 111, de 1909/10 a 2025/26: os títulos da lista da RSSSF (maltchamp.html). Ficam de fora 1910/11, 1915/16 e 1940/41 a 1943/44 (não disputados), as barragens com a 2ª divisão, os play-offs de vaga europeia e 2026/27.

**Total:** 8514 jogos (4642 com data, 4685 com rodada), 25258 gols (411 com autor), 54 clubes. Sem a ESPN e sem o football-data: sem cartões.

**Fontes:**
- Wikipédia (en): a matriz de resultados de todas as temporadas e as tabelas com os jogos das fases finais (base dos jogos), as tabelas (ordem oficial, ajustes, notas, a classificação agregada de 2024/25 e 2025/26) e as fichas das decisões; em 1933/34, a tabela de confrontos do artigo;
- ogol (zerozero: "liga-maltesa/513"): data, hora (a do ogol, que vem no horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora), rodada e o código dos jogos desde 2008/09 (as edições de antes vêm vazias), casados pelo par e pelo placar em cada fase; calendários em `data/cache/ogol-mlt-1/`; a 2026/27, para saber quem caiu em 2025/26;
- RSSSF (tablesm): as tabelas finais de 1909/10 a 1998/99 e os desempates (malthist.html); as páginas de temporada desde 1992/93 (as tabelas; as rodadas de 1995/96 a 2024/25, com a data desde 1998/99 e sem 2010/11 e 2011/12, que dão a data e a rodada antes do ogol, a 2ª fonte do mando e o 3º placar; os autores dos gols de 2004/05; as decisões depois da tabela); a lista de campeões (maltchamp.html) e a de artilheiros (malttops.html).

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar da matriz diferente do ogol ou da RSSSF: fica o que fecha melhor com as tabelas da fase; no empate, o das mais fontes; a matriz incompleta (2014/15, 2025/26) ganha os jogos que faltam pelo ogol. Mando: o mando da matriz da Wikipédia só muda quando as duas outras fontes (o ogol e a RSSSF) concordam com a outra casa; com uma fonte só contra, fica o da matriz, com a observação no jogo (regra única do mando, PE-T2, decisão do Guilherme, 24/12/2026); a nota da própria matriz conta como a base (2009/10, Hibernians x Valletta). Antes de 1992/93, quando os jogos da matriz não fecham com as tabelas publicadas (e as duas concordam), a classificação final fica com os números publicados, com a observação na linha. As fases finais de 1999/2000 a 2015/16 começam com a metade dos pontos da 1ª fase (arredondada para cima): é regulamento, e a classificação final traz os pontos oficiais da última fase (a diferença em ajuste_pontos); onde a tabela da Wikipédia arredonda para baixo ou troca os ajustes, ficam os da RSSSF, que seguem a regra. Os clubes com os resultados anulados (1912/13, 2009/10) ficam fora das tabelas e do pacote, como na tabela oficial. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18); até 1944/45 as fontes não dão rebaixamento: as tabelas da RSSSF (malthist.html) só trazem a linha de rebaixamento desde 1945/46, e os artigos da Wikipédia só marcam rebaixados desde 1945/46 (o "relegated" da ficha vem vazio antes); quem saiu da liga não caiu em campo (o motivo não está nas fontes). Pontos: 2 por vitória até 1993/94, 3 desde 1994/95. As decisões depois da tabela entre clubes da 1ª divisão ficam na fase "Desempate" (título, colocação, barragem interna) ou nas fases da Final Four, fora dos números da liga.

**Formatos:** pontos corridos quase sempre (2 a 16 clubes; de 1 a 4 turnos). Grupos e pools em 1978/79 e 1983/84; fase regular e grupos do título e de rebaixamento de 1999/2000 a 2013/14 e em 2021/22; três turnos com os pontos divididos depois do 2º em 2014/15 e 2015/16; dois turnos (1º e 2º, cada um com 1ª fase e grupos), Final Four e barragens internas em 2024/25 e 2025/26.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 141 tabelas, confronto direto em 18, média de gols em 1).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1909/10 | 5 | 8 | 22 | 0 | 0 / 2 | Floriana | — |
| 1911/12 | 5 | 10 | 16 | 0 | 2 / 0 | Floriana | — |
| 1912/13 | 7 | 21 | 77 | 0 | 1 / 1 | Floriana | — |
| 1913/14 | 7 | 21 | 67 | 0 | 2 / 0 | Hamrun Spartans | — |
| 1914/15 | 6 | 14 | 47 | 0 | 0 / 2 | Valletta | — |
| 1916/17 | 6 | 16 | 51 | 0 | 1 / 1 | St. George's | — |
| 1917/18 | 8 | 29 | 99 | 0 | 0 / 2 | Hamrun Spartans | — |
| 1918/19 | 5 | 10 | 28 | 0 | 1 / 1 | King's Own Malta Regiment | — |
| 1919/20 | 6 | 15 | 42 | 0 | 2 / 0 | Sliema Wanderers | — |
| 1920/21 | 9 | 35 | 127 | 0 | 0 / 2 | Floriana | — |
| 1921/22 | 7 | 21 | 50 | 0 | 2 / 0 | Floriana | — |
| 1922/23 | 6 | 15 | 38 | 0 | 0 / 2 | Sliema Wanderers | — |
| 1923/24 | 5 | 10 | 26 | 0 | 2 / 0 | Sliema Wanderers | — |
| 1924/25 | 8 | 26 | 64 | 0 | 2 / 0 | Floriana | — |
| 1925/26 | 7 | 21 | 75 | 0 | 0 / 2 | Sliema Wanderers | — |
| 1926/27 | 4 | 6 | 8 | 0 | 2 / 0 | Floriana | — |
| 1927/28 | 7 | 21 | 74 | 0 | 0 / 2 | Floriana | — |
| 1928/29 | 3 | 6 | 15 | 0 | 2 / 0 | Floriana | — |
| 1929/30 | 5 | 10 | 43 | 0 | 2 / 0 | Sliema Wanderers | — |
| 1930/31 | 4 | 12 | 36 | 0 | 2 / 0 | Floriana | — |
| 1931/32 | 4 | 6 | 26 | 0 | 0 / 2 | Valletta | — |
| 1932/33 | 4 | 6 | 22 | 0 | 0 / 2 | Sliema Wanderers | — |
| 1933/34 | 2 | 4 | 13 | 0 | 2 / 0 | Sliema Wanderers | — |
| 1934/35 | 7 | 21 | 81 | 0 | 0 / 2 | Floriana | — |
| 1935/36 | 3 | 6 | 21 | 0 | 2 / 0 | Sliema Wanderers | — |
| 1936/37 | 4 | 12 | 27 | 0 | 2 / 0 | Floriana | — |
| 1937/38 | 4 | 12 | 31 | 0 | 2 / 0 | Sliema Wanderers | — |
| 1938/39 | 4 | 12 | 35 | 0 | 2 / 0 | Sliema Wanderers | — |
| 1939/40 | 6 | 31 | 117 | 0 | 1 / 1 | Sliema Wanderers | — |
| 1944/45 | 4 | 6 | 24 | 0 | 2 / 0 | Valletta | — |
| 1945/46 | 7 | 42 | 181 | 0 | 2 / 0 | Valletta | — |
| 1946/47 | 8 | 56 | 220 | 0 | 2 / 0 | Hamrun Spartans | — |
| 1947/48 | 8 | 56 | 242 | 0 | 0 / 2 | Valletta | — |
| 1948/49 | 8 | 57 | 207 | 0 | 0 / 2 | Sliema Wanderers | — |
| 1949/50 | 8 | 56 | 194 | 0 | 2 / 0 | Floriana | — |
| 1950/51 | 8 | 56 | 189 | 0 | 2 / 0 | Floriana | — |
| 1951/52 | 8 | 56 | 212 | 0 | 2 / 0 | Floriana | Hibernians -2 pontos |
| 1952/53 | 8 | 56 | 151 | 0 | 2 / 0 | Floriana | — |
| 1953/54 | 8 | 56 | 163 | 0 | 0 / 2 | Sliema Wanderers | — |
| 1954/55 | 8 | 56 | 176 | 0 | 2 / 0 | Floriana | — |
| 1955/56 | 8 | 56 | 167 | 0 | 0 / 2 | Sliema Wanderers | — |
| 1956/57 | 8 | 56 | 181 | 0 | 0 / 2 | Sliema Wanderers | — |
| 1957/58 | 8 | 56 | 173 | 0 | 2 / 0 | Floriana | — |
| 1958/59 | 8 | 56 | 194 | 0 | 2 / 0 | Valletta | — |
| 1959/60 | 8 | 56 | 183 | 0 | 2 / 0 | Valletta | — |
| 1960/61 | 8 | 56 | 194 | 0 | 0 / 2 | Hibernians | — |
| 1961/62 | 8 | 56 | 201 | 0 | 2 / 0 | Floriana | — |
| 1962/63 | 8 | 56 | 197 | 0 | 2 / 0 | Valletta | — |
| 1963/64 | 8 | 56 | 186 | 0 | 2 / 0 | Sliema Wanderers | — |
| 1964/65 | 7 | 42 | 168 | 0 | 2 / 0 | Sliema Wanderers | — |
| 1965/66 | 6 | 30 | 75 | 0 | 1 / 1 | Sliema Wanderers | — |
| 1966/67 | 6 | 30 | 88 | 0 | 0 / 2 | Hibernians | Valletta -2 pontos |
| 1967/68 | 8 | 56 | 141 | 0 | 1 / 1 | Floriana | — |
| 1968/69 | 8 | 57 | 139 | 0 | 2 / 0 | Hibernians | — |
| 1969/70 | 8 | 56 | 119 | 0 | 2 / 0 | Floriana | — |
| 1970/71 | 8 | 57 | 109 | 0 | 2 / 0 | Sliema Wanderers | — |
| 1971/72 | 10 | 91 | 157 | 0 | 2 / 0 | Sliema Wanderers | — |
| 1972/73 | 10 | 91 | 200 | 0 | 2 / 0 | Floriana | — |
| 1973/74 | 10 | 91 | 178 | 0 | 2 / 0 | Valletta | — |
| 1974/75 | 10 | 90 | 197 | 0 | 1 / 1 | Floriana | — |
| 1975/76 | 10 | 91 | 222 | 0 | 0 / 2 | Sliema Wanderers | — |
| 1976/77 | 10 | 92 | 290 | 0 | 2 / 0 | Floriana | — |
| 1977/78 | 10 | 90 | 248 | 0 | 2 / 0 | Valletta | Floriana -1 ponto |
| 1978/79 | 10 | 82 | 226 | 0 | 4 / 4 | Hibernians | — |
| 1979/80 | 10 | 90 | 283 | 0 | 2 / 0 | Valletta | — |
| 1980/81 | 8 | 56 | 151 | 0 | 0 / 2 | Hibernians | — |
| 1981/82 | 8 | 57 | 158 | 0 | 2 / 0 | Hibernians | — |
| 1982/83 | 8 | 56 | 109 | 0 | 1 / 1 | Hamrun Spartans | — |
| 1983/84 | 8 | 52 | 81 | 0 | 6 / 0 | Valletta | Valletta -1 ponto |
| 1984/85 | 8 | 52 | 117 | 0 | 2 / 0 | Rabat Ajax | — |
| 1985/86 | 8 | 56 | 131 | 0 | 2 / 0 | Rabat Ajax | — |
| 1986/87 | 8 | 57 | 131 | 0 | 2 / 0 | Hamrun Spartans | — |
| 1987/88 | 8 | 56 | 107 | 0 | 0 / 2 | Hamrun Spartans | — |
| 1988/89 | 9 | 72 | 175 | 0 | 2 / 0 | Sliema Wanderers | — |
| 1989/90 | 9 | 73 | 205 | 0 | 0 / 2 | Valletta | Valletta -2 pontos |
| 1990/91 | 9 | 72 | 170 | 0 | 1 / 1 | Hamrun Spartans | — |
| 1991/92 | 10 | 91 | 275 | 0 | 2 / 0 | Valletta | — |
| 1992/93 | 10 | 90 | 311 | 0 | 1 / 1 | Floriana | — |
| 1993/94 | 10 | 90 | 251 | 0 | 2 / 0 | Hibernians | — |
| 1994/95 | 10 | 90 | 275 | 0 | 0 / 2 | Hibernians | — |
| 1995/96 | 10 | 90 | 301 | 0 | 2 / 0 | Sliema Wanderers | — |
| 1996/97 | 10 | 135 | 432 | 0 | 2 / 0 | Valletta | — |
| 1997/98 | 10 | 135 | 419 | 0 | 2 / 0 | Valletta | — |
| 1998/99 | 10 | 135 | 451 | 0 | 2 / 0 | Valletta | — |
| 1999/00 | 10 | 132 | 462 | 0 | 5 / 1 | Birkirkara | — |
| 2000/01 | 10 | 132 | 506 | 0 | 5 / 1 | Valletta | — |
| 2001/02 | 10 | 133 | 440 | 0 | 6 / 0 | Hibernians | — |
| 2002/03 | 10 | 132 | 419 | 0 | 6 / 0 | Sliema Wanderers | — |
| 2003/04 | 10 | 132 | 411 | 0 | 5 / 1 | Sliema Wanderers | — |
| 2004/05 | 10 | 132 | 413 | 411 | 5 / 1 | Sliema Wanderers | Msida Saint-Joseph -2 pontos |
| 2005/06 | 10 | 132 | 440 | 0 | 6 / 0 | Birkirkara | — |
| 2006/07 | 10 | 132 | 425 | 0 | 5 / 1 | Marsaxlokk | — |
| 2007/08 | 10 | 132 | 416 | 0 | 3 / 3 | Valletta | — |
| 2008/09 | 10 | 133 | 390 | 0 | 6 / 0 | Hibernians | — |
| 2009/10 | 10 | 133 | 435 | 0 | 5 / 1 | Birkirkara | Msida Saint-Joseph -10 pontos |
| 2010/11 | 10 | 132 | 411 | 0 | 6 / 0 | Valletta | — |
| 2011/12 | 12 | 192 | 601 | 0 | 0 / 6 | Valletta | Marsaxlokk -4 pontos |
| 2012/13 | 12 | 193 | 619 | 0 | 5 / 1 | Birkirkara | — |
| 2013/14 | 12 | 192 | 631 | 0 | 5 / 1 | Valletta | Floriana -6 pontos |
| 2014/15 | 12 | 198 | 617 | 0 | 4 / 0 | Hibernians | — |
| 2015/16 | 12 | 198 | 632 | 0 | 4 / 0 | Valletta | — |
| 2016/17 | 12 | 198 | 570 | 0 | 2 / 0 | Hibernians | Mosta -5 pontos |
| 2017/18 | 14 | 182 | 505 | 0 | 2 / 0 | Valletta | — |
| 2018/19 | 14 | 183 | 502 | 0 | 2 / 0 | Valletta | — |
| 2019/20 | 14 | 140 | 396 | 0 | 2 / 0 | Floriana | — |
| 2020/21 | 16 | 184 | 552 | 0 | 2 / 0 | Hamrun Spartans | — |
| 2021/22 | 12 | 162 | 436 | 0 | 6 / 0 | Hibernians | — |
| 2022/23 | 14 | 182 | 481 | 0 | 2 / 0 | Hamrun Spartans | — |
| 2023/24 | 14 | 182 | 442 | 0 | 2 / 0 | Hamrun Spartans | — |
| 2024/25 | 12 | 197 | 504 | 0 | 13 / 0 | Hamrun Spartans | — |
| 2025/26 | 12 | 199 | 499 | 0 | 13 / 0 | Floriana | — |

## Conferência e ocorrências, temporada a temporada

### 1909/10

- tabela da Wikipédia x jogos — Floriana tabela [4, 4, 0, 0, 6, 0, 8] jogos [3, 3, 0, 0, 6, 0, 6]
- tabela da Wikipédia x jogos — St. Joseph's United tabela [4, 2, 0, 2, 4, 4, 4] jogos [2, 1, 0, 1, 4, 4, 2]
- tabela da Wikipédia x jogos — Malta University tabela [4, 0, 0, 4, 0, 12, 0] jogos [3, 0, 0, 3, 0, 12, 0]
- tabela da RSSSF x jogos — Floriana tabela [4, 4, 0, 0, 6, 0, 8] jogos [3, 3, 0, 0, 6, 0, 6]
- tabela da RSSSF x jogos — St. Joseph's United tabela [4, 2, 0, 2, 4, 4, 4] jogos [2, 1, 0, 1, 4, 4, 2]
- tabela da RSSSF x jogos — Malta University tabela [4, 0, 0, 4, 0, 12, 0] jogos [3, 0, 0, 3, 0, 12, 0]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ["St. Joseph's United", 'Boys Empire League'])
- 8 jogos para 5 clubes (esperados 10)
- os jogos da matriz não fecham com as tabelas publicadas em 3 clubes: a classificação final fica com os números publicados (observação na linha)
- não estão na temporada seguinte, sem queda em campo (St. Joseph's United, Boys Empire League, Malta University): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1911/12

- não estão na temporada seguinte, sem queda em campo (Valletta): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1912/13

- tabela da RSSSF x jogos — Hamrun Spartans tabela [6, 5, 0, 1, 29, 5, 10] jogos [6, 5, 0, 1, 27, 5, 10] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Senglea Athletic tabela [6, 0, 0, 6, 2, 28, 0] jogos [6, 0, 0, 6, 2, 26, 0] (a tabela da Wikipédia fecha com os jogos)
- não estão na temporada seguinte, sem queda em campo (Sliema Wanderers): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1913/14

- não estão na temporada seguinte, sem queda em campo (St. George's, Floriana, Senglea Athletic): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1914/15

- tabela da Wikipédia x jogos — Hamrun Spartans tabela [5, 3, 1, 1, 11, 1, 7] jogos [4, 2, 1, 1, 11, 1, 5]
- tabela da Wikipédia x jogos — Cottonera tabela [5, 2, 1, 2, 7, 2, 5] jogos [4, 2, 1, 1, 7, 2, 5]
- tabela da RSSSF x jogos — Hamrun Spartans tabela [5, 3, 1, 1, 11, 1, 7] jogos [4, 2, 1, 1, 11, 1, 5]
- tabela da RSSSF x jogos — Cottonera tabela [5, 2, 1, 2, 7, 2, 5] jogos [4, 2, 1, 1, 7, 2, 5]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Hamrun Spartans', 'Sliema Wanderers'])
- 14 jogos para 6 clubes (esperados 15)
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- não estão na temporada seguinte, sem queda em campo (Cottonera, Msida Saint-Joseph): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1916/17

- 1 jogo(s) depois da tabela (fora dos números da liga): desempate St. George's 4-0 Sliema Wanderers (1917-03-04)
- tabela da Wikipédia x jogos — Floriana Liberty tabela [6, 1, 1, 4, 4, 12, 3] jogos [5, 1, 0, 4, 4, 12, 2] (a tabela da RSSSF fecha com os jogos)
- não estão na temporada seguinte, sem queda em campo (Vittoriosa Stars): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1917/18

- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Hamrun Spartans 4-2 St. George's
- tabela da Wikipédia x jogos — Hibernians tabela [7, 1, 2, 4, 5, 11, 4] jogos [7, 2, 1, 4, 5, 10, 5]
- tabela da Wikipédia x jogos — Cottonera tabela [7, 1, 1, 5, 4, 19, 3] jogos [7, 1, 0, 6, 3, 19, 2]
- tabela da RSSSF x jogos — St. George's tabela [7, 6, 0, 1, 17, 7, 12] jogos [7, 6, 0, 1, 18, 7, 12] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Sliema Wanderers tabela [7, 5, 1, 1, 15, 3, 11] jogos [7, 5, 1, 1, 16, 3, 11] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Floriana tabela [7, 2, 3, 2, 11, 6, 7] jogos [7, 2, 3, 2, 10, 7, 7] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Hibernians tabela [7, 1, 2, 4, 5, 11, 4] jogos [7, 2, 1, 4, 5, 10, 5]
- tabela da RSSSF x jogos — Cottonera tabela [7, 1, 1, 5, 4, 19, 3] jogos [7, 1, 0, 6, 3, 19, 2]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- não estão na temporada seguinte, sem queda em campo (St. George's, Valletta, Floriana, Hibernians, Cottonera, Floriana Liberty): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1918/19

- tabela da RSSSF x jogos — King's Own Malta Regiment tabela [4, 4, 0, 0, 9, 1, 8] jogos [4, 4, 0, 0, 9, 0, 8] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Army Service Corps tabela [4, 1, 0, 3, 5, 5, 2] jogos [4, 1, 0, 3, 4, 6, 2] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Sliema Wanderers tabela [4, 1, 0, 3, 6, 8, 2] jogos [4, 1, 0, 3, 5, 8, 2] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Cospicua Rangers tabela [4, 1, 0, 3, 0, 8, 2] jogos [4, 1, 0, 3, 4, 10, 2] (a tabela da Wikipédia fecha com os jogos)
- não estão na temporada seguinte, sem queda em campo (King's Own Malta Regiment, Army Service Corps, Cospicua Rangers): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1919/20

- não estão na temporada seguinte, sem queda em campo (Sliema Wanderers, Cottonera): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1920/21

- Sliema Rangers: a Wikipédia liga o Sliema Rangers ao artigo do Sliema Wanderers em 1920/21; a RSSSF (malthist.html) dá os dois na temporada (o Sliema Rangers em 6º, o Sliema Wanderers retirado), e o Sliema Rangers é um time sem artigo nas outras temporadas
- tabela da Wikipédia x jogos — Floriana tabela [8, 8, 0, 0, 26, 1, 16] jogos [8, 8, 0, 0, 29, 1, 16]
- tabela da Wikipédia x jogos — Marsa tabela [8, 6, 1, 1, 19, 2, 13] jogos [8, 6, 1, 1, 25, 2, 13]
- tabela da Wikipédia x jogos — Hamrun Spartans tabela [8, 6, 1, 1, 14, 6, 13] jogos [8, 6, 1, 1, 23, 6, 13]
- tabela da Wikipédia x jogos — Valletta tabela [7, 4, 0, 3, 9, 6, 8] jogos [7, 4, 0, 3, 15, 6, 8]
- tabela da Wikipédia x jogos — Paola United tabela [8, 2, 2, 4, 8, 11, 6] jogos [8, 2, 2, 4, 8, 17, 6]
- tabela da Wikipédia x jogos — Qormi United tabela [8, 2, 1, 5, 5, 26, 5] jogos [8, 2, 1, 5, 5, 32, 5]
- tabela da Wikipédia x jogos — Msida Saint-Joseph tabela [8, 1, 0, 7, 4, 18, 2] jogos [8, 1, 0, 7, 4, 24, 2]
- tabela da Wikipédia x jogos — Dockyard Police tabela [8, 1, 0, 7, 6, 20, 2] jogos [8, 1, 0, 7, 6, 26, 2]
- tabela da RSSSF x jogos — Floriana tabela [8, 8, 0, 0, 26, 1, 16] jogos [8, 8, 0, 0, 29, 1, 16]
- tabela da RSSSF x jogos — Marsa tabela [8, 6, 1, 1, 19, 2, 13] jogos [8, 6, 1, 1, 25, 2, 13]
- tabela da RSSSF x jogos — Hamrun Spartans tabela [8, 6, 1, 1, 14, 6, 13] jogos [8, 6, 1, 1, 23, 6, 13]
- tabela da RSSSF x jogos — Valletta tabela [7, 4, 0, 3, 9, 6, 8] jogos [7, 4, 0, 3, 15, 6, 8]
- tabela da RSSSF x jogos — Paola United tabela [8, 2, 2, 4, 8, 11, 6] jogos [8, 2, 2, 4, 8, 17, 6]
- tabela da RSSSF x jogos — Sliema Rangers tabela [7, 2, 1, 4, 12, 13, 1] jogos [7, 2, 1, 4, 12, 13, 5] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Qormi United tabela [8, 2, 1, 5, 5, 26, 5] jogos [8, 2, 1, 5, 5, 32, 5]
- tabela da RSSSF x jogos — Msida Saint-Joseph tabela [8, 1, 0, 7, 4, 18, 2] jogos [8, 1, 0, 7, 4, 24, 2]
- os jogos da matriz não fecham com as tabelas publicadas em 8 clubes: a classificação final fica com os números publicados (observação na linha)
- não estão na temporada seguinte, sem queda em campo (Marsa, Hamrun Spartans, Paola United, Qormi United, Msida Saint-Joseph, Dockyard Police): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1921/22

- não estão na temporada seguinte, sem queda em campo (Malta Police, St. George's, Old Lions): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1922/23

- tabela da Wikipédia x jogos — Sliema Wanderers tabela [5, 5, 0, 0, 10, 1, 10] jogos [5, 5, 0, 0, 13, 1, 10]
- tabela da Wikipédia x jogos — Hamrun Spartans tabela [5, 2, 0, 3, 2, 6, 4] jogos [5, 2, 0, 3, 5, 6, 4]
- tabela da Wikipédia x jogos — Valletta tabela [5, 0, 0, 5, 1, 10, 0] jogos [5, 0, 0, 5, 1, 16, 0]
- tabela da RSSSF x jogos — Sliema Wanderers tabela [5, 5, 0, 0, 10, 1, 10] jogos [5, 5, 0, 0, 13, 1, 10]
- tabela da RSSSF x jogos — Hamrun Spartans tabela [5, 2, 0, 3, 2, 6, 4] jogos [5, 2, 0, 3, 5, 6, 4]
- tabela da RSSSF x jogos — Valletta tabela [5, 0, 0, 5, 1, 10, 0] jogos [5, 0, 0, 5, 1, 16, 0]
- os jogos da matriz não fecham com as tabelas publicadas em 3 clubes: a classificação final fica com os números publicados (observação na linha)
- não estão na temporada seguinte, sem queda em campo (Floriana, Hamrun Spartans): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1923/24

- sem ocorrências

### 1924/25

- não estão na temporada seguinte, sem queda em campo (Vittoriosa Stars, Hamrun Spartans): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1925/26

- tabela da Wikipédia x jogos — Valletta Rovers tabela [6, 2, 1, 3, 5, 23, 5] jogos [6, 3, 0, 3, 6, 23, 6]
- tabela da Wikipédia x jogos — Msida Saint-Joseph tabela [6, 2, 0, 4, 3, 7, 4] jogos [6, 2, 0, 4, 3, 10, 4]
- tabela da Wikipédia x jogos — St. George's tabela [6, 0, 3, 3, 3, 10, 3] jogos [6, 1, 1, 4, 5, 14, 3]
- tabela da Wikipédia x jogos — Sliema Rangers tabela [6, 1, 1, 4, 2, 14, 3] jogos [6, 0, 2, 4, 3, 11, 2]
- tabela da RSSSF x jogos — Valletta Rovers tabela [6, 2, 1, 3, 5, 23, 5] jogos [6, 3, 0, 3, 6, 23, 6]
- tabela da RSSSF x jogos — Msida Saint-Joseph tabela [6, 2, 0, 4, 3, 7, 4] jogos [6, 2, 0, 4, 3, 10, 4]
- tabela da RSSSF x jogos — St. George's tabela [6, 0, 3, 3, 3, 10, 3] jogos [6, 1, 1, 4, 5, 14, 3]
- tabela da RSSSF x jogos — Sliema Rangers tabela [6, 1, 1, 4, 2, 14, 3] jogos [6, 0, 2, 4, 3, 11, 2]
- os jogos da matriz não fecham com as tabelas publicadas em 4 clubes: a classificação final fica com os números publicados (observação na linha)
- não estão na temporada seguinte, sem queda em campo (Valletta, Msida Saint-Joseph, Sliema Rangers): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1926/27

- não estão na temporada seguinte, sem queda em campo (Valletta Rovers): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1927/28

- tabela da Wikipédia x jogos — St. George's tabela [6, 2, 2, 2, 13, 4, 6] jogos [6, 2, 2, 2, 13, 7, 6]
- tabela da Wikipédia x jogos — Cottonera tabela [6, 3, 0, 3, 8, 15, 6] jogos [6, 3, 0, 3, 11, 15, 6]
- tabela da Wikipédia x jogos — Sliema Wanderers tabela [6, 2, 1, 3, 6, 6, 5] jogos [6, 2, 1, 3, 6, 9, 5]
- tabela da Wikipédia x jogos — Marsa tabela [6, 2, 0, 4, 4, 12, 4] jogos [6, 2, 0, 4, 7, 12, 4]
- tabela da RSSSF x jogos — St. George's tabela [6, 2, 2, 2, 13, 4, 6] jogos [6, 2, 2, 2, 13, 7, 6]
- tabela da RSSSF x jogos — Cottonera tabela [6, 3, 0, 3, 8, 15, 6] jogos [6, 3, 0, 3, 11, 15, 6]
- tabela da RSSSF x jogos — Sliema Wanderers tabela [6, 2, 1, 3, 6, 6, 5] jogos [6, 2, 1, 3, 6, 9, 5]
- tabela da RSSSF x jogos — Marsa tabela [6, 2, 0, 4, 4, 12, 4] jogos [6, 2, 0, 4, 7, 12, 4]
- os jogos da matriz não fecham com as tabelas publicadas em 4 clubes: a classificação final fica com os números publicados (observação na linha)
- não estão na temporada seguinte, sem queda em campo (St. George's, Cottonera, Marsa, Sliema Rangers): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1928/29

- não estão na temporada seguinte, sem queda em campo (Floriana): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1929/30

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Sliema Wanderers', "St. George's"])
- não estão na temporada seguinte, sem queda em campo (St. George's, Sliema Rangers, Cottonera): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1930/31

- não estão na temporada seguinte, sem queda em campo (Floriana): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1931/32

- tabela da Wikipédia x jogos — Sliema Wanderers tabela [3, 2, 0, 1, 13, 3, 4] jogos [3, 2, 0, 1, 14, 3, 4]
- tabela da Wikipédia x jogos — Sliema Hotspurs tabela [3, 1, 0, 2, 4, 11, 2] jogos [3, 1, 0, 2, 4, 12, 2]
- tabela da RSSSF x jogos — Sliema Wanderers tabela [3, 2, 0, 1, 13, 3, 4] jogos [3, 2, 0, 1, 14, 3, 4]
- tabela da RSSSF x jogos — Sliema Hotspurs tabela [3, 1, 0, 2, 4, 11, 2] jogos [3, 1, 0, 2, 4, 12, 2]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- não estão na temporada seguinte, sem queda em campo (Valletta, Sliema Hotspurs): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1932/33

- tabela da Wikipédia x jogos — Sliema Wanderers tabela [3, 2, 1, 0, 9, 2, 5] jogos [3, 2, 1, 0, 10, 2, 5]
- tabela da Wikipédia x jogos — Sliema Rangers tabela [3, 1, 0, 2, 4, 10, 2] jogos [3, 1, 0, 2, 4, 11, 2]
- tabela da RSSSF x jogos — Sliema Wanderers tabela [3, 2, 1, 0, 9, 2, 5] jogos [3, 2, 1, 0, 10, 2, 5]
- tabela da RSSSF x jogos — Sliema Rangers tabela [3, 1, 0, 2, 4, 10, 2] jogos [3, 1, 0, 2, 4, 11, 2]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- não estão na temporada seguinte, sem queda em campo (Sliema Rangers, Hamrun Spartans): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1933/34

- o artigo não tem a matriz: os 4 jogos da tabela de confrontos da Wikipédia (sem data e sem o mando)

### 1934/35

- tabela da Wikipédia x jogos — Floriana tabela [6, 5, 1, 0, 15, 1, 11] jogos [6, 5, 1, 0, 18, 1, 11]
- tabela da Wikipédia x jogos — Hamrun Spartans tabela [6, 0, 0, 6, 3, 25, 0] jogos [6, 0, 0, 6, 3, 28, 0]
- tabela da RSSSF x jogos — Floriana tabela [6, 5, 1, 0, 15, 1, 11] jogos [6, 5, 1, 0, 18, 1, 11]
- tabela da RSSSF x jogos — Hamrun Spartans tabela [6, 0, 0, 6, 3, 25, 0] jogos [6, 0, 0, 6, 3, 28, 0]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- não estão na temporada seguinte, sem queda em campo (Sliema Rangers, St. George's, Marsa, Hamrun Spartans): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1935/36

- sem ocorrências

### 1936/37

- não estão na temporada seguinte, sem queda em campo (Hibernians): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1937/38

- não estão na temporada seguinte, sem queda em campo (Floriana): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1938/39

- sem ocorrências

### 1939/40

- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Sliema Wanderers 2-1 St. George's
- tabela da RSSSF x jogos — Melita tabela [10, 5, 0, 5, 17, 20, 16] jogos [10, 5, 0, 5, 17, 20, 10] (a tabela da Wikipédia fecha com os jogos)
- não estão na temporada seguinte, sem queda em campo (St. George's, Xewkija Tigers, Msida Saint-Joseph): até 1944/45 as fontes não dão rebaixamento (ver as regras no começo)

### 1944/45

- sem ocorrências

### 1945/46

- sem ocorrências

### 1946/47

- sem ocorrências

### 1947/48

- tabela da Wikipédia x jogos — St. George's tabela [14, 6, 2, 6, 31, 40, 14] jogos [14, 5, 3, 6, 31, 40, 13]
- tabela da Wikipédia x jogos — Hibernians tabela [14, 4, 3, 7, 29, 35, 11] jogos [14, 4, 4, 6, 29, 35, 12]
- tabela da RSSSF x jogos — St. George's tabela [14, 6, 2, 6, 31, 40, 14] jogos [14, 5, 3, 6, 31, 40, 13]
- tabela da RSSSF x jogos — Hibernians tabela [14, 4, 3, 7, 29, 35, 11] jogos [14, 4, 4, 6, 29, 35, 12]
- tabela da RSSSF x jogos — Melita tabela [14, 0, 1, 3, 13, 49, 1] jogos [14, 0, 1, 13, 13, 49, 1] (a tabela da Wikipédia fecha com os jogos)
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1948/49

- 1 jogo(s) depois da tabela (fora dos números da liga): desempate St. George's 4-1 Naxxar Lions
- tabela da Wikipédia x jogos — Hamrun Spartans tabela [14, 9, 2, 3, 38, 22, 20] jogos [14, 9, 2, 3, 38, 20, 20]
- tabela da Wikipédia x jogos — St. George's tabela [14, 1, 4, 9, 19, 42, 6] jogos [14, 1, 4, 9, 17, 42, 6]
- tabela da RSSSF x jogos — Hamrun Spartans tabela [14, 9, 2, 3, 38, 22, 20] jogos [14, 9, 2, 3, 38, 20, 20]
- tabela da RSSSF x jogos — St. George's tabela [14, 1, 4, 9, 19, 42, 6] jogos [14, 1, 4, 9, 17, 42, 6]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1949/50

- sem ocorrências

### 1950/51

- sem ocorrências

### 1951/52

- sem ocorrências

### 1952/53

- sem ocorrências

### 1953/54

- tabela da Wikipédia x jogos — Hamrun Spartans tabela [14, 6, 4, 4, 25, 17, 16] jogos [14, 6, 4, 4, 26, 18, 16]
- tabela da Wikipédia x jogos — Rabat Ajax tabela [14, 6, 4, 4, 25, 18, 16] jogos [14, 6, 4, 4, 26, 20, 16]
- tabela da Wikipédia x jogos — Melita tabela [14, 3, 0, 11, 9, 33, 6] jogos [14, 3, 0, 11, 10, 33, 6]
- tabela da RSSSF x jogos — Hamrun Spartans tabela [14, 6, 4, 4, 25, 17, 16] jogos [14, 6, 4, 4, 26, 18, 16]
- tabela da RSSSF x jogos — Rabat Ajax tabela [14, 6, 4, 4, 25, 18, 16] jogos [14, 6, 4, 4, 26, 20, 16]
- tabela da RSSSF x jogos — Melita tabela [14, 3, 0, 11, 9, 33, 6] jogos [14, 3, 0, 11, 10, 33, 6]
- os jogos da matriz não fecham com as tabelas publicadas em 3 clubes: a classificação final fica com os números publicados (observação na linha)

### 1954/55

- sem ocorrências

### 1955/56

- tabela da Wikipédia x jogos — Hamrun Spartans tabela [14, 5, 4, 5, 19, 19, 14] jogos [14, 5, 4, 5, 18, 20, 14]
- tabela da Wikipédia x jogos — Birkirkara tabela [14, 4, 5, 5, 16, 22, 13] jogos [14, 4, 5, 5, 17, 21, 13]
- tabela da RSSSF x jogos — Hamrun Spartans tabela [14, 5, 4, 5, 19, 19, 14] jogos [14, 5, 4, 5, 18, 20, 14]
- tabela da RSSSF x jogos — Birkirkara tabela [14, 4, 5, 5, 16, 22, 13] jogos [14, 4, 5, 5, 17, 21, 13]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1956/57

- tabela da Wikipédia x jogos — Birkirkara tabela [14, 2, 5, 7, 17, 26, 9] jogos [14, 1, 7, 6, 17, 28, 9]
- tabela da Wikipédia x jogos — Hibernians tabela [14, 3, 3, 8, 13, 21, 9] jogos [14, 3, 3, 8, 16, 22, 9]
- tabela da RSSSF x jogos — Birkirkara tabela [14, 2, 5, 7, 17, 26, 9] jogos [14, 1, 7, 6, 17, 28, 9]
- tabela da RSSSF x jogos — Hibernians tabela [14, 3, 3, 8, 13, 21, 9] jogos [14, 3, 3, 8, 16, 22, 9]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Birkirkara', 'Hibernians'])
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1957/58

- sem ocorrências

### 1958/59

- sem ocorrências

### 1959/60

- sem ocorrências

### 1960/61

- tabela da Wikipédia x jogos — Floriana tabela [14, 6, 2, 6, 32, 27, 14] jogos [14, 6, 1, 7, 31, 27, 13]
- tabela da Wikipédia x jogos — Marsa tabela [14, 1, 2, 11, 9, 36, 4] jogos [14, 1, 3, 10, 9, 35, 5]
- tabela da RSSSF x jogos — Floriana tabela [14, 6, 2, 6, 32, 27, 14] jogos [14, 6, 1, 7, 31, 27, 13]
- tabela da RSSSF x jogos — Marsa tabela [14, 1, 2, 11, 9, 36, 4] jogos [14, 1, 3, 10, 9, 35, 5]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1961/62

- sem ocorrências

### 1962/63

- sem ocorrências

### 1963/64

- sem ocorrências

### 1964/65

- sem ocorrências

### 1965/66

- tabela da RSSSF x jogos — Valletta tabela [10, 2, 5, 3, 11, 13, 8] jogos [10, 2, 5, 3, 11, 13, 9] (a tabela da Wikipédia fecha com os jogos)

### 1966/67

- tabela da Wikipédia x jogos — Hibernians tabela [10, 7, 3, 0, 15, 2, 17] jogos [10, 6, 4, 0, 15, 2, 16]
- tabela da Wikipédia x jogos — Hamrun Spartans tabela [10, 1, 1, 8, 12, 28, 3] jogos [10, 1, 2, 7, 12, 28, 4] (a tabela da RSSSF fecha com os jogos)
- tabela da RSSSF x jogos — Hibernians tabela [10, 6, 4, 0, 15, 2, 17] jogos [10, 6, 4, 0, 15, 2, 16]

### 1967/68

- tabela da RSSSF x jogos — Hamrun Spartans tabela [14, 4, 4, 7, 15, 24, 12] jogos [14, 4, 4, 6, 15, 24, 12] (a tabela da Wikipédia fecha com os jogos)

### 1968/69

- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Floriana 2-0 Valletta
- a ordem oficial entre Floriana e Valletta (empatados) é a do desempate depois da tabela; o critério calculado (saldo) os inverte

### 1969/70

- sem ocorrências

### 1970/71

- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Sliema Wanderers 3-0 Marsa

### 1971/72

- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Sliema Wanderers 2-0 Floriana

### 1972/73

- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Sliema Wanderers 3-0 Hamrun Spartans

### 1973/74

- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Birkirkara 1-0 Qormi

### 1974/75

- tabela da RSSSF x jogos — Hibernians tabela [18, 5, 5, 8, 16, 19, 16] jogos [18, 5, 5, 8, 16, 19, 15] (a tabela da Wikipédia fecha com os jogos)

### 1975/76

- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Hibernians 3-0 Żebbuġ Rangers
- tabela da Wikipédia x jogos — Sliema Wanderers tabela [18, 11, 4, 3, 35, 13, 26] jogos [18, 11, 4, 3, 34, 13, 26]
- tabela da Wikipédia x jogos — Floriana tabela [18, 9, 7, 2, 27, 12, 25] jogos [18, 9, 7, 2, 27, 14, 25]
- tabela da Wikipédia x jogos — Hibernians tabela [18, 7, 6, 5, 17, 17, 20] jogos [18, 7, 6, 5, 17, 18, 20]
- tabela da Wikipédia x jogos — Valletta tabela [18, 6, 6, 6, 34, 26, 18] jogos [18, 6, 6, 6, 34, 27, 18]
- tabela da Wikipédia x jogos — Msida Saint-Joseph tabela [18, 7, 4, 7, 21, 24, 18] jogos [18, 7, 4, 7, 22, 23, 18]
- tabela da Wikipédia x jogos — Senglea Athletic tabela [18, 4, 8, 6, 16, 22, 16] jogos [18, 4, 8, 6, 16, 21, 16]
- tabela da Wikipédia x jogos — St. George's tabela [18, 4, 6, 8, 17, 25, 14] jogos [18, 4, 6, 8, 18, 25, 14]
- tabela da Wikipédia x jogos — Birkirkara tabela [18, 1, 9, 8, 10, 18, 11] jogos [18, 1, 9, 8, 11, 18, 11]
- tabela da RSSSF x jogos — Sliema Wanderers tabela [18, 11, 4, 3, 35, 13, 26] jogos [18, 11, 4, 3, 34, 13, 26]
- tabela da RSSSF x jogos — Floriana tabela [18, 9, 7, 2, 27, 12, 25] jogos [18, 9, 7, 2, 27, 14, 25]
- tabela da RSSSF x jogos — Hibernians tabela [18, 7, 6, 5, 17, 17, 20] jogos [18, 7, 6, 5, 17, 18, 20]
- tabela da RSSSF x jogos — Valletta tabela [18, 6, 6, 6, 34, 26, 18] jogos [18, 6, 6, 6, 34, 27, 18]
- tabela da RSSSF x jogos — Msida Saint-Joseph tabela [18, 7, 4, 7, 21, 24, 18] jogos [18, 7, 4, 7, 22, 23, 18]
- tabela da RSSSF x jogos — Senglea Athletic tabela [18, 4, 8, 6, 16, 22, 16] jogos [18, 4, 8, 6, 16, 21, 16]
- tabela da RSSSF x jogos — St. George's tabela [18, 4, 6, 8, 17, 25, 14] jogos [18, 4, 6, 8, 18, 25, 14]
- tabela da RSSSF x jogos — Birkirkara tabela [18, 1, 9, 8, 10, 18, 11] jogos [18, 1, 9, 8, 11, 18, 11]
- os jogos da matriz não fecham com as tabelas publicadas em 8 clubes: a classificação final fica com os números publicados (observação na linha)

### 1976/77

- 2 jogo(s) depois da tabela (fora dos números da liga): desempate Msida Saint-Joseph 1-1 Żebbuġ Rangers; desempate Msida Saint-Joseph 2-2 Żebbuġ Rangers
- a ordem oficial entre Msida Saint-Joseph e Żebbuġ Rangers (empatados) é a do desempate depois da tabela; o critério calculado (saldo) os inverte

### 1977/78

- sem ocorrências

### 1978/79

- tabela (Primeira fase · B) da Wikipédia x jogos — Floriana tabela [8, 6, 2, 0, 17, 2, 14] jogos [8, 6, 2, 0, 19, 2, 14]
- tabela (Primeira fase · B) da Wikipédia x jogos — St. George's tabela [8, 2, 2, 4, 9, 15, 6] jogos [8, 2, 2, 4, 8, 15, 6]
- tabela (Primeira fase · B) da Wikipédia x jogos — Għaxaq tabela [8, 1, 1, 6, 8, 18, 3] jogos [8, 1, 1, 6, 9, 18, 3]
- tabela (Primeira fase · B) da Wikipédia x jogos — Msida Saint-Joseph tabela [8, 1, 1, 6, 4, 18, 3] jogos [8, 1, 1, 6, 3, 19, 3]
- tabela (Primeira fase · B) da RSSSF x jogos — Floriana tabela [8, 6, 2, 0, 17, 2, 14] jogos [8, 6, 2, 0, 19, 2, 14]
- tabela (Primeira fase · B) da RSSSF x jogos — St. George's tabela [8, 2, 2, 4, 9, 15, 6] jogos [8, 2, 2, 4, 8, 15, 6]
- tabela (Primeira fase · B) da RSSSF x jogos — Għaxaq tabela [8, 1, 1, 6, 8, 18, 3] jogos [8, 1, 1, 6, 9, 18, 3]
- tabela (Primeira fase · B) da RSSSF x jogos — Msida Saint-Joseph tabela [8, 1, 1, 6, 4, 18, 3] jogos [8, 1, 1, 6, 3, 19, 3]
- nenhum critério calculado reproduz a ordem oficial (Primeira fase · B); o mais próximo (saldo) difere em 2 posições (ex.: ['Valletta', 'Floriana'])
- tabela (Grupo de rebaixamento) da Wikipédia x jogos — St. George's tabela [10, 4, 1, 5, 13, 20, 11] jogos [10, 4, 1, 5, 15, 21, 11]
- tabela (Grupo de rebaixamento) da Wikipédia x jogos — Msida Saint-Joseph tabela [10, 1, 1, 8, 5, 25, 3] jogos [10, 1, 1, 8, 6, 27, 3]
- tabela (Grupo de rebaixamento) da RSSSF x jogos — St. George's tabela [10, 4, 1, 5, 13, 20, 11] jogos [10, 4, 1, 5, 15, 21, 11]
- tabela (Grupo de rebaixamento) da RSSSF x jogos — Msida Saint-Joseph tabela [10, 1, 1, 8, 5, 25, 3] jogos [10, 1, 1, 8, 6, 27, 3]

### 1979/80

- sem ocorrências

### 1980/81

- tabela da Wikipédia x jogos — Birkirkara tabela [14, 1, 3, 10, 9, 35, 5] jogos [14, 2, 1, 11, 9, 35, 5]
- tabela da RSSSF x jogos — Birkirkara tabela [14, 2, 3, 11, 9, 35, 5] jogos [14, 2, 1, 11, 9, 35, 5]

### 1981/82

- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Żurrieq 1-0 Floriana
- a ordem oficial entre Żurrieq e Floriana (empatados) é a do desempate depois da tabela; o critério calculado (saldo) os inverte

### 1982/83

- tabela da RSSSF x jogos — Valletta tabela [14, 7, 2, 2, 15, 13, 16] jogos [14, 7, 2, 5, 15, 13, 16] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Żurrieq tabela [14, 4, 6, 7, 7, 8, 14] jogos [14, 4, 6, 4, 7, 8, 14] (a tabela da Wikipédia fecha com os jogos)

### 1983/84

- wikitexto corrigido (_STP= -> _ZAB=): a tabela do grupo de rebaixamento da Wikipédia dá os números do Żabbar St. Patrick com o código STP e o nome com ZAB (corrigido para ZAB)

### 1984/85

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Valletta', 'Żurrieq'])

### 1985/86

- sem ocorrências

### 1986/87

- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Valletta 2-1 Żurrieq
- a ordem oficial entre Valletta e Żurrieq (empatados) é a do desempate depois da tabela; o critério calculado (saldo) os inverte

### 1987/88

- tabela da Wikipédia x jogos — Sliema Wanderers tabela [14, 8, 3, 3, 19, 7, 19] jogos [14, 8, 3, 3, 19, 8, 19]
- tabela da Wikipédia x jogos — Mosta tabela [14, 4, 1, 9, 13, 23, 9] jogos [14, 4, 1, 9, 14, 23, 9]
- tabela da RSSSF x jogos — Sliema Wanderers tabela [14, 8, 3, 3, 19, 7, 19] jogos [14, 8, 3, 3, 19, 8, 19]
- tabela da RSSSF x jogos — Mosta tabela [14, 4, 1, 9, 13, 23, 9] jogos [14, 4, 1, 9, 14, 23, 9]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1988/89

- sem ocorrências

### 1989/90

- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Hibernians 1-0 Hamrun Spartans
- tabela da Wikipédia x jogos — Sliema Wanderers tabela [16, 11, 2, 3, 36, 11, 24] jogos [16, 11, 2, 3, 35, 11, 24]
- tabela da Wikipédia x jogos — Tarxien Rainbows tabela [16, 1, 2, 13, 9, 40, 4] jogos [16, 1, 2, 13, 9, 39, 4]
- tabela da RSSSF x jogos — Sliema Wanderers tabela [16, 11, 2, 3, 36, 11, 24] jogos [16, 11, 2, 3, 35, 11, 24]
- tabela da RSSSF x jogos — Floriana tabela [16, 8, 1, 6, 24, 17, 17] jogos [16, 8, 1, 7, 24, 17, 17] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Tarxien Rainbows tabela [16, 1, 2, 13, 9, 40, 4] jogos [16, 1, 2, 13, 9, 39, 4]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1990/91

- tabela da RSSSF x jogos — Sliema Wanderers tabela [16, 3, 7, 5, 24, 20, 15] jogos [16, 4, 7, 5, 24, 20, 15] (a tabela da Wikipédia fecha com os jogos)

### 1991/92

- 1 jogo(s) depois da tabela (fora dos números da liga): desempate St. Andrews 2-0 Żurrieq

### 1992/93

- RSSSF (malt93.html, sem o mando): a data de 86 dos 90 jogos, pelo par e pelo placar
- jogo da RSSSF sem par na matriz da Wikipédia: Hamrun Spartans 4-0 Rabat Ajax (rodada None, 1992-12-12)
- jogo da RSSSF sem par na matriz da Wikipédia: Valletta 4-1 Birkirkara (rodada None, 1992-12-26)
- jogo da RSSSF sem par na matriz da Wikipédia: Hamrun Spartans 4-0 Rabat Ajax (rodada None, 1993-04-30)
- jogo da RSSSF sem par na matriz da Wikipédia: Valletta 4-1 Birkirkara (rodada None, 1993-05-02)
- 4 jogos da matriz sem par datado no ogol ou na RSSSF: ficam sem data (ex.: Hamrun Spartans x Rabat Ajax 4-0, Liga)
- tabela da RSSSF x jogos — Hamrun Spartans tabela [18, 12, 2, 5, 46, 23, 24] jogos [18, 11, 2, 5, 46, 23, 24] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — St. George's tabela [18, 3, 4, 11, 18, 44, 6] jogos [18, 3, 4, 11, 18, 44, 10] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Mellieħa tabela [18, 2, 3, 13, 14, 42, 6] jogos [18, 2, 3, 13, 14, 42, 7] (a tabela da Wikipédia fecha com os jogos)

### 1993/94

- Birkirkara x Mqabba (2-0): a RSSSF dá o jogo na outra casa; fica o mando da matriz da Wikipédia
- Mqabba x Birkirkara (0-3): a RSSSF dá o jogo na outra casa; fica o mando da matriz da Wikipédia
- Floriana x Sliema Wanderers (3-0): a RSSSF dá o jogo na outra casa; fica o mando da matriz da Wikipédia
- Sliema Wanderers x Floriana (0-0): a RSSSF dá o jogo na outra casa; fica o mando da matriz da Wikipédia
- RSSSF rodada a rodada: 90 de 90 jogos da matriz com par nela (a data e a rodada, quando ela dá)
- St. Andrews não está na temporada seguinte, mas não caiu: 7º de 10, fora da zona de queda (RSSSF, malt94.html: "Rabat and Mqabba relegated"): o Luxol St Andrews fundiu-se com o Birkirkara no Birkirkara Luxol de 1994/95 (RSSSF: "Birkirkara and Luxol merged to form Birkirkara Luxol for the 1994/95 season"; a Wikipédia, 1993–94 Maltese Premier League, diz que ele foi para a 3ª divisão "due to the refresh the team"): não queda em campo (D-18)
- rebaixados (Mqabba, Rabat Ajax) diferentes da marca da Wikipédia (Mqabba, Rabat Ajax, St. Andrews)

### 1994/95

- tabela da Wikipédia x jogos — Hibernians tabela [18, 13, 4, 1, 42, 11, 43] jogos [18, 13, 4, 1, 43, 11, 43]
- tabela da Wikipédia x jogos — Naxxar Lions tabela [18, 4, 3, 11, 15, 37, 15] jogos [18, 4, 3, 11, 15, 38, 15]
- tabela da RSSSF x jogos — Hibernians tabela [18, 13, 4, 1, 42, 11, 43] jogos [18, 13, 4, 1, 43, 11, 43]
- tabela da RSSSF x jogos — Naxxar Lions tabela [18, 4, 3, 11, 15, 37, 15] jogos [18, 4, 3, 11, 15, 38, 15]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1995/96

- RSSSF rodada a rodada: 90 de 90 jogos da matriz com par nela (a data e a rodada, quando ela dá)
- Żabbar St. Patrick x Valletta (sem data): fica 1-3 (RSSSF), que fecha melhor com as tabelas; a matriz da Wikipédia dá 0-3

### 1996/97

- 8 jogos em que só a RSSSF (as rodadas) dá a outra casa: fica o mando da matriz da Wikipédia, com a observação no jogo (regra única do mando, PE-T2, decisão do Guilherme, 24/12/2026); ex.: Birkirkara x Valletta (1-0); Birkirkara x Naxxar Lions (3-1); Sliema Wanderers x Valletta (2-3); Hamrun Spartans x Valletta (2-4)
- RSSSF rodada a rodada: 135 de 135 jogos da matriz com par nela (a data e a rodada, quando ela dá)
- Naxxar Lions x Lija Athletic (sem data): fica 2-0 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 2-2
- Lija Athletic x Valletta (sem data): fica 0-8 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 1-8
- 104 jogos da matriz sem par datado no ogol ou na RSSSF: ficam sem data (ex.: Valletta x Birkirkara 2-0, Liga)

### 1997/98

- 65 jogos em que só a RSSSF (as rodadas) dá a outra casa: fica o mando da matriz da Wikipédia, com a observação no jogo (regra única do mando, PE-T2, decisão do Guilherme, 24/12/2026); ex.: Valletta x Sliema Wanderers (2-2); Valletta x Hibernians (4-0); Valletta x Pietà Hotspurs (2-1); Valletta x Hamrun Spartans (3-1)
- RSSSF rodada a rodada: 135 de 135 jogos da matriz com par nela (a data e a rodada, quando ela dá)
- 114 jogos da matriz sem par datado no ogol ou na RSSSF: ficam sem data (ex.: Valletta x Birkirkara 4-1, Liga)
- artilheiro em dois clubes na temporada (Joe Brincat: Birkirkara,Floriana): fica o 1º

### 1998/99

- RSSSF rodada a rodada: 135 de 135 jogos da matriz com par nela (a data e a rodada, quando ela dá)
- Żabbar St. Patrick x Hamrun Spartans (1998-12-13): fica 1-1 (RSSSF), que fecha melhor com as tabelas; a matriz da Wikipédia dá 3-0

### 1999/00

- 5 jogos em que só a RSSSF (as rodadas) dá a outra casa: fica o mando da matriz da Wikipédia, com a observação no jogo (regra única do mando, PE-T2, decisão do Guilherme, 24/12/2026); ex.: Gozo x Floriana (0-1); Gozo x Naxxar Lions (0-0); Rabat Ajax x Gozo (2-1); Birkirkara x Pietà Hotspurs (5-0)
- RSSSF rodada a rodada: 132 de 132 jogos da matriz com par nela (a data e a rodada, quando ela dá)
- tabela (Primeira fase) da RSSSF x jogos — Rabat Ajax tabela [18, 2, 3, 12, 19, 51, 9] jogos [18, 2, 3, 13, 19, 51, 9] (a tabela da Wikipédia fecha com os jogos)

### 2000/01

- RSSSF rodada a rodada: 132 de 132 jogos da matriz com par nela (a data e a rodada, quando ela dá)
- tabela (Grupo do título) da RSSSF x jogos — Hamrun Spartans tabela [28, 7, 4, 17, 28, 56, 13] jogos [28, 7, 4, 17, 28, 56, 12] (a tabela da Wikipédia fecha com os jogos)
- Hamrun Spartans: pontos oficiais da RSSSF (13: a metade dos pontos da 1ª fase, arredondada para cima, mais os da fase final); a tabela da Wikipédia da fase final dá 12

### 2001/02

- 2 jogos em que só a RSSSF (as rodadas) dá a outra casa: fica o mando da matriz da Wikipédia, com a observação no jogo (regra única do mando, PE-T2, decisão do Guilherme, 24/12/2026); ex.: Birkirkara x Hamrun Spartans (4-0); Lija Athletic x Pietà Hotspurs (1-0)
- RSSSF rodada a rodada: 132 de 132 jogos da matriz com par nela (a data e a rodada, quando ela dá)
- Hibernians x Hamrun Spartans (2002-04-20): fica 4-0 (RSSSF), que fecha melhor com as tabelas; a matriz da Wikipédia dá 2-0
- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Floriana 0-0 Marsa (2002-02-26)

### 2002/03

- 2 jogos em que só a RSSSF (as rodadas) dá a outra casa: fica o mando da matriz da Wikipédia, com a observação no jogo (regra única do mando, PE-T2, decisão do Guilherme, 24/12/2026); ex.: Sliema Wanderers x Pietà Hotspurs (2-1); Mosta x Hamrun Spartans (0-3)
- RSSSF rodada a rodada: 132 de 132 jogos da matriz com par nela (a data e a rodada, quando ela dá)
- Sliema Wanderers x Marsaxlokk (2002-09-11): fica 1-0 (RSSSF), que fecha melhor com as tabelas; a matriz da Wikipédia dá 2-0
- Marsaxlokk x Birkirkara (2003-05-04): fica 1-4 (RSSSF), que fecha melhor com as tabelas; a matriz da Wikipédia dá 0-4
- Mosta x Floriana (2003-05-09): fica 0-3 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 0-1
- Mosta x Hamrun Spartans (2003-05-03): fica 0-1 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 0-3

### 2003/04

- 2 jogos em que só a RSSSF (as rodadas) dá a outra casa: fica o mando da matriz da Wikipédia, com a observação no jogo (regra única do mando, PE-T2, decisão do Guilherme, 24/12/2026); ex.: Sliema Wanderers x Floriana (4-1); Hamrun Spartans x Balzan (1-2)
- RSSSF rodada a rodada: 132 de 132 jogos da matriz com par nela (a data e a rodada, quando ela dá)
- Marsaxlokk x Hibernians (2004-02-08): fica 1-1 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 3-2
- Marsaxlokk x Hamrun Spartans (2003-09-13): fica 3-2 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 1-1
- tabela (Grupo de rebaixamento) da RSSSF x jogos — Msida Saint-Joseph tabela [24, 6, 5, 13, 32, 42, 18] jogos [24, 6, 5, 13, 32, 42, 22] (a tabela da Wikipédia fecha com os jogos)
- tabela (Grupo de rebaixamento) da RSSSF x jogos — Balzan tabela [24, 7, 3, 14, 28, 51, 15] jogos [24, 7, 3, 14, 28, 51, 11] (a tabela da Wikipédia fecha com os jogos)
- Balzan: pontos oficiais da RSSSF (15: a metade dos pontos da 1ª fase, arredondada para cima, mais os da fase final); a tabela da Wikipédia da fase final dá 11
- Msida Saint-Joseph: pontos oficiais da RSSSF (18: a metade dos pontos da 1ª fase, arredondada para cima, mais os da fase final); a tabela da Wikipédia da fase final dá 22

### 2004/05

- Birkirkara x Lija Athletic: sem data (a RSSSF (malt05.html) dá 05/01/2005 na 17ª rodada, entre jogos de 29/01 e 04/02, e o Lija jogou em 05/01 pela 12ª (Sliema W. 0-1 Lija A.): a data certa não está nas fontes)
- 1 jogos em que só a RSSSF (as rodadas) dá a outra casa: fica o mando da matriz da Wikipédia, com a observação no jogo (regra única do mando, PE-T2, decisão do Guilherme, 24/12/2026); ex.: Sliema Wanderers x Marsaxlokk (2-0)
- RSSSF rodada a rodada: 132 de 132 jogos da matriz com par nela (a data e a rodada, quando ela dá)
- 1 jogos da matriz sem par datado no ogol ou na RSSSF: ficam sem data (ex.: Birkirkara x Lija Athletic 4-0, Primeira fase)
- tabela (Grupo do título) da Wikipédia x jogos — Birkirkara tabela [10, 6, 4, 0, 25, 14, 38] jogos [10, 6, 4, 0, 25, 11, 38] (a tabela da RSSSF fecha com os jogos)
- tabela (Grupo do título) da Wikipédia x jogos — Marsaxlokk tabela [10, 1, 1, 8, 11, 25, 17] jogos [10, 1, 1, 8, 9, 24, 17] (a tabela da RSSSF fecha com os jogos)

### 2005/06

- 2 jogos em que só a RSSSF (as rodadas) dá a outra casa: fica o mando da matriz da Wikipédia, com a observação no jogo (regra única do mando, PE-T2, decisão do Guilherme, 24/12/2026); ex.: Birkirkara x Valletta (3-0); Mosta x Hamrun Spartans (5-3)
- RSSSF rodada a rodada: 132 de 132 jogos da matriz com par nela (a data e a rodada, quando ela dá)
- Sliema Wanderers x Msida Saint-Joseph (2006-03-26): fica 4-1 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 0-1
- Sliema Wanderers x Marsaxlokk (2006-04-16): fica 0-1 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 4-1
- Valletta x Msida Saint-Joseph (2006-04-01): fica 2-2 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 0-2
- Valletta x Marsaxlokk (2006-05-05): fica 0-2 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 2-2

### 2006/07

- 1 jogos em que só a RSSSF (as rodadas) dá a outra casa: fica o mando da matriz da Wikipédia, com a observação no jogo (regra única do mando, PE-T2, decisão do Guilherme, 24/12/2026); ex.: Marsaxlokk x Birkirkara (6-1)
- RSSSF rodada a rodada: 132 de 132 jogos da matriz com par nela (a data e a rodada, quando ela dá)
- St. George's x Marsa (2006-08-25): fica 0-0 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 1-5
- St. George's x Marsaxlokk (2006-10-01): fica 1-5 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 1-3
- Valletta x Marsaxlokk (2006-09-11): fica 1-2 (RSSSF), que fecha melhor com as tabelas; a matriz da Wikipédia dá 1-3
- tabela (Grupo do título) da RSSSF x jogos — Valletta tabela [28, 13, 7, 8, 55, 31, 29] jogos [28, 13, 7, 8, 55, 31, 30] (a tabela da Wikipédia fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial (Grupo de rebaixamento); o mais próximo (saldo) difere em 2 posições (ex.: ["St. George's", 'Marsa'])

### 2007/08

- 1 jogos em que só a RSSSF (as rodadas) dá a outra casa: fica o mando da matriz da Wikipédia, com a observação no jogo (regra única do mando, PE-T2, decisão do Guilherme, 24/12/2026); ex.: Valletta x Birkirkara (2-1)
- RSSSF rodada a rodada: 132 de 132 jogos da matriz com par nela (a data e a rodada, quando ela dá)
- Valletta x Marsaxlokk (2008-04-06): fica 2-1 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 0-1
- Valletta x Sliema Wanderers (2008-05-10): fica 0-1 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 2-1
- Hibernians x Mqabba (2008-04-06): fica 4-2 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 2-1
- Hibernians x Pietà Hotspurs (2008-05-09): fica 2-1 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 4-2
- tabela (Grupo do título) da Wikipédia x jogos — Birkirkara tabela [10, 6, 0, 4, 16, 15, 31] jogos [10, 6, 2, 2, 19, 8, 33]
- tabela (Grupo do título) da Wikipédia x jogos — Sliema Wanderers tabela [10, 6, 2, 2, 19, 8, 36] jogos [10, 6, 0, 4, 16, 15, 34]
- tabela (Grupo do título) da RSSSF x jogos — Marsaxlokk tabela [28, 16, 3, 9, 56, 40, 35] jogos [28, 16, 3, 9, 56, 40, 34] (a tabela da Wikipédia fecha com os jogos)
- tabela (Grupo do título) da RSSSF x jogos — Birkirkara tabela [28, 13, 8, 7, 46, 26, 34] jogos [28, 13, 8, 7, 46, 26, 31]
- tabela (Grupo do título) da RSSSF x jogos — Sliema Wanderers tabela [28, 15, 5, 8, 47, 33, 34] jogos [28, 15, 5, 8, 47, 33, 36]
- tabela (Grupo do título) da RSSSF x jogos — Hamrun Spartans tabela [28, 7, 7, 14, 42, 60, 15] jogos [28, 7, 7, 14, 42, 60, 14] (a tabela da Wikipédia fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial (Grupo do título); o mais próximo (saldo) difere em 2 posições (ex.: ['Birkirkara', 'Sliema Wanderers'])
- tabela (Grupo de rebaixamento) da RSSSF x jogos — Hibernians tabela [24, 10, 8, 6, 35, 27, 26] jogos [24, 10, 8, 6, 35, 27, 25] (a tabela da Wikipédia fecha com os jogos)
- tabela (Grupo de rebaixamento) da RSSSF x jogos — Msida Saint-Joseph tabela [24, 10, 4, 10, 41, 46, 24] jogos [24, 10, 4, 10, 41, 46, 23] (a tabela da Wikipédia fecha com os jogos)
- tabela (Grupo de rebaixamento) da RSSSF x jogos — Pietà Hotspurs tabela [24, 6, 0, 18, 27, 53, 11] jogos [24, 6, 0, 18, 27, 53, 10] (a tabela da Wikipédia fecha com os jogos)
- Birkirkara: pontos oficiais da RSSSF (34: a metade dos pontos da 1ª fase, arredondada para cima, mais os da fase final); a tabela da Wikipédia da fase final dá 31
- Hamrun Spartans: pontos oficiais da RSSSF (15: a metade dos pontos da 1ª fase, arredondada para cima, mais os da fase final); a tabela da Wikipédia da fase final dá 14
- Hibernians: pontos oficiais da RSSSF (26: a metade dos pontos da 1ª fase, arredondada para cima, mais os da fase final); a tabela da Wikipédia da fase final dá 25
- Marsaxlokk: pontos oficiais da RSSSF (35: a metade dos pontos da 1ª fase, arredondada para cima, mais os da fase final); a tabela da Wikipédia da fase final dá 34
- Msida Saint-Joseph: pontos oficiais da RSSSF (24: a metade dos pontos da 1ª fase, arredondada para cima, mais os da fase final); a tabela da Wikipédia da fase final dá 23
- Pietà Hotspurs: pontos oficiais da RSSSF (11: a metade dos pontos da 1ª fase, arredondada para cima, mais os da fase final); a tabela da Wikipédia da fase final dá 10
- Sliema Wanderers: pontos oficiais da RSSSF (34: a metade dos pontos da 1ª fase, arredondada para cima, mais os da fase final); a tabela da Wikipédia da fase final dá 36

### 2008/09

- 2 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- Birkirkara x Valletta (3-1): o ogol dá o jogo na outra casa; fica o mando da matriz da Wikipédia
- Hibernians x Floriana (2-0): mando do ogol e da RSSSF, que concordam; a célula da matriz dá Floriana 0-2 Hibernians
- RSSSF rodada a rodada: 132 de 132 jogos da matriz com par nela (3ª fonte do placar)
- ogol: 132 de 132 jogos da matriz com par nele (data, hora, rodada)
- placar diferente — Birkirkara x Msida Saint-Joseph (2008-09-13): matriz da Wikipédia 2-0, ogol 1-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Birkirkara x Tarxien Rainbows (2008-12-07): matriz da Wikipédia 1-0, ogol 1-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Floriana x Qormi (2009-01-25): matriz da Wikipédia 0-2, ogol 3-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Hibernians x Birkirkara (2009-02-28): matriz da Wikipédia 3-2, ogol 2-3 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Hibernians x Floriana (2009-02-01): matriz da Wikipédia 1-1, ogol 2-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Hibernians x Qormi (2008-12-14): matriz da Wikipédia 3-0, ogol 1-3 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Hibernians x Tarxien Rainbows (2008-12-11): matriz da Wikipédia 2-0, ogol 1-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Msida Saint-Joseph x Tarxien Rainbows (2008-08-30): matriz da Wikipédia 1-0, ogol 1-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Msida Saint-Joseph x Valletta (2009-01-31): matriz da Wikipédia 0-2, ogol 0-3 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Valletta x Hamrun Spartans (2008-11-29): matriz da Wikipédia 4-0, ogol 1-4 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Valletta x Marsaxlokk (2008-08-29): matriz da Wikipédia 2-0, ogol 1-2 (fica a matriz, que fecha melhor com as tabelas)
- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Msida Saint-Joseph 1-1 Tarxien Rainbows (2009-05-08)
- Marsaxlokk não está na temporada seguinte, mas não caiu: começou a temporada de 2009/10 na 1ª divisão e foi rebaixado em 11/09/2009, com os resultados anulados, por suborno num jogo de 23/11/2008 contra o Msida St. Joseph (RSSSF, malt2010.html): exclusão, não queda em campo (D-18)
- Hamrun Spartans: terminou em último (RSSSF, malt09.html: "Relegated"), mas foi readmitido em 2009/10, depois da exclusão do Vittoriosa Stars e do Marsaxlokk (RSSSF, malt2010.html); pela regra do projeto (rebaixado = quem não está na seguinte), não caiu
- Msida Saint-Joseph: perdeu a barragem de rebaixamento (RSSSF, malt09.html: "Msida St. Joseph relegated"), mas foi readmitido em 2009/10, depois da exclusão do Vittoriosa Stars e do Marsaxlokk (RSSSF, malt2010.html); pela regra do projeto (rebaixado = quem não está na seguinte), não caiu
- rebaixados (—) diferentes da marca da Wikipédia (Marsaxlokk)

### 2009/10

- 6 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- Valletta x Hibernians (3-1): mando da nota da matriz da Wikipédia e da RSSSF; a célula da matriz dá Hibernians 1-3 Valletta
- 3 jogos da RSSSF de clubes com os resultados anulados, fora do pacote: Vittoriosa Stars e Marsaxlokk foram rebaixados no começo da temporada por suborno em jogos de 2008/09 (RSSSF, malt2010.html: "Vittoriosa Stars and Marsaxlokk excluded after start of season and replaced by Msida St. Joseph and Ħamrun Spartans"; os resultados deles foram anulados, e a tabela oficial não os tem)
- RSSSF rodada a rodada: 132 de 132 jogos da matriz com par nela (3ª fonte do placar)
- ogol: 132 de 132 jogos da matriz com par nele (data, hora, rodada)
- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Qormi 0-2 Sliema Wanderers (2010-06-01)
- a ordem oficial (Grupo do título) entre Sliema Wanderers e Qormi (empatados) é a do desempate depois da tabela; o critério calculado (saldo) os inverte
- tabela (Grupo de rebaixamento) da RSSSF x jogos — Msida Saint-Joseph tabela [24, 4, 4, 16, 24, 51, 11] jogos [24, 4, 4, 16, 24, 51, 1] (a tabela da Wikipédia fecha com os jogos)

### 2010/11

- ogol: 132 de 132 jogos da matriz com par nele (data, hora, rodada)

### 2011/12

- 7 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- ogol: 192 de 192 jogos da matriz com par nele (data, hora, rodada)
- placar diferente — Balzan x Hamrun Spartans (2011-08-21): matriz da Wikipédia 2-0, ogol 1-3 (fica a matriz, que fecha melhor com as tabelas)
- tabela (Primeira fase) da Wikipédia x jogos — Tarxien Rainbows tabela [22, 5, 3, 14, 26, 44, 18] jogos [22, 4, 4, 14, 26, 46, 16]
- tabela (Primeira fase) da Wikipédia x jogos — Marsaxlokk tabela [22, 3, 2, 17, 25, 53, 11] jogos [22, 3, 3, 16, 27, 53, 12]
- tabela (Primeira fase) da RSSSF x jogos — Tarxien Rainbows tabela [22, 5, 3, 14, 26, 44, 18] jogos [22, 4, 4, 14, 26, 46, 16]
- tabela (Primeira fase) da RSSSF x jogos — Marsaxlokk tabela [22, 3, 2, 17, 25, 53, 11] jogos [22, 3, 3, 16, 27, 53, 12]
- tabela (Grupo do título) da Wikipédia x jogos — Floriana tabela [32, 16, 6, 10, 46, 32, 29] jogos [32, 16, 6, 10, 47, 35, 29]
- tabela (Grupo do título) da Wikipédia x jogos — Sliema Wanderers tabela [32, 9, 14, 9, 43, 50, 23] jogos [32, 9, 14, 9, 47, 47, 23]
- tabela (Grupo do título) da Wikipédia x jogos — Balzan tabela [32, 9, 6, 17, 36, 64, 15] jogos [32, 9, 6, 17, 36, 67, 15]
- tabela (Grupo do título) da RSSSF x jogos — Valletta tabela [32, 25, 5, 2, 75, 24, 53] jogos [32, 25, 5, 2, 75, 24, 54] (a tabela da Wikipédia fecha com os jogos)
- tabela (Grupo do título) da RSSSF x jogos — Hibernians tabela [32, 22, 6, 4, 74, 26, 47] jogos [32, 22, 6, 4, 74, 26, 46] (a tabela da Wikipédia fecha com os jogos)
- tabela (Grupo do título) da RSSSF x jogos — Floriana tabela [32, 16, 6, 10, 47, 35, 33] jogos [32, 16, 6, 10, 47, 35, 29]
- tabela (Grupo do título) da RSSSF x jogos — Sliema Wanderers tabela [32, 9, 14, 9, 47, 47, 24] jogos [32, 9, 14, 9, 47, 47, 23]
- tabela (Grupo do título) da RSSSF x jogos — Balzan tabela [32, 9, 6, 17, 36, 67, 18] jogos [32, 9, 6, 17, 36, 67, 15]
- tabela (Grupo de rebaixamento) da Wikipédia x jogos — Tarxien Rainbows tabela [32, 11, 3, 18, 45, 54, 27] jogos [32, 10, 4, 18, 45, 56, 25]
- tabela (Grupo de rebaixamento) da Wikipédia x jogos — Marsaxlokk tabela [32, 5, 2, 25, 34, 88, 8] jogos [32, 5, 3, 24, 36, 88, 9]
- tabela (Grupo de rebaixamento) da RSSSF x jogos — Tarxien Rainbows tabela [32, 11, 3, 18, 45, 54, 27] jogos [32, 10, 4, 18, 45, 56, 25]
- tabela (Grupo de rebaixamento) da RSSSF x jogos — Marsaxlokk tabela [32, 5, 2, 25, 34, 88, 8] jogos [32, 5, 3, 24, 36, 88, 9]
- Balzan: pontos oficiais da RSSSF (18: a metade dos pontos da 1ª fase, arredondada para cima, mais os da fase final); a tabela da Wikipédia da fase final dá 15
- Floriana: pontos oficiais da RSSSF (33: a metade dos pontos da 1ª fase, arredondada para cima, mais os da fase final); a tabela da Wikipédia da fase final dá 29
- Hibernians: pontos oficiais da RSSSF (47: a metade dos pontos da 1ª fase, arredondada para cima, mais os da fase final); a tabela da Wikipédia da fase final dá 46
- Sliema Wanderers: pontos oficiais da RSSSF (24: a metade dos pontos da 1ª fase, arredondada para cima, mais os da fase final); a tabela da Wikipédia da fase final dá 23
- Valletta: pontos oficiais da RSSSF (53: a metade dos pontos da 1ª fase, arredondada para cima, mais os da fase final); a tabela da Wikipédia da fase final dá 54
- artilheiro em dois clubes na temporada (Obinna Obiefule: Marsaxlokk,Mosta): fica o 1º

### 2012/13

- RSSSF rodada a rodada: 192 de 192 jogos da matriz com par nela (3ª fonte do placar)
- ogol: 192 de 192 jogos da matriz com par nele (data, hora, rodada)
- placar diferente — Floriana x Hibernians (2013-02-01): matriz da Wikipédia 0-3, ogol 1-0 (fica a matriz, que fecha melhor com as tabelas)
- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Birkirkara 3-1 Hibernians (2013-05-11)
- tabela (Grupo do título) da Wikipédia x jogos — Hibernians tabela [32, 21, 4, 7, 70, 33, 45] jogos [32, 21, 4, 7, 72, 34, 45] (a tabela da RSSSF fecha com os jogos)
- tabela (Grupo do título) da Wikipédia x jogos — Valletta tabela [32, 17, 8, 7, 69, 27, 36] jogos [32, 17, 8, 7, 70, 29, 36] (a tabela da RSSSF fecha com os jogos)
- tabela (Grupo do título) da Wikipédia x jogos — Tarxien Rainbows tabela [32, 14, 6, 12, 54, 51, 29] jogos [32, 14, 6, 12, 53, 51, 29] (a tabela da RSSSF fecha com os jogos)
- artilheiro em dois clubes na temporada (Jose Luis Negrin: Melita,Rabat Ajax): fica o 1º

### 2013/14

- RSSSF rodada a rodada: 192 de 192 jogos da matriz com par nela (3ª fonte do placar)
- ogol: 192 de 192 jogos da matriz com par nele (data, hora, rodada)
- tabela (Primeira fase) da Wikipédia x jogos — Valletta tabela [22, 17, 2, 3, 51, 13, 53] jogos [22, 17, 2, 3, 52, 14, 53] (a tabela da RSSSF fecha com os jogos)
- tabela (Primeira fase) da Wikipédia x jogos — Tarxien Rainbows tabela [22, 4, 4, 14, 26, 45, 16] jogos [22, 4, 4, 14, 27, 46, 16] (a tabela da RSSSF fecha com os jogos)

### 2014/15

- 24 jogos que a matriz da Wikipédia não tem na fase Segunda fase (ela tem 42 dos 66): entram pelo ogol
- RSSSF rodada a rodada: 198 de 198 jogos da matriz com par nela (3ª fonte do placar)
- ogol: 198 de 198 jogos da matriz com par nele (data, hora, rodada)

### 2015/16

- RSSSF rodada a rodada: 198 de 198 jogos da matriz com par nela (3ª fonte do placar)
- ogol: 198 de 198 jogos da matriz com par nele (data, hora, rodada)
- Valletta x Sliema Wanderers (2015-08-28): fica 1-0 (RSSSF e ogol), que fecha melhor com as tabelas; a matriz da Wikipédia dá 0-0

### 2016/17

- 2 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- 1 jogos do ogol sem placar (não disputados: [('DA', 1)]), fora do pacote
- RSSSF rodada a rodada: 198 de 198 jogos da matriz com par nela (3ª fonte do placar)
- ogol: 197 de 198 jogos da matriz com par nele (data, hora, rodada)

### 2017/18

- RSSSF rodada a rodada: 182 de 182 jogos da matriz com par nela (3ª fonte do placar)
- ogol: 182 de 182 jogos da matriz com par nele (data, hora, rodada)

### 2018/19

- 1 jogos do ogol sem placar (não disputados: [('DA', 1)]), fora do pacote
- RSSSF rodada a rodada: 182 de 182 jogos da matriz com par nela (3ª fonte do placar)
- ogol: 181 de 182 jogos da matriz com par nele (data, hora, rodada)
- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Valletta 2-2 Hibernians (2019-05-04)

### 2019/20

- 42 jogos do ogol sem placar (não disputados: [('ANU', 42)]), fora do pacote
- RSSSF rodada a rodada: 140 de 140 jogos da matriz com par nela (3ª fonte do placar)
- ogol: 140 de 140 jogos da matriz com par nele (data, hora, rodada)
- interrompida pela covid-19 depois de 20 rodadas (abandonada em 18/05/2020); o conselho da MFA deu o título ao Floriana em 25/05 e ninguém caiu (RSSSF, malt2020.html)
- campeão declarado: o Floriana, 1º na interrupção, recebeu o título por voto do conselho da MFA em 25/05/2020 (RSSSF, malt2020.html: "Floriana awarded title on May 25")

### 2020/21

- 40 jogos do ogol sem placar (não disputados: [('ANU', 40)]), fora do pacote
- RSSSF rodada a rodada: 184 de 184 jogos da matriz com par nela (3ª fonte do placar)
- ogol: 184 de 184 jogos da matriz com par nele (data, hora, rodada)
- placar diferente — Gudja United x Gżira United (2021-02-03): matriz da Wikipédia 0-3, ogol 1-1 (fica a matriz, que fecha melhor com as tabelas)
- abandonada em 09/04/2021 depois da 23ª rodada; a tabela do abandono foi declarada final, com o Ħamrun campeão e os 4 últimos rebaixados (RSSSF, malt2021.html; Wikipédia)
- campeão declarado: a tabela do abandono foi declarada final, com o Ħamrun Spartans em 1º (RSSSF, malt2021.html: "table at abandonment declared final")

### 2021/22

- RSSSF rodada a rodada: 162 de 162 jogos da matriz com par nela (3ª fonte do placar)
- ogol: 162 de 162 jogos da matriz com par nele (data, hora, rodada)

### 2022/23

- RSSSF rodada a rodada: 182 de 182 jogos da matriz com par nela (3ª fonte do placar)
- ogol: 182 de 182 jogos da matriz com par nele (data, hora, rodada)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Balzan', 'Hibernians'])

### 2023/24

- RSSSF rodada a rodada: 182 de 182 jogos da matriz com par nela (3ª fonte do placar)
- ogol: 182 de 182 jogos da matriz com par nele (data, hora, rodada)
- St. Lucia x Gudja United (2023-10-21): fica 0-0 (RSSSF e ogol), que fecha melhor com as tabelas; a matriz da Wikipédia dá 1-1

### 2024/25

- RSSSF rodada a rodada: 192 de 192 jogos da matriz com par nela (3ª fonte do placar)
- ogol: 192 de 192 jogos da matriz com par nele (data, hora, rodada)
- 5 jogo(s) depois da tabela (fora dos números da liga): semifinal Sliema Wanderers 0-1 Birkirkara (2025-05-04); semifinal Floriana 0-0 Hamrun Spartans (2025-05-05); disputa do 3º lugar Sliema Wanderers 0-4 Floriana (2025-05-09); final Birkirkara 0-1 Hamrun Spartans (2025-05-10); desempate Naxxar Lions 1-0 Melita (2025-05-09)
- classificação agregada da Wikipédia x jogos dos dois turnos: fecha em todos os clubes

### 2025/26

- Birkirkara x Hamrun Spartans (0-2): o ogol dá o jogo na outra casa; fica o mando da matriz da Wikipédia
- Gżira United x Naxxar Lions (2-1): o ogol dá o jogo na outra casa; fica o mando da matriz da Wikipédia
- ogol: 192 de 192 jogos da matriz com par nele (data, hora, rodada)
- 7 jogo(s) depois da tabela (fora dos números da liga): desempate Żabbar St. Patrick 2-3 Tarxien Rainbows (2026-05-05); semifinal Valletta 0-0 Floriana (2026-05-09); semifinal Marsaxlokk 2-1 Hamrun Spartans (2026-05-09); disputa do 3º lugar Valletta 0-2 Hamrun Spartans (2026-05-15); final Floriana 2-1 Marsaxlokk (2026-05-16); desempate Mosta 1-0 Naxxar Lions (2026-05-10); desempate Tarxien Rainbows 0-2 Żabbar St. Patrick (2026-05-10)
- a ordem oficial (2º Turno - Grupo de rebaixamento) entre Tarxien Rainbows e Żabbar St. Patrick (empatados) é a do desempate depois da tabela; o critério calculado (saldo) os inverte
- classificação agregada da Wikipédia x jogos dos dois turnos: fecha em todos os clubes

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_mlt.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/mlt-1/wikipedia/_redirecionamentos.json`), com as junções que a Wikipédia faz (Valletta United no Valletta, Ħamrun United no Hamrun Spartans, Sliema Athletics no Sliema Wanderers, Vittoriosa Rovers no Vittoriosa Stars...).
- Os links que não são de clube ficam com chave própria: King's Own Malta Regiment (1918/19), Malta University (1909/10), Cottonera (o artigo das Três Cidades) e Malta Police; os times militares e de bairro sem artigo ficam com o nome da tabela.
- Nas fontes sem link (ogol, RSSSF): o código do ogol (os nomes de patrocínio) e os padrões do cadastro; os nomes curtos das rodadas da RSSSF entre os clubes da temporada (`nome_rs_curto`, com `NOMES_EPOCA`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Datas de 1909/10 a 1991/92 e de 1993/94 a 1995/96:** nenhuma fonte tem a data jogo a jogo (só algumas fichas de desempate da Wikipédia); esses jogos ficam só com o placar da matriz. Em 1996/97 e 1997/98 a RSSSF dá os dias da rodada ("[Aug 24,25,26]"), e só 31 e 21 jogos têm a data; em 1992/93 a RSSSF tem as datas, mas sem o mando (86 dos 90 jogos casados pelo par e pelo placar).
- **Intervalo de datas (D-228, Guilherme, 25/12/2026):** 198 jogos de 1996/97 e 1997/98 com só os dias da rodada na RSSSF ("Round 1 [Aug 24,25,26]", "Round 2 [Sep 5-7]", "Round 6 [Oct 15, Nov 8, Dec 3]"): 198 sem data, com "data entre ... (a página dá só o intervalo)" na observação (do 1º ao último dia do colchete), e 0 com a data exata de outra fonte (0 fora do intervalo); nessas temporadas não há o ogol nem as fichas da Wikipédia.
- **Rodadas antes de 1995/96:** não há (1993/94: a matriz da RSSSF, sem rodada).
- **2010/11, 2011/12 e 2025/26:** a RSSSF só tem as tabelas; a data, a hora e a rodada são as do ogol, sem a 3ª fonte do placar.
- **Autores dos gols:** só em 2004/05 (as rodadas da RSSSF); as fichas do ogol não foram baixadas.
- **Cartões, estádio, público e árbitro:** não há fonte em lote.
- **O mini-torneio de rebaixamento de 1988/89:** a RSSSF só dá a tabela.
