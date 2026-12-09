# Campeonato Húngaro (1ª divisão) — coleta de dados

Gerado por `python coleta/hun-1/importar.py`. Pacote em `data/coleta/hun-1/pacote/`.

**Edições:** 124, de 1901 a 2025/26: os 124 títulos que a federação (MLSZ) reconhece, como a lista da RSSSF (com os campeonatos da guerra de 1916/17 a 1918/19 e os de ano civil de 1945, 1950 a 1957 e 1963 a 1970). Ficam de fora 1914 e 1915 (não oficiais), 1944 e 1956 (abandonados) e 2026/27 (em andamento).

**Total:** 23938 jogos, 75637 gols, 115 clubes. Sem autores dos gols e cartões (a ESPN e o football-data não têm a liga). Sem datas antes de 2000/01 (o ogol só tem os jogos desde então).

**Fontes:**
- Wikipédia (en): matriz de resultados de cada temporada (base dos jogos até 1999/00 e em 2000/01 e 2001/02, cujas fases o ogol não separa), tabelas (ordem oficial, punições) e confrontos de colocação de 1970;
- ogol (zerozero): base dos jogos desde 2002/03, com data, hora e rodada; datas de 2000/01 e 2001/02; calendários em `data/cache/ogol-hun-1/`;
- RSSSF: tabelas de todas as temporadas (páginas por década, honghist1900 a honghist1980, e a de cada temporada desde 1992/93), a fase nacional da era amadora, lista de campeões e de artilheiros.

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Quando os jogos da matriz não fecham e as duas tabelas concordam entre si, a classificação final fica com os números publicados (observação na linha); um placar invertido na matriz só é corrigido quando, com isso, os dois clubes fecham com as duas tabelas. W.O. ("+:-" na matriz): 3-0 para o vencedor, sem gols nas tabelas (`awd`). Pontos 2-1-0; 3-1-0 em 1988/89 (com o empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor), em 1989/90 e desde 1994/95. Rebaixado = clube que não está na 1ª divisão na temporada seguinte. Era amadora (1901 a 1925/26): a liga de Budapeste; a fase nacional contra os campeões do interior (1908/09, 1922/23 a 1925/26, pela RSSSF, sem data e sem mando) entra depois, fora da tabela.

