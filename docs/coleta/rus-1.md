# Campeonato Russo — coleta de dados

Gerado por `python coleta/rus-1/importar.py`. Pacote em `data/coleta/rus-1/pacote/`.

**Edições:** 34, de 1992 a 2025/26: a liga da Rússia depois da URSS. A Top Liga (1992 a 1997), a Top Divisão (1998 a 2001) e a Premier Liga (desde 2002). Ano civil de 1992 a 2010; 2011/12, de 18 meses (março de 2011 a maio de 2012), fez a passagem para o outono-primavera (desde 2012/13). Ficam de fora a liga soviética (1936 a 1991, competição à parte), as barragens com a 2ª divisão e 2026/27.

**Total:** 8516 jogos (8516 com data, 5185 com hora de Moscou: 4633 pela ESPN e 552 pelo ogol, que vem no horário de Brasília; 8514 com rodada), 21311 gols (11467 com o autor, pela ESPN, desde 2007), 21321 cartões (ESPN), 53 clubes.

**Fontes:**
- ogol (zerozero, "liga-russa"): base dos jogos em todas as edições, com data, rodada e, desde 2004, hora (no horário de Brasília; em 2004, quase toda a meia-noite que ele põe quando não tem a hora); calendários em `data/cache/ogol-rus-1/`;
- Wikipédia (en): a matriz de resultados (conferência jogo a jogo; em 1992, a base dos jogos, com as datas do ogol) e as tabelas (ordem oficial, punições, notas);
- RSSSF: a página de cada temporada (tablesr/rus92.html a rus09.html, rus2010.html, rus2012.html = 2011/12 a rus2026.html, em UTF-16): as tabelas, os jogos rodada a rodada (voto na conferência do ogol; a rodada certa dos grupos finais de 2011/12; a data dos jogos remarcados até 2006, que o ogol deixa no dia da rodada; as notas dos resultados dados fora de campo), a lista de campeões (ruschamp.html) e a de artilheiros (rustops.html);
- ESPN ("rus.1", um dia por consulta): autores dos gols, cartões, estádio e público, desde 2007;
- transfermarkt (revisão de 26/12/2026, RUS1-004): o calendário de 1992 a 2006 (gesamtspielplan RU1, em `data/coleta/rus-1/transfermarkt/cal/`), a 3ª fonte das datas;
- Wikipédia (ru) (revisão de 26/12/2026, RUS1-001/002): a tabela de cada temporada (em `data/coleta/rus-1/wikipedia_ru/`), a 3ª fonte da ordem oficial.

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Resultado dado fora de campo (nota da RSSSF): fica o placar técnico, com o de campo na observação. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo: só a zona de queda e o play-off perdido são rebaixamento (D-18); quem saiu fora da zona tem o motivo em `NAO_REBAIXADOS`, e o da zona que ficou, em `READMITIDOS` ("rebaixado em campo, readmitido"). Ordem: a da tabela da Wikipédia en, menos quando a RSSSF e a Wikipédia ru concordam noutra (`ordem.ordem_oficial`; 1993, 2001 e 2006), com a trava "pontos fora de ordem" do teste de carga. 1992: os números das tabelas publicadas dos grupos finais (D-74, `ULTIMA_FASE`). Pontos: 2 por vitória até 1994, 3 desde 1995. Datas: até 2006, o dia do transfermarkt e da RSSSF quando os dois concordam noutro dia que o do ogol (o ogol dá o dia da rodada; `datas.data_por_fontes`); sem o transfermarkt, a da RSSSF quando fica a 2 dias ou mais da do ogol (o jogo remarcado); desde 2007, a ESPN desempata. As regras de intervalo de datas (D-228, D-245, D-246) não entram: a data vem sempre do ogol, que dá o dia; o intervalo e o "?" da RSSSF ficam fora da comparação. Artilheiros: a lista da RSSSF (leitor comum `artilheiros_rsssf`), só com a 2ª fonte, a tabela da Wikipédia en (D-75). Hora: a de Moscou (a da ESPN ou a do ogol convertida do horário de Brasília).

