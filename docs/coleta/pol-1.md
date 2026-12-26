# Campeonato Polonês (1ª divisão) — coleta de dados

Gerado por `python coleta/pol-1/importar.py`. Pacote em `data/coleta/pol-1/pacote/`.

**Edições:** 98, de 1921 a 2025/26: os 98 títulos que a federação reconhece (torneios entre os campeões regionais em 1921-1926, 1946 e 1947; liga de 1927 a 1938 e desde 1948; 1962 só com a primavera).

**Total:** 19667 jogos, 53029 gols, 103 clubes. Sem cartões; público do 90minut onde ele tem.

**Autores dos gols:** 22802 gols com autor, pelo 90minut.pl, nas 34 temporadas em que o site tem as fichas dos jogos (1988/89, 1989/90 e de 1994/95 a 2025/26): 8174 dos 8183 jogos com gols dessas temporadas (fora os 19 decididos fora de campo, sem gols de campo no placar). Os autores ficam na linha de baixo de cada jogo, na página da liga (os do mandante, um traço e os do visitante; "(k)" pênalti, "(s)" gol contra). Só entram quando o jogo casa com o do pacote pelo par, pelo placar e (no mando ao contrário) pelo dia, e a soma de cada lado fecha com o placar; os 9 jogos que não fecham ficam sem autores, com o motivo nas ocorrências da temporada. Sem autores antes de 1988/89 e de 1990/91 a 1993/94: o 90minut não tem as fichas e nenhuma outra fonte em lote cobre a Polônia (sem ESPN).

**Hora:** a hora local de Varsóvia (PE-T1), em 18870 jogos: 18857 pelo 90minut, que dá a hora local; 9 pelo football-data e pelo ogol, que concordam entre si contra o 90minut (PE-57: duas fontes valem contra uma; o 90minut costuma dar a hora em que o jogo começou de fato, com o atraso); 2 pelo football-data onde o 90minut, o football-data e o ogol dão três horas diferentes (PE-64: a PE-57 ao pé da letra, sem duas que concordem e sem a ESPN, que não tem a liga; lista nas ocorrências da temporada); 0 pelo football-data (horário do Reino Unido, convertido) e 2 pelo ogol (horário de Brasília, convertido) onde falta a do 90minut. A do ogol só vale nas temporadas em que bate com a do 90minut em 95% ou mais dos jogos (PE-55): 2005/06, 2006/07, 2007/08, 2008/09, 2009/10, 2010/11, 2011/12, 2012/13, 2013/14, 2014/15, 2015/16, 2016/17, 2017/18, 2018/19, 2019/20, 2020/21, 2021/22, 2022/23, 2023/24, 2024/25, 2025/26. Sem hora: o 00:00 do ogol (hora desconhecida, de 1962/63 a 1998/99), a hora do ogol que, convertida, cai em outro dia (0 jogos) e a do ogol nas temporadas em que ela não bate com o 90minut (2 jogos, nas ocorrências da temporada; de 1999/00 a 2003/04 ela dá 1 hora a mais que a do 90minut e a do transfermarkt em quase todos os jogos).

**Fontes:**
- RSSSF (polhist.html): matriz dos torneios (base dos jogos de 1921-1926, 1946 e 1947), tabela e matriz de cada temporada até 2000/01 (conferência), final de 1922 e play-offs de 1962; lista de campeões e de artilheiros;
- Wikipédia (en): tabela de cada fase (ordem oficial, punições, bônus), matriz de resultados (base dos jogos de 1927 a 1962, conferência depois), fichas das finais de 1923, do desempate de 1925 e do mata-mata de 1946;
- ogol (zerozero): base dos jogos desde 1962/63, com data, hora (no horário de Brasília, convertida) e rodada; calendários em `data/cache/ogol-pol-1/`;
- 90minut.pl: data (até 2005/06), hora local, público e, desde 1988/89 (menos 1990/91 a 1993/94), autores dos gols de cada jogo;
- football-data: conferência dos placares e da hora desde 2012/13.

**Regras:** cada tabela publicada é comparada com a tabela calculada dos jogos. A ordem da classificação final é a oficial (Wikipédia; nos torneios, o grupo final ou a final e depois a posição no grupo; em 1962, os play-offs de classificação). Pontos 2-1-0 até 1994/95 e 3-1-0 depois; bônus de 1986/87 a 1989/90 e pontos da fase regular divididos por dois de 2013/14 a 2019/20, em `ajuste_pontos`. Rebaixado = clube que não está na 1ª divisão na temporada seguinte (em 1938, a marca da tabela).

**Desempate:** o critério calculado que reproduz a ordem oficial (média de gols em 47 fases, saldo em 37, confronto direto em 46).

| Temporada | Clubes | Jogos | Gols | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|
| 1921 | 5 | 20 | 84 | 2 / 0 | Cracovia | — |
| 1922 | 8 | 26 | 154 | 0 / 4 | Pogoń Lwów | — |
| 1923 | 8 | 27 | 137 | 0 / 4 | Pogoń Lwów | — |
| 1925 | 9 | 25 | 90 | 8 / 0 | Pogoń Lwów | — |
| 1926 | 9 | 18 | 113 | 4 / 2 | Pogoń Lwów | — |
| 1927 | 14 | 182 | 827 | 0 / 2 | Wisła Cracóvia | — |
| 1928 | 15 | 210 | 852 | 1 / 1 | Wisła Cracóvia | — |
| 1929 | 13 | 156 | 608 | 1 / 1 | Warta Poznań | — |
| 1930 | 12 | 132 | 508 | 1 / 1 | Cracovia | — |
| 1931 | 12 | 132 | 511 | 1 / 1 | Garbarnia Cracóvia | — |
| 1932 | 12 | 132 | 452 | 2 / 0 | Cracovia | — |
| 1933 | 12 | 120 | 415 | 6 / 2 | Ruch Chorzów | — |
| 1934 | 12 | 132 | 508 | 0 / 2 | Ruch Chorzów | — |
| 1935 | 11 | 110 | 407 | 0 / 2 | Ruch Chorzów | — |
| 1936 | 10 | 90 | 332 | 1 / 1 | Ruch Chorzów | — |
| 1937 | 9 | 72 | 271 | 0 / 2 | Cracovia | — |
| 1938 | 10 | 90 | 386 | 0 / 2 | Ruch Chorzów | — |
| 1946 | 18 | 26 | 153 | 2 / 0 | Polonia Varsóvia | — |
| 1947 | 28 | 240 | 1302 | 5 / 3 | Warta Poznań | — |
| 1948 | 14 | 183 | 735 | 2 / 0 | Cracovia | — |
| 1949 | 12 | 132 | 498 | 0 / 2 | Wisła Cracóvia | — |
| 1950 | 12 | 132 | 453 | 2 / 0 | Wisła Cracóvia | — |
| 1951 | 12 | 132 | 387 | 2 / 0 | Ruch Chorzów | — |
| 1952 | 12 | 62 | 184 | 4 / 0 | Ruch Chorzów | — |
| 1953 | 12 | 132 | 370 | 0 / 2 | Ruch Chorzów | — |
| 1954 | 11 | 110 | 264 | 2 / 0 | Polonia Bytom | — |
| 1955 | 12 | 132 | 332 | 2 / 0 | Legia Varsóvia | — |
| 1956 | 12 | 132 | 394 | 0 / 2 | Legia Varsóvia | — |
| 1957 | 12 | 132 | 454 | 0 / 2 | Górnik Zabrze | — |
| 1958 | 12 | 132 | 472 | 0 / 2 | ŁKS Łódź | — |
| 1959 | 12 | 132 | 400 | 2 / 0 | Górnik Zabrze | — |
| 1960 | 12 | 132 | 420 | 0 / 2 | Ruch Chorzów | — |
| 1961 | 14 | 182 | 568 | 1 / 1 | Górnik Zabrze | — |
| 1962 | 14 | 98 | 274 | 4 / 0 | Polonia Bytom | — |
| 1962/63 | 14 | 182 | 516 | 2 / 0 | Górnik Zabrze | — |
| 1963/64 | 14 | 182 | 546 | 0 / 2 | Górnik Zabrze | — |
| 1964/65 | 14 | 182 | 560 | 2 / 0 | Górnik Zabrze | — |
| 1965/66 | 14 | 182 | 489 | 2 / 0 | Górnik Zabrze | — |
| 1966/67 | 14 | 182 | 444 | 2 / 0 | Górnik Zabrze | — |
| 1967/68 | 14 | 182 | 430 | 2 / 0 | Ruch Chorzów | — |
| 1968/69 | 14 | 182 | 410 | 0 / 2 | Legia Varsóvia | — |
| 1969/70 | 14 | 182 | 382 | 2 / 0 | Legia Varsóvia | — |
| 1970/71 | 14 | 182 | 395 | 2 / 0 | Górnik Zabrze | — |
| 1971/72 | 14 | 182 | 402 | 2 / 0 | Górnik Zabrze | — |
| 1972/73 | 14 | 182 | 373 | 1 / 1 | Stal Mielec | — |
| 1973/74 | 16 | 240 | 476 | 2 / 0 | Ruch Chorzów | — |
| 1974/75 | 16 | 240 | 569 | 1 / 1 | Ruch Chorzów | — |
| 1975/76 | 16 | 240 | 560 | 2 / 0 | Stal Mielec | — |
| 1976/77 | 16 | 240 | 578 | 2 / 0 | Śląsk Wrocław | — |
| 1977/78 | 16 | 240 | 510 | 2 / 0 | Wisła Cracóvia | — |
| 1978/79 | 16 | 240 | 524 | 1 / 1 | Ruch Chorzów | — |
| 1979/80 | 16 | 240 | 587 | 2 / 0 | Szombierki Bytom | — |
| 1980/81 | 16 | 240 | 549 | 2 / 0 | Widzew Łódź | — |
| 1981/82 | 16 | 240 | 533 | 2 / 0 | Widzew Łódź | — |
| 1982/83 | 16 | 240 | 550 | 2 / 0 | Lech Poznań | — |
| 1983/84 | 16 | 240 | 548 | 2 / 0 | Lech Poznań | — |
| 1984/85 | 16 | 240 | 485 | 1 / 1 | Górnik Zabrze | — |
| 1985/86 | 16 | 240 | 597 | 0 / 2 | Górnik Zabrze | — |
| 1986/87 | 16 | 240 | 539 | 0 / 1 | Górnik Zabrze | — |
| 1987/88 | 16 | 240 | 515 | 0 / 1 | Górnik Zabrze | — |
| 1988/89 | 16 | 240 | 566 | 0 / 1 | Ruch Chorzów | — |
| 1989/90 | 16 | 240 | 484 | 0 / 1 | Lech Poznań | — |
| 1990/91 | 16 | 240 | 578 | 0 / 2 | Zagłębie Lubin | — |
| 1991/92 | 18 | 306 | 678 | 0 / 2 | Lech Poznań | — |
| 1992/93 | 18 | 304 | 792 | 0 / 2 | Lech Poznań | — |
| 1993/94 | 18 | 306 | 716 | 0 / 2 | Legia Varsóvia | Legia Varsóvia -3 pontos; ŁKS Łódź -3 pontos; Wisła Cracóvia -3 pontos |
| 1994/95 | 18 | 306 | 735 | 0 / 2 | Legia Varsóvia | — |
| 1995/96 | 18 | 306 | 775 | 1 / 1 | Widzew Łódź | — |
| 1996/97 | 18 | 306 | 764 | 2 / 0 | Widzew Łódź | — |
| 1997/98 | 18 | 306 | 730 | 2 / 0 | ŁKS Łódź | — |
| 1998/99 | 16 | 240 | 608 | 2 / 0 | Wisła Cracóvia | — |
| 1999/00 | 16 | 240 | 675 | 0 / 2 | Polonia Varsóvia | — |
| 2000/01 | 16 | 240 | 615 | 0 / 1 | Wisła Cracóvia | — |
| 2001/02 | 16 | 224 | 562 | 4 / 0 | Legia Varsóvia | — |
| 2002/03 | 16 | 240 | 649 | 1 / 0 | Wisła Cracóvia | — |
| 2003/04 | 14 | 182 | 500 | 0 / 1 | Wisła Cracóvia | — |
| 2004/05 | 14 | 182 | 498 | 1 / 0 | Wisła Cracóvia | — |
| 2005/06 | 16 | 240 | 557 | 1 / 0 | Legia Varsóvia | — |
| 2006/07 | 16 | 240 | 624 | 1 / 0 | Zagłębie Lubin | — |
| 2007/08 | 16 | 240 | 577 | 1 / 0 | Wisła Cracóvia | — |
| 2008/09 | 16 | 240 | 524 | 1 / 0 | Wisła Cracóvia | — |
| 2009/10 | 16 | 240 | 532 | 1 / 0 | Lech Poznań | Jagiellonia Białystok -10 pontos |
| 2010/11 | 16 | 240 | 578 | 0 / 1 | Wisła Cracóvia | — |
| 2011/12 | 16 | 240 | 527 | 1 / 0 | Śląsk Wrocław | — |
| 2012/13 | 16 | 240 | 598 | 1 / 0 | Legia Varsóvia | Zagłębie Lubin -3 pontos |
| 2013/14 | 16 | 296 | 786 | 3 / 0 | Legia Varsóvia | — |
| 2014/15 | 16 | 296 | 790 | 3 / 0 | Lech Poznań | — |
| 2015/16 | 16 | 296 | 778 | 3 / 0 | Legia Varsóvia | — |
| 2016/17 | 16 | 296 | 812 | 3 / 0 | Legia Varsóvia | — |
| 2017/18 | 16 | 296 | 781 | 3 / 0 | Legia Varsóvia | — |
| 2018/19 | 16 | 296 | 823 | 3 / 0 | Piast Gliwice | — |
| 2019/20 | 16 | 296 | 767 | 3 / 0 | Legia Varsóvia | — |
| 2020/21 | 16 | 240 | 589 | 1 / 0 | Legia Varsóvia | Cracovia -5 pontos |
| 2021/22 | 18 | 306 | 818 | 1 / 0 | Lech Poznań | — |
| 2022/23 | 18 | 306 | 758 | 1 / 0 | Raków Częstochowa | — |
| 2023/24 | 18 | 306 | 823 | 1 / 0 | Jagiellonia Białystok | — |
| 2024/25 | 18 | 306 | 843 | 1 / 0 | Lech Poznań | — |
| 2025/26 | 18 | 306 | 837 | 1 / 0 | Lech Poznań | Lechia Gdańsk -5 pontos |