**Desempate:** o critério calculado que reproduz a ordem oficial (média de gols em 62 tabelas, saldo em 59, confronto direto em 12).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1901 | 5 | 20 | 104 | 0 | 2 / 0 | BTC | — |
| 1902 | 5 | 20 | 79 | 0 | 1 / 1 | BTC | — |
| 1903 | 8 | 56 | 235 | 0 | 2 / 0 | Ferencváros | — |
| 1904 | 9 | 72 | 231 | 0 | 2 / 0 | MTK | — |
| 1905 | 9 | 71 | 304 | 0 | 0 / 1 | Ferencváros | — |
| 1906/07 | 8 | 56 | 324 | 0 | 2 / 0 | Ferencváros | — |
| 1907/08 | 9 | 72 | 359 | 0 | 2 / 0 | MTK | — |
| 1908/09 | 10 | 73 | 308 | 0 | 2 / 0 | Ferencváros | — |
| 1909/10 | 9 | 72 | 276 | 0 | 2 / 0 | Ferencváros | — |
| 1910/11 | 10 | 90 | 341 | 0 | 0 / 2 | Ferencváros | 33 FC -2 pontos |
| 1911/12 | 10 | 90 | 330 | 0 | 2 / 0 | Ferencváros | — |
| 1912/13 | 10 | 90 | 356 | 0 | 2 / 0 | Ferencváros | — |
| 1913/14 | 10 | 90 | 331 | 0 | 2 / 0 | MTK | — |
| 1916/17 | 12 | 132 | 492 | 0 | 0 / 2 | MTK | — |
| 1917/18 | 12 | 132 | 491 | 0 | 2 / 0 | MTK | — |
| 1918/19 | 12 | 129 | 416 | 0 | 0 / 2 | MTK | — |
| 1919/20 | 15 | 210 | 533 | 0 | 2 / 0 | MTK | — |
| 1920/21 | 13 | 156 | 385 | 0 | 2 / 0 | MTK | — |
| 1921/22 | 12 | 132 | 327 | 0 | 2 / 0 | MTK | — |
| 1922/23 | 13 | 133 | 349 | 0 | 2 / 0 | MTK | — |
| 1923/24 | 13 | 134 | 322 | 0 | 2 / 0 | MTK | — |
| 1924/25 | 18 | 141 | 376 | 0 | 1 / 1 | MTK | — |
| 1925/26 | 18 | 138 | 507 | 0 | 2 / 0 | Ferencváros | — |
| 1926/27 | 10 | 90 | 315 | 0 | 2 / 0 | Ferencváros | — |
| 1927/28 | 12 | 132 | 521 | 0 | 2 / 0 | Ferencváros | — |
| 1928/29 | 12 | 132 | 506 | 0 | 2 / 0 | MTK | — |
| 1929/30 | 12 | 132 | 487 | 0 | 2 / 0 | Újpest | — |
| 1930/31 | 12 | 132 | 535 | 0 | 2 / 0 | Újpest | — |
| 1931/32 | 12 | 132 | 526 | 0 | 2 / 0 | Ferencváros | — |
| 1932/33 | 12 | 132 | 558 | 0 | 0 / 2 | Újpest | — |
| 1933/34 | 12 | 132 | 567 | 0 | 2 / 0 | Ferencváros | — |
| 1934/35 | 12 | 132 | 523 | 0 | 2 / 0 | Újpest | — |
| 1935/36 | 14 | 182 | 808 | 0 | 1 / 1 | MTK | Miskolci AK -2 pontos |
| 1936/37 | 14 | 182 | 805 | 0 | 0 / 2 | MTK | — |
| 1937/38 | 14 | 182 | 797 | 0 | 2 / 0 | Ferencváros | — |
| 1938/39 | 14 | 182 | 831 | 0 | 0 / 2 | Újpest | — |
| 1939/40 | 14 | 182 | 712 | 0 | 2 / 0 | Ferencváros | — |
| 1940/41 | 14 | 182 | 812 | 0 | 2 / 0 | Ferencváros | — |
| 1941/42 | 16 | 240 | 1140 | 0 | 2 / 0 | Csepel | — |
| 1942/43 | 16 | 240 | 1057 | 0 | 0 / 2 | Csepel | — |
| 1943/44 | 16 | 240 | 987 | 0 | 0 / 2 | Nagyváradi AC | — |
| 1945 | 12 | 132 | 732 | 0 | 2 / 0 | Újpest | — |
| 1945/46 | 29 | 464 | 2206 | 0 | 2 / 3 | Újpest | — |
| 1946/47 | 16 | 240 | 944 | 0 | 2 / 0 | Újpest | — |
| 1947/48 | 17 | 272 | 916 | 0 | 0 / 2 | Csepel | — |
| 1948/49 | 16 | 240 | 1020 | 0 | 2 / 0 | Ferencváros | — |
| 1949/50 | 16 | 240 | 945 | 0 | 2 / 0 | Honvéd | — |
| 1950 | 16 | 120 | 479 | 0 | 1 / 1 | Honvéd | — |
| 1951 | 14 | 182 | 640 | 0 | 2 / 0 | MTK | — |
| 1952 | 14 | 182 | 677 | 0 | 0 / 2 | Honvéd | — |
| 1953 | 14 | 182 | 629 | 0 | 2 / 0 | MTK | — |
| 1954 | 14 | 182 | 669 | 0 | 2 / 0 | Honvéd | — |
| 1955 | 14 | 182 | 640 | 0 | 2 / 0 | Honvéd | — |
| 1957 | 12 | 66 | 227 | 0 | 2 / 0 | Vasas | — |
| 1957/58 | 14 | 182 | 516 | 0 | 2 / 0 | MTK | — |
| 1958/59 | 14 | 182 | 476 | 0 | 2 / 0 | Csepel | Haladás -2 pontos |
| 1959/60 | 14 | 182 | 528 | 0 | 1 / 1 | Újpest | — |
| 1960/61 | 14 | 182 | 571 | 0 | 1 / 1 | Vasas | — |
| 1961/62 | 14 | 182 | 551 | 0 | 2 / 0 | Vasas | — |
| 1962/63 | 14 | 182 | 504 | 0 | 2 / 0 | Ferencváros | — |
| 1963 | 14 | 91 | 255 | 0 | 1 / 1 | Győri ETO | — |
| 1964 | 14 | 182 | 527 | 0 | 2 / 0 | Ferencváros | — |
| 1965 | 14 | 182 | 504 | 0 | 1 / 1 | Vasas | — |
| 1966 | 14 | 182 | 547 | 0 | 2 / 0 | Vasas | — |
| 1967 | 16 | 240 | 775 | 0 | 0 / 2 | Ferencváros | — |
| 1968 | 16 | 240 | 690 | 0 | 2 / 0 | Ferencváros | — |
| 1969 | 16 | 240 | 670 | 0 | 2 / 0 | Újpest | — |
| 1970 | 16 | 128 | 344 | 0 | 1 / 2 | Újpest | — |
| 1970/71 | 16 | 240 | 656 | 0 | 2 / 0 | Újpest | Újpest +8 pontos; Ferencváros +8 pontos; Vasas +6 pontos; Honvéd +7 pontos; MTK +7 pontos; Csepel +6 pontos; Salgótarján +2 pontos; Tatabánya +4 pontos; Győri ETO +1 pontos; Videoton +3 pontos; Pécsi MFC +5 pontos; Diósgyőr +5 pontos; Haladás +3 pontos; Komló +2 pontos; Dunaújváros FC +4 pontos; Szegedi EAC +1 pontos |
| 1971/72 | 16 | 238 | 666 | 0 | 0 / 2 | Újpest | Ferencváros -2 pontos; MTK -2 pontos; Vörös Meteor -2 pontos |
| 1972/73 | 16 | 240 | 670 | 0 | 0 / 2 | Újpest | — |
| 1973/74 | 16 | 240 | 608 | 0 | 2 / 0 | Újpest | — |
| 1974/75 | 15 | 210 | 551 | 0 | 2 / 0 | Újpest | — |
| 1975/76 | 16 | 240 | 724 | 0 | 1 / 1 | Ferencváros | — |
| 1976/77 | 18 | 306 | 963 | 0 | 2 / 0 | Vasas | — |
| 1977/78 | 18 | 306 | 920 | 0 | 2 / 0 | Újpest | — |
| 1978/79 | 18 | 306 | 883 | 0 | 2 / 0 | Újpest | — |
| 1979/80 | 18 | 306 | 965 | 0 | 2 / 0 | Honvéd | — |
| 1980/81 | 18 | 306 | 821 | 0 | 2 / 0 | Ferencváros | — |
| 1981/82 | 18 | 306 | 904 | 0 | 2 / 0 | Győri ETO | — |
| 1982/83 | 16 | 240 | 751 | 0 | 2 / 0 | Győri ETO | — |
| 1983/84 | 16 | 238 | 669 | 0 | 0 / 2 | Honvéd | — |
| 1984/85 | 16 | 240 | 639 | 0 | 2 / 0 | Honvéd | — |
| 1985/86 | 16 | 240 | 607 | 0 | 0 / 2 | Honvéd | — |
| 1986/87 | 16 | 240 | 585 | 0 | 2 / 0 | MTK | — |
| 1987/88 | 16 | 240 | 621 | 0 | 2 / 0 | Honvéd | — |
| 1988/89 | 16 | 240 | 605 | 0 | 0 / 1 | Honvéd | — |
| 1989/90 | 16 | 240 | 520 | 0 | 1 / 0 | Újpest | — |
| 1990/91 | 16 | 240 | 545 | 0 | 1 / 0 | Honvéd | — |
| 1991/92 | 16 | 240 | 596 | 0 | 0 / 1 | Ferencváros | — |
| 1992/93 | 16 | 240 | 595 | 0 | 0 / 2 | Honvéd | — |
| 1993/94 | 16 | 240 | 658 | 0 | 0 / 2 | Vác | — |
| 1994/95 | 16 | 240 | 683 | 0 | 1 / 1 | Ferencváros | Győri ETO -3 pontos |
| 1995/96 | 16 | 240 | 678 | 0 | 1 / 1 | Ferencváros | Pécsi MFC -3 pontos |
| 1996/97 | 18 | 306 | 843 | 0 | 0 / 2 | MTK | — |
| 1997/98 | 18 | 306 | 850 | 0 | 1 / 0 | Újpest | — |
| 1998/99 | 18 | 306 | 859 | 0 | 1 / 1 | MTK | — |
| 1999/00 | 18 | 291 | 778 | 0 | 0 / 1 | Dunaújváros FC | — |
| 2000/01 | 16 | 244 | 750 | 0 | 3 / 0 | Ferencváros | Ferencváros +4 pontos; Dunaújváros FC +5 pontos; Vasas +4 pontos; Újpest +5 pontos; Győri ETO +2 pontos; MTK +6 pontos; Honvéd +1 pontos; Videoton +2 pontos; Sopron +3 pontos; Zalaegerszeg +1 pontos; Debrecen +3 pontos; Tatabánya +6 pontos |
| 2001/02 | 12 | 213 | 645 | 0 | 2 / 0 | Zalaegerszeg | Dunaújváros FC -6 pontos |
| 2002/03 | 12 | 162 | 486 | 0 | 2 / 0 | MTK | — |
| 2003/04 | 12 | 162 | 400 | 0 | 2 / 0 | Ferencváros | — |
| 2004/05 | 16 | 240 | 681 | 0 | 2 / 0 | Debrecen | MTK -1 pontos; Videoton -3 pontos; Békéscsaba -15 pontos |
| 2005/06 | 16 | 240 | 707 | 0 | 2 / 0 | Debrecen | — |
| 2006/07 | 16 | 240 | 677 | 0 | 2 / 0 | Debrecen | Újpest -3 pontos |
| 2007/08 | 16 | 240 | 740 | 0 | 2 / 0 | MTK | Sopron -11 pontos |
| 2008/09 | 16 | 240 | 710 | 0 | 2 / 0 | Debrecen | — |
| 2009/10 | 16 | 240 | 707 | 0 | 2 / 0 | Debrecen | — |
| 2010/11 | 16 | 240 | 690 | 0 | 1 / 1 | Videoton | — |
| 2011/12 | 16 | 240 | 648 | 0 | 1 / 1 | Debrecen | Vasas -2 pontos |
| 2012/13 | 16 | 240 | 639 | 0 | 2 / 0 | Győri ETO | — |
| 2013/14 | 16 | 240 | 662 | 0 | 2 / 0 | Debrecen | — |
| 2014/15 | 16 | 240 | 586 | 0 | 2 / 0 | Videoton | Dunaújváros PASE -1 pontos |
| 2015/16 | 12 | 198 | 483 | 0 | 2 / 0 | Ferencváros | — |
| 2016/17 | 12 | 198 | 521 | 0 | 2 / 0 | Honvéd | — |
| 2017/18 | 12 | 198 | 553 | 0 | 2 / 0 | Videoton | — |
| 2018/19 | 12 | 198 | 512 | 0 | 2 / 0 | Ferencváros | — |
| 2019/20 | 12 | 198 | 543 | 0 | 2 / 0 | Ferencváros | — |
| 2020/21 | 12 | 198 | 597 | 0 | 2 / 0 | Ferencváros | — |
| 2021/22 | 12 | 198 | 562 | 0 | 2 / 0 | Ferencváros | — |
| 2022/23 | 12 | 198 | 530 | 0 | 2 / 0 | Ferencváros | — |
| 2023/24 | 12 | 198 | 603 | 0 | 0 / 2 | Ferencváros | — |
| 2024/25 | 12 | 198 | 553 | 0 | 2 / 0 | Ferencváros | — |
| 2025/26 | 12 | 198 | 594 | 0 | 2 / 0 | Győri ETO | — |

