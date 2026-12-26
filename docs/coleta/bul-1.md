# Campeonato Búlgaro — coleta de dados

Gerado por `python coleta/bul-1/importar.py`. Pacote em `data/coleta/bul-1/pacote/`.

**Edições:** 100: os 100 títulos da RSSSF, de 1924/25 a 2025/26. O mata-mata entre os campeões regionais (Campeonato Estatal e Campeonato da República: 1924/25 a 1936/37 e 1940/41 a 1947/48), a Divisão Nacional (1937/38 a 1939/40) e a A Group (desde 1948/49; A PFG, depois Primeira Liga), com os campeonatos de ano civil de 1950 a 1958. Ficam de fora 1923/24 e 1943/44 (não terminaram), 1926/27 (não houve), 1949/50 (abandonado), as barragens com a 2ª divisão e 2026/27.

**Total:** 17773 jogos (6215 com data, 5159 com a hora local), 47723 gols, 137 clubes. Sem a ESPN e sem o football-data (não têm a liga búlgara): sem autores dos gols nem cartões (só os das fichas das finais do mata-mata, na Wikipédia).

**W.O. pela nota (item 4 do parecer de 26/12/2026, fora_de_campo.py):** 38 jogos cuja nota (da matriz da Wikipédia ou da RSSSF) diz que o resultado foi dado fora de campo ganham a marca "awd", com "W.O.: vitória dada ao ..." na observação (o placar fica o da matriz, que as tabelas contam): 1953 8, 1968/69 15, 1969/70 12, 1997/98 3.

**Fontes:**
- RSSSF: a página única bulghist.html (o mata-mata, com os jogos, e as tabelas até 1992), a página de cada temporada (tablesb/bulgYY.html: as datas do mata-mata até 1936/37 e as tabelas desde 1992/93), a lista de campeões (bulgchamp.html) e a de artilheiros (bulgtops.html, desde 1948/49);
- ogol (zerozero, "liga-bulgara"): base dos jogos desde 1999/00, com data, hora (no horário de Brasília; no pacote, a hora local da Bulgária) e rodada (as edições de antes vêm vazias); calendários em `data/cache/ogol-bul-1/`;
- Wikipédia (en): os confrontos do mata-mata (os clubes pelos links) e as fichas das finais (data, mando, estádio, árbitro, gols); a matriz de resultados (base dos jogos de 1937/38 a 1998/99, sem datas; depois, conferência jogo a jogo) e as tabelas (ordem oficial, punições, notas).

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (fusão, desistência, dissolução e exclusão viram "não caiu"). Pontos: 2 por vitória até 1992/93, 3 desde 1993/94; de 1984/85 a 1986/87 o 0-0 não deu ponto (aqui, empate sem ponto).

**Formatos:** o mata-mata em jogo único (empate: prorrogação e novo jogo), com ida e volta em parte das fases desde 1940/41; a liga em pontos corridos (dois turnos; em alguns anos, fase regular e grupos finais). No mata-mata, a classificação põe o campeão em 1º, o vice em 2º e depois a fase alcançada e a campanha.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 77 tabelas, confronto direto em 28, número de vitórias em 1).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1924/25 | 6 | 5 | 18 | 2 | 0 / 0 | Vladislav Varna | — |
| 1925/26 | 11 | 11 | 60 | 2 | 0 / 0 | Vladislav Varna | — |
| 1927/28 | 5 | 4 | 18 | 0 | 0 / 0 | Slavia Sofia | — |
| 1928/29 | 10 | 9 | 29 | 0 | 0 / 0 | Botev Plovdiv | — |
| 1929/30 | 9 | 8 | 46 | 5 | 0 / 0 | Slavia Sofia | — |
| 1930/31 | 12 | 11 | 48 | 0 | 0 / 0 | AS 23 Sofia | — |
| 1931/32 | 13 | 12 | 51 | 3 | 0 / 0 | Spartak Varna | — |
| 1932/33 | 13 | 14 | 53 | 4 | 0 / 0 | Levski Sofia | — |
| 1933/34 | 14 | 16 | 83 | 6 | 0 / 0 | Vladislav Varna | — |
| 1934/35 | 13 | 14 | 56 | 0 | 0 / 0 | Sportklub Sofia | — |
| 1935/36 | 12 | 11 | 39 | 2 | 0 / 0 | Slavia Sofia | — |
| 1936/37 | 14 | 16 | 54 | 5 | 0 / 0 | Levski Sofia | — |
| 1937/38 | 10 | 90 | 295 | 0 | 1 / 1 | Ticha Varna | — |
| 1938/39 | 10 | 90 | 270 | 0 | 1 / 1 | Slavia Sofia | — |
| 1939/40 | 10 | 90 | 254 | 0 | 2 / 0 | Lokomotiv Sofia | — |
| 1940/41 | 11 | 23 | 61 | 3 | 0 / 0 | Slavia Sofia | — |
| 1941/42 | 22 | 27 | 96 | 3 | 0 / 0 | Levski Sofia | — |
| 1942/43 | 26 | 50 | 176 | 2 | 0 / 0 | Slavia Sofia | — |
| 1944/45 | 24 | 26 | 82 | 6 | 0 / 0 | Lokomotiv Sofia | — |
| 1945/46 | 16 | 20 | 69 | 2 | 0 / 0 | Levski Sofia | — |
| 1946/47 | 15 | 19 | 55 | 3 | 0 / 0 | Levski Sofia | — |
| 1947/48 | 16 | 30 | 105 | 7 | 0 / 0 | CSKA Sofia | — |
| 1948/49 | 10 | 90 | 239 | 0 | 2 / 0 | Levski Sofia | — |
| 1950 | 10 | 90 | 249 | 0 | 2 / 0 | Levski Sofia | — |
| 1951 | 12 | 132 | 369 | 0 | 0 / 2 | CSKA Sofia | — |
| 1952 | 12 | 132 | 292 | 0 | 2 / 0 | CSKA Sofia | — |
| 1953 | 16 | 210 | 484 | 0 | 2 / 0 | Levski Sofia | — |
| 1954 | 14 | 182 | 480 | 0 | 0 / 2 | CSKA Sofia | — |
| 1955 | 14 | 182 | 381 | 0 | 0 / 2 | CSKA Sofia | — |
| 1956 | 12 | 132 | 330 | 0 | 1 / 1 | CSKA Sofia | — |
| 1957 | 12 | 132 | 367 | 0 | 2 / 0 | CSKA Sofia | — |
| 1958 | 12 | 66 | 192 | 0 | 2 / 0 | CSKA Sofia | — |
| 1958/59 | 12 | 132 | 319 | 0 | 0 / 2 | CSKA Sofia | — |
| 1959/60 | 12 | 132 | 338 | 0 | 0 / 2 | CSKA Sofia | — |
| 1960/61 | 14 | 182 | 521 | 0 | 0 / 2 | CSKA Sofia | — |
| 1961/62 | 14 | 182 | 519 | 0 | 2 / 0 | CSKA Sofia | — |
| 1962/63 | 16 | 240 | 630 | 0 | 0 / 2 | Spartak Plovdiv | — |
| 1963/64 | 16 | 240 | 611 | 0 | 0 / 2 | Lokomotiv Sofia | — |
| 1964/65 | 16 | 240 | 615 | 0 | 2 / 0 | Levski Sofia | — |
| 1965/66 | 16 | 240 | 611 | 0 | 2 / 0 | CSKA Sofia | — |
| 1966/67 | 16 | 240 | 562 | 0 | 2 / 0 | Botev Plovdiv | — |
| 1967/68 | 16 | 240 | 760 | 0 | 2 / 0 | Levski Sofia | — |
| 1968/69 | 16 | 240 | 715 | 0 | 0 / 1 | CSKA Sofia | — |
| 1969/70 | 16 | 240 | 647 | 0 | 2 / 0 | Levski Sofia | — |
| 1970/71 | 16 | 240 | 692 | 0 | 2 / 0 | CSKA Sofia | — |
| 1971/72 | 18 | 306 | 868 | 0 | 2 / 0 | CSKA Sofia | Chernomorets Burgas -2 pontos; Yantra Gabrovo -6 pontos |
| 1972/73 | 18 | 306 | 848 | 0 | 2 / 0 | CSKA Sofia | — |
| 1973/74 | 16 | 240 | 632 | 0 | 2 / 0 | Levski Sofia | — |
| 1974/75 | 16 | 240 | 675 | 0 | 2 / 0 | CSKA Sofia | — |
| 1975/76 | 16 | 240 | 578 | 0 | 2 / 0 | CSKA Sofia | — |
| 1976/77 | 16 | 240 | 609 | 0 | 2 / 0 | Levski Sofia | — |
| 1977/78 | 16 | 240 | 623 | 0 | 2 / 0 | Lokomotiv Sofia | — |
| 1978/79 | 16 | 240 | 626 | 0 | 2 / 0 | Levski Sofia | — |
| 1979/80 | 16 | 240 | 632 | 0 | 2 / 0 | CSKA Sofia | — |
| 1980/81 | 16 | 240 | 657 | 0 | 2 / 0 | CSKA Sofia | — |
| 1981/82 | 16 | 240 | 647 | 0 | 2 / 0 | CSKA Sofia | — |
| 1982/83 | 16 | 240 | 640 | 0 | 2 / 0 | CSKA Sofia | Botev Vratsa -2 pontos |
| 1983/84 | 16 | 240 | 683 | 0 | 0 / 2 | Levski Sofia | — |
| 1984/85 | 16 | 240 | 744 | 0 | 2 / 0 | Levski Sofia | — |
| 1985/86 | 16 | 240 | 770 | 0 | 2 / 0 | Beroe Stara Zagora | — |
| 1986/87 | 16 | 240 | 786 | 0 | 2 / 0 | CSKA Sofia | — |
| 1987/88 | 16 | 240 | 695 | 0 | 2 / 0 | Levski Sofia | — |
| 1988/89 | 16 | 240 | 642 | 0 | 2 / 0 | CSKA Sofia | — |
| 1989/90 | 16 | 240 | 661 | 0 | 0 / 2 | CSKA Sofia | — |
| 1990/91 | 16 | 240 | 647 | 0 | 2 / 0 | Etar Veliko Tarnovo | — |
| 1991/92 | 16 | 240 | 553 | 0 | 2 / 0 | CSKA Sofia | — |
| 1992/93 | 16 | 240 | 667 | 0 | 1 / 1 | Levski Sofia | — |
| 1993/94 | 16 | 210 | 584 | 0 | 2 / 0 | Levski Sofia | — |
| 1994/95 | 16 | 240 | 689 | 0 | 2 / 0 | Levski Sofia | — |
| 1995/96 | 16 | 240 | 592 | 0 | 1 / 1 | Slavia Sofia | — |
| 1996/97 | 16 | 240 | 705 | 0 | 2 / 0 | CSKA Sofia | — |
| 1997/98 | 16 | 240 | 697 | 0 | 0 / 2 | Litex Lovech | — |
| 1998/99 | 16 | 240 | 720 | 0 | 0 / 2 | Litex Lovech | Litex Lovech -3 pontos; Levski Sofia -3 pontos; Velbazhd Kyustendil -1 pontos; CSKA Sofia -1 pontos |
| 1999/00 | 16 | 240 | 663 | 0 | 2 / 0 | Levski Sofia | — |
| 2000/01 | 14 | 182 | 552 | 0 | 1 / 1 | Levski Sofia | — |
| 2001/02 | 14 | 268 | 681 | 0 | 6 / 0 | Levski Sofia | Levski Sofia -32 pontos; Litex Lovech -27 pontos; CSKA Sofia -26 pontos; Lokomotiv Plovdiv -26 pontos; Slavia Sofia -18 pontos; Naftex Burgas -21 pontos; Marek Dupnitsa -12 pontos; Lokomotiv Sofia -14 pontos; Spartak Varna -13 pontos; Chernomorets Burgas -13 pontos; Cherno More Varna -12 pontos; Spartak Pleven -16 pontos; Belasitsa Petrich -11 pontos; Beroe Stara Zagora -7 pontos |
| 2002/03 | 14 | 182 | 543 | 0 | 2 / 0 | CSKA Sofia | Lokomotiv Plovdiv -3 pontos |
| 2003/04 | 16 | 240 | 686 | 0 | 2 / 0 | Lokomotiv Plovdiv | — |
| 2004/05 | 16 | 240 | 638 | 0 | 2 / 0 | CSKA Sofia | Lokomotiv Sofia -3 pontos |
| 2005/06 | 16 | 210 | 556 | 0 | 2 / 0 | Levski Sofia | — |
| 2006/07 | 16 | 240 | 696 | 0 | 1 / 1 | Levski Sofia | Chernomorets Burgas Sofia -3 pontos |
| 2007/08 | 16 | 240 | 555 | 0 | 2 / 0 | CSKA Sofia | — |
| 2008/09 | 16 | 240 | 619 | 0 | 2 / 0 | Levski Sofia | — |
| 2009/10 | 16 | 240 | 594 | 0 | 1 / 1 | Litex Lovech | Botev Plovdiv -6 pontos |
| 2010/11 | 16 | 240 | 577 | 0 | 2 / 0 | Litex Lovech | — |
| 2011/12 | 16 | 240 | 643 | 0 | 2 / 0 | Ludogorets Razgrad | — |
| 2012/13 | 16 | 240 | 600 | 0 | 0 / 1 | Ludogorets Razgrad | — |
| 2013/14 | 14 | 224 | 592 | 0 | 4 / 0 | Ludogorets Razgrad | — |
| 2014/15 | 12 | 192 | 488 | 0 | 6 / 0 | Ludogorets Razgrad | — |
| 2015/16 | 9 | 144 | 317 | 0 | 2 / 0 | Ludogorets Razgrad | — |
| 2016/17 | 14 | 229 | 583 | 0 | 6 / 0 | Ludogorets Razgrad | — |
| 2017/18 | 14 | 224 | 571 | 0 | 6 / 0 | Ludogorets Razgrad | — |
| 2018/19 | 14 | 228 | 557 | 0 | 6 / 0 | Ludogorets Razgrad | — |
| 2019/20 | 14 | 203 | 516 | 0 | 6 / 0 | Ludogorets Razgrad | — |
| 2020/21 | 14 | 222 | 545 | 0 | 6 / 0 | Ludogorets Razgrad | — |
| 2021/22 | 14 | 222 | 557 | 0 | 6 / 0 | Ludogorets Razgrad | — |
| 2022/23 | 16 | 280 | 655 | 0 | 6 / 0 | Ludogorets Razgrad | — |
| 2023/24 | 16 | 280 | 670 | 0 | 6 / 0 | Ludogorets Razgrad | — |
| 2024/25 | 16 | 264 | 651 | 0 | 6 / 0 | Ludogorets Razgrad | — |
| 2025/26 | 16 | 265 | 607 | 0 | 6 / 0 | Levski Sofia | — |

