# Campeonato Amazonense (1ª divisão) — coleta de dados

Gerado por `python coleta/bra-am-1/importar.py`. Pacote em `data/coleta/bra-am-1/pacote/`. Mesmo código do
Mato-Grossense (`docs/coleta/bra-mt-1.md`), com as fontes do Amazonas.

**Temporadas:** 1914 a 2026, 110 edições (escopo aprovado pelo Guilherme em 02/12/2026). Ficam de fora 1924, 1925 e
1926 (não disputados; o torneio do Rio Negro em 1926 era secundário) e 2027 (começa em 2027). Edições sem página da
RSSSF e sem jogos no ogol entram só com campeão e vice.

**Fontes:** RSSSF Brasil (`tablesae/am{ano}.htm`: jogos, fases, datas, autores e tabelas; `amcamp.htm`: campeão de cada
ano); ogol (calendário de cada edição, jogos de 1914 e de 1965 em diante, e o código de cada clube); Wikipédia em
português (artigo "Campeonato Amazonense de Futebol": campeão e vice de cada ano, segunda fonte do campeão e fonte
do vice).

**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,
fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória
sem gols (decisão D-15). Autores dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db`
ou nos outros pacotes usa o mesmo nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).

| Ano | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|---|
| 1914 | ogol | 5 | 20 (20) | 92 | 0 | 0 / 0 | Manáos Athletic | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1915 | RSSSF + ogol | 6 | 19 (12) | 60 | 14 | 0 / 2 | Manáos Athletic | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1916 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1917 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1918 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1919 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1920 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1921 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1922 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1923 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1927 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1928 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1929 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1930 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1931 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1932 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1933 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1934 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1935 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1936 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1937 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1938 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1939 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1940 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1941 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1942 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1943 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1944 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1945 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1946 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1947 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1948 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1949 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1950 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1951 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1952 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1953 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1954 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1955 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1956 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1957 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1958 | RSSSF | 13 | 38 (0) | 151 | 0 | 5 / 0 | Santos-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1959 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1960 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1961 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1962 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1963 | RSSSF + ogol | 8 | 91 (91) | 320 | 0 | 2 / 5 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1964 | RSSSF + ogol | 7 | 54 (54) | 171 | 0 | 3 / 0 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1965 | RSSSF + ogol | 6 | 48 (48) | 156 | 0 | 4 / 0 | Rio Negro-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1966 | RSSSF + ogol | 6 | 30 (30) | 89 | 0 | 1 / 0 | São Raimundo | RSSSF (classificação geral publicada) |
| 1967 | RSSSF + ogol | 7 | 44 (44) | 108 | 0 | 2 / 0 | Olímpico-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1968 | RSSSF + ogol | 7 | 42 (42) | 98 | 0 | 1 / 0 | Nacional-AM | RSSSF (classificação geral publicada) |
| 1969 | RSSSF + ogol | 8 | 57 (56) | 124 | 0 | 2 / 0 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1970 | RSSSF + ogol | 8 | 56 (56) | 148 | 0 | 1 / 0 | Fast-AM | RSSSF (classificação geral publicada) |
| 1971 | RSSSF + ogol | 8 | 46 (46) | 105 | 0 | 2 / 0 | Fast-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1972 | RSSSF + ogol | 8 | 44 (44) | 105 | 0 | 2 / 0 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1973 | RSSSF + ogol | 8 | 45 (45) | 97 | 0 | 2 / 0 | Rodoviária | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1974 | RSSSF + ogol | 6 | 30 (30) | 82 | 0 | 2 / 0 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1975 | RSSSF + ogol | 6 | 48 (48) | 131 | 0 | 2 / 1 | Rio Negro-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1976 | RSSSF + ogol | 7 | 93 (96) | 229 | 0 | 1 / 6 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1977 | RSSSF + ogol | 6 | 51 (51) | 155 | 0 | 5 / 0 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1978 | RSSSF + ogol | 6 | 48 (48) | 124 | 0 | 1 / 2 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1979 | RSSSF + ogol | 7 | 76 (76) | 209 | 0 | 1 / 6 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1980 | RSSSF + ogol | 9 | 103 (103) | 255 | 0 | 2 / 8 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1981 | RSSSF + ogol | 7 | 46 (46) | 118 | 0 | 1 / 3 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1982 | RSSSF + ogol | 7 | 54 (54) | 124 | 0 | 1 / 3 | Rio Negro-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1983 | RSSSF + ogol | 8 | 72 (72) | 169 | 0 | 1 / 3 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1984 | RSSSF + ogol | 8 | 69 (69) | 182 | 0 | 2 / 2 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1985 | RSSSF + ogol | 8 | 68 (68) | 179 | 0 | 2 / 4 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1986 | RSSSF + ogol | 8 | 82 (82) | 209 | 0 | 2 / 4 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1987 | RSSSF + ogol | 9 | 80 (80) | 202 | 0 | 3 / 5 | Rio Negro-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1988 | RSSSF + ogol | 9 | 52 (52) | 90 | 0 | 2 / 1 | Rio Negro-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1989 | RSSSF + ogol | 9 | 80 (80) | 147 | 0 | 1 / 0 | Rio Negro-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1990 | RSSSF + ogol | 7 | 38 (38) | 62 | 0 | 2 / 0 | Rio Negro-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1991 | RSSSF + ogol | 6 | 30 (31) | 69 | 0 | 1 / 1 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1992 | RSSSF + ogol | 6 | 51 (51) | 113 | 0 | 4 / 0 | Sul América | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1993 | RSSSF + ogol | 7 | 42 (42) | 95 | 0 | 2 / 0 | Sul América | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1994 | RSSSF + ogol | 4 | 14 (14) | 48 | 0 | 2 / 0 | América-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1995 | RSSSF + ogol | 6 | 32 (32) | 57 | 0 | 3 / 0 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1996 | RSSSF + ogol | 9 | 84 (84) | 195 | 0 | 5 / 0 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1997 | RSSSF + ogol | 7 | 46 (46) | 137 | 0 | 3 / 0 | São Raimundo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1998 | RSSSF + ogol | 8 | 52 (52) | 191 | 0 | 2 / 0 | São Raimundo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1999 | RSSSF + ogol | 7 | 42 (42) | 145 | 0 | 2 / 1 | São Raimundo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2000 | RSSSF + ogol | 8 | 56 (56) | 162 | 0 | 13 / 0 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2001 | RSSSF + ogol | 9 | 60 (60) | 198 | 176 | 4 / 0 | Rio Negro-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2002 | RSSSF + ogol | 9 | 61 (61) | 212 | 0 | 2 / 1 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2003 | RSSSF + ogol | 6 | 32 (32) | 143 | 0 | 3 / 1 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2004 | RSSSF + ogol | 10 | 92 (92) | 350 | 255 | 2 / 1 | São Raimundo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2005 | RSSSF + ogol | 8 | 43 (43) | 166 | 157 | 3 / 0 | Grêmio Coariense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2006 | RSSSF + ogol | 10 | 68 (68) | 243 | 0 | 1 / 3 | São Raimundo | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2007 | RSSSF + ogol | 8 | 45 (45) | 193 | 0 | 4 / 0 | Nacional-AM | RSSSF (classificação geral publicada) |
| 2008 | RSSSF + ogol | 10 | 70 (70) | 249 | 0 | 7 / 0 | Holanda-AM | RSSSF (classificação geral publicada) |
| 2009 | RSSSF + ogol | 10 | 70 (70) | 201 | 183 | 7 / 0 | América-AM | RSSSF (classificação geral publicada) |
| 2010 | RSSSF + ogol | 10 | 70 (70) | 230 | 168 | 7 / 0 | Penarol-AM | RSSSF (classificação geral publicada) |
| 2011 | RSSSF + ogol | 9 | 80 (80) | 244 | 223 | 3 / 0 | Penarol-AM | RSSSF (classificação geral publicada) |
| 2012 | RSSSF + ogol | 10 | 104 (104) | 294 | 164 | 1 / 2 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2013 | RSSSF + ogol | 10 | 59 (59) | 174 | 119 | 6 / 0 | Princesa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2014 | RSSSF + ogol | 10 | 59 (59) | 169 | 169 | 4 / 0 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2015 | RSSSF + ogol | 10 | 96 (96) | 330 | 330 | 3 / 0 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2016 | RSSSF + ogol | 7 | 45 (45) | 122 | 122 | 1 / 0 | Fast-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2017 | RSSSF + ogol | 8 | 63 (63) | 182 | 182 | 4 / 0 | Manaus FC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2018 | RSSSF + ogol | 8 | 39 (39) | 95 | 0 | 0 / 0 | Manaus FC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2019 | RSSSF + ogol | 8 | 64 (64) | 149 | 147 | 3 / 0 | Manaus FC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2020 | RSSSF + ogol | 8 | 44 (13) | 114 | 113 | 3 / 1 | Penarol-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2021 | RSSSF + ogol | 9 | 50 (50) | 167 | 123 | 2 / 0 | Manaus FC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2022 | RSSSF + ogol | 12 | 80 (80) | 227 | 11 | 2 / 0 | Manaus FC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2023 | RSSSF + ogol | 9 | 50 (50) | 107 | 73 | 2 / 0 | Amazonas | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2024 | RSSSF + ogol | 10 | 60 (60) | 159 | 0 | 4 / 0 | Manaus FC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2025 | ogol | 8 | 39 (39) | 95 | 0 | 0 / 0 | Amazonas | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2026 | RSSSF + ogol | 8 | 39 (39) | 80 | 80 | 4 / 0 | Nacional-AM | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |

## Conferência e correções, ano a ano

### 1914

- a página da RSSSF só traz 2 jogos ("Other results unknown"); o ogol tem 20

### 1915

- tabela publicada x jogos — Fase única / -: Manáos Athletic tabela [6, 5, 0, 1, 18, 5] jogos [8, 6, 1, 1, 21, 7] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase única / -: Manáos Sporting tabela [6, 3, 2, 1, 15, 4] jogos [7, 4, 2, 1, 17, 4] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase única / -: Rio Negro-AM tabela [6, 1, 3, 2, 7, 14] jogos [8, 1, 3, 4, 7, 23] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase única / -: Luzo Football Club tabela [6, 0, 1, 5, 1, 18] jogos [7, 0, 1, 6, 1, 20] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase única / -: Manáos Athletic tabela [6, 5, 0, 1, 18, 5] jogos [8, 6, 1, 1, 21, 7] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase única / -: Manáos Sporting tabela [6, 3, 2, 1, 15, 4] jogos [7, 4, 2, 1, 17, 4] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase única / -: Rio Negro-AM tabela [6, 1, 3, 2, 7, 14] jogos [8, 1, 3, 4, 7, 23] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase única / -: Luzo Football Club tabela [6, 0, 1, 5, 1, 18] jogos [7, 0, 1, 6, 1, 20] — a tabela conta 6 jogos e as fontes trazem 7
- jogo anulado ou cancelado fica de fora: Manaus Sporting - Vasco da Gama (1915-04-18) [W.O.: victory awarded to Manaus Sporting; Vasco da Gama forfeit the league; all its matches were cancelled]
- mando invertido no ogol — RSSSF Manáos Sporting 1-1 Rio Negro-AM, ogol Rio Negro-AM 1-1 Manáos Sporting (1915-05-23); fica a RSSSF
- mando invertido no ogol — RSSSF Manáos Athletic 1-0 Manáos Sporting, ogol Manáos Sporting 0-1 Manáos Athletic (1915-06-06); fica a RSSSF
- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Manáos Athletic x Luzo Football Club na Fase única sempre na mesma ordem) — ogol Luzo Football Club 1-2 Manáos Athletic (1915-06-20)
- só na RSSSF (não achado no ogol): Nacional-AM 1-0 Vasco da Gama-AM (1915-01-10)
- só na RSSSF (não achado no ogol): Nacional-AM 2-2 Manáos Athletic (1915-01-24)
- só na RSSSF (não achado no ogol): Vasco da Gama-AM 2-0 Luzo Football Club (1915-02-07)
- só na RSSSF (não achado no ogol): Nacional-AM 7-0 Rio Negro-AM (1915-02-28)
- só na RSSSF (não achado no ogol): Manáos Athletic 1-0 Vasco da Gama-AM (1915-03-07)
- só na RSSSF (não achado no ogol): Manáos Sporting 2-0 Nacional-AM (1915-03-21)
- só na RSSSF (não achado no ogol): Vasco da Gama-AM 2-0 Rio Negro-AM (1915-04-04)

### 1916

- sem ocorrências

### 1917

- sem ocorrências

### 1918

- sem ocorrências

### 1919

- sem ocorrências

### 1920

- sem ocorrências

### 1921

- sem ocorrências

### 1922

- sem ocorrências

### 1923

- sem ocorrências

### 1927

- sem ocorrências

### 1928

- sem ocorrências

### 1929

- sem ocorrências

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

### 1935

- sem ocorrências

### 1936

- sem ocorrências

### 1937

- sem ocorrências

### 1938

- sem ocorrências

### 1939

- sem ocorrências

### 1940

- sem ocorrências

### 1941

- sem ocorrências

### 1942

- sem ocorrências

### 1943

- sem ocorrências

### 1944

- sem ocorrências

### 1945

- sem ocorrências

### 1946

- sem ocorrências

### 1947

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

- sem ocorrências

### 1954

- sem ocorrências

### 1955

- sem ocorrências

### 1956

- sem ocorrências

### 1957

- sem ocorrências

### 1958

- 1 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Clíper
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Educandos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Fast Clube
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guanabara
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Internacional
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Labor
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Princesa Isabel
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Sul América
- Clíper — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cliper)
- Educandos — clube que o ogol não tem; entra só pela RSSSF
- Fast Clube — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Fast-AM)
- Guanabara — clube que o ogol não tem; entra só pela RSSSF
- Internacional — clube que o ogol não tem; entra só pela RSSSF
- Labor — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Labor)
- Princesa Isabel — clube que o ogol não tem; entra só pela RSSSF
- Santos — clube que o ogol não tem; entra só pela RSSSF
- Sul América — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Sul América)

### 1959

- sem ocorrências

### 1960

- sem ocorrências

### 1961

- sem ocorrências

### 1962

- sem ocorrências

### 1963

- tabela publicada x jogos — Primeira fase / -: São Raimundo tabela [7, 5, 0, 2, 25, 18] jogos [8, 5, 0, 3, 25, 18] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / -: Fast-AM tabela [7, 5, 0, 2, 18, 14] jogos [8, 6, 0, 2, 18, 14] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / -: São Raimundo tabela [7, 5, 0, 2, 25, 18] jogos [8, 5, 0, 3, 25, 18] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / -: Fast-AM tabela [7, 5, 0, 2, 18, 14] jogos [8, 6, 0, 2, 18, 14] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — Terceira fase / -: Rio Negro-AM tabela [7, 5, 1, 1, 15, 9] jogos [9, 5, 2, 2, 15, 10] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — Terceira fase / -: América-AM tabela [7, 4, 3, 0, 25, 19] jogos [9, 5, 4, 0, 19, 9] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — Terceira fase / -: Nacional-AM tabela [7, 2, 5, 0, 20, 10] jogos [7, 2, 5, 0, 12, 7] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Terceira fase / -: Fast-AM tabela [7, 2, 3, 2, 23, 22] jogos [7, 2, 3, 2, 15, 12] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Terceira fase / -: Rio Negro-AM tabela [7, 5, 1, 1, 15, 9] jogos [9, 5, 2, 2, 15, 10] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — Terceira fase / -: América-AM tabela [7, 4, 3, 0, 25, 19] jogos [9, 5, 4, 0, 19, 9] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — Terceira fase / -: Nacional-AM tabela [7, 2, 5, 0, 20, 10] jogos [7, 2, 5, 0, 12, 7] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Terceira fase / -: Fast-AM tabela [7, 2, 3, 2, 23, 22] jogos [7, 2, 3, 2, 15, 12] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Nacional-AM tabela [2, 1, 1, 0, 5, 3] jogos [3, 2, 1, 0, 8, 3] — a tabela conta 2 jogos e as fontes trazem 3
- tabela publicada x jogos — Fase final / -: América-AM tabela [2, 1, 1, 0, 3, 2] jogos [3, 1, 1, 1, 3, 5] — a tabela conta 2 jogos e as fontes trazem 3
- só na RSSSF (não achado no ogol): Auto Esporte-AM None-None Sul América (1964-01-11)

### 1964

- sem ocorrências

### 1965

- sem ocorrências

### 1966

- campeão pela lista oficial, São Raimundo; o 1º pela soma dos jogos da última fase é Nacional-AM (desempate, jogo extra ou pontos tirados fora de campo)

### 1967

- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Olímpico-AM x Nacional-AM na FINAL sempre na mesma ordem) — ogol Nacional-AM 0-2 Olímpico-AM (1968-02-24)

### 1968

- sem ocorrências

### 1969

- placar diferente no ogol — Olímpico-AM x Rodoviária (1969-05-21): RSSSF 2-0, ogol 2-1; fica o da RSSSF
- placar diferente no ogol — América-AM x Olímpico-AM (1969-08-03): RSSSF 1-1, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Nacional-AM x Fast-AM (1969-08-05): RSSSF 2-0, ogol 1-1; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Nacional-AM 2-0 Fast-AM: RSSSF 1969-08-05, ogol 1969-08-10; fica a da RSSSF
- jogo só no ogol, incluído em Fase única: Rio Negro-AM 1-1 São Raimundo (1969-08-06)
- só na RSSSF (não achado no ogol): Rio Negro-AM None-None São Raimundo (1969-06-25)

### 1970

- placar diferente no ogol — Nacional-AM x Rio Negro-AM (1970-12-11): RSSSF 2-0, ogol 2-2; fica o da RSSSF
- data com dia e mês trocados na RSSSF em 1 jogos (ex.: Nacional-AM x Rio Negro-AM); fica a data do ogol

### 1971

- sem ocorrências

### 1972

- placar diferente no ogol — Nacional-AM x América-AM (1972-03-26): RSSSF 1-0, ogol 1-1; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Nacional-AM 0-0 Olímpico-AM: RSSSF 1972-02-23, ogol 1972-02-28; fica a da RSSSF

### 1973

- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Rodoviária x Rio Negro-AM na FINAL sempre na mesma ordem) — ogol Rio Negro-AM 1-1 Rodoviária (1973-08-08)

### 1974

- placar diferente no ogol — Sul América x América-AM (1974-11-10): RSSSF 3-1, ogol 3-0; fica o da RSSSF
- data com dia e mês trocados na RSSSF em 1 jogos (ex.: Sul América x América-AM); fica a data do ogol
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Nacional-AM 2-0 São Raimundo: RSSSF 1974-11-10, ogol 1974-11-14; fica a da RSSSF

### 1975

- tabela publicada x jogos — 2º Turno / -: Nacional-AM tabela [5, 4, 0, 1, 15, 2] jogos [6, 5, 0, 1, 16, 2] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — 2º Turno / -: Rio Negro-AM tabela [5, 3, 2, 0, 6, 1] jogos [6, 3, 2, 1, 6, 2] — a tabela conta 5 jogos e as fontes trazem 6

### 1976

- tabela publicada x jogos — Segunda fase / -: Nacional-AM tabela [6, 5, 1, 0, 9, 2] jogos [32, 20, 8, 4, 50, 17] — a tabela conta 6 jogos e as fontes trazem 32
- tabela publicada x jogos — Segunda fase / -: Rio Negro-AM tabela [6, 4, 1, 1, 10, 2] jogos [32, 18, 7, 7, 50, 15] — a tabela conta 6 jogos e as fontes trazem 32
- tabela publicada x jogos — Segunda fase / -: São Raimundo tabela [6, 4, 0, 2, 12, 9] jogos [23, 11, 6, 6, 30, 36] — a tabela conta 6 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Rodoviária tabela [6, 2, 3, 1, 9, 5] jogos [24, 6, 7, 11, 29, 34] — a tabela conta 6 jogos e as fontes trazem 24
- tabela publicada x jogos — Segunda fase / -: Fast-AM tabela [6, 2, 1, 3, 8, 6] jogos [32, 14, 9, 9, 43, 31] — a tabela conta 6 jogos e as fontes trazem 32
- tabela publicada x jogos — Segunda fase / -: América-AM tabela [6, 1, 0, 5, 5, 14] jogos [21, 2, 1, 18, 10, 45] — a tabela conta 6 jogos e as fontes trazem 21
- tabela publicada x jogos — Segunda fase / -: Sul América tabela [6, 0, 0, 6, 1, 16] jogos [22, 2, 2, 18, 17, 51] — a tabela conta 6 jogos e as fontes trazem 22
- tabela publicada x jogos — Terceira fase / -: Rio Negro-AM tabela [2, 0, 2, 0, 1, 1] jogos [32, 18, 7, 7, 50, 15] — a tabela conta 2 jogos e as fontes trazem 32
- tabela publicada x jogos — Terceira fase / -: Fast-AM tabela [2, 1, 1, 0, 2, 0] jogos [32, 14, 9, 9, 43, 31] — a tabela conta 2 jogos e as fontes trazem 32
- tabela publicada x jogos — Terceira fase / -: Nacional-AM tabela [3, 2, 0, 1, 1, 1] jogos [32, 20, 8, 4, 50, 17] — a tabela conta 3 jogos e as fontes trazem 32
- tabela publicada x jogos — Primeira fase / -: Nacional-AM tabela [6, 5, 1, 0, 16, 4] jogos [32, 20, 8, 4, 50, 17] — a tabela conta 6 jogos e as fontes trazem 32
- tabela publicada x jogos — Primeira fase / -: Rio Negro-AM tabela [6, 4, 0, 2, 15, 5] jogos [32, 18, 7, 7, 50, 15] — a tabela conta 6 jogos e as fontes trazem 32
- tabela publicada x jogos — Primeira fase / -: Fast-AM tabela [11, 6, 4, 1, 1, 10] jogos [32, 14, 9, 9, 43, 31] — a tabela conta 11 jogos e as fontes trazem 32
- tabela publicada x jogos — Primeira fase / -: Rodoviária tabela [6, 1, 2, 3, 8, 11] jogos [24, 6, 7, 11, 29, 34] — a tabela conta 6 jogos e as fontes trazem 24
- tabela publicada x jogos — Primeira fase / -: São Raimundo tabela [5, 1, 2, 2, 3, 14] jogos [23, 11, 6, 6, 30, 36] — a tabela conta 5 jogos e as fontes trazem 23
- tabela publicada x jogos — Primeira fase / -: Sul América tabela [5, 0, 2, 3, 7, 11] jogos [22, 2, 2, 18, 17, 51] — a tabela conta 5 jogos e as fontes trazem 22
- tabela publicada x jogos — Primeira fase / -: América-AM tabela [4, 0, 0, 4, 0, 9] jogos [21, 2, 1, 18, 10, 45] — a tabela conta 4 jogos e as fontes trazem 21
- tabela publicada x jogos — Segunda fase / -: Nacional-AM tabela [6, 5, 1, 0, 8, 0] jogos [32, 20, 8, 4, 50, 17] — a tabela conta 6 jogos e as fontes trazem 32
- tabela publicada x jogos — Segunda fase / -: Rio Negro-AM tabela [6, 4, 2, 0, 13, 1] jogos [32, 18, 7, 7, 50, 15] — a tabela conta 6 jogos e as fontes trazem 32
- tabela publicada x jogos — Segunda fase / -: Fast-AM tabela [6, 3, 2, 1, 7, 4] jogos [32, 14, 9, 9, 43, 31] — a tabela conta 6 jogos e as fontes trazem 32
- tabela publicada x jogos — Segunda fase / -: São Raimundo tabela [6, 3, 1, 2, 9, 10] jogos [23, 11, 6, 6, 30, 36] — a tabela conta 6 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Rodoviária tabela [6, 1, 0, 5, 6, 11] jogos [24, 6, 7, 11, 29, 34] — a tabela conta 6 jogos e as fontes trazem 24
- tabela publicada x jogos — Segunda fase / -: Sul América tabela [5, 1, 0, 4, 5, 12] jogos [22, 2, 2, 18, 17, 51] — a tabela conta 5 jogos e as fontes trazem 22
- tabela publicada x jogos — Segunda fase / -: América-AM tabela [5, 0, 0, 5, 2, 12] jogos [21, 2, 1, 18, 10, 45] — a tabela conta 5 jogos e as fontes trazem 21
- tabela publicada x jogos — Terceira fase / -: Nacional-AM tabela [2, 0, 1, 1, 1, 2] jogos [32, 20, 8, 4, 50, 17] — a tabela conta 2 jogos e as fontes trazem 32
- tabela publicada x jogos — Terceira fase / -: Rio Negro-AM tabela [2, 1, 0, 1, 2, 2] jogos [32, 18, 7, 7, 50, 15] — a tabela conta 2 jogos e as fontes trazem 32
- tabela publicada x jogos — Terceira fase / -: Fast-AM tabela [2, 1, 1, 0, 3, 2] jogos [32, 14, 9, 9, 43, 31] — a tabela conta 2 jogos e as fontes trazem 32
- tabela publicada x jogos — Fase final / -: Rio Negro-AM tabela [4, 2, 1, 1, 1, 0] jogos [4, 1, 2, 1, 1, 1] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada

### 1977

- placar diferente no ogol — América-AM x Nacional-AM (1977-09-01): RSSSF 0-0, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Nacional-AM x Libermorro (1977-09-17): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- classificação geral da página: Libermorro -2 ponto(s) no total (2 pontos com 0 V e 4 E)

### 1978

- tabela publicada x jogos — Segunda fase / -: Nacional-AM tabela [5, 5, 0, 0, 11, 5] jogos [4, 4, 0, 0, 10, 3] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — Segunda fase / -: Fast-AM tabela [5, 4, 0, 1, 14, 3] jogos [4, 4, 0, 0, 12, 2] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — Terceira fase / -: São Raimundo tabela [5, 3, 1, 1, 8, 5] jogos [7, 3, 1, 3, 10, 10] — a tabela conta 5 jogos e as fontes trazem 7
- tabela publicada x jogos — Terceira fase / -: América-AM tabela [5, 3, 1, 1, 6, 5] jogos [7, 4, 1, 2, 8, 7] — a tabela conta 5 jogos e as fontes trazem 7
- tabela publicada x jogos — Terceira fase / -: Nacional-AM tabela [5, 2, 3, 0, 7, 3] jogos [7, 4, 3, 0, 11, 4] — a tabela conta 5 jogos e as fontes trazem 7
- vice pela Wikipédia: Fast-AM (Futebol Nacional (Fast) e Wikipédia (Fast Clube); o 2º da tabela é o América-AM)

### 1979

- tabela publicada x jogos — Fase final / -: Rio Negro-AM tabela [2, 1, 0, 1, 0, 1] jogos [27, 13, 6, 8, 42, 32] — a tabela conta 2 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase final / -: Nacional-AM tabela [2, 0, 2, 0, 1, 1] jogos [27, 20, 5, 2, 64, 8] — a tabela conta 2 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase final / -: Fast-AM tabela [2, 0, 1, 1, 1, 2] jogos [26, 12, 7, 7, 33, 25] — a tabela conta 2 jogos e as fontes trazem 26
- tabela publicada x jogos — Primeira fase / -: Nacional-AM tabela [6, 5, 1, 0, 13, 1] jogos [27, 20, 5, 2, 64, 8] — a tabela conta 6 jogos e as fontes trazem 27
- tabela publicada x jogos — Primeira fase / -: Fast-AM tabela [6, 4, 2, 0, 10, 3] jogos [26, 12, 7, 7, 33, 25] — a tabela conta 6 jogos e as fontes trazem 26
- tabela publicada x jogos — Primeira fase / -: Rio Negro-AM tabela [6, 4, 0, 2, 13, 9] jogos [27, 13, 6, 8, 42, 32] — a tabela conta 6 jogos e as fontes trazem 27
- tabela publicada x jogos — Primeira fase / -: Sul América tabela [6, 2, 0, 4, 9, 9] jogos [18, 4, 4, 10, 17, 30] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: São Raimundo tabela [6, 2, 0, 4, 4, 13] jogos [18, 4, 2, 12, 18, 40] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: América-AM tabela [6, 1, 1, 4, 2, 9] jogos [18, 3, 6, 9, 19, 40] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Libermorro tabela [6, 0, 2, 4, 5, 12] jogos [18, 2, 6, 10, 16, 34] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — Fase final / -: Nacional-AM tabela [2, 2, 0, 0, 6, 2] jogos [27, 20, 5, 2, 64, 8] — a tabela conta 2 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase final / -: Rio Negro-AM tabela [2, 0, 1, 1, 2, 3] jogos [27, 13, 6, 8, 42, 32] — a tabela conta 2 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase final / -: Fast-AM tabela [2, 0, 1, 1, 2, 5] jogos [26, 12, 7, 7, 33, 25] — a tabela conta 2 jogos e as fontes trazem 26
- tabela publicada x jogos — Primeira fase / -: Fast-AM tabela [6, 4, 2, 0, 10, 2] jogos [26, 12, 7, 7, 33, 25] — a tabela conta 6 jogos e as fontes trazem 26
- tabela publicada x jogos — Primeira fase / -: Nacional-AM tabela [6, 4, 1, 1, 14, 2] jogos [27, 20, 5, 2, 64, 8] — a tabela conta 6 jogos e as fontes trazem 27
- tabela publicada x jogos — Primeira fase / -: Rio Negro-AM tabela [6, 2, 2, 2, 16, 10] jogos [27, 13, 6, 8, 42, 32] — a tabela conta 6 jogos e as fontes trazem 27
- tabela publicada x jogos — Primeira fase / -: Sul América tabela [6, 1, 4, 1, 6, 8] jogos [18, 4, 4, 10, 17, 30] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: São Raimundo tabela [6, 2, 1, 3, 10, 13] jogos [18, 4, 2, 12, 18, 40] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Libermorro tabela [6, 0, 3, 3, 6, 13] jogos [18, 2, 6, 10, 16, 34] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: América-AM tabela [6, 0, 3, 3, 8, 22] jogos [18, 3, 6, 9, 19, 40] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — Fase final / -: Nacional-AM tabela [2, 1, 1, 0, 2, 0] jogos [27, 20, 5, 2, 64, 8] — a tabela conta 2 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase final / -: Rio Negro-AM tabela [2, 1, 1, 0, 2, 1] jogos [27, 13, 6, 8, 42, 32] — a tabela conta 2 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase final / -: Fast-AM tabela [2, 0, 0, 2, 1, 4] jogos [26, 12, 7, 7, 33, 25] — a tabela conta 2 jogos e as fontes trazem 26
- tabela publicada x jogos — Fase final / -: Rio Negro-AM tabela [2, 2, 0, 0, 3, 1] jogos [27, 13, 6, 8, 42, 32] — a tabela conta 2 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase final / -: Nacional-AM tabela [2, 1, 0, 1, 2, 1] jogos [27, 20, 5, 2, 64, 8] — a tabela conta 2 jogos e as fontes trazem 27
- tabela publicada x jogos — Fase final / -: Fast-AM tabela [2, 0, 0, 2, 1, 4] jogos [26, 12, 7, 7, 33, 25] — a tabela conta 2 jogos e as fontes trazem 26
- placar diferente no ogol — Nacional-AM x Sul América (1979-06-20): RSSSF 4-0, ogol 2-0; fica o da RSSSF
- placar diferente no ogol — Nacional-AM x Fast-AM (1979-09-12): RSSSF 2-0, ogol 2-1; fica o da RSSSF

### 1980

- tabela publicada x jogos — Fase final / -: Nacional-AM tabela [2, 1, 1, 0, 3, 2] jogos [8, 3, 2, 3, 10, 7] — a tabela conta 2 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Rio Negro-AM tabela [2, 0, 2, 0, 1, 1] jogos [8, 2, 4, 2, 5, 6] — a tabela conta 2 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: Nacional-AM tabela [8, 5, 3, 0, 14, 2] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Primeira fase / Grupo A: América-AM tabela [8, 4, 1, 3, 9, 9] jogos [10, 6, 1, 3, 15, 10] — a tabela conta 8 jogos e as fontes trazem 10
- tabela publicada x jogos — Primeira fase / Grupo A: Penarol-AM tabela [8, 4, 1, 3, 12, 14] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Primeira fase / Grupo A: São Raimundo tabela [8, 1, 4, 3, 6, 8] jogos [8, 2, 1, 5, 6, 12] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: Fast-AM tabela [8, 5, 3, 0, 11, 0] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Primeira fase / Grupo B: Rio Negro-AM tabela [8, 4, 1, 3, 20, 9] jogos [9, 4, 1, 4, 17, 10] — a tabela conta 8 jogos e as fontes trazem 9
- tabela publicada x jogos — Primeira fase / Grupo B: Sul América tabela [8, 3, 0, 5, 6, 16] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Primeira fase / Grupo B: Olaria-AM tabela [7, 1, 3, 3, 5, 11] jogos [9, 0, 1, 8, 4, 31] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — Primeira fase / Grupo B: Libermorro tabela [7, 0, 0, 7, 5, 19] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Fase final / -: Fast-AM tabela [2, 1, 0, 1, 0, 1] jogos [28, 13, 10, 5, 33, 14] — a tabela conta 2 jogos e as fontes trazem 28
- tabela publicada x jogos — Fase final / -: Nacional-AM tabela [2, 1, 0, 1, 3, 2] jogos [30, 18, 8, 4, 48, 16] — a tabela conta 2 jogos e as fontes trazem 30
- tabela publicada x jogos — Fase final / -: Rio Negro-AM tabela [2, 0, 1, 1, 1, 3] jogos [30, 14, 8, 8, 50, 24] — a tabela conta 2 jogos e as fontes trazem 30
- tabela publicada x jogos — Primeira fase / Grupo A: Fast-AM tabela [6, 3, 3, 0, 8, 4] jogos [10, 6, 4, 0, 14, 1] — a tabela conta 6 jogos e as fontes trazem 10
- tabela publicada x jogos — Primeira fase / Grupo A: Sul América tabela [5, 1, 1, 3, 3, 7] jogos [10, 5, 0, 5, 13, 15] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Primeira fase / Grupo A: América-AM tabela [6, 0, 2, 4, 3, 9] jogos [10, 6, 1, 3, 15, 10] — a tabela conta 6 jogos e as fontes trazem 10
- tabela publicada x jogos — Primeira fase / Grupo B: Nacional-AM tabela [6, 4, 2, 0, 9, 2] jogos [9, 7, 2, 0, 21, 5] — a tabela conta 6 jogos e as fontes trazem 9
- tabela publicada x jogos — Primeira fase / Grupo B: Rio Negro-AM tabela [6, 3, 2, 1, 9, 4] jogos [9, 4, 1, 4, 17, 10] — a tabela conta 6 jogos e as fontes trazem 9
- tabela publicada x jogos — Primeira fase / Grupo B: Penarol-AM tabela [6, 3, 1, 2, 14, 7] jogos [9, 5, 0, 4, 20, 16] — a tabela conta 6 jogos e as fontes trazem 9
- tabela publicada x jogos — Primeira fase / Grupo B: Olaria-AM tabela [5, 0, 1, 4, 3, 16] jogos [9, 0, 1, 8, 4, 31] — a tabela conta 5 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: Fast-AM tabela [2, 2, 0, 0, 2, 0] jogos [28, 13, 10, 5, 33, 14] — a tabela conta 2 jogos e as fontes trazem 28
- tabela publicada x jogos — Fase final / -: Nacional-AM tabela [2, 0, 1, 1, 0, 1] jogos [30, 18, 8, 4, 48, 16] — a tabela conta 2 jogos e as fontes trazem 30
- tabela publicada x jogos — Fase final / -: Rio Negro-AM tabela [2, 0, 1, 1, 0, 1] jogos [30, 14, 8, 8, 50, 24] — a tabela conta 2 jogos e as fontes trazem 30
- tabela publicada x jogos — Fase final / -: Nacional-AM tabela [2, 1, 0, 1, 4, 2] jogos [30, 18, 8, 4, 48, 16] — a tabela conta 2 jogos e as fontes trazem 30
- tabela publicada x jogos — Fase final / -: Rio Negro-AM tabela [2, 2, 0, 0, 3, 1] jogos [30, 14, 8, 8, 50, 24] — a tabela conta 2 jogos e as fontes trazem 30
- tabela publicada x jogos — Fase final / -: Fast-AM tabela [2, 0, 0, 2, 0, 4] jogos [28, 13, 10, 5, 33, 14] — a tabela conta 2 jogos e as fontes trazem 28
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Fast-AM 1-0 Rio Negro-AM: RSSSF 1980-10-06, ogol 1980-08-06; fica a da RSSSF

### 1981

- tabela publicada x jogos — Fase final / -: Nacional-AM tabela [3, 3, 0, 0, 5, 1] jogos [6, 6, 0, 0, 10, 1] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Penarol-AM tabela [2, 0, 0, 2, 2, 5] jogos [4, 0, 0, 4, 2, 6] — a tabela conta 2 jogos e as fontes trazem 4
- tabela publicada x jogos — Primeira fase / -: Nacional-AM tabela [5, 3, 1, 1, 8, 3] jogos [17, 15, 1, 1, 36, 5] — a tabela conta 5 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Sul América tabela [5, 1, 4, 0, 5, 3] jogos [14, 4, 6, 4, 11, 17] — a tabela conta 5 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / -: Penarol-AM tabela [5, 2, 1, 2, 6, 9] jogos [15, 5, 2, 8, 15, 22] — a tabela conta 5 jogos e as fontes trazem 15
- tabela publicada x jogos — Primeira fase / -: Libermorro tabela [5, 1, 3, 1, 9, 9] jogos [13, 1, 3, 9, 11, 30] — a tabela conta 5 jogos e as fontes trazem 13
- tabela publicada x jogos — Primeira fase / -: Fast-AM tabela [5, 1, 3, 1, 6, 6] jogos [14, 4, 7, 3, 20, 14] — a tabela conta 5 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / -: América-AM tabela [5, 0, 2, 3, 6, 10] jogos [13, 3, 3, 7, 17, 24] — a tabela conta 5 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase final / -: Nacional-AM tabela [3, 3, 0, 0, 5, 0] jogos [6, 6, 0, 0, 10, 1] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Penarol-AM tabela [2, 0, 0, 2, 0, 1] jogos [4, 0, 0, 4, 2, 6] — a tabela conta 2 jogos e as fontes trazem 4

### 1982

- tabela publicada x jogos — Fase final / -: Rio Negro-AM tabela [3, 2, 1, 0, 7, 1] jogos [6, 5, 1, 0, 15, 2] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Nacional-AM tabela [3, 2, 0, 1, 5, 3] jogos [6, 4, 0, 2, 11, 3] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / -: Rio Negro-AM tabela [6, 5, 0, 1, 11, 1] jogos [18, 15, 2, 1, 37, 5] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Nacional-AM tabela [6, 3, 3, 0, 6, 1] jogos [18, 10, 5, 3, 25, 7] — a tabela conta 6 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Sul América tabela [6, 3, 2, 1, 6, 4] jogos [15, 3, 4, 8, 9, 22] — a tabela conta 6 jogos e as fontes trazem 15
- tabela publicada x jogos — Primeira fase / -: Fast-AM tabela [6, 2, 1, 3, 9, 6] jogos [15, 5, 5, 5, 17, 10] — a tabela conta 6 jogos e as fontes trazem 15
- tabela publicada x jogos — Primeira fase / -: América-AM tabela [6, 2, 1, 3, 8, 11] jogos [15, 3, 4, 8, 15, 33] — a tabela conta 6 jogos e as fontes trazem 15
- tabela publicada x jogos — Primeira fase / -: Libermorro tabela [6, 1, 1, 4, 4, 15] jogos [12, 2, 3, 7, 9, 24] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — Primeira fase / -: Penarol-AM tabela [6, 0, 2, 4, 4, 10] jogos [15, 2, 5, 8, 12, 23] — a tabela conta 6 jogos e as fontes trazem 15
- tabela publicada x jogos — Fase final / -: Rio Negro-AM tabela [3, 3, 0, 0, 8, 1] jogos [6, 5, 1, 0, 15, 2] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Nacional-AM tabela [3, 2, 0, 1, 6, 0] jogos [6, 4, 0, 2, 11, 3] — a tabela conta 3 jogos e as fontes trazem 6
- placar diferente no ogol — Nacional-AM x Fast-AM (1982-08-08): RSSSF 0-0, ogol 1-1; fica o da RSSSF
- Fase final: Rio Negro-AM com 7 pontos na tabela (+1), mas a linha não fecha com os jogos lidos: sem ajuste

### 1983

- tabela publicada x jogos — Segunda fase / -: Nacional-AM tabela [3, 2, 1, 0, 8, 1] jogos [6, 5, 1, 0, 18, 3] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: Rio Negro-AM tabela [3, 1, 1, 1, 4, 1] jogos [6, 3, 1, 2, 11, 4] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: América-AM tabela [3, 0, 0, 3, 1, 12] jogos [6, 0, 1, 5, 4, 21] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / -: Nacional-AM tabela [7, 6, 1, 0, 15, 2] jogos [24, 15, 7, 2, 44, 12] — a tabela conta 7 jogos e as fontes trazem 24
- tabela publicada x jogos — Primeira fase / -: Rio Negro-AM tabela [7, 6, 1, 0, 14, 1] jogos [24, 13, 7, 4, 35, 11] — a tabela conta 7 jogos e as fontes trazem 24
- tabela publicada x jogos — Primeira fase / -: América-AM tabela [7, 3, 1, 3, 9, 9] jogos [20, 5, 7, 8, 20, 35] — a tabela conta 7 jogos e as fontes trazem 20
- tabela publicada x jogos — Primeira fase / -: Libermorro tabela [7, 3, 1, 3, 8, 10] jogos [17, 6, 4, 7, 18, 24] — a tabela conta 7 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Sul América tabela [7, 3, 1, 3, 6, 11] jogos [14, 5, 2, 7, 14, 20] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / -: Penarol-AM tabela [7, 1, 4, 2, 5, 5] jogos [17, 6, 7, 4, 19, 16] — a tabela conta 7 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Fast-AM tabela [7, 1, 0, 6, 9, 17] jogos [14, 1, 1, 12, 11, 29] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / -: São Raimundo tabela [7, 0, 1, 6, 4, 15] jogos [14, 1, 5, 8, 8, 22] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Nacional-AM tabela [3, 3, 0, 0, 10, 2] jogos [6, 5, 1, 0, 18, 3] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: Rio Negro-AM tabela [3, 2, 0, 1, 7, 3] jogos [6, 3, 1, 2, 11, 4] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: América-AM tabela [3, 0, 1, 2, 3, 9] jogos [6, 0, 1, 5, 4, 21] — a tabela conta 3 jogos e as fontes trazem 6

### 1984

- tabela publicada x jogos — 1º Turno / -: São Raimundo tabela [7, 0, 2, 5, 5, 17] jogos [7, 0, 2, 5, 6, 17] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / -: Sul América tabela [7, 2, 0, 5, 8, 12] jogos [8, 2, 1, 5, 10, 14] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — 2º Turno / -: São Raimundo tabela [7, 0, 1, 6, 5, 18] jogos [6, 0, 0, 6, 3, 16] — a tabela conta 7 jogos e as fontes trazem 6

### 1985

- tabela publicada x jogos — Segunda fase / -: Nacional-AM tabela [3, 2, 1, 0, 6, 1] jogos [6, 5, 1, 0, 15, 3] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: Rio Negro-AM tabela [3, 2, 1, 0, 7, 1] jogos [6, 4, 1, 1, 16, 4] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: Penarol-AM tabela [3, 1, 0, 2, 6, 8] jogos [6, 2, 0, 4, 9, 18] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / Grupo A: Penarol-AM tabela [7, 5, 0, 2, 12, 7] jogos [6, 5, 0, 1, 9, 4] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / Grupo A: Nacional-AM tabela [7, 4, 2, 1, 17, 6] jogos [6, 4, 1, 1, 10, 3] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / Grupo A: Libermorro tabela [7, 2, 0, 5, 5, 11] jogos [6, 1, 1, 4, 3, 8] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / Grupo A: São Raimundo tabela [7, 1, 1, 5, 4, 13] jogos [6, 1, 0, 5, 4, 11] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / Grupo B: Rio Negro-AM tabela [7, 4, 3, 0, 14, 5] jogos [6, 2, 3, 1, 10, 8] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / Grupo B: América-AM tabela [7, 4, 0, 3, 9, 12] jogos [6, 2, 0, 4, 7, 10] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / Grupo B: Fast-AM tabela [7, 2, 3, 2, 10, 10] jogos [6, 3, 1, 2, 9, 7] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / Grupo B: Sul América tabela [7, 1, 1, 5, 6, 13] jogos [6, 2, 2, 2, 9, 10] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: Nacional-AM tabela [3, 3, 0, 0, 9, 2] jogos [6, 5, 1, 0, 15, 3] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: Rio Negro-AM tabela [3, 2, 0, 1, 9, 3] jogos [6, 4, 1, 1, 16, 4] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: Penarol-AM tabela [3, 1, 0, 2, 3, 10] jogos [6, 2, 0, 4, 9, 18] — a tabela conta 3 jogos e as fontes trazem 6

### 1986

- tabela publicada x jogos — Segunda fase / -: Rio Negro-AM tabela [6, 3, 0, 3, 9, 6] jogos [12, 7, 2, 3, 17, 7] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / -: Penarol-AM tabela [6, 2, 1, 3, 6, 9] jogos [12, 5, 2, 5, 12, 17] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / -: Fast-AM tabela [6, 1, 0, 5, 7, 17] jogos [12, 3, 2, 7, 17, 24] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — Primeira fase / Grupo A: Fast-AM tabela [7, 6, 0, 1, 12, 3] jogos [6, 3, 0, 3, 5, 4] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / Grupo A: Rio Negro-AM tabela [7, 5, 0, 2, 14, 4] jogos [6, 4, 1, 1, 9, 1] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / Grupo A: Nacional-AM tabela [7, 4, 2, 1, 11, 2] jogos [6, 4, 1, 1, 4, 1] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / Grupo A: América-AM tabela [7, 1, 2, 4, 4, 16] jogos [6, 0, 0, 6, 1, 13] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / Grupo B: Penarol-AM tabela [7, 4, 1, 2, 14, 6] jogos [6, 6, 0, 0, 13, 2] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / Grupo B: Sul América tabela [7, 2, 2, 3, 8, 13] jogos [6, 3, 1, 2, 8, 8] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / Grupo B: Libermorro tabela [7, 1, 1, 5, 7, 14] jogos [6, 1, 1, 4, 7, 11] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / Grupo B: São Raimundo tabela [7, 0, 2, 5, 5, 17] jogos [6, 0, 2, 4, 2, 9] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: Rio Negro-AM tabela [6, 4, 2, 0, 8, 1] jogos [12, 7, 2, 3, 17, 7] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / -: Penarol-AM tabela [6, 3, 1, 2, 6, 8] jogos [12, 5, 2, 5, 12, 17] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / -: Fast-AM tabela [6, 2, 2, 2, 10, 7] jogos [12, 3, 2, 7, 17, 24] — a tabela conta 6 jogos e as fontes trazem 12

### 1987

- tabela publicada x jogos — Segunda fase / -: Rio Negro-AM tabela [2, 1, 1, 0, 3, 1] jogos [22, 20, 1, 1, 62, 7] — a tabela conta 2 jogos e as fontes trazem 22
- tabela publicada x jogos — Segunda fase / -: Nacional-AM tabela [2, 0, 2, 0, 1, 1] jogos [22, 15, 3, 4, 42, 16] — a tabela conta 2 jogos e as fontes trazem 22
- tabela publicada x jogos — Segunda fase / -: Princesa tabela [2, 0, 1, 1, 0, 2] jogos [20, 6, 5, 9, 17, 22] — a tabela conta 2 jogos e as fontes trazem 20
- tabela publicada x jogos — Primeira fase / Grupo A: Rio Negro-AM tabela [8, 8, 0, 0, 31, 0] jogos [4, 4, 0, 0, 11, 1] — a tabela conta 8 jogos e as fontes trazem 4
- tabela publicada x jogos — Primeira fase / Grupo A: Penarol-AM tabela [8, 3, 3, 2, 9, 9] jogos [4, 1, 1, 2, 4, 8] — a tabela conta 8 jogos e as fontes trazem 4
- tabela publicada x jogos — Primeira fase / Grupo A: Fast-AM tabela [8, 1, 5, 2, 5, 7] jogos [4, 0, 1, 3, 2, 8] — a tabela conta 8 jogos e as fontes trazem 4
- tabela publicada x jogos — Primeira fase / Grupo B: Nacional-AM tabela [8, 6, 1, 1, 17, 6] jogos [4, 4, 0, 0, 9, 2] — a tabela conta 8 jogos e as fontes trazem 4
- tabela publicada x jogos — Primeira fase / Grupo B: América-AM tabela [8, 3, 1, 4, 8, 15] jogos [4, 0, 1, 3, 1, 7] — a tabela conta 8 jogos e as fontes trazem 4
- tabela publicada x jogos — Primeira fase / Grupo B: São Raimundo tabela [8, 1, 4, 3, 5, 10] jogos [4, 1, 1, 2, 4, 5] — a tabela conta 8 jogos e as fontes trazem 4
- tabela publicada x jogos — Primeira fase / Grupo C: Princesa tabela [8, 3, 2, 3, 4, 7] jogos [4, 3, 1, 0, 6, 1] — a tabela conta 8 jogos e as fontes trazem 4
- tabela publicada x jogos — Primeira fase / Grupo C: Sul América tabela [8, 1, 2, 5, 6, 16] jogos [4, 2, 1, 1, 7, 4] — a tabela conta 8 jogos e as fontes trazem 4
- tabela publicada x jogos — Primeira fase / Grupo C: Libermorro tabela [8, 0, 2, 6, 7, 22] jogos [4, 0, 0, 4, 2, 10] — a tabela conta 8 jogos e as fontes trazem 4
- tabela publicada x jogos — Segunda fase / -: Nacional-AM tabela [2, 2, 0, 0, 2, 0] jogos [22, 15, 3, 4, 42, 16] — a tabela conta 2 jogos e as fontes trazem 22
- tabela publicada x jogos — Segunda fase / -: Rio Negro-AM tabela [2, 1, 0, 1, 2, 2] jogos [22, 20, 1, 1, 62, 7] — a tabela conta 2 jogos e as fontes trazem 22
- tabela publicada x jogos — Segunda fase / -: Princesa tabela [2, 0, 0, 2, 1, 3] jogos [20, 6, 5, 9, 17, 22] — a tabela conta 2 jogos e as fontes trazem 20

### 1988

- tabela publicada x jogos — Segunda fase / Grupo B: Penarol-AM tabela [5, 1, 2, 2, 3, 1] jogos [5, 2, 1, 2, 2, 3] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Rio Negro-AM
- Segunda fase / Grupo B: Penarol-AM com 5 pontos na classificação geral (+1), mas a linha não fecha com os jogos lidos: sem ajuste

### 1989

- sem ocorrências

### 1990

- sem ocorrências

### 1991

- tabela publicada x jogos — 1º Turno / -: Nacional-AM tabela [5, 4, 0, 1, 5, 2] jogos [5, 3, 1, 1, 5, 2] — placar diverge entre RSSSF e ogol em Nacional-AM x Penarol-AM (0-0 x None-None) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 1º Turno / -: Penarol-AM tabela [5, 1, 1, 3, 5, 6] jogos [5, 1, 2, 2, 5, 6] — placar diverge entre RSSSF e ogol em Nacional-AM x Penarol-AM (0-0 x None-None) e nenhuma das versões fecha com a tabela; fica a RSSSF
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Nacional-AM

### 1992

- sem ocorrências

### 1993

- sem ocorrências

### 1994

- sem ocorrências

### 1995

- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Nacional-AM

### 1996

- data diferente entre RSSSF e ogol (mais de 3 dias) em 7 jogos, com o Futebol Nacional dando a do ogol (ex.: Cliper x Libermorro, ogol 1996-07-06); fica a do ogol
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Sul América 1-1 Libermorro: RSSSF 1996-03-31, ogol 1996-04-06; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Rio Negro-AM 0-1 Fast-AM: RSSSF 1996-03-31, ogol 1996-04-07; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — São Raimundo 1-1 América-AM: RSSSF 1996-03-31, ogol 1996-04-14; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Fast-AM 3-0 Sul América: RSSSF 1996-04-21, ogol 1996-04-13; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Princesa 1-2 São Raimundo: RSSSF 1996-04-21, ogol 1996-05-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Libermorro 0-3 América-AM: RSSSF 1996-05-08, ogol 1996-05-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — São Raimundo 2-1 Cliper: RSSSF 1996-05-08, ogol 1996-05-12; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Rio Negro-AM 2-1 Sul América: RSSSF 1996-05-19, ogol 1996-05-15; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Rio Negro-AM 0-1 Nacional-AM: RSSSF 1996-06-02, ogol 1996-06-09; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Nacional-AM 1-0 Fast-AM: RSSSF 1996-06-06, ogol 1996-06-13; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Libermorro 0-2 Rio Negro-AM: RSSSF 1996-06-06, ogol 1996-06-15; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Fast-AM 4-0 Libermorro: RSSSF 1996-06-16, ogol 1996-06-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Princesa 2-0 Sul América: RSSSF 1996-06-16, ogol 1996-06-09; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — São Raimundo 3-0 América-AM: RSSSF 1996-06-23, ogol 1996-06-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Cliper 1-0 América-AM: RSSSF 1996-07-07, ogol 1996-07-03; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Nacional-AM 0-0 São Raimundo: RSSSF 1996-07-10, ogol 1996-07-14; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Fast-AM 2-0 América-AM: RSSSF 1996-07-10, ogol 1996-07-18; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Nacional-AM 2-1 Sul América: RSSSF 1996-07-15, ogol 1996-07-20; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Cliper 1-0 Princesa: RSSSF 1996-07-20, ogol 1996-07-14; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Nacional-AM 0-0 Fast-AM: RSSSF 1996-07-20, ogol 1996-07-30; fica a da RSSSF
- jogo só no ogol, incluído em SECOND STAGE: Princesa 2-1 América-AM (1996-07-24)
- Primeira fase: Nacional-AM +2 ponto(s) (tabela da página: 14 pontos com 3 V e 3 E; a página fala em pontos de bônus)
- Primeira fase: Cliper +2 ponto(s) (tabela da página: 8 pontos com 1 V e 3 E; a página fala em pontos de bônus)

### 1997

- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, São Raimundo

### 1998

- Primeira fase: São Raimundo +3 ponto(s) (tabela da página: 15 pontos com 3 V e 3 E; punição ou bônus)

### 1999

- tabela publicada x jogos — Primeira fase / -: São Raimundo tabela [12, 7, 5, 0, 34, 11] jogos [12, 7, 5, 0, 35, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Fast-AM tabela [12, 5, 1, 6, 10, 16] jogos [12, 5, 1, 6, 11, 18] — há jogo do clube sem conferência no ogol
- mando invertido no ogol — RSSSF Nacional-AM 1-4 Rio Negro-AM, ogol Rio Negro-AM 4-1 Nacional-AM (1999-07-04); fica a RSSSF
- mando invertido no ogol — RSSSF Fast-AM 0-1 Nacional-AM, ogol Nacional-AM 1-0 Fast-AM (1999-07-07); fica a RSSSF
- mando invertido no ogol — RSSSF Sul América 0-1 Rio Negro-AM, ogol Rio Negro-AM 1-0 Sul América (1999-07-08); fica a RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Nacional-AM 1-2 América-AM: RSSSF 1999-05-02, ogol 1999-05-06; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Fast-AM 1-0 Cliper: RSSSF 1999-05-09, ogol 1999-05-16; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Fast-AM 2-0 Sul América: RSSSF 1999-05-30, ogol 1999-06-05; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — América-AM 1-4 Cliper: RSSSF 1999-05-30, ogol 1999-06-09; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — São Raimundo 1-1 Nacional-AM: RSSSF 1999-06-03, ogol 1999-06-07; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Cliper 1-1 São Raimundo: RSSSF 1999-06-24, ogol 1999-07-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — São Raimundo 3-1 Rio Negro-AM: RSSSF 1999-07-17, ogol 1999-07-22; fica a da RSSSF
- mando invertido no ogol — RSSSF Nacional-AM 1-1 São Raimundo, ogol São Raimundo 1-1 Nacional-AM (1999-07-12); fica a RSSSF

### 2000

- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Nacional-AM

### 2001

- jogo anulado fica de fora (1): América None-None Sul América — abandonado aos 50' por falta de luz (1-0) e refeito em 09/05 (BRAM1-002)
- Primeira fase: Nacional-AM -3 ponto(s) (tabela da página: 19 pontos com 7 V e 1 E; punição ou bônus)
- Primeira fase: Libermorro +1 ponto(s) (tabela da página: 3 pontos com 0 V e 2 E; punição ou bônus)

### 2002

- tabela publicada x jogos — Primeira fase / -: Cliper tabela [10, 6, 3, 1, 24, 9] jogos [10, 5, 3, 2, 19, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Libermorro tabela [10, 1, 2, 7, 9, 25] jogos [10, 2, 2, 6, 14, 20] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada

### 2003

- tabela publicada x jogos — Fase final / -: Nacional-AM tabela [12, 8, 3, 1, 34, 17] jogos [12, 8, 3, 1, 37, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: São Raimundo tabela [10, 5, 3, 2, 33, 12] jogos [10, 5, 3, 2, 33, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: América-AM tabela [10, 1, 0, 9, 8, 64] jogos [10, 1, 0, 9, 6, 64] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Nacional-AM

### 2004

- tabela publicada x jogos — Primeira fase / -: Sul América tabela [9, 3, 2, 4, 11, 16] jogos [9, 4, 2, 3, 12, 15] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- Segunda fase: Libermorro +3 ponto(s) (tabela da página: 12 pontos com 3 V e 0 E; punição ou bônus)

### 2005

- 1º Turno: Rio Negro-AM +1 ponto(s) (tabela da página: 8 pontos com 2 V e 1 E; punição ou bônus)

### 2006

- tabela publicada x jogos — 1º Turno / -: Cliper tabela [9, 0, 0, 9, 5, 37] jogos [9, 0, 0, 9, 7, 37] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / Grupo 2: Nacional-AM tabela [4, 2, 0, 2, 11, 7] jogos [4, 2, 0, 2, 10, 7] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / Grupo 2: Libermorro tabela [4, 1, 0, 3, 4, 8] jogos [4, 1, 0, 3, 4, 9] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno - Final / -: Nacional-AM tabela [13, 7, 3, 3, 28, 16] jogos [13, 7, 3, 3, 27, 16] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno - Final / -: Libermorro tabela [13, 3, 2, 8, 20, 29] jogos [13, 3, 2, 8, 20, 30] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno - Final / -: Cliper tabela [13, 1, 0, 12, 8, 49] jogos [13, 1, 0, 12, 10, 49] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- campeão pela lista oficial, São Raimundo; o 1º pela soma dos jogos da última fase é Fast-AM (desempate, jogo extra ou pontos tirados fora de campo)

### 2007

- mando invertido no ogol — RSSSF Nacional-AM 4-3 São Raimundo, ogol São Raimundo 3-4 Nacional-AM (2007-05-11); fica a RSSSF
- placar corrigido pelo ogol — Princesa x Rio Negro-AM (2007-05-10): RSSSF 0-1, ogol 1-0; fica o do ogol, que fecha com a tabela publicada
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Nacional-AM

### 2008

- mando invertido no ogol — RSSSF Fast-AM 5-0 Libermorro, ogol Libermorro 0-5 Fast-AM (2008-01-27); fica a RSSSF
- mando invertido no ogol — RSSSF Holanda-AM 3-1 Sul América, ogol Sul América 1-3 Holanda-AM (2008-03-09); fica a RSSSF
- mando invertido no ogol — RSSSF Princesa 1-0 Nacional-AM, ogol Nacional-AM 0-1 Princesa (2008-03-09); fica a RSSSF
- mando invertido no ogol — RSSSF São Raimundo 1-1 Fast-AM, ogol Fast-AM 1-1 São Raimundo (2008-03-09); fica a RSSSF
- placar corrigido pelo ogol — Nacional-AM x Fast-AM (2008-03-16): RSSSF 1-2, ogol 2-1; fica o do ogol, que fecha com a tabela publicada
- data diferente entre RSSSF e ogol (mais de 3 dias) em 1 jogos, com o Futebol Nacional dando a do ogol (ex.: Sul América x Libermorro, ogol 2008-03-13); fica a do ogol
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Rio Negro-AM 1-3 América-AM: RSSSF 2008-03-09, ogol 2008-03-14; fica a da RSSSF
- 2º Turno / Grupo 1: CEPE Iranduba +1 ponto(s) (tabela da página: 5 pontos com 1 V e 1 E; punição ou bônus)

### 2009

- mando invertido no ogol — RSSSF Sul América 0-2 Fast-AM, ogol Fast-AM 2-0 Sul América (2009-03-14); fica a RSSSF
- mando invertido no ogol — RSSSF Rio Negro-AM 1-4 São Raimundo, ogol São Raimundo 4-1 Rio Negro-AM (2009-04-05); fica a RSSSF
- mando invertido no ogol — RSSSF Holanda-AM 1-1 Nacional-AM, ogol Nacional-AM 1-1 Holanda-AM (2009-05-17); fica a RSSSF
- mando invertido no ogol — RSSSF Sul América 1-3 Nacional-AM, ogol Nacional-AM 3-1 Sul América (2009-05-22); fica a RSSSF
- mando invertido no ogol — RSSSF Holanda-AM 0-1 Sul América, ogol Sul América 1-0 Holanda-AM (2009-05-30); fica a RSSSF
- mando invertido no ogol — RSSSF São Raimundo 3-1 Rio Negro-AM, ogol Rio Negro-AM 1-3 São Raimundo (2009-05-13); fica a RSSSF
- jogo só no ogol, incluído em 2. Turno - First Phase / Group 2: Rio Negro-AM 0-2 Fast-AM (2009-05-24)
- jogo só no ogol, incluído em 2. Turno - First Phase / Group 2: CDC da Amazônia 1-2 Princesa (2009-05-24)
- jogo só no ogol, incluído em 2. Turno - First Phase / Group 1: Holanda-AM 1-2 Penarol-AM (2009-05-24)
- jogo só no ogol, incluído em 2. Turno - First Phase / Group 1: Sul América 0-3 América-AM (2009-05-28)
- jogo só no ogol, incluído em 2. Turno - Stage Semifinals:: Fast-AM 1-0 Nacional-AM (2009-06-13)
- jogo só no ogol, incluído em Final: Fast-AM 1-1 América-AM (2009-06-21)
- classificação geral da página: Rio Negro-AM -1 ponto(s) no total (6 pontos com 1 V e 4 E)
- vice pela Wikipédia: Nacional-AM (Futebol Nacional (Nacional) e Wikipédia (Nacional); o 2º da tabela é o Fast-AM)

### 2010

- mando invertido no ogol — RSSSF São Raimundo 0-3 Fast-AM, ogol Fast-AM 3-0 São Raimundo (2010-03-03); fica a RSSSF
- mando invertido no ogol — RSSSF Nacional-AM 2-1 Fast-AM, ogol Fast-AM 1-2 Nacional-AM (2010-03-07); fica a RSSSF
- mando invertido no ogol — RSSSF Nacional-AM 3-1 ASA-AM, ogol ASA-AM 1-3 Nacional-AM (2010-03-14); fica a RSSSF
- mando invertido no ogol — RSSSF Sul América 1-2 Nacional-AM, ogol Nacional-AM 2-1 Sul América (2010-03-18); fica a RSSSF
- mando invertido no ogol — RSSSF América-AM 4-0 ASA-AM, ogol ASA-AM 0-4 América-AM (2010-04-17); fica a RSSSF
- mando invertido no ogol — RSSSF Manaus Compensão 7-0 ASA-AM, ogol ASA-AM 0-7 Manaus Compensão (2010-04-21); fica a RSSSF
- placar corrigido pelo ogol — Princesa x Sul América (2010-03-07): RSSSF 1-3, ogol 1-2; fica o do ogol, que fecha com a tabela publicada
- placar corrigido pelo ogol — Penarol-AM x América-AM (2010-03-17): RSSSF 2-0, ogol 2-1; fica o do ogol, que fecha com a tabela publicada
- jogo só no ogol, incluído em 2. Turno - First Phase / Group 1: Fast-AM 1-1 São Raimundo (2010-04-04)
- 2º Turno / Grupo 2: Manaus Compensão +1 ponto(s) (tabela da página: 6 pontos com 1 V e 2 E; punição ou bônus)
- classificação geral da página: Sul América +1 ponto(s) no total (17 pontos com 5 V e 1 E)
- classificação geral da página: CDC da Amazônia -3 ponto(s) no total (10 pontos com 4 V e 1 E)

### 2011

- sem ocorrências

### 2012

- tabela publicada x jogos — 1º Turno / -: Penarol-AM tabela [9, 6, 3, 0, 14, 6] jogos [10, 6, 4, 0, 15, 7] — a tabela conta 9 jogos e as fontes trazem 10
- tabela publicada x jogos — 1º Turno / -: Princesa tabela [9, 4, 2, 3, 13, 9] jogos [10, 4, 3, 3, 14, 10] — a tabela conta 9 jogos e as fontes trazem 10
- tabela publicada x jogos — 1º Turno / -: Penarol-AM tabela [9, 6, 3, 0, 14, 6] jogos [10, 6, 4, 0, 15, 7] — a tabela conta 9 jogos e as fontes trazem 10
- tabela publicada x jogos — 1º Turno / -: Princesa tabela [9, 4, 2, 3, 13, 9] jogos [10, 4, 3, 3, 14, 10] — a tabela conta 9 jogos e as fontes trazem 10
- mando invertido no ogol — RSSSF Princesa 2-0 Operário-AM, ogol Operário-AM 0-2 Princesa (2012-04-04); fica a RSSSF
- mando invertido no ogol — RSSSF Iranduba 2-1 São Raimundo, ogol São Raimundo 1-2 Iranduba (2012-04-04); fica a RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 2 jogos, com o Futebol Nacional dando a do ogol (ex.: Holanda-AM x Penarol-AM, ogol 2012-04-25); fica a do ogol
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CDC da Amazônia 1-3 Nacional-AM: RSSSF 2012-04-21, ogol 2012-04-25; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Rio Negro-AM 3-1 Operário-AM: RSSSF 2012-04-21, ogol 2012-04-25; fica a da RSSSF
- jogo só no ogol, incluído em 1. Turno - First Phase:: Fast-AM 2-0 São Raimundo (2012-02-04)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Iranduba 1-2 Penarol-AM (2012-02-04)
- jogo só no ogol, incluído em 1. Turno - First Phase:: CDC da Amazônia 0-1 Princesa (2012-02-04)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Holanda-AM 2-0 Rio Negro-AM (2012-02-05)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Operário-AM 0-2 Nacional-AM (2012-02-05)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Princesa 1-2 Penarol-AM (2012-02-08)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Rio Negro-AM 2-1 Iranduba (2012-02-08)
- jogo só no ogol, incluído em 1. Turno - First Phase:: CDC da Amazônia 2-0 Operário-AM (2012-02-08)
- jogo só no ogol, incluído em 1. Turno - First Phase:: São Raimundo 3-2 Holanda-AM (2012-02-08)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Nacional-AM 1-0 Fast-AM (2012-02-09)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Iranduba 0-1 São Raimundo (2012-02-11)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Fast-AM 1-2 CDC da Amazônia (2012-02-11)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Nacional-AM 2-1 Holanda-AM (2012-02-11)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Penarol-AM 2-0 Rio Negro-AM (2012-02-12)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Princesa 4-1 Operário-AM (2012-02-12)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Nacional-AM 1-2 Iranduba (2012-02-14)
- jogo só no ogol, incluído em 1. Turno - First Phase:: São Raimundo 1-1 Rio Negro-AM (2012-02-15)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Operário-AM 2-2 Penarol-AM (2012-02-15)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Holanda-AM 4-1 CDC da Amazônia (2012-02-15)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Fast-AM 2-0 Princesa (2012-02-16)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Rio Negro-AM 0-7 Nacional-AM (2012-02-18)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Penarol-AM 0-0 São Raimundo (2012-02-18)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Fast-AM 6-2 Operário-AM (2012-02-18)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Iranduba 2-0 CDC da Amazônia (2012-02-18)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Princesa 2-0 Holanda-AM (2012-02-18)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Holanda-AM 4-3 Operário-AM (2012-02-22)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Penarol-AM 2-1 Fast-AM (2012-02-22)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Princesa 0-0 Iranduba (2012-02-22)
- jogo só no ogol, incluído em 1. Turno - First Phase:: São Raimundo 0-2 Nacional-AM (2012-02-23)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Nacional-AM 0-0 Penarol-AM (2012-02-25)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Holanda-AM 0-1 Fast-AM (2012-02-25)
- jogo só no ogol, incluído em 1. Turno - First Phase:: CDC da Amazônia 2-1 São Raimundo (2012-02-25)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Operário-AM 1-3 Iranduba (2012-02-25)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Rio Negro-AM 0-2 Princesa (2012-02-25)
- jogo só no ogol, incluído em 1. Turno - First Phase:: Penarol-AM 1-1 Princesa (2012-03-04)
- jogo só no ogol, incluído em 2. Turno - First Phase:: Iranduba 0-0 Operário-AM (2012-03-21)
- jogo só no ogol, incluído em 2. Turno - First Phase:: Fast-AM 2-2 Holanda-AM (2012-03-22)
- jogo só no ogol, incluído em 2. Turno - First Phase:: Operário-AM 0-1 Holanda-AM (2012-03-24)
- jogo só no ogol, incluído em 2. Turno - First Phase:: Nacional-AM 1-1 São Raimundo (2012-03-25)

### 2013

- mando invertido no ogol — RSSSF Nacional-AM 2-0 Rio Negro-AM, ogol Rio Negro-AM 0-2 Nacional-AM (2013-02-16); fica a RSSSF
- mando invertido no ogol — RSSSF Rio Negro-AM 1-3 Sul América, ogol Sul América 3-1 Rio Negro-AM (2013-03-02); fica a RSSSF
- placar diferente no ogol — Tarumã x Sul América (2013-04-13): RSSSF 1-1, ogol 2-1; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 2 jogos, com o Futebol Nacional dando a do ogol (ex.: Iranduba x Fast-AM, ogol 2013-03-04); fica a do ogol

### 2014

- sem ocorrências

### 2015

- mando invertido no ogol — RSSSF Princesa 0-1 Nacional-AM, ogol Nacional-AM 1-0 Princesa (2015-06-13); fica a RSSSF
- mando invertido no ogol — RSSSF Nacional-AM 2-1 Princesa, ogol Princesa 1-2 Nacional-AM (2015-06-20); fica a RSSSF
- "as duas últimas são rebaixad" na página, mas Rio Negro-AM joga a edição seguinte: não marcado
- rebaixados pela regra escrita na página (os últimos da classificação final): Operário-AM

### 2016

- 3 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência

### 2017

- 1 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência

### 2018

- a página da RSSSF só traz a 1ª fase do 1º turno (12 jogos, em todas as cópias do Internet Archive)
- vice pela Wikipédia: Fast-AM (Futebol Nacional (Fast) e Wikipédia (Fast Clube); o 2º da tabela é o Penarol-AM)

### 2019

- 6 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- rebaixados pela regra escrita na página (os últimos da classificação final): Rio Negro-AM, Sul América

### 2020

- tabela publicada x jogos — Segunda fase / Grupo A: Amazonas tabela [3, 1, 1, 1, 2, 5] jogos [3, 1, 0, 2, 2, 5] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Princesa do Solimões
- Princesa do Solimões — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Princesa)
- ano errado na data do ogol — Amazonas 2-1 Nacional-AM: RSSSF 2020-02-15, ogol 2021-02-15; fica a da RSSSF
- ano errado na data do ogol — Fast-AM 3-0 Iranduba: RSSSF 2020-02-17, ogol 2021-02-17; fica a da RSSSF
- ano errado na data do ogol — Penarol-AM 0-0 Nacional-AM: RSSSF 2020-02-19, ogol 2021-02-19; fica a da RSSSF
- ano errado na data do ogol — Manaus FC 1-0 Amazonas: RSSSF 2020-02-21, ogol 2021-02-21; fica a da RSSSF
- ano errado na data do ogol — Iranduba 2-4 São Raimundo: RSSSF 2020-02-21, ogol 2021-02-21; fica a da RSSSF
- ano errado na data do ogol — Penarol-AM 3-0 Amazonas: RSSSF 2020-02-23, ogol 2021-02-23; fica a da RSSSF
- ano errado na data do ogol — Nacional-AM 0-1 Manaus FC: RSSSF 2020-02-23, ogol 2021-02-23; fica a da RSSSF
- ano errado na data do ogol — São Raimundo 1-0 Fast-AM: RSSSF 2020-02-24, ogol 2021-02-24; fica a da RSSSF
- ano errado na data do ogol — Manaus FC 2-0 Penarol-AM: RSSSF 2020-02-25, ogol 2021-02-25; fica a da RSSSF
- ano errado na data do ogol — Manaus FC 2-0 Fast-AM: RSSSF 2020-02-27, ogol 2021-02-27; fica a da RSSSF
- ano errado na data do ogol — São Raimundo 0-1 Penarol-AM: RSSSF 2020-02-27, ogol 2021-02-27; fica a da RSSSF
- ano errado na data do ogol — Manaus FC 1-1 Penarol-AM: RSSSF 2020-03-01, ogol 2021-03-01; fica a da RSSSF
- ano errado na data do ogol — São Raimundo 0-1 Fast-AM: RSSSF 2020-03-01, ogol 2021-03-01; fica a da RSSSF
- só na RSSSF (não achado no ogol): Manaus FC 3-0 São Raimundo (2020-01-21)
- só na RSSSF (não achado no ogol): Fast-AM 1-2 Amazonas (2020-01-22)
- só na RSSSF (não achado no ogol): Princesa 0-1 Penarol-AM (2020-01-22)
- só na RSSSF (não achado no ogol): Nacional-AM 3-2 Iranduba (2020-01-23)
- só na RSSSF (não achado no ogol): Manaus FC 2-0 Fast-AM (2020-01-25)
- só na RSSSF (não achado no ogol): São Raimundo 1-0 Penarol-AM (2020-01-25)
- só na RSSSF (não achado no ogol): Iranduba 0-1 Princesa (2020-01-26)
- só na RSSSF (não achado no ogol): Amazonas 2-2 Nacional-AM (2020-01-26)
- só na RSSSF (não achado no ogol): Fast-AM 1-1 São Raimundo (2020-01-28)
- só na RSSSF (não achado no ogol): Princesa 0-3 Amazonas (2020-01-29)
- só na RSSSF (não achado no ogol): Penarol-AM 2-2 Iranduba (2020-01-29)
- só na RSSSF (não achado no ogol): Nacional-AM 0-0 Manaus FC (2020-01-30)
- só na RSSSF (não achado no ogol): São Raimundo 4-3 Iranduba (2020-02-01)
- só na RSSSF (não achado no ogol): Amazonas 1-0 Penarol-AM (2020-02-01)
- só na RSSSF (não achado no ogol): Fast-AM 2-0 Nacional-AM (2020-02-02)
- só na RSSSF (não achado no ogol): Manaus FC 2-1 Princesa (2020-02-02)
- só na RSSSF (não achado no ogol): Iranduba 0-3 Amazonas (2020-02-04)
- só na RSSSF (não achado no ogol): Nacional-AM 3-3 São Raimundo (2020-02-06)
- só na RSSSF (não achado no ogol): Princesa 1-2 Fast-AM (2020-02-09)
- só na RSSSF (não achado no ogol): Penarol-AM 1-1 Manaus FC (2020-02-09)
- só na RSSSF (não achado no ogol): São Raimundo 0-2 Amazonas (2020-02-09)
- só na RSSSF (não achado no ogol): Manaus FC 1-0 Iranduba (2020-02-15)
- só na RSSSF (não achado no ogol): Fast-AM 2-1 Penarol-AM (2020-02-15)
- só na RSSSF (não achado no ogol): Nacional-AM 5-2 Princesa (2020-02-16)
- só na RSSSF (não achado no ogol): Iranduba 0-2 Fast-AM (2020-02-18)
- só na RSSSF (não achado no ogol): Amazonas 1-1 Manaus FC (2020-02-20)
- só na RSSSF (não achado no ogol): Princesa 2-0 São Raimundo (2020-02-23)
- só na RSSSF (não achado no ogol): Penarol-AM 0-0 Nacional-AM (2020-02-23)
- só na RSSSF (não achado no ogol): Manaus FC 1-1 Fast-AM (2020-02-26)
- só na RSSSF (não achado no ogol): Amazonas 4-2 Nacional-AM (2020-02-27)
- só na RSSSF (não achado no ogol): Amazonas 1-4 Manaus FC (2020-03-01)

### 2021

- jogo só no ogol, incluído em Quartas de final: Itacoatiara FC 0-2 Manaus FC (2021-04-21)
- jogo só no ogol, incluído em Quartas de final: São Raimundo 1-2 Amazonas (2021-04-22)
- jogo só no ogol, incluído em Quartas de final: Penarol-AM 1-2 Princesa (2021-04-22)
- jogo só no ogol, incluído em Quartas de final: Cliper 0-0 Nacional-AM (2021-04-23)
- jogo só no ogol, incluído em Quartas de final: Amazonas 1-3 São Raimundo (2021-04-24)
- jogo só no ogol, incluído em Quartas de final: Nacional-AM 1-1 Cliper (2021-04-25)
- jogo só no ogol, incluído em Quartas de final: Manaus FC 5-1 Itacoatiara FC (2021-04-26)
- jogo só no ogol, incluído em Quartas de final: Princesa 1-1 Penarol-AM (2021-04-27)
- jogo só no ogol, incluído em Semifinal: Nacional-AM 0-3 Manaus FC (2021-05-01)
- jogo só no ogol, incluído em Semifinal: São Raimundo 5-2 Princesa (2021-05-02)
- jogo só no ogol, incluído em Semifinal: Manaus FC 3-1 Nacional-AM (2021-05-08)
- jogo só no ogol, incluído em Semifinal: Princesa 3-2 São Raimundo (2021-05-09)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Manaus FC

### 2022

- sem ocorrências

### 2023

- data diferente entre RSSSF e ogol (mais de 3 dias) em 1 jogos, com o Futebol Nacional dando a do ogol (ex.: Amazonas x Manauara EC, ogol 2023-04-23); fica a do ogol
- Primeira fase: Princesa +2 ponto(s) (tabela da página: 16 pontos com 4 V e 2 E; punição ou bônus)

### 2024

- vencedor da final pelos jogos (Amazonas) diferente do campeão oficial (Manaus FC); fica o oficial

### 2025

- jogo só no ogol, incluído em Primeira fase / Grupo B: Amazonas 4-0 Sete FC-AM (2025-01-25)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Manaus FC 0-1 Nacional-AM (2025-01-25)
- jogo só no ogol, incluído em Primeira fase / Grupo B: São Raimundo 1-0 Parintins FC (2025-01-26)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Princesa 1-1 Manauara EC (2025-01-26)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Sete FC-AM 2-2 São Raimundo (2025-01-29)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Parintins FC 0-2 Amazonas (2025-01-29)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Nacional-AM 1-1 Princesa (2025-01-30)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Manauara EC 1-2 Manaus FC (2025-01-30)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Nacional-AM 3-0 Sete FC-AM (2025-02-01)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Manaus FC 2-2 Amazonas (2025-02-02)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Manauara EC 2-0 Parintins FC (2025-02-02)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Princesa 1-1 São Raimundo (2025-02-02)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Parintins FC 1-0 Nacional-AM (2025-02-08)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Amazonas 1-0 Princesa (2025-02-08)
- jogo só no ogol, incluído em Primeira fase / Grupo B: São Raimundo 1-1 Manaus FC (2025-02-09)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Sete FC-AM 1-3 Manauara EC (2025-02-09)
- jogo só no ogol, incluído em Torneio de rebaixamento: Manauara EC 0-0 Nacional-AM (2025-02-15)
- jogo só no ogol, incluído em Torneio de rebaixamento: Parintins FC 2-1 Princesa (2025-02-16)
- jogo só no ogol, incluído em Semifinal: Manaus FC 2-2 Parintins FC (2025-02-23)
- jogo só no ogol, incluído em Semifinal: Amazonas 0-0 Manauara EC (2025-02-25)
- jogo só no ogol, incluído em Final: Amazonas 2-2 Manaus FC (2025-03-09)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Parintins FC 2-2 Princesa (2025-03-11)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Manauara EC 0-0 São Raimundo (2025-03-12)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Amazonas 0-1 Nacional-AM (2025-03-13)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Manaus FC 2-0 Sete FC-AM (2025-03-14)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Amazonas 0-1 Manauara EC (2025-03-15)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Nacional-AM 4-1 São Raimundo (2025-03-15)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Manaus FC 0-0 Parintins FC (2025-03-16)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Sete FC-AM 3-4 Princesa (2025-03-16)
- jogo só no ogol, incluído em Primeira fase / Grupo B: São Raimundo 0-3 Amazonas (2025-03-19)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Parintins FC 3-0 Sete FC-AM (2025-03-19)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Princesa 0-1 Manaus FC (2025-03-20)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Manauara EC 1-2 Nacional-AM (2025-03-20)
- jogo só no ogol, incluído em Torneio de rebaixamento: Parintins FC 2-1 Amazonas (2025-03-22)
- jogo só no ogol, incluído em Torneio de rebaixamento: Manauara EC 6-0 Princesa (2025-03-23)
- jogo só no ogol, incluído em Semifinal: Nacional-AM 0-0 Parintins FC (2025-03-25)
- jogo só no ogol, incluído em Semifinal: Manaus FC 1-1 Manauara EC (2025-03-27)
- jogo só no ogol, incluído em Final: Nacional-AM 2-0 Manaus FC (2025-03-29)
- jogo só no ogol, incluído em Final: Nacional-AM 1-2 Amazonas (2025-04-02)

### 2026

- 11 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- rebaixados pelo nome escrito no texto da página: São Raimundo

## Identidade dos clubes

- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.
- Nos anos sem jogos no ogol, o clube é casado pelo nome com o das outras temporadas (importar.NOME_CODIGO e NOME_ANO).
- Clube que o ogol não tem entra pela RSSSF, com código "rs-am1-<nome>". Nunca com o nome exato de outro clube.

## O que não deu para coletar

- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).
- **Autores dos gols:** só entram quando a soma bate com o placar.
- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;
  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.
