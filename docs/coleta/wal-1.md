# Campeonato Galês — coleta de dados

Gerado por `python coleta/wal-1/importar.py`. Pacote em `data/coleta/wal-1/pacote/`.

**Edições:** 34, de 1992/93 a 2025/26: os títulos "League of Wales" da lista da RSSSF (walchamp.html). Ficam de fora os play-offs de vaga europeia (desde 2010/11), as barragens e promoções com a 2ª divisão, as ligas regionais de antes de 1992 e 2026/27.

**Total:** 8963 jogos (7329 com data, 6923 com rodada), 28192 gols (11603 com autor: 3248 da RSSSF e 8355 da ESPN), 44 clubes. Sem cartões.

**Hora:** a hora local do País de Gales (PE-T1), em 5443 jogos, pela ordem única das fontes (PE-57, decisão do Guilherme de 25/12/2026): duas que concordam valem contra uma; sem isso, a da ESPN (desde 2010/11; UTC, no dia do jogo, com o mesmo par e o mesmo placar; 101 jogos com ela no lugar da do ogol e 235 sem a do ogol), depois a do ogol, que vem no horário de Brasília, passada para o fuso da liga (`coleta/comum-europa/fuso.py`). 935 jogos do ogol sem hora (o ogol mostra a meia-noite do dia seguinte na Europa Central, de 19:00 a 21:00 em Brasília; quase todos de 1999/2000 a 2001/02) ficam sem hora. Nenhum jogo muda de dia com a conversão.

**Fontes:**
- Wikipédia (en): a matriz de resultados de cada temporada (desde 2010/11, a da fase regular e as dos dois grupos do split; em 2019/20 só a da fase regular), base dos jogos; a tabela da temporada (ordem oficial, ajustes, notas; desde 2010/11 com os pontos acumulados, os 6 primeiros no grupo do título);
- ogol (zerozero: "liga-pais-de-gales/248"): data, hora, rodada e o código dos jogos de 1993/94 e desde 1999/00 (as edições de 1994/95 a 1998/99 vêm vazias e a de 1992/93 sem datas), casados pelo par e pelo placar em cada fase; calendários em `data/cache/ogol-wal-1/`; a 2026/27, para saber quem caiu em 2025/26;
- RSSSF (tablesw): as tabelas de cada temporada (desde 2010/11 a da fase regular e as do split, acumuladas); as rodadas de 1998/99 a 2024/25 (em 2010/11 só as 12 primeiras; a data, a rodada, os autores dos gols, sobretudo de 1999/2000 a 2004/05, e o 3º placar); os jogos por data de 1995/96 (com o público); a matriz de 1997/98; a lista de campeões (walchamp.html);
- ESPN ("wal.1"): os autores dos gols de 2010/11 a 2024/25 (a ESPN não tem 2025/26), nos jogos que ela tem (2540 casados pelo dia, pelo par e pelo placar; 196 sem os gols fechando com o placar ficam sem autores).

**Regras:** cada tabela publicada (Wikipédia e RSSSF) é comparada com a tabela calculada dos jogos, fase a fase (as do split com os jogos da fase regular). Placar da matriz diferente do ogol ou da RSSSF: fica o que fecha melhor com as tabelas da fase; no empate, o das duas outras fontes quando concordam. O mando da matriz só muda quando o ogol e a RSSSF concordam com a outra casa. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18). 3 pontos por vitória em todas as temporadas.

**Formatos:** pontos corridos em turno e returno até 2009/10 (17 a 21 clubes); desde 2010/11, 12 clubes, 22 rodadas e o split (6 + 6, mais 10 rodadas, com os pontos acumulados). 2019/20 interrompida (média de pontos por jogo).

