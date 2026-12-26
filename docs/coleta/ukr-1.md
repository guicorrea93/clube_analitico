# Campeonato Ucraniano — coleta de dados

Gerado por `python coleta/ukr-1/importar.py`. Pacote em `data/coleta/ukr-1/pacote/`.

**Edições:** 35: a liga da Ucrânia independente, a Vyshcha Liha de 1992 a 2007/08 e a Premier League desde 2008/09 (34 campeões; 2021/22 interrompida na 18ª rodada pela invasão russa, sem campeão). Ficam de fora os campeonatos da república soviética da Ucrânia (1921 a 1991, abaixo da liga soviética), as barragens com a 2ª divisão, os play-offs pela vaga europeia e 2026/27.

**Total:** 7945 jogos (7945 com data, 4647 com a hora local), 19502 gols, 53 clubes. Sem a ESPN e sem o football-data (não têm a liga ucraniana): sem autores dos gols nem cartões.

**Fontes:**
- ogol (zerozero): base dos jogos, com data, hora (no horário de Brasília; no pacote, a hora local da Ucrânia) e rodada; calendários em `data/cache/ogol-ukr-1/` (a primavera de 1992 é a edição "1991/92" do ogol);
- Wikipédia (en): matriz de resultados (conferência jogo a jogo e os jogos que o ogol não tem), tabelas (ordem oficial, punições, notas) e a lista de campeões ("List of Ukrainian football champions", com os artilheiros);
- RSSSF: a página de cada temporada (tableso/oekrYY.html; a tabela, conferida com a da Wikipédia; a zona de queda, pela linha "-----", e as notas de quem saiu ou ficou; a data própria de cada jogo nas rodadas), a final e a disputa do 3º lugar de 1992, o jogo extra pelo título de 2005/06 e a lista de campeões (oekrchamp.html);
- transfermarkt (desde 26/12/2026): o calendário de cada temporada (`data/coleta/ukr-1/transfermarkt/cal/`, as páginas que a revisão UKR1 baixou em 25/12/2026, reduzidas aos jogos; o tm não tem 1992/93), só para as datas: com a RSSSF, contra a data da rodada que o ogol dá ao jogo adiado (`datas_fontes.py`), e a data dos jogos que o ogol não tem (os anulados do Arsenal em 2013/14).

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Pontos 2-1-0 até 1993/94 e 3-1-0 desde 1994/95. Placar do ogol diferente da matriz da Wikipédia: fica o que fecha com as tabelas. Jogo decidido fora de campo ("ANU", "DA" ou "WO" no ogol, sem placar): o placar da matriz, com a marca "awd"; W.O. que as tabelas contam sem os gols (até 2004/05, em 2015/16 e em 2019/20): o 3-0, sem os gols. Resultado mudado pela federação ou por tribunal (`TRIBUNAL`): o oficial, com o de campo na observação (2007/08 Metalist x Karpaty, derrota para os dois; 2012/13 Zorya x Dnipro, W.O.). Rebaixado (D-18, revisão de 26/12/2026): só quem terminou na zona de queda (a linha da RSSSF e a marca da Wikipédia) e não está na temporada seguinte; quem saiu fora da zona (falência, expulsão, licença, desistência, fusão, a guerra) "não caiu", e quem caiu em campo e ficou é "rebaixado em campo, readmitido", com o motivo. Datas: as do ogol; quando o transfermarkt e a RSSSF dão os dois o mesmo outro dia (o ogol põe o jogo adiado na data da rodada), fica o deles, sem a hora do ogol (datas.data_por_fontes).

**Formatos:** 1992 em dois grupos de 10 (turno e returno), com a final e a disputa do 3º lugar em jogo único; pontos corridos de 1992/93 a 2015/16 e desde 2020/21; de 2016/17 a 2019/20, fase regular de 12 e depois o grupo do título e o de rebaixamento (6 cada, turno e returno), com os pontos da fase regular.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 30 tabelas, confronto direto em 6, número de vitórias em 8).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1992 | 20 | 182 | 403 | 0 | 4 / 0 | Tavriya Simferopol | — |
| 1992/93 | 16 | 240 | 565 | 0 | 2 / 0 | Dynamo Kyiv | — |
| 1993/94 | 18 | 306 | 666 | 0 | 1 / 1 | Dynamo Kyiv | — |
| 1994/95 | 18 | 306 | 801 | 0 | 2 / 0 | Dynamo Kyiv | — |
| 1995/96 | 18 | 306 | 784 | 0 | 2 / 0 | Dynamo Kyiv | — |
| 1996/97 | 16 | 240 | 625 | 0 | 2 / 0 | Dynamo Kyiv | — |
| 1997/98 | 16 | 240 | 600 | 0 | 2 / 0 | Dynamo Kyiv | — |
| 1998/99 | 16 | 240 | 617 | 0 | 2 / 0 | Dynamo Kyiv | — |
| 1999/00 | 16 | 240 | 655 | 0 | 2 / 0 | Dynamo Kyiv | — |
| 2000/01 | 14 | 182 | 455 | 0 | 2 / 0 | Dynamo Kyiv | — |
| 2001/02 | 14 | 182 | 423 | 0 | 2 / 0 | Shakhtar Donetsk | — |
| 2002/03 | 16 | 240 | 585 | 0 | 2 / 0 | Dynamo Kyiv | — |
| 2003/04 | 16 | 240 | 557 | 0 | 2 / 0 | Dynamo Kyiv | Zirka Kropyvnytskyi -3 pontos |
| 2004/05 | 16 | 240 | 515 | 0 | 2 / 0 | Shakhtar Donetsk | — |
| 2005/06 | 16 | 241 | 554 | 0 | 2 / 0 | Shakhtar Donetsk | — |
| 2006/07 | 16 | 240 | 518 | 0 | 2 / 0 | Dynamo Kyiv | — |
| 2007/08 | 16 | 240 | 560 | 0 | 0 / 2 | Shakhtar Donetsk | — |
| 2008/09 | 16 | 240 | 551 | 0 | 1 / 1 | Dynamo Kyiv | Chornomorets Odesa -6 pontos; FC Kharkiv -3 pontos |
| 2009/10 | 16 | 240 | 597 | 0 | 2 / 0 | Shakhtar Donetsk | — |
| 2010/11 | 16 | 240 | 608 | 0 | 2 / 0 | Shakhtar Donetsk | — |
| 2011/12 | 16 | 240 | 611 | 0 | 2 / 0 | Shakhtar Donetsk | — |
| 2012/13 | 16 | 240 | 621 | 0 | 2 / 0 | Shakhtar Donetsk | Tavriya Simferopol -3 pontos |
| 2013/14 | 16 | 224 | 550 | 0 | 2 / 0 | Shakhtar Donetsk | Volyn Lutsk -3 pontos |
| 2014/15 | 14 | 181 | 485 | 0 | 2 / 0 | Dynamo Kyiv | Volyn Lutsk -9 pontos; Metalurh Donetsk -6 pontos; Karpaty Lviv -9 pontos |
| 2015/16 | 14 | 182 | 488 | 0 | 2 / 0 | Dynamo Kyiv | Volyn Lutsk -18 pontos; Hoverla Uzhhorod -9 pontos |
| 2016/17 | 12 | 192 | 450 | 0 | 4 / 2 | Shakhtar Donetsk | Karpaty Lviv -6 pontos; Dnipro -24 pontos; Volyn Lutsk -6 pontos |
| 2017/18 | 12 | 192 | 442 | 0 | 6 / 0 | Shakhtar Donetsk | — |
| 2018/19 | 12 | 192 | 474 | 0 | 6 / 0 | Shakhtar Donetsk | — |
| 2019/20 | 12 | 192 | 535 | 0 | 6 / 0 | Shakhtar Donetsk | — |
| 2020/21 | 14 | 182 | 484 | 0 | 2 / 0 | Dynamo Kyiv | — |
| 2021/22 | 16 | 143 | 381 | 0 | 2 / 0 | — (interrompida) | — |
| 2022/23 | 16 | 240 | 587 | 0 | 2 / 0 | Shakhtar Donetsk | — |
| 2023/24 | 16 | 240 | 597 | 0 | 2 / 0 | Shakhtar Donetsk | — |
| 2024/25 | 16 | 240 | 541 | 0 | 2 / 0 | Dynamo Kyiv | — |
| 2025/26 | 16 | 240 | 617 | 0 | 2 / 0 | Shakhtar Donetsk | — |