**Formatos:** 1992, dois grupos de 10 (turno e returno) e depois o grupo do título (8) e o do rebaixamento (12), cada clube contra os do outro grupo, levando os jogos da 1ª fase com os do mesmo grupo. De 1993 a 2010 e desde 2012/13, pontos corridos em turno e returno (18 clubes em 1993, 1996 e 1997; 16 nos outros anos). 2011/12: 30 rodadas e depois o grupo do título e o do rebaixamento (8 cada, mais 14 rodadas), com os pontos levados. 1996 e 2002: o título decidido num jogo extra (a final Spartak x Alania e o jogo de ouro CSKA x Lokomotiv), na fase "Desempate da final".

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 13 tabelas, confronto direto em 17, número de vitórias em 9).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1992 | 20 | 284 | 714 | 0 | 8 / 0 | Spartak Moscow | — |
| 1993 | 18 | 306 | 797 | 0 | 2 / 0 | Spartak Moscow | — |
| 1994 | 16 | 240 | 590 | 0 | 2 / 0 | Spartak Moscow | — |
| 1995 | 16 | 240 | 701 | 0 | 1 / 1 | Spartak Vladikavkaz | — |
| 1996 | 18 | 307 | 805 | 0 | 2 / 0 | Spartak Moscow | — |
| 1997 | 18 | 306 | 716 | 0 | 2 / 0 | Spartak Moscow | KAMAZ Naberezhnye Chelny -6 pontos |
| 1998 | 16 | 240 | 616 | 0 | 2 / 0 | Spartak Moscow | — |
| 1999 | 16 | 240 | 642 | 0 | 2 / 0 | Spartak Moscow | — |
| 2000 | 16 | 240 | 582 | 0 | 2 / 0 | Spartak Moscow | — |
| 2001 | 16 | 240 | 607 | 0 | 2 / 0 | Spartak Moscow | — |
| 2002 | 16 | 241 | 584 | 0 | 2 / 0 | Lokomotiv Moscow | — |
| 2003 | 16 | 240 | 609 | 0 | 2 / 0 | CSKA Moscow | — |
| 2004 | 16 | 240 | 598 | 0 | 2 / 0 | Lokomotiv Moscow | — |
| 2005 | 16 | 240 | 539 | 0 | 1 / 1 | CSKA Moscow | Akhmat Grozny -6 pontos |
| 2006 | 16 | 240 | 585 | 0 | 1 / 1 | CSKA Moscow | — |
| 2007 | 16 | 240 | 562 | 548 | 2 / 0 | Zenit Saint Petersburg | — |
| 2008 | 16 | 240 | 578 | 578 | 2 / 0 | Rubin Kazan | — |
| 2009 | 16 | 240 | 600 | 599 | 2 / 0 | Rubin Kazan | — |
| 2010 | 16 | 240 | 561 | 545 | 2 / 0 | Zenit Saint Petersburg | — |
| 2011/12 | 16 | 352 | 836 | 765 | 5 / 1 | Zenit Saint Petersburg | — |
| 2012/13 | 16 | 240 | 627 | 624 | 2 / 0 | CSKA Moscow | — |
| 2013/14 | 16 | 240 | 613 | 598 | 2 / 0 | CSKA Moscow | — |
| 2014/15 | 16 | 240 | 583 | 583 | 2 / 0 | Zenit Saint Petersburg | — |
| 2015/16 | 16 | 240 | 588 | 588 | 2 / 0 | CSKA Moscow | — |
| 2016/17 | 16 | 240 | 512 | 509 | 2 / 0 | Spartak Moscow | — |
| 2017/18 | 16 | 240 | 541 | 539 | 2 / 0 | Lokomotiv Moscow | — |
| 2018/19 | 16 | 240 | 542 | 542 | 1 / 1 | Zenit Saint Petersburg | — |
| 2019/20 | 16 | 240 | 583 | 571 | 2 / 0 | Zenit Saint Petersburg | — |
| 2020/21 | 16 | 240 | 637 | 631 | 2 / 0 | Zenit Saint Petersburg | — |
| 2021/22 | 16 | 240 | 639 | 639 | 2 / 0 | Zenit Saint Petersburg | — |
| 2022/23 | 16 | 240 | 730 | 727 | 2 / 0 | Zenit Saint Petersburg | — |
| 2023/24 | 16 | 240 | 637 | 634 | 2 / 0 | Zenit Saint Petersburg | — |
| 2024/25 | 16 | 240 | 648 | 638 | 2 / 0 | Krasnodar | — |
| 2025/26 | 16 | 240 | 609 | 609 | 2 / 0 | Zenit Saint Petersburg | — |

