# Campeonato Austríaco (1ª divisão) — coleta de dados

Gerado por `python coleta/aut-1/importar.py`. Pacote em `data/coleta/aut-1/pacote/`.

**Edições:** 114, de 1911/12 a 2025/26: os 114 títulos que a federação reconhece.

**Total:** 18673 jogos, 62589 gols, 81 clubes. Autores dos gols e cartões pela ESPN, nas temporadas que ela cobre.

**Hora:** a hora local do jogo, no horário de Viena (`Europe/Vienna`; PE-T1): 3673 pela ESPN (em UTC), 4088 pelo ogol (no horário de Brasília), 9 pelo football-data (no horário do Reino Unido), convertidas por `coleta/comum-europa/fuso.py`. A ESPN vem na frente; depois, o ogol; depois, o football-data. Conferência: ogol e ESPN dão a mesma hora em 3569 de 3618 jogos; football-data e ESPN dão a mesma hora em 2492 de 2497 jogos; ogol e football-data dão a mesma hora em 2430 de 2470 jogos. 34 horas do ogol ficam de fora (30 passam da meia-noite no horário local e 4 caem antes das 08:00 ou depois das 22:59): é a marca de hora desconhecida do ogol. Até 1964/65 o ogol já dá a hora local, e ela fica como vem: com a hora de Brasília, os jogos de inverno, de domingo à tarde, começariam às 18:00 ou depois, antes dos refletores.

**Fontes:**
- ogol (zerozero): base dos jogos em todas as temporadas, com data, hora e rodada; calendários em `data/cache/ogol-aut-1/`;
- Wikipédia (en): tabelas (ordem oficial, punições, pontos dos grupos finais) e matriz de resultados (conferência);
- RSSSF: página de cada temporada (tabela), lista de campeões e de artilheiros;
- football-data (hora, conferência) e ESPN (autores dos gols e cartões), nas temporadas que cobrem.

**Regras:** cada tabela publicada é comparada com a tabela calculada dos jogos. A ordem da classificação final é a oficial (com grupos finais, o grupo do título, depois o de rebaixamento, depois a fase regular). Pontos 2-1-0 até 1994/95 e 3-1-0 depois. Rebaixado = clube que não está na 1ª divisão na temporada seguinte (antes de uma temporada sem campeão, a marca da tabela). O grupo intermediário com clubes da 2ª divisão (1985/86 a 1992/93) e os play-offs de acesso ficam de fora.

**Desempate:** o critério calculado que reproduz a ordem oficial (média de gols em 48 tabelas, saldo em 83, confronto direto em 7).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1911/12 | 11 | 110 | 518 | 0 | 1 / 1 | Rapid Viena | — |
| 1912/13 | 10 | 90 | 344 | 0 | 2 / 0 | Rapid Viena | — |
| 1913/14 | 10 | 90 | 371 | 0 | 2 / 0 | Wiener AF | — |
| 1914/15 | 10 | 45 | 214 | 0 | 2 / 0 | Wiener AC | — |
| 1915/16 | 10 | 90 | 429 | 0 | 2 / 0 | Rapid Viena | — |
| 1916/17 | 10 | 90 | 414 | 0 | 2 / 0 | Rapid Viena | — |
| 1917/18 | 10 | 90 | 361 | 0 | 2 / 0 | Floridsdorfer AC | — |
| 1918/19 | 10 | 90 | 374 | 0 | 2 / 0 | Rapid Viena | — |
| 1919/20 | 12 | 132 | 453 | 0 | 2 / 0 | Rapid Viena | — |
| 1920/21 | 13 | 156 | 571 | 0 | 2 / 0 | Rapid Viena | — |
| 1921/22 | 13 | 156 | 573 | 0 | 2 / 0 | Wiener Sport-Club | — |
| 1922/23 | 13 | 156 | 593 | 0 | 2 / 0 | Rapid Viena | — |
| 1923/24 | 12 | 132 | 459 | 0 | 2 / 0 | Austria Viena | — |
| 1924/25 | 11 | 110 | 411 | 0 | 2 / 0 | Hakoah Viena | — |
| 1925/26 | 13 | 156 | 674 | 0 | 2 / 0 | Austria Viena | — |
| 1926/27 | 13 | 156 | 657 | 0 | 2 / 0 | Admira Wacker | — |
| 1927/28 | 13 | 156 | 655 | 0 | 2 / 0 | Admira Wacker | — |
| 1928/29 | 12 | 132 | 527 | 0 | 1 / 1 | Rapid Viena | — |
| 1929/30 | 11 | 110 | 463 | 0 | 2 / 0 | Rapid Viena | — |
| 1930/31 | 10 | 90 | 455 | 0 | 2 / 0 | First Vienna | — |
| 1931/32 | 12 | 132 | 520 | 0 | 1 / 1 | Admira Wacker | — |
| 1932/33 | 12 | 132 | 503 | 0 | 2 / 0 | First Vienna | — |
| 1933/34 | 12 | 132 | 576 | 0 | 2 / 0 | Admira Wacker | — |
| 1934/35 | 12 | 132 | 537 | 0 | 2 / 0 | Rapid Viena | — |
| 1935/36 | 12 | 132 | 541 | 0 | 2 / 0 | Admira Wacker | — |
| 1936/37 | 12 | 132 | 484 | 0 | 2 / 0 | Admira Wacker | — |
| 1937/38 | 10 | 90 | 390 | 0 | 2 / 0 | Rapid Viena | — |
| 1938/39 | 10 | 90 | 449 | 0 | 2 / 0 | Admira Wacker | — |
| 1939/40 | 8 | 56 | 295 | 0 | 2 / 0 | Rapid Viena | — |
| 1940/41 | 10 | 90 | 483 | 0 | 1 / 1 | Rapid Viena | — |
| 1941/42 | 9 | 72 | 349 | 0 | 2 / 0 | First Vienna | — |
| 1942/43 | 11 | 110 | 549 | 0 | 2 / 0 | First Vienna | — |
| 1943/44 | 9 | 72 | 355 | 0 | 2 / 0 | First Vienna | — |
| 1945/46 | 12 | 132 | 691 | 0 | 2 / 0 | Rapid Viena | — |
| 1946/47 | 11 | 110 | 445 | 0 | 1 / 1 | Wacker Viena | — |
| 1947/48 | 10 | 90 | 389 | 0 | 2 / 0 | Rapid Viena | — |
| 1948/49 | 10 | 90 | 411 | 0 | 2 / 0 | Austria Viena | — |
| 1949/50 | 13 | 156 | 750 | 0 | 2 / 0 | Austria Viena | — |
| 1950/51 | 13 | 156 | 798 | 0 | 2 / 0 | Rapid Viena | — |
| 1951/52 | 14 | 182 | 806 | 0 | 2 / 0 | Rapid Viena | — |
| 1952/53 | 14 | 182 | 848 | 0 | 2 / 0 | Austria Viena | — |
| 1953/54 | 14 | 182 | 789 | 0 | 2 / 0 | Rapid Viena | — |
| 1954/55 | 14 | 182 | 761 | 0 | 2 / 0 | First Vienna | — |
| 1955/56 | 14 | 182 | 814 | 0 | 2 / 0 | Rapid Viena | — |
| 1956/57 | 14 | 182 | 833 | 0 | 2 / 0 | Rapid Viena | — |
| 1957/58 | 14 | 182 | 775 | 0 | 1 / 1 | Wiener Sport-Club | — |
| 1958/59 | 14 | 182 | 824 | 0 | 2 / 0 | Wiener Sport-Club | — |
| 1959/60 | 14 | 182 | 782 | 0 | 2 / 0 | Rapid Viena | — |
| 1960/61 | 14 | 182 | 731 | 0 | 2 / 0 | Austria Viena | — |
| 1961/62 | 14 | 182 | 660 | 0 | 2 / 0 | Austria Viena | — |
| 1962/63 | 14 | 182 | 580 | 0 | 2 / 0 | Austria Viena | — |
| 1963/64 | 14 | 182 | 637 | 0 | 2 / 0 | Rapid Viena | — |
| 1964/65 | 14 | 182 | 504 | 0 | 2 / 0 | LASK | — |
| 1965/66 | 14 | 182 | 582 | 0 | 2 / 0 | Admira Wacker | — |
| 1966/67 | 14 | 182 | 522 | 0 | 2 / 0 | Rapid Viena | — |
| 1967/68 | 14 | 182 | 536 | 0 | 2 / 0 | Rapid Viena | — |
| 1968/69 | 15 | 210 | 642 | 0 | 2 / 0 | Austria Viena | — |
| 1969/70 | 16 | 240 | 689 | 0 | 2 / 0 | Austria Viena | — |
| 1970/71 | 16 | 240 | 758 | 0 | 2 / 0 | Wacker Innsbruck | — |
| 1971/72 | 15 | 210 | 535 | 0 | 2 / 0 | Wacker Innsbruck | — |
| 1972/73 | 16 | 240 | 651 | 0 | 2 / 0 | Wacker Innsbruck | — |
| 1973/74 | 17 | 272 | 737 | 0 | 2 / 0 | VÖEST Linz | — |
| 1974/75 | 10 | 180 | 493 | 0 | 2 / 0 | Wacker Innsbruck | — |
| 1975/76 | 10 | 180 | 495 | 0 | 2 / 0 | Austria Viena | — |
| 1976/77 | 10 | 180 | 473 | 0 | 2 / 0 | Wacker Innsbruck | — |
| 1977/78 | 10 | 180 | 503 | 0 | 2 / 0 | Austria Viena | — |
| 1978/79 | 10 | 180 | 500 | 0 | 1 / 1 | Austria Viena | — |
| 1979/80 | 10 | 180 | 493 | 0 | 2 / 0 | Austria Viena | — |
| 1980/81 | 10 | 180 | 509 | 0 | 0 / 2 | Austria Viena | — |
| 1981/82 | 10 | 180 | 499 | 0 | 2 / 0 | Rapid Viena | — |
| 1982/83 | 16 | 240 | 701 | 0 | 2 / 0 | Rapid Viena | — |
| 1983/84 | 16 | 240 | 733 | 0 | 2 / 0 | Austria Viena | — |
| 1984/85 | 16 | 240 | 708 | 0 | 2 / 0 | Austria Viena | — |
| 1985/86 | 12 | 188 | 597 | 0 | 3 / 0 | Austria Viena | — |
| 1986/87 | 12 | 188 | 641 | 0 | 3 / 0 | Rapid Viena | — |
| 1987/88 | 12 | 188 | 624 | 0 | 3 / 0 | Rapid Viena | — |
| 1988/89 | 12 | 188 | 591 | 0 | 3 / 0 | Wacker Innsbruck | — |
| 1989/90 | 12 | 188 | 564 | 0 | 3 / 0 | Wacker Innsbruck | — |
| 1990/91 | 12 | 188 | 540 | 0 | 3 / 0 | Austria Viena | — |
| 1991/92 | 12 | 188 | 526 | 0 | 3 / 0 | Austria Viena | — |
| 1992/93 | 12 | 188 | 576 | 0 | 3 / 0 | Austria Viena | — |
| 1993/94 | 10 | 180 | 426 | 0 | 2 / 0 | Red Bull Salzburg | — |
| 1994/95 | 10 | 180 | 488 | 0 | 2 / 0 | Red Bull Salzburg | — |
| 1995/96 | 10 | 180 | 477 | 0 | 2 / 0 | Rapid Viena | — |
| 1996/97 | 10 | 180 | 449 | 0 | 2 / 0 | Red Bull Salzburg | — |
| 1997/98 | 10 | 180 | 492 | 0 | 2 / 0 | Sturm Graz | — |
| 1998/99 | 10 | 180 | 444 | 0 | 1 / 1 | Sturm Graz | Vorwärts Steyr -3 pontos |
| 1999/00 | 10 | 180 | 477 | 0 | 2 / 0 | Wacker Innsbruck | — |
| 2000/01 | 10 | 180 | 491 | 0 | 1 / 1 | Wacker Innsbruck | — |
| 2001/02 | 10 | 180 | 485 | 0 | 2 / 0 | Wacker Innsbruck | — |
| 2002/03 | 10 | 180 | 467 | 0 | 2 / 0 | Austria Viena | — |
| 2003/04 | 10 | 180 | 481 | 0 | 2 / 0 | Grazer AK | — |
| 2004/05 | 10 | 180 | 478 | 0 | 2 / 0 | Rapid Viena | — |
| 2005/06 | 10 | 180 | 472 | 0 | 2 / 0 | Austria Viena | — |
| 2006/07 | 10 | 180 | 493 | 341 | 1 / 1 | Red Bull Salzburg | Sturm Graz -13 pontos; Grazer AK -28 pontos |
| 2007/08 | 10 | 180 | 480 | 399 | 2 / 0 | Rapid Viena | — |
| 2008/09 | 10 | 180 | 588 | 557 | 2 / 0 | Red Bull Salzburg | — |
| 2009/10 | 10 | 180 | 528 | 520 | 2 / 0 | Red Bull Salzburg | — |
| 2010/11 | 10 | 180 | 467 | 459 | 2 / 0 | Sturm Graz | — |
| 2011/12 | 10 | 180 | 438 | 0 | 2 / 0 | Red Bull Salzburg | — |
| 2012/13 | 10 | 180 | 550 | 0 | 2 / 0 | Austria Viena | — |
| 2013/14 | 10 | 180 | 595 | 0 | 2 / 0 | Red Bull Salzburg | Admira Wacker -5 pontos |
| 2014/15 | 10 | 180 | 527 | 109 | 2 / 0 | Red Bull Salzburg | — |
| 2015/16 | 10 | 180 | 477 | 464 | 2 / 0 | Red Bull Salzburg | — |
| 2016/17 | 10 | 180 | 488 | 486 | 2 / 0 | Red Bull Salzburg | — |
| 2017/18 | 10 | 180 | 520 | 517 | 2 / 0 | Red Bull Salzburg | — |
| 2018/19 | 12 | 195 | 564 | 558 | 4 / 0 | Red Bull Salzburg | — |
| 2019/20 | 12 | 195 | 649 | 649 | 3 / 1 | Red Bull Salzburg | LASK -12 pontos |
| 2020/21 | 12 | 195 | 597 | 593 | 4 / 0 | Red Bull Salzburg | — |
| 2021/22 | 12 | 195 | 563 | 561 | 4 / 0 | Red Bull Salzburg | — |
| 2022/23 | 12 | 195 | 578 | 575 | 4 / 0 | Red Bull Salzburg | Austria Viena -3 pontos |
| 2023/24 | 12 | 195 | 503 | 503 | 4 / 0 | Sturm Graz | — |
| 2024/25 | 12 | 195 | 537 | 533 | 4 / 0 | Sturm Graz | — |
| 2025/26 | 12 | 195 | 527 | 525 | 4 / 0 | LASK | — |

