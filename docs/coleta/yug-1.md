# Campeonato Iugoslavo — coleta de dados

Gerado por `python coleta/yug-1/importar.py`. Pacote em `data/coleta/yug-1/pacote/`.

**Edições:** 65, de 1923 a 1991/92 (escopo A e identidade 1, Guilherme, 22/12/2026): os 62 títulos "tradicionais" da lista de campeões da RSSSF (1923 a 1990/91, sem o 1945, que ela não conta), o torneio das seleções de 1945 (campeã: a Sérvia), o grupo final sérvio de 1945/46 (Crvena zvezda; título reconhecido pela federação sérvia em 2019) e o 1991/92 (sem os croatas e o esloveno; a srb-1 começa em 1992/93). No entreguerras, todas as fases nacionais da RSSSF (qualificação, grupos, fase final, mata-mata), sem as ligas regionais. Ficam de fora o 1934 (cancelado), o torneio de 1935/36 (abandonado em 15/12/1935, antes do mata-mata de 1936), 1940/41 a 1944/45, as copas, o Opozicioni Kup e as barragens.

**Total:** 12170 jogos (10627 com data, 10040 com rodada), 34563 gols (20858 com autor), 95 clubes.

**Fontes:**
- RSSSF: a página de cada temporada (tabless/shs23.html, tablesj/joeg24.html a joeg87.html), jogo a jogo, com a rodada, a data e (1927 a 1979/80) os autores dos gols, e as tabelas (leitor `coleta/yug-1/rsssf_yug.py`: o formato de Terzić até 1979/80 e o de Bešir de 1980/81 a 1986/87); joeg90 a joeg92 (só as tabelas; 1991/92 com resultados parciais); a lista de campeões (joegchamp.html) e a de artilheiros (joegtops.html);
- Wikipédia (en): a tabela e a matriz de resultados de cada temporada (a liga desde 1946/47 e a fase final do entreguerras; base dos jogos de 1987/88 a 1991/92, sem datas, com os pênaltis de 1988/89 a 1991/92) e os links dos clubes (identidade).
- O ogol ("liga-jugoslava") só mostra o vencedor de cada edição, sem jogos; a ESPN e o football-data não têm a liga.

