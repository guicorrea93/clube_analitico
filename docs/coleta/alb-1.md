# Campeonato Albanês — coleta de dados

Gerado por `python coleta/alb-1/importar.py`. Pacote em `data/coleta/alb-1/pacote/`.

**Edições:** 87, de 1930 a 2025/26: os títulos oficiais da lista da RSSSF (albachamp.html, "Number of Wins (87; does not include tournaments 1939-1942)"): 1930 a 1934, 1936 e 1937; 1945 a 1961; 1962/63 a 1966/67; 1968; 1969/70 a 2025/26. Ficam de fora os torneios da ocupação italiana (1939, 1940 e 1942, que a federação não reconhece), a 1948/49 anulada (alba49.html; a de 1949 é a alba49a.html), as barragens com a 2ª divisão e 2026/27.

**Total:** 13820 jogos (5813 com data, 6263 com rodada), 33206 gols (3909 com autor), 47 clubes. Sem a ESPN e sem o football-data (não têm a liga albanesa): sem cartões.

**Intervalo de datas (D-228 e D-245, 25 e 26/12/2026):** 143 jogos sob intervalo de datas nas rodadas da RSSSF (1996/97 a 1998/99: "Round 18 [Aug 2,3]", "Round 6 [Oct 17,18,20]"). Ficam sem data, com "data entre ... (a página dá só o intervalo)" na observação, 23: os de 1996/97 (sem outra fonte) e os das rodadas em que o ogol põe todos os jogos num dia só FORA do intervalo ("...; o ogol dá 06/11/1998, fora dele"). Ficam com o dia do ogol dentro do intervalo, com "(...; dia do ogol)" (D-245), 96: também os das rodadas em que o ogol põe todos os jogos do intervalo num dia só (até 25/12, pela PE-58, eles ficavam sem data). 24 ficam com o dia do ogol fora do intervalo, onde ele dá dias diferentes (em 1998/99, quase sempre 1 dia antes), e a observação diz.

**W.O. pela nota (item 4 do parecer de 26/12/2026, fora_de_campo.py):** 7 jogos cuja nota (da matriz da Wikipédia ou da RSSSF) diz que o resultado foi dado fora de campo ganham a marca "awd", com "W.O.: vitória dada ao ..." na observação (o placar fica o da matriz, que as tabelas contam): 1966/67 6, 1996/97 1.

**Fontes:**
- ogol (zerozero: "liga-albanesa"): base dos jogos desde 1997/98, com data, hora (a do ogol, que vem no horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e rodada (as edições de antes vêm vazias); calendários em `data/cache/ogol-alb-1/`; a 2026/27, para saber quem caiu em 2025/26;
- Wikipédia (en): a matriz de resultados de todas as temporadas (base dos jogos de 1930 a 1996/97; depois, conferência jogo a jogo), as tabelas (ordem oficial, punições, notas, os bônus de 1989/90 e 1995/96) e as fichas das decisões;
- RSSSF (tablesa, uma página por temporada): as tabelas (a conferência), a matriz de 1930 a 1949 e de 2011/12 (o 3º placar e o mando), as rodadas com a data desde 1994/95 (de 1994/95 a 1996/97, a rodada e a data dos jogos da matriz; depois, voto na conferência), os autores dos gols de 1999/00 a 2008/09, as decisões depois da tabela (finais, desempates, Final Four), o artilheiro (as 13 temporadas cuja página o traz) e a lista de campeões (albachamp.html).

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. De 1930 a 1949, o par com os dois jogos trocados de casa na matriz da Wikipédia (os mesmos resultados) fica com o mando da matriz da RSSSF, a fonte que a Wikipédia cita. Quando os jogos da matriz não fecham com as tabelas publicadas (e as duas tabelas concordam), a classificação final fica com os números publicados, com a observação na linha. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18: desistência, dissolução, exclusão e troca administrativa não são queda em campo). Pontos: 2 por vitória até 1995/96 (com os bônus de 1989/90 e 1995/96), 3 desde 1996/97. As decisões depois da tabela entre clubes da 1ª divisão ficam na fase "Desempate" (título, queda, vaga europeia), "Final" (os campeões dos grupos) ou nas fases do Final Four, fora dos números da liga.

**Formatos:** pontos corridos em quase todas as temporadas (5 a 18 clubes; de 2 a 4 turnos). Grupos e final em 1931, 1945, 1946 e 1948; 1ª fase e grupos do título e de rebaixamento em 1950 (a tabela publicada é a final, acumulada), 1952 (o grupo final do zero), 1976/77, 1987/88 e 1988/89; 1996/97 interrompida pela crise e retomada em três grupos; Final Four em 2023/24 e 2024/25; grupo dos 4 com a metade dos pontos em 2025/26.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 90 tabelas, confronto direto em 13, número de vitórias em 1).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1930 | 6 | 32 | 81 | 0 | 1 / 1 | Tirana | — |
| 1931 | 7 | 20 | 58 | 0 | 3 / 1 | Tirana | — |
| 1932 | 5 | 20 | 87 | 0 | 2 / 0 | Tirana | — |
| 1933 | 5 | 20 | 63 | 0 | 2 / 0 | Skënderbeu | — |
| 1934 | 7 | 42 | 154 | 0 | 2 / 0 | Tirana | — |
| 1936 | 8 | 56 | 169 | 0 | 0 / 2 | Tirana | — |
| 1937 | 10 | 91 | 311 | 0 | 2 / 0 | Tirana | — |
| 1945 | 12 | 62 | 210 | 3 | 2 / 2 | Vllaznia | — |
| 1946 | 12 | 62 | 184 | 5 | 2 / 2 | Vllaznia | — |
| 1947 | 9 | 72 | 298 | 0 | 0 / 2 | Partizani Tirana | — |
| 1948 | 14 | 84 | 322 | 8 | 4 / 0 | Partizani Tirana | — |
| 1949 | 9 | 72 | 262 | 0 | 2 / 0 | Partizani Tirana | — |
| 1950 | 12 | 96 | 383 | 0 | 0 / 1 | Dinamo City | — |
| 1951 | 14 | 182 | 671 | 0 | 0 / 2 | Dinamo City | — |
| 1952 | 20 | 144 | 500 | 0 | 4 / 4 | Dinamo City | — |
| 1953 | 10 | 90 | 259 | 0 | 2 / 0 | Dinamo City | — |
| 1954 | 12 | 132 | 397 | 0 | 2 / 0 | Partizani Tirana | — |
| 1955 | 16 | 240 | 631 | 0 | 0 / 2 | Dinamo City | — |
| 1956 | 9 | 72 | 192 | 0 | 0 / 2 | Dinamo City | — |
| 1957 | 8 | 57 | 171 | 0 | 2 / 0 | Partizani Tirana | — |
| 1958 | 8 | 56 | 131 | 0 | 0 / 2 | Partizani Tirana | — |
| 1959 | 8 | 56 | 138 | 0 | 2 / 0 | Partizani Tirana | — |
| 1960 | 10 | 90 | 219 | 0 | 2 / 0 | Dinamo City | — |
| 1961 | 10 | 92 | 243 | 0 | 2 / 0 | Partizani Tirana | — |
| 1962/63 | 12 | 132 | 362 | 0 | 2 / 0 | Partizani Tirana | — |
| 1963/64 | 12 | 132 | 347 | 0 | 0 / 2 | Partizani Tirana | — |
| 1964/65 | 12 | 132 | 307 | 0 | 2 / 0 | Tirana | — |
| 1965/66 | 12 | 133 | 319 | 0 | 0 / 2 | Tirana | — |
| 1966/67 | 12 | 132 | 320 | 0 | 0 / 2 | Dinamo City | — |
| 1968 | 14 | 182 | 486 | 0 | 0 / 2 | Tirana | — |
| 1969/70 | 14 | 182 | 406 | 0 | 0 / 2 | Tirana | — |
| 1970/71 | 14 | 182 | 381 | 0 | 2 / 0 | Partizani Tirana | — |
| 1971/72 | 14 | 182 | 410 | 0 | 0 / 2 | Vllaznia | — |
| 1972/73 | 14 | 182 | 366 | 0 | 2 / 0 | Dinamo City | — |
| 1973/74 | 14 | 182 | 305 | 0 | 1 / 1 | Vllaznia | — |
| 1974/75 | 14 | 182 | 380 | 0 | 2 / 0 | Dinamo City | — |
| 1975/76 | 12 | 132 | 258 | 0 | 0 / 2 | Dinamo City | — |
| 1976/77 | 12 | 192 | 364 | 0 | 0 / 6 | Dinamo City | — |
| 1977/78 | 12 | 134 | 266 | 0 | 0 / 2 | Vllaznia | — |
| 1978/79 | 14 | 182 | 388 | 0 | 2 / 0 | Partizani Tirana | — |
| 1979/80 | 14 | 182 | 423 | 0 | 0 / 2 | Dinamo City | — |
| 1980/81 | 14 | 181 | 354 | 0 | 0 / 2 | Partizani Tirana | — |
| 1981/82 | 14 | 182 | 347 | 0 | 0 / 2 | Tirana | — |
| 1982/83 | 14 | 182 | 366 | 0 | 2 / 0 | Vllaznia | — |
| 1983/84 | 14 | 182 | 328 | 0 | 2 / 0 | Elbasani | — |
| 1984/85 | 14 | 182 | 365 | 0 | 0 / 2 | Tirana | — |
| 1985/86 | 14 | 182 | 460 | 0 | 0 / 2 | Dinamo City | — |
| 1986/87 | 14 | 182 | 393 | 0 | 0 / 2 | Partizani Tirana | Flamurtari -3 pontos; Dinamo City -3 pontos; Tirana -3 pontos; Apolonia -6 pontos |
| 1987/88 | 14 | 242 | 547 | 0 | 2 / 4 | Tirana | — |
| 1988/89 | 12 | 192 | 439 | 0 | 6 / 0 | Tirana | — |
| 1989/90 | 12 | 198 | 446 | 0 | 2 / 0 | Dinamo City | Partizani Tirana -2 pontos; Apolonia -1 pontos; Besëlidhja Lezhë -3 pontos |
| 1990/91 | 14 | 273 | 649 | 0 | 2 / 0 | Flamurtari | — |
| 1991/92 | 16 | 240 | 534 | 0 | 0 / 2 | Vllaznia | Flamurtari -6 pontos; Apolonia -2 pontos |
| 1992/93 | 16 | 240 | 545 | 0 | 2 / 0 | Partizani Tirana | — |
| 1993/94 | 14 | 182 | 388 | 0 | 2 / 0 | Teuta | — |
| 1994/95 | 16 | 240 | 525 | 0 | 2 / 0 | Tirana | — |
| 1995/96 | 18 | 306 | 683 | 0 | 2 / 0 | Tirana | — |
| 1996/97 | 18 | 193 | 441 | 1 | 8 / 0 | Tirana | Flamurtari -4 pontos |
| 1997/98 | 18 | 306 | 783 | 0 | 2 / 0 | Vllaznia | — |
| 1998/99 | 16 | 240 | 618 | 0 | 2 / 0 | Tirana | — |
| 1999/00 | 14 | 184 | 410 | 167 | 2 / 0 | Tirana | — |
| 2000/01 | 14 | 182 | 475 | 225 | 2 / 0 | Vllaznia | — |
| 2001/02 | 14 | 182 | 467 | 446 | 2 / 0 | Dinamo City | — |
| 2002/03 | 14 | 183 | 460 | 445 | 2 / 0 | Tirana | — |
| 2003/04 | 10 | 180 | 543 | 514 | 2 / 0 | Tirana | — |
| 2004/05 | 10 | 180 | 509 | 459 | 2 / 0 | Tirana | — |
| 2005/06 | 10 | 181 | 415 | 369 | 2 / 0 | Elbasani | — |
| 2006/07 | 12 | 198 | 471 | 439 | 2 / 0 | Tirana | — |
| 2007/08 | 12 | 198 | 463 | 428 | 2 / 0 | Dinamo City | — |
| 2008/09 | 12 | 198 | 427 | 399 | 2 / 0 | Tirana | — |
| 2009/10 | 12 | 198 | 448 | 0 | 2 / 0 | Dinamo City | Kastrioti -3 pontos |
| 2010/11 | 12 | 198 | 517 | 0 | 2 / 0 | Skënderbeu | Flamurtari -3 pontos; Elbasani -3 pontos |
| 2011/12 | 14 | 182 | 461 | 0 | 2 / 0 | Skënderbeu | Laçi -6 pontos; Pogradeci -3 pontos; Dinamo City -3 pontos |
| 2012/13 | 14 | 182 | 433 | 0 | 1 / 1 | Skënderbeu | — |
| 2013/14 | 12 | 198 | 453 | 0 | 2 / 0 | Skënderbeu | Flamurtari -3 pontos; Besa Kavajë -3 pontos |
| 2014/15 | 10 | 180 | 377 | 0 | 2 / 0 | Skënderbeu | Vllaznia -3 pontos |
| 2015/16 | 10 | 180 | 394 | 0 | 2 / 0 | Skënderbeu | Flamurtari -3 pontos |
| 2016/17 | 10 | 180 | 340 | 0 | 2 / 0 | Kukësi | Flamurtari -6 pontos |
| 2017/18 | 10 | 180 | 458 | 0 | 2 / 0 | Skënderbeu | — |
| 2018/19 | 10 | 180 | 372 | 0 | 2 / 0 | Partizani Tirana | — |
| 2019/20 | 10 | 180 | 454 | 0 | 2 / 0 | Tirana | — |
| 2020/21 | 10 | 180 | 378 | 0 | 2 / 0 | Teuta | — |
| 2021/22 | 10 | 180 | 408 | 0 | 2 / 0 | Tirana | — |
| 2022/23 | 10 | 180 | 399 | 0 | 2 / 0 | Partizani Tirana | — |
| 2023/24 | 10 | 184 | 418 | 1 | 2 / 0 | Egnatia | — |
| 2024/25 | 10 | 184 | 409 | 0 | 2 / 0 | Egnatia | — |
| 2025/26 | 10 | 186 | 414 | 0 | 4 / 0 | Egnatia | — |

