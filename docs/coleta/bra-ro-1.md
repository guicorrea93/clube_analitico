# Campeonato Rondoniense (1ª divisão) — coleta de dados

Gerado por `python coleta/bra-ro-1/importar.py`. Pacote em `data/coleta/bra-ro-1/pacote/`. Mesmo código do
Sul-Mato-Grossense (`docs/coleta/bra-ms-1.md`, que veio do Sergipano e do Maranhense), com as fontes de Rondônia.

**Temporadas:** 1945 a 2026, 82 edições (escopo aprovado pelo Guilherme em 22/12/2026). 1945-1990 é a era amadora: até
1981, o campeonato da liga de Porto Velho, a lista de campeões rondonienses mais usada (até 1982 não havia estadual
oficial); de 1982 a 1990, o estadual amador (1988 e 1990 entram, decisão do Guilherme; a RSSSF diz "not disputed").
Profissional desde 1991. Ficam de fora os títulos de 1923-1926, o Torneio Territorial e 2027. Nenhum título dividido;
1987 só com o Ferroviário (decisão do Guilherme). Edições sem jogos em nenhuma fonte entram só com campeão e vice (33).

**Fontes:** RSSSF Brasil (`tablesr/ro{ano}.htm`: 1946, 1951, 1954, 1955, 1973, 1975, 1976, 1985, 1986 e 1991-2022:
jogos, fases, datas, autores e tabelas; o site parou de responder em 22/12/2026 e as páginas vieram do Internet Archive,
`rsssfbrasil/origem.json`); ogol (calendário de cada edição e o código de cada clube; jogos de 1991 e de 2007 a 2026);
Futebol Nacional (futebolnacional.com.br; D-60) em 1982-1984, 1987 e 2024-2026 (sem página) e em 2023 (a página tem
menos de 90% dos jogos dele), as datas que faltam em 1999 e 2000, e o resumo da competição (campeão e vice); Wikipédia
em português (artigo "Campeonato Rondoniense de Futebol": campeão e vice).

