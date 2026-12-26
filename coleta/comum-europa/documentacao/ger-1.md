# Campeonato Alemão (`ger-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/ger-1/pacote/` e do importador `coleta/ger-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/ger-1.md`.

## 1. O que temos

- **Edições:** 124, de 1902/03 a 2025/26.
- **Jogos:** 20303; **gols:** 63752; **gols com autor:** 58206 (91%); **cartões:** 30251; **jogos com estatísticas** (chutes, faltas, escanteios): 7649.
- **Clubes:** 194; **artilheiros:** 63 temporadas com artilheiro (74 linhas, com empates).
- **Classificação final:** 116 temporadas; **rodada a rodada:** 63 temporadas.
- **Tabelas publicadas guardadas para conferência:** 2502 linhas, de 147 tabelas.
- **Observação da competição:** Campeonato alemão desde 1902/03: até 1962/63, ligas regionais e fase final (mata-mata e/ou grupos) entre os campeões regionais (no pacote, a fase final e o campeão oficial); desde 1963/64, a Bundesliga. Não inclui a Alemanha Oriental (DDR-Oberliga) nem os play-offs de rebaixamento (Relegation) contra clubes da 2. Bundesliga.

## 2. Fontes e regras

**Fontes:**

- engsoccerdata (GitHub jalapic/engsoccerdata, licença GPL >= 2): base dos jogos, 1963/64-2024/25;
- football-data.co.uk: de 1993/94 em diante confere o placar; hora (2019/20+), árbitro e estatísticas por time;
- ogol: rodada oficial de cada jogo e conferência de placar; completa as temporadas em que a base falha; calendários guardados em `data/cache/ogol-ger-1/` para os escudos; hora onde faltam a da ESPN e a do football-data (PE-55);
- ESPN (liga `ger.1`, 2001/02+): hora, estádio, público, gols e cartões com minuto e jogador;
- transfermarkt: autores dos gols que faltam (DE-010) e, em 1963/64 e de 1980/81 a 2000/01, a hora do calendário, só para conferir a do ogol (PE-55) e confirmá-la jogo a jogo em 1986/87, 1989/90 e 1991/92 (PE-63); em `data/coleta/ger-1/transfermarkt/`;
- RSSSF: tabela final de cada temporada e lista de artilheiros de cada temporada (com o clube); até 1962/63, os jogos da fase final (tablesd/duit1903.html ... duit1944.html e duithist4763.html) e a lista de campeões (duitchamp.html);
- Wikipédia (en): tabela final de cada temporada (ordem oficial e punições) e lista de campeões (com os gols do artilheiro); até 1962/63, a ficha das partidas com "football box" (estádio, público, árbitro, gols com minuto).

**Regras da importação:** o placar é o da base; cada tabela publicada é comparada com a tabela calculada dos jogos (jogos, V, E, D, gols pró e contra, pontos com a punição). A ordem da classificação final é a oficial (Wikipédia). Gols da ESPN só entram quando a soma bate com o placar. Hora local (Berlim): duas fontes que concordam valem contra uma; sem isso, a da ESPN, depois a do football-data (PE-57); a do ogol só onde as duas faltam, nas temporadas em que ela bate com outra fonte (PE-55, seção abaixo) e, em 1986/87, 1989/90 e 1991/92 (abaixo dos 95%), jogo a jogo onde o transfermarkt dá a mesma hora (PE-63, decisão do Guilherme de 26/12/2026). Rebaixado = clube que não está na 1ª divisão na temporada seguinte. 2 pontos por vitória até 1994/95, 3 a partir de 1995/96. Placar diferente no ogol, no football-data ou na ESPN numa temporada em que as tabelas publicadas fecham com a base é erro da outra fonte e fica só anotado; quando a outra fonte e a tabela publicada concordam contra a base, o placar é corrigido (CORRECOES, TRIBUNAL e INVERTIDOS em `importar.py`, com o motivo).

