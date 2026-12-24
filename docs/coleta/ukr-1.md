# Campeonato Ucraniano — coleta de dados

Gerado por `python coleta/ukr-1/importar.py`. Pacote em `data/coleta/ukr-1/pacote/`.

**Edições:** 35: a liga da Ucrânia independente, a Vyshcha Liha de 1992 a 2007/08 e a Premier League desde 2008/09 (34 campeões; 2021/22 interrompida na 18ª rodada pela invasão russa, sem campeão). Ficam de fora os campeonatos da república soviética da Ucrânia (1921 a 1991, abaixo da liga soviética), as barragens com a 2ª divisão, os play-offs pela vaga europeia e 2026/27.

**Total:** 7944 jogos (7930 com data, 4664 com a hora local), 19503 gols, 50 clubes. Sem a ESPN e sem o football-data (não têm a liga ucraniana): sem autores dos gols nem cartões.

**Fontes:**
- ogol (zerozero): base dos jogos, com data, hora (no horário de Brasília; no pacote, a hora local da Ucrânia) e rodada; calendários em `data/cache/ogol-ukr-1/` (a primavera de 1992 é a edição "1991/92" do ogol);
- Wikipédia (en): matriz de resultados (conferência jogo a jogo e os jogos que o ogol não tem), tabelas (ordem oficial, punições, notas) e a lista de campeões ("List of Ukrainian football champions", com os artilheiros);
- RSSSF: a página de cada temporada (tableso/oekrYY.html; a tabela, conferida com a da Wikipédia), a final e a disputa do 3º lugar de 1992 e a lista de campeões (oekrchamp.html).

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Pontos 2-1-0 até 1993/94 e 3-1-0 desde 1994/95. Placar do ogol diferente da matriz da Wikipédia: fica o que fecha com as tabelas. Jogo decidido fora de campo ("ANU", "DA" ou "WO" no ogol, sem placar): o placar da matriz, com a marca "awd"; W.O. que as tabelas contam sem os gols (até 2004/05, em 2015/16 e em 2019/20): o 3-0, sem os gols. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (fusão, desistência, exclusão e a guerra viram "não caiu").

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
| 2005/06 | 16 | 240 | 551 | 0 | 2 / 0 | Shakhtar Donetsk | — |
| 2006/07 | 16 | 240 | 518 | 0 | 2 / 0 | Dynamo Kyiv | — |
| 2007/08 | 16 | 240 | 564 | 0 | 2 / 0 | Shakhtar Donetsk | — |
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

- sem ocorrências

### 1992/93

- o rebaixamento foi cancelado depois da temporada (Wikipédia: "Relegation was canceled after the season was over"); a marca "R" de Veres Rivne e Zorya Luhansk na tabela está riscada, e os dois jogaram 1993/94
- Tavriya Simferopol x Kremin Kremenchuk (1993-03-14): fica 0-3, decidido fora de campo (nota da matriz da Wikipédia); o ogol dá 0-0
- Tavriya Simferopol x Kremin Kremenchuk (1993-03-14): W.O., fica 0-3 sem os gols nas tabelas
- rebaixados (—) diferentes da marca da Wikipédia (Veres Rivne, Zorya Luhansk)

### 1993/94

- Tavriya Simferopol x Volyn Lutsk (1994-06-11): fica 0-3 pela matriz da Wikipédia; o ogol dá 2-1, que fecha pior com as tabelas
- Tavriya Simferopol x Volyn Lutsk (1994-06-11): W.O., fica 0-3 sem os gols nas tabelas; o ogol dá 0-3
- tabela da RSSSF x jogos — Zorya Luhansk tabela [34, 10, 5, 18, 24, 46, 26] jogos [34, 10, 6, 18, 24, 46, 26] (a tabela da Wikipédia fecha com os jogos)

### 1994/95

- sem ocorrências

### 1995/96

- Tavriya Simferopol x Volyn Lutsk (1996-03-18): W.O., fica 3-0 sem os gols nas tabelas; o ogol dá 0-0
- Zorya Luhansk x Nyva Ternopil (1996-06-09): W.O., fica 3-0 sem os gols nas tabelas; o ogol dá 0-0

