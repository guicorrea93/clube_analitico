# Campeonato Suíço (`sui-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/sui-1/pacote/` e do importador `coleta/sui-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/sui-1.md`.

## 1. O que temos

- **Edições:** 127, de 1898/99 a 2025/26.
- **Jogos:** 21965; **gols:** 76273; **gols com autor:** 8232 (11%); **cartões:** 12960; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 66; **artilheiros:** 93 temporadas com artilheiro (102 linhas, com empates).
- **Classificação final:** 127 temporadas; **rodada a rodada:** 89 temporadas.
- **Tabelas publicadas guardadas para conferência:** 3199 linhas, de 210 tabelas.
- **Observação da competição:** Os 127 títulos que a federação (ASF/SFV) reconhece, desde 1898/99 (Serie A, Nationalliga, Nationalliga A, Super League). Não inclui 1897/98 (não oficial) nem 1922/23 (título não dado). Até 1932/33, grupos regionais e fase final; de 1987/88 a 2002/03, o grupo de acesso e rebaixamento com clubes da 2ª divisão fica de fora. O Vaduz, de Liechtenstein, joga a liga suíça.

## 2. Fontes e regras

**Fontes:**

- RSSSF: página de cada temporada (base dos jogos até 1932/33, com data), lista de campeões e de artilheiros;
- Wikipédia (en): tabelas (ordem oficial, punições, pontos de partida dos grupos finais) e matriz de resultados;
- ogol (zerozero): base dos jogos desde 1933/34, com data, hora e rodada; calendários em `data/cache/ogol-sui-1/`;
- football-data (hora, conferência) e ESPN (autores dos gols e cartões), nas temporadas que cobrem.

**Regras da importação:** cada tabela publicada é comparada com a tabela calculada dos jogos. A ordem da classificação final é a oficial (até 1932/33: o grupo final ou a final, depois a posição no grupo regional; com grupos finais, o grupo do título, depois o de rebaixamento, depois a fase regular). Pontos 2-1-0 até 1994/95 e 3-1-0 depois. Rebaixado = clube que não está na 1ª divisão na temporada seguinte (antes de 1923/24, a marca da tabela). O grupo de acesso e rebaixamento com clubes da 2ª divisão (1987/88 a 2002/03) fica de fora.

**Desempate:** o critério calculado que reproduz a ordem oficial (média de gols em 146 tabelas, saldo em 86, confronto direto em 8).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 261 tabelas fecham com os jogos e 63 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1898/99, 1900/01, 1908/09, 1971/72, 1978/79, 2011/12.
- Temporadas com alguma tabela divergente: 1899/00, 1900/01, 1901/02, 1902/03, 1903/04, 1904/05, 1905/06, 1906/07, 1908/09, 1909/10, 1910/11, 1911/12, 1912/13, 1913/14, 1914/15, 1915/16, 1916/17, 1917/18, 1918/19, 1919/20, 1920/21, 1921/22, 1923/24, 1924/25, 1925/26, 1926/27, 1927/28, 1928/29, 1931/32, 1932/33, 1938/39, 1971/72, 1978/79, 1996/97, 2011/12.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1890s | 32 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1900s | 710 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1910s | 1428 | 99% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1920s | 1899 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1930s | 1716 | 100% | 67% | 67% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 1772 | 100% | 100% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 1822 | 100% | 100% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 1824 | 100% | 100% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 1883 | 100% | 71% | 98% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 2187 | 100% | 100% | 92% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 1880 | 100% | 100% | 56% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 1806 | 100% | 90% | 94% | 37% | 0% | 0% | 0% | 33% | 1.6 |
| 2010s | 1782 | 100% | 100% | 100% | 97% | 45% | 0% | 0% | 63% | 2.9 |
| 2020s | 1224 | 100% | 100% | 95% | 85% | 79% | 0% | 0% | 83% | 4.1 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1898/99: 9 clubes
- 1899/00: 7 clubes
- 1900/01: 10 clubes
- 1901/02: 14 clubes
- 1902/03 a 1903/04: 15 clubes
- 1904/05: 16 clubes
- 1905/06: 15 clubes
- 1906/07: 16 clubes
- 1907/08 a 1908/09: 15 clubes
- 1909/10: 19 clubes
- 1910/11: 21 clubes
- 1911/12 a 1913/14: 23 clubes
- 1914/15: 16 clubes
- 1915/16: 21 clubes
- 1916/17 a 1917/18: 23 clubes
- 1918/19 a 1921/22: 24 clubes
- 1923/24 a 1929/30: 27 clubes
- 1930/31: 33 clubes
- 1931/32: 19 clubes
- 1932/33: 17 clubes
- 1933/34: 16 clubes
- 1934/35 a 1935/36: 14 clubes
- 1936/37: 13 clubes
- 1937/38 a 1940/41: 12 clubes
- 1941/42 a 1975/76: 14 clubes
- 1976/77 a 1978/79: 12 clubes
- 1979/80 a 1980/81: 14 clubes
- 1981/82 a 1986/87: 16 clubes
- 1987/88 a 2002/03: 12 clubes
- 2003/04 a 2022/23: 10 clubes
- 2023/24 a 2025/26: 12 clubes