## Conferência e ocorrências, temporada a temporada

### 1992

- datas conferidas: transfermarkt 180 jogos casados (180 no calendário), RSSSF 5 com a data própria do jogo

### 1992/93

- o rebaixamento foi cancelado depois da temporada (Wikipédia: "Relegation was canceled after the season was over"); a marca "R" de Veres Rivne e Zorya Luhansk na tabela está riscada, e os dois jogaram 1993/94
- Tavriya Simferopol x Kremin Kremenchuk (1993-03-14): fica 0-3, decidido fora de campo (nota da matriz da Wikipédia); o ogol dá 0-0
- Tavriya Simferopol x Kremin Kremenchuk (1993-03-14): W.O., fica 0-3 sem os gols nas tabelas
- Veres Rivne: na zona de queda, mas jogou a temporada seguinte (rebaixado em campo, readmitido): o rebaixamento foi cancelado depois da temporada (Wikipédia: "Relegation was canceled after the season was over")
- Zorya Luhansk: na zona de queda, mas jogou a temporada seguinte (rebaixado em campo, readmitido): o rebaixamento foi cancelado depois da temporada (Wikipédia: "Relegation was canceled after the season was over")
- datas conferidas: transfermarkt 0 jogos casados (0 no calendário), RSSSF 3 com a data própria do jogo

### 1993/94

- Tavriya Simferopol x Volyn Lutsk (1994-06-11): fica 0-3 pela matriz da Wikipédia; o ogol dá 2-1, que fecha pior com as tabelas
- Tavriya Simferopol x Volyn Lutsk (1994-06-11): W.O., fica 0-3 sem os gols nas tabelas; o ogol dá 0-3
- tabela da RSSSF x jogos — Zorya Luhansk tabela [34, 10, 5, 18, 24, 46, 26] jogos [34, 10, 6, 18, 24, 46, 26] (a tabela da Wikipédia fecha com os jogos)
- datas conferidas: transfermarkt 305 jogos casados (306 no calendário), RSSSF 0 com a data própria do jogo

### 1994/95

- datas conferidas: transfermarkt 306 jogos casados (306 no calendário), RSSSF 1 com a data própria do jogo

### 1995/96

- Tavriya Simferopol x Volyn Lutsk (1996-03-18): W.O., fica 3-0 sem os gols nas tabelas; o ogol dá 0-0
- Zorya Luhansk x Nyva Ternopil (1996-06-09): W.O., fica 3-0 sem os gols nas tabelas; o ogol dá 0-0
- 10 datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada (8 com 2 dias ou mais de diferença, 2 com 1 dia; UKR1-005): Nyva Ternopil x Dynamo Kyiv: 1995-08-06 -> 1995-11-16; Chornomorets Odesa x Metalurh Zaporizhzhia: 1995-08-06 -> 1995-11-20; Shakhtar Donetsk x Chornomorets Odesa: 1995-08-13 -> 1995-11-16; Dynamo Kyiv x Zirka Kropyvnytskyi: 1995-09-10 -> 1995-11-01; Spartak Ivano-Frankivsk x Chornomorets Odesa: 1995-09-10 -> 1995-11-24; Chornomorets Odesa x Dnipro: 1995-09-27 -> 1995-10-01; Shakhtar Donetsk x Dynamo Kyiv: 1995-09-27 -> 1995-10-02; Kremin Kremenchuk x Dnipro: 1995-10-15 -> 1995-10-16; Volyn Lutsk x Dynamo Kyiv: 1995-10-15 -> 1995-10-16; Shakhtar Donetsk x Tavriya Simferopol: 1995-10-15 -> 1995-10-31
- 1 jogos com o transfermarkt e a RSSSF a um dia um do outro, longe do ogol: fica a data do ogol, com a nota das duas: Chornomorets Odesa x Nyva Ternopil (1995-10-15: tm 1995-11-28, RSSSF 1995-11-27)
- datas conferidas: transfermarkt 306 jogos casados (306 no calendário), RSSSF 201 com a data própria do jogo

### 1996/97

- Torpedo Zaporizhzhia x Arsenal Kyiv (1996-11-17): W.O., fica 3-0 sem os gols nas tabelas; o ogol dá 0-0
- 1 datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada (1 com 2 dias ou mais de diferença, 0 com 1 dia; UKR1-005): Spartak Ivano-Frankivsk x Nyva Ternopil: 1997-04-10 -> 1997-05-02
- 2 jogos com o transfermarkt e a RSSSF a um dia um do outro, longe do ogol: fica a data do ogol, com a nota das duas: Dnipro x Chornomorets Odesa (1997-05-24: tm 1997-06-11, RSSSF 1997-06-12); Shakhtar Donetsk x Vorskla Poltava (1997-05-24: tm 1997-06-11, RSSSF 1997-06-12)
- datas conferidas: transfermarkt 240 jogos casados (240 no calendário), RSSSF 3 com a data própria do jogo

### 1997/98

- Metalurh Donetsk x Shakhtar Donetsk (1997-10-12): fica Shakhtar Donetsk 2-0 Metalurh Donetsk (mando da matriz da Wikipédia); o ogol dá Metalurh Donetsk 0-2 Shakhtar Donetsk
- Shakhtar Donetsk x Metalurh Donetsk (1998-03-17): fica Metalurh Donetsk 1-2 Shakhtar Donetsk (mando da matriz da Wikipédia); o ogol dá Shakhtar Donetsk 2-1 Metalurh Donetsk
- Mariupol x Nyva Ternopil (1998-06-08): W.O., fica 3-0 sem os gols nas tabelas; o ogol dá 0-0
- datas conferidas: transfermarkt 240 jogos casados (240 no calendário), RSSSF 151 com a data própria do jogo

### 1998/99