## Conferência e ocorrências, temporada a temporada

### 1911/12

- Hertha Viena x First Vienna (1912-06-09): fica 3-0 (W.O., ogol), que fecha os resultados com as tabelas; placar de campo 3-4 pela matriz; as tabelas contam os gols de campo
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Austria Viena x Wiener AC, ogol 1912-06-29, RSSSF 1912-06-06)
- placar diferente na matriz da Wikipédia — Floridsdorfer AC x Wiener AF: ogol 1-1; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Hertha Viena x First Vienna: ogol 3-0; Wikipédia 3-4
- placar diferente na matriz da Wikipédia — Wiener AF x Floridsdorfer AC: ogol 3-1; Wikipédia 1-1
- tabela da Wikipédia x jogos — Floridsdorfer AC tabela [20, 9, 1, 10, 61, 53, 19] jogos [20, 9, 1, 10, 61, 54, 19] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Hertha Viena tabela [20, 6, 2, 12, 25, 50, 14] jogos [20, 6, 2, 12, 26, 50, 14] (a tabela da RSSSF fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 2 posições (ex.: ['Hertha Viena', 'Rudolfshügel'])

### 1912/13

- Hertha Viena x First Vienna (1913-03-02): fica 0-3 (W.O., ogol), que fecha os resultados com as tabelas; placar de campo 5-1 pela matriz; as tabelas contam os gols de campo
- Hertha Viena x Rudolfshügel (1913-03-09): fica 0-3 (W.O., ogol), que fecha os resultados com as tabelas; placar de campo 1-0 pela matriz; as tabelas contam os gols de campo
- Hertha Viena x Austria Viena (1913-04-13): fica 0-3 (W.O., ogol), que fecha os resultados com as tabelas; placar de campo 1-1 pela matriz; as tabelas contam os gols de campo
- Floridsdorfer AC x Hertha Viena (1913-06-01): fica 3-0 (W.O., ogol), que fecha os resultados com as tabelas; placar de campo 2-3 pela matriz; as tabelas contam os gols de campo
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Wiener AF x First Vienna, ogol 1912-12-08, RSSSF 1912-12-09)
- placar diferente na matriz da Wikipédia — Austria Viena x Wiener AC: ogol 2-1; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Floridsdorfer AC x Hertha Viena: ogol 3-0; Wikipédia 2-3
- placar diferente na matriz da Wikipédia — Hertha Viena x Austria Viena: ogol 0-3; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Hertha Viena x First Vienna: ogol 0-3; Wikipédia 5-1
- placar diferente na matriz da Wikipédia — Hertha Viena x Rudolfshügel: ogol 0-3; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Simmeringer SC x Wiener AF: ogol 1-6; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Wiener AC x Austria Viena: ogol 1-3; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Wiener AF x Simmeringer SC: ogol 0-1; Wikipédia 6-1
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 2 posições (ex.: ['Austria Viena', 'Wiener AC'])

### 1913/14

- Wiener Sport-Club x Wiener AF (1914-06-07): fica 0-3 (W.O., ogol), que fecha os resultados com as tabelas; placar de campo 3-2 pela matriz; as tabelas contam os gols de campo
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Floridsdorfer AC x Wiener Sport-Club, ogol 1913-11-01, RSSSF 1913-11-09)
- placar diferente na matriz da Wikipédia — First Vienna x Floridsdorfer AC: ogol 1-2; Wikipédia 2-4
- placar diferente na matriz da Wikipédia — First Vienna x Wiener AF: ogol 2-4; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Rudolfshügel x Wiener AF: ogol 3-4; Wikipédia 2-4
- placar diferente na matriz da Wikipédia — Wiener Sport-Club x Wiener AF: ogol 0-3; Wikipédia 3-2
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 2 posições (ex.: ['Wiener AF', 'Rapid Viena'])

### 1914/15

- Hertha Viena x Wiener Sport-Club (1915-03-21): fica 3-0 (empate de 1-1 em campo; vitória dada ao Hertha (RSSSF, oost15))
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Rapid Viena x Rudolfshügel, ogol 1915-04-11, RSSSF 1915-04-18)
- placar diferente na matriz da Wikipédia — Hertha Viena x Wiener Sport-Club: ogol 3-0; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Wacker Viena x Wiener Sport-Club: ogol 0-1; Wikipédia 4-2
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 2 posições (ex.: ['Hertha Viena', 'Floridsdorfer AC'])
- 45 jogos para 10 clubes (esperados 90)
- artilheiro sem um clube só na lista da Wikipédia alemã: Leopold Deutsch (FAC, WAC)

### 1915/16

- Wiener Sport-Club x Simmeringer SC (1915-08-29): fica 0-3 (4-0 em campo; o Sport-Club usou jogador irregular e a vitória foi dada ao Simmering (RSSSF, oost16))
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Rudolfshügel x Hertha Viena, ogol 1916-06-11, RSSSF 1916-06-06)
- placar diferente na matriz da Wikipédia — Hertha Viena x Rapid Viena: ogol 3-10; Wikipédia 1-8
- placar diferente na matriz da Wikipédia — Hertha Viena x Wacker Viena: ogol 0-0; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Hertha Viena x Wiener AF: ogol 0-6; Wikipédia 0-5
- placar diferente na matriz da Wikipédia — Hertha Viena x Wiener Sport-Club: ogol 1-2; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Rapid Viena x Hertha Viena: ogol 8-1; Wikipédia 10-3
- placar diferente na matriz da Wikipédia — Rudolfshügel x Wiener AF: ogol 3-3; Wikipédia 3-2
- placar diferente na matriz da Wikipédia — Simmeringer SC x Wiener AF: ogol 0-9; Wikipédia 0-6
- placar diferente na matriz da Wikipédia — Wacker Viena x Hertha Viena: ogol 3-1; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Wiener AF x Hertha Viena: ogol 5-0; Wikipédia 6-0
- placar diferente na matriz da Wikipédia — Wiener AF x Rudolfshügel: ogol 2-3; Wikipédia 3-3
- placar diferente na matriz da Wikipédia — Wiener AF x Simmeringer SC: ogol 6-0; Wikipédia 9-0
- placar diferente na matriz da Wikipédia — Wiener Sport-Club x Hertha Viena: ogol 2-0; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Wiener Sport-Club x Simmeringer SC: ogol 0-3; Wikipédia 4-0

### 1916/17

- placar diferente na matriz da Wikipédia — Austria Viena x Hertha Viena: ogol 1-2; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Austria Viena x Simmeringer SC: ogol 0-1; Wikipédia 7-2
- placar diferente na matriz da Wikipédia — Floridsdorfer AC x Simmeringer SC: ogol 2-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Hertha Viena x Austria Viena: ogol 2-2; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Hertha Viena x Rudolfshügel: ogol 1-6; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Hertha Viena x Wiener AC: ogol 2-4; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Hertha Viena x Wiener AF: ogol 0-3; Wikipédia 2-8
- placar diferente na matriz da Wikipédia — Hertha Viena x Wiener Sport-Club: ogol 1-4; Wikipédia 1-7
- placar diferente na matriz da Wikipédia — Rapid Viena x Simmeringer SC: ogol 5-2; Wikipédia 6-3
- placar diferente na matriz da Wikipédia — Rudolfshügel x Hertha Viena: ogol 1-1; Wikipédia 6-1
- placar diferente na matriz da Wikipédia — Rudolfshügel x Simmeringer SC: ogol 3-1; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Simmeringer SC x Austria Viena: ogol 2-7; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Simmeringer SC x Floridsdorfer AC: ogol 0-1; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Simmeringer SC x Rapid Viena: ogol 3-6; Wikipédia 2-5
- placar diferente na matriz da Wikipédia — Simmeringer SC x Rudolfshügel: ogol 0-3; Wikipédia 1-3
- ... e mais 9 pares com placar diferente na matriz da Wikipédia

### 1917/18

- placar diferente na matriz da Wikipédia — Austria Viena x Simmeringer SC: ogol 2-0; Wikipédia 5-1
- placar diferente na matriz da Wikipédia — Rudolfshügel x Wiener AF: ogol 2-2; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Simmeringer SC x Austria Viena: ogol 1-5; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Simmeringer SC x Wacker Viena: ogol 1-0; Wikipédia 4-0
- placar diferente na matriz da Wikipédia — Wiener AC x Simmeringer SC: ogol 0-1; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Wacker Viena x Simmeringer SC: ogol 0-4; Wikipédia 0-1
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 2 posições (ex.: ['Wiener AF', 'Rudolfshügel'])

### 1918/19

- sem ocorrências

### 1919/20

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Floridsdorfer AC x Wiener Sport-Club, ogol 1919-11-15, RSSSF 1919-11-16)

### 1920/21

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Austria Viena x Wiener AF, ogol 1920-09-08, RSSSF 1920-09-05)
- placar diferente na matriz da Wikipédia — Wacker Viena x First Vienna: ogol 1-2; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Wiener AF x Wiener AC: ogol 4-1; Wikipédia 3-1
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 2 posições (ex.: ['Simmeringer SC', 'First Vienna'])

### 1921/22

- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Wacker Viena x Hertha Viena, ogol 1922-01-22, RSSSF 1921-10-09)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Admira Wacker', 'Rudolfshügel'])

### 1922/23

- 10 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Hertha Viena x Wacker Viena, ogol 1922-10-14, RSSSF 1922-10-15)
- placar diferente na matriz da Wikipédia — First Vienna x Hertha Viena: ogol 2-2; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — First Vienna x Wacker Viena: ogol 1-1; Wikipédia 2-2
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 3 posições (ex.: ['First Vienna', 'Wiener Sport-Club'])

### 1923/24

- Wiener AF x Wiener Sport-Club (1923-10-20): fica 1-4 pela matriz da Wikipédia; o ogol dá 1-6, que fecha pior com as tabelas
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Hertha Viena x First Vienna, ogol 1923-11-24, RSSSF 1923-11-25)

### 1924/25

- Hakoah Viena x Austria Viena (1925-05-17): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-1
- placar diferente na matriz da Wikipédia — Hakoah Viena x Austria Viena: ogol 3-0; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Austria Viena x Hakoah Viena: ogol 1-0; Wikipédia 0-3
- placar diferente na matriz da Wikipédia — Austria Viena x Wiener AC: ogol 1-2; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Rapid Viena x Slovan HAC: ogol 4-2; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Slovan HAC x Rapid Viena: ogol 1-1; Wikipédia 2-4
- placar diferente na matriz da Wikipédia — Slovan HAC x Wacker Viena: ogol 2-2; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Wacker Viena x Slovan HAC: ogol 1-1; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Wiener AC x Austria Viena: ogol 2-0; Wikipédia 2-1

