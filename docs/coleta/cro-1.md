# Campeonato Croata (1ª divisão) — coleta de dados

Gerado por `python coleta/cro-1/importar.py`. Pacote em `data/coleta/cro-1/pacote/`.

**Edições:** 35, de 1992 a 2025/26: os 35 títulos da 1ª divisão croata desde a independência (lista da RSSSF).

**Total:** 7010 jogos, 18487 gols, 41 clubes. Sem autores dos gols e cartões (nem a ESPN nem o football-data cobrem a liga).

**Hora:** a hora local do jogo, no horário de Zagreb (`Europe/Zagreb`; PE-T1): 4829 pelo ogol (no horário de Brasília), convertidas por `coleta/comum-europa/fuso.py`. A ESPN vem na frente; depois, o ogol; depois, o football-data. 147 horas do ogol ficam de fora (143 passam da meia-noite no horário local e 4 caem antes das 08:00 ou depois das 22:59): é a marca de hora desconhecida do ogol.

**Fontes:**
- ogol (zerozero): base dos jogos em todas as temporadas, com data, hora e rodada; calendários em `data/cache/ogol-cro-1/`;
- Wikipédia (en): tabelas (ordem oficial, punições, pontos dos grupos finais) e matriz de resultados (conferência);
- RSSSF: página de cada temporada (tabela e, desde 1997/98, os jogos com data, para conferir placar, mando e W.O.), lista de campeões e de artilheiros;
- revisão de 24/12/2026 (achados CRO1-001 a CRO1-012): o arquivo oficial da liga (hnl.hr, jogos e tabelas oficiais de 17 temporadas, em `data/coleta/cro-1/hnl/`), o calendário do transfermarkt (rodada e data, 12 temporadas, em `data/coleta/cro-1/transfermarkt/`), a lista oficial de artilheiros da federação (HNS, gols de cada jogador por temporada até 2024/25, em `data/coleta/cro-1/hns/`) e a Wikipédia hr (1995/96 e 2012/13, em `data/coleta/cro-1/wikipedia-hr/`); cada correção está no importador com a fonte.

**Artilheiros:** 36 de 37 artilheiros com os mesmos gols na lista oficial da HNS; sem a temporada na lista, que vai até 2024/25: 2025/26. Nomes com os acentos da Wikipédia en (caixa "league topscorer").

**Regras:** cada tabela publicada é comparada com a tabela calculada dos jogos. A ordem da classificação final é a oficial (com grupos finais, o grupo do título, depois o de rebaixamento). Pontos 2-1-0 até 1993/94 e 3-1-0 depois. Rebaixado = clube que não está na 1ª divisão na temporada seguinte. Placar ou mando do ogol diferente da RSSSF: fica o da RSSSF quando a matriz da Wikipédia concorda com ela e as tabelas não fecham pior. A liga B de 1995/96 e 1996/97 (Prva B HNL) e os play-offs de rebaixamento contra a 2ª divisão ficam de fora.

