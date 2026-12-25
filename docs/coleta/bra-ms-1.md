# Campeonato Sul-Mato-Grossense (1ª divisão) — coleta de dados

Gerado por `python coleta/bra-ms-1/importar.py`. Pacote em `data/coleta/bra-ms-1/pacote/`. Mesmo código do Sergipano
(`docs/coleta/bra-se-1.md`, que veio do Maranhense e do Paraibano), com as fontes de Mato Grosso do Sul.

**Temporadas:** 1979 a 2026, 48 edições (escopo aprovado pelo Guilherme em 22/12/2026). O campeonato começa com a divisão
do estado (1979); antes, os clubes de Mato Grosso do Sul jogavam o Mato-Grossense (`bra-mt-1`). Fica de fora 2027.
Nenhum título dividido. Edições sem jogos em nenhuma fonte entram só com campeão e vice (7: 1984, 1986, 1989-1993).

**Fontes:** RSSSF Brasil (`tablesfq/ms{ano}.htm`: 1979-1983, 1985, 1987, 1988 e 1994-2024: jogos, fases, datas, autores
e tabelas; o site estava fora do ar em 22/12/2026 e as páginas vieram do Internet Archive, iguais às do site); ogol (calendário de cada
edição e o código de cada clube; jogos de 2008 a 2026); Futebol Nacional (futebolnacional.com.br; D-60) em 1998, 2020 e
2023 (a página tem menos de 90% dos jogos dele) e em 2025 (sem página), e o resumo da competição (campeão e vice);
Wikipédia em português (artigo "Campeonato Sul-Mato-Grossense de Futebol": campeão e vice).