- Shakhtar Donetsk x Dynamo Kyiv (1998-07-26): fica Dynamo Kyiv 2-1 Shakhtar Donetsk (mando da matriz da Wikipédia); o ogol dá Shakhtar Donetsk 1-2 Dynamo Kyiv
- Dynamo Kyiv x Shakhtar Donetsk (1999-05-22): fica Shakhtar Donetsk 0-0 Dynamo Kyiv (mando da matriz da Wikipédia); o ogol dá Dynamo Kyiv 0-0 Shakhtar Donetsk
- 36 datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada (28 com 2 dias ou mais de diferença, 8 com 1 dia; UKR1-005): Spartak Ivano-Frankivsk x Vorskla Poltava: 1998-07-07 -> 1998-07-08; Vorskla Poltava x Kryvbas Kryvyi Rih: 1998-07-11 -> 1998-07-15; Metalurh Donetsk x Vorskla Poltava: 1998-07-18 -> 1998-09-03; Vorskla Poltava x Tavriya Simferopol: 1998-07-26 -> 1998-09-07; Dynamo Kyiv x Shakhtar Donetsk: 1998-07-26 -> 1998-11-29; Zirka Kropyvnytskyi x Dynamo Kyiv: 1998-08-08 -> 1998-08-06; Shakhtar Donetsk x Metalist Kharkiv: 1998-08-08 -> 1998-08-06; Metalurh Donetsk x Arsenal Kyiv: 1998-08-16 -> 1998-08-17; Nyva Ternopil x Shakhtar Donetsk: 1998-08-16 -> 1998-09-16; Dynamo Kyiv x Metalurh Zaporizhzhia: 1998-08-22 -> 1998-12-03; Tavriya Simferopol x Arsenal Kyiv: 1998-08-30 -> 1998-08-31; Kryvbas Kryvyi Rih x Dynamo Kyiv: 1998-09-12 -> 1998-09-10; Zirka Kropyvnytskyi x Shakhtar Donetsk: 1998-09-12 -> 1998-09-10; Mariupol x Tavriya Simferopol: 1998-09-20 -> 1998-09-19; Mykolaiv x Arsenal Kyiv: 1998-09-20 -> 1998-09-21; Tavriya Simferopol x Dynamo Kyiv: 1998-09-26 -> 1998-09-24; Metalurh Zaporizhzhia x Shakhtar Donetsk: 1998-09-26 -> 1998-09-24; Mariupol x Arsenal Kyiv: 1998-10-04 -> 1998-10-05; Arsenal Kyiv x Vorskla Poltava: 1998-10-25 -> 1998-10-26; Arsenal Kyiv x Dynamo Kyiv: 1999-03-07 -> 1999-05-27; Dynamo Kyiv x Mariupol: 1999-03-14 -> 1999-03-11; Dnipro x Spartak Ivano-Frankivsk: 1999-03-14 -> 1999-03-11; Shakhtar Donetsk x Kryvbas Kryvyi Rih: 1999-03-14 -> 1999-03-11; Mykolaiv x Dynamo Kyiv: 1999-03-21 -> 1999-06-13; Arsenal Kyiv x Mariupol: 1999-03-21 -> 1999-06-13; Vorskla Poltava x Zirka Kropyvnytskyi: 1999-03-21 -> 1999-06-13; Metalurh Zaporizhzhia x Dnipro: 1999-03-21 -> 1999-06-21; Metalurh Donetsk x Dynamo Kyiv: 1999-04-10 -> 1999-04-12; Dynamo Kyiv x Kryvbas Kryvyi Rih: 1999-04-17 -> 1999-04-16; Karpaty Lviv x Dnipro: 1999-05-14 -> 1999-06-13; Dnipro x Mykolaiv: 1999-05-29 -> 1999-05-31; Arsenal Kyiv x Spartak Ivano-Frankivsk: 1999-05-29 -> 1999-05-31; Nyva Ternopil x Dynamo Kyiv: 1999-05-29 -> 1999-06-21; Metalist Kharkiv x Karpaty Lviv: 1999-05-29 -> 1999-06-21; Zirka Kropyvnytskyi x Kryvbas Kryvyi Rih: 1999-06-25 -> 1999-06-21; Shakhtar Donetsk x Tavriya Simferopol: 1999-06-25 -> 1999-06-21
- 1 jogos com o transfermarkt e a RSSSF a um dia um do outro, longe do ogol: fica a data do ogol, com a nota das duas: Arsenal Kyiv x Shakhtar Donetsk (1998-08-22: tm 1998-10-20, RSSSF 1998-10-21)
- datas conferidas: transfermarkt 240 jogos casados (240 no calendário), RSSSF 202 com a data própria do jogo

### 1999/00

- empate nos pontos do confronto direto, desfeito pelos gols marcados fora de casa nele (nota da Wikipédia); o cálculo não tem esse critério (Metalist Kharkiv à frente do Metalurh Zaporizhzhia)
- Chornomorets Odesa x Dnipro (2000-04-22): fica 0-3, decidido fora de campo (nota da matriz da Wikipédia); o ogol dá 0-0
- Chornomorets Odesa x Dnipro (2000-04-22): W.O., fica 0-3 sem os gols nas tabelas
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Metalist Kharkiv', 'Metalurh Zaporizhzhia'])
- 21 datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada (15 com 2 dias ou mais de diferença, 6 com 1 dia; UKR1-005): Dynamo Kyiv x Metalurh Zaporizhzhia: 1999-08-01 -> 1999-11-21; Nyva Ternopil x Kryvbas Kryvyi Rih: 1999-08-15 -> 1999-10-12; Dnipro x Arsenal Kyiv: 1999-08-15 -> 1999-10-20; Shakhtar Donetsk x Dynamo Kyiv: 1999-08-15 -> 1999-11-29; Mariupol x Shakhtar Donetsk: 1999-08-29 -> 1999-10-20; Metalist Kharkiv x Kryvbas Kryvyi Rih: 1999-08-29 -> 1999-11-20; Dynamo Kyiv x Spartak Ivano-Frankivsk: 1999-08-29 -> 1999-12-03; Nyva Ternopil x Spartak Ivano-Frankivsk: 1999-10-03 -> 1999-10-06; Chornomorets Odesa x Kryvbas Kryvyi Rih: 1999-10-03 -> 1999-10-28; Arsenal Kyiv x Shakhtar Donetsk: 1999-10-03 -> 1999-10-28; Karpaty Lviv x Vorskla Poltava: 1999-10-03 -> 1999-10-28; Dynamo Kyiv x Tavriya Simferopol: 1999-10-16 -> 1999-10-15; Nyva Ternopil x Dynamo Kyiv: 1999-10-24 -> 1999-10-23; Dynamo Kyiv x Dnipro: 1999-11-01 -> 1999-10-30; Mariupol x Metalist Kharkiv: 1999-11-01 -> 1999-10-31; Metalurh Zaporizhzhia x Metalurh Donetsk: 1999-11-01 -> 1999-10-31; Shakhtar Donetsk x Chornomorets Odesa: 1999-11-01 -> 1999-11-02; Dnipro x Tavriya Simferopol: 2000-04-02 -> 2000-04-03; Dnipro x Karpaty Lviv: 2000-04-29 -> 2000-05-10; Kryvbas Kryvyi Rih x Spartak Ivano-Frankivsk: 2000-05-26 -> 2000-06-12; Metalurh Zaporizhzhia x Dynamo Kyiv: 2000-05-26 -> 2000-06-12
- datas conferidas: transfermarkt 240 jogos casados (240 no calendário), RSSSF 225 com a data própria do jogo

### 2000/01