## Conferência e ocorrências, temporada a temporada

### 1930

- 2 jogo(s) depois da tabela (fora dos números da liga): desempate Skënderbeu 0-2 Tirana (1930-06-29); desempate Tirana 2-0 Skënderbeu (1930-07-06)
- matriz da RSSSF (3ª fonte dos placares): 30 de 30 jogos da matriz da Wikipédia com par nela
- tabela da Wikipédia x jogos — Vllaznia tabela [10, 4, 5, 1, 20, 14, 13] jogos [10, 4, 5, 1, 20, 15, 13] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Flamurtari tabela [10, 1, 2, 7, 4, 13, 4] jogos [10, 1, 2, 7, 5, 13, 4] (a tabela da RSSSF fecha com os jogos)

### 1931

- 2 jogo(s) depois da tabela (fora dos números da liga): final Tirana 1-1 Teuta (1931-06-28); final Teuta 0-3 Tirana (1931-07-05)
- matriz da RSSSF (3ª fonte dos placares): 18 de 18 jogos da matriz da Wikipédia com par nela
- tabela (B) da Wikipédia x jogos — Elbasani tabela [6, 3, 0, 3, 10, 6, 6] jogos [6, 3, 0, 3, 9, 10, 6] (a tabela da RSSSF fecha com os jogos)
- Flamurtari não está na temporada seguinte, mas não caiu: não houve 2ª divisão em 1931 (RSSSF, alba31.html: "Second Level: Not contested"); ficou fora da liga de 1932 sem queda em campo (o motivo não está nas fontes)
- Tomori não está na temporada seguinte, mas não caiu: não houve 2ª divisão em 1931 (RSSSF, alba31.html: "Second Level: Not contested"); ficou fora da liga de 1932 sem queda em campo (o motivo não está nas fontes)
- D-247: os 5 eliminados na primeira fase (grupos de tamanhos diferentes) na ordem dos pontos por jogo, do saldo por jogo e dos gols pró por jogo

### 1932

- matriz da RSSSF (3ª fonte dos placares): 20 de 20 jogos da matriz da Wikipédia com par nela
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Vllaznia', 'Teuta'])
- Elbasani não está na temporada seguinte, mas não caiu: a 2ª divisão de 1932 foi um torneio de demonstração (RSSSF, alba32.html: "played as a demonstration tournament"); ficou fora da liga de 1933 sem queda em campo (o motivo não está nas fontes)

### 1933

- 2 jogos (1 pares) com o mando da matriz da RSSSF: a da Wikipédia, que a cita como fonte, dá os dois jogos do par trocados de casa (os mesmos resultados; as tabelas não mudam): Teuta x Tirana
- matriz da RSSSF (3ª fonte dos placares): 20 de 20 jogos da matriz da Wikipédia com par nela
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Teuta', 'Tirana'])

### 1934

- matriz da RSSSF (3ª fonte dos placares): 42 de 42 jogos da matriz da Wikipédia com par nela

### 1936

- placar diferente na RSSSF — Besa Kavajë x Flamurtari (rodada None): matriz 4-0, RSSSF 6-0 (fica a matriz, que fecha melhor com as tabelas)
- matriz da RSSSF (3ª fonte dos placares): 54 de 56 jogos da matriz da Wikipédia com par nela
- tabela da Wikipédia x jogos — Besa Kavajë tabela [14, 4, 5, 5, 21, 22, 13] jogos [14, 4, 5, 5, 19, 22, 13]
- tabela da Wikipédia x jogos — Skënderbeu tabela [14, 5, 4, 5, 20, 18, 14] jogos [14, 5, 4, 5, 22, 18, 14]
- tabela da RSSSF x jogos — Besa Kavajë tabela [14, 4, 5, 5, 21, 22, 13] jogos [14, 4, 5, 5, 19, 22, 13]
- tabela da RSSSF x jogos — Skënderbeu tabela [12, 4, 3, 5, 16, 18, 11] jogos [14, 5, 4, 5, 22, 18, 14]
- tabela da RSSSF x jogos — Flamurtari tabela [12, 3, 2, 7, 14, 31, 8] jogos [14, 3, 3, 8, 14, 35, 9] (a tabela da Wikipédia fecha com os jogos)
- os jogos da matriz não fecham com as tabelas publicadas em 1 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Besa Kavajë', 'Skënderbeu'])

### 1937

- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Flamurtari 2-1 Tomori (1938-02-27)
- 2 jogos (1 pares) com o mando da matriz da RSSSF: a da Wikipédia, que a cita como fonte, dá os dois jogos do par trocados de casa (os mesmos resultados; as tabelas não mudam): Flamurtari x Tirana
- matriz da RSSSF (3ª fonte dos placares): 90 de 90 jogos da matriz da Wikipédia com par nela
- a ordem oficial entre Flamurtari e Tomori (empatados) é a do desempate depois da tabela; o critério calculado (saldo) os inverte
- Besëlidhja Lezhë não está na temporada seguinte, mas não caiu: o campeonato parou depois de 1937 (a ocupação italiana; os torneios de 1939 a 1942 não são oficiais) e só voltou em 1945, sem este clube (RSSSF, alba37.html: "Second Level: Not contested"; alba45.html)
- Pogradeci não está na temporada seguinte, mas não caiu: o campeonato parou depois de 1937 (a ocupação italiana; os torneios de 1939 a 1942 não são oficiais) e só voltou em 1945, sem este clube (RSSSF, alba37.html: "Second Level: Not contested"; alba45.html)

### 1945

