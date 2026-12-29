# Campeonato Alagoano (1ª divisão) — coleta de dados

Gerado por `python coleta/bra-al-1/importar.py`. Pacote em `data/coleta/bra-al-1/pacote/`. Mesmo código do
Pernambucano (`docs/coleta/bra-pe-1.md`), com as fontes de Alagoas.

**Temporadas:** 1918 a 2026, 105 edições (escopo aprovado pelo Guilherme em 27/11/2026; a conta da FAF): 1918-1926 são
os campeonatos da Liga, reconhecidos pela CBF em 2026. Ficam de fora 1931, 1932 e 1934 (suspensos), 1943 (não terminou)
e o Torneio Centenário de 1922. Título dividido: 1953 (ASA e Ferroviário). Edições sem página da RSSSF e sem jogos no
ogol entram só com campeão e vice.

**Fontes:** RSSSF Brasil (`tablesae/al{ano}.htm`: jogos, fases, datas, autores e tabelas); ogol (calendário de cada
edição, jogos a partir de 1995, e o código de cada clube); Wikipédia em português (artigo "Campeonato Alagoano de
Futebol Masculino": campeão e vice de cada ano, segunda fonte); lista de campeões da FAF.

**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,
fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória
sem gols (decisão D-15). Autores dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db`
ou nos outros pacotes usa o mesmo nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).

| Ano | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|---|
| 1918 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1919 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1920 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1921 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1922 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1923 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1924 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1925 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1926 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1927 | RSSSF | 7 | 21 (0) | 85 | 2 | 0 / 1 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1928 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1929 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1930 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1933 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1935 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1936 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1937 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1938 | RSSSF | 6 | 31 (0) | 128 | 7 | 0 / 3 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1939 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1940 | RSSSF | 6 | 26 (0) | 132 | 0 | 0 / 2 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1941 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1942 | RSSSF | 4 | 18 (0) | 94 | 0 | 1 / 0 | CSA | RSSSF (classificação geral publicada) |
| 1944 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1945 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1946 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1947 | RSSSF | 6 | 31 (0) | 172 | 2 | 3 / 0 | Alexandria | RSSSF (classificação geral publicada) |
| 1948 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1949 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1950 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1951 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1952 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1953 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1954 | RSSSF | 2 | 2 (0) | 9 | 0 | 0 / 0 | Ferroviário-AL | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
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
| 1972 | RSSSF | 8 | 76 (0) | 248 | 0 | 4 / 0 | CRB | RSSSF (classificação geral publicada) |
| 1973 | RSSSF | 9 | 86 (0) | 213 | 0 | 1 / 1 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1974 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1975 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1976 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1977 | RSSSF | 8 | 103 (0) | 232 | 0 | 8 / 1 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1978 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1979 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1980 | RSSSF | 8 | 114 (0) | 282 | 1 | 7 / 0 | CSA | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1981 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1982 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1983 | RSSSF | 9 | 127 (0) | 331 | 0 | 3 / 4 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1984 | RSSSF | 8 | 33 (0) | 66 | 0 | 1 / 1 | CSA | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1985 | RSSSF | 8 | 15 (0) | 27 | 0 | 0 / 0 | CSA | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1986 | RSSSF | 8 | 74 (0) | 153 | 0 | 4 / 4 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1987 | RSSSF | 10 | 148 (0) | 317 | 0 | 3 / 3 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1988 | RSSSF | 10 | 206 (0) | 433 | 0 | 0 / 5 | CSA | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1989 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1990 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1991 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1992 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1993 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1994 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1995 | RSSSF + ogol | 10 | 202 (202) | 543 | 0 | 5 / 0 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1996 | RSSSF + ogol | 12 | 146 (146) | 376 | 0 | 5 / 5 | CSA | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1997 | RSSSF + ogol | 10 | 118 (117) | 340 | 0 | 2 / 8 | CSA | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1998 | RSSSF + ogol | 12 | 146 (146) | 467 | 0 | 3 / 0 | CSA | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1999 | RSSSF + ogol | 12 | 140 (139) | 344 | 0 | 1 / 1 | CSA | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2000 | RSSSF + ogol | 9 | 87 (87) | 221 | 0 | 2 / 0 | ASA | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2001 | RSSSF + ogol | 8 | 72 (71) | 173 | 0 | 1 / 1 | ASA | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2002 | RSSSF + ogol | 8 | 99 (95) | 267 | 0 | 1 / 2 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2003 | RSSSF + ogol | 8 | 62 (62) | 177 | 177 | 1 / 1 | ASA | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2004 | RSSSF + ogol | 8 | 74 (72) | 221 | 24 | 1 / 2 | Corinthians-AL | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2005 | RSSSF + ogol | 9 | 128 (128) | 388 | 272 | 0 / 0 | ASA | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2006 | RSSSF + ogol | 10 | 162 (162) | 444 | 403 | 0 / 1 | Coruripe | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2007 | RSSSF + ogol | 10 | 120 (120) | 342 | 336 | 2 / 1 | Coruripe | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2008 | RSSSF + ogol | 9 | 85 (79) | 272 | 250 | 2 / 4 | CSA | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2009 | RSSSF + ogol | 10 | 102 (102) | 295 | 224 | 5 / 0 | ASA | RSSSF (classificação geral publicada) |
| 2010 | RSSSF + ogol | 10 | 98 (98) | 303 | 0 | 2 / 0 | Murici | RSSSF (classificação geral publicada) |
| 2011 | RSSSF + ogol | 10 | 98 (98) | 300 | 26 | 2 / 0 | ASA | RSSSF (classificação geral publicada) |
| 2012 | RSSSF + ogol | 10 | 104 (104) | 313 | 3 | 2 / 2 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2013 | RSSSF + ogol | 10 | 104 (92) | 292 | 292 | 2 / 2 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2014 | RSSSF + ogol | 10 | 90 (90) | 230 | 73 | 1 / 0 | Coruripe | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2015 | RSSSF + ogol | 9 | 73 (73) | 172 | 152 | 1 / 2 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2016 | RSSSF + ogol | 10 | 83 (83) | 206 | 201 | 3 / 1 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2017 | RSSSF + ogol | 10 | 85 (85) | 199 | 199 | 8 / 0 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2018 | RSSSF + ogol | 9 | 42 (42) | 101 | 46 | 1 / 0 | CSA | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2019 | RSSSF + ogol | 8 | 36 (36) | 99 | 89 | 5 / 0 | CSA | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2020 | RSSSF + ogol | 8 | 34 (34) | 69 | 0 | 1 / 1 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2021 | RSSSF + ogol | 9 | 47 (46) | 104 | 0 | 0 / 1 | CSA | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2022 | RSSSF + ogol | 8 | 38 (38) | 93 | 0 | 1 / 0 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2023 | RSSSF + ogol | 8 | 36 (36) | 89 | 0 | 0 / 0 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2024 | RSSSF + ogol | 8 | 36 (36) | 74 | 69 | 1 / 0 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2025 | RSSSF + ogol | 8 | 36 (36) | 62 | 0 | 0 / 1 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2026 | RSSSF + ogol | 8 | 34 (34) | 70 | 70 | 4 / 0 | CRB | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |

## Conferência e correções, ano a ano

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

### 1924

- sem ocorrências

### 1925

- sem ocorrências

### 1926

- sem ocorrências

### 1927

- tabela publicada x jogos — Fase única / -: CRB tabela [6, 6, 0, 0, 20, 1] jogos [6, 5, 0, 1, 20, 1] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Uruguai tabela [6, 0, 2, 4, 5, 14] jogos [6, 1, 2, 3, 5, 14] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Barroso
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CRB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Flamengo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Tiradentes
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Uruguai
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vera Cruz
- Barroso — clube que o ogol não tem; entra só pela RSSSF
- CRB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CRB)
- CSA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSA)
- Flamengo — clube que o ogol não tem; entra só pela RSSSF
- Tiradentes — clube que o ogol não tem; entra só pela RSSSF
- Uruguai — clube que o ogol não tem; entra só pela RSSSF
- Vera Cruz — clube que o ogol não tem; entra só pela RSSSF
- campeão pela lista oficial, CRB; o 1º pela soma dos jogos da última fase é CSA (desempate, jogo extra ou pontos tirados fora de campo)

### 1928

- sem ocorrências

### 1929

- sem ocorrências

### 1930

- sem ocorrências

### 1933

- sem ocorrências

### 1935

- sem ocorrências

### 1936

- sem ocorrências

### 1937

- sem ocorrências

### 1938

- tabela publicada x jogos — Primeira fase / -: CRB tabela [5, 4, 0, 1, 19, 3] jogos [5, 5, 0, 0, 19, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Desempate / -: CRB tabela [7, 5, 1, 1, 18, 7] jogos [5, 4, 0, 1, 14, 4] — a tabela conta 7 jogos e as fontes trazem 5
- tabela publicada x jogos — Desempate / -: CSA tabela [7, 4, 1, 2, 18, 14] jogos [5, 4, 0, 1, 15, 10] — a tabela conta 7 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase final / -: CRB tabela [12, 9, 1, 2, 37, 10] jogos [12, 10, 1, 1, 37, 10] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Barroso
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CRB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Nordeste
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Cruz
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco da Gama
- Barroso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Barroso)
- CRB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CRB)
- CSA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSA)
- Nordeste — clube que o ogol não tem; entra só pela RSSSF
- Santa Cruz — clube que o ogol não tem; entra só pela RSSSF
- Vasco da Gama — clube que o ogol não tem; entra só pela RSSSF
- campeão pela lista oficial, CRB; o 1º pela soma dos jogos da última fase é ? (desempate, jogo extra ou pontos tirados fora de campo)
- Primeira fase: CRB com 10 pontos na tabela (+2), mas a linha não fecha com os jogos lidos: sem ajuste
- Fase final: CRB com 21 pontos na classificação geral (+2), mas a linha não fecha com os jogos lidos: sem ajuste

### 1939

- sem ocorrências

### 1940

- tabela publicada x jogos — 1º Turno / -: Barroso tabela [5, 2, 0, 3, 7, 12] jogos [5, 2, 0, 3, 5, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / -: Santa Cruz-AL tabela [5, 0, 2, 3, 8, 20] jogos [5, 0, 2, 3, 8, 18] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Nordeste tabela [5, 1, 3, 1, 13, 15] jogos [5, 1, 3, 1, 11, 15] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Barroso tabela [3, 0, 0, 3, 0, 7] jogos [3, 0, 0, 3, 0, 5] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Barroso
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CRB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Nordeste
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Cruz
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Vasco da Gama
- Barroso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Barroso)
- CRB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CRB)
- CSA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSA)
- Nordeste — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Nordeste)
- Santa Cruz — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santa Cruz-AL)
- Vasco da Gama — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Vasco da Gama-AL)
- campeão pela lista oficial, CRB; o 1º pela soma dos jogos da última fase é ? (desempate, jogo extra ou pontos tirados fora de campo)

### 1941

- sem ocorrências

### 1942

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Barroso
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CRB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Santa Cruz
- Barroso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Barroso)
- CRB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CRB)
- CSA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSA)
- Santa Cruz — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Santa Cruz-AL)
- campeão pela lista oficial, CSA; o 1º pela soma dos jogos da última fase é ? (desempate, jogo extra ou pontos tirados fora de campo)

### 1944

- sem ocorrências

### 1945

- sem ocorrências

### 1946

- sem ocorrências

### 1947

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Alexandria
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Barroso
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CRB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Comércio
- Alexandria — clube que o ogol não tem; entra só pela RSSSF
- Barroso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Barroso)
- CRB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CRB)
- CSA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSA)
- Comércio — clube que o ogol não tem; entra só pela RSSSF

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

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): 29 de Setembro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- 29 de Setembro — clube que o ogol não tem; entra só pela RSSSF
- Ferroviário — clube que o ogol não tem; entra só pela RSSSF
- campeão pela lista oficial, Ferroviário-AL; o 1º pela soma dos jogos da última fase é ? (desempate, jogo extra ou pontos tirados fora de campo)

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

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): ASA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CRB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dínamo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guarani
- ASA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (ASA)
- CRB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CRB)
- CSA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSA)
- CSE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSE)
- Dínamo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dínamo EC-AL)
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-AL)
- Guarani — clube que o ogol não tem; entra só pela RSSSF
- campeão pela lista oficial, CRB; o 1º pela soma dos jogos da última fase é ? (desempate, jogo extra ou pontos tirados fora de campo)

### 1973

- tabela publicada x jogos — 3º Turno / -: CSA tabela [6, 3, 3, 0, 12, 6] jogos [7, 4, 3, 0, 13, 6] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — 3º Turno / -: CRB tabela [6, 3, 3, 0, 10, 4] jogos [7, 3, 3, 1, 10, 5] — a tabela conta 6 jogos e as fontes trazem 7
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): ASA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CRB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Dínamo
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guarani
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Penedense
- ASA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (ASA)
- CRB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CRB)
- CSA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSA)
- CSE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSE)
- Dínamo — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Dínamo EC-AL)
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-AL)
- Guarani — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Guarani-AL)
- Penedense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Penedense)

### 1974

- sem ocorrências

### 1975

- sem ocorrências

### 1976

- sem ocorrências

### 1977

- tabela publicada x jogos — 3º Turno - Segunda fase / -: São Domingos tabela [3, 1, 1, 1, 3, 3] jogos [3, 0, 3, 0, 3, 3] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CRB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Canavieiro
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Guarany
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Penedense
- CRB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CRB)
- CSA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSA)
- CSE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSE)
- Canavieiro — clube que o ogol não tem; entra só pela RSSSF
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-AL)
- Guarany — clube que o ogol não tem; entra só pela RSSSF
- Penedense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Penedense)
- 1º Turno / Grupo B: CRB com 5 pontos na tabela (-3), fora da ordem da tabela (erro da página?): sem ajuste

### 1978

- sem ocorrências

### 1979

- sem ocorrências

### 1980

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): ASA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CRB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Capelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Penedense
- ASA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (ASA)
- CRB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CRB)
- CSA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSA)
- CSE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSE)
- Capelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Capelense-AL)
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-AL)
- Penedense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Penedense)
- vencedor da final pelos jogos (CRB) diferente do campeão oficial (CSA); fica o oficial
- Fase final: CRB +2 ponto(s) (tabela da página: 10 pontos com 3 V e 2 E; punição ou bônus)
- Fase final: CSA +4 ponto(s) (tabela da página: 10 pontos com 1 V e 4 E; punição ou bônus)

### 1981

- sem ocorrências

### 1982

- sem ocorrências

### 1983

- tabela publicada x jogos — Fase final / -: CRB tabela [3, 3, 0, 0, 4, 0] jogos [9, 7, 2, 0, 17, 4] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: CSE tabela [3, 1, 1, 1, 3, 2] jogos [9, 1, 4, 4, 7, 12] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: ASA tabela [3, 0, 2, 1, 1, 3] jogos [9, 1, 4, 4, 7, 14] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: CSA tabela [3, 0, 1, 2, 0, 3] jogos [9, 2, 4, 3, 5, 6] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: CRB tabela [3, 2, 1, 0, 7, 2] jogos [9, 7, 2, 0, 17, 4] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: CSA tabela [3, 1, 1, 1, 1, 2] jogos [9, 2, 4, 3, 5, 6] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: ASA tabela [3, 1, 1, 1, 3, 3] jogos [9, 1, 4, 4, 7, 14] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: CSE tabela [3, 0, 1, 2, 0, 4] jogos [9, 1, 4, 4, 7, 12] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: CRB tabela [3, 2, 1, 0, 6, 2] jogos [9, 7, 2, 0, 17, 4] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: CSA tabela [3, 1, 2, 0, 5, 1] jogos [9, 2, 4, 3, 5, 6] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: CSE tabela [3, 0, 2, 1, 4, 6] jogos [9, 1, 4, 4, 7, 12] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: ASA tabela [3, 0, 1, 2, 3, 9] jogos [9, 1, 4, 4, 7, 14] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: CRB tabela [34, 24, 8, 2, 71, 14] jogos [34, 25, 7, 2, 74, 15] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: CSA tabela [34, 15, 12, 7, 67, 22] jogos [34, 15, 11, 8, 67, 25] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: ASA tabela [33, 15, 11, 7, 58, 38] jogos [33, 15, 11, 7, 58, 37] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): ASA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CRB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Capelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Penedense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): São Sebastião
- ASA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (ASA)
- CRB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CRB)
- CSA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSA)
- CSE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSE)
- Capelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Capelense-AL)
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-AL)
- Penedense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Penedense)
- São Sebastião — clube que o ogol não tem; entra só pela RSSSF
- Fase final: CRB +1 ponto(s) (tabela da página: 6 pontos com 2 V e 1 E; a página fala em pontos de bônus)
- classificação geral da página: CRB +2 ponto(s) no total (58 pontos com 24 V e 8 E); nas fases, +1
- classificação geral da página: CSA +1 ponto(s) no total (43 pontos com 15 V e 12 E)

### 1984

- tabela publicada x jogos — Fase final / -: CRB tabela [3, 3, 0, 0, 4, 0] jogos [3, 1, 0, 2, 4, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: CSE tabela [3, 1, 1, 1, 3, 2] jogos [3, 0, 0, 3, 0, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: ASA tabela [3, 0, 2, 1, 1, 3] jogos [3, 2, 0, 1, 4, 2] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: CSA tabela [3, 0, 1, 2, 0, 3] jogos [3, 3, 0, 0, 5, 1] — há jogo do clube sem conferência no ogol
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): ASA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CRB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Capelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Penedense
- ASA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (ASA)
- CRB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CRB)
- CSA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSA)
- CSE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSE)
- Capelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Capelense-AL)
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-AL)
- Penedense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Penedense)
- Fase final: CRB +1 ponto(s) (tabela da página: 7 pontos com 3 V e 0 E; a página fala em pontos de bônus)
- Fase final: CSA com 0 pontos na tabela (-1), mas a linha não fecha com os jogos lidos: sem ajuste

### 1985

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): ASA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CRB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Capelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Penedense
- ASA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (ASA)
- CRB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CRB)
- CSA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSA)
- CSE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSE)
- Capelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Capelense-AL)
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-AL)
- Penedense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Penedense)
- campeão pela lista oficial, CSA; o 1º pela soma dos jogos da última fase é CRB (desempate, jogo extra ou pontos tirados fora de campo)

### 1986

- tabela publicada x jogos — Fase final / -: CSA tabela [3, 2, 1, 0, 6, 0] jogos [9, 4, 3, 2, 15, 8] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: CRB tabela [3, 1, 2, 0, 3, 0] jogos [9, 6, 3, 0, 14, 3] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: CSE tabela [3, 1, 0, 2, 2, 4] jogos [9, 2, 3, 4, 10, 13] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: CRB tabela [3, 3, 0, 0, 6, 1] jogos [9, 6, 3, 0, 14, 3] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: CSA tabela [3, 1, 1, 1, 5, 4] jogos [9, 4, 3, 2, 15, 8] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: ASA tabela [3, 1, 0, 2, 3, 6] jogos [6, 1, 0, 5, 4, 12] — a tabela conta 3 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: CSE tabela [3, 0, 1, 2, 2, 5] jogos [9, 2, 3, 4, 10, 13] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: CSA tabela [14, 10, 4, 0, 18, 2] jogos [23, 14, 7, 2, 33, 10] — a tabela conta 14 jogos e as fontes trazem 23
- tabela publicada x jogos — Fase final / -: CRB tabela [14, 9, 5, 0, 22, 2] jogos [23, 15, 8, 0, 36, 5] — a tabela conta 14 jogos e as fontes trazem 23
- tabela publicada x jogos — Fase final / -: CSE tabela [14, 8, 2, 4, 17, 15] jogos [23, 10, 5, 8, 27, 28] — a tabela conta 14 jogos e as fontes trazem 23
- tabela publicada x jogos — Fase final / -: ASA tabela [14, 4, 5, 5, 19, 19] jogos [20, 5, 5, 10, 23, 31] — a tabela conta 14 jogos e as fontes trazem 20
- tabela publicada x jogos — Fase final / -: CRB tabela [3, 2, 1, 0, 5, 2] jogos [9, 6, 3, 0, 14, 3] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: CSE tabela [3, 1, 2, 0, 6, 4] jogos [9, 2, 3, 4, 10, 13] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: CSA tabela [3, 1, 1, 1, 4, 4] jogos [9, 4, 3, 2, 15, 8] — a tabela conta 3 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase final / -: ASA tabela [3, 0, 0, 3, 1, 6] jogos [6, 1, 0, 5, 4, 12] — a tabela conta 3 jogos e as fontes trazem 6
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): ASA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CRB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Capelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Penedense
- ASA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (ASA)
- CRB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CRB)
- CSA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSA)
- CSE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSE)
- Capelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Capelense-AL)
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-AL)
- Penedense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Penedense)
- Fase final: CRB +1 ponto(s) (tabela da página: 6 pontos com 2 V e 1 E; a página fala em pontos de bônus)
- Fase final: CSA +1 ponto(s) (tabela da página: 4 pontos com 1 V e 1 E; a página fala em pontos de bônus)
- Fase final: CSA com 36 pontos na tabela (+1), fora da ordem da tabela (erro da página?): sem ajuste

### 1987

- tabela publicada x jogos — 1º Turno / -: CSE tabela [9, 4, 2, 3, 9, 10] jogos [8, 3, 2, 3, 9, 10] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — 1º Turno / -: Comercial-AL tabela [9, 2, 1, 6, 12, 13] jogos [8, 2, 1, 5, 12, 13] — a tabela conta 9 jogos e as fontes trazem 8
- tabela publicada x jogos — 2º Turno - Final / -: CRB tabela [18, 6, 9, 3, 20, 14] jogos [39, 20, 12, 7, 52, 28] — a tabela conta 18 jogos e as fontes trazem 39
- tabela publicada x jogos — 2º Turno - Final / -: CSA tabela [18, 6, 9, 3, 17, 14] jogos [34, 10, 15, 9, 24, 24] — a tabela conta 18 jogos e as fontes trazem 34
- tabela publicada x jogos — 2º Turno - Final / -: Penedense tabela [18, 6, 7, 5, 18, 18] jogos [33, 8, 8, 17, 29, 49] — a tabela conta 18 jogos e as fontes trazem 33
- tabela publicada x jogos — 2º Turno - Final / -: CSE tabela [18, 6, 7, 5, 16, 17] jogos [38, 14, 14, 10, 37, 30] — a tabela conta 18 jogos e as fontes trazem 38
- tabela publicada x jogos — 2º Turno - Final / -: Comercial-AL tabela [18, 7, 4, 7, 23, 21] jogos [32, 10, 8, 14, 38, 43] — a tabela conta 18 jogos e as fontes trazem 32
- tabela publicada x jogos — 2º Turno - Final / -: Capelense-AL tabela [18, 5, 8, 5, 20, 18] jogos [24, 5, 11, 8, 22, 27] — a tabela conta 18 jogos e as fontes trazem 24
- tabela publicada x jogos — 1º Turno / -: CRB tabela [10, 8, 0, 2, 15, 5] jogos [39, 20, 12, 7, 52, 28] — a tabela conta 10 jogos e as fontes trazem 39
- tabela publicada x jogos — 1º Turno / -: ASA tabela [10, 4, 3, 3, 16, 13] jogos [42, 22, 14, 6, 66, 34] — a tabela conta 10 jogos e as fontes trazem 42
- tabela publicada x jogos — 1º Turno / -: CSE tabela [10, 4, 3, 3, 9, 7] jogos [38, 14, 14, 10, 37, 30] — a tabela conta 10 jogos e as fontes trazem 38
- tabela publicada x jogos — 1º Turno / -: CSA tabela [10, 3, 3, 4, 6, 7] jogos [34, 10, 15, 9, 24, 24] — a tabela conta 10 jogos e as fontes trazem 34
- tabela publicada x jogos — 1º Turno / -: Comercial-AL tabela [9, 2, 3, 4, 7, 10] jogos [32, 10, 8, 14, 38, 43] — a tabela conta 9 jogos e as fontes trazem 32
- tabela publicada x jogos — 1º Turno / -: Penedense tabela [9, 2, 0, 7, 7, 18] jogos [33, 8, 8, 17, 29, 49] — a tabela conta 9 jogos e as fontes trazem 33
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): ASA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CRB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Capelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Penedense
- ASA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (ASA)
- CRB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CRB)
- CSA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSA)
- CSE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSE)
- Capelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Capelense-AL)
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-AL)
- Penedense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Penedense)
- campeão pela lista oficial, CRB; o 1º pela soma dos jogos da última fase é CSE (desempate, jogo extra ou pontos tirados fora de campo)
- vice pela Wikipédia: CSE (Futebol Nacional (CSE¹) e Wikipédia (CSE); o 2º da tabela é o ASA)

### 1988

- tabela publicada x jogos — 2º Turno / -: Comercial-AL tabela [18, 11, 4, 3, 20, 14] jogos [17, 11, 3, 3, 20, 14] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — 2º Turno / -: CSE tabela [18, 9, 7, 2, 24, 8] jogos [16, 9, 5, 2, 24, 8] — a tabela conta 18 jogos e as fontes trazem 16
- tabela publicada x jogos — 2º Turno / -: São Domingos tabela [18, 7, 6, 5, 14, 11] jogos [17, 7, 5, 5, 14, 11] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — 2º Turno / -: Penedense tabela [18, 5, 6, 7, 15, 16] jogos [17, 5, 5, 7, 15, 16] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — 2º Turno / -: CSA tabela [18, 5, 3, 10, 14, 19] jogos [17, 5, 2, 10, 14, 19] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase final / -: ASA tabela [6, 2, 3, 1, 4, 3] jogos [12, 2, 8, 2, 13, 13] — a tabela conta 6 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase final / -: São Domingos tabela [6, 1, 5, 0, 6, 5] jogos [16, 5, 6, 5, 18, 16] — a tabela conta 6 jogos e as fontes trazem 16
- tabela publicada x jogos — Fase final / -: CSE tabela [6, 1, 5, 0, 5, 4] jogos [16, 3, 7, 6, 18, 23] — a tabela conta 6 jogos e as fontes trazem 16
- tabela publicada x jogos — 2º Turno / -: CSA tabela [18, 9, 6, 3, 19, 14] jogos [45, 21, 10, 14, 51, 43] — a tabela conta 18 jogos e as fontes trazem 45
- tabela publicada x jogos — 2º Turno / -: São Domingos tabela [18, 9, 5, 4, 24, 15] jogos [51, 21, 16, 14, 56, 42] — a tabela conta 18 jogos e as fontes trazem 51
- tabela publicada x jogos — 2º Turno / -: CRB tabela [18, 8, 6, 4, 23, 10] jogos [39, 17, 9, 13, 43, 31] — a tabela conta 18 jogos e as fontes trazem 39
- tabela publicada x jogos — 2º Turno / -: CSE tabela [18, 8, 6, 4, 21, 20] jogos [49, 20, 17, 12, 63, 51] — a tabela conta 18 jogos e as fontes trazem 49
- tabela publicada x jogos — 2º Turno / -: ASA tabela [18, 7, 8, 3, 20, 11] jogos [47, 21, 19, 7, 60, 33] — a tabela conta 18 jogos e as fontes trazem 47
- tabela publicada x jogos — 2º Turno / -: Capelense-AL tabela [18, 7, 6, 5, 16, 13] jogos [35, 14, 9, 12, 38, 27] — a tabela conta 18 jogos e as fontes trazem 35
- tabela publicada x jogos — 2º Turno / -: Penedense tabela [17, 6, 3, 8, 20, 19] jogos [33, 11, 7, 15, 35, 35] — a tabela conta 17 jogos e as fontes trazem 33
- tabela publicada x jogos — 2º Turno / -: Comercial-AL tabela [18, 4, 7, 7, 16, 18] jogos [41, 15, 13, 13, 39, 38] — a tabela conta 18 jogos e as fontes trazem 41
- tabela publicada x jogos — 2º Turno / -: Ferroviário-AL tabela [17, 4, 6, 7, 20, 22] jogos [34, 7, 12, 15, 37, 52] — a tabela conta 17 jogos e as fontes trazem 34
- tabela publicada x jogos — 2º Turno / -: Cruzeiro-AL tabela [18, 0, 1, 17, 8, 45] jogos [36, 0, 4, 32, 11, 81] — a tabela conta 18 jogos e as fontes trazem 36
- tabela publicada x jogos — Fase final / -: CSA tabela [4, 3, 0, 1, 5, 3] jogos [10, 7, 2, 1, 18, 10] — a tabela conta 4 jogos e as fontes trazem 10
- tabela publicada x jogos — Fase final / -: CSE tabela [4, 2, 0, 2, 5, 5] jogos [16, 3, 7, 6, 18, 23] — a tabela conta 4 jogos e as fontes trazem 16
- tabela publicada x jogos — Fase final / -: São Domingos tabela [4, 1, 0, 3, 5, 5] jogos [16, 5, 6, 5, 18, 16] — a tabela conta 4 jogos e as fontes trazem 16
- tabela publicada x jogos — Fase final / -: CSA tabela [12, 6, 4, 2, 0, 13] jogos [45, 21, 10, 14, 51, 43] — a tabela conta 12 jogos e as fontes trazem 45
- tabela publicada x jogos — Fase final / -: São Domingos tabela [6, 3, 1, 2, 7, 6] jogos [51, 21, 16, 14, 56, 42] — a tabela conta 6 jogos e as fontes trazem 51
- tabela publicada x jogos — Fase final / -: ASA tabela [6, 0, 5, 1, 9, 10] jogos [47, 21, 19, 7, 60, 33] — a tabela conta 6 jogos e as fontes trazem 47
- tabela publicada x jogos — Fase final / -: CSE tabela [6, 0, 2, 4, 8, 14] jogos [49, 20, 17, 12, 63, 51] — a tabela conta 6 jogos e as fontes trazem 49
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): ASA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CRB
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSA
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): CSE
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Capelense
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Ferroviário
- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Penedense
- ASA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (ASA)
- CRB — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CRB)
- CSA — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSA)
- CSE — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (CSE)
- Capelense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Capelense-AL)
- Ferroviário — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Ferroviário-AL)
- Penedense — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Penedense)
- Fase final: CSA com 7 pontos na classificação geral (-9), mas a linha não fecha com os jogos lidos: sem ajuste
- Fase final: ASA +2 ponto(s) (tabela da página: 7 pontos com 0 V e 5 E; a página fala em pontos de bônus)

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

- placar diferente no ogol — CSA x CRB (1995-08-15): RSSSF 2-2, ogol 1-1; fica o da RSSSF
- Fase final / Grupo A: CRB +5 ponto(s) (tabela da página: 20 pontos com 5 V e 0 E; punição ou bônus)
- Fase final / Grupo B: CSA +2 ponto(s) (tabela da página: 16 pontos com 4 V e 2 E; punição ou bônus)

### 1996

- tabela publicada x jogos — 2º Turno / -: CRB tabela [6, 5, 1, 0, 13, 4] jogos [8, 5, 2, 1, 15, 7] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — 2º Turno / -: ASA tabela [6, 5, 1, 0, 14, 2] jogos [8, 6, 2, 0, 17, 4] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — 2º Turno - Segunda fase / Grupo A: CSE tabela [5, 1, 2, 2, 4, 9] jogos [5, 1, 2, 2, 5, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / -: CRB tabela [22, 16, 5, 1, 48, 13] jogos [34, 22, 7, 5, 59, 22] — a tabela conta 22 jogos e as fontes trazem 34
- tabela publicada x jogos — 2º Turno / -: CSA tabela [22, 14, 5, 3, 55, 25] jogos [30, 19, 5, 6, 69, 30] — a tabela conta 22 jogos e as fontes trazem 30
- tabela publicada x jogos — 2º Turno / -: Miguelense tabela [22, 13, 2, 7, 33, 19] jogos [22, 13, 2, 7, 33, 20] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / -: Comercial-AL tabela [22, 8, 8, 6, 32, 37] jogos [22, 8, 8, 6, 32, 27] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / -: ASA tabela [22, 7, 8, 7, 33, 30] jogos [26, 8, 10, 8, 36, 33] — a tabela conta 22 jogos e as fontes trazem 26
- tabela publicada x jogos — 2º Turno / -: Batalhense tabela [22, 6, 8, 8, 26, 29] jogos [22, 6, 8, 8, 22, 26] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — 2º Turno / -: Cruzeiro-AL tabela [22, 5, 10, 7, 25, 32] jogos [24, 5, 10, 9, 26, 43] — a tabela conta 22 jogos e as fontes trazem 24
- tabela publicada x jogos — 2º Turno / -: Sporting FC tabela [22, 6, 5, 11, 20, 38] jogos [24, 6, 5, 13, 20, 42] — a tabela conta 22 jogos e as fontes trazem 24
- tabela publicada x jogos — 2º Turno / -: CSE tabela [22, 2, 6, 14, 16, 45] jogos [22, 2, 6, 14, 17, 46] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: CSA tabela [30, 19, 5, 6, 69, 25] jogos [30, 19, 5, 6, 69, 30] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: CRB tabela [34, 22, 7, 5, 60, 22] jogos [34, 22, 7, 5, 59, 22] — placar diverge entre RSSSF e ogol em CRB x Sporting FC (3-0 x 0-3) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Miguelense tabela [22, 13, 2, 7, 31, 18] jogos [22, 13, 2, 7, 33, 20] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: ASA tabela [26, 9, 9, 8, 34, 30] jogos [26, 8, 10, 8, 36, 33] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Comercial-AL tabela [22, 8, 7, 7, 31, 27] jogos [22, 8, 8, 6, 32, 27] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Zumbi tabela [22, 6, 9, 7, 25, 23] jogos [22, 5, 9, 8, 24, 24] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Capela tabela [22, 6, 9, 7, 18, 23] jogos [22, 7, 8, 7, 19, 23] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Batalhense tabela [22, 6, 8, 8, 23, 27] jogos [22, 6, 8, 8, 22, 26] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Sporting FC tabela [24, 5, 6, 13, 20, 43] jogos [24, 6, 5, 13, 20, 42] — placar diverge entre RSSSF e ogol em CRB x Sporting FC (3-0 x 0-3) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Bom Jesus-AL tabela [22, 2, 8, 12, 19, 41] jogos [22, 2, 8, 12, 19, 40] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de CRB x ASA na 2. Turno - First Phase sempre na mesma ordem) — ogol ASA 2-1 CRB (1996-06-16)
- mando invertido no ogol — RSSSF CRB 1-0 CSA, ogol CSA 0-1 CRB (1996-07-17); fica a RSSSF
- mando invertido no ogol — RSSSF CRB 1-0 ASA, ogol ASA 0-1 CRB (1996-07-24); fica a RSSSF
- mando invertido no ogol — RSSSF CRB 0-2 CSA, ogol CSA 2-0 CRB (1996-07-28); fica a RSSSF
- placar diferente no ogol — CRB x Sporting FC (1996-04-07): RSSSF 3-0, ogol 0-3; fica o da RSSSF

### 1997

- tabela publicada x jogos — 2º Turno / Grupo A: CSA tabela [4, 2, 2, 0, 14, 5] jogos [7, 4, 2, 1, 21, 10] — a tabela conta 4 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno / Grupo A: Comercial-AL tabela [4, 2, 1, 1, 8, 2] jogos [7, 4, 2, 1, 14, 4] — a tabela conta 4 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno / Grupo A: Zumbi tabela [4, 1, 1, 2, 10, 14] jogos [7, 1, 3, 3, 17, 22] — a tabela conta 4 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno / Grupo A: Dínamo EC-AL tabela [4, 1, 1, 2, 2, 12] jogos [7, 1, 1, 5, 3, 21] — a tabela conta 4 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno / Grupo A: Miguelense tabela [4, 0, 3, 1, 5, 6] jogos [8, 2, 4, 2, 15, 13] — a tabela conta 4 jogos e as fontes trazem 8
- tabela publicada x jogos — 2º Turno / Grupo B: ASA tabela [4, 3, 1, 0, 8, 4] jogos [5, 4, 1, 0, 13, 6] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / Grupo B: CRB tabela [4, 2, 0, 2, 9, 7] jogos [5, 3, 0, 2, 10, 7] — a tabela conta 4 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / Grupo B: Capela tabela [4, 2, 0, 2, 5, 5] jogos [6, 1, 0, 5, 4, 9] — a tabela conta 4 jogos e as fontes trazem 6
- tabela publicada x jogos — 2º Turno / Grupo B: São Domingos tabela [4, 1, 1, 2, 3, 10] jogos [6, 2, 1, 3, 6, 11] — a tabela conta 4 jogos e as fontes trazem 6
- tabela publicada x jogos — 1º Turno / -: Comercial-AL tabela [5, 4, 0, 1, 9, 7] jogos [21, 10, 6, 5, 34, 23] — a tabela conta 5 jogos e as fontes trazem 21
- tabela publicada x jogos — 1º Turno / -: CSA tabela [5, 3, 1, 1, 13, 6] jogos [38, 22, 7, 9, 78, 48] — a tabela conta 5 jogos e as fontes trazem 38
- tabela publicada x jogos — 1º Turno / -: Miguelense tabela [5, 2, 2, 1, 6, 5] jogos [22, 8, 7, 7, 36, 31] — a tabela conta 5 jogos e as fontes trazem 22
- tabela publicada x jogos — 1º Turno / -: Zumbi tabela [5, 1, 3, 1, 6, 7] jogos [17, 3, 9, 5, 26, 33] — a tabela conta 5 jogos e as fontes trazem 17
- tabela publicada x jogos — 1º Turno / -: Dínamo EC-AL tabela [5, 1, 0, 4, 5, 14] jogos [17, 4, 2, 11, 11, 40] — a tabela conta 5 jogos e as fontes trazem 17
- tabela publicada x jogos — 1º Turno / -: CRB tabela [5, 3, 1, 1, 8, 6] jogos [41, 20, 10, 11, 62, 44] — a tabela conta 5 jogos e as fontes trazem 41
- tabela publicada x jogos — 1º Turno / -: ASA tabela [5, 2, 3, 0, 12, 4] jogos [26, 9, 12, 5, 40, 25] — a tabela conta 5 jogos e as fontes trazem 26
- tabela publicada x jogos — 1º Turno / -: Capela tabela [5, 1, 2, 2, 6, 8] jogos [17, 3, 4, 10, 15, 25] — a tabela conta 5 jogos e as fontes trazem 17
- tabela publicada x jogos — 1º Turno / -: São Domingos tabela [5, 0, 0, 5, 4, 13] jogos [18, 3, 1, 14, 12, 43] — a tabela conta 5 jogos e as fontes trazem 18
- tabela publicada x jogos — 2º Turno / -: Comercial-AL tabela [3, 2, 1, 0, 6, 2] jogos [21, 10, 6, 5, 34, 23] — a tabela conta 3 jogos e as fontes trazem 21
- tabela publicada x jogos — 2º Turno / -: Miguelense tabela [4, 2, 1, 1, 10, 7] jogos [22, 8, 7, 7, 36, 31] — a tabela conta 4 jogos e as fontes trazem 22
- tabela publicada x jogos — 2º Turno / -: CSA tabela [3, 2, 0, 1, 7, 5] jogos [38, 22, 7, 9, 78, 48] — a tabela conta 3 jogos e as fontes trazem 38
- tabela publicada x jogos — 2º Turno / -: Zumbi tabela [3, 0, 2, 1, 7, 8] jogos [17, 3, 9, 5, 26, 33] — a tabela conta 3 jogos e as fontes trazem 17
- tabela publicada x jogos — 2º Turno / -: Dínamo EC-AL tabela [3, 0, 0, 3, 1, 9] jogos [17, 4, 2, 11, 11, 40] — a tabela conta 3 jogos e as fontes trazem 17
- tabela publicada x jogos — 2º Turno / Grupo B: ASA tabela [3, 2, 1, 0, 8, 4] jogos [5, 4, 1, 0, 13, 6] — a tabela conta 3 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / Grupo B: CRB tabela [3, 2, 1, 0, 4, 2] jogos [5, 3, 0, 2, 10, 7] — a tabela conta 3 jogos e as fontes trazem 5
- tabela publicada x jogos — 2º Turno / Grupo B: São Domingos tabela [4, 1, 0, 3, 3, 9] jogos [6, 2, 1, 3, 6, 11] — a tabela conta 4 jogos e as fontes trazem 6
- tabela publicada x jogos — 2º Turno / Grupo B: Capela tabela [3, 0, 0, 3, 1, 4] jogos [6, 1, 0, 5, 4, 9] — a tabela conta 3 jogos e as fontes trazem 6
- placar diferente no ogol — CSA x Miguelense (1997-04-13): RSSSF 2-0, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — ASA x CRB (1997-04-13): RSSSF 1-1, ogol 2-0; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 1 jogos, com o Futebol Nacional dando a do ogol (ex.: CRB x CSA, ogol 1997-09-10); fica a do ogol
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Comercial-AL 0-0 ASA: RSSSF 1997-03-09, ogol 1997-03-26; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Comercial-AL 2-0 ASA: RSSSF 1997-06-01, ogol 1997-05-28; fica a da RSSSF
- adversário diferente no ogol — RSSSF CRB 1-0 CSA, ogol CRB 1-0 ASA (1997-05-28); fica a RSSSF
- jogo só no ogol, incluído em 2. Turno - Semifinals: ASA 1-2 CRB (1997-05-28)
- só na RSSSF (não achado no ogol): CSA 1-2 CRB (1997-06-02)

### 1998

- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de CSA x CRB na Championship Playoff sempre na mesma ordem) — ogol CRB 2-2 CSA (1998-06-21)
- placar diferente no ogol — São Domingos x ASA (1998-04-22): RSSSF 0-2, ogol 0-1; fica o da RSSSF
- só na RSSSF (não achado no ogol): Capela None-None Corinthians-AL (1998-06-14)

### 1999

- tabela publicada x jogos — Semifinal / -: Miguelense tabela [19, 11, 8, 0, 32, 14] jogos [28, 13, 11, 4, 42, 28] — a tabela conta 19 jogos e as fontes trazem 28
- tabela publicada x jogos — Semifinal / -: CSA tabela [19, 8, 8, 3, 29, 18] jogos [27, 12, 12, 3, 40, 21] — a tabela conta 19 jogos e as fontes trazem 27
- tabela publicada x jogos — Semifinal / -: CRB tabela [20, 8, 7, 5, 36, 25] jogos [25, 10, 9, 6, 40, 28] — a tabela conta 20 jogos e as fontes trazem 25
- tabela publicada x jogos — Semifinal / -: Murici tabela [20, 7, 10, 3, 14, 11] jogos [21, 7, 10, 4, 14, 12] — a tabela conta 20 jogos e as fontes trazem 21
- tabela publicada x jogos — Semifinal / -: Corinthians-AL tabela [19, 8, 6, 5, 26, 19] jogos [24, 9, 7, 8, 33, 28] — a tabela conta 19 jogos e as fontes trazem 24
- tabela publicada x jogos — Semifinal / -: Jaciobá tabela [20, 8, 2, 10, 24, 28] jogos [22, 8, 4, 10, 25, 29] — a tabela conta 20 jogos e as fontes trazem 22
- tabela publicada x jogos — Semifinal / -: ASA tabela [19, 7, 5, 7, 26, 24] jogos [21, 8, 6, 7, 31, 24] — a tabela conta 19 jogos e as fontes trazem 21
- tabela publicada x jogos — Semifinal / -: Comercial-AL tabela [20, 6, 6, 8, 24, 29] jogos [22, 7, 7, 8, 28, 30] — a tabela conta 20 jogos e as fontes trazem 22
- tabela publicada x jogos — Semifinal / -: Capela tabela [19, 6, 5, 8, 22, 22] jogos [22, 7, 6, 9, 28, 29] — a tabela conta 19 jogos e as fontes trazem 22
- tabela publicada x jogos — Semifinal / -: Zumbi tabela [19, 5, 5, 9, 27, 37] jogos [22, 6, 7, 9, 31, 40] — a tabela conta 19 jogos e as fontes trazem 22
- tabela publicada x jogos — Semifinal / -: Sporting FC tabela [20, 6, 1, 13, 17, 36] jogos [22, 6, 2, 14, 18, 42] — a tabela conta 20 jogos e as fontes trazem 22
- tabela publicada x jogos — Semifinal / -: CSE tabela [20, 3, 5, 12, 14, 28] jogos [22, 3, 5, 14, 14, 33] — a tabela conta 20 jogos e as fontes trazem 22
- placar diferente no ogol — CSE x Corinthians-AL (1999-02-28): RSSSF 1-1, ogol 0-1; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ASA 0-1 CSE: RSSSF 1999-05-30, ogol 1999-05-25; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Sporting FC 1-0 Jaciobá: RSSSF 1999-05-30, ogol 1999-05-25; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Corinthians-AL 1-2 Miguelense: RSSSF 1999-05-30, ogol 1999-05-25; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Murici 0-0 Capela: RSSSF 1999-05-30, ogol 1999-05-25; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CRB 3-3 Zumbi: RSSSF 1999-05-30, ogol 1999-05-25; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Comercial-AL 1-3 CSA: RSSSF 1999-05-30, ogol 1999-05-25; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Miguelense 2-0 CSE: RSSSF 1999-07-10, ogol 1999-07-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Capela 1-1 Comercial-AL: RSSSF 1999-07-10, ogol 1999-07-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Jaciobá 1-1 Corinthians-AL: RSSSF 1999-07-10, ogol 1999-07-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Sporting FC 1-1 Zumbi: RSSSF 1999-07-10, ogol 1999-07-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CSA 0-0 CRB: RSSSF 1999-07-10, ogol 1999-07-01; fica a da RSSSF
- só na RSSSF (não achado no ogol): ASA None-None Murici (1999-07-10)

### 2000

- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, ASA

### 2001

- tabela publicada x jogos — Primeira fase / -: Penedense tabela [14, 7, 4, 3, 14, 11] jogos [15, 7, 5, 3, 15, 12] — a tabela conta 14 jogos e as fontes trazem 15
- tabela publicada x jogos — Primeira fase / -: Corinthians-AL tabela [14, 5, 7, 2, 19, 16] jogos [15, 5, 8, 2, 20, 17] — a tabela conta 14 jogos e as fontes trazem 15
- placar diferente no ogol — Corinthians-AL x Penedense (2001-04-29): RSSSF 1-1, ogol 3-0; fica o da RSSSF
- placar diferente no ogol — Penedense x Corinthians-AL (2001-06-17): RSSSF 0-0, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — Corinthians-AL x ASA (2001-06-24): RSSSF 2-0, ogol 1-0; fica o da RSSSF
- placar diferente no ogol, num jogo a mais de 7 dias — Corinthians-AL x ASA (RSSSF 1-0, ogol 2-0, 2001-05-27); fica o da RSSSF
- placar diferente no ogol, num jogo a mais de 7 dias — Penedense x Corinthians-AL (RSSSF 1-1, ogol 0-0, 2001-05-27); fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Murici 2-0 Corinthians-AL: RSSSF 2001-04-22, ogol 2001-04-18; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ASA 2-1 Miguelense: RSSSF 2001-04-22, ogol 2001-04-18; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Penedense 0-0 CRB: RSSSF 2001-04-22, ogol 2001-04-18; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Capela 0-4 Murici: RSSSF 2001-04-29, ogol 2001-04-18; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CRB 0-1 ASA: RSSSF 2001-04-29, ogol 2001-04-18; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Capela 2-0 Penedense: RSSSF 2001-05-13, ogol 2001-05-09; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Murici 0-1 ASA: RSSSF 2001-05-13, ogol 2001-05-09; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Miguelense 2-1 CRB: RSSSF 2001-05-13, ogol 2001-05-09; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Miguelense 3-1 Penedense: RSSSF 2001-06-03, ogol 2001-05-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Capela 1-1 Corinthians-AL: RSSSF 2001-06-03, ogol 2001-05-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Murici 1-3 CRB: RSSSF 2001-06-03, ogol 2001-05-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Corinthians-AL 2-1 Murici: RSSSF 2001-06-10, ogol 2001-05-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Miguelense 1-1 ASA: RSSSF 2001-06-10, ogol 2001-05-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CRB 1-3 Penedense: RSSSF 2001-06-10, ogol 2001-05-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Murici 1-0 Capela: RSSSF 2001-06-17, ogol 2001-05-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ASA 1-0 CRB: RSSSF 2001-06-17, ogol 2001-05-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CSA 1-1 Miguelense: RSSSF 2001-06-17, ogol 2001-05-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Penedense 1-0 Murici: RSSSF 2001-06-24, ogol 2001-05-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Capela 2-1 Miguelense: RSSSF 2001-06-24, ogol 2001-05-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Corinthians-AL 1-0 ASA: RSSSF 2001-06-28, ogol 2001-05-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Penedense 1-1 Corinthians-AL: RSSSF 2001-07-01, ogol 2001-05-27; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Penedense 1-0 CSA: RSSSF 2001-07-08, ogol 2001-05-28; fica a da RSSSF
- jogo só no ogol, incluído em First Phase: Corinthians-AL 1-1 Penedense (2001-04-18)
- só na RSSSF (não achado no ogol): Corinthians-AL 3-0 Penedense (2001-07-12)

### 2002

- tabela publicada x jogos — Segunda fase / -: Bom Jesus-AL tabela [13, 5, 3, 5, 14, 21] jogos [14, 5, 3, 6, 15, 23] — a tabela conta 13 jogos e as fontes trazem 14
- tabela publicada x jogos — Segunda fase / -: Capela tabela [13, 5, 2, 6, 17, 19] jogos [14, 6, 2, 6, 19, 20] — a tabela conta 13 jogos e as fontes trazem 14
- tabela publicada x jogos — Fase final / -: CRB tabela [6, 5, 1, 0, 10, 4] jogos [6, 5, 1, 0, 11, 4] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- data diferente entre RSSSF e ogol (mais de 3 dias) em 1 jogos, com o Futebol Nacional dando a do ogol (ex.: Capela x Bom Jesus-AL, ogol 2002-06-05); fica a do ogol
- só na RSSSF (não achado no ogol): Capela 2-1 Bom Jesus-AL (2002-05-11)
- só na RSSSF (não achado no ogol): Murici None-None Penedense (2002-06-09)
- só na RSSSF (não achado no ogol): Bom Jesus-AL None-None Capela (2002-06-09)
- só na RSSSF (não achado no ogol): Corinthians-AL None-None Murici (2002-06-29)

### 2003

- tabela publicada x jogos — Fase final / -: ASA tabela [18, 9, 3, 6, 36, 23] jogos [18, 9, 3, 6, 37, 24] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CSE 1-0 Murici: RSSSF 2003-02-09, ogol 2003-02-14; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Corinthians-AL 2-0 ASA: RSSSF 2003-02-09, ogol 2003-02-14; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CSA 1-0 CRB: RSSSF 2003-02-09, ogol 2003-02-14; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Capela 0-0 Bom Jesus-AL: RSSSF 2003-02-09, ogol 2003-02-14; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CSE 1-5 ASA: RSSSF 2003-02-16, ogol 2003-02-12; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Murici 2-1 CSA: RSSSF 2003-02-16, ogol 2003-02-12; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Corinthians-AL 2-2 Bom Jesus-AL: RSSSF 2003-02-16, ogol 2003-02-12; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Capela 1-2 CRB: RSSSF 2003-02-16, ogol 2003-02-12; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CSE 1-1 Bom Jesus-AL: RSSSF 2003-02-23, ogol 2003-03-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CRB 4-2 Murici: RSSSF 2003-02-23, ogol 2003-03-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Capela 1-0 Corinthians-AL: RSSSF 2003-02-23, ogol 2003-03-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ASA 3-0 CSA: RSSSF 2003-02-23, ogol 2003-03-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Corinthians-AL 2-0 CSE: RSSSF 2003-03-06, ogol 2003-03-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Murici 0-0 Capela: RSSSF 2003-03-06, ogol 2003-03-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CRB 0-1 ASA: RSSSF 2003-03-06, ogol 2003-03-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Bom Jesus-AL 2-0 CSA: RSSSF 2003-03-06, ogol 2003-03-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Murici 4-0 CSE: RSSSF 2003-03-09, ogol 2003-03-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ASA 1-1 Corinthians-AL: RSSSF 2003-03-09, ogol 2003-03-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CRB 4-2 CSA: RSSSF 2003-03-09, ogol 2003-03-01; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Bom Jesus-AL 1-0 Capela: RSSSF 2003-03-09, ogol 2003-03-01; fica a da RSSSF

### 2004

- tabela publicada x jogos — Primeira fase / -: CRB tabela [7, 6, 0, 1, 15, 7] jogos [24, 12, 2, 10, 50, 36] — a tabela conta 7 jogos e as fontes trazem 24
- tabela publicada x jogos — Primeira fase / -: Coruripe tabela [7, 4, 2, 1, 16, 10] jogos [26, 16, 6, 4, 45, 35] — a tabela conta 7 jogos e as fontes trazem 26
- tabela publicada x jogos — Primeira fase / -: Corinthians-AL tabela [7, 4, 1, 2, 14, 6] jogos [22, 12, 3, 7, 35, 23] — a tabela conta 7 jogos e as fontes trazem 22
- tabela publicada x jogos — Primeira fase / -: ASA tabela [7, 4, 1, 2, 12, 8] jogos [18, 6, 4, 8, 25, 27] — a tabela conta 7 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Murici tabela [7, 3, 1, 3, 7, 13] jogos [14, 5, 4, 5, 18, 22] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / -: Bom Jesus-AL tabela [7, 2, 1, 4, 11, 14] jogos [16, 5, 5, 6, 21, 26] — a tabela conta 7 jogos e as fontes trazem 16
- tabela publicada x jogos — Primeira fase / -: CSE tabela [7, 1, 1, 5, 8, 17] jogos [14, 2, 3, 9, 17, 30] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Primeira fase / -: Capela tabela [7, 0, 1, 6, 7, 15] jogos [14, 0, 5, 9, 10, 22] — a tabela conta 7 jogos e as fontes trazem 14
- tabela publicada x jogos — Coruripe win Second Stage / -: CRB tabela [14, 10, 0, 4, 29, 16] jogos [14, 10, 0, 4, 29, 17] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Coruripe win Second Stage / -: Bom Jesus-AL tabela [14, 5, 4, 5, 18, 20] jogos [14, 5, 4, 5, 18, 19] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- placar diferente no ogol — Corinthians-AL x Coruripe (2004-03-03): RSSSF 1-2, ogol 0-0; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Corinthians-AL 2-0 Coruripe: RSSSF 2004-05-09, ogol 2004-05-15; fica a da RSSSF
- só na RSSSF (não achado no ogol): ASA 1-2 Coruripe (2004-04-21)
- só na RSSSF (não achado no ogol): Coruripe 2-1 ASA (2004-04-25)
- 3 datas corrigidas (datas_corrigidas.csv; ex.: CRB x ASA 2004-04-18 -> 2004-04-17, Bola n@ Área e ogol (a página da RSSSF dá outra data; BRAL1-005))
- Primeira fase: Coruripe com 16 pontos na tabela (+2), mas a linha não fecha com os jogos lidos: sem ajuste
- Coruripe win Second Stage: Coruripe com 25 pontos na classificação geral (-1), mas a linha não fecha com os jogos lidos: sem ajuste
- Coruripe win Second Stage: Capela com 4 pontos na classificação geral (-1), sem desconto nem bônus escrito na página: sem ajuste

### 2005

- jogo só no ogol, incluído em First Phase: CSE 2-2 Murici (2005-02-13)
- jogo só no ogol, incluído em First Phase: ASA 2-5 CRB (2005-02-13)
- jogo só no ogol, incluído em First Phase: CSE 2-2 CRB (2005-02-19)
- jogo só no ogol, incluído em First Phase: ASA 2-0 Dimensão Saúde (2005-02-19)
- jogo só no ogol, incluído em First Phase: CRB 2-0 Penedense (2005-02-22)
- jogo só no ogol, incluído em First Phase: ASA 2-0 CSE (2005-02-24)
- jogo só no ogol, incluído em First Phase: CRB 1-2 Dimensão Saúde (2005-02-24)
- jogo só no ogol, incluído em First Phase: CSE 2-3 Coruripe (2005-02-27)
- jogo só no ogol, incluído em First Phase: CRB 1-1 Bom Jesus-AL (2005-03-05)
- jogo só no ogol, incluído em First Phase: CSE 1-0 Corinthians-AL (2005-03-05)
- jogo só no ogol, incluído em First Phase: ASA 3-0 Corinthians-AL (2005-03-10)
- jogo só no ogol, incluído em First Phase: ASA 4-3 Penedense (2005-03-13)
- jogo só no ogol, incluído em First Phase: CSE 2-1 Dimensão Saúde (2005-03-13)
- jogo só no ogol, incluído em First Phase: CRB 1-1 Coruripe (2005-03-13)
- jogo só no ogol, incluído em First Phase: CRB 1-0 ASA (2005-03-16)
- jogo só no ogol, incluído em First Phase: CRB 2-0 CSE (2005-03-20)
- jogo só no ogol, incluído em First Phase: ASA 2-0 Coruripe (2005-03-23)
- jogo só no ogol, incluído em First Phase: CSE 1-2 ASA (2005-03-26)
- jogo só no ogol, incluído em First Phase: ASA 3-0 Bom Jesus-AL (2005-03-30)
- jogo só no ogol, incluído em Second Phase: CRB 5-1 Bom Jesus-AL (2005-03-31)
- jogo só no ogol, incluído em Second Phase: ASA 2-0 Penedense (2005-04-02)
- jogo só no ogol, incluído em Second Phase: CRB 1-1 ASA (2005-04-06)
- jogo só no ogol, incluído em Second Phase: ASA 1-1 CRB (2005-04-10)
- jogo só no ogol, incluído em First Phase: CSE 1-1 ASA (2005-04-29)
- jogo só no ogol, incluído em First Phase: CSE 1-1 Coruripe (2005-05-01)
- jogo só no ogol, incluído em First Phase: ASA 2-2 Penedense (2005-05-05)
- jogo só no ogol, incluído em First Phase: ASA 3-2 Murici (2005-05-08)
- jogo só no ogol, incluído em First Phase: CSE 1-2 Penedense (2005-05-09)
- jogo só no ogol, incluído em First Phase: ASA 3-1 Bom Jesus-AL (2005-05-12)
- jogo só no ogol, incluído em First Phase: CSE 1-0 Bom Jesus-AL (2005-05-19)
- jogo só no ogol, incluído em First Phase: ASA 0-0 CSE (2005-05-22)
- jogo só no ogol, incluído em First Phase: ASA 2-1 Corinthians-AL (2005-05-27)
- jogo só no ogol, incluído em First Phase: CSE 3-2 Murici (2005-05-29)
- jogo só no ogol, incluído em First Phase: ASA 4-1 Coruripe (2005-06-08)
- jogo só no ogol, incluído em First Phase: CSE 1-2 Corinthians-AL (2005-06-08)
- jogo só no ogol, incluído em Second Phase: ASA 2-0 Penedense (2005-06-16)
- jogo só no ogol, incluído em Second Phase Finals: ASA 1-1 Coruripe (2005-06-22)
- jogo só no ogol, incluído em Second Stage Decision: ASA 0-0 Coruripe (2005-06-29)
- 3 datas corrigidas (datas_corrigidas.csv; ex.: Bom Jesus-AL x Corinthians-AL 2005-05-04 -> 2005-05-05, Bola n@ Área e ogol (a página da RSSSF dá outra data; BRAL1-005))

### 2006

- tabela publicada x jogos — Primeira fase / -: CSA tabela [18, 10, 5, 3, 29, 16] jogos [42, 21, 12, 9, 62, 40] — a tabela conta 18 jogos e as fontes trazem 42
- placar diferente no ogol — Murici x Corinthians-AL (2006-03-02): RSSSF 2-3, ogol 2-4; fica o da RSSSF
- jogo só no ogol, incluído em First Phase: CRB 3-0 Bom Jesus-AL (2006-01-15)
- jogo só no ogol, incluído em First Phase: CSE 1-0 Murici (2006-01-15)
- jogo só no ogol, incluído em First Phase: ASA 0-2 Penedense (2006-01-15)
- jogo só no ogol, incluído em First Phase: Penedense 2-1 CRB (2006-01-25)
- jogo só no ogol, incluído em First Phase: Coruripe 1-2 Murici (2006-01-25)
- jogo só no ogol, incluído em First Phase: Ipanema-AL 0-1 Bom Jesus-AL (2006-01-25)
- jogo só no ogol, incluído em First Phase: CSA 1-0 CSE (2006-01-25)
- jogo só no ogol, incluído em First Phase: ASA 2-3 Corinthians-AL (2006-01-25)
- jogo só no ogol, incluído em First Phase: Penedense 1-2 CSA (2006-01-29)
- jogo só no ogol, incluído em First Phase: CRB 2-0 Ipanema-AL (2006-01-29)
- jogo só no ogol, incluído em First Phase: Corinthians-AL 0-1 Murici (2006-01-29)
- jogo só no ogol, incluído em First Phase: CSE 2-0 Bom Jesus-AL (2006-01-29)
- jogo só no ogol, incluído em First Phase: ASA 1-1 Coruripe (2006-01-29)
- 18 datas corrigidas (datas_corrigidas.csv; ex.: Coruripe x CRB 2006-02-12 -> 2006-02-11, Bola n@ Área e ogol (a página da RSSSF dá outra data; BRAL1-005))
- rebaixados pela regra escrita na página (os últimos da classificação final): Bom Jesus-AL

### 2007

- tabela publicada x jogos — Fase única / -: ASA tabela [28, 8, 12, 8, 46, 49] jogos [28, 8, 12, 8, 46, 50] — placar diverge entre RSSSF e ogol em Corinthians-AL x ASA (3-3 x 2-3) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase única / -: Igaci tabela [18, 5, 5, 8, 25, 30] jogos [18, 5, 5, 8, 24, 29] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- placar diferente no ogol — Corinthians-AL x ASA (2007-04-28): RSSSF 3-3, ogol 2-3; fica o da RSSSF
- 13 datas corrigidas (datas_corrigidas.csv; ex.: CRB x Igaci 2007-01-22 -> 2007-01-21, Bola n@ Área e ogol (a página da RSSSF dá outra data; BRAL1-005))
- Fase única: ASA com 38 pontos na classificação geral (+2), mas a linha não fecha com os jogos lidos: sem ajuste
- vice pela Wikipédia: Corinthians-AL (Futebol Nacional (Corinthians) e Wikipédia (Corinthians); o 2º da tabela é o CRB)

### 2008

- tabela publicada x jogos — Fase única / -: ASA tabela [24, 10, 8, 6, 45, 29] jogos [26, 10, 8, 8, 45, 33] — a tabela conta 24 jogos e as fontes trazem 26
- tabela publicada x jogos — Fase única / -: CSA tabela [22, 10, 5, 7, 37, 25] jogos [24, 12, 5, 7, 42, 26] — a tabela conta 22 jogos e as fontes trazem 24
- tabela publicada x jogos — Fase única / -: CRB tabela [18, 5, 9, 4, 37, 30] jogos [17, 5, 9, 3, 31, 25] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase única / -: Ipanema-AL tabela [16, 6, 3, 7, 24, 33] jogos [15, 5, 3, 7, 19, 28] — a tabela conta 16 jogos e as fontes trazem 15
- tabela publicada x jogos — Fase única / -: Igaci tabela [18, 5, 5, 8, 15, 22] jogos [18, 5, 5, 8, 21, 37] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Coruripe tabela [18, 5, 5, 8, 33, 29] jogos [18, 5, 5, 8, 31, 28] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Santa Rita tabela [16, 4, 3, 9, 29, 42] jogos [16, 4, 3, 9, 27, 41] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno / Grupo A: Corinthians-AL tabela [6, 3, 2, 1, 16, 8] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — 1º Turno / Grupo A: ASA tabela [6, 2, 2, 2, 10, 8] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — 1º Turno / Grupo A: Ipanema-AL tabela [6, 2, 2, 2, 10, 14] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — 1º Turno / Grupo A: CRB tabela [6, 0, 4, 2, 13, 15] jogos None — o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)
- tabela publicada x jogos — 2º Turno / -: Coruripe tabela [8, 3, 1, 4, 15, 15] jogos [8, 3, 1, 4, 13, 14] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Santa Rita tabela [8, 1, 3, 4, 15, 20] jogos [16, 4, 3, 9, 27, 41] — a tabela conta 8 jogos e as fontes trazem 16
- 1 jogos do Penedense ficam de fora: o Penedense foi expulso pela FAF e todos os seus jogos foram anulados (nota [1] da página da RSSSF)
- jogo anulado ou cancelado fica de fora: Penedense 1-1 CRB (2008-01-12) [Cancelled]
- jogo anulado ou cancelado fica de fora: Ipanema 0-0 Penedense (2008-01-16) [Cancelled]
- jogo anulado ou cancelado fica de fora: Corinthians 2-1 Penedense (2008-01-27) [Cancelled]
- jogo anulado ou cancelado fica de fora: CRB 2-0 Penedense (2008-01-30) [Cancelled]
- jogo anulado ou cancelado fica de fora: Penedense 2-1 Ipanema (2008-02-07) [Cancelled]
- jogo anulado ou cancelado fica de fora: ASA 1-1 Penedense (2008-02-10) [Cancelled]
- jogo anulado ou cancelado fica de fora: Penedense 1-3 Corinthians (2008-02-17) [Cancelled]
- jogo anulado ou cancelado fica de fora: Santa Rita 2-1 Penedense (2008-03-13) [Cancelled]
- jogo anulado ou cancelado fica de fora: Coruripe 2-1 Penedense (2008-03-16) [Cancelled]
- jogo do ogol tirado junto com o da RSSSF: Penedense 1-1 CRB (2008-01-12)
- jogo do ogol tirado junto com o da RSSSF: Ipanema 0-0 Penedense (2008-01-16)
- jogo do ogol tirado junto com o da RSSSF: Penedense 0-0 ASA (2008-01-20)
- jogo do ogol tirado junto com o da RSSSF: CRB 3-4 Ipanema (2008-01-20)
- jogo do ogol tirado junto com o da RSSSF: Corinthians-AL 2-1 Penedense (2008-01-27)
- jogo do ogol tirado junto com o da RSSSF: CRB 2-0 Penedense (2008-01-30)
- jogo do ogol tirado junto com o da RSSSF: Santa Rita 2-0 Coruripe (2008-01-30)
- jogo do ogol tirado junto com o da RSSSF: Penedense 2-1 Ipanema (2008-02-07)
- jogo do ogol tirado junto com o da RSSSF: Igaci 2-1 Santa Rita (2008-02-07)
- jogo do ogol tirado junto com o da RSSSF: Ipanema 1-1 CRB (2008-02-10)
- jogo do ogol tirado junto com o da RSSSF: ASA 1-1 Penedense (2008-02-10)
- jogo do ogol tirado junto com o da RSSSF: Murici 1-1 Igaci (2008-02-10)
- jogo do ogol tirado junto com o da RSSSF: Penedense 1-3 Corinthians-AL (2008-02-17)
- jogo do ogol tirado junto com o da RSSSF: CSA 2-1 Corinthians-AL (2008-03-13)
- jogo do ogol tirado junto com o da RSSSF: Coruripe 2-1 Ipanema (2008-03-13)
- data diferente entre RSSSF e ogol (mais de 3 dias) em 2 jogos, com o Futebol Nacional dando a do ogol (ex.: ASA x CRB, ogol 2008-04-20); fica a do ogol
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ASA 1-2 Corinthians-AL: RSSSF 2008-02-27, ogol 2008-03-02; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Corinthians-AL 0-3 ASA: RSSSF 2008-03-03, ogol 2008-03-09; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CRB 1-1 ASA: RSSSF 2008-04-09, ogol 2008-04-16; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Coruripe 1-2 CSA: RSSSF 2008-04-09, ogol 2008-04-16; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CSA 3-0 ASA: RSSSF 2008-04-16, ogol 2008-04-23; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ASA 1-2 CSA: RSSSF 2008-04-20, ogol 2008-04-27; fica a da RSSSF
- só na RSSSF (não achado no ogol): Ipanema-AL 1-1 CRB (2008-02-10)
- só na RSSSF (não achado no ogol): Santa Rita 2-0 Coruripe (2008-01-30)
- só na RSSSF (não achado no ogol): Igaci 2-1 Santa Rita (2008-02-07)
- só na RSSSF (não achado no ogol): Murici 1-1 Igaci (2008-02-10)
- só na RSSSF (não achado no ogol): CSA 2-1 Corinthians-AL (2008-03-13)
- só na RSSSF (não achado no ogol): Coruripe 2-1 Ipanema-AL (2008-03-13)
- 3 datas corrigidas (datas_corrigidas.csv; ex.: Igaci x ASA 2008-02-24 -> 2008-02-23, Bola n@ Área e ogol (a página da RSSSF dá outra data; BRAL1-005))
- Fase única: CSA com 34 pontos na classificação geral (-1), mas a linha não fecha com os jogos lidos: sem ajuste

### 2009

- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Corinthians-AL 2-1 Ipanema-AL: RSSSF 2009-01-18, ogol 2009-01-14; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CSA 1-2 CRB: RSSSF 2009-04-11, ogol 2009-04-03; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ASA 2-2 Coruripe: RSSSF 2009-05-17, ogol 2009-05-24; fica a da RSSSF
- 2 datas corrigidas (datas_corrigidas.csv; ex.: Coruripe x Capelense-AL 2009-01-28 -> 2009-01-29, Bola n@ Área e ogol (a página da RSSSF dá outra data; BRAL1-005))
- campeão pela lista oficial, ASA; o 1º pela soma dos jogos da última fase é Coruripe (desempate, jogo extra ou pontos tirados fora de campo)

### 2010

- placar diferente no ogol — Ipanema-AL x Santa Rita (2010-02-28): RSSSF 2-1, ogol 1-2; fica o da RSSSF
- 4 datas corrigidas (datas_corrigidas.csv; ex.: Ipanema-AL x União-AL 2010-04-03 -> 2010-04-04, Bola n@ Área e ogol (a página da RSSSF dá outra data; BRAL1-005))

### 2011

- placar diferente no ogol — Ipanema-AL x Sport Atalaia (2011-02-02): RSSSF 2-1, ogol 3-1; fica o da RSSSF
- placar diferente no ogol — Santa Rita x Ipanema-AL (2011-02-09): RSSSF 4-1, ogol 4-0; fica o da RSSSF
- 1 datas corrigidas (datas_corrigidas.csv; ex.: ASA x Corinthians-AL 2011-04-09 -> 2011-04-10, Bola n@ Área e ogol (a página da RSSSF dá outra data; BRAL1-005))
- Primeira fase: Ipanema-AL -3 ponto(s) (tabela da página: 7 pontos com 3 V e 1 E; punição ou bônus)
- Fase final: Ipanema-AL com 7 pontos na classificação geral (-3), sem desconto nem bônus escrito na página: sem ajuste

### 2012

- tabela publicada x jogos — 2º Turno - Final / -: CSA tabela [18, 11, 3, 4, 33, 15] jogos [22, 12, 5, 5, 36, 19] — a tabela conta 18 jogos e as fontes trazem 22
- tabela publicada x jogos — 2º Turno - Final / -: ASA tabela [18, 10, 4, 4, 30, 21] jogos [28, 13, 10, 5, 49, 31] — a tabela conta 18 jogos e as fontes trazem 28
- tabela publicada x jogos — 2º Turno - Final / -: CRB tabela [18, 9, 3, 6, 29, 21] jogos [24, 11, 7, 6, 41, 27] — a tabela conta 18 jogos e as fontes trazem 24
- tabela publicada x jogos — 2º Turno - Final / -: Corinthians-AL tabela [18, 7, 5, 6, 35, 31] jogos [20, 7, 6, 7, 36, 37] — a tabela conta 18 jogos e as fontes trazem 20
- tabela publicada x jogos — 2º Turno - Final / -: Murici tabela [18, 6, 6, 6, 25, 23] jogos [20, 6, 7, 7, 26, 29] — a tabela conta 18 jogos e as fontes trazem 20
- tabela publicada x jogos — 2º Turno - Final / -: Sport Atalaia tabela [18, 6, 5, 7, 27, 28] jogos [20, 6, 6, 8, 29, 31] — a tabela conta 18 jogos e as fontes trazem 20
- tabela publicada x jogos — 2º Turno - Final / -: CSE tabela [18, 6, 4, 8, 32, 30] jogos [20, 6, 5, 9, 35, 36] — a tabela conta 18 jogos e as fontes trazem 20
- tabela publicada x jogos — Fase final / -: CRB tabela [24, 12, 6, 6, 41, 27] jogos [24, 11, 7, 6, 41, 27] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: ASA tabela [28, 13, 9, 6, 49, 31] jogos [28, 13, 10, 5, 49, 31] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- 1 datas corrigidas (datas_corrigidas.csv; ex.: Corinthians-AL x Murici 2012-01-25 -> 2012-01-26, Bola n@ Área e ogol (a página da RSSSF dá outra data; BRAL1-005))
- Fase final: CRB com 40 pontos na tabela (-2), fora da ordem da tabela (erro da página?): sem ajuste
- Fase final: ASA com 49 pontos na tabela (+1), fora da ordem da tabela (erro da página?): sem ajuste

### 2013

- tabela publicada x jogos — Semifinal / -: CRB tabela [10, 6, 2, 2, 19, 7] jogos [12, 7, 3, 2, 22, 9] — a tabela conta 10 jogos e as fontes trazem 12
- tabela publicada x jogos — Semifinal / -: CSA tabela [10, 4, 5, 1, 16, 11] jogos [12, 5, 6, 1, 18, 12] — a tabela conta 10 jogos e as fontes trazem 12
- tabela publicada x jogos — Semifinal / -: ASA tabela [10, 4, 2, 4, 16, 16] jogos [12, 4, 3, 5, 17, 18] — a tabela conta 10 jogos e as fontes trazem 12
- tabela publicada x jogos — Semifinal / -: CEO tabela [10, 4, 1, 5, 10, 18] jogos [12, 4, 2, 6, 12, 21] — a tabela conta 10 jogos e as fontes trazem 12
- tabela publicada x jogos — Fase final / -: CRB tabela [14, 7, 4, 3, 26, 12] jogos [14, 8, 3, 3, 26, 12] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: CSA tabela [28, 12, 9, 7, 44, 32] jogos [28, 12, 10, 6, 44, 32] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: ASA tabela [12, 5, 2, 5, 17, 17] jogos [12, 4, 3, 5, 17, 18] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: CEO tabela [26, 9, 8, 9, 29, 34] jogos [26, 9, 7, 10, 29, 35] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- mando invertido no ogol — RSSSF Murici 1-0 Corinthians-AL, ogol Corinthians-AL 0-1 Murici (2013-04-07); fica a RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CEO 1-2 ASA: RSSSF 2013-03-17, ogol 2013-04-03; fica a da RSSSF
- só na RSSSF (não achado no ogol): CSE 4-0 União-AL (2013-03-09)
- só na RSSSF (não achado no ogol): Sport Atalaia 1-1 Comercial-AL (2013-03-10)
- só na RSSSF (não achado no ogol): União-AL 1-0 Sport Atalaia (2013-03-13)
- só na RSSSF (não achado no ogol): Comercial-AL 5-2 CSE (2013-03-13)
- só na RSSSF (não achado no ogol): Sport Atalaia 1-3 CSE (2013-03-17)
- só na RSSSF (não achado no ogol): Comercial-AL 2-0 União-AL (2013-03-17)
- só na RSSSF (não achado no ogol): União-AL 0-2 Comercial-AL (2013-03-20)
- só na RSSSF (não achado no ogol): CSE 1-1 Sport Atalaia (2013-03-20)
- só na RSSSF (não achado no ogol): Sport Atalaia 0-2 União-AL (2013-03-24)
- só na RSSSF (não achado no ogol): CSE 3-2 Comercial-AL (2013-03-24)
- só na RSSSF (não achado no ogol): União-AL 1-1 CSE (2013-03-24)
- só na RSSSF (não achado no ogol): Comercial-AL 4-2 Sport Atalaia (2013-03-24)

### 2014

- jogo só no ogol, incluído em Semifinal: Murici 3-1 ASA (2014-02-05)
- jogo só no ogol, incluído em Semifinal: Coruripe 2-1 Santa Rita (2014-02-06)
- jogo só no ogol, incluído em Semifinal: ASA 1-0 Murici (2014-02-08)
- jogo só no ogol, incluído em Semifinal: Santa Rita 3-1 Coruripe (2014-02-09)
- jogo só no ogol, incluído em Final: Murici 1-0 Santa Rita (2014-02-12)
- jogo só no ogol, incluído em Final: Santa Rita 0-1 Murici (2014-02-15)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: CEO 1-1 Comercial-AL (2014-02-19)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Penedense 0-1 CSE (2014-02-19)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Murici 0-2 Santa Rita (2014-02-19)
- jogo só no ogol, incluído em Primeira fase / Grupo B: CSA 1-1 CRB (2014-02-19)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Coruripe 0-2 ASA (2014-02-19)
- jogo só no ogol, incluído em Primeira fase / Grupo B: ASA 3-2 CSA (2014-02-22)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Comercial-AL 1-3 Coruripe (2014-02-23)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Santa Rita 1-1 CEO (2014-02-23)
- jogo só no ogol, incluído em Primeira fase / Grupo B: CRB 3-0 Penedense (2014-02-23)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: CSE 1-0 Murici (2014-02-23)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Coruripe 1-1 CRB (2014-03-08)
- jogo só no ogol, incluído em Primeira fase / Grupo A: CSA 7-1 CSE (2014-03-08)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Murici 1-1 Comercial-AL (2014-03-08)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Penedense 1-1 Santa Rita (2014-03-09)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: CEO 0-0 ASA (2014-03-09)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Comercial-AL 0-2 CSA (2014-03-15)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Santa Rita 0-0 Coruripe (2014-03-16)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: ASA 4-3 Penedense (2014-03-16)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: CSE 4-0 CEO (2014-03-16)
- jogo só no ogol, incluído em Primeira fase / Grupo A: CRB 2-0 Murici (2014-03-17)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Penedense 1-1 Comercial-AL (2014-03-19)
- jogo só no ogol, incluído em Primeira fase / Grupo A: CSA 2-2 Santa Rita (2014-03-19)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Coruripe 0-1 CSE (2014-03-19)
- jogo só no ogol, incluído em Primeira fase / Grupo A: CEO 0-3 CRB (2014-03-20)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Murici 2-1 ASA (2014-03-20)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Santa Rita 0-0 CSA (2014-03-22)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Comercial-AL 2-1 Penedense (2014-03-23)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: ASA 0-1 Murici (2014-03-23)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: CSE 1-3 Coruripe (2014-03-23)
- jogo só no ogol, incluído em Primeira fase / Grupo A: CRB 1-0 CEO (2014-03-23)
- jogo só no ogol, incluído em Primeira fase / Grupo A: CSA 3-0 Comercial-AL (2014-03-26)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Murici 0-1 CRB (2014-03-26)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Coruripe 4-1 Santa Rita (2014-03-26)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Penedense 2-1 ASA (2014-03-26)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: CEO 1-0 CSE (2014-03-26)
- jogo só no ogol, incluído em Primeira fase / Grupo A: CSE 2-0 CSA (2014-03-29)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Comercial-AL 2-2 Murici (2014-03-30)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Santa Rita 1-2 Penedense (2014-03-30)
- jogo só no ogol, incluído em Primeira fase / Grupo A: CRB 0-1 Coruripe (2014-03-30)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: ASA 3-2 CEO (2014-03-30)
- jogo só no ogol, incluído em Primeira fase / Grupo A: Penedense 2-2 CRB (2014-04-05)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: CEO 1-2 Santa Rita (2014-04-06)
- jogo só no ogol, incluído em Primeira fase / Grupo A: CSA 0-3 ASA (2014-04-06)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Coruripe 2-1 Comercial-AL (2014-04-06)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Murici 2-0 CSE (2014-04-06)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Comercial-AL 0-3 CEO (2014-04-13)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: CSE 4-1 Penedense (2014-04-13)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: Santa Rita 1-4 Murici (2014-04-13)
- jogo só no ogol, incluído em Primeira fase / Grupo A: CRB 1-0 CSA (2014-04-13)
- jogo só no ogol, incluído em Top 4 qualify for Semifinals: ASA 2-1 Coruripe (2014-04-13)
- jogo só no ogol, incluído em Semifinal: ASA 0-2 CRB (2014-04-17)
- jogo só no ogol, incluído em Semifinal: Murici 0-0 Coruripe (2014-04-17)
- jogo só no ogol, incluído em Semifinal: Coruripe 1-0 Murici (2014-04-19)
- jogo só no ogol, incluído em Semifinal: CRB 0-2 ASA (2014-04-21)
- jogo só no ogol, incluído em Final: Coruripe 2-1 CRB (2014-04-26)
- jogo só no ogol, incluído em Final: CRB 0-0 Coruripe (2014-05-01)
- 3 datas corrigidas (datas_corrigidas.csv; ex.: Penedense x Comercial-AL 2014-01-14 -> 2014-01-15, Bola n@ Área e ogol (a página da RSSSF dá outra data; BRAL1-005))
- vencedor da final pelos jogos (Murici) diferente do campeão oficial (Coruripe); fica o oficial
- vice pela Wikipédia: CRB (Futebol Nacional (CRB) e Wikipédia (CRB); o 2º da tabela é o Murici)

### 2015

- tabela publicada x jogos — Segunda fase / -: CSA tabela [10, 3, 3, 4, 9, 9] jogos [11, 3, 3, 5, 9, 10] — a tabela conta 10 jogos e as fontes trazem 11
- tabela publicada x jogos — Segunda fase / -: Coruripe tabela [10, 3, 1, 6, 12, 17] jogos [11, 4, 1, 6, 13, 17] — a tabela conta 10 jogos e as fontes trazem 11
- tabela publicada x jogos — Segunda fase / -: CEO tabela [10, 2, 2, 6, 4, 14] jogos [10, 2, 2, 6, 5, 15] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: CSE tabela [8, 5, 2, 1, 11, 8] jogos [8, 5, 2, 1, 11, 7] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Santa Rita tabela [8, 4, 1, 3, 12, 8] jogos [8, 4, 1, 3, 12, 7] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CEO 2-2 Murici: RSSSF 2015-02-19, ogol 2015-04-17; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ASA 2-1 CEO: RSSSF 2015-02-22, ogol 2015-04-05; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CEO 1-0 CSA: RSSSF 2015-03-01, ogol 2015-04-17; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ASA 2-0 Murici: RSSSF 2015-03-08, ogol 2015-04-17; fica a da RSSSF
- jogo só no ogol, incluído em SECOND STAGE - Maceió Cup:: Coruripe 1-0 CSA (2015-04-25)
- jogo só no ogol, incluído em Semifinal: CRB 2-0 ASA (2015-04-26)
- jogo só no ogol, incluído em Semifinal: CSA 1-2 Coruripe (2015-04-28)
- jogo só no ogol, incluído em Semifinal: ASA 2-1 CRB (2015-04-30)
- jogo só no ogol, incluído em Final: Coruripe 1-1 CRB (2015-05-03)
- jogo só no ogol, incluído em Final: CRB 2-0 Coruripe (2015-05-07)
- datas_corrigidas.csv: ASA x CEO achado pelo confronto e o placar (data no pacote 2015-02-22, na linha 2015-04-05) -> 2015-02-22
- datas_corrigidas.csv: CEO x Murici achado pelo confronto e o placar (data no pacote 2015-02-19, na linha 2015-04-17) -> 2015-02-19
- datas_corrigidas.csv: CEO x CSA achado pelo confronto e o placar (data no pacote 2015-03-01, na linha 2015-04-17) -> 2015-03-01
- 8 datas corrigidas (datas_corrigidas.csv; ex.: ASA x CEO 2015-04-05 -> 2015-02-22, Futebol Nacional (dois jogos do confronto no mesmo dia; revisão de 03/12))
- vice pela Wikipédia: Coruripe (Futebol Nacional (Coruripe) e Wikipédia (Coruripe); o 2º da tabela é o ASA)

### 2016

- tabela publicada x jogos — Semifinal / -: CSA tabela [5, 4, 0, 1, 8, 4] jogos [7, 5, 1, 1, 12, 7] — a tabela conta 5 jogos e as fontes trazem 7
- tabela publicada x jogos — Semifinal / -: Coruripe tabela [5, 2, 1, 2, 5, 5] jogos [7, 3, 1, 3, 6, 7] — a tabela conta 5 jogos e as fontes trazem 7
- tabela publicada x jogos — Semifinal / -: CRB tabela [5, 2, 1, 2, 6, 7] jogos [7, 3, 1, 3, 8, 8] — a tabela conta 5 jogos e as fontes trazem 7
- tabela publicada x jogos — Semifinal / -: Murici tabela [5, 2, 1, 2, 5, 6] jogos [7, 2, 2, 3, 8, 10] — a tabela conta 5 jogos e as fontes trazem 7
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Ipanema-AL 0-2 CSA: RSSSF 2016-02-24, ogol 2016-02-28; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ASA 3-1 Penedense: RSSSF 2016-03-02, ogol 2016-03-06; fica a da RSSSF
- jogo só no ogol, incluído em Final: CSA 0-1 CRB (2016-05-08)

### 2017

- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — CSA 3-0 Coruripe: RSSSF 2017-03-15, ogol 2017-03-19; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — ASA 3-0 Murici: RSSSF 2017-04-29, ogol 2017-05-04; fica a da RSSSF

### 2018

- jogo só no ogol, incluído em FIRST STAGE:: ASA 1-0 Santa Rita (2018-02-15)
- jogo só no ogol, incluído em FIRST STAGE:: Coruripe 1-0 ASA (2018-02-17)
- jogo só no ogol, incluído em FIRST STAGE:: Santa Rita 1-2 CEO (2018-02-18)
- jogo só no ogol, incluído em FIRST STAGE:: CSE 1-1 Murici (2018-02-18)
- jogo só no ogol, incluído em FIRST STAGE:: CSA 5-0 Dimensão Saúde (2018-02-18)
- jogo só no ogol, incluído em FIRST STAGE:: Coruripe 1-2 Santa Rita (2018-02-24)
- jogo só no ogol, incluído em FIRST STAGE:: Murici 2-1 ASA (2018-02-25)
- jogo só no ogol, incluído em FIRST STAGE:: CRB 2-1 CSE (2018-02-25)
- jogo só no ogol, incluído em FIRST STAGE:: CEO 0-2 CSA (2018-02-25)
- jogo só no ogol, incluído em FIRST STAGE:: CSE 0-1 Coruripe (2018-03-04)
- jogo só no ogol, incluído em FIRST STAGE:: CRB 1-0 CSA (2018-03-04)
- jogo só no ogol, incluído em FIRST STAGE:: Murici 1-1 Dimensão Saúde (2018-03-04)
- jogo só no ogol, incluído em FIRST STAGE:: ASA 2-1 CEO (2018-03-04)
- jogo só no ogol, incluído em FIRST STAGE:: Santa Rita 1-3 Murici (2018-03-07)
- jogo só no ogol, incluído em FIRST STAGE:: Dimensão Saúde 4-1 CSE (2018-03-07)
- jogo só no ogol, incluído em FIRST STAGE:: ASA 1-2 CRB (2018-03-08)
- jogo só no ogol, incluído em FIRST STAGE:: CSA 1-0 Coruripe (2018-03-08)
- jogo só no ogol, incluído em Semifinal: ASA 1-0 CSA (2018-03-15)
- jogo só no ogol, incluído em Semifinal: Coruripe 1-2 CRB (2018-03-18)
- jogo só no ogol, incluído em Semifinal: CSA 2-1 ASA (2018-03-24)
- jogo só no ogol, incluído em Semifinal: CRB 2-0 Coruripe (2018-03-25)
- jogo só no ogol, incluído em Final: CSA 0-1 CRB (2018-04-01)
- jogo só no ogol, incluído em Final: CRB 0-2 CSA (2018-04-08)
- rebaixados pela regra escrita na página (os últimos da classificação final): CSE, Santa Rita

### 2019

- rebaixados pela regra escrita na página (os últimos da classificação final): Dimensão Saúde

### 2020

- tabela publicada x jogos — Fase final / -: Murici tabela [9, 4, 4, 1, 10, 9] jogos [11, 4, 6, 1, 12, 11] — a tabela conta 9 jogos e as fontes trazem 11
- tabela publicada x jogos — Fase final / -: ASA tabela [9, 3, 2, 4, 6, 10] jogos [11, 3, 4, 4, 8, 12] — a tabela conta 9 jogos e as fontes trazem 11
- data diferente entre RSSSF e ogol (mais de 3 dias) em 1 jogos, com o Futebol Nacional dando a do ogol (ex.: ASA x Murici, ogol 2020-08-16); fica a do ogol
- 1 datas corrigidas (datas_corrigidas.csv; ex.: CRB x Murici 2020-01-25 -> 2020-01-26, Bola n@ Área e ogol (a página da RSSSF dá outra data; BRAL1-005))
- vice pela Wikipédia: CSA (Futebol Nacional (CSA) e Wikipédia (CSA); o 2º da tabela é o Murici)

### 2021

- tabela publicada x jogos — Primeira fase / -: CRB tabela [8, 5, 1, 2, 14, 7] jogos [8, 5, 1, 2, 11, 7] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: CSA tabela [8, 4, 3, 1, 17, 5] jogos [9, 4, 4, 1, 18, 6] — a tabela conta 8 jogos e as fontes trazem 9
- tabela publicada x jogos — Primeira fase / -: CSE tabela [8, 4, 3, 1, 13, 7] jogos [13, 6, 5, 2, 20, 13] — a tabela conta 8 jogos e as fontes trazem 13
- tabela publicada x jogos — Primeira fase / -: Desportivo Aliança tabela [8, 4, 1, 3, 7, 5] jogos [10, 4, 2, 4, 9, 8] — a tabela conta 8 jogos e as fontes trazem 10
- tabela publicada x jogos — Primeira fase / -: ASA tabela [8, 3, 4, 1, 11, 5] jogos [10, 4, 4, 2, 14, 8] — a tabela conta 8 jogos e as fontes trazem 10
- tabela publicada x jogos — Primeira fase / -: Jaciobá tabela [8, 2, 3, 3, 9, 13] jogos [9, 2, 4, 3, 9, 13] — a tabela conta 8 jogos e as fontes trazem 9
- tabela publicada x jogos — Primeira fase / -: Coruripe tabela [8, 1, 1, 6, 8, 23] jogos [8, 1, 1, 6, 8, 20] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: CEO tabela [8, 0, 2, 6, 2, 15] jogos [9, 0, 3, 6, 2, 15] — a tabela conta 8 jogos e as fontes trazem 9
- mando invertido no ogol — RSSSF CEO 0-2 CSE, ogol CSE 2-0 CEO (2021-03-28); fica a RSSSF
- adversário diferente no ogol — RSSSF CSA 0-0 Jaciobá, ogol CSA 0-0 Murici (2021-02-20); fica a RSSSF
- jogo só no ogol, incluído em FIRST STAGE:: Desportivo Aliança 1-0 CSE (2021-02-28)
- jogo só no ogol, incluído em FIRST STAGE:: CSE 1-1 CSA (2021-05-08)
- jogo só no ogol, incluído em Semifinal: Desportivo Aliança 0-1 CRB (2021-05-09)
- jogo só no ogol, incluído em Semifinal: CSA 3-0 CSE (2021-05-12)
- jogo só no ogol, incluído em Semifinal: CRB 2-1 Desportivo Aliança (2021-05-13)
- jogo só no ogol, incluído em Final: CSA 0-0 CRB (2021-05-15)
- jogo só no ogol, incluído em FIRST STAGE:: Desportivo Aliança 1-1 CSE (2021-05-17)
- jogo só no ogol, incluído em FIRST STAGE:: CSE 2-1 Desportivo Aliança (2021-05-19)
- jogo só no ogol, incluído em Final: CRB 1-1 CSA (2021-05-22)
- jogo só no ogol, incluído em FIRST STAGE:: CSE 2-1 ASA (2021-05-23)
- jogo só no ogol, incluído em FIRST STAGE:: ASA 2-1 CSE (2021-05-26)
- só na RSSSF (não achado no ogol): Murici 0-0 CEO (2021-02-28)
- 2 datas corrigidas (datas_corrigidas.csv; ex.: Jaciobá x CSA 2021-02-24 -> 2021-02-25, Bola n@ Área e ogol (a página da RSSSF dá outra data; BRAL1-005))
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, CSA

### 2022

- a página dá o mesmo nome aos dois clubes; vale o jogo do ogol: CRB 1-4 ASA (2022-03-08)
- 1 datas corrigidas (datas_corrigidas.csv; ex.: Murici x Cruzeiro-AL 2022-02-02 -> 2022-02-03, Bola n@ Área e Futebol Nacional e ogol (a página da RSSSF dá outra data; BRAL1-005))
- Primeira fase: Jaciobá -3 ponto(s) (tabela da página: 1 pontos com 1 V e 1 E; punição ou bônus)

### 2023

- sem ocorrências

### 2024

- data diferente entre RSSSF e ogol (mais de 3 dias) em 1 jogos, com o Futebol Nacional dando a do ogol (ex.: CSA x CSE, ogol 2024-04-12); fica a do ogol

### 2025

- tabela publicada x jogos — Primeira fase / -: Penedense tabela [7, 4, 3, 0, 11, 4] jogos [9, 4, 3, 2, 9, 9] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — Primeira fase / -: CSA tabela [7, 4, 2, 1, 12, 5] jogos [11, 6, 3, 2, 11, 6] — a tabela conta 7 jogos e as fontes trazem 11
- tabela publicada x jogos — Primeira fase / -: ASA tabela [7, 3, 4, 0, 11, 1] jogos [11, 4, 5, 2, 12, 6] — a tabela conta 7 jogos e as fontes trazem 11
- tabela publicada x jogos — Primeira fase / -: CRB tabela [7, 3, 3, 1, 17, 6] jogos [11, 6, 4, 1, 23, 10] — a tabela conta 7 jogos e as fontes trazem 11
- tabela publicada x jogos — Primeira fase / -: Coruripe tabela [7, 1, 5, 1, 6, 8] jogos [7, 1, 5, 1, 3, 8] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Murici tabela [7, 1, 3, 3, 5, 8] jogos [7, 1, 3, 3, 2, 8] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: CSE tabela [7, 1, 2, 4, 5, 14] jogos [9, 1, 3, 5, 2, 15] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — Primeira fase / -: Igaci tabela [7, 0, 0, 7, 0, 21] jogos [7, 0, 0, 7, 0, 0] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- jogo só no ogol, incluído em Torneio extra: CSA 0-0 CSE (2025-04-02)
- jogo só no ogol, incluído em Torneio extra: CSE 0-1 CSA (2025-04-06)
- W.O. da página sem vencedor: CRB x Igaci (2025-01-11), vitória do CRB pela tabela publicada
- W.O. da página sem vencedor: Igaci x CSA (2025-01-15), vitória do CSA pela tabela publicada
- W.O. da página sem vencedor: Coruripe x Igaci (2025-01-18), vitória do Coruripe pela tabela publicada
- W.O. da página sem vencedor: Igaci x CSE (2025-01-26), vitória do CSE pela tabela publicada
- W.O. da página sem vencedor: ASA x Igaci (2025-01-28), vitória do ASA pela tabela publicada
- W.O. da página sem vencedor: Igaci x Penedense (2025-02-02), vitória do Penedense pela tabela publicada
- W.O. da página sem vencedor: Murici x Igaci (2025-02-08), vitória do Murici pela tabela publicada

### 2026

- rebaixados pelo nome escrito no texto da página: CSE

## Identidade dos clubes

- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.
- Nos anos sem jogos no ogol, o clube é casado pelo nome com o das outras temporadas (importar.NOME_CODIGO e NOME_ANO).
- Clube que o ogol não tem entra pela RSSSF, com código "rs-al1-<nome>". Nunca com o nome exato de outro clube.

## O que não deu para coletar

- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).
- **Autores dos gols:** só entram quando a soma bate com o placar.
- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;
  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.
