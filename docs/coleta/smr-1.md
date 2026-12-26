# Campeonato Samarinês — coleta de dados

Gerado por `python coleta/smr-1/importar.py`. Pacote em `data/coleta/smr-1/pacote/`.

**Edições:** 41, de 1985/86 a 2025/26: os 41 títulos da lista de campeões da RSSSF (sanmchamp.html; opção A e identidade 1, Guilherme, 23/12/2026), cada um com as fases que decidem o título: a liga única em 1985/86 e desde 2022/23 (o campeão é o 1º); a Serie A1 e o play-off do título de 1986/87 a 1995/96 (com os clubes da Serie A2 que o jogaram); os dois grupos e o play-off em eliminação dupla de 1996/97 a 2017/18; as três fases em 2018/19 e 2019/20 (2019/20 interrompida pela covid-19, com o Tre Fiori campeão declarado); a liga e o play-off em 2020/21 e 2021/22. Ficam de fora a tabela da Serie A2, o play-off do 2º lugar e da vaga europeia de 2022/23 a 2025/26 (como no mlt-1) e 2026/27. Nessas quatro edições o vice é o 2º da liga, e o vencedor do play-off do 2º lugar fica na observação da edição (PE-44, decisão do Guilherme, 24/12/2026).

**Total:** 6074 jogos (4559 com data, 1719 com hora, 5030 com rodada), 17878 gols (645 com o autor, da RSSSF), 19 clubes. Sem a ESPN e sem o football-data (não têm a liga samarinesa): sem cartões.

**Hora:** a hora local de San Marino (PE-T1), em 1719 jogos: a do ogol, que vem no horário de Brasília, passada para o fuso da liga (`coleta/comum-europa/fuso.py`). Jogos com a hora local noutro dia, que ficam sem hora (nas ocorrências da temporada): 1.

**Fontes:**
- RSSSF: a página de cada temporada (tabless/sanm86.html a sanm09.html, com sanm00 = 1999/2000, e sanm2010.html a sanm2026.html), lida por `coleta/smr-1/rsssf_smr.py`: as tabelas de cada fase e grupo, os jogos rodada a rodada (de 1995/96 a 2024/25, menos 2010/11, 2011/12 e 2025/26, que só têm as tabelas; as datas desde 1999/2000), os W.O. ("awd", com o placar de campo), o play-off de todas as temporadas e os autores dos gols (quase só 2004/05); a lista de campeões (sanmchamp.html). Páginas em ASCII ou cp1252;
- Wikipédia (en): a matriz de resultados (de 1985/86, 1986/87, 1990/91 a 2018/19 e desde 2020/21; 2012/13 com 150 dos 154 jogos; 1987/88 a 1989/90 e 2019/20 sem matriz), as tabelas (ordem oficial, punições, notas) e o play-off (listas, modelos OneLegResult e fichas football box, que dão a data, o estádio e o árbitro);
- ogol (zerozero, "liga-sao-marino"): a data, a hora (a do ogol vem no horário de Brasília e vai para a hora local de San Marino) e a rodada em 2008/09 (só a fase de grupos), 2012/13 e desde 2018/19, pelo id de cada edição (`OGOL_ID` em edicoes.py; as edições de 1985/86 a 2007/08, 2009/10 a 2011/12 e 2013/14 a 2017/18 vêm vazias, os ids 30555 a 30579 e 47195, 72143, 87866, 98209, 109210 e 125380); os jogos "ANU" e "ADI" (sem placar: a 2ª fase de 2019/20 e o returno de 2020/21, cancelados) ficam fora. Calendários em `data/cache/ogol-smr-1/`.

**Regras:** os jogos da fase de liga vêm das três fontes, casadas par a par (o par de mandante e visitante se enfrenta uma vez por fase; no turno único e nos jogos entre grupos, o par sem o mando). A base de cada fase é a fonte completa (o número de jogos das tabelas publicadas) que fecha melhor com as tabelas, no empate a RSSSF, depois o ogol, depois a matriz (a RSSSF em quase todas desde 1995/96; a matriz de 1985/86 a 1994/95, em 2010/11 e 2011/12; o ogol em 2025/26); as outras dão a data, a hora e a rodada, conferem o placar e completam os jogos que faltam. Placar diferente: fica o de outra fonte só quando fecha melhor com as tabelas publicadas (Wikipédia e RSSSF) e, no fim, só se a fase inteira fecha melhor (trava do isr-1). Par repetido na RSSSF com o mesmo mando: fica o mando da outra fonte que tem o par invertido, ou os dois jogos quando outra fonte também os repete (2008/09, 2012/13). Nos anos dos grupos (1996/97 a 2017/18), os jogos entre clubes de grupos diferentes ("intergirone") contam na tabela de cada grupo: ficam sem grupo, com a observação. Cada tabela publicada (Wikipédia e RSSSF) é comparada com a tabela calculada dos jogos; os jogos que não fecham com as duas tabelas, iguais entre si (1985/86, 1986/87 e 1992/93, só com a matriz), deixam na classificação final os números publicados (observação na linha). Ordem dos empatados: a da Wikipédia, ou a da RSSSF quando ela mostra o confronto direto e a Wikipédia não o segue. O play-off é o da RSSSF, conferido com a Wikipédia e o ogol (o ogol só casa pelo mesmo placar). Classificação final (D-02): o campeão e o vice pela final, depois os do play-off pela fase alcançada (as disputas do 3º, 5º e 7º lugar dão a ordem), depois a última fase de liga; os números somam todos os jogos (a liga e o play-off). Rebaixado = clube que não está na Serie A1 seguinte (até 1995/96; D-18, `NAO_REBAIXADOS`); desde 1996/97 não há rebaixamento (liga única). Pontos: 2 por vitória até 1994/95, 3 desde 1995/96.

