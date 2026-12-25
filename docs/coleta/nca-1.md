# Campeonato Nicaraguense (Campeonato Nacional / Liga Primera) — coleta de dados

Gerado por `python coleta/nca-1/importar.py`. Pacote em `data/coleta/nca-1/pacote/`.

**Edições:** 95, uma por título, como a lista de campeões da RSSSF (`nicachamp.html`, 95 títulos). Escopo aprovado pelo Guilherme em 15/12/2026 (opção A: a lista inteira). Um campeão por ano de 1933 a 2002/03 (os anos "not played" da lista, 1935-38, 1952, 1957, 1962-64 e 1978-79, não têm edição); Apertura e Clausura em 2003/04 e 2004/05; um título por temporada de 2005/06 a 2016/17 (o Apertura e o Clausura são fases da edição; decide a final entre os dois campeões, ou ganha quem venceu os dois); Apertura e Clausura de 2017/18 ao Apertura 2026 (`nica2027.html`, depois da final de 19/12/2026; ordem do Guilherme de 23/12).

**Edições sem jogos (46) e com parte dos jogos (10):** de 1933 a 1984 só o campeão; de 1985 a 1996/97 o campeão, o vice e as finais ou semifinais que as páginas trazem; 1997/98 e 2011/12, as tabelas e a fase final (a página não tem todos os jogos da fase de liga).

**Fonte:** RSSSF (`data/coleta/nca-1/rsssf/`; datas de fundação em `nicafound.html`). A ESPN não cobre a liga.

**Clubes:** nomes e identidades no começo de `coleta/nca-1/clubes_nca.py` (MINT = Walter Ferretti; Municipal Jalapa = ART Jalapa; Export Sébaco = Club Sport Sébaco; San Francisco FC = Masachapa FC = San Francisco Masachapa; Indígenas de Matagalpa = Matagalpa FC; Deportivo Jalapa e ART Jalapa, Deportivo Masachapa e San Francisco Masachapa separados). Homônimos de clubes de outros países levam a cidade ou o país: América de Managua, Juventus de Managua, Ferrocarril de Managua, Club Atlético de Managua, La Salle (Nicarágua), León (Nicarágua), UCA (Nicarágua).

