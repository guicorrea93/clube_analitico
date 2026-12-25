# Campeonato Tocantinense (1ª divisão) — coleta de dados

Gerado por `python coleta/bra-to-1/importar.py`. Pacote em `data/coleta/bra-to-1/pacote/`. Mesmo código do
Acreano (`docs/coleta/bra-ac-1.md`, que veio do Rondoniense, do Sul-Mato-Grossense e do Sergipano), com as fontes do
Tocantins.

**Temporadas:** 1993 a 2026, 34 edições (escopo aprovado pelo Guilherme em 22/12/2026, versão 2, com a RSSSF): as
edições profissionais, que a Federação Tocantinense reconhece. Ficam de fora as 4 amadoras de 1989-1992 (as três fontes
dizem que a federação não as reconhece), a "Tocantins Cup" de 1997 (outro torneio, na mesma página da RSSSF) e 2027.
Nenhum título dividido; nenhuma edição só com o pódio.

**Fontes:** RSSSF Brasil (`tablessz/to{ano}.htm`: 1993-2008, 2010-2023 e 2026: jogos, fases, datas, autores e tabelas;
baixadas do site em 22/12/2026, na pesquisa do escopo; a lista de artilheiros, `totops.htm`, é a cópia do Internet
Archive, com o site fora do ar em 23/12, `rsssfbrasil/origem.json`); ogol (calendário de cada edição e o código de cada
clube; jogos de 2008 a 2026); Futebol Nacional (futebolnacional.com.br; D-60) em 2009 e 2024 (a página tem menos de 90%
dos jogos dele) e 2025 (sem página), as datas que faltam e o resumo da competição (campeão e vice); Wikipédia em
português ("Predefinição:Campeões do Campeonato Tocantinense de Futebol": campeão e vice).

**Regras:** placar diferente entre RSSSF e ogol fica com a versão que fecha com a tabela publicada pela RSSSF; sem tabela,
fica a da RSSSF. Os gols da prorrogação entram no placar (o dos 90 minutos fica na observação). W.O. conta como vitória
sem gols (decisão D-15), também os resultados dados fora de campo (1999: os 4 jogos contra o Paraíso excluído). Autores
dos gols só entram quando a soma bate com o placar. Clube que já está no `futebol.db` ou nos outros pacotes usa o mesmo
nome (cadastro comum `data/coleta/comum/clubes_ogol.json`).