## Conferência e ocorrências, temporada a temporada

### 1901

- artilheiro com o clube sem cadastro na lista da RSSSF: Miltiades Manno (Budapesti FC)

### 1902

- tabela da Wikipédia x jogos — MÚE tabela [8, 1, 1, 6, 7, 8, 3] jogos [8, 1, 1, 6, 7, 5, 3] (a tabela da RSSSF fecha com os jogos)
- artilheiro com o clube sem cadastro na lista da RSSSF: Miltiades Manno (Budapesti FC)

### 1903

- sem ocorrências

### 1904

- sem ocorrências

### 1905

- tabela da Wikipédia x jogos — 33 FC tabela [16, 5, 2, 9, 15, 42, 12] jogos [16, 4, 2, 10, 15, 42, 10]
- tabela da Wikipédia x jogos — MAFC tabela [16, 1, 0, 15, 6, 70, 2] jogos [16, 2, 0, 14, 6, 70, 4]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- rebaixados (MAFC, MÚE, Postás) diferentes da marca da Wikipédia (MAFC, MÚE)

### 1906/07

- sem ocorrências

### 1907/08

- sem ocorrências

### 1908/09

- sem ocorrências

### 1909/10

- sem ocorrências

### 1910/11

- tabela da Wikipédia x jogos — BTC tabela [18, 7, 4, 7, 29, 33, 18] jogos [18, 7, 4, 7, 28, 33, 18]
- tabela da Wikipédia x jogos — Magyar AC tabela [18, 8, 1, 9, 32, 35, 17] jogos [18, 8, 1, 9, 32, 34, 17]
- tabela da Wikipédia x jogos — 33 FC tabela [18, 4, 5, 9, 18, 37, 11] jogos [18, 2, 4, 12, 23, 51, 6]
- tabela da Wikipédia x jogos — Újpest tabela [18, 2, 4, 12, 23, 51, 8] jogos [18, 4, 5, 9, 18, 37, 13]
- tabela da RSSSF x jogos — BTC tabela [18, 7, 4, 7, 29, 33, 18] jogos [18, 7, 4, 7, 28, 33, 18]
- tabela da RSSSF x jogos — Magyar AC tabela [18, 8, 1, 9, 32, 35, 17] jogos [18, 8, 1, 9, 32, 34, 17]
- tabela da RSSSF x jogos — 33 FC tabela [18, 4, 5, 9, 18, 37, 11] jogos [18, 2, 4, 12, 23, 51, 6]
- tabela da RSSSF x jogos — Újpest tabela [18, 2, 4, 12, 23, 51, 8] jogos [18, 4, 5, 9, 18, 37, 13]
- os jogos da matriz não fecham com as tabelas publicadas em 4 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 3 posições (ex.: ['Nemzeti SC', '33 FC'])

### 1911/12

- Terézvárosi TC x III. Kerületi TVE: fica 0-1; a matriz da Wikipédia dá 1-0 (invertido), que não fecha com as tabelas

### 1912/13

- sem ocorrências

### 1913/14

- sem ocorrências

### 1916/17

- tabela da Wikipédia x jogos — BAK tabela [22, 8, 2, 12, 31, 52, 18] jogos [22, 7, 4, 11, 47, 53, 18]
- tabela da Wikipédia x jogos — Magyar AC tabela [22, 7, 4, 11, 47, 53, 18] jogos [22, 8, 2, 12, 31, 52, 18]
- tabela da RSSSF x jogos — BAK tabela [22, 8, 2, 12, 31, 52, 18] jogos [22, 7, 4, 11, 47, 53, 18]
- tabela da RSSSF x jogos — Magyar AC tabela [22, 7, 4, 11, 47, 53, 18] jogos [22, 8, 2, 12, 31, 52, 18]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1917/18

- sem ocorrências

### 1918/19

- tabela da Wikipédia x jogos — BAK tabela [22, 3, 7, 12, 21, 41, 13] jogos [21, 4, 5, 12, 21, 41, 13]
- tabela da RSSSF x jogos — BAK tabela [21, 3, 7, 12, 21, 41, 13] jogos [21, 4, 5, 12, 21, 41, 13]

### 1919/20

- sem ocorrências

### 1920/21

- sem ocorrências

### 1921/22

- sem ocorrências

### 1922/23

- sem ocorrências

### 1923/24

- sem ocorrências

### 1924/25

- tabela da RSSSF x jogos — BTC tabela [22, 3, 6, 13, 13, 26, 12] jogos [22, 3, 6, 13, 13, 36, 12] (a tabela da Wikipédia fecha com os jogos)

### 1925/26

- sem ocorrências

### 1926/27

- sem ocorrências

### 1927/28

- sem ocorrências

### 1928/29

- sem ocorrências

### 1929/30

- sem ocorrências

### 1930/31

- sem ocorrências

### 1931/32

- sem ocorrências

### 1932/33

- tabela da Wikipédia x jogos — Honvéd tabela [22, 6, 7, 9, 40, 55, 19] jogos [22, 7, 6, 9, 40, 54, 20]
- tabela da Wikipédia x jogos — Szegedi AK tabela [22, 7, 5, 10, 32, 47, 19] jogos [22, 7, 4, 11, 31, 47, 18]
- tabela da RSSSF x jogos — Honvéd tabela [22, 6, 7, 9, 40, 55, 19] jogos [22, 7, 6, 9, 40, 54, 20]
- tabela da RSSSF x jogos — Szegedi AK tabela [22, 7, 5, 10, 32, 47, 19] jogos [22, 7, 4, 11, 31, 47, 18]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1933/34

- sem ocorrências

### 1934/35

- sem ocorrências

### 1935/36

- tabela da RSSSF x jogos — Honvéd tabela [26, 12, 5, 6, 60, 56, 29] jogos [26, 12, 5, 9, 60, 56, 29] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Bocskai tabela [26, 9, 6, 9, 55, 51, 24] jogos [26, 9, 6, 11, 55, 51, 24] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Szegedi AK tabela [26, 9, 5, 11, 35, 52, 23] jogos [26, 9, 5, 12, 35, 52, 23] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — III. Kerületi TVE tabela [26, 10, 3, 12, 38, 57, 23] jogos [26, 10, 3, 13, 38, 57, 23] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Törekvés tabela [26, 6, 3, 13, 40, 86, 15] jogos [26, 6, 3, 17, 40, 86, 15] (a tabela da Wikipédia fecha com os jogos)

### 1936/37