**Formatos:** 1985/86, 17 clubes em turno único. 1986/87, a Serie A1 de 9 clubes em turno e returno e o play-off dos 4 primeiros (semifinais e final). 1987/88 a 1995/96, a Serie A1 de 10 clubes em turno e returno e o play-off do título em eliminação dupla, com os 4 primeiros da A1 e os promovidos ou o campeão da Serie A2. 1996/97 a 2017/18, liga única de 14 a 16 clubes em dois grupos (turno e returno no grupo e turno único contra o outro grupo) e o play-off em eliminação dupla dos 3 primeiros de cada grupo. 2018/19 e 2019/20, três fases: dois grupos em turno único, depois dois grupos pelo desempenho (o grupo 1, do título, e o grupo 2) e o play-off (2018/19: quartas, semifinais, disputa do 3º lugar, final e os jogos do 5º ao 8º lugar; 2019/20 cancelado). 2020/21 e 2021/22, a liga (turno único e turno e returno) e o play-off (fase preliminar, quartas, semifinais, disputa do 3º lugar, final). Desde 2022/23, a liga em turno e returno (15 e 16 clubes).

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 49 tabelas, confronto direto em 17).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1985/86 | 17 | 136 | 363 | 0 | 0 / 2 | Faetano | — |
| 1986/87 | 9 | 75 | 212 | 0 | 0 / 2 | La Fiorita | Tre Penne -1 ponto |
| 1987/88 | 12 | 10 | 32 | 0 | 0 / 0 | Tre Fiori | — |
| 1988/89 | 12 | 10 | 15 | 0 | 0 / 0 | Domagnano | — |
| 1989/90 | 12 | 10 | 25 | 0 | 0 / 0 | La Fiorita | — |
| 1990/91 | 11 | 98 | 297 | 0 | 2 / 0 | Faetano | — |
| 1991/92 | 11 | 98 | 265 | 6 | 2 / 0 | Fiorentino | — |
| 1992/93 | 11 | 98 | 277 | 0 | 0 / 2 | Tre Fiori | — |
| 1993/94 | 11 | 98 | 256 | 0 | 2 / 0 | Tre Fiori | — |
| 1994/95 | 11 | 98 | 258 | 0 | 2 / 0 | Tre Fiori | — |
| 1995/96 | 11 | 98 | 261 | 0 | 2 / 0 | Libertas | — |
| 1996/97 | 16 | 186 | 527 | 3 | 4 / 0 | Folgore Falciano | — |
| 1997/98 | 16 | 186 | 577 | 0 | 4 / 0 | Folgore Falciano | — |
| 1998/99 | 16 | 186 | 614 | 0 | 3 / 1 | Faetano | — |
| 1999/00 | 16 | 186 | 614 | 0 | 4 / 0 | Folgore Falciano | — |
| 2000/01 | 15 | 164 | 508 | 0 | 4 / 0 | Cosmos (San Marino) | — |
| 2001/02 | 15 | 164 | 478 | 26 | 4 / 0 | Domagnano | — |
| 2002/03 | 15 | 164 | 483 | 0 | 4 / 0 | Domagnano | — |
| 2003/04 | 15 | 164 | 498 | 40 | 4 / 0 | Pennarossa | — |
| 2004/05 | 15 | 164 | 534 | 499 | 4 / 0 | Domagnano | — |
| 2005/06 | 15 | 164 | 473 | 1 | 4 / 0 | Murata | — |
| 2006/07 | 15 | 164 | 547 | 31 | 4 / 0 | Murata | — |
| 2007/08 | 15 | 164 | 510 | 21 | 2 / 2 | Murata | — |
| 2008/09 | 15 | 164 | 512 | 0 | 4 / 0 | Tre Fiori | — |
| 2009/10 | 15 | 164 | 459 | 3 | 4 / 0 | Tre Fiori | — |
| 2010/11 | 15 | 164 | 467 | 0 | 4 / 0 | Tre Fiori | — |
| 2011/12 | 15 | 164 | 454 | 0 | 4 / 0 | Tre Penne | — |
| 2012/13 | 15 | 164 | 422 | 15 | 4 / 0 | Tre Penne | — |
| 2013/14 | 15 | 164 | 454 | 0 | 4 / 0 | La Fiorita | — |
| 2014/15 | 15 | 164 | 451 | 0 | 4 / 0 | Folgore Falciano | — |
| 2015/16 | 15 | 164 | 515 | 0 | 4 / 0 | Tre Penne | — |
| 2016/17 | 15 | 164 | 506 | 0 | 4 / 0 | La Fiorita | — |
| 2017/18 | 15 | 164 | 531 | 0 | 4 / 0 | La Fiorita | — |
| 2018/19 | 15 | 165 | 526 | 0 | 8 / 0 | Tre Penne | — |
| 2019/20 | 15 | 105 | 333 | 0 | 8 / 0 | Tre Fiori | — |
| 2020/21 | 15 | 117 | 319 | 0 | 2 / 0 | Folgore Falciano | — |
| 2021/22 | 15 | 232 | 567 | 0 | 2 / 0 | La Fiorita | — |
| 2022/23 | 15 | 210 | 629 | 0 | 2 / 0 | Tre Penne | — |
| 2023/24 | 16 | 240 | 753 | 0 | 2 / 0 | Virtus | — |
| 2024/25 | 16 | 240 | 680 | 0 | 2 / 0 | Virtus | — |
| 2025/26 | 16 | 240 | 676 | 0 | 2 / 0 | Tre Fiori | La Fiorita -5 pontos; Murata -9 pontos |

## Conferência e ocorrências, temporada a temporada

### 1985/86

- Cosmos x San Giovanni (1985-10-05): fica 1-2 (placar da matriz da Wikipédia; a RSSSF 0-2)
- Liga: base matriz da Wikipédia (136 jogos para 136 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 8 jogos, distância 2380; matriz da Wikipédia 136 jogos, distância 240); placares diferentes da base: RSSSF 1
- Liga: mando ao contrário da base (matriz da Wikipédia) em 5 jogos da RSSSF (fica o da base)
- os jogos não fecham com as tabelas publicadas (a da Wikipédia e a da RSSSF, iguais entre si) em 12 clubes: a classificação final fica com os números publicados da fase de liga, mais os do play-off (observação na linha)
- tabela da Wikipédia x jogos — Faetano tabela [16, 10, 6, 0, 48, 15, 26] jogos [16, 9, 6, 1, 44, 19, 24]
- tabela da Wikipédia x jogos — San Giovanni tabela [16, 10, 5, 1, 20, 5, 25] jogos [16, 10, 5, 1, 22, 6, 25]
- tabela da Wikipédia x jogos — La Fiorita tabela [16, 10, 4, 2, 34, 9, 24] jogos [16, 10, 5, 1, 35, 8, 25]
- tabela da Wikipédia x jogos — Fiorentino tabela [16, 10, 3, 3, 27, 12, 23] jogos [16, 9, 4, 3, 26, 13, 22]
- tabela da Wikipédia x jogos — Cailungo tabela [16, 7, 5, 4, 34, 22, 19] jogos [16, 5, 8, 3, 18, 17, 18]
- tabela da Wikipédia x jogos — Libertas tabela [16, 5, 9, 2, 20, 17, 19] jogos [16, 7, 5, 4, 34, 22, 19]
- tabela da Wikipédia x jogos — Murata tabela [16, 7, 2, 7, 18, 21, 16] jogos [16, 7, 2, 7, 18, 23, 16]
- tabela da Wikipédia x jogos — Folgore Falciano tabela [16, 4, 6, 6, 20, 25, 14] jogos [16, 4, 6, 6, 12, 19, 14]
- tabela da RSSSF x jogos — Faetano tabela [16, 10, 6, 0, 48, 15, 26] jogos [16, 9, 6, 1, 44, 19, 24]
- tabela da RSSSF x jogos — San Giovanni tabela [16, 10, 5, 1, 20, 5, 25] jogos [16, 10, 5, 1, 22, 6, 25]
- tabela da RSSSF x jogos — La Fiorita tabela [16, 10, 4, 2, 34, 9, 24] jogos [16, 10, 5, 1, 35, 8, 25]
- tabela da RSSSF x jogos — Fiorentino tabela [16, 10, 3, 3, 27, 12, 23] jogos [16, 9, 4, 3, 26, 13, 22]
- tabela da RSSSF x jogos — Cailungo tabela [16, 7, 5, 4, 34, 22, 19] jogos [16, 5, 8, 3, 18, 17, 18]
- tabela da RSSSF x jogos — Libertas tabela [16, 5, 9, 2, 20, 17, 19] jogos [16, 7, 5, 4, 34, 22, 19]
- tabela da RSSSF x jogos — Murata tabela [16, 7, 2, 7, 18, 21, 16] jogos [16, 7, 2, 7, 18, 23, 16]
- tabela da RSSSF x jogos — Folgore Falciano tabela [16, 4, 6, 6, 20, 25, 14] jogos [16, 4, 6, 6, 12, 19, 14]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 7 posições (ex.: ['Faetano', 'La Fiorita'])
- rebaixados para a Serie A2 (não estão na Serie A1 de 1986/87): Aurora, Cosmos, Domagnano, Folgore Falciano, Juvenes, Pennarossa, Tre Fiori, Virtus
- artilheiro Teodoro Bernardini: sem o clube (nenhuma fonte dá um clube da temporada)