**Formatos:** 1992 em ano civil (fevereiro a junho), sem rebaixamento; turno e returno com 16 a 18 clubes até 1996/97, em 2001/02 e de 2009/10 a 2011/12; 1995/96 em liga A e liga B, com 2ª fase (grupo do título e play-off da liga A, cada um com um clube da liga B); grupos do título e de rebaixamento depois da fase regular em 1997/98, 1998/99 e de 2000/01 a 2005/06; três turnos com 12 clubes em 1999/00, de 2006/07 a 2008/09 e em 2012/13; quatro turnos com 10 clubes desde 2013/14.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 37 tabelas, confronto direto em 14, média de gols em 0).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1992 | 12 | 132 | 315 | 0 | 1 / 0 | Hajduk Split | — |
| 1992/93 | 16 | 240 | 594 | 0 | 2 / 0 | Dinamo Zagreb | — |
| 1993/94 | 18 | 306 | 839 | 0 | 1 / 0 | Hajduk Split | — |
| 1994/95 | 16 | 240 | 605 | 0 | 1 / 0 | Hajduk Split | — |
| 1995/96 | 14 | 218 | 577 | 0 | 3 / 0 | Dinamo Zagreb | — |
| 1996/97 | 16 | 240 | 649 | 0 | 2 / 0 | Dinamo Zagreb | — |
| 1997/98 | 12 | 192 | 494 | 0 | 3 / 0 | Dinamo Zagreb | — |
| 1998/99 | 12 | 192 | 541 | 0 | 4 / 0 | Dinamo Zagreb | — |
| 1999/00 | 12 | 198 | 534 | 0 | 2 / 0 | Dinamo Zagreb | — |
| 2000/01 | 12 | 192 | 548 | 0 | 4 / 0 | Hajduk Split | — |
| 2001/02 | 16 | 240 | 680 | 0 | 2 / 0 | NK Zagreb | — |
| 2002/03 | 12 | 192 | 521 | 0 | 4 / 0 | Dinamo Zagreb | — |
| 2003/04 | 12 | 192 | 531 | 0 | 4 / 0 | Hajduk Split | — |
| 2004/05 | 12 | 192 | 519 | 0 | 4 / 0 | Hajduk Split | — |
| 2005/06 | 12 | 192 | 513 | 0 | 4 / 0 | Dinamo Zagreb | — |
| 2006/07 | 12 | 198 | 561 | 0 | 1 / 1 | Dinamo Zagreb | Kamen Ingrad -2 pontos |
| 2007/08 | 12 | 198 | 573 | 0 | 2 / 0 | Dinamo Zagreb | — |
| 2008/09 | 12 | 198 | 522 | 0 | 2 / 0 | Dinamo Zagreb | Croatia Sesvete -1 pontos |
| 2009/10 | 16 | 240 | 649 | 0 | 2 / 0 | Dinamo Zagreb | — |
| 2010/11 | 16 | 240 | 531 | 0 | 1 / 1 | Dinamo Zagreb | — |
| 2011/12 | 16 | 240 | 579 | 0 | 1 / 1 | Dinamo Zagreb | Karlovac -1 pontos; Varaždin -1 pontos |
| 2012/13 | 12 | 198 | 489 | 0 | 2 / 0 | Dinamo Zagreb | — |
| 2013/14 | 10 | 180 | 516 | 0 | 2 / 0 | Dinamo Zagreb | — |
| 2014/15 | 10 | 180 | 519 | 0 | 2 / 0 | Dinamo Zagreb | Hajduk Split -3 pontos |
| 2015/16 | 10 | 180 | 410 | 0 | 2 / 0 | Dinamo Zagreb | — |
| 2016/17 | 10 | 180 | 435 | 0 | 2 / 0 | Rijeka | — |
| 2017/18 | 10 | 180 | 496 | 0 | 2 / 0 | Dinamo Zagreb | — |
| 2018/19 | 10 | 180 | 510 | 0 | 2 / 0 | Dinamo Zagreb | — |
| 2019/20 | 10 | 180 | 450 | 0 | 2 / 0 | Dinamo Zagreb | — |
| 2020/21 | 10 | 180 | 456 | 0 | 2 / 0 | Dinamo Zagreb | — |
| 2021/22 | 10 | 180 | 504 | 0 | 2 / 0 | Dinamo Zagreb | — |
| 2022/23 | 10 | 180 | 445 | 0 | 2 / 0 | Dinamo Zagreb | — |
| 2023/24 | 10 | 180 | 479 | 0 | 2 / 0 | Dinamo Zagreb | — |
| 2024/25 | 10 | 180 | 424 | 0 | 2 / 0 | Rijeka | — |
| 2025/26 | 10 | 180 | 479 | 0 | 2 / 0 | Dinamo Zagreb | — |

## Conferência e ocorrências, temporada a temporada

### 1992

- sem ocorrências

### 1992/93

- sem ocorrências

### 1993/94

- sem ocorrências

### 1994/95

- sem ocorrências

### 1995/96

- Dinamo Zagreb x Cibalia: o ogol e a RSSSF dão Cibalia 0-3 Croatia (agosto) e Croatia 2-2 Cibalia (novembro), o mando nominal (o de agosto foi jogado em Zagreb e o de novembro em Vinkovci; kroa96: "[ZG]", "[VI]"). Fica o mando da liga (hnl.hr: "Croatia 3:0 Cibalia" no 2. kolo e "Cibalia 2:2 Croatia" no 13. kolo), que é o da Wikipédia hr e o da matriz da Wikipédia en (D-80, CRO1-004); o mando nominal fica na observação dos jogos
- a 8ª rodada do play-off da liga A fica em 24/04/1996, a data da liga (hnl.hr, "8. kolo" da Liga za "A"); o ogol e a RSSSF ("8. kolo, 28. 4. 96.") a põem no dia da 9ª rodada e a Wikipédia hr dá 23/04 (CRO1-007)
- classificação final pela tabela da última fase (D-74, CRO1-001): os números são só os do grupo do título e do play-off da liga A (as tabelas oficiais da hnl.hr e da Wikipédia), e os pontos de bônus da fase regular ficam em ajuste_pontos
- Marsonia x Istra (1995-10-22): fica 0-3 (W.O. (RSSSF, kroa96: "0-3 (awd)"))
- Marsonia x Suhopolje (1996-04-07): fica 0-3 (W.O. (RSSSF, kroa96: "0-3 awd"))