- 2 jogo(s) depois da tabela (fora dos números da liga): final Tirana 1-2 Vllaznia (1945-12-23); final Vllaznia 2-1 Tirana (1945-12-26)
- 20 jogos (10 pares) com o mando da matriz da RSSSF: a da Wikipédia, que a cita como fonte, dá os dois jogos do par trocados de casa (os mesmos resultados; as tabelas não mudam): Besa Kavajë x Teuta, Liria Korçë x Teuta, Flamurtari x Vllaznia, Flamurtari x Liria Korçë, Tomori x Vllaznia, Skënderbeu x Tirana, Elbasani x Skënderbeu, Apolonia x Elbasani, Luftëtari x Skënderbeu, Luftëtari x Ylli Shkodër
- placar diferente na RSSSF — Teuta x Tomori (rodada None): matriz 1-0, RSSSF 2-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Tomori x Teuta (rodada None): matriz 0-2, RSSSF 0-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Apolonia x Luftëtari (rodada None): matriz 1-0, RSSSF 2-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Luftëtari x Apolonia (rodada None): matriz 2-1, RSSSF 2-0 (fica a matriz, que fecha melhor com as tabelas)
- matriz da RSSSF (3ª fonte dos placares): 60 de 60 jogos da matriz da Wikipédia com par nela
- tabela (A) da RSSSF x jogos — Teuta tabela [10, 5, 2, 3, 10, 8, 12] jogos [10, 5, 2, 3, 10, 7, 12] (a tabela da Wikipédia fecha com os jogos)
- tabela (A) da RSSSF x jogos — Tomori tabela [10, 1, 1, 8, 7, 38, 3] jogos [10, 1, 1, 8, 6, 38, 3] (a tabela da Wikipédia fecha com os jogos)
- tabela (B) da Wikipédia x jogos — Ylli Shkodër tabela [10, 5, 1, 4, 27, 12, 11] jogos [10, 5, 1, 4, 29, 15, 11] (a tabela da RSSSF fecha com os jogos)
- tabela (B) da Wikipédia x jogos — Elbasani tabela [10, 5, 0, 5, 20, 15, 10] jogos [10, 4, 2, 4, 14, 17, 10] (a tabela da RSSSF fecha com os jogos)
- tabela (B) da Wikipédia x jogos — Skënderbeu tabela [10, 4, 2, 4, 14, 17, 10] jogos [10, 6, 0, 4, 26, 15, 12] (a tabela da RSSSF fecha com os jogos)
- tabela (B) da Wikipédia x jogos — Apolonia tabela [10, 3, 1, 6, 9, 28, 7] jogos [10, 3, 1, 6, 8, 28, 7] (a tabela da RSSSF fecha com os jogos)
- tabela (B) da Wikipédia x jogos — Luftëtari tabela [10, 3, 0, 7, 8, 30, 6] jogos [10, 2, 0, 8, 6, 32, 4] (a tabela da RSSSF fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial (B); o mais próximo (saldo) difere em 3 posições (ex.: ['Ylli Shkodër', 'Elbasani'])
- Ylli Shkodër não está na temporada seguinte, mas não caiu: dissolvido depois da temporada (RSSSF, alba45.html: "Liria (Korçë) and Ylli (Shkodër) were disbanded after the season")
- Liria Korçë não está na temporada seguinte, mas não caiu: dissolvido depois da temporada (RSSSF, alba45.html: "Liria (Korçë) and Ylli (Shkodër) were disbanded after the season")

### 1946

- 2 jogo(s) depois da tabela (fora dos números da liga): final Flamurtari 0-2 Vllaznia (1946-07-07); final Vllaznia 3-0 Flamurtari (1946-07-14)
- 30 jogos (15 pares) com o mando da matriz da RSSSF: a da Wikipédia, que a cita como fonte, dá os dois jogos do par trocados de casa (os mesmos resultados; as tabelas não mudam): Apolonia x Skënderbeu, Apolonia x Vllaznia, Apolonia x Teuta, Besa Kavajë x Tirana, Besa Kavajë x Skënderbeu, Besa Kavajë x Vllaznia, Tirana x Vllaznia, Skënderbeu x Tirana, Skënderbeu x Vllaznia, Teuta x Tirana, Elbasani x Erzeni, Erzeni x Flamurtari, Erzeni x Luftëtari, Flamurtari x Luftëtari, Luftëtari x Tomori
- Teuta x Besa Kavajë (rodada None): fica 0-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- Elbasani x Naftëtari (rodada None): fica 2-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 3-1
- Besa Kavajë x Teuta (rodada None): fica 1-1 pela RSSSF, que fecha com as tabelas na temporada inteira; a matriz da Wikipédia dá 0-0
- Elbasani x Tomori (rodada None): fica 2-0 pela RSSSF, que fecha com as tabelas na temporada inteira; a matriz da Wikipédia dá 3-1
- Tomori x Elbasani (rodada None): fica 0-3 pela RSSSF, que fecha com as tabelas na temporada inteira; a matriz da Wikipédia dá 0-2
- matriz da RSSSF (3ª fonte dos placares): 60 de 60 jogos da matriz da Wikipédia com par nela
- tabela (A) da Wikipédia x jogos — Apolonia tabela [10, 2, 2, 6, 8, 22, 6] jogos [10, 1, 2, 7, 7, 25, 4] (a tabela da RSSSF fecha com os jogos)
- tabela (A) da Wikipédia x jogos — Skënderbeu tabela [10, 2, 1, 7, 10, 26, 5] jogos [10, 3, 1, 6, 13, 25, 7] (a tabela da RSSSF fecha com os jogos)
- tabela (A) da RSSSF x jogos — Tirana tabela [10, 8, 0, 2, 26, 7, 14] jogos [10, 8, 0, 2, 26, 7, 16] (a tabela da Wikipédia fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial (A); o mais próximo (confronto) difere em 2 posições (ex.: ['Apolonia', 'Skënderbeu'])
- Erzeni não está na temporada seguinte, mas não caiu: desistiu depois da temporada (RSSSF, alba46.html: "Erzeni and Spartaku withdrew after the season")
- Besa Kavajë não está na temporada seguinte, mas não caiu: desistiu depois da temporada (RSSSF, alba46.html: "Besa and Apolonia withdrew after the season")
- Apolonia não está na temporada seguinte, mas não caiu: desistiu depois da temporada (RSSSF, alba46.html: "Besa and Apolonia withdrew after the season")
- Naftëtari não está na temporada seguinte, mas não caiu: desistiu depois da temporada (RSSSF, alba46.html: "Erzeni and Spartaku withdrew after the season")

### 1947

- 22 jogos (11 pares) com o mando da matriz da RSSSF: a da Wikipédia, que a cita como fonte, dá os dois jogos do par trocados de casa (os mesmos resultados; as tabelas não mudam): Elbasani x Partizani Tirana, Elbasani x Vllaznia, Flamurtari x Partizani Tirana, Flamurtari x Teuta, Skënderbeu x Tomori, Luftëtari x Skënderbeu, Luftëtari x Partizani Tirana, Luftëtari x Tomori, Luftëtari x Vllaznia, Tomori x Vllaznia, Teuta x Tirana
- matriz da RSSSF (3ª fonte dos placares): 72 de 72 jogos da matriz da Wikipédia com par nela
- tabela da Wikipédia x jogos — Teuta tabela [16, 6, 3, 7, 30, 25, 15] jogos [16, 5, 3, 8, 29, 26, 13]
- tabela da Wikipédia x jogos — Tirana tabela [16, 5, 4, 7, 26, 51, 14] jogos [16, 6, 4, 6, 27, 50, 16] (a tabela da RSSSF fecha com os jogos)
- tabela da RSSSF x jogos — Teuta tabela [16, 5, 3, 8, 29, 26, 15] jogos [16, 5, 3, 8, 29, 26, 13]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Teuta', 'Tirana'])

### 1948

- 1 jogo(s) depois da tabela (fora dos números da liga): final Partizani Tirana 6-2 Flamurtari (1948-08-05)
- 24 jogos (12 pares) com o mando da matriz da RSSSF: a da Wikipédia, que a cita como fonte, dá os dois jogos do par trocados de casa (os mesmos resultados; as tabelas não mudam): Besa Kavajë x Partizani Tirana, Skënderbeu x Vllaznia, Tirana x Vllaznia, Partizani Tirana x Tirana, Teuta x Tirana, Apolonia x Erzeni, Apolonia x Naftëtari, Flamurtari x Naftëtari, Erzeni x Naftëtari, Erzeni x Lushnja, Luftëtari x Tomori, Lushnja x Naftëtari
- Tirana x Skënderbeu (1-0): a RSSSF dá o jogo na outra casa (rodada None, Dinamo x 17 Nëntori); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Teuta x Skënderbeu (1-0): a RSSSF dá o jogo na outra casa (rodada None, Dinamo x Ylli i Kuq); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Elbasani x Tomori (rodada None): fica 0-2 pela RSSSF, que fecha com as tabelas na temporada inteira; a matriz da Wikipédia dá 3-3
- Tomori x Elbasani (rodada None): fica 3-3 pela RSSSF, que fecha com as tabelas na temporada inteira; a matriz da Wikipédia dá 0-2
- matriz da RSSSF (3ª fonte dos placares): 83 de 83 jogos da matriz da Wikipédia com par nela
- nenhum critério calculado reproduz a ordem oficial (A); o mais próximo (saldo) difere em 2 posições (ex.: ['Besa Kavajë', 'Skënderbeu'])
- Flamurtari não está na temporada seguinte, mas não caiu: a Vlora jogou a liga de 1949 e foi excluída depois de duas rodadas (Wikipédia, 1949: "Vlora were withdraw from the league after two rounds"; RSSSF, alba49a.html: "Vlora excluded")
- D-247: os 12 eliminados na primeira fase (grupos de tamanhos diferentes) na ordem dos pontos por jogo, do saldo por jogo e dos gols pró por jogo

### 1949

- 10 jogos (5 pares) com o mando da matriz da RSSSF: a da Wikipédia, que a cita como fonte, dá os dois jogos do par trocados de casa (os mesmos resultados; as tabelas não mudam): Apolonia x Skënderbeu, Apolonia x Tirana, Apolonia x Teuta, Elbasani x Erzeni, Partizani Tirana x Tirana
- matriz da RSSSF (3ª fonte dos placares): 72 de 72 jogos da matriz da Wikipédia com par nela

### 1950

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)
- tabela da Wikipédia x jogos — Elbasani tabela [16, 5, 3, 8, 18, 28, 13] jogos [16, 5, 3, 8, 18, 30, 13]
- tabela da Wikipédia x jogos — Pogradeci tabela [16, 0, 0, 16, 6, 99, 0] jogos [16, 0, 0, 16, 8, 99, 0]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 7 posições (ex.: ['Besa Kavajë', 'Besëlidhja Lezhë'])
- Besëlidhja Lezhë não está na temporada seguinte, mas não caiu: desistiu depois da temporada (RSSSF, alba50.html: "Lezha withdrew after the season"; a Wikipédia marca a descida, "demoted to the lower league for unknown reasons")
- rebaixados (Pogradeci) diferentes da marca da Wikipédia (Besëlidhja Lezhë, Pogradeci)

### 1951

- tabela da Wikipédia x jogos — Besa Kavajë tabela [26, 14, 1, 11, 54, 38, 29] jogos [26, 14, 1, 11, 56, 38, 29]
- tabela da Wikipédia x jogos — Teuta tabela [26, 10, 6, 10, 41, 55, 26] jogos [26, 11, 5, 10, 42, 55, 27]
- tabela da Wikipédia x jogos — Elbasani tabela [26, 10, 4, 12, 30, 31, 24] jogos [26, 10, 3, 13, 30, 32, 23]
- tabela da Wikipédia x jogos — Luftëtari tabela [26, 5, 3, 18, 29, 73, 13] jogos [26, 5, 3, 18, 29, 75, 13]
- tabela da RSSSF x jogos — Besa Kavajë tabela [26, 14, 1, 11, 54, 38, 29] jogos [26, 14, 1, 11, 56, 38, 29]
- tabela da RSSSF x jogos — Teuta tabela [26, 10, 6, 10, 41, 55, 26] jogos [26, 11, 5, 10, 42, 55, 27]
- tabela da RSSSF x jogos — Elbasani tabela [26, 10, 4, 12, 30, 31, 24] jogos [26, 10, 3, 13, 30, 32, 23]
- tabela da RSSSF x jogos — Luftëtari tabela [26, 5, 3, 18, 29, 73, 13] jogos [26, 5, 3, 18, 29, 75, 13]
- os jogos da matriz não fecham com as tabelas publicadas em 4 clubes: a classificação final fica com os números publicados (observação na linha)

### 1952

- tabela (A) da Wikipédia x jogos — Teuta tabela [12, 5, 3, 4, 11, 12, 13] jogos [12, 5, 3, 4, 11, 14, 13]
- tabela (A) da Wikipédia x jogos — Besa Kavajë tabela [12, 4, 2, 6, 16, 22, 10] jogos [12, 4, 2, 6, 14, 24, 10]
- tabela (A) da Wikipédia x jogos — Luftëtari tabela [12, 2, 2, 8, 14, 26, 6] jogos [12, 2, 2, 8, 14, 22, 6]
- tabela (A) da Wikipédia x jogos — Apolonia tabela [12, 0, 2, 10, 4, 34, 2] jogos [12, 0, 2, 10, 6, 34, 2]
- tabela (A) da RSSSF x jogos — Teuta tabela [12, 5, 3, 4, 11, 12, 13] jogos [12, 5, 3, 4, 11, 14, 13]
- tabela (A) da RSSSF x jogos — Besa Kavajë tabela [12, 4, 2, 6, 16, 22, 10] jogos [12, 4, 2, 6, 14, 24, 10]
- tabela (A) da RSSSF x jogos — Luftëtari tabela [12, 2, 2, 8, 14, 26, 6] jogos [12, 2, 2, 8, 14, 22, 6]
- tabela (A) da RSSSF x jogos — Apolonia tabela [12, 0, 2, 10, 4, 34, 2] jogos [12, 0, 2, 10, 6, 34, 2]
- nenhum critério calculado reproduz a ordem oficial (A); o mais próximo (saldo) difere em 2 posições (ex.: ['Teuta', 'Spartaku Shkodër'])
- tabela da Wikipédia x jogos — Dinamo City tabela [10, 7, 2, 1, 28, 4, 16] jogos [10, 7, 2, 1, 27, 3, 16]
- tabela da Wikipédia x jogos — Vllaznia tabela [10, 5, 2, 3, 21, 20, 12] jogos [10, 5, 2, 3, 20, 19, 12]
- tabela da RSSSF x jogos — Dinamo City tabela [10, 7, 2, 1, 28, 4, 16] jogos [10, 7, 2, 1, 27, 3, 16]
- tabela da RSSSF x jogos — Vllaznia tabela [10, 5, 2, 3, 21, 20, 12] jogos [10, 5, 2, 3, 20, 19, 12]
- Dinamo Vlora não está na temporada seguinte, mas não caiu: substituída pela Dinamo Durrës na temporada seguinte (RSSSF, alba52.html: "Dinamo Vlorë were replaced by Dinamo Durrës for next season"): troca administrativa, não queda em campo
- rebaixados (Apolonia, Besa Kavajë, Besëlidhja Lezhë, Elbasani, Erzeni, Luftëtari, Lushnja, Spartaku Korçë, Spartaku Shkodër, Tomori) diferentes da marca da Wikipédia (Dinamo Vlora)
- D-247: os 14 eliminados na primeira fase (grupos de tamanhos diferentes) na ordem dos pontos por jogo, do saldo por jogo e dos gols pró por jogo

### 1953

- sem ocorrências

### 1954

- sem ocorrências

### 1955

- tabela da Wikipédia x jogos — Flamurtari tabela [30, 10, 11, 9, 33, 37, 31] jogos [30, 11, 10, 9, 33, 36, 32]
- tabela da Wikipédia x jogos — Skënderbeu tabela [30, 10, 8, 12, 37, 37, 28] jogos [30, 10, 7, 13, 36, 37, 27]
- tabela da RSSSF x jogos — Flamurtari tabela [30, 10, 11, 9, 33, 37, 31] jogos [30, 11, 10, 9, 33, 36, 32]
- tabela da RSSSF x jogos — Skënderbeu tabela [30, 10, 8, 12, 37, 37, 28] jogos [30, 10, 7, 13, 36, 37, 27]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Dinamo Durrës', 'Flamurtari'])
- Dinamo Shkodra não está na temporada seguinte, mas não caiu: dissolvida depois da temporada (RSSSF, alba55.html: "Dinamo Shkodër and Dinamo Durrës were dissolved after the season")
- Dinamo Durrës não está na temporada seguinte, mas não caiu: dissolvida depois da temporada (RSSSF, alba55.html: "Dinamo Shkodër and Dinamo Durrës were dissolved after the season")
- Luftëtari i Sh.B.O. "Enver Hoxha" não está na temporada seguinte, mas não caiu: desistiu depois da temporada (RSSSF, alba55.html: "Luftëtari Tiranë and Tekstilisti Yzberish withdrew after the season")
- Tekstilisti Stalin não está na temporada seguinte, mas não caiu: desistiu depois da temporada (RSSSF, alba55.html: "Luftëtari Tiranë and Tekstilisti Yzberish withdrew after the season")

### 1956

- tabela da Wikipédia x jogos — Dinamo City tabela [16, 13, 3, 0, 35, 8, 29] jogos [16, 13, 3, 0, 34, 8, 29]
- tabela da Wikipédia x jogos — Besa Kavajë tabela [16, 4, 4, 8, 21, 30, 12] jogos [16, 4, 4, 8, 21, 29, 12]
- tabela da RSSSF x jogos — Dinamo City tabela [16, 13, 3, 0, 35, 8, 29] jogos [16, 13, 3, 0, 34, 8, 29]
- tabela da RSSSF x jogos — Besa Kavajë tabela [16, 4, 4, 8, 21, 30, 12] jogos [16, 4, 4, 8, 21, 29, 12]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Besa Kavajë', 'Vllaznia'])

### 1957

- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Partizani Tirana 3-1 Dinamo City (1957-07-03)

### 1958

- tabela da Wikipédia x jogos — Dinamo City tabela [14, 6, 4, 4, 28, 18, 16] jogos [14, 5, 5, 4, 27, 18, 15]
- tabela da Wikipédia x jogos — Skënderbeu tabela [14, 3, 6, 5, 9, 16, 12] jogos [14, 3, 7, 4, 9, 15, 13]
- tabela da RSSSF x jogos — Dinamo City tabela [14, 6, 4, 4, 28, 18, 16] jogos [14, 5, 5, 4, 27, 18, 15]
- tabela da RSSSF x jogos — Skënderbeu tabela [14, 3, 6, 5, 9, 16, 12] jogos [14, 3, 7, 4, 9, 15, 13]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1959

- sem ocorrências

### 1960

- sem ocorrências

### 1961

- a RSSSF (alba61.html) marca o Vllaznia e o Tomori como rebaixados, mas a liga seguinte (1962/63, depois de um ano sem campeonato) passou a 12 clubes e os dois a jogaram: pela regra do projeto (rebaixado = quem não está na seguinte), não caíram
- 2 jogo(s) depois da tabela (fora dos números da liga): desempate Partizani Tirana 1-1 Dinamo City; desempate Partizani Tirana 1-0 Dinamo City

### 1962/63

- Tomori x Besa Kavajë: fica 1-2; a matriz da Wikipédia dá 2-1 (invertido), que não fecha com as tabelas

### 1963/64

- Lushnja x Tirana: fica 0-1; a matriz da Wikipédia dá 1-0 (invertido), que não fecha com as tabelas
- tabela da Wikipédia x jogos — Partizani Tirana tabela [22, 15, 7, 0, 46, 10, 37] jogos [22, 16, 6, 0, 47, 10, 38]
- tabela da Wikipédia x jogos — Besa Kavajë tabela [22, 11, 7, 4, 31, 19, 29] jogos [22, 11, 6, 5, 31, 20, 28]
- tabela da RSSSF x jogos — Partizani Tirana tabela [22, 15, 7, 0, 46, 10, 37] jogos [22, 16, 6, 0, 47, 10, 38]
- tabela da RSSSF x jogos — Besa Kavajë tabela [22, 11, 7, 4, 31, 19, 29] jogos [22, 11, 6, 5, 31, 20, 28]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1964/65

- sem ocorrências

### 1965/66

- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Tirana 2-1 Partizani Tirana
- 1 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 0 com o vencedor pelas tabelas, 1 sem decidir (n/p)
- Elbasani x Lushnja: derrota para os dois (RSSSF (alba66.html: "one match (Labinoti-Traktori) was awarded a 0-3 loss against both clubs") e nota da matriz da Wikipédia (o jogo, que terminou 0-2, foi dado como derrota por 0-3 aos dois clubes))
- tabela da Wikipédia x jogos — Elbasani tabela [22, 7, 8, 7, 29, 32, 22] jogos [22, 8, 7, 7, 31, 29, 23]
- tabela da Wikipédia x jogos — Teuta tabela [22, 5, 10, 7, 14, 21, 20] jogos [22, 6, 9, 7, 16, 20, 21]
- tabela da Wikipédia x jogos — Lushnja tabela [22, 5, 3, 14, 18, 38, 13] jogos [22, 5, 2, 15, 18, 37, 12]
- tabela da Wikipédia x jogos — Erzeni tabela [22, 3, 6, 13, 12, 48, 12] jogos [22, 3, 5, 14, 11, 50, 11]
- tabela da RSSSF x jogos — Dinamo City tabela [22, 11, 7, 4, 40, 17, 28] jogos [22, 11, 7, 4, 40, 17, 29] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Elbasani tabela [22, 7, 8, 7, 29, 32, 22] jogos [22, 8, 7, 7, 31, 29, 23]
- tabela da RSSSF x jogos — Teuta tabela [22, 5, 10, 7, 14, 21, 20] jogos [22, 6, 9, 7, 16, 20, 21]
- tabela da RSSSF x jogos — Lushnja tabela [22, 5, 3, 14, 18, 38, 13] jogos [22, 5, 2, 15, 18, 37, 12]
- tabela da RSSSF x jogos — Erzeni tabela [22, 3, 6, 13, 12, 48, 12] jogos [22, 3, 5, 14, 11, 50, 11]
- os jogos da matriz não fecham com as tabelas publicadas em 4 clubes: a classificação final fica com os números publicados (observação na linha)

### 1966/67

- 1 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 0 com o vencedor pelas tabelas, 1 sem decidir (n/p)
- Tirana x Partizani Tirana: derrota para os dois (RSSSF (alba67.html: "one match (17 Nëntori-Partizani) was awarded a 0-3 loss against both clubs") e nota da matriz da Wikipédia (o jogo da 17ª rodada, que terminou 2-0, foi dado como derrota por 0-3 aos dois))
- tabela da Wikipédia x jogos — Dinamo City tabela [22, 17, 4, 1, 59, 19, 38] jogos [22, 16, 5, 1, 59, 20, 37]
- tabela da Wikipédia x jogos — Tirana tabela [19, 15, 3, 1, 42, 14, 33] jogos [22, 14, 4, 4, 41, 22, 32]
- tabela da Wikipédia x jogos — Besa Kavajë tabela [22, 9, 8, 5, 23, 15, 26] jogos [22, 9, 9, 4, 26, 15, 27]
- tabela da Wikipédia x jogos — Partizani Tirana tabela [19, 9, 7, 3, 36, 18, 25] jogos [22, 9, 7, 6, 36, 25, 25]
- tabela da Wikipédia x jogos — Tomori tabela [22, 7, 5, 10, 20, 27, 19] jogos [22, 7, 5, 10, 19, 26, 19]
- tabela da Wikipédia x jogos — Elbasani tabela [22, 6, 5, 11, 18, 30, 17] jogos [22, 6, 6, 10, 17, 28, 18]
- tabela da Wikipédia x jogos — Flamurtari tabela [22, 2, 8, 12, 19, 38, 12] jogos [22, 2, 8, 12, 20, 38, 12]
- tabela da RSSSF x jogos — Dinamo City tabela [22, 17, 4, 1, 59, 19, 38] jogos [22, 16, 5, 1, 59, 20, 37]
- tabela da RSSSF x jogos — Tirana tabela [22, 15, 3, 4, 42, 23, 33] jogos [22, 14, 4, 4, 41, 22, 32]
- tabela da RSSSF x jogos — Besa Kavajë tabela [22, 9, 8, 5, 23, 15, 26] jogos [22, 9, 9, 4, 26, 15, 27]
- tabela da RSSSF x jogos — Partizani Tirana tabela [22, 9, 7, 6, 36, 27, 25] jogos [22, 9, 7, 6, 36, 25, 25]
- tabela da RSSSF x jogos — Tomori tabela [22, 7, 5, 10, 20, 27, 19] jogos [22, 7, 5, 10, 19, 26, 19]
- tabela da RSSSF x jogos — Elbasani tabela [22, 6, 5, 11, 18, 30, 17] jogos [22, 6, 6, 10, 17, 28, 18]
- tabela da RSSSF x jogos — Flamurtari tabela [22, 2, 8, 12, 19, 38, 12] jogos [22, 2, 8, 12, 20, 38, 12]
- os jogos da matriz não fecham com as tabelas publicadas em 5 clubes: a classificação final fica com os números publicados (observação na linha)
- 132 jogos para 12 clubes (esperados 129)

### 1968

- tabela da Wikipédia x jogos — Luftëtari tabela [26, 7, 7, 12, 22, 51, 21] jogos [26, 6, 7, 13, 20, 51, 19]
- tabela da Wikipédia x jogos — Tomori tabela [26, 6, 6, 14, 19, 42, 18] jogos [26, 7, 6, 13, 19, 40, 20]
- tabela da RSSSF x jogos — Dinamo City tabela [26, 18, 2, 6, 66, 28, 38] jogos [26, 18, 2, 6, 68, 28, 38] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Luftëtari tabela [26, 7, 7, 12, 22, 51, 21] jogos [26, 6, 7, 13, 20, 51, 19]
- tabela da RSSSF x jogos — Tomori tabela [26, 6, 6, 14, 19, 40, 18] jogos [26, 7, 6, 13, 19, 40, 20]
- os jogos da matriz não fecham com as tabelas publicadas em 1 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['Luftëtari', 'Besa Kavajë'])