**Pontos:** 3 por vitória nas tabelas da RSSSF (de 1997/98 em diante); antes, 2 (não há tabelas).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1933 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Alas | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1934 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Club Atlético de Managua | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1939 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Lido | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1940 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1941 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1942 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1943 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1944 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1945 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1946 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Ferrocarril de Managua | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1947 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Colegio C-A | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1948 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Ferrocarril de Managua | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1949 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1950 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Aduana | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1951 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Aduana | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1953 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1954 | 0 | 0 (0) | 0 | 0 | 0 / 0 | La Salle (Nicarágua) | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1955 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Aduana | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1956 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1958 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Club Atlético de Managua | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1959 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1960 | 0 | 0 (0) | 0 | 0 | 0 / 0 | La Nica | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1961 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Santa Cecilia | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1965 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Santa Cecilia | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1966 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Flor de Caña | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1967 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Flor de Caña | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1968 | 0 | 0 (0) | 0 | 0 | 0 / 0 | UCA (Nicarágua) | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1969 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1970 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1971 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Santa Cecilia | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1972 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Santa Cecilia | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1973 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Santa Cecilia | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1974 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1975 | 0 | 0 (0) | 0 | 0 | 0 / 0 | UCA (Nicarágua) | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1976 | 0 | 0 (0) | 0 | 0 | 0 / 0 | UCA (Nicarágua) | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1977 | 0 | 0 (0) | 0 | 0 | 0 / 0 | UCA (Nicarágua) | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1980 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Búfalos | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1981 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1982 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1983 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1984 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Masaya | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1985 | 2 | 1 (1) | 3 | 0 | 0 / 0 | América de Managua | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1986 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Masaya | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1987 | 2 | 1 (1) | 4 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1988 | 3 | 2 (2) | 7 | 0 | 0 / 0 | América de Managua | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1989 | 3 | 2 (2) | 13 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1990 | 4 | 3 (3) | 8 | 0 | 0 / 0 | América de Managua | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1991 | 3 | 2 (2) | 5 | 0 | 0 / 0 | Real Estelí | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1992 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1993 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus de Managua | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1994 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus de Managua | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1994/95 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1995/96 | 4 | 4 (4) | 7 | 0 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1996/97 | 4 | 5 (5) | 15 | 3 | 0 / 0 | Diriangén | lista de campeões da RSSSF (nicachamp.html; campeão e vice) |
| 1997/98 | 10 | 55 (55) | 179 | 0 | 0 / 0 | Walter Ferretti | RSSSF (nica98) |
| 1998/99 | 10 | 139 (139) | 443 | 0 | 0 / 0 | Real Estelí | calculada (fase alcançada, pontos, saldo, gols pró) |
| 1999/00 | 8 | 124 (124) | 411 | 18 | 1 / 0 | Diriangén | RSSSF (nica00 + jogos da fase final) |
| 2000/01 | 10 | 135 (135) | 456 | 0 | 3 / 0 | Walter Ferretti | RSSSF (nica01 + jogos da fase final) |
| 2001/02 | 10 | 126 (126) | 380 | 15 | 2 / 0 | Deportivo Jalapa | RSSSF (nica02 + jogos da fase final) |
| 2002/03 | 10 | 126 (126) | 387 | 1 | 2 / 0 | Real Estelí | RSSSF (nica03 + jogos da fase final) |
| 2003 Apertura | 10 | 96 (96) | 306 | 1 | 1 / 0 | Real Estelí | RSSSF (nica04 + jogos da fase final) |
| 2004 Clausura | 8 | 42 (42) | 135 | 1 | 1 / 0 | Real Estelí | RSSSF (nica04 + jogos da fase final) |
| 2004 Apertura | 10 | 96 (95) | 331 | 1 | 1 / 0 | Diriangén | RSSSF (nica05 + jogos da fase final) |
| 2005 Clausura | 10 | 66 (66) | 196 | 48 | 2 / 0 | Diriangén | RSSSF (nica05 + jogos da fase final) |
| 2005/06 | 10 | 164 (164) | 493 | 6 | 2 / 0 | Diriangén | RSSSF (nica06 + jogos da fase final) |
| 2006/07 | 10 | 163 (162) | 601 | 16 | 2 / 0 | Real Estelí | RSSSF (nica07 + jogos da fase final) |
| 2007/08 | 10 | 192 (192) | 563 | 506 | 2 / 0 | Real Estelí | RSSSF (nica08 + jogos da fase final) |
| 2008/09 | 10 | 162 (162) | 489 | 482 | 2 / 0 | Real Estelí | RSSSF (nica09 + jogos da fase final) |
| 2009/10 | 8 | 142 (142) | 367 | 358 | 3 / 0 | Real Estelí | RSSSF (nica2010 + jogos da fase final) |
| 2010/11 | 8 | 143 (142) | 371 | 355 | 4 / 0 | Real Estelí | RSSSF (nica2011 + jogos da fase final) |
| 2011/12 | 8 | 4 (4) | 14 | 0 | 0 / 0 | Real Estelí | RSSSF (nica2012) |
| 2012/13 | 8 | 140 (140) | 348 | 7 | 4 / 0 | Real Estelí | RSSSF (nica2013 + jogos da fase final) |
| 2013/14 | 10 | 193 (192) | 545 | 541 | 2 / 0 | Real Estelí | RSSSF (nica2014 + jogos da fase final) |
| 2014/15 | 10 | 194 (194) | 520 | 491 | 2 / 0 | Walter Ferretti | RSSSF (nica2015 + jogos da fase final) |
| 2015/16 | 10 | 194 (194) | 560 | 503 | 2 / 0 | Real Estelí | RSSSF (nica2016 + jogos da fase final) |
| 2016/17 | 10 | 198 (198) | 604 | 34 | 3 / 0 | Real Estelí | RSSSF (nica2017 + jogos da fase final) |
| 2017 Apertura | 10 | 98 (98) | 263 | 0 | 1 / 0 | Walter Ferretti | RSSSF (nica2018 + jogos da fase final) |
| 2018 Clausura | 10 | 98 (98) | 281 | 0 | 1 / 0 | Diriangén | RSSSF (nica2018 + jogos da fase final) |
| 2018 Apertura | 10 | 98 (98) | 262 | 1 | 1 / 0 | Managua FC | RSSSF (nica2019 + jogos da fase final) |
| 2019 Clausura | 10 | 98 (98) | 323 | 0 | 1 / 0 | Real Estelí | RSSSF (nica2019 + jogos da fase final) |
| 2019 Apertura | 10 | 98 (98) | 225 | 0 | 1 / 0 | Real Estelí | RSSSF (nica2020 + jogos da fase final) |
| 2020 Clausura | 10 | 98 (98) | 234 | 0 | 1 / 0 | Real Estelí | RSSSF (nica2020 + jogos da fase final) |
| 2020 Apertura | 10 | 98 (98) | 250 | 0 | 1 / 0 | Real Estelí | RSSSF (nica2021 + jogos da fase final) |
| 2021 Clausura | 10 | 98 (98) | 273 | 0 | 1 / 0 | Diriangén | RSSSF (nica2021 + jogos da fase final) |
| 2021 Apertura | 10 | 98 (98) | 291 | 1 | 1 / 0 | Diriangén | RSSSF (nica2022 + jogos da fase final) |
| 2022 Clausura | 10 | 98 (98) | 272 | 0 | 1 / 0 | Diriangén | RSSSF (nica2022 + jogos da fase final) |
| 2022 Apertura | 10 | 98 (98) | 280 | 0 | 1 / 0 | Real Estelí | RSSSF (nica2023 + jogos da fase final) |
| 2023 Clausura | 10 | 98 (98) | 273 | 0 | 1 / 0 | Real Estelí | RSSSF (nica2023 + jogos da fase final) |
| 2023 Apertura | 10 | 98 (98) | 271 | 0 | 1 / 0 | Diriangén | RSSSF (nica2024 + jogos da fase final) |
| 2024 Clausura | 10 | 98 (98) | 291 | 0 | 1 / 0 | Diriangén | RSSSF (nica2024 + jogos da fase final) |
| 2024 Apertura | 10 | 98 (98) | 284 | 0 | 1 / 0 | Diriangén | RSSSF (nica2025 + jogos da fase final) |
| 2025 Clausura | 10 | 98 (98) | 263 | 0 | 1 / 0 | Managua FC | RSSSF (nica2025 + jogos da fase final) |
| 2025 Apertura | 10 | 98 (98) | 299 | 0 | 1 / 0 | Diriangén | RSSSF (nica2026 + jogos da fase final) |
| 2026 Clausura | 10 | 98 (98) | 280 | 0 | 1 / 0 | Real Estelí | RSSSF (nica2026 + jogos da fase final) |
| 2026 Apertura | 10 | 98 (98) | 294 | 0 | 1 / 0 | Real Estelí | RSSSF (nica2027 + jogos da fase final) |