**Desempate:** pontos, saldo de gols, gols marcados (a ordem oficial reproduzida em 34 das 34 temporadas; em 2019/20 a média de pontos por jogo).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1992/93 | 20 | 380 | 1232 | 0 | 1 / 1 | Cwmbrân Town | Mold Alexandra -3 pontos |
| 1993/94 | 20 | 380 | 1225 | 0 | 1 / 1 | Bangor City | — |
| 1994/95 | 20 | 380 | 1269 | 0 | 1 / 1 | Bangor City | — |
| 1995/96 | 21 | 420 | 1351 | 0 | 1 / 1 | Barry Town United | — |
| 1996/97 | 21 | 420 | 1396 | 0 | 2 / 0 | Barry Town United | — |
| 1997/98 | 20 | 380 | 1334 | 0 | 2 / 0 | Barry Town United | — |
| 1998/99 | 17 | 272 | 836 | 0 | 0 / 2 | Barry Town United | — |
| 1999/00 | 18 | 306 | 947 | 115 | 0 / 2 | The New Saints | Conwy Borough -3 pontos; Inter Cardiff -1 ponto |
| 2000/01 | 18 | 306 | 1030 | 0 | 2 / 0 | Barry Town United | — |
| 2001/02 | 18 | 306 | 964 | 939 | 1 / 1 | Barry Town United | — |
| 2002/03 | 18 | 306 | 885 | 0 | 2 / 0 | Barry Town United | — |
| 2003/04 | 17 | 272 | 854 | 843 | 2 / 0 | Rhyl | — |
| 2004/05 | 18 | 306 | 892 | 871 | 1 / 1 | The New Saints | Afan Lido -3 pontos |
| 2005/06 | 18 | 306 | 911 | 83 | 2 / 0 | The New Saints | Cardiff Grange Harlequins -1 ponto; Cwmbrân Town -13 pontos; Newtown -5 pontos |
| 2006/07 | 17 | 272 | 835 | 0 | 2 / 0 | The New Saints | Porthmadog -3 pontos |
| 2007/08 | 18 | 306 | 982 | 268 | 2 / 0 | Llanelli Town | — |
| 2008/09 | 18 | 306 | 998 | 29 | 2 / 0 | Rhyl | Caernarfon Town -3 pontos |
| 2009/10 | 18 | 306 | 857 | 75 | 2 / 0 | The New Saints | — |
| 2010/11 | 12 | 192 | 613 | 604 | 5 / 0 | Bangor City | — |
| 2011/12 | 12 | 192 | 608 | 559 | 3 / 2 | The New Saints | Aberystwyth Town -1 ponto; Newtown -3 pontos |
| 2012/13 | 12 | 192 | 668 | 455 | 4 / 1 | The New Saints | Connah's Quay Nomads -1 ponto |
| 2013/14 | 12 | 192 | 620 | 612 | 5 / 0 | The New Saints | Aberystwyth Town -3 pontos; Airbus UK Broughton -1 ponto |
| 2014/15 | 12 | 192 | 656 | 606 | 5 / 0 | The New Saints | — |
| 2015/16 | 12 | 192 | 562 | 505 | 5 / 0 | The New Saints | — |
| 2016/17 | 12 | 192 | 587 | 550 | 5 / 0 | The New Saints | — |
| 2017/18 | 12 | 192 | 538 | 530 | 5 / 0 | The New Saints | — |
| 2018/19 | 12 | 192 | 635 | 635 | 5 / 0 | The New Saints | Carmarthen Town -3 pontos |
| 2019/20 | 12 | 153 | 453 | 453 | 5 / 0 | Connah's Quay Nomads | — |
| 2020/21 | 12 | 192 | 600 | 595 | 5 / 0 | Connah's Quay Nomads | — |
| 2021/22 | 12 | 192 | 564 | 557 | 5 / 0 | The New Saints | Connah's Quay Nomads -18 pontos |
| 2022/23 | 12 | 192 | 590 | 579 | 5 / 0 | The New Saints | Airbus UK Broughton -6 pontos; Penybont -6 pontos |
| 2023/24 | 12 | 192 | 566 | 566 | 5 / 0 | The New Saints | Cardiff Met -3 pontos; Penybont -6 pontos; Pontypridd United -9 pontos |
| 2024/25 | 12 | 192 | 578 | 574 | 6 / 0 | The New Saints | — |
| 2025/26 | 12 | 192 | 556 | 0 | 6 / 0 | The New Saints | — |

## Conferência e ocorrências, temporada a temporada

### 1992/93

- Inter Cardiff: a Wikipédia liga o Inter Cardiff ao artigo do UWIC Inter Cardiff (hoje Cardiff Met F.C.), o clube da fusão de 2000 com o time da UWIC; o Inter Cardiff de 1990 a 2000 tem artigo próprio (Inter Cardiff F.C.: "Founded as Inter Cardiff in 1990 ... In 2000, Inter Cardiff merged with ... UWIC"), que as outras temporadas da década ligam
- tabela da RSSSF x jogos — Aberystwyth Town tabela [38, 25, 3, 10, 85, 49, 78] jogos [38, 25, 3, 10, 85, 48, 78] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Haverfordwest County tabela [38, 16, 5, 17, 66, 66, 53] jogos [38, 16, 5, 17, 66, 65, 53] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Caersws tabela [38, 14, 10, 14, 64, 60, 52] jogos [38, 14, 10, 14, 63, 60, 52] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Llanelli Town tabela [38, 11, 8, 19, 49, 64, 41] jogos [38, 11, 8, 19, 48, 64, 41] (a tabela da Wikipédia fecha com os jogos)

### 1993/94

- ogol: 380 de 380 jogos com par nele
- tabela da RSSSF x jogos — Inter Cardiff tabela [38, 26, 3, 9, 97, 44, 81] jogos [38, 26, 3, 9, 95, 44, 81] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Ton Pentre tabela [38, 21, 8, 9, 62, 37, 71] jogos [38, 21, 8, 9, 62, 40, 71] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Holywell Town tabela [38, 18, 10, 10, 74, 57, 64] jogos [38, 18, 10, 10, 75, 57, 64] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Connah's Quay Nomads tabela [38, 16, 11, 11, 59, 47, 59] jogos [38, 15, 12, 11, 57, 47, 57] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Aberystwyth Town tabela [38, 15, 10, 13, 57, 56, 55] jogos [38, 15, 10, 13, 57, 55, 55] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Conwy Borough tabela [38, 13, 6, 19, 55, 70, 45] jogos [38, 13, 6, 19, 58, 70, 45] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Afan Lido tabela [38, 8, 15, 15, 52, 66, 39] jogos [38, 8, 16, 14, 52, 64, 40] (a tabela da Wikipédia fecha com os jogos)
- Haverfordwest County não está na temporada seguinte, mas não caiu: 16º, saiu para a Welsh Division One por conta própria (Wikipédia, 1993–94 League of Wales: "Resigned for Welsh Division One", a marca do 16º; a RSSSF, wal94.html, não dá a zona): desistência, não queda em campo (D-18)

### 1994/95

- tabela da RSSSF x jogos — Newtown tabela [38, 20, 8, 8, 78, 47, 68] jogos [38, 20, 8, 10, 78, 47, 68] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Aberystwyth Town tabela [38, 9, 12, 16, 57, 75, 39] jogos [38, 9, 12, 17, 57, 75, 39] (a tabela da Wikipédia fecha com os jogos)

