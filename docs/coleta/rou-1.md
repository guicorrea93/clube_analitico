# Campeonato Romeno — coleta de dados

Gerado por `python coleta/rou-1/importar.py`. Pacote em `data/coleta/rou-1/pacote/`.

**Edições:** 108: os 108 títulos da lista da RSSSF e da Wikipédia — os torneios de Bucareste e Ploiești de 1909/10 a 1920/21 (9; sem 1916-1919, guerra), o campeonato nacional em mata-mata entre os campeões regionais de 1921/22 a 1931/32 (11) e a Divizia A / Liga I de 1932/33 a 2025/26 (88; sem 1941/42 a 1945/46, guerra). Ficam de fora o torneio de guerra de 1942/43 (não oficial), as fases regionais de 1921/22 a 1931/32 e 2026/27.

**Total:** 21657 jogos, 59299 gols, 143 clubes. Sem a ESPN: os autores dos gols só nas fichas da Wikipédia do mata-mata de 1921/22 a 1931/32.

**Hora:** a hora local do jogo, no horário de Bucareste (`Europe/Bucharest`; PE-T1): 2174 pelo ogol (no horário de Brasília), 4109 pelo football-data (no horário do Reino Unido), convertidas por `coleta/comum-europa/fuso.py`. Ordem da PE-57 (Guilherme, 25/12/2026): duas fontes que concordam valem contra uma; sem isso, a ESPN, depois o football-data, depois o ogol. Conferência: ogol e football-data dão a mesma hora em 3981 de 4069 jogos. 139 horas do ogol ficam de fora (138 passam da meia-noite no horário local e 1 cai antes das 08:00 ou depois das 22:59): é a marca de hora desconhecida do ogol.

**Fontes:**
- Wikipédia (en): tabela final dos torneios de 1909/10 a 1920/21; fichas do mata-mata (data, estádio, árbitro, gols); matriz de resultados da Divizia A (base dos jogos de 1932/33 a 1940/41 e de 1954) e tabelas (ordem oficial, punições);
- RSSSF: os jogos do mata-mata nacional e a final dos anos de dois grupos (roemhist.html), as tabelas finais (roemhist.html até 1997/98 e a página de cada temporada desde 1998/99), a lista de campeões e de artilheiros;
- ogol (zerozero): base dos jogos desde 1946/47 (menos 1954), com data, hora e rodada; calendários em `data/cache/ogol-rou-1/`;
- football-data (desde 2012/13): conferência de placar e hora.

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Pontos 2-1-0 até 1993/94 e 3-1-0 desde 1994/95. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (fusão, desistência e retirada viram "não caiu"); em 1940/41 (antes da guerra), a marca da Wikipédia. Mando invertido no ogol: vale a matriz da Wikipédia quando ela tem o par ao contrário com o mesmo placar. Mata-mata: o vencedor do W.O. é quem joga a fase seguinte; na final, o campeão da RSSSF.

