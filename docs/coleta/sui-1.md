# Campeonato Suíço (1ª divisão) — coleta de dados

Gerado por `python coleta/sui-1/importar.py`. Pacote em `data/coleta/sui-1/pacote/`.

**Edições:** 127, de 1898/99 a 2025/26: os 127 títulos que a federação reconhece.

**Total:** 21965 jogos, 76273 gols, 66 clubes. Autores dos gols e cartões pela ESPN, nas temporadas que ela cobre.

**Hora:** a hora local do jogo, no horário de Zurique (`Europe/Zurich`; PE-T1): 3484 pela ESPN (em UTC), 9011 pelo ogol (no horário de Brasília), convertidas por `coleta/comum-europa/fuso.py`. A ESPN vem na frente; depois, o ogol; depois, o football-data. Conferência: ogol e ESPN dão a mesma hora em 3405 de 3471 jogos; football-data e ESPN dão a mesma hora em 2438 de 2444 jogos; ogol e football-data dão a mesma hora em 2603 de 2657 jogos. 4100 horas do ogol ficam de fora (48 passam da meia-noite no horário local e 4052 caem antes das 08:00 ou depois das 22:59): é a marca de hora desconhecida do ogol. Até 1969/70 o ogol já dá a hora local, e ela fica como vem: com a hora de Brasília, os jogos de inverno, de domingo à tarde, começariam às 18:00 ou depois, antes dos refletores.

**Fontes:**
- RSSSF: página de cada temporada (base dos jogos até 1932/33, com data), lista de campeões e de artilheiros;
- Wikipédia (en): tabelas (ordem oficial, punições, pontos de partida dos grupos finais) e matriz de resultados;
- ogol (zerozero): base dos jogos desde 1933/34, com data, hora e rodada; calendários em `data/cache/ogol-sui-1/`;
- football-data (hora, conferência) e ESPN (autores dos gols e cartões), nas temporadas que cobrem.

**Regras:** cada tabela publicada é comparada com a tabela calculada dos jogos. A ordem da classificação final é a oficial (até 1932/33: o grupo final ou a final, depois os eliminados nos grupos regionais pelos pontos por jogo, o saldo por jogo e os gols pró por jogo da tabela do grupo, D-247 de 26/12/2026; com grupos finais, o grupo do título, depois o de rebaixamento, depois a fase regular). Pontos 2-1-0 até 1994/95 e 3-1-0 depois. Rebaixado = clube que não está na 1ª divisão na temporada seguinte (antes de 1923/24, a marca da tabela). O grupo de acesso e rebaixamento com clubes da 2ª divisão (1987/88 a 2002/03) fica de fora.

**Desempate:** o critério calculado que reproduz a ordem oficial (média de gols em 146 tabelas, saldo em 86, confronto direto em 8).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1898/99 | 9 | 9 | 40 | 0 | 0 / 0 | Anglo-American Zürich | — |
| 1899/00 | 7 | 23 | 85 | 0 | 1 / 1 | Grasshopper | — |
| 1900/01 | 10 | 43 | 198 | 0 | 0 / 2 | Grasshopper | — |
| 1901/02 | 14 | 51 | 290 | 0 | 2 / 2 | Zürich | — |
| 1902/03 | 15 | 57 | 253 | 0 | 3 / 1 | Young Boys | — |
| 1903/04 | 15 | 66 | 287 | 0 | 3 / 1 | St. Gallen | — |
| 1904/05 | 16 | 75 | 323 | 0 | 2 / 2 | Grasshopper | — |
| 1905/06 | 15 | 45 | 198 | 0 | 4 / 1 | Winterthur | — |
| 1906/07 | 16 | 76 | 373 | 0 | 3 / 1 | Servette | — |
| 1907/08 | 15 | 99 | 504 | 0 | 2 / 0 | Winterthur | — |
| 1908/09 | 15 | 99 | 572 | 0 | 0 / 2 | Young Boys | — |
| 1909/10 | 19 | 99 | 512 | 0 | 3 / 1 | Young Boys | — |
| 1910/11 | 21 | 131 | 699 | 0 | 1 / 3 | Young Boys | — |
| 1911/12 | 23 | 159 | 751 | 0 | 1 / 3 | Aarau | — |
| 1912/13 | 23 | 157 | 777 | 0 | 2 / 2 | Lausanne-Sport | — |
| 1913/14 | 23 | 157 | 795 | 0 | 1 / 3 | Aarau | — |
| 1914/15 | 16 | 53 | 274 | 0 | 3 / 1 | Brühl St. Gallen | — |
| 1915/16 | 21 | 131 | 677 | 0 | 2 / 2 | Neuchâtel Xamax | — |
| 1916/17 | 23 | 157 | 754 | 0 | 2 / 2 | Winterthur | — |
| 1917/18 | 23 | 157 | 727 | 0 | 2 / 2 | Servette | — |
| 1918/19 | 24 | 153 | 583 | 0 | 1 / 3 | Étoile-Sporting | — |
| 1919/20 | 24 | 173 | 640 | 0 | 2 / 2 | Young Boys | — |
| 1920/21 | 24 | 173 | 592 | 0 | 2 / 2 | Grasshopper | — |
| 1921/22 | 24 | 172 | 548 | 0 | 3 / 1 | Servette | — |
| 1923/24 | 27 | 223 | 720 | 0 | 2 / 2 | Zürich | — |
| 1924/25 | 27 | 220 | 734 | 0 | 3 / 1 | Servette | — |
| 1925/26 | 27 | 220 | 856 | 0 | 2 / 2 | Servette | — |
| 1926/27 | 27 | 220 | 859 | 0 | 2 / 2 | Grasshopper | — |
| 1927/28 | 27 | 224 | 857 | 0 | 2 / 2 | Grasshopper | — |
| 1928/29 | 27 | 219 | 971 | 0 | 3 / 1 | Young Boys | — |
| 1929/30 | 27 | 228 | 921 | 0 | 4 / 0 | Servette | — |
| 1930/31 | 33 | 286 | 1257 | 0 | 4 / 0 | Grasshopper | — |
| 1931/32 | 19 | 153 | 600 | 0 | 1 / 2 | Lausanne-Sport | — |
| 1932/33 | 17 | 121 | 524 | 0 | 1 / 2 | Servette | — |
| 1933/34 | 16 | 240 | 1078 | 0 | 2 / 0 | Servette | — |
| 1934/35 | 14 | 182 | 688 | 0 | 2 / 0 | Lausanne-Sport | — |
| 1935/36 | 14 | 182 | 702 | 0 | 2 / 0 | Lausanne-Sport | — |
| 1936/37 | 13 | 156 | 643 | 0 | 2 / 0 | Grasshopper | — |
| 1937/38 | 12 | 132 | 455 | 0 | 2 / 0 | Lugano | — |
| 1938/39 | 12 | 132 | 379 | 0 | 1 / 1 | Grasshopper | — |
| 1939/40 | 12 | 132 | 463 | 0 | 2 / 0 | Servette | — |
| 1940/41 | 12 | 132 | 445 | 0 | 2 / 0 | Lugano | — |
| 1941/42 | 14 | 184 | 658 | 0 | 2 / 0 | Grasshopper | — |
| 1942/43 | 14 | 182 | 630 | 0 | 1 / 0 | Grasshopper | — |
| 1943/44 | 14 | 182 | 555 | 0 | 2 / 0 | Lausanne-Sport | — |
| 1944/45 | 14 | 182 | 602 | 0 | 2 / 0 | Grasshopper | — |
| 1945/46 | 14 | 182 | 573 | 0 | 2 / 0 | Servette | — |
| 1946/47 | 14 | 182 | 624 | 0 | 2 / 0 | Biel-Bienne | — |
| 1947/48 | 14 | 182 | 699 | 0 | 2 / 0 | Bellinzona | — |
| 1948/49 | 14 | 182 | 624 | 0 | 2 / 0 | Lugano | — |
| 1949/50 | 14 | 182 | 675 | 0 | 2 / 0 | Servette | — |
| 1950/51 | 14 | 182 | 697 | 0 | 2 / 0 | Lausanne-Sport | — |
| 1951/52 | 14 | 182 | 736 | 0 | 2 / 0 | Grasshopper | — |
| 1952/53 | 14 | 182 | 684 | 0 | 2 / 0 | Basel | — |
| 1953/54 | 14 | 182 | 775 | 0 | 2 / 0 | La Chaux-de-Fonds | — |
| 1954/55 | 14 | 182 | 743 | 0 | 2 / 0 | La Chaux-de-Fonds | — |
| 1955/56 | 14 | 182 | 674 | 0 | 2 / 0 | Grasshopper | — |
| 1956/57 | 14 | 183 | 678 | 0 | 2 / 0 | Young Boys | — |
| 1957/58 | 14 | 183 | 728 | 0 | 2 / 0 | Young Boys | — |
| 1958/59 | 14 | 182 | 689 | 0 | 2 / 0 | Young Boys | — |
| 1959/60 | 14 | 182 | 726 | 0 | 2 / 0 | Young Boys | — |
| 1960/61 | 14 | 182 | 726 | 0 | 2 / 0 | Servette | — |
| 1961/62 | 14 | 182 | 741 | 0 | 2 / 0 | Servette | — |
| 1962/63 | 14 | 182 | 693 | 0 | 2 / 0 | Zürich | — |
| 1963/64 | 14 | 182 | 742 | 0 | 1 / 0 | La Chaux-de-Fonds | — |
| 1964/65 | 14 | 182 | 587 | 0 | 2 / 0 | Lausanne-Sport | — |
| 1965/66 | 14 | 182 | 706 | 0 | 2 / 0 | Zürich | — |
| 1966/67 | 14 | 183 | 617 | 0 | 2 / 0 | Basel | — |
| 1967/68 | 14 | 185 | 601 | 0 | 3 / 0 | Zürich | — |
| 1968/69 | 14 | 182 | 612 | 0 | 2 / 0 | Basel | — |
| 1969/70 | 14 | 182 | 577 | 0 | 2 / 0 | Basel | — |
| 1970/71 | 14 | 184 | 602 | 0 | 2 / 0 | Grasshopper | — |
| 1971/72 | 14 | 182 | 548 | 0 | 0 / 2 | Basel | — |
| 1972/73 | 14 | 182 | 510 | 0 | 2 / 0 | Basel | — |
| 1973/74 | 14 | 182 | 549 | 0 | 2 / 0 | Zürich | — |
| 1974/75 | 14 | 182 | 599 | 0 | 2 / 0 | Zürich | — |
| 1975/76 | 14 | 182 | 562 | 0 | 2 / 0 | Zürich | — |
| 1976/77 | 12 | 193 | 642 | 0 | 4 / 0 | Basel | — |
| 1977/78 | 12 | 192 | 599 | 0 | 4 / 0 | Grasshopper | — |
| 1978/79 | 12 | 192 | 584 | 0 | 0 / 4 | Servette | — |
| 1979/80 | 14 | 212 | 693 | 0 | 2 / 0 | Basel | — |
| 1980/81 | 14 | 182 | 531 | 0 | 2 / 0 | Zürich | — |
| 1981/82 | 16 | 240 | 772 | 0 | 2 / 0 | Grasshopper | — |
| 1982/83 | 16 | 240 | 776 | 0 | 2 / 0 | Grasshopper | — |
| 1983/84 | 16 | 241 | 773 | 0 | 2 / 0 | Grasshopper | — |
| 1984/85 | 16 | 240 | 768 | 0 | 2 / 0 | Servette | — |
| 1985/86 | 16 | 240 | 792 | 0 | 2 / 0 | Young Boys | — |
| 1986/87 | 16 | 240 | 800 | 0 | 1 / 0 | Neuchâtel Xamax | — |
| 1987/88 | 12 | 188 | 582 | 0 | 3 / 0 | Neuchâtel Xamax | — |
| 1988/89 | 12 | 188 | 553 | 0 | 3 / 0 | Luzern | — |
| 1989/90 | 12 | 188 | 513 | 0 | 3 / 0 | Grasshopper | — |
| 1990/91 | 12 | 188 | 477 | 0 | 3 / 0 | Grasshopper | — |
| 1991/92 | 12 | 188 | 505 | 0 | 3 / 0 | Sion | — |
| 1992/93 | 12 | 188 | 453 | 0 | 3 / 0 | Aarau | — |
| 1993/94 | 12 | 188 | 496 | 0 | 3 / 0 | Servette | — |
| 1994/95 | 12 | 188 | 495 | 0 | 3 / 0 | Grasshopper | — |
| 1995/96 | 12 | 188 | 494 | 0 | 3 / 0 | Grasshopper | — |
| 1996/97 | 12 | 188 | 480 | 0 | 2 / 1 | Sion | — |
| 1997/98 | 12 | 188 | 579 | 0 | 3 / 0 | Grasshopper | — |
| 1998/99 | 12 | 188 | 528 | 0 | 3 / 0 | Servette | — |
| 1999/00 | 12 | 188 | 556 | 0 | 3 / 0 | St. Gallen | — |
| 2000/01 | 12 | 188 | 567 | 0 | 3 / 0 | Grasshopper | — |
| 2001/02 | 12 | 188 | 589 | 0 | 3 / 0 | Basel | — |
| 2002/03 | 12 | 188 | 634 | 0 | 3 / 0 | Grasshopper | Luzern -2 pontos |
| 2003/04 | 10 | 180 | 587 | 0 | 2 / 0 | Basel | — |
| 2004/05 | 10 | 162 | 505 | 0 | 1 / 0 | Basel | Servette -3 pontos |
| 2005/06 | 10 | 180 | 518 | 0 | 2 / 0 | Zürich | — |
| 2006/07 | 10 | 180 | 470 | 268 | 2 / 0 | Zürich | — |
| 2007/08 | 10 | 180 | 522 | 440 | 2 / 0 | Basel | — |
| 2008/09 | 10 | 180 | 540 | 529 | 2 / 0 | Zürich | — |
| 2009/10 | 10 | 180 | 599 | 592 | 2 / 0 | Basel | — |
| 2010/11 | 10 | 180 | 537 | 508 | 2 / 0 | Basel | — |
| 2011/12 | 10 | 162 | 425 | 2 | 0 / 1 | Basel | Sion -36 pontos |
| 2012/13 | 10 | 180 | 462 | 0 | 2 / 0 | Basel | — |
| 2013/14 | 10 | 180 | 520 | 0 | 2 / 0 | Basel | — |
| 2014/15 | 10 | 180 | 517 | 126 | 2 / 0 | Basel | — |
| 2015/16 | 10 | 180 | 566 | 526 | 2 / 0 | Basel | — |
| 2016/17 | 10 | 180 | 582 | 534 | 2 / 0 | Basel | — |
| 2017/18 | 10 | 180 | 542 | 532 | 2 / 0 | Young Boys | — |
| 2018/19 | 10 | 180 | 551 | 544 | 2 / 0 | Young Boys | — |
| 2019/20 | 10 | 180 | 541 | 541 | 2 / 0 | Young Boys | — |
| 2020/21 | 10 | 180 | 515 | 515 | 2 / 0 | Young Boys | — |
| 2021/22 | 10 | 180 | 585 | 585 | 2 / 0 | Zürich | — |
| 2022/23 | 10 | 180 | 537 | 534 | 2 / 0 | Young Boys | — |
| 2023/24 | 12 | 228 | 646 | 646 | 1 / 0 | Young Boys | — |
| 2024/25 | 12 | 228 | 679 | 673 | 1 / 0 | Basel | — |
| 2025/26 | 12 | 228 | 750 | 137 | 1 / 0 | Thun | — |

