# Campeonato Cubano (Campeonato Nacional de Fútbol) — coleta de dados

Gerado por `python coleta/cub-1/importar.py`. Pacote em `data/coleta/cub-1/pacote/`.

**Edições:** 107, uma por título, como a lista de campeões da RSSSF (`cubachamp.html`, 107 títulos). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A: tudo): os clubes de 1912 a 1977 (os anos "no championship", 1946, 1962 e 1971, sem edição) e as seleções das províncias de 1978/79 a 2025 (2019/20 e 2024 abandonados, 2020/21 não disputado, sem edição). Fica de fora o Campeonato Cubano Profesional (1948 a 1956), a liga paralela da 2ª coluna da lista.

**Edições sem jogos (68) e com parte dos jogos (10):** até 1977 quase só o campeão (1917, 1927, 1930, 1932, 1956 e 1966 a 1970/71 com jogos); de 1978/79 a 1995 o campeão e o vice da lista, menos 1980, 1982 (só a tabela), 1992 e 1996 (só a final).

**Fonte:** RSSSF (`data/coleta/cub-1/rsssf/`). A ESPN não cobre a liga.

**Clubes:** nomes e identidades no começo de `coleta/cub-1/clubes_cub.py` (Ciudad de La Habana = La Habana, a capital; a antiga província de La Habana até 2010 = Provincia de La Habana; Real Iberia; Industriales (Cuba), dos anos 1960 e 1970, e Industriales (1999), separados pela D-111).