### 1986/87

- Fase regular: base matriz da Wikipédia (72 jogos para 72 das tabelas; cada fonte sozinha contra as tabelas publicadas: matriz da Wikipédia 72 jogos, distância 44)
- play-off: 3 jogos da RSSSF; 2 conferidos com a Wikipédia
- a tabela da Wikipédia não fecha sozinha: 211 gols pró e 209 contra, 46 vitórias e 46 derrotas
- a tabela da RSSSF não fecha sozinha: 211 gols pró e 209 contra, 46 vitórias e 46 derrotas
- os jogos não fecham com as tabelas publicadas (a da Wikipédia e a da RSSSF, iguais entre si) em 9 clubes: a classificação final fica com os números publicados da fase de liga, mais os do play-off (observação na linha)
- tabela da Wikipédia x jogos — Faetano tabela [16, 9, 6, 1, 33, 12, 24] jogos [16, 9, 5, 2, 33, 12, 23]
- tabela da Wikipédia x jogos — Fiorentino tabela [16, 8, 5, 3, 35, 19, 21] jogos [16, 8, 6, 2, 34, 18, 22]
- tabela da Wikipédia x jogos — La Fiorita tabela [16, 7, 6, 3, 21, 12, 20] jogos [16, 6, 7, 3, 20, 12, 19]
- tabela da Wikipédia x jogos — Dogana tabela [16, 6, 7, 3, 27, 19, 19] jogos [16, 6, 7, 3, 27, 18, 19]
- tabela da Wikipédia x jogos — Murata tabela [16, 5, 6, 5, 23, 24, 16] jogos [16, 5, 7, 4, 23, 23, 17]
- tabela da Wikipédia x jogos — Libertas tabela [16, 3, 8, 5, 20, 24, 14] jogos [16, 3, 8, 5, 19, 24, 14]
- tabela da Wikipédia x jogos — Cailungo tabela [16, 3, 5, 8, 17, 28, 11] jogos [16, 3, 5, 8, 16, 28, 11]
- tabela da Wikipédia x jogos — San Giovanni tabela [16, 3, 5, 8, 16, 24, 11] jogos [16, 3, 5, 8, 15, 23, 11]
- tabela da RSSSF x jogos — Faetano tabela [16, 9, 6, 1, 33, 12, 24] jogos [16, 9, 5, 2, 33, 12, 23]
- tabela da RSSSF x jogos — Fiorentino tabela [16, 8, 5, 3, 35, 19, 21] jogos [16, 8, 6, 2, 34, 18, 22]
- tabela da RSSSF x jogos — La Fiorita tabela [16, 7, 6, 3, 21, 12, 20] jogos [16, 6, 7, 3, 20, 12, 19]
- tabela da RSSSF x jogos — Dogana tabela [16, 6, 7, 3, 27, 19, 19] jogos [16, 6, 7, 3, 27, 18, 19]
- tabela da RSSSF x jogos — Murata tabela [16, 5, 6, 5, 23, 24, 16] jogos [16, 5, 7, 4, 23, 23, 17]
- tabela da RSSSF x jogos — Libertas tabela [16, 3, 8, 5, 20, 24, 14] jogos [16, 3, 8, 5, 19, 24, 14]
- tabela da RSSSF x jogos — Cailungo tabela [16, 3, 5, 8, 17, 28, 11] jogos [16, 3, 5, 8, 16, 28, 11]
- tabela da RSSSF x jogos — San Giovanni tabela [16, 3, 5, 8, 16, 24, 11] jogos [16, 3, 5, 8, 15, 23, 11]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['La Fiorita', 'Dogana'])
- rebaixados para a Serie A2 (não estão na Serie A1 de 1987/88): San Giovanni, Tre Penne

### 1987/88

- play-off: 10 jogos da RSSSF; 6 conferidos com a Wikipédia
- a tabela da Wikipédia não fecha sozinha: 245 gols pró e 242 contra, 62 vitórias e 63 derrotas
- a tabela da RSSSF não fecha sozinha: 245 gols pró e 242 contra, 62 vitórias e 63 derrotas
- tabela sem os jogos (nenhuma fonte os tem): a da RSSSF e a da Wikipédia iguais
- a final na lista de campeões da RSSSF ("1987/88 SP Tre Fiori (Fiorentino)         3-3 SS Virtus (Acquaviva)          [aet, 6-5 pen]") difere da página da temporada (3-3, 3-2 nos pênaltis); fica a página da temporada
- rebaixados para a Serie A2 (não estão na Serie A1 de 1988/89): Cailungo, Murata

### 1988/89

- Eliminatória: Faetano x Domagnano: RSSSF 0-0, Wikipédia 0-1 (fica a RSSSF)
- Eliminatória: Domagnano x Murata: RSSSF 0-0, Wikipédia 2-0 (fica a RSSSF)
- play-off: 10 jogos da RSSSF; 7 conferidos com a Wikipédia
- a tabela da Wikipédia não fecha sozinha: 212 gols pró e 204 contra, 61 vitórias e 57 derrotas
- a tabela da RSSSF não fecha sozinha: 212 gols pró e 204 contra, 61 vitórias e 57 derrotas
- tabela sem os jogos (nenhuma fonte os tem): a da RSSSF e a da Wikipédia iguais
- rebaixados para a Serie A2 (não estão na Serie A1 de 1989/90): Fiorentino, San Giovanni

### 1989/90

- play-off: 10 jogos da RSSSF; 7 conferidos com a Wikipédia
- a tabela da Wikipédia não fecha sozinha: 263 gols pró e 277 contra, 60 vitórias e 64 derrotas
- a tabela da RSSSF não fecha sozinha: 263 gols pró e 277 contra, 60 vitórias e 64 derrotas
- tabela sem os jogos (nenhuma fonte os tem): a da RSSSF e a da Wikipédia iguais
- rebaixados para a Serie A2 (não estão na Serie A1 de 1990/91): Cailungo, Dogana

### 1990/91

- Fase regular: base matriz da Wikipédia (90 jogos para 90 das tabelas; cada fonte sozinha contra as tabelas publicadas: matriz da Wikipédia 90 jogos, distância 0)
- play-off: 8 jogos da RSSSF; 8 conferidos com a Wikipédia
- rebaixados para a Serie A2 (não estão na Serie A1 de 1991/92): La Fiorita, Virtus

### 1991/92

- Fase regular: base matriz da Wikipédia (90 jogos para 90 das tabelas; cada fonte sozinha contra as tabelas publicadas: matriz da Wikipédia 90 jogos, distância 0)
- play-off: 8 jogos da RSSSF; 5 conferidos com a Wikipédia
- rebaixados para a Serie A2 (não estão na Serie A1 de 1992/93): Cosmos, Folgore Falciano

### 1992/93