**Formatos:** torneios em pontos corridos (só a tabela) até 1920/21; mata-mata em jogo único (empate, novo jogo) de 1921/22 a 1931/32; Divizia A em turno e returno desde 1932/33, com dois grupos e final de ida e volta em 1932/33, 1933/34 e 1937/38 (o campeão e o vice pela final; os outros pela posição no grupo), de ano civil de 1950 a 1956; desde 2015/16, play-off do título e play-out depois da fase regular, com a metade dos pontos dela (arredondada para cima).

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 65 tabelas, confronto direto em 25, média de gols em 23).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1909/10 | 3 | 0 | 0 | 0 | 0 / 0 | Olympia București | — |
| 1910/11 | 3 | 0 | 0 | 0 | 0 / 0 | Olympia București | — |
| 1911/12 | 3 | 0 | 0 | 0 | 0 / 0 | Prahova Ploiești | — |
| 1912/13 | 6 | 0 | 0 | 0 | 0 / 0 | Colentina București | — |
| 1913/14 | 4 | 0 | 0 | 0 | 0 / 0 | Colentina București | — |
| 1914/15 | 6 | 0 | 0 | 0 | 0 / 0 | Româno-Americană București | — |
| 1915/16 | 4 | 0 | 0 | 0 | 0 / 0 | Prahova Ploiești | — |
| 1919/20 | 4 | 0 | 0 | 0 | 0 / 0 | Venus București | — |
| 1920/21 | 6 | 0 | 0 | 0 | 0 / 0 | Unirea Tricolor București | — |
| 1921/22 | 7 | 7 | 16 | 7 | 0 / 0 | Chinezul Timișoara | — |
| 1922/23 | 8 | 9 | 16 | 0 | 0 / 0 | Chinezul Timișoara | — |
| 1923/24 | 9 | 9 | 28 | 5 | 0 / 0 | Chinezul Timișoara | — |
| 1924/25 | 10 | 10 | 29 | 0 | 0 / 0 | Chinezul Timișoara | — |
| 1925/26 | 11 | 11 | 48 | 3 | 0 / 0 | Chinezul Timișoara | — |
| 1926/27 | 10 | 11 | 64 | 7 | 0 / 0 | Chinezul Timișoara | — |
| 1927/28 | 12 | 12 | 67 | 5 | 0 / 0 | Colțea Brașov | — |
| 1928/29 | 12 | 12 | 53 | 0 | 0 / 0 | Venus București | — |
| 1929/30 | 12 | 11 | 53 | 3 | 0 / 0 | Petrolul Ploiești | — |
| 1930/31 | 5 | 4 | 23 | 0 | 0 / 0 | CSM Reșița | — |
| 1931/32 | 5 | 4 | 20 | 0 | 0 / 0 | Venus București | — |
| 1932/33 | 14 | 86 | 330 | 0 | 4 / 0 | Ripensia Timișoara | — |
| 1933/34 | 16 | 114 | 484 | 0 | 2 / 2 | Venus București | — |
| 1934/35 | 12 | 132 | 546 | 0 | 2 / 0 | Ripensia Timișoara | — |
| 1935/36 | 12 | 132 | 552 | 0 | 2 / 0 | Ripensia Timișoara | — |
| 1936/37 | 12 | 132 | 568 | 0 | 2 / 0 | Venus București | — |
| 1937/38 | 20 | 182 | 703 | 0 | 4 / 0 | Ripensia Timișoara | — |
| 1938/39 | 12 | 132 | 443 | 0 | 2 / 0 | Venus București | — |
| 1939/40 | 12 | 132 | 476 | 0 | 2 / 0 | Venus București | — |
| 1940/41 | 13 | 156 | 618 | 0 | 0 / 2 | Unirea Tricolor București | — |
| 1946/47 | 14 | 182 | 771 | 0 | 1 / 1 | UTA Arad | — |
| 1947/48 | 16 | 240 | 948 | 0 | 1 / 1 | UTA Arad | — |
| 1948/49 | 14 | 182 | 662 | 0 | 2 / 0 | CA Oradea | — |
| 1950 | 12 | 132 | 441 | 0 | 2 / 0 | UTA Arad | — |
| 1951 | 12 | 132 | 394 | 0 | 2 / 0 | FCSB | — |
| 1952 | 12 | 132 | 394 | 0 | 2 / 0 | FCSB | — |
| 1953 | 12 | 121 | 294 | 0 | 2 / 0 | FCSB | — |
| 1954 | 14 | 182 | 477 | 0 | 2 / 0 | UTA Arad | — |
| 1955 | 13 | 156 | 423 | 0 | 2 / 0 | Dinamo București | — |
| 1956 | 13 | 156 | 471 | 0 | 2 / 0 | FCSB | — |
| 1957/58 | 12 | 132 | 406 | 0 | 2 / 0 | Petrolul Ploiești | — |
| 1958/59 | 12 | 132 | 409 | 0 | 2 / 0 | Petrolul Ploiești | — |
| 1959/60 | 12 | 132 | 399 | 0 | 2 / 0 | FCSB | — |
| 1960/61 | 14 | 182 | 613 | 0 | 2 / 0 | FCSB | — |
| 1961/62 | 14 | 182 | 602 | 0 | 2 / 0 | Dinamo București | — |
| 1962/63 | 15 | 196 | 640 | 0 | 2 / 0 | Dinamo București | — |
| 1963/64 | 14 | 182 | 534 | 0 | 2 / 0 | Dinamo București | — |
| 1964/65 | 14 | 182 | 448 | 0 | 2 / 0 | Dinamo București | — |
| 1965/66 | 14 | 182 | 506 | 0 | 2 / 0 | Petrolul Ploiești | — |
| 1966/67 | 14 | 182 | 474 | 0 | 2 / 0 | Rapid București | — |
| 1967/68 | 14 | 182 | 444 | 0 | 2 / 0 | FCSB | — |
| 1968/69 | 16 | 240 | 626 | 0 | 2 / 0 | UTA Arad | — |
| 1969/70 | 16 | 240 | 651 | 0 | 2 / 0 | UTA Arad | — |
| 1970/71 | 16 | 240 | 596 | 0 | 2 / 0 | Dinamo București | — |
| 1971/72 | 16 | 240 | 569 | 0 | 2 / 0 | Argeș Pitești | — |
| 1972/73 | 16 | 240 | 578 | 0 | 2 / 0 | Dinamo București | — |
| 1973/74 | 18 | 306 | 761 | 0 | 2 / 0 | Universitatea Craiova | — |
| 1974/75 | 18 | 306 | 769 | 0 | 2 / 0 | Dinamo București | — |
| 1975/76 | 18 | 306 | 801 | 0 | 2 / 0 | FCSB | — |
| 1976/77 | 18 | 306 | 840 | 0 | 2 / 0 | Dinamo București | — |
| 1977/78 | 18 | 306 | 829 | 0 | 2 / 0 | FCSB | — |
| 1978/79 | 18 | 306 | 757 | 0 | 2 / 0 | Argeș Pitești | — |
| 1979/80 | 18 | 306 | 834 | 0 | 2 / 0 | Universitatea Craiova | — |
| 1980/81 | 18 | 306 | 872 | 0 | 2 / 0 | Universitatea Craiova | — |
| 1981/82 | 18 | 306 | 751 | 0 | 2 / 0 | Dinamo București | — |
| 1982/83 | 18 | 306 | 791 | 0 | 2 / 0 | Dinamo București | — |
| 1983/84 | 18 | 306 | 758 | 0 | 2 / 0 | Dinamo București | — |
| 1984/85 | 18 | 306 | 781 | 0 | 2 / 0 | FCSB | — |
| 1985/86 | 18 | 306 | 872 | 0 | 2 / 0 | FCSB | — |
| 1986/87 | 18 | 306 | 811 | 0 | 2 / 0 | FCSB | — |
| 1987/88 | 18 | 306 | 909 | 0 | 2 / 0 | FCSB | — |
| 1988/89 | 18 | 306 | 981 | 0 | 2 / 0 | FCSB | — |
| 1989/90 | 18 | 305 | 890 | 0 | 2 / 0 | Dinamo București | — |
| 1990/91 | 18 | 306 | 844 | 0 | 1 / 1 | Universitatea Craiova | Corvinul Hunedoara -2 pontos |
| 1991/92 | 18 | 306 | 763 | 0 | 2 / 0 | Dinamo București | — |
| 1992/93 | 18 | 306 | 805 | 0 | 2 / 0 | FCSB | — |
| 1993/94 | 18 | 306 | 746 | 0 | 2 / 0 | FCSB | — |
| 1994/95 | 18 | 306 | 901 | 0 | 2 / 0 | FCSB | — |
| 1995/96 | 18 | 306 | 805 | 0 | 2 / 0 | FCSB | — |
| 1996/97 | 18 | 306 | 871 | 0 | 2 / 0 | FCSB | — |
| 1997/98 | 18 | 306 | 891 | 0 | 2 / 0 | FCSB | — |
| 1998/99 | 18 | 306 | 888 | 0 | 2 / 0 | Rapid București | — |
| 1999/00 | 18 | 306 | 912 | 0 | 2 / 0 | Dinamo București | — |
| 2000/01 | 16 | 240 | 626 | 0 | 2 / 0 | FCSB | — |
| 2001/02 | 16 | 240 | 609 | 0 | 2 / 0 | Dinamo București | Rapid București -1 pontos |
| 2002/03 | 16 | 240 | 627 | 0 | 2 / 0 | Rapid București | — |
| 2003/04 | 16 | 240 | 633 | 0 | 2 / 0 | Dinamo București | — |
| 2004/05 | 16 | 240 | 586 | 0 | 1 / 1 | FCSB | — |
| 2005/06 | 16 | 240 | 553 | 0 | 1 / 1 | FCSB | Sportul Studențesc -1 pontos |
| 2006/07 | 18 | 306 | 706 | 0 | 2 / 0 | Dinamo București | — |
| 2007/08 | 18 | 306 | 725 | 0 | 1 / 1 | CFR Cluj | — |
| 2008/09 | 18 | 306 | 707 | 0 | 2 / 0 | Unirea Urziceni | — |
| 2009/10 | 18 | 306 | 711 | 0 | 2 / 0 | CFR Cluj | — |
| 2010/11 | 18 | 306 | 759 | 0 | 2 / 0 | Oțelul Galați | — |
| 2011/12 | 18 | 306 | 751 | 0 | 2 / 0 | CFR Cluj | — |
| 2012/13 | 18 | 306 | 816 | 0 | 2 / 0 | FCSB | Oțelul Galați -2 pontos |
| 2013/14 | 18 | 306 | 727 | 0 | 2 / 0 | FCSB | — |
| 2014/15 | 18 | 306 | 700 | 0 | 2 / 0 | FCSB | — |
| 2015/16 | 14 | 268 | 659 | 0 | 6 / 0 | Astra Giurgiu | CFR Cluj -10 pontos; Petrolul Ploiești -6 pontos |
| 2016/17 | 14 | 268 | 613 | 0 | 6 / 0 | FCV Farul Constanța | CFR Cluj -6 pontos; Pandurii Târgu Jiu -6 pontos; ACS Poli Timișoara -14 pontos; ASA 2013 Târgu Mureș -9 pontos |
| 2017/18 | 14 | 268 | 623 | 0 | 6 / 0 | CFR Cluj | — |
| 2018/19 | 14 | 268 | 617 | 0 | 6 / 0 | CFR Cluj | — |
| 2019/20 | 14 | 261 | 681 | 0 | 6 / 0 | CFR Cluj | Astra Giurgiu -3 pontos |
| 2020/21 | 16 | 315 | 704 | 0 | 6 / 0 | CFR Cluj | — |
| 2021/22 | 16 | 315 | 731 | 0 | 5 / 1 | CFR Cluj | Gaz Metan Mediaș -22 pontos |
| 2022/23 | 16 | 315 | 751 | 0 | 6 / 0 | FCV Farul Constanța | FC Hermannstadt -9 pontos |
| 2023/24 | 16 | 315 | 819 | 0 | 6 / 0 | FCSB | — |
| 2024/25 | 16 | 315 | 733 | 0 | 6 / 0 | FCSB | — |
| 2025/26 | 16 | 315 | 792 | 0 | 6 / 0 | Universitatea Craiova | — |