**Pontos:** 2 por vitória até 1998 e 3 de 1999/00 em diante.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1912 | 4 | 5 (5) | 5 | 0 | 0 / 0 | Rovers AC | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1913 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CD Hatüey | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1914 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Rovers AC | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1915 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CD Hispano-América | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1916 | 0 | 0 (0) | 0 | 0 | 0 / 0 | La Habana FC | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1917 | 4 | 2 (2) | 6 | 0 | 0 / 0 | Real Iberia | RSSSF (cuba17) |
| 1918 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Real Iberia | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1919 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CD Hispano-América | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1920 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CD Hispano-América | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1921 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CD Hispano-América | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1922 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Real Iberia | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1923 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Real Iberia | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1924 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Olimpia SC (Cuba) | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1925 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Fortuna SC | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1926 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Real Iberia | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1927 | 2 | 4 (4) | 8 | 0 | 0 / 0 | Juventud Asturiana | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1928 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Real Iberia | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1929 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Real Iberia | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1930 | 2 | 1 (1) | 0 | 0 | 0 / 0 | Deportivo Español (Cuba) | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1931 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CD Centro Gallego | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1932 | 2 | 1 (1) | 4 | 0 | 0 / 0 | CD Centro Gallego | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1933 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventud Asturiana | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1934 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Real Iberia | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1935 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventud Asturiana | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1936 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventud Asturiana | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1937 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CD Centro Gallego | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1938 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CD Centro Gallego | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1939 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CD Centro Gallego | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1940 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CD Centro Gallego | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1941 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventud Asturiana | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1942 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Puentes Grandes | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1943 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Puentes Grandes | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1944 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventud Asturiana | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1944/45 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CD Centro Gallego | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1947 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CD Centro Gallego | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1948 | 6 | 0 (0) | 0 | 0 | 0 / 0 | Juventud Asturiana | RSSSF (cuba48) |
| 1949 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Diablos Rojos (Santiago de Cuba) | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1950 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CD Hispano-América | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1951 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo San Francisco | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1952 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo San Francisco | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1953 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo San Francisco | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1954 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo San Francisco | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1955 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo San Francisco | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1956 | 4 | 3 (3) | 6 | 3 | 0 / 0 | Casino Español | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1957 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo San Francisco | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1958 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Mordazo | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1959 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Mordazo | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1960 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Cerro (Cuba) | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1961 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Mordazo | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1963 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Industriales (Cuba) | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1964 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Industriales (Cuba) | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1965 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Habana (seleção provincial) | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1966 | 12 | 37 (37) | 162 | 0 | 3 / 0 | Habana (seleção provincial) | RSSSF (cuba66 + jogos da fase final) |
| 1967 | 6 | 30 (30) | 80 | 0 | 1 / 0 | Habana (seleção provincial) | RSSSF (cuba67) |
| 1968 | 6 | 30 (30) | 67 | 0 | 1 / 0 | Granjeros | RSSSF (cuba68) |
| 1969 | 6 | 29 (29) | 80 | 0 | 1 / 0 | Granjeros | RSSSF (cuba69) |
| 1970/71 | 10 | 42 (42) | 120 | 0 | 1 / 0 | Granjeros | RSSSF (cuba70) |
| 1972 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Industriales (Cuba) | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1973 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Industriales (Cuba) | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1974 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Azucareros (Cuba) | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1975 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Granjeros | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1976 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Azucareros (Cuba) | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1977 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Granjeros | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1978/79 | 0 | 0 (0) | 0 | 0 | 0 / 0 | La Habana | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1979 | 0 | 0 (0) | 0 | 0 | 0 / 0 | La Habana | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1980 | 14 | 92 (92) | 228 | 0 | 1 / 0 | Villa Clara | RSSSF (cuba80) |
| 1981 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Villa Clara | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1982 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Villa Clara | RSSSF (cuba82) |
| 1983 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Villa Clara | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1984 | 0 | 0 (0) | 0 | 0 | 0 / 0 | La Habana | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1985 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Cienfuegos | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1986 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Villa Clara | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1987 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Pinar del Río | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1988/89 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Pinar del Río | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1989/90 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Pinar del Río | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1990/91 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Cienfuegos | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1991/92 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Pinar del Río | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1992 | 2 | 2 (2) | 4 | 0 | 0 / 0 | Villa Clara | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1993 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Ciego de Ávila | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1994 | 0 | 0 (0) | 0 | 0 | 0 / 0 | La Habana | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1995 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Pinar del Río | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1996 | 2 | 2 (2) | 9 | 0 | 0 / 0 | Villa Clara | lista de campeões da RSSSF (cubachamp.html; campeão e vice) |
| 1997 | 6 | 8 (8) | 11 | 0 | 0 / 0 | Villa Clara | RSSSF (cuba97, tabela do hexagonal final, só os pontos) |
| 1998 | 6 | 43 (43) | 65 | 0 | 0 / 0 | La Habana | RSSSF (cuba98) |
| 1999/00 | 16 | 176 (176) | 412 | 56 | 3 / 0 | Pinar del Río | RSSSF (cuba00: tabelas dos grupos da 1ª fase e da 2ª fase + jogos da fase final) |
| 2000/01 | 16 | 115 (115) | 191 | 7 | 0 / 0 | La Habana | RSSSF (cuba01: tabelas dos grupos da 1ª fase e da 2ª fase + jogos da fase final) |
| 2001/02 | 16 | 209 (209) | 358 | 7 | 0 / 0 | Ciego de Ávila | RSSSF (cuba02: tabelas dos grupos da 1ª fase e da 2ª fase + jogos da fase final) |
| 2002/03 | 16 | 202 (202) | 428 | 13 | 4 / 0 | Villa Clara | RSSSF (cuba03 + jogos da fase final) |
| 2003 | 16 | 190 (190) | 397 | 8 | 1 / 0 | Ciego de Ávila | RSSSF (cuba03a: tabela da 2ª fase + jogos da fase final; a 1ª fase fica fora dos números: a página só tem parte dela) |
| 2004/05 | 16 | 209 (209) | 459 | 431 | 5 / 0 | Villa Clara | RSSSF (cuba04 + jogos da fase final) |
| 2005/06 | 15 | 148 (148) | 320 | 309 | 4 / 0 | Holguín | RSSSF (cuba05 + jogos da fase final) |
| 2006 | 15 | 150 (150) | 336 | 327 | 4 / 0 | Pinar del Río | RSSSF (cuba07 + jogos da fase final) |
| 2007/08 | 16 | 256 (256) | 648 | 640 | 4 / 0 | Cienfuegos | RSSSF (cuba08 + jogos da fase final) |
| 2008/09 | 16 | 257 (256) | 588 | 564 | 5 / 0 | Cienfuegos | RSSSF (cuba09 + jogos da fase final) |
| 2009/10 | 16 | 256 (255) | 608 | 592 | 5 / 0 | Ciego de Ávila | RSSSF (cuba2010 + jogos da fase final) |
| 2010/11 | 8 | 65 (65) | 148 | 138 | 1 / 0 | Villa Clara | RSSSF (cuba2011 + jogos da fase final) |
| 2012 | 8 | 64 (64) | 149 | 146 | 1 / 0 | Villa Clara | RSSSF (cuba2012 + jogos da fase final) |
| 2013 | 16 | 138 (138) | 302 | 22 | 5 / 0 | Villa Clara | RSSSF (cuba2013 + jogos da fase final) |
| 2014 | 10 | 90 (90) | 204 | 0 | 1 / 0 | Ciego de Ávila | RSSSF (cuba2014) |
| 2015 | 10 | 90 (89) | 206 | 0 | 1 / 0 | Camagüey | RSSSF (cuba2015) |
| 2016 | 10 | 90 (89) | 253 | 0 | 1 / 0 | Villa Clara | RSSSF (cuba2016) |
| 2017 | 12 | 102 (102) | 228 | 0 | 4 / 0 | Santiago de Cuba | RSSSF (cuba2017 + jogos da fase final) |
| 2018 | 12 | 102 (102) | 263 | 0 | 4 / 0 | Santiago de Cuba | RSSSF (cuba2018 + jogos da fase final) |
| 2019 | 16 | 142 (142) | 321 | 0 | 3 / 0 | Santiago de Cuba | RSSSF (cuba2019 + jogos da fase final) |
| 2022 | 16 | 171 (171) | 473 | 187 | 3 / 0 | Artemisa | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2023 | 16 | 89 (89) | 219 | 9 | 3 / 0 | Cienfuegos | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2025 | 16 | 116 (116) | 310 | 1 | 5 / 0 | La Habana | calculada (fase alcançada, pontos, saldo, gols pró) |

## Conferência e correções, edição a edição

### 1912

- a página da RSSSF (cuba12) tem as duas primeiras rodadas, a 3ª em parte (um jogo sem resultado conhecido) e a tabela de depois da 2ª rodada (fica fora da classificação); campeão Rovers AC ("Champions: Rovers AC")
- tabela cuba12:39 fora da conferência: tabela de depois da 2ª rodada (a 3ª rodada vem depois; CUB1-018)
- vitória do visitante sem placar conhecido — Rovers AC CD Hatüey (s/d)
- vitória do mandante sem placar conhecido — CD Hispano-América Euskeria SC (s/d)
- vitória do mandante sem placar conhecido — Rovers AC Euskeria SC (1912-12-29)