## Conferência e ocorrências, temporada a temporada

### 1924/25

- quartas de final: Levski (Sofia) passou sem jogo (bye)
- quartas de final: BP 25 (Plovdiv) passou sem jogo (bye)

### 1925/26

- primeira fase: Vladislav (Varna) passou sem jogo (bye)
- primeira fase: Levski (Ruse) passou sem jogo (bye)
- primeira fase: Orel (Vratsa) passou sem jogo (bye)
- quartas de final: Slavia (Sofia) passou sem jogo (bye)
- final: Slavia (Sofia) x Vladislav (Varna) não disputado, sem vencedor (RSSSF: "npd"): as per regulations, the final was to be replayed again in Sofia the following day. The teams were present, but the appointed referee didn't show up. BNSF immediately found among the crowd and appointed a new referee. Vladislav on their turn chose their own referee, however he declined to be in charge of the game. Nevertheless Vladislav refused to play with the BNSF appointed substitute referee and left the field. Slavia were duly awarded the match and the title. Vladislav however challenged this decision in court, and their appeal won. Because of this BNSF had to comply and a new match was scheduled for 26 Dec 1926. Both teams agreed to this, but Sofiyska OSO forbid Slavia to play as they felt the decision to revoke the awarded title was unjust. New arguments ensued and yet another date for the replay was set - 7 Apr 1927. Slavia though again complied with the decision by SOSO and boycotted the game. Because of this, this time the championship title was finally awarded to Vladislav.
- final: Slavia (Sofia) x Vladislav (Varna) não disputado, sem vencedor (RSSSF: "npd"): as per regulations, the final was to be replayed again in Sofia the following day. The teams were present, but the appointed referee didn't show up. BNSF immediately found among the crowd and appointed a new referee. Vladislav on their turn chose their own referee, however he declined to be in charge of the game. Nevertheless Vladislav refused to play with the BNSF appointed substitute referee and left the field. Slavia were duly awarded the match and the title. Vladislav however challenged this decision in court, and their appeal won. Because of this BNSF had to comply and a new match was scheduled for 26 Dec 1926. Both teams agreed to this, but Sofiyska OSO forbid Slavia to play as they felt the decision to revoke the awarded title was unjust. New arguments ensued and yet another date for the replay was set - 7 Apr 1927. Slavia though again complied with the decision by SOSO and boycotted the game. Because of this, this time the championship title was finally awarded to Vladislav.

### 1927/28

- quartas de final: Vladislav (Varna) passou sem jogo (bye)
- quartas de final: Levski (Ruse) passou sem jogo (bye)
- quartas de final: Levski (Plovdiv) passou sem jogo (bye)
- autores da ficha da Wikipédia não batem com o placar: Slavia Sofia 4-0 Vladislav Varna

### 1928/29

- primeira fase: Levski (Sofia) passou sem jogo (bye)
- primeira fase: Botev (Plovdiv) passou sem jogo (bye)
- 1 fichas da Wikipédia sem o jogo da RSSSF (placar ou data diferentes; fora do pacote): Slavia Sofia 0-1 Botev Plovdiv (1929-10-03)
- confronto Botev Plovdiv x Levski Sofia só na RSSSF
- confronto Botev Plovdiv x Slavia Sofia só na Wikipédia

### 1929/30

- primeira fase: Botev (Plovdiv) passou sem jogo (bye)
- quartas de final: Botev (Plovdiv) passou sem jogo (bye)
- semifinal: Vladislav (Varna) passou sem jogo (bye)

### 1930/31

- sem ocorrências

### 1931/32

- primeira fase: Levski (Ruse) passou sem jogo (bye)
- primeira fase: Sokol (Plovdiv) passou sem jogo (bye)
- primeira fase: Bulgaria (Haskovo) passou sem jogo (bye)
- Slavia (Sofia) x Shipchenski sokol (Varna): um jogo só, 1-1 no tempo normal e 1-2 na prorrogação (bulg32.html: "1-2 [aet]"; Wikipédia: 1-2); o bulghist.html escreve "1:1; 1:2 aet", como se fossem dois jogos
- primeira fase: Chardafon (Gabrovo) 1-0 Pobeda 26 (Pleven) anulado; vale o novo jogo (Pobeda 26 contested the first match claiming "unplayable pitch". The original game was annulled and a replay in Pavlikeni was ordered.)

### 1932/33

- primeira fase: Levski (Sofia) passou sem jogo (bye)
- quartas de final: Shipchenski sokol (Varna) passou sem jogo (bye)

### 1933/34

- primeira fase: Borislav (Kyustendil) passou sem jogo (bye)
- primeira fase: Bulgaria (Haskovo) passou sem jogo (bye)
- 1 fichas da Wikipédia sem o jogo da RSSSF (placar ou data diferentes; fora do pacote): Vladislav Varna 3-1 Napredak Ruse (1934-09-11)

### 1934/35

- primeira fase: Ticha (Varna) passou sem jogo (bye)
- primeira fase: Botev (Pazardzhik) passou sem jogo (bye)
- primeira fase: Levski (Burgas) passou sem jogo (bye)
- quartas de final: Levski (Burgas) 1-0 Ticha (Varna) anulado; vale o novo jogo (Ticha contested the game because of ineligible player in the Levski squad. The match was annulled and a replay in Sofia was ordered.)

### 1935/36

- primeira fase: Ticha (Varna) passou sem jogo (bye)
- primeira fase: Slavia (Sofia) passou sem jogo (bye)
- primeira fase: Botev (Plovdiv) passou sem jogo (bye)
- primeira fase: Levski (Burgas) passou sem jogo (bye)
- final: Slavia (Sofia) x Ticha (Varna) não disputado, sem vencedor (RSSSF: "npd"): postponed because of bad weather.

### 1936/37

- quartas de final: Levski (Sofia) passou sem jogo (bye)

### 1937/38

- tabela da RSSSF x jogos — Shipka Sofia tabela [18, 8, 6, 4, 33, 20, 22] jogos [18, 8, 6, 4, 33, 21, 22] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Botev Plovdiv tabela [18, 5, 2, 11, 27, 44, 12] jogos [18, 5, 2, 11, 28, 44, 12] (a tabela da Wikipédia fecha com os jogos)

### 1938/39

- tabela da RSSSF x jogos — Ticha Varna tabela [18, 9, 4, 5, 18, 17, 22] jogos [18, 9, 4, 5, 18, 18, 22] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Dunav Ruse tabela [18, 6, 6, 6, 27, 25, 18] jogos [18, 6, 6, 6, 28, 25, 18] (a tabela da Wikipédia fecha com os jogos)

### 1939/40

- a Divisão Nacional acabou depois de 1939/40 (o campeonato voltou ao mata-mata até 1947/48): os rebaixados são os da marca da Wikipédia (Dunav Ruse e Vladislav Varna)

### 1940/41

- semifinal: ZhSK (Sofia) passou sem jogo (bye)
- final: a ficha da Wikipédia dá o mando ao Lokomotiv Sofia (Slavia Sofia 0-0 Lokomotiv Sofia na RSSSF); fica o da ficha
- final: a ficha da Wikipédia dá o mando ao Slavia Sofia (Lokomotiv Sofia 1-2 Slavia Sofia na RSSSF); fica o da ficha

### 1941/42

- primeira fase: ZhSK (Ruse) passou sem jogo (bye)
- primeira fase: Makedonia (Skopie) passou sem jogo (bye)
- semifinal: Levski (Sofia) passou sem jogo (bye)

### 1942/43

- primeira fase: Bitolya (Bitolya) x Vardar (Skopie) não disputado, sem vencedor (RSSSF: "npd"): Chardafon is eliminated without a return leg, because of a no-show for the first leg; both Bitolya and Vardar fail to participate in the competition.
- primeira fase: Levski (Sofia) passou sem jogo (bye)
- primeira fase: Slavia (Sofia) passou sem jogo (bye)
- primeira fase: Makedonia (Skopie) passou sem jogo (bye)
- primeira fase: Levski (Plovdiv) passou sem jogo (bye)
- segunda fase: Slavia (Sofia) passou sem jogo (bye)

### 1944/45