## Conferência e ocorrências, temporada a temporada

### 1909/10

- sem ocorrências

### 1910/11

- a tabela da Wikipédia tem números de jogos diferentes entre os clubes (3, 3, 2): o torneio não foi completado ou a fonte está incompleta; ficam os números publicados

### 1911/12

- sem ocorrências

### 1912/13

- a tabela da Wikipédia tem números de jogos diferentes entre os clubes (8, 7, 6, 3, 7, 3): o torneio não foi completado ou a fonte está incompleta; ficam os números publicados

### 1913/14

- a tabela da Wikipédia tem números de jogos diferentes entre os clubes (2, 2, 2, 0): o torneio não foi completado ou a fonte está incompleta; ficam os números publicados

### 1914/15

- sem ocorrências

### 1915/16

- sem ocorrências

### 1919/20

- a RSSSF duvida dos títulos do Venus București de 1919/20 e 1920/21: só torneios com clubes da capital (e de Ploiești), sem os da Transilvânia, e não está claro que o Venus os venceu; o título fica, como na lista da RSSSF e na Wikipédia
- a tabela da Wikipédia tem números de jogos diferentes entre os clubes (6, 5, 4, 3): o torneio não foi completado ou a fonte está incompleta; ficam os números publicados

### 1920/21

- a RSSSF duvida dos títulos do Venus București de 1919/20 e 1920/21: só torneios com clubes da capital (e de Ploiești), sem os da Transilvânia, e não está claro que o Venus os venceu; o título fica, como na lista da RSSSF e na Wikipédia
- campeão diferente na lista de campeões da RSSSF: Venus București (tabela: Unirea Tricolor București)
- a tabela da Wikipédia não traz os gols ("–"): ficam sem gols
- a tabela da Wikipédia tem números de jogos diferentes entre os clubes (9, 6, 5, 10, 8, 8): o torneio não foi completado ou a fonte está incompleta; ficam os números publicados

### 1921/22

- quartas de final: AMTE Arad passou sem jogo (bye)
- 2 fichas da Wikipédia sem o jogo da RSSSF (fase regional ou placar diferente; fora do pacote): Victoria Cluj 0-0 Stăruința Oradea (1922-09-06); Chinezul Timișoara 2-1 Vagonul Arad (1922-09-10)

### 1922/23

- autores da ficha da Wikipédia não batem com o placar: Victoria Cluj 0-2 Chinezul Timișoara

### 1923/24

- sem ocorrências

### 1924/25

- autores da ficha da Wikipédia não batem com o placar: Chinezul Timișoara 5-1 Jiul Petroșani

### 1925/26

- sem ocorrências

### 1926/27

- autores da ficha da Wikipédia não batem com o placar: Chinezul Timișoara 2-2 Colțea Brașov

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

- FC Ploiești 3-0 Gloria Arad: W.O. (as tabelas contam a vitória sem os gols)
- nenhum critério calculado reproduz a ordem oficial (Grupo 2); o mais próximo (media) difere em 4 posições (ex.: ['Unirea Tricolor București', 'Venus București'])

### 1933/34

- Victoria Cluj 3-0 Ripensia Timișoara: W.O. (as tabelas contam a vitória sem os gols)
- tabela (Grupo 2) da Wikipédia x jogos — Petrolul Ploiești tabela [14, 8, 2, 4, 26, 21, 18] jogos [14, 9, 1, 4, 29, 23, 19]
- tabela (Grupo 2) da Wikipédia x jogos — Mureșul Târgu Mureș tabela [14, 1, 2, 11, 15, 53, 4] jogos [14, 1, 1, 12, 17, 56, 3]
- tabela (Grupo 2) da RSSSF x jogos — Petrolul Ploiești tabela [14, 8, 2, 4, 26, 21, 18] jogos [14, 9, 1, 4, 29, 23, 19]
- tabela (Grupo 2) da RSSSF x jogos — Mureșul Târgu Mureș tabela [14, 1, 2, 11, 15, 53, 4] jogos [14, 1, 1, 12, 17, 56, 3]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial (Grupo 2); o mais próximo (media) difere em 2 posições (ex.: ['CA Oradea', 'Petrolul Ploiești'])

### 1934/35

- Rapid București 3-0 Vagonul Arad: W.O. (as tabelas contam a vitória sem os gols)

### 1935/36

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 4 posições (ex.: ['Crișana Oradea', 'Chinezul Timișoara'])

### 1936/37

- Gloria Arad x Chinezul Timișoara: derrota para os dois (nota da matriz da Wikipédia: The match between Gloria Arad and Chinezul Timișoara (on the field 4–2) was approved as lost by both teams, because neither had paid their fees for 1937.)
- Chinezul Timișoara 3-0 Crișana Oradea: W.O. (as tabelas contam a vitória sem os gols)

### 1937/38

- sem ocorrências

### 1938/39

- sem ocorrências

### 1939/40

- CAM Timișoara não está na temporada seguinte, mas não caiu: proibido de disputar 1940/41 por razões políticas, por ser um time operário (Wikipédia; RSSSF: "left 1st division")
- Phoenix Baia Mare não está na temporada seguinte, mas não caiu: não começou 1940/41: com a Segunda Arbitragem de Viena, Baia Mare passou à Hungria (Wikipédia; RSSSF: "left 1st division")
- Vagonul Arad não está na temporada seguinte, mas não caiu: proibido de disputar 1940/41 por razões políticas, por ser um time operário (Wikipédia; RSSSF: "left 1st division")

### 1940/41

- Ripensia Timișoara x FC Ploiești: derrota para os dois (a RSSSF dá o jogo "awarded 0-3 against both teams")
- tabela da Wikipédia x jogos — Ripensia Timișoara tabela [24, 13, 6, 5, 58, 32, 32] jogos [24, 13, 6, 5, 58, 29, 32]
- tabela da Wikipédia x jogos — FC Ploiești tabela [24, 7, 4, 13, 34, 59, 18] jogos [24, 7, 4, 13, 34, 56, 18]
- tabela da RSSSF x jogos — Ripensia Timișoara tabela [24, 13, 6, 5, 58, 32, 32] jogos [24, 13, 6, 5, 58, 29, 32]
- tabela da RSSSF x jogos — FC Ploiești tabela [24, 7, 4, 13, 34, 59, 18] jogos [24, 7, 4, 13, 34, 56, 18]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Sportul Studențesc', 'CSM Reșița'])

### 1946/47

- Petrolul Ploiești x Jiul Petroșani: o ogol dá 1944-04-26 (fora da temporada); fica 1947-04-26, o mesmo dia e mês no ano da temporada (perto dos outros jogos da rodada 20)
- CSM Reșița x Rapid București: no ogol, "ANU" sem placar (1947-04-20); entra 3-0 pela matriz da Wikipédia
- tabela da Wikipédia x jogos — CA Oradea tabela [26, 12, 4, 10, 50, 49, 28] jogos [26, 12, 4, 10, 56, 49, 28] (a tabela da RSSSF fecha com os jogos)
- Carmen București não está na temporada seguinte, mas não caiu: dissolvido em 1947 (RSSSF: "Carmen were dissolved")
- Ferar Cluj não está na temporada seguinte, mas não caiu: passou a se chamar CFR Cluj (RSSSF: "Ferar Cluj becomes CFR Cluj"); a Wikipédia tem um artigo para cada, e o cadastro segue os links