- Fase regular: base matriz da Wikipédia (90 jogos para 90 das tabelas; cada fonte sozinha contra as tabelas publicadas: matriz da Wikipédia 90 jogos, distância 50)
- play-off: 8 jogos da RSSSF; 6 conferidos com a Wikipédia
- a tabela da Wikipédia não fecha sozinha: 252 gols pró e 239 contra, 64 vitórias e 64 derrotas
- a tabela da RSSSF não fecha sozinha: 252 gols pró e 239 contra, 64 vitórias e 64 derrotas
- os jogos não fecham com as tabelas publicadas (a da Wikipédia e a da RSSSF, iguais entre si) em 5 clubes: a classificação final fica com os números publicados da fase de liga, mais os do play-off (observação na linha)
- tabela da Wikipédia x jogos — Domagnano tabela [18, 9, 6, 3, 23, 13, 24] jogos [18, 9, 6, 3, 20, 13, 24]
- tabela da Wikipédia x jogos — Fiorentino tabela [18, 6, 7, 5, 25, 26, 19] jogos [18, 6, 7, 5, 25, 23, 19]
- tabela da Wikipédia x jogos — Murata tabela [18, 3, 10, 5, 13, 24, 16] jogos [18, 3, 10, 5, 13, 21, 16]
- tabela da Wikipédia x jogos — Juvenes tabela [18, 5, 3, 10, 22, 13, 13] jogos [18, 5, 3, 10, 18, 22, 13]
- tabela da Wikipédia x jogos — Tre Penne tabela [18, 3, 4, 11, 27, 41, 10] jogos [18, 3, 4, 11, 24, 41, 10]
- tabela da RSSSF x jogos — Domagnano tabela [18, 9, 6, 3, 23, 13, 24] jogos [18, 9, 6, 3, 20, 13, 24]
- tabela da RSSSF x jogos — Fiorentino tabela [18, 6, 7, 5, 25, 26, 19] jogos [18, 6, 7, 5, 25, 23, 19]
- tabela da RSSSF x jogos — Murata tabela [18, 3, 10, 5, 13, 24, 16] jogos [18, 3, 10, 5, 13, 21, 16]
- tabela da RSSSF x jogos — Juvenes tabela [18, 5, 3, 10, 22, 13, 13] jogos [18, 5, 3, 10, 18, 22, 13]
- tabela da RSSSF x jogos — Tre Penne tabela [18, 3, 4, 11, 27, 41, 10] jogos [18, 3, 4, 11, 24, 41, 10]
- rebaixados para a Serie A2 (não estão na Serie A1 de 1993/94): Tre Penne, Virtus

### 1993/94

- Fase regular: base matriz da Wikipédia (90 jogos para 90 das tabelas; cada fonte sozinha contra as tabelas publicadas: matriz da Wikipédia 90 jogos, distância 0)
- Eliminatória: La Fiorita x Faetano: RSSSF 3-3, Wikipédia 2-1 (fica a RSSSF)
- play-off: 8 jogos da RSSSF; 5 conferidos com a Wikipédia
- rebaixados para a Serie A2 (não estão na Serie A1 de 1994/95): Fiorentino, Folgore Falciano

### 1994/95

- Fase regular: base matriz da Wikipédia (90 jogos para 90 das tabelas; cada fonte sozinha contra as tabelas publicadas: matriz da Wikipédia 90 jogos, distância 0)
- Eliminatória: Tre Fiori x La Fiorita: RSSSF 0-0, Wikipédia 1-0 (fica a RSSSF)
- play-off: 8 jogos da RSSSF; 7 conferidos com a Wikipédia
- rebaixados para a Serie A2 (não estão na Serie A1 de 1995/96): Juvenes, Libertas

### 1995/96

- Cailungo x Domagnano (sem data): fica 1-3 (placar da RSSSF; a matriz da Wikipédia 2-2)
- Domagnano x Cailungo (sem data): fica 2-2 (placar da RSSSF; a matriz da Wikipédia 3-1)
- Fase regular: base RSSSF (90 jogos para 90 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 90 jogos, distância 0; matriz da Wikipédia 90 jogos, distância 0); placares diferentes da base: matriz da Wikipédia 2
- Eliminatória: Libertas x La Fiorita: RSSSF 2-2, Wikipédia 4-3 (fica a RSSSF)
- play-off: 8 jogos da RSSSF; 7 conferidos com a Wikipédia

### 1996/97

- Tre Penne 3-0 Dogana: o par aparece duas vezes na RSSSF e falta o par invertido; fica Dogana 0-3 Tre Penne, o mando da matriz da Wikipédia
- Faetano 4-1 San Giovanni: o par aparece duas vezes na RSSSF e falta o par invertido; fica San Giovanni 1-4 Faetano, o mando da matriz da Wikipédia
- San Giovanni 0-5 Virtus: o par aparece duas vezes na RSSSF e falta o par invertido; fica Virtus 5-0 San Giovanni, o mando da matriz da Wikipédia
- Tre Penne 1-0 Tre Fiori: o par aparece duas vezes na RSSSF e falta o par invertido; fica Tre Fiori 0-1 Tre Penne, o mando da matriz da Wikipédia
- Fase de grupos: base RSSSF (176 jogos para 176 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 176 jogos, distância 0; matriz da Wikipédia 176 jogos, distância 0)
- Eliminatória: Faetano x Folgore Falciano: RSSSF 2-2, Wikipédia 0-2 (fica a RSSSF)
- play-off: 10 jogos da RSSSF; 7 conferidos com a Wikipédia

### 1997/98

- Tre Fiori 3-2 Juvenes: o par aparece duas vezes na RSSSF e falta o par invertido; fica Juvenes 2-3 Tre Fiori, o mando da matriz da Wikipédia
- Pennarossa 0-0 Juvenes: o par aparece duas vezes na RSSSF e falta o par invertido; fica Juvenes 0-0 Pennarossa, o mando da matriz da Wikipédia
- Juvenes 0-1 Faetano: o par aparece duas vezes na RSSSF e falta o par invertido; fica Faetano 1-0 Juvenes, o mando da matriz da Wikipédia
- Murata 6-1 Pennarossa: o par aparece duas vezes na RSSSF e falta o par invertido; fica Pennarossa 1-6 Murata, o mando da matriz da Wikipédia
- Fiorentino x Cosmos (sem data): fica 1-1 (placar da RSSSF; a matriz da Wikipédia 0-0)
- Fiorentino x Dogana (sem data): fica 2-2 (placar da RSSSF; a matriz da Wikipédia 6-1)
- Fiorentino x Domagnano (sem data): fica 4-1 (placar da RSSSF; a matriz da Wikipédia 7-1)
- Fiorentino x La Fiorita (sem data): fica 1-0 (placar da RSSSF; a matriz da Wikipédia 2-0)
- Fiorentino x Libertas (sem data): fica 2-0 (placar da RSSSF; a matriz da Wikipédia 0-2)
- Fase de grupos: base RSSSF (176 jogos para 176 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 176 jogos, distância 0; matriz da Wikipédia 176 jogos, distância 52); placares diferentes da base: matriz da Wikipédia 5
- Fase de grupos: mando ao contrário da base (RSSSF) em 4 jogos da matriz da Wikipédia (fica o da base)
- play-off: 10 jogos da RSSSF; 9 conferidos com a Wikipédia

### 1998/99

- Domagnano x La Fiorita (1999-03-21): fica 3-1 (placar da RSSSF; a matriz da Wikipédia 2-1)
- Fase de grupos: base RSSSF (176 jogos para 176 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 176 jogos, distância 1; matriz da Wikipédia 176 jogos, distância 5); placares diferentes da base: matriz da Wikipédia 1
- Fase de grupos: mando ao contrário da base (RSSSF) em 2 jogos da matriz da Wikipédia (fica o da base)
- play-off: 10 jogos da RSSSF; 8 conferidos com a Wikipédia
- tabela (grupo A) da RSSSF x jogos — San Giovanni tabela [22, 3, 6, 12, 21, 47, 15] jogos [22, 3, 6, 13, 21, 47, 15] (a tabela da Wikipédia fecha com os jogos)
- artilheiro Renzi: a fonte dá só o sobrenome (RSSSF (sanm99.html, Topscorer))
- artilheiro: a RSSSF dá o de cada grupo (Gualtieri, Pennarossa, 21 gols, no grupo A; Renzi, Tre Penne, 22, no B); fica o de mais gols