### 1995/96

- RSSSF: 417 de 420 jogos com par nela
- placar diferente — Briton Ferry Athletic x Caernarfon Town (1995-08-26): matriz da Wikipédia 3-1, RSSSF 4-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Connah's Quay Nomads x Ton Pentre (1996-03-30): matriz da Wikipédia 1-1, RSSSF 2-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Holywell Town x Connah's Quay Nomads (1996-01-19): matriz da Wikipédia 1-3, RSSSF 1-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Llanelli Town x Caersws (1996-01-20): matriz da Wikipédia 1-1, RSSSF 3-1 (fica a matriz, que fecha igual com as tabelas)
- placar diferente — Llanelli Town x Porthmadog (1995-08-19): matriz da Wikipédia 1-4, RSSSF 0-4 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — The New Saints x Rhyl (1996-05-04): matriz da Wikipédia 5-1, RSSSF 1-5 (fica a matriz, que fecha melhor com as tabelas)
- 3 jogos sem data (sem par datado no ogol ou na RSSSF; ex.: Bangor City x Holywell Town 2-1)
- tabela da RSSSF x jogos — Caersws tabela [40, 15, 9, 16, 81, 97, 54] jogos [40, 15, 10, 15, 81, 95, 55] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Ton Pentre tabela [40, 8, 16, 18, 46, 65, 40] jogos [40, 8, 16, 16, 46, 65, 40] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Llanelli Town tabela [40, 8, 9, 23, 50, 88, 33] jogos [40, 7, 10, 23, 48, 88, 31] (a tabela da Wikipédia fecha com os jogos)

### 1996/97

- Ton Pentre não está na temporada seguinte, mas não caiu: 18º, fora da zona de rebaixamento, decidiu jogar a 2ª divisão (RSSSF, wal97.html: "Ton Pentre have decided to play in Division 2 South from next season"): desistência, não queda em campo (D-18)

### 1997/98

- Inter CableTel: a Wikipédia liga o Inter Cardiff ao artigo do UWIC Inter Cardiff (hoje Cardiff Met F.C.), o clube da fusão de 2000 com o time da UWIC; o Inter Cardiff de 1990 a 2000 tem artigo próprio (Inter Cardiff F.C.: "Founded as Inter Cardiff in 1990 ... In 2000, Inter Cardiff merged with ... UWIC"), que as outras temporadas da década ligam (o Inter CableTel é o nome de patrocínio)
- RSSSF: 380 de 380 jogos com par nela
- Aberystwyth Town x Rhayader Town (sem data): fica 3-2 (RSSSF), que fecha melhor com as tabelas; a matriz da Wikipédia dá 3-1
- placar diferente — Inter Cardiff x Newtown (sem data): matriz da Wikipédia 0-1, RSSSF 0-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Inter Cardiff x Rhayader Town (sem data): matriz da Wikipédia 1-0, RSSSF 2-0 (fica a matriz, que fecha melhor com as tabelas)
- Ebbw Vale não está na temporada seguinte, mas não caiu: 3º, foi excluído antes da temporada seguinte por dificuldades financeiras e fechou (Wikipédia, 1998–99 League of Wales: "were expelled from the league before the season began due to financial difficulties, and promptly went out of business"; RSSSF, wal99.html: "Ebbw Vale withdrew just before the start of the season"): exclusão, não queda em campo (D-18)

### 1998/99

- Inter Cardiff: a Wikipédia liga o Inter Cardiff ao artigo do UWIC Inter Cardiff (hoje Cardiff Met F.C.), o clube da fusão de 2000 com o time da UWIC; o Inter Cardiff de 1990 a 2000 tem artigo próprio (Inter Cardiff F.C.: "Founded as Inter Cardiff in 1990 ... In 2000, Inter Cardiff merged with ... UWIC"), que as outras temporadas da década ligam
- RSSSF: 272 de 272 jogos com par nela
- Caersws x Bangor City (1998-08-22): fica 2-0 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 2-4
- Caersws x Cwmbrân Town (1998-11-07): fica 1-3 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 2-0
- Caersws x Barry Town United (sem data): fica 2-4 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 3-2
- Caersws x Caernarfon Town (1999-04-10): fica 3-2 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 1-2
- Caersws x Connah's Quay Nomads (sem data): fica 2-0 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 4-4
- Caersws x Haverfordwest County (1998-12-12): fica 4-4 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 3-2
- Caersws x Holywell Town (1999-01-09): fica 3-2 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 0-2
- Caersws x Inter Cardiff (1999-03-06): fica 0-2 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 1-1
- Caersws x Newtown (sem data): fica 1-1 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 0-0
- Caersws x Rhayader Town (sem data): fica 0-0 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 3-1
- Caersws x Carmarthen Town (1999-02-06): fica 1-2 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 0-3
- Caersws x The New Saints (1999-03-09): fica 3-1 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 2-0
- Caersws x Conwy Borough (1999-03-27): fica 0-3 (RSSSF), que fecha melhor com as tabelas; a matriz da Wikipédia dá 1-3
- placar diferente — Aberystwyth Town x Conwy Borough (sem data): matriz da Wikipédia 3-0, RSSSF 3-1 (fica a matriz, que fecha igual com as tabelas)
- 70 jogos sem data (sem par datado no ogol ou na RSSSF; ex.: Aberystwyth Town x Caernarfon Town 1-1)
- tabela da Wikipédia x jogos — Connah's Quay Nomads tabela [32, 10, 8, 14, 43, 46, 38] jogos [32, 10, 8, 14, 44, 47, 38] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Rhyl tabela [32, 7, 2, 23, 40, 80, 23] jogos [32, 7, 2, 23, 41, 81, 23] (a tabela da RSSSF fecha com os jogos)
- tabela da RSSSF x jogos — Aberystwyth Town tabela [32, 16, 9, 7, 59, 48, 57] jogos [32, 16, 9, 7, 59, 47, 57] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Conwy Borough tabela [32, 14, 7, 11, 55, 49, 49] jogos [32, 14, 7, 11, 54, 49, 49] (a tabela da Wikipédia fecha com os jogos)
- 70 jogos de rodadas de vários dias na RSSSF ("Round 5 [Sep 18,19]", sem o dia de cada jogo; D-228): 70 sem data, com o intervalo na observação