### 1947/48

- FC Ploiești x Universitatea Cluj (1947-10-30): fica Universitatea Cluj 5-2 FC Ploiești (mando da matriz da Wikipédia); o ogol dá FC Ploiești 2-5 Universitatea Cluj
- Universitatea Cluj x FC Ploiești (1948-03-31): fica FC Ploiești 1-1 Universitatea Cluj (mando da matriz da Wikipédia); o ogol dá Universitatea Cluj 1-1 FC Ploiești
- Rapid București x CFR Cluj (1947-11-19): fica CFR Cluj 1-5 Rapid București (mando da matriz da Wikipédia); o ogol dá Rapid București 5-1 CFR Cluj
- CFR Cluj x Rapid București (1948-03-14): fica Rapid București 0-2 CFR Cluj (mando da matriz da Wikipédia); o ogol dá CFR Cluj 2-0 Rapid București
- tabela da RSSSF x jogos — UTA Arad tabela [29, 21, 6, 2, 126, 31, 48] jogos [30, 22, 6, 2, 129, 31, 50] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — CFR Timișoara tabela [29, 20, 3, 6, 81, 43, 43] jogos [30, 21, 3, 6, 84, 43, 45] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Rapid București tabela [28, 20, 2, 6, 87, 36, 42] jogos [30, 20, 2, 8, 87, 42, 42] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Petrolul Ploiești tabela [29, 13, 7, 9, 69, 47, 33] jogos [30, 13, 7, 10, 69, 50, 33] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Universitatea Cluj tabela [29, 13, 6, 10, 55, 50, 32] jogos [30, 14, 6, 10, 58, 50, 34] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Jiul Petroșani tabela [29, 10, 7, 12, 46, 62, 27] jogos [30, 10, 7, 13, 46, 65, 27] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — FC Ploiești tabela [29, 9, 4, 16, 45, 86, 22] jogos [30, 10, 4, 16, 48, 86, 24] (a tabela da Wikipédia fecha com os jogos)
- Maccabi București não está na temporada seguinte, mas não caiu: o Ciocanul deu lugar ao Dinamo București, que entrou em 1948/49 (RSSSF: "Ciocanul becomes Dinamo Bucuresti")

### 1948/49

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['CS Târgu Mureș', 'CFR Timișoara'])

### 1950

- sem ocorrências

### 1951

- Politehnica Timișoara x CFR Timișoara (1951-06-17): fica CFR Timișoara 0-0 Politehnica Timișoara (mando da matriz da Wikipédia); o ogol dá Politehnica Timișoara 0-0 CFR Timișoara
- CFR Timișoara x Politehnica Timișoara (1951-10-28): fica Politehnica Timișoara 0-1 CFR Timișoara (mando da matriz da Wikipédia); o ogol dá CFR Timișoara 1-0 Politehnica Timișoara

### 1952

- Dinamo Brașov x CA Câmpulung Moldovenesc: no ogol, "ANU" sem placar (1952-11-09); entra 0-0 pela matriz da Wikipédia

### 1953

- Dinamo București x Politehnica Timișoara (1953-05-17): fica Politehnica Timișoara 2-4 Dinamo București (mando da matriz da Wikipédia); o ogol dá Dinamo București 4-2 Politehnica Timișoara
- CS Târgu Mureș x CA Câmpulung Moldovenesc (1953-05-17): fica CA Câmpulung Moldovenesc 0-1 CS Târgu Mureș (mando da matriz da Wikipédia); o ogol dá CS Târgu Mureș 1-0 CA Câmpulung Moldovenesc
- placar diferente na matriz da Wikipédia — FCSB x Dinamo Brașov: ogol 0-0, 1-0; Wikipédia 0-0
- CA Câmpulung Moldovenesc não está na temporada seguinte, mas não caiu: dissolvido no verão de 1953, depois do 1º turno (Wikipédia: "CA Câmpulung Moldovenesc was disbanded in the summer of 1953, after the first part of the season")

### 1954

- Rapid București x Dinamo București (1954-05-30): fica Dinamo București 2-2 Rapid București (mando da matriz da Wikipédia); o ogol dá Rapid București 2-2 Dinamo București
- Dinamo București x Rapid București (1954-11-07): fica Rapid București 1-2 Dinamo București (mando da matriz da Wikipédia); o ogol dá Dinamo București 2-1 Rapid București

### 1955

- sem ocorrências

### 1956

- CFR Timișoara x UTA Arad (1956-04-08): fica UTA Arad 1-1 CFR Timișoara (mando da matriz da Wikipédia); o ogol dá CFR Timișoara 1-1 UTA Arad
- UTA Arad x CFR Timișoara (1956-08-30): fica CFR Timișoara 1-3 UTA Arad (mando da matriz da Wikipédia); o ogol dá UTA Arad 3-1 CFR Timișoara

### 1957/58

- placar diferente na matriz da Wikipédia — CS Târgu Mureș x Dinamo București: ogol 0-2; Wikipédia 2-0
- Dinamo Brașov não está na temporada seguinte, mas não caiu: a vaga passou ao Dinamo Bacău em 1958/59 (RSSSF: "Dinamo Cluj becomes Dinamo Bacau")

### 1958/59

- sem ocorrências

### 1959/60

- UTA Arad x Petrolul Ploiești (1959-10-18): fica Petrolul Ploiești 2-0 UTA Arad (mando da matriz da Wikipédia); o ogol dá UTA Arad 0-2 Petrolul Ploiești
- Petrolul Ploiești x UTA Arad (1960-06-26): fica UTA Arad 1-1 Petrolul Ploiești (mando da matriz da Wikipédia); o ogol dá Petrolul Ploiești 1-1 UTA Arad

### 1960/61

- placar diferente na matriz da Wikipédia — FC Brașov x Politehnica Timișoara: ogol 3-0; Wikipédia 3-1

### 1961/62

- o ogol dá dois jogos do mesmo clube no mesmo dia (FC Brașov em 03/12/1961, rodadas 11 e 13); sem outra fonte com as datas (a RSSSF e a Wikipédia não têm; o worldfootball e o romaniansoccer não abriram): ficam as do ogol

### 1962/63

- Minerul Lupeni x CA Oradea (1962-10-21): fica 4-0 pela matriz da Wikipédia; o ogol dá 4-3, que fecha pior com as tabelas
- Viitorul București não está na temporada seguinte, mas não caiu: dissolvido depois do 1º turno (Wikipédia)

### 1963/64

- sem ocorrências

### 1964/65

- sem ocorrências

### 1965/66

- Politehnica Timișoara x FCSB (1965-12-05): fica FCSB 1-1 Politehnica Timișoara (mando da matriz da Wikipédia); o ogol dá Politehnica Timișoara 1-1 FCSB
- FCSB x Politehnica Timișoara (1966-04-17): fica Politehnica Timișoara 0-4 FCSB (mando da matriz da Wikipédia); o ogol dá FCSB 4-0 Politehnica Timișoara

### 1966/67

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Progresul București', 'UTA Arad'])

### 1967/68

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Rapid București', 'Universitatea Cluj'])

### 1968/69

- sem ocorrências

### 1969/70

- Politehnica Iași x Dinamo București (1969-11-30): fica Dinamo București 0-3 Politehnica Iași (mando da matriz da Wikipédia); o ogol dá Politehnica Iași 3-0 Dinamo București
- Dinamo București x Politehnica Iași (1970-07-19): fica Politehnica Iași 1-1 Dinamo București (mando da matriz da Wikipédia); o ogol dá Dinamo București 1-1 Politehnica Iași
- placar diferente na matriz da Wikipédia — Politehnica Iași x Petrolul Ploiești: ogol 3-1; Wikipédia 3-0

