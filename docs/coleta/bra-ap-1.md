# Campeonato Amapaense (1ª divisão) — coleta de dados

Gerado por `python coleta/bra-ap-1/importar.py`. Pacote em `data/coleta/bra-ap-1/pacote/`. Mesmo código do
Acreano (`docs/coleta/bra-ac-1.md`, que veio do Rondoniense, do Sul-Mato-Grossense e do Sergipano), com as fontes do
Amapá.

**Temporadas:** 1944 a 2026, 81 edições (escopo aprovado pelo Guilherme em 22/12/2026, versão 2, com a RSSSF).
1944-1990 é a era amadora (46 edições); profissional desde 1991 (35). Ficam de fora 1949 (a Wikipédia, pelo site da
federação, diz "Não disputado"; a RSSSF e o Futebol Nacional dão o Macapá), 1996 (não disputado nas três fontes) e
2027. 1972: Santana campeão e São José vice (a Wikipédia e o Futebol Nacional; a RSSSF dá título dividido), com nota.
Edições sem jogos em nenhuma fonte entram só com campeão e vice (32), e também as de 3 a 9 jogos no Futebol Nacional
sem a final (1963, 1972, 1977, 1988 e 1989): 37 só com o pódio.

**Fontes:** RSSSF Brasil (`tablesae/ap{ano}.htm`: 1944, 1973, 1975, 1976, 1985, 1991-1995, 1997-2009, 2011,
2013-2020, 2022, 2023 e 2026: jogos, fases, datas, autores e tabelas; `apcamp.htm` e `aptops.htm`, a lista de
campeões e a de artilheiros; todas do site); ogol (calendário de 2012 a 2026 e o código de cada clube; antes de 2012 o
calendário do ogol é vazio); Futebol Nacional (futebolnacional.com.br; D-60) em 1962, 1964 e 2025 (sem página) e em
1965, 1974, 2010, 2012, 2021 e 2024 (a página tem menos de 90% dos jogos dele) e o resumo da competição (campeão e
vice); Wikipédia em português (artigo "Campeonato Amapaense de Futebol", tabelas "Fase amadora" e "Fase
profissional": campeão e vice).

**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,
fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória
sem gols (decisão D-15). Autores dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db`
ou nos outros pacotes usa o mesmo nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).

| Ano | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|---|
| 1944 | RSSSF | 4 | 3 (0) | 6 | 0 | 1 / 0 | Macapá | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1945 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1946 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1947 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1948 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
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
| 1962 | RSSSF | 8 | 15 (0) | 72 | 0 | 0 / 0 | Santana | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1963 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1964 | RSSSF | 9 | 17 (0) | 79 | 31 | 0 / 0 | Juventus-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1965 | RSSSF | 8 | 16 (0) | 49 | 0 | 0 / 0 | Santana | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1966 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1967 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1968 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1969 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1970 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1971 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1972 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1973 | RSSSF | 9 | 35 (0) | 113 | 16 | 0 / 1 | Amapá | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1974 | RSSSF | 8 | 15 (0) | 45 | 0 | 0 / 0 | Macapá | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1975 | RSSSF | 8 | 39 (0) | 136 | 81 | 1 / 2 | Amapá | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1976 | RSSSF | 10 | 16 (0) | 48 | 0 | 3 / 0 | Ypiranga-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1977 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1978 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1979 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1980 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1981 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1982 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1983 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1984 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1985 | RSSSF | 2 | 2 (0) | 2 | 0 | 0 / 0 | Santana | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1986 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1987 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1988 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1989 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1990 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1991 | RSSSF | 8 | 60 (0) | 109 | 0 | 5 / 0 | Macapá | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1992 | RSSSF | 7 | 51 (0) | 144 | 0 | 2 / 0 | Ypiranga-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1993 | RSSSF | 7 | 51 (0) | 113 | 0 | 2 / 2 | São José-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1994 | RSSSF | 7 | 48 (0) | 117 | 0 | 4 / 0 | Ypiranga-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1995 | RSSSF | 5 | 26 (0) | 59 | 0 | 2 / 0 | Independente-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1997 | RSSSF | 6 | 29 (0) | 68 | 0 | 5 / 0 | Ypiranga-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1998 | RSSSF | 6 | 21 (0) | 47 | 0 | 5 / 0 | Aliança-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 1999 | RSSSF | 8 | 32 (0) | 72 | 0 | 4 / 1 | Ypiranga-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2000 | RSSSF | 8 | 37 (0) | 106 | 0 | 4 / 0 | Santos-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2001 | RSSSF | 10 | 49 (0) | 126 | 0 | 0 / 2 | Independente-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2002 | RSSSF | 9 | 43 (0) | 131 | 0 | 4 / 0 | Ypiranga-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2003 | RSSSF | 8 | 36 (0) | 91 | 29 | 4 / 0 | Ypiranga-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2004 | RSSSF | 6 | 31 (0) | 113 | 51 | 3 / 0 | Ypiranga-AP | RSSSF (classificação geral publicada) |
| 2005 | RSSSF | 6 | 32 (0) | 110 | 84 | 2 / 1 | São José-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2006 | RSSSF | 6 | 34 (0) | 121 | 0 | 2 / 0 | São José-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2007 | RSSSF | 6 | 34 (0) | 106 | 0 | 3 / 0 | Trem | RSSSF (classificação geral publicada) |
| 2008 | RSSSF | 10 | 48 (0) | 138 | 0 | 2 / 0 | Cristal | RSSSF (classificação geral publicada) |
| 2009 | RSSSF | 11 | 46 (0) | 140 | 107 | 5 / 0 | São José-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2010 | RSSSF | 5 | 20 (0) | 61 | 32 | 0 / 0 | Trem | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2011 | RSSSF | 10 | 53 (0) | 120 | 0 | 4 / 0 | Trem | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2012 | RSSSF + ogol | 8 | 44 (44) | 107 | 1 | 0 / 0 | Oratório | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2013 | RSSSF + ogol | 8 | 47 (47) | 124 | 114 | 3 / 1 | Santos-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2014 | RSSSF + ogol | 4 | 14 (14) | 29 | 29 | 2 / 0 | Santos-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2015 | RSSSF + ogol | 9 | 42 (42) | 107 | 107 | 1 / 1 | Santos-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2016 | RSSSF + ogol | 5 | 23 (23) | 66 | 66 | 2 / 0 | Santos-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2017 | RSSSF + ogol | 6 | 21 (21) | 49 | 49 | 4 / 0 | Santos-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2018 | RSSSF + ogol | 5 | 16 (16) | 36 | 36 | 4 / 0 | Ypiranga-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2019 | RSSSF + ogol | 5 | 16 (16) | 59 | 59 | 4 / 0 | Santos-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2020 | RSSSF + ogol | 6 | 21 (21) | 60 | 60 | 4 / 0 | Ypiranga-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2021 | RSSSF + ogol | 7 | 27 (27) | 93 | 89 | 0 / 0 | Trem | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2022 | RSSSF + ogol | 8 | 32 (32) | 125 | 0 | 2 / 0 | Trem | RSSSF (classificação geral publicada) |
| 2023 | RSSSF + ogol | 8 | 34 (34) | 131 | 116 | 2 / 0 | Trem | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2024 | RSSSF + ogol | 8 | 34 (34) | 87 | 87 | 0 / 0 | Trem | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2025 | RSSSF + ogol | 8 | 34 (34) | 89 | 89 | 0 / 0 | Trem | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |
| 2026 | RSSSF + ogol | 8 | 33 (33) | 101 | 101 | 3 / 0 | Santos-AP | calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo) |

## Conferência e correções, ano a ano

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

- jogos do Futebol Nacional (15): a RSSSF Brasil não tem a página; o Futebol Nacional tem 15 jogos

### 1963

- sem ocorrências

### 1964

- jogos do Futebol Nacional (20): a RSSSF Brasil não tem a página; o Futebol Nacional tem 17 jogos com placar, de 20 registrados
- vice de VICES_MANUAIS (Independente-AP) não está nos jogos; ninguém leva "vice" na classificação

### 1965

- jogos do Futebol Nacional (23): a RSSSF Brasil só traz 2 jogos na página; o Futebol Nacional tem 16 com placar, de 23 registrados (D-60)
- campeão pela lista oficial, Santana; o 1º pela soma dos jogos da última fase é Macapá (desempate, jogo extra ou pontos tirados fora de campo)
- vice de VICES_MANUAIS (Independente-AP) não está nos jogos; ninguém leva "vice" na classificação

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

- tabela publicada x jogos — Primeira fase / -: Guarany-AP tabela [7, 6, 0, 1, 18, 11] jogos [9, 6, 0, 3, 19, 13] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — Primeira fase / -: Macapá tabela [6, 5, 0, 1, 18, 8] jogos [8, 7, 0, 1, 21, 9] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / -: Amapá tabela [7, 3, 2, 2, 14, 11] jogos [9, 5, 2, 2, 16, 12] — a tabela conta 7 jogos e as fontes trazem 9
- tabela publicada x jogos — Primeira fase / -: Ypiranga-AP tabela [5, 3, 1, 1, 9, 8] jogos [7, 4, 1, 2, 9, 10] — a tabela conta 5 jogos e as fontes trazem 7
- tabela publicada x jogos — Primeira fase / -: São José-AP tabela [6, 3, 0, 3, 10, 9] jogos [7, 4, 0, 3, 10, 9] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — Primeira fase / -: Independente-AP tabela [5, 1, 0, 4, 4, 8] jogos [7, 1, 0, 6, 4, 8] — a tabela conta 5 jogos e as fontes trazem 7
- tabela publicada x jogos — Primeira fase / -: Trem tabela [6, 1, 0, 5, 9, 18] jogos [8, 2, 0, 6, 9, 18] — a tabela conta 6 jogos e as fontes trazem 8
- tabela publicada x jogos — Primeira fase / -: Treze de Setembro tabela [7, 0, 0, 7, 7, 23] jogos [8, 0, 0, 8, 7, 23] — a tabela conta 7 jogos e as fontes trazem 8
- vencedor da final pelos jogos (Macapá) diferente do campeão oficial (Amapá); fica o oficial

### 1974

- jogos do Futebol Nacional (15): a RSSSF Brasil não traz jogos na página (só os participantes e o campeão); o Futebol Nacional tem 15 (D-60)

### 1975

- tabela publicada x jogos — Segunda fase / -: Macapá tabela [1, 1, 0, 0, 4, 0] jogos [2, 2, 0, 0, 5, 0] — a tabela conta 1 jogos e as fontes trazem 2
- tabela publicada x jogos — Segunda fase / -: São José-AP tabela [2, 0, 0, 2, 5, 11] jogos [4, 0, 1, 3, 6, 13] — a tabela conta 2 jogos e as fontes trazem 4
- tabela publicada x jogos — Segunda fase / -: Trem tabela [2, 0, 0, 2, 1, 8] jogos [3, 0, 1, 2, 2, 9] — a tabela conta 2 jogos e as fontes trazem 3
- tabela publicada x jogos — Final / -: Amapá tabela [10, 7, 1, 2, 26, 13] jogos [12, 7, 3, 2, 28, 15] — a tabela conta 10 jogos e as fontes trazem 12
- tabela publicada x jogos — Final / -: Macapá tabela [9, 6, 1, 2, 23, 7] jogos [11, 6, 3, 2, 25, 9] — a tabela conta 9 jogos e as fontes trazem 11
- tabela publicada x jogos — Final / -: São José-AP tabela [10, 4, 2, 4, 15, 18] jogos [11, 4, 3, 4, 16, 19] — a tabela conta 10 jogos e as fontes trazem 11
- tabela publicada x jogos — Final / -: Trem tabela [9, 3, 0, 6, 11, 20] jogos [10, 3, 1, 6, 12, 21] — a tabela conta 9 jogos e as fontes trazem 10

### 1976

- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Ypiranga-AP

### 1977

- sem ocorrências

### 1978

- sem ocorrências

### 1979

- sem ocorrências

### 1980

- sem ocorrências

### 1981

- sem ocorrências

### 1982

- sem ocorrências

### 1983

- sem ocorrências

### 1984

- sem ocorrências

### 1985

- campeão pela lista oficial, Santana; o 1º pela soma dos jogos da última fase é ? (desempate, jogo extra ou pontos tirados fora de campo)

### 1986

- sem ocorrências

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

- Fase final: Ypiranga-AP +1 ponto(s) (tabela da página: 5 pontos com 2 V e 0 E; punição ou bônus)

### 1993

- tabela publicada x jogos — Primeira fase / -: Ypiranga-AP tabela [6, 2, 2, 2, 8, 7] jogos [6, 2, 3, 1, 8, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Ypiranga-AP tabela [6, 2, 4, 0, 10, 7] jogos [6, 2, 3, 1, 10, 7] — há jogo do clube sem conferência no ogol
- Fase final: São José-AP +1 ponto(s) (tabela da página: 5 pontos com 1 V e 2 E; punição ou bônus)

### 1994

- vencedor da final pelos jogos (Macapá) diferente do campeão oficial (Ypiranga-AP); fica o oficial
- Fase final: Ypiranga-AP +1 ponto(s) (tabela da página: 5 pontos com 1 V e 2 E; punição ou bônus)

### 1995

- Fase final: Independente-AP +1 ponto(s) (tabela da página: 8 pontos com 2 V e 1 E; punição ou bônus)
- classificação geral da página: Amapá -5 ponto(s) no total (-4 pontos com 0 V e 1 E)

### 1997

- sem ocorrências

### 1998

- 1º Turno / Grupo A: São Paulo-AP -3 ponto(s) (tabela da página: 0 pontos com 1 V e 0 E; punição ou bônus)

### 1999

- tabela publicada x jogos — Final / -: Ypiranga-AP tabela [11, 5, 5, 1, 15, 8] jogos [11, 6, 4, 1, 15, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Final / -: Aliança-AP tabela [10, 3, 6, 1, 14, 11] jogos [10, 3, 5, 2, 13, 11] — há jogo do clube sem conferência no ogol

### 2000

- sem ocorrências

### 2001

- tabela publicada x jogos — 2º Turno / Grupo A: Independente-AP tabela [4, 3, 1, 0, 0, 0] jogos [2, 1, 1, 0, 2, 1] — a tabela conta 4 jogos e as fontes trazem 2
- tabela publicada x jogos — 2º Turno / Grupo A: Cristal tabela [2, 1, 1, 0, 5, 2] jogos [2, 0, 2, 0, 1, 1] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / Grupo A: Amapá tabela [2, 0, 1, 1, 4, 1] jogos [2, 0, 1, 1, 0, 1] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Mazagão tabela [2, 0, 0, 2, 7, 6] jogos [9, 3, 4, 2, 15, 11] — a tabela conta 2 jogos e as fontes trazem 9
- tabela publicada x jogos — 2º Turno / -: São Paulo-AP tabela [2, 0, 0, 2, 7, 9] jogos [9, 3, 2, 4, 12, 15] — a tabela conta 2 jogos e as fontes trazem 9
- 2º Turno / Grupo A: Amapá com 4 pontos na tabela (+3), mas a linha não fecha com os jogos lidos: sem ajuste

### 2002

- 1º Turno / Grupo A: Ypiranga-AP +1 ponto(s) (tabela da página: 9 pontos com 2 V e 2 E; punição ou bônus)
- 1º Turno / Grupo A: Independente-AP +2 ponto(s) (tabela da página: 8 pontos com 1 V e 3 E; punição ou bônus)
- 1º Turno / Grupo B: Cristal +1 ponto(s) (tabela da página: 3 pontos com 0 V e 2 E; punição ou bônus)
- 2º Turno / Grupo A: São Paulo-AP +1 ponto(s) (tabela da página: 6 pontos com 1 V e 2 E; punição ou bônus)
- 2º Turno / Grupo A: Ypiranga-AP +1 ponto(s) (tabela da página: 5 pontos com 1 V e 1 E; punição ou bônus)
- 2º Turno / Grupo B: Aliança-AP +1 ponto(s) (tabela da página: 3 pontos com 0 V e 2 E; punição ou bônus)

### 2003

- sem ocorrências

### 2004

- sem ocorrências

### 2005

- tabela publicada x jogos — Segunda fase / -: Amapá tabela [11, 6, 3, 2, 23, 15] jogos [12, 6, 3, 3, 23, 16] — a tabela conta 11 jogos e as fontes trazem 12
- tabela publicada x jogos — Segunda fase / -: São José-AP tabela [11, 5, 4, 2, 23, 18] jogos [12, 6, 4, 2, 24, 18] — a tabela conta 11 jogos e as fontes trazem 12
- 3 datas corrigidas (datas_corrigidas.csv; ex.: São José-AP x Ypiranga-AP 2005-06-19 -> 2005-06-18, Futebol Nacional e Bola n@ Área (BRAP1-005))

### 2006

- 3 datas corrigidas (datas_corrigidas.csv; ex.: São José-AP x Cristal 2006-03-22 -> 2006-03-23, Futebol Nacional e Bola n@ Área (BRAP1-005))

### 2007

- 2 datas corrigidas (datas_corrigidas.csv; ex.: Trem x Santos-AP 2007-07-09 -> 2007-07-07, Futebol Nacional e Bola n@ Área (BRAP1-005))
- rebaixamento cancelado (página da RSSSF): ninguém cai (as marcas "Relegated" de Santos-AP, São Paulo-AP saem)

### 2008

- jogo anulado fica de fora (1): Macapá 1-1 Santos — Macapá 1-1 Santos de 12/05/2008, cancelado (Futebol Nacional, como o Ypiranga 0-0 Santos que a página dá como anulado): a 1ª fase é em turno único e a página traz outro Macapá x Santos (5-2, 20/06); a tabela da página conta 9 jogos de cada clube
- jogo anulado ou cancelado fica de fora: Ypiranga 0-0 Santos (2008-05-08) [annulled]
- 5 datas corrigidas (datas_corrigidas.csv; ex.: São José-AP x Cristal 2008-04-24 -> 2008-04-21, Futebol Nacional e Bola n@ Área (BRAP1-005))
- 3 placares corrigidos (placares_corrigidos.csv, Futebol Nacional e Bola n@ Área; com os três, as linhas da tabela da página que não fechavam fecham (BRAP1-002; a página não dá os autores))

### 2009

- sem ocorrências

### 2010

- jogos do Futebol Nacional (20): a RSSSF Brasil parou a página no começo do campeonato (1 jogo com placar); o Futebol Nacional tem 20 (D-60)

### 2011

- 2 datas corrigidas (datas_corrigidas.csv; ex.: São Paulo-AP x São José-AP 2011-07-30 -> 2011-07-31, Futebol Nacional e Bola n@ Área (os dois com o mando do São José; BRAP1-005))

### 2012

- jogos do Futebol Nacional (45): a RSSSF Brasil parou a página em julho (35 jogos com placar); o Futebol Nacional tem 44 (80%; D-60)

### 2013

- tabela publicada x jogos — Fase final / -: Trem tabela [12, 7, 1, 4, 18, 13] jogos [13, 7, 2, 4, 19, 14] — a tabela conta 12 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase final / -: Santos-AP tabela [14, 6, 4, 4, 21, 14] jogos [15, 6, 5, 4, 22, 15] — a tabela conta 14 jogos e as fontes trazem 15
- tabela publicada x jogos — Fase final / -: Macapá tabela [14, 6, 4, 4, 21, 18] jogos [15, 6, 5, 4, 22, 19] — a tabela conta 14 jogos e as fontes trazem 15
- tabela publicada x jogos — Fase final / -: Independente-AP tabela [12, 5, 2, 5, 16, 20] jogos [13, 5, 3, 5, 17, 21] — a tabela conta 12 jogos e as fontes trazem 13
- mando invertido no ogol — RSSSF Santos-AP 2-0 Macapá, ogol Macapá 0-2 Santos-AP (2013-10-11); fica a RSSSF
- mando invertido no ogol — RSSSF Macapá 2-2 Santos-AP, ogol Santos-AP 2-2 Macapá (2013-10-13); fica a RSSSF
- placar diferente no ogol — Independente-AP x Macapá (2013-09-28): RSSSF 1-2, ogol 1-1; fica o da RSSSF
- 2 datas corrigidas (datas_corrigidas.csv; ex.: Santos-AP x Macapá 2013-10-11 -> 2013-10-10, Futebol Nacional e Bola n@ Área (BRAP1-005))

### 2014

- mando invertido no ogol — RSSSF Santos-AP 1-1 Santana, ogol Santana 1-1 Santos-AP (2014-04-17); fica a RSSSF
- mando invertido no ogol — RSSSF Santana 1-2 São Paulo-AP, ogol São Paulo-AP 2-1 Santana (2014-04-19); fica a RSSSF
- mando invertido no ogol — RSSSF Santos-AP 1-0 Macapá, ogol Macapá 0-1 Santos-AP (2014-05-08); fica a RSSSF
- placar diferente no ogol — Santana x Santos-AP (2014-05-03): RSSSF 0-1, ogol 1-0; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santana 0-0 Macapá: RSSSF 2014-04-12, ogol 2014-03-12; fica a da RSSSF

### 2015

- tabela publicada x jogos — Primeira fase / -: Ypiranga-AP tabela [8, 6, 1, 1, 15, 9] jogos [8, 6, 1, 1, 15, 6] — placar diverge entre RSSSF e ogol em Ypiranga-AP x Macapá (None-None x 0-3) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Macapá tabela [8, 3, 2, 3, 11, 8] jogos [8, 3, 2, 3, 8, 8] — placar diverge entre RSSSF e ogol em Ypiranga-AP x Macapá (None-None x 0-3) e nenhuma das versões fecha com a tabela; fica a RSSSF

### 2016

- 3 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Santos-AP 1-1 Macapá: RSSSF 2016-08-22, ogol 2016-08-26; fica a da RSSSF

### 2017

- sem ocorrências

### 2018

- sem ocorrências

### 2019

- sem ocorrências

### 2020

- sem ocorrências

### 2021

- jogos do Futebol Nacional (27): a RSSSF Brasil só traz a tabela na página, sem resultados; o Futebol Nacional tem 29 jogos com placar, 2 deles cancelados (entram 27; D-60)
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Santos - Ypiranga (2021-09-08) [Cancelado] [Suspenso pelo TJD devido ao recurso impetrado pelo Independente]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Ypiranga - Santos (2021-09-13) [Cancelado]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Santos 2-0 Independente (2021-09-14) [Cancelado] [Luciano 03, Fabinho 43] [Independente posteriomente perdeu os pontos novamente e foi eliminado]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Independente 3-4 Santos (2021-09-17) [Cancelado] [Higo Calçoene 18, Ilailson 61, Nenén Apeu 81 | Aldair 02, Luciano (2) 44, 74, Leandrinho 53] [Independente posteriomente perdeu os pontos novamente e foi eliminado]

### 2022

- 1 datas corrigidas (datas_corrigidas.csv; ex.: Macapá x Trem 2022-05-06 -> 2022-05-05, Futebol Nacional e Bola n@ Área (BRAP1-005))

### 2023

- sem ocorrências

### 2024

- jogos do Futebol Nacional (34): a RSSSF Brasil parou a página em março (17 jogos com placar); o Futebol Nacional tem 36 (47%), 3 deles cancelados (entram 33 e um W.O.; D-60)
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Oratório 1-0 Independente (2024-04-12) [Cancelado] [Abuda 74]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Independente 2-2 Oratório (2024-04-18) [Cancelado] [Balão Marabá 21p, Elielton 38 | Abuda 56p, Néverton 83]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Trem 1-1 Santos (2024-04-20) [Cancelado] [Tácio 40 | Dock 45+2]
- rebaixados pela regra escrita na página (os últimos da classificação final): Macapá, São Paulo-AP

### 2025

- jogos do Futebol Nacional (34): a RSSSF Brasil não tem a página (o site responde 404; a lista de campeões vai até 2024); o Futebol Nacional tem 34 jogos

### 2026

- 1 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- rebaixados pelo nome escrito no texto da página: Cristal, Macapá

## Identidade dos clubes

- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.
- Nos anos sem jogos no ogol, o clube é casado pelo nome com o das outras temporadas (importar.NOME_CODIGO e NOME_ANO).
- Clube que o ogol não tem entra pela RSSSF (ou pelo Futebol Nacional), com código "rs-ap1-<nome>". Nunca com o nome
  exato de outro clube.

## O que não deu para coletar

- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).
- **Autores dos gols:** só entram quando a soma bate com o placar.
- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;
  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.