**Desempate:** para cada temporada, o critério calculado que reproduz a ordem oficial (confronto direto em 0, saldo de gols em 57, média de gols em 6); é ele que ordena a classificação rodada a rodada.

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 181 tabelas fecham com os jogos e 7 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1971/72, 1902/03, 1903/04, 1904/05, 1905/06, 1906/07, 1907/08, 1908/09, 1909/10, 1910/11, 1911/12, 1912/13, 1913/14, 1919/20, 1920/21, 1921/22, 1922/23, 1923/24, 1924/25, 1925/26, 1926/27, 1927/28, 1928/29, 1929/30, 1930/31, 1931/32, 1932/33, 1941/42, 1942/43, 1943/44, 1947/48, 1948/49, 1949/50.
- Temporadas com alguma tabela divergente: 1969/70, 1971/72, 1979/80, 1993/94, 1956/57, 1962/63.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1900s | 54 | 98% | 0% | 0% | 19% | 4% | 28% | 0% | 10% | 0.0 |
| 1910s | 34 | 100% | 0% | 0% | 6% | 6% | 6% | 0% | 1% | 0.0 |
| 1920s | 119 | 100% | 0% | 0% | 7% | 7% | 7% | 0% | 5% | 0.0 |
| 1930s | 415 | 19% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 174 | 66% | 0% | 0% | 14% | 14% | 14% | 0% | 12% | 0.0 |
| 1950s | 221 | 94% | 0% | 0% | 3% | 3% | 3% | 0% | 3% | 0.0 |
| 1960s | 2076 | 100% | 0% | 97% | 0% | 0% | 0% | 0% | 93% | 0.0 |
| 1970s | 3060 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 97% | 0.0 |
| 1980s | 3060 | 100% | 88% | 100% | 0% | 0% | 0% | 0% | 97% | 0.0 |
| 1990s | 3134 | 100% | 96% | 100% | 0% | 0% | 0% | 0% | 98% | 0.0 |
| 2000s | 3060 | 100% | 100% | 100% | 90% | 72% | 20% | 90% | 100% | 3.6 |
| 2010s | 3060 | 100% | 100% | 100% | 100% | 97% | 0% | 100% | 100% | 3.8 |
| 2020s | 1836 | 100% | 100% | 100% | 100% | 84% | 0% | 100% | 100% | 4.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1963/64 a 1964/65: 16 clubes
- 1965/66 a 1990/91: 18 clubes
- 1991/92: 20 clubes
- 1992/93 a 2025/26: 18 clubes
- 1902/03: 6 clubes
- 1903/04: 8 clubes
- 1904/05: 7 clubes
- 1905/06: 8 clubes
- 1906/07: 6 clubes
- 1907/08 a 1908/09: 8 clubes
- 1909/10: 9 clubes
- 1910/11 a 1911/12: 8 clubes
- 1912/13: 7 clubes
- 1913/14: 8 clubes
- 1914/15 a 1918/19:  clubes
- 1919/20: 8 clubes
- 1920/21: 7 clubes
- 1921/22: 8 clubes
- 1922/23: 6 clubes
- 1923/24: 7 clubes
- 1924/25 a 1937/38: 16 clubes
- 1938/39 a 1939/40: 18 clubes
- 1940/41: 20 clubes
- 1941/42: 8 clubes
- 1942/43: 29 clubes
- 1943/44: 31 clubes
- 1944/45 a 1946/47:  clubes
- 1947/48: 14 clubes
- 1948/49: 10 clubes
- 1949/50: 16 clubes
- 1950/51 a 1952/53: 8 clubes
- 1953/54: 6 clubes
- 1954/55 a 1962/63: 9 clubes

**Pontos por vitória:**

- 1963/64 a 1994/95: 2
- 1995/96 a 2025/26: 3
- 1902/03 a 1962/63: 2

**Nome oficial:**