### 1969/70

- tabela da Wikipédia x jogos — Elbasani tabela [26, 10, 7, 9, 30, 25, 27] jogos [26, 10, 7, 9, 29, 26, 27]
- tabela da Wikipédia x jogos — Flamurtari tabela [26, 7, 9, 10, 26, 25, 23] jogos [26, 6, 8, 12, 25, 27, 20]
- tabela da Wikipédia x jogos — Teuta tabela [26, 5, 10, 11, 17, 28, 20] jogos [26, 6, 10, 10, 19, 26, 22]
- tabela da Wikipédia x jogos — Luftëtari tabela [26, 5, 8, 13, 22, 41, 18] jogos [26, 6, 7, 13, 22, 39, 19]
- tabela da Wikipédia x jogos — Apolonia tabela [26, 5, 7, 14, 24, 42, 17] jogos [26, 6, 5, 15, 23, 42, 17]
- tabela da RSSSF x jogos — Elbasani tabela [26, 10, 7, 9, 30, 25, 27] jogos [26, 10, 7, 9, 29, 26, 27]
- tabela da RSSSF x jogos — Flamurtari tabela [26, 7, 9, 10, 26, 25, 23] jogos [26, 6, 8, 12, 25, 27, 20]
- tabela da RSSSF x jogos — Teuta tabela [26, 5, 10, 11, 17, 28, 20] jogos [26, 6, 10, 10, 19, 26, 22]
- tabela da RSSSF x jogos — Luftëtari tabela [26, 5, 8, 13, 22, 41, 18] jogos [26, 6, 7, 13, 22, 39, 19]
- tabela da RSSSF x jogos — Apolonia tabela [26, 5, 7, 14, 24, 42, 17] jogos [26, 6, 5, 15, 23, 42, 17]
- os jogos da matriz não fecham com as tabelas publicadas em 5 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Flamurtari', 'Teuta'])

