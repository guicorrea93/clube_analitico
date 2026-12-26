# Campeonato Português (1ª divisão) — coleta de dados

Gerado por `python coleta/por-1/importar.py`. Pacote em `data/coleta/por-1/pacote/`.

**Edições:** 92, de 1934/35 a 2025/26: Campeonato da Liga (1934/35 a 1937/38, experimental; os títulos contam hoje entre os da 1ª divisão), Primeira Divisão (1938/39 a 1998/99) e Primeira Liga.

**Total:** 20978 jogos, 59544 gols, 19532 gols com autor (ESPN), 30915 cartões, 73 clubes. 7323 jogos com hora local: 2140 pelo football-data, 3443 pela ESPN e 1740 pelo ogol. 10840 jogos com o árbitro, pela ficha do transfermarkt (37 temporadas completas desde 1989/90, 10868 jogos; conferido com a ficha do ogol em 721 jogos, 719 iguais; 111 fichas com a data a mais de 1 dia da do pacote, que fica); 10292 com o público (5750 deles pelo transfermarkt, onde a ESPN não tem).

**Fontes:**
- ogol (zerozero): base dos jogos de todas as temporadas, com a rodada oficial; hora (no horário de Brasília) dos jogos sem football-data e sem ESPN, de 1996/97 em diante; ficha dos jogos decididos fora de campo; calendários guardados em `data/cache/ogol-por-1/` para os escudos;
- RSSSF: tabela final e matriz de resultados de 1934/35 a 2004/05 (conferência jogo a jogo), tabela final das temporadas seguintes, lista de campeões e de artilheiros (com o clube);
- engsoccerdata (GitHub jalapic/engsoccerdata, licença GPL >= 2): conferência de placar de 1994/95 a 2024/25;
- football-data.co.uk: de 1994/95 em diante confere o placar; hora (2019/20+, no horário do Reino Unido) e estatísticas por time (os arquivos de Portugal não trazem o árbitro);
- ESPN (liga `por.1`): hora (UTC), estádio, público, gols e cartões com minuto e jogador, nas temporadas que ela cobre;
- transfermarkt: ficha de cada jogo de 1989/90 em diante (revisão PT-020; `coleta/por-1/tm_arbitros.py`, fichas em `data/cache/tm-por-1/`): o árbitro e, nos jogos sem o público da ESPN, o público. Cada ficha é casada pelo par mandante x visitante (único na temporada) e só entra com o mesmo placar (a data diferente fica anotada na temporada, e vale a do pacote); uma grafia por árbitro (a do perfil do transfermarkt, com os acentos), conferida com a ficha do ogol numa amostra de cada temporada;
- Wikipédia (en): tabela final de cada temporada (ordem oficial, punições e marca de rebaixamento).

**Regras:** o placar é o do ogol; cada tabela publicada é comparada com a tabela calculada dos jogos (jogos, V, E, D, gols pró e contra, pontos com a punição). A ordem da classificação final é a oficial (Wikipédia). Gols da ESPN só entram quando a soma bate com o placar. Hora local (decisão PE-T1; Lisboa, e Açores nos jogos em casa do Santa Clara): a do football-data, que vem no horário do Reino Unido; senão a da ESPN, em UTC, quando cai no dia do jogo; senão a do ogol, que vem no horário de Brasília, quando o ogol dá o mesmo dia; todas convertidas com `coleta/comum-europa/fuso.py`. O 00:00 do ogol é hora desconhecida e fica sem hora (cru, ou já convertido para Brasília, quando passa da meia-noite em Lisboa). A hora do ogol só entra de 1996/97 em diante, onde foi conferida (com o transfermarkt e com a ESPN); antes, o transfermarkt quase não tem hora, e a que tem (1935/36 a 1953/54) mostra que o ogol traz a hora local, não a de Brasília. Rebaixado = clube que não está na 1ª divisão na temporada seguinte (até 1944/45 não havia rebaixamento: os participantes saíam dos campeonatos regionais). 2 pontos por vitória até 1994/95, 3 a partir de 1995/96. Placar diferente em outra fonte numa temporada em que as tabelas publicadas fecham com o ogol é erro da outra fonte e fica só anotado; quando a outra fonte e as tabelas publicadas concordam contra o ogol, o placar é corrigido (CORRECOES e TRIBUNAL em `importar.py`, com o motivo).

**Desempate:** para cada temporada, o critério calculado que reproduz a ordem oficial (confronto direto em 81, confronto direto aplicado de novo entre os que seguem empatados em 3, o mesmo com saldo e gols fora de casa no confronto em 6, saldo de gols em 1, média de gols em 1); é ele que ordena a classificação rodada a rodada.