**Regras:** cada tabela publicada (a da Wikipédia e a da RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar da RSSSF diferente da matriz da Wikipédia: fica o da matriz só quando fecha melhor com as tabelas, e as trocas só ficam se melhoram a fase inteira (trava do isr-1). Rebaixado = clube da liga que não está na temporada seguinte, depois de buscar o motivo (D-18). Pontos: 2 por vitória e 1 por empate; de 1988/89 a 1991/92, o empate vale 0 e o vencedor dos pênaltis ganha 1. Desempate: média de gols até 1963/64 e saldo desde 1964/65 (RSSSF). Temporadas com fases: a ordem pela fase alcançada (D-02), com os números da última fase e os eliminados antes pelos da fase em que caíram (D-74 A).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1923 | 6 | 6 | 28 | 0 | 0 / 0 | Građanski Zagreb | — |
| 1924 | 7 | 7 | 38 | 0 | 0 / 0 | Jugoslavija | — |
| 1925 | 7 | 7 | 32 | 0 | 0 / 0 | Jugoslavija | — |
| 1926 | 7 | 6 | 41 | 0 | 0 / 0 | Građanski Zagreb | — |
| 1927 | 9 | 18 | 83 | 63 | 2 / 0 | Hajduk Split | — |
| 1928 | 9 | 22 | 106 | 58 | 0 / 2 | Građanski Zagreb | — |
| 1929 | 10 | 30 | 124 | 74 | 2 / 0 | Hajduk Split | — |
| 1930 | 9 | 37 | 153 | 109 | 1 / 1 | Concordia | — |
| 1931 | 21 | 148 | 648 | 91 | 5 / 0 | OFK Beograd | — |
| 1932 | 25 | 120 | 549 | 51 | 4 / 0 | Concordia | — |
| 1933 | 12 | 112 | 426 | 394 | 0 / 2 | OFK Beograd | — |
| 1934/35 | 23 | 168 | 696 | 328 | 7 / 0 | OFK Beograd | — |
| 1936 | 14 | 26 | 97 | 75 | 0 / 0 | OFK Beograd | — |
| 1936/37 | 11 | 92 | 349 | 304 | 1 / 1 | Građanski Zagreb | — |
| 1937/38 | 10 | 90 | 318 | 302 | 2 / 0 | HAŠK | — |
| 1938/39 | 12 | 132 | 444 | 408 | 1 / 1 | OFK Beograd | — |
| 1939/40 | 21 | 213 | 876 | 105 | 3 / 1 | Građanski Zagreb | — |
| 1945 | 8 | 8 | 39 | 39 | 0 / 0 | Srbija | — |
| 1945/46 | 6 | 15 | 53 | 0 | 1 / 0 | Red Star Belgrade | — |
| 1946/47 | 14 | 182 | 612 | 488 | 2 / 0 | Partizan | — |
| 1947/48 | 10 | 90 | 286 | 260 | 2 / 0 | Dinamo Zagreb | — |
| 1948/49 | 10 | 90 | 290 | 262 | 2 / 0 | Partizan | — |
| 1950 | 10 | 90 | 256 | 234 | 2 / 0 | Hajduk Split | — |
| 1951 | 12 | 132 | 385 | 327 | 2 / 0 | Red Star Belgrade | — |
| 1952 | 12 | 96 | 322 | 276 | 10 / 0 | Hajduk Split | — |
| 1952/53 | 12 | 132 | 452 | 423 | 2 / 0 | Red Star Belgrade | — |
| 1953/54 | 14 | 182 | 639 | 576 | 2 / 0 | Dinamo Zagreb | — |
| 1954/55 | 14 | 182 | 630 | 579 | 1 / 1 | Hajduk Split | — |
| 1955/56 | 14 | 182 | 660 | 616 | 1 / 1 | Red Star Belgrade | — |
| 1956/57 | 14 | 182 | 636 | 577 | 2 / 0 | Red Star Belgrade | — |
| 1957/58 | 14 | 182 | 581 | 544 | 2 / 0 | Dinamo Zagreb | — |
| 1958/59 | 12 | 132 | 401 | 378 | 1 / 1 | Red Star Belgrade | — |
| 1959/60 | 12 | 132 | 409 | 361 | 2 / 0 | Red Star Belgrade | — |
| 1960/61 | 12 | 132 | 398 | 383 | 2 / 0 | Partizan | — |
| 1961/62 | 12 | 132 | 376 | 357 | 2 / 0 | Partizan | — |
| 1962/63 | 14 | 182 | 500 | 463 | 2 / 0 | Partizan | — |
| 1963/64 | 14 | 182 | 522 | 479 | 2 / 0 | Red Star Belgrade | — |
| 1964/65 | 15 | 210 | 584 | 554 | 2 / 0 | Partizan | — |
| 1965/66 | 16 | 240 | 719 | 684 | 2 / 0 | Vojvodina | Željezničar Sarajevo -6; Hajduk Split -5; Trešnjevka -5 |
| 1966/67 | 16 | 240 | 622 | 567 | 2 / 0 | Sarajevo | Čelik Zenica -4 |
| 1967/68 | 16 | 240 | 650 | 624 | 2 / 0 | Red Star Belgrade | — |
| 1968/69 | 18 | 306 | 777 | 733 | 2 / 0 | Red Star Belgrade | — |
| 1969/70 | 18 | 306 | 753 | 706 | 2 / 0 | Red Star Belgrade | Olimpija Ljubljana (1945) -3 |
| 1970/71 | 18 | 306 | 790 | 751 | 2 / 0 | Hajduk Split | — |
| 1971/72 | 18 | 306 | 732 | 683 | 1 / 1 | Željezničar Sarajevo | — |
| 1972/73 | 18 | 306 | 746 | 693 | 2 / 0 | Red Star Belgrade | — |
| 1973/74 | 18 | 306 | 695 | 659 | 2 / 0 | Hajduk Split | — |
| 1974/75 | 18 | 306 | 746 | 713 | 2 / 0 | Hajduk Split | — |
| 1975/76 | 18 | 306 | 705 | 668 | 1 / 1 | Partizan | — |
| 1976/77 | 18 | 306 | 773 | 735 | 2 / 0 | Red Star Belgrade | — |
| 1977/78 | 18 | 306 | 777 | 741 | 2 / 0 | Partizan | — |
| 1978/79 | 18 | 306 | 761 | 732 | 2 / 0 | Hajduk Split | — |
| 1979/80 | 18 | 306 | 713 | 631 | 2 / 0 | Red Star Belgrade | — |
| 1980/81 | 18 | 306 | 776 | 0 | 2 / 0 | Red Star Belgrade | — |
| 1981/82 | 18 | 306 | 802 | 0 | 1 / 1 | Dinamo Zagreb | — |
| 1982/83 | 18 | 306 | 826 | 0 | 2 / 0 | Partizan | — |
| 1983/84 | 18 | 306 | 760 | 0 | 2 / 0 | Red Star Belgrade | — |
| 1984/85 | 18 | 306 | 796 | 0 | 2 / 0 | Sarajevo | — |
| 1985/86 | 18 | 306 | 899 | 0 | 2 / 0 | Partizan | — |
| 1986/87 | 18 | 306 | 787 | 0 | 2 / 0 | Partizan | — |
| 1987/88 | 18 | 306 | 822 | 0 | 0 / 2 | Red Star Belgrade | — |
| 1988/89 | 18 | 306 | 749 | 0 | 0 / 2 | Vojvodina | Čelik Zenica -6 |
| 1989/90 | 18 | 306 | 748 | 0 | 2 / 0 | Red Star Belgrade | — |
| 1990/91 | 19 | 342 | 883 | 0 | 0 / 2 | Red Star Belgrade | — |
| 1991/92 | 18 | 295 | 717 | 0 | 0 / 2 | Red Star Belgrade | — |

## Conferência e ocorrências, temporada a temporada

### 1923

- semifinal: Građanski (Zagreb) passou sem jogo (bye)

### 1924

- quartas de final: Somborski SK passou sem jogo (bye)
- placar diferente na chave da Wikipédia — Hajduk Split x Građanski Zagreb (1924-09-07): a chave da Wikipédia dá 4-4 (agregado 9-4 com o desempate); fica o 3-3 da RSSSF, sem 3ª fonte

### 1925

- quartas de final: Slavija (Osijek) passou sem jogo (bye)
- placar diferente na chave da Wikipédia — Ilirija x Bačka 1901 (1925-06-14): a chave da Wikipédia dá 0-3; fica o 2-3 da RSSSF, sem 3ª fonte
- placar diferente na chave da Wikipédia — Jugoslavija x Hajduk Split (1925-06-14): a Wikipédia dá um jogo só (3-2 na prorrogação); a RSSSF dá este 2-2 e a continuação de 16/06 (3-2): ficam os dois jogos da RSSSF
- placar diferente na chave da Wikipédia — Jugoslavija x Hajduk Split (1925-06-16): a Wikipédia dá um jogo só (3-2 na prorrogação), sem o 2-2 de 14/06

### 1926

- quartas de final: Slavija (Osijek) passou sem jogo (bye)

### 1927

- Qualificação: Hajduk (Osijek) x SAND (Subotica) sem jogo (RSSSF: "lt")
- jogo da matriz da Wikipédia sem par na RSSSF (a fase já tem os 15 jogos): HAŠK 3-2 SAŠK Napredak
- jogo da matriz da Wikipédia sem par na RSSSF (a fase já tem os 15 jogos): SAND Subotica 5-3 HAŠK
- o critério calculado não reproduz a ordem publicada (Fase final): 2 posições (ex.: ['SAND Subotica', 'SAŠK Napredak'])

### 1928

- placar diferente na matriz da Wikipédia — Jugoslavija x HAŠK (1928-07-15): RSSSF 1-4, matriz 0-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Građanski Zagreb x HAŠK (1928-09-16): RSSSF 6-1, matriz 4-3 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — SAŠK Napredak x Jugoslavija (1928-09-16): RSSSF 3-0, matriz 6-1 (fica a RSSSF)
- jogo da matriz da Wikipédia sem par na RSSSF (a fase já tem os 15 jogos): OFK Beograd 4-1 Jugoslavija
- tabela (Fase final) da Wikipédia x jogos — Građanski Zagreb tabela [5, 4, 1, 0, 10, 5, 9] jogos [5, 4, 1, 0, 12, 3, 9]
- tabela (Fase final) da Wikipédia x jogos — SAŠK Napredak tabela [5, 2, 1, 2, 13, 8, 5] jogos [5, 2, 1, 2, 10, 7, 5] (a tabela da RSSSF fecha com os jogos)
- tabela (Fase final) da Wikipédia x jogos — HAŠK tabela [5, 1, 0, 4, 9, 13, 2] jogos [5, 1, 0, 4, 10, 16, 2] (a tabela da RSSSF fecha com os jogos)
- tabela (Fase final) da RSSSF x jogos — Građanski Zagreb tabela [5, 4, 1, 0, 12, 3, 8] jogos [5, 4, 1, 0, 12, 3, 9]

### 1929

- sem ocorrências

### 1930

- placar diferente na matriz da Wikipédia — OFK Beograd x Jugoslavija (1930-09-07): RSSSF 1-2, matriz 2-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Hajduk Split x Slavija Osijek (1930-09-14): RSSSF 3-1, matriz 2-0 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Slavija Osijek x OFK Beograd (1930-09-21): RSSSF 1-2, matriz 0-6 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Jugoslavija x OFK Beograd (1930-10-12): RSSSF 1-2, matriz 2-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Slavija Osijek x Concordia (1930-10-12): RSSSF 0-3, matriz 0-2 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Slavija Osijek x Hajduk Split (1930-10-19): RSSSF 0-2, matriz 1-3 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — OFK Beograd x Slavija Osijek (1930-10-26): RSSSF 6-0, matriz 2-1 (fica a RSSSF, que fecha melhor com as tabelas)
- tabela (Fase final) da Wikipédia x jogos — Hajduk Split tabela [10, 5, 3, 2, 21, 17, 13] jogos [10, 5, 3, 2, 22, 17, 13] (a tabela da RSSSF fecha com os jogos)
- tabela (Fase final) da Wikipédia x jogos — OFK Beograd tabela [10, 5, 2, 3, 26, 16, 12] jogos [10, 5, 2, 3, 26, 17, 12] (a tabela da RSSSF fecha com os jogos)

### 1931

- placar diferente na matriz da Wikipédia — SAŠK Napredak x Građanski Zagreb (1931-09-20): RSSSF 0-1, matriz 1-2 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Mačva Šabac x OFK Beograd (1931-10-11): RSSSF 0-3, matriz 1-3 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Građanski Zagreb x SAŠK Napredak (1931-11-22): RSSSF 2-1, matriz 1-0 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — OFK Beograd x Mačva Šabac (1931-12-06): RSSSF 3-1, matriz 3-0 (fica a RSSSF, que fecha melhor com as tabelas)

### 1932

- placar diferente na chave da Wikipédia — Concordia x Viktorija Zagreb (1932-10-09): a chave da Wikipédia dá 3-0 (agregado 6-0); fica o 7-3 da RSSSF, que traz os 10 autores dos gols; sem 3ª fonte

### 1933

- placar diferente na matriz da Wikipédia — OFK Beograd x BASK (1933-03-19): RSSSF 3-4, matriz 4-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — HAŠK x Građanski Zagreb (1933-03-19): RSSSF 0-2, matriz 0-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — BASK x OFK Beograd (1933-08-20): RSSSF 1-4, matriz 4-3 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Vojvodina x OFK Beograd (1933-09-03): RSSSF 1-2, matriz 0-3 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Građanski Zagreb x HAŠK (1933-10-08): RSSSF 1-0, matriz 2-0 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Concordia x HAŠK (1933-10-22): RSSSF 3-3, matriz 1-3 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — HAŠK x Concordia (1933-11-26): RSSSF 3-1, matriz 3-3 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — OFK Beograd x Vojvodina (1933-12-03): RSSSF 3-0, matriz 2-1 (fica a RSSSF, que fecha melhor com as tabelas)
- tabela (Fase final) da Wikipédia x jogos — HAŠK tabela [20, 10, 3, 7, 37, 33, 23] jogos [20, 10, 3, 7, 42, 35, 23] (a tabela da RSSSF fecha com os jogos)
- tabela (Fase final) da Wikipédia x jogos — Građanski Zagreb tabela [20, 10, 1, 9, 32, 32, 21] jogos [20, 10, 1, 9, 32, 31, 21] (a tabela da RSSSF fecha com os jogos)
- tabela (Fase final) da Wikipédia x jogos — Vojvodina tabela [20, 3, 4, 13, 22, 53, 10] jogos [20, 3, 4, 13, 24, 59, 10]
- tabela (Fase final) da RSSSF x jogos — Vojvodina tabela [20, 3, 4, 14, 24, 59, 10] jogos [20, 3, 4, 13, 24, 59, 10]

### 1934/35

- placar diferente na matriz da Wikipédia — BASK x Jugoslavija (1935-03-17): RSSSF 2-2, matriz 2-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Concordia x HAŠK (1935-03-17): RSSSF 0-1, matriz 1-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — BASK x Concordia (1935-05-12): RSSSF 1-3, matriz 0-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Concordia x Građanski Zagreb (1935-05-19): RSSSF 1-1, matriz 0-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — HAŠK x Concordia (1935-05-30): RSSSF 1-1, matriz 1-0 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Građanski Zagreb x Concordia (1935-09-06): RSSSF 1-0, matriz 1-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Jugoslavija x BASK (1935-09-15): RSSSF 1-2, matriz 2-2 (fica a RSSSF, que fecha melhor com as tabelas)
- D-247: os 12 eliminados na fase de grupos (grupos de tamanhos diferentes) na ordem dos pontos por jogo, do saldo por jogo e dos gols pró por jogo

### 1936

- Građanski (Niš) x Građanski (Skoplje): placar 2-1 pela chave da Wikipédia (agregado 2-5) e pelos autores da própria RSSSF (Tričković 2; Atanacković); a linha da RSSSF dá 1-2
- quartas de final: BSK (Beograd) passou sem jogo (bye)
- quartas de final: BSK (Beograd) passou sem jogo (bye)

### 1936/37

- placar diferente na matriz da Wikipédia — Concordia x HAŠK (1937-02-21): RSSSF 2-4, matriz 2-2 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — HAŠK x Concordia (1937-04-18): RSSSF 2-2, matriz 4-2 (fica a RSSSF, que fecha melhor com as tabelas)
- tabela (Fase final) da Wikipédia x jogos — Concordia tabela [18, 5, 3, 10, 26, 48, 13] jogos [18, 4, 5, 9, 26, 48, 13] (a tabela da RSSSF fecha com os jogos)

### 1937/38

- placar diferente na matriz da Wikipédia — Jugoslavija x BASK (1937-08-29): RSSSF 0-1, matriz 0-4 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Concordia x Građanski Zagreb (1937-08-29): RSSSF 1-5, matriz 1-6 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — OFK Beograd x BASK (1937-10-17): RSSSF 4-2, matriz 2-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Jedinstvo Beograd x Jugoslavija (1937-10-17): RSSSF 0-3, matriz 0-0 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — BASK x Jugoslavija (1938-03-13): RSSSF 4-0, matriz 1-0 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Građanski Zagreb x Concordia (1938-03-13): RSSSF 6-1, matriz 5-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — BASK x OFK Beograd (1938-04-10): RSSSF 1-2, matriz 2-4 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Jugoslavija x Jedinstvo Beograd (1938-04-10): RSSSF 0-0, matriz 3-0 (fica a RSSSF, que fecha melhor com as tabelas)

### 1938/39

- placar diferente na matriz da Wikipédia — BASK x Jugoslavija (1938-08-14): RSSSF 0-1, matriz 3-2 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — OFK Beograd x Jugoslavija (1938-10-23): RSSSF 1-1, matriz 1-2 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Slavija Sarajevo x Varaždin (1938-10-23): RSSSF 1-2, matriz 3-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Jedinstvo Beograd x Jugoslavija (1938-10-30): RSSSF 1-0, matriz 1-2 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Jugoslavija x BASK (1939-03-05): RSSSF 2-3, matriz 1-0 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Jugoslavija x OFK Beograd (1939-04-02): RSSSF 2-1, matriz 1-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Varaždin x Slavija Sarajevo (1939-04-02): RSSSF 1-3, matriz 2-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Jugoslavija x Jedinstvo Beograd (1939-04-09): RSSSF 2-1, matriz 0-1 (fica a RSSSF, que fecha melhor com as tabelas)
- tabela (Fase final) da Wikipédia x jogos — BASK tabela [22, 6, 7, 9, 27, 36, 19] jogos [22, 6, 7, 9, 27, 37, 19] (a tabela da RSSSF fecha com os jogos)
- tabela (Fase final) da Wikipédia x jogos — Gragjanski Skopje tabela [22, 7, 2, 13, 31, 57, 16] jogos [22, 7, 2, 13, 32, 57, 16] (a tabela da RSSSF fecha com os jogos)
- tabela (Fase final) da Wikipédia x jogos — Varaždin tabela [22, 4, 2, 16, 23, 54, 10] jogos [22, 3, 4, 15, 23, 54, 10] (a tabela da RSSSF fecha com os jogos)
- Sparta Zemun não está na temporada seguinte, mas não caiu: fundiu-se em janeiro de 1939 com o ZAŠK no SK Zemun, que jogou 1939/40; a temporada não teve rebaixamento (RSSSF, joeg39.html: "in January 1939, Sparta (Zemun) merged with ZAŠK into SK Zemun")

### 1939/40

- Slavija Osijek x RNK Split (1939-10-01): abandonado com 1-0 e fora das tabelas: fica sem placar
- placar diferente na matriz da Wikipédia — Građanski Zagreb x HAŠK (1940-05-19): RSSSF 4-0, matriz 2-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — HAŠK x Građanski Zagreb (1940-06-09): RSSSF 1-2, matriz 0-4 (fica a RSSSF, que fecha melhor com as tabelas)
- tabela (Fase de grupos · Hrvatsko-slovenačka Liga) da RSSSF x jogos — Građanski Zagreb tabela [18, 16, 1, 1, 91, 6, 31] jogos [18, 16, 1, 1, 91, 6, 33]

### 1945

- placar diferente na chave da Wikipédia — Srbija x Crna Gora (1945-09-03): a chave da Wikipédia dá 2-0; fica o 2-1 da RSSSF, que traz os 3 autores dos gols; sem 3ª fonte

### 1945/46

- sem ocorrências

### 1946/47

- 4 jogos de julho no fim da temporada: o ano da data é o do fim (a RSSSF só dá o dia e o mês)
- placar diferente na matriz da Wikipédia — OFK Beograd x Partizan (1946-09-08): RSSSF 1-2, matriz 0-2 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Partizan x Ponziana (1946-12-15): RSSSF 2-0, matriz 2-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Ponziana x Partizan (1947-03-09): RSSSF 1-2, matriz 0-2 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Partizan x OFK Beograd (1947-03-16): RSSSF 2-0, matriz 2-1 (fica a RSSSF, que fecha melhor com as tabelas)

### 1947/48

- placar diferente na matriz da Wikipédia — Spartak Subotica x Ponziana (1947-08-24): RSSSF 0-1, matriz 2-3 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Partizan x Red Star Belgrade (1947-10-05): RSSSF 1-1, matriz 1-0 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Ponziana x Spartak Subotica (1948-05-30): RSSSF 3-2, matriz 1-0 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Red Star Belgrade x Partizan (1948-04-27): RSSSF 0-1, matriz 1-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Partizan x Hajduk Split (1948-05-30): RSSSF 2-0, matriz 0-1 (fica a RSSSF, que fecha melhor com as tabelas)

### 1948/49

- placar diferente na matriz da Wikipédia — Ponziana x Partizan (1948-12-22): RSSSF 1-4, matriz 0-4 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Dinamo Zagreb x Lokomotiva Zagreb (1948-10-03): RSSSF 3-0, matriz 3-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Partizan x Ponziana (1949-05-18): RSSSF 4-0, matriz 4-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Lokomotiva Zagreb x Dinamo Zagreb (1949-04-10): RSSSF 1-3, matriz 0-3 (fica a RSSSF, que fecha melhor com as tabelas)

### 1950

- a marca de rebaixado do Spartak Subotica nas tabelas é a vaga na barragem de rebaixamento (RSSSF: "Relegation Playoff"), que ele venceu: está em 1951
- Naša Krila Zemun não está na temporada seguinte, mas não caiu: dissolvido depois da temporada (RSSSF, joeg50.html: "Disbanded after the season")
- rebaixados (Budućnost Podgorica) diferentes da marca das tabelas (Budućnost Podgorica, Spartak Subotica)

### 1951

- sem ocorrências

### 1952

- placar diferente na matriz da Wikipédia — OFK Beograd x Vardar (1952-04-06): RSSSF 6-1, matriz 6-0 (fica a RSSSF, que fecha melhor com as tabelas)

### 1952/53

- placar diferente na matriz da Wikipédia — OFK Beograd x Red Star Belgrade (1952-12-07): RSSSF 3-5, matriz 1-3 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Red Star Belgrade x OFK Beograd (1953-06-14): RSSSF 3-1, matriz 5-3 (fica a RSSSF, que fecha melhor com as tabelas)

### 1953/54

- placar diferente na matriz da Wikipédia — OFK Beograd x Partizan (1953-09-13): RSSSF 2-1, matriz 1-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — OFK Beograd x Radnički Beograd (1953-09-27): RSSSF 3-2, matriz 2-0 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Red Star Belgrade x OFK Beograd (1953-10-24): RSSSF 3-0, matriz 1-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Partizan x OFK Beograd (1954-03-04): RSSSF 1-1, matriz 1-2 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Radnički Beograd x OFK Beograd (1954-03-07): RSSSF 0-2, matriz 2-3 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — OFK Beograd x Red Star Belgrade (1954-04-07): RSSSF 1-1, matriz 0-3 (fica a RSSSF, que fecha melhor com as tabelas)

### 1954/55

- placar diferente na matriz da Wikipédia — Red Star Belgrade x OFK Beograd (1954-10-27): RSSSF 1-2, matriz 1-3 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Dinamo Zagreb x Lokomotiva Zagreb (1954-10-23): RSSSF 1-0, matriz 3-3 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Red Star Belgrade x Osijek (1954-11-10): RSSSF 3-0, matriz 3-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — NK Zagreb x Lokomotiva Zagreb (1954-11-13): RSSSF 1-1, matriz 2-0 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — OFK Beograd x Red Star Belgrade (1955-04-03): RSSSF 3-1, matriz 2-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Lokomotiva Zagreb x Dinamo Zagreb (1955-04-24): RSSSF 3-3, matriz 0-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Lokomotiva Zagreb x NK Zagreb (1955-05-22): RSSSF 0-2, matriz 1-1 (fica a RSSSF, que fecha melhor com as tabelas)
- tabela (Liga) da Wikipédia x jogos — Radnički Beograd tabela [26, 9, 4, 13, 34, 42, 22] jogos [26, 9, 4, 13, 34, 41, 22] (a tabela da RSSSF fecha com os jogos)
- tabela (Liga) da Wikipédia x jogos — Lokomotiva Zagreb tabela [26, 3, 3, 20, 25, 81, 9] jogos [26, 3, 3, 20, 24, 81, 9] (a tabela da RSSSF fecha com os jogos)

### 1955/56

- tabela (Liga) da Wikipédia x jogos — Radnički Beograd tabela [26, 13, 5, 8, 54, 45, 31] jogos [26, 13, 5, 8, 54, 46, 31] (a tabela da RSSSF fecha com os jogos)
- tabela (Liga) da Wikipédia x jogos — Željezničar Sarajevo tabela [26, 7, 7, 12, 33, 54, 21] jogos [26, 7, 7, 12, 34, 54, 21] (a tabela da RSSSF fecha com os jogos)

### 1956/57

- placar diferente na matriz da Wikipédia — NK Zagreb x Dinamo Zagreb (1956-08-04): RSSSF 1-2, matriz 2-2 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — OFK Beograd x Partizan (1956-08-05): RSSSF 2-5, matriz 1-3 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Partizan x OFK Beograd (1957-03-02): RSSSF 3-1, matriz 5-2 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Dinamo Zagreb x NK Zagreb (1957-03-03): RSSSF 2-2, matriz 2-1 (fica a RSSSF, que fecha melhor com as tabelas)

### 1957/58

- placar diferente na matriz da Wikipédia — NK Zagreb x Spartak Subotica (1957-10-06): RSSSF 0-2, matriz 2-6 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — RNK Split x Partizan (1957-11-24): RSSSF 0-1, matriz 0-2 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — NK Zagreb x Dinamo Zagreb (1957-12-08): RSSSF 1-3, matriz 2-5 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Spartak Subotica x NK Zagreb (1958-03-23): RSSSF 6-2, matriz 2-0 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Partizan x RNK Split (1958-04-09): RSSSF 2-0, matriz 1-0 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Spartak Subotica x OFK Beograd (1958-04-13): RSSSF 5-0, matriz 5-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Dinamo Zagreb x NK Zagreb (1958-04-23): RSSSF 5-2, matriz 3-1 (fica a RSSSF, que fecha melhor com as tabelas)

### 1958/59

- tabela (Liga) da Wikipédia x jogos — Sarajevo tabela [22, 7, 4, 11, 25, 36, 18] jogos [22, 7, 4, 11, 24, 36, 18] (a tabela da RSSSF fecha com os jogos)

### 1959/60

- sem ocorrências

### 1960/61

- sem ocorrências

### 1961/62

- sem ocorrências

### 1962/63

- placar diferente na matriz da Wikipédia — Željezničar Sarajevo x OFK Beograd (1962-11-25): RSSSF 5-1, matriz 5-2 (fica a RSSSF, que fecha melhor com as tabelas)

### 1963/64

- o Vardar, 14º e com a marca de rebaixado, ficou na 1ª divisão por causa do terremoto de Skopje (RSSSF, joeg64.html: "Vardar remained at top level due to the disastrous earthquake destroying the city of Skopje"; Wikipédia, nota da tabela)
- rebaixados (Novi Sad) diferentes da marca das tabelas (Novi Sad, Vardar)

### 1964/65

- placar diferente na matriz da Wikipédia — OFK Beograd x Red Star Belgrade (1964-12-01): RSSSF 1-4, matriz 2-0 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Red Star Belgrade x OFK Beograd (1965-04-25): RSSSF 0-2, matriz 4-1 (fica a RSSSF, que fecha melhor com as tabelas)

### 1965/66

- sem ocorrências

### 1966/67

- 8 jogos de julho no fim da temporada: o ano da data é o do fim (a RSSSF só dá o dia e o mês)

### 1967/68

- placar diferente na matriz da Wikipédia — Proleter Zrenjanin x Vojvodina (1968-04-17): RSSSF 0-0, matriz 2-0 (fica a RSSSF, que fecha melhor com as tabelas)

### 1968/69

- 9 jogos de julho no fim da temporada: o ano da data é o do fim (a RSSSF só dá o dia e o mês)

### 1969/70

- placar diferente na matriz da Wikipédia — Radnički Kragujevac x Olimpija Ljubljana (1945) (1969-12-07): RSSSF 1-0, matriz 0-1 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Olimpija Ljubljana (1945) x Radnički Kragujevac (1970-06-21): RSSSF 1-0, matriz 0-1 (fica a RSSSF, que fecha melhor com as tabelas)

### 1970/71

- placar diferente na matriz da Wikipédia — Partizan x Radnički Kragujevac (1971-05-19): RSSSF 1-1, matriz 1-0 (fica a RSSSF, que fecha melhor com as tabelas)

### 1971/72

- placar diferente na matriz da Wikipédia — Željezničar Sarajevo x Sutjeska Nikšić (1971-11-07): RSSSF 1-0, matriz 1-2 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — OFK Beograd x Vardar (1972-05-10): RSSSF 4-1, matriz 4-0 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Radnički Kragujevac x Sarajevo (1972-04-23): RSSSF 3-0, matriz 3-1 (fica a RSSSF, que fecha melhor com as tabelas)
- tabela (Liga) da RSSSF x jogos — Red Star Belgrade tabela [34, 19, 9, 4, 57, 21, 49] jogos [34, 19, 11, 4, 57, 21, 49] (a tabela da Wikipédia fecha com os jogos)
- tabela (Liga) da RSSSF x jogos — Borac Banja Luka tabela [34, 12, 8, 16, 31, 46, 30] jogos [34, 12, 6, 16, 31, 46, 30] (a tabela da Wikipédia fecha com os jogos)

### 1972/73

- sem ocorrências

### 1973/74

- sem ocorrências

### 1974/75

- placar diferente na matriz da Wikipédia — Sarajevo x Olimpija Ljubljana (1945) (1974-08-25): RSSSF 3-2, matriz 3-1 (fica a RSSSF, que fecha melhor com as tabelas)

### 1975/76

- 19 jogos de julho no fim da temporada: o ano da data é o do fim (a RSSSF só dá o dia e o mês)
- tabela (Liga) da RSSSF x jogos — Velež Mostar tabela [34, 10, 10, 12, 39, 37, 32] jogos [34, 10, 12, 12, 39, 37, 32] (a tabela da Wikipédia fecha com os jogos)

### 1976/77

- sem ocorrências

### 1977/78

- Borac 4-0 Zagreb (1977-08-28): anulado e jogado de novo (RSSSF: "annulled; replayed Mar 29"); fica o novo jogo
- Borac 1-0 Rijeka (1977-09-10): anulado e jogado de novo (RSSSF: "annulled; replayed Apr 19"); fica o novo jogo

### 1978/79

- placar diferente na matriz da Wikipédia — Rijeka x Osijek (1979-03-25): RSSSF 3-3, matriz 3-2 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — NK Zagreb x Budućnost Podgorica (1979-06-03): RSSSF 2-0, matriz 3-0 (fica a RSSSF, que fecha melhor com as tabelas)

### 1979/80

- sem ocorrências

### 1980/81

- sem ocorrências

### 1981/82

- placar diferente na matriz da Wikipédia — Radnički Niš x Hajduk Split (1981-09-20): RSSSF 0-0, matriz 1-0 (fica a RSSSF, que fecha melhor com as tabelas)
- placar diferente na matriz da Wikipédia — Velež Mostar x Osijek (1982-04-11): RSSSF 4-1, matriz 2-0 (fica a RSSSF, que fecha melhor com as tabelas)
- tabela (Liga) da RSSSF x jogos — Teteks tabela [34, 8, 9, 19, 31, 68, 23] jogos [34, 8, 7, 19, 31, 68, 23] (a tabela da Wikipédia fecha com os jogos)

### 1982/83

- sem ocorrências

### 1983/84

- placar diferente na matriz da Wikipédia — Vojvodina x Cibalia (1983-10-16): RSSSF 1-1, matriz 1-0 (fica a RSSSF, que fecha melhor com as tabelas)

### 1984/85

- sem ocorrências

### 1985/86

- campeão oficial: Partizan (a federação mandou repetir a 34ª rodada por suspeita de resultados combinados; o Partizan não jogou e perdeu por W.O. (3-0 para o Željezničar), e a Crvena zvezda ficou com o título e jogou a Copa dos Campeões de 1986/87; em 1987 a Justiça restabeleceu a tabela original, com o Partizan campeão (RSSSF, joegchamp.html, nota [3]; a tabela da Wikipédia é a original))

### 1986/87

- a 2ª tabela da Wikipédia com os mesmos clubes fica fora (a de antes da anulação da punição); vale a 1ª, a oficial
- campeão oficial: Partizan (10 clubes começaram com -6 pontos pelo caso de 1985/86; com eles o Vardar terminou em 1º e jogou a Copa dos Campeões de 1987/88, mas a punição foi anulada depois e o título foi para o Partizan, 1º sem os -6 (RSSSF, joegchamp.html, nota [4]); a classificação fica sem os -6)

### 1987/88

- tabela (Liga) da Wikipédia x jogos — Partizan tabela [34, 17, 10, 7, 62, 37, 44] jogos [34, 16, 11, 7, 61, 37, 43]
- tabela (Liga) da Wikipédia x jogos — Sloboda Tuzla tabela [34, 14, 10, 10, 53, 41, 38] jogos [34, 13, 10, 11, 52, 43, 36]
- tabela (Liga) da Wikipédia x jogos — Vardar tabela [34, 15, 7, 12, 37, 40, 37] jogos [34, 16, 8, 10, 39, 38, 40]
- tabela (Liga) da RSSSF x jogos — Partizan tabela [34, 17, 10, 7, 62, 37, 44] jogos [34, 16, 11, 7, 61, 37, 43]
- tabela (Liga) da RSSSF x jogos — Sloboda Tuzla tabela [34, 14, 10, 10, 53, 41, 38] jogos [34, 13, 10, 11, 52, 43, 36]
- tabela (Liga) da RSSSF x jogos — Vardar tabela [34, 15, 7, 12, 37, 40, 37] jogos [34, 16, 8, 10, 39, 38, 40]
- o critério calculado não reproduz a ordem publicada (Liga): 2 posições (ex.: ['Sloboda Tuzla', 'Vardar'])
- os jogos não fecham com as tabelas publicadas em 3 linhas: a classificação final fica com os números publicados (observação na linha)

### 1988/89

- Budućnost Podgorica x Vardar: a matriz dá os pênaltis ao Vardar (5-6), mas as tabelas dão a disputa ao Budućnost Podgorica: fica o Budućnost Podgorica
- 3 empates sem os pênaltis na matriz da Wikipédia: 3 com o vencedor pela contagem da tabela
- tabela (Liga) da Wikipédia x jogos — Vojvodina tabela [34, 18, 6, 10, 50, 38, 41] jogos [34, 18, 6, 10, 50, 38, 40]
- tabela (Liga) da Wikipédia x jogos — Radnički Niš tabela [34, 14, 7, 13, 42, 35, 31] jogos [34, 14, 7, 13, 42, 36, 31]
- tabela (Liga) da Wikipédia x jogos — Budućnost Podgorica tabela [34, 12, 7, 15, 32, 43, 28] jogos [34, 12, 7, 15, 33, 43, 28]
- tabela (Liga) da Wikipédia x jogos — Spartak Subotica tabela [34, 11, 7, 16, 30, 39, 26] jogos [34, 11, 7, 16, 30, 39, 27]
- tabela (Liga) da RSSSF x jogos — Vojvodina tabela [34, 18, 6, 10, 50, 38, 41] jogos [34, 18, 6, 10, 50, 38, 40]
- tabela (Liga) da RSSSF x jogos — Radnički Niš tabela [34, 14, 7, 13, 42, 35, 31] jogos [34, 14, 7, 13, 42, 36, 31]
- tabela (Liga) da RSSSF x jogos — Budućnost Podgorica tabela [34, 12, 7, 15, 32, 43, 28] jogos [34, 12, 7, 15, 33, 43, 28]
- tabela (Liga) da RSSSF x jogos — Spartak Subotica tabela [34, 11, 7, 16, 30, 39, 26] jogos [34, 11, 7, 16, 30, 39, 27]
- tabela (Liga) da RSSSF x jogos — Željezničar Sarajevo tabela [34, 12, 5, 18, 34, 49, 25] jogos [34, 12, 4, 18, 34, 49, 25] (a tabela da Wikipédia fecha com os jogos)
- tabela (Liga) da RSSSF x jogos — Napredak Kruševac tabela [34, 11, 4, 18, 42, 59, 23] jogos [34, 11, 5, 18, 42, 59, 23] (a tabela da Wikipédia fecha com os jogos)
- o critério calculado não reproduz a ordem publicada (Liga): 2 posições (ex.: ['Sloboda Tuzla', 'Sarajevo'])
- os jogos não fecham com as tabelas publicadas em 2 linhas: a classificação final fica com os números publicados (observação na linha)

### 1989/90

- o Velež Mostar, 17º e com a marca de rebaixado, ficou na 1ª divisão: depois do protesto dele (o Sarajevo x Dinamo de 25/04/1990, interrompido, foi jogado de novo e decidiu a queda), a federação ampliou a 1ª divisão para 19 clubes em 1990/91 (RSSSF, joeg90.html e joeghist.html)
- 1 empates sem os pênaltis na matriz da Wikipédia: 1 com o vencedor pela contagem da tabela
- rebaixados (Vardar) diferentes da marca das tabelas (Vardar, Velež Mostar)

### 1990/91

- 7 empates sem os pênaltis na matriz da Wikipédia: 5 com o vencedor pela contagem da tabela, 2 sem decidir (ex.: Hajduk Split x Rijeka)
- tabela (Liga) da Wikipédia x jogos — Hajduk Split tabela [36, 15, 9, 12, 49, 38, 33] jogos [36, 15, 9, 12, 49, 38, 32]
- tabela (Liga) da Wikipédia x jogos — Rijeka tabela [36, 13, 10, 13, 33, 25, 29] jogos [36, 13, 10, 13, 33, 25, 28]
- tabela (Liga) da RSSSF x jogos — Hajduk Split tabela [36, 15, 9, 12, 49, 38, 33] jogos [36, 15, 9, 12, 49, 38, 32]
- tabela (Liga) da RSSSF x jogos — Rijeka tabela [36, 13, 10, 13, 33, 25, 29] jogos [36, 13, 10, 13, 33, 25, 28]
- o critério calculado não reproduz a ordem publicada (Liga): 6 posições (ex.: ['Proleter Zrenjanin', 'Borac Banja Luka'])
- Dinamo Zagreb não está na temporada seguinte, mas não caiu: saiu antes de 1991/92 para o campeonato croata (RSSSF, joeg92.html: "Before the season, Dinamo Zagreb, Hajduk Split, NK Osijek, NK Rijeka and (newly promoted) NK Zagreb had withdrawn and entered the Croatian championship")
- Hajduk Split não está na temporada seguinte, mas não caiu: saiu antes de 1991/92 para o campeonato croata (RSSSF, joeg92.html: "Before the season, Dinamo Zagreb, Hajduk Split, NK Osijek, NK Rijeka and (newly promoted) NK Zagreb had withdrawn and entered the Croatian championship")
- Osijek não está na temporada seguinte, mas não caiu: saiu antes de 1991/92 para o campeonato croata (RSSSF, joeg92.html: "Before the season, Dinamo Zagreb, Hajduk Split, NK Osijek, NK Rijeka and (newly promoted) NK Zagreb had withdrawn and entered the Croatian championship")
- Olimpija Ljubljana (1945) não está na temporada seguinte, mas não caiu: saiu antes de 1991/92 para o campeonato esloveno (RSSSF, joeg92.html: "Olimpija Ljubljana had withdrawn to enter the new Slovenian championship")
- Rijeka não está na temporada seguinte, mas não caiu: saiu antes de 1991/92 para o campeonato croata (RSSSF, joeg92.html: "Before the season, Dinamo Zagreb, Hajduk Split, NK Osijek, NK Rijeka and (newly promoted) NK Zagreb had withdrawn and entered the Croatian championship")

### 1991/92

- 8 jogos anulados pela matriz da Wikipédia (em itálico; n/p, sem placar, o de campo na observação)
- Budućnost Podgorica x OFK Beograd: a matriz dá os pênaltis ao OFK Beograd (2-3), mas as tabelas dão a disputa ao Budućnost Podgorica: fica o Budućnost Podgorica
- Sarajevo x Partizan: a matriz dá os pênaltis ao Partizan (3-4), mas as tabelas dão a disputa ao Sarajevo: fica o Sarajevo
- Vardar x OFK Beograd: a matriz dá os pênaltis ao OFK Beograd (3-5), mas as tabelas dão a disputa ao Vardar: fica o Vardar
- 7 empates sem os pênaltis na matriz da Wikipédia: 6 com o vencedor pela contagem da tabela, 1 sem decidir (ex.: Željezničar Sarajevo x Sarajevo)
- 30 datas pelos resultados parciais da RSSSF (joeg92.html: só jogos da Crvena zvezda e do Partizan)
- tabela (Liga) da Wikipédia x jogos — Sarajevo tabela [32, 12, 6, 14, 33, 45, 27] jogos [32, 12, 6, 14, 33, 45, 26]
- tabela (Liga) da Wikipédia x jogos — Radnički Niš tabela [33, 12, 5, 16, 37, 48, 26] jogos [33, 12, 5, 16, 37, 45, 26] (a tabela da RSSSF fecha com os jogos)
- tabela (Liga) da Wikipédia x jogos — Velež Mostar tabela [32, 10, 5, 17, 34, 53, 23] jogos [32, 10, 5, 17, 34, 53, 24]
- tabela (Liga) da Wikipédia x jogos — Željezničar Sarajevo tabela [17, 6, 3, 8, 18, 24, 15] jogos [17, 6, 3, 8, 18, 24, 14]
- tabela (Liga) da RSSSF x jogos — Sarajevo tabela [32, 12, 6, 14, 33, 45, 27] jogos [32, 12, 6, 14, 33, 45, 26]
- tabela (Liga) da RSSSF x jogos — Zemun tabela [33, 12, 4, 14, 44, 43, 26] jogos [33, 12, 7, 14, 44, 43, 26] (a tabela da Wikipédia fecha com os jogos)
- tabela (Liga) da RSSSF x jogos — Velež Mostar tabela [32, 10, 5, 17, 34, 53, 23] jogos [32, 10, 5, 17, 34, 53, 24]
- tabela (Liga) da RSSSF x jogos — Željezničar Sarajevo tabela [17, 6, 3, 8, 18, 24, 15] jogos [17, 6, 3, 8, 18, 24, 14]
- o critério calculado não reproduz a ordem publicada (Liga): 6 posições (ex.: ['Sarajevo', 'Zemun'])
- Vardar não está na temporada seguinte, mas não caiu: saiu depois de 1991/92 para o campeonato macedônio (RSSSF, joeg92.html: "as did the Macedonian clubs (Vardar Skopje, Pelister Bitola)")
- Sarajevo não está na temporada seguinte, mas não caiu: saiu depois de 1991/92, com a guerra na Bósnia (RSSSF, joeg92.html: "After the season, the Bosnian teams (Sarajevo, Zeljeznicar, Sloboda, Velez) left the championship")
- Velež Mostar não está na temporada seguinte, mas não caiu: saiu depois de 1991/92, com a guerra na Bósnia (RSSSF, joeg92.html: "After the season, the Bosnian teams (Sarajevo, Zeljeznicar, Sloboda, Velez) left the championship")
- Pelister não está na temporada seguinte, mas não caiu: saiu depois de 1991/92 para o campeonato macedônio (RSSSF, joeg92.html: "as did the Macedonian clubs (Vardar Skopje, Pelister Bitola)")
- Sloboda Tuzla não está na temporada seguinte, mas não caiu: saiu depois de 1991/92, com a guerra na Bósnia (RSSSF, joeg92.html: "After the season, the Bosnian teams (Sarajevo, Zeljeznicar, Sloboda, Velez) left the championship")
- Željezničar Sarajevo não está na temporada seguinte, mas não caiu: saiu depois de 1991/92, com a guerra na Bósnia (RSSSF, joeg92.html: "After the season, the Bosnian teams (Sarajevo, Zeljeznicar, Sloboda, Velez) left the championship")
- rebaixados (—) diferentes da marca das tabelas (Pelister, Sarajevo, Sloboda Tuzla, Vardar, Velež Mostar, Željezničar Sarajevo)

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_yug.py` (identidade 1, Guilherme, 22/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 22/12/2026 (`data/coleta/yug-1/wikipedia/_redirecionamentos.json`): BSK, Metalac e OFK Beograd; Pobeda (1946/47) e Vardar; Građanski Niš e Radnički Niš; Sloga Novi Sad e Vojvodina. Građanski Zagreb e HAŠK separados do Dinamo Zagreb. As chaves dos clubes que já estão noutros cadastros (srb, cro, svn) são as de lá.
- Nas páginas da RSSSF, os nomes com a cidade pelo cadastro (`ALIAS`) e os nomes curtos das rodadas entre os clubes da temporada (`Nomes` no importador).
- As seleções do torneio de 1945 (Srbija, Hrvatska, ..., Jugoslovenska armija) ficam com o país YUG.
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Datas e rodadas de 1987/88 a 1991/92:** só a matriz da Wikipédia (a RSSSF não tem as páginas de 1987/88 e 1988/89, e as de 1989/90 a 1991/92 só têm a tabela); em 1991/92, as datas parciais da RSSSF.
- **Autores dos gols:** só os da RSSSF, de 1927 a 1979/80 (e o torneio de 1945), quando o número de autores fecha com o placar; de 1980/81 a 1991/92, nenhum. Sem minutos, cartões, público e árbitros.