- primeira fase: Spartak (Varna) passou sem jogo (bye)
- primeira fase: TV 45 (Varna) passou sem jogo (bye)
- primeira fase: Vihar (Dobrich) passou sem jogo (bye)
- primeira fase: Stamo Kostov (Popovo) passou sem jogo (bye)
- primeira fase: Sportist (Sofia) passou sem jogo (bye)
- primeira fase: Lokomotiv (Sofia) passou sem jogo (bye)
- primeira fase: Botev (Plovdiv) passou sem jogo (bye)
- primeira fase: SP 45 (Plovdiv) passou sem jogo (bye)

### 1945/46

- sem ocorrências

### 1946/47

- sem ocorrências

### 1947/48

- final: a ficha da Wikipédia dá o mando ao Levski Sofia (CSKA Sofia 1-2 Levski Sofia na RSSSF); fica o da ficha
- final: a ficha da Wikipédia dá o mando ao CSKA Sofia (Levski Sofia 1-3 CSKA Sofia na RSSSF); fica o da ficha

### 1948/49

- 1949/50 foi abandonado depois de duas rodadas, com a reforma que trocou os clubes pelas sociedades esportivas (DSO) e remontou a liga de 1950 (RSSSF): os rebaixados são os da marca da Wikipédia (Bdin Vidin e Chernomorets Burgas)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 4 posições (ex.: ['Slavia Sofia', 'Cherno More Varna'])

### 1950

- Slavia Sofia não está na temporada seguinte, mas não caiu: a reforma das sociedades esportivas (DSO) de 1/1/1951 pôs o DSO Udarnik, que levava o Slavia de antes da reforma, na 2ª divisão (RSSSF: "DSO Udarnik (carrying the projection of pre-reform Slavia of Sofia) is entered into second level")

### 1951

- o DSO Torpedo Pleven (no artigo do Spartak Pleven) caiu e o DSO Spartak Pleven (o mesmo artigo) subiu: os rebaixados são os da marca da Wikipédia, como na RSSSF (Cherveno Zname, Stroitel, Torpedo Pleven e Torpedo Ruse, este no artigo do Dunav Ruse)
- tabela da Wikipédia x jogos — CSKA Sofia tabela [22, 18, 1, 3, 62, 7, 37] jogos [22, 17, 2, 3, 62, 11, 36]
- tabela da Wikipédia x jogos — Spartak Pleven tabela [22, 1, 3, 18, 16, 59, 5] jogos [22, 1, 4, 17, 20, 59, 6]
- tabela da RSSSF x jogos — CSKA Sofia tabela [22, 18, 1, 3, 62, 7, 37] jogos [22, 17, 2, 3, 62, 11, 36]
- tabela da RSSSF x jogos — Spartak Pleven tabela [22, 1, 3, 18, 16, 59, 5] jogos [22, 1, 4, 17, 20, 59, 6]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1952

- sem ocorrências

### 1953

- sem ocorrências

### 1954

- tabela da Wikipédia x jogos — Lokomotiv Sofia tabela [26, 15, 6, 5, 56, 25, 36] jogos [26, 15, 6, 5, 56, 24, 36]
- tabela da Wikipédia x jogos — Spartak Varna tabela [26, 7, 9, 10, 34, 42, 23] jogos [26, 7, 9, 10, 33, 42, 23]
- tabela da RSSSF x jogos — Lokomotiv Sofia tabela [26, 15, 6, 5, 56, 25, 36] jogos [26, 15, 6, 5, 56, 24, 36]
- tabela da RSSSF x jogos — Spartak Varna tabela [26, 7, 9, 10, 34, 42, 23] jogos [26, 7, 9, 10, 33, 42, 23]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Spartak Varna', 'Spartak Pleven'])

### 1955

- tabela da Wikipédia x jogos — Spartak Varna tabela [26, 8, 12, 6, 26, 25, 28] jogos [26, 9, 11, 6, 27, 23, 29]
- tabela da Wikipédia x jogos — Minyor Pernik tabela [26, 11, 5, 10, 29, 24, 27] jogos [26, 10, 6, 10, 28, 25, 26]
- tabela da Wikipédia x jogos — Lokomotiv Sofia tabela [26, 9, 9, 8, 33, 34, 27] jogos [26, 10, 6, 10, 28, 28, 26]
- tabela da Wikipédia x jogos — VVS Sofia tabela [26, 7, 12, 7, 34, 28, 26] jogos [26, 7, 11, 8, 32, 27, 25]
- tabela da Wikipédia x jogos — Spartak Pleven tabela [26, 9, 8, 9, 31, 30, 26] jogos [26, 9, 8, 9, 28, 27, 26]
- tabela da Wikipédia x jogos — Botev Plovdiv tabela [26, 9, 8, 9, 27, 31, 26] jogos [26, 9, 7, 10, 25, 31, 25]
- tabela da Wikipédia x jogos — Zavod 12 Sofia tabela [26, 9, 7, 10, 26, 27, 25] jogos [26, 10, 6, 10, 27, 27, 26]
- tabela da Wikipédia x jogos — Cherno More Varna tabela [26, 10, 5, 11, 26, 28, 25] jogos [26, 10, 5, 11, 25, 28, 25]
- tabela da RSSSF x jogos — Spartak Varna tabela [26, 8, 12, 6, 26, 25, 28] jogos [26, 9, 11, 6, 27, 23, 29]
- tabela da RSSSF x jogos — Minyor Pernik tabela [26, 11, 5, 10, 29, 24, 27] jogos [26, 10, 6, 10, 28, 25, 26]
- tabela da RSSSF x jogos — Lokomotiv Sofia tabela [26, 9, 9, 8, 33, 34, 27] jogos [26, 10, 6, 10, 28, 28, 26]
- tabela da RSSSF x jogos — VVS Sofia tabela [26, 7, 12, 7, 34, 28, 26] jogos [26, 7, 11, 8, 32, 27, 25]
- tabela da RSSSF x jogos — Spartak Pleven tabela [26, 9, 8, 9, 31, 30, 26] jogos [26, 9, 8, 9, 28, 27, 26]
- tabela da RSSSF x jogos — Botev Plovdiv tabela [26, 9, 8, 9, 27, 31, 26] jogos [26, 9, 7, 10, 25, 31, 25]
- tabela da RSSSF x jogos — Zavod 12 Sofia tabela [26, 9, 7, 10, 26, 27, 25] jogos [26, 10, 6, 10, 27, 27, 26]
- tabela da RSSSF x jogos — Cherno More Varna tabela [26, 10, 5, 11, 26, 28, 25] jogos [26, 10, 5, 11, 25, 28, 25]
- os jogos da matriz não fecham com as tabelas publicadas em 10 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 6 posições (ex.: ['Minyor Pernik', 'Spartak Plovdiv'])
- VVS Sofia não está na temporada seguinte, mas não caiu: tirado da liga antes de 1956 pela reorganização dos times do exército, sem ter caído em campo (RSSSF: "relegated from the group to a lower level before the start of the next season due to a reorganization of the army teams")

### 1956

- tabela da RSSSF x jogos — Dunav Ruse tabela [22, 2, 13, 7, 16, 32, 7] jogos [22, 2, 13, 7, 16, 32, 17] (a tabela da Wikipédia fecha com os jogos)

### 1957

- sem ocorrências

### 1958

- sem ocorrências

### 1958/59

- tabela da Wikipédia x jogos — CSKA Sofia tabela [22, 13, 6, 3, 37, 16, 32] jogos [22, 13, 6, 3, 37, 15, 32]
- tabela da Wikipédia x jogos — Slavia Sofia tabela [22, 10, 7, 5, 29, 17, 27] jogos [22, 10, 7, 5, 28, 17, 27]
- tabela da RSSSF x jogos — CSKA Sofia tabela [22, 13, 6, 3, 37, 16, 32] jogos [22, 13, 6, 3, 37, 15, 32]
- tabela da RSSSF x jogos — Slavia Sofia tabela [22, 10, 7, 5, 29, 17, 27] jogos [22, 10, 7, 5, 28, 17, 27]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Minyor Pernik', 'Beroe Stara Zagora'])

### 1959/60

- tabela da Wikipédia x jogos — Levski Sofia tabela [22, 11, 6, 5, 32, 22, 28] jogos [22, 11, 6, 5, 32, 21, 28]
- tabela da Wikipédia x jogos — Lokomotiv Sofia tabela [22, 7, 9, 6, 31, 22, 23] jogos [22, 7, 9, 6, 30, 22, 23]
- tabela da Wikipédia x jogos — Minyor Pernik tabela [22, 8, 6, 8, 27, 25, 22] jogos [22, 8, 6, 8, 28, 25, 22]
- tabela da Wikipédia x jogos — Dunav Ruse tabela [22, 7, 6, 9, 29, 34, 20] jogos [22, 7, 6, 9, 29, 35, 20]
- tabela da RSSSF x jogos — Levski Sofia tabela [22, 11, 6, 5, 32, 22, 28] jogos [22, 11, 6, 5, 32, 21, 28]
- tabela da RSSSF x jogos — Lokomotiv Sofia tabela [22, 7, 9, 6, 31, 22, 23] jogos [22, 7, 9, 6, 30, 22, 23]
- tabela da RSSSF x jogos — Minyor Pernik tabela [22, 8, 6, 8, 27, 25, 22] jogos [22, 8, 6, 8, 28, 25, 22]
- tabela da RSSSF x jogos — Dunav Ruse tabela [22, 7, 6, 9, 29, 34, 20] jogos [22, 7, 6, 9, 29, 35, 20]
- os jogos da matriz não fecham com as tabelas publicadas em 4 clubes: a classificação final fica com os números publicados (observação na linha)

### 1960/61

- tabela da Wikipédia x jogos — Levski Sofia tabela [26, 10, 10, 6, 45, 33, 30] jogos [26, 10, 10, 6, 44, 32, 30]
- tabela da Wikipédia x jogos — Botev Plovdiv tabela [26, 10, 9, 7, 50, 41, 29] jogos [26, 10, 10, 6, 48, 37, 30]
- tabela da Wikipédia x jogos — Spartak Sofia tabela [26, 8, 6, 12, 39, 35, 22] jogos [26, 7, 7, 12, 36, 34, 21]
- tabela da RSSSF x jogos — Levski Sofia tabela [26, 10, 10, 6, 45, 33, 30] jogos [26, 10, 10, 6, 44, 32, 30]
- tabela da RSSSF x jogos — Botev Plovdiv tabela [26, 10, 9, 7, 50, 41, 29] jogos [26, 10, 10, 6, 48, 37, 30]
- tabela da RSSSF x jogos — Spartak Sofia tabela [26, 8, 6, 12, 39, 35, 22] jogos [26, 7, 7, 12, 36, 34, 21]
- os jogos da matriz não fecham com as tabelas publicadas em 3 clubes: a classificação final fica com os números publicados (observação na linha)

### 1961/62

- o Marek Dupnitsa, marcado como rebaixado na Wikipédia, ficou na liga pelo torneio de qualificação (RSSSF)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Botev Plovdiv', 'Slavia Sofia'])
- rebaixados (Minyor Pernik) diferentes da marca da Wikipédia (Marek Dupnitsa, Minyor Pernik)

### 1962/63