| Temporada | Fontes | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|---|
| 1934/35 | ogol + RSSSF + Wikipédia | 8 | 56 | 258 | 0 | 2 / 0 | Porto | — |
| 1935/36 | ogol + RSSSF + Wikipédia | 8 | 56 | 240 | 0 | 2 / 0 | Benfica | — |
| 1936/37 | ogol + RSSSF + Wikipédia | 8 | 56 | 265 | 0 | 2 / 0 | Benfica | — |
| 1937/38 | ogol + RSSSF + Wikipédia | 8 | 56 | 247 | 0 | 2 / 0 | Benfica | — |
| 1938/39 | ogol + RSSSF + Wikipédia | 8 | 56 | 273 | 0 | 2 / 0 | Porto | — |
| 1939/40 | ogol + RSSSF + Wikipédia | 10 | 90 | 431 | 0 | 2 / 0 | Porto | — |
| 1940/41 | ogol + RSSSF + Wikipédia | 8 | 56 | 292 | 0 | 2 / 0 | Sporting | — |
| 1941/42 | ogol + RSSSF + Wikipédia | 12 | 132 | 695 | 0 | 2 / 0 | Benfica | — |
| 1942/43 | ogol + RSSSF + Wikipédia | 10 | 90 | 539 | 0 | 2 / 0 | Benfica | — |
| 1943/44 | ogol + RSSSF + Wikipédia | 10 | 90 | 456 | 0 | 2 / 0 | Sporting | — |
| 1944/45 | ogol + RSSSF + Wikipédia | 10 | 90 | 496 | 0 | 2 / 0 | Benfica | — |
| 1945/46 | ogol + RSSSF + Wikipédia | 12 | 132 | 638 | 0 | 2 / 0 | Belenenses | — |
| 1946/47 | ogol + RSSSF + Wikipédia | 14 | 182 | 933 | 0 | 2 / 0 | Sporting | — |
| 1947/48 | ogol + RSSSF + Wikipédia | 14 | 182 | 832 | 0 | 1 / 1 | Sporting | — |
| 1948/49 | ogol + RSSSF + Wikipédia | 14 | 182 | 745 | 0 | 2 / 0 | Sporting | — |
| 1949/50 | ogol + RSSSF + Wikipédia | 14 | 182 | 773 | 0 | 2 / 0 | Benfica | — |
| 1950/51 | ogol + RSSSF + Wikipédia | 14 | 182 | 732 | 0 | 2 / 0 | Sporting | — |
| 1951/52 | ogol + RSSSF + Wikipédia | 14 | 182 | 706 | 0 | 2 / 0 | Sporting | — |
| 1952/53 | ogol + RSSSF + Wikipédia | 14 | 182 | 623 | 0 | 2 / 0 | Sporting | — |
| 1953/54 | ogol + RSSSF + Wikipédia | 14 | 182 | 683 | 0 | 2 / 0 | Sporting | — |
| 1954/55 | ogol + RSSSF + Wikipédia | 14 | 182 | 640 | 0 | 2 / 0 | Benfica | — |
| 1955/56 | ogol + RSSSF + Wikipédia | 14 | 182 | 674 | 0 | 2 / 0 | Porto | — |
| 1956/57 | ogol + RSSSF + Wikipédia | 14 | 182 | 681 | 0 | 2 / 0 | Benfica | — |
| 1957/58 | ogol + RSSSF + Wikipédia | 14 | 182 | 634 | 0 | 2 / 0 | Sporting | — |
| 1958/59 | ogol + RSSSF + Wikipédia | 14 | 182 | 691 | 0 | 2 / 0 | Porto | — |
| 1959/60 | ogol + RSSSF + Wikipédia | 14 | 182 | 609 | 0 | 2 / 0 | Benfica | — |
| 1960/61 | ogol + RSSSF + Wikipédia | 14 | 182 | 596 | 0 | 2 / 0 | Benfica | — |
| 1961/62 | ogol + RSSSF + Wikipédia | 14 | 182 | 617 | 0 | 2 / 0 | Sporting | — |
| 1962/63 | ogol + RSSSF + Wikipédia | 14 | 182 | 596 | 0 | 2 / 0 | Benfica | — |
| 1963/64 | ogol + RSSSF + Wikipédia | 14 | 182 | 609 | 0 | 2 / 0 | Benfica | — |
| 1964/65 | ogol + RSSSF + Wikipédia | 14 | 182 | 614 | 0 | 2 / 0 | Benfica | — |
| 1965/66 | ogol + RSSSF + Wikipédia | 14 | 182 | 613 | 0 | 2 / 0 | Sporting | — |
| 1966/67 | ogol + RSSSF + Wikipédia | 14 | 182 | 481 | 0 | 2 / 0 | Benfica | — |
| 1967/68 | ogol + RSSSF + Wikipédia | 14 | 182 | 524 | 0 | 2 / 0 | Benfica | — |
| 1968/69 | ogol + RSSSF + Wikipédia | 14 | 182 | 466 | 0 | 2 / 0 | Benfica | — |
| 1969/70 | ogol + RSSSF + Wikipédia | 14 | 182 | 520 | 0 | 2 / 0 | Sporting | — |
| 1970/71 | ogol + RSSSF + Wikipédia | 14 | 182 | 426 | 0 | 2 / 0 | Benfica | — |
| 1971/72 | ogol + RSSSF + Wikipédia | 16 | 240 | 638 | 0 | 2 / 0 | Benfica | — |
| 1972/73 | ogol + RSSSF + Wikipédia | 16 | 240 | 691 | 0 | 2 / 0 | Benfica | — |
| 1973/74 | ogol + RSSSF + Wikipédia | 16 | 240 | 691 | 0 | 2 / 0 | Sporting | — |
| 1974/75 | ogol + RSSSF + Wikipédia | 16 | 240 | 703 | 0 | 2 / 0 | Benfica | — |
| 1975/76 | ogol + RSSSF + Wikipédia | 16 | 240 | 681 | 0 | 2 / 0 | Benfica | — |
| 1976/77 | ogol + RSSSF + Wikipédia | 16 | 240 | 616 | 0 | 2 / 0 | Benfica | — |
| 1977/78 | ogol + RSSSF + Wikipédia | 16 | 240 | 585 | 0 | 2 / 0 | Porto | — |
| 1978/79 | ogol + RSSSF + Wikipédia | 16 | 240 | 626 | 0 | 2 / 0 | Porto | — |
| 1979/80 | ogol + RSSSF + Wikipédia | 16 | 240 | 600 | 0 | 2 / 0 | Sporting | — |
| 1980/81 | ogol + RSSSF + Wikipédia | 16 | 240 | 560 | 0 | 2 / 0 | Benfica | — |
| 1981/82 | ogol + RSSSF + Wikipédia | 16 | 240 | 563 | 0 | 2 / 0 | Sporting | — |
| 1982/83 | ogol + RSSSF + Wikipédia | 16 | 240 | 570 | 0 | 2 / 0 | Benfica | — |
| 1983/84 | ogol + RSSSF + Wikipédia | 16 | 240 | 599 | 0 | 2 / 0 | Benfica | — |
| 1984/85 | ogol + RSSSF + Wikipédia | 16 | 240 | 669 | 0 | 2 / 0 | Porto | — |
| 1985/86 | ogol + RSSSF + Wikipédia | 16 | 240 | 566 | 0 | 2 / 0 | Porto | — |
| 1986/87 | ogol + RSSSF + Wikipédia | 16 | 240 | 583 | 0 | 0 / 2 | Benfica | — |
| 1987/88 | ogol + RSSSF + Wikipédia | 20 | 380 | 863 | 0 | 2 / 0 | Porto | — |
| 1988/89 | ogol + RSSSF + Wikipédia | 20 | 380 | 791 | 0 | 2 / 0 | Benfica | — |
| 1989/90 | ogol + RSSSF + Wikipédia | 18 | 306 | 666 | 0 | 2 / 0 | Porto | — |
| 1990/91 | ogol + RSSSF + Wikipédia | 20 | 380 | 874 | 0 | 1 / 1 | Benfica | — |
| 1991/92 | ogol + RSSSF + Wikipédia | 18 | 306 | 692 | 0 | 2 / 0 | Porto | — |
| 1992/93 | ogol + RSSSF + Wikipédia | 18 | 306 | 715 | 0 | 1 / 1 | Porto | — |
| 1993/94 | ogol + RSSSF + Wikipédia | 18 | 306 | 750 | 0 | 2 / 0 | Benfica | — |
| 1994/95 | ogol + engsoccerdata + football-data + RSSSF + Wikipédia | 18 | 306 | 732 | 0 | 0 / 2 | Porto | — |
| 1995/96 | ogol + engsoccerdata + football-data + RSSSF + Wikipédia | 18 | 306 | 797 | 0 | 1 / 1 | Porto | — |
| 1996/97 | ogol + engsoccerdata + football-data + RSSSF + Wikipédia | 18 | 306 | 760 | 0 | 2 / 0 | Porto | — |
| 1997/98 | ogol + engsoccerdata + football-data + RSSSF + Wikipédia | 18 | 306 | 770 | 0 | 2 / 0 | Porto | — |
| 1998/99 | ogol + engsoccerdata + football-data + RSSSF + Wikipédia | 18 | 306 | 810 | 0 | 1 / 1 | Porto | — |
| 1999/00 | ogol + engsoccerdata + football-data + RSSSF + Wikipédia | 18 | 306 | 739 | 739 | 2 / 0 | Sporting | — |
| 2000/01 | ogol + engsoccerdata + football-data + RSSSF + Wikipédia | 18 | 306 | 807 | 807 | 2 / 0 | Boavista | — |
| 2001/02 | ogol + engsoccerdata + football-data + RSSSF + Wikipédia | 18 | 306 | 818 | 818 | 2 / 0 | Sporting | — |
| 2002/03 | ogol + engsoccerdata + football-data + RSSSF + Wikipédia | 18 | 306 | 806 | 806 | 2 / 0 | Porto | — |
| 2003/04 | ogol + engsoccerdata + football-data + RSSSF + Wikipédia | 18 | 306 | 729 | 729 | 2 / 0 | Porto | — |
| 2004/05 | ogol + engsoccerdata + football-data + RSSSF + Wikipédia | 18 | 306 | 711 | 711 | 2 / 0 | Benfica | — |
| 2005/06 | ogol + engsoccerdata + football-data + RSSSF + Wikipédia | 18 | 306 | 681 | 681 | 2 / 0 | Porto | — |
| 2006/07 | ogol + engsoccerdata + football-data + ESPN + RSSSF + Wikipédia | 16 | 240 | 554 | 554 | 2 / 0 | Porto | — |
| 2007/08 | ogol + engsoccerdata + football-data + ESPN + RSSSF + Wikipédia | 16 | 240 | 553 | 550 | 0 / 2 | Porto | Belenenses -3 pontos; Porto +0 pontos; União de Leiria -3 pontos |
| 2008/09 | ogol + engsoccerdata + football-data + ESPN + RSSSF + Wikipédia | 16 | 240 | 552 | 552 | 1 / 1 | Porto | — |
| 2009/10 | ogol + engsoccerdata + football-data + ESPN + RSSSF + Wikipédia | 16 | 240 | 601 | 601 | 2 / 0 | Benfica | — |
| 2010/11 | ogol + engsoccerdata + football-data + ESPN + RSSSF + Wikipédia | 16 | 240 | 584 | 584 | 2 / 0 | Porto | — |
| 2011/12 | ogol + engsoccerdata + football-data + ESPN + RSSSF + Wikipédia | 16 | 240 | 634 | 634 | 2 / 0 | Porto | — |
| 2012/13 | ogol + engsoccerdata + football-data + ESPN + RSSSF + Wikipédia | 16 | 240 | 667 | 667 | 2 / 0 | Porto | — |
| 2013/14 | ogol + engsoccerdata + football-data + ESPN + RSSSF + Wikipédia | 16 | 240 | 569 | 569 | 2 / 0 | Benfica | — |
| 2014/15 | ogol + engsoccerdata + football-data + ESPN + RSSSF + Wikipédia | 18 | 306 | 763 | 763 | 2 / 0 | Benfica | — |
| 2015/16 | ogol + engsoccerdata + football-data + ESPN + RSSSF + Wikipédia | 18 | 306 | 831 | 831 | 2 / 0 | Benfica | — |
| 2016/17 | ogol + engsoccerdata + football-data + ESPN + RSSSF + Wikipédia | 18 | 306 | 728 | 728 | 2 / 0 | Benfica | — |
| 2017/18 | ogol + engsoccerdata + football-data + ESPN + RSSSF + Wikipédia | 18 | 306 | 826 | 826 | 2 / 0 | Porto | — |
| 2018/19 | ogol + engsoccerdata + football-data + ESPN + RSSSF + Wikipédia | 18 | 306 | 826 | 826 | 2 / 0 | Benfica | — |
| 2019/20 | ogol + engsoccerdata + football-data + ESPN + RSSSF + Wikipédia | 18 | 306 | 763 | 763 | 1 / 1 | Porto | — |
| 2020/21 | ogol + engsoccerdata + football-data + ESPN + RSSSF + Wikipédia | 18 | 306 | 739 | 739 | 2 / 0 | Sporting | — |
| 2021/22 | ogol + engsoccerdata + football-data + ESPN + RSSSF + Wikipédia | 18 | 306 | 807 | 807 | 2 / 0 | Porto | — |
| 2022/23 | ogol + engsoccerdata + football-data + ESPN + RSSSF + Wikipédia | 18 | 306 | 763 | 763 | 2 / 0 | Benfica | — |
| 2023/24 | ogol + engsoccerdata + football-data + ESPN + RSSSF + Wikipédia | 18 | 306 | 877 | 877 | 2 / 0 | Sporting | — |
| 2024/25 | ogol + engsoccerdata + football-data + ESPN + RSSSF + Wikipédia | 18 | 306 | 786 | 786 | 2 / 0 | Sporting | — |
| 2025/26 | ogol + football-data + ESPN + RSSSF + Wikipédia | 18 | 306 | 821 | 821 | 2 / 0 | Porto | — |

## Conferência e ocorrências, temporada a temporada

### 1934/35

- 9 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1935/36

- placar diferente na matriz da RSSSF — Porto x Boavista (1936-04-26): ogol 4-0, RSSSF 3-0 (a RSSSF troca o mando dos dois jogos do par)
- placar diferente na matriz da RSSSF — Boavista x Porto (1936-04-23): ogol 0-3, RSSSF 0-4 (a RSSSF troca o mando dos dois jogos do par)
- as tabelas publicadas (RSSSF e Wikipédia) fecham com o ogol: nos 2 jogos em que a matriz da RSSSF difere, fica o ogol
- 22 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1936/37

- 6 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1937/38

- 1 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1938/39

- Belenenses x Sporting (6ª rodada): o ogol e o transfermarkt dão 06/02/1939, um dia depois de os dois jogarem a 5ª; o Diário de Lisboa de 27/02/1939 (p. 2, crônica de Tavares da Silva; casacomum.org, cota 05764.028.07194) conta o jogo "de ontem" nas Salésias, com os gols de Soeiro e Peyroteo, e o de 06/02/1939 (p. 9) só traz a 5ª rodada. Fica 26/02/1939, o dia do resto da 6ª rodada (revisão PT-010)
- data corrigida: Belenenses x Sporting de 06/02/1939 para 26/02/1939 — Diário de Lisboa de 27/02/1939, p. 2 (crônica do jogo "de ontem" nas Salésias) (revisão PT-010)

### 1939/40

