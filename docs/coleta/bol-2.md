# 2ª divisão boliviana (Copa Simón Bolívar, Nacional B) — coleta de dados

Gerado por `python coleta/bol-2/importar.py`. Pacote em `data/coleta/bol-2/pacote/`.

**Escopo (A, ok do Guilherme, 16/12/2026):** o 2º nível nacional, de 1989 a 2026. **Edições:** 38, uma por título da lista da RSSSF (`bolcuphist.html`): a Copa Simón Bolívar como torneio de acesso (1989-2010 e 2016/17 em diante) e a Nacional B (2011/12 a 2015/16); 2026 pela Wikipédia em espanhol (D-30). Antes de 1989 não houve 2º nível nacional: a Copa Simón Bolívar de 1960-1976 foi o campeonato nacional (bol-1). Fora: as ligas departamentais que as páginas trazem antes ou depois da etapa nacional (Primera A, liga de La Paz) e a Copa Bolivia de 2012-2016 (acesso à Nacional B, o 3º nível).

**Edições sem jogos (9):** 1989 a 1997: o campeão e o vice da lista.

**Fontes:** RSSSF (etapa nacional da 2ª divisão nas páginas anuais em `data/coleta/bol-1/rsssf/`): jogos de 1998 a 2025, com fases, grupos, datas e autores dos gols, e tabelas publicadas. Wikipédia em espanhol (`data/coleta/bol-2/wikipedia/`): jogos de 2009 em diante; em cada fase fica a fonte com mais jogos, e o jogo que as duas trazem com outro nome de fase entra uma vez; a ficha é a segunda fonte do campeão e do vice.

**Clubes:** a identidade segue a da bol-1 (`coleta/bol-1/clubes_bol.py`); os clubes que só jogaram a 2ª divisão estão em `coleta/bol-2/clubes_bol2.py`. Times reservas como "<clube> (reservas)".

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nas fases dela). A promoção contra a 1ª divisão é a fase "Desempate da promoção (contra a 1ª divisão)"; ela e os desempates não contam na tabela, e quem só joga desempates fica fora da classificação. A classificação é a calculada pela fase alcançada e pelos pontos (com as tabelas das fases que só têm tabela); o campeão e o vice da lista ficam em 1º e 2º. 3 pontos por vitória.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1989 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Enrique Happ | - |
| 1990 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Universidad Cruceña | - |
| 1991 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Enrique Happ | - |
| 1992 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Enrique Happ | - |
| 1993 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Real Santa Cruz | - |
| 1994 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Stormers | - |
| 1995 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Municipal de La Paz | - |
| 1996 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Blooming | - |
| 1997 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Real Potosí | - |
| 1998 | 18 | 41 (41) | 187 | 1 | 0 / 0 | Unión Central | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1999 | 18 | 42 (42) | 151 | 0 | 0 / 0 | Atlético Pompeya | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2000 | 18 | 42 (42) | 158 | 5 | 0 / 0 | Iberoamericana | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2001 | 18 | 27 (27) | 93 | 0 | 1 / 2 | San José | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2002 | 8 | 16 (16) | 47 | 12 | 0 / 0 | Aurora | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2003 | 18 | 70 (70) | 233 | 22 | 3 / 0 | La Paz FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2004 | 18 | 62 (62) | 214 | 55 | 3 / 0 | Destroyers | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2005 | 18 | 61 (61) | 203 | 175 | 3 / 0 | Universitario de Sucre | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2006 | 18 | 72 (72) | 240 | 240 | 6 / 0 | Real Mamoré | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2007 | 18 | 69 (69) | 241 | 44 | 5 / 0 | Guabirá | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2008 | 17 | 60 (60) | 196 | 0 | 4 / 0 | Nacional Potosí | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2009 | 18 | 68 (68) | 241 | 212 | 5 / 0 | Guabirá | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2010 | 18 | 66 (66) | 192 | 191 | 5 / 0 | Nacional Potosí | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2011/12 | 13 | 91 (91) | 270 | 0 | 3 / 0 | Petrolero de Yacuiba | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2012/13 | 15 | 93 (93) | 313 | 0 | 2 / 2 | Guabirá | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2013/14 | 15 | 93 (93) | 307 | 0 | 5 / 0 | Universitario de Pando | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2014/15 | 15 | 93 (93) | 344 | 0 | 5 / 0 | Ciclón | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2015/16 | 14 | 84 (84) | 255 | 0 | 5 / 0 | Guabirá | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2016/17 | 14 | 92 (92) | 273 | 0 | 5 / 1 | Aurora | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2017 | 20 | 121 (121) | 484 | 0 | 2 / 1 | Royal Pari | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2018 | 21 | 143 (143) | 514 | 0 | 3 / 1 | Always Ready | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2019 | 21 | 140 (140) | 530 | 0 | 3 / 1 | Palmaflor | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2020 | 29 | 43 (43) | 137 | 0 | 9 / 0 | Real Tomayapo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2021 | 35 | 46 (46) | 150 | 0 | 9 / 0 | Universitario de Vinto | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2022 | 34 | 31 (31) | 95 | 0 | 17 / 0 | Vaca Díez | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2023 | 40 | 223 (223) | 715 | 0 | 16 / 1 | Gualberto Villarroel | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2024 | 65 | 57 (57) | 193 | 0 | 22 / 0 | ABB | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2025 | 24 | 32 (32) | 98 | 0 | 6 / 0 | Real Potosí | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2026 | 69 | 408 (408) | 1514 | 0 | 33 / 1 | Integración del Norte San Juan | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |

## Conferência e correções, edição a edição

### 1989

- só o campeão e o vice (lista da RSSSF)

### 1990

- só o campeão e o vice (lista da RSSSF)

### 1991

- só o campeão e o vice (lista da RSSSF)

### 1992

- só o campeão e o vice (lista da RSSSF)

### 1993

- só o campeão e o vice (lista da RSSSF)

### 1994

- só o campeão e o vice (lista da RSSSF)

### 1995

- só o campeão e o vice (lista da RSSSF)

### 1996

- só o campeão e o vice (lista da RSSSF)

### 1997

- só o campeão e o vice (lista da RSSSF)

### 1998

- sem ocorrências

### 1999

- sem ocorrências

### 2000

- sem ocorrências

### 2001

- tabela publicada x jogos — bol01:921: Aurora tabela [5, 4, 1, 0, None, None] jogos [1, 1, 0, 0, 3, 1] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — bol01:921: Universitario de Tarija tabela [5, 2, 2, 1, None, None] jogos [1, 1, 0, 0, 1, 0] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — bol01:921: Atlético Independiente de Cochabamba tabela [5, 2, 1, 2, None, None] jogos [1, 1, 0, 0, 2, 0] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — bol01:921: Guaraní de Sucre tabela [5, 2, 0, 3, None, None] jogos [1, 0, 0, 1, 0, 2] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — bol01:921: Fancesa tabela [5, 2, 0, 3, None, None] jogos [1, 0, 0, 1, 0, 1] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — bol01:921: Ciclón tabela [5, 1, 0, 4, None, None] jogos [1, 0, 0, 1, 1, 3] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — bol01:939: San José tabela [5, 4, 1, 0, None, None] jogos [1, 1, 0, 0, 2, 0] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — bol01:939: Ingenieros tabela [5, 3, 1, 1, None, None] jogos [1, 1, 0, 0, 1, 0] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — bol01:939: Litoral de La Paz tabela [5, 3, 0, 2, None, None] jogos [2, 0, 0, 2, 0, 3] — faltam 3 jogo(s) do clube na página

### 2002

- sem ocorrências

### 2003

- sem ocorrências

### 2004

- sem ocorrências

### 2005

- sem ocorrências

### 2006

- não jogado — Universidad Cruceña Guabirá (2006-09-02): annulled; originally 2-2, irregularities

### 2007

- sem ocorrências

### 2008

- sem ocorrências

### 2009

- decidido fora de campo — 31 de Octubre Fraternidad Tigres (2009-10-13): awarded 0-3, originally 3-3;
- W.O./pontos para o visitante — Ciclón Guabirá (2009-12-03): awarded to Guabirá;

### 2010