- tabela da Wikipédia x jogos — Spartak Plovdiv tabela [30, 19, 5, 6, 57, 33, 43] jogos [30, 21, 3, 6, 57, 31, 45]
- tabela da Wikipédia x jogos — CSKA Sofia tabela [30, 14, 9, 7, 55, 28, 37] jogos [30, 14, 8, 8, 54, 28, 36]
- tabela da Wikipédia x jogos — Spartak Sofia tabela [30, 12, 10, 8, 37, 34, 34] jogos [30, 13, 9, 8, 38, 34, 35]
- tabela da Wikipédia x jogos — Levski Sofia tabela [30, 8, 16, 6, 41, 31, 32] jogos [30, 8, 15, 7, 40, 31, 31]
- tabela da Wikipédia x jogos — Lokomotiv Plovdiv tabela [30, 10, 10, 10, 35, 40, 30] jogos [30, 10, 10, 10, 36, 40, 30]
- tabela da Wikipédia x jogos — Cherno More Varna tabela [30, 11, 7, 12, 26, 33, 29] jogos [30, 11, 7, 12, 26, 34, 29]
- tabela da Wikipédia x jogos — Slavia Sofia tabela [30, 9, 9, 12, 36, 38, 27] jogos [30, 9, 8, 13, 36, 39, 26]
- tabela da Wikipédia x jogos — Beroe Stara Zagora tabela [30, 8, 9, 13, 32, 44, 25] jogos [30, 10, 5, 15, 42, 58, 25]
- tabela da RSSSF x jogos — Spartak Plovdiv tabela [30, 19, 5, 6, 57, 33, 43] jogos [30, 21, 3, 6, 57, 31, 45]
- tabela da RSSSF x jogos — CSKA Sofia tabela [30, 14, 9, 7, 55, 28, 37] jogos [30, 14, 8, 8, 54, 28, 36]
- tabela da RSSSF x jogos — Spartak Sofia tabela [30, 12, 10, 8, 37, 34, 34] jogos [30, 13, 9, 8, 38, 34, 35]
- tabela da RSSSF x jogos — Levski Sofia tabela [30, 8, 16, 6, 41, 31, 32] jogos [30, 8, 15, 7, 40, 31, 31]
- tabela da RSSSF x jogos — Lokomotiv Plovdiv tabela [30, 10, 10, 10, 35, 40, 30] jogos [30, 10, 10, 10, 36, 40, 30]
- tabela da RSSSF x jogos — Cherno More Varna tabela [30, 11, 7, 12, 26, 33, 29] jogos [30, 11, 7, 12, 26, 34, 29]
- tabela da RSSSF x jogos — Slavia Sofia tabela [30, 9, 9, 12, 36, 38, 27] jogos [30, 9, 8, 13, 36, 39, 26]
- tabela da RSSSF x jogos — Beroe Stara Zagora tabela [30, 8, 9, 13, 32, 44, 25] jogos [30, 10, 5, 15, 42, 58, 25]
- os jogos da matriz não fecham com as tabelas publicadas em 10 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['Beroe Stara Zagora', 'Marek Dupnitsa'])

### 1963/64

- tabela da Wikipédia x jogos — Levski Sofia tabela [30, 16, 9, 5, 53, 32, 41] jogos [30, 15, 10, 5, 51, 32, 40]
- tabela da Wikipédia x jogos — Spartak Sofia tabela [30, 8, 9, 13, 28, 40, 25] jogos [30, 8, 8, 14, 29, 43, 24]
- tabela da Wikipédia x jogos — Sliven tabela [30, 8, 9, 13, 29, 41, 25] jogos [30, 8, 9, 13, 30, 41, 25]
- tabela da Wikipédia x jogos — Spartak Varna tabela [30, 9, 6, 15, 34, 52, 24] jogos [30, 9, 7, 14, 33, 50, 25]
- tabela da Wikipédia x jogos — Lokomotiv Gorna Oryahovitsa tabela [30, 9, 5, 16, 29, 49, 23] jogos [30, 9, 6, 15, 29, 47, 24]
- tabela da RSSSF x jogos — Levski Sofia tabela [30, 16, 9, 5, 53, 32, 41] jogos [30, 15, 10, 5, 51, 32, 40]
- tabela da RSSSF x jogos — Spartak Sofia tabela [30, 8, 9, 13, 28, 40, 25] jogos [30, 8, 8, 14, 29, 43, 24]
- tabela da RSSSF x jogos — Sliven tabela [30, 8, 9, 13, 29, 41, 25] jogos [30, 8, 9, 13, 30, 41, 25]
- tabela da RSSSF x jogos — Spartak Varna tabela [30, 9, 6, 15, 34, 52, 24] jogos [30, 9, 7, 14, 33, 50, 25]
- tabela da RSSSF x jogos — Lokomotiv Gorna Oryahovitsa tabela [30, 9, 5, 16, 29, 49, 23] jogos [30, 9, 6, 15, 29, 47, 24]
- os jogos da matriz não fecham com as tabelas publicadas em 5 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Spartak Sofia', 'Spartak Varna'])

### 1964/65

- sem ocorrências

### 1965/66

- sem ocorrências

### 1966/67

- Spartak Plovdiv não está na temporada seguinte, mas não caiu: fundiu-se com o Botev Plovdiv e o Akademik Plovdiv no Trakia Plovdiv, que ficou com a vaga do Botev; o Maritsa Plovdiv subiu na vaga do Spartak (RSSSF)

### 1967/68

- Spartak Sofia não está na temporada seguinte, mas não caiu: jogou o 1º turno de 1968/69 e fundiu-se com o Levski no Levski-Spartak no inverno; o Akademik Sofia ficou com os pontos dele (RSSSF; a tabela da Wikipédia de 1968/69 traz o Akademik)

### 1968/69

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)
- tabela da Wikipédia x jogos — Chernomorets Burgas tabela [30, 10, 8, 12, 51, 56, 28] jogos [30, 10, 9, 11, 53, 56, 29]
- tabela da Wikipédia x jogos — Botev Vratsa tabela [30, 10, 7, 13, 48, 51, 27] jogos [30, 9, 8, 13, 48, 53, 26]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 5 posições (ex.: ['Botev Plovdiv', 'Chernomorets Burgas'])

### 1969/70

- sem ocorrências

### 1970/71

- sem ocorrências

### 1971/72

- sem ocorrências

### 1972/73

- 2 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 0 com o vencedor pelas tabelas, 2 sem decidir (n/p)

### 1973/74

- sem ocorrências

### 1974/75

- sem ocorrências

### 1975/76

- sem ocorrências

### 1976/77

- sem ocorrências

### 1977/78

- sem ocorrências

### 1978/79

- sem ocorrências

### 1979/80

- sem ocorrências

### 1980/81

- sem ocorrências

### 1981/82

- o Marek Dupnitsa caiu no play-off com o 2º da 2ª divisão (RSSSF: Marek 0-0 e 1-2 Rozova Dolina); a Wikipédia marca só os dois últimos
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Lokomotiv Sofia', 'Chernomorets Burgas'])
- Marek Dupnitsa não está na temporada seguinte, mas não caiu: saiu da liga fora da zona de queda (as fontes não dão o motivo); a zona eram os 2 últimos (Wikipédia: "relegated: Beroe, Akademik Sofia")

### 1982/83

- sem ocorrências

### 1983/84

- o Belasitsa Petrich e o Volov Shumen caíram nos play-offs com a 2ª divisão (RSSSF); a Wikipédia marca só os dois últimos
- tabela da Wikipédia x jogos — Sliven tabela [30, 10, 10, 10, 39, 37, 30] jogos [30, 11, 10, 9, 41, 35, 32]
- tabela da Wikipédia x jogos — Botev Vratsa tabela [30, 10, 10, 10, 31, 32, 30] jogos [30, 9, 10, 11, 29, 34, 28]
- tabela da RSSSF x jogos — Sliven tabela [30, 10, 10, 10, 39, 37, 30] jogos [30, 11, 10, 9, 41, 35, 32]
- tabela da RSSSF x jogos — Botev Vratsa tabela [30, 10, 10, 10, 31, 32, 30] jogos [30, 9, 10, 11, 29, 34, 28]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 6 posições (ex.: ['Spartak Varna', 'Chernomorets Burgas'])
- Volov Shumen não está na temporada seguinte, mas não caiu: saiu da liga fora da zona de queda (as fontes não dão o motivo); a zona eram os 2 últimos (Wikipédia: "relegated: Lokomotiv Plovdiv, Haskovo")
- Belasitsa Petrich não está na temporada seguinte, mas não caiu: saiu da liga fora da zona de queda (as fontes não dão o motivo); a zona eram os 2 últimos (Wikipédia: "relegated: Lokomotiv Plovdiv, Haskovo")

### 1984/85

- o 0-0 não deu ponto de 1984/85 a 1986/87 (RSSSF): a tabela da Wikipédia não conta esses jogos e a da RSSSF os põe numa coluna à parte; aqui eles contam como empate sem ponto

### 1985/86

- o 0-0 não deu ponto de 1984/85 a 1986/87 (RSSSF): ver 1984/85

### 1986/87

- o 0-0 não deu ponto de 1984/85 a 1986/87 (RSSSF): ver 1984/85

### 1987/88

- sem ocorrências

### 1988/89

- sem ocorrências

### 1989/90

- tabela da Wikipédia x jogos — Slavia Sofia tabela [30, 13, 10, 7, 37, 29, 36] jogos [30, 13, 10, 7, 36, 29, 36]
- tabela da Wikipédia x jogos — Botev Vratsa tabela [30, 5, 5, 20, 25, 65, 15] jogos [30, 5, 5, 20, 25, 64, 15]
- tabela da RSSSF x jogos — Slavia Sofia tabela [30, 13, 10, 7, 37, 29, 36] jogos [30, 13, 10, 7, 36, 29, 36]
- tabela da RSSSF x jogos — Botev Vratsa tabela [30, 5, 5, 20, 25, 65, 15] jogos [30, 5, 5, 20, 25, 64, 15]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1990/91

- sem ocorrências

### 1991/92

- sem ocorrências

### 1992/93

- tabela da RSSSF x jogos — Pirin Blagoevgrad tabela [30, 12, 8, 10, 33, 32, 32] jogos [30, 13, 7, 10, 33, 32, 33] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Lokomotiv Gorna Oryahovitsa tabela [30, 9, 9, 12, 31, 37, 27] jogos [30, 10, 9, 11, 31, 37, 29] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Spartak Varna tabela [30, 9, 8, 13, 30, 48, 26] jogos [30, 8, 8, 14, 30, 48, 24] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Haskovo tabela [30, 6, 6, 18, 32, 66, 18] jogos [30, 6, 5, 19, 32, 66, 17] (a tabela da Wikipédia fecha com os jogos)

### 1993/94

- sem ocorrências

### 1994/95

- sem ocorrências

### 1995/96

- tabela da RSSSF x jogos — Rakovski Ruse tabela [30, 9, 4, 16, 33, 41, 32] jogos [30, 9, 5, 16, 33, 41, 32] (a tabela da Wikipédia fecha com os jogos)

### 1996/97

- sem ocorrências

### 1997/98

- tabela da Wikipédia x jogos — Levski Sofia tabela [30, 19, 7, 4, 73, 27, 64] jogos [30, 19, 7, 4, 74, 27, 64]
- tabela da Wikipédia x jogos — CSKA Sofia tabela [30, 18, 7, 5, 71, 29, 61] jogos [30, 18, 7, 5, 70, 29, 61] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Naftex Burgas tabela [30, 17, 4, 9, 59, 31, 55] jogos [30, 17, 4, 9, 62, 31, 55] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Olimpik Galata tabela [30, 11, 2, 17, 26, 47, 35] jogos [30, 11, 2, 17, 26, 50, 35] (a tabela da RSSSF fecha com os jogos)
- tabela da RSSSF x jogos — Litex Lovech tabela [30, 21, 6, 3, 73, 24, 69] jogos [30, 21, 6, 3, 73, 25, 69] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Levski Sofia tabela [30, 19, 7, 4, 73, 27, 64] jogos [30, 19, 7, 4, 74, 27, 64]
- os jogos da matriz não fecham com as tabelas publicadas em 1 clubes: a classificação final fica com os números publicados (observação na linha)