### 1970/71

- sem ocorrências

### 1971/72

- tabela da Wikipédia x jogos — Vllaznia tabela [26, 15, 10, 1, 48, 15, 40] jogos [26, 15, 10, 1, 47, 14, 40]
- tabela da Wikipédia x jogos — Dinamo City tabela [26, 13, 10, 3, 45, 20, 36] jogos [26, 13, 10, 3, 44, 19, 36]
- tabela da Wikipédia x jogos — Teuta tabela [26, 9, 7, 10, 27, 39, 25] jogos [26, 9, 7, 10, 27, 31, 25] (a tabela da RSSSF fecha com os jogos)
- tabela da RSSSF x jogos — Vllaznia tabela [26, 15, 10, 1, 48, 15, 40] jogos [26, 15, 10, 1, 47, 14, 40]
- tabela da RSSSF x jogos — Dinamo City tabela [26, 13, 10, 3, 45, 20, 36] jogos [26, 13, 10, 3, 44, 19, 36]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1972/73

- sem ocorrências

### 1973/74

- tabela da RSSSF x jogos — Besa Kavajë tabela [26, 8, 14, 4, 20, 14, 30] jogos [26, 8, 14, 4, 21, 15, 30] (a tabela da Wikipédia fecha com os jogos)

### 1974/75

- Skënderbeu x Besa Kavajë: fica 2-3; a matriz da Wikipédia dá 3-2 (invertido), que não fecha com as tabelas

### 1975/76

- tabela da Wikipédia x jogos — Dinamo City tabela [22, 11, 6, 5, 44, 22, 28] jogos [22, 11, 6, 5, 42, 22, 28]
- tabela da Wikipédia x jogos — Vllaznia tabela [22, 10, 5, 7, 34, 27, 25] jogos [22, 11, 5, 6, 35, 24, 27]
- tabela da Wikipédia x jogos — Naftëtari tabela [22, 5, 9, 8, 17, 28, 19] jogos [22, 4, 9, 9, 16, 29, 17]
- tabela da RSSSF x jogos — Dinamo City tabela [22, 11, 6, 5, 44, 22, 28] jogos [22, 11, 6, 5, 42, 22, 28]
- tabela da RSSSF x jogos — Vllaznia tabela [22, 10, 5, 7, 34, 27, 25] jogos [22, 11, 5, 6, 35, 24, 27]
- tabela da RSSSF x jogos — Naftëtari tabela [22, 5, 9, 8, 17, 28, 19] jogos [22, 4, 9, 9, 16, 29, 17]
- os jogos da matriz não fecham com as tabelas publicadas em 3 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Tirana', 'Vllaznia'])

### 1976/77

- tabela da Wikipédia x jogos — Teuta tabela [22, 7, 9, 6, 20, 17, 23] jogos [22, 7, 8, 7, 20, 18, 22]
- tabela da Wikipédia x jogos — Luftëtari tabela [22, 6, 6, 10, 19, 26, 18] jogos [22, 6, 7, 9, 19, 25, 19]
- tabela da RSSSF x jogos — Teuta tabela [22, 7, 9, 6, 20, 17, 23] jogos [22, 7, 8, 7, 20, 18, 22]
- tabela da RSSSF x jogos — Luftëtari tabela [22, 6, 6, 10, 20, 26, 18] jogos [22, 6, 7, 9, 19, 25, 19]
- tabela da RSSSF x jogos — Besa Kavajë tabela [22, 4, 9, 9, 12, 24, 17] jogos [22, 4, 9, 9, 12, 23, 17] (a tabela da Wikipédia fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['Teuta', 'Tirana'])
- tabela da Wikipédia x jogos — Teuta tabela [32, 9, 10, 13, 27, 33, 28] jogos [32, 9, 9, 14, 27, 34, 27]
- tabela da RSSSF x jogos — Teuta tabela [32, 9, 10, 13, 27, 33, 28] jogos [32, 9, 9, 14, 27, 34, 27]
- tabela da Wikipédia x jogos — Luftëtari tabela [32, 9, 11, 12, 29, 32, 29] jogos [32, 9, 12, 11, 28, 31, 30]
- tabela da Wikipédia x jogos — Besa Kavajë tabela [32, 6, 14, 12, 16, 30, 26] jogos [32, 6, 14, 12, 16, 29, 26]
- tabela da RSSSF x jogos — Luftëtari tabela [32, 9, 11, 12, 29, 32, 29] jogos [32, 9, 12, 11, 28, 31, 30]
- tabela da RSSSF x jogos — Besa Kavajë tabela [32, 6, 14, 12, 16, 30, 26] jogos [32, 6, 14, 12, 16, 29, 26]