## Conferência e ocorrências, temporada a temporada

### 1898/99

- Old Boys Basel x Lausanne FC (1899-03-05): W.O. sem placar na RSSSF; fora do pacote
- Old Boys Basel x Basel (1898-12-18): fica 2-1 (protesto do Old Boys: o 2º gol do Basel foi com a mão; a federação deu 2-1 (em campo, 2-2 na prorrogação))

### 1899/00

- tabela (Leste) da Wikipédia x jogos — Anglo-American Zürich tabela [8, 3, 0, 5, 9, 21, 6] jogos [8, 3, 0, 5, 9, 19, 6]
- tabela (Leste) da Wikipédia x jogos — Old Boys Basel tabela [8, 2, 1, 5, 12, 19, 5] jogos [8, 2, 1, 5, 10, 19, 5]

### 1900/01

- Grasshopper x FC Bern (1901-03-31, 2-0): protesto e jogado de novo ("Protest; Replayed"); fica o jogo refeito
- tabela (Leste) da Wikipédia x jogos — Zürich tabela [10, 8, 1, 1, 42, 12, 17] jogos [10, 8, 1, 1, 42, 14, 17]
- tabela (Leste) da Wikipédia x jogos — Fortuna Basel tabela [10, 1, 0, 9, 6, 35, 2] jogos [10, 1, 0, 9, 6, 33, 2]
- tabela (Oeste) da Wikipédia x jogos — FC Bern tabela [6, 5, 0, 1, 16, 2, 10] jogos [6, 5, 0, 1, 16, 12, 10]
- tabela (Oeste) da Wikipédia x jogos — Servette tabela [6, 2, 0, 4, 10, 11, 4] jogos [6, 2, 0, 4, 10, 14, 4]
- tabela (Oeste) da Wikipédia x jogos — FC Neuchâtel tabela [6, 2, 0, 4, 7, 13, 4] jogos [6, 2, 0, 4, 7, 10, 4]

### 1901/02

- Excelsior Basel x Old Boys Basel (1901-11-24, 0-7): fora do pacote, o resultado não valeu: o Excelsior foi desclassificado depois de 4 rodadas (decisão da ASF de 02/12/1901)
- Excelsior Basel x Old Boys Basel (1902-03-16): não disputado na RSSSF; fora do pacote
- Excelsior Basel x Fortuna Basel (1902-03-16): não disputado na RSSSF; fora do pacote
- Excelsior Basel x Young Boys (1902-03-16): não disputado na RSSSF; fora do pacote
- Basel x Excelsior Basel (1902-03-16): não disputado na RSSSF; fora do pacote
- tabela (Leste) da Wikipédia x jogos — Zürich tabela [8, 8, 0, 0, 65, 9, 16] jogos [8, 8, 0, 0, 64, 9, 16]
- tabela (Leste) da Wikipédia x jogos — Grasshopper tabela [8, 6, 0, 2, 46, 15, 12] jogos [8, 6, 0, 2, 46, 14, 12]
- tabela (Centro) da Wikipédia x jogos — Young Boys tabela [7, 5, 1, 1, 26, 8, 11] jogos [7, 5, 1, 1, 28, 10, 11]
- tabela (Centro) da Wikipédia x jogos — Basel tabela [7, 5, 0, 2, 15, 7, 10] jogos [7, 5, 0, 2, 17, 9, 10]
- tabela (Centro) da Wikipédia x jogos — Old Boys Basel tabela [7, 4, 1, 2, 27, 6, 9] jogos [7, 4, 1, 2, 22, 6, 9]
- tabela (Centro) da Wikipédia x jogos — Fortuna Basel tabela [7, 1, 0, 6, 15, 49, 2] jogos [7, 1, 0, 6, 12, 26, 2]
- 16 jogos (Centro) para 5 clubes (esperados 20)
- 3 jogos para 3 clubes (esperados 6)

### 1902/03

- Blue Stars St. Gallen x Winterthur (1903-03-08): não disputado na RSSSF; fora do pacote
- Winterthur x St. Gallen (1903-03-08): não disputado na RSSSF; fora do pacote
- Winterthur x Grasshopper (1903-03-08): não disputado na RSSSF; fora do pacote
- Winterthur x International Zürich (1903-03-08): não disputado na RSSSF; fora do pacote
- FC Bern x Fortuna Basel (1903-03-08): não disputado na RSSSF; fora do pacote
- Fortuna Basel x Young Boys (1903-03-08): não disputado na RSSSF; fora do pacote
- Old Boys Basel x Fortuna Basel (1903-03-08): não disputado na RSSSF; fora do pacote
- Zürich x FC Neuchâtel (None): não disputado na RSSSF; fora do pacote
- nenhum critério calculado reproduz a ordem oficial (Leste); o mais próximo (media) difere em 2 posições (ex.: ['International Zürich', 'Winterthur'])
- 26 jogos (Leste) para 6 clubes (esperados 30)
- 17 jogos (Centro) para 5 clubes (esperados 20)
- tabela (Oeste) da Wikipédia x jogos — FC Neuchâtel tabela [6, 4, 0, 2, 17, 8, 8] jogos [6, 4, 2, 0, 17, 8, 10]
- 2 jogos para 3 clubes (esperados 6)

### 1903/04

- tabela (Centro) da Wikipédia x jogos — Old Boys Basel tabela [10, 8, 1, 1, 41, 11, 17] jogos [10, 8, 1, 1, 39, 11, 17]
- tabela (Centro) da Wikipédia x jogos — Fortuna Basel tabela [10, 0, 0, 10, 4, 32, 0] jogos [10, 0, 0, 10, 4, 30, 0]
- 3 jogos para 3 clubes (esperados 6)

### 1904/05

- Servette x Lausanne-Sport (1904-11-20, 0-1): jogo anulado, jogo interrompido e jogado de novo ("Abd at 75'; Annuled; Replayed Feb 26"); fica o jogo refeito
- tabela (Oeste) da Wikipédia x jogos — La Chaux-de-Fonds tabela [8, 7, 0, 1, 24, 10, 14] jogos [8, 7, 0, 1, 27, 10, 14]
- tabela (Oeste) da Wikipédia x jogos — Lausanne-Sport tabela [8, 7, 0, 1, 31, 6, 14] jogos [8, 7, 0, 1, 24, 7, 14]
- tabela (Oeste) da Wikipédia x jogos — Urania Genève tabela [8, 0, 2, 6, 4, 30, 2] jogos [8, 0, 2, 6, 4, 25, 2]
- tabela da Wikipédia x jogos — Grasshopper tabela [2, 2, 0, 0, 4, 1, 4] jogos [2, 2, 0, 0, 4, 2, 4]
- 3 jogos para 3 clubes (esperados 6)

### 1905/06

- Urania Genève x Servette (1906-03-18, 0-5): jogo anulado e jogado de novo ("Annuled; Replayed Apr 1st"); fica o jogo refeito
- Blue Stars St. Gallen x St. Gallen (1905-11-05): W.O. a favor do St. Gallen (0-3), a direção que fecha com a tabela do grupo
- tabela (Oeste) da Wikipédia x jogos — Servette tabela [6, 4, 2, 0, 17, 5, 10] jogos [5, 3, 2, 0, 12, 5, 8]
- tabela (Oeste) da Wikipédia x jogos — Lausanne-Sport tabela [6, 3, 2, 1, 16, 7, 8] jogos [6, 3, 2, 1, 16, 8, 8]
- tabela (Oeste) da Wikipédia x jogos — Urania Genève tabela [6, 0, 0, 6, 5, 32, 0] jogos [5, 0, 0, 5, 6, 27, 0]
- 11 jogos (Oeste) para 4 clubes (esperados 12)
- 3 jogos para 3 clubes (esperados 6)

### 1906/07

- St. Gallen x Zürich (None): não disputado na RSSSF; fora do pacote
- Aarau x FC Bern (1906-12-16, 2-7): jogo anulado, protesto e jogado de novo ("Protest; Annuled, Replayed April 7"); fica o jogo refeito
- La Chaux-de-Fonds x Servette (1906-10-28, 3-1): jogo anulado e jogado de novo ("Annuled; Replayed April 7"); fica o jogo refeito
- Servette x Lausanne-Sport (1906-11-11, 2-1): jogo anulado e jogado de novo ("Annuled; Replayed March 3"); fica o jogo refeito
- Servette x La Chaux-de-Fonds (1906-12-09, 1-3): jogo anulado e jogado de novo ("Annuled; Replayed March 24"); fica o jogo refeito
- Lausanne-Sport x Servette (1907-03-10, 0-0): jogo anulado e jogado de novo ("Annuled; Replayed April 14"); fica o jogo refeito
- nenhum critério calculado reproduz a ordem oficial (Leste); o mais próximo (media) difere em 2 posições (ex.: ['Young Fellows Juventus', 'Winterthur'])
- 29 jogos (Leste) para 6 clubes (esperados 30)
- tabela (Oeste) da Wikipédia x jogos — Neuchâtel Xamax tabela [8, 5, 1, 2, 16, 8, 11] jogos [8, 5, 1, 2, 17, 9, 11]
- tabela (Oeste) da Wikipédia x jogos — Urania Genève tabela [8, 0, 2, 6, 12, 31, 2] jogos [8, 0, 2, 6, 11, 30, 2]
- 3 jogos para 3 clubes (esperados 6)

### 1907/08

- Servette x Young Boys (1908-05-17, 2-1): jogo interrompido e jogado de novo ("abd at 72'; Replayed May 28"); fica o jogo refeito

### 1908/09

- Lausanne-Sport x La Chaux-de-Fonds (1908-12-20, 0-2): jogo anulado e jogado de novo ("Annuled; Replayed May 23,1909"); fica o jogo refeito
- tabela (Leste) da Wikipédia x jogos — Winterthur tabela [14, 11, 3, 0, 59, 17, 25] jogos [14, 11, 3, 0, 58, 17, 25]
- tabela (Leste) da Wikipédia x jogos — Old Boys Basel tabela [14, 8, 2, 4, 51, 44, 18] jogos [14, 8, 2, 4, 51, 43, 18]
- tabela (Oeste) da Wikipédia x jogos — La Chaux-de-Fonds tabela [12, 8, 0, 4, 35, 16, 16] jogos [12, 8, 0, 4, 38, 16, 16]
- tabela (Oeste) da Wikipédia x jogos — Neuchâtel Xamax tabela [12, 7, 0, 5, 35, 22, 14] jogos [12, 7, 0, 5, 36, 23, 14]
- tabela (Oeste) da Wikipédia x jogos — Servette tabela [12, 6, 1, 5, 35, 36, 13] jogos [12, 6, 1, 5, 36, 37, 13]
- tabela (Oeste) da Wikipédia x jogos — Lausanne-Sport tabela [12, 2, 0, 10, 16, 45, 4] jogos [12, 2, 0, 10, 16, 48, 4]

### 1909/10

- Young Fellows Juventus x Grasshopper (1910-05-22): não disputado na RSSSF; fora do pacote
- Grasshopper x St. Gallen (1910-05-22): não disputado na RSSSF; fora do pacote
- Grasshopper x Zürich (1910-05-22): não disputado na RSSSF; fora do pacote
- Aarau x Grasshopper (1910-05-22): não disputado na RSSSF; fora do pacote
- Grasshopper x Winterthur (1910-05-22): não disputado na RSSSF; fora do pacote
- Grasshopper x Baden (1910-05-22): não disputado na RSSSF; fora do pacote
- 36 jogos (Leste) para 7 clubes (esperados 42)
- tabela (Oeste) da Wikipédia x jogos — La Chaux-de-Fonds tabela [10, 3, 3, 4, 30, 34, 9] jogos [10, 3, 3, 4, 29, 34, 9]
- tabela (Oeste) da Wikipédia x jogos — Lausanne-Sport tabela [10, 3, 3, 4, 20, 33, 9] jogos [10, 3, 3, 4, 21, 33, 9]
- 3 jogos para 3 clubes (esperados 6)

### 1910/11

- Fribourg x Biel-Bienne (1911-03-12, 2-4): jogo anulado e jogado de novo ("Annuled; Replayed April 30"); fica o jogo refeito
- tabela (Leste) da Wikipédia x jogos — Young Fellows Juventus tabela [12, 5, 0, 7, 25, 35, 10] jogos [12, 5, 0, 7, 24, 35, 10]
- tabela (Leste) da Wikipédia x jogos — Luzern tabela [12, 1, 0, 11, 6, 52, 2] jogos [12, 1, 0, 11, 6, 51, 2]
- nenhum critério calculado reproduz a ordem oficial (Leste); o mais próximo (media) difere em 2 posições (ex.: ['Zürich', 'Winterthur'])
- tabela (Centro) da Wikipédia x jogos — Young Boys tabela [12, 10, 2, 0, 45, 10, 22] jogos [12, 10, 2, 0, 44, 11, 22]
- tabela (Centro) da Wikipédia x jogos — Biel-Bienne tabela [12, 4, 3, 5, 28, 39, 11] jogos [12, 3, 4, 5, 25, 38, 10]
- tabela (Centro) da Wikipédia x jogos — Old Boys Basel tabela [12, 2, 3, 7, 27, 42, 7] jogos [12, 2, 3, 7, 28, 41, 7]
- tabela (Centro) da Wikipédia x jogos — Fribourg tabela [12, 2, 0, 10, 17, 51, 4] jogos [12, 2, 1, 9, 16, 48, 5]
- tabela da Wikipédia x jogos — Zürich tabela [2, 1, 0, 1, 2, 2, 2] jogos [2, 1, 0, 1, 2, 1, 2]
- tabela da Wikipédia x jogos — Servette tabela [2, 0, 0, 2, 2, 6, 0] jogos [2, 0, 0, 2, 1, 6, 0]
- 3 jogos para 3 clubes (esperados 6)