### 1925/26

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Admira Wacker x Slovan HAC, ogol 1925-09-05, RSSSF 1925-08-30)
- placar diferente na matriz da Wikipédia — Simmeringer SC x Hakoah Viena: ogol 3-6; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — First Vienna x Simmeringer SC: ogol 3-3; Wikipédia 3-5
- placar diferente na matriz da Wikipédia — Hakoah Viena x Simmeringer SC: ogol 2-2; Wikipédia 6-3
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 2 posições (ex.: ['Wiener Sport-Club', 'Wacker Viena'])

### 1926/27

- 6 datas do ogol com o ano errado, corrigidas pela RSSSF (mesmo dia e mês; ex.: Rapid Viena x Austria Viena, 1927-08-22 -> 1926-08-22)
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Wacker Viena x Rudolfshügel, ogol 1927-04-26, RSSSF 1927-05-26)
- placar diferente na matriz da Wikipédia — Simmeringer SC x Rapid Viena: ogol 2-2; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Brigittenauer AC x Rapid Viena: ogol 2-1; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Floridsdorfer AC x Rapid Viena: ogol 3-5; Wikipédia 1-10
- placar diferente na matriz da Wikipédia — Hakoah Viena x Admira Wacker: ogol 1-3; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Hakoah Viena x Rapid Viena: ogol 0-4; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Hakoah Viena: ogol 2-0; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Rapid Viena: ogol 2-0; Wikipédia 2-6
- placar diferente na matriz da Wikipédia — Rapid Viena x Simmeringer SC: ogol 2-1; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Rapid Viena x Brigittenauer AC: ogol 1-0; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Rapid Viena x Floridsdorfer AC: ogol 10-1; Wikipédia 5-3
- placar diferente na matriz da Wikipédia — Rapid Viena x Hakoah Viena: ogol 2-1; Wikipédia 4-0
- placar diferente na matriz da Wikipédia — Rapid Viena x Admira Wacker: ogol 6-2; Wikipédia 0-2

### 1927/28

- placar diferente na matriz da Wikipédia — Admira Wacker x Wiener AC: ogol 4-3; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Wiener AC x Admira Wacker: ogol 0-1; Wikipédia 3-4

### 1928/29

- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Hertha Viena x Wiener Sport-Club, ogol 1929-04-20, RSSSF 1929-06-09)
- placar diferente na matriz da Wikipédia — Wiener AC x Wiener Sport-Club: ogol 2-3; Wikipédia 1-3
- tabela da RSSSF x jogos — Slovan HAC tabela [22, 3, 4, 5, 37, 71, 10] jogos [22, 3, 4, 15, 37, 71, 10] (a tabela da Wikipédia fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 2 posições (ex.: ['Wiener Sport-Club', 'Floridsdorfer AC'])

### 1929/30

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Wiener Sport-Club x First Vienna, ogol 1929-10-12, RSSSF 1929-09-29)

### 1930/31

- sem ocorrências

### 1931/32

- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Hakoah Viena x Wiener Sport-Club, ogol 1931-10-04, RSSSF 1931-11-22)
- placar diferente na matriz da Wikipédia — Wacker Viena x Hakoah Viena: ogol 2-0; Wikipédia 0-0
- tabela da Wikipédia x jogos — Wiener AC tabela [22, 9, 6, 7, 45, 40, 24] jogos [22, 9, 6, 7, 44, 40, 24] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Slovan HAC tabela [22, 3, 5, 14, 20, 48, 11] jogos [22, 3, 5, 14, 20, 47, 11] (a tabela da RSSSF fecha com os jogos)
- Nicholson Viena não está na temporada seguinte, mas não caiu: o SC Nicholson jogou 1932/33 e passou a se chamar FC Wien em fevereiro de 1933 (RSSSF, oost33: "SC Nicholson changed name to FC Wien in February 1933"); no cadastro são dois clubes (pergunta ao Guilherme)

### 1932/33

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Wiener Sport-Club x Brigittenauer AC, ogol 1932-10-11, RSSSF 1932-10-22)
- placar diferente na matriz da Wikipédia — First Vienna x Libertas Viena: ogol 1-1; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — First Vienna x FC Wien: ogol 1-3; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Wiener Sport-Club x FC Wien: ogol 3-1; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Wiener Sport-Club x Admira Wacker: ogol 2-2; Wikipédia 3-1

### 1933/34

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Austria Viena x FC Wien, ogol 1933-10-04, RSSSF 1933-09-03)

### 1934/35

- placar diferente na matriz da Wikipédia — Libertas Viena x Wacker Viena: ogol 0-2; Wikipédia 2-3
- placar diferente na matriz da Wikipédia — Libertas Viena x Wiener AC: ogol 2-3; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Wacker Viena x Floridsdorfer AC: ogol 3-3, 8-4; Wikipédia 8-4

### 1935/36

- Austria Viena x Libertas Viena: derrota para os dois (o jogo não foi disputado e a federação deu derrota por 0-0 aos dois (nota da tabela da Wikipédia))
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Wacker Viena x Wiener AC, ogol 1935-10-06, RSSSF 1935-10-20)
- placar diferente na matriz da Wikipédia — Austria Viena x Libertas Viena: ogol None-None; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Wacker Viena x Austria Viena: ogol 3-1; Wikipédia 1-0

### 1936/37

- sem ocorrências

### 1937/38

- sem ocorrências

### 1938/39

- Amateure Fiat x Wacker Wiener Neustadt (1938-12-31): fica 3-0 (não disputado; vitória dada ao Amateure Fiat, sem gols nas tabelas ("DA" no ogol))
- nota de W.O. da RSSSF sem um jogo do ogol: [] x ['SC Wiener Neustadt'] [[awd 0:0 +/-; Neustadt didn't show]]
- placar diferente na matriz da Wikipédia — Amateure Fiat x Wacker Wiener Neustadt: ogol 3-0; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Wiener Sport-Club x Admira Wacker: ogol 1-1; Wikipédia 3-1

### 1939/40

- sem ocorrências

### 1940/41

- LASK x FC Wien (1940-10-20): fica 0-3 (3-3 em campo; o LASK usou jogador irregular e a vitória foi dada ao FC Wien, sem gols nas tabelas (RSSSF, oost41))
- Grazer SC x LASK (1941-02-16): fica 3-0 (o LASK não compareceu; vitória dada ao Grazer SC, sem gols nas tabelas (RSSSF, oost41))
- Floridsdorfer AC x Grazer SC (1941-02-23): fica 3-0 (o Grazer SC não compareceu; vitória dada ao Floridsdorfer AC, sem gols nas tabelas (RSSSF, oost41))
- LASK x First Vienna (1941-02-23): fica 0-3 (o LASK não compareceu; vitória dada ao First Vienna, sem gols nas tabelas (RSSSF, oost41))
- FC Wien x LASK (1941-04-06): fica 3-0 (o LASK não compareceu; vitória dada ao FC Wien, sem gols nas tabelas (RSSSF, oost41))
- placar diferente na matriz da Wikipédia — LASK x FC Wien: ogol 0-3; Wikipédia 3-3
- tabela da RSSSF x jogos — Rapid Viena tabela [18, 12, 4, 3, 82, 29, 28] jogos [18, 12, 4, 2, 82, 29, 28] (a tabela da Wikipédia fecha com os jogos)

### 1941/42

- 11 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: First Vienna x Sturm Graz (1941-08-31)
- Austria Viena x Floridsdorfer AC (1941-10-05): fica 0-3 (3-2 em campo; o Austria usou jogador irregular e a vitória foi dada ao Floridsdorfer AC, sem gols nas tabelas (RSSSF, oost42))
- placar diferente na matriz da Wikipédia — Austria Viena x Floridsdorfer AC: ogol 0-3; Wikipédia 3-2

### 1942/43

- Wacker Viena x Sturm Graz (1942-08-30): fica 3-0 (0-0 em campo; o Sturm usou jogador irregular e a vitória foi dada ao Wacker (RSSSF, oost43))
- Reichsbahn Viena x Wiener AC (1943-04-25): fica 3-0 (0-1 em campo; o Wiener AC usou jogador irregular e a vitória foi dada ao Ostbahn XI, sem gols nas tabelas (RSSSF, oost43))
- nota de W.O. da RSSSF sem um jogo do ogol: ['Wacker Viena'] x ['Sturm Graz'] [[original result 0-0; awarded 0-0 win to Rapid 2-4 FAC Wacker (ineligible player Sturm)]]
- nota de W.O. da RSSSF sem um jogo do ogol: [] x ['Wiener AC'] [[original result 0-1; awarded 0-0 win to Admira 1-2 Wacker Reichsbahn (ineligible player WAC)]]
- placar diferente na matriz da Wikipédia — Reichsbahn Viena x Wiener AC: ogol 3-0; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Wacker Viena x Sturm Graz: ogol 3-0, 8-1; Wikipédia 8-1
- rebaixados (Admira Wacker, Reichsbahn Viena, Sturm Graz) diferentes da marca da Wikipédia (Reichsbahn Viena, Sturm Graz)

### 1943/44

- sem ocorrências

### 1945/46

- sem ocorrências

### 1946/47

- 5 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Post SV Viena x Wiener AC, ogol 1947-03-10, RSSSF 1947-05-10)
- tabela da RSSSF x jogos — Wiener AC tabela [20, 6, 4, 10, 30, 45, 16] jogos [20, 6, 4, 10, 31, 45, 16] (a tabela da Wikipédia fecha com os jogos)

### 1947/48

- placar diferente na matriz da Wikipédia — First Vienna x Admira Wacker: ogol 0-1; Wikipédia 4-0

### 1948/49

- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Austria Viena x First Vienna, ogol 1948-09-11, RSSSF 1948-09-12)

### 1949/50

- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Austria Viena x Gloggnitz, ogol 1950-04-26, RSSSF 1950-04-23)

### 1950/51

- 7 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Austria Viena x Elektra Viena, ogol 1951-02-17, RSSSF 1951-03-17)

### 1951/52

- 9 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Grazer AK x LASK, ogol 1952-03-08, RSSSF 1952-03-09)

### 1952/53

- placar diferente na matriz da Wikipédia — Admira Wacker x Floridsdorfer AC: ogol 8-1; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Admira Wacker x FC Wien: ogol 0-0; Wikipédia 3-3
- placar diferente na matriz da Wikipédia — Admira Wacker x LASK: ogol 1-0; Wikipédia 4-3
- placar diferente na matriz da Wikipédia — Admira Wacker x Sturm Graz: ogol 1-1; Wikipédia 3-3
- placar diferente na matriz da Wikipédia — Admira Wacker x Wacker Viena: ogol 0-2; Wikipédia 1-5
- placar diferente na matriz da Wikipédia — Austria Viena x FC Wien: ogol 9-0; Wikipédia 3-2
- placar diferente na matriz da Wikipédia — Austria Viena x Grazer SC: ogol 12-3; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Austria Viena x LASK: ogol 3-0; Wikipédia 3-2
- placar diferente na matriz da Wikipédia — Austria Viena x VfB Mödling: ogol 10-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Austria Viena x Sturm Graz: ogol 3-1; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Austria Viena x Wacker Viena: ogol 1-1; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — First Vienna x Grazer SC: ogol 9-1; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — First Vienna x LASK: ogol 3-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — First Vienna x VfB Mödling: ogol 0-1; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — First Vienna x Rapid Viena: ogol 2-4; Wikipédia 4-2
- ... e mais 66 pares com placar diferente na matriz da Wikipédia

### 1953/54

- First Vienna x Simmeringer SC (1953-12-09): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-2
- Rapid Viena x Austria Viena (1954-03-07): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 3-4
- FC Wien x Floridsdorfer AC (1954-04-01): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 2-2
- LASK x FC Wien (1954-03-28): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Red Bull Salzburg: ogol 1-1; Wikipédia 2-3
- placar diferente na matriz da Wikipédia — Admira Wacker x Austria Viena: ogol 5-3; Wikipédia 2-3
- placar diferente na matriz da Wikipédia — Admira Wacker x First Vienna: ogol 2-2; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Admira Wacker x FC Wien: ogol 3-1; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Sturm Graz: ogol 2-0; Wikipédia 3-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Wiener AC: ogol 1-4; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Admira Wacker x Wiener Sport-Club: ogol 2-0; Wikipédia 5-3
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Admira Wacker: ogol 3-2; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Floridsdorfer AC: ogol 3-2; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Grazer AK: ogol 2-3; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Rapid Viena: ogol 1-3; Wikipédia 1-5
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Simmeringer SC: ogol 3-1; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Wiener Sport-Club: ogol 3-4; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Austria Viena x Admira Wacker: ogol 3-2; Wikipédia 3-5
- placar diferente na matriz da Wikipédia — Austria Viena x Floridsdorfer AC: ogol 6-0; Wikipédia 2-2
- ... e mais 73 pares com placar diferente na matriz da Wikipédia

