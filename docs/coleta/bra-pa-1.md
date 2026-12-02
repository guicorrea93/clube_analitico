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
| 1908 | RSSSF | 5 | 5 (0) | 17 | 0 | 2 / 0 | União Sportiva | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1910 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1913 | RSSSF | 7 | 20 (0) | 73 | 0 | 2 / 0 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1914 | RSSSF | 8 | 25 (0) | 148 | 17 | 0 / 2 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1915 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1916 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1917 | RSSSF | 7 | 29 (0) | 179 | 0 | 1 / 1 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1918 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1919 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1920 | RSSSF | 7 | 9 (0) | 49 | 0 | 0 / 0 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1921 | RSSSF | 7 | 9 (0) | 49 | 0 | 0 / 0 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1922 | RSSSF | 6 | 9 (0) | 54 | 0 | 0 / 0 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1923 | RSSSF | 6 | 19 (0) | 80 | 0 | 2 / 3 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1924 | RSSSF | 4 | 5 (0) | 12 | 4 | 0 / 1 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1925 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1926 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1927 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1928 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1929 | RSSSF | 5 | 7 (0) | 32 | 0 | 0 / 0 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1930 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1931 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1932 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1933 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1934 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1936 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1937 | RSSSF | 5 | 8 (0) | 50 | 0 | 0 / 0 | Tuna Luso | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1938 | RSSSF | 8 | 13 (0) | 75 | 0 | 0 / 0 | Tuna Luso | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1939 | RSSSF | 8 | 10 (0) | 51 | 0 | 0 / 0 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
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
| 1953 | RSSSF | 5 | 23 (0) | 111 | 0 | 2 / 3 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1954 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1955 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1956 | RSSSF | 6 | 16 (0) | 61 | 0 | 0 / 0 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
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
| 1968 | RSSSF | 6 | 29 (0) | 118 | 0 | 1 / 1 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1969 | RSSSF | 7 | 50 (0) | 162 | 0 | 2 / 0 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1970 | RSSSF | 8 | 42 (0) | 122 | 0 | 0 / 4 | Tuna Luso | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1971 | RSSSF | 8 | 42 (0) | 122 | 0 | 0 / 4 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1972 | RSSSF | 7 | 57 (0) | 113 | 0 | 5 / 3 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1973 | RSSSF | 8 | 45 (0) | 121 | 0 | 1 / 3 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1974 | RSSSF | 9 | 45 (0) | 103 | 0 | 4 / 5 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1975 | RSSSF | 8 | 57 (0) | 176 | 0 | 4 / 5 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1976 | RSSSF | 12 | 64 (0) | 182 | 1 | 9 / 3 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1977 | RSSSF | 14 | 89 (0) | 211 | 0 | 11 / 4 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1978 | RSSSF | 7 | 46 (0) | 142 | 0 | 2 / 3 | Remo | RSSSF (classificação geral publicada) |
| 1979 | RSSSF | 6 | 65 (0) | 220 | 3 | 5 / 6 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1980 | RSSSF | 7 | 71 (0) | 183 | 2 | 9 / 0 | Paysandu | RSSSF (classificação geral publicada) |
| 1981 | RSSSF | 7 | 69 (0) | 182 | 0 | 5 / 4 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1982 | RSSSF | 7 | 82 (0) | 205 | 0 | 6 / 3 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1983 | RSSSF | 8 | 89 (0) | 225 | 1 | 8 / 2 | Tuna Luso | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1984 | RSSSF | 8 | 78 (0) | 195 | 0 | 2 / 2 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1985 | RSSSF | 8 | 71 (0) | 203 | 0 | 8 / 0 | Paysandu | RSSSF (classificação geral publicada) |
| 1986 | RSSSF | 7 | 49 (0) | 104 | 0 | 1 / 4 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1987 | RSSSF | 10 | 119 (0) | 322 | 0 | 8 / 0 | Paysandu | RSSSF (classificação geral publicada) |
| 1988 | RSSSF | 9 | 86 (0) | 203 | 2 | 1 / 4 | Tuna Luso | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1989 | RSSSF | 11 | 114 (0) | 306 | 0 | 0 / 5 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1990 | RSSSF | 10 | 78 (0) | 196 | 0 | 7 / 0 | Remo | RSSSF (classificação geral publicada) |
| 1991 | RSSSF | 9 | 84 (0) | 210 | 0 | 4 / 5 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1992 | RSSSF | 10 | 36 (0) | 81 | 0 | 0 / 0 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1993 | RSSSF | 11 | 72 (0) | 196 | 1 | 12 / 5 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1994 | RSSSF | 8 | 28 (0) | 62 | 0 | 0 / 0 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1995 | RSSSF | 8 | 55 (0) | 151 | 0 | 2 / 0 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1996 | RSSSF | 9 | 84 (0) | 250 | 0 | 1 / 4 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1997 | RSSSF | 9 | 92 (0) | 239 | 0 | 1 / 4 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1998 | RSSSF | 10 | 67 (0) | 160 | 0 | 3 / 6 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 1999 | RSSSF | 12 | 99 (0) | 265 | 227 | 8 / 4 | Remo | RSSSF (classificação geral publicada) |
| 2000 | RSSSF | 12 | 98 (0) | 249 | 0 | 0 / 0 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2001 | RSSSF + ogol | 14 | 120 (120) | 363 | 0 | 2 / 2 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2002 | RSSSF + ogol | 14 | 107 (107) | 289 | 0 | 2 / 0 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2003 | RSSSF + ogol | 14 | 82 (81) | 263 | 197 | 6 / 2 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2004 | RSSSF + ogol | 14 | 105 (102) | 311 | 267 | 1 / 3 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2005 | RSSSF + ogol | 14 | 104 (103) | 297 | 191 | 1 / 6 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2006 | RSSSF + ogol | 14 | 107 (105) | 327 | 208 | 0 / 5 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2007 | RSSSF + ogol | 14 | 147 (143) | 375 | 172 | 2 / 2 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2008 | RSSSF + ogol | 13 | 147 (134) | 467 | 0 | 2 / 5 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2009 | RSSSF + ogol | 14 | 119 (111) | 387 | 190 | 1 / 2 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2010 | RSSSF | 14 | 111 (0) | 342 | 296 | 2 / 2 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2011 | RSSSF + ogol | 14 | 102 (98) | 341 | 63 | 2 / 2 | Independente Tucuruí | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2012 | RSSSF + ogol | 14 | 102 (98) | 280 | 0 | 4 / 3 | Cametá | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2013 | RSSSF + ogol | 12 | 88 (85) | 270 | 28 | 2 / 2 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2014 | RSSSF + ogol | 14 | 107 (98) | 308 | 273 | 1 / 2 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2015 | RSSSF + ogol | 16 | 82 (75) | 214 | 193 | 3 / 5 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2016 | RSSSF + ogol | 10 | 52 (52) | 134 | 72 | 2 / 2 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2017 | RSSSF + ogol | 10 | 58 (58) | 140 | 140 | 6 / 0 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2018 | RSSSF + ogol | 10 | 58 (58) | 146 | 140 | 5 / 1 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2019 | RSSSF + ogol | 10 | 57 (57) | 128 | 128 | 5 / 0 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2020 | RSSSF + ogol | 10 | 56 (56) | 153 | 153 | 4 / 0 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2021 | RSSSF + ogol | 12 | 63 (63) | 161 | 109 | 4 / 0 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2022 | RSSSF + ogol | 12 | 64 (64) | 155 | 139 | 11 / 0 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2023 | RSSSF + ogol | 12 | 64 (64) | 171 | 165 | 11 / 0 | Águia | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2024 | RSSSF + ogol | 12 | 62 (62) | 134 | 131 | 10 / 0 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2025 | ogol | 12 | 56 (56) | 138 | 0 | 0 / 0 | Remo | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |
| 2026 | RSSSF + ogol | 12 | 44 (44) | 94 | 64 | 3 / 0 | Paysandu | calculada (fase alcançada, pontos, vitórias, saldo, gols pró) |

## Conferência e correções, ano a ano

### 1908

- jogo anulado ou cancelado fica de fora: União Esportiva 0-0 Sport Club (1908-11-15) [Cancelled]  (Este jogo foi anulado by Liga por irregularidade)]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Belém FBC
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pará Club
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sporting
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União Sportiva
- Belém FBC — clube que o ogol não tem; entra só pela RSSSF
- Pará Club — clube que o ogol não tem; entra só pela RSSSF
- Sporting — clube que o ogol não tem; entra só pela RSSSF
- União Sportiva — clube que o ogol não tem; entra só pela RSSSF
- vice pela Wikipédia (sem final de dois clubes): Pará Club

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
- vice pela Wikipédia (sem final de dois clubes): Norte Club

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
- vice pela Wikipédia (sem final de dois clubes): Paysandu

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
- vice pela Wikipédia (sem final de dois clubes): Paysandu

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
- vice pela Wikipédia (sem final de dois clubes): Remo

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
- vice pela Wikipédia (sem final de dois clubes): Remo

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

- tabela publicada x jogos — Final / -: Remo tabela [5, 4, 1, 0, 8, 1] jogos [1, 1, 0, 0, 1, 0] — a tabela conta 5 jogos e as fontes trazem 1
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
- vice pela Wikipédia (sem final de dois clubes): União Sportiva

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
- vice pela Wikipédia (sem final de dois clubes): Paysandu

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
- vice pela Wikipédia (sem final de dois clubes): Nacional-PA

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
- vice pela Wikipédia (sem final de dois clubes): Remo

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
- vice pela Wikipédia (sem final de dois clubes): Tuna Luso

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
- vice pela Wikipédia (sem final de dois clubes): Remo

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