- tabela da Wikipédia x jogos — MTK tabela [26, 20, 3, 3, 95, 34, 43] jogos [26, 19, 4, 3, 85, 34, 42]
- tabela da Wikipédia x jogos — Soroksár tabela [26, 0, 2, 24, 14, 51, 2] jogos [26, 0, 3, 23, 14, 41, 3]
- tabela da RSSSF x jogos — MTK tabela [22, 20, 3, 3, 95, 34, 43] jogos [26, 19, 4, 3, 85, 34, 42]
- tabela da RSSSF x jogos — Ferencváros tabela [22, 20, 2, 4, 102, 32, 42] jogos [26, 20, 2, 4, 102, 32, 42] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Újpest tabela [22, 17, 3, 6, 101, 39, 37] jogos [26, 17, 3, 6, 101, 39, 37] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Phöbus tabela [22, 17, 2, 7, 54, 31, 36] jogos [26, 17, 2, 7, 54, 31, 36] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Soroksár tabela [26, 0, 2, 24, 14, 51, 2] jogos [26, 0, 3, 23, 14, 41, 3]
- os jogos da matriz não fecham com as tabelas publicadas em 1 clubes: a classificação final fica com os números publicados (observação na linha)

### 1937/38

- sem ocorrências

### 1938/39

- tabela da Wikipédia x jogos — MTK tabela [26, 18, 5, 3, 74, 32, 41] jogos [26, 18, 5, 3, 74, 33, 41]
- tabela da Wikipédia x jogos — Bocskai tabela [26, 4, 5, 17, 33, 80, 13] jogos [26, 4, 5, 17, 34, 80, 13]
- tabela da RSSSF x jogos — MTK tabela [26, 18, 5, 3, 74, 32, 41] jogos [26, 18, 5, 3, 74, 33, 41]
- tabela da RSSSF x jogos — Bocskai tabela [26, 4, 5, 17, 33, 80, 13] jogos [26, 4, 5, 17, 34, 80, 13]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- rebaixados (Phöbus, Salgótarján, Zuglói SE) diferentes da marca da Wikipédia (Salgótarján, Zuglói SE)

### 1939/40

- sem ocorrências

### 1940/41

- sem ocorrências

### 1941/42

- sem ocorrências

### 1942/43

- Újpest x Csepel: fica 0-4; a matriz da Wikipédia dá 4-0 (invertido), que não fecha com as tabelas
- tabela da Wikipédia x jogos — Elektromos tabela [30, 10, 5, 15, 63, 54, 25] jogos [30, 10, 5, 15, 63, 52, 25]
- tabela da Wikipédia x jogos — Szegedi AK tabela [30, 8, 3, 19, 60, 115, 19] jogos [30, 8, 3, 19, 58, 115, 19]
- tabela da RSSSF x jogos — Elektromos tabela [30, 10, 5, 15, 63, 54, 25] jogos [30, 10, 5, 15, 63, 52, 25]
- tabela da RSSSF x jogos — Szegedi AK tabela [30, 8, 3, 19, 60, 115, 19] jogos [30, 8, 3, 19, 58, 115, 19]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1943/44

- tabela da Wikipédia x jogos — Honvéd tabela [30, 11, 6, 13, 66, 64, 28] jogos [30, 11, 5, 14, 64, 64, 27]
- tabela da Wikipédia x jogos — Vasas tabela [30, 8, 11, 11, 54, 61, 27] jogos [30, 9, 10, 11, 54, 59, 28]
- tabela da RSSSF x jogos — Honvéd tabela [30, 11, 6, 13, 66, 64, 28] jogos [30, 11, 5, 14, 64, 64, 27]
- tabela da RSSSF x jogos — Vasas tabela [30, 8, 11, 11, 54, 61, 27] jogos [30, 9, 10, 11, 54, 59, 28]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 2 posições (ex.: ['Honvéd', 'Vasas'])

### 1945

- sem ocorrências

### 1945/46

- tabela (Grupo Leste) da Wikipédia x jogos — Salgótarján tabela [26, 9, 5, 12, 56, 61, 23] jogos [26, 9, 5, 12, 56, 64, 23] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Újpest tabela [18, 14, 3, 1, 71, 23, 31] jogos [10, 6, 3, 1, 37, 13, 15]
- tabela da Wikipédia x jogos — Vasas tabela [18, 11, 2, 5, 41, 37, 24] jogos [10, 8, 0, 2, 24, 14, 16]
- tabela da Wikipédia x jogos — Csepel tabela [18, 9, 2, 7, 60, 59, 20] jogos [10, 4, 0, 6, 36, 45, 8]
- tabela da Wikipédia x jogos — Szegedi AK tabela [18, 8, 1, 9, 47, 47, 17] jogos [10, 5, 1, 4, 29, 27, 11]
- tabela da Wikipédia x jogos — Ferencváros tabela [18, 6, 4, 8, 39, 41, 16] jogos [10, 2, 3, 5, 19, 24, 7]
- tabela da Wikipédia x jogos — MTK tabela [18, 6, 3, 9, 45, 46, 15] jogos [10, 5, 1, 4, 31, 25, 11]
- tabela da Wikipédia x jogos — Debrecen tabela [18, 7, 1, 10, 39, 55, 15] jogos [10, 6, 0, 4, 27, 32, 12]
- tabela da Wikipédia x jogos — Szentlőrinci AC tabela [18, 6, 3, 9, 50, 75, 15] jogos [10, 3, 1, 6, 24, 44, 7]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 9 posições (ex.: ['Újpest', 'Vasas'])
- 50 jogos para 10 clubes (esperados 90)
- tabela da Wikipédia x jogos — Soroksár tabela [18, 10, 2, 6, 42, 29, 22] jogos [10, 4, 3, 3, 18, 14, 11]
- tabela da Wikipédia x jogos — Dorog tabela [18, 8, 5, 5, 36, 38, 21] jogos [10, 4, 3, 3, 15, 14, 11]
- tabela da Wikipédia x jogos — Szolnoki MÁV tabela [18, 6, 8, 4, 34, 27, 20] jogos [10, 5, 4, 1, 17, 9, 14]
- tabela da Wikipédia x jogos — Győri ETO tabela [18, 9, 2, 7, 32, 27, 20] jogos [10, 5, 2, 3, 10, 10, 12]
- tabela da Wikipédia x jogos — PVSK tabela [18, 8, 4, 6, 41, 41, 20] jogos [10, 5, 2, 3, 23, 24, 12]
- tabela da Wikipédia x jogos — Zuglói SE tabela [18, 7, 5, 6, 40, 39, 19] jogos [10, 5, 2, 3, 20, 18, 12]
- tabela da Wikipédia x jogos — Salgótarján tabela [18, 7, 4, 7, 41, 36, 18] jogos [10, 3, 2, 5, 19, 20, 8]
- tabela da Wikipédia x jogos — Diósgyőr tabela [18, 6, 6, 6, 26, 33, 18] jogos [10, 3, 3, 4, 11, 15, 9]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 9 posições (ex.: ['Soroksár', 'Dorog'])
- 50 jogos para 10 clubes (esperados 90)

### 1946/47

- rebaixados (Dorog, Perecesi TK, Soroksár, Testvériség) diferentes da marca da Wikipédia (Perecesi TK, Testvériség)

### 1947/48

- tabela da Wikipédia x jogos — Elektromos tabela [32, 7, 8, 17, 30, 61, 22] jogos [32, 8, 7, 17, 30, 60, 23]
- tabela da Wikipédia x jogos — Debrecen tabela [32, 8, 3, 21, 37, 76, 19] jogos [32, 8, 2, 22, 36, 76, 18]
- tabela da RSSSF x jogos — Elektromos tabela [32, 7, 8, 17, 30, 61, 22] jogos [32, 8, 7, 17, 30, 60, 23]
- tabela da RSSSF x jogos — Debrecen tabela [32, 8, 3, 21, 37, 76, 19] jogos [32, 8, 2, 22, 36, 76, 18]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1948/49

- sem ocorrências

### 1949/50

- sem ocorrências

### 1950

- tabela da RSSSF x jogos — MTK tabela [15, 11, 3, 2, 54, 25, 24] jogos [15, 11, 2, 2, 54, 25, 24] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Újpest tabela [15, 9, 2, 3, 37, 23, 21] jogos [15, 9, 3, 3, 37, 23, 21] (a tabela da Wikipédia fecha com os jogos)

