# 2ª divisão chilena (Segunda División, Primera B, Liga de Ascenso) — coleta de dados

Gerado por `python coleta/chi-2/importar.py`. Pacote em `data/coleta/chi-2/pacote/`.

**Escopo (A, ok do Guilherme, 16/12/2026):** o 2º nível de cada época, de 1935 a 2026. **Edições:** 92: a Serie B de 1935 a 1941 (sem torneio em 1939), a División de Ascenso de 1943 a 1948 (o campeão subiu em 1945) e a División de Honor Amateur de 1949 a 1951 (o campeão subiu em 1949), só com o campeão e o vice (lista da RSSSF, `chile2champ.html`; 1946, 1950 e 1951 e os vices pelas Wikipédias em espanhol e em inglês, D-199 B); de 1952 em diante, uma por título (lista da RSSSF até 2020; historial da Wikipédia em espanhol de 2021 a 2026, D-30). 1997 teve Apertura e Clausura com campeão; 2013 e 2017, os torneios de Transición. Fora: o "Campeonato de Apertura de la Segunda División" (1969-1990, sem título) e a copa curta de 1983; a "Segunda División Profesional" de 2012 em diante é o 3º nível.

**Edições sem jogos (19):** 1935 a 1951 (só o campeão e o vice), 1993 a 1995 (só as tabelas da RSSSF) e 1992 (só o campeão). De 1987 a 1991, as tabelas e os jogos das liguillas.

**1974:** a lista da RSSSF dá o Everton campeão; a página da temporada da própria RSSSF e a Wikipédia em espanhol (as duas finais) dão o Santiago Morning, com o Everton de vice: fica o Santiago Morning.

**Fontes:** RSSSF (seção da 2ª divisão das páginas anuais em `data/coleta/chi-1/rsssf/`): base de jogos de 1952 a 1983 e de 1996 a 2013 (Transición), com fases, grupos, rodadas, datas e autores dos gols, e tabelas publicadas (conferência); de 2012 em diante, só o resumo (tabelas e playoffs). Wikipédia em espanhol (páginas "Primera B de Chile <ano>" e "Liga de Ascenso de Chile <ano>", `data/coleta/chi-2/wikipedia/`): jogos de 2012 em diante; a ficha é a segunda fonte do campeão e do vice e a fonte do artilheiro.

**Clubes:** a identidade segue a da chi-1 e a da chi-copa (`coleta/chi-1/clubes_chi.py`, `coleta/chi-copa/clubes_copa.py`); os clubes que só jogaram a 2ª divisão estão em `coleta/chi-2/clubes_chi2.py`. Times reservas como "<clube> (reservas)".

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). A promoção contra a 1ª divisão é a fase "Desempate da promoção (contra a 1ª divisão)"; ela e os desempates não contam na tabela, e quem só joga desempates fica fora da classificação. A classificação é a tabela publicada que fecha com todos os clubes, ou a calculada pela fase alcançada e pelos pontos; o campeão e o vice da lista ficam em 1º e 2º. Pontos por vitória: 2 até 1994 e 3 a partir de 1995.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1935 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Santiago National | - |
| 1936 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Universidad de Chile | - |
| 1937 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Universidad de Chile | - |
| 1938 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Metropolitano de Santiago | - |
| 1940 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Flecha | - |
| 1941 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Magallanes (reservas) | - |
| 1943 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Maestranza Central | - |
| 1944 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Bernardo O'Higgins | - |
| 1945 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Iberia | - |
| 1946 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Fortín Mapocho | - |
| 1947 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Ferroviarios | - |
| 1948 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Ferroviarios | - |
| 1949 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Ferroviarios | - |
| 1950 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Maestranza Central | - |
| 1951 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Soinca Bata | - |
| 1952 | 8 | 85 (85) | 284 | 0 | 0 / 1 | Palestino | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1953 | 7 | 63 (63) | 207 | 0 | 1 / 0 | Soinca Bata | RSSSF (chile53) |
| 1954 | 10 | 90 (90) | 389 | 0 | 1 / 0 | O'Higgins Braden | RSSSF (chile54) |
| 1955 | 8 | 84 (84) | 291 | 0 | 1 / 0 | San Luis de Quillota | RSSSF (chile55) |
| 1956 | 8 | 85 (85) | 279 | 0 | 1 / 0 | Universidad Católica | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1957 | 10 | 136 (136) | 411 | 0 | 0 / 1 | Deportes La Serena | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1958 | 10 | 135 (135) | 446 | 0 | 0 / 1 | San Luis de Quillota | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1959 | 12 | 132 (132) | 416 | 0 | 1 / 0 | Santiago Morning | RSSSF (chile59) |
| 1960 | 12 | 132 (132) | 449 | 0 | 0 / 1 | Green Cross de Santiago | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1961 | 12 | 132 (132) | 501 | 0 | 0 / 1 | Unión La Calera | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1962 | 12 | 132 (132) | 406 | 0 | 1 / 0 | Coquimbo Unido | RSSSF (chile62) |
| 1963 | 14 | 182 (182) | 585 | 0 | 1 / 0 | Green Cross de Santiago | RSSSF (chile63) |
| 1964 | 13 | 234 (234) | 674 | 0 | 1 / 0 | O'Higgins | RSSSF (chile64) |
| 1965 | 13 | 234 (234) | 648 | 0 | 1 / 0 | Ferrobádminton | RSSSF (chile65) |
| 1966 | 16 | 240 (240) | 719 | 0 | 1 / 0 | Huachipato | RSSSF (chile66) |
| 1967 | 14 | 182 (182) | 530 | 0 | 0 / 1 | Deportes Concepción | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1968 | 14 | 268 (268) | 852 | 0 | 2 / 1 | Deportes Antofagasta | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1969 | 14 | 182 (182) | 525 | 0 | 1 / 0 | Lota Schwager | RSSSF (chile69) |
| 1970 | 14 | 185 (185) | 568 | 0 | 1 / 1 | Unión San Felipe | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1971 | 14 | 182 (182) | 535 | 0 | 1 / 0 | Naval de Talcahuano | RSSSF (chile71) |
| 1972 | 14 | 273 (273) | 760 | 0 | 1 / 0 | Palestino | RSSSF (chile72) |
| 1973 | 14 | 182 (182) | 487 | 0 | 0 / 1 | Deportes Aviación | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1974 | 16 | 143 (143) | 404 | 0 | 5 / 0 | Santiago Morning | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1975 | 16 | 240 (240) | 722 | 0 | 0 / 1 | Universidad Católica | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1976 | 16 | 286 (286) | 828 | 0 | 3 / 2 | Ñublense | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1977 | 18 | 312 (312) | 886 | 0 | 1 / 1 | Coquimbo Unido | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1978 | 19 | 348 (348) | 947 | 0 | 1 / 1 | Santiago Wanderers | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1979 | 20 | 386 (386) | 1122 | 0 | 1 / 1 | Deportes Iquique | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1980 | 22 | 468 (468) | 1293 | 0 | 1 / 1 | San Luis de Quillota | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1981 | 22 | 468 (468) | 1277 | 0 | 1 / 2 | San Marcos de Arica | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1982 | 22 | 468 (468) | 1178 | 0 | 1 / 1 | Fernández Vial | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1983 | 24 | 408 (408) | 1148 | 0 | 6 / 1 | Cobresal | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1984 | 18 | 2 (2) | 7 | 0 | 3 / 0 | Unión La Calera | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1985 | 20 | 5 (5) | 11 | 0 | 6 / 0 | Trasandino | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1986 | 24 | 0 (0) | 0 | 0 | 3 / 0 | Lota Schwager | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1987 | 28 | 5 (5) | 15 | 0 | 3 / 0 | Deportes La Serena | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1988 | 24 | 7 (7) | 19 | 0 | 6 / 0 | Rangers de Talca | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1989 | 24 | 8 (8) | 28 | 0 | 6 / 1 | Universidad de Chile | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1990 | 24 | 10 (10) | 27 | 0 | 7 / 0 | Provincial Osorno | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1991 | 20 | 7 (7) | 18 | 0 | 7 / 0 | Deportes Temuco | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1992 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Provincial Osorno | - |
| 1993 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Rangers de Talca | RSSSF (chile93) |
| 1994 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportes Concepción | RSSSF (chile94) |
| 1995 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Santiago Wanderers | RSSSF (chile95) |
| 1996 | 16 | 244 (244) | 762 | 0 | 0 / 1 | Deportes La Serena | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1997 Apertura | 16 | 122 (122) | 367 | 0 | 0 / 1 | Rangers de Talca | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1997 Clausura | 16 | 120 (120) | 376 | 0 | 0 / 1 | Deportes Iquique | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1998 | 16 | 244 (244) | 703 | 0 | 1 / 0 | Cobresal | RSSSF (chile98) |
| 1999 | 15 | 308 (308) | 840 | 0 | 4 / 0 | Unión Española | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2000 | 16 | 288 (288) | 794 | 0 | 5 / 0 | Unión San Felipe | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2001 | 16 | 288 (288) | 772 | 0 | 5 / 0 | Deportes Temuco | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2002 | 16 | 338 (338) | 1006 | 973 | 5 / 1 | Deportes Puerto Montt | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2003 | 16 | 288 (288) | 850 | 844 | 3 / 2 | Everton de Viña del Mar | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2004 | 15 | 248 (248) | 704 | 699 | 3 / 3 | Deportes Melipilla | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2005 | 14 | 238 (238) | 613 | 606 | 3 / 2 | Santiago Morning | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2006 | 12 | 204 (204) | 525 | 518 | 3 / 0 | Deportes Melipilla | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2007 | 11 | 226 (226) | 503 | 494 | 2 / 0 | Provincial Osorno | RSSSF (chile07) |
| 2008 | 12 | 270 (270) | 699 | 696 | 1 / 2 | Curicó Unido | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2009 | 14 | 272 (272) | 706 | 703 | 3 / 4 | Unión San Felipe | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2010 | 14 | 227 (227) | 569 | 562 | 1 / 2 | Deportes Iquique | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2011 | 14 | 135 (135) | 358 | 321 | 5 / 0 | Deportes Antofagasta | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2012 | 14 | 2 (2) | 6 | 0 | 5 / 0 | San Marcos de Arica | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2013 Transición | 14 | 90 (90) | 219 | 0 | 2 / 0 | Universidad de Concepción | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2013/14 | 14 | 4 (4) | 8 | 0 | 2 / 0 | San Marcos de Arica | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2014/15 | 14 | 266 (266) | 682 | 0 | 1 / 0 | San Luis de Quillota | RSSSF (chile2015) |
| 2015/16 | 16 | 254 (254) | 670 | 0 | 3 / 0 | Deportes Temuco | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2016/17 | 15 | 210 (210) | 484 | 0 | 0 / 2 | Curicó Unido | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2017 Transición | 16 | 124 (124) | 319 | 0 | 1 / 0 | Unión La Calera | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2018 | 16 | 248 (248) | 620 | 0 | 1 / 0 | Coquimbo Unido | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2019 | 16 | 221 (221) | 519 | 0 | 1 / 0 | Santiago Wanderers | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2020 | 15 | 218 (218) | 549 | 0 | 1 / 0 | Ñublense | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2021 | 16 | 248 (248) | 604 | 0 | 0 / 2 | Coquimbo Unido | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2022 | 17 | 276 (276) | 649 | 0 | 1 / 0 | Magallanes | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2023 | 16 | 252 (252) | 651 | 0 | 0 / 1 | Cobreloa | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2024 | 16 | 252 (252) | 627 | 0 | 0 / 1 | Deportes La Serena | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2025 | 16 | 252 (252) | 595 | 0 | 1 / 0 | Universidad de Concepción | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2026 | 16 | 241 (241) | 636 | 0 | 1 / 0 | Cobreloa | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |

## Conferência e correções, edição a edição

### 1935

- Serie B: Campeão pela lista da RSSSF (chile2champ.html); sem jogos nem tabela completa nas fontes. A página da temporada da RSSSF traz só uma tabela incompleta ou a ordem final. Vice pelos historiais das Wikipédias em espanhol e em inglês (a RSSSF só dá o campeão; CHI2-020).
- a divisão de baixo da liga profissional; campeão pela lista da RSSSF e vice pelos historiais das Wikipédias em espanhol e em inglês (a RSSSF só dá o campeão; CHI2-020)

### 1936

- Serie B: Campeão pela lista da RSSSF (chile2champ.html); sem jogos nem tabela completa nas fontes. A página da temporada da RSSSF traz só uma tabela incompleta ou a ordem final. Vice pelos historiais das Wikipédias em espanhol e em inglês (a RSSSF só dá o campeão; CHI2-020).
- a divisão de baixo da liga profissional; campeão pela lista da RSSSF e vice pelos historiais das Wikipédias em espanhol e em inglês (a RSSSF só dá o campeão; CHI2-020)

### 1937

- Serie B: Campeão pela lista da RSSSF (chile2champ.html); sem jogos nem tabela completa nas fontes. A página da temporada da RSSSF traz só uma tabela incompleta ou a ordem final. Vice pelos historiais das Wikipédias em espanhol e em inglês (a RSSSF só dá o campeão; CHI2-020).
- a divisão de baixo da liga profissional; campeão pela lista da RSSSF e vice pelos historiais das Wikipédias em espanhol e em inglês (a RSSSF só dá o campeão; CHI2-020)

### 1938

- Serie B: Campeão pela lista da RSSSF (chile2champ.html); sem jogos nem tabela completa nas fontes. A página da temporada da RSSSF traz só uma tabela incompleta ou a ordem final. Vice pelos historiais das Wikipédias em espanhol e em inglês (a RSSSF só dá o campeão; CHI2-020).
- a divisão de baixo da liga profissional; campeão pela lista da RSSSF e vice pelos historiais das Wikipédias em espanhol e em inglês (a RSSSF só dá o campeão; CHI2-020)

### 1940

- Serie B: Campeão pela lista da RSSSF (chile2champ.html); sem jogos nem tabela completa nas fontes. A página da temporada da RSSSF traz só uma tabela incompleta ou a ordem final. Vice pelos historiais das Wikipédias em espanhol e em inglês (a RSSSF só dá o campeão; CHI2-020).
- a divisão de baixo da liga profissional; campeão pela lista da RSSSF e vice pelos historiais das Wikipédias em espanhol e em inglês (a RSSSF só dá o campeão; CHI2-020)

### 1941

- Serie B: o campeão é o Magallanes B (time reserva do Magallanes da 1ª): entra como "Magallanes (reservas)". Campeão pela lista da RSSSF (chile2champ.html); sem jogos nem tabela completa nas fontes. Vice pelos historiais das Wikipédias em espanhol e em inglês (a RSSSF só dá o campeão; CHI2-020).
- a divisão de baixo da liga profissional; campeão pela lista da RSSSF e vice pelos historiais das Wikipédias em espanhol e em inglês (a RSSSF só dá o campeão; CHI2-020)

### 1943

- División de Ascenso: Campeão pela lista da RSSSF (chile2champ.html); sem jogos nem tabela completa nas fontes. A RSSSF chama o torneio de División de Honor Amateur; o nome é o das Wikipédias em espanhol e em inglês (D-199 B). Vice pelas duas Wikipédias, quando elas dão.
- División de Ascenso (Asociación Central de Football até 1945, depois a Asociación de Football de Santiago, amadora); o campeão de 1945 subiu à 1ª divisão. A RSSSF a chama de División de Honor Amateur (D-199 B)

### 1944

- División de Ascenso: Campeão pela lista da RSSSF (chile2champ.html); sem jogos nem tabela completa nas fontes. A RSSSF chama o torneio de División de Honor Amateur; o nome é o das Wikipédias em espanhol e em inglês (D-199 B). Vice pelas duas Wikipédias, quando elas dão.
- División de Ascenso (Asociación Central de Football até 1945, depois a Asociación de Football de Santiago, amadora); o campeão de 1945 subiu à 1ª divisão. A RSSSF a chama de División de Honor Amateur (D-199 B)

### 1945

- División de Ascenso: Campeão pela lista da RSSSF (chile2champ.html); sem jogos nem tabela completa nas fontes. A RSSSF chama o torneio de División de Honor Amateur; o nome é o das Wikipédias em espanhol e em inglês (D-199 B). Vice pelas duas Wikipédias, quando elas dão.
- División de Ascenso (Asociación Central de Football até 1945, depois a Asociación de Football de Santiago, amadora); o campeão de 1945 subiu à 1ª divisão. A RSSSF a chama de División de Honor Amateur (D-199 B)

### 1946

- División de Ascenso: campeão Fortín Mapocho pelos historiais das Wikipédias em espanhol e em inglês (a lista da RSSSF diz "1946 not held"); sem vice nem jogos nas fontes (D-199 B).
- División de Ascenso (Asociación Central de Football até 1945, depois a Asociación de Football de Santiago, amadora); o campeão de 1945 subiu à 1ª divisão. A RSSSF a chama de División de Honor Amateur (D-199 B); campeão pelos historiais das Wikipédias em espanhol e em inglês (a lista da RSSSF diz "not held"; D-199 B)

### 1947

- División de Ascenso: Campeão pela lista da RSSSF (chile2champ.html); sem jogos nem tabela completa nas fontes. A RSSSF chama o torneio de División de Honor Amateur; o nome é o das Wikipédias em espanhol e em inglês (D-199 B). Vice Walter Müller só pela lista da RSSSF (fonte única: as Wikipédias não dão o vice de 1947).
- División de Ascenso (Asociación Central de Football até 1945, depois a Asociación de Football de Santiago, amadora); o campeão de 1945 subiu à 1ª divisão. A RSSSF a chama de División de Honor Amateur (D-199 B); vice Walter Müller só pela lista da RSSSF (fonte única: as Wikipédias não dão o vice de 1947)

### 1948

- División de Ascenso: Campeão pela lista da RSSSF (chile2champ.html); sem jogos nem tabela completa nas fontes. A RSSSF chama o torneio de División de Honor Amateur; o nome é o das Wikipédias em espanhol e em inglês (D-199 B). Vice pelas duas Wikipédias, quando elas dão.
- División de Ascenso (Asociación Central de Football até 1945, depois a Asociación de Football de Santiago, amadora); o campeão de 1945 subiu à 1ª divisão. A RSSSF a chama de División de Honor Amateur (D-199 B)

### 1949