### 1999/00

- Rhayader Town e Conwy United: as duas tabelas têm erros de digitação diferentes, e os jogos (o ogol, a RSSSF e a matriz concordam) fecham com o que as duas têm em comum: o Rhayader com 34-47 gols e 34 pontos (a RSSSF dá 36 pontos, que não fecham com 9 V e 7 E; a Wikipédia, 35-48 gols); o Conwy com 6 V, 5 E, 23 D, 33-97 gols e 20 pontos com os -3 (a RSSSF dá 6 V, 4 E e 24 D, que com os -3 dariam 19; a Wikipédia, 96 gols sofridos)
- ogol: 306 de 306 jogos com par nele
- RSSSF: 306 de 306 jogos com par nela
- Connah's Quay Nomads x Rhyl (2000-03-25): fica 2-1 (RSSSF e ogol, que concordam; as tabelas não decidem); a matriz da Wikipédia dá 2-0
- tabela da Wikipédia x jogos — Connah's Quay Nomads tabela [34, 17, 6, 11, 57, 35, 57] jogos [34, 17, 6, 11, 57, 36, 57] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Newtown tabela [34, 14, 6, 14, 48, 41, 48] jogos [34, 14, 6, 14, 49, 41, 48] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Afan Lido tabela [34, 12, 10, 12, 45, 43, 46] jogos [34, 12, 10, 12, 44, 42, 46] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Rhyl tabela [34, 13, 5, 16, 40, 60, 44] jogos [34, 13, 5, 16, 41, 60, 44] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Rhayader Town tabela [34, 9, 7, 18, 35, 48, 34] jogos [34, 9, 7, 18, 34, 47, 34]
- tabela da Wikipédia x jogos — Conwy Borough tabela [34, 6, 5, 23, 33, 96, 20] jogos [34, 6, 5, 23, 33, 97, 20]
- tabela da RSSSF x jogos — Rhayader Town tabela [34, 9, 7, 18, 34, 47, 36] jogos [34, 9, 7, 18, 34, 47, 34]
- tabela da RSSSF x jogos — Conwy Borough tabela [34, 6, 4, 24, 33, 97, 20] jogos [34, 6, 5, 23, 33, 97, 20]
- Inter Cardiff não está na temporada seguinte, mas não caiu: 16º, fora da zona de rebaixamento, fundiu-se em 2000 com o time da UWIC no UWIC Inter Cardiff, que jogou 2000/01 (Wikipédia, Inter Cardiff F.C.: "In 2000, Inter Cardiff merged with ... UWIC to form UWIC Inter Cardiff F.C."): fusão, não queda em campo (D-18)
- 9 jogos de rodadas de vários dias na RSSSF ("Round 5 [Sep 18,19]", sem o dia de cada jogo; D-228): 9 com o dia do ogol (0 fora do intervalo, com o aviso na observação)

### 2000/01

- ogol corrigido (Cefn Druids 3-2 Rhayader Town): o ogol dá o Cefn Druids 3-2 Rhayader Town (32ª rodada de 2000/01) em 05/05/2001, dia em que o Rhayader jogou com o Connah's Quay (5-0, o ogol e a RSSSF); a RSSSF não dá a data deste: fica sem data
- ogol: 306 de 306 jogos com par nele
- RSSSF: 306 de 306 jogos com par nela
- 1 jogos sem data (sem par datado no ogol ou na RSSSF; ex.: Cefn Druids x Rhayader Town 3-2)

### 2001/02