### 1996/97

- Torpedo Zaporizhzhia x Arsenal Kyiv (1996-11-17): W.O., fica 3-0 sem os gols nas tabelas; o ogol dá 0-0

### 1997/98

- Metalurh Donetsk x Shakhtar Donetsk (1997-10-12): fica Shakhtar Donetsk 2-0 Metalurh Donetsk (mando da matriz da Wikipédia); o ogol dá Metalurh Donetsk 0-2 Shakhtar Donetsk
- Shakhtar Donetsk x Metalurh Donetsk (1998-03-17): fica Metalurh Donetsk 1-2 Shakhtar Donetsk (mando da matriz da Wikipédia); o ogol dá Shakhtar Donetsk 2-1 Metalurh Donetsk
- Mariupol x Nyva Ternopil (1998-06-08): W.O., fica 3-0 sem os gols nas tabelas; o ogol dá 0-0

### 1998/99

- Shakhtar Donetsk x Dynamo Kyiv (1998-07-26): fica Dynamo Kyiv 2-1 Shakhtar Donetsk (mando da matriz da Wikipédia); o ogol dá Shakhtar Donetsk 1-2 Dynamo Kyiv
- Dynamo Kyiv x Shakhtar Donetsk (1999-05-22): fica Shakhtar Donetsk 0-0 Dynamo Kyiv (mando da matriz da Wikipédia); o ogol dá Dynamo Kyiv 0-0 Shakhtar Donetsk

### 1999/00

- empate nos pontos do confronto direto, desfeito pelos gols marcados fora de casa nele (nota da Wikipédia); o cálculo não tem esse critério (Metalist Kharkiv à frente do Metalurh Zaporizhzhia)
- Chornomorets Odesa x Dnipro (2000-04-22): fica 0-3, decidido fora de campo (nota da matriz da Wikipédia); o ogol dá 0-0
- Chornomorets Odesa x Dnipro (2000-04-22): W.O., fica 0-3 sem os gols nas tabelas
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Metalist Kharkiv', 'Metalurh Zaporizhzhia'])

### 2000/01

- Kryvbas Kryvyi Rih x Vorskla Poltava (2001-06-10): W.O., fica 0-3 sem os gols nas tabelas; o ogol dá 0-0
- Metalurh Zaporizhzhia x Mariupol (2001-06-19): W.O., fica 0-3 sem os gols nas tabelas; o ogol dá 0-0

### 2001/02

- empate nos pontos do confronto direto, desfeito pelos gols marcados fora de casa nele (nota da Wikipédia); o cálculo não tem esse critério (Metalurh Zaporizhzhia e Metalist Kharkiv)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Metalurh Zaporizhzhia', 'Metalist Kharkiv'])

### 2002/03

- a tabela da Wikipédia marca só o Metalist Kharkiv como rebaixado; o quadro do artigo dá os dois, Metalist Kharkiv e Oleksandriya, e o Oleksandriya não está em 2003/04
- rebaixados (Metalist Kharkiv, Oleksandriya) diferentes da marca da Wikipédia (Metalist Kharkiv)

### 2003/04

- sem ocorrências

### 2004/05

- Tavriya Simferopol x Hoverla Uzhhorod (2004-11-28): WO no ogol; fica 3-0 pela matriz da Wikipédia
- Obolon Kyiv x Metalurh Donetsk (2005-06-16): fica 1-1 pela matriz da Wikipédia; o ogol dá 0-1, que fecha pior com as tabelas
- Arsenal Kyiv x Vorskla Poltava (2005-06-16): fica 2-0 pela matriz da Wikipédia; o ogol dá 1-0, que fecha pior com as tabelas
- Borysfen Boryspil x Vorskla Poltava (2005-03-06): W.O., fica 0-3 sem os gols nas tabelas; o ogol dá 0-0
- 48 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Hoverla Uzhhorod x Dynamo Kyiv (2004-07-20, 20:00 no ogol); Kryvbas Kryvyi Rih x Dnipro (2004-07-20, 20:00 no ogol); Metalist Kharkiv x Metalurh Donetsk (2004-07-20, 20:00 no ogol); Obolon Kyiv x Vorskla Poltava (2004-07-20, 20:00 no ogol); Shakhtar Donetsk x Chornomorets Odesa (2004-07-20, 20:00 no ogol); e mais 43

