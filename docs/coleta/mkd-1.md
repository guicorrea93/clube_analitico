# Campeonato Macedônio — coleta de dados

Gerado por `python coleta/mkd-1/importar.py`. Pacote em `data/coleta/mkd-1/pacote/`.

**Edições:** 34, de 1992/93 a 2025/26: a Prva Liga da Macedônia (do Norte, desde 2019) independente (escopo A e identidade 1, Guilherme, 23/12/2026): os 33 títulos da lista de campeões da RSSSF (fyromchamp.html) mais 2019/20, interrompida pela covid-19 e sem campeão, como na RSSSF ("season not finished"). Entram as fases dentro da liga (2001/02, 2014/15 e 2015/16, com o grupo do título e o de rebaixamento) e a barragem de 1993/94 entre o 14º e o 15º (Borec x Karaorman, fase "Desempate"). Os jogos anulados dos clubes excluídos (1997/98 e 2009/10) ficam fora, como na tabela oficial. Ficam de fora o campeonato macedônio de antes da independência (a liga da república iugoslava, regional: a liga nacional da época é a yug-1), as barragens com a 2ª divisão e 2026/27.

**Total:** 6492 jogos (5202 com data, 5310 com rodada), 17308 gols, 47 clubes. Gols com autor: 6029, os das rodadas da RSSSF de 2000/01 a 2014/15 (quando a conta fecha com o placar) e os da ficha da barragem de 1993/94. Sem a ESPN e sem o football-data (não têm a liga macedônia): sem cartões.

**W.O. pela nota (item 4 do parecer de 26/12/2026, fora_de_campo.py):** 13 jogos cuja nota (da matriz da Wikipédia ou da RSSSF) diz que o resultado foi dado fora de campo ganham a marca "awd", com "W.O.: vitória dada ao ..." na observação (o placar fica o da matriz, que as tabelas contam): 1992/93 4, 1993/94 1, 1995/96 2, 1996/97 4, 1997/98 1, 1998/99 1.

