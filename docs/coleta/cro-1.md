# Campeonato Croata (1ª divisão) — coleta de dados

Gerado por `python coleta/cro-1/importar.py`. Pacote em `data/coleta/cro-1/pacote/`.

**Edições:** 35, de 1992 a 2025/26: os 35 títulos da 1ª divisão croata desde a independência (lista da RSSSF).

**Total:** 7010 jogos, 18487 gols, 41 clubes. Sem autores dos gols e cartões (nem a ESPN nem o football-data cobrem a liga).

**Fontes:**
- ogol (zerozero): base dos jogos em todas as temporadas, com data, hora e rodada; calendários em `data/cache/ogol-cro-1/`;
- Wikipédia (en): tabelas (ordem oficial, punições, pontos dos grupos finais) e matriz de resultados (conferência);
- RSSSF: página de cada temporada (tabela e, desde 1997/98, os jogos com data, para conferir placar, mando e W.O.), lista de campeões e de artilheiros.

**Regras:** cada tabela publicada é comparada com a tabela calculada dos jogos. A ordem da classificação final é a oficial (com grupos finais, o grupo do título, depois o de rebaixamento). Pontos 2-1-0 até 1993/94 e 3-1-0 depois. Rebaixado = clube que não está na 1ª divisão na temporada seguinte. Placar ou mando do ogol diferente da RSSSF: fica o da RSSSF quando a matriz da Wikipédia concorda com ela e as tabelas não fecham pior. A liga B de 1995/96 e 1996/97 (Prva B HNL) e os play-offs de rebaixamento contra a 2ª divisão ficam de fora.

**Formatos:** 1992 em ano civil (fevereiro a junho), sem rebaixamento; turno e returno com 16 a 18 clubes até 1996/97, em 2001/02 e de 2009/10 a 2011/12; 1995/96 em liga A e liga B, com 2ª fase (grupo do título e play-off da liga A, cada um com um clube da liga B); grupos do título e de rebaixamento depois da fase regular em 1997/98, 1998/99 e de 2000/01 a 2005/06; três turnos com 12 clubes em 1999/00, de 2006/07 a 2008/09 e em 2012/13; quatro turnos com 10 clubes desde 2013/14.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 41 tabelas, confronto direto em 10, média de gols em 0).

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

- placar diferente na matriz da Wikipédia — Cibalia x Varaždin: ogol 2-1; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Varaždin x Cibalia: ogol 2-2; Wikipédia 1-2

### 1993/94

- sem ocorrências

### 1994/95

- sem ocorrências

### 1995/96

- Cibalia x Croatia Zagreb (0-3) foi jogado em Zagreb e Croatia x Cibalia (2-2) em Vinkovci, com o mando trocado (RSSSF, kroa96: "[ZG]", "[VI]"); a matriz da Wikipédia põe os placares pelo estádio. Fica o mando do ogol e da RSSSF
- as rodadas 8 e 9 do play-off da liga A têm a mesma data (28/04/1996) no ogol e na RSSSF ("8. kolo, 28. 4. 96.", "9. kolo, 28. 4. 96."): uma das duas está errada, sem uma 3ª fonte para dizer qual; ficam as do ogol
- Marsonia x Istra (1995-10-22): fica 0-3 (W.O. (RSSSF, kroa96: "0-3 (awd)"))
- Marsonia x Suhopolje (1996-04-07): fica 0-3 (W.O. (RSSSF, kroa96: "0-3 awd"))
- Cibalia x Dinamo Zagreb (1995-08-18): fica 0-3 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 2-2
- placar diferente na matriz da Wikipédia — Cibalia x Dinamo Zagreb: ogol 0-3; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Dinamo Zagreb x Cibalia: ogol 2-2; Wikipédia 3-0

### 1996/97

- sem ocorrências

### 1997/98

- sem ocorrências

### 1998/99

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

### 2005/06

- Istra 1961 x Varaždin (2005-08-06): fica 0-2 pela matriz da Wikipédia; o ogol dá 0-1, que fecha pior com as tabelas

### 2006/07

- a tabela da RSSSF dá 13 pontos ao Kamen Ingrad (3 vitórias e 4 empates); a da Wikipédia dá 11, com a punição de 2 pontos ("docked 2 points"), que a RSSSF não traz: fica a da Wikipédia
- tabela da RSSSF x jogos — Kamen Ingrad tabela [33, 3, 4, 26, 27, 77, 13] jogos [33, 3, 4, 26, 27, 77, 11] (a tabela da Wikipédia fecha com os jogos)