### 1977/78

- 2 jogo(s) depois da tabela (fora dos números da liga): desempate Elbasani 0-0 Skënderbeu (1978-05-14); desempate Skënderbeu 0-0 Elbasani (1978-05-21)
- tabela da Wikipédia x jogos — Luftëtari tabela [22, 10, 6, 6, 26, 22, 26] jogos [22, 10, 6, 6, 27, 22, 26]
- tabela da Wikipédia x jogos — Flamurtari tabela [22, 7, 9, 6, 25, 20, 23] jogos [22, 7, 9, 6, 25, 21, 23]
- tabela da RSSSF x jogos — Luftëtari tabela [22, 10, 6, 6, 26, 22, 26] jogos [22, 10, 6, 6, 27, 22, 26]
- tabela da RSSSF x jogos — Flamurtari tabela [22, 7, 9, 6, 25, 20, 23] jogos [22, 7, 9, 6, 25, 21, 23]
- tabela da RSSSF x jogos — Elbasani tabela [22, 6, 6, 10, 16, 19, 18] jogos [22, 6, 6, 10, 12, 19, 18] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Skënderbeu tabela [22, 6, 6, 10, 12, 19, 18] jogos [22, 6, 6, 10, 16, 19, 18] (a tabela da Wikipédia fecha com os jogos)
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- a ordem oficial entre Elbasani e Skënderbeu (empatados) é a do desempate depois da tabela; o critério calculado (saldo) os inverte

### 1978/79

- sem ocorrências

### 1979/80

- tabela da Wikipédia x jogos — Tirana tabela [26, 11, 10, 5, 33, 27, 32] jogos [26, 11, 10, 5, 33, 26, 32]
- tabela da Wikipédia x jogos — Partizani Tirana tabela [26, 9, 11, 6, 41, 30, 29] jogos [26, 9, 11, 6, 41, 27, 29]
- tabela da Wikipédia x jogos — Luftëtari tabela [26, 11, 5, 10, 39, 35, 27] jogos [26, 11, 5, 10, 36, 35, 27]
- tabela da Wikipédia x jogos — Apolonia tabela [26, 0, 5, 21, 15, 50, 5] jogos [26, 0, 5, 21, 14, 50, 5]
- tabela da RSSSF x jogos — Tirana tabela [26, 11, 10, 5, 33, 27, 32] jogos [26, 11, 10, 5, 33, 26, 32]
- tabela da RSSSF x jogos — Partizani Tirana tabela [26, 9, 11, 6, 41, 30, 29] jogos [26, 9, 11, 6, 41, 27, 29]
- tabela da RSSSF x jogos — Luftëtari tabela [26, 11, 5, 10, 39, 35, 27] jogos [26, 11, 5, 10, 36, 35, 27]
- tabela da RSSSF x jogos — Apolonia tabela [26, 0, 5, 21, 15, 50, 5] jogos [26, 0, 5, 21, 14, 50, 5]
- os jogos da matriz não fecham com as tabelas publicadas em 4 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (vitorias) difere em 2 posições (ex.: ['Partizani Tirana', 'Flamurtari'])

### 1980/81

- tabela da Wikipédia x jogos — Dinamo City tabela [26, 14, 8, 4, 32, 17, 36] jogos [26, 14, 8, 4, 33, 17, 36]
- tabela da Wikipédia x jogos — Luftëtari tabela [26, 10, 5, 11, 25, 24, 25] jogos [25, 10, 4, 11, 24, 24, 24]
- tabela da Wikipédia x jogos — Skënderbeu tabela [26, 5, 12, 9, 19, 27, 22] jogos [25, 5, 11, 9, 18, 26, 21]
- tabela da RSSSF x jogos — Dinamo City tabela [26, 14, 8, 4, 32, 17, 36] jogos [26, 14, 8, 4, 33, 17, 36]
- tabela da RSSSF x jogos — Luftëtari tabela [26, 10, 5, 11, 25, 24, 25] jogos [25, 10, 4, 11, 24, 24, 24]
- tabela da RSSSF x jogos — Skënderbeu tabela [26, 5, 12, 9, 19, 27, 22] jogos [25, 5, 11, 9, 18, 26, 21]
- os jogos da matriz não fecham com as tabelas publicadas em 3 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 4 posições (ex.: ['Luftëtari', 'Naftëtari'])
- 181 jogos para 14 clubes (esperados 182)

### 1981/82

- tabela da Wikipédia x jogos — Besa Kavajë tabela [26, 9, 7, 10, 20, 28, 25] jogos [26, 9, 7, 10, 23, 28, 25]
- tabela da Wikipédia x jogos — Teuta tabela [26, 8, 8, 10, 19, 24, 24] jogos [26, 8, 8, 10, 19, 27, 24]
- tabela da RSSSF x jogos — Besa Kavajë tabela [26, 9, 7, 10, 20, 28, 25] jogos [26, 9, 7, 10, 23, 28, 25]
- tabela da RSSSF x jogos — Teuta tabela [26, 8, 8, 10, 19, 24, 24] jogos [26, 8, 8, 10, 19, 27, 24]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Besëlidhja Lezhë', 'Besa Kavajë'])

### 1982/83

- sem ocorrências

### 1983/84

- sem ocorrências

### 1984/85

- tabela da Wikipédia x jogos — Elbasani tabela [26, 7, 9, 10, 28, 32, 23] jogos [26, 7, 10, 9, 29, 32, 24]
- tabela da Wikipédia x jogos — Besa Kavajë tabela [26, 7, 8, 11, 28, 32, 22] jogos [26, 6, 9, 11, 28, 33, 21]
- tabela da RSSSF x jogos — Elbasani tabela [26, 7, 9, 10, 28, 32, 23] jogos [26, 7, 10, 9, 29, 32, 24]
- tabela da RSSSF x jogos — Besa Kavajë tabela [26, 7, 8, 11, 28, 32, 22] jogos [26, 6, 9, 11, 28, 33, 21]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 3 posições (ex.: ['Lushnja', 'Teuta'])

### 1985/86

- tabela da Wikipédia x jogos — Elbasani tabela [26, 8, 5, 13, 26, 36, 21] jogos [26, 8, 5, 13, 25, 36, 21]
- tabela da RSSSF x jogos — Dinamo City tabela [26, 15, 8, 3, 49, 20, 38] jogos [26, 16, 7, 3, 50, 20, 39] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Partizani Tirana tabela [26, 11, 9, 6, 34, 28, 31] jogos [26, 11, 8, 7, 34, 29, 30] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Elbasani tabela [26, 8, 5, 13, 26, 36, 21] jogos [26, 8, 5, 13, 25, 36, 21]
- tabela da RSSSF x jogos — Besëlidhja Lezhë tabela [26, 4, 10, 12, 17, 27, 18] jogos [26, 5, 9, 12, 19, 26, 19] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Shkëndija Tiranë tabela [26, 2, 7, 17, 17, 48, 11] jogos [26, 2, 6, 18, 16, 49, 10] (a tabela da Wikipédia fecha com os jogos)
- os jogos da matriz não fecham com as tabelas publicadas em 1 clubes: a classificação final fica com os números publicados (observação na linha)

### 1986/87

- tabela da Wikipédia x jogos — Apolonia tabela [26, 7, 15, 4, 24, 27, 23] jogos [26, 7, 15, 4, 24, 26, 23]
- tabela da Wikipédia x jogos — Skënderbeu tabela [26, 6, 9, 11, 25, 28, 21] jogos [26, 6, 9, 11, 25, 29, 21]
- tabela da RSSSF x jogos — Apolonia tabela [26, 7, 15, 4, 24, 27, 23] jogos [26, 7, 15, 4, 24, 26, 23]
- tabela da RSSSF x jogos — Skënderbeu tabela [26, 6, 9, 11, 25, 28, 21] jogos [26, 6, 9, 11, 25, 29, 21]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1987/88

- tabela da Wikipédia x jogos — Dinamo City tabela [26, 7, 11, 8, 33, 32, 25] jogos [26, 6, 12, 8, 33, 33, 24]
- tabela da Wikipédia x jogos — Luftëtari tabela [26, 7, 10, 9, 19, 19, 24] jogos [26, 7, 11, 8, 20, 19, 25]
- tabela da RSSSF x jogos — Dinamo City tabela [26, 7, 11, 8, 33, 32, 25] jogos [26, 6, 12, 8, 33, 33, 24]
- tabela da RSSSF x jogos — Luftëtari tabela [26, 7, 10, 9, 19, 19, 24] jogos [26, 7, 11, 8, 20, 19, 25]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Dinamo City', 'Luftëtari'])
- tabela da Wikipédia x jogos — Dinamo City tabela [36, 10, 14, 12, 41, 42, 34] jogos [36, 9, 15, 12, 41, 43, 33]
- tabela da Wikipédia x jogos — Luftëtari tabela [36, 11, 11, 14, 31, 34, 33] jogos [36, 11, 12, 13, 32, 34, 34]
- tabela da RSSSF x jogos — Dinamo City tabela [36, 10, 14, 12, 41, 42, 34] jogos [36, 9, 15, 12, 41, 43, 33]
- tabela da RSSSF x jogos — Luftëtari tabela [36, 11, 11, 14, 31, 34, 33] jogos [36, 11, 12, 13, 32, 34, 34]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Dinamo City', 'Luftëtari'])
- rebaixados (Burreli, Luftëtari, Tomori) diferentes da marca da Wikipédia (Luftëtari)

### 1988/89

- sem ocorrências

### 1989/90

- sem ocorrências

### 1990/91

- sem ocorrências

### 1991/92

- tabela da Wikipédia x jogos — Besa Kavajë tabela [30, 13, 7, 10, 42, 36, 33] jogos [30, 14, 6, 10, 42, 35, 34]
- tabela da Wikipédia x jogos — Dinamo City tabela [30, 9, 13, 8, 32, 22, 31] jogos [30, 9, 12, 9, 31, 22, 30]
- tabela da RSSSF x jogos — Besa Kavajë tabela [30, 13, 7, 10, 42, 36, 33] jogos [30, 14, 6, 10, 42, 35, 34]
- tabela da RSSSF x jogos — Dinamo City tabela [30, 9, 13, 8, 32, 22, 31] jogos [30, 9, 12, 9, 31, 22, 30]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Teuta', 'Besa Kavajë'])