## Conferência e ocorrências, temporada a temporada

### 1921

- sem ocorrências

### 1922

- a Wikipédia polonesa dá Warta 23:6, Pogoń 37:6 e Ruch 6:38 (gols), como os jogos; a Wikipédia em inglês e a RSSSF dão 33:6, 37:8 e 8:38 (https://pl.wikipedia.org/wiki/Mistrzostwa_Polski_w_piłce_nożnej_(1922))
- Grupo Sul: a matriz da RSSSF está trocada com a do outro grupo (a nota dela sobre Ruch x Cracovia, 2-8 e 0-7, está na matriz do outro grupo); os jogos vêm da matriz certa, linha a linha pela posição; com isso, os números fecham com as tabelas da Wikipédia polonesa
- Grupo Norte: a matriz da RSSSF está trocada com a do outro grupo (a nota dela sobre Ruch x Cracovia, 2-8 e 0-7, está na matriz do outro grupo); os jogos vêm da matriz certa, linha a linha pela posição; com isso, os números fecham com as tabelas da Wikipédia polonesa
- tabela (Grupo Sul) da Wikipédia x jogos — Pogoń Lwów tabela [6, 5, 0, 1, 37, 8, 10] jogos [6, 5, 0, 1, 37, 6, 10]
- tabela (Grupo Sul) da Wikipédia x jogos — Ruch Chorzów tabela [6, 1, 0, 5, 8, 38, 2] jogos [6, 1, 0, 5, 6, 38, 2]
- tabela (Grupo Sul) da RSSSF x jogos — Pogoń Lwów tabela [6, 5, 0, 1, 37, 8, 10] jogos [6, 5, 0, 1, 37, 6, 10]
- tabela (Grupo Sul) da RSSSF x jogos — Ruch Chorzów tabela [6, 1, 0, 5, 8, 38, 2] jogos [6, 1, 0, 5, 6, 38, 2]
- tabela (Grupo Norte) da Wikipédia x jogos — Warta Poznań tabela [6, 6, 0, 0, 33, 6, 12] jogos [6, 6, 0, 0, 23, 6, 12]
- tabela (Grupo Norte) da RSSSF x jogos — Warta Poznań tabela [6, 6, 0, 0, 33, 6, 12] jogos [6, 6, 0, 0, 23, 6, 12]

### 1923

- tabela (Grupo Oeste) da Wikipédia x jogos — ŁKS Łódź tabela [6, 3, 1, 2, 21, 11, 7] jogos [6, 3, 1, 2, 17, 10, 7]
- tabela (Grupo Oeste) da Wikipédia x jogos — Iskra Siemianowice tabela [6, 0, 0, 6, 1, 36, 0] jogos [6, 0, 0, 6, 0, 32, 0]
- tabela (Grupo Oeste) da RSSSF x jogos — Warta Poznań tabela [6, 3, 2, 1, 20, 9, 6] jogos [6, 3, 2, 1, 20, 9, 8] (a tabela da Wikipédia fecha com os jogos)
- tabela (Grupo Oeste) da RSSSF x jogos — ŁKS Łódź tabela [6, 3, 1, 2, 21, 11, 0] jogos [6, 3, 1, 2, 17, 10, 7]
- tabela (Grupo Oeste) da RSSSF x jogos — Iskra Siemianowice tabela [6, 0, 0, 6, 1, 36, 0] jogos [6, 0, 0, 6, 0, 32, 0]
- tabela (Grupo Leste) da Wikipédia x jogos — Lublinianka tabela [6, 0, 1, 5, 1, 39, 1] jogos [6, 0, 1, 5, 1, 30, 1]
- tabela (Grupo Leste) da RSSSF x jogos — Lublinianka tabela [6, 0, 1, 5, 1, 39, 1] jogos [6, 0, 1, 5, 1, 30, 1]

### 1925

- sem ocorrências

### 1926

- tabela (Grupo Oeste) da Wikipédia x jogos — Turyści Łódź tabela [4, 1, 0, 3, 5, 10, 2] jogos [4, 1, 1, 2, 6, 10, 3]
- tabela (Grupo Oeste) da Wikipédia x jogos — Ruch Chorzów tabela [4, 1, 0, 3, 4, 13, 2] jogos [4, 0, 1, 3, 4, 14, 1]
- tabela (Grupo Oeste) da RSSSF x jogos — Turyści Łódź tabela [4, 1, 0, 3, 5, 10, 2] jogos [4, 1, 1, 2, 6, 10, 3]
- tabela (Grupo Oeste) da RSSSF x jogos — Ruch Chorzów tabela [4, 1, 0, 3, 4, 13, 2] jogos [4, 0, 1, 3, 4, 14, 1]
- Grupo final: sem os jogos em nenhuma fonte (RSSSF, Wikipédia em inglês e em polonês); fica a tabela publicada

### 1927

- Legia Varsóvia x Polonia Varsóvia: a matriz da RSSSF dá 1-2; fica 2-2 (Wikipédia), que fecha melhor ou igual com as tabelas
- Polonia Varsóvia x Legia Varsóvia: a matriz da RSSSF dá 2-2; fica 2-1 (Wikipédia), que fecha melhor ou igual com as tabelas
- tabela da Wikipédia x jogos — TKS Toruń tabela [26, 10, 4, 12, 56, 86, 24] jogos [26, 11, 2, 13, 56, 86, 24]
- tabela da RSSSF x jogos — Pogoń Lwów tabela [26, 13, 3, 10, 85, 42, 29] jogos [26, 13, 3, 10, 65, 42, 29] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Legia Varsóvia tabela [26, 12, 3, 11, 60, 75, 27] jogos [26, 12, 3, 11, 70, 65, 27] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — ŁKS Łódź tabela [26, 9, 7, 10, 54, 51, 25] jogos [26, 11, 3, 12, 54, 51, 25] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Polonia Varsóvia tabela [26, 11, 3, 12, 61, 66, 25] jogos [26, 9, 7, 10, 61, 68, 25] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Czarni Lwów tabela [26, 11, 2, 13, 45, 50, 24] jogos [26, 10, 4, 12, 45, 50, 24] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — TKS Toruń tabela [26, 10, 4, 12, 56, 86, 24] jogos [26, 11, 2, 13, 56, 86, 24]
- os jogos da matriz não fecham com as tabelas publicadas, que concordam entre si, em 1 clubes: a classificação final fica com os números publicados (observação na linha)
- 90minut: "Toruński KS" casado com TKS Toruń pelos jogos (24 placares iguais)
- 90minut: "1.FC Katowice" casado com 1. FC Kattowitz pelos jogos (24 placares iguais)
- 90minut: 177 de 182 jogos casados (data, hora e público); 177 datas do 90minut

### 1928

- tabela da RSSSF x jogos — Warta Poznań tabela [28, 16, 8, 4, 83, 39, 40] jogos [28, 16, 8, 4, 63, 39, 40] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — ŁKS Łódź tabela [28, 10, 5, 13, 55, 57, 25] jogos [28, 10, 5, 13, 58, 57, 25] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Ruch Chorzów tabela [28, 10, 5, 13, 43, 84, 25] jogos [28, 10, 5, 13, 43, 54, 25] (a tabela da Wikipédia fecha com os jogos)
- 90minut: "1.FC Katowice" casado com 1. FC Kattowitz pelos jogos (26 placares iguais)
- 90minut: "Toruński KS" casado com TKS Toruń pelos jogos (26 placares iguais)
- 90minut: 204 de 210 jogos casados (data, hora e público); 204 datas do 90minut

### 1929

- tabela da RSSSF x jogos — Garbarnia Cracóvia tabela [24, 13, 6, 5, 62, 43, 33] jogos [24, 13, 6, 5, 62, 43, 32] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Cracovia tabela [24, 10, 8, 6, 50, 35, 28] jogos [24, 10, 8, 6, 60, 35, 28] (a tabela da Wikipédia fecha com os jogos)
- 90minut: "1.FC Katowice" casado com 1. FC Kattowitz pelos jogos (24 placares iguais)
- 90minut: 154 de 156 jogos casados (data, hora e público); 154 datas do 90minut

### 1930

- tabela da RSSSF x jogos — Wisła Cracóvia tabela [22, 14, 4, 4, 52, 34, 32] jogos [22, 14, 4, 4, 53, 34, 32] (a tabela da Wikipédia fecha com os jogos)
- 90minut: 126 de 132 jogos casados (data, hora e público); 126 datas do 90minut

### 1931

- Ruch Chorzów x Garbarnia Cracóvia: fica 1-1 (RSSSF); a matriz da Wikipédia dá 1-0, que fecha pior com as tabelas
- tabela da RSSSF x jogos — Wisła Cracóvia tabela [22, 14, 1, 7, 53, 30, 29] jogos [22, 13, 3, 6, 53, 30, 29] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Legia Varsóvia tabela [22, 13, 3, 6, 57, 34, 29] jogos [22, 14, 1, 7, 57, 34, 29] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Pogoń Lwów tabela [22, 11, 6, 5, 47, 33, 29] jogos [22, 11, 6, 5, 47, 33, 28] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — ŁKS Łódź tabela [22, 10, 4, 8, 48, 35, 24] jogos [22, 10, 4, 8, 48, 38, 24] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Cracovia tabela [22, 6, 6, 10, 32, 52, 18] jogos [22, 6, 6, 10, 33, 52, 18] (a tabela da Wikipédia fecha com os jogos)
- 90minut: 132 de 132 jogos casados (data, hora e público); 132 datas do 90minut

### 1932

- 90minut: "WKS 22pp Siedlce" casado com Strzelec Siedlce pelos jogos (22 placares iguais)
- 90minut: 132 de 132 jogos casados (data, hora e público); 132 datas do 90minut

### 1933

- tabela da Wikipédia sem matriz (play-off contra clubes da 2ª divisão), fora do pacote: ['Garbarnia Cracóvia', 'Śmigły Wilno', 'Czarni Lwów']
- tabela (Grupo Leste) da RSSSF x jogos — Pogoń Lwów tabela [10, 6, 3, 1, 19, 4, 15] jogos [10, 6, 3, 1, 19, 14, 15] (a tabela da Wikipédia fecha com os jogos)
- tabela (Grupo Leste) da RSSSF x jogos — Strzelec Siedlce tabela [10, 1, 1, 8, 15, 20, 3] jogos [10, 1, 1, 8, 15, 29, 3] (a tabela da Wikipédia fecha com os jogos)
- tabela (Grupo Oeste) da RSSSF x jogos — Warta Poznań tabela [10, 3, 0, 7, 15, 18, 6] jogos [10, 3, 0, 7, 15, 16, 6] (a tabela da Wikipédia fecha com os jogos)
- 90minut: "22 Strzelec Siedlce" casado com Strzelec Siedlce pelos jogos (20 placares iguais)
- 90minut: 119 de 120 jogos casados (data, hora e público); 119 datas do 90minut

### 1934

- Garbarnia Cracóvia x ŁKS Łódź: derrota para os dois (jogo não disputado; W.O. contra os dois (RSSSF))
- tabela da Wikipédia x jogos — Garbarnia Cracóvia tabela [21, 11, 3, 7, 49, 36, 25] jogos [22, 11, 3, 8, 49, 33, 25]
- tabela da Wikipédia x jogos — ŁKS Łódź tabela [21, 10, 1, 10, 31, 45, 21] jogos [22, 10, 1, 11, 31, 40, 21]
- tabela da Wikipédia x jogos — Warszawianka tabela [22, 8, 1, 13, 26, 33, 17] jogos [22, 8, 1, 13, 26, 53, 17]
- tabela da RSSSF x jogos — Garbarnia Cracóvia tabela [22, 11, 3, 7, 49, 36, 25] jogos [22, 11, 3, 8, 49, 33, 25]
- tabela da RSSSF x jogos — ŁKS Łódź tabela [22, 10, 1, 10, 31, 45, 21] jogos [22, 10, 1, 11, 31, 40, 21]
- tabela da RSSSF x jogos — Warszawianka tabela [22, 8, 1, 13, 26, 33, 17] jogos [22, 8, 1, 13, 26, 53, 17]
- os jogos da matriz não fecham com as tabelas publicadas, que concordam entre si, em 1 clubes: a classificação final fica com os números publicados (observação na linha)
- 90minut: "22 Strzelec Siedlce" casado com Strzelec Siedlce pelos jogos (22 placares iguais)
- 90minut: 127 de 132 jogos casados (data, hora e público); 127 datas do 90minut
- artilheiro Ernest Wilimowski: 34 gols pela RSSSF (polhist) e pela Wikipédia pl; a lista poltops dá 33 (revisão POL1-006)

### 1935

- tabela da Wikipédia x jogos — Pogoń Lwów tabela [20, 11, 3, 6, 55, 31, 25] jogos [20, 10, 3, 7, 52, 34, 23]
- tabela da Wikipédia x jogos — Wisła Cracóvia tabela [20, 10, 3, 7, 51, 33, 23] jogos [20, 10, 3, 7, 51, 38, 23]
- tabela da Wikipédia x jogos — Legia Varsóvia tabela [20, 8, 2, 10, 32, 46, 18] jogos [20, 9, 2, 9, 35, 43, 20]
- tabela da Wikipédia x jogos — Polonia Varsóvia tabela [20, 3, 2, 15, 15, 57, 8] jogos [20, 3, 2, 15, 18, 57, 8]
- tabela da RSSSF x jogos — Pogoń Lwów tabela [20, 11, 3, 6, 55, 31, 25] jogos [20, 10, 3, 7, 52, 34, 23]
- tabela da RSSSF x jogos — Wisła Cracóvia tabela [20, 10, 3, 7, 51, 33, 23] jogos [20, 10, 3, 7, 51, 38, 23]
- tabela da RSSSF x jogos — Legia Varsóvia tabela [20, 8, 2, 10, 32, 46, 18] jogos [20, 9, 2, 9, 35, 43, 20]
- tabela da RSSSF x jogos — Polonia Varsóvia tabela [20, 3, 2, 15, 15, 57, 8] jogos [20, 3, 2, 15, 18, 57, 8]
- os jogos da matriz não fecham com as tabelas publicadas, que concordam entre si, em 4 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 5 posições (ex.: ['Pogoń Lwów', 'Warta Poznań'])
- 90minut: 109 de 110 jogos casados (data, hora e público); 109 datas do 90minut

### 1936

- tabela da RSSSF x jogos — Śląsk Świętochłowice tabela [18, 4, 3, 11, 31, 40, 11] jogos [18, 4, 3, 11, 21, 40, 11] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Legia Varsóvia tabela [18, 3, 2, 13, 34, 46, 8] jogos [18, 3, 2, 13, 24, 46, 8] (a tabela da Wikipédia fecha com os jogos)
- 90minut: 90 de 90 jogos casados (data, hora e público); 90 datas do 90minut

### 1937

- tabela da Wikipédia x jogos — Warta Poznań tabela [16, 6, 4, 6, 34, 38, 16] jogos [16, 6, 4, 6, 34, 36, 16]
- tabela da RSSSF x jogos — Cracovia tabela [18, 8, 6, 2, 37, 16, 22] jogos [16, 8, 6, 2, 37, 16, 22] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — AKS Chorzów tabela [18, 8, 4, 4, 31, 22, 20] jogos [16, 8, 4, 4, 31, 22, 20] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Ruch Chorzów tabela [18, 7, 5, 4, 40, 29, 19] jogos [16, 7, 5, 4, 40, 29, 19] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Warta Poznań tabela [18, 6, 4, 6, 34, 38, 16] jogos [16, 6, 4, 6, 34, 36, 16]
- tabela da RSSSF x jogos — Wisła Cracóvia tabela [18, 6, 3, 7, 30, 23, 15] jogos [16, 6, 3, 7, 30, 23, 15] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Pogoń Lwów tabela [18, 6, 3, 7, 19, 23, 15] jogos [16, 6, 3, 7, 19, 23, 15] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Warszawianka tabela [18, 6, 2, 8, 28, 44, 14] jogos [16, 6, 2, 8, 28, 44, 14] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — ŁKS Łódź tabela [18, 5, 2, 9, 30, 39, 12] jogos [16, 5, 2, 9, 30, 39, 12] (a tabela da Wikipédia fecha com os jogos)
- 90minut: 70 de 72 jogos casados (data, hora e público); 70 datas do 90minut; nomes sem cadastro: Dąb Katowice

### 1938

- tabela da Wikipédia x jogos — Polonia Varsóvia tabela [18, 9, 1, 8, 40, 35, 19] jogos [18, 9, 1, 8, 40, 38, 19]
- tabela da RSSSF x jogos — Polonia Varsóvia tabela [18, 9, 1, 8, 40, 35, 19] jogos [18, 9, 1, 8, 40, 38, 19]
- os jogos da matriz não fecham com as tabelas publicadas, que concordam entre si, em 1 clubes: a classificação final fica com os números publicados (observação na linha)
- 90minut: 90 de 90 jogos casados (data, hora e público); 90 datas do 90minut

### 1946

- sem ocorrências

### 1947

- tabela (Grupo 1) da RSSSF x jogos — Polonia Varsóvia tabela [16, 10, 4, 2, 70, 20, 24] jogos [16, 10, 4, 2, 70, 26, 24] (a tabela da Wikipédia fecha com os jogos)
- tabela (Grupo 2) da RSSSF x jogos — Glinik Gorlice tabela [18, 5, 2, 11, 55, 52, 12] jogos [18, 5, 2, 11, 35, 52, 12] (a tabela da Wikipédia fecha com os jogos)
- tabela (Grupo 3) da RSSSF x jogos — Tęcza Kielce tabela [16, 8, 1, 7, 34, 38, 17] jogos [16, 8, 1, 7, 34, 36, 17] (a tabela da Wikipédia fecha com os jogos)

### 1948

- 90minut: "ZZK Poznań" casado com Lech Poznań pelos jogos (24 placares iguais)
- 90minut: "Rymer-19 Rybnik" casado com Rymer Rybnik pelos jogos (24 placares iguais)
- 90minut: 180 de 183 jogos casados (data, hora e público); 180 datas do 90minut

### 1949

- tabela da Wikipédia x jogos — ŁKS Łódź tabela [22, 8, 6, 8, 43, 48, 22] jogos [22, 8, 6, 8, 49, 48, 22]
- tabela da RSSSF x jogos — ŁKS Łódź tabela [22, 8, 6, 8, 43, 48, 22] jogos [22, 8, 6, 8, 49, 48, 22]
- os jogos da matriz não fecham com as tabelas publicadas, que concordam entre si, em 1 clubes: a classificação final fica com os números publicados (observação na linha)
- 90minut: "ŁKS-Włókniarz Łódź" casado com ŁKS Łódź pelos jogos (18 placares iguais)
- 90minut: "Gwardia-Wisła Kraków" casado com Wisła Cracóvia pelos jogos (18 placares iguais)
- 90minut: "Kolejarz Warszawa" casado com Polonia Varsóvia pelos jogos (18 placares iguais)
- 90minut: 132 de 132 jogos casados (data, hora e público); 132 datas do 90minut

### 1950

- Lech Poznań x Ruch Chorzów: fica 1-3 (RSSSF); a matriz da Wikipédia dá 1-2, que fecha pior com as tabelas
- 90minut: "Kolejarz Warszawa" casado com Polonia Varsóvia pelos jogos (12 placares iguais)
- 90minut: "Budowlani Chorzów" casado com AKS Chorzów pelos jogos (12 placares iguais)
- 90minut: "Związkowiec Kraków" casado com Garbarnia Cracóvia pelos jogos (12 placares iguais)
- 90minut: "Ogniwo Kraków" casado com Cracovia pelos jogos (12 placares iguais)
- 90minut: "Związkowiec Poznań" casado com Warta Poznań pelos jogos (12 placares iguais)
- 90minut: "ŁKS-Włókniarz Łódź" casado com ŁKS Łódź pelos jogos (12 placares iguais)
- 90minut: 130 de 132 jogos casados (data, hora e público); 130 datas do 90minut
- artilheiro Teodor Anioła: 21 gols pela RSSSF (polhist) e pela Wikipédia pl; a lista poltops dá 20 (revisão POL1-006)

### 1951

- 90minut: "Ogniwo Kraków" casado com Cracovia pelos jogos (12 placares iguais)
- 90minut: "Włókniarz Łódź" casado com ŁKS Łódź pelos jogos (12 placares iguais)
- 90minut: "Gwardia Szczecin" casado com Arkonia Szczecin pelos jogos (12 placares iguais)
- 90minut: "Włókniarz Kraków" casado com Garbarnia Cracóvia pelos jogos (12 placares iguais)
- 90minut: "Budowlani Chorzów" casado com AKS Chorzów pelos jogos (12 placares iguais)
- 90minut: "Kolejarz Warszawa" casado com Polonia Varsóvia pelos jogos (12 placares iguais)
- 90minut: 132 de 132 jogos casados (data, hora e público); 132 datas do 90minut

### 1952

- 90minut: "OWKS Kraków" casado com Wawel Cracóvia pelos jogos (8 placares iguais)
- 90minut: "Włókniarz Łódź" casado com ŁKS Łódź pelos jogos (8 placares iguais)
- 90minut: "Ogniwo Kraków" casado com Cracovia pelos jogos (4 placares iguais)
- 90minut: "Budowlani Gdańsk" casado com Lechia Gdańsk pelos jogos (4 placares iguais)
- 90minut: "Kolejarz Warszawa" casado com Polonia Varsóvia pelos jogos (4 placares iguais)
- 90minut: "Budowlani Chorzów" casado com AKS Chorzów pelos jogos (4 placares iguais)
- 90minut: 60 de 62 jogos casados (data, hora e público); 60 datas do 90minut

### 1953

- tabela da Wikipédia x jogos — Polonia Bytom tabela [22, 10, 3, 9, 33, 29, 23] jogos [22, 10, 3, 9, 33, 28, 23]
- tabela da Wikipédia x jogos — Lechia Gdańsk tabela [22, 2, 8, 12, 21, 35, 12] jogos [22, 2, 8, 12, 20, 35, 12]
- tabela da RSSSF x jogos — Polonia Bytom tabela [22, 10, 3, 9, 33, 29, 23] jogos [22, 10, 3, 9, 33, 28, 23]
- tabela da RSSSF x jogos — Lechia Gdańsk tabela [22, 2, 8, 12, 21, 35, 12] jogos [22, 2, 8, 12, 20, 35, 12]
- os jogos da matriz não fecham com as tabelas publicadas, que concordam entre si, em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- 90minut: "Budowlani Gdańsk" casado com Lechia Gdańsk pelos jogos (14 placares iguais)
- 90minut: "Ogniwo Kraków" casado com Cracovia pelos jogos (14 placares iguais)
- 90minut: "Budowlani Opole" casado com Odra Opole pelos jogos (14 placares iguais)
- 90minut: "Budowlani Chorzów" casado com AKS Chorzów pelos jogos (14 placares iguais)
- 90minut: "OWKS Kraków" casado com Wawel Cracóvia pelos jogos (14 placares iguais)
- 90minut: 132 de 132 jogos casados (data, hora e público); 132 datas do 90minut

### 1954

- 90minut: "Ogniwo Kraków" casado com Cracovia pelos jogos (14 placares iguais)
- 90minut: "Włókniarz Łódź" casado com ŁKS Łódź pelos jogos (14 placares iguais)
- 90minut: "Gwardia Bydgoszcz" casado com Polonia Bydgoszcz pelos jogos (14 placares iguais)
- 90minut: "Budowlani Chorzów" casado com AKS Chorzów pelos jogos (14 placares iguais)
- 90minut: 110 de 110 jogos casados (data, hora e público); 110 datas do 90minut

### 1955

- 90minut: "Włókniarz Łódź" casado com ŁKS Łódź pelos jogos (18 placares iguais)
- 90minut: "Gwardia Bydgoszcz" casado com Polonia Bydgoszcz pelos jogos (18 placares iguais)
- 90minut: "Sparta Bytom" casado com Polonia Bytom pelos jogos (18 placares iguais)
- 90minut: 132 de 132 jogos casados (data, hora e público); 132 datas do 90minut

### 1956

- tabela da Wikipédia x jogos — Zagłębie Sosnowiec tabela [22, 6, 5, 11, 35, 43, 17] jogos [22, 6, 5, 11, 32, 43, 17]
- tabela da RSSSF x jogos — Zagłębie Sosnowiec tabela [22, 6, 5, 11, 35, 43, 17] jogos [22, 6, 5, 11, 32, 43, 17]
- os jogos da matriz não fecham com as tabelas publicadas, que concordam entre si, em 1 clubes: a classificação final fica com os números publicados (observação na linha)
- 90minut: "Budowlani Opole" casado com Odra Opole pelos jogos (22 placares iguais)
- 90minut: 132 de 132 jogos casados (data, hora e público); 132 datas do 90minut

### 1957

- tabela da Wikipédia x jogos — Zagłębie Sosnowiec tabela [22, 5, 10, 7, 38, 45, 20] jogos [22, 5, 10, 7, 28, 45, 20]
- tabela da RSSSF x jogos — Zagłębie Sosnowiec tabela [22, 5, 10, 7, 38, 45, 20] jogos [22, 5, 10, 7, 28, 45, 20]
- os jogos da matriz não fecham com as tabelas publicadas, que concordam entre si, em 1 clubes: a classificação final fica com os números publicados (observação na linha)
- 90minut: "Budowlani Opole" casado com Odra Opole pelos jogos (22 placares iguais)
- 90minut: 132 de 132 jogos casados (data, hora e público); 132 datas do 90minut

### 1958

- tabela da Wikipédia x jogos — Wisła Cracóvia tabela [23, 8, 4, 11, 39, 50, 20] jogos [22, 8, 4, 10, 39, 50, 20]
- tabela da RSSSF x jogos — Wisła Cracóvia tabela [22, 8, 4, 11, 39, 50, 20] jogos [22, 8, 4, 10, 39, 50, 20]
- 90minut: "Budowlani Opole" casado com Odra Opole pelos jogos (22 placares iguais)
- 90minut: 132 de 132 jogos casados (data, hora e público); 132 datas do 90minut

### 1959

- 90minut: 132 de 132 jogos casados (data, hora e público); 132 datas do 90minut

### 1960

- tabela da Wikipédia x jogos — Lechia Gdańsk tabela [22, 7, 4, 11, 25, 35, 18] jogos [22, 7, 4, 11, 29, 35, 18]
- tabela da RSSSF x jogos — Lechia Gdańsk tabela [22, 7, 4, 11, 25, 35, 18] jogos [22, 7, 4, 11, 29, 35, 18]
- os jogos da matriz não fecham com as tabelas publicadas, que concordam entre si, em 1 clubes: a classificação final fica com os números publicados (observação na linha)
- 90minut: 132 de 132 jogos casados (data, hora e público); 132 datas do 90minut

### 1961

- tabela da RSSSF x jogos — Polonia Bydgoszcz tabela [26, 8, 3, 15, 36, 71, 19] jogos [26, 8, 3, 15, 36, 69, 19] (a tabela da Wikipédia fecha com os jogos)
- 90minut: 182 de 182 jogos casados (data, hora e público); 182 datas do 90minut

### 1962

- 90minut: 84 de 98 jogos casados (data, hora e público); 84 datas do 90minut

### 1962/63

- 90minut: 182 de 182 jogos casados (data, hora e público); 35 datas do 90minut

### 1963/64

- tabela da Wikipédia x jogos — Górnik Zabrze tabela [26, 17, 6, 3, 57, 23, 40] jogos [26, 17, 6, 3, 59, 24, 40]
- tabela da Wikipédia x jogos — Polonia Bytom tabela [26, 11, 5, 10, 39, 33, 27] jogos [26, 11, 5, 10, 40, 35, 27]
- tabela da RSSSF x jogos — Górnik Zabrze tabela [26, 17, 6, 3, 57, 23, 38] jogos [26, 17, 6, 3, 59, 24, 40]
- tabela da RSSSF x jogos — Polonia Bytom tabela [26, 11, 5, 10, 39, 33, 27] jogos [26, 11, 5, 10, 40, 35, 27]
- 90minut: 182 de 182 jogos casados (data, hora e público); 60 datas do 90minut

### 1964/65

- Gwardia Varsóvia x Ruch Chorzów: o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- ŁKS Łódź x Zawisza Bydgoszcz: o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Odra Opole x Śląsk Wrocław: o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Stal Rzeszów x Unia Racibórz: o ogol não tem o jogo; entra 5-0 pela matriz da Wikipédia, sem data
- Pogoń Szczecin x Legia Varsóvia: o ogol não tem o jogo; entra 1-3 pela matriz da Wikipédia, sem data
- 90minut: 182 de 182 jogos casados (data, hora e público); 79 datas do 90minut

### 1965/66

- 90minut: 182 de 182 jogos casados (data, hora e público); 108 datas do 90minut

### 1966/67

- 90minut: 182 de 182 jogos casados (data, hora e público); 141 datas do 90minut

### 1967/68

- 90minut: 182 de 182 jogos casados (data, hora e público); 117 datas do 90minut

### 1968/69

- tabela da Wikipédia x jogos — Polonia Bytom tabela [29, 8, 12, 9, 30, 23, 28] jogos [26, 8, 12, 6, 30, 23, 28]
- tabela da RSSSF x jogos — Polonia Bytom tabela [26, 8, 12, 9, 30, 23, 28] jogos [26, 8, 12, 6, 30, 23, 28]
- 90minut: 182 de 182 jogos casados (data, hora e público); 143 datas do 90minut

### 1969/70

- placar diferente na matriz da Wikipédia — Szombierki Bytom x Legia Varsóvia: ogol 2-2; Wikipédia 3-2
- 90minut: 182 de 182 jogos casados (data, hora e público); 110 datas do 90minut

### 1970/71

- 90minut: 182 de 182 jogos casados (data, hora e público); 115 datas do 90minut

### 1971/72

- 90minut: 182 de 182 jogos casados (data, hora e público); 95 datas do 90minut

### 1972/73

- tabela da RSSSF x jogos — Legia Varsóvia tabela [26, 6, 11, 9, 29, 28, 26] jogos [26, 6, 11, 9, 29, 28, 23] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Zagłębie Sosnowiec tabela [26, 8, 6, 12, 30, 31, 23] jogos [26, 8, 6, 12, 30, 31, 22] (a tabela da Wikipédia fecha com os jogos)
- 90minut: 182 de 182 jogos casados (data, hora e público); 128 datas do 90minut

### 1973/74

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['ŁKS Łódź', 'ROW Rybnik'])
- 90minut: 240 de 240 jogos casados (data, hora e público); 128 datas do 90minut