### 2005/06

- 23 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Arsenal Kyiv x Dynamo Kyiv (2005-07-17, 20:00 no ogol); Hoverla Uzhhorod x Metalurh Donetsk (2005-07-17, 20:00 no ogol); Mariupol x Vorskla Poltava (2005-07-17, 20:00 no ogol); Metalist Kharkiv x Kryvbas Kryvyi Rih (2005-07-17, 20:00 no ogol); Metalurh Zaporizhzhia x Volyn Lutsk (2005-07-17, 20:00 no ogol); e mais 18

### 2006/07

- Karpaty Lviv x Metalist Kharkiv (2007-03-18): ANU no ogol; fica 0-3 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Karpaty Lviv x Dynamo Kyiv: ogol 1-1; Wikipédia 1-0

### 2007/08

- Zorya Luhansk x Vorskla Poltava (2007-11-10): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Hoverla Uzhhorod x Dynamo Kyiv: ogol 1-4; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Hoverla Uzhhorod x FC Kharkiv: ogol 0-3; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Naftovyk Okhtyrka x Hoverla Uzhhorod: ogol 3-2; Wikipédia 3-0

### 2008/09

- placar diferente na matriz da Wikipédia — Karpaty Lviv x Arsenal Kyiv: ogol 3-2; Wikipédia 3-1
- tabela da RSSSF x jogos — FC Kharkiv tabela [30, 2, 9, 19, 19, 50, 15] jogos [30, 2, 9, 19, 19, 50, 12] (a tabela da Wikipédia fecha com os jogos)

### 2009/10

- sem ocorrências

### 2010/11

- placar diferente na matriz da Wikipédia — Arsenal Kyiv x Tavriya Simferopol: ogol 1-2; Wikipédia 3-1

### 2011/12

- sem ocorrências

### 2012/13

- Volyn Lutsk x Kryvbas Kryvyi Rih (2013-05-26): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Zorya Luhansk x Dnipro (2012-10-20): fica 3-0 pela matriz da Wikipédia; o ogol dá 3-2, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Shakhtar Donetsk x Volyn Lutsk: ogol 4-1; Wikipédia 4-0

### 2013/14

- 14 jogos do Arsenal Kyiv anulados (n/p, sem placar; o de campo na observação; o ogol não os tem): o Arsenal Kyiv pediu falência e desistiu em 29/10/2013, na 14ª rodada; os resultados dele foram anulados e ele saiu da tabela (Wikipédia: "Club officially expelled from the league"; RSSSF: "record at withdrawal")

### 2014/15

- Volyn Lutsk x Metalist Kharkiv (2014-12-24): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Chornomorets Odesa x Metalist Kharkiv (2015-05-31, rodada 26): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Metalurh Donetsk não está na temporada seguinte, mas não caiu: fundiu-se com o Stal Dniprodzerzhynsk, que ficou com a vaga dele na Premier League de 2015/16 (Wikipédia, 14/06/2015)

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
- Metalurh Zaporizhzhia não está na temporada seguinte, mas não caiu: desistiu no meio da temporada (falência); os jogos que faltavam viraram W.O. (Wikipédia)

### 2016/17

- Dnipro x Volyn Lutsk (2017-05-31): ANU no ogol; fica 0-3 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Dnipro x Karpaty Lviv: ogol 0-0, 2-3; Wikipédia 1-1, 2-3
- tabela da RSSSF x jogos — Dnipro tabela [22, 4, 10, 8, 21, 30, 7] jogos [22, 4, 10, 8, 21, 30, 10] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Dnipro tabela [31, 8, 13, 10, 31, 37, 13] jogos [32, 8, 13, 11, 31, 40, 13] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Volyn Lutsk tabela [31, 3, 4, 24, 14, 51, 7] jogos [32, 4, 4, 24, 17, 51, 10] (a tabela da Wikipédia fecha com os jogos)
- 1 jogo com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Volyn Lutsk x Vorskla Poltava (2017-05-05, 20:00 no ogol)

### 2017/18