### 1911/12

- Young Fellows Juventus x Brühl St. Gallen (1911-11-26, 0-1): protesto e jogado de novo ("Protest; Replayed March 24"); fica o jogo refeito
- Zürich x Brühl St. Gallen (1912-02-25, 3-3): protesto e jogado de novo ("Protest; Replayed April 21"); fica o jogo refeito
- Luzern x Baden (1912-03-17, 2-2): protesto e jogado de novo ("Protest; Replayed April 14"); fica o jogo refeito
- tabela (Leste) da Wikipédia x jogos — Brühl St. Gallen tabela [14, 10, 2, 2, 56, 28, 22] jogos [14, 10, 2, 2, 55, 27, 22]
- tabela (Leste) da Wikipédia x jogos — Young Fellows Juventus tabela [14, 7, 0, 7, 40, 30, 14] jogos [14, 7, 0, 7, 39, 29, 14]
- tabela (Centro) da Wikipédia x jogos — Young Boys tabela [14, 6, 0, 8, 31, 25, 12] jogos [15, 7, 1, 7, 40, 24, 15]
- tabela (Centro) da Wikipédia x jogos — Basel tabela [14, 5, 2, 7, 30, 34, 12] jogos [15, 5, 2, 8, 30, 41, 12]
- tabela (Centro) da Wikipédia x jogos — FC Bern tabela [14, 4, 2, 8, 21, 38, 10] jogos [14, 3, 3, 8, 20, 40, 9]
- 57 jogos (Centro) para 8 clubes (esperados 56)
- tabela (Oeste) da Wikipédia x jogos — Urania Genève tabela [12, 6, 3, 3, 25, 18, 15] jogos [12, 5, 3, 4, 25, 23, 13]
- tabela (Oeste) da Wikipédia x jogos — Yverdon-Sport tabela [12, 1, 1, 10, 15, 53, 3] jogos [12, 2, 1, 9, 20, 53, 5]
- 3 jogos para 3 clubes (esperados 6)

### 1912/13

- Zürich x Aarau (1912-12-22, 2-4): jogo anulado, protesto e jogado de novo ("Protest; Annuled, Replayed March 2"); fica o jogo refeito
- Young Fellows Juventus x St. Gallen (1913-01-12, 1-1): jogo interrompido e jogado de novo ("abd at 75'; Replayed March 16"); fica o jogo refeito
- Biel-Bienne x Étoile-Sporting (1912-11-10, 0-2): jogo interrompido e jogado de novo ("Abd in 2nd ht; Replayed Dec 8"); fica o jogo refeito
- Aarau x Lausanne-Sport (1913-04-20, 5-4): protesto e jogado de novo ("Protest; Replayed June 8"); fica o jogo refeito
- seção da RSSSF com clube de fora da 1ª divisão, fora do pacote (3 jogos): Play-off for Relegation (ex.: FC Luzern x Blue Stars ZH)
- tabela (Centro) da Wikipédia x jogos — Old Boys Basel tabela [14, 9, 2, 3, 43, 29, 20] jogos [14, 9, 2, 3, 44, 29, 20]
- tabela (Centro) da Wikipédia x jogos — FC Bern tabela [14, 6, 2, 6, 43, 38, 14] jogos [14, 6, 2, 6, 43, 39, 14]
- tabela (Oeste) da Wikipédia x jogos — Lausanne-Sport tabela [12, 7, 4, 1, 34, 12, 18] jogos [12, 7, 4, 1, 33, 12, 18]
- tabela (Oeste) da Wikipédia x jogos — Urania Genève tabela [12, 2, 1, 9, 13, 39, 5] jogos [12, 2, 1, 9, 13, 38, 5]
- 3 jogos para 3 clubes (esperados 6)

### 1913/14

- Nordstern Basel x FC Bern (1914-03-29, 2-0): jogo anulado, protesto e jogado de novo ("Protest; Annuled, Replayed June 7"); fica o jogo refeito
- Old Boys Basel x Biel-Bienne (1914-04-19, 2-1): jogo anulado, protesto e jogado de novo ("Protest; Annuled, Replayed June 21"); fica o jogo refeito
- seção da RSSSF fora do campeonato (2 jogos): Play-off for Relegation in Serie B
- seção da RSSSF fora do campeonato (2 jogos): Play-off for Promotion/Relegation - Serie A/B
- tabela (Leste) da Wikipédia x jogos — St. Gallen tabela [14, 8, 3, 3, 30, 22, 19] jogos [14, 8, 3, 3, 33, 22, 19]
- tabela (Leste) da Wikipédia x jogos — Young Fellows Juventus tabela [14, 3, 2, 9, 25, 36, 8] jogos [14, 3, 2, 9, 21, 35, 8]
- tabela (Centro) da Wikipédia x jogos — Basel tabela [14, 9, 1, 4, 63, 33, 19] jogos [14, 9, 1, 4, 62, 33, 19]
- tabela (Centro) da Wikipédia x jogos — FC Bern tabela [14, 9, 1, 4, 40, 32, 19] jogos [14, 9, 1, 4, 39, 32, 19]
- tabela (Centro) da Wikipédia x jogos — Étoile-Sporting tabela [14, 7, 1, 6, 34, 34, 15] jogos [14, 7, 1, 6, 36, 35, 15]
- tabela (Centro) da Wikipédia x jogos — Biel-Bienne tabela [14, 5, 2, 7, 33, 34, 12] jogos [14, 5, 2, 7, 34, 35, 12]
- tabela (Centro) da Wikipédia x jogos — La Chaux-de-Fonds tabela [14, 3, 2, 9, 26, 57, 8] jogos [14, 3, 2, 9, 27, 56, 8]
- tabela (Centro) da Wikipédia x jogos — Old Boys Basel tabela [14, 2, 2, 10, 21, 47, 6] jogos [14, 2, 2, 10, 20, 47, 6]
- tabela (Oeste) da Wikipédia x jogos — Lausanne-Sport tabela [12, 8, 2, 2, 51, 15, 18] jogos [12, 8, 2, 2, 48, 15, 18]
- tabela (Oeste) da Wikipédia x jogos — Servette tabela [12, 8, 0, 4, 54, 25, 16] jogos [12, 8, 0, 4, 50, 22, 16]
- tabela (Oeste) da Wikipédia x jogos — Fribourg tabela [12, 6, 1, 5, 30, 30, 13] jogos [12, 6, 1, 5, 32, 33, 13]
- tabela (Oeste) da Wikipédia x jogos — Urania Genève tabela [12, 4, 0, 8, 20, 42, 8] jogos [12, 4, 0, 8, 20, 37, 8]
- 3 jogos para 3 clubes (esperados 6)

### 1914/15

- FC Bern x Étoile-Sporting (1914-12-27, 1-2): jogo anulado e jogado de novo ("Annuled; Replayed Feb 28"); fica o jogo refeito
- tabela (Centro II) da Wikipédia x jogos — Étoile-Sporting tabela [6, 3, 1, 2, 18, 9, 7] jogos [6, 3, 1, 2, 19, 10, 7]

### 1915/16

- FC Bern x Old Boys Basel (1915-10-31, 2-3): jogo anulado, protesto e jogado de novo ("Protest; Annuled; Replayed Feb 13"); fica o jogo refeito
- Basel x Young Boys (1916-01-30, 1-1): protesto e jogado de novo ("Protest; Replayed May 21"); fica o jogo refeito
- FC Bern x Old Boys Basel (1916-02-13, 2-1): jogo anulado, protesto e jogado de novo ("Protest; Annuled; Replayed June 4"); fica o jogo refeito
- tabela (Grupo 2) da Wikipédia x jogos — Old Boys Basel tabela [14, 9, 3, 2, 47, 31, 21] jogos [13, 8, 3, 2, 43, 28, 19]
- tabela (Grupo 2) da Wikipédia x jogos — FC Bern tabela [14, 9, 2, 3, 41, 23, 20] jogos [13, 9, 2, 2, 38, 19, 20]
- tabela (Grupo 2) da Wikipédia x jogos — La Chaux-de-Fonds tabela [14, 6, 1, 7, 23, 32, 13] jogos [14, 6, 1, 7, 24, 32, 13]
- tabela (Grupo 2) da Wikipédia x jogos — Nordstern Basel tabela [14, 2, 0, 12, 16, 61, 4] jogos [14, 2, 0, 12, 16, 62, 4]
- nenhum critério calculado reproduz a ordem oficial (Grupo 2); o mais próximo (media) difere em 2 posições (ex.: ['Old Boys Basel', 'FC Bern'])
- 55 jogos (Grupo 2) para 8 clubes (esperados 56)
- tabela (Oeste) da Wikipédia x jogos — Lausanne-Sport tabela [10, 7, 0, 3, 31, 21, 14] jogos [10, 7, 0, 3, 33, 21, 14]
- tabela (Oeste) da Wikipédia x jogos — Montreux Narcisse tabela [10, 1, 2, 7, 21, 37, 4] jogos [10, 1, 2, 7, 21, 38, 4]
- tabela (Oeste) da Wikipédia x jogos — Urania Genève tabela [10, 1, 2, 7, 13, 38, 4] jogos [10, 1, 2, 7, 13, 39, 4]
- 3 jogos para 3 clubes (esperados 6)

### 1916/17

- Grasshopper x Young Fellows Juventus (1916-10-29, 3-3): jogo anulado e jogado de novo ("Annuled; Replayed March 4, 1917"); fica o jogo refeito
- tabela (Centro) da Wikipédia x jogos — Aarau tabela [12, 5, 3, 4, 23, 21, 13] jogos [12, 5, 3, 4, 22, 21, 13]
- tabela (Centro) da Wikipédia x jogos — FC Bern tabela [12, 3, 4, 5, 23, 27, 10] jogos [12, 3, 4, 5, 23, 26, 10]
- tabela (Oeste) da Wikipédia x jogos — Étoile-Sporting tabela [14, 5, 1, 8, 39, 37, 11] jogos [14, 5, 1, 8, 40, 38, 11]
- 3 jogos para 3 clubes (esperados 6)

### 1917/18

- Neumünster Zürich x Brühl St. Gallen (1917-10-07, 2-3): protesto e jogado de novo ("Protest; Replayed Dec 2"); fica o jogo refeito
- Blue Stars Zürich x Brühl St. Gallen (1917-11-18, 2-2): jogo interrompido e jogado de novo ("abd due to night; Replayed Dec 16"); fica o jogo refeito
- Zürich x Blue Stars Zürich (1917-11-25, 2-0): jogo interrompido e jogado de novo ("abd; Replayed Dec 9"); fica o jogo refeito
- St. Gallen x Neumünster Zürich (1917-11-25, 1-1): jogo interrompido e jogado de novo ("abd; Replayed Dec 16"); fica o jogo refeito
- seção da RSSSF anulada (2 jogos): Final Round
- seção da RSSSF anulada (1 jogos): Final round interruped !
- tabela (Leste) da Wikipédia x jogos — Zürich tabela [14, 9, 2, 3, 37, 27, 20] jogos [14, 9, 2, 3, 35, 26, 20]
- tabela (Leste) da Wikipédia x jogos — Neumünster Zürich tabela [14, 5, 2, 7, 31, 26, 12] jogos [14, 5, 2, 7, 30, 24, 12]
- tabela (Leste) da Wikipédia x jogos — Winterthur tabela [14, 6, 0, 8, 30, 32, 12] jogos [14, 6, 0, 8, 30, 33, 12]
- tabela (Leste) da Wikipédia x jogos — Blue Stars Zürich tabela [14, 4, 1, 9, 24, 34, 9] jogos [14, 4, 1, 9, 25, 34, 9]
- tabela (Oeste) da Wikipédia x jogos — Étoile-Sporting tabela [14, 9, 3, 2, 46, 20, 21] jogos [14, 9, 3, 2, 47, 20, 21]
- tabela (Oeste) da Wikipédia x jogos — La Chaux-de-Fonds tabela [14, 9, 3, 2, 42, 26, 21] jogos [14, 9, 3, 2, 41, 25, 21]
- tabela (Oeste) da Wikipédia x jogos — Urania Genève tabela [14, 3, 5, 6, 32, 44, 11] jogos [14, 3, 5, 6, 31, 43, 11]
- tabela (Oeste) da Wikipédia x jogos — Montreux-Sports tabela [14, 0, 1, 13, 10, 51, 1] jogos [14, 0, 1, 13, 10, 52, 1]
- 3 jogos para 3 clubes (esperados 6)

### 1918/19