| Ano | Fontes | Clubes | Jogos (ogol) | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|---|
| 1993 | RSSSF | 8 | 56 (0) | 122 | 0 | 2 / 0 | Tocantinópolis | RSSSF (classificação geral publicada) |
| 1994 | RSSSF | 8 | 38 (0) | 86 | 0 | 5 / 0 | União Atlético | RSSSF (classificação geral publicada) |
| 1995 | RSSSF | 8 | 70 (0) | 170 | 0 | 4 / 0 | Intercap | RSSSF (classificação geral publicada) |
| 1996 | RSSSF | 7 | 56 (0) | 128 | 0 | 3 / 0 | Gurupi | RSSSF (classificação geral publicada) |
| 1997 | RSSSF | 9 | 46 (0) | 108 | 0 | 4 / 0 | Gurupi | RSSSF (classificação geral publicada) |
| 1998 | RSSSF | 9 | 44 (0) | 106 | 0 | 3 / 0 | Alvorada-TO | RSSSF (classificação geral publicada) |
| 1999 | RSSSF | 6 | 36 (0) | 90 | 0 | 0 / 2 | Interporto | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2000 | RSSSF | 6 | 37 (0) | 92 | 0 | 2 / 0 | Palmas | RSSSF (classificação geral publicada) |
| 2001 | RSSSF | 9 | 44 (0) | 124 | 0 | 1 / 1 | Palmas | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2002 | RSSSF | 10 | 102 (0) | 351 | 0 | 1 / 0 | Tocantinópolis | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2003 | RSSSF | 10 | 52 (0) | 182 | 0 | 3 / 0 | Palmas | RSSSF (classificação geral publicada) |
| 2004 | RSSSF | 10 | 59 (0) | 175 | 157 | 2 / 0 | Palmas | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2005 | RSSSF | 10 | 104 (0) | 338 | 235 | 1 / 1 | Colinas | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2006 | RSSSF | 11 | 75 (0) | 226 | 0 | 0 / 3 | Araguaína | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2007 | RSSSF | 12 | 82 (0) | 223 | 0 | 7 / 0 | Palmas | RSSSF (classificação geral publicada) |
| 2008 | RSSSF + ogol | 13 | 102 (102) | 261 | 0 | 9 / 0 | Tocantins-TO | RSSSF (classificação geral publicada) |
| 2009 | RSSSF + ogol | 10 | 102 (102) | 253 | 138 | 0 / 0 | Araguaína | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2010 | RSSSF | 8 | 42 (0) | 131 | 5 | 5 / 0 | Gurupi | RSSSF (classificação geral publicada) |
| 2011 | RSSSF + ogol | 8 | 42 (42) | 124 | 4 | 5 / 0 | Gurupi | RSSSF (classificação geral publicada) |
| 2012 | RSSSF + ogol | 8 | 60 (60) | 210 | 0 | 5 / 0 | Gurupi | RSSSF (classificação geral publicada) |
| 2013 | RSSSF + ogol | 8 | 62 (62) | 160 | 90 | 4 / 0 | Interporto | RSSSF (classificação geral publicada) |
| 2014 | RSSSF + ogol | 8 | 62 (62) | 180 | 174 | 1 / 0 | Interporto | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2015 | RSSSF + ogol | 8 | 62 (62) | 172 | 0 | 3 / 0 | Tocantinópolis | RSSSF (classificação geral publicada) |
| 2016 | RSSSF + ogol | 8 | 62 (62) | 154 | 154 | 3 / 0 | Gurupi | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2017 | RSSSF + ogol | 8 | 30 (30) | 74 | 66 | 4 / 0 | Interporto | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2018 | RSSSF + ogol | 7 | 48 (48) | 97 | 97 | 2 / 1 | Palmas | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2019 | RSSSF + ogol | 9 | 44 (44) | 123 | 113 | 6 / 0 | Palmas | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2020 | RSSSF + ogol | 8 | 34 (34) | 91 | 87 | 2 / 0 | Palmas | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2021 | RSSSF + ogol | 8 | 34 (34) | 99 | 71 | 3 / 0 | Tocantinópolis | RSSSF (classificação geral publicada) |
| 2022 | RSSSF + ogol | 10 | 51 (51) | 140 | 140 | 3 / 0 | Tocantinópolis | RSSSF (classificação geral publicada) |
| 2023 | RSSSF + ogol | 8 | 34 (34) | 58 | 47 | 0 / 3 | Tocantinópolis | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2024 | RSSSF + ogol | 8 | 34 (34) | 77 | 77 | 0 / 0 | União Atlético | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2025 | RSSSF + ogol | 8 | 34 (34) | 86 | 83 | 0 / 0 | Araguaína | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |
| 2026 | RSSSF + ogol | 8 | 34 (34) | 80 | 80 | 4 / 0 | Tocantinópolis | calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró) |

## Conferência e correções, ano a ano

### 1993

- Vice: o Intercap, pela tabela da página (2º, 18 pontos) e pelo Futebol Nacional; a Wikipédia dá o Gurupi, 6º na tabela (importar.VICE_PELA_TABELA).

### 1994

- sem ocorrências

### 1995

- sem ocorrências

### 1996

- sem ocorrências

### 1997

- sem ocorrências

### 1998