### 1954/55

- Stadlau x Schwarz-Weiß Bregenz (1955-06-09): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- First Vienna x Red Bull Salzburg (1955-06-12): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Red Bull Salzburg: ogol 4-1; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Admira Wacker x First Vienna: ogol 1-6; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Admira Wacker x FC Wien: ogol 6-0; Wikipédia 3-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Kapfenberger SV: ogol 3-3; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Admira Wacker x LASK: ogol 2-1; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Admira Wacker x Rapid Viena: ogol 0-2; Wikipédia 2-5
- placar diferente na matriz da Wikipédia — Admira Wacker x Simmeringer SC: ogol 4-2; Wikipédia 2-3
- placar diferente na matriz da Wikipédia — Admira Wacker x Stadlau: ogol 1-2; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Admira Wacker x Wacker Viena: ogol 4-2; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Admira Wacker: ogol 2-2; Wikipédia 1-4
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x First Vienna: ogol 1-1; Wikipédia 0-3
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Kapfenberger SV: ogol 2-2; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x LASK: ogol 5-2; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Rapid Viena: ogol 1-1; Wikipédia 2-7
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Schwarz-Weiß Bregenz: ogol 4-0; Wikipédia 5-0
- ... e mais 81 pares com placar diferente na matriz da Wikipédia

### 1955/56

- Red Bull Salzburg x FC Wien (1956-03-11): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-2
- Red Bull Salzburg x Grazer AK (1955-10-01): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 3-4
- placar diferente na matriz da Wikipédia — Admira Wacker x Austria Viena: ogol 0-2; Wikipédia 3-4
- placar diferente na matriz da Wikipédia — Admira Wacker x FC Wien: ogol 7-1; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Admira Wacker x Rapid Viena: ogol 3-5; Wikipédia 0-4
- placar diferente na matriz da Wikipédia — Admira Wacker x Stadlau: ogol 2-0; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Wiener Sport-Club: ogol 1-3; Wikipédia 2-3
- placar diferente na matriz da Wikipédia — Austria Graz x Red Bull Salzburg: ogol 0-2; Wikipédia 2-3
- placar diferente na matriz da Wikipédia — Austria Graz x FC Wien: ogol 2-1; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Austria Graz x Rapid Viena: ogol 0-1; Wikipédia 0-7
- placar diferente na matriz da Wikipédia — Austria Graz x Simmeringer SC: ogol 1-6; Wikipédia 1-7
- placar diferente na matriz da Wikipédia — Austria Graz x Stadlau: ogol 1-2; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Austria Graz x Wacker Viena: ogol 0-1; Wikipédia 0-3
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Austria Graz: ogol 3-2; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Austria Viena: ogol 0-2; Wikipédia 2-4
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x First Vienna: ogol 6-4; Wikipédia 1-6
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x FC Wien: ogol 3-0; Wikipédia 0-2
- ... e mais 77 pares com placar diferente na matriz da Wikipédia

### 1956/57

- Kremser SC x Wiener AC (1957-03-17): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 2-2
- Wacker Viena x Wiener Sport-Club (1957-03-23): fica 0-3 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- Admira Wacker x Stadlau (1957-03-23): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 2-3
- First Vienna x Stadlau (1957-05-12): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Austria Viena: ogol 2-6; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Admira Wacker x Kremser SC: ogol 0-2; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Rapid Viena: ogol 1-2; Wikipédia 2-6
- placar diferente na matriz da Wikipédia — Admira Wacker x Stadlau: ogol 3-0; Wikipédia 2-3
- placar diferente na matriz da Wikipédia — Admira Wacker x Wacker Viena: ogol 5-2; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Wiener Sport-Club: ogol 2-3; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x First Vienna: ogol 0-2; Wikipédia 3-8
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Grazer AK: ogol 3-1; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Kremser SC: ogol 8-3; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Simmeringer SC: ogol 1-2; Wikipédia 4-2
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Wiener AC: ogol 2-3; Wikipédia 0-8
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Wiener Sport-Club: ogol 2-1; Wikipédia 2-6
- placar diferente na matriz da Wikipédia — Austria Viena x Admira Wacker: ogol 0-1; Wikipédia 6-2
- placar diferente na matriz da Wikipédia — Austria Viena x Kapfenberger SV: ogol 2-0; Wikipédia 5-2
- placar diferente na matriz da Wikipédia — Austria Viena x Sturm Graz: ogol 3-2; Wikipédia 3-1
- ... e mais 77 pares com placar diferente na matriz da Wikipédia

### 1957/58

- Wiener Sport-Club x Kremser SC (1958-03-01): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 3-3
- First Vienna x Wiener AC (1958-05-04): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-0
- placar diferente na matriz da Wikipédia — Admira Wacker x FC Wien: ogol 0-0; Wikipédia 4-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Grazer AK: ogol 2-2; Wikipédia 3-3
- placar diferente na matriz da Wikipédia — Admira Wacker x Kremser SC: ogol 0-1; Wikipédia 2-4
- placar diferente na matriz da Wikipédia — Admira Wacker x Rapid Viena: ogol 3-1; Wikipédia 2-7
- placar diferente na matriz da Wikipédia — Admira Wacker x Simmeringer SC: ogol 1-1; Wikipédia 3-5
- placar diferente na matriz da Wikipédia — Admira Wacker x Wacker Viena: ogol 2-2; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Wiener Sport-Club: ogol 0-4; Wikipédia 0-6
- placar diferente na matriz da Wikipédia — Austria Viena x FC Wien: ogol 3-1; Wikipédia 5-1
- placar diferente na matriz da Wikipédia — Austria Viena x Grazer AK: ogol 3-1; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Austria Viena x Kremser SC: ogol 3-3; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Austria Viena x Wacker Viena: ogol 0-1; Wikipédia 0-3
- placar diferente na matriz da Wikipédia — Austria Viena x Wiener Sport-Club: ogol 2-6; Wikipédia 3-6
- placar diferente na matriz da Wikipédia — First Vienna x Grazer AK: ogol 0-0; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — First Vienna x Kapfenberger SV: ogol 2-3; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — First Vienna x Sturm Graz: ogol 7-1; Wikipédia 2-1
- ... e mais 67 pares com placar diferente na matriz da Wikipédia
- tabela da RSSSF x jogos — FC Wien tabela [26, 3, 6, 17, 26, 70, 13] jogos [26, 3, 6, 17, 26, 70, 12] (a tabela da Wikipédia fecha com os jogos)
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: Olympia 33 x Wiener AC (1957-12-01, 07:30 no ogol)

### 1958/59

- Wacker Viena x Admira Wacker (1959-03-21): fica 0-3 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 3-1
- Kremser SC x Kapfenberger SV (1959-06-21): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 3-3
- 13 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Wiener Sport-Club x Kapfenberger SV, ogol 1958-12-07, RSSSF 1958-11-30)
- placar diferente na matriz da Wikipédia — Admira Wacker x DSV Leoben: ogol 8-1; Wikipédia 3-2
- placar diferente na matriz da Wikipédia — Admira Wacker x First Vienna: ogol 4-1; Wikipédia 1-4
- placar diferente na matriz da Wikipédia — Admira Wacker x Grazer AK: ogol 3-4; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Kapfenberger SV: ogol 2-1; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Simmeringer SC: ogol 0-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Wacker Viena: ogol 1-3; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Admira Wacker x Wiener Sport-Club: ogol 1-1; Wikipédia 2-6
- placar diferente na matriz da Wikipédia — Austria Viena x DSV Leoben: ogol 2-2; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Austria Viena x First Vienna: ogol 0-0; Wikipédia 5-2
- placar diferente na matriz da Wikipédia — Austria Viena x Grazer AK: ogol 0-0; Wikipédia 2-3
- placar diferente na matriz da Wikipédia — Austria Viena x Kapfenberger SV: ogol 2-0; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Austria Viena x Rapid Viena: ogol 1-4; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Austria Viena x Simmeringer SC: ogol 3-2; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Austria Viena x Wacker Viena: ogol 2-1; Wikipédia 5-2
- placar diferente na matriz da Wikipédia — Austria Viena x Wiener AC: ogol 1-3; Wikipédia 0-3
- ... e mais 77 pares com placar diferente na matriz da Wikipédia
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: Olympia 33 x Kremser SC (1959-06-07, 07:45 no ogol)

### 1959/60

- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Wiener AC: ogol 1-3; Wikipédia 2-7
- placar diferente na matriz da Wikipédia — Austria Viena x 1. Wiener Neustädter SC: ogol 7-0; Wikipédia 4-0
- placar diferente na matriz da Wikipédia — DSV Leoben x 1. Wiener Neustädter SC: ogol 5-1; Wikipédia 2-6
- placar diferente na matriz da Wikipédia — Kremser SC x Red Bull Salzburg: ogol 3-1; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Kremser SC x 1. Wiener Neustädter SC: ogol 3-4; Wikipédia 2-3
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: Admira Wacker x Wiener AC (1960-05-08, 07:45 no ogol)

### 1960/61

- Rapid Viena x Wacker Viena (1961-04-15): fica 0-3 (interrompido aos 65' com 1-1, quando um torcedor agrediu um jogador do Wacker; a federação deu 0-3 (RSSSF, oost61))
- Simmeringer SC x Austria Viena (1960-09-17): fica 0-3 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- Wiener AC x SVS Linz (1961-04-09): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 2-3
- SV Schwechat x LASK (1960-10-16): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-2
- Wiener AC x Rapid Viena (1961-05-20): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Austria Viena: ogol 3-1; Wikipédia 0-7
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Dornbirn: ogol 9-0; Wikipédia 1-5
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Grazer AK: ogol 2-3; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x SV Schwechat: ogol 1-2; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Simmeringer SC: ogol 1-1; Wikipédia 2-3
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x SVS Linz: ogol 1-1; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Wacker Viena: ogol 1-0; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Wiener AC: ogol 1-1; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x 1. Wiener Neustädter SC: ogol 0-3; Wikipédia 1-4
- placar diferente na matriz da Wikipédia — Austria Viena x Red Bull Salzburg: ogol 7-0; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Austria Viena x Grazer AK: ogol 1-1; Wikipédia 3-2
- placar diferente na matriz da Wikipédia — Austria Viena x Rapid Viena: ogol 2-1; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Austria Viena x Simmeringer SC: ogol 1-1; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Austria Viena x Wiener AC: ogol 2-0; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Dornbirn x Red Bull Salzburg: ogol 5-1; Wikipédia 0-9
- ... e mais 75 pares com placar diferente na matriz da Wikipédia

### 1961/62

- Kapfenberger SV x 1. Wiener Neustädter SC (1962-05-26): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-1
- 1. Wiener Neustädter SC x SV Schwechat (1961-12-02): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 2-4
- placar diferente na matriz da Wikipédia — Admira Wacker x SV Schwechat: ogol 6-2; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Admira Wacker x SVS Linz: ogol 2-0; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Admira Wacker x 1. Wiener Neustädter SC: ogol 5-0; Wikipédia 4-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Wiener Sport-Club: ogol 4-1; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Austria Viena x First Vienna: ogol 1-0; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Austria Viena x Rapid Viena: ogol 2-0; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Austria Viena x Salzburger AK: ogol 7-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Austria Viena x Simmeringer SC: ogol 4-0; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Austria Viena x SVS Linz: ogol 3-0; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Austria Viena x Wiener AC: ogol 1-1; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — First Vienna x Austria Viena: ogol 1-1; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — First Vienna x Kapfenberger SV: ogol 3-1; Wikipédia 1-4
- placar diferente na matriz da Wikipédia — First Vienna x LASK: ogol 1-3; Wikipédia 3-3
- placar diferente na matriz da Wikipédia — First Vienna x Rapid Viena: ogol 2-4; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — First Vienna x Simmeringer SC: ogol 2-3; Wikipédia 1-1
- ... e mais 82 pares com placar diferente na matriz da Wikipédia

### 1962/63

- 5 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: First Vienna x Austria Viena, ogol 1963-03-09, RSSSF 1963-03-10)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Red Bull Salzburg', 'Wacker Viena'])

### 1963/64