- Kryvbas Kryvyi Rih x Vorskla Poltava (2001-06-10): W.O., fica 0-3 sem os gols nas tabelas; o ogol dá 0-0
- Metalurh Zaporizhzhia x Mariupol (2001-06-19): W.O., fica 0-3 sem os gols nas tabelas; o ogol dá 0-0
- 23 datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada (13 com 2 dias ou mais de diferença, 10 com 1 dia; UKR1-005): Tavriya Simferopol x Shakhtar Donetsk: 2000-08-05 -> 2000-11-15; Vorskla Poltava x Metalurh Zaporizhzhia: 2000-08-13 -> 2000-08-14; Shakhtar Donetsk x Metalist Kharkiv: 2000-08-13 -> 2000-08-17; Metalurh Donetsk x Dynamo Kyiv: 2000-08-13 -> 2000-11-13; Dynamo Kyiv x Arsenal Kyiv: 2000-08-19 -> 2000-08-18; Kryvbas Kryvyi Rih x Shakhtar Donetsk: 2000-08-19 -> 2000-11-28; Vorskla Poltava x Tavriya Simferopol: 2000-08-27 -> 2000-08-29; Dnipro x Shakhtar Donetsk: 2000-09-09 -> 2000-09-07; Dynamo Kyiv x Stal Alchevsk: 2000-09-09 -> 2000-09-08; Kryvbas Kryvyi Rih x Mariupol: 2000-10-01 -> 2000-10-03; Arsenal Kyiv x Vorskla Poltava: 2000-10-01 -> 2000-11-07; Dynamo Kyiv x Metalist Kharkiv: 2000-10-15 -> 2000-11-01; Metalurh Zaporizhzhia x Shakhtar Donetsk: 2000-10-15 -> 2000-11-11; Kryvbas Kryvyi Rih x Dynamo Kyiv: 2000-10-21 -> 2000-11-16; Vorskla Poltava x Shakhtar Donetsk: 2000-10-28 -> 2000-10-29; Metalist Kharkiv x Dynamo Kyiv: 2001-04-01 -> 2001-04-02; Shakhtar Donetsk x Metalurh Zaporizhzhia: 2001-04-01 -> 2001-04-02; Metalurh Donetsk x Vorskla Poltava: 2001-04-15 -> 2001-04-14; Metalurh Donetsk x Metalurh Zaporizhzhia: 2001-04-29 -> 2001-04-28; Nyva Ternopil x Shakhtar Donetsk: 2001-05-26 -> 2001-06-15; Arsenal Kyiv x Metalist Kharkiv: 2001-05-26 -> 2001-06-15; Tavriya Simferopol x Dynamo Kyiv: 2001-06-10 -> 2001-06-11; Shakhtar Donetsk x Arsenal Kyiv: 2001-06-10 -> 2001-06-11
- datas conferidas: transfermarkt 182 jogos casados (182 no calendário), RSSSF 180 com a data própria do jogo

### 2001/02

- empate nos pontos do confronto direto, desfeito pelos gols marcados fora de casa nele (nota da Wikipédia); o cálculo não tem esse critério (Metalurh Zaporizhzhia e Metalist Kharkiv)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Metalurh Zaporizhzhia', 'Metalist Kharkiv'])
- 32 datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada (17 com 2 dias ou mais de diferença, 15 com 1 dia; UKR1-005): Tavriya Simferopol x Karpaty Lviv: 2001-07-07 -> 2001-07-11; Kryvbas Kryvyi Rih x Tavriya Simferopol: 2001-07-15 -> 2001-08-29; Shakhtar Donetsk x Oleksandriya: 2001-07-21 -> 2001-07-20; Tavriya Simferopol x Vorskla Poltava: 2001-07-21 -> 2001-09-09; Shakhtar Donetsk x Dnipro: 2001-07-28 -> 2001-10-16; Tavriya Simferopol x Dynamo Kyiv: 2001-08-04 -> 2001-11-18; Vorskla Poltava x Arsenal Kyiv: 2001-08-12 -> 2001-11-11; Metalurh Zaporizhzhia x Shakhtar Donetsk: 2001-08-18 -> 2001-10-31; Metalist Kharkiv x Dynamo Kyiv: 2001-08-18 -> 2001-11-22; Shakhtar Donetsk x Metalist Kharkiv: 2001-08-25 -> 2001-08-26; Dynamo Kyiv x Arsenal Kyiv: 2001-08-25 -> 2001-08-26; Karpaty Lviv x Hoverla Uzhhorod: 2001-09-02 -> 2001-08-31; Metalist Kharkiv x Dnipro: 2001-09-02 -> 2001-09-08; Arsenal Kyiv x Shakhtar Donetsk: 2001-09-02 -> 2001-11-22; Metalurh Donetsk x Dynamo Kyiv: 2001-09-02 -> 2001-11-30; Dnipro x Arsenal Kyiv: 2001-09-15 -> 2001-09-16; Arsenal Kyiv x Mariupol: 2001-09-22 -> 2001-09-23; Metalurh Donetsk x Dnipro: 2001-09-22 -> 2001-09-23; Karpaty Lviv x Shakhtar Donetsk: 2001-09-22 -> 2001-09-23; Oleksandriya x Hoverla Uzhhorod: 2001-09-30 -> 2001-09-29; Mariupol x Metalurh Donetsk: 2001-09-30 -> 2001-09-29; Metalurh Zaporizhzhia x Metalist Kharkiv: 2001-09-30 -> 2001-09-29; Vorskla Poltava x Shakhtar Donetsk: 2001-10-10 -> 2001-10-11; Hoverla Uzhhorod x Dynamo Kyiv: 2001-10-10 -> 2001-10-11; Metalurh Donetsk x Shakhtar Donetsk: 2002-04-07 -> 2002-04-08; Karpaty Lviv x Dynamo Kyiv: 2002-04-07 -> 2002-04-08; Arsenal Kyiv x Dnipro: 2002-04-07 -> 2002-04-08; Metalurh Donetsk x Oleksandriya: 2002-05-18 -> 2002-06-07; Mariupol x Dynamo Kyiv: 2002-05-18 -> 2002-06-07; Dnipro x Shakhtar Donetsk: 2002-05-18 -> 2002-06-07; Oleksandriya x Shakhtar Donetsk: 2002-05-25 -> 2002-05-30; Dynamo Kyiv x Dnipro: 2002-05-25 -> 2002-05-30
- datas conferidas: transfermarkt 182 jogos casados (182 no calendário), RSSSF 182 com a data própria do jogo

### 2002/03