- 1963/64 a 2025/26: Bundesliga
- 1902/03 a 1962/63: Campeonato Alemão

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1902/03: Primeira fase (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1903/04: Primeira fase (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1904/05: Quartas de final (mata_mata, jogo_unico); Fase intermediária (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1905/06: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1906/07: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1907/08: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1908/09: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1909/10: Fase preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1910/11: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1911/12: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1912/13: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1913/14: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1919/20: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1920/21: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1921/22: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1922/23: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1923/24: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1924/25: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1925/26: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1926/27: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1927/28: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1928/29: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1929/30: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1930/31: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1931/32: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1932/33: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1933/34: Fase de grupos (grupos, pontos_corridos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1934/35: Fase de grupos (grupos, pontos_corridos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1935/36: Fase de grupos (grupos, pontos_corridos); Semifinal (mata_mata, jogo_unico); Disputa de 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1936/37: Fase de grupos (grupos, pontos_corridos); Semifinal (mata_mata, jogo_unico); Disputa de 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1937/38: Fase de grupos (grupos, pontos_corridos); Semifinal (mata_mata, jogo_unico); Disputa de 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1938/39: Fase de grupos (grupos, pontos_corridos); Final de grupo (mata_mata, ida_volta); Semifinal (mata_mata, jogo_unico); Disputa de 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1939/40: Fase de grupos (grupos, pontos_corridos); Final de grupo (mata_mata, ida_volta); Semifinal (mata_mata, jogo_unico); Disputa de 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1940/41: Fase de grupos (grupos, pontos_corridos); Final de grupo (mata_mata, ida_volta); Semifinal (mata_mata, jogo_unico); Disputa de 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1941/42: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa de 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1942/43: Fase preliminar (mata_mata, jogo_unico); Eliminatória (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa de 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1943/44: Fase preliminar (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa de 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1947/48: 1ª eliminatória (mata_mata, jogo_unico); 2ª eliminatória (mata_mata, jogo_unico); 3ª eliminatória (mata_mata, jogo_unico); Primeira fase (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1948/49: Eliminatória (mata_mata, jogo_unico); 2ª eliminatória (mata_mata, jogo_unico); Primeira fase (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa de 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1949/50: Primeira fase (mata_mata, jogo_unico); Segunda fase (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1950/51: Fase de grupos (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1951/52: Fase de grupos (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1952/53: Fase de grupos (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1953/54: Fase de grupos (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1954/55: 1ª eliminatória (mata_mata, jogo_unico); 2ª eliminatória (mata_mata, jogo_unico); Fase de grupos (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1955/56: 1ª eliminatória (mata_mata, jogo_unico); 2ª eliminatória (mata_mata, jogo_unico); Fase de grupos (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1956/57: Eliminatória (mata_mata, jogo_unico); Fase de grupos (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1957/58: Eliminatória (mata_mata, jogo_unico); Fase de grupos (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1958/59: Eliminatória (mata_mata, jogo_unico); Fase de grupos (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1959/60: Eliminatória (mata_mata, jogo_unico); Fase de grupos (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1960/61: Eliminatória (mata_mata, jogo_unico); Fase de grupos (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1961/62: Eliminatória (mata_mata, jogo_unico); Fase de grupos (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1962/63: Eliminatória (mata_mata, jogo_unico); Fase de grupos (grupos, pontos_corridos); Final (mata_mata, jogo_unico)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- jogo único; empate com prorrogação e novo jogo: 171 temporadas
- pontos, saldo de gols, gols pró: 57 temporadas
- pontos (2 por vitória), depois média de gols: 21 temporadas
- pontos, média de gols (goal average): 6 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1964/65: Hertha rebaixado por perda da licença; Karlsruhe e Schalke, 15º e 16º, ficaram com a ampliação para 18 clubes
- 1971/72: punições: Arminia Bielefeld -19 pontos; Arminia Bielefeld rebaixado de ofício e sem pontos (escândalo de 1971)
- 1979/80: 3º lugar dividido entre Stuttgart e Kaiserslautern (41 pontos e 75-53 de gols; não havia outro critério)
- 1981/82: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): Bayer 04 Leverkusen x Kickers Offenbach, 1-0 e 2-1 (total 3-1); ficou com a vaga: Bayer 04 Leverkusen (Wikipédia de)
- 1982/83: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): FC Bayer 05 Uerdingen 3-1 FC Schalke 04; FC Schalke 04 1-1 FC Bayer 05 Uerdingen; ficou com a vaga: FC Bayer 05 Uerdingen (Wikipédia de)
- 1983/84: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): MSV Duisburg 0-5 Eintracht Frankfurt; Eintracht Frankfurt 1-1 MSV Duisburg; ficou com a vaga: Eintracht Frankfurt (Wikipédia de)
- 1984/85: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): 1. FC Saarbrücken 2-0 Arminia Bielefeld; Arminia Bielefeld 1-1 1. FC Saarbrücken; ficou com a vaga: 1. FC Saarbrücken (Wikipédia de)
- 1985/86: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): SC Fortuna Köln 2-0 Borussia Dortmund; Borussia Dortmund 3-1 SC Fortuna Köln; Borussia Dortmund 8-0 SC Fortuna Köln; ficou com a vaga: Borussia Dortmund (Wikipédia de)
- 1986/87: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): FC Homburg 3-1 FC St. Pauli; FC St. Pauli 2-1 FC Homburg; ficou com a vaga: FC Homburg (Wikipédia de)
- 1987/88: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): SV Darmstadt 98 3-2 SV Waldhof Mannheim; SV Waldhof Mannheim 2-1 SV Darmstadt 98; SV Waldhof Mannheim 0-0 SV Darmstadt 98 (prorrogação); ficou com a vaga: SV Waldhof Mannheim (Wikipédia de)
- 1988/89: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): Eintracht Frankfurt 2-0 1. FC Saarbrücken; 1. FC Saarbrücken 2-1 Eintracht Frankfurt; ficou com a vaga: Eintracht Frankfurt (Wikipédia de)
- 1989/90: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): 1. FC Saarbrücken 0-1 VfL Bochum; VfL Bochum 1-1 1. FC Saarbrücken; ficou com a vaga: VfL Bochum (Wikipédia de)
- 1990/91: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): FC St. Pauli 1-1 SV Stuttgarter Kickers; SV Stuttgarter Kickers 1-1 FC St. Pauli; SV Stuttgarter Kickers 3-1 FC St. Pauli; ficou com a vaga: SV Stuttgarter Kickers (Wikipédia de)
- 1993/94: punições: Dynamo Dresden -4 pontos
- 1994/95: Dynamo Dresden, 18º, também perdeu a licença
- 1999/00: punições: Eintracht Frankfurt -2 pontos
- 2003/04: punições: Kaiserslautern -3 pontos
- 2008/09: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): Energie Cottbus 0-3 1. FC Nürnberg; 1. FC Nürnberg 2-0 Energie Cottbus; ficou com a vaga: 1. FC Nürnberg (Wikipédia de)
- 2009/10: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): 1. FC Nürnberg 1-0 FC Augsburg; FC Augsburg 0-2 1. FC Nürnberg; ficou com a vaga: 1. FC Nürnberg (Wikipédia de)
- 2010/11: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): Borussia Mönchengladbach 1-0 VfL Bochum; VfL Bochum 1-1 Borussia Mönchengladbach; ficou com a vaga: Borussia Mönchengladbach (Wikipédia de)
- 2011/12: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): Hertha BSC 1-2 Fortuna Düsseldorf; Fortuna Düsseldorf 2-2 Hertha BSC; ficou com a vaga: Fortuna Düsseldorf (Wikipédia de)
- 2012/13: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): TSG 1899 Hoffenheim 3-1 1. FC Kaiserslautern; 1. FC Kaiserslautern 1-2 TSG 1899 Hoffenheim; ficou com a vaga: TSG 1899 Hoffenheim (Wikipédia de)
- 2013/14: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): Hamburger SV 0-0 SpVgg Greuther Fürth; SpVgg Greuther Fürth 1-1 Hamburger SV; ficou com a vaga: Hamburger SV (Wikipédia de)
- 2014/15: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): Hamburger SV 1-1 Karlsruher SC; Karlsruher SC 1-2 Hamburger SV (prorrogação); ficou com a vaga: Hamburger SV (Wikipédia de)
- 2015/16: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): Eintracht Frankfurt 1-1 1. FC Nürnberg; 1. FC Nürnberg 0-1 Eintracht Frankfurt; ficou com a vaga: Eintracht Frankfurt (Wikipédia de)
- 2016/17: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): VfL Wolfsburg 1-0 Eintracht Braunschweig; Eintracht Braunschweig 0-1 VfL Wolfsburg; ficou com a vaga: VfL Wolfsburg (Wikipédia de)
- 2017/18: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): VfL Wolfsburg 3-1 Holstein Kiel; Holstein Kiel 0-1 VfL Wolfsburg; ficou com a vaga: VfL Wolfsburg (Wikipédia de)
- 2018/19: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): VfB Stuttgart 2-2 1. FC Union Berlin; 1. FC Union Berlin 0-0 VfB Stuttgart; ficou com a vaga: 1. FC Union Berlin (Wikipédia de)
- 2019/20: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): Werder Bremen 0-0 1. FC Heidenheim; 1. FC Heidenheim 2-2 Werder Bremen; ficou com a vaga: Werder Bremen (Wikipédia de)
- 2020/21: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): 1. FC Köln 0-1 Holstein Kiel; Holstein Kiel 1-5 1. FC Köln; ficou com a vaga: 1. FC Köln (Wikipédia de)
- 2021/22: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): Hertha BSC 0-1 Hamburger SV; Hamburger SV 0-2 Hertha BSC; ficou com a vaga: Hertha BSC (Wikipédia de)
- 2022/23: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): VfB Stuttgart 3-0 Hamburger SV; Hamburger SV 1-3 VfB Stuttgart; ficou com a vaga: VfB Stuttgart (Wikipédia de)
- 2023/24: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): VfL Bochum 0-3 Fortuna Düsseldorf; Fortuna Düsseldorf 0-3 VfL Bochum (prorrogação); ficou com a vaga: VfL Bochum (Wikipédia de)
- 2024/25: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): 1. FC Heidenheim 2-2 SV Elversberg; SV Elversberg 1-2 1. FC Heidenheim; ficou com a vaga: 1. FC Heidenheim (Wikipédia de)
- 2025/26: Relegation (16º da Bundesliga x 3º da 2. Bundesliga): VfL Wolfsburg 0-0 SC Paderborn 07; SC Paderborn 07 2-1 VfL Wolfsburg (prorrogação); ficou com a vaga: SC Paderborn 07 (Wikipédia de)
- 1903/04: final não jogada: a federação anulou a fase final depois do protesto do Karlsruher FV; sem campeão
- 1914/15: sem campeonato (Primeira Guerra Mundial)
- 1915/16: sem campeonato (Primeira Guerra Mundial)
- 1916/17: sem campeonato (Primeira Guerra Mundial)
- 1917/18: sem campeonato (Primeira Guerra Mundial)
- 1918/19: sem campeonato (Primeira Guerra Mundial)
- 1921/22: título não atribuído: a final entre Hamburger SV e Nürnberg teve dois jogos sem vencedor (2-2 e o segundo interrompido em 1-1); a federação deu o título ao Hamburgo, que renunciou a ele
- 1944/45: sem campeonato (Segunda Guerra Mundial)
- 1945/46: sem campeonato (pós-guerra: só as ligas regionais das zonas de ocupação)
- 1946/47: sem campeonato (pós-guerra: só as ligas regionais das zonas de ocupação)

