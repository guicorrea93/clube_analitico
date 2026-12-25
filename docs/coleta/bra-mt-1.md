# Campeonato Mato-Grossense (1ª divisão) — coleta de dados

Gerado por `python coleta/bra-mt-1/importar.py`. Pacote em `data/coleta/bra-mt-1/pacote/`. Mesmo código do Paraense
(`docs/coleta/bra-pa-1.md`), com as fontes de Mato Grosso.

**Temporadas:** 1936 a 2026, 88 edições (escopo aprovado pelo Guilherme em 02/12/2026). De 1936 a 1978 o estado ainda
não estava dividido (Operário e Comercial de Campo Grande jogam aqui). Ficam de fora 1929 (não oficial), 1939, 1940 e
1946 (não disputados pela RSSSF Brasil) e 2027 (começa em 2027). 1944 entra sem campeão (jogo decisivo abandonado).
Edições sem página da RSSSF (ou com uns poucos jogos soltos) e sem jogos no ogol entram só com campeão e vice.

**Fontes:** RSSSF Brasil (`tablesfq/mt{ano}.htm`: jogos, fases, datas, autores e tabelas, do livro "História do
Campeonato Matogrossense 1936-2018"; `mtcamp.htm`: campeão de cada ano); ogol (calendário de cada edição, jogos de
2003 em diante, e o código de cada clube); Wikipédia em português (artigo "Campeonato Mato-Grossense de Futebol":
campeão e vice de 1943 em diante, segunda fonte do campeão e fonte do vice).