## Conferência e ocorrências, temporada a temporada

### 1992

- Dynamo Stavropol x Okean Nakhodka (rodada 11): fica 2-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-1
- Dynamo Stavropol x Krylia Sovetov Samara (rodada 3): fica 0-3, resultado dado fora de campo (matriz da Wikipédia e nota da RSSSF); em campo 2-0
- Torpedo Moscow x Tyumen (rodada 6): fica 3-0, resultado dado fora de campo (matriz da Wikipédia e nota da RSSSF); em campo 3-2
- RSSSF rodada a rodada: 284 de 284 jogos da matriz com a rodada (284 com a data)
- transfermarkt (calendário, 3ª fonte das datas): 180 jogos; casados 180 de 284, 104 sem par
- 39 datas do transfermarkt e da RSSSF no lugar das do ogol (o dia da rodada; ex.: Dynamo Moscow x CSKA Moscow, ogol 1992-05-02, transfermarkt e RSSSF 1992-05-03)
- 11 datas da RSSSF no lugar das do ogol (2 dias ou mais de diferença: o jogo remarcado, que o ogol deixa no dia da rodada; o transfermarkt não tem o jogo ou dá outra data; ex.: Ural Yekaterinburg x Kuban Krasnodar, ogol 1992-10-25, RSSSF 1992-11-10)
- 10 datas do ogol a um dia das da RSSSF, sem o transfermarkt de acordo com a RSSSF (ficam as do ogol; ex.: Lokomotiv Moscow x Lokomotiv Nizhny Novgorod, ogol 1992-09-11, RSSSF 1992-09-12)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Okean Nakhodka', 'Krylia Sovetov Samara'])
- a classificação final traz os números das tabelas publicadas (grupo do título, grupo de rebaixamento), não a soma dos jogos (D-74)

### 1993

- Luch Vladivostok e Okean Nakhodka (15º e 16º) caíram no torneio por 3 vagas com clubes da 2ª divisão, que o Krylia Sovetov (14º) passou (RSSSF, rus93.html: "Tournament for 3 places in the Supreme League'94", fora do escopo); a marca da Wikipédia só traz os dois últimos
- transfermarkt (calendário, 3ª fonte das datas): 306 jogos; casados 306 de 306
- 98 datas do transfermarkt e da RSSSF no lugar das do ogol (o dia da rodada; ex.: Luch Vladivostok x Tekstilshchik Kamyshin, ogol 1993-03-07, transfermarkt e RSSSF 1993-03-08)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (vitorias) difere em 4 posições (ex.: ['Tekstilshchik Kamyshin', 'Lokomotiv Moscow'])
- ordem oficial: ordem da RSSSF e da Wikipédia ru; a Wikipédia en dá 9º KAMAZ Naberezhnye Chelny, 10º CSKA Moscow
- rebaixados (Luch Vladivostok, Okean Nakhodka, Presnya Moscow, Rostov) diferentes da marca da Wikipédia (Presnya Moscow, Rostov)

### 1994

- Tekstilshchik Kamyshin x KAMAZ Naberezhnye Chelny (1994-09-11): fica 3-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-0, que fecha pior com as tabelas
- Tekstilshchik Kamyshin x KAMAZ Naberezhnye Chelny (1994-09-11): resultado dado fora de campo: 3-0 (RSSSF, rodada 23: "[Awarded; originally 1-0 (Sergei Sergeyev 90 pen). Att: 7,400)"); em campo 1-0
- transfermarkt (calendário, 3ª fonte das datas): 240 jogos; casados 239 de 240, 1 placar diferente
- 53 datas do transfermarkt e da RSSSF no lugar das do ogol (o dia da rodada; ex.: Zhemchuzhina-Sochi x Spartak Moscow, ogol 1994-03-15, transfermarkt e RSSSF 1994-03-11)