### 1999/00

- Cailungo 3-1 Virtus: o par aparece duas vezes na RSSSF e falta o par invertido; fica Virtus 1-3 Cailungo, o mando da matriz da Wikipédia
- Fase de grupos: base RSSSF (176 jogos para 176 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 176 jogos, distância 0; matriz da Wikipédia 176 jogos, distância 0)
- play-off: 10 jogos da RSSSF; 7 conferidos com a Wikipédia
- Dogana não está na temporada seguinte, mas não caiu: fusão: o GS Dogana e o SS Juvenes se fundiram em 2000 no AC Juvenes/Dogana (artigo "AC Juvenes/Dogana" da Wikipédia; a RSSSF dá o Juvenes/Dogana desde 2000/01); fica separado pela exceção à identidade 1 (Guilherme, 23/12/2026)
- Juvenes não está na temporada seguinte, mas não caiu: fusão: o SS Juvenes e o GS Dogana se fundiram em 2000 no AC Juvenes/Dogana (artigo "AC Juvenes/Dogana" da Wikipédia; a RSSSF dá o Juvenes/Dogana desde 2000/01); fica separado pela exceção à identidade 1 (Guilherme, 23/12/2026)

### 2000/01

- Fase de grupos: base RSSSF (154 jogos para 154 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 154 jogos, distância 0; matriz da Wikipédia 154 jogos, distância 0)
- play-off: 10 jogos da RSSSF; 10 conferidos com a Wikipédia

### 2001/02

- Fase de grupos: base RSSSF (154 jogos para 154 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 154 jogos, distância 0; matriz da Wikipédia 154 jogos, distância 0)
- play-off: 10 jogos da RSSSF; 10 conferidos com a Wikipédia

### 2002/03

- Fase de grupos: base RSSSF (154 jogos para 154 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 154 jogos, distância 0; matriz da Wikipédia 154 jogos, distância 0)
- play-off: 10 jogos da RSSSF; 10 conferidos com a Wikipédia

### 2003/04

- Fase de grupos: base RSSSF (154 jogos para 154 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 154 jogos, distância 0; matriz da Wikipédia 154 jogos, distância 0)
- play-off: 10 jogos da RSSSF; 10 conferidos com a Wikipédia

### 2004/05

- Fase de grupos: base RSSSF (154 jogos para 154 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 154 jogos, distância 0; matriz da Wikipédia 154 jogos, distância 0)
- play-off: 10 jogos da RSSSF; 10 conferidos com a Wikipédia

### 2005/06

- Fase de grupos: base RSSSF (154 jogos para 154 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 154 jogos, distância 0; matriz da Wikipédia 154 jogos, distância 0)
- Fase de grupos: mando ao contrário da base (RSSSF) em 1 jogo da matriz da Wikipédia (fica o da base)
- Eliminatória: Pennarossa x Tre Penne: RSSSF 1-1, Wikipédia 2-3 (fica a RSSSF)
- Eliminatória: Tre Penne x Domagnano: RSSSF 1-1, Wikipédia 5-3 (fica a RSSSF)
- play-off: 10 jogos da RSSSF; 10 conferidos com a Wikipédia

### 2006/07

- Murata 4-0 Libertas: o par aparece duas vezes na RSSSF e falta o par invertido; fica Libertas 0-4 Murata, o mando da matriz da Wikipédia
- San Giovanni 2-1 Fiorentino: o par aparece duas vezes na RSSSF e falta o par invertido; fica Fiorentino 1-2 San Giovanni, o mando da matriz da Wikipédia
- Libertas x Murata (2007-04-05): fica 0-4 (placar da RSSSF; a matriz da Wikipédia 0-1)
- Murata x Libertas (2006-10-13): fica 1-0 (placar da RSSSF; a matriz da Wikipédia 4-0)
- Fase de grupos: base RSSSF (154 jogos para 154 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 154 jogos, distância 0; matriz da Wikipédia 154 jogos, distância 0); placares diferentes da base: matriz da Wikipédia 2
- play-off: 10 jogos da RSSSF; 10 conferidos com a Wikipédia

### 2007/08