- Mariupol x Dynamo Kyiv (2017-08-27): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Veres Rivne não está na temporada seguinte, mas não caiu: fundiu-se com o FC Lviv, que ficou com a vaga dele em 2018/19 (Wikipédia: "a team swap after merging with NK Veres Rivne")

### 2018/19

- sem ocorrências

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
- 4 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Mariupol x Dnipro-1 (2020-06-27, 21:00 no ogol); Vorskla Poltava x Olimpik Donetsk (2020-06-27, 21:00 no ogol); Dnipro-1 x Karpaty Lviv (2020-07-15, 20:00 no ogol); Olimpik Donetsk x Karpaty Lviv (2020-07-19, 20:00 no ogol)

### 2020/21

- Inhulets Petrove x Shakhtar Donetsk (2020-12-13): DA no ogol; fica 0-3 pela matriz da Wikipédia

### 2021/22

- temporada interrompida depois da 18ª rodada pela invasão russa (24/02/2022): sem campeão e sem rebaixamento (RSSSF: "abandoned due to Russian invasion"); a classificação é a do momento da interrupção
- Inhulets Petrove x Rukh Lviv (2021-12-16, rodada 11): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Desna Chernihiv não está na temporada seguinte, mas não caiu: não pôde disputar 2022/23, com o estádio destruído e a cidade na guerra (Wikipédia: "cannot compete next season due to destroyed infrastructure"); a temporada foi interrompida, sem rebaixamento
- Mariupol não está na temporada seguinte, mas não caiu: não pôde disputar 2022/23, com o estádio destruído e a cidade na guerra (Wikipédia: "cannot compete next season due to destroyed infrastructure"); a temporada foi interrompida, sem rebaixamento

### 2022/23

- Mynai x Zorya Luhansk (2023-06-04): fica 3-0, decidido fora de campo (nota da matriz da Wikipédia); o ogol dá 0-3
- placar diferente na matriz da Wikipédia — Vorskla Poltava x Dnipro-1: ogol 1-1; Wikipédia 0-0

### 2023/24

- Oleksandriya x Shakhtar Donetsk (2024-02-26): DA no ogol; fica 0-3 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Vorskla Poltava x Mynai: ogol 2-3; Wikipédia 2-2
- Dnipro-1 não está na temporada seguinte, mas não caiu: faliu e desistiu de todas as competições de 2024/25, depois de terminar em 4º (Wikipédia: "withdrew from all tournaments of the 2024–25 season due to financial hardship")

### 2024/25

- Chornomorets Odesa x Inhulets Petrove: o ogol dá 2025-09-14 (fora da temporada); fica 2024-09-14, o mesmo dia e mês no ano da temporada (perto dos outros jogos da rodada 6)
- placar diferente na matriz da Wikipédia — Obolon Kyiv x LNZ Cherkasy: ogol 0-0; Wikipédia 1-0

### 2025/26

- Oleksandriya x Obolon Kyiv (2026-02-23): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Rukh Lviv não está na temporada seguinte, mas não caiu: desistiu da Premier League depois da temporada (Wikipédia: "Rukh Lviv (withdrew)"; a barragem de rebaixamento ficou com o Oleksandriya no lugar dele)

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_ukr.py` (identidade 1, Guilherme, 16/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 16/12/2026. Metalist Kharkiv (o de 1925 e o refundado em 2019, um artigo só) separado do Metalist 1925 Kharkiv (que hoje se chama FC Kharkiv); o FC Kharkiv de 2005/06 a 2008/09 é outro clube; os dois Kryvbas (1959-2013 e 2020) juntos, porque os links das temporadas hoje caem no mesmo artigo; Dnipro separado do Dnipro-1; Arsenal Kyiv com o CSKA Kyiv; Mariupol com o Metalurh e o Illichivets.
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`; a RSSSF usa transliterações russas e alemãs nos primeiros anos e eslovacas nos últimos).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`; os nomes da época, nas entradas `epoca:`.

## O que não deu para coletar

- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga ucraniana.
- **Datas dos jogos que o ogol não tem** (os anulados do Arsenal Kyiv em 2013/14 e os W.O. que entram pela matriz): a Wikipédia só tem a matriz.