- Académico do Porto com dois jogos em 04/02/1940 (x Sporting, 2ª rodada, e Porto x Académico, 3ª): as datas são do ogol e o transfermarkt repete. O Diário de Lisboa de 05/02/1940 (p. 5; casacomum.org, cota 05766.030.07580) mostra que nesse dia o Sporting jogou com o Belenenses no Lumiar (jogo terminado antes da hora pelo árbitro, por causa da chuva; o ogol tem o Sporting 4-1 Belenenses da 3ª rodada em 21/03/1940); o de 29/01/1940 mostra os jogadores do Sporting na seleção, em Paris, em 28/01/1940. O Académico x Sporting não foi em 04/02/1940, mas nenhuma fonte achada dá o dia certo. Ficam as datas do ogol (revisão PT-010)

### 1940/41

- 4 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1941/42

- 2 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1942/43

- 1 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1943/44

- placar diferente na matriz da RSSSF — Vitória de Setúbal x Vitória de Guimarães (1944-01-02): ogol 5-3, RSSSF 8-0 (a RSSSF troca o mando dos dois jogos do par)
- placar diferente na matriz da RSSSF — Vitória de Guimarães x Vitória de Setúbal (1944-03-05): ogol 0-8, RSSSF 3-5 (a RSSSF troca o mando dos dois jogos do par)
- as tabelas publicadas (RSSSF e Wikipédia) fecham com o ogol: nos 2 jogos em que a matriz da RSSSF difere, fica o ogol
- 2 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1944/45

- fica a ordem da RSSSF: 2º Sporting e 3º Belenenses (27 pontos), 6º Olhanense e 7º Estoril (16): confronto direto, como na RSSSF (lista de campeões: "runners-up: Sporting CP") e na Wikipédia pt (revisão PT-003)

### 1945/46

- placar diferente na matriz da RSSSF — Benfica x SL Elvas (1946-01-13): ogol 5-2, RSSSF 5-1
- placar diferente na matriz da RSSSF — Sporting x SL Elvas (1946-05-19): ogol 5-1, RSSSF 5-2
- placar diferente na matriz da RSSSF — Porto x Benfica (1946-03-31): ogol 0-2, RSSSF 2-3
- placar diferente na matriz da RSSSF — Porto x Sporting (1946-01-27): ogol 2-3, RSSSF 0-2
- placar diferente na matriz da RSSSF — Vitória de Guimarães x Benfica (1946-02-24): ogol 2-5, RSSSF 1-4
- placar diferente na matriz da RSSSF — Vitória de Guimarães x Sporting (1945-12-30): ogol 1-3, RSSSF 2-4
- as tabelas publicadas (RSSSF e Wikipédia) fecham com o ogol: nos 6 jogos em que a matriz da RSSSF difere, fica o ogol

### 1946/47

- ordem diferente entre RSSSF e Wikipédia em 2 posições (ex.: RSSSF Porto, Wikipédia Belenenses); fica a da Wikipédia
- SL Elvas não está na temporada seguinte, mas não foi rebaixado: terminou em 10º; em 1947 fundiu-se com o Elvas FC no O Elvas CAD, que ficou com o lugar na 1ª divisão
- 6 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1947/48

- a tabela da Wikipédia erra gols, vitórias ou empates de algum clube; a da RSSSF fecha com os jogos (Atlético CP)
- tabela publicada x jogos (Wikipédia) — Atlético CP tabela [26, 11, 3, 12, 56, 61, 25] jogos [26, 11, 4, 11, 69, 62, 26]
- a tabela da Wikipédia não fecha com os jogos e a da RSSSF fecha: fica a ordem da RSSSF
- 3 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1948/49

- 1 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1949/50

- sem ocorrências

### 1950/51

- 16 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1951/52

- placar diferente na matriz da RSSSF — Sporting x Benfica (1952-03-02): ogol 3-2, RSSSF 2-3 (a RSSSF troca o mando dos dois jogos do par)
- placar diferente na matriz da RSSSF — Benfica x Sporting (1951-11-18): ogol 3-2, RSSSF 2-3 (a RSSSF troca o mando dos dois jogos do par)
- as tabelas publicadas (RSSSF e Wikipédia) fecham com o ogol: nos 2 jogos em que a matriz da RSSSF difere, fica o ogol
- 5 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1952/53

- 10 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1953/54

- 1 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1954/55

- sem ocorrências

### 1955/56

- 2 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1956/57

- 1 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 2 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1957/58

- sem ocorrências

### 1958/59

- 12 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1959/60

- 7 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1960/61

- resultado decidido fora de campo: Atlético CP x Leixões fica 0-0 com vitória do Leixões (ogol DA) — o resultado não foi homologado e os pontos da vitória foram dados ao Leixões (ficha do ogol: "derrota administrativa (0-0)"). A matriz da RSSSF traz 0-3 neste jogo e 3-1 no Leixões x Atlético (o ogol, 6-1); as duas versões dão os mesmos totais, e as tabelas da RSSSF e da Wikipédia fecham com elas. Fica o ogol
- placar diferente na matriz da RSSSF — Leixões x Atlético CP (1960-11-27): ogol 6-1, RSSSF 3-1
- placar diferente na matriz da RSSSF — Atlético CP x Leixões (1961-04-09): ogol 0-0, RSSSF 0-3
- as tabelas publicadas (RSSSF e Wikipédia) fecham com o ogol: nos 2 jogos em que a matriz da RSSSF difere, fica o ogol

### 1961/62

- 1 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 1 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1962/63

- 1 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora

### 1963/64

- placar diferente na matriz da RSSSF — Sporting x Seixal (1963-10-27): ogol 3-0, RSSSF 4-0
- placar diferente na matriz da RSSSF — Seixal x Sporting (1964-01-26): ogol 1-3, RSSSF 1-2
- as tabelas publicadas (RSSSF e Wikipédia) fecham com o ogol: nos 2 jogos em que a matriz da RSSSF difere, fica o ogol

### 1964/65

- 2 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1965/66

- placar diferente na matriz da RSSSF — Vitória de Guimarães x Lusitano de Évora (1966-05-01): ogol 3-1, RSSSF 2-0
- placar diferente na matriz da RSSSF — Vitória de Guimarães x Barreirense (1966-02-13): ogol 3-2, RSSSF 4-3
- placar diferente na matriz da RSSSF — Lusitano de Évora x Beira-Mar (1966-01-16): ogol 1-1, RSSSF 2-2
- placar diferente na matriz da RSSSF — Barreirense x Beira-Mar (1966-02-06): ogol 2-2, RSSSF 1-1
- as tabelas publicadas (RSSSF e Wikipédia) fecham com o ogol: nos 4 jogos em que a matriz da RSSSF difere, fica o ogol
- 3 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 6 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1966/67

- sem ocorrências

### 1967/68

- 3 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 13 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1968/69

- 7 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1969/70

- 76 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 12 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1970/71

- 104 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 29 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1971/72

- 197 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 41 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1972/73

- 211 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 20 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1973/74

- 213 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 25 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1974/75

- resultado decidido fora de campo: CUF x Vitória de Setúbal fica 1-1 com vitória do CUF (ogol DA) — derrota administrativa do Vitória de Setúbal (ficha do ogol: "Vitória FC: derrota administrativa (0-0)", 1-1 no intervalo). A matriz da RSSSF, o transfermarkt e as Wikipédias trazem outra versão dos dois jogos (CUF 0-2 Vitória e Vitória 1-2 CUF), que dá os mesmos totais e também fecha com as tabelas. Fica o ogol, que registra a decisão (revisão PT-009)
- placar diferente na matriz da RSSSF — Vitória de Setúbal x CUF (1974-09-22): ogol 2-1, RSSSF 1-2
- placar diferente na matriz da RSSSF — CUF x Vitória de Setúbal (1975-01-19): ogol 1-1, RSSSF 0-2
- as tabelas publicadas (RSSSF e Wikipédia) fecham com o ogol: nos 2 jogos em que a matriz da RSSSF difere, fica o ogol
- ordem diferente entre RSSSF e Wikipédia em 2 posições (ex.: RSSSF Oriental de Lisboa, Wikipédia Académica); fica a da Wikipédia
- 173 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 65 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1975/76

- resultado decidido fora de campo: Atlético CP x Sporting fica 3-0 (ogol IC) — derrota do Sporting por invasão de campo (ficha do ogol: 3-0); a matriz da RSSSF traz 3-0
- 186 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 45 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1976/77

- 182 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 55 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1977/78

- 169 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 64 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1978/79

- 166 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 68 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1979/80

- 1 datas corrigidas: o football-data e o transfermarkt concordam contra o ogol (lista em data/coleta/por-1/correcoes/datas.csv)
- 182 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 57 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1980/81

- placar corrigido: Benfica x Espinho de 2-0 para 2-1 — o ogol e a matriz da RSSSF trazem 2-0; o transfermarkt e as matrizes das Wikipédias pt e en, 2-1 (os totais não mudam)
- placar corrigido: Espinho x Benfica de 3-0 para 2-0 — o ogol e a matriz da RSSSF trazem 3-0; a ficha do ogol lista só 2 gols (Vitorino Belinha 2', Carlos Coelho 59'), como o transfermarkt e as Wikipédias pt e en
- 180 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 59 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1981/82

- 166 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 65 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1982/83

- 146 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 93 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1983/84

- 167 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 56 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1984/85

- 186 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 52 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1985/86

- 144 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 96 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1986/87

- Braga x Benfica (31/05/1987): derrota para os dois no tribunal; as tabelas da RSSSF e da Wikipédia en contam o 1-1 de campo e não fecham nesses dois clubes; a da Wikipédia pt conta a decisão (Benfica 48, Braga 25 e 11º)
- resultado decidido fora de campo: Belenenses x Marítimo fica 0-3 (ogol DA) — o Belenenses escalou irregularmente o jogador Mapuata e perdeu por 0-3 (ficha do ogol; matriz da RSSSF)
- resultado decidido fora de campo: Braga x Benfica fica 1-1 com derrota para os dois (ogol DA) — interrompido aos 86 minutos por invasão de campo; a Federação deu derrota aos dois clubes (Diário de Lisboa, 18/07/1987; ficha do ogol; Wikipédia pt). O Benfica é campeão nos dois casos (revisão PT-004, decisão D-20 b)
- tabela publicada x jogos (RSSSF) — Benfica tabela [30, 20, 9, 1, 51, 23, 49] jogos [30, 20, 8, 2, 51, 23, 48]
- tabela publicada x jogos (RSSSF) — Braga tabela [30, 10, 6, 14, 32, 34, 26] jogos [30, 10, 5, 15, 32, 34, 25]
- tabela publicada x jogos (Wikipédia) — Benfica tabela [30, 20, 9, 1, 51, 23, 49] jogos [30, 20, 8, 2, 51, 23, 48]
- tabela publicada x jogos (Wikipédia) — Braga tabela [30, 10, 6, 14, 32, 34, 26] jogos [30, 10, 5, 15, 32, 34, 25]
- ordem da Wikipédia pt nas posições 9º Académica, 10º Portimonense, 11º Braga, 12º Rio Ave, 13º Marítimo: a derrota dada a Braga e Benfica muda os pontos do Braga
- ordem diferente entre RSSSF e Wikipédia em 5 posições (ex.: RSSSF Braga, Wikipédia Académica); fica a da Wikipédia
- 119 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 121 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1987/88