- Neumünster Zürich x St. Gallen (1919-07-06): não disputado na RSSSF; fora do pacote
- St. Gallen x Young Fellows Juventus (1919-07-06): não disputado na RSSSF; fora do pacote
- St. Gallen x Neumünster Zürich (1919-07-06): não disputado na RSSSF; fora do pacote
- Young Fellows Juventus x St. Gallen (1919-07-06): não disputado na RSSSF; fora do pacote
- Neuchâtel Xamax x FC Bern (1918-11-03): não disputado na RSSSF (Replayed June 8, 1919); fora do pacote
- Young Boys x Servette (1919-02-24): W.O. sem placar na RSSSF (Forfait, awd 3-0 but replayed April 6); fora do pacote
- Montreux-Sports x Young Boys (1919-05-11): não disputado na RSSSF (Played friendly 1-2); fora do pacote
- Young Boys x Fribourg (1919-06-08): não disputado na RSSSF; fora do pacote
- Young Boys x Montreux-Sports (1919-06-08): não disputado na RSSSF; fora do pacote
- Urania Genève x Lausanne-Sport (1919-06-08): não disputado na RSSSF; fora do pacote
- Lausanne-Sport x Urania Genève (1919-06-08): não disputado na RSSSF; fora do pacote
- Neuchâtel Xamax x Montreux-Sports (1919-06-08): não disputado na RSSSF; fora do pacote
- FC Bern x Fribourg (1919-06-08): não disputado na RSSSF; fora do pacote
- FC Bern x Montreux-Sports (1919-06-08): não disputado na RSSSF; fora do pacote
- Fribourg x Young Boys (1919-06-08): não disputado na RSSSF; fora do pacote
- Fribourg x FC Bern (1919-06-08): não disputado na RSSSF; fora do pacote
- Fribourg x Montreux-Sports (1919-06-08): não disputado na RSSSF; fora do pacote
- Montreux-Sports x Neuchâtel Xamax (1919-06-08): não disputado na RSSSF; fora do pacote
- Montreux-Sports x FC Bern (1919-06-08): não disputado na RSSSF; fora do pacote
- Montreux-Sports x Montreux-Sports (1919-06-08): não disputado na RSSSF; fora do pacote
- tabela (Leste) da Wikipédia x jogos — Winterthur tabela [14, 12, 1, 1, 57, 22, 25] jogos [14, 12, 1, 1, 62, 17, 25]
- tabela (Leste) da Wikipédia x jogos — Zürich tabela [14, 9, 1, 4, 38, 23, 19] jogos [14, 8, 3, 3, 39, 29, 19]
- tabela (Leste) da Wikipédia x jogos — Grasshopper tabela [14, 9, 1, 4, 49, 32, 19] jogos [14, 7, 1, 6, 27, 25, 15]
- tabela (Leste) da Wikipédia x jogos — Brühl St. Gallen tabela [14, 7, 2, 5, 40, 31, 16] jogos [14, 5, 2, 7, 22, 23, 12]
- tabela (Leste) da Wikipédia x jogos — Neumünster Zürich tabela [14, 7, 1, 6, 24, 30, 15] jogos [12, 5, 0, 7, 18, 25, 10]
- tabela (Leste) da Wikipédia x jogos — Blue Stars Zürich tabela [14, 4, 2, 8, 27, 31, 10] jogos [14, 4, 2, 8, 23, 35, 10]
- tabela (Leste) da Wikipédia x jogos — St. Gallen tabela [14, 2, 1, 11, 18, 47, 5] jogos [10, 2, 2, 6, 11, 25, 6]
- tabela (Leste) da Wikipédia x jogos — Young Fellows Juventus tabela [14, 1, 1, 12, 16, 53, 3] jogos [12, 2, 3, 7, 14, 37, 7]
- nenhum critério calculado reproduz a ordem oficial (Leste); o mais próximo (media) difere em 2 posições (ex.: ['St. Gallen', 'Young Fellows Juventus'])
- 52 jogos (Leste) para 8 clubes (esperados 56)
- tabela (Centro) da Wikipédia x jogos — Nordstern Basel tabela [14, 8, 3, 3, 23, 15, 19] jogos [14, 8, 3, 3, 24, 15, 19]
- tabela (Centro) da Wikipédia x jogos — Luzern tabela [14, 2, 3, 9, 18, 27, 7] jogos [14, 2, 3, 9, 18, 28, 7]
- tabela (Oeste) da Wikipédia x jogos — Servette tabela [14, 10, 3, 1, 51, 16, 23] jogos [14, 10, 3, 1, 52, 16, 23]
- tabela (Oeste) da Wikipédia x jogos — Neuchâtel Xamax tabela [12, 4, 2, 6, 22, 29, 10] jogos [12, 5, 2, 5, 23, 26, 12]
- tabela (Oeste) da Wikipédia x jogos — FC Bern tabela [10, 3, 3, 4, 13, 18, 9] jogos [10, 2, 3, 5, 10, 19, 7]
- tabela (Oeste) da Wikipédia x jogos — Fribourg tabela [8, 2, 0, 6, 17, 25, 4] jogos [8, 2, 0, 6, 17, 26, 4]
- nenhum critério calculado reproduz a ordem oficial (Oeste); o mais próximo (media) difere em 2 posições (ex.: ['Urania Genève', 'Neuchâtel Xamax'])
- 42 jogos (Oeste) para 8 clubes (esperados 56)
- 3 jogos para 3 clubes (esperados 6)

### 1919/20

- tabela (Leste) da Wikipédia x jogos — Grasshopper tabela [14, 10, 2, 2, 33, 13, 22] jogos [14, 10, 2, 2, 33, 14, 22]
- tabela (Leste) da Wikipédia x jogos — Winterthur tabela [14, 6, 2, 6, 29, 24, 14] jogos [14, 6, 2, 6, 30, 24, 14]
- nenhum critério calculado reproduz a ordem oficial (Leste); o mais próximo (media) difere em 2 posições (ex.: ['Grasshopper', 'Zürich'])
- tabela (Oeste) da Wikipédia x jogos — Urania Genève tabela [14, 3, 6, 5, 20, 31, 12] jogos [14, 3, 6, 5, 21, 32, 12]
- tabela (Oeste) da Wikipédia x jogos — Fribourg tabela [14, 4, 4, 6, 18, 28, 12] jogos [14, 4, 4, 6, 18, 27, 12]
- tabela (Oeste) da Wikipédia x jogos — Montreux-Sports tabela [14, 2, 6, 6, 15, 24, 10] jogos [14, 2, 6, 6, 15, 25, 10]
- nenhum critério calculado reproduz a ordem oficial (Oeste); o mais próximo (media) difere em 2 posições (ex.: ['Urania Genève', 'Fribourg'])
- 3 jogos para 3 clubes (esperados 6)

### 1920/21

- La Chaux-de-Fonds x Urania Genève (1920-09-26, 5-3): jogo anulado e jogado de novo ("Annuled; Replayed Nov 21"); fica o jogo refeito
- Montreux-Sports x Fribourg (1920-10-24, 2-2): jogo anulado e jogado de novo ("Annuled; Replayed Nov 28"); fica o jogo refeito
- Neuchâtel Xamax x Lausanne-Sport (1920-12-05, 3-2): jogo anulado e jogado de novo ("Annuled; Replayed Jan 30"); fica o jogo refeito
- tabela (Leste) da Wikipédia x jogos — Grasshopper tabela [14, 10, 2, 2, 32, 16, 22] jogos [14, 10, 2, 2, 32, 17, 22]
- tabela (Leste) da Wikipédia x jogos — Winterthur tabela [14, 8, 2, 4, 35, 25, 18] jogos [14, 8, 2, 4, 35, 24, 18]
- tabela (Leste) da Wikipédia x jogos — Blue Stars Zürich tabela [14, 7, 2, 5, 23, 27, 16] jogos [14, 7, 2, 5, 24, 27, 16]
- tabela (Leste) da Wikipédia x jogos — Brühl St. Gallen tabela [14, 1, 2, 11, 17, 35, 4] jogos [14, 1, 2, 11, 16, 35, 4]
- tabela (Centro) da Wikipédia x jogos — Young Boys tabela [15, 9, 4, 2, 30, 15, 22] jogos [14, 8, 4, 2, 28, 15, 20]
- tabela (Centro) da Wikipédia x jogos — Old Boys Basel tabela [15, 9, 2, 4, 32, 22, 20] jogos [14, 9, 2, 3, 32, 20, 20]
- tabela (Centro) da Wikipédia x jogos — Basel tabela [15, 3, 2, 10, 20, 29, 8] jogos [14, 2, 2, 10, 18, 29, 6]
- tabela (Centro) da Wikipédia x jogos — Luzern tabela [15, 2, 2, 11, 17, 42, 6] jogos [14, 2, 2, 10, 17, 40, 6]
- 3 jogos para 3 clubes (esperados 6)

### 1921/22

- Blue Stars Zürich x Brühl St. Gallen (1921-10-23, 2-0): jogo anulado e jogado de novo ("Annuled; Replayed Dec 4"); fica o jogo refeito
- Brühl St. Gallen x Zürich (1921-12-11, 1-1): jogo anulado e jogado de novo ("Annuled; Replayed April 30"); fica o jogo refeito
- Basel x Luzern (1921-11-06, 1-1): jogo interrompido e jogado de novo ("Abd in 2nd ht; Replayed Nov 27"); fica o jogo refeito
- Neuchâtel Xamax x Fribourg (1921-11-06, 2-0): jogo interrompido e jogado de novo ("abd in 2nd ht; Replayed Dec 4"); fica o jogo refeito
- Lausanne-Sport x Fribourg (1922-03-12, 2-0): jogo anulado e jogado de novo ("Annuled; Replayed May 7"); fica o jogo refeito
- La Chaux-de-Fonds x Étoile-Sporting (1922-05-21): não disputado na RSSSF (Replayed June 18); fora do pacote
- nenhum critério calculado reproduz a ordem oficial (Leste); o mais próximo (media) difere em 2 posições (ex.: ['Winterthur', 'Neumünster Zürich'])
- tabela (Centro) da Wikipédia x jogos — Biel-Bienne tabela [14, 6, 4, 4, 24, 23, 16] jogos [14, 6, 4, 4, 23, 22, 16]
- tabela (Centro) da Wikipédia x jogos — Basel tabela [14, 6, 3, 5, 20, 21, 15] jogos [14, 7, 3, 4, 21, 20, 17]
- tabela (Centro) da Wikipédia x jogos — Nordstern Basel tabela [14, 6, 2, 6, 18, 22, 14] jogos [14, 6, 2, 6, 17, 21, 14]
- tabela (Centro) da Wikipédia x jogos — Aarau tabela [14, 3, 6, 5, 14, 17, 12] jogos [14, 2, 6, 6, 13, 18, 10]
- nenhum critério calculado reproduz a ordem oficial (Centro); o mais próximo (media) difere em 2 posições (ex.: ['Biel-Bienne', 'Basel'])
- 3 jogos para 3 clubes (esperados 6)

### 1923/24

- Brühl St. Gallen x Blue Stars Zürich (1923-10-21, 2-3): jogo anulado e jogado de novo ("Annuled; Replayed Dec 9"); fica o jogo refeito
- Lugano x Blue Stars Zürich (1924-02-10, 1-0): jogo interrompido e jogado de novo ("Abd after 25'; Replayed Aug 10"); fica o jogo refeito
- tabela (Leste) da Wikipédia x jogos — Brühl St. Gallen tabela [16, 6, 2, 8, 24, 31, 14] jogos [17, 7, 2, 8, 26, 31, 16]
- tabela (Leste) da Wikipédia x jogos — Lugano tabela [16, 4, 2, 10, 21, 35, 10] jogos [16, 4, 2, 10, 22, 36, 10]
- tabela (Leste) da Wikipédia x jogos — Blue Stars Zürich tabela [16, 3, 1, 12, 19, 50, 7] jogos [17, 3, 1, 13, 20, 53, 7]
- 73 jogos (Leste) para 9 clubes (esperados 72)
- tabela (Oeste) da Wikipédia x jogos — Étoile-Sporting tabela [16, 9, 4, 3, 34, 16, 22] jogos [16, 9, 4, 3, 35, 17, 22]
- tabela (Oeste) da Wikipédia x jogos — Fribourg tabela [16, 2, 2, 12, 14, 36, 6] jogos [16, 2, 2, 12, 13, 35, 6]
- 3 jogos para 3 clubes (esperados 6)

### 1924/25

- Brühl St. Gallen x Winterthur (1924-11-23, 3-1): jogo interrompido e jogado de novo ("abd; Replayed Jan 18, 1925"); fica o jogo refeito
- Neuchâtel Xamax x Urania Genève (1924-09-28, 0-0): jogo anulado e jogado de novo ("annuled; Replayed Dec 7"); fica o jogo refeito
- tabela (Oeste) da Wikipédia x jogos — Servette tabela [16, 12, 3, 1, 38, 12, 27] jogos [16, 12, 3, 1, 38, 14, 27]
- tabela (Oeste) da Wikipédia x jogos — Neuchâtel Xamax tabela [16, 4, 4, 8, 21, 31, 12] jogos [16, 4, 4, 8, 23, 31, 12]
- 3 jogos para 3 clubes (esperados 6)

### 1925/26

- Lausanne-Sport x Biel-Bienne (1926-03-28, 0-0): jogo interrompido e jogado de novo ("abd due to bad weather; Replayed"); fica o jogo refeito
- tabela (Leste) da Wikipédia x jogos — Grasshopper tabela [16, 13, 1, 2, 63, 20, 27] jogos [16, 14, 1, 1, 63, 18, 29]
- tabela (Leste) da Wikipédia x jogos — Brühl St. Gallen tabela [16, 7, 1, 8, 27, 41, 15] jogos [16, 6, 1, 9, 25, 41, 13]
- nenhum critério calculado reproduz a ordem oficial (Leste); o mais próximo (media) difere em 2 posições (ex.: ['Brühl St. Gallen', 'Winterthur'])
- tabela (Centro) da Wikipédia x jogos — Young Boys tabela [16, 14, 1, 1, 46, 10, 29] jogos [16, 14, 1, 1, 45, 10, 29]
- tabela (Centro) da Wikipédia x jogos — FC Bern tabela [16, 9, 2, 5, 28, 16, 20] jogos [16, 10, 2, 4, 29, 15, 22]
- tabela (Centro) da Wikipédia x jogos — Solothurn tabela [16, 7, 1, 8, 30, 31, 15] jogos [16, 6, 1, 9, 29, 32, 13]
- tabela (Centro) da Wikipédia x jogos — Grenchen tabela [16, 3, 1, 12, 27, 41, 7] jogos [16, 3, 1, 12, 27, 40, 7]
- nenhum critério calculado reproduz a ordem oficial (Centro); o mais próximo (media) difere em 4 posições (ex.: ['Basel', 'FC Bern'])
- 3 jogos para 3 clubes (esperados 6)

### 1926/27