- División de Honor Amateur: Campeão pela lista da RSSSF (chile2champ.html); sem jogos nem tabela completa nas fontes. Vice Maestranza Central pelas Wikipédias em espanhol e em inglês.
- División de Honor Amateur (Federación de Football de Chile, 1949-1953): a maior divisão fora do profissional enquanto não houve 2ª profissional; o campeão de 1949 subiu (D-199 B)

### 1950

- División de Honor Amateur: campeão Maestranza Central e vice Rangers pelos historiais das Wikipédias em espanhol (com nota de La Nación) e em inglês (a lista da RSSSF diz "1950-51 not held"); sem jogos nas fontes (D-199 B).
- División de Honor Amateur (Federación de Football de Chile, 1949-1953): a maior divisão fora do profissional enquanto não houve 2ª profissional; o campeão de 1949 subiu (D-199 B); campeão pelos historiais das Wikipédias em espanhol e em inglês (a lista da RSSSF diz "not held"; D-199 B)

### 1951

- División de Honor Amateur: campeão Thomas Bata (o Soinca Bata de Peñaflor) e vice Maestranza Central pelos historiais das Wikipédias em espanhol (com nota de La Nación) e em inglês (a lista da RSSSF diz "1950-51 not held"); sem jogos nas fontes (D-199 B).
- División de Honor Amateur (Federación de Football de Chile, 1949-1953): a maior divisão fora do profissional enquanto não houve 2ª profissional; o campeão de 1949 subiu (D-199 B); campeão pelos historiais das Wikipédias em espanhol e em inglês (a lista da RSSSF diz "not held"; D-199 B)