### 1996/97

- sem ocorrências

### 1997/98

- classificação final pela tabela da última fase (D-74, CRO1-001): os números são só os do grupo do título e do de rebaixamento (as tabelas oficiais da hnl.hr e da Wikipédia), e a metade dos pontos da fase regular, levada para os grupos, fica em ajuste_pontos
- artilheiro Mate Baturina: 19 gols (19 pela lista oficial da HNS (1997/98: 19), pela Wikipédia en ("Mate Baturina (19)") e pela lista de artilheiros da Wikipédia hr; a RSSSF dá 18 (CRO1-010))

### 1998/99

- classificação final pela tabela da última fase (D-74, CRO1-001): os números são só os do grupo do título e do de rebaixamento (as tabelas oficiais da hnl.hr e da Wikipédia), e a metade dos pontos da fase regular, levada para os grupos, fica em ajuste_pontos
- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Rijeka x Hrvatski Dragovoljac, ogol 1999-04-25, RSSSF 1999-03-14)

### 1999/00

- 6 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Varaždin x Vukovar '91, ogol 2000-04-24, RSSSF 2000-04-22)
- placar diferente na matriz da Wikipédia — Šibenik x NK Zagreb: ogol 2-1, 2-1; Wikipédia 2-0, 2-1

### 2000/01

- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: NK Zagreb x Osijek, ogol 2000-10-19, RSSSF 2000-10-18)

### 2001/02

- sem ocorrências

### 2002/03

- sem ocorrências

### 2003/04

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Rijeka x Cibalia, ogol 2003-07-24, RSSSF 2003-07-25)
- placar diferente na matriz da Wikipédia — Marsonia x Hajduk Split: ogol 0-1; Wikipédia 0-0

### 2004/05

- 14 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Međimurje x Hajduk Split, ogol 2004-08-07, RSSSF 2004-08-08)
- hora do ogol que passa da meia-noite no horário de Zagreb (a marca de hora desconhecida do ogol), fica sem hora: 135 jogos

### 2005/06

- Istra 1961 x Varaždin (2005-08-06): fica 0-2 pela matriz da Wikipédia; o ogol dá 0-1, que fecha pior com as tabelas
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['NK Zagreb', 'Cibalia'])
- NK Zagreb à frente de Cibalia (mesmos pontos): tabela oficial da liga (https://hnl.hr/povijest/rezultati-i-poretci/?sid=15, Liga za ostanak): 3º NK Zagreb, 4º Cibalia, pelo confronto direto (5 a 5 pontos, 3-3 nos gols, 2 gols fora do NK Zagreb a 0; o cálculo do pacote não usa os gols fora); a Wikipédia en põe pelo saldo geral

### 2006/07

- a tabela da RSSSF dá 13 pontos ao Kamen Ingrad (3 vitórias e 4 empates); a da Wikipédia dá 11, com a punição de 2 pontos ("docked 2 points"), que a RSSSF não traz: fica a da Wikipédia
- tabela da RSSSF x jogos — Kamen Ingrad tabela [33, 3, 4, 26, 27, 77, 13] jogos [33, 3, 4, 26, 27, 77, 11] (a tabela da Wikipédia fecha com os jogos)

### 2007/08

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Inter Zaprešić x Rijeka, ogol 2008-03-28, RSSSF 2008-03-27)
- hora do ogol que passa da meia-noite no horário de Zagreb (a marca de hora desconhecida do ogol), fica sem hora: Inter Zaprešić x Dinamo Zagreb (2007-08-04, 20:00 no ogol); Međimurje x Varaždin (2007-08-04, 20:00 no ogol); Osijek x Rijeka (2007-08-04, 20:00 no ogol); Zadar x Šibenik (2007-08-04, 20:00 no ogol)