### 1995

- a tabela da RSSSF dá ao Lokomotiv Nizhny Novgorod 5 vitórias e 14 derrotas com 29 pontos, que são 6 vitórias e 13 derrotas (6 x 3 + 11): erro de digitação dela; a da Wikipédia fecha com os jogos
- transfermarkt (calendário, 3ª fonte das datas): 240 jogos; casados 240 de 240
- 16 datas do transfermarkt e da RSSSF no lugar das do ogol (o dia da rodada; ex.: Spartak Vladikavkaz x CSKA Moscow, ogol 1995-04-15, transfermarkt e RSSSF 1995-07-04)
- tabela da RSSSF x jogos — Lokomotiv Nizhny Novgorod tabela [30, 5, 11, 14, 28, 42, 29] jogos [30, 6, 11, 13, 28, 42, 29] (a tabela da Wikipédia fecha com os jogos)

### 1996

- Krylia Sovetov Samara x Zhemchuzhina-Sochi (1996-07-17): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Lada-Tolyatti x Zhemchuzhina-Sochi (1996-10-12): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Krylia Sovetov Samara x Zhemchuzhina-Sochi (1996-07-17): resultado dado fora de campo: 0-3 (RSSSF, rodada 17: "[Awarded; actual score 2-2 (Vasiliy Mazur 47 pen, Zurab Tsiklauri 72 – Gocha Gogrichiani 37, Giorgi Gogiashvili 62. Att: 2,000)]"); em campo 2-2
- Lada-Tolyatti x Zhemchuzhina-Sochi (1996-10-12): resultado dado fora de campo: 0-3 (RSSSF, rodada 31: "[Awarded; actual score 1-1 (Maxim Buznikin 85 – Zurab Ionanidze 50. Att: 1,000)]"); em campo 1-1
- transfermarkt (calendário, 3ª fonte das datas): 307 jogos; casados 306 de 306
- 53 datas do transfermarkt e da RSSSF no lugar das do ogol (o dia da rodada; ex.: Zhemchuzhina-Sochi x Spartak Moscow, ogol 1996-03-02, transfermarkt e RSSSF 1996-05-21)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Lokomotiv Nizhny Novgorod', 'Krylia Sovetov Samara'])

### 1997

- transfermarkt (calendário, 3ª fonte das datas): 306 jogos; casados 306 de 306
- 27 datas do transfermarkt e da RSSSF no lugar das do ogol (o dia da rodada; ex.: Tyumen x Rostov, ogol 1997-03-16, transfermarkt e RSSSF 1997-03-17)

### 1998

- transfermarkt (calendário, 3ª fonte das datas): 240 jogos; casados 240 de 240
- 21 datas do transfermarkt e da RSSSF no lugar das do ogol (o dia da rodada; ex.: Rotor Volgograd x Shinnik Yaroslavl, ogol 1998-04-05, transfermarkt e RSSSF 1998-04-04)

### 1999

- Spartak Vladikavkaz x Rotor Volgograd (1999-07-21): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Spartak Vladikavkaz x Rotor Volgograd (1999-07-21): resultado dado fora de campo: 3-0 (RSSSF, rodada 17: "[Awarded; Rotor walked out of the field at 68th minute when the score was 1-1 (Giorgi Demetradze 52 – Vitaliy Abramov 23) in protest against two referee's mistakes. Att: 15,000]"); em campo 1-1
- transfermarkt (calendário, 3ª fonte das datas): 240 jogos; casados 239 de 240, 1 placar diferente
- 15 datas do transfermarkt e da RSSSF no lugar das do ogol (o dia da rodada; ex.: Lokomotiv Moscow x Torpedo Moscow, ogol 1999-04-11, transfermarkt e RSSSF 1999-04-12)

### 2000