### 1992/93

- sem ocorrências

### 1993/94

- sem ocorrências

### 1994/95

- RSSSF rodada a rodada: 240 de 240 jogos da matriz com a rodada (240 com a data)

### 1995/96

- RSSSF rodada a rodada: 306 de 306 jogos da matriz com a rodada (0 com a data)

### 1996/97

- Partizani Tirana x Vllaznia (2-1): a RSSSF dá o jogo na outra casa (rodada 18, Vllaznia x Partizani); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Apolonia x Tirana (0-1): a RSSSF dá o jogo na outra casa (rodada 18, Tirana x Apolonia); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Albpetrol x Bylis (2-3): a RSSSF dá o jogo na outra casa (rodada 18, Bylis x Albpetrol); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Shkumbini x Tirana (0-2): a RSSSF dá o jogo na outra casa (rodada 19, Tirana x Shkumbini); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Laçi x Sopoti (1-1): a RSSSF dá o jogo na outra casa (rodada 19, Sopoti x Laçi); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Besa Kavajë x Tomori (0-1): a RSSSF dá o jogo na outra casa (rodada 19, Tomori x Besa); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Lushnja x Teuta (1-2): a RSSSF dá o jogo na outra casa (rodada 19, Teuta x Lushnja); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Bylis x Dinamo City (0-1): a RSSSF dá o jogo na outra casa (rodada 19, Olimpik x Bylis); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Partizani Tirana x Tirana (0-1): a RSSSF dá o jogo na outra casa (rodada 20, Tirana x Partizani); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Apolonia x Flamurtari (2-3): a RSSSF dá o jogo na outra casa (rodada 20, Flamurtari x Apolonia); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Shkumbini x Vllaznia (1-2): a RSSSF dá o jogo na outra casa (rodada 20, Vllaznia x Shkumbini); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Albpetrol x Dinamo City (0-3): a RSSSF dá o jogo na outra casa (rodada 20, Olimpik x Albpetrol); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Bylis x Skënderbeu (1-2): a RSSSF dá o jogo na outra casa (rodada 20, Skënderbeu x Bylis); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Flamurtari x Partizani Tirana (2-0): a RSSSF dá o jogo na outra casa (rodada 21, Partizani x Flamurtari); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Sopoti x Tomori (2-0): a RSSSF dá o jogo na outra casa (rodada 21, Tomori x Sopoti); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Laçi x Teuta (0-3): a RSSSF dá o jogo na outra casa (rodada 21, Teuta x Laçi); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Elbasani x Dinamo City (2-0): a RSSSF dá o jogo na outra casa (rodada 21, Olimpik x Elbasani); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Apolonia x Vllaznia (0-1): a RSSSF dá o jogo na outra casa (rodada 22, Vllaznia x Apolonia); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Besa Kavajë x Sopoti (1-2): a RSSSF dá o jogo na outra casa (rodada 22, Sopoti x Besa); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Bylis x Elbasani (1-5): a RSSSF dá o jogo na outra casa (rodada 22, Elbasani x Bylis); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- Dinamo City x Skënderbeu (2-2): a RSSSF dá o jogo na outra casa (rodada 22, Skënderbeu x Olimpik); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- RSSSF rodada a rodada: 192 de 193 jogos da matriz com a rodada (32 com a data)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Albpetrol', 'Luftëtari'])
- 8 jogos sob intervalo de datas na RSSSF ("Round 2 [Sep 20,21]", D-228): 8 ficam sem data, com "data entre ..."

### 1997/98

- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Partizani Tirana x Apolonia, ogol 1997-10-23, RSSSF 1997-10-15)
- 72 jogos sob intervalo de datas na RSSSF ("Round 2 [Sep 20,21]", D-228): nenhum fica sem data; 72 ficam com o dia do ogol dentro do intervalo, com "(...; dia do ogol)" (D-245)

### 1998/99

- Vllaznia x Elbasani (1999-05-11): fica 3-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-0, que fecha pior com as tabelas
- 133 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Laçi x Vllaznia, ogol 1998-09-18, RSSSF 1998-09-19)
- 239 jogos do ogol sem a rodada: a rodada da RSSSF (o mesmo par e o mesmo placar)
- 63 jogos sob intervalo de datas na RSSSF ("Round 2 [Sep 20,21]", D-228): 15 ficam sem data, com "data entre ..."; 24 ficam com o dia do ogol dentro do intervalo, com "(...; dia do ogol)" (D-245) (15 porque o ogol põe a rodada toda num dia fora do intervalo); 24 com a data do ogol fora do intervalo, que fica, com o aviso

### 1999/00

- Elbasani 0-0 Flamurtari (2000-05-12, ogol 4819096): fica Bylis 2-1 Dinamo City (2000-05-13) (o ogol repete na 25ª rodada o Elbasani 0-0 Flamurtari do mesmo dia (dois jogos iguais) e não tem o Bylis x Dinamo; a RSSSF (alba00.html, 25ª rodada, 13/05/2000) e a matriz da Wikipédia dão Bylis 2-1 Dinamo, que fecha com as tabelas)
- 2 jogo(s) depois da tabela (fora dos números da liga): desempate Tirana 1-1 Tomori (2000-05-28); desempate Vllaznia 4-3 Bylis
- Bylis x Teuta (1999-11-19): fica 0-2, decidido fora de campo (nota da matriz da Wikipédia); o ogol dá 0-3
- Elbasani x Shkumbini (2000-03-17): fica 1-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-0, que fecha pior com as tabelas
- 171 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Skënderbeu x Elbasani, ogol 1999-09-17, RSSSF 1999-09-18)
- placar diferente na matriz da Wikipédia — Teuta x Flamurtari: ogol 3-0; Wikipédia 3-1

### 2000/01

- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Flamurtari x Luftëtari, ogol 2000-11-18, RSSSF 2000-12-20)
- placar diferente na matriz da Wikipédia — Skënderbeu x Tirana: ogol 1-3; Wikipédia 1-2

### 2001/02

- 15 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Vllaznia x Shkumbini, ogol 2001-09-22, RSSSF 2001-09-21)
- RSSSF — Partizani Tirana x Vllaznia: ogol 0-0, RSSSF 1-1

### 2002/03

- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Lushnja 3-1 Apolonia (2003-05-28)
- 12 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Dinamo City x Apolonia, ogol 2002-09-28, RSSSF 2002-09-27)

### 2003/04

- 11 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Shkumbini x Dinamo City, ogol 2003-08-30, RSSSF 2003-08-31)

### 2004/05

- 5 datas do ogol com o ano errado, corrigidas pela RSSSF (mesmo dia e mês; ex.: Elbasani x Shkumbini, 2005-12-22 -> 2004-12-22)
- 24 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Egnatia x Dinamo City, ogol 2004-08-21, RSSSF 2004-09-15)

### 2005/06

- 1 jogo(s) depois da tabela (fora dos números da liga): desempate Skënderbeu 0-1 Teuta (2006-05-17)
- 28 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Skënderbeu x Lushnja, ogol 2005-09-07, RSSSF 2005-09-06)

### 2006/07

- 29 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Partizani Tirana x Apolonia, ogol 2006-08-26, RSSSF 2006-08-27)

### 2007/08

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- 8 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Besëlidhja Lezhë x Vllaznia, ogol 2007-09-28, RSSSF 2007-09-26)
- placar diferente na matriz da Wikipédia — Elbasani x Tirana: ogol 1-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Elbasani x Teuta: ogol 1-0; Wikipédia 1-0, 1-1
- placar diferente na matriz da Wikipédia — Flamurtari x Besëlidhja Lezhë: ogol 0-0, 1-1; Wikipédia 1-1, 1-0
- placar diferente na matriz da Wikipédia — Teuta x Elbasani: ogol 0-1, 1-1; Wikipédia 0-1
- RSSSF — Elbasani x Teuta: ogol 1-0, RSSSF 1-1

### 2008/09

- 2 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- Lushnja x Apolonia (2009-04-11): fica 2-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-0, que fecha pior com as tabelas
- 42 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Dinamo City x Elbasani, ogol 2008-09-20, RSSSF 2008-09-21)

### 2009/10

- Kastrioti x Skënderbeu: placar corrigido para 1-2 (a RSSSF (alba2010.html, 26ª rodada) e a matriz da Wikipédia dão Kastrioti 1-2 Skënderbeu; o ogol repete o 2-1 da 7ª rodada; com o 1-2, as tabelas da Wikipédia e da RSSSF fecham)
- Vllaznia x Skënderbeu: placar corrigido para 0-2 (W.O. dado ao Skënderbeu (RSSSF, alba2010.html, 28ª rodada: "awarded 0-2; originally 3-2"; matriz da Wikipédia: 0-2); o ogol dá o 3-2 de campo)
- 7 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Tirana x Skënderbeu, ogol 2009-08-29, RSSSF 2009-08-30)
- placar diferente na matriz da Wikipédia — Gramozi x Kastrioti: ogol 0-0, 0-1; Wikipédia 0-0, 0-2
- placar diferente na matriz da Wikipédia — Skënderbeu x Gramozi: ogol 4-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Skënderbeu x Dinamo City: ogol 1-1, 4-3; Wikipédia 1-0, 4-3
- placar diferente na matriz da Wikipédia — Skënderbeu x Flamurtari: ogol 0-1, 1-0; Wikipédia 4-1, 0-1
- RSSSF — Flamurtari x Besa Kavajë: ogol 3-0, RSSSF 1-0

### 2010/11

- Bylis x Elbasani (2010-08-28): fica 1-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-1, que fecha pior com as tabelas
- Dinamo City x Besa Kavajë (2010-08-28): fica 2-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-0, que fecha pior com as tabelas
- 8 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Elbasani x Laçi, ogol 2010-12-19, RSSSF 2010-12-18)
- RSSSF — Dinamo City x Tirana: ogol 1-2, 0-0, RSSSF 1-1

### 2011/12

- Dinamo City x Laçi (2012-04-01): fica 2-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-2, que fecha pior com as tabelas
- Tirana x Tomori (2012-04-22): fica 1-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-0, que fecha pior com as tabelas
- Shkumbini x Flamurtari (2012-05-05): fica 0-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Vllaznia x Tomori: ogol 0-0; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Vllaznia x Tirana: ogol 2-2; Wikipédia 0-0