- sem ocorrências

### 2011/12

- sem ocorrências

### 2012/13

- Fase de grupos: os jogos são os da Wikipédia (ela tem os 60; a RSSSF, 56). Dois placares divergem entre as fontes, e a própria RSSSF marca a dúvida: Universitario de Cochabamba x Guabirá, 1-2 na RSSSF ("[3-1?]") e 3-1 na Wikipédia; Ciclón x García Agreda, 2-2 na RSSSF ("[0-0?]") e 0-0 na Wikipédia. Fica o da Wikipédia (o placar que a RSSSF aponta como possível); por isso as quatro linhas da tabela da RSSSF não fecham com os jogos.
- tabela publicada x jogos — bol2013:982: Guabirá tabela [8, 7, 0, 1, 18, 8] jogos [8, 6, 0, 2, 17, 10] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bol2013:982: Universitario de Cochabamba tabela [8, 2, 1, 5, 12, 19] jogos [8, 3, 1, 4, 14, 18] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bol2013:1030: Ciclón tabela [8, 4, 4, 0, 16, 7] jogos [8, 4, 4, 0, 14, 5] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bol2013:1030: García Agreda tabela [8, 1, 5, 2, 14, 12] jogos [8, 1, 5, 2, 12, 10] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 2013/14

- sem ocorrências

### 2014/15

- sem ocorrências

### 2015/16

- sem ocorrências

### 2016/17

- tabela publicada x jogos — bol2017:1375: Fancesa tabela [8, 4, 1, 3, 17, 9] jogos [8, 4, 1, 3, 17, 8] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bol2017:1375: Quebracho tabela [8, 3, 1, 4, 22, 12] jogos [8, 3, 1, 4, 21, 12] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 2017

- torneio curto para o acesso de mais um clube (a 1ª divisão passou a 14 clubes)
- tabela publicada x jogos — bol2017:1456: Atlético Bermejo tabela [12, 9, 3, 0, 29, 8] jogos [12, 9, 3, 0, 28, 8] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bol2017:1456: Quebracho tabela [12, 8, 2, 2, 28, 9] jogos [12, 8, 2, 2, 29, 9] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bol2017:1456: Wilstermann Cooperativas tabela [12, 4, 1, 7, 16, 33] jogos [12, 4, 1, 7, 16, 32] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bol2017:1456: Atlético Sucre tabela [12, 3, 2, 7, 23, 30] jogos [12, 3, 2, 7, 23, 31] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 2018

