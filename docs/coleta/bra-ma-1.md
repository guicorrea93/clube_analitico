# Campeonato Maranhense (1ª divisão) — coleta de dados

Gerado por `python coleta/bra-ma-1/importar.py`. Pacote em `data/coleta/bra-ma-1/pacote/`. Mesmo código do Paraibano
(`docs/coleta/bra-pb-1.md`, que veio do Potiguar e do Baiano), com as fontes do Maranhão.

**Temporadas:** 1918 a 2026, 105 edições (escopo aprovado pelo Guilherme em 16/12/2026). Ficam de fora 1929, 1936 e
1939 (não disputados), 1931 (suspenso) e 2027. Edições sem página da RSSSF e sem jogos no ogol nem no Futebol Nacional
entram só com campeão e vice (36).

**Fontes:** RSSSF Brasil (`tablesfq/ma{ano}.htm`, 63 páginas de 1919 a 2026: jogos, fases, datas, autores e tabelas);
ogol (calendário de cada edição e o código de cada clube; jogos de 2000 a 2026); Futebol Nacional (futebolnacional.com.br;
D-60) em 1920, 1933, 1935 e 1967, que não têm página na RSSSF (edicoes.FUTEBOL_NACIONAL), e o resumo da competição
(campeão e vice); Wikipédia em português (artigo "Campeonato Maranhense de Futebol": campeão e vice, segunda fonte).

