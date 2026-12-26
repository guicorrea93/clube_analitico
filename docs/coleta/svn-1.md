# Campeonato Esloveno — coleta de dados

Gerado por `python coleta/svn-1/importar.py`. Pacote em `data/coleta/svn-1/pacote/`.

**Edições:** 35: a PrvaLiga da Eslovênia independente, de 1991/92 a 2025/26. Ficam de fora a liga da república da Eslovênia na Iugoslávia (1920 a 1991, regional, abaixo da 1ª divisão iugoslava), as barragens com a 2ª divisão e 2026/27.

**Total:** 6860 jogos (6527 com data, 3643 com a hora local), 18835 gols, 47 clubes. Sem a ESPN e sem o football-data (não têm a liga eslovena): sem autores dos gols nem cartões.

**Intervalo de datas (D-228 e D-245, 25 e 26/12/2026):** 328 jogos sob intervalo de datas nas rodadas da RSSSF (1997/98 a 2001/02: "Round 7 [Sep 18,19]", "Round 9 [Oct 2-4]"). O ogol põe os jogos de cada intervalo num dia só, o da rodada; pela D-245 (26/12/2026, no lugar da PE-58 de 25/12) fica o dia do ogol, com "data entre ... (a página dá só o intervalo; dia do ogol)" na observação: 328 jogos.

**Fontes:**
- ogol (zerozero, "liga-eslovena"): base dos jogos, com data, hora (no horário de Brasília; no pacote, a hora local da Eslovênia) e rodada; calendários em `data/cache/ogol-svn-1/`;
- Wikipédia (en): matriz de resultados (conferência jogo a jogo) e tabelas (ordem oficial, punições, notas);
- RSSSF: a página de cada temporada (tabless/slovYY.html; a tabela, conferida com a da Wikipédia), a lista de campeões (slovchamp.html) e a de artilheiros (slovtops.html).

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (fusão, desistência e dissolução viram "não caiu").

**Formatos:** pontos corridos em dois, três ou quatro turnos.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 31 tabelas, confronto direto em 8, número de vitórias em 0).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1991/92 | 21 | 420 | 1083 | 0 | 2 / 0 | Olimpija Ljubljana (1945) | — |
| 1992/93 | 18 | 306 | 791 | 0 | 1 / 0 | Olimpija Ljubljana (1945) | — |
| 1993/94 | 16 | 240 | 693 | 0 | 2 / 0 | Olimpija Ljubljana (1945) | — |
| 1994/95 | 16 | 240 | 742 | 0 | 1 / 1 | Olimpija Ljubljana (1945) | Kočevje -1 pontos |
| 1995/96 | 10 | 180 | 480 | 0 | 2 / 0 | ND Gorica | — |
| 1996/97 | 10 | 180 | 472 | 0 | 2 / 0 | Maribor | — |
| 1997/98 | 10 | 180 | 526 | 0 | 2 / 0 | Maribor | — |
| 1998/99 | 12 | 198 | 533 | 0 | 2 / 0 | Maribor | — |
| 1999/00 | 12 | 198 | 613 | 0 | 2 / 0 | Maribor | — |
| 2000/01 | 12 | 198 | 592 | 0 | 2 / 0 | Maribor | — |
| 2001/02 | 12 | 198 | 504 | 0 | 2 / 0 | Maribor | — |
| 2002/03 | 12 | 176 | 494 | 0 | 2 / 0 | Maribor | Ljubljana -3 pontos; Korotan Prevalje -7 pontos |
| 2003/04 | 12 | 192 | 562 | 0 | 4 / 2 | ND Gorica | — |
| 2004/05 | 12 | 192 | 470 | 0 | 6 / 0 | ND Gorica | — |
| 2005/06 | 10 | 180 | 490 | 0 | 2 / 0 | ND Gorica | — |
| 2006/07 | 10 | 180 | 529 | 0 | 1 / 1 | Domžale | — |
| 2007/08 | 10 | 180 | 523 | 0 | 2 / 0 | Domžale | — |
| 2008/09 | 10 | 180 | 468 | 0 | 2 / 0 | Maribor | — |
| 2009/10 | 10 | 180 | 512 | 0 | 2 / 0 | Koper | Olimpija Ljubljana -2 pontos |
| 2010/11 | 10 | 180 | 504 | 0 | 1 / 1 | Maribor | — |
| 2011/12 | 10 | 180 | 491 | 0 | 2 / 0 | Maribor | — |
| 2012/13 | 10 | 180 | 487 | 0 | 2 / 0 | Maribor | — |
| 2013/14 | 10 | 180 | 483 | 0 | 2 / 0 | Maribor | — |
| 2014/15 | 10 | 180 | 455 | 0 | 2 / 0 | Maribor | — |
| 2015/16 | 10 | 180 | 439 | 0 | 2 / 0 | Olimpija Ljubljana | — |
| 2016/17 | 10 | 180 | 463 | 0 | 2 / 0 | Maribor | — |
| 2017/18 | 10 | 180 | 500 | 0 | 2 / 0 | Olimpija Ljubljana | — |
| 2018/19 | 10 | 180 | 553 | 0 | 2 / 0 | Maribor | — |
| 2019/20 | 10 | 180 | 544 | 0 | 2 / 0 | Celje | — |
| 2020/21 | 10 | 180 | 422 | 0 | 2 / 0 | NŠ Mura | — |
| 2021/22 | 10 | 180 | 457 | 0 | 2 / 0 | Maribor | — |
| 2022/23 | 10 | 180 | 457 | 0 | 2 / 0 | Olimpija Ljubljana | — |
| 2023/24 | 10 | 180 | 505 | 0 | 2 / 0 | Celje | — |
| 2024/25 | 10 | 180 | 498 | 0 | 2 / 0 | Olimpija Ljubljana | — |
| 2025/26 | 10 | 162 | 500 | 0 | 1 / 0 | Celje | — |