### 1970/71

- placar diferente na matriz da Wikipédia — Dinamo București x Argeș Pitești: ogol 1-0; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — FCSB x Politehnica Iași: ogol 3-2; Wikipédia 3-1

### 1971/72

- Politehnica Iași x Universitatea Cluj (1971-08-22): fica Universitatea Cluj 3-3 Politehnica Iași (mando da matriz da Wikipédia); o ogol dá Politehnica Iași 3-3 Universitatea Cluj
- Universitatea Cluj x Politehnica Iași (1972-03-12): fica Politehnica Iași 1-1 Universitatea Cluj (mando da matriz da Wikipédia); o ogol dá Universitatea Cluj 1-1 Politehnica Iași
- placar diferente na matriz da Wikipédia — FCSB x ASA Târgu Mureș: ogol 1-1; Wikipédia 1-0

### 1972/73

- sem ocorrências

### 1973/74

- placar diferente na matriz da Wikipédia — CSM Reșița x ASA Târgu Mureș: ogol 4-1; Wikipédia 4-2
- placar diferente na matriz da Wikipédia — ASA Târgu Mureș x Universitatea Craiova: ogol 3-1; Wikipédia 3-0

### 1974/75

- placar diferente na matriz da Wikipédia — Sportul Studențesc x Universitatea Craiova: ogol 2-0; Wikipédia 1-0
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Olimpia Satu Mare', 'Farul Constanța'])

### 1975/76

- sem ocorrências

### 1976/77

- sem ocorrências

### 1977/78

- sem ocorrências

### 1978/79

- placar diferente na matriz da Wikipédia — Jiul Petroșani x Chimia Râmnicu Vâlcea: ogol 3-0; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Jiul Petroșani x Corvinul Hunedoara: ogol 2-0; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Jiul Petroșani x UTA Arad: ogol 2-0; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Jiul Petroșani x Bihor Oradea: ogol 0-0; Wikipédia 3-0

### 1979/80

- sem ocorrências

### 1980/81

- Dunărea Galați x Politehnica Iași (1980-11-23): fica Politehnica Iași 1-1 Dunărea Galați (mando da matriz da Wikipédia); o ogol dá Dunărea Galați 1-1 Politehnica Iași
- Politehnica Iași x Dunărea Galați (1981-06-17): fica Dunărea Galați 0-5 Politehnica Iași (mando da matriz da Wikipédia); o ogol dá Politehnica Iași 5-0 Dunărea Galați
- placar diferente na matriz da Wikipédia — Sportul Studențesc x Dunărea Galați: ogol 3-0; Wikipédia 3-1

### 1981/82

- o ogol dá dois jogos do mesmo clube no mesmo dia (Politehnica Timișoara em 25/10/1981); sem outra fonte com as datas (a RSSSF e a Wikipédia não têm; o worldfootball e o romaniansoccer não abriram): ficam as do ogol
- Chimia Râmnicu Vâlcea x Jiul Petroșani (1981-09-05): fica Jiul Petroșani 1-1 Chimia Râmnicu Vâlcea (mando da matriz da Wikipédia); o ogol dá Chimia Râmnicu Vâlcea 1-1 Jiul Petroșani
- Jiul Petroșani x Chimia Râmnicu Vâlcea (1982-04-03): fica Chimia Râmnicu Vâlcea 0-0 Jiul Petroșani (mando da matriz da Wikipédia); o ogol dá Jiul Petroșani 0-0 Chimia Râmnicu Vâlcea
- Universitatea Craiova x Corvinul Hunedoara: o ogol dá 1982-11-21 (fora da temporada); fica 1981-11-21, o mesmo dia e mês no ano da temporada (perto dos outros jogos da mesma fase (o ogol não dá a rodada))
- Dinamo București x UTA Arad: o ogol dá 1982-11-21 (fora da temporada); fica 1981-11-21, o mesmo dia e mês no ano da temporada (perto dos outros jogos da mesma fase (o ogol não dá a rodada))

### 1982/83

- sem ocorrências

### 1983/84

- sem ocorrências

### 1984/85

- placar diferente na matriz da Wikipédia — Sportul Studențesc x Gloria Buzău: ogol 3-1; Wikipédia 3-3
- placar diferente na matriz da Wikipédia — Politehnica Iași x FCSB: ogol 1-3; Wikipédia 0-1

### 1985/86

- placar diferente na matriz da Wikipédia — Victoria București x Sportul Studențesc: ogol 2-2; Wikipédia 2-0

### 1986/87

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['FC Brașov', 'Rapid București'])

### 1987/88

- placar diferente na matriz da Wikipédia — ASA Târgu Mureș x FCSB: ogol 2-4; Wikipédia 0-4
- placar diferente na matriz da Wikipédia — Olt Scornicești x FCSB: ogol 2-4; Wikipédia 0-4
- placar diferente na matriz da Wikipédia — FCSB x FCM Bacău: ogol 8-1; Wikipédia 8-0

### 1988/89

- placar diferente na matriz da Wikipédia — ASA Târgu Mureș x Dinamo București: ogol 2-7; Wikipédia 0-7

### 1989/90

- o ogol dá dois jogos do mesmo clube no mesmo dia (Universitatea Craiova em 29/04/1990, rodadas 25 e 28; FCM Bacău em 05/06/1990, rodadas 25 e 34); sem outra fonte com as datas (a RSSSF e a Wikipédia não têm; o worldfootball e o romaniansoccer não abriram): ficam as do ogol
- Victoria București não está na temporada seguinte, mas não caiu: dissolvido depois da Revolução Romena de 1989 (Wikipédia)
- Olt Scornicești não está na temporada seguinte, mas não caiu: dissolvido depois da Revolução Romena de 1989 (Wikipédia)

### 1990/91

- tabela da RSSSF x jogos — Bihor Oradea tabela [34, 7, 8, 19, 40, 75, 18] jogos [34, 7, 8, 19, 40, 75, 22] (a tabela da Wikipédia fecha com os jogos)
- Universitatea Craiova não está na temporada seguinte, mas não caiu: o mesmo time seguiu em 1991/92 como FC Universitatea Craiova; pela identidade combinada (16/12/2026), o cadastro separa o CS Universitatea Craiova (até 1990/91) do FC U Craiova 1948 (de 1991/92 a 2011/12)

### 1991/92

- sem ocorrências

### 1992/93

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Dacia Unirea Brăila', 'Progresul București'])

### 1993/94

- sem ocorrências

### 1994/95

- o ogol dá dois jogos do mesmo clube no mesmo dia (as rodadas 29 e 30 inteiras em 20/05/1995); sem outra fonte com as datas (a RSSSF e a Wikipédia não têm; o worldfootball e o romaniansoccer não abriram): ficam as do ogol

### 1995/96

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['FCM Bacău', 'Gloria Bistrița'])

### 1996/97

- sem ocorrências

### 1997/98

- Universitatea Cluj: o ogol dá os 34 jogos do Universitatea Cluj (o 18º nas tabelas da Wikipédia e da RSSSF) com o nome e o código do CFR Cluj, que estava na 2ª divisão

### 1998/99

- artilheiro por dois clubes na temporada (Gloria Bistrita / Rapid Bucuresti): fica o primeiro, Gloria Bistrita

### 1999/00