**Pontos por vitória:**

- 1898/99 a 1994/95: 2
- 1995/96 a 2025/26: 3

**Nome oficial:**

- 1898/99 a 1930/31: Serie A
- 1931/32 a 1943/44: Nationalliga
- 1944/45 a 2002/03: Nationalliga A
- 2003/04 a 2025/26: Super League

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1898/99: Fase regional (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1899/00: Grupos (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1900/01: Grupos (grupos, pontos_corridos); Desempate da final (mata_mata, jogo_unico)
- 1901/02: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos)
- 1902/03: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos)
- 1903/04: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1904/05: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1905/06: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1906/07: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1907/08: Grupos (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1908/09: Grupos (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1909/10: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos)
- 1910/11: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1911/12: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1912/13: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos)
- 1913/14: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos)
- 1914/15: Grupos (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1915/16: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1916/17: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos)
- 1917/18: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos)
- 1918/19: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos)
- 1919/20: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1920/21: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1921/22: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1923/24: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1924/25: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1925/26: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos); Desempate da final (mata_mata, jogo_unico)
- 1926/27: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1927/28: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos); Grupo dos segundos (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1928/29: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos)
- 1929/30: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos)
- 1930/31: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1931/32: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico); Desempate da final (mata_mata, jogo_unico)
- 1932/33: Grupos (grupos, pontos_corridos); Grupo final (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico); Desempate da final (mata_mata, jogo_unico)
- 1941/42: Liga (liga, pontos_corridos); Desempate da final (mata_mata, jogo_unico)
- 1956/57: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1957/58: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1966/67: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1967/68: Fase regular (liga, pontos_corridos); Desempate da final (grupos, pontos_corridos)
- 1970/71: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico); Desempate da final (mata_mata, jogo_unico)
- 1976/77: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Desempate da final (mata_mata, jogo_unico)
- 1977/78: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1978/79: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1979/80: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1983/84: Liga (liga, pontos_corridos); Desempate da final (mata_mata, jogo_unico)
- 1987/88: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1988/89: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1989/90: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1990/91: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1991/92: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1992/93: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1993/94: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1994/95: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1995/96: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1996/97: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1997/98: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1998/99: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1999/00: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2000/01: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2001/02: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2002/03: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, média de gols (goal average): 88 temporadas
- pontos, saldo de gols: 84 temporadas
- jogo único; empate, jogo extra: 37 temporadas
- pontos, confronto direto, saldo de gols: 7 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1902/03: 2º lugar dividido entre Zürich e FC Neuchâtel (empatados no grupo final; o jogo entre eles não foi disputado; RSSSF zwit1903)
- 1904/05: 2º lugar dividido entre La Chaux-de-Fonds e Young Boys (empatados com 1 ponto no grupo final; RSSSF zwit1905)
- 1995/96: punições: Grasshopper +22 pontos; Sion +21 pontos; Neuchâtel Xamax +21 pontos; Aarau +14 pontos; Luzern +20 pontos; Basel +15 pontos; Servette +14 pontos; St. Gallen +14 pontos
- 1996/97: punições: Sion +19 pontos; Neuchâtel Xamax +22 pontos; Grasshopper +20 pontos; Lausanne-Sport +17 pontos; Aarau +18 pontos; St. Gallen +14 pontos; Zürich +14 pontos; Basel +13 pontos
- 1997/98: punições: Grasshopper +23 pontos; Servette +20 pontos; Lausanne-Sport +21 pontos; Zürich +15 pontos; Sion +15 pontos; St. Gallen +15 pontos; Aarau +18 pontos; Luzern +15 pontos
- 1998/99: punições: Servette +22 pontos; Grasshopper +19 pontos; Lausanne-Sport +19 pontos; Zürich +19 pontos; Basel +14 pontos; Neuchâtel Xamax +16 pontos; Luzern +14 pontos; St. Gallen +14 pontos
- 1999/00: punições: St. Gallen +23 pontos; Lausanne-Sport +18 pontos; Basel +19 pontos; Grasshopper +17 pontos; Luzern +14 pontos; Servette +14 pontos; Neuchâtel Xamax +14 pontos; Yverdon-Sport +15 pontos
- 2000/01: punições: Grasshopper +18 pontos; Lugano +21 pontos; St. Gallen +20 pontos; Basel +17 pontos; Servette +17 pontos; Lausanne-Sport +18 pontos; Sion +16 pontos; Zürich +16 pontos
- 2001/02: punições: Basel +22 pontos; Grasshopper +19 pontos; Lugano +19 pontos; Servette +17 pontos; Zürich +15 pontos; St. Gallen +18 pontos; Young Boys +16 pontos; Sion +17 pontos
- 2002/03: punições: Luzern -2 pontos; Grasshopper +25 pontos; Basel +24 pontos; Neuchâtel Xamax +16 pontos; Young Boys +15 pontos; Zürich +16 pontos; Servette +15 pontos; Thun +16 pontos; Wil +16 pontos
- 2004/05: punições: Servette -3 pontos
- 2011/12: punições: Sion -36 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Grasshopper: 26
- Basel: 21
- Young Boys: 17
- Servette: 17
- Zürich: 13
- Lausanne-Sport: 7
- Winterthur: 3
- Aarau: 3
- Neuchâtel Xamax: 3
- Lugano: 3
- La Chaux-de-Fonds: 3
- St. Gallen: 2
- Sion: 2
- Anglo-American Zürich: 1
- Brühl St. Gallen: 1
- Étoile-Sporting: 1
- Biel-Bienne: 1
- Bellinzona: 1
- Luzern: 1
- Thun: 1