- 299 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 78 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1988/89

- 6 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 374 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1989/90

- resultado decidido fora de campo: Nacional da Madeira x Belenenses fica 3-0 (ogol DA) — o Belenenses escalou irregularmente o avançado Macaé e perdeu por 3-0 (ficha do ogol; matriz da RSSSF)
- público: 306 jogos sem o público da ESPN ficam com o do transfermarkt
- 2 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 277 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1990/91

- a tabela da Wikipédia troca os números do Marítimo e do Farense; a da RSSSF fecha com os jogos
- a matriz da RSSSF traz trocadas as colunas 13 e 14 (Gil Vicente e Famalicão): desfeita a troca, os 380 placares batem com o ogol
- tabela publicada x jogos (Wikipédia) — Marítimo tabela [38, 14, 6, 18, 46, 47, 34] jogos [38, 12, 10, 16, 37, 48, 34]
- tabela publicada x jogos (Wikipédia) — Farense tabela [38, 12, 10, 16, 37, 48, 34] jogos [38, 14, 6, 18, 46, 47, 34]
- a tabela da Wikipédia não fecha com os jogos e a da RSSSF fecha: fica a ordem da RSSSF
- árbitro: 65 fichas do transfermarkt com a data a mais de 1 dia da do pacote (o par é único na temporada e o placar bate: o árbitro entra e fica a data do pacote): Braga x União da Madeira (1990-09-08; transfermarkt 1990-09-02); Marítimo x Farense (1990-10-13; transfermarkt 1990-12-30); Benfica x Gil Vicente (1990-10-31; transfermarkt 1990-08-19); Vitória de Setúbal x União da Madeira (1990-10-31; transfermarkt 1990-08-19); Farense x Benfica (1990-12-15; transfermarkt 1990-12-18); Marítimo x Sporting (1990-12-16; transfermarkt 1990-12-18); Nacional da Madeira x Beira-Mar (1991-02-17; transfermarkt 1991-03-30); Benfica x Vitória de Setúbal (1991-03-30; transfermarkt 1991-03-11); Sporting x Famalicão (1991-03-30; transfermarkt 1991-03-11); Beira-Mar x União da Madeira (1991-03-30; transfermarkt 1991-03-11); Vitória de Guimarães x Belenenses (1991-03-30; transfermarkt 1991-03-11); Marítimo x Nacional da Madeira (1991-03-30; transfermarkt 1991-03-11); Farense x Salgueiros (1991-03-30; transfermarkt 1991-03-11); Gil Vicente x Estrela da Amadora (1991-03-30; transfermarkt 1991-03-11); Penafiel x Boavista (1991-03-30; transfermarkt 1991-03-11); Tirsense x Chaves (1991-03-30; transfermarkt 1991-03-11); Boavista x Salgueiros (1991-04-03; transfermarkt 1991-03-30); Braga x Sporting (1991-04-03; transfermarkt 1991-03-30); Chaves x Porto (1991-04-03; transfermarkt 1991-03-30); União da Madeira x Gil Vicente (1991-04-03; transfermarkt 1991-03-30); Famalicão x Benfica (1991-04-03; transfermarkt 1991-03-30); Tirsense x Farense (1991-04-03; transfermarkt 1991-03-30); Vitória de Setúbal x Marítimo (1991-04-03; transfermarkt 1991-03-30); Estrela da Amadora x Vitória de Guimarães (1991-04-03; transfermarkt 1991-03-30); Belenenses x Penafiel (1991-04-03; transfermarkt 1991-03-30); Sporting x Chaves (1991-04-06; transfermarkt 1991-03-31); Benfica x Braga (1991-04-07; transfermarkt 1991-03-31); Porto x Tirsense (1991-04-07; transfermarkt 1991-03-31); Salgueiros x Belenenses (1991-04-07; transfermarkt 1991-03-31); Beira-Mar x Vitória de Setúbal (1991-04-07; transfermarkt 1991-03-31); Vitória de Guimarães x União da Madeira (1991-04-07; transfermarkt 1991-03-31); Marítimo x Famalicão (1991-04-07; transfermarkt 1991-03-31); Farense x Boavista (1991-04-07; transfermarkt 1991-03-31); Gil Vicente x Nacional da Madeira (1991-04-07; transfermarkt 1991-03-31); Penafiel x Estrela da Amadora (1991-04-07; transfermarkt 1991-03-31); Braga x Marítimo (1991-04-13; transfermarkt 1991-04-07); Chaves x Benfica (1991-04-13; transfermarkt 1991-04-07); União da Madeira x Penafiel (1991-04-13; transfermarkt 1991-04-07); Porto x Farense (1991-04-14; transfermarkt 1991-04-07); Famalicão x Beira-Mar (1991-04-14; transfermarkt 1991-04-07); Tirsense x Sporting (1991-04-14; transfermarkt 1991-04-07); Vitória de Setúbal x Gil Vicente (1991-04-14; transfermarkt 1991-04-07); Estrela da Amadora x Salgueiros (1991-04-14; transfermarkt 1991-04-07); Belenenses x Boavista (1991-04-14; transfermarkt 1991-04-07); Nacional da Madeira x Vitória de Guimarães (1991-04-14; transfermarkt 1991-04-07); Sporting x Porto (1991-04-20; transfermarkt 1991-04-14); Boavista x Estrela da Amadora (1991-04-20; transfermarkt 1991-04-14); Benfica x Tirsense (1991-04-21; transfermarkt 1991-04-14); Salgueiros x União da Madeira (1991-04-21; transfermarkt 1991-04-14); Beira-Mar x Braga (1991-04-21; transfermarkt 1991-04-14); Vitória de Guimarães x Vitória de Setúbal (1991-04-21; transfermarkt 1991-04-14); Marítimo x Chaves (1991-04-21; transfermarkt 1991-04-14); Farense x Belenenses (1991-04-21; transfermarkt 1991-04-14); Gil Vicente x Famalicão (1991-04-21; transfermarkt 1991-04-14); Penafiel x Nacional da Madeira (1991-04-21; transfermarkt 1991-04-14); Famalicão x Vitória de Guimarães (1991-04-27; transfermarkt 1991-04-21); Nacional da Madeira x Salgueiros (1991-04-27; transfermarkt 1991-04-21); Porto x Benfica (1991-04-28; transfermarkt 1991-04-21); Sporting x Farense (1991-04-28; transfermarkt 1991-04-21); Braga x Gil Vicente (1991-04-28; transfermarkt 1991-04-21); Chaves x Beira-Mar (1991-04-28; transfermarkt 1991-04-21); União da Madeira x Boavista (1991-04-28; transfermarkt 1991-04-21); Tirsense x Marítimo (1991-04-28; transfermarkt 1991-04-21); Vitória de Setúbal x Penafiel (1991-04-28; transfermarkt 1991-04-21); Estrela da Amadora x Belenenses (1991-04-28; transfermarkt 1991-04-21)
- árbitro: 1 fichas do transfermarkt sem o árbitro
- árbitro (transfermarkt): conferido com a ficha do ogol em 8 jogos, 8 iguais
- público: 380 jogos sem o público da ESPN ficam com o do transfermarkt
- 219 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 103 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1991/92

- árbitro: 2 fichas do transfermarkt com a data a mais de 1 dia da do pacote (o par é único na temporada e o placar bate: o árbitro entra e fica a data do pacote): Farense x Porto (1992-01-11; transfermarkt 1991-10-05); Chaves x Benfica (1992-04-30; transfermarkt 1992-03-15)
- árbitro (transfermarkt): conferido com a ficha do ogol em 1 jogos, 1 iguais
- público: 306 jogos sem o público da ESPN ficam com o do transfermarkt
- 288 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora

### 1992/93

- a tabela da Wikipédia erra gols, vitórias ou empates de algum clube; a da RSSSF fecha com os jogos (Porto: 57 gols pró; os jogos dão 59)
- tabela publicada x jogos (Wikipédia) — Porto tabela [34, 24, 6, 4, 57, 17, 54] jogos [34, 24, 6, 4, 59, 17, 54]
- a tabela da Wikipédia não fecha com os jogos e a da RSSSF fecha: fica a ordem da RSSSF
- árbitro: 3 fichas do transfermarkt com a data a mais de 1 dia da do pacote (o par é único na temporada e o placar bate: o árbitro entra e fica a data do pacote): Porto x Estoril (1992-08-25; transfermarkt 1992-08-22); Benfica x Paços de Ferreira (1992-12-16; transfermarkt 1992-08-22); Benfica x Sporting (1993-03-21; transfermarkt 1993-03-28)
- árbitro (transfermarkt): conferido com a ficha do ogol em 8 jogos, 8 iguais
- público: 306 jogos sem o público da ESPN ficam com o do transfermarkt
- 277 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 4 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1993/94