### 1974/75

- tabela da RSSSF x jogos — Górnik Zabrze tabela [30, 7, 15, 8, 48, 46, 28] jogos [30, 7, 15, 8, 48, 46, 29] (a tabela da Wikipédia fecha com os jogos)
- 90minut: 240 de 240 jogos casados (data, hora e público); 132 datas do 90minut

### 1975/76

- 90minut: 240 de 240 jogos casados (data, hora e público); 115 datas do 90minut

### 1976/77

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Wisła Cracóvia', 'Szombierki Bytom'])
- 90minut: 240 de 240 jogos casados (data, hora e público); 97 datas do 90minut

### 1977/78

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 8 posições (ex.: ['ŁKS Łódź', 'Legia Varsóvia'])
- 90minut: 240 de 240 jogos casados (data, hora e público); 122 datas do 90minut

### 1978/79

- tabela da RSSSF x jogos — Odra Opole tabela [30, 13, 6, 11, 42, 28, 34] jogos [30, 14, 6, 10, 42, 28, 34] (a tabela da Wikipédia fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['ŁKS Łódź', 'Wisła Cracóvia'])
- 90minut: 240 de 240 jogos casados (data, hora e público); 112 datas do 90minut

### 1979/80

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Górnik Zabrze', 'ŁKS Łódź'])
- 90minut: 240 de 240 jogos casados (data, hora e público); 76 datas do 90minut