- tabela publicada x jogos — Segunda fase / -: Auto Club tabela [4, 2, 0, 2, 4, 17] jogos [4, 2, 0, 2, 7, 17] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [4, 1, 1, 2, 9, 4] jogos [4, 1, 1, 2, 9, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Auto Club tabela [4, 2, 0, 2, 4, 17] jogos [4, 2, 0, 2, 7, 17] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [4, 1, 1, 2, 9, 4] jogos [4, 1, 1, 2, 9, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Paysandu tabela [8, 4, 1, 3, 19, 8] jogos [8, 4, 1, 3, 19, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Auto Club tabela [8, 3, 0, 5, 10, 35] jogos [8, 3, 0, 5, 13, 35] — há jogo do clube sem conferência no ogol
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
- vice pela Wikipédia (sem final de dois clubes): Paysandu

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
- vencedor da final pelos jogos (Tuna Luso) diferente do campeão oficial (Paysandu); fica o oficial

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
- vice pela Wikipédia (sem final de dois clubes): Tuna Luso

### 1973

- tabela publicada x jogos — Primeira fase / -: Júlio César tabela [7, 2, 0, 5, 5, 15] jogos [8, 2, 0, 6, 6, 18] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / -: Sporting-PA tabela [7, 1, 2, 4, 5, 11] jogos [8, 2, 2, 4, 8, 12] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — Segunda fase / -: Remo tabela [5, 3, 2, 0, 7, 2] jogos [6, 3, 2, 1, 7, 3] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [5, 1, 2, 2, 8, 8] jogos [6, 2, 2, 2, 9, 8] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: Remo tabela [5, 3, 2, 0, 7, 2] jogos [6, 3, 2, 1, 7, 3] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [5, 1, 2, 2, 8, 8] jogos [6, 2, 2, 2, 9, 8] — a tabela conta 5 jogos e as fontes trazem 6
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
- vice pela Wikipédia (sem final de dois clubes): Sport Belém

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
- vice pela Wikipédia (sem final de dois clubes): Paysandu

### 1975

- tabela publicada x jogos — 1º Turno / Grupo A: Sporting-PA tabela [7, 3, 0, 4, 10, 20] jogos [8, 3, 0, 5, 11, 22] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — 1º Turno / Grupo A: Sport Belém tabela [7, 1, 2, 4, 7, 11] jogos [8, 2, 2, 4, 9, 12] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — 1º Turno / Grupo A: Sporting-PA tabela [7, 3, 0, 4, 10, 20] jogos [8, 3, 0, 5, 11, 22] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — 1º Turno / Grupo A: Sport Belém tabela [7, 1, 2, 4, 7, 11] jogos [8, 2, 2, 4, 9, 12] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Remo tabela [3, 2, 1, 0, 6, 1] jogos [6, 4, 2, 0, 12, 1] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Paysandu tabela [3, 2, 0, 1, 5, 2] jogos [6, 3, 2, 1, 9, 4] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [3, 1, 1, 1, 4, 3] jogos [6, 1, 2, 3, 6, 8] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Castanhal tabela [3, 0, 0, 3, 0, 9] jogos [6, 0, 2, 4, 4, 18] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Remo tabela [3, 2, 1, 0, 6, 0] jogos [6, 4, 2, 0, 12, 1] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Paysandu tabela [3, 1, 2, 0, 4, 2] jogos [6, 3, 2, 1, 9, 4] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Castanhal tabela [3, 0, 2, 1, 4, 9] jogos [6, 0, 2, 4, 4, 18] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [3, 0, 1, 2, 2, 5] jogos [6, 1, 2, 3, 6, 8] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Sporting-PA tabela [12, 3, 1, 8, 11, 37] jogos [13, 3, 1, 9, 12, 39] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase final / -: Sport Belém tabela [7, 1, 2, 4, 7, 11] jogos [8, 2, 2, 4, 9, 12] — a tabela conta 7 jogos e as fontes trazem 8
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

- tabela publicada x jogos — 3º Turno / -: Paysandu tabela [5, 4, 1, 0, 8, 1] jogos [5, 4, 1, 0, 11, 1] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Remo tabela [4, 3, 0, 1, 11, 1] jogos [4, 3, 0, 1, 11, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Paysandu tabela [5, 4, 1, 0, 8, 1] jogos [5, 4, 1, 0, 11, 1] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Remo tabela [4, 3, 0, 1, 11, 1] jogos [4, 3, 0, 1, 11, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Paysandu tabela [17, 13, 4, 0, 29, 4] jogos [17, 13, 4, 0, 32, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Remo tabela [15, 11, 2, 2, 44, 5] jogos [15, 11, 2, 2, 44, 8] — há jogo do clube sem conferência no ogol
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
- vice pela Wikipédia (sem final de dois clubes): Remo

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
- vice pela Wikipédia (sem final de dois clubes): Paysandu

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
- vice pela Wikipédia (sem final de dois clubes): Paysandu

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
- vice pela Wikipédia (sem final de dois clubes): Remo

### 1981

- tabela publicada x jogos — Terceira fase / -: Tuna Luso tabela [5, 2, 1, 2, 6, 6] jogos [6, 3, 1, 2, 9, 6] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Terceira fase / -: Izabelense tabela [5, 1, 2, 2, 10, 8] jogos [6, 2, 2, 2, 13, 8] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Terceira fase / -: Pinheirense tabela [4, 2, 0, 2, 4, 8] jogos [6, 2, 0, 4, 4, 14] — a tabela conta 4 jogos e as fontes trazem 6
- tabela publicada x jogos — Terceira fase / -: Tuna Luso tabela [5, 2, 1, 2, 6, 6] jogos [6, 3, 1, 2, 9, 6] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Terceira fase / -: Izabelense tabela [5, 1, 2, 2, 10, 8] jogos [6, 2, 2, 2, 13, 8] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Terceira fase / -: Pinheirense tabela [4, 2, 0, 2, 4, 8] jogos [6, 2, 0, 4, 4, 14] — a tabela conta 4 jogos e as fontes trazem 6
- tabela publicada x jogos — Terceira fase / -: Tuna Luso tabela [17, 9, 3, 5, 21, 17] jogos [18, 10, 3, 5, 24, 17] — a tabela conta 17 jogos e as fontes trazem 18
- tabela publicada x jogos — Terceira fase / -: Izabelense tabela [17, 5, 6, 6, 30, 24] jogos [18, 6, 6, 6, 33, 24] — a tabela conta 17 jogos e as fontes trazem 18
- tabela publicada x jogos — Terceira fase / -: Pinheirense tabela [16, 6, 2, 8, 15, 22] jogos [18, 6, 2, 10, 15, 28] — a tabela conta 16 jogos e as fontes trazem 18
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [20, 9, 5, 6, 22, 19] jogos [21, 10, 5, 6, 25, 19] — a tabela conta 20 jogos e as fontes trazem 21
- tabela publicada x jogos — Fase final / -: Izabelense tabela [20, 6, 7, 7, 33, 28] jogos [21, 7, 7, 7, 36, 28] — a tabela conta 20 jogos e as fontes trazem 21
- tabela publicada x jogos — Fase final / -: Pinheirense tabela [16, 6, 2, 8, 15, 22] jogos [18, 6, 2, 10, 15, 28] — a tabela conta 16 jogos e as fontes trazem 18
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
- vice pela Wikipédia (sem final de dois clubes): Remo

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
- tabela publicada x jogos — Fase final / -: Remo tabela [4, 3, 0, 1, 6, 2] jogos [7, 5, 0, 2, 10, 5] — a tabela conta 4 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase final / -: Paysandu tabela [4, 2, 0, 2, 6, 5] jogos [5, 2, 0, 3, 7, 7] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase final / -: Tuna Luso tabela [4, 4, 0, 0, 8, 0] jogos [6, 5, 0, 1, 10, 2] — a tabela conta 4 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Remo tabela [4, 3, 0, 1, 6, 2] jogos [7, 5, 0, 2, 10, 5] — a tabela conta 4 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase final / -: Paysandu tabela [4, 2, 0, 2, 6, 5] jogos [5, 2, 0, 3, 7, 7] — a tabela conta 4 jogos e as fontes trazem 5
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
- vice pela Wikipédia (sem final de dois clubes): Remo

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
- vice pela Wikipédia (sem final de dois clubes): Remo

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
- vice pela Wikipédia (sem final de dois clubes): Tuna Luso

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
- vice pela Wikipédia (sem final de dois clubes): Remo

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
- vice pela Wikipédia (sem final de dois clubes): Tuna Luso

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
- vice pela Wikipédia (sem final de dois clubes): Paysandu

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
- vice pela Wikipédia (sem final de dois clubes): Paysandu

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
- vice pela Wikipédia (sem final de dois clubes): Paysandu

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
- vice pela Wikipédia (sem final de dois clubes): Tuna Luso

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
- vice pela Wikipédia (sem final de dois clubes): Paysandu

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
- data diferente entre RSSSF e ogol (mais de 3 dias) em 2 jogos (ex.: Tuna Luso x São Raimundo-PA, ogol 2003-02-12); fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 1-0 Carajás: RSSSF 2002-01-26, ogol 2003-01-26; fica a do ogol
- ano errado na data da RSSSF — Paysandu 7-3 Sport Belém: RSSSF 2002-01-26, ogol 2003-01-26; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 2-0 Ananindeua: RSSSF 2002-01-26, ogol 2003-01-26; fica a do ogol
- ano errado na data da RSSSF — Remo 1-0 Águia: RSSSF 2002-01-26, ogol 2003-01-26; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 1-1 Tuna Luso: RSSSF 2002-01-29, ogol 2003-01-29; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 0-1 Águia: RSSSF 2002-01-29, ogol 2003-01-29; fica a do ogol
- ano errado na data da RSSSF — Carajás 0-1 Paysandu: RSSSF 2002-01-29, ogol 2003-01-29; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 0-2 Remo: RSSSF 2002-01-29, ogol 2003-01-29; fica a do ogol
- ano errado na data da RSSSF — Carajás 1-2 Tuna Luso: RSSSF 2002-02-01, ogol 2003-02-01; fica a do ogol
- ano errado na data da RSSSF — Águia 3-3 Ananindeua: RSSSF 2002-02-02, ogol 2003-02-02; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 3-2 Sport Belém: RSSSF 2002-02-02, ogol 2003-02-02; fica a do ogol
- ano errado na data da RSSSF — Paysandu 1-1 Remo: RSSSF 2002-02-02, ogol 2003-02-02; fica a do ogol
- ano errado na data da RSSSF — Águia 2-1 Carajás: RSSSF 2002-02-05, ogol 2003-02-05; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-3 Paysandu: RSSSF 2002-02-05, ogol 2003-02-05; fica a do ogol
- ano errado na data da RSSSF — Remo 1-0 São Raimundo-PA: RSSSF 2002-02-09, ogol 2003-02-09; fica a do ogol
- ano errado na data da RSSSF — Águia 4-0 Sport Belém: RSSSF 2002-02-09, ogol 2003-02-09; fica a do ogol
- ano errado na data da RSSSF — Carajás 2-1 Ananindeua: RSSSF 2002-02-09, ogol 2003-02-09; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 2-3 Paysandu: RSSSF 2002-02-09, ogol 2003-02-09; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 4-3 Sport Belém: RSSSF 2002-02-15, ogol 2003-02-15; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-0 Águia: RSSSF 2002-02-16, ogol 2003-02-16; fica a do ogol
- ano errado na data da RSSSF — Remo 2-2 Carajás: RSSSF 2002-02-16, ogol 2003-02-16; fica a do ogol
- ano errado na data da RSSSF — Paysandu 6-2 São Raimundo-PA: RSSSF 2002-02-18, ogol 2003-02-18; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 1-1 Carajás: RSSSF 2002-02-19, ogol 2003-02-19; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 2-4 São Raimundo-PA: RSSSF 2002-02-21, ogol 2003-02-21; fica a do ogol
- ano errado na data da RSSSF — Paysandu 4-1 Águia: RSSSF 2002-02-23, ogol 2003-02-23; fica a do ogol
- ano errado na data da RSSSF — Remo 0-0 Tuna Luso: RSSSF 2002-02-23, ogol 2003-02-23; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 0-1 Remo: RSSSF 2002-02-26, ogol 2003-02-26; fica a do ogol
- ano errado na data da RSSSF — Águia 1-0 Paysandu: RSSSF 2002-02-26, ogol 2003-02-26; fica a do ogol
- ano errado na data da RSSSF — Remo 3-1 Águia: RSSSF 2002-03-09, ogol 2003-03-09; fica a do ogol
- ano errado na data da RSSSF — Paysandu 1-1 Tuna Luso: RSSSF 2002-03-15, ogol 2003-03-15; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 3-0 Águia: RSSSF 2002-03-23, ogol 2003-03-23; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-0 Remo: RSSSF 2002-03-23, ogol 2003-03-23; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 2-1 Remo: RSSSF 2002-03-30, ogol 2003-03-30; fica a do ogol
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
- jogo só no ogol, incluído em Final: Remo 4-0 Tuna Luso (2003-04-06)
- só na RSSSF (não achado no ogol): Remo 4-0 Tuna Luso (2002-04-05)

### 2004

- tabela publicada x jogos — Primeira fase / -: Castanhal tabela [7, 4, 0, 3, 13, 5] jogos [17, 8, 3, 6, 29, 17] — a tabela conta 7 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Ananindeua tabela [7, 3, 3, 1, 5, 3] jogos [16, 8, 5, 3, 26, 10] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / -: Bragantino-PA tabela [7, 1, 3, 3, 4, 10] jogos [16, 5, 8, 3, 19, 18] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / -: Carajás tabela [7, 0, 1, 6, 0, 15] jogos [17, 7, 3, 7, 18, 22] — a tabela conta 7 jogos e as fontes trazem 17
- tabela publicada x jogos — Final / -: Remo tabela [7, 7, 0, 0, 22, 5] jogos [9, 9, 0, 0, 26, 5] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — Final / -: Paysandu tabela [7, 6, 0, 1, 16, 4] jogos [9, 6, 0, 3, 16, 8] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: Remo tabela [14, 14, 0, 0, 37, 9] jogos [15, 15, 0, 0, 39, 9] — a tabela conta 14 jogos e as fontes trazem 15
- tabela publicada x jogos — Fase final / -: Paysandu tabela [14, 10, 2, 2, 31, 10] jogos [15, 10, 2, 3, 31, 12] — a tabela conta 14 jogos e as fontes trazem 15
- placar diferente no ogol — Carajás x Castanhal (2004-01-25): RSSSF 2-0, ogol 0-2; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 10 jogos (ex.: Castanhal x Bragantino-PA, ogol 2004-01-10); fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-2 Ananindeua: RSSSF 2003-01-04, ogol 2004-01-04; fica a do ogol
- ano errado na data da RSSSF — Carajás 4-1 Vênus-PA: RSSSF 2003-01-04, ogol 2004-01-04; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 2-2 Sport Belém: RSSSF 2003-01-04, ogol 2004-01-04; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 3-2 Tiradentes-PA: RSSSF 2003-01-04, ogol 2004-01-04; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 1-2 São Raimundo-PA: RSSSF 2003-01-04, ogol 2004-01-04; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-2 Pedreira-PA: RSSSF 2003-01-07, ogol 2004-01-07; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 1-3 Sport Belém: RSSSF 2003-01-07, ogol 2004-01-07; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 1-1 Carajás: RSSSF 2003-01-07, ogol 2004-01-07; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 3-2 Vila Rica: RSSSF 2003-01-07, ogol 2004-01-07; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 0-1 Castanhal: RSSSF 2003-01-08, ogol 2004-01-08; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 2-0 Sport Belém: RSSSF 2003-01-14, ogol 2004-01-14; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 3-0 Tiradentes-PA: RSSSF 2003-01-14, ogol 2004-01-14; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 2-2 Pedreira-PA: RSSSF 2003-01-14, ogol 2004-01-14; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 1-2 Carajás: RSSSF 2003-01-14, ogol 2004-01-14; fica a do ogol
- ano errado na data da RSSSF — Castanhal 3-2 Vila Rica: RSSSF 2003-01-14, ogol 2004-01-14; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 1-3 Bragantino-PA: RSSSF 2003-01-17, ogol 2004-01-17; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 2-2 Vênus-PA: RSSSF 2003-01-18, ogol 2004-01-18; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 2-0 Carajás: RSSSF 2003-01-18, ogol 2004-01-18; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 1-1 Castanhal: RSSSF 2003-01-18, ogol 2004-01-18; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 0-8 Ananindeua: RSSSF 2003-01-18, ogol 2004-01-18; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 2-5 Pedreira-PA: RSSSF 2003-01-21, ogol 2004-01-21; fica a do ogol
- ano errado na data da RSSSF — Carajás 2-1 Vila Rica: RSSSF 2003-01-21, ogol 2004-01-21; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 0-6 Castanhal: RSSSF 2003-01-21, ogol 2004-01-21; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-1 São Raimundo-PA: RSSSF 2003-01-21, ogol 2004-01-21; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 0-0 Bragantino-PA: RSSSF 2003-01-21, ogol 2004-01-21; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 0-0 Bragantino-PA: RSSSF 2003-01-24, ogol 2004-01-24; fica a do ogol
- ano errado na data da RSSSF — Remo 1-0 Paysandu: RSSSF 2003-01-25, ogol 2004-01-25; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 3-2 Águia: RSSSF 2003-01-25, ogol 2004-01-25; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-2 Bragantino-PA: RSSSF 2003-01-28, ogol 2004-01-28; fica a do ogol
- ano errado na data da RSSSF — Castanhal 2-0 Tuna Luso: RSSSF 2003-01-28, ogol 2004-01-28; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-0 Águia: RSSSF 2003-01-29, ogol 2004-01-29; fica a do ogol
- ano errado na data da RSSSF — Carajás 0-3 Remo: RSSSF 2003-01-29, ogol 2004-01-29; fica a do ogol
- ano errado na data da RSSSF — Carajás 0-4 Tuna Luso: RSSSF 2003-02-01, ogol 2004-02-01; fica a do ogol
- ano errado na data da RSSSF — Paysandu 1-1 Ananindeua: RSSSF 2003-02-01, ogol 2004-02-01; fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-2 Remo: RSSSF 2003-02-01, ogol 2004-02-01; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 1-0 Águia: RSSSF 2003-02-01, ogol 2004-02-01; fica a do ogol
- ano errado na data da RSSSF — Castanhal 0-1 Ananindeua: RSSSF 2003-02-07, ogol 2004-02-07; fica a do ogol
- ano errado na data da RSSSF — Águia 1-4 Paysandu: RSSSF 2003-02-07, ogol 2004-02-07; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-2 Remo: RSSSF 2003-02-08, ogol 2004-02-08; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 0-0 Carajás: RSSSF 2003-02-08, ogol 2004-02-08; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 1-2 Remo: RSSSF 2003-02-15, ogol 2004-02-15; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-1 Tuna Luso: RSSSF 2003-02-15, ogol 2004-02-15; fica a do ogol
- ano errado na data da RSSSF — Águia 0-2 Castanhal: RSSSF 2003-02-15, ogol 2004-02-15; fica a do ogol
- ano errado na data da RSSSF — Carajás 0-4 Paysandu: RSSSF 2003-02-15, ogol 2004-02-15; fica a do ogol
- ano errado na data da RSSSF — Castanhal 5-0 Bragantino-PA: RSSSF 2003-02-28, ogol 2004-02-28; fica a do ogol
- ano errado na data da RSSSF — Castanhal 4-2 Águia: RSSSF 2003-03-07, ogol 2004-03-07; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-4 Ananindeua: RSSSF 2003-03-07, ogol 2004-03-07; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-1 Carajás: RSSSF 2003-03-07, ogol 2004-03-07; fica a do ogol
- ano errado na data da RSSSF — Remo 5-0 Bragantino-PA: RSSSF 2003-03-07, ogol 2004-03-07; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-1 Carajás: RSSSF 2003-03-10, ogol 2004-03-10; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 0-3 Paysandu: RSSSF 2003-03-10, ogol 2004-03-10; fica a do ogol
- ano errado na data da RSSSF — Águia 0-0 Bragantino-PA: RSSSF 2003-03-10, ogol 2004-03-10; fica a do ogol
- ano errado na data da RSSSF — Remo 5-2 Castanhal: RSSSF 2003-03-11, ogol 2004-03-11; fica a do ogol
- ano errado na data da RSSSF — Carajás 2-1 Águia: RSSSF 2003-03-14, ogol 2004-03-14; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 0-2 Remo: RSSSF 2003-03-14, ogol 2004-03-14; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 1-2 Castanhal: RSSSF 2003-03-14, ogol 2004-03-14; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-0 Tuna Luso: RSSSF 2003-03-14, ogol 2004-03-14; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 0-2 Castanhal: RSSSF 2003-03-21, ogol 2004-03-21; fica a do ogol
- ano errado na data da RSSSF — Remo 2-1 Carajás: RSSSF 2003-03-21, ogol 2004-03-21; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 0-1 Paysandu: RSSSF 2003-03-21, ogol 2004-03-21; fica a do ogol
- ano errado na data da RSSSF — Águia 2-0 Ananindeua: RSSSF 2003-03-21, ogol 2004-03-21; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-1 Castanhal: RSSSF 2003-03-25, ogol 2004-03-25; fica a do ogol
- ano errado na data da RSSSF — Carajás 4-3 Bragantino-PA: RSSSF 2003-03-26, ogol 2004-03-26; fica a do ogol
- ano errado na data da RSSSF — Paysandu 4-0 Águia: RSSSF 2003-03-27, ogol 2004-03-27; fica a do ogol
- ano errado na data da RSSSF — Remo 4-1 Tuna Luso: RSSSF 2003-03-28, ogol 2004-03-28; fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-3 Paysandu: RSSSF 2003-03-30, ogol 2004-03-30; fica a do ogol
- ano errado na data da RSSSF — Carajás 1-1 Ananindeua: RSSSF 2003-03-31, ogol 2004-03-31; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 0-2 Tuna Luso: RSSSF 2003-03-31, ogol 2004-03-31; fica a do ogol
- ano errado na data da RSSSF — Águia 1-2 Remo: RSSSF 2003-03-31, ogol 2004-03-31; fica a do ogol
- ano errado na data da RSSSF — Castanhal 2-1 Carajás: RSSSF 2003-04-03, ogol 2004-04-03; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 2-4 Ananindeua: RSSSF 2003-04-04, ogol 2004-04-04; fica a do ogol
- ano errado na data da RSSSF — Águia 0-0 Tuna Luso: RSSSF 2003-04-04, ogol 2004-04-04; fica a do ogol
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
- jogo só no ogol, incluído em Second Stage: Paysandu 0-2 Remo (2004-04-04)
- jogo só no ogol, incluído em First Phase (Preliminary): Carajás 2-0 Castanhal (2004-12-28)
- só na RSSSF (não achado no ogol): Carajás 0-2 Castanhal (2003-01-25)
- só na RSSSF (não achado no ogol): Paysandu 0-2 Remo (2003-04-04)
- só na RSSSF (não achado no ogol): Paysandu 0-2 Remo (2003-04-04)

### 2005

- tabela publicada x jogos — Primeira fase / Grupo A: São Raimundo-PA tabela [7, 3, 1, 3, 10, 8] jogos [16, 9, 2, 5, 25, 18] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / Grupo A: Castanhal tabela [7, 1, 2, 4, 8, 11] jogos [7, 2, 2, 3, 9, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo A: Pedreira-PA tabela [7, 1, 2, 4, 11, 17] jogos [16, 8, 1, 7, 27, 24] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / Grupo B: Águia tabela [7, 4, 2, 1, 8, 4] jogos [16, 8, 5, 3, 26, 19] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / Grupo B: Abaeté tabela [7, 2, 3, 2, 11, 13] jogos [16, 7, 7, 2, 23, 17] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / Grupo A: Remo tabela [7, 4, 0, 3, 16, 10] jogos [10, 4, 3, 3, 18, 12] — a tabela conta 7 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo B: Paysandu tabela [7, 4, 3, 0, 15, 6] jogos [10, 4, 6, 0, 17, 8] — a tabela conta 7 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / -: Abaeté tabela [14, 5, 6, 3, 17, 17] jogos [23, 10, 10, 3, 29, 21] — a tabela conta 14 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: São Raimundo-PA tabela [14, 6, 2, 6, 24, 21] jogos [23, 12, 3, 8, 39, 31] — a tabela conta 14 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Águia tabela [14, 5, 2, 7, 15, 17] jogos [23, 9, 6, 8, 33, 32] — a tabela conta 14 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Castanhal tabela [14, 5, 2, 7, 16, 23] jogos [14, 6, 2, 6, 17, 22] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Pedreira-PA tabela [14, 2, 4, 8, 21, 33] jogos [23, 9, 3, 11, 37, 40] — a tabela conta 14 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Águia tabela [23, 9, 5, 9, 33, 32] jogos [23, 9, 6, 8, 33, 32] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Pedreira-PA tabela [23, 8, 4, 11, 37, 41] jogos [23, 9, 3, 11, 37, 40] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Castanhal tabela [14, 5, 2, 7, 16, 23] jogos [14, 6, 2, 6, 17, 22] — há jogo do clube sem conferência no ogol
- data diferente entre RSSSF e ogol (mais de 3 dias) em 2 jogos (ex.: Pedreira-PA x Abaeté, ogol 2005-03-13); fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 2-1 Independente Tucuruí: RSSSF 2006-01-04, ogol 2005-01-04; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 0-0 Vênus-PA: RSSSF 2006-01-04, ogol 2005-01-04; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 0-0 Abaeté: RSSSF 2006-01-04, ogol 2005-01-04; fica a do ogol
- ano errado na data da RSSSF — Águia 2-2 Carajás: RSSSF 2006-01-04, ogol 2005-01-04; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 2-1 Bragantino-PA: RSSSF 2006-01-05, ogol 2005-01-05; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 0-4 Bragantino-PA: RSSSF 2006-01-08, ogol 2005-01-08; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 0-2 Pedreira-PA: RSSSF 2006-01-08, ogol 2005-01-08; fica a do ogol
- ano errado na data da RSSSF — Sport Belém 1-4 Tuna Luso: RSSSF 2006-01-09, ogol 2005-01-09; fica a do ogol
- ano errado na data da RSSSF — Carajás 2-0 São Raimundo-PA: RSSSF 2006-01-09, ogol 2005-01-09; fica a do ogol
- ano errado na data da RSSSF — Abaeté 1-1 Águia: RSSSF 2006-01-09, ogol 2005-01-09; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 0-3 Abaeté: RSSSF 2006-01-12, ogol 2005-01-12; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 1-0 Carajás: RSSSF 2006-01-12, ogol 2005-01-12; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 2-3 Águia: RSSSF 2006-01-12, ogol 2005-01-12; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 3-0 Sport Belém: RSSSF 2006-01-12, ogol 2005-01-12; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 2-1 São Raimundo-PA: RSSSF 2006-01-12, ogol 2005-01-12; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-0 São Raimundo-PA: RSSSF 2006-01-19, ogol 2005-01-19; fica a do ogol
- ano errado na data da RSSSF — Remo 0-2 Águia: RSSSF 2006-01-19, ogol 2005-01-19; fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-2 Abaeté: RSSSF 2006-01-19, ogol 2005-01-19; fica a do ogol
- ano errado na data da RSSSF — Paysandu 4-1 Pedreira-PA: RSSSF 2006-01-20, ogol 2005-01-20; fica a do ogol
- ano errado na data da RSSSF — Abaeté 0-3 Remo: RSSSF 2006-01-23, ogol 2005-01-23; fica a do ogol
- ano errado na data da RSSSF — Águia 0-0 Castanhal: RSSSF 2006-01-23, ogol 2005-01-23; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 2-1 Paysandu: RSSSF 2006-01-23, ogol 2005-01-23; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 5-3 Ananindeua: RSSSF 2006-01-23, ogol 2005-01-23; fica a do ogol
- ano errado na data da RSSSF — Remo 3-1 Ananindeua: RSSSF 2006-01-26, ogol 2005-01-26; fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-0 Paysandu: RSSSF 2006-01-26, ogol 2005-01-26; fica a do ogol
- ano errado na data da RSSSF — Águia 1-0 São Raimundo-PA: RSSSF 2006-01-26, ogol 2005-01-26; fica a do ogol
- ano errado na data da RSSSF — Abaeté 3-2 Pedreira-PA: RSSSF 2006-01-26, ogol 2005-01-26; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-1 Castanhal: RSSSF 2006-01-29, ogol 2005-01-29; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 0-1 Águia: RSSSF 2006-01-29, ogol 2005-01-29; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 2-2 Abaeté: RSSSF 2006-01-29, ogol 2005-01-29; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-1 Remo: RSSSF 2006-01-30, ogol 2005-01-30; fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-3 São Raimundo-PA: RSSSF 2006-02-09, ogol 2005-02-09; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-1 Águia: RSSSF 2006-02-09, ogol 2005-02-09; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-1 Abaeté: RSSSF 2006-02-10, ogol 2005-02-10; fica a do ogol
- ano errado na data da RSSSF — Remo 2-2 Pedreira-PA: RSSSF 2006-02-10, ogol 2005-02-10; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-2 Abaeté: RSSSF 2006-02-13, ogol 2005-02-13; fica a do ogol
- ano errado na data da RSSSF — Águia 2-1 Ananindeua: RSSSF 2006-02-13, ogol 2005-02-13; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 3-1 Remo: RSSSF 2006-02-13, ogol 2005-02-13; fica a do ogol
- ano errado na data da RSSSF — Castanhal 3-0 Pedreira-PA: RSSSF 2006-02-13, ogol 2005-02-13; fica a do ogol
- ano errado na data da RSSSF — Remo 4-2 Castanhal: RSSSF 2006-02-19, ogol 2005-02-19; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 1-0 São Raimundo-PA: RSSSF 2006-02-19, ogol 2005-02-19; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 0-2 Paysandu: RSSSF 2006-02-20, ogol 2005-02-20; fica a do ogol
- ano errado na data da RSSSF — Abaeté 1-1 Águia: RSSSF 2006-02-20, ogol 2005-02-20; fica a do ogol
- ano errado na data da RSSSF — Remo 2-2 Paysandu: RSSSF 2006-02-23, ogol 2005-02-23; fica a do ogol
- ano errado na data da RSSSF — Águia 1-2 Remo: RSSSF 2006-02-27, ogol 2005-02-27; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 2-2 Paysandu: RSSSF 2006-02-27, ogol 2005-02-27; fica a do ogol
- ano errado na data da RSSSF — Abaeté 0-1 Castanhal: RSSSF 2006-02-27, ogol 2005-02-27; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 2-0 Ananindeua: RSSSF 2006-02-27, ogol 2005-02-27; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-1 Pedreira-PA: RSSSF 2006-03-05, ogol 2005-03-05; fica a do ogol
- ano errado na data da RSSSF — Remo 2-3 Abaeté: RSSSF 2006-03-05, ogol 2005-03-05; fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-0 Águia: RSSSF 2006-03-06, ogol 2005-03-06; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-2 São Raimundo-PA: RSSSF 2006-03-06, ogol 2005-03-06; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-3 Remo: RSSSF 2006-03-13, ogol 2005-03-13; fica a do ogol
- ano errado na data da RSSSF — Paysandu 5-0 Castanhal: RSSSF 2006-03-13, ogol 2005-03-13; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 3-2 Águia: RSSSF 2006-03-13, ogol 2005-03-13; fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-2 Ananindeua: RSSSF 2006-03-19, ogol 2005-03-19; fica a do ogol
- ano errado na data da RSSSF — Águia 2-1 Pedreira-PA: RSSSF 2006-03-19, ogol 2005-03-19; fica a do ogol
- ano errado na data da RSSSF — Abaeté 1-0 São Raimundo-PA: RSSSF 2006-03-19, ogol 2005-03-19; fica a do ogol
- ano errado na data da RSSSF — Remo 0-1 Paysandu: RSSSF 2006-03-20, ogol 2005-03-20; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 0-4 Remo: RSSSF 2006-03-23, ogol 2005-03-23; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 1-2 Castanhal: RSSSF 2006-03-23, ogol 2005-03-23; fica a do ogol
- ano errado na data da RSSSF — Águia 2-3 Paysandu: RSSSF 2006-03-23, ogol 2005-03-23; fica a do ogol
- ano errado na data da RSSSF — Abaeté 0-0 Ananindeua: RSSSF 2006-03-23, ogol 2005-03-23; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 3-0 Águia: RSSSF 2006-03-26, ogol 2005-03-26; fica a do ogol
- ano errado na data da RSSSF — Remo 3-1 São Raimundo-PA: RSSSF 2006-03-26, ogol 2005-03-26; fica a do ogol
- ano errado na data da RSSSF — Abaeté 0-0 Paysandu: RSSSF 2006-03-26, ogol 2005-03-26; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 2-0 Castanhal: RSSSF 2006-03-26, ogol 2005-03-26; fica a do ogol
- ano errado na data da RSSSF — Castanhal 3-2 Remo: RSSSF 2006-03-29, ogol 2005-03-29; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 5-3 Pedreira-PA: RSSSF 2006-03-29, ogol 2005-03-29; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-0 Ananindeua: RSSSF 2006-03-29, ogol 2005-03-29; fica a do ogol
- ano errado na data da RSSSF — Águia 0-0 Abaeté: RSSSF 2006-03-29, ogol 2005-03-29; fica a do ogol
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
- jogo só no ogol, incluído em Stage Final: Paysandu 0-0 Remo (2005-04-03)
- só na RSSSF (não achado no ogol): Remo 0-0 Paysandu (2006-04-03)
- vice pela Wikipédia (sem final de dois clubes): Remo

### 2006

- tabela publicada x jogos — Primeira fase / -: Castanhal tabela [9, 6, 3, 0, 22, 11] jogos [9, 6, 3, 0, 22, 10] — placar diverge entre RSSSF e ogol em Castanhal x Tiradentes-PA (2-2 x None-None) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Águia tabela [9, 5, 2, 2, 14, 9] jogos [9, 5, 2, 2, 13, 10] — placar diverge entre RSSSF e ogol em Águia x Ananindeua (0-2 x 0-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Izabelense tabela [9, 0, 2, 7, 9, 19] jogos [9, 0, 2, 7, 10, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo A: Abaeté tabela [7, 3, 2, 2, 14, 13] jogos [7, 3, 2, 2, 14, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo A: Castanhal tabela [7, 2, 2, 3, 13, 15] jogos [16, 8, 5, 3, 35, 25] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / Grupo A: Águia tabela [7, 2, 1, 4, 10, 17] jogos [16, 7, 3, 6, 23, 27] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / Grupo B: Ananindeua tabela [7, 2, 2, 3, 10, 12] jogos [16, 8, 3, 5, 26, 20] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / Grupo B: São Raimundo-PA tabela [7, 1, 3, 3, 10, 13] jogos [7, 1, 3, 3, 12, 15] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo B: Vênus-PA tabela [7, 1, 2, 4, 7, 16] jogos [16, 4, 6, 6, 28, 33] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / Grupo A: Castanhal tabela [7, 4, 2, 1, 14, 7] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo A: Abaeté tabela [7, 3, 2, 2, 9, 9] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo A: Paysandu tabela [7, 2, 3, 2, 7, 7] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo A: Águia tabela [7, 0, 3, 4, 9, 18] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo B: Ananindeua tabela [7, 5, 0, 2, 17, 8] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo B: Remo tabela [7, 4, 3, 0, 11, 4] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo B: Vênus-PA tabela [7, 2, 0, 5, 8, 12] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / Grupo B: São Raimundo-PA tabela [7, 1, 1, 5, 7, 19] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- placar diferente no ogol — Águia x Ananindeua (2006-01-22): RSSSF 0-2, ogol 0-1; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 12 jogos (ex.: Paysandu x Vênus-PA, ogol 2006-01-11); fica a do ogol
- ano errado na data da RSSSF — Remo 4-1 Águia: RSSSF 2005-01-15, ogol 2006-01-15; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 1-0 Abaeté: RSSSF 2005-01-15, ogol 2006-01-15; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 2-2 Paysandu: RSSSF 2005-01-15, ogol 2006-01-15; fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-1 Ananindeua: RSSSF 2005-01-15, ogol 2006-01-15; fica a do ogol
- ano errado na data da RSSSF — Abaeté 1-1 Remo: RSSSF 2005-01-18, ogol 2006-01-18; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-1 Paysandu: RSSSF 2005-01-18, ogol 2006-01-18; fica a do ogol
- ano errado na data da RSSSF — Águia 3-2 Vênus-PA: RSSSF 2005-01-18, ogol 2006-01-18; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 1-2 Castanhal: RSSSF 2005-01-18, ogol 2006-01-18; fica a do ogol
- ano errado na data da RSSSF — Castanhal 3-2 Vênus-PA: RSSSF 2005-01-21, ogol 2006-01-21; fica a do ogol
- ano errado na data da RSSSF — Paysandu 0-2 Remo: RSSSF 2005-01-22, ogol 2006-01-22; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 3-3 Abaeté: RSSSF 2005-01-22, ogol 2006-01-22; fica a do ogol
- ano errado na data da RSSSF — Remo 4-0 Vênus-PA: RSSSF 2005-01-25, ogol 2006-01-25; fica a do ogol
- ano errado na data da RSSSF — Abaeté 2-1 Castanhal: RSSSF 2005-01-25, ogol 2006-01-25; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 4-1 São Raimundo-PA: RSSSF 2005-01-25, ogol 2006-01-25; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-3 Águia: RSSSF 2005-01-26, ogol 2006-01-26; fica a do ogol
- ano errado na data da RSSSF — Remo 2-1 Ananindeua: RSSSF 2005-01-28, ogol 2006-01-28; fica a do ogol
- ano errado na data da RSSSF — Abaeté 3-0 Águia: RSSSF 2005-01-29, ogol 2006-01-29; fica a do ogol
- ano errado na data da RSSSF — Castanhal 3-4 Paysandu: RSSSF 2005-01-29, ogol 2006-01-29; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 1-1 São Raimundo-PA: RSSSF 2005-01-29, ogol 2006-01-29; fica a do ogol
- ano errado na data da RSSSF — Remo 2-1 São Raimundo-PA: RSSSF 2005-01-31, ogol 2006-01-31; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 1-1 Ananindeua: RSSSF 2005-01-31, ogol 2006-01-31; fica a do ogol
- ano errado na data da RSSSF — Paysandu 4-2 Abaeté: RSSSF 2005-02-01, ogol 2006-02-01; fica a do ogol
- ano errado na data da RSSSF — Águia 2-2 Castanhal: RSSSF 2005-02-01, ogol 2006-02-01; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 0-1 Abaeté: RSSSF 2005-02-08, ogol 2006-02-08; fica a do ogol
- ano errado na data da RSSSF — Castanhal 0-0 Remo: RSSSF 2005-02-08, ogol 2006-02-08; fica a do ogol
- ano errado na data da RSSSF — Águia 1-1 São Raimundo-PA: RSSSF 2005-02-08, ogol 2006-02-08; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 0-1 Paysandu: RSSSF 2005-02-08, ogol 2006-02-08; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 0-3 Castanhal: RSSSF 2005-02-18, ogol 2006-02-18; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 3-2 Águia: RSSSF 2005-02-18, ogol 2006-02-18; fica a do ogol
- ano errado na data da RSSSF — Abaeté 3-1 São Raimundo-PA: RSSSF 2005-02-19, ogol 2006-02-19; fica a do ogol
- ano errado na data da RSSSF — Remo 1-1 Paysandu: RSSSF 2005-02-19, ogol 2006-02-19; fica a do ogol
- ano errado na data da RSSSF — Paysandu 1-3 Ananindeua: RSSSF 2005-03-01, ogol 2006-03-01; fica a do ogol
- ano errado na data da RSSSF — Castanhal 4-1 São Raimundo-PA: RSSSF 2005-03-01, ogol 2006-03-01; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 4-0 Águia: RSSSF 2005-03-01, ogol 2006-03-01; fica a do ogol
- ano errado na data da RSSSF — Remo 3-1 Abaeté: RSSSF 2005-03-02, ogol 2006-03-02; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 0-3 Ananindeua: RSSSF 2005-03-05, ogol 2006-03-05; fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-1 Abaeté: RSSSF 2005-03-05, ogol 2006-03-05; fica a do ogol
- ano errado na data da RSSSF — Águia 1-1 Paysandu: RSSSF 2005-03-05, ogol 2006-03-05; fica a do ogol
- ano errado na data da RSSSF — Abaeté 0-0 Paysandu: RSSSF 2005-03-19, ogol 2006-03-19; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 4-0 Vênus-PA: RSSSF 2005-03-26, ogol 2006-03-26; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-1 Ananindeua: RSSSF 2005-04-02, ogol 2006-04-02; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 3-2 Paysandu: RSSSF 2005-04-09, ogol 2006-04-09; fica a do ogol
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
- jogo só no ogol, incluído em First Stage (Preliminary): Castanhal 1-1 Ananindeua (2006-03-29)
- jogo só no ogol, incluído em First Stage (Preliminary): Remo 0-0 Paysandu (2006-07-21)
- jogo só no ogol, incluído em First Stage (Preliminary): Águia 0-2 Ananindeua (2006-12-18)
- só na RSSSF (não achado no ogol): Águia 0-1 Ananindeua (2005-01-22)
- só na RSSSF (não achado no ogol): Ananindeua 1-1 Castanhal (2005-03-29)
- vencedor da final pelos jogos (Ananindeua) diferente do campeão oficial (Paysandu); fica o oficial
- vice pela Wikipédia (sem final de dois clubes): Ananindeua

### 2007

- tabela publicada x jogos — Segunda fase / -: Tuna Luso tabela [9, 5, 3, 1, 10, 4] jogos [18, 10, 4, 4, 23, 14] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / -: Abaeté tabela [9, 3, 5, 1, 10, 9] jogos [18, 7, 8, 3, 23, 17] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / -: Águia tabela [9, 4, 1, 4, 12, 9] jogos [18, 7, 4, 7, 27, 19] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / -: Bragantino-PA tabela [9, 2, 2, 5, 6, 14] jogos [18, 7, 5, 6, 19, 20] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / -: Pedreira-PA tabela [9, 1, 2, 6, 6, 14] jogos [18, 5, 2, 11, 14, 23] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / -: Vênus-PA tabela [9, 0, 2, 7, 9, 24] jogos [18, 3, 7, 8, 15, 29] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / -: Remo tabela [9, 7, 2, 0, 23, 10] jogos [13, 10, 3, 0, 29, 11] — a tabela conta 9 jogos e as fontes trazem 13
- tabela publicada x jogos — Segunda fase / -: Ananindeua tabela [9, 4, 5, 0, 18, 10] jogos [12, 5, 5, 2, 20, 17] — a tabela conta 9 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [9, 5, 1, 3, 14, 10] jogos [13, 6, 1, 6, 20, 16] — a tabela conta 9 jogos e as fontes trazem 13
- tabela publicada x jogos — Segunda fase / -: Abaeté tabela [9, 4, 2, 3, 15, 13] jogos [10, 4, 2, 4, 15, 14] — a tabela conta 9 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / -: Tuna Luso tabela [9, 0, 6, 3, 7, 15] jogos [11, 1, 7, 3, 9, 16] — a tabela conta 9 jogos e as fontes trazem 11
- placar diferente no ogol — Vênus-PA x Bragantino-PA (2007-01-17): RSSSF 0-2, ogol 1-2; fica o da RSSSF
- placar diferente no ogol — Águia x Bragantino-PA (2007-01-24): RSSSF 0-1, ogol 2-0; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 8 jogos (ex.: Vênus-PA x Tuna Luso, ogol 2007-02-11); fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 2-1 Sport Belém: RSSSF 2006-01-03, ogol 2007-01-03; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 0-1 Vênus-PA: RSSSF 2006-01-03, ogol 2007-01-03; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 0-0 Abaeté: RSSSF 2006-01-03, ogol 2007-01-03; fica a do ogol
- ano errado na data da RSSSF — Águia 6-1 Tiradentes-PA: RSSSF 2006-01-03, ogol 2007-01-03; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 2-2 Vila Rica: RSSSF 2006-01-04, ogol 2007-01-04; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 2-1 Vila Rica: RSSSF 2006-01-07, ogol 2007-01-07; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 2-1 São Raimundo-PA: RSSSF 2006-01-07, ogol 2007-01-07; fica a do ogol
- ano errado na data da RSSSF — Águia 3-2 Tuna Luso: RSSSF 2006-01-07, ogol 2007-01-07; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 2-1 Sport Belém: RSSSF 2006-01-07, ogol 2007-01-07; fica a do ogol
- ano errado na data da RSSSF — Abaeté 2-0 Pedreira-PA: RSSSF 2006-01-07, ogol 2007-01-07; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 3-2 Pedreira-PA: RSSSF 2006-01-14, ogol 2007-01-14; fica a do ogol
- ano errado na data da RSSSF — Paysandu 1-0 Águia: RSSSF 2006-01-14, ogol 2007-01-14; fica a do ogol
- ano errado na data da RSSSF — Remo 5-0 Vênus-PA: RSSSF 2006-01-14, ogol 2007-01-14; fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-1 Abaeté: RSSSF 2006-01-14, ogol 2007-01-14; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 1-0 Tuna Luso: RSSSF 2006-01-14, ogol 2007-01-14; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-0 Castanhal: RSSSF 2006-01-17, ogol 2007-01-17; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 0-2 Paysandu: RSSSF 2006-01-17, ogol 2007-01-17; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-0 Águia: RSSSF 2006-01-18, ogol 2007-01-18; fica a do ogol
- ano errado na data da RSSSF — Abaeté 0-0 Remo: RSSSF 2006-01-18, ogol 2007-01-18; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-2 Vênus-PA: RSSSF 2006-01-21, ogol 2007-01-21; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 2-1 Águia: RSSSF 2006-01-21, ogol 2007-01-21; fica a do ogol
- ano errado na data da RSSSF — Abaeté 1-3 Ananindeua: RSSSF 2006-01-21, ogol 2007-01-21; fica a do ogol
- ano errado na data da RSSSF — Castanhal 0-0 Bragantino-PA: RSSSF 2006-01-21, ogol 2007-01-21; fica a do ogol
- ano errado na data da RSSSF — Remo 2-0 Pedreira-PA: RSSSF 2006-01-21, ogol 2007-01-21; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-3 Abaeté: RSSSF 2006-01-23, ogol 2007-01-23; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 5-1 Vênus-PA: RSSSF 2006-01-24, ogol 2007-01-24; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 1-2 Castanhal: RSSSF 2006-01-24, ogol 2007-01-24; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-0 Remo: RSSSF 2006-01-24, ogol 2007-01-24; fica a do ogol
- ano errado na data da RSSSF — Abaeté 0-0 Tuna Luso: RSSSF 2006-01-27, ogol 2007-01-27; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 0-1 Pedreira-PA: RSSSF 2006-01-27, ogol 2007-01-27; fica a do ogol
- ano errado na data da RSSSF — Castanhal 0-1 Ananindeua: RSSSF 2006-01-28, ogol 2007-01-28; fica a do ogol
- ano errado na data da RSSSF — Águia 1-0 Vênus-PA: RSSSF 2006-01-28, ogol 2007-01-28; fica a do ogol
- ano errado na data da RSSSF — Paysandu 1-1 Remo: RSSSF 2006-01-28, ogol 2007-01-28; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 0-1 Ananindeua: RSSSF 2006-01-31, ogol 2007-01-31; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 1-2 Abaeté: RSSSF 2006-01-31, ogol 2007-01-31; fica a do ogol
- ano errado na data da RSSSF — Paysandu 0-2 Tuna Luso: RSSSF 2006-01-31, ogol 2007-01-31; fica a do ogol
- ano errado na data da RSSSF — Remo 1-2 Castanhal: RSSSF 2006-02-01, ogol 2007-02-01; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 0-1 Paysandu: RSSSF 2006-02-04, ogol 2007-02-04; fica a do ogol
- ano errado na data da RSSSF — Castanhal 2-1 Vênus-PA: RSSSF 2006-02-04, ogol 2007-02-04; fica a do ogol
- ano errado na data da RSSSF — Remo 3-1 Águia: RSSSF 2006-02-04, ogol 2007-02-04; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 1-1 Abaeté: RSSSF 2006-02-04, ogol 2007-02-04; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 0-0 Tuna Luso: RSSSF 2006-02-04, ogol 2007-02-04; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-1 Ananindeua: RSSSF 2006-02-07, ogol 2007-02-07; fica a do ogol
- ano errado na data da RSSSF — Castanhal 2-2 Paysandu: RSSSF 2006-02-07, ogol 2007-02-07; fica a do ogol
- ano errado na data da RSSSF — Remo 4-1 Bragantino-PA: RSSSF 2006-02-07, ogol 2007-02-07; fica a do ogol
- ano errado na data da RSSSF — Abaeté 1-1 Águia: RSSSF 2006-02-07, ogol 2007-02-07; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 2-2 Pedreira-PA: RSSSF 2006-02-08, ogol 2007-02-08; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-1 Remo: RSSSF 2006-02-14, ogol 2007-02-14; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-0 Paysandu: RSSSF 2006-02-15, ogol 2007-02-15; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 0-1 Tuna Luso: RSSSF 2006-02-25, ogol 2007-02-25; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 0-5 Ananindeua: RSSSF 2006-03-04, ogol 2007-03-04; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 0-0 Bragantino-PA: RSSSF 2006-03-04, ogol 2007-03-04; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 2-3 Remo: RSSSF 2006-03-04, ogol 2007-03-04; fica a do ogol
- ano errado na data da RSSSF — Águia 1-0 Paysandu: RSSSF 2006-03-04, ogol 2007-03-04; fica a do ogol
- ano errado na data da RSSSF — Abaeté 2-0 Castanhal: RSSSF 2006-03-04, ogol 2007-03-04; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 0-1 Vênus-PA: RSSSF 2006-03-07, ogol 2007-03-07; fica a do ogol
- ano errado na data da RSSSF — Remo 3-1 Abaeté: RSSSF 2006-03-07, ogol 2007-03-07; fica a do ogol
- ano errado na data da RSSSF — Águia 2-2 Ananindeua: RSSSF 2006-03-07, ogol 2007-03-07; fica a do ogol
- ano errado na data da RSSSF — Castanhal 2-0 Tuna Luso: RSSSF 2006-03-07, ogol 2007-03-07; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-1 Pedreira-PA: RSSSF 2006-03-08, ogol 2007-03-08; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 2-1 Paysandu: RSSSF 2006-03-11, ogol 2007-03-11; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-1 Abaeté: RSSSF 2006-03-11, ogol 2007-03-11; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 1-1 Castanhal: RSSSF 2006-03-11, ogol 2007-03-11; fica a do ogol
- ano errado na data da RSSSF — Águia 1-1 Tuna Luso: RSSSF 2006-03-11, ogol 2007-03-11; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 1-2 Remo: RSSSF 2006-03-11, ogol 2007-03-11; fica a do ogol
- ano errado na data da RSSSF — Abaeté 1-2 Paysandu: RSSSF 2006-03-18, ogol 2007-03-18; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 1-1 Ananindeua: RSSSF 2006-03-18, ogol 2007-03-18; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 2-2 Águia: RSSSF 2006-03-18, ogol 2007-03-18; fica a do ogol
- ano errado na data da RSSSF — Castanhal 3-1 Pedreira-PA: RSSSF 2006-03-18, ogol 2007-03-18; fica a do ogol
- ano errado na data da RSSSF — Remo 4-0 Tuna Luso: RSSSF 2006-03-18, ogol 2007-03-18; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 2-1 Castanhal: RSSSF 2006-03-24, ogol 2007-03-24; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 0-0 Águia: RSSSF 2006-03-25, ogol 2007-03-25; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-1 Abaeté: RSSSF 2006-03-25, ogol 2007-03-25; fica a do ogol
- ano errado na data da RSSSF — Remo 0-0 Paysandu: RSSSF 2006-03-25, ogol 2007-03-25; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 0-0 Bragantino-PA: RSSSF 2006-03-28, ogol 2007-03-28; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 0-2 Paysandu: RSSSF 2006-03-28, ogol 2007-03-28; fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-3 Remo: RSSSF 2006-03-28, ogol 2007-03-28; fica a do ogol
- ano errado na data da RSSSF — Abaeté 2-1 Vênus-PA: RSSSF 2006-03-28, ogol 2007-03-28; fica a do ogol
- ano errado na data da RSSSF — Paysandu 1-2 Ananindeua: RSSSF 2006-04-01, ogol 2007-04-01; fica a do ogol
- ano errado na data da RSSSF — Vênus-PA 4-2 Castanhal: RSSSF 2006-04-01, ogol 2007-04-01; fica a do ogol
- ano errado na data da RSSSF — Águia 2-3 Remo: RSSSF 2006-04-01, ogol 2007-04-01; fica a do ogol
- ano errado na data da RSSSF — Abaeté 3-2 Bragantino-PA: RSSSF 2006-04-01, ogol 2007-04-01; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-1 Pedreira-PA: RSSSF 2006-04-01, ogol 2007-04-01; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 2-1 Bragantino-PA: RSSSF 2006-04-04, ogol 2007-04-04; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 0-4 Águia: RSSSF 2006-04-04, ogol 2007-04-04; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 1-1 Vênus-PA: RSSSF 2006-04-07, ogol 2007-04-07; fica a do ogol
- ano errado na data da RSSSF — Bragantino-PA 1-3 Remo: RSSSF 2006-04-08, ogol 2007-04-08; fica a do ogol
- ano errado na data da RSSSF — Águia 2-1 Abaeté: RSSSF 2006-04-08, ogol 2007-04-08; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-1 Tuna Luso: RSSSF 2006-04-09, ogol 2007-04-09; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-2 Castanhal: RSSSF 2006-04-09, ogol 2007-04-09; fica a do ogol
- ano errado na data da RSSSF — Remo 2-2 Ananindeua: RSSSF 2006-04-14, ogol 2007-04-14; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-1 Bragantino-PA: RSSSF 2006-04-15, ogol 2007-04-15; fica a do ogol
- ano errado na data da RSSSF — Castanhal 3-0 Águia: RSSSF 2006-04-15, ogol 2007-04-15; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 3-3 Vênus-PA: RSSSF 2006-04-15, ogol 2007-04-15; fica a do ogol
- ano errado na data da RSSSF — Abaeté 3-1 Pedreira-PA: RSSSF 2006-04-15, ogol 2007-04-15; fica a do ogol
- ano errado na data da RSSSF — Remo 1-0 Abaeté: RSSSF 2006-04-18, ogol 2007-04-18; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-6 Paysandu: RSSSF 2006-04-19, ogol 2007-04-19; fica a do ogol
- ano errado na data da RSSSF — Remo 4-1 Tuna Luso: RSSSF 2006-04-29, ogol 2007-04-29; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-1 Remo: RSSSF 2006-05-06, ogol 2007-05-06; fica a do ogol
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
- jogo só no ogol, incluído em 2nd Phase - 2nd Stage - Semifinal: Remo 2-0 Paysandu (2007-04-22)
- jogo só no ogol, incluído em 1st Phase: Águia 2-0 Pedreira-PA (2007-12-03)
- jogo só no ogol, incluído em 1st Phase: Vênus-PA 0-2 Bragantino-PA (2007-12-17)
- jogo só no ogol, incluído em 1st Phase: Águia 0-1 Bragantino-PA (2007-12-20)
- só na RSSSF (não achado no ogol): Vênus-PA 1-2 Bragantino-PA (2006-01-17)
- só na RSSSF (não achado no ogol): Águia 2-0 Bragantino-PA (2006-01-24)
- só na RSSSF (não achado no ogol): Águia 2-0 Pedreira-PA (2006-01-31)
- só na RSSSF (não achado no ogol): Paysandu 0-2 Remo (2006-04-22)

### 2008

- tabela publicada x jogos — Primeira fase / -: Paysandu tabela [9, 7, 0, 2, 19, 7] jogos [20, 14, 1, 5, 50, 25] — a tabela conta 9 jogos e as fontes trazem 20
- tabela publicada x jogos — Primeira fase / -: Ananindeua tabela [9, 6, 0, 3, 14, 8] jogos [22, 13, 4, 5, 41, 25] — a tabela conta 9 jogos e as fontes trazem 22
- tabela publicada x jogos — Primeira fase / -: Castanhal tabela [9, 5, 3, 1, 14, 8] jogos [21, 10, 8, 3, 41, 32] — a tabela conta 9 jogos e as fontes trazem 21
- tabela publicada x jogos — Primeira fase / -: Águia tabela [9, 5, 1, 3, 16, 7] jogos [21, 8, 3, 10, 33, 26] — a tabela conta 9 jogos e as fontes trazem 21
- tabela publicada x jogos — Primeira fase / -: Vila Rica tabela [9, 5, 1, 3, 17, 11] jogos [20, 8, 2, 10, 30, 32] — a tabela conta 9 jogos e as fontes trazem 20
- tabela publicada x jogos — Primeira fase / -: Tiradentes-PA tabela [9, 4, 2, 3, 12, 13] jogos [19, 7, 5, 7, 29, 27] — a tabela conta 9 jogos e as fontes trazem 19
- tabela publicada x jogos — Primeira fase / -: Remo tabela [9, 3, 2, 4, 6, 6] jogos [18, 10, 3, 5, 28, 15] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Tuna Luso tabela [9, 2, 2, 5, 8, 15] jogos [18, 4, 4, 10, 19, 36] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Pedreira-PA tabela [9, 2, 1, 6, 9, 23] jogos [23, 3, 1, 19, 22, 69] — a tabela conta 9 jogos e as fontes trazem 23
- tabela publicada x jogos — Primeira fase / -: São Raimundo-PA tabela [9, 0, 0, 9, 9, 25] jogos [22, 8, 3, 11, 35, 41] — a tabela conta 9 jogos e as fontes trazem 22
- tabela publicada x jogos — Primeira fase / -: Castanhal tabela [9, 5, 3, 1, 14, 8] jogos [17, 9, 5, 3, 27, 18] — a tabela conta 9 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Águia tabela [9, 5, 1, 3, 16, 7] jogos [17, 9, 4, 4, 29, 13] — a tabela conta 9 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Vila Rica tabela [9, 5, 1, 3, 17, 11] jogos [17, 11, 3, 3, 34, 17] — a tabela conta 9 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Tiradentes-PA tabela [9, 4, 2, 3, 12, 13] jogos [17, 7, 5, 5, 23, 22] — a tabela conta 9 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Pedreira-PA tabela [9, 2, 1, 6, 9, 23] jogos [17, 5, 3, 9, 21, 35] — a tabela conta 9 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: São Raimundo-PA tabela [9, 0, 0, 9, 9, 25] jogos [17, 4, 1, 12, 28, 42] — a tabela conta 9 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Remo tabela [9, 7, 1, 1, 22, 9] jogos [18, 10, 3, 5, 28, 15] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Paysandu tabela [9, 6, 1, 2, 24, 14] jogos [20, 14, 1, 5, 50, 25] — a tabela conta 9 jogos e as fontes trazem 20
- tabela publicada x jogos — Primeira fase / -: Ananindeua tabela [9, 5, 2, 2, 17, 11] jogos [22, 13, 4, 5, 41, 25] — a tabela conta 9 jogos e as fontes trazem 22
- tabela publicada x jogos — Primeira fase / -: São Raimundo-PA tabela [9, 5, 2, 2, 17, 12] jogos [22, 8, 3, 11, 35, 41] — a tabela conta 9 jogos e as fontes trazem 22
- tabela publicada x jogos — Primeira fase / -: Castanhal tabela [9, 4, 3, 2, 22, 19] jogos [21, 10, 8, 3, 41, 32] — a tabela conta 9 jogos e as fontes trazem 21
- tabela publicada x jogos — Primeira fase / -: Vila Rica tabela [9, 3, 1, 5, 12, 17] jogos [20, 8, 2, 10, 30, 32] — a tabela conta 9 jogos e as fontes trazem 20
- tabela publicada x jogos — Primeira fase / -: Tiradentes-PA tabela [9, 2, 3, 4, 14, 14] jogos [19, 7, 5, 7, 29, 27] — a tabela conta 9 jogos e as fontes trazem 19
- tabela publicada x jogos — Primeira fase / -: Tuna Luso tabela [9, 2, 2, 5, 11, 21] jogos [18, 4, 4, 10, 19, 36] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Águia tabela [9, 2, 1, 6, 11, 14] jogos [21, 8, 3, 10, 33, 26] — a tabela conta 9 jogos e as fontes trazem 21
- tabela publicada x jogos — Primeira fase / -: Pedreira-PA tabela [9, 1, 0, 8, 10, 29] jogos [23, 3, 1, 19, 22, 69] — a tabela conta 9 jogos e as fontes trazem 23
- tabela publicada x jogos — Primeira fase / -: Remo tabela [9, 7, 1, 1, 22, 9] jogos [18, 10, 3, 5, 28, 15] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Paysandu tabela [9, 6, 1, 2, 24, 14] jogos [20, 14, 1, 5, 50, 25] — a tabela conta 9 jogos e as fontes trazem 20
- tabela publicada x jogos — Primeira fase / -: Ananindeua tabela [9, 5, 2, 2, 17, 11] jogos [22, 13, 4, 5, 41, 25] — a tabela conta 9 jogos e as fontes trazem 22
- tabela publicada x jogos — Primeira fase / -: São Raimundo-PA tabela [9, 5, 2, 2, 17, 12] jogos [22, 8, 3, 11, 35, 41] — a tabela conta 9 jogos e as fontes trazem 22
- tabela publicada x jogos — Primeira fase / -: Castanhal tabela [9, 4, 3, 2, 22, 19] jogos [21, 10, 8, 3, 41, 32] — a tabela conta 9 jogos e as fontes trazem 21
- tabela publicada x jogos — Primeira fase / -: Vila Rica tabela [9, 3, 1, 5, 12, 17] jogos [20, 8, 2, 10, 30, 32] — a tabela conta 9 jogos e as fontes trazem 20
- tabela publicada x jogos — Primeira fase / -: Tiradentes-PA tabela [9, 2, 3, 4, 14, 14] jogos [19, 7, 5, 7, 29, 27] — a tabela conta 9 jogos e as fontes trazem 19
- tabela publicada x jogos — Primeira fase / -: Tuna Luso tabela [9, 2, 2, 5, 11, 21] jogos [18, 4, 4, 10, 19, 36] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Águia tabela [9, 2, 1, 6, 11, 14] jogos [21, 8, 3, 10, 33, 26] — a tabela conta 9 jogos e as fontes trazem 21
- tabela publicada x jogos — Primeira fase / -: Pedreira-PA tabela [9, 1, 0, 8, 10, 29] jogos [23, 3, 1, 19, 22, 69] — a tabela conta 9 jogos e as fontes trazem 23
- tabela publicada x jogos — Fase final / -: Águia tabela [20, 8, 3, 9, 31, 24] jogos [30, 12, 7, 11, 46, 33] — a tabela conta 20 jogos e as fontes trazem 30
- tabela publicada x jogos — Fase final / -: Castanhal tabela [19, 9, 7, 3, 37, 28] jogos [27, 13, 9, 5, 50, 38] — a tabela conta 19 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase final / -: Vila Rica tabela [18, 8, 2, 8, 29, 28] jogos [26, 14, 4, 8, 46, 34] — a tabela conta 18 jogos e as fontes trazem 26
- tabela publicada x jogos — Fase final / -: Tiradentes-PA tabela [18, 6, 5, 7, 26, 27] jogos [26, 9, 8, 9, 37, 36] — a tabela conta 18 jogos e as fontes trazem 26
- tabela publicada x jogos — Fase final / -: São Raimundo-PA tabela [19, 5, 3, 11, 27, 38] jogos [27, 9, 4, 14, 46, 55] — a tabela conta 19 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase final / -: Pedreira-PA tabela [18, 3, 1, 14, 19, 52] jogos [26, 6, 3, 17, 31, 64] — a tabela conta 18 jogos e as fontes trazem 26
- placar diferente no ogol — Águia x Vila Rica (2007-11-28): RSSSF 3-1, ogol 0-1; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 7 jogos (ex.: Ananindeua x Tuna Luso, ogol 2008-03-12); fica a do ogol
- ano errado na data da RSSSF — Remo 0-1 Pedreira-PA: RSSSF 2007-02-09, ogol 2008-02-09; fica a do ogol
- ano errado na data da RSSSF — Castanhal 4-3 Ananindeua: RSSSF 2007-02-10, ogol 2008-02-10; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 0-0 Tiradentes-PA: RSSSF 2007-02-10, ogol 2008-02-10; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-2 São Raimundo-PA: RSSSF 2007-02-10, ogol 2008-02-10; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 2-0 Águia: RSSSF 2007-02-14, ogol 2008-02-14; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 2-2 Tuna Luso: RSSSF 2007-02-17, ogol 2008-02-17; fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-1 Águia: RSSSF 2007-02-17, ogol 2008-02-17; fica a do ogol
- ano errado na data da RSSSF — Remo 0-1 Tiradentes-PA: RSSSF 2007-02-17, ogol 2008-02-17; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 0-1 Paysandu: RSSSF 2007-02-17, ogol 2008-02-17; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 3-1 São Raimundo-PA: RSSSF 2007-02-18, ogol 2008-02-18; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-0 Castanhal: RSSSF 2007-02-20, ogol 2008-02-20; fica a do ogol
- ano errado na data da RSSSF — Paysandu 1-0 Águia: RSSSF 2007-02-20, ogol 2008-02-20; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 0-4 Vila Rica: RSSSF 2007-02-20, ogol 2008-02-20; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 2-0 Tiradentes-PA: RSSSF 2007-02-21, ogol 2008-02-21; fica a do ogol
- ano errado na data da RSSSF — Remo 2-0 São Raimundo-PA: RSSSF 2007-02-21, ogol 2008-02-21; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 0-5 Paysandu: RSSSF 2007-02-23, ogol 2008-02-23; fica a do ogol
- ano errado na data da RSSSF — Águia 3-1 Pedreira-PA: RSSSF 2007-02-23, ogol 2008-02-23; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 3-2 São Raimundo-PA: RSSSF 2007-02-24, ogol 2008-02-24; fica a do ogol
- ano errado na data da RSSSF — Remo 1-1 Castanhal: RSSSF 2007-02-24, ogol 2008-02-24; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 1-0 Ananindeua: RSSSF 2007-02-24, ogol 2008-02-24; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 3-1 São Raimundo-PA: RSSSF 2007-02-27, ogol 2008-02-27; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 2-3 Vila Rica: RSSSF 2007-03-01, ogol 2008-03-01; fica a do ogol
- ano errado na data da RSSSF — Águia 0-1 Ananindeua: RSSSF 2007-03-01, ogol 2008-03-01; fica a do ogol
- ano errado na data da RSSSF — Paysandu 1-2 Remo: RSSSF 2007-03-02, ogol 2008-03-02; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 5-1 Pedreira-PA: RSSSF 2007-03-08, ogol 2008-03-08; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 0-1 Paysandu: RSSSF 2007-03-08, ogol 2008-03-08; fica a do ogol
- ano errado na data da RSSSF — Águia 4-0 Tuna Luso: RSSSF 2007-03-08, ogol 2008-03-08; fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-0 São Raimundo-PA: RSSSF 2007-03-08, ogol 2008-03-08; fica a do ogol
- ano errado na data da RSSSF — Remo 0-0 Vila Rica: RSSSF 2007-03-09, ogol 2008-03-09; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 1-2 Ananindeua: RSSSF 2007-03-15, ogol 2008-03-15; fica a do ogol
- ano errado na data da RSSSF — Águia 4-0 São Raimundo-PA: RSSSF 2007-03-15, ogol 2008-03-15; fica a do ogol
- ano errado na data da RSSSF — Castanhal 2-1 Paysandu: RSSSF 2007-03-16, ogol 2008-03-16; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 0-1 Remo: RSSSF 2007-03-16, ogol 2008-03-16; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 1-2 Tiradentes-PA: RSSSF 2007-03-16, ogol 2008-03-16; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 2-1 São Raimundo-PA: RSSSF 2007-03-18, ogol 2008-03-18; fica a do ogol
- ano errado na data da RSSSF — Paysandu 1-0 Tuna Luso: RSSSF 2007-03-25, ogol 2008-03-25; fica a do ogol
- ano errado na data da RSSSF — Castanhal 4-2 Vila Rica: RSSSF 2007-03-26, ogol 2008-03-26; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 1-3 Águia: RSSSF 2007-03-26, ogol 2008-03-26; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-0 Remo: RSSSF 2007-03-26, ogol 2008-03-26; fica a do ogol
- ano errado na data da RSSSF — Paysandu 1-2 Águia: RSSSF 2007-03-30, ogol 2008-03-30; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 0-0 Tuna Luso: RSSSF 2007-04-13, ogol 2008-04-13; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 0-3 Remo: RSSSF 2007-04-13, ogol 2008-04-13; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 0-1 Paysandu: RSSSF 2007-04-13, ogol 2008-04-13; fica a do ogol
- ano errado na data da RSSSF — Águia 1-1 Castanhal: RSSSF 2007-04-19, ogol 2008-04-19; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 2-5 Pedreira-PA: RSSSF 2007-04-20, ogol 2008-04-20; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 1-2 Remo: RSSSF 2007-04-20, ogol 2008-04-20; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-3 Vila Rica: RSSSF 2007-04-21, ogol 2008-04-21; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 3-2 Ananindeua: RSSSF 2007-04-21, ogol 2008-04-21; fica a do ogol
- ano errado na data da RSSSF — Águia 0-2 Paysandu: RSSSF 2007-04-26, ogol 2008-04-26; fica a do ogol
- ano errado na data da RSSSF — Castanhal 3-0 Tuna Luso: RSSSF 2007-04-26, ogol 2008-04-26; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 1-0 Pedreira-PA: RSSSF 2007-04-26, ogol 2008-04-26; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 1-1 Ananindeua: RSSSF 2007-04-27, ogol 2008-04-27; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 0-1 Remo: RSSSF 2007-04-27, ogol 2008-04-27; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-2 Tiradentes-PA: RSSSF 2007-05-01, ogol 2008-05-01; fica a do ogol
- ano errado na data da RSSSF — Pedreira-PA 0-4 Águia: RSSSF 2007-05-01, ogol 2008-05-01; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 3-2 Tuna Luso: RSSSF 2007-05-03, ogol 2008-05-03; fica a do ogol
- ano errado na data da RSSSF — Castanhal 2-5 Remo: RSSSF 2007-05-03, ogol 2008-05-03; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 2-0 Vila Rica: RSSSF 2007-05-04, ogol 2008-05-04; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-0 Águia: RSSSF 2007-05-10, ogol 2008-05-10; fica a do ogol
- ano errado na data da RSSSF — Castanhal 3-2 Pedreira-PA: RSSSF 2007-05-10, ogol 2008-05-10; fica a do ogol
- ano errado na data da RSSSF — Remo 2-0 Paysandu: RSSSF 2007-05-11, ogol 2008-05-11; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 2-1 Tuna Luso: RSSSF 2007-05-11, ogol 2008-05-11; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 2-2 Tiradentes-PA: RSSSF 2007-05-11, ogol 2008-05-11; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 2-1 Águia: RSSSF 2007-05-18, ogol 2008-05-18; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 0-2 Remo: RSSSF 2007-05-18, ogol 2008-05-18; fica a do ogol
- ano errado na data da RSSSF — Castanhal 3-2 Tiradentes-PA: RSSSF 2007-05-24, ogol 2008-05-24; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-0 Ananindeua: RSSSF 2007-05-25, ogol 2008-05-25; fica a do ogol
- ano errado na data da RSSSF — Remo 3-1 Águia: RSSSF 2007-05-26, ogol 2008-05-26; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-2 Castanhal: RSSSF 2007-05-31, ogol 2008-05-31; fica a do ogol
- ano errado na data da RSSSF — Remo 2-2 Tuna Luso: RSSSF 2007-06-01, ogol 2008-06-01; fica a do ogol
- ano errado na data da RSSSF — Tiradentes-PA 1-3 Vila Rica: RSSSF 2007-06-01, ogol 2008-06-01; fica a do ogol
- ano errado na data da RSSSF — Águia 0-2 Tiradentes-PA: RSSSF 2007-06-04, ogol 2008-06-04; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 2-4 Castanhal: RSSSF 2007-06-07, ogol 2008-06-07; fica a do ogol
- ano errado na data da RSSSF — Remo 2-3 Ananindeua: RSSSF 2007-06-07, ogol 2008-06-07; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-5 Paysandu: RSSSF 2007-06-08, ogol 2008-06-08; fica a do ogol
- ano errado na data da RSSSF — Remo 1-1 São Raimundo-PA: RSSSF 2007-06-12, ogol 2008-06-12; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-2 Ananindeua: RSSSF 2007-06-14, ogol 2008-06-14; fica a do ogol
- ano errado na data da RSSSF — Águia 1-1 Remo: RSSSF 2007-06-26, ogol 2008-06-26; fica a do ogol
- ano errado na data da RSSSF — Remo 2-1 Águia: RSSSF 2007-06-29, ogol 2008-06-29; fica a do ogol
- jogo só no ogol, incluído em First Phase: Castanhal 1-0 Pedreira-PA (2008-03-02)
- jogo só no ogol, incluído em First Phase: Águia 2-2 Ananindeua (2008-04-06)
- jogo só no ogol, incluído em First Phase: Ananindeua 1-1 Castanhal (2008-04-12)
- jogo só no ogol, incluído em First Phase: Águia 3-1 Vila Rica (2008-04-12)
- jogo só no ogol, incluído em First Phase: Pedreira-PA 0-3 Tiradentes-PA (2008-05-17)
- jogo só no ogol, incluído em First Phase: Paysandu 1-3 Ananindeua (2008-05-18)
- jogo só no ogol, incluído em First Phase: São Raimundo-PA 3-3 Castanhal (2008-05-18)
- jogo só no ogol, incluído em First Phase: Pedreira-PA 1-6 Paysandu (2008-05-25)
- jogo só no ogol, incluído em First Phase: São Raimundo-PA 1-0 Vila Rica (2008-05-25)
- jogo só no ogol, incluído em First Phase: Ananindeua 4-2 Pedreira-PA (2008-05-31)
- jogo só no ogol, incluído em First Phase: São Raimundo-PA 2-1 Águia (2008-06-01)
- jogo só no ogol, incluído em First Phase: São Raimundo-PA 3-0 Pedreira-PA (2008-06-07)
- jogo só no ogol, incluído em Final: Remo 3-2 Paysandu (2008-06-22)
- só na RSSSF (não achado no ogol): Águia 0-1 Vila Rica (2007-11-28)
- só na RSSSF (não achado no ogol): Pedreira-PA 0-1 Castanhal (2007-03-02)
- só na RSSSF (não achado no ogol): Ananindeua 1-1 Castanhal (2007-03-29)
- só na RSSSF (não achado no ogol): Ananindeua 2-2 Águia (2007-04-06)
- só na RSSSF (não achado no ogol): Tiradentes-PA 3-0 Pedreira-PA (2007-05-17)
- só na RSSSF (não achado no ogol): Ananindeua 3-1 Paysandu (2007-05-18)
- só na RSSSF (não achado no ogol): Castanhal 3-3 São Raimundo-PA (2007-05-18)
- só na RSSSF (não achado no ogol): Paysandu 6-1 Pedreira-PA (2007-05-25)
- só na RSSSF (não achado no ogol): Vila Rica 0-1 São Raimundo-PA (2007-05-25)
- só na RSSSF (não achado no ogol): Pedreira-PA 2-4 Ananindeua (2007-05-31)
- só na RSSSF (não achado no ogol): Águia 1-2 São Raimundo-PA (2007-06-01)
- só na RSSSF (não achado no ogol): Pedreira-PA 0-3 São Raimundo-PA (2007-06-07)
- só na RSSSF (não achado no ogol): Paysandu 2-3 Remo (2007-06-22)
- vice pela Wikipédia (sem final de dois clubes): Águia

### 2009

- tabela publicada x jogos — Segunda fase / -: São Raimundo-PA tabela [7, 4, 1, 2, 13, 7] jogos [16, 8, 3, 5, 25, 19] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Castanhal tabela [7, 3, 1, 3, 12, 11] jogos [16, 9, 4, 3, 27, 15] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Vila Rica tabela [7, 2, 2, 3, 9, 10] jogos [16, 7, 4, 5, 20, 15] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Carajás tabela [7, 1, 1, 5, 7, 19] jogos [16, 5, 4, 7, 24, 26] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: São Raimundo-PA tabela [7, 5, 1, 1, 14, 8] jogos [34, 17, 6, 11, 57, 56] — a tabela conta 7 jogos e as fontes trazem 34
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [7, 5, 1, 1, 13, 9] jogos [24, 17, 3, 4, 64, 34] — a tabela conta 7 jogos e as fontes trazem 24
- tabela publicada x jogos — Segunda fase / -: Remo tabela [7, 4, 2, 1, 16, 7] jogos [20, 10, 6, 4, 38, 26] — a tabela conta 7 jogos e as fontes trazem 20
- tabela publicada x jogos — Segunda fase / -: Águia tabela [7, 4, 2, 1, 15, 10] jogos [17, 8, 3, 6, 32, 28] — a tabela conta 7 jogos e as fontes trazem 17
- tabela publicada x jogos — Segunda fase / -: Vila Rica tabela [7, 2, 1, 4, 7, 10] jogos [23, 9, 5, 9, 27, 25] — a tabela conta 7 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Castanhal tabela [7, 2, 0, 5, 9, 16] jogos [27, 12, 4, 11, 44, 43] — a tabela conta 7 jogos e as fontes trazem 27
- tabela publicada x jogos — Segunda fase / -: Carajás tabela [7, 1, 2, 4, 12, 15] jogos [24, 6, 6, 12, 37, 45] — a tabela conta 7 jogos e as fontes trazem 24
- tabela publicada x jogos — Segunda fase / -: Ananindeua tabela [7, 0, 1, 6, 7, 18] jogos [15, 1, 3, 11, 17, 32] — a tabela conta 7 jogos e as fontes trazem 15
- placar diferente no ogol — Castanhal x Carajás (2008-11-18): RSSSF 4-1, ogol 2-1; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 4 jogos (ex.: Vila Rica x Águia, ogol 2009-02-11); fica a do ogol
- ano errado na data da RSSSF — Paysandu 4-3 Vila Rica: RSSSF 2008-01-17, ogol 2009-01-17; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 3-3 Castanhal: RSSSF 2008-01-17, ogol 2009-01-17; fica a do ogol
- ano errado na data da RSSSF — Remo 1-5 São Raimundo-PA: RSSSF 2008-01-18, ogol 2009-01-18; fica a do ogol
- ano errado na data da RSSSF — Águia 5-2 Carajás: RSSSF 2008-01-18, ogol 2009-01-18; fica a do ogol
- ano errado na data da RSSSF — Carajás 0-2 Remo: RSSSF 2008-01-21, ogol 2009-01-21; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 1-0 Ananindeua: RSSSF 2008-01-21, ogol 2009-01-21; fica a do ogol
- ano errado na data da RSSSF — Águia 2-2 São Raimundo-PA: RSSSF 2008-01-21, ogol 2009-01-21; fica a do ogol
- ano errado na data da RSSSF — Remo 2-2 Vila Rica: RSSSF 2008-01-24, ogol 2009-01-24; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 3-0 Águia: RSSSF 2008-01-25, ogol 2009-01-25; fica a do ogol
- ano errado na data da RSSSF — Paysandu 4-1 Carajás: RSSSF 2008-01-25, ogol 2009-01-25; fica a do ogol
- ano errado na data da RSSSF — Castanhal 0-1 São Raimundo-PA: RSSSF 2008-01-28, ogol 2009-01-28; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 1-2 Castanhal: RSSSF 2008-02-03, ogol 2009-02-03; fica a do ogol
- ano errado na data da RSSSF — Carajás 0-2 São Raimundo-PA: RSSSF 2008-02-04, ogol 2009-02-04; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 1-1 Paysandu: RSSSF 2008-02-04, ogol 2009-02-04; fica a do ogol
- ano errado na data da RSSSF — Carajás 2-1 Ananindeua: RSSSF 2008-02-07, ogol 2009-02-07; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 1-0 São Raimundo-PA: RSSSF 2008-02-07, ogol 2009-02-07; fica a do ogol
- ano errado na data da RSSSF — Águia 2-1 Castanhal: RSSSF 2008-02-07, ogol 2009-02-07; fica a do ogol
- ano errado na data da RSSSF — Remo 2-2 Paysandu: RSSSF 2008-02-08, ogol 2009-02-08; fica a do ogol
- ano errado na data da RSSSF — Castanhal 2-1 Remo: RSSSF 2008-02-15, ogol 2009-02-15; fica a do ogol
- ano errado na data da RSSSF — Carajás 1-1 Vila Rica: RSSSF 2008-02-15, ogol 2009-02-15; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 0-3 São Raimundo-PA: RSSSF 2008-02-15, ogol 2009-02-15; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-1 Águia: RSSSF 2008-02-15, ogol 2009-02-15; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 1-1 Remo: RSSSF 2008-02-18, ogol 2009-02-18; fica a do ogol
- ano errado na data da RSSSF — Paysandu 6-4 Castanhal: RSSSF 2008-02-19, ogol 2009-02-19; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 0-3 Paysandu: RSSSF 2008-02-26, ogol 2009-02-26; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-3 São Raimundo-PA: RSSSF 2008-03-01, ogol 2009-03-01; fica a do ogol
- ano errado na data da RSSSF — Castanhal 3-1 Ananindeua: RSSSF 2008-03-07, ogol 2009-03-07; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 1-2 Paysandu: RSSSF 2008-03-08, ogol 2009-03-08; fica a do ogol
- ano errado na data da RSSSF — Carajás 2-2 Águia: RSSSF 2008-03-08, ogol 2009-03-08; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 1-1 Remo: RSSSF 2008-03-08, ogol 2009-03-08; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 0-0 Vila Rica: RSSSF 2008-03-11, ogol 2009-03-11; fica a do ogol
- ano errado na data da RSSSF — Remo 2-1 Carajás: RSSSF 2008-03-11, ogol 2009-03-11; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 2-1 Águia: RSSSF 2008-03-11, ogol 2009-03-11; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-2 Castanhal: RSSSF 2008-03-12, ogol 2009-03-12; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 0-2 Remo: RSSSF 2008-03-14, ogol 2009-03-14; fica a do ogol
- ano errado na data da RSSSF — Águia 3-1 Ananindeua: RSSSF 2008-03-14, ogol 2009-03-14; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 3-1 Castanhal: RSSSF 2008-03-15, ogol 2009-03-15; fica a do ogol
- ano errado na data da RSSSF — Carajás 3-3 Paysandu: RSSSF 2008-03-15, ogol 2009-03-15; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 2-3 Carajás: RSSSF 2008-03-21, ogol 2009-03-21; fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-3 Águia: RSSSF 2008-03-22, ogol 2009-03-22; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 3-1 Vila Rica: RSSSF 2008-03-22, ogol 2009-03-22; fica a do ogol
- ano errado na data da RSSSF — Paysandu 1-0 Remo: RSSSF 2008-03-22, ogol 2009-03-22; fica a do ogol
- ano errado na data da RSSSF — Paysandu 1-0 Ananindeua: RSSSF 2008-03-25, ogol 2009-03-25; fica a do ogol
- ano errado na data da RSSSF — Castanhal 0-2 Vila Rica: RSSSF 2008-03-25, ogol 2009-03-25; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 2-1 Carajás: RSSSF 2008-03-25, ogol 2009-03-25; fica a do ogol
- ano errado na data da RSSSF — Remo 2-2 Águia: RSSSF 2008-03-26, ogol 2009-03-26; fica a do ogol
- ano errado na data da RSSSF — Carajás 1-2 Castanhal: RSSSF 2008-03-28, ogol 2009-03-28; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 1-2 Paysandu: RSSSF 2008-03-28, ogol 2009-03-28; fica a do ogol
- ano errado na data da RSSSF — Águia 2-1 Vila Rica: RSSSF 2008-03-28, ogol 2009-03-28; fica a do ogol
- ano errado na data da RSSSF — Ananindeua 2-6 Remo: RSSSF 2008-03-29, ogol 2009-03-29; fica a do ogol
- ano errado na data da RSSSF — Vila Rica 2-1 Carajás: RSSSF 2008-04-02, ogol 2009-04-02; fica a do ogol
- ano errado na data da RSSSF — Paysandu 1-2 Remo: RSSSF 2008-04-12, ogol 2009-04-12; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 3-2 Águia: RSSSF 2008-04-12, ogol 2009-04-12; fica a do ogol
- ano errado na data da RSSSF — Remo 1-1 São Raimundo-PA: RSSSF 2008-04-19, ogol 2009-04-19; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 2-1 Remo: RSSSF 2008-04-26, ogol 2009-04-26; fica a do ogol
- jogo só no ogol, incluído em Second Phase - First Stage - Preliminary: Castanhal 0-2 Paysandu (2009-01-21)
- jogo só no ogol, incluído em Second Phase - First Stage - Preliminary: Águia 1-2 Remo (2009-02-03)
- jogo só no ogol, incluído em Second Phase - First Stage - Preliminary: Castanhal 4-1 Carajás (2009-02-11)
- jogo só no ogol, incluído em Second Phase - Second Stage - Preliminary: Águia 2-1 Paysandu (2009-04-03)
- jogo só no ogol, incluído em Second Phase - Second Stage - Preliminary: São Raimundo-PA 2-1 Ananindeua (2009-04-03)
- jogo só no ogol, incluído em Second Phase - Second Stage - Preliminary: Remo 3-0 Castanhal (2009-04-03)
- jogo só no ogol, incluído em Final: Paysandu 6-1 São Raimundo-PA (2009-05-03)
- jogo só no ogol, incluído em Final: São Raimundo-PA 2-3 Paysandu (2009-05-10)
- só na RSSSF (não achado no ogol): Castanhal 2-1 Carajás (2008-11-18)
- só na RSSSF (não achado no ogol): Castanhal 0-2 Paysandu (2008-01-20)
- só na RSSSF (não achado no ogol): Águia 1-2 Remo (2008-02-01)
- só na RSSSF (não achado no ogol): Águia 2-1 Paysandu (2008-04-02)
- só na RSSSF (não achado no ogol): São Raimundo-PA 2-1 Ananindeua (2008-04-02)
- só na RSSSF (não achado no ogol): Remo 3-0 Castanhal (2008-04-02)
- só na RSSSF (não achado no ogol): São Raimundo-PA 1-6 Paysandu (2008-05-03)
- só na RSSSF (não achado no ogol): Paysandu 3-2 São Raimundo-PA (2008-05-09)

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
- tabela publicada x jogos — Segunda fase / -: Independente Tucuruí tabela [7, 5, 0, 2, 13, 8] jogos [23, 11, 4, 8, 42, 33] — a tabela conta 7 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Cametá tabela [7, 5, 0, 2, 11, 8] jogos [23, 10, 4, 9, 49, 45] — a tabela conta 7 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: São Raimundo-PA tabela [7, 4, 1, 2, 14, 8] jogos [16, 6, 4, 6, 26, 27] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Remo tabela [7, 4, 1, 2, 13, 9] jogos [19, 11, 4, 4, 32, 21] — a tabela conta 7 jogos e as fontes trazem 19
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [7, 2, 2, 3, 10, 11] jogos [21, 11, 5, 5, 52, 40] — a tabela conta 7 jogos e as fontes trazem 21
- tabela publicada x jogos — Segunda fase / -: Águia tabela [7, 2, 1, 4, 9, 12] jogos [16, 3, 4, 9, 22, 33] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Castanhal tabela [7, 1, 2, 4, 3, 7] jogos [22, 6, 7, 9, 29, 31] — a tabela conta 7 jogos e as fontes trazem 22
- tabela publicada x jogos — Segunda fase / -: Tuna Luso tabela [7, 1, 1, 5, 6, 16] jogos [22, 7, 6, 9, 24, 33] — a tabela conta 7 jogos e as fontes trazem 22
- data diferente entre RSSSF e ogol (mais de 3 dias) em 3 jogos (ex.: Tuna Luso x Independente Tucuruí, ogol 2011-02-12); fica a do ogol
- ano errado na data da RSSSF — Águia 1-1 Tuna Luso: RSSSF 2010-01-22, ogol 2011-01-22; fica a do ogol
- ano errado na data da RSSSF — Paysandu 4-2 Castanhal: RSSSF 2010-01-23, ogol 2011-01-23; fica a do ogol
- ano errado na data da RSSSF — Cametá 1-5 Independente Tucuruí: RSSSF 2010-01-23, ogol 2011-01-23; fica a do ogol
- ano errado na data da RSSSF — Remo 3-0 São Raimundo-PA: RSSSF 2010-01-24, ogol 2011-01-24; fica a do ogol
- ano errado na data da RSSSF — Águia 0-0 São Raimundo-PA: RSSSF 2010-01-27, ogol 2011-01-27; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 2-3 Paysandu: RSSSF 2010-01-29, ogol 2011-01-29; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 0-0 Castanhal: RSSSF 2010-01-30, ogol 2011-01-30; fica a do ogol
- ano errado na data da RSSSF — Cametá 2-2 Remo: RSSSF 2010-01-30, ogol 2011-01-30; fica a do ogol
- ano errado na data da RSSSF — Remo 1-0 Águia: RSSSF 2010-02-02, ogol 2011-02-02; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 1-2 Cametá: RSSSF 2010-02-02, ogol 2011-02-02; fica a do ogol
- ano errado na data da RSSSF — Castanhal 3-1 Independente Tucuruí: RSSSF 2010-02-02, ogol 2011-02-02; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-0 Tuna Luso: RSSSF 2010-02-03, ogol 2011-02-03; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 2-1 Águia: RSSSF 2010-02-05, ogol 2011-02-05; fica a do ogol
- ano errado na data da RSSSF — Paysandu 4-3 Cametá: RSSSF 2010-02-06, ogol 2011-02-06; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 3-3 Tuna Luso: RSSSF 2010-02-06, ogol 2011-02-06; fica a do ogol
- ano errado na data da RSSSF — Remo 3-1 Paysandu: RSSSF 2010-02-13, ogol 2011-02-13; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 2-0 São Raimundo-PA: RSSSF 2010-02-16, ogol 2011-02-16; fica a do ogol
- ano errado na data da RSSSF — Cametá 4-1 Castanhal: RSSSF 2010-02-20, ogol 2011-02-20; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 0-0 Remo: RSSSF 2010-02-20, ogol 2011-02-20; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 3-2 Paysandu: RSSSF 2010-02-27, ogol 2011-02-27; fica a do ogol
- ano errado na data da RSSSF — Águia 1-1 Castanhal: RSSSF 2010-02-27, ogol 2011-02-27; fica a do ogol
- ano errado na data da RSSSF — Cametá 2-2 Tuna Luso: RSSSF 2010-02-27, ogol 2011-02-27; fica a do ogol
- ano errado na data da RSSSF — Remo 1-0 Independente Tucuruí: RSSSF 2010-02-27, ogol 2011-02-27; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 3-3 Paysandu: RSSSF 2010-03-09, ogol 2011-03-09; fica a do ogol
- ano errado na data da RSSSF — Cametá 4-1 Remo: RSSSF 2010-03-10, ogol 2011-03-10; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-1 Independente Tucuruí: RSSSF 2010-03-13, ogol 2011-03-13; fica a do ogol
- ano errado na data da RSSSF — Remo 3-3 Cametá: RSSSF 2010-03-14, ogol 2011-03-14; fica a do ogol
- ano errado na data da RSSSF — Cametá 1-2 Paysandu: RSSSF 2010-03-20, ogol 2011-03-20; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-2 Cametá: RSSSF 2010-03-24, ogol 2011-03-24; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 2-3 Cametá: RSSSF 2010-04-02, ogol 2011-04-02; fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-1 Paysandu: RSSSF 2010-04-02, ogol 2011-04-02; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-0 Águia: RSSSF 2010-04-03, ogol 2011-04-03; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 3-1 Remo: RSSSF 2010-04-03, ogol 2011-04-03; fica a do ogol
- ano errado na data da RSSSF — Castanhal 0-0 Tuna Luso: RSSSF 2010-04-09, ogol 2011-04-09; fica a do ogol
- ano errado na data da RSSSF — Paysandu 0-2 Independente Tucuruí: RSSSF 2010-04-10, ogol 2011-04-10; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 1-1 Águia: RSSSF 2010-04-10, ogol 2011-04-10; fica a do ogol
- ano errado na data da RSSSF — Remo 1-0 Cametá: RSSSF 2010-04-11, ogol 2011-04-11; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 2-0 Castanhal: RSSSF 2010-04-16, ogol 2011-04-16; fica a do ogol
- ano errado na data da RSSSF — Águia 1-3 Remo: RSSSF 2010-04-16, ogol 2011-04-16; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-3 Paysandu: RSSSF 2010-04-17, ogol 2011-04-17; fica a do ogol
- ano errado na data da RSSSF — Cametá 1-0 São Raimundo-PA: RSSSF 2010-04-17, ogol 2011-04-17; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-4 São Raimundo-PA: RSSSF 2010-04-20, ogol 2011-04-20; fica a do ogol
- ano errado na data da RSSSF — Remo 1-0 Castanhal: RSSSF 2010-04-20, ogol 2011-04-20; fica a do ogol
- ano errado na data da RSSSF — Águia 0-2 Independente Tucuruí: RSSSF 2010-04-23, ogol 2011-04-23; fica a do ogol
- ano errado na data da RSSSF — Cametá 2-1 Paysandu: RSSSF 2010-04-24, ogol 2011-04-24; fica a do ogol
- ano errado na data da RSSSF — Paysandu 1-1 Remo: RSSSF 2010-05-01, ogol 2011-05-01; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 1-0 Castanhal: RSSSF 2010-05-01, ogol 2011-05-01; fica a do ogol
- ano errado na data da RSSSF — Águia 3-1 Paysandu: RSSSF 2010-05-07, ogol 2011-05-07; fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-0 Cametá: RSSSF 2010-05-07, ogol 2011-05-07; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 4-1 Independente Tucuruí: RSSSF 2010-05-08, ogol 2011-05-08; fica a do ogol
- ano errado na data da RSSSF — Remo 5-2 Tuna Luso: RSSSF 2010-05-09, ogol 2011-05-09; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-1 São Raimundo-PA: RSSSF 2010-05-15, ogol 2011-05-15; fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-2 Águia: RSSSF 2010-05-15, ogol 2011-05-15; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-2 Cametá: RSSSF 2010-05-15, ogol 2011-05-15; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 2-1 Remo: RSSSF 2010-05-15, ogol 2011-05-15; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 3-2 Cametá: RSSSF 2010-05-21, ogol 2011-05-21; fica a do ogol
- ano errado na data da RSSSF — Remo 1-0 Independente Tucuruí: RSSSF 2010-05-22, ogol 2011-05-22; fica a do ogol
- ano errado na data da RSSSF — Cametá 3-0 São Raimundo-PA: RSSSF 2010-05-28, ogol 2011-05-28; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 2-0 Remo: RSSSF 2010-05-29, ogol 2011-05-29; fica a do ogol
- ano errado na data da RSSSF — Cametá 1-2 Independente Tucuruí: RSSSF 2010-06-05, ogol 2011-06-05; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 2-2 Cametá: RSSSF 2010-06-12, ogol 2011-06-12; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 2-2 Paysandu: RSSSF 2010-06-19, ogol 2011-06-19; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-3 Independente Tucuruí: RSSSF 2010-06-26, ogol 2011-06-26; fica a do ogol
- jogo só no ogol, incluído em 1st Phase: Castanhal 0-2 Remo (2011-02-05)
- jogo só no ogol, incluído em 1st Phase: Paysandu 5-2 Águia (2011-02-17)
- jogo só no ogol, incluído em 1st Phase: Independente Tucuruí 2-0 Tuna Luso (2011-05-01)
- jogo só no ogol, incluído em 1st Phase: Cametá 3-2 Águia (2011-05-01)
- só na RSSSF (não achado no ogol): Castanhal 0-2 Remo (2010-02-06)
- só na RSSSF (não achado no ogol): Paysandu 5-2 Águia (2010-02-16)
- só na RSSSF (não achado no ogol): Independente Tucuruí 2-0 Tuna Luso (2010-04-30)
- só na RSSSF (não achado no ogol): Cametá 3-2 Águia (2010-04-30)

### 2012

- tabela publicada x jogos — 3º Turno / -: Remo tabela [7, 4, 3, 0, 14, 6] jogos [8, 4, 4, 0, 15, 7] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — 3º Turno / -: Águia tabela [7, 3, 2, 2, 12, 11] jogos [8, 3, 3, 2, 14, 13] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — 3º Turno / -: São Francisco-PA tabela [7, 3, 1, 3, 15, 14] jogos [9, 3, 3, 3, 18, 17] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — 3º Turno / -: Independente Tucuruí tabela [7, 2, 3, 2, 13, 12] jogos [8, 2, 3, 3, 14, 15] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — 3º Turno / -: São Raimundo-PA tabela [7, 1, 3, 3, 8, 10] jogos [8, 2, 3, 3, 11, 11] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — 3º Turno / -: Remo tabela [7, 4, 3, 0, 14, 6] jogos [8, 4, 4, 0, 15, 7] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — 3º Turno / -: Águia tabela [7, 3, 2, 2, 12, 11] jogos [8, 3, 3, 2, 14, 13] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — 3º Turno / -: São Francisco-PA tabela [7, 3, 1, 3, 15, 14] jogos [9, 3, 3, 3, 18, 17] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — 3º Turno / -: Independente Tucuruí tabela [7, 2, 3, 2, 13, 12] jogos [8, 2, 3, 3, 14, 15] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — 3º Turno / -: São Raimundo-PA tabela [7, 1, 3, 3, 8, 10] jogos [8, 2, 3, 3, 11, 11] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Águia tabela [22, 10, 4, 8, 32, 31] jogos [22, 10, 3, 9, 31, 31] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: São Francisco-PA tabela [23, 9, 7, 7, 37, 33] jogos [25, 9, 9, 7, 40, 36] — a tabela conta 23 jogos e as fontes trazem 25
- tabela publicada x jogos — Fase final / -: Paysandu tabela [16, 6, 4, 6, 18, 17] jogos [16, 7, 3, 6, 18, 16] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: São Raimundo-PA tabela [14, 3, 6, 5, 16, 19] jogos [12, 3, 4, 5, 13, 16] — a tabela conta 14 jogos e as fontes trazem 12
- data diferente entre RSSSF e ogol (mais de 3 dias) em 3 jogos (ex.: Cametá x Tuna Luso, ogol 2012-02-11); fica a do ogol
- ano errado na data da RSSSF — Paysandu 1-2 Cametá: RSSSF 2011-01-14, ogol 2012-01-14; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 1-1 São Francisco-PA: RSSSF 2011-01-14, ogol 2012-01-14; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 1-2 Tuna Luso: RSSSF 2011-01-14, ogol 2012-01-14; fica a do ogol
- ano errado na data da RSSSF — Remo 1-0 Águia: RSSSF 2011-01-15, ogol 2012-01-15; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 0-1 Águia: RSSSF 2011-01-17, ogol 2012-01-17; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 2-1 Paysandu: RSSSF 2011-01-17, ogol 2012-01-17; fica a do ogol
- ano errado na data da RSSSF — Cametá 1-0 Independente Tucuruí: RSSSF 2011-01-18, ogol 2012-01-18; fica a do ogol
- ano errado na data da RSSSF — Remo 1-0 São Raimundo-PA: RSSSF 2011-01-18, ogol 2012-01-18; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-1 Tuna Luso: RSSSF 2011-01-20, ogol 2012-01-20; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 1-1 Cametá: RSSSF 2011-01-21, ogol 2012-01-21; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 0-1 Remo: RSSSF 2011-01-21, ogol 2012-01-21; fica a do ogol
- ano errado na data da RSSSF — Águia 3-1 São Raimundo-PA: RSSSF 2011-01-22, ogol 2012-01-22; fica a do ogol
- ano errado na data da RSSSF — Cametá 2-2 Remo: RSSSF 2011-01-24, ogol 2012-01-24; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 2-1 Tuna Luso: RSSSF 2011-01-25, ogol 2012-01-25; fica a do ogol
- ano errado na data da RSSSF — Águia 2-1 Paysandu: RSSSF 2011-01-25, ogol 2012-01-25; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 1-1 São Francisco-PA: RSSSF 2011-01-25, ogol 2012-01-25; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 3-1 São Francisco-PA: RSSSF 2011-01-28, ogol 2012-01-28; fica a do ogol
- ano errado na data da RSSSF — Cametá 0-0 Águia: RSSSF 2011-01-28, ogol 2012-01-28; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-0 Remo: RSSSF 2011-01-29, ogol 2012-01-29; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 2-2 Independente Tucuruí: RSSSF 2011-01-29, ogol 2012-01-29; fica a do ogol
- ano errado na data da RSSSF — Remo 1-2 Tuna Luso: RSSSF 2011-02-01, ogol 2012-02-01; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 1-2 Paysandu: RSSSF 2011-02-01, ogol 2012-02-01; fica a do ogol
- ano errado na data da RSSSF — Águia 3-2 São Francisco-PA: RSSSF 2011-02-01, ogol 2012-02-01; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 1-1 Cametá: RSSSF 2011-02-01, ogol 2012-02-01; fica a do ogol
- ano errado na data da RSSSF — Paysandu 0-1 São Raimundo-PA: RSSSF 2011-02-05, ogol 2012-02-05; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 2-0 Remo: RSSSF 2011-02-05, ogol 2012-02-05; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-1 Cametá: RSSSF 2011-02-05, ogol 2012-02-05; fica a do ogol
- ano errado na data da RSSSF — Águia 1-2 Independente Tucuruí: RSSSF 2011-02-05, ogol 2012-02-05; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 4-1 Cametá: RSSSF 2011-02-08, ogol 2012-02-08; fica a do ogol
- ano errado na data da RSSSF — Remo 4-2 Águia: RSSSF 2011-02-09, ogol 2012-02-09; fica a do ogol
- ano errado na data da RSSSF — Cametá 4-1 Águia: RSSSF 2011-02-16, ogol 2012-02-16; fica a do ogol
- ano errado na data da RSSSF — Águia 3-1 Cametá: RSSSF 2011-02-25, ogol 2012-02-25; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 1-0 São Raimundo-PA: RSSSF 2011-03-01, ogol 2012-03-01; fica a do ogol
- ano errado na data da RSSSF — Águia 2-1 Tuna Luso: RSSSF 2011-03-03, ogol 2012-03-03; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 2-0 Cametá: RSSSF 2011-03-03, ogol 2012-03-03; fica a do ogol
- ano errado na data da RSSSF — Paysandu 0-3 São Francisco-PA: RSSSF 2011-03-04, ogol 2012-03-04; fica a do ogol
- ano errado na data da RSSSF — Cametá 6-4 São Francisco-PA: RSSSF 2011-03-08, ogol 2012-03-08; fica a do ogol
- ano errado na data da RSSSF — Remo 2-1 Independente Tucuruí: RSSSF 2011-03-11, ogol 2012-03-11; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 3-1 São Raimundo-PA: RSSSF 2011-03-18, ogol 2012-03-18; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-1 Águia: RSSSF 2011-03-18, ogol 2012-03-18; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 3-3 Independente Tucuruí: RSSSF 2011-03-18, ogol 2012-03-18; fica a do ogol
- ano errado na data da RSSSF — Remo 2-0 Cametá: RSSSF 2011-03-19, ogol 2012-03-19; fica a do ogol
- ano errado na data da RSSSF — Águia 3-0 Cametá: RSSSF 2011-03-24, ogol 2012-03-24; fica a do ogol
- ano errado na data da RSSSF — Remo 0-0 Paysandu: RSSSF 2011-03-25, ogol 2012-03-25; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 2-0 Tuna Luso: RSSSF 2011-03-25, ogol 2012-03-25; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-2 Independente Tucuruí: RSSSF 2011-03-28, ogol 2012-03-28; fica a do ogol
- ano errado na data da RSSSF — Cametá 1-1 São Raimundo-PA: RSSSF 2011-03-28, ogol 2012-03-28; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 1-2 Águia: RSSSF 2011-03-28, ogol 2012-03-28; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 2-2 Remo: RSSSF 2011-03-29, ogol 2012-03-29; fica a do ogol
- ano errado na data da RSSSF — Remo 3-1 São Francisco-PA: RSSSF 2011-04-01, ogol 2012-04-01; fica a do ogol
- ano errado na data da RSSSF — São Raimundo-PA 0-1 Paysandu: RSSSF 2011-04-01, ogol 2012-04-01; fica a do ogol
- ano errado na data da RSSSF — Cametá 1-1 Tuna Luso: RSSSF 2011-04-01, ogol 2012-04-01; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 1-1 Águia: RSSSF 2011-04-01, ogol 2012-04-01; fica a do ogol
- ano errado na data da RSSSF — Águia 1-0 Paysandu: RSSSF 2011-04-07, ogol 2012-04-07; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 1-1 Remo: RSSSF 2011-04-08, ogol 2012-04-08; fica a do ogol
- ano errado na data da RSSSF — Remo 1-1 São Francisco-PA: RSSSF 2011-04-15, ogol 2012-04-15; fica a do ogol
- ano errado na data da RSSSF — Águia 0-1 Remo: RSSSF 2011-04-22, ogol 2012-04-22; fica a do ogol
- ano errado na data da RSSSF — Remo 2-0 Águia: RSSSF 2011-04-29, ogol 2012-04-29; fica a do ogol
- ano errado na data da RSSSF — Cametá 2-1 Remo: RSSSF 2011-05-07, ogol 2012-05-07; fica a do ogol
- ano errado na data da RSSSF — Remo 2-2 Cametá: RSSSF 2011-05-13, ogol 2012-05-13; fica a do ogol
- jogo só no ogol, incluído em 3. Turno - First Phase:: São Raimundo-PA 1-1 Remo (2012-03-04)
- jogo só no ogol, incluído em 3. Turno - First Phase:: São Raimundo-PA 2-2 Águia (2012-03-11)
- jogo só no ogol, incluído em 3. Turno - First Phase:: Independente Tucuruí 1-3 São Raimundo-PA (2012-03-25)
- jogo só no ogol, incluído em 3. Turno - Stage semifinals:: Paysandu 1-1 Águia (2012-04-14)
- só na RSSSF (não achado no ogol): São Francisco-PA 1-1 Remo (2011-03-04)
- só na RSSSF (não achado no ogol): São Francisco-PA 2-2 Águia (2011-03-11)
- só na RSSSF (não achado no ogol): Independente Tucuruí 1-3 São Raimundo-PA (2011-03-24)
- só na RSSSF (não achado no ogol): Paysandu 1-0 Águia (2011-04-14)

### 2013

- tabela publicada x jogos — Segunda fase / -: Paragominas tabela [7, 3, 2, 2, 11, 10] jogos [12, 6, 3, 3, 20, 17] — a tabela conta 7 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / -: Santa Cruz-PA tabela [7, 2, 1, 4, 6, 9] jogos [12, 7, 1, 4, 22, 15] — a tabela conta 7 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / -: Paragominas tabela [7, 5, 0, 2, 15, 11] jogos [28, 13, 6, 9, 44, 43] — a tabela conta 7 jogos e as fontes trazem 28
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [7, 4, 3, 0, 16, 7] jogos [24, 15, 6, 3, 58, 27] — a tabela conta 7 jogos e as fontes trazem 24
- tabela publicada x jogos — Segunda fase / -: Remo tabela [7, 4, 0, 3, 10, 10] jogos [25, 14, 5, 6, 40, 32] — a tabela conta 7 jogos e as fontes trazem 25
- tabela publicada x jogos — Segunda fase / -: Tuna Luso tabela [7, 3, 1, 3, 13, 10] jogos [16, 3, 3, 10, 15, 23] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: Santa Cruz-PA tabela [7, 3, 1, 3, 9, 12] jogos [19, 10, 2, 7, 31, 27] — a tabela conta 7 jogos e as fontes trazem 19
- tabela publicada x jogos — Segunda fase / -: Cametá tabela [7, 1, 4, 2, 10, 13] jogos [14, 3, 5, 6, 16, 20] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Águia tabela [7, 1, 2, 4, 10, 15] jogos [14, 2, 5, 7, 17, 27] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: São Francisco-PA tabela [7, 1, 1, 5, 9, 14] jogos [16, 4, 3, 9, 24, 34] — a tabela conta 7 jogos e as fontes trazem 16
- data diferente entre RSSSF e ogol (mais de 3 dias) em 3 jogos (ex.: Cametá x Paragominas, ogol 2013-01-12); fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-2 São Francisco-PA: RSSSF 2012-01-13, ogol 2013-01-13; fica a do ogol
- ano errado na data da RSSSF — Remo 1-0 Santa Cruz-PA: RSSSF 2012-01-14, ogol 2013-01-14; fica a do ogol
- ano errado na data da RSSSF — Paragominas 1-2 Paysandu: RSSSF 2012-01-16, ogol 2013-01-16; fica a do ogol
- ano errado na data da RSSSF — Águia 0-0 Cametá: RSSSF 2012-01-16, ogol 2013-01-16; fica a do ogol
- ano errado na data da RSSSF — Santa Cruz-PA 1-2 São Francisco-PA: RSSSF 2012-01-17, ogol 2013-01-17; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 0-2 Remo: RSSSF 2012-01-17, ogol 2013-01-17; fica a do ogol
- ano errado na data da RSSSF — Paysandu 6-2 Águia: RSSSF 2012-01-20, ogol 2013-01-20; fica a do ogol
- ano errado na data da RSSSF — Santa Cruz-PA 1-0 Tuna Luso: RSSSF 2012-01-20, ogol 2013-01-20; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 2-3 Paragominas: RSSSF 2012-01-20, ogol 2013-01-20; fica a do ogol
- ano errado na data da RSSSF — Cametá 1-2 Remo: RSSSF 2012-01-21, ogol 2013-01-21; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 2-1 Águia: RSSSF 2012-01-23, ogol 2013-01-23; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 0-1 Cametá: RSSSF 2012-01-26, ogol 2013-01-26; fica a do ogol
- ano errado na data da RSSSF — Remo 2-1 Paysandu: RSSSF 2012-01-26, ogol 2013-01-26; fica a do ogol
- ano errado na data da RSSSF — Paragominas 2-2 Santa Cruz-PA: RSSSF 2012-01-26, ogol 2013-01-26; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 3-0 Tuna Luso: RSSSF 2012-01-30, ogol 2013-01-30; fica a do ogol
- ano errado na data da RSSSF — Águia 1-0 Santa Cruz-PA: RSSSF 2012-01-30, ogol 2013-01-30; fica a do ogol
- ano errado na data da RSSSF — Remo 3-2 Paragominas: RSSSF 2012-01-30, ogol 2013-01-30; fica a do ogol
- ano errado na data da RSSSF — Cametá 1-2 Paysandu: RSSSF 2012-01-31, ogol 2013-01-31; fica a do ogol
- ano errado na data da RSSSF — Paragominas 1-1 Águia: RSSSF 2012-02-02, ogol 2013-02-02; fica a do ogol
- ano errado na data da RSSSF — Santa Cruz-PA 1-0 Cametá: RSSSF 2012-02-03, ogol 2013-02-03; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-1 Tuna Luso: RSSSF 2012-02-03, ogol 2013-02-03; fica a do ogol
- ano errado na data da RSSSF — Remo 2-2 São Francisco-PA: RSSSF 2012-02-04, ogol 2013-02-04; fica a do ogol
- ano errado na data da RSSSF — Cametá 3-1 São Francisco-PA: RSSSF 2012-02-07, ogol 2013-02-07; fica a do ogol
- ano errado na data da RSSSF — Águia 2-3 Remo: RSSSF 2012-02-07, ogol 2013-02-07; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-1 Santa Cruz-PA: RSSSF 2012-02-07, ogol 2013-02-07; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 0-1 Paragominas: RSSSF 2012-02-07, ogol 2013-02-07; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 0-2 Paysandu: RSSSF 2012-02-13, ogol 2013-02-13; fica a do ogol
- ano errado na data da RSSSF — Paragominas 2-2 Remo: RSSSF 2012-02-14, ogol 2013-02-14; fica a do ogol
- ano errado na data da RSSSF — Paysandu 6-1 São Francisco-PA: RSSSF 2012-02-16, ogol 2013-02-16; fica a do ogol
- ano errado na data da RSSSF — Remo 2-0 Paragominas: RSSSF 2012-02-17, ogol 2013-02-17; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 4-1 Águia: RSSSF 2012-03-05, ogol 2013-03-05; fica a do ogol
- ano errado na data da RSSSF — Paragominas 2-0 Cametá: RSSSF 2012-03-05, ogol 2013-03-05; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 0-2 Paysandu: RSSSF 2012-03-06, ogol 2013-03-06; fica a do ogol
- ano errado na data da RSSSF — Santa Cruz-PA 2-3 Remo: RSSSF 2012-03-07, ogol 2013-03-07; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-1 Paragominas: RSSSF 2012-03-09, ogol 2013-03-09; fica a do ogol
- ano errado na data da RSSSF — Cametá 2-2 Águia: RSSSF 2012-03-09, ogol 2013-03-09; fica a do ogol
- ano errado na data da RSSSF — Remo 1-0 Tuna Luso: RSSSF 2012-03-10, ogol 2013-03-10; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 0-1 Santa Cruz-PA: RSSSF 2012-03-10, ogol 2013-03-10; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 3-1 Santa Cruz-PA: RSSSF 2012-03-13, ogol 2013-03-13; fica a do ogol
- ano errado na data da RSSSF — Paragominas 5-3 São Francisco-PA: RSSSF 2012-03-13, ogol 2013-03-13; fica a do ogol
- ano errado na data da RSSSF — Remo 3-1 Cametá: RSSSF 2012-03-13, ogol 2013-03-13; fica a do ogol
- ano errado na data da RSSSF — Santa Cruz-PA 1-0 Paragominas: RSSSF 2012-03-16, ogol 2013-03-16; fica a do ogol
- ano errado na data da RSSSF — Águia 2-1 São Francisco-PA: RSSSF 2012-03-16, ogol 2013-03-16; fica a do ogol
- ano errado na data da RSSSF — Cametá 2-1 Tuna Luso: RSSSF 2012-03-16, ogol 2013-03-16; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-1 Remo: RSSSF 2012-03-17, ogol 2013-03-17; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 1-0 São Francisco-PA: RSSSF 2012-03-20, ogol 2013-03-20; fica a do ogol
- ano errado na data da RSSSF — Santa Cruz-PA 2-1 Águia: RSSSF 2012-03-20, ogol 2013-03-20; fica a do ogol
- ano errado na data da RSSSF — Paysandu 1-1 Cametá: RSSSF 2012-03-20, ogol 2013-03-20; fica a do ogol
- ano errado na data da RSSSF — Paragominas 1-0 Remo: RSSSF 2012-03-21, ogol 2013-03-21; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 2-2 Paysandu: RSSSF 2012-03-23, ogol 2013-03-23; fica a do ogol
- ano errado na data da RSSSF — Cametá 2-2 Santa Cruz-PA: RSSSF 2012-03-24, ogol 2013-03-24; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 3-1 Remo: RSSSF 2012-03-24, ogol 2013-03-24; fica a do ogol
- ano errado na data da RSSSF — Águia 2-3 Paragominas: RSSSF 2012-03-24, ogol 2013-03-24; fica a do ogol
- ano errado na data da RSSSF — Santa Cruz-PA 0-3 Paysandu: RSSSF 2012-03-27, ogol 2013-03-27; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 2-2 Cametá: RSSSF 2012-03-27, ogol 2013-03-27; fica a do ogol
- ano errado na data da RSSSF — Remo 1-0 Águia: RSSSF 2012-03-28, ogol 2013-03-28; fica a do ogol
- ano errado na data da RSSSF — Paragominas 3-2 Tuna Luso: RSSSF 2012-03-28, ogol 2013-03-28; fica a do ogol
- ano errado na data da RSSSF — Remo 2-1 Paysandu: RSSSF 2012-04-20, ogol 2013-04-20; fica a do ogol
- ano errado na data da RSSSF — Tuna Luso 0-0 Paragominas: RSSSF 2012-04-21, ogol 2013-04-21; fica a do ogol
- ano errado na data da RSSSF — Paysandu 1-2 Remo: RSSSF 2012-04-27, ogol 2013-04-27; fica a do ogol
- ano errado na data da RSSSF — Paragominas 2-1 Tuna Luso: RSSSF 2012-04-28, ogol 2013-04-28; fica a do ogol
- ano errado na data da RSSSF — Paragominas 3-1 Remo: RSSSF 2012-05-05, ogol 2013-05-05; fica a do ogol
- ano errado na data da RSSSF — Paragominas 0-4 Paysandu: RSSSF 2012-05-12, ogol 2013-05-12; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-1 Paragominas: RSSSF 2012-05-19, ogol 2013-05-19; fica a do ogol
- jogo só no ogol, incluído em 1st Phase: Remo 1-1 Paysandu (2013-02-24)
- jogo só no ogol, incluído em 1st Phase: Paysandu 2-1 Remo (2013-03-03)
- jogo só no ogol, incluído em 1st Phase: Remo 1-1 Paragominas (2013-05-01)
- só na RSSSF (não achado no ogol): Paysandu 1-1 Remo (2012-02-24)
- só na RSSSF (não achado no ogol): Remo 1-2 Paysandu (2012-03-03)
- só na RSSSF (não achado no ogol): Remo 1-0 Paragominas (2012-05-01)

### 2014

- tabela publicada x jogos — Segunda fase / -: Independente Tucuruí tabela [7, 1, 5, 1, 5, 6] jogos [14, 6, 5, 3, 17, 15] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Gavião Kyikatejê tabela [7, 0, 5, 2, 6, 11] jogos [14, 4, 8, 2, 15, 14] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Paysandu tabela [7, 4, 3, 0, 15, 6] jogos [27, 11, 12, 4, 53, 36] — a tabela conta 7 jogos e as fontes trazem 27
- tabela publicada x jogos — Segunda fase / -: Remo tabela [7, 3, 4, 0, 13, 8] jogos [29, 13, 12, 4, 58, 34] — a tabela conta 7 jogos e as fontes trazem 29
- tabela publicada x jogos — Segunda fase / -: Independente Tucuruí tabela [7, 4, 0, 3, 10, 10] jogos [25, 11, 5, 9, 32, 35] — a tabela conta 7 jogos e as fontes trazem 25
- tabela publicada x jogos — Segunda fase / -: São Francisco-PA tabela [7, 3, 2, 2, 11, 9] jogos [19, 5, 8, 6, 23, 29] — a tabela conta 7 jogos e as fontes trazem 19
- tabela publicada x jogos — Segunda fase / -: Cametá tabela [7, 2, 3, 2, 9, 12] jogos [17, 6, 5, 6, 20, 25] — a tabela conta 7 jogos e as fontes trazem 17
- tabela publicada x jogos — Segunda fase / -: Paragominas tabela [7, 2, 0, 5, 8, 12] jogos [17, 5, 6, 6, 21, 23] — a tabela conta 7 jogos e as fontes trazem 17
- tabela publicada x jogos — Segunda fase / -: Santa Cruz-PA tabela [7, 1, 3, 3, 12, 16] jogos [15, 2, 6, 7, 22, 31] — a tabela conta 7 jogos e as fontes trazem 15
- tabela publicada x jogos — Segunda fase / -: Gavião Kyikatejê tabela [7, 0, 3, 4, 8, 13] jogos [23, 4, 11, 8, 24, 31] — a tabela conta 7 jogos e as fontes trazem 23
- data diferente entre RSSSF e ogol (mais de 3 dias) em 3 jogos (ex.: Paragominas x Independente Tucuruí, ogol 2014-01-12); fica a do ogol
- ano errado na data da RSSSF — Remo 2-1 Cametá: RSSSF 2013-01-13, ogol 2014-01-13; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-1 Santa Cruz-PA: RSSSF 2013-01-15, ogol 2014-01-15; fica a do ogol
- ano errado na data da RSSSF — Gavião Kyikatejê 1-1 São Francisco-PA: RSSSF 2013-01-15, ogol 2014-01-15; fica a do ogol
- ano errado na data da RSSSF — Cametá 1-0 Paragominas: RSSSF 2013-01-16, ogol 2014-01-16; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 0-2 Remo: RSSSF 2013-01-16, ogol 2014-01-16; fica a do ogol
- ano errado na data da RSSSF — Remo 2-1 Santa Cruz-PA: RSSSF 2013-01-19, ogol 2014-01-19; fica a do ogol
- ano errado na data da RSSSF — Cametá 0-0 Gavião Kyikatejê: RSSSF 2013-01-19, ogol 2014-01-19; fica a do ogol
- ano errado na data da RSSSF — Paragominas 2-2 Paysandu: RSSSF 2013-01-19, ogol 2014-01-19; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 0-0 Independente Tucuruí: RSSSF 2013-01-19, ogol 2014-01-19; fica a do ogol
- ano errado na data da RSSSF — Santa Cruz-PA 1-2 Paragominas: RSSSF 2013-01-22, ogol 2014-01-22; fica a do ogol
- ano errado na data da RSSSF — Gavião Kyikatejê 1-1 Independente Tucuruí: RSSSF 2013-01-22, ogol 2014-01-22; fica a do ogol
- ano errado na data da RSSSF — Paysandu 0-1 Cametá: RSSSF 2013-01-22, ogol 2014-01-22; fica a do ogol
- ano errado na data da RSSSF — Santa Cruz-PA 1-1 Independente Tucuruí: RSSSF 2013-01-26, ogol 2014-01-26; fica a do ogol
- ano errado na data da RSSSF — Gavião Kyikatejê 1-1 Paragominas: RSSSF 2013-01-26, ogol 2014-01-26; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 1-0 Cametá: RSSSF 2013-01-26, ogol 2014-01-26; fica a do ogol
- ano errado na data da RSSSF — Remo 1-2 Paysandu: RSSSF 2013-01-26, ogol 2014-01-26; fica a do ogol
- ano errado na data da RSSSF — Paragominas 3-3 São Francisco-PA: RSSSF 2013-01-29, ogol 2014-01-29; fica a do ogol
- ano errado na data da RSSSF — Cametá 3-1 Santa Cruz-PA: RSSSF 2013-01-29, ogol 2014-01-29; fica a do ogol
- ano errado na data da RSSSF — Remo 4-0 Gavião Kyikatejê: RSSSF 2013-01-29, ogol 2014-01-29; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 2-1 Paysandu: RSSSF 2013-01-30, ogol 2014-01-30; fica a do ogol
- ano errado na data da RSSSF — Santa Cruz-PA 2-2 Gavião Kyikatejê: RSSSF 2013-02-02, ogol 2014-02-02; fica a do ogol
- ano errado na data da RSSSF — Paragominas 1-0 Remo: RSSSF 2013-02-02, ogol 2014-02-02; fica a do ogol
- ano errado na data da RSSSF — Paysandu 6-0 São Francisco-PA: RSSSF 2013-02-02, ogol 2014-02-02; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 1-1 Cametá: RSSSF 2013-02-02, ogol 2014-02-02; fica a do ogol
- ano errado na data da RSSSF — Paragominas 1-1 Paysandu: RSSSF 2013-02-05, ogol 2014-02-05; fica a do ogol
- ano errado na data da RSSSF — Cametá 0-2 Remo: RSSSF 2013-02-06, ogol 2014-02-06; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-2 Paragominas: RSSSF 2013-02-08, ogol 2014-02-08; fica a do ogol
- ano errado na data da RSSSF — Remo 4-1 Cametá: RSSSF 2013-02-09, ogol 2014-02-09; fica a do ogol
- ano errado na data da RSSSF — Paysandu 0-0 Remo: RSSSF 2013-02-16, ogol 2014-02-16; fica a do ogol
- ano errado na data da RSSSF — Remo 1-1 Paysandu: RSSSF 2013-02-23, ogol 2014-02-23; fica a do ogol
- ano errado na data da RSSSF — Gavião Kyikatejê 2-2 Paysandu: RSSSF 2013-03-05, ogol 2014-03-05; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 2-0 Santa Cruz-PA: RSSSF 2013-03-06, ogol 2014-03-06; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 2-1 Paragominas: RSSSF 2013-03-06, ogol 2014-03-06; fica a do ogol
- ano errado na data da RSSSF — Cametá 2-2 Remo: RSSSF 2013-03-06, ogol 2014-03-06; fica a do ogol
- ano errado na data da RSSSF — Santa Cruz-PA 2-4 Paysandu: RSSSF 2013-03-13, ogol 2014-03-13; fica a do ogol
- ano errado na data da RSSSF — Paragominas 2-3 Cametá: RSSSF 2013-03-15, ogol 2014-03-15; fica a do ogol
- ano errado na data da RSSSF — Gavião Kyikatejê 1-1 Cametá: RSSSF 2013-03-19, ogol 2014-03-19; fica a do ogol
- ano errado na data da RSSSF — Santa Cruz-PA 3-3 Remo: RSSSF 2013-03-19, ogol 2014-03-19; fica a do ogol
- ano errado na data da RSSSF — Paysandu 2-0 Paragominas: RSSSF 2013-03-19, ogol 2014-03-19; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 2-0 São Francisco-PA: RSSSF 2013-03-22, ogol 2014-03-22; fica a do ogol
- ano errado na data da RSSSF — Cametá 0-3 Paysandu: RSSSF 2013-03-26, ogol 2014-03-26; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 1-0 Gavião Kyikatejê: RSSSF 2013-03-26, ogol 2014-03-26; fica a do ogol
- ano errado na data da RSSSF — Paragominas 2-1 Santa Cruz-PA: RSSSF 2013-03-26, ogol 2014-03-26; fica a do ogol
- ano errado na data da RSSSF — Remo 1-1 São Francisco-PA: RSSSF 2013-03-26, ogol 2014-03-26; fica a do ogol
- ano errado na data da RSSSF — Paysandu 0-0 Remo: RSSSF 2013-03-30, ogol 2014-03-30; fica a do ogol
- ano errado na data da RSSSF — Santa Cruz-PA 0-0 Cametá: RSSSF 2013-04-05, ogol 2014-04-05; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-1 Independente Tucuruí: RSSSF 2013-04-05, ogol 2014-04-05; fica a do ogol
- ano errado na data da RSSSF — Gavião Kyikatejê 1-2 Remo: RSSSF 2013-04-06, ogol 2014-04-06; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 2-1 Paragominas: RSSSF 2013-04-06, ogol 2014-04-06; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 1-1 Paysandu: RSSSF 2013-04-13, ogol 2014-04-13; fica a do ogol
- ano errado na data da RSSSF — Remo 2-1 Paragominas: RSSSF 2013-04-13, ogol 2014-04-13; fica a do ogol
- ano errado na data da RSSSF — Gavião Kyikatejê 3-3 Santa Cruz-PA: RSSSF 2013-04-13, ogol 2014-04-13; fica a do ogol
- ano errado na data da RSSSF — Cametá 0-2 Independente Tucuruí: RSSSF 2013-04-13, ogol 2014-04-13; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 3-0 Remo: RSSSF 2013-04-20, ogol 2014-04-20; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 0-1 Paysandu: RSSSF 2013-04-29, ogol 2014-04-29; fica a do ogol
- ano errado na data da RSSSF — Remo 4-0 Independente Tucuruí: RSSSF 2013-05-01, ogol 2014-05-01; fica a do ogol
- ano errado na data da RSSSF — Paysandu 3-0 São Francisco-PA: RSSSF 2013-05-07, ogol 2014-05-07; fica a do ogol
- ano errado na data da RSSSF — Remo 0-2 Paysandu: RSSSF 2013-06-08, ogol 2014-06-08; fica a do ogol
- jogo só no ogol, incluído em First Phase: São Francisco-PA 1-1 Remo (2014-01-23)
- jogo só no ogol, incluído em First Phase: São Francisco-PA 3-1 Gavião Kyikatejê (2014-03-14)
- jogo só no ogol, incluído em First Phase: Cametá 3-2 São Francisco-PA (2014-03-30)
- jogo só no ogol, incluído em First Phase: Paragominas 1-0 Gavião Kyikatejê (2014-03-30)
- jogo só no ogol, incluído em First Phase: Independente Tucuruí 2-3 Santa Cruz-PA (2014-03-30)
- jogo só no ogol, incluído em First Phase: Remo 3-0 Independente Tucuruí (2014-04-03)
- jogo só no ogol, incluído em Final: Remo 2-2 Paysandu (2014-05-23)
- jogo só no ogol, incluído em Final: Paysandu 3-3 Remo (2014-05-29)
- jogo só no ogol, incluído em Final: Paysandu 1-4 Remo (2014-06-05)
- só na RSSSF (não achado no ogol): São Francisco-PA 1-1 Remo (2013-01-22)
- só na RSSSF (não achado no ogol): São Francisco-PA 3-1 Gavião Kyikatejê (2013-03-15)
- só na RSSSF (não achado no ogol): Paragominas 1-0 Gavião Kyikatejê (2013-03-29)
- só na RSSSF (não achado no ogol): Cametá 3-2 São Francisco-PA (2013-03-29)
- só na RSSSF (não achado no ogol): Independente Tucuruí 2-3 Santa Cruz-PA (2013-03-29)
- só na RSSSF (não achado no ogol): Remo 3-0 Independente Tucuruí (2013-04-02)
- só na RSSSF (não achado no ogol): Remo 2-2 Paysandu (2013-05-22)
- só na RSSSF (não achado no ogol): Paysandu 3-3 Remo (2013-05-28)
- só na RSSSF (não achado no ogol): Paysandu 1-4 Remo (2013-06-04)

### 2015

- tabela publicada x jogos — Segunda fase / -: Parauapebas tabela [4, 3, 0, 1, 6, 3] jogos [21, 10, 8, 3, 30, 13] — a tabela conta 4 jogos e as fontes trazem 21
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
- data diferente entre RSSSF e ogol (mais de 3 dias) em 2 jogos (ex.: Independente Tucuruí x São Francisco-PA, ogol 2015-02-11); fica a do ogol
- ano errado na data da RSSSF — Remo 1-2 Parauapebas: RSSSF 2014-02-01, ogol 2015-02-01; fica a do ogol
- ano errado na data da RSSSF — Cametá 1-0 Paragominas: RSSSF 2014-02-01, ogol 2015-02-01; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 2-2 Castanhal: RSSSF 2014-02-01, ogol 2015-02-01; fica a do ogol
- ano errado na data da RSSSF — Paysandu 4-0 Gavião Kyikatejê: RSSSF 2014-02-02, ogol 2015-02-02; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 1-0 Remo: RSSSF 2014-02-04, ogol 2015-02-04; fica a do ogol
- ano errado na data da RSSSF — Gavião Kyikatejê 1-1 Cametá: RSSSF 2014-02-05, ogol 2015-02-05; fica a do ogol
- ano errado na data da RSSSF — Tapajós 2-1 Paysandu: RSSSF 2014-02-05, ogol 2015-02-05; fica a do ogol
- ano errado na data da RSSSF — Parauapebas 0-2 São Francisco-PA: RSSSF 2014-02-08, ogol 2015-02-08; fica a do ogol
- ano errado na data da RSSSF — Paragominas 1-1 Tapajós: RSSSF 2014-02-14, ogol 2015-02-14; fica a do ogol
- ano errado na data da RSSSF — Gavião Kyikatejê 1-3 Paragominas: RSSSF 2014-02-19, ogol 2015-02-19; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 1-1 Remo: RSSSF 2014-02-19, ogol 2015-02-19; fica a do ogol
- ano errado na data da RSSSF — Remo 1-0 Castanhal: RSSSF 2014-02-25, ogol 2015-02-25; fica a do ogol
- ano errado na data da RSSSF — Parauapebas 1-0 Independente Tucuruí: RSSSF 2014-02-25, ogol 2015-02-25; fica a do ogol
- ano errado na data da RSSSF — Paragominas 1-2 Paysandu: RSSSF 2014-02-25, ogol 2015-02-25; fica a do ogol
- ano errado na data da RSSSF — Tapajós 0-1 Gavião Kyikatejê: RSSSF 2014-02-25, ogol 2015-02-25; fica a do ogol
- ano errado na data da RSSSF — Parauapebas 1-0 Cametá: RSSSF 2014-02-28, ogol 2015-02-28; fica a do ogol
- ano errado na data da RSSSF — Tapajós 1-2 Independente Tucuruí: RSSSF 2014-03-01, ogol 2015-03-01; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 0-0 Parauapebas: RSSSF 2014-03-08, ogol 2015-03-08; fica a do ogol
- ano errado na data da RSSSF — Castanhal 0-1 Paysandu: RSSSF 2014-03-14, ogol 2015-03-14; fica a do ogol
- ano errado na data da RSSSF — Remo 5-5 Tapajós: RSSSF 2014-03-15, ogol 2015-03-15; fica a do ogol
- ano errado na data da RSSSF — Gavião Kyikatejê 1-1 Parauapebas: RSSSF 2014-03-15, ogol 2015-03-15; fica a do ogol
- ano errado na data da RSSSF — Cametá 3-1 Independente Tucuruí: RSSSF 2014-03-15, ogol 2015-03-15; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 2-2 Paragominas: RSSSF 2014-03-15, ogol 2015-03-15; fica a do ogol
- ano errado na data da RSSSF — Cametá 0-1 Remo: RSSSF 2014-03-18, ogol 2015-03-18; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 4-2 Gavião Kyikatejê: RSSSF 2014-03-19, ogol 2015-03-19; fica a do ogol
- ano errado na data da RSSSF — Paragominas 3-0 Castanhal: RSSSF 2014-03-21, ogol 2015-03-21; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 2-0 Paysandu: RSSSF 2014-03-25, ogol 2015-03-25; fica a do ogol
- ano errado na data da RSSSF — São Francisco-PA 1-0 Tapajós: RSSSF 2014-03-25, ogol 2015-03-25; fica a do ogol
- ano errado na data da RSSSF — Castanhal 1-1 Cametá: RSSSF 2014-03-25, ogol 2015-03-25; fica a do ogol
- ano errado na data da RSSSF — Parauapebas 0-0 Paragominas: RSSSF 2014-03-25, ogol 2015-03-25; fica a do ogol
- ano errado na data da RSSSF — Remo 2-1 Gavião Kyikatejê: RSSSF 2014-03-26, ogol 2015-03-26; fica a do ogol
- ano errado na data da RSSSF — Tapajós 3-1 Parauapebas: RSSSF 2014-03-28, ogol 2015-03-28; fica a do ogol
- ano errado na data da RSSSF — Paragominas 2-0 Independente Tucuruí: RSSSF 2014-03-28, ogol 2015-03-28; fica a do ogol
- ano errado na data da RSSSF — Remo 1-3 Paysandu: RSSSF 2014-03-29, ogol 2015-03-29; fica a do ogol
- ano errado na data da RSSSF — Gavião Kyikatejê 2-2 Castanhal: RSSSF 2014-03-29, ogol 2015-03-29; fica a do ogol
- ano errado na data da RSSSF — Tapajós 2-3 Castanhal: RSSSF 2014-04-12, ogol 2015-04-12; fica a do ogol
- ano errado na data da RSSSF — Paragominas 0-1 Remo: RSSSF 2014-04-12, ogol 2015-04-12; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 1-1 Gavião Kyikatejê: RSSSF 2014-04-12, ogol 2015-04-12; fica a do ogol
- ano errado na data da RSSSF — Paysandu 9-0 São Francisco-PA: RSSSF 2014-04-12, ogol 2015-04-12; fica a do ogol
- ano errado na data da RSSSF — Parauapebas 4-1 Cametá: RSSSF 2014-04-12, ogol 2015-04-12; fica a do ogol
- ano errado na data da RSSSF — Remo 1-0 Paragominas: RSSSF 2014-04-21, ogol 2015-04-21; fica a do ogol
- ano errado na data da RSSSF — Remo 2-1 Paysandu: RSSSF 2014-04-26, ogol 2015-04-26; fica a do ogol
- ano errado na data da RSSSF — Independente Tucuruí 0-2 Remo: RSSSF 2014-05-03, ogol 2015-05-03; fica a do ogol
- jogo só no ogol, incluído em First Phase - Final: Castanhal 0-3 Parauapebas (2015-03-17)
- jogo só no ogol, incluído em First Phase - Final: Castanhal 1-2 Independente Tucuruí (2015-03-17)
- jogo só no ogol, incluído em First Phase - Final: Cametá 1-2 Tapajós (2015-03-17)
- jogo só no ogol, incluído em First Phase - Final: Independente Tucuruí 2-1 Tapajós (2015-04-02)
- jogo só no ogol, incluído em First Phase - Final: Cametá 3-2 São Francisco-PA (2015-04-08)
- jogo só no ogol, incluído em First Phase - Final: Paysandu 1-3 Parauapebas (2015-04-12)
- jogo só no ogol, incluído em First Phase - Final: Paysandu 0-0 Parauapebas (2015-04-23)
- só na RSSSF (não achado no ogol): Castanhal 0-3 Parauapebas (2014-02-11)
- só na RSSSF (não achado no ogol): Cametá 1-2 Tapajós (2014-02-19)
- só na RSSSF (não achado no ogol): Castanhal 1-2 Independente Tucuruí (2014-02-19)
- só na RSSSF (não achado no ogol): Independente Tucuruí 2-1 Tapajós (2014-04-01)
- só na RSSSF (não achado no ogol): Cametá 3-2 São Francisco-PA (2014-04-07)
- só na RSSSF (não achado no ogol): Paysandu 1-3 Parauapebas (2014-04-08)
- só na RSSSF (não achado no ogol): Paysandu 0-0 Parauapebas (2014-04-22)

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
