# Campeonato Potiguar (1ª divisão) — coleta de dados

Gerado por `python coleta/bra-rn-1/importar.py`. Pacote em `data/coleta/bra-rn-1/pacote/`. Mesmo código do Baiano
(`docs/coleta/bra-ba-1.md`), com as fontes do Rio Grande do Norte.

**Temporadas:** 1919 a 2026, 107 edições (escopo aprovado pelo Guilherme em 16/12/2026). Ficam de fora 1918 (não
terminou), 1942 (cancelado pela Segunda Guerra) e 2027 (ainda não jogado). Título dividido em 1925 (Alecrim e ABC). Edições
sem página da RSSSF e sem jogos no ogol entram só com campeão e vice.

**Fontes:** RSSSF Brasil (`tablesr/rn{ano}.htm`, 91 páginas de 1919 a 2024: jogos, fases, datas, autores e tabelas); ogol
(calendário de cada edição e o código de cada clube; jogos de 2001 a 2026); Futebol Nacional (futebolnacional.com.br; D-60)
em 1941 e 1945, que não têm página na RSSSF (edicoes.FUTEBOL_NACIONAL); Wikipédia em português (artigo "Campeonato
Potiguar de Futebol Masculino": campeão e vice de cada ano, segunda fonte).

**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,
fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória
sem gols (decisão D-15). Autores dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db`
ou nos outros pacotes usa o mesmo nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).

| Ano | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|---|
| 1919 | RSSSF | 3 | 6 (0) | 16 | 0 | 1 / 0 | América-RN | RSSSF (classificação geral publicada) |
| 1920 | RSSSF | 3 | 3 (0) | 11 | 0 | 1 / 0 | América-RN | RSSSF (classificação geral publicada) |
| 1921 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1922 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1923 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1924 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1925 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1926 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1927 | RSSSF | 4 | 12 (0) | 66 | 0 | 1 / 0 | América-RN | RSSSF (classificação geral publicada) |
| 1928 | RSSSF | 6 | 15 (0) | 84 | 0 | 1 / 0 | ABC | RSSSF (classificação geral publicada) |
| 1929 | RSSSF | 5 | 10 (0) | 43 | 0 | 0 / 0 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1930 | RSSSF | 5 | 14 (0) | 66 | 0 | 0 / 1 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1931 | RSSSF | 4 | 8 (0) | 40 | 0 | 0 / 0 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1932 | RSSSF | 4 | 9 (0) | 36 | 0 | 0 / 0 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1933 | RSSSF | 5 | 12 (0) | 62 | 0 | 0 / 0 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1934 | RSSSF | 4 | 9 (0) | 54 | 0 | 0 / 1 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1935 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1936 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1937 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1938 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1939 | RSSSF | 5 | 14 (0) | 75 | 0 | 0 / 0 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1940 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1941 | RSSSF | 7 | 42 (0) | 236 | 7 | 0 / 0 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1943 | RSSSF | 6 | 29 (0) | 170 | 0 | 0 / 3 | Santa Cruz Esporte e Cultura | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1944 | RSSSF | 5 | 19 (0) | 112 | 0 | 1 / 2 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1945 | RSSSF | 5 | 19 (0) | 105 | 82 | 0 / 0 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1946 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1947 | RSSSF | 7 | 45 (0) | 176 | 0 | 1 / 2 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1948 | RSSSF | 6 | 32 (0) | 143 | 0 | 2 / 1 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1949 | RSSSF | 8 | 27 (0) | 84 | 0 | 1 / 0 | América-RN | RSSSF (classificação geral publicada) |
| 1950 | RSSSF | 8 | 49 (0) | 166 | 0 | 0 / 1 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1951 | RSSSF | 7 | 33 (0) | 137 | 0 | 0 / 2 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1952 | RSSSF | 6 | 29 (0) | 99 | 0 | 0 / 1 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1953 | RSSSF | 7 | 45 (0) | 179 | 0 | 1 / 0 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1954 | RSSSF | 6 | 42 (0) | 171 | 0 | 5 / 0 | ABC | RSSSF (classificação geral publicada) |
| 1955 | RSSSF | 6 | 41 (0) | 158 | 155 | 3 / 0 | ABC | RSSSF (classificação geral publicada) |
| 1956 | RSSSF | 8 | 56 (0) | 202 | 0 | 2 / 0 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1957 | RSSSF | 7 | 51 (0) | 187 | 0 | 1 / 1 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1958 | RSSSF | 6 | 51 (0) | 214 | 0 | 4 / 1 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1959 | RSSSF | 6 | 51 (0) | 192 | 0 | 5 / 0 | ABC | RSSSF (classificação geral publicada) |
| 1960 | RSSSF | 5 | 32 (0) | 118 | 0 | 2 / 2 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1961 | RSSSF | 6 | 50 (0) | 184 | 0 | 1 / 3 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1962 | RSSSF | 8 | 58 (0) | 205 | 0 | 3 / 0 | ABC | RSSSF (classificação geral publicada) |
| 1963 | RSSSF | 8 | 66 (0) | 283 | 0 | 2 / 3 | Alecrim | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1964 | RSSSF | 8 | 54 (0) | 167 | 0 | 2 / 5 | Alecrim | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1965 | RSSSF | 6 | 46 (0) | 140 | 0 | 2 / 1 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1966 | RSSSF | 7 | 61 (0) | 191 | 0 | 2 / 1 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1967 | RSSSF | 6 | 33 (0) | 89 | 0 | 2 / 1 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1968 | RSSSF | 6 | 30 (0) | 83 | 0 | 3 / 0 | Alecrim | RSSSF (classificação geral publicada) |
| 1969 | RSSSF | 7 | 59 (0) | 184 | 0 | 2 / 1 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1970 | RSSSF | 7 | 55 (0) | 190 | 0 | 2 / 1 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1971 | RSSSF | 8 | 57 (0) | 158 | 0 | 3 / 1 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1972 | RSSSF | 7 | 43 (0) | 108 | 0 | 1 / 2 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1973 | RSSSF | 7 | 33 (0) | 109 | 0 | 2 / 2 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1974 | RSSSF | 8 | 55 (0) | 140 | 0 | 7 / 1 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1975 | RSSSF | 8 | 49 (0) | 148 | 0 | 8 / 0 | América-RN | RSSSF (classificação geral publicada) |
| 1976 | RSSSF | 10 | 81 (0) | 209 | 0 | 7 / 2 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1977 | RSSSF | 11 | 84 (0) | 217 | 0 | 2 / 1 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1978 | RSSSF | 12 | 101 (0) | 286 | 0 | 9 / 0 | ABC | RSSSF (classificação geral publicada) |
| 1979 | RSSSF | 12 | 105 (0) | 282 | 0 | 6 / 3 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1980 | RSSSF | 6 | 82 (0) | 186 | 0 | 4 / 3 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1981 | RSSSF | 8 | 68 (0) | 199 | 0 | 6 / 6 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1982 | RSSSF | 8 | 89 (0) | 209 | 0 | 4 / 1 | América-RN | RSSSF (classificação geral publicada) |
| 1983 | RSSSF | 8 | 123 (0) | 349 | 1 | 0 / 0 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1984 | RSSSF | 8 | 123 (0) | 276 | 0 | 7 / 0 | ABC | RSSSF (classificação geral publicada) |
| 1985 | RSSSF | 7 | 72 (0) | 155 | 0 | 10 / 0 | Alecrim | RSSSF (classificação geral publicada) |
| 1986 | RSSSF | 7 | 74 (0) | 150 | 0 | 7 / 2 | Alecrim | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1987 | RSSSF | 7 | 80 (0) | 148 | 0 | 4 / 8 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1988 | RSSSF | 7 | 111 (0) | 245 | 0 | 3 / 6 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1989 | RSSSF | 6 | 67 (0) | 118 | 0 | 6 / 3 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1990 | RSSSF | 5 | 44 (0) | 92 | 0 | 3 / 2 | ABC | RSSSF (classificação geral publicada) |
| 1991 | RSSSF | 6 | 72 (0) | 157 | 143 | 4 / 5 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1992 | RSSSF | 6 | 65 (0) | 142 | 0 | 4 / 1 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1993 | RSSSF | 8 | 96 (0) | 268 | 4 | 10 / 0 | ABC | RSSSF (classificação geral publicada) |
| 1994 | RSSSF | 10 | 138 (0) | 356 | 277 | 6 / 6 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1995 | RSSSF | 12 | 144 (0) | 354 | 0 | 6 / 0 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1996 | RSSSF | 12 | 121 (0) | 315 | 0 | 6 / 1 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1997 | RSSSF | 9 | 96 (0) | 308 | 0 | 2 / 2 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1998 | RSSSF | 6 | 60 (0) | 164 | 0 | 3 / 0 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1999 | RSSSF | 8 | 73 (0) | 239 | 0 | 1 / 1 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2000 | RSSSF | 10 | 116 (0) | 322 | 0 | 3 / 5 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2001 | RSSSF + ogol | 10 | 95 (95) | 279 | 0 | 0 / 4 | Coríntians-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2002 | RSSSF + ogol | 10 | 94 (94) | 270 | 0 | 2 / 0 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2003 | RSSSF + ogol | 10 | 48 (48) | 150 | 0 | 2 / 2 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2004 | RSSSF + ogol | 14 | 98 (98) | 304 | 290 | 2 / 1 | Potiguar | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2005 | RSSSF + ogol | 12 | 74 (74) | 235 | 219 | 3 / 0 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2006 | RSSSF + ogol | 12 | 83 (80) | 224 | 202 | 1 / 0 | Baraúnas | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2007 | RSSSF + ogol | 12 | 80 (80) | 219 | 214 | 1 / 0 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2008 | RSSSF + ogol | 12 | 81 (81) | 230 | 0 | 4 / 4 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2009 | RSSSF + ogol | 11 | 89 (89) | 255 | 211 | 3 / 0 | ASSU | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2010 | RSSSF + ogol | 10 | 94 (94) | 276 | 0 | 3 / 2 | ABC | RSSSF (classificação geral publicada) |
| 2011 | RSSSF + ogol | 10 | 94 (94) | 232 | 0 | 2 / 3 | ABC | RSSSF (classificação geral publicada) |
| 2012 | RSSSF + ogol | 10 | 100 (100) | 239 | 2 | 1 / 3 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2013 | RSSSF + ogol | 10 | 118 (118) | 278 | 81 | 2 / 2 | Potiguar | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2014 | RSSSF + ogol | 10 | 86 (86) | 225 | 222 | 2 / 2 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2015 | RSSSF + ogol | 10 | 77 (77) | 221 | 0 | 0 / 0 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2016 | RSSSF + ogol | 8 | 60 (60) | 163 | 0 | 0 / 0 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2017 | RSSSF + ogol | 8 | 62 (62) | 152 | 152 | 2 / 3 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2018 | RSSSF + ogol | 8 | 56 (56) | 141 | 0 | 0 / 0 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2019 | RSSSF + ogol | 8 | 60 (60) | 130 | 0 | 0 / 0 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2020 | RSSSF + ogol | 8 | 58 (58) | 201 | 0 | 0 / 0 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2021 | RSSSF + ogol | 8 | 60 (60) | 182 | 0 | 0 / 0 | Globo FC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2022 | RSSSF + ogol | 8 | 64 (64) | 178 | 0 | 0 / 0 | ABC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2023 | RSSSF + ogol | 8 | 47 (48) | 113 | 0 | 0 / 0 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2024 | RSSSF + ogol | 8 | 46 (46) | 120 | 120 | 4 / 0 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2025 | ogol | 8 | 38 (38) | 88 | 0 | 0 / 0 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2026 | RSSSF + ogol | 8 | 38 (38) | 112 | 109 | 6 / 0 | América-RN | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |

## Conferência e correções, ano a ano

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

### 1924

- sem ocorrências

### 1925

- sem ocorrências

### 1926

- sem ocorrências

### 1927

- sem ocorrências

### 1928

- sem ocorrências

### 1929

- 2 placares corrigidos (placares_corrigidos.csv, página da RSSSF ("Santa Cruz ganhou os pontos"))

### 1930

- tabela publicada x jogos — Fase final / -: América-RN tabela [7, 6, 0, 1, 22, 9] jogos [7, 6, 0, 1, 25, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: ABC tabela [7, 4, 0, 3, 28, 11] jogos [7, 4, 0, 3, 28, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Santa Cruz Esporte e Cultura tabela [4, 0, 0, 4, 1, 19] jogos [5, 0, 0, 5, 1, 19] — a tabela conta 4 jogos e as fontes trazem 5

### 1931

- sem ocorrências

### 1932

- sem ocorrências

### 1933

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Baixa Verde
- Baixa Verde — clube que o ogol não tem; entra só pela RSSSF

### 1934

- tabela publicada x jogos — 2º Turno / -: ABC tabela [6, 6, 0, 0, 24, 5] jogos [5, 5, 0, 0, 24, 5] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / -: América-RN tabela [5, 3, 0, 2, 13, 8] jogos [4, 2, 0, 2, 13, 8] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — 2º Turno / -: Sport Club Natal tabela [5, 3, 0, 2, 14, 13] jogos [4, 2, 0, 2, 14, 12] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — 2º Turno / -: CS Força e Luz tabela [6, 1, 0, 5, 4, 29] jogos [5, 0, 0, 5, 3, 29] — a tabela conta 6 jogos e as fontes trazem 5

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

- jogos do Futebol Nacional (45): a RSSSF Brasil não tem a página; o Futebol Nacional tem 45 jogos (42 com placar)

### 1943

- tabela publicada x jogos — 1º Turno / -: Santa Cruz Esporte e Cultura tabela [5, 3, 1, 1, 7, 8] jogos [5, 0, 3, 2, 12, 18] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: ABC tabela [5, 3, 0, 2, 11, 10] jogos [4, 2, 1, 1, 11, 10] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — 1º Turno / -: Alecrim tabela [5, 2, 0, 3, 4, 17] jogos [4, 1, 0, 3, 4, 20] — a tabela conta 5 jogos e as fontes trazem 4
- tabela publicada x jogos — 1º Turno / -: Atlético Potiguar tabela [5, 3, 0, 2, 16, 8] jogos [5, 3, 1, 1, 27, 14] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Baependi-RN tabela [5, 0, 0, 5, 3, 6] jogos [5, 1, 2, 2, 13, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Santa Cruz Esporte e Cultura tabela [5, 4, 0, 1, 10, 4] jogos [10, 4, 3, 3, 32, 29] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno / -: América-RN tabela [5, 4, 0, 1, 8, 7] jogos [10, 5, 1, 4, 31, 29] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno / -: ABC tabela [5, 3, 0, 2, 15, 7] jogos [9, 5, 1, 3, 33, 26] — a tabela conta 5 jogos e as fontes trazem 9
- tabela publicada x jogos — 2º Turno / -: Atlético Potiguar tabela [5, 3, 0, 2, 14, 8] jogos [10, 7, 1, 2, 46, 24] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno / -: Alecrim tabela [5, 1, 0, 4, 2, 10] jogos [9, 2, 1, 6, 11, 32] — a tabela conta 5 jogos e as fontes trazem 9
- tabela publicada x jogos — 2º Turno / -: Baependi-RN tabela [5, 0, 0, 5, 4, 17] jogos [10, 1, 3, 6, 17, 30] — a tabela conta 5 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase final / -: Santa Cruz Esporte e Cultura tabela [10, 7, 1, 2, 17, 12] jogos [10, 4, 3, 3, 32, 29] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: América-RN tabela [10, 7, 1, 2, 28, 19] jogos [10, 5, 1, 4, 31, 29] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: ABC tabela [10, 6, 0, 4, 26, 17] jogos [9, 5, 1, 3, 33, 26] — a tabela conta 10 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: Atlético Potiguar tabela [10, 4, 0, 6, 30, 26] jogos [10, 7, 1, 2, 46, 24] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Alecrim tabela [10, 3, 0, 7, 6, 27] jogos [9, 2, 1, 6, 11, 32] — a tabela conta 10 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: Baependi-RN tabela [10, 0, 0, 10, 7, 23] jogos [10, 1, 3, 6, 17, 30] — há jogo do clube sem conferência no ogol
- jogo anulado ou cancelado fica de fora: Alecrim 2-8 ABC (1943-08-29) [Match annulled and not replayed because Alecrim was later expelled from the league]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Baependi
- Baependi — clube que o ogol não tem; entra só pela RSSSF
- 1º Turno: Atlético Potiguar -4 ponto(s) (tabela da página: 2 pontos com 3 V e 0 E; a página fala em pontos descontados)
- vice pela Wikipédia: América-RN (RSSSF, Futebol Nacional e Wikipédia (América); o 2º da tabela é o Atlético Potiguar)

### 1944

- tabela publicada x jogos — 1º Turno / -: Alecrim tabela [4, 1, 1, 2, 5, 11] jogos [4, 0, 1, 3, 5, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: América-RN tabela [3, 0, 0, 3, 3, 4] jogos [3, 1, 0, 2, 3, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: América-RN tabela [7, 3, 0, 4, 12, 24] jogos [7, 3, 0, 4, 14, 22] — há jogo do clube sem conferência no ogol
- jogo anulado ou cancelado fica de fora: Atlético - América (1944-12-17) [Match postponed and later cancelled]
- Fase final: América-RN com 4 pontos na classificação geral (-2), mas a linha não fecha com os jogos lidos: sem ajuste
- classificação geral da página: Alecrim +2 ponto(s) no total (4 pontos com 0 V e 2 E)
- vice pela Wikipédia: América-RN (RSSSF e Wikipédia (América); o Futebol Nacional e o 2º da tabela dão o Santa Cruz (o antigo, de Natal))

### 1945

- jogos do Futebol Nacional (20): a RSSSF Brasil não tem a página; o Futebol Nacional tem 20 jogos (19 com placar)

### 1946

- sem ocorrências

### 1947

- tabela publicada x jogos — Segunda fase / -: Atlético Potiguar tabela [6, 2, 1, 3, 8, 10] jogos [6, 2, 1, 3, 7, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Alecrim tabela [6, 1, 2, 3, 5, 5] jogos [6, 1, 2, 3, 5, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Final / -: Alecrim tabela [12, 3, 3, 6, 14, 9] jogos [12, 3, 3, 6, 14, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Final / -: Atlético Potiguar tabela [12, 2, 2, 8, 12, 42] jogos [12, 2, 2, 8, 11, 42] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Juventus
- Juventus — clube que o ogol não tem; entra só pela RSSSF

### 1948

- tabela publicada x jogos — Final / -: América-RN tabela [10, 8, 0, 2, 39, 12] jogos [12, 10, 0, 2, 45, 12] — a tabela conta 10 jogos e as fontes trazem 12
- tabela publicada x jogos — Final / -: ABC tabela [10, 8, 0, 2, 25, 8] jogos [12, 8, 0, 4, 25, 14] — a tabela conta 10 jogos e as fontes trazem 12
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Juventus
- Juventus — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Juventus-RN)

### 1949

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Riachuelo — clube que o ogol não tem; entra só pela RSSSF

### 1950

- tabela publicada x jogos — 2º Turno / -: União de Parnamirim tabela [13, 6, 2, 5, 24, 31] jogos [13, 5, 2, 6, 24, 31] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Riachuelo-RN tabela [13, 5, 2, 6, 26, 32] jogos [13, 4, 3, 6, 26, 28] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Atlético Potiguar tabela [13, 4, 1, 8, 19, 25] jogos [13, 4, 1, 8, 19, 29] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Potiguar de Parnamirim tabela [7, 0, 0, 7, 6, 8] jogos [7, 1, 1, 5, 6, 8] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): RIACHUELO
- RIACHUELO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)
- 2º Turno: União de Parnamirim com 13 pontos na tabela (-1), fora da ordem da tabela (erro da página?): sem ajuste
- classificação geral da página: ABC +1 ponto(s) no total (20 pontos com 8 V e 3 E)

### 1951

- tabela publicada x jogos — First round-robin standings / -: ABC tabela [6, 5, 1, 0, 23, 5] jogos [6, 4, 2, 0, 23, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — First round-robin standings / -: Riachuelo-RN tabela [6, 2, 1, 3, 8, 14] jogos [6, 2, 1, 3, 7, 14] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — First round-robin standings / -: Potiguar de Parnamirim tabela [6, 0, 0, 6, 5, 19] jogos [6, 0, 1, 5, 5, 18] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Final / -: ABC tabela [10, 8, 2, 0, 42, 9] jogos [10, 7, 3, 0, 42, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Final / -: Riachuelo-RN tabela [10, 3, 2, 5, 15, 23] jogos [10, 3, 2, 5, 14, 23] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Final / -: Potiguar de Parnamirim tabela [6, 0, 0, 6, 5, 19] jogos [6, 0, 1, 5, 5, 18] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1952

- tabela publicada x jogos — América venceu o 2º Turno e o Campeonato Potiguar de 1952 / -: Riachuelo-RN tabela [9, 3, 1, 5, 15, 16] jogos [9, 3, 1, 5, 15, 17] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — América venceu o 2º Turno e o Campeonato Potiguar de 1952 / -: Alecrim tabela [10, 3, 1, 6, 9, 15] jogos [10, 3, 1, 6, 8, 15] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — América venceu o 2º Turno e o Campeonato Potiguar de 1952 / -: Potiguar de Parnamirim tabela [10, 2, 1, 7, 13, 22] jogos [10, 2, 1, 7, 13, 23] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — América venceu o 2º Turno e o Campeonato Potiguar de 1952 / -: Atlético Potiguar tabela [9, 2, 0, 7, 8, 30] jogos [9, 2, 0, 7, 9, 29] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1953

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1954

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1955

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1956

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): ASAS
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): RIACHUELO
- ASAS — clube que o ogol não tem; entra só pela RSSSF
- RIACHUELO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)
- 2º Turno: Grêmio Natalense +2 ponto(s) (tabela da página: 4 pontos com 0 V e 2 E; punição ou bônus)

### 1957

- tabela publicada x jogos — 3º Turno / -: América-RN tabela [12, 7, 2, 3, 29, 17] jogos [18, 10, 3, 5, 38, 31] — a tabela conta 12 jogos e as fontes trazem 18
- tabela publicada x jogos — 3º Turno / -: ABC tabela [12, 5, 5, 2, 27, 16] jogos [18, 10, 5, 3, 40, 20] — a tabela conta 12 jogos e as fontes trazem 18
- tabela publicada x jogos — 3º Turno / -: Alecrim tabela [12, 5, 3, 4, 24, 23] jogos [18, 7, 5, 6, 33, 33] — a tabela conta 12 jogos e as fontes trazem 18
- tabela publicada x jogos — 3º Turno / -: Santa Cruz Esporte e Cultura tabela [12, 4, 2, 6, 25, 31] jogos [18, 7, 2, 9, 41, 41] — a tabela conta 12 jogos e as fontes trazem 18
- tabela publicada x jogos — 3º Turno / -: Riachuelo-RN tabela [12, 2, 2, 8, 14, 32] jogos [18, 5, 2, 11, 27, 42] — a tabela conta 12 jogos e as fontes trazem 18
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1958

- tabela publicada x jogos — Fase final / -: ABC tabela [15, 9, 5, 1, 49, 18] jogos [18, 11, 6, 1, 63, 22] — a tabela conta 15 jogos e as fontes trazem 18
- tabela publicada x jogos — Fase final / -: América-RN tabela [15, 8, 3, 4, 39, 29] jogos [18, 9, 4, 5, 46, 35] — a tabela conta 15 jogos e as fontes trazem 18
- tabela publicada x jogos — Fase final / -: Riachuelo-RN tabela [15, 7, 4, 4, 30, 20] jogos [18, 9, 4, 5, 38, 27] — a tabela conta 15 jogos e as fontes trazem 18
- tabela publicada x jogos — Fase final / -: Alecrim tabela [15, 6, 2, 7, 23, 28] jogos [18, 6, 2, 10, 25, 42] — a tabela conta 15 jogos e as fontes trazem 18
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1959

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1960

- tabela publicada x jogos — 2º Turno / -: ABC tabela [4, 3, 0, 1, 10, 6] jogos [5, 3, 0, 2, 11, 8] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / -: Alecrim tabela [4, 3, 0, 1, 8, 4] jogos [5, 4, 0, 1, 10, 5] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase final / -: ABC tabela [13, 11, 1, 1, 37, 18] jogos [14, 11, 1, 2, 38, 20] — a tabela conta 13 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase final / -: Alecrim tabela [13, 7, 1, 5, 22, 17] jogos [14, 8, 1, 5, 24, 18] — a tabela conta 13 jogos e as fontes trazem 14
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1961

- tabela publicada x jogos — 2º Turno / -: Globo SC tabela [5, 3, 1, 1, 11, 7] jogos [6, 3, 1, 2, 12, 9] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — 2º Turno / -: ABC tabela [5, 3, 1, 1, 8, 5] jogos [6, 4, 1, 1, 10, 6] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — 3º Turno / -: ABC tabela [5, 4, 0, 1, 14, 8] jogos [6, 4, 0, 2, 15, 10] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — 3º Turno / -: Atlético Potiguar tabela [5, 4, 0, 1, 7, 5] jogos [6, 5, 0, 1, 9, 6] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: ABC tabela [16, 12, 2, 2, 42, 19] jogos [20, 15, 2, 3, 50, 23] — a tabela conta 16 jogos e as fontes trazem 20
- tabela publicada x jogos — Fase final / -: Atlético Potiguar tabela [16, 10, 3, 3, 34, 26] jogos [19, 11, 3, 5, 37, 32] — a tabela conta 16 jogos e as fontes trazem 19
- tabela publicada x jogos — Fase final / -: Globo SC tabela [15, 7, 1, 7, 36, 31] jogos [16, 7, 1, 8, 37, 33] — a tabela conta 15 jogos e as fontes trazem 16
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Ferroviário — clube que o ogol não tem; entra só pela RSSSF
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1962

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-RN)
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1963

- tabela publicada x jogos — 1º Turno / -: Santa Cruz Esporte e Cultura tabela [7, 2, 0, 5, 3, 24] jogos [7, 1, 0, 6, 3, 24] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Atlético Potiguar tabela [7, 1, 0, 6, 10, 21] jogos [7, 2, 0, 5, 10, 21] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Atlético Potiguar tabela [14, 5, 1, 8, 26, 29] jogos [14, 6, 1, 7, 26, 29] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Santa Cruz Esporte e Cultura tabela [14, 3, 1, 10, 12, 48] jogos [14, 2, 1, 11, 12, 48] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: ABC tabela [18, 9, 4, 5, 42, 30] jogos [20, 10, 5, 5, 44, 31] — a tabela conta 18 jogos e as fontes trazem 20
- tabela publicada x jogos — Fase final / -: Globo SC tabela [17, 11, 3, 3, 56, 26] jogos [19, 11, 4, 4, 57, 28] — a tabela conta 17 jogos e as fontes trazem 19
- tabela publicada x jogos — Fase final / -: Riachuelo-RN tabela [17, 6, 1, 10, 36, 41] jogos [18, 7, 1, 10, 41, 43] — a tabela conta 17 jogos e as fontes trazem 18
- tabela publicada x jogos — Fase final / -: Atlético Potiguar tabela [14, 5, 1, 8, 26, 29] jogos [15, 6, 1, 8, 28, 34] — a tabela conta 14 jogos e as fontes trazem 15
- tabela publicada x jogos — Fase final / -: Santa Cruz Esporte e Cultura tabela [14, 3, 1, 10, 12, 48] jogos [14, 2, 1, 11, 12, 48] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-RN)
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1964

- tabela publicada x jogos — Fase final / -: ABC tabela [3, 2, 1, 0, 6, 3] jogos [9, 3, 5, 1, 10, 7] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: Alecrim tabela [3, 2, 1, 0, 6, 3] jogos [9, 3, 5, 1, 10, 7] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — 2º Turno - Final / -: ABC tabela [3, 2, 1, 0, 7, 2] jogos [4, 2, 2, 0, 9, 4] — a tabela conta 3 jogos e as fontes trazem 4
- tabela publicada x jogos — 2º Turno - Final / -: Globo SC tabela [3, 2, 1, 0, 7, 4] jogos [4, 2, 2, 0, 9, 6] — a tabela conta 3 jogos e as fontes trazem 4
- tabela publicada x jogos — 3º Turno / -: Atlético Potiguar tabela [2, 0, 1, 1, 2, 4] jogos [2, 0, 1, 1, 1, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno - Final / -: Ferroviário-RN tabela [3, 2, 1, 0, 7, 3] jogos [4, 2, 1, 1, 7, 5] — a tabela conta 3 jogos e as fontes trazem 4
- tabela publicada x jogos — 3º Turno - Final / -: Alecrim tabela [3, 2, 1, 0, 6, 2] jogos [4, 3, 1, 0, 8, 2] — a tabela conta 3 jogos e as fontes trazem 4
- tabela publicada x jogos — Fase final / -: Alecrim tabela [18, 9, 6, 3, 37, 15] jogos [20, 10, 7, 3, 39, 15] — a tabela conta 18 jogos e as fontes trazem 20
- tabela publicada x jogos — Fase final / -: ABC tabela [21, 10, 8, 3, 38, 21] jogos [23, 10, 10, 3, 40, 23] — a tabela conta 21 jogos e as fontes trazem 23
- tabela publicada x jogos — Fase final / -: Ferroviário-RN tabela [16, 8, 2, 6, 33, 22] jogos [17, 8, 2, 7, 33, 24] — a tabela conta 16 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase final / -: Globo SC tabela [13, 6, 2, 5, 22, 18] jogos [14, 6, 3, 5, 24, 20] — a tabela conta 13 jogos e as fontes trazem 14
- jogo anulado ou cancelado fica de fora: Atlético 1-1 Riachuelo (1964-10-30) [anulado e reprogramado para 13/11]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-RN)
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)
- vencedor da final pelos jogos (ABC) diferente do campeão oficial (Alecrim); fica o oficial

### 1965

- tabela publicada x jogos — Fase final / -: ABC tabela [19, 16, 1, 2, 38, 15] jogos [21, 16, 2, 3, 39, 19] — a tabela conta 19 jogos e as fontes trazem 21
- tabela publicada x jogos — Fase final / -: Alecrim tabela [19, 11, 1, 7, 31, 17] jogos [21, 12, 2, 7, 35, 18] — a tabela conta 19 jogos e as fontes trazem 21
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-RN)
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1966

- tabela publicada x jogos — Fase final / -: ABC tabela [21, 10, 5, 6, 47, 32] jogos [12, 6, 2, 4, 34, 23] — a tabela conta 21 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase final / -: Alecrim tabela [21, 9, 9, 3, 42, 21] jogos [12, 7, 4, 1, 31, 12] — a tabela conta 21 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase final / -: América-RN tabela [18, 10, 4, 4, 27, 16] jogos [12, 8, 2, 2, 23, 9] — a tabela conta 18 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase final / -: Riachuelo-RN tabela [18, 5, 6, 7, 27, 36] jogos [12, 4, 4, 4, 20, 26] — a tabela conta 18 jogos e as fontes trazem 12
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-RN)
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1967

- tabela publicada x jogos — Final / -: América-RN tabela [13, 7, 4, 2, 26, 13] jogos [13, 7, 4, 2, 26, 11] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-RN)
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1968

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-RN)
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1969

- tabela publicada x jogos — Fase final / -: América-RN tabela [22, 12, 5, 5, 38, 22] jogos [23, 13, 5, 5, 39, 22] — a tabela conta 22 jogos e as fontes trazem 23
- tabela publicada x jogos — Fase final / -: Alecrim tabela [18, 10, 4, 4, 25, 16] jogos [19, 10, 4, 5, 25, 17] — a tabela conta 18 jogos e as fontes trazem 19
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Racing
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-RN)
- Racing — clube que o ogol não tem; entra só pela RSSSF
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, América-RN

### 1970

- tabela publicada x jogos — Fase final / -: Ferroviário-RN tabela [18, 5, 1, 12, 24, 47] jogos [19, 6, 1, 12, 27, 48] — a tabela conta 18 jogos e as fontes trazem 19
- tabela publicada x jogos — Fase final / -: Riachuelo-RN tabela [12, 5, 0, 7, 14, 23] jogos [13, 5, 0, 8, 15, 26] — a tabela conta 12 jogos e as fontes trazem 13
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-RN)
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)
- vice pela Wikipédia: América-RN (RSSSF e Wikipédia (América); o Futebol Nacional e o 2º da tabela dão o Alecrim)

### 1971

- tabela publicada x jogos — Fase final / -: América-RN tabela [19, 9, 4, 6, 33, 23] jogos [20, 9, 5, 6, 34, 24] — a tabela conta 19 jogos e as fontes trazem 20
- tabela publicada x jogos — Fase final / -: Força e Luz-RN tabela [18, 8, 4, 6, 18, 19] jogos [19, 8, 5, 6, 19, 20] — a tabela conta 18 jogos e as fontes trazem 19
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Monte Castelo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-RN)
- Monte Castelo — clube que o ogol não tem; entra só pela RSSSF
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1972

- tabela publicada x jogos — 2º Turno / -: ABC tabela [6, 5, 1, 0, 15, 0] jogos [7, 5, 2, 0, 15, 0] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno / -: Alecrim tabela [6, 4, 2, 0, 13, 4] jogos [5, 3, 2, 0, 10, 2] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / -: Força e Luz-RN tabela [6, 3, 0, 3, 12, 9] jogos [6, 3, 1, 2, 10, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: ABC tabela [12, 9, 2, 1, 27, 3] jogos [14, 10, 3, 1, 29, 3] — a tabela conta 12 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase final / -: Alecrim tabela [12, 8, 3, 1, 20, 6] jogos [12, 7, 3, 2, 17, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Força e Luz-RN tabela [12, 6, 2, 4, 19, 11] jogos [12, 6, 3, 3, 17, 8] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-RN)
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1973

- tabela publicada x jogos — 1º Turno / -: Força e Luz-RN tabela [6, 3, 1, 2, 10, 6] jogos [6, 4, 1, 1, 10, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Ferroviário-RN tabela [6, 1, 5, 0, 3, 4] jogos [6, 0, 5, 1, 3, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Alecrim tabela [6, 1, 1, 4, 4, 13] jogos [6, 0, 1, 5, 4, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Atlético Potiguar tabela [6, 0, 2, 4, 10, 20] jogos [6, 1, 2, 3, 10, 20] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Força e Luz-RN tabela [12, 4, 3, 5, 17, 16] jogos [12, 5, 3, 4, 17, 16] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Ferroviário-RN tabela [12, 1, 7, 4, 4, 22] jogos [12, 0, 7, 5, 4, 22] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Alecrim tabela [6, 1, 1, 4, 4, 13] jogos [6, 0, 1, 5, 4, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Atlético Potiguar tabela [6, 0, 2, 4, 10, 20] jogos [6, 1, 2, 3, 10, 20] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-RN)
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1974

- tabela publicada x jogos — Fase final / -: América-RN tabela [3, 2, 1, 0, 8, 3] jogos [4, 2, 2, 0, 8, 3] — a tabela conta 3 jogos e as fontes trazem 4
- tabela publicada x jogos — Fase final / -: ABC tabela [3, 2, 0, 1, 7, 5] jogos [4, 2, 1, 1, 7, 5] — a tabela conta 3 jogos e as fontes trazem 4
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-RN)
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1975

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-RN)
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1976

- tabela publicada x jogos — First and second stage standings / -: Potiguar tabela [16, 6, 2, 8, 14, 17] jogos [16, 7, 2, 7, 15, 16] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — First and second stage standings / -: Baraúnas tabela [12, 5, 2, 5, 14, 20] jogos [12, 4, 2, 6, 13, 21] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Potiguar tabela [24, 10, 4, 10, 25, 28] jogos [24, 11, 4, 9, 26, 27] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Baraúnas tabela [20, 8, 3, 9, 22, 31] jogos [20, 7, 3, 10, 21, 32] — há jogo do clube sem conferência no ogol
- jogo anulado ou cancelado fica de fora: Potyguar/CN 0-1 ABC (1976-03-28) [interrupted and annulled after a fight in the stands, where a fan shot three others, leaving at least one dead. Home team was inverted for the replay as a  penalty]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-RN)
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1977

- tabela publicada x jogos — 1º Turno - Desempate / -: Potiguar tabela [10, 7, 0, 3, 24, 7] jogos [10, 7, 0, 3, 23, 6] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-RN)
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1978

- jogo anulado ou cancelado fica de fora: Coríntians - Ferroviário (1978-08-05) [postponed, then cancelled]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Macau
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-RN)
- Macau — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Macau)
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)
- campeão pela lista oficial, ABC; o 1º pela soma dos jogos da última fase é América-RN (desempate, jogo extra ou pontos tirados fora de campo)

### 1979

- tabela publicada x jogos — 1º Turno / Grupo B: Atlético Potiguar tabela [6, 4, 1, 1, 8, 6] jogos [6, 3, 1, 2, 8, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / Grupo B: Força e Luz-RN tabela [6, 3, 1, 2, 12, 7] jogos [6, 4, 1, 1, 12, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / Grupo B: Riachuelo-RN tabela [6, 2, 0, 4, 9, 14] jogos [5, 1, 0, 4, 7, 13] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / Grupo B: Ferroviário-RN tabela [6, 1, 2, 3, 6, 10] jogos [5, 1, 2, 2, 5, 8] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase final / -: Ferroviário-RN tabela [12, 3, 4, 5, 15, 18] jogos [11, 3, 4, 4, 14, 16] — a tabela conta 12 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase final / -: Riachuelo-RN tabela [12, 3, 0, 9, 18, 31] jogos [11, 2, 0, 9, 16, 30] — a tabela conta 12 jogos e as fontes trazem 11
- jogo anulado ou cancelado fica de fora: Potiguar/M 1-1 ABC (1979-08-05) [Interrupted at 60' after a brawl following ABC's goal. Annulled and rescheduled to Aug 22.]
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Caicó
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Macau
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Caicó — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Caicó)
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-RN)
- Macau — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Macau)
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1980

- tabela publicada x jogos — 4º Turno / -: ABC tabela [3, 2, 0, 1, 5, 2] jogos [33, 19, 7, 7, 53, 29] — a tabela conta 3 jogos e as fontes trazem 33
- tabela publicada x jogos — 4º Turno / -: América-RN tabela [3, 2, 0, 1, 4, 2] jogos [34, 16, 13, 5, 49, 26] — a tabela conta 3 jogos e as fontes trazem 34
- tabela publicada x jogos — 4º Turno / -: Baraúnas tabela [3, 1, 0, 2, 4, 4] jogos [32, 11, 12, 9, 37, 30] — a tabela conta 3 jogos e as fontes trazem 32
- tabela publicada x jogos — 4º Turno / -: Alecrim tabela [3, 1, 0, 2, 1, 6] jogos [29, 10, 10, 9, 27, 30] — a tabela conta 3 jogos e as fontes trazem 29
- tabela publicada x jogos — 3º Turno - Final / -: América-RN tabela [2, 0, 2, 0, 2, 2] jogos [3, 0, 3, 0, 2, 2] — a tabela conta 2 jogos e as fontes trazem 3
- tabela publicada x jogos — 3º Turno - Final / -: Baraúnas tabela [2, 0, 1, 1, 1, 2] jogos [3, 0, 2, 1, 1, 2] — a tabela conta 2 jogos e as fontes trazem 3
- tabela publicada x jogos — Fase final / -: América-RN tabela [34, 17, 12, 5, 51, 26] jogos [34, 16, 13, 5, 49, 26] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: ABC tabela [33, 19, 6, 8, 53, 31] jogos [33, 19, 7, 7, 53, 29] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Baraúnas tabela [33, 12, 12, 9, 40, 30] jogos [32, 11, 12, 9, 37, 30] — a tabela conta 33 jogos e as fontes trazem 32
- tabela publicada x jogos — Fase final / -: Alecrim tabela [30, 10, 10, 10, 27, 33] jogos [29, 10, 10, 9, 27, 30] — a tabela conta 30 jogos e as fontes trazem 29

### 1981

- tabela publicada x jogos — 3º Turno / -: Ferroviário-RN tabela [4, 1, 0, 3, 2, 8] jogos [4, 1, 0, 3, 2, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno / -: Baraúnas tabela [4, 3, 0, 1, 4, 2] jogos [4, 3, 0, 1, 3, 2] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno - Final / -: Baraúnas tabela [3, 2, 1, 0, 3, 1] jogos [6, 4, 1, 1, 8, 3] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — 3º Turno - Final / -: América-RN tabela [3, 1, 0, 2, 2, 4] jogos [6, 4, 0, 2, 7, 6] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — 3º Turno - Final / -: Potyguar Seridoense tabela [3, 0, 1, 2, 2, 4] jogos [6, 0, 1, 5, 2, 13] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Standings - stages 1 to 3 / -: Baraúnas tabela [14, 9, 3, 2, 17, 12] jogos [14, 9, 3, 2, 16, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Standings - stages 1 to 3 / -: Ferroviário-RN tabela [11, 1, 2, 8, 5, 24] jogos [11, 1, 2, 8, 5, 23] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 3º Turno - Final / -: América-RN tabela [3, 3, 0, 0, 5, 2] jogos [6, 4, 0, 2, 7, 6] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — 3º Turno - Final / -: Baraúnas tabela [3, 2, 0, 1, 5, 2] jogos [6, 4, 1, 1, 8, 3] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — 3º Turno - Final / -: Potyguar Seridoense tabela [3, 0, 0, 3, 0, 9] jogos [6, 0, 1, 5, 2, 13] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Baraúnas tabela [17, 11, 3, 3, 22, 14] jogos [17, 11, 3, 3, 21, 14] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Ferroviário-RN tabela [11, 1, 2, 8, 5, 24] jogos [11, 1, 2, 8, 5, 23] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-RN)
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)
- campeão pela lista oficial, América-RN; o 1º pela soma dos jogos da última fase é Baraúnas (desempate, jogo extra ou pontos tirados fora de campo)

### 1982

- tabela publicada x jogos — Standings - 1st and 2nd stages / -: América-RN tabela [14, 7, 7, 0, 23, 5] jogos [22, 11, 11, 0, 34, 11] — a tabela conta 14 jogos e as fontes trazem 22
- tabela publicada x jogos — Standings - 1st and 2nd stages / -: Alecrim tabela [14, 5, 8, 1, 19, 16] jogos [22, 8, 11, 3, 28, 22] — a tabela conta 14 jogos e as fontes trazem 22
- tabela publicada x jogos — Standings - 1st and 2nd stages / -: ABC tabela [14, 7, 3, 4, 22, 12] jogos [16, 7, 3, 6, 22, 18] — a tabela conta 14 jogos e as fontes trazem 16
- tabela publicada x jogos — Standings - 1st and 2nd stages / -: Potyguar Seridoense tabela [14, 4, 7, 3, 13, 13] jogos [16, 4, 7, 5, 14, 16] — a tabela conta 14 jogos e as fontes trazem 16
- tabela publicada x jogos — Standings - 1st and 2nd stages / -: Potiguar tabela [14, 3, 6, 5, 13, 17] jogos [16, 3, 7, 6, 16, 21] — a tabela conta 14 jogos e as fontes trazem 16
- tabela publicada x jogos — Standings - 1st and 2nd stages / -: Riachuelo-RN tabela [14, 4, 3, 7, 11, 17] jogos [16, 5, 3, 8, 13, 18] — a tabela conta 14 jogos e as fontes trazem 16
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1983

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1984

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1985

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)

### 1986

- tabela publicada x jogos — Standings - First and second stage / -: ABC tabela [23, 10, 9, 4, 22, 13] jogos [24, 10, 10, 4, 22, 13] — a tabela conta 23 jogos e as fontes trazem 24
- tabela publicada x jogos — Standings - First and second stage / -: América-RN tabela [19, 7, 4, 8, 22, 21] jogos [20, 7, 5, 8, 22, 21] — a tabela conta 19 jogos e as fontes trazem 20
- tabela publicada x jogos — Fase final / -: ABC tabela [32, 12, 12, 8, 28, 18] jogos [33, 12, 13, 8, 28, 18] — a tabela conta 32 jogos e as fontes trazem 33
- tabela publicada x jogos — Fase final / -: América-RN tabela [27, 12, 6, 9, 31, 25] jogos [28, 12, 7, 9, 31, 25] — a tabela conta 27 jogos e as fontes trazem 28
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Alecrim

### 1987

- tabela publicada x jogos — 1º Turno / GRUPO B: Atlético Potiguar tabela [3, 0, 0, 3, 1, 11] jogos [3, 0, 0, 3, 1, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Segunda fase / Grupo dos Classificados: Potiguar tabela [6, 2, 2, 2, 7, 7] jogos [6, 2, 1, 3, 7, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / GRUPO A: América-RN tabela [4, 4, 0, 0, 4, 0] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — 2º Turno / GRUPO A: ABC tabela [4, 1, 1, 2, 2, 4] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — 2º Turno / GRUPO A: Riachuelo-RN tabela [4, 1, 0, 3, 3, 5] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — 2º Turno / GRUPO B: Baraúnas tabela [3, 1, 2, 0, 4, 3] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — 2º Turno / GRUPO B: Alecrim tabela [3, 1, 2, 0, 4, 3] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — 2º Turno / GRUPO B: Potiguar tabela [3, 1, 1, 1, 4, 2] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — 2º Turno / GRUPO B: Atlético Potiguar tabela [3, 0, 1, 2, 1, 5] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — 2º Turno / Grupo dos Classificados: ABC tabela [6, 3, 2, 1, 7, 2] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — 2º Turno / Grupo dos Classificados: Baraúnas tabela [6, 3, 1, 2, 6, 5] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — 2º Turno / Grupo dos Classificados: Alecrim tabela [6, 2, 1, 3, 4, 5] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — 2º Turno / Grupo dos Classificados: América-RN tabela [6, 1, 2, 3, 1, 5] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — 2º Turno / Grupo Repescagem: Potiguar tabela [4, 3, 1, 0, 7, 1] jogos [5, 4, 1, 0, 10, 1] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / Grupo Repescagem: Atlético Potiguar tabela [4, 0, 2, 2, 3, 7] jogos [5, 0, 2, 3, 3, 10] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno - Final / -: Baraúnas tabela [2, 1, 1, 0, 1, 0] jogos [3, 2, 1, 0, 1, 0] — a tabela conta 2 jogos e as fontes trazem 3
- tabela publicada x jogos — 2º Turno - Final / -: ABC tabela [4, 2, 0, 2, 0, 0] jogos [3, 0, 2, 1, 0, 0] — a tabela conta 4 jogos e as fontes trazem 3
- tabela publicada x jogos — 3º Turno - Final / -: América-RN tabela [3, 1, 2, 0, 4, 3] jogos [4, 2, 2, 0, 5, 3] — a tabela conta 3 jogos e as fontes trazem 4
- tabela publicada x jogos — 3º Turno - Final / -: Riachuelo-RN tabela [3, 1, 2, 0, 1, 0] jogos [4, 1, 2, 1, 1, 1] — a tabela conta 3 jogos e as fontes trazem 4
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): RIACHUELO
- RIACHUELO — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)
- 1º Turno - Segunda fase / Grupo dos Classificados: Potiguar com 5 pontos na tabela (-1), mas a linha não fecha com os jogos lidos: sem ajuste

### 1988

- tabela publicada x jogos — 1º Turno / Grupo A: Alecrim tabela [6, 1, 3, 2, 5, 5] jogos [6, 1, 3, 2, 5, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Segunda fase / -: América-RN tabela [6, 5, 1, 0, 13, 1] jogos [46, 28, 15, 3, 80, 23] — a tabela conta 6 jogos e as fontes trazem 46
- tabela publicada x jogos — 1º Turno - Segunda fase / -: ABC tabela [6, 2, 1, 3, 8, 12] jogos [34, 14, 11, 9, 35, 30] — a tabela conta 6 jogos e as fontes trazem 34
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Potiguar tabela [6, 2, 1, 3, 7, 10] jogos [36, 11, 10, 15, 38, 41] — a tabela conta 6 jogos e as fontes trazem 36
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Riachuelo-RN tabela [6, 1, 1, 4, 6, 11] jogos [30, 7, 8, 15, 32, 44] — a tabela conta 6 jogos e as fontes trazem 30
- tabela publicada x jogos — 2º Turno / Grupo A: América-RN tabela [6, 4, 2, 0, 15, 2] jogos [12, 9, 3, 0, 28, 3] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / Grupo A: Riachuelo-RN tabela [6, 1, 2, 3, 7, 12] jogos [12, 2, 3, 7, 13, 23] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — 2º Turno / Grupo B: Potiguar tabela [4, 1, 1, 2, 3, 4] jogos [10, 3, 2, 5, 10, 14] — a tabela conta 4 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno / Grupo B: ABC tabela [4, 1, 1, 2, 1, 3] jogos [10, 3, 2, 5, 9, 15] — a tabela conta 4 jogos e as fontes trazem 10
- tabela publicada x jogos — 3º Turno - Fase final / -: ABC tabela [6, 4, 1, 1, 7, 4] jogos [8, 4, 3, 1, 7, 4] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — 3º Turno - Fase final / -: América-RN tabela [6, 3, 3, 0, 6, 3] jogos [8, 4, 4, 0, 7, 3] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — 3º Turno - Fase final / -: Baraúnas tabela [6, 1, 2, 3, 9, 10] jogos [8, 1, 3, 4, 9, 11] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — 3º Turno - Fase final / -: América-RN tabela [2, 1, 0, 1, 0, 1] jogos [46, 28, 15, 3, 80, 23] — a tabela conta 2 jogos e as fontes trazem 46
- tabela publicada x jogos — 3º Turno - Fase final / -: ABC tabela [2, 0, 2, 0, 0, 0] jogos [34, 14, 11, 9, 35, 30] — a tabela conta 2 jogos e as fontes trazem 34
- tabela publicada x jogos — 3º Turno - Fase final / -: Baraúnas tabela [2, 0, 1, 1, 0, 1] jogos [36, 11, 14, 11, 31, 32] — a tabela conta 2 jogos e as fontes trazem 36
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)
- 3º Turno: Riachuelo-RN -5 ponto(s) (tabela da página: 0 pontos com 1 V e 3 E; punição ou bônus)

### 1989

- tabela publicada x jogos — 1º Turno / -: América-RN tabela [10, 9, 0, 1, 17, 2] jogos [11, 9, 1, 1, 17, 2] — a tabela conta 10 jogos e as fontes trazem 11
- tabela publicada x jogos — 1º Turno / -: Potiguar tabela [10, 5, 2, 3, 10, 10] jogos [11, 5, 3, 3, 10, 10] — a tabela conta 10 jogos e as fontes trazem 11
- tabela publicada x jogos — 2º Turno / -: América-RN tabela [8, 5, 3, 0, 9, 0] jogos [29, 16, 9, 4, 30, 7] — a tabela conta 8 jogos e as fontes trazem 29
- tabela publicada x jogos — 2º Turno / -: ABC tabela [8, 5, 2, 1, 11, 3] jogos [27, 15, 6, 6, 38, 14] — a tabela conta 8 jogos e as fontes trazem 27
- tabela publicada x jogos — 2º Turno / -: Baraúnas tabela [8, 2, 4, 2, 7, 5] jogos [24, 4, 8, 12, 17, 23] — a tabela conta 8 jogos e as fontes trazem 24
- tabela publicada x jogos — 2º Turno / -: Alecrim tabela [8, 1, 2, 5, 4, 16] jogos [25, 6, 8, 11, 16, 37] — a tabela conta 8 jogos e as fontes trazem 25
- tabela publicada x jogos — 2º Turno / -: Potiguar tabela [8, 1, 1, 6, 4, 11] jogos [19, 6, 4, 9, 14, 21] — a tabela conta 8 jogos e as fontes trazem 19
- tabela publicada x jogos — Fase final / -: América-RN tabela [28, 16, 8, 4, 30, 7] jogos [29, 16, 9, 4, 30, 7] — a tabela conta 28 jogos e as fontes trazem 29
- tabela publicada x jogos — Fase final / -: ABC tabela [26, 15, 5, 6, 38, 14] jogos [27, 15, 6, 6, 38, 14] — a tabela conta 26 jogos e as fontes trazem 27
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, América-RN

### 1990

- tabela publicada x jogos — 1º Turno - Segunda fase / -: América-RN tabela [4, 1, 3, 0, 2, 0] jogos [20, 9, 7, 4, 26, 20] — a tabela conta 4 jogos e as fontes trazem 20
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Baraúnas tabela [4, 1, 3, 0, 1, 0] jogos [16, 4, 6, 6, 14, 20] — a tabela conta 4 jogos e as fontes trazem 16
- tabela publicada x jogos — 1º Turno - Segunda fase / -: ABC tabela [4, 1, 3, 0, 3, 2] jogos [20, 10, 9, 1, 28, 12] — a tabela conta 4 jogos e as fontes trazem 20
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Alecrim tabela [4, 1, 1, 2, 3, 3] jogos [16, 4, 6, 6, 14, 16] — a tabela conta 4 jogos e as fontes trazem 16
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Potiguar tabela [4, 0, 2, 2, 1, 5] jogos [16, 1, 4, 11, 10, 24] — a tabela conta 4 jogos e as fontes trazem 16
- tabela publicada x jogos — 2º Turno / -: ABC tabela [4, 2, 2, 0, 7, 3] jogos [5, 2, 3, 0, 8, 4] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / -: América-RN tabela [4, 2, 2, 0, 6, 4] jogos [5, 2, 3, 0, 7, 5] — a tabela conta 4 jogos e as fontes trazem 5
- classificação geral da página: ABC -1 ponto(s) no total (28 pontos com 10 V e 9 E)

### 1991

- tabela publicada x jogos — 1º Turno / -: Potiguar tabela [5, 2, 1, 2, 6, 9] jogos [5, 2, 1, 2, 6, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Potyguar Seridoense tabela [5, 0, 2, 3, 2, 4] jogos [5, 0, 2, 3, 2, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Potiguar tabela [5, 2, 1, 2, 6, 9] jogos [5, 2, 1, 2, 6, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Potyguar Seridoense tabela [5, 0, 2, 3, 2, 4] jogos [5, 0, 2, 3, 2, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: América-RN tabela [5, 3, 0, 2, 8, 2] jogos [5, 3, 0, 2, 8, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Alecrim tabela [5, 2, 1, 2, 5, 5] jogos [5, 2, 1, 2, 5, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: América-RN tabela [5, 3, 0, 2, 8, 2] jogos [5, 3, 0, 2, 8, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Alecrim tabela [5, 2, 1, 2, 5, 5] jogos [5, 2, 1, 2, 5, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: América-RN tabela [28, 18, 5, 5, 46, 14] jogos [28, 18, 5, 5, 46, 15] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Potiguar tabela [26, 10, 10, 6, 25, 24] jogos [26, 10, 10, 6, 25, 21] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Alecrim tabela [26, 7, 5, 14, 22, 35] jogos [26, 7, 5, 14, 22, 34] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Potyguar Seridoense tabela [18, 1, 6, 11, 13, 27] jogos [18, 1, 6, 11, 13, 30] — há jogo do clube sem conferência no ogol
- Fase final: América-RN com 45 pontos na classificação geral (+4), mas a linha não fecha com os jogos lidos: sem ajuste

### 1992

- tabela publicada x jogos — 1º Turno - Segunda fase / -: ABC tabela [6, 3, 2, 1, 7, 5] jogos [6, 3, 2, 1, 8, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Segunda fase / -: Desportiva Vale do Açu tabela [6, 2, 2, 2, 4, 5] jogos [6, 2, 2, 2, 5, 6] — há jogo do clube sem conferência no ogol

### 1993

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Currais Novos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Riachuelo
- Currais Novos — clube que o ogol não tem; entra só pela RSSSF
- Riachuelo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Riachuelo-RN)
- vencedor da final pelos jogos (América-RN) diferente do campeão oficial (ABC); fica o oficial

### 1994

- tabela publicada x jogos — 2º Turno / -: Potiguar tabela [10, 4, 4, 2, 14, 17] jogos [10, 3, 4, 3, 14, 17] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Vênus-RN tabela [10, 3, 4, 3, 11, 13] jogos [10, 3, 4, 3, 10, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: ABC tabela [10, 5, 2, 3, 16, 7] jogos [10, 5, 2, 3, 15, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Areia Branca tabela [10, 3, 3, 4, 10, 15] jogos [10, 3, 3, 4, 10, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Potiguar tabela [10, 4, 4, 2, 14, 17] jogos [10, 3, 4, 3, 14, 17] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Vênus-RN tabela [10, 3, 4, 3, 11, 13] jogos [10, 3, 4, 3, 10, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: ABC tabela [10, 5, 2, 3, 16, 7] jogos [10, 5, 2, 3, 15, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Areia Branca tabela [10, 3, 3, 4, 10, 15] jogos [10, 3, 3, 4, 10, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: ABC tabela [42, 19, 13, 10, 84, 49] jogos [42, 19, 13, 10, 83, 48] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: América-RN tabela [42, 22, 11, 9, 56, 33] jogos [42, 22, 11, 9, 66, 37] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Desportiva Vale do Açu tabela [24, 5, 10, 9, 24, 42] jogos [25, 5, 10, 10, 24, 47] — a tabela conta 24 jogos e as fontes trazem 25
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Areia Branca
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Caicó
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Currais Novos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vênus
- Areia Branca — clube que o ogol não tem; entra só pela RSSSF
- Caicó — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Caicó)
- Currais Novos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Currais Novos)
- Vênus — clube que o ogol não tem; entra só pela RSSSF
- vencedor da final pelos jogos (América-RN) diferente do campeão oficial (ABC); fica o oficial

### 1995

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Caicó
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Currais Novos
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Emserv
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vênus
- Caicó — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Caicó)
- Currais Novos — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Currais Novos)
- Emserv — clube que o ogol não tem; entra só pela RSSSF
- Vênus — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vênus-RN)
- vice pela Wikipédia: Desportiva Vale do Açu (RSSSF e Wikipédia (Desportiva Vale do Açu); o Futebol Nacional e o 2º da tabela dão o América)

### 1996

- tabela publicada x jogos — 1º Turno / Grupo of the Capital: Fluminense-RN tabela [5, 0, 1, 4, 2, 7] jogos [4, 0, 1, 3, 2, 7] — a tabela conta 5 jogos e as fontes trazem 4
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Caicó
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Fluminense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Macau
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Mossoró
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Parnamirim
- Caicó — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Caicó)
- Fluminense — clube que o ogol não tem; entra só pela RSSSF
- Macau — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Macau)
- Mossoró — clube que o ogol não tem; entra só pela RSSSF
- Parnamirim — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Parnamirim SC)

### 1997

- tabela publicada x jogos — Primeira fase / -: ABC tabela [6, 5, 0, 1, 16, 8] jogos [12, 9, 1, 2, 26, 12] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — Primeira fase / -: Potiguar tabela [6, 3, 2, 1, 13, 7] jogos [12, 5, 3, 4, 18, 18] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — Primeira fase / -: América-RN tabela [6, 1, 2, 3, 6, 9] jogos [12, 4, 4, 4, 17, 12] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — Primeira fase / -: ABC tabela [6, 4, 1, 1, 10, 4] jogos [12, 9, 1, 2, 26, 12] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — Primeira fase / -: América-RN tabela [6, 3, 2, 1, 11, 3] jogos [12, 4, 4, 4, 17, 12] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — Primeira fase / -: Potiguar tabela [6, 2, 1, 3, 5, 11] jogos [12, 5, 3, 4, 18, 18] — a tabela conta 6 jogos e as fontes trazem 12
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Fluminense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Parnamirim
- Fluminense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Fluminense-RN)
- Parnamirim — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Parnamirim SC)
- Primeira fase: ABC +1 ponto(s) (tabela da página: 16 pontos com 5 V e 0 E; a página fala em pontos de bônus)
- Primeira fase: ABC +1 ponto(s) (tabela da página: 14 pontos com 4 V e 1 E; a página fala em pontos de bônus)

### 1998

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Areia Branca
- Areia Branca — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Areia Branca)

### 1999

- tabela publicada x jogos — Primeira fase / -: Pauferrense tabela [7, 2, 4, 1, 5, 5] jogos [7, 2, 3, 2, 5, 5] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): São Paulo
- São Paulo — clube que o ogol não tem; entra só pela RSSSF
- vencedor da final pelos jogos (América-RN) diferente do campeão oficial (ABC); fica o oficial
- Primeira fase: Pauferrense com 9 pontos na tabela (-1), mas a linha não fecha com os jogos lidos: sem ajuste

### 2000

- tabela publicada x jogos — 1º Turno / Grupo A: São Gonçalo-RN tabela [8, 6, 1, 1, 13, 7] jogos [8, 5, 2, 1, 16, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / Grupo A: ABC tabela [8, 4, 2, 2, 21, 12] jogos [8, 5, 2, 1, 23, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / Grupo A: Alecrim tabela [8, 2, 2, 4, 10, 13] jogos [8, 1, 4, 3, 5, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / Grupo A: São Paulo-RN tabela [8, 1, 2, 5, 12, 21] jogos [8, 1, 2, 5, 12, 23] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / Grupo B: Coríntians-RN tabela [8, 4, 1, 3, 12, 10] jogos [8, 4, 1, 3, 12, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / Grupo B: Pauferrense tabela [8, 1, 1, 6, 5, 18] jogos [8, 1, 1, 6, 6, 18] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / Grupo A: América-RN tabela [8, 4, 4, 0, 14, 6] jogos [6, 3, 3, 0, 10, 4] — a tabela conta 8 jogos e as fontes trazem 6
- tabela publicada x jogos — 2º Turno / Grupo A: São Gonçalo-RN tabela [8, 3, 4, 1, 12, 6] jogos [6, 1, 4, 1, 7, 6] — a tabela conta 8 jogos e as fontes trazem 6
- tabela publicada x jogos — 2º Turno / -: ABC tabela [8, 5, 2, 1, 21, 9] jogos [10, 7, 2, 1, 27, 9] — a tabela conta 8 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno / -: Atlético Piranhas tabela [8, 3, 3, 2, 12, 13] jogos [10, 5, 3, 2, 15, 14] — a tabela conta 8 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno / -: Baraúnas tabela [8, 3, 1, 4, 11, 17] jogos [10, 3, 1, 6, 11, 21] — a tabela conta 8 jogos e as fontes trazem 10
- tabela publicada x jogos — 2º Turno - Semifinal / -: ABC tabela [2, 2, 0, 0, 6, 0] jogos [32, 19, 9, 4, 64, 28] — a tabela conta 2 jogos e as fontes trazem 32
- tabela publicada x jogos — 2º Turno - Semifinal / -: América-RN tabela [2, 2, 0, 0, 4, 0] jogos [32, 16, 10, 6, 53, 25] — a tabela conta 2 jogos e as fontes trazem 32
- tabela publicada x jogos — 2º Turno - Semifinal / -: Atlético Piranhas tabela [2, 2, 0, 0, 3, 1] jogos [24, 10, 5, 9, 30, 35] — a tabela conta 2 jogos e as fontes trazem 24
- tabela publicada x jogos — 2º Turno - Semifinal / -: São Gonçalo-RN tabela [2, 0, 0, 2, 1, 3] jogos [32, 14, 11, 7, 48, 27] — a tabela conta 2 jogos e as fontes trazem 32
- tabela publicada x jogos — 2º Turno - Semifinal / -: Baraúnas tabela [2, 0, 0, 2, 0, 4] jogos [18, 5, 3, 10, 21, 35] — a tabela conta 2 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno - Semifinal / -: Potiguar tabela [2, 0, 0, 2, 0, 6] jogos [20, 6, 5, 9, 27, 38] — a tabela conta 2 jogos e as fontes trazem 20
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): São Paulo
- São Paulo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (São Paulo-RN)

### 2001

- tabela publicada x jogos — Primeira fase / -: Coríntians-RN tabela [9, 7, 2, 0, 22, 5] jogos [11, 9, 2, 0, 26, 7] — a tabela conta 9 jogos e as fontes trazem 11
- tabela publicada x jogos — Primeira fase / -: ABC tabela [9, 5, 3, 1, 24, 8] jogos [11, 5, 3, 3, 26, 12] — a tabela conta 9 jogos e as fontes trazem 11
- tabela publicada x jogos — Primeira fase / -: Parnamirim SC tabela [9, 2, 3, 4, 10, 15] jogos [9, 2, 3, 4, 11, 17] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Pauferrense tabela [9, 1, 2, 6, 6, 18] jogos [9, 1, 2, 6, 6, 19] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Parnamirim SC tabela [9, 2, 3, 4, 10, 15] jogos [9, 2, 3, 4, 11, 17] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Pauferrense tabela [9, 1, 2, 6, 6, 18] jogos [9, 1, 2, 6, 6, 19] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Coríntians-RN tabela [9, 7, 1, 1, 20, 4] jogos [8, 6, 1, 1, 19, 4] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — Segunda fase / -: América-RN tabela [9, 7, 0, 2, 22, 7] jogos [8, 7, 0, 1, 22, 6] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — Segunda fase / -: São Gonçalo-RN tabela [9, 4, 4, 1, 15, 5] jogos [9, 4, 4, 1, 16, 5] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Atlético Piranhas tabela [9, 4, 3, 2, 19, 10] jogos [9, 4, 3, 2, 18, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Potiguar tabela [9, 4, 0, 5, 15, 19] jogos [9, 4, 0, 5, 13, 19] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Pauferrense tabela [9, 2, 2, 5, 9, 13] jogos [9, 2, 2, 5, 9, 12] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Baraúnas tabela [9, 0, 0, 9, 2, 28] jogos [9, 0, 0, 9, 2, 27] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Coríntians-RN tabela [9, 7, 1, 1, 20, 4] jogos [8, 6, 1, 1, 19, 4] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — Segunda fase / -: América-RN tabela [9, 7, 0, 2, 22, 7] jogos [8, 7, 0, 1, 22, 6] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — Segunda fase / -: São Gonçalo-RN tabela [9, 4, 4, 1, 15, 5] jogos [9, 4, 4, 1, 16, 5] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Atlético Piranhas tabela [9, 4, 3, 2, 19, 10] jogos [9, 4, 3, 2, 18, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Potiguar tabela [9, 4, 0, 5, 15, 19] jogos [9, 4, 0, 5, 13, 19] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Pauferrense tabela [9, 2, 2, 5, 9, 13] jogos [9, 2, 2, 5, 9, 12] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Baraúnas tabela [9, 0, 0, 9, 2, 28] jogos [9, 0, 0, 9, 2, 27] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- ano errado na data do ogol — ABC 1-2 Coríntians-RN: RSSSF 2001-05-09, ogol 2002-05-09; fica a da RSSSF
- ano errado na data do ogol — Coríntians-RN 2-1 ABC: RSSSF 2001-05-13, ogol 2002-05-13; fica a da RSSSF
- ano errado na data do ogol — América-RN 3-0 Coríntians-RN: RSSSF 2001-06-17, ogol 2002-06-17; fica a da RSSSF
- ano errado na data do ogol — Coríntians-RN 1-0 América-RN: RSSSF 2001-06-20, ogol 2002-06-20; fica a da RSSSF
- ano errado na data do ogol — América-RN 0-1 Coríntians-RN: RSSSF 2001-06-24, ogol 2002-06-24; fica a da RSSSF
- ano errado na data do ogol — Coríntians-RN 1-0 América-RN: RSSSF 2001-06-27, ogol 2002-06-27; fica a da RSSSF
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Coríntians-RN

### 2002

- placar diferente no ogol — São Gonçalo-RN x Coríntians-RN (2002-06-05): RSSSF 0-1, ogol 1-1; fica o da RSSSF
- jogo só no ogol, incluído em First Stage: São Gonçalo-RN 0-0 Coríntians-RN (2002-04-17)
- jogo só no ogol, incluído em Final: Coríntians-RN 2-2 São Gonçalo-RN (2002-04-21)
- vencedor da final pelos jogos (Coríntians-RN) diferente do campeão oficial (América-RN); fica o oficial
- Segunda fase: São Gonçalo-RN +2 ponto(s) (tabela da página: 23 pontos com 6 V e 3 E; punição ou bônus)
- Segunda fase: Coríntians-RN +3 ponto(s) (tabela da página: 21 pontos com 6 V e 0 E; punição ou bônus)

### 2003

- tabela publicada x jogos — Primeira fase / -: América-RN tabela [4, 4, 0, 0, 13, 7] jogos [4, 4, 0, 0, 13, 6] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / Grupo B: Potyguar Seridoense tabela [4, 0, 0, 4, 4, 11] jogos [4, 0, 0, 4, 5, 12] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada

### 2004

- tabela publicada x jogos — Final / -: Potiguar tabela [12, 3, 2, 7, 21, 36] jogos [18, 9, 7, 2, 37, 18] — a tabela conta 12 jogos e as fontes trazem 18
- tabela publicada x jogos — Final / -: Coríntians-RN tabela [16, 7, 3, 6, 27, 11] jogos [16, 7, 3, 6, 27, 22] — placar diverge entre RSSSF e ogol em América-RN x Coríntians-RN (5-0 x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Final / -: ASSU tabela [14, 7, 2, 5, 24, 27] jogos [14, 7, 2, 5, 23, 27] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Final / -: Caicó tabela [14, 4, 6, 4, 17, 15] jogos [14, 4, 6, 4, 17, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- placar diferente no ogol — América-RN x Coríntians-RN (2004-04-04): RSSSF 5-0, ogol 3-0; fica o da RSSSF

### 2005

- placar diferente no ogol — ASSU x Potiguar (2005-05-01): RSSSF 4-1, ogol 4-0; fica o da RSSSF
- jogo só no ogol, incluído em First Phase / Group A: Potyguar Seridoense 2-1 Potiguar de Parnamirim (2005-04-10)

### 2006

- jogo anulado ou cancelado fica de fora: ABC 1-2 Potiguar/M (2006-03-31) [annulled]
- jogo anulado ou cancelado fica de fora: Potiguar/M 1-2 ABC (2006-04-02) [annulled]
- jogo anulado ou cancelado fica de fora: Potiguar/M 0-2 Baraúnas (2006-04-05) [annulled]
- jogo anulado ou cancelado fica de fora: Baraúnas 1-3 Potiguar/M (2006-04-09) [annulled]
- placar diferente no ogol — São Gonçalo-RN x Macau (2006-02-12): RSSSF 3-0, ogol 3-1; fica o da RSSSF
- placar diferente no ogol — Baraúnas x Alecrim (2006-03-08): RSSSF 4-1, ogol 3-1; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ABC 1-1 Macau: RSSSF 2006-01-28, ogol 2006-02-05; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ASSU 1-0 Alecrim: RSSSF 2006-01-29, ogol 2006-02-05; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Baraúnas 6-2 Coríntians-RN: RSSSF 2006-01-29, ogol 2006-02-05; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santa Cruz-RN 1-1 Potiguar de Parnamirim: RSSSF 2006-01-29, ogol 2006-02-05; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Potiguar 1-0 América-RN: RSSSF 2006-02-01, ogol 2006-02-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Potiguar de Parnamirim 1-2 Baraúnas: RSSSF 2006-02-01, ogol 2006-02-05; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Coríntians-RN 2-3 São Gonçalo-RN: RSSSF 2006-02-01, ogol 2006-02-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Macau 1-1 Santa Cruz-RN: RSSSF 2006-02-01, ogol 2006-02-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Potyguar Seridoense 0-0 ASSU: RSSSF 2006-02-01, ogol 2006-02-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ABC 0-1 São Gonçalo-RN: RSSSF 2006-02-05, ogol 2006-02-12; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Potyguar Seridoense 1-3 Coríntians-RN: RSSSF 2006-02-05, ogol 2006-02-12; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ASSU 1-3 Baraúnas: RSSSF 2006-02-05, ogol 2006-02-12; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Potiguar 1-0 Macau: RSSSF 2006-02-05, ogol 2006-02-12; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Macau 0-2 América-RN: RSSSF 2006-02-08, ogol 2006-02-15; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Baraúnas 1-1 ABC: RSSSF 2006-02-08, ogol 2006-02-15; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santa Cruz-RN 0-0 São Gonçalo-RN: RSSSF 2006-02-08, ogol 2006-02-12; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Coríntians-RN 1-1 Alecrim: RSSSF 2006-02-08, ogol 2006-02-15; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ASSU 3-2 Potiguar: RSSSF 2006-02-08, ogol 2006-02-15; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Potiguar de Parnamirim 2-0 Potyguar Seridoense: RSSSF 2006-02-08, ogol 2006-02-12; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Potyguar Seridoense 1-2 ABC: RSSSF 2006-02-12, ogol 2006-02-19; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ASSU 2-0 Potiguar de Parnamirim: RSSSF 2006-02-12, ogol 2006-02-19; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santa Cruz-RN 3-2 Coríntians-RN: RSSSF 2006-02-12, ogol 2006-02-18; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — América-RN 2-0 Santa Cruz-RN: RSSSF 2006-02-15, ogol 2006-02-22; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — São Gonçalo-RN 1-1 Potyguar Seridoense: RSSSF 2006-02-15, ogol 2006-02-20; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Alecrim 1-0 Potiguar: RSSSF 2006-02-15, ogol 2006-02-19; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Coríntians-RN 2-1 Potiguar de Parnamirim: RSSSF 2006-02-15, ogol 2006-02-22; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Baraúnas 3-0 Macau: RSSSF 2006-02-15, ogol 2006-02-22; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Macau 3-0 Potyguar Seridoense: RSSSF 2006-02-18, ogol 2006-03-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santa Cruz-RN 1-2 ASSU: RSSSF 2006-02-20, ogol 2006-03-05; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Coríntians-RN 2-1 Potiguar: RSSSF 2006-02-20, ogol 2006-03-05; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Baraúnas 2-0 São Gonçalo-RN: RSSSF 2006-02-20, ogol 2006-03-05; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Potiguar de Parnamirim 3-0 Alecrim: RSSSF 2006-02-20, ogol 2006-03-02; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — América-RN 0-3 ABC: RSSSF 2006-02-20, ogol 2006-03-05; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — São Gonçalo-RN 1-2 Potiguar de Parnamirim: RSSSF 2006-02-22, ogol 2006-03-09; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — América-RN 1-1 Baraúnas: RSSSF 2006-02-22, ogol 2006-03-06; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Alecrim 2-1 Potyguar Seridoense: RSSSF 2006-02-22, ogol 2006-03-05; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Potiguar 4-2 Santa Cruz-RN: RSSSF 2006-03-01, ogol 2006-03-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ABC 5-1 Coríntians-RN: RSSSF 2006-03-02, ogol 2006-03-08; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — América-RN 0-0 São Gonçalo-RN: RSSSF 2006-03-08, ogol 2006-03-15; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Potiguar de Parnamirim 1-2 Macau: RSSSF 2006-03-08, ogol 2006-03-12; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Baraúnas 4-1 Alecrim: RSSSF 2006-03-08, ogol 2006-03-12; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ASSU 2-2 Coríntians-RN: RSSSF 2006-03-08, ogol 2006-03-15; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Potyguar Seridoense 1-4 Santa Cruz-RN: RSSSF 2006-03-08, ogol 2006-03-15; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ABC 1-2 Potiguar: RSSSF 2006-03-10, ogol 2006-03-15; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ABC 1-2 Potiguar de Parnamirim: RSSSF 2006-03-12, ogol 2006-03-19; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — São Gonçalo-RN 0-0 ASSU: RSSSF 2006-03-12, ogol 2006-03-18; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Alecrim 2-1 Macau: RSSSF 2006-03-12, ogol 2006-03-18; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Coríntians-RN 1-2 América-RN: RSSSF 2006-03-12, ogol 2006-03-26; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santa Cruz-RN 3-2 Baraúnas: RSSSF 2006-03-12, ogol 2006-03-19; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Potiguar 4-0 Potyguar Seridoense: RSSSF 2006-03-12, ogol 2006-06-07; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — São Gonçalo-RN 1-1 Baraúnas: RSSSF 2006-03-15, ogol 2006-03-30; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Alecrim 0-1 América-RN: RSSSF 2006-03-15, ogol 2006-06-12; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santa Cruz-RN 3-3 Potiguar: RSSSF 2006-03-15, ogol 2006-06-15; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ABC 2-2 ASSU: RSSSF 2006-03-15, ogol 2006-06-18; fica a da RSSSF
- mando invertido e placar diferente no ogol — RSSSF ABC 1-1 Alecrim, ogol Alecrim 1-1 ABC (2006-02-05); fica a RSSSF
- mando invertido no ogol — RSSSF Alecrim 3-2 São Gonçalo-RN, ogol São Gonçalo-RN 2-3 Alecrim (2006-03-08); fica a RSSSF
- jogo só no ogol, incluído em First Phase: Baraúnas 2-1 Potiguar (2006-02-19)
- jogo só no ogol, incluído em First Phase: América-RN 2-1 Alecrim (2006-02-25)
- jogo só no ogol, incluído em First Phase: Macau 1-2 ASSU (2006-03-08)
- só na RSSSF (não achado no ogol): Alecrim 1-2 América-RN (2006-02-12)
- só na RSSSF (não achado no ogol): Potiguar 1-2 Baraúnas (2006-02-12)
- só na RSSSF (não achado no ogol): ASSU 2-1 Macau (2006-02-22)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Baraúnas

### 2007

- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Potiguar de Parnamirim 1-5 América-RN: RSSSF 2007-03-28, ogol 2007-03-20; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Coríntians-RN 1-0 ABC: RSSSF 2007-03-28, ogol 2007-03-20; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Potiguar 0-0 ASSU: RSSSF 2007-03-28, ogol 2007-03-20; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Macau 0-0 Baraúnas: RSSSF 2007-03-28, ogol 2007-03-20; fica a da RSSSF
- Primeira fase: ABC +1 ponto(s) (tabela da página: 21 pontos com 6 V e 2 E; punição ou bônus)
- Primeira fase: Baraúnas -1 ponto(s) (tabela da página: 15 pontos com 4 V e 4 E; punição ou bônus)
- Primeira fase: São Gonçalo-RN -6 ponto(s) (tabela da página: 6 pontos com 3 V e 3 E; punição ou bônus)

### 2008

- tabela publicada x jogos — Primeira fase / Grupo A: Potyguar Seridoense tabela [6, 5, 0, 1, 13, 7] jogos [5, 2, 0, 3, 7, 8] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo A: Potiguar tabela [6, 4, 1, 1, 11, 4] jogos [5, 2, 2, 1, 9, 10] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo A: ABC tabela [6, 2, 2, 2, 7, 8] jogos [5, 4, 1, 0, 11, 3] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo A: Santa Cruz-RN tabela [6, 1, 4, 1, 10, 9] jogos [5, 3, 1, 1, 10, 8] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo A: São Gonçalo-RN tabela [6, 1, 3, 2, 11, 12] jogos [5, 0, 2, 3, 6, 10] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo A: Potiguar de Parnamirim tabela [6, 1, 1, 4, 7, 11] jogos [5, 1, 0, 4, 5, 9] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo B: Alecrim tabela [6, 3, 2, 1, 8, 6] jogos [5, 2, 0, 3, 6, 7] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo B: América-RN tabela [6, 2, 3, 1, 10, 8] jogos [5, 2, 2, 1, 5, 4] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo B: Baraúnas tabela [6, 1, 3, 2, 8, 11] jogos [5, 2, 2, 1, 6, 3] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo B: Macau tabela [6, 1, 2, 3, 6, 9] jogos [5, 1, 1, 3, 2, 4] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo B: Coríntians-RN tabela [6, 1, 1, 4, 4, 10] jogos [5, 1, 1, 3, 3, 7] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo B: ASSU tabela [6, 3, 0, 3, 15, 15] jogos [5, 3, 2, 0, 5, 2] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo A: Potyguar Seridoense tabela [6, 5, 0, 1, 13, 7] jogos [5, 2, 0, 3, 7, 8] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo A: Potiguar tabela [6, 4, 1, 1, 11, 4] jogos [5, 2, 2, 1, 9, 10] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo A: ABC tabela [6, 2, 2, 2, 7, 8] jogos [5, 4, 1, 0, 11, 3] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo A: Santa Cruz-RN tabela [6, 1, 4, 1, 10, 9] jogos [5, 3, 1, 1, 10, 8] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo A: São Gonçalo-RN tabela [6, 1, 3, 2, 11, 12] jogos [5, 0, 2, 3, 6, 10] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo A: Potiguar de Parnamirim tabela [6, 1, 1, 4, 7, 11] jogos [5, 1, 0, 4, 5, 9] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo B: Alecrim tabela [6, 3, 2, 1, 8, 6] jogos [5, 2, 0, 3, 6, 7] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo B: América-RN tabela [6, 2, 3, 1, 10, 8] jogos [5, 2, 2, 1, 5, 4] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo B: Baraúnas tabela [6, 1, 3, 2, 8, 11] jogos [5, 2, 2, 1, 6, 3] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo B: Macau tabela [6, 1, 2, 3, 6, 9] jogos [5, 1, 1, 3, 2, 4] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo B: Coríntians-RN tabela [6, 1, 1, 4, 4, 10] jogos [5, 1, 1, 3, 3, 7] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Primeira fase / Grupo B: ASSU tabela [6, 3, 0, 3, 15, 15] jogos [5, 3, 2, 0, 5, 2] — a tabela conta 6 jogos e as fontes trazem 5
- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de Santa Cruz-RN x ASSU na Stage semifinals: sempre na mesma ordem) — ogol ASSU 1-1 Santa Cruz-RN (2008-02-15)
- placar diferente no ogol — Potyguar Seridoense x Alecrim (2008-02-21): RSSSF 2-0, ogol 2-1; fica o da RSSSF
- classificação geral da página: ASSU -6 ponto(s) no total (3 pontos com 3 V e 0 E)

### 2009

- sem ocorrências

### 2010

- tabela publicada x jogos — Segunda fase / -: ABC tabela [9, 7, 2, 0, 27, 8] jogos [11, 8, 2, 1, 33, 11] — a tabela conta 9 jogos e as fontes trazem 11
- tabela publicada x jogos — Segunda fase / -: América-RN tabela [9, 5, 2, 2, 15, 9] jogos [11, 6, 2, 3, 18, 12] — a tabela conta 9 jogos e as fontes trazem 11
- tabela publicada x jogos — Segunda fase / -: Coríntians-RN tabela [9, 4, 0, 5, 15, 18] jogos [13, 6, 0, 7, 21, 27] — a tabela conta 9 jogos e as fontes trazem 13
- tabela publicada x jogos — Segunda fase / -: ABC tabela [9, 7, 2, 0, 27, 8] jogos [11, 8, 2, 1, 33, 11] — a tabela conta 9 jogos e as fontes trazem 11
- tabela publicada x jogos — Segunda fase / -: América-RN tabela [9, 5, 2, 2, 15, 9] jogos [11, 6, 2, 3, 18, 12] — a tabela conta 9 jogos e as fontes trazem 11
- tabela publicada x jogos — Segunda fase / -: Coríntians-RN tabela [9, 4, 0, 5, 15, 18] jogos [13, 6, 0, 7, 21, 27] — a tabela conta 9 jogos e as fontes trazem 13
- vice pela Wikipédia: Coríntians-RN (RSSSF, Futebol Nacional e Wikipédia (Coríntians); o 2º da tabela é o América)

### 2011

- tabela publicada x jogos — Primeira fase / -: Santa Cruz-RN tabela [9, 8, 1, 0, 16, 5] jogos [18, 11, 4, 3, 30, 16] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: ABC tabela [9, 8, 0, 1, 26, 5] jogos [18, 16, 1, 1, 42, 8] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: América-RN tabela [9, 6, 0, 3, 13, 5] jogos [18, 12, 1, 5, 35, 9] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Palmeira do Potengi tabela [9, 4, 1, 4, 10, 10] jogos [18, 8, 3, 7, 24, 21] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Alecrim tabela [9, 3, 2, 4, 7, 12] jogos [18, 4, 4, 10, 11, 27] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Baraúnas tabela [9, 3, 1, 5, 5, 7] jogos [18, 7, 3, 8, 21, 18] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Potiguar tabela [9, 2, 3, 4, 5, 12] jogos [18, 5, 3, 10, 14, 27] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: ASSU tabela [9, 3, 0, 6, 6, 17] jogos [18, 5, 2, 11, 19, 38] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Coríntians-RN tabela [9, 1, 4, 4, 5, 8] jogos [18, 4, 6, 8, 16, 24] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Centenário Pauferrense tabela [9, 0, 2, 7, 3, 15] jogos [18, 3, 3, 12, 8, 32] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: ABC tabela [9, 8, 1, 0, 16, 3] jogos [18, 16, 1, 1, 42, 8] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: América-RN tabela [9, 6, 1, 2, 22, 4] jogos [18, 12, 1, 5, 35, 9] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Baraúnas tabela [9, 4, 2, 3, 16, 11] jogos [18, 7, 3, 8, 21, 18] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Palmeira do Potengi tabela [9, 4, 2, 3, 14, 11] jogos [18, 8, 3, 7, 24, 21] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Santa Cruz-RN tabela [9, 3, 3, 3, 14, 11] jogos [18, 11, 4, 3, 30, 16] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Coríntians-RN tabela [9, 3, 2, 4, 11, 16] jogos [18, 4, 6, 8, 16, 24] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Centenário Pauferrense tabela [9, 3, 1, 5, 5, 17] jogos [18, 3, 3, 12, 8, 32] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Potiguar tabela [9, 3, 0, 6, 9, 15] jogos [18, 5, 3, 10, 14, 27] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: ASSU tabela [9, 2, 2, 5, 13, 21] jogos [18, 5, 2, 11, 19, 38] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Alecrim tabela [9, 1, 2, 6, 4, 15] jogos [18, 4, 4, 10, 11, 27] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: ABC tabela [9, 8, 1, 0, 16, 3] jogos [18, 16, 1, 1, 42, 8] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: América-RN tabela [9, 6, 1, 2, 22, 4] jogos [18, 12, 1, 5, 35, 9] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Baraúnas tabela [9, 4, 2, 3, 16, 11] jogos [18, 7, 3, 8, 21, 18] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Palmeira do Potengi tabela [9, 4, 2, 3, 14, 11] jogos [18, 8, 3, 7, 24, 21] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Santa Cruz-RN tabela [9, 3, 3, 3, 14, 11] jogos [18, 11, 4, 3, 30, 16] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Coríntians-RN tabela [9, 3, 2, 4, 11, 16] jogos [18, 4, 6, 8, 16, 24] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Centenário Pauferrense tabela [9, 3, 1, 5, 5, 17] jogos [18, 3, 3, 12, 8, 32] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Potiguar tabela [9, 3, 0, 6, 9, 15] jogos [18, 5, 3, 10, 14, 27] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: ASSU tabela [9, 2, 2, 5, 13, 21] jogos [18, 5, 2, 11, 19, 38] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Alecrim tabela [9, 1, 2, 6, 4, 15] jogos [18, 4, 4, 10, 11, 27] — a tabela conta 9 jogos e as fontes trazem 18
- mando invertido no ogol — RSSSF Palmeira do Potengi 0-0 Alecrim, ogol Alecrim 0-0 Palmeira do Potengi (2011-04-17); fica a RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Baraúnas 1-0 Coríntians-RN: RSSSF 2011-03-03, ogol 2011-03-09; fica a da RSSSF
- vencedor da final pelos jogos (Santa Cruz-RN) diferente do campeão oficial (ABC); fica o oficial

### 2012

- tabela publicada x jogos — Primeira fase / -: ABC tabela [9, 5, 3, 1, 18, 9] jogos [18, 11, 5, 2, 31, 12] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: América-RN tabela [9, 5, 1, 3, 22, 10] jogos [18, 9, 3, 6, 36, 20] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Santa Cruz-RN tabela [9, 5, 0, 4, 17, 9] jogos [18, 9, 3, 6, 29, 14] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Coríntians-RN tabela [9, 4, 3, 2, 11, 6] jogos [18, 5, 8, 5, 20, 18] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Potiguar tabela [9, 4, 1, 4, 12, 14] jogos [18, 5, 4, 9, 16, 22] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Palmeira do Potengi tabela [9, 4, 1, 4, 8, 11] jogos [18, 5, 6, 7, 14, 18] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Baraúnas tabela [9, 3, 4, 2, 8, 6] jogos [18, 8, 7, 3, 17, 10] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: ASSU tabela [9, 3, 1, 5, 9, 15] jogos [18, 7, 3, 8, 19, 24] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Caicó tabela [9, 2, 2, 5, 6, 21] jogos [18, 3, 4, 11, 12, 41] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Alecrim tabela [9, 1, 2, 6, 8, 18] jogos [18, 5, 3, 10, 20, 35] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: ABC tabela [9, 6, 2, 1, 13, 3] jogos [18, 11, 5, 2, 31, 12] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Baraúnas tabela [9, 5, 3, 1, 9, 4] jogos [18, 8, 7, 3, 17, 10] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Santa Cruz-RN tabela [9, 4, 3, 2, 12, 5] jogos [18, 9, 3, 6, 29, 14] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: América-RN tabela [9, 4, 2, 3, 14, 10] jogos [18, 9, 3, 6, 36, 20] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: ASSU tabela [9, 4, 2, 3, 10, 9] jogos [18, 7, 3, 8, 19, 24] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Alecrim tabela [9, 4, 1, 4, 12, 17] jogos [18, 5, 3, 10, 20, 35] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Palmeira do Potengi tabela [9, 1, 5, 3, 6, 7] jogos [18, 5, 6, 7, 14, 18] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Coríntians-RN tabela [9, 1, 5, 3, 9, 12] jogos [18, 5, 8, 5, 20, 18] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Potiguar tabela [9, 1, 3, 5, 4, 8] jogos [18, 5, 4, 9, 16, 22] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Caicó tabela [9, 1, 2, 6, 6, 20] jogos [18, 3, 4, 11, 12, 41] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: ABC tabela [9, 6, 2, 1, 13, 3] jogos [18, 11, 5, 2, 31, 12] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Baraúnas tabela [9, 5, 3, 1, 9, 4] jogos [18, 8, 7, 3, 17, 10] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Santa Cruz-RN tabela [9, 4, 3, 2, 12, 5] jogos [18, 9, 3, 6, 29, 14] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: América-RN tabela [9, 4, 2, 3, 14, 10] jogos [18, 9, 3, 6, 36, 20] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: ASSU tabela [9, 4, 2, 3, 10, 9] jogos [18, 7, 3, 8, 19, 24] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Alecrim tabela [9, 4, 1, 4, 12, 17] jogos [18, 5, 3, 10, 20, 35] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Palmeira do Potengi tabela [9, 1, 5, 3, 6, 7] jogos [18, 5, 6, 7, 14, 18] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Coríntians-RN tabela [9, 1, 5, 3, 9, 12] jogos [18, 5, 8, 5, 20, 18] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Potiguar tabela [9, 1, 3, 5, 4, 8] jogos [18, 5, 4, 9, 16, 22] — a tabela conta 9 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Caicó tabela [9, 1, 2, 6, 6, 20] jogos [18, 3, 4, 11, 12, 41] — a tabela conta 9 jogos e as fontes trazem 18
- mando invertido e placar diferente no ogol — RSSSF América-RN 1-2 ABC, ogol ABC 1-2 América-RN (2012-04-15); fica a RSSSF

### 2013

- tabela publicada x jogos — Segunda fase / -: Coríntians-RN tabela [7, 5, 1, 1, 15, 12] jogos [21, 9, 5, 7, 28, 28] — a tabela conta 7 jogos e as fontes trazem 21
- tabela publicada x jogos — Segunda fase / -: ASSU tabela [7, 4, 1, 2, 9, 12] jogos [21, 10, 1, 10, 23, 25] — a tabela conta 7 jogos e as fontes trazem 21
- tabela publicada x jogos — Segunda fase / -: Potiguar tabela [7, 2, 2, 3, 11, 10] jogos [21, 9, 5, 7, 32, 20] — a tabela conta 7 jogos e as fontes trazem 21
- tabela publicada x jogos — Segunda fase / -: Santa Cruz-RN tabela [7, 1, 2, 4, 6, 9] jogos [21, 10, 5, 6, 24, 17] — a tabela conta 7 jogos e as fontes trazem 21
- tabela publicada x jogos — Segunda fase / -: Alecrim tabela [7, 1, 2, 4, 9, 16] jogos [21, 7, 6, 8, 20, 25] — a tabela conta 7 jogos e as fontes trazem 21
- tabela publicada x jogos — Segunda fase / -: Baraúnas tabela [7, 0, 2, 5, 4, 10] jogos [21, 6, 7, 8, 21, 20] — a tabela conta 7 jogos e as fontes trazem 21
- tabela publicada x jogos — Segunda fase / -: Potiguar tabela [7, 5, 0, 2, 13, 7] jogos [32, 15, 8, 9, 50, 31] — a tabela conta 7 jogos e as fontes trazem 32
- tabela publicada x jogos — Segunda fase / -: América-RN tabela [7, 4, 3, 0, 12, 6] jogos [20, 11, 7, 2, 29, 17] — a tabela conta 7 jogos e as fontes trazem 20
- tabela publicada x jogos — Segunda fase / -: Baraúnas tabela [7, 4, 2, 1, 11, 4] jogos [28, 10, 9, 9, 32, 24] — a tabela conta 7 jogos e as fontes trazem 28
- tabela publicada x jogos — Segunda fase / -: ABC tabela [7, 4, 2, 1, 7, 4] jogos [14, 8, 3, 3, 23, 9] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: ASSU tabela [7, 2, 2, 3, 5, 8] jogos [28, 12, 3, 13, 28, 33] — a tabela conta 7 jogos e as fontes trazem 28
- tabela publicada x jogos — Segunda fase / -: Alecrim tabela [7, 2, 0, 5, 10, 10] jogos [28, 9, 6, 13, 30, 35] — a tabela conta 7 jogos e as fontes trazem 28
- tabela publicada x jogos — Segunda fase / -: Coríntians-RN tabela [7, 1, 1, 5, 8, 20] jogos [30, 10, 6, 14, 36, 51] — a tabela conta 7 jogos e as fontes trazem 30
- tabela publicada x jogos — Segunda fase / -: Santa Cruz-RN tabela [7, 1, 0, 6, 6, 13] jogos [28, 11, 5, 12, 30, 30] — a tabela conta 7 jogos e as fontes trazem 28
- mando invertido no ogol — RSSSF Palmeira do Potengi 2-1 Coríntians-RN, ogol Coríntians-RN 1-2 Palmeira do Potengi (2013-01-19); fica a RSSSF
- mando invertido no ogol — RSSSF Coríntians-RN 1-1 Palmeira do Potengi, ogol Palmeira do Potengi 1-1 Coríntians-RN (2013-02-17); fica a RSSSF
- placar diferente no ogol — Baraúnas x Coríntians-RN (2013-02-09): RSSSF 0-0, ogol 9-0; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Palmeira do Potengi 0-1 Santa Cruz-RN: RSSSF 2013-02-06, ogol 2013-01-30; fica a da RSSSF

### 2014

- tabela publicada x jogos — Segunda fase / -: Globo FC tabela [7, 4, 1, 2, 15, 8] jogos [15, 6, 7, 2, 25, 13] — a tabela conta 7 jogos e as fontes trazem 15
- tabela publicada x jogos — Segunda fase / -: Alecrim tabela [7, 3, 3, 1, 9, 6] jogos [13, 3, 8, 2, 15, 14] — a tabela conta 7 jogos e as fontes trazem 13
- tabela publicada x jogos — Segunda fase / -: Baraúnas tabela [7, 2, 4, 1, 9, 8] jogos [15, 5, 9, 1, 17, 13] — a tabela conta 7 jogos e as fontes trazem 15
- tabela publicada x jogos — Segunda fase / -: ABC tabela [7, 2, 3, 2, 9, 9] jogos [13, 4, 6, 3, 17, 14] — a tabela conta 7 jogos e as fontes trazem 13
- tabela publicada x jogos — Segunda fase / -: Coríntians-RN tabela [7, 2, 2, 3, 11, 13] jogos [13, 4, 5, 4, 17, 22] — a tabela conta 7 jogos e as fontes trazem 13
- tabela publicada x jogos — Segunda fase / -: Santa Cruz-RN tabela [7, 0, 4, 3, 6, 12] jogos [13, 3, 5, 5, 17, 16] — a tabela conta 7 jogos e as fontes trazem 13
- tabela publicada x jogos — Segunda fase / -: América-RN tabela [7, 6, 1, 0, 16, 8] jogos [16, 11, 3, 2, 33, 22] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Segunda fase / -: ABC tabela [7, 4, 0, 3, 12, 7] jogos [20, 8, 6, 6, 29, 21] — a tabela conta 7 jogos e as fontes trazem 20
- tabela publicada x jogos — Segunda fase / -: Potiguar tabela [7, 3, 3, 1, 11, 10] jogos [14, 4, 5, 5, 17, 21] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Alecrim tabela [7, 3, 1, 3, 9, 8] jogos [20, 6, 9, 5, 24, 22] — a tabela conta 7 jogos e as fontes trazem 20
- tabela publicada x jogos — Segunda fase / -: Globo FC tabela [7, 3, 1, 3, 6, 6] jogos [24, 9, 9, 6, 32, 21] — a tabela conta 7 jogos e as fontes trazem 24
- tabela publicada x jogos — Segunda fase / -: Santa Cruz-RN tabela [7, 2, 1, 4, 6, 10] jogos [20, 5, 6, 9, 23, 26] — a tabela conta 7 jogos e as fontes trazem 20
- tabela publicada x jogos — Segunda fase / -: Coríntians-RN tabela [7, 2, 0, 5, 12, 17] jogos [20, 6, 5, 9, 29, 39] — a tabela conta 7 jogos e as fontes trazem 20
- tabela publicada x jogos — Segunda fase / -: Baraúnas tabela [7, 1, 1, 5, 9, 15] jogos [22, 6, 10, 6, 26, 28] — a tabela conta 7 jogos e as fontes trazem 22
- placar diferente no ogol — ABC x Coríntians-RN (2014-03-26): RSSSF 4-1, ogol 3-0; fica o da RSSSF
- rebaixados pelo nome escrito no texto da página: ASSU

### 2015

- jogos do ogol: a página da RSSSF tem 30 dos 77 jogos

### 2016

- jogos do ogol: a página da RSSSF tem 29 dos 60 jogos

### 2017

- tabela publicada x jogos — Primeira fase / -: Globo FC tabela [2, 1, 1, 0, 3, 1] jogos [18, 7, 6, 5, 21, 14] — a tabela conta 2 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: ABC tabela [2, 0, 1, 1, 1, 3] jogos [20, 14, 4, 2, 40, 16] — a tabela conta 2 jogos e as fontes trazem 20
- tabela publicada x jogos — Segunda fase / -: ABC tabela [7, 6, 0, 1, 16, 7] jogos [9, 8, 0, 1, 22, 8] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — Segunda fase / -: Potiguar tabela [7, 4, 2, 1, 12, 8] jogos [9, 4, 2, 3, 13, 14] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — Segunda fase / -: ABC tabela [2, 2, 0, 0, 6, 1] jogos [20, 14, 4, 2, 40, 16] — a tabela conta 2 jogos e as fontes trazem 20
- tabela publicada x jogos — Segunda fase / -: Potiguar tabela [2, 0, 0, 2, 1, 6] jogos [16, 6, 3, 7, 21, 27] — a tabela conta 2 jogos e as fontes trazem 16

### 2018

- jogos do ogol: a página da RSSSF tem 46 dos 56 jogos

### 2019

- jogos do ogol: a página da RSSSF é a cópia de um site, com os nomes quebrados em duas linhas e as datas na linha do dia da semana (60 jogos no ogol)

### 2020

- jogos do ogol: a página da RSSSF tem 41 dos 58 jogos
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, ABC
- "O pior time no somatório geral é rebaixad" na página, mas Palmeira do Potengi joga a edição seguinte: não marcado

### 2021

- jogos do ogol: a página da RSSSF tem 49 dos 60 jogos

### 2022

- jogos do ogol: a página da RSSSF tem 8 dos 64 jogos

### 2023

- jogos do ogol: a página da RSSSF tem 28 dos 48 jogos

### 2024

- 6 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- Segunda fase: Baraúnas -6 ponto(s) (tabela da página: 2 pontos com 2 V e 2 E; punição ou bônus)
- vice pela Wikipédia: Santa Cruz de Natal (RSSSF, Futebol Nacional e Wikipédia (Santa Cruz de Natal); o 2º da tabela é o Potiguar)

### 2025

- jogos do ogol: a RSSSF Brasil não tem a página

### 2026

- rebaixados pelo nome escrito no texto da página: Globo FC

## Identidade dos clubes

- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.
- Nos anos sem jogos no ogol, o clube é casado pelo nome com o das outras temporadas (importar.NOME_CODIGO e NOME_ANO).
- Clube que o ogol não tem entra pela RSSSF, com código "rs-rn1-<nome>". Nunca com o nome exato de outro clube.

## O que não deu para coletar

- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).
- **Autores dos gols:** só entram quando a soma bate com o placar.
- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;
  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.
