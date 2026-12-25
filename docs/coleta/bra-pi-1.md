# Campeonato Piauiense (1ª divisão) — coleta de dados

Gerado por `python coleta/bra-pi-1/importar.py`. Pacote em `data/coleta/bra-pi-1/pacote/`. Mesmo código do Rondoniense
(`docs/coleta/bra-ro-1.md`, que veio do Sul-Mato-Grossense e do Sergipano), com as fontes do Piauí.

**Temporadas:** 1916 a 2026, 128 edições (escopo aprovado pelo Guilherme em 22/12/2026): as 86 da Federação (1941-2026)
e as 42 das ligas de cidade de 1916-1940, uma edição por liga, com a sigla da liga na temporada ("1918 LSP", de
Parnaíba; "1918 DPET", de Teresina), só com o campeão. Ficam de fora os anos sem campeão conhecido em Parnaíba (1920,
1923, 1932-1934 e 1936) e 2027. Título dividido em 1975 (River e Tiradentes). Edições sem jogos em nenhuma fonte entram
só com campeão e vice (as 42 das ligas e 28 da Federação, com 1982, só 3 jogos).

**Fontes:** RSSSF Brasil (`tablesfq/pi{ano}.htm`: jogos, fases, datas, autores e tabelas; o site ficou fora do ar em
22/12/2026 e as páginas vieram do Internet Archive, `rsssfbrasil/origem.json`, iguais às do site); ogol (calendário de cada edição e o código
de cada clube; jogos de 2000 a 2026; 2025 só nele); Futebol Nacional (futebolnacional.com.br; D-60) em 1950 (sem
página) e em 1978, 1980 e 2022 (a página tem menos de 90% dos jogos dele), as datas que faltam e o resumo da competição
(campeão e vice); Wikipédia em português (artigo "Campeonato Piauiense de Futebol": campeão e vice).