## Conferência e ocorrências, temporada a temporada

### 1991/92

- Dekani x NK Primorje: o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- placar diferente na matriz da Wikipédia — Celje x Rudar Trbovlje: ogol 2-1; Wikipédia 2-0

### 1992/93

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida): Zivila Naklo, Potrosnik Beltinci, Elektroelement Zagorje
- Maribor x Zagorje (1992-10-11): fica 3-1 pela matriz da Wikipédia; o ogol dá 3-0, que fecha pior com as tabelas

### 1993/94

- o Svoboda Ljubljana (Optimizem Svoboda na RSSSF) não está em 1994/95, sem o motivo nas fontes (a tabela da Wikipédia marca só o Krka e o Slovan como rebaixados): fica como rebaixado
- Naklo x Koper (1994-05-29): fica 0-0 pela matriz da Wikipédia; o ogol dá 2-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Beltinci x Olimpija Ljubljana (1945): ogol 0-3; Wikipédia 0-4
- Svoboda Ljubljana não está na temporada seguinte, mas não caiu: saiu da liga fora da zona de queda (as fontes não dão o motivo); a zona eram os 2 últimos (Wikipédia: "relegated: Krka, Slovan"; RSSSF, slov94.html)

### 1994/95

- Maribor x NK Primorje (1995-03-19): fica 2-1 pela matriz da Wikipédia; o ogol dá 3-0, que fecha pior com as tabelas
- Izola x Rudar Velenje (1995-06-04): fica 1-3 pela matriz da Wikipédia; o ogol dá 0-3, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Slavija Vevče x Kočevje: ogol 3-1; Wikipédia 3-0
- tabela da Wikipédia x jogos — Slavija Vevče tabela [30, 8, 4, 18, 36, 58, 20] jogos [30, 8, 4, 18, 36, 59, 20] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Kočevje tabela [30, 4, 9, 17, 24, 91, 16] jogos [30, 4, 9, 17, 25, 91, 16] (a tabela da RSSSF fecha com os jogos)

### 1995/96

- sem ocorrências

### 1996/97

- placar diferente na matriz da Wikipédia — Maribor x Celje: ogol 3-1, 3-2; Wikipédia 3-0, 3-1

### 1997/98

- 20 jogos sob intervalo de datas na RSSSF ("Round 7 [Sep 18,19]", D-228): 20 ficam com o dia do ogol, com "data entre ... (a página dá só o intervalo; dia do ogol)" (D-245)

### 1998/99

- sem ocorrências

### 1999/00

- placar diferente na matriz da Wikipédia — Dravograd x Beltinci: ogol 2-0, 3-1; Wikipédia 2-0, 2-0
- 75 jogos sob intervalo de datas na RSSSF ("Round 7 [Sep 18,19]", D-228): 75 ficam com o dia do ogol, com "data entre ... (a página dá só o intervalo; dia do ogol)" (D-245)

### 2000/01

- NK Primorje x Dravograd: o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- 160 jogos sob intervalo de datas na RSSSF ("Round 7 [Sep 18,19]", D-228): 160 ficam com o dia do ogol, com "data entre ... (a página dá só o intervalo; dia do ogol)" (D-245)

### 2001/02