## 6. Campeões, rebaixados e punições

**Títulos:**

- Bayern de Munique: 35
- Nuremberg: 9
- Borussia Dortmund: 8
- Schalke 04: 7
- Hamburgo: 6
- Borussia Mönchengladbach: 5
- Stuttgart: 5
- Werder Bremen: 4
- Kaiserslautern: 4
- Colônia: 3
- VfB Leipzig: 3
- Greuther Fürth: 3
- Viktoria Berlin: 2
- Hertha Berlin: 2
- Hannover 96: 2
- Dresdner SC: 2
- 1860 Munique: 1
- Eintracht Braunschweig: 1
- Wolfsburg: 1
- Bayer Leverkusen: 1
- Union 92 Berlin: 1
- Freiburger FC: 1
- Phönix Karlsruhe: 1
- Karlsruher FV: 1
- Holstein Kiel: 1
- Fortuna Düsseldorf: 1
- Rapid Viena: 1
- VfR Mannheim: 1
- Rot-Weiss Essen: 1
- Eintracht Frankfurt: 1
- Sem campeão: 1903/04, 1914/15, 1915/16, 1916/17, 1917/18, 1918/19, 1921/22, 1944/45, 1945/46, 1946/47

**Rebaixamentos:** 157 no total; quem mais caiu: Nuremberg (9), Arminia Bielefeld (8), Hertha Berlin (7), Bochum (7), Colônia (7).