- a tabela da Wikipédia marca só o Metalist Kharkiv como rebaixado; o quadro do artigo dá os dois, Metalist Kharkiv e Oleksandriya; pela RSSSF, a zona de queda é a do Metalurh Zaporizhzhia (15º, readmitido no lugar do Oleksandriya) e a do Metalist (16º), e o Oleksandriya (13º) saiu por falência (D-18: não caiu)
- Oleksandriya: não está na temporada seguinte, mas não caiu (D-18; fora da zona de queda): faliu depois da temporada e não disputou 2003/04 (RSSSF: "after the season FC Olexandria went bankrupt and will not enter the 2003/04 season")
- Metalurh Zaporizhzhia: na zona de queda, mas jogou a temporada seguinte (rebaixado em campo, readmitido): ficou com a vaga do Oleksandriya, que faliu (RSSSF 2003/04: "Metalurh Zaporizhzhja finished 15th and were relegated in 2003, but because FC Oleksandrija became defunct the Ukrainian Football Federation reinstalled them in the Premier League (July 4, 2003)")
- 35 datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada (7 com 2 dias ou mais de diferença, 28 com 1 dia; UKR1-005): Obolon Kyiv x Mariupol: 2002-07-12 -> 2002-07-13; Obolon Kyiv x Dnipro: 2002-07-22 -> 2002-07-21; Metalurh Donetsk x Mariupol: 2002-07-22 -> 2002-07-21; Shakhtar Donetsk x Dynamo Kyiv: 2002-07-27 -> 2002-07-26; Karpaty Lviv x Dynamo Kyiv: 2002-08-04 -> 2002-11-05; Arsenal Kyiv x Oleksandriya: 2002-08-17 -> 2002-08-18; Metalurh Zaporizhzhia x Vorskla Poltava: 2002-08-17 -> 2002-08-19; Obolon Kyiv x Metalurh Zaporizhzhia: 2002-09-01 -> 2002-09-02; Arsenal Kyiv x Mariupol: 2002-09-12 -> 2002-09-13; Vorskla Poltava x Volyn Lutsk: 2002-09-21 -> 2002-09-19; Metalurh Donetsk x Metalurh Zaporizhzhia: 2002-09-21 -> 2002-09-24; Shakhtar Donetsk x Metalurh Donetsk: 2002-09-28 -> 2002-09-27; Arsenal Kyiv x Dnipro: 2002-09-28 -> 2002-09-29; Arsenal Kyiv x Karpaty Lviv: 2002-10-26 -> 2002-10-27; Chornomorets Odesa x Dynamo Kyiv: 2002-11-03 -> 2002-11-02; Karpaty Lviv x Obolon Kyiv: 2002-11-03 -> 2002-11-02; Obolon Kyiv x Oleksandriya: 2002-11-09 -> 2002-11-10; Obolon Kyiv x Karpaty Lviv: 2003-03-16 -> 2003-03-17; Arsenal Kyiv x Metalist Kharkiv: 2003-04-06 -> 2003-04-07; Metalurh Donetsk x Shakhtar Donetsk: 2003-04-13 -> 2003-04-12; Oleksandriya x Dynamo Kyiv: 2003-04-13 -> 2003-04-12; Obolon Kyiv x Volyn Lutsk: 2003-04-13 -> 2003-04-12; Dnipro x Arsenal Kyiv: 2003-04-13 -> 2003-04-12; Arsenal Kyiv x Chornomorets Odesa: 2003-04-20 -> 2003-04-19; Arsenal Kyiv x Metalurh Donetsk: 2003-05-04 -> 2003-05-05; Kryvbas Kryvyi Rih x Shakhtar Donetsk: 2003-05-11 -> 2003-05-08; Volyn Lutsk x Dynamo Kyiv: 2003-05-11 -> 2003-05-08; Arsenal Kyiv x Obolon Kyiv: 2003-05-17 -> 2003-05-18; Dynamo Kyiv x Shakhtar Donetsk: 2003-05-24 -> 2003-05-21; Shakhtar Donetsk x Karpaty Lviv: 2003-05-28 -> 2003-05-29; Metalurh Zaporizhzhia x Dynamo Kyiv: 2003-05-28 -> 2003-05-29; Oleksandriya x Mariupol: 2003-06-02 -> 2003-06-01; Obolon Kyiv x Chornomorets Odesa: 2003-06-02 -> 2003-06-01; Vorskla Poltava x Dnipro: 2003-06-02 -> 2003-06-01; Volyn Lutsk x Arsenal Kyiv: 2003-06-02 -> 2003-06-01
- datas conferidas: transfermarkt 240 jogos casados (240 no calendário), RSSSF 239 com a data própria do jogo

### 2003/04

- 27 datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada (3 com 2 dias ou mais de diferença, 24 com 1 dia; UKR1-005): Obolon Kyiv x Kryvbas Kryvyi Rih: 2003-07-22 -> 2003-07-21; Shakhtar Donetsk x Tavriya Simferopol: 2003-07-27 -> 2003-07-26; Obolon Kyiv x Metalurh Zaporizhzhia: 2003-08-03 -> 2003-08-02; Dnipro x Mariupol: 2003-08-17 -> 2003-08-18; Obolon Kyiv x Karpaty Lviv: 2003-08-31 -> 2003-09-01; Karpaty Lviv x Dynamo Kyiv: 2003-09-14 -> 2003-09-13; Metalurh Donetsk x Borysfen Boryspil: 2003-09-20 -> 2003-09-19; Tavriya Simferopol x Dnipro: 2003-09-20 -> 2003-09-19; Dynamo Kyiv x Zirka Kropyvnytskyi: 2003-09-20 -> 2003-09-21; Obolon Kyiv x Dynamo Kyiv: 2003-09-27 -> 2003-09-26; Shakhtar Donetsk x Arsenal Kyiv: 2003-09-27 -> 2003-09-28; Karpaty Lviv x Metalurh Donetsk: 2003-09-27 -> 2003-09-28; Dynamo Kyiv x Shakhtar Donetsk: 2003-10-04 -> 2003-10-05; Dynamo Kyiv x Mariupol: 2003-10-18 -> 2003-10-17; Shakhtar Donetsk x Kryvbas Kryvyi Rih: 2003-10-18 -> 2003-10-19; Dnipro x Arsenal Kyiv: 2003-10-18 -> 2003-10-19; Obolon Kyiv x Metalurh Donetsk: 2003-10-18 -> 2003-10-19; Obolon Kyiv x Tavriya Simferopol: 2003-11-02 -> 2003-11-03; Dnipro x Metalurh Zaporizhzhia: 2003-11-09 -> 2003-11-10; Tavriya Simferopol x Dynamo Kyiv: 2003-11-09 -> 2003-11-10; Obolon Kyiv x Volyn Lutsk: 2004-03-14 -> 2004-03-15; Obolon Kyiv x Vorskla Poltava: 2004-03-27 -> 2004-03-28; Obolon Kyiv x Zirka Kropyvnytskyi: 2004-05-02 -> 2004-05-03; Dynamo Kyiv x Metalurh Zaporizhzhia: 2004-05-16 -> 2004-05-18; Tavriya Simferopol x Shakhtar Donetsk: 2004-05-29 -> 2004-05-26; Obolon Kyiv x Dnipro: 2004-05-29 -> 2004-05-26; Obolon Kyiv x Arsenal Kyiv: 2004-06-14 -> 2004-06-15
- datas conferidas: transfermarkt 240 jogos casados (240 no calendário), RSSSF 240 com a data própria do jogo

### 2004/05