### 1951

- sem ocorrências

### 1952

- tabela da Wikipédia x jogos — Vasas tabela [26, 13, 7, 6, 54, 40, 33] jogos [26, 13, 7, 6, 54, 39, 33]
- tabela da Wikipédia x jogos — Szegedi Honvéd tabela [26, 7, 5, 14, 37, 52, 19] jogos [26, 7, 5, 14, 36, 52, 19]
- tabela da RSSSF x jogos — Vasas tabela [26, 13, 7, 6, 54, 40, 33] jogos [26, 13, 7, 6, 54, 39, 33]
- tabela da RSSSF x jogos — Szegedi Honvéd tabela [26, 7, 5, 14, 37, 52, 19] jogos [26, 7, 5, 14, 36, 52, 19]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1953

- sem ocorrências

### 1954

- sem ocorrências

### 1955

- sem ocorrências

### 1957

- sem ocorrências

### 1957/58

- sem ocorrências

### 1958/59

- sem ocorrências

### 1959/60

- tabela da RSSSF x jogos — Ferencváros tabela [26, 14, 4, 5, 56, 31, 35] jogos [26, 14, 7, 5, 56, 31, 35] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Vasas tabela [26, 12, 7, 6, 44, 29, 32] jogos [26, 12, 8, 6, 44, 29, 32] (a tabela da Wikipédia fecha com os jogos)

### 1960/61

- tabela da RSSSF x jogos — MTK tabela [26, 13, 4, 7, 53, 42, 32] jogos [26, 13, 6, 7, 53, 42, 32] (a tabela da Wikipédia fecha com os jogos)

### 1961/62

- sem ocorrências

### 1962/63

- sem ocorrências

### 1963

- tabela da Wikipédia x jogos — Ferencváros tabela [13, 7, 3, 3, 15, 9, 17] jogos [13, 7, 3, 3, 33, 18, 17] (a tabela da RSSSF fecha com os jogos)

### 1964

- sem ocorrências

### 1965

- tabela da RSSSF x jogos — Újpest tabela [26, 14, 7, 7, 52, 30, 33] jogos [26, 14, 5, 7, 52, 30, 33] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Honvéd tabela [26, 12, 6, 7, 47, 30, 31] jogos [26, 12, 7, 7, 47, 30, 31] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Győri ETO tabela [26, 12, 9, 8, 41, 30, 30] jogos [26, 12, 6, 8, 41, 30, 30] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Tatabánya tabela [26, 9, 6, 8, 30, 32, 27] jogos [26, 9, 9, 8, 30, 32, 27] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Ózd tabela [26, 9, 9, 13, 29, 57, 22] jogos [26, 9, 4, 13, 29, 57, 22] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Dorog tabela [26, 6, 6, 11, 26, 40, 21] jogos [26, 6, 9, 11, 26, 40, 21] (a tabela da Wikipédia fecha com os jogos)

### 1966

- sem ocorrências

### 1967

- tabela da Wikipédia x jogos — Diósgyőr tabela [30, 10, 8, 12, 48, 54, 28] jogos [30, 9, 9, 12, 48, 55, 27]
- tabela da Wikipédia x jogos — Salgótarján tabela [30, 9, 7, 14, 39, 58, 25] jogos [30, 9, 8, 13, 40, 58, 26]
- tabela da RSSSF x jogos — Diósgyőr tabela [30, 10, 8, 12, 48, 54, 28] jogos [30, 9, 9, 12, 48, 55, 27]
- tabela da RSSSF x jogos — Salgótarján tabela [30, 9, 7, 14, 39, 58, 25] jogos [30, 9, 8, 13, 40, 58, 26]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 7 posições (ex.: ['Diósgyőr', 'Csepel'])

### 1968

- sem ocorrências

### 1969

- sem ocorrências

### 1970

- tabela (Grupo A) da Wikipédia x jogos — Diósgyőr tabela [14, 7, 4, 3, 16, 13, 18] jogos [14, 6, 4, 4, 17, 15, 16]
- tabela (Grupo A) da Wikipédia x jogos — Tatabánya tabela [14, 4, 4, 6, 15, 17, 12] jogos [14, 5, 4, 5, 14, 15, 14]
- tabela (Grupo A) da RSSSF x jogos — Diósgyőr tabela [14, 7, 4, 3, 16, 13, 18] jogos [14, 6, 4, 4, 17, 15, 16]
- tabela (Grupo A) da RSSSF x jogos — Tatabánya tabela [14, 4, 4, 6, 15, 17, 12] jogos [14, 5, 4, 5, 14, 15, 14]

### 1970/71

- sem ocorrências

### 1971/72

- tabela da Wikipédia x jogos — Ferencváros tabela [30, 14, 8, 8, 59, 36, 34] jogos [29, 14, 8, 7, 59, 36, 34]
- tabela da Wikipédia x jogos — MTK tabela [30, 8, 8, 14, 37, 41, 22] jogos [29, 8, 8, 13, 37, 41, 22]
- tabela da Wikipédia x jogos — Vörös Meteor tabela [30, 5, 13, 12, 26, 35, 21] jogos [28, 5, 13, 10, 26, 35, 21]
- tabela da RSSSF x jogos — Ferencváros tabela [30, 14, 8, 8, 59, 36, 36] jogos [29, 14, 8, 7, 59, 36, 34]
- tabela da RSSSF x jogos — MTK tabela [30, 8, 8, 14, 37, 41, 22] jogos [29, 8, 8, 13, 37, 41, 22]
- tabela da RSSSF x jogos — Vörös Meteor tabela [30, 5, 13, 12, 26, 35, 21] jogos [28, 5, 13, 10, 26, 35, 21]
- os jogos da matriz não fecham com as tabelas publicadas em 3 clubes: a classificação final fica com os números publicados (observação na linha)
- 238 jogos para 16 clubes (esperados 240)

### 1972/73

- tabela da Wikipédia x jogos — Salgótarján tabela [30, 9, 7, 14, 40, 50, 25] jogos [30, 10, 6, 14, 42, 50, 26]
- tabela da Wikipédia x jogos — Pécsi MFC tabela [30, 7, 11, 12, 27, 41, 25] jogos [30, 7, 10, 13, 27, 43, 24]
- tabela da RSSSF x jogos — Salgótarján tabela [30, 9, 7, 14, 40, 50, 25] jogos [30, 10, 6, 14, 42, 50, 26]
- tabela da RSSSF x jogos — Pécsi MFC tabela [30, 7, 11, 12, 27, 41, 25] jogos [30, 7, 10, 13, 27, 43, 24]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1973/74

- rebaixados (Dorog, Szegedi EAC, Vörös Meteor) diferentes da marca da Wikipédia (Dorog, Szegedi EAC)

### 1974/75

- sem ocorrências

### 1975/76

- tabela da RSSSF x jogos — Haladás tabela [30, 11, 7, 11, 36, 43, 29] jogos [30, 11, 7, 12, 36, 43, 29] (a tabela da Wikipédia fecha com os jogos)

### 1976/77

- rebaixados (Dorog, Salgótarján, Szegedi EOL) diferentes da marca da Wikipédia (Dorog, Salgótarján)

### 1977/78

- sem ocorrências

### 1978/79

- sem ocorrências

### 1979/80

- sem ocorrências

### 1980/81

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Pécsi MFC', 'Győri ETO'])

### 1981/82

- sem ocorrências

### 1982/83

- artilheiro com o clube sem cadastro na lista da RSSSF: Lajos Dobány (Pécsi MSC / Haladás VSE)

### 1983/84