- 1 datas corrigidas (datas_corrigidas.csv; ex.: Gurupi x Palmas 1998-03-29 -> 1998-04-01, Futebol Nacional (01/04/1998); a página da RSSSF põe o jogo na 4ª rodada, de 29/03, o dia do Interporto 4-0 Gurupi)

### 1999

- O Paraíso EC (clube próprio, "Paraíso EC (1999)", decisão do Guilherme de 22/12/2026) foi excluído depois de 17/10; os 4 jogos que faltavam, que a página dá como 1-0 para o adversário, entram como W.O. sem gols (D-15): por isso as duas tabelas da página não fecham nos gols (1 gol a mais para cada adversário e 4 sofridos a mais para o Paraíso).
- tabela publicada x jogos — Primeira fase / -: Interporto tabela [10, 7, 1, 2, 24, 8] jogos [10, 7, 1, 2, 23, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Palmas tabela [10, 7, 1, 2, 18, 7] jogos [10, 7, 1, 2, 17, 7] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Tocantinópolis tabela [10, 7, 1, 2, 13, 8] jogos [10, 7, 1, 2, 12, 8] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Clube dos XXX tabela [10, 4, 2, 4, 17, 19] jogos [10, 4, 2, 4, 16, 19] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Primeira fase / -: Paraíso EC (1999) tabela [10, 2, 1, 7, 4, 10] jogos [10, 2, 1, 7, 4, 6] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Interporto tabela [14, 9, 1, 4, 32, 13] jogos [14, 9, 1, 4, 31, 13] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Tocantinópolis tabela [14, 9, 2, 3, 17, 10] jogos [14, 9, 2, 3, 16, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Palmas tabela [12, 7, 2, 3, 18, 9] jogos [12, 7, 2, 3, 17, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Clube dos XXX tabela [12, 5, 2, 5, 20, 25] jogos [12, 5, 2, 5, 19, 25] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Fase final / -: Paraíso EC (1999) tabela [10, 2, 1, 7, 4, 10] jogos [10, 2, 1, 7, 4, 6] — há jogo do clube sem conferência no ogol

### 2000

- sem ocorrências

### 2001

- tabela publicada x jogos — Primeira fase / Grupo B: Colinas tabela [6, 2, 1, 3, 4, 9] jogos [6, 2, 1, 3, 4, 10] — há jogo do clube sem conferência no ogol

### 2002

- sem ocorrências

### 2003

- sem ocorrências

### 2004

- sem ocorrências

### 2005

- tabela publicada x jogos — Primeira fase / -: Tocantinópolis tabela [18, 6, 6, 6, 29, 23] jogos [18, 6, 6, 6, 29, 24] — há jogo do clube sem conferência no ogol

### 2006

- O W.O. do Tocantinópolis contra o Colinas (17/06) a página conta como 1-0; aqui é vitória sem gols (D-15). A "Overall table" da página não soma as duas finais (18 jogos para o Araguaína e o Tocantinópolis; as fontes trazem 20).
- tabela publicada x jogos — Primeira fase / -: Colinas tabela [10, 5, 3, 2, 22, 10] jogos [10, 5, 3, 2, 22, 9] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Terceira fase / -: Tocantinópolis tabela [6, 4, 1, 1, 15, 10] jogos [6, 4, 1, 1, 14, 10] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Terceira fase / -: Colinas tabela [6, 1, 0, 5, 5, 13] jogos [6, 1, 0, 5, 5, 12] — há jogo do clube sem conferência no ogol
- tabela publicada x jogos — Final / -: Araguaína tabela [18, 8, 7, 3, 27, 20] jogos [20, 9, 8, 3, 31, 23] — a tabela conta 18 jogos e as fontes trazem 20
- tabela publicada x jogos — Final / -: Tocantinópolis tabela [18, 12, 3, 3, 46, 20] jogos [20, 12, 4, 4, 48, 24] — a tabela conta 18 jogos e as fontes trazem 20
- tabela publicada x jogos — Final / -: Colinas tabela [18, 7, 4, 7, 30, 34] jogos [18, 7, 4, 7, 30, 22] — há jogo do clube sem conferência no ogol
- Primeira fase: Intercap -1 ponto(s) (tabela da página: 6 pontos com 1 V e 4 E; punição ou bônus)

### 2007

- nome da RSSSF sem clube no ogol (jogos dele ficam de fora): Paraíso
- Paraíso — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas (Paraíso)

### 2008

- Primeira fase / Grupo A: Interporto -6 ponto(s) (tabela da página: 6 pontos com 3 V e 3 E; punição ou bônus)
- Segunda fase / Grupo C: Alvorada-TO -6 ponto(s) (tabela da página: 4 pontos com 3 V e 1 E; punição ou bônus)

### 2009

- jogos do Futebol Nacional (102): a RSSSF para no fim da 1ª fase (81 placares, 18 deles os 0-3 dados contra o Ipiranga, sem a 2ª fase, as semifinais e a final); o Futebol Nacional tem 84 jogos e 18 W.O. (D-60)
- rebaixados pela regra escrita na página (os últimos da classificação final): Ipiranga-TO, Juventude-TO, Kaburé, Tocantins-TO

### 2010

- Primeira fase: Palmas -3 ponto(s) (tabela da página: 2 pontos com 1 V e 2 E; punição ou bônus)

### 2011

- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Gurupi

### 2012

- placar diferente no ogol — Paraíso x Tocantins-TO (2012-05-05): RSSSF 1-2, ogol 0-2; fica o da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Gurupi 5-0 Palmas: RSSSF 2012-03-24, ogol 2012-03-06; fica a da RSSSF

### 2013

- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Interporto 2-2 Gurupi: RSSSF 2013-04-21, ogol 2013-04-17; fica a da RSSSF

### 2014

- sem ocorrências

### 2015

- O calendário do ogol dá o Tocantins FC (Palmas); a página da RSSSF e o Futebol Nacional dão o Tocantins EC, de Miracema, que fica (importar.CORRIGE_OGOL).
- final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, Tocantinópolis

### 2016

- "as duas últimas são rebaixad" na página, mas Tocantinópolis joga a edição seguinte: não marcado
- rebaixados pela regra escrita na página (os últimos da classificação final): Palmas

### 2017

- sem ocorrências

### 2018

- O Paraíso foi excluído do campeonato: os 5 W.O. a página conta como 3-0; aqui são vitórias sem gols (D-15). As datas deles são as da página e do Futebol Nacional (o ogol dá outras; datas_corrigidas.csv).
- tabela publicada x jogos — Primeira fase / -: Interporto tabela [12, 5, 7, 0, 16, 8] jogos [12, 5, 7, 0, 13, 8] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Tocantinópolis tabela [12, 5, 3, 4, 16, 16] jogos [12, 5, 3, 4, 13, 16] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Palmas tabela [12, 4, 6, 2, 15, 11] jogos [12, 4, 6, 2, 12, 11] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Sparta-TO tabela [12, 4, 3, 5, 17, 17] jogos [12, 4, 3, 5, 14, 17] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Araguaína tabela [12, 3, 6, 3, 11, 13] jogos [12, 3, 6, 3, 8, 13] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Paraíso tabela [12, 1, 2, 9, 4, 22] jogos [12, 1, 2, 9, 4, 7] — placar diverge entre RSSSF e ogol em Paraíso x Gurupi (0-0 x None-None) e nenhuma das versões fecha com a tabela; fica a RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Interporto None-None Paraíso: RSSSF 2018-05-09, ogol 2018-05-02; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Tocantinópolis None-None Paraíso: RSSSF 2018-05-12, ogol 2018-05-05; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Palmas None-None Paraíso: RSSSF 2018-05-19, ogol 2018-05-09; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Paraíso None-None Sparta-TO: RSSSF 2018-05-30, ogol 2018-05-12; fica a da RSSSF
- data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — Araguaína None-None Paraíso: RSSSF 2018-06-05, ogol 2018-05-19; fica a da RSSSF
- datas_corrigidas.csv: Interporto x Paraíso achado pelo confronto e o placar (data no pacote 2018-05-09, na linha 2018-05-02) -> 2018-05-09
- datas_corrigidas.csv: Tocantinópolis x Paraíso achado pelo confronto e o placar (data no pacote 2018-05-12, na linha 2018-05-05) -> 2018-05-12
- datas_corrigidas.csv: Palmas x Paraíso achado pelo confronto e o placar (data no pacote 2018-05-19, na linha 2018-05-09) -> 2018-05-19
- datas_corrigidas.csv: Paraíso x Sparta-TO achado pelo confronto e o placar (data no pacote 2018-05-30, na linha 2018-05-12) -> 2018-05-30
- datas_corrigidas.csv: Araguaína x Paraíso achado pelo confronto e o placar (data no pacote 2018-06-05, na linha 2018-05-19) -> 2018-06-05
- 5 datas corrigidas (datas_corrigidas.csv; ex.: Interporto x Paraíso 2018-05-02 -> 2018-05-09, página da RSSSF e Futebol Nacional (W.O., 09/05/2018); o ogol dá 02/05, o dia do Tocantinópolis 1-1 Interporto)
- rebaixados pela regra escrita na página (os últimos da classificação final): Paraíso

### 2019

- sem ocorrências

### 2020

- rebaixados pela regra escrita na página (os últimos da classificação final): Atlético Cerrado, Sparta-TO

### 2021

- só na RSSSF (não achado no ogol): Tocantins Miracema None-None Gurupi (2021-12-18)

### 2022

- sem ocorrências

### 2023

- O Palmas desistiu antes do começo: os 7 W.O. a página conta como 3-0; aqui são vitórias sem gols (D-15), por isso as três tabelas não fecham nos gols.
- tabela publicada x jogos — Primeira fase / -: Tocantinópolis tabela [7, 4, 3, 0, 14, 1] jogos [7, 4, 3, 0, 11, 1] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Bela Vista-TO tabela [7, 3, 3, 1, 9, 4] jogos [7, 3, 3, 1, 6, 4] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Capital FC tabela [7, 2, 4, 1, 9, 5] jogos [7, 2, 4, 1, 6, 5] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Tocantins Miracema tabela [7, 4, 0, 3, 7, 10] jogos [7, 4, 0, 3, 4, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Gurupi tabela [7, 2, 3, 2, 6, 6] jogos [7, 2, 3, 2, 3, 6] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: União Atlético tabela [7, 2, 4, 1, 6, 3] jogos [7, 2, 4, 1, 3, 3] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Interporto tabela [7, 2, 1, 4, 5, 6] jogos [7, 2, 1, 4, 2, 6] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Palmas tabela [7, 0, 0, 7, 0, 21] jogos [7, 0, 0, 7, 0, 0] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Tocantinópolis tabela [7, 4, 3, 0, 14, 1] jogos [7, 4, 3, 0, 11, 1] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Bela Vista-TO tabela [7, 3, 3, 1, 9, 4] jogos [7, 3, 3, 1, 6, 4] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Capital FC tabela [7, 2, 4, 1, 9, 5] jogos [7, 2, 4, 1, 6, 5] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Tocantins Miracema tabela [7, 4, 0, 3, 7, 10] jogos [7, 4, 0, 3, 4, 10] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Gurupi tabela [7, 2, 3, 2, 6, 6] jogos [7, 2, 3, 2, 3, 6] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: União Atlético tabela [7, 2, 4, 1, 6, 3] jogos [7, 2, 4, 1, 3, 3] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Interporto tabela [7, 2, 1, 4, 5, 6] jogos [7, 2, 1, 4, 2, 6] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Primeira fase / -: Palmas tabela [7, 0, 0, 7, 0, 21] jogos [7, 0, 0, 7, 0, 0] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Tocantinópolis tabela [11, 8, 3, 0, 28, 6] jogos [11, 8, 3, 0, 25, 6] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Capital FC tabela [11, 2, 6, 3, 15, 13] jogos [11, 2, 6, 3, 12, 13] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Bela Vista-TO tabela [9, 3, 5, 1, 11, 6] jogos [9, 3, 5, 1, 8, 6] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Tocantins Miracema tabela [9, 4, 0, 5, 8, 18] jogos [9, 4, 0, 5, 5, 18] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Gurupi tabela [7, 2, 3, 2, 6, 6] jogos [7, 2, 3, 2, 3, 6] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: União Atlético tabela [7, 2, 4, 1, 6, 3] jogos [7, 2, 4, 1, 3, 3] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Interporto tabela [7, 2, 1, 4, 5, 6] jogos [7, 2, 1, 4, 2, 6] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- tabela publicada x jogos — Fase final / -: Palmas tabela [7, 0, 0, 7, 0, 21] jogos [7, 0, 0, 7, 0, 0] — RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada
- Primeira fase: Tocantins Miracema -3 ponto(s) (tabela da página: 9 pontos com 4 V e 0 E; a página fala em pontos descontados)
- Primeira fase: União Atlético -4 ponto(s) (tabela da página: 6 pontos com 2 V e 4 E; a página fala em pontos descontados)
- Primeira fase: Interporto -3 ponto(s) (tabela da página: 4 pontos com 2 V e 1 E; a página fala em pontos descontados)

### 2024

- jogos do Futebol Nacional (34): a RSSSF só tem a tabela da 1ª fase, sem placares (página atualizada em 14/01/2024, antes do campeonato); o Futebol Nacional tem 34 jogos (D-60)
- "bottom 2 are relegated" na página, mas Bela Vista-TO joga a edição seguinte: não marcado
- "bottom 2 are relegated" na página, mas Batalhão joga a edição seguinte: não marcado
- "os 2 últimos são rebaixad" na página, mas Bela Vista-TO joga a edição seguinte: não marcado
- "os 2 últimos são rebaixad" na página, mas Batalhão joga a edição seguinte: não marcado

### 2025

- jogos do Futebol Nacional (34): a RSSSF Brasil não tem a página (o site responde 404; a lista de campeões vai até 2024); o Futebol Nacional tem 34 jogos com placar, de 38 registrados
- jogo cancelado ou anulado fica de fora (Futebol Nacional): União 1-0 Tocantinópolis (2025-03-22) [Cancelado] [Wanderson 41]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Tocantinópolis 0-0 União (2025-03-26) [Cancelado]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): Araguaína 1-1 União (2025-03-29) [Cancelado] [Matheus Café 68 | Douglas Pantera 34]
- jogo cancelado ou anulado fica de fora (Futebol Nacional): União 0-0 Araguaína (2025-04-05) [Cancelado] [Pen 5-4]

### 2026

- rebaixados pelo nome escrito no texto da página: Guaraí, Palmas

## Identidade dos clubes

- Cada clube é o código dele no ogol; nome, cidade e UF vêm da ficha do clube no ogol.
- Nos anos sem jogos no ogol, o clube é casado pelo nome com o das outras temporadas (importar.NOME_CODIGO e NOME_ANO).
- Clube que o ogol não tem entra pela RSSSF, com código "rs-to1-<nome>". Nunca com o nome exato de outro clube.

## O que não deu para coletar

- **Cartões:** a RSSSF não traz; o ogol tem na página de cada jogo (baixa prioridade).
- **Autores dos gols:** só entram quando a soma bate com o placar.
- **Classificação final:** calculada (fase alcançada, depois pontos, vitórias, saldo e gols pró), com o campeão em cima;
  quando a RSSSF publica a classificação geral e ela fecha com os jogos, vale a dela.
