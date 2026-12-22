# Campeonato Sergipano (1ª divisão) — coleta de dados

Gerado por `python coleta/bra-se-1/importar.py`. Pacote em `data/coleta/bra-se-1/pacote/`. Mesmo código do Maranhense
(`docs/coleta/bra-ma-1.md`, que veio do Paraibano e do Potiguar), com as fontes de Sergipe.

**Temporadas:** 1918 a 2026, 103 edições (escopo aprovado pelo Guilherme em 22/12/2026). Ficam de fora 1919, 1925, 1926,
1930, 1931 e 1938 (não disputados) e 2027. Título dividido em 1982 (Itabaiana e Sergipe); 2000: Sergipe, com nota. Edições
sem página da RSSSF e sem jogos no ogol nem no Futebol Nacional entram só com campeão e vice (25).

**Fontes:** RSSSF Brasil (`tablessz/se{ano}.htm`: 1918, 1943-1954, 1956-1961 e 1972-2026: jogos, fases, datas, autores e
tabelas); ogol (calendário de cada edição e o código de cada clube; jogos de 2001 a 2026); Futebol Nacional
(futebolnacional.com.br; D-60) em 1968-1971, que não têm página na RSSSF (edicoes.FUTEBOL_NACIONAL), e o resumo da
competição (campeão e vice); Wikipédia em português (artigo "Campeonato Sergipano de Futebol": campeão e vice).