- tabela publicada x jogos — bol2018:1134: Gatty Ribeiro tabela [10, 6, 3, 1, 19, 6] jogos [10, 6, 3, 1, 21, 7] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bol2018:1134: Mariscal Sucre de Cobija tabela [10, 6, 1, 3, 28, 14] jogos [10, 6, 1, 3, 29, 15] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bol2018:1134: Deportivo Kivón tabela [10, 3, 1, 6, 16, 26] jogos [10, 3, 1, 6, 15, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 2019

- tabela publicada x jogos — bol2019:1247: Independiente Petrolero tabela [14, 7, 4, 3, 43, 21] jogos [14, 7, 4, 3, 45, 19] — a diferença vem de Deportivo Fortaleza x Independiente Petrolero (2019-08-18), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — bol2019:1247: Deportivo Fortaleza tabela [14, 1, 3, 10, 14, 62] jogos [14, 1, 3, 10, 12, 64] — a diferença vem de Deportivo Fortaleza x Independiente Petrolero (2019-08-18), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- decidido fora de campo — Deportivo Fortaleza 2-1 Independiente Petrolero (2019-08-18): o tribunal deu 0-3 (nota da Wikipédia)

### 2020

- fases só com a tabela publicada (sem os jogos): Primeira fase A (bol2020:586); Primeira fase B (bol2020:592); Primeira fase C (bol2020:598); Primeira fase D (bol2020:604); Primeira fase E (bol2020:608); Primeira fase F (bol2020:615); Primeira fase G (bol2020:621); Primeira fase H (bol2020:628); Primeira fase I (bol2020:634): os números delas entram na campanha da classificação

### 2021

- fases só com a tabela publicada (sem os jogos): Primeira fase A (bol2021:819); Primeira fase B (bol2021:826); Primeira fase C (bol2021:833); Primeira fase D (bol2021:840); Primeira fase E (bol2021:847); Primeira fase F (bol2021:854); Primeira fase G (bol2021:860); Primeira fase H (bol2021:867); Primeira fase I (bol2021:874): os números delas entram na campanha da classificação

### 2022

- fases só com a tabela publicada (sem os jogos): Primeira fase 1 (bol2022:1110); Primeira fase 2 (bol2022:1118); Primeira fase 3 (bol2022:1126); Primeira fase 4 (bol2022:1134); Primeira fase 5 (bol2022:1142); Primeira fase 6 (bol2022:1150); Primeira fase 7 (bol2022:1156); Primeira fase 8 (bol2022:1164); Primeira fase 9 (bol2022:1172); Segunda fase A (bol2022:1185); Segunda fase B (bol2022:1191); Segunda fase C (bol2022:1197); Segunda fase D (bol2022:1203); Segunda fase E (bol2022:1209); Segunda fase F (bol2022:1215); Segunda fase G (bol2022:1221); Segunda fase H (bol2022:1227): os números delas entram na campanha da classificação

### 2023

- tabela publicada x jogos — bol2023:1344: Ciudad Nueva Santa Cruz tabela [8, 6, 1, 1, 25, 8] jogos [8, 5, 1, 2, 23, 10] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bol2023:1344: Torre Fuerte tabela [8, 5, 0, 3, 15, 7] jogos [8, 6, 0, 2, 17, 5] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bol2023:1344: River 66 tabela [8, 1, 2, 5, 9, 22] jogos [7, 1, 1, 5, 7, 20] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — bol2023:1344: Universidad Cruceña tabela [8, 1, 2, 5, 6, 20] jogos [7, 1, 1, 5, 4, 18] — faltam 1 jogo(s) do clube na página
- punição sem conferir com a linha: Huayna Potosí Palcoco -3 (RSSSF bol2023, linha 1317: 0V 0E 2 pts, marca «[-3]»): fora do ajuste

### 2024

- fases só com a tabela publicada (sem os jogos): Primeira fase 1 (bol2024:1127); Primeira fase 2 (bol2024:1152); Primeira fase 2A (bol2024:1138); Primeira fase 2B (bol2024:1145); Primeira fase 3A (bol2024:1161); Primeira fase 3B (bol2024:1168); Primeira fase 4A (bol2024:1200); Primeira fase 4B (bol2024:1207); Primeira fase 5 (bol2024:1227); Primeira fase 6A (bol2024:1238); Primeira fase 6B (bol2024:1244); Primeira fase 7A (bol2024:1252); Primeira fase 7B (bol2024:1259); Primeira fase 8 (bol2024:1296); Primeira fase 9A (bol2024:1310); Primeira fase 9B (bol2024:1317); Segunda fase A (bol2024:1358); Segunda fase B (bol2024:1366); Segunda fase C (bol2024:1374); Segunda fase D (bol2024:1382); Segunda fase E (bol2024:1390); Segunda fase F (bol2024:1398): os números delas entram na campanha da classificação

### 2025

- fases só com a tabela publicada (sem os jogos): Segunda fase A (bol2025:1320); Segunda fase B (bol2025:1328); Segunda fase C (bol2025:1336); Segunda fase D (bol2025:1344); Segunda fase E (bol2025:1352); Segunda fase F (bol2025:1360): os números delas entram na campanha da classificação

### 2026

- campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2025; D-30: a temporada terminou em 05/12/2026)
- tabela publicada x jogos — wiki-es_2026:2969: Primero de Mayo de Trinidad tabela [6, 6, 0, 0, 40, 3] jogos [6, 6, 0, 0, 38, 3] — a outra tabela publicada (wiki-es_2026) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — wiki-es_2026:2969: Universitario de Beni tabela [6, 3, 0, 3, 9, 10] jogos [6, 3, 0, 3, 9, 8] — a outra tabela publicada (wiki-es_2026) fecha com os jogos: o erro é desta tabela