- Grasshopper x Blue Stars Zürich (1926-11-28, 2-1): jogo interrompido e jogado de novo ("abd; Replayed"); fica o jogo refeito
- Zürich x Brühl St. Gallen (1927-01-30, 1-0): jogo interrompido e jogado de novo ("abd at 30' due to bad weather; Replayed"); fica o jogo refeito
- tabela (Leste) da Wikipédia x jogos — Young Fellows Juventus tabela [16, 13, 0, 3, 54, 24, 26] jogos [16, 13, 0, 3, 51, 24, 26]
- tabela (Leste) da Wikipédia x jogos — Zürich tabela [16, 6, 2, 8, 27, 41, 14] jogos [16, 6, 2, 8, 28, 41, 14]
- tabela (Leste) da Wikipédia x jogos — Brühl St. Gallen tabela [16, 2, 8, 6, 23, 37, 12] jogos [16, 2, 8, 6, 23, 38, 12]
- tabela (Leste) da Wikipédia x jogos — Veltheim tabela [16, 3, 0, 13, 21, 63, 6] jogos [16, 3, 0, 13, 21, 60, 6]
- nenhum critério calculado reproduz a ordem oficial (Leste); o mais próximo (media) difere em 2 posições (ex.: ['St. Gallen', 'Brühl St. Gallen'])
- tabela (Oeste) da Wikipédia x jogos — Neuchâtel Xamax tabela [16, 4, 5, 7, 23, 32, 13] jogos [16, 4, 5, 7, 24, 29, 13]
- tabela (Oeste) da Wikipédia x jogos — Fribourg tabela [16, 2, 4, 10, 20, 43, 8] jogos [16, 2, 4, 10, 17, 44, 8]
- 3 jogos para 3 clubes (esperados 6)

### 1927/28

- St. Gallen x Brühl St. Gallen (1928-04-22): não disputado na RSSSF; fora do pacote
- tabela (Leste) da Wikipédia x jogos — Blue Stars Zürich tabela [16, 6, 4, 6, 40, 43, 16] jogos [16, 6, 4, 6, 40, 42, 16]
- tabela (Leste) da Wikipédia x jogos — Zürich tabela [16, 6, 3, 7, 43, 42, 15] jogos [16, 6, 3, 7, 42, 42, 15]
- nenhum critério calculado reproduz a ordem oficial (Leste); o mais próximo (media) difere em 2 posições (ex.: ['Brühl St. Gallen', 'Winterthur'])
- tabela (Centro) da Wikipédia x jogos — Aarau tabela [16, 8, 4, 4, 27, 19, 20] jogos [16, 8, 4, 4, 27, 18, 20]
- tabela (Centro) da Wikipédia x jogos — Concordia Basel tabela [16, 5, 1, 10, 26, 38, 11] jogos [16, 5, 1, 10, 25, 38, 11]
- 3 jogos para 3 clubes (esperados 6)

### 1928/29

- Grasshopper x St. Gallen (1929-03-10, 1-1): jogo interrompido e jogado de novo ("abd at 14' due to bad field; Replayed"); fica o jogo refeito
- Solothurn x Concordia Basel (1928-11-11, 0-0): jogo interrompido e jogado de novo ("abd; Replayed"); fica o jogo refeito
- Aarau x Old Boys Basel (1929-02-03, 0-0): jogo interrompido e jogado de novo ("abd at 35'; Replayed"); fica o jogo refeito
- Étoile Carouge x Urania Genève (1928-11-25, 1-0): jogo interrompido e jogado de novo ("Abd at 35' due to rain; Replayed"); fica o jogo refeito
- tabela (Leste) da Wikipédia x jogos — Blue Stars Zürich tabela [16, 10, 1, 5, 33, 37, 21] jogos [16, 10, 1, 5, 34, 40, 21]
- tabela (Leste) da Wikipédia x jogos — Winterthur tabela [16, 3, 0, 13, 27, 41, 6] jogos [16, 3, 0, 13, 30, 42, 6]
- 3 jogos para 3 clubes (esperados 6)

### 1929/30

- 12 jogos para 6 clubes (esperados 30)

### 1930/31

- Fribourg x Biel-Bienne (1930-10-12, 0-3): jogo interrompido e jogado de novo ("abd due to bad weather; Replayed"); fica o jogo refeito
- 91 jogos (Oeste) para 11 clubes (esperados 110)
- nenhum critério calculado reproduz a ordem oficial (Centro); o mais próximo (media) difere em 4 posições (ex.: ['Basel', 'Nordstern Basel'])
- 91 jogos (Centro) para 11 clubes (esperados 110)
- 91 jogos (Leste) para 11 clubes (esperados 110)
- 12 jogos para 6 clubes (esperados 30)

### 1931/32

- Aarau x Old Boys Basel (1931-09-13, 3-1): jogo anulado e jogado de novo ("annuled; Replayed"); fica o jogo refeito
- tabela (Grupo 1) da Wikipédia x jogos — Lugano tabela [16, 7, 3, 6, 31, 22, 17] jogos [16, 7, 3, 6, 31, 21, 17]
- tabela (Grupo 1) da Wikipédia x jogos — St. Gallen tabela [16, 2, 3, 11, 35, 55, 7] jogos [16, 2, 3, 11, 34, 55, 7]
- tabela (Grupo 2) da Wikipédia x jogos — Étoile Carouge tabela [16, 4, 7, 5, 33, 30, 15] jogos [16, 4, 7, 5, 32, 30, 15]
- tabela (Grupo 2) da Wikipédia x jogos — Blue Stars Zürich tabela [16, 6, 2, 8, 26, 24, 14] jogos [16, 6, 2, 8, 26, 23, 14]
- 6 jogos para 4 clubes (esperados 12)

### 1932/33

- tabela (Grupo 1) da Wikipédia x jogos — Grasshopper tabela [14, 10, 3, 1, 56, 26, 23] jogos [14, 10, 3, 1, 56, 24, 23]
- tabela (Grupo 1) da Wikipédia x jogos — Basel tabela [14, 7, 4, 3, 42, 29, 18] jogos [14, 7, 4, 3, 45, 32, 18]
- tabela (Grupo 1) da Wikipédia x jogos — La Chaux-de-Fonds tabela [14, 7, 1, 6, 19, 15, 15] jogos [14, 7, 1, 6, 24, 25, 15]
- tabela (Grupo 1) da Wikipédia x jogos — Urania Genève tabela [14, 5, 2, 7, 32, 32, 12] jogos [14, 5, 2, 7, 32, 35, 12]
- tabela (Grupo 1) da Wikipédia x jogos — Young Fellows Juventus tabela [14, 5, 2, 7, 29, 29, 12] jogos [14, 5, 2, 7, 27, 27, 12]
- tabela (Grupo 1) da Wikipédia x jogos — Biel-Bienne tabela [14, 6, 0, 8, 29, 45, 12] jogos [14, 6, 0, 8, 29, 44, 12]
- tabela (Grupo 1) da Wikipédia x jogos — Étoile Carouge tabela [14, 1, 2, 11, 15, 48, 4] jogos [14, 1, 2, 11, 15, 43, 4]
- tabela (Grupo 2) da Wikipédia x jogos — Young Boys tabela [14, 10, 3, 1, 40, 17, 23] jogos [14, 10, 3, 1, 40, 18, 23]
- tabela (Grupo 2) da Wikipédia x jogos — Nordstern Basel tabela [14, 3, 2, 9, 27, 49, 8] jogos [14, 3, 2, 9, 28, 49, 8]
- nenhum critério calculado reproduz a ordem oficial (Grupo 2); o mais próximo (media) difere em 2 posições (ex.: ['Young Boys', 'Servette'])
- 6 jogos para 4 clubes (esperados 12)

### 1933/34

- placar diferente na matriz da Wikipédia — Grasshopper x La Chaux-de-Fonds: ogol 5-1; Wikipédia 6-3
- placar diferente na matriz da Wikipédia — Grasshopper x Young Fellows Juventus: ogol 6-1; Wikipédia 5-1
- placar diferente na matriz da Wikipédia — Lausanne-Sport x Biel-Bienne: ogol 4-2; Wikipédia 6-2
- placar diferente na matriz da Wikipédia — Servette x La Chaux-de-Fonds: ogol 6-1; Wikipédia 7-1
- placar diferente na matriz da Wikipédia — Servette x Young Fellows Juventus: ogol 4-0; Wikipédia 6-1
- placar diferente na matriz da Wikipédia — Urania Genève x Zürich: ogol 3-0; Wikipédia 2-1
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 195 jogos

### 1934/35

- FC Bern x Étoile Carouge (1935-01-13): fica 11-1 pela matriz da Wikipédia; o ogol dá 0-1, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — FC Bern x Locarno: ogol 2-2; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Étoile Carouge x Young Boys: ogol 2-1; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Locarno x FC Bern: ogol 3-1; Wikipédia 2-2
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 164 jogos

### 1935/36

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 135 jogos

### 1936/37

- Lausanne-Sport x St. Gallen (1937-03-21): fica 15-2 pela matriz da Wikipédia; o ogol dá 0-2, que fecha pior com as tabelas
- FC Bern x St. Gallen (1937-04-25): fica 10-1 pela matriz da Wikipédia; o ogol dá 0-1, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — FC Bern x Servette: ogol 1-3; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Luzern x Young Fellows Juventus: ogol 2-5; Wikipédia 2-4
- placar diferente na matriz da Wikipédia — Servette x FC Bern: ogol 2-2; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Young Fellows Juventus x Luzern: ogol 4-2; Wikipédia 5-2
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 112 jogos
- artilheiro Alessandro Frigerio: 23 gols pelas Wikipédias de e fr (listas de artilheiros) (a RSSSF dá 22 gols) (revisão SUI1-006)

### 1937/38

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 107 jogos

### 1938/39

- placar diferente na matriz da Wikipédia — Grasshopper x Grenchen: ogol 1-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Grenchen x Grasshopper: ogol 0-1; Wikipédia 1-1
- tabela da Wikipédia x jogos — Luzern tabela [22, 7, 5, 10, 42, 45, 19] jogos [22, 7, 5, 10, 41, 45, 19] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Basel tabela [22, 5, 5, 12, 29, 36, 15] jogos [22, 5, 5, 12, 29, 35, 15] (a tabela da RSSSF fecha com os jogos)
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 107 jogos

### 1939/40

- placar diferente na matriz da Wikipédia — Biel-Bienne x St. Gallen: ogol 4-1; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Grasshopper x Young Fellows Juventus: ogol 5-2; Wikipédia 5-0
- placar diferente na matriz da Wikipédia — Grenchen x St. Gallen: ogol 3-1; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Grenchen x Young Boys: ogol 1-1; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Luzern x St. Gallen: ogol 5-0; Wikipédia 5-2
- placar diferente na matriz da Wikipédia — Lugano x Young Boys: ogol 4-1; Wikipédia 5-1
- placar diferente na matriz da Wikipédia — Young Fellows Juventus x Young Boys: ogol 0-1; Wikipédia 1-1
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 110 jogos
- artilheiro Georges Aeby: 22 gols pelas Wikipédias de e fr (listas de artilheiros) (a RSSSF dá 23 gols) (revisão SUI1-006)

### 1940/41

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 114 jogos

### 1941/42

- placar diferente na matriz da Wikipédia — Grasshopper x Grenchen: ogol 0-0, 0-1, 1-1; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Grasshopper x Zürich: ogol 8-0; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Grenchen x Luzern: ogol 1-0; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — La Chaux-de-Fonds x Young Fellows Juventus: ogol 1-4; Wikipédia 3-2
- placar diferente na matriz da Wikipédia — Nordstern Basel x Servette: ogol 1-0; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Young Fellows Juventus x La Chaux-de-Fonds: ogol 2-3; Wikipédia 4-1
- placar diferente na matriz da Wikipédia — Zürich x Grasshopper: ogol 2-2; Wikipédia 0-8
- placar diferente na matriz da Wikipédia — Zürich x Young Fellows Juventus: ogol 1-4; Wikipédia 4-1
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 145 jogos
- artilheiro Alessandro Frigerio: 23 gols pelas Wikipédias de e fr (listas de artilheiros) (a RSSSF dá 25 gols) (revisão SUI1-006)

### 1942/43

- Grasshopper x Zürich (1942-12-06): fica 11-2 pela matriz da Wikipédia; o ogol dá 0-2, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Biel-Bienne x Young Boys: ogol 1-1; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Biel-Bienne x Zürich: ogol 0-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Grasshopper x Lausanne-Sport: ogol 1-3; Wikipédia 8-1
- placar diferente na matriz da Wikipédia — Lausanne-Sport x Grasshopper: ogol 1-8; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Luzern x Young Fellows Juventus: ogol 1-3; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Lugano x Young Fellows Juventus: ogol 4-0; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Nordstern Basel x Grasshopper: ogol 2-8; Wikipédia 8-2
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 141 jogos

### 1943/44

- Young Boys x La Chaux-de-Fonds (1944-06-11): fica 11-1 pela matriz da Wikipédia; o ogol dá 0-1, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Grasshopper x Neuchâtel Xamax: ogol 1-2; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — La Chaux-de-Fonds x Young Fellows Juventus: ogol 2-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Luzern x Biel-Bienne: ogol 0-3; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Servette x Luzern: ogol 2-0; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Young Fellows Juventus x La Chaux-de-Fonds: ogol 1-1; Wikipédia 2-1
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 145 jogos
- artilheiro Erich Andres: 23 gols pelas Wikipédias de e fr (listas de artilheiros) (a RSSSF dá 24 gols) (revisão SUI1-006)

### 1944/45

- placar diferente na matriz da Wikipédia — Young Fellows Juventus x Lausanne-Sport: ogol 2-1; Wikipédia 1-0
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 124 jogos
- artilheiro Hans-Peter Friedländer: 26 gols pelas Wikipédias de e fr (listas de artilheiros) (a RSSSF dá 25 gols) (revisão SUI1-006)

### 1945/46

- placar diferente na matriz da Wikipédia — Neuchâtel Xamax x Grenchen: ogol 1-0; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Neuchâtel Xamax x La Chaux-de-Fonds: ogol 2-0; Wikipédia 1-0
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 126 jogos

### 1946/47

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 139 jogos
- artilheiro Lauro Amadò: 19 gols pelas Wikipédias de e fr (listas de artilheiros) (a RSSSF dá 18 gols) (revisão SUI1-006)

### 1947/48