- tabela da Wikipédia x jogos — Honvéd tabela [30, 19, 6, 5, 63, 24, 44] jogos [29, 19, 6, 4, 63, 24, 44]
- tabela da Wikipédia x jogos — Volán tabela [30, 7, 10, 13, 42, 54, 24] jogos [29, 7, 10, 12, 42, 54, 24]
- tabela da Wikipédia x jogos — Nyíregyháza tabela [30, 7, 8, 15, 28, 47, 22] jogos [29, 7, 8, 14, 28, 47, 22]
- tabela da Wikipédia x jogos — Diósgyőr tabela [30, 2, 9, 19, 25, 53, 13] jogos [29, 2, 9, 18, 25, 53, 13]
- tabela da RSSSF x jogos — Honvéd tabela [30, 19, 6, 5, 63, 24, 40] jogos [29, 19, 6, 4, 63, 24, 44]
- tabela da RSSSF x jogos — Volán tabela [30, 7, 10, 13, 42, 54, 24] jogos [29, 7, 10, 12, 42, 54, 24]
- tabela da RSSSF x jogos — Nyíregyháza tabela [30, 7, 8, 15, 28, 47, 22] jogos [29, 7, 8, 14, 28, 47, 22]
- tabela da RSSSF x jogos — Diósgyőr tabela [30, 2, 9, 19, 25, 53, 13] jogos [29, 2, 9, 18, 25, 53, 13]
- os jogos da matriz não fecham com as tabelas publicadas em 4 clubes: a classificação final fica com os números publicados (observação na linha)
- 238 jogos para 16 clubes (esperados 240)

### 1984/85

- sem ocorrências

### 1985/86

- tabela da Wikipédia x jogos — Győri ETO tabela [30, 13, 11, 6, 60, 43, 37] jogos [30, 13, 11, 6, 60, 44, 37]
- tabela da Wikipédia x jogos — Újpest tabela [30, 8, 9, 13, 32, 44, 25] jogos [30, 8, 9, 13, 33, 44, 25]
- tabela da RSSSF x jogos — Győri ETO tabela [30, 13, 11, 6, 60, 43, 37] jogos [30, 13, 11, 6, 60, 44, 37]
- tabela da RSSSF x jogos — Újpest tabela [30, 8, 9, 13, 32, 44, 25] jogos [30, 8, 9, 13, 33, 44, 25]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1986/87

- sem ocorrências

### 1987/88

- sem ocorrências

### 1988/89

- tabela da Wikipédia x jogos — Ferencváros tabela [30, 16, 7, 7, 49, 29, 59] jogos [30, 16, 7, 7, 49, 29, 60]
- tabela da Wikipédia x jogos — Győri ETO tabela [30, 16, 5, 9, 44, 31, 56] jogos [30, 16, 5, 9, 43, 31, 56]
- tabela da Wikipédia x jogos — Békéscsaba tabela [30, 12, 6, 12, 40, 36, 46] jogos [30, 12, 6, 12, 40, 36, 45]
- tabela da Wikipédia x jogos — Zalaegerszeg tabela [30, 7, 9, 14, 37, 44, 34] jogos [30, 7, 9, 14, 38, 44, 34]
- tabela da Wikipédia x jogos — Dunaújváros FC tabela [30, 3, 11, 16, 27, 53, 26] jogos [30, 3, 11, 16, 26, 52, 26]
- os jogos da matriz não fecham com as tabelas publicadas em 3 clubes: a classificação final fica com os números publicados (observação na linha)

### 1989/90

- sem ocorrências

### 1990/91

- sem ocorrências

### 1991/92

- tabela da Wikipédia x jogos — Honvéd tabela [30, 19, 4, 7, 61, 27, 42] jogos [30, 18, 4, 8, 57, 27, 40]
- tabela da Wikipédia x jogos — BVSC tabela [30, 7, 12, 11, 29, 34, 26] jogos [30, 8, 12, 10, 29, 30, 28]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1992/93

- tabela da Wikipédia x jogos — Békéscsaba tabela [30, 12, 12, 6, 42, 31, 36] jogos [30, 11, 13, 6, 40, 31, 35]
- tabela da Wikipédia x jogos — BVSC tabela [30, 10, 6, 14, 32, 37, 26] jogos [30, 10, 7, 13, 32, 35, 27]
- tabela da RSSSF x jogos — Békéscsaba tabela [30, 12, 12, 6, 42, 31, 36] jogos [30, 11, 13, 6, 40, 31, 35]
- tabela da RSSSF x jogos — BVSC tabela [30, 10, 6, 14, 32, 37, 26] jogos [30, 10, 7, 13, 32, 35, 27]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Pécsi MFC', 'BVSC'])

### 1993/94

- tabela da Wikipédia x jogos — Pécsi MFC tabela [30, 7, 10, 13, 23, 39, 24] jogos [30, 7, 10, 13, 22, 39, 24]
- tabela da Wikipédia x jogos — SFAC Sopron tabela [30, 8, 6, 16, 31, 52, 22] jogos [30, 8, 6, 16, 31, 51, 22]
- tabela da RSSSF x jogos — Pécsi MFC tabela [30, 7, 10, 13, 23, 39, 24] jogos [30, 7, 10, 13, 22, 39, 24]
- tabela da RSSSF x jogos — SFAC Sopron tabela [30, 8, 6, 16, 31, 52, 22] jogos [30, 8, 6, 16, 31, 51, 22]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1994/95