- árbitro do Belenenses x Vitória de Setúbal (02/06/1994): o transfermarkt dá Hugo Soares Dias Figueiredo (perfil 44053, só este jogo) e o ogol, Manuel Soares Dias; sem terceira fonte, fica o do transfermarkt (revisão PT-020)
- 1 datas corrigidas: o football-data e o transfermarkt concordam contra o ogol (lista em data/coleta/por-1/correcoes/datas.csv)
- árbitro: 20 fichas do transfermarkt com a data a mais de 1 dia da do pacote (o par é único na temporada e o placar bate: o árbitro entra e fica a data do pacote): Braga x Porto (1993-09-22; transfermarkt 1993-09-19); Porto x Estrela da Amadora (1993-10-29; transfermarkt 1993-10-31); Estoril x Sporting (1993-11-30; transfermarkt 1993-11-28); Vitória de Setúbal x Famalicão (1993-12-12; transfermarkt 1993-12-10); Vitória de Guimarães x Boavista (1993-12-12; transfermarkt 1993-12-10); Gil Vicente x Porto (1993-12-12; transfermarkt 1993-12-10); Salgueiros x Braga (1993-12-12; transfermarkt 1993-12-10); União da Madeira x Estoril (1993-12-12; transfermarkt 1993-12-10); Belenenses x Marítimo (1993-12-12; transfermarkt 1993-12-10); Paços de Ferreira x Farense (1993-12-12; transfermarkt 1993-12-10); Sporting x Beira-Mar (1993-12-13; transfermarkt 1993-12-10); Gil Vicente x Beira-Mar (1994-01-02; transfermarkt 1993-12-29); Beira-Mar x Vitória de Guimarães (1994-01-30; transfermarkt 1994-01-09); Porto x Braga (1994-02-25; transfermarkt 1994-02-27); Boavista x Paços de Ferreira (1994-02-25; transfermarkt 1994-02-27); Boavista x Vitória de Setúbal (1994-03-11; transfermarkt 1994-03-13); Estrela da Amadora x Porto (1994-04-08; transfermarkt 1994-04-10); Sporting x Estoril (1994-04-28; transfermarkt 1994-04-30); Porto x Sporting (1994-05-03; transfermarkt 1994-04-24); União da Madeira x Porto (1994-05-10; transfermarkt 1994-04-30)
- árbitro (transfermarkt): conferido com a ficha do ogol em 11 jogos, 10 iguais; diferentes (fica o do transfermarkt): Belenenses x Vitória de Setúbal (1994-06-02): transfermarkt Hugo Soares Dias Figueiredo, ogol Manuel Soares Dias
- público: 306 jogos sem o público da ESPN ficam com o do transfermarkt
- 283 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 1 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1994/95

- Benfica 1-2 Sporting (30/04/1995): o ogol, o transfermarkt, a Wikipédia pt e o artigo da temporada do Benfica ("perdeu os dois jogos contra o Sporting") dão 1-2; a matriz e a tabela da RSSSF, o engsoccerdata e o football-data, 2-0. Fica o 1-2 (revisão PT-002)
- placar diferente na matriz da RSSSF — Benfica x Sporting (1995-04-30): ogol 1-2, RSSSF 2-0
- placar diferente no engsoccerdata — Porto x Vitória de Setúbal (1995-02-19): ogol 2-0, engsoccerdata 1-0
- placar diferente no engsoccerdata — Benfica x Sporting (1995-04-30): ogol 1-2, engsoccerdata 2-0
- placar diferente no football-data — Porto x Vitória de Setúbal (1995-02-19): ogol 2-0, football-data 1-0
- placar diferente no football-data — Benfica x Sporting (1995-04-30): ogol 1-2, football-data 2-0
- tabela publicada x jogos (RSSSF) — Sporting tabela [34, 22, 9, 3, 57, 22, 53] jogos [34, 23, 9, 2, 59, 21, 55]
- tabela publicada x jogos (RSSSF) — Benfica tabela [34, 22, 5, 7, 61, 28, 49] jogos [34, 21, 5, 8, 60, 30, 47]
- tabela publicada x jogos (Wikipédia) — Benfica tabela [34, 21, 5, 8, 61, 28, 47] jogos [34, 21, 5, 8, 60, 30, 47]
- árbitro (transfermarkt): conferido com a ficha do ogol em 8 jogos, 8 iguais
- público: 306 jogos sem o público da ESPN ficam com o do transfermarkt
- 305 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora

### 1995/96

- a tabela da Wikipédia erra gols, vitórias ou empates de algum clube; a da RSSSF fecha com os jogos (Benfica)
- placar corrigido: Leça x Boavista de 0-2 para 0-3 — o ogol traz 0-2; a matriz e a tabela da RSSSF, a tabela da Wikipédia, o engsoccerdata e o football-data trazem 0-3
- 1 datas corrigidas: o football-data e o transfermarkt concordam contra o ogol (lista em data/coleta/por-1/correcoes/datas.csv)
- tabela publicada x jogos (Wikipédia) — Benfica tabela [34, 22, 7, 5, 56, 25, 73] jogos [34, 22, 7, 5, 57, 27, 73]
- a tabela da Wikipédia não fecha com os jogos e a da RSSSF fecha: fica a ordem da RSSSF
- a ordem da RSSSF não sai de nenhum critério de desempate e a da Wikipédia sai: fica a da Wikipédia
- árbitro: ficha 2856469 do transfermarkt (SL Benfica 4-1 Leça FC, 1995-10-27): placar diferente do pacote (3-1); fica sem árbitro
- árbitro: ficha 2856599 do transfermarkt (Leça FC 0-2 Boavista FC, 1996-02-11): placar diferente do pacote (0-3); fica sem árbitro
- árbitro: 2 jogos sem ficha do transfermarkt casada: Benfica x Leça (1995-10-27); Leça x Boavista (1996-02-11)
- árbitro (transfermarkt): conferido com a ficha do ogol em 8 jogos, 8 iguais
- público: 304 jogos sem o público da ESPN ficam com o do transfermarkt
- 32 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora
- 273 jogos com hora só no ogol, antes de 1996/97 (a hora do ogol só foi conferida de 1996/97 em diante; ver as regras): ficam sem hora

### 1996/97

- árbitro (transfermarkt): conferido com a ficha do ogol em 8 jogos, 8 iguais
- público: 306 jogos sem o público da ESPN ficam com o do transfermarkt
- 33 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora

### 1997/98

- 3 datas corrigidas: o football-data e o transfermarkt concordam contra o ogol (lista em data/coleta/por-1/correcoes/datas.csv)
- árbitro: 2 fichas do transfermarkt com a data a mais de 1 dia da do pacote (o par é único na temporada e o placar bate: o árbitro entra e fica a data do pacote): Farense x Porto (1998-04-03; transfermarkt 1998-04-05); Leça x Boavista (1998-05-10; transfermarkt 1998-05-03)
- árbitro (transfermarkt): conferido com a ficha do ogol em 9 jogos, 9 iguais
- público: 306 jogos sem o público da ESPN ficam com o do transfermarkt
- 33 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora

### 1998/99

- a tabela da Wikipédia erra gols, vitórias ou empates de algum clube; a da RSSSF fecha com os jogos (Académica: 70 gols contra; os jogos dão 71)
- 1 datas corrigidas: o football-data e o transfermarkt concordam contra o ogol (lista em data/coleta/por-1/correcoes/datas.csv)
- tabela publicada x jogos (Wikipédia) — Académica tabela [34, 4, 9, 21, 30, 70, 21] jogos [34, 4, 9, 21, 30, 71, 21]
- a tabela da Wikipédia não fecha com os jogos e a da RSSSF fecha: fica a ordem da RSSSF
- árbitro: 1 fichas do transfermarkt com a data a mais de 1 dia da do pacote (o par é único na temporada e o placar bate: o árbitro entra e fica a data do pacote): Benfica x União de Leiria (1998-10-30; transfermarkt 1998-11-01)
- árbitro (transfermarkt): conferido com a ficha do ogol em 8 jogos, 8 iguais
- público: 306 jogos sem o público da ESPN ficam com o do transfermarkt
- 23 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora

### 1999/00

- 6 datas corrigidas: o football-data e o transfermarkt concordam contra o ogol (lista em data/coleta/por-1/correcoes/datas.csv)
- árbitro: 2 fichas do transfermarkt com a data a mais de 1 dia da do pacote (o par é único na temporada e o placar bate: o árbitro entra e fica a data do pacote): Santa Clara x Sporting (1999-08-20; transfermarkt 1999-08-22); Braga x União de Leiria (2000-02-25; transfermarkt 2000-02-27)
- árbitro (transfermarkt): conferido com a ficha do ogol em 22 jogos, 22 iguais
- público: 306 jogos sem o público da ESPN ficam com o do transfermarkt
- 22 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora

### 2000/01

- 6 datas corrigidas: o football-data e o transfermarkt concordam contra o ogol (lista em data/coleta/por-1/correcoes/datas.csv)
- árbitro: 4 fichas do transfermarkt sem o árbitro
- árbitro (transfermarkt): conferido com a ficha do ogol em 17 jogos, 17 iguais
- público: 305 jogos sem o público da ESPN ficam com o do transfermarkt
- 245 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora

### 2001/02

- 3 datas corrigidas: o football-data e o transfermarkt concordam contra o ogol (lista em data/coleta/por-1/correcoes/datas.csv)
- árbitro (transfermarkt): conferido com a ficha do ogol em 277 jogos, 277 iguais
- público: 305 jogos sem o público da ESPN ficam com o do transfermarkt
- 129 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora

### 2002/03

- 1 datas corrigidas: o football-data e o transfermarkt concordam contra o ogol (lista em data/coleta/por-1/correcoes/datas.csv)
- árbitro: 1 fichas do transfermarkt sem o árbitro
- árbitro (transfermarkt): conferido com a ficha do ogol em 9 jogos, 9 iguais
- público: 183 jogos sem o público da ESPN ficam com o do transfermarkt
- 230 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora

### 2003/04

- 1 datas corrigidas: o football-data e o transfermarkt concordam contra o ogol (lista em data/coleta/por-1/correcoes/datas.csv)
- árbitro: 2 fichas do transfermarkt sem o árbitro
- árbitro (transfermarkt): conferido com a ficha do ogol em 12 jogos, 12 iguais
- público: 250 jogos sem o público da ESPN ficam com o do transfermarkt
- 26 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora

### 2004/05

- árbitro (transfermarkt): conferido com a ficha do ogol em 13 jogos, 13 iguais
- público: 306 jogos sem o público da ESPN ficam com o do transfermarkt
- 32 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora

### 2005/06