- La Chaux-de-Fonds x Neuchâtel Xamax (1948-05-02): fica 13-0 pela matriz da Wikipédia; o ogol dá 0-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Basel x Bellinzona: ogol 0-0; Wikipédia 5-1
- placar diferente na matriz da Wikipédia — Basel x Young Fellows Juventus: ogol 2-1; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Bellinzona x Basel: ogol 1-5; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — FC Bern x Neuchâtel Xamax: ogol 1-0; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Grasshopper x Biel-Bienne: ogol 2-2; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — La Chaux-de-Fonds x Lausanne-Sport: ogol 0-3; Wikipédia 2-3
- placar diferente na matriz da Wikipédia — Locarno x Servette: ogol 3-0; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Lausanne-Sport x La Chaux-de-Fonds: ogol 2-3; Wikipédia 0-3
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 117 jogos

### 1948/49

- placar diferente na matriz da Wikipédia — Bellinzona x Servette: ogol 3-0; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Biel-Bienne x Basel: ogol 2-1; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Grasshopper x Urania Genève: ogol 2-0; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Servette x Chiasso: ogol 1-0; Wikipédia 1-1
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 126 jogos

### 1949/50

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 110 jogos

### 1950/51

- placar diferente na matriz da Wikipédia — Bellinzona x Locarno: ogol 2-2; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Bellinzona x Zürich: ogol 3-3; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Neuchâtel Xamax x Chiasso: ogol 4-1; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Young Boys x Locarno: ogol 2-2; Wikipédia 2-1
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 123 jogos

### 1951/52

- placar diferente na matriz da Wikipédia — Grasshopper x Biel-Bienne: ogol 4-1; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — La Chaux-de-Fonds x Locarno: ogol 5-1; Wikipédia 1-5
- placar diferente na matriz da Wikipédia — La Chaux-de-Fonds x Young Fellows Juventus: ogol 5-0; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Locarno x La Chaux-de-Fonds: ogol 3-3; Wikipédia 2-2
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 106 jogos

### 1952/53

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 2 posições (ex.: ['Grenchen', 'Lugano'])
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 123 jogos

### 1953/54

- placar diferente na matriz da Wikipédia — La Chaux-de-Fonds x Servette: ogol 1-2; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Luzern x Servette: ogol 1-0; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Servette x Luzern: ogol 2-2; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Servette x Young Boys: ogol 2-2; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Young Boys x Servette: ogol 0-0; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Young Boys x Zürich: ogol 2-2; Wikipédia 5-0
- placar diferente na matriz da Wikipédia — Zürich x Young Boys: ogol 0-5; Wikipédia 2-2
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 105 jogos
- artilheiro Josef Hügi II: 29 gols pelas Wikipédias de e fr (listas de artilheiros) (a RSSSF dá 30 gols) (revisão SUI1-006)

### 1954/55

- Grasshopper x Fribourg (1954-09-12): fica 10-0 pela matriz da Wikipédia; o ogol dá 0-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Fribourg x Basel: ogol 3-1; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Grasshopper x Lausanne-Sport: ogol 3-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Luzern x Fribourg: ogol 1-5; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Lugano x Grenchen: ogol 4-2; Wikipédia 1-2
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 107 jogos

### 1955/56

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 122 jogos
- artilheiro Branislav Vukosavljević: 33 gols pelas Wikipédias de e fr (listas de artilheiros) (a RSSSF dá 32 gols) (revisão SUI1-006)

### 1956/57

- placar diferente na matriz da Wikipédia — Basel x Bellinzona: ogol 3-1; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Bellinzona x Schaffhausen: ogol 2-1; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Young Fellows Juventus x Zürich: ogol 0-2, 2-1; Wikipédia 0-2
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 2 posições (ex.: ['Young Fellows Juventus', 'Zürich'])
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 104 jogos
- artilheiro Adrien Kauer: 29 gols pelas Wikipédias de e fr (listas de artilheiros) (a RSSSF dá 30 gols) (revisão SUI1-006)

### 1957/58

- placar diferente na matriz da Wikipédia — Urania Genève x Winterthur: ogol 2-1, 2-2; Wikipédia 2-2
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 2 posições (ex.: ['Servette', 'Basel'])
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 111 jogos

### 1958/59

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 111 jogos
- artilheiro Eugen Meier: 24 gols pelas Wikipédias de e fr (listas de artilheiros) (a RSSSF dá 23 gols) (revisão SUI1-006)

### 1959/60

- placar diferente na matriz da Wikipédia — Servette x Lausanne-Sport: ogol 6-0; Wikipédia 5-0
- placar diferente na matriz da Wikipédia — Servette x Luzern: ogol 5-0; Wikipédia 4-2
- placar diferente na matriz da Wikipédia — Servette x Lugano: ogol 2-0; Wikipédia 4-2
- placar diferente na matriz da Wikipédia — Young Boys x Biel-Bienne: ogol 3-1; Wikipédia 3-2
- placar diferente na matriz da Wikipédia — Young Boys x Chiasso: ogol 3-2; Wikipédia 3-1
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 98 jogos
- artilheiro Willy Schneider: 25 gols pelas Wikipédias de e fr (listas de artilheiros) (a RSSSF dá 26 gols) (revisão SUI1-006)

### 1960/61

- placar diferente na matriz da Wikipédia — Luzern x Grenchen: ogol 1-1; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Luzern x Young Boys: ogol 2-2; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Luzern x Young Fellows Juventus: ogol 1-1; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Young Fellows Juventus x Grenchen: ogol 0-2; Wikipédia 2-0
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 108 jogos

### 1961/62

- Zürich x Lugano (1961-09-16): fica 11-0 pela matriz da Wikipédia; o ogol dá 0-0, que fecha pior com as tabelas
- Servette x Grenchen (1962-01-07): fica 11-2 pela matriz da Wikipédia; o ogol dá 0-2, que fecha pior com as tabelas
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 119 jogos

### 1962/63

- Grasshopper x Servette (1962-09-09): fica 0-3 pela matriz da Wikipédia; o ogol dá 3-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Grenchen x Young Boys: ogol 3-4; Wikipédia 2-4
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 125 jogos

### 1963/64

- placar diferente na matriz da Wikipédia — Grenchen x Lausanne-Sport: ogol 2-2; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Grenchen x Young Boys: ogol 5-2; Wikipédia 2-2
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 127 jogos

### 1964/65

- Servette x Chiasso (1965-05-29): fica 10-0 pela matriz da Wikipédia; o ogol dá 0-0, que fecha pior com as tabelas
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 110 jogos

### 1965/66

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 87 jogos

### 1966/67

- Basel x Moutier (1966-10-29): fica 10-0 pela matriz da Wikipédia; o ogol dá 0-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — La Chaux-de-Fonds x Winterthur: ogol 0-2, 3-1; Wikipédia 0-2
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 47 jogos

### 1967/68

- Zürich x Lugano (desempate da final): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Grasshopper x Zürich (desempate da final): o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- Lugano x Grasshopper (desempate da final): o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- 3 jogos para 3 clubes (esperados 6)
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: La Chaux-de-Fonds x Bellinzona (1968-05-01, 00:00 no ogol); Young Fellows Juventus x Sion (1968-05-04, 00:00 no ogol)

### 1968/69

- sem ocorrências

### 1969/70

- sem ocorrências

### 1970/71

- placar diferente na matriz da Wikipédia — Grasshopper x Basel: ogol 2-1, 4-3; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Sion x Fribourg: ogol 1-0, 2-0; Wikipédia 2-0

### 1971/72

- tabela da Wikipédia x jogos — Lausanne-Sport tabela [26, 11, 8, 7, 50, 36, 30] jogos [26, 12, 6, 8, 50, 36, 30]
- tabela da RSSSF x jogos — Lausanne-Sport tabela [26, 11, 8, 7, 50, 36, 30] jogos [26, 12, 6, 8, 50, 36, 30]

### 1972/73

- sem ocorrências

### 1973/74

- sem ocorrências

### 1974/75

- sem ocorrências

### 1975/76

- sem ocorrências

### 1976/77

- placar diferente na matriz da Wikipédia — Lausanne-Sport x Sion: ogol 3-0, 3-1; Wikipédia 3-0, 2-0
- placar diferente na matriz da Wikipédia — Lausanne-Sport x St. Gallen: ogol 2-0, 5-0; Wikipédia 5-0, 3-1
- placar diferente na matriz da Wikipédia — Chênois x Sion: ogol 0-1, 1-0; Wikipédia 1-0, 3-2
- placar diferente na matriz da Wikipédia — Chênois x St. Gallen: ogol 2-0, 3-2; Wikipédia 2-0, 0-1
- placar diferente na matriz da Wikipédia — Sion x Lausanne-Sport: ogol 2-2, 2-4; Wikipédia 2-2, 0-4
- placar diferente na matriz da Wikipédia — Sion x Bellinzona: ogol 2-1, 5-1; Wikipédia 2-1, 7-1
- placar diferente na matriz da Wikipédia — Sion x Winterthur: ogol 1-0, 2-0; Wikipédia 2-0, 1-1
- placar diferente na matriz da Wikipédia — St. Gallen x Lausanne-Sport: ogol 0-4, 1-4; Wikipédia 1-4, 2-4
- placar diferente na matriz da Wikipédia — St. Gallen x Chênois: ogol 0-3, 1-1; Wikipédia 0-3, 1-3
- placar diferente na matriz da Wikipédia — St. Gallen x Bellinzona: ogol 4-0, 7-1; Wikipédia 4-0, 5-1
- placar diferente na matriz da Wikipédia — St. Gallen x Winterthur: ogol 1-1, 2-0; Wikipédia 2-0, 1-0
- placar diferente na matriz da Wikipédia — Bellinzona x Sion: ogol 1-3, 2-1; Wikipédia 2-1, 1-2
- placar diferente na matriz da Wikipédia — Bellinzona x St. Gallen: ogol 0-1, 1-2; Wikipédia 0-1, 1-3
- placar diferente na matriz da Wikipédia — Winterthur x Sion: ogol 1-0, 1-1; Wikipédia 1-1, 2-1
- placar diferente na matriz da Wikipédia — Winterthur x St. Gallen: ogol 0-3, 2-1; Wikipédia 0-3, 1-0

### 1977/78

- artilheiro Fritz Künzli: 21 gols pelas Wikipédias de e fr (listas de artilheiros) (a RSSSF dá 20 gols, FC Zürich) (revisão SUI1-006)

### 1978/79

- placar diferente na matriz da Wikipédia — St. Gallen x Basel: ogol 1-1, 4-0; Wikipédia 1-1, 4-1
- tabela da Wikipédia x jogos — Young Boys tabela [22, 11, 4, 7, 39, 34, 26] jogos [22, 11, 4, 7, 34, 34, 26]
- tabela da Wikipédia x jogos — St. Gallen tabela [22, 11, 4, 7, 34, 34, 26] jogos [22, 11, 4, 7, 39, 34, 26]
- tabela da Wikipédia x jogos — Chênois tabela [22, 9, 4, 9, 30, 32, 22] jogos [22, 8, 6, 8, 30, 32, 22]
- tabela da RSSSF x jogos — Young Boys tabela [22, 11, 4, 7, 39, 34, 26] jogos [22, 11, 4, 7, 34, 34, 26]
- tabela da RSSSF x jogos — St. Gallen tabela [22, 11, 4, 7, 34, 34, 26] jogos [22, 11, 4, 7, 39, 34, 26]
- tabela da RSSSF x jogos — Chênois tabela [22, 9, 4, 9, 30, 32, 22] jogos [22, 8, 6, 8, 30, 32, 22]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Young Boys', 'St. Gallen'])
- tabela da Wikipédia x jogos — St. Gallen tabela [10, 2, 3, 5, 8, 11, 20] jogos [10, 2, 3, 5, 8, 10, 20]
- tabela da Wikipédia x jogos — Basel tabela [10, 2, 1, 7, 18, 24, 18] jogos [10, 2, 1, 7, 17, 24, 18]
- tabela da Wikipédia x jogos — Chênois tabela [10, 3, 7, 0, 21, 14, 24] jogos [10, 4, 5, 1, 21, 14, 24]

### 1979/80

- tabela da RSSSF sem casar pelos números com a da Wikipédia (0 linhas iguais)

### 1980/81

- sem ocorrências

### 1981/82

- placar diferente na matriz da Wikipédia — Nordstern Basel x Bellinzona: ogol 1-1; Wikipédia 1-2
- artilheiro Claudio Sulser: 23 gols pelas Wikipédias de e fr (listas de artilheiros) (a RSSSF dá 22 gols) (revisão SUI1-006)

### 1982/83

- placar diferente na matriz da Wikipédia — Sion x Winterthur: ogol 3-0; Wikipédia 3-1

### 1983/84

- placar diferente na matriz da Wikipédia — Grasshopper x Servette: ogol 0-3, 1-0; Wikipédia 0-3
- placar diferente na matriz da Wikipédia — Vevey-Sports x Grasshopper: ogol 3-1; Wikipédia 3-2
- placar diferente na matriz da Wikipédia — Vevey-Sports x La Chaux-de-Fonds: ogol 3-2; Wikipédia 3-1
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Grasshopper', 'Servette'])

### 1984/85

- placar diferente na matriz da Wikipédia — Luzern x Zürich: ogol 0-0; Wikipédia 1-0

### 1985/86

- placar diferente na matriz da Wikipédia — Aarau x Zürich: ogol 3-3; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Young Boys x Zürich: ogol 1-2; Wikipédia 3-0

### 1986/87

- Lausanne-Sport x Vevey-Sports (1987-06-12): fica 3-4 pela matriz da Wikipédia; o ogol dá 1-4, que fecha pior com as tabelas

### 1987/88

- placar diferente na matriz da Wikipédia — Sion x Zürich: ogol 2-0; Wikipédia 2-0, 6-1
- placar diferente na matriz da Wikipédia — Bellinzona x Basel: ogol 2-2; Wikipédia 2-2, 4-1
- placar diferente na matriz da Wikipédia — Basel x Bellinzona: ogol 1-1; Wikipédia 1-1, 0-2
- placar diferente na matriz da Wikipédia — Zürich x Sion: ogol 3-0; Wikipédia 3-0, 2-3

### 1988/89

- placar diferente na matriz da Wikipédia — Aarau x Lugano: ogol 2-2; Wikipédia 2-2, 1-4
- placar diferente na matriz da Wikipédia — Lausanne-Sport x St. Gallen: ogol 2-1; Wikipédia 2-1, 0-1
- placar diferente na matriz da Wikipédia — St. Gallen x Lausanne-Sport: ogol 1-2; Wikipédia 1-2, 0-2
- placar diferente na matriz da Wikipédia — Lugano x Aarau: ogol 2-1; Wikipédia 2-1, 3-1
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Bellinzona', 'Servette'])