- transfermarkt (calendário, 3ª fonte das datas): 240 jogos; casados 240 de 240
- 30 datas do transfermarkt e da RSSSF no lugar das do ogol (o dia da rodada; ex.: Lokomotiv Moscow x CSKA Moscow, ogol 2000-03-25, transfermarkt e RSSSF 2000-03-24)

### 2001

- transfermarkt (calendário, 3ª fonte das datas): 240 jogos; casados 240 de 240
- ordem oficial: ordem da RSSSF e da Wikipédia ru; a Wikipédia en dá 11º Rostov, 12º Spartak Vladikavkaz

### 2002

- transfermarkt (calendário, 3ª fonte das datas): 241 jogos; casados 239 de 240, 1 ambíguo
- 66 datas do transfermarkt e da RSSSF no lugar das do ogol (o dia da rodada; ex.: Torpedo Moscow x Sokol Saratov, ogol 2002-03-08, transfermarkt e RSSSF 2002-03-09)
- 1 datas do ogol a um dia das da RSSSF, sem o transfermarkt de acordo com a RSSSF (ficam as do ogol; ex.: CSKA Moscow x Lokomotiv Moscow, ogol 2002-07-29, RSSSF 2002-07-28)

### 2003

- transfermarkt (calendário, 3ª fonte das datas): 240 jogos; casados 240 de 240
- 72 datas do transfermarkt e da RSSSF no lugar das do ogol (o dia da rodada; ex.: CSKA Moscow x Rubin Kazan, ogol 2003-03-15, transfermarkt e RSSSF 2003-03-16)

### 2004