- Austria Viena x 1. Wiener Neustädter SC (1964-05-17): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-1
- SV Schwechat x Simmeringer SC (1964-05-16): fica 0-3 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 3-1
- First Vienna x SVS Linz (1964-04-19): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-0
- LASK x Kapfenberger SV (1964-04-18): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-3
- Grazer AK x Wiener AC (1964-04-26): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- Kapfenberger SV x Dornbirn (1964-04-25): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-2
- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: SV Schwechat x Rapid Viena, ogol 1963-11-19, RSSSF 1963-11-16)
- placar diferente na matriz da Wikipédia — Admira Wacker x Austria Viena: ogol 0-2; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Dornbirn: ogol 5-3; Wikipédia 4-2
- placar diferente na matriz da Wikipédia — Admira Wacker x First Vienna: ogol 3-3; Wikipédia 0-5
- placar diferente na matriz da Wikipédia — Admira Wacker x Grazer AK: ogol 3-3; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Admira Wacker x LASK: ogol 2-4; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Simmeringer SC: ogol 3-0; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Admira Wacker x 1. Wiener Neustädter SC: ogol 1-3; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Admira Wacker x Wiener Sport-Club: ogol 2-3; Wikipédia 7-1
- placar diferente na matriz da Wikipédia — Austria Viena x Admira Wacker: ogol 2-1; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Austria Viena x First Vienna: ogol 2-0; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Austria Viena x Grazer AK: ogol 1-2; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Austria Viena x Rapid Viena: ogol 3-2; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Austria Viena x Simmeringer SC: ogol 2-0; Wikipédia 2-3
- placar diferente na matriz da Wikipédia — Austria Viena x SVS Linz: ogol 6-3; Wikipédia 3-2
- placar diferente na matriz da Wikipédia — Austria Viena x Wiener AC: ogol 2-1; Wikipédia 0-1
- ... e mais 79 pares com placar diferente na matriz da Wikipédia

### 1964/65

- Admira Wacker x Kapfenberger SV (1965-04-30): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 2-2
- Wacker Viena x 1. Wiener Neustädter SC (1965-06-20): fica 0-3 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-0
- placar diferente na matriz da Wikipédia — Admira Wacker x Grazer AK: ogol 2-0; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Kapfenberger SV: ogol 3-0; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Rapid Viena: ogol 1-1; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Admira Wacker x SV Schwechat: ogol 0-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Admira Wacker x Wacker Innsbruck: ogol 1-0; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Wacker Viena: ogol 3-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Wiener Sport-Club: ogol 3-4; Wikipédia 2-3
- placar diferente na matriz da Wikipédia — Austria Viena x Kapfenberger SV: ogol 2-1; Wikipédia 4-1
- placar diferente na matriz da Wikipédia — Austria Viena x LASK: ogol 0-0; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Austria Viena x Wacker Innsbruck: ogol 0-4; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Austria Viena x Wiener Sport-Club: ogol 1-1; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — First Vienna x Kapfenberger SV: ogol 2-2; Wikipédia 5-2
- placar diferente na matriz da Wikipédia — First Vienna x Rapid Viena: ogol 1-3; Wikipédia 1-4
- placar diferente na matriz da Wikipédia — First Vienna x SV Schwechat: ogol 3-1; Wikipédia 5-1
- placar diferente na matriz da Wikipédia — First Vienna x Wacker Innsbruck: ogol 0-1; Wikipédia 1-3
- ... e mais 67 pares com placar diferente na matriz da Wikipédia
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: Wacker Viena x Wiener AC (1964-12-13, 07:45 no ogol)

### 1965/66

- Red Bull Salzburg x Grazer AK (1965-08-21): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-0
- placar diferente na matriz da Wikipédia — Admira Wacker x FC Kärnten: ogol 2-0; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Grazer AK: ogol 1-0; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Kapfenberger SV: ogol 5-2; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Admira Wacker x Rapid Viena: ogol 2-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Simmeringer SC: ogol 4-0; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Admira Wacker x Wiener Sport-Club: ogol 2-0; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — FC Kärnten x Admira Wacker: ogol 1-3; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — FC Kärnten x Red Bull Salzburg: ogol 4-1; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — FC Kärnten x Grazer AK: ogol 1-1; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — FC Kärnten x SV Schwechat: ogol 0-0; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — FC Kärnten x 1. Wiener Neustädter SC: ogol 2-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — FC Kärnten x Wiener Sport-Club: ogol 2-2; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x FC Kärnten: ogol 0-0; Wikipédia 1-4
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Grazer AK: ogol 3-0; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Kapfenberger SV: ogol 4-1; Wikipédia 0-1
- ... e mais 71 pares com placar diferente na matriz da Wikipédia
- SV Schwechat não está na temporada seguinte, mas não caiu: fundiu-se (por um tempo) com o Austria Viena depois da temporada e perdeu a vaga, que ficou com o 1. Wiener Neustädter SC (RSSSF, oost66)

### 1966/67

- Wiener Sport-Club x Sturm Graz (1967-04-01): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 2-2
- Rapid Viena x LASK (1967-04-29): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-4
- FC Kärnten x Wacker Viena (1967-05-21): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-0
- Kapfenberger SV x Schwarz-Weiß Bregenz (1967-02-26): fica 1-1 pela matriz da Wikipédia; o ogol dá 3-0, que fecha pior com as tabelas
- Schwarz-Weiß Bregenz x Kapfenberger SV (1967-05-20): fica 0-1 pela matriz da Wikipédia; o ogol dá 1-1, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Admira Wacker x First Vienna: ogol 0-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Grazer AK: ogol 0-0; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Admira Wacker x LASK: ogol 1-1; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Admira Wacker x Sturm Graz: ogol 4-1; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Wacker Viena: ogol 0-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — FC Kärnten x Austria Viena: ogol 1-0; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — FC Kärnten x LASK: ogol 1-0; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — FC Kärnten x Rapid Viena: ogol 0-1; Wikipédia 0-6
- placar diferente na matriz da Wikipédia — FC Kärnten x Schwarz-Weiß Bregenz: ogol 0-0; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — FC Kärnten x Sturm Graz: ogol 1-0; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — FC Kärnten x Wacker Viena: ogol 3-0; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Austria Viena x FC Kärnten: ogol 1-0; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Austria Viena x First Vienna: ogol 2-1; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Austria Viena x Grazer AK: ogol 1-1; Wikipédia 4-0
- placar diferente na matriz da Wikipédia — Austria Viena x Rapid Viena: ogol 0-1; Wikipédia 0-4
- ... e mais 61 pares com placar diferente na matriz da Wikipédia

### 1967/68

- Admira Wacker x Radenthein (1968-02-24): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 2-2
- Austria Viena x Rapid Viena (1967-09-02): fica 0-3 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 2-1
- First Vienna x LASK (1967-09-09): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-3
- Schwarz-Weiß Bregenz x Admira Wacker (1967-11-11): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 3-3
- Admira Wacker x Grazer AK (1967-11-18): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-1
- 74 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Wacker Innsbruck x FC Kärnten, ogol 1967-08-19, RSSSF 1967-08-20)
- placar diferente na matriz da Wikipédia — Admira Wacker x FC Kärnten: ogol 1-2; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Admira Wacker x Red Bull Salzburg: ogol 1-1; Wikipédia 2-4
- placar diferente na matriz da Wikipédia — Admira Wacker x Austria Viena: ogol 1-1; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Admira Wacker x SC Eisenstadt: ogol 0-4; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Admira Wacker x First Vienna: ogol 2-1; Wikipédia 2-3
- placar diferente na matriz da Wikipédia — Admira Wacker x Grazer AK: ogol 3-0; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Admira Wacker x LASK: ogol 3-2; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Radenthein: ogol 3-0; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Schwarz-Weiß Bregenz: ogol 3-3; Wikipédia 0-3
- placar diferente na matriz da Wikipédia — Admira Wacker x Sturm Graz: ogol 7-0; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — FC Kärnten x Admira Wacker: ogol 3-1; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — FC Kärnten x Red Bull Salzburg: ogol 2-1; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — FC Kärnten x Austria Viena: ogol 1-2; Wikipédia 0-9
- placar diferente na matriz da Wikipédia — FC Kärnten x First Vienna: ogol 2-0; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — FC Kärnten x Radenthein: ogol 1-1; Wikipédia 1-0
- ... e mais 72 pares com placar diferente na matriz da Wikipédia

### 1968/69

- FC Kärnten x Admira Wacker (1968-10-20): fica 3-0 (3-1 em campo; o Admira fez 3 substituições, só 2 eram permitidas, e a federação deu 3-0 (RSSSF, oost69))
- Rapid Viena x Wiener Sport-Club (1968-10-05): fica 0-3 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 2-2
- SC Eisenstadt x Schwarz-Weiß Bregenz (1969-05-03): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-2
- placar diferente na matriz da Wikipédia — Admira Wacker x FC Kärnten: ogol 4-1; Wikipédia 0-3
- placar diferente na matriz da Wikipédia — Admira Wacker x Red Bull Salzburg: ogol 0-0; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Admira Wacker x SC Eisenstadt: ogol 1-1; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Admira Wacker x LASK: ogol 1-0; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Rapid Viena: ogol 1-5; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Schwarz-Weiß Bregenz: ogol 3-0; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — FC Kärnten x Admira Wacker: ogol 3-0; Wikipédia 1-4
- placar diferente na matriz da Wikipédia — FC Kärnten x Red Bull Salzburg: ogol 1-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — FC Kärnten x SC Eisenstadt: ogol 2-2; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — FC Kärnten x Schwarz-Weiß Bregenz: ogol 0-0; Wikipédia 2-3
- placar diferente na matriz da Wikipédia — FC Kärnten x Wiener Sport-Club: ogol 0-0; Wikipédia 0-4
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Admira Wacker: ogol 2-0; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x FC Kärnten: ogol 0-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x SC Eisenstadt: ogol 3-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Grazer AK: ogol 6-0; Wikipédia 0-1
- ... e mais 81 pares com placar diferente na matriz da Wikipédia

### 1969/70

- Wiener Sport-Club x Red Bull Salzburg (1969-08-23): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- Austria Viena x Red Bull Salzburg (1969-09-06): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- FC Kärnten x Wacker Innsbruck (1970-04-25): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-2
- VÖEST Linz x Wacker Innsbruck (1970-05-10): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-5
- LASK x WSG Tirol (1970-05-16): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- placar diferente na matriz da Wikipédia — Admira Wacker x FC Kärnten: ogol 1-1; Wikipédia 2-3
- placar diferente na matriz da Wikipédia — Admira Wacker x Red Bull Salzburg: ogol 2-1; Wikipédia 0-4
- placar diferente na matriz da Wikipédia — Admira Wacker x First Vienna: ogol 1-1; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Admira Wacker x LASK: ogol 0-1; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Rapid Viena: ogol 2-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Admira Wacker x VÖEST Linz: ogol 1-0; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Wacker Innsbruck: ogol 2-1; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Admira Wacker x Wacker Viena: ogol 4-0; Wikipédia 2-4
- placar diferente na matriz da Wikipédia — FC Kärnten x Admira Wacker: ogol 3-2; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — FC Kärnten x Red Bull Salzburg: ogol 0-1; Wikipédia 0-4
- placar diferente na matriz da Wikipédia — FC Kärnten x Grazer AK: ogol 2-1; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — FC Kärnten x LASK: ogol 0-2; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — FC Kärnten x VÖEST Linz: ogol 2-0; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — FC Kärnten x Wacker Innsbruck: ogol 3-0; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — FC Kärnten x Wacker Viena: ogol 0-0; Wikipédia 1-1
- ... e mais 111 pares com placar diferente na matriz da Wikipédia
- artilheiro Kaltenbrunner: Wiener Sport-Club em vez de Rapid Viena (a lista da Wikipédia alemã e o artigo dele dão o Sport-Club em 1969/70; a RSSSF dá o Rapid, onde ele jogou até 1969 (AUT1-005))

### 1970/71

- Wiener Sport-Club x Wacker Innsbruck (1970-09-05): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 2-3
- LASK x WSG Tirol (1971-04-30): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- LASK x Red Bull Salzburg (1970-11-14): fica 0-3 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-0
- Wacker Viena x Grazer AK (1970-11-15): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-1
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Wacker Innsbruck x Sturm Graz, ogol 1971-04-28, RSSSF 1971-02-28)
- placar diferente na matriz da Wikipédia — Admira Wacker x Red Bull Salzburg: ogol 2-1; Wikipédia 4-0
- placar diferente na matriz da Wikipédia — Admira Wacker x Grazer AK: ogol 2-2; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Radenthein: ogol 4-3; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Admira Wacker x Rapid Viena: ogol 1-6; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Simmeringer SC: ogol 2-1; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Admira Wacker x Sturm Graz: ogol 2-1; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Admira Wacker: ogol 0-4; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Austria Viena: ogol 6-0; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Grazer AK: ogol 1-0; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x LASK: ogol 0-0; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Radenthein: ogol 4-1; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Rapid Viena: ogol 3-1; Wikipédia 3-3
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Schwarz-Weiß Bregenz: ogol 4-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Wacker Viena: ogol 4-3; Wikipédia 6-2
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x WSG Tirol: ogol 2-2; Wikipédia 1-0
- ... e mais 112 pares com placar diferente na matriz da Wikipédia
- WSG Tirol não está na temporada seguinte, mas não caiu: formou em 1971 com o Wacker Innsbruck a Spielgemeinschaft Wattens-Wacker Innsbruck (SSW Innsbruck), que jogou 1971/72 (Wikipédia de, "WSG Tirol": "1971 gelang es, mit dem zweiten Tiroler Erstligisten, dem FC Wacker Innsbruck, eine Spielgemeinschaft einzugehen")