- Académica, Naval e Belenenses terminaram com 39 pontos; a Wikipédia (e os sites que a repetem) põe a Académica em 13º e o Naval em 14º, a RSSSF o contrário (que é o que dá o confronto direto entre os três). Fica a da RSSSF
- o Belenenses terminou em 15º, na zona de rebaixamento, e ficou na 1ª divisão: o Gil Vicente foi rebaixado no lugar dele (caso Mateus, jogador inscrito irregularmente)
- 1 datas corrigidas: o football-data e o transfermarkt concordam contra o ogol (lista em data/coleta/por-1/correcoes/datas.csv)
- fica a ordem da RSSSF: 13º Naval e 14º Académica (39 pontos, com o Belenenses): confronto direto entre os três (Naval 7, Académica 5, Belenenses 4), como na RSSSF e na Wikipédia pt (revisão PT-005, decisão D-19 c)
- árbitro: 5 fichas do transfermarkt com a data a mais de 1 dia da do pacote (o par é único na temporada e o placar bate: o árbitro entra e fica a data do pacote): União de Leiria x Belenenses (2006-01-23; transfermarkt 2006-01-21); Paços de Ferreira x Boavista (2006-01-27; transfermarkt 2006-01-29); Vitória de Setúbal x Porto (2006-03-10; transfermarkt 2006-03-12); Naval 1º de Maio x Nacional da Madeira (2006-03-17; transfermarkt 2006-03-19); Nacional da Madeira x Belenenses (2006-04-07; transfermarkt 2006-04-09)
- árbitro (transfermarkt): conferido com a ficha do ogol em 12 jogos, 12 iguais
- público: 306 jogos sem o público da ESPN ficam com o do transfermarkt
- 28 jogos com a hora do ogol à meia-noite de Lisboa ou depois, ou às 23:00 na noite em que acaba o horário de verão (é o 00:00 do ogol, hora desconhecida, convertido para o horário de Brasília): ficam sem hora

### 2006/07

- 2 datas corrigidas: o football-data e o transfermarkt concordam contra o ogol (lista em data/coleta/por-1/correcoes/datas.csv)
- árbitro: 8 fichas do transfermarkt com a data a mais de 1 dia da do pacote (o par é único na temporada e o placar bate: o árbitro entra e fica a data do pacote): Boavista x Estrela da Amadora (2006-11-24; transfermarkt 2006-11-26); Sporting x Benfica (2006-12-01; transfermarkt 2006-12-03); Belenenses x Braga (2006-12-08; transfermarkt 2006-12-10); Marítimo x Belenenses (2006-12-15; transfermarkt 2006-12-17); Boavista x Marítimo (2007-01-12; transfermarkt 2007-01-14); União de Leiria x Porto (2007-01-26; transfermarkt 2007-01-28); Benfica x Boavista (2007-02-02; transfermarkt 2007-02-04); Sporting x Desportivo das Aves (2007-02-23; transfermarkt 2007-02-25)
- árbitro (transfermarkt): conferido com a ficha do ogol em 10 jogos, 10 iguais
- público: 4 jogos sem o público da ESPN ficam com o do transfermarkt
- público: o da ESPN fica; o do transfermarkt é igual em 94 jogos, a até 5% em 27 e diferente em 115
- gols da ESPN não batem com o placar — Vitória de Setúbal 1-1 Académica: ESPN 0-1 (descartados)
- gols da ESPN não batem com o placar — Belenenses 0-2 Boavista: ESPN 0-1 (descartados)
- gols da ESPN não batem com o placar — Académica 1-3 Nacional da Madeira: ESPN 0-3 (descartados)

### 2007/08

- Porto com 75 pontos: os 6 descontados em 2008 (caso Apito Final) foram devolvidos em 2017 pelo Conselho de Justiça da FPF, como nas Wikipédias pt e en (decisão D-20 a); União de Leiria com 3 pontos a menos, como na RSSSF (sem fonte da devolução). A ordem é a mesma nos dois casos
- Boavista rebaixado pelo caso Apito Final (terminou em 9º); o Paços de Ferreira, 15º, ficou na 1ª divisão
- resultado decidido fora de campo: Belenenses x Naval 1º de Maio fica 0-3 (ogol DA) — o Belenenses escalou um jogador irregular (16ª rodada): derrota por 0-3 (ficha do ogol; RSSSF: "awarded 0-3; originally 2-1") e mais 3 pontos descontados (RSSSF e Wikipédia)
- punição tirada da tabela da RSSSF: Porto -6 pontos
- punição tirada da tabela da RSSSF: União de Leiria -3 pontos
- ajuste de pontos de Porto: +0 (tabela publicada -6) — 6 pontos descontados em 2008 (caso Apito Final) e devolvidos em 2017 pelo Conselho de Justiça da FPF
- tabela publicada x jogos (RSSSF) — Porto tabela [30, 24, 3, 3, 60, 13, 69] jogos [30, 24, 3, 3, 60, 13, 75]
- tabela publicada x jogos (Wikipédia) — União de Leiria tabela [30, 3, 7, 20, 25, 53, 16] jogos [30, 3, 7, 20, 25, 53, 13]
- árbitro (transfermarkt): conferido com a ficha do ogol em 8 jogos, 8 iguais
- público: 4 jogos sem o público da ESPN ficam com o do transfermarkt
- público: o da ESPN fica; o do transfermarkt é igual em 73 jogos, a até 5% em 35 e diferente em 128

### 2008/09

- a tabela da RSSSF dá 46 pontos ao Leixões (os jogos dão 45, como na Wikipédia)
- Estrela da Amadora rebaixado por dívidas (terminou em 11º); o Belenenses, 15º, ficou na 1ª divisão
- 1 datas corrigidas: o football-data e o transfermarkt concordam contra o ogol (lista em data/coleta/por-1/correcoes/datas.csv)
- placar diferente na ESPN — Vitória de Setúbal x Braga (2009-04-05): ogol 0-3, ESPN 0-2
- tabela publicada x jogos (RSSSF) — Leixões tabela [30, 12, 9, 9, 30, 31, 46] jogos [30, 12, 9, 9, 30, 31, 45]
- árbitro (transfermarkt): conferido com a ficha do ogol em 17 jogos, 17 iguais
- público: 4 jogos sem o público da ESPN ficam com o do transfermarkt
- público: o da ESPN fica; o do transfermarkt é igual em 58 jogos, a até 5% em 31 e diferente em 147
- gols da ESPN não batem com o placar — Sporting 3-1 Trofense: ESPN 4-1 (descartados)
- gols da ESPN não batem com o placar — Trofense 1-2 Leixões: ESPN 1-3 (descartados)
- gols da ESPN não batem com o placar — Belenenses 1-0 Académica: ESPN 2-0 (descartados)
- gols da ESPN não batem com o placar — Vitória de Setúbal 2-0 Belenenses: ESPN 2-1 (descartados)
- gols da ESPN não batem com o placar — Rio Ave 2-4 Vitória de Guimarães: ESPN 2-5 (descartados)
- gols da ESPN não batem com o placar — Vitória de Setúbal 0-3 Braga: ESPN 0-2 (descartados)
- gols da ESPN não batem com o placar — Rio Ave 0-3 Nacional da Madeira: ESPN 0-4 (descartados)
- gols da ESPN não batem com o placar — Belenenses 1-0 Rio Ave: ESPN 2-0 (descartados)
- gols da ESPN não batem com o placar — Estrela da Amadora 1-0 Vitória de Guimarães: ESPN 2-0 (descartados)

### 2009/10

- árbitro (transfermarkt): conferido com a ficha do ogol em 9 jogos, 9 iguais
- público: 17 jogos sem o público da ESPN ficam com o do transfermarkt
- público: o da ESPN fica; o do transfermarkt é igual em 71 jogos, a até 5% em 28 e diferente em 124
- gols da ESPN não batem com o placar — Porto 3-0 Nacional da Madeira: ESPN 6-0 (descartados)

### 2010/11