## Conferência e correções, edição a edição

### 1933

- 1º campeonato nacional (RSSSF nica33: quatro participantes, Alas, Sporting Club de Corinto, Metropolitano de León e Diriangén); sem tabela nem jogos

### 1934

- RSSSF nica34: o Diriangén abandonou quando liderava, em protesto contra a Asesoría Nacional de Deportes, e o Club Atlético ficou com o título; sem tabela nem jogos

### 1939

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1940

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1941

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1942

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1943

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1944

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1945

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1946

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1947

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1948

- RSSSF nica48: Ferrocarril e Diriangén terminaram empatados em pontos; o Diriangén não aceitou o desempate em três jogos em Managua e perdeu por W.O.; Ferrocarril campeão; sem tabela completa nem jogos

### 1949

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1950

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1951

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época; a Wikipédia es/en chama esta edição de 1951-52 (mesmo campeão); fica o rótulo da lista da RSSSF

### 1953

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1954

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1955

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1956

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época; a Wikipédia es/en chama esta edição de 1956-57 (mesmo campeão); fica o rótulo da lista da RSSSF

### 1958

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1959

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1960

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1961

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época; a Wikipédia es/en chama esta edição de 1961-62 (mesmo campeão); fica o rótulo da lista da RSSSF

### 1965

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época; a Wikipédia es/en chama esta edição de 1964-65 (mesmo campeão); fica o rótulo da lista da RSSSF