### 1989/90

- placar diferente na matriz da Wikipédia — Servette x Bellinzona: ogol 4-1; Wikipédia 4-1, 2-1
- placar diferente na matriz da Wikipédia — Wettingen x Aarau: ogol 1-0; Wikipédia 1-0, 1-1
- placar diferente na matriz da Wikipédia — Aarau x Wettingen: ogol 1-2; Wikipédia 1-2, 1-0
- placar diferente na matriz da Wikipédia — Bellinzona x Servette: ogol 2-5; Wikipédia 2-5, 2-1
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Grasshopper', 'Lausanne-Sport'])

### 1990/91

- placar diferente na matriz da Wikipédia — St. Gallen x Wettingen: ogol 2-0; Wikipédia 2-0, 3-0
- placar diferente na matriz da Wikipédia — Aarau x Zürich: ogol 2-1; Wikipédia 2-1, 2-2
- placar diferente na matriz da Wikipédia — Zürich x Aarau: ogol 1-1; Wikipédia 1-1, 0-0
- placar diferente na matriz da Wikipédia — Wettingen x St. Gallen: ogol 1-3; Wikipédia 1-3, 2-1

### 1991/92

- placar diferente na matriz da Wikipédia — Luzern x Wettingen: ogol 0-0; Wikipédia 0-0, 1-0
- placar diferente na matriz da Wikipédia — Lugano x Aarau: ogol 1-1; Wikipédia 1-1, 0-0
- placar diferente na matriz da Wikipédia — Aarau x Lugano: ogol 0-0; Wikipédia 0-0, 0-3
- placar diferente na matriz da Wikipédia — Wettingen x Luzern: ogol 1-1; Wikipédia 1-1, 1-2

### 1992/93

- placar diferente na matriz da Wikipédia — Aarau x Bulle: ogol 1-0; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Grasshopper x Bulle: ogol 5-0; Wikipédia 5-0, 8-0
- placar diferente na matriz da Wikipédia — St. Gallen x Chiasso: ogol 0-1; Wikipédia 0-1, 3-1
- placar diferente na matriz da Wikipédia — Chiasso x St. Gallen: ogol 0-0; Wikipédia 0-0, 0-2
- placar diferente na matriz da Wikipédia — Bulle x Aarau: ogol 1-3; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Bulle x Grasshopper: ogol 0-1; Wikipédia 0-1, 2-4
- hora do ogol que passa da meia-noite no horário de Zurique (a marca de hora desconhecida do ogol), fica sem hora: Lugano x Aarau (1992-09-04, 19:00 no ogol)

### 1993/94

- 44 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: Basel x Kriens (1994-02-20)
- 12 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Kriens x Yverdon-Sport (1994-02-27)
- placar diferente na matriz da Wikipédia — Grasshopper x Yverdon-Sport: ogol 3-1; Wikipédia 3-3
- placar diferente na matriz da Wikipédia — Kriens x Neuchâtel Xamax: ogol 1-1; Wikipédia 1-1, 0-0
- placar diferente na matriz da Wikipédia — Kriens x Zürich: ogol 0-2; Wikipédia 0-2, 1-2
- placar diferente na matriz da Wikipédia — Neuchâtel Xamax x Kriens: ogol 0-0; Wikipédia 0-0, 2-0
- placar diferente na matriz da Wikipédia — Neuchâtel Xamax x Yverdon-Sport: ogol 5-0; Wikipédia 5-0, 3-1
- placar diferente na matriz da Wikipédia — Neuchâtel Xamax x Zürich: ogol 0-0; Wikipédia 0-0, 1-0
- placar diferente na matriz da Wikipédia — Sion x Young Boys: ogol 1-0, 1-0; Wikipédia 1-0, 1-1
- placar diferente na matriz da Wikipédia — Yverdon-Sport x Kriens: ogol 3-1; Wikipédia 3-1, 1-4
- placar diferente na matriz da Wikipédia — Yverdon-Sport x Neuchâtel Xamax: ogol 2-0; Wikipédia 2-0, 0-2
- placar diferente na matriz da Wikipédia — Yverdon-Sport x Zürich: ogol 1-1; Wikipédia 1-1, 1-2
- placar diferente na matriz da Wikipédia — Zürich x Kriens: ogol 0-1; Wikipédia 0-1, 5-1
- placar diferente na matriz da Wikipédia — Zürich x Neuchâtel Xamax: ogol 2-2; Wikipédia 2-2, 2-1
- placar diferente na matriz da Wikipédia — Zürich x Yverdon-Sport: ogol 0-0; Wikipédia 0-0, 2-0

### 1994/95

- 44 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: Yverdon-Sport x Young Boys (1995-02-26)
- 12 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Young Boys x Servette (1995-03-05)
- placar diferente na matriz da Wikipédia — Grasshopper x Lausanne-Sport: ogol 1-1, 4-2; Wikipédia 1-1, 4-1
- placar diferente na matriz da Wikipédia — Zürich x Servette: ogol 1-1; Wikipédia 1-1, 0-1
- placar diferente na matriz da Wikipédia — Zürich x St. Gallen: ogol 1-1; Wikipédia 1-1, 2-1
- placar diferente na matriz da Wikipédia — Zürich x Young Boys: ogol 0-0; Wikipédia 0-0, 1-0
- placar diferente na matriz da Wikipédia — Servette x Zürich: ogol 2-0; Wikipédia 2-0, 0-0
- placar diferente na matriz da Wikipédia — Servette x St. Gallen: ogol 1-0; Wikipédia 1-0, 0-0
- placar diferente na matriz da Wikipédia — Servette x Young Boys: ogol 4-0; Wikipédia 4-0, 2-1
- placar diferente na matriz da Wikipédia — St. Gallen x Servette: ogol 2-1; Wikipédia 2-1, 1-1
- placar diferente na matriz da Wikipédia — St. Gallen x Young Boys: ogol 1-1; Wikipédia 1-1, 2-2
- placar diferente na matriz da Wikipédia — Young Boys x Zürich: ogol 4-0; Wikipédia 4-0, 2-2
- placar diferente na matriz da Wikipédia — Young Boys x Servette: ogol 4-1; Wikipédia 4-1, 2-1
- placar diferente na matriz da Wikipédia — Young Boys x St. Gallen: ogol 1-1; Wikipédia 1-1, 2-1
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Sion', 'Basel'])

### 1995/96

- 44 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: Kriens x Lugano (1996-02-25)
- 12 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Zürich x Young Boys (1996-02-25)
- placar diferente na matriz da Wikipédia — Sion x Young Boys: ogol 4-1; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Lausanne-Sport x Zürich: ogol 3-0; Wikipédia 3-0, 2-0
- placar diferente na matriz da Wikipédia — Lausanne-Sport x Young Boys: ogol 2-0; Wikipédia 2-0, 1-1
- placar diferente na matriz da Wikipédia — Lugano x Lausanne-Sport: ogol 1-1; Wikipédia 1-1, 3-3
- placar diferente na matriz da Wikipédia — Lugano x Zürich: ogol 1-1; Wikipédia 1-1, 0-2
- placar diferente na matriz da Wikipédia — Lugano x Young Boys: ogol 2-0; Wikipédia 2-0, 0-0
- placar diferente na matriz da Wikipédia — Zürich x Lausanne-Sport: ogol 3-1; Wikipédia 3-1, 2-2
- placar diferente na matriz da Wikipédia — Zürich x Lugano: ogol 1-2; Wikipédia 1-2, 1-1
- placar diferente na matriz da Wikipédia — Zürich x Young Boys: ogol 0-0; Wikipédia 0-0, 4-1
- placar diferente na matriz da Wikipédia — Young Boys x Sion: ogol 0-1; Wikipédia 1-4
- placar diferente na matriz da Wikipédia — Young Boys x Lausanne-Sport: ogol 1-1; Wikipédia 1-1, 1-0
- placar diferente na matriz da Wikipédia — Young Boys x Lugano: ogol 3-1; Wikipédia 3-1, 3-2
- placar diferente na matriz da Wikipédia — Young Boys x Zürich: ogol 2-0; Wikipédia 2-0, 2-1

### 1996/97

- 44 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: Kriens x Schaffhausen (1997-03-02)
- 12 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Lugano x Luzern (1997-03-02)
- Young Boys x Basel (1996-07-27): DA no ogol; fica 0-3 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Servette x Luzern: ogol 1-2; Wikipédia 1-2, 1-3
- placar diferente na matriz da Wikipédia — Servette x Lugano: ogol 2-0; Wikipédia 2-0, 0-0
- placar diferente na matriz da Wikipédia — Servette x Young Boys: ogol 2-0; Wikipédia 2-0, 0-0
- placar diferente na matriz da Wikipédia — Luzern x Servette: ogol 0-2; Wikipédia 0-2, 0-0
- placar diferente na matriz da Wikipédia — Luzern x Lugano: ogol 1-0; Wikipédia 1-0, 3-0
- placar diferente na matriz da Wikipédia — Luzern x Young Boys: ogol 2-1; Wikipédia 2-1, 1-1
- placar diferente na matriz da Wikipédia — Lugano x Servette: ogol 1-1; Wikipédia 1-1, 1-2
- placar diferente na matriz da Wikipédia — Lugano x Luzern: ogol 2-1; Wikipédia 2-1, 0-0
- placar diferente na matriz da Wikipédia — Lugano x Young Boys: ogol 2-1; Wikipédia 2-1, 1-2
- placar diferente na matriz da Wikipédia — Young Boys x Servette: ogol 1-1; Wikipédia 1-1, 0-2
- placar diferente na matriz da Wikipédia — Young Boys x Luzern: ogol 2-1; Wikipédia 2-1, 1-1
- placar diferente na matriz da Wikipédia — Young Boys x Lugano: ogol 1-0; Wikipédia 1-0, 0-1
- tabela da Wikipédia x jogos — Neuchâtel Xamax tabela [22, 12, 8, 2, 36, 20, 44] jogos [22, 12, 8, 2, 37, 21, 44] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — St. Gallen tabela [22, 6, 10, 6, 20, 26, 28] jogos [22, 7, 9, 6, 21, 26, 30] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Basel tabela [22, 5, 11, 6, 32, 32, 26] jogos [22, 5, 10, 7, 32, 33, 25] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Luzern tabela [22, 4, 11, 7, 27, 32, 23] jogos [22, 4, 11, 7, 28, 33, 23] (a tabela da RSSSF fecha com os jogos)

### 1997/98

- 44 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: Young Boys x Lugano (1998-02-28)
- 12 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Kriens x Étoile Carouge (1998-03-01)
- placar diferente na matriz da Wikipédia — Zürich x Étoile Carouge: ogol 3-0; Wikipédia 5-3
- placar diferente na matriz da Wikipédia — Neuchâtel Xamax x Kriens: ogol 4-1; Wikipédia 4-1, 1-1
- placar diferente na matriz da Wikipédia — Neuchâtel Xamax x Basel: ogol 3-0; Wikipédia 3-0, 2-1
- placar diferente na matriz da Wikipédia — Neuchâtel Xamax x Étoile Carouge: ogol 6-2; Wikipédia 6-2, 0-0
- placar diferente na matriz da Wikipédia — Kriens x Neuchâtel Xamax: ogol 1-1; Wikipédia 1-1, 4-4
- placar diferente na matriz da Wikipédia — Kriens x Basel: ogol 3-1; Wikipédia 3-1, 1-3
- placar diferente na matriz da Wikipédia — Kriens x Étoile Carouge: ogol 2-0; Wikipédia 2-0, 2-1
- placar diferente na matriz da Wikipédia — Basel x Neuchâtel Xamax: ogol 1-4; Wikipédia 1-4, 3-6
- placar diferente na matriz da Wikipédia — Basel x Kriens: ogol 4-1; Wikipédia 4-1, 4-2
- placar diferente na matriz da Wikipédia — Basel x Étoile Carouge: ogol 0-0; Wikipédia 0-0, 3-1
- placar diferente na matriz da Wikipédia — Étoile Carouge x Neuchâtel Xamax: ogol 0-4; Wikipédia 0-4, 1-2
- placar diferente na matriz da Wikipédia — Étoile Carouge x Kriens: ogol 0-2; Wikipédia 0-2, 2-0
- placar diferente na matriz da Wikipédia — Étoile Carouge x Basel: ogol 2-1; Wikipédia 2-1, 2-0

### 1998/99

- 44 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: Lugano x Delémont (1999-02-28)
- 12 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Young Boys x Sion (1999-03-06)
- Lugano x Luzern (1998-11-08): DA no ogol; fica 0-3 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Sion x Lugano: ogol 2-0; Wikipédia 2-0, 0-2
- placar diferente na matriz da Wikipédia — Sion x Young Boys: ogol 1-1; Wikipédia 1-1, 3-1
- placar diferente na matriz da Wikipédia — Sion x Aarau: ogol 3-2; Wikipédia 3-2, 1-1
- placar diferente na matriz da Wikipédia — Lugano x Sion: ogol 2-2; Wikipédia 2-2, 1-0
- placar diferente na matriz da Wikipédia — Lugano x Young Boys: ogol 2-2; Wikipédia 2-2, 2-0
- placar diferente na matriz da Wikipédia — Lugano x Aarau: ogol 0-2; Wikipédia 0-2, 1-2
- placar diferente na matriz da Wikipédia — Young Boys x Sion: ogol 3-0; Wikipédia 3-0, 3-1
- placar diferente na matriz da Wikipédia — Young Boys x Lugano: ogol 0-1; Wikipédia 0-1, 0-3
- placar diferente na matriz da Wikipédia — Young Boys x Aarau: ogol 1-1; Wikipédia 1-1, 4-1
- placar diferente na matriz da Wikipédia — Aarau x Sion: ogol 2-2; Wikipédia 2-2, 4-1
- placar diferente na matriz da Wikipédia — Aarau x Lugano: ogol 2-0; Wikipédia 2-0, 0-1
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Neuchâtel Xamax', 'Luzern'])

### 1999/00