### 1980/81

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 6 posições (ex.: ['Szombierki Bytom', 'Śląsk Wrocław'])
- 90minut: 240 de 240 jogos casados (data, hora e público); 83 datas do 90minut

### 1981/82

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 4 posições (ex.: ['Widzew Łódź', 'Śląsk Wrocław'])
- 90minut: 240 de 240 jogos casados (data, hora e público); 70 datas do 90minut
- artilheiro Grzegorz Kapica: 15 gols pela RSSSF (polhist) e pela Wikipédia pl; a lista poltops dá 16 (revisão POL1-006)

### 1982/83

- 90minut: 240 de 240 jogos casados (data, hora e público); 91 datas do 90minut

### 1983/84

- 90minut: 240 de 240 jogos casados (data, hora e público); 85 datas do 90minut

### 1984/85

- tabela da RSSSF x jogos — Widzew Łódź tabela [30, 13, 12, 5, 34, 16, 39] jogos [30, 13, 12, 5, 34, 16, 38] (a tabela da Wikipédia fecha com os jogos)
- 90minut: 240 de 240 jogos casados (data, hora e público); 91 datas do 90minut

### 1985/86

- tabela da Wikipédia x jogos — Śląsk Wrocław tabela [30, 9, 11, 10, 39, 35, 29] jogos [30, 9, 11, 10, 39, 36, 29]
- tabela da RSSSF x jogos — Śląsk Wrocław tabela [30, 9, 11, 10, 39, 35, 29] jogos [30, 9, 11, 10, 39, 36, 29]
- 90minut: 238 de 240 jogos casados (data, hora e público); 79 datas do 90minut