- tabela da RSSSF x jogos — SFAC Sopron tabela [30, 6, 10, 14, 36, 56, 25] jogos [30, 6, 10, 14, 36, 56, 28] (a tabela da Wikipédia fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Nagykanizsa', 'SFAC Sopron'])

### 1995/96

- tabela da RSSSF x jogos — Győri ETO tabela [30, 6, 9, 15, 34, 55, 27] jogos [30, 6, 9, 15, 34, 54, 27] (a tabela da Wikipédia fecha com os jogos)
- artilheiro com o clube sem cadastro na lista da RSSSF: Igor Nicsenko (Stadler FC / Ferencvárosi)

### 1996/97

- tabela da Wikipédia x jogos — Győri ETO tabela [34, 10, 12, 12, 44, 51, 42] jogos [34, 10, 12, 12, 44, 52, 42]
- tabela da Wikipédia x jogos — Békéscsaba tabela [34, 10, 6, 18, 37, 62, 36] jogos [34, 10, 6, 18, 38, 62, 36]
- tabela da RSSSF x jogos — Győri ETO tabela [34, 10, 12, 12, 44, 51, 42] jogos [34, 10, 12, 12, 44, 52, 42]
- tabela da RSSSF x jogos — Békéscsaba tabela [34, 10, 6, 18, 37, 62, 36] jogos [34, 10, 6, 18, 38, 62, 36]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1997/98

- sem ocorrências

### 1998/99

- tabela da RSSSF x jogos — BVSC tabela [34, 7, 6, 21, 34, 53, 26] jogos [34, 7, 6, 21, 34, 53, 27] (a tabela da Wikipédia fecha com os jogos)
- rebaixados (BVSC, Gázszer, III. Kerületi TVE, Videoton) diferentes da marca da Wikipédia (BVSC, III. Kerületi TVE, Videoton)

### 1999/00

- tabela da Wikipédia x jogos — Dunaújváros FC tabela [32, 24, 7, 1, 79, 23, 79] jogos [33, 25, 7, 1, 88, 23, 82]
- tabela da Wikipédia x jogos — MTK tabela [32, 18, 9, 5, 64, 28, 63] jogos [33, 19, 9, 5, 66, 29, 66]
- tabela da Wikipédia x jogos — Vasas tabela [32, 19, 4, 9, 58, 32, 61] jogos [33, 20, 4, 9, 60, 32, 64]
- tabela da Wikipédia x jogos — Tatabánya tabela [32, 14, 13, 5, 37, 34, 55] jogos [33, 15, 13, 5, 41, 35, 58]
- tabela da Wikipédia x jogos — Ferencváros tabela [32, 14, 8, 10, 61, 39, 50] jogos [33, 15, 8, 10, 65, 39, 53]
- tabela da Wikipédia x jogos — Debrecen tabela [32, 14, 8, 10, 52, 41, 50] jogos [33, 15, 8, 10, 56, 41, 53]
- tabela da Wikipédia x jogos — Pécsi MFC tabela [32, 11, 12, 9, 41, 47, 45] jogos [33, 12, 12, 9, 45, 48, 48]
- tabela da Wikipédia x jogos — Győri ETO tabela [32, 12, 8, 12, 52, 36, 44] jogos [34, 14, 9, 11, 57, 35, 51]
- os jogos da matriz não fecham com as tabelas publicadas em 18 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 6 posições (ex.: ['Pécsi MFC', 'Győri ETO'])
- 291 jogos para 18 clubes (esperados 272)

### 2000/01

- 6 jogos da matriz sem um jogo do ogol com o mesmo par e placar: ficam sem data (ex.: Sopron x Dunaújváros FC 1-2)
- rebaixados (Nagykanizsa, Nyíregyháza, Pécsi MFC, Tatabánya) diferentes da marca da Wikipédia (Haladás, Nagykanizsa, Nyíregyháza, Pécsi MFC, Tatabánya)

### 2001/02

- 10 jogos da matriz sem um jogo do ogol com o mesmo par e placar: ficam sem data (ex.: Zalaegerszeg x MTK 2-0)

### 2002/03

- 30 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Videoton x Zalaegerszeg (2003-04-12)
- placar diferente na matriz da Wikipédia — Zalaegerszeg x Videoton: ogol 0-3; Wikipédia 0-3, 3-2
- placar diferente na matriz da Wikipédia — Zalaegerszeg x Sopron: ogol 3-0; Wikipédia 3-0, 4-1
- placar diferente na matriz da Wikipédia — Zalaegerszeg x Békéscsaba: ogol 4-2; Wikipédia 4-2, 3-2
- placar diferente na matriz da Wikipédia — Zalaegerszeg x Honvéd: ogol 2-0; Wikipédia 2-0, 3-1
- placar diferente na matriz da Wikipédia — Zalaegerszeg x Dunaújváros FC: ogol 2-1; Wikipédia 2-1, 4-1
- placar diferente na matriz da Wikipédia — Videoton x Zalaegerszeg: ogol 2-1; Wikipédia 2-1, 2-0
- placar diferente na matriz da Wikipédia — Videoton x Sopron: ogol 3-2; Wikipédia 3-2, 1-2
- placar diferente na matriz da Wikipédia — Videoton x Békéscsaba: ogol 1-3; Wikipédia 1-3, 3-0
- placar diferente na matriz da Wikipédia — Videoton x Honvéd: ogol 2-0; Wikipédia 2-0, 1-2
- placar diferente na matriz da Wikipédia — Videoton x Dunaújváros FC: ogol 3-0; Wikipédia 3-0, 4-0
- placar diferente na matriz da Wikipédia — Sopron x Videoton: ogol 2-0; Wikipédia 2-0, 0-2
- placar diferente na matriz da Wikipédia — Sopron x Békéscsaba: ogol 3-1; Wikipédia 3-1, 1-3
- placar diferente na matriz da Wikipédia — Sopron x Honvéd: ogol 4-2; Wikipédia 4-2, 3-2
- placar diferente na matriz da Wikipédia — Sopron x Dunaújváros FC: ogol 4-1; Wikipédia 4-1, 1-1
- placar diferente na matriz da Wikipédia — Békéscsaba x Zalaegerszeg: ogol 3-1; Wikipédia 3-1, 1-1
- ... e mais 13 pares com placar diferente na matriz da Wikipédia

### 2003/04

- 30 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Pécsi MFC x Zalaegerszeg (2004-04-10)
- placar diferente na matriz da Wikipédia — Újpest x Debrecen: ogol 3-0, 3-1; Wikipédia 3-1, 0-2
- placar diferente na matriz da Wikipédia — Pécsi MFC x Videoton: ogol 3-1; Wikipédia 3-1, 3-3
- placar diferente na matriz da Wikipédia — Pécsi MFC x Zalaegerszeg: ogol 1-0; Wikipédia 1-0, 1-3
- placar diferente na matriz da Wikipédia — Pécsi MFC x Győri ETO: ogol 1-0; Wikipédia 1-0, 0-2
- placar diferente na matriz da Wikipédia — Pécsi MFC x Haladás: ogol 1-1; Wikipédia 1-1, 2-0
- placar diferente na matriz da Wikipédia — Videoton x Pécsi MFC: ogol 1-1; Wikipédia 1-1, 3-3
- placar diferente na matriz da Wikipédia — Videoton x Zalaegerszeg: ogol 2-2; Wikipédia 2-2, 5-0
- placar diferente na matriz da Wikipédia — Videoton x Győri ETO: ogol 2-0; Wikipédia 2-0, 4-1
- placar diferente na matriz da Wikipédia — Videoton x Békéscsaba: ogol 1-2; Wikipédia 1-2, 1-3
- placar diferente na matriz da Wikipédia — Videoton x Haladás: ogol 1-2; Wikipédia 1-2, 6-1
- placar diferente na matriz da Wikipédia — Zalaegerszeg x Pécsi MFC: ogol 0-0; Wikipédia 0-0, 2-0
- placar diferente na matriz da Wikipédia — Zalaegerszeg x Videoton: ogol 1-1; Wikipédia 1-1, 1-0
- placar diferente na matriz da Wikipédia — Zalaegerszeg x Győri ETO: ogol 2-0; Wikipédia 2-0, 0-1
- placar diferente na matriz da Wikipédia — Zalaegerszeg x Békéscsaba: ogol 2-1; Wikipédia 2-1, 3-0
- placar diferente na matriz da Wikipédia — Zalaegerszeg x Haladás: ogol 4-0; Wikipédia 4-0, 7-0
- ... e mais 14 pares com placar diferente na matriz da Wikipédia
- rebaixados (Haladás, Siófok) diferentes da marca da Wikipédia (Siófok)

### 2004/05

- 8 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Pécsi MFC x Honvéd, ogol 2004-08-14, RSSSF 2004-08-15)

### 2005/06

- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Diósgyőr x Videoton, ogol 2005-08-07, RSSSF 2005-08-06)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Tatabánya', 'Ferencváros'])

### 2006/07

- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Zalaegerszeg x Újpest, ogol 2007-03-12, RSSSF 2007-03-11)
- placar diferente na matriz da Wikipédia — Videoton x Sopron: ogol 3-1; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Honvéd x REAC: ogol 4-3; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — REAC x Honvéd: ogol 1-2; Wikipédia 3-4
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 4 posições (ex.: ['Kaposvár', 'Honvéd'])

### 2007/08

- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Diósgyőr x Honvéd, ogol 2007-08-25, RSSSF 2007-08-24)
- rebaixados (Sopron, Tatabánya) diferentes da marca da Wikipédia (Tatabánya)

### 2008/09

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Győri ETO x Haladás, ogol 2009-04-29, RSSSF 2009-05-13)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Honvéd', 'Nyíregyháza'])

### 2009/10

- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Haladás x Kaposvár, ogol 2010-03-06, RSSSF 2010-03-05)
- placar diferente na matriz da Wikipédia — Zalaegerszeg x Debrecen: ogol 3-5, 4-1; Wikipédia 4-1
- artilheiro com o clube sem cadastro na lista da RSSSF: Nemanja Nikolic (Kaposvár / Videoton)