### 1971/72

- Simmeringer SC x LASK (1971-12-14): fica 0-3 (interrompido aos 70' com 0-2; a federação deu 0-3 (RSSSF, oost72))
- LASK x DSV Leoben (1971-10-30): fica 0-3 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- VÖEST Linz x Rapid Viena (1971-11-06): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-3
- Rapid Viena x VÖEST Linz (1972-05-31): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-3
- placar diferente na matriz da Wikipédia — Admira Wacker x Austria Viena: ogol 0-1; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Bischofshofen: ogol 1-0; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Grazer AK: ogol 1-1; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Admira Wacker x LASK: ogol 2-1; Wikipédia 1-4
- placar diferente na matriz da Wikipédia — Admira Wacker x Simmeringer SC: ogol 2-2; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Wiener Sport-Club: ogol 0-0; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x DSV Leoben: ogol 0-0; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x First Vienna: ogol 1-0; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x LASK: ogol 1-1; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Rapid Viena: ogol 1-1; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x Wacker Innsbruck: ogol 0-1; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Red Bull Salzburg x VÖEST Linz: ogol 1-0; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Austria Viena x Admira Wacker: ogol 2-0; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Austria Viena x Bischofshofen: ogol 4-1; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Austria Viena x Grazer AK: ogol 4-0; Wikipédia 3-3
- ... e mais 83 pares com placar diferente na matriz da Wikipédia

### 1972/73

- SC Eisenstadt x DSV Leoben (1972-08-18): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- VÖEST Linz x FC Kärnten (1972-10-18): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-2
- Austria Viena x DSV Leoben (1973-06-16): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-2
- Wiener Sport-Club x SC Eisenstadt (1972-11-12): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-4
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Admira Wacker x First Vienna, ogol 1973-07-07, RSSSF 1973-06-07)
- placar diferente na matriz da Wikipédia — Admira Wacker x Austria Viena: ogol 2-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Admira Wacker x DSV Leoben: ogol 7-3; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Admira Wacker x First Vienna: ogol 1-2; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Rapid Viena: ogol 1-2; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Schwarz-Weiß Bregenz: ogol 3-1; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Admira Wacker x Wiener Sport-Club: ogol 1-0; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Admira Wiener Neustadt x Austria Viena: ogol 1-3; Wikipédia 1-5
- placar diferente na matriz da Wikipédia — Admira Wiener Neustadt x Grazer AK: ogol 2-1; Wikipédia 2-6
- placar diferente na matriz da Wikipédia — Admira Wiener Neustadt x Schwarz-Weiß Bregenz: ogol 1-4; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Admira Wiener Neustadt x Wacker Innsbruck: ogol 0-1; Wikipédia 0-5
- placar diferente na matriz da Wikipédia — Admira Wiener Neustadt x Wiener Sport-Club: ogol 0-1; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — FC Kärnten x Grazer AK: ogol 1-1; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — FC Kärnten x LASK: ogol 1-0; Wikipédia 0-5
- placar diferente na matriz da Wikipédia — FC Kärnten x Schwarz-Weiß Bregenz: ogol 1-0; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — FC Kärnten x Wacker Innsbruck: ogol 1-1; Wikipédia 0-5
- ... e mais 87 pares com placar diferente na matriz da Wikipédia

### 1973/74

- Simmeringer SC x Red Bull Salzburg (1973-08-25): fica 0-3 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-0
- LASK x VÖEST Linz (1974-03-09): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-2
- Admira Wacker x SC Eisenstadt (1974-04-06): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-0
- Admira Wacker x FC Kärnten (1974-04-13): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-2
- Wacker Innsbruck x Grazer AK (1973-09-29): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 0-2
- Schwarz-Weiß Bregenz x Sturm Graz (1973-10-06): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-3
- Red Bull Salzburg x Admira Wacker (1973-10-17): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- Red Bull Salzburg x Rapid Viena (1974-05-25): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-3
- placar diferente na matriz da Wikipédia — Admira Wacker x FC Kärnten: ogol 3-0; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Red Bull Salzburg: ogol 1-1; Wikipédia 0-3
- placar diferente na matriz da Wikipédia — Admira Wacker x Austria Viena: ogol 0-0; Wikipédia 3-2
- placar diferente na matriz da Wikipédia — Admira Wacker x SC Eisenstadt: ogol 3-0; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Admira Wacker x Rapid Viena: ogol 0-1; Wikipédia 2-4
- placar diferente na matriz da Wikipédia — Admira Wacker x Simmeringer SC: ogol 2-1; Wikipédia 1-7
- placar diferente na matriz da Wikipédia — Admira Wacker x Schwarz-Weiß Bregenz: ogol 4-2; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Wiener Sport-Club: ogol 1-1; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — FC Kärnten x Admira Wacker: ogol 2-1; Wikipédia 0-3
- placar diferente na matriz da Wikipédia — FC Kärnten x DSV Leoben: ogol 0-1; Wikipédia 2-3
- placar diferente na matriz da Wikipédia — FC Kärnten x First Vienna: ogol 0-0; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — FC Kärnten x Grazer AK: ogol 2-1; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — FC Kärnten x LASK: ogol 0-0; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — FC Kärnten x Radenthein/Villacher SV: ogol 0-0; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — FC Kärnten x Wacker Innsbruck: ogol 0-0; Wikipédia 2-4
- ... e mais 124 pares com placar diferente na matriz da Wikipédia

### 1974/75

- artilheiro sem um clube só na lista da RSSSF: Köglberger (Austria Wien and LASK)

### 1975/76

- 5 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Admira Wacker x Red Bull Salzburg, ogol 1976-05-18, RSSSF 1976-05-15)

### 1976/77

- sem ocorrências

### 1977/78

- 8 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Grazer AK x LASK, ogol 1977-11-05, RSSSF 1977-10-22)

### 1978/79

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Austria Viena x Rapid Viena, ogol 1978-10-22, RSSSF 1978-10-21)
- tabela da RSSSF x jogos — Wiener Sport-Club tabela [36, 15, 11, 6, 71, 54, 41] jogos [36, 15, 11, 10, 71, 54, 41] (a tabela da Wikipédia fecha com os jogos)

### 1979/80

- sem ocorrências

### 1980/81

- a tabela da Wikipédia e a da RSSSF dão 46-49 ao Wiener Sport-Club, mas a soma da tabela da Wikipédia não fecha (509 gols pró, 489 contra): pelos jogos são 69 gols sofridos (erro de digitação das fontes)
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Admira Wacker x Austria Viena, ogol 1980-08-28, RSSSF 1980-08-16)
- placar diferente na matriz da Wikipédia — Austria Viena x Sturm Graz: ogol 1-2, 5-2; Wikipédia 1-2, 3-1
- placar diferente na matriz da Wikipédia — Austria Viena x Rapid Viena: ogol 0-0, 3-1; Wikipédia 3-1, 2-0
- placar diferente na matriz da Wikipédia — Austria Viena x Admira Wacker: ogol 1-0, 2-0; Wikipédia 2-0, 3-2
- placar diferente na matriz da Wikipédia — Austria Viena x Grazer AK: ogol 3-2, 6-1; Wikipédia 3-2, 1-0
- placar diferente na matriz da Wikipédia — Austria Viena x VÖEST Linz: ogol 1-0, 4-0; Wikipédia 1-0, 1-1
- placar diferente na matriz da Wikipédia — Austria Viena x Wiener Sport-Club: ogol 2-0, 6-1; Wikipédia 2-0, 1-4
- placar diferente na matriz da Wikipédia — Austria Viena x Red Bull Salzburg: ogol 1-4, 2-1; Wikipédia 1-4, 2-0
- placar diferente na matriz da Wikipédia — Sturm Graz x Austria Viena: ogol 1-1, 1-1; Wikipédia 1-1, 3-1
- placar diferente na matriz da Wikipédia — Sturm Graz x Rapid Viena: ogol 1-4, 3-1; Wikipédia 3-1, 1-1
- placar diferente na matriz da Wikipédia — Sturm Graz x Admira Wacker: ogol 0-0, 1-1; Wikipédia 1-1, 2-1
- placar diferente na matriz da Wikipédia — Sturm Graz x VÖEST Linz: ogol 0-0, 4-1; Wikipédia 4-1, 2-0
- placar diferente na matriz da Wikipédia — Sturm Graz x LASK: ogol 1-0, 2-0; Wikipédia 2-0, 0-1
- placar diferente na matriz da Wikipédia — Sturm Graz x Wiener Sport-Club: ogol 0-1, 7-0; Wikipédia 0-1, 1-0
- placar diferente na matriz da Wikipédia — Sturm Graz x Red Bull Salzburg: ogol 1-0, 3-1; Wikipédia 1-0, 1-0
- placar diferente na matriz da Wikipédia — Rapid Viena x Austria Viena: ogol 2-5, 5-1; Wikipédia 2-5, 4-1
- ... e mais 58 pares com placar diferente na matriz da Wikipédia
- tabela da Wikipédia x jogos — Wiener Sport-Club tabela [36, 12, 8, 16, 46, 49, 32] jogos [36, 12, 8, 16, 46, 69, 32]
- tabela da RSSSF x jogos — Wiener Sport-Club tabela [36, 12, 8, 16, 46, 49, 32] jogos [36, 12, 8, 16, 46, 69, 32]

### 1981/82

- sem ocorrências

### 1982/83

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Austria Viena x Wacker Innsbruck, ogol 1982-08-22, RSSSF 1982-08-21)

### 1983/84

- rebaixados (Neusiedl am See, St. Veit, Union Wels) diferentes da marca da Wikipédia (Neusiedl am See, Union Wels)

### 1984/85

- sem ocorrências

### 1985/86

- Rapid Viena x Sturm Graz (1985-11-02): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 2-2
- Admira Wacker x Sturm Graz (1985-11-30): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-2
- placar diferente na matriz da Wikipédia — Admira Wacker x FC Kärnten: ogol 2-1, 4-0; Wikipédia 0-0, 2-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Austria Viena: ogol 0-1, 2-2; Wikipédia 0-1, 1-6
- placar diferente na matriz da Wikipédia — Admira Wacker x LASK: ogol 2-2, 5-1; Wikipédia 1-2, 1-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Rapid Viena: ogol 0-2, 0-4; Wikipédia 1-3, 0-4
- placar diferente na matriz da Wikipédia — Admira Wacker x Sturm Graz: ogol 2-1, 3-0; Wikipédia 1-2, 1-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Wacker Innsbruck: ogol 0-1, 5-2; Wikipédia 1-4, 0-1
- placar diferente na matriz da Wikipédia — FC Kärnten x Admira Wacker: ogol 0-0, 1-0; Wikipédia 0-4, 1-0
- placar diferente na matriz da Wikipédia — FC Kärnten x Austria Viena: ogol 0-6, 2-0; Wikipédia 0-2, 0-6
- placar diferente na matriz da Wikipédia — FC Kärnten x Grazer AK: ogol 0-2, 5-2; Wikipédia 2-1, 0-2
- placar diferente na matriz da Wikipédia — FC Kärnten x Salzburger AK: ogol 2-1; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — FC Kärnten x Sturm Graz: ogol 0-5, 2-2; Wikipédia 1-1, 1-4
- placar diferente na matriz da Wikipédia — FC Kärnten x Wacker Innsbruck: ogol 0-2, 2-1; Wikipédia 2-3, 1-1
- placar diferente na matriz da Wikipédia — Austria Viena x Admira Wacker: ogol 3-1, 6-1; Wikipédia 3-1, 2-2
- placar diferente na matriz da Wikipédia — Austria Viena x FC Kärnten: ogol 2-0, 2-0; Wikipédia 0-2, 2-0
- placar diferente na matriz da Wikipédia — Austria Viena x SC Eisenstadt: ogol 4-0; Wikipédia 2-0
- ... e mais 59 pares com placar diferente na matriz da Wikipédia

### 1986/87