**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,
fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória
sem gols (decisão D-15). Autores dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db`
ou nos outros pacotes usa o mesmo nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).

| Ano | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|---|
| 1918 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1919 | RSSSF | 5 | 20 (0) | 68 | 0 | 1 / 0 | Luso Brasileiro-MA | RSSSF (classificação geral publicada) |
| 1920 | RSSSF | 6 | 15 (0) | 71 | 0 | 0 / 0 | Football Athletic Club | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1921 | RSSSF | 3 | 6 (0) | 16 | 1 | 1 / 0 | Fênix-MA | RSSSF (classificação geral publicada) |
| 1922 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1923 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1924 | RSSSF | 6 | 15 (0) | 51 | 0 | 2 / 0 | Luso Brasileiro-MA | RSSSF (classificação geral publicada) |
| 1925 | RSSSF | 4 | 12 (0) | 75 | 0 | 2 / 0 | Luso Brasileiro-MA | RSSSF (classificação geral publicada) |
| 1926 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1927 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1928 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1930 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1932 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1933 | RSSSF | 9 | 8 (0) | 59 | 0 | 0 / 0 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1934 | RSSSF | 8 | 7 (0) | 45 | 0 | 0 / 0 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1935 | RSSSF | 9 | 22 (0) | 107 | 10 | 0 / 0 | Tupan | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1937 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1938 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1940 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1941 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1942 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1943 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1944 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1945 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1946 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1947 | RSSSF | 5 | 30 (0) | 111 | 0 | 0 / 0 | Moto Club | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1948 | RSSSF | 4 | 12 (0) | 51 | 0 | 0 / 2 | Moto Club | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1949 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1950 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1951 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1952 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1953 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1954 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1955 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1956 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1957 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1958 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1959 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1960 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1961 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1962 | RSSSF | 6 | 34 (0) | 116 | 0 | 5 / 0 | Sampaio Corrêa | RSSSF (classificação geral publicada) |
| 1963 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1964 | RSSSF | 5 | 20 (0) | 60 | 0 | 2 / 0 | Sampaio Corrêa | RSSSF (classificação geral publicada) |
| 1965 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1966 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1967 | RSSSF | 6 | 32 (0) | 89 | 11 | 0 / 0 | Moto Club | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1968 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1969 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1970 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1971 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1972 | RSSSF | 6 | 35 (0) | 82 | 0 | 4 / 0 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1973 | RSSSF | 6 | 35 (0) | 82 | 0 | 4 / 0 | Ferroviário-MA | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1974 | RSSSF | 6 | 38 (0) | 75 | 0 | 4 / 1 | Moto Club | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1975 | RSSSF | 7 | 42 (0) | 86 | 0 | 4 / 0 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1976 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1977 | RSSSF | 8 | 96 (0) | 176 | 0 | 7 / 4 | Moto Club | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1978 | RSSSF | 8 | 76 (0) | 138 | 0 | 3 / 1 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1979 | RSSSF | 6 | 37 (0) | 108 | 0 | 7 / 2 | Maranhão | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1980 | RSSSF | 10 | 89 (0) | 210 | 4 | 13 / 1 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1981 | RSSSF | 9 | 117 (0) | 257 | 0 | 9 / 4 | Moto Club | RSSSF (classificação geral publicada) |
| 1982 | RSSSF | 10 | 101 (0) | 305 | 0 | 17 / 1 | Moto Club | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1983 | RSSSF | 10 | 102 (0) | 287 | 2 | 11 / 5 | Moto Club | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1984 | RSSSF | 10 | 86 (0) | 219 | 0 | 3 / 4 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1985 | RSSSF | 10 | 81 (0) | 203 | 0 | 16 / 1 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1986 | RSSSF | 10 | 74 (0) | 129 | 0 | 5 / 5 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1987 | RSSSF | 10 | 63 (0) | 158 | 0 | 3 / 4 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1988 | RSSSF | 10 | 77 (0) | 159 | 0 | 3 / 3 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1989 | RSSSF | 10 | 126 (0) | 331 | 2 | 4 / 8 | Moto Club | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1990 | RSSSF | 12 | 128 (0) | 293 | 0 | 4 / 6 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1991 | RSSSF | 11 | 92 (0) | 231 | 0 | 6 / 1 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1992 | RSSSF | 10 | 118 (0) | 303 | 0 | 7 / 4 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1993 | RSSSF | 13 | 167 (0) | 390 | 143 | 4 / 9 | Maranhão | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1994 | RSSSF | 13 | 73 (0) | 186 | 113 | 3 / 4 | Maranhão | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1995 | RSSSF | 8 | 98 (0) | 231 | 0 | 3 / 2 | Maranhão | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1996 | RSSSF | 9 | 114 (0) | 312 | 0 | 3 / 2 | Bacabal | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1997 | RSSSF | 6 | 19 (0) | 42 | 0 | 3 / 0 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1998 | RSSSF | 10 | 116 (0) | 337 | 0 | 1 / 3 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1999 | RSSSF | 12 | 146 (0) | 400 | 0 | 3 / 12 | Maranhão | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2000 | RSSSF + ogol | 12 | 163 (163) | 483 | 0 | 0 / 7 | Moto Club | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2001 | RSSSF + ogol | 12 | 142 (142) | 431 | 9 | 4 / 5 | Moto Club | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2002 | RSSSF + ogol | 12 | 135 (103) | 411 | 206 | 1 / 6 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2003 | RSSSF + ogol | 12 | 117 (104) | 340 | 264 | 5 / 2 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2004 | RSSSF + ogol | 10 | 102 (102) | 237 | 220 | 2 / 3 | Moto Club | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2005 | RSSSF + ogol | 8 | 70 (70) | 193 | 141 | 2 / 2 | Imperatriz | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2006 | RSSSF + ogol | 10 | 105 (105) | 294 | 78 | 3 / 0 | Moto Club | RSSSF (classificação geral publicada) |
| 2007 | RSSSF + ogol | 10 | 104 (104) | 290 | 208 | 3 / 0 | Maranhão | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2008 | RSSSF + ogol | 10 | 105 (105) | 266 | 257 | 2 / 3 | Moto Club | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2009 | RSSSF + ogol | 10 | 66 (66) | 173 | 173 | 1 / 12 | JV Lideral | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2010 | RSSSF + ogol | 9 | 72 (72) | 203 | 171 | 0 / 2 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2011 | ogol | 10 | 73 (73) | 253 | 0 | 0 / 0 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2012 | RSSSF + ogol | 10 | 104 (104) | 298 | 13 | 3 / 3 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2013 | RSSSF + ogol | 9 | 86 (86) | 253 | 82 | 3 / 1 | Maranhão | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2014 | RSSSF + ogol | 10 | 57 (57) | 153 | 153 | 2 / 2 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2015 | RSSSF + ogol | 9 | 42 (42) | 117 | 117 | 0 / 1 | Imperatriz | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2016 | RSSSF + ogol | 8 | 52 (52) | 157 | 41 | 2 / 0 | Moto Club | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2017 | RSSSF + ogol | 8 | 49 (49) | 128 | 124 | 6 / 0 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2018 | RSSSF + ogol | 8 | 34 (34) | 87 | 26 | 1 / 0 | Moto Club | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2019 | RSSSF + ogol | 8 | 34 (34) | 86 | 80 | 4 / 0 | Imperatriz | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2020 | RSSSF + ogol | 8 | 38 (38) | 112 | 104 | 6 / 0 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2021 | RSSSF + ogol | 8 | 38 (38) | 85 | 85 | 2 / 1 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2022 | RSSSF + ogol | 8 | 36 (36) | 94 | 94 | 5 / 0 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2023 | RSSSF + ogol | 8 | 36 (36) | 110 | 93 | 0 / 0 | Maranhão | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2024 | RSSSF + ogol | 8 | 62 (62) | 154 | 148 | 3 / 1 | Sampaio Corrêa | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2025 | ogol | 8 | 62 (62) | 130 | 0 | 0 / 0 | Maranhão | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2026 | RSSSF + ogol | 8 | 36 (36) | 71 | 63 | 5 / 0 | IAPE | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |

## Conferência e correções, ano a ano

### 1918

- sem ocorrências

### 1919

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Anilense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasil
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco da Gama
- Anilense — clube que o ogol não tem; entra só pela RSSSF
- Brasil — clube que o ogol não tem; entra só pela RSSSF
- Vasco da Gama — clube que o ogol não tem; entra só pela RSSSF

### 1920

- jogos do Futebol Nacional (15): a RSSSF Brasil não tem a página; o Futebol Nacional tem 17 jogos com placar
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Brasil 2-1 Internacional (1920-06-13) [Cancelado] [Internacional desistiu]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Vasco da Gama 3-2 Internacional (1920-07-04) [Cancelado] [Internacional desistiu]
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Anilense
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Brasil
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Nacional FC
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): São Cristóvão
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Vasco da Gama
- Anilense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Anilense)
- Brasil — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasil-MA)
- Nacional FC — clube que o ogol não tem; entra só pelo Futebol Nacional
- São Cristóvão — clube que o ogol não tem; entra só pelo Futebol Nacional
- Vasco da Gama — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco da Gama-MA)

### 1921

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco da Gama
- Vasco da Gama — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco da Gama-MA)

### 1922

- sem ocorrências

### 1923

- sem ocorrências

### 1924

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guarany
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Onze do Norte
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): São Cristóvão
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco da Gama
- Guarany — clube que o ogol não tem; entra só pela RSSSF
- Onze do Norte — clube que o ogol não tem; entra só pela RSSSF
- São Cristóvão — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (São Cristóvão-MA)
- Vasco da Gama — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco da Gama-MA)

### 1925

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Diamante Negro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dublin
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Cruz
- Diamante Negro — clube que o ogol não tem; entra só pela RSSSF
- Dublin — clube que o ogol não tem; entra só pela RSSSF
- Santa Cruz — clube que o ogol não tem; entra só pela RSSSF

### 1926

- sem ocorrências

### 1927

- sem ocorrências

### 1928

- sem ocorrências

### 1930

- sem ocorrências

### 1932

- sem ocorrências

### 1933

- jogos do Futebol Nacional (8): a RSSSF Brasil não tem a página; o Futebol Nacional tem 8 jogos (completude de 55%; com o ok do Guilherme)
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): América
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Commercial
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Recife
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Santos Dumont
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Syrio Brasileiro
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): União
- América — clube que o ogol não tem; entra só pelo Futebol Nacional
- Commercial — clube que o ogol não tem; entra só pelo Futebol Nacional
- Recife — clube que o ogol não tem; entra só pelo Futebol Nacional
- Santos Dumont — clube que o ogol não tem; entra só pelo Futebol Nacional
- Syrio Brasileiro — clube que o ogol não tem; entra só pelo Futebol Nacional
- União — clube que o ogol não tem; entra só pelo Futebol Nacional

### 1934

- jogos do Futebol Nacional (30): a página do Futebol Nacional tem 1 dos 7 jogos do Futebol Nacional (D-60)
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): América
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Itararé
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Recife
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Santos Dumont
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Syrio Brasileiro
- América — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (América-MA)
- Itararé — clube que o ogol não tem; entra só pelo Futebol Nacional
- Recife — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Recife)
- Santos Dumont — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santos Dumont-MA)
- Syrio Brasileiro — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Syrio Brasileiro)

### 1935

- jogos do Futebol Nacional (24): a RSSSF Brasil não tem a página; o Futebol Nacional tem 22 jogos com placar
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): América
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Automóvel
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Itararé
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Montevidéu
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Recife
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Syrio Brasileiro
- América — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (América-MA)
- Automóvel — clube que o ogol não tem; entra só pelo Futebol Nacional
- Itararé — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Itararé)
- Montevidéu — clube que o ogol não tem; entra só pelo Futebol Nacional
- Recife — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Recife)
- Syrio Brasileiro — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Syrio Brasileiro)
- campeão pela lista oficial, Tupan; o 1º pela soma dos jogos da última fase é Sampaio Corrêa (desempate, jogo extra ou pontos tirados fora de campo)

### 1937

- sem ocorrências

### 1938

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

- jogos do Futebol Nacional (30): a página do Futebol Nacional tem 26 dos 29 jogos do Futebol Nacional (D-60)
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Santa Izabel
- Santa Izabel — clube que o ogol não tem; entra só pelo Futebol Nacional

### 1948

- tabela publicada x jogos — Fase única / -: Sampaio Corrêa tabela [6, 4, 0, 2, 13, 11] jogos [6, 4, 0, 2, 12, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Maranhão tabela [6, 1, 1, 4, 8, 14] jogos [6, 1, 1, 4, 8, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Sampaio Corrêa tabela [6, 4, 0, 2, 13, 11] jogos [6, 4, 0, 2, 12, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Maranhão tabela [6, 1, 1, 4, 8, 14] jogos [6, 1, 1, 4, 8, 13] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Izabel
- Santa Izabel — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santa Izabel)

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

- sem ocorrências

### 1959

- sem ocorrências

### 1960

- sem ocorrências

### 1961

- sem ocorrências

### 1962

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Graça Aranha
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Graça Aranha — clube que o ogol não tem; entra só pela RSSSF
- Vitória do Mar — clube que o ogol não tem; entra só pela RSSSF

### 1963

- sem ocorrências

### 1964

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ícaro
- Ícaro — clube que o ogol não tem; entra só pela RSSSF

### 1965

- sem ocorrências

### 1966

- sem ocorrências

### 1967

- jogos do Futebol Nacional (32): a RSSSF Brasil não tem a página; o Futebol Nacional tem 33 jogos com placar
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Ferroviário 1-2 Sampaio Corrêa (1967-08-13) [Cancelado] [Nabor, Tutinha]
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Graça Aranha
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Graça Aranha — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Graça Aranha)
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)

### 1968

- sem ocorrências

### 1969

- sem ocorrências

### 1970

- sem ocorrências

### 1971

- sem ocorrências

### 1972

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- 29 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 3 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: São José (São Luís) 2-0 Vitória do Mar

### 1973

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- vencedor da final pelos jogos (Sampaio Corrêa) diferente do campeão oficial (Ferroviário-MA); fica o oficial
- vice pela Wikipédia: Moto Club (Wikipédia e Futebol Nacional (Moto Club); o 2º da tabela é o Sampaio Corrêa)

### 1974

- tabela publicada x jogos — Segunda fase / -: Moto Club tabela [10, 7, 2, 1, 13, 2] jogos [15, 10, 3, 2, 18, 4] — a tabela conta 10 jogos e as fontes trazem 15
- tabela publicada x jogos — Segunda fase / -: Ferroviário-MA tabela [10, 5, 3, 2, 14, 8] jogos [13, 6, 3, 4, 16, 11] — a tabela conta 10 jogos e as fontes trazem 13
- tabela publicada x jogos — Segunda fase / -: Maranhão tabela [10, 5, 3, 2, 10, 4] jogos [15, 7, 3, 5, 13, 9] — a tabela conta 10 jogos e as fontes trazem 15
- tabela publicada x jogos — Segunda fase / -: Sampaio Corrêa tabela [10, 3, 6, 1, 12, 6] jogos [13, 4, 7, 2, 14, 8] — a tabela conta 10 jogos e as fontes trazem 13
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)

### 1975

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- campeão pela lista oficial, Sampaio Corrêa; o 1º pela soma dos jogos da última fase é Moto Club (desempate, jogo extra ou pontos tirados fora de campo)

### 1976

- sem ocorrências

### 1977

- tabela publicada x jogos — 2º Turno / Grupo A: Moto Club tabela [3, 1, 2, 0, 2, 1] jogos [4, 1, 3, 0, 2, 1] — a tabela conta 3 jogos e as fontes trazem 4
- tabela publicada x jogos — 2º Turno / Grupo A: Sampaio Corrêa tabela [3, 1, 2, 0, 1, 0] jogos [4, 1, 3, 0, 1, 0] — a tabela conta 3 jogos e as fontes trazem 4
- tabela publicada x jogos — 4º Turno / -: Moto Club tabela [7, 3, 3, 1, 13, 5] jogos [29, 13, 12, 4, 47, 14] — a tabela conta 7 jogos e as fontes trazem 29
- tabela publicada x jogos — 4º Turno / -: Ferroviário-MA tabela [7, 3, 3, 1, 9, 3] jogos [24, 6, 9, 9, 17, 15] — a tabela conta 7 jogos e as fontes trazem 24
- tabela publicada x jogos — 4º Turno / -: Maranhão tabela [7, 3, 3, 1, 5, 2] jogos [25, 10, 11, 4, 29, 14] — a tabela conta 7 jogos e as fontes trazem 25
- tabela publicada x jogos — 4º Turno / -: Sampaio Corrêa tabela [7, 2, 4, 1, 6, 2] jogos [26, 11, 12, 3, 28, 13] — a tabela conta 7 jogos e as fontes trazem 26
- tabela publicada x jogos — 4º Turno / -: Vitória do Mar tabela [7, 3, 2, 2, 6, 7] jogos [19, 5, 6, 8, 11, 21] — a tabela conta 7 jogos e as fontes trazem 19
- tabela publicada x jogos — 4º Turno / -: Bacabal tabela [6, 1, 3, 2, 4, 6] jogos [24, 11, 7, 6, 26, 21] — a tabela conta 6 jogos e as fontes trazem 24
- tabela publicada x jogos — 4º Turno / -: Tupan tabela [6, 1, 2, 3, 3, 8] jogos [17, 3, 4, 10, 7, 25] — a tabela conta 6 jogos e as fontes trazem 17
- tabela publicada x jogos — 4º Turno / -: São José (São Luís) tabela [7, 0, 2, 5, 2, 15] jogos [24, 2, 5, 17, 11, 53] — a tabela conta 7 jogos e as fontes trazem 24
- tabela publicada x jogos — 4º Turno / -: Moto Club tabela [19, 9, 9, 1, 33, 10] jogos [24, 10, 11, 3, 35, 12] — a tabela conta 19 jogos e as fontes trazem 24
- tabela publicada x jogos — 4º Turno / -: Sampaio Corrêa tabela [19, 8, 10, 1, 25, 11] jogos [21, 9, 11, 1, 26, 11] — a tabela conta 19 jogos e as fontes trazem 21
- tabela publicada x jogos — 4º Turno / -: Maranhão tabela [19, 8, 8, 3, 22, 11] jogos [20, 8, 9, 3, 22, 11] — a tabela conta 19 jogos e as fontes trazem 20
- tabela publicada x jogos — 4º Turno / -: Bacabal tabela [17, 8, 5, 4, 22, 13] jogos [19, 9, 5, 5, 23, 15] — a tabela conta 17 jogos e as fontes trazem 19
- tabela publicada x jogos — 4º Turno / -: Moto Club tabela [5, 3, 1, 1, 12, 2] jogos [29, 13, 12, 4, 47, 14] — a tabela conta 5 jogos e as fontes trazem 29
- tabela publicada x jogos — 4º Turno / -: Bacabal tabela [5, 2, 2, 1, 3, 6] jogos [24, 11, 7, 6, 26, 21] — a tabela conta 5 jogos e as fontes trazem 24
- tabela publicada x jogos — 4º Turno / -: Maranhão tabela [5, 2, 2, 1, 7, 3] jogos [25, 10, 11, 4, 29, 14] — a tabela conta 5 jogos e as fontes trazem 25
- tabela publicada x jogos — 4º Turno / -: Sampaio Corrêa tabela [5, 2, 1, 2, 2, 2] jogos [26, 11, 12, 3, 28, 13] — a tabela conta 5 jogos e as fontes trazem 26
- tabela publicada x jogos — 4º Turno / -: Ferroviário-MA tabela [5, 2, 1, 2, 4, 4] jogos [24, 6, 9, 9, 17, 15] — a tabela conta 5 jogos e as fontes trazem 24
- tabela publicada x jogos — 4º Turno / -: São José (São Luís) tabela [5, 0, 1, 4, 0, 11] jogos [24, 2, 5, 17, 11, 53] — a tabela conta 5 jogos e as fontes trazem 24
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- vice pela Wikipédia: Bacabal (Wikipédia e Futebol Nacional (Bacabal); o 2º da tabela é o Sampaio Corrêa)

### 1978

- tabela publicada x jogos — 3º Turno / -: Maranhão tabela [4, 4, 0, 0, 9, 1] jogos [7, 5, 2, 0, 13, 2] — a tabela conta 4 jogos e as fontes trazem 7
- tabela publicada x jogos — 3º Turno / -: Moto Club tabela [4, 2, 1, 1, 8, 4] jogos [7, 2, 2, 3, 9, 9] — a tabela conta 4 jogos e as fontes trazem 7
- tabela publicada x jogos — 3º Turno / -: Sampaio Corrêa tabela [4, 1, 3, 0, 5, 1] jogos [6, 2, 4, 0, 6, 1] — a tabela conta 4 jogos e as fontes trazem 6
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- Fase final: Sampaio Corrêa +1 ponto(s) (tabela da página: 9 pontos com 2 V e 4 E; punição ou bônus)
- vice pela Wikipédia: Moto Club (Wikipédia, Futebol Nacional e a tabela da fase final da página (Moto Club, 2º pelo saldo); o 2º da tabela calculada é o Maranhão)

### 1979

- tabela publicada x jogos — 2º Turno / -: Moto Club tabela [10, 6, 3, 1, 26, 1] jogos [10, 6, 3, 1, 29, 1] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Tupan tabela [10, 2, 1, 7, 6, 17] jogos [10, 2, 1, 7, 6, 20] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Maranhão tabela [14, 10, 3, 1, 26, 6] jogos [14, 9, 4, 1, 26, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Sampaio Corrêa tabela [14, 9, 3, 2, 32, 8] jogos [14, 9, 4, 1, 32, 8] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- 1º Turno: Moto Club com 6 pontos na tabela (-2), fora da ordem da tabela (erro da página?): sem ajuste
- 3º Turno: Sampaio Corrêa +1 ponto(s) (tabela da página: 6 pontos com 2 V e 1 E; punição ou bônus)
- 3º Turno: Maranhão +1 ponto(s) (tabela da página: 6 pontos com 2 V e 1 E; punição ou bônus)
- classificação geral da página: Sampaio Corrêa +2 ponto(s) no total (23 pontos com 9 V e 3 E); nas fases, +1

### 1980

- tabela publicada x jogos — 3º Turno - Final / -: Sampaio Corrêa tabela [2, 1, 1, 0, 2, 1] jogos [3, 2, 1, 0, 3, 1] — a tabela conta 2 jogos e as fontes trazem 3
- tabela publicada x jogos — 3º Turno - Final / -: Moto Club tabela [2, 0, 1, 1, 1, 2] jogos [3, 0, 1, 2, 1, 3] — a tabela conta 2 jogos e as fontes trazem 3
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ajax
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Expressinho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Ajax — clube que o ogol não tem; entra só pela RSSSF
- Expressinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Expressinho)
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- 2 datas corrigidas (datas_corrigidas.csv; ex.: Imperatriz x Ajax-MA 1980-09-21 -> 1980-09-03, Futebol Nacional (dois jogos do confronto no mesmo dia))

### 1981

- tabela publicada x jogos — 1º Turno / -: Imperatriz tabela [8, 3, 2, 3, 9, 8] jogos [11, 5, 3, 3, 12, 9] — a tabela conta 8 jogos e as fontes trazem 11
- tabela publicada x jogos — 1º Turno / -: Lago Verde tabela [8, 1, 2, 5, 5, 17] jogos [11, 3, 3, 5, 7, 17] — a tabela conta 8 jogos e as fontes trazem 11
- tabela publicada x jogos — 1º Turno / -: Vitória do Mar tabela [8, 0, 3, 5, 6, 18] jogos [11, 1, 3, 7, 10, 20] — a tabela conta 8 jogos e as fontes trazem 11
- tabela publicada x jogos — 1º Turno / -: São José (São Luís) tabela [8, 0, 1, 7, 5, 20] jogos [11, 0, 1, 10, 6, 27] — a tabela conta 8 jogos e as fontes trazem 11
- tabela publicada x jogos — 1º Turno / -: Imperatriz tabela [8, 3, 2, 3, 9, 8] jogos [11, 5, 3, 3, 12, 9] — a tabela conta 8 jogos e as fontes trazem 11
- tabela publicada x jogos — 1º Turno / -: Lago Verde tabela [8, 1, 2, 5, 5, 17] jogos [11, 3, 3, 5, 7, 17] — a tabela conta 8 jogos e as fontes trazem 11
- tabela publicada x jogos — 1º Turno / -: Vitória do Mar tabela [8, 0, 3, 5, 6, 18] jogos [11, 1, 3, 7, 10, 20] — a tabela conta 8 jogos e as fontes trazem 11
- tabela publicada x jogos — 1º Turno / -: São José (São Luís) tabela [8, 0, 1, 7, 5, 20] jogos [11, 0, 1, 10, 6, 27] — a tabela conta 8 jogos e as fontes trazem 11
- tabela publicada x jogos — 1º Turno / -: Imperatriz tabela [3, 2, 1, 0, 3, 1] jogos [11, 5, 3, 3, 12, 9] — a tabela conta 3 jogos e as fontes trazem 11
- tabela publicada x jogos — 1º Turno / -: Lago Verde tabela [3, 2, 1, 0, 2, 0] jogos [11, 3, 3, 5, 7, 17] — a tabela conta 3 jogos e as fontes trazem 11
- tabela publicada x jogos — 1º Turno / -: Vitória do Mar tabela [3, 1, 0, 2, 4, 2] jogos [11, 1, 3, 7, 10, 20] — a tabela conta 3 jogos e as fontes trazem 11
- tabela publicada x jogos — 1º Turno / -: São José (São Luís) tabela [3, 0, 0, 3, 1, 7] jogos [11, 0, 1, 10, 6, 27] — a tabela conta 3 jogos e as fontes trazem 11
- tabela publicada x jogos — 1º Turno / -: Imperatriz tabela [3, 2, 1, 0, 3, 1] jogos [11, 5, 3, 3, 12, 9] — a tabela conta 3 jogos e as fontes trazem 11
- tabela publicada x jogos — 1º Turno / -: Lago Verde tabela [3, 2, 1, 0, 2, 0] jogos [11, 3, 3, 5, 7, 17] — a tabela conta 3 jogos e as fontes trazem 11
- tabela publicada x jogos — 1º Turno / -: Vitória do Mar tabela [3, 1, 0, 2, 4, 2] jogos [11, 1, 3, 7, 10, 20] — a tabela conta 3 jogos e as fontes trazem 11
- tabela publicada x jogos — 1º Turno / -: São José (São Luís) tabela [3, 0, 0, 3, 1, 7] jogos [11, 0, 1, 10, 6, 27] — a tabela conta 3 jogos e as fontes trazem 11
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Expressinho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Expressinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Expressinho)
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- vencedor da final pelos jogos (Sampaio Corrêa) diferente do campeão oficial (Moto Club); fica o oficial
- 1º Turno: Moto Club +2 ponto(s) (tabela da página: 16 pontos com 6 V e 2 E; punição ou bônus)
- 1º Turno: Maranhão +1 ponto(s) (tabela da página: 15 pontos com 6 V e 2 E; punição ou bônus)
- 1º Turno - Segunda fase: Maranhão +1 ponto(s) (tabela da página: 7 pontos com 2 V e 2 E; punição ou bônus)
- 1º Turno - Segunda fase: Moto Club +2 ponto(s) (tabela da página: 7 pontos com 2 V e 1 E; punição ou bônus)
- Fase final: Moto Club +2 ponto(s) (tabela da página: 10 pontos com 3 V e 2 E; punição ou bônus)
- Fase final: Maranhão com 45 pontos na tabela (+1), fora da ordem da tabela (erro da página?): sem ajuste
- classificação geral da página: Moto Club +4 ponto(s) no total (54 pontos com 21 V e 8 E); nas fases, +6

### 1982

- tabela publicada x jogos — Fase final / -: Moto Club tabela [28, 19, 5, 4, 65, 25] jogos [28, 19, 5, 4, 64, 25] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Tupan tabela [24, 10, 3, 11, 37, 39] jogos [24, 10, 3, 11, 36, 39] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Expressinho tabela [18, 7, 5, 6, 34, 26] jogos [18, 7, 5, 6, 33, 26] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Tocantins-MA tabela [20, 6, 4, 10, 20, 24] jogos [20, 6, 4, 10, 20, 21] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Expressinho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Expressinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Expressinho)
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- 2º Turno - Segunda fase: Tocantins-MA +2 ponto(s) (tabela da página: 3 pontos com 0 V e 1 E; punição ou bônus)
- 3º Turno - Final: Moto Club +2 ponto(s) (tabela da página: 7 pontos com 2 V e 1 E; punição ou bônus)
- 3º Turno - Final: Maranhão +1 ponto(s) (tabela da página: 6 pontos com 2 V e 1 E; punição ou bônus)
- vice pela Wikipédia: Sampaio Corrêa (Wikipédia e Futebol Nacional (Sampaio Corrêa); o 2º da tabela é o Maranhão)

### 1983

- tabela publicada x jogos — 1º Turno / Grupo A: Moto Club tabela [8, 5, 2, 1, 11, 3] jogos [7, 4, 2, 1, 8, 3] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — 1º Turno / Grupo A: Maranhão tabela [8, 3, 4, 1, 8, 5] jogos [7, 3, 4, 0, 8, 2] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — 1º Turno / Grupo A: Moto Club tabela [8, 5, 2, 1, 11, 3] jogos [7, 4, 2, 1, 8, 3] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — 1º Turno / Grupo A: Maranhão tabela [8, 3, 4, 1, 8, 5] jogos [7, 3, 4, 0, 8, 2] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno / Grupo A: Imperatriz tabela [4, 1, 1, 2, 4, 8] jogos [4, 1, 0, 3, 4, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / Grupo A: Imperatriz tabela [4, 1, 1, 2, 4, 8] jogos [4, 1, 0, 3, 4, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Moto Club tabela [35, 20, 9, 6, 61, 22] jogos [34, 19, 9, 6, 58, 22] — a tabela conta 35 jogos e as fontes trazem 34
- tabela publicada x jogos — Fase final / -: Maranhão tabela [35, 17, 13, 5, 60, 36] jogos [34, 17, 13, 4, 60, 33] — a tabela conta 35 jogos e as fontes trazem 34
- tabela publicada x jogos — Fase final / -: Expressinho tabela [27, 8, 5, 14, 32, 40] jogos [27, 8, 6, 13, 31, 38] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Imperatriz tabela [17, 4, 5, 8, 16, 27] jogos [17, 4, 5, 8, 14, 26] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: São José (São Luís) tabela [19, 5, 2, 12, 14, 67] jogos [18, 5, 1, 12, 14, 67] — a tabela conta 19 jogos e as fontes trazem 18
- tabela publicada x jogos — Fase final / -: Lago Verde tabela [9, 2, 2, 5, 6, 12] jogos [8, 2, 1, 5, 6, 12] — a tabela conta 9 jogos e as fontes trazem 8
- jogo anulado ou cancelado fica de fora: Moto Club 3-0 Maranhão (1983-07-17) [annulled?]                                             [Obs .: Game canceled by the Sports Court and rescheduled for 12.21.1983]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Expressinho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Expressinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Expressinho)
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)

### 1984

- tabela publicada x jogos — Segunda fase / -: Moto Club tabela [6, 4, 2, 0, 10, 5] jogos [29, 13, 8, 8, 48, 28] — a tabela conta 6 jogos e as fontes trazem 29
- tabela publicada x jogos — Segunda fase / -: Tupan tabela [6, 1, 4, 1, 6, 5] jogos [29, 8, 7, 14, 35, 43] — a tabela conta 6 jogos e as fontes trazem 29
- tabela publicada x jogos — Segunda fase / -: Maranhão tabela [6, 1, 3, 2, 10, 10] jogos [30, 12, 11, 7, 45, 29] — a tabela conta 6 jogos e as fontes trazem 30
- tabela publicada x jogos — Segunda fase / -: Expressinho tabela [6, 0, 3, 3, 8, 14] jogos [15, 3, 5, 7, 15, 23] — a tabela conta 6 jogos e as fontes trazem 15
- tabela publicada x jogos — Segunda fase / -: Sampaio Corrêa tabela [4, 2, 2, 0, 10, 3] jogos [12, 7, 5, 0, 27, 12] — a tabela conta 4 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / -: Maranhão tabela [4, 2, 0, 2, 6, 3] jogos [18, 7, 6, 5, 24, 18] — a tabela conta 4 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / -: Tupan tabela [4, 2, 0, 2, 6, 4] jogos [18, 4, 6, 8, 22, 24] — a tabela conta 4 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / -: Imperatriz tabela [4, 3, 1, 0, 5, 0] jogos [12, 4, 4, 4, 10, 11] — a tabela conta 4 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / -: Moto Club tabela [4, 2, 1, 1, 6, 3] jogos [18, 9, 4, 5, 28, 20] — a tabela conta 4 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / -: Expressinho tabela [4, 1, 1, 2, 3, 4] jogos [10, 1, 4, 5, 11, 18] — a tabela conta 4 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / -: Sampaio Corrêa tabela [8, 5, 3, 0, 17, 9] jogos [24, 14, 9, 1, 50, 21] — a tabela conta 8 jogos e as fontes trazem 24
- tabela publicada x jogos — Segunda fase / -: Maranhão tabela [8, 4, 3, 1, 8, 5] jogos [30, 12, 11, 7, 45, 29] — a tabela conta 8 jogos e as fontes trazem 30
- tabela publicada x jogos — Segunda fase / -: Moto Club tabela [8, 3, 1, 4, 12, 12] jogos [29, 13, 8, 8, 48, 28] — a tabela conta 8 jogos e as fontes trazem 29
- tabela publicada x jogos — Segunda fase / -: Imperatriz tabela [8, 1, 3, 4, 5, 11] jogos [17, 5, 6, 6, 12, 14] — a tabela conta 8 jogos e as fontes trazem 17
- tabela publicada x jogos — Segunda fase / -: Tupan tabela [8, 1, 2, 5, 10, 15] jogos [29, 8, 7, 14, 35, 43] — a tabela conta 8 jogos e as fontes trazem 29
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Expressinho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Expressinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Expressinho)
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- Fase final: Sampaio Corrêa +1 ponto(s) (tabela da página: 11 pontos com 4 V e 2 E; punição ou bônus)
- Fase final: Moto Club +1 ponto(s) (tabela da página: 5 pontos com 1 V e 2 E; punição ou bônus)

### 1985

- tabela publicada x jogos — Fase final / -: Imperatriz tabela [23, 8, 5, 10, 24, 23] jogos [23, 9, 5, 9, 27, 22] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Tocantins-MA tabela [17, 8, 3, 6, 22, 16] jogos [17, 7, 3, 7, 21, 19] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Expressinho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Expressinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Expressinho)
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- Fase final: Sampaio Corrêa com 34 pontos na tabela (+1), fora da ordem da tabela (erro da página?): sem ajuste
- Fase final: Moto Club com 35 pontos na tabela (+1), fora da ordem da tabela (erro da página?): sem ajuste
- Fase final: Imperatriz com 22 pontos na tabela (+1), fora da ordem da tabela (erro da página?): sem ajuste

### 1986

- tabela publicada x jogos — 2º Turno / Grupo B: Maranhão tabela [4, 1, 0, 3, 4, 4] jogos [4, 2, 0, 2, 5, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / Grupo B: Maranhão tabela [4, 1, 0, 3, 4, 4] jogos [4, 2, 0, 2, 5, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Sampaio Corrêa tabela [13, 8, 5, 0, 17, 2] jogos [14, 9, 5, 0, 19, 2] — a tabela conta 13 jogos e as fontes trazem 14
- tabela publicada x jogos — 2º Turno - Final / -: Maranhão tabela [13, 7, 2, 4, 20, 7] jogos [13, 8, 2, 3, 21, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Imperatriz tabela [13, 6, 1, 6, 15, 11] jogos [14, 6, 1, 7, 15, 13] — a tabela conta 13 jogos e as fontes trazem 14
- tabela publicada x jogos — 2º Turno - Final / -: Sampaio Corrêa tabela [6, 4, 2, 0, 9, 2] jogos [7, 5, 2, 0, 11, 2] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno - Final / -: Imperatriz tabela [6, 1, 1, 4, 2, 8] jogos [7, 1, 1, 5, 2, 10] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno - Final / -: Sampaio Corrêa tabela [6, 4, 2, 0, 9, 2] jogos [7, 5, 2, 0, 11, 2] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno - Final / -: Imperatriz tabela [6, 1, 1, 4, 2, 8] jogos [7, 1, 1, 5, 2, 10] — a tabela conta 6 jogos e as fontes trazem 7
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Expressinho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitoria do Mar
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Expressinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Expressinho)
- Vitoria do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- 2º Turno / Grupo A: Tupan +1 ponto(s) (tabela da página: 3 pontos com 1 V e 0 E; punição ou bônus)
- 2º Turno - Final: Sampaio Corrêa +2 ponto(s) (tabela da página: 12 pontos com 4 V e 2 E; a página fala em pontos de bônus)

### 1987

- tabela publicada x jogos — 1º Turno / Chave A: Sampaio Corrêa tabela [4, 3, 1, 0, 7, 1] jogos [4, 3, 1, 0, 7, 2] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Maranhão tabela [5, 4, 1, 0, 14, 2] jogos [8, 5, 1, 2, 19, 5] — a tabela conta 5 jogos e as fontes trazem 8
- tabela publicada x jogos — 2º Turno / -: Moto Club tabela [5, 3, 2, 0, 9, 4] jogos [8, 4, 2, 2, 12, 10] — a tabela conta 5 jogos e as fontes trazem 8
- tabela publicada x jogos — 2º Turno / -: Sampaio Corrêa tabela [5, 2, 1, 2, 7, 3] jogos [8, 4, 2, 2, 9, 3] — a tabela conta 5 jogos e as fontes trazem 8
- tabela publicada x jogos — 2º Turno / -: Imperatriz tabela [5, 2, 1, 2, 5, 5] jogos [8, 3, 2, 3, 8, 9] — a tabela conta 5 jogos e as fontes trazem 8
- tabela publicada x jogos — 2º Turno - Fase final / -: Moto Club tabela [3, 0, 2, 1, 4, 6] jogos [3, 0, 2, 1, 4, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Sampaio Corrêa tabela [3, 2, 1, 0, 2, 0] jogos [22, 12, 7, 3, 25, 9] — a tabela conta 3 jogos e as fontes trazem 22
- tabela publicada x jogos — 2º Turno / -: Maranhão tabela [3, 1, 0, 2, 5, 3] jogos [22, 11, 6, 5, 48, 21] — a tabela conta 3 jogos e as fontes trazem 22
- tabela publicada x jogos — 2º Turno / -: Imperatriz tabela [3, 1, 1, 1, 3, 4] jogos [22, 8, 8, 6, 25, 20] — a tabela conta 3 jogos e as fontes trazem 22
- tabela publicada x jogos — 2º Turno / -: Moto Club tabela [3, 1, 0, 2, 3, 6] jogos [22, 6, 8, 8, 28, 32] — a tabela conta 3 jogos e as fontes trazem 22
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Expressinho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Expressinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Expressinho)
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- campeão pela lista oficial, Sampaio Corrêa; o 1º pela soma dos jogos da última fase é Imperatriz (desempate, jogo extra ou pontos tirados fora de campo)
- vice pela Wikipédia: Imperatriz (Wikipédia e Futebol Nacional (Imperatriz); o 2º da tabela é o Maranhão)

### 1988

- tabela publicada x jogos — 1º Turno / -: Imperatriz tabela [5, 2, 2, 1, 4, 3] jogos [22, 12, 3, 7, 42, 15] — a tabela conta 5 jogos e as fontes trazem 22
- tabela publicada x jogos — 1º Turno / -: Vitória do Mar tabela [5, 2, 1, 2, 3, 2] jogos [13, 3, 6, 4, 7, 8] — a tabela conta 5 jogos e as fontes trazem 13
- tabela publicada x jogos — 1º Turno / -: Sampaio Corrêa tabela [5, 1, 3, 1, 1, 1] jogos [22, 12, 8, 2, 22, 9] — a tabela conta 5 jogos e as fontes trazem 22
- tabela publicada x jogos — 1º Turno / -: Moto Club tabela [5, 1, 3, 1, 4, 5] jogos [22, 9, 7, 6, 29, 18] — a tabela conta 5 jogos e as fontes trazem 22
- tabela publicada x jogos — 1º Turno / -: Americano-MA tabela [5, 1, 3, 1, 4, 4] jogos [18, 4, 6, 8, 11, 17] — a tabela conta 5 jogos e as fontes trazem 18
- tabela publicada x jogos — 1º Turno / -: Maranhão tabela [5, 1, 2, 2, 3, 4] jogos [22, 10, 4, 8, 29, 20] — a tabela conta 5 jogos e as fontes trazem 22
- tabela publicada x jogos — 2º Turno / Grupo B: Tocantins-MA tabela [4, 1, 0, 3, 10, 12] jogos [3, 0, 0, 3, 1, 4] — a tabela conta 4 jogos e as fontes trazem 3
- tabela publicada x jogos — 2º Turno / Grupo B: Expressinho tabela [4, 0, 1, 3, 8, 15] jogos [3, 0, 1, 2, 0, 6] — a tabela conta 4 jogos e as fontes trazem 3
- tabela publicada x jogos — 2º Turno / -: Maranhão tabela [5, 5, 0, 0, 10, 0] jogos [22, 10, 4, 8, 29, 20] — a tabela conta 5 jogos e as fontes trazem 22
- tabela publicada x jogos — 2º Turno / -: Sampaio Corrêa tabela [5, 4, 0, 1, 6, 2] jogos [22, 12, 8, 2, 22, 9] — a tabela conta 5 jogos e as fontes trazem 22
- tabela publicada x jogos — 2º Turno / -: Moto Club tabela [5, 2, 0, 3, 9, 6] jogos [22, 9, 7, 6, 29, 18] — a tabela conta 5 jogos e as fontes trazem 22
- tabela publicada x jogos — 2º Turno / -: Imperatriz tabela [5, 2, 0, 3, 6, 6] jogos [22, 12, 3, 7, 42, 15] — a tabela conta 5 jogos e as fontes trazem 22
- tabela publicada x jogos — 2º Turno / -: Tupan tabela [5, 2, 0, 3, 3, 12] jogos [13, 4, 2, 7, 8, 25] — a tabela conta 5 jogos e as fontes trazem 13
- tabela publicada x jogos — 2º Turno / -: Americano-MA tabela [5, 0, 0, 5, 0, 8] jogos [18, 4, 6, 8, 11, 17] — a tabela conta 5 jogos e as fontes trazem 18
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Expressinho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Expressinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Expressinho)
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- 1º Turno / Grupo B: Tocantins-MA -10 ponto(s) (tabela da página: -8 pontos com 0 V e 2 E; punição ou bônus)
- vice pela Wikipédia: Moto Club (Wikipédia e Futebol Nacional (Moto Club); o 2º da tabela é o Imperatriz)

### 1989

- tabela publicada x jogos — 1º Turno - Segunda fase / -: Sampaio Corrêa tabela [6, 2, 4, 0, 6, 3] jogos [6, 1, 5, 0, 6, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Moto Club tabela [6, 1, 2, 3, 4, 5] jogos [6, 1, 3, 2, 5, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Sampaio Corrêa tabela [6, 2, 4, 0, 6, 3] jogos [6, 1, 5, 0, 6, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Moto Club tabela [6, 1, 2, 3, 4, 5] jogos [6, 1, 3, 2, 5, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Maranhão tabela [6, 5, 1, 0, 9, 3] jogos [6, 5, 0, 1, 9, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Moto Club tabela [6, 3, 2, 1, 8, 5] jogos [6, 4, 1, 1, 8, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Sampaio Corrêa tabela [6, 1, 1, 4, 5, 8] jogos [6, 1, 1, 4, 6, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Expressinho tabela [6, 1, 0, 5, 1, 7] jogos [6, 1, 0, 5, 1, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Maranhão tabela [6, 5, 1, 0, 9, 3] jogos [6, 5, 0, 1, 9, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Moto Club tabela [6, 3, 2, 1, 8, 5] jogos [6, 4, 1, 1, 8, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Sampaio Corrêa tabela [6, 1, 1, 4, 5, 8] jogos [6, 1, 1, 4, 6, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Expressinho tabela [6, 1, 0, 5, 1, 7] jogos [6, 1, 0, 5, 1, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Maranhão tabela [30, 19, 8, 3, 54, 18] jogos [30, 19, 7, 4, 54, 18] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Sampaio Corrêa tabela [30, 18, 7, 5, 58, 19] jogos [30, 17, 8, 5, 59, 20] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Moto Club tabela [30, 17, 8, 5, 59, 19] jogos [30, 18, 8, 4, 60, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Vitória do Mar tabela [18, 5, 3, 10, 15, 36] jogos [18, 5, 3, 10, 15, 35] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Moto Club tabela [6, 4, 1, 1, 9, 3] jogos [6, 4, 1, 1, 10, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Sampaio Corrêa tabela [6, 2, 1, 3, 6, 8] jogos [6, 2, 1, 3, 6, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Moto Club tabela [6, 4, 1, 1, 9, 3] jogos [6, 4, 1, 1, 10, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Sampaio Corrêa tabela [6, 2, 1, 3, 6, 8] jogos [6, 2, 1, 3, 6, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Caxiense tabela [30, 10, 5, 15, 34, 43] jogos [30, 10, 5, 15, 33, 43] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Vitória do Mar tabela [18, 5, 3, 10, 15, 36] jogos [18, 5, 3, 10, 15, 35] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Expressinho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Expressinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Expressinho)
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- campeão pela lista oficial, Moto Club; o 1º pela soma dos jogos da última fase é ? (desempate, jogo extra ou pontos tirados fora de campo)
- 2º Turno - Segunda fase: Expressinho com 1 pontos na tabela (-1), mas a linha não fecha com os jogos lidos: sem ajuste
- 2º Turno - Final: Maranhão +2 ponto(s) (tabela da página: 8 pontos com 1 V e 4 E; punição ou bônus)
- classificação geral da página: Maranhão +1 ponto(s) no total (52 pontos com 20 V e 11 E); nas fases, +2
- classificação geral da página: Sampaio Corrêa +1 ponto(s) no total (48 pontos com 19 V e 9 E)
- classificação geral da página: Caxiense +1 ponto(s) no total (26 pontos com 10 V e 5 E)

### 1990

- tabela publicada x jogos — 1º Turno / -: Imperatriz tabela [11, 6, 3, 2, 18, 4] jogos [11, 5, 3, 3, 18, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Bacabal tabela [11, 5, 5, 1, 13, 5] jogos [11, 6, 5, 0, 16, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Caxiense tabela [11, 4, 5, 2, 14, 9] jogos [11, 4, 5, 2, 13, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Imperatriz tabela [11, 6, 3, 2, 18, 4] jogos [11, 5, 3, 3, 18, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Bacabal tabela [11, 5, 5, 1, 13, 5] jogos [11, 6, 5, 0, 16, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Caxiense tabela [11, 4, 5, 2, 14, 9] jogos [11, 4, 5, 2, 13, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Moto Club tabela [16, 12, 4, 0, 37, 6] jogos [18, 12, 5, 1, 37, 7] — a tabela conta 16 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno - Final / -: Sampaio Corrêa tabela [16, 10, 6, 0, 32, 5] jogos [18, 11, 7, 0, 33, 5] — a tabela conta 16 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno - Final / -: Imperatriz tabela [16, 7, 6, 3, 20, 7] jogos [16, 6, 6, 4, 20, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Bacabal tabela [16, 7, 6, 3, 22, 11] jogos [16, 8, 6, 2, 25, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Caxiense tabela [16, 6, 7, 3, 24, 14] jogos [16, 6, 7, 3, 23, 14] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Sampaio Corrêa tabela [10, 9, 1, 0, 18, 2] jogos [12, 10, 2, 0, 19, 2] — a tabela conta 10 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno - Final / -: Moto Club tabela [10, 5, 3, 2, 12, 8] jogos [12, 5, 4, 3, 12, 9] — a tabela conta 10 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno - Final / -: Bacabal tabela [10, 2, 4, 4, 10, 12] jogos [10, 3, 3, 4, 10, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Maranhão tabela [10, 2, 4, 4, 11, 15] jogos [10, 2, 3, 5, 11, 16] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Imperatriz tabela [10, 2, 2, 6, 6, 13] jogos [10, 3, 1, 6, 7, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Sampaio Corrêa tabela [10, 9, 1, 0, 18, 2] jogos [12, 10, 2, 0, 19, 2] — a tabela conta 10 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno - Final / -: Moto Club tabela [10, 5, 3, 2, 12, 8] jogos [12, 5, 4, 3, 12, 9] — a tabela conta 10 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno - Final / -: Bacabal tabela [10, 2, 4, 4, 10, 12] jogos [10, 3, 3, 4, 10, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Maranhão tabela [10, 2, 4, 4, 11, 15] jogos [10, 2, 3, 5, 11, 16] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Imperatriz tabela [10, 2, 2, 6, 6, 13] jogos [10, 3, 1, 6, 7, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Moto Club tabela [27, 16, 8, 3, 49, 15] jogos [28, 17, 8, 3, 49, 15] — a tabela conta 27 jogos e as fontes trazem 28
- tabela publicada x jogos — Fase final / -: Imperatriz tabela [25, 9, 7, 9, 27, 23] jogos [26, 9, 7, 10, 27, 23] — a tabela conta 25 jogos e as fontes trazem 26
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Expressinho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Expressinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Expressinho)
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- classificação geral da página: Sampaio Corrêa +2 ponto(s) no total (50 pontos com 20 V e 8 E)

### 1991

- tabela publicada x jogos — 1º Turno / Grupo of the Interior: Lago Verde tabela [4, 1, 1, 2, 2, 7] jogos [4, 0, 1, 3, 2, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / Grupo of the Interior: Americano-MA tabela [4, 0, 3, 1, 4, 3] jogos [4, 1, 3, 0, 4, 3] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Expressinho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Expressinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Expressinho)
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- campeão pela lista oficial, Sampaio Corrêa; o 1º pela soma dos jogos da última fase é Moto Club (desempate, jogo extra ou pontos tirados fora de campo)
- 2º Turno - Final: Sampaio Corrêa +1 ponto(s) (tabela da página: 6 pontos com 2 V e 1 E; punição ou bônus)
- 2º Turno - Final: Bacabal +1 ponto(s) (tabela da página: 2 pontos com 0 V e 1 E; punição ou bônus)

### 1992

- tabela publicada x jogos — 1º Turno / Grupo A: Moto Club tabela [9, 9, 0, 0, 35, 6] jogos [8, 8, 0, 0, 33, 6] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — 1º Turno / Grupo B: Expressinho tabela [6, 0, 1, 5, 2, 14] jogos [5, 0, 1, 4, 2, 12] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / Grupo of the Capital: Moto Club tabela [5, 3, 2, 0, 12, 3] jogos [3, 2, 1, 0, 8, 0] — a tabela conta 5 jogos e as fontes trazem 3
- tabela publicada x jogos — 2º Turno / Grupo of the Capital: Sampaio Corrêa tabela [5, 2, 2, 1, 12, 7] jogos [4, 2, 2, 0, 11, 5] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — 2º Turno / Grupo of the Capital: Maranhão tabela [5, 2, 2, 1, 9, 4] jogos [5, 1, 3, 1, 5, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / Grupo of the "Interior": Pinheiro-MA tabela [5, 4, 1, 0, 11, 4] jogos [5, 4, 0, 1, 11, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / Grupo of the "Interior": Bacabal tabela [5, 1, 1, 3, 4, 8] jogos [7, 2, 2, 3, 10, 13] — a tabela conta 5 jogos e as fontes trazem 7
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Coelho Neto
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Expressinho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Coelho Neto — clube que o ogol não tem; entra só pela RSSSF
- Expressinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Expressinho)
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- campeão pela lista oficial, Sampaio Corrêa; o 1º pela soma dos jogos da última fase é Maranhão (desempate, jogo extra ou pontos tirados fora de campo)
- 1º Turno - Fase final: Sampaio Corrêa -1 ponto(s) (tabela da página: 1 pontos com 0 V e 2 E; punição ou bônus)
- 3º Turno: Maranhão +1 ponto(s) (tabela da página: 6 pontos com 2 V e 1 E; punição ou bônus)
- 3º Turno: Pinheiro-MA +1 ponto(s) (tabela da página: 3 pontos com 0 V e 2 E; punição ou bônus)
- classificação geral da página: Pinheiro-MA -6 ponto(s) no total (3 pontos com 4 V e 1 E); nas fases, +1
- vice pela Wikipédia: Maranhão (Wikipédia e Futebol Nacional (Maranhão); o 2º da tabela é o Moto Club)

### 1993

- tabela publicada x jogos — 1º Turno - Segunda fase / -: Moto Club tabela [8, 2, 5, 1, 11, 9] jogos [7, 2, 4, 1, 9, 7] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — 1º Turno / -: Moto Club tabela [2, 2, 0, 0, 6, 2] jogos [42, 18, 14, 10, 57, 35] — a tabela conta 2 jogos e as fontes trazem 42
- tabela publicada x jogos — 2º Turno / -: Vitória do Mar tabela [6, 1, 0, 5, 4, 22] jogos [11, 3, 1, 7, 8, 32] — a tabela conta 6 jogos e as fontes trazem 11
- tabela publicada x jogos — 2º Turno / -: Lago Verde tabela [6, 0, 2, 4, 2, 11] jogos [11, 0, 2, 9, 3, 26] — a tabela conta 6 jogos e as fontes trazem 11
- tabela publicada x jogos — 2º Turno / Grupo B: Duque de Caxias-MA tabela [10, 1, 1, 8, 3, 19] jogos [10, 1, 1, 8, 2, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Fase final / -: Moto Club tabela [10, 4, 3, 3, 10, 9] jogos [10, 4, 3, 3, 9, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Moto Club tabela [18, 6, 8, 4, 21, 18] jogos [42, 18, 14, 10, 57, 35] — a tabela conta 18 jogos e as fontes trazem 42
- tabela publicada x jogos — 3º Turno / -: Sampaio Corrêa tabela [18, 5, 9, 4, 16, 12] jogos [36, 15, 14, 7, 52, 22] — a tabela conta 18 jogos e as fontes trazem 36
- tabela publicada x jogos — 3º Turno / -: Moto Club tabela [6, 2, 3, 1, 5, 4] jogos [42, 18, 14, 10, 57, 35] — a tabela conta 6 jogos e as fontes trazem 42
- tabela publicada x jogos — won 1 bonus point (Second Stage champions) / -: Moto Club tabela [4, 2, 0, 2, 6, 5] jogos [42, 18, 14, 10, 57, 35] — a tabela conta 4 jogos e as fontes trazem 42
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Expressinho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Expressinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Expressinho)
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)

### 1994

- tabela publicada x jogos — 1º Turno / Grupo A: Sampaio Corrêa tabela [6, 3, 2, 1, 12, 2] jogos [6, 3, 2, 1, 13, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / Grupo A: Maranhão tabela [6, 2, 1, 3, 5, 4] jogos [6, 2, 1, 3, 5, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Moto Club tabela [7, 5, 1, 1, 13, 7] jogos [7, 5, 1, 1, 12, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Imperatriz tabela [7, 2, 4, 1, 9, 6] jogos [7, 2, 4, 1, 9, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Tupan tabela [7, 0, 2, 5, 5, 15] jogos [7, 0, 2, 5, 5, 16] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Maranhão tabela [4, 1, 1, 2, 6, 4] jogos [5, 2, 1, 2, 6, 4] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno - Final / -: Moto Club tabela [17, 12, 3, 2, 35, 13] jogos [17, 12, 3, 2, 34, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Sampaio Corrêa tabela [20, 9, 6, 5, 32, 15] jogos [20, 9, 6, 5, 33, 20] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Maranhão tabela [20, 9, 5, 6, 29, 14] jogos [21, 10, 5, 6, 29, 17] — a tabela conta 20 jogos e as fontes trazem 21
- tabela publicada x jogos — 2º Turno - Final / -: Caxiense tabela [15, 5, 5, 5, 17, 21] jogos [15, 4, 6, 5, 18, 22] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Imperatriz tabela [11, 4, 4, 3, 12, 10] jogos [12, 4, 4, 4, 12, 11] — a tabela conta 11 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno - Final / -: Tupan tabela [11, 3, 3, 5, 12, 17] jogos [11, 3, 3, 5, 12, 18] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Porto Franco tabela [8, 0, 4, 4, 6, 15] jogos [9, 2, 5, 2, 15, 12] — a tabela conta 8 jogos e as fontes trazem 9
- tabela publicada x jogos — 2º Turno - Final / -: Vitória do Mar tabela [4, 0, 0, 4, 4, 9] jogos [5, 0, 0, 5, 4, 17] — a tabela conta 4 jogos e as fontes trazem 5
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Expressinho
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Porto Franco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vitória do Mar
- Expressinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Expressinho)
- Porto Franco — clube que o ogol não tem; entra só pela RSSSF
- Vitória do Mar — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vitória do Mar)
- vice pela Wikipédia: Sampaio Corrêa (Wikipédia e Futebol Nacional (Sampaio Corrêa); o 2º da tabela é o Moto Club)

### 1995

- tabela publicada x jogos — 2º Turno - Fase final / -: Sampaio Corrêa tabela [3, 1, 2, 0, 5, 3] jogos [27, 10, 8, 9, 30, 28] — a tabela conta 3 jogos e as fontes trazem 27
- tabela publicada x jogos — 2º Turno - Fase final / -: Maranhão tabela [3, 1, 1, 1, 2, 3] jogos [29, 13, 9, 7, 52, 24] — a tabela conta 3 jogos e as fontes trazem 29
- tabela publicada x jogos — 2º Turno - Fase final / -: Bacabal tabela [3, 0, 3, 0, 1, 1] jogos [29, 15, 8, 6, 51, 27] — a tabela conta 3 jogos e as fontes trazem 29
- tabela publicada x jogos — 2º Turno - Fase final / -: Coroatá tabela [3, 0, 2, 1, 3, 4] jogos [29, 16, 9, 4, 44, 21] — a tabela conta 3 jogos e as fontes trazem 29
- tabela publicada x jogos — 2º Turno - Fase final / -: Maranhão tabela [6, 3, 2, 1, 7, 5] jogos [29, 13, 9, 7, 52, 24] — a tabela conta 6 jogos e as fontes trazem 29
- tabela publicada x jogos — 2º Turno - Fase final / -: Coroatá tabela [6, 2, 3, 1, 6, 6] jogos [29, 16, 9, 4, 44, 21] — a tabela conta 6 jogos e as fontes trazem 29
- tabela publicada x jogos — 2º Turno - Fase final / -: Bacabal tabela [6, 2, 2, 2, 10, 9] jogos [29, 15, 8, 6, 51, 27] — a tabela conta 6 jogos e as fontes trazem 29
- tabela publicada x jogos — 2º Turno - Fase final / -: Sampaio Corrêa tabela [6, 0, 3, 3, 3, 6] jogos [27, 10, 8, 9, 30, 28] — a tabela conta 6 jogos e as fontes trazem 27
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Expressinho
- Expressinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Expressinho)
- 1º Turno: Sampaio Corrêa -3 ponto(s) (tabela da página: 17 pontos com 6 V e 2 E; punição ou bônus)
- 2º Turno - Fase final: Coroatá +1 ponto(s) (tabela da página: 10 pontos com 2 V e 3 E; a página fala em pontos de bônus)

### 1996

- tabela publicada x jogos — 2º Turno - Fase final / -: Caxiense tabela [6, 3, 1, 2, 5, 4] jogos [10, 3, 2, 5, 9, 16] — a tabela conta 6 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno - Fase final / -: Sampaio Corrêa tabela [6, 3, 0, 3, 10, 9] jogos [10, 5, 1, 4, 19, 11] — a tabela conta 6 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno / -: Sampaio Corrêa tabela [4, 2, 1, 1, 9, 2] jogos [10, 5, 1, 4, 19, 11] — a tabela conta 4 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno / -: Caxiense tabela [4, 0, 1, 3, 4, 12] jogos [10, 3, 2, 5, 9, 16] — a tabela conta 4 jogos e as fontes trazem 10
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Codó
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Expressinho
- Codó — clube que o ogol não tem; entra só pela RSSSF
- Expressinho — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Expressinho)
- campeão pela lista oficial, Bacabal; o 1º pela soma dos jogos da última fase é Sampaio Corrêa (desempate, jogo extra ou pontos tirados fora de campo)
- 1º Turno: Americano-MA -5 ponto(s) (tabela da página: 18 pontos com 7 V e 2 E; punição ou bônus)

### 1997

- sem ocorrências

### 1998

- tabela publicada x jogos — Fase final / -: Sampaio Corrêa tabela [6, 3, 2, 1, 11, 5] jogos [12, 6, 4, 2, 19, 10] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase final / -: Viana tabela [6, 2, 2, 2, 5, 6] jogos [12, 3, 3, 6, 7, 15] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / -: Sampaio Corrêa tabela [9, 6, 2, 1, 26, 9] jogos [8, 5, 2, 1, 25, 9] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — Segunda fase / -: Pindaré tabela [9, 4, 1, 4, 13, 11] jogos [8, 4, 1, 3, 13, 10] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Sampaio Corrêa tabela [6, 3, 2, 1, 8, 5] jogos [12, 6, 4, 2, 19, 10] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase final / -: Viana tabela [6, 1, 1, 4, 2, 9] jogos [12, 3, 3, 6, 7, 15] — a tabela conta 6 jogos e as fontes trazem 12
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pindare
- Pindare — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pindaré)
- 1 datas corrigidas (datas_corrigidas.csv; ex.: Sampaio Corrêa x Maranhão 1998-08-25 -> 1998-08-27, Futebol Nacional (dois jogos do confronto no mesmo dia); 3º jogo da final)
- 113 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 1 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Ferroviário-MA None-None Imperatriz
- Fase final: Sampaio Corrêa +1 ponto(s) (tabela da página: 12 pontos com 3 V e 2 E; a página fala em pontos de bônus)
- Fase final: Bacabal +2 ponto(s) (tabela da página: 9 pontos com 2 V e 1 E; punição ou bônus)
- Fase final: Sampaio Corrêa +1 ponto(s) (tabela da página: 12 pontos com 3 V e 2 E; a página fala em pontos de bônus)
- Fase final: Moto Club +2 ponto(s) (tabela da página: 8 pontos com 2 V e 0 E; punição ou bônus)

### 1999

- tabela publicada x jogos — Primeira fase / Grupo C: Maranhão tabela [4, 3, 1, 0, 7, 5] jogos [4, 2, 1, 1, 7, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo C: Bacabal tabela [4, 2, 1, 1, 10, 3] jogos [4, 3, 1, 0, 10, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / Grupo E: Maranhão tabela [3, 2, 1, 0, 3, 1] jogos [6, 3, 1, 2, 7, 9] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / Grupo E: Sampaio Corrêa tabela [3, 2, 0, 1, 6, 4] jogos [6, 4, 0, 2, 13, 7] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / Grupo E: Moto Club tabela [3, 1, 1, 1, 7, 5] jogos [6, 3, 2, 1, 12, 7] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / Grupo E: Viana tabela [3, 0, 0, 3, 1, 7] jogos [6, 0, 1, 5, 4, 13] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / Grupo E: Moto Club tabela [3, 2, 1, 0, 5, 2] jogos [6, 3, 2, 1, 12, 7] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / Grupo E: Sampaio Corrêa tabela [3, 2, 0, 1, 7, 3] jogos [6, 4, 0, 2, 13, 7] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / Grupo E: Maranhão tabela [3, 1, 0, 2, 4, 8] jogos [6, 3, 1, 2, 7, 9] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / Grupo E: Viana tabela [3, 0, 1, 2, 3, 6] jogos [6, 0, 1, 5, 4, 13] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Repescagem / Grupo F: Americano-MA tabela [3, 2, 1, 0, 8, 3] jogos [9, 3, 3, 3, 13, 10] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Repescagem / Grupo F: Bacabal tabela [3, 1, 2, 0, 4, 2] jogos [6, 3, 2, 1, 10, 4] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Repescagem / Grupo F: Caxiense tabela [3, 1, 1, 1, 5, 5] jogos [6, 1, 2, 3, 6, 11] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Repescagem / Grupo F: Lago Verde tabela [3, 0, 0, 3, 2, 9] jogos [9, 3, 3, 3, 10, 14] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Repescagem / Grupo G: Pindaré tabela [3, 2, 1, 0, 5, 1] jogos [9, 5, 3, 1, 12, 5] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Repescagem / Grupo G: Imperatriz tabela [3, 1, 1, 1, 4, 3] jogos [6, 2, 2, 2, 7, 7] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Repescagem / Grupo G: Ferroviário-MA tabela [3, 1, 0, 2, 4, 5] jogos [9, 3, 2, 4, 14, 11] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Repescagem / Grupo G: Açailândia tabela [3, 1, 0, 2, 3, 7] jogos [6, 1, 1, 4, 4, 14] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Repescagem / Grupo F: Lago Verde tabela [3, 2, 1, 0, 4, 2] jogos [9, 3, 3, 3, 10, 14] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Repescagem / Grupo F: Bacabal tabela [3, 2, 0, 1, 6, 2] jogos [6, 3, 2, 1, 10, 4] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Repescagem / Grupo F: Americano-MA tabela [3, 1, 0, 2, 2, 3] jogos [9, 3, 3, 3, 13, 10] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Repescagem / Grupo F: Caxiense tabela [3, 0, 1, 2, 1, 6] jogos [6, 1, 2, 3, 6, 11] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Repescagem / Grupo G: Ferroviário-MA tabela [3, 2, 1, 0, 10, 3] jogos [9, 3, 2, 4, 14, 11] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Repescagem / Grupo G: Pindaré tabela [3, 1, 1, 1, 4, 4] jogos [9, 5, 3, 1, 12, 5] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Repescagem / Grupo G: Imperatriz tabela [3, 1, 1, 1, 3, 4] jogos [6, 2, 2, 2, 7, 7] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Repescagem / Grupo G: Açailândia tabela [3, 0, 1, 2, 1, 7] jogos [6, 1, 1, 4, 4, 14] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / Grupo A: Sampaio Corrêa tabela [5, 4, 1, 0, 8, 3] jogos [13, 7, 4, 2, 23, 10] — a tabela conta 5 jogos e as fontes trazem 13
- tabela publicada x jogos — Segunda fase / Grupo A: Moto Club tabela [5, 2, 2, 1, 8, 6] jogos [10, 4, 5, 1, 17, 12] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo A: Americano-MA tabela [5, 2, 2, 1, 6, 6] jogos [10, 3, 2, 5, 8, 14] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo A: Maranhão tabela [5, 1, 2, 2, 4, 5] jogos [13, 4, 5, 4, 13, 14] — a tabela conta 5 jogos e as fontes trazem 13
- tabela publicada x jogos — Segunda fase / Grupo A: Viana tabela [5, 1, 1, 3, 3, 4] jogos [10, 4, 2, 4, 8, 9] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo A: Pindaré tabela [5, 0, 2, 3, 4, 9] jogos [10, 1, 2, 7, 10, 20] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo B: Bacabal tabela [5, 4, 0, 1, 11, 7] jogos [10, 8, 1, 1, 22, 11] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo B: Caxiense tabela [5, 3, 1, 1, 11, 3] jogos [10, 6, 2, 2, 21, 9] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo B: Imperatriz tabela [5, 3, 0, 2, 9, 5] jogos [10, 3, 1, 6, 12, 16] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo B: Ferroviário-MA tabela [5, 1, 2, 2, 6, 13] jogos [10, 2, 4, 4, 11, 19] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo B: Açailândia tabela [5, 1, 1, 3, 4, 9] jogos [10, 2, 2, 6, 10, 17] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo B: Lago Verde tabela [5, 0, 2, 3, 5, 9] jogos [10, 2, 4, 4, 10, 14] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo A: Maranhão tabela [5, 3, 1, 1, 8, 5] jogos [13, 4, 5, 4, 13, 14] — a tabela conta 5 jogos e as fontes trazem 13
- tabela publicada x jogos — Segunda fase / Grupo A: Viana tabela [5, 3, 1, 1, 5, 5] jogos [10, 4, 2, 4, 8, 9] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo A: Moto Club tabela [5, 2, 3, 0, 9, 6] jogos [10, 4, 5, 1, 17, 12] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo A: Sampaio Corrêa tabela [5, 2, 1, 2, 11, 6] jogos [13, 7, 4, 2, 23, 10] — a tabela conta 5 jogos e as fontes trazem 13
- tabela publicada x jogos — Segunda fase / Grupo A: Pindaré tabela [5, 1, 0, 4, 6, 11] jogos [10, 1, 2, 7, 10, 20] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo A: Americano-MA tabela [5, 1, 0, 4, 2, 8] jogos [10, 3, 2, 5, 8, 14] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo B: Bacabal tabela [5, 4, 1, 0, 11, 4] jogos [10, 8, 1, 1, 22, 11] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo B: Caxiense tabela [5, 3, 1, 1, 10, 6] jogos [10, 6, 2, 2, 21, 9] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo B: Lago Verde tabela [5, 2, 2, 1, 5, 5] jogos [10, 2, 4, 4, 10, 14] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo B: Ferroviário-MA tabela [5, 1, 2, 2, 5, 6] jogos [10, 2, 4, 4, 11, 19] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo B: Açailândia tabela [5, 1, 1, 3, 6, 8] jogos [10, 2, 2, 6, 10, 17] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo B: Imperatriz tabela [5, 0, 1, 4, 3, 11] jogos [10, 3, 1, 6, 12, 16] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / -: Sampaio Corrêa tabela [6, 2, 4, 0, 8, 5] jogos [31, 17, 8, 6, 55, 29] — a tabela conta 6 jogos e as fontes trazem 31
- tabela publicada x jogos — Segunda fase / -: Moto Club tabela [6, 2, 3, 1, 9, 7] jogos [29, 12, 12, 5, 50, 35] — a tabela conta 6 jogos e as fontes trazem 29
- tabela publicada x jogos — Segunda fase / -: Maranhão tabela [6, 2, 3, 1, 10, 8] jogos [34, 14, 12, 8, 45, 40] — a tabela conta 6 jogos e as fontes trazem 34
- tabela publicada x jogos — Segunda fase / -: Bacabal tabela [6, 0, 2, 4, 3, 10] jogos [26, 14, 6, 6, 45, 28] — a tabela conta 6 jogos e as fontes trazem 26
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Açailandia
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pindaré
- Açailandia — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Açailândia)
- Pindaré — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pindaré)
- 1 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- Segunda fase: Sampaio Corrêa +2 ponto(s) (tabela da página: 12 pontos com 2 V e 4 E; a página fala em pontos de bônus)
- Segunda fase: Moto Club +1 ponto(s) (tabela da página: 10 pontos com 2 V e 3 E; a página fala em pontos de bônus)

### 2000

- tabela publicada x jogos — Primeira fase / -: Imperatriz tabela [11, 6, 5, 0, 23, 12] jogos [11, 6, 5, 0, 24, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Maranhão tabela [11, 6, 1, 4, 14, 13] jogos [11, 6, 1, 4, 15, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Açailândia tabela [11, 4, 4, 3, 14, 14] jogos [11, 4, 4, 3, 15, 15] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Lago Verde tabela [11, 3, 4, 4, 13, 14] jogos [11, 3, 4, 4, 15, 16] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Sampaio Corrêa tabela [2, 1, 1, 0, 5, 3] jogos [4, 1, 2, 1, 8, 7] — a tabela conta 2 jogos e as fontes trazem 4
- tabela publicada x jogos — Primeira fase / Grupo A: Sampaio Corrêa tabela [12, 8, 3, 1, 39, 12] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Primeira fase / Grupo A: Maranhão tabela [12, 6, 4, 2, 24, 16] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Primeira fase / Grupo A: Pindaré tabela [12, 6, 2, 4, 18, 12] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Primeira fase / Grupo A: Expressinho tabela [12, 5, 3, 4, 16, 14] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Primeira fase / Grupo A: Americano-MA tabela [12, 4, 4, 4, 19, 12] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Primeira fase / Grupo A: Açailândia tabela [12, 2, 3, 7, 18, 27] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Primeira fase / Grupo B: Moto Club tabela [12, 7, 2, 3, 27, 14] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Primeira fase / Grupo B: Viana tabela [12, 6, 4, 2, 18, 16] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Primeira fase / Grupo B: Imperatriz tabela [12, 5, 4, 3, 17, 17] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Primeira fase / Grupo B: Bacabal tabela [12, 4, 2, 6, 17, 22] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Primeira fase / Grupo B: Lago Verde tabela [12, 1, 3, 8, 8, 27] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Primeira fase / Grupo B: Ferroviário-MA tabela [12, 0, 2, 10, 7, 37] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — Segunda fase / -: Sampaio Corrêa tabela [12, 8, 3, 1, 39, 12] jogos [33, 20, 10, 3, 84, 33] — a tabela conta 12 jogos e as fontes trazem 33
- tabela publicada x jogos — Segunda fase / -: Moto Club tabela [12, 7, 2, 3, 27, 14] jogos [32, 16, 9, 7, 63, 38] — a tabela conta 12 jogos e as fontes trazem 32
- tabela publicada x jogos — Segunda fase / -: Maranhão tabela [12, 6, 4, 2, 24, 16] jogos [30, 14, 8, 8, 53, 42] — a tabela conta 12 jogos e as fontes trazem 30
- tabela publicada x jogos — Segunda fase / -: Viana tabela [12, 6, 4, 2, 18, 16] jogos [29, 9, 9, 11, 34, 44] — a tabela conta 12 jogos e as fontes trazem 29
- tabela publicada x jogos — Segunda fase / -: Pindaré tabela [12, 6, 2, 4, 18, 12] jogos [27, 10, 7, 10, 33, 30] — a tabela conta 12 jogos e as fontes trazem 27
- tabela publicada x jogos — Segunda fase / -: Imperatriz tabela [12, 5, 4, 3, 17, 17] jogos [29, 12, 10, 7, 46, 41] — a tabela conta 12 jogos e as fontes trazem 29
- tabela publicada x jogos — Segunda fase / -: Expressinho tabela [12, 5, 3, 4, 16, 14] jogos [27, 10, 7, 10, 29, 33] — a tabela conta 12 jogos e as fontes trazem 27
- tabela publicada x jogos — Segunda fase / -: Americano-MA tabela [12, 4, 4, 4, 19, 12] jogos [27, 9, 6, 12, 44, 40] — a tabela conta 12 jogos e as fontes trazem 27
- tabela publicada x jogos — Segunda fase / -: Bacabal tabela [12, 4, 2, 6, 17, 22] jogos [23, 7, 4, 12, 26, 35] — a tabela conta 12 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Açailândia tabela [12, 2, 3, 7, 18, 27] jogos [23, 6, 6, 11, 32, 42] — a tabela conta 12 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Lago Verde tabela [12, 1, 3, 8, 8, 27] jogos [23, 4, 8, 11, 22, 41] — a tabela conta 12 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Ferroviário-MA tabela [12, 0, 2, 10, 7, 37] jogos [23, 2, 4, 17, 17, 64] — a tabela conta 12 jogos e as fontes trazem 23
- tabela publicada x jogos — Primeira fase / Grupo C: Viana tabela [4, 3, 0, 1, 8, 8] jogos [3, 1, 1, 1, 3, 3] — a tabela conta 4 jogos e as fontes trazem 3
- tabela publicada x jogos — Primeira fase / Grupo C: Sampaio Corrêa tabela [4, 2, 2, 0, 10, 6] jogos [4, 2, 1, 1, 7, 5] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo C: Expressinho tabela [4, 2, 0, 2, 6, 9] jogos [3, 1, 0, 2, 4, 4] — a tabela conta 4 jogos e as fontes trazem 3
- tabela publicada x jogos — Primeira fase / Grupo C: Imperatriz tabela [4, 1, 0, 3, 4, 7] jogos [4, 2, 0, 2, 6, 8] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo D: Moto Club tabela [4, 3, 1, 0, 16, 6] jogos [6, 4, 1, 1, 13, 5] — a tabela conta 4 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / Grupo D: Maranhão tabela [4, 2, 1, 1, 9, 6] jogos [2, 1, 1, 0, 4, 3] — a tabela conta 4 jogos e as fontes trazem 2
- tabela publicada x jogos — Primeira fase / Grupo D: Pindaré tabela [4, 1, 0, 3, 3, 8] jogos [2, 0, 0, 2, 0, 5] — a tabela conta 4 jogos e as fontes trazem 2
- tabela publicada x jogos — Primeira fase / Grupo D: Americano-MA tabela [4, 0, 0, 4, 2, 8] jogos [2, 0, 0, 2, 1, 5] — a tabela conta 4 jogos e as fontes trazem 2
- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Sampaio Corrêa x Moto Club na Championship Final sempre na mesma ordem) — ogol Moto Club 2-2 Sampaio Corrêa (2000-08-01)
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Açailândia 0-3 Sampaio Corrêa: RSSSF 2000-04-24, ogol 2000-04-02; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Sampaio Corrêa 5-1 Lago Verde: RSSSF 2000-06-16, ogol 2000-06-05; fica a da RSSSF
- vencedor da final pelos jogos (Sampaio Corrêa) diferente do campeão oficial (Moto Club); fica o oficial
- Fase final: Sampaio Corrêa +1 ponto(s) (tabela da página: 5 pontos com 1 V e 1 E; a página fala em pontos de bônus)

### 2001

- tabela publicada x jogos — Primeira fase / -: Bacabal tabela [12, 2, 3, 7, 10, 24] jogos [12, 2, 3, 7, 10, 25] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Bacabal tabela [12, 2, 3, 7, 10, 24] jogos [12, 2, 3, 7, 10, 25] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / Grupo A: Bacabal tabela [10, 4, 1, 5, 18, 15] jogos [10, 4, 1, 5, 18, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / Grupo A: Expressinho tabela [9, 1, 1, 7, 5, 32] jogos [10, 1, 1, 8, 5, 35] — a tabela conta 9 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo A: Tocantins-MA tabela [9, 1, 0, 8, 5, 42] jogos [10, 2, 0, 8, 8, 42] — a tabela conta 9 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / Grupo A: Bacabal tabela [10, 4, 1, 5, 18, 15] jogos [10, 4, 1, 5, 18, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Sampaio Corrêa won Second Stage / -: Sampaio Corrêa tabela [22, 16, 4, 2, 58, 15] jogos [30, 21, 5, 4, 69, 23] — a tabela conta 22 jogos e as fontes trazem 30
- tabela publicada x jogos — Sampaio Corrêa won Second Stage / -: Maranhão tabela [22, 13, 7, 2, 62, 25] jogos [24, 13, 7, 4, 66, 30] — a tabela conta 22 jogos e as fontes trazem 24
- tabela publicada x jogos — Sampaio Corrêa won Second Stage / -: Moto Club tabela [22, 12, 7, 3, 39, 22] jogos [27, 15, 8, 4, 48, 28] — a tabela conta 22 jogos e as fontes trazem 27
- tabela publicada x jogos — Sampaio Corrêa won Second Stage / -: Viana tabela [22, 10, 7, 5, 34, 22] jogos [25, 11, 7, 7, 37, 25] — a tabela conta 22 jogos e as fontes trazem 25
- tabela publicada x jogos — Sampaio Corrêa won Second Stage / -: Santa Inês tabela [22, 8, 8, 6, 35, 26] jogos [23, 8, 8, 7, 34, 28] — a tabela conta 22 jogos e as fontes trazem 23
- tabela publicada x jogos — Sampaio Corrêa won Second Stage / -: São Bento-MA tabela [22, 8, 6, 8, 36, 27] jogos [23, 8, 6, 9, 36, 29] — a tabela conta 22 jogos e as fontes trazem 23
- tabela publicada x jogos — Sampaio Corrêa won Second Stage / -: Lago Verde tabela [22, 8, 4, 10, 29, 30] jogos [22, 8, 4, 10, 29, 31] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Sampaio Corrêa 2-0 São Bento-MA: RSSSF 2001-05-31, ogol 2001-03-31; fica a da RSSSF
- vencedor da final pelos jogos (Sampaio Corrêa) diferente do campeão oficial (Moto Club); fica o oficial

### 2002

- tabela publicada x jogos — Primeira fase / Grupo A: Lago Verde tabela [8, 3, 2, 3, 11, 12] jogos [8, 3, 2, 3, 11, 14] — placar diverge entre RSSSF e ogol em Lago Verde x Viana (1-0 x 5-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / Grupo A: Bacabal tabela [8, 2, 3, 3, 10, 14] jogos [8, 2, 3, 3, 10, 16] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Viana tabela [14, 6, 5, 3, 20, 15] jogos [15, 7, 5, 3, 21, 15] — a tabela conta 14 jogos e as fontes trazem 15
- tabela publicada x jogos — Segunda fase / -: Moto Club tabela [14, 3, 2, 9, 16, 23] jogos [15, 3, 2, 10, 16, 24] — a tabela conta 14 jogos e as fontes trazem 15
- tabela publicada x jogos — Primeira fase / Grupo A: São Bento-MA tabela [8, 3, 3, 2, 8, 9] jogos [16, 9, 3, 4, 28, 17] — a tabela conta 8 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / Grupo A: Caxiense tabela [8, 0, 1, 7, 7, 27] jogos [14, 4, 1, 9, 29, 34] — a tabela conta 8 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / Grupo B: Santa Inês tabela [8, 5, 1, 2, 16, 6] jogos [14, 11, 1, 2, 43, 10] — a tabela conta 8 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / Grupo B: Viana tabela [8, 3, 3, 2, 14, 6] jogos [16, 7, 4, 5, 26, 14] — a tabela conta 8 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / Grupo B: Lago Verde tabela [8, 1, 1, 6, 11, 20] jogos [16, 4, 3, 9, 22, 34] — a tabela conta 8 jogos e as fontes trazem 16
- tabela publicada x jogos — Overall Table (since 2nd Phase of 1st Stage) / -: Santa Inês tabela [30, 15, 7, 8, 52, 33] jogos [37, 21, 7, 9, 79, 39] — a tabela conta 30 jogos e as fontes trazem 37
- tabela publicada x jogos — Overall Table (since 2nd Phase of 1st Stage) / -: Sampaio Corrêa tabela [28, 12, 8, 8, 42, 35] jogos [30, 14, 8, 8, 46, 35] — a tabela conta 28 jogos e as fontes trazem 30
- tabela publicada x jogos — Overall Table (since 2nd Phase of 1st Stage) / -: Viana tabela [24, 10, 8, 6, 39, 26] jogos [33, 15, 9, 9, 52, 34] — a tabela conta 24 jogos e as fontes trazem 33
- tabela publicada x jogos — Overall Table (since 2nd Phase of 1st Stage) / -: São Bento-MA tabela [22, 9, 7, 6, 28, 25] jogos [30, 15, 7, 8, 48, 33] — a tabela conta 22 jogos e as fontes trazem 30
- tabela publicada x jogos — Overall Table (since 2nd Phase of 1st Stage) / -: Moto Club tabela [26, 10, 3, 13, 37, 42] jogos [28, 10, 3, 15, 38, 45] — a tabela conta 26 jogos e as fontes trazem 28
- tabela publicada x jogos — Overall Table (since 2nd Phase of 1st Stage) / -: Caxiense tabela [22, 4, 4, 14, 23, 52] jogos [28, 8, 4, 16, 45, 59] — a tabela conta 22 jogos e as fontes trazem 28
- tabela publicada x jogos — Overall Table (since 2nd Phase of 1st Stage) / -: Lago Verde tabela [22, 3, 6, 13, 28, 43] jogos [30, 6, 8, 16, 39, 57] — a tabela conta 22 jogos e as fontes trazem 30
- tabela publicada x jogos — Overall Table (since 2nd Phase of 1st Stage) / -: Moto Club tabela [2, 0, 0, 2, 1, 5] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- placar diferente no ogol — Lago Verde x Viana (2002-04-03): RSSSF 1-0, ogol 5-1; fica o da RSSSF
- placar diferente no ogol, num jogo a mais de 7 dias — Moto Club x Santa Inês (RSSSF 2-1, ogol 0-3, 2002-08-07); fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Tocantins-MA 2-0 Expressinho: RSSSF 2002-04-13, ogol 2002-03-13; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Moto Club 2-1 Santa Inês: RSSSF 2002-07-17, ogol 2002-08-07; fica a da RSSSF
- só na RSSSF (não achado no ogol): Moto Club 0-1 Viana (2002-04-22)
- só na RSSSF (não achado no ogol): Moto Club 0-3 Viana (2002-06-26)
- só na RSSSF (não achado no ogol): Maranhão 1-0 Santa Inês (2002-06-26)
- só na RSSSF (não achado no ogol): Caxiense 1-3 Sampaio Corrêa (2002-06-26)
- só na RSSSF (não achado no ogol): São Bento-MA 1-0 Lago Verde (2002-06-26)
- só na RSSSF (não achado no ogol): Caxiense 0-2 Viana (2002-06-29)
- só na RSSSF (não achado no ogol): São Bento-MA 0-4 Santa Inês (2002-06-29)
- só na RSSSF (não achado no ogol): Moto Club 1-0 Lago Verde (2002-07-01)
- só na RSSSF (não achado no ogol): Maranhão 1-1 Sampaio Corrêa (2002-07-01)
- só na RSSSF (não achado no ogol): Santa Inês 2-0 Moto Club (2002-07-04)
- só na RSSSF (não achado no ogol): Viana 0-1 Maranhão (2002-07-04)
- só na RSSSF (não achado no ogol): Lago Verde 5-1 Caxiense (2002-07-04)
- só na RSSSF (não achado no ogol): Sampaio Corrêa 1-1 São Bento-MA (2002-07-04)
- só na RSSSF (não achado no ogol): Viana 2-2 São Bento-MA (2002-07-06)
- só na RSSSF (não achado no ogol): Santa Inês 3-0 Caxiense (2002-07-06)
- só na RSSSF (não achado no ogol): Maranhão 3-2 Lago Verde (2002-07-06)
- só na RSSSF (não achado no ogol): Moto Club 2-1 Sampaio Corrêa (2002-07-06)
- só na RSSSF (não achado no ogol): Viana 1-1 Moto Club (2002-07-10)
- só na RSSSF (não achado no ogol): Santa Inês 1-1 Maranhão (2002-07-10)
- só na RSSSF (não achado no ogol): Lago Verde 0-2 São Bento-MA (2002-07-10)
- só na RSSSF (não achado no ogol): Sampaio Corrêa 2-0 Caxiense (2002-07-10)
- só na RSSSF (não achado no ogol): Lago Verde 0-3 Moto Club (2002-07-13)
- só na RSSSF (não achado no ogol): Sampaio Corrêa 0-0 Maranhão (2002-07-14)
- só na RSSSF (não achado no ogol): Viana 5-0 Caxiense (2002-07-14)
- só na RSSSF (não achado no ogol): Santa Inês 2-1 São Bento-MA (2002-07-14)
- só na RSSSF (não achado no ogol): Caxiense 4-4 Lago Verde (2002-07-17)
- só na RSSSF (não achado no ogol): Maranhão 1-1 Viana (2002-07-17)
- só na RSSSF (não achado no ogol): São Bento-MA 0-0 Sampaio Corrêa (2002-07-17)
- só na RSSSF (não achado no ogol): Lago Verde 0-5 Maranhão (2002-07-20)
- só na RSSSF (não achado no ogol): Caxiense 1-3 Santa Inês (2002-07-21)
- só na RSSSF (não achado no ogol): São Bento-MA 1-0 Viana (2002-07-21)
- só na RSSSF (não achado no ogol): Sampaio Corrêa 3-0 Moto Club (2002-07-21)
- datas_corrigidas.csv: Santa Inês x Moto Club achado pelo confronto e o placar (data no pacote 2002-07-04, na linha 2002-08-04) -> 2002-07-04
- datas_corrigidas.csv: Sampaio Corrêa x Moto Club achado pelo confronto e o placar (data no pacote 2002-07-21, na linha 2002-08-14) -> 2002-07-21
- 2 datas corrigidas (datas_corrigidas.csv; ex.: Santa Inês x Moto Club 2002-08-04 -> 2002-07-04, página da RSSSF (1ª fase, [Jul 4]); o ogol não tem o jogo e a junção dava a data do jogo da fase final)

### 2003

- tabela publicada x jogos — 1º Turno / Grupo A: Sampaio Corrêa tabela [6, 2, 1, 3, 7, 6] jogos [6, 2, 1, 3, 8, 7] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Torneio de rebaixamento / -: Lago Verde tabela [6, 2, 0, 4, 5, 9] jogos [6, 2, 0, 4, 5, 11] — há jogo do clube sem conferência no ogol
- placar diferente no ogol — Bacabal x Imperatriz (2003-03-23): RSSSF 1-2, ogol 1-1; fica o da RSSSF
- jogo só no ogol, incluído em 1. Turno - First Phase / Group A: Maranhão 1-1 Moto Club (2003-03-09)
- jogo só no ogol, incluído em 1. Turno - First Phase: Chapadinha 3-2 Falcão (2003-04-16)
- jogo só no ogol, incluído em 1. Turno - First Phase: Maranhão 2-0 São Bento-MA (2003-04-19)
- jogo só no ogol, incluído em 1. Turno - First Phase: Chapadinha 2-3 Moto Club (2003-04-20)
- jogo só no ogol, incluído em 1. Turno - First Phase: Sampaio Corrêa 2-2 Santa Inês (2003-04-20)
- jogo só no ogol, incluído em 1. Turno - First Phase: Viana 0-1 Imperatriz (2003-04-20)
- só na RSSSF (não achado no ogol): Maranhão 1-1 Moto Club (2003-09-09)
- só na RSSSF (não achado no ogol): Bacabal 2-2 Chapadinha (2003-07-05)
- só na RSSSF (não achado no ogol): Falcão 1-2 Lago Verde (2003-07-10)
- só na RSSSF (não achado no ogol): Chapadinha 4-1 Falcão (2003-07-13)
- só na RSSSF (não achado no ogol): Lago Verde 1-2 Bacabal (2003-07-14)
- só na RSSSF (não achado no ogol): Falcão 2-1 Bacabal (2003-07-19)
- só na RSSSF (não achado no ogol): Chapadinha 3-0 Lago Verde (2003-07-20)
- só na RSSSF (não achado no ogol): Lago Verde 0-2 Chapadinha (2003-07-23)
- só na RSSSF (não achado no ogol): Bacabal 1-1 Falcão (2003-07-23)
- só na RSSSF (não achado no ogol): Falcão 0-0 Chapadinha (2003-07-26)
- só na RSSSF (não achado no ogol): Bacabal 3-1 Lago Verde (2003-07-26)
- só na RSSSF (não achado no ogol): Chapadinha 4-2 Bacabal (2003-07-30)
- só na RSSSF (não achado no ogol): Lago Verde 1-0 Falcão (2003-07-30)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Sampaio Corrêa
- 1º Turno / Grupo C: Imperatriz +2 ponto(s) (tabela da página: 14 pontos com 3 V e 3 E; punição ou bônus)

### 2004

- tabela publicada x jogos — Primeira fase / Grupo 1: Sampaio Corrêa tabela [10, 7, 2, 1, 17, 7] jogos [8, 4, 2, 2, 7, 6] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo 1: Chapadinha tabela [10, 7, 1, 2, 15, 6] jogos [8, 1, 3, 4, 7, 9] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo 1: Imperatriz tabela [10, 4, 3, 3, 16, 9] jogos [8, 1, 5, 2, 4, 5] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo 1: São Bento-MA tabela [10, 4, 1, 5, 10, 11] jogos [8, 5, 2, 1, 9, 4] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo 1: Lago Verde tabela [10, 3, 2, 5, 12, 18] jogos [8, 2, 2, 4, 4, 7] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo 2: Moto Club tabela [10, 6, 1, 3, 17, 11] jogos [8, 6, 0, 2, 21, 11] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo 2: Santa Inês tabela [10, 4, 2, 4, 12, 10] jogos [8, 4, 0, 4, 13, 14] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo 2: Viana tabela [10, 4, 1, 5, 7, 9] jogos [8, 2, 0, 6, 7, 14] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo 2: Caxiense tabela [10, 1, 4, 5, 7, 23] jogos [8, 2, 1, 5, 9, 13] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo 2: Maranhão tabela [10, 1, 1, 8, 8, 17] jogos [8, 5, 1, 2, 18, 16] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Moto Club won the 2nd stage / -: Lago Verde tabela [18, 5, 4, 9, 16, 24] jogos [18, 5, 4, 9, 16, 25] — há jogo do clube sem conferência no ogol
- mando invertido no ogol — RSSSF Sampaio Corrêa 4-2 Maranhão, ogol Maranhão 2-4 Sampaio Corrêa (2004-07-04); fica a RSSSF
- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Moto Club x Lago Verde na First Phase sempre na mesma ordem) — ogol Lago Verde 1-3 Moto Club (2004-07-07)
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Viana 2-1 Caxiense: RSSSF 2004-05-01, ogol 2004-04-01; fica a da RSSSF
- vice pela Wikipédia: Sampaio Corrêa (Wikipédia e Futebol Nacional (Sampaio Corrêa); o 2º da tabela é o São Bento)

### 2005

- tabela publicada x jogos — Primeira fase / -: Chapadinha tabela [7, 4, 3, 0, 11, 4] jogos [18, 7, 6, 5, 19, 20] — a tabela conta 7 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Moto Club tabela [7, 4, 2, 1, 11, 8] jogos [23, 15, 3, 5, 38, 22] — a tabela conta 7 jogos e as fontes trazem 23
- tabela publicada x jogos — Primeira fase / -: Sampaio Corrêa tabela [7, 4, 1, 2, 9, 6] jogos [19, 9, 3, 7, 27, 26] — a tabela conta 7 jogos e as fontes trazem 19
- tabela publicada x jogos — Primeira fase / -: Imperatriz tabela [7, 3, 2, 2, 10, 6] jogos [20, 10, 4, 6, 36, 25] — a tabela conta 7 jogos e as fontes trazem 20
- tabela publicada x jogos — Primeira fase / -: Santa Inês tabela [7, 3, 0, 4, 13, 14] jogos [14, 4, 2, 8, 26, 32] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / -: Maranhão tabela [7, 1, 4, 2, 6, 9] jogos [18, 5, 6, 7, 22, 23] — a tabela conta 7 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Comerciário tabela [7, 1, 2, 4, 4, 8] jogos [14, 2, 4, 8, 10, 22] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / -: Americano-MA tabela [7, 0, 2, 5, 5, 14] jogos [14, 3, 2, 9, 15, 23] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase final / -: Moto Club tabela [14, 9, 2, 3, 22, 12] jogos [23, 15, 3, 5, 38, 22] — a tabela conta 14 jogos e as fontes trazem 23
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Imperatriz 1-1 Sampaio Corrêa: RSSSF 2005-05-05, ogol 2005-01-05; fica a da RSSSF
- adversário diferente no ogol — RSSSF Santa Inês 3-2 Sampaio Corrêa, ogol Santa Inês 3-2 Moto Club (2005-05-08); fica a RSSSF

### 2006

- sem ocorrências

### 2007

- adversário diferente no ogol — RSSSF Bacabal 3-3 Imperatriz, ogol Nacional-MA 3-3 Imperatriz (2007-10-20); fica a RSSSF
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Maranhão

### 2008

- tabela publicada x jogos — Segunda fase / -: Imperatriz tabela [9, 2, 5, 2, 14, 14] jogos [10, 2, 6, 2, 15, 15] — a tabela conta 9 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / -: Luminense tabela [9, 2, 4, 3, 11, 14] jogos [9, 2, 4, 3, 11, 13] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Chapadinha tabela [9, 2, 3, 4, 8, 13] jogos [10, 2, 4, 4, 9, 14] — a tabela conta 9 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / -: Maranhão tabela [9, 2, 2, 5, 10, 13] jogos [9, 2, 2, 5, 10, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Imperatriz tabela [9, 2, 5, 2, 14, 14] jogos [10, 2, 6, 2, 15, 15] — a tabela conta 9 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / -: Chapadinha tabela [9, 2, 3, 4, 8, 13] jogos [10, 2, 4, 4, 9, 14] — a tabela conta 9 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase final / -: Moto Club tabela [24, 13, 8, 3, 41, 19] jogos [24, 13, 8, 3, 40, 19] — há jogo do clube sem conferência no ogol
- mando invertido no ogol — RSSSF Imperatriz 1-1 Itinga, ogol Itinga 1-1 Imperatriz (2008-05-22); fica a RSSSF
- mando invertido no ogol — RSSSF Nacional-MA 1-1 Moto Club, ogol Moto Club 1-1 Nacional-MA (2008-08-10); fica a RSSSF
- mando invertido no ogol — RSSSF Itinga 2-1 Imperatriz, ogol Imperatriz 1-2 Itinga (2008-08-17); fica a RSSSF
- placar diferente no ogol — Itinga x Bacabal (2008-06-15): RSSSF 1-0, ogol 2-0; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 1 jogos, com o Futebol Nacional dando a do ogol (ex.: Maranhão x Bacabal, ogol 2008-10-02); fica a do ogol
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Luminense 2-1 Chapadinha: RSSSF 2008-06-17, ogol 2008-07-17; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Sampaio Corrêa 1-2 Moto Club: RSSSF 2008-08-14, ogol 2008-08-28; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Moto Club 1-2 Sampaio Corrêa: RSSSF 2008-08-28, ogol 2008-08-14; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Itinga 0-1 Sampaio Corrêa: RSSSF 2008-09-28, ogol 2008-09-21; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Nacional-MA 1-0 Bacabal: RSSSF 2008-09-28, ogol 2008-09-21; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Moto Club 1-1 Maranhão: RSSSF 2008-09-28, ogol 2008-09-21; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Imperatriz 2-3 São José-MA: RSSSF 2008-09-28, ogol 2008-09-21; fica a da RSSSF
- jogo só no ogol, incluído em SECOND STAGE:: Chapadinha 1-1 Imperatriz (2008-09-28)
- Segunda fase: Sampaio Corrêa -1 ponto(s) (tabela da página: 14 pontos com 4 V e 3 E; punição ou bônus)

### 2009

- tabela publicada x jogos — Primeira fase / Grupo A: Sampaio Corrêa tabela [4, 2, 2, 0, 7, 3] jogos [8, 5, 2, 1, 14, 4] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: São José-MA tabela [4, 2, 2, 0, 5, 3] jogos [8, 2, 4, 2, 11, 13] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: Maranhão tabela [4, 2, 1, 1, 5, 2] jogos [8, 4, 1, 3, 11, 7] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: IAPE tabela [4, 0, 2, 2, 4, 6] jogos [8, 2, 3, 3, 9, 12] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: Moto Club tabela [4, 0, 1, 3, 3, 11] jogos [8, 1, 2, 5, 8, 17] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: Maranhão tabela [4, 2, 1, 1, 5, 2] jogos [4, 2, 1, 1, 6, 2] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: JV Lideral tabela [4, 4, 0, 0, 12, 4] jogos [8, 6, 1, 1, 20, 9] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: Imperatriz tabela [4, 2, 1, 1, 4, 2] jogos [8, 2, 4, 2, 5, 6] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: Nacional-MA tabela [4, 1, 1, 2, 4, 6] jogos [8, 3, 3, 2, 10, 9] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: Itinga tabela [4, 0, 2, 2, 4, 8] jogos [8, 0, 3, 5, 6, 16] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: Bacabal tabela [4, 0, 2, 2, 3, 7] jogos [8, 2, 3, 3, 9, 10] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Terceira fase / -: JV Lideral tabela [4, 1, 2, 1, 6, 5] jogos [8, 4, 3, 1, 14, 7] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Terceira fase / -: JV Lideral tabela [4, 1, 2, 1, 6, 5] jogos [8, 4, 3, 1, 14, 7] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: Sampaio Corrêa tabela [4, 3, 0, 1, 7, 1] jogos [8, 5, 2, 1, 14, 4] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: IAPE tabela [4, 2, 1, 1, 5, 6] jogos [8, 2, 3, 3, 9, 12] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: Maranhão tabela [4, 2, 0, 2, 5, 5] jogos [8, 4, 1, 3, 11, 7] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: Moto Club tabela [4, 1, 1, 2, 5, 6] jogos [8, 1, 2, 5, 8, 17] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: São José-MA tabela [4, 0, 2, 2, 6, 10] jogos [8, 2, 4, 2, 11, 13] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: Sampaio Corrêa tabela [4, 3, 0, 1, 7, 1] jogos [8, 5, 2, 1, 14, 4] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: IAPE tabela [4, 2, 1, 1, 5, 6] jogos [8, 2, 3, 3, 9, 12] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: Maranhão tabela [4, 2, 0, 2, 5, 5] jogos [8, 4, 1, 3, 11, 7] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: Moto Club tabela [4, 1, 1, 2, 5, 6] jogos [8, 1, 2, 5, 8, 17] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: São José-MA tabela [4, 0, 2, 2, 6, 10] jogos [8, 2, 4, 2, 11, 13] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: Nacional-MA tabela [4, 2, 2, 0, 6, 3] jogos [8, 3, 3, 2, 10, 9] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: JV Lideral tabela [4, 2, 1, 1, 8, 5] jogos [8, 6, 1, 1, 20, 9] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: Bacabal tabela [4, 2, 1, 1, 6, 3] jogos [8, 2, 3, 3, 9, 10] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: Imperatriz tabela [4, 0, 3, 1, 1, 4] jogos [8, 2, 4, 2, 5, 6] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: Itinga tabela [4, 0, 1, 3, 2, 8] jogos [8, 0, 3, 5, 6, 16] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: Nacional-MA tabela [4, 2, 2, 0, 6, 3] jogos [8, 3, 3, 2, 10, 9] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: JV Lideral tabela [4, 2, 1, 1, 8, 5] jogos [8, 6, 1, 1, 20, 9] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: Bacabal tabela [4, 2, 1, 1, 6, 3] jogos [8, 2, 3, 3, 9, 10] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: Imperatriz tabela [4, 0, 3, 1, 1, 4] jogos [8, 2, 4, 2, 5, 6] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: Itinga tabela [4, 0, 1, 3, 2, 8] jogos [8, 0, 3, 5, 6, 16] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Terceira fase / -: JV Lideral tabela [4, 3, 1, 0, 8, 2] jogos [8, 4, 3, 1, 14, 7] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Terceira fase / -: JV Lideral tabela [4, 3, 1, 0, 8, 2] jogos [8, 4, 3, 1, 14, 7] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: JV Lideral tabela [22, 15, 4, 3, 48, 20] jogos [22, 15, 4, 3, 48, 21] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Imperatriz tabela [10, 3, 4, 3, 9, 11] jogos [10, 3, 4, 3, 8, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Itinga tabela [8, 0, 3, 5, 7, 17] jogos [8, 0, 3, 5, 6, 16] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Moto Club 1-2 São José-MA: RSSSF 2009-03-05, ogol 2009-02-19; fica a da RSSSF
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, JV Lideral

### 2010

- tabela publicada x jogos — Fase única / -: Nacional-MA tabela [16, 3, 4, 9, 18, 36] jogos [16, 3, 4, 9, 15, 36] — placar diverge entre RSSSF e ogol em São José-MA x Nacional-MA (0-2 x 1-2) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase única / -: Bacabal tabela [16, 3, 1, 12, 18, 37] jogos [16, 3, 1, 12, 18, 34] — placar diverge entre RSSSF e ogol em Nacional-MA x Bacabal (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase única / -: Nacional-MA tabela [16, 3, 4, 9, 18, 36] jogos [16, 3, 4, 9, 15, 36] — placar diverge entre RSSSF e ogol em São José-MA x Nacional-MA (0-2 x 1-2) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase única / -: Bacabal tabela [16, 3, 1, 12, 18, 37] jogos [16, 3, 1, 12, 18, 34] — placar diverge entre RSSSF e ogol em Nacional-MA x Bacabal (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- placar diferente no ogol — São José-MA x Nacional-MA (2010-10-02): RSSSF 0-2, ogol 1-2; fica o da RSSSF
- AVISO fase sem ordem (importar.ORDEM): Single Phase

### 2011

- jogo só no ogol, incluído em Primeira fase: Cordino 3-2 Bacabal (2011-02-27)
- jogo só no ogol, incluído em Primeira fase: Sampaio Corrêa 3-1 Bacabal (2011-03-12)
- jogo só no ogol, incluído em Primeira fase: Luminense 1-1 São José-MA (2011-03-13)
- jogo só no ogol, incluído em Primeira fase: Cordino 3-4 IAPE (2011-03-13)
- jogo só no ogol, incluído em Primeira fase: Imperatriz 1-0 Moto Club (2011-03-13)
- jogo só no ogol, incluído em Primeira fase: Maranhão 8-0 Nacional-MA (2011-03-14)
- jogo só no ogol, incluído em Primeira fase: Cordino 2-4 Maranhão (2011-03-17)
- jogo só no ogol, incluído em Primeira fase: Nacional-MA 0-2 Moto Club (2011-03-17)
- jogo só no ogol, incluído em Primeira fase: Bacabal 1-1 Imperatriz (2011-03-17)
- jogo só no ogol, incluído em Primeira fase: Luminense 3-2 Cordino (2011-03-20)
- jogo só no ogol, incluído em Primeira fase: Nacional-MA 2-3 Sampaio Corrêa (2011-03-20)
- jogo só no ogol, incluído em Primeira fase: Maranhão 4-0 Bacabal (2011-03-21)
- jogo só no ogol, incluído em Primeira fase: Imperatriz 0-1 IAPE (2011-03-21)
- jogo só no ogol, incluído em Primeira fase: Moto Club 1-0 São José-MA (2011-03-21)
- jogo só no ogol, incluído em Primeira fase: Luminense 2-0 Moto Club (2011-03-24)
- jogo só no ogol, incluído em Primeira fase: São José-MA 5-2 Nacional-MA (2011-03-24)
- jogo só no ogol, incluído em Primeira fase: Cordino 2-2 Imperatriz (2011-03-27)
- jogo só no ogol, incluído em Primeira fase: Luminense 0-0 Sampaio Corrêa (2011-03-27)
- jogo só no ogol, incluído em Primeira fase: IAPE 11-1 Nacional-MA (2011-03-28)
- jogo só no ogol, incluído em Primeira fase: Bacabal 0-1 São José-MA (2011-03-29)
- jogo só no ogol, incluído em Primeira fase: Moto Club 2-2 Maranhão (2011-03-29)
- jogo só no ogol, incluído em Primeira fase: Imperatriz 2-1 Sampaio Corrêa (2011-04-03)
- jogo só no ogol, incluído em Primeira fase: Nacional-MA 2-2 Luminense (2011-04-03)
- jogo só no ogol, incluído em Primeira fase: São José-MA 3-3 Cordino (2011-04-04)
- jogo só no ogol, incluído em Primeira fase: IAPE 1-1 Maranhão (2011-04-05)
- jogo só no ogol, incluído em Primeira fase: Moto Club 3-1 Cordino (2011-04-08)
- jogo só no ogol, incluído em Primeira fase: Luminense 3-2 Imperatriz (2011-04-10)
- jogo só no ogol, incluído em Primeira fase: São José-MA 0-2 IAPE (2011-04-10)
- jogo só no ogol, incluído em Primeira fase: Bacabal 4-1 Nacional-MA (2011-04-12)
- jogo só no ogol, incluído em Primeira fase: São José-MA 1-0 Imperatriz (2011-04-14)
- jogo só no ogol, incluído em Primeira fase: Maranhão 1-1 Luminense (2011-04-15)
- jogo só no ogol, incluído em Primeira fase: São José-MA 0-1 Sampaio Corrêa (2011-04-17)
- jogo só no ogol, incluído em Primeira fase: IAPE 2-2 Luminense (2011-04-18)
- jogo só no ogol, incluído em Primeira fase: Maranhão 1-0 São José-MA (2011-04-21)
- jogo só no ogol, incluído em Primeira fase: Bacabal 3-3 Luminense (2011-04-22)
- jogo só no ogol, incluído em Primeira fase: Nacional-MA 0-3 Cordino (2011-04-24)
- jogo só no ogol, incluído em Primeira fase: Bacabal 1-1 IAPE (2011-04-26)
- jogo só no ogol, incluído em Primeira fase: Moto Club 1-1 Bacabal (2011-04-28)
- jogo só no ogol, incluído em Primeira fase: Sampaio Corrêa 3-1 Cordino (2011-04-28)
- jogo só no ogol, incluído em Primeira fase: Imperatriz 3-0 Nacional-MA (2011-05-01)
- jogo só no ogol, incluído em Primeira fase: IAPE 2-1 Moto Club (2011-05-01)
- jogo só no ogol, incluído em Primeira fase: Maranhão 0-1 Sampaio Corrêa (2011-05-01)
- jogo só no ogol, incluído em Primeira fase: Imperatriz 3-1 Maranhão (2011-05-08)
- jogo só no ogol, incluído em Primeira fase: Sampaio Corrêa 1-0 IAPE (2011-05-08)
- jogo só no ogol, incluído em Primeira fase: Sampaio Corrêa 1-1 Moto Club (2011-05-15)
- jogo só no ogol, incluído em Primeira fase: São José-MA 0-2 Luminense (2011-05-22)
- jogo só no ogol, incluído em Primeira fase: Sampaio Corrêa 4-1 Maranhão (2011-05-22)
- jogo só no ogol, incluído em Primeira fase: Bacabal 2-2 Cordino (2011-05-24)
- jogo só no ogol, incluído em Primeira fase: Moto Club 2-0 Imperatriz (2011-05-27)
- jogo só no ogol, incluído em Primeira fase: Cordino 1-0 São José-MA (2011-05-29)
- jogo só no ogol, incluído em Primeira fase: Maranhão 2-1 Imperatriz (2011-05-29)
- jogo só no ogol, incluído em Primeira fase: Sampaio Corrêa 2-0 Luminense (2011-05-29)
- jogo só no ogol, incluído em Primeira fase: Bacabal 2-0 Moto Club (2011-05-31)
- jogo só no ogol, incluído em Primeira fase: Cordino 2-1 Luminense (2011-06-04)
- jogo só no ogol, incluído em Primeira fase: Sampaio Corrêa 1-1 São José-MA (2011-06-05)
- jogo só no ogol, incluído em Primeira fase: Maranhão 4-1 Moto Club (2011-06-05)
- jogo só no ogol, incluído em Primeira fase: Imperatriz 4-0 Bacabal (2011-06-07)
- jogo só no ogol, incluído em Primeira fase: Maranhão 4-3 Cordino (2011-06-09)
- jogo só no ogol, incluído em Primeira fase: São José-MA 1-1 Moto Club (2011-06-10)
- jogo só no ogol, incluído em Primeira fase: Luminense 3-1 Bacabal (2011-06-12)
- jogo só no ogol, incluído em Primeira fase: Sampaio Corrêa 3-0 Imperatriz (2011-06-12)
- jogo só no ogol, incluído em Primeira fase: Cordino 3-4 Sampaio Corrêa (2011-06-18)
- jogo só no ogol, incluído em Primeira fase: Moto Club 3-2 Luminense (2011-06-19)
- jogo só no ogol, incluído em Primeira fase: Imperatriz 0-0 São José-MA (2011-06-21)
- jogo só no ogol, incluído em Primeira fase: Bacabal 2-2 Maranhão (2011-06-21)
- jogo só no ogol, incluído em Primeira fase: Cordino 3-2 Moto Club (2011-06-24)
- jogo só no ogol, incluído em Primeira fase: São José-MA 0-2 Maranhão (2011-06-26)
- jogo só no ogol, incluído em Primeira fase: Imperatriz 3-0 Luminense (2011-06-27)
- jogo só no ogol, incluído em Primeira fase: Bacabal 1-4 Sampaio Corrêa (2011-06-27)
- jogo só no ogol, incluído em Primeira fase: São José-MA 4-1 Bacabal (2011-07-02)
- jogo só no ogol, incluído em Primeira fase: Luminense 1-2 Maranhão (2011-07-02)
- jogo só no ogol, incluído em Primeira fase: Moto Club 0-5 Sampaio Corrêa (2011-07-02)
- jogo só no ogol, incluído em Primeira fase: Imperatriz 2-2 Cordino (2011-07-02)

### 2012

- tabela publicada x jogos — Primeira fase / -: Sampaio Corrêa tabela [9, 6, 1, 2, 18, 7] jogos [18, 12, 4, 2, 42, 19] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Maranhão tabela [9, 5, 1, 3, 13, 15] jogos [18, 8, 2, 8, 25, 32] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Luminense tabela [9, 4, 3, 2, 12, 5] jogos [18, 7, 6, 5, 27, 17] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Viana tabela [9, 3, 5, 1, 15, 8] jogos [18, 6, 8, 4, 28, 17] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Bacabal tabela [9, 3, 2, 4, 14, 18] jogos [18, 5, 4, 9, 23, 37] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: São José-MA tabela [9, 3, 3, 3, 14, 12] jogos [18, 6, 8, 4, 28, 26] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Imperatriz tabela [9, 2, 3, 4, 11, 21] jogos [18, 4, 6, 8, 20, 33] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Moto Club tabela [9, 3, 3, 3, 13, 15] jogos [18, 5, 7, 6, 29, 30] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Sabiá tabela [9, 1, 3, 5, 7, 9] jogos [18, 4, 5, 9, 19, 25] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Cordino tabela [9, 1, 4, 4, 12, 19] jogos [18, 4, 8, 6, 24, 29] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Sampaio Corrêa tabela [9, 6, 3, 0, 24, 12] jogos [18, 12, 4, 2, 42, 19] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: São José-MA tabela [9, 3, 5, 1, 14, 14] jogos [18, 6, 8, 4, 28, 26] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Cordino tabela [9, 3, 4, 2, 12, 10] jogos [18, 4, 8, 6, 24, 29] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Viana tabela [9, 3, 3, 3, 13, 9] jogos [18, 6, 8, 4, 28, 17] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Luminense tabela [9, 3, 3, 3, 15, 12] jogos [18, 7, 6, 5, 27, 17] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Sabiá tabela [9, 3, 2, 4, 12, 16] jogos [18, 4, 5, 9, 19, 25] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Maranhão tabela [9, 3, 1, 5, 12, 17] jogos [18, 8, 2, 8, 25, 32] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Moto Club tabela [9, 2, 4, 3, 16, 15] jogos [18, 5, 7, 6, 29, 30] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Imperatriz tabela [9, 2, 3, 4, 9, 12] jogos [18, 4, 6, 8, 20, 33] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Bacabal tabela [9, 2, 2, 5, 9, 19] jogos [18, 5, 4, 9, 23, 37] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Sampaio Corrêa tabela [9, 6, 3, 0, 24, 12] jogos [18, 12, 4, 2, 42, 19] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: São José-MA tabela [9, 3, 5, 1, 14, 14] jogos [18, 6, 8, 4, 28, 26] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Cordino tabela [9, 3, 4, 2, 12, 10] jogos [18, 4, 8, 6, 24, 29] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Viana tabela [9, 3, 3, 3, 13, 9] jogos [18, 6, 8, 4, 28, 17] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Luminense tabela [9, 3, 3, 3, 15, 12] jogos [18, 7, 6, 5, 27, 17] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Sabiá tabela [9, 3, 2, 4, 12, 16] jogos [18, 4, 5, 9, 19, 25] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Maranhão tabela [9, 3, 1, 5, 12, 17] jogos [18, 8, 2, 8, 25, 32] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Moto Club tabela [9, 2, 4, 3, 16, 15] jogos [18, 5, 7, 6, 29, 30] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Imperatriz tabela [9, 2, 3, 4, 9, 12] jogos [18, 4, 6, 8, 20, 33] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Bacabal tabela [9, 2, 2, 5, 9, 19] jogos [18, 5, 4, 9, 23, 37] — a tabela conta 9 jogos e as fontes trazem 18
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Quitéria  Nhozinho Santos
- Santa Quitéria  Nhozinho Santos — casado pelo nome com o clube do calendário do ogol deste ano (Luminense)
- placar corrigido pelo ogol — Moto Club x Viana (2012-03-01): RSSSF 2-2, ogol 3-3; fica o do ogol, que fecha com a tabela publicada
- classificação geral da página: São José-MA -3 ponto(s) no total (24 pontos com 6 V e 9 E)
- classificação geral da página: Moto Club -6 ponto(s) no total (16 pontos com 5 V e 7 E)
- classificação geral da página: Cordino -6 ponto(s) no total (18 pontos com 5 V e 9 E)
- classificação geral da página: Sabiá -3 ponto(s) no total (14 pontos com 4 V e 5 E)

### 2013

- tabela publicada x jogos — Segunda fase / -: Sampaio Corrêa tabela [8, 6, 2, 0, 18, 5] jogos [12, 8, 3, 1, 23, 8] — a tabela conta 8 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / -: Maranhão tabela [8, 6, 1, 1, 17, 7] jogos [12, 8, 2, 2, 22, 11] — a tabela conta 8 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / -: Bacabal tabela [8, 4, 1, 3, 17, 10] jogos [10, 5, 1, 4, 19, 12] — a tabela conta 8 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / -: Cordino tabela [8, 4, 1, 3, 13, 11] jogos [10, 4, 1, 5, 13, 14] — a tabela conta 8 jogos e as fontes trazem 10
- placar diferente no ogol — Bacabal x SE Balsas FC (2013-04-21): RSSSF 4-0, ogol 4-1; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Cordino 1-3 Bacabal: RSSSF 2013-04-07, ogol 2013-04-12; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Sampaio Corrêa 2-1 São José-MA: RSSSF 2013-04-07, ogol 2013-04-12; fica a da RSSSF
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Maranhão

### 2014

- tabela publicada x jogos — 2º Turno / -: Olímpia-MA tabela [5, 2, 0, 3, 4, 7] jogos [5, 2, 0, 3, 1, 7] — placar diverge entre RSSSF e ogol em SE Balsas FC x Olímpia-MA (2-0 x 1-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 2º Turno / -: Bacabal tabela [5, 0, 1, 4, 4, 14] jogos [5, 0, 1, 4, 4, 11] — placar diverge entre RSSSF e ogol em Olímpia-MA x Bacabal (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- mando invertido no ogol — RSSSF São José-MA 0-5 Moto Club, ogol Moto Club 5-0 São José-MA (2014-01-30); fica a RSSSF
- mando invertido no ogol — RSSSF Sampaio Corrêa 1-0 São José-MA, ogol São José-MA 0-1 Sampaio Corrêa (2014-03-09); fica a RSSSF
- placar diferente no ogol — SE Balsas FC x Olímpia-MA (2014-03-06): RSSSF 2-0, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Imperatriz x SE Balsas FC (2014-03-09): RSSSF 4-0, ogol 4-1; fica o da RSSSF

### 2015

- tabela publicada x jogos — Primeira fase / -: Cordino tabela [8, 1, 3, 4, 11, 14] jogos [8, 1, 3, 4, 8, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Expressinho tabela [8, 1, 1, 6, 7, 18] jogos [8, 1, 1, 6, 7, 15] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- mando invertido no ogol — RSSSF Olímpia-MA 1-1 São José-MA, ogol São José-MA 1-1 Olímpia-MA (2015-03-01); fica a RSSSF

### 2016

- jogo só no ogol, incluído em First Phase / Group B: Imperatriz 2-2 Cordino (2016-02-10)
- jogo só no ogol, incluído em First Phase / Group B: Luminense 0-1 Maranhão (2016-02-11)
- jogo só no ogol, incluído em First Phase / Group A: Sampaio Corrêa 1-1 São José-MA (2016-02-11)
- jogo só no ogol, incluído em First Phase / Group A: Moto Club 2-0 Olímpia-MA (2016-02-13)
- jogo só no ogol, incluído em First Phase / Group B: Maranhão 3-0 Cordino (2016-02-14)
- jogo só no ogol, incluído em First Phase / Group A: Olímpia-MA 0-1 São José-MA (2016-02-17)
- jogo só no ogol, incluído em First Phase / Group B: Imperatriz 1-0 Luminense (2016-02-20)
- jogo só no ogol, incluído em First Phase / Group A: Sampaio Corrêa 1-2 Moto Club (2016-02-21)
- jogo só no ogol, incluído em Semifinal: Cordino 0-1 Moto Club (2016-02-28)
- jogo só no ogol, incluído em Semifinal: Sampaio Corrêa 0-1 Maranhão (2016-02-28)
- jogo só no ogol, incluído em Semifinal: Moto Club 3-0 Cordino (2016-03-05)
- jogo só no ogol, incluído em Semifinal: Maranhão 3-3 Sampaio Corrêa (2016-03-06)
- jogo só no ogol, incluído em Final: Maranhão 0-2 Moto Club (2016-03-13)
- jogo só no ogol, incluído em Final: Moto Club 1-1 Maranhão (2016-03-17)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Imperatriz 3-2 Sampaio Corrêa (2016-03-19)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Cordino 4-1 Olímpia-MA (2016-03-20)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Maranhão 1-1 São José-MA (2016-03-20)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Luminense 0-1 Moto Club (2016-03-22)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Sampaio Corrêa 6-0 Cordino (2016-03-26)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Moto Club 3-1 Imperatriz (2016-03-27)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Olímpia-MA 3-1 Maranhão (2016-03-30)
- jogo só no ogol, incluído em Primeira fase / Grupo B: São José-MA 1-1 Luminense (2016-03-31)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Olímpia-MA 3-4 Luminense (2016-04-03)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Moto Club 3-1 Cordino (2016-04-16)
- jogo só no ogol, incluído em Primeira fase / Grupo B: São José-MA 4-2 Imperatriz (2016-04-17)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Sampaio Corrêa 3-2 Maranhão (2016-04-17)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Luminense 1-3 Sampaio Corrêa (2016-04-24)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Cordino 4-3 São José-MA (2016-04-24)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Maranhão 1-2 Moto Club (2016-04-24)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Imperatriz 3-0 Olímpia-MA (2016-04-24)
- jogo só no ogol, incluído em Semifinal: Cordino 0-2 Moto Club (2016-04-30)
- jogo só no ogol, incluído em Semifinal: Sampaio Corrêa 3-0 Imperatriz (2016-05-01)
- jogo só no ogol, incluído em Semifinal: Moto Club 2-0 Cordino (2016-05-05)
- jogo só no ogol, incluído em Semifinal: Imperatriz 1-2 Sampaio Corrêa (2016-05-06)
- jogo só no ogol, incluído em Final: Sampaio Corrêa 2-1 Moto Club (2016-05-08)
- jogo só no ogol, incluído em Final: Moto Club 2-1 Sampaio Corrêa (2016-05-18)

### 2017

- jogo anulado ou cancelado fica de fora: Cordino 1-1 Sampaio Corrêa (2017-04-29) [Cancelled]
- jogo do ogol tirado junto com o da RSSSF: Cordino 1-1 Sampaio Corrêa (2017-04-29)
- 5 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- mando invertido no ogol — RSSSF Luminense 1-1 São José-MA, ogol São José-MA 1-1 Luminense (2017-02-05); fica a RSSSF

### 2018

- jogo só no ogol, incluído em FIRST STAGE:: Luminense 1-3 Sampaio Corrêa (2018-02-10)
- jogo só no ogol, incluído em FIRST STAGE:: Bacabal 1-0 Maranhão (2018-02-17)
- jogo só no ogol, incluído em FIRST STAGE:: Imperatriz 2-0 Sampaio Corrêa (2018-02-17)
- jogo só no ogol, incluído em FIRST STAGE:: Cordino 2-2 Moto Club (2018-02-18)
- jogo só no ogol, incluído em FIRST STAGE:: Luminense 0-4 São José-MA (2018-02-18)
- jogo só no ogol, incluído em FIRST STAGE:: Bacabal 0-1 Moto Club (2018-02-24)
- jogo só no ogol, incluído em FIRST STAGE:: Imperatriz 3-1 Luminense (2018-02-24)
- jogo só no ogol, incluído em FIRST STAGE:: São José-MA 1-1 Cordino (2018-02-25)
- jogo só no ogol, incluído em FIRST STAGE:: Maranhão 1-0 Sampaio Corrêa (2018-02-25)
- jogo só no ogol, incluído em FIRST STAGE:: Moto Club 5-3 Luminense (2018-03-01)
- jogo só no ogol, incluído em FIRST STAGE:: Maranhão 1-0 Imperatriz (2018-03-03)
- jogo só no ogol, incluído em FIRST STAGE:: Bacabal 0-1 São José-MA (2018-03-03)
- jogo só no ogol, incluído em FIRST STAGE:: Sampaio Corrêa 1-2 Cordino (2018-03-04)
- jogo só no ogol, incluído em FIRST STAGE:: Moto Club 2-1 Maranhão (2018-03-07)
- jogo só no ogol, incluído em FIRST STAGE:: São José-MA 0-2 Sampaio Corrêa (2018-03-07)
- jogo só no ogol, incluído em FIRST STAGE:: Cordino 1-2 Imperatriz (2018-03-07)
- jogo só no ogol, incluído em FIRST STAGE:: Luminense 1-0 Bacabal (2018-03-07)
- jogo só no ogol, incluído em Semifinal: São José-MA 0-0 Imperatriz (2018-03-17)
- jogo só no ogol, incluído em Semifinal: Maranhão 0-0 Moto Club (2018-03-18)
- jogo só no ogol, incluído em Semifinal: Moto Club 1-1 Maranhão (2018-03-23)
- jogo só no ogol, incluído em Semifinal: Imperatriz 4-0 São José-MA (2018-03-24)
- jogo só no ogol, incluído em Final: Moto Club 3-0 Imperatriz (2018-04-06)
- jogo só no ogol, incluído em Final: Imperatriz 2-1 Moto Club (2018-04-08)
- rebaixados pela regra escrita na página (os últimos da classificação final): Bacabal

### 2019

- sem ocorrências

### 2020

- rebaixados pela regra escrita na página (os últimos da classificação final): Cordino, Maranhão

### 2021

- tabela publicada x jogos — Segunda fase / -: Pinheiro-MA tabela [9, 3, 4, 2, 9, 5] jogos [11, 5, 4, 2, 13, 5] — a tabela conta 9 jogos e as fontes trazem 11
- tabela publicada x jogos — Segunda fase / -: IAPE tabela [7, 3, 2, 2, 11, 8] jogos [9, 4, 2, 3, 13, 11] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — Segunda fase / -: Juventude-MA tabela [9, 2, 4, 3, 10, 8] jogos [11, 3, 4, 4, 13, 10] — a tabela conta 9 jogos e as fontes trazem 11
- tabela publicada x jogos — Segunda fase / -: São José-MA tabela [7, 2, 2, 3, 5, 9] jogos [9, 2, 2, 5, 5, 13] — a tabela conta 7 jogos e as fontes trazem 9

### 2022

- 6 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- jogo só no ogol, incluído em Second Stage - Final: IAPE 0-3 Cordino (2022-04-10)
- só na RSSSF (não achado no ogol): IAPE 1-0 Cordino (2022-03-16)
- datas_corrigidas.csv: IAPE x Cordino achado pelo confronto e o placar (data no pacote 2022-03-16, na linha 2022-04-10) -> 2022-03-16
- 1 datas corrigidas (datas_corrigidas.csv; ex.: IAPE x Cordino 2022-04-10 -> 2022-03-16, Futebol Nacional (dois jogos do confronto no mesmo dia); 1ª fase do 2º turno)
- 1 jogo(s) repetido(s) tirado(s) (o mesmo jogo duas vezes)
- rebaixados pelo nome escrito no texto da página: Juventude-MA, Tuntum

### 2023

- jogo só no ogol, incluído em Semifinal: Maranhão 3-0 Pinheiro-MA (2023-03-05)
- jogo só no ogol, incluído em Semifinal: Sampaio Corrêa 0-2 Moto Club (2023-03-12)
- jogo só no ogol, incluído em Final: Maranhão 0-1 Moto Club (2023-03-19)
- jogo só no ogol, incluído em Final: Moto Club 1-1 Maranhão (2023-03-22)
- jogo só no ogol, incluído em Final: Maranhão 1-1 Moto Club (2023-03-26)
- vencedor da final pelos jogos (Moto Club) diferente do campeão oficial (Maranhão); fica o oficial

### 2024

- tabela publicada x jogos — Primeira fase / -: Sampaio Corrêa tabela [14, 8, 4, 2, 24, 13] jogos [14, 8, 4, 2, 21, 13] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Chapadinha tabela [14, 2, 3, 9, 11, 23] jogos [14, 2, 3, 9, 11, 20] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- jogo anulado ou cancelado fica de fora: Tuntum 1-0 Maranhão (2024-04-07) [Cancelled]  (Tuntum lost 6 points na 1ª Fase e seus jogos na Semifinal foram anulados)]
- jogo anulado ou cancelado fica de fora: Maranhão 2-1 Tuntum (2024-04-11) [Cancelled][Pen 6-5]  (Tuntum lost 6 points na 1ª Fase e seus jogos na Semifinal foram anulados)]
- jogo anulado ou cancelado fica de fora: Sampaio Corrêa 3-3 Maranhão (2024-04-16) [Cancelled]  (O Tuntum lost 6 points na 1ª Fase e seus jogos na Semifinal foram anulados. Consequentemente a final também pois uma nova semifinal será disputada)]
- Primeira fase: Tuntum -6 ponto(s) (tabela da página: 13 pontos com 5 V e 4 E; punição ou bônus)
- rebaixados pelo nome escrito no texto da página: Chapadinha, Cordino

### 2025

- jogo só no ogol, incluído em Primeira fase: Imperatriz 0-0 Sampaio Corrêa (2025-01-11)
- jogo só no ogol, incluído em Primeira fase: Pinheiro-MA 3-0 Viana (2025-01-12)
- jogo só no ogol, incluído em Primeira fase: Moto Club 1-1 Maranhão (2025-01-12)
- jogo só no ogol, incluído em Primeira fase: Tuntum 1-2 Imperatriz (2025-01-15)
- jogo só no ogol, incluído em Primeira fase: IAPE 0-3 Sampaio Corrêa (2025-01-15)
- jogo só no ogol, incluído em Primeira fase: Pinheiro-MA 2-0 Maranhão (2025-01-15)
- jogo só no ogol, incluído em Primeira fase: Imperatriz 2-1 Pinheiro-MA (2025-01-18)
- jogo só no ogol, incluído em Primeira fase: Viana 0-3 Sampaio Corrêa (2025-01-19)
- jogo só no ogol, incluído em Primeira fase: IAPE 1-1 Imperatriz (2025-01-25)
- jogo só no ogol, incluído em Primeira fase: Tuntum 1-2 Sampaio Corrêa (2025-01-26)
- jogo só no ogol, incluído em Primeira fase: Viana 0-1 Maranhão (2025-01-26)
- jogo só no ogol, incluído em Primeira fase: Tuntum 1-1 Moto Club (2025-01-29)
- jogo só no ogol, incluído em Primeira fase: Pinheiro-MA 1-0 Moto Club (2025-01-29)
- jogo só no ogol, incluído em Primeira fase: Sampaio Corrêa 3-1 Pinheiro-MA (2025-01-29)
- jogo só no ogol, incluído em Primeira fase: Imperatriz 5-0 Viana (2025-01-30)
- jogo só no ogol, incluído em Primeira fase: Tuntum 2-1 Pinheiro-MA (2025-02-01)
- jogo só no ogol, incluído em Primeira fase: Sampaio Corrêa 1-1 Moto Club (2025-02-01)
- jogo só no ogol, incluído em Primeira fase: Viana 1-2 IAPE (2025-02-02)
- jogo só no ogol, incluído em Primeira fase: Maranhão 3-2 Imperatriz (2025-02-02)
- jogo só no ogol, incluído em Primeira fase: Moto Club 0-1 Imperatriz (2025-02-08)
- jogo só no ogol, incluído em Primeira fase: Viana 1-3 Tuntum (2025-02-09)
- jogo só no ogol, incluído em Primeira fase: Pinheiro-MA 0-2 IAPE (2025-02-09)
- jogo só no ogol, incluído em Primeira fase: Moto Club 4-1 Viana (2025-02-15)
- jogo só no ogol, incluído em Primeira fase: Tuntum 1-1 IAPE (2025-02-18)
- jogo só no ogol, incluído em Primeira fase: Maranhão 3-0 Viana (2025-02-19)
- jogo só no ogol, incluído em Primeira fase: Imperatriz 0-0 Tuntum (2025-02-23)
- jogo só no ogol, incluído em Primeira fase: Moto Club 1-0 IAPE (2025-02-25)
- jogo só no ogol, incluído em Primeira fase: Viana 1-2 Pinheiro-MA (2025-02-26)
- jogo só no ogol, incluído em Primeira fase: IAPE 1-0 Maranhão (2025-03-01)
- jogo só no ogol, incluído em Primeira fase: Pinheiro-MA 1-1 Imperatriz (2025-03-06)
- jogo só no ogol, incluído em Primeira fase: Sampaio Corrêa 1-2 Imperatriz (2025-03-08)
- jogo só no ogol, incluído em Primeira fase: Maranhão 1-0 Sampaio Corrêa (2025-03-15)
- jogo só no ogol, incluído em Primeira fase: Moto Club 1-0 Pinheiro-MA (2025-03-16)
- jogo só no ogol, incluído em Primeira fase: IAPE 2-1 Tuntum (2025-03-19)
- jogo só no ogol, incluído em Primeira fase: Maranhão 1-0 Tuntum (2025-03-21)
- jogo só no ogol, incluído em Primeira fase: Imperatriz 1-0 IAPE (2025-03-22)
- jogo só no ogol, incluído em Primeira fase: Sampaio Corrêa 1-0 Viana (2025-03-23)
- jogo só no ogol, incluído em Primeira fase: Maranhão 1-1 Moto Club (2025-03-29)
- jogo só no ogol, incluído em Primeira fase: Viana 1-0 Imperatriz (2025-03-30)
- jogo só no ogol, incluído em Primeira fase: Sampaio Corrêa 3-1 IAPE (2025-03-30)
- jogo só no ogol, incluído em Primeira fase: Viana 0-2 Moto Club (2025-04-02)
- jogo só no ogol, incluído em Primeira fase: Tuntum 1-0 Maranhão (2025-04-02)
- jogo só no ogol, incluído em Primeira fase: Pinheiro-MA 0-0 Sampaio Corrêa (2025-04-02)
- jogo só no ogol, incluído em Primeira fase: Moto Club 0-0 Sampaio Corrêa (2025-04-05)
- jogo só no ogol, incluído em Primeira fase: Imperatriz 0-0 Maranhão (2025-04-05)
- jogo só no ogol, incluído em Primeira fase: IAPE 3-0 Viana (2025-04-06)
- jogo só no ogol, incluído em Primeira fase: Pinheiro-MA 0-0 Tuntum (2025-04-06)
- jogo só no ogol, incluído em Primeira fase: Maranhão 1-1 Pinheiro-MA (2025-04-09)
- jogo só no ogol, incluído em Primeira fase: IAPE 2-0 Moto Club (2025-04-09)
- jogo só no ogol, incluído em Primeira fase: Moto Club 2-0 Tuntum (2025-04-12)
- jogo só no ogol, incluído em Primeira fase: Maranhão 1-1 IAPE (2025-04-13)
- jogo só no ogol, incluído em Primeira fase: Sampaio Corrêa 1-1 Tuntum (2025-04-15)
- jogo só no ogol, incluído em Primeira fase: Sampaio Corrêa 0-3 Maranhão (2025-04-23)
- jogo só no ogol, incluído em Primeira fase: Tuntum 4-0 Viana (2025-04-23)
- jogo só no ogol, incluído em Primeira fase: Imperatriz 0-1 Moto Club (2025-04-23)
- jogo só no ogol, incluído em Primeira fase: IAPE 2-0 Pinheiro-MA (2025-04-23)
- jogo só no ogol, incluído em Semifinal: Maranhão 4-0 IAPE (2025-04-30)
- jogo só no ogol, incluído em Semifinal: Imperatriz 1-2 Sampaio Corrêa (2025-04-30)
- jogo só no ogol, incluído em Semifinal: IAPE 1-0 Maranhão (2025-05-07)
- jogo só no ogol, incluído em Semifinal: Sampaio Corrêa 0-2 Imperatriz (2025-05-07)
- jogo só no ogol, incluído em Final: Imperatriz 0-0 Maranhão (2025-05-15)
- jogo só no ogol, incluído em Final: Maranhão 2-0 Imperatriz (2025-05-17)

### 2026

- adversário diferente no ogol — RSSSF Tuntum 0-2 Luminense, ogol Tuntum 0-2 Luminense (2026-01-11); fica a RSSSF
- adversário diferente no ogol — RSSSF Luminense 1-0 Imperatriz, ogol Luminense 1-0 Imperatriz (2026-01-14); fica a RSSSF
- adversário diferente no ogol — RSSSF Luminense 0-3 Moto Club, ogol Luminense 0-3 Moto Club (2026-01-18); fica a RSSSF
- adversário diferente no ogol — RSSSF Luminense 0-1 IAPE, ogol Luminense 0-1 IAPE (2026-01-22); fica a RSSSF
- adversário diferente no ogol — RSSSF Sampaio Corrêa 1-1 Luminense, ogol Sampaio Corrêa 1-1 Luminense (2026-01-25); fica a RSSSF
- adversário diferente no ogol — RSSSF ITZ Sport 0-2 Luminense, ogol ITZ Sport 0-2 Luminense (2026-01-28); fica a RSSSF
- adversário diferente no ogol — RSSSF Maranhão 1-0 Luminense, ogol Maranhão 1-0 Luminense (2026-02-01); fica a RSSSF
- rebaixados pelo nome escrito no texto da página: ITZ Sport, Tuntum

## Identidade dos clubes

- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.
- Nos anos sem jogos no ogol, o clube é casado pelo nome com o das outras temporadas (importar.NOME_CODIGO e NOME_ANO).
- Clube que o ogol não tem entra pela RSSSF, com código "rs-ma1-<nome>". Nunca com o nome exato de outro clube.

## O que não deu para coletar

- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).
- **Autores dos gols:** só entram quando a soma bate com o placar.
- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;
  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.