- ogol: 306 de 306 jogos com par nele
- RSSSF: 306 de 306 jogos com par nela
- Oswestry Town x The New Saints: data 2001-12-26 da RSSSF; o ogol dá 2001-12-22, dia em que o Oswestry Town tem outro jogo
- Rhayader Town x Cefn Druids: data 2001-12-26 da RSSSF; o ogol dá 2001-12-22, dia em que o Rhayader Town tem outro jogo
- Rhyl x Connah's Quay Nomads: data 2001-12-26 da RSSSF; o ogol dá 2001-12-22, dia em que o Rhyl tem outro jogo
- Afan Lido x Caersws: data 2002-04-14 da RSSSF; o ogol dá 2002-04-16, dia em que o Caersws tem outro jogo
- 2 jogos com o mando do ogol e da RSSSF, que concordam; a matriz da Wikipédia os dá na outra casa (ex.: Connah's Quay Nomads 1-1 Rhayader Town)
- tabela da Wikipédia x jogos — Aberystwyth Town tabela [34, 14, 9, 11, 53, 46, 51] jogos [34, 14, 9, 11, 53, 48, 51] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Haverfordwest County tabela [34, 6, 10, 18, 45, 76, 28] jogos [34, 6, 10, 18, 47, 76, 28] (a tabela da RSSSF fecha com os jogos)

### 2002/03

- ogol: 306 de 306 jogos com par nele
- RSSSF: 306 de 306 jogos com par nela
- Port Talbot Town x Connah's Quay Nomads: data 2003-02-01 da RSSSF; o ogol dá 2003-03-01, dia em que o Port Talbot Town tem outro jogo
- Oswestry Town não está na temporada seguinte, mas não caiu: 16º, fora da zona de rebaixamento, fundiu-se com o TNS (RSSSF, wal03.html: "TNS (Llansantffraid) and Oswestry Town merged into TNS (Llansantffraid) for 2003/04"): fusão, não queda em campo (D-18)

### 2003/04

- RSSSF corrigida (Cwmbran Town 3-1 Caernarfon Town): a RSSSF (wal04.html, 35ª rodada, 24/04/2004) escreve Caernarfon Town; o ogol e a matriz da Wikipédia dão Cwmbran 3-1 Carmarthen Town nesse dia, e o Cwmbran x Caernarfon da RSSSF já está na 30ª rodada
- ogol: 272 de 272 jogos com par nele
- RSSSF: 272 de 272 jogos com par nela
- 2 jogos com o mando do ogol e da RSSSF, que concordam; a matriz da Wikipédia os dá na outra casa (ex.: Connah's Quay Nomads 0-2 Rhyl)

### 2004/05

- ogol: 306 de 306 jogos com par nele
- RSSSF: 306 de 306 jogos com par nela
- 1 jogos com o mando do ogol e da RSSSF, que concordam; a matriz da Wikipédia os dá na outra casa (ex.: Cwmbrân Town 2-0 Welshpool Town)
- 1 jogos em que uma fonte só dá a outra casa (fica o mando da matriz): Welshpool Town x Cwmbrân Town (3-2, RSSSF)
- placar diferente — Caernarfon Town x Llanelli Town (2005-03-05): matriz da Wikipédia 1-4, ogol 1-3 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Carmarthen Town x Aberystwyth Town (2004-10-08): matriz da Wikipédia 4-1, ogol 3-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Newtown x Carmarthen Town (2005-04-16): matriz da Wikipédia 0-4, ogol 0-2 (fica a matriz, que fecha melhor com as tabelas)
- tabela da Wikipédia x jogos — Llanelli Town tabela [34, 8, 5, 21, 42, 84, 29] jogos [34, 8, 5, 21, 42, 85, 29] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Caernarfon Town tabela [34, 7, 7, 20, 28, 72, 28] jogos [34, 7, 7, 20, 29, 72, 28] (a tabela da RSSSF fecha com os jogos)

### 2005/06

- RSSSF corrigida (Carmarthen Town 1-1 Caernarfon Town): a RSSSF (wal06.html) repete na 3ª rodada o Carmarthen 1-1 Caernarfon de 04/09/2005 da 2ª rodada
- ogol: 306 de 306 jogos com par nele
- RSSSF: 306 de 306 jogos com par nela

### 2006/07

- ogol: 272 de 272 jogos com par nele
- RSSSF: 272 de 272 jogos com par nela
- Porthmadog x Bangor City (2006-11-11): fica 1-1 (RSSSF), que fecha melhor com as tabelas; a matriz da Wikipédia dá 1-2

### 2007/08

- ogol: 306 de 306 jogos com par nele
- RSSSF: 305 de 306 jogos com par nela
- placar diferente — Carmarthen Town x Welshpool Town (2008-02-16): matriz da Wikipédia 5-2, ogol 4-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Llanelli Town x Newtown (2008-03-29): matriz da Wikipédia 5-0, ogol 4-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Llanelli Town x Porthmadog (2007-11-18): matriz da Wikipédia 1-2, ogol 0-1 (fica a matriz, que fecha melhor com as tabelas)

### 2008/09

- ogol: 306 de 306 jogos com par nele
- RSSSF: 306 de 306 jogos com par nela
- Cefn Druids x Caernarfon Town: data 2009-02-25 da RSSSF; o ogol dá 2008-11-22, dia em que o Cefn Druids tem outro jogo
- 3 jogos em que uma fonte só dá a outra casa (fica o mando da matriz): Neath x Newtown (3-0, ogol); Port Talbot Town x Connah's Quay Nomads (0-2, ogol); Welshpool Town x Newtown (2-2, ogol)

### 2009/10

- ogol: 306 de 306 jogos com par nele
- RSSSF: 304 de 306 jogos com par nela
- Bala Town x Carmarthen Town: data 2009-11-28 da RSSSF; o ogol dá 2009-12-01, dia em que o Bala Town tem outro jogo
- 6 jogos em que uma fonte só dá a outra casa (fica o mando da matriz): Carmarthen Town x Connah's Quay Nomads (1-0, ogol); Connah's Quay Nomads x Carmarthen Town (0-0, ogol); Neath x Rhyl (2-0, ogol); Neath x The New Saints (0-1, ogol); Rhyl x Neath (0-1, ogol); The New Saints x Neath (2-2, ogol)
- Rhyl não está na temporada seguinte, mas não caiu: 6º, não recebeu a licença da federação para a liga reduzida a 12 clubes (RSSSF, wal2010.html: "Rhyl ... had their licence applications rejected and Rhyl were relegated along with the bottom-5 of the league"): exclusão pela licença, não queda em campo (D-18)

### 2010/11

- 4 jogos do ogol dos play-offs de vaga europeia (fases F, QF, SF), fora do escopo
- ogol: 192 de 192 jogos com par nele
- RSSSF: 72 de 192 jogos com par nela
- placar diferente — Airbus UK Broughton x Aberystwyth Town (2010-08-28): matriz da Wikipédia 3-1, ogol 3-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Bala Town x Haverfordwest County (2011-04-30): matriz da Wikipédia 2-0, ogol 1-0 (fica a matriz, que fecha melhor com as tabelas)
- 14 jogos com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Llanelli Town x Newtown (2010-09-19): 14:30 pela ESPN, 14:00 no ogol; Airbus UK Broughton x Neath (2010-10-17): 14:00 pela ESPN, 14:30 no ogol; Airbus UK Broughton x Newtown (2010-10-20): 19:30 pela ESPN, 14:00 no ogol; Bangor City x Port Talbot Town (2010-12-04): 15:00 pela ESPN, 14:30 no ogol; Bangor City x Prestatyn Town (2010-12-29): 19:30 pela ESPN, 14:30 no ogol; e mais 9

### 2011/12

- 4 jogos do ogol dos play-offs de vaga europeia (fases F, QF, SF), fora do escopo
- ogol: 192 de 192 jogos com par nele
- RSSSF: 192 de 192 jogos com par nela
- tabela (Grupo do título) da Wikipédia x jogos — Llanelli Town tabela [32, 18, 5, 9, 63, 36, 59] jogos [32, 18, 5, 9, 63, 37, 59] (a tabela da RSSSF fecha com os jogos)
- tabela (Grupo de rebaixamento) da Wikipédia x jogos — Aberystwyth Town tabela [32, 8, 10, 14, 44, 50, 33] jogos [32, 8, 10, 14, 45, 50, 33] (a tabela da RSSSF fecha com os jogos)
- Neath não está na temporada seguinte, mas não caiu: 3º, rebaixado por não obter a licença da federação (RSSSF, wal2012.html: "Neath demoted for failing to obtain a FAW license"): exclusão pela licença, não queda em campo (D-18)
- 15 jogos com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): The New Saints x Bala Town (2011-08-12): 19:45 pela ESPN, 19:30 no ogol; Bangor City x Llanelli Town (2011-08-13): 15:45 pela ESPN, 14:30 no ogol; Neath x Airbus UK Broughton (2011-09-04): 15:00 pela ESPN, 14:30 no ogol; Airbus UK Broughton x Aberystwyth Town (2011-09-16): 19:45 pela ESPN, 19:30 no ogol; Afan Lido x Bala Town (2011-10-08): 14:45 pela ESPN, 15:45 no ogol; e mais 10

### 2012/13

- 4 jogos do ogol dos play-offs de vaga europeia (fases F, QF, SF), fora do escopo
- ogol: 192 de 192 jogos com par nele
- RSSSF: 192 de 192 jogos com par nela
- 1 jogos em que uma fonte só dá a outra casa (fica o mando da matriz): Prestatyn Town x Port Talbot Town (1-1, ogol)
- Bala Town x Connah's Quay Nomads (2013-04-27): fica 1-0 (RSSSF e ogol), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 0-5
- Connah's Quay Nomads x Bala Town (2013-03-15): fica 0-5 (RSSSF e ogol), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 1-0
- tabela (Grupo de rebaixamento) da Wikipédia x jogos — Aberystwyth Town tabela [32, 9, 10, 13, 37, 58, 37] jogos [32, 9, 10, 13, 40, 59, 37] (a tabela da RSSSF fecha com os jogos)
- Llanelli Town não está na temporada seguinte, mas não caiu: 11º, liquidado depois de jogar todos os jogos, o que salvou o Afan Lido (RSSSF, wal2013.html: "on Apr 22, Llanelli were liquidated, after having played all their fixtures; due to this, Afan Lido escaped relegation"): não queda em campo (D-18)
- 5 jogos com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Newtown x Carmarthen Town (2012-10-20): 15:45 pela ESPN, 19:30 no ogol; Llanelli Town x Connah's Quay Nomads (2012-11-11): 14:30 pela ESPN, 19:30 no ogol; Carmarthen Town x Prestatyn Town (2012-11-17): 15:45 pela ESPN, 14:30 no ogol; The New Saints x Connah's Quay Nomads (2012-12-21): 19:45 pela ESPN, 14:30 no ogol; Port Talbot Town x The New Saints (2013-03-24): 15:30 pela ESPN, 14:30 no ogol

### 2013/14

- 3 jogos do ogol dos play-offs de vaga europeia (fases F, SF), fora do escopo
- ogol: 192 de 192 jogos com par nele
- RSSSF: 192 de 192 jogos com par nela
- 22 jogos com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Carmarthen Town x Prestatyn Town (2014-01-04): 14:45 pela ESPN, 14:30 no ogol; Carmarthen Town x Aberystwyth Town (2014-01-25): 14:00 pela ESPN, 19:30 no ogol; Bangor City x Newtown (2014-03-04): 19:45 pela ESPN, 19:30 no ogol; Rhyl x Bangor City (2014-03-15): 17:30 pela ESPN, 14:30 no ogol; Aberystwyth Town x Afan Lido (2014-03-28): 19:30 pela ESPN, 20:30 no ogol; e mais 17

### 2014/15

- 3 jogos do ogol dos play-offs de vaga europeia (fases F, SF), fora do escopo
- ogol: 192 de 192 jogos com par nele
- RSSSF: 192 de 192 jogos com par nela
- 12 jogos com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Bangor City x Connah's Quay Nomads (2014-10-24): 19:30 pela ESPN, 19:45 no ogol; Bangor City x The New Saints (2014-11-07): 19:45 pela ESPN, 19:30 no ogol; Prestatyn Town x Bangor City (2014-12-21): 13:00 pela ESPN, 14:30 no ogol; Bangor City x Bala Town (2015-01-02): 19:45 pela ESPN, 19:30 no ogol; Bala Town x Airbus UK Broughton (2015-03-22): 13:00 pela ESPN, 19:45 no ogol; e mais 7

### 2015/16

- 3 jogos do ogol dos play-offs de vaga europeia (fases F, SF), fora do escopo
- ogol: 192 de 192 jogos com par nele
- RSSSF: 192 de 192 jogos com par nela
- placar diferente — Port Talbot Town x Carmarthen Town (2016-02-12): matriz da Wikipédia 0-2, ogol 0-3 (fica a matriz, que fecha melhor com as tabelas)
- Port Talbot Town não está na temporada seguinte, mas não caiu: 10º, rebaixado por não obter a licença para 2016/17 (RSSSF, wal2016.html: "Port Talbot Town are relegated after failing to obtain a license for 2016/17; because of this, Rhyl remain at the top level"): exclusão pela licença, não queda em campo (D-18)
- 9 jogos com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Llandudno x Aberystwyth Town (2015-08-22): 17:15 pela ESPN, 14:30 no ogol; Llandudno x Newtown (2015-09-04): 19:30 pela ESPN, 19:45 no ogol; Port Talbot Town x Aberystwyth Town (2015-09-04): 19:30 pela ESPN, 19:45 no ogol; Airbus UK Broughton x Haverfordwest County (2015-09-26): 14:30 pela ESPN, 15:00 no ogol; Carmarthen Town x Newtown (2015-09-26): 14:30 pela ESPN, 15:00 no ogol; e mais 4

### 2016/17

- jogo do ogol fora (Bala Town 4-0 Aberystwyth Town): o ogol repete o Bala Town 4-0 Aberystwyth Town de 11/11/2016 na 17ª rodada; o jogo da 17ª é o Aberystwyth 1-3 Bala de 25/11/2016 (RSSSF, wal2017.html, e a matriz da Wikipédia)
- 3 jogos do ogol dos play-offs de vaga europeia (fases F, SF), fora do escopo
- ogol: 190 de 192 jogos com par nele
- RSSSF: 192 de 192 jogos com par nela
- 6 jogos com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Bangor City x Bala Town (2016-08-27): 17:15 pela ESPN, 19:45 no ogol; Cefn Druids x Bala Town (2016-10-21): 20:00 pela ESPN, 19:45 no ogol; Cardiff Met x Rhyl (2016-10-30): 15:00 pela ESPN, 16:00 no ogol; The New Saints x Connah's Quay Nomads (2016-10-30): 15:00 pela ESPN, 16:00 no ogol; Aberystwyth Town x Bangor City (2016-12-20): 20:00 pela ESPN, 19:45 no ogol; e mais 1

### 2017/18

- 2 jogos do ogol dos play-offs de vaga europeia (fases F, SF), fora do escopo
- ogol: 192 de 192 jogos com par nele
- RSSSF: 192 de 192 jogos com par nela
- Bangor City não está na temporada seguinte, mas não caiu: 2º, não recebeu a licença para 2018/19 (RSSSF, wal2018.html: "Bangor City were denied a first level license for 2018/19"): exclusão pela licença, não queda em campo (D-18)
- 7 jogos com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Cefn Druids x Aberystwyth Town (2017-08-25): 19:45 pela ESPN, 20:00 no ogol; Newtown x Barry Town United (2017-11-18): 14:00 pela ESPN, 14:30 no ogol; Connah's Quay Nomads x Aberystwyth Town (2017-12-08): 19:45 pela ESPN, 20:00 no ogol; Connah's Quay Nomads x The New Saints (2018-02-24): 14:00 pela ESPN, 19:45 no ogol; Carmarthen Town x Aberystwyth Town (2018-02-25): 17:15 pela ESPN, 20:00 no ogol; e mais 2

### 2018/19

- ogol: 192 de 192 jogos com par nele
- RSSSF: 192 de 192 jogos com par nela
- 1 jogo com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Newtown x Llanelli Town (2018-11-10): 15:30 pela ESPN, 14:30 no ogol

### 2019/20

- a Wikipédia não tem a matriz do grupo do título: os jogos vêm da RSSSF e do ogol
- a Wikipédia não tem a matriz do grupo de rebaixamento: os jogos vêm da RSSSF e do ogol
- 39 jogos do ogol sem placar (não disputados: [('ANU', 39)]), fora do pacote
- 3 jogos que a RSSSF dá como não disputados ("not played"), fora do pacote: Newtown x Barry Town United; Carmarthen Town x Cardiff Met; Cefn Druids x Penybont
- 11 jogos que a matriz da Wikipédia não tem na fase Grupo do título (ela tem 0 dos 11): entram pela RSSSF
- 10 jogos que a matriz da Wikipédia não tem na fase Grupo de rebaixamento (ela tem 0 dos 10): entram pela RSSSF
- RSSSF: 153 de 153 jogos com par nela
- ogol: 153 de 153 jogos com par nele
- suspensa pela covid-19 depois de 4 rodadas do split (a última em 07/03/2020) e abandonada em 19/05/2020; a classificação final foi pela média de pontos por jogo, com o Connah's Quay Nomads campeão (2,15 contra 2,00 do The New Saints) e o Carmarthen Town e o Airbus UK Broughton rebaixados (RSSSF, wal2020.html: "final ranking based on points/match average; Connah's Quay Nomads declared champions")
- campeão declarado: o Connah's Quay Nomads, 1º pela média de pontos por jogo (RSSSF, wal2020.html: "Connah's Quay Nomads declared champions")
- 3 jogos com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Caernarfon Town x Newtown (2019-09-27): 20:00 pela ESPN, 19:45 no ogol; Connah's Quay Nomads x Caernarfon Town (2019-10-15): 19:45 pela ESPN, 20:00 no ogol; Penybont x Cefn Druids (2019-10-27): 14:30 pela ESPN, 15:30 no ogol

### 2020/21

- 3 jogos do ogol dos play-offs de vaga europeia (fases 1RE, 2RE), fora do escopo
- ogol: 192 de 192 jogos com par nele
- RSSSF: 192 de 192 jogos com par nela

### 2021/22

- 3 jogos do ogol dos play-offs de vaga europeia (fases 1RE, 2RE), fora do escopo
- ogol: 192 de 192 jogos com par nele
- RSSSF: 192 de 192 jogos com par nela

### 2022/23

- 3 jogos do ogol dos play-offs de vaga europeia (fases 1PE, 2PE), fora do escopo
- ogol: 192 de 192 jogos com par nele
- RSSSF: 192 de 192 jogos com par nela
- 3 jogos com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Haverfordwest County x Connah's Quay Nomads (2023-01-31): 20:15 pela ESPN, 19:45 no ogol; Aberystwyth Town x Pontypridd United (2023-02-18): 12:45 pela ESPN, 14:30 no ogol; Aberystwyth Town x Airbus UK Broughton (2023-04-08): 15:00 pela ESPN, 14:30 no ogol

### 2023/24

- 3 jogos do ogol dos play-offs de vaga europeia (fases 1PE, 2PE), fora do escopo
- ogol: 192 de 192 jogos com par nele
- RSSSF: 192 de 192 jogos com par nela
- 3 jogos com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Barry Town United x Connah's Quay Nomads (2023-09-09): 14:45 pela ESPN, 14:30 no ogol; Colwyn Bay x Cardiff Met (2023-09-30): 14:30 pela ESPN, 14:45 no ogol; Colwyn Bay x Pontypridd United (2024-04-06): 14:30 pela ESPN, 15:30 no ogol

### 2024/25

- 4 jogos do ogol dos play-offs de vaga europeia (fases 1PE, 2PE, 3PE), fora do escopo
- ogol: 192 de 192 jogos com par nele
- RSSSF: 192 de 192 jogos com par nela
- Penybont x Haverfordwest County (2024-12-03): fica 1-0 (RSSSF e ogol), que fecha melhor com as tabelas; a matriz da Wikipédia dá 1-1
- 1 jogo com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Bala Town x Penybont (2025-04-19): 12:45 pela ESPN, 13:00 no ogol

### 2025/26

- o ogol numera as 10 rodadas do split de 1 a 10, junto com as da fase regular: os 60 jogos depois da 22ª rodada (2026-01-13) ficam nas rodadas 23 a 32
- 3 jogos do ogol dos play-offs de vaga europeia (fases (sem nome)), fora do escopo
- ogol: 192 de 192 jogos com par nele

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_wal.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/wal-1/wikipedia/_redirecionamentos.json`): o The New Saints com o Llansantffraid, o TNS Llansantffraid e o Total Network Solutions; o Barry Town no Barry Town United; o Llanelli no Llanelli Town; o Neath Athletic no Neath; os nomes de patrocínio do Cefn Druids no Cefn Druids; o Conwy United no Conwy Borough.
- O Inter Cardiff de 1990 a 2000 (Inter CableTel, "Inter Cable-Tel" na RSSSF) é o artigo Inter Cardiff F.C.; o UWIC Inter Cardiff de 2000/01 e o Cardiff Metropolitan University são o Cardiff Met. A Wikipédia liga o Inter Cardiff de 1992/93, 1997/98 e 1998/99 ao artigo do UWIC: corrigido (LINK_NOME).
- Ficam separados, por terem artigo próprio: Briton Ferry Athletic e Briton Ferry Llansawel.
- Nas fontes sem link (ogol, RSSSF): o código do ogol e os padrões do cadastro; os nomes curtos das rodadas da RSSSF entre os clubes da temporada (`nome_rs_curto`, com `NOMES_EPOCA`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Datas de 1992/93, 1994/95, 1996/97 e 1997/98:** nenhuma fonte tem a data jogo a jogo (o ogol tem 1992/93 sem datas e com as rodadas R1 a R40 numa liga de 38 rodadas; as edições de 1994/95 a 1998/99 vêm vazias; a RSSSF só tem as tabelas e, em 1997/98, a matriz); esses jogos ficam só com o placar da matriz.
- **Rodadas antes de 1998/99:** só em 1993/94 (o ogol); 1995/96 tem a data e não a rodada.
- **2010/11 e 2025/26:** a RSSSF só tem 12 rodadas em 2010/11 e nenhuma em 2025/26; a data, a hora e a rodada são as do ogol.
- **Autores dos gols:** só onde a RSSSF os dá (sobretudo de 1999/2000 a 2004/05) e nos jogos que a ESPN tem (de 2010/11 a 2024/25); as fichas do ogol não foram baixadas.
- **Artilheiros, cartões, estádio, árbitro e o público (fora 1995/96):** não há fonte em lote.