**Punições em pontos:**

- 1971/72: Arminia Bielefeld -19
- 1993/94: Dynamo Dresden -4
- 1999/00: Eintracht Frankfurt -2
- 2003/04: Kaiserslautern -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/ger-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Resultados decididos fora de campo (`TRIBUNAL`)

- **1970/71 · Bor. Monchengladbach · Werder Bremen:** [0, 2, 1-1] interrompido aos 88 minutos com a trave quebrada; a DFB deu o 2-0 ao Werder
- **1976/77 · 1. FC Kaiserslautern · Fortuna Dusseldorf:** [0, 2, 0-1] interrompido aos 76 minutos (garrafa atirada da torcida); a DFB deu o 2-0 ao Düsseldorf
- **1992/93 · Bayer 05 Uerdingen · Eintracht Frankfurt:** [2, 0, 2-5] o Frankfurt escalou 4 estrangeiros; a DFB deu o 2-0 ao Uerdingen
- **1994/95 · Eintracht Frankfurt · Bayern Munchen:** [2, 0, 2-5] o Bayern escalou 4 amadores; a DFB deu o 2-0 ao Frankfurt
- **2010/11 · FC St. Pauli · FC Schalke 04:** [0, 2, 0-2] interrompido aos 88 minutos (copo atirado no assistente); a DFB manteve o 0-2