**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,
fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória
sem gols (decisão D-15). Autores dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db`
ou nos outros pacotes usa o mesmo nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).

| Ano | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|---|
| 1936 | RSSSF | 7 | 21 (0) | 62 | 0 | 2 / 0 | Comércio-MT | RSSSF (classificação geral publicada) |
| 1937 | RSSSF | 7 | 40 (0) | 190 | 0 | 2 / 0 | Mixto | RSSSF (classificação geral publicada) |
| 1938 | RSSSF | 2 | 2 (0) | 4 | 0 | 2 / 0 | Americano-MT | RSSSF (classificação geral publicada) |
| 1941 | RSSSF | 4 | 12 (0) | 56 | 0 | 2 / 0 | Americano-MT | RSSSF (classificação geral publicada) |
| 1942 | RSSSF | 5 | 15 (0) | 68 | 0 | 0 / 2 | Americano-MT | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1943 | RSSSF | 5 | 30 (0) | 162 | 22 | 2 / 0 | Paulistano-MT | RSSSF (classificação geral publicada) |
| 1944 | RSSSF | 4 | 6 (0) | 22 | 0 | 1 / 0 | ? | RSSSF (classificação geral publicada) |
| 1945 | RSSSF | 4 | 9 (0) | 39 | 0 | 2 / 0 | Mixto | RSSSF (classificação geral publicada) |
| 1947 | RSSSF | 5 | 20 (0) | 99 | 0 | 2 / 0 | Mixto | RSSSF (classificação geral publicada) |
| 1948 | RSSSF | 5 | 17 (0) | 113 | 0 | 2 / 0 | Mixto | RSSSF (classificação geral publicada) |
| 1949 | RSSSF | 6 | 30 (0) | 157 | 0 | 2 / 0 | Mixto | RSSSF (classificação geral publicada) |
| 1950 | RSSSF | 6 | 30 (0) | 159 | 0 | 2 / 0 | Paulistano-MT | RSSSF (classificação geral publicada) |
| 1951 | RSSSF | 4 | 18 (0) | 95 | 0 | 2 / 0 | Mixto | RSSSF (classificação geral publicada) |
| 1952 | RSSSF | 5 | 20 (0) | 70 | 0 | 1 / 0 | Mixto | RSSSF (classificação geral publicada) |
| 1953 | RSSSF | 5 | 20 (0) | 80 | 0 | 0 / 2 | Mixto | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1954 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1955 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1956 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1957 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1958 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1959 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1960 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1961 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1962 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1963 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1964 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1965 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1966 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1967 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1968 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1969 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1970 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1971 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1972 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1973 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1974 | RSSSF | 7 | 45 (0) | 109 | 0 | 2 / 0 | Operário-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1975 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1976 | RSSSF | 10 | 16 (0) | 39 | 0 | 0 / 1 | Operário-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1977 | RSSSF | 9 | 102 (0) | 263 | 0 | 1 / 1 | Operário-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1978 | RSSSF | 9 | 102 (0) | 273 | 0 | 2 / 0 | Operário-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1979 | RSSSF | 7 | 59 (0) | 131 | 128 | 8 / 2 | Mixto | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1980 | RSSSF | 7 | 73 (0) | 186 | 3 | 8 / 1 | Mixto | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1981 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1982 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1983 | RSSSF | 7 | 54 (0) | 109 | 0 | 2 / 0 | CEOV Operário | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1984 | RSSSF | 7 | 59 (0) | 123 | 0 | 5 / 0 | Mixto | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1985 | RSSSF | 7 | 86 (0) | 184 | 0 | 3 / 0 | CEOV Operário | RSSSF (classificação geral publicada) |
| 1986 | RSSSF | 7 | 71 (0) | 166 | 0 | 5 / 0 | CEOV Operário | RSSSF (classificação geral publicada) |
| 1987 | RSSSF | 8 | 68 (0) | 140 | 0 | 5 / 0 | CEOV Operário | RSSSF (classificação geral publicada) |
| 1988 | RSSSF | 9 | 69 (0) | 113 | 0 | 0 / 2 | Mixto | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1989 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1990 | RSSSF | 12 | 116 (0) | 260 | 0 | 7 / 4 | Sinop | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1991 | RSSSF | 12 | 138 (0) | 294 | 0 | 4 / 2 | Dom Bosco-MT | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1992 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1993 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1994 | RSSSF | 14 | 124 (0) | 270 | 0 | 2 / 7 | CEOV Operário | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1995 | RSSSF | 10 | 99 (0) | 241 | 0 | 2 / 0 | CEOV Operário | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1996 | RSSSF | 9 | 67 (0) | 160 | 0 | 3 / 2 | Mixto | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1997 | RSSSF | 8 | 62 (0) | 164 | 0 | 2 / 0 | EC Operário-MT | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1998 | RSSSF | 6 | 36 (0) | 99 | 0 | 1 / 2 | Sinop | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1999 | RSSSF | 12 | 112 (0) | 277 | 0 | 0 / 0 | Sinop | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2000 | RSSSF | 9 | 99 (0) | 296 | 0 | 0 / 4 | Juventude-MT | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2001 | RSSSF | 10 | 83 (0) | 232 | 0 | 0 / 2 | Juventude-MT | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2002 | RSSSF + ogol | 12 | 54 (8) | 161 | 0 | 0 / 2 | EC Operário-MT | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2003 | RSSSF + ogol | 12 | 72 (72) | 229 | 0 | 2 / 1 | Cuiabá | RSSSF (classificação geral publicada) |
| 2004 | RSSSF + ogol | 15 | 142 (140) | 430 | 385 | 0 / 7 | Cuiabá | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2005 | RSSSF + ogol | 14 | 115 (115) | 377 | 238 | 2 / 4 | Vila Aurora | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2006 | RSSSF + ogol | 12 | 116 (115) | 323 | 0 | 3 / 3 | Operário-MT | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2007 | RSSSF + ogol | 12 | 112 (112) | 321 | 0 | 8 / 7 | Cacerense | RSSSF (classificação geral publicada) |
| 2008 | RSSSF + ogol | 20 | 150 (150) | 467 | 0 | 18 / 1 | Mixto | RSSSF (classificação geral publicada) |
| 2009 | RSSSF + ogol | 16 | 135 (135) | 386 | 0 | 4 / 5 | Luverdense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2010 | RSSSF + ogol | 15 | 112 (112) | 364 | 0 | 5 / 0 | União-MT | RSSSF (classificação geral publicada) |
| 2011 | RSSSF + ogol | 12 | 74 (74) | 207 | 0 | 2 / 0 | Cuiabá | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2012 | RSSSF + ogol | 10 | 96 (96) | 236 | 0 | 2 / 1 | Luverdense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2013 | RSSSF + ogol | 9 | 78 (78) | 176 | 29 | 0 / 2 | Cuiabá | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2014 | RSSSF + ogol | 9 | 46 (46) | 89 | 89 | 8 / 0 | Cuiabá | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2015 | RSSSF + ogol | 10 | 64 (64) | 153 | 153 | 5 / 0 | Cuiabá | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2016 | RSSSF + ogol | 11 | 78 (78) | 206 | 204 | 5 / 0 | Luverdense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2017 | RSSSF + ogol | 10 | 46 (46) | 133 | 133 | 5 / 0 | Cuiabá | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2018 | RSSSF + ogol | 10 | 59 (59) | 154 | 154 | 7 / 1 | Cuiabá | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2019 | RSSSF + ogol | 10 | 59 (59) | 140 | 118 | 7 / 1 | Cuiabá | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2020 | RSSSF + ogol | 10 | 61 (61) | 148 | 148 | 9 / 0 | Nova Mutum | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2021 | RSSSF + ogol | 10 | 60 (60) | 154 | 139 | 2 / 0 | Cuiabá | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2022 | RSSSF + ogol | 10 | 55 (55) | 137 | 127 | 6 / 0 | Cuiabá | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2023 | RSSSF + ogol | 10 | 55 (55) | 133 | 125 | 4 / 0 | Cuiabá | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2024 | ogol | 10 | 57 (57) | 140 | 0 | 0 / 0 | Cuiabá | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2025 | ogol | 9 | 48 (48) | 112 | 0 | 0 / 0 | Primavera AC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2026 | RSSSF + ogol | 10 | 53 (53) | 100 | 93 | 4 / 0 | Mixto | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |

## Conferência e correções, ano a ano

### 1936

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Americano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Comércio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Destemido
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tipográfica
- Americano — clube que o ogol não tem; entra só pela RSSSF
- Comércio — clube que o ogol não tem; entra só pela RSSSF
- Destemido — clube que o ogol não tem; entra só pela RSSSF
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Paulistano — clube que o ogol não tem; entra só pela RSSSF
- Tipográfica — clube que o ogol não tem; entra só pela RSSSF

### 1937

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Americano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Comércio
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Destemido
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tipográfica
- Americano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Americano-MT)
- Comércio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Comércio-MT)
- Destemido — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Destemido)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-MT)
- Tipográfica — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tipográfica)

### 1938

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Americano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Comércio
- Americano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Americano-MT)
- Comércio — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Comércio-MT)

### 1941

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Americano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- Americano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Americano-MT)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-MT)

### 1942

- tabela publicada x jogos — Fase única / -: Americano-MT tabela [7, 5, 1, 1, 19, 11] jogos [6, 4, 1, 1, 14, 9] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase única / -: Dom Bosco-MT tabela [7, 4, 0, 3, 20, 13] jogos [5, 2, 0, 3, 8, 11] — a tabela conta 7 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase única / -: Paulistano-MT tabela [8, 4, 0, 4, 22, 18] jogos [7, 3, 0, 4, 20, 18] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase única / -: Mixto tabela [8, 2, 4, 2, 20, 18] jogos [6, 2, 2, 2, 14, 12] — a tabela conta 8 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase única / -: Estado Novo tabela [7, 2, 1, 4, 13, 23] jogos [6, 2, 1, 3, 12, 18] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase única / -: Americano-MT tabela [7, 5, 1, 1, 19, 11] jogos [6, 4, 1, 1, 14, 9] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase única / -: Dom Bosco-MT tabela [7, 4, 0, 3, 20, 13] jogos [5, 2, 0, 3, 8, 11] — a tabela conta 7 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase única / -: Paulistano-MT tabela [8, 4, 0, 4, 22, 18] jogos [7, 3, 0, 4, 20, 18] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase única / -: Mixto tabela [8, 2, 4, 2, 20, 18] jogos [6, 2, 2, 2, 14, 12] — a tabela conta 8 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase única / -: Estado Novo tabela [7, 2, 1, 4, 13, 23] jogos [6, 2, 1, 3, 12, 18] — a tabela conta 7 jogos e as fontes trazem 6
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Americano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Estado Novo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- Americano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Americano-MT)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Estado Novo — clube que o ogol não tem; entra só pela RSSSF
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-MT)

### 1943

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Americano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Estado Novo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- Americano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Americano-MT)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Estado Novo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Estado Novo)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-MT)

### 1944

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Americano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- Americano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Americano-MT)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-MT)
- sem campeão (jogo Dom Bosco x Mixto abandonado pelo árbitro; ninguém foi proclamado campeão (RSSSF))

### 1945

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Americano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- Americano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Americano-MT)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-MT)

### 1947

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): ABC
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Americano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- ABC — clube que o ogol não tem; entra só pela RSSSF
- Americano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Americano-MT)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-MT)

### 1948

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): ABC
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Americano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- ABC — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (ABC-MT)
- Americano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Americano-MT)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-MT)

### 1949

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Americano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Moto Clube
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- Americano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Americano-MT)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Moto Clube — clube que o ogol não tem; entra só pela RSSSF
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-MT)

### 1950

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Americano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Moto Clube
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- Americano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Americano-MT)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Moto Clube — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Moto Clube-MT)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-MT)

### 1951

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Americano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- Americano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Americano-MT)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)

### 1952

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Americano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- Americano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Americano-MT)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)

### 1953

- tabela publicada x jogos — Fase única / -: Atlético-MT tabela [8, 3, 2, 3, 13, 14] jogos [8, 2, 3, 3, 13, 14] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Americano-MT tabela [8, 0, 1, 7, 4, 27] jogos [8, 0, 2, 6, 4, 27] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Atlético-MT tabela [8, 3, 2, 3, 13, 14] jogos [8, 2, 3, 3, 13, 14] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Americano-MT tabela [8, 0, 1, 7, 4, 27] jogos [8, 0, 2, 6, 4, 27] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Americano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- Americano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Americano-MT)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)

### 1954

- sem ocorrências

### 1955

- sem ocorrências

### 1956

- sem ocorrências

### 1957

- sem ocorrências

### 1958

- sem ocorrências

### 1959

- sem ocorrências

### 1960

- sem ocorrências

### 1961

- sem ocorrências

### 1962

- sem ocorrências

### 1963

- sem ocorrências

### 1964

- sem ocorrências

### 1965

- sem ocorrências

### 1966

- sem ocorrências

### 1967

- sem ocorrências

### 1968

- sem ocorrências

### 1969

- sem ocorrências

### 1970

- sem ocorrências

### 1971

- sem ocorrências

### 1972

- sem ocorrências

### 1973

- sem ocorrências

### 1974

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)

### 1975

- sem ocorrências

### 1976

- tabela publicada x jogos — Primeira fase / Chave Norte: União-MT tabela [4, 4, 0, 0, 9, 3] jogos [4, 4, 0, 0, 8, 2] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Comercial de Poconé
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): SEI
- Comercial de Poconé — clube que o ogol não tem; entra só pela RSSSF
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- SEI — clube que o ogol não tem; entra só pela RSSSF
- vencedor da final pelos jogos (União-MT) diferente do campeão oficial (Operário-MS); fica o oficial
- vice pela Wikipédia: Mixto (Futebol Nacional (Mixto) e Wikipédia (Mixto); o 2º da tabela é o Comercial-MS)

### 1977

- tabela publicada x jogos — Primeira fase / -: Operário-MS tabela [16, 11, 4, 1, 37, 14] jogos [16, 11, 4, 1, 37, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: União-MT tabela [16, 4, 4, 8, 14, 21] jogos [16, 4, 4, 8, 14, 19] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cáceres
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Industriária
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- Cáceres — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cáceres)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Industriária — clube que o ogol não tem; entra só pela RSSSF
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Segunda fase: Operário-MS +2 ponto(s) (tabela da página: 18 pontos com 7 V e 2 E; punição ou bônus)

### 1978

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): XXI de Abril
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- XXI de Abril — clube que o ogol não tem; entra só pela RSSSF

### 1979

- tabela publicada x jogos — Fase final / -: CEOV Operário tabela [6, 3, 3, 0, 8, 6] jogos [6, 2, 3, 1, 8, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: CEOV Operário tabela [6, 3, 3, 0, 8, 6] jogos [6, 2, 3, 1, 8, 6] — há jogo do clube sem conferência no ogol
- 1 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Estrela d'Oeste
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Estrela d'Oeste — clube que o ogol não tem; entra só pela RSSSF
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)

### 1980

- tabela publicada x jogos — Fase final / -: Mixto tabela [26, 18, 5, 3, 63, 23] jogos [24, 16, 5, 3, 59, 22] — a tabela conta 26 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase final / -: União-MT tabela [25, 10, 7, 8, 27, 17] jogos [23, 10, 7, 6, 26, 13] — a tabela conta 25 jogos e as fontes trazem 23
- jogo anulado ou cancelado fica de fora: Barra do Garças 1-2 Dom Bosco (1980-10-26) [cancelled]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Humaitá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Humaitá — clube que o ogol não tem; entra só pela RSSSF
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Mixto
- classificação geral da página: Mixto +1 ponto(s) no total (42 pontos com 18 V e 5 E)

### 1981

- sem ocorrências

### 1982

- sem ocorrências

### 1983

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tremendão
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Tremendão — clube que o ogol não tem; entra só pela RSSSF

### 1984

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Fase final: Mixto +1 ponto(s) (tabela da página: 9 pontos com 3 V e 2 E; punição ou bônus)

### 1985

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)

### 1986

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)

### 1987

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cáceres
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- Cáceres — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cáceres)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Fase final: CEOV Operário +1 ponto(s) (tabela da página: 10 pontos com 4 V e 1 E; punição ou bônus)
- Fase final: Mixto +1 ponto(s) (tabela da página: 7 pontos com 2 V e 2 E; punição ou bônus)

### 1988

- tabela publicada x jogos — 1º Turno / -: Mixto tabela [8, 5, 2, 1, 12, 4] jogos [7, 5, 1, 1, 12, 4] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — 1º Turno / -: Grêmio Jaciara tabela [8, 4, 0, 4, 1, 3] jogos [8, 4, 4, 0, 4, 1] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: CEOV Operário tabela [8, 3, 4, 1, 4, 2] jogos [7, 3, 3, 1, 4, 2] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — 1º Turno / -: Tubarão-MT tabela [8, 2, 3, 3, 7, 7] jogos [7, 2, 2, 3, 7, 7] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — 1º Turno / -: Cáceres tabela [8, 2, 3, 3, 5, 8] jogos [7, 2, 2, 3, 5, 8] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno / -: CEOV Operário tabela [8, 1, 4, 3, 6, 3] jogos [8, 3, 1, 4, 3, 6] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cáceres
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio Jaciara
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tubarão
- Cáceres — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cáceres)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Grêmio Jaciara — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio Jaciara)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Tubarão — clube que o ogol não tem; entra só pela RSSSF
- 1º Turno: Grêmio Jaciara com 12 pontos na tabela (+4), mas a linha não fecha com os jogos lidos: sem ajuste
- 2º Turno: CEOV Operário com 7 pontos na tabela (+1), mas a linha não fecha com os jogos lidos: sem ajuste

### 1989

- sem ocorrências

### 1990

- tabela publicada x jogos — Primeira fase / -: Independente-MT tabela [10, 1, 6, 3, 4, 8] jogos [14, 2, 8, 4, 8, 14] — a tabela conta 10 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / -: União-MT tabela [10, 0, 8, 2, 6, 8] jogos [14, 1, 10, 3, 8, 10] — a tabela conta 10 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / -: Grêmio Jaciara tabela [10, 2, 3, 5, 9, 15] jogos [14, 4, 3, 7, 17, 21] — a tabela conta 10 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / -: União Garimpeira tabela [10, 2, 6, 2, 5, 10] jogos [14, 4, 8, 2, 13, 15] — a tabela conta 10 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / -: Real-MT tabela [10, 2, 4, 4, 3, 12] jogos [14, 2, 5, 7, 6, 23] — a tabela conta 10 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / -: Litrão tabela [10, 2, 1, 7, 8, 20] jogos [14, 4, 2, 8, 19, 26] — a tabela conta 10 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / Grupo C: Independente-MT tabela [4, 1, 2, 1, 4, 6] jogos [8, 2, 4, 2, 6, 8] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo C: União-MT tabela [4, 1, 2, 1, 2, 2] jogos [8, 1, 6, 1, 3, 3] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo C: Grêmio Jaciara tabela [4, 2, 0, 2, 8, 6] jogos [8, 3, 2, 3, 11, 9] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo D: União Garimpeira tabela [4, 2, 2, 0, 8, 5] jogos [8, 3, 5, 0, 10, 6] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo D: Litrão tabela [4, 2, 1, 1, 11, 6] jogos [8, 2, 2, 4, 12, 10] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo D: Real-MT tabela [4, 0, 1, 3, 3, 11] jogos [8, 2, 3, 3, 5, 11] — a tabela conta 4 jogos e as fontes trazem 8
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cáceres
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio Jaciara
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Independente
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Litrão
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Real
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sinop
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União Garimpeira
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vila Aurora
- Cáceres — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cáceres)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Grêmio Jaciara — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio Jaciara)
- Independente — clube que o ogol não tem; entra só pela RSSSF
- Litrão — clube que o ogol não tem; entra só pela RSSSF
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Real — clube que o ogol não tem; entra só pela RSSSF
- Sinop — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sinop)
- União Garimpeira — clube que o ogol não tem; entra só pela RSSSF
- Vila Aurora — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vila Aurora)

### 1991

- tabela publicada x jogos — Segunda fase / Repescagem Group: Dom Bosco-MT tabela [6, 6, 0, 0, 11, 2] jogos [6, 6, 0, 0, 13, 2] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / Repescagem Group: Diamantinense tabela [6, 1, 0, 5, 4, 8] jogos [6, 1, 0, 5, 4, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Terceira fase / -: Dom Bosco-MT tabela [10, 5, 2, 3, 15, 9] jogos [12, 6, 3, 3, 17, 10] — a tabela conta 10 jogos e as fontes trazem 12
- tabela publicada x jogos — Terceira fase / -: União-MT tabela [10, 4, 4, 2, 12, 9] jogos [12, 4, 5, 3, 13, 11] — a tabela conta 10 jogos e as fontes trazem 12
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cáceres
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Diamantinense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Gabirobense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sinop
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tangará
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vila Aurora
- Cáceres — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cáceres)
- Diamantinense — clube que o ogol não tem; entra só pela RSSSF
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Gabirobense — clube que o ogol não tem; entra só pela RSSSF
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Sinop — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sinop)
- Tangará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tangará)
- Vila Aurora — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vila Aurora)

### 1992

- sem ocorrências

### 1993

- sem ocorrências

### 1994

- tabela publicada x jogos — Primeira fase / Grupo A: CEOV Operário tabela [12, 7, 1, 4, 20, 9] jogos [13, 7, 2, 4, 21, 10] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Primeira fase / Grupo A: Mixto tabela [12, 6, 3, 3, 15, 11] jogos [13, 6, 4, 3, 16, 12] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Primeira fase / Grupo A: Sorriso EC tabela [12, 6, 2, 4, 18, 13] jogos [12, 5, 3, 4, 18, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo A: São José-MT tabela [12, 5, 3, 4, 13, 11] jogos [12, 5, 4, 3, 13, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo A: Sorriso EC tabela [12, 6, 2, 4, 18, 13] jogos [12, 5, 3, 4, 18, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo A: São José-MT tabela [12, 5, 3, 4, 13, 11] jogos [12, 5, 4, 3, 13, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Mixto tabela [8, 3, 2, 3, 7, 8] jogos [9, 3, 2, 4, 7, 10] — a tabela conta 8 jogos e as fontes trazem 9
- tabela publicada x jogos — Segunda fase / -: Dom Bosco-MT tabela [8, 2, 4, 2, 7, 6] jogos [9, 3, 4, 2, 9, 6] — a tabela conta 8 jogos e as fontes trazem 9
- tabela publicada x jogos — Segunda fase / -: Mixto tabela [8, 3, 2, 3, 7, 8] jogos [9, 3, 2, 4, 7, 10] — a tabela conta 8 jogos e as fontes trazem 9
- tabela publicada x jogos — Segunda fase / -: Dom Bosco-MT tabela [8, 2, 4, 2, 7, 6] jogos [9, 3, 4, 2, 9, 6] — a tabela conta 8 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: CEOV Operário tabela [25, 16, 5, 4, 47, 21] jogos [25, 15, 6, 4, 47, 21] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Sorriso EC tabela [22, 12, 5, 5, 34, 22] jogos [22, 11, 6, 5, 34, 22] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Mixto tabela [22, 9, 5, 8, 23, 22] jogos [22, 9, 6, 7, 23, 22] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: São José-MT tabela [12, 5, 3, 4, 13, 11] jogos [12, 5, 4, 3, 13, 11] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cáceres
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio Jaciara
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sinop
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tangará
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União de Vera
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vila Aurora
- Cáceres — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cáceres)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Grêmio Jaciara — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio Jaciara)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Sinop — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sinop)
- Tangará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tangará)
- União de Vera — clube que o ogol não tem; entra só pela RSSSF
- Vila Aurora — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vila Aurora)
- Segunda fase: CEOV Operário +1 ponto(s) (tabela da página: 14 pontos com 5 V e 3 E; punição ou bônus)
- Segunda fase: Vila Aurora +1 ponto(s) (tabela da página: 5 pontos com 1 V e 2 E; punição ou bônus)
- classificação geral da página: Mixto +1 ponto(s) no total (24 pontos com 9 V e 5 E)

### 1995

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cáceres
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sinop
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tangará
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União Garimpeira
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vila Aurora
- Cáceres — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cáceres)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Sinop — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sinop)
- Tangará — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tangará)
- União Garimpeira — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União Garimpeira)
- Vila Aurora — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vila Aurora)
- Primeira fase: CEOV Operário +3 ponto(s) (tabela da página: 41 pontos com 11 V e 5 E; punição ou bônus)

### 1996

- tabela publicada x jogos — Terceira fase / -: Mixto tabela [3, 3, 0, 0, 6, 2] jogos [23, 15, 6, 2, 35, 12] — a tabela conta 3 jogos e as fontes trazem 23
- tabela publicada x jogos — Terceira fase / -: Sinop tabela [3, 2, 0, 1, 4, 2] jogos [23, 7, 7, 9, 31, 31] — a tabela conta 3 jogos e as fontes trazem 23
- tabela publicada x jogos — Terceira fase / -: EC Operário-MT tabela [3, 1, 0, 2, 4, 5] jogos [18, 8, 5, 5, 26, 19] — a tabela conta 3 jogos e as fontes trazem 18
- tabela publicada x jogos — Terceira fase / -: Barra do Garças tabela [3, 0, 0, 3, 3, 8] jogos [20, 8, 4, 8, 27, 29] — a tabela conta 3 jogos e as fontes trazem 20
- tabela publicada x jogos — Terceira fase / -: Mixto tabela [3, 2, 0, 1, 6, 4] jogos [23, 15, 6, 2, 35, 12] — a tabela conta 3 jogos e as fontes trazem 23
- tabela publicada x jogos — Terceira fase / -: Barra do Garças tabela [3, 2, 0, 1, 7, 6] jogos [20, 8, 4, 8, 27, 29] — a tabela conta 3 jogos e as fontes trazem 20
- tabela publicada x jogos — Terceira fase / -: EC Operário-MT tabela [3, 1, 1, 1, 3, 3] jogos [18, 8, 5, 5, 26, 19] — a tabela conta 3 jogos e as fontes trazem 18
- tabela publicada x jogos — Terceira fase / -: Sinop tabela [3, 0, 1, 2, 4, 7] jogos [23, 7, 7, 9, 31, 31] — a tabela conta 3 jogos e as fontes trazem 23
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cáceres
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Flórida
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio Jaciara
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sinop
- Cáceres — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cáceres)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Flórida — clube que o ogol não tem; entra só pela RSSSF
- Grêmio Jaciara — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio Jaciara)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Sinop — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sinop)

### 1997

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cáceres
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sinop
- Cáceres — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cáceres)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Sinop — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sinop)

### 1998

- tabela publicada x jogos — Segunda fase / -: Sinop tabela [5, 3, 2, 0, 13, 5] jogos [5, 3, 2, 0, 12, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Barra do Garças tabela [5, 3, 0, 2, 10, 10] jogos [5, 3, 0, 2, 10, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Sinop tabela [10, 6, 4, 0, 21, 10] jogos [10, 6, 4, 0, 20, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Barra do Garças tabela [10, 4, 2, 4, 14, 15] jogos [10, 4, 2, 4, 14, 14] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cáceres
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sinop
- Cáceres — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cáceres)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Sinop — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sinop)

### 1999

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Araguaia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cáceres
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Diamantino
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio Jaciara
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sinop
- Araguaia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Araguaia)
- Cáceres — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cáceres)
- Diamantino — clube que o ogol não tem; entra só pela RSSSF
- Grêmio Jaciara — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio Jaciara)
- Sinop — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sinop)

### 2000

- tabela publicada x jogos — Primeira fase / -: Berga tabela [8, 6, 1, 1, 24, 12] jogos [8, 6, 1, 1, 26, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Sinop tabela [8, 6, 2, 0, 21, 5] jogos [14, 8, 4, 2, 31, 14] — a tabela conta 8 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Juventude-MT tabela [8, 4, 3, 1, 16, 10] jogos [14, 8, 4, 2, 24, 16] — a tabela conta 8 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: União-MT tabela [8, 4, 2, 2, 15, 11] jogos [14, 5, 5, 4, 22, 21] — a tabela conta 8 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Berga tabela [8, 4, 1, 3, 23, 12] jogos [14, 6, 3, 5, 30, 18] — a tabela conta 8 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Mixto tabela [8, 3, 4, 1, 12, 7] jogos [14, 5, 6, 3, 21, 15] — a tabela conta 8 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Mato Grosso EC tabela [8, 1, 5, 2, 7, 5] jogos [14, 3, 5, 6, 12, 12] — a tabela conta 8 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Berga tabela [16, 10, 2, 4, 47, 24] jogos [16, 10, 2, 4, 49, 25] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Juventude-MT tabela [6, 4, 1, 1, 8, 6] jogos [28, 16, 8, 4, 46, 29] — a tabela conta 6 jogos e as fontes trazem 28
- tabela publicada x jogos — Segunda fase / -: Sinop tabela [6, 2, 2, 2, 10, 9] jogos [28, 14, 7, 7, 57, 31] — a tabela conta 6 jogos e as fontes trazem 28
- tabela publicada x jogos — Segunda fase / -: Mixto tabela [6, 2, 2, 2, 9, 8] jogos [25, 9, 8, 8, 31, 28] — a tabela conta 6 jogos e as fontes trazem 25
- tabela publicada x jogos — Segunda fase / -: Berga tabela [6, 2, 2, 2, 7, 6] jogos [25, 12, 6, 7, 58, 34] — a tabela conta 6 jogos e as fontes trazem 25
- tabela publicada x jogos — Segunda fase / -: Mato Grosso EC tabela [6, 2, 0, 4, 5, 7] jogos [22, 7, 6, 9, 21, 20] — a tabela conta 6 jogos e as fontes trazem 22
- tabela publicada x jogos — Segunda fase / -: União-MT tabela [6, 1, 3, 2, 7, 10] jogos [22, 8, 8, 6, 34, 29] — a tabela conta 6 jogos e as fontes trazem 22
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Berga
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cáceres
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Grêmio Jaciara
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sinop
- Berga — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Berga)
- Cáceres — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cáceres)
- Grêmio Jaciara — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Grêmio Jaciara)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Sinop — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sinop)

### 2001

- tabela publicada x jogos — Primeira fase / Grupo A: Sorriso EC tabela [16, 7, 5, 4, 25, 15] jogos [16, 8, 5, 3, 25, 15] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo A: Santa Cruz-MT tabela [16, 3, 5, 8, 16, 30] jogos [17, 4, 5, 8, 20, 30] — a tabela conta 16 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / Grupo B: Juventude-MT tabela [16, 9, 5, 2, 34, 16] jogos [17, 10, 5, 2, 38, 17] — a tabela conta 16 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / Grupo B: Dom Bosco-MT tabela [16, 3, 2, 11, 12, 31] jogos [17, 3, 3, 11, 15, 34] — a tabela conta 16 jogos e as fontes trazem 17
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cáceres
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dom Bosco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mixto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sinop
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vila Aurora
- Cáceres — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cáceres)
- Dom Bosco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dom Bosco-MT)
- Mixto — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Mixto)
- Sinop — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sinop)
- Vila Aurora — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vila Aurora)
- Primeira fase / Grupo B: União-MT com 25 pontos na classificação geral (-1), mas a linha não fecha com os jogos lidos: sem ajuste

### 2002

- tabela publicada x jogos — Primeira fase / Grupo A: EC Operário-MT tabela [8, 5, 3, 0, 26, 11] jogos [9, 6, 3, 0, 27, 11] — a tabela conta 8 jogos e as fontes trazem 9
- tabela publicada x jogos — Primeira fase / Grupo A: Juventude-MT tabela [8, 3, 4, 1, 11, 7] jogos [10, 4, 5, 1, 15, 9] — a tabela conta 8 jogos e as fontes trazem 10
- tabela publicada x jogos — Primeira fase / Grupo A: União-MT tabela [8, 2, 4, 2, 12, 12] jogos [10, 3, 5, 2, 14, 13] — a tabela conta 8 jogos e as fontes trazem 10
- tabela publicada x jogos — Primeira fase / Grupo A: Nova Xavantina tabela [8, 2, 1, 5, 6, 17] jogos [9, 2, 2, 5, 8, 19] — a tabela conta 8 jogos e as fontes trazem 9
- tabela publicada x jogos — Primeira fase / Grupo A: Barra do Garças tabela [8, 2, 0, 6, 7, 15] jogos [9, 3, 0, 6, 9, 16] — a tabela conta 8 jogos e as fontes trazem 9
- tabela publicada x jogos — Primeira fase / Grupo B: Arsenal-MT tabela [6, 3, 1, 2, 9, 8] jogos [7, 4, 1, 2, 12, 10] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Primeira fase / Grupo B: Santa Cruz-MT tabela [6, 2, 3, 1, 7, 7] jogos [8, 3, 4, 1, 13, 8] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: Dom Bosco-MT tabela [6, 2, 1, 3, 10, 9] jogos [8, 4, 1, 3, 14, 10] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: Sinop tabela [6, 2, 1, 3, 8, 10] jogos [8, 3, 2, 3, 13, 13] — a tabela conta 6 jogos e as fontes trazem 8
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Berga
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Diamantino
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Nova Xavantina
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sinop
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vila Aurora
- Berga — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Berga)
- Diamantino — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Diamantino)
- Nova Xavantina — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Nova Xavantina)
- Sinop — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sinop)
- Vila Aurora — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vila Aurora)
- adversário diferente no ogol — RSSSF Juventude-MT 4-0 Dom Bosco-MT, ogol Juventude-MT 4-0 Sorriso EC (2002-05-01); fica a RSSSF
- adversário diferente no ogol — RSSSF Juventude-MT 2-1 Arsenal-MT, ogol Juventude-MT 2-1 Sorriso EC (2002-05-05); fica a RSSSF
- adversário diferente no ogol — RSSSF União-MT 3-1 EC Operário-MT, ogol União-MT 3-1 CEOV Operário (2002-05-05); fica a RSSSF
- adversário diferente no ogol — RSSSF Arsenal-MT 1-0 Juventude-MT, ogol Sorriso EC 1-0 Juventude-MT (2002-05-12); fica a RSSSF
- adversário diferente no ogol — RSSSF EC Operário-MT 2-0 União-MT, ogol CEOV Operário 2-0 União-MT (2002-05-12); fica a RSSSF
- adversário diferente no ogol — RSSSF Juventude-MT 1-1 EC Operário-MT, ogol Juventude-MT 1-1 CEOV Operário (2002-05-18); fica a RSSSF
- adversário diferente no ogol — RSSSF EC Operário-MT 1-1 Juventude-MT, ogol CEOV Operário 1-1 Juventude-MT (2002-05-26); fica a RSSSF
- só na RSSSF (não achado no ogol): Barra do Garças 3-1 União-MT (2002-02-17)
- só na RSSSF (não achado no ogol): Nova Xavantina 0-1 EC Operário-MT (2002-02-17)
- só na RSSSF (não achado no ogol): EC Operário-MT 1-0 Vila Aurora (2002-02-23)
- só na RSSSF (não achado no ogol): União-MT 4-1 Nova Xavantina (2002-02-24)
- só na RSSSF (não achado no ogol): Juventude-MT 3-0 Barra do Garças (2002-02-26)
- só na RSSSF (não achado no ogol): Barra do Garças 0-1 Nova Xavantina (2002-03-03)
- só na RSSSF (não achado no ogol): Vila Aurora 1-1 União-MT (2002-03-03)
- só na RSSSF (não achado no ogol): Juventude-MT 2-2 EC Operário-MT (2002-03-05)
- só na RSSSF (não achado no ogol): EC Operário-MT 3-0 Barra do Garças (2002-03-07)
- só na RSSSF (não achado no ogol): Nova Xavantina 2-2 Vila Aurora (2002-03-10)
- só na RSSSF (não achado no ogol): União-MT 1-1 Juventude-MT (2002-03-12)
- só na RSSSF (não achado no ogol): Barra do Garças 2-1 Vila Aurora (2002-03-17)
- só na RSSSF (não achado no ogol): União-MT 2-5 EC Operário-MT (2002-03-17)
- só na RSSSF (não achado no ogol): Vila Aurora 1-1 Juventude-MT (2002-03-26)
- só na RSSSF (não achado no ogol): EC Operário-MT 8-1 Nova Xavantina (2002-03-30)
- só na RSSSF (não achado no ogol): União-MT 2-0 Barra do Garças (2002-03-31)
- só na RSSSF (não achado no ogol): Juventude-MT 3-1 Vila Aurora (2002-04-02)
- só na RSSSF (não achado no ogol): EC Operário-MT 3-2 Barra do Garças (2002-04-06)
- só na RSSSF (não achado no ogol): União-MT 1-0 Vila Aurora (2002-04-07)
- só na RSSSF (não achado no ogol): Nova Xavantina 0-1 Juventude-MT (2002-04-09)
- só na RSSSF (não achado no ogol): EC Operário-MT 1-1 União-MT (2002-04-13)
- só na RSSSF (não achado no ogol): Barra do Garças 1-0 Juventude-MT (2002-04-16)
- só na RSSSF (não achado no ogol): EC Operário-MT 3-3 Juventude-MT (2002-04-20)
- só na RSSSF (não achado no ogol): Nova Xavantina 1-1 União-MT (2002-04-21)
- só na RSSSF (não achado no ogol): Juventude-MT 1-0 Nova Xavantina (2002-04-24)
- só na RSSSF (não achado no ogol): Nova Xavantina 2-1 Barra do Garças (2002-04-28)
- só na RSSSF (não achado no ogol): Juventude-MT 0-0 União-MT (2002-04-28)
- só na RSSSF (não achado no ogol): Arsenal-MT 2-1 Sinop (2002-02-16)
- só na RSSSF (não achado no ogol): Santa Cruz-MT 1-1 Berga (2002-02-17)
- só na RSSSF (não achado no ogol): Dom Bosco-MT 4-2 Arsenal-MT (2002-02-24)
- só na RSSSF (não achado no ogol): Sinop 3-1 Diamantino (2002-02-24)
- só na RSSSF (não achado no ogol): Berga 2-2 Sinop (2002-03-02)
- só na RSSSF (não achado no ogol): Diamantino 0-5 Santa Cruz-MT (2002-03-03)
- só na RSSSF (não achado no ogol): Diamantino 0-2 Dom Bosco-MT (2002-03-05)
- só na RSSSF (não achado no ogol): Sinop 3-1 Dom Bosco-MT (2002-03-09)
- só na RSSSF (não achado no ogol): Santa Cruz-MT 1-1 Arsenal-MT (2002-03-10)
- só na RSSSF (não achado no ogol): Sinop 1-1 Santa Cruz-MT (2002-03-16)
- só na RSSSF (não achado no ogol): Dom Bosco-MT 2-1 Berga (2002-03-16)
- só na RSSSF (não achado no ogol): Berga 2-3 Arsenal-MT (2002-03-24)
- só na RSSSF (não achado no ogol): Santa Cruz-MT 0-0 Dom Bosco-MT (2002-03-24)
- só na RSSSF (não achado no ogol): Arsenal-MT 1-0 Dom Bosco-MT (2002-03-30)
- só na RSSSF (não achado no ogol): Dom Bosco-MT 2-3 Santa Cruz-MT (2002-04-06)
- só na RSSSF (não achado no ogol): Arsenal-MT 1-2 Sinop (2002-04-06)
- só na RSSSF (não achado no ogol): Santa Cruz-MT 2-1 Sinop (2002-04-19)
- só na RSSSF (não achado no ogol): Arsenal-MT 2-0 Santa Cruz-MT (2002-04-24)
- só na RSSSF (não achado no ogol): Dom Bosco-MT 3-0 Sinop (2002-04-28)

### 2003

- tabela publicada x jogos — Fase final / -: Sinop tabela [10, 4, 3, 3, 15, 14] jogos [10, 4, 3, 3, 16, 15] — há jogo do clube sem conferência no ogol
- placar diferente no ogol, num jogo a mais de 7 dias — Cuiabá x Grêmio Jaciara (RSSSF 3-1, ogol 3-2, 2003-04-27); fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Barra do Garças 1-1 Santa Cruz-MT: RSSSF 2003-05-11, ogol 2003-04-20; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Cuiabá 3-1 Grêmio Jaciara: RSSSF 2003-05-11, ogol 2003-04-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Barra do Garças 1-1 Cuiabá: RSSSF 2003-05-18, ogol 2003-04-20; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Cuiabá 3-2 Barra do Garças: RSSSF 2003-05-25, ogol 2003-04-27; fica a da RSSSF
- adversário diferente no ogol — RSSSF Santa Cruz-MT 1-2 EC Operário-MT, ogol Santa Cruz-MT 1-2 Operário-MT (2003-02-09); fica a RSSSF
- adversário diferente no ogol — RSSSF EC Operário-MT 0-3 Sinop, ogol Operário-MT 0-3 Sinop (2003-02-15); fica a RSSSF
- adversário diferente no ogol — RSSSF EC Operário-MT 1-1 Dom Bosco-MT, ogol Operário-MT 1-1 Dom Bosco-MT (2003-02-23); fica a RSSSF
- adversário diferente no ogol — RSSSF Cuiabá 1-0 EC Operário-MT, ogol Cuiabá 1-0 Operário-MT (2003-02-27); fica a RSSSF
- adversário diferente no ogol — RSSSF Mixto 1-1 EC Operário-MT, ogol Mixto 1-1 Operário-MT (2003-03-16); fica a RSSSF
- adversário diferente no ogol — RSSSF EC Operário-MT 2-1 Santa Cruz-MT, ogol Operário-MT 2-1 Santa Cruz-MT (2003-03-19); fica a RSSSF
- adversário diferente no ogol — RSSSF Sinop 3-1 EC Operário-MT, ogol Sinop 3-1 Operário-MT (2003-03-23); fica a RSSSF
- adversário diferente no ogol — RSSSF Dom Bosco-MT 1-1 EC Operário-MT, ogol Dom Bosco-MT 1-1 Operário-MT (2003-03-30); fica a RSSSF
- adversário diferente no ogol — RSSSF EC Operário-MT 3-4 Cuiabá, ogol Operário-MT 3-4 Cuiabá (2003-04-06); fica a RSSSF
- adversário diferente no ogol — RSSSF EC Operário-MT 3-2 Mixto, ogol Operário-MT 3-2 Mixto (2003-04-08); fica a RSSSF

### 2004

- tabela publicada x jogos — Fase única / Grupo A: Cuiabá tabela [12, 9, 3, 0, 26, 8] jogos [12, 9, 3, 0, 26, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / Grupo A: Parecis tabela [12, 2, 0, 10, 10, 24] jogos [12, 2, 0, 10, 10, 25] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / Grupo B: União-MT tabela [12, 6, 4, 2, 27, 21] jogos [12, 6, 4, 2, 28, 20] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Vila Aurora tabela [7, 3, 3, 1, 16, 9] jogos [7, 4, 3, 0, 16, 9] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: CEOV Operário tabela [6, 2, 1, 3, 9, 10] jogos [7, 3, 1, 3, 12, 10] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Segunda fase / -: Sinop tabela [6, 0, 3, 3, 7, 12] jogos [7, 0, 3, 4, 7, 15] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Segunda fase / -: Vila Aurora tabela [7, 3, 3, 1, 16, 9] jogos [7, 4, 3, 0, 16, 9] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Repescagem / Grupo D: Tangará tabela [2, 0, 1, 1, 2, 6] jogos [2, 0, 1, 1, 2, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Repescagem / Grupo E: Dom Bosco-MT tabela [2, 0, 1, 1, 4, 4] jogos [2, 0, 1, 1, 4, 7] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Semifinal / -: Cuiabá tabela [6, 2, 2, 2, 9, 7] jogos [6, 2, 2, 2, 10, 7] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- adversário diferente no ogol — RSSSF Sinop 1-1 Atlético Sorriso, ogol Sinop 1-1 Sorriso EC (2004-03-06); fica a RSSSF
- adversário diferente no ogol — RSSSF Atlético Sorriso 1-1 Luverdense, ogol Sorriso EC 1-1 Luverdense (2004-03-13); fica a RSSSF
- adversário diferente no ogol — RSSSF Atlético Sorriso 3-0 Parecis, ogol Sorriso EC 3-0 Parecis (2004-03-20); fica a RSSSF
- adversário diferente no ogol — RSSSF Santa Cruz-MT 3-1 Atlético Sorriso, ogol Santa Cruz-MT 3-1 Sorriso EC (2004-03-28); fica a RSSSF
- adversário diferente no ogol — RSSSF Cuiabá 4-1 Atlético Sorriso, ogol Cuiabá 4-1 Sorriso EC (2004-03-30); fica a RSSSF
- adversário diferente no ogol — RSSSF Atlético Sorriso 0-0 Tangará, ogol Sorriso EC 0-0 Tangará (2004-04-03); fica a RSSSF
- adversário diferente no ogol — RSSSF Atlético Sorriso 0-3 Sinop, ogol Sorriso EC 0-3 Sinop (2004-04-08); fica a RSSSF
- adversário diferente no ogol — RSSSF Luverdense 4-2 Atlético Sorriso, ogol Luverdense 4-2 Sorriso EC (2004-04-11); fica a RSSSF
- adversário diferente no ogol — RSSSF Parecis 4-0 Atlético Sorriso, ogol Parecis 4-0 Sorriso EC (2004-04-18); fica a RSSSF
- adversário diferente no ogol — RSSSF Atlético Sorriso 2-1 Santa Cruz-MT, ogol Sorriso EC 2-1 Santa Cruz-MT (2004-04-21); fica a RSSSF
- adversário diferente no ogol — RSSSF Atlético Sorriso 0-1 Cuiabá, ogol Sorriso EC 0-1 Cuiabá (2004-04-24); fica a RSSSF
- adversário diferente no ogol — RSSSF Tangará 2-3 Atlético Sorriso, ogol Tangará 2-3 Sorriso EC (2004-04-28); fica a RSSSF
- adversário diferente no ogol — RSSSF Atlético Sorriso 1-1 Tangará, ogol Sorriso EC 1-1 Tangará (2004-05-06); fica a RSSSF
- adversário diferente no ogol — RSSSF Parecis 0-1 Atlético Sorriso, ogol Parecis 0-1 Sorriso EC (2004-05-16); fica a RSSSF
- jogo só no ogol, incluído em Final: Sorriso EC 0-1 Mixto (2004-05-20)
- jogo só no ogol, incluído em Final: Mixto 3-1 Sorriso EC (2004-05-22)
- só na RSSSF (não achado no ogol): Mixto 1-0 Atlético Sorriso (2004-05-20)
- só na RSSSF (não achado no ogol): Atlético Sorriso 1-3 Mixto (2004-05-22)
- vencedor da final pelos jogos (Mixto) diferente do campeão oficial (Cuiabá); fica o oficial
- Segunda fase: Vila Aurora com 15 pontos na tabela (+3), mas a linha não fecha com os jogos lidos: sem ajuste

### 2005

- tabela publicada x jogos — Primeira fase / Grupo A: Tangará tabela [6, 3, 2, 1, 8, 8] jogos [6, 2, 2, 2, 7, 9] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: Cuiabá tabela [8, 3, 4, 1, 20, 10] jogos [8, 3, 4, 1, 20, 12] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo C: Grêmio Jaciara tabela [8, 3, 3, 2, 16, 13] jogos [8, 3, 3, 2, 16, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Operário-MT tabela [8, 3, 1, 4, 14, 16] jogos [8, 3, 1, 4, 14, 17] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada

### 2006

- tabela publicada x jogos — 1º Turno / Grupo A: Cacerense tabela [10, 3, 5, 2, 11, 9] jogos [10, 3, 5, 2, 11, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 1º Turno / Grupo A: Mixto tabela [10, 4, 1, 5, 10, 15] jogos [10, 4, 1, 5, 11, 15] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 1º Turno / Grupo B: Cuiabá tabela [10, 3, 2, 5, 14, 19] jogos [10, 3, 2, 5, 14, 18] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Mixto tabela [20, 8, 5, 7, 25, 26] jogos [20, 8, 5, 7, 26, 26] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Cacerense tabela [20, 6, 5, 9, 18, 28] jogos [20, 6, 5, 9, 18, 29] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Cuiabá tabela [19, 6, 2, 11, 27, 37] jogos [19, 6, 2, 11, 27, 36] — há jogo do clube sem conferência no ogol
- só na RSSSF (não achado no ogol): Cuiabá None-None Santa Cruz-MT (2006-05-09)
- 1º Turno / Grupo B: Cuiabá com 10 pontos na tabela (-1), mas a linha não fecha com os jogos lidos: sem ajuste
- Fase final: Cuiabá com 19 pontos na tabela (-1), fora da ordem da tabela (erro da página?): sem ajuste

### 2007

- tabela publicada x jogos — Segunda fase / -: Barra do Garças tabela [6, 2, 1, 3, 8, 9] jogos [6, 2, 1, 3, 9, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Barra do Garças tabela [6, 2, 1, 3, 8, 9] jogos [6, 2, 1, 3, 9, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Repescagem / -: Sorriso EC tabela [6, 3, 0, 3, 13, 21] jogos [8, 3, 0, 5, 14, 27] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — Repescagem / -: União-MT tabela [6, 4, 2, 0, 19, 4] jogos [8, 6, 2, 0, 25, 5] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — Repescagem / -: Sorriso EC tabela [6, 3, 0, 3, 13, 21] jogos [8, 3, 0, 5, 14, 27] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — Repescagem / -: União-MT tabela [6, 4, 2, 0, 19, 4] jogos [8, 6, 2, 0, 25, 5] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Barra do Garças tabela [16, 5, 5, 6, 22, 21] jogos [16, 5, 5, 6, 23, 22] — há jogo do clube sem conferência no ogol
- adversário diferente no ogol — RSSSF Cacerense 0-0 Operário-MT, ogol Cacerense 0-0 CEOV Operário (2007-02-04); fica a RSSSF
- adversário diferente no ogol — RSSSF Operário-MT 2-0 Sinop, ogol CEOV Operário 2-0 Sinop (2007-02-08); fica a RSSSF
- adversário diferente no ogol — RSSSF Operário-MT 2-2 Dom Bosco-MT, ogol CEOV Operário 2-2 Dom Bosco-MT (2007-02-11); fica a RSSSF
- adversário diferente no ogol — RSSSF Luverdense 2-0 Operário-MT, ogol Luverdense 2-0 CEOV Operário (2007-02-25); fica a RSSSF
- adversário diferente no ogol — RSSSF Sorriso EC 1-1 Operário-MT, ogol Sorriso EC 1-1 CEOV Operário (2007-03-01); fica a RSSSF
- adversário diferente no ogol — RSSSF Operário-MT 1-3 Cacerense, ogol CEOV Operário 1-3 Cacerense (2007-03-04); fica a RSSSF
- adversário diferente no ogol — RSSSF Dom Bosco-MT 0-0 Operário-MT, ogol Dom Bosco-MT 0-0 CEOV Operário (2007-03-10); fica a RSSSF
- adversário diferente no ogol — RSSSF Operário-MT 2-0 Sorriso EC, ogol CEOV Operário 2-0 Sorriso EC (2007-03-13); fica a RSSSF
- adversário diferente no ogol — RSSSF Operário-MT 3-2 Luverdense, ogol CEOV Operário 3-2 Luverdense (2007-03-18); fica a RSSSF
- adversário diferente no ogol — RSSSF Sinop 1-2 Operário-MT, ogol Sinop 1-2 CEOV Operário (2007-03-25); fica a RSSSF
- adversário diferente no ogol — RSSSF Vila Aurora 1-1 Operário-MT, ogol Vila Aurora 1-1 CEOV Operário (2007-04-01); fica a RSSSF
- adversário diferente no ogol — RSSSF Operário-MT 0-0 Grêmio Jaciara, ogol CEOV Operário 0-0 Grêmio Jaciara (2007-04-05); fica a RSSSF
- adversário diferente no ogol — RSSSF Operário-MT 3-2 Barra do Garças, ogol CEOV Operário 3-2 Barra do Garças (2007-04-08); fica a RSSSF
- adversário diferente no ogol — RSSSF Barra do Garças 4-0 Operário-MT, ogol Barra do Garças 4-0 CEOV Operário (2007-04-15); fica a RSSSF
- adversário diferente no ogol — RSSSF Grêmio Jaciara 2-1 Operário-MT, ogol Grêmio Jaciara 2-1 CEOV Operário (2007-04-19); fica a RSSSF
- adversário diferente no ogol — RSSSF Operário-MT 0-1 Vila Aurora, ogol CEOV Operário 0-1 Vila Aurora (2007-04-22); fica a RSSSF

### 2008

- tabela publicada x jogos — Fase final / -: União-MT tabela [22, 13, 3, 6, 51, 21] jogos [22, 13, 6, 3, 51, 21] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- mando invertido no ogol — RSSSF Vila Aurora 4-3 Mato Grosso EC, ogol Mato Grosso EC 3-4 Vila Aurora (2008-02-16); fica a RSSSF
- mando invertido no ogol — RSSSF Tangará 0-4 Vila Aurora, ogol Vila Aurora 4-0 Tangará (2008-04-03); fica a RSSSF
- placar diferente no ogol — Luverdense x Cacerense (2008-04-24): RSSSF 3-1, ogol 3-2; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Rondonópolis 1-0 EC Primavera-MT: RSSSF 2008-03-20, ogol 2008-01-20; fica a da RSSSF
- só na RSSSF (não achado no ogol): Grêmio Jaciara None-None Sinop (2008-04-06)
- Fase final: União-MT com 45 pontos na tabela (+3), fora da ordem da tabela (erro da página?): sem ajuste

### 2009

- tabela publicada x jogos — Primeira fase / Grupo B: Barra do Garças tabela [12, 6, 6, 0, 28, 13] jogos [13, 7, 6, 0, 32, 13] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Primeira fase / Grupo B: Araguaia tabela [12, 6, 3, 3, 16, 14] jogos [13, 7, 3, 3, 17, 14] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Primeira fase / Grupo B: Vila Aurora tabela [12, 5, 4, 3, 17, 12] jogos [13, 5, 5, 3, 19, 14] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Primeira fase / Grupo B: União-MT tabela [12, 5, 4, 3, 14, 10] jogos [13, 5, 4, 4, 17, 14] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Primeira fase / Grupo B: Rondonópolis tabela [12, 3, 4, 5, 17, 20] jogos [13, 3, 4, 6, 17, 22] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Primeira fase / Grupo B: Cáceres tabela [12, 2, 3, 7, 13, 22] jogos [13, 3, 3, 7, 15, 23] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Primeira fase / Grupo B: Cacerense tabela [12, 1, 4, 7, 9, 23] jogos [13, 1, 4, 8, 9, 24] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Primeira fase / Grupo B: Barra do Garças tabela [12, 6, 6, 0, 28, 13] jogos [13, 7, 6, 0, 32, 13] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Primeira fase / Grupo B: Araguaia tabela [12, 6, 3, 3, 16, 14] jogos [13, 7, 3, 3, 17, 14] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Primeira fase / Grupo B: Vila Aurora tabela [12, 5, 4, 3, 17, 12] jogos [13, 5, 5, 3, 19, 14] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Primeira fase / Grupo B: União-MT tabela [12, 5, 4, 3, 14, 10] jogos [13, 5, 4, 4, 17, 14] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Primeira fase / Grupo B: Rondonópolis tabela [12, 3, 4, 5, 17, 20] jogos [13, 3, 4, 6, 17, 22] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Primeira fase / Grupo B: Cáceres tabela [12, 2, 3, 7, 13, 22] jogos [13, 3, 3, 7, 15, 23] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Primeira fase / Grupo B: Cacerense tabela [12, 1, 4, 7, 9, 23] jogos [13, 1, 4, 8, 9, 24] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Segunda fase / Grupo C: Luverdense tabela [6, 4, 0, 2, 14, 6] jogos [6, 4, 0, 2, 11, 6] — placar diverge entre RSSSF e ogol em Luverdense x Mixto (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Segunda fase / Grupo C: Mixto tabela [6, 2, 0, 4, 9, 17] jogos [6, 2, 0, 4, 9, 14] — placar diverge entre RSSSF e ogol em Luverdense x Mixto (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Segunda fase / Grupo C: Luverdense tabela [6, 4, 0, 2, 14, 6] jogos [6, 4, 0, 2, 11, 6] — placar diverge entre RSSSF e ogol em Luverdense x Mixto (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Segunda fase / Grupo C: Mixto tabela [6, 2, 0, 4, 9, 17] jogos [6, 2, 0, 4, 9, 14] — placar diverge entre RSSSF e ogol em Luverdense x Mixto (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: Luverdense tabela [24, 14, 4, 6, 43, 22] jogos [24, 14, 4, 6, 40, 22] — placar diverge entre RSSSF e ogol em Luverdense x Mixto (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: Araguaia tabela [22, 11, 7, 4, 36, 28] jogos [23, 12, 7, 4, 37, 28] — a tabela conta 22 jogos e as fontes trazem 23
- tabela publicada x jogos — Fase final / -: Vila Aurora tabela [20, 8, 5, 7, 25, 23] jogos [21, 8, 6, 7, 27, 25] — a tabela conta 20 jogos e as fontes trazem 21
- tabela publicada x jogos — Fase final / -: Barra do Garças tabela [18, 8, 8, 2, 35, 21] jogos [19, 9, 8, 2, 39, 21] — a tabela conta 18 jogos e as fontes trazem 19
- tabela publicada x jogos — Fase final / -: Mixto tabela [20, 7, 4, 9, 34, 43] jogos [20, 7, 4, 9, 34, 40] — placar diverge entre RSSSF e ogol em Luverdense x Mixto (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: União-MT tabela [18, 6, 6, 6, 22, 18] jogos [19, 6, 6, 7, 25, 22] — a tabela conta 18 jogos e as fontes trazem 19
- tabela publicada x jogos — Fase final / -: Rondonópolis tabela [12, 3, 4, 5, 17, 20] jogos [13, 3, 4, 6, 17, 22] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase final / -: Cáceres tabela [12, 2, 3, 7, 13, 22] jogos [13, 3, 3, 7, 15, 23] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase final / -: Cacerense tabela [12, 1, 4, 7, 9, 23] jogos [13, 1, 4, 8, 9, 24] — a tabela conta 12 jogos e as fontes trazem 13
- mando invertido no ogol — RSSSF Operário-MT 3-0 CRAC-MT, ogol CRAC-MT 0-3 Operário-MT (2009-02-04); fica a RSSSF
- placar diferente no ogol — Cacerense x Araguaia (2009-03-19): RSSSF 2-2, ogol 1-1; fica o da RSSSF
- Primeira fase / Grupo A: Operário-MT -6 ponto(s) (tabela da página: 17 pontos com 6 V e 5 E; punição ou bônus)
- "os 2 últimos de cada grupo são rebaixad" na página, mas Sinop joga a edição seguinte: não marcado
- "os 2 últimos de cada grupo são rebaixad" na página, mas Cáceres joga a edição seguinte: não marcado
- "os 2 últimos de cada grupo são rebaixad" na página, mas Cacerense joga a edição seguinte: não marcado

### 2010

- placar diferente no ogol — Araguaia x Rondonópolis (2010-03-31): RSSSF 0-3, ogol 0-2; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Sinop 5-0 Cáceres: RSSSF 2010-02-25, ogol 2010-03-01; fica a da RSSSF
- só na RSSSF (não achado no ogol): Cacerense None-None Cáceres (2010-03-28)

### 2011

- mando invertido no ogol — RSSSF Luverdense 0-1 Vila Aurora, ogol Vila Aurora 1-0 Luverdense (2011-04-02); fica a RSSSF
- mando invertido no ogol — RSSSF Vila Aurora 2-1 Luverdense, ogol Luverdense 1-2 Vila Aurora (2011-04-06); fica a RSSSF
- mando invertido no ogol — RSSSF União-MT 3-1 Sorriso EC, ogol Sorriso EC 1-3 União-MT (2011-04-03); fica a RSSSF
- mando invertido no ogol — RSSSF Sorriso EC 1-3 União-MT, ogol União-MT 3-1 Sorriso EC (2011-04-06); fica a RSSSF
- mando invertido no ogol — RSSSF Barra do Garças 0-1 Mixto, ogol Mixto 1-0 Barra do Garças (2011-04-03); fica a RSSSF
- mando invertido no ogol — RSSSF Mixto 0-1 Barra do Garças, ogol Barra do Garças 1-0 Mixto (2011-04-06); fica a RSSSF
- mando invertido no ogol — RSSSF Cuiabá 3-3 Rondonópolis, ogol Rondonópolis 3-3 Cuiabá (2011-04-03); fica a RSSSF
- mando invertido no ogol — RSSSF Rondonópolis 1-2 Cuiabá, ogol Cuiabá 2-1 Rondonópolis (2011-04-06); fica a RSSSF
- mando invertido no ogol — RSSSF União-MT 0-2 Cuiabá, ogol Cuiabá 2-0 União-MT (2011-04-10); fica a RSSSF
- mando invertido no ogol — RSSSF Cuiabá 2-2 União-MT, ogol União-MT 2-2 Cuiabá (2011-04-14); fica a RSSSF
- mando invertido no ogol — RSSSF Vila Aurora 1-2 Barra do Garças, ogol Barra do Garças 2-1 Vila Aurora (2011-04-10); fica a RSSSF
- mando invertido no ogol — RSSSF Barra do Garças 1-1 Vila Aurora, ogol Vila Aurora 1-1 Barra do Garças (2011-04-15); fica a RSSSF

### 2012

- tabela publicada x jogos — Fase final / -: Luverdense tabela [22, 11, 8, 3, 39, 27] jogos [22, 11, 8, 3, 40, 26] — placar diverge entre RSSSF e ogol em Cuiabá x Luverdense (0-1 x 1-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: Cuiabá tabela [22, 13, 4, 5, 30, 13] jogos [22, 13, 4, 5, 29, 14] — placar diverge entre RSSSF e ogol em Cuiabá x Luverdense (0-1 x 1-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- placar diferente no ogol — CRAC-MT x Sorriso EC (2012-01-25): RSSSF 1-1, ogol 2-2; fica o da RSSSF
- placar diferente no ogol — União-MT x Sorriso EC (2012-02-05): RSSSF 0-0, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Mato Grosso EC x Barra do Garças (2012-02-25): RSSSF 1-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Cuiabá x Luverdense (2012-05-02): RSSSF 0-1, ogol 1-0; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Vila Aurora 0-3 União-MT: RSSSF 2012-04-11, ogol 2012-04-15; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Mixto 0-0 Cuiabá: RSSSF 2012-04-11, ogol 2012-04-15; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Sorriso EC 4-4 Luverdense: RSSSF 2012-04-11, ogol 2012-04-15; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Barra do Garças 1-1 Rondonópolis: RSSSF 2012-04-11, ogol 2012-04-15; fica a da RSSSF
- Fase final: Luverdense com 39 pontos na tabela (-2), fora da ordem da tabela (erro da página?): sem ajuste
- Fase final: Cuiabá com 44 pontos na tabela (+1), fora da ordem da tabela (erro da página?): sem ajuste

### 2013

- tabela publicada x jogos — Primeira fase / -: Luverdense tabela [16, 10, 5, 1, 29, 11] jogos [16, 10, 5, 1, 26, 11] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Vila Aurora tabela [16, 0, 6, 10, 10, 29] jogos [16, 0, 6, 10, 10, 26] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Luverdense tabela [18, 10, 5, 3, 30, 14] jogos [18, 10, 5, 3, 27, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Vila Aurora tabela [16, 0, 6, 10, 10, 29] jogos [16, 0, 6, 10, 10, 26] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada

### 2014

- mando invertido no ogol — RSSSF CEOV Operário 0-0 Luverdense, ogol Luverdense 0-0 CEOV Operário (2014-03-16); fica a RSSSF
- mando invertido no ogol — RSSSF Luverdense 0-0 CEOV Operário, ogol CEOV Operário 0-0 Luverdense (2014-03-23); fica a RSSSF

### 2015

- placar diferente no ogol — Rondonópolis x Dom Bosco-MT (2015-02-08): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Rondonópolis x Cacerense (2015-03-01): RSSSF 4-0, ogol 3-0; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Dom Bosco-MT 2-0 Rondonópolis: RSSSF 2015-03-08, ogol 2015-04-19; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Luverdense 2-0 CEOV Operário: RSSSF 2015-03-11, ogol 2015-04-19; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Dom Bosco-MT 0-1 Cuiabá: RSSSF 2015-03-15, ogol 2015-04-19; fica a da RSSSF
- Primeira fase / Grupo A: Sinop -4 ponto(s) (tabela da página: 8 pontos com 3 V e 3 E; punição ou bônus)
- Primeira fase / Grupo B: Cacerense -8 ponto(s) (tabela da página: 0 pontos com 2 V e 2 E; punição ou bônus)
- Primeira fase / Grupo B: União-MT -16 ponto(s) (tabela da página: -7 pontos com 2 V e 3 E; punição ou bônus)

### 2016

- 2 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- placar diferente no ogol — Sinop x CEOV Operário (2016-02-28): RSSSF 4-0, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Luverdense x Chapada (2016-02-28): RSSSF 4-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Cacerense x Luverdense (2016-03-06): RSSSF 2-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — União-MT x Araguaia (2016-03-06): RSSSF 2-0, ogol 1-0; fica o da RSSSF
- rebaixados pelo nome escrito no texto da página: Chapada, Operário-MT

### 2017

- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Dom Bosco-MT 2-1 Operário-MT: RSSSF 2017-03-05, ogol 2017-03-23; fica a da RSSSF
- Primeira fase / Grupo B: União-MT -6 ponto(s) (tabela da página: 11 pontos com 5 V e 2 E; punição ou bônus)

### 2018

- tabela publicada x jogos — Primeira fase / -: AA Araguaia tabela [9, 0, 2, 7, 8, 22] jogos [9, 0, 2, 7, 8, 19] — placar diverge entre RSSSF e ogol em Chapada x AA Araguaia (2-0 x 1-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Ação tabela [9, 4, 1, 4, 12, 15] jogos [9, 4, 1, 4, 9, 15] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- placar diferente no ogol — Chapada x AA Araguaia (2018-01-21): RSSSF 2-0, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — AA Araguaia x Luverdense (2018-03-04): RSSSF 2-2, ogol 0-3; fica o da RSSSF
- placar diferente no ogol — União-MT x Cuiabá (2018-03-28): RSSSF 0-4, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Sinop x Luverdense (2018-04-01): RSSSF 1-1, ogol 1-0; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CEOV Operário 2-0 União-MT: RSSSF 2018-02-28, ogol 2018-03-24; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Sinop 1-0 Luverdense: RSSSF 2018-03-11, ogol 2018-04-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — União-MT 0-4 Cuiabá: RSSSF 2018-03-28, ogol 2018-03-24; fica a da RSSSF
- adversário diferente no ogol — RSSSF Dom Bosco-MT 0-0 Cuiabá, ogol Ação 0-0 Cuiabá (2018-03-22); fica a RSSSF
- adversário diferente no ogol — RSSSF Cuiabá 1-0 Dom Bosco-MT, ogol Cuiabá 1-0 Ação (2018-03-25); fica a RSSSF
- datas_corrigidas.csv: CEOV Operário x União-MT achado pelo confronto e o placar (data no pacote 2018-02-28, na linha 2018-03-24) -> 2018-02-28
- datas_corrigidas.csv: Sinop x Luverdense achado pelo confronto e o placar (data no pacote 2018-03-11, na linha 2018-04-01) -> 2018-03-11
- datas_corrigidas.csv: União-MT x Cuiabá achado pelo confronto e o placar (data no pacote 2018-03-28, na linha 2018-03-24) -> 2018-03-28
- 3 datas corrigidas (datas_corrigidas.csv; ex.: CEOV Operário x União-MT 2018-03-24 -> 2018-02-28, Futebol Nacional (1ª fase, 28/02; em 24/03 é o 1-1 das quartas; RC5-018))
- Primeira fase: Dom Bosco-MT -16 ponto(s) (tabela da página: -2 pontos com 4 V e 2 E; punição ou bônus)
- Primeira fase: Ação com -2 pontos na tabela (-15), mas a linha não fecha com os jogos lidos: sem ajuste
- Primeira fase: Chapada -30 ponto(s) (tabela da página: -24 pontos com 1 V e 3 E; punição ou bônus)

### 2019

- tabela publicada x jogos — Primeira fase / -: Sinop tabela [9, 3, 4, 2, 10, 8] jogos [9, 3, 4, 2, 7, 8] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Juara tabela [9, 1, 1, 7, 8, 21] jogos [9, 1, 1, 7, 8, 18] — placar diverge entre RSSSF e ogol em AA Araguaia x Juara (4-2 x 4-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- placar diferente no ogol — AA Araguaia x Juara (2019-03-20): RSSSF 4-2, ogol 4-0; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CEOV Operário 3-0 Mixto: RSSSF 2019-03-20, ogol 2019-03-28; fica a da RSSSF
- rebaixados pela regra escrita na página (os últimos da classificação final): Juara, Operário-MT

### 2020

- sem ocorrências

### 2021

- jogo só no ogol, incluído em Semifinal: Ação 0-2 Cuiabá (2021-05-02)
- jogo só no ogol, incluído em Semifinal: Nova Mutum 0-0 CEOV Operário (2021-05-04)
- jogo só no ogol, incluído em Semifinal: CEOV Operário 1-1 Nova Mutum (2021-05-08)
- jogo só no ogol, incluído em Semifinal: Cuiabá 2-0 Ação (2021-05-09)
- jogo só no ogol, incluído em QUARTERFINALS:: Nova Mutum 2-2 Ação (2021-05-13)
- jogo só no ogol, incluído em Final: CEOV Operário 1-2 Cuiabá (2021-05-16)
- jogo só no ogol, incluído em Final: Cuiabá 1-1 CEOV Operário (2021-05-23)

### 2022

- rebaixados pelo nome escrito no texto da página: Ação, Sorriso FC

### 2023

- jogo só no ogol, incluído em Semifinal: Cuiabá 5-0 Luverdense (2023-04-01)
- jogo só no ogol, incluído em Final: União-MT 0-2 Cuiabá (2023-04-06)
- jogo só no ogol, incluído em Final: Cuiabá 1-0 União-MT (2023-04-08)

### 2024

- jogo só no ogol, incluído em Primeira fase: Cuiabá 1-1 Primavera AC (2024-01-20)
- jogo só no ogol, incluído em Primeira fase: União-MT 2-0 Dom Bosco-MT (2024-01-20)
- jogo só no ogol, incluído em Primeira fase: Luverdense 2-0 CEOV Operário (2024-01-20)
- jogo só no ogol, incluído em Primeira fase: Nova Mutum 0-1 Mixto (2024-01-20)
- jogo só no ogol, incluído em Primeira fase: AA Araguaia 1-0 Academia-MT (2024-01-21)
- jogo só no ogol, incluído em Primeira fase: CEOV Operário 2-2 Cuiabá (2024-01-23)
- jogo só no ogol, incluído em Primeira fase: Academia-MT 1-2 União-MT (2024-01-24)
- jogo só no ogol, incluído em Primeira fase: Dom Bosco-MT 1-1 Nova Mutum (2024-01-24)
- jogo só no ogol, incluído em Primeira fase: Primavera AC 0-0 AA Araguaia (2024-01-24)
- jogo só no ogol, incluído em Primeira fase: Mixto 1-1 Luverdense (2024-01-26)
- jogo só no ogol, incluído em Primeira fase: Cuiabá 5-0 Dom Bosco-MT (2024-01-27)
- jogo só no ogol, incluído em Primeira fase: Academia-MT 0-2 Primavera AC (2024-01-27)
- jogo só no ogol, incluído em Primeira fase: AA Araguaia 0-2 Nova Mutum (2024-01-27)
- jogo só no ogol, incluído em Primeira fase: União-MT 3-0 Luverdense (2024-01-28)
- jogo só no ogol, incluído em Primeira fase: CEOV Operário 2-1 Mixto (2024-01-28)
- jogo só no ogol, incluído em Primeira fase: Dom Bosco-MT 1-0 AA Araguaia (2024-01-30)
- jogo só no ogol, incluído em Primeira fase: Mixto 2-1 Academia-MT (2024-01-31)
- jogo só no ogol, incluído em Primeira fase: Nova Mutum 0-1 União-MT (2024-01-31)
- jogo só no ogol, incluído em Primeira fase: Luverdense 1-2 Cuiabá (2024-02-01)
- jogo só no ogol, incluído em Primeira fase: Primavera AC 0-0 CEOV Operário (2024-02-01)
- jogo só no ogol, incluído em Primeira fase: Dom Bosco-MT 0-2 Academia-MT (2024-02-03)
- jogo só no ogol, incluído em Primeira fase: Luverdense 0-0 AA Araguaia (2024-02-04)
- jogo só no ogol, incluído em Primeira fase: União-MT 2-1 CEOV Operário (2024-02-04)
- jogo só no ogol, incluído em Primeira fase: Nova Mutum 1-0 Primavera AC (2024-02-04)
- jogo só no ogol, incluído em Primeira fase: Mixto 1-2 Cuiabá (2024-02-05)
- jogo só no ogol, incluído em Primeira fase: Cuiabá 1-1 União-MT (2024-02-08)
- jogo só no ogol, incluído em Primeira fase: CEOV Operário 1-0 Dom Bosco-MT (2024-02-10)
- jogo só no ogol, incluído em Primeira fase: Academia-MT 2-1 Nova Mutum (2024-02-10)
- jogo só no ogol, incluído em Primeira fase: Primavera AC 0-3 Luverdense (2024-02-11)
- jogo só no ogol, incluído em Primeira fase: AA Araguaia 1-2 Mixto (2024-02-11)
- jogo só no ogol, incluído em Primeira fase: União-MT 1-0 Primavera AC (2024-02-14)
- jogo só no ogol, incluído em Primeira fase: Cuiabá 3-0 AA Araguaia (2024-02-15)
- jogo só no ogol, incluído em Primeira fase: CEOV Operário 1-2 Nova Mutum (2024-02-15)
- jogo só no ogol, incluído em Primeira fase: Luverdense 3-2 Academia-MT (2024-02-15)
- jogo só no ogol, incluído em Primeira fase: Mixto 1-3 União-MT (2024-02-17)
- jogo só no ogol, incluído em Primeira fase: Nova Mutum 0-1 Luverdense (2024-02-18)
- jogo só no ogol, incluído em Primeira fase: Dom Bosco-MT 1-1 Primavera AC (2024-02-18)
- jogo só no ogol, incluído em Primeira fase: Academia-MT 0-2 Cuiabá (2024-02-18)
- jogo só no ogol, incluído em Primeira fase: AA Araguaia 1-2 CEOV Operário (2024-02-18)
- jogo só no ogol, incluído em Primeira fase: Dom Bosco-MT 2-2 Mixto (2024-02-21)
- jogo só no ogol, incluído em Primeira fase: Cuiabá 2-2 Nova Mutum (2024-02-24)
- jogo só no ogol, incluído em Primeira fase: União-MT 4-1 AA Araguaia (2024-02-24)
- jogo só no ogol, incluído em Primeira fase: CEOV Operário 1-0 Academia-MT (2024-02-24)
- jogo só no ogol, incluído em Primeira fase: Luverdense 4-1 Dom Bosco-MT (2024-02-24)
- jogo só no ogol, incluído em Primeira fase: Primavera AC 1-1 Mixto (2024-02-24)
- jogo só no ogol, incluído em Quartas de final: Nova Mutum 2-2 Luverdense (2024-03-02)
- jogo só no ogol, incluído em Quartas de final: Mixto 2-3 CEOV Operário (2024-03-02)
- jogo só no ogol, incluído em Quartas de final: Luverdense 1-0 Nova Mutum (2024-03-09)
- jogo só no ogol, incluído em Quartas de final: CEOV Operário 2-3 Mixto (2024-03-10)
- jogo só no ogol, incluído em Semifinal: Mixto 0-1 União-MT (2024-03-16)
- jogo só no ogol, incluído em Semifinal: Luverdense 0-1 Cuiabá (2024-03-17)
- jogo só no ogol, incluído em Semifinal: União-MT 2-1 Mixto (2024-03-23)
- jogo só no ogol, incluído em Semifinal: Cuiabá 4-3 Luverdense (2024-03-24)
- jogo só no ogol, incluído em Final: Cuiabá 1-0 União-MT (2024-03-30)
- jogo só no ogol, incluído em Primeira fase / Grupo 3/4: Mixto 0-1 Luverdense (2024-03-30)
- jogo só no ogol, incluído em Primeira fase / Grupo 3/4: Luverdense 1-1 Mixto (2024-04-05)
- jogo só no ogol, incluído em Final: União-MT 0-1 Cuiabá (2024-04-06)
- rebaixados pela regra escrita na página (os últimos da classificação final): AA Araguaia, Dom Bosco-MT

### 2025

- jogo só no ogol, incluído em Primeira fase: Nova Mutum 1-0 Academia-MT (2025-01-11)
- jogo só no ogol, incluído em Primeira fase: União-MT 1-1 Mixto (2025-01-11)
- jogo só no ogol, incluído em Primeira fase: Luverdense 1-1 Primavera AC (2025-01-11)
- jogo só no ogol, incluído em Primeira fase: CEOV Operário 0-0 Cuiabá (2025-01-12)
- jogo só no ogol, incluído em Primeira fase: Mixto 5-0 Nova Mutum (2025-01-15)
- jogo só no ogol, incluído em Primeira fase: Sport Sinop 1-2 Luverdense (2025-01-15)
- jogo só no ogol, incluído em Primeira fase: Academia-MT 1-1 CEOV Operário (2025-01-16)
- jogo só no ogol, incluído em Primeira fase: Primavera AC 3-0 União-MT (2025-01-16)
- jogo só no ogol, incluído em Primeira fase: Cuiabá 1-1 Mixto (2025-01-18)
- jogo só no ogol, incluído em Primeira fase: Luverdense 1-1 Nova Mutum (2025-01-18)
- jogo só no ogol, incluído em Primeira fase: União-MT 1-0 Academia-MT (2025-01-19)
- jogo só no ogol, incluído em Primeira fase: CEOV Operário 4-0 Sport Sinop (2025-01-20)
- jogo só no ogol, incluído em Primeira fase: Nova Mutum 1-0 Sport Sinop (2025-01-25)
- jogo só no ogol, incluído em Primeira fase: Mixto 1-1 CEOV Operário (2025-01-25)
- jogo só no ogol, incluído em Primeira fase: Luverdense 0-3 União-MT (2025-01-26)
- jogo só no ogol, incluído em Primeira fase: Primavera AC 1-1 Cuiabá (2025-01-26)
- jogo só no ogol, incluído em Primeira fase: Academia-MT 0-1 Primavera AC (2025-01-29)
- jogo só no ogol, incluído em Primeira fase: Sport Sinop 0-1 Mixto (2025-01-29)
- jogo só no ogol, incluído em Primeira fase: Cuiabá 3-1 Luverdense (2025-01-30)
- jogo só no ogol, incluído em Primeira fase: União-MT 0-1 CEOV Operário (2025-01-30)
- jogo só no ogol, incluído em Primeira fase: Mixto 4-1 Luverdense (2025-02-01)
- jogo só no ogol, incluído em Primeira fase: Primavera AC 1-1 Sport Sinop (2025-02-02)
- jogo só no ogol, incluído em Primeira fase: Academia-MT 0-1 Cuiabá (2025-02-02)
- jogo só no ogol, incluído em Primeira fase: CEOV Operário 2-1 Nova Mutum (2025-02-04)
- jogo só no ogol, incluído em Primeira fase: Cuiabá 5-0 Nova Mutum (2025-02-08)
- jogo só no ogol, incluído em Primeira fase: Mixto 3-1 Academia-MT (2025-02-08)
- jogo só no ogol, incluído em Primeira fase: Sport Sinop 0-0 União-MT (2025-02-08)
- jogo só no ogol, incluído em Primeira fase: CEOV Operário 1-1 Primavera AC (2025-02-09)
- jogo só no ogol, incluído em Primeira fase: União-MT 2-2 Cuiabá (2025-02-15)
- jogo só no ogol, incluído em Primeira fase: Nova Mutum 1-4 Primavera AC (2025-02-15)
- jogo só no ogol, incluído em Primeira fase: Sport Sinop 2-0 Academia-MT (2025-02-15)
- jogo só no ogol, incluído em Primeira fase: Luverdense 0-1 CEOV Operário (2025-02-16)
- jogo só no ogol, incluído em Primeira fase: Cuiabá 5-0 Sport Sinop (2025-02-22)
- jogo só no ogol, incluído em Primeira fase: Nova Mutum 2-1 União-MT (2025-02-22)
- jogo só no ogol, incluído em Primeira fase: Primavera AC 0-1 Mixto (2025-02-22)
- jogo só no ogol, incluído em Primeira fase: Academia-MT 0-1 Luverdense (2025-02-22)
- jogo só no ogol, incluído em Segunda fase: Nova Mutum 1-0 Primavera AC (2025-03-01)
- jogo só no ogol, incluído em Segunda fase: União-MT 0-1 CEOV Operário (2025-03-02)
- jogo só no ogol, incluído em Segunda fase: Primavera AC 5-1 Nova Mutum (2025-03-05)
- jogo só no ogol, incluído em Segunda fase: CEOV Operário 0-0 União-MT (2025-03-06)
- jogo só no ogol, incluído em Semifinal: CEOV Operário 0-1 Cuiabá (2025-03-08)
- jogo só no ogol, incluído em Semifinal: Primavera AC 1-1 Mixto (2025-03-10)
- jogo só no ogol, incluído em Semifinal: Cuiabá 2-0 CEOV Operário (2025-03-15)
- jogo só no ogol, incluído em Semifinal: Mixto 2-2 Primavera AC (2025-03-15)
- jogo só no ogol, incluído em Final: Primavera AC 1-2 Cuiabá (2025-03-22)
- jogo só no ogol, incluído em Primeira fase / Grupo 3/4: CEOV Operário 0-0 Mixto (2025-03-22)
- jogo só no ogol, incluído em Final: Cuiabá 0-1 Primavera AC (2025-03-29)
- jogo só no ogol, incluído em Primeira fase / Grupo 3/4: Mixto 3-2 CEOV Operário (2025-03-29)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Primavera AC

### 2026

- 2 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- rebaixados pelo nome escrito no texto da página: Operário-MT, Primavera AC

## Identidade dos clubes

- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.
- Nos anos sem jogos no ogol, o clube é casado pelo nome com o das outras temporadas (importar.NOME_CODIGO e NOME_ANO).
- Clube que o ogol não tem entra pela RSSSF, com código "rs-mt1-<nome>". Nunca com o nome exato de outro clube.

## O que não deu para coletar

- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).
- **Autores dos gols:** só entram quando a soma bate com o placar.
- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;
  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.