**Rebaixamentos:** 187 no total; quem mais caiu: Luzern (11), La Chaux-de-Fonds (8), Winterthur (8), St. Gallen (8), Neuchâtel Xamax (7).

**Punições em pontos:**

- 1976/77: Basel -16
- 1976/77: Servette -17
- 1976/77: Zürich -15
- 1976/77: Grasshopper -11
- 1976/77: Neuchâtel Xamax -13
- 1976/77: Young Boys -12
- 1976/77: Lausanne-Sport -11
- 1976/77: Chênois -10
- 1976/77: Sion -9
- 1976/77: St. Gallen -8
- 1976/77: Winterthur -3
- 1976/77: Bellinzona -4
- 1977/78: Grasshopper -17
- 1977/78: Servette -16
- 1977/78: Basel -14
- 1977/78: Lausanne-Sport -15
- 1977/78: Zürich -14
- 1977/78: Sion -10
- 1977/78: Young Boys -9
- 1977/78: Chênois -9
- 1977/78: St. Gallen -8
- 1977/78: Neuchâtel Xamax -9
- 1977/78: Étoile Carouge -6
- 1977/78: Young Fellows Juventus -2
- 1978/79: Servette -15
- 1978/79: Zürich -16
- 1978/79: Grasshopper -13
- 1978/79: St. Gallen -13
- 1978/79: Young Boys -13
- 1978/79: Basel -13
- 1978/79: Chênois -11
- 1978/79: Sion -5
- 1978/79: Chiasso -6
- 1978/79: Lausanne-Sport -7
- 1978/79: Neuchâtel Xamax -12
- 1978/79: Nordstern Basel -6
- 1979/80: Basel -18
- 1979/80: Grasshopper -18
- 1979/80: Servette -19
- 1979/80: Zürich -15
- 1979/80: Sion -15
- 1979/80: Luzern -16
- 1987/88: Neuchâtel Xamax -15
- 1987/88: Servette -11
- 1987/88: Aarau -12
- 1987/88: Grasshopper -15
- 1987/88: Luzern -11
- 1987/88: St. Gallen -11
- 1987/88: Lausanne-Sport -11
- 1987/88: Young Boys -13
- 1988/89: Luzern -14
- 1988/89: Grasshopper -13
- 1988/89: Sion -12
- 1988/89: Wettingen -12
- 1988/89: Young Boys -11
- 1988/89: Neuchâtel Xamax -11
- 1988/89: Bellinzona -12
- 1988/89: Servette -11
- 1989/90: Grasshopper -12
- 1989/90: Lausanne-Sport -11
- 1989/90: Neuchâtel Xamax -13
- 1989/90: Luzern -12
- 1989/90: St. Gallen -14
- 1989/90: Lugano -11
- 1989/90: Young Boys -10
- 1989/90: Sion -11
- 1990/91: Grasshopper -13
- 1990/91: Sion -15
- 1990/91: Neuchâtel Xamax -13
- 1990/91: Lausanne-Sport -13
- 1990/91: Lugano -12
- 1990/91: Young Boys -11
- 1990/91: Servette -12
- 1990/91: Luzern -11
- 1991/92: Sion -14
- 1991/92: Neuchâtel Xamax -12
- 1991/92: Grasshopper -14
- 1991/92: Young Boys -10
- 1991/92: Servette -13
- 1991/92: Lausanne-Sport -15
- 1991/92: Zürich -10
- 1991/92: St. Gallen -11
- 1992/93: Aarau -12
- 1992/93: Young Boys -14
- 1992/93: Servette -13
- 1992/93: Lugano -11
- 1992/93: Zürich -11
- 1992/93: Sion -13
- 1992/93: Neuchâtel Xamax -11
- 1992/93: Lausanne-Sport -12
- 1993/94: Servette -12
- 1993/94: Grasshopper -15
- 1993/94: Sion -15
- 1993/94: Aarau -10
- 1993/94: Lugano -11
- 1993/94: Young Boys -12
- 1993/94: Lausanne-Sport -12
- 1993/94: Luzern -10
- 1994/95: Grasshopper -15
- 1994/95: Lugano -12
- 1994/95: Neuchâtel Xamax -12
- 1994/95: Aarau -12
- 1994/95: Luzern -10
- 1994/95: Sion -11
- 1994/95: Basel -10
- 1994/95: Lausanne-Sport -12
- 1995/96: Grasshopper -21
- 1995/96: Sion -21
- 1995/96: Neuchâtel Xamax -20
- 1995/96: Aarau -13
- 1995/96: Luzern -20
- 1995/96: Basel -15
- 1995/96: Servette -14
- 1995/96: St. Gallen -13
- 1996/97: Sion -18
- 1996/97: Neuchâtel Xamax -22
- 1996/97: Grasshopper -19
- 1996/97: Lausanne-Sport -17
- 1996/97: Aarau -17
- 1996/97: St. Gallen -16
- 1996/97: Zürich -13
- 1996/97: Basel -12
- 1997/98: Grasshopper -23
- 1997/98: Servette -19
- 1997/98: Lausanne-Sport -21
- 1997/98: Zürich -15
- 1997/98: Sion -15
- 1997/98: St. Gallen -15
- 1997/98: Aarau -17
- 1997/98: Luzern -14
- 1998/99: Servette -22
- 1998/99: Grasshopper -19
- 1998/99: Lausanne-Sport -19
- 1998/99: Zürich -19
- 1998/99: Basel -14
- 1998/99: Neuchâtel Xamax -16
- 1998/99: Luzern -13
- 1998/99: St. Gallen -13
- 1999/00: St. Gallen -22
- 1999/00: Lausanne-Sport -18
- 1999/00: Basel -18
- 1999/00: Grasshopper -17
- 1999/00: Luzern -14
- 1999/00: Servette -14
- 1999/00: Neuchâtel Xamax -14
- 1999/00: Yverdon-Sport -15
- 2000/01: Grasshopper -18
- 2000/01: Lugano -21
- 2000/01: St. Gallen -20
- 2000/01: Basel -17
- 2000/01: Servette -16
- 2000/01: Lausanne-Sport -17
- 2000/01: Sion -16
- 2000/01: Zürich -15
- 2001/02: Basel -21
- 2001/02: Grasshopper -18
- 2001/02: Lugano -19
- 2001/02: Servette -17
- 2001/02: Zürich -15
- 2001/02: St. Gallen -17
- 2001/02: Young Boys -15
- 2001/02: Sion -16
- 2002/03: Grasshopper -24
- 2002/03: Basel -23
- 2002/03: Neuchâtel Xamax -15
- 2002/03: Young Boys -15
- 2002/03: Zürich -15
- 2002/03: Servette -14
- 2002/03: Thun -15
- 2002/03: Wil -15
- 2002/03: Luzern -2
- 2004/05: Servette -3
- 2011/12: Sion -36

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/sui-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Jogos decididos fora de campo, com o placar oficial dado à mão (`DECIDIDOS`)