- placar diferente na matriz da Wikipédia — Admira Wacker x LASK: ogol 2-1, 4-1; Wikipédia 4-1, 1-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Rapid Viena: ogol 0-1, 0-3; Wikipédia 0-3, 1-2
- placar diferente na matriz da Wikipédia — Admira Wacker x Sturm Graz: ogol 2-1, 5-2; Wikipédia 5-2, 0-1
- placar diferente na matriz da Wikipédia — Admira Wacker x Wacker Innsbruck: ogol 2-0, 5-2; Wikipédia 2-0, 2-2
- placar diferente na matriz da Wikipédia — Admira Wacker x VÖEST Linz: ogol 2-2, 2-2; Wikipédia 2-2, 0-1
- placar diferente na matriz da Wikipédia — FC Kärnten x SC Eisenstadt: ogol 0-0; Wikipédia 0-0, 0-1
- placar diferente na matriz da Wikipédia — FC Kärnten x First Vienna: ogol 1-2; Wikipédia 1-2, 1-1
- placar diferente na matriz da Wikipédia — FC Kärnten x Grazer AK: ogol 1-3; Wikipédia 1-3, 2-1
- placar diferente na matriz da Wikipédia — Austria Viena x Admira Wacker: ogol 2-0, 3-1; Wikipédia 2-0, 1-1
- placar diferente na matriz da Wikipédia — Austria Viena x Rapid Viena: ogol 0-2, 1-1; Wikipédia 1-1, 3-1
- placar diferente na matriz da Wikipédia — Austria Viena x Wacker Innsbruck: ogol 1-2, 5-0; Wikipédia 1-2, 5-1
- placar diferente na matriz da Wikipédia — Austria Viena x VÖEST Linz: ogol 3-0, 5-1; Wikipédia 3-0, 0-1
- placar diferente na matriz da Wikipédia — SC Eisenstadt x FC Kärnten: ogol 2-0; Wikipédia 2-0, 0-1
- placar diferente na matriz da Wikipédia — SC Eisenstadt x First Vienna: ogol 2-0; Wikipédia 2-0, 2-3
- placar diferente na matriz da Wikipédia — SC Eisenstadt x Grazer AK: ogol 2-1; Wikipédia 2-1, 1-1
- ... e mais 34 pares com placar diferente na matriz da Wikipédia

### 1987/88

- placar diferente na matriz da Wikipédia — FC Kärnten x LASK: ogol 2-1; Wikipédia 2-1, 1-1
- placar diferente na matriz da Wikipédia — FC Kärnten x VfB Mödling: ogol 2-1; Wikipédia 2-1, 4-0
- placar diferente na matriz da Wikipédia — FC Kärnten x VÖEST Linz: ogol 2-1; Wikipédia 2-1, 3-0
- placar diferente na matriz da Wikipédia — First Vienna x Admira Wacker: ogol 2-1, 2-4; Wikipédia 2-4, 2-0
- placar diferente na matriz da Wikipédia — LASK x VfB Mödling: ogol 1-1; Wikipédia 1-1, 2-1
- placar diferente na matriz da Wikipédia — LASK x VÖEST Linz: ogol 2-1; Wikipédia 2-1, 1-1
- placar diferente na matriz da Wikipédia — VfB Mödling x FC Kärnten: ogol 2-1; Wikipédia 2-1, 0-0
- placar diferente na matriz da Wikipédia — VfB Mödling x LASK: ogol 3-2; Wikipédia 3-2, 1-5
- placar diferente na matriz da Wikipédia — VfB Mödling x VÖEST Linz: ogol 1-6; Wikipédia 1-6, 0-1
- placar diferente na matriz da Wikipédia — VÖEST Linz x FC Kärnten: ogol 1-0; Wikipédia 1-0, 2-2
- placar diferente na matriz da Wikipédia — VÖEST Linz x VfB Mödling: ogol 3-2; Wikipédia 3-2, 2-1

### 1988/89

- Wiener Sport-Club x LASK (1988-07-29): fica 4-2 pela matriz da Wikipédia; o ogol dá 3-2, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — FC Kärnten x LASK: ogol 0-2; Wikipédia 0-2, 1-0
- placar diferente na matriz da Wikipédia — FC Kärnten x Sturm Graz: ogol 0-0; Wikipédia 0-0, 0-2
- placar diferente na matriz da Wikipédia — FC Kärnten x Vorwärts Steyr: ogol 2-2; Wikipédia 2-2, 2-6
- placar diferente na matriz da Wikipédia — Grazer AK x St. Pölten: ogol 1-1, 2-0; Wikipédia 1-1, 4-0
- placar diferente na matriz da Wikipédia — LASK x FC Kärnten: ogol 1-1; Wikipédia 1-1, 1-0
- placar diferente na matriz da Wikipédia — LASK x Sturm Graz: ogol 2-1; Wikipédia 2-1, 2-2
- placar diferente na matriz da Wikipédia — LASK x Vorwärts Steyr: ogol 1-3; Wikipédia 1-3, 3-0
- placar diferente na matriz da Wikipédia — Sturm Graz x FC Kärnten: ogol 0-0; Wikipédia 0-0, 2-0
- placar diferente na matriz da Wikipédia — Sturm Graz x LASK: ogol 2-3; Wikipédia 2-3, 5-1
- placar diferente na matriz da Wikipédia — Wacker Innsbruck x FC Kärnten: ogol 5-1; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Vorwärts Steyr x FC Kärnten: ogol 2-0; Wikipédia 2-0, 3-2
- placar diferente na matriz da Wikipédia — Vorwärts Steyr x LASK: ogol 1-0; Wikipédia 1-0, 1-1
- placar diferente na matriz da Wikipédia — Vorwärts Steyr x Sturm Graz: ogol 0-0; Wikipédia 0-0, 3-2

### 1989/90

- 5 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Admira Wacker x Red Bull Salzburg, ogol 1989-12-02, RSSSF 1989-12-12)
- placar diferente na matriz da Wikipédia — Grazer AK x Kremser SC: ogol 0-1; Wikipédia 0-1, 4-0
- placar diferente na matriz da Wikipédia — Grazer AK x Vorwärts Steyr: ogol 2-0; Wikipédia 2-0, 3-0
- placar diferente na matriz da Wikipédia — Kremser SC x Grazer AK: ogol 2-1; Wikipédia 2-1, 2-0
- placar diferente na matriz da Wikipédia — Kremser SC x Vorwärts Steyr: ogol 0-0; Wikipédia 0-0, 1-2
- placar diferente na matriz da Wikipédia — Kremser SC x Wiener Sport-Club: ogol 5-0; Wikipédia 5-0, 2-1
- placar diferente na matriz da Wikipédia — Vorwärts Steyr x Grazer AK: ogol 2-0; Wikipédia 2-0, 3-1
- placar diferente na matriz da Wikipédia — Vorwärts Steyr x Kremser SC: ogol 3-1; Wikipédia 3-1, 3-0
- placar diferente na matriz da Wikipédia — Vorwärts Steyr x Wiener Sport-Club: ogol 0-1; Wikipédia 0-1, 4-1
- placar diferente na matriz da Wikipédia — Wiener Sport-Club x Grazer AK: ogol 2-4; Wikipédia 2-4, 6-0
- placar diferente na matriz da Wikipédia — Wiener Sport-Club x Kremser SC: ogol 0-2; Wikipédia 0-2, 1-1
- placar diferente na matriz da Wikipédia — Wiener Sport-Club x Vorwärts Steyr: ogol 1-4; Wikipédia 1-4, 1-2

### 1990/91

- placar diferente na matriz da Wikipédia — DSV Leoben x First Vienna: ogol 3-3; Wikipédia 4-1
- placar diferente na matriz da Wikipédia — First Vienna x DSV Leoben: ogol 1-4; Wikipédia 3-3
- placar diferente na matriz da Wikipédia — First Vienna x Kremser SC: ogol 2-2; Wikipédia 2-2, 2-0
- placar diferente na matriz da Wikipédia — First Vienna x St. Pölten: ogol 3-1; Wikipédia 3-1, 2-0
- placar diferente na matriz da Wikipédia — First Vienna x Wiener Sport-Club: ogol 0-4; Wikipédia 0-2, 2-1
- placar diferente na matriz da Wikipédia — Kremser SC x First Vienna: ogol 1-2; Wikipédia 1-2, 2-0
- placar diferente na matriz da Wikipédia — Kremser SC x Wiener Sport-Club: ogol 0-1; Wikipédia 0-1, 4-0
- placar diferente na matriz da Wikipédia — St. Pölten x First Vienna: ogol 2-5; Wikipédia 2-5, 3-1
- placar diferente na matriz da Wikipédia — St. Pölten x Wiener Sport-Club: ogol 0-2; Wikipédia 0-2, 1-0
- placar diferente na matriz da Wikipédia — Wacker Innsbruck x Vorwärts Steyr: ogol 2-2, 3-3; Wikipédia 2-2, 3-2
- placar diferente na matriz da Wikipédia — Wiener Sport-Club x First Vienna: ogol 2-0; Wikipédia 2-0, 2-1
- placar diferente na matriz da Wikipédia — Wiener Sport-Club x Kremser SC: ogol 2-0; Wikipédia 2-0, 2-2
- placar diferente na matriz da Wikipédia — Wiener Sport-Club x St. Pölten: ogol 2-0; Wikipédia 2-0, 1-3

### 1991/92

- 5 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Austria Viena x VÖEST Linz, ogol 1991-09-22, RSSSF 1991-09-21)
- placar diferente na matriz da Wikipédia — DSV Leoben x First Vienna: ogol 0-0; Wikipédia 0-0, 3-2
- placar diferente na matriz da Wikipédia — DSV Leoben x Sturm Graz: ogol 1-0; Wikipédia 1-0, 0-2
- placar diferente na matriz da Wikipédia — First Vienna x DSV Leoben: ogol 0-0; Wikipédia 0-0, 0-1
- placar diferente na matriz da Wikipédia — First Vienna x Sturm Graz: ogol 1-1; Wikipédia 1-1, 2-1
- placar diferente na matriz da Wikipédia — Kremser SC x DSV Leoben: ogol 3-1; Wikipédia 3-1, 2-2
- placar diferente na matriz da Wikipédia — Kremser SC x First Vienna: ogol 2-2; Wikipédia 2-2, 1-5
- placar diferente na matriz da Wikipédia — Kremser SC x Sturm Graz: ogol 1-3; Wikipédia 1-3, 1-1
- placar diferente na matriz da Wikipédia — Sturm Graz x DSV Leoben: ogol 1-0; Wikipédia 1-0, 2-0
- placar diferente na matriz da Wikipédia — Sturm Graz x First Vienna: ogol 2-1; Wikipédia 2-1, 0-0
- placar diferente na matriz da Wikipédia — Sturm Graz x Kremser SC: ogol 0-1; Wikipédia 0-1, 3-1

### 1992/93

- placar diferente na matriz da Wikipédia — LASK x VfB Mödling: ogol 1-0; Wikipédia 1-0, 0-1
- placar diferente na matriz da Wikipédia — LASK x VÖEST Linz: ogol 0-2; Wikipédia 0-2, 2-0
- placar diferente na matriz da Wikipédia — LASK x Sturm Graz: ogol 0-2; Wikipédia 0-2, 0-0
- placar diferente na matriz da Wikipédia — VfB Mödling x LASK: ogol 5-0; Wikipédia 5-0, 1-0
- placar diferente na matriz da Wikipédia — VfB Mödling x VÖEST Linz: ogol 3-1; Wikipédia 3-1, 1-0
- placar diferente na matriz da Wikipédia — VfB Mödling x Sturm Graz: ogol 1-1; Wikipédia 1-1, 1-0
- placar diferente na matriz da Wikipédia — VÖEST Linz x LASK: ogol 0-1; Wikipédia 0-1, 0-2
- placar diferente na matriz da Wikipédia — VÖEST Linz x VfB Mödling: ogol 1-3; Wikipédia 1-3, 0-1
- placar diferente na matriz da Wikipédia — VÖEST Linz x Sturm Graz: ogol 3-3; Wikipédia 3-3, 2-0
- placar diferente na matriz da Wikipédia — Sturm Graz x LASK: ogol 1-2; Wikipédia 1-2, 0-0
- placar diferente na matriz da Wikipédia — Sturm Graz x VfB Mödling: ogol 1-1; Wikipédia 1-1, 0-1
- placar diferente na matriz da Wikipédia — Sturm Graz x VÖEST Linz: ogol 3-3; Wikipédia 3-3, 3-1

### 1993/94

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Austria Viena x Red Bull Salzburg, ogol 1994-03-05, RSSSF 1994-03-06)

### 1994/95

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: VfB Mödling x Wacker Innsbruck, ogol 1994-08-21, RSSSF 1994-08-20)

### 1995/96

- nota de W.O. da RSSSF sem um jogo do ogol: ['Red Bull Salzburg'] x ['LASK'] [[3-0 awarded May 2, since LASK made 4 substitutions; originally 3-1]]
- placar diferente na matriz da Wikipédia — Sturm Graz x Red Bull Salzburg: ogol 0-2, 2-1; Wikipédia 2-1, 2-1

### 1996/97