### 1998/99

- 1 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 0 com o vencedor pelas tabelas, 1 sem decidir (n/p)
- Velbazhd Kyustendil x CSKA Sofia: derrota para os dois (jogo abandonado no intervalo (11/04/1999), sem pontos para os dois; a RSSSF conta uma derrota para cada (nota da matriz da Wikipédia: "No points were awarded to these two teams"))
- tabela da Wikipédia x jogos — Levski Sofia tabela [30, 23, 5, 2, 51, 11, 71] jogos [30, 23, 5, 2, 55, 11, 71] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Velbazhd Kyustendil tabela [30, 18, 4, 8, 57, 29, 57] jogos [30, 18, 3, 9, 57, 29, 56]
- tabela da Wikipédia x jogos — CSKA Sofia tabela [30, 15, 6, 9, 54, 39, 50] jogos [30, 15, 5, 10, 54, 39, 49]
- tabela da RSSSF x jogos — Velbazhd Kyustendil tabela [30, 18, 3, 9, 57, 29, 57] jogos [30, 18, 3, 9, 57, 29, 56]
- tabela da RSSSF x jogos — CSKA Sofia tabela [30, 15, 5, 10, 54, 39, 50] jogos [30, 15, 5, 10, 54, 39, 49]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 4 posições (ex.: ['CSKA Sofia', 'Naftex Burgas'])

### 1999/00

- Beroe Stara Zagora x Velbazhd Kyustendil (2000-05-13): fica 0-4, decidido fora de campo (nota da matriz da Wikipédia); o ogol dá 4-0
- Volov Shumen x Slavia Sofia (2000-05-13): fica 0-3, decidido fora de campo (nota da matriz da Wikipédia); o ogol dá 3-0
- Levski Sofia x Volov Shumen (2000-03-05): fica 3-0 pela matriz da Wikipédia; o ogol dá 30-0, que fecha pior com as tabelas
- Volov Shumen x Lokomotiv Sofia (2000-03-11): fica 1-1 pela matriz da Wikipédia; o ogol dá 1-0, que fecha pior com as tabelas
- Spartak Varna x Lokomotiv Sofia (2000-03-25): fica 2-1 pela matriz da Wikipédia; o ogol dá 2-0, que fecha pior com as tabelas
- 240 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Levski Sofia x Chernomorets Burgas (1999-08-06, 20:00 no ogol); Naftex Burgas x CSKA Sofia (1999-08-06, 20:00 no ogol); Belasitsa Petrich x Dobrudzha Dobrich (1999-08-07, 20:00 no ogol); Beroe Stara Zagora x Botev Plovdiv (1999-08-07, 20:00 no ogol); Velbazhd Kyustendil x Minyor Pernik (1999-08-07, 20:00 no ogol); e mais 235

### 2000/01

- Hebar Pazardzhik x Cherno More Varna (2000-08-12): fica 2-0 pela matriz da Wikipédia; o ogol dá 0-0, que fecha pior com as tabelas
- tabela da Wikipédia x jogos — Hebar Pazardzhik tabela [26, 7, 5, 14, 38, 55, 26] jogos [26, 7, 5, 14, 39, 55, 26] (a tabela da RSSSF fecha com os jogos)
- Velbazhd Kyustendil não está na temporada seguinte, mas não caiu: "fundiu-se" com o Lokomotiv Plovdiv, que ficou com a vaga dele na 1ª divisão (RSSSF)
- Hebar Pazardzhik não está na temporada seguinte, mas não caiu: "fundiu-se" com o Belasitsa Petrich, que ficou com a vaga dele na 1ª divisão (RSSSF)
- 170 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Beroe Stara Zagora x Levski Sofia (2000-08-05, 19:00 no ogol); Botev Plovdiv x Hebar Pazardzhik (2000-08-05, 19:00 no ogol); Cherno More Varna x Chernomorets Burgas (2000-08-05, 19:00 no ogol); Lokomotiv Sofia x Minyor Pernik (2000-08-05, 19:00 no ogol); Naftex Burgas x Spartak Varna (2000-08-05, 19:00 no ogol); e mais 165

### 2001/02