- placar diferente na matriz da Wikipédia — Triglav Kranj x Domžale: ogol 1-1; Wikipédia 1-1, 1-1
- 73 jogos sob intervalo de datas na RSSSF ("Round 7 [Sep 18,19]", D-228): 73 ficam com o dia do ogol, com "data entre ... (a página dá só o intervalo; dia do ogol)" (D-245)

### 2002/03

- 0 jogos do Korotan Prevalje depois da 11ª rodada anulados (n/p, sem placar; o de campo na observação): excluído em março de 2003 por não comparecer a dois jogos; só valem os jogos dele até a 11ª rodada (Wikipédia: "Only their matches from the 1st to the 11th round were taken into account")
- Korotan Prevalje não está na temporada seguinte, mas não caiu: excluído da liga em março de 2003 por não comparecer a dois jogos (Wikipédia: "were excluded from the league")

### 2003/04

- tabela da Wikipédia x jogos — Olimpija Ljubljana (1945) tabela [32, 16, 7, 9, 59, 39, 55] jogos [32, 16, 7, 9, 55, 39, 55] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Koper tabela [32, 13, 11, 8, 41, 32, 50] jogos [32, 13, 11, 8, 41, 31, 50] (a tabela da RSSSF fecha com os jogos)
- tabela da RSSSF x jogos — Ljubljana tabela [32, 12, 6, 14, 38, 53, 39] jogos [32, 12, 6, 14, 38, 53, 42] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Dravograd tabela [32, 7, 4, 21, 35, 73, 24] jogos [32, 7, 4, 21, 35, 73, 25] (a tabela da Wikipédia fecha com os jogos)
- Šmartno ob Paki não está na temporada seguinte, mas não caiu: rebaixado administrativamente à 2ª divisão por razões financeiras, fora da zona (Wikipédia, grupo de rebaixamento: "Šmartno were administratively relegated to the Second League due to financial reasons")
- rebaixados (Dravograd) diferentes da marca da Wikipédia (Dravograd, Šmartno ob Paki)
- artilheiro por dois clubes na temporada (Ljubljana, Primorje): fica o primeiro, Ljubljana

### 2004/05