### Nomes de artilheiros acertados (`NOMES_ARTILHEIRO`)

- **AÍLTON Gonçalves da Silva:** Aílton
- **Márcio AMOROSO dos Santos:** Márcio Amoroso
- **Giovane Élber de Souza:** Giovane Élber
- **Thomas CHRISTIANSEN Tarín:** Thomas Christiansen
- **Luca TONI Varchetta:** Luca Toni
- **GRAFITE Edinaldo Batista Libânio:** Grafite
- **Mario GÓMEZ García:** Mario Gómez
- **Harry Edward Kane:** Harry Kane
- **Dirk Jan Klaas Huntelaar:** Klaas-Jan Huntelaar

### Punições que nenhuma tabela usada traz (`PUNICOES`)

- **1971/72 · Arminia Bielefeld:** [-19] perdeu todos os pontos (escândalo da Bundesliga de 1971) e foi rebaixado de ofício (Wikipédia de: Abzug 19; RSSSF: stripped of all points)

### Rebaixamentos fora de campo e casos especiais (observação da edição) (`FORA_DE_CAMPO`)

- **1964/65:** Hertha rebaixado por perda da licença; Karlsruhe e Schalke, 15º e 16º, ficaram com a ampliação para 18 clubes
- **1971/72:** Arminia Bielefeld rebaixado de ofício e sem pontos (escândalo de 1971)
- **1979/80:** 3º lugar dividido entre Stuttgart e Kaiserslautern (41 pontos e 75-53 de gols; não havia outro critério)
- **1994/95:** Dynamo Dresden, 18º, também perdeu a licença

### Observações na classificação final (`OBS_CLASSIF`)

- **1964/65 · Hertha BSC:** rebaixado pela federação, com a licença cassada por pagamentos irregulares a jogadores (terminou em 14º)
- **1964/65 · Karlsruher SC:** rebaixado em campo (15º) e readmitido: a liga passou a 18 clubes depois da cassação do Hertha
- **1964/65 · FC Schalke 04:** rebaixado em campo (16º) e readmitido: a liga passou a 18 clubes depois da cassação do Hertha

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1964/65:** Dortmund x Duisburg em 19/11/1964 (base e ogol); só o transfermarkt dá 14/11 (revisão DE-004). Fica a base: duas fontes contra uma
- **1965/66:** Lothar Emmerich (Dortmund) foi o artilheiro com 31 gols (RSSSF); a lista de campeões da Wikipédia traz 26, que são os gols do 2º colocado
- **1969/70:** Colônia x Werder em 18/03/1970 (base e ogol); só o transfermarkt dá 17/03 (revisão DE-004). Fica a base / a tabela da RSSSF dá ao Bayern uma vitória a mais e ao Rot-Weiß Oberhausen um empate a menos (com 2 gols a menos para o Oberhausen e 2 gols sofridos a menos para o Bayern); a base, o ogol e a tabela da Wikipédia concordam com os jogos: erro da RSSSF
- **1978/79:** Colônia x Braunschweig em 09/02/1979 (base e ogol); só o transfermarkt dá 10/02 (revisão DE-004). Fica a base
- **1979/80:** a tabela da Wikipédia troca as linhas de Stuttgart e Kaiserslautern (os dois com 41 pontos e 75-53 de gols); a da RSSSF fecha com os jogos e dá a ordem
- **1991/92:** a base para em 25/04/1992 (faltam as 4 últimas rodadas da temporada de 20 clubes, depois da reunificação): os 40 jogos entram pelo ogol, e as tabelas da RSSSF e da Wikipédia fecham com o conjunto
- **1993/94:** Dynamo Dresden: 4 pontos a menos (licença); a Wikipédia desconta, a tabela da RSSSF não