### 1913

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada; a lista da RSSSF (nota [*1]) cita o [Pra 13], que dá o Euskeria SC como "championship leader" de 1913 (a Wikipédia es dá o Euskeria campeão); fica o campeão da lista (D-112)

### 1914

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada; a lista da RSSSF (nota [*2]) cita o [Pra 13], que dá o Euskeria SC como "championship leader" de 1914 (a Wikipédia es dá o Euskeria campeão); fica o campeão da lista (D-112)

### 1915

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1916

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada; a lista da RSSSF (nota [*3]) cita o [Pra 13], que dá o CD Hispano-América como "championship leader" de 1916 (a Wikipédia es dá o Hispano-América campeão); fica o campeão da lista (D-112)

### 1917

- a página só tem dois jogos da 1ª rodada e a tabela final; campeão Real Iberia (Iberia FBC na lista)

### 1918

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada; a lista da RSSSF (nota [*4]) cita o [Pra 13], que dá o Fortuna SC como "championship leader" de 1918 (a Wikipédia es dá o Fortuna campeão); fica o campeão da lista (D-112)

### 1919

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1920

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1921

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1922

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1923

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1924

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1925

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1926

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1927

- Juventud Asturiana e Fortuna empataram em 1º; os quatro jogos de desempate (o 3º anulado depois de protesto)
- não jogado — Juventud Asturiana Fortuna SC (s/d): finished 2-3 but after protest the last goal of Fortuna was annulled

### 1928

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1929

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1930

- o Campeonato Nacional 1930 da página: Deportivo Español (campeão de Oriente) bt Juventud Asturiana (campeão de La Habana); vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- a lista da RSSSF (nota [*5]) cita o [Pra 13], que dá o Juventud Asturiana como "championship leader" de 1930; fica o campeão da lista (D-112)
- vitória do mandante sem placar conhecido — Deportivo Español (Cuba) Juventud Asturiana (s/d)

### 1931

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1932

- o desempate do Campeonato de La Habana: Centro Gallego 3-1 Iberia

### 1933

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1934

- só o campeão (lista da RSSSF, cubachamp.html): a página da temporada (cuba34) tem só uma tabela do Torneo de Campeones de 6 de novembro ("Reported Table", com o Olimpia em 1º), sem os jogos e sem o fim do torneio

### 1935

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1936

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1937

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1938

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1939

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1940

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1941

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1942

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1943

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1944

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1944/45

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1947

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1948

- a tabela final da Federación de Fútbol de La Habana (cuba48; quatro turnos entre seis clubes); Juventud Asturiana e España empataram em 1º com 28 pontos, e o desempate de 4 de abril foi "Juventud Asturiana bt Deportivo España", sem placar; o Primer Campeonato de Futbol Nacional (profissional) da mesma página fica de fora

### 1949

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1950

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1951

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1952

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1953

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1954

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1955

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1956

- o título de 1956 da lista (Casino Español) é o Torneo Nacional de la Confederación de Balompié de dezembro de 1955 (semifinais e final); o Campeonato Cubano Profesional de 1956, na mesma página, fica de fora
- vitória do mandante sem placar conhecido — Diablos Rojos (Santiago de Cuba) Deportivo Minas (s/d)

### 1957

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1958

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1959

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1960

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1961

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1963

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1964

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1965

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1966

- as datas vêm no começo do jogo na página ("20-Nov-66 Matanzas 6-3 Vegueros")

### 1967

- as datas vêm no começo do jogo na página ("8-Oct-67 Habana 0-0 Oriente")

### 1968

- vitória do mandante sem placar conhecido — Industriales (Cuba) Centrales (1968-11-14)
- vitória do mandante sem placar conhecido — Granjeros Orientales (1968-11-14)
- vitória do mandante sem placar conhecido — Occidentales Azucareros (Cuba) (1968-11-14)
- vitória do mandante sem placar conhecido — Occidentales Centrales (1968-11-21)

### 1969

- sem ocorrências

### 1970/71

- sem ocorrências

### 1972

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1973

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1974

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1975

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1976

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1977