- árbitro do Sporting x Vitória de Guimarães (08/11/2010): o transfermarkt dá Elmano Santos e o ogol, André Gralha; sem terceira fonte, fica o do transfermarkt (revisão PT-020)
- ESPN com 239 de 240 jogos (ex. sem ESPN: Beira-Mar x Marítimo, 2010-09-18)
- árbitro (transfermarkt): conferido com a ficha do ogol em 99 jogos, 98 iguais; diferentes (fica o do transfermarkt): Sporting x Vitória de Guimarães (2010-11-08): transfermarkt Elmano Santos, ogol André Gralha
- público: 27 jogos sem o público da ESPN ficam com o do transfermarkt
- público: o da ESPN fica; o do transfermarkt é igual em 64 jogos, a até 5% em 28 e diferente em 121
- gols da ESPN não batem com o placar — Braga 3-1 Portimonense: ESPN 6-2 (descartados)
- gols da ESPN não batem com o placar — Naval 1º de Maio 0-1 Porto: ESPN 0-2 (descartados)
- gols da ESPN não batem com o placar — Paços de Ferreira 1-0 Sporting: ESPN 2-0 (descartados)
- gols da ESPN não batem com o placar — Benfica 1-2 Académica: ESPN 2-3 (descartados)
- gols da ESPN não batem com o placar — Nacional da Madeira 2-1 Benfica: ESPN 4-0 (descartados)
- gols da ESPN não batem com o placar — Porto 3-0 Beira-Mar: ESPN 6-0 (descartados)
- gols da ESPN não batem com o placar — Sporting 1-0 Marítimo: ESPN 2-0 (descartados)
- gols da ESPN não batem com o placar — Benfica 3-0 Vitória de Setúbal: ESPN 6-0 (descartados)
- gols da ESPN não batem com o placar — Braga 1-0 Marítimo: ESPN 2-0 (descartados)
- gols da ESPN não batem com o placar — Rio Ave 0-2 Porto: ESPN 0-4 (descartados)
- gols da ESPN não batem com o placar — Naval 1º de Maio 1-3 Sporting: ESPN 2-6 (descartados)
- gols da ESPN não batem com o placar — Vitória de Guimarães 2-1 Benfica: ESPN 4-2 (descartados)
- gols da ESPN não batem com o placar — Benfica 2-0 Sporting: ESPN 4-0 (descartados)
- gols da ESPN não batem com o placar — Paços de Ferreira 2-2 Braga: ESPN 4-4 (descartados)
- gols da ESPN não batem com o placar — Nacional da Madeira 0-2 Porto: ESPN 0-4 (descartados)
- gols da ESPN não batem com o placar — Braga 3-1 Naval 1º de Maio: ESPN 6-2 (descartados)
- gols da ESPN não batem com o placar — Marítimo 0-1 Benfica: ESPN 0-2 (descartados)
- gols da ESPN não batem com o placar — Porto 2-0 Olhanense: ESPN 4-0 (descartados)
- gols da ESPN não batem com o placar — Sporting 1-1 Nacional da Madeira: ESPN 2-2 (descartados)
- gols da ESPN não batem com o placar — Vitória de Setúbal 1-0 Paços de Ferreira: ESPN 2-0 (descartados)
- gols da ESPN não batem com o placar — Benfica 1-0 Braga: ESPN 2-0 (descartados)
- gols da ESPN não batem com o placar — Beira-Mar 1-1 Sporting: ESPN 2-2 (descartados)
- gols da ESPN não batem com o placar — Vitória de Guimarães 1-1 Porto: ESPN 2-2 (descartados)
- gols da ESPN não batem com o placar — Vitória de Setúbal 2-1 Vitória de Guimarães: ESPN 4-2 (descartados)
- gols da ESPN não batem com o placar — Sporting 1-0 Rio Ave: ESPN 2-0 (descartados)
- gols da ESPN não batem com o placar — Porto 5-1 União de Leiria: ESPN 10-2 (descartados)
- gols da ESPN não batem com o placar — Benfica 2-0 Paços de Ferreira: ESPN 4-0 (descartados)
- gols da ESPN não batem com o placar — Académica 0-1 Porto: ESPN 0-2 (descartados)
- gols da ESPN não batem com o placar — Rio Ave 2-0 Braga: ESPN 4-0 (descartados)
- gols da ESPN não batem com o placar — Braga 2-3 Beira-Mar: ESPN 4-6 (descartados)
- gols da ESPN não batem com o placar — Porto 5-0 Benfica: ESPN 8-0 (descartados)
- gols da ESPN não batem com o placar — Sporting 2-3 Vitória de Guimarães: ESPN 4-5 (descartados)
- gols da ESPN não batem com o placar — Vitória de Guimarães 2-1 Braga: ESPN 4-2 (descartados)
- gols da ESPN não batem com o placar — Porto 2-0 Portimonense: ESPN 4-0 (descartados)
- gols da ESPN não batem com o placar — Vitória de Setúbal 0-1 Académica: ESPN 0-2 (descartados)
- gols da ESPN não batem com o placar — Beira-Mar 1-3 Benfica: ESPN 2-6 (descartados)
- gols da ESPN não batem com o placar — Benfica 2-0 Olhanense: ESPN 4-0 (descartados)
- gols da ESPN não batem com o placar — União de Leiria 3-1 Braga: ESPN 4-2 (descartados)
- gols da ESPN não batem com o placar — Porto 1-0 Vitória de Setúbal: ESPN 2-0 (descartados)
- gols da ESPN não batem com o placar — Braga 5-0 Académica: ESPN 8-0 (descartados)
- gols da ESPN não batem com o placar — Benfica 5-2 Rio Ave: ESPN 10-4 (descartados)
- gols da ESPN não batem com o placar — Paços de Ferreira 0-3 Porto: ESPN 0-6 (descartados)
- gols da ESPN não batem com o placar — Vitória de Setúbal 0-3 Sporting: ESPN 0-6 (descartados)
- gols da ESPN não batem com o placar — Porto 4-1 Marítimo: ESPN 6-2 (descartados)
- gols da ESPN não batem com o placar — Sporting 2-1 Braga: ESPN 4-2 (descartados)
- gols da ESPN não batem com o placar — União de Leiria 0-3 Benfica: ESPN 0-6 (descartados)
- gols da ESPN não batem com o placar — Sporting 2-3 Paços de Ferreira: ESPN 4-6 (descartados)
- gols da ESPN não batem com o placar — Académica 0-1 Benfica: ESPN 0-2 (descartados)
- gols da ESPN não batem com o placar — Porto 3-1 Naval 1º de Maio: ESPN 6-2 (descartados)
- gols da ESPN não batem com o placar — Beira-Mar 0-1 Porto: ESPN 0-2 (descartados)
- gols da ESPN não batem com o placar — Benfica 4-2 Nacional da Madeira: ESPN 8-4 (descartados)
- gols da ESPN não batem com o placar — Marítimo 0-3 Sporting: ESPN 0-6 (descartados)
- gols da ESPN não batem com o placar — Porto 3-0 Nacional da Madeira: ESPN 6-0 (descartados)
- gols da ESPN não batem com o placar — Sporting 3-3 Naval 1º de Maio: ESPN 6-6 (descartados)
- gols da ESPN não batem com o placar — Porto 1-0 Rio Ave: ESPN 2-0 (descartados)
- gols da ESPN não batem com o placar — Vitória de Setúbal 0-2 Benfica: ESPN 0-4 (descartados)
- gols da ESPN não batem com o placar — Benfica 3-0 Vitória de Guimarães: ESPN 6-0 (descartados)
- gols da ESPN não batem com o placar — Braga 0-2 Porto: ESPN 0-4 (descartados)
- gols da ESPN não batem com o placar — Braga 1-2 Paços de Ferreira: ESPN 2-4 (descartados)
- gols da ESPN não batem com o placar — Sporting 0-2 Benfica: ESPN 0-4 (descartados)
- gols da ESPN não batem com o placar — Benfica 2-1 Marítimo: ESPN 4-2 (descartados)
- gols da ESPN não batem com o placar — Nacional da Madeira 1-0 Sporting: ESPN 2-0 (descartados)
- gols da ESPN não batem com o placar — Porto 2-0 Vitória de Guimarães: ESPN 4-0 (descartados)
- gols da ESPN não batem com o placar — Braga 2-1 Benfica: ESPN 4-2 (descartados)
- gols da ESPN não batem com o placar — Sporting 1-0 Beira-Mar: ESPN 2-0 (descartados)
- gols da ESPN não batem com o placar — Benfica 1-1 Portimonense: ESPN 2-2 (descartados)
- gols da ESPN não batem com o placar — União de Leiria 0-2 Porto: ESPN 0-4 (descartados)
- gols da ESPN não batem com o placar — Porto 3-1 Académica: ESPN 6-2 (descartados)
- gols da ESPN não batem com o placar — Braga 1-0 Rio Ave: ESPN 2-0 (descartados)
- gols da ESPN não batem com o placar — Paços de Ferreira 1-5 Benfica: ESPN 2-10 (descartados)
- gols da ESPN não batem com o placar — União de Leiria 1-3 Marítimo: ESPN 2-6 (descartados)
- gols da ESPN não batem com o placar — Académica 1-0 Portimonense: ESPN 2-0 (descartados)
- gols da ESPN não batem com o placar — Beira-Mar 1-2 Braga: ESPN 2-4 (descartados)
- gols da ESPN não batem com o placar — Benfica 1-2 Porto: ESPN 2-4 (descartados)
- gols da ESPN não batem com o placar — Vitória de Guimarães 1-1 Sporting: ESPN 2-2 (descartados)
- gols da ESPN não batem com o placar — Marítimo 1-1 Nacional da Madeira: ESPN 2-2 (descartados)
- gols da ESPN não batem com o placar — Sporting 2-0 Académica: ESPN 4-0 (descartados)
- gols da ESPN não batem com o placar — Naval 1º de Maio 2-1 Benfica: ESPN 4-2 (descartados)
- gols da ESPN não batem com o placar — Braga 3-1 Vitória de Guimarães: ESPN 6-2 (descartados)
- gols da ESPN não batem com o placar — Académica 1-1 Vitória de Setúbal: ESPN 2-1 (descartados)
- gols da ESPN não batem com o placar — Benfica 2-1 Beira-Mar: ESPN 4-2 (descartados)
- gols da ESPN não batem com o placar — Porto 3-2 Sporting: ESPN 6-4 (descartados)
- gols da ESPN não batem com o placar — Sporting 2-1 Portimonense: ESPN 4-2 (descartados)
- gols da ESPN não batem com o placar — Olhanense 1-1 Benfica: ESPN 2-2 (descartados)
- gols da ESPN não batem com o placar — Vitória de Setúbal 0-4 Porto: ESPN 0-8 (descartados)
- gols da ESPN não batem com o placar — Porto 3-3 Paços de Ferreira: ESPN 6-6 (descartados)
- gols da ESPN não batem com o placar — Rio Ave 1-2 Benfica: ESPN 2-4 (descartados)
- gols da ESPN não batem com o placar — Braga 0-1 Sporting: ESPN 0-2 (descartados)
- gols da ESPN não batem com o placar — Marítimo 0-2 Porto: ESPN 0-4 (descartados)

### 2011/12

- árbitro (transfermarkt): conferido com a ficha do ogol em 21 jogos, 21 iguais
- público: 150 jogos sem o público da ESPN ficam com o do transfermarkt
- público: o da ESPN fica; o do transfermarkt é igual em 29 jogos, a até 5% em 8 e diferente em 53
- gols da ESPN não batem com o placar — Gil Vicente 2-2 Benfica: ESPN 4-4 (descartados)
- gols da ESPN não batem com o placar — Vitória de Guimarães 0-1 Porto: ESPN 0-2 (descartados)
- gols da ESPN não batem com o placar — União de Leiria 1-2 Académica: ESPN 2-4 (descartados)
- gols da ESPN não batem com o placar — Porto 3-1 Gil Vicente: ESPN 6-2 (descartados)
- gols da ESPN não batem com o placar — Benfica 3-1 CD Feirense: ESPN 6-2 (descartados)
- gols da ESPN não batem com o placar — Braga 2-0 Marítimo: ESPN 4-0 (descartados)
- gols da ESPN não batem com o placar — Gil Vicente 2-0 Académica: ESPN 4-0 (descartados)
- gols da ESPN não batem com o placar — Sporting 2-3 Marítimo: ESPN 4-6 (descartados)
- gols da ESPN não batem com o placar — Vitória de Guimarães 0-3 Beira-Mar: ESPN 0-6 (descartados)
- gols da ESPN não batem com o placar — Paços de Ferreira 2-3 Sporting: ESPN 4-6 (descartados)
- gols da ESPN não batem com o placar — Braga 3-0 CD Feirense: ESPN 6-0 (descartados)
- gols da ESPN não batem com o placar — Vitória de Guimarães 1-0 CD Feirense: ESPN 2-0 (descartados)
- gols da ESPN não batem com o placar — Porto 2-0 CD Feirense: ESPN 4-0 (descartados)