## 8. O que não deu para coletar

- **Autores dos gols e cartões antes de 2001/02:** nenhuma fonte em lote traz.
- **Público e estádio antes de 2001/02:** nenhuma fonte em lote.
- **Play-offs de rebaixamento (Relegation) contra clubes da 2. Bundesliga:** ficam de fora (entram com a 2ª divisão).
- **Ligas regionais de 1902/03 a 1962/63** (só a fase final entra) e a **DDR-Oberliga**: ficam para depois.
- **Era antiga, além da fase final:** artilheiros, e gols com autor fora das partidas com ficha na Wikipédia.
- **Zonas europeias:** a classificação rodada a rodada marca só título e rebaixamento.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Autores dos gols: RSSSF (1963/64-1998/99, só os jogos em que a soma fecha, cerca de 97%), ficha do ogol (1999/00, 2000/01 e os jogos em que a ESPN falta ou não fecha) e ESPN (2001/02+). Os jogos que nenhuma das três fecha ficam sem autor; cartões só pela ESPN.
- Era antiga (1902/03-1962/63, em antigo.py): entra só a fase final; as ligas regionais (Oberligen, Gauligen e as ligas de antes) ficam de fora (são outras competições, por região).
- Era antiga: gols com autor só nas partidas com ficha (football box) na Wikipédia, quase sempre a final; não há lista de artilheiros da fase final.
- Era antiga: a classificação final é o campeão, o vice e depois a fase alcançada (na mesma fase, posição no grupo e campanha); não existe classificação oficial além do campeão e do vice.
- Hora local de Berlim (PE-T1): de 2001/02 em diante, a da ESPN e a do football-data, na ordem da PE-57. De 1980/81 a 2000/01 entra a hora do ogol (PE-55), conferida com o calendário do transfermarkt (de 95,7% a 99,3% de jogos iguais em cada temporada). Em 1986/87, 1989/90 e 1991/92 o ogol bate com o transfermarkt em 92,2%, 93,2% e 94,8%, abaixo dos 95%, e por isso a hora do ogol entra jogo a jogo, só nos 867 jogos em que o transfermarkt dá a mesma hora (PE-63, decisão do Guilherme de 26/12/2026). Ficam sem hora 101 jogos dessas três temporadas (60 com outra hora no transfermarkt e 41 sem a hora dele) e os 117 jogos das outras temporadas em que o transfermarkt dá outra hora. Antes de 1980/81 não há hora, porque o ogol só tem a hora desconhecida.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Regra D-228 (25/12/2026), intervalo de datas: nenhum jogo da 1ª divisão. Os intervalos da RSSSF estão na 2. Bundesliga 1999/2000 (duit00) e no DFB-Pokal (duit97); nas eras antigas (duit1903 a duit1944 e duithist4763) toda data de jogo é de um dia só.
- Parecer de 26/12/2026: D-247 em 1938/39, 1939/40 e 1940/41 (fase de grupos com grupos de 3 e de 4): quem parou nos grupos segue pelos pontos por jogo, não pela posição no grupo. Nas outras temporadas com grupos do mesmo tamanho segue a posição no grupo. Item 2: 1954/55, 1957/58, 1958/59 e 1961/62 são exceções declaradas da trava de ordem: a ordem é a do grupo da fase final, e os pontos da linha somam a eliminatória. Item 1: o Hertha 1964/65 segue rebaixado (licença cassada por pagamentos irregulares); Karlsruhe e Schalke ficam 'rebaixado em campo e readmitido', porque a liga passou a 18 clubes.

## 10. Arquivos

- Código: `coleta/ger-1/` (`edicoes.py`, `baixar.py`, `importar.py`, leitor da RSSSF); cadastro dos clubes em `coleta/comum-europa/clubes_ger.py`.
- Fontes baixadas: `data/coleta/ger-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-ger-1/`.
- Pacote: `data/coleta/ger-1/pacote/`; relatório: `docs/coleta/ger-1.md`.
- Refazer do zero: `python coleta/ger-1/baixar.py ...` (ver o docstring), `python coleta/ger-1/importar.py`, `python coleta/comum-europa/testar_carga.py ger-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