- CSKA Sofia x Levski Sofia (grupo do título): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- CSKA Sofia x Litex Lovech (grupo do título): o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- CSKA Sofia x Lokomotiv Plovdiv (grupo do título): o ogol não tem o jogo; entra 4-0 pela matriz da Wikipédia, sem data
- CSKA Sofia x Naftex Burgas (grupo do título): o ogol não tem o jogo; entra 3-2 pela matriz da Wikipédia, sem data
- CSKA Sofia x Slavia Sofia (grupo do título): o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- Levski Sofia x CSKA Sofia (grupo do título): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Levski Sofia x Litex Lovech (grupo do título): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Levski Sofia x Lokomotiv Plovdiv (grupo do título): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Levski Sofia x Naftex Burgas (grupo do título): o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Levski Sofia x Slavia Sofia (grupo do título): o ogol não tem o jogo; entra 3-1 pela matriz da Wikipédia, sem data
- Litex Lovech x CSKA Sofia (grupo do título): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Litex Lovech x Levski Sofia (grupo do título): o ogol não tem o jogo; entra 2-2 pela matriz da Wikipédia, sem data
- Litex Lovech x Lokomotiv Plovdiv (grupo do título): o ogol não tem o jogo; entra 3-1 pela matriz da Wikipédia, sem data
- Litex Lovech x Naftex Burgas (grupo do título): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Litex Lovech x Slavia Sofia (grupo do título): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Lokomotiv Plovdiv x CSKA Sofia (grupo do título): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Lokomotiv Plovdiv x Levski Sofia (grupo do título): o ogol não tem o jogo; entra 1-3 pela matriz da Wikipédia, sem data
- Lokomotiv Plovdiv x Litex Lovech (grupo do título): o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- Lokomotiv Plovdiv x Naftex Burgas (grupo do título): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- Lokomotiv Plovdiv x Slavia Sofia (grupo do título): o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- Naftex Burgas x CSKA Sofia (grupo do título): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Naftex Burgas x Levski Sofia (grupo do título): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Naftex Burgas x Litex Lovech (grupo do título): o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- Naftex Burgas x Lokomotiv Plovdiv (grupo do título): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Naftex Burgas x Slavia Sofia (grupo do título): o ogol não tem o jogo; entra 2-2 pela matriz da Wikipédia, sem data
- Slavia Sofia x CSKA Sofia (grupo do título): o ogol não tem o jogo; entra 1-3 pela matriz da Wikipédia, sem data
- Slavia Sofia x Levski Sofia (grupo do título): o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- Slavia Sofia x Litex Lovech (grupo do título): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- Slavia Sofia x Lokomotiv Plovdiv (grupo do título): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Slavia Sofia x Naftex Burgas (grupo do título): o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- Belasitsa Petrich x Beroe Stara Zagora (grupo de rebaixamento): o ogol não tem o jogo; entra 3-1 pela matriz da Wikipédia, sem data
- Belasitsa Petrich x Cherno More Varna (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Belasitsa Petrich x Chernomorets Burgas (grupo de rebaixamento): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Belasitsa Petrich x Lokomotiv Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Belasitsa Petrich x Marek Dupnitsa (grupo de rebaixamento): o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- Belasitsa Petrich x Spartak Pleven (grupo de rebaixamento): o ogol não tem o jogo; entra 3-2 pela matriz da Wikipédia, sem data
- Belasitsa Petrich x Spartak Varna (grupo de rebaixamento): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- Beroe Stara Zagora x Belasitsa Petrich (grupo de rebaixamento): o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Beroe Stara Zagora x Cherno More Varna (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Beroe Stara Zagora x Chernomorets Burgas (grupo de rebaixamento): o ogol não tem o jogo; entra 0-3 pela matriz da Wikipédia, sem data
- Beroe Stara Zagora x Lokomotiv Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Beroe Stara Zagora x Marek Dupnitsa (grupo de rebaixamento): o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Beroe Stara Zagora x Spartak Pleven (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Beroe Stara Zagora x Spartak Varna (grupo de rebaixamento): o ogol não tem o jogo; entra 0-3 pela matriz da Wikipédia, sem data
- Cherno More Varna x Belasitsa Petrich (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Cherno More Varna x Beroe Stara Zagora (grupo de rebaixamento): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- Cherno More Varna x Chernomorets Burgas (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Cherno More Varna x Lokomotiv Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 3-2 pela matriz da Wikipédia, sem data
- Cherno More Varna x Marek Dupnitsa (grupo de rebaixamento): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Cherno More Varna x Spartak Pleven (grupo de rebaixamento): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Cherno More Varna x Spartak Varna (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Chernomorets Burgas x Belasitsa Petrich (grupo de rebaixamento): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Chernomorets Burgas x Beroe Stara Zagora (grupo de rebaixamento): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Chernomorets Burgas x Cherno More Varna (grupo de rebaixamento): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Chernomorets Burgas x Lokomotiv Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Chernomorets Burgas x Marek Dupnitsa (grupo de rebaixamento): o ogol não tem o jogo; entra 2-4 pela matriz da Wikipédia, sem data
- Chernomorets Burgas x Spartak Pleven (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Chernomorets Burgas x Spartak Varna (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Lokomotiv Sofia x Belasitsa Petrich (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Lokomotiv Sofia x Beroe Stara Zagora (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Lokomotiv Sofia x Cherno More Varna (grupo de rebaixamento): o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- Lokomotiv Sofia x Chernomorets Burgas (grupo de rebaixamento): o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Lokomotiv Sofia x Spartak Pleven (grupo de rebaixamento): o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Lokomotiv Sofia x Spartak Varna (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Lokomotiv Sofia x Marek Dupnitsa (grupo de rebaixamento): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- Marek Dupnitsa x Belasitsa Petrich (grupo de rebaixamento): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Marek Dupnitsa x Beroe Stara Zagora (grupo de rebaixamento): o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Marek Dupnitsa x Cherno More Varna (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Marek Dupnitsa x Chernomorets Burgas (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Marek Dupnitsa x Lokomotiv Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 3-1 pela matriz da Wikipédia, sem data
- Marek Dupnitsa x Spartak Pleven (grupo de rebaixamento): o ogol não tem o jogo; entra 3-1 pela matriz da Wikipédia, sem data
- Marek Dupnitsa x Spartak Varna (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Spartak Pleven x Belasitsa Petrich (grupo de rebaixamento): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Spartak Pleven x Beroe Stara Zagora (grupo de rebaixamento): o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- Spartak Pleven x Cherno More Varna (grupo de rebaixamento): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- Spartak Pleven x Chernomorets Burgas (grupo de rebaixamento): o ogol não tem o jogo; entra 3-1 pela matriz da Wikipédia, sem data
- Spartak Pleven x Lokomotiv Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- Spartak Pleven x Marek Dupnitsa (grupo de rebaixamento): o ogol não tem o jogo; entra 3-1 pela matriz da Wikipédia, sem data
- Spartak Pleven x Spartak Varna (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Spartak Varna x Belasitsa Petrich (grupo de rebaixamento): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Spartak Varna x Beroe Stara Zagora (grupo de rebaixamento): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Spartak Varna x Cherno More Varna (grupo de rebaixamento): o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- Spartak Varna x Chernomorets Burgas (grupo de rebaixamento): o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Spartak Varna x Lokomotiv Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 3-1 pela matriz da Wikipédia, sem data
- Spartak Varna x Marek Dupnitsa (grupo de rebaixamento): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- Spartak Varna x Spartak Pleven (grupo de rebaixamento): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Marek Dupnitsa', 'Cherno More Varna'])

### 2002/03

- placar diferente na matriz da Wikipédia — Litex Lovech x Chernomorets Burgas: ogol 3-2; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Naftex Burgas x Lokomotiv Sofia: ogol 3-0; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Slavia Sofia x Naftex Burgas: ogol 1-0; Wikipédia 2-1

### 2003/04

- placar diferente na matriz da Wikipédia — Litex Lovech x CSKA Sofia: ogol 1-0; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Litex Lovech x Levski Sofia: ogol 0-0; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Litex Lovech x Pirin 1922 Blagoevgrad: ogol 1-0; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Litex Lovech x Rodopa Smolyan: ogol 0-0; Wikipédia 1-0

### 2004/05

- Nesebar x Belasitsa Petrich (2005-05-21): fica 2-3 pela matriz da Wikipédia; o ogol dá 1-3, que fecha pior com as tabelas
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Rodopa Smolyan', 'Pirin Blagoevgrad'])
- 28 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Levski Sofia x Slavia Sofia (2004-08-06, 20:00 no ogol); Rodopa Smolyan x CSKA Sofia (2004-08-06, 20:00 no ogol); Belasitsa Petrich x Spartak Varna (2004-08-07, 20:00 no ogol); Litex Lovech x Lokomotiv Sofia (2004-08-07, 20:00 no ogol); Marek Dupnitsa x Beroe Stara Zagora (2004-08-07, 20:00 no ogol); e mais 23

### 2005/06

- Pirin Blagoevgrad: excluído depois de dois jogos por não acertar as dívidas, com os resultados anulados (Wikipédia: "their results were annulled"); o ogol não tem os jogos dele, e ele fica no fim da classificação, sem números
- Naftex Burgas x Vihren Sandanski (2005-11-19): fica 1-0 pela matriz da Wikipédia; o ogol dá 3-1, que fecha pior com as tabelas
- artilheiro por dois clubes na temporada (Vihren/CSKA Sofia): fica o primeiro, Vihren
- 7 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Belasitsa Petrich x Naftex Burgas (2005-08-06, 20:00 no ogol); Botev Plovdiv x CSKA Sofia (2005-08-06, 20:00 no ogol); Litex Lovech x Pirin 1922 Blagoevgrad (2005-08-06, 20:00 no ogol); Lokomotiv Sofia x Marek Dupnitsa (2005-08-06, 20:00 no ogol); Rodopa Smolyan x Cherno More Varna (2005-08-06, 20:00 no ogol); e mais 2

### 2006/07

- placar diferente na matriz da Wikipédia — Belasitsa Petrich x Marek Dupnitsa: ogol 2-2; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Belasitsa Petrich x Spartak Varna: ogol 2-0; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Rodopa Smolyan x Rilski Sportist Samokov: ogol 3-1; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Spartak Varna x Lokomotiv Sofia: ogol 0-2; Wikipédia 0-1
- tabela da Wikipédia x jogos — Slavia Sofia tabela [30, 14, 7, 9, 47, 75, 49] jogos [30, 14, 7, 9, 47, 35, 49] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Chernomorets Burgas Sofia tabela [30, 0, 1, 29, 8, 127, -2] jogos [30, 0, 1, 29, 8, 131, -2] (a tabela da RSSSF fecha com os jogos)

### 2007/08

- Pirin 1922 Blagoevgrad x Spartak Varna (2007-10-20): fica 1-2 pela matriz da Wikipédia; o ogol dá 0-2, que fecha pior com as tabelas
- Marek Dupnitsa x Belasitsa Petrich (2008-05-10): fica 0-3 pela matriz da Wikipédia; o ogol dá 1-1, que fecha pior com as tabelas
- 9 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Slavia Sofia x Marek Dupnitsa (2008-03-19, 20:00 no ogol); Levski Sofia x Belasitsa Petrich (2008-03-21, 20:00 no ogol); Litex Lovech x Spartak Varna (2008-03-21, 20:00 no ogol); Vihren Sandanski x Vidima-Rakovski Sevlievo (2008-03-21, 20:00 no ogol); Botev Plovdiv x Slavia Sofia (2008-03-22, 20:00 no ogol); e mais 4

### 2008/09

- 1 jogo com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: PSFC Chernomorets Burgas x Levski Sofia (2008-11-05, 22:00 no ogol)

### 2009/10

- tabela da RSSSF x jogos — Botev Plovdiv tabela [30, 1, 4, 25, 12, 78, 7] jogos [30, 1, 4, 25, 12, 78, 1] (a tabela da Wikipédia fecha com os jogos)

### 2010/11

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Montana', 'Slavia Sofia'])
- Pirin 1922 Blagoevgrad não está na temporada seguinte, mas não caiu: licença profissional negada para 2011/12, 13º colocado (Wikipédia: "The team did not receive a license for professional football for the next season"; RSSSF, bulg2011.html: "the forced relegation of Pirin Blagoevgrad")
- rebaixados (Akademik Sofia, Sliven) diferentes da marca da Wikipédia (Akademik Sofia, Pirin 1922 Blagoevgrad, Sliven)

### 2011/12

- Lokomotiv Sofia x Slavia Sofia (2012-03-28): DA no ogol; fica 0-3 pela matriz da Wikipédia

### 2012/13

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida): Chernomorets Burgas (Burgas), Slavija 1913 (Sofija)
- Etar 1924 Veliko Tarnovo x PSFC Chernomorets Burgas (2013-05-13): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Slavia Sofia x Etar 1924 Veliko Tarnovo (2013-05-18): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Etar 1924 Veliko Tarnovo x Levski Sofia (2013-05-22): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Botev Plovdiv x Etar 1924 Veliko Tarnovo (2013-05-25): DA no ogol; fica 3-0 pela matriz da Wikipédia
- tabela da Wikipédia x jogos — PSFC Chernomorets Burgas tabela [30, 14, 5, 11, 32, 28, 47] jogos [30, 14, 5, 11, 32, 29, 47]
- tabela da Wikipédia x jogos — Slavia Sofia tabela [30, 12, 6, 12, 39, 35, 42] jogos [30, 12, 6, 12, 40, 35, 42]
- 1 jogo com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Beroe Stara Zagora x Montana (2012-09-30, 19:00 no ogol)

### 2013/14

- Litex Lovech x Botev Plovdiv: data corrigida para 2013-08-04 (o ogol dá 08/05/2014 (o dia do jogo do grupo do título com o mesmo par); a RSSSF dá a 3ª rodada em 04/08/2013)
- 42 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Slavia Sofia x Neftochimic Burgas (2014-03-14)
- Lokomotiv Plovdiv x Botev Plovdiv (2014-04-19): DA no ogol; fica 0-3 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Beroe Stara Zagora x PSFC Chernomorets Burgas: ogol 1-1; Wikipédia 1-1, 3-0
- placar diferente na matriz da Wikipédia — Beroe Stara Zagora x Lokomotiv Sofia: ogol 0-1; Wikipédia 0-1, 1-0
- placar diferente na matriz da Wikipédia — Beroe Stara Zagora x Lyubimets: ogol 5-0; Wikipédia 5-0, 4-1
- placar diferente na matriz da Wikipédia — Beroe Stara Zagora x Slavia Sofia: ogol 2-1; Wikipédia 2-1, 1-0
- placar diferente na matriz da Wikipédia — PSFC Chernomorets Burgas x Beroe Stara Zagora: ogol 1-3; Wikipédia 1-3, 0-5
- placar diferente na matriz da Wikipédia — PSFC Chernomorets Burgas x Lokomotiv Sofia: ogol 2-1; Wikipédia 2-1, 1-2
- placar diferente na matriz da Wikipédia — PSFC Chernomorets Burgas x Pirin Gotse Delchev: ogol 5-0; Wikipédia 5-0, 4-0
- placar diferente na matriz da Wikipédia — PSFC Chernomorets Burgas x Slavia Sofia: ogol 2-2; Wikipédia 2-2, 2-1
- placar diferente na matriz da Wikipédia — Lokomotiv Sofia x Beroe Stara Zagora: ogol 1-0; Wikipédia 1-0, 0-0
- placar diferente na matriz da Wikipédia — Lokomotiv Sofia x PSFC Chernomorets Burgas: ogol 2-1; Wikipédia 2-1, 1-1
- placar diferente na matriz da Wikipédia — Lokomotiv Sofia x Lyubimets: ogol 1-0; Wikipédia 1-0, 1-2
- placar diferente na matriz da Wikipédia — Lokomotiv Sofia x Pirin Gotse Delchev: ogol 2-0; Wikipédia 2-0, 1-0
- placar diferente na matriz da Wikipédia — Lokomotiv Sofia x Slavia Sofia: ogol 0-1; Wikipédia 0-1, 2-0
- placar diferente na matriz da Wikipédia — Lyubimets x Beroe Stara Zagora: ogol 1-2; Wikipédia 1-2, 0-4
- placar diferente na matriz da Wikipédia — Lyubimets x PSFC Chernomorets Burgas: ogol 1-2; Wikipédia 1-2, 0-4
- ... e mais 13 pares com placar diferente na matriz da Wikipédia
- 4 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Levski Sofia x Lokomotiv Plovdiv (2014-07-19, 21:00 no ogol); Beroe Stara Zagora x Cherno More Varna (2014-07-19, 21:00 no ogol); Litex Lovech x CSKA Sofia (2014-07-19, 21:00 no ogol); Botev Plovdiv x Lokomotiv Sofia (2014-07-19, 21:00 no ogol)

### 2014/15

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Lokomotiv Sofia', 'Litex Lovech'])
- Lokomotiv Sofia não está na temporada seguinte, mas não caiu: licença negada para 2015/16, 3º colocado (RSSSF, bulg2015.html: "Lokomotiv (Sofija) and CSKA were denied a top level license for 2015/16")
- CSKA Sofia não está na temporada seguinte, mas não caiu: licença negada para 2015/16, 5º colocado (RSSSF, bulg2015.html: "Lokomotiv (Sofija) and CSKA were denied a top level license for 2015/16")
- rebaixados (Haskovo, Marek Dupnitsa) diferentes da marca da Wikipédia (Haskovo, Lokomotiv Sofia, Marek Dupnitsa)

### 2015/16

- sem ocorrências

### 2016/17

- 12 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Pirin Blagoevgrad x Neftochimic Burgas (2017-04-07)
- Vereya x Botev Plovdiv (2017-05-27, rodada None): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Botev Plovdiv x Vereya (2017-05-30, rodada None): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- placar diferente na matriz da Wikipédia — Beroe Stara Zagora x Lokomotiv Gorna Oryahovitsa: ogol 1-1; Wikipédia 1-1, 2-3
- placar diferente na matriz da Wikipédia — Beroe Stara Zagora x Neftochimic Burgas: ogol 2-0; Wikipédia 2-0, 3-0
- placar diferente na matriz da Wikipédia — Beroe Stara Zagora x Pirin Blagoevgrad: ogol 1-0; Wikipédia 1-0, 1-1
- placar diferente na matriz da Wikipédia — Lokomotiv Gorna Oryahovitsa x Neftochimic Burgas: ogol 0-0; Wikipédia 0-0, 1-1
- placar diferente na matriz da Wikipédia — Lokomotiv Gorna Oryahovitsa x Pirin Blagoevgrad: ogol 1-0; Wikipédia 1-0, 4-3
- placar diferente na matriz da Wikipédia — Neftochimic Burgas x Beroe Stara Zagora: ogol 1-0; Wikipédia 1-0, 0-0
- placar diferente na matriz da Wikipédia — Neftochimic Burgas x Lokomotiv Gorna Oryahovitsa: ogol 1-1; Wikipédia 1-1, 4-1
- placar diferente na matriz da Wikipédia — Neftochimic Burgas x Pirin Blagoevgrad: ogol 3-1; Wikipédia 3-1, 0-3
- placar diferente na matriz da Wikipédia — Pirin Blagoevgrad x Lokomotiv Gorna Oryahovitsa: ogol 2-1; Wikipédia 2-1, 1-1
- placar diferente na matriz da Wikipédia — Pirin Blagoevgrad x Neftochimic Burgas: ogol 1-0; Wikipédia 1-0, 2-1
- rebaixados (Lokomotiv Gorna Oryahovitsa, Montana, Neftochimic Burgas) diferentes da marca da Wikipédia (Montana)

### 2017/18

- 12 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Lokomotiv Plovdiv x Dunav Ruse (2018-04-01)
- placar diferente na matriz da Wikipédia — Dunav Ruse x SFC Etar Veliko Tarnovo: ogol 0-0; Wikipédia 0-0, 1-0
- placar diferente na matriz da Wikipédia — SFC Etar Veliko Tarnovo x Lokomotiv Plovdiv: ogol 1-2; Wikipédia 1-2, 1-1
- placar diferente na matriz da Wikipédia — SFC Etar Veliko Tarnovo x Septemvri Sofia: ogol 3-3; Wikipédia 3-3, 4-2
- placar diferente na matriz da Wikipédia — Lokomotiv Plovdiv x Dunav Ruse: ogol 2-1; Wikipédia 2-1, 2-2
- placar diferente na matriz da Wikipédia — Lokomotiv Plovdiv x Septemvri Sofia: ogol 1-0; Wikipédia 1-0, 0-2
- placar diferente na matriz da Wikipédia — Septemvri Sofia x Lokomotiv Plovdiv: ogol 3-1; Wikipédia 3-1, 0-0
- placar diferente na matriz da Wikipédia — Dunav Ruse x Lokomotiv Plovdiv: ogol 2-2; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Dunav Ruse x Septemvri Sofia: ogol 0-1; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — SFC Etar Veliko Tarnovo x Dunav Ruse: ogol 0-2; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — Lokomotiv Plovdiv x SFC Etar Veliko Tarnovo: ogol 2-0; Wikipédia 1-0

### 2018/19

- 12 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Lokomotiv Plovdiv x Dunav Ruse (2019-03-29)
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Lokomotiv Plovdiv x Septemvri Sofia: ogol 0-2; Wikipédia 0-2, 1-2
- placar diferente na matriz da Wikipédia — Dunav Ruse x Lokomotiv Plovdiv: ogol 1-0; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Dunav Ruse x Slavia Sofia: ogol 1-1; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Dunav Ruse x Septemvri Sofia: ogol 2-0; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Lokomotiv Plovdiv x Dunav Ruse: ogol 4-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Lokomotiv Plovdiv x Slavia Sofia: ogol 2-4; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Slavia Sofia x Dunav Ruse: ogol 2-0; Wikipédia 3-5
- placar diferente na matriz da Wikipédia — Slavia Sofia x Septemvri Sofia: ogol 3-1; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Septemvri Sofia x Dunav Ruse: ogol 2-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Septemvri Sofia x Lokomotiv Plovdiv: ogol 1-3; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Septemvri Sofia x Slavia Sofia: ogol 1-2; Wikipédia 3-2
- Vereya não está na temporada seguinte, mas não caiu: expulso da liga pela federação em 07/05/2019, depois de um aviso da UEFA (Wikipédia: "BFU expels a club from the First League"); expulsão não é queda (D-18)
- rebaixados (Septemvri Sofia) diferentes da marca da Wikipédia (Vereya)

### 2019/20

- 4 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Botev Plovdiv x Botev Vratsa (2020-06-20)
- SFC Etar Veliko Tarnovo x Vitosha Bistritsa (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Tsarsko Selo Sofia x Cherno More Varna (grupo de rebaixamento): o ogol não tem o jogo; entra 1-4 pela matriz da Wikipédia, sem data
- placar diferente na matriz da Wikipédia — Arda Kardzhali x Botev Plovdiv: ogol 0-0; Wikipédia 0-0, 1-0
- placar diferente na matriz da Wikipédia — Botev Plovdiv x Botev Vratsa: ogol 0-1; Wikipédia 0-1, 3-2
- placar diferente na matriz da Wikipédia — Botev Vratsa x Arda Kardzhali: ogol 3-1; Wikipédia 3-1, 0-0
- placar diferente na matriz da Wikipédia — Dunav Ruse x Botev Vratsa: ogol 0-0; Wikipédia 0-0, 1-3
- placar diferente na matriz da Wikipédia — Dunav Ruse x Tsarsko Selo Sofia: ogol 3-1; Wikipédia 3-1, 1-0
- placar diferente na matriz da Wikipédia — Tsarsko Selo Sofia x Botev Vratsa: ogol 3-0; Wikipédia 3-0, 0-3
- rebaixados (Dunav Ruse, Vitosha Bistritsa) diferentes da marca da Wikipédia (Vitosha Bistritsa)

### 2020/21

- 12 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Botev Vratsa x SFC Etar Veliko Tarnovo (2021-05-03)
- Cherno More Varna x Tsarsko Selo Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 3-3 pela matriz da Wikipédia, sem data
- Cherno More Varna x Levski Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- Cherno More Varna x Botev Plovdiv (grupo de rebaixamento): o ogol não tem o jogo; entra 3-1 pela matriz da Wikipédia, sem data
- Tsarsko Selo Sofia x Cherno More Varna (grupo de rebaixamento): o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Tsarsko Selo Sofia x Levski Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- Tsarsko Selo Sofia x Botev Plovdiv (grupo de rebaixamento): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Levski Sofia x Cherno More Varna (grupo de rebaixamento): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- Levski Sofia x Tsarsko Selo Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Levski Sofia x Botev Plovdiv (grupo de rebaixamento): o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- Botev Plovdiv x Cherno More Varna (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Botev Plovdiv x Tsarsko Selo Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 5-0 pela matriz da Wikipédia, sem data
- Botev Plovdiv x Levski Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- placar diferente na matriz da Wikipédia — Botev Vratsa x SFC Etar Veliko Tarnovo: ogol 5-1; Wikipédia 5-1, 2-0
- placar diferente na matriz da Wikipédia — Botev Vratsa x Montana: ogol 2-0; Wikipédia 2-0, 1-0
- placar diferente na matriz da Wikipédia — Botev Vratsa x Slavia Sofia: ogol 1-2; Wikipédia 1-2, 1-1
- placar diferente na matriz da Wikipédia — SFC Etar Veliko Tarnovo x Botev Vratsa: ogol 0-0; Wikipédia 0-0, 2-0
- placar diferente na matriz da Wikipédia — SFC Etar Veliko Tarnovo x Montana: ogol 0-0; Wikipédia 0-0, 1-2
- placar diferente na matriz da Wikipédia — SFC Etar Veliko Tarnovo x Slavia Sofia: ogol 1-1; Wikipédia 1-1, 0-3
- placar diferente na matriz da Wikipédia — Montana x Botev Vratsa: ogol 0-1; Wikipédia 0-1, 1-1
- placar diferente na matriz da Wikipédia — Montana x Slavia Sofia: ogol 2-1; Wikipédia 2-1, 0-2
- placar diferente na matriz da Wikipédia — Slavia Sofia x Botev Vratsa: ogol 0-2; Wikipédia 0-2, 2-0
- placar diferente na matriz da Wikipédia — Slavia Sofia x SFC Etar Veliko Tarnovo: ogol 0-0; Wikipédia 0-0, 0-2
- placar diferente na matriz da Wikipédia — Slavia Sofia x Montana: ogol 2-1; Wikipédia 2-1, 1-1

### 2021/22

- 12 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Pirin Blagoevgrad x Tsarsko Selo Sofia (2022-04-18)
- Lokomotiv Plovdiv x Beroe Stara Zagora (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Lokomotiv Plovdiv x CSKA 1948 (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Lokomotiv Plovdiv x Arda Kardzhali (grupo de rebaixamento): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Beroe Stara Zagora x Lokomotiv Plovdiv (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Beroe Stara Zagora x CSKA 1948 (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Beroe Stara Zagora x Arda Kardzhali (grupo de rebaixamento): o ogol não tem o jogo; entra 2-2 pela matriz da Wikipédia, sem data
- CSKA 1948 x Lokomotiv Plovdiv (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- CSKA 1948 x Beroe Stara Zagora (grupo de rebaixamento): o ogol não tem o jogo; entra 2-2 pela matriz da Wikipédia, sem data
- CSKA 1948 x Arda Kardzhali (grupo de rebaixamento): o ogol não tem o jogo; entra 5-1 pela matriz da Wikipédia, sem data
- Arda Kardzhali x Lokomotiv Plovdiv (grupo de rebaixamento): o ogol não tem o jogo; entra 4-4 pela matriz da Wikipédia, sem data
- Arda Kardzhali x Beroe Stara Zagora (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Arda Kardzhali x CSKA 1948 (grupo de rebaixamento): o ogol não tem o jogo; entra 3-6 pela matriz da Wikipédia, sem data
- placar diferente na matriz da Wikipédia — Botev Vratsa x Lokomotiv Sofia: ogol 2-2; Wikipédia 2-2, 1-1
- placar diferente na matriz da Wikipédia — Botev Vratsa x Pirin Blagoevgrad: ogol 0-3; Wikipédia 0-3, 0-1
- placar diferente na matriz da Wikipédia — Lokomotiv Sofia x Pirin Blagoevgrad: ogol 2-1; Wikipédia 2-1, 1-0
- placar diferente na matriz da Wikipédia — Lokomotiv Sofia x Tsarsko Selo Sofia: ogol 2-1; Wikipédia 2-1, 0-0
- placar diferente na matriz da Wikipédia — Pirin Blagoevgrad x Botev Vratsa: ogol 3-1; Wikipédia 3-1, 3-5
- placar diferente na matriz da Wikipédia — Pirin Blagoevgrad x Tsarsko Selo Sofia: ogol 2-1; Wikipédia 2-1, 0-2
- placar diferente na matriz da Wikipédia — Tsarsko Selo Sofia x Botev Vratsa: ogol 1-2; Wikipédia 1-2, 1-1
- placar diferente na matriz da Wikipédia — Tsarsko Selo Sofia x Lokomotiv Sofia: ogol 2-0; Wikipédia 2-0, 1-1
- placar diferente na matriz da Wikipédia — Tsarsko Selo Sofia x Pirin Blagoevgrad: ogol 1-0; Wikipédia 1-0, 3-0

### 2022/23

- 15 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Pirin Blagoevgrad x Hebar Pazardzhik (2023-05-12)
- Arda Kardzhali x Botev Plovdiv (grupo de rebaixamento): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- Arda Kardzhali x Lokomotiv Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Arda Kardzhali x Slavia Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 3-2 pela matriz da Wikipédia, sem data
- Botev Plovdiv x Arda Kardzhali (grupo de rebaixamento): o ogol não tem o jogo; entra 0-3 pela matriz da Wikipédia, sem data
- Botev Plovdiv x Lokomotiv Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- Botev Plovdiv x Slavia Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Lokomotiv Sofia x Arda Kardzhali (grupo de rebaixamento): o ogol não tem o jogo; entra 1-3 pela matriz da Wikipédia, sem data
- Lokomotiv Sofia x Botev Plovdiv (grupo de rebaixamento): o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- Lokomotiv Sofia x Slavia Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Slavia Sofia x Arda Kardzhali (grupo de rebaixamento): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Slavia Sofia x Botev Plovdiv (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Slavia Sofia x Lokomotiv Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- placar diferente na matriz da Wikipédia — Beroe Stara Zagora x Pirin Blagoevgrad: ogol 1-0; Wikipédia 1-0, 1-1
- placar diferente na matriz da Wikipédia — Beroe Stara Zagora x Septemvri Sofia: ogol 1-2; Wikipédia 1-2, 2-0
- placar diferente na matriz da Wikipédia — Beroe Stara Zagora x Spartak Varna: ogol 3-1; Wikipédia 3-1, 1-1
- placar diferente na matriz da Wikipédia — Botev Vratsa x Hebar Pazardzhik: ogol 0-0; Wikipédia 0-0, 2-3
- placar diferente na matriz da Wikipédia — Botev Vratsa x Spartak Varna: ogol 1-0; Wikipédia 1-0, 1-1
- placar diferente na matriz da Wikipédia — Cherno More Varna x Botev Vratsa: ogol 2-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Hebar Pazardzhik x Beroe Stara Zagora: ogol 1-1; Wikipédia 1-1, 3-1
- placar diferente na matriz da Wikipédia — Hebar Pazardzhik x Septemvri Sofia: ogol 1-3; Wikipédia 1-3, 3-1
- placar diferente na matriz da Wikipédia — Pirin Blagoevgrad x Botev Vratsa: ogol 2-1; Wikipédia 2-1, 2-0
- placar diferente na matriz da Wikipédia — Pirin Blagoevgrad x Hebar Pazardzhik: ogol 2-0; Wikipédia 2-0, 2-1
- placar diferente na matriz da Wikipédia — Pirin Blagoevgrad x Spartak Varna: ogol 3-1; Wikipédia 3-1, 2-0
- placar diferente na matriz da Wikipédia — Septemvri Sofia x Botev Vratsa: ogol 1-1; Wikipédia 1-1, 3-1
- placar diferente na matriz da Wikipédia — Septemvri Sofia x Pirin Blagoevgrad: ogol 0-1; Wikipédia 0-1, 2-0
- placar diferente na matriz da Wikipédia — Spartak Varna x Hebar Pazardzhik: ogol 0-1; Wikipédia 0-1, 2-1
- placar diferente na matriz da Wikipédia — Spartak Varna x Septemvri Sofia: ogol 2-0; Wikipédia 2-0, 1-0

### 2023/24

- 15 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Pirin Blagoevgrad x Botev Vratsa (2024-04-26)
- Arda Kardzhali x Botev Plovdiv (grupo de rebaixamento): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- Arda Kardzhali x CSKA 1948 (grupo de rebaixamento): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Arda Kardzhali x Slavia Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 3-1 pela matriz da Wikipédia, sem data
- Botev Plovdiv x Arda Kardzhali (grupo de rebaixamento): o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Botev Plovdiv x CSKA 1948 (grupo de rebaixamento): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Botev Plovdiv x Slavia Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- CSKA 1948 x Arda Kardzhali (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- CSKA 1948 x Botev Plovdiv (grupo de rebaixamento): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- CSKA 1948 x Slavia Sofia (grupo de rebaixamento): o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- Slavia Sofia x Arda Kardzhali (grupo de rebaixamento): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Slavia Sofia x Botev Plovdiv (grupo de rebaixamento): o ogol não tem o jogo; entra 3-1 pela matriz da Wikipédia, sem data
- Slavia Sofia x CSKA 1948 (grupo de rebaixamento): o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- placar diferente na matriz da Wikipédia — Beroe Stara Zagora x SFC Etar Veliko Tarnovo: ogol 0-0; Wikipédia 0-0, 3-0
- placar diferente na matriz da Wikipédia — Beroe Stara Zagora x Lokomotiv Sofia: ogol 0-1; Wikipédia 0-1, 0-3
- placar diferente na matriz da Wikipédia — Beroe Stara Zagora x Pirin Blagoevgrad: ogol 0-0; Wikipédia 0-0, 2-0
- placar diferente na matriz da Wikipédia — Botev Vratsa x Hebar Pazardzhik: ogol 3-2; Wikipédia 3-2, 1-0
- placar diferente na matriz da Wikipédia — SFC Etar Veliko Tarnovo x Botev Vratsa: ogol 2-1; Wikipédia 2-1, 1-1
- placar diferente na matriz da Wikipédia — SFC Etar Veliko Tarnovo x Lokomotiv Sofia: ogol 1-2; Wikipédia 1-2, 1-1
- placar diferente na matriz da Wikipédia — Hebar Pazardzhik x Beroe Stara Zagora: ogol 1-0; Wikipédia 1-0, 0-1
- placar diferente na matriz da Wikipédia — Hebar Pazardzhik x SFC Etar Veliko Tarnovo: ogol 3-0; Wikipédia 3-0, 3-1
- placar diferente na matriz da Wikipédia — Hebar Pazardzhik x Lokomotiv Sofia: ogol 0-1; Wikipédia 0-1, 0-2
- placar diferente na matriz da Wikipédia — Lokomotiv Sofia x Botev Vratsa: ogol 1-0; Wikipédia 1-0, 1-1
- placar diferente na matriz da Wikipédia — Lokomotiv Sofia x Pirin Blagoevgrad: ogol 2-0; Wikipédia 2-0, 1-0
- placar diferente na matriz da Wikipédia — Pirin Blagoevgrad x Botev Vratsa: ogol 0-1; Wikipédia 0-1, 1-2
- placar diferente na matriz da Wikipédia — Pirin Blagoevgrad x SFC Etar Veliko Tarnovo: ogol 2-1; Wikipédia 2-1, 2-2
- placar diferente na matriz da Wikipédia — Pirin Blagoevgrad x Hebar Pazardzhik: ogol 1-1; Wikipédia 1-1, 0-0
- 1 jogo com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Cherno More Varna x Krumovgrad (2024-05-25, 21:00 no ogol)

### 2024/25

- 29 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Slavia Sofia x Hebar Pazardzhik (2025-04-25)
- placar diferente na matriz da Wikipédia — Botev Vratsa x Krumovgrad: ogol 0-0; Wikipédia 0-0, 1-0
- placar diferente na matriz da Wikipédia — Botev Vratsa x Septemvri Sofia: ogol 2-0; Wikipédia 2-0, 3-2
- placar diferente na matriz da Wikipédia — Botev Vratsa x Slavia Sofia: ogol 3-2; Wikipédia 3-2, 2-1
- placar diferente na matriz da Wikipédia — CSKA 1948 x Botev Vratsa: ogol 1-0; Wikipédia 1-0, 0-1
- placar diferente na matriz da Wikipédia — CSKA 1948 x Hebar Pazardzhik: ogol 1-3; Wikipédia 1-3, 0-0
- placar diferente na matriz da Wikipédia — CSKA 1948 x Krumovgrad: ogol 4-1; Wikipédia 4-1, 2-0
- placar diferente na matriz da Wikipédia — Hebar Pazardzhik x Botev Vratsa: ogol 1-1; Wikipédia 1-1, 1-0
- placar diferente na matriz da Wikipédia — Hebar Pazardzhik x Krumovgrad: ogol 0-0; Wikipédia 0-0, 1-3
- placar diferente na matriz da Wikipédia — Hebar Pazardzhik x Lokomotiv Plovdiv: ogol 0-0; Wikipédia 0-0, 1-2
- placar diferente na matriz da Wikipédia — Krumovgrad x Lokomotiv Plovdiv: ogol 0-0; Wikipédia 0-0, 0-4
- placar diferente na matriz da Wikipédia — Krumovgrad x Septemvri Sofia: ogol 2-0; Wikipédia 2-0, 1-2
- placar diferente na matriz da Wikipédia — Krumovgrad x Slavia Sofia: ogol 1-0; Wikipédia 1-0, 0-1
- placar diferente na matriz da Wikipédia — Lokomotiv Plovdiv x Botev Vratsa: ogol 1-0; Wikipédia 1-0, 1-3
- placar diferente na matriz da Wikipédia — Lokomotiv Plovdiv x CSKA 1948: ogol 0-2; Wikipédia 0-2, 0-1
- placar diferente na matriz da Wikipédia — Lokomotiv Sofia x Botev Vratsa: ogol 0-1; Wikipédia 0-1, 3-0
- ... e mais 10 pares com placar diferente na matriz da Wikipédia

### 2025/26

- 28 jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: Spartak Varna x Beroe Stara Zagora (2026-04-24)
- Lokomotiv Plovdiv x Botev Plovdiv (2025-11-01): DA no ogol; fica 0-4 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Beroe Stara Zagora x Montana: ogol 1-1; Wikipédia 1-1, 2-2
- placar diferente na matriz da Wikipédia — Beroe Stara Zagora x Septemvri Sofia: ogol 0-0; Wikipédia 0-0, 0-1
- placar diferente na matriz da Wikipédia — Beroe Stara Zagora x Slavia Sofia: ogol 0-3; Wikipédia 0-3, 3-0
- placar diferente na matriz da Wikipédia — Botev Vratsa x Beroe Stara Zagora: ogol 0-0; Wikipédia 0-0, 3-0
- placar diferente na matriz da Wikipédia — Botev Vratsa x Montana: ogol 0-0; Wikipédia 0-0, 1-0
- placar diferente na matriz da Wikipédia — Botev Vratsa x Septemvri Sofia: ogol 2-1; Wikipédia 2-1, 1-1
- placar diferente na matriz da Wikipédia — Botev Vratsa x Spartak Varna: ogol 2-0; Wikipédia 2-0, 2-1
- placar diferente na matriz da Wikipédia — Dobrudzha Dobrich x Beroe Stara Zagora: ogol 1-0; Wikipédia 1-0, 0-1
- placar diferente na matriz da Wikipédia — Dobrudzha Dobrich x Botev Vratsa: ogol 0-2; Wikipédia 0-2, 1-2
- placar diferente na matriz da Wikipédia — Dobrudzha Dobrich x Lokomotiv Sofia: ogol 2-2; Wikipédia 2-2, 0-3
- placar diferente na matriz da Wikipédia — Lokomotiv Sofia x Beroe Stara Zagora: ogol 2-1; Wikipédia 2-1, 1-1
- placar diferente na matriz da Wikipédia — Lokomotiv Sofia x Botev Vratsa: ogol 0-1; Wikipédia 0-1, 2-2
- placar diferente na matriz da Wikipédia — Lokomotiv Sofia x Septemvri Sofia: ogol 3-0; Wikipédia 3-0, 1-1
- placar diferente na matriz da Wikipédia — Lokomotiv Sofia x Slavia Sofia: ogol 1-1; Wikipédia 1-1, 2-0
- placar diferente na matriz da Wikipédia — Montana x Lokomotiv Sofia: ogol 1-2; Wikipédia 1-2, 2-2
- ... e mais 14 pares com placar diferente na matriz da Wikipédia

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_bul.py` (identidade 1, Guilherme, 22/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 22/12/2026; nos links vermelhos, o nome que outra temporada liga a um artigo; a deriva de link (o mesmo clube com dois alvos: Vladislav, Ticha, Chernomorets, Vidima-Rakovski, Pirin) está explicada no cadastro.
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os refundados que o ogol junta num código (Chernomorets, Etar, Neftochimic, Pirin), pela regra da temporada e pelas tabelas dela (`FAMILIAS`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`; os nomes da época, nas entradas `epoca:`.

## O que não deu para coletar

- **Datas de 1937/38 a 1998/99:** o ogol não tem os jogos; a Wikipédia só tem a matriz.
- **Datas do mata-mata de 1940/41 a 1947/48 (fora as finais):** a RSSSF e a Wikipédia não dão.
- **Mando no mata-mata em jogo único:** as fontes não dizem; fica a ordem da RSSSF.
- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga búlgara.