**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,
fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória
sem gols (decisão D-15). Autores dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db`
ou nos outros pacotes usa o mesmo nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).

| Ano | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|---|
| 1979 | RSSSF | 9 | 45 (0) | 128 | 2 | 5 / 0 | Operário-MS | RSSSF (classificação geral publicada) |
| 1980 | RSSSF | 8 | 68 (0) | 191 | 0 | 3 / 2 | Operário-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1981 | RSSSF | 5 | 32 (0) | 91 | 0 | 8 / 1 | Operário-MS | RSSSF (classificação geral publicada) |
| 1982 | RSSSF | 7 | 56 (0) | 163 | 0 | 7 / 0 | Comercial-MS | RSSSF (classificação geral publicada) |
| 1983 | RSSSF | 7 | 81 (0) | 182 | 5 | 7 / 2 | Operário-MS | RSSSF (classificação geral publicada) |
| 1984 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1985 | RSSSF | 8 | 64 (0) | 152 | 0 | 4 / 1 | Comercial-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1986 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1987 | RSSSF | 8 | 67 (0) | 122 | 0 | 2 / 0 | Comercial-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1988 | RSSSF | 10 | 90 (0) | 150 | 0 | 0 / 1 | Operário-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1989 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1990 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1991 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1992 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1993 |  | 0 | 0 (0) | 0 | 0 | 0 / 0 | ? | - |
| 1994 | RSSSF | 11 | 116 (0) | 283 | 0 | 0 / 2 | Comercial-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1995 | RSSSF | 11 | 98 (0) | 222 | 0 | 3 / 1 | SERC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1996 | RSSSF | 5 | 28 (0) | 77 | 0 | 2 / 0 | Operário-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1997 | RSSSF | 5 | 28 (0) | 69 | 0 | 2 / 0 | Operário-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1998 | RSSSF | 21 | 165 (0) | 475 | 2 | 0 / 0 | Ubiratan | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 1999 | RSSSF | 14 | 95 (0) | 279 | 0 | 0 / 0 | Ubiratan | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2000 | RSSSF | 17 | 94 (0) | 249 | 0 | 1 / 2 | Comercial-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2001 | RSSSF | 16 | 100 (0) | 271 | 0 | 3 / 4 | Comercial-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2002 | RSSSF | 20 | 117 (0) | 376 | 0 | 6 / 2 | CENE | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2003 | RSSSF | 14 | 79 (0) | 228 | 0 | 6 / 0 | SERC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2004 | RSSSF | 10 | 90 (0) | 323 | 233 | 2 / 1 | CENE | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2005 | RSSSF | 8 | 56 (0) | 220 | 99 | 0 / 1 | CENE | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2006 | RSSSF | 10 | 96 (0) | 313 | 0 | 3 / 1 | Coxim | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2007 | RSSSF | 11 | 116 (0) | 416 | 0 | 7 / 3 | Águia Negra | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2008 | RSSSF + ogol | 16 | 178 (178) | 512 | 0 | 12 / 0 | Ivinhema | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2009 | RSSSF + ogol | 18 | 208 (208) | 627 | 227 | 9 / 0 | Naviraiense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2010 | RSSSF + ogol | 18 | 158 (158) | 484 | 4 | 7 / 1 | Comercial-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2011 | RSSSF + ogol | 16 | 126 (126) | 373 | 0 | 6 / 0 | CENE | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2012 | RSSSF + ogol | 14 | 98 (98) | 281 | 0 | 2 / 4 | Águia Negra | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2013 | RSSSF + ogol | 14 | 98 (98) | 312 | 0 | 6 / 0 | CENE | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2014 | RSSSF + ogol | 14 | 98 (96) | 272 | 267 | 3 / 0 | CENE | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2015 | RSSSF + ogol | 12 | 74 (74) | 207 | 207 | 10 / 0 | Comercial-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2016 | RSSSF + ogol | 12 | 74 (74) | 168 | 165 | 8 / 0 | 7 de Setembro-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2017 | RSSSF + ogol | 12 | 76 (76) | 207 | 207 | 10 / 0 | Corumbaense | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2018 | RSSSF + ogol | 10 | 54 (54) | 125 | 121 | 10 / 0 | Operário-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2019 | RSSSF + ogol | 12 | 80 (80) | 216 | 216 | 8 / 0 | Águia Negra | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2020 | RSSSF + ogol | 10 | 59 (59) | 139 | 134 | 0 / 0 | Águia Negra | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2021 | RSSSF + ogol | 10 | 70 (70) | 206 | 0 | 7 / 0 | Costa Rica EC | RSSSF (classificação geral publicada) |
| 2022 | RSSSF + ogol | 10 | 70 (70) | 180 | 0 | 7 / 0 | Operário-MS | RSSSF (classificação geral publicada) |
| 2023 | RSSSF + ogol | 10 | 54 (54) | 135 | 131 | 0 / 0 | Costa Rica EC | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2024 | RSSSF + ogol | 10 | 54 (54) | 134 | 123 | 9 / 0 | Operário-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2025 | RSSSF + ogol | 10 | 55 (55) | 158 | 152 | 0 / 0 | Operário-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2026 | RSSSF + ogol | 10 | 55 (55) | 146 | 140 | 6 / 0 | Operário-MS | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |

## Conferência e correções, ano a ano

### 1979

- sem ocorrências

### 1980

- tabela publicada x jogos — Fase final / -: Operário-MS tabela [6, 5, 1, 0, 17, 2] jogos [6, 5, 1, 0, 16, 2] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: EC Aquidauana tabela [6, 1, 2, 3, 2, 8] jogos [6, 1, 2, 3, 2, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Operário-MS tabela [20, 16, 4, 0, 61, 7] jogos [20, 16, 4, 0, 60, 7] — há jogo do clube sem conferência no ogol
- 3 jogos sem data na RSSSF e no ogol ganharam a data do Futebol Nacional (mesmos clubes e placar)

### 1981

- tabela publicada x jogos — 2º Turno - Final / -: Operário-MS tabela [8, 7, 1, 0, 23, 2] jogos [18, 13, 3, 2, 42, 13] — a tabela conta 8 jogos e as fontes trazem 18
- classificação geral da página: Operário-MS +1 ponto(s) no total (30 pontos com 13 V e 3 E)
- classificação geral da página: Comercial-MS +1 ponto(s) no total (22 pontos com 9 V e 3 E)

### 1982

- Semifinal: Operário-MS +1 ponto(s) (tabela da página: 9 pontos com 3 V e 2 E; punição ou bônus)
- Semifinal: Corumbaense +1 ponto(s) (tabela da página: 8 pontos com 3 V e 1 E; punição ou bônus)

### 1983

- tabela publicada x jogos — 1º Turno - Fase final / -: Operário-MS tabela [6, 4, 1, 1, 12, 4] jogos [6, 4, 1, 1, 14, 2] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Fase final / -: Taveirópolis tabela [6, 0, 1, 5, 3, 14] jogos [6, 0, 1, 5, 1, 16] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Fase final / -: Operário-MS tabela [6, 4, 1, 1, 12, 4] jogos [6, 4, 1, 1, 14, 2] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — 1º Turno - Fase final / -: Taveirópolis tabela [6, 0, 1, 5, 3, 14] jogos [6, 0, 1, 5, 1, 16] — há jogo do clube sem conferência no ogol
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Operário-MS
- classificação geral da página: Operário-MS +1 ponto(s) no total (50 pontos com 20 V e 9 E)

### 1984

- sem ocorrências

### 1985

- tabela publicada x jogos — Fase final / -: Comercial-MS tabela [16, 12, 2, 2, 35, 12] jogos [19, 14, 2, 3, 37, 13] — a tabela conta 16 jogos e as fontes trazem 19
- tabela publicada x jogos — Fase final / -: Operário-MS tabela [16, 10, 3, 3, 26, 9] jogos [20, 12, 3, 5, 29, 11] — a tabela conta 16 jogos e as fontes trazem 20
- tabela publicada x jogos — Fase final / -: Douradense tabela [14, 7, 4, 3, 19, 16] jogos [15, 7, 4, 4, 20, 18] — a tabela conta 14 jogos e as fontes trazem 15
- tabela publicada x jogos — Fase final / -: Ubiratan tabela [15, 7, 2, 6, 15, 15] jogos [17, 8, 2, 7, 17, 18] — a tabela conta 15 jogos e as fontes trazem 17

### 1986

- sem ocorrências

### 1987

- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Comercial-MS

### 1988

- tabela publicada x jogos — 2º Turno / -: EASA tabela [17, 5, 4, 8, 12, 16] jogos [15, 4, 3, 8, 12, 16] — a tabela conta 17 jogos e as fontes trazem 15
- tabela publicada x jogos — 2º Turno / -: EC Aquidauana tabela [17, 0, 3, 14, 5, 37] jogos [15, 0, 2, 13, 5, 37] — a tabela conta 17 jogos e as fontes trazem 15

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

- tabela publicada x jogos — Primeira fase / -: Dourados EC tabela [20, 12, 5, 3, 36, 11] jogos [20, 12, 5, 3, 36, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Operário-MS tabela [20, 12, 3, 5, 37, 21] jogos [20, 12, 3, 5, 36, 21] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Taveirópolis tabela [20, 5, 5, 10, 24, 30] jogos [20, 5, 4, 11, 23, 33] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Maracaju tabela [19, 3, 6, 10, 14, 30] jogos [18, 2, 6, 10, 12, 30] — a tabela conta 19 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Operário de Dourados tabela [19, 2, 5, 12, 13, 31] jogos [18, 2, 5, 11, 13, 29] — a tabela conta 19 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Dourados EC tabela [20, 12, 5, 3, 36, 11] jogos [20, 12, 5, 3, 36, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Operário-MS tabela [20, 12, 3, 5, 37, 21] jogos [20, 12, 3, 5, 36, 21] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Taveirópolis tabela [20, 5, 5, 10, 24, 30] jogos [20, 5, 4, 11, 23, 33] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Maracaju tabela [19, 3, 6, 10, 14, 30] jogos [18, 2, 6, 10, 12, 30] — a tabela conta 19 jogos e as fontes trazem 18
- tabela publicada x jogos — Primeira fase / -: Operário de Dourados tabela [19, 2, 5, 12, 13, 31] jogos [18, 2, 5, 11, 13, 29] — a tabela conta 19 jogos e as fontes trazem 18

### 1995

- tabela publicada x jogos — Segunda fase / -: Operário-MS tabela [12, 7, 5, 0, 20, 5] jogos [11, 5, 5, 1, 15, 3] — a tabela conta 12 jogos e as fontes trazem 11
- tabela publicada x jogos — Segunda fase / -: Cassilandense tabela [12, 5, 3, 4, 13, 13] jogos [10, 3, 5, 2, 8, 6] — a tabela conta 12 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / -: Dom Bosco (Três Lagoas) tabela [12, 4, 5, 3, 13, 15] jogos [10, 3, 4, 3, 10, 13] — a tabela conta 12 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / -: SERC tabela [12, 4, 3, 5, 16, 11] jogos [10, 3, 6, 1, 8, 3] — a tabela conta 12 jogos e as fontes trazem 10
- tabela publicada x jogos — Segunda fase / -: Taveirópolis tabela [12, 3, 4, 5, 11, 13] jogos [11, 3, 6, 2, 11, 9] — a tabela conta 12 jogos e as fontes trazem 11
- tabela publicada x jogos — Segunda fase / -: Pontaporanense tabela [12, 2, 6, 4, 12, 15] jogos [11, 3, 6, 2, 13, 9] — a tabela conta 12 jogos e as fontes trazem 11
- tabela publicada x jogos — Segunda fase / -: Marítimos tabela [12, 3, 2, 7, 16, 29] jogos [11, 3, 4, 4, 16, 17] — a tabela conta 12 jogos e as fontes trazem 11

### 1996

- jogo anulado ou cancelado fica de fora: Ubiratan 1-1 Operário/CG (1996-05-12) [cancelled: Ubiratan forfeited the tournament]
- jogo anulado ou cancelado fica de fora: Marítimos 0-3 Ubiratan (1996-05-19) [cancelled: Ubiratan forfeited the tournament]
- jogo anulado ou cancelado fica de fora: Comercial 2-0 Ubiratan (1996-05-26) [cancelled: Ubiratan forfeited the tournament]
- jogo anulado ou cancelado fica de fora: Ubiratan - Comercial (1996-06-02) [cancelled: Ubiratan forfeited the tournament; abandoned at halftime in 0-0 due to]
- jogo anulado ou cancelado fica de fora: Ubiratan - Comercial (1996-06-02) [cancelled: Ubiratan forfeited the tournament; referee by the fans; Ubiratan forfeited]
- jogo anulado ou cancelado fica de fora: Operário/CG 1-1 Ubiratan (1996-06-09) [cancelled: Ubiratan forfeited the tournament]
- jogo anulado ou cancelado fica de fora: Ubiratan - Marítimos (1996-06-23) [cancelled: Ubiratan forfeited the tournament]
- Primeira fase: Operário de Dourados -1 ponto(s) (tabela da página: 2 pontos com 1 V e 0 E; punição ou bônus)

### 1997

- sem ocorrências

### 1998

- jogos do Futebol Nacional (165): a página do Futebol Nacional tem 144 dos 165 jogos do Futebol Nacional (D-60; dois jogos como "draw", sem placar)
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Taveirópolis - Operário (1998-03-15) [Cancelado] [O Operário desistiu da competição.]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Independente - Taveirópolis (1998-07-12) [Cancelado] [Cancelado pela Federação.]

### 1999

- jogo anulado ou cancelado fica de fora: Ivinhema 0-3 Ubiratan (1999-03-07) [annulled]
- jogo anulado ou cancelado fica de fora: Ivinhema 1-2 Corinthians (1999-03-21) [annulled]

### 2000

- tabela publicada x jogos — Fase classificatória / Grupo B: Mundo Novo EC tabela [10, 4, 1, 5, 19, 21] jogos [9, 3, 1, 5, 18, 22] — a tabela conta 10 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase classificatória / Grupo B: Maracaju tabela [10, 2, 0, 8, 12, 28] jogos [10, 2, 0, 8, 11, 29] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase classificatória / Grupo B: SE Nova Andradina tabela [10, 1, 1, 8, 3, 21] jogos [9, 1, 1, 7, 3, 20] — a tabela conta 10 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase classificatória / Grupo C: Misto tabela [10, 3, 3, 4, 8, 12] jogos [9, 2, 3, 4, 7, 12] — a tabela conta 10 jogos e as fontes trazem 9
- tabela publicada x jogos — Fase classificatória / Grupo C: Riachuelo (Corumbá) tabela [10, 1, 4, 5, 7, 14] jogos [9, 1, 4, 4, 7, 13] — a tabela conta 10 jogos e as fontes trazem 9

### 2001

- tabela publicada x jogos — Fase classificatória / Grupo C: Operário-MS tabela [8, 3, 5, 0, 7, 3] jogos [8, 3, 5, 0, 6, 3] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / Grupo D: Comercial-MS tabela [2, 2, 0, 0, 4, 0] jogos [6, 3, 2, 1, 14, 6] — a tabela conta 2 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / Grupo D: Cassilandense tabela [2, 2, 0, 0, 3, 1] jogos [6, 3, 2, 1, 6, 7] — a tabela conta 2 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / Grupo D: Operário de Dourados tabela [2, 0, 0, 2, 0, 2] jogos [6, 1, 1, 4, 6, 11] — a tabela conta 2 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / Grupo D: Ponta Porã tabela [2, 0, 0, 2, 1, 5] jogos [6, 1, 3, 2, 6, 8] — a tabela conta 2 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / Grupo E: CENE tabela [2, 1, 1, 0, 4, 1] jogos [6, 3, 3, 0, 6, 1] — a tabela conta 2 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / Grupo E: Taveirópolis tabela [2, 1, 0, 1, 2, 4] jogos [6, 1, 3, 2, 5, 10] — a tabela conta 2 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / Grupo E: Operário-MS tabela [2, 0, 2, 0, 2, 2] jogos [6, 1, 4, 1, 7, 5] — a tabela conta 2 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / Grupo E: Ivinhema AC tabela [2, 0, 1, 1, 2, 3] jogos [6, 0, 4, 2, 5, 7] — a tabela conta 2 jogos e as fontes trazem 6
- tabela publicada x jogos — Segunda fase / Grupo D: Ponta Porã tabela [6, 1, 2, 3, 6, 8] jogos [6, 1, 3, 2, 6, 8] — há jogo do clube sem conferência no ogol
- Fase classificatória / Grupo A: Moreninhas -3 ponto(s) (tabela da página: 4 pontos com 2 V e 1 E; punição ou bônus)

### 2002

- tabela publicada x jogos — Primeira fase / Grupo B: Paranaibense tabela [8, 4, 2, 2, 13, 12] jogos [8, 4, 2, 2, 12, 11] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / Grupo B: Misto tabela [8, 0, 2, 6, 4, 11] jogos [8, 0, 2, 6, 4, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / Grupo E: Coxim tabela [4, 0, 3, 1, 4, 11] jogos [4, 0, 1, 3, 4, 11] — há jogo do clube sem conferência no ogol
- Primeira fase / Grupo C: Moreninhas +1 ponto(s) (tabela da página: 6 pontos com 1 V e 2 E; punição ou bônus)
- Segunda fase / Grupo H: Ponta Porã -1 ponto(s) (tabela da página: 7 pontos com 2 V e 2 E; punição ou bônus)

### 2003

- Primeira fase: Pantanal -3 ponto(s) (tabela da página: 7 pontos com 3 V e 1 E; punição ou bônus)

### 2004

- tabela publicada x jogos — Fase única / -: Pantanal tabela [18, 6, 0, 12, 24, 53] jogos [18, 6, 0, 12, 22, 53] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Águia Negra tabela [18, 4, 5, 9, 23, 37] jogos [18, 4, 5, 9, 23, 36] — há jogo do clube sem conferência no ogol

### 2005

- tabela publicada x jogos — Fase única / -: Operário-MS tabela [14, 11, 0, 3, 33, 12] jogos [14, 11, 0, 3, 34, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase única / -: Maracaju tabela [14, 4, 1, 9, 14, 29] jogos [14, 4, 1, 9, 14, 30] — há jogo do clube sem conferência no ogol

### 2006

- tabela publicada x jogos — Final / -: Coxim tabela [22, 12, 5, 5, 45, 20] jogos [22, 12, 5, 5, 44, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Final / -: SERC tabela [22, 11, 5, 6, 40, 20] jogos [22, 11, 5, 6, 39, 19] — há jogo do clube sem conferência no ogol
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Coxim

### 2007

- tabela publicada x jogos — Segunda fase / -: SERC tabela [10, 6, 2, 2, 19, 16] jogos [10, 5, 2, 3, 19, 16] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: SERC tabela [10, 6, 2, 2, 19, 16] jogos [10, 5, 2, 3, 19, 16] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Segunda fase / -: SERC tabela [20, 11, 4, 5, 45, 30] jogos [20, 10, 4, 6, 45, 30] — há jogo do clube sem conferência no ogol
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Águia Negra
- classificação geral da página: Coxim -6 ponto(s) no total (32 pontos com 12 V e 2 E)

### 2008

- mando invertido no ogol — RSSSF Ivinhema 3-1 Aquidauanense, ogol Aquidauanense 1-3 Ivinhema (2008-02-10); fica a RSSSF
- placar diferente no ogol — Corumbaense x Misto (2008-05-18): RSSSF 1-2, ogol 0-2; fica o da RSSSF
- Primeira fase: Misto +2 ponto(s) (tabela da página: 19 pontos com 5 V e 2 E; punição ou bônus)

### 2009

- placar diferente no ogol — União-MS x CENE (2009-02-01): RSSSF 1-2, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Pantanal x Aquidauanense (2009-02-25): RSSSF 0-0, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — União-MS x Operário-MS (2009-03-01): RSSSF 3-2, ogol 1-2; fica o da RSSSF
- placar diferente no ogol — Comercial-MS x Aquidauanense (2009-04-18): RSSSF 6-0, ogol 5-0; fica o da RSSSF

### 2010

- tabela publicada x jogos — Final / -: Águia Negra tabela [18, 11, 4, 3, 40, 14] jogos [18, 11, 4, 3, 41, 14] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Final / -: CENE tabela [18, 10, 3, 5, 33, 19] jogos [18, 10, 3, 5, 36, 19] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- jogo só no ogol, incluído em FIRST STAGE: / Group B: União-MS 1-0 SERC (2010-03-17)

### 2011

- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, CENE

### 2012

- tabela publicada x jogos — Primeira fase / -: SERC tabela [12, 5, 5, 2, 18, 11] jogos [12, 6, 4, 2, 19, 12] — placar diverge entre RSSSF e ogol em SERC x Misto (4-3 x 4-2) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Misto tabela [12, 5, 2, 5, 23, 17] jogos [12, 5, 2, 5, 24, 17] — placar diverge entre RSSSF e ogol em SERC x Misto (4-3 x 4-2) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Maracaju tabela [12, 4, 3, 5, 12, 22] jogos [12, 4, 2, 6, 12, 23] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: SERC tabela [12, 5, 5, 2, 18, 11] jogos [12, 6, 4, 2, 19, 12] — placar diverge entre RSSSF e ogol em SERC x Misto (4-3 x 4-2) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Misto tabela [12, 5, 2, 5, 23, 17] jogos [12, 5, 2, 5, 24, 17] — placar diverge entre RSSSF e ogol em SERC x Misto (4-3 x 4-2) e nenhuma das versões fecha com a tabela; fica a RSSSF
- tabela publicada x jogos — Primeira fase / -: Maracaju tabela [12, 4, 3, 5, 12, 22] jogos [12, 4, 2, 6, 12, 23] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: Colorado-MS tabela [12, 1, 6, 5, 13, 24] jogos [12, 1, 5, 6, 13, 25] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / Grupo B: Colorado-MS tabela [12, 1, 6, 5, 13, 24] jogos [12, 1, 5, 6, 13, 25] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- mando invertido no ogol — RSSSF Aquidauanense 1-3 Naviraiense, ogol Naviraiense 3-1 Aquidauanense (2012-04-12); fica a RSSSF
- mando invertido no ogol — RSSSF Naviraiense 2-2 Aquidauanense, ogol Aquidauanense 2-2 Naviraiense (2012-04-14); fica a RSSSF
- mando invertido no ogol — RSSSF Ivinhema 1-1 Misto, ogol Misto 1-1 Ivinhema (2012-04-11); fica a RSSSF
- mando invertido no ogol — RSSSF Misto 3-1 Ivinhema, ogol Ivinhema 1-3 Misto (2012-04-15); fica a RSSSF
- mando invertido no ogol — RSSSF SERC 0-0 7 de Setembro-MS, ogol 7 de Setembro-MS 0-0 SERC (2012-04-12); fica a RSSSF
- mando invertido no ogol — RSSSF 7 de Setembro-MS 0-3 SERC, ogol SERC 3-0 7 de Setembro-MS (2012-04-15); fica a RSSSF
- mando invertido no ogol — RSSSF Águia Negra 2-2 CENE, ogol CENE 2-2 Águia Negra (2012-04-11); fica a RSSSF
- mando invertido no ogol — RSSSF CENE 1-3 Águia Negra, ogol Águia Negra 3-1 CENE (2012-04-15); fica a RSSSF
- mando invertido no ogol — RSSSF Naviraiense 2-1 Misto, ogol Misto 1-2 Naviraiense (2012-04-21); fica a RSSSF
- mando invertido no ogol — RSSSF Misto 1-4 Naviraiense, ogol Naviraiense 4-1 Misto (2012-04-28); fica a RSSSF
- mando invertido no ogol — RSSSF SERC 1-2 Águia Negra, ogol Águia Negra 2-1 SERC (2012-04-22); fica a RSSSF
- mando invertido no ogol — RSSSF Águia Negra 1-0 SERC, ogol SERC 0-1 Águia Negra (2012-04-29); fica a RSSSF
- placar diferente no ogol — SERC x Misto (2012-03-14): RSSSF 4-3, ogol 4-2; fica o da RSSSF
- placar corrigido pelo ogol — Misto x MS Saad (2012-03-24): RSSSF 2-1, ogol 2-0; fica o do ogol, que fecha com a tabela publicada
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Águia Negra

### 2013

- placar diferente no ogol — Misto x SERC (2013-03-24): RSSSF 2-2, ogol 1-2; fica o da RSSSF
- jogo só no ogol, incluído em Quartas de final: Misto 4-2 Ivinhema (2013-03-30)
- jogo só no ogol, incluído em Quartas de final: 7 de Setembro-MS 0-3 CENE (2013-03-30)
- jogo só no ogol, incluído em Quartas de final: Itaporã 1-1 Aquidauanense (2013-03-31)
- jogo só no ogol, incluído em Quartas de final: Novoperário 2-2 Naviraiense (2013-03-31)
- jogo só no ogol, incluído em Quartas de final: CENE 3-0 7 de Setembro-MS (2013-04-07)
- jogo só no ogol, incluído em Quartas de final: Naviraiense 2-2 Novoperário (2013-04-07)
- jogo só no ogol, incluído em Quartas de final: Ivinhema 3-1 Misto (2013-04-07)
- jogo só no ogol, incluído em Quartas de final: Aquidauanense 1-2 Itaporã (2013-04-09)
- jogo só no ogol, incluído em Semifinal: Itaporã 0-1 Naviraiense (2013-04-13)
- jogo só no ogol, incluído em Semifinal: Ivinhema 0-1 CENE (2013-04-14)
- jogo só no ogol, incluído em Semifinal: Naviraiense 1-2 Itaporã (2013-04-20)
- jogo só no ogol, incluído em Semifinal: CENE 2-0 Ivinhema (2013-04-21)
- jogo só no ogol, incluído em Final: Naviraiense 1-2 CENE (2013-04-28)
- jogo só no ogol, incluído em Final: CENE 4-0 Naviraiense (2013-05-05)

### 2014

- placar diferente no ogol — URSO Mundo Novo x Águia Negra (2014-01-19): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Maracaju x Comercial-MS (2014-02-02): RSSSF 2-1, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — Naviraiense x URSO Mundo Novo (2014-02-09): RSSSF 3-0, ogol 2-0; fica o da RSSSF
- só na RSSSF (não achado no ogol): Misto 1-1 Comercial-MS (2014-02-15)
- só na RSSSF (não achado no ogol): 7 de Setembro-MS 0-5 Ubiratan (2014-02-16)

### 2015

- placar diferente no ogol — 7 de Setembro-MS x Naviraiense (2015-03-11): RSSSF 2-2, ogol 1-1; fica o da RSSSF
- rebaixados pela regra escrita na página (os últimos da classificação final): CENE, Ubiratan

### 2016

- sem ocorrências

### 2017

- mando da RSSSF trocado pelo do ogol (a página escreve as partidas de SERC x Comercial-MS na First Phase sempre na mesma ordem) — ogol Comercial-MS 0-0 SERC (2017-03-11)
- mando invertido no ogol — RSSSF Comercial-MS 2-3 7 de Setembro-MS, ogol 7 de Setembro-MS 3-2 Comercial-MS (2017-04-09); fica a RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Operário-MS 4-0 União-MS: RSSSF 2017-02-01, ogol 2017-01-28; fica a da RSSSF

### 2018

- jogo anulado ou cancelado fica de fora: União-ABC 2-3 Águia Negra (2018-03-10) [Cancelled]
- jogo anulado ou cancelado fica de fora: Costa Rica 0-0 7 de Setembro (2018-03-11) [Cancelled]
- placar diferente no ogol — URSO Mundo Novo x Operário de Dourados (2018-02-28): RSSSF 0-0, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — Corumbaense x URSO Mundo Novo (2018-03-07): RSSSF 4-2, ogol 1-2; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Novoperário 2-2 Comercial-MS: RSSSF 2018-01-24, ogol 2018-02-10; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Corumbaense 1-2 Águia Negra: RSSSF 2018-03-03, ogol 2018-03-08; fica a da RSSSF
- jogo só no ogol, incluído em First Phase: 7 de Setembro-MS 4-0 URSO Mundo Novo (2018-01-18)
- só na RSSSF (não achado no ogol): URSO Mundo Novo 1-1 7 de Setembro-MS (2018-02-14)
- datas_corrigidas.csv: Novoperário x Comercial-MS achado pelo confronto e o placar (data no pacote 2018-01-24, na linha 2018-02-10) -> 2018-01-24
- 1 datas corrigidas (datas_corrigidas.csv; ex.: Novoperário x Comercial-MS 2018-02-10 -> 2018-01-24, página da RSSSF ("[Jan 24]") e Futebol Nacional (24/01/2018); o ogol dá 10/02, o dia de Operário 4-1 Comercial)
- 1 jogo(s) repetido(s) tirado(s) (o mesmo jogo duas vezes)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Operário-MS
- Primeira fase: Costa Rica EC -13 ponto(s) (tabela da página: -2 pontos com 3 V e 2 E; punição ou bônus)

### 2019

- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Águia Negra
- rebaixados pela regra escrita na página (os últimos da classificação final): Novoperário, Operário de Dourados, URSO Mundo Novo, União-MS

### 2020

- jogos do Futebol Nacional (59): a página do Futebol Nacional tem 45 dos 55 jogos do Futebol Nacional (D-60; atualizada em 15/3/2020, antes da parada pela pandemia)
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Operário - Aquidauanense (2020-12-06) [Cancelado] [O Operário foi eliminado por utilizar um jogador irregular]
- rebaixados pela regra escrita na página (os últimos da classificação final): Nova Andradina, Pontaporanense

### 2021

- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Novoperário 0-3 Dourados AC: RSSSF 2021-02-06, ogol 2021-03-06; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Três Lagoas-MS 3-4 Comercial-MS: RSSSF 2021-04-08, ogol 2021-03-26; fica a da RSSSF
- Fase final: Costa Rica EC -3 ponto(s) (tabela da página: 22 pontos com 8 V e 1 E; punição ou bônus)

### 2022

- placar corrigido pelo ogol — Coxim x Aquidauanense (2022-02-06): RSSSF 0-3, ogol 2-0; fica o do ogol, que fecha com a tabela publicada
- placar corrigido pelo ogol — SERC x Costa Rica EC (2022-02-23): RSSSF 0-2, ogol 1-0; fica o do ogol, que fecha com a tabela publicada
- 2 datas corrigidas (datas_corrigidas.csv; ex.: Operário-MS x SERC 2022-02-13 -> 2022-02-16, Futebol Nacional (16/02/2022); a página e o ogol dão 13/02, o dia de SERC 1-0 União ABC)

### 2023

- jogos do Futebol Nacional (54): a página do Futebol Nacional tem 40 dos 54 jogos do Futebol Nacional (D-60; só a 1ª fase, atualizada em 20/3/2023)
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Costa Rica EC
- rebaixados pela regra por grupo escrita na página (os últimos de cada grupo da 1ª fase): Comercial-MS, Operário de Dourados

### 2024

- rebaixados pelo nome escrito no texto da página: Novoperário, Náutico-MS

### 2025

- jogos do Futebol Nacional (55): a RSSSF Brasil não tem a página (o site estava fora do ar e o Internet Archive não tem cópia); o Futebol Nacional tem 55 jogos com placar

### 2026

- placar diferente no ogol — Operário-MS x Corumbaense (2026-03-18): RSSSF 2-1, ogol 1-0; fica o da RSSSF
- rebaixados pelo nome escrito no texto da página: Costa Rica EC, Águia Negra

## Identidade dos clubes

- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.
- Nos anos sem jogos no ogol, o clube é casado pelo nome com o das outras temporadas (importar.NOME_CODIGO e NOME_ANO).
- Clube que o ogol não tem entra pela RSSSF, com código "rs-ms1-<nome>". Nunca com o nome exato de outro clube.

## O que não deu para coletar

- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).
- **Autores dos gols:** só entram quando a soma bate com o placar.
- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;
  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.
