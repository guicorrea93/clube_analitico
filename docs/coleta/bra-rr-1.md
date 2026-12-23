# Campeonato Roraimense (1ª divisão) — coleta de dados

Gerado por `python coleta/bra-rr-1/importar.py`. Pacote em `data/coleta/bra-rr-1/pacote/`. Mesmo código do Sergipano
(`docs/coleta/bra-se-1.md`, que veio do Maranhense e do Paraibano), com as fontes de Roraima.

**Temporadas:** 1946 a 2026, 73 edições (escopo aprovado pelo Guilherme em 22/12/2026): 1946, 1948-1956, 1960-1965,
1967-1970 e 1974-2026. Ficam de fora o campeonato da cidade de Boa Vista (antes de 1943), os anos sem campeão conhecido
ou não disputados (1943-1945, 1947, 1959, 1966, 1973), 1957 e 1958 (não concluído e não realizado), 1971 (cancelado
pelo TJD), 1972 (campeão incerto), o campeonato amador de 1995 e 2027. Edições sem página da RSSSF e sem jogos no ogol
nem no Futebol Nacional (ou com uns poucos jogos soltos) entram só com campeão e vice (29).

**Fontes:** RSSSF Brasil (`tablesr/rr{ano}.htm` e `rr199597.htm`: jogos, fases, datas, autores e tabelas); ogol
(calendário de cada edição e o código de cada clube; jogos de 2008 a 2026); Futebol Nacional (futebolnacional.com.br;
D-60) em 1954, 1983, 1984, 2021, 2024 e 2025 (edicoes.FUTEBOL_NACIONAL), e o resumo da competição (campeão e vice);
Wikipédia em português (artigo "Campeonato Roraimense de Futebol", seção "O Estadual": campeão e vice).