### 2008/09

- Hajduk Split x Zadar (2008-07-27): mando pela RSSSF e pela matriz da Wikipédia; o ogol dá Zadar x Hajduk Split

### 2009/10

- Inter Zaprešić e NK Zagreb terminaram com 33 pontos; o Inter fica à frente pelo confronto direto (3-0 fora e 1-3 em casa, 4 a 3 no total), como na tabela oficial da liga (hnl.hr)
- Karlovac à frente de Osijek (mesmos pontos): tabela oficial da liga (https://hnl.hr/povijest/rezultati-i-poretci/?sid=19): 5º Karlovac, 6º Osijek, pelo confronto direto (6 a 0 pontos); a Wikipédia en põe pelo saldo geral

### 2010/11

- a tabela da RSSSF tem dois erros de digitação (Zadar 30 gols pró e Varaždin 37 contra, a Wikipédia e os jogos dão 31 e 38): fica a da Wikipédia, que fecha com os jogos
- tabela da RSSSF x jogos — Zadar tabela [30, 11, 5, 14, 30, 34, 38] jogos [30, 11, 5, 14, 31, 34, 38] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Varaždin tabela [30, 9, 9, 12, 32, 37, 36] jogos [30, 9, 9, 12, 32, 38, 36] (a tabela da Wikipédia fecha com os jogos)
- NK Zagreb à frente de Šibenik (mesmos pontos): tabela oficial da liga (https://hnl.hr/povijest/rezultati-i-poretci/?sid=20): 12º NK Zagreb, 13º Šibenik, pelo confronto direto (4 a 1 pontos); a Wikipédia en põe pelo saldo geral

### 2011/12

- o Varaždin não jogou duas partidas e foi excluído (rebaixado à liga do condado); as 8 partidas que faltavam ficaram 3-0 para os adversários (RSSSF, kroa2012: "(awarded)"). A tabela da RSSSF conta os 30 jogos (fecha com os jogos); a da Wikipédia e a oficial da liga (hnl.hr) dão ao Varaždin só os 24 jogados em campo e às outras os 3-0. Ficam os 30 jogos, com a tabela oficial na observação da linha (D-79, CRO1-012)
- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Šibenik x Varaždin, ogol 2011-08-01, RSSSF 2011-07-31)
- tabela da Wikipédia x jogos — Varaždin tabela [24, 2, 3, 19, 16, 52, 8] jogos [30, 2, 3, 25, 16, 70, 8] (a tabela da RSSSF fecha com os jogos)
- NK Zagreb à frente de Cibalia (mesmos pontos): tabela oficial da liga (https://hnl.hr/povijest/rezultati-i-poretci/?sid=21): 5º NK Zagreb, 6º Cibalia, pelo confronto direto (4 a 1 pontos); a Wikipédia en põe pelo saldo geral
- rebaixados (Karlovac, Lučko, Varaždin, Šibenik) diferentes da marca da Wikipédia (Karlovac, Lučko, Šibenik)
- hora do ogol que passa da meia-noite no horário de Zagreb (a marca de hora desconhecida do ogol), fica sem hora: RNK Split x Slaven Belupo (2011-07-31, 19:00 no ogol); Zadar x Hajduk Split (2011-08-01, 21:00 no ogol); Šibenik x Varaždin (2011-08-01, 20:00 no ogol)

### 2012/13

- 5 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: NK Zagreb x RNK Split, ogol 2012-09-22, RSSSF 2012-09-21)
- hora do ogol que passa da meia-noite no horário de Zagreb (a marca de hora desconhecida do ogol), fica sem hora: Rijeka x Hajduk Split (2012-09-01, 20:00 no ogol)
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: NK Zagreb x Cibalia (2012-08-31, 18:00 no ogol); Lokomotiva Zagreb x Dinamo Zagreb (2012-09-01, 18:00 no ogol); RNK Split x Inter Zaprešić (2012-09-01, 18:00 no ogol); Zadar x Istra 1961 (2012-09-01, 18:00 no ogol)
- artilheiro Leon Benko: 18 gols (18 pela lista oficial da HNS, pela Wikipédia en ("18 goals") e hr ("18 golova") e pelo transfermarkt (18 gols em 30 jogos); a RSSSF dá 19 (CRO1-009))

### 2013/14

- Dinamo Zagreb x Hajduk Split (2014-05-17): fica 3-0, decidido fora de campo (RSSSF: "awarded 3-0, abandoned at 1-0 in 85'"); o ogol dá 1-0
- placar diferente na matriz da Wikipédia — Lokomotiva Zagreb x Slaven Belupo: ogol 1-0, 2-1; Wikipédia 1-0, 1-0

### 2014/15

- Dinamo Zagreb x Hajduk Split (2014-11-22): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Slaven Belupo x Osijek (2014-09-21): fica 2-0 pela RSSSF e pela matriz da Wikipédia; o ogol dá 0-2
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Istra 1961 x Osijek, ogol 2014-08-30, RSSSF 2014-08-29)
- placar diferente na matriz da Wikipédia — NK Zagreb x Slaven Belupo: ogol 1-0, 1-1; Wikipédia 2-1, 1-0
- placar diferente na matriz da Wikipédia — NK Zagreb x RNK Split: ogol 1-2, 2-1; Wikipédia 1-1, 1-2