### 1966

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1967

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1968

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1969

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1970

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1971

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1972

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1973

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1974

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1975

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1976

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1977

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época; a Wikipédia es/en chama esta edição de 1977-78 (mesmo campeão); fica o rótulo da lista da RSSSF

### 1980

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época; a Wikipédia es/en chama esta edição de 1979-80 (mesmo campeão); fica o rótulo da lista da RSSSF

### 1981

- RSSSF nica81: Liguilla com Conarca e Diriangén (uma vitória cada); Diriangén campeão; sem tabela nem jogos

### 1982

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1983

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1984

- só o campeão (lista da RSSSF, nicachamp.html): a RSSSF não tem tabelas nem jogos desta época

### 1985

- sem ocorrências

### 1986

- só o campeão (lista da RSSSF); a página de 1986 lista só os participantes

### 1987

- sem ocorrências

### 1988

- final América bt Diriangén: vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- vitória do mandante sem placar conhecido — América de Managua Diriangén (s/d)

### 1989

- a página nica89 põe na final "América bt Walter Ferretti", a mesma linha da página de 1990; a lista de campeões da RSSSF dá o Diriangén campeão de 1989: vale a lista, e a final de nica89 sai (CORRIGE)
- Diriangén 3-2 América: o único resultado conhecido do Hexagonal ("Known Result")
- corrigido — América de Managua x Walter Ferretti (None): final repetida da página de 1990; campeão de 1989 pela lista: Diriangén

### 1990

- final América bt Walter Ferretti: vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- do Hexagonal só os dois resultados conhecidos
- vitória do mandante sem placar conhecido — América de Managua Walter Ferretti (s/d)

### 1991

- sem ocorrências

### 1992

- só o campeão (lista da RSSSF): a RSSSF não tem página desta temporada

### 1993

- só o campeão (lista da RSSSF): a RSSSF não tem página desta temporada

### 1994

- só o campeão (lista da RSSSF): a RSSSF não tem página desta temporada

### 1994/95

- só o campeão e o vice (RSSSF nica95)

### 1995/96

- nicacup96: da fase de liga só um jogo (San Marcos 1-0 Diriangén, 07/01/1996); semifinais e final

### 1996/97

- sem ocorrências

### 1997/98

- a classificação é a tabela publicada (27 rodadas, sem os gols); a ordem do Hexagonal fica no campeão e no vice da lista (Walter Ferretti campeão, Masachapa vice)
- os jogos adiados e remarcados da página que vêm sem data ficam sem data (não herdam a da rodada de cima)

### 1998/99

- a tabela da página é a da 25ª rodada (as rodadas 26 e 27 vêm depois, e três jogos ficaram sem placar: "Chinandega - Jalapa", "San Marcos - Barrio Cuba", "Matagalpa - Jalapa"); a classificação é calculada (D-02: fase alcançada e todos os jogos)
- "FC Carazo (San Marcos)" da tabela é o San Marcos dos jogos (San Marcos FC)
- tabela nica99:18 fora da conferência: tabela depois da 25ª rodada (a página a repete na linha 216; as rodadas 26 e 27 vêm depois)
- tabela nica99:218 fora da conferência: tabela depois da 25ª rodada (as rodadas 26 e 27 vêm depois, linha 238)
- W.O./pontos para o mandante — San Marcos FC Barrio Cuba (1998-11-29): forfeit
- vitória do mandante sem placar conhecido — Deportivo Jalapa Matagalpa FC (1998-11-29)
- W.O./pontos para o mandante — Deportivo Jalapa Walter Ferretti (1998-12-20): forfeit
- W.O./pontos para o mandante — Diriangén Matagalpa FC (1999-03-28): forfeit; Matagalpa did not show
- W.O./pontos para o mandante — Real Estelí Deportivo Bautista (1999-03-28): forfeit; Bautista did not show
- W.O./pontos para o mandante — Real Estelí Walter Ferretti (1999-06-27): originally awarded to Estelí since
- vitória do mandante sem placar conhecido — Deportivo Jalapa Walter Ferretti (s/d)

### 1999/00