### 1986/87

- tabela da Wikipédia x jogos — Lech Poznań tabela [29, 9, 11, 9, 36, 35, 29] jogos [30, 9, 12, 9, 37, 36, 30]
- tabela da Wikipédia x jogos — Zagłębie Lubin tabela [29, 8, 12, 9, 27, 25, 28] jogos [30, 8, 12, 10, 27, 27, 28]
- tabela da Wikipédia x jogos — Olimpia Poznań tabela [29, 6, 14, 9, 21, 35, 22] jogos [30, 6, 14, 10, 22, 38, 22]
- tabela da Wikipédia x jogos — Polonia Bytom tabela [29, 5, 14, 10, 24, 37, 21] jogos [30, 5, 15, 10, 25, 38, 22]
- tabela da Wikipédia x jogos — Ruch Chorzów tabela [29, 3, 14, 12, 16, 33, 18] jogos [30, 4, 14, 12, 18, 33, 20]
- tabela da Wikipédia x jogos — Stal Mielec tabela [29, 5, 10, 14, 24, 44, 17] jogos [30, 6, 10, 14, 27, 45, 19]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Olimpia Poznań', 'Polonia Bytom'])
- 90minut: 237 de 240 jogos casados (data, hora e público); 79 datas do 90minut

### 1987/88

- tabela da Wikipédia x jogos — Śląsk Wrocław tabela [30, 9, 11, 10, 32, 30, 29] jogos [30, 9, 11, 10, 31, 32, 29]
- tabela da Wikipédia x jogos — Zagłębie Lubin tabela [30, 8, 10, 12, 23, 25, 26] jogos [30, 8, 11, 11, 23, 25, 26]
- 90minut: 238 de 240 jogos casados (data, hora e público); 38 datas do 90minut

### 1988/89

- tabela da Wikipédia x jogos — Śląsk Wrocław tabela [30, 7, 15, 8, 34, 35, 29] jogos [30, 7, 14, 9, 34, 35, 28]
- tabela da Wikipédia x jogos — Pogoń Szczecin tabela [30, 6, 10, 14, 34, 50, 19] jogos [30, 7, 9, 14, 34, 50, 20]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['Śląsk Wrocław', 'Widzew Łódź'])
- ordem oficial: do 7º ao 9º pela tabela do 90minut.pl (liga585), que fecha com os jogos (ogol e 90minut): o Śląsk tem 7-14-9 e 28 pontos (Pogoń 2-1 Śląsk em 24/06/1989); a Wikipédia en dá 7-15-8, 29 pontos, e o põe em 7º (ORDEM_90MINUT)
- 90minut: "GKS Jastrzębie (Jastrzębie Zdrój)" casado com GKS Jastrzębie pelos jogos (30 placares iguais)
- 90minut: 240 de 240 jogos casados (data, hora e público); 52 datas do 90minut
- 90minut: autores dos gols em 217 de 217 jogos com gols (566 de 566 gols)

### 1989/90

- tabela da Wikipédia x jogos — Olimpia Poznań tabela [30, 12, 10, 8, 35, 22, 36] jogos [30, 12, 10, 8, 35, 23, 36]
- tabela da Wikipédia x jogos — Wisła Cracóvia tabela [30, 8, 12, 10, 32, 34, 31] jogos [30, 8, 12, 10, 32, 33, 31]
- tabela da Wikipédia x jogos — Stal Mielec tabela [30, 8, 10, 12, 27, 37, 26] jogos [30, 8, 10, 12, 27, 38, 26]
- tabela da Wikipédia x jogos — Jagiellonia Białystok tabela [29, 3, 13, 13, 19, 45, 13] jogos [30, 3, 13, 14, 19, 45, 13]
- 90minut: 240 de 240 jogos casados (data, hora e público); 67 datas do 90minut
- 90minut: autores dos gols em 205 de 205 jogos com gols (484 de 484 gols)

### 1990/91

- tabela da Wikipédia x jogos — Lech Poznań tabela [30, 10, 13, 7, 48, 28, 33] jogos [30, 10, 13, 7, 49, 28, 33]
- tabela da Wikipédia x jogos — Igloopol Dębica tabela [30, 7, 12, 11, 29, 44, 26] jogos [30, 7, 12, 11, 29, 45, 26]
- tabela da Wikipédia x jogos — Ruch Chorzów tabela [30, 7, 11, 12, 25, 34, 25] jogos [30, 7, 11, 12, 25, 35, 25]
- tabela da RSSSF x jogos — Lech Poznań tabela [30, 11, 12, 7, 48, 28, 33] jogos [30, 10, 13, 7, 49, 28, 33]
- tabela da RSSSF x jogos — Igloopol Dębica tabela [30, 7, 12, 11, 29, 44, 26] jogos [30, 7, 12, 11, 29, 45, 26]
- tabela da RSSSF x jogos — Ruch Chorzów tabela [30, 7, 11, 12, 25, 34, 25] jogos [30, 7, 11, 12, 25, 35, 25]
- tabela da RSSSF x jogos — Zawisza Bydgoszcz tabela [30, 8, 8, 14, 27, 41, 23] jogos [30, 8, 7, 15, 27, 41, 23] (a tabela da Wikipédia fecha com os jogos)
- 90minut: 240 de 240 jogos casados (data, hora e público); 56 datas do 90minut
- 90minut: sem os autores dos gols nesta temporada (o site não tem as fichas dos jogos)

### 1991/92

- tabela da Wikipédia x jogos — Igloopol Dębica tabela [34, 2, 7, 25, 15, 76, 11] jogos [34, 2, 7, 25, 14, 76, 11]
- tabela da RSSSF x jogos — Igloopol Dębica tabela [34, 2, 7, 25, 15, 76, 11] jogos [34, 2, 7, 25, 14, 76, 11]
- 90minut: 306 de 306 jogos casados (data, hora e público); 72 datas do 90minut
- 90minut: sem os autores dos gols nesta temporada (o site não tem as fichas dos jogos)

### 1992/93

- ŁKS Łódź x Olimpia Poznań (1993-06-20, 7-1 no ogol): fora do pacote — 7-1 no campo, anulado pela federação por suspeita de manipulação
- Wisła Cracóvia x Legia Varsóvia (1993-06-20, 6-0 no ogol): fora do pacote — 0-6 no campo, anulado pela federação por suspeita de manipulação
- tabela da Wikipédia x jogos — ŁKS Łódź tabela [33, 18, 11, 4, 50, 26, 47] jogos [33, 18, 11, 4, 53, 32, 47]
- tabela da Wikipédia x jogos — Siarka Tarnobrzeg tabela [34, 11, 9, 14, 39, 38, 31] jogos [34, 11, 9, 14, 39, 42, 31]
- tabela da Wikipédia x jogos — Śląsk Wrocław tabela [34, 9, 5, 20, 33, 72, 23] jogos [34, 9, 5, 20, 33, 74, 23]
- tabela da RSSSF x jogos — Legia Varsóvia tabela [34, 21, 7, 6, 50, 26, 47] jogos [33, 20, 7, 6, 50, 26, 47] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — ŁKS Łódź tabela [34, 19, 11, 4, 53, 32, 47] jogos [33, 18, 11, 4, 53, 32, 47]
- tabela da RSSSF x jogos — Wisła Cracóvia tabela [34, 12, 10, 12, 48, 42, 34] jogos [33, 12, 10, 11, 49, 37, 34] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Siarka Tarnobrzeg tabela [34, 11, 9, 14, 39, 38, 31] jogos [34, 11, 9, 14, 39, 42, 31]
- tabela da RSSSF x jogos — Hutnik Cracóvia tabela [34, 9, 12, 13, 40, 46, 29] jogos [34, 8, 13, 13, 40, 46, 29] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Śląsk Wrocław tabela [34, 9, 5, 20, 33, 72, 23] jogos [34, 9, 5, 20, 33, 74, 23]
- tabela da RSSSF x jogos — Olimpia Poznań tabela [34, 7, 7, 20, 28, 56, 21] jogos [33, 7, 7, 19, 27, 49, 21] (a tabela da Wikipédia fecha com os jogos)
- 304 jogos para 18 clubes (esperados 306)
- 90minut: 304 de 304 jogos casados (data, hora e público); 54 datas do 90minut
- 90minut: sem os autores dos gols nesta temporada (o site não tem as fichas dos jogos)

### 1993/94

