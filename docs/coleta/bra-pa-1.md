# Campeonato Paraense (1ª divisão) — coleta de dados

Gerado por `python coleta/bra-pa-1/importar.py`. Pacote em `data/coleta/bra-pa-1/pacote/`. Mesmo código do Alagoano
(`docs/coleta/bra-al-1.md`), com as fontes do Pará.

**Temporadas:** 1908 a 2026, 114 edições (escopo aprovado pelo Guilherme em 02/12/2026). Ficam de fora 1906 (não
oficial), 1907, 1909, 1911, 1912, 1935 e 1946 (não disputados) e 2027 (começa em 2027). Nenhum título dividido. Edições
sem página da RSSSF e sem jogos no ogol entram só com campeão e vice.

**Fontes:** RSSSF Brasil (`tablesfq/pa{ano}.htm`: jogos, fases, datas, autores e tabelas; `pacamp.htm`: campeão e vice
de cada ano); ogol (calendário de cada edição, jogos dos anos 2000, e o código de cada clube); Wikipédia em português
(artigo "Campeonato Paraense de Futebol Masculino": campeão e vice de cada ano, segunda fonte).

**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,
fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória
sem gols (decisão D-15). Autores dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db`
ou nos outros pacotes usa o mesmo nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).

| Ano | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|---|
| 1908 | RSSSF | 5 | 5 (0) | 17 | 0 | 2 / 0 | União Sportiva | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1910 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1913 | RSSSF | 7 | 20 (0) | 73 | 0 | 2 / 0 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1914 | RSSSF | 8 | 25 (0) | 148 | 17 | 0 / 2 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1915 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1916 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1917 | RSSSF | 7 | 29 (0) | 179 | 0 | 1 / 1 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1918 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1919 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1920 | RSSSF | 7 | 9 (0) | 40 | 0 | 0 / 0 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1921 | RSSSF | 7 | 9 (0) | 49 | 0 | 0 / 0 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1922 | RSSSF | 6 | 9 (0) | 54 | 0 | 0 / 0 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1923 | RSSSF | 6 | 19 (0) | 80 | 0 | 2 / 3 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1924 | RSSSF | 4 | 5 (0) | 9 | 4 | 1 / 0 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1925 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1926 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1927 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1928 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1929 | RSSSF | 5 | 7 (0) | 32 | 0 | 0 / 0 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1930 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1931 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1932 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1933 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1934 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1936 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1937 | RSSSF | 5 | 8 (0) | 50 | 0 | 0 / 0 | Tuna Luso | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1938 | RSSSF | 8 | 13 (0) | 75 | 0 | 0 / 0 | Tuna Luso | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1939 | RSSSF | 8 | 10 (0) | 51 | 0 | 0 / 0 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1940 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1941 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1942 | RSSSF | 4 | 12 (0) | 56 | 0 | 2 / 0 | Paysandu | RSSSF (classificação geral publicada) |
| 1943 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1944 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1945 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1947 | RSSSF | 5 | 8 (0) | 37 | 0 | 1 / 0 | Paysandu | RSSSF (classificação geral publicada) |
| 1948 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1949 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1950 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1951 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1952 | RSSSF | 5 | 22 (0) | 100 | 4 | 5 / 0 | Remo | RSSSF (classificação geral publicada) |
| 1953 | RSSSF | 5 | 23 (0) | 108 | 0 | 5 / 0 | Remo | RSSSF (classificação geral publicada) |
| 1954 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1955 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1956 | RSSSF | 6 | 16 (0) | 61 | 0 | 0 / 0 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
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
| 1968 | RSSSF | 6 | 29 (0) | 118 | 0 | 1 / 1 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1969 | RSSSF | 7 | 50 (0) | 162 | 0 | 2 / 0 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1970 | RSSSF | 8 | 42 (0) | 122 | 0 | 0 / 4 | Tuna Luso | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1971 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1972 | RSSSF | 7 | 57 (0) | 113 | 0 | 5 / 3 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1973 | RSSSF | 8 | 44 (0) | 120 | 0 | 3 / 1 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1974 | RSSSF | 9 | 45 (0) | 103 | 0 | 4 / 5 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1975 | RSSSF | 8 | 56 (0) | 173 | 0 | 7 / 2 | Remo | RSSSF (classificação geral publicada) |
| 1976 | RSSSF | 12 | 64 (0) | 179 | 1 | 12 / 0 | Paysandu | RSSSF (classificação geral publicada) |
| 1977 | RSSSF | 14 | 89 (0) | 211 | 0 | 11 / 4 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1978 | RSSSF | 7 | 46 (0) | 142 | 0 | 2 / 3 | Remo | RSSSF (classificação geral publicada) |
| 1979 | RSSSF | 6 | 65 (0) | 220 | 3 | 5 / 6 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1980 | RSSSF | 7 | 71 (0) | 183 | 2 | 9 / 0 | Paysandu | RSSSF (classificação geral publicada) |
| 1981 | RSSSF | 7 | 69 (0) | 176 | 0 | 5 / 4 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1982 | RSSSF | 7 | 82 (0) | 205 | 0 | 6 / 3 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1983 | RSSSF | 8 | 87 (0) | 221 | 1 | 8 / 2 | Tuna Luso | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1984 | RSSSF | 8 | 78 (0) | 195 | 0 | 2 / 2 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1985 | RSSSF | 8 | 71 (0) | 203 | 0 | 8 / 0 | Paysandu | RSSSF (classificação geral publicada) |
| 1986 | RSSSF | 7 | 49 (0) | 104 | 0 | 1 / 4 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1987 | RSSSF | 10 | 119 (0) | 322 | 0 | 8 / 0 | Paysandu | RSSSF (classificação geral publicada) |
| 1988 | RSSSF | 9 | 86 (0) | 203 | 2 | 1 / 4 | Tuna Luso | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1989 | RSSSF | 11 | 114 (0) | 306 | 0 | 0 / 5 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1990 | RSSSF | 10 | 78 (0) | 196 | 0 | 7 / 0 | Remo | RSSSF (classificação geral publicada) |
| 1991 | RSSSF | 9 | 84 (0) | 210 | 0 | 4 / 5 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1992 | RSSSF | 10 | 36 (0) | 81 | 0 | 0 / 0 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1993 | RSSSF | 11 | 72 (0) | 196 | 1 | 12 / 5 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1994 | RSSSF | 8 | 28 (0) | 62 | 0 | 0 / 0 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1995 | RSSSF | 8 | 55 (0) | 151 | 0 | 2 / 0 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1996 | RSSSF | 9 | 84 (0) | 250 | 0 | 1 / 4 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1997 | RSSSF | 9 | 92 (0) | 239 | 0 | 1 / 4 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1998 | RSSSF | 10 | 67 (0) | 160 | 0 | 3 / 6 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1999 | RSSSF | 12 | 99 (0) | 265 | 227 | 8 / 4 | Remo | RSSSF (classificação geral publicada) |
| 2000 | RSSSF | 12 | 98 (0) | 249 | 0 | 0 / 0 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2001 | RSSSF + ogol | 14 | 120 (120) | 363 | 0 | 2 / 2 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2002 | RSSSF + ogol | 14 | 107 (107) | 289 | 0 | 2 / 0 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2003 | RSSSF + ogol | 14 | 81 (81) | 259 | 197 | 6 / 2 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2004 | RSSSF + ogol | 14 | 102 (102) | 305 | 267 | 3 / 1 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2005 | RSSSF + ogol | 14 | 103 (103) | 297 | 191 | 1 / 6 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2006 | RSSSF + ogol | 14 | 106 (105) | 325 | 208 | 0 / 5 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2007 | RSSSF + ogol | 14 | 145 (143) | 371 | 172 | 1 / 3 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2008 | RSSSF + ogol | 13 | 134 (134) | 418 | 0 | 2 / 5 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2009 | RSSSF + ogol | 14 | 111 (111) | 356 | 190 | 1 / 2 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2010 | RSSSF | 14 | 111 (0) | 342 | 296 | 2 / 2 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2011 | RSSSF + ogol | 14 | 98 (98) | 325 | 63 | 2 / 2 | Independente Tucuruí | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2012 | RSSSF + ogol | 14 | 99 (98) | 273 | 0 | 4 / 3 | Cametá | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2013 | RSSSF + ogol | 12 | 85 (85) | 260 | 28 | 1 / 3 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2014 | RSSSF + ogol | 14 | 98 (98) | 273 | 273 | 1 / 2 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2015 | RSSSF + ogol | 16 | 75 (75) | 193 | 193 | 3 / 5 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2016 | RSSSF + ogol | 10 | 52 (52) | 134 | 72 | 2 / 2 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2017 | RSSSF + ogol | 10 | 58 (58) | 140 | 140 | 6 / 0 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2018 | RSSSF + ogol | 10 | 58 (58) | 146 | 140 | 5 / 1 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2019 | RSSSF + ogol | 10 | 57 (57) | 128 | 128 | 5 / 0 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2020 | RSSSF + ogol | 10 | 56 (56) | 153 | 153 | 4 / 0 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2021 | RSSSF + ogol | 12 | 63 (63) | 161 | 109 | 4 / 0 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2022 | RSSSF + ogol | 12 | 64 (64) | 155 | 139 | 11 / 0 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2023 | RSSSF + ogol | 12 | 64 (64) | 171 | 165 | 11 / 0 | Águia | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2024 | RSSSF + ogol | 12 | 62 (62) | 134 | 131 | 10 / 0 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2025 | ogol | 12 | 56 (56) | 138 | 0 | 0 / 0 | Remo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2026 | RSSSF + ogol | 12 | 44 (44) | 94 | 64 | 3 / 0 | Paysandu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |

## Conferência e correções, ano a ano

### 1908

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Belém FBC
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pará Club
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sporting
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União Sportiva
- Belém FBC — clube que o ogol não tem; entra só pela RSSSF
- Pará Club — clube que o ogol não tem; entra só pela RSSSF
- Sporting — clube que o ogol não tem; entra só pela RSSSF
- União Sportiva — clube que o ogol não tem; entra só pela RSSSF

### 1910

- sem ocorrências

### 1913

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Belém Sport
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guarany
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Norte Club
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Panther
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União Sportiva
- Belém Sport — clube que o ogol não tem; entra só pela RSSSF
- Guarany — clube que o ogol não tem; entra só pela RSSSF
- Internacional — clube que o ogol não tem; entra só pela RSSSF
- Norte Club — clube que o ogol não tem; entra só pela RSSSF
- Panther — clube que o ogol não tem; entra só pela RSSSF
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- União Sportiva — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União Sportiva)

### 1914

- tabela publicada x jogos — Primeira fase / -: União Sportiva tabela [6, 3, 2, 1, 16, 13] jogos [5, 2, 2, 1, 16, 13] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / -: Ypiranga-PA tabela [6, 0, 1, 5, 6, 37] jogos [5, 0, 1, 4, 6, 37] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / -: União Sportiva tabela [6, 3, 2, 1, 16, 13] jogos [5, 2, 2, 1, 16, 13] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / -: Ypiranga-PA tabela [6, 0, 1, 5, 6, 37] jogos [5, 0, 1, 4, 6, 37] — a tabela conta 6 jogos e as fontes trazem 5
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Aliança
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guarany
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Panther
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União Sportiva
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ypiranga
- Aliança — clube que o ogol não tem; entra só pela RSSSF
- Brasil — clube que o ogol não tem; entra só pela RSSSF
- Guarany — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guarany-PA)
- Panther — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Panther)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- União Sportiva — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União Sportiva)
- Ypiranga — clube que o ogol não tem; entra só pela RSSSF

### 1915

- sem ocorrências

### 1916

- sem ocorrências

### 1917

- tabela publicada x jogos — Fase única / -: Panther tabela [10, 3, 1, 6, 28, 27] jogos [5, 2, 0, 3, 15, 8] — a tabela conta 10 jogos e as fontes trazem 5
- jogo anulado ou cancelado fica de fora: Panther FBC 3-4 União Sportiva (1917-08-12) [cancelled]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Fênix
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Nacional Club
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Panther
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União Sportiva
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil-PA)
- Fênix — clube que o ogol não tem; entra só pela RSSSF
- Nacional Club — clube que o ogol não tem; entra só pela RSSSF
- Panther — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Panther)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- União Sportiva — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União Sportiva)

### 1918

- sem ocorrências

### 1919

- sem ocorrências

### 1920

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Nacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Recreativa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União Sportiva
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil-PA)
- Nacional — clube que o ogol não tem; entra só pela RSSSF
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Recreativa — clube que o ogol não tem; entra só pela RSSSF
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)
- União Sportiva — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União Sportiva)
- vice pela Wikipédia: Remo (Futebol Nacional (Remo) e Wikipédia (Clube do Remo); o 2º da tabela é o União Sportiva)

### 1921

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guarany
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Luso Brasileiro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Panther
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União Sportiva
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil-PA)
- Guarany — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guarany-PA)
- Luso Brasileiro — clube que o ogol não tem; entra só pela RSSSF
- Panther — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Panther)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- União Sportiva — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União Sportiva)

### 1922

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guarany
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Panther
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União Sportiva
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil-PA)
- Guarany — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guarany-PA)
- Panther — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Panther)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- União Sportiva — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União Sportiva)

### 1923

- tabela publicada x jogos — Primeira fase / -: União Sportiva tabela [4, 3, 1, 0, 12, 5] jogos [5, 3, 1, 1, 13, 7] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / -: Paysandu tabela [4, 3, 0, 1, 13, 2] jogos [5, 4, 0, 1, 14, 2] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / -: Brasil-PA tabela [4, 2, 0, 2, 9, 5] jogos [5, 2, 0, 3, 9, 7] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / -: Panther tabela [4, 0, 2, 2, 6, 17] jogos [5, 0, 2, 3, 6, 31] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / -: Guarany-PA tabela [4, 0, 1, 3, 3, 14] jogos [5, 0, 1, 4, 3, 19] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / -: União Sportiva tabela [4, 3, 1, 0, 12, 5] jogos [5, 3, 1, 1, 13, 7] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / -: Paysandu tabela [4, 3, 0, 1, 13, 2] jogos [5, 4, 0, 1, 14, 2] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / -: Brasil-PA tabela [4, 2, 0, 2, 9, 5] jogos [5, 2, 0, 3, 9, 7] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / -: Panther tabela [4, 0, 2, 2, 6, 17] jogos [5, 0, 2, 3, 6, 31] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / -: Guarany-PA tabela [4, 0, 1, 3, 3, 14] jogos [5, 0, 1, 4, 3, 19] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase final / -: Paysandu tabela [7, 5, 1, 1, 19, 6] jogos [8, 6, 1, 1, 20, 6] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: União Sportiva tabela [7, 4, 1, 2, 16, 9] jogos [8, 4, 1, 3, 17, 11] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Brasil-PA tabela [6, 2, 1, 3, 11, 9] jogos [7, 2, 1, 4, 11, 11] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase final / -: Panther tabela [4, 0, 2, 2, 6, 17] jogos [5, 0, 2, 3, 6, 31] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase final / -: Guarany-PA tabela [4, 0, 1, 3, 3, 14] jogos [5, 0, 1, 4, 3, 19] — a tabela conta 4 jogos e as fontes trazem 5
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guarany
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Panther
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União Sportiva
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil-PA)
- Guarany — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guarany-PA)
- Panther — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Panther)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- União Sportiva — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União Sportiva)

### 1924

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guarany
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União Sportiva
- Guarany — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guarany-PA)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- União Sportiva — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União Sportiva)

### 1925

- sem ocorrências

### 1926

- sem ocorrências

### 1927

- sem ocorrências

### 1928

- sem ocorrências

### 1929

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Júlio César
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Luso Brasileiro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União Sportiva
- Júlio César — clube que o ogol não tem; entra só pela RSSSF
- Luso Brasileiro — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Luso Brasileiro)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- União Sportiva — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União Sportiva)

### 1930

- sem ocorrências

### 1931

- sem ocorrências

### 1932

- sem ocorrências

### 1933

- sem ocorrências

### 1934

- sem ocorrências

### 1936

- sem ocorrências

### 1937

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Júlio César
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Nacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União Sportiva
- Júlio César — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Júlio César)
- Nacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Nacional-PA)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)
- União Sportiva — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União Sportiva)

### 1938

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Júlio César
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Marco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Nacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Transviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União Sportiva
- Júlio César — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Júlio César)
- Marco — clube que o ogol não tem; entra só pela RSSSF
- Nacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Nacional-PA)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Transviário — clube que o ogol não tem; entra só pela RSSSF
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)
- União Sportiva — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União Sportiva)
- vice pela Wikipédia: Nacional-PA (Futebol Nacional (Nacional) e Wikipédia (Nacional); o 2º da tabela é o Paysandu)

### 1939

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Júlio César
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Marco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Nacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Transviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União Sportiva
- Júlio César — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Júlio César)
- Marco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Marco)
- Nacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Nacional-PA)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Transviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Transviário)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)
- União Sportiva — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (União Sportiva)

### 1940

- sem ocorrências

### 1941

- sem ocorrências

### 1942

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Transviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Transviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Transviário)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1943

- sem ocorrências

### 1944

- sem ocorrências

### 1945

- sem ocorrências

### 1947

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Júlio César
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Transviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Júlio César — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Júlio César)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Transviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Transviário)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1948

- sem ocorrências

### 1949

- sem ocorrências

### 1950

- sem ocorrências

### 1951

- sem ocorrências

### 1952

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Auto Club
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Combatentes
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Auto Club — clube que o ogol não tem; entra só pela RSSSF
- Combatentes — clube que o ogol não tem; entra só pela RSSSF
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1953

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Auto Club
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Combatentes
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Auto Club — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Auto Club)
- Combatentes — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Combatentes)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1954

- sem ocorrências

### 1955

- sem ocorrências

### 1956

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Armazenador
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Combatentes
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pinheirense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Armazenador — clube que o ogol não tem; entra só pela RSSSF
- Combatentes — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Combatentes)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Pinheirense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pinheirense)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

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

- tabela publicada x jogos — 1º Turno / -: Sport Belém tabela [5, 1, 1, 3, 3, 9] jogos [4, 1, 1, 2, 3, 9] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — 1º Turno / -: Sacramenta tabela [5, 1, 0, 4, 2, 21] jogos [4, 0, 0, 4, 2, 21] — a tabela conta 5 jogos e as fontes trazem 4
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Combatentes
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sacramenta
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Combatentes — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Combatentes)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Sacramenta — clube que o ogol não tem; entra só pela RSSSF
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1969

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Combatentes
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Júlio César
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sacramenta
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Combatentes — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Combatentes)
- Júlio César — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Júlio César)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Sacramenta — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sacramenta)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1970

- tabela publicada x jogos — Primeira fase / -: Júlio César tabela [7, 3, 1, 3, 7, 9] jogos [6, 2, 1, 3, 7, 9] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / -: Sport Belém tabela [7, 2, 1, 4, 12, 10] jogos [5, 2, 0, 3, 12, 10] — a tabela conta 7 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / -: Combatentes tabela [7, 0, 4, 3, 4, 12] jogos [6, 0, 3, 3, 4, 12] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / -: Júlio César tabela [7, 3, 1, 3, 7, 9] jogos [6, 2, 1, 3, 7, 9] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / -: Sport Belém tabela [7, 2, 1, 4, 12, 10] jogos [5, 2, 0, 3, 12, 10] — a tabela conta 7 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / -: Combatentes tabela [7, 0, 4, 3, 4, 12] jogos [6, 0, 3, 3, 4, 12] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: Sport Belém tabela [5, 3, 1, 1, 4, 4] jogos [4, 2, 1, 1, 4, 4] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — Segunda fase / -: Sporting-PA tabela [5, 1, 1, 3, 5, 3] jogos [4, 1, 1, 2, 5, 3] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — Segunda fase / -: Sport Belém tabela [5, 3, 1, 1, 4, 4] jogos [4, 2, 1, 1, 4, 4] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — Segunda fase / -: Sporting-PA tabela [5, 1, 1, 3, 5, 3] jogos [4, 1, 1, 2, 5, 3] — a tabela conta 5 jogos e as fontes trazem 4
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Combatentes
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Júlio César
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sacramenta
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sporting
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Combatentes — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Combatentes)
- Júlio César — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Júlio César)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Sacramenta — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sacramenta)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Sporting — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sporting-PA)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1971

- sem ocorrências

### 1972

- tabela publicada x jogos — Segunda fase / -: Remo tabela [6, 5, 1, 0, 9, 1] jogos [8, 5, 1, 2, 9, 4] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — Segunda fase / -: Tuna Luso tabela [6, 5, 1, 0, 8, 1] jogos [7, 6, 1, 0, 10, 1] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [6, 4, 0, 2, 11, 4] jogos [7, 5, 0, 2, 12, 4] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Segunda fase / -: Remo tabela [6, 5, 1, 0, 9, 1] jogos [8, 5, 1, 2, 9, 4] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — Segunda fase / -: Tuna Luso tabela [6, 5, 1, 0, 8, 1] jogos [7, 6, 1, 0, 10, 1] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [6, 4, 0, 2, 11, 4] jogos [7, 5, 0, 2, 12, 4] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Desempate / -: Remo tabela [12, 11, 1, 0, 28, 4] jogos [14, 11, 1, 2, 28, 7] — a tabela conta 12 jogos e as fontes trazem 14
- tabela publicada x jogos — Desempate / -: Tuna Luso tabela [12, 6, 4, 2, 10, 3] jogos [13, 7, 4, 2, 12, 3] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Desempate / -: Paysandu tabela [12, 7, 1, 4, 18, 10] jogos [13, 8, 1, 4, 19, 10] — a tabela conta 12 jogos e as fontes trazem 13
- jogo anulado ou cancelado fica de fora: Júlio César 2-1 Tuna Luso (1972-06-04) [cancelled]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Combatentes
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Júlio César
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sporting
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Combatentes — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Combatentes)
- Júlio César — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Júlio César)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Sporting — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sporting-PA)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1973

- tabela publicada x jogos — Primeira fase / -: Júlio César tabela [7, 2, 0, 5, 5, 15] jogos [8, 2, 0, 6, 6, 18] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / -: Sporting-PA tabela [7, 1, 2, 4, 5, 11] jogos [8, 2, 2, 4, 8, 12] — a tabela conta 7 jogos e as fontes trazem 8
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Combatentes
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Júlio César
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Liberato de Castro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sporting
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Combatentes — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Combatentes)
- Júlio César — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Júlio César)
- Liberato de Castro — clube que o ogol não tem; entra só pela RSSSF
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Sporting — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sporting-PA)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1974

- tabela publicada x jogos — 1º Turno / Grupo "B": Sport Belém tabela [3, 1, 1, 1, 1, 1] jogos [4, 2, 1, 1, 2, 1] — a tabela conta 3 jogos e as fontes trazem 4
- tabela publicada x jogos — 1º Turno / Grupo "B": Sporting-PA tabela [3, 0, 3, 0, 1, 1] jogos [4, 0, 3, 1, 1, 2] — a tabela conta 3 jogos e as fontes trazem 4
- tabela publicada x jogos — Fase final / -: Paysandu tabela [3, 2, 1, 0, 2, 0] jogos [8, 4, 3, 1, 5, 3] — a tabela conta 3 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Remo tabela [3, 1, 2, 0, 2, 0] jogos [8, 5, 3, 0, 10, 0] — a tabela conta 3 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [3, 1, 1, 1, 3, 3] jogos [8, 2, 2, 4, 5, 7] — a tabela conta 3 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Remo tabela [3, 2, 1, 0, 5, 0] jogos [8, 5, 3, 0, 10, 0] — a tabela conta 3 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Paysandu tabela [3, 2, 1, 0, 3, 1] jogos [8, 4, 3, 1, 5, 3] — a tabela conta 3 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [3, 1, 0, 2, 2, 3] jogos [8, 2, 2, 4, 5, 7] — a tabela conta 3 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Remo tabela [2, 2, 0, 0, 3, 0] jogos [8, 5, 3, 0, 10, 0] — a tabela conta 2 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [2, 0, 1, 1, 0, 1] jogos [8, 2, 2, 4, 5, 7] — a tabela conta 2 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Paysandu tabela [2, 0, 1, 1, 0, 2] jogos [8, 4, 3, 1, 5, 3] — a tabela conta 2 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Remo tabela [18, 12, 5, 1, 35, 4] jogos [18, 12, 6, 0, 37, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [18, 9, 3, 6, 26, 17] jogos [18, 8, 4, 6, 28, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Sporting-PA tabela [11, 0, 5, 6, 5, 14] jogos [12, 0, 5, 7, 5, 15] — a tabela conta 11 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase final / -: Sport Belém tabela [8, 1, 2, 5, 4, 9] jogos [9, 2, 2, 5, 5, 9] — a tabela conta 8 jogos e as fontes trazem 9
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Júlio César
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Liberato de Castro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sacramenta
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sporting
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Júlio César — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Júlio César)
- Liberato de Castro — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Liberato de Castro)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Sacramenta — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sacramenta)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Sporting — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sporting-PA)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1975

- tabela publicada x jogos — Fase final / -: Remo tabela [3, 2, 1, 0, 6, 1] jogos [6, 4, 2, 0, 12, 1] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Paysandu tabela [3, 2, 0, 1, 5, 2] jogos [6, 3, 2, 1, 9, 4] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [3, 1, 1, 1, 4, 3] jogos [6, 1, 2, 3, 6, 8] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Castanhal tabela [3, 0, 0, 3, 0, 9] jogos [6, 0, 2, 4, 4, 18] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Remo tabela [3, 2, 1, 0, 6, 0] jogos [6, 4, 2, 0, 12, 1] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Paysandu tabela [3, 1, 2, 0, 4, 2] jogos [6, 3, 2, 1, 9, 4] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Castanhal tabela [3, 0, 2, 1, 4, 9] jogos [6, 0, 2, 4, 4, 18] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [3, 0, 1, 2, 2, 5] jogos [6, 1, 2, 3, 6, 8] — a tabela conta 3 jogos e as fontes trazem 6
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Castanhal
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Liberato de Castro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sporting
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Castanhal — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Castanhal)
- Liberato de Castro — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Liberato de Castro)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Sporting — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sporting-PA)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1976

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atlético Marabá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Castanhal
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Júlio César
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Liberato de Castro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sacramenta
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santarém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sporting
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Atlético Marabá — clube que o ogol não tem; entra só pela RSSSF
- Castanhal — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Castanhal)
- Júlio César — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Júlio César)
- Liberato de Castro — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Liberato de Castro)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Sacramenta — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sacramenta)
- Santarém — clube que o ogol não tem; entra só pela RSSSF
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Sporting — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sporting-PA)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1977

- tabela publicada x jogos — Primeira fase / -: Remo tabela [2, 1, 1, 0, 4, 1] jogos [3, 2, 1, 0, 5, 1] — a tabela conta 2 jogos e as fontes trazem 3
- tabela publicada x jogos — Primeira fase / -: Comercial-PA tabela [2, 1, 1, 0, 4, 2] jogos [3, 1, 1, 1, 4, 3] — a tabela conta 2 jogos e as fontes trazem 3
- tabela publicada x jogos — Segunda fase / -: Tuna Luso tabela [2, 0, 1, 1, 2, 3] jogos [2, 0, 1, 1, 0, 1] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Terceira fase / -: Tuna Luso tabela [3, 1, 2, 0, 1, 0] jogos [21, 8, 7, 6, 18, 8] — a tabela conta 3 jogos e as fontes trazem 21
- tabela publicada x jogos — Terceira fase / -: Paysandu tabela [3, 1, 1, 1, 2, 2] jogos [20, 11, 4, 5, 36, 16] — a tabela conta 3 jogos e as fontes trazem 20
- tabela publicada x jogos — Terceira fase / -: Remo tabela [3, 1, 1, 1, 1, 1] jogos [23, 17, 5, 1, 52, 11] — a tabela conta 3 jogos e as fontes trazem 23
- tabela publicada x jogos — Terceira fase / -: Comercial-PA tabela [3, 0, 2, 1, 1, 2] jogos [21, 9, 5, 7, 30, 22] — a tabela conta 3 jogos e as fontes trazem 21
- tabela publicada x jogos — Combined Table - All stages / -: Remo tabela [16, 11, 4, 1, 39, 6] jogos [17, 12, 4, 1, 40, 6] — a tabela conta 16 jogos e as fontes trazem 17
- tabela publicada x jogos — Combined Table - All stages / -: Comercial-PA tabela [14, 8, 4, 2, 25, 10] jogos [15, 8, 4, 3, 25, 11] — a tabela conta 14 jogos e as fontes trazem 15
- tabela publicada x jogos — Combined Table - All stages / -: Tuna Luso tabela [15, 7, 6, 2, 18, 5] jogos [15, 7, 6, 2, 16, 3] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Abaetetubense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Altamira
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Castanhal
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Comercial
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Júlio César
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Liberato de Castro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sacramenta
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santarém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Abaetetubense — clube que o ogol não tem; entra só pela RSSSF
- Altamira — clube que o ogol não tem; entra só pela RSSSF
- Castanhal — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Castanhal)
- Comercial — clube que o ogol não tem; entra só pela RSSSF
- Internacional — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Internacional-PA)
- Júlio César — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Júlio César)
- Liberato de Castro — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Liberato de Castro)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Sacramenta — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sacramenta)
- Santarém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santarém)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1978

- tabela publicada x jogos — Primeira fase / -: Tuna Luso tabela [6, 4, 2, 0, 13, 3] jogos [7, 4, 2, 1, 14, 5] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Primeira fase / -: Paysandu tabela [6, 4, 2, 0, 12, 2] jogos [7, 5, 2, 0, 14, 3] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Segunda fase / -: Remo tabela [6, 5, 1, 0, 23, 3] jogos [7, 6, 1, 0, 24, 3] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Segunda fase / -: Tuna Luso tabela [6, 5, 1, 0, 13, 2] jogos [7, 5, 1, 1, 13, 3] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Segunda fase / -: Remo tabela [6, 5, 1, 0, 23, 3] jogos [7, 6, 1, 0, 24, 3] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Segunda fase / -: Tuna Luso tabela [6, 5, 1, 0, 13, 2] jogos [7, 5, 1, 1, 13, 3] — a tabela conta 6 jogos e as fontes trazem 7
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Abaetetubense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Liberato de Castro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Abaetetubense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Abaetetubense)
- Liberato de Castro — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Liberato de Castro)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1979

- tabela publicada x jogos — Terceira fase / -: Remo tabela [5, 4, 0, 1, 17, 3] jogos [6, 4, 0, 2, 18, 5] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Terceira fase / -: Paysandu tabela [5, 4, 0, 1, 17, 5] jogos [6, 5, 0, 1, 19, 6] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Terceira fase / -: Remo tabela [5, 4, 0, 1, 17, 3] jogos [6, 4, 0, 2, 18, 5] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Terceira fase / -: Paysandu tabela [5, 4, 0, 1, 17, 5] jogos [6, 5, 0, 1, 19, 6] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Quarta fase / -: Paysandu tabela [5, 5, 0, 0, 20, 2] jogos [4, 4, 0, 0, 17, 2] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — Quarta fase / -: Tuna Luso tabela [5, 3, 0, 2, 11, 8] jogos [4, 2, 0, 2, 6, 8] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — Quarta fase / -: Sport Belém tabela [5, 0, 2, 3, 2, 11] jogos [4, 0, 2, 2, 2, 8] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — Quarta fase / -: Liberato de Castro tabela [5, 0, 1, 4, 1, 14] jogos [4, 0, 1, 3, 1, 9] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — Quarta fase / -: Paysandu tabela [5, 5, 0, 0, 20, 2] jogos [4, 4, 0, 0, 17, 2] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — Quarta fase / -: Tuna Luso tabela [5, 3, 0, 2, 11, 8] jogos [4, 2, 0, 2, 6, 8] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — Quarta fase / -: Sport Belém tabela [5, 0, 2, 3, 2, 11] jogos [4, 0, 2, 2, 2, 8] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — Quarta fase / -: Liberato de Castro tabela [5, 0, 1, 4, 1, 14] jogos [4, 0, 1, 3, 1, 9] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — Quarta fase / -: Paysandu tabela [21, 16, 3, 2, 61, 14] jogos [20, 15, 3, 2, 58, 14] — a tabela conta 21 jogos e as fontes trazem 20
- tabela publicada x jogos — Quarta fase / -: Tuna Luso tabela [20, 12, 3, 5, 47, 25] jogos [19, 11, 3, 5, 42, 25] — a tabela conta 20 jogos e as fontes trazem 19
- tabela publicada x jogos — Quarta fase / -: Sport Belém tabela [20, 5, 4, 11, 21, 43] jogos [19, 5, 4, 10, 21, 40] — a tabela conta 20 jogos e as fontes trazem 19
- tabela publicada x jogos — Quarta fase / -: Liberato de Castro tabela [20, 1, 2, 17, 12, 69] jogos [19, 1, 2, 16, 12, 64] — a tabela conta 20 jogos e as fontes trazem 19
- tabela publicada x jogos — Fase final / -: Paysandu tabela [24, 18, 3, 3, 65, 16] jogos [23, 17, 3, 3, 62, 16] — a tabela conta 24 jogos e as fontes trazem 23
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [23, 12, 4, 7, 48, 28] jogos [22, 11, 4, 7, 43, 28] — a tabela conta 23 jogos e as fontes trazem 22
- tabela publicada x jogos — Fase final / -: Sport Belém tabela [23, 5, 5, 13, 22, 48] jogos [22, 5, 5, 12, 22, 45] — a tabela conta 23 jogos e as fontes trazem 22
- tabela publicada x jogos — Fase final / -: Liberato de Castro tabela [20, 1, 2, 17, 12, 69] jogos [19, 1, 2, 16, 12, 64] — a tabela conta 20 jogos e as fontes trazem 19
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Liberato de Castro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Liberato de Castro — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Liberato de Castro)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1980

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Izabelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Liberato de Castro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Izabelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Izabelense)
- Liberato de Castro — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Liberato de Castro)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1981

- tabela publicada x jogos — Terceira fase / -: Tuna Luso tabela [5, 2, 1, 2, 6, 6] jogos [6, 3, 1, 2, 6, 6] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Terceira fase / -: Izabelense tabela [5, 1, 2, 2, 10, 8] jogos [6, 2, 2, 2, 10, 8] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Terceira fase / -: Pinheirense tabela [4, 2, 0, 2, 4, 8] jogos [6, 2, 0, 4, 4, 8] — a tabela conta 4 jogos e as fontes trazem 6
- tabela publicada x jogos — Terceira fase / -: Tuna Luso tabela [5, 2, 1, 2, 6, 6] jogos [6, 3, 1, 2, 6, 6] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Terceira fase / -: Izabelense tabela [5, 1, 2, 2, 10, 8] jogos [6, 2, 2, 2, 10, 8] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Terceira fase / -: Pinheirense tabela [4, 2, 0, 2, 4, 8] jogos [6, 2, 0, 4, 4, 8] — a tabela conta 4 jogos e as fontes trazem 6
- tabela publicada x jogos — Terceira fase / -: Tuna Luso tabela [17, 9, 3, 5, 21, 17] jogos [18, 10, 3, 5, 21, 17] — a tabela conta 17 jogos e as fontes trazem 18
- tabela publicada x jogos — Terceira fase / -: Izabelense tabela [17, 5, 6, 6, 30, 24] jogos [18, 6, 6, 6, 30, 24] — a tabela conta 17 jogos e as fontes trazem 18
- tabela publicada x jogos — Terceira fase / -: Pinheirense tabela [16, 6, 2, 8, 15, 22] jogos [18, 6, 2, 10, 15, 22] — a tabela conta 16 jogos e as fontes trazem 18
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [20, 9, 5, 6, 22, 19] jogos [21, 10, 5, 6, 22, 19] — a tabela conta 20 jogos e as fontes trazem 21
- tabela publicada x jogos — Fase final / -: Izabelense tabela [20, 6, 7, 7, 33, 28] jogos [21, 7, 7, 7, 33, 28] — a tabela conta 20 jogos e as fontes trazem 21
- tabela publicada x jogos — Fase final / -: Pinheirense tabela [16, 6, 2, 8, 15, 22] jogos [18, 6, 2, 10, 15, 22] — a tabela conta 16 jogos e as fontes trazem 18
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Izabelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pinheirense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Izabelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Izabelense)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Pinheirense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pinheirense)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)
- vice pela Wikipédia: Remo (Futebol Nacional (Remo) e Wikipédia (Clube do Remo); o 2º da tabela é o Izabelense)

### 1982

- tabela publicada x jogos — Fase final / -: Paysandu tabela [3, 2, 1, 0, 6, 1] jogos [9, 5, 4, 0, 16, 5] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: Remo tabela [3, 1, 0, 2, 4, 5] jogos [8, 4, 2, 2, 10, 7] — a tabela conta 3 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [3, 0, 1, 2, 3, 6] jogos [9, 0, 1, 8, 4, 16] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: Remo tabela [3, 2, 1, 0, 3, 1] jogos [8, 4, 2, 2, 10, 7] — a tabela conta 3 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Paysandu tabela [3, 1, 2, 0, 5, 2] jogos [9, 5, 4, 0, 16, 5] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: Izabelense tabela [3, 1, 1, 1, 1, 0] jogos [5, 2, 1, 2, 3, 4] — a tabela conta 3 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [3, 0, 0, 3, 1, 7] jogos [9, 0, 1, 8, 4, 16] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: Paysandu tabela [3, 2, 1, 0, 5, 2] jogos [9, 5, 4, 0, 16, 5] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: Remo tabela [3, 2, 1, 0, 3, 1] jogos [8, 4, 2, 2, 10, 7] — a tabela conta 3 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Izabelense tabela [3, 1, 0, 2, 2, 4] jogos [5, 2, 1, 2, 3, 4] — a tabela conta 3 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [3, 0, 0, 3, 0, 3] jogos [9, 0, 1, 8, 4, 16] — a tabela conta 3 jogos e as fontes trazem 9
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Izabelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pinheirense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Izabelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Izabelense)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Pinheirense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pinheirense)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1983

- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [4, 4, 0, 0, 8, 0] jogos [6, 5, 0, 1, 10, 2] — a tabela conta 4 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Remo tabela [4, 3, 0, 1, 6, 2] jogos [6, 4, 0, 2, 8, 5] — a tabela conta 4 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Paysandu tabela [4, 2, 0, 2, 6, 5] jogos [4, 2, 0, 2, 7, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [4, 4, 0, 0, 8, 0] jogos [6, 5, 0, 1, 10, 2] — a tabela conta 4 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Remo tabela [4, 3, 0, 1, 6, 2] jogos [6, 4, 0, 2, 8, 5] — a tabela conta 4 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Paysandu tabela [4, 2, 0, 2, 6, 5] jogos [4, 2, 0, 2, 7, 5] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Izabelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pinheirense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Rosa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Izabelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Izabelense)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Pinheirense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pinheirense)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Santa Rosa — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santa Rosa)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1984

- tabela publicada x jogos — 1º Turno / -: Tuna Luso tabela [7, 7, 0, 0, 21, 5] jogos [7, 7, 0, 0, 19, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Remo tabela [7, 4, 1, 2, 8, 5] jogos [7, 3, 2, 2, 8, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Izabelense tabela [7, 2, 2, 3, 6, 5] jogos [7, 2, 3, 2, 6, 5] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Izabelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pinheirense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Rosa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Izabelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Izabelense)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Pinheirense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pinheirense)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Santa Rosa — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santa Rosa)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1985

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Izabelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pinheirense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Rosa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Izabelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Izabelense)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Pinheirense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pinheirense)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Santa Rosa — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santa Rosa)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1986

- tabela publicada x jogos — Primeira fase / -: Remo tabela [6, 5, 0, 1, 13, 5] jogos [7, 5, 1, 1, 13, 5] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Primeira fase / -: Tuna Luso tabela [6, 4, 2, 0, 10, 4] jogos [7, 4, 3, 0, 11, 5] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Primeira fase / -: Remo tabela [6, 5, 0, 1, 13, 5] jogos [6, 5, 0, 1, 12, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Izabelense tabela [6, 3, 0, 3, 5, 6] jogos [7, 3, 0, 4, 7, 9] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Segunda fase / -: Santa Rosa tabela [6, 2, 1, 3, 7, 8] jogos [5, 2, 1, 2, 5, 5] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Segunda fase / -: Izabelense tabela [6, 3, 0, 3, 5, 6] jogos [7, 3, 0, 4, 7, 9] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Segunda fase / -: Santa Rosa tabela [6, 2, 1, 3, 7, 8] jogos [5, 2, 1, 2, 5, 5] — a tabela conta 6 jogos e as fontes trazem 5
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Izabelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Rosa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Izabelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Izabelense)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Santa Rosa — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santa Rosa)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1987

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Izabelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pinheirense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Rosa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Yamada
- Izabelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Izabelense)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Pinheirense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pinheirense)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Santa Rosa — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santa Rosa)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)
- Yamada — clube que o ogol não tem; entra só pela RSSSF

### 1988

- tabela publicada x jogos — 1º Turno / -: Santa Rosa tabela [8, 3, 3, 2, 8, 10] jogos [8, 3, 3, 2, 10, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Tiradentes-PA tabela [8, 2, 2, 4, 4, 12] jogos [8, 2, 2, 4, 6, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Pinheirense tabela [8, 1, 3, 4, 6, 10] jogos [8, 1, 3, 4, 6, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Independente Tucuruí tabela [8, 1, 2, 5, 6, 15] jogos [8, 1, 2, 5, 7, 17] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Fase final / -: Paysandu tabela [5, 3, 2, 0, 1, 3] jogos [3, 2, 0, 1, 3, 1] — a tabela conta 5 jogos e as fontes trazem 3
- tabela publicada x jogos — 1º Turno - Fase final / -: Remo tabela [5, 3, 1, 1, 1, 5] jogos [3, 1, 1, 1, 5, 4] — a tabela conta 5 jogos e as fontes trazem 3
- tabela publicada x jogos — 2º Turno / -: Pinheirense tabela [8, 3, 3, 2, 13, 12] jogos [7, 2, 3, 2, 10, 12] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno / -: Sport Belém tabela [8, 1, 2, 5, 6, 12] jogos [7, 1, 2, 4, 9, 12] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno / -: Santa Rosa tabela [8, 0, 4, 4, 2, 9] jogos [8, 0, 4, 4, 5, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [3, 2, 0, 1, 2, 2] jogos [24, 13, 10, 1, 38, 16] — a tabela conta 3 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase final / -: Remo tabela [3, 3, 0, 0, 2, 0] jogos [24, 14, 6, 4, 38, 18] — a tabela conta 3 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase final / -: Pinheirense tabela [3, 0, 2, 1, 3, 2] jogos [20, 3, 6, 11, 20, 34] — a tabela conta 3 jogos e as fontes trazem 20
- tabela publicada x jogos — Fase final / -: Paysandu tabela [3, 0, 0, 3, 0, 0] jogos [22, 15, 6, 1, 40, 8] — a tabela conta 3 jogos e as fontes trazem 22
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Izabelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pinheirense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Rosa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Izabelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Izabelense)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Pinheirense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pinheirense)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Santa Rosa — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santa Rosa)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)
- vencedor da final pelos jogos (Remo) diferente do campeão oficial (Tuna Luso); fica o oficial

### 1989

- tabela publicada x jogos — Primeira fase / -: Independente Tucuruí tabela [10, 2, 1, 6, 9, 19] jogos [10, 2, 1, 7, 9, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Independente Tucuruí tabela [10, 2, 1, 6, 9, 19] jogos [10, 2, 1, 7, 9, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [10, 8, 2, 0, 23, 2] jogos [11, 8, 3, 0, 24, 3] — a tabela conta 10 jogos e as fontes trazem 11
- tabela publicada x jogos — Segunda fase / -: Remo tabela [10, 7, 3, 0, 22, 3] jogos [11, 7, 4, 0, 23, 4] — a tabela conta 10 jogos e as fontes trazem 11
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [10, 8, 2, 0, 23, 2] jogos [11, 8, 3, 0, 24, 3] — a tabela conta 10 jogos e as fontes trazem 11
- tabela publicada x jogos — Segunda fase / -: Remo tabela [10, 7, 3, 0, 22, 3] jogos [11, 7, 4, 0, 23, 4] — a tabela conta 10 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase final / -: Remo tabela [24, 17, 6, 0, 58, 8] jogos [24, 17, 7, 0, 58, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Paysandu tabela [24, 17, 5, 1, 53, 10] jogos [24, 17, 6, 1, 53, 10] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Elo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Izabelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pinheirense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Rosa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vila Nova
- Elo — clube que o ogol não tem; entra só pela RSSSF
- Izabelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Izabelense)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Pinheirense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pinheirense)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Santa Rosa — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santa Rosa)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)
- Vila Nova — clube que o ogol não tem; entra só pela RSSSF

### 1990

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Elo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Izabelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pinheirense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Rosa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Elo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Elo)
- Izabelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Izabelense)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Pinheirense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pinheirense)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Santa Rosa — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santa Rosa)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1991

- tabela publicada x jogos — Fase final / -: Remo tabela [3, 3, 0, 0, 7, 0] jogos [6, 3, 3, 0, 9, 2] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Paysandu tabela [3, 0, 2, 1, 0, 1] jogos [6, 0, 4, 2, 3, 5] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Izabelense tabela [3, 0, 2, 1, 2, 4] jogos [6, 0, 5, 1, 7, 9] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [3, 0, 2, 1, 2, 6] jogos [6, 1, 4, 1, 5, 8] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Remo tabela [3, 3, 0, 0, 7, 0] jogos [6, 3, 3, 0, 9, 2] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Paysandu tabela [3, 0, 2, 1, 0, 1] jogos [6, 0, 4, 2, 3, 5] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Izabelense tabela [3, 0, 2, 1, 2, 4] jogos [6, 0, 5, 1, 7, 9] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [3, 0, 2, 1, 2, 6] jogos [6, 1, 4, 1, 5, 8] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Remo tabela [3, 1, 2, 0, 2, 2] jogos [6, 3, 3, 0, 9, 2] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [3, 1, 1, 1, 3, 2] jogos [6, 1, 4, 1, 5, 8] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Izabelense tabela [3, 0, 3, 0, 5, 5] jogos [6, 0, 5, 1, 7, 9] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Paysandu tabela [3, 0, 2, 1, 3, 4] jogos [6, 0, 4, 2, 3, 5] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Remo tabela [3, 1, 2, 0, 2, 2] jogos [22, 18, 4, 0, 44, 4] — a tabela conta 3 jogos e as fontes trazem 22
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [3, 1, 1, 1, 3, 2] jogos [22, 11, 7, 4, 39, 20] — a tabela conta 3 jogos e as fontes trazem 22
- tabela publicada x jogos — Fase final / -: Izabelense tabela [3, 0, 3, 0, 5, 5] jogos [22, 9, 9, 4, 38, 19] — a tabela conta 3 jogos e as fontes trazem 22
- tabela publicada x jogos — Fase final / -: Paysandu tabela [3, 0, 2, 1, 3, 4] jogos [22, 10, 8, 4, 32, 11] — a tabela conta 3 jogos e as fontes trazem 22
- tabela publicada x jogos — Fase final / -: Remo tabela [22, 19, 3, 0, 44, 4] jogos [22, 18, 4, 0, 44, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [22, 11, 6, 5, 39, 20] jogos [22, 11, 7, 4, 39, 20] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Izabelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pinheirense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Rosa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Izabelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Izabelense)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Pinheirense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pinheirense)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Santa Rosa — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santa Rosa)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1992

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Izabelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Marituba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pinheirense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Rosa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Izabelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Izabelense)
- Marituba — clube que o ogol não tem; entra só pela RSSSF
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Pinheirense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pinheirense)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Santa Rosa — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santa Rosa)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1993

- tabela publicada x jogos — 2º Turno / -: Tiradentes-PA tabela [5, 1, 2, 2, 2, 18] jogos [4, 0, 2, 2, 2, 18] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — 2º Turno / -: Santa Rosa tabela [4, 0, 1, 3, 1, 9] jogos [5, 0, 1, 4, 1, 12] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / -: Sport Belém tabela [6, 1, 1, 4, 3, 11] jogos [5, 1, 1, 3, 3, 11] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / -: Independente Tucuruí tabela [5, 0, 1, 4, 0, 8] jogos [6, 1, 1, 4, 3, 8] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — 2º Turno / -: Tiradentes-PA tabela [5, 1, 2, 2, 2, 18] jogos [4, 0, 2, 2, 2, 18] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — 2º Turno / -: Sport Belém tabela [6, 1, 1, 4, 3, 11] jogos [5, 1, 1, 3, 3, 11] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase final / -: Sport Belém tabela [10, 2, 1, 7, 7, 16] jogos [9, 2, 1, 6, 7, 16] — a tabela conta 10 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: Tiradentes-PA tabela [10, 1, 3, 6, 6, 30] jogos [9, 0, 3, 6, 6, 30] — a tabela conta 10 jogos e as fontes trazem 9
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Izabelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Marituba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pinheirense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Rosa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Izabelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Izabelense)
- Marituba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Marituba)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Pinheirense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pinheirense)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Santa Rosa — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santa Rosa)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1994

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Marituba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pinheirense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Marituba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Marituba)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Pinheirense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pinheirense)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1995

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pinheirense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Pinheirense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pinheirense)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)
- vice pela Wikipédia: Paysandu (Futebol Nacional (Paysandu) e Wikipédia (Paysandu); o 2º da tabela é o Pedreira-PA)

### 1996

- tabela publicada x jogos — Segunda fase / -: Remo tabela [3, 3, 0, 0, 6, 1] jogos [6, 6, 0, 0, 11, 2] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: Tuna Luso tabela [3, 2, 0, 1, 9, 3] jogos [6, 4, 0, 2, 16, 5] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [3, 0, 1, 2, 1, 7] jogos [6, 0, 1, 5, 3, 12] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / -: Remo tabela [8, 6, 2, 0, 26, 6] jogos [21, 17, 3, 1, 58, 13] — a tabela conta 8 jogos e as fontes trazem 21
- tabela publicada x jogos — Primeira fase / -: Tuna Luso tabela [8, 5, 2, 1, 20, 7] jogos [22, 14, 5, 3, 52, 19] — a tabela conta 8 jogos e as fontes trazem 22
- tabela publicada x jogos — Primeira fase / -: Paysandu tabela [8, 5, 1, 2, 17, 5] jogos [21, 10, 4, 7, 32, 23] — a tabela conta 8 jogos e as fontes trazem 21
- tabela publicada x jogos — Primeira fase / -: Bragantino-PA tabela [8, 5, 1, 2, 16, 11] jogos [19, 10, 2, 7, 35, 31] — a tabela conta 8 jogos e as fontes trazem 19
- tabela publicada x jogos — Primeira fase / -: Sport Belém tabela [8, 4, 2, 2, 17, 11] jogos [19, 9, 3, 7, 33, 26] — a tabela conta 8 jogos e as fontes trazem 19
- tabela publicada x jogos — Primeira fase / -: Pedreira-PA tabela [8, 2, 0, 6, 6, 19] jogos [16, 3, 0, 13, 11, 35] — a tabela conta 8 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / -: Tiradentes-PA tabela [8, 1, 2, 5, 4, 13] jogos [16, 3, 5, 8, 10, 24] — a tabela conta 8 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / -: Pinheirense tabela [8, 1, 2, 5, 6, 18] jogos [16, 3, 3, 10, 11, 32] — a tabela conta 8 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / -: Vila Rica tabela [8, 0, 2, 6, 3, 25] jogos [16, 0, 3, 13, 8, 47] — a tabela conta 8 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Remo tabela [3, 3, 0, 0, 5, 1] jogos [6, 6, 0, 0, 11, 2] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: Tuna Luso tabela [3, 2, 0, 1, 7, 2] jogos [6, 4, 0, 2, 16, 5] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [3, 0, 0, 3, 2, 5] jogos [6, 0, 1, 5, 3, 12] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Remo are the 1996 Par  champions for winning both stages / -: Remo tabela [22, 18, 3, 1, 58, 13] jogos [21, 17, 3, 1, 58, 13] — a tabela conta 22 jogos e as fontes trazem 21
- tabela publicada x jogos — Remo are the 1996 Par  champions for winning both stages / -: Paysandu tabela [22, 10, 4, 8, 32, 23] jogos [21, 10, 4, 7, 32, 23] — a tabela conta 22 jogos e as fontes trazem 21
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pinheirense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vila Rica
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Pinheirense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pinheirense)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)
- Vila Rica — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vila Rica)

### 1997

- tabela publicada x jogos — Fase final / -: Remo tabela [4, 3, 1, 0, 9, 3] jogos [24, 17, 3, 4, 53, 17] — a tabela conta 4 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase final / -: Paysandu tabela [4, 3, 0, 1, 7, 4] jogos [24, 17, 1, 6, 45, 19] — a tabela conta 4 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [4, 1, 2, 1, 2, 3] jogos [24, 15, 4, 5, 40, 19] — a tabela conta 4 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase final / -: Santa Rosa tabela [4, 1, 1, 2, 4, 3] jogos [24, 8, 7, 9, 17, 28] — a tabela conta 4 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase final / -: Bragantino-PA tabela [4, 0, 0, 4, 1, 10] jogos [24, 9, 4, 11, 23, 28] — a tabela conta 4 jogos e as fontes trazem 24
- tabela publicada x jogos — Primeira fase / -: Paysandu tabela [8, 6, 1, 1, 14, 6] jogos [24, 17, 1, 6, 45, 19] — a tabela conta 8 jogos e as fontes trazem 24
- tabela publicada x jogos — Primeira fase / -: Tuna Luso tabela [8, 6, 0, 2, 15, 8] jogos [24, 15, 4, 5, 40, 19] — a tabela conta 8 jogos e as fontes trazem 24
- tabela publicada x jogos — Primeira fase / -: Remo tabela [8, 4, 2, 2, 13, 7] jogos [24, 17, 3, 4, 53, 17] — a tabela conta 8 jogos e as fontes trazem 24
- tabela publicada x jogos — Primeira fase / -: Bragantino-PA tabela [8, 4, 1, 3, 10, 3] jogos [24, 9, 4, 11, 23, 28] — a tabela conta 8 jogos e as fontes trazem 24
- tabela publicada x jogos — Primeira fase / -: Santa Rosa tabela [8, 3, 3, 2, 6, 7] jogos [24, 8, 7, 9, 17, 28] — a tabela conta 8 jogos e as fontes trazem 24
- tabela publicada x jogos — Primeira fase / -: Sport Belém tabela [8, 3, 0, 5, 12, 16] jogos [16, 4, 3, 9, 19, 25] — a tabela conta 8 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / -: Ananindeua tabela [8, 2, 1, 5, 14, 12] jogos [16, 3, 4, 9, 20, 24] — a tabela conta 8 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / -: Tiradentes-PA tabela [8, 2, 0, 6, 9, 17] jogos [16, 2, 0, 14, 12, 32] — a tabela conta 8 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / -: Pinheirense tabela [8, 2, 0, 6, 7, 24] jogos [16, 3, 2, 11, 10, 47] — a tabela conta 8 jogos e as fontes trazem 16
- tabela publicada x jogos — Fase final / -: Remo tabela [4, 4, 0, 0, 8, 0] jogos [24, 17, 3, 4, 53, 17] — a tabela conta 4 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase final / -: Paysandu tabela [4, 2, 0, 2, 10, 3] jogos [24, 17, 1, 6, 45, 19] — a tabela conta 4 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [4, 2, 1, 1, 5, 1] jogos [24, 15, 4, 5, 40, 19] — a tabela conta 4 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase final / -: Bragantino-PA tabela [4, 1, 1, 2, 1, 7] jogos [24, 9, 4, 11, 23, 28] — a tabela conta 4 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase final / -: Santa Rosa tabela [4, 0, 0, 4, 0, 13] jogos [24, 8, 7, 9, 17, 28] — a tabela conta 4 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase final / -: Paysandu tabela [24, 17, 1, 6, 45, 18] jogos [24, 17, 1, 6, 45, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [24, 15, 4, 5, 40, 18] jogos [24, 15, 4, 5, 40, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Tiradentes-PA tabela [16, 2, 0, 14, 11, 32] jogos [16, 2, 0, 14, 12, 32] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ananindeua
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pinheirense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Rosa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Ananindeua — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ananindeua)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Pinheirense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pinheirense)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Santa Rosa — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santa Rosa)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1998

- tabela publicada x jogos — Terceira fase / -: Paysandu tabela [2, 1, 1, 0, 3, 0] jogos [4, 2, 2, 0, 10, 1] — a tabela conta 2 jogos e as fontes trazem 4
- tabela publicada x jogos — Terceira fase / -: Remo tabela [2, 0, 2, 0, 0, 0] jogos [4, 1, 3, 0, 3, 1] — a tabela conta 2 jogos e as fontes trazem 4
- tabela publicada x jogos — Terceira fase / -: Vênus-PA tabela [2, 0, 1, 1, 0, 3] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Primeira fase / Grupo A: Remo tabela [4, 3, 0, 1, 7, 4] jogos [4, 3, 0, 1, 7, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Remo tabela [3, 2, 0, 1, 5, 2] jogos [5, 2, 2, 1, 5, 2] — a tabela conta 3 jogos e as fontes trazem 5
- tabela publicada x jogos — Segunda fase / -: Vênus-PA tabela [3, 0, 1, 2, 2, 4] jogos [5, 0, 3, 2, 2, 4] — a tabela conta 3 jogos e as fontes trazem 5
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [3, 0, 3, 0, 3, 3] jogos [19, 11, 8, 0, 35, 10] — a tabela conta 3 jogos e as fontes trazem 19
- tabela publicada x jogos — Segunda fase / -: São Raimundo-PA tabela [3, 0, 3, 0, 3, 3] jogos [14, 3, 8, 3, 17, 18] — a tabela conta 3 jogos e as fontes trazem 14
- tabela publicada x jogos — Terceira fase / -: Paysandu tabela [2, 1, 1, 0, 7, 1] jogos [4, 2, 2, 0, 10, 1] — a tabela conta 2 jogos e as fontes trazem 4
- tabela publicada x jogos — Terceira fase / -: Remo tabela [2, 1, 1, 0, 3, 1] jogos [4, 1, 3, 0, 3, 1] — a tabela conta 2 jogos e as fontes trazem 4
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Castanhal
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Rosa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- Castanhal — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Castanhal)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Santa Rosa — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santa Rosa)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)

### 1999

- tabela publicada x jogos — Primeira fase / Grupo A: Tuna Luso tabela [6, 4, 1, 1, 13, 5] jogos [5, 3, 0, 2, 5, 5] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo A: Remo tabela [6, 3, 2, 1, 16, 7] jogos [5, 3, 2, 0, 11, 2] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo A: Castanhal tabela [6, 3, 2, 1, 12, 9] jogos [5, 3, 2, 0, 10, 4] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo A: São Francisco-PA tabela [6, 1, 3, 2, 8, 8] jogos [5, 2, 2, 1, 7, 3] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo A: Bragantino-PA tabela [6, 1, 1, 4, 3, 11] jogos [5, 1, 0, 4, 5, 17] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo A: Ananindeua tabela [6, 0, 1, 5, 5, 11] jogos [5, 0, 0, 5, 4, 11] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo B: Paysandu tabela [6, 4, 2, 0, 13, 6] jogos [5, 3, 2, 0, 10, 6] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo B: Sport Belém tabela [6, 3, 1, 2, 11, 12] jogos [5, 0, 4, 1, 3, 5] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo B: São Raimundo-PA tabela [6, 2, 2, 2, 8, 7] jogos [5, 2, 2, 1, 7, 5] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo B: Vênus-PA tabela [6, 2, 1, 3, 8, 9] jogos [5, 1, 3, 1, 5, 6] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo B: Santa Rosa tabela [6, 2, 1, 3, 7, 16] jogos [5, 0, 1, 4, 4, 8] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo B: Águia tabela [6, 1, 3, 2, 4, 7] jogos [5, 1, 4, 0, 6, 5] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase final / -: Paysandu tabela [3, 1, 2, 0, 5, 3] jogos [6, 3, 2, 1, 8, 5] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Remo tabela [3, 1, 2, 0, 4, 3] jogos [6, 4, 2, 0, 8, 3] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Remo tabela [3, 3, 0, 0, 4, 0] jogos [6, 4, 2, 0, 8, 3] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Paysandu tabela [3, 2, 0, 1, 3, 2] jogos [6, 3, 2, 1, 8, 5] — a tabela conta 3 jogos e as fontes trazem 6
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ananindeua
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Castanhal
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Rosa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Águia
- Ananindeua — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ananindeua)
- Castanhal — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Castanhal)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Santa Rosa — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santa Rosa)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)
- Águia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Águia)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Remo

### 2000

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Carajás
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Castanhal
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Rosa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Águia
- Carajás — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Carajás)
- Castanhal — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Castanhal)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Santa Rosa — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santa Rosa)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)
- Águia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Águia)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Paysandu

### 2001

- tabela publicada x jogos — Primeira fase / -: Carajás tabela [7, 5, 1, 1, 14, 6] jogos [25, 10, 5, 10, 38, 44] — a tabela conta 7 jogos e as fontes trazem 25
- tabela publicada x jogos — Primeira fase / -: Pedreira-PA tabela [7, 5, 1, 1, 10, 2] jogos [25, 10, 7, 8, 28, 24] — a tabela conta 7 jogos e as fontes trazem 25
- tabela publicada x jogos — Primeira fase / -: Tiradentes-PA tabela [7, 4, 2, 1, 13, 8] jogos [25, 12, 8, 5, 41, 33] — a tabela conta 7 jogos e as fontes trazem 25
- tabela publicada x jogos — Primeira fase / -: Bragantino-PA tabela [7, 4, 0, 3, 12, 8] jogos [25, 7, 3, 15, 36, 44] — a tabela conta 7 jogos e as fontes trazem 25
- tabela publicada x jogos — Primeira fase / -: Tiradentes-PA tabela [9, 3, 3, 3, 11, 12] jogos [16, 7, 5, 4, 24, 20] — a tabela conta 9 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / -: Pedreira-PA tabela [9, 3, 3, 3, 9, 10] jogos [16, 8, 4, 4, 19, 12] — a tabela conta 9 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / -: Carajás tabela [9, 1, 3, 5, 12, 22] jogos [16, 6, 4, 6, 26, 28] — a tabela conta 9 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / -: Bragantino-PA tabela [9, 0, 2, 7, 9, 17] jogos [16, 4, 2, 10, 21, 25] — a tabela conta 9 jogos e as fontes trazem 16

### 2002

- mando invertido no ogol — RSSSF Ananindeua 1-6 Paysandu, ogol Paysandu 6-1 Ananindeua (2002-06-06); fica a RSSSF
- mando invertido no ogol — RSSSF Paysandu 1-0 Ananindeua, ogol Ananindeua 0-1 Paysandu (2002-06-09); fica a RSSSF

### 2003

- tabela publicada x jogos — Primeira fase / -: Carajás tabela [9, 5, 3, 1, 20, 10] jogos [9, 5, 3, 1, 22, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Carajás tabela [9, 5, 3, 1, 20, 10] jogos [9, 5, 3, 1, 22, 10] — há jogo do clube sem conferência no ogol
- ano errado na data da RSSSF — Carajás 5-2 Vênus-PA: RSSSF 2002-11-23, ogol 2003-11-23; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 1-1 Bragantino-PA: RSSSF 2002-11-23, ogol 2003-11-23; fica a do ogol
- ano errado na data da RSSSF — Castanhal 0-1 Águia: RSSSF 2002-11-24, ogol 2003-11-24; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 1-3 Vila Rica: RSSSF 2002-11-24, ogol 2003-11-24; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 1-1 Sport Belém: RSSSF 2002-11-25, ogol 2003-11-25; fica a do ogol
- ano errado na data da RSSSF — Águia 1-1 Vênus-PA: RSSSF 2002-11-27, ogol 2003-11-27; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 4-3 Pedreira-PA: RSSSF 2002-11-28, ogol 2003-11-28; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 1-5 Carajás: RSSSF 2002-11-28, ogol 2003-11-28; fica a do ogol
- ano errado na data da RSSSF — Castanhal 4-1 Tiradentes-PA: RSSSF 2002-11-28, ogol 2003-11-28; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 0-0 São Raimundo-PA: RSSSF 2002-11-28, ogol 2003-11-28; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 2-2 Bragantino-PA: RSSSF 2002-11-30, ogol 2003-11-30; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 0-4 Sport Belém: RSSSF 2002-12-01, ogol 2003-12-01; fica a do ogol
- ano errado na data da RSSSF — Carajás 2-0 Águia: RSSSF 2002-12-01, ogol 2003-12-01; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 1-0 Vila Rica: RSSSF 2002-12-01, ogol 2003-12-01; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 3-1 Castanhal: RSSSF 2002-12-01, ogol 2003-12-01; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 0-5 Águia: RSSSF 2002-12-04, ogol 2003-12-04; fica a do ogol
- ano errado na data da RSSSF — Carajás 0-0 Pedreira-PA: RSSSF 2002-12-04, ogol 2003-12-04; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 2-2 Vênus-PA: RSSSF 2002-12-04, ogol 2003-12-04; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 2-7 Tiradentes-PA: RSSSF 2002-12-04, ogol 2003-12-04; fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-2 São Raimundo-PA: RSSSF 2002-12-04, ogol 2003-12-04; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 1-0 Castanhal: RSSSF 2002-12-07, ogol 2003-12-07; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 5-2 Sport Belém: RSSSF 2002-12-07, ogol 2003-12-07; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 1-0 Vila Rica: RSSSF 2002-12-07, ogol 2003-12-07; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 2-4 Carajás: RSSSF 2002-12-08, ogol 2003-12-08; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 2-4 Águia: RSSSF 2002-12-08, ogol 2003-12-08; fica a do ogol
- ano errado na data da RSSSF — Águia 1-3 São Raimundo-PA: RSSSF 2002-12-11, ogol 2003-12-11; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 0-0 Bragantino-PA: RSSSF 2002-12-11, ogol 2003-12-11; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 1-1 Tiradentes-PA: RSSSF 2002-12-11, ogol 2003-12-11; fica a do ogol
- ano errado na data da RSSSF — Castanhal 2-2 Carajás: RSSSF 2002-12-11, ogol 2003-12-11; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 1-1 Vênus-PA: RSSSF 2002-12-12, ogol 2003-12-12; fica a do ogol
- ano errado na data da RSSSF — Águia 0-0 Bragantino-PA: RSSSF 2002-12-14, ogol 2003-12-14; fica a do ogol
- ano errado na data da RSSSF — Castanhal 3-2 Vila Rica: RSSSF 2002-12-15, ogol 2003-12-15; fica a do ogol
- ano errado na data da RSSSF — Carajás 0-1 Sport Belém: RSSSF 2002-12-15, ogol 2003-12-15; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 4-1 Pedreira-PA: RSSSF 2002-12-15, ogol 2003-12-15; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 3-1 Vênus-PA: RSSSF 2002-12-16, ogol 2003-12-16; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 0-2 Sport Belém: RSSSF 2002-12-18, ogol 2003-12-18; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 2-1 Castanhal: RSSSF 2002-12-18, ogol 2003-12-18; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 0-1 Águia: RSSSF 2002-12-18, ogol 2003-12-18; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 1-0 São Raimundo-PA: RSSSF 2002-12-19, ogol 2003-12-19; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 1-1 Carajás: RSSSF 2002-12-19, ogol 2003-12-19; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 5-1 Tiradentes-PA: RSSSF 2002-12-22, ogol 2003-12-22; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 2-2 Pedreira-PA: RSSSF 2002-12-22, ogol 2003-12-22; fica a do ogol
- ano errado na data da RSSSF — Águia 1-0 Vila Rica: RSSSF 2002-12-22, ogol 2003-12-22; fica a do ogol
- ano errado na data da RSSSF — Carajás 3-1 Bragantino-PA: RSSSF 2002-12-22, ogol 2003-12-22; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 0-0 Castanhal: RSSSF 2002-12-22, ogol 2003-12-22; fica a do ogol

### 2004

- tabela publicada x jogos — Primeira fase / -: Castanhal tabela [7, 4, 0, 3, 13, 5] jogos [17, 8, 3, 6, 29, 17] — a tabela conta 7 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Ananindeua tabela [7, 3, 3, 1, 5, 3] jogos [16, 8, 5, 3, 26, 10] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / -: Bragantino-PA tabela [7, 1, 3, 3, 4, 10] jogos [16, 5, 8, 3, 19, 18] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / -: Carajás tabela [7, 0, 1, 6, 0, 15] jogos [17, 7, 3, 7, 18, 22] — a tabela conta 7 jogos e as fontes trazem 17
- placar diferente no ogol — Carajás x Castanhal (2004-01-25): RSSSF 2-0, ogol 0-2; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 1 jogos (ex.: Carajás x Castanhal, ogol 2004-01-25); fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 1-1 Sport Belém: RSSSF 2003-12-21, ogol 2004-12-21; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 1-3 Pedreira-PA: RSSSF 2003-12-21, ogol 2004-12-21; fica a do ogol
- ano errado na data da RSSSF — Castanhal 0-0 São Raimundo-PA: RSSSF 2003-12-21, ogol 2004-12-21; fica a do ogol
- ano errado na data da RSSSF — Carajás 3-0 Tiradentes-PA: RSSSF 2003-12-21, ogol 2004-12-21; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 1-0 Ananindeua: RSSSF 2003-12-21, ogol 2004-12-21; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 0-1 Carajás: RSSSF 2003-12-23, ogol 2004-12-23; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 1-4 Bragantino-PA: RSSSF 2003-12-23, ogol 2004-12-23; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 2-1 Vênus-PA: RSSSF 2003-12-23, ogol 2004-12-23; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 0-1 Vila Rica: RSSSF 2003-12-23, ogol 2004-12-23; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 2-3 Castanhal: RSSSF 2003-12-23, ogol 2004-12-23; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 2-1 Pedreira-PA: RSSSF 2003-12-28, ogol 2004-12-28; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 4-0 Vila Rica: RSSSF 2003-12-28, ogol 2004-12-28; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 4-1 Tiradentes-PA: RSSSF 2003-12-28, ogol 2004-12-28; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 0-0 Bragantino-PA: RSSSF 2003-12-28, ogol 2004-12-28; fica a do ogol
- jogo só no ogol, incluído em Second Stage: Paysandu 0-2 Remo (2004-04-04)
- jogo só no ogol, incluído em First Phase (Preliminary): Carajás 2-0 Castanhal (2004-12-28)
- só na RSSSF (não achado no ogol): Carajás 0-2 Castanhal (2004-01-25)
- 1 jogo(s) repetido(s) tirado(s) (o mesmo jogo duas vezes)
- campeão pela lista oficial, Remo; o 1º pela soma dos jogos da última fase é Ananindeua (desempate, jogo extra ou pontos tirados fora de campo)

### 2005

- tabela publicada x jogos — Primeira fase / Grupo A: São Raimundo-PA tabela [7, 3, 1, 3, 10, 8] jogos [16, 9, 2, 5, 25, 18] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / Grupo A: Castanhal tabela [7, 1, 2, 4, 8, 11] jogos [7, 2, 2, 3, 9, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo A: Pedreira-PA tabela [7, 1, 2, 4, 11, 17] jogos [17, 8, 1, 8, 28, 26] — a tabela conta 7 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / Grupo B: Águia tabela [7, 4, 2, 1, 8, 4] jogos [16, 8, 5, 3, 26, 19] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / Grupo B: Abaeté tabela [7, 2, 3, 2, 11, 13] jogos [17, 8, 7, 2, 25, 18] — a tabela conta 7 jogos e as fontes trazem 17
- tabela publicada x jogos — Segunda fase / Grupo A: Remo tabela [7, 4, 0, 3, 16, 10] jogos [9, 4, 2, 3, 18, 12] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — Segunda fase / Grupo A: Pedreira-PA tabela [7, 1, 2, 4, 10, 16] jogos [6, 1, 2, 3, 9, 14] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / Grupo B: Paysandu tabela [7, 4, 3, 0, 15, 6] jogos [9, 4, 5, 0, 17, 8] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — Segunda fase / Grupo B: Abaeté tabela [7, 3, 3, 1, 6, 4] jogos [6, 2, 3, 1, 4, 3] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: Abaeté tabela [14, 5, 6, 3, 17, 17] jogos [23, 10, 10, 3, 29, 21] — a tabela conta 14 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: São Raimundo-PA tabela [14, 6, 2, 6, 24, 21] jogos [23, 12, 3, 8, 39, 31] — a tabela conta 14 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Águia tabela [14, 5, 2, 7, 15, 17] jogos [23, 9, 6, 8, 33, 32] — a tabela conta 14 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Castanhal tabela [14, 5, 2, 7, 16, 23] jogos [14, 6, 2, 6, 17, 22] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Pedreira-PA tabela [14, 2, 4, 8, 21, 33] jogos [23, 9, 3, 11, 37, 40] — a tabela conta 14 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Águia tabela [23, 9, 5, 9, 33, 32] jogos [23, 9, 6, 8, 33, 32] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Pedreira-PA tabela [23, 8, 4, 11, 37, 41] jogos [23, 9, 3, 11, 37, 40] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Castanhal tabela [14, 5, 2, 7, 16, 23] jogos [14, 6, 2, 6, 17, 22] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Remo x Paysandu na Stage Final sempre na mesma ordem) — ogol Paysandu 0-0 Remo (2005-04-03)
- data diferente entre RSSSF e ogol (mais de 3 dias) em 1 jogos (ex.: Pedreira-PA x Abaeté, ogol 2005-03-13); fica a do ogol
- ano errado na data da RSSSF — Abaeté 0-0 Vênus-PA: RSSSF 2004-12-08, ogol 2005-12-08; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 0-1 Sport Belém: RSSSF 2004-12-08, ogol 2005-12-08; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 0-2 Pedreira-PA: RSSSF 2004-12-08, ogol 2005-12-08; fica a do ogol
- ano errado na data da RSSSF — Carajás 2-2 Tuna Luso: RSSSF 2004-12-08, ogol 2005-12-08; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 4-1 Águia: RSSSF 2004-12-08, ogol 2005-12-08; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-2 Pedreira-PA: RSSSF 2004-12-11, ogol 2005-12-11; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 0-2 Carajás: RSSSF 2004-12-11, ogol 2005-12-11; fica a do ogol
- ano errado na data da RSSSF — Águia 3-0 Independente Tucuruí: RSSSF 2004-12-12, ogol 2005-12-12; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 1-2 São Raimundo-PA: RSSSF 2004-12-12, ogol 2005-12-12; fica a do ogol
- ano errado na data da RSSSF — Abaeté 2-1 Bragantino-PA: RSSSF 2004-12-12, ogol 2005-12-12; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 2-1 Águia: RSSSF 2004-12-15, ogol 2005-12-15; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-3 Abaeté: RSSSF 2004-12-15, ogol 2005-12-15; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 2-0 Carajás: RSSSF 2004-12-15, ogol 2005-12-15; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 1-2 São Raimundo-PA: RSSSF 2004-12-15, ogol 2005-12-15; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 3-1 Vênus-PA: RSSSF 2004-12-16, ogol 2005-12-16; fica a do ogol
- ano errado na data da RSSSF — Carajás 1-1 Independente Tucuruí: RSSSF 2004-12-18, ogol 2005-12-18; fica a do ogol
- ano errado na data da RSSSF — Águia 3-2 Pedreira-PA: RSSSF 2004-12-19, ogol 2005-12-19; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 2-1 Tuna Luso: RSSSF 2004-12-19, ogol 2005-12-19; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 3-2 Vênus-PA: RSSSF 2004-12-19, ogol 2005-12-19; fica a do ogol
- ano errado na data da RSSSF — Abaeté 1-0 Sport Belém: RSSSF 2004-12-19, ogol 2005-12-19; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 2-1 Independente Tucuruí: RSSSF 2004-12-22, ogol 2005-12-22; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 2-1 Bragantino-PA: RSSSF 2004-12-22, ogol 2005-12-22; fica a do ogol
- ano errado na data da RSSSF — Carajás 6-0 Sport Belém: RSSSF 2004-12-23, ogol 2005-12-23; fica a do ogol
- ano errado na data da RSSSF — Águia 1-1 Tuna Luso: RSSSF 2004-12-23, ogol 2005-12-23; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 3-2 Independente Tucuruí: RSSSF 2004-12-29, ogol 2005-12-29; fica a do ogol
- ano errado na data da RSSSF — Carajás 0-0 Abaeté: RSSSF 2004-12-29, ogol 2005-12-29; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 0-0 Vênus-PA: RSSSF 2004-12-29, ogol 2005-12-29; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 1-0 Pedreira-PA: RSSSF 2004-12-29, ogol 2005-12-29; fica a do ogol
- ano errado na data da RSSSF — Águia 3-1 Sport Belém: RSSSF 2004-12-29, ogol 2005-12-29; fica a do ogol
- jogo só no ogol, incluído em FIRST STAGE (Preliminary) - Ta a Cidade de Bel m: Pedreira-PA 1-2 Abaeté (2005-12-22)
- só na RSSSF (não achado no ogol): Pedreira-PA 1-2 Abaeté (2005-03-13)
- 1 jogo(s) repetido(s) tirado(s) (o mesmo jogo duas vezes)

### 2006

- tabela publicada x jogos — Primeira fase / -: Castanhal tabela [9, 6, 3, 0, 22, 11] jogos [9, 6, 3, 0, 22, 10] — placar diverge entre RSSSF e ogol em Castanhal x Tiradentes-PA (2-2 x None-None) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Águia tabela [9, 5, 2, 2, 14, 9] jogos [9, 5, 2, 2, 13, 10] — placar diverge entre RSSSF e ogol em Águia x Ananindeua (0-2 x 0-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Izabelense tabela [9, 0, 2, 7, 9, 19] jogos [9, 0, 2, 7, 10, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo A: Abaeté tabela [7, 3, 2, 2, 14, 13] jogos [7, 3, 2, 2, 14, 11] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo A: Castanhal tabela [7, 2, 2, 3, 13, 15] jogos [16, 8, 5, 3, 35, 25] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / Grupo A: Águia tabela [7, 2, 1, 4, 10, 17] jogos [16, 7, 3, 6, 23, 27] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / Grupo B: Ananindeua tabela [7, 2, 2, 3, 10, 12] jogos [16, 8, 3, 5, 26, 20] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / Grupo B: São Raimundo-PA tabela [7, 1, 3, 3, 10, 13] jogos [7, 1, 3, 3, 12, 15] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: Vênus-PA tabela [7, 1, 2, 4, 7, 16] jogos [16, 4, 6, 6, 28, 33] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / Grupo A: Castanhal tabela [7, 4, 2, 1, 14, 7] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo A: Abaeté tabela [7, 3, 2, 2, 9, 9] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo A: Paysandu tabela [7, 2, 3, 2, 7, 7] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo A: Águia tabela [7, 0, 3, 4, 9, 18] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo B: Ananindeua tabela [7, 5, 0, 2, 17, 8] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo B: Remo tabela [7, 4, 3, 0, 11, 4] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo B: Vênus-PA tabela [7, 2, 0, 5, 8, 12] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo B: São Raimundo-PA tabela [7, 1, 1, 5, 7, 19] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- mando invertido no ogol — RSSSF Ananindeua 1-1 Castanhal, ogol Castanhal 1-1 Ananindeua (2006-03-29); fica a RSSSF
- placar diferente no ogol — Águia x Ananindeua (2006-01-22): RSSSF 0-2, ogol 0-1; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 1 jogos (ex.: Águia x Ananindeua, ogol 2006-01-22); fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 0-1 Sport Belém: RSSSF 2005-11-26, ogol 2006-11-26; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 1-1 Pedreira-PA: RSSSF 2005-11-26, ogol 2006-11-26; fica a do ogol
- ano errado na data da RSSSF — Izabelense 0-2 Tuna Luso: RSSSF 2005-11-27, ogol 2006-11-27; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-0 Bragantino-PA: RSSSF 2005-11-27, ogol 2006-11-27; fica a do ogol
- ano errado na data da RSSSF — Castanhal 3-1 Águia: RSSSF 2005-11-27, ogol 2006-11-27; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 1-1 Castanhal: RSSSF 2005-11-30, ogol 2006-11-30; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-1 Águia: RSSSF 2005-11-30, ogol 2006-11-30; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 1-1 Izabelense: RSSSF 2005-11-30, ogol 2006-11-30; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 0-3 Ananindeua: RSSSF 2005-12-01, ogol 2006-12-01; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 0-1 Bragantino-PA: RSSSF 2005-12-01, ogol 2006-12-01; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 3-2 Tuna Luso: RSSSF 2005-12-03, ogol 2006-12-03; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 2-1 Ananindeua: RSSSF 2005-12-03, ogol 2006-12-03; fica a do ogol
- ano errado na data da RSSSF — Castanhal 2-1 Izabelense: RSSSF 2005-12-03, ogol 2006-12-03; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 1-1 Tiradentes-PA: RSSSF 2005-12-03, ogol 2006-12-03; fica a do ogol
- ano errado na data da RSSSF — Águia 2-1 Vênus-PA: RSSSF 2005-12-04, ogol 2006-12-04; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 1-1 Tuna Luso: RSSSF 2005-12-07, ogol 2006-12-07; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 4-3 Vênus-PA: RSSSF 2005-12-07, ogol 2006-12-07; fica a do ogol
- ano errado na data da RSSSF — Águia 2-0 Tiradentes-PA: RSSSF 2005-12-07, ogol 2006-12-07; fica a do ogol
- ano errado na data da RSSSF — Castanhal 4-1 Pedreira-PA: RSSSF 2005-12-07, ogol 2006-12-07; fica a do ogol
- ano errado na data da RSSSF — Izabelense 0-1 Sport Belém: RSSSF 2005-12-08, ogol 2006-12-08; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 0-1 Bragantino-PA: RSSSF 2005-12-10, ogol 2006-12-10; fica a do ogol
- ano errado na data da RSSSF — Águia 1-0 Sport Belém: RSSSF 2005-12-10, ogol 2006-12-10; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 0-4 Tuna Luso: RSSSF 2005-12-10, ogol 2006-12-10; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-3 Castanhal: RSSSF 2005-12-10, ogol 2006-12-10; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 4-2 Izabelense: RSSSF 2005-12-11, ogol 2006-12-11; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 0-1 Pedreira-PA: RSSSF 2005-12-14, ogol 2006-12-14; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 0-0 Vênus-PA: RSSSF 2005-12-14, ogol 2006-12-14; fica a do ogol
- ano errado na data da RSSSF — Águia 3-2 Izabelense: RSSSF 2005-12-14, ogol 2006-12-14; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-0 Sport Belém: RSSSF 2005-12-15, ogol 2006-12-15; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 0-3 Castanhal: RSSSF 2005-12-18, ogol 2006-12-18; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 4-2 Tiradentes-PA: RSSSF 2005-12-18, ogol 2006-12-18; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 2-1 Izabelense: RSSSF 2005-12-18, ogol 2006-12-18; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 2-1 Sport Belém: RSSSF 2005-12-18, ogol 2006-12-18; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 3-3 Vênus-PA: RSSSF 2005-12-21, ogol 2006-12-21; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 0-2 Águia: RSSSF 2005-12-21, ogol 2006-12-21; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 0-0 Pedreira-PA: RSSSF 2005-12-21, ogol 2006-12-21; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 2-2 Castanhal: RSSSF 2005-12-21, ogol 2006-12-21; fica a do ogol
- ano errado na data da RSSSF — Izabelense 1-2 Ananindeua: RSSSF 2005-12-21, ogol 2006-12-21; fica a do ogol
- ano errado na data da RSSSF — Izabelense 2-2 Tiradentes-PA: RSSSF 2005-12-28, ogol 2006-12-28; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 1-1 Águia: RSSSF 2005-12-28, ogol 2006-12-28; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-2 Tuna Luso: RSSSF 2005-12-28, ogol 2006-12-28; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 2-4 Vênus-PA: RSSSF 2005-12-28, ogol 2006-12-28; fica a do ogol
- ano errado na data da RSSSF — Castanhal 2-1 Bragantino-PA: RSSSF 2005-12-28, ogol 2006-12-28; fica a do ogol
- jogo só no ogol, incluído em First Stage (Preliminary): São Raimundo-PA 3-2 Vênus-PA (2006-03-15)
- jogo só no ogol, incluído em First Stage (Preliminary): Remo 1-0 Ananindeua (2006-03-19)
- jogo só no ogol, incluído em First Stage (Preliminary): Castanhal 2-1 Águia (2006-03-19)
- jogo só no ogol, incluído em First Stage (Preliminary): São Raimundo-PA 0-3 Remo (2006-03-26)
- jogo só no ogol, incluído em First Stage (Preliminary): Remo 0-0 Paysandu (2006-07-21)
- jogo só no ogol, incluído em First Stage (Preliminary): Águia 0-2 Ananindeua (2006-12-18)
- só na RSSSF (não achado no ogol): Águia 0-1 Ananindeua (2006-01-22)
- vencedor da final pelos jogos (Ananindeua) diferente do campeão oficial (Paysandu); fica o oficial

### 2007

- tabela publicada x jogos — Segunda fase / -: Tuna Luso tabela [9, 5, 3, 1, 10, 4] jogos [18, 10, 4, 4, 23, 14] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / -: Abaeté tabela [9, 3, 5, 1, 10, 9] jogos [18, 7, 8, 3, 23, 17] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / -: Águia tabela [9, 4, 1, 4, 12, 9] jogos [17, 6, 4, 7, 25, 19] — a tabela conta 9 jogos e as fontes trazem 17
- tabela publicada x jogos — Segunda fase / -: Bragantino-PA tabela [9, 2, 2, 5, 6, 14] jogos [18, 7, 5, 6, 19, 20] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / -: Pedreira-PA tabela [9, 1, 2, 6, 6, 14] jogos [17, 5, 2, 10, 14, 21] — a tabela conta 9 jogos e as fontes trazem 17
- tabela publicada x jogos — Segunda fase / -: Vênus-PA tabela [9, 0, 2, 7, 9, 24] jogos [18, 3, 7, 8, 15, 29] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / -: Remo tabela [9, 7, 2, 0, 23, 10] jogos [12, 9, 3, 0, 27, 11] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / -: Ananindeua tabela [9, 4, 5, 0, 18, 10] jogos [12, 5, 5, 2, 20, 17] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [9, 5, 1, 3, 14, 10] jogos [12, 6, 1, 5, 20, 14] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / -: Abaeté tabela [9, 4, 2, 3, 15, 13] jogos [10, 4, 2, 4, 15, 14] — a tabela conta 9 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / -: Tuna Luso tabela [9, 0, 6, 3, 7, 15] jogos [11, 1, 7, 3, 9, 16] — a tabela conta 9 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase final / -: Águia tabela [27, 10, 8, 9, 41, 31] jogos [26, 9, 8, 9, 39, 31] — a tabela conta 27 jogos e as fontes trazem 26
- tabela publicada x jogos — Fase final / -: Pedreira-PA tabela [27, 5, 5, 17, 20, 45] jogos [26, 5, 5, 16, 20, 43] — a tabela conta 27 jogos e as fontes trazem 26
- mando invertido no ogol — RSSSF Paysandu 0-2 Remo, ogol Remo 2-0 Paysandu (2007-04-22); fica a RSSSF
- placar diferente no ogol — Vênus-PA x Bragantino-PA (2007-01-17): RSSSF 0-2, ogol 1-2; fica o da RSSSF
- placar diferente no ogol — Águia x Bragantino-PA (2007-01-24): RSSSF 0-1, ogol 2-0; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 3 jogos (ex.: Águia x Pedreira-PA, ogol 2007-01-31); fica a do ogol
- ano errado na data da RSSSF — Vila Rica 1-1 Bragantino-PA: RSSSF 2006-12-02, ogol 2007-12-02; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 1-0 Tuna Luso: RSSSF 2006-12-03, ogol 2007-12-03; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 1-0 Sport Belém: RSSSF 2006-12-03, ogol 2007-12-03; fica a do ogol
- ano errado na data da RSSSF — Abaeté 0-0 Vênus-PA: RSSSF 2006-12-03, ogol 2007-12-03; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 1-0 Tiradentes-PA: RSSSF 2006-12-05, ogol 2007-12-05; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 4-1 Abaeté: RSSSF 2006-12-06, ogol 2007-12-06; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 2-1 Pedreira-PA: RSSSF 2006-12-06, ogol 2007-12-06; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 0-0 Águia: RSSSF 2006-12-06, ogol 2007-12-06; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 0-0 Tuna Luso: RSSSF 2006-12-06, ogol 2007-12-06; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 1-0 Águia: RSSSF 2006-12-09, ogol 2007-12-09; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 0-1 Vila Rica: RSSSF 2006-12-09, ogol 2007-12-09; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 1-0 Sport Belém: RSSSF 2006-12-09, ogol 2007-12-09; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 2-1 Bragantino-PA: RSSSF 2006-12-10, ogol 2007-12-10; fica a do ogol
- ano errado na data da RSSSF — Abaeté 2-1 Tiradentes-PA: RSSSF 2006-12-10, ogol 2007-12-10; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 2-0 Tuna Luso: RSSSF 2006-12-13, ogol 2007-12-13; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 1-1 Tiradentes-PA: RSSSF 2006-12-13, ogol 2007-12-13; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 2-1 Águia: RSSSF 2006-12-13, ogol 2007-12-13; fica a do ogol
- ano errado na data da RSSSF — Abaeté 2-0 São Raimundo-PA: RSSSF 2006-12-13, ogol 2007-12-13; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 0-0 Vênus-PA: RSSSF 2006-12-14, ogol 2007-12-14; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 2-5 Tuna Luso: RSSSF 2006-12-17, ogol 2007-12-17; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 2-0 São Raimundo-PA: RSSSF 2006-12-17, ogol 2007-12-17; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 1-0 Sport Belém: RSSSF 2006-12-17, ogol 2007-12-17; fica a do ogol
- ano errado na data da RSSSF — Águia 2-2 Abaeté: RSSSF 2006-12-17, ogol 2007-12-17; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 1-1 Vênus-PA: RSSSF 2006-12-20, ogol 2007-12-20; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-0 São Raimundo-PA: RSSSF 2006-12-20, ogol 2007-12-20; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 0-1 Pedreira-PA: RSSSF 2006-12-20, ogol 2007-12-20; fica a do ogol
- ano errado na data da RSSSF — Abaeté 4-0 Vila Rica: RSSSF 2006-12-20, ogol 2007-12-20; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-0 Abaeté: RSSSF 2006-12-23, ogol 2007-12-23; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 1-1 Águia: RSSSF 2006-12-23, ogol 2007-12-23; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 2-1 Tiradentes-PA: RSSSF 2006-12-23, ogol 2007-12-23; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 0-3 Bragantino-PA: RSSSF 2006-12-23, ogol 2007-12-23; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 1-0 Vila Rica: RSSSF 2006-12-23, ogol 2007-12-23; fica a do ogol
- jogo só no ogol, incluído em 1st Phase: Águia 2-0 Pedreira-PA (2007-12-03)
- jogo só no ogol, incluído em 1st Phase: Vênus-PA 0-2 Bragantino-PA (2007-12-17)
- jogo só no ogol, incluído em 1st Phase: Águia 0-1 Bragantino-PA (2007-12-20)
- só na RSSSF (não achado no ogol): Vênus-PA 1-2 Bragantino-PA (2007-01-17)
- só na RSSSF (não achado no ogol): Águia 2-0 Bragantino-PA (2007-01-24)
- só na RSSSF (não achado no ogol): Águia 2-0 Pedreira-PA (2007-01-31)
- 1 jogo(s) repetido(s) tirado(s) (o mesmo jogo duas vezes)

### 2008

- tabela publicada x jogos — Primeira fase / -: Paysandu tabela [9, 7, 0, 2, 19, 7] jogos [18, 13, 1, 4, 43, 21] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Ananindeua tabela [9, 6, 0, 3, 14, 8] jogos [18, 11, 2, 5, 31, 19] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Castanhal tabela [9, 5, 3, 1, 14, 8] jogos [18, 9, 6, 3, 36, 28] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Águia tabela [9, 5, 1, 3, 16, 7] jogos [18, 7, 2, 9, 27, 21] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Vila Rica tabela [9, 5, 1, 3, 17, 11] jogos [18, 8, 2, 8, 29, 28] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Tiradentes-PA tabela [9, 4, 2, 3, 12, 13] jogos [18, 6, 5, 7, 26, 27] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Remo tabela [9, 3, 2, 4, 6, 6] jogos [18, 10, 3, 5, 28, 15] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Tuna Luso tabela [9, 2, 2, 5, 8, 15] jogos [18, 4, 4, 10, 19, 36] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Pedreira-PA tabela [9, 2, 1, 6, 9, 23] jogos [18, 3, 1, 14, 19, 52] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: São Raimundo-PA tabela [9, 0, 0, 9, 9, 25] jogos [18, 5, 2, 11, 26, 37] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Castanhal tabela [9, 5, 3, 1, 14, 8] jogos [17, 9, 5, 3, 27, 18] — a tabela conta 9 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Águia tabela [9, 5, 1, 3, 16, 7] jogos [17, 9, 4, 4, 29, 13] — a tabela conta 9 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Vila Rica tabela [9, 5, 1, 3, 17, 11] jogos [17, 11, 3, 3, 34, 17] — a tabela conta 9 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Tiradentes-PA tabela [9, 4, 2, 3, 12, 13] jogos [17, 7, 5, 5, 23, 22] — a tabela conta 9 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Pedreira-PA tabela [9, 2, 1, 6, 9, 23] jogos [17, 5, 3, 9, 21, 35] — a tabela conta 9 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: São Raimundo-PA tabela [9, 0, 0, 9, 9, 25] jogos [17, 4, 1, 12, 28, 42] — a tabela conta 9 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Remo tabela [9, 7, 1, 1, 22, 9] jogos [18, 10, 3, 5, 28, 15] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Paysandu tabela [9, 6, 1, 2, 24, 14] jogos [18, 13, 1, 4, 43, 21] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Ananindeua tabela [9, 5, 2, 2, 17, 11] jogos [18, 11, 2, 5, 31, 19] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: São Raimundo-PA tabela [9, 5, 2, 2, 17, 12] jogos [18, 5, 2, 11, 26, 37] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Castanhal tabela [9, 4, 3, 2, 22, 19] jogos [18, 9, 6, 3, 36, 28] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Vila Rica tabela [9, 3, 1, 5, 12, 17] jogos [18, 8, 2, 8, 29, 28] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Tiradentes-PA tabela [9, 2, 3, 4, 14, 14] jogos [18, 6, 5, 7, 26, 27] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Tuna Luso tabela [9, 2, 2, 5, 11, 21] jogos [18, 4, 4, 10, 19, 36] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Águia tabela [9, 2, 1, 6, 11, 14] jogos [18, 7, 2, 9, 27, 21] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Pedreira-PA tabela [9, 1, 0, 8, 10, 29] jogos [18, 3, 1, 14, 19, 52] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Remo tabela [9, 7, 1, 1, 22, 9] jogos [18, 10, 3, 5, 28, 15] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Paysandu tabela [9, 6, 1, 2, 24, 14] jogos [18, 13, 1, 4, 43, 21] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Ananindeua tabela [9, 5, 2, 2, 17, 11] jogos [18, 11, 2, 5, 31, 19] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: São Raimundo-PA tabela [9, 5, 2, 2, 17, 12] jogos [18, 5, 2, 11, 26, 37] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Castanhal tabela [9, 4, 3, 2, 22, 19] jogos [18, 9, 6, 3, 36, 28] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Vila Rica tabela [9, 3, 1, 5, 12, 17] jogos [18, 8, 2, 8, 29, 28] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Tiradentes-PA tabela [9, 2, 3, 4, 14, 14] jogos [18, 6, 5, 7, 26, 27] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Tuna Luso tabela [9, 2, 2, 5, 11, 21] jogos [18, 4, 4, 10, 19, 36] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Águia tabela [9, 2, 1, 6, 11, 14] jogos [18, 7, 2, 9, 27, 21] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Pedreira-PA tabela [9, 1, 0, 8, 10, 29] jogos [18, 3, 1, 14, 19, 52] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Fase final / -: Águia tabela [20, 8, 3, 9, 31, 24] jogos [30, 12, 7, 11, 46, 33] — a tabela conta 20 jogos e as fontes trazem 30
- tabela publicada x jogos — Fase final / -: Castanhal tabela [19, 9, 7, 3, 37, 28] jogos [27, 13, 9, 5, 50, 38] — a tabela conta 19 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase final / -: Vila Rica tabela [18, 8, 2, 8, 29, 28] jogos [26, 14, 4, 8, 46, 34] — a tabela conta 18 jogos e as fontes trazem 26
- tabela publicada x jogos — Fase final / -: Tiradentes-PA tabela [18, 6, 5, 7, 26, 27] jogos [26, 9, 8, 9, 37, 36] — a tabela conta 18 jogos e as fontes trazem 26
- tabela publicada x jogos — Fase final / -: São Raimundo-PA tabela [19, 5, 3, 11, 27, 38] jogos [27, 9, 4, 14, 46, 55] — a tabela conta 19 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase final / -: Pedreira-PA tabela [18, 3, 1, 14, 19, 52] jogos [26, 6, 3, 17, 31, 64] — a tabela conta 18 jogos e as fontes trazem 26
- mando invertido no ogol — RSSSF Pedreira-PA 0-1 Castanhal, ogol Castanhal 1-0 Pedreira-PA (2008-03-02); fica a RSSSF
- mando invertido no ogol — RSSSF Ananindeua 2-2 Águia, ogol Águia 2-2 Ananindeua (2008-04-06); fica a RSSSF
- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Tiradentes-PA x Pedreira-PA na First Phase sempre na mesma ordem) — ogol Pedreira-PA 0-3 Tiradentes-PA (2008-05-17)
- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Ananindeua x Paysandu na First Phase sempre na mesma ordem) — ogol Paysandu 1-3 Ananindeua (2008-05-18)
- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Castanhal x São Raimundo-PA na First Phase sempre na mesma ordem) — ogol São Raimundo-PA 3-3 Castanhal (2008-05-18)
- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Paysandu x Pedreira-PA na First Phase sempre na mesma ordem) — ogol Pedreira-PA 1-6 Paysandu (2008-05-25)
- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Vila Rica x São Raimundo-PA na First Phase sempre na mesma ordem) — ogol São Raimundo-PA 1-0 Vila Rica (2008-05-25)
- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Pedreira-PA x Ananindeua na First Phase sempre na mesma ordem) — ogol Ananindeua 4-2 Pedreira-PA (2008-05-31)
- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Águia x São Raimundo-PA na First Phase sempre na mesma ordem) — ogol São Raimundo-PA 2-1 Águia (2008-06-01)
- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Pedreira-PA x São Raimundo-PA na First Phase sempre na mesma ordem) — ogol São Raimundo-PA 3-0 Pedreira-PA (2008-06-07)
- mando invertido no ogol — RSSSF Paysandu 2-3 Remo, ogol Remo 3-2 Paysandu (2008-06-22); fica a RSSSF

### 2009

- tabela publicada x jogos — Segunda fase / -: São Raimundo-PA tabela [7, 4, 1, 2, 13, 7] jogos [16, 8, 3, 5, 25, 19] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Castanhal tabela [7, 3, 1, 3, 12, 11] jogos [16, 9, 4, 3, 27, 15] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Vila Rica tabela [7, 2, 2, 3, 9, 10] jogos [16, 7, 4, 5, 20, 15] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Carajás tabela [7, 1, 1, 5, 7, 19] jogos [16, 5, 4, 7, 24, 26] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: São Raimundo-PA tabela [7, 5, 1, 1, 14, 8] jogos [31, 16, 6, 9, 52, 46] — a tabela conta 7 jogos e as fontes trazem 31
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [7, 5, 1, 1, 13, 9] jogos [20, 14, 3, 3, 52, 29] — a tabela conta 7 jogos e as fontes trazem 20
- tabela publicada x jogos — Segunda fase / -: Remo tabela [7, 4, 2, 1, 16, 7] jogos [18, 8, 6, 4, 33, 25] — a tabela conta 7 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / -: Águia tabela [7, 4, 2, 1, 15, 10] jogos [15, 7, 3, 5, 29, 25] — a tabela conta 7 jogos e as fontes trazem 15
- tabela publicada x jogos — Segunda fase / -: Vila Rica tabela [7, 2, 1, 4, 7, 10] jogos [23, 9, 5, 9, 27, 25] — a tabela conta 7 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Castanhal tabela [7, 2, 0, 5, 9, 16] jogos [24, 11, 4, 9, 40, 37] — a tabela conta 7 jogos e as fontes trazem 24
- tabela publicada x jogos — Segunda fase / -: Carajás tabela [7, 1, 2, 4, 12, 15] jogos [23, 6, 6, 11, 36, 41] — a tabela conta 7 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Ananindeua tabela [7, 0, 1, 6, 7, 18] jogos [14, 1, 3, 10, 16, 30] — a tabela conta 7 jogos e as fontes trazem 14
- mando invertido no ogol — RSSSF São Raimundo-PA 1-6 Paysandu, ogol Paysandu 6-1 São Raimundo-PA (2009-05-03); fica a RSSSF
- mando invertido no ogol — RSSSF Paysandu 3-2 São Raimundo-PA, ogol São Raimundo-PA 2-3 Paysandu (2009-05-10); fica a RSSSF

### 2010

- tabela publicada x jogos — Segunda fase / -: Independente Tucuruí tabela [7, 4, 1, 2, 15, 11] jogos [16, 8, 4, 4, 27, 20] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Santa Rosa tabela [7, 2, 2, 3, 5, 9] jogos [16, 6, 6, 4, 19, 18] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Cametá tabela [7, 1, 4, 2, 6, 7] jogos [16, 7, 7, 2, 27, 12] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Ananindeua tabela [7, 2, 0, 5, 10, 20] jogos [16, 7, 1, 8, 25, 34] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Águia tabela [7, 5, 1, 1, 10, 9] jogos [19, 9, 4, 6, 32, 30] — a tabela conta 7 jogos e as fontes trazem 19
- tabela publicada x jogos — Segunda fase / -: Remo tabela [7, 4, 2, 1, 14, 11] jogos [20, 10, 7, 3, 46, 34] — a tabela conta 7 jogos e as fontes trazem 20
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [7, 4, 1, 2, 20, 11] jogos [20, 9, 7, 4, 44, 30] — a tabela conta 7 jogos e as fontes trazem 20
- tabela publicada x jogos — Segunda fase / -: Cametá tabela [7, 4, 1, 2, 15, 10] jogos [24, 11, 8, 5, 42, 24] — a tabela conta 7 jogos e as fontes trazem 24
- tabela publicada x jogos — Segunda fase / -: São Raimundo-PA tabela [7, 2, 2, 3, 10, 13] jogos [15, 4, 5, 6, 20, 24] — a tabela conta 7 jogos e as fontes trazem 15
- tabela publicada x jogos — Segunda fase / -: Independente Tucuruí tabela [7, 1, 4, 2, 13, 15] jogos [24, 9, 8, 7, 41, 37] — a tabela conta 7 jogos e as fontes trazem 24
- tabela publicada x jogos — Segunda fase / -: Ananindeua tabela [7, 2, 0, 5, 12, 17] jogos [23, 9, 1, 13, 37, 51] — a tabela conta 7 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Santa Rosa tabela [7, 0, 1, 6, 8, 16] jogos [23, 6, 7, 10, 27, 34] — a tabela conta 7 jogos e as fontes trazem 23
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ananindeua
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cametá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Castanhal
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paysandu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Remo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Rosa
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sport Belém
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Time Negra
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tuna Luso
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vila Rica
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Águia
- Ananindeua — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ananindeua)
- Cametá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cametá)
- Castanhal — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Castanhal)
- Paysandu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paysandu)
- Remo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Remo)
- Santa Rosa — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santa Rosa)
- Sport Belém — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sport Belém)
- Time Negra — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Carajás)
- Tuna Luso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Tuna Luso)
- Vila Rica — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vila Rica)
- Águia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Águia)

### 2011

- tabela publicada x jogos — Segunda fase / -: Tuna Luso tabela [7, 1, 5, 1, 7, 8] jogos [14, 6, 5, 3, 18, 15] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Castanhal tabela [7, 1, 3, 3, 9, 14] jogos [14, 5, 5, 4, 26, 22] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Independente Tucuruí tabela [7, 5, 0, 2, 13, 8] jogos [22, 10, 4, 8, 40, 33] — a tabela conta 7 jogos e as fontes trazem 22
- tabela publicada x jogos — Segunda fase / -: Cametá tabela [7, 5, 0, 2, 11, 8] jogos [22, 9, 4, 9, 46, 43] — a tabela conta 7 jogos e as fontes trazem 22
- tabela publicada x jogos — Segunda fase / -: São Raimundo-PA tabela [7, 4, 1, 2, 14, 8] jogos [16, 6, 4, 6, 26, 27] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Remo tabela [7, 4, 1, 2, 13, 9] jogos [18, 10, 4, 4, 30, 21] — a tabela conta 7 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [7, 2, 2, 3, 10, 11] jogos [20, 10, 5, 5, 47, 38] — a tabela conta 7 jogos e as fontes trazem 20
- tabela publicada x jogos — Segunda fase / -: Águia tabela [7, 2, 1, 4, 9, 12] jogos [14, 3, 4, 7, 18, 25] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Castanhal tabela [7, 1, 2, 4, 3, 7] jogos [21, 6, 7, 8, 29, 29] — a tabela conta 7 jogos e as fontes trazem 21
- tabela publicada x jogos — Segunda fase / -: Tuna Luso tabela [7, 1, 1, 5, 6, 16] jogos [21, 7, 6, 8, 24, 31] — a tabela conta 7 jogos e as fontes trazem 21

### 2012

- tabela publicada x jogos — 3º Turno / -: Remo tabela [7, 4, 3, 0, 14, 6] jogos [8, 4, 4, 0, 15, 7] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — 3º Turno / -: Águia tabela [7, 3, 2, 2, 12, 11] jogos [8, 3, 3, 2, 14, 13] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — 3º Turno / -: São Francisco-PA tabela [7, 3, 1, 3, 15, 14] jogos [9, 3, 3, 3, 18, 17] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — 3º Turno / -: Remo tabela [7, 4, 3, 0, 14, 6] jogos [8, 4, 4, 0, 15, 7] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — 3º Turno / -: Águia tabela [7, 3, 2, 2, 12, 11] jogos [8, 3, 3, 2, 14, 13] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — 3º Turno / -: São Francisco-PA tabela [7, 3, 1, 3, 15, 14] jogos [9, 3, 3, 3, 18, 17] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: Águia tabela [22, 10, 4, 8, 32, 31] jogos [23, 10, 5, 8, 34, 33] — a tabela conta 22 jogos e as fontes trazem 23
- tabela publicada x jogos — Fase final / -: São Francisco-PA tabela [23, 9, 7, 7, 37, 33] jogos [24, 9, 8, 7, 39, 35] — a tabela conta 23 jogos e as fontes trazem 24
- placar diferente no ogol — São Francisco-PA x Águia (2012-03-28): RSSSF 2-2, ogol 1-2; fica o da RSSSF
- placar corrigido pelo ogol — Paysandu x Águia (2012-04-14): RSSSF 1-0, ogol 1-1; fica o do ogol, que fecha com a tabela publicada
- data diferente entre RSSSF e ogol (mais de 3 dias) em 2 jogos (ex.: São Francisco-PA x Remo, ogol 2012-04-08); fica a do ogol
- jogo só no ogol, incluído em 3. Turno - First Phase:: São Raimundo-PA 1-1 Remo (2012-03-04)
- jogo só no ogol, incluído em 3. Turno - First Phase:: São Raimundo-PA 2-2 Águia (2012-03-11)
- só na RSSSF (não achado no ogol): São Francisco-PA 1-2 Águia (2012-03-28)
- só na RSSSF (não achado no ogol): São Francisco-PA 1-1 Remo (2012-04-08)
- 1 jogo(s) repetido(s) tirado(s) (o mesmo jogo duas vezes)

### 2013

- tabela publicada x jogos — Segunda fase / -: Paragominas tabela [7, 3, 2, 2, 11, 10] jogos [12, 6, 3, 3, 20, 17] — a tabela conta 7 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / -: Santa Cruz-PA tabela [7, 2, 1, 4, 6, 9] jogos [12, 7, 1, 4, 22, 15] — a tabela conta 7 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / -: Paragominas tabela [7, 5, 0, 2, 15, 11] jogos [27, 13, 5, 9, 43, 42] — a tabela conta 7 jogos e as fontes trazem 27
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [7, 4, 3, 0, 16, 7] jogos [22, 14, 5, 3, 52, 25] — a tabela conta 7 jogos e as fontes trazem 22
- tabela publicada x jogos — Segunda fase / -: Remo tabela [7, 4, 0, 3, 10, 10] jogos [22, 14, 3, 5, 37, 28] — a tabela conta 7 jogos e as fontes trazem 22
- tabela publicada x jogos — Segunda fase / -: Tuna Luso tabela [7, 3, 1, 3, 13, 10] jogos [16, 3, 3, 10, 15, 23] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Santa Cruz-PA tabela [7, 3, 1, 3, 9, 12] jogos [19, 10, 2, 7, 31, 24] — a tabela conta 7 jogos e as fontes trazem 19
- tabela publicada x jogos — Segunda fase / -: Cametá tabela [7, 1, 4, 2, 10, 13] jogos [14, 3, 5, 6, 16, 20] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Águia tabela [7, 1, 2, 4, 10, 15] jogos [14, 2, 5, 7, 17, 27] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: São Francisco-PA tabela [7, 1, 1, 5, 9, 14] jogos [16, 4, 3, 9, 24, 34] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Fase final / -: Paysandu tabela [22, 14, 5, 3, 55, 25] jogos [22, 14, 5, 3, 52, 25] — placar diverge entre RSSSF e ogol em Santa Cruz-PA x Paysandu (None-None x 0-3) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: Santa Cruz-PA tabela [19, 10, 2, 7, 31, 27] jogos [19, 10, 2, 7, 31, 24] — placar diverge entre RSSSF e ogol em Santa Cruz-PA x Paysandu (None-None x 0-3) e nenhuma das versões fecha com a tabela; fica a RSSSF
- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Paysandu x Remo na 1st Phase sempre na mesma ordem) — ogol Remo 1-1 Paysandu (2013-02-24)
- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Remo x Paysandu na 1st Phase sempre na mesma ordem) — ogol Paysandu 2-1 Remo (2013-03-03)
- placar diferente no ogol — Remo x Paragominas (2013-05-01): RSSSF 1-0, ogol 1-1; fica o da RSSSF

### 2014

- tabela publicada x jogos — Segunda fase / -: Independente Tucuruí tabela [7, 1, 5, 1, 5, 6] jogos [14, 6, 5, 3, 17, 15] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Gavião Kyikatejê tabela [7, 0, 5, 2, 6, 11] jogos [14, 4, 8, 2, 15, 14] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [7, 4, 3, 0, 15, 6] jogos [24, 11, 10, 3, 47, 27] — a tabela conta 7 jogos e as fontes trazem 24
- tabela publicada x jogos — Segunda fase / -: Remo tabela [7, 3, 4, 0, 13, 8] jogos [24, 11, 9, 4, 45, 27] — a tabela conta 7 jogos e as fontes trazem 24
- tabela publicada x jogos — Segunda fase / -: Independente Tucuruí tabela [7, 4, 0, 3, 10, 10] jogos [23, 11, 5, 7, 30, 29] — a tabela conta 7 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: São Francisco-PA tabela [7, 3, 2, 2, 11, 9] jogos [16, 4, 7, 5, 17, 24] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Cametá tabela [7, 2, 3, 2, 9, 12] jogos [16, 5, 5, 6, 17, 23] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Paragominas tabela [7, 2, 0, 5, 8, 12] jogos [16, 4, 6, 6, 20, 23] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Santa Cruz-PA tabela [7, 1, 3, 3, 12, 16] jogos [14, 1, 6, 7, 19, 29] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Gavião Kyikatejê tabela [7, 0, 3, 4, 8, 13] jogos [21, 4, 11, 6, 23, 27] — a tabela conta 7 jogos e as fontes trazem 21

### 2015

- tabela publicada x jogos — Segunda fase / -: Parauapebas tabela [4, 3, 0, 1, 6, 3] jogos [18, 8, 7, 3, 24, 12] — a tabela conta 4 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / Grupo A: Castanhal tabela [4, 0, 1, 3, 3, 8] jogos [9, 1, 5, 3, 10, 12] — a tabela conta 4 jogos e as fontes trazem 9
- tabela publicada x jogos — Segunda fase / Grupo B: Tapajós tabela [4, 2, 1, 1, 5, 4] jogos [10, 4, 4, 2, 10, 11] — a tabela conta 4 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo B: Gavião Kyikatejê tabela [4, 1, 1, 2, 3, 8] jogos [9, 2, 5, 2, 7, 11] — a tabela conta 4 jogos e as fontes trazem 9
- tabela publicada x jogos — Segunda fase / Grupo A: Remo tabela [5, 3, 1, 1, 10, 9] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo A: Parauapebas tabela [5, 2, 2, 1, 9, 6] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo A: Independente Tucuruí tabela [5, 2, 1, 2, 6, 7] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo A: São Francisco-PA tabela [5, 2, 1, 2, 9, 16] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo A: Castanhal tabela [5, 1, 2, 2, 6, 9] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo B: Paysandu tabela [5, 3, 0, 2, 14, 6] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo B: Paragominas tabela [5, 2, 2, 1, 7, 3] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo B: Cametá tabela [5, 2, 1, 2, 8, 9] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo B: Tapajós tabela [5, 1, 1, 3, 11, 12] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo B: Gavião Kyikatejê tabela [5, 0, 3, 2, 7, 10] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- data diferente entre RSSSF e ogol (mais de 3 dias) em 4 jogos (ex.: Castanhal x Parauapebas, ogol 2015-03-17); fica a do ogol

### 2016

- tabela publicada x jogos — Primeira fase / Grupo A1: São Francisco-PA tabela [4, 2, 1, 1, 5, 3] jogos [5, 3, 1, 1, 8, 3] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo A1: Cametá tabela [4, 1, 0, 3, 4, 7] jogos [5, 1, 0, 4, 4, 10] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo A2: Paysandu tabela [4, 4, 0, 0, 13, 3] jogos [6, 5, 1, 0, 14, 3] — a tabela conta 4 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / Grupo A2: Independente Tucuruí tabela [4, 2, 1, 1, 7, 6] jogos [9, 3, 4, 2, 12, 9] — a tabela conta 4 jogos e as fontes trazem 9
- tabela publicada x jogos — Primeira fase / Grupo A2: São Raimundo-PA tabela [4, 1, 2, 1, 9, 11] jogos [9, 4, 3, 2, 17, 16] — a tabela conta 4 jogos e as fontes trazem 9
- tabela publicada x jogos — Primeira fase / Grupo A2: Paragominas tabela [4, 1, 0, 3, 6, 10] jogos [9, 4, 1, 4, 13, 14] — a tabela conta 4 jogos e as fontes trazem 9
- tabela publicada x jogos — Primeira fase / Grupo A2: Tapajós tabela [4, 0, 1, 3, 5, 10] jogos [9, 2, 2, 5, 9, 15] — a tabela conta 4 jogos e as fontes trazem 9
- adversário diferente no ogol — RSSSF Remo 1-1 Parauapebas, ogol Remo 1-1 Independente Tucuruí (2016-02-27); fica a RSSSF
- jogo só no ogol, incluído em Stage semifinals: Remo 1-1 Paysandu (2016-03-06)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: Paysandu 0-0 São Francisco-PA (2016-03-12)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: Independente Tucuruí 0-0 Parauapebas (2016-03-12)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: São Raimundo-PA 3-1 Águia (2016-03-12)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: Paragominas 1-1 Remo (2016-03-13)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: Cametá 2-0 Tapajós (2016-03-16)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: São Francisco-PA 1-2 Paragominas (2016-03-17)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: Remo 1-1 Independente Tucuruí (2016-03-19)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: Águia 0-0 Tapajós (2016-03-19)
- jogo só no ogol, incluído em Stage semifinals: Parauapebas 1-1 Paysandu (2016-03-20)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: São Raimundo-PA 2-1 Cametá (2016-03-20)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: São Francisco-PA 2-1 São Raimundo-PA (2016-03-26)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: Paragominas 0-1 Parauapebas (2016-03-26)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: Independente Tucuruí 3-0 Águia (2016-03-27)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: Tapajós 1-0 Remo (2016-03-27)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: Paysandu 1-0 Cametá (2016-03-31)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: Cametá 1-0 Independente Tucuruí (2016-04-03)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: Parauapebas 0-1 São Raimundo-PA (2016-04-03)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: Paragominas 2-0 Águia (2016-04-03)
- jogo só no ogol, incluído em Stage semifinals: Paysandu 1-1 Remo (2016-04-03)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: Tapajós 0-2 São Francisco-PA (2016-04-03)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: Remo 1-1 São Raimundo-PA (2016-04-10)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: Cametá 1-2 Paragominas (2016-04-10)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: Independente Tucuruí 1-1 São Francisco-PA (2016-04-10)
- jogo só no ogol, incluído em Stage semifinals: Águia 2-2 Paysandu (2016-04-10)
- jogo só no ogol, incluído em Primeira fase / Grupo A2: Parauapebas 1-3 Tapajós (2016-04-10)
- jogo só no ogol, incluído em Semifinal: São Francisco-PA 1-1 Paragominas (2016-04-16)
- jogo só no ogol, incluído em Semifinal: São Raimundo-PA 1-1 Cametá (2016-04-17)
- jogo só no ogol, incluído em First Phase / Group A1: São Francisco-PA 3-0 Cametá (2016-04-24)
- jogo só no ogol, incluído em Final: Paysandu 2-1 São Francisco-PA (2016-05-07)

### 2017

- mando invertido no ogol — RSSSF Paysandu 1-1 Remo, ogol Remo 1-1 Paysandu (2017-04-30); fica a RSSSF
- mando invertido no ogol — RSSSF Remo 1-2 Paysandu, ogol Paysandu 2-1 Remo (2017-05-07); fica a RSSSF

### 2018

- tabela publicada x jogos — Primeira fase / -: Paragominas tabela [10, 3, 2, 5, 3, 12] jogos [10, 2, 5, 3, 12, 12] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada

### 2019

- 1 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência

### 2020

- sem ocorrências

### 2021

- jogo só no ogol, incluído em FIRST STAGE:: Paysandu 2-0 Tuna Luso (2021-04-24)
- jogo só no ogol, incluído em FIRST STAGE:: Castanhal 2-0 Carajás (2021-04-28)
- jogo só no ogol, incluído em FIRST STAGE:: Tuna Luso 5-3 Bragantino-PA (2021-04-28)
- jogo só no ogol, incluído em FIRST STAGE:: Paragominas 0-1 Remo (2021-04-28)
- jogo só no ogol, incluído em FIRST STAGE:: Tapajós 2-1 Gavião Kyikatejê (2021-04-28)
- jogo só no ogol, incluído em FIRST STAGE:: Paysandu 1-0 Águia (2021-04-28)
- jogo só no ogol, incluído em FIRST STAGE:: Itupiranga 0-0 Independente Tucuruí (2021-04-28)
- jogo só no ogol, incluído em Quartas de final: Águia 1-3 Remo (2021-05-01)
- jogo só no ogol, incluído em Quartas de final: Castanhal 1-1 Independente Tucuruí (2021-05-02)
- jogo só no ogol, incluído em Quartas de final: Bragantino-PA 0-0 Paysandu (2021-05-02)
- jogo só no ogol, incluído em Quartas de final: Itupiranga 0-3 Tuna Luso (2021-05-02)
- jogo só no ogol, incluído em Quartas de final: Remo 1-0 Águia (2021-05-04)
- jogo só no ogol, incluído em Quartas de final: Tuna Luso 0-1 Itupiranga (2021-05-05)
- jogo só no ogol, incluído em Quartas de final: Independente Tucuruí 1-2 Castanhal (2021-05-05)
- jogo só no ogol, incluído em Quartas de final: Paysandu 1-0 Bragantino-PA (2021-05-05)
- jogo só no ogol, incluído em Semifinal: Tuna Luso 1-1 Remo (2021-05-09)
- jogo só no ogol, incluído em Semifinal: Castanhal 0-0 Paysandu (2021-05-09)
- jogo só no ogol, incluído em Semifinal: Paysandu 1-1 Castanhal (2021-05-12)
- jogo só no ogol, incluído em Semifinal: Remo 1-1 Tuna Luso (2021-05-12)
- jogo só no ogol, incluído em FIRST STAGE:: Remo 3-0 Castanhal (2021-05-16)
- jogo só no ogol, incluído em Final: Tuna Luso 4-2 Paysandu (2021-05-16)
- jogo só no ogol, incluído em Final: Paysandu 4-1 Tuna Luso (2021-05-23)

### 2022

- jogo só no ogol, incluído em First Stage - Qualifying: Paragominas 1-1 Tapajós (2022-03-06)
- jogo só no ogol, incluído em First Stage - Qualifying: Bragantino-PA 3-2 Independente Tucuruí (2022-03-06)
- jogo só no ogol, incluído em First Stage - Qualifying: Amazônia Independente 1-1 Itupiranga (2022-03-06)
- jogo só no ogol, incluído em First Stage - Qualifying: Tuna Luso 1-0 Caeté (2022-03-06)
- jogo só no ogol, incluído em First Stage - Qualifying: Castanhal 4-0 Paysandu (2022-03-06)
- jogo só no ogol, incluído em First Stage - Qualifying: Remo 1-1 Águia (2022-03-06)

### 2023

- sem ocorrências

### 2024

- sem ocorrências

### 2025

- jogo só no ogol, incluído em Primeira fase / Grupo B: Remo 5-0 São Francisco-PA (2025-01-18)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Castanhal 1-0 Caeté (2025-01-19)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Santa Rosa 1-3 Independente Tucuruí (2025-01-19)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Tuna Luso 2-1 Bragantino-PA (2025-01-19)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Cametá 0-1 Águia (2025-01-19)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Paysandu 4-1 Capitão Poço (2025-01-19)
- jogo só no ogol, incluído em Primeira fase / Grupo B: São Francisco-PA 0-2 Castanhal (2025-01-25)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Capitão Poço 1-1 Cametá (2025-01-25)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Bragantino-PA 1-0 Santa Rosa (2025-01-25)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Independente Tucuruí 1-1 Tuna Luso (2025-01-25)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Águia 2-4 Paysandu (2025-01-25)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Caeté 0-4 Remo (2025-01-26)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Independente Tucuruí 0-4 São Francisco-PA (2025-01-28)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Cametá 2-1 Santa Rosa (2025-01-28)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Paysandu 2-1 Tuna Luso (2025-01-28)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Capitão Poço 0-0 Castanhal (2025-01-29)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Bragantino-PA 2-1 Caeté (2025-01-29)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Águia 0-1 Remo (2025-01-29)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Tuna Luso 3-0 Cametá (2025-02-01)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Caeté 3-0 Independente Tucuruí (2025-02-01)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Castanhal 1-1 Águia (2025-02-02)
- jogo só no ogol, incluído em Primeira fase / Grupo B: São Francisco-PA 1-2 Bragantino-PA (2025-02-02)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Santa Rosa 2-1 Paysandu (2025-02-02)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Remo 2-2 Capitão Poço (2025-02-03)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Santa Rosa 1-1 Castanhal (2025-02-08)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Caeté 0-1 Capitão Poço (2025-02-08)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Independente Tucuruí 0-1 Cametá (2025-02-08)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Bragantino-PA 0-0 Paysandu (2025-02-09)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Tuna Luso 0-3 Remo (2025-02-09)
- jogo só no ogol, incluído em Primeira fase / Grupo C: São Francisco-PA 2-3 Águia (2025-02-10)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Águia 1-0 Caeté (2025-02-15)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Capitão Poço 2-0 São Francisco-PA (2025-02-16)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Cametá 0-2 Bragantino-PA (2025-02-16)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Castanhal 2-2 Tuna Luso (2025-02-16)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Remo 1-0 Santa Rosa (2025-02-16)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Paysandu 1-0 Independente Tucuruí (2025-02-17)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Águia 0-0 Independente Tucuruí (2025-02-22)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Castanhal 3-1 Cametá (2025-02-23)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Capitão Poço 1-1 Bragantino-PA (2025-02-23)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Caeté 0-1 Santa Rosa (2025-02-23)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Remo 1-1 Paysandu (2025-02-23)
- jogo só no ogol, incluído em Primeira fase / Grupo C: São Francisco-PA 2-1 Tuna Luso (2025-02-24)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Bragantino-PA 2-1 Águia (2025-03-02)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Independente Tucuruí 1-1 Capitão Poço (2025-03-02)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Santa Rosa 1-0 São Francisco-PA (2025-03-02)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Cametá 1-0 Remo (2025-03-02)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Tuna Luso 2-1 Caeté (2025-03-02)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Paysandu 2-0 Castanhal (2025-03-02)
- jogo só no ogol, incluído em Quartas de final: Paysandu 2-0 Capitão Poço (2025-03-29)
- jogo só no ogol, incluído em Quartas de final: Bragantino-PA 0-0 Águia (2025-03-29)
- jogo só no ogol, incluído em Quartas de final: Castanhal 3-3 Tuna Luso (2025-03-30)
- jogo só no ogol, incluído em Quartas de final: Remo 2-0 Santa Rosa (2025-03-30)
- jogo só no ogol, incluído em Semifinal: Paysandu 3-1 Águia (2025-04-02)
- jogo só no ogol, incluído em Semifinal: Remo 2-1 Tuna Luso (2025-04-03)
- jogo só no ogol, incluído em Final: Paysandu 2-3 Remo (2025-05-08)
- jogo só no ogol, incluído em Final: Remo 0-1 Paysandu (2025-05-11)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Remo

### 2026

- 6 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência

## Identidade dos clubes

- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.
- Nos anos sem jogos no ogol, o clube é casado pelo nome com o das outras temporadas (importar.NOME_CODIGO e NOME_ANO).
- Clube que o ogol não tem entra pela RSSSF, com código "rs-pa1-<nome>". Nunca com o nome exato de outro clube.

## O que não deu para coletar

- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).
- **Autores dos gols:** só entram quando a soma bate com o placar.
- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;
  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.