- só o campeão (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1978/79

- só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1979

- só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1980

- a tabela final põe Guantánamo e Santiago de Cuba em "=8." (12 pontos); o desempate do 8º lugar foi "Guantánamo w/o Santiago": 8º Guantánamo, 9º Santiago de Cuba (CUB1-001)
- os 6 de baixo (9º a 14º) foram para a Segunda División de 1981, quando a liga passou de 14 para 8: rebaixados (D-113, CUB1-002)
- corrigido — Guantánamo x Santiago de Cuba (1980-12-28): desempate do 8º lugar: "Guantánamo w/o Santiago" (W.O. do Guantánamo)
- decidido fora de campo — Santiago de Cuba Ciego de Ávila (1980-10-26): awarded 1-0
- decidido fora de campo — Holguín Granma (1980-10-26): awarded 1-0
- W.O./pontos para o mandante — Guantánamo Santiago de Cuba (1980-12-28)

### 1981

- só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1982

- só a tabela final da página (a lista dá também o vice e o 3º), na ordem da página
- o Matanzas (7º) perdeu o "Promotion/Relegation Playoff" para o Santiago de Cuba: rebaixado (CUB1-002)
- só a tabela final da página (cuba82), sem os jogos

### 1983

- só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1984

- só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1985

- só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1986

- só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1987

- só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1988/89

- só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1989/90

- só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1990/91

- só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1991/92

- só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1992

- sem ocorrências

### 1993

- só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1994

- só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1995

- só o campeão e o vice (lista da RSSSF, cubachamp.html): a RSSSF não tem os jogos desta temporada

### 1996

- sem ocorrências

### 1997

- a página tem só parte dos jogos do hexagonal final, a tabela com os pontos e a final: a classificação é a tabela (só os pontos), com o campeão e o vice da lista; 3 pontos por vitória (o Villa Clara tem 26 pontos; CUB1-008)
- vitória do mandante sem placar conhecido — Pinar del Río Camagüey (s/d)
- vitória do mandante sem placar conhecido — Villa Clara Santiago de Cuba (s/d)
- vitória do mandante sem placar conhecido — La Habana Holguín (s/d)

### 1998

- a página tem as tabelas da 1ª fase (só os pontos, sem os jogos), o hexagonal final ("Hexagonal", pontos corridos, 15 rodadas; parte dos resultados) e a final: a classificação é a tabela do hexagonal, com o campeão e o vice da lista; 3 pontos por vitória (Villa Clara 11-3-1 = 36; CUB1-008)
- vitória do mandante sem placar conhecido — Santiago de Cuba Cienfuegos (s/d)
- vitória do mandante sem placar conhecido — Pinar del Río Camagüey (s/d)
- vitória do mandante sem placar conhecido — Cienfuegos Pinar del Río (s/d)
- vitória do mandante sem placar conhecido — Villa Clara Cienfuegos (s/d)
- vitória do mandante sem placar conhecido — Villa Clara Pinar del Río (s/d)
- empate sem placar conhecido — Cienfuegos La Habana (s/d)
- vitória do visitante sem placar conhecido — Santiago de Cuba Villa Clara (s/d)
- vitória do visitante sem placar conhecido — Camagüey Cienfuegos (s/d)
- empate sem placar conhecido — Villa Clara La Habana (s/d)
- vitória do mandante sem placar conhecido — Villa Clara Pinar del Río (s/d)
- vitória do mandante sem placar conhecido — Camagüey Santiago de Cuba (s/d)
- vitória do mandante sem placar conhecido — La Habana Cienfuegos (s/d)
- empate sem placar conhecido — Camagüey Pinar del Río (s/d)
- vitória do visitante sem placar conhecido — La Habana Villa Clara (s/d)
- vitória do visitante sem placar conhecido — Santiago de Cuba Cienfuegos (s/d)
- vitória do visitante sem placar conhecido — Pinar del Río Cienfuegos (s/d)
- vitória do mandante sem placar conhecido — Santiago de Cuba Pinar del Río (s/d)

### 1999/00

- empates decididos nos pênaltis com ponto extra (3-2-1-0); a página não tem todos os jogos: as tabelas dos grupos C e D ficam fora da conferência
- classificação: soma das tabelas publicadas (grupos da 1ª fase e Octogonal) mais os jogos das semifinais, do 3º lugar e da final; o ajuste é o que os pênaltis deram (CUB1-005)
- tabela cuba00:36 fora da conferência: grupo C: faltam jogos na página
- tabela cuba00:43 fora da conferência: grupo D: faltam jogos na página
- tabela cuba00:251 fora da conferência: tabela repetida do grupo C: faltam jogos na página
- tabela cuba00:258 fora da conferência: tabela repetida do grupo D: faltam jogos na página
- tabela cuba00:410 fora da conferência: tabela repetida do grupo D: faltam jogos na página
- não jogado — Camagüey Santiago de Cuba (1999-08-29)
- decidido fora de campo — Santiago de Cuba Pinar del Río (s/d): awarded 0-5 due to bad pitch Santiago
- decidido fora de campo — Matanzas Pinar del Río (s/d): awarded 0-3 as Matanzas didn't provide transportation to the venue for Pinar in time

### 2000/01

- da 1ª fase a página só tem alguns resultados: as tabelas dos grupos ficam fora da conferência; empates nos pênaltis (3-2-1-0)
- classificação: soma das tabelas publicadas (grupos da 1ª fase e 2ª fase) mais os jogos das semifinais, do 3º lugar e da final; o ajuste é o que os pênaltis deram (CUB1-005)
- tabela cuba01:44 fora da conferência: grupo A da 1ª fase: a página só tem alguns resultados
- tabela cuba01:51 fora da conferência: grupo B da 1ª fase: a página só tem alguns resultados
- tabela cuba01:58 fora da conferência: grupo C da 1ª fase: a página só tem alguns resultados
- tabela cuba01:65 fora da conferência: grupo D da 1ª fase: a página só tem alguns resultados
- tabela cuba01:81 fora da conferência: 2ª fase: faltam jogos na página
- tabela cuba01:249 fora da conferência: tabela repetida da 2ª fase: faltam jogos na página
- vitória do mandante sem placar conhecido — La Habana Pinar del Río (s/d)
- decidido fora de campo — Provincia de La Habana La Habana (s/d): awarded 0-3 since no transportation for referees
- decidido fora de campo — Las Tunas Ciego de Ávila (s/d): awarded 0-3 since no transportation for referees
- vitória do visitante sem placar conhecido — Ciego de Ávila Sancti Spíritus (s/d)
- vitória do visitante sem placar conhecido — Matanzas Cienfuegos (s/d)
- vitória do visitante sem placar conhecido — Camagüey Las Tunas (s/d)
- empate sem placar conhecido — Holguín Guantánamo (s/d): Holguin on pen
- vitória do visitante sem placar conhecido — Ciego de Ávila Pinar del Río (2000-11-08)
- vitória do mandante sem placar conhecido — Sancti Spíritus La Habana (2000-11-08)
- vitória do mandante sem placar conhecido — Santiago de Cuba Industriales (1999) (2000-11-08)
- vitória do mandante sem placar conhecido — Cienfuegos Villa Clara (2000-11-08)
- vitória do mandante sem placar conhecido — Camagüey Sancti Spíritus (2000-11-19)
- empate sem placar conhecido — Ciego de Ávila Holguín (2000-12-02): Holguín on pen
- vitória do mandante sem placar conhecido — Cienfuegos Camagüey (2000-12-02)
- vitória do visitante sem placar conhecido — Camagüey La Habana (s/d)
- vitória do mandante sem placar conhecido — Industriales (1999) Pinar del Río (s/d)
- vitória do mandante sem placar conhecido — Sancti Spíritus Ciego de Ávila (s/d)
- vitória do mandante sem placar conhecido — Holguín Cienfuegos (s/d)
- empate sem placar conhecido — Camagüey Pinar del Río (s/d): Pinar del Río on pen
- empate sem placar conhecido — Industriales (1999) La Habana (s/d): Ciudad La Habana on pen
- vitória do mandante sem placar conhecido — Ciego de Ávila Sancti Spíritus (s/d)

### 2001/02

- empates nos pênaltis (3-2-1-0); faltam jogos na página: as tabelas ficam fora da conferência
- classificação: soma das tabelas publicadas (grupos da 1ª fase e 2ª fase) mais os jogos das semifinais, do 3º lugar e da final; o ajuste é o que os pênaltis deram (CUB1-005)
- corrigido — Holguín x Guantánamo (None): "awarded to HOL (GTM?)": pontos para o Holguín (a página põe a dúvida "GTM?" ao lado)
- corrigido — Sancti Spíritus x Granma (2001-09-12): "awarded to SSP, GRM showed late": pontos para o Sancti Spíritus
- corrigido — Provincia de La Habana x Cienfuegos (None): "awarded to CFG, LHA dns": pontos para o Cienfuegos
- corrigido — Isla de la Juventud x Cienfuegos (None): "awarded to CFG; IJV did not organise transportation": pontos para o Cienfuegos
- corrigido — Industriales (1999) x Villa Clara (2002-03-13): "awarded to IND, VCL dns": pontos para o Industriales
- tabela cuba02:18 fora da conferência: grupo A da 1ª fase: faltam jogos na página
- tabela cuba02:25 fora da conferência: grupo B: faltam jogos
- tabela cuba02:32 fora da conferência: grupo C: faltam jogos
- tabela cuba02:39 fora da conferência: grupo D: faltam jogos
- tabela cuba02:193 fora da conferência: tabela repetida do grupo A
- tabela cuba02:200 fora da conferência: tabela repetida do grupo B
- tabela cuba02:207 fora da conferência: tabela repetida do grupo C
- tabela cuba02:214 fora da conferência: tabela repetida do grupo D
- tabela cuba02:225 fora da conferência: 2ª fase: faltam jogos na página
- tabela cuba02:390 fora da conferência: tabela repetida da 2ª fase
- empate sem placar conhecido — Matanzas Industriales (1999) (s/d): MTZ on pen
- vitória do visitante sem placar conhecido — Isla de la Juventud Pinar del Río (s/d)
- decidido fora de campo — Cienfuegos Matanzas (s/d): awarded 1-0 (?) to CFG
- W.O./pontos para o mandante — Holguín Guantánamo (s/d): awarded to HOL (GTM?)
- abandonado/suspenso, sem valer — Pinar del Río 3-1 Cienfuegos (2001-09-12): abandoned due to rain; replayed Oct
- empate sem placar conhecido — Provincia de La Habana Villa Clara (2001-09-12): 1-3 pen
- vitória do mandante sem placar conhecido — Isla de la Juventud Matanzas (2001-09-12)
- empate sem placar conhecido — Ciego de Ávila Holguín (2001-09-12): HOL on pen
- W.O./pontos para o mandante — Sancti Spíritus Granma (2001-09-12): awarded to SSP, GRM showed late
- vitória do visitante sem placar conhecido — La Habana Industriales (1999) (2001-09-15)
- empate sem placar conhecido — Camagüey Santiago de Cuba (2001-09-15): SCU on pen
- empate sem placar conhecido — Sancti Spíritus Granma (2001-09-15): SSP on pen
- decidido fora de campo — Cienfuegos La Habana (2001-09-19): abandoned, awarded 0-3
- vitória do mandante sem placar conhecido — Industriales (1999) Isla de la Juventud (2001-09-19)
- vitória do visitante sem placar conhecido — Cienfuegos La Habana (2001-09-22)
- vitória do mandante sem placar conhecido — Santiago de Cuba Las Tunas (2001-09-22)
- W.O./pontos para o visitante — Provincia de La Habana Cienfuegos (s/d): awarded to CFG, LHA dns; data entre 29/09/2001 e 30/09/2001 (a página dá só o intervalo)
- vitória do mandante sem placar conhecido — Sancti Spíritus Guantánamo (s/d)
- vitória do visitante sem placar conhecido — Isla de la Juventud Villa Clara (s/d)
- vitória do mandante sem placar conhecido — Cienfuegos Isla de la Juventud (2001-10-03)
- empate sem placar conhecido — La Habana Villa Clara (2001-10-03): CHA on pen
- vitória do mandante sem placar conhecido — Industriales (1999) Provincia de La Habana (2001-10-03)
- vitória do mandante sem placar conhecido — Pinar del Río Matanzas (2001-10-03)
- vitória do visitante sem placar conhecido — Ciego de Ávila Guantánamo (2001-10-03)
- vitória do mandante sem placar conhecido — Granma Camagüey (2001-10-03)
- vitória do visitante sem placar conhecido — Sancti Spíritus Santiago de Cuba (2001-10-03)
- vitória do visitante sem placar conhecido — Las Tunas Holguín (2001-10-03)
- W.O./pontos para o visitante — Isla de la Juventud Cienfuegos (s/d): awarded to CFG; IJV did not organise transportation; data entre 06/10/2001 e 07/10/2001 (a página dá só o intervalo)
- vitória do mandante sem placar conhecido — La Habana Isla de la Juventud (2001-10-17)
- W.O./pontos para o mandante — Industriales (1999) Villa Clara (2002-03-13): awarded to IND, VCL dns

### 2002/03

- empates nos pênaltis (3-2-1-0); faltam jogos da 2ª fase: a tabela fica fora da conferência
- uma nota com "48-38" e "86-15" (os gols do Ciudad La Habana) era lida como jogo: consertada
- 3º Cienfuegos e 4º Pinar del Río, pela lista e pela página ("Cienfuegos finished third, presumably after defeating Pinar del Río"; CUB1-004)
- tabela cuba03:241 fora da conferência: 2ª fase: faltam jogos na página
- tabela cuba03:258 fora da conferência: tabela repetida da 2ª fase
- tabela cuba03:442 fora da conferência: tabela repetida da 2ª fase
- tabela cuba03:459 fora da conferência: tabela repetida da 2ª fase
- decidido fora de campo — Villa Clara Cienfuegos (2002-10-12): awarded 3-0 to Villa Clara
- decidido fora de campo — Camagüey Granma (2002-10-23): awarded 3-0 to Camagüey
- empate sem placar conhecido — Sancti Spíritus Pinar del Río (s/d): 5-6 pen
- vitória do visitante sem placar conhecido — Ciego de Ávila Camagüey (s/d)
- vitória do mandante sem placar conhecido — Granma Pinar del Río (2002-11-06)
- empate sem placar conhecido — Holguín La Habana (2002-11-06): HOL on pen
- empate sem placar conhecido — Camagüey Villa Clara (2002-11-06): CMG on pen
- vitória do mandante sem placar conhecido — Ciego de Ávila Cienfuegos (2002-11-06)
- decidido fora de campo — Pinar del Río Holguín (s/d): awarded 0-3
- vitória do visitante sem placar conhecido — Camagüey La Habana (2002-11-16)
- empate sem placar conhecido — Granma Sancti Spíritus (2002-11-16): SSP on pen
- empate sem placar conhecido — Holguín Provincia de La Habana (2002-11-16): HOL on pen
- empate sem placar conhecido — Villa Clara Pinar del Río (2002-11-20): VCL on pen
- vitória do mandante sem placar conhecido — Cienfuegos La Habana (2002-11-20)
- vitória do mandante sem placar conhecido — Ciego de Ávila Sancti Spíritus (2002-11-20)
- vitória do mandante sem placar conhecido — Camagüey Provincia de La Habana (2002-11-20)
- empate sem placar conhecido — La Habana Sancti Spíritus (2002-12-21): SSP on pen
- vitória do mandante sem placar conhecido — Pinar del Río Provincia de La Habana (2002-12-21)
- vitória do mandante sem placar conhecido — Villa Clara Granma (2002-12-21)
- vitória do mandante sem placar conhecido — Cienfuegos Holguín (2002-12-21)
- empate sem placar conhecido — Pinar del Río Granma (2003-01-11): GRM on pen
- vitória do mandante sem placar conhecido — Sancti Spíritus Provincia de La Habana (2003-01-11)

### 2003

- da 1ª fase a página só tem parte dos resultados e as tabelas dos grupos quase só com os pontos: ficam fora da conferência; a tabela da 2ª fase fecha com os jogos (a nota de duas linhas do Matanzas x Cienfuegos, "awarded 0-3", estava indo para o Ciego de Ávila 3-0 Santiago de Cuba de baixo; CUB1-006)
- classificação: a tabela da 2ª fase mais os jogos das semifinais e da final; os 6 eliminados na 1ª fase, pela tabela do grupo (a maioria só com os pontos) (CUB1-005)
- tabela cuba03a:157 fora da conferência: tabela do grupo A da 1ª fase (a página só tem parte dos resultados da 1ª fase)
- tabela cuba03a:163 fora da conferência: tabela do grupo B da 1ª fase (a página só tem parte dos resultados da 1ª fase)
- tabela cuba03a:169 fora da conferência: tabela do grupo C da 1ª fase (a página só tem parte dos resultados da 1ª fase)
- tabela cuba03a:175 fora da conferência: tabela do grupo D da 1ª fase (a página só tem parte dos resultados da 1ª fase)
- tabela cuba03a:177 fora da conferência: tabela do grupo D da 1ª fase (a página só tem parte dos resultados da 1ª fase)
- W.O./pontos para o mandante — Santiago de Cuba Las Tunas (s/d): Las Tunas dns; replayed or awarded; data entre 20/08/2003 e 23/08/2003 (a página dá só o intervalo)
- empate sem placar conhecido — Ciego de Ávila Guantánamo (2003-09-04)
- empate sem placar conhecido — Villa Clara La Habana (s/d): data entre 06/09/2003 e 07/09/2003 (a página dá só o intervalo)
- empate sem placar conhecido — Ciego de Ávila Guantánamo (s/d): data entre 06/09/2003 e 07/09/2003 (a página dá só o intervalo)
- vitória do mandante sem placar conhecido — Santiago de Cuba Sancti Spíritus (s/d)
- vitória do visitante sem placar conhecido — Industriales (1999) Provincia de La Habana (s/d)
- vitória do mandante sem placar conhecido — Matanzas Pinar del Río (s/d)
- vitória do mandante sem placar conhecido — Cienfuegos Isla de la Juventud (s/d)
- vitória do visitante sem placar conhecido — Las Tunas Holguín (s/d)
- empate sem placar conhecido — Las Tunas Sancti Spíritus (2003-09-10)
- vitória do mandante sem placar conhecido — La Habana Provincia de La Habana (2003-09-13)
- empate sem placar conhecido — Isla de la Juventud Pinar del Río (2003-09-13)
- vitória do mandante sem placar conhecido — Matanzas Villa Clara (2003-09-13)
- vitória do visitante sem placar conhecido — Industriales (1999) Cienfuegos (2003-09-13)
- empate sem placar conhecido — Las Tunas Ciego de Ávila (2003-09-13)
- vitória do visitante sem placar conhecido — Granma Holguín (2003-09-13)
- vitória do visitante sem placar conhecido — Guantánamo Santiago de Cuba (2003-09-13)
- vitória do visitante sem placar conhecido — Santiago de Cuba Granma (2003-09-17)
- empate sem placar conhecido — Guantánamo Holguín (2003-09-17)
- vitória do visitante sem placar conhecido — Cienfuegos Matanzas (2003-09-17)
- empate sem placar conhecido — Villa Clara Industriales (1999) (2003-09-17)
- vitória do visitante sem placar conhecido — Ciego de Ávila Sancti Spíritus (2003-09-17)
- decidido fora de campo — La Habana Camagüey (2003-10-08): abandoned at 2-0; awarded as 0-3 win to Camagüey
- não jogado — Camagüey Holguín (2003-10-18): postponed because of rain and not played later due to irrelevance
- não jogado — Ciego de Ávila La Habana (2003-11-15): La Habana dns
- decidido fora de campo — Matanzas Cienfuegos (2003-11-29): abandoned at 3-2 in 86; awarded 0-3

### 2004/05

- a nota de duas linhas do Ciego de Ávila x Las Tunas ("awarded 0-3 due to incidents; abandoned at 0-2 in 80'") estava indo para o Sancti Spíritus 1-1 Santiago de Cuba de baixo, que ficava anulado: consertado, as tabelas fecham (CUB1-006)
- decidido fora de campo — Industriales (1999) Matanzas (2004-08-01): awarded 0-3; no police
- decidido fora de campo — Matanzas Isla de la Juventud (2004-08-11): awarded 3-0; Isla dns
- não jogado — Pinar del Río Villa Clara (2004-09-23)
- não jogado — Pinar del Río Villa Clara (2004-09-25)
- decidido fora de campo — Ciego de Ávila Las Tunas (2004-09-01): awarded 0-3 due to incidents; abandoned at 0-2 in 80'
- decidido fora de campo — Camagüey Granma (2004-09-04): awarded 0-3; no police
- decidido fora de campo — Matanzas Industriales (1999) (2004-09-08): awarded 0-3; no police
- abandonado/suspenso, sem valer — Villa Clara Matanzas (2004-09-18): abandoned at 2-1 in 70' due to lack of light
- decidido fora de campo — Camagüey Granma (2004-11-17): awarded 0-3; not played due to transport problems
- decidido fora de campo — Camagüey Matanzas (2004-11-20): awarded 0-3; no police
- não jogado — La Habana Matanzas (2004-12-26)
- não jogado — Matanzas Villa Clara (2004-12-29)

### 2005/06

- sem ocorrências

### 2006

- decidido fora de campo — Isla de la Juventud La Habana (2006-10-04): awarded 3-0
- decidido fora de campo — Matanzas Pinar del Río (2006-10-09): awarded 3-0

### 2007/08

- não jogado — Isla de la Juventud Sancti Spíritus (2007-10-25)
- não jogado — Industriales (1999) Sancti Spíritus (2008-02-02)
- não jogado — Granma Isla de la Juventud (2008-02-05)
- não jogado — Holguín Isla de la Juventud (2008-02-03)
- decidido fora de campo — La Habana Camagüey (2008-02-09): awarded 3-0; abandoned at 2-1 due to altercation between referee and Camagüey players

### 2008/09

- a 2ª linha de uma nota ("quarterfinals") parecia o título das quartas: consertada
- decidido fora de campo — Matanzas Guantánamo (2009-04-01): awarded 3-0, Guantánamo dns
- decidido fora de campo — Provincia de La Habana Santiago de Cuba (2009-02-22): awarded 0-3, La Habana walked off
- decidido fora de campo — Isla de la Juventud Provincia de La Habana (2009-04-06): awarded 3-0, La Habana dns
- abandonado/suspenso, sem valer — Santiago de Cuba Villa Clara (2009-03-21): abandoned at 1-0
- decidido fora de campo — Provincia de La Habana Industriales (1999) (2009-03-24): awarded 3-0
- decidido fora de campo — Isla de la Juventud Cienfuegos (2009-03-27): awarded 3-0, Cienfuegos dns

### 2009/10

- a 2ª linha de três notas ("quarterfinals") parecia o título das quartas: consertada
- rebaixados os 8 de baixo da tabela geral ("Ascenso") e o Santiago de Cuba, que perdeu a repescagem de dezembro de 2010; o Cienfuegos, rebaixado, voltou por ela (CUB1-002)
- decidido fora de campo — Villa Clara Guantánamo (2009-11-11): awarded 3-0, Guantánamo dns
- não jogado — Isla de la Juventud Sancti Spíritus (2009-11-11)
- decidido fora de campo — Guantánamo Cienfuegos (2009-11-25): awarded 3-0; match abandoned
- decidido fora de campo — Isla de la Juventud Matanzas (2010-02-24): awarded 3-0, Matanzas dns
- decidido fora de campo — Pinar del Río Matanzas (2010-02-27): awarded 3-0, Matanzas dns

### 2010/11

- abandonado/suspenso, sem valer — Camagüey Guantánamo (2011-06-22): abandoned at 0-0 in 60' due to rain
- abandonado/suspenso, sem valer — Camagüey La Habana (2011-07-05): abandoned at 1-0 due to rain

### 2012

- sem ocorrências

### 2013

- decidido fora de campo — Matanzas Cienfuegos (2013-02-06): awarded 0-3; Matanzas did not provide for refereed
- decidido fora de campo — Granma Santiago de Cuba (2013-02-06): awarded 3-0; Santiago de Cuba did not show
- decidido fora de campo — Isla de la Juventud Pinar del Río (s/d): awarded 0-3, Pinar del Río were not provided with transport by island authorities
- não jogado — Holguín Villa Clara (2013-05-25)
- decidido fora de campo — Villa Clara Holguín (2013-05-04): awarded 3-0, Holguín dns
- decidido fora de campo — Cienfuegos Camagüey (2013-05-22): awarded 0-2, no security provided by hosts Cienfuegos
- não jogado — Pinar del Río Guantánamo (2013-05-22)

### 2014

- decidido fora de campo — Las Tunas Ciego de Ávila (2014-04-19): awarded 0-3; abandoned at 0-0 in 89', Las Tunas walked off
- decidido fora de campo — Guantánamo Holguín (2014-04-27): awarded 3-0; postponed on Apr 26 due to rain; Holguín could not remain in Guantánamo

### 2015

- decidido fora de campo — Isla de la Juventud Ciego de Ávila (2015-04-26): awarded 3-0, match not played
- não jogado — Isla de la Juventud Camagüey (2015-05-09): will not be rescheduled due to irrelevance

### 2016

- decidido fora de campo — Cienfuegos Isla de la Juventud (2016-04-03): awarded 3-0, Isla de la Juventud dns
- decidido fora de campo — Isla de la Juventud Granma (2016-05-21): not played; awarded 0-3
- não jogado — Isla de la Juventud Santiago de Cuba (2016-05-28): not played; to be refixtured if relevant

### 2017

- não jogado — Ciego de Ávila Artemisa (2017-04-19): cancelled due to irrelevance
- não jogado — Las Tunas Camagüey (2017-07-05): cancelled due to irrelevance

### 2018

- decidido fora de campo — Cienfuegos Camagüey (2018-03-30): awarded 3-0; abandoned at 2-0 in second half, Camagüey walked off
- não jogado — Ciego de Ávila Guantánamo (2018-04-07)
- decidido fora de campo — Ciego de Ávila Sancti Spíritus (2018-06-16): awarded 3-0; abandoned at 2-1 in 75'

### 2019

- sem ocorrências

### 2022

- decidido fora de campo — Isla de la Juventud Matanzas (2022-02-12): awarded 0-3, Isla did not provide security
- não jogado — Isla de la Juventud Villa Clara (2022-03-30): due to transportation problems
- não jogado — Matanzas Isla de la Juventud (2022-04-02): due to transportation problems
- não jogado — Pinar del Río Isla de la Juventud (2022-04-23): due to transportation problems
- não jogado — Isla de la Juventud Mayabeque (2022-04-30): due to transportation problems
- não jogado — La Habana Matanzas (2022-05-07): due to mourning in La Habana after fatal explosion in hotel
- não jogado — Holguín Las Tunas (2022-04-17)

### 2023

- decidido fora de campo — Cienfuegos Mayabeque (2023-03-04): awarded 3-0; originally 1-1, Mayabeque fielded ineligible player
- abandonado/suspenso, sem valer — Cienfuegos Holguín (2023-06-12): abandoned at 3-2 at half-time due to heavy rain

### 2025

- Apertura (4 grupos), Play-In (repescagem dos 2ºs colocados para o Clausura), Clausura (6 clubes), disputa do 3º lugar e final: o Clausura fica acima do Apertura na classificação (CUB1-003)
- decidido fora de campo — Pinar del Río Isla de la Juventud (2025-06-04): awarded 3-0, Isla de la Juventud dns
- não jogado — Pinar del Río La Habana (2025-04-20): presumably not refixtured due to irrelevance
- decidido fora de campo — Isla de la Juventud Artemisa (2025-05-09): awarded 0-3
- decidido fora de campo — Villa Clara Mayabeque (2025-06-07): awarded 3-0, Mayabeque dns
- decidido fora de campo — Mayabeque Matanzas (2025-06-14): awarded 3-0, Matanzas dns
- decidido fora de campo — Ciego de Ávila Sancti Spíritus (2025-06-04): awarded 3-0, Sancti Spíritus dns
- decidido fora de campo — Camagüey Sancti Spíritus (2025-06-14): awarded 3-0, Sancti Spíritus dns
- abandonado/suspenso, sem valer — Granma Santiago de Cuba (2025-06-07): abandoned in 25' due to heavy rain; not refixtured due to eventual irrelevance