- **2001/02 · St. Gallen · Sion · 2001-08-26:** [3, 0] o Sion escalou 6 estrangeiros (o limite era 5): W.O. 3-0 para o St. Gallen (RSSSF; em campo, 0-1)

## 8. O que não deu para coletar

- **Autores dos gols e cartões** antes da cobertura da ESPN.
- **Rodadas até 1932/33** (só a data).
- **O grupo de acesso e rebaixamento de 1987/88 a 2002/03** (com clubes da 2ª divisão; fora do escopo).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Até 1932/33, as tabelas publicadas (Wikipédia, quase sempre cópia da RSSSF) divergem da lista de jogos da RSSSF em alguns gols em várias temporadas, e em alguns jogos refeitos que a RSSSF não lista (1905/06, 1915/16): os jogos ficam como na lista, com a divergência no relatório.
- Sem rodadas até 1932/33 (só a data); autores dos gols e cartões só onde a ESPN cobre.
- Fora do escopo (decisão do Guilherme, 27/11/2026): 1897/98 (não oficial), 1922/23 (título não dado) e o grupo de acesso e rebaixamento com clubes da 2ª divisão (1987/88 a 2002/03).

**Com o agente de revisão:** decisões da coleta que ele confere.

- Identidade pelos links da Wikipédia: Cantonal Neuchâtel = Neuchâtel Xamax, Montriond = Lausanne-Sport, FC Genf = Urania Genève, SC Zug = Zug 94; Montreux Narcisse (até 1916/17) separado do Montreux-Sports (desde 1917/18), como os links (a RSSSF trata como o mesmo clube); American Wanderers = Anglo-American; Chiasso com o mesmo nome do ita-1.
- Jogos extras pelo título e contra o rebaixamento que o ogol não tem (1941/42, 1956/57, 1957/58, 1966/67, 1970/71) pela RSSSF e pela Wikipédia; 1967/68: triangular do título.
- 2011/12: o Xamax, excluído depois de 18 rodadas, fica sem números na classificação, mas os jogos dele contam para os adversários (como a tabela da Wikipédia).
- W.O. da RSSSF ("awd 3-0") com a direção que fecha com a tabela do grupo quando a nota é ambígua (1905/06).

## 10. Arquivos

- Código: `coleta/sui-1/` (`edicoes.py`, `baixar.py`, `importar.py`, leitor da RSSSF); cadastro dos clubes em `coleta/comum-europa/clubes_sui.py`.
- Fontes baixadas: `data/coleta/sui-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-sui-1/`.
- Pacote: `data/coleta/sui-1/pacote/`; relatório: `docs/coleta/sui-1.md`.
- Refazer do zero: `python coleta/sui-1/baixar.py ...` (ver o docstring), `python coleta/sui-1/importar.py`, `python coleta/comum-europa/testar_carga.py sui-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