### 2012/13

- Kukësi x Besa Kavajë (2012-11-14): fica 3-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 4-0, que fecha pior com as tabelas
- Skënderbeu x Bylis (2013-02-24): fica 3-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-2, que fecha pior com as tabelas
- Tirana x Flamurtari (2013-03-16): fica 3-6 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 3-5, que fecha pior com as tabelas
- Shkumbini x Bylis (2013-04-20): fica 2-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-1, que fecha pior com as tabelas
- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Bylis x Flamurtari, ogol 2012-08-24, RSSSF 2012-08-26)
- placar diferente na matriz da Wikipédia — Vllaznia x Tomori: ogol 2-1; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Vllaznia x Tirana: ogol 0-1; Wikipédia 2-1
- tabela da RSSSF x jogos — Bylis tabela [26, 9, 6, 11, 32, 29, 30] jogos [26, 9, 6, 11, 32, 29, 33] (a tabela da Wikipédia fecha com os jogos)

### 2013/14

- Bylis x Laçi (2014-03-15): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Skënderbeu x Bylis (2014-03-22): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Bylis x Lushnja (2014-03-30): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Kastrioti x Bylis (2014-04-05): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Vllaznia x Bylis (2014-04-12): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Bylis x Tirana (2014-04-19): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Flamurtari x Bylis (2014-04-26): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Bylis x Besa Kavajë (2014-04-29): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Teuta x Bylis (2014-05-02): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Bylis x Kukësi (2014-05-09): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Tirana x Besa Kavajë (2014-05-10): WO no ogol; fica 3-0 pela matriz da Wikipédia
- 5 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Kukësi x Laçi, ogol 2014-04-27, RSSSF 2014-04-26)
- placar diferente na matriz da Wikipédia — Kukësi x Vllaznia: ogol 0-3, 1-1; Wikipédia 1-3, 1-1
- Bylis não está na temporada seguinte, mas não caiu: excluído da liga depois do incidente violento no jogo contra o Laçi, na 24ª rodada (nota da tabela da Wikipédia: "Bylis was excluded from the league and relegated"; os jogos que faltavam foram dados aos adversários): exclusão, não queda em campo (D-18)
- rebaixados (Besa Kavajë, Kastrioti, Lushnja) diferentes da marca da Wikipédia (Besa Kavajë, Bylis, Kastrioti, Lushnja)

### 2014/15

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Tirana x Partizani Tirana, ogol 2015-03-12, RSSSF 2015-03-13)
- placar diferente na matriz da Wikipédia — Teuta x Kukësi: ogol 0-3, 2-3; Wikipédia 0-3, 1-3
- placar diferente na matriz da Wikipédia — Teuta x Partizani Tirana: ogol 0-1, 0-1; Wikipédia 0-1, 1-0

### 2015/16

- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Flamurtari x Tërbuni, ogol 2015-10-03, RSSSF 2015-10-04)

### 2016/17

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Luftëtari x Partizani Tirana: ogol 0-1, 1-1, 2-0; Wikipédia 1-1, 2-0
- placar diferente na matriz da Wikipédia — Partizani Tirana x Luftëtari: ogol 2-0; Wikipédia 1-0, 2-0

### 2017/18

- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Kukësi x Skënderbeu, ogol 2017-10-02, RSSSF 2017-10-01)

### 2018/19

- Luftëtari x Kamza (2019-03-09): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Kamza x Flamurtari (2019-03-30): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Skënderbeu x Kamza (2019-04-05): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Kamza x Tirana (2019-04-10): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Partizani Tirana x Kamza (2019-04-13): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Kamza x Teuta (2019-04-20): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Kastrioti x Kamza (2019-04-27): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Kamza x Kukësi (2019-05-04): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Laçi x Kamza (2019-05-11): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Kamza x Luftëtari (2019-05-18): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Flamurtari x Kamza (2019-05-25): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Kamza x Skënderbeu (2019-05-29): DA no ogol; fica 0-3 pela matriz da Wikipédia
- nota de W.O. da RSSSF sem um jogo do ogol: ['Kastrioti'] x ['Kamza'] [awarded 3-0, Kamza excluded]
- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Tirana x Teuta, ogol 2018-08-26, RSSSF 2018-08-24)
- placar diferente na matriz da Wikipédia — Skënderbeu x Teuta: ogol 0-1, 1-2; Wikipédia 0-1, 0-2
- Kamza não está na temporada seguinte, mas não caiu: excluído da liga depois da agressão de dirigentes e torcedores (RSSSF, alba2019.html: "Kamza excluded from the league"; os jogos que faltavam foram dados aos adversários): exclusão, não queda em campo (D-18)

### 2019/20

- sem ocorrências

### 2020/21

- sem ocorrências

### 2021/22

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Dinamo City x Kastrioti, ogol 2022-04-11, RSSSF 2022-04-10)

### 2022/23

- sem ocorrências

### 2023/24

- Erzeni x Dinamo City: data corrigida para 2023-09-17 (a RSSSF (alba2024.html, 4ª rodada) e o transfermarkt dão 17/09/2023; o ogol dá 16/09 com a hora desconhecida (19:00 de Brasília, a meia-noite do dia 17 na Albânia))
- Dinamo City x Teuta: data corrigida para 2023-10-22 (a RSSSF (alba2024.html, 9ª rodada) e o transfermarkt dão 22/10/2023; o ogol dá 21/10 com a hora desconhecida (21:00 de Brasília, a meia-noite do dia 22 na Albânia))
- Vllaznia x Dinamo City: data corrigida para 2024-05-04 (a RSSSF (alba2024.html, 34ª rodada) e o transfermarkt dão 04/05/2024; o ogol dá 03/05 com a hora desconhecida (19:00 de Brasília, a meia-noite do dia 4 na Albânia))
- Partizani Tirana x Skënderbeu: data corrigida para 2024-05-04 (a RSSSF (alba2024.html, 34ª rodada) e o transfermarkt dão 04/05/2024; o ogol dá 03/05 com a hora desconhecida (19:00 de Brasília, a meia-noite do dia 4 na Albânia))
- decisão Vllaznia x Skënderbeu: a ficha da Wikipédia dá Skënderbeu 3-2 Vllaznia; fica a RSSSF (2-3)
- decisão Egnatia x Partizani Tirana: a ficha da Wikipédia dá Partizani Tirana 0-1 Egnatia; fica a RSSSF (1-0)
- 4 jogo(s) depois da tabela (fora dos números da liga): semifinal Partizani Tirana 1-0 Skënderbeu (2024-05-17); semifinal Egnatia 0-0 Vllaznia (2024-05-19); disputa do 3º lugar Vllaznia 2-3 Skënderbeu (2024-05-24); final Egnatia 1-0 Partizani Tirana (2024-05-26)
- 5 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Laçi x Erzeni, ogol 2023-08-27, RSSSF 2023-08-26)
- placar diferente na matriz da Wikipédia — Egnatia x Vllaznia: ogol 0-0, 0-1, 3-0; Wikipédia 3-0, 0-1
- placar diferente na matriz da Wikipédia — Partizani Tirana x Egnatia: ogol 0-1, 1-1, 1-1; Wikipédia 1-1, 1-1
- placar diferente na matriz da Wikipédia — Partizani Tirana x Skënderbeu: ogol 1-0, 1-0, 1-1; Wikipédia 1-1, 1-0
- placar diferente na matriz da Wikipédia — Skënderbeu x Vllaznia: ogol 0-1, 0-2, 3-2; Wikipédia 0-2, 0-1

### 2024/25

- 4 jogo(s) depois da tabela (fora dos números da liga): semifinal Vllaznia 2-1 Dinamo City (2025-05-04); semifinal Egnatia 0-0 Partizani Tirana (2025-05-05); disputa do 3º lugar Dinamo City 1-2 Partizani Tirana (2025-05-10); final Egnatia 4-0 Vllaznia (2025-05-12)
- placar diferente na matriz da Wikipédia — Dinamo City x Partizani Tirana: ogol 1-0, 1-2, 1-2; Wikipédia 1-2, 1-0
- placar diferente na matriz da Wikipédia — Egnatia x Partizani Tirana: ogol 0-0, 0-2, 2-0; Wikipédia 0-2, 2-0
- placar diferente na matriz da Wikipédia — Vllaznia x Dinamo City: ogol 2-1, 2-3, 3-0; Wikipédia 2-3, 3-0
- placar diferente na matriz da Wikipédia — Vllaznia x Egnatia: ogol 0-2, 0-4, 3-1; Wikipédia 3-1, 0-2

### 2025/26

- sem ocorrências

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_alb.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/alb-1/wikipedia/_redirecionamentos.json`). Os nomes do regime comunista ficam com o clube do artigo (17 Nëntori e Puna Tiranë = Tirana; Labinoti = Elbasani; Lokomotiva = Teuta; Traktori = Lushnja; Naftëtari Qyteti Stalin = Naftëtari...); os nomes de 1949, só a cidade (Shkodra, Durrësi, Kavaja...), pelos links da Wikipédia e pela RSSSF.
- Uma exceção aprovada: a Dinamo Durrës (1953 a 1955) fica separada do Teuta, porque as duas jogaram a liga de 1955. Os outros links vermelhos (Dinamo Shkodra, Dinamo Vlora, Spartaku Korçë, Spartaku Shkodër) e os nomes sem link de 1945 (Liria Korçë, Ylli Shkodër) são clubes à parte. O AF Elbasani (2024/25 e 2025/26) tem artigo próprio e fica separado do KF Elbasani.
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes curtos das matrizes e das rodadas da RSSSF ("Dinamo" em 1948 é o Dinamo Korça, hoje Skënderbeu) entre os clubes da temporada (`nome_rs_curto`, com `NOMES_EPOCA`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Datas de 1930 a 1993/94:** nenhuma fonte tem a data jogo a jogo (a RSSSF só dá o período da temporada e as datas das finais e desempates; o ogol está vazio antes de 1997/98). Esses jogos ficam só com o placar da matriz.
- **Rodadas de 1930 a 1993/94:** não há.
- **Placares de 1950 a 1993/94:** só a matriz da Wikipédia, sem uma 2ª fonte jogo a jogo; onde ela não fecha com as tabelas publicadas, a classificação final fica com os números publicados.
- **Autores dos gols:** só de 1999/00 a 2008/09 (as rodadas da RSSSF) e nas fichas da Wikipédia das decisões.
- **Cartões:** a ESPN e o football-data não têm a liga.