- Argeș Pitești x Petrolul Ploiești: o ogol dá 2000-08-01 (fora da temporada); fica 1999-08-01, o mesmo dia e mês no ano da temporada (perto dos outros jogos da rodada 2)
- Oțelul Galați x Ceahlăul Piatra Neamț: o ogol dá 2009-10-26 (fora da temporada); fica 1999-10-26, o mesmo dia e mês no ano da temporada (perto dos outros jogos da rodada 14)

### 2000/01

- Dinamo București x Foresta Fălticeni: a matriz da Wikipédia tem o jogo repetido (4-5, 4-5); fica o do ogol
- placar diferente na matriz da Wikipédia — Dinamo București x Foresta Fălticeni: ogol 4-5; Wikipédia 4-5, 4-5

### 2001/02

- sem ocorrências

### 2002/03

- FC U Craiova 1948 x FC Brașov (2003-05-09): fica 2-1 pela matriz da Wikipédia; o ogol dá 2-0, que fecha pior com as tabelas
- Progresul București x Ceahlăul Piatra Neamț (2003-05-27): fica 1-3 pela matriz da Wikipédia; o ogol dá 1-2, que fecha pior com as tabelas
- Astra Giurgiu não está na temporada seguinte, mas não caiu: fundiu-se com o Petrolul Ploiești, campeão da Divizia B, que vendeu a vaga de acesso ao Oțelul Galați (Wikipédia, 2002/03 e 2003/04)

### 2003/04

- placar diferente na matriz da Wikipédia — Politehnica Timișoara x FCSB: ogol 1-8; Wikipédia 0-8
- hora do ogol que passa da meia-noite no horário de Bucareste (a marca de hora desconhecida do ogol), fica sem hora: 7 jogos

### 2004/05

- Progresul București x Dinamo București (2005-04-24): fica 5-1 pela matriz da Wikipédia; o ogol dá 4-1, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — CFR Cluj x Argeș Pitești: ogol 1-1; Wikipédia 5-1
- placar diferente na matriz da Wikipédia — CFR Cluj x FC U Craiova 1948: ogol 1-1; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — CFR Cluj x Farul Constanța: ogol 0-0; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — CFR Cluj x Gloria Bistrița: ogol 1-2; Wikipédia 3-2
- placar diferente na matriz da Wikipédia — CFR Cluj x Politehnica Iași: ogol 1-1; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — CFR Cluj x Progresul București: ogol 0-1; Wikipédia 4-1
- placar diferente na matriz da Wikipédia — CFR Cluj x Rapid București: ogol 1-1; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — CFR Cluj x Sportul Studențesc: ogol 1-1; Wikipédia 6-1
- placar diferente na matriz da Wikipédia — CFR Cluj x FCSB: ogol 0-2; Wikipédia 3-2
- tabela da Wikipédia x jogos — Oțelul Galați tabela [30, 12, 4, 14, 33, 44, 40] jogos [30, 12, 4, 14, 31, 32, 40] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — CFR Cluj tabela [30, 9, 9, 12, 31, 32, 36] jogos [30, 9, 9, 12, 33, 44, 36] (a tabela da RSSSF fecha com os jogos)
- hora do ogol que passa da meia-noite no horário de Bucareste (a marca de hora desconhecida do ogol), fica sem hora: 102 jogos

### 2005/06

- CFR Cluj x Farul Constanța (2006-06-07): fica 3-0 pela matriz da Wikipédia; o ogol dá 2-1, que fecha pior com as tabelas
- tabela da RSSSF x jogos — Sportul Studențesc tabela [30, 17, 5, 8, 54, 35, 56] jogos [30, 17, 5, 8, 54, 35, 55] (a tabela da Wikipédia fecha com os jogos)
- Sportul Studențesc não está na temporada seguinte, mas não caiu: impedido de jogar 2006/07 por não cumprir os requisitos da licença, 4º colocado; o Pandurii, 15º, ficou na Liga I (Wikipédia: "was denied the right to participate ... because it failed to meet the licensing requirements")
- rebaixados (FCM Bacău) diferentes da marca da Wikipédia (FCM Bacău, Sportul Studențesc)
- hora do ogol que passa da meia-noite no horário de Bucareste (a marca de hora desconhecida do ogol), fica sem hora: 11 jogos

### 2006/07

- Gloria Bistrița x Argeș Pitești (2006-09-29): fica 3-1 pela matriz da Wikipédia; o ogol dá 2-1, que fecha pior com as tabelas
- Argeș Pitești x Gloria Bistrița (2007-04-21): fica 2-0 pela matriz da Wikipédia; o ogol dá 0-0, que fecha pior com as tabelas
- Pandurii Târgu Jiu x Farul Constanța (2007-04-22): fica 1-0 pela matriz da Wikipédia; o ogol dá 0-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Jiul Petroșani x Progresul București: ogol 2-0; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Jiul Petroșani x Oțelul Galați: ogol 1-2; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Pandurii Târgu Jiu x Gloria Bistrița: ogol 1-0; Wikipédia 2-0

### 2007/08

- Oțelul Galați x FC Vaslui (2008-03-16): fica 0-3 pela matriz da Wikipédia; o ogol dá 1-1, que fecha pior com as tabelas
- tabela da RSSSF x jogos — FCSB tabela [34, 23, 6, 5, 51, 19, 68] jogos [34, 23, 6, 5, 51, 19, 75] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Universitatea Cluj tabela [34, 4, 11, 19, 32, 58, 17] jogos [34, 4, 11, 19, 32, 58, 23] (a tabela da Wikipédia fecha com os jogos)
- hora do ogol que passa da meia-noite no horário de Bucareste (a marca de hora desconhecida do ogol), fica sem hora: 11 jogos

### 2008/09

- sem ocorrências

### 2009/10

- Rapid București x Politehnica Timișoara (2010-03-05): WO no ogol; fica 0-3 pela matriz da Wikipédia
- Internațional Curtea de Argeș não está na temporada seguinte, mas não caiu: licença negada para 2010/11, 12º colocado; o Pandurii, o melhor dos rebaixados, ficou (Wikipédia: "Internațional were denied a licence for the 2010–11 season")
- rebaixados (Ceahlăul Piatra Neamț, Politehnica Iași, Unirea Alba Iulia) diferentes da marca da Wikipédia (Ceahlăul Piatra Neamț, Internațional Curtea de Argeș, Politehnica Iași, Unirea Alba Iulia)

### 2010/11

- placar diferente na matriz da Wikipédia — FC U Craiova 1948 x Gaz Metan Mediaș: ogol 1-2; Wikipédia 2-1
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['ASA 2013 Târgu Mureș', 'Astra Giurgiu'])
- Politehnica Timișoara não está na temporada seguinte, mas não caiu: licença negada para 2011/12 pelas dívidas, 2º colocado (Wikipédia: "Timișoara and Gloria Bistrița were denied a licence for the 2011–12 season because of accumulated debt")
- Gloria Bistrița não está na temporada seguinte, mas não caiu: licença negada para 2011/12 pelas dívidas, 14º colocado, fora da zona (Wikipédia: "Timișoara and Gloria Bistrița were denied a licence for the 2011–12 season because of accumulated debt")
- rebaixados (FC U Craiova 1948, Unirea Urziceni, Victoria Brănești) diferentes da marca da Wikipédia (FC U Craiova 1948, Gloria Bistrița, Politehnica Timișoara, Unirea Urziceni, Victoria Brănești)
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: Gloria Bistrița x Pandurii Târgu Jiu (2010-08-13, 17:00 no ogol)

### 2011/12

- hora do ogol que passa da meia-noite no horário de Bucareste (a marca de hora desconhecida do ogol), fica sem hora: Universitatea Cluj x Petrolul Ploiești (2011-08-20, 18:30 no ogol)