- Fase de grupos: 28 jogos da matriz da Wikipédia sem par na base (RSSSF), fora (mando ou par trocado: La Fiorita 0-1 Tre Fiori, Pennarossa 0-1 La Fiorita, Virtus 2-1 Tre Fiori, Virtus 1-1 Pennarossa, Tre Penne 1-1 La Fiorita, Tre Penne 1-6 Virtus, ...)
- Fase de grupos: base RSSSF (154 jogos para 154 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 154 jogos, distância 6; matriz da Wikipédia 154 jogos, distância 1000); placares diferentes da base: matriz da Wikipédia 121
- Fase de grupos: mando ao contrário da base (RSSSF) em 24 jogos da matriz da Wikipédia (fica o da base)
- Eliminatória: La Fiorita x Juvenes/Dogana: RSSSF 0-0, Wikipédia 3-4 (fica a RSSSF)
- Eliminatória: Murata x Tre Fiori: pênaltis 4-1 na RSSSF e 6-3 na Wikipédia (fica a RSSSF)
- play-off: 10 jogos da RSSSF; 10 conferidos com a Wikipédia
- tabela (grupo A) da RSSSF x jogos — Tre Penne tabela [21, 13, 5, 3, 51, 22, 43] jogos [21, 13, 5, 3, 51, 22, 44] (a tabela da Wikipédia fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial (grupo A); o mais próximo (saldo) difere em 2 posições (ex.: ['Tre Fiori', 'Cailungo'])
- tabela (grupo B) da Wikipédia x jogos — San Giovanni tabela [17, 1, 2, 14, 15, 56, 5] jogos [20, 1, 2, 17, 15, 56, 5] (a tabela da RSSSF fecha com os jogos)

### 2008/09

- Cosmos x Cailungo: o par aparece duas vezes na RSSSF da fase de grupos, com o mesmo mando; ficam os dois jogos (o ogol também os dá assim)
- Fase de grupos: 1 jogo do ogol sem par na base (RSSSF), fora (mando ou par trocado: Tre Fiori 0-3 Tre Penne)
- Fase de grupos: 1 jogo da matriz da Wikipédia sem par na base (RSSSF), fora (mando ou par trocado: Cailungo 0-3 Cosmos)
- La Fiorita x Cailungo (2009-02-21): fica 0-1 (placar da RSSSF e da matriz da Wikipédia; o ogol 1-1)
- Juvenes/Dogana x Faetano (2008-11-28): fica 1-2 (placar da RSSSF e da matriz da Wikipédia; o ogol 0-2)
- Virtus x Tre Penne (2009-03-07): fica 1-2 (placar da RSSSF e da matriz da Wikipédia; o ogol 2-0)
- Fase de grupos: base RSSSF (154 jogos para 154 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 154 jogos, distância 0; ogol 154 jogos, distância 56; matriz da Wikipédia 154 jogos, distância 0); placares diferentes da base: ogol 3
- Eliminatória: Juvenes/Dogana x Tre Fiori: pênaltis 4-5 na RSSSF e 5-6 na Wikipédia (fica a RSSSF)
- play-off: 10 jogos da RSSSF; 10 conferidos com a Wikipédia

### 2009/10

- Fase de grupos: base RSSSF (154 jogos para 154 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 154 jogos, distância 0; matriz da Wikipédia 154 jogos, distância 0)
- play-off: 10 jogos da RSSSF; 10 conferidos com a Wikipédia

### 2010/11

- Fase de grupos: base matriz da Wikipédia (154 jogos para 154 das tabelas; cada fonte sozinha contra as tabelas publicadas: matriz da Wikipédia 154 jogos, distância 0)
- play-off: 10 jogos da RSSSF; 10 conferidos com a Wikipédia
- artilheiro: as fontes divergem e nenhuma versão tem duas fontes (fica sem artilheiro): Marco Fantini 12 (Wikipédia (2010–11 Campionato Sammarinese di Calcio) tabela Top scorers, Wikipédia (Campionato Sammarinese di Calcio, Top scorers)); José Hirsch 12 (Wikipédia (2010–11 Campionato Sammarinese di Calcio) tabela Top scorers, Wikipédia (Campionato Sammarinese di Calcio, Top scorers)); Alessandro Giunta 12 (Wikipédia (2010–11 Campionato Sammarinese di Calcio) tabela Top scorers, Wikipédia (Campionato Sammarinese di Calcio, Top scorers)); Francesco Viroli 12 (Wikipédia (2010–11 Campionato Sammarinese di Calcio) tabela Top scorers, Wikipédia (Campionato Sammarinese di Calcio, Top scorers)); Roberto Gatti 12 (Wikipédia (2010–11 Campionato Sammarinese di Calcio) tabela Top scorers, Wikipédia (Campionato Sammarinese di Calcio, Top scorers)); Alessandro Giunta 13 (Wikipédia (it) (Campionato sammarinese di calcio 2010-2011) ficha)

### 2011/12

- Fase de grupos: base matriz da Wikipédia (154 jogos para 154 das tabelas; cada fonte sozinha contra as tabelas publicadas: matriz da Wikipédia 154 jogos, distância 0)
- Eliminatória: Libertas x Tre Fiori: pênaltis 4-3 na RSSSF e 5-3 na Wikipédia (fica a RSSSF)
- play-off: 10 jogos da RSSSF; 10 conferidos com a Wikipédia
- artilheiro: Cristian Rubén Menin 12 (Wikipédia (2011–12 Campionato Sammarinese di Calcio) ficha, Wikipédia (it) (Campionato sammarinese di calcio 2011-2012) ficha, Wikipédia (it) (Campionato sammarinese di calcio 2011-2012) Classifica marcatori), com fontes de dois sites ou mais; ficam de fora: Cristian Rubén Menin 11 (Wikipédia (Campionato Sammarinese di Calcio, Top scorers)), uma fonte só (ou um site só); Simon Parma 11 (Wikipédia (Campionato Sammarinese di Calcio, Top scorers)), uma fonte só (ou um site só)

### 2012/13

- Tre Penne x San Giovanni: o par aparece duas vezes na RSSSF da fase de grupos, com o mesmo mando; ficam os dois jogos (o ogol também os dá assim)
- Tre Fiori x Virtus (2012-11-24): fica 4-2 (placar da RSSSF e da matriz da Wikipédia; o ogol 4-1)
- Tre Penne x Fiorentino (2013-04-06): fica 1-0 (placar da RSSSF e da matriz da Wikipédia; o ogol 2-0)
- Fase de grupos: base RSSSF (154 jogos para 154 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 154 jogos, distância 0; ogol 154 jogos, distância 8; matriz da Wikipédia 150 jogos, distância 68); placares diferentes da base: ogol 2
- Eliminatória: La Fiorita x Cosmos: pênaltis 5-4 na RSSSF e 6-5 na Wikipédia (fica a RSSSF)
- Eliminatória: La Fiorita x Murata: pênaltis 4-2 na RSSSF e 5-3 na Wikipédia (fica a RSSSF)
- Eliminatória: Libertas x La Fiorita: o ogol dá o mando ao contrário (fica a RSSSF)
- play-off: 10 jogos da RSSSF; 10 conferidos com a Wikipédia, 10 com o ogol (data e hora)
- artilheiro Alberto Cannini: as fontes de sites diferentes dão clubes diferentes em igual número (Juvenes/Dogana, Tre Fiori); fica Tre Fiori

### 2013/14

- Domagnano x San Giovanni (2014-02-01): fica 3-0 (placar da RSSSF; a matriz da Wikipédia 2-0)
- Faetano x Fiorentino (2014-03-16): fica 3-1 (placar da RSSSF; a matriz da Wikipédia 2-0)
- Fiorentino x Libertas (2013-10-26): fica 0-3 (placar da RSSSF; a matriz da Wikipédia 0-1)
- Tre Fiori x Domagnano (2014-03-16): fica 2-0 (placar da RSSSF; a matriz da Wikipédia 3-1)
- Fase de grupos: base RSSSF (154 jogos para 154 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 154 jogos, distância 0; matriz da Wikipédia 154 jogos, distância 24); placares diferentes da base: matriz da Wikipédia 4
- Eliminatória: Tre Penne x Folgore Falciano: pênaltis 3-4 na RSSSF e 4-5 na Wikipédia (fica a RSSSF)
- play-off: 10 jogos da RSSSF; 10 conferidos com a Wikipédia

### 2014/15

- Fase de grupos (grupo A): a ordem é a da RSSSF, que mostra o confronto direto dos empatados (a da Wikipédia troca Cailungo, Virtus)
- Fase de grupos: 1 jogo da matriz da Wikipédia sem par na base (RSSSF), fora (mando ou par trocado: Virtus 1-3 Tre Penne)
- Virtus x Tre Penne (2015-02-07): fica 1-3 (placar da RSSSF; a matriz da Wikipédia 1-2)
- Fase de grupos: base RSSSF (154 jogos para 154 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 154 jogos, distância 0; matriz da Wikipédia 154 jogos, distância 20); placares diferentes da base: matriz da Wikipédia 1
- Fase de grupos: mando ao contrário da base (RSSSF) em 1 jogo da matriz da Wikipédia (fica o da base)
- play-off: 10 jogos da RSSSF; 10 conferidos com a Wikipédia
- artilheiro: Daniele Friguglietti 16 (Wikipédia (2014–15 Campionato Sammarinese di Calcio) tabela Top scorers, Wikipédia (Campionato Sammarinese di Calcio, Top scorers), Wikipédia (it) (Campionato Sammarinese 2014-2015) ficha, Wikipédia (it) (Campionato Sammarinese 2014-2015) Classifica marcatori, transfermarkt (torschuetzenliste)), com fontes de dois sites ou mais; ficam de fora: Daniele Frigugliette 16 (Wikipédia (2014–15 Campionato Sammarinese di Calcio) ficha), uma fonte só (ou um site só)

### 2015/16

- Murata x Pennarossa (2016-02-14): fica 3-3 (placar da RSSSF; a matriz da Wikipédia 2-2)
- Fase de grupos: base RSSSF (154 jogos para 154 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 154 jogos, distância 0; matriz da Wikipédia 154 jogos, distância 8); placares diferentes da base: matriz da Wikipédia 1
- play-off: 10 jogos da RSSSF; 10 conferidos com a Wikipédia
- artilheiro: as fontes divergem e nenhuma versão tem duas fontes (fica sem artilheiro): Marco Martini 20 (Wikipédia (Campionato Sammarinese di Calcio, Top scorers)); Marco Martini 19 (transfermarkt (torschuetzenliste))

### 2016/17

- Fase de grupos: base RSSSF (154 jogos para 154 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 154 jogos, distância 0; matriz da Wikipédia 154 jogos, distância 0)
- play-off: 10 jogos da RSSSF; 10 conferidos com a Wikipédia
- artilheiro: as fontes divergem e nenhuma versão tem duas fontes (fica sem artilheiro): Marco Martini 27 (Wikipédia (Campionato Sammarinese di Calcio, Top scorers)); Marco Martini 26 (transfermarkt (torschuetzenliste))

### 2017/18

- Fase de grupos: base RSSSF (154 jogos para 154 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 154 jogos, distância 0; matriz da Wikipédia 154 jogos, distância 0)
- play-off: 10 jogos da RSSSF; 10 conferidos com a Wikipédia
- artilheiro: Imre Badalassi 18 (Wikipédia (it) (Campionato Sammarinese 2017-2018) ficha, transfermarkt (torschuetzenliste)), com fontes de dois sites ou mais; ficam de fora: Imre Badalassi 20 (Wikipédia (Campionato Sammarinese di Calcio, Top scorers)), uma fonte só (ou um site só)

### 2018/19

- Segunda fase (grupo Q1): a ordem é a da RSSSF, que mostra o confronto direto dos empatados (a da Wikipédia troca Fiorentino, Folgore Falciano, Libertas, Murata, Tre Fiori)
- Primeira fase: base RSSSF (49 jogos para 49 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 49 jogos, distância 0; ogol 49 jogos, distância 20; matriz da Wikipédia 49 jogos, distância 0)
- Domagnano x Pennarossa (2019-03-16): fica 1-2 (placar do ogol e da RSSSF; a matriz da Wikipédia 2-3)
- Segunda fase: base RSSSF (98 jogos para 98 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 98 jogos, distância 0; ogol 98 jogos, distância 0; matriz da Wikipédia 98 jogos, distância 8); placares diferentes da base: matriz da Wikipédia 1
- play-off: 18 jogos da RSSSF; 18 conferidos com a Wikipédia, 13 com o ogol (data e hora)

### 2019/20

- campeão declarado: a temporada foi abandonada pela covid-19 e o Tre Fiori, 1º do grupo 1 da 2ª fase, declarado campeão (RSSSF, sanmchamp.html: "declared champions of abandoned season"; sanm2020.html, a tabela do grupo Q1 "at abandonment"); a RSSSF não dá vice
- Primeira fase: base RSSSF (49 jogos para 49 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 49 jogos, distância 0; ogol 49 jogos, distância 20)
- Segunda fase: base RSSSF (56 jogos para 56 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 56 jogos, distância 0; ogol 56 jogos, distância 0)
- Segunda fase: mando ao contrário da base (RSSSF) em 4 jogos do ogol (fica o da base)
- Segunda fase: jogos do ogol sem placar, fora do pacote (não jogados): 14 "ADI", 24 "ANU"
- Tre Fiori campeão (temporada interrompida; ver o formato)

### 2020/21

- Fase regular: a ordem é a da RSSSF, que mostra o confronto direto dos empatados (a da Wikipédia troca Juvenes/Dogana, San Giovanni)
- Domagnano x Cailungo (2021-02-28): fica 0-3 (placar da RSSSF; a matriz da Wikipédia 2-3)
- Folgore Falciano x Tre Penne (2021-02-28): fica 1-0 (placar do ogol e da RSSSF; a matriz da Wikipédia 1-1)
- Fase regular: base RSSSF (105 jogos para 105 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 105 jogos, distância 0; ogol 105 jogos, distância 20; matriz da Wikipédia 105 jogos, distância 20); placares diferentes da base: matriz da Wikipédia 2
- Fase regular: jogos do ogol sem placar, fora do pacote (não jogados): 105 "ANU"
- Disputa do 3º lugar: Libertas x Tre Penne: o ogol dá o mando ao contrário (fica a RSSSF)
- play-off: 12 jogos da RSSSF; 12 conferidos com a Wikipédia, 12 com o ogol (data e hora)
- artilheiro: Imre Badalassi 13 (Wikipédia (Campionato Sammarinese di Calcio, Top scorers), Wikipédia (it) (Campionato Sammarinese 2020-2021) ficha, ogol (estatísticas da edição)), com fontes de dois sites ou mais; ficam de fora: Matteo Baldini 12 (transfermarkt (torschuetzenliste)), uma fonte só (ou um site só)

### 2021/22

- Cailungo x Faetano (2022-03-16): fica 0-4 (placar do ogol e da RSSSF; a matriz da Wikipédia 0-3)
- Cosmos x Pennarossa (2022-03-16): fica 0-3 (placar do ogol e da RSSSF; a matriz da Wikipédia 0-4)
- Libertas x La Fiorita (2022-04-02): fica 0-3 (placar do ogol e da RSSSF; a matriz da Wikipédia 0-1)
- Fase regular: base RSSSF (210 jogos para 210 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 210 jogos, distância 0; ogol 210 jogos, distância 0; matriz da Wikipédia 210 jogos, distância 16); placares diferentes da base: matriz da Wikipédia 3
- Semifinal: Tre Penne x Tre Fiori: o ogol dá o mando ao contrário (fica a RSSSF)
- Semifinal: Tre Fiori x Tre Penne: o ogol dá o mando ao contrário (fica a RSSSF)
- Disputa do 3º lugar: Tre Fiori x Pennarossa: o ogol dá o mando ao contrário (fica a RSSSF)
- play-off: 22 jogos da RSSSF; 2 conferidos com a Wikipédia, 22 com o ogol (data e hora)
- artilheiro: Imre Badalassi 24 (Wikipédia (Campionato Sammarinese di Calcio, Top scorers), Wikipédia (it) (Campionato Sammarinese 2021-2022) ficha), com fontes de dois sites ou mais; ficam de fora: Imre Badalassi 23 (ogol (estatísticas da edição), transfermarkt (torschuetzenliste)), o mesmo jogador com outro número e o mesmo número de sites que o de 24: fica o da fonte preferida (Wikipédia (Campionato Sammarinese di Calcio, Top scorers))

### 2022/23

- Liga: base RSSSF (210 jogos para 210 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 210 jogos, distância 0; ogol 210 jogos, distância 0; matriz da Wikipédia 210 jogos, distância 0)
- vice diferente na lista de campeões da RSSSF: SP La Fiorita (Montegiardino) (classificação: Cosmos); desde 2022/23 o 2º lugar sai do play-off do 2º lugar e da vaga europeia, que fica fora do escopo (como no mlt-1): o vice do pacote é o 2º da liga (PE-44, decisão do Guilherme, 24/12/2026), com o vencedor do play-off na observação da edição
- artilheiro: Matteo Prandelli 21 (Wikipédia (2022–23 Campionato Sammarinese di Calcio) tabela Top scorers, Wikipédia (Campionato Sammarinese di Calcio, Top scorers), Wikipédia (it) (Campionato Sammarinese 2022-2023) ficha, transfermarkt (torschuetzenliste)), com fontes de dois sites ou mais; ficam de fora: Matteo Prandelli 23 (ogol (estatísticas da edição)), uma fonte só (ou um site só)
- hora do ogol noutro dia (ogol:8905956, 2023-04-15): 21:00 em Brasília é 02:00 do dia seguinte na hora local; o jogo fica sem hora

### 2023/24

- Fiorentino x Libertas (2024-03-09): fica 4-3 (placar do ogol e da RSSSF; a matriz da Wikipédia 4-2)
- Liga: base RSSSF (240 jogos para 240 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 240 jogos, distância 0; ogol 240 jogos, distância 0; matriz da Wikipédia 240 jogos, distância 4); placares diferentes da base: matriz da Wikipédia 1
- vice diferente na lista de campeões da RSSSF: SP Tre Penne (San Marino) (classificação: La Fiorita); desde 2022/23 o 2º lugar sai do play-off do 2º lugar e da vaga europeia, que fica fora do escopo (como no mlt-1): o vice do pacote é o 2º da liga (PE-44, decisão do Guilherme, 24/12/2026), com o vencedor do play-off na observação da edição
- artilheiro: Imre Badalassi 30 (Wikipédia (Campionato Sammarinese di Calcio, Top scorers), ogol (estatísticas da edição)), com fontes de dois sites ou mais; ficam de fora: Imre Badalassi 22 (Wikipédia (2023–24 Campionato Sammarinese di Calcio) tabela Top scorers), uma fonte só (ou um site só); Imre Badalassi 28 (Wikipédia (it) (Campionato Sammarinese 2023-2024) ficha), uma fonte só (ou um site só); Imre Badalassi 27 (transfermarkt (torschuetzenliste)), uma fonte só (ou um site só)

### 2024/25

- Folgore Falciano x Cosmos (2024-11-30): fica 1-4 (placar do ogol e da RSSSF; a matriz da Wikipédia 1-1)
- Liga: base RSSSF (240 jogos para 240 das tabelas; cada fonte sozinha contra as tabelas publicadas: RSSSF 240 jogos, distância 0; ogol 240 jogos, distância 0; matriz da Wikipédia 240 jogos, distância 20); placares diferentes da base: matriz da Wikipédia 1
- artilheiro: Matteo Prandelli 21 (Wikipédia (Campionato Sammarinese di Calcio, Top scorers), Wikipédia (it) (Campionato Sammarinese 2024-2025) ficha, ogol (estatísticas da edição)), com fontes de dois sites ou mais; ficam de fora: Mohamed Ben Kacem 13 (Wikipédia (2024–25 Campionato Sammarinese di Calcio) ficha), uma fonte só (ou um site só); Matteo Prandelli 18 (transfermarkt (torschuetzenliste)), uma fonte só (ou um site só)

### 2025/26

- Liga: base ogol (240 jogos para 240 das tabelas; cada fonte sozinha contra as tabelas publicadas: ogol 240 jogos, distância 0; matriz da Wikipédia 240 jogos, distância 0)
- artilheiro: Augusto Garcia 24 (ogol (estatísticas da edição), transfermarkt (torschuetzenliste)); Matthias Bonetti 24 (ogol (estatísticas da edição), transfermarkt (torschuetzenliste)), com fontes de dois sites ou mais; ficam de fora: Matthias Bonetti 28 (Wikipédia (2025–26 Campionato Sammarinese di Calcio) ficha, Wikipédia (2025–26 Campionato Sammarinese di Calcio) tabela Top scorers), uma fonte só (ou um site só); Matthias Bonetti 26 (Wikipédia (it) (Campionato Sammarinese 2025-2026) ficha), uma fonte só (ou um site só); Augusto Garcia Rufer 25 (Wikipédia (it) (Campionato Sammarinese 2025-2026) Classifica marcatori), uma fonte só (ou um site só)

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_smr.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/smr-1/wikipedia/_redirecionamentos.json`) e os links das tabelas de cada temporada. O SS Montevito (até 2004/05) é o FC Fiorentino (redirecionamento; RSSSF: "now called Fiorentino"); o Tre Fiori, também de Fiorentino, é outro clube.
- Exceção aprovada: o SS Juvenes e o GS/SGS Dogana ficam separados até a fusão de 2000 (os links levam os dois ao artigo do AC Juvenes/Dogana, mas os dois jogaram juntos em 1985/86 e de 1996/97 a 1999/2000); o Juvenes/Dogana é o clube do artigo desde 2000/01. A fusão não é queda (`NAO_REBAIXADOS`).
- O San Marino Academy U-22 (desde 2023/24) tem chave própria: o link das tabelas é vermelho e "San Marino Academy" leva ao time feminino.
- Nomes que já existem noutro país: "Aurora (San Marino)" (há o Aurora boliviano) e "Cosmos (San Marino)" (há o Cosmos panamenho).
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`). Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **1987/88, 1988/89 e 1989/90:** a fase de liga só com a tabela final (a RSSSF e a Wikipédia não têm os jogos); os jogos do play-off entram.
- **Datas:** jogos sem data por temporada: 1985/86 (128), 1986/87 (75), 1987/88 (10), 1988/89 (10), 1989/90 (10), 1990/91 (98), 1991/92 (97), 1992/93 (98), 1993/94 (98), 1994/95 (98), 1995/96 (98), 1996/97 (186), 1997/98 (185), 1998/99 (9), 1999/00 (7), 2010/11 (154), 2011/12 (154). A RSSSF dá as datas desde 1998/99 (menos as rodadas de dois dias, como "[Dec 8, 9]", e alguns jogos do play-off); antes, só a da 1ª rodada de 1985/86 e a de algumas finais. Em 2010/11 e 2011/12 a RSSSF só tem as tabelas e o play-off, e a base é a matriz da Wikipédia (sem datas). A hora só vem do ogol (2008/09, só a fase de grupos; 2012/13; desde 2018/19).
- **Intervalo de datas (D-228, Guilherme, 25/12/2026):** 79 jogos com só o intervalo de datas na RSSSF (as rodadas de dois dias, como "Round 16 [Mar 8,9]" ou "[Dec 8, 9]", e os jogos do play-off de 2000/01 a 2002/03, como "[May 24,26]"): 79 sem data, com "data entre ... (a página dá só o intervalo)" na observação, e 0 com a data exata de outra fonte (a ficha football box da Wikipédia ou o ogol; 0 fora do intervalo).
- **Autores dos gols:** 645 gols, das rodadas da RSSSF (quase todos de 2004/05; nas outras temporadas, só alguns jogos), quando a conta fecha com o placar. A ESPN não tem a liga e o ogol não foi usado para as fichas. Sem cartões.
- **Artilheiros (ajuste de 25/12/2026):** 21 temporadas, pelo voto das fontes (duas de sites diferentes que concordam valem contra uma; `artilheiros`): a Wikipédia em inglês (a ficha e a tabela "Top scorers" de cada temporada e a lista do artigo da liga), a Wikipédia em italiano (a ficha e a "Classifica marcatori", em `data/coleta/smr-1/wikipedia-it/`), a RSSSF (só em 1990/91, 1997/98, 1998/99, 2003/04 e 2004/05), o ogol (desde 2019/20) e o transfermarkt (desde 2013/14). Sem nenhuma fonte em 1986/87, 1987/88, 1988/89, 1989/90, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1999/00, 2000/01, 2001/02, 2002/03, 2005/06, 2006/07, 2008/09; com as fontes divergentes e nenhuma versão com dois sites (fica sem artilheiro, com as versões nas ocorrências): 2010/11, 2015/16, 2016/17.