- Tavriya Simferopol x Hoverla Uzhhorod (2004-11-28): WO no ogol; fica 3-0 pela matriz da Wikipédia
- Obolon Kyiv x Metalurh Donetsk (2005-06-16): fica 1-1 pela matriz da Wikipédia; o ogol dá 0-1, que fecha pior com as tabelas
- Arsenal Kyiv x Vorskla Poltava (2005-06-16): fica 2-0 pela matriz da Wikipédia; o ogol dá 1-0, que fecha pior com as tabelas
- Borysfen Boryspil x Vorskla Poltava (2005-03-06): W.O., fica 0-3 sem os gols nas tabelas; o ogol dá 0-0
- 8 datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada (0 com 2 dias ou mais de diferença, 8 com 1 dia; UKR1-005): Volyn Lutsk x Metalurh Donetsk: 2004-08-29 -> 2004-08-30; Metalurh Zaporizhzhia x Shakhtar Donetsk: 2004-09-19 -> 2004-09-18; Dynamo Kyiv x Metalurh Donetsk: 2004-09-25 -> 2004-09-24; Shakhtar Donetsk x Arsenal Kyiv: 2004-09-25 -> 2004-09-24; Kryvbas Kryvyi Rih x Shakhtar Donetsk: 2004-10-30 -> 2004-10-29; Metalurh Zaporizhzhia x Dynamo Kyiv: 2004-10-30 -> 2004-10-29; Shakhtar Donetsk x Volyn Lutsk: 2005-03-06 -> 2005-03-05; Arsenal Kyiv x Volyn Lutsk: 2005-04-10 -> 2005-04-09
- datas conferidas: transfermarkt 240 jogos casados (240 no calendário), RSSSF 238 com a data própria do jogo
- 43 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Hoverla Uzhhorod x Dynamo Kyiv (2004-07-20, 20:00 no ogol); Kryvbas Kryvyi Rih x Dnipro (2004-07-20, 20:00 no ogol); Metalist Kharkiv x Metalurh Donetsk (2004-07-20, 20:00 no ogol); Obolon Kyiv x Vorskla Poltava (2004-07-20, 20:00 no ogol); Shakhtar Donetsk x Chornomorets Odesa (2004-07-20, 20:00 no ogol); e mais 38

### 2005/06

- 6 datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada (4 com 2 dias ou mais de diferença, 2 com 1 dia; UKR1-005): Dynamo Kyiv x Stal Alchevsk: 2005-07-23 -> 2005-07-22; Hoverla Uzhhorod x Dynamo Kyiv: 2005-07-31 -> 2005-07-30; Dynamo Kyiv x Shakhtar Donetsk: 2006-05-14 -> 2006-05-10; Stal Alchevsk x Metalist Kharkiv: 2006-07-22 -> 2006-04-22; Vorskla Poltava x Arsenal Kyiv: 2006-07-23 -> 2005-10-30; Dnipro x Metalurh Donetsk: 2006-07-26 -> 2005-09-19
- datas conferidas: transfermarkt 240 jogos casados (240 no calendário), RSSSF 238 com a data própria do jogo
- 21 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Arsenal Kyiv x Dynamo Kyiv (2005-07-17, 20:00 no ogol); Hoverla Uzhhorod x Metalurh Donetsk (2005-07-17, 20:00 no ogol); Mariupol x Vorskla Poltava (2005-07-17, 20:00 no ogol); Metalist Kharkiv x Kryvbas Kryvyi Rih (2005-07-17, 20:00 no ogol); Metalurh Zaporizhzhia x Volyn Lutsk (2005-07-17, 20:00 no ogol); e mais 16

### 2006/07

- Karpaty Lviv x Metalist Kharkiv (2007-03-18): ANU no ogol; fica 0-3 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Karpaty Lviv x Dynamo Kyiv: ogol 1-1; Wikipédia 1-0
- datas conferidas: transfermarkt 240 jogos casados (240 no calendário), RSSSF 239 com a data própria do jogo

### 2007/08

- as tabelas da Wikipédia (en) e da RSSSF contam o Metalist 4-0 Karpaty, de antes da decisão do CAS (02/08/2013) que anulou o jogo; a classificação fica com a derrota para os dois, como a tabela da Wikipédia uk (Metalist 60 pontos, ainda 3º; UKR1-004)
- Zorya Luhansk x Vorskla Poltava (2007-11-10): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Metalist Kharkiv x Karpaty Lviv (2008-04-19): derrota para os dois (decisão fora de campo; o jogo tinha 4-0)
- placar diferente na matriz da Wikipédia — Hoverla Uzhhorod x Dynamo Kyiv: ogol 1-4; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Hoverla Uzhhorod x FC Kharkiv: ogol 0-3; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Naftovyk Okhtyrka x Hoverla Uzhhorod: ogol 3-2; Wikipédia 3-0
- tabela da Wikipédia x jogos — Metalist Kharkiv tabela [30, 19, 6, 5, 51, 27, 63] jogos [30, 18, 6, 6, 47, 27, 60]
- tabela da Wikipédia x jogos — Karpaty Lviv tabela [30, 9, 6, 15, 29, 41, 33] jogos [30, 9, 6, 15, 29, 37, 33]
- tabela da RSSSF x jogos — Metalist Kharkiv tabela [30, 19, 6, 5, 51, 27, 63] jogos [30, 18, 6, 6, 47, 27, 60]
- tabela da RSSSF x jogos — Karpaty Lviv tabela [30, 9, 6, 15, 29, 41, 33] jogos [30, 9, 6, 15, 29, 37, 33]
- 2 datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada (0 com 2 dias ou mais de diferença, 2 com 1 dia; UKR1-005): Metalist Kharkiv x Dnipro: 2008-04-05 -> 2008-04-06; Dnipro x Chornomorets Odesa: 2008-04-26 -> 2008-04-25
- datas conferidas: transfermarkt 239 jogos casados (240 no calendário), RSSSF 238 com a data própria do jogo

### 2008/09

- placar diferente na matriz da Wikipédia — Karpaty Lviv x Arsenal Kyiv: ogol 3-2; Wikipédia 3-1
- tabela da RSSSF x jogos — FC Kharkiv tabela [30, 2, 9, 19, 19, 50, 15] jogos [30, 2, 9, 19, 19, 50, 12] (a tabela da Wikipédia fecha com os jogos)
- 6 datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada (0 com 2 dias ou mais de diferença, 6 com 1 dia; UKR1-005): Dnipro x Dynamo Kyiv: 2008-07-26 -> 2008-07-25; Metalurh Donetsk x Mariupol: 2008-10-04 -> 2008-10-03; Arsenal Kyiv x Dnipro: 2008-10-04 -> 2008-10-03; Zorya Luhansk x FC Kharkiv: 2009-04-12 -> 2009-04-11; FC Kharkiv x Tavriya Simferopol: 2009-04-18 -> 2009-04-17; FC Lviv x Kryvbas Kryvyi Rih: 2009-04-25 -> 2009-04-24
- datas conferidas: transfermarkt 240 jogos casados (240 no calendário), RSSSF 240 com a data própria do jogo

### 2009/10

- datas conferidas: transfermarkt 240 jogos casados (240 no calendário), RSSSF 240 com a data própria do jogo

### 2010/11

- placar diferente na matriz da Wikipédia — Arsenal Kyiv x Tavriya Simferopol: ogol 1-2; Wikipédia 3-1
- 1 datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada (0 com 2 dias ou mais de diferença, 1 com 1 dia; UKR1-005): Metalurh Zaporizhzhia x Dnipro: 2010-10-02 -> 2010-10-01
- datas conferidas: transfermarkt 240 jogos casados (240 no calendário), RSSSF 240 com a data própria do jogo

### 2011/12

- 1 datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada (0 com 2 dias ou mais de diferença, 1 com 1 dia; UKR1-005): Tavriya Simferopol x Arsenal Kyiv: 2012-03-18 -> 2012-03-17
- datas conferidas: transfermarkt 240 jogos casados (240 no calendário), RSSSF 224 com a data própria do jogo

### 2012/13