- Chinandega: a tabela marca "Relegated", mas a página diz "Chinandega's relegation apparently revoked" (jogou 2000/01): não conta como rebaixado
- disputa do 3º lugar "San Marcos w/o Estelí [Estelí dns]": W.O. para o San Marcos (entra na conta dos dois clubes); o San Marcos fica em 3º e o Real Estelí em 4º
- decidido fora de campo — Deportivo Jalapa Diriangén (1999-12-26): awd 3-0, Diriangén dns
- decidido fora de campo — Chinandega FC Barrio Cuba (2000-02-27): awd 3-0, Barrio dns
- W.O./pontos para o mandante — San Marcos FC Real Estelí (s/d): Estelí dns

### 2000/01

- decidido fora de campo — Deportivo Bluefields Matiguás (2001-02-04): Matiguás dns; awarded 3-0
- decidido fora de campo — San Marcos FC Real Madriz (2001-04-29): San Marcos dns; presumably awarded 0-3
- decidido fora de campo — Deportivo Bluefields Chinandega FC (2001-03-04): awarded 3-0, Chinandega dns
- decidido fora de campo — Real Estelí Deportivo Masachapa (2001-03-11): awarded 3-0, Masachapa forfeit

### 2001/02

- decidido fora de campo — San Marcos FC Chinandega FC (2001-12-16): awarded 3-0, Chinandega dns
- decidido fora de campo — Deportivo Bluefields Deportivo Masachapa (2001-12-23): awarded 3-0, Masachapa abandoned match
- decidido fora de campo — Parmalat Chinandega FC (2002-01-13): awarded 3-0; Chinandega retired from the championship

### 2002/03

- decidido fora de campo — Real Estelí Barrio Cuba (2002-12-08): awarded 3-0, Barrio Cuba dns due to transport problems
- decidido fora de campo — Deportivo Bluefields 3-0 Deportivo Jalapa (2002-12-15): awarded 3-0, Jalapa dns

### 2003 Apertura

- decidido fora de campo — Deportivo Bluefields San Marcos FC (2003-11-09): awarded 3-0
- decidido fora de campo — San Marcos FC Parmalat (2003-11-16): awarded 0-3
- decidido fora de campo — Deportivo Bluefields Masatepe (2003-11-23): awarded 0-3; in San Marcos; Bluefields dns
- decidido fora de campo — Real Estelí San Marcos FC (2003-11-23): awarded 3-0

### 2004 Clausura

- sem ocorrências

### 2004 Apertura

- decidido fora de campo — Walter Ferretti Masatepe (2004-09-05): awarded 0-3 to Masatepe; Ferretti suspended for debts to FA
- decidido fora de campo — Real Estelí Deportivo Bluefields (2004-09-12): awarded 3-0; Bluefields dns
- não jogado — Deportivo Masachapa Deportivo Bluefields (2004-10-16): Bluefields dns

### 2005 Clausura

- decidido fora de campo — Parmalat Deportivo Masachapa (2005-01-16): awarded 3-0; Masachapa dns
- decidido fora de campo — Deportivo Masachapa Deportivo Jalapa (2005-01-23): awarded 0-3; Masachapa withdrew
- decidido fora de campo — Real Madriz Deportivo Masachapa (s/d): awarded 3-0; Masachapa withdrew; data entre 29/01/2005 e 30/01/2005 (a página dá só o intervalo)
- decidido fora de campo — Deportivo Masachapa Walter Ferretti (2005-02-06): awarded 0-3; Masachapa withdrew
- decidido fora de campo — Atlético Estelí Deportivo Masachapa (2005-02-13): awarded 3-0; Masachapa withdrew
- decidido fora de campo — Deportivo Masachapa Deportivo Bluefields (s/d): awarded 0-3; Masachapa withdrew; data entre 26/02/2005 e 27/02/2005 (a página dá só o intervalo)

### 2005/06

- América x Real Estelí de 30/10/2005 (Apertura, rodada 15): não jogado por choque de uniformes; o árbitro deu 3-0 ao América, mas a federação mandou jogar de novo: vale o jogo de 16/11 (Real Estelí 1-0), e o de 30/10 sai
- título decidido na "Overall Championship Final" entre o campeão do Apertura (Diriangén) e o do Clausura (Real Estelí): Diriangén pelo gol fora
- corrigido — América de Managua x Real Estelí (2005-10-30): não jogado em 30/10 (choque de uniformes); a federação mandou jogar de novo, e o jogo de 16/11 é o que vale
- decidido fora de campo — Deportivo Jalapa Deportivo Bluefields (s/d): awarded 3-0, Bluefields dns; data entre 13/08/2005 e 14/08/2005 (a página dá só o intervalo)
- decidido fora de campo — Deportivo Bluefields Atlético Estelí (2006-03-04): awarded 3-0, Atlético dns