### 2012/13

- jogo do ogol fora do pacote: Rapid București 2-1 Concordia Chiajna de 13/07/2013, que o ogol põe na liga de 2012/13 (fase "POff", com prorrogação): não está na Wikipédia nem na RSSSF, e as tabelas contam 34 jogos de cada clube
- football-data — Rapid București x Concordia Chiajna (2013-07-13): ogol 0-0, football-data 1-1
- Rapid București não está na temporada seguinte, mas não caiu: licença negada para 2013/14, 8º colocado; o Concordia Chiajna, 15º, ficou (Wikipédia: "Rapid did not obtain a licence for the 2013–14 season, therefore Concordia Chiajna were spared from relegation")
- rebaixados (Gloria Bistrița, Politehnica Iași (2010), Turnu Severin) diferentes da marca da Wikipédia (Gloria Bistrița, Politehnica Iași (2010), Rapid București, Turnu Severin)
- 5 jogos com a hora do football-data diferente da do ogol (fica a do football-data, PE-57): Astra Giurgiu x Dinamo București (2012-09-02: football-data 17:00, ogol 18:00; fica 17:00); CFR Cluj x Petrolul Ploiești (2012-09-02: football-data 20:50, ogol 22:00; fica 20:50); FCSB x Oțelul Galați (2012-09-02: football-data 18:55, ogol 20:00; fica 18:55); FCSB x Astra Giurgiu (2012-12-10: football-data 20:30, ogol 19:00; fica 20:30); Politehnica Iași (2010) x FC Vaslui (2013-05-30: football-data 18:00, ogol 20:30; fica 18:00)

### 2013/14

- placar diferente na matriz da Wikipédia — Petrolul Ploiești x Concordia Chiajna: ogol 2-0; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Petrolul Ploiești x Corona Brașov: ogol 3-0; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — FC Vaslui x Concordia Chiajna: ogol 0-0; Wikipédia 1-0
- FC Vaslui não está na temporada seguinte, mas não caiu: licença negada para 2014/15 por razões financeiras, 6º colocado (Wikipédia: "Vaslui did not receive a license for financial reasons")
- rebaixados (ACS Poli Timișoara, Corona Brașov, Săgeata Năvodari) diferentes da marca da Wikipédia (ACS Poli Timișoara, Corona Brașov, FC Vaslui, Săgeata Năvodari)
- 19 jogos com a hora do football-data diferente da do ogol (fica a do football-data, PE-57): Ceahlăul Piatra Neamț x Pandurii Târgu Jiu (2013-08-11: football-data 19:00, ogol 17:00; fica 19:00); CFR Cluj x Pandurii Târgu Jiu (2013-09-22: football-data 19:30, ogol 20:30; fica 19:30); Concordia Chiajna x Astra Giurgiu (2013-10-05: football-data 17:00, ogol 19:00; fica 17:00); Corona Brașov x FC Vaslui (2013-10-18: football-data 19:45, ogol 20:30; fica 19:45); Concordia Chiajna x FC Vaslui (2013-12-13: football-data 17:30, ogol 18:30; fica 17:30); e mais 14

### 2014/15

- rebaixados (Ceahlăul Piatra Neamț, FC Brașov, Gaz Metan Mediaș, Oțelul Galați, Rapid București, Universitatea Cluj) diferentes da marca da Wikipédia (Gaz Metan Mediaș)
- 15 jogos com a hora do football-data diferente da do ogol (fica a do football-data, PE-57): Politehnica Iași (2010) x Concordia Chiajna (2014-09-26: football-data 21:00, ogol 18:30; fica 21:00); Pandurii Târgu Jiu x Oțelul Galați (2014-09-29: football-data 18:30, ogol 21:00; fica 18:30); Pandurii Târgu Jiu x Concordia Chiajna (2014-11-04: football-data 17:00, ogol 18:30; fica 17:00); Rapid București x Politehnica Iași (2010) (2014-11-04: football-data 15:00, ogol 21:00; fica 15:00); Concordia Chiajna x FCSB (2014-11-09: football-data 20:00, ogol 20:30; fica 20:00); e mais 10

### 2015/16

- 7 jogos com a hora do football-data diferente da do ogol (fica a do football-data, PE-57): Universitatea Craiova x Astra Giurgiu (2015-07-26: football-data 18:30, ogol 18:25; fica 18:30); Universitatea Craiova x FCSB (2015-08-23: football-data 18:00, ogol 18:30; fica 18:00); FCV Farul Constanța x Petrolul Ploiești (2015-09-26: football-data 20:00, ogol 21:00; fica 20:00); Universitatea Craiova x Pandurii Târgu Jiu (2015-09-26: football-data 17:00, ogol 17:30; fica 17:00); Concordia Chiajna x Dinamo București (2015-09-28: football-data 21:00, ogol 22:00; fica 21:00); e mais 2

### 2016/17

- ASA 2013 Târgu Mureș x Pandurii Târgu Jiu (2016-12-18): SUSP no ogol; fica 3-0 pela matriz da Wikipédia
- 5 jogos com a hora do football-data diferente da do ogol (fica a do football-data, PE-57): ASA 2013 Târgu Mureș x Gaz Metan Mediaș (2016-10-30: football-data 18:00, ogol 19:00; fica 18:00); Politehnica Iași (2010) x FCSB (2016-10-30: football-data 20:30, ogol 21:30; fica 20:30); FC Botoșani x ACS Poli Timișoara (2016-10-31: football-data 20:30, ogol 21:30; fica 20:30); FCV Farul Constanța x FC Voluntari (2016-10-31: football-data 18:00, ogol 19:00; fica 18:00); FC Voluntari x ASA 2013 Târgu Mureș (2017-04-08: football-data 14:30, ogol 14:40; fica 14:30)

### 2017/18

- 3 jogos com a hora do football-data diferente da do ogol (fica a do football-data, PE-57): CFR Cluj x Gaz Metan Mediaș (2017-10-29: football-data 18:00, ogol 19:00; fica 18:00); Dinamo București x FCV Farul Constanța (2017-10-30: football-data 20:45, ogol 21:45; fica 20:45); Sepsi OSK x FC Botoșani (2017-10-30: football-data 18:00, ogol 19:00; fica 18:00)
- artilheiro por dois clubes na temporada (Viitorul/CFR Cluj): fica o primeiro, Viitorul

### 2018/19

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Politehnica Iași (2010)', 'FC Voluntari'])
- 16 jogos com a hora do football-data diferente da do ogol (fica a do football-data, PE-57): Dinamo București x FCV Farul Constanța (2018-08-13: football-data 21:00, ogol 21:05; fica 21:00); Gaz Metan Mediaș x Universitatea Craiova (2018-09-15: football-data 21:00, ogol 21:05; fica 21:00); Dunărea Călărași x Gaz Metan Mediaș (2018-10-28: football-data 14:00, ogol 15:00; fica 14:00); Sepsi OSK x CFR Cluj (2018-10-28: football-data 21:00, ogol 22:00; fica 21:00); Concordia Chiajna x Dinamo București (2018-10-29: football-data 21:00, ogol 22:00; fica 21:00); e mais 11

### 2019/20