- 64 jogos de rodadas com só o intervalo de datas na RSSSF ("[Sep 14,15]"): fica o dia do ogol, com "data entre ... (a página dá só o intervalo; dia do ogol)" (D-245); 1 fora do intervalo (Admira Wacker x VÖEST Linz, 1997-03-11)
- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: SV Ried x Red Bull Salzburg, ogol 1996-08-25, RSSSF 1996-08-24)
- VÖEST Linz não está na temporada seguinte, mas não caiu: o FC Linz fundiu-se com o LASK no fim da temporada, e o Admira/Wacker (10º) jogou o play-off de rebaixamento no lugar dele (RSSSF, oost97: "LASK and FC Linz are to merge into LASK Linz at the end of the season")
- rebaixados (—) diferentes da marca da Wikipédia (VÖEST Linz)

### 1997/98

- 95 jogos de rodadas com só o intervalo de datas na RSSSF ("[Sep 14,15]"): fica o dia do ogol, com "data entre ... (a página dá só o intervalo; dia do ogol)" (D-245); 0 fora do intervalo
- 6 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Sturm Graz x Rapid Viena, ogol 1997-08-31, RSSSF 1997-08-30)

### 1998/99

- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: LASK x Sturm Graz, ogol 1998-11-15, RSSSF 1998-11-14)
- tabela da RSSSF x jogos — Austria Lustenau tabela [36, 4, 11, 21, 24, 61, 22] jogos [36, 4, 11, 21, 24, 61, 23] (a tabela da Wikipédia fecha com os jogos)

### 1999/00

- sem ocorrências

### 2000/01

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Rapid Viena x Wacker Innsbruck, ogol 2000-11-19, RSSSF 2000-11-18)
- tabela da RSSSF x jogos — Austria Viena tabela [36, 14, 8, 13, 47, 43, 50] jogos [36, 14, 8, 14, 47, 43, 50] (a tabela da Wikipédia fecha com os jogos)

### 2001/02

- sem ocorrências

### 2002/03

- sem ocorrências

### 2003/04

- sem ocorrências

### 2004/05

- 5 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Pasching x Rapid Viena, ogol 2004-08-28, RSSSF 2004-08-29)
- hora do ogol que passa da meia-noite no horário de Viena (a marca de hora desconhecida do ogol), fica sem hora: 30 jogos

### 2005/06

- 7 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Pasching x Sturm Graz, ogol 2005-07-30, RSSSF 2005-07-31)

### 2006/07

- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Rheindorf Altach x Grazer AK, ogol 2007-04-14, RSSSF 2007-08-14)
- placar diferente na ESPN — Pasching x Austria Viena (2006-07-22): 2-0, ESPN 1-0
- placar diferente na ESPN — Grazer AK x Mattersburg (2006-07-22): 0-2, ESPN 0-1
- placar diferente na ESPN — Rapid Viena x Sturm Graz (2006-07-23): 4-1, ESPN 3-1
- placar diferente na ESPN — Red Bull Salzburg x Grazer AK (2006-08-05): 4-1, ESPN 3-1
- placar diferente na ESPN — Rheindorf Altach x Sturm Graz (2006-08-12): 4-1, ESPN 3-1
- placar diferente na ESPN — Mattersburg x Rheindorf Altach (2006-08-27): 6-3, ESPN 6-2
- placar diferente na ESPN — Rheindorf Altach x Austria Viena (2006-09-09): 1-0, ESPN 0-0
- placar diferente na ESPN — Rapid Viena x Wacker Innsbruck (2002) (2006-09-23): 1-1, ESPN 0-1
- placar diferente na ESPN — Rheindorf Altach x Grazer AK (2006-09-23): 4-1, ESPN 2-1
- placar diferente na ESPN — Rapid Viena x Mattersburg (2006-09-30): 4-1, ESPN 4-0
- placar diferente na ESPN — Pasching x Rheindorf Altach (2006-10-01): 4-2, ESPN 4-1
- placar diferente na ESPN — Grazer AK x Austria Viena (2006-10-01): 1-3, ESPN 1-2
- placar diferente na ESPN — Red Bull Salzburg x SV Ried (2006-10-01): 1-1, ESPN 1-0
- placar diferente na ESPN — Austria Viena x Wacker Innsbruck (2002) (2006-10-28): 4-1, ESPN 2-1
- placar diferente na ESPN — Grazer AK x Red Bull Salzburg (2006-10-29): 0-2, ESPN 0-1
- placar diferente na ESPN — SV Ried x Mattersburg (2006-11-04): 6-2, ESPN 4-2
- placar diferente na ESPN — Rheindorf Altach x Wacker Innsbruck (2002) (2006-12-10): 2-0, ESPN 1-0
- placar diferente na ESPN — Austria Viena x Rapid Viena (2007-03-04): 2-1, ESPN 1-1
- placar diferente na ESPN — Rapid Viena x Wacker Innsbruck (2002) (2007-04-14): 2-1, ESPN 2-0
- placar diferente na ESPN — Rapid Viena x Mattersburg (2007-04-17): 2-2, ESPN 2-1
- placar diferente na ESPN — Wacker Innsbruck (2002) x Rheindorf Altach (2007-04-28): 1-1, ESPN 1-0
- placar diferente na ESPN — Rapid Viena x SV Ried (2007-04-29): 5-2, ESPN 5-1
- placar diferente na ESPN — Rheindorf Altach x Rapid Viena (2007-05-05): 2-1, ESPN 1-1
- placar diferente na ESPN — Rapid Viena x Austria Viena (2007-05-08): 3-0, ESPN 2-0
- tabela da Wikipédia x jogos — Red Bull Salzburg tabela [36, 22, 9, 5, 70, 23, 75] jogos [36, 22, 9, 5, 72, 25, 75] (a tabela da RSSSF fecha com os jogos)
- Pasching não está na temporada seguinte, mas não caiu: vendeu a licença, e o Austria Kärnten jogou 2007/08 no lugar dele (RSSSF, oost07)

### 2007/08

- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Mattersburg x Red Bull Salzburg, ogol 2007-09-02, RSSSF 2007-09-01)
- placar diferente na matriz da Wikipédia — SV Ried x Rheindorf Altach: ogol 3-0, 3-1; Wikipédia 3-1, 3-1

### 2008/09

- 6 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Sturm Graz x Rapid Viena, ogol 2008-07-08, RSSSF 2008-07-09)

### 2009/10

- placar diferente na matriz da Wikipédia — Red Bull Salzburg x SC Wiener Neustadt: ogol 1-1, 3-2, 4-2; Wikipédia 1-1, 4-2
- placar diferente na matriz da Wikipédia — SC Wiener Neustadt x Red Bull Salzburg: ogol 1-1; Wikipédia 1-1, 2-3

### 2010/11

- Rapid Viena x Austria Viena (2011-05-22): DA no ogol; fica 0-3 pela matriz da Wikipédia
- nota de W.O. da RSSSF sem um jogo do ogol: [] x [] [[awarded 0-3]]
- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Rapid Viena x Mattersburg, ogol 2010-08-22, RSSSF 2010-04-20)
- placar diferente na ESPN — Kapfenberger SV x Mattersburg (2011-05-22): 2-1, ESPN 1-1

### 2011/12

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Sturm Graz x Admira Wacker, ogol 2011-11-27, RSSSF 2011-10-26)
- placar diferente na matriz da Wikipédia — SV Ried x Mattersburg: ogol 2-0, 2-0; Wikipédia 1-0, 2-0
- placar diferente na ESPN — Wacker Innsbruck (2002) x Admira Wacker (2011-08-20): 2-2, ESPN 1-0

### 2012/13

- Wacker Innsbruck (2002) x Sturm Graz (2012-11-24): fica 0-3 (interrompido aos 90+1' com 0-1; a federação deu 0-3 ao Sturm (RSSSF, oost2013; a matriz da Wikipédia dá 0-1))
- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: SV Ried x Red Bull Salzburg, ogol 2012-11-25, RSSSF 2012-11-24)
- placar diferente na matriz da Wikipédia — Wacker Innsbruck (2002) x Sturm Graz: ogol 0-3, 2-1; Wikipédia 0-1, 2-1
- artilheiro sem um clube só na lista da RSSSF: Hosiner (Admira and Austria Wien)

### 2013/14

- sem ocorrências

### 2014/15

- placar diferente na matriz da Wikipédia — Rheindorf Altach x Sturm Graz: ogol 1-0, 2-0; Wikipédia 2-1, 2-0

### 2015/16

- placar diferente na ESPN — Red Bull Salzburg x Sturm Graz (2015-11-22): 3-1, ESPN 2-1

### 2016/17

- placar diferente na matriz da Wikipédia — Sturm Graz x Rapid Viena: ogol 1-1, 2-1; Wikipédia 1-1, 2-0

### 2017/18

- sem ocorrências

### 2018/19

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 4 posições (ex.: ['Mattersburg', 'Rheindorf Altach'])

### 2019/20

- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Mattersburg x Admira Wacker, ogol 2020-06-27, RSSSF 2020-12-08)
- placar diferente na matriz da Wikipédia — WSG Tirol x Mattersburg: ogol 1-1, 1-3; Wikipédia 0-1, 1-3
- tabela da RSSSF x jogos — LASK tabela [22, 17, 3, 2, 50, 20, 54] jogos [22, 17, 3, 2, 50, 20, 42] (a tabela da Wikipédia fecha com os jogos)
- Mattersburg não está na temporada seguinte, mas não caiu: a falência veio depois da temporada; era o 10º, fora da zona de queda (o 12º)
- rebaixados (—) diferentes da marca da Wikipédia (Mattersburg)

### 2020/21

- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Hartberg x SV Ried, ogol 2021-05-08, RSSSF 2021-02-20)

### 2021/22

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Rheindorf Altach', 'Hartberg'])

### 2022/23

- sem ocorrências

### 2023/24

- sem ocorrências

### 2024/25

- placar diferente na matriz da Wikipédia — Grazer AK x Wolfsberger AC: ogol 3-4; Wikipédia 2-3

### 2025/26

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Rheindorf Altach', 'Grazer AK'])

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_aut.py`, pela linhagem do clube (o alvo do link da Wikipédia, seguindo os redirecionamentos). Exceções: o artigo do Admira Wacker cobre também o SC Wacker Wien (até a fusão de 1971) e o VfB Mödling (até a de 1997), que jogaram contra o Admira: nele vale o nome visível (Wacker Viena e VfB Mödling separados; o título de 1946/47 é do Wacker Viena); e o link "SV Austria Salzburg" (o clube refundado em 2005, que nunca jogou a 1ª divisão) nas temporadas antigas é o Austria Salzburg de antes de 2005, o mesmo clube do Red Bull Salzburg. Pela decisão D-29 h do Guilherme (04/12/2026), Wacker Innsbruck, Swarovski Tirol e Tirol Innsbruck são um clube só (a mesma vaga), e o Wacker Innsbruck de 2002 fica à parte; o 1. Wiener Neustädter SC (1908) e o SC Wiener Neustadt (2008) ficam separados. Rapid Viena, First Vienna e Admira Wacker têm o mesmo nome do ger-1.
- Clubes que o ogol junta num código e a Wikipédia separa (Innsbruck, Klagenfurt, Linz, Nicholson/FC Wien, Reichsbahn/Ostbahn, Radenthein): fica o membro da família que está nas tabelas da temporada.
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.
- Nome da época (D-03), que o painel mostra nas telas de edição (entradas `epoca:` do `nomes_fonte`; sem os patrocínios): Red Bull Salzburg: Austria Salzburg (1953/54-2004/05); Austria Viena: Amateure (1911/12-1925/26), Austria/WAC (1973/74-1976/77); Wacker Innsbruck: SSW Innsbruck (1971/72-1985/86), Swarovski Tirol (1986/87-1991/92), Tirol Innsbruck (1993/94-2001/02); Admira Wacker: Admira (1919/20-1970/71).

## O que não deu para coletar

- **Autores dos gols e cartões** antes da cobertura da ESPN.
- **O grupo intermediário de 1985/86 a 1992/93** (com clubes da 2ª divisão; fora do escopo).
- **Datas conferidas:** cerca de 235 datas do ogol diferem da RSSSF em dias (a RSSSF às vezes dá a data da rodada); ficam as do ogol, à espera de uma 3ª fonte (contadas temporada a temporada acima).
- **Rodadas com só o intervalo de datas na RSSSF** ("Round 9 [Sep 14,15]", 159 jogos de 1996/97 e 1997/98; D-228 e D-245): todos ficam com o dia do ogol; os que caem dentro do intervalo levam "data entre ... (a página dá só o intervalo; dia do ogol)" (D-245, 26/12/2026), e o único fora do intervalo (Admira Wacker x VÖEST Linz, W.O. de 1996/97: ogol 11/03/1997, RSSSF 8 e 9/03) leva a observação. Nenhum jogo ficou sem data por isso.