### 2006/07

- a página não traz final entre os campeões: a final do Clausura (Real Estelí x Real Madriz) é seguida de "Champions: Real Estelí"; campeão e vice pela lista
- Scorpión rebaixado à força ("NB: Scorpión forcibly relegated to third level"): fica no fim, abaixo do Bluefields, como na tabela acumulada ("-.Scorpión", abaixo da linha; NCA1-003)
- decidido fora de campo — Diriangén Deportivo Bluefields (2006-09-14): awarded 3-0, Bluefields dns
- decidido fora de campo — Deportivo Bluefields Deportivo Jalapa (2006-10-22): awarded 3-0, Jalapa dns
- não jogado — Masatepe Scorpión (2006-10-29): Scorpión dns due to traffic jams
- decidido fora de campo — Deportivo Bluefields Diriangén (2006-11-19): awarded 3-0, Diriangén dns
- decidido fora de campo — Walter Ferretti Scorpión (2006-11-19): awarded 3-0, Scorpión showed with six players
- decidido fora de campo — Real Madriz Diriangén (2006-11-25): awarded 3-0, originally 1-0; Diriangén fielded suspended player (Milton Bustos)
- decidido fora de campo — América de Managua San Marcos FC (2007-02-04): awarded 0-3, originally 0-1; América played in unauthorised uniforms
- decidido fora de campo — Deportivo Jalapa San Marcos FC (2007-02-21): awarded 3-0, San Marcos dns
- decidido fora de campo — Diriangén Scorpión (2007-03-25): awarded 3-0, Scorpión dns

### 2007/08

- Real Estelí ganhou o Apertura e o Clausura: campeão sem final
- decidido fora de campo — Masatepe Deportivo Jalapa (2007-10-31): awarded 3-0, Jalapa dns
- decidido fora de campo — Walter Ferretti Deportivo Jalapa (2008-03-02): awarded 3-0, Jalapa dns
- decidido fora de campo — Deportivo Jalapa Real Madriz (2008-03-09): awarded 0-3
- decidido fora de campo — Deportivo Jalapa Deportivo Bluefields (2008-03-16): awarded 0-3
- decidido fora de campo — Real Estelí Deportivo Jalapa (2008-03-30): awarded 3-0
- decidido fora de campo — Deportivo Ocotal Deportivo Jalapa (2008-04-06): awarded 3-0
- decidido fora de campo — Deportivo Jalapa América de Managua (2008-04-13): awarded 0-3
- decidido fora de campo — Masatepe Deportivo Jalapa (2008-04-20): awarded 3-0
- decidido fora de campo — Deportivo Jalapa San Marcos FC (2008-04-27): awarded 0-3
- decidido fora de campo — Diriangén Deportivo Jalapa (2008-05-04): awarded 3-0
- decidido fora de campo — Deportivo Jalapa Walter Ferretti (2008-05-21): awarded 0-3
- decidido fora de campo — Real Madriz Deportivo Jalapa (2008-05-25): awarded 3-0
- decidido fora de campo — Deportivo Bluefields Deportivo Jalapa (2008-06-01): awarded 3-0
- decidido fora de campo — Deportivo Ocotal Deportivo Bluefields (2008-06-08): awarded 3-0, Bluefields dns
- decidido fora de campo — Deportivo Jalapa Real Estelí (2008-06-08): awarded 0-3

### 2008/09

- Real Estelí ganhou o Apertura e o Clausura: campeão sem final
- decidido fora de campo — Real Estelí Deportivo Bluefields (2008-11-16): awarded 3-0, Bluefields dns

### 2009/10

- a "Grand Final" (Real Estelí x Walter Ferretti) vem depois da tabela acumulada na página: entra como a final da temporada

### 2010/11

- anulado — América de Managua 7-1 Real Madriz (2011-04-03): annulled
- decidido fora de campo — América de Managua Real Madriz (2011-05-29): awarded 0-3, América dns