- 8 jogos com a hora do football-data diferente da do ogol (fica a do football-data, PE-57): FCSB x FCV Farul Constanța (2019-09-01: football-data 21:00, ogol 21:05; fica 21:00); Academica Clinceni x Astra Giurgiu (2019-09-13: football-data 17:30, ogol 18:00; fica 17:30); Academica Clinceni x Universitatea Craiova (2019-10-27: football-data 15:00, ogol 16:00; fica 15:00); Dinamo București x FCV Farul Constanța (2019-10-27: football-data 20:30, ogol 21:30; fica 20:30); Sepsi OSK x Gaz Metan Mediaș (2019-11-10: football-data 16:00, ogol 16:05; fica 16:00); e mais 3

### 2020/21

- Politehnica Iași (2010) x FCV Farul Constanța (2020-11-01): fica 0-3 pela matriz da Wikipédia (igual ao football-data); o ogol dá 1-1, que fecha pior com as tabelas
- football-data — Chindia Târgoviște x FCV Farul Constanța (2021-05-27): ogol 1-1, 0-2, football-data 2-3
- football-data — Sepsi OSK x FCV Farul Constanța (2021-05-30): ogol 1-1, football-data 1-0
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 2 posições (ex.: ['UTA Arad', 'FCV Farul Constanța'])
- 8 jogos com a hora do football-data diferente da do ogol (fica a do football-data, PE-57): Argeș Pitești x FC Botoșani (2020-08-21: football-data 18:15, ogol 17:15; fica 18:15); Astra Giurgiu x FCSB (2020-08-22: football-data 21:00, ogol 20:00; fica 21:00); FCV Farul Constanța x UTA Arad (2020-08-22: football-data 15:30, ogol 14:30; fica 15:30); Sepsi OSK x Universitatea Craiova (2020-08-22: football-data 18:00, ogol 17:00; fica 18:00); Academica Clinceni x CFR Cluj (2020-08-23: football-data 18:00, ogol 17:00; fica 18:00); e mais 3

### 2021/22

- CS Mioveni x Chindia Târgoviște: data corrigida para 2022-03-21 (o ogol dá 01/04/2023 (o jogo do play-out de 2022/23); data do football-data)
- 1 jogos do play-off pela vaga europeia (entre o play-off e o play-out, depois da liga), fora do pacote: Universitatea Craiova x FC Botoșani (2022-05-27)
- football-data — Universitatea Craiova x FC Botoșani (2022-05-27): ogol 1-2, football-data 2-0
- tabela da RSSSF x jogos — Academica Clinceni tabela [9, 0, 0, 9, 4, 32, -19] jogos [9, 0, 0, 9, 4, 32, -43] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Gaz Metan Mediaș tabela [9, 1, 0, 8, 6, 31, -38] jogos [9, 1, 0, 8, 6, 31, -46] (a tabela da Wikipédia fecha com os jogos)
- Academica Clinceni não está na temporada seguinte, mas não caiu: desistiu da liga (Wikipédia: "clubs withdrew from the league")
- Gaz Metan Mediaș não está na temporada seguinte, mas não caiu: desistiu da liga (Wikipédia: "clubs withdrew from the league")
- hora do ogol que passa da meia-noite no horário de Bucareste (a marca de hora desconhecida do ogol), fica sem hora: Rapid București x FCSB (2021-08-15, 21:00 no ogol); Universitatea Craiova x UTA Arad (2021-12-15, 21:00 no ogol); FCSB x FC U Craiova 1948 (2022-02-05, 21:00 no ogol); Universitatea Craiova x CFR Cluj (2022-02-05, 21:00 no ogol); CS Mioveni x Chindia Târgoviște (2022-03-21, 21:00 no ogol)

### 2022/23

- 1 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: FC U Craiova 1948 x FC Voluntari (2023-05-26)
- football-data — FC U Craiova 1948 x FC Voluntari (2023-05-26): ogol 2-1, 3-3, football-data 4-3
- football-data — CFR Cluj x FC U Craiova 1948 (2023-06-01): ogol 3-1, football-data 1-0
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 4 posições (ex.: ['Petrolul Ploiești', 'FC Voluntari'])

### 2023/24

- 2 jogos do play-off pela vaga europeia (entre o play-off e o play-out, depois da liga), fora do pacote: Oțelul Galați x Universitatea Cluj (2024-05-19); Universitatea Craiova x Universitatea Cluj (2024-05-26)
- placar diferente na matriz da Wikipédia — Dinamo București x FC U Craiova 1948: ogol 0-1; Wikipédia 1-1
- football-data — Oțelul Galați x Universitatea Cluj (2024-05-19): ogol 1-1, 1-0, football-data 0-2
- football-data — Universitatea Craiova x Universitatea Cluj (2024-05-26): ogol 2-2, football-data 2-1
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Dinamo București', 'FC Botoșani'])
- 1 jogo com a hora do football-data diferente da do ogol (fica a do football-data, PE-57): Oțelul Galați x Sepsi OSK (2023-12-12: football-data 20:45, ogol 17:00; fica 20:45)

### 2024/25

- placar diferente na matriz da Wikipédia — UTA Arad x Politehnica Iași (2010): ogol 0-0; Wikipédia 0-0, 0-4
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['Petrolul Ploiești', 'UTA Arad'])
- hora do ogol que passa da meia-noite no horário de Bucareste (a marca de hora desconhecida do ogol), fica sem hora: Oțelul Galați x Unirea Slobozia (2025-04-18, 19:00 no ogol)
- 1 jogo com a hora do football-data diferente da do ogol (fica a do football-data, PE-57): Universitatea Cluj x CFR Cluj (2024-12-09: football-data 20:30, ogol 22:00; fica 20:30)

### 2025/26

- 2 jogos do play-off pela vaga europeia (entre o play-off e o play-out, depois da liga), fora do pacote: FCSB x FC Botoșani (2026-05-24); Dinamo București x FCSB (2026-05-29)
- placar diferente na matriz da Wikipédia — CFR Cluj x Universitatea Cluj: ogol 1-0, 3-2; Wikipédia 2-3, 1-0
- placar diferente na matriz da Wikipédia — FCSB x CFR Cluj: ogol 1-4; Wikipédia 4-1
- football-data — FCSB x FC Botoșani (2026-05-24): ogol 2-1, football-data 3-3
- football-data — Dinamo București x FCSB (2026-05-29): ogol 4-3, football-data 1-1
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 4 posições (ex.: ['FC Botoșani', 'Csíkszereda Miercurea Ciuc'])

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_rou.py` (identidade 1, Guilherme, 16/12/2026), pelo alvo do link da Wikipédia e pela lista de campeões dela: FCSB = ASA, CSCA, CCA, Steaua e FCSB; Universitatea Craiova (CS U Craiova) até 1990/91 e desde 2013/14, FC U Craiova 1948 de 1991/92 a 2011/12 e desde 2021/22; Farul Constanța (o antigo, até 2008/09) e FCV Farul Constanța (o Viitorul, desde 2012/13); Petrolul com o Juventus București; Prahova com o United Ploiești; Jiul com o UCAS Petroșani; Progresul com o Național; o Dinamo Orașul Stalin = Dinamo Brașov.
- Nas fontes sem link (ogol, RSSSF, football-data), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`), com a regra da temporada para os clubes que dividem um código ou um nome (Craiova, Farul, Târgu Mureș, Iași).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`; os nomes da época, nas entradas `epoca:`.

## O que não deu para coletar

- **Jogos de 1909/10 a 1920/21:** só a tabela final (a RSSSF tem resultados soltos de alguns torneios).
- **Datas de 1932/33 a 1940/41 e de 1954:** o ogol não tem os jogos; a Wikipédia e a RSSSF só têm a matriz.
- **Autores dos gols e cartões:** sem a ESPN; só os das fichas da Wikipédia no mata-mata.