**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,
fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória
sem gols (decisão D-15). Autores dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db`
ou nos outros pacotes usa o mesmo nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).

| Ano | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|---|
| 1918 | RSSSF | 4 | 9 (0) | 28 | 10 | 0 / 0 | Cotinguiba | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1920 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1921 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1922 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1923 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1924 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1927 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1928 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1929 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1932 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1933 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1934 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1935 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1936 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1937 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1939 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1940 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1941 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1942 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1943 | RSSSF | 8 | 33 (0) | 162 | 0 | 0 / 1 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1944 | RSSSF | 9 | 32 (0) | 152 | 0 | 0 / 1 | Vasco-SE | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1945 | RSSSF | 10 | 45 (0) | 201 | 0 | 0 / 3 | Ipiranga (Maruim) | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1946 | RSSSF | 11 | 36 (0) | 171 | 0 | 1 / 0 | Pirambu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1947 | RSSSF | 9 | 41 (0) | 186 | 0 | 0 / 1 | Pirambu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1948 | RSSSF | 13 | 50 (0) | 244 | 0 | 0 / 1 | Vasco-SE | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1949 | RSSSF | 15 | 48 (0) | 204 | 0 | 0 / 1 | Palestra-SE | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1950 | RSSSF | 14 | 28 (0) | 121 | 0 | 1 / 0 | Passagem | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1951 | RSSSF | 13 | 59 (0) | 250 | 0 | 1 / 0 | Confiança | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1952 | RSSSF | 10 | 54 (0) | 215 | 0 | 0 / 2 | Cotinguiba | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1953 | RSSSF | 14 | 68 (0) | 241 | 0 | 2 / 4 | Vasco-SE | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1954 | RSSSF | 10 | 38 (0) | 132 | 19 | 0 / 2 | Confiança | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1955 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1956 | RSSSF | 14 | 63 (0) | 216 | 0 | 1 / 3 | Santa Cruz (Estância) | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1957 | RSSSF | 14 | 59 (0) | 189 | 0 | 0 / 2 | Santa Cruz (Estância) | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1958 | RSSSF | 10 | 50 (0) | 159 | 0 | 0 / 2 | Santa Cruz (Estância) | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1959 | RSSSF | 18 | 98 (0) | 326 | 0 | 1 / 1 | Santa Cruz (Estância) | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1960 | RSSSF | 10 | 86 (0) | 306 | 0 | 1 / 2 | Santa Cruz (Estância) | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1961 | RSSSF | 10 | 91 (0) | 319 | 0 | 3 / 0 | Sergipe | RSSSF (classificação geral publicada) |
| 1962 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1963 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1964 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1965 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1966 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1967 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1968 | RSSSF | 11 | 91 (0) | 254 | 3 | 0 / 0 | Confiança | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1969 | RSSSF | 12 | 87 (0) | 258 | 0 | 0 / 0 | Itabaiana | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1970 | RSSSF | 10 | 63 (0) | 160 | 0 | 0 / 0 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1971 | RSSSF | 11 | 131 (0) | 396 | 205 | 0 / 0 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1972 | RSSSF | 12 | 83 (0) | 271 | 0 | 1 / 1 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1973 | RSSSF | 11 | 86 (0) | 195 | 0 | 2 / 2 | Itabaiana | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1974 | RSSSF | 12 | 96 (0) | 236 | 0 | 2 / 2 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1975 | RSSSF | 12 | 100 (0) | 226 | 0 | 3 / 1 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1976 | RSSSF | 12 | 96 (0) | 269 | 0 | 2 / 2 | Confiança | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1977 | RSSSF | 12 | 182 (0) | 530 | 0 | 7 / 1 | Confiança | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1978 | RSSSF | 9 | 165 (0) | 402 | 0 | 1 / 9 | Itabaiana | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1979 | RSSSF | 12 | 78 (0) | 171 | 0 | 7 / 0 | Itabaiana | RSSSF (classificação geral publicada) |
| 1980 | RSSSF | 12 | 166 (0) | 369 | 0 | 2 / 3 | Itabaiana | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1981 | RSSSF | 8 | 92 (0) | 225 | 0 | 5 / 2 | Itabaiana | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1982 | RSSSF | 8 | 136 (0) | 287 | 0 | 6 / 2 | Itabaiana | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1983 | RSSSF | 8 | 80 (0) | 171 | 0 | 6 / 1 | Confiança | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1984 | RSSSF | 8 | 121 (0) | 247 | 0 | 3 / 2 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1985 | RSSSF | 8 | 102 (0) | 180 | 0 | 3 / 4 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1986 | RSSSF | 8 | 89 (0) | 162 | 0 | 4 / 4 | Confiança | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1987 | RSSSF | 8 | 127 (0) | 227 | 0 | 2 / 2 | Vasco-SE | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1988 | RSSSF | 8 | 111 (0) | 216 | 0 | 2 / 3 | Confiança | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1989 | RSSSF | 7 | 78 (0) | 174 | 0 | 0 / 10 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1990 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1991 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1992 | RSSSF | 9 | 110 (0) | 258 | 0 | 6 / 4 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1993 | RSSSF | 10 | 216 (0) | 424 | 0 | 8 / 0 | Sergipe | RSSSF (classificação geral publicada) |
| 1994 | RSSSF | 10 | 216 (0) | 534 | 0 | 7 / 1 | Sergipe | RSSSF (classificação geral publicada) |
| 1995 | RSSSF | 10 | 206 (0) | 505 | 0 | 3 / 1 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1996 | RSSSF | 10 | 114 (0) | 250 | 0 | 3 / 3 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1997 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1998 | RSSSF | 9 | 66 (0) | 163 | 0 | 1 / 1 | Lagartense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1999 | RSSSF | 8 | 81 (0) | 222 | 0 | 0 / 0 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2000 | RSSSF | 12 | 169 (0) | 437 | 0 | 8 / 2 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2001 | RSSSF + ogol | 10 | 78 (78) | 206 | 0 | 4 / 0 | Confiança | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2002 | RSSSF + ogol | 12 | 74 (74) | 190 | 0 | 3 / 2 | Confiança | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2003 | RSSSF + ogol | 14 | 213 (213) | 631 | 78 | 2 / 3 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2004 | RSSSF + ogol | 10 | 122 (122) | 325 | 165 | 0 / 6 | Confiança | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2005 | ogol | 10 | 90 (90) | 273 | 0 | 0 / 0 | Itabaiana | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2006 | RSSSF | 10 | 50 (0) | 139 | 131 | 0 / 1 | Pirambu | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2007 | ogol | 10 | 102 (102) | 260 | 0 | 0 / 0 | América-SE | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2008 | RSSSF + ogol | 10 | 102 (102) | 303 | 0 | 2 / 3 | Confiança | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2009 | RSSSF + ogol | 10 | 104 (104) | 275 | 270 | 2 / 3 | Confiança | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2010 | ogol | 10 | 102 (102) | 275 | 0 | 0 / 0 | River Plate-SE | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2011 | RSSSF + ogol | 10 | 104 (104) | 256 | 253 | 2 / 7 | River Plate-SE | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2012 | RSSSF + ogol | 10 | 104 (104) | 228 | 0 | 2 / 2 | Itabaiana | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2013 | RSSSF + ogol | 10 | 124 (124) | 285 | 94 | 4 / 0 | Sergipe | RSSSF (classificação geral publicada) |
| 2014 | RSSSF + ogol | 10 | 124 (124) | 280 | 270 | 1 / 2 | Confiança | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2015 | RSSSF + ogol | 10 | 64 (64) | 161 | 129 | 6 / 0 | Confiança | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2016 | RSSSF + ogol | 10 | 89 (89) | 226 | 89 | 0 / 1 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2017 | RSSSF + ogol | 10 | 88 (89) | 241 | 217 | 3 / 1 | Confiança | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2018 | RSSSF + ogol | 10 | 61 (62) | 125 | 51 | 0 / 1 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2019 | RSSSF + ogol | 9 | 53 (53) | 124 | 121 | 3 / 0 | Frei Paulistano | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2020 | RSSSF + ogol | 8 | 40 (40) | 98 | 98 | 2 / 0 | Confiança | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2021 | RSSSF + ogol | 10 | 56 (56) | 152 | 42 | 2 / 0 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2022 | ogol | 10 | 55 (56) | 150 | 0 | 0 / 0 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2023 | RSSSF + ogol | 10 | 59 (59) | 119 | 0 | 1 / 0 | Itabaiana | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2024 | RSSSF + ogol | 10 | 59 (59) | 136 | 91 | 2 / 1 | Confiança | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2025 | RSSSF + ogol | 10 | 54 (54) | 146 | 146 | 1 / 0 | Confiança | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2026 | RSSSF + ogol | 10 | 55 (55) | 122 | 122 | 0 / 1 | Sergipe | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |

## Conferência e correções, ano a ano

### 1918

- jogos do Futebol Nacional (9): a página do Futebol Nacional tem 6 dos 8 jogos do Futebol Nacional (D-60)
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): 41º Batalhão
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Industrial
- 41º Batalhão — clube que o ogol não tem; entra só pelo Futebol Nacional
- Cotinguiba — clube que o ogol não tem; entra só pelo Futebol Nacional
- Industrial — clube que o ogol não tem; entra só pelo Futebol Nacional

### 1920

- sem ocorrências

### 1921

- sem ocorrências

### 1922

- sem ocorrências

### 1923

- sem ocorrências

### 1924

- sem ocorrências

### 1927

- sem ocorrências

### 1928

- sem ocorrências

### 1929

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

### 1939

- sem ocorrências

### 1940

- sem ocorrências

### 1941

- sem ocorrências

### 1942

- sem ocorrências

### 1943

- tabela publicada x jogos — Fase regional / -: Pirambu tabela [10, 6, 2, 2, 30, 17] jogos [9, 5, 2, 2, 30, 17] — a tabela conta 10 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase regional / -: Palestra-SE tabela [10, 1, 1, 8, 12, 38] jogos [9, 1, 1, 7, 12, 38] — a tabela conta 10 jogos e as fontes trazem 9
- jogo anulado ou cancelado fica de fora: Sergipe 6-2 Palestra (1943-06-13) [annulled for irregularities in the match report]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palestra
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Socialista
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Palestra — clube que o ogol não tem; entra só pela RSSSF
- Paulistano — clube que o ogol não tem; entra só pela RSSSF
- Socialista — clube que o ogol não tem; entra só pela RSSSF
- Vasco — clube que o ogol não tem; entra só pela RSSSF
- 2 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1944

- tabela publicada x jogos — Fase regional / -: Vasco-SE tabela [10, 8, 2, 0, 36, 10] jogos [9, 7, 2, 0, 36, 10] — a tabela conta 10 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase regional / -: Pirambu tabela [10, 6, 1, 3, 27, 16] jogos [9, 6, 1, 2, 27, 16] — a tabela conta 10 jogos e as fontes trazem 9
- jogo anulado ou cancelado fica de fora: Sergipe - Cotinguiba (1944-10-29) [match cancelled]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palestra
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Socialista
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Palestra — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palestra-SE)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-SE)
- Socialista — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Socialista)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)

### 1945

- tabela publicada x jogos — Fase regional / Divisão Principal: Sergipe tabela [5, 4, 0, 1, 8, 7] jogos [5, 3, 0, 2, 8, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase regional / Divisão Principal: Palestra-SE tabela [5, 2, 0, 3, 9, 12] jogos [5, 3, 0, 2, 9, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase regional / Divisão Principal: Sergipe tabela [5, 3, 2, 0, 16, 9] jogos [10, 6, 2, 2, 24, 16] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase regional / Divisão Principal: Vasco-SE tabela [5, 3, 1, 1, 8, 4] jogos [10, 7, 2, 1, 24, 11] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase regional / Divisão Principal: Cotinguiba tabela [5, 3, 0, 2, 11, 14] jogos [10, 4, 1, 5, 25, 30] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase regional / Divisão Principal: Pirambu tabela [5, 2, 0, 3, 13, 11] jogos [10, 3, 2, 5, 21, 20] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase regional / Divisão Principal: Paulistano-SE tabela [5, 2, 0, 3, 14, 16] jogos [10, 3, 0, 7, 26, 32] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase regional / Divisão Principal: Palestra-SE tabela [5, 0, 1, 4, 9, 17] jogos [10, 3, 1, 6, 18, 29] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase regional / -: Sergipe tabela [12, 9, 2, 1, 31, 17] jogos [12, 8, 2, 2, 31, 17] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase regional / -: Palestra-SE tabela [10, 2, 1, 7, 18, 29] jogos [10, 3, 1, 6, 18, 29] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palestra
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Socialista
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Palestra — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palestra-SE)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-SE)
- Socialista — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Socialista)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 3 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 5 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Sergipe 6-1 Vasco-SE

### 1946

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palestra
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Branco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Palestra — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palestra-SE)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-SE)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Rio Branco — clube que o ogol não tem; entra só pela RSSSF
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 1 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Ipiranga (Maruim) 6-1 Rio Branco-SE

### 1947

- tabela publicada x jogos — Fase regional / -: Pirambu tabela [12, 7, 4, 1, 26, 24] jogos [10, 4, 4, 2, 26, 24] — a tabela conta 12 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase regional / -: Sergipe tabela [11, 5, 1, 5, 31, 25] jogos [11, 6, 1, 4, 31, 25] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase regional / -: Paulistano-SE tabela [11, 3, 3, 5, 20, 23] jogos [9, 3, 3, 3, 20, 23] — a tabela conta 11 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase regional / -: Atlântico-SE tabela [11, 1, 3, 7, 17, 41] jogos [8, 1, 2, 5, 14, 29] — a tabela conta 11 jogos e as fontes trazem 8
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atlântico
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palestra
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Atlântico — clube que o ogol não tem; entra só pela RSSSF
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Palestra — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palestra-SE)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-SE)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 2 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1948

- tabela publicada x jogos — Fase regional / -: Vasco-SE tabela [11, 8, 2, 1, 38, 24] jogos [11, 7, 2, 2, 38, 24] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase regional / -: Sergipe tabela [11, 5, 2, 4, 26, 17] jogos [11, 6, 2, 3, 26, 17] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atlântico
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palestra
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Branco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Socialista
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Atlântico — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Atlântico-SE)
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Palestra — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palestra-SE)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-SE)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Rio Branco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Branco-SE)
- Socialista — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Socialista)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 2 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 3 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Rio Branco-SE 1-1 Ipiranga (Maruim)

### 1949

- tabela publicada x jogos — Fase regional / -: Palestra-SE tabela [12, 8, 2, 2, 24, 10] jogos [9, 7, 1, 1, 24, 10] — a tabela conta 12 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase regional / -: Sergipe tabela [12, 8, 1, 3, 20, 19] jogos [10, 4, 1, 5, 20, 19] — a tabela conta 12 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase regional / -: Pirambu tabela [11, 6, 2, 3, 25, 18] jogos [11, 5, 2, 4, 25, 18] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase regional / -: Vasco-SE tabela [12, 5, 3, 4, 20, 29] jogos [11, 2, 4, 5, 20, 29] — a tabela conta 12 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase regional / -: Paulistano-SE tabela [11, 4, 3, 4, 18, 16] jogos [9, 3, 2, 4, 18, 16] — a tabela conta 11 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase regional / -: Atlântico-SE tabela [12, 4, 1, 7, 9, 35] jogos [11, 2, 1, 8, 9, 35] — a tabela conta 12 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase regional / -: Confiança tabela [12, 0, 0, 12, 28, 17] jogos [11, 7, 1, 3, 28, 17] — a tabela conta 12 jogos e as fontes trazem 11
- jogo anulado ou cancelado fica de fora: Paulistano - Olímpico (1949-10-02) [postponed, then cancelled]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atlântico
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palestra
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Passagem
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Branco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Socialista
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Atlântico — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Atlântico-SE)
- Palestra — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palestra-SE)
- Passagem — clube que o ogol não tem; entra só pela RSSSF
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-SE)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Rio Branco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Branco-SE)
- Socialista — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Socialista)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 4 datas corrigidas (datas_corrigidas.csv; ex.: Palestra-SE x Passagem 1949-05-07 -> 1950-05-07, página da RSSSF ("[May 07, 14 and 21, 1950]" e "Leg 4 [May 28]") e Futebol Nacional: as finais de 1949 foram em 1950)
- 1 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Ipiranga (Maruim) 2-5 Passagem
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Palestra-SE

### 1950

- jogo anulado ou cancelado fica de fora: Cotinguiba - Sergipe (1950-07-02) [postponed, then cancelled]
- jogo anulado ou cancelado fica de fora: Vasco - Cotinguiba (1950-08-20) [postponed, then cancelled]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palestra
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Passagem
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Branco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Socialista
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Palestra — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palestra-SE)
- Passagem — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Passagem)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-SE)
- Rio Branco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Branco-SE)
- Socialista — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Socialista)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 3 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Riachuelo-SE 2-1 Passagem

### 1951

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atlético
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palestra
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Passagem
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Branco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Socialista
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Atlético — clube que o ogol não tem; entra só pela RSSSF
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Palestra — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palestra-SE)
- Passagem — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Passagem)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-SE)
- Rio Branco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Branco-SE)
- Socialista — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Socialista)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 2 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Passagem 5-1 Ipiranga (Maruim)
- vice pela Wikipédia: Passagem (Wikipédia e Futebol Nacional (Passagem, campeão do interior); o 2º da tabela é o Olímpico)

### 1952

- tabela publicada x jogos — Fase regional / -: Cotinguiba tabela [14, 9, 2, 3, 39, 24] jogos [13, 8, 2, 3, 39, 24] — a tabela conta 14 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase regional / -: Confiança tabela [14, 6, 5, 3, 26, 13] jogos [13, 6, 4, 3, 26, 13] — a tabela conta 14 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase regional / -: Sergipe tabela [13, 4, 7, 2, 21, 15] jogos [12, 4, 7, 1, 21, 15] — a tabela conta 13 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase regional / -: Palestra-SE tabela [13, 4, 5, 4, 21, 24] jogos [12, 4, 4, 4, 21, 24] — a tabela conta 13 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase regional / -: Paulistano-SE tabela [12, 3, 6, 3, 14, 15] jogos [11, 3, 5, 3, 14, 15] — a tabela conta 12 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase regional / -: Pirambu tabela [14, 3, 5, 6, 17, 24] jogos [12, 2, 4, 6, 17, 24] — a tabela conta 14 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase regional / -: Atlético-SE tabela [12, 1, 0, 11, 14, 57] jogos [11, 1, 0, 10, 14, 57] — a tabela conta 12 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase regional / -: Cotinguiba tabela [14, 9, 2, 3, 39, 24] jogos [13, 8, 2, 3, 39, 24] — a tabela conta 14 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase regional / -: Confiança tabela [14, 6, 5, 3, 26, 13] jogos [13, 6, 4, 3, 26, 13] — a tabela conta 14 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase regional / -: Sergipe tabela [13, 4, 7, 2, 21, 15] jogos [12, 4, 7, 1, 21, 15] — a tabela conta 13 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase regional / -: Palestra-SE tabela [13, 4, 5, 4, 21, 24] jogos [12, 4, 4, 4, 21, 24] — a tabela conta 13 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase regional / -: Paulistano-SE tabela [12, 3, 6, 3, 14, 15] jogos [11, 3, 5, 3, 14, 15] — a tabela conta 12 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase regional / -: Pirambu tabela [14, 3, 5, 6, 17, 24] jogos [12, 2, 4, 6, 17, 24] — a tabela conta 14 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase regional / -: Atlético-SE tabela [12, 1, 0, 11, 14, 57] jogos [11, 1, 0, 10, 14, 57] — a tabela conta 12 jogos e as fontes trazem 11
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atlético
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palestra
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Passagem
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Atlético — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Atlético-SE)
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Palestra — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palestra-SE)
- Passagem — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Passagem)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-SE)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 2 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 2 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Passagem 2-1 Riachuelo-SE

### 1953

- tabela publicada x jogos — Fase regional / Divisão Principal: Sergipe tabela [7, 4, 3, 0, 15, 5] jogos [14, 7, 5, 2, 28, 15] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Vasco-SE tabela [7, 4, 2, 1, 22, 10] jogos [14, 9, 3, 2, 39, 20] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Confiança tabela [7, 4, 1, 2, 21, 8] jogos [14, 8, 3, 3, 35, 11] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Cotinguiba tabela [7, 3, 3, 1, 27, 10] jogos [14, 5, 4, 5, 37, 22] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Pirambu tabela [7, 3, 1, 3, 15, 15] jogos [14, 8, 1, 5, 30, 22] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Atlético-SE tabela [7, 2, 0, 5, 6, 35] jogos [14, 3, 0, 11, 14, 61] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Paulistano-SE tabela [7, 1, 2, 4, 8, 14] jogos [14, 4, 3, 7, 15, 20] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Palestra-SE tabela [7, 1, 0, 6, 4, 21] jogos [14, 2, 1, 11, 12, 39] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Vasco-SE tabela [7, 5, 1, 1, 17, 10] jogos [14, 9, 3, 2, 39, 20] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Pirambu tabela [7, 5, 0, 2, 15, 7] jogos [14, 8, 1, 5, 30, 22] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Confiança tabela [7, 4, 2, 1, 14, 3] jogos [14, 8, 3, 3, 35, 11] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Sergipe tabela [7, 3, 2, 2, 13, 10] jogos [14, 7, 5, 2, 28, 15] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Paulistano-SE tabela [7, 3, 1, 3, 7, 6] jogos [14, 4, 3, 7, 15, 20] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Cotinguiba tabela [7, 2, 1, 4, 10, 12] jogos [14, 5, 4, 5, 37, 22] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Palestra-SE tabela [7, 1, 1, 5, 8, 18] jogos [14, 2, 1, 11, 12, 39] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Atlético-SE tabela [7, 1, 0, 6, 8, 26] jogos [14, 3, 0, 11, 14, 61] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Vasco-SE tabela [7, 5, 1, 1, 17, 10] jogos [14, 9, 3, 2, 39, 20] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Pirambu tabela [7, 5, 0, 2, 15, 7] jogos [14, 8, 1, 5, 30, 22] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Confiança tabela [7, 4, 2, 1, 14, 3] jogos [14, 8, 3, 3, 35, 11] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Sergipe tabela [7, 3, 2, 2, 13, 10] jogos [14, 7, 5, 2, 28, 15] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Paulistano-SE tabela [7, 3, 1, 3, 7, 6] jogos [14, 4, 3, 7, 15, 20] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Cotinguiba tabela [7, 2, 1, 4, 10, 12] jogos [14, 5, 4, 5, 37, 22] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Palestra-SE tabela [7, 1, 1, 5, 8, 18] jogos [14, 2, 1, 11, 12, 39] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Atlético-SE tabela [7, 1, 0, 6, 8, 26] jogos [14, 3, 0, 11, 14, 61] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / COUNTRYSIDE DIVISION - NORTHERN ZONE: Passagem tabela [3, 2, 0, 1, 6, 2] jogos [2, 2, 0, 0, 6, 2] — a tabela conta 3 jogos e as fontes trazem 2
- tabela publicada x jogos — Fase regional / COUNTRYSIDE DIVISION - NORTHERN ZONE: Propriá tabela [4, 2, 0, 2, 4, 4] jogos [3, 1, 0, 2, 4, 4] — a tabela conta 4 jogos e as fontes trazem 3
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): ADM
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atlético
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palestra
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Passagem
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- ADM — clube que o ogol não tem; entra só pela RSSSF
- Atlético — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Atlético-SE)
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Palestra — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palestra-SE)
- Passagem — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Passagem)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-SE)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 3 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 2 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Sergipe 0-1 Vasco-SE

### 1954

- tabela publicada x jogos — Fase regional / Divisão Principal: Confiança tabela [7, 4, 2, 1, 14, 7] jogos [10, 5, 4, 1, 20, 8] — a tabela conta 7 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase regional / Divisão Principal: Paulistano-SE tabela [7, 4, 2, 1, 10, 6] jogos [7, 3, 2, 2, 10, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase regional / Divisão Principal: Sergipe tabela [7, 4, 2, 1, 11, 8] jogos [7, 2, 3, 2, 13, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase regional / Divisão Principal: Vasco-SE tabela [7, 4, 1, 2, 14, 9] jogos [8, 3, 1, 4, 17, 16] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase regional / Divisão Principal: Pirambu tabela [6, 3, 1, 2, 13, 10] jogos [10, 4, 3, 3, 18, 15] — a tabela conta 6 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase regional / Divisão Principal: Cotinguiba tabela [6, 2, 0, 4, 14, 11] jogos [7, 3, 2, 2, 17, 13] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase regional / Divisão Principal: Palestra-SE tabela [7, 1, 0, 6, 9, 19] jogos [8, 2, 1, 5, 12, 21] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase regional / Divisão Principal: Atlético-SE tabela [7, 1, 0, 6, 7, 22] jogos [5, 1, 0, 4, 7, 22] — a tabela conta 7 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase regional / Divisão Principal: Confiança tabela [7, 4, 2, 1, 14, 7] jogos [7, 3, 3, 1, 14, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase regional / Divisão Principal: Paulistano-SE tabela [7, 4, 2, 1, 10, 6] jogos [6, 3, 2, 1, 10, 6] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase regional / Divisão Principal: Sergipe tabela [7, 4, 2, 1, 11, 8] jogos [5, 2, 2, 1, 11, 8] — a tabela conta 7 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase regional / Divisão Principal: Vasco-SE tabela [7, 4, 1, 2, 14, 9] jogos [6, 3, 1, 2, 14, 9] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase regional / Divisão Principal: Cotinguiba tabela [6, 2, 0, 4, 14, 11] jogos [5, 2, 1, 2, 14, 11] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase regional / Divisão Principal: Palestra-SE tabela [7, 1, 0, 6, 9, 19] jogos [6, 1, 0, 5, 9, 19] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase regional / Divisão Principal: Atlético-SE tabela [7, 1, 0, 6, 7, 22] jogos [5, 1, 0, 4, 7, 22] — a tabela conta 7 jogos e as fontes trazem 5
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atlético
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palestra
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Passagem
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Atlético — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Atlético-SE)
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Palestra — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palestra-SE)
- Passagem — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Passagem)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-SE)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 2 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 5 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Paulistano-SE 1-1 Confiança
- vice pela Wikipédia: Passagem (Wikipédia e Futebol Nacional (Passagem, campeão do interior; a página junta a final estadual à do interior); o 2º da tabela é o Olímpico)

### 1955

- sem ocorrências

### 1956

- tabela publicada x jogos — Fase regional / Divisão Principal: Sergipe tabela [7, 6, 1, 0, 20, 5] jogos [14, 10, 2, 2, 29, 9] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Pirambu tabela [7, 5, 1, 1, 17, 11] jogos [13, 9, 2, 2, 37, 17] — a tabela conta 7 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase regional / Divisão Principal: Palestra-SE tabela [7, 4, 1, 2, 10, 12] jogos [12, 6, 2, 4, 19, 23] — a tabela conta 7 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase regional / Divisão Principal: Paulistano-SE tabela [7, 3, 2, 2, 13, 7] jogos [14, 9, 3, 2, 27, 10] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Cotinguiba tabela [7, 2, 0, 5, 14, 16] jogos [11, 4, 0, 7, 26, 22] — a tabela conta 7 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase regional / Divisão Principal: Vasco-SE tabela [6, 1, 2, 3, 7, 12] jogos [12, 2, 2, 8, 14, 26] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase regional / Divisão Principal: Madureira-SE tabela [7, 1, 1, 5, 5, 14] jogos [13, 3, 3, 7, 11, 22] — a tabela conta 7 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase regional / Divisão Principal: Atlético-SE tabela [6, 1, 0, 5, 7, 16] jogos [13, 1, 0, 12, 12, 46] — a tabela conta 6 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase regional / Divisão Principal: Paulistano-SE tabela [7, 6, 1, 0, 14, 3] jogos [14, 9, 3, 2, 27, 10] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Pirambu tabela [6, 4, 1, 1, 20, 6] jogos [13, 9, 2, 2, 37, 17] — a tabela conta 6 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase regional / Divisão Principal: Sergipe tabela [7, 4, 1, 2, 9, 4] jogos [14, 10, 2, 2, 29, 9] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase regional / Divisão Principal: Madureira-SE tabela [6, 2, 2, 2, 6, 8] jogos [13, 3, 3, 7, 11, 22] — a tabela conta 6 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase regional / Divisão Principal: Cotinguiba tabela [5, 2, 1, 2, 12, 6] jogos [11, 4, 0, 7, 26, 22] — a tabela conta 5 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase regional / Divisão Principal: Palestra-SE tabela [5, 2, 1, 2, 9, 11] jogos [12, 6, 2, 4, 19, 23] — a tabela conta 5 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase regional / Divisão Principal: Vasco-SE tabela [7, 1, 1, 5, 7, 14] jogos [12, 2, 2, 8, 14, 26] — a tabela conta 7 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase regional / Divisão Principal: Atlético-SE tabela [7, 0, 0, 7, 5, 30] jogos [13, 1, 0, 12, 12, 46] — a tabela conta 7 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase regional / -: Cotinguiba tabela [12, 4, 1, 7, 26, 22] jogos [11, 4, 0, 7, 26, 22] — a tabela conta 12 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase regional / -: Vasco-SE tabela [13, 2, 3, 8, 14, 26] jogos [12, 2, 2, 8, 14, 26] — a tabela conta 13 jogos e as fontes trazem 12
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atlético
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasiliense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Madureira
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palestra
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Passagem
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Branco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Atlético — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Atlético-SE)
- Brasiliense — clube que o ogol não tem; entra só pela RSSSF
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Madureira — clube que o ogol não tem; entra só pela RSSSF
- Palestra — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palestra-SE)
- Passagem — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Passagem)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-SE)
- Rio Branco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Branco-SE)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 2 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 5 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Paulistano-SE 2-1 Sergipe
- campeão pela lista oficial, Santa Cruz (Estância); o 1º pela soma dos jogos da última fase é Paulistano-SE (desempate, jogo extra ou pontos tirados fora de campo)

### 1957

- tabela publicada x jogos — Fase regional / -: Cotinguiba tabela [14, 8, 4, 2, 40, 20] jogos [17, 8, 5, 4, 41, 29] — a tabela conta 14 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase regional / -: Sergipe tabela [10, 2, 5, 3, 12, 23] jogos [9, 2, 4, 3, 12, 23] — a tabela conta 10 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase regional / -: Palestra-SE tabela [11, 1, 3, 7, 8, 25] jogos [10, 1, 2, 7, 8, 25] — a tabela conta 11 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase regional / -: Sergipe tabela [10, 2, 5, 3, 12, 23] jogos [9, 2, 4, 3, 12, 23] — a tabela conta 10 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase regional / -: Palestra-SE tabela [11, 1, 3, 7, 8, 25] jogos [10, 1, 2, 7, 8, 25] — a tabela conta 11 jogos e as fontes trazem 10
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atlético
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Madureira
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palestra
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Passagem
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Branco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Atlético — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Atlético-SE)
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Madureira — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Madureira-SE)
- Palestra — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palestra-SE)
- Passagem — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Passagem)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-SE)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Rio Branco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Branco-SE)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 2 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 1 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Propriá 0-2 Santa Cruz (Estância)
- campeão pela lista oficial, Santa Cruz (Estância); o 1º pela soma dos jogos da última fase é Cotinguiba (desempate, jogo extra ou pontos tirados fora de campo)

### 1958

- tabela publicada x jogos — Fase regional / Divisão Principal: Vasco-SE tabela [3, 1, 2, 0, 2, 1] jogos [2, 1, 1, 0, 2, 1] — a tabela conta 3 jogos e as fontes trazem 2
- tabela publicada x jogos — Fase regional / Divisão Principal: Madureira-SE tabela [5, 1, 1, 3, 2, 8] jogos [3, 0, 0, 3, 2, 8] — a tabela conta 5 jogos e as fontes trazem 3
- tabela publicada x jogos — Fase regional / Divisão Principal: Atlético-SE tabela [4, 0, 1, 3, 0, 5] jogos [3, 0, 1, 2, 0, 5] — a tabela conta 4 jogos e as fontes trazem 3
- tabela publicada x jogos — Fase regional / Divisão Principal: Paulistano-SE tabela [7, 5, 1, 1, 19, 11] jogos [13, 9, 2, 2, 30, 17] — a tabela conta 7 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase regional / Divisão Principal: Cotinguiba tabela [5, 4, 0, 1, 13, 6] jogos [9, 5, 0, 4, 19, 12] — a tabela conta 5 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase regional / Divisão Principal: Confiança tabela [7, 2, 4, 1, 7, 4] jogos [15, 7, 7, 1, 23, 8] — a tabela conta 7 jogos e as fontes trazem 15
- tabela publicada x jogos — Fase regional / Divisão Principal: Vasco-SE tabela [6, 3, 1, 2, 10, 6] jogos [8, 4, 2, 2, 12, 7] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase regional / Divisão Principal: Pirambu tabela [5, 3, 1, 1, 10, 8] jogos [9, 6, 1, 2, 20, 13] — a tabela conta 5 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase regional / Divisão Principal: Madureira-SE tabela [4, 2, 0, 2, 7, 6] jogos [7, 2, 0, 5, 9, 14] — a tabela conta 4 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase regional / Divisão Principal: Sergipe tabela [5, 1, 2, 2, 10, 12] jogos [8, 2, 2, 4, 16, 21] — a tabela conta 5 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase regional / Divisão Principal: Palestra-SE tabela [7, 1, 1, 5, 9, 17] jogos [10, 1, 1, 8, 14, 31] — a tabela conta 7 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase regional / Divisão Principal: Atlético-SE tabela [6, 0, 0, 6, 1, 16] jogos [9, 0, 1, 8, 1, 21] — a tabela conta 6 jogos e as fontes trazem 9
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atlético
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Madureira
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palestra
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Atlético — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Atlético-SE)
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Madureira — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Madureira-SE)
- Palestra — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palestra-SE)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-SE)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 3 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 3 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Paulistano-SE 2-1 Confiança
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Santa Cruz (Estância)

### 1959

- tabela publicada x jogos — Fase final / -: Santa Cruz (Estância) tabela [13, 10, 1, 2, 35, 11] jogos [14, 11, 1, 2, 40, 11] — a tabela conta 13 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase final / -: Pirambu tabela [13, 6, 3, 4, 23, 25] jogos [21, 11, 3, 7, 37, 38] — a tabela conta 13 jogos e as fontes trazem 21
- tabela publicada x jogos — Fase final / -: Confiança tabela [13, 5, 3, 5, 21, 21] jogos [21, 12, 4, 5, 36, 26] — a tabela conta 13 jogos e as fontes trazem 21
- tabela publicada x jogos — Fase final / -: Sergipe tabela [12, 6, 0, 6, 13, 18] jogos [22, 10, 2, 10, 33, 35] — a tabela conta 12 jogos e as fontes trazem 22
- tabela publicada x jogos — Fase final / -: Cotinguiba tabela [11, 3, 3, 5, 15, 17] jogos [19, 9, 3, 7, 42, 37] — a tabela conta 11 jogos e as fontes trazem 19
- tabela publicada x jogos — Fase final / -: Itabaiana tabela [10, 4, 0, 6, 16, 27] jogos [14, 6, 2, 6, 24, 33] — a tabela conta 10 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase final / -: Paulistano-SE tabela [11, 0, 5, 6, 9, 18] jogos [19, 4, 5, 10, 20, 31] — a tabela conta 11 jogos e as fontes trazem 19
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): ADM
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Arauá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Atlético
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Brasiliense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cantagalo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Madureira
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Palestra
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Rio Branco
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- ADM — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (ADM)
- Arauá — clube que o ogol não tem; entra só pela RSSSF
- Atlético — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Atlético-SE)
- Brasiliense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Brasiliense-SE)
- Cantagalo — clube que o ogol não tem; entra só pela RSSSF
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Madureira — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Madureira-SE)
- Palestra — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Palestra-SE)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-SE)
- Rio Branco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Rio Branco-SE)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- campeão pela lista oficial, Santa Cruz (Estância); o 1º pela soma dos jogos da última fase é Confiança (desempate, jogo extra ou pontos tirados fora de campo)
- vice pela Wikipédia: Pirambu (Wikipédia e Futebol Nacional (Olímpico); o 2º da tabela é o Confiança)

### 1960

- tabela publicada x jogos — 2º Turno / -: Confiança tabela [9, 6, 1, 2, 21, 7] jogos [8, 5, 1, 2, 21, 7] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — 2º Turno / -: Vasco-SE tabela [8, 5, 1, 2, 11, 4] jogos [7, 5, 1, 1, 11, 4] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase final / -: Confiança tabela [18, 10, 2, 6, 36, 19] jogos [17, 9, 2, 6, 36, 19] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase final / -: Vasco-SE tabela [16, 9, 3, 4, 27, 19] jogos [15, 9, 3, 3, 27, 19] — a tabela conta 16 jogos e as fontes trazem 15
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-SE)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 4 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1961

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paulistano
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Paulistano — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paulistano-SE)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 3 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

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

- jogos do Futebol Nacional (92): a RSSSF Brasil não tem a página; o Futebol Nacional tem 92 jogos com placar
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Sergipe 1-1 Socialista (1968-06-09) [Cancelado] [Partida cancelada por falta de energia]
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Propriá
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Socialista
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Socialista — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Socialista)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)

### 1969

- jogos do Futebol Nacional (87): a RSSSF Brasil não tem a página; o Futebol Nacional tem 87 jogos com placar
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Propriá
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Socialista
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Socialista — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Socialista)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- vencedor da final pelos jogos (Sergipe) diferente do campeão oficial (Itabaiana); fica o oficial

### 1970

- jogos do Futebol Nacional (65): a RSSSF Brasil não tem a página; o Futebol Nacional tem 63 jogos com placar
- jogo cancelado ou anulado fica de fora (Futebol Nacional): América - Cotinguiba (1970-09-23) [Cancelado]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Confiança - América (1970-09-27) [Cancelado]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Lagarto EC - Itabaiana (1970-09-27) [Cancelado]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Itabaiana - Confiança (1970-10-04) [Cancelado]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Cotinguiba - Sergipe (1970-10-04) [Cancelado]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): América - Lagarto EC (1970-10-11) [Cancelado]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Sergipe - Confiança (1970-10-11) [Cancelado]
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Propriá
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)

### 1971

- jogos do Futebol Nacional (142): a RSSSF Brasil não tem a página; o Futebol Nacional tem 131 jogos com placar
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Confiança - Lagarto EC (1972-03-02) [Cancelado] [Partida cancelada pela FSD]
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Propriá
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Socialista
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Vasco
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Socialista — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Socialista)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)

### 1972

- tabela publicada x jogos — Fase final / -: Lagarto EC tabela [5, 4, 1, 0, 13, 5] jogos [8, 5, 1, 2, 17, 11] — a tabela conta 5 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: Sergipe tabela [5, 3, 0, 2, 10, 4] jogos [8, 5, 0, 3, 16, 8] — a tabela conta 5 jogos e as fontes trazem 8
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 83 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Pirambu 1-1 Vasco-SE
- vencedor da final pelos jogos (Lagarto EC) diferente do campeão oficial (Sergipe); fica o oficial

### 1973

- tabela publicada x jogos — 1º Turno / -: Itabaiana tabela [5, 3, 2, 0, 9, 3] jogos [25, 12, 8, 5, 34, 17] — a tabela conta 5 jogos e as fontes trazem 25
- tabela publicada x jogos — 1º Turno / -: América-SE tabela [5, 2, 2, 1, 8, 7] jogos [20, 6, 9, 5, 17, 14] — a tabela conta 5 jogos e as fontes trazem 20
- tabela publicada x jogos — 1º Turno / -: Sergipe tabela [5, 2, 2, 1, 4, 3] jogos [23, 12, 7, 4, 28, 12] — a tabela conta 5 jogos e as fontes trazem 23
- tabela publicada x jogos — 1º Turno / -: Lagarto EC tabela [5, 2, 1, 2, 7, 7] jogos [20, 8, 3, 9, 22, 26] — a tabela conta 5 jogos e as fontes trazem 20
- tabela publicada x jogos — 1º Turno / -: Vasco-SE tabela [5, 2, 0, 3, 9, 10] jogos [20, 9, 5, 6, 27, 19] — a tabela conta 5 jogos e as fontes trazem 20
- tabela publicada x jogos — 1º Turno / -: Confiança tabela [5, 0, 1, 4, 6, 13] jogos [18, 5, 4, 9, 21, 27] — a tabela conta 5 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: Vasco-SE tabela [5, 3, 2, 0, 4, 1] jogos [20, 9, 5, 6, 27, 19] — a tabela conta 5 jogos e as fontes trazem 20
- tabela publicada x jogos — 2º Turno / -: Sergipe tabela [5, 3, 1, 1, 6, 2] jogos [23, 12, 7, 4, 28, 12] — a tabela conta 5 jogos e as fontes trazem 23
- tabela publicada x jogos — 2º Turno / -: Itabaiana tabela [5, 2, 2, 1, 7, 3] jogos [25, 12, 8, 5, 34, 17] — a tabela conta 5 jogos e as fontes trazem 25
- tabela publicada x jogos — 2º Turno / -: América-SE tabela [5, 1, 2, 2, 3, 4] jogos [20, 6, 9, 5, 17, 14] — a tabela conta 5 jogos e as fontes trazem 20
- tabela publicada x jogos — 2º Turno / -: Confiança tabela [5, 1, 1, 3, 2, 4] jogos [18, 5, 4, 9, 21, 27] — a tabela conta 5 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: Lagarto EC tabela [5, 1, 0, 4, 1, 9] jogos [20, 8, 3, 9, 22, 26] — a tabela conta 5 jogos e as fontes trazem 20
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 79 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 1 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Vasco-SE 1-0 Confiança
- vencedor da final pelos jogos (Sergipe) diferente do campeão oficial (Itabaiana); fica o oficial

### 1974

- tabela publicada x jogos — Primeira fase / -: Lagarto EC tabela [11, 5, 2, 4, 17, 14] jogos [11, 4, 3, 4, 17, 14] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Pirambu tabela [11, 1, 1, 9, 8, 19] jogos [11, 1, 2, 8, 8, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Lagarto EC tabela [21, 7, 4, 10, 27, 34] jogos [21, 6, 5, 10, 27, 34] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Pirambu tabela [11, 1, 1, 9, 8, 19] jogos [11, 1, 2, 8, 8, 19] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)

### 1975

- tabela publicada x jogos — 1º Turno / -: Itabaiana tabela [11, 3, 5, 3, 11, 8] jogos [12, 4, 5, 3, 13, 8] — a tabela conta 11 jogos e as fontes trazem 12
- tabela publicada x jogos — 1º Turno / -: Estanciano tabela [11, 4, 3, 4, 15, 11] jogos [12, 4, 3, 5, 15, 13] — a tabela conta 11 jogos e as fontes trazem 12
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)

### 1976

- tabela publicada x jogos — 1º Turno / -: Vasco-SE tabela [11, 7, 2, 2, 19, 7] jogos [11, 6, 3, 2, 19, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Pirambu tabela [11, 3, 2, 6, 15, 19] jogos [11, 3, 3, 5, 15, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Confiança tabela [5, 4, 1, 0, 14, 1] jogos [6, 5, 1, 0, 16, 1] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — 3º Turno / -: Cotinguiba tabela [5, 2, 0, 3, 7, 6] jogos [6, 2, 0, 4, 7, 8] — a tabela conta 5 jogos e as fontes trazem 6
- jogo anulado ou cancelado fica de fora: Olímpico 0-0 Cotinguiba (1976-04-03) [annulled and rescheduled to May 23]
- jogo anulado ou cancelado fica de fora: Estanciano - América (1976-05-09) [postponed due to lack of police, then cancelled]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- vice pela Wikipédia: Cotinguiba (Wikipédia e Futebol Nacional (Cotinguiba); o 2º da tabela é o Itabaiana)

### 1977

- tabela publicada x jogos — 4º Turno - Segunda fase / -: Cotinguiba tabela [3, 2, 0, 1, 4, 1] jogos [3, 2, 1, 0, 4, 1] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 4º Turno - Segunda fase / -: Sergipe tabela [3, 2, 0, 1, 4, 4] jogos [3, 1, 1, 1, 4, 4] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- vice pela Wikipédia: Sergipe (Wikipédia e Futebol Nacional (Sergipe); o 2º da tabela é o Cotinguiba)

### 1978

- tabela publicada x jogos — 1º Turno / -: Vasco-SE tabela [3, 2, 0, 1, 4, 1] jogos [45, 23, 10, 12, 67, 44] — a tabela conta 3 jogos e as fontes trazem 45
- tabela publicada x jogos — 1º Turno / -: Confiança tabela [3, 1, 1, 1, 3, 3] jogos [40, 21, 5, 14, 57, 45] — a tabela conta 3 jogos e as fontes trazem 40
- tabela publicada x jogos — 1º Turno / -: Itabaiana tabela [3, 1, 1, 1, 2, 3] jogos [53, 27, 18, 8, 69, 32] — a tabela conta 3 jogos e as fontes trazem 53
- tabela publicada x jogos — 1º Turno / -: Sergipe tabela [3, 0, 2, 1, 1, 3] jogos [53, 27, 14, 12, 92, 41] — a tabela conta 3 jogos e as fontes trazem 53
- tabela publicada x jogos — 2º Turno / -: Itabaiana tabela [8, 5, 3, 0, 11, 3] jogos [11, 5, 5, 1, 12, 5] — a tabela conta 8 jogos e as fontes trazem 11
- tabela publicada x jogos — 2º Turno / -: Sergipe tabela [8, 5, 2, 1, 16, 6] jogos [11, 6, 4, 1, 19, 8] — a tabela conta 8 jogos e as fontes trazem 11
- tabela publicada x jogos — 2º Turno / -: Vasco-SE tabela [8, 4, 3, 1, 15, 9] jogos [11, 5, 4, 2, 17, 10] — a tabela conta 8 jogos e as fontes trazem 11
- tabela publicada x jogos — 2º Turno / -: Lagarto EC tabela [8, 4, 1, 3, 6, 8] jogos [11, 5, 2, 4, 8, 11] — a tabela conta 8 jogos e as fontes trazem 11
- tabela publicada x jogos — 2º Turno / -: Sergipe tabela [3, 1, 2, 0, 3, 2] jogos [53, 27, 14, 12, 92, 41] — a tabela conta 3 jogos e as fontes trazem 53
- tabela publicada x jogos — 2º Turno / -: Vasco-SE tabela [3, 1, 1, 1, 2, 1] jogos [45, 23, 10, 12, 67, 44] — a tabela conta 3 jogos e as fontes trazem 45
- tabela publicada x jogos — 2º Turno / -: Lagarto EC tabela [3, 1, 1, 1, 2, 3] jogos [33, 11, 7, 15, 30, 37] — a tabela conta 3 jogos e as fontes trazem 33
- tabela publicada x jogos — 2º Turno / -: Itabaiana tabela [3, 0, 2, 1, 1, 2] jogos [53, 27, 18, 8, 69, 32] — a tabela conta 3 jogos e as fontes trazem 53
- tabela publicada x jogos — 2º Turno / -: Sergipe tabela [22, 12, 7, 3, 35, 13] jogos [23, 13, 7, 3, 38, 13] — a tabela conta 22 jogos e as fontes trazem 23
- tabela publicada x jogos — 2º Turno / -: Vasco-SE tabela [22, 12, 6, 4, 34, 16] jogos [23, 13, 5, 5, 36, 17] — a tabela conta 22 jogos e as fontes trazem 23
- tabela publicada x jogos — 2º Turno / -: Lagarto EC tabela [19, 6, 5, 8, 16, 21] jogos [19, 7, 4, 8, 16, 20] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Propriá tabela [16, 4, 4, 8, 13, 18] jogos [16, 4, 3, 9, 12, 18] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Pirambu tabela [16, 3, 4, 9, 13, 32] jogos [16, 3, 4, 9, 13, 34] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Santa Cruz (Estância) tabela [16, 0, 7, 9, 7, 19] jogos [16, 0, 6, 10, 7, 21] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Sergipe tabela [7, 6, 0, 1, 18, 2] jogos [10, 8, 1, 1, 21, 2] — a tabela conta 7 jogos e as fontes trazem 10
- tabela publicada x jogos — 3º Turno / -: Vasco-SE tabela [7, 5, 1, 1, 15, 6] jogos [10, 5, 1, 4, 16, 12] — a tabela conta 7 jogos e as fontes trazem 10
- tabela publicada x jogos — 3º Turno / -: Itabaiana tabela [7, 4, 1, 2, 14, 7] jogos [10, 6, 2, 2, 18, 8] — a tabela conta 7 jogos e as fontes trazem 10
- tabela publicada x jogos — 3º Turno / -: Confiança tabela [7, 4, 1, 2, 10, 8] jogos [10, 5, 1, 4, 14, 13] — a tabela conta 7 jogos e as fontes trazem 10
- tabela publicada x jogos — 3º Turno / -: Itabaiana tabela [3, 2, 1, 0, 4, 1] jogos [53, 27, 18, 8, 69, 32] — a tabela conta 3 jogos e as fontes trazem 53
- tabela publicada x jogos — 3º Turno / -: Sergipe tabela [3, 2, 1, 0, 4, 3] jogos [53, 27, 14, 12, 92, 41] — a tabela conta 3 jogos e as fontes trazem 53
- tabela publicada x jogos — 3º Turno / -: Confiança tabela [3, 1, 0, 2, 4, 5] jogos [40, 21, 5, 14, 57, 45] — a tabela conta 3 jogos e as fontes trazem 40
- tabela publicada x jogos — 3º Turno / -: Vasco-SE tabela [3, 0, 0, 3, 1, 6] jogos [45, 23, 10, 12, 67, 44] — a tabela conta 3 jogos e as fontes trazem 45
- tabela publicada x jogos — 4º Turno / -: Confiança tabela [7, 6, 1, 0, 19, 5] jogos [10, 6, 1, 3, 19, 10] — a tabela conta 7 jogos e as fontes trazem 10
- tabela publicada x jogos — 4º Turno / -: Vasco-SE tabela [7, 3, 3, 1, 11, 7] jogos [10, 5, 4, 1, 15, 9] — a tabela conta 7 jogos e as fontes trazem 10
- tabela publicada x jogos — 4º Turno / -: Sergipe tabela [7, 3, 2, 2, 18, 10] jogos [10, 4, 2, 4, 21, 14] — a tabela conta 7 jogos e as fontes trazem 10
- tabela publicada x jogos — 4º Turno / -: Itabaiana tabela [7, 3, 2, 2, 4, 3] jogos [10, 5, 3, 2, 10, 5] — a tabela conta 7 jogos e as fontes trazem 10
- tabela publicada x jogos — 4º Turno / -: Itabaiana tabela [3, 2, 1, 0, 6, 2] jogos [53, 27, 18, 8, 69, 32] — a tabela conta 3 jogos e as fontes trazem 53
- tabela publicada x jogos — 4º Turno / -: Vasco-SE tabela [3, 2, 1, 0, 4, 2] jogos [45, 23, 10, 12, 67, 44] — a tabela conta 3 jogos e as fontes trazem 45
- tabela publicada x jogos — 4º Turno / -: Sergipe tabela [3, 1, 0, 2, 3, 4] jogos [53, 27, 14, 12, 92, 41] — a tabela conta 3 jogos e as fontes trazem 53
- tabela publicada x jogos — 4º Turno / -: Confiança tabela [3, 0, 0, 3, 0, 5] jogos [40, 21, 5, 14, 57, 45] — a tabela conta 3 jogos e as fontes trazem 40
- tabela publicada x jogos — Fase final / -: Itabaiana tabela [50, 25, 17, 8, 64, 30] jogos [53, 27, 18, 8, 69, 32] — a tabela conta 50 jogos e as fontes trazem 53
- tabela publicada x jogos — Fase final / -: Sergipe tabela [50, 26, 13, 11, 87, 37] jogos [53, 27, 14, 12, 92, 41] — a tabela conta 50 jogos e as fontes trazem 53
- tabela publicada x jogos — Fase final / -: Vasco-SE tabela [43, 22, 11, 10, 65, 42] jogos [45, 23, 10, 12, 67, 44] — a tabela conta 43 jogos e as fontes trazem 45
- tabela publicada x jogos — Fase final / -: Lagarto EC tabela [33, 10, 9, 14, 30, 37] jogos [33, 11, 7, 15, 30, 37] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Propriá tabela [30, 9, 6, 15, 29, 45] jogos [30, 9, 5, 16, 28, 45] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Maruinense tabela [30, 4, 8, 18, 27, 67] jogos [30, 5, 7, 18, 28, 67] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Pirambu tabela [30, 3, 6, 21, 24, 68] jogos [30, 3, 6, 21, 24, 70] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Santa Cruz (Estância) tabela [16, 0, 7, 9, 7, 19] jogos [16, 0, 6, 10, 7, 21] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)

### 1979

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)

### 1980

- tabela publicada x jogos — 2º Turno / -: Vasco-SE tabela [11, 5, 3, 3, 15, 8] jogos [11, 6, 3, 2, 15, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Maruinense tabela [11, 1, 0, 10, 2, 37] jogos [11, 0, 0, 11, 2, 37] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Vasco-SE tabela [22, 11, 4, 7, 35, 17] jogos [22, 12, 4, 6, 35, 17] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Final / -: Maruinense tabela [22, 2, 2, 18, 6, 60] jogos [22, 1, 2, 19, 6, 60] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Vasco-SE tabela [29, 13, 6, 10, 38, 24] jogos [29, 14, 6, 9, 38, 24] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Maruinense tabela [22, 2, 2, 18, 6, 60] jogos [22, 1, 2, 19, 6, 60] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)

### 1981

- tabela publicada x jogos — 2º Turno - Segunda fase / -: Sergipe tabela [6, 5, 1, 0, 16, 6] jogos [12, 7, 3, 2, 24, 12] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Itabaiana tabela [6, 4, 1, 1, 11, 6] jogos [12, 8, 1, 3, 22, 12] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Cotinguiba tabela [6, 1, 1, 4, 5, 10] jogos [12, 1, 2, 9, 6, 22] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Itabaiana tabela [6, 4, 0, 2, 11, 6] jogos [12, 8, 1, 3, 22, 12] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Sergipe tabela [6, 2, 2, 2, 8, 6] jogos [12, 7, 3, 2, 24, 12] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Cotinguiba tabela [6, 0, 1, 5, 1, 12] jogos [12, 1, 2, 9, 6, 22] — a tabela conta 6 jogos e as fontes trazem 12
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)

### 1982

- tabela publicada x jogos — 3º Turno / -: Sergipe tabela [4, 2, 1, 1, 2, 3] jogos [7, 3, 2, 2, 5, 4] — a tabela conta 4 jogos e as fontes trazem 7
- tabela publicada x jogos — 3º Turno / -: Itabaiana tabela [4, 2, 1, 1, 6, 1] jogos [7, 3, 2, 2, 7, 4] — a tabela conta 4 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase final / -: Sergipe tabela [52, 24, 16, 12, 64, 38] jogos [53, 24, 17, 12, 65, 39] — a tabela conta 52 jogos e as fontes trazem 53
- tabela publicada x jogos — Fase final / -: Itabaiana tabela [49, 27, 11, 11, 61, 35] jogos [50, 27, 12, 11, 62, 36] — a tabela conta 49 jogos e as fontes trazem 50
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 9 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Sergipe 2-0 Confiança

### 1983

- tabela publicada x jogos — 2º Turno / -: Estanciano tabela [6, 4, 2, 0, 10, 4] jogos [7, 4, 3, 0, 10, 4] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno / -: Vasco-SE tabela [7, 2, 5, 0, 13, 7] jogos [7, 2, 4, 1, 13, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Sergipe tabela [6, 2, 2, 2, 7, 7] jogos [7, 2, 3, 2, 7, 7] — a tabela conta 6 jogos e as fontes trazem 7
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)

### 1984

- tabela publicada x jogos — 2º Turno / -: Santa Cruz (Estância) tabela [7, 4, 1, 2, 9, 5] jogos [7, 4, 1, 2, 9, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Santa Cruz (Estância) tabela [7, 4, 1, 2, 7, 6] jogos [7, 4, 1, 2, 7, 5] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- vencedor da final pelos jogos (Confiança) diferente do campeão oficial (Sergipe); fica o oficial

### 1985

- tabela publicada x jogos — 2º Turno - Segunda fase / -: Itabaiana tabela [6, 3, 3, 0, 6, 2] jogos [14, 7, 5, 2, 14, 9] — a tabela conta 6 jogos e as fontes trazem 14
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Sergipe tabela [6, 1, 3, 2, 4, 4] jogos [14, 5, 6, 3, 13, 9] — a tabela conta 6 jogos e as fontes trazem 14
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Vasco-SE tabela [6, 2, 1, 3, 6, 9] jogos [14, 5, 4, 5, 16, 15] — a tabela conta 6 jogos e as fontes trazem 14
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Santa Cruz (Estância) tabela [6, 1, 3, 2, 3, 4] jogos [14, 1, 7, 6, 5, 12] — a tabela conta 6 jogos e as fontes trazem 14
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Sergipe tabela [26, 11, 10, 5, 38, 17] jogos [28, 13, 10, 5, 40, 17] — a tabela conta 26 jogos e as fontes trazem 28
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Vasco-SE tabela [26, 11, 8, 7, 27, 21] jogos [27, 11, 8, 8, 27, 22] — a tabela conta 26 jogos e as fontes trazem 27
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Estanciano tabela [20, 4, 11, 5, 13, 17] jogos [21, 4, 11, 6, 13, 18] — a tabela conta 20 jogos e as fontes trazem 21
- tabela publicada x jogos — 2º Turno / -: Sergipe tabela [8, 4, 3, 1, 9, 5] jogos [14, 5, 6, 3, 13, 9] — a tabela conta 8 jogos e as fontes trazem 14
- tabela publicada x jogos — 2º Turno / -: Itabaiana tabela [8, 4, 2, 2, 8, 7] jogos [14, 7, 5, 2, 14, 9] — a tabela conta 8 jogos e as fontes trazem 14
- tabela publicada x jogos — 2º Turno / -: Vasco-SE tabela [8, 3, 3, 2, 10, 6] jogos [14, 5, 4, 5, 16, 15] — a tabela conta 8 jogos e as fontes trazem 14
- tabela publicada x jogos — 2º Turno / -: Santa Cruz (Estância) tabela [8, 0, 4, 4, 2, 8] jogos [14, 1, 7, 6, 5, 12] — a tabela conta 8 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase final / -: Sergipe tabela [34, 15, 13, 6, 47, 22] jogos [36, 17, 13, 6, 49, 22] — a tabela conta 34 jogos e as fontes trazem 36
- tabela publicada x jogos — Fase final / -: Vasco-SE tabela [34, 14, 11, 9, 37, 27] jogos [35, 14, 11, 10, 37, 28] — a tabela conta 34 jogos e as fontes trazem 35
- tabela publicada x jogos — Fase final / -: Estanciano tabela [28, 5, 15, 8, 17, 24] jogos [29, 5, 15, 9, 17, 25] — a tabela conta 28 jogos e as fontes trazem 29
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- campeão pela lista oficial, Sergipe; o 1º pela soma dos jogos da última fase é Itabaiana (desempate, jogo extra ou pontos tirados fora de campo)
- vice pela Wikipédia: Itabaiana (Wikipédia e a classificação final da página (Itabaiana); o 2º da tabela calculada é o Vasco)

### 1986

- tabela publicada x jogos — 2º Turno / -: Itabaiana tabela [7, 4, 2, 1, 11, 4] jogos [29, 12, 8, 9, 33, 24] — a tabela conta 7 jogos e as fontes trazem 29
- tabela publicada x jogos — 2º Turno / -: Pirambu tabela [7, 0, 1, 6, 0, 10] jogos [7, 0, 1, 6, 0, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno - Fase final / -: Vasco-SE tabela [3, 1, 0, 2, 1, 3] jogos [26, 11, 6, 9, 28, 24] — a tabela conta 3 jogos e as fontes trazem 26
- tabela publicada x jogos — Fase final / -: Vasco-SE tabela [8, 2, 1, 5, 10, 10] jogos [8, 3, 2, 3, 10, 10] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)

### 1987

- tabela publicada x jogos — 2º Turno / -: Estanciano tabela [14, 9, 4, 1, 17, 7] jogos [34, 11, 16, 7, 28, 24] — a tabela conta 14 jogos e as fontes trazem 34
- tabela publicada x jogos — 2º Turno / -: Confiança tabela [14, 7, 5, 2, 20, 10] jogos [35, 15, 10, 10, 44, 31] — a tabela conta 14 jogos e as fontes trazem 35
- tabela publicada x jogos — 2º Turno / -: Sergipe tabela [14, 7, 5, 2, 20, 8] jogos [29, 14, 9, 6, 35, 18] — a tabela conta 14 jogos e as fontes trazem 29
- tabela publicada x jogos — 2º Turno / -: Lagarto EC tabela [14, 3, 6, 5, 11, 17] jogos [28, 6, 12, 10, 18, 29] — a tabela conta 14 jogos e as fontes trazem 28
- tabela publicada x jogos — 2º Turno / -: Maruinense tabela [14, 3, 5, 6, 9, 14] jogos [28, 4, 11, 13, 13, 28] — a tabela conta 14 jogos e as fontes trazem 28
- tabela publicada x jogos — 2º Turno / -: Vasco-SE tabela [14, 3, 5, 6, 11, 17] jogos [35, 13, 13, 9, 35, 32] — a tabela conta 14 jogos e as fontes trazem 35
- tabela publicada x jogos — 2º Turno / -: Itabaiana tabela [14, 2, 5, 7, 13, 17] jogos [35, 12, 13, 10, 37, 29] — a tabela conta 14 jogos e as fontes trazem 35
- tabela publicada x jogos — 2º Turno / -: Santa Cruz (Estância) tabela [14, 2, 5, 7, 7, 18] jogos [28, 5, 8, 15, 17, 36] — a tabela conta 14 jogos e as fontes trazem 28
- tabela publicada x jogos — 2º Turno - Final / -: Sergipe tabela [28, 14, 9, 5, 34, 16] jogos [29, 14, 9, 6, 35, 18] — a tabela conta 28 jogos e as fontes trazem 29
- tabela publicada x jogos — 2º Turno - Final / -: Confiança tabela [28, 13, 7, 8, 39, 26] jogos [29, 14, 7, 8, 41, 27] — a tabela conta 28 jogos e as fontes trazem 29
- tabela publicada x jogos — 2º Turno - Final / -: Vasco-SE tabela [28, 10, 11, 7, 29, 27] jogos [29, 10, 11, 8, 30, 29] — a tabela conta 28 jogos e as fontes trazem 29
- tabela publicada x jogos — 2º Turno - Final / -: Itabaiana tabela [28, 10, 9, 9, 32, 25] jogos [29, 11, 9, 9, 34, 26] — a tabela conta 28 jogos e as fontes trazem 29
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- vice pela Wikipédia: Itabaiana (Wikipédia e a tabela do quadrangular decisivo da página (Itabaiana); o 2º da tabela calculada é o Confiança)

### 1988

- tabela publicada x jogos — 2º Turno / -: Confiança tabela [7, 4, 1, 2, 12, 7] jogos [8, 4, 2, 2, 12, 7] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — 2º Turno / -: Sergipe tabela [7, 3, 3, 1, 10, 4] jogos [8, 3, 4, 1, 10, 4] — a tabela conta 7 jogos e as fontes trazem 8
- tabela publicada x jogos — 2º Turno - Fase final / -: Maruinense tabela [6, 4, 1, 1, 8, 3] jogos [30, 14, 9, 7, 33, 23] — a tabela conta 6 jogos e as fontes trazem 30
- tabela publicada x jogos — 2º Turno - Fase final / -: Sergipe tabela [6, 2, 1, 3, 6, 7] jogos [37, 15, 15, 7, 45, 27] — a tabela conta 6 jogos e as fontes trazem 37
- tabela publicada x jogos — 2º Turno - Fase final / -: Lagarto EC tabela [6, 2, 1, 3, 4, 6] jogos [36, 10, 14, 12, 27, 33] — a tabela conta 6 jogos e as fontes trazem 36
- tabela publicada x jogos — 2º Turno - Fase final / -: Confiança tabela [6, 1, 3, 2, 5, 7] jogos [37, 16, 14, 7, 44, 25] — a tabela conta 6 jogos e as fontes trazem 37
- tabela publicada x jogos — 2º Turno - Fase final / -: Confiança tabela [10, 5, 4, 1, 9, 2] jogos [16, 6, 7, 3, 14, 9] — a tabela conta 10 jogos e as fontes trazem 16
- tabela publicada x jogos — 2º Turno - Fase final / -: Sergipe tabela [10, 3, 5, 2, 8, 6] jogos [16, 5, 6, 5, 14, 13] — a tabela conta 10 jogos e as fontes trazem 16
- tabela publicada x jogos — 2º Turno - Fase final / -: Maruinense tabela [10, 4, 4, 2, 8, 8] jogos [16, 8, 5, 3, 16, 11] — a tabela conta 10 jogos e as fontes trazem 16
- tabela publicada x jogos — 2º Turno - Fase final / -: Lagarto EC tabela [10, 2, 5, 3, 9, 10] jogos [16, 4, 6, 6, 13, 16] — a tabela conta 10 jogos e as fontes trazem 16
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- campeão pela lista oficial, Confiança; o 1º pela soma dos jogos da última fase é Maruinense (desempate, jogo extra ou pontos tirados fora de campo)

### 1989

- tabela publicada x jogos — 1º Turno / -: Sergipe tabela [3, 2, 0, 1, 0, 7] jogos [30, 17, 8, 5, 40, 22] — a tabela conta 3 jogos e as fontes trazem 30
- tabela publicada x jogos — 1º Turno / -: Confiança tabela [2, 0, 2, 0, 8, 4] jogos [30, 13, 12, 5, 39, 25] — a tabela conta 2 jogos e as fontes trazem 30
- tabela publicada x jogos — 1º Turno / -: Lagarto EC tabela [3, 1, 0, 2, 5, 3] jogos [30, 11, 8, 11, 32, 27] — a tabela conta 3 jogos e as fontes trazem 30
- tabela publicada x jogos — 1º Turno / -: Vasco-SE tabela [2, 2, 0, 0, 2, 8] jogos [18, 3, 6, 9, 17, 31] — a tabela conta 2 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / -: Sergipe tabela [6, 5, 1, 0, 0, 0] jogos [30, 17, 8, 5, 40, 22] — a tabela conta 6 jogos e as fontes trazem 30
- tabela publicada x jogos — 2º Turno / -: Confiança tabela [3, 0, 1, 2, 0, 8] jogos [30, 13, 12, 5, 39, 25] — a tabela conta 3 jogos e as fontes trazem 30
- tabela publicada x jogos — 2º Turno / -: Lagarto EC tabela [3, 1, 0, 2, 5, 3] jogos [30, 11, 8, 11, 32, 27] — a tabela conta 3 jogos e as fontes trazem 30
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Confiança tabela [3, 0, 1, 2, 8, 4] jogos [30, 13, 12, 5, 39, 25] — a tabela conta 3 jogos e as fontes trazem 30
- tabela publicada x jogos — Final / -: Lagarto EC tabela [11, 2, 0, 9, 20, 12] jogos [30, 11, 8, 11, 32, 27] — a tabela conta 11 jogos e as fontes trazem 30
- tabela publicada x jogos — Final / -: Maruinense tabela [2, 1, 1, 0, 8, 14] jogos [12, 2, 2, 8, 9, 19] — a tabela conta 2 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / -: Itabaiana tabela [2, 1, 1, 0, 2, 8] jogos [24, 6, 8, 10, 25, 32] — a tabela conta 2 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase final / -: Confiança tabela [13, 1, 7, 5, 40, 20] jogos [30, 13, 12, 5, 39, 25] — a tabela conta 13 jogos e as fontes trazem 30
- tabela publicada x jogos — Fase final / -: Maruinense tabela [2, 1, 1, 0, 8, 14] jogos [12, 2, 2, 8, 9, 19] — a tabela conta 2 jogos e as fontes trazem 12
- jogo anulado ou cancelado fica de fora: Sergipe 0-1 Santa Cruz (1989-03-01) [annulled]
- jogo anulado ou cancelado fica de fora: Maruinense 1-0 Santa Cruz (1989-03-19) [annulled]
- 1 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)

### 1990

- sem ocorrências

### 1991

- sem ocorrências

### 1992

- tabela publicada x jogos — 2º Turno / -: Maruinense tabela [8, 1, 4, 3, 3, 8] jogos [7, 1, 3, 3, 3, 8] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno / -: Amadense tabela [7, 1, 2, 4, 2, 6] jogos [6, 1, 1, 4, 2, 6] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — 2º Turno / -: Maruinense tabela [8, 1, 4, 3, 3, 8] jogos [7, 1, 3, 3, 3, 8] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno / -: Amadense tabela [7, 1, 2, 4, 2, 6] jogos [6, 1, 1, 4, 2, 6] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Sergipe tabela [31, 16, 11, 4, 57, 22] jogos [32, 17, 11, 4, 59, 22] — a tabela conta 31 jogos e as fontes trazem 32
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Confiança tabela [31, 15, 13, 3, 48, 18] jogos [32, 15, 13, 4, 48, 20] — a tabela conta 31 jogos e as fontes trazem 32
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Amadense tabela [21, 5, 5, 11, 14, 24] jogos [20, 5, 4, 11, 14, 24] — a tabela conta 21 jogos e as fontes trazem 20
- tabela publicada x jogos — 2º Turno - Segunda fase / -: Maruinense tabela [16, 3, 7, 6, 10, 23] jogos [15, 3, 6, 6, 10, 23] — a tabela conta 16 jogos e as fontes trazem 15
- tabela publicada x jogos — Fase final / -: Sergipe tabela [37, 21, 11, 5, 71, 28] jogos [38, 22, 11, 5, 73, 28] — a tabela conta 37 jogos e as fontes trazem 38
- tabela publicada x jogos — Fase final / -: Confiança tabela [37, 17, 15, 5, 57, 27] jogos [38, 17, 15, 6, 57, 29] — a tabela conta 37 jogos e as fontes trazem 38
- tabela publicada x jogos — Fase final / -: Amadense tabela [21, 5, 5, 11, 14, 24] jogos [20, 5, 4, 11, 14, 24] — a tabela conta 21 jogos e as fontes trazem 20
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Gararu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): União
- Gararu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gararu)
- União — clube que o ogol não tem; entra só pela RSSSF
- 3 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Sergipe 0-0 Confiança

### 1993

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dorense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Gararu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Dorense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dorense)
- Gararu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gararu)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- vice pela Wikipédia: Vasco-SE (Wikipédia e Futebol Nacional (Vasco); o 2º da tabela é o Maruinense)

### 1994

- tabela publicada x jogos — Fase final / -: Confiança tabela [54, 27, 15, 12, 80, 47] jogos [54, 27, 15, 12, 82, 49] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dorense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Gararu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Dorense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dorense)
- Gararu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gararu)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)

### 1995

- tabela publicada x jogos — 2º Turno / -: Sergipe tabela [36, 19, 12, 5, 59, 28] jogos [52, 27, 16, 9, 85, 42] — a tabela conta 36 jogos e as fontes trazem 52
- tabela publicada x jogos — 2º Turno / -: Confiança tabela [36, 18, 10, 8, 60, 34] jogos [51, 25, 15, 11, 75, 42] — a tabela conta 36 jogos e as fontes trazem 51
- tabela publicada x jogos — 2º Turno / -: Itabaiana tabela [36, 18, 9, 9, 57, 39] jogos [47, 21, 13, 13, 71, 59] — a tabela conta 36 jogos e as fontes trazem 47
- tabela publicada x jogos — 2º Turno / -: Cotinguiba tabela [36, 15, 12, 9, 47, 39] jogos [46, 16, 13, 17, 58, 63] — a tabela conta 36 jogos e as fontes trazem 46
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Gararu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Gararu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gararu)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)

### 1996

- tabela publicada x jogos — 2º Turno / Grupo A: Sergipe tabela [9, 6, 3, 0, 33, 5] jogos [10, 7, 3, 0, 36, 7] — a tabela conta 9 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno / Grupo A: Olímpico-SE tabela [9, 5, 3, 1, 9, 5] jogos [8, 4, 3, 1, 9, 5] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — 2º Turno / Grupo A: Propriá tabela [9, 0, 1, 8, 1, 33] jogos [8, 0, 1, 7, 1, 33] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — 2º Turno / Grupo B: Vasco-SE tabela [9, 5, 3, 1, 12, 2] jogos [10, 5, 3, 2, 14, 5] — a tabela conta 9 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno - Final / -: Sergipe tabela [18, 10, 7, 1, 47, 12] jogos [31, 15, 13, 3, 65, 25] — a tabela conta 18 jogos e as fontes trazem 31
- tabela publicada x jogos — 2º Turno - Final / -: Olímpico-SE tabela [18, 10, 5, 3, 19, 13] jogos [28, 12, 9, 7, 28, 22] — a tabela conta 18 jogos e as fontes trazem 28
- tabela publicada x jogos — 2º Turno - Final / -: Confiança tabela [18, 8, 6, 4, 25, 16] jogos [21, 9, 8, 4, 29, 19] — a tabela conta 18 jogos e as fontes trazem 21
- tabela publicada x jogos — 2º Turno - Final / -: Pirambu tabela [18, 8, 4, 6, 18, 18] jogos [20, 8, 5, 7, 21, 24] — a tabela conta 18 jogos e as fontes trazem 20
- tabela publicada x jogos — 2º Turno - Final / -: Vasco-SE tabela [18, 7, 6, 5, 20, 9] jogos [28, 10, 11, 7, 31, 18] — a tabela conta 18 jogos e as fontes trazem 28
- tabela publicada x jogos — 2º Turno - Final / -: Itabaiana tabela [18, 7, 5, 6, 19, 16] jogos [27, 8, 9, 10, 24, 26] — a tabela conta 18 jogos e as fontes trazem 27
- tabela publicada x jogos — 2º Turno - Final / -: Propriá tabela [18, 1, 3, 14, 9, 48] jogos [17, 1, 3, 13, 9, 48] — a tabela conta 18 jogos e as fontes trazem 17
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Cotinguiba
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Cotinguiba — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Cotinguiba)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- campeão pela lista oficial, Sergipe; o 1º pela soma dos jogos da última fase é Olímpico-SE (desempate, jogo extra ou pontos tirados fora de campo)

### 1997

- sem ocorrências

### 1998

- tabela publicada x jogos — Primeira fase / -: Sergipe tabela [14, 8, 2, 4, 22, 12] jogos [14, 7, 3, 4, 22, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Estanciano tabela [14, 3, 4, 7, 12, 12] jogos [14, 3, 5, 6, 12, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Maruinense tabela [14, 2, 7, 5, 14, 20] jogos [14, 2, 7, 5, 15, 21] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 63 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 3 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Itabaiana 2-0 Lagarto EC
- vice pela Wikipédia: Vasco-SE (Wikipédia e Futebol Nacional (Vasco); o 2º da tabela é o Sergipe)

### 1999

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)
- Vasco — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco-SE)
- 59 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 4 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Sergipe 1-0 Coritiba-SE

### 2000

- tabela publicada x jogos — Primeira fase / Grupo B: Itabaiana tabela [5, 2, 1, 2, 5, 6] jogos [5, 2, 1, 2, 5, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo B: Amadense tabela [5, 0, 2, 3, 5, 7] jogos [5, 0, 2, 3, 4, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — SERGIPE Winners of the Second Stage / -: Lagartense tabela [24, 17, 3, 4, 47, 18] jogos [25, 17, 3, 5, 48, 20] — a tabela conta 24 jogos e as fontes trazem 25
- tabela publicada x jogos — SERGIPE Winners of the Second Stage / -: Itabaiana tabela [22, 6, 7, 9, 21, 19] jogos [22, 7, 7, 8, 22, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — SERGIPE Winners of the Second Stage / -: Coritiba-SE tabela [22, 5, 6, 11, 21, 35] jogos [22, 5, 6, 11, 20, 34] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — SERGIPE Winners of the Second Stage / -: Maruinense tabela [22, 5, 3, 14, 16, 35] jogos [22, 5, 3, 14, 17, 36] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — SERGIPE Winners of the Second Stage / -: Pirambu tabela [22, 3, 5, 14, 21, 37] jogos [22, 3, 5, 14, 21, 38] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dorense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Gararu
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Propriá
- Dorense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dorense)
- Gararu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Gararu)
- Propriá — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Propriá)

### 2001

- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 0-0 Lagartense, ogol São Cristóvão-SE 0-0 Lagartense (2001-03-04); fica a RSSSF
- adversário diferente no ogol — RSSSF Gararu 2-0 São Cristóvão (Carmópolis), ogol Gararu 2-0 São Cristóvão-SE (2001-03-11); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 0-3 Dorense, ogol São Cristóvão-SE 0-3 Dorense (2001-03-25); fica a RSSSF
- adversário diferente no ogol — RSSSF Confiança 0-1 São Cristóvão (Carmópolis), ogol Confiança 0-1 São Cristóvão-SE (2001-04-04); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 1-0 Maruinense, ogol São Cristóvão-SE 1-0 Maruinense (2001-04-08); fica a RSSSF
- adversário diferente no ogol — RSSSF Coritiba-SE 0-0 São Cristóvão (Carmópolis), ogol Coritiba-SE 0-0 São Cristóvão-SE (2001-04-15); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 1-0 Amadense, ogol São Cristóvão-SE 1-0 Amadense (2001-04-22); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 0-1 Sergipe, ogol São Cristóvão-SE 0-1 Sergipe (2001-04-25); fica a RSSSF
- adversário diferente no ogol — RSSSF Itabaiana 4-0 São Cristóvão (Carmópolis), ogol Itabaiana 4-0 São Cristóvão-SE (2001-05-06); fica a RSSSF
- adversário diferente no ogol — RSSSF Sergipe 9-1 São Cristóvão (Carmópolis), ogol Sergipe 9-1 São Cristóvão-SE (2001-05-13); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 2-3 Amadense, ogol São Cristóvão-SE 2-3 Amadense (2001-05-20); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 2-0 Dorense, ogol São Cristóvão-SE 2-0 Dorense (2001-05-27); fica a RSSSF
- adversário diferente no ogol — RSSSF Confiança 5-0 São Cristóvão (Carmópolis), ogol Confiança 5-0 São Cristóvão-SE (2001-06-03); fica a RSSSF
- adversário diferente no ogol — RSSSF Gararu 1-3 São Cristóvão (Carmópolis), ogol Gararu 1-3 São Cristóvão-SE (2001-06-10); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 3-2 Sergipe, ogol São Cristóvão-SE 3-2 Sergipe (2001-06-14); fica a RSSSF
- adversário diferente no ogol — RSSSF Amadense 1-0 São Cristóvão (Carmópolis), ogol Amadense 1-0 São Cristóvão-SE (2001-06-17); fica a RSSSF
- adversário diferente no ogol — RSSSF Dorense 2-1 São Cristóvão (Carmópolis), ogol Dorense 2-1 São Cristóvão-SE (2001-06-24); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 1-1 Confiança, ogol São Cristóvão-SE 1-1 Confiança (2001-06-27); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 1-3 Gararu, ogol São Cristóvão-SE 1-3 Gararu (2001-06-30); fica a RSSSF
- vencedor da final pelos jogos (Sergipe) diferente do campeão oficial (Confiança); fica o oficial

### 2002

- tabela publicada x jogos — Segunda fase / -: Itabaiana tabela [5, 3, 2, 0, 10, 1] jogos [14, 8, 5, 1, 31, 11] — a tabela conta 5 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Guarany-SE tabela [5, 2, 1, 2, 5, 8] jogos [13, 5, 5, 3, 19, 20] — a tabela conta 5 jogos e as fontes trazem 13
- tabela publicada x jogos — Segunda fase / -: Olímpico-SE tabela [5, 1, 0, 4, 4, 10] jogos [13, 5, 2, 6, 17, 17] — a tabela conta 5 jogos e as fontes trazem 13
- tabela publicada x jogos — Segunda fase / -: Lagartense tabela [5, 0, 2, 3, 5, 11] jogos [14, 4, 5, 5, 20, 21] — a tabela conta 5 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Itabaiana tabela [5, 3, 2, 0, 8, 3] jogos [22, 11, 8, 3, 41, 19] — a tabela conta 5 jogos e as fontes trazem 22
- tabela publicada x jogos — Segunda fase / -: Sergipe tabela [5, 3, 1, 1, 8, 4] jogos [10, 5, 1, 4, 16, 14] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / -: Guarany-SE tabela [5, 1, 2, 2, 6, 8] jogos [18, 6, 7, 5, 25, 28] — a tabela conta 5 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / -: Confiança tabela [5, 0, 5, 0, 3, 3] jogos [13, 6, 7, 0, 18, 7] — a tabela conta 5 jogos e as fontes trazem 13
- tabela publicada x jogos — Segunda fase / -: Lagartense tabela [5, 1, 1, 3, 7, 12] jogos [19, 5, 6, 8, 27, 33] — a tabela conta 5 jogos e as fontes trazem 19
- tabela publicada x jogos — Segunda fase / -: Olímpico-SE tabela [5, 0, 3, 2, 5, 7] jogos [18, 5, 5, 8, 22, 24] — a tabela conta 5 jogos e as fontes trazem 18
- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Itabaiana x Confiança na Championship Finals sempre na mesma ordem) — ogol Confiança 2-1 Itabaiana (2002-07-28)
- adversário diferente no ogol — RSSSF Lagartense 2-2 São Cristóvão (Carmópolis), ogol Lagartense 2-2 São Cristóvão-SE (2002-03-24); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 1-1 Amadense, ogol São Cristóvão-SE 1-1 Amadense (2002-03-31); fica a RSSSF
- adversário diferente no ogol — RSSSF Olímpico-SE 2-1 São Cristóvão (Carmópolis), ogol Olímpico-SE 2-1 São Cristóvão-SE (2002-04-07); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 0-1 Coritiba-SE, ogol São Cristóvão-SE 0-1 Coritiba-SE (2002-04-14); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 0-6 Lagartense, ogol São Cristóvão-SE 0-6 Lagartense (2002-04-28); fica a RSSSF
- adversário diferente no ogol — RSSSF Amadense 3-0 São Cristóvão (Carmópolis), ogol Amadense 3-0 São Cristóvão-SE (2002-05-01); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 0-0 Olímpico-SE, ogol São Cristóvão-SE 0-0 Olímpico-SE (2002-05-05); fica a RSSSF
- adversário diferente no ogol — RSSSF Coritiba-SE 1-1 São Cristóvão (Carmópolis), ogol Coritiba-SE 1-1 São Cristóvão-SE (2002-05-11); fica a RSSSF

### 2003

- tabela publicada x jogos — Segunda fase / -: Sergipe tabela [13, 13, 0, 0, 48, 12] jogos [23, 20, 3, 0, 71, 20] — a tabela conta 13 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Olímpico-SE tabela [13, 9, 2, 2, 20, 6] jogos [23, 13, 5, 5, 31, 19] — a tabela conta 13 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Confiança tabela [13, 8, 4, 1, 26, 7] jogos [23, 14, 5, 4, 43, 19] — a tabela conta 13 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Dorense tabela [13, 6, 3, 4, 21, 15] jogos [23, 7, 5, 11, 31, 31] — a tabela conta 13 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Riachuelo-SE tabela [13, 5, 5, 3, 27, 12] jogos [23, 8, 9, 6, 41, 22] — a tabela conta 13 jogos e as fontes trazem 23
- tabela publicada x jogos — Segunda fase / -: Lagartense tabela [13, 5, 2, 6, 21, 20] jogos [23, 7, 3, 13, 26, 41] — a tabela conta 13 jogos e as fontes trazem 23
- tabela publicada x jogos — Overall Table (1st and 2nd stages) / -: Riachuelo-SE tabela [26, 11, 10, 5, 45, 24] jogos [25, 10, 10, 5, 42, 24] — a tabela conta 26 jogos e as fontes trazem 25
- tabela publicada x jogos — Overall Table (1st and 2nd stages) / -: Lagartense tabela [26, 13, 3, 10, 41, 37] jogos [25, 13, 3, 9, 41, 34] — a tabela conta 26 jogos e as fontes trazem 25
- tabela publicada x jogos — Segunda fase / -: Sergipe tabela [10, 7, 3, 0, 23, 8] jogos [37, 28, 6, 3, 96, 34] — a tabela conta 10 jogos e as fontes trazem 37
- tabela publicada x jogos — Segunda fase / -: Confiança tabela [10, 6, 1, 3, 17, 12] jogos [37, 23, 7, 7, 69, 35] — a tabela conta 10 jogos e as fontes trazem 37
- tabela publicada x jogos — Segunda fase / -: Olímpico-SE tabela [10, 4, 3, 3, 11, 13] jogos [36, 20, 7, 9, 56, 35] — a tabela conta 10 jogos e as fontes trazem 36
- tabela publicada x jogos — Segunda fase / -: Riachuelo-SE tabela [10, 3, 4, 3, 14, 10] jogos [36, 14, 14, 8, 59, 34] — a tabela conta 10 jogos e as fontes trazem 36
- tabela publicada x jogos — Segunda fase / -: Lagartense tabela [10, 2, 1, 7, 5, 21] jogos [36, 15, 4, 17, 46, 58] — a tabela conta 10 jogos e as fontes trazem 36
- tabela publicada x jogos — Segunda fase / -: Dorense tabela [10, 1, 2, 7, 10, 16] jogos [36, 14, 7, 15, 51, 48] — a tabela conta 10 jogos e as fontes trazem 36
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 1-3 Sergipe, ogol São Cristóvão-SE 1-3 Sergipe (2003-01-26); fica a RSSSF
- adversário diferente no ogol — RSSSF Dorense 2-0 São Cristóvão (Carmópolis), ogol Dorense 2-0 São Cristóvão-SE (2003-02-01); fica a RSSSF
- adversário diferente no ogol — RSSSF Confiança 3-1 São Cristóvão (Carmópolis), ogol Confiança 3-1 São Cristóvão-SE (2003-02-05); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 0-2 Estanciano, ogol São Cristóvão-SE 0-2 Estanciano (2003-02-09); fica a RSSSF
- adversário diferente no ogol — RSSSF Riachuelo-SE 3-1 São Cristóvão (Carmópolis), ogol Riachuelo-SE 3-1 São Cristóvão-SE (2003-02-16); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 1-5 Olímpico-SE, ogol São Cristóvão-SE 1-5 Olímpico-SE (2003-02-22); fica a RSSSF
- adversário diferente no ogol — RSSSF Propriá 1-2 São Cristóvão (Carmópolis), ogol Propriá 1-2 São Cristóvão-SE (2003-02-26); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 0-0 Amadense, ogol São Cristóvão-SE 0-0 Amadense (2003-03-09); fica a RSSSF
- adversário diferente no ogol — RSSSF Lagartense 1-0 São Cristóvão (Carmópolis), ogol Lagartense 1-0 São Cristóvão-SE (2003-03-12); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 1-4 Guarany-SE, ogol São Cristóvão-SE 1-4 Guarany-SE (2003-03-16); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 2-1 Itabaiana, ogol São Cristóvão-SE 2-1 Itabaiana (2003-03-23); fica a RSSSF
- adversário diferente no ogol — RSSSF Coritiba-SE 4-0 São Cristóvão (Carmópolis), ogol Coritiba-SE 4-0 São Cristóvão-SE (2003-03-30); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 0-1 Maruinense, ogol São Cristóvão-SE 0-1 Maruinense (2003-04-05); fica a RSSSF
- adversário diferente no ogol — RSSSF Sergipe 6-1 São Cristóvão (Carmópolis), ogol Sergipe 6-1 São Cristóvão-SE (2003-04-13); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 0-0 Dorense, ogol São Cristóvão-SE 0-0 Dorense (2003-04-19); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 0-0 Confiança, ogol São Cristóvão-SE 0-0 Confiança (2003-04-27); fica a RSSSF
- adversário diferente no ogol — RSSSF Estanciano 1-3 São Cristóvão (Carmópolis), ogol Estanciano 1-3 São Cristóvão-SE (2003-05-01); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 0-0 Riachuelo-SE, ogol São Cristóvão-SE 0-0 Riachuelo-SE (2003-05-04); fica a RSSSF
- adversário diferente no ogol — RSSSF Olímpico-SE 3-0 São Cristóvão (Carmópolis), ogol Olímpico-SE 3-0 São Cristóvão-SE (2003-05-07); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 3-2 Propriá, ogol São Cristóvão-SE 3-2 Propriá (2003-05-11); fica a RSSSF
- adversário diferente no ogol — RSSSF Amadense 2-3 São Cristóvão (Carmópolis), ogol Amadense 2-3 São Cristóvão-SE (2003-05-18); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 0-1 Lagartense, ogol São Cristóvão-SE 0-1 Lagartense (2003-05-21); fica a RSSSF
- adversário diferente no ogol — RSSSF Guarany-SE 0-0 São Cristóvão (Carmópolis), ogol Guarany-SE 0-0 São Cristóvão-SE (2003-05-24); fica a RSSSF
- adversário diferente no ogol — RSSSF Itabaiana 1-1 São Cristóvão (Carmópolis), ogol Itabaiana 1-1 São Cristóvão-SE (2003-05-31); fica a RSSSF
- adversário diferente no ogol — RSSSF São Cristóvão (Carmópolis) 1-0 Coritiba-SE, ogol São Cristóvão-SE 1-0 Coritiba-SE (2003-06-07); fica a RSSSF
- adversário diferente no ogol — RSSSF Maruinense 3-1 São Cristóvão (Carmópolis), ogol Maruinense 3-1 São Cristóvão-SE (2003-06-15); fica a RSSSF
- jogo só no ogol, incluído em Second Stage: Riachuelo-SE 3-0 Lagartense (2003-06-08)

### 2004

- tabela publicada x jogos — Primeira fase / -: Itabaiana tabela [9, 6, 2, 1, 15, 9] jogos [9, 5, 2, 2, 15, 9] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Riachuelo-SE tabela [9, 7, 2, 0, 19, 8] jogos [19, 10, 3, 6, 31, 25] — a tabela conta 9 jogos e as fontes trazem 19
- tabela publicada x jogos — Segunda fase / -: Confiança tabela [9, 5, 3, 1, 19, 10] jogos [19, 12, 5, 2, 38, 19] — a tabela conta 9 jogos e as fontes trazem 19
- tabela publicada x jogos — Segunda fase / -: Itabaiana tabela [9, 5, 1, 3, 17, 12] jogos [19, 6, 5, 8, 25, 27] — a tabela conta 9 jogos e as fontes trazem 19
- tabela publicada x jogos — Segunda fase / -: Sergipe tabela [9, 4, 4, 1, 19, 10] jogos [19, 10, 7, 2, 35, 17] — a tabela conta 9 jogos e as fontes trazem 19
- tabela publicada x jogos — Segunda fase / -: Lagartense tabela [9, 3, 5, 1, 19, 8] jogos [19, 9, 5, 5, 34, 20] — a tabela conta 9 jogos e as fontes trazem 19
- tabela publicada x jogos — Segunda fase / -: Olímpico-SE tabela [9, 2, 5, 2, 12, 12] jogos [19, 3, 7, 9, 18, 30] — a tabela conta 9 jogos e as fontes trazem 19
- tabela publicada x jogos — Segunda fase / -: Amadense tabela [9, 0, 1, 8, 10, 28] jogos [18, 1, 3, 14, 18, 45] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Segunda fase / -: Itabaiana tabela [18, 11, 3, 4, 32, 21] jogos [18, 10, 3, 5, 32, 21] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Sergipe tabela [18, 7, 9, 2, 31, 17] jogos [18, 7, 9, 2, 32, 18] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Lagartense tabela [18, 7, 7, 4, 30, 16] jogos [18, 7, 7, 4, 30, 17] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Amadense tabela [18, 1, 3, 14, 17, 45] jogos [18, 1, 3, 14, 18, 45] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Confiança tabela [10, 7, 2, 1, 19, 9] jogos [30, 19, 8, 3, 55, 26] — a tabela conta 10 jogos e as fontes trazem 30
- tabela publicada x jogos — Segunda fase / -: Sergipe tabela [10, 6, 3, 1, 17, 7] jogos [28, 13, 12, 3, 49, 25] — a tabela conta 10 jogos e as fontes trazem 28
- tabela publicada x jogos — Segunda fase / -: Lagartense tabela [10, 5, 0, 5, 13, 13] jogos [28, 13, 7, 8, 45, 28] — a tabela conta 10 jogos e as fontes trazem 28
- tabela publicada x jogos — Segunda fase / -: Riachuelo-SE tabela [10, 3, 1, 6, 12, 17] jogos [30, 13, 6, 11, 43, 38] — a tabela conta 10 jogos e as fontes trazem 30
- tabela publicada x jogos — Segunda fase / -: Olímpico-SE tabela [10, 1, 2, 7, 6, 18] jogos [28, 5, 11, 12, 25, 39] — a tabela conta 10 jogos e as fontes trazem 28

### 2005

- jogo só no ogol, incluído em Primeira fase / Grupo C: Confiança 4-0 América-SE (2005-02-13)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Boca Júnior-SE 2-3 Sergipe (2005-02-13)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Itabaiana 4-0 Maruinense (2005-02-13)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Lagartense 1-1 Guarany-SE (2005-02-13)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Riachuelo-SE 2-2 Olímpico-SE (2005-02-13)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Olímpico-SE 2-0 Confiança (2005-02-20)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Guarany-SE 1-0 Riachuelo-SE (2005-02-20)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Sergipe 1-1 Itabaiana (2005-02-20)
- jogo só no ogol, incluído em Primeira fase / Grupo C: América-SE 0-4 Boca Júnior-SE (2005-02-20)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Maruinense 1-2 Lagartense (2005-02-23)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Itabaiana 0-1 Boca Júnior-SE (2005-02-27)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Confiança 0-1 Guarany-SE (2005-02-27)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Olímpico-SE 1-1 Maruinense (2005-02-27)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Riachuelo-SE 1-2 Sergipe (2005-02-27)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Lagartense 2-2 América-SE (2005-02-27)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Lagartense 2-1 Confiança (2005-03-06)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Riachuelo-SE 2-3 Itabaiana (2005-03-06)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Boca Júnior-SE 1-1 Olímpico-SE (2005-03-06)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Guarany-SE 1-1 América-SE (2005-03-06)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Sergipe 0-2 Maruinense (2005-03-06)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Itabaiana 1-0 Guarany-SE (2005-03-13)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Confiança 1-2 Riachuelo-SE (2005-03-13)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Olímpico-SE 2-2 Lagartense (2005-03-13)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Maruinense 0-2 Boca Júnior-SE (2005-03-13)
- jogo só no ogol, incluído em Primeira fase / Grupo C: América-SE 1-2 Sergipe (2005-03-13)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Sergipe 1-0 Confiança (2005-03-20)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Boca Júnior-SE 2-0 Lagartense (2005-03-23)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Riachuelo-SE 3-1 América-SE (2005-03-23)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Sergipe 2-0 Olímpico-SE (2005-03-23)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Guarany-SE 1-1 Maruinense (2005-03-23)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Itabaiana 0-1 Confiança (2005-03-24)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Confiança 2-0 Boca Júnior-SE (2005-03-26)
- jogo só no ogol, incluído em Primeira fase / Grupo C: América-SE 0-1 Itabaiana (2005-03-26)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Lagartense 3-3 Sergipe (2005-03-26)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Maruinense 0-3 Riachuelo-SE (2005-03-26)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Olímpico-SE 1-1 Guarany-SE (2005-03-26)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Itabaiana 2-0 Olímpico-SE (2005-04-02)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Maruinense 2-0 América-SE (2005-04-02)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Boca Júnior-SE 1-1 Guarany-SE (2005-04-02)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Riachuelo-SE 1-1 Lagartense (2005-04-02)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Guarany-SE 1-3 Sergipe (2005-04-10)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Confiança 1-0 Maruinense (2005-04-10)
- jogo só no ogol, incluído em Primeira fase / Grupo C: América-SE 2-2 Olímpico-SE (2005-04-10)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Boca Júnior-SE 1-0 Riachuelo-SE (2005-04-10)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Lagartense 2-2 Itabaiana (2005-04-10)
- jogo só no ogol, incluído em Primeira fase / Grupo C: América-SE 1-1 Confiança (2005-04-17)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Sergipe 2-0 Boca Júnior-SE (2005-04-17)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Maruinense 0-3 Itabaiana (2005-04-17)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Guarany-SE 2-2 Lagartense (2005-04-17)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Olímpico-SE 1-0 Riachuelo-SE (2005-04-17)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Confiança 1-2 Olímpico-SE (2005-04-21)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Riachuelo-SE 1-1 Guarany-SE (2005-04-21)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Lagartense 4-2 Maruinense (2005-04-21)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Itabaiana 2-2 Sergipe (2005-04-21)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Boca Júnior-SE 0-2 América-SE (2005-04-21)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Guarany-SE 0-1 Confiança (2005-04-24)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Maruinense 0-1 Olímpico-SE (2005-04-24)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Sergipe 5-1 Riachuelo-SE (2005-04-24)
- jogo só no ogol, incluído em Primeira fase / Grupo C: América-SE 4-5 Lagartense (2005-04-24)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Boca Júnior-SE 3-5 Itabaiana (2005-04-24)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Itabaiana 1-0 Riachuelo-SE (2005-05-01)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Confiança 0-2 Lagartense (2005-05-01)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Olímpico-SE 3-0 Boca Júnior-SE (2005-05-01)
- jogo só no ogol, incluído em Primeira fase / Grupo C: América-SE 3-1 Guarany-SE (2005-05-01)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Maruinense 1-0 Sergipe (2005-05-01)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Riachuelo-SE 1-4 Confiança (2005-05-08)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Lagartense 3-3 Olímpico-SE (2005-05-08)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Guarany-SE 2-2 Itabaiana (2005-05-08)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Boca Júnior-SE 5-1 Maruinense (2005-05-08)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Sergipe 3-2 América-SE (2005-05-08)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Confiança 0-1 Itabaiana (2005-05-15)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Lagartense 6-2 Boca Júnior-SE (2005-05-15)
- jogo só no ogol, incluído em Primeira fase / Grupo C: América-SE 2-1 Riachuelo-SE (2005-05-15)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Olímpico-SE 2-2 Sergipe (2005-05-15)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Maruinense 1-1 Guarany-SE (2005-05-15)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Itabaiana 2-1 América-SE (2005-05-22)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Boca Júnior-SE 3-1 Confiança (2005-05-22)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Sergipe 0-1 Lagartense (2005-05-22)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Riachuelo-SE 3-2 Maruinense (2005-05-22)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Guarany-SE 2-0 Olímpico-SE (2005-05-22)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Confiança 1-2 Sergipe (2005-05-26)
- jogo só no ogol, incluído em Primeira fase / Grupo C: América-SE 1-5 Maruinense (2005-05-26)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Guarany-SE 4-2 Boca Júnior-SE (2005-05-26)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Olímpico-SE 0-0 Itabaiana (2005-05-26)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Lagartense 1-1 Riachuelo-SE (2005-05-26)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Maruinense 0-4 Confiança (2005-05-29)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Sergipe 1-0 Guarany-SE (2005-05-29)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Olímpico-SE 1-2 América-SE (2005-05-29)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Riachuelo-SE 2-2 Boca Júnior-SE (2005-05-29)
- jogo só no ogol, incluído em Primeira fase / Grupo C: Itabaiana 3-0 Lagartense (2005-05-29)

### 2006

- tabela publicada x jogos — Fase única / -: Pirambu tabela [18, 12, 2, 4, 37, 18] jogos [10, 6, 2, 2, 20, 10] — a tabela conta 18 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase única / -: Confiança tabela [18, 11, 3, 4, 33, 14] jogos [10, 7, 2, 1, 20, 5] — a tabela conta 18 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase única / -: Sergipe tabela [18, 10, 6, 2, 30, 18] jogos [10, 5, 4, 1, 20, 11] — a tabela conta 18 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase única / -: Itabaiana tabela [18, 10, 3, 5, 29, 19] jogos [11, 6, 2, 3, 17, 11] — a tabela conta 18 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase única / -: Lagartense tabela [18, 7, 6, 5, 22, 17] jogos [10, 3, 4, 3, 9, 12] — a tabela conta 18 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase única / -: Olímpico-SE tabela [18, 8, 2, 8, 28, 30] jogos [10, 4, 1, 5, 16, 15] — a tabela conta 18 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase única / -: Amadense tabela [18, 6, 4, 8, 21, 24] jogos [10, 1, 4, 5, 9, 16] — a tabela conta 18 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase única / -: Guarany-SE tabela [18, 3, 5, 10, 21, 30] jogos [10, 2, 4, 4, 12, 15] — a tabela conta 18 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase única / -: Riachuelo-SE tabela [18, 2, 4, 12, 18, 39] jogos [9, 0, 3, 6, 9, 25] — a tabela conta 18 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase única / -: Boca Júnior-SE tabela [18, 1, 5, 12, 11, 41] jogos [10, 1, 4, 5, 7, 19] — a tabela conta 18 jogos e as fontes trazem 10
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Olimpico
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Olímpico
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Pirambu
- Olimpico — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Olímpico-SE)
- Olímpico — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Olímpico-SE)
- Pirambu — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Pirambu)
- campeão pela lista oficial, Pirambu; o 1º pela soma dos jogos da última fase é Confiança (desempate, jogo extra ou pontos tirados fora de campo)

### 2007

- jogo só no ogol, incluído em Primeira fase: Pirambu 2-1 São Cristóvão-SE (2007-01-14)
- jogo só no ogol, incluído em Primeira fase: Confiança 1-0 América-SE (2007-01-14)
- jogo só no ogol, incluído em Primeira fase: Amadense 0-2 Sergipe (2007-01-14)
- jogo só no ogol, incluído em Primeira fase: Itabaiana 2-0 Guarany-SE (2007-01-14)
- jogo só no ogol, incluído em Primeira fase: Lagartense 1-3 Olímpico-SE (2007-01-14)
- jogo só no ogol, incluído em Primeira fase: Sergipe 2-2 Itabaiana (2007-01-17)
- jogo só no ogol, incluído em Primeira fase: Olímpico-SE 1-2 Pirambu (2007-01-21)
- jogo só no ogol, incluído em Primeira fase: Guarany-SE 1-3 Lagartense (2007-01-21)
- jogo só no ogol, incluído em Primeira fase: América-SE 3-0 Amadense (2007-01-21)
- jogo só no ogol, incluído em Primeira fase: São Cristóvão-SE 0-3 Confiança (2007-01-21)
- jogo só no ogol, incluído em Primeira fase: Confiança 2-2 Pirambu (2007-01-25)
- jogo só no ogol, incluído em Primeira fase: Amadense 0-1 São Cristóvão-SE (2007-01-25)
- jogo só no ogol, incluído em Primeira fase: Itabaiana 3-2 América-SE (2007-01-25)
- jogo só no ogol, incluído em Primeira fase: Lagartense 1-1 Sergipe (2007-01-25)
- jogo só no ogol, incluído em Primeira fase: Olímpico-SE 2-1 Guarany-SE (2007-01-25)
- jogo só no ogol, incluído em Primeira fase: Pirambu 4-1 Guarany-SE (2007-01-28)
- jogo só no ogol, incluído em Primeira fase: Sergipe 3-3 Olímpico-SE (2007-01-28)
- jogo só no ogol, incluído em Primeira fase: América-SE 4-3 Lagartense (2007-01-28)
- jogo só no ogol, incluído em Primeira fase: São Cristóvão-SE 1-1 Itabaiana (2007-01-28)
- jogo só no ogol, incluído em Primeira fase: Amadense 2-0 Confiança (2007-01-28)
- jogo só no ogol, incluído em Primeira fase: Pirambu 0-2 Sergipe (2007-02-04)
- jogo só no ogol, incluído em Primeira fase: Guarany-SE 3-0 América-SE (2007-02-04)
- jogo só no ogol, incluído em Primeira fase: Olímpico-SE 2-0 São Cristóvão-SE (2007-02-04)
- jogo só no ogol, incluído em Primeira fase: Confiança 2-2 Lagartense (2007-02-04)
- jogo só no ogol, incluído em Primeira fase: Itabaiana 2-1 Amadense (2007-02-04)
- jogo só no ogol, incluído em Primeira fase: América-SE 0-0 Pirambu (2007-02-08)
- jogo só no ogol, incluído em Primeira fase: Sergipe 1-1 São Cristóvão-SE (2007-02-08)
- jogo só no ogol, incluído em Primeira fase: Guarany-SE 1-2 Confiança (2007-02-08)
- jogo só no ogol, incluído em Primeira fase: Amadense 1-1 Olímpico-SE (2007-02-08)
- jogo só no ogol, incluído em Primeira fase: Lagartense 0-1 Itabaiana (2007-02-08)
- jogo só no ogol, incluído em Primeira fase: Pirambu 5-4 Itabaiana (2007-02-11)
- jogo só no ogol, incluído em Primeira fase: Lagartense 1-2 Amadense (2007-02-11)
- jogo só no ogol, incluído em Primeira fase: Confiança 3-2 Olímpico-SE (2007-02-11)
- jogo só no ogol, incluído em Primeira fase: São Cristóvão-SE 2-0 Guarany-SE (2007-02-11)
- jogo só no ogol, incluído em Primeira fase: América-SE 2-1 Sergipe (2007-02-11)
- jogo só no ogol, incluído em Primeira fase: Itabaiana 4-0 Confiança (2007-02-24)
- jogo só no ogol, incluído em Primeira fase: Amadense 0-1 Pirambu (2007-02-25)
- jogo só no ogol, incluído em Primeira fase: Lagartense 1-0 São Cristóvão-SE (2007-02-25)
- jogo só no ogol, incluído em Primeira fase: Olímpico-SE 0-0 América-SE (2007-02-25)
- jogo só no ogol, incluído em Primeira fase: Sergipe 1-0 Guarany-SE (2007-02-25)
- jogo só no ogol, incluído em Primeira fase: Confiança 0-0 Sergipe (2007-03-03)
- jogo só no ogol, incluído em Primeira fase: São Cristóvão-SE 2-1 América-SE (2007-03-03)
- jogo só no ogol, incluído em Primeira fase: Olímpico-SE 1-0 Itabaiana (2007-03-04)
- jogo só no ogol, incluído em Primeira fase: Guarany-SE 0-0 Amadense (2007-03-04)
- jogo só no ogol, incluído em Primeira fase: Pirambu 1-2 Lagartense (2007-03-05)
- jogo só no ogol, incluído em Primeira fase: São Cristóvão-SE 0-0 Pirambu (2007-03-08)
- jogo só no ogol, incluído em Primeira fase: América-SE 0-0 Confiança (2007-03-08)
- jogo só no ogol, incluído em Primeira fase: Sergipe 2-0 Amadense (2007-03-08)
- jogo só no ogol, incluído em Primeira fase: Guarany-SE 2-1 Itabaiana (2007-03-08)
- jogo só no ogol, incluído em Primeira fase: Olímpico-SE 1-0 Lagartense (2007-03-08)
- jogo só no ogol, incluído em Primeira fase: Pirambu 6-3 Olímpico-SE (2007-03-11)
- jogo só no ogol, incluído em Primeira fase: Lagartense 1-0 Guarany-SE (2007-03-11)
- jogo só no ogol, incluído em Primeira fase: Itabaiana 0-2 Sergipe (2007-03-11)
- jogo só no ogol, incluído em Primeira fase: Amadense 0-0 América-SE (2007-03-11)
- jogo só no ogol, incluído em Primeira fase: Confiança 1-0 São Cristóvão-SE (2007-03-11)
- jogo só no ogol, incluído em Primeira fase: Pirambu 2-3 Confiança (2007-03-15)
- jogo só no ogol, incluído em Primeira fase: São Cristóvão-SE 1-1 Amadense (2007-03-15)
- jogo só no ogol, incluído em Primeira fase: América-SE 1-0 Itabaiana (2007-03-15)
- jogo só no ogol, incluído em Primeira fase: Sergipe 0-0 Lagartense (2007-03-15)
- jogo só no ogol, incluído em Primeira fase: Guarany-SE 1-1 Olímpico-SE (2007-03-15)
- jogo só no ogol, incluído em Primeira fase: Guarany-SE 3-1 Pirambu (2007-03-18)
- jogo só no ogol, incluído em Primeira fase: Olímpico-SE 2-1 Sergipe (2007-03-18)
- jogo só no ogol, incluído em Primeira fase: Lagartense 0-1 América-SE (2007-03-18)
- jogo só no ogol, incluído em Primeira fase: Itabaiana 1-1 São Cristóvão-SE (2007-03-18)
- jogo só no ogol, incluído em Primeira fase: Confiança 2-1 Amadense (2007-03-18)
- jogo só no ogol, incluído em Primeira fase: Sergipe 3-2 Pirambu (2007-03-22)
- jogo só no ogol, incluído em Primeira fase: América-SE 2-1 Guarany-SE (2007-03-22)
- jogo só no ogol, incluído em Primeira fase: São Cristóvão-SE 7-1 Olímpico-SE (2007-03-22)
- jogo só no ogol, incluído em Primeira fase: Lagartense 0-1 Confiança (2007-03-22)
- jogo só no ogol, incluído em Primeira fase: Amadense 0-1 Itabaiana (2007-03-22)
- jogo só no ogol, incluído em Primeira fase: Pirambu 1-1 América-SE (2007-03-25)
- jogo só no ogol, incluído em Primeira fase: São Cristóvão-SE 0-1 Sergipe (2007-03-25)
- jogo só no ogol, incluído em Primeira fase: Confiança 2-1 Guarany-SE (2007-03-25)
- jogo só no ogol, incluído em Primeira fase: Olímpico-SE 1-0 Amadense (2007-03-25)
- jogo só no ogol, incluído em Primeira fase: Itabaiana 3-0 Lagartense (2007-03-25)
- jogo só no ogol, incluído em Primeira fase: Itabaiana 1-0 Pirambu (2007-03-29)
- jogo só no ogol, incluído em Primeira fase: Amadense 0-0 Lagartense (2007-03-29)
- jogo só no ogol, incluído em Primeira fase: Olímpico-SE 1-1 Confiança (2007-03-29)
- jogo só no ogol, incluído em Primeira fase: Guarany-SE 1-0 São Cristóvão-SE (2007-03-29)
- jogo só no ogol, incluído em Primeira fase: Sergipe 0-1 América-SE (2007-03-29)
- jogo só no ogol, incluído em Primeira fase: Pirambu 5-0 Amadense (2007-04-01)
- jogo só no ogol, incluído em Primeira fase: Confiança 1-0 Itabaiana (2007-04-01)
- jogo só no ogol, incluído em Primeira fase: São Cristóvão-SE 0-0 Lagartense (2007-04-01)
- jogo só no ogol, incluído em Primeira fase: América-SE 2-0 Olímpico-SE (2007-04-01)
- jogo só no ogol, incluído em Primeira fase: Guarany-SE 2-1 Sergipe (2007-04-01)
- jogo só no ogol, incluído em Primeira fase: Sergipe 4-1 Confiança (2007-04-08)
- jogo só no ogol, incluído em Primeira fase: Lagartense 2-2 Pirambu (2007-04-08)
- jogo só no ogol, incluído em Primeira fase: Itabaiana 3-1 Olímpico-SE (2007-04-08)
- jogo só no ogol, incluído em Primeira fase: Amadense 1-2 Guarany-SE (2007-04-08)
- jogo só no ogol, incluído em Primeira fase: América-SE 2-0 São Cristóvão-SE (2007-04-08)
- jogo só no ogol, incluído em Primeira fase / Grupo QDF: América-SE 0-0 Itabaiana (2007-04-12)
- jogo só no ogol, incluído em Primeira fase / Grupo QDF: Confiança 0-3 Sergipe (2007-04-12)
- jogo só no ogol, incluído em Primeira fase / Grupo QDF: Sergipe 1-3 América-SE (2007-04-15)
- jogo só no ogol, incluído em Primeira fase / Grupo QDF: Itabaiana 0-1 Confiança (2007-04-15)
- jogo só no ogol, incluído em Primeira fase / Grupo QDF: Sergipe 3-2 Itabaiana (2007-04-18)
- jogo só no ogol, incluído em Primeira fase / Grupo QDF: Confiança 1-2 América-SE (2007-04-19)
- jogo só no ogol, incluído em Primeira fase / Grupo QDF: América-SE 2-3 Confiança (2007-04-22)
- jogo só no ogol, incluído em Primeira fase / Grupo QDF: Itabaiana 1-0 Sergipe (2007-04-22)
- jogo só no ogol, incluído em Primeira fase / Grupo QDF: Confiança 2-1 Itabaiana (2007-04-25)
- jogo só no ogol, incluído em Primeira fase / Grupo QDF: América-SE 2-1 Sergipe (2007-04-25)
- jogo só no ogol, incluído em Primeira fase / Grupo QDF: Sergipe 2-0 Confiança (2007-04-29)
- jogo só no ogol, incluído em Primeira fase / Grupo QDF: Itabaiana 1-1 América-SE (2007-04-29)
- campeão pela lista oficial, América-SE; o 1º pela soma dos jogos da última fase é Confiança (desempate, jogo extra ou pontos tirados fora de campo)

### 2008

- tabela publicada x jogos — Primeira fase / -: Confiança tabela [18, 14, 1, 3, 33, 14] jogos [18, 14, 1, 3, 33, 13] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: São Domingos-SE tabela [18, 6, 5, 7, 25, 27] jogos [18, 6, 5, 7, 24, 27] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Boca Júnior-SE tabela [18, 1, 2, 15, 14, 42] jogos [18, 1, 2, 15, 14, 43] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Confiança tabela [18, 14, 1, 3, 33, 14] jogos [18, 14, 1, 3, 33, 13] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: São Domingos-SE tabela [18, 6, 5, 7, 25, 27] jogos [18, 6, 5, 7, 24, 27] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Boca Júnior-SE tabela [18, 1, 2, 15, 14, 42] jogos [18, 1, 2, 15, 14, 43] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Confiança tabela [24, 18, 1, 5, 45, 23] jogos [24, 18, 1, 5, 45, 21] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: São Domingos-SE tabela [18, 6, 5, 7, 25, 27] jogos [18, 6, 5, 7, 24, 27] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Boca Júnior-SE tabela [18, 1, 2, 15, 14, 42] jogos [18, 1, 2, 15, 14, 43] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- placar corrigido pelo ogol — Itabaiana x Confiança (2008-05-01): RSSSF 1-1, ogol 0-3; fica o do ogol, que fecha com a tabela publicada

### 2009

- tabela publicada x jogos — Primeira fase / -: São Domingos-SE tabela [18, 6, 5, 7, 30, 29] jogos [19, 6, 5, 8, 29, 35] — a tabela conta 18 jogos e as fontes trazem 19
- tabela publicada x jogos — Primeira fase / -: América-SE tabela [18, 6, 5, 7, 22, 24] jogos [18, 6, 5, 7, 21, 22] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Guarany-SE tabela [18, 5, 4, 9, 28, 40] jogos [18, 5, 5, 8, 21, 26] — placar diverge entre RSSSF e ogol em São Domingos-SE x Guarany-SE (2-0 x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: São Cristóvão-SE tabela [18, 4, 5, 9, 15, 29] jogos [17, 4, 5, 8, 15, 24] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Canindé tabela [18, 3, 7, 8, 17, 25] jogos [18, 3, 6, 9, 24, 38] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: São Domingos-SE tabela [18, 6, 5, 7, 30, 29] jogos [19, 6, 5, 8, 29, 35] — a tabela conta 18 jogos e as fontes trazem 19
- tabela publicada x jogos — Primeira fase / -: América-SE tabela [18, 6, 5, 7, 22, 24] jogos [18, 6, 5, 7, 21, 22] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Guarany-SE tabela [18, 5, 4, 9, 28, 40] jogos [18, 5, 5, 8, 21, 26] — placar diverge entre RSSSF e ogol em São Domingos-SE x Guarany-SE (2-0 x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: São Cristóvão-SE tabela [18, 4, 5, 9, 15, 29] jogos [17, 4, 5, 8, 15, 24] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — Primeira fase / -: Canindé tabela [18, 3, 7, 8, 17, 25] jogos [18, 3, 6, 9, 24, 38] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: São Domingos-SE tabela [18, 6, 5, 7, 30, 29] jogos [19, 6, 5, 8, 29, 35] — a tabela conta 18 jogos e as fontes trazem 19
- tabela publicada x jogos — Fase final / -: América-SE tabela [18, 6, 5, 7, 22, 24] jogos [18, 6, 5, 7, 21, 22] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Guarany-SE tabela [18, 5, 4, 9, 28, 40] jogos [18, 5, 5, 8, 21, 26] — placar diverge entre RSSSF e ogol em São Domingos-SE x Guarany-SE (2-0 x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: São Cristóvão-SE tabela [18, 4, 5, 9, 15, 29] jogos [17, 4, 5, 8, 15, 24] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase final / -: Canindé tabela [18, 3, 7, 8, 17, 25] jogos [18, 3, 6, 9, 24, 38] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- placar diferente no ogol — São Domingos-SE x Guarany-SE (2009-01-25): RSSSF 2-0, ogol 3-0; fica o da RSSSF
- placar diferente no ogol — São Domingos-SE x São Cristóvão-SE (2009-04-02): RSSSF 2-1, ogol 3-1; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 2 jogos (ex.: Itabaiana x Confiança, ogol 2009-04-30); fica a do ogol
- adversário diferente no ogol — RSSSF Sergipe 6-0 São Domingos-SE, ogol Sergipe 6-0 São Cristóvão-SE (2009-03-22); fica a RSSSF

### 2010

- jogo só no ogol, incluído em Primeira fase: Itabaiana 1-2 Olímpico-SE (2010-01-15)
- jogo só no ogol, incluído em Primeira fase: River Plate-SE 3-4 Confiança (2010-01-16)
- jogo só no ogol, incluído em Primeira fase: Riachuelo-SE 1-1 Sete de Junho (2010-01-17)
- jogo só no ogol, incluído em Primeira fase: América-SE 3-3 São Domingos-SE (2010-01-17)
- jogo só no ogol, incluído em Primeira fase: Sergipe 0-1 Guarany-SE (2010-01-17)
- jogo só no ogol, incluído em Primeira fase: Confiança 2-0 América-SE (2010-01-28)
- jogo só no ogol, incluído em Primeira fase: São Domingos-SE 0-0 Itabaiana (2010-01-28)
- jogo só no ogol, incluído em Primeira fase: Olímpico-SE 2-2 Sergipe (2010-01-28)
- jogo só no ogol, incluído em Primeira fase: Sete de Junho 2-2 River Plate-SE (2010-01-28)
- jogo só no ogol, incluído em Primeira fase: Guarany-SE 0-1 Riachuelo-SE (2010-01-28)
- jogo só no ogol, incluído em Primeira fase: São Domingos-SE 1-2 Confiança (2010-01-31)
- jogo só no ogol, incluído em Primeira fase: Itabaiana 2-1 Guarany-SE (2010-01-31)
- jogo só no ogol, incluído em Primeira fase: Riachuelo-SE 0-0 River Plate-SE (2010-01-31)
- jogo só no ogol, incluído em Primeira fase: Sergipe 1-0 Sete de Junho (2010-01-31)
- jogo só no ogol, incluído em Primeira fase: América-SE 0-2 Olímpico-SE (2010-01-31)
- jogo só no ogol, incluído em Primeira fase: Sete de Junho 0-0 Itabaiana (2010-02-03)
- jogo só no ogol, incluído em Primeira fase: Riachuelo-SE 0-2 São Domingos-SE (2010-02-03)
- jogo só no ogol, incluído em Primeira fase: River Plate-SE 2-0 Olímpico-SE (2010-02-03)
- jogo só no ogol, incluído em Primeira fase: Confiança 3-1 Riachuelo-SE (2010-02-07)
- jogo só no ogol, incluído em Primeira fase: River Plate-SE 3-1 Sergipe (2010-02-07)
- jogo só no ogol, incluído em Primeira fase: Olímpico-SE 2-0 São Domingos-SE (2010-02-07)
- jogo só no ogol, incluído em Primeira fase: Guarany-SE 0-2 América-SE (2010-02-07)
- jogo só no ogol, incluído em Primeira fase: Sete de Junho 2-2 Guarany-SE (2010-02-10)
- jogo só no ogol, incluído em Primeira fase: Itabaiana 2-1 Confiança (2010-02-10)
- jogo só no ogol, incluído em Primeira fase: São Domingos-SE 1-1 Sergipe (2010-02-13)
- jogo só no ogol, incluído em Primeira fase: Olímpico-SE 3-2 Riachuelo-SE (2010-02-13)
- jogo só no ogol, incluído em Primeira fase: Guarany-SE 1-0 River Plate-SE (2010-02-13)
- jogo só no ogol, incluído em Primeira fase: América-SE 2-1 Itabaiana (2010-02-13)
- jogo só no ogol, incluído em Primeira fase: Confiança 2-3 Sete de Junho (2010-02-13)
- jogo só no ogol, incluído em Primeira fase: Sete de Junho 0-2 Olímpico-SE (2010-02-17)
- jogo só no ogol, incluído em Primeira fase: Guarany-SE 2-2 Confiança (2010-02-17)
- jogo só no ogol, incluído em Primeira fase: Riachuelo-SE 2-0 América-SE (2010-02-17)
- jogo só no ogol, incluído em Primeira fase: Sergipe 0-2 Itabaiana (2010-02-17)
- jogo só no ogol, incluído em Primeira fase: River Plate-SE 1-0 São Domingos-SE (2010-02-18)
- jogo só no ogol, incluído em Primeira fase: Confiança 0-0 Sergipe (2010-02-21)
- jogo só no ogol, incluído em Primeira fase: São Domingos-SE 3-0 Sete de Junho (2010-02-21)
- jogo só no ogol, incluído em Primeira fase: Olímpico-SE 0-1 Guarany-SE (2010-02-21)
- jogo só no ogol, incluído em Primeira fase: Itabaiana 5-0 Riachuelo-SE (2010-02-21)
- jogo só no ogol, incluído em Primeira fase: América-SE 1-0 River Plate-SE (2010-02-21)
- jogo só no ogol, incluído em Primeira fase: Sergipe 5-4 América-SE (2010-02-25)
- jogo só no ogol, incluído em Primeira fase: Olímpico-SE 2-1 Confiança (2010-02-27)
- jogo só no ogol, incluído em Primeira fase: River Plate-SE 2-1 Itabaiana (2010-02-27)
- jogo só no ogol, incluído em Primeira fase: Sete de Junho 0-2 América-SE (2010-02-28)
- jogo só no ogol, incluído em Primeira fase: Sergipe 1-1 Riachuelo-SE (2010-02-28)
- jogo só no ogol, incluído em Primeira fase: Confiança 0-1 River Plate-SE (2010-03-03)
- jogo só no ogol, incluído em Primeira fase: São Domingos-SE 0-1 América-SE (2010-03-04)
- jogo só no ogol, incluído em Primeira fase: Sete de Junho 1-0 Riachuelo-SE (2010-03-04)
- jogo só no ogol, incluído em Primeira fase: Guarany-SE 1-1 Sergipe (2010-03-04)
- jogo só no ogol, incluído em Primeira fase: América-SE 1-1 Confiança (2010-03-07)
- jogo só no ogol, incluído em Primeira fase: Riachuelo-SE 2-2 Guarany-SE (2010-03-07)
- jogo só no ogol, incluído em Primeira fase: Itabaiana 2-1 São Domingos-SE (2010-03-07)
- jogo só no ogol, incluído em Primeira fase: Sergipe 3-3 Olímpico-SE (2010-03-07)
- jogo só no ogol, incluído em Primeira fase: River Plate-SE 1-0 Sete de Junho (2010-03-08)
- jogo só no ogol, incluído em Primeira fase: Olímpico-SE 0-1 Itabaiana (2010-03-10)
- jogo só no ogol, incluído em Primeira fase: Guarany-SE 2-2 São Domingos-SE (2010-03-10)
- jogo só no ogol, incluído em Primeira fase: Olímpico-SE 2-2 América-SE (2010-03-13)
- jogo só no ogol, incluído em Primeira fase: Guarany-SE 1-1 Itabaiana (2010-03-14)
- jogo só no ogol, incluído em Primeira fase: Sete de Junho 4-2 Sergipe (2010-03-14)
- jogo só no ogol, incluído em Primeira fase: River Plate-SE 2-0 Riachuelo-SE (2010-03-14)
- jogo só no ogol, incluído em Primeira fase: Confiança 3-2 São Domingos-SE (2010-03-14)
- jogo só no ogol, incluído em Primeira fase: Itabaiana 1-0 Sete de Junho (2010-03-17)
- jogo só no ogol, incluído em Primeira fase: América-SE 2-2 Guarany-SE (2010-03-18)
- jogo só no ogol, incluído em Primeira fase: São Domingos-SE 1-0 Olímpico-SE (2010-03-18)
- jogo só no ogol, incluído em Primeira fase: Riachuelo-SE 0-0 Confiança (2010-03-18)
- jogo só no ogol, incluído em Primeira fase: Sergipe 2-0 River Plate-SE (2010-03-18)
- jogo só no ogol, incluído em Primeira fase: São Domingos-SE 2-1 Riachuelo-SE (2010-03-21)
- jogo só no ogol, incluído em Primeira fase: Olímpico-SE 1-1 River Plate-SE (2010-03-21)
- jogo só no ogol, incluído em Primeira fase: América-SE 0-2 Sergipe (2010-03-21)
- jogo só no ogol, incluído em Primeira fase: Guarany-SE 1-2 Sete de Junho (2010-03-21)
- jogo só no ogol, incluído em Primeira fase: Confiança 1-3 Itabaiana (2010-03-21)
- jogo só no ogol, incluído em Primeira fase: Sete de Junho 2-2 Confiança (2010-03-24)
- jogo só no ogol, incluído em Primeira fase: Riachuelo-SE 0-2 Olímpico-SE (2010-03-24)
- jogo só no ogol, incluído em Primeira fase: Itabaiana 1-2 América-SE (2010-03-24)
- jogo só no ogol, incluído em Primeira fase: Sergipe 1-2 São Domingos-SE (2010-03-25)
- jogo só no ogol, incluído em Primeira fase: Confiança 4-0 Guarany-SE (2010-03-28)
- jogo só no ogol, incluído em Primeira fase: São Domingos-SE 0-2 River Plate-SE (2010-03-28)
- jogo só no ogol, incluído em Primeira fase: Olímpico-SE 2-0 Sete de Junho (2010-03-28)
- jogo só no ogol, incluído em Primeira fase: América-SE 2-0 Riachuelo-SE (2010-03-28)
- jogo só no ogol, incluído em Primeira fase: Itabaiana 1-2 Sergipe (2010-03-28)
- jogo só no ogol, incluído em Primeira fase: River Plate-SE 1-2 Guarany-SE (2010-04-01)
- jogo só no ogol, incluído em Primeira fase: River Plate-SE 2-0 América-SE (2010-04-04)
- jogo só no ogol, incluído em Primeira fase: Sete de Junho 2-3 São Domingos-SE (2010-04-04)
- jogo só no ogol, incluído em Primeira fase: Riachuelo-SE 0-2 Itabaiana (2010-04-04)
- jogo só no ogol, incluído em Primeira fase: Guarany-SE 2-2 Olímpico-SE (2010-04-04)
- jogo só no ogol, incluído em Primeira fase: Sergipe 1-3 Confiança (2010-04-04)
- jogo só no ogol, incluído em Primeira fase: Itabaiana 1-3 River Plate-SE (2010-04-08)
- jogo só no ogol, incluído em Primeira fase: São Domingos-SE 2-0 Guarany-SE (2010-04-08)
- jogo só no ogol, incluído em Primeira fase: Confiança 3-2 Olímpico-SE (2010-04-09)
- jogo só no ogol, incluído em Segunda fase: Olímpico-SE 1-1 Itabaiana (2010-04-11)
- jogo só no ogol, incluído em Segunda fase: River Plate-SE 2-2 Confiança (2010-04-15)
- jogo só no ogol, incluído em Primeira fase: Riachuelo-SE 0-0 Sergipe (2010-04-15)
- jogo só no ogol, incluído em Primeira fase: América-SE 4-2 Sete de Junho (2010-04-15)
- jogo só no ogol, incluído em Segunda fase: Itabaiana 1-2 River Plate-SE (2010-04-17)
- jogo só no ogol, incluído em Segunda fase: Confiança 1-2 Olímpico-SE (2010-04-18)
- jogo só no ogol, incluído em Segunda fase: Olímpico-SE 0-0 River Plate-SE (2010-04-25)
- jogo só no ogol, incluído em Segunda fase: Confiança 3-1 Itabaiana (2010-04-25)
- jogo só no ogol, incluído em Segunda fase: River Plate-SE 2-1 Olímpico-SE (2010-05-02)
- jogo só no ogol, incluído em Segunda fase: Itabaiana 0-1 Confiança (2010-05-02)
- jogo só no ogol, incluído em Segunda fase: Itabaiana 0-0 Olímpico-SE (2010-05-06)
- jogo só no ogol, incluído em Segunda fase: Confiança 0-1 River Plate-SE (2010-05-07)
- jogo só no ogol, incluído em Segunda fase: Olímpico-SE 2-3 Confiança (2010-05-09)
- jogo só no ogol, incluído em Segunda fase: River Plate-SE 1-1 Itabaiana (2010-05-09)

### 2011

- tabela publicada x jogos — Primeira fase / Grupo A: São Domingos-SE tabela [10, 5, 2, 3, 12, 7] jogos [8, 2, 6, 0, 9, 4] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: Guarany-SE tabela [10, 4, 4, 2, 13, 13] jogos [8, 2, 3, 3, 6, 16] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: Confiança tabela [10, 3, 5, 2, 16, 13] jogos [8, 3, 5, 0, 15, 8] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: Itabaiana tabela [10, 2, 6, 2, 9, 8] jogos [8, 1, 6, 1, 9, 5] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: América-SE tabela [10, 3, 1, 6, 12, 18] jogos [8, 1, 2, 5, 8, 14] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: River Plate-SE tabela [10, 4, 4, 2, 15, 11] jogos [8, 5, 2, 1, 23, 5] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: Socorrense-SE tabela [10, 4, 2, 4, 14, 16] jogos [8, 1, 3, 4, 6, 11] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: Olímpico-SE tabela [10, 3, 3, 4, 9, 10] jogos [8, 3, 1, 4, 8, 12] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: Sergipe tabela [10, 2, 5, 3, 11, 13] jogos [8, 3, 3, 2, 9, 12] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo B: Estanciano tabela [10, 2, 4, 4, 10, 12] jogos [8, 1, 5, 2, 7, 13] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / Grupo A: América-SE tabela [8, 1, 2, 5, 8, 13] jogos [8, 1, 2, 5, 8, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo A: América-SE tabela [8, 1, 2, 5, 8, 13] jogos [8, 1, 2, 5, 8, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: Estanciano tabela [8, 1, 5, 2, 7, 14] jogos [8, 1, 5, 2, 7, 13] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: Estanciano tabela [8, 1, 5, 2, 7, 14] jogos [8, 1, 5, 2, 7, 13] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: São Domingos-SE tabela [28, 11, 12, 5, 33, 22] jogos [28, 11, 12, 5, 34, 22] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Guarany-SE tabela [20, 6, 8, 6, 19, 31] jogos [20, 6, 8, 6, 20, 31] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Socorrense-SE tabela [20, 6, 5, 9, 22, 28] jogos [20, 6, 5, 9, 22, 29] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Estanciano tabela [18, 3, 9, 6, 17, 26] jogos [18, 3, 9, 6, 17, 25] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- placar corrigido pelo ogol — Socorrense-SE x Confiança (2011-03-05): RSSSF 0-1, ogol 1-0; fica o do ogol, que fecha com a tabela publicada
- data diferente entre RSSSF e ogol (mais de 3 dias) em 2 jogos (ex.: Guarany-SE x América-SE, ogol 2011-04-30); fica a do ogol
- vencedor da final pelos jogos (São Domingos-SE) diferente do campeão oficial (River Plate-SE); fica o oficial

### 2012

- tabela publicada x jogos — Primeira fase / -: Itabaiana tabela [10, 6, 2, 2, 15, 9] jogos [24, 12, 7, 5, 30, 18] — a tabela conta 10 jogos e as fontes trazem 24
- tabela publicada x jogos — Primeira fase / -: São Domingos-SE tabela [10, 6, 0, 4, 17, 13] jogos [24, 13, 4, 7, 44, 26] — a tabela conta 10 jogos e as fontes trazem 24
- tabela publicada x jogos — Primeira fase / -: Lagarto tabela [10, 4, 1, 5, 11, 14] jogos [18, 5, 4, 9, 15, 25] — a tabela conta 10 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Guarany-SE tabela [10, 3, 3, 4, 6, 6] jogos [18, 3, 6, 9, 12, 19] — a tabela conta 10 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Sergipe tabela [10, 0, 2, 8, 7, 20] jogos [20, 5, 3, 12, 17, 31] — a tabela conta 10 jogos e as fontes trazem 20
- tabela publicada x jogos — Primeira fase / -: Socorrense-SE tabela [10, 6, 2, 2, 12, 7] jogos [22, 9, 7, 6, 25, 25] — a tabela conta 10 jogos e as fontes trazem 22
- tabela publicada x jogos — Primeira fase / -: River Plate-SE tabela [10, 6, 1, 3, 19, 11] jogos [22, 10, 4, 8, 27, 22] — a tabela conta 10 jogos e as fontes trazem 22
- tabela publicada x jogos — Primeira fase / -: Confiança tabela [10, 6, 1, 3, 15, 7] jogos [24, 13, 7, 4, 32, 16] — a tabela conta 10 jogos e as fontes trazem 24
- tabela publicada x jogos — Primeira fase / -: Olímpico-SE tabela [10, 3, 2, 5, 8, 16] jogos [18, 4, 6, 8, 13, 21] — a tabela conta 10 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Sete de Junho tabela [10, 2, 2, 6, 8, 15] jogos [18, 4, 4, 10, 13, 25] — a tabela conta 10 jogos e as fontes trazem 18
- 4 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- jogo só no ogol, incluído em First Phase / Group A: São Domingos-SE 2-0 Itabaiana (2012-04-01)
- jogo só no ogol, incluído em First Phase: Guarany-SE 0-1 Sergipe (2012-04-01)
- jogo só no ogol, incluído em First Phase: Olímpico-SE 0-0 Socorrense-SE (2012-04-01)
- jogo só no ogol, incluído em First Phase / Group B: River Plate-SE 0-0 Sete de Junho (2012-04-02)
- jogo só no ogol, incluído em First Phase / Group A: Lagarto 0-4 São Domingos-SE (2012-04-04)
- jogo só no ogol, incluído em First Phase / Group B: Confiança 1-0 River Plate-SE (2012-04-06)
- jogo só no ogol, incluído em First Phase: Sete de Junho 1-1 Olímpico-SE (2012-04-06)
- jogo só no ogol, incluído em First Phase: Itabaiana 1-1 Guarany-SE (2012-04-06)
- jogo só no ogol, incluído em First Phase: Guarany-SE 1-1 Lagarto (2012-04-08)
- jogo só no ogol, incluído em First Phase / Group B: Socorrense-SE 3-1 Sete de Junho (2012-04-08)
- jogo só no ogol, incluído em First Phase: Olímpico-SE 0-0 Confiança (2012-04-08)
- jogo só no ogol, incluído em First Phase / Group A: Sergipe 1-2 Itabaiana (2012-04-08)
- jogo só no ogol, incluído em First Phase / Group A: Lagarto 1-2 Sergipe (2012-04-11)
- jogo só no ogol, incluído em First Phase: São Domingos-SE 2-1 Guarany-SE (2012-04-11)
- jogo só no ogol, incluído em First Phase / Group B: Confiança 0-0 Socorrense-SE (2012-04-11)
- jogo só no ogol, incluído em First Phase: River Plate-SE 1-0 Olímpico-SE (2012-04-13)
- jogo só no ogol, incluído em First Phase / Group A: São Domingos-SE 0-0 Sergipe (2012-04-15)
- jogo só no ogol, incluído em First Phase / Group A: Lagarto 0-0 Itabaiana (2012-04-15)
- jogo só no ogol, incluído em First Phase / Group B: Confiança 3-0 Sete de Junho (2012-04-15)
- jogo só no ogol, incluído em First Phase / Group B: River Plate-SE 4-1 Socorrense-SE (2012-04-17)
- jogo só no ogol, incluído em First Phase / Group A: Itabaiana 1-0 São Domingos-SE (2012-04-19)
- jogo só no ogol, incluído em First Phase: Sergipe 2-0 Guarany-SE (2012-04-19)
- jogo só no ogol, incluído em First Phase: Socorrense-SE 1-1 Olímpico-SE (2012-04-19)
- jogo só no ogol, incluído em First Phase / Group B: Sete de Junho 0-1 River Plate-SE (2012-04-20)
- jogo só no ogol, incluído em First Phase / Group A: São Domingos-SE 2-0 Lagarto (2012-04-21)
- jogo só no ogol, incluído em First Phase: Guarany-SE 1-3 Itabaiana (2012-04-21)
- jogo só no ogol, incluído em First Phase: Olímpico-SE 0-1 Sete de Junho (2012-04-22)
- jogo só no ogol, incluído em First Phase / Group B: River Plate-SE 0-0 Confiança (2012-04-24)
- jogo só no ogol, incluído em First Phase: Lagarto 1-0 Guarany-SE (2012-04-25)
- jogo só no ogol, incluído em First Phase / Group B: Sete de Junho 2-0 Socorrense-SE (2012-04-25)
- jogo só no ogol, incluído em First Phase: Confiança 1-0 Olímpico-SE (2012-04-26)
- jogo só no ogol, incluído em First Phase / Group A: Itabaiana 0-1 Sergipe (2012-04-27)
- jogo só no ogol, incluído em First Phase / Group A: Sergipe 2-1 Lagarto (2012-04-29)
- jogo só no ogol, incluído em First Phase: Guarany-SE 2-2 São Domingos-SE (2012-04-29)
- jogo só no ogol, incluído em First Phase / Group B: Socorrense-SE 3-3 Confiança (2012-04-29)
- jogo só no ogol, incluído em First Phase: Olímpico-SE 3-0 River Plate-SE (2012-04-29)
- jogo só no ogol, incluído em Semifinal: Sergipe 0-1 Confiança (2012-05-03)
- jogo só no ogol, incluído em Disputa do 3º lugar: River Plate-SE 2-1 São Domingos-SE (2012-05-04)
- jogo só no ogol, incluído em Disputa do 3º lugar: São Domingos-SE 3-0 River Plate-SE (2012-05-06)
- jogo só no ogol, incluído em Semifinal: Confiança 1-0 Sergipe (2012-05-06)
- jogo só no ogol, incluído em First Phase: São Domingos-SE 0-0 Confiança (2012-05-09)
- jogo só no ogol, incluído em First Phase: Confiança 3-3 São Domingos-SE (2012-05-13)
- jogo só no ogol, incluído em Final: Itabaiana 3-1 Confiança (2012-05-17)
- jogo só no ogol, incluído em Final: Confiança 1-0 Itabaiana (2012-05-20)

### 2013

- placar diferente no ogol — Sergipe x River Plate-SE (2013-02-17): RSSSF 1-0, ogol 1-1; fica o da RSSSF

### 2014

- tabela publicada x jogos — Primeira fase / -: Estanciano tabela [6, 5, 0, 1, 12, 5] jogos [27, 18, 2, 7, 36, 34] — a tabela conta 6 jogos e as fontes trazem 27
- tabela publicada x jogos — Primeira fase / -: Amadense tabela [6, 3, 2, 1, 12, 5] jogos [27, 10, 7, 10, 25, 34] — a tabela conta 6 jogos e as fontes trazem 27
- tabela publicada x jogos — Primeira fase / -: Lagarto tabela [6, 2, 2, 2, 9, 5] jogos [24, 7, 8, 9, 21, 34] — a tabela conta 6 jogos e as fontes trazem 24
- tabela publicada x jogos — Primeira fase / -: Olímpico-SE tabela [6, 0, 0, 6, 0, 18] jogos [24, 0, 0, 24, 0, 0] — a tabela conta 6 jogos e as fontes trazem 24
- tabela publicada x jogos — Segunda fase / -: Sergipe tabela [18, 13, 3, 2, 46, 13] jogos [20, 13, 4, 3, 42, 16] — a tabela conta 18 jogos e as fontes trazem 20
- tabela publicada x jogos — Segunda fase / -: Confiança tabela [18, 13, 2, 3, 42, 18] jogos [22, 16, 2, 4, 43, 22] — a tabela conta 18 jogos e as fontes trazem 22
- tabela publicada x jogos — Segunda fase / -: Estanciano tabela [18, 12, 2, 4, 33, 23] jogos [27, 18, 2, 7, 36, 34] — a tabela conta 18 jogos e as fontes trazem 27
- tabela publicada x jogos — Segunda fase / -: Socorrense-SE tabela [18, 9, 3, 6, 28, 19] jogos [29, 13, 6, 10, 31, 30] — a tabela conta 18 jogos e as fontes trazem 29
- tabela publicada x jogos — Segunda fase / -: Itabaiana tabela [18, 9, 1, 8, 25, 19] jogos [27, 13, 3, 11, 35, 28] — a tabela conta 18 jogos e as fontes trazem 27
- tabela publicada x jogos — Segunda fase / -: Lagarto tabela [18, 5, 6, 7, 24, 29] jogos [24, 7, 8, 9, 21, 34] — a tabela conta 18 jogos e as fontes trazem 24
- tabela publicada x jogos — Segunda fase / -: Coritiba-SE tabela [18, 6, 2, 10, 19, 24] jogos [24, 9, 3, 12, 22, 34] — a tabela conta 18 jogos e as fontes trazem 24
- tabela publicada x jogos — Segunda fase / -: Amadense tabela [18, 5, 4, 9, 20, 27] jogos [27, 10, 7, 10, 25, 34] — a tabela conta 18 jogos e as fontes trazem 27
- tabela publicada x jogos — Segunda fase / -: Canindé tabela [18, 5, 3, 10, 26, 37] jogos [24, 6, 3, 15, 25, 48] — a tabela conta 18 jogos e as fontes trazem 24
- tabela publicada x jogos — Segunda fase / -: Olímpico-SE tabela [18, 0, 0, 18, 0, 54] jogos [24, 0, 0, 24, 0, 0] — a tabela conta 18 jogos e as fontes trazem 24
- mando invertido no ogol — RSSSF Amadense 2-2 Itabaiana, ogol Itabaiana 2-2 Amadense (2014-02-09); fica a RSSSF

### 2015

- 1 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- jogo só no ogol, incluído em FIRST STAGE:: Boquinhense 1-0 Boca Júnior-SE (2015-03-21)
- jogo só no ogol, incluído em SEMIFINAL STAGE:: Lagarto 1-0 Socorrense-SE (2015-04-09)
- jogo só no ogol, incluído em SEMIFINAL STAGE:: Confiança 4-1 Estanciano (2015-04-09)
- jogo só no ogol, incluído em SEMIFINAL STAGE:: Estanciano 0-0 Socorrense-SE (2015-04-12)
- jogo só no ogol, incluído em SEMIFINAL STAGE:: Socorrense-SE 1-2 Estanciano (2015-04-18)
- jogo só no ogol, incluído em SEMIFINAL STAGE:: Confiança 2-0 Lagarto (2015-04-19)
- jogo só no ogol, incluído em SEMIFINAL STAGE:: Lagarto 0-1 Confiança (2015-04-19)
- jogo só no ogol, incluído em SEMIFINAL STAGE:: Socorrense-SE 1-1 Lagarto (2015-04-23)
- jogo só no ogol, incluído em SEMIFINAL STAGE:: Estanciano 0-1 Confiança (2015-04-24)
- jogo só no ogol, incluído em SEMIFINAL STAGE:: Lagarto 2-1 Estanciano (2015-04-26)
- jogo só no ogol, incluído em SEMIFINAL STAGE:: Confiança 4-0 Socorrense-SE (2015-04-26)
- jogo só no ogol, incluído em Final: Estanciano 0-1 Confiança (2015-05-02)
- jogo só no ogol, incluído em Final: Confiança 4-0 Estanciano (2015-05-09)
- 1 datas corrigidas (datas_corrigidas.csv; ex.: Lagarto x Confiança 2015-04-19 -> 2015-04-12, Futebol Nacional (dois jogos do confronto no mesmo dia))

### 2016

- tabela publicada x jogos — Primeira fase / -: Confiança tabela [8, 6, 1, 1, 18, 6] jogos [7, 5, 1, 1, 15, 6] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — Primeira fase / -: Guarany-SE tabela [8, 1, 3, 4, 7, 14] jogos [7, 0, 3, 4, 4, 14] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — Primeira fase / -: Socorrense-SE tabela [8, 1, 2, 5, 4, 15] jogos [6, 1, 2, 3, 4, 9] — a tabela conta 8 jogos e as fontes trazem 6
- jogo só no ogol, incluído em FIRST STAGE: Socorrense-SE 0-3 Confiança (2016-01-28)
- jogo só no ogol, incluído em FIRST STAGE: Guarany-SE 3-0 Socorrense-SE (2016-01-31)
- jogo só no ogol, incluído em FIRST STAGE: Guarany-SE 1-1 Itabaiana (2016-03-06)
- jogo só no ogol, incluído em FIRST STAGE: Sergipe 1-1 Amadense (2016-03-06)
- jogo só no ogol, incluído em FIRST STAGE: Lagarto 2-2 Confiança (2016-03-06)
- jogo só no ogol, incluído em FIRST STAGE: Socorrense-SE 3-0 Boca Júnior-SE (2016-03-06)
- jogo só no ogol, incluído em FIRST STAGE: Dorense 2-0 Estanciano (2016-03-06)
- jogo só no ogol, incluído em FIRST STAGE: Boca Júnior-SE 0-0 Sergipe (2016-03-12)
- jogo só no ogol, incluído em FIRST STAGE: Socorrense-SE 1-1 Guarany-SE (2016-03-12)
- jogo só no ogol, incluído em FIRST STAGE: Dorense 0-0 Itabaiana (2016-03-12)
- jogo só no ogol, incluído em FIRST STAGE: Amadense 1-1 Lagarto (2016-03-12)
- jogo só no ogol, incluído em FIRST STAGE: Confiança 3-0 Estanciano (2016-03-12)
- jogo só no ogol, incluído em FIRST STAGE: Estanciano 0-0 Dorense (2016-03-19)
- jogo só no ogol, incluído em FIRST STAGE: Guarany-SE 1-2 Amadense (2016-03-19)
- jogo só no ogol, incluído em FIRST STAGE: Lagarto 1-1 Socorrense-SE (2016-03-19)
- jogo só no ogol, incluído em FIRST STAGE: Itabaiana 4-2 Boca Júnior-SE (2016-03-20)
- jogo só no ogol, incluído em FIRST STAGE: Sergipe 2-1 Confiança (2016-03-20)
- jogo só no ogol, incluído em FIRST STAGE: Estanciano 1-2 Sergipe (2016-03-26)
- jogo só no ogol, incluído em FIRST STAGE: Dorense 1-0 Boca Júnior-SE (2016-03-26)
- jogo só no ogol, incluído em FIRST STAGE: Amadense 4-0 Socorrense-SE (2016-03-26)
- jogo só no ogol, incluído em FIRST STAGE: Confiança 0-2 Itabaiana (2016-03-27)
- jogo só no ogol, incluído em FIRST STAGE: Lagarto 1-2 Guarany-SE (2016-03-27)
- jogo só no ogol, incluído em FIRST STAGE: Boca Júnior-SE 4-2 Confiança (2016-03-31)
- jogo só no ogol, incluído em FIRST STAGE: Sergipe 4-3 Dorense (2016-03-31)
- jogo só no ogol, incluído em FIRST STAGE: Itabaiana 1-0 Estanciano (2016-03-31)
- jogo só no ogol, incluído em FIRST STAGE: Estanciano 0-2 Boca Júnior-SE (2016-04-01)
- jogo só no ogol, incluído em FIRST STAGE: Dorense 0-3 Confiança (2016-04-02)
- jogo só no ogol, incluído em FIRST STAGE: Guarany-SE 0-0 Lagarto (2016-04-02)
- jogo só no ogol, incluído em FIRST STAGE: Socorrense-SE 3-0 Amadense (2016-04-02)
- jogo só no ogol, incluído em FIRST STAGE: Itabaiana 1-1 Sergipe (2016-04-03)
- jogo só no ogol, incluído em FIRST STAGE: Boca Júnior-SE 2-1 Estanciano (2016-04-09)
- jogo só no ogol, incluído em FIRST STAGE: Socorrense-SE 0-3 Lagarto (2016-04-09)
- jogo só no ogol, incluído em FIRST STAGE: Amadense 1-0 Guarany-SE (2016-04-10)
- jogo só no ogol, incluído em FIRST STAGE: Sergipe 1-1 Itabaiana (2016-04-10)
- jogo só no ogol, incluído em FIRST STAGE: Confiança 3-1 Dorense (2016-04-12)
- jogo só no ogol, incluído em FIRST STAGE: Dorense 2-3 Sergipe (2016-04-16)
- jogo só no ogol, incluído em FIRST STAGE: Guarany-SE 2-1 Socorrense-SE (2016-04-16)
- jogo só no ogol, incluído em FIRST STAGE: Lagarto 4-0 Amadense (2016-04-16)
- jogo só no ogol, incluído em FIRST STAGE: Confiança 2-1 Boca Júnior-SE (2016-04-16)
- jogo só no ogol, incluído em FIRST STAGE: Estanciano 0-2 Itabaiana (2016-04-17)
- jogo só no ogol, incluído em FIRST STAGE: Boca Júnior-SE 1-3 Dorense (2016-04-23)
- jogo só no ogol, incluído em FIRST STAGE: Itabaiana 3-2 Confiança (2016-04-24)
- jogo só no ogol, incluído em FIRST STAGE: Sergipe 1-2 Estanciano (2016-04-24)
- jogo só no ogol, incluído em FIRST STAGE: Boca Júnior-SE 1-2 Itabaiana (2016-04-28)
- jogo só no ogol, incluído em FIRST STAGE: Confiança 0-0 Sergipe (2016-04-28)
- jogo só no ogol, incluído em FIRST STAGE: Dorense 5-3 Estanciano (2016-04-28)
- jogo só no ogol, incluído em FIRST STAGE: Itabaiana 0-0 Dorense (2016-04-30)
- jogo só no ogol, incluído em FIRST STAGE: Sergipe 0-0 Boca Júnior-SE (2016-04-30)
- jogo só no ogol, incluído em FIRST STAGE: Estanciano 1-3 Confiança (2016-04-30)
- jogo só no ogol, incluído em Final: Sergipe 1-0 Itabaiana (2016-05-05)
- jogo só no ogol, incluído em Final: Itabaiana 1-1 Sergipe (2016-05-07)

### 2017

- tabela publicada x jogos — Segunda fase / -: Itabaiana tabela [10, 8, 1, 1, 24, 9] jogos [9, 7, 1, 1, 23, 9] — a tabela conta 10 jogos e as fontes trazem 9
- tabela publicada x jogos — Segunda fase / -: Boca Júnior-SE tabela [10, 3, 0, 7, 19, 18] jogos [9, 3, 0, 6, 19, 17] — a tabela conta 10 jogos e as fontes trazem 9
- placar diferente no ogol — Estanciano x Lagarto (2017-03-11): RSSSF 0-1, ogol 2-1; fica o da RSSSF
- placar diferente no ogol — Estanciano x Lagarto (2017-03-11): RSSSF 2-1, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Botafogo-SE x Dorense (2017-04-16): RSSSF 0-3, ogol 0-4; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 9 jogos (ex.: Boca Júnior-SE x Frei Paulistano, ogol 2017-04-12); fica a do ogol
- 6 datas corrigidas (datas_corrigidas.csv; ex.: Estanciano x Lagarto 2017-03-11 -> 2017-02-22, Futebol Nacional (dois jogos do confronto no mesmo dia); jogo da 1ª fase com a data do da 2ª)
- 1 jogo(s) repetido(s) tirado(s) (o mesmo jogo duas vezes)

### 2018

- tabela publicada x jogos — Primeira fase / -: Boca Júnior-SE tabela [5, 2, 0, 3, 4, 6] jogos [5, 2, 0, 3, 1, 6] — placar diverge entre RSSSF e ogol em Amadense x Boca Júnior-SE (None-None x 0-3) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Amadense tabela [5, 0, 1, 4, 4, 15] jogos [5, 0, 1, 4, 4, 12] — placar diverge entre RSSSF e ogol em Amadense x Boca Júnior-SE (None-None x 0-3) e nenhuma das versões fecha com a tabela; fica a RSSSF
- jogo só no ogol, incluído em FIRST STAGE:: Olímpico-SE 0-0 Sergipe (2018-02-10)
- jogo só no ogol, incluído em FIRST STAGE:: Confiança 2-0 Frei Paulistano (2018-02-10)
- jogo só no ogol, incluído em FIRST STAGE:: Amadense 0-3 Itabaiana (2018-02-14)
- jogo só no ogol, incluído em FIRST STAGE:: Boca Júnior-SE 1-0 Socorrense-SE (2018-02-14)
- jogo só no ogol, incluído em FIRST STAGE:: Lagarto 2-2 Dorense (2018-02-14)
- jogo só no ogol, incluído em FIRST STAGE:: Dorense 0-1 Amadense (2018-02-17)
- jogo só no ogol, incluído em FIRST STAGE:: Socorrense-SE 1-2 Olímpico-SE (2018-02-17)
- jogo só no ogol, incluído em FIRST STAGE:: Frei Paulistano 1-0 Lagarto (2018-02-18)
- jogo só no ogol, incluído em FIRST STAGE:: Sergipe 1-0 Confiança (2018-02-18)
- jogo só no ogol, incluído em FIRST STAGE:: Socorrense-SE 0-0 Dorense (2018-02-24)
- jogo só no ogol, incluído em FIRST STAGE:: Amadense 0-1 Confiança (2018-02-25)
- jogo só no ogol, incluído em FIRST STAGE:: Boca Júnior-SE 1-0 Frei Paulistano (2018-02-25)
- jogo só no ogol, incluído em FIRST STAGE:: Sergipe 1-0 Lagarto (2018-02-25)
- jogo só no ogol, incluído em FIRST STAGE:: Socorrense-SE 4-5 Confiança (2018-02-28)
- jogo só no ogol, incluído em FIRST STAGE:: Confiança 1-0 Itabaiana (2018-03-03)
- jogo só no ogol, incluído em FIRST STAGE:: Dorense 0-1 Sergipe (2018-03-03)
- jogo só no ogol, incluído em FIRST STAGE:: Lagarto 2-0 Amadense (2018-03-03)
- jogo só no ogol, incluído em FIRST STAGE:: Frei Paulistano 4-1 Socorrense-SE (2018-03-03)
- jogo só no ogol, incluído em FIRST STAGE:: Confiança 0-0 Lagarto (2018-03-07)
- jogo só no ogol, incluído em FIRST STAGE:: Itabaiana 1-0 Boca Júnior-SE (2018-03-07)
- jogo só no ogol, incluído em FIRST STAGE:: Itabaiana 2-2 Boca Júnior-SE (2018-03-07)
- jogo só no ogol, incluído em FIRST STAGE:: Sergipe 1-1 Olímpico-SE (2018-03-08)
- jogo só no ogol, incluído em FIRST STAGE:: Lagarto 0-2 Itabaiana (2018-03-10)
- jogo só no ogol, incluído em FIRST STAGE:: Boca Júnior-SE 0-3 Sergipe (2018-03-11)
- jogo só no ogol, incluído em FIRST STAGE:: Olímpico-SE 1-1 Confiança (2018-03-15)
- jogo só no ogol, incluído em FIRST STAGE:: Boca Júnior-SE 0-2 Lagarto (2018-03-17)
- jogo só no ogol, incluído em FIRST STAGE:: Confiança 1-1 Sergipe (2018-03-18)
- jogo só no ogol, incluído em FIRST STAGE:: Itabaiana 0-0 Olímpico-SE (2018-03-18)
- jogo só no ogol, incluído em FIRST STAGE:: Itabaiana 0-0 Olímpico-SE (2018-03-18)
- jogo só no ogol, incluído em FIRST STAGE:: Lagarto 2-1 Olímpico-SE (2018-03-25)
- jogo só no ogol, incluído em FIRST STAGE:: Confiança 3-1 Boca Júnior-SE (2018-03-27)
- jogo só no ogol, incluído em FIRST STAGE:: Olímpico-SE 3-3 Boca Júnior-SE (2018-03-31)
- jogo só no ogol, incluído em FIRST STAGE:: Olímpico-SE 0-0 Boca Júnior-SE (2018-03-31)
- jogo só no ogol, incluído em FIRST STAGE:: Sergipe 2-1 Lagarto (2018-03-31)
- jogo só no ogol, incluído em FIRST STAGE:: Itabaiana 0-0 Confiança (2018-03-31)
- jogo só no ogol, incluído em FIRST STAGE:: Sergipe 0-1 Itabaiana (2018-04-14)
- jogo só no ogol, incluído em Final: Sergipe 0-0 Itabaiana (2018-04-14)
- jogo só no ogol, incluído em Final: Itabaiana 1-1 Sergipe (2018-05-06)
- 3 datas corrigidas (datas_corrigidas.csv; ex.: Itabaiana x Boca Júnior-SE 2018-03-07 -> 2018-02-17, Futebol Nacional (dois jogos do confronto no mesmo dia); jogo da 1ª fase com a data do da 2ª (ogol))
- 1 jogo(s) repetido(s) tirado(s) (o mesmo jogo duas vezes)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Sergipe

### 2019

- sem ocorrências

### 2020

- sem ocorrências

### 2021

- data diferente entre RSSSF e ogol (mais de 3 dias) em 1 jogos (ex.: Boca Júnior-SE x Frei Paulistano, ogol 2021-02-28); fica a do ogol
- jogo só no ogol, incluído em FIRST STAGE:: Sergipe 1-1 Boca Júnior-SE (2021-03-10)
- jogo só no ogol, incluído em FIRST STAGE:: Atlético Gloriense 0-2 Lagarto (2021-03-13)
- jogo só no ogol, incluído em FIRST STAGE:: América de Pedrinhas 1-1 Dorense (2021-03-17)
- jogo só no ogol, incluído em FIRST STAGE:: Confiança 1-2 Itabaiana (2021-03-17)
- jogo só no ogol, incluído em FIRST STAGE:: Itabaiana 2-1 Maruinense (2021-03-20)
- jogo só no ogol, incluído em FIRST STAGE:: Boca Júnior-SE 2-0 América de Pedrinhas (2021-03-21)
- jogo só no ogol, incluído em FIRST STAGE:: Dorense 2-0 Frei Paulistano (2021-03-21)
- jogo só no ogol, incluído em FIRST STAGE:: Maruinense 5-3 Atlético Gloriense (2021-03-23)
- jogo só no ogol, incluído em FIRST STAGE:: Lagarto 0-2 Itabaiana (2021-03-24)
- jogo só no ogol, incluído em FIRST STAGE:: Frei Paulistano 1-1 Boca Júnior-SE (2021-03-27)
- jogo só no ogol, incluído em FIRST STAGE:: Sergipe 3-0 Maruinense (2021-03-27)
- jogo só no ogol, incluído em FIRST STAGE:: América de Pedrinhas 0-3 Lagarto (2021-03-28)
- jogo só no ogol, incluído em FIRST STAGE:: Itabaiana 0-0 Dorense (2021-03-28)
- jogo só no ogol, incluído em FIRST STAGE:: Frei Paulistano 1-3 Confiança (2021-03-31)
- jogo só no ogol, incluído em FIRST STAGE:: Dorense 2-3 Atlético Gloriense (2021-04-03)
- jogo só no ogol, incluído em FIRST STAGE:: Lagarto 2-2 Sergipe (2021-04-03)
- jogo só no ogol, incluído em FIRST STAGE:: Boca Júnior-SE 1-1 Itabaiana (2021-04-04)
- jogo só no ogol, incluído em FIRST STAGE:: Maruinense 0-3 Frei Paulistano (2021-04-04)
- jogo só no ogol, incluído em FIRST STAGE:: Frei Paulistano 0-1 Lagarto (2021-04-10)
- jogo só no ogol, incluído em FIRST STAGE:: Maruinense 0-2 Itabaiana (2021-04-11)
- jogo só no ogol, incluído em FIRST STAGE:: Atlético Gloriense 0-0 Boca Júnior-SE (2021-04-14)
- jogo só no ogol, incluído em FIRST STAGE:: Confiança 2-1 Sergipe (2021-04-14)
- jogo só no ogol, incluído em FIRST STAGE:: Atlético Gloriense 1-1 Confiança (2021-04-17)
- jogo só no ogol, incluído em FIRST STAGE:: Sergipe 1-1 Dorense (2021-04-18)
- jogo só no ogol, incluído em FIRST STAGE:: Confiança 3-0 América de Pedrinhas (2021-04-21)
- jogo só no ogol, incluído em FIRST STAGE:: Dorense 2-0 América de Pedrinhas (2021-04-24)
- jogo só no ogol, incluído em FIRST STAGE:: Itabaiana 1-4 Confiança (2021-04-24)
- jogo só no ogol, incluído em FIRST STAGE:: Boca Júnior-SE 0-1 Sergipe (2021-04-27)
- jogo só no ogol, incluído em FIRST STAGE:: América de Pedrinhas 2-3 Maruinense (2021-04-27)
- jogo só no ogol, incluído em FIRST STAGE:: Confiança 8-0 Frei Paulistano (2021-04-28)
- jogo só no ogol, incluído em FIRST STAGE:: Lagarto 0-1 Atlético Gloriense (2021-04-28)
- jogo só no ogol, incluído em FIRST STAGE:: América de Pedrinhas 0-3 Boca Júnior-SE (2021-05-01)
- jogo só no ogol, incluído em FIRST STAGE:: Frei Paulistano 2-0 Dorense (2021-05-01)
- jogo só no ogol, incluído em FIRST STAGE:: Atlético Gloriense 2-2 Maruinense (2021-05-01)
- jogo só no ogol, incluído em FIRST STAGE:: Sergipe 1-1 Confiança (2021-05-01)
- jogo só no ogol, incluído em FIRST STAGE:: Itabaiana 1-1 Lagarto (2021-05-01)
- jogo só no ogol, incluído em Semifinal: Sergipe 0-0 Confiança (2021-05-05)
- jogo só no ogol, incluído em Semifinal: Lagarto 2-0 Itabaiana (2021-05-06)
- jogo só no ogol, incluído em Semifinal: Confiança 0-1 Sergipe (2021-05-08)
- jogo só no ogol, incluído em Semifinal: Itabaiana 0-2 Lagarto (2021-05-09)
- jogo só no ogol, incluído em Final: Sergipe 3-1 Lagarto (2021-05-15)
- jogo só no ogol, incluído em Final: Lagarto 1-0 Sergipe (2021-05-22)

### 2022

- jogo só no ogol, incluído em Primeira fase / Grupo B: Sergipe 2-1 Falcon FC (2022-01-15)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Itabaiana 4-0 Maruinense (2022-01-16)
- jogo só no ogol, incluído em Primeira fase / Grupo A: América-SE 0-2 Boca Júnior-SE (2022-01-19)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Frei Paulistano 1-2 Confiança (2022-01-22)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Boca Júnior-SE 0-6 Sergipe (2022-01-22)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Atlético Gloriense 1-2 Lagarto (2022-01-23)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Falcon FC 0-1 Itabaiana (2022-01-25)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Confiança 5-0 América-SE (2022-01-26)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Lagarto 2-0 Frei Paulistano (2022-01-27)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Itabaiana 3-0 Boca Júnior-SE (2022-01-29)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Frei Paulistano 2-1 Maruinense (2022-01-30)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Atlético Gloriense 1-3 Falcon FC (2022-01-30)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Sergipe 1-1 Confiança (2022-02-03)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Falcon FC 4-1 América-SE (2022-02-04)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Boca Júnior-SE 0-1 Frei Paulistano (2022-02-05)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Lagarto 1-2 Itabaiana (2022-02-05)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Confiança 2-2 Atlético Gloriense (2022-02-07)
- jogo só no ogol, incluído em Primeira fase / Grupo A: América-SE 0-1 Lagarto (2022-02-09)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Maruinense 1-1 Sergipe (2022-02-09)
- jogo só no ogol, incluído em Primeira fase / Grupo A: América-SE 6-0 Maruinense (2022-02-12)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Frei Paulistano 0-2 Falcon FC (2022-02-12)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Atlético Gloriense 1-0 Boca Júnior-SE (2022-02-13)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Itabaiana 0-0 Confiança (2022-02-13)
- jogo só no ogol, incluído em Primeira fase / Grupo B: Lagarto 2-2 Atlético Gloriense (2022-02-17)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Confiança 1-0 Frei Paulistano (2022-02-19)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Boca Júnior-SE 1-1 América-SE (2022-02-20)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Maruinense 0-2 Itabaiana (2022-02-20)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Itabaiana 2-1 Falcon FC (2022-02-25)
- jogo só no ogol, incluído em Primeira fase / Grupo A: América-SE 0-4 Confiança (2022-02-26)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Sergipe 2-1 Lagarto (2022-02-26)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Atlético Gloriense 1-0 Maruinense (2022-02-26)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Frei Paulistano 0-2 Lagarto (2022-03-05)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Falcon FC 1-0 Sergipe (2022-03-09)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Maruinense 1-4 Frei Paulistano (2022-03-12)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Lagarto 4-1 América-SE (2022-03-12)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Confiança 1-1 Sergipe (2022-03-12)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Boca Júnior-SE 0-2 Itabaiana (2022-03-13)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Falcon FC 1-0 Atlético Gloriense (2022-03-13)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Sergipe 2-1 Boca Júnior-SE (2022-03-16)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Frei Paulistano 4-1 Boca Júnior-SE (2022-03-19)
- jogo só no ogol, incluído em Primeira fase / Grupo A: América-SE 0-1 Falcon FC (2022-03-19)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Atlético Gloriense 0-0 Confiança (2022-03-19)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Itabaiana 0-0 Lagarto (2022-03-20)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Sergipe 9-0 Maruinense (2022-03-22)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Boca Júnior-SE 1-3 Atlético Gloriense (2022-03-26)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Maruinense 0-1 América-SE (2022-03-26)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Lagarto 0-2 Sergipe (2022-03-26)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Confiança 2-1 Itabaiana (2022-03-26)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Falcon FC 6-0 Frei Paulistano (2022-03-26)
- jogo só no ogol, incluído em Semifinal: Sergipe 2-0 Itabaiana (2022-03-31)
- jogo só no ogol, incluído em Semifinal: Confiança 1-1 Falcon FC (2022-04-01)
- jogo só no ogol, incluído em Semifinal: Itabaiana 1-0 Sergipe (2022-04-02)
- jogo só no ogol, incluído em Semifinal: Falcon FC 1-1 Confiança (2022-04-03)
- jogo só no ogol, incluído em Final: Falcon FC 1-2 Sergipe (2022-04-07)
- jogo só no ogol, incluído em Final: Sergipe 1-1 Falcon FC (2022-04-09)

### 2023

- jogo só no ogol, incluído em Final: Confiança 0-2 Itabaiana (2023-04-22)

### 2024

- tabela publicada x jogos — Primeira fase / -: Confiança tabela [6, 5, 0, 1, 10, 5] jogos [7, 5, 0, 2, 10, 6] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Primeira fase / -: Itabaiana tabela [6, 3, 0, 3, 9, 8] jogos [7, 4, 0, 3, 10, 8] — a tabela conta 6 jogos e as fontes trazem 7
- data diferente entre RSSSF e ogol (mais de 3 dias) em 5 jogos (ex.: Atlético Gloriense x América-SE, ogol 2024-03-02); fica a do ogol
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Confiança

### 2025

- sem ocorrências

### 2026

- tabela publicada x jogos — Primeira fase / -: Confiança tabela [9, 6, 2, 1, 26, 8] jogos [9, 4, 3, 2, 10, 6] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Itabaiana tabela [9, 5, 4, 0, 18, 7] jogos [9, 5, 2, 2, 12, 4] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Lagarto tabela [9, 5, 2, 2, 20, 8] jogos [9, 4, 4, 1, 16, 8] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: América-SE tabela [9, 4, 3, 2, 10, 6] jogos [9, 2, 6, 1, 8, 8] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Guarany-SE tabela [9, 4, 1, 4, 9, 19] jogos [9, 3, 3, 3, 10, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Falcon FC tabela [9, 4, 0, 5, 11, 15] jogos [9, 3, 2, 4, 8, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Sergipe tabela [9, 3, 2, 4, 10, 11] jogos [9, 6, 2, 1, 13, 6] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Dorense tabela [9, 2, 2, 5, 7, 12] jogos [9, 2, 1, 6, 9, 23] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada

## Identidade dos clubes

- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.
- Nos anos sem jogos no ogol, o clube é casado pelo nome com o das outras temporadas (importar.NOME_CODIGO e NOME_ANO).
- Clube que o ogol não tem entra pela RSSSF, com código "rs-se1-<nome>". Nunca com o nome exato de outro clube.

## O que não deu para coletar

- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).
- **Autores dos gols:** só entram quando a soma bate com o placar.
- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;
  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.