### 2010/11

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: MTK x Győri ETO, ogol 2011-03-11, RSSSF 2010-11-09)
- placar diferente na matriz da Wikipédia — Debrecen x Szolnoki MÁV: ogol 2-1; Wikipédia 4-0
- placar diferente na matriz da Wikipédia — Szolnoki MÁV x Debrecen: ogol 0-4; Wikipédia 1-2
- tabela da Wikipédia x jogos — Paks tabela [30, 17, 5, 8, 54, 37, 56] jogos [30, 17, 5, 8, 54, 38, 56] (a tabela da RSSSF fecha com os jogos)

### 2011/12

- Ferencváros x Kecskemét (2012-04-21): fica 3-0, decidido fora de campo (nota da matriz da Wikipédia); o ogol dá 2-1
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Videoton x Haladás, ogol 2011-09-10, RSSSF 2011-10-26)
- placar diferente na matriz da Wikipédia — Haladás x Pécsi MFC: ogol 0-0; Wikipédia 1-1
- tabela da Wikipédia x jogos — Kecskemét tabela [30, 13, 6, 11, 48, 38, 45] jogos [30, 13, 6, 11, 47, 39, 45] (a tabela da RSSSF fecha com os jogos)

### 2012/13

- sem ocorrências

### 2013/14

- 5 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Kecskemét x Haladás, ogol 2013-08-23, RSSSF 2013-08-13)
- placar diferente na matriz da Wikipédia — Haladás x Paks: ogol 0-1; Wikipédia 1-3

### 2014/15

- Puskás Akadémia x Videoton (2014-08-30): fica 0-3 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-0
- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Videoton x Pápa, ogol 2014-07-26, RSSSF 2014-07-25)
- placar diferente na matriz da Wikipédia — Dunaújváros PASE x Nyíregyháza: ogol 0-0, 3-0; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Kecskemét x Pápa: ogol 2-3, 3-2; Wikipédia 3-2
- placar diferente na matriz da Wikipédia — Puskás Akadémia x Videoton: ogol 0-0, 0-3; Wikipédia 0-0

### 2015/16

- Debrecen x Ferencváros (2015-08-22): fica 0-3 pela matriz da Wikipédia; o ogol dá 1-2, que fecha pior com as tabelas
- 16 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: MTK x Honvéd, ogol 2015-10-23, RSSSF 2015-10-24)
- placar diferente na matriz da Wikipédia — Debrecen x MTK: ogol 1-0, 3-1; Wikipédia 3-1, 3-1

### 2016/17

- placar diferente na matriz da Wikipédia — Diósgyőr x Vasas: ogol 1-1, 2-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Ferencváros x Mezőkövesd: ogol 2-2, 3-1; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Gyirmót x Ferencváros: ogol 0-1, 2-3; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Újpest x MTK: ogol 0-0, 1-2; Wikipédia 0-0
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Diósgyőr', 'MTK'])

### 2017/18

- Vasas x Haladás (2017-10-17): SUSP no ogol; fica 1-0 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Haladás x Diósgyőr: ogol 0-3, 0-3; Wikipédia 0-3
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Diósgyőr', 'Balmazújváros'])

### 2018/19

- Mezőkövesd x Puskás Akadémia (2018-09-01): fica 2-0 pela matriz da Wikipédia; o ogol dá 0-2, que fecha pior com as tabelas

### 2019/20

- nota de W.O. da RSSSF sem um jogo do ogol: ['Ózd'] x ['Kaposvár'] [[awarded 0-3, Ózdi forfeited]]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Újpest', 'Zalaegerszeg'])

### 2020/21

- Diósgyőr x Újpest (2020-11-06): DA no ogol; fica 3-0 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Videoton x Puskás Akadémia: ogol 1-1, 3-1; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Puskás Akadémia x Videoton: ogol 1-0; Wikipédia 1-1, 1-0
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['Újpest', 'MTK'])

### 2021/22

- Zalaegerszeg x Puskás Akadémia (2021-08-18): SUSP no ogol; fica 1-3 pela matriz da Wikipédia
- Mezőkövesd x Gyirmót (2021-08-22): SUSP no ogol; fica 0-0 pela matriz da Wikipédia

### 2022/23

- sem ocorrências

### 2023/24

- tabela da Wikipédia x jogos — Videoton tabela [33, 16, 6, 11, 55, 40, 54] jogos [33, 15, 6, 12, 54, 41, 51]
- tabela da Wikipédia x jogos — Kisvárda tabela [33, 9, 4, 20, 40, 55, 31] jogos [33, 10, 4, 19, 41, 54, 34]
- tabela da RSSSF x jogos — Videoton tabela [33, 16, 6, 11, 55, 40, 54] jogos [33, 15, 6, 12, 54, 41, 51]
- tabela da RSSSF x jogos — Kisvárda tabela [33, 9, 4, 20, 40, 55, 31] jogos [33, 10, 4, 19, 41, 54, 34]

### 2024/25

- sem ocorrências

### 2025/26

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Kisvárda', 'Nyíregyháza'])

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_hun.py`, pela linhagem do clube (o alvo do link da Wikipédia, seguindo os redirecionamentos): Kispest e Honvéd; MTK, Hungária, Bástya e Vörös Lobogó; Ferencváros e Kinizsi (1950-1956); Újpest e Dózsa; Videoton, Fehérvár e Vidi; Dunaferr e o Dunaújváros FC de 1952 são o mesmo clube. Exceções aos links: o artigo do Dunaújváros PASE (1998) aparece em 1969, 1977/78 e de 1998/99 a 2002/03 para o clube de 1952 (o PASE só jogou a 1ª divisão em 2014/15); o "MOGÜRT" de 1947/48 está ligado ao artigo da fábrica Ikarus na matriz e ao FőTAXI na tabela (fica o FőTAXI); "FC Nagykanizsa" e "Nagykanizsai Olajbányász" são o mesmo time em 1994/95 (um cadastro só, "Nagykanizsa").
- Os clubes das regiões anexadas na guerra (1938-1944) têm o país de hoje: Nagyváradi AC (Oradea) e Kolozsvári AC (Cluj-Napoca), Romênia; Újvidéki AC (Novi Sad), Sérvia; VSS Košice (o Kassai AC, também na fase nacional de 1908/09), Eslováquia, o mesmo clube do tch-1.
- Nas fontes sem link (ogol, RSSSF), o nome pelos padrões do cadastro (`PADROES`), com os nomes de época da RSSSF ("Bp.Kinizsi" = Ferencváros, "Bp.Dózsa" = Újpest, "KAC" = Kispest = Honvéd, "Bástya" = Szegedi AK até 1931 e "Bp.Bástya" = MTK em 1951-1952).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga; só a ficha de cada jogo no ogol.
- **Datas antes de 2000/01:** o ogol não tem os jogos (a página da edição vem vazia); a RSSSF e a Wikipédia só têm a matriz. Fonte possível: magyarfutball.hu (jogo a jogo).
- **Diferenças de um gol entre a matriz e as tabelas** em algumas temporadas antigas: as duas matrizes (Wikipédia e RSSSF) dão o mesmo placar e as duas tabelas outro; fica a matriz nos jogos e os números publicados na classificação (temporada a temporada acima).
- **Rebaixados sem a marca da Wikipédia** (Postás 1905, Phöbus 1938/39, Dorog e Soroksár 1946/47, Vörös Meteor 1973/74, SZEOL 1976/77, Gázszer 1998/99): não estão na temporada seguinte e a Wikipédia não diz por quê; ficam como rebaixados, a confirmar (fusão ou retirada viram "não caiu").