- NK Mura x Domžale: data corrigida para 2005-03-19 (o ogol dá 22/03/2005 e 0-1 (a data e o placar do Drava Ptuj x Domžale da 18ª rodada); a RSSSF dá a 21ª rodada em 19/03/2005, Mura 2-0 Domžale, como a matriz da Wikipédia)
- ND Gorica x Domžale (grupo do título): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- ND Gorica x Celje (grupo do título): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- ND Gorica x NK Primorje (grupo do título): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- ND Gorica x Drava Ptuj (grupo do título): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- ND Gorica x Olimpija Ljubljana (1945) (grupo do título): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Domžale x ND Gorica (grupo do título): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Domžale x Celje (grupo do título): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Domžale x NK Primorje (grupo do título): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Domžale x Drava Ptuj (grupo do título): o ogol não tem o jogo; entra 3-3 pela matriz da Wikipédia, sem data
- Domžale x Olimpija Ljubljana (1945) (grupo do título): o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Celje x ND Gorica (grupo do título): o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Celje x Domžale (grupo do título): o ogol não tem o jogo; entra 3-1 pela matriz da Wikipédia, sem data
- Celje x NK Primorje (grupo do título): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Celje x Drava Ptuj (grupo do título): o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- Celje x Olimpija Ljubljana (1945) (grupo do título): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- NK Primorje x ND Gorica (grupo do título): o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- NK Primorje x Domžale (grupo do título): o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- NK Primorje x Celje (grupo do título): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- NK Primorje x Drava Ptuj (grupo do título): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- NK Primorje x Olimpija Ljubljana (1945) (grupo do título): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Drava Ptuj x ND Gorica (grupo do título): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Drava Ptuj x Domžale (grupo do título): o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Drava Ptuj x Celje (grupo do título): o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Drava Ptuj x NK Primorje (grupo do título): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Drava Ptuj x Olimpija Ljubljana (1945) (grupo do título): o ogol não tem o jogo; entra 4-1 pela matriz da Wikipédia, sem data
- Olimpija Ljubljana (1945) x ND Gorica (grupo do título): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Olimpija Ljubljana (1945) x Domžale (grupo do título): o ogol não tem o jogo; entra 1-3 pela matriz da Wikipédia, sem data
- Olimpija Ljubljana (1945) x Celje (grupo do título): o ogol não tem o jogo; entra 0-6 pela matriz da Wikipédia, sem data
- Olimpija Ljubljana (1945) x NK Primorje (grupo do título): o ogol não tem o jogo; entra 2-3 pela matriz da Wikipédia, sem data
- Olimpija Ljubljana (1945) x Drava Ptuj (grupo do título): o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- Maribor x NK Mura (grupo de rebaixamento): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Maribor x Ljubljana (grupo de rebaixamento): o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Maribor x Bela Krajina (grupo de rebaixamento): o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Maribor x Koper (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Maribor x Zagorje (grupo de rebaixamento): o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- NK Mura x Maribor (grupo de rebaixamento): o ogol não tem o jogo; entra 1-3 pela matriz da Wikipédia, sem data
- NK Mura x Ljubljana (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- NK Mura x Bela Krajina (grupo de rebaixamento): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- NK Mura x Koper (grupo de rebaixamento): o ogol não tem o jogo; entra 3-2 pela matriz da Wikipédia, sem data
- NK Mura x Zagorje (grupo de rebaixamento): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- Ljubljana x Maribor (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Ljubljana x NK Mura (grupo de rebaixamento): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Ljubljana x Bela Krajina (grupo de rebaixamento): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Ljubljana x Koper (grupo de rebaixamento): o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Ljubljana x Zagorje (grupo de rebaixamento): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- Bela Krajina x Maribor (grupo de rebaixamento): o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Bela Krajina x NK Mura (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Bela Krajina x Ljubljana (grupo de rebaixamento): o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Bela Krajina x Koper (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Bela Krajina x Zagorje (grupo de rebaixamento): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Koper x Maribor (grupo de rebaixamento): o ogol não tem o jogo; entra 3-1 pela matriz da Wikipédia, sem data
- Koper x NK Mura (grupo de rebaixamento): o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- Koper x Ljubljana (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Koper x Bela Krajina (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Koper x Zagorje (grupo de rebaixamento): o ogol não tem o jogo; entra 5-0 pela matriz da Wikipédia, sem data
- Zagorje x Maribor (grupo de rebaixamento): o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- Zagorje x NK Mura (grupo de rebaixamento): o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- Zagorje x Ljubljana (grupo de rebaixamento): o ogol não tem o jogo; entra 1-3 pela matriz da Wikipédia, sem data
- Zagorje x Bela Krajina (grupo de rebaixamento): o ogol não tem o jogo; entra 1-3 pela matriz da Wikipédia, sem data
- Zagorje x Koper (grupo de rebaixamento): o ogol não tem o jogo; entra 2-4 pela matriz da Wikipédia, sem data
- Olimpija Ljubljana (1945) não está na temporada seguinte, mas não caiu: dissolvido no meio da temporada por problemas financeiros e excluído da liga (Wikipédia: "were dissolved during the season due to the financial problems, and then were excluded from the league")
- NK Mura não está na temporada seguinte, mas não caiu: dissolvido no meio da temporada por problemas financeiros e excluído da liga (Wikipédia: "were dissolved during the season due to the financial problems, and then were excluded from the league")
- Ljubljana não está na temporada seguinte, mas não caiu: dissolvido no meio da temporada por problemas financeiros e excluído da liga (Wikipédia: "were dissolved during the season due to the financial problems, and then were excluded from the league")
- 77 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Celje x Drava Ptuj (2004-07-30, 20:00 no ogol); Koper x ND Gorica (2004-07-31, 20:00 no ogol); Ljubljana x Zagorje (2004-08-01, 20:00 no ogol); Maribor x NK Mura (2004-08-01, 20:00 no ogol); NK Primorje x Bela Krajina (2004-08-01, 20:00 no ogol); e mais 72

### 2005/06

- 15 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Celje x Maribor (2005-07-24, 20:00 no ogol); Domžale x Nafta Lendava (2005-07-24, 20:00 no ogol); Drava Ptuj x Rudar Velenje (2005-07-24, 20:00 no ogol); Koper x NK Primorje (2005-07-24, 20:00 no ogol); ND Gorica x Bela Krajina (2005-07-24, 20:00 no ogol); e mais 10

### 2006/07

- tabela da RSSSF x jogos — Domžale tabela [36, 21, 12, 3, 64, 29, 76] jogos [36, 21, 12, 3, 64, 29, 75] (a tabela da Wikipédia fecha com os jogos)

### 2007/08

- jogo do ogol fora do pacote: FC Koper 1-2 NK Drava de 18/05/2008 (34ª rodada): o ogol dá o mesmo jogo duas vezes, uma com o mando invertido; fica o Drava Ptuj 2-1 Koper (a matriz da Wikipédia dá os dois jogos do Koper em casa contra o Drava, 2-1 e 2-3, e os dois são outros)
- Celje x Nafta Lendava (2008-03-02): fica 2-0 pela matriz da Wikipédia; o ogol dá 1-0, que fecha pior com as tabelas
- Nafta Lendava x ND Gorica: o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data

### 2008/09

- Domžale x IB 1975 Ljubljana (2009-03-14): fica 2-0 pela matriz da Wikipédia; o ogol dá 1-0, que fecha pior com as tabelas

### 2009/10

- Koper x Nafta Lendava (2010-03-21): fica 2-0 pela matriz da Wikipédia; o ogol dá 1-0, que fecha pior com as tabelas

### 2010/11

- tabela da Wikipédia x jogos — Rudar Velenje tabela [36, 12, 10, 14, 55, 47, 46] jogos [36, 12, 10, 14, 58, 50, 46] (a tabela da RSSSF fecha com os jogos)

### 2011/12

- Rudar Velenje x Koper (2011-10-29): fica 0-1 pela matriz da Wikipédia; o ogol dá 0-0, que fecha pior com as tabelas

### 2012/13

- Triglav Kranj x ND Gorica (2012-08-26): fica 2-1 pela matriz da Wikipédia; o ogol dá 3-0, que fecha pior com as tabelas

### 2013/14

- sem ocorrências

### 2014/15

- 2 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: ND Gorica x Aluminij (2015-06-03)

### 2015/16

- placar diferente na matriz da Wikipédia — Zavrč x Olimpija Ljubljana: ogol 0-0, 1-2; Wikipédia 1-1, 1-2

### 2016/17

- Koper não está na temporada seguinte, mas não caiu: licença negada para 2017/18, 6º colocado (RSSSF, slov2017.html: "Denied License")
- rebaixados (Radomlje) diferentes da marca da Wikipédia (Koper, Radomlje)

### 2017/18

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Olimpija Ljubljana', 'Maribor'])

### 2018/19

- 2 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: Tabor Sežana x ND Gorica (2019-05-29)

### 2019/20

- 2 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: ND Gorica x Triglav Kranj (2020-07-26)

### 2020/21

- Maribor x Aluminij (2020-08-23): DA no ogol; fica 3-0 pela matriz da Wikipédia
- 1 jogo com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Maribor x Aluminij (2020-08-23, 20:00 no ogol)

### 2021/22

- sem ocorrências

### 2022/23

- sem ocorrências

### 2023/24

- NŠ Mura x Maribor (2024-02-18): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Rogaška não está na temporada seguinte, mas não caiu: licença negada para 2024/25, 8º colocado (RSSSF, slov2024.html: "Denied License")
- rebaixados (Aluminij) diferentes da marca da Wikipédia (Aluminij, Rogaška)

### 2024/25

- sem ocorrências

### 2025/26

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)
- Maribor x Olimpija Ljubljana (2026-05-09): DA no ogol; fica 0-3 pela matriz da Wikipédia
- ND Primorje x Domžale (2026-01-30, rodada 19): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Radomlje x Domžale (2026-02-07, rodada 21): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Domžale x Olimpija Ljubljana (2026-02-15, rodada 22): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- NŠ Mura x Domžale (2026-02-21, rodada 23): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Domžale x Aluminij (2026-02-28, rodada 24): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Celje x Domžale (2026-03-07, rodada 25): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Bravo x Domžale (2026-03-14, rodada 26): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Domžale x Koper (2026-03-21, rodada 27): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Domžale x ND Primorje (2026-04-04, rodada 28): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Maribor x Domžale (2026-04-11, rodada 29): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Domžale x Radomlje (2026-04-15, rodada 30): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Olimpija Ljubljana x Domžale (2026-04-18, rodada 31): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Domžale x NŠ Mura (2026-04-25, rodada 32): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Aluminij x Domžale (2026-05-02, rodada 33): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Domžale x Celje (2026-05-09, rodada 34): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Domžale x Bravo (2026-05-16, rodada 35): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Koper x Domžale (2026-05-23, rodada 36): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Domžale não está na temporada seguinte, mas não caiu: desistiu depois de 18 rodadas por insolvência e foi dissolvido (Wikipédia: "withdrew from the league after 18 rounds due to financial insolvency")

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_svn.py` (identidade 1, Guilherme, 22/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 22/12/2026. O Olimpija antigo (dissolvido em 2005) e o novo (o antigo Bežigrad) separados, como na RSSSF; o Maribor e o Branik dos anos 1990 e 2000, um clube só.
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`; os nomes da época, nas entradas `epoca:`.

## O que não deu para coletar

- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga eslovena.