### 2015/16

- sem ocorrências

### 2016/17

- Dinamo Zagreb x Rijeka (2017-05-27): fica 5-2 pela RSSSF e pela matriz da Wikipédia; o ogol dá 1-3

### 2017/18

- Cibalia x Istra 1961 (2017-11-04): fica 1-4 pela RSSSF e pela matriz da Wikipédia; o ogol dá 2-3
- Hajduk Split x Rudeš (2018-03-03): mando pela RSSSF e pela matriz da Wikipédia; o ogol dá Rudeš x Hajduk Split

### 2018/19

- Dinamo Zagreb x Lokomotiva Zagreb (2018-08-25): mando pela RSSSF e pela matriz da Wikipédia; o ogol dá Lokomotiva Zagreb x Dinamo Zagreb
- Inter Zaprešić x Rudeš (2018-08-31): mando pela RSSSF e pela matriz da Wikipédia; o ogol dá Rudeš x Inter Zaprešić
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Dinamo Zagreb x Lokomotiva Zagreb, ogol 2018-08-25, RSSSF 2018-11-11)

### 2019/20

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Gorica x Dinamo Zagreb, ogol 2019-10-18, RSSSF 2019-10-19)

### 2020/21

- sem ocorrências

### 2021/22

- sem ocorrências

### 2022/23

- sem ocorrências

### 2023/24

- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Istra 1961 x Rudeš, ogol 2023-08-27, RSSSF 2023-08-28)

### 2024/25

- placar diferente na matriz da Wikipédia — Šibenik x Osijek: ogol 1-3, 4-1; Wikipédia 1-2, 4-1

### 2025/26

- 5 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Hajduk Split x Istra 1961, ogol 2026-01-25, RSSSF 2026-01-24)

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_cro.py`, pela linhagem do clube (o alvo do link da Wikipédia, seguindo os redirecionamentos): HAŠK Građanski, Croatia Zagreb e Dinamo Zagreb são o mesmo clube; Varteks e Varaždin (o de 1931, extinto em 2015) também; Inker e Inter Zaprešić; Mladost 127 e Suhopolje; Zadarkomerc e Zadar; NK Pula, Pula 1856 e Istra 1961. Separados, como na Wikipédia: Varaždin (1931-2015) e Varaždin (2012); Istra (o antigo) e Istra 1961; Vukovar '91 e Vukovar 1991; Radnik Velika Gorica e Gorica (2009).
- Clubes que o ogol junta num código e a Wikipédia separa (os dois Varaždin, Istra e Istra 1961, os dois Vukovar): fica o membro da família que está nas tabelas da temporada. O código 12437 do ogol ("NK Pomorac Kostrena") é o Primorac Stobreč em 1993/94 e 1994/95 (tabelas e matrizes da RSSSF e da Wikipédia).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Autores dos gols e cartões:** nem a ESPN nem o football-data cobrem a liga croata, e as páginas da RSSSF não trazem os autores.
- **A liga B de 1995/96 e 1996/97** (a 2ª divisão de fato) e os play-offs de rebaixamento: fora do escopo.
- **Datas conferidas:** em 13 temporadas há datas do ogol diferentes da RSSSF em dias (a RSSSF às vezes dá a data da rodada); ficam as do ogol (contadas temporada a temporada acima).