- Volyn Lutsk x Kryvbas Kryvyi Rih (2013-05-26): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Zorya Luhansk x Dnipro (2012-10-20): fica 3-0 pela matriz da Wikipédia; o ogol dá 3-2, que fecha pior com as tabelas
- Zorya Luhansk x Dnipro (2012-10-20): W.O., fica 3-0 (decisão fora de campo; o jogo tinha 3-0)
- placar diferente na matriz da Wikipédia — Shakhtar Donetsk x Volyn Lutsk: ogol 4-1; Wikipédia 4-0
- Kryvbas Kryvyi Rih: não está na temporada seguinte, mas não caiu (D-18; fora da zona de queda): expulso da liga depois da temporada, sem o atestado (RSSSF: "After the season the PL expelled Kryvbas Kryvyj Rih after the team failed attestation"; Wikipédia uk: "Кривбас (не отримав атестата)")
- Hoverla Uzhhorod: na zona de queda, mas jogou a temporada seguinte (rebaixado em campo, readmitido): ficou com a vaga do Kryvbas, expulso (RSSSF: "Hoverla Uzhhorod were to be relegated but due to the expulsion of Kryvbas the team was allowed to remain in the PL")
- Metalurh Zaporizhzhia: na zona de queda, mas jogou a temporada seguinte (rebaixado em campo, readmitido): ficou porque o Stal Alchevsk, 2º da First League, recusou o acesso (RSSSF: "Metalurh Zaporizhzhja were to be relegated, but as Stal' Alchevs'k, who finished in second place in the 2012-13 First League, refused promotion, Metalurh was allowed to remain")
- datas conferidas: transfermarkt 239 jogos casados (240 no calendário), RSSSF 238 com a data própria do jogo

### 2013/14

- 14 jogos do Arsenal Kyiv anulados (n/p, sem placar; o de campo na observação; o ogol não os tem): o Arsenal Kyiv pediu falência e desistiu em 29/10/2013, na 14ª rodada; os resultados dele foram anulados e ele saiu da tabela (Wikipédia: "Club officially expelled from the league"; RSSSF: "record at withdrawal")
- Sevastopol: não está na temporada seguinte, mas não caiu (D-18; fora da zona de queda): excluído com os clubes da Crimeia, depois da anexação pela Rússia em 2014 (RSSSF 2014/15: "expulsion of teams based in Crimea (FC Sevastopol, Tavria Simferopol) following annexation by Russia")
- 14 jogos sem data no ogol com a data do transfermarkt (UKR1-008): Arsenal Kyiv x Dynamo Kyiv (2013-10-20); Arsenal Kyiv x Mariupol (2013-08-24); Arsenal Kyiv x Metalist Kharkiv (2013-07-20); Arsenal Kyiv x Sevastopol (2013-09-30); Arsenal Kyiv x Volyn Lutsk (2013-09-14); Arsenal Kyiv x Vorskla Poltava (2013-08-03); Chornomorets Odesa x Arsenal Kyiv (2013-08-16); Dnipro x Arsenal Kyiv (2013-07-13); Hoverla Uzhhorod x Arsenal Kyiv (2013-09-21); Karpaty Lviv x Arsenal Kyiv (2013-07-27); Metalurh Donetsk x Arsenal Kyiv (2013-08-11); Shakhtar Donetsk x Arsenal Kyiv (2013-10-05); Tavriya Simferopol x Arsenal Kyiv (2013-10-25); Zorya Luhansk x Arsenal Kyiv (2013-09-01)
- datas conferidas: transfermarkt 224 jogos casados (224 no calendário), RSSSF 222 com a data própria do jogo

### 2014/15

- Volyn Lutsk x Metalist Kharkiv (2014-12-24): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Chornomorets Odesa x Metalist Kharkiv (2015-05-31, rodada 26): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Metalurh Donetsk não está na temporada seguinte, mas não caiu: fundiu-se com o Stal Dniprodzerzhynsk, que ficou com a vaga dele na Premier League de 2015/16 (Wikipédia, 14/06/2015)
- datas conferidas: transfermarkt 181 jogos casados (181 no calendário), RSSSF 180 com a data própria do jogo

### 2015/16

- Metalurh Zaporizhzhia x Hoverla Uzhhorod (2016-03-05): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Vorskla Poltava x Metalurh Zaporizhzhia (2016-03-12): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Metalurh Zaporizhzhia x Shakhtar Donetsk (2016-03-19): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Dnipro x Metalurh Zaporizhzhia (2016-04-02): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Metalist Kharkiv x Metalurh Zaporizhzhia (2016-04-09): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Metalurh Zaporizhzhia x Stal Kamianske (2016-04-16): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Olimpik Donetsk x Metalurh Zaporizhzhia (2016-04-23): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Metalurh Zaporizhzhia x Chornomorets Odesa (2016-04-30): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Dynamo Kyiv x Metalurh Zaporizhzhia (2016-05-07): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Metalurh Zaporizhzhia x Karpaty Lviv (2016-05-15): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Karpaty Lviv x Volyn Lutsk (2015-09-27): fica 0-2 pela matriz da Wikipédia; o ogol dá 0-1, que fecha pior com as tabelas
- Hoverla Uzhhorod: não está na temporada seguinte, mas não caiu (D-18; fora da zona de queda): ficou sem licença para 2016/17 (RSSSF: "Metalist Kharkiv and Hoverla Uzhhorod have not obtained a license for 2016-17 and will sit out the season")
- Metalist Kharkiv: não está na temporada seguinte, mas não caiu (D-18; fora da zona de queda): ficou sem licença para 2016/17 (RSSSF: "Metalist Kharkiv and Hoverla Uzhhorod have not obtained a license for 2016-17 and will sit out the season")
- Metalurh Zaporizhzhia não está na temporada seguinte, mas não caiu: desistiu no meio da temporada (falência); os jogos que faltavam viraram W.O. (Wikipédia)
- datas conferidas: transfermarkt 182 jogos casados (182 no calendário), RSSSF 172 com a data própria do jogo

### 2016/17

- Dnipro x Volyn Lutsk (2017-05-31): ANU no ogol; fica 0-3 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Dnipro x Karpaty Lviv: ogol 0-0, 2-3; Wikipédia 1-1, 2-3
- tabela da RSSSF x jogos — Dnipro tabela [22, 4, 10, 8, 21, 30, 7] jogos [22, 4, 10, 8, 21, 30, 10] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Dnipro tabela [31, 8, 13, 10, 31, 37, 13] jogos [32, 8, 13, 11, 31, 40, 13] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Volyn Lutsk tabela [31, 3, 4, 24, 14, 51, 7] jogos [32, 4, 4, 24, 17, 51, 10] (a tabela da Wikipédia fecha com os jogos)
- datas conferidas: transfermarkt 169 jogos casados (192 no calendário), RSSSF 165 com a data própria do jogo
- 1 jogo com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Volyn Lutsk x Vorskla Poltava (2017-05-05, 20:00 no ogol)

### 2017/18

- Mariupol x Dynamo Kyiv (2017-08-27): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Veres Rivne não está na temporada seguinte, mas não caiu: fundiu-se com o FC Lviv, que ficou com a vaga dele em 2018/19 (Wikipédia: "a team swap after merging with NK Veres Rivne")
- datas conferidas: transfermarkt 123 jogos casados (132 no calendário), RSSSF 173 com a data própria do jogo

### 2018/19

- datas conferidas: transfermarkt 127 jogos casados (132 no calendário), RSSSF 179 com a data própria do jogo

### 2019/20

