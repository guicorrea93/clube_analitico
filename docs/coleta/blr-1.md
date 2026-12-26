# Campeonato Bielorrusso — coleta de dados

Gerado por `python coleta/blr-1/importar.py`. Pacote em `data/coleta/blr-1/pacote/`.

**Edições:** 36, de 1992 a 2026: as 36 temporadas da Bielorrússia independente na lista da RSSSF (witrchamp.html, "as independent championship"): a primavera de 1992 (turno único), 1992/93, 1993/94 e 1994/95 (outono-primavera), o outono de transição de 1995 (turno único) e o ano civil desde 1996. 2022 entra sem campeão: o título do Shakhtyor foi cassado em 11/05/2023 e a federação declarou que não houve campeão (o 1º lugar em campo fica na classificação e numa observação). Ficam de fora a liga da RSS da Bielorrússia (1922 a 1991), as barragens com a 1ª Liga e 2027 (escopo A, Guilherme, 23/12/2026).

**Total:** 7713 jogos (7421 com data, 6719 com rodada), 19619 gols (10753 com o autor, pelas rodadas da RSSSF e, nos dois desempates, pelas fichas da Wikipédia), 44 clubes. Sem a ESPN e sem o football-data (não têm a liga bielorrussa): sem cartões.

**Fontes:**
- ogol (zerozero, "liga-bielorrussa"): base dos jogos desde 1999, com data, hora (a do ogol, que vem no horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e rodada; as edições de 1992 a 1998 vêm vazias (e há uma "1995" só para 1994/95 e o outono de 1995). Calendários em `data/cache/ogol-blr-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1992 a 1998; nas outras, conferência jogo a jogo; em 2025 o placar vem com o sinal de menos, "0−1") e as tabelas (ordem oficial, punições, notas); os desempates de 2002 e 2004, das fichas;
- RSSSF: a página de cada temporada (tablesw/witr92.html; witr93, witr94 e witr95 = 1992/93, 1993/94 e 1994/95; witr95b = o outono de 1995; witr96 a witr2026): as tabelas e, desde o outono de 1995, os jogos rodada a rodada (a rodada, a data desde 1997, o 3º placar quando a matriz não fecha com as tabelas, `casar_rsssf`, e os autores dos gols quando a conta fecha com o placar: 1997, 1999 a 2006, as 7 primeiras rodadas de 2007 e desde 2018); desde 1999, voto na conferência do ogol (e, em 2012, a tabela cruzada); a lista de campeões (witrchamp.html) e a de artilheiros (witrtops.html). As páginas vêm em ASCII ou cp1252, em UTF-16 (2010 a 2016) e em UTF-8 com o BOM (desde 2018): `texto_rsssf` lê as três; os nomes vêm em russo transliterado até 1999 e depois em bielorrusso (desde 2018 no alfabeto latino bielorrusso, "Šachcior", "BielŠyna");
- transfermarkt (fonte nova, revisão de 26/12/2026: BLR1-001 e BLR1-002): o calendário de cada temporada (gesamtspielplan WER1, `data/coleta/blr-1/transfermarkt/cal/<saison_id>.html`, cópia das páginas que a revisão baixou: 1991 = 1992, 1992 = 1992/93, 1993 = 1993/94, 1994 = o outono de 1995, desde 1996 o ano - 1; não há 1994/95), casado pelo par e pelo placar (`transfermarkt.casar`, os nomes por `votar_nomes`): a data dos jogos de 1992 a 1998 que as outras fontes não dão e, desde 1999, a data quando ele e a RSSSF concordam contra o ogol (`datas.data_por_fontes`); e a lista de artilheiros (torschuetzenliste) de 1992/93, 1999 e 2026 (D-75);
- Wikipédia ru (3ª fonte da ex-URSS, `data/coleta/blr-1/wikipedia_ru/`): o artilheiro do quadro de cada temporada (D-75: com a lista da RSSSF, duas fontes) e a ordem das tabelas onde a en e a RSSSF divergem (`ordem_oficial`: em 1994/95, 1995, 1996, 2001 e 2004 a ru dá a ordem da en; na fase regular de 2014, a da RSSSF, fora da classificação final).

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18: fusão, desistência, dissolução e exclusão não são queda; `NAO_REBAIXADOS`, com a fonte; conferido em 26/12/2026 com a zona e as notas das tabelas da RSSSF, `rebaixados.notas_rsssf`); na zona e na temporada seguinte, "rebaixado em campo, readmitido" (D-18 d, `READMITIDOS`: o Dnepr de 2018); em 2026, a marca da Wikipédia (não há liga de 2027 nas fontes). Datas: a do ogol; quando o transfermarkt e a RSSSF (a data própria do jogo) concordam num outro dia, fica a deles, sem a hora do ogol, com a nota (e a rodada deles, quando também concordam); jogo sem data, a do transfermarkt; rodada da RSSSF com intervalo de dias (1997 e 1998), D-245 (o dia do transfermarkt dentro dele) ou D-228 (sem data, com a nota; também quando o transfermarkt põe a rodada toda num dia só); o W.O. sem jogo fica sem data. Artilheiros só com duas fontes que se conferem (D-75: a RSSSF, a Wikipédia ru, o transfermarkt). Os resultados anulados do Dinamo-93 Minsk em 1998 ficam fora do pacote, como na tabela oficial (`FORA_ANULADOS`), com a nota na edição. W.O. e resultados de tribunal com a marca "awd" (`DECIDIDOS`, `WO_MATRIZ`, `WO_DA`). O Shakhtyor x Belshina da 30ª rodada de 2022 vale derrota para os dois, sem placar, com o 4-1 de campo na observação (`DERROTA_DOIS_OGOL`). Pontos: 2 por vitória até 1994/95; 3 desde o outono de 1995.

**Formatos:** pontos corridos em turno único (1992 e o outono de 1995), em turno e returno (1992/93 a 1994/95 e 1996 a 2009, 2015 a 2026) e em três turnos (2010 a 2012). 2013 e 2014: a 1ª fase de 12 clubes e depois o grupo do título e o de rebaixamento (6 e 6), com os pontos da 1ª fase. Desempates em jogo extra (fase "Desempate"): o título de 2002 (BATE 1-0 Neman, na prorrogação, 08/11/2002) e o rebaixamento de 2004 (Lokomotiv Vitebsk 1-4 MTZ-RIPO, 11/11/2004). Critério até 2013: pontos, número de vitórias e confronto direto; desde 2014, o confronto direto antes das vitórias.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 17 tabelas, confronto direto em 13, número de vitórias em 7, número de vitórias e depois o confronto direto em 3).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1992 | 16 | 120 | 277 | 0 | 2 / 0 | Dinamo Minsk | — |
| 1992/93 | 17 | 272 | 618 | 0 | 1 / 1 | Dinamo Minsk | — |
| 1993/94 | 16 | 240 | 519 | 0 | 2 / 0 | Dinamo Minsk | — |
| 1994/95 | 16 | 240 | 576 | 0 | 2 / 0 | Dinamo Minsk | — |
| 1995 | 16 | 120 | 359 | 0 | 2 / 0 | Dinamo Minsk | — |
| 1996 | 16 | 240 | 647 | 0 | 2 / 0 | Slavia Mozyr | — |
| 1997 | 16 | 240 | 658 | 645 | 2 / 0 | Dinamo Minsk | — |
| 1998 | 15 | 210 | 545 | 0 | 2 / 0 | Dnepr Mogilev | — |
| 1999 | 16 | 240 | 732 | 718 | 2 / 0 | BATE Borisov | — |
| 2000 | 16 | 240 | 673 | 671 | 2 / 0 | Slavia Mozyr | — |
| 2001 | 14 | 182 | 483 | 478 | 1 / 1 | Belshina Bobruisk | — |
| 2002 | 14 | 183 | 514 | 514 | 2 / 0 | BATE Borisov | Belshina Bobruisk -3 pontos |
| 2003 | 16 | 240 | 621 | 621 | 2 / 0 | Gomel | — |
| 2004 | 16 | 241 | 657 | 653 | 2 / 0 | Dinamo Minsk | — |
| 2005 | 14 | 182 | 516 | 516 | 2 / 0 | Shakhtyor Soligorsk | — |
| 2006 | 14 | 182 | 450 | 445 | 2 / 0 | BATE Borisov | — |
| 2007 | 14 | 182 | 407 | 106 | 2 / 0 | BATE Borisov | — |
| 2008 | 16 | 240 | 621 | 0 | 2 / 0 | BATE Borisov | — |
| 2009 | 14 | 182 | 437 | 0 | 1 / 1 | BATE Borisov | — |
| 2010 | 12 | 198 | 498 | 0 | 2 / 0 | BATE Borisov | — |
| 2011 | 12 | 198 | 460 | 0 | 2 / 0 | BATE Borisov | — |
| 2012 | 11 | 165 | 380 | 0 | 2 / 0 | BATE Borisov | — |
| 2013 | 12 | 192 | 441 | 0 | 5 / 1 | BATE Borisov | Belshina Bobruisk -6 pontos |
| 2014 | 12 | 192 | 456 | 0 | 6 / 0 | BATE Borisov | — |
| 2015 | 14 | 182 | 436 | 0 | 2 / 0 | BATE Borisov | — |
| 2016 | 16 | 240 | 577 | 0 | 2 / 0 | BATE Borisov | — |
| 2017 | 16 | 240 | 560 | 0 | 2 / 0 | BATE Borisov | Isloch Minsk Raion -7 pontos; Naftan Novopolotsk -5 pontos |
| 2018 | 16 | 240 | 516 | 516 | 1 / 1 | BATE Borisov | — |
| 2019 | 16 | 240 | 631 | 581 | 2 / 0 | Dynamo Brest | — |
| 2020 | 16 | 240 | 707 | 698 | 1 / 1 | Shakhtyor Soligorsk | — |
| 2021 | 16 | 240 | 651 | 603 | 2 / 0 | Shakhtyor Soligorsk | — |
| 2022 | 16 | 240 | 610 | 607 | 0 / 2 | — (sem campeão) | — |
| 2023 | 15 | 210 | 575 | 572 | 2 / 0 | Dinamo Minsk | Shakhtyor Soligorsk -35 pontos; SKA-1938 Minsk -23 pontos; Belshina Bobruisk -11 pontos |
| 2024 | 16 | 240 | 563 | 561 | 2 / 0 | Dinamo Minsk | Shakhtyor Soligorsk -20 pontos |
| 2025 | 16 | 240 | 611 | 611 | 2 / 0 | Maxline Vitebsk | Vitebsk -3 pontos |
| 2026 | 16 | 240 | 637 | 637 | 2 / 0 | Maxline Vitebsk | — |

## Conferência e ocorrências, temporada a temporada

### 1992

- transfermarkt (calendário, saison_id 1991): 119 de 120 jogos casados pelo par e pelo placar; data só do transfermarkt: 119

### 1992/93

- tabela da RSSSF x jogos — Neman Grodno tabela [32, 18, 9, 5, 39, 25, 45] jogos [32, 18, 9, 5, 39, 27, 45] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Torpedo Minsk tabela [32, 10, 10, 12, 27, 33, 30] jogos [32, 10, 10, 12, 29, 33, 30] (a tabela da Wikipédia fecha com os jogos)
- transfermarkt (calendário, saison_id 1992): 272 de 272 jogos casados pelo par e pelo placar; data só do transfermarkt: 272
- artilheiro Miroslav Romashchenko: por dois clubes na temporada (Wikipédia ru: "«Ведрич» Речица / «Днепр» Могилёв"): fica o primeiro, o Vedrich (o Rechitsa)
- artilheiro Miroslav Romashchenko (19 gols) pela Wikipédia ru e pelo transfermarkt (D-75); a lista da RSSSF dá Sergey Baranovsky 19

### 1993/94

- transfermarkt (calendário, saison_id 1993): 240 de 240 jogos casados pelo par e pelo placar; data só do transfermarkt: 240
- artilheiro por dois clubes na temporada (Dinamo 93,Dinamo M.): fica o primeiro, Dinamo 93

### 1994/95

- ordem da tabela: ordem da Wikipédia en e da Wikipédia ru; a RSSSF dá 9º Dynamo Brest, 10º Torpedo Mogilev, 11º Bobruisk, 12º Rechitsa

### 1995

- RSSSF rodada a rodada: 120 de 120 jogos da matriz com a rodada (0 com a data)
- transfermarkt (calendário, saison_id 1994): 120 de 120 jogos casados pelo par e pelo placar; W.O. sem jogo (fica sem data): 1; data só do transfermarkt: 119
- ordem da tabela: ordem da Wikipédia en e da Wikipédia ru; a RSSSF dá 10º Torpedo Mogilev, 11º Dynamo Brest

### 1996

- RSSSF rodada a rodada: 240 de 240 jogos da matriz com a rodada (0 com a data)
- transfermarkt (calendário, saison_id 1995): 240 de 240 jogos casados pelo par e pelo placar; data só do transfermarkt: 240
- ordem da tabela: ordem da Wikipédia en e da Wikipédia ru; a RSSSF dá 11º Torpedo Minsk, 12º Shakhtyor Soligorsk

### 1997

- RSSSF rodada a rodada: 240 de 240 jogos da matriz com a rodada (43 com a data)
- Ataka Minsk não está na temporada seguinte, mas não caiu: desistiu depois da temporada; não houve rebaixamento (RSSSF, witr97.html: "after the season Dnepr and Transmash merged into Dnepr-Transmash Mogilyov, while Ataka-Aura apparently withdrew; therefore no teams were relegated")
- Transmash Mogilev não está na temporada seguinte, mas não caiu: fundiu-se com o Dnepr Mogilev no Dnepr-Transmash; não houve rebaixamento (RSSSF, witr97.html: "after the season Dnepr and Transmash merged into Dnepr-Transmash Mogilyov ... therefore no teams were relegated")
- rebaixados (—) diferentes da marca da Wikipédia (Ataka Minsk, Transmash Mogilev)
- transfermarkt (calendário, saison_id 1996): 240 de 240 jogos casados pelo par e pelo placar; D-228 (sem data, intervalo): 10; D-245 (dia do tm no intervalo): 187

### 1998

- resultados anulados, fora do pacote: Dinamo-93 Minsk (o Dinamo-93 Minsk foi dissolvido e saiu do campeonato depois de 15 rodadas, e os resultados dele foram anulados (RSSSF, witr98.html: "Dinamo-93 Minsk were excluded at the half-way stage and record expunged: 15 4 6 5 19-23 18", e "[annulled]" nos jogos; Wikipédia: "They were excluded from the final table and their results were annulled"); os 15 jogos ficam fora, como na tabela oficial (escopo aprovado em 23/12/2026))
- placar diferente na RSSSF — Dynamo Brest x Torpedo Mogilev (rodada 11): matriz 1-1, RSSSF 0-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Torpedo Mogilev x Dynamo Brest (rodada 26): matriz 1-0, RSSSF 1-1 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 210 de 210 jogos da matriz com a rodada (63 com a data)
- transfermarkt: nomes sem um clube casado (Dinamo 93 Minsk): os jogos deles não dão data (o Dinamo-93 Minsk, com os resultados anulados, está fora do pacote)
- Dynamo Brest x Torpedo Mogilev: a data do transfermarkt (1998-09-27) poria um clube em dois jogos no mesmo dia: fica sem data
- transfermarkt (calendário, saison_id 1997): 210 de 210 jogos casados pelo par e pelo placar; D-228 (sem data, intervalo): 9; D-245 (dia do tm no intervalo): 33; data só do transfermarkt: 105; volta (dois jogos no mesmo dia): 1

### 1999

- 240 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- RSSSF — Dinamo Minsk x Torpedo Minsk: ogol 5-0, RSSSF 2-1
- RSSSF — Torpedo Minsk x Dinamo Minsk: ogol 1-2, RSSSF 0-5
- transfermarkt (calendário, saison_id 1998): 240 de 240 jogos casados pelo par e pelo placar
- artilheiro de uma fonte só, fora (D-75): Valery Stripeikis (21 gols, RSSSF); Wikipédia ru: Валерий Стрипейкис 22; transfermarkt: Valeriy Stripeikis 22
- artilheiro Valery Stripeikis (22 gols) pela Wikipédia ru e pelo transfermarkt (D-75); a lista da RSSSF dá Valery Stripeikis 21

### 2000

- a matriz da Wikipédia inverte o mando do par Belshina x Lokomotiv-96 (o FC Vitebsk): dá Belshina 0-2 e Vitebsk 0-3; o ogol e a RSSSF dão Belshina 3-0 Lokomotiv-96 na 2ª rodada (witr00.html, com os autores do Belshina) e Lokomotiv-96 2-0 Belshina na 17ª (a RSSSF repete a 17ª rodada com esse par invertido, "Belshyna 0-2 Lakamatyu-96"); fica o ogol, e as tabelas não mudam
- 240 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Belshina Bobruisk x Vitebsk: ogol 3-0; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Vitebsk x Belshina Bobruisk: ogol 2-0; Wikipédia 0-3
- RSSSF — Belshina Bobruisk x Vitebsk: ogol 3-0, RSSSF 0-2
- transfermarkt (calendário, saison_id 1999): 240 de 240 jogos casados pelo par e pelo placar

### 2001

- 182 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- RSSSF — Gomel x Belshina Bobruisk: ogol 3-2, RSSSF 2-2
- tabela da RSSSF x jogos — Belshina Bobruisk tabela [26, 17, 5, 4, 43, 19, 56] jogos [26, 17, 4, 5, 43, 20, 55] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Gomel tabela [26, 12, 6, 8, 35, 24, 42] jogos [26, 13, 5, 8, 36, 24, 44] (a tabela da Wikipédia fecha com os jogos)
- transfermarkt (calendário, saison_id 2000): 182 de 182 jogos casados pelo par e pelo placar
- ordem da tabela: ordem da Wikipédia en e da Wikipédia ru; a RSSSF dá 6º Slavia Mozyr, 7º Gomel

### 2002

- 182 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- RSSSF — BATE Borisov x Neman Grodno: ogol 2-1, RSSSF 1-0
- transfermarkt (calendário, saison_id 2001): 182 de 182 jogos casados pelo par e pelo placar

### 2003

- 240 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- transfermarkt (calendário, saison_id 2002): 240 de 240 jogos casados pelo par e pelo placar

### 2004

- 240 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- RSSSF — Torpedo Minsk x Vitebsk: ogol 2-1, RSSSF 1-0
- Torpedo Minsk não está na temporada seguinte, mas não caiu: 6º; perdeu o patrocínio e acabou antes de 2005 (RSSSF, witr05.html: "Tarpeda-SKA Minsk have ceased to be due to lack of financing"; Wikipédia: "lost financial support from their sponsor in early 2005 ... had to relegate to Second League")
- rebaixados (Belshina Bobruisk, Vitebsk) diferentes da marca da Wikipédia (Belshina Bobruisk, Torpedo Minsk, Vitebsk)
- transfermarkt (calendário, saison_id 2003): 240 de 240 jogos casados pelo par e pelo placar
- ordem da tabela: ordem da Wikipédia en e da Wikipédia ru; a RSSSF dá 14º Vitebsk, 15º Partizan Minsk

### 2005

- 97 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- Dynamo Brest x Gomel (2005-09-11): fica 1-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-1, que fecha pior com as tabelas
- BATE Borisov x Slavia Mozyr (2005-09-17): fica 2-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-0, que fecha pior com as tabelas
- SKA-1938 Minsk x Partizan Minsk (2005-10-30): fica 1-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-1, que fecha pior com as tabelas
- SKVICh Minsk x Naftan Novopolotsk (2005-11-05): fica 0-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-1, que fecha pior com as tabelas
- BATE Borisov x Dynamo Brest (2005-11-05): fica 2-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-1, que fecha pior com as tabelas
- Dynamo Brest x Darida Minsk Raion: o ogol dá 2004-04-17 (fora da temporada); fica 2005-04-17, o mesmo dia e mês no ano da temporada (perto dos outros jogos da rodada 1)
- transfermarkt (calendário, saison_id 2004): 182 de 182 jogos casados pelo par e pelo placar; 2 fontes contra o ogol: 5

### 2006

- Partizan x Neman (BLR1-006): o ogol e a matriz da Wikipédia (en) dão Partizan 3-0 Neman (28/05) e Neman 2-0 Partizan (16/09); o transfermarkt e a RSSSF (witr06.html), Partizan 0-2 Neman (28/05) e Neman 0-3 Partizan (17/09). Duas fontes contra duas, e a Wikipédia ru não tem a matriz de 2006: fica como está (a tabela não muda com nenhum dos dois lados)
- Shakhtyor e MTZ-RIPA (o Partizan) empataram em pontos (51), vitórias (16) e no confronto direto (2-0 e 1-3); o Shakhtyor fica em 3º pelo gol fora de casa no confronto (RSSSF, witr06.html: "1 ag" e "0 ag"), critério que o cálculo não tem; a ordem é a oficial
- 2 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- Dinamo Minsk x Shakhtyor Soligorsk: data corrigida para 2006-07-31 (o ogol dá 25/04/2006, o dia do Dinamo Minsk 0-2 Shakhtyor da 2ª rodada (os dois clubes ficavam com dois jogos no mesmo dia); a RSSSF (witr06.html) dá a 15ª rodada em 31/07)
- Dinamo Minsk 2-0 Shakhtyor Soligorsk (2006-07-31): fica Shakhtyor Soligorsk 0-2 Dinamo Minsk (o ogol repete neste jogo o Dinamo Minsk 0-2 Shakhtyor de 25/04 (2ª rodada), com a data dele; a RSSSF (witr06.html, 15ª rodada, 2006-07-31) e a matriz da Wikipédia dão Shakhtyor Soligorsk 0-2 Dinamo Minsk)
- RSSSF — Partizan Minsk x Neman Grodno: ogol 3-0, RSSSF 0-2
- RSSSF — Neman Grodno x Partizan Minsk: ogol 2-0, RSSSF 0-3
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Shakhtyor Soligorsk', 'Partizan Minsk'])
- transfermarkt (calendário, saison_id 2005): 180 de 182 jogos casados pelo par e pelo placar

### 2007

- Darida Minsk Raion 1-1 Smorgon (2007-05-26): fica Smorgon 1-1 Darida Minsk Raion (o ogol dá Darida Minsk Raion 1-1 Smorgon; a RSSSF (witr07.html, 7ª rodada, 2007-05-26) e a matriz da Wikipédia dão Smorgon 1-1 Darida Minsk Raion)
- Smorgon 0-1 Darida Minsk Raion (2007-09-22): fica Darida Minsk Raion 1-0 Smorgon (o ogol dá Smorgon 0-1 Darida Minsk Raion; a RSSSF (witr07.html, 20ª rodada, 2007-09-22) e a matriz da Wikipédia dão Darida Minsk Raion 1-0 Smorgon)
- transfermarkt (calendário, saison_id 2006): 182 de 182 jogos casados pelo par e pelo placar; 2 fontes contra o ogol: 2

### 2008

- Darida Minsk Raion x Smorgon (2008-07-05): fica 0-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-2, que fecha pior com as tabelas
- Gomel x Partizan Minsk (2008-11-16): fica 2-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 3-1, que fecha pior com as tabelas
- transfermarkt (calendário, saison_id 2007): 240 de 240 jogos casados pelo par e pelo placar; 2 fontes contra o ogol: 4; data só do transfermarkt: 1; rodada do tm e da RSSSF: 1

### 2009

- Neman Grodno 2-1 Dnepr Mogilev (2009-08-16): fica Dnepr Mogilev 1-2 Neman Grodno (o ogol dá Neman Grodno 2-1 Dnepr Mogilev; a RSSSF (witr09.html, 15ª rodada, 2009-08-16) e a matriz da Wikipédia dão Dnepr Mogilev 1-2 Neman Grodno)
- Gomel 0-4 Torpedo-BelAZ Zhodino (2009-09-23): fica Torpedo-BelAZ Zhodino 4-0 Gomel (o ogol dá Gomel 0-4 Torpedo-BelAZ Zhodino; a RSSSF (witr09.html, 20ª rodada, 2009-09-23) e a matriz da Wikipédia dão Torpedo-BelAZ Zhodino 4-0 Gomel)
- Mikashevichi x Neman Grodno (2009-05-23): fica 3-0, decidido fora de campo (nota da matriz da Wikipédia); o ogol dá 1-1
- tabela da Wikipédia x jogos — Gomel tabela [26, 8, 5, 13, 31, 48, 29] jogos [26, 8, 5, 13, 31, 47, 29] (a tabela da RSSSF fecha com os jogos)
- transfermarkt (calendário, saison_id 2008): 182 de 182 jogos casados pelo par e pelo placar

### 2010

- transfermarkt (calendário, saison_id 2009): 192 de 198 jogos casados pelo par e pelo placar

### 2011

- transfermarkt (calendário, saison_id 2010): 188 de 198 jogos casados pelo par e pelo placar

### 2012

- nos três jogos em que o ogol diverge da matriz da Wikipédia (o mando de Gomel x Naftan e Naftan x Gomel, o placar do Dynamo Brest x Slavia do 3º turno), a tabela cruzada da RSSSF (witr2012.html, sem as rodadas) dá o mesmo que a matriz: Gomel 0-0 Naftan e Naftan 0-1 Gomel nos dois primeiros turnos, Brest 2-0 Slavia no 3º
- 1 jogo do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): fica sem hora, com a data do ogol, que pode estar um dia antes
- Naftan Novopolotsk x Gomel (2012-04-10): fica Gomel 0-0 Naftan Novopolotsk (mando da matriz da Wikipédia); o ogol dá Naftan Novopolotsk 0-0 Gomel
- Gomel x Naftan Novopolotsk (2012-06-23): fica Naftan Novopolotsk 0-1 Gomel (mando da matriz da Wikipédia); o ogol dá Gomel 1-0 Naftan Novopolotsk
- Dynamo Brest x Slavia Mozyr (2012-11-25): fica 2-0 pela matriz da Wikipédia; o ogol dá 0-0, que fecha pior com as tabelas
- transfermarkt (calendário, saison_id 2011): 160 de 165 jogos casados pelo par e pelo placar

### 2013

- a tabela da RSSSF dá ao Belshina 47 pontos, com os 6 tirados pela federação em 06/11/2013; a da Wikipédia em inglês dá 53, sem a punição; a classificação fica com os 47 (PONTOS_OFICIAIS, confirmados pela Wikipédia em russo), e o Belshina segue em 7º
- tabela da RSSSF x jogos — Belshina Bobruisk tabela [32, 15, 8, 9, 42, 38, 47] jogos [32, 15, 8, 9, 42, 38, 53] (a tabela da Wikipédia fecha com os jogos)
- transfermarkt (calendário, saison_id 2012): 132 de 132 jogos casados pelo par e pelo placar; 2 fontes contra o ogol: 6

### 2014

- transfermarkt (calendário, saison_id 2013): 132 de 132 jogos casados pelo par e pelo placar
- ordem da tabela (fase regular): ordem da RSSSF e da Wikipédia ru; a Wikipédia en dá 4º Gomel, 5º Shakhtyor Soligorsk (fora da classificação final)

### 2015

- BATE Borisov 0-0 Shakhtyor Soligorsk (2015-05-16): fica Shakhtyor Soligorsk 0-0 BATE Borisov (o ogol dá BATE Borisov 0-0 Shakhtyor Soligorsk (e BATE 1-1 Shakhtyor na 19ª rodada); a RSSSF (witr2015.html, 6ª rodada, 2015-05-16) e a matriz da Wikipédia dão Shakhtyor Soligorsk 0-0 BATE Borisov)
- transfermarkt (calendário, saison_id 2014): 182 de 182 jogos casados pelo par e pelo placar; 2 fontes contra o ogol: 2; rodada do tm e da RSSSF: 2

### 2016

- Dinamo Minsk x Gorodeya: data corrigida para 2016-08-08 (o ogol dá 06/08/2016 e troca o mando; a RSSSF (witr2016.html) dá a 17ª rodada em 08/08)
- Dinamo Minsk 0-0 Gorodeya (2016-08-08): fica Gorodeya 0-0 Dinamo Minsk (o ogol dá Dinamo Minsk 0-0 Gorodeya; a RSSSF (witr2016.html, 17ª rodada, 2016-08-08) e a matriz da Wikipédia dão Gorodeya 0-0 Dinamo Minsk)
- Slutsk x Torpedo-BelAZ Zhodino: data corrigida para 2016-08-08 (o ogol dá 06/08/2016 e troca o mando; a RSSSF (witr2016.html) dá a 17ª rodada em 08/08)
- Slutsk 0-2 Torpedo-BelAZ Zhodino (2016-08-08): fica Torpedo-BelAZ Zhodino 2-0 Slutsk (o ogol dá Slutsk 0-2 Torpedo-BelAZ Zhodino; a RSSSF (witr2016.html, 17ª rodada, 2016-08-08) e a matriz da Wikipédia dão Torpedo-BelAZ Zhodino 2-0 Slutsk)
- Naftan Novopolotsk 0-2 Slavia Mozyr (2016-08-06): fica Slavia Mozyr 2-0 Naftan Novopolotsk (o ogol dá Naftan Novopolotsk 0-2 Slavia Mozyr; a RSSSF (witr2016.html, 17ª rodada, 2016-08-06) e a matriz da Wikipédia dão Slavia Mozyr 2-0 Naftan Novopolotsk)
- Isloch Minsk Raion x Dynamo Brest (2016-04-30): fica 0-3 (resultado mudado pela federação, depois da investigação de manipulação de resultados; em campo, 2-4, o placar do ogol (RSSSF, witr2016.html: "Isloch awd Dynama-Brest [awarded 0-3; originally 2-4]"; nota da matriz da Wikipédia: "originally ended 2–4 and was later changed to 0–3 as a result of match fixing investigation"))
- transfermarkt (calendário, saison_id 2015): 240 de 240 jogos casados pelo par e pelo placar; 2 fontes contra o ogol: 8

### 2017

- 1 jogo do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): fica sem hora, com a data do ogol, que pode estar um dia antes
- Krumkachy Minsk não está na temporada seguinte, mas não caiu: excluído em março de 2018, antes da temporada, por não entregar os documentos da licença e não pagar os salários (RSSSF, witr2018.html: "Tarpeda Minsk replaced Krumkachy Minsk who were excluded in March 2018 after missing several deadlines for providing licensing documents and paying salary debts")
- rebaixados (Naftan Novopolotsk, Slavia Mozyr) diferentes da marca da Wikipédia (Krumkachy Minsk, Naftan Novopolotsk, Slavia Mozyr)
- transfermarkt (calendário, saison_id 2016): 240 de 240 jogos casados pelo par e pelo placar

### 2018

- placar diferente na matriz da Wikipédia — BATE Borisov x Dnepr Mogilev: ogol 3-1; Wikipédia 2-0
- tabela da RSSSF x jogos — Smolevichi tabela [30, 5, 9, 16, 35, 40, 24] jogos [30, 5, 9, 16, 21, 39, 24] (a tabela da Wikipédia fecha com os jogos)
- Luch Minsk não está na temporada seguinte, mas não caiu: fundiu-se com o Dnepr Mogilev (o Dnyapro Mogilev de 2019), que jogou a 1ª divisão de 2019 (RSSSF, witr2018.html: "in March 2019, Luch Minsk merged with Dnyapro Mahilyou into Dnyapro Mahilyou, thus enabling the Mahilyou club to remain at the top level")
- rebaixados (Smolevichi) diferentes da marca da Wikipédia (Dnepr Mogilev, Smolevichi)
- Dnepr Mogilev na zona de queda e na temporada seguinte, sem a marca: rebaixado em campo, readmitido (D-18 d)
- transfermarkt (calendário, saison_id 2017): 240 de 240 jogos casados pelo par e pelo placar; 2 fontes contra o ogol: 1

### 2019

- Isloch Minsk Raion x Torpedo Minsk (2019-08-09): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Torpedo Minsk x Vitebsk (2019-08-17): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Dinamo Minsk x Torpedo Minsk (2019-08-25): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Torpedo Minsk x Torpedo-BelAZ Zhodino (2019-08-31): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Dnepr Mogilev x Torpedo Minsk (2019-09-14): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Torpedo Minsk x BATE Borisov (2019-09-22): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Dynamo Brest x Torpedo Minsk (2019-09-28): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Torpedo Minsk x Slavia Mozyr (2019-10-05): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Minsk x Torpedo Minsk (2019-10-19): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Torpedo Minsk x Gorodeya (2019-10-26): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Torpedo Minsk x Shakhtyor Soligorsk (2019-10-29): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Torpedo Minsk x SKA-1938 Minsk (2019-11-01): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Neman Grodno x Torpedo Minsk (2019-11-09): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Torpedo Minsk x Slutsk (2019-11-24): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Gomel x Torpedo Minsk (2019-12-01): DA no ogol; fica 3-0 pela matriz da Wikipédia
- 15 W.O. ("DA" no ogol) sem data: não houve jogo, e a data do ogol (a marcada) fica na observação
- Torpedo Minsk não está na temporada seguinte, mas não caiu: desistiu no meio da temporada, por problemas financeiros, com os jogos restantes dados por 0-3 contra ele (RSSSF, witr2019.html: "Tarpeda Minsk withdrew halfway the season for financial reasons; all remaining matches were awarded 0-3 losses against them")
- rebaixados (Dnepr Mogilev, Gomel) diferentes da marca da Wikipédia (Dnepr Mogilev, Gomel, Torpedo Minsk)
- transfermarkt (calendário, saison_id 2018): 240 de 240 jogos casados pelo par e pelo placar; 2 fontes contra o ogol: 1

### 2020

- o Slutsk x Smolevichi da 30ª rodada não foi jogado (o Slutsk em quarentena) e valeu 0-3 para o Smolevichi: a tabela da RSSSF conta o W.O., a da Wikipédia deixa os dois com 29 jogos (o pacote fica com a RSSSF)
- Slutsk x Smolevichi (2020-11-28): fica 0-3 (W.O. dado ao Smolevichi: o Slutsk estava em quarentena pela covid e o jogo da 30ª rodada não foi disputado ("ANU" no ogol, sem placar; "–" na matriz da Wikipédia); RSSSF, witr2020.html: "Sluck 0-3 Smaliavičy [Technical result. FC Sluck are on a coronavirus lockdown"; a tabela da RSSSF conta o 0-3, a da Wikipédia dá 29 jogos aos dois)
- tabela da Wikipédia x jogos — Slutsk tabela [29, 8, 3, 18, 31, 55, 27] jogos [30, 8, 3, 19, 31, 58, 27] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Smolevichi tabela [29, 3, 5, 21, 27, 72, 14] jogos [30, 4, 5, 21, 30, 72, 17] (a tabela da RSSSF fecha com os jogos)
- 240 jogos para 16 clubes (esperados 239)
- Gorodeya não está na temporada seguinte, mas não caiu: dissolvido no inverno, depois da saída do patrocinador (RSSSF, witr2021.html: "FC Haradzieja were disbanded in winter due to withdrawal of their main sponsor")
- rebaixados (Belshina Bobruisk, Smolevichi) diferentes da marca da Wikipédia (Belshina Bobruisk, Gorodeya, Smolevichi)
- transfermarkt (calendário, saison_id 2019): 239 de 240 jogos casados pelo par e pelo placar

### 2021

- Sputnik Rechitsa 2-1 BATE Borisov (2021-05-19): fica BATE Borisov 2-1 Sputnik Rechitsa (o ogol troca o mando dos dois jogos do par (e as rodadas); a RSSSF (witr2021.html) dá BATE 2-1 Sputnik na 10ª rodada, em 19/05, e Sputnik 0-3 BATE (W.O.) na 25ª, em 01/10)
- BATE Borisov x Sputnik Rechitsa (2021-05-19): rodada 10, não R25 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF (witr2021.html) dá a 10ª rodada)
- BATE Borisov None-None Sputnik Rechitsa (2021-10-01): fica Sputnik Rechitsa None-None BATE Borisov (o ogol troca o mando dos dois jogos do par (e as rodadas); a RSSSF (witr2021.html) dá Sputnik 0-3 BATE (W.O., depois da saída do Sputnik) na 25ª rodada)
- Sputnik Rechitsa x BATE Borisov (2021-10-01): rodada 25, não R10 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF (witr2021.html) dá a 25ª rodada)
- Dynamo Brest x Sputnik Rechitsa (2021-07-16): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Sputnik Rechitsa x Gomel (2021-07-23): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Minsk x Sputnik Rechitsa (2021-07-30): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Sputnik Rechitsa x SKA-1938 Minsk (2021-08-13): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Isloch Minsk Raion x Sputnik Rechitsa (2021-08-20): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Sputnik Rechitsa x Smorgon (2021-08-27): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Shakhtyor Soligorsk x Sputnik Rechitsa (2021-09-10): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Sputnik Rechitsa x Football Center Brest (2021-09-17): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Slavia Mozyr x Sputnik Rechitsa (2021-09-24): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Sputnik Rechitsa x BATE Borisov (2021-10-01): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Sputnik Rechitsa x Neman Grodno (2021-10-15): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Dinamo Minsk x Sputnik Rechitsa (2021-10-22): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Sputnik Rechitsa x Torpedo-BelAZ Zhodino (2021-11-05): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Vitebsk x Sputnik Rechitsa (2021-11-20): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Sputnik Rechitsa x Slutsk (2021-11-28): DA no ogol; fica 0-3 pela matriz da Wikipédia
- 15 W.O. ("DA" no ogol) sem data: não houve jogo, e a data do ogol (a marcada) fica na observação
- placar diferente na matriz da Wikipédia — Minsk x Neman Grodno: ogol 0-4; Wikipédia 0-5
- placar diferente na matriz da Wikipédia — Neman Grodno x Dynamo Brest: ogol 0-1; Wikipédia 0-2
- Football Center Brest não está na temporada seguinte, mas não caiu: o Rukh Brest desistiu antes de 2022, por problemas financeiros (RSSSF, witr2022.html: "Ruch Brest withdrew due to financial troubles, replaced with Dniapro")
- Sputnik Rechitsa não está na temporada seguinte, mas não caiu: desistiu depois da 15ª rodada e foi dissolvido, com os jogos do returno dados por 0-3 contra ele (RSSSF, witr2021.html: "They withdrew after Round 15, in all the second half matches they are to be awarded 0-3 defeats"; "Withdrew and disbanded")
- transfermarkt (calendário, saison_id 2020): 240 de 240 jogos casados pelo par e pelo placar

### 2022

- a tabela da Wikipédia conta o 4-1 de campo do Shakhtyor x Belshina da 30ª rodada (o Shakhtyor com 20 vitórias, 55-17 e 65 pontos); a da RSSSF e o pacote, a derrota para os dois (19 vitórias e 62 pontos), como o escopo aprovado. A RSSSF ainda conta 3 gols contra cada um nesse jogo (o Shakhtyor 51-19, o Belshina 36-49); o pacote grava a derrota para os dois sem gols (plano de coleta, 2.2), e os gols sofridos dos dois ficam 3 abaixo dela
- Shakhtyor Soligorsk x Belshina Bobruisk (2022-11-12): derrota para os dois, sem placar (4-1 em campo, o placar do ogol): o Shakhtyor x Belshina da 30ª rodada de 2022 (4-1 em campo) virou derrota técnica para os dois, por manipulação de resultados (RSSSF, witr2022.html: "Šachcior -/- BielŠyna [Technical defeat both teams for match-fixing. Original score (4-1) canceled"); a tabela da RSSSF conta a derrota para os dois, a da Wikipédia o 4-1 (escopo aprovado em 23/12/2026, como o APOEL x Omonia de 2008/09 no cyp-1)
- Gomel x Neman Grodno (2022-07-03): DA no ogol; fica 3-0 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Shakhtyor Soligorsk x Belshina Bobruisk: ogol None-None; Wikipédia 4-1
- tabela da Wikipédia x jogos — Shakhtyor Soligorsk tabela [30, 20, 5, 5, 55, 17, 65] jogos [30, 19, 5, 6, 51, 16, 62]
- tabela da Wikipédia x jogos — Belshina Bobruisk tabela [30, 6, 12, 12, 37, 50, 30] jogos [30, 6, 12, 12, 36, 46, 30]
- tabela da RSSSF x jogos — Shakhtyor Soligorsk tabela [30, 19, 5, 6, 51, 19, 62] jogos [30, 19, 5, 6, 51, 16, 62]
- tabela da RSSSF x jogos — Belshina Bobruisk tabela [30, 6, 12, 12, 36, 49, 30] jogos [30, 6, 12, 12, 36, 46, 30]
- sem campeão: o título do Shakhtyor Soligorsk, 1º em campo, foi cassado em 11/05/2023 por manipulação de resultados, e a federação declarou que não houve campeão; a prata do Energetik-BGU (o SKA-1938) também foi cassada (RSSSF, witrchamp.html: "the top-2 finishers of the 2022 season were both found guilty of match fixing and the championship title of Shakhtsyor was revoked"; witr2022.html: "Disqualified" nos dois; escopo aprovado em 23/12/2026); a classificação fica na ordem de campo, com o Shakhtyor em 1º
- transfermarkt (calendário, saison_id 2021): 239 de 239 jogos casados pelo par e pelo placar

### 2023

- Gomel x Belshina Bobruisk: data corrigida para 2023-10-29 (o ogol repete neste jogo o Gomel 2-0 Belshina de 03/06 (11ª rodada); a RSSSF (witr2023.html) dá Belshina 0-2 Gomel em 29/10, na 26ª rodada)
- Gomel 2-0 Belshina Bobruisk (2023-10-29): fica Belshina Bobruisk 0-2 Gomel (o ogol repete neste jogo o Gomel 2-0 Belshina de 03/06 (11ª rodada); a RSSSF (witr2023.html) dá Belshina 0-2 Gomel em 29/10, na 26ª rodada (a matriz da Wikipédia também))
- Slutsk x Naftan Novopolotsk (2023-06-10): rodada 12, não R27 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF (witr2023.html) dá a 12ª rodada)
- Slutsk 3-1 Naftan Novopolotsk (2023-11-04): fica Naftan Novopolotsk 2-1 Slutsk (o ogol repete neste jogo o Slutsk 3-1 Naftan de 10/06; a RSSSF (witr2023.html) dá Naftan 2-1 Slutsk em 04/11, na 27ª rodada (a matriz da Wikipédia também))
- Naftan Novopolotsk x Slutsk (2023-11-04): rodada 27, não R12 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF (witr2023.html) dá a 27ª rodada)
- Naftan Novopolotsk x Smorgon (2023-09-24): fica 3-0 (W.O. dado ao Naftan; em campo, 2-2, o placar do ogol e da matriz da Wikipédia (RSSSF, witr2023.html: "Naftan 3-0 FC Smarhoń [Technical result. Original score (2-2) canceled"; as tabelas da Wikipédia e da RSSSF contam o 3-0))
- placar diferente na matriz da Wikipédia — Naftan Novopolotsk x Smorgon: ogol 3-0; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Torpedo-BelAZ Zhodino x Slutsk: ogol 1-1; Wikipédia 0-1
- transfermarkt (calendário, saison_id 2022): 210 de 210 jogos casados pelo par e pelo placar; 2 fontes contra o ogol: 1

### 2024

- o Shakhtyor Soligorsk (16º e último, com 20 pontos a menos pela manipulação de resultados de 2022) caiu em campo (RSSSF, witr2024.html: "Relegated"); a Wikipédia não lhe põe a marca porque o clube acabou depois da temporada ("folded after being excluded due to financial issues")
- 2 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- Minsk x Smorgon: data corrigida para 2024-04-05 (o ogol dá 18/08/2024, o dia do Smorgon 1-1 Minsk (18ª rodada), e o Minsk e o Smorgon ficavam com dois jogos no mesmo dia; a RSSSF (witr2024.html) dá a 3ª rodada em 05/04)
- rebaixados (Dnepr Mogilev, Shakhtyor Soligorsk) diferentes da marca da Wikipédia (Dnepr Mogilev)
- transfermarkt (calendário, saison_id 2023): 240 de 240 jogos casados pelo par e pelo placar; 2 fontes contra o ogol: 1

### 2025

- Minsk x Gomel: data corrigida para 2025-08-29 (o ogol repete neste jogo o Minsk 1-0 Gomel de 18/04 (5ª rodada); a RSSSF (witr2025.html) dá Gomel 1-1 Minsk em 29/08, na 20ª rodada)
- Minsk 1-0 Gomel (2025-08-29): fica Gomel 1-1 Minsk (o ogol repete neste jogo o Minsk 1-0 Gomel de 18/04 (5ª rodada); a RSSSF (witr2025.html) dá Gomel 1-1 Minsk em 29/08, na 20ª rodada (a matriz da Wikipédia também))
- Slavia Mozyr x Neman Grodno: data corrigida para 2025-10-25 (o ogol dá 31/10/2025, e o Neman e o Slavia ficavam com dois jogos no mesmo dia (o da 27ª rodada); a RSSSF (witr2025.html) dá a 26ª rodada em 25/10)
- transfermarkt (calendário, saison_id 2024): 240 de 240 jogos casados pelo par e pelo placar; 2 fontes contra o ogol: 42

### 2026

- Gomel x Isloch Minsk Raion (2026-05-08): rodada 7, não R22 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF (witr2026.html) dá a 7ª rodada)
- Gomel 2-0 Isloch Minsk Raion (2026-09-13): fica Isloch Minsk Raion 2-1 Gomel (o ogol repete neste jogo o Gomel 2-0 Isloch de 08/05; a RSSSF (witr2026.html) dá Isloch 2-1 Gomel em 13/09, na 22ª rodada (a matriz da Wikipédia também))
- Isloch Minsk Raion x Gomel (2026-09-13): rodada 22, não R7 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF (witr2026.html) dá a 22ª rodada)
- transfermarkt (calendário, saison_id 2025): 240 de 240 jogos casados pelo par e pelo placar; 2 fontes contra o ogol: 1

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_blr.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026: o FC Dinamo Brest (1992 a 2018, e o FK Brest de 2012) com o FC Dynamo Brest; o SKB-Lokomotiv e o Lokomotiv Vitebsk de 1992 a 1994/95 com o FC Lokomotiv Vitebsk (1986); o Zvezda-BGU e o Energetik-BGU com o FC SKA-1938 Minsk; o Rukh Brest com o Football Center Brest; o Granit com o FC Mikashevichi; o Lokomotiv Minsk de 2003 a 2008 com o FC SKVICh Minsk; o Vedrich com o FC Rechitsa-2014 (chave "Rechitsa"). O clube de Mogilev num cadastro só (D-238, 26/12/2026): o Dnepr Mogilev, com "Dnyapro Mogilev" como nome da época em 2019 (o ano depois da fusão com o Luch Minsk). Separados, por serem artigos diferentes: o FC Vitebsk (KIM, Dvina, Lokomotiv-96) e o Lokomotiv Vitebsk (1986); o FC Vitebsk e o Maxline Vitebsk (o ML, campeão de 2025 e 2026); o FC Bobruisk (Traktor, Fandok) e o Belshina (Shinnik); o Dinamo-93 (o Belarus Minsk de 1992/93) e o Dinamo Minsk. O MTZ-RIPA e o Partizan são o mesmo artigo (Partizan Minsk), como o MPKC e o Slavia Mozyr.
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes curtos das rodadas da RSSSF ("Dinamo Mi", "Lok 96", "Tarpeda-Bie", "Pramień" = Luch) entre os clubes da temporada (`nome_rs_curto`); os que mudam de clube com a temporada ("Lokomotiv Vitebsk", "Lakamatyu") em `clubes.esd`, e o "Traktor Minsk" que a RSSSF dá em 1992 (o Traktor Bobruisk da Wikipédia) em `RSSSF_APELIDOS_T`.
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`; os nomes da época (D-03: KIM Vitebsk, MPKC Mozyr, MTZ-RIPO Minsk, Zvezda-VA-BGU e Energetik-BGU, Dnepr-Transmash, Shinnik...) saem da 1ª tabela da Wikipédia de cada temporada pela regra comum (`epocas.epocas`), como "epoca:".

## O que não deu para coletar

- **Datas de 1992 a 1998:** o ogol não tem os jogos, a matriz da Wikipédia não tem datas e a RSSSF não tem datas de 1992 a 1996 (de 1992 a 1994/95, nem as rodadas); em 1997, só a faixa de dias de cada rodada, e em 1998 só parte das rodadas tem a data. Desde 26/12/2026, as datas vêm do transfermarkt, menos em 1994/95 (o transfermarkt não tem a temporada), nos W.O. sem jogo, no 1992 Starye Dorogi 2-0 Rechitsa (0-0 no transfermarkt, placar que não fecha com as tabelas) e nas rodadas de intervalo de 1997 e 1998 em que o transfermarkt põe os jogos fora do intervalo ou todos num dia só (D-228, com a nota).
- **Autores dos gols:** a RSSSF não tem os autores de 1992 a 1996, de 1998, de 2007 depois da 7ª rodada nem de 2008 a 2017; nos outros anos, ficam só os jogos em que a conta fecha com o placar. Sem a ESPN, sem cartões.
- **Datas de 2011 e 2012 na RSSSF:** as páginas só têm a tabela e a tabela cruzada; as datas e as rodadas são as do ogol.