- tabela da Wikipédia x jogos — Widzew Łódź tabela [34, 12, 15, 7, 43, 34, 39] jogos [34, 12, 15, 7, 45, 33, 39]
- tabela da Wikipédia x jogos — Hutnik Cracóvia tabela [34, 12, 13, 9, 34, 28, 37] jogos [34, 12, 13, 9, 33, 30, 37]
- tabela da Wikipédia x jogos — Stal Stalowa Wola tabela [34, 8, 14, 12, 40, 47, 30] jogos [34, 8, 14, 12, 25, 37, 30]
- tabela da Wikipédia x jogos — Zagłębie Lubin tabela [34, 9, 12, 13, 25, 37, 30] jogos [34, 9, 12, 13, 40, 47, 30] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Siarka Tarnobrzeg tabela [34, 5, 9, 20, 28, 61, 19] jogos [34, 5, 9, 20, 25, 57, 19] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Polonia Varsóvia tabela [34, 4, 11, 19, 25, 57, 19] jogos [34, 4, 11, 19, 28, 61, 19] (a tabela da RSSSF fecha com os jogos)
- tabela da RSSSF x jogos — Widzew Łódź tabela [34, 12, 15, 7, 43, 34, 38] jogos [34, 12, 15, 7, 45, 33, 39]
- tabela da RSSSF x jogos — Hutnik Cracóvia tabela [34, 12, 13, 9, 34, 28, 37] jogos [34, 12, 13, 9, 33, 30, 37]
- tabela da RSSSF x jogos — Stal Stalowa Wola tabela [34, 8, 14, 12, 26, 37, 30] jogos [34, 8, 14, 12, 25, 37, 30]
- tabela da RSSSF x jogos — Warta Poznań tabela [34, 11, 8, 15, 30, 43, 30] jogos [34, 11, 8, 15, 32, 45, 30] (a tabela da Wikipédia fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Siarka Tarnobrzeg', 'Polonia Varsóvia'])
- 90minut: 306 de 306 jogos casados (data, hora e público); 60 datas do 90minut
- 90minut: sem os autores dos gols nesta temporada (o site não tem as fichas dos jogos)

### 1994/95

- tabela da Wikipédia x jogos — Widzew Łódź tabela [34, 17, 11, 6, 47, 25, 45] jogos [34, 17, 11, 6, 48, 25, 45]
- tabela da Wikipédia x jogos — Wisła Płock tabela [34, 8, 14, 12, 35, 42, 30] jogos [34, 8, 14, 12, 35, 43, 30]
- tabela da RSSSF x jogos — Widzew Łódź tabela [34, 17, 11, 6, 47, 25, 45] jogos [34, 17, 11, 6, 48, 25, 45]
- tabela da RSSSF x jogos — Wisła Płock tabela [34, 8, 14, 12, 35, 42, 30] jogos [34, 8, 14, 12, 35, 43, 30]
- Sokół Pniewy não está na temporada seguinte, mas não caiu: mudou-se para Tychy (Sokół Tychy, hoje GKS Tychy, que ficou com a vaga em 1995/96)
- Olimpia Poznań não está na temporada seguinte, mas não caiu: fundiu-se com o Lechia Gdańsk (Olimpia/Lechia Gdańsk, que ficou com a vaga em 1995/96)
- 90minut: 306 de 306 jogos casados (data, hora e público); 52 datas do 90minut
- 90minut: autores dos gols em 270 de 271 jogos com gols (732 de 735 gols)
- Widzew Łódź x Wisła Płock (1995-05-10, 3-0): sem autores dos gols — os autores do 90minut somam 2-0 e o placar é 3-0 ("Dariusz Podolski 21, Zbigniew Wyciszkiewicz 33")

### 1995/96

- tabela da RSSSF x jogos — Zagłębie Lubin tabela [34, 11, 11, 12, 34, 35, 32] jogos [34, 11, 11, 12, 34, 35, 44] (a tabela da Wikipédia fecha com os jogos)
- 90minut: "Lechia/Olimpia Gdańsk" casado com Olimpia-Lechia Gdańsk pelos jogos (34 placares iguais)
- 90minut: 306 de 306 jogos casados (data, hora e público); 1 datas do 90minut
- 90minut: autores dos gols em 270 de 272 jogos com gols (769 de 775 gols)
- Olimpia-Lechia Gdańsk x GKS Katowice (1995-08-30, 0-3): sem autores dos gols — o 90minut não tem a ficha do jogo nem os autores (placar sem jogo, talvez W.O.)
- Olimpia-Lechia Gdańsk x Lech Poznań (1995-10-01, 0-3): sem autores dos gols — o 90minut não tem a ficha do jogo nem os autores (placar sem jogo, talvez W.O.)

### 1996/97

- GKS Tychy x Odra Wodzisław (1997-04-05): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Śląsk Wrocław x GKS Tychy (1997-05-04): DA no ogol; fica 3-0 pela matriz da Wikipédia
- GKS Tychy x Widzew Łódź (1997-05-07): DA no ogol; fica 0-3 pela matriz da Wikipédia
- GKS Katowice x GKS Tychy (1997-05-11): DA no ogol; fica 3-0 pela matriz da Wikipédia
- GKS Tychy x Amica Wronki (1997-05-18): DA no ogol; fica 0-3 pela matriz da Wikipédia
- GKS Tychy x Raków Częstochowa (1997-05-24): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Legia Varsóvia x GKS Tychy (1997-06-05): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Raków Częstochowa x Śląsk Wrocław (1997-06-18): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Zagłębie Lubin x GKS Tychy (1997-06-18): DA no ogol; fica 3-0 pela matriz da Wikipédia
- GKS Tychy x ŁKS Łódź (1997-06-25): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Śląsk Wrocław x Zagłębie Lubin (1997-06-25): DA no ogol; fica 0-3 pela matriz da Wikipédia
- 90minut: 306 de 306 jogos casados (data, hora e público); 5 datas do 90minut
- 90minut: autores dos gols em 269 de 270 jogos com gols (728 de 764 gols)
- Śląsk Wrocław x Legia Varsóvia (1997-06-08, 0-3): sem autores dos gols — o 90minut não tem a ficha do jogo nem os autores (placar sem jogo, talvez W.O.)
- 90minut: 11 jogos decididos fora de campo, sem autores (o placar não é o de campo): GKS Tychy x Odra Wodzisław (1997-04-05, 0-3); Śląsk Wrocław x GKS Tychy (1997-05-03, 3-0); GKS Tychy x Widzew Łódź (1997-05-07, 0-3); GKS Katowice x GKS Tychy (1997-05-10, 3-0); Legia Varsóvia x GKS Tychy (1997-05-14, 3-0); GKS Tychy x Amica Wronki (1997-05-17, 0-3); GKS Tychy x Raków Częstochowa (1997-05-24, 0-3); Raków Częstochowa x Śląsk Wrocław (1997-06-18, 3-0); Zagłębie Lubin x GKS Tychy (1997-06-18, 3-0); GKS Tychy x ŁKS Łódź (1997-06-25, 0-3); Śląsk Wrocław x Zagłębie Lubin (1997-06-25, 0-3)

### 1997/98

- 90minut: "Dyskobolia Grodzisk Wielkopolski" casado com Dyskobolia pelos jogos (32 placares iguais)
- 90minut: "KSZO Ostrowiec Świętokrzyski" casado com KSZO Ostrowiec pelos jogos (32 placares iguais)
- 90minut: 306 de 306 jogos casados (data, hora e público); 1 datas do 90minut
- 90minut: autores dos gols em 282 de 282 jogos com gols (730 de 730 gols)

### 1998/99

- 90minut: 240 de 240 jogos casados (data, hora e público); 1 datas do 90minut
- 90minut: autores dos gols em 220 de 220 jogos com gols (608 de 608 gols)

### 1999/00

- Polonia Varsóvia x Wisła Płock (1999-11-06): DA no ogol; fica 3-0 pela matriz da Wikipédia
- tabela da Wikipédia x jogos — Polonia Varsóvia tabela [30, 20, 5, 5, 56, 26, 65] jogos [30, 20, 5, 5, 57, 25, 65]
- tabela da Wikipédia x jogos — Wisła Płock tabela [30, 9, 7, 14, 35, 48, 34] jogos [30, 9, 7, 14, 35, 49, 34]
- tabela da Wikipédia x jogos — Pogoń Szczecin tabela [30, 8, 10, 12, 41, 53, 34] jogos [30, 8, 10, 12, 42, 53, 34]
- tabela da Wikipédia x jogos — ŁKS Łódź tabela [30, 7, 7, 16, 29, 42, 28] jogos [30, 7, 7, 16, 28, 42, 28]
- tabela da RSSSF x jogos — Polonia Varsóvia tabela [30, 20, 5, 5, 56, 26, 65] jogos [30, 20, 5, 5, 57, 25, 65]
- tabela da RSSSF x jogos — Wisła Płock tabela [30, 9, 7, 14, 35, 48, 34] jogos [30, 9, 7, 14, 35, 49, 34]
- tabela da RSSSF x jogos — Pogoń Szczecin tabela [30, 8, 10, 12, 41, 53, 34] jogos [30, 8, 10, 12, 42, 53, 34]
- tabela da RSSSF x jogos — ŁKS Łódź tabela [30, 7, 7, 16, 29, 42, 28] jogos [30, 7, 7, 16, 28, 42, 28]
- 90minut: "Dyskobolia Grodzisk Wielkopolski" casado com Dyskobolia pelos jogos (30 placares iguais)
- 90minut: 240 de 240 jogos casados (data, hora e público); 0 datas do 90minut
- 90minut: autores dos gols em 225 de 225 jogos com gols (672 de 675 gols)
- 90minut: 1 jogo decidido fora de campo, sem autores (o placar não é o de campo): Polonia Varsóvia x Wisła Płock (1999-11-06, 3-0)

### 2000/01

- tabela da Wikipédia x jogos — Ruch Chorzów tabela [30, 13, 5, 12, 50, 48, 44] jogos [30, 13, 5, 12, 50, 46, 44]
- tabela da Wikipédia x jogos — Ruch Radzionków tabela [30, 9, 4, 17, 29, 51, 31] jogos [30, 9, 4, 17, 27, 51, 31]
- 90minut: "Dyskobolia Grodzisk Wielkopolski" casado com Dyskobolia pelos jogos (30 placares iguais)
- 90minut: 240 de 240 jogos casados (data, hora e público); 0 datas do 90minut
- 90minut: autores dos gols em 220 de 221 jogos com gols (612 de 615 gols)
- Ruch Radzionków x Ruch Chorzów (2001-06-09, 0-3): sem autores dos gols — os autores do 90minut somam 2-3 e o placar é 0-3 ("Rafał Jarosz 17, Marian Janoszka 71 (k) - Jan Woś 60, Mariusz Śrutwa 89, 90"); nota do 90minut: "na boisku 2-3, zagrał nieuprawniony Marcin Klaczka"
- artilheiro Tomasz Frankowski (Wisła Cracóvia): 18 gols pela RSSSF; os autores do 90minut dão 19 (fica o número da RSSSF; falta uma 3ª fonte)

### 2001/02

- nenhum critério calculado reproduz a ordem oficial (Grupo do título); o mais próximo (saldo) difere em 3 posições (ex.: ['Odra Wodzisław', 'GKS Katowice'])
- nenhum critério calculado reproduz a ordem oficial (Grupo de rebaixamento); o mais próximo (confronto) difere em 2 posições (ex.: ['Śląsk Wrocław', 'Stomil Olsztyn'])
- 90minut: "KSZO Ostrowiec Świętokrzyski" casado com KSZO Ostrowiec pelos jogos (26 placares iguais)
- 90minut: "Dyskobolia Grodzisk Wielkopolski" casado com Dyskobolia pelos jogos (26 placares iguais)
- 90minut: 224 de 224 jogos casados (data, hora e público); 0 datas do 90minut
- 90minut: autores dos gols em 199 de 199 jogos com gols (562 de 562 gols)

### 2002/03

- Ruch Chorzów x Pogoń Szczecin (2002-06-03): DA no ogol; fica 3-0 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Ruch Chorzów x Zagłębie Lubin: ogol 0-3; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Legia Varsóvia x Wisła Płock: ogol 3-0; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Widzew Łódź x Wisła Cracóvia: ogol 2-4; Wikipédia 2-3
- placar diferente na matriz da Wikipédia — Wisła Cracóvia x Polonia Varsóvia: ogol 3-0; Wikipédia 2-0
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Widzew Łódź', 'Wisła Płock'])
- 90minut: "KSZO Ostrowiec Świętokrzyski" casado com KSZO Ostrowiec pelos jogos (26 placares iguais)
- 90minut: "Szczakowianka Jaworzno" casado com Szczakowianka pelos jogos (26 placares iguais)
- 90minut: "Dyskobolia Grodzisk Wielkopolski" casado com Dyskobolia pelos jogos (26 placares iguais)
- 90minut: 240 de 240 jogos casados (data, hora e público); 239 datas do 90minut
- 90minut: autores dos gols em 216 de 217 jogos com gols (643 de 649 gols)
- Legia Varsóvia x Wisła Płock (2003-05-11, 3-0): sem autores dos gols — os autores do 90minut somam 1-0 e o placar é 3-0 ("Tomasz Kiełbowicz 24"); nota do 90minut: "na boisku 1-0, pomiędzy 59. a 65. minutą na boisku było sześciu obcokrajowców w barwach gości"
- 90minut: 1 jogo decidido fora de campo, sem autores (o placar não é o de campo): Ruch Chorzów x Pogoń Szczecin (2003-06-03, 3-0)

### 2003/04

- Widzew Łódź x Dyskobolia (2004-06-11): DA no ogol; fica 0-1 pela matriz da Wikipédia
- Widzew Łódź x Polonia Varsóvia: o ogol tem o par duas vezes com o mesmo mandante; a matriz da Wikipédia dá Polonia Varsóvia 2-1 Widzew Łódź no returno; fica o ogol (a troca não fecha melhor)
- placar diferente na matriz da Wikipédia — Lech Poznań x Legia Varsóvia: ogol 0-1; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Lech Poznań x Widzew Łódź: ogol 1-1; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Widzew Łódź x Polonia Varsóvia: ogol 1-1, 2-1; Wikipédia 1-1
- tabela da Wikipédia x jogos — Dyskobolia tabela [26, 13, 7, 6, 59, 31, 46] jogos [26, 13, 7, 6, 57, 31, 46]
- tabela da Wikipédia x jogos — Widzew Łódź tabela [26, 4, 7, 15, 25, 52, 19] jogos [26, 4, 7, 15, 25, 50, 19]
- 90minut: "Świt Nowy Dwór Mazowiecki" casado com Świt Nowy Dwór pelos jogos (24 placares iguais)
- 90minut: "Dyskobolia Grodzisk Wielkopolski" casado com Dyskobolia pelos jogos (23 placares iguais)
- Widzew Łódź x Polonia Varsóvia (2004-04-10, 1-1): o 90minut dá o mando ao contrário (Polonia Warszawa 1-1 Widzew Łódź, no mesmo dia); os autores dos gols vêm dele, cada um com o seu clube; o mando fica o do ogol
- 90minut: 180 de 182 jogos casados (data, hora e público); 1 datas do 90minut
- Widzew Łódź x Polonia Varsóvia (2004-04-10): sem hora; a do ogol (18:00, convertida) não entra, porque na temporada ela bate com a do 90minut em 0 de 180 jogos (menos de 95%, PE-55)
- Widzew Łódź x Dyskobolia (2004-06-11): sem hora; a do ogol (20:00, convertida) não entra, porque na temporada ela bate com a do 90minut em 0 de 180 jogos (menos de 95%, PE-55)
- 90minut: autores dos gols em 165 de 165 jogos com gols (499 de 500 gols)
- 90minut: 1 jogo decidido fora de campo, sem autores (o placar não é o de campo): Widzew Łódź x Dyskobolia (2004-06-11, 0-1)

### 2004/05

- GKS Katowice x Odra Wodzisław (2005-05-25): fica 0-3 pela matriz da Wikipédia; o ogol dá 1-1, que fecha pior com as tabelas
- 90minut: "Dyskobolia Grodzisk Wielkopolski" casado com Dyskobolia pelos jogos (26 placares iguais)
- 90minut: 182 de 182 jogos casados (data, hora e público); 12 datas do 90minut
- 90minut: autores dos gols em 168 de 170 jogos com gols (493 de 498 gols)
- Lech Poznań x Pogoń Szczecin (2005-04-27, 1-1): sem autores dos gols — a linha do 90minut não separa mandante e visitante ("Damian Nawrocik 80"); nota do 90minut: "kontynuacja meczu; w pierwotnym terminie (1 kwietnia, 20:00) mecz przerwany przy stanie 0-1 w 39. minucie z powodu fałsz"
- GKS Katowice x Odra Wodzisław (2005-05-25, 0-3): sem autores dos gols — os autores do 90minut somam 1-1 e o placar é 0-3 ("Krzysztof Markowski 23 (k) - Jan Woś 90"); nota do 90minut: "mecz przerwany w 90. minucie przy stanie 1-1 z powodu wtargnięcia kibiców na boisko"

### 2005/06

- placar diferente na matriz da Wikipédia — Amica Wronki x GKS Bełchatów: ogol 3-1; Wikipédia 2-1
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 13 posições (ex.: ['Zagłębie Lubin', 'Amica Wronki'])
- Amica Wronki não está na temporada seguinte, mas não caiu: fundiu-se com o Lech Poznań depois da temporada (nota da tabela da Wikipédia)
- rebaixados pela temporada seguinte ['Polonia Varsóvia']; marcados na tabela da Wikipédia ['Lech Poznań', 'Polonia Varsóvia']
- 90minut: "Dyskobolia Grodzisk Wielkopolski" casado com Dyskobolia pelos jogos (30 placares iguais)
- 90minut: 240 de 240 jogos casados (data, hora e público); 4 datas do 90minut
- 90minut: autores dos gols em 212 de 212 jogos com gols (557 de 557 gols)

### 2006/07

- Arka Gdynia x Widzew Łódź (2007-05-16): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Korona Kielce x Górnik Zabrze (2006-11-17): fica 4-2 pela matriz da Wikipédia; o ogol dá Górnik Zabrze 0-0 Korona Kielce (o par duas vezes com o mesmo mandante)
- placar diferente na matriz da Wikipédia — Górnik Zabrze x Arka Gdynia: ogol 0-2; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Górnik Zabrze x Cracovia: ogol 5-1; Wikipédia 1-5
- placar diferente na matriz da Wikipédia — Górnik Zabrze x GKS Bełchatów: ogol 1-0; Wikipédia 0-4
- placar diferente na matriz da Wikipédia — Górnik Zabrze x Górnik Łęczna: ogol 2-3; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Górnik Zabrze x Widzew Łódź: ogol 0-0; Wikipédia 0-3
- placar diferente na matriz da Wikipédia — Widzew Łódź x Górnik Łęczna: ogol 3-0; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Widzew Łódź x Górnik Zabrze: ogol 2-1; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Wisła Płock x Górnik Zabrze: ogol 1-3; Wikipédia 0-1
- 90minut: "Dyskobolia Grodzisk Wielkopolski" casado com Dyskobolia pelos jogos (30 placares iguais)
- 90minut: 240 de 240 jogos casados (data, hora e público); 0 datas do 90minut
- 90minut: autores dos gols em 207 de 207 jogos com gols (621 de 624 gols)
- 90minut: 1 jogo decidido fora de campo, sem autores (o placar não é o de campo): Arka Gdynia x Widzew Łódź (2007-05-16, 3-0)

### 2007/08

- Polonia Bytom x Odra Wodzisław (2007-11-03): fica 1-0 pela matriz da Wikipédia; o ogol dá 0-1, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Dyskobolia x Polonia Bytom: ogol 5-0; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — GKS Bełchatów x Cracovia: ogol 1-1; Wikipédia 0-4
- placar diferente na matriz da Wikipédia — GKS Bełchatów x Dyskobolia: ogol 0-4; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — ŁKS Łódź x Dyskobolia: ogol 1-2; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Polonia Bytom x Górnik Zabrze: ogol 0-1; Wikipédia 0-4
- placar diferente na matriz da Wikipédia — Odra Wodzisław x Dyskobolia: ogol 2-3; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Widzew Łódź x Lech Poznań: ogol 1-1; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Zagłębie Sosnowiec x Jagiellonia Białystok: ogol 3-1; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Zagłębie Sosnowiec x Widzew Łódź: ogol 0-0; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Zagłębie Sosnowiec x Wisła Cracóvia: ogol 1-3; Wikipédia 0-0
- Dyskobolia não está na temporada seguinte, mas não caiu: fundiu-se com a Polonia Varsóvia, que ficou com a vaga em 2008/09
- 90minut: "Dyskobolia Grodzisk Wielkopolski" casado com Dyskobolia pelos jogos (30 placares iguais)
- 90minut: 240 de 240 jogos casados (data, hora e público); 0 datas do 90minut
- 90minut: autores dos gols em 214 de 214 jogos com gols (577 de 577 gols)

### 2008/09

- Górnik Zabrze x Piast Gliwice: o ogol tem o par duas vezes com o mesmo mandante; a matriz da Wikipédia dá Piast Gliwice 1-0 Górnik Zabrze no returno; fica o ogol (a troca não fecha melhor)
- placar diferente na matriz da Wikipédia — Górnik Zabrze x Piast Gliwice: ogol 0-1, 1-0; Wikipédia 1-0
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 9 posições (ex.: ['Jagiellonia Białystok', 'Ruch Chorzów'])
- Górnik Zabrze x Piast Gliwice (2009-04-03, 0-1): o 90minut dá o mando ao contrário (Piast Gliwice 1-0 Górnik Zabrze, no mesmo dia); os autores dos gols vêm dele, cada um com o seu clube; o mando fica o do ogol
- 90minut: 239 de 240 jogos casados (data, hora e público); 0 datas do 90minut
- 90minut: autores dos gols em 214 de 214 jogos com gols (524 de 524 gols)

### 2009/10

- 90minut: 240 de 240 jogos casados (data, hora e público); 0 datas do 90minut
- 90minut: autores dos gols em 216 de 216 jogos com gols (532 de 532 gols)

### 2010/11

- placar diferente na matriz da Wikipédia — Zagłębie Lubin x Wisła Cracóvia: ogol 0-3; Wikipédia 0-2
- tabela da Wikipédia x jogos — Zagłębie Lubin tabela [30, 10, 9, 11, 31, 41, 39] jogos [30, 10, 9, 11, 31, 38, 39]
- tabela da Wikipédia x jogos — Korona Kielce tabela [30, 10, 7, 13, 34, 49, 37] jogos [30, 10, 7, 13, 34, 48, 37]
- 90minut: 240 de 240 jogos casados (data, hora e público); 0 datas do 90minut
- 90minut: autores dos gols em 215 de 215 jogos com gols (578 de 578 gols)

### 2011/12

- Polonia Varsóvia x Lechia Gdańsk: o ogol tem o par duas vezes com o mesmo mandante; a matriz da Wikipédia dá Lechia Gdańsk 1-3 Polonia Varsóvia no returno; fica o ogol (a troca não fecha melhor)
- placar diferente na matriz da Wikipédia — Polonia Varsóvia x Lechia Gdańsk: ogol 1-0, 3-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Polonia Varsóvia x Podbeskidzie: ogol 2-1; Wikipédia 2-2
- Polonia Varsóvia x Lechia Gdańsk (2011-12-02, 3-1): o 90minut dá o mando ao contrário (Lechia Gdańsk 1-3 Polonia Warszawa, no mesmo dia); os autores dos gols vêm dele, cada um com o seu clube; o mando fica o do ogol
- 90minut: 239 de 240 jogos casados (data, hora e público); 0 datas do 90minut
- 90minut: autores dos gols em 213 de 213 jogos com gols (527 de 527 gols)

### 2012/13

- rebaixados pela temporada seguinte ['GKS Bełchatów', 'Polonia Varsóvia']; marcados na tabela da Wikipédia ['GKS Bełchatów']
- 90minut: 240 de 240 jogos casados (data, hora e público); 0 datas do 90minut
- GKS Bełchatów x Jagiellonia Białystok (2013-05-30): hora 18:45 pelo football-data; o 90minut dá 18:50 e o ogol 18:00, três horas diferentes (PE-57 e PE-64)
- Legia Varsóvia x Śląsk Wrocław (2013-06-02): hora 16:00 pelo football-data e pelo ogol, que concordam; o 90minut dá 16:15 (PE-57)
- 90minut: autores dos gols em 223 de 223 jogos com gols (598 de 598 gols)

### 2013/14

- Legia Varsóvia x Jagiellonia Białystok (2014-03-02): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Zagłębie Lubin x Widzew Łódź (2014-05-31): DA no ogol; fica 0-3 pela matriz da Wikipédia
- nenhum critério calculado reproduz a ordem oficial (Grupo do título); o mais próximo (saldo) difere em 0 posições (ex.: [])
- nenhum critério calculado reproduz a ordem oficial (Grupo de rebaixamento); o mais próximo (confronto) difere em 0 posições (ex.: [])
- 90minut: 296 de 296 jogos casados (data, hora e público); 0 datas do 90minut
- Jagiellonia Białystok x Lech Poznań (2013-10-31): hora 20:30 pelo football-data e pelo ogol, que concordam; o 90minut dá 20:45 (PE-57)
- Jagiellonia Białystok x Śląsk Wrocław (2013-11-23): hora 18:00 pelo football-data e pelo ogol, que concordam; o 90minut dá 18:10 (PE-57)
- Wisła Cracóvia x Pogoń Szczecin (2013-12-16): hora 18:00 pelo football-data e pelo ogol, que concordam; o 90minut dá 18:15 (PE-57)
- 90minut: autores dos gols em 266 de 266 jogos com gols (780 de 786 gols)
- 90minut: 2 jogos decididos fora de campo, sem autores (o placar não é o de campo): Legia Varsóvia x Jagiellonia Białystok (2014-03-02, 0-3); Zagłębie Lubin x Widzew Łódź (2014-05-31, 0-3)
- artilheiro Marcin Robak (Pogoń Szczecin): 22 gols pela RSSSF; os autores do 90minut dão 21 (fica o número da RSSSF; falta uma 3ª fonte)

### 2014/15

- nenhum critério calculado reproduz a ordem oficial (Grupo do título); o mais próximo (confronto) difere em 0 posições (ex.: [])
- nenhum critério calculado reproduz a ordem oficial (Grupo de rebaixamento); o mais próximo (confronto) difere em 0 posições (ex.: [])
- 90minut: 296 de 296 jogos casados (data, hora e público); 0 datas do 90minut
- 90minut: autores dos gols em 276 de 276 jogos com gols (790 de 790 gols)

### 2015/16

- nenhum critério calculado reproduz a ordem oficial (Grupo do título); o mais próximo (confronto) difere em 0 posições (ex.: [])
- nenhum critério calculado reproduz a ordem oficial (Grupo de rebaixamento); o mais próximo (confronto) difere em 0 posições (ex.: [])
- 90minut: 296 de 296 jogos casados (data, hora e público); 0 datas do 90minut
- 90minut: autores dos gols em 269 de 269 jogos com gols (778 de 778 gols)

### 2016/17

- nenhum critério calculado reproduz a ordem oficial (Grupo do título); o mais próximo (saldo) difere em 2 posições (ex.: ['Jagiellonia Białystok', 'Lech Poznań'])
- nenhum critério calculado reproduz a ordem oficial (Grupo de rebaixamento); o mais próximo (confronto) difere em 2 posições (ex.: ['Arka Gdynia', 'Cracovia'])
- 90minut: 296 de 296 jogos casados (data, hora e público); 0 datas do 90minut
- 90minut: autores dos gols em 268 de 268 jogos com gols (812 de 812 gols)

### 2017/18

- Piast Gliwice x Górnik Zabrze (2018-03-03): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Lech Poznań x Legia Varsóvia (2018-05-20): DA no ogol; fica 0-3 pela matriz da Wikipédia
- nenhum critério calculado reproduz a ordem oficial (Grupo do título); o mais próximo (saldo) difere em 0 posições (ex.: [])
- nenhum critério calculado reproduz a ordem oficial (Grupo de rebaixamento); o mais próximo (confronto) difere em 1 posições (ex.: ['Sandecja Nowy Sącz'])
- 90minut: 296 de 296 jogos casados (data, hora e público); 0 datas do 90minut
- Jagiellonia Białystok x Wisła Płock (2018-04-07): hora 18:00 pelo football-data e pelo ogol, que concordam; o 90minut dá 18:10 (PE-57)
- Legia Varsóvia x Pogoń Szczecin (2018-04-07): hora 18:00 pelo football-data e pelo ogol, que concordam; o 90minut dá 18:15 (PE-57)
- 90minut: autores dos gols em 267 de 267 jogos com gols (775 de 781 gols)
- 90minut: 2 jogos decididos fora de campo, sem autores (o placar não é o de campo): Piast Gliwice x Górnik Zabrze (2018-03-03, 0-3); Lech Poznań x Legia Varsóvia (2018-05-20, 0-3)

### 2018/19

- nenhum critério calculado reproduz a ordem oficial (Grupo do título); o mais próximo (confronto) difere em 2 posições (ex.: ['Cracovia', 'Jagiellonia Białystok'])
- nenhum critério calculado reproduz a ordem oficial (Grupo de rebaixamento); o mais próximo (confronto) difere em 1 posições (ex.: ['Zagłębie Sosnowiec'])
- 90minut: 296 de 296 jogos casados (data, hora e público); 0 datas do 90minut
- 90minut: autores dos gols em 277 de 277 jogos com gols (823 de 823 gols)

### 2019/20

- nenhum critério calculado reproduz a ordem oficial (Grupo do título); o mais próximo (confronto) difere em 0 posições (ex.: [])
- nenhum critério calculado reproduz a ordem oficial (Grupo de rebaixamento); o mais próximo (confronto) difere em 5 posições (ex.: ['Górnik Zabrze', 'Raków Częstochowa'])
- 90minut: 296 de 296 jogos casados (data, hora e público); 0 datas do 90minut
- 90minut: autores dos gols em 274 de 274 jogos com gols (767 de 767 gols)

### 2020/21

- 90minut: 240 de 240 jogos casados (data, hora e público); 0 datas do 90minut
- 90minut: autores dos gols em 216 de 216 jogos com gols (589 de 589 gols)

### 2021/22

- 90minut: 306 de 306 jogos casados (data, hora e público); 0 datas do 90minut
- 90minut: autores dos gols em 287 de 287 jogos com gols (818 de 818 gols)

### 2022/23

- Piast Gliwice x Lechia Gdańsk (2023-05-27): fica 3-0 pela matriz da Wikipédia (igual ao football-data); o ogol dá 0-1, que fecha pior com as tabelas
- 90minut: 306 de 306 jogos casados (data, hora e público); 0 datas do 90minut
- Widzew Łódź x Jagiellonia Białystok (2023-02-03): hora 20:30 pelo football-data e pelo ogol, que concordam; o 90minut dá 21:00 (PE-57)
- 90minut: autores dos gols em 282 de 283 jogos com gols (755 de 758 gols)
- Piast Gliwice x Lechia Gdańsk (2023-05-27, 3-0): sem autores dos gols — os autores do 90minut somam 1-0 e o placar é 3-0 ("Marco Terrazzino 30"); nota do 90minut: "mecz przerwany w 80. minucie przy stanie 0-1 z powodu użycia środków pirotechnicznych"
- artilheiro Marc Gual (Jagiellonia Białystok): 16 gols pela RSSSF; os autores do 90minut dão 15 (fica o número da RSSSF; falta uma 3ª fonte)

### 2023/24

- 90minut: 306 de 306 jogos casados (data, hora e público); 0 datas do 90minut
- Korona Kielce x Warta Poznań (2023-10-06): hora 18:00 pelo football-data; o 90minut dá 18:50 e o ogol 18:45, três horas diferentes (PE-57 e PE-64)
- 90minut: autores dos gols em 281 de 281 jogos com gols (823 de 823 gols)

### 2024/25

- 90minut: 306 de 306 jogos casados (data, hora e público); 0 datas do 90minut
- 90minut: autores dos gols em 288 de 288 jogos com gols (843 de 843 gols)

### 2025/26

- Jagiellonia Białystok x Wisła Płock (2025-09-19): fica 1-2 pela matriz da Wikipédia (igual ao football-data); o ogol dá 1-0
- Wisła Płock x Jagiellonia Białystok (2026-03-21): fica 0-1 pela matriz da Wikipédia (igual ao football-data); o ogol dá 2-1
- 90minut: 306 de 306 jogos casados (data, hora e público); 0 datas do 90minut
- Arka Gdynia x Cracovia (2025-10-04): hora 20:15 pelo football-data e pelo ogol, que concordam; o 90minut dá 20:25 (PE-57)
- Motor Lublin x Wisła Płock (2025-11-08): hora 17:30 pelo football-data e pelo ogol, que concordam; o 90minut dá 17:40 (PE-57)
- 90minut: autores dos gols em 283 de 283 jogos com gols (837 de 837 gols)

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_pol.py`, pela linhagem do clube (o alvo do link da Wikipédia, seguindo os redirecionamentos). Mesmo clube: Wisła Cracóvia = Gwardia Kraków; Lech = KKS Poznań e Kolejarz; Ruch = Unia Chorzów; Legia = CWKS; Wisła Płock = Petrochemia e Orlen; GKS Tychy = Sokół; ROW Rybnik = Energetyk; Stomil = OKS Olsztyn; Termalica = LKS Nieciecza; Rymer Niedobczyce = Rymer Rybnik. Pelo link, a Wikipédia dá o PKS Szczecin de 1946-47 como o Pogoń Szczecin, o Motor Białystok de 1947 como o Jagiellonia, o Grochów de 1947 como o Gwardia Varsóvia e o RKU Sosnowiec como o Zagłębie Sosnowiec.
- Clubes de Lwów e Wilno com o país de hoje: Ucrânia (Lviv) e Lituânia (Vilnius). O Strzelec Wilno de 1922 (a RSSSF o chama de Śmigły, clube fundado em 1933 da fusão do Strzelec com outros).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Datas de 1921 a 1926, 1946 e 1947 e rodadas até 1962** (só a matriz de resultados, fora as fichas da Wikipédia e a final de 1952); de 1927 a 1962 as datas vêm do 90minut, menos os jogos que ele não tem ou com outro placar.
- **Os jogos do grupo final de 1926:** nenhuma fonte traz (a Wikipédia polonesa só cita a vitória decisiva do Pogoń sobre a Polonia, 2-0, sem o mando); fica a tabela publicada.
- **Autores dos gols antes de 1988/89 e de 1990/91 a 1993/94:** o 90minut não tem as fichas desses jogos (de 1927 a 1962 ele não tem os autores, POL1-004) e nenhuma fonte em lote cobre a Polônia (sem ESPN).
- **Cartões, estádio e árbitro:** nenhuma fonte em lote (o football-data não traz cartões da Polônia). A ficha de cada jogo no 90minut (mecz.php, desde 1988/89, menos 1990/91 a 1993/94) traz o árbitro e as escalações: fonte possível para depois (cerca de 9 mil fichas). Público só onde o 90minut tem.
- **Jogos de acesso e rebaixamento contra clubes da 2ª divisão:** ficam de fora.