- 3 jogos do play-off pela vaga europeia (entre o play-off e o play-out, depois da liga), fora do pacote: Kolos Kovalivka x Dnipro-1 (2020-07-25); Oleksandriya x Mariupol (2020-07-25); Kolos Kovalivka x Mariupol (2020-07-29)
- Vorskla Poltava x Karpaty Lviv (2020-06-07): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Karpaty Lviv x Olimpik Donetsk (2020-06-21): ANU no ogol; fica 0-3 pela matriz da Wikipédia
- Karpaty Lviv x Mariupol (2020-07-01): ANU no ogol; fica 0-3 pela matriz da Wikipédia
- Mariupol x Karpaty Lviv (2020-07-04): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Karpaty Lviv x Dnipro-1 (2020-07-08): ANU no ogol; fica 0-3 pela matriz da Wikipédia
- Karpaty Lviv x Vorskla Poltava (2020-07-12): ANU no ogol; fica 0-3 pela matriz da Wikipédia
- Dnipro-1 x Karpaty Lviv (2020-07-15): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Olimpik Donetsk x Karpaty Lviv (2020-07-19): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Karpaty Lviv não está na temporada seguinte, mas não caiu: excluído da liga no grupo de rebaixamento por não comparecer a dois jogos; os que faltavam viraram W.O. (Wikipédia)
- datas conferidas: transfermarkt 131 jogos casados (132 no calendário), RSSSF 165 com a data própria do jogo
- 4 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Mariupol x Dnipro-1 (2020-06-27, 21:00 no ogol); Vorskla Poltava x Olimpik Donetsk (2020-06-27, 21:00 no ogol); Dnipro-1 x Karpaty Lviv (2020-07-15, 20:00 no ogol); Olimpik Donetsk x Karpaty Lviv (2020-07-19, 20:00 no ogol)

### 2020/21

- Inhulets Petrove x Shakhtar Donetsk (2020-12-13): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Olimpik Donetsk: não está na temporada seguinte, mas não caiu (D-18; fora da zona de queda): desistiu depois da temporada (RSSSF: "after the season, Olimpik Donets'k withdrew")
- Mynai: na zona de queda, mas jogou a temporada seguinte (rebaixado em campo, readmitido): ficou com a vaga do Olimpik Donetsk, que desistiu (RSSSF: "after the season, Olimpik Donets'k withdrew; because of that, FC Mynaj were reinstated in the Premier League")
- datas conferidas: transfermarkt 182 jogos casados (182 no calendário), RSSSF 168 com a data própria do jogo

### 2021/22

- temporada interrompida depois da 18ª rodada pela invasão russa (24/02/2022): sem campeão e sem rebaixamento (RSSSF: "abandoned due to Russian invasion"); a classificação é a do momento da interrupção
- Inhulets Petrove x Rukh Lviv (2021-12-16, rodada 11): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Desna Chernihiv não está na temporada seguinte, mas não caiu: não pôde disputar 2022/23, com o estádio destruído e a cidade na guerra (Wikipédia: "cannot compete next season due to destroyed infrastructure"); a temporada foi interrompida, sem rebaixamento
- Mariupol não está na temporada seguinte, mas não caiu: não pôde disputar 2022/23, com o estádio destruído e a cidade na guerra (Wikipédia: "cannot compete next season due to destroyed infrastructure"); a temporada foi interrompida, sem rebaixamento
- datas conferidas: transfermarkt 143 jogos casados (143 no calendário), RSSSF 126 com a data própria do jogo

### 2022/23

- Mynai x Zorya Luhansk (2023-06-04): fica 3-0, decidido fora de campo (nota da matriz da Wikipédia); o ogol dá 0-3
- placar diferente na matriz da Wikipédia — Vorskla Poltava x Dnipro-1: ogol 1-1; Wikipédia 0-0
- datas conferidas: transfermarkt 240 jogos casados (240 no calendário), RSSSF 210 com a data própria do jogo

### 2023/24

- Oleksandriya x Shakhtar Donetsk (2024-02-26): DA no ogol; fica 0-3 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Vorskla Poltava x Mynai: ogol 2-3; Wikipédia 2-2
- Dnipro-1 não está na temporada seguinte, mas não caiu: faliu e desistiu de todas as competições de 2024/25, depois de terminar em 4º (Wikipédia: "withdrew from all tournaments of the 2024–25 season due to financial hardship")
- datas conferidas: transfermarkt 240 jogos casados (240 no calendário), RSSSF 210 com a data própria do jogo

### 2024/25

- Chornomorets Odesa x Inhulets Petrove: o ogol dá 2025-09-14 (fora da temporada); fica 2024-09-14, o mesmo dia e mês no ano da temporada (perto dos outros jogos da rodada 6)
- placar diferente na matriz da Wikipédia — Obolon Kyiv (2013) x LNZ Cherkasy: ogol 0-0; Wikipédia 1-0
- 2 datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada (2 com 2 dias ou mais de diferença, 0 com 1 dia; UKR1-005): Polissya Zhytomyr x Vorskla Poltava: 2025-04-13 -> 2024-10-06; Vorskla Poltava x Polissya Zhytomyr: 2025-04-11 -> 2025-04-13
- datas conferidas: transfermarkt 240 jogos casados (240 no calendário), RSSSF 240 com a data própria do jogo

### 2025/26

- Oleksandriya x Obolon Kyiv (2013) (2026-02-23): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Rukh Lviv não está na temporada seguinte, mas não caiu: desistiu da Premier League depois da temporada (Wikipédia: "Rukh Lviv (withdrew)"; a barragem de rebaixamento ficou com o Oleksandriya no lugar dele)
- datas conferidas: transfermarkt 240 jogos casados (240 no calendário), RSSSF 225 com a data própria do jogo

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_ukr.py` (identidade 1, Guilherme, 16/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 16/12/2026, com a regra da Europa por cima (D-230 e D-232, 26/12/2026: clube refundado é outro clube): o Karpaty Lviv (2020), o Metalist Kharkiv (2019) e o Obolon Kyiv (2013, o ex-Obolon-Brovar) com chave própria, à parte do Karpaty de 1963, do Metalist de 1925 e do Obolon de 1992 (a Wikipédia uk tem um artigo para cada um). Metalist Kharkiv separado do Metalist 1925 Kharkiv (que hoje se chama FC Kharkiv); o FC Kharkiv de 2005/06 a 2008/09 é outro clube; os dois Kryvbas (1959-2013 e 2020) juntos (as duas Wikipédias têm um artigo só); Dnipro separado do Dnipro-1; Arsenal Kyiv com o CSKA Kyiv; Mariupol com o Metalurh e o Illichivets.
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`; a RSSSF usa transliterações russas e alemãs nos primeiros anos e eslovacas nos últimos).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`; os nomes da época, nas entradas `epoca:`.

## O que não deu para coletar

- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga ucraniana.
- **Cidade de cada época** (D-29 a 1; UKR1-010): o Shakhtar, o Zorya, o Olimpik e o Stal jogaram longe de casa desde 2014 (guerra no Donbass); o texto está em `CIDADES_DA_EPOCA` (clubes_ukr.py), mas o clubes.csv da Europa ainda não tem a coluna `observacao` (pedido ao código comum).
- **Mando de 4 pares com as fontes divididas** (UKR1-007): 2009/10 Shakhtar x Zorya e 2014/15 Mariupol x Volyn, Chornomorets e Dynamo; o ogol e as matrizes en e uk dão um mando, o transfermarkt e a RSSSF o outro. Fica o do ogol, até uma 4ª fonte.