- transfermarkt (calendário, 3ª fonte das datas): 240 jogos; casados 240 de 240
- 9 datas do transfermarkt e da RSSSF no lugar das do ogol (o dia da rodada; ex.: Rostov x Krylia Sovetov Samara, ogol 2004-07-25, transfermarkt e RSSSF 2004-07-24)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Krylia Sovetov Samara', 'Zenit Saint Petersburg'])
- artilheiro lido pela coluna do clube da lista da RSSSF (um espaço só entre o jogador e o clube): Aleksandr Kerzhakov (Zenit) 18
- 201 jogos com a hora do ogol depois da meia-noite na hora de Moscou (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: CSKA Moscow x FC Moscow (2004-03-12, 21:00 no ogol); Krylia Sovetov Samara x Saturn Ramenskoye (2004-03-13, 21:00 no ogol); Kuban Krasnodar x Amkar Perm (2004-03-13, 21:00 no ogol); Rostov x Torpedo Moscow (2004-03-13, 21:00 no ogol); Spartak Moscow x Dynamo Moscow (2004-03-13, 21:00 no ogol); e mais 196

### 2005

- a tabela da Wikipédia dá ao Dynamo Moscow 20 jogos e 6 derrotas (são 30 e 16): erro de digitação; a da RSSSF fecha com os jogos (daí os 235 jogos esperados pela tabela da Wikipédia)
- Torpedo x FK Rostov (2005-03-13): fica 3-1 (o ogol dá Torpedo Moscow x Rostov (1ª rodada, 13/03/2005) como "WO", sem placar; a RSSSF dá 3-1 com os autores dos gols (Panov, Volkov e Semshov; Mnguni) e o público, como a matriz da Wikipédia)
- transfermarkt (calendário, 3ª fonte das datas): 240 jogos; casados 240 de 240
- 2 datas do transfermarkt e da RSSSF no lugar das do ogol (o dia da rodada; ex.: Zenit Saint Petersburg x Torpedo Moscow, ogol 2005-05-14, transfermarkt e RSSSF 2005-05-05)
- tabela da Wikipédia x jogos — Dynamo Moscow tabela [20, 12, 2, 6, 36, 46, 38] jogos [30, 12, 2, 16, 36, 46, 38] (a tabela da RSSSF fecha com os jogos)
- 240 jogos para 16 clubes (esperados 235)

### 2006

- Rubin x Spartak Nalchik: a tabela da Wikipédia dá ao Rubin uma vitória e 2 gols a mais e ao Spartak Nalchik o contrário; o ogol, a matriz da Wikipédia e a RSSSF dão Spartak Nalchik 3-1 Rubin e Rubin 0-0 Spartak Nalchik, e a tabela da RSSSF fecha com os jogos
- transfermarkt (calendário, 3ª fonte das datas): 240 jogos; casados 240 de 240
- tabela da Wikipédia x jogos — Rubin Kazan tabela [30, 14, 7, 9, 45, 35, 49] jogos [30, 13, 7, 10, 43, 37, 46] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Spartak Nalchik tabela [30, 10, 8, 12, 31, 34, 38] jogos [30, 11, 8, 11, 33, 32, 41] (a tabela da RSSSF fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (vitorias) difere em 2 posições (ex.: ['Krylia Sovetov Samara', 'Spartak Nalchik'])
- ordem oficial: ordem da RSSSF e da Wikipédia ru; a Wikipédia en dá 9º Krylia Sovetov Samara, 10º Spartak Nalchik

### 2007

- FC Moscow x Zenit Saint Petersburg (2007-07-01): resultado dado fora de campo: 0-3 (RSSSF, rodada 15: "awarded 0-3, originally 1-2; [Roman Adamov 50 - Andrei Arshavin 9, Anatoliy Tymoshchuk 43. Att: 5,700] NB: On August 15, FK Moskva was awarded 0-3 defeat for fielding the player, Roman Hubnik, which was ineligible because his new contract was not properly registered. At the same time, surprisingly, "); em campo 1-2
- 4 datas do ogol diferentes da RSSSF que a ESPN não desempata (ficam as do ogol; ex.: Dynamo Moscow x Zenit Saint Petersburg, ogol 2007-08-05, RSSSF 2007-08-04)

### 2008

- sem ocorrências

### 2009

- 1 datas do ogol diferentes da RSSSF que a ESPN não desempata (ficam as do ogol; ex.: Khimki x Rostov, ogol 2009-04-04, RSSSF 2009-04-03)
- FC Moscow não está na temporada seguinte, mas não caiu: 6º: desistiu em 17/02/2010, quando o Norilsk Nickel cortou o dinheiro, e o Alania ficou com a vaga (RSSSF, rus2010.html: "FK Moskva have withdrawn ... Their place was given to the First Division 2009 third runners-up Alania Vladikavkaz")
- rebaixados (Khimki, Kuban Krasnodar) diferentes da marca da Wikipédia (FC Moscow, Khimki, Kuban Krasnodar)

### 2010

- placar diferente na matriz da Wikipédia — Tom Tomsk x Rostov: ogol 3-1; Wikipédia 2-1
- 6 datas da RSSSF e da ESPN no lugar das do ogol (ex.: Saturn Ramenskoye x Rubin Kazan, ogol 2010-04-05, RSSSF e ESPN 2010-04-04)
- 5 datas do ogol diferentes da RSSSF que a ESPN não desempata (ficam as do ogol; ex.: Dynamo Moscow x Zenit Saint Petersburg, ogol 2010-03-28, RSSSF 2010-03-27)
- Saturn Ramenskoye não está na temporada seguinte, mas não caiu: desistiu da liga por dívidas em 31/12/2010 e foi excluído e dissolvido em 25/01/2011; o Krasnodar entrou no lugar (RSSSF, rus2012.html: "Saturn were excluded and dissolved, and FK Krasnodar were admitted instead")

### 2011/12

- Spartak Moscow: a tabela da Wikipédia dá 69-47 gols; os jogos e a tabela da RSSSF dão 68-48
- Zenit Saint Petersburg x CSKA Moscow (2011-04-10): WO no ogol; fica 0-3 pela matriz da Wikipédia
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- Zenit Saint Petersburg x CSKA Moscow (2011-04-10): resultado dado fora de campo: 0-3 (RSSSF, rodada 4: "[Technical result. Original score 1-1 (Konstantin Zyryanov 45+1 - Mark González 32) canceled due to Zenit's breach of regulations (the substitute list did not include a young player (born in 1990 or later)). Att: 21,400]"); em campo 1-1
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Kuban Krasnodar', 'Rubin Kazan'])
- tabela da Wikipédia x jogos — Spartak Moscow tabela [44, 21, 12, 11, 69, 47, 75] jogos [44, 21, 12, 11, 68, 48, 75] (a tabela da RSSSF fecha com os jogos)

### 2012/13

- Dynamo Moscow x Zenit Saint Petersburg (2012-11-17): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Dynamo Moscow x Zenit Saint Petersburg (2012-11-17): resultado dado fora de campo: 3-0 (RSSSF, rodada 16: "[Awarded. Match stopped at 37' at 1-0 (Vladimir Granat 27), Zenit fans were throwing petards one of which had hurt Dinamo's goalkeeper. Att: 11,122]"); em campo 1-0
- 3 datas da RSSSF e da ESPN no lugar das do ogol (ex.: Dynamo Moscow x Spartak Moscow, ogol 2012-08-06, RSSSF e ESPN 2012-08-05)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Spartak Moscow', 'Kuban Krasnodar'])
- artilheiro por dois clubes na temporada (Krasnodar/Spartak): fica o primeiro, Krasnodar

### 2013/14

- Zenit Saint Petersburg x Dynamo Moscow (2014-05-11): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Zenit Saint Petersburg x Dynamo Moscow (2014-05-11): resultado dado fora de campo: 0-3 (RSSSF, rodada 29: "[Awarded. The game was stopped at 87' due to mass pitch invasion. The score was 2-4: Danny Gomes 6, Alexandr Kerzhakov 82 - Artur Yusupov 35, Leandro Fernández 57, Cristian Noboa 65, Kevin Kurányi 71. Att: 19,089]"); em campo 2-4
- 1 datas do ogol diferentes da RSSSF que a ESPN não desempata (ficam as do ogol; ex.: Spartak Moscow x Rubin Kazan, ogol 2013-08-18, RSSSF 2013-08-17)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Kuban Krasnodar', 'Amkar Perm'])

### 2014/15

- sem ocorrências

### 2015/16

- placar diferente na matriz da Wikipédia — Ufa x Spartak Moscow: ogol 3-1; Wikipédia 3-0

### 2016/17

- 3 datas do ogol diferentes da RSSSF que a ESPN não desempata (ficam as do ogol; ex.: Ural Yekaterinburg x Ufa, ogol 2016-07-31, RSSSF 2016-07-11)

### 2017/18

- Tosno (15º) caiu em campo; a Wikipédia só marca o SKA-Khabarovsk (o Tosno também ficou sem a licença)
- Amkar Perm não está na temporada seguinte, mas não caiu: ficou sem a licença da Premier Liga e da 2ª divisão, por dívidas, e saiu da liga (RSSSF, rus2019.html: "Amcar Perm was denied both RFPL and FNL licences ... Thus, Anji Makhachkala are saved from relegation")
- rebaixados (SKA-Khabarovsk, Tosno) diferentes da marca da Wikipédia (SKA-Khabarovsk)

### 2018/19

- Akhmat Grozny: a tabela da Wikipédia dá 29 gols marcados; os jogos e a tabela da RSSSF dão 28
- tabela da Wikipédia x jogos — Akhmat Grozny tabela [30, 11, 9, 10, 29, 30, 42] jogos [30, 11, 9, 10, 28, 30, 42] (a tabela da RSSSF fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Lokomotiv Moscow', 'Krasnodar'])

### 2019/20

- Orenburg x Krasnodar (2020-06-27): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Orenburg x Ural Yekaterinburg (2020-07-01): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Tambov x Sochi (2020-07-16): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Krylia Sovetov Samara x Sochi (2020-07-22): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Orenburg x Krasnodar (2020-06-27): resultado dado fora de campo: 0-3 (RSSSF, rodada 24: "[Technical result. FC Orenburg are on a coronavirus lockdown]")
- Orenburg x Ural Yekaterinburg (2020-07-01): resultado dado fora de campo: 0-3 (RSSSF, rodada 25: "[Technical result. FC Orenburg are on a coronavirus lockdown]")
- Tambov x Sochi (2020-07-16): resultado dado fora de campo: 3-0 (RSSSF, rodada 29: "[Technical result. FC Sochi are on a coronavirus lockdown]")
- Krylia Sovetov Samara x Sochi (2020-07-22): resultado dado fora de campo: 3-0 (RSSSF, rodada 30: "[Technical result. FC Sochi are on a coronavirus lockdown]")

### 2020/21

- Tambov (16º, o último) caiu em campo e foi dissolvido em maio de 2021 (a Wikipédia o marca como dissolvido, "D")
- Rotor Volgograd (2016) x Krasnodar (2020-09-13): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Rostov x Rotor Volgograd (2016) (2020-09-19): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Rotor Volgograd (2016) x Krasnodar (2020-09-13): resultado dado fora de campo: 0-3 (RSSSF, rodada 7: "[Technical result. Rotor are on a coronavirus lockdown]")
- Rostov x Rotor Volgograd (2016) (2020-09-19): resultado dado fora de campo: 3-0 (RSSSF, rodada 8: "[Technical result. Rotor are on a coronavirus lockdown]")
- rebaixados (Rotor Volgograd (2016), Tambov) diferentes da marca da Wikipédia (Rotor Volgograd (2016))

### 2021/22

- sem ocorrências

### 2022/23

- Nizhny Novgorod x Torpedo Moscow (2023-03-19): resultado dado fora de campo: 0-3 (RSSSF, rodada 20: "[Awarded, Pari NN fielded a disqualified player. Original score canceled (1-1): Kirill Gotsuk 34 - Yordy Reyna 58. Att: 3,305. +2°C]"); em campo 1-1

### 2023/24

- sem ocorrências

### 2024/25

- Khimki não está na temporada seguinte, mas não caiu: ficou sem a licença da Premier Liga e foi para a 2ª divisão (RSSSF, rus2026.html: "FC Hímki were denied the RPL license and relegated to First League")

### 2025/26

- sem ocorrências

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_rus.py` (identidade 1, Guilherme, 22/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 22/12/2026. O "FC Alania Vladikavkaz" das tabelas leva ao artigo do Spartak Vladikavkaz (o clube de 1921, campeão de 1995, com os nomes de época em `EPOCAS`); o Terek com o Akhmat Grozny; o Uralmash com o Ural; o Rostselmash com o Rostov; o Asmaral com o Presnya Moscow; o Uralan com o Elista; o Pari NN com o Nizhny Novgorod. D-237 (26/12/2026): o Torpedo-ZIL (2001 e 2002), o Torpedo-Metallurg (2003) e o FC Moscow (2004 a 2009) são um clube só, o FC Moscow, com os nomes de época (troca de nome na mesma cidade; a Wikipédia ru tem um artigo só), fora do Torpedo Moscow. D-231 (26/12/2026, pela D-230): o Rotor de 2020/21 é o Rotor-Volgograd criado em 2016, depois da liquidação do Rotor em 2015: chave própria, "Rotor Volgograd (2016)"; o "Rotor Volgograd" fica com o clube de 1992 a 2004 (e o soviético, na urs-1). Ficam separados, cada um com o seu artigo: o Zhemchuzhina-Sochi e o PFC Sochi; o Volga Nizhny Novgorod e o Nizhny Novgorod; o Kuban Krasnodar e o Krasnodar.
- Nas fontes sem link (ogol, RSSSF, ESPN), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes curtos das rodadas da RSSSF ("Lokomotiv NN", "Krylya Sov", "Dinamo Mh") entre os clubes da temporada (`nome_rs_curto`); a ESPN pelo voto dos jogos de mesma data e placar no ogol.
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Hora antes de 2005:** o ogol não a tem antes de 2004 e, em 2004, só em 39 jogos (nos outros 201, a meia-noite que ele põe quando não tem a hora, que fica fora); a RSSSF só dá a data.
- **Autores dos gols e cartões antes de 2007:** a ESPN não tem a liga; a RSSSF traz os autores com o minuto em todas as rodadas desde 1992 (fonte possível para depois, com um leitor próprio).
- **Árbitro e escalações:** fora do pacote (a RSSSF os traz desde 2010).