### 2012/13

- árbitro (transfermarkt): conferido com a ficha do ogol em 9 jogos, 9 iguais
- público: 220 jogos sem o público da ESPN ficam com o do transfermarkt
- público: o da ESPN fica; o do transfermarkt é igual em 10 jogos, a até 5% em 1 e diferente em 8
- gols da ESPN não batem com o placar — Estoril 2-0 Vitória de Guimarães: ESPN 4-0 (descartados)

### 2013/14

- jogo acrescentado: Benfica 2-0 Sporting (2014-02-11) — falta no calendário do ogol; o football-data e o engsoccerdata trazem 2-0 em 11/02/2014 (o jogo da 18ª rodada, adiado); as tabelas da RSSSF e da Wikipédia só fecham com ele
- árbitro: 4 fichas do transfermarkt sem o árbitro
- árbitro (transfermarkt): conferido com a ficha do ogol em 12 jogos, 12 iguais
- público: 221 jogos sem o público da ESPN ficam com o do transfermarkt
- público: o da ESPN fica; o do transfermarkt é igual em 7 jogos, a até 5% em 0 e diferente em 11
- gols da ESPN não batem com o placar — Sporting 5-1 Arouca: ESPN 5-0 e gol sem clube (descartados)
- gols da ESPN não batem com o placar — Arouca 1-2 Estoril: ESPN 0-2 e gol sem clube (descartados)
- gols da ESPN não batem com o placar — Arouca 1-0 Rio Ave: ESPN 0-0 e gol sem clube (descartados)
- gols da ESPN não batem com o placar — Nacional da Madeira 0-1 Arouca: ESPN 0-0 e gol sem clube (descartados)

### 2014/15

- árbitro: 3 fichas do transfermarkt sem o árbitro
- árbitro (transfermarkt): conferido com a ficha do ogol em 8 jogos, 8 iguais
- público: o da ESPN fica; o do transfermarkt é igual em 219 jogos, a até 5% em 11 e diferente em 76

### 2015/16

- 1 datas corrigidas: o football-data e o transfermarkt concordam contra o ogol (lista em data/coleta/por-1/correcoes/datas.csv)
- árbitro: 9 fichas do transfermarkt sem o árbitro
- árbitro (transfermarkt): conferido com a ficha do ogol em 8 jogos, 8 iguais
- público: 4 jogos sem o público da ESPN ficam com o do transfermarkt
- público: o da ESPN fica; o do transfermarkt é igual em 301 jogos, a até 5% em 1 e diferente em 0

### 2016/17

- árbitro: 2 fichas do transfermarkt com a data a mais de 1 dia da do pacote (o par é único na temporada e o placar bate: o árbitro entra e fica a data do pacote): Moreirense x CD Feirense (2017-02-02; transfermarkt 2017-01-30); Rio Ave x Braga (2017-02-02; transfermarkt 2017-01-30)
- árbitro (transfermarkt): conferido com a ficha do ogol em 9 jogos, 9 iguais
- público: o da ESPN fica; o do transfermarkt é igual em 306 jogos, a até 5% em 0 e diferente em 0
- gols da ESPN não batem com o placar — Tondela 0-1 Belenenses: ESPN 0-2 (descartados)

### 2017/18

- Belenenses não está na temporada seguinte, mas não foi rebaixado: a SAD separou-se do clube em 2018 e seguiu na 1ª divisão como Belenenses SAD (clube à parte); o CF Os Belenenses recomeçou nas divisões distritais, sem ter sido rebaixado em campo
- árbitro (transfermarkt): conferido com a ficha do ogol em 8 jogos, 8 iguais
- público: o da ESPN fica; o do transfermarkt é igual em 305 jogos, a até 5% em 0 e diferente em 1

### 2018/19

- árbitro (transfermarkt): conferido com a ficha do ogol em 8 jogos, 8 iguais
- público: o da ESPN fica; o do transfermarkt é igual em 305 jogos, a até 5% em 0 e diferente em 1

### 2019/20

- a tabela da Wikipédia dá um gol pró e um contra a menos ao Gil Vicente e ao Paços de Ferreira; os jogos fecham com a RSSSF, o football-data e o engsoccerdata
- Vitória de Setúbal e Desportivo das Aves rebaixados por não cumprirem as regras de licenciamento; o Portimonense, 17º, ficou na 1ª divisão
- tabela publicada x jogos (Wikipédia) — Gil Vicente tabela [34, 11, 10, 13, 39, 43, 43] jogos [34, 11, 10, 13, 40, 44, 43]
- tabela publicada x jogos (Wikipédia) — Paços de Ferreira tabela [34, 11, 6, 17, 35, 51, 39] jogos [34, 11, 6, 17, 36, 52, 39]
- a tabela da Wikipédia não fecha com os jogos e a da RSSSF fecha: fica a ordem da RSSSF
- rebaixados: pela temporada seguinte ['Desportivo das Aves', 'Vitória de Setúbal']; marca da Wikipédia ['Vitória de Setúbal']
- árbitro (transfermarkt): conferido com a ficha do ogol em 8 jogos, 8 iguais
- público: o da ESPN fica; o do transfermarkt é igual em 216 jogos, a até 5% em 0 e diferente em 0
- 1 jogos com a hora do football-data diferente da ESPN e do ogol, que concordam entre si: fica a da ESPN

### 2020/21

- Rio Ave perdeu o play-off de manutenção (contra um clube da 2ª divisão) e foi rebaixado
- árbitro: 2 fichas do transfermarkt sem o árbitro
- árbitro (transfermarkt): conferido com a ficha do ogol em 7 jogos, 7 iguais
- público: o da ESPN fica; o do transfermarkt é igual em 5 jogos, a até 5% em 1 e diferente em 0

### 2021/22

- ESPN com 305 de 306 jogos (ex. sem ESPN: Belenenses SAD x Benfica, 2021-11-27)
- Moreirense perdeu o play-off de manutenção (contra um clube da 2ª divisão) e foi rebaixado
- árbitro (transfermarkt): conferido com a ficha do ogol em 9 jogos, 9 iguais
- público: 1 jogos sem o público da ESPN ficam com o do transfermarkt
- público: o da ESPN fica; o do transfermarkt é igual em 301 jogos, a até 5% em 2 e diferente em 1
- 1 jogos com a hora do football-data diferente da ESPN e do ogol, que concordam entre si: fica a da ESPN

### 2022/23

- árbitro de 4 jogos (Rio Ave x Portimonense, Chaves x Santa Clara, Paços de Ferreira x Gil Vicente e Vizela x Chaves): o transfermarkt dá Bruno Costa (perfil 37361, Bruno Miguel Martins Costa, AF Braga), outro que o Bruno José Costa (perfil 39767, AF Viana do Castelo) dos outros jogos; o ogol dá Bruno Pires Costa (AF Viana do Castelo) nos dois perfis. Sem terceira fonte, fica o do transfermarkt (revisão PT-020)
- ESPN com 301 de 306 jogos (ex. sem ESPN: Arouca x Santa Clara, 2023-02-11)
- Marítimo perdeu o play-off de manutenção (contra um clube da 2ª divisão) e foi rebaixado
- árbitro (transfermarkt): conferido com a ficha do ogol em 16 jogos, 16 iguais
- público: 5 jogos sem o público da ESPN ficam com o do transfermarkt
- público: o da ESPN fica; o do transfermarkt é igual em 297 jogos, a até 5% em 4 e diferente em 0
- gols da ESPN não batem com o placar — Porto 2-1 Casa Pia: ESPN 4-2 (descartados)

### 2023/24

- Portimonense perdeu o play-off de manutenção (contra um clube da 2ª divisão) e foi rebaixado
- árbitro: 1 fichas do transfermarkt com a data a mais de 1 dia da do pacote (o par é único na temporada e o placar bate: o árbitro entra e fica a data do pacote): Vizela x Gil Vicente (2023-09-01; transfermarkt 2023-09-03)
- árbitro (transfermarkt): conferido com a ficha do ogol em 8 jogos, 8 iguais
- público: o da ESPN fica; o do transfermarkt é igual em 306 jogos, a até 5% em 0 e diferente em 0

### 2024/25

- árbitro (transfermarkt): conferido com a ficha do ogol em 8 jogos, 8 iguais
- público: o da ESPN fica; o do transfermarkt é igual em 303 jogos, a até 5% em 0 e diferente em 2

### 2025/26

- árbitro (transfermarkt): conferido com a ficha do ogol em 8 jogos, 8 iguais
- público: o da ESPN fica; o do transfermarkt é igual em 305 jogos, a até 5% em 1 e diferente em 0

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_por.py` (serve para todas as divisões portuguesas): nome de exibição como o clube é conhecido no Brasil, cidade e país. Nomes únicos no mundo: "Nacional da Madeira", "Oriental de Lisboa", "CD Feirense", "Caldas SC" e "AD Sanjoanense" (há Nacional e Oriental no Uruguai, Feirense, Caldas e Sanjoanense no Brasil).
- Clubes à parte: Belenenses (CF Os Belenenses, até 2017/18) e Belenenses SAD (2018/19 a 2021/22); AVS (2024/25 em diante) e Desportivo das Aves; SL Elvas e O Elvas. O Estrela da Amadora de hoje fica com a história do antigo, como no ogol.
- O ogol entra pelo código do clube (tabela `OGOL` do cadastro); a ESPN é casada por votação jogo a jogo (mesma data e placar): 40 códigos.
- Os nomes de cada fonte, com os anos, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Autores dos gols e cartões antes da ESPN:** nenhuma fonte em lote traz.
- **Público antes de 1989/90 e estádio antes da ESPN:** nenhuma fonte em lote (a ficha do transfermarkt traz o estádio, mas não foi lido).
- **Árbitro antes de 1989/90:** nenhuma fonte em lote (numa amostra de 3 fichas do transfermarkt por temporada, de 1975/76 a 1988/89, nenhuma traz o árbitro).
- **Play-offs de manutenção (contra clubes da 2ª divisão):** ficam de fora (entram com a 2ª divisão).
- **Campeonato de Portugal (1921/22 a 1937/38, em mata-mata):** é outra competição; fica de fora.
- **Zonas europeias:** a classificação rodada a rodada marca só título e rebaixamento.