- 44 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: Thun x Baden (2000-03-12)
- 12 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Delémont x Lugano (2000-03-12)
- Neuchâtel Xamax x Zürich (1999-12-12): DA no ogol; fica 3-0 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Aarau x Delémont: ogol 4-2; Wikipédia 4-2, 5-2
- placar diferente na matriz da Wikipédia — Aarau x Lugano: ogol 0-2; Wikipédia 0-2, 2-2
- placar diferente na matriz da Wikipédia — Aarau x Zürich: ogol 1-1; Wikipédia 1-1, 0-0
- placar diferente na matriz da Wikipédia — Delémont x Aarau: ogol 4-2; Wikipédia 4-2, 0-1
- placar diferente na matriz da Wikipédia — Delémont x Lugano: ogol 1-0; Wikipédia 1-0, 0-3
- placar diferente na matriz da Wikipédia — Delémont x Zürich: ogol 2-2; Wikipédia 2-2, 0-2
- placar diferente na matriz da Wikipédia — Lugano x Aarau: ogol 4-1; Wikipédia 4-1, 3-2
- placar diferente na matriz da Wikipédia — Lugano x Delémont: ogol 1-2; Wikipédia 1-2, 1-1
- placar diferente na matriz da Wikipédia — Lugano x Zürich: ogol 1-1; Wikipédia 1-1, 2-1
- placar diferente na matriz da Wikipédia — Yverdon-Sport x Lausanne-Sport: ogol 0-0, 1-0; Wikipédia 0-0, 2-3
- placar diferente na matriz da Wikipédia — Yverdon-Sport x Luzern: ogol 2-3, 3-0; Wikipédia 3-0, 1-0
- placar diferente na matriz da Wikipédia — Zürich x Aarau: ogol 0-1; Wikipédia 0-1, 1-0
- placar diferente na matriz da Wikipédia — Zürich x Delémont: ogol 3-1; Wikipédia 3-1, 0-3
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Luzern', 'Servette'])

### 2000/01

- 44 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: Wil x Young Boys (2001-02-24)
- 12 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Neuchâtel Xamax x Yverdon-Sport (2001-02-25)
- placar diferente na matriz da Wikipédia — Aarau x Yverdon-Sport: ogol 4-3; Wikipédia 4-3, 0-0
- placar diferente na matriz da Wikipédia — Aarau x Neuchâtel Xamax: ogol 2-0; Wikipédia 2-0, 1-1
- placar diferente na matriz da Wikipédia — Aarau x Luzern: ogol 3-3; Wikipédia 3-3, 3-0
- placar diferente na matriz da Wikipédia — Yverdon-Sport x Aarau: ogol 3-3; Wikipédia 3-3, 1-1
- placar diferente na matriz da Wikipédia — Yverdon-Sport x Neuchâtel Xamax: ogol 4-0; Wikipédia 4-0, 3-2
- placar diferente na matriz da Wikipédia — Yverdon-Sport x Luzern: ogol 3-1; Wikipédia 3-1, 1-1
- placar diferente na matriz da Wikipédia — Neuchâtel Xamax x Aarau: ogol 1-5; Wikipédia 1-5, 3-2
- placar diferente na matriz da Wikipédia — Neuchâtel Xamax x Luzern: ogol 1-1; Wikipédia 1-1, 2-2
- placar diferente na matriz da Wikipédia — Luzern x Aarau: ogol 0-0; Wikipédia 0-0, 3-0
- placar diferente na matriz da Wikipédia — Luzern x Yverdon-Sport: ogol 2-0; Wikipédia 2-0, 4-3
- placar diferente na matriz da Wikipédia — Luzern x Neuchâtel Xamax: ogol 2-0; Wikipédia 2-0, 2-3
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Basel', 'Servette'])

### 2001/02

- 44 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: Delémont x Lausanne-Sport (2002-02-24)
- 12 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Neuchâtel Xamax x Aarau (2002-02-24)
- St. Gallen x Sion (2001-08-26): fica 3-0 (o Sion escalou 6 estrangeiros (o limite era 5): W.O. 3-0 para o St. Gallen (RSSSF; em campo, 0-1))
- placar diferente na matriz da Wikipédia — Basel x St. Gallen: ogol 1-2, 2-2; Wikipédia 2-1, 1-2
- placar diferente na matriz da Wikipédia — Basel x Sion: ogol 2-1, 4-0; Wikipédia 2-2, 4-0
- placar diferente na matriz da Wikipédia — Lugano x St. Gallen: ogol 1-0, 1-1; Wikipédia 0-1, 1-0
- placar diferente na matriz da Wikipédia — Lugano x Sion: ogol 0-1, 2-0; Wikipédia 1-1, 2-0
- placar diferente na matriz da Wikipédia — Grasshopper x St. Gallen: ogol 3-3, 6-1; Wikipédia 0-3, 3-3
- placar diferente na matriz da Wikipédia — Grasshopper x Sion: ogol 0-3, 1-0; Wikipédia 6-1, 1-0
- placar diferente na matriz da Wikipédia — St. Gallen x Basel: ogol 1-3, 3-3; Wikipédia 8-1, 1-3
- placar diferente na matriz da Wikipédia — St. Gallen x Lugano: ogol 0-0, 0-1; Wikipédia 5-0, 0-0
- placar diferente na matriz da Wikipédia — St. Gallen x Grasshopper: ogol 0-0, 2-2; Wikipédia 2-1, 2-2
- placar diferente na matriz da Wikipédia — St. Gallen x Sion: ogol 2-1, 3-0; Wikipédia 0-1, 2-1
- placar diferente na matriz da Wikipédia — St. Gallen x Young Boys: ogol 3-1, 4-1; Wikipédia 1-0, 3-1
- placar diferente na matriz da Wikipédia — St. Gallen x Aarau: ogol 1-1; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — St. Gallen x Neuchâtel Xamax: ogol 4-3; Wikipédia 0-4
- placar diferente na matriz da Wikipédia — St. Gallen x Lausanne-Sport: ogol 3-0; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — St. Gallen x Luzern: ogol 1-1; Wikipédia 3-1
- ... e mais 35 pares com placar diferente na matriz da Wikipédia

### 2002/03

- 30 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: Aarau x Sion (2003-03-01)
- 12 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: St. Gallen x Luzern (2003-03-02)
- placar diferente na matriz da Wikipédia — Luzern x St. Gallen: ogol 1-0; Wikipédia 1-0, 1-5
- placar diferente na matriz da Wikipédia — Luzern x Delémont: ogol 3-0; Wikipédia 3-0, 5-0
- placar diferente na matriz da Wikipédia — Luzern x Aarau: ogol 2-0; Wikipédia 2-0, 0-1
- placar diferente na matriz da Wikipédia — St. Gallen x Luzern: ogol 5-0; Wikipédia 5-0, 4-2
- placar diferente na matriz da Wikipédia — St. Gallen x Delémont: ogol 3-0; Wikipédia 3-0, 2-0
- placar diferente na matriz da Wikipédia — St. Gallen x Aarau: ogol 1-0; Wikipédia 1-0, 0-0
- placar diferente na matriz da Wikipédia — Delémont x Luzern: ogol 2-2; Wikipédia 2-2, 3-3
- placar diferente na matriz da Wikipédia — Delémont x St. Gallen: ogol 6-2; Wikipédia 6-2, 1-4
- placar diferente na matriz da Wikipédia — Delémont x Aarau: ogol 2-1; Wikipédia 2-1, 1-2
- placar diferente na matriz da Wikipédia — Aarau x Luzern: ogol 1-2; Wikipédia 1-2, 4-2
- placar diferente na matriz da Wikipédia — Aarau x St. Gallen: ogol 1-1; Wikipédia 1-1, 1-0
- placar diferente na matriz da Wikipédia — Aarau x Delémont: ogol 3-0; Wikipédia 3-0, 2-0

### 2003/04

- sem ocorrências

### 2004/05

- 162 jogos para 10 clubes (esperados 180)
- hora do ogol que passa da meia-noite no horário de Zurique (a marca de hora desconhecida do ogol), fica sem hora: 35 jogos

### 2005/06

- hora do ogol que passa da meia-noite no horário de Zurique (a marca de hora desconhecida do ogol), fica sem hora: 10 jogos

### 2006/07

- Aarau x St. Gallen (2006-09-17): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Zürich x St. Gallen (2007-04-01): IJ no ogol; fica 3-0 pela matriz da Wikipédia

### 2007/08

- hora do ogol que passa da meia-noite no horário de Zurique (a marca de hora desconhecida do ogol), fica sem hora: Sion x Grasshopper (2008-02-01, 21:00 no ogol); Zürich x Thun (2008-02-01, 21:00 no ogol)

### 2008/09

- placar diferente na ESPN — Young Boys x Basel (2009-02-07): 3-2, ESPN 2-1

### 2009/10

- sem ocorrências

### 2010/11

- 2 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: Bellinzona x Servette (2011-05-28)

### 2011/12

- 2 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: Sion x Aarau (2012-05-26)
- Neuchâtel Xamax: excluído pela federação em janeiro de 2012 (sem licença, falência), depois de 18 rodadas; os jogos que fez valem para os adversários (34 jogos cada na tabela da Wikipédia), e ele fica sem números na tabela; os 18 jogos dele ficam no pacote
- Grasshopper x Zürich (2011-10-02): DA no ogol; fica 3-0 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Servette x Sion: ogol 0-2, 2-2; Wikipédia 0-2, 5-2
- placar diferente na matriz da Wikipédia — Sion x Basel: ogol 0-1, 0-3; Wikipédia 0-1, 4-3
- placar diferente na matriz da Wikipédia — Sion x Lausanne-Sport: ogol 1-0, 1-0; Wikipédia 1-0, 4-2
- placar diferente na matriz da Wikipédia — Sion x Luzern: ogol 1-1, 1-3; Wikipédia 1-1, 3-0
- placar diferente na matriz da Wikipédia — Sion x Servette: ogol 0-1, 0-4; Wikipédia 0-4, 5-1
- placar diferente na matriz da Wikipédia — Sion x Thun: ogol 1-0, 2-0; Wikipédia 2-0, 5-0
- placar diferente na matriz da Wikipédia — Sion x Young Boys: ogol 0-1, 1-2; Wikipédia 1-2, 6-2
- placar diferente na matriz da Wikipédia — Sion x Zürich: ogol 1-0, 2-1; Wikipédia 1-0, 4-0
- placar diferente na matriz da Wikipédia — Thun x Sion: ogol 0-3, 1-1; Wikipédia 0-3, 3-4
- placar diferente na matriz da Wikipédia — Young Boys x Sion: ogol 1-1, 3-0; Wikipédia 1-1, 3-5
- tabela da Wikipédia x jogos — Basel tabela [34, 22, 8, 4, 78, 32, 74] jogos [34, 22, 8, 4, 78, 33, 74]
- tabela da Wikipédia x jogos — Neuchâtel Xamax tabela [0, 0, 0, 0, 0, 0, 0] jogos [18, 7, 5, 6, 22, 22, 26]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['Grasshopper', 'Sion'])
- 162 jogos para 10 clubes (esperados 180)

### 2012/13

- sem ocorrências

### 2013/14

- sem ocorrências

### 2014/15

- placar diferente na matriz da Wikipédia — Basel x Grasshopper: ogol 2-0, 2-1; Wikipédia 2-0, 2-0

### 2015/16

- placar diferente na ESPN — Grasshopper x Basel (2015-07-25): 2-3, ESPN 1-3
- placar diferente na ESPN — Grasshopper x Lugano (2015-08-08): 6-1, ESPN 5-1
- placar diferente na ESPN — St. Gallen x Grasshopper (2015-08-23): 0-2, ESPN 0-1
- placar diferente na ESPN — Basel x Lugano (2015-09-26): 3-1, ESPN 3-0

### 2016/17

- sem ocorrências

### 2017/18

- Lausanne-Sport x Thun (2018-05-13): SUSP no ogol; fica 0-3 pela matriz da Wikipédia

### 2018/19

- Sion x Grasshopper (2019-03-16): SUSP no ogol; fica 3-0 pela matriz da Wikipédia
- football-data — Luzern x Grasshopper (2019-05-12): ogol 2-1, 4-0, football-data 3-0

### 2019/20

- sem ocorrências

### 2020/21

- sem ocorrências

### 2021/22

- sem ocorrências

### 2022/23

- Servette x Luzern (2023-03-12): fica 0-3, decidido fora de campo (nota da matriz da Wikipédia); o ogol dá 0-1
- football-data — Servette x Luzern (2023-03-12): ogol 1-1, 0-3, football-data 0-1

### 2023/24

- tabela da RSSSF sem casar pelos números com a da Wikipédia (0 linhas iguais)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Winterthur', 'Basel'])
- 228 jogos para 12 clubes (esperados 132)

### 2024/25

- tabela da RSSSF sem casar pelos números com a da Wikipédia (0 linhas iguais)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Luzern', 'Zürich'])
- 228 jogos para 12 clubes (esperados 132)

### 2025/26

- tabela da RSSSF sem casar pelos números com a da Wikipédia (0 linhas iguais)
- 228 jogos para 12 clubes (esperados 132)

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_sui.py`, pela linhagem do clube (o alvo do link da Wikipédia, seguindo os redirecionamentos). Pelos links: Cantonal Neuchâtel e Neuchâtel Xamax; Montriond e Lausanne-Sport; FC Genf e Urania Genève; Stella Fribourg e Fribourg; Concordia Yverdon e Yverdon-Sport; SC Zug e Zug 94. O "American Wanderers" de 1903/04 e 1904/05 é o Anglo-American Club. O Chiasso tem o mesmo nome do ita-1.
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Autores dos gols e cartões** antes da cobertura da ESPN.
- **Rodadas até 1932/33** (só a data).
- **O grupo de acesso e rebaixamento de 1987/88 a 2002/03** (com clubes da 2ª divisão; fora do escopo).
- **Rodadas com só o intervalo de datas na RSSSF** (D-228): na 1ª divisão, só a 24ª de 1968/69 ("[May 17-18]", 7 jogos), que vem do ogol: os 7 ficam com o dia dele (17 ou 18/05), todos dentro do intervalo, com "data entre 17 e 18/05 (a página dá só o intervalo; dia do ogol)" (D-245, 26/12/2026). Nas páginas lidas jogo a jogo (até 1932/33) não há nenhum; se houver, o jogo fica sem data, com "data entre ...".