**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,
fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória
sem gols (decisão D-15). Autores dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db`
ou nos outros pacotes usa o mesmo nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).

| Ano | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|---|
| 1946 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1948 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1949 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1950 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1951 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1952 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1953 | RSSSF | 4 | 6 (0) | 30 | 30 | 2 / 0 | Baré | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1954 | RSSSF | 4 | 6 (0) | 29 | 28 | 0 / 0 | Baré | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1955 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1956 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1960 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1961 | RSSSF | 4 | 18 (0) | 69 | 0 | 2 / 0 | Baré | RSSSF (classificação geral publicada) |
| 1962 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1963 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1964 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1965 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1967 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1968 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1969 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1970 | RSSSF | 2 | 1 (0) | 3 | 3 | 0 / 0 | Baré | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1974 | RSSSF | 8 | 7 (0) | 15 | 4 | 0 / 0 | São Francisco-RR | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1975 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1976 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1977 | RSSSF | 2 | 1 (0) | 1 | 1 | 0 / 0 | São Raimundo-RR | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1978 | RSSSF | 8 | 13 (0) | 31 | 31 | 0 / 0 | Atlético Roraima | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1979 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1980 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1981 | RSSSF | 3 | 3 (0) | 10 | 2 | 0 / 0 | Atlético Roraima | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1982 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1983 | RSSSF | 8 | 11 (0) | 24 | 10 | 0 / 0 | Atlético Roraima | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1984 | RSSSF | 8 | 14 (0) | 35 | 9 | 0 / 0 | Baré | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1985 | RSSSF | 8 | 11 (0) | 36 | 0 | 1 / 0 | River-RR | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1986 | RSSSF | 8 | 43 (0) | 114 | 97 | 0 / 5 | Baré | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1987 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1988 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1989 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1990 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1991 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1992 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1993 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1994 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1995 | RSSSF | 3 | 10 (0) | 26 | 0 | 3 / 0 | Atlético Roraima | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1996 | RSSSF | 5 | 21 (0) | 66 | 0 | 2 / 0 | Baré | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1997 | RSSSF | 6 | 19 (0) | 49 | 0 | 4 / 0 | Baré | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1998 | RSSSF | 7 | 27 (0) | 108 | 0 | 2 / 0 | Atlético Roraima | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1999 | RSSSF | 6 | 23 (0) | 82 | 0 | 1 / 1 | Baré | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2000 | RSSSF | 7 | 43 (0) | 159 | 0 | 0 / 2 | Rio Negro-RR | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2001 | RSSSF | 7 | 24 (0) | 88 | 0 | 0 / 0 | Atlético Roraima | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2002 | RSSSF | 7 | 25 (0) | 126 | 0 | 1 / 0 | Atlético Roraima | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2003 | RSSSF | 7 | 34 (0) | 148 | 0 | 2 / 0 | Atlético Roraima | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2004 | RSSSF | 8 | 35 (0) | 141 | 128 | 1 / 2 | São Raimundo-RR | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2005 | RSSSF | 8 | 42 (0) | 214 | 204 | 2 / 1 | São Raimundo-RR | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2006 | RSSSF | 8 | 41 (0) | 138 | 11 | 2 / 2 | Baré | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2007 | RSSSF | 6 | 22 (0) | 74 | 0 | 4 / 0 | Atlético Roraima | RSSSF (classificação geral publicada) |
| 2008 | RSSSF + ogol | 8 | 28 (28) | 144 | 0 | 5 / 0 | Atlético Roraima | RSSSF (classificação geral publicada) |
| 2009 | RSSSF + ogol | 5 | 22 (22) | 106 | 0 | 5 / 0 | Atlético Roraima | RSSSF (classificação geral publicada) |
| 2010 | RSSSF + ogol | 6 | 14 (14) | 58 | 0 | 5 / 0 | Baré | RSSSF (classificação geral publicada) |
| 2011 | RSSSF + ogol | 6 | 22 (22) | 71 | 0 | 4 / 0 | Real-RR | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2012 | RSSSF + ogol | 6 | 31 (31) | 140 | 2 | 2 / 3 | São Raimundo-RR | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2013 | RSSSF + ogol | 5 | 21 (21) | 60 | 60 | 3 / 0 | Náutico-RR | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2014 | RSSSF + ogol | 6 | 18 (18) | 69 | 69 | 1 / 0 | São Raimundo-RR | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2015 | RSSSF + ogol | 6 | 24 (24) | 84 | 69 | 3 / 0 | Náutico-RR | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2016 | RSSSF + ogol | 4 | 15 (15) | 40 | 40 | 2 / 0 | São Raimundo-RR | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2017 | RSSSF + ogol | 6 | 22 (22) | 95 | 64 | 4 / 0 | São Raimundo-RR | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2018 | RSSSF + ogol | 8 | 30 (24) | 99 | 94 | 4 / 0 | São Raimundo-RR | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2019 | RSSSF + ogol | 6 | 26 (26) | 85 | 85 | 3 / 0 | São Raimundo-RR | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2020 | RSSSF + ogol | 5 | 22 (21) | 65 | 53 | 2 / 0 | São Raimundo-RR | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2021 | RSSSF + ogol | 5 | 23 (23) | 75 | 75 | 0 / 0 | São Raimundo-RR | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2022 | RSSSF + ogol | 6 | 27 (27) | 86 | 86 | 3 / 0 | São Raimundo-RR | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2023 | RSSSF + ogol | 9 | 42 (42) | 159 | 152 | 4 / 0 | São Raimundo-RR | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2024 | RSSSF + ogol | 9 | 43 (43) | 160 | 160 | 0 / 0 | GAS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2025 | RSSSF + ogol | 8 | 31 (31) | 97 | 97 | 0 / 0 | GAS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2026 | RSSSF + ogol | 9 | 39 (39) | 132 | 128 | 1 / 0 | GAS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |

## Conferência e correções, ano a ano

### 1946

- sem ocorrências

### 1948

- sem ocorrências

### 1949

- sem ocorrências

### 1950

- sem ocorrências

### 1951

- sem ocorrências

### 1952

- sem ocorrências

### 1953

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Operário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Branco
- Operário — clube que o ogol não tem; entra só pela RSSSF
- Rio Branco — clube que o ogol não tem; entra só pela RSSSF

### 1954

- jogos do Futebol Nacional (12): a página do Futebol Nacional tem 4 jogos com placar; o Futebol Nacional tem 6
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Operário
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Rio Branco
- Operário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Operário-RR)
- Rio Branco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Branco-RR)

### 1955

- sem ocorrências

### 1956

- sem ocorrências

### 1960

- sem ocorrências

### 1961

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Flamengo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Branco
- Flamengo — clube que o ogol não tem; entra só pela RSSSF
- Rio Branco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Branco-RR)
- 17 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Baré 4-1 Rio Branco-RR

### 1962

- sem ocorrências

### 1963

- sem ocorrências

### 1964

- sem ocorrências

### 1965

- sem ocorrências

### 1967

- sem ocorrências

### 1968

- sem ocorrências

### 1969

- sem ocorrências

### 1970

- sem ocorrências

### 1974

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): São Francisco
- São Francisco — clube que o ogol não tem; entra só pela RSSSF
- 7 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: São Francisco-RR 1-0 São Raimundo-RR
- campeão pela lista oficial, São Francisco-RR; o 1º pela soma dos jogos da última fase é ? (desempate, jogo extra ou pontos tirados fora de campo)

### 1975

- sem ocorrências

### 1976

- sem ocorrências

### 1977

- sem ocorrências

### 1978

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): São Francisco
- São Francisco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (São Francisco-RR)
- 1 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Atlético Roraima 1-0 GAS

### 1979

- sem ocorrências

### 1980

- sem ocorrências

### 1981

- 1 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Atlético Roraima 2-0 GAS

### 1982

- sem ocorrências

### 1983

- jogos do Futebol Nacional (15): a RSSSF Brasil não tem a página; o Futebol Nacional tem 11 jogos com placar (de 15)

### 1984

- jogos do Futebol Nacional (31): a RSSSF Brasil não tem a página; o Futebol Nacional tem 14 jogos com placar (de 31)
- vencedor da final pelos jogos (Rio Negro-RR) diferente do campeão oficial (Baré); fica o oficial

### 1985

- 1 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- campeão pela lista oficial, River-RR; o 1º pela soma dos jogos da última fase é Atlético Roraima (desempate, jogo extra ou pontos tirados fora de campo)

### 1986

- tabela publicada x jogos — 1º Turno / -: Náutico-RR tabela [7, 3, 3, 1, 13, 4] jogos [6, 3, 2, 1, 13, 4] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — 1º Turno / -: River-RR tabela [7, 3, 3, 1, 9, 6] jogos [6, 3, 2, 1, 9, 6] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — 1º Turno / -: Progresso-RR tabela [7, 1, 4, 2, 5, 8] jogos [6, 1, 3, 2, 5, 8] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — 1º Turno / -: GAS tabela [7, 1, 1, 5, 2, 25] jogos [6, 1, 0, 5, 2, 25] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — 1º Turno / -: Náutico-RR tabela [7, 3, 3, 1, 13, 4] jogos [6, 3, 2, 1, 13, 4] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — 1º Turno / -: River-RR tabela [7, 3, 3, 1, 9, 6] jogos [6, 3, 2, 1, 9, 6] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — 1º Turno / -: Progresso-RR tabela [7, 1, 4, 2, 5, 8] jogos [6, 1, 3, 2, 5, 8] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — 1º Turno / -: GAS tabela [7, 1, 1, 5, 2, 25] jogos [6, 1, 0, 5, 2, 25] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — 2º Turno / -: Baré tabela [7, 4, 3, 0, 8, 5] jogos [5, 2, 3, 0, 8, 5] — a tabela conta 7 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / -: Náutico-RR tabela [7, 3, 4, 0, 3, 1] jogos [5, 1, 4, 0, 3, 1] — a tabela conta 7 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / -: Atlético Roraima tabela [7, 3, 2, 2, 16, 9] jogos [5, 3, 1, 1, 16, 9] — a tabela conta 7 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / -: São Raimundo-RR tabela [6, 1, 4, 1, 2, 4] jogos [3, 0, 2, 1, 2, 4] — a tabela conta 6 jogos e as fontes trazem 3
- tabela publicada x jogos — 2º Turno / -: Rio Negro-RR tabela [6, 1, 3, 2, 6, 6] jogos [4, 1, 2, 1, 6, 6] — a tabela conta 6 jogos e as fontes trazem 4
- tabela publicada x jogos — 2º Turno / -: River-RR tabela [7, 1, 3, 3, 3, 6] jogos [3, 0, 1, 2, 3, 6] — a tabela conta 7 jogos e as fontes trazem 3
- tabela publicada x jogos — 2º Turno / -: Progresso-RR tabela [6, 2, 0, 4, 7, 12] jogos [5, 2, 0, 3, 7, 12] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / -: GAS tabela [6, 1, 1, 4, 4, 6] jogos [4, 1, 1, 2, 4, 6] — a tabela conta 6 jogos e as fontes trazem 4
- tabela publicada x jogos — 2º Turno / -: Baré tabela [7, 4, 3, 0, 8, 5] jogos [5, 2, 3, 0, 8, 5] — a tabela conta 7 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / -: Náutico-RR tabela [7, 3, 4, 0, 3, 1] jogos [5, 1, 4, 0, 3, 1] — a tabela conta 7 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / -: Atlético Roraima tabela [7, 3, 2, 2, 16, 9] jogos [5, 3, 1, 1, 16, 9] — a tabela conta 7 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / -: São Raimundo-RR tabela [6, 1, 4, 1, 2, 4] jogos [3, 0, 2, 1, 2, 4] — a tabela conta 6 jogos e as fontes trazem 3
- tabela publicada x jogos — 2º Turno / -: Rio Negro-RR tabela [6, 1, 3, 2, 6, 6] jogos [4, 1, 2, 1, 6, 6] — a tabela conta 6 jogos e as fontes trazem 4
- tabela publicada x jogos — 2º Turno / -: River-RR tabela [7, 1, 3, 3, 3, 6] jogos [3, 0, 1, 2, 3, 6] — a tabela conta 7 jogos e as fontes trazem 3
- tabela publicada x jogos — 2º Turno / -: Progresso-RR tabela [6, 2, 0, 4, 7, 12] jogos [5, 2, 0, 3, 7, 12] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / -: GAS tabela [6, 1, 1, 4, 4, 6] jogos [4, 1, 1, 2, 4, 6] — a tabela conta 6 jogos e as fontes trazem 4
- tabela publicada x jogos — Fase final / -: Baré tabela [14, 9, 3, 2, 18, 8] jogos [12, 7, 3, 2, 18, 8] — a tabela conta 14 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase final / -: Náutico-RR tabela [14, 6, 7, 1, 16, 5] jogos [11, 4, 6, 1, 16, 5] — a tabela conta 14 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase final / -: Atlético Roraima tabela [14, 6, 3, 5, 30, 15] jogos [12, 6, 2, 4, 30, 15] — a tabela conta 14 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase final / -: Rio Negro-RR tabela [13, 5, 4, 4, 15, 10] jogos [11, 5, 3, 3, 15, 10] — a tabela conta 13 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase final / -: River-RR tabela [14, 4, 6, 4, 12, 12] jogos [9, 3, 3, 3, 12, 12] — a tabela conta 14 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: Progresso-RR tabela [13, 3, 4, 6, 12, 20] jogos [11, 3, 3, 5, 12, 20] — a tabela conta 13 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase final / -: São Raimundo-RR tabela [13, 2, 5, 6, 5, 13] jogos [10, 1, 3, 6, 5, 13] — a tabela conta 13 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase final / -: GAS tabela [13, 2, 2, 9, 6, 31] jogos [10, 2, 1, 7, 6, 31] — a tabela conta 13 jogos e as fontes trazem 10
- campeão pela lista oficial, Baré; o 1º pela soma dos jogos da última fase é Atlético Roraima (desempate, jogo extra ou pontos tirados fora de campo)
- vice pela Wikipédia: Náutico-RR (Wikipédia e Futebol Nacional (Náutico); o Baré venceu os dois turnos e não houve final)

### 1987

- sem ocorrências

### 1988

- sem ocorrências

### 1989

- sem ocorrências

### 1990

- sem ocorrências

### 1991

- sem ocorrências

### 1992

- sem ocorrências

### 1993

- sem ocorrências

### 1994

- sem ocorrências

### 1995

- sem ocorrências

### 1996

- sem ocorrências

### 1997

- sem ocorrências

### 1998

- sem ocorrências

### 1999

- tabela publicada x jogos — Segunda fase / -: Baré tabela [3, 2, 1, 0, 6, 3] jogos [3, 2, 1, 0, 5, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Progresso-RR tabela [3, 0, 0, 3, 0, 5] jogos [3, 0, 0, 3, 0, 4] — há jogo do clube sem conferência no ogol

### 2000

- tabela publicada x jogos — 1º Turno / -: Progresso-RR tabela [6, 2, 0, 4, 11, 19] jogos [6, 2, 0, 4, 11, 18] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: GAS tabela [6, 0, 0, 6, 5, 18] jogos [6, 0, 0, 6, 5, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Baré tabela [6, 5, 0, 1, 16, 5] jogos [6, 5, 0, 1, 15, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Náutico-RR tabela [6, 1, 2, 3, 8, 14] jogos [6, 1, 2, 3, 8, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Progresso-RR tabela [6, 1, 0, 5, 5, 10] jogos [6, 1, 0, 5, 4, 9] — há jogo do clube sem conferência no ogol

### 2001

- sem ocorrências

### 2002

- sem ocorrências

### 2003

- sem ocorrências

### 2004

- tabela publicada x jogos — Primeira fase / -: São Raimundo-RR tabela [7, 5, 0, 2, 18, 11] jogos [7, 5, 0, 2, 19, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Atlético Roraima tabela [10, 5, 3, 2, 29, 10] jogos [10, 7, 1, 2, 31, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Baré tabela [9, 4, 2, 3, 13, 19] jogos [9, 4, 1, 4, 13, 20] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: GAS tabela [8, 1, 1, 6, 11, 21] jogos [8, 1, 0, 7, 11, 22] — há jogo do clube sem conferência no ogol

### 2005

- tabela publicada x jogos — 1º Turno / -: Baré tabela [7, 5, 1, 1, 29, 10] jogos [7, 5, 1, 1, 26, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: River-RR tabela [7, 3, 1, 3, 9, 10] jogos [7, 3, 1, 3, 9, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Progresso-RR tabela [7, 2, 1, 4, 15, 25] jogos [7, 2, 1, 4, 15, 26] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: GAS tabela [7, 0, 0, 7, 10, 39] jogos [7, 0, 0, 7, 10, 38] — há jogo do clube sem conferência no ogol

### 2006

- tabela publicada x jogos — 2º Turno / Grupo A: GAS tabela [3, 1, 0, 2, 1, 12] jogos [3, 1, 0, 2, 0, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / Grupo A: Progresso-RR tabela [3, 0, 0, 3, 1, 11] jogos [3, 0, 0, 3, 1, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Progresso-RR tabela [10, 3, 0, 7, 8, 37] jogos [10, 3, 0, 7, 8, 36] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: GAS tabela [10, 1, 0, 9, 1, 31] jogos [10, 1, 0, 9, 0, 31] — há jogo do clube sem conferência no ogol

### 2007

- sem ocorrências

### 2008

- mando invertido no ogol — RSSSF Baré 3-2 São Raimundo-RR, ogol São Raimundo-RR 2-3 Baré (2008-05-24); fica a RSSSF
- mando invertido no ogol — RSSSF Rio Negro-RR 0-6 Atlético Roraima, ogol Atlético Roraima 6-0 Rio Negro-RR (2008-05-10); fica a RSSSF
- mando invertido no ogol — RSSSF River-RR 0-6 Rio Negro-RR, ogol Rio Negro-RR 6-0 River-RR (2008-05-28); fica a RSSSF
- mando invertido no ogol — RSSSF Atlético Roraima 2-0 Náutico-RR, ogol Náutico-RR 0-2 Atlético Roraima (2008-05-28); fica a RSSSF
- mando invertido no ogol — RSSSF Progresso-RR 2-2 Atlético Roraima, ogol Atlético Roraima 2-2 Progresso-RR (2008-05-31); fica a RSSSF
- mando invertido no ogol — RSSSF River-RR 1-4 Progresso-RR, ogol Progresso-RR 4-1 River-RR (2008-06-14); fica a RSSSF
- placar diferente no ogol — GAS x Baré (2008-05-17): RSSSF 1-14, ogol 1-1; fica o da RSSSF

### 2009

- mando invertido no ogol — RSSSF São Raimundo-RR 7-0 GAS, ogol GAS 0-7 São Raimundo-RR (2009-04-04); fica a RSSSF
- mando invertido no ogol — RSSSF Progresso-RR 3-5 GAS, ogol GAS 5-3 Progresso-RR (2009-04-11); fica a RSSSF
- mando invertido no ogol — RSSSF Atlético Roraima 1-1 São Raimundo-RR, ogol São Raimundo-RR 1-1 Atlético Roraima (2009-04-11); fica a RSSSF
- mando invertido no ogol — RSSSF Rio Negro-RR 0-5 Progresso-RR, ogol Progresso-RR 5-0 Rio Negro-RR (2009-04-19); fica a RSSSF
- mando invertido no ogol — RSSSF Progresso-RR 0-2 Atlético Roraima, ogol Atlético Roraima 2-0 Progresso-RR (2009-04-25); fica a RSSSF
- mando invertido no ogol — RSSSF Atlético Roraima 4-0 GAS, ogol GAS 0-4 Atlético Roraima (2009-05-02); fica a RSSSF
- mando invertido no ogol — RSSSF São Raimundo-RR 9-1 Rio Negro-RR, ogol Rio Negro-RR 1-9 São Raimundo-RR (2009-05-02); fica a RSSSF
- mando invertido no ogol — RSSSF Atlético Roraima 9-1 Rio Negro-RR, ogol Rio Negro-RR 1-9 Atlético Roraima (2009-05-09); fica a RSSSF
- mando invertido no ogol — RSSSF Progresso-RR 0-3 São Raimundo-RR, ogol São Raimundo-RR 3-0 Progresso-RR (2009-05-09); fica a RSSSF
- mando invertido no ogol — RSSSF São Raimundo-RR 3-0 Atlético Roraima, ogol Atlético Roraima 0-3 São Raimundo-RR (2009-05-16); fica a RSSSF
- placar diferente no ogol — Atlético Roraima x Rio Negro-RR (2009-03-28): RSSSF 6-0, ogol 3-0; fica o da RSSSF

### 2010

- mando invertido no ogol — RSSSF Atlético Roraima 0-0 Baré, ogol Baré 0-0 Atlético Roraima (2010-03-16); fica a RSSSF
- mando invertido no ogol — RSSSF Baré 4-0 Rio Negro-RR, ogol Rio Negro-RR 0-4 Baré (2010-03-20); fica a RSSSF
- placar diferente no ogol — GAS x Náutico-RR (2010-03-20): RSSSF 0-6, ogol 0-3; fica o da RSSSF

### 2011

- mando invertido no ogol — RSSSF Real-RR 3-3 Atlético Roraima, ogol Atlético Roraima 3-3 Real-RR (2011-04-17); fica a RSSSF
- mando invertido no ogol — RSSSF Real-RR 1-0 Náutico-RR, ogol Náutico-RR 0-1 Real-RR (2011-04-23); fica a RSSSF
- mando invertido no ogol — RSSSF GAS 2-1 Real-RR, ogol Real-RR 1-2 GAS (2011-05-07); fica a RSSSF
- mando invertido no ogol — RSSSF Atlético Roraima 4-4 Náutico-RR, ogol Náutico-RR 4-4 Atlético Roraima (2011-05-11); fica a RSSSF
- mando invertido no ogol — RSSSF Rio Negro-RR 2-1 GAS, ogol GAS 1-2 Rio Negro-RR (2011-05-17); fica a RSSSF
- mando invertido no ogol — RSSSF São Raimundo-RR 1-1 Atlético Roraima, ogol Atlético Roraima 1-1 São Raimundo-RR (2011-05-28); fica a RSSSF
- mando invertido no ogol — RSSSF Náutico-RR 2-2 Rio Negro-RR, ogol Rio Negro-RR 2-2 Náutico-RR (2011-06-04); fica a RSSSF
- mando invertido no ogol — RSSSF Rio Negro-RR 1-2 São Raimundo-RR, ogol São Raimundo-RR 2-1 Rio Negro-RR (2011-05-21); fica a RSSSF

### 2012

- tabela publicada x jogos — 2º Turno / -: São Raimundo-RR tabela [5, 4, 0, 1, 14, 3] jogos [5, 4, 0, 1, 11, 3] — placar diverge entre RSSSF e ogol em São Raimundo-RR x Atlético Roraima (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 2º Turno / -: Atlético Roraima tabela [5, 3, 0, 2, 11, 6] jogos [5, 3, 0, 2, 11, 3] — placar diverge entre RSSSF e ogol em São Raimundo-RR x Atlético Roraima (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 2º Turno / -: São Raimundo-RR tabela [5, 4, 0, 1, 14, 3] jogos [5, 4, 0, 1, 11, 3] — placar diverge entre RSSSF e ogol em São Raimundo-RR x Atlético Roraima (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 2º Turno / -: Atlético Roraima tabela [5, 3, 0, 2, 11, 6] jogos [5, 3, 0, 2, 11, 3] — placar diverge entre RSSSF e ogol em São Raimundo-RR x Atlético Roraima (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: São Raimundo-RR tabela [11, 9, 1, 1, 31, 6] jogos [11, 9, 1, 1, 28, 6] — placar diverge entre RSSSF e ogol em São Raimundo-RR x Atlético Roraima (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: Atlético Roraima tabela [10, 4, 0, 6, 18, 29] jogos [10, 4, 0, 6, 18, 26] — placar diverge entre RSSSF e ogol em São Raimundo-RR x Atlético Roraima (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- mando invertido no ogol — RSSSF São Raimundo-RR 2-0 Real-RR, ogol Real-RR 0-2 São Raimundo-RR (2012-05-05); fica a RSSSF
- mando invertido no ogol — RSSSF GAS 1-6 Atlético Roraima, ogol Atlético Roraima 6-1 GAS (2012-05-08); fica a RSSSF
- mando invertido no ogol — RSSSF Atlético Roraima 0-1 Náutico-RR, ogol Náutico-RR 1-0 Atlético Roraima (2012-05-16); fica a RSSSF
- mando invertido no ogol — RSSSF Real-RR 2-0 Rio Negro-RR, ogol Rio Negro-RR 0-2 Real-RR (2012-05-15); fica a RSSSF
- mando invertido no ogol — RSSSF GAS 1-7 São Raimundo-RR, ogol São Raimundo-RR 7-1 GAS (2012-05-19); fica a RSSSF
- mando invertido no ogol — RSSSF Real-RR 1-2 Atlético Roraima, ogol Atlético Roraima 2-1 Real-RR (2012-05-23); fica a RSSSF
- mando invertido no ogol — RSSSF Rio Negro-RR 0-3 Atlético Roraima, ogol Atlético Roraima 3-0 Rio Negro-RR (2012-05-26); fica a RSSSF
- mando invertido no ogol — RSSSF Náutico-RR 10-0 GAS, ogol GAS 0-10 Náutico-RR (2012-05-26); fica a RSSSF
- mando invertido no ogol — RSSSF GAS 2-7 Rio Negro-RR, ogol Rio Negro-RR 7-2 GAS (2012-06-02); fica a RSSSF

### 2013

- 1 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência

### 2014

- sem ocorrências

### 2015

- jogo só no ogol, incluído em 1. Turno: Baré 0-3 Náutico-RR (2015-04-18)

### 2016

- 2 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- mando invertido no ogol — RSSSF São Raimundo-RR 2-2 Baré, ogol Baré 2-2 São Raimundo-RR (2016-04-30); fica a RSSSF
- mando invertido no ogol — RSSSF Náutico-RR 2-1 Baré, ogol Baré 1-2 Náutico-RR (2016-05-07); fica a RSSSF
- mando invertido no ogol — RSSSF Atlético Roraima 1-3 São Raimundo-RR, ogol São Raimundo-RR 3-1 Atlético Roraima (2016-05-07); fica a RSSSF
- mando invertido no ogol — RSSSF Baré 3-0 Atlético Roraima, ogol Atlético Roraima 0-3 Baré (2016-05-14); fica a RSSSF

### 2017

- 4 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência

### 2018

- 2 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- mando invertido no ogol — RSSSF GAS 0-3 São Raimundo-RR, ogol São Raimundo-RR 3-0 GAS (2018-03-21); fica a RSSSF
- só na RSSSF (não achado no ogol): Baré 3-0 Progresso-RR (2018-03-23)
- só na RSSSF (não achado no ogol): Real-RR 2-3 Rio Negro-RR (2018-03-23)
- só na RSSSF (não achado no ogol): Atlético Roraima 0-0 Náutico-RR (2018-03-27)
- só na RSSSF (não achado no ogol): São Raimundo-RR 1-1 GAS (2018-03-27)
- só na RSSSF (não achado no ogol): GAS 3-1 Náutico-RR (2018-03-31)
- só na RSSSF (não achado no ogol): São Raimundo-RR 5-0 Real-RR (2018-03-31)
- campeão pela lista oficial, São Raimundo-RR; o 1º pela soma dos jogos da última fase é Baré (desempate, jogo extra ou pontos tirados fora de campo)

### 2019

- 5 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência

### 2020

- jogo do ogol ignorado — GAS 2-1 Rio Negro de 05/11/2020 é o jogo de 14/03 (interrompido e concluído em 05/11; RSSSF e Futebol Nacional dão 14/03)
- 2 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- só na RSSSF (não achado no ogol): GAS 2-1 Rio Negro-RR (2020-03-14)

### 2021

- jogos do Futebol Nacional (23): a página do Futebol Nacional para em 23/05/2021, no meio do campeonato (19 jogos); o Futebol Nacional tem 23

### 2022

- data com dia e mês trocados na RSSSF em 1 jogos (ex.: São Raimundo-RR x Real-RR); fica a data do ogol

### 2023

- 4 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- data diferente entre RSSSF e ogol (mais de 3 dias) em 4 jogos (ex.: Real-RR x Atlético Roraima, ogol 2023-04-26); fica a do ogol
- vice pela Wikipédia: GAS (Wikipédia e Futebol Nacional (GAS, finalista do 1º turno); o São Raimundo venceu os dois turnos e não houve final (página da RSSSF, baixada em 23/12/2026); a tabela calculada dá o Real, finalista do 2º turno)

### 2024

- jogos do Futebol Nacional (43): a página do Futebol Nacional só tem o calendário, sem placares; o Futebol Nacional tem 43 jogos

### 2025

- jogos do Futebol Nacional (31): a RSSSF Brasil não tem a página (ou não estava no ar em 22/12/2026); o Futebol Nacional tem 31 jogos

### 2026

- 3 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência

## Identidade dos clubes

- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.
- Nos anos sem jogos no ogol, o clube é casado pelo nome com o das outras temporadas (importar.NOME_CODIGO e NOME_ANO).
- Clube que o ogol não tem entra pela RSSSF, com código "rs-rr1-<nome>". Nunca com o nome exato de outro clube.

## O que não deu para coletar

- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).
- **Autores dos gols:** só entram quando a soma bate com o placar.
- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;
  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.