### 2011/12

- Real Estelí ganhou o Apertura e o Clausura: campeão sem final; a página só tem as tabelas e as finais, e a classificação é a tabela acumulada (o vice é o 2º dela, o Managua FC, e não o Diriangén, que perdeu a final do Clausura: a lista da RSSSF não dá vice)

### 2012/13

- Real Estelí ganhou o Apertura e o Clausura: campeão sem final
- decidido fora de campo — Walter Ferretti Real Estelí (2013-06-08): awarded to Real Estelí; abandoned at 0-1 in 67' due to crowd trouble

### 2013/14

- Real Estelí ganhou o Apertura e o Clausura: campeão sem final; a lista da RSSSF não dá vice, e a classificação é a calculada (D-02): o Walter Ferretti (finalista do Apertura) fica à frente do Diriangén (finalista do Clausura) pelos pontos
- abandonado/suspenso, sem valer — Chinandega FC Diriangén (2014-02-23): abandoned at 0-0 in 24' due to lack of safety

### 2014/15

- sem ocorrências

### 2015/16

- decidido fora de campo — Walter Ferretti Chinandega FC (2015-09-30): awarded 0-3; originally 2-1, Ferretti used too many (6) foreign players

### 2016/17

- Real Estelí ganhou o Apertura e o Clausura: campeão sem final
- decidido fora de campo — Chinandega FC Nandasmo (2016-09-25): awarded 3-0; abandoned at 1-1, Nandasmo walked off

### 2017 Apertura

- sem ocorrências

### 2018 Clausura

- sem ocorrências

### 2018 Apertura

- sem ocorrências

### 2019 Clausura

- decidido fora de campo — Chinandega FC Real Estelí (2019-02-13): awarded 3-0, originally 0-3
- decidido fora de campo — UNAN Managua Chinandega FC (2019-04-03): awarded 0-3, originally 3-2

### 2019 Apertura

- decidido fora de campo — Chinandega FC Las Sabanas (2019-10-06): awarded 0-3, originally 2-1

### 2020 Clausura

- decidido fora de campo — Juventus de Managua Real Madriz (2020-04-11): awarded 3-0; abandoned at 2-0 in 75'; Madriz walked off

### 2020 Apertura

- sem ocorrências

### 2021 Clausura

- decidido fora de campo — Real Estelí Real Madriz (2021-03-31): awarded 0-3; originally 0-1

### 2021 Apertura

- sem ocorrências

### 2022 Clausura

- decidido fora de campo — Real Madriz ART Jalapa (2022-04-24): awarded 3-0; originally 1-2
- decidido fora de campo — Diriangén ART Jalapa (2022-05-01): awarded 3-0; originally 0-0

### 2022 Apertura

- decidido fora de campo — ART Jalapa Deportivo Ocotal (2022-08-13): awarded 0-3, originally 1-0
- decidido fora de campo — ART Jalapa Managua FC (2022-10-22): awarded 0-3; originally 1-1, Jalapa fielded ineligible player

### 2023 Clausura

- sem ocorrências

### 2023 Apertura

- decidido fora de campo — Walter Ferretti Diriangén (2023-11-11): awarded 3-0, originally 0-1

### 2024 Clausura

- sem ocorrências

### 2024 Apertura

- decidido fora de campo — Managua FC ART Jalapa (2024-09-14): awarded 0-3, originally 4-1

### 2025 Clausura

- sem ocorrências

### 2025 Apertura

- sem ocorrências

### 2026 Clausura

- Real Madriz rebaixado pela La Prensa (26/04/2026) e pela Wikipédia es: a página nica2026 não traz nota de rebaixamento (NCA1-002)

### 2026 Apertura

- San Marcos x Matagalpa de 24/10/2026: a RSSSF dá W.O. 0-3 ("awarded 0-3; originally 0-0"), e a tabela da Liga Primera de 03/12 (na Wikipédia es) conta o 0-0 de campo; fica a RSSSF, com a divergência na observação do jogo (a ordem final não muda; NCA1-004)
- decidido fora de campo — Diriangén San Marcos FC (2026-07-17): awarded 3-0, originally 1-1
- decidido fora de campo — San Marcos FC Matagalpa FC (2026-10-24): awarded 0-3; originally 0-0