**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,
fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória
sem gols (decisão D-15). Autores dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db`
ou nos outros pacotes usa o mesmo nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).

| Ano | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|---|
| 1945 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1946 | RSSSF | 4 | 3 (0) | 11 | 7 | 2 / 0 | Ferroviário-RO | RSSSF (classificação geral publicada) |
| 1947 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1948 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1949 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1950 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1951 | RSSSF | 5 | 14 (0) | 79 | 0 | 2 / 0 | Ferroviário-RO | RSSSF (classificação geral publicada) |
| 1952 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1953 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1954 | RSSSF | 5 | 17 (0) | 78 | 0 | 0 / 2 | Moto Clube-RO | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1955 | RSSSF | 6 | 17 (0) | 73 | 7 | 2 / 0 | Ferroviário-RO | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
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
| 1973 | RSSSF | 2 | 1 (0) | 0 | 0 | 0 / 0 | São Domingos-RO | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1974 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1975 | RSSSF | 9 | 65 (0) | 169 | 0 | 2 / 3 | Moto Clube-RO | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1976 | RSSSF | 9 | 56 (0) | 157 | 0 | 4 / 2 | Moto Clube-RO | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1977 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1978 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1979 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1980 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1981 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1982 | RSSSF | 8 | 15 (0) | 41 | 5 | 0 / 0 | Flamengo-RO | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1983 | RSSSF | 8 | 14 (0) | 34 | 0 | 0 / 0 | Flamengo-RO | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1984 | RSSSF | 15 | 28 (0) | 62 | 19 | 0 / 0 | Ypiranga-RO | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1985 | RSSSF | 9 | 64 (0) | 125 | 88 | 0 / 5 | Flamengo-RO | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1986 | RSSSF | 7 | 46 (0) | 113 | 107 | 6 / 0 | Ferroviário-RO | RSSSF (classificação geral publicada) |
| 1987 | RSSSF | 5 | 9 (0) | 25 | 9 | 0 / 0 | Ferroviário-RO | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1988 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1989 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1990 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1991 | RSSSF + ogol | 9 | 74 (74) | 147 | 0 | 1 / 2 | Ji-Paraná | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1992 | RSSSF | 11 | 109 (0) | 282 | 0 | 4 / 2 | Ji-Paraná | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1993 | RSSSF | 11 | 106 (0) | 249 | 0 | 8 / 2 | SE Ariquemes | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1994 | RSSSF | 7 | 53 (0) | 104 | 0 | 3 / 2 | SE Ariquemes | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1995 | RSSSF | 7 | 53 (0) | 133 | 0 | 1 / 2 | Ji-Paraná | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1996 | RSSSF | 5 | 18 (0) | 43 | 0 | 1 / 2 | Ji-Paraná | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1997 | RSSSF | 6 | 18 (0) | 51 | 0 | 2 / 0 | Ji-Paraná | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1998 | RSSSF | 4 | 13 (0) | 44 | 0 | 2 / 0 | Ji-Paraná | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1999 | RSSSF | 9 | 38 (0) | 107 | 0 | 1 / 1 | Ji-Paraná | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2000 | RSSSF | 11 | 56 (0) | 206 | 0 | 2 / 0 | Guajará | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2001 | RSSSF | 8 | 38 (0) | 108 | 0 | 2 / 1 | Ji-Paraná | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2002 | RSSSF | 6 | 44 (0) | 128 | 0 | 2 / 0 | CFA | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2003 | RSSSF + ogol | 9 | 38 (2) | 137 | 88 | 1 / 1 | União Cacoalense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2004 | RSSSF | 8 | 38 (0) | 137 | 0 | 2 / 1 | União Cacoalense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2005 | RSSSF | 7 | 47 (0) | 169 | 163 | 0 / 1 | Vilhena | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2006 | RSSSF | 7 | 48 (0) | 177 | 21 | 0 / 1 | Ulbra-RO | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2007 | RSSSF + ogol | 7 | 48 (48) | 152 | 0 | 3 / 0 | Ulbra-RO | RSSSF (classificação geral publicada) |
| 2008 | RSSSF + ogol | 8 | 62 (62) | 164 | 0 | 3 / 0 | Ulbra-RO | RSSSF (classificação geral publicada) |
| 2009 | RSSSF + ogol | 8 | 62 (62) | 255 | 0 | 3 / 0 | Vilhena | RSSSF (classificação geral publicada) |
| 2010 | RSSSF + ogol | 8 | 62 (62) | 224 | 147 | 0 / 2 | Vilhena | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2011 | RSSSF + ogol | 6 | 36 (36) | 93 | 0 | 3 / 0 | Espigão | RSSSF (classificação geral publicada) |
| 2012 | RSSSF + ogol | 8 | 62 (62) | 196 | 0 | 0 / 3 | Ji-Paraná | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2013 | RSSSF + ogol | 7 | 48 (48) | 139 | 0 | 3 / 0 | Vilhena | RSSSF (classificação geral publicada) |
| 2014 | RSSSF + ogol | 7 | 48 (48) | 137 | 137 | 1 / 0 | Vilhena | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2015 | RSSSF + ogol | 5 | 26 (26) | 66 | 66 | 5 / 0 | Genus | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2016 | RSSSF + ogol | 8 | 60 (59) | 168 | 145 | 3 / 1 | Rondoniense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2017 | RSSSF + ogol | 8 | 62 (62) | 156 | 131 | 5 / 0 | Real Ariquemes | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2018 | RSSSF + ogol | 8 | 62 (62) | 163 | 161 | 4 / 1 | Real Ariquemes | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2019 | RSSSF + ogol | 10 | 46 (46) | 127 | 125 | 5 / 0 | Vilhenense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2020 | RSSSF + ogol | 11 | 52 (56) | 86 | 78 | 3 / 2 | Gazin Porto Velho EC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2021 | RSSSF + ogol | 8 | 30 (30) | 64 | 64 | 1 / 2 | Gazin Porto Velho EC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2022 | RSSSF + ogol | 6 | 23 (23) | 66 | 62 | 4 / 1 | Real Ariquemes | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2023 | RSSSF + ogol | 8 | 36 (36) | 68 | 68 | 0 / 0 | Gazin Porto Velho EC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2024 | RSSSF + ogol | 6 | 36 (36) | 81 | 81 | 4 / 0 | Gazin Porto Velho EC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2025 | RSSSF + ogol | 7 | 48 (48) | 112 | 108 | 0 / 0 | Gazin Porto Velho EC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2026 | RSSSF + ogol | 7 | 48 (48) | 114 | 110 | 4 / 0 | Guaporé | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |

## Conferência e correções, ano a ano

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

- tabela publicada x jogos — Fase única / -: Ferroviário-RO tabela [8, 6, 0, 2, 26, 6] jogos [7, 6, 0, 1, 26, 6] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase única / -: Ypiranga-RO tabela [7, 4, 1, 2, 22, 14] jogos [6, 3, 1, 2, 22, 14] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase única / -: Ferroviário-RO tabela [8, 6, 0, 2, 26, 6] jogos [7, 6, 0, 1, 26, 6] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase única / -: Ypiranga-RO tabela [7, 4, 1, 2, 22, 14] jogos [6, 3, 1, 2, 22, 14] — a tabela conta 7 jogos e as fontes trazem 6

### 1955

- campeão pela lista oficial, Ferroviário-RO; o 1º pela soma dos jogos da última fase é Moto Clube-RO (desempate, jogo extra ou pontos tirados fora de campo)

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

- campeão pela lista oficial, São Domingos-RO; o 1º pela soma dos jogos da última fase é ? (desempate, jogo extra ou pontos tirados fora de campo)

### 1974

- sem ocorrências

### 1975

- tabela publicada x jogos — 2º Turno / -: Flamengo-RO tabela [6, 4, 2, 0, 15, 4] jogos [6, 4, 2, 0, 13, 4] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Moto Clube-RO tabela [7, 4, 3, 0, 11, 5] jogos [7, 4, 3, 0, 10, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: Ypiranga-RO tabela [6, 3, 2, 1, 8, 4] jogos [7, 4, 2, 1, 8, 4] — a tabela conta 6 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno / -: Botafogo-RO tabela [5, 1, 2, 2, 5, 6] jogos [5, 1, 2, 2, 5, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: São Domingos-RO tabela [6, 1, 0, 5, 5, 12] jogos [6, 1, 0, 5, 5, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 2º Turno / -: EC Rondônia tabela [6, 0, 2, 4, 2, 13] jogos [6, 0, 2, 4, 2, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Moto Clube-RO tabela [19, 10, 9, 0, 31, 15] jogos [19, 10, 9, 0, 30, 15] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Ypiranga-RO tabela [16, 5, 7, 4, 18, 13] jogos [17, 6, 7, 4, 18, 13] — a tabela conta 16 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase final / -: Botafogo-RO tabela [13, 4, 6, 3, 19, 14] jogos [13, 4, 6, 3, 19, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: São Domingos-RO tabela [14, 3, 4, 7, 18, 24] jogos [14, 3, 4, 7, 18, 23] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: EC Rondônia tabela [14, 1, 3, 10, 7, 40] jogos [14, 1, 3, 10, 7, 39] — há jogo do clube sem conferência no ogol
- jogo anulado ou cancelado fica de fora: Ferroviário 1-1 Cruzeiro (1975-05-21) [annulled: ambos os clubes escalaram jogadores irregulares]
- jogo anulado ou cancelado fica de fora: Vasco da Gama 0-1 Flamengo (1975-10-01) [W.O. awarded 0-1 to Flamengo, later annulled]

### 1976

- tabela publicada x jogos — 3º Turno / -: Ypiranga-RO tabela [5, 4, 1, 0, 10, 2] jogos [6, 5, 1, 0, 12, 3] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — 3º Turno / -: Ferroviário-RO tabela [5, 2, 3, 0, 4, 1] jogos [6, 2, 3, 1, 5, 3] — a tabela conta 5 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: Ypiranga-RO tabela [16, 8, 4, 4, 28, 15] jogos [17, 9, 4, 4, 30, 16] — a tabela conta 16 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase final / -: Ferroviário-RO tabela [14, 7, 4, 3, 19, 6] jogos [15, 7, 4, 4, 20, 8] — a tabela conta 14 jogos e as fontes trazem 15
- jogo anulado ou cancelado fica de fora: Rondônia 3-0 Vasco da Gama (1976-06-24) [annulled: o Rondônia escalou Cristóvão de forma irregular]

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

- jogos do Futebol Nacional (15): a RSSSF Brasil não tem a página; o Futebol Nacional tem 15 jogos com placar (completude de 65%)

### 1983

- jogos do Futebol Nacional (16): a RSSSF Brasil não tem a página; o Futebol Nacional tem 14 jogos com placar (completude de 52%)

### 1984

- jogos do Futebol Nacional (37): a RSSSF Brasil não tem a página; o Futebol Nacional tem 26 jogos com placar (completude de 51%)
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Canarinho
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): GESA
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Paulista
- nome do Futebol Nacional sem clube no ogol (jogos dele ficam de fora): Pérola do Mamoré
- Canarinho — clube que o ogol não tem; entra só pelo Futebol Nacional
- GESA — clube que o ogol não tem; entra só pelo Futebol Nacional
- Paulista — clube que o ogol não tem; entra só pelo Futebol Nacional
- Pérola do Mamoré — clube que o ogol não tem; entra só pelo Futebol Nacional

### 1985

- tabela publicada x jogos — Primeira fase / -: Corinthians (Cacoal) tabela [7, 2, 3, 2, 8, 9] jogos [7, 2, 3, 2, 9, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Vera Cruz (Ji-Paraná) tabela [7, 1, 2, 4, 4, 8] jogos [7, 1, 2, 4, 5, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Corinthians (Cacoal) tabela [7, 2, 3, 2, 8, 9] jogos [7, 2, 3, 2, 9, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Vera Cruz (Ji-Paraná) tabela [7, 1, 2, 4, 4, 8] jogos [7, 1, 2, 4, 5, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Flamengo-RO tabela [8, 6, 1, 1, 14, 6] jogos [8, 6, 1, 1, 13, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Vera Cruz (Ji-Paraná) tabela [8, 3, 1, 4, 5, 4] jogos [8, 3, 1, 4, 4, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Corinthians (Cacoal) tabela [7, 1, 2, 4, 1, 7] jogos [6, 1, 2, 3, 1, 7] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: CAV tabela [8, 2, 0, 6, 0, 5] jogos [7, 1, 0, 6, 0, 5] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — Segunda fase / -: Flamengo-RO tabela [8, 6, 1, 1, 14, 6] jogos [8, 6, 1, 1, 13, 5] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Vera Cruz (Ji-Paraná) tabela [8, 3, 1, 4, 5, 4] jogos [8, 3, 1, 4, 4, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: Corinthians (Cacoal) tabela [7, 1, 2, 4, 1, 7] jogos [6, 1, 2, 3, 1, 7] — a tabela conta 7 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / -: CAV tabela [8, 2, 0, 6, 0, 5] jogos [7, 1, 0, 6, 0, 5] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase final / -: Flamengo-RO tabela [16, 13, 2, 1, 34, 12] jogos [16, 13, 2, 1, 33, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Corinthians (Cacoal) tabela [14, 3, 5, 6, 9, 16] jogos [13, 3, 5, 5, 10, 17] — a tabela conta 14 jogos e as fontes trazem 13
- tabela publicada x jogos — Fase final / -: CAV tabela [15, 4, 1, 10, 9, 12] jogos [14, 3, 1, 10, 9, 12] — a tabela conta 15 jogos e as fontes trazem 14

### 1986

- sem ocorrências

### 1987

- jogos do Futebol Nacional (12): a RSSSF Brasil não tem a página; o Futebol Nacional tem 9 jogos com placar, de 12 registrados (completude de 66%; decisão do Guilherme: entram os 9)

### 1988

- sem ocorrências

### 1989

- sem ocorrências

### 1990

- sem ocorrências

### 1991

- tabela publicada x jogos — Primeira fase / -: Operário-RO tabela [8, 3, 3, 2, 11, 9] jogos [8, 2, 4, 2, 11, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Ji-Paraná tabela [8, 2, 3, 3, 5, 7] jogos [8, 2, 4, 2, 6, 7] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Ji-Paraná tabela [18, 8, 7, 3, 16, 10] jogos [18, 8, 8, 2, 17, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Operário-RO tabela [16, 6, 6, 4, 17, 18] jogos [16, 5, 7, 4, 17, 19] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- placar diferente no ogol — Ferroviário-RO x Flamengo-RO (1991-09-29): RSSSF 2-0, ogol 0-2; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 1 jogos (ex.: Flamengo-RO x Pinheiros-RO, ogol 1991-10-03); fica a do ogol

### 1992

- tabela publicada x jogos — 2º Turno / Grupo Azul: Colorado (Pimenta Bueno) tabela [10, 4, 1, 5, 11, 13] jogos [9, 3, 1, 5, 11, 13] — a tabela conta 10 jogos e as fontes trazem 9
- tabela publicada x jogos — 2º Turno / Grupo Azul: União Cacoalense tabela [10, 4, 1, 5, 10, 13] jogos [9, 3, 1, 5, 10, 13] — a tabela conta 10 jogos e as fontes trazem 9
- tabela publicada x jogos — 2º Turno / Grupo Azul: Operário-RO tabela [10, 3, 2, 5, 10, 15] jogos [8, 2, 2, 4, 10, 15] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — 2º Turno / Grupo Azul: Pinheiros-RO tabela [10, 2, 2, 6, 5, 9] jogos [8, 2, 2, 4, 5, 9] — a tabela conta 10 jogos e as fontes trazem 8
- tabela publicada x jogos — Fase final / -: União Cacoalense tabela [22, 8, 6, 8, 20, 26] jogos [21, 7, 6, 8, 20, 26] — a tabela conta 22 jogos e as fontes trazem 21
- tabela publicada x jogos — Fase final / -: Pinheiros-RO tabela [20, 5, 7, 8, 17, 19] jogos [18, 5, 7, 6, 17, 19] — a tabela conta 20 jogos e as fontes trazem 18
- tabela publicada x jogos — Fase final / -: Colorado (Pimenta Bueno) tabela [20, 6, 4, 10, 23, 26] jogos [19, 5, 4, 10, 23, 26] — a tabela conta 20 jogos e as fontes trazem 19
- tabela publicada x jogos — Fase final / -: Operário-RO tabela [20, 3, 5, 12, 15, 37] jogos [18, 2, 5, 11, 15, 37] — a tabela conta 20 jogos e as fontes trazem 18
- vice pela Wikipédia: Grêmio (Espigão do Oeste) (Grêmio (Espigão do Oeste): Wikipédia e Futebol Nacional ("Grêmio Esportivo"); o 2º da soma dos jogos é o VEC)

### 1993

- tabela publicada x jogos — 2º Turno - Segunda fase / Grupo Principal: Pimentense tabela [8, 4, 2, 2, 12, 10] jogos [7, 3, 2, 2, 12, 10] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — 2º Turno - Segunda fase / Grupo Principal: Vilhena tabela [8, 0, 1, 7, 2, 17] jogos [7, 0, 1, 6, 2, 17] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase final / -: Pimentense tabela [20, 9, 5, 6, 29, 21] jogos [19, 8, 5, 6, 29, 21] — a tabela conta 20 jogos e as fontes trazem 19
- tabela publicada x jogos — Fase final / -: Vilhena tabela [18, 8, 2, 8, 29, 26] jogos [17, 8, 2, 7, 29, 26] — a tabela conta 18 jogos e as fontes trazem 17
- campeão pela lista oficial, SE Ariquemes; o 1º pela soma dos jogos da última fase é Porto Velho FC (desempate, jogo extra ou pontos tirados fora de campo)
- vice pela Wikipédia: Porto Velho FC (Porto Velho FC: Wikipédia e Futebol Nacional; o 2º da soma dos jogos é o Grêmio)

### 1994

- tabela publicada x jogos — Fase final / -: Flamengo-RO tabela [6, 2, 2, 2, 4, 6] jogos [5, 1, 2, 2, 4, 6] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase final / -: Pimentense tabela [6, 0, 2, 4, 0, 10] jogos [5, 0, 2, 3, 0, 10] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase final / -: Flamengo-RO tabela [18, 9, 4, 5, 19, 16] jogos [17, 8, 4, 5, 19, 16] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase final / -: Pimentense tabela [18, 6, 3, 9, 11, 22] jogos [17, 6, 3, 8, 11, 22] — a tabela conta 18 jogos e as fontes trazem 17

### 1995

- tabela publicada x jogos — Fase final / -: SE Ariquemes tabela [6, 3, 2, 1, 8, 6] jogos [5, 2, 2, 1, 8, 6] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase final / -: Jaru FC tabela [6, 0, 1, 5, 4, 14] jogos [5, 0, 1, 4, 4, 14] — a tabela conta 6 jogos e as fontes trazem 5
- tabela publicada x jogos — Fase final / -: SE Ariquemes tabela [18, 8, 5, 5, 21, 18] jogos [17, 7, 5, 5, 21, 18] — a tabela conta 18 jogos e as fontes trazem 17
- tabela publicada x jogos — Fase final / -: Jaru FC tabela [18, 4, 5, 9, 12, 23] jogos [17, 4, 5, 8, 12, 23] — a tabela conta 18 jogos e as fontes trazem 17
- 6 jogos do Esportiva ficam de fora: a Sociedade Esportiva Rondoniense foi desclassificada depois de não comparecer ao 2º jogo contra o Jaru, e todos os seus jogos foram anulados (nota da página; a tabela não os conta)

### 1996

- tabela publicada x jogos — Segunda fase / -: Grêmio (Espigão do Oeste) tabela [4, 2, 0, 2, 5, 4] jogos [3, 2, 0, 1, 5, 4] — a tabela conta 4 jogos e as fontes trazem 3
- tabela publicada x jogos — Segunda fase / -: Ariquemes AC tabela [4, 2, 0, 2, 0, 2] jogos [2, 0, 0, 2, 0, 2] — a tabela conta 4 jogos e as fontes trazem 2
- tabela publicada x jogos — Segunda fase / -: União Cacoalense tabela [4, 0, 1, 3, 3, 6] jogos [3, 0, 1, 2, 3, 6] — a tabela conta 4 jogos e as fontes trazem 3
- tabela publicada x jogos — Fase final / -: Grêmio (Espigão do Oeste) tabela [8, 3, 1, 4, 9, 8] jogos [7, 3, 1, 3, 9, 8] — a tabela conta 8 jogos e as fontes trazem 7
- tabela publicada x jogos — Fase final / -: Ariquemes AC tabela [8, 2, 3, 3, 2, 5] jogos [6, 0, 3, 3, 2, 5] — a tabela conta 8 jogos e as fontes trazem 6
- tabela publicada x jogos — Fase final / -: União Cacoalense tabela [8, 1, 2, 5, 9, 16] jogos [7, 1, 2, 4, 9, 16] — a tabela conta 8 jogos e as fontes trazem 7
- vice pela Wikipédia: Cruzeiro-RO (Cruzeiro: Wikipédia e a classificação final da página da RSSSF (o Futebol Nacional dá o Ariquemes AC); o 2º da soma dos jogos é o Grêmio)

### 1997

- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Ji-Paraná

### 1998

- sem ocorrências

### 1999

- tabela publicada x jogos — Primeira fase / Grupo B: Ji-Paraná tabela [8, 5, 3, 0, 11, 1] jogos [8, 4, 4, 0, 11, 1] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo B: União Cacoalense tabela [8, 0, 3, 5, 5, 19] jogos [8, 0, 4, 4, 5, 19] — há jogo do clube sem conferência no ogol
- 1 datas corrigidas (datas_corrigidas.csv; ex.: Ji-Paraná x Cruzeiro-RO 1999-10-14 -> 1999-10-17, Futebol Nacional (17/10/1999); a página dá os dois jogos da semifinal na mesma linha de data (14/10))
- 2 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 2000

- 21 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)
- 29 jogos continuam sem data (o Futebol Nacional não tem o mesmo placar); ex.: Guajará 7-0 Shallon

### 2001

- tabela publicada x jogos — Primeira fase / Grupo A: Guajará tabela [6, 1, 2, 3, 5, 8] jogos [6, 1, 2, 3, 5, 7] — há jogo do clube sem conferência no ogol
- 1 tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência
- vencedor da final pelos jogos (União Cacoalense) diferente do campeão oficial (Ji-Paraná); fica o oficial

### 2002

- jogo do ogol ignorado — final no ogol (só as finais no calendário) casava com o jogo da fase final de 23/06 ou 05/06; a página da RSSSF traz as duas finais
- jogo do ogol ignorado — final no ogol (só as finais no calendário) casava com o jogo da fase final de 23/06 ou 05/06; a página da RSSSF traz as duas finais

### 2003

- tabela publicada x jogos — Primeira fase / Grupo A: CFA tabela [8, 7, 1, 0, 39, 10] jogos [7, 6, 1, 0, 36, 10] — a tabela conta 8 jogos e as fontes trazem 7
- só na RSSSF (não achado no ogol): Guajará 1-0 Cruzeiro-RO (2003-03-30)
- só na RSSSF (não achado no ogol): CFA 4-1 Shallon (2003-03-30)
- só na RSSSF (não achado no ogol): Genus 2-2 Shallon (2003-04-02)
- só na RSSSF (não achado no ogol): CFA 6-0 Cruzeiro-RO (2003-04-06)
- só na RSSSF (não achado no ogol): Guajará 1-0 Genus (2003-04-06)
- só na RSSSF (não achado no ogol): CFA 7-4 Guajará (2003-04-09)
- só na RSSSF (não achado no ogol): Cruzeiro-RO 2-1 Shallon (2003-04-14)
- só na RSSSF (não achado no ogol): Cruzeiro-RO 2-1 Genus (2003-04-17)
- só na RSSSF (não achado no ogol): Guajará 3-0 Shallon (2003-04-19)
- só na RSSSF (não achado no ogol): Shallon 1-4 Genus (2003-04-26)
- só na RSSSF (não achado no ogol): CFA 7-1 Shallon (2003-04-29)
- só na RSSSF (não achado no ogol): Cruzeiro-RO 3-1 Guajará (2003-05-01)
- só na RSSSF (não achado no ogol): Genus 1-3 Guajará (2003-05-06)
- só na RSSSF (não achado no ogol): Cruzeiro-RO 1-1 Shallon (2003-05-08)
- só na RSSSF (não achado no ogol): Guajará 3-3 CFA (2003-05-10)
- só na RSSSF (não achado no ogol): Genus 3-1 Cruzeiro-RO (2003-05-10)
- só na RSSSF (não achado no ogol): Cruzeiro-RO 0-6 CFA (2003-05-13)
- só na RSSSF (não achado no ogol): CFA 3-1 Genus (2003-05-17)
- só na RSSSF (não achado no ogol): Shallon 2-1 Guajará (2003-05-17)
- só na RSSSF (não achado no ogol): Genus 0-3 Ji-Paraná (2003-05-17)
- só na RSSSF (não achado no ogol): União Cacoalense 3-1 Vilhena (2003-03-29)
- só na RSSSF (não achado no ogol): Ji-Paraná 3-0 Pinheiros-RO (2003-03-30)
- só na RSSSF (não achado no ogol): Vilhena 1-0 Ji-Paraná (2003-04-06)
- só na RSSSF (não achado no ogol): Pinheiros-RO 0-5 União Cacoalense (2003-04-06)
- só na RSSSF (não achado no ogol): Pinheiros-RO 2-0 Vilhena (2003-04-14)
- só na RSSSF (não achado no ogol): Ji-Paraná 2-1 União Cacoalense (2003-04-20)
- só na RSSSF (não achado no ogol): Pinheiros-RO 0-1 Ji-Paraná (2003-04-26)
- só na RSSSF (não achado no ogol): Vilhena 1-1 União Cacoalense (2003-04-27)
- só na RSSSF (não achado no ogol): Pinheiros-RO 1-3 União Cacoalense (2003-05-03)
- só na RSSSF (não achado no ogol): União Cacoalense 1-0 Ji-Paraná (2003-05-10)
- só na RSSSF (não achado no ogol): Vilhena 1-0 Pinheiros-RO (2003-05-10)
- só na RSSSF (não achado no ogol): Ji-Paraná 2-0 Vilhena (2003-05-25)
- só na RSSSF (não achado no ogol): Guajará 1-0 União Cacoalense (2003-05-25)
- só na RSSSF (não achado no ogol): Ji-Paraná 3-3 CFA (2003-06-01)
- só na RSSSF (não achado no ogol): União Cacoalense 5-1 Guajará (2003-06-01)
- só na RSSSF (não achado no ogol): CFA 1-1 Ji-Paraná (2003-06-06)

### 2004

- tabela publicada x jogos — Primeira fase / Grupo A: Genus tabela [6, 3, 2, 1, 14, 7] jogos [6, 3, 2, 1, 14, 6] — há jogo do clube sem conferência no ogol
- jogo do ogol ignorado — final no ogol (só as finais no calendário) casava com o jogo da 1ª fase de 09/05; a página da RSSSF traz as duas finais
- jogo do ogol ignorado — final no ogol (só as finais no calendário) casava com o jogo da 1ª fase de 09/05; a página da RSSSF traz as duas finais

### 2005

- tabela publicada x jogos — Primeira fase / -: Ji-Paraná tabela [12, 7, 3, 2, 33, 9] jogos [11, 7, 2, 2, 32, 9] — a tabela conta 12 jogos e as fontes trazem 11
- tabela publicada x jogos — Primeira fase / -: Pimentense tabela [12, 2, 2, 8, 9, 23] jogos [10, 2, 1, 7, 8, 22] — a tabela conta 12 jogos e as fontes trazem 10
- tabela publicada x jogos — Primeira fase / -: Cruzeiro-RO tabela [12, 2, 1, 9, 6, 45] jogos [11, 1, 1, 9, 6, 45] — a tabela conta 12 jogos e as fontes trazem 11

### 2006

- tabela publicada x jogos — Primeira fase / -: Vilhena tabela [12, 7, 2, 3, 24, 13] jogos [12, 7, 2, 3, 25, 13] — há jogo do clube sem conferência no ogol
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Ulbra-RO

### 2007

- placar diferente no ogol — Jaruense x Ji-Paraná (2007-03-18): RSSSF 0-0, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — Jaruense x Pimentense (2007-04-19): RSSSF 6-1, ogol 3-0; fica o da RSSSF
- placar diferente no ogol — União Cacoalense x Genus (2007-04-19): RSSSF 4-1, ogol 4-0; fica o da RSSSF
- placar diferente no ogol — Ulbra-RO x Jaruense (2007-06-03): RSSSF 3-2, ogol 5-3; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 1 jogos (ex.: Ulbra-RO x Vilhena, ogol 2007-04-20); fica a do ogol
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Ulbra-RO

### 2008

- placar diferente no ogol — Vilhena x União Cacoalense (2008-04-06): RSSSF 3-0, ogol 2-0; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 1 jogos (ex.: Genus x União Cacoalense, ogol 2008-05-15); fica a do ogol

### 2009

- placar diferente no ogol — Rolim de Moura x Pimentense (2009-04-09): RSSSF 3-1, ogol 2-1; fica o da RSSSF
- placar diferente no ogol — Shallon x Pimentense (2009-04-12): RSSSF 10-0, ogol 6-0; fica o da RSSSF

### 2010

- tabela publicada x jogos — Primeira fase / -: Vilhena tabela [14, 9, 5, 0, 37, 8] jogos [14, 9, 5, 0, 34, 8] — placar diverge entre RSSSF e ogol em Vilhena x Shallon (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Shallon tabela [14, 3, 2, 9, 20, 27] jogos [14, 3, 2, 9, 20, 24] — placar diverge entre RSSSF e ogol em Vilhena x Shallon (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Vilhena tabela [18, 11, 6, 1, 44, 13] jogos [18, 11, 6, 1, 41, 13] — placar diverge entre RSSSF e ogol em Vilhena x Shallon (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Shallon tabela [14, 3, 2, 9, 20, 27] jogos [14, 3, 2, 9, 20, 24] — placar diverge entre RSSSF e ogol em Vilhena x Shallon (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- placar diferente no ogol — Rolim de Moura x Ariquemes (2010-05-23): RSSSF 2-2, ogol 3-3; fica o da RSSSF

### 2011

- placar diferente no ogol — Genus x Rolim de Moura (2011-04-30): RSSSF 4-2, ogol 4-1; fica o da RSSSF
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Espigão

### 2012

- tabela publicada x jogos — Primeira fase / -: Vilhena tabela [14, 9, 4, 1, 26, 7] jogos [14, 9, 4, 1, 23, 7] — placar diverge entre RSSSF e ogol em Vilhena x Rolim de Moura (2-0 x 2-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Ji-Paraná tabela [14, 6, 5, 3, 26, 18] jogos [14, 6, 5, 3, 23, 18] — placar diverge entre RSSSF e ogol em União Cacoalense x Ji-Paraná (None-None x 0-3) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Genus tabela [14, 5, 4, 5, 23, 17] jogos [14, 5, 4, 5, 20, 17] — placar diverge entre RSSSF e ogol em Genus x Rolim de Moura (4-0 x 3-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Moto Clube-RO tabela [14, 5, 3, 6, 28, 24] jogos [14, 5, 3, 6, 25, 24] — placar diverge entre RSSSF e ogol em União Cacoalense x Moto Clube-RO (None-None x 0-3) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: União Cacoalense tabela [14, 1, 0, 13, 7, 53] jogos [14, 1, 0, 13, 7, 41] — placar diverge entre RSSSF e ogol em União Cacoalense x Rolim de Moura (2-1 x 2-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Vilhena tabela [14, 9, 4, 1, 26, 7] jogos [14, 9, 4, 1, 23, 7] — placar diverge entre RSSSF e ogol em Vilhena x Rolim de Moura (2-0 x 2-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Ji-Paraná tabela [14, 6, 5, 3, 26, 18] jogos [14, 6, 5, 3, 23, 18] — placar diverge entre RSSSF e ogol em União Cacoalense x Ji-Paraná (None-None x 0-3) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Genus tabela [14, 5, 4, 5, 23, 17] jogos [14, 5, 4, 5, 20, 17] — placar diverge entre RSSSF e ogol em Genus x Rolim de Moura (4-0 x 3-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Moto Clube-RO tabela [14, 5, 3, 6, 28, 24] jogos [14, 5, 3, 6, 25, 24] — placar diverge entre RSSSF e ogol em União Cacoalense x Moto Clube-RO (None-None x 0-3) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: União Cacoalense tabela [14, 1, 0, 13, 7, 53] jogos [14, 1, 0, 13, 7, 41] — placar diverge entre RSSSF e ogol em União Cacoalense x Rolim de Moura (2-1 x 2-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: Ji-Paraná tabela [18, 8, 6, 4, 36, 26] jogos [18, 8, 6, 4, 33, 26] — placar diverge entre RSSSF e ogol em União Cacoalense x Ji-Paraná (None-None x 0-3) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: Vilhena tabela [16, 10, 4, 2, 30, 11] jogos [16, 10, 4, 2, 27, 11] — placar diverge entre RSSSF e ogol em Vilhena x Rolim de Moura (2-0 x 2-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: Genus tabela [14, 5, 4, 5, 23, 17] jogos [14, 5, 4, 5, 20, 17] — placar diverge entre RSSSF e ogol em Genus x Rolim de Moura (4-0 x 3-1) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: Moto Clube-RO tabela [14, 5, 3, 6, 28, 24] jogos [14, 5, 3, 6, 25, 24] — placar diverge entre RSSSF e ogol em União Cacoalense x Moto Clube-RO (None-None x 0-3) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Fase final / -: União Cacoalense tabela [14, 1, 0, 13, 7, 53] jogos [14, 1, 0, 13, 7, 41] — placar diverge entre RSSSF e ogol em União Cacoalense x Rolim de Moura (2-1 x 2-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- placar diferente no ogol — Vilhena x Rolim de Moura (2012-04-01): RSSSF 2-0, ogol 2-1; fica o da RSSSF
- placar diferente no ogol — Rolim de Moura x Espigão (2012-04-15): RSSSF 1-3, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — Genus x Rolim de Moura (2012-04-22): RSSSF 4-0, ogol 3-1; fica o da RSSSF
- placar diferente no ogol — União Cacoalense x Rolim de Moura (2012-04-28): RSSSF 2-1, ogol 2-0; fica o da RSSSF
- placar diferente no ogol — Rolim de Moura x Genus (2012-05-23): RSSSF 2-0, ogol 3-2; fica o da RSSSF

### 2013

- mando invertido no ogol — RSSSF Ariquemes 1-1 Espigão, ogol Espigão 1-1 Ariquemes (2013-04-12); fica a RSSSF
- mando invertido no ogol — RSSSF Rolim de Moura 2-1 Ji-Paraná, ogol Ji-Paraná 1-2 Rolim de Moura (2013-05-06); fica a RSSSF

### 2014

- mando invertido no ogol — RSSSF Ariquemes 1-0 Genus, ogol Genus 0-1 Ariquemes (2014-03-09); fica a RSSSF
- mando invertido no ogol — RSSSF Genus 1-2 Vilhena, ogol Vilhena 2-1 Genus (2014-05-03); fica a RSSSF
- placar diferente no ogol — Vilhena x Genus (2014-03-26): RSSSF 1-0, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Pimentense x Vilhena (2014-03-30): RSSSF 1-1, ogol 5-3; fica o da RSSSF
- placar diferente no ogol — Pimentense x Ariquemes (2014-05-10): RSSSF 2-5, ogol 1-5; fica o da RSSSF

### 2015

- sem ocorrências

### 2016

- tabela publicada x jogos — 2º Turno / -: Rondoniense tabela [7, 4, 3, 0, 17, 2] jogos [7, 4, 3, 0, 14, 2] — placar diverge entre RSSSF e ogol em Rolim de Moura x Rondoniense (None-None x 0-3) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 2º Turno / -: Real Ariquemes tabela [7, 3, 2, 2, 14, 6] jogos [7, 3, 2, 2, 11, 6] — placar diverge entre RSSSF e ogol em Real Ariquemes x Rolim de Moura (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 2º Turno / -: Armazém Morumbi tabela [7, 2, 0, 5, 8, 25] jogos [7, 2, 0, 5, 5, 25] — placar diverge entre RSSSF e ogol em Armazém Morumbi x Rolim de Moura (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — 2º Turno / -: Rolim de Moura tabela [7, 0, 1, 6, 3, 19] jogos [7, 0, 1, 6, 3, 10] — placar diverge entre RSSSF e ogol em Armazém Morumbi x Rolim de Moura (None-None x 3-0) e nenhuma das versões fecha com a tabela; fica a RSSSF
- jogo do ogol ignorado — Genus 2-2 Rondoniense com a data de 23/02: é a 1ª final do 2º turno, de 23/06 (página da RSSSF e Futebol Nacional); entrava em dobro
- placar diferente no ogol — Real Ariquemes x Ji-Paraná (2016-03-26): RSSSF 0-0, ogol 3-1; fica o da RSSSF
- placar diferente no ogol — Rondoniense x Ariquemes (2016-03-26): RSSSF 3-1, ogol 0-0; fica o da RSSSF
- só na RSSSF (não achado no ogol): Genus 2-2 Rondoniense (2016-06-23)

### 2017

- placar diferente no ogol — Guajará x Rondoniense (2017-04-30): RSSSF 1-1, ogol 1-0; fica o da RSSSF

### 2018

- tabela publicada x jogos — Segunda fase / -: Rondoniense tabela [7, 5, 1, 1, 15, 7] jogos [7, 5, 1, 1, 12, 7] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Barcelona-RO tabela [7, 3, 2, 2, 13, 11] jogos [7, 3, 2, 2, 10, 11] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Vilhenense tabela [7, 3, 1, 3, 9, 6] jogos [7, 3, 1, 3, 6, 6] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Segunda fase / -: Vilhena tabela [7, 1, 0, 6, 3, 17] jogos [7, 1, 0, 6, 3, 8] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- data diferente entre RSSSF e ogol (mais de 3 dias) em 3 jogos (ex.: Rondoniense x Ji-Paraná, ogol 2018-04-21); fica a do ogol
- jogo só no ogol, incluído em Second Stage: Guajará 0-0 Vilhenense (2018-04-28)
- só na RSSSF (não achado no ogol): Ji-Paraná 2-3 Guajará (2018-04-18)
- 2 datas corrigidas (datas_corrigidas.csv; ex.: Rondoniense x Ji-Paraná 2018-04-21 -> 2018-04-14, Futebol Nacional (14/04/2018); o ogol dá 21/04, o dia de Genus 0-1 Rondoniense)
- 1 jogo(s) repetido(s) tirado(s) (o mesmo jogo duas vezes)

### 2019

- sem ocorrências

### 2020

- tabela publicada x jogos — Primeira fase / Grupo A: Gazin Porto Velho EC tabela [8, 5, 3, 0, 11, 1] jogos [8, 5, 3, 0, 8, 1] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo A: Real Ariquemes tabela [8, 5, 2, 1, 9, 3] jogos [8, 5, 2, 1, 6, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo A: Genus tabela [8, 3, 1, 4, 11, 11] jogos [8, 3, 1, 4, 5, 8] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo A: Rondoniense tabela [7, 1, 1, 5, 5, 12] jogos [7, 1, 1, 5, 5, 6] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo A: Guajará tabela [7, 1, 1, 5, 3, 12] jogos [7, 1, 1, 5, 3, 9] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: Ji-Paraná tabela [10, 6, 4, 0, 19, 5] jogos [10, 6, 4, 0, 10, 5] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: União Cacoalense tabela [10, 6, 3, 1, 15, 3] jogos [10, 6, 3, 1, 6, 3] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: Vilhenense tabela [8, 4, 2, 2, 8, 7] jogos [8, 4, 2, 2, 8, 4] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: Pimentense tabela [9, 1, 3, 5, 6, 17] jogos [9, 1, 3, 5, 6, 11] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: Barcelona-RO tabela [8, 1, 2, 5, 7, 15] jogos [8, 1, 2, 5, 7, 12] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: Guaporé tabela [9, 1, 2, 6, 7, 15] jogos [9, 1, 2, 6, 7, 9] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- mando invertido no ogol — RSSSF Real Ariquemes 0-0 Gazin Porto Velho EC, ogol Gazin Porto Velho EC 0-0 Real Ariquemes (2020-11-07); fica a RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias) em 7 jogos (ex.: Guajará x Genus, ogol 2020-03-18); fica a do ogol

### 2021

- tabela publicada x jogos — Primeira fase / Grupo A: Rondoniense tabela [6, 2, 1, 3, 7, 7] jogos [6, 2, 1, 3, 8, 7] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo A: Genus tabela [6, 0, 0, 6, 1, 17] jogos [6, 0, 0, 6, 2, 18] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Final / -: Real Ariquemes tabela [10, 7, 2, 1, 13, 2] jogos [10, 7, 2, 1, 14, 3] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Final / -: Rondoniense tabela [6, 2, 1, 3, 7, 7] jogos [6, 2, 1, 3, 8, 7] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Final / -: Genus tabela [6, 0, 0, 6, 2, 17] jogos [6, 0, 0, 6, 2, 18] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Gazin Porto Velho EC

### 2022

- tabela publicada x jogos — 1º Turno / -: Real Ariquemes tabela [5, 0, 4, 1, 0, 10] jogos [11, 6, 3, 2, 15, 9] — a tabela conta 5 jogos e as fontes trazem 11

### 2023

- jogos do Futebol Nacional (36): a página do Futebol Nacional (atualizada em 13/03/2023, só a 1ª fase até a 4ª rodada) tem 12 dos 36 jogos do Futebol Nacional (D-60)

### 2024

- sem ocorrências

### 2025

- jogos do Futebol Nacional (48): a RSSSF Brasil não tem a página (o site responde 404; a lista de campeões vai até 2024); o Futebol Nacional tem 48 jogos

### 2026

- sem ocorrências

## Identidade dos clubes

- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.
- Nos anos sem jogos no ogol, o clube é casado pelo nome com o das outras temporadas (importar.NOME_CODIGO e NOME_ANO).
- Clube que o ogol não tem entra pela RSSSF, com código "rs-ro1-<nome>". Nunca com o nome exato de outro clube.

## O que não deu para coletar

- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).
- **Autores dos gols:** só entram quando a soma bate com o placar.
- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;
  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.