**Fontes:**
- ogol (zerozero: "liga-macedonia"): base dos jogos desde 2005/06, com data, hora (a do ogol, que vem no horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e rodada (de 1992/93 a 2004/05 as edições vêm vazias; o mesmo slug tem a liga da república iugoslava, fora do escopo); em 2010/11 sem as datas ("0000-00-00", que vêm da RSSSF); em 2014/15 (só as rodadas 1 a 18) e 2015/16 (três turnos e grupos), a base é a matriz, com as datas do ogol; calendários em `data/cache/ogol-mkd-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1992/93 a 2004/05, 2014/15 e 2015/16; depois, conferência jogo a jogo), as tabelas (ordem oficial, punições, notas), a ficha da barragem de 1993/94 e os artilheiros (a ficha do artigo e a tabela "Top goalscorers");
- RSSSF: a página de cada temporada (tablesf/fyrom93.html a fyrom2019.html, tablesn/nmkd2020.html a nmkd2026.html): as tabelas e, desde 1997/98, os jogos rodada a rodada (a rodada, a data, o 3º placar e os autores dos gols dos jogos da matriz; na era do ogol, voto na conferência, a data que falta e os autores); a lista de campeões (fyromchamp.html) e a de artilheiros (fyromtops.html).

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1); o jogo do ogol diferente da RSSSF da mesma rodada e da matriz, que concordam, fica como elas se a tabela não piora (o mando trocado, que a trava não vê). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo. Pontos: 2 por vitória em 1992/93 e 1993/94, 3 desde 1994/95.

**Formatos:** 1992/93, 18 clubes; 1993/94 e 1994/95, 16; 1995/96, 15; 1996/97 a 2000/01, 14; todos em turno e returno (1993/94, depois, a barragem entre o 14º e o 15º). 2001/02: fase regular de 12 em turno e returno e depois o grupo do título e o de rebaixamento (6 + 6), com os pontos dos jogos da fase regular entre os do mesmo grupo. 2002/03 a 2013/14: 12 em três turnos (2008/09, 11; 2009/10, com três clubes excluídos). 2014/15 e 2015/16: 10 em três turnos (27 rodadas) e depois o grupo do título (6, turno único) e o de rebaixamento (4, turno e returno), com os pontos da fase regular. 2016/17 a 2019/20: 10 em quatro turnos; 2019/20 parou na 23ª rodada (covid-19), sem campeão e sem rebaixamento. 2020/21 a 2025/26: 12 em três turnos (2022/23, 11: o Renova desistiu antes do início).

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 35 tabelas, confronto direto em 4, número de vitórias em 1).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1992/93 | 18 | 306 | 824 | 0 | 2 / 0 | Vardar | — |
| 1993/94 | 16 | 241 | 638 | 2 | 0 / 2 | Vardar | Ljuboten -3 pontos; Borec -3 pontos |
| 1994/95 | 16 | 240 | 714 | 0 | 2 / 0 | Vardar | Kozhuf -3 pontos |
| 1995/96 | 15 | 210 | 612 | 0 | 0 / 2 | Sileks | — |
| 1996/97 | 14 | 182 | 522 | 0 | 1 / 1 | Sileks | Vardar -3 pontos |
| 1997/98 | 14 | 169 | 381 | 0 | 0 / 2 | Sileks | — |
| 1998/99 | 14 | 182 | 534 | 0 | 2 / 0 | Sloga Jugomagnat | — |
| 1999/00 | 14 | 182 | 524 | 0 | 2 / 0 | Sloga Jugomagnat | — |
| 2000/01 | 14 | 182 | 595 | 286 | 2 / 0 | Sloga Jugomagnat | — |
| 2001/02 | 12 | 192 | 561 | 490 | 6 / 0 | Vardar | — |
| 2002/03 | 12 | 198 | 540 | 530 | 2 / 0 | Vardar | — |
| 2003/04 | 12 | 198 | 607 | 589 | 2 / 0 | Pobeda (1941) | Bregalnica Delčevo -3 pontos |
| 2004/05 | 12 | 198 | 612 | 583 | 2 / 0 | Rabotnički | Cementarnica 55 -3 pontos |
| 2005/06 | 12 | 198 | 564 | 536 | 2 / 0 | Rabotnički | — |
| 2006/07 | 12 | 198 | 605 | 533 | 2 / 0 | Pobeda (1941) | — |
| 2007/08 | 12 | 198 | 489 | 426 | 2 / 0 | Rabotnički | — |
| 2008/09 | 11 | 165 | 380 | 344 | 2 / 0 | Makedonija G.P. | — |
| 2009/10 | 12 | 127 | 310 | 275 | 1 / 1 | Renova | Vardar -3 pontos; Horizont Turnovo -3 pontos |
| 2010/11 | 12 | 198 | 480 | 398 | 2 / 0 | Shkëndija | Vardar -3 pontos |
| 2011/12 | 12 | 198 | 501 | 347 | 2 / 0 | Vardar | — |
| 2012/13 | 12 | 198 | 485 | 452 | 2 / 0 | Vardar | Shkëndija -3 pontos |
| 2013/14 | 12 | 198 | 519 | 105 | 2 / 0 | Rabotnički | — |
| 2014/15 | 10 | 162 | 379 | 133 | 6 / 0 | Vardar | — |
| 2015/16 | 10 | 162 | 426 | 0 | 6 / 0 | Vardar | — |
| 2016/17 | 10 | 180 | 457 | 0 | 2 / 0 | Vardar | — |
| 2017/18 | 10 | 180 | 461 | 0 | 2 / 0 | Shkëndija | — |
| 2018/19 | 10 | 180 | 441 | 0 | 2 / 0 | Shkëndija | — |
| 2019/20 | 10 | 115 | 252 | 0 | 2 / 0 | — (interrompida) | — |
| 2020/21 | 12 | 198 | 485 | 0 | 2 / 0 | Shkëndija | — |
| 2021/22 | 12 | 198 | 469 | 0 | 2 / 0 | Shkupi | — |
| 2022/23 | 11 | 165 | 415 | 0 | 2 / 0 | Struga | — |
| 2023/24 | 12 | 198 | 446 | 0 | 2 / 0 | Struga | — |
| 2024/25 | 12 | 198 | 468 | 0 | 2 / 0 | Shkëndija | Gostivari -18 pontos; Voska Sport -18 pontos |
| 2025/26 | 12 | 198 | 612 | 0 | 1 / 1 | Vardar | — |

## Conferência e ocorrências, temporada a temporada

### 1992/93

- sem ocorrências

### 1993/94

- a matriz da Wikipédia dá ao Sileks 55 gols pró e ao Borec 42 contra; as duas tabelas publicadas (iguais entre si, e com a soma dos gols fechando) dão 56 e 43: um gol a mais num jogo entre os dois, sem 3ª fonte jogo a jogo (a RSSSF só tem a tabela). A classificação fica com os números publicados
- barragem (14º x 15º, dentro da 1ª divisão): Borec 1-1 Karaorman, 3-2 nos pênaltis (ficha da Wikipédia)
- tabela da Wikipédia x jogos — Sileks tabela [30, 18, 8, 4, 56, 19, 44] jogos [30, 18, 8, 4, 55, 19, 44]
- tabela da Wikipédia x jogos — Borec tabela [30, 9, 9, 12, 31, 43, 24] jogos [30, 9, 9, 12, 31, 42, 24]
- tabela da RSSSF x jogos — Sileks tabela [30, 18, 8, 4, 56, 19, 44] jogos [30, 18, 8, 4, 55, 19, 44]
- tabela da RSSSF x jogos — Borec tabela [30, 9, 9, 12, 31, 43, 24] jogos [30, 9, 9, 12, 31, 42, 24]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1994/95

- sem ocorrências

### 1995/96

- as duas tabelas publicadas diferem entre si nos gols (Sileks, Pobeda, Makedonija G.P., Tikvesh, Rudar Probištip e Osogovo) e diferem da matriz da Wikipédia: nas tabelas, o Pobeda tem 2 vitórias a menos e 2 empates a mais, e o Sloga Jugomagnat e o Tikvesh, 1 derrota a menos e 1 empate a mais; sem 3ª fonte jogo a jogo (a RSSSF só tem a tabela). A classificação fica com os números publicados (os da Wikipédia para o Pobeda e o Tikvesh, cujas vitórias, empates e derrotas as duas tabelas dão iguais)
- tabela da Wikipédia x jogos — Sloga Jugomagnat tabela [28, 18, 4, 6, 48, 19, 58] jogos [28, 18, 3, 7, 47, 19, 57]
- tabela da Wikipédia x jogos — Pobeda (1941) tabela [28, 12, 8, 8, 52, 34, 44] jogos [28, 14, 6, 8, 56, 32, 48]
- tabela da Wikipédia x jogos — Makedonija G.P. tabela [28, 10, 7, 11, 35, 37, 37] jogos [28, 10, 7, 11, 35, 35, 37] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Tikvesh tabela [28, 8, 8, 12, 37, 46, 32] jogos [28, 8, 7, 13, 36, 50, 31]
- tabela da Wikipédia x jogos — Osogovo tabela [28, 6, 8, 14, 31, 53, 26] jogos [28, 6, 8, 14, 29, 53, 26] (a tabela da RSSSF fecha com os jogos)
- tabela da RSSSF x jogos — Sileks tabela [28, 21, 7, 0, 74, 19, 70] jogos [28, 21, 7, 0, 74, 20, 70] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Sloga Jugomagnat tabela [28, 18, 4, 6, 48, 19, 58] jogos [28, 18, 3, 7, 47, 19, 57]
- tabela da RSSSF x jogos — Pobeda (1941) tabela [28, 12, 8, 8, 54, 34, 44] jogos [28, 14, 6, 8, 56, 32, 48]
- tabela da RSSSF x jogos — Tikvesh tabela [28, 8, 8, 12, 37, 48, 32] jogos [28, 8, 7, 13, 36, 50, 31]
- tabela da RSSSF x jogos — Rudar Probištip tabela [28, 9, 5, 14, 30, 48, 32] jogos [28, 9, 5, 14, 31, 48, 32] (a tabela da Wikipédia fecha com os jogos)
- os jogos da matriz não fecham com as tabelas publicadas em 1 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (vitorias) difere em 6 posições (ex.: ['Sasa', 'Makedonija G.P.'])

### 1996/97

- tabela da RSSSF x jogos — Sileks tabela [26, 19, 5, 2, 81, 24, 62] jogos [26, 19, 5, 2, 83, 23, 62] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Pobeda (1941) tabela [26, 17, 3, 6, 57, 25, 54] jogos [26, 17, 3, 6, 55, 26, 54] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Sloga Jugomagnat tabela [26, 12, 6, 8, 42, 30, 42] jogos [26, 13, 7, 6, 42, 25, 46] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Vardar tabela [26, 11, 10, 5, 34, 15, 40] jogos [26, 11, 10, 5, 32, 15, 40] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Sasa tabela [26, 10, 8, 8, 35, 28, 38] jogos [26, 10, 7, 9, 36, 31, 37] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Bregalnica Štip tabela [26, 10, 5, 11, 29, 35, 35] jogos [26, 10, 5, 11, 30, 33, 35] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Makedonija G.P. tabela [26, 10, 4, 12, 37, 31, 34] jogos [26, 10, 4, 12, 38, 30, 34] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Belasica tabela [26, 9, 6, 11, 32, 43, 33] jogos [26, 9, 6, 11, 32, 41, 33] (a tabela da Wikipédia fecha com os jogos)
- artilheiro só na lista da RSSSF (empatado no 1º lugar): Vanco Micevski (Sileks), 16 gols

### 1997/98

- o Borec (28-30) e o Cementarnica 55 (28-32) têm nas duas tabelas um gol a mais que nos jogos (27-30 e 28-31), em que a matriz e as rodadas da RSSSF concordam (Cementarnica 3-0 Borec na 2ª rodada; a tabela da RSSSF marca os dois números com dúvida, "[28-31?]" e "[29-32?]"): a classificação fica com os números publicados
- 5 jogos anulados fora do pacote (placar em itálico na matriz da Wikipédia; Bregalnica Štip 5, Makedonija G.P. 1, Sileks 1): o Bregalnica Štip foi tirado do campeonato depois da 19ª rodada, por não ter ido ao jogo com o Sloga Jugomagnat, e os jogos dele desde a 14ª rodada foram anulados (Wikipédia: "Their matches from round 14 were annulled"; RSSSF, fyrom98.html: "Bregalnica removed from the championship; its matches from round 14 onwards annulled")
- placar diferente na RSSSF — Borec x Makedonija G.P. (rodada 1): matriz 2-0, RSSSF 3-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Makedonija G.P. x Bregalnica Štip (rodada 2): matriz 6-0, RSSSF 7-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Borec x Sileks (rodada 3): matriz 1-1, RSSSF 0-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Belasica x Makedonija G.P. (rodada 5): matriz 4-2, RSSSF 3-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Borec x Sloga Jugomagnat (rodada 5): matriz 1-1, RSSSF 2-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Makedonija G.P. x Balkan Skopje (rodada 6): matriz 1-0, RSSSF 2-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Cementarnica 55 x Belasica (rodada 6): matriz 2-1, RSSSF 3-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Sloga Jugomagnat x Bregalnica Štip (rodada 6): matriz 6-1, RSSSF 5-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Balkan Skopje x Cementarnica 55 (rodada 7): matriz 2-1, RSSSF 2-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Belasica x Sileks (rodada 7): matriz 0-3, RSSSF 0-4 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Makedonija G.P. x Borec (rodada 14): matriz 0-3, RSSSF 0-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Sileks x Borec (rodada 16): matriz 2-0, RSSSF 1-1 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 168 de 169 jogos da matriz com a rodada (79 com a data); 5 jogos da RSSSF sem par na matriz (ex.: Pelister 4-0 Bregalnica, rodada 14)
- tabela da Wikipédia x jogos — Borec tabela [25, 9, 6, 10, 28, 30, 33] jogos [25, 9, 6, 10, 27, 30, 33]
- tabela da Wikipédia x jogos — Cementarnica 55 tabela [25, 9, 3, 13, 28, 32, 30] jogos [25, 9, 3, 13, 28, 31, 30]
- tabela da RSSSF x jogos — Borec tabela [25, 9, 6, 10, 28, 30, 33] jogos [25, 9, 6, 10, 27, 30, 33]
- tabela da RSSSF x jogos — Cementarnica 55 tabela [25, 9, 3, 13, 28, 32, 30] jogos [25, 9, 3, 13, 28, 31, 30]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- Bregalnica Štip não está na temporada seguinte, mas não caiu: tirado do campeonato depois da 19ª rodada por não ter ido ao jogo com o Sloga Jugomagnat, com os jogos desde a 14ª rodada anulados (RSSSF, fyrom98.html: "Bregalnica removed from the championship"; a RSSSF e a Wikipédia o marcam como rebaixado)
- rebaixados (Belasica) diferentes da marca da Wikipédia (Belasica, Bregalnica Štip)
- artilheiro: Vančo Atanasov (12 gols, ficha do artigo) sem a linha na tabela "Top goalscorers": sem o clube
- artilheiro: Vančo Atanasov sem o clube na Wikipédia; fica o da RSSSF, Belasica

### 1998/99

- placar diferente na RSSSF — Tikvesh x Pobeda (1941) (rodada 6): matriz 1-2, RSSSF 0-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Pobeda (1941) x Tikvesh (rodada 19): matriz 1-0, RSSSF 2-1 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 182 de 182 jogos da matriz com a rodada (182 com a data)

### 1999/00

- Sasa x Vardar (rodada 1): fica 0-2 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-1
- RSSSF rodada a rodada: 182 de 182 jogos da matriz com a rodada (182 com a data)

### 2000/01

- Pelister x Shkëndija (rodada 4): fica 4-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-1
- RSSSF rodada a rodada: 182 de 182 jogos da matriz com a rodada (181 com a data)

### 2001/02

- RSSSF rodada a rodada: 192 de 192 jogos da matriz com a rodada (192 com a data)
- a classificação final traz os números das tabelas publicadas (grupo do título, grupo de rebaixamento), não a soma dos jogos (D-74); os eliminados antes, os da fase regular

### 2002/03

- Kumanovo x Vardar (rodada 9): fica 1-4 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-4
- Cementarnica 55 x Pelister (rodada 10): fica 1-3 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-2
- rodadas da RSSSF com a data fora da sequência (mais de 7 dias antes da rodada anterior), que ficam sem data: 23, 24, 25
- RSSSF rodada a rodada: 198 de 198 jogos da matriz com a rodada (179 com a data); 1 jogos da RSSSF sem par na matriz (ex.: Kumanovo      abd Napredok                  [abandoned at 0-0 in 58'], rodada 5)

### 2003/04

- Vardar x Rabotnički (rodada 20): fica 3-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-0
- RSSSF rodada a rodada: 198 de 198 jogos da matriz com a rodada (198 com a data)

### 2004/05

- Pobeda (1941) x Belasica (rodada 18): fica 4-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 3-0
- Sileks x Bregalnica Štip (rodada 23): fica 0-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-3
- RSSSF rodada a rodada: 197 de 198 jogos da matriz com a rodada (197 com a data); 1 jogos da RSSSF sem par na matriz (ex.: Shkendija 2-1 Belasica           Cementarnica walked off after crowd, rodada 32)

### 2005/06

- 197 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- jogos com a hora desconhecida do ogol casados com a RSSSF: 181 com o dia seguinte na RSSSF, 4 com o mesmo dia, 1 com outro dia: a data fica a da RSSSF, o dia seguinte, nos 181
- Bregalnica Štip x Cementarnica 55 (2006-03-21): fica 2-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-0, que fecha pior com as tabelas
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Vëllazërimi 77 x Vardar, ogol 2005-08-05, RSSSF 2005-08-07)
- Belasica x Renova: o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- placar diferente na matriz da Wikipédia — Bashkimi (1947) x Cementarnica 55: ogol 2-1, 3-2; Wikipédia 3-2, 2-0

### 2006/07

- 192 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- jogos com a hora desconhecida do ogol casados com a RSSSF: 167 com o dia seguinte na RSSSF, 0 com o mesmo dia, 10 com outro dia: a data fica a da RSSSF, o dia seguinte, nos 167
- 10 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Rabotnički x Pelister, ogol 2006-08-19, RSSSF 2006-08-18)
- placar diferente na matriz da Wikipédia — Bregalnica Štip x Pelister: ogol 0-0, 0-4; Wikipédia 0-4, 0-1
- placar diferente na matriz da Wikipédia — Napredok x Vardar: ogol 1-3; Wikipédia 1-3, 5-3
- placar diferente na matriz da Wikipédia — Pelister x Sileks: ogol 2-0; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Rabotnički x Shkëndija: ogol 3-0, 5-1; Wikipédia 5-1

### 2007/08

- Milano Kumanovë: o ogol põe o Milano de Kumanovo na página do FK Kumanovo (código 9797), que não jogou a 1ª divisão nessas temporadas; a Wikipédia (KF Milano Kumanovë) e a RSSSF ("Milano (Kumanovo)") dão o Milano
- Milano Kumanovë x Vardar (2008-05-11): fica 9-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 9-0, que fecha pior com as tabelas
- 12 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Milano Kumanovë x Napredok, ogol 2007-09-16, RSSSF 2007-09-15)
- placar diferente na matriz da Wikipédia — Napredok x Pobeda (1941): ogol 1-1, 4-3; Wikipédia 1-0, 4-3
- placar diferente na matriz da Wikipédia — Sileks x Napredok: ogol 0-0, 1-1; Wikipédia 1-1, 2-1
- placar diferente na matriz da Wikipédia — Sileks x Pelister: ogol 2-1, 2-3; Wikipédia 2-3, 1-1

### 2008/09

- o Bashkimi (1947) foi dissolvido antes do início (RSSSF, fyrom09.html: "Baškimi (Kumanovo) were dissolved"): a liga teve 11 clubes, em três turnos (30 jogos cada)
- Milano Kumanovë: o ogol põe o Milano de Kumanovo na página do FK Kumanovo (código 9797), que não jogou a 1ª divisão nessas temporadas; a Wikipédia (KF Milano Kumanovë) e a RSSSF ("Milano (Kumanovo)") dão o Milano
- 9 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- jogos com a hora desconhecida do ogol casados com a RSSSF: 0 com o dia seguinte na RSSSF, 8 com o mesmo dia, 0 com outro dia: a data do ogol fica (a RSSSF não confirma o dia seguinte em 95% deles)
- 18 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Milano Kumanovë x Metalurg Skopje, ogol 2008-08-03, RSSSF 2008-08-06)
- placar diferente na matriz da Wikipédia — Milano Kumanovë x Pelister: ogol 3-1, 4-1; Wikipédia 3-0, 4-1

### 2009/10

- Milano Kumanovë: o ogol põe o Milano de Kumanovo na página do FK Kumanovo (código 9797), que não jogou a 1ª divisão nessas temporadas; a Wikipédia (KF Milano Kumanovë) e a RSSSF ("Milano (Kumanovo)") dão o Milano
- 34 jogos anulados fora do pacote (placar em itálico na matriz da Wikipédia; Pobeda (1941) 27, Makedonija G.P. 5, Teteks 5): o Makedonija G.P. e o Sloga Jugomagnat foram excluídos por não irem a dois jogos seguidos, com os jogos das rodadas 12 e 13 anulados e os pontos das rodadas 1 a 11 perdidos; o Pobeda foi excluído depois da 28ª rodada, com todos os resultados anulados (RSSSF, fyrom2010.html; Wikipédia: "Matches expunged after the suspension and expulsion of Makedonija, Sloga Jugomagnat and Pobeda")
- Milano Kumanovë x Pelister (2009-11-22): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Metalurg Skopje x Horizont Turnovo (2009-11-22): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Metalurg Skopje x Vardar (2009-12-13): DA no ogol; fica 3-0 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Sloga Jugomagnat x Horizont Turnovo: ogol 1-1; Wikipédia 1-0
- tabela da RSSSF x jogos — Makedonija G.P. tabela [10, 5, 4, 1, 23, 5, 0] jogos [10, 5, 4, 1, 23, 5, 19] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Sloga Jugomagnat tabela [10, 3, 2, 5, 9, 14, 0] jogos [10, 3, 2, 5, 9, 14, 11] (a tabela da Wikipédia fecha com os jogos)
- Milano Kumanovë em 9º: 9º, à frente dos dois excluídos (RSSSF, fyrom2010.html, que os dá sem posição; o Milano foi à barragem do 9º lugar)
- Makedonija G.P. não está na temporada seguinte, mas não caiu: excluído da liga em 2009/10 (RSSSF, fyrom2010.html: "due to their refusal to honour two consecutive matches, Sloga and Makedonija were disqualified from the league"; Wikipédia: "suspended and expelled from Prva Liga")
- Sloga Jugomagnat não está na temporada seguinte, mas não caiu: excluído da liga em 2009/10 (RSSSF, fyrom2010.html: "due to their refusal to honour two consecutive matches, Sloga and Makedonija were disqualified from the league"; Wikipédia: "suspended and expelled from Prva Liga")
- rebaixados (Milano Kumanovë) diferentes da marca da Wikipédia (Makedonija G.P., Milano Kumanovë, Sloga Jugomagnat)

### 2010/11

- o Vardar caiu em campo (11º; RSSSF: "Relegated") e ficou na 1ª divisão com a vaga do Miravci, que subiu da 2ª e a vendeu por uma fusão (RSSSF, fyrom2011.html: "Miravci sold their place to Vardar through a complicated merger procedure"); fica sem a marca de rebaixado, com a observação na linha dele (fusão não é queda: D-18, regra PE-T5; decisão do Guilherme de 24/12/2026)
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Metalurg Skopje x Skopje: ogol 2-1, 3-0; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Metalurg Skopje x Sileks: ogol 1-2; Wikipédia 3-0, 2-1
- 198 jogos sem data no ogol ("0000-00-00"): 198 com a data da RSSSF (o mesmo par e a mesma rodada)
- artilheiro: Hristijan Kirovski com 16 gols na ficha do artigo e 20 na tabela "Top goalscorers" (a lista da RSSSF decide)
- artilheiro: Hristijan Kirovski com 16 gols na ficha do artigo; ficam os 20 da RSSSF (fyromtops.html), iguais aos da tabela "Top goalscorers" da Wikipédia

### 2011/12

- 22 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Teteks x Ohrid, ogol 2011-08-09, RSSSF 2011-08-08)
- placar diferente na matriz da Wikipédia — Bregalnica Štip x Horizont Turnovo: ogol 1-1, 2-1; Wikipédia 0-1, 2-1
- placar diferente na matriz da Wikipédia — Rabotnički x 11 Oktomvri: ogol 1-1, 3-1; Wikipédia 3-0, 1-1
- placar diferente na matriz da Wikipédia — Horizont Turnovo x Teteks: ogol 0-1, 2-1; Wikipédia 0-2, 2-1

### 2012/13

- 5 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Vardar x Renova, ogol 2012-11-16, RSSSF 2012-11-18)
- placar diferente na matriz da Wikipédia — Teteks x Napredok: ogol 1-0; Wikipédia 0-1

### 2013/14

- Metalurg Skopje x Vardar (2013-09-01): fica 3-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-2, que fecha pior com as tabelas
- 18 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Gostivari x Vardar, ogol 2013-12-04, RSSSF 2013-12-03)
- placar diferente na matriz da Wikipédia — Metalurg Skopje x Pelister: ogol 2-4; Wikipédia 2-4, 3-1

### 2014/15

- 73 jogos da matriz sem um jogo do ogol com o mesmo par e placar: ficam sem data (ex.: Horizont Turnovo x Sileks 1-1)
- Sileks x Shkëndija (rodada 22): fica 0-3 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-1
- RSSSF rodada a rodada: 162 de 162 jogos da matriz com a rodada (162 com a data)

### 2015/16

- Vardar x Shkëndija: data corrigida para 2016-04-17 (o ogol dá 24/04/2016, o dia do Vardar 1-0 Shkëndija do grupo do título (os dois clubes com 2 jogos no mesmo dia); a RSSSF dá a 27ª rodada, com este jogo, em 17/04/2016, como os outros jogos dela no ogol)
- 15 jogos da matriz sem um jogo do ogol com o mesmo par e placar: ficam sem data (ex.: Rabotnički x Shkupi 1-1)
- Sileks x Vardar (rodada 26): fica 3-2 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 3-1
- RSSSF rodada a rodada: 162 de 162 jogos da matriz com a rodada (162 com a data)
- artilheiro: Besart Ibraimi com 26 gols na Wikipédia e 25 na RSSSF (fica a Wikipédia)

### 2016/17

- jogo do ogol fora do pacote: o ogol repete sem a fase (às 10:00) o jogo 5322143 da 19ª rodada, de 19/02/2017 (o mesmo par e o mesmo placar)
- jogo do ogol fora do pacote: o ogol repete sem a fase (às 10:00) o jogo 5322144 da 19ª rodada, de 19/02/2017 (o mesmo par e o mesmo placar)
- jogo do ogol fora do pacote: o ogol repete sem a fase (às 10:00) o jogo 5322145 da 19ª rodada, de 19/02/2017 (o mesmo par e o mesmo placar)
- jogo do ogol fora do pacote: o ogol repete sem a fase (às 10:00) o jogo 5322146 da 19ª rodada, de 19/02/2017 (o mesmo par e o mesmo placar)
- jogo do ogol fora do pacote: o ogol repete sem a fase (às 10:00) o jogo 5322147 da 19ª rodada, de 19/02/2017 (o mesmo par e o mesmo placar)
- Vardar x Shkëndija (2017-03-01): fica 3-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-3, que fecha pior com as tabelas

### 2017/18

- 19 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Shkëndija x Vardar, ogol 2017-08-13, RSSSF 2017-08-12)

### 2018/19

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- Rabotnički x Renova (2019-02-17, rodada 19): fica Rabotnički 1-1 Renova (mando da RSSSF (rodada 19) e da matriz da Wikipédia, que concordam; o ogol dá Renova 1-1 Rabotnički)
- Sileks x Shkupi (2019-02-17, rodada 19): fica Sileks 2-2 Shkupi (mando da RSSSF (rodada 19) e da matriz da Wikipédia, que concordam; o ogol dá Shkupi 2-2 Sileks)
- Pobeda x Belasica (2019-02-17, rodada 19): fica Pobeda 1-1 Belasica (mando da RSSSF (rodada 19) e da matriz da Wikipédia, que concordam; o ogol dá Belasica 1-1 Pobeda)
- AP Brera Strumica x Makedonija G.P. (2019-02-17, rodada 19): fica AP Brera Strumica 3-0 Makedonija G.P. (mando da RSSSF (rodada 19) e da matriz da Wikipédia, que concordam; o ogol dá Makedonija G.P. 0-3 AP Brera Strumica)
- Shkëndija x Vardar (2019-02-17, rodada 19): fica Shkëndija 1-0 Vardar (mando da RSSSF (rodada 19) e da matriz da Wikipédia, que concordam; o ogol dá Vardar 0-1 Shkëndija)
- Makedonija G.P. x Shkëndija (2019-02-24, rodada 20): fica Makedonija G.P. 1-1 Shkëndija (mando da RSSSF (rodada 20) e da matriz da Wikipédia, que concordam; o ogol dá Shkëndija 1-1 Makedonija G.P.)
- Renova x Vardar (2019-02-24, rodada 20): fica Renova 4-0 Vardar (mando da RSSSF (rodada 20) e da matriz da Wikipédia, que concordam; o ogol dá Vardar 0-4 Renova)
- Belasica x AP Brera Strumica (2019-02-24, rodada 20): fica Belasica 0-1 AP Brera Strumica (mando da RSSSF (rodada 20) e da matriz da Wikipédia, que concordam; o ogol dá AP Brera Strumica 1-0 Belasica)
- Shkupi x Pobeda (2019-02-24, rodada 20): fica Shkupi 3-0 Pobeda (mando da RSSSF (rodada 20) e da matriz da Wikipédia, que concordam; o ogol dá Pobeda 0-3 Shkupi)
- Rabotnički x Sileks (2019-02-24, rodada 20): fica Rabotnički 1-1 Sileks (mando da RSSSF (rodada 20) e da matriz da Wikipédia, que concordam; o ogol dá Sileks 1-1 Rabotnički)
- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Pobeda x Belasica, ogol 2019-02-17, RSSSF 2019-04-14)
- placar diferente na matriz da Wikipédia — Renova x AP Brera Strumica: ogol 1-1, 1-1; Wikipédia 1-1, 2-2

### 2019/20

- temporada parada depois da 23ª rodada (de 36) pela covid-19 e encerrada em 04/06/2020, sem campeão (RSSSF) e sem rebaixamento; segundo a Wikipédia, a federação deu o título ao Vardar (12 títulos na Wikipédia, 11 na RSSSF); fica como na RSSSF (escopo A, Guilherme, 23/12/2026)
- 5 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Borec x Rabotnički, ogol 2019-09-22, RSSSF 2019-09-21)
- placar diferente na matriz da Wikipédia — AP Brera Strumica x Makedonija G.P.: ogol 4-0; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Borec x Renova: ogol 1-0; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Shkëndija x AP Brera Strumica: ogol 0-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Shkëndija x Rabotnički: ogol 0-1, 3-0; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Shkupi x Rabotnički: ogol 2-0; Wikipédia 2-0, 0-1
- placar diferente na matriz da Wikipédia — Shkupi x Renova: ogol 2-2, 2-3; Wikipédia 2-1, 2-3

### 2020/21

- sem ocorrências

### 2021/22

- Renova x Pelister (2022-03-14): fica 0-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-0, que fecha pior com as tabelas
- 6 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Makedonija G.P. x Rabotnički, ogol 2022-04-17, RSSSF 2022-04-16)
- placar diferente na matriz da Wikipédia — Pelister x Bregalnica Štip: ogol 0-3, 2-0; Wikipédia 0-3, 1-0

### 2022/23

- 22 jogos do Renova no calendário do ogol ("ANU") ficam fora: desistiu antes do início da temporada, por problemas financeiros (RSSSF, nmkd2023.html: "Renova withdrew before the start of the season for financial reasons"); a liga ficou com 11 clubes
- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Rabotnički x Bregalnica Štip, ogol 2023-02-26, RSSSF 2023-02-25)

### 2023/24

- 6 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Shkupi x Makedonija G.P., ogol 2024-04-13, RSSSF 2024-04-14)

### 2024/25

- Voska Sport x Vardar (2025-04-19): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Gostivari x Rabotnički (2025-04-27): DA no ogol; fica 0-3 pela matriz da Wikipédia
- AP Brera Strumica x Voska Sport (2025-04-28): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Gostivari x Pelister (2025-05-04): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Voska Sport x Tikvesh (2025-05-04): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Sileks x Gostivari (2025-05-07): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Pelister x Voska Sport (2025-05-07): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Besa Dobërdoll x Voska Sport (2025-05-11): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Gostivari x Shkëndija (2025-05-11): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Vardar x Gostivari (2025-05-18): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Voska Sport x Shkupi (2025-05-18): ANU no ogol; fica 0-3 pela matriz da Wikipédia
- Tikvesh x Vardar (2024-09-22): fica 0-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-1, que fecha pior com as tabelas
- 6 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Besa Dobërdoll x AP Brera Strumica, ogol 2025-05-04, RSSSF 2025-05-03)
- Gostivari não está na temporada seguinte, mas não caiu: abandonou o campeonato depois de deixar o campo, com 18 pontos descontados, e foi banido da temporada 2025/26 (RSSSF, nmkd2025.html: "withdrew after walking off ... they are banned from the 2025/26 season and will have to restart at the lowest league level in 2026/27")
- Voska Sport não está na temporada seguinte, mas não caiu: abandonou o campeonato depois de deixar o campo, com 18 pontos descontados, e foi banido da temporada 2025/26 (RSSSF, nmkd2025.html: "withdrew after walking off ... they are banned from the 2025/26 season and will have to restart at the lowest league level in 2026/27")

### 2025/26

- a liga de 2026/27 tem 10 clubes: caíram o 10º, o 11º e o 12º (Makedonija G.P., Rabotnički e Shkupi) e os dois que perderam a barragem (Pelister e AP Brera Strumica; RSSSF, nmkd2026.html: "AP Brera (Strumica) and Pelister (Bitola) relegated")
- Shkupi x Sileks (2025-08-17): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Rabotnički x Tikvesh (2025-10-26, rodada 12): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- placar diferente na matriz da Wikipédia — Arsimi x Bashkimi: ogol 1-1, 4-2; Wikipédia 4-2, 0-0
- placar diferente na matriz da Wikipédia — AP Brera Strumica x Rabotnički: ogol 2-2, 3-4; Wikipédia 3-4, 0-0
- placar diferente na matriz da Wikipédia — Makedonija G.P. x Tikvesh: ogol 0-1, 1-4; Wikipédia 0-1, 0-0
- tabela da Wikipédia x jogos — Pelister tabela [33, 10, 10, 13, 40, 42, 40] jogos [33, 10, 10, 13, 41, 42, 40] (a tabela da RSSSF fecha com os jogos)

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_mkd.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (47 artigos): a Akademija Pandev com o AP Brera Strumica; o FCU 55 com o Cementarnica 55; o Rabotnički Kometal com o Rabotnički; o Teteks 1953, o Tikveš 1930 e o Makedonija GP 1932 com os de antes; a Euromilk com o Gorno Lisiče. Ficam separados o Pobeda (1941–2010) e o Pobeda (2010), o Bashkimi (1947–2008) e o Bashkimi 1947, o Bregalnica Štip e o Bregalnica Delčevo, o Sloga Jugomagnat e o Shkupi, o Milano e o Kumanovo. O clube antigo dos dois artigos de mesmo nome leva o ano da fundação: "Pobeda (1941)" e "Bashkimi (1947)". Vardar, Pelister, Rabotnički e Teteks têm a mesma chave do clubes_yug.py.
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes curtos das rodadas da RSSSF ("Rabotnicki K", "Sloga Jugom.", "Bregalnica D") entre os clubes da temporada (`nome_rs_curto`). O ogol põe o Milano de 2007/08 a 2009/10 na página do FK Kumanovo: corrigido pela temporada (`OGOL_CLUBE_ERRADO`). O ogol usa um código só para os dois Pobeda e os dois Bashkimi: o cadastro separa pela temporada (`por_temporada`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Datas e rodadas de 1992/93 a 1996/97:** o ogol vem vazio, a RSSSF só tem a tabela final e a Wikipédia só a matriz. Em 1997/98, a RSSSF dá a data de 12 das 26 rodadas; em 2002/03, as rodadas 23 a 25 vêm com data fora da sequência (antes da 22ª) e ficam sem data. Hora só nos jogos do ogol.
- **Autores dos gols:** a RSSSF só os tem de 2000/01 a 2014/15 (em 2013/14 e 2014/15, em parte); a ESPN e o football-data não têm a liga. Sem cartões.
- **1993/94, 1995/96 e 1997/98:** a matriz não fecha com as tabelas em alguns clubes (um gol, ou empates e vitórias em 1995/96), sem 3ª fonte jogo a jogo: ficam os números publicados.