### 1952

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile52:313: Santiago National tabela [21, 9, 3, 9, 41, 41] jogos [21, 8, 3, 10, 41, 41] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile52:313: Maestranza Central tabela [21, 5, 8, 8, 29, 26] jogos [21, 6, 8, 7, 29, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- W.O./pontos para o visitante — Maestranza Central 3-0 Palestino (s/d): (win awarded to Palestino)

### 1953

- sem ocorrências

### 1954

- Campeão O'Higgins Braden, clube à parte do O'Higgins (D-198 A, 23/12/2026): o O'Higgins de Rancagua nasceu em 1955 da fusão do América com o O'Higgins Braden e não conta o título (Wikipédia es); a lista da RSSSF soma os dois ("O'Higgins-Braden").
- rebaixados: La Cruz FC (fontes: Wikipédia e RSSSF)

### 1955

- rebaixados: Santiago National (fontes: Wikipédia e RSSSF)

### 1956

- sem ocorrências

### 1957

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile57:305: Deportes La Serena tabela [27, 15, 6, 6, 57, 31] jogos [27, 15, 6, 6, 56, 30] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile57:305: Iberia tabela [27, 8, 6, 13, 36, 49] jogos [27, 8, 6, 13, 35, 48] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Deportes Linares (fontes: Wikipédia e RSSSF)

### 1958

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile58:391: Iberia tabela [27, 3, 9, 15, 27, 52] jogos [27, 3, 9, 15, 27, 54] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile58:391: Universidad Técnica del Estado tabela [27, 4, 5, 18, 32, 71] jogos [27, 4, 5, 18, 34, 71] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1959

- sem ocorrências

### 1960

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile60:416: Ñublense tabela [22, 9, 6, 7, 27, 29] jogos [22, 9, 6, 7, 30, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile60:416: Universidad Técnica del Estado tabela [22, 5, 4, 13, 26, 47] jogos [22, 5, 4, 13, 23, 50] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Alianza de Curicó (fontes: Wikipédia e RSSSF)

### 1961

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile61:390: Trasandino tabela [22, 11, 5, 6, 52, 42] jogos [22, 11, 5, 6, 52, 41] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile61:390: Deportes La Serena tabela [22, 9, 8, 5, 48, 30] jogos [22, 9, 8, 5, 47, 30] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile61:390: Magallanes tabela [22, 10, 5, 7, 37, 33] jogos [22, 9, 7, 6, 37, 33] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1962

- A "Regional Zona Central (Fourth Level)" da página (linha 703 em diante) fica de fora.

### 1963

- rebaixados: Valparaíso Ferroviario (fontes: Wikipédia e RSSSF)

### 1964

- sem ocorrências

### 1965

- sem ocorrências

### 1966

- rebaixados: Luis Cruz Martínez, Maestranza Central (fontes: Wikipédia e RSSSF)

### 1967

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile67:438: Deportes Concepción tabela [26, 18, 6, 2, 50, 21] jogos [25, 18, 5, 2, 49, 20] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — chile67:438: Deportes Antofagasta tabela [26, 8, 12, 6, 30, 30] jogos [27, 8, 13, 6, 31, 31] — sobram 1 jogo(s) do clube na página
- rebaixados: Deportes Ovalle (fontes: Wikipédia e RSSSF)

### 1968

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile68:668: Ñublense tabela [26, 13, 5, 8, 42, 31] jogos [26, 12, 7, 7, 42, 31] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixado nas fontes (RSSSF (chile68, linha 1125)), mas joga a edição seguinte desta liga: Iberia, não marcado

### 1969

- De 1969 a 1983 a seção da 2ª divisão da RSSSF abre com o "Campeonato de Apertura" (torneio sem título, com bônus para o Campeonato Oficial): fica de fora; o trecho começa no Campeonato Oficial. Os pontos de bônus estão nas tabelas (o ajuste vai para a classificação).
- rebaixados: Trasandino (fontes: Wikipédia e RSSSF)

### 1970

- De 1969 a 1983 a seção da 2ª divisão da RSSSF abre com o "Campeonato de Apertura" (torneio sem título, com bônus para o Campeonato Oficial): fica de fora; o trecho começa no Campeonato Oficial. Os pontos de bônus estão nas tabelas (o ajuste vai para a classificação).
- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile70:916: San Luis de Quillota tabela [26, 13, 6, 7, 49, 29] jogos [26, 14, 6, 6, 52, 29] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile70:916: San Antonio Unido tabela [26, 9, 6, 11, 32, 41] jogos [26, 8, 6, 12, 32, 44] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Municipal de Santiago (fontes: Wikipédia e RSSSF)

### 1971

- De 1969 a 1983 a seção da 2ª divisão da RSSSF abre com o "Campeonato de Apertura" (torneio sem título, com bônus para o Campeonato Oficial): fica de fora; o trecho começa no Campeonato Oficial. Os pontos de bônus estão nas tabelas (o ajuste vai para a classificação).
- rebaixados: Badminton (fontes: Wikipédia e RSSSF)

### 1972

- Rodada 25: "Lister Rossel 1-1 Bádminton" na RSSSF é o jogo do San Luis (o Bádminton caiu em 1971 e não joga 1972; com o jogo a linha do San Luis fecha com a tabela): CONSERTA_TEXTO.
- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.

### 1973

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile73:438: Deportes Aviación tabela [26, 15, 8, 3, 36, 19] jogos [26, 14, 9, 3, 36, 19] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile73:438: Santiago Morning tabela [26, 12, 9, 5, 44, 29] jogos [26, 12, 10, 4, 45, 29] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile73:438: Deportes Linares tabela [26, 7, 9, 10, 31, 40] jogos [26, 7, 9, 10, 31, 41] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Colchagua (fontes: Wikipédia e RSSSF)

### 1974

- A lista de campeões da RSSSF dá o Everton; a página da temporada da própria RSSSF (chile74, "Santiago Morning - Champions" na tabela final) e a Wikipédia em espanhol (as duas finais, com a revista Estadio) dão o Santiago Morning, com o Everton de vice: fica o Santiago Morning.
- campeão Santiago Morning pela página da temporada da RSSSF (chile74) e pela Wikipédia em espanhol; a lista de campeões da RSSSF dá o Everton, que foi o vice
- rebaixados: Coquimbo Unido (fontes: Wikipédia e RSSSF)
- W.O./pontos para o mandante — Malleco Unido Coquimbo Unido (s/d)

### 1975

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- CHI2-018 (D-75): o artilheiro da ficha da Wikipédia em espanhol (Jaime Fonseca, 24) saiu: fonte única (a RSSSF não tem o artilheiro da 2ª divisão de 1975).
- tabela publicada x jogos — chile75:587: Ñublense tabela [30, 17, 5, 8, 55, 44] jogos [30, 17, 5, 8, 53, 44] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile75:587: Unión San Felipe tabela [30, 14, 7, 9, 55, 33] jogos [30, 14, 7, 9, 56, 35] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile75:587: Trasandino tabela [30, 11, 11, 8, 49, 41] jogos [30, 11, 11, 8, 50, 41] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile75:587: Audax Italiano tabela [30, 11, 10, 9, 52, 46] jogos [30, 11, 10, 9, 52, 47] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile75:587: Iberia tabela [30, 10, 8, 12, 39, 43] jogos [30, 10, 8, 12, 40, 44] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile75:587: Deportes Linares tabela [30, 8, 8, 14, 40, 54] jogos [30, 8, 8, 14, 39, 55] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile75:587: Independiente de Cauquenes tabela [30, 5, 11, 14, 34, 62] jogos [30, 5, 11, 14, 35, 58] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Soinca Bata (fontes: Wikipédia e RSSSF)

### 1976

- tabela publicada x jogos — chile76:480: Audax Italiano tabela [21, 10, 7, 4, 28, 19] jogos [21, 10, 7, 4, 26, 17] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile76:480: Ferroviarios tabela [21, 7, 7, 7, 44, 37] jogos [21, 7, 7, 7, 43, 36] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile76:480: Unión San Felipe tabela [21, 6, 4, 11, 29, 36] jogos [21, 6, 4, 11, 29, 34] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile76:480: Unión La Calera tabela [21, 3, 7, 11, 26, 41] jogos [21, 3, 7, 11, 24, 41] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile76:490: Magallanes tabela [21, 7, 11, 3, 30, 22] jogos [21, 7, 11, 3, 30, 21] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile76:490: Iberia tabela [21, 6, 9, 6, 31, 25] jogos [21, 6, 9, 6, 30, 24] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile76:490: Independiente de Cauquenes tabela [21, 3, 6, 12, 31, 46] jogos [21, 3, 6, 12, 30, 46] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1977

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile77:471: Coquimbo Unido tabela [34, 18, 11, 5, 53, 30] jogos [34, 17, 11, 6, 51, 30] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile77:471: Rangers de Talca tabela [34, 18, 8, 8, 54, 37] jogos [34, 19, 8, 7, 54, 35] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile77:471: San Antonio Unido tabela [34, 10, 9, 15, 56, 67] jogos [34, 10, 9, 15, 56, 65] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile77:471: Magallanes tabela [34, 8, 8, 18, 44, 65] jogos [34, 8, 8, 18, 42, 65] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1978

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile78:867: Magallanes tabela [36, 16, 14, 6, 48, 35] jogos [36, 16, 14, 6, 47, 34] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile78:867: Deportes La Serena tabela [36, 16, 10, 10, 58, 46] jogos [36, 16, 10, 10, 59, 44] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile78:867: San Marcos de Arica tabela [36, 13, 9, 14, 45, 45] jogos [36, 13, 9, 14, 44, 45] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile78:867: Independiente de Cauquenes tabela [36, 12, 6, 18, 55, 60] jogos [36, 12, 6, 18, 53, 60] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1979

- De 1969 a 1983 a seção da 2ª divisão da RSSSF abre com o "Campeonato de Apertura" (torneio sem título, com bônus para o Campeonato Oficial): fica de fora; o trecho começa no Campeonato Oficial. Os pontos de bônus estão nas tabelas (o ajuste vai para a classificação).
- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile79:925: Deportes Iquique tabela [38, 23, 8, 7, 66, 39] jogos [38, 23, 8, 7, 66, 40] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile79:925: San Luis de Quillota tabela [38, 19, 9, 10, 64, 42] jogos [38, 19, 9, 10, 63, 42] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile79:925: Unión La Calera tabela [38, 15, 12, 11, 48, 45] jogos [38, 15, 12, 11, 48, 44] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile79:925: Malleco Unido tabela [38, 13, 10, 15, 55, 70] jogos [38, 13, 10, 15, 55, 71] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile79:925: Colchagua tabela [38, 13, 10, 15, 54, 77] jogos [38, 13, 10, 15, 54, 57] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile79:925: Rangers de Talca tabela [38, 11, 10, 17, 52, 57] jogos [38, 11, 10, 17, 53, 57] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile79:925: Curicó Unido tabela [38, 8, 10, 20, 42, 67] jogos [38, 8, 10, 20, 43, 67] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1980

- De 1969 a 1983 a seção da 2ª divisão da RSSSF abre com o "Campeonato de Apertura" (torneio sem título, com bônus para o Campeonato Oficial): fica de fora; o trecho começa no Campeonato Oficial. Os pontos de bônus estão nas tabelas (o ajuste vai para a classificação).
- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile80:988: Ñublense tabela [42, 20, 15, 7, 70, 45] jogos [42, 20, 15, 7, 69, 45] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile80:988: Huachipato tabela [42, 16, 15, 11, 58, 49] jogos [42, 16, 15, 11, 58, 48] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile80:988: San Marcos de Arica tabela [42, 18, 11, 13, 64, 60] jogos [42, 18, 11, 13, 64, 61] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile80:988: Unión La Calera tabela [42, 14, 14, 14, 53, 61] jogos [42, 14, 14, 14, 54, 61] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile80:988: San Antonio Unido tabela [42, 15, 11, 16, 68, 61] jogos [42, 15, 11, 16, 66, 61] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile80:988: Cobresal tabela [42, 15, 9, 18, 60, 64] jogos [42, 15, 9, 18, 60, 63] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile80:988: Independiente de Cauquenes tabela [42, 11, 12, 19, 52, 75] jogos [42, 11, 12, 19, 51, 74] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile80:988: Curicó Unido tabela [42, 9, 13, 20, 42, 66] jogos [42, 9, 13, 20, 43, 66] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Curicó Unido, Independiente de Cauquenes (fontes: Wikipédia e RSSSF)

### 1981

- De 1969 a 1983 a seção da 2ª divisão da RSSSF abre com o "Campeonato de Apertura" (torneio sem título, com bônus para o Campeonato Oficial): fica de fora; o trecho começa no Campeonato Oficial. Os pontos de bônus estão nas tabelas (o ajuste vai para a classificação).
- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile81:896: San Marcos de Arica tabela [42, 20, 12, 10, 66, 54] jogos [42, 20, 12, 10, 66, 53] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile81:896: Rangers de Talca tabela [42, 18, 13, 11, 64, 53] jogos [42, 18, 13, 11, 65, 53] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile81:896: Deportes Linares tabela [42, 20, 6, 16, 72, 57] jogos [42, 20, 6, 16, 71, 57] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile81:896: Trasandino tabela [42, 19, 7, 16, 56, 51] jogos [42, 19, 7, 16, 56, 52] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile81:896: Huachipato tabela [42, 16, 11, 15, 70, 59] jogos [42, 16, 11, 15, 71, 59] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile81:896: Unión La Calera tabela [42, 14, 14, 14, 67, 60] jogos [42, 14, 14, 14, 64, 60] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile81:896: Deportes Ovalle tabela [42, 12, 10, 20, 43, 56] jogos [42, 12, 10, 20, 42, 56] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile81:915: Colchagua tabela [42, 7, 17, 18, 40, 78] jogos [42, 7, 17, 18, 39, 75] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1982

- De 1969 a 1983 a seção da 2ª divisão da RSSSF abre com o "Campeonato de Apertura" (torneio sem título, com bônus para o Campeonato Oficial): fica de fora; o trecho começa no Campeonato Oficial. Os pontos de bônus estão nas tabelas (o ajuste vai para a classificação).
- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile82:933: Trasandino tabela [42, 22, 9, 11, 68, 47] jogos [42, 23, 9, 10, 69, 46] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile82:933: San Antonio Unido tabela [42, 19, 14, 9, 48, 29] jogos [42, 18, 14, 10, 47, 30] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile82:933: Malleco Unido tabela [42, 8, 10, 24, 32, 63] jogos [42, 8, 10, 24, 32, 62] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile82:933: Ferroviarios tabela [42, 11, 4, 27, 53, 84] jogos [42, 11, 4, 27, 52, 84] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Ferroviarios (fontes: Wikipédia e RSSSF)

### 1983

- O Campeonato de Apertura e a copa curta entre clubes da 2ª divisão (linhas 1558-1645) ficam de fora; o trecho começa no Campeonato Oficial.
- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile83:2305: Deportes Laja tabela [33, 15, 12, 6, 55, 38] jogos [36, 16, 12, 8, 66, 51] — sobram 3 jogo(s) do clube na página
- tabela publicada x jogos — chile83:2305: Malleco Unido tabela [33, 12, 16, 5, 47, 30] jogos [36, 12, 16, 8, 55, 45] — sobram 3 jogo(s) do clube na página
- tabela publicada x jogos — chile83:2305: Deportes La Serena tabela [33, 15, 10, 8, 54, 46] jogos [36, 17, 11, 8, 67, 53] — sobram 3 jogo(s) do clube na página
- tabela publicada x jogos — chile83:2305: Coquimbo Unido tabela [33, 14, 9, 10, 58, 38] jogos [36, 16, 10, 10, 67, 44] — sobram 3 jogo(s) do clube na página
- tabela publicada x jogos — chile83:2305: San Antonio Unido tabela [33, 10, 8, 15, 36, 54] jogos [36, 10, 8, 18, 37, 61] — sobram 3 jogo(s) do clube na página
- tabela publicada x jogos — chile83:2305: Deportes Ovalle tabela [33, 10, 7, 16, 31, 41] jogos [36, 12, 7, 17, 38, 43] — sobram 3 jogo(s) do clube na página
- tabela publicada x jogos — chile83:2305: Curicó Unido tabela [33, 6, 13, 14, 38, 58] jogos [36, 9, 13, 14, 46, 59] — sobram 3 jogo(s) do clube na página
- tabela publicada x jogos — chile83:2305: Ñublense tabela [33, 9, 6, 18, 37, 51] jogos [36, 10, 6, 20, 39, 59] — sobram 3 jogo(s) do clube na página
- rebaixados: RSSSF x Wikipédia: San Antonio Unido só na RSSSF (RSSSF (chile83, linha 2375)); marcado (não joga a edição seguinte)
- rebaixados: RSSSF x Wikipédia: Ñublense só na RSSSF (RSSSF (chile83, linha 2375)); marcado (não joga a edição seguinte)
- rebaixados: Colchagua, San Antonio Unido, Santiago Morning, Ñublense (fontes: RSSSF; Wikipédia e RSSSF)

### 1984

- Só as tabelas da RSSSF (as páginas de 1984 a 1986 são as da Copa Chile; a "Second Level Cup" fica de fora).
- a fase regular e as liguillas só com as tabelas; jogos das finais (RSSSF)
- fases só com a tabela publicada (sem os jogos): Fase final (chilecup84:145); Primeira fase NORTE (chilecup84:119); Primeira fase SUR (chilecup84:130): os números delas entram na campanha da classificação
- rebaixados: Deportes Laja, General Velásquez, Iván Mayo (fontes: Wikipédia)

### 1985

- Só as tabelas da RSSSF (as páginas de 1984 a 1986 são as da Copa Chile; a "Second Level Cup" fica de fora).
- a fase regular e as liguillas só com as tabelas; jogos das finais (RSSSF)
- fases só com a tabela publicada (sem os jogos): Fase final A (chilecup85:152); Fase final B (chilecup85:159); Grupo do rebaixamento (chilecup85:166); Primeira fase NORTE (chilecup85:124); Primeira fase NORTE (chilecup85:129); Primeira fase SUR (chilecup85:136): os números delas entram na campanha da classificação
- rebaixados das fontes não reconhecidos como clube desta edição: Santiago Morning (Santiago Morning, fora da edição)
- rebaixados: Deportes Victoria, Super Lo Miranda (fontes: Wikipédia)

### 1986

- Só as tabelas da RSSSF (as páginas de 1984 a 1986 são as da Copa Chile; a "Second Level Cup" fica de fora).
- a fase regular e as liguillas só com as tabelas; jogos das finais (RSSSF)
- fases só com a tabela publicada (sem os jogos): Fase final (chilecup86:156); Fase única NORTE (chilecup86:124); Fase única SUR (chilecup86:138): os números delas entram na campanha da classificação

### 1987

- A fase regular só com as tabelas da RSSSF (os números delas entram na campanha); os jogos são os das liguillas de acesso e de descenso.
- a fase regular só com as tabelas; jogos das liguillas (RSSSF)
- fases só com a tabela publicada (sem os jogos): Primeira fase NORTE (chile87:99); Primeira fase SUR (chile87:115): os números delas entram na campanha da classificação
- rebaixados: RSSSF x Wikipédia: Soinca Bata só na Wikipédia (ficha da Wikipédia (es_1987)); marcado (não joga a edição seguinte)
- rebaixados: Deportes Laja, Deportes Santa Cruz, Iván Mayo, Quintero Unido, Soinca Bata (fontes: Wikipédia; Wikipédia e RSSSF)

### 1988

- A fase regular só com as tabelas da RSSSF (os números delas entram na campanha); os jogos são os das liguillas de acesso e de descenso.
- a fase regular só com as tabelas; jogos das liguillas (RSSSF)
- fases só com a tabela publicada (sem os jogos): Fase final A (chile88:189); Fase final B (chile88:199); Grupo do rebaixamento (chile88:211); Primeira fase NORTE (chile88:153); Primeira fase SUR (chile88:169): os números delas entram na campanha da classificação
- rebaixados: Malleco Unido (fontes: Wikipédia)

### 1989

- A fase regular só com as tabelas da RSSSF (os números delas entram na campanha); os jogos são os das liguillas de acesso e de descenso.
- a fase regular só com as tabelas; jogos das liguillas (RSSSF)
- tabela publicada x jogos — chile89:232: Santiago Wanderers tabela [2, 1, 1, 0, 7, 4] jogos [3, 2, 1, 0, 11, 5] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — chile89:232: Unión San Felipe tabela [2, 1, 1, 0, 4, 3] jogos [3, 1, 1, 1, 5, 7] — sobram 1 jogo(s) do clube na página
- fases só com a tabela publicada (sem os jogos): Grupo do rebaixamento A (chile89:190); Grupo do rebaixamento B (chile89:199); Grupo do rebaixamento C (chile89:208); Primeira fase NORTE (chile89:149); Primeira fase SUR (chile89:163); Primeira fase SUR (chile89:181): os números delas entram na campanha da classificação
- rebaixados: Unión La Calera (fontes: Wikipédia)

### 1990

- A fase regular só com as tabelas da RSSSF (os números delas entram na campanha); os jogos são os das liguillas de acesso e de descenso.
- a fase regular só com as tabelas; jogos das liguillas (RSSSF)
- fases só com a tabela publicada (sem os jogos): Fase final A (chile90:323); Fase final B (chile90:341); Grupo do rebaixamento A (chile90:332); Grupo do rebaixamento B (chile90:349); Primeira fase NORTE (chile90:290); Primeira fase SUR (chile90:304): os números delas entram na campanha da classificação
- rebaixados: Curicó Unido, Deportes Valdivia, General Velásquez, San Luis de Quillota (fontes: Wikipédia)

### 1991

- A fase regular só com as tabelas da RSSSF (os números delas entram na campanha); os jogos são os das liguillas de acesso e de descenso.
- a fase regular só com as tabelas; jogos das liguillas (RSSSF)
- fases só com a tabela publicada (sem os jogos): Fase final A (chile91:778); Fase final B (chile91:781); Grupo do rebaixamento (chile91:791); Primeira fase NORTE (chile91:749); Primeira fase NORTE (chile91:752); Primeira fase SUR (chile91:761): os números delas entram na campanha da classificação
- rebaixados: Cobreandino, Deportes Linares, Deportes Ovalle, Lozapenco, Ñublense (fontes: Wikipédia)

### 1992

- A RSSSF não tem a 2ª divisão de 1992 (nem tabela); a Wikipédia em espanhol também não tem os jogos. Só o campeão.
- só o campeão (lista da RSSSF); sem jogos nas fontes

### 1993

- só as tabelas (RSSSF)
- rebaixados: Magallanes (fontes: Wikipédia)

### 1994

- só as tabelas (RSSSF)
- rebaixados: Lota Schwager (fontes: Wikipédia)

### 1995

- só as tabelas (RSSSF)
- rebaixados: Unión La Calera (fontes: Wikipédia)

### 1996

- A Tercera División da página (linha 1177 em diante) fica de fora.
- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile96:802: Cobresal tabela [30, 16, 7, 7, 78, 43] jogos [30, 16, 7, 7, 76, 43] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Colchagua (fontes: Wikipédia e RSSSF)

### 1997 Apertura

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile97:500: Ñublense tabela [15, 2, 5, 8, 23, 38] jogos [15, 2, 4, 9, 23, 38] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1997 Clausura

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile97:708: San Marcos de Arica tabela [15, 4, 2, 9, 21, 31] jogos [15, 4, 2, 9, 22, 31] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Deportes Santa Cruz (fontes: Wikipédia)

### 1998

- A Tercera División da página (linha 1002 em diante) fica de fora.
- rebaixados das fontes não reconhecidos como clube desta edição: Prov. Osorno (RSSSF chile98:999; Provincial Osorno, fora da edição)
- rebaixados: Regional Atacama (fontes: Wikipédia e RSSSF)

### 1999

- rebaixados: Colchagua (fontes: Wikipédia e RSSSF)

### 2000

- O "APERTURA" (fase de grupos) e o "NACIONAL" (o campeonato de 30 rodadas) estão juntos na página: o Apertura vira fase ("Apertura").
- rebaixados: Ñublense (fontes: Wikipédia e RSSSF)

### 2001

- rebaixados: Deportes Linares (fontes: Wikipédia e RSSSF)
- decidido fora de campo — Deportes Linares 0-1 Everton de Viña del Mar (2001-09-08): abandoned at 0-1 in 71'; result stood

### 2002

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- CHI2-023: autores com erro de digitação da página ("78-pen", "39pe") corrigidos no texto (CONSERTA_TEXTO).
- O "Sixth Place Playoff" do grupo A (Deportes Melipilla 2-1 Deportes La Serena, 15/09, em Viña del Mar, com juvenis; chile02:1658) é desempate do 6º lugar: sai da tabela do grupo e da campanha.
- tabela publicada x jogos — chile02:1825: Magallanes tabela [14, 2, 4, 8, 16, 26] jogos [13, 2, 3, 8, 15, 25] — a outra tabela publicada (chile02) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — chile02:1825: San Marcos de Arica tabela [14, 2, 4, 8, 19, 30] jogos [13, 2, 3, 8, 18, 29] — a outra tabela publicada (chile02) fecha com os jogos: o erro é desta tabela
- corrigido — Deportes Melipilla x Deportes La Serena (2002-09-15): "Sixth Place Playoff" (chile02:1658), desempate entre os empatados em 6º do grupo A: fora da tabela do grupo (que fecha com os 14 jogos de cada um)
- rebaixados: Deportes Iquique (fontes: Wikipédia e RSSSF)
- abandonado/suspenso, sem valer — San Marcos de Arica Lota Schwager (2002-05-25): abandoned at 0-0 in 44'
- abandonado/suspenso, sem valer — San Marcos de Arica 1-1 Magallanes (2002-06-08): abandoned at 1-1 in 85';

### 2003

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- CHI2-023: autores com erro de digitação da página (colchete, parêntese ou "pe" a mais) corrigidos no texto (CONSERTA_TEXTO); "result stood" vai para a nota do jogo.
- tabela publicada x jogos — chile03:1248: Deportes Melipilla tabela [6, 1, 3, 2, 6, 9] jogos [6, 1, 3, 2, 6, 8] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile03:1418: Deportes Melipilla tabela [30, 13, 7, 10, 44, 38] jogos [30, 13, 8, 9, 43, 34] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile03:1418: Deportes Ovalle tabela [30, 4, 9, 17, 39, 59] jogos [30, 4, 8, 18, 40, 63] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 2004

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile04:1448: Deportes Concepción tabela [16, 7, 6, 3, 28, 18] jogos [16, 7, 6, 3, 28, 19] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile04:1448: Naval de Talcahuano tabela [16, 7, 5, 4, 23, 18] jogos [16, 7, 5, 4, 23, 17] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile04:1901: Deportes Melipilla tabela [28, 15, 4, 9, 50, 41] jogos [38, 20, 9, 9, 69, 49] — sobram 10 jogo(s) do clube na página
- tabela publicada x jogos — chile04:1901: Unión La Calera tabela [28, 13, 6, 9, 46, 38] jogos [38, 17, 9, 12, 59, 54] — sobram 10 jogo(s) do clube na página
- tabela publicada x jogos — chile04:1901: Deportes Copiapó tabela [28, 11, 7, 10, 37, 33] jogos [38, 14, 9, 15, 51, 52] — sobram 10 jogo(s) do clube na página
- tabela publicada x jogos — chile04:1915: Naval de Talcahuano tabela [30, 14, 11, 5, 46, 33] jogos [40, 16, 13, 11, 56, 45] — sobram 10 jogo(s) do clube na página
- tabela publicada x jogos — chile04:1915: Deportes Concepción tabela [30, 12, 11, 7, 44, 38] jogos [40, 16, 14, 10, 56, 50] — sobram 10 jogo(s) do clube na página
- tabela publicada x jogos — chile04:1915: O'Higgins tabela [30, 12, 9, 9, 56, 43] jogos [40, 14, 14, 12, 66, 54] — sobram 10 jogo(s) do clube na página

### 2005

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- CHI2-023: autores com erro de digitação da página (colchete, parêntese ou "pe" a mais) corrigidos no texto (CONSERTA_TEXTO); "result stood" vai para a nota do jogo.
- tabela publicada x jogos — chile05:1433: Naval de Talcahuano tabela [8, 5, 0, 3, 20, 12] jogos [7, 4, 0, 3, 17, 10] — a diferença vem de Ñublense x Naval de Talcahuano (2005-03-27), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — chile05:1433: Ñublense tabela [8, 2, 3, 3, 15, 13] jogos [7, 2, 3, 2, 13, 10] — a diferença vem de Ñublense x Naval de Talcahuano (2005-03-27), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — chile05:1646: Santiago Morning tabela [26, 16, 4, 6, 60, 34] jogos [26, 16, 4, 6, 42, 25] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile05:1646: Deportes Antofagasta tabela [26, 15, 6, 5, 43, 20] jogos [26, 15, 6, 5, 37, 16] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile05:1646: Provincial Osorno tabela [26, 11, 10, 5, 51, 39] jogos [26, 11, 10, 5, 38, 27] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile05:1646: Ñublense tabela [26, 13, 5, 8, 53, 44] jogos [26, 13, 5, 8, 38, 31] — a diferença vem de Ñublense x Naval de Talcahuano (2005-03-27), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — chile05:1646: O'Higgins tabela [26, 9, 8, 9, 41, 35] jogos [26, 9, 8, 9, 27, 24] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile05:1646: San Marcos de Arica tabela [26, 11, 5, 10, 42, 39] jogos [26, 11, 5, 10, 33, 31] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile05:1646: Deportes Ovalle tabela [26, 11, 7, 8, 44, 43] jogos [26, 11, 7, 8, 34, 33] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile05:1646: Lota Schwager tabela [26, 11, 2, 13, 46, 53] jogos [26, 11, 2, 13, 32, 36] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile05:1646: San Luis de Quillota tabela [26, 9, 9, 8, 42, 47] jogos [26, 9, 9, 8, 33, 31] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile05:1646: Magallanes tabela [26, 9, 5, 12, 42, 46] jogos [26, 9, 5, 12, 31, 34] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile05:1646: Unión La Calera tabela [26, 10, 2, 14, 41, 47] jogos [26, 10, 2, 14, 34, 36] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile05:1646: Fernández Vial tabela [26, 8, 5, 13, 34, 57] jogos [26, 8, 5, 13, 28, 43] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile05:1646: Deportes Copiapó tabela [26, 3, 7, 16, 26, 51] jogos [26, 3, 7, 16, 20, 42] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile05:1646: Naval de Talcahuano tabela [26, 5, 7, 14, 43, 53] jogos [26, 5, 7, 14, 23, 41] — a diferença vem de Ñublense x Naval de Talcahuano (2005-03-27), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- rebaixados: RSSSF x Wikipédia: Deportes Ovalle só na Wikipédia (ficha da Wikipédia (es_2005)); marcado (não joga a edição seguinte)
- rebaixados: RSSSF x Wikipédia: Naval de Talcahuano só na Wikipédia (ficha da Wikipédia (es_2005)); marcado (não joga a edição seguinte)
- rebaixados: RSSSF x Wikipédia: San Marcos de Arica só na Wikipédia (ficha da Wikipédia (es_2005)); marcado (não joga a edição seguinte)
- rebaixados das fontes não reconhecidos como clube desta edição: Melipilla (RSSSF chile05:2224; Deportes Melipilla, fora da edição)
- rebaixados: Deportes Ovalle, Naval de Talcahuano, San Marcos de Arica (fontes: Wikipédia)
- abandonado/suspenso, sem valer — Ñublense 2-3 Naval de Talcahuano (2005-03-27): abandoned at 2-3 in 75';

### 2006

- CHI2-023: autores com erro de digitação da página (colchete, parêntese ou "pe" a mais) corrigidos no texto (CONSERTA_TEXTO); "result stood" vai para a nota do jogo.
- rebaixados: Magallanes (fontes: Wikipédia e RSSSF)

### 2007

- CHI2-023: autores com erro de digitação da página (colchete, parêntese ou "pe" a mais) corrigidos no texto (CONSERTA_TEXTO); "result stood" vai para a nota do jogo.
- rebaixados: Deportes Temuco (fontes: Wikipédia e RSSSF)

### 2008

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- tabela publicada x jogos — chile08:1867: Coquimbo Unido tabela [22, 11, 7, 4, 38, 29] jogos [24, 12, 7, 5, 41, 32] — a outra tabela publicada (chile08) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — chile08:1867: Deportes Iquique tabela [22, 9, 5, 8, 23, 23] jogos [24, 10, 5, 9, 26, 26] — a outra tabela publicada (chile08) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — chile08:2272: Coquimbo Unido tabela [44, 20, 11, 13, 66, 51] jogos [46, 21, 11, 14, 69, 54] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — chile08:2272: Deportes Iquique tabela [44, 18, 14, 12, 50, 41] jogos [46, 19, 14, 13, 53, 44] — sobram 2 jogo(s) do clube na página
- rebaixados: Fernández Vial (fontes: Wikipédia e RSSSF)

### 2009

- Apertura e Clausura com a etapa regional (zonas Norte e Sul) e a nacional: a tabela de cada torneio inteiro é conferida com as duas etapas. as linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- CHI2-023: autores com erro de digitação da página (colchete, parêntese ou "pe" a mais) corrigidos no texto (CONSERTA_TEXTO); "result stood" vai para a nota do jogo.
- tabela publicada x jogos — chile09:1495: San Luis de Quillota tabela [19, 8, 7, 4, 25, 12] jogos [18, 8, 7, 3, 25, 9] — a diferença vem de San Luis de Quillota x Deportes Copiapó (2009-02-07), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — chile09:1495: Deportes Copiapó tabela [19, 4, 5, 10, 12, 24] jogos [18, 3, 5, 10, 9, 24] — a diferença vem de San Luis de Quillota x Deportes Copiapó (2009-02-07), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — chile09:1645: San Luis de Quillota tabela [6, 2, 2, 2, 4, 6] jogos [5, 2, 2, 1, 4, 3] — a outra tabela publicada (chile09) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — chile09:1645: Deportes Copiapó tabela [6, 1, 1, 4, 4, 8] jogos [5, 0, 1, 4, 1, 8] — a outra tabela publicada (chile09) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — chile09:1944: San Luis de Quillota tabela [19, 11, 6, 2, 24, 12] jogos [21, 11, 7, 3, 26, 15] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — chile09:1944: Santiago Wanderers tabela [19, 10, 8, 1, 29, 12] jogos [21, 11, 9, 1, 32, 14] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — chile09:2376: Santiago Wanderers tabela [38, 19, 14, 5, 62, 31] jogos [40, 20, 15, 5, 65, 33] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — chile09:2376: San Luis de Quillota tabela [38, 19, 13, 6, 49, 24] jogos [39, 19, 14, 6, 51, 24] — a diferença vem de San Luis de Quillota x Deportes Copiapó (2009-02-07), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — chile09:2376: Deportes Copiapó tabela [38, 7, 9, 22, 27, 54] jogos [37, 6, 9, 22, 24, 54] — a diferença vem de San Luis de Quillota x Deportes Copiapó (2009-02-07), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- rebaixados: Deportes Melipilla (fontes: Wikipédia e RSSSF)
- decidido fora de campo — San Luis de Quillota Deportes Copiapó (2009-02-07): in Limache; awarded

### 2010

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- CHI2-023: autores com erro de digitação da página (colchete, parêntese ou "pe" a mais) corrigidos no texto (CONSERTA_TEXTO); "result stood" vai para a nota do jogo.
- tabela publicada x jogos — chile2010:1449: Unión Temuco tabela [24, 12, 5, 7, 35, 27] jogos [23, 11, 5, 7, 32, 26] — a diferença vem de Rangers de Talca x Unión Temuco (2010-03-28), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — chile2010:1449: Rangers de Talca tabela [24, 8, 4, 12, 26, 33] jogos [23, 8, 4, 11, 25, 30] — a diferença vem de Rangers de Talca x Unión Temuco (2010-03-28), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — chile2010:2007: Curicó Unido tabela [14, 6, 4, 4, 19, 12] jogos [15, 6, 5, 4, 19, 12] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — chile2010:2007: Unión Temuco tabela [14, 6, 2, 6, 19, 22] jogos [15, 6, 3, 6, 19, 22] — sobram 1 jogo(s) do clube na página
- rebaixados: Provincial Osorno (fontes: Wikipédia e RSSSF)
- abandonado/suspenso, sem valer — Rangers de Talca 1-3 Unión Temuco (2010-03-28): abandoned at 1-3 in 79';

### 2011

- fases só com a tabela publicada (sem os jogos): Clausura A (chile2011:1460); Clausura B (chile2011:1469): os números delas entram na campanha da classificação
- rebaixados: Deportes Copiapó (fontes: Wikipédia e RSSSF)

### 2012

- A RSSSF e a Wikipédia em espanhol só têm as tabelas e as fases finais da Primera B de 2012.
- a RSSSF e a Wikipédia só têm as tabelas e as fases finais
- fases só com a tabela publicada (sem os jogos): Apertura A (chile2012:212); Apertura B (chile2012:221); Clausura A (chile2012:238); Clausura B (chile2012:247): os números delas entram na campanha da classificação
- rebaixados: Deportes Puerto Montt (fontes: Wikipédia e RSSSF)

### 2013 Transición

- sem ocorrências

### 2013/14

- A RSSSF e a Wikipédia em espanhol só têm as tabelas e a liguilla do 2º acesso.
- fases só com a tabela publicada (sem os jogos): Apertura (chile2014:697); Clausura (chile2014:716): os números delas entram na campanha da classificação
- rebaixados: Naval de Talcahuano (fontes: Wikipédia)

### 2014/15

- CHI2-025: as datas dos jogos da fase regular vêm do anexo da Wikipédia em espanhol ("Anexo:Primera B de Chile 2014-2015 - Resultados de la Fase Regular", es_2014-15-resultados.txt), pelo mesmo mandante, visitante e placar.
- CHI2-025 (reconferência de 29/12/2026): os 3 jogos da Fecha 23 que o anexo data de "18 de enero de 2014" (Curicó Unido 0-1 Rangers, Santiago Morning 1-3 Deportes Temuco e San Luis 1-2 Everton; linhas 2288, 2318 e 2333) ficam com 18/01/2015 e uma nota: o ano é erro de digitação, os outros jogos da rodada são de 17 e 18/01/2015.
- anexo es_2014-15-resultados.txt:2283: data 2014-01-18 fora da temporada: 2015-01-18, o ano da rodada (nota)
- anexo es_2014-15-resultados.txt:2313: data 2014-01-18 fora da temporada: 2015-01-18, o ano da rodada (nota)
- anexo es_2014-15-resultados.txt:2328: data 2014-01-18 fora da temporada: 2015-01-18, o ano da rodada (nota)
- CHI2-025: 266 datas pelo anexo da Wikipédia (es_2014-15-resultados.txt, 266 jogos); 0 jogos sem par único
- rebaixados: Lota Schwager (fontes: Wikipédia)

### 2015/16

- Os jogos são os da Wikipédia em espanhol (primeira e segunda rodada e a liguilla pós-temporada); da RSSSF ficam as tabelas e os jogos que a Wikipédia não traz (o mesmo jogo com outro nome de fase sai).
- CHI2-026: as liguillas pós-temporada da Wikipédia em espanhol são do Apertura ("primera rueda") e do Clausura ("segunda rueda"): "Apertura: Semifinal/Final" e "Clausura: Semifinal/Final"; a "Final de la Liguilla por el 2º Ascenso" (Everton x Deportes Puerto Montt) é a "Final da promoção".
- rebaixados: RSSSF x Wikipédia: Deportes Concepción só na Wikipédia (ficha da Wikipédia (es_2015-16)); marcado (não joga a edição seguinte)
- rebaixados: Deportes Barnechea, Deportes Concepción (fontes: Wikipédia; Wikipédia e RSSSF)

### 2016/17

- tabela publicada x jogos — chile2017:593: Santiago Morning tabela [28, 12, 6, 10, 36, 30] jogos [28, 12, 6, 10, 36, 29] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile2017:593: Iberia tabela [28, 7, 7, 14, 41, 51] jogos [28, 7, 7, 14, 40, 51] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2016-17:512: Santiago Morning tabela [28, 12, 6, 10, 36, 30] jogos [28, 12, 6, 10, 36, 29] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2016-17:512: Iberia tabela [28, 7, 7, 14, 41, 51] jogos [28, 7, 7, 14, 40, 51] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 2017 Transición

- A final da Liguilla de Promoción (Unión La Calera x Santiago Wanderers, o último da 1ª divisão) é a promoção contra a 1ª divisão: fase "Desempate da promoção", fora da campanha; o Wanderers sai da classificação (CHI2-006). A semifinal (San Marcos de Arica x La Calera) é interna da 2ª e fica.
- CHI2-025: os pênaltis da volta da final da promoção (Santiago Wanderers 0-1 Unión La Calera, 4-5) já estavam no pacote desde a parte 1c (leitor comum da Wikipédia, {{small}}).
- rebaixados: Iberia (fontes: Wikipédia e RSSSF)

### 2018

- rebaixados: San Marcos de Arica (fontes: Wikipédia e RSSSF)

### 2019

- sem ocorrências

### 2020

- A tabela da Wikipédia em espanhol (linha 2798) vem com vitórias, empates e derrotas zerados: fica fora da conferência; a da RSSSF fecha com os jogos.
- tabela wiki-es_2020:2798 fora da conferência: tabela da Wikipédia com vitórias, empates e derrotas zerados (a da RSSSF, chile2020, fecha com os jogos)
- rebaixados: Deportes Valdivia (fontes: Wikipédia e RSSSF)

### 2021

- Os jogos são os da Wikipédia em espanhol; a tabela da RSSSF difere em gols de alguns clubes (sem outra fonte com os jogos).
- San Marcos de Arica (CHI2-010, CHI2-016): o Tribunal de Disciplina da ANFP tirou 23 pontos (caso Zederick Vega, jogador mal inscrito em 12 jogos) e deu 0-3 ao Barnechea (em campo 2-1, 25/07); o Cobreloa x San Marcos da rodada 17 ("# - #" na página) foi dado 0-3 ao San Marcos. Com isso a campanha dá os 16 pontos das tabelas da RSSSF e da Wikipédia (Wikipédia em espanhol (Primera B de Chile 2021, seção "Sanciones")). O "[-1]" da RSSSF no San Marcos sai (é a outra forma de chegar aos 16); o do Cobreloa fica (marca explícita da RSSSF; a Wikipédia não tem punição do Cobreloa).
- A promoção Deportes Copiapó x Huachipato (22 e 26/01/2022, seção "Promoción") é contra o 15º da 1ª divisão: fase "Desempate da promoção (contra a 1ª divisão)", fora da campanha (CHI2-006).
- tabela publicada x jogos — chile2021:692: Coquimbo Unido tabela [30, 14, 13, 3, 42, 22] jogos [30, 14, 13, 3, 40, 22] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile2021:692: Deportes Copiapó tabela [30, 14, 10, 6, 49, 36] jogos [30, 14, 10, 6, 47, 36] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile2021:692: Santiago Morning tabela [30, 13, 12, 5, 43, 26] jogos [30, 12, 12, 6, 40, 30] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile2021:692: Deportes Temuco tabela [30, 13, 10, 7, 44, 28] jogos [30, 13, 10, 7, 42, 29] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile2021:692: Deportes Puerto Montt tabela [30, 12, 12, 6, 34, 30] jogos [30, 11, 13, 6, 33, 32] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile2021:692: Deportes Santa Cruz tabela [30, 12, 9, 9, 36, 37] jogos [30, 12, 9, 9, 35, 37] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile2021:692: Magallanes tabela [30, 9, 14, 7, 38, 34] jogos [30, 9, 14, 7, 37, 35] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile2021:692: Deportes Iquique tabela [30, 11, 7, 12, 52, 45] jogos [30, 10, 7, 13, 51, 49] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile2021:692: Fernández Vial tabela [30, 11, 7, 12, 45, 39] jogos [30, 9, 7, 14, 41, 43] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile2021:692: San Luis de Quillota tabela [30, 9, 13, 8, 33, 32] jogos [30, 8, 13, 9, 30, 33] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile2021:692: Unión San Felipe tabela [30, 10, 6, 14, 34, 40] jogos [30, 9, 6, 15, 32, 43] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile2021:692: Cobreloa tabela [30, 8, 10, 12, 35, 38] jogos [30, 7, 10, 13, 32, 38] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile2021:692: Universidad de Concepción tabela [30, 7, 12, 11, 32, 37] jogos [30, 7, 12, 11, 32, 38] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile2021:692: Deportes Barnechea tabela [30, 5, 9, 16, 28, 44] jogos [30, 5, 9, 16, 26, 46] — a diferença vem de San Marcos de Arica x Deportes Barnechea (2021-07-25), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — chile2021:692: San Marcos de Arica tabela [30, 3, 8, 19, 11, 60] jogos [30, 10, 9, 11, 34, 33] — a diferença vem de San Marcos de Arica x Deportes Barnechea (2021-07-25), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — wiki-es_2021:400: Santiago Morning tabela [30, 13, 12, 5, 43, 26] jogos [30, 12, 12, 6, 40, 30] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2021:400: Deportes Puerto Montt tabela [30, 12, 12, 6, 34, 30] jogos [30, 11, 13, 6, 33, 32] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2021:400: Deportes Iquique tabela [30, 11, 7, 12, 52, 45] jogos [30, 10, 7, 13, 51, 49] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2021:400: Fernández Vial tabela [30, 11, 7, 12, 45, 40] jogos [30, 9, 7, 14, 41, 43] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2021:400: San Luis de Quillota tabela [30, 9, 13, 8, 33, 32] jogos [30, 8, 13, 9, 30, 33] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2021:400: Rangers de Talca tabela [30, 10, 8, 12, 37, 41] jogos [30, 9, 8, 13, 34, 42] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2021:400: Unión San Felipe tabela [30, 10, 6, 14, 34, 40] jogos [30, 9, 6, 15, 32, 43] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2021:400: Cobreloa tabela [30, 8, 9, 13, 35, 38] jogos [30, 7, 10, 13, 32, 38] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2021:400: Deportes Barnechea tabela [30, 5, 9, 16, 28, 44] jogos [30, 5, 9, 16, 26, 46] — a diferença vem de San Marcos de Arica x Deportes Barnechea (2021-07-25), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — wiki-es_2021:400: San Marcos de Arica tabela [30, 3, 7, 20, 16, 55] jogos [30, 10, 9, 11, 34, 33] — a diferença vem de San Marcos de Arica x Deportes Barnechea (2021-07-25), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- corrigido — San Marcos de Arica x Deportes Barnechea (2021-07-25): 0-3 do Tribunal de Disciplina da ANFP ("San Marcos de Arica fue sancionado con un marcador de 0-3 frente a Barnechea", Wikipédia em espanhol (Primera B de Chile 2021, seção "Sanciones")); em campo 2-1 (transfermarkt)
- rebaixados: San Marcos de Arica (fontes: Wikipédia e RSSSF)
- W.O./pontos para o visitante — San Marcos de Arica 0-3 Deportes Barnechea (2021-07-25)

### 2022

- rebaixados: Deportes Melipilla, Fernández Vial (fontes: Wikipédia)

### 2023

- CHI2-016: La Serena x Deportes Iquique (23/09) foi 0-0 em campo; o Tribunal de Disciplina deu o 0-3 ao Iquique (La Serena escalou um suspenso): sem gols, pontos para o Iquique (D-59).
- CHI2-017: Deportes Puerto Montt 0-0 Cobreloa e San Luis 1-0 Deportes Temuco (06/03) ficam: a tabela da RSSSF (chile2023) fecha com os dois placares da Wikipédia; o transfermarkt (1-2 e 0-3) fica sozinho.
- tabela publicada x jogos — chile2023:579: Deportes Iquique tabela [30, 14, 10, 6, 54, 39] jogos [30, 14, 10, 6, 51, 39] — a diferença vem de Deportes La Serena x Deportes Iquique (2023-09-23), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — chile2023:579: Deportes La Serena tabela [30, 13, 5, 12, 38, 39] jogos [30, 13, 5, 12, 38, 36] — a diferença vem de Deportes La Serena x Deportes Iquique (2023-09-23), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- corrigido — Deportes La Serena x Deportes Iquique (2023-09-23): 0-3 do Tribunal de Disciplina da ANFP (05/10/2023: o La Serena escalou Henry Sanhueza, suspenso); em campo 0-0 (nota da Wikipédia em espanhol, Primera B de Chile 2023)
- rebaixados: Deportes Puerto Montt (fontes: Wikipédia e RSSSF)
- W.O./pontos para o visitante — Deportes La Serena 0-3 Deportes Iquique (2023-09-23)

### 2024

- As linhas que não fecham são de 1 gol ou de um resultado entre a tabela da RSSSF e os jogos da própria página (ou de um jogo que falta nela); sem outra fonte com os jogos.
- CHI2-016: os três jogos cancelados do Barnechea (com Recoleta, Rangers e La Serena) e Santiago Wanderers x Universidad de Concepción (não disputado) são decisão do tribunal: W.O. sem gols (D-59), com a nota.
- CHI2-017: La Serena x Santiago Morning (31/07) é 1-0 (tabela da RSSSF, tabela da Wikipédia e transfermarkt), não 2-1 como a linha do jogo na Wikipédia.
- tabela publicada x jogos — chile2024:793: Deportes La Serena tabela [30, 21, 7, 2, 42, 15] jogos [30, 21, 7, 2, 39, 15] — a diferença vem de Deportes Barnechea x Deportes La Serena (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — chile2024:793: Rangers de Talca tabela [30, 14, 8, 8, 42, 32] jogos [30, 14, 8, 8, 39, 32] — a diferença vem de Rangers de Talca x Deportes Barnechea (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — chile2024:793: Deportes Recoleta tabela [30, 11, 7, 12, 38, 35] jogos [30, 11, 7, 12, 35, 35] — a diferença vem de Deportes Barnechea x Deportes Recoleta (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — chile2024:793: Universidad de Concepción tabela [30, 11, 7, 12, 33, 39] jogos [30, 11, 7, 12, 30, 39] — a diferença vem de Santiago Wanderers x Universidad de Concepción (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — chile2024:793: Santiago Wanderers tabela [30, 9, 11, 10, 45, 39] jogos [30, 9, 11, 10, 45, 36] — a diferença vem de Santiago Wanderers x Universidad de Concepción (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — chile2024:793: Deportes Barnechea tabela [30, 14, 8, 8, 51, 39] jogos [30, 14, 8, 8, 51, 30] — a diferença vem de Deportes Barnechea x Deportes Recoleta (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- corrigido — Deportes Barnechea x Deportes Recoleta (None): cancelado; 0-3 do Tribunal Autónomo de Disciplina contra o Barnechea (nota da Wikipédia em espanhol, Primera B de Chile 2024): W.O. sem gols (D-59)
- corrigido — Deportes La Serena x Santiago Morning (2024-07-31): 1-0 pela tabela da RSSSF (chile2024:793), pela tabela da própria Wikipédia (Deportes La Serena 42-15, Santiago Morning 35-35) e pelo transfermarkt; a linha do jogo na Wikipédia dá 2-1
- corrigido — Rangers de Talca x Deportes Barnechea (None): cancelado; 0-3 do Tribunal Autónomo de Disciplina contra o Barnechea (nota da Wikipédia em espanhol, Primera B de Chile 2024): W.O. sem gols (D-59)
- corrigido — Deportes Barnechea x Deportes La Serena (None): cancelado; 0-3 do Tribunal Autónomo de Disciplina contra o Barnechea (nota da Wikipédia em espanhol, Primera B de Chile 2024): W.O. sem gols (D-59)
- corrigido — Santiago Wanderers x Universidad de Concepción (None): não disputado; 0-3 do tribunal contra o Santiago Wanderers (nota da Wikipédia em espanhol, Primera B de Chile 2024): W.O. sem gols (D-59)
- rebaixados: Deportes Barnechea (fontes: Wikipédia e RSSSF)
- W.O./pontos para o visitante — Deportes Barnechea 0-3 Deportes Recoleta (s/d)
- W.O./pontos para o mandante — Rangers de Talca 3-0 Deportes Barnechea (s/d)
- W.O./pontos para o visitante — Deportes Barnechea 0-3 Deportes La Serena (s/d)
- W.O./pontos para o visitante — Santiago Wanderers 0-3 Universidad de Concepción (s/d)

### 2025

- campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2020)
- rebaixados: Santiago Morning (fontes: Wikipédia e RSSSF)

### 2026

- campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2020; D-30: a temporada terminou em 13/12/2026)
- rebaixados: Rangers de Talca (fontes: Wikipédia)