**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,
fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória
sem gols (decisão D-15). Autores dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db`
ou nos outros pacotes usa o mesmo nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).

| Ano | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|---|
| 1916 LSP |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1917 LSP |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1918 LSP |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1918 DPET |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1919 LSP |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1919 LST |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1920 LST |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1921 LSP |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1921 LPSA |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1922 LSP |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1922 LPSA |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1923 LPSA |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1924 LPET |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1924 LPST |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1925 LPET |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1925 LPST |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1926 LPET |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1926 LPST |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1927 LPET |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1927 LPST |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1928 LPET |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1928 LPST |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1929 LPET |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1929 LPST |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1930 LPET |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1930 LPST |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1931 LPET |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1931 LPST |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1932 LPST |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1933 LPST |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1934 LPST |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1935 LPET |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1935 LPST |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1936 LPST |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1937 LPET |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1937 LPST |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1938 LPET |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1938 LPST |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1939 LPET |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1939 LPST |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1940 LPET |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1940 LTET |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1941 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1942 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1943 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1944 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1945 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1946 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1947 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1948 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1949 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1950 | RSSSF | 7 | 13 (0) | 78 | 0 | 0 / 0 | River-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1951 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1952 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1953 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1954 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1955 | RSSSF | 7 | 10 (0) | 50 | 0 | 0 / 0 | River-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1956 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1957 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1958 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1959 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1960 | RSSSF | 10 | 51 (0) | 242 | 0 | 3 / 0 | River-PI | RSSSF (classificação geral publicada) |
| 1961 | RSSSF | 10 | 60 (0) | 193 | 0 | 3 / 0 | River-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1962 | RSSSF | 7 | 48 (0) | 152 | 0 | 3 / 0 | River-PI | RSSSF (classificação geral publicada) |
| 1963 | RSSSF | 7 | 59 (0) | 179 | 3 | 0 / 5 | River-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1964 | RSSSF | 7 | 58 (0) | 169 | 0 | 7 / 1 | Flamengo-PI | RSSSF (classificação geral publicada) |
| 1965 | RSSSF | 7 | 57 (0) | 169 | 0 | 6 / 2 | Flamengo-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1966 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1967 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1968 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1969 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1970 | RSSSF | 8 | 41 (0) | 151 | 0 | 5 / 0 | Flamengo-PI | RSSSF (classificação geral publicada) |
| 1971 | RSSSF | 6 | 39 (0) | 131 | 0 | 6 / 1 | Flamengo-PI | RSSSF (classificação geral publicada) |
| 1972 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1973 | RSSSF | 6 | 48 (0) | 118 | 0 | 3 / 0 | River-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1974 | RSSSF | 6 | 59 (0) | 160 | 0 | 6 / 3 | Tiradentes-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1975 | RSSSF | 9 | 78 (0) | 270 | 0 | 7 / 0 | Tiradentes-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1976 | RSSSF | 8 | 64 (0) | 205 | 205 | 15 / 2 | Flamengo-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1977 | RSSSF | 8 | 100 (0) | 302 | 0 | 6 / 0 | River-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1978 | RSSSF | 10 | 25 (0) | 66 | 0 | 0 / 0 | River-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1979 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1980 | RSSSF | 8 | 70 (0) | 215 | 0 | 0 / 0 | River-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1981 | RSSSF | 8 | 69 (0) | 186 | 0 | 8 / 1 | River-PI | RSSSF (classificação geral publicada) |
| 1982 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1983 | RSSSF | 8 | 117 (0) | 332 | 0 | 10 / 3 | Auto Esporte-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1984 | RSSSF | 8 | 95 (0) | 278 | 0 | 6 / 1 | Flamengo-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1985 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1986 | RSSSF | 8 | 67 (0) | 170 | 0 | 1 / 6 | Flamengo-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1987 | RSSSF | 8 | 70 (0) | 135 | 0 | 4 / 0 | Flamengo-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1988 | RSSSF | 10 | 77 (0) | 159 | 0 | 6 / 0 | Flamengo-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1989 | RSSSF | 10 | 54 (0) | 123 | 0 | 3 / 0 | River-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1990 | RSSSF | 10 | 61 (0) | 134 | 0 | 4 / 5 | Tiradentes-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1991 | RSSSF | 12 | 146 (0) | 299 | 0 | 2 / 0 | Picos | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1992 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1993 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1994 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1995 | RSSSF | 10 | 109 (0) | 272 | 0 | 8 / 1 | Corisabbá | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1996 | RSSSF | 7 | 54 (0) | 131 | 0 | 2 / 0 | River-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1997 | RSSSF | 8 | 68 (0) | 171 | 0 | 2 / 0 | Picos | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1998 | RSSSF | 9 | 51 (0) | 149 | 0 | 2 / 2 | Picos | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1999 | RSSSF | 9 | 59 (0) | 194 | 0 | 4 / 2 | River-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2000 | RSSSF + ogol | 10 | 96 (95) | 300 | 0 | 5 / 1 | River-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2001 | RSSSF + ogol | 7 | 57 (57) | 182 | 0 | 0 / 4 | River-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2002 | RSSSF + ogol | 10 | 71 (71) | 200 | 170 | 1 / 1 | River-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2003 | RSSSF + ogol | 10 | 91 (90) | 267 | 216 | 0 / 2 | Flamengo-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2004 | RSSSF + ogol | 8 | 68 (68) | 179 | 129 | 4 / 0 | Parnaíba | RSSSF (classificação geral publicada) |
| 2005 | RSSSF + ogol | 8 | 70 (70) | 185 | 37 | 2 / 1 | Parnaíba | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2006 | RSSSF + ogol | 10 | 70 (70) | 155 | 20 | 4 / 0 | Parnaíba | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2007 | RSSSF + ogol | 8 | 62 (62) | 157 | 0 | 3 / 0 | River-PI | RSSSF (classificação geral publicada) |
| 2008 | RSSSF + ogol | 8 | 62 (62) | 156 | 0 | 3 / 0 | Barras | RSSSF (classificação geral publicada) |
| 2009 | RSSSF + ogol | 12 | 100 (100) | 293 | 0 | 12 / 1 | Flamengo-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2010 | RSSSF + ogol | 9 | 84 (84) | 224 | 183 | 2 / 1 | Comercial-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2011 | RSSSF + ogol | 9 | 86 (86) | 223 | 0 | 5 / 0 | 4 de Julho | RSSSF (classificação geral publicada) |
| 2012 | RSSSF + ogol | 8 | 62 (62) | 174 | 0 | 3 / 0 | Parnaíba | RSSSF (classificação geral publicada) |
| 2013 | RSSSF + ogol | 8 | 62 (62) | 181 | 0 | 3 / 0 | Parnaíba | RSSSF (classificação geral publicada) |
| 2014 | RSSSF + ogol | 8 | 64 (64) | 182 | 182 | 2 / 0 | River-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2015 | RSSSF + ogol | 6 | 36 (36) | 75 | 75 | 2 / 0 | River-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2016 | RSSSF + ogol | 8 | 68 (68) | 168 | 168 | 7 / 1 | River-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2017 | RSSSF + ogol | 7 | 50 (50) | 129 | 123 | 3 / 0 | Altos | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2018 | RSSSF + ogol | 6 | 36 (36) | 92 | 0 | 0 / 0 | Altos | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2019 | RSSSF + ogol | 6 | 36 (36) | 84 | 78 | 4 / 0 | River-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2020 | RSSSF + ogol | 8 | 58 (58) | 151 | 140 | 2 / 0 | 4 de Julho | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2021 | RSSSF + ogol | 8 | 58 (58) | 147 | 141 | 2 / 0 | Altos | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2022 | RSSSF + ogol | 8 | 62 (62) | 160 | 160 | 0 / 0 | Fluminense-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2023 | RSSSF + ogol | 8 | 62 (62) | 104 | 102 | 3 / 2 | River-PI | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2024 | RSSSF + ogol | 8 | 38 (38) | 85 | 85 | 9 / 0 | Altos | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2025 | ogol | 8 | 38 (38) | 94 | 0 | 0 / 0 | Piauí | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2026 | RSSSF + ogol | 8 | 34 (34) | 75 | 66 | 4 / 0 | Piauí | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |

## Conferência e correções, ano a ano

### 1916 LSP

- sem ocorrências

### 1917 LSP

- sem ocorrências

### 1918 LSP

- sem ocorrências

### 1918 DPET

- sem ocorrências

### 1919 LSP

- sem ocorrências

### 1919 LST

- sem ocorrências

### 1920 LST

- sem ocorrências

### 1921 LSP

- sem ocorrências

### 1921 LPSA

- sem ocorrências

### 1922 LSP

- sem ocorrências

### 1922 LPSA

- sem ocorrências

### 1923 LPSA

- sem ocorrências

### 1924 LPET

- sem ocorrências

### 1924 LPST

- sem ocorrências

### 1925 LPET

- sem ocorrências

### 1925 LPST

- sem ocorrências

### 1926 LPET

- sem ocorrências

### 1926 LPST

- sem ocorrências

### 1927 LPET

- sem ocorrências

### 1927 LPST

- sem ocorrências

### 1928 LPET

- sem ocorrências

### 1928 LPST

- sem ocorrências

### 1929 LPET

- sem ocorrências

### 1929 LPST

- sem ocorrências

### 1930 LPET

- sem ocorrências

### 1930 LPST

- sem ocorrências

### 1931 LPET

- sem ocorrências

### 1931 LPST

- sem ocorrências

### 1932 LPST

- sem ocorrências

### 1933 LPST

- sem ocorrências

### 1934 LPST

- sem ocorrências

### 1935 LPET

- sem ocorrências

### 1935 LPST

- sem ocorrências

### 1936 LPST

- sem ocorrências

### 1937 LPET

- sem ocorrências

### 1937 LPST

- sem ocorrências

### 1938 LPET

- sem ocorrências

### 1938 LPST

- sem ocorrências

### 1939 LPET

- sem ocorrências

### 1939 LPST

- sem ocorrências

### 1940 LPET

- sem ocorrências

### 1940 LTET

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

- jogos do Futebol Nacional (13): a RSSSF Brasil não tem a página; o Futebol Nacional tem 13 jogos, só os do River (completude de 58,5%)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, River-PI

### 1951

- sem ocorrências

### 1952

- sem ocorrências

### 1953

- sem ocorrências

### 1954

- sem ocorrências

### 1955

- 10 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: River-PI 5-1 Cruzeiro-PI
- campeão pela lista oficial, River-PI; o 1º pela soma dos jogos da última fase é ? (desempate, jogo extra ou pontos tirados fora de campo)

### 1956

- sem ocorrências

### 1957

- sem ocorrências

### 1958

- sem ocorrências

### 1959

- sem ocorrências

### 1960

- vice pela Wikipédia: Piauí (Wikipédia e Futebol Nacional (Piauí); o 2º da soma dos jogos é o Botafogo)

### 1961

- classificação geral da página: Botafogo-PI +2 ponto(s) no total (8 pontos com 2 V e 2 E)
- classificação geral da página: Rio Negro-PI +2 ponto(s) no total (5 pontos com 1 V e 1 E)
- classificação geral da página: Caiçara -2 ponto(s) no total (4 pontos com 2 V e 2 E)

### 1962

- 11 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Flamengo-PI 7-0 Auto Esporte-PI

### 1963

- tabela publicada x jogos — Primeira fase / -: Flamengo-PI tabela [12, 5, 2, 5, 15, 12] jogos [12, 4, 3, 5, 15, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Comercial-PI tabela [12, 3, 3, 6, 18, 19] jogos [14, 4, 5, 5, 22, 22] — a tabela conta 12 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / -: Auto Esporte-PI tabela [12, 3, 3, 6, 13, 15] jogos [14, 3, 4, 7, 16, 19] — a tabela conta 12 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / -: Flamengo-PI tabela [12, 5, 2, 5, 15, 12] jogos [12, 4, 3, 5, 15, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Comercial-PI tabela [12, 3, 3, 6, 18, 19] jogos [12, 3, 4, 5, 18, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: River-PI tabela [4, 3, 1, 0, 15, 5] jogos [5, 3, 1, 1, 18, 9] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Segunda fase / -: Flamengo-PI tabela [4, 1, 2, 1, 6, 6] jogos [5, 2, 2, 1, 9, 7] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Segunda fase / -: River-PI tabela [4, 3, 1, 0, 15, 5] jogos [5, 3, 1, 1, 18, 9] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Segunda fase / -: Flamengo-PI tabela [4, 1, 2, 1, 6, 6] jogos [5, 2, 2, 1, 9, 7] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase final / -: River-PI tabela [19, 13, 5, 1, 49, 14] jogos [20, 13, 5, 2, 52, 18] — a tabela conta 19 jogos e as fontes trazem 20
- tabela publicada x jogos — Fase final / -: Flamengo-PI tabela [16, 6, 4, 6, 21, 18] jogos [17, 6, 5, 6, 24, 19] — a tabela conta 16 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase final / -: Comercial-PI tabela [16, 4, 4, 8, 24, 30] jogos [17, 4, 6, 7, 26, 32] — a tabela conta 16 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase final / -: Auto Esporte-PI tabela [13, 3, 3, 7, 14, 17] jogos [16, 4, 4, 8, 21, 25] — a tabela conta 13 jogos e as fontes trazem 16

### 1964

- tabela publicada x jogos — 1º Turno - Final / -: Flamengo-PI tabela [12, 7, 4, 1, 26, 11] jogos [14, 8, 5, 1, 29, 13] — a tabela conta 12 jogos e as fontes trazem 14
- tabela publicada x jogos — 1º Turno - Final / -: River-PI tabela [12, 8, 2, 2, 27, 13] jogos [14, 8, 3, 3, 29, 16] — a tabela conta 12 jogos e as fontes trazem 14
- 1 jogo(s) repetido(s) tirado(s) (o mesmo jogo duas vezes)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Flamengo-PI
- classificação geral da página: Flamengo-PI +1 ponto(s) no total (30 pontos com 12 V e 5 E)

### 1965

- tabela publicada x jogos — ** FLAMENGO won Second Stage; finalists / -: Flamengo-PI tabela [12, 8, 2, 2, 32, 13] jogos [13, 9, 2, 2, 34, 14] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — ** FLAMENGO won Second Stage; finalists / -: Comercial-PI tabela [12, 5, 5, 2, 23, 18] jogos [13, 5, 5, 3, 24, 20] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase final / -: Flamengo-PI tabela [17, 10, 4, 3, 43, 20] jogos [20, 12, 4, 4, 48, 24] — a tabela conta 17 jogos e as fontes trazem 20
- tabela publicada x jogos — Fase final / -: River-PI tabela [16, 11, 3, 2, 30, 11] jogos [19, 12, 3, 4, 34, 16] — a tabela conta 16 jogos e as fontes trazem 19
- Fase final: River-PI com 26 pontos na tabela (+1), fora da ordem da tabela (erro da página?): sem ajuste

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

- tabela publicada x jogos — Primeira fase / -: Flamengo-PI tabela [5, 4, 1, 0, 15, 2] jogos [6, 5, 1, 0, 18, 4] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Primeira fase / -: River-PI tabela [5, 4, 1, 0, 13, 4] jogos [6, 4, 1, 1, 15, 7] — a tabela conta 5 jogos e as fontes trazem 6

### 1972

- sem ocorrências

### 1973

- 46 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 2 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Piauí 0-0 Parnaíba
- vencedor da final pelos jogos (Tiradentes-PI) diferente do campeão oficial (River-PI); fica o oficial
- 2º Turno: Flamengo-PI -2 ponto(s) (tabela da página: 6 pontos com 4 V e 0 E; punição ou bônus)

### 1974

- tabela publicada x jogos — Quarta fase / -: Parnaíba tabela [5, 3, 0, 2, 7, 7] jogos [5, 3, 0, 2, 6, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Quarta fase / -: River-PI tabela [5, 2, 1, 2, 10, 4] jogos [5, 2, 1, 2, 10, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Quarta fase / -: Parnaíba tabela [5, 3, 0, 2, 7, 7] jogos [5, 3, 0, 2, 6, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Quarta fase / -: River-PI tabela [5, 2, 1, 2, 10, 4] jogos [5, 2, 1, 2, 10, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: River-PI tabela [20, 10, 4, 6, 39, 17] jogos [20, 10, 4, 6, 39, 16] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Parnaíba tabela [19, 8, 2, 9, 21, 29] jogos [19, 8, 2, 9, 20, 29] — há jogo do clube sem conferência no ogol
- vice pela Wikipédia: River-PI (Wikipédia e Futebol Nacional (River); o 2º da soma dos jogos é o Parnaíba)

### 1975

- sem ocorrências

### 1976

- tabela publicada x jogos — 4º Turno - Final / -: Flamengo-PI tabela [2, 2, 0, 0, 7, 0] jogos [4, 3, 1, 0, 10, 2] — a tabela conta 2 jogos e as fontes trazem 4
- tabela publicada x jogos — 4º Turno - Final / -: Flamengo-PI tabela [2, 1, 1, 0, 3, 2] jogos [4, 3, 1, 0, 10, 2] — a tabela conta 2 jogos e as fontes trazem 4
- 8 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- vice pela Wikipédia: Parnaíba (Wikipédia e Futebol Nacional (Parnahyba); o 2º da soma dos jogos é o Tiradentes)

### 1977

- 1 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1978

- jogos do Futebol Nacional (25): a página do Futebol Nacional tem 15 dos 25 jogos do Futebol Nacional (D-60)
- campeão pela lista oficial, River-PI; o 1º pela soma dos jogos da última fase é Piauí (desempate, jogo extra ou pontos tirados fora de campo)

### 1979

- sem ocorrências

### 1980

- jogos do Futebol Nacional (70): a página do Futebol Nacional só traz o 1º turno (32 jogos); o Futebol Nacional tem 70 (D-60)

### 1981

- tabela publicada x jogos — 1º Turno / -: Piauí tabela [7, 5, 1, 1, 18, 5] jogos [8, 5, 1, 2, 18, 6] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — 1º Turno / -: River-PI tabela [7, 2, 5, 0, 11, 7] jogos [8, 3, 5, 0, 12, 7] — a tabela conta 7 jogos e as fontes trazem 8

### 1982

- sem ocorrências

### 1983

- tabela publicada x jogos — 3º Turno / -: Piauí tabela [7, 6, 1, 0, 13, 6] jogos [7, 6, 1, 0, 14, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Flamengo-PI tabela [7, 3, 2, 2, 9, 7] jogos [7, 2, 3, 2, 9, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Auto Esporte-PI tabela [7, 3, 1, 3, 11, 8] jogos [7, 2, 2, 3, 13, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Parnaíba tabela [7, 3, 1, 3, 11, 11] jogos [7, 2, 2, 3, 9, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Caiçara tabela [7, 0, 1, 6, 4, 12] jogos [7, 0, 3, 4, 8, 14] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Comercial-PI tabela [7, 0, 1, 6, 5, 20] jogos [7, 0, 2, 5, 5, 18] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Piauí tabela [7, 6, 1, 0, 13, 6] jogos [7, 6, 1, 0, 14, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Flamengo-PI tabela [7, 3, 2, 2, 9, 7] jogos [7, 2, 3, 2, 9, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Auto Esporte-PI tabela [7, 3, 1, 3, 11, 8] jogos [7, 2, 2, 3, 13, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Parnaíba tabela [7, 3, 1, 3, 11, 11] jogos [7, 2, 2, 3, 9, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Caiçara tabela [7, 0, 1, 6, 4, 12] jogos [7, 0, 3, 4, 8, 14] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Comercial-PI tabela [7, 0, 1, 6, 5, 20] jogos [7, 0, 2, 5, 5, 18] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Flamengo-PI tabela [29, 14, 8, 7, 42, 29] jogos [29, 13, 9, 7, 42, 31] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Auto Esporte-PI tabela [30, 15, 5, 10, 52, 34] jogos [30, 14, 6, 10, 54, 37] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: River-PI tabela [30, 13, 7, 10, 51, 45] jogos [30, 13, 7, 10, 48, 40] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Piauí tabela [26, 12, 8, 6, 39, 33] jogos [26, 12, 8, 6, 40, 33] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Parnaíba tabela [21, 6, 7, 8, 26, 28] jogos [21, 5, 8, 8, 24, 28] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Caiçara tabela [21, 2, 6, 13, 18, 36] jogos [21, 2, 8, 11, 22, 38] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Comercial-PI tabela [26, 1, 5, 20, 24, 73] jogos [26, 1, 6, 19, 24, 71] — há jogo do clube sem conferência no ogol
- Fase final: Tiradentes-PI +2 ponto(s) (tabela da página: 6 pontos com 1 V e 2 E; punição ou bônus)
- Fase final: Piauí +1 ponto(s) (tabela da página: 4 pontos com 1 V e 1 E; punição ou bônus)

### 1984

- tabela publicada x jogos — 2º Turno / -: Flamengo-PI tabela [7, 5, 1, 1, 10, 4] jogos [9, 6, 2, 1, 13, 6] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — 2º Turno / -: Tiradentes-PI tabela [7, 3, 0, 4, 14, 13] jogos [9, 3, 1, 5, 16, 16] — a tabela conta 7 jogos e as fontes trazem 9
- 2º Turno - Fase final: Flamengo-PI +1 ponto(s) (tabela da página: 6 pontos com 2 V e 1 E; punição ou bônus)
- 2º Turno - Fase final: Auto Esporte-PI +1 ponto(s) (tabela da página: 3 pontos com 1 V e 0 E; punição ou bônus)

### 1985

- sem ocorrências

### 1986

- tabela publicada x jogos — 1º Turno / -: Piauí tabela [7, 2, 3, 2, 6, 8] jogos [7, 3, 3, 1, 10, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Auto Esporte-PI tabela [7, 2, 0, 5, 8, 20] jogos [7, 1, 0, 6, 8, 24] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Piauí tabela [7, 2, 3, 2, 6, 8] jogos [7, 3, 3, 1, 10, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Auto Esporte-PI tabela [7, 2, 0, 5, 8, 20] jogos [7, 1, 0, 6, 8, 24] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Parnaíba tabela [7, 3, 2, 2, 6, 4] jogos [7, 2, 3, 2, 6, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Comercial-PI tabela [7, 0, 4, 3, 6, 11] jogos [7, 0, 5, 2, 7, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Parnaíba tabela [7, 3, 2, 2, 6, 4] jogos [7, 2, 3, 2, 6, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Comercial-PI tabela [7, 0, 4, 3, 6, 11] jogos [7, 0, 5, 2, 7, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Piauí tabela [17, 7, 7, 3, 27, 19] jogos [17, 8, 7, 2, 31, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Parnaíba tabela [15, 4, 3, 8, 8, 14] jogos [15, 3, 4, 8, 8, 15] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Auto Esporte-PI tabela [14, 4, 1, 9, 15, 33] jogos [14, 3, 1, 10, 15, 37] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Comercial-PI tabela [14, 1, 4, 9, 11, 23] jogos [14, 1, 5, 8, 12, 23] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Piauí tabela [19, 7, 8, 4, 28, 23] jogos [19, 8, 8, 3, 32, 23] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Parnaíba tabela [15, 4, 3, 8, 8, 14] jogos [15, 3, 4, 8, 8, 15] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Auto Esporte-PI tabela [14, 4, 1, 9, 15, 33] jogos [14, 3, 1, 10, 15, 37] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Comercial-PI tabela [14, 1, 4, 9, 11, 23] jogos [14, 1, 5, 8, 12, 23] — há jogo do clube sem conferência no ogol

### 1987

- sem ocorrências

### 1988

- vencedor da final pelos jogos (4 de Julho) diferente do campeão oficial (Flamengo-PI); fica o oficial

### 1989

- sem ocorrências

### 1990

- tabela publicada x jogos — 1º Turno / Grupo A: Auto Esporte-PI tabela [4, 2, 2, 0, 7, 4] jogos [5, 2, 3, 0, 7, 4] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — 1º Turno / Grupo A: River-PI tabela [4, 1, 1, 2, 6, 6] jogos [5, 1, 2, 2, 6, 6] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — 1º Turno / Grupo A: Auto Esporte-PI tabela [4, 2, 2, 0, 7, 4] jogos [5, 2, 3, 0, 7, 4] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — 1º Turno / Grupo A: River-PI tabela [4, 1, 1, 2, 6, 6] jogos [5, 1, 2, 2, 6, 6] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — 1º Turno / Grupo B: Caiçara tabela [4, 2, 1, 1, 4, 3] jogos [5, 2, 2, 1, 4, 3] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — 1º Turno / Grupo B: Piauí tabela [4, 0, 1, 3, 1, 8] jogos [5, 0, 2, 3, 1, 8] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — 1º Turno / Grupo B: Caiçara tabela [4, 2, 1, 1, 4, 3] jogos [5, 2, 2, 1, 4, 3] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — 1º Turno / Grupo B: Piauí tabela [4, 0, 1, 3, 1, 8] jogos [5, 0, 2, 3, 1, 8] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase final / -: Tiradentes-PI tabela [19, 10, 6, 3, 16, 10] jogos [19, 10, 6, 3, 18, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Caiçara tabela [17, 4, 8, 5, 16, 19] jogos [18, 4, 9, 5, 16, 19] — a tabela conta 17 jogos e as fontes trazem 18
- tabela publicada x jogos — Fase final / -: Auto Esporte-PI tabela [15, 7, 7, 1, 32, 17] jogos [16, 7, 8, 1, 32, 17] — a tabela conta 15 jogos e as fontes trazem 16
- tabela publicada x jogos — Fase final / -: 4 de Julho tabela [13, 5, 4, 4, 14, 7] jogos [13, 5, 4, 4, 14, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: River-PI tabela [9, 2, 5, 2, 10, 7] jogos [10, 2, 6, 2, 10, 7] — a tabela conta 9 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase final / -: Piauí tabela [9, 1, 2, 6, 4, 24] jogos [10, 1, 3, 6, 4, 24] — a tabela conta 9 jogos e as fontes trazem 10
- Fase final: Tiradentes-PI com 25 pontos na classificação geral (-1), mas a linha não fecha com os jogos lidos: sem ajuste
- Fase final: 4 de Julho com 15 pontos na classificação geral (+1), mas a linha não fecha com os jogos lidos: sem ajuste

### 1991

- sem ocorrências

### 1992

- sem ocorrências

### 1993

- sem ocorrências

### 1994

- sem ocorrências

### 1995

- tabela publicada x jogos — 4º Turno - Semifinal / -: Caiçara tabela [2, 1, 0, 1, 2, 2] jogos [4, 3, 0, 1, 7, 4] — a tabela conta 2 jogos e as fontes trazem 4
- campeão pela lista oficial, Corisabbá; o 1º pela soma dos jogos da última fase é Caiçara (desempate, jogo extra ou pontos tirados fora de campo)

### 1996

- sem ocorrências

### 1997

- sem ocorrências

### 1998

- tabela publicada x jogos — 1º Turno / Grupo South: Picos tabela [4, 1, 2, 1, 4, 5] jogos [4, 1, 2, 1, 5, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / Grupo South: Oeiras AC tabela [4, 1, 2, 1, 3, 2] jogos [4, 1, 2, 1, 3, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / Grupo North: Caiçara tabela [3, 1, 1, 1, 4, 4] jogos [3, 1, 1, 1, 8, 8] — há jogo do clube sem conferência no ogol

### 1999

- tabela publicada x jogos — 1º Turno / Chave Sul: Oeiras AC tabela [4, 1, 3, 0, 7, 4] jogos [3, 1, 2, 0, 6, 3] — a tabela conta 4 jogos e as fontes trazem 3
- tabela publicada x jogos — 1º Turno / Chave Sul: Picos tabela [4, 0, 4, 0, 5, 5] jogos [3, 0, 3, 0, 3, 3] — a tabela conta 4 jogos e as fontes trazem 3
- tabela publicada x jogos — 1º Turno / Chave Sul: Corisabbá tabela [4, 0, 3, 1, 3, 6] jogos [2, 0, 1, 1, 0, 3] — a tabela conta 4 jogos e as fontes trazem 2
- tabela publicada x jogos — 2º Turno / Chave Sul: Picos tabela [4, 3, 1, 0, 9, 3] jogos [3, 3, 0, 0, 8, 2] — a tabela conta 4 jogos e as fontes trazem 3
- tabela publicada x jogos — 2º Turno / Chave Sul: Corisabbá tabela [4, 1, 1, 2, 5, 6] jogos [2, 0, 0, 2, 2, 4] — a tabela conta 4 jogos e as fontes trazem 2
- tabela publicada x jogos — 2º Turno / Chave Sul: Oeiras AC tabela [4, 1, 0, 3, 4, 9] jogos [3, 1, 0, 2, 3, 7] — a tabela conta 4 jogos e as fontes trazem 3

### 2000

- tabela publicada x jogos — 2º Turno / Grupo B: Parnaíba tabela [7, 2, 4, 1, 14, 10] jogos [8, 2, 4, 2, 14, 13] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — 2º Turno / Grupo B: Picos tabela [7, 1, 4, 2, 13, 15] jogos [8, 2, 4, 2, 16, 15] — a tabela conta 7 jogos e as fontes trazem 8
- jogo só no ogol, incluído em 2. Turno - First Phase / Group B: Parnaíba 0-3 Picos (2000-05-22)
- só na RSSSF (não achado no ogol): Paysandu-PI 0-3 Corisabbá (None)
- 1 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Paysandu-PI 0-3 Corisabbá

### 2001

- tabela publicada x jogos — 1º Turno / -: River-PI tabela [6, 3, 2, 1, 8, 5] jogos [6, 3, 2, 1, 9, 6] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 1º Turno / -: River-PI tabela [6, 3, 2, 1, 8, 5] jogos [6, 3, 2, 1, 9, 6] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / -: Oeiras AC tabela [2, 2, 0, 0, 5, 1] jogos [21, 9, 9, 3, 40, 27] — a tabela conta 2 jogos e as fontes trazem 21
- tabela publicada x jogos — 2º Turno / -: Corisabbá tabela [2, 1, 0, 1, 2, 4] jogos [12, 4, 2, 6, 15, 24] — a tabela conta 2 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Caiçara tabela [1, 0, 1, 0, 0, 0] jogos [12, 2, 2, 8, 17, 30] — a tabela conta 1 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Parnaíba tabela [2, 0, 1, 1, 1, 2] jogos [12, 0, 3, 9, 12, 28] — a tabela conta 2 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Oeiras AC tabela [6, 4, 2, 0, 13, 5] jogos [6, 4, 2, 0, 14, 5] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / -: Corisabbá tabela [6, 2, 1, 3, 10, 12] jogos [6, 2, 1, 3, 10, 13] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- 1 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Flamengo-PI 1-1 Picos: RSSSF 2001-04-21, ogol 2001-04-29; fica a da RSSSF

### 2002

- tabela publicada x jogos — 1º Turno / -: Piauí tabela [9, 5, 3, 1, 18, 9] jogos [9, 5, 3, 1, 18, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 1º Turno / -: River-PI tabela [9, 5, 2, 2, 14, 6] jogos [9, 5, 2, 2, 15, 9] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 1º Turno / -: Flamengo-PI tabela [9, 4, 3, 2, 25, 14] jogos [9, 4, 3, 2, 22, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 1º Turno / -: Oeiras AC tabela [9, 4, 3, 2, 8, 5] jogos [9, 4, 3, 2, 12, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 1º Turno / -: Corisabbá tabela [9, 0, 3, 6, 6, 16] jogos [9, 0, 3, 6, 6, 13] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, River-PI
- 1º Turno: Comercial-PI -1 ponto(s) (tabela da página: 5 pontos com 1 V e 3 E; punição ou bônus)

### 2003

- tabela publicada x jogos — 1º Turno / -: Picos tabela [9, 1, 4, 4, 7, 12] jogos [10, 2, 4, 4, 8, 12] — a tabela conta 9 jogos e as fontes trazem 10
- tabela publicada x jogos — 1º Turno / -: Corisabbá tabela [9, 0, 3, 6, 5, 13] jogos [10, 0, 3, 7, 5, 14] — a tabela conta 9 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno / -: River-PI tabela [10, 6, 0, 4, 21, 13] jogos [10, 6, 0, 4, 23, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Flamengo-PI x Parnaíba na Championship Finals sempre na mesma ordem) — ogol Parnaíba 1-1 Flamengo-PI (2003-07-27)
- placar diferente no ogol — River-PI x Flamengo-PI (2003-07-09): RSSSF 3-3, ogol 2-3; fica o da RSSSF
- só na RSSSF (não achado no ogol): Picos 1-1 Corisabbá (2003-04-09)

### 2004

- sem ocorrências

### 2005

- tabela publicada x jogos — 2º Turno / -: Piauí tabela [14, 7, 5, 2, 21, 11] jogos [18, 10, 6, 2, 30, 15] — a tabela conta 14 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: River-PI tabela [14, 7, 4, 3, 23, 20] jogos [18, 8, 4, 6, 28, 30] — a tabela conta 14 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: Comercial-PI tabela [14, 5, 5, 4, 19, 18] jogos [16, 6, 5, 5, 25, 22] — a tabela conta 14 jogos e as fontes trazem 16
- tabela publicada x jogos — 2º Turno / -: Caiçara tabela [14, 6, 1, 7, 14, 16] jogos [16, 6, 2, 8, 17, 21] — a tabela conta 14 jogos e as fontes trazem 16
- mando invertido no ogol — RSSSF Parnaíba 3-1 4 de Julho, ogol 4 de Julho 1-3 Parnaíba (2005-07-03); fica a RSSSF
- mando invertido no ogol — RSSSF 4 de Julho 0-0 Parnaíba, ogol Parnaíba 0-0 4 de Julho (2005-07-06); fica a RSSSF
- mando invertido no ogol — RSSSF Piauí 0-0 Parnaíba, ogol Parnaíba 0-0 Piauí (2005-07-10); fica a RSSSF
- mando invertido no ogol — RSSSF Parnaíba 1-0 Piauí, ogol Piauí 0-1 Parnaíba (2005-07-17); fica a RSSSF
- placar diferente no ogol — Piauí x Caiçara (2005-05-04): RSSSF 4-2, ogol 3-1; fica o da RSSSF

### 2006

- placar diferente no ogol — Parnaíba x Flamengo-PI (2006-11-19): RSSSF 4-0, ogol 0-4; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — 4 de Julho 1-0 Parnaíba: RSSSF 2006-11-26, ogol 2006-11-22; fica a da RSSSF
- jogo só no ogol, incluído em 2. Turno: River-PI 0-1 Parnaíba (2006-11-03)
- jogo só no ogol, incluído em 2. Turno: Parnaíba 1-0 River-PI (2006-11-06)

### 2007

- sem ocorrências

### 2008

- mando invertido no ogol — RSSSF River-PI 0-0 Caiçara, ogol Caiçara 0-0 River-PI (2008-03-29); fica a RSSSF
- mando invertido no ogol — RSSSF Caiçara 1-2 River-PI, ogol River-PI 2-1 Caiçara (2008-05-14); fica a RSSSF
- placar diferente no ogol — 4 de Julho x Piauí (2008-04-20): RSSSF 1-0, ogol 2-0; fica o da RSSSF

### 2009

- tabela publicada x jogos — *** FLAMENGO win Second Stage; no Final needed / -: Flamengo-PI tabela [12, 6, 1, 5, 21, 11] jogos [24, 15, 3, 6, 42, 22] — a tabela conta 12 jogos e as fontes trazem 24
- tabela publicada x jogos — *** FLAMENGO win Second Stage; no Final needed / -: Picos tabela [12, 9, 2, 1, 27, 10] jogos [18, 10, 4, 4, 35, 19] — a tabela conta 12 jogos e as fontes trazem 18
- tabela publicada x jogos — *** FLAMENGO win Second Stage; no Final needed / -: Comercial-PI tabela [12, 8, 3, 1, 20, 14] jogos [16, 8, 3, 5, 24, 24] — a tabela conta 12 jogos e as fontes trazem 16
- tabela publicada x jogos — *** FLAMENGO win Second Stage; no Final needed / -: Barras tabela [12, 6, 5, 1, 20, 12] jogos [18, 8, 7, 3, 29, 20] — a tabela conta 12 jogos e as fontes trazem 18
- tabela publicada x jogos — *** FLAMENGO win Second Stage; no Final needed / -: 4 de Julho tabela [12, 7, 0, 5, 34, 19] jogos [24, 12, 4, 8, 58, 32] — a tabela conta 12 jogos e as fontes trazem 24
- tabela publicada x jogos — *** FLAMENGO win Second Stage; no Final needed / -: Parnaíba tabela [12, 5, 4, 3, 19, 20] jogos [16, 6, 4, 6, 22, 31] — a tabela conta 12 jogos e as fontes trazem 16
- tabela publicada x jogos — *** FLAMENGO win Second Stage; no Final needed / -: River-PI tabela [12, 4, 5, 3, 15, 15] jogos [16, 6, 6, 4, 23, 17] — a tabela conta 12 jogos e as fontes trazem 16
- tabela publicada x jogos — *** FLAMENGO win Second Stage; no Final needed / -: Oeiras AC tabela [12, 4, 2, 6, 19, 22] jogos [18, 6, 3, 9, 25, 32] — a tabela conta 12 jogos e as fontes trazem 18
- tabela publicada x jogos — *** FLAMENGO win Second Stage; no Final needed / -: Princesa do Sul tabela [12, 2, 5, 5, 7, 18] jogos [14, 2, 5, 7, 8, 28] — a tabela conta 12 jogos e as fontes trazem 14
- mando invertido no ogol — RSSSF Picos 1-2 Oeiras AC, ogol Oeiras AC 2-1 Picos (2009-03-01); fica a RSSSF
- mando invertido no ogol — RSSSF Oeiras AC 1-2 Picos, ogol Picos 2-1 Oeiras AC (2009-03-22); fica a RSSSF
- mando invertido no ogol — RSSSF Piauí 1-2 River-PI, ogol River-PI 2-1 Piauí (2009-04-23); fica a RSSSF
- mando invertido no ogol — RSSSF River-PI 4-0 Piauí, ogol Piauí 0-4 River-PI (2009-05-05); fica a RSSSF
- mando invertido no ogol — RSSSF Oeiras AC 1-2 4 de Julho, ogol 4 de Julho 2-1 Oeiras AC (2009-05-28); fica a RSSSF
- mando invertido no ogol — RSSSF 4 de Julho 3-0 Oeiras AC, ogol Oeiras AC 0-3 4 de Julho (2009-05-31); fica a RSSSF
- placar diferente no ogol — Parnaíba x Flamengo-PI (2009-04-02): RSSSF 2-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Parnaíba x 4 de Julho (2009-05-10): RSSSF 6-2, ogol 3-2; fica o da RSSSF
- placar diferente no ogol — 4 de Julho x Caiçara (2009-05-17): RSSSF 4-1, ogol 2-0; fica o da RSSSF
- placar diferente no ogol — Comercial-PI x Oeiras AC (2009-05-24): RSSSF 1-3, ogol 2-2; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 1 jogos, com o Futebol Nacional dando a do ogol (ex.: 4 de Julho x Flamengo-PI, ogol 2009-04-15); fica a do ogol

### 2010

- tabela publicada x jogos — Primeira fase / -: Picos tabela [18, 7, 5, 6, 24, 24] jogos [18, 7, 5, 6, 24, 26] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Flamengo-PI tabela [20, 6, 8, 6, 29, 26] jogos [20, 6, 8, 6, 31, 26] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- placar diferente no ogol — Barras x Corisabbá (2010-05-08): RSSSF 1-0, ogol 2-0; fica o da RSSSF
- placar diferente no ogol — Parnaíba x Comercial-PI (2010-05-23): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Parnaíba 1-2 Barras: RSSSF 2010-03-17, ogol 2010-03-10; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Flamengo-PI 1-1 Comercial-PI: RSSSF 2010-03-17, ogol 2010-03-10; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Piauí 2-0 Corisabbá: RSSSF 2010-03-17, ogol 2010-03-10; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — 4 de Julho 2-1 River-PI: RSSSF 2010-03-17, ogol 2010-03-10; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Piauí 2-1 Flamengo-PI: RSSSF 2010-03-31, ogol 2010-04-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — River-PI 2-1 Comercial-PI: RSSSF 2010-03-31, ogol 2010-04-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Corisabbá 0-1 Parnaíba: RSSSF 2010-03-31, ogol 2010-04-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Barras 0-0 Picos: RSSSF 2010-03-31, ogol 2010-04-04; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Comercial-PI 2-1 Parnaíba: RSSSF 2010-04-04, ogol 2010-04-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Barras 0-0 4 de Julho: RSSSF 2010-04-04, ogol 2010-04-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Picos 2-1 Piauí: RSSSF 2010-04-04, ogol 2010-04-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Flamengo-PI 1-1 Corisabbá: RSSSF 2010-04-04, ogol 2010-04-08; fica a da RSSSF
- datas_corrigidas.csv: Parnaíba x Barras achado pelo confronto e o placar (data no pacote 2010-03-17, na linha 2010-03-10) -> 2010-03-17
- datas_corrigidas.csv: Flamengo-PI x Comercial-PI achado pelo confronto e o placar (data no pacote 2010-03-17, na linha 2010-03-10) -> 2010-03-17
- datas_corrigidas.csv: Piauí x Corisabbá achado pelo confronto e o placar (data no pacote 2010-03-17, na linha 2010-03-10) -> 2010-03-17
- datas_corrigidas.csv: 4 de Julho x River-PI achado pelo confronto e o placar (data no pacote 2010-03-17, na linha 2010-03-10) -> 2010-03-17
- 4 datas corrigidas (datas_corrigidas.csv; ex.: Parnaíba x Barras 2010-03-10 -> 2010-03-17, página da RSSSF (Round 4, 17/03); o ogol dá 10/03, o dia da 2ª rodada (o Futebol Nacional não tem o jogo))

### 2011

- sem ocorrências

### 2012

- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Parnaíba

### 2013

- placar diferente no ogol — Parnaíba x Flamengo-PI (2013-05-05): RSSSF 4-1, ogol 3-1; fica o da RSSSF
- classificação geral da página: Barras -6 ponto(s) no total (10 pontos com 4 V e 4 E)

### 2014

- placar diferente no ogol — Barras x Flamengo-PI (2014-03-29): RSSSF 2-0, ogol 1-0; fica o da RSSSF
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, River-PI

### 2015

- mando invertido no ogol — RSSSF River-PI 1-1 Flamengo-PI, ogol Flamengo-PI 1-1 River-PI (2015-05-31); fica a RSSSF

### 2016

- tabela publicada x jogos — 2º Turno / -: River-PI tabela [7, 4, 2, 1, 18, 3] jogos [7, 4, 2, 1, 15, 3] — placar diverge entre RSSSF e ogol em Caiçara x River-PI (None-None x 0-3) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 2º Turno / -: Picos tabela [7, 3, 0, 4, 9, 12] jogos [7, 3, 0, 4, 6, 12] — placar diverge entre RSSSF e ogol em Picos x Caiçara (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 2º Turno / -: Caiçara tabela [7, 1, 1, 5, 4, 21] jogos [7, 1, 1, 5, 4, 15] — placar diverge entre RSSSF e ogol em Caiçara x River-PI (None-None x 0-3) e nenhuma das versões fecha com a tabela; fica a RSSSF
- só na RSSSF (não achado no ogol): Altos 3-1 River-PI (2016-05-26)
- campeão pela lista oficial, River-PI; o 1º pela soma dos jogos da última fase é Altos (desempate, jogo extra ou pontos tirados fora de campo)
- 2º Turno - Final: Altos -3 ponto(s) (tabela da página: 0 pontos com 1 V e 0 E; punição ou bônus)
- rebaixados pela regra escrita na página (os últimos da classificação final): Caiçara, Corisabbá

### 2017

- 6 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência

### 2018

- placar diferente no ogol — River-PI x Piauí (2018-04-07): RSSSF 0-0, ogol 1-0; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Altos 4-0 4 de Julho: RSSSF 2018-03-15, ogol 2018-04-07; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — River-PI 1-0 Piauí: RSSSF 2018-04-01, ogol 2018-04-07; fica a da RSSSF
- datas_corrigidas.csv: Altos x 4 de Julho achado pelo confronto e o placar (data no pacote 2018-03-15, na linha 2018-04-07) -> 2018-03-15
- datas_corrigidas.csv: River-PI x Piauí achado pelo confronto e o placar (data no pacote 2018-04-01, na linha 2018-04-07) -> 2018-04-01
- 2 datas corrigidas (datas_corrigidas.csv; ex.: Altos x 4 de Julho 2018-04-07 -> 2018-03-15, página da RSSSF (Round 08, 15/03) e Futebol Nacional (15/03/2018); o ogol dá 07/04, o dia do 2º jogo da semifinal entre os dois)

### 2019

- sem ocorrências

### 2020

- rebaixados pela regra escrita na página (os últimos da classificação final): Piauí, Timon-PI

### 2021

- jogo só no ogol, incluído em Final: Fluminense-PI 1-2 Altos (2021-05-20)
- jogo só no ogol, incluído em Final: Altos 3-0 Fluminense-PI (2021-05-22)

### 2022

- jogos do Futebol Nacional (62): a página do Futebol Nacional (de 10/03/2022, no meio do campeonato) tem 39 dos 62 jogos do Futebol Nacional (D-60)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Fluminense-PI

### 2023

- tabela publicada x jogos — Primeira fase / -: River-PI tabela [14, 9, 4, 1, 29, 11] jogos [14, 9, 4, 1, 23, 11] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Fluminense-PI tabela [14, 9, 4, 1, 24, 9] jogos [14, 9, 4, 1, 18, 9] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Altos tabela [14, 7, 4, 3, 21, 10] jogos [14, 7, 4, 3, 15, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Parnaíba tabela [14, 4, 8, 2, 17, 11] jogos [14, 4, 8, 2, 11, 11] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: 4 de Julho tabela [14, 4, 4, 6, 14, 14] jogos [14, 4, 4, 6, 8, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Corisabbá tabela [14, 4, 4, 6, 20, 18] jogos [14, 4, 4, 6, 14, 18] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Comercial-PI tabela [14, 5, 0, 9, 13, 23] jogos [14, 5, 0, 9, 7, 23] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Ferroviário-PI tabela [14, 0, 0, 14, 0, 42] jogos [14, 0, 0, 14, 0, 0] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: River-PI tabela [14, 9, 4, 1, 29, 11] jogos [14, 9, 4, 1, 23, 11] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Fluminense-PI tabela [14, 9, 4, 1, 24, 9] jogos [14, 9, 4, 1, 18, 9] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Altos tabela [14, 7, 4, 3, 21, 10] jogos [14, 7, 4, 3, 15, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Parnaíba tabela [14, 4, 8, 2, 17, 11] jogos [14, 4, 8, 2, 11, 11] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: 4 de Julho tabela [14, 4, 4, 6, 14, 14] jogos [14, 4, 4, 6, 8, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Corisabbá tabela [14, 4, 4, 6, 20, 18] jogos [14, 4, 4, 6, 14, 18] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Comercial-PI tabela [14, 5, 0, 9, 13, 23] jogos [14, 5, 0, 9, 7, 23] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Ferroviário-PI tabela [14, 0, 0, 14, 0, 42] jogos [14, 0, 0, 14, 0, 0] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Parnaíba None-None Ferroviário-PI: RSSSF 2023-03-15, ogol 2023-03-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — 4 de Julho None-None Ferroviário-PI: RSSSF 2023-03-18, ogol 2023-03-08; fica a da RSSSF
- W.O. do ogol sem vencedor que a tabela publicada decida, fica de fora: Parnahyba x Ferroviário-PI (2023-03-01)
- W.O. do ogol sem vencedor que a tabela publicada decida, fica de fora: 4 de Julho x Ferroviário-PI (2023-03-08)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, River-PI
- Primeira fase: Corisabbá com 13 pontos na tabela (-3), mas a linha não fecha com os jogos lidos: sem ajuste
- Primeira fase: Comercial-PI com 12 pontos na tabela (-3), mas a linha não fecha com os jogos lidos: sem ajuste

### 2024

- rebaixados pelo nome escrito no texto da página: Corisabbá, Picos

### 2025

- jogo só no ogol, incluído em Primeira fase / Grupo A: Atlético Piauiense 2-1 River-PI (2025-01-11)
- jogo só no ogol, incluído em Primeira fase / Grupo B: 4 de Julho 3-4 Piauí (2025-01-11)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Altos 1-0 Fluminense-PI (2025-01-12)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Parnaíba 2-1 Oeirense (2025-01-12)
- jogo só no ogol, incluído em Primeira fase / Grupo A: River-PI 0-3 Altos (2025-01-18)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Oeirense 1-1 4 de Julho (2025-01-19)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Fluminense-PI 1-0 Atlético Piauiense (2025-01-19)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Piauí 0-2 Parnaíba (2025-01-20)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Fluminense-PI 4-1 River-PI (2025-01-25)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Oeirense 0-1 Piauí (2025-01-26)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Parnaíba 0-1 4 de Julho (2025-01-26)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Altos 1-1 Atlético Piauiense (2025-01-27)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Fluminense-PI 0-0 Altos (2025-01-31)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Piauí 1-1 4 de Julho (2025-02-01)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Oeirense 1-1 Parnaíba (2025-02-02)
- jogo só no ogol, incluído em Primeira fase / Grupo A: River-PI 1-1 Atlético Piauiense (2025-02-03)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Altos 1-0 River-PI (2025-02-08)
- jogo só no ogol, incluído em Primeira fase / Grupo B: 4 de Julho 1-2 Oeirense (2025-02-09)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Parnaíba 0-1 Piauí (2025-02-09)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Atlético Piauiense 1-1 Fluminense-PI (2025-02-09)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Atlético Piauiense 2-2 Altos (2025-02-14)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Piauí 0-0 Oeirense (2025-02-15)
- jogo só no ogol, incluído em Primeira fase / Grupo B: 4 de Julho 2-4 Parnaíba (2025-02-16)
- jogo só no ogol, incluído em Primeira fase / Grupo A: River-PI 1-1 Fluminense-PI (2025-02-17)
- jogo só no ogol, incluído em Segunda fase: Oeirense 0-1 Fluminense-PI (2025-02-22)
- jogo só no ogol, incluído em Segunda fase: River-PI 1-0 Piauí (2025-02-22)
- jogo só no ogol, incluído em Segunda fase: 4 de Julho 1-0 Altos (2025-02-22)
- jogo só no ogol, incluído em Segunda fase: Atlético Piauiense 1-2 Parnaíba (2025-02-23)
- jogo só no ogol, incluído em Segunda fase: Fluminense-PI 1-3 Oeirense (2025-02-28)
- jogo só no ogol, incluído em Segunda fase: Piauí 2-0 River-PI (2025-03-01)
- jogo só no ogol, incluído em Segunda fase: Parnaíba 1-3 Atlético Piauiense (2025-03-02)
- jogo só no ogol, incluído em Segunda fase: Altos 4-0 4 de Julho (2025-03-02)
- jogo só no ogol, incluído em Semifinal: Parnaíba 2-1 Piauí (2025-03-09)
- jogo só no ogol, incluído em Semifinal: Fluminense-PI 1-0 Altos (2025-03-09)
- jogo só no ogol, incluído em Semifinal: Piauí 2-1 Parnaíba (2025-03-15)
- jogo só no ogol, incluído em Semifinal: Altos 3-2 Fluminense-PI (2025-03-16)
- jogo só no ogol, incluído em Final: Fluminense-PI 2-2 Piauí (2025-03-22)
- jogo só no ogol, incluído em Final: Piauí 2-0 Fluminense-PI (2025-03-29)

### 2026

- rebaixados pelo nome escrito no texto da página: Parnaíba

## Identidade dos clubes

- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.
- Nos anos sem jogos no ogol, o clube é casado pelo nome com o das outras temporadas (importar.NOME_CODIGO e NOME_ANO).
- Clube que o ogol não tem entra pela RSSSF, com código "rs-pi1-<nome>". Nunca com o nome exato de outro clube.

## O que não deu para coletar

- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).
- **Autores dos gols:** só entram quando a soma bate com o placar.
- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;
  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.