### 2007/08

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Inter Zaprešić x Rijeka, ogol 2008-03-28, RSSSF 2008-03-27)

### 2008/09

- Hajduk Split x Zadar (2008-07-27): mando pela RSSSF e pela matriz da Wikipédia; o ogol dá Zadar x Hajduk Split
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Rijeka x Dinamo Zagreb, ogol 2008-10-26, RSSSF 2008-11-19)

### 2009/10

- Inter Zaprešić e NK Zagreb terminaram com 33 pontos; o Inter fica à frente pelo confronto direto (3-0 fora e 1-3 em casa, 4 a 3 no total), a regra da federação para o título, as vagas europeias e o rebaixamento; nas outras posições vale o saldo de gols. Por isso nenhum critério calculado sozinho reproduz a ordem toda
- Lokomotiva Zagreb x Varaždin (2009-08-08): fica 2-0 pela matriz da Wikipédia; o ogol dá 1-2, que fecha pior com as tabelas
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Varaždin x Lokomotiva Zagreb, ogol 2010-02-25, RSSSF 2010-08-08)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Inter Zaprešić', 'NK Zagreb'])

### 2010/11

- a tabela da RSSSF tem dois erros de digitação (Zadar 30 gols pró e Varaždin 37 contra, a Wikipédia e os jogos dão 31 e 38): fica a da Wikipédia, que fecha com os jogos
- tabela da RSSSF x jogos — Zadar tabela [30, 11, 5, 14, 30, 34, 38] jogos [30, 11, 5, 14, 31, 34, 38] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Varaždin tabela [30, 9, 9, 12, 32, 37, 36] jogos [30, 9, 9, 12, 32, 38, 36] (a tabela da Wikipédia fecha com os jogos)

### 2011/12

- o Varaždin não jogou duas partidas e foi excluído (rebaixado à liga do condado); as 8 partidas que faltavam ficaram 3-0 para os adversários (RSSSF, kroa2012: "(awarded)"). A tabela da RSSSF conta os 30 jogos (fecha com os jogos); a da Wikipédia dá ao Varaždin só os 24 jogados em campo e às outras os 3-0
- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Šibenik x Varaždin, ogol 2011-08-01, RSSSF 2011-07-31)
- tabela da Wikipédia x jogos — Varaždin tabela [24, 2, 3, 19, 16, 52, 8] jogos [30, 2, 3, 25, 16, 70, 8] (a tabela da RSSSF fecha com os jogos)
- rebaixados (Karlovac, Lučko, Varaždin, Šibenik) diferentes da marca da Wikipédia (Karlovac, Lučko, Šibenik)

### 2012/13

- 5 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: NK Zagreb x RNK Split, ogol 2012-09-22, RSSSF 2012-09-21)

### 2013/14

- Dinamo Zagreb x Hajduk Split (2014-05-17): fica 3-0, decidido fora de campo (RSSSF: "awarded 3-0, abandoned at 1-0 in 85'"); o ogol dá 1-0
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Slaven Belupo x Osijek, ogol 2014-04-16, RSSSF 2014-04-15)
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

- Cibalia x Istra 1961 (2017-11-07): fica 1-4 pela RSSSF e pela matriz da Wikipédia; o ogol dá 2-3
- Hajduk Split x Rudeš (2018-03-03): mando pela RSSSF e pela matriz da Wikipédia; o ogol dá Rudeš x Hajduk Split
- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Osijek x Slaven Belupo, ogol 2018-03-31, RSSSF 2018-03-30)

### 2018/19

- Dinamo Zagreb x Lokomotiva Zagreb (2018-08-25): mando pela RSSSF e pela matriz da Wikipédia; o ogol dá Lokomotiva Zagreb x Dinamo Zagreb
- Inter Zaprešić x Rudeš (2018-09-01): mando pela RSSSF e pela matriz da Wikipédia; o ogol dá Rudeš x Inter Zaprešić
- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Dinamo Zagreb x Lokomotiva Zagreb, ogol 2018-08-25, RSSSF 2018-11-11)

### 2019/20

- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Osijek x Varaždin (2012), ogol 2019-09-14, RSSSF 2019-09-15)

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
- **Datas conferidas:** em 17 temporadas há datas do ogol diferentes da RSSSF em dias (a RSSSF às vezes dá a data da rodada); ficam as do ogol (contadas temporada a temporada acima).
