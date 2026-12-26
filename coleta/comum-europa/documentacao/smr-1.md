# Campeonato Samarinês (`smr-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/smr-1/pacote/` e do importador `coleta/smr-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/smr-1.md`.

## 1. O que temos

- **Edições:** 41, de 1985/86 a 2025/26.
- **Jogos:** 6074; **gols:** 17878; **gols com autor:** 645 (4%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 19; **artilheiros:** 21 temporadas com artilheiro (24 linhas, com empates).
- **Classificação final:** 41 temporadas; **rodada a rodada:** 7 temporadas.
- **Tabelas publicadas guardadas para conferência:** 1206 linhas, de 82 tabelas.
- **Observação da competição:** O Campionato Sammarinese di Calcio, a liga da federação de San Marino (FSGC), desde 1985/86 (a lista de campeões da RSSSF): outono-primavera, com o título decidido num play-off de 1986/87 a 2021/22 (a Serie A1 até 1995/96; os dois grupos, com jogos entre eles, de 1996/97 a 2017/18) e pela liga desde 2022/23.

## 2. Fontes e regras

**Fontes:**

- RSSSF: a página de cada temporada (tabless/sanm86.html a sanm09.html, com sanm00 = 1999/2000, e sanm2010.html a sanm2026.html), lida por `coleta/smr-1/rsssf_smr.py`: as tabelas de cada fase e grupo, os jogos rodada a rodada (de 1995/96 a 2024/25, menos 2010/11, 2011/12 e 2025/26, que só têm as tabelas; as datas desde 1999/2000), os W.O. ("awd", com o placar de campo), o play-off de todas as temporadas e os autores dos gols (quase só 2004/05); a lista de campeões (sanmchamp.html). Páginas em ASCII ou cp1252;
- Wikipédia (en): a matriz de resultados (de 1985/86, 1986/87, 1990/91 a 2018/19 e desde 2020/21; 2012/13 com 150 dos 154 jogos; 1987/88 a 1989/90 e 2019/20 sem matriz), as tabelas (ordem oficial, punições, notas) e o play-off (listas, modelos OneLegResult e fichas football box, que dão a data, o estádio e o árbitro);
- ogol (zerozero, "liga-sao-marino"): a data, a hora (a do ogol vem no horário de Brasília e vai para a hora local de San Marino) e a rodada em 2008/09 (só a fase de grupos), 2012/13 e desde 2018/19, pelo id de cada edição (`OGOL_ID` em edicoes.py; as edições de 1985/86 a 2007/08, 2009/10 a 2011/12 e 2013/14 a 2017/18 vêm vazias, os ids 30555 a 30579 e 47195, 72143, 87866, 98209, 109210 e 125380); os jogos "ANU" e "ADI" (sem placar: a 2ª fase de 2019/20 e o returno de 2020/21, cancelados) ficam fora. Calendários em `data/cache/ogol-smr-1/`.

**Regras da importação:** os jogos da fase de liga vêm das três fontes, casadas par a par (o par de mandante e visitante se enfrenta uma vez por fase; no turno único e nos jogos entre grupos, o par sem o mando). A base de cada fase é a fonte completa (o número de jogos das tabelas publicadas) que fecha melhor com as tabelas, no empate a RSSSF, depois o ogol, depois a matriz (a RSSSF em quase todas desde 1995/96; a matriz de 1985/86 a 1994/95, em 2010/11 e 2011/12; o ogol em 2025/26); as outras dão a data, a hora e a rodada, conferem o placar e completam os jogos que faltam. Placar diferente: fica o de outra fonte só quando fecha melhor com as tabelas publicadas (Wikipédia e RSSSF) e, no fim, só se a fase inteira fecha melhor (trava do isr-1). Par repetido na RSSSF com o mesmo mando: fica o mando da outra fonte que tem o par invertido, ou os dois jogos quando outra fonte também os repete (2008/09, 2012/13). Nos anos dos grupos (1996/97 a 2017/18), os jogos entre clubes de grupos diferentes ("intergirone") contam na tabela de cada grupo: ficam sem grupo, com a observação. Cada tabela publicada (Wikipédia e RSSSF) é comparada com a tabela calculada dos jogos; os jogos que não fecham com as duas tabelas, iguais entre si (1985/86, 1986/87 e 1992/93, só com a matriz), deixam na classificação final os números publicados (observação na linha). Ordem dos empatados: a da Wikipédia, ou a da RSSSF quando ela mostra o confronto direto e a Wikipédia não o segue. O play-off é o da RSSSF, conferido com a Wikipédia e o ogol (o ogol só casa pelo mesmo placar). Classificação final (D-02): o campeão e o vice pela final, depois os do play-off pela fase alcançada (as disputas do 3º, 5º e 7º lugar dão a ordem), depois a última fase de liga; os números somam todos os jogos (a liga e o play-off). Rebaixado = clube que não está na Serie A1 seguinte (até 1995/96; D-18, `NAO_REBAIXADOS`); desde 1996/97 não há rebaixamento (liga única). Pontos: 2 por vitória até 1994/95, 3 desde 1995/96.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 49 tabelas, confronto direto em 17).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 123 tabelas fecham com os jogos e 9 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1992/93.
- Temporadas com alguma tabela divergente: 1985/86, 1986/87, 1992/93, 1998/99, 2007/08.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 241 | 3% | 0% | 15% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 1332 | 27% | 0% | 65% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 1640 | 100% | 1% | 99% | 0% | 0% | 0% | 0% | 12% | 0.0 |
| 2010s | 1582 | 81% | 27% | 79% | 5% | 0% | 3% | 0% | 0% | 0.0 |
| 2020s | 1279 | 100% | 100% | 97% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1985/86: 17 clubes
- 1986/87: 9 clubes
- 1987/88 a 1989/90: 12 clubes
- 1990/91 a 1995/96: 11 clubes
- 1996/97 a 1999/00: 16 clubes
- 2000/01 a 2022/23: 15 clubes
- 2023/24 a 2025/26: 16 clubes

**Pontos por vitória:**

- 1985/86 a 1994/95: 2
- 1995/96 a 2025/26: 3

**Nome oficial:**

- 1985/86: Campionato Sammarinese di Calcio
- 1986/87 a 1995/96: Campionato Sammarinese di Calcio (Serie A1)
- 1996/97 a 2025/26: Campionato Sammarinese di Calcio

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1986/87: Fase regular (liga, pontos_corridos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1987/88: Fase regular (liga, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1988/89: Fase regular (liga, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1989/90: Fase regular (liga, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1990/91: Fase regular (liga, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1991/92: Fase regular (liga, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1992/93: Fase regular (liga, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1993/94: Fase regular (liga, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1994/95: Fase regular (liga, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1995/96: Fase regular (liga, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1996/97: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1997/98: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1998/99: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1999/00: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2000/01: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2001/02: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2002/03: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2003/04: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2004/05: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005/06: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2006/07: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2007/08: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2008/09: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2009/10: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2010/11: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2011/12: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2012/13: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2013/14: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2014/15: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2015/16: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2016/17: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2017/18: Fase de grupos (grupos, pontos_corridos); Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2018/19: Primeira fase (grupos, pontos_corridos); Segunda fase (grupos, pontos_corridos); Quartas de final (mata_mata, ida_volta); Semifinal do 5º ao 8º lugar (mata_mata, jogo_unico); Disputa do 7º lugar (mata_mata, jogo_unico); Disputa do 5º lugar (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019/20: Primeira fase (grupos, pontos_corridos); Segunda fase (grupos, pontos_corridos)
- 2020/21: Fase regular (liga, pontos_corridos); Fase preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2021/22: Fase regular (liga, pontos_corridos); Fase preliminar (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- jogo único; empate, prorrogação e pênaltis: 43 temporadas
- eliminação dupla: o clube sai depois da segunda derrota; jogo único, empate com prorrogação e pênaltis: 31 temporadas
- pontos, saldo de gols, gols marcados; jogos entre clubes de grupos diferentes contam na tabela dos dois grupos: 18 temporadas
- pontos, saldo de gols, gols marcados: 10 temporadas
- pontos, confronto direto, saldo de gols: 8 temporadas
- soma dos placares; empate, o mais bem colocado na fase de liga ou pênaltis: 5 temporadas
- pontos, confronto direto, saldo de gols; jogos entre clubes de grupos diferentes contam na tabela dos dois grupos: 4 temporadas
- pontos (a ordem da tabela publicada): 3 temporadas
- jogo único; empate, o mais bem colocado na fase de liga: 2 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1986/87: punições: Tre Penne -1 ponto
- 1987/88: a final: 3-3 e 3-2 nos pênaltis na página da temporada da RSSSF (sanm88.html), que fica; a lista de campeões (sanmchamp.html) dá 6-5 nos pênaltis
- 2019/20: campeão declarado: a temporada foi abandonada pela covid-19 e o Tre Fiori, 1º do grupo 1 da 2ª fase, declarado campeão (RSSSF, sanmchamp.html: "declared champions of abandoned season"; sanm2020.html, a tabela do grupo Q1 "at abandonment"); a RSSSF não dá vice
- 2022/23: vice: o 2º da liga (Cosmos), pela decisão do Guilherme (24/12/2026, PE-44); o play-off do 2º lugar e da vaga europeia (fora do escopo, como no mlt-1) foi da La Fiorita, 2-1 no Cosmos na final de 20/05/2023, e por isso a lista de campeões da RSSSF dá a La Fiorita como 2ª (RSSSF, sanm2023.html: "Second Place Match"; sanmchamp.html)
- 2023/24: vice: o 2º da liga (La Fiorita), pela decisão do Guilherme (24/12/2026, PE-44); o play-off do 2º lugar e da vaga europeia (fora do escopo, como no mlt-1) foi do Tre Penne, 3-2 no Murata na prorrogação, na final de 18/05/2024, e por isso a lista de campeões da RSSSF dá o Tre Penne como 2º (RSSSF, sanm2024.html: "Second Place Match"; sanmchamp.html; a Wikipédia também dá o Tre Penne como vencedor do play-off)
- 2024/25: vice: o 2º da liga (La Fiorita), pela decisão do Guilherme (24/12/2026, PE-44); o play-off do 2º lugar e da vaga europeia (fora do escopo, como no mlt-1) também foi da La Fiorita, 1-0 no Tre Fiori na final de 17/05/2025 (RSSSF, sanm2025.html: "Second Place Match"; a lista de campeões e a Wikipédia dão o mesmo)
- 2025/26: punições: La Fiorita -5 pontos; Murata -9 pontos; vice: o 2º da liga (Virtus), pela decisão do Guilherme (24/12/2026, PE-44); o play-off do 2º lugar e da vaga europeia (fora do escopo, como no mlt-1) também foi do Virtus, 2-1 na La Fiorita na final de 16/05/2026 (RSSSF, sanm2026.html: "Second Place Match"; a lista de campeões dá o mesmo)

## 6. Campeões, rebaixados e punições

**Títulos:**

- Tre Fiori: 9
- La Fiorita: 6
- Folgore Falciano: 5
- Tre Penne: 5
- Domagnano: 4
- Faetano: 3
- Murata: 3
- Virtus: 2
- Fiorentino: 1
- Libertas: 1
- Cosmos (San Marino): 1
- Pennarossa: 1

**Rebaixamentos:** 26 no total; quem mais caiu: Folgore Falciano (3), Virtus (3), Cosmos (San Marino) (2), Juvenes (2), San Giovanni (2).

**Punições em pontos:**

- 1986/87: Tre Penne -1
- 2025/26: La Fiorita -5
- 2025/26: Murata -9

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/smr-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1999/00 · Juvenes:** fusão: o SS Juvenes e o GS Dogana se fundiram em 2000 no AC Juvenes/Dogana (artigo "AC Juvenes/Dogana" da Wikipédia; a RSSSF dá o Juvenes/Dogana desde 2000/01); fica separado pela exceção à identidade 1 (Guilherme, 23/12/2026)
- **1999/00 · Dogana:** fusão: o GS Dogana e o SS Juvenes se fundiram em 2000 no AC Juvenes/Dogana (artigo "AC Juvenes/Dogana" da Wikipédia; a RSSSF dá o Juvenes/Dogana desde 2000/01); fica separado pela exceção à identidade 1 (Guilherme, 23/12/2026)

## 8. O que não deu para coletar

- **1987/88, 1988/89 e 1989/90:** a fase de liga só com a tabela final (a RSSSF e a Wikipédia não têm os jogos); os jogos do play-off entram.
- **Datas:** jogos sem data por temporada: 1985/86 (128), 1986/87 (75), 1987/88 (10), 1988/89 (10), 1989/90 (10), 1990/91 (98), 1991/92 (97), 1992/93 (98), 1993/94 (98), 1994/95 (98), 1995/96 (98), 1996/97 (186), 1997/98 (185), 1998/99 (9), 1999/00 (7), 2010/11 (154), 2011/12 (154). A RSSSF dá as datas desde 1998/99 (menos as rodadas de dois dias, como "[Dec 8, 9]", e alguns jogos do play-off); antes, só a da 1ª rodada de 1985/86 e a de algumas finais. Em 2010/11 e 2011/12 a RSSSF só tem as tabelas e o play-off, e a base é a matriz da Wikipédia (sem datas). A hora só vem do ogol (2008/09, só a fase de grupos; 2012/13; desde 2018/19).
- **Intervalo de datas (D-228, Guilherme, 25/12/2026):** 79 jogos com só o intervalo de datas na RSSSF (as rodadas de dois dias, como "Round 16 [Mar 8,9]" ou "[Dec 8, 9]", e os jogos do play-off de 2000/01 a 2002/03, como "[May 24,26]"): 79 sem data, com "data entre ... (a página dá só o intervalo)" na observação, e 0 com a data exata de outra fonte (a ficha football box da Wikipédia ou o ogol; 0 fora do intervalo).
- **Autores dos gols:** 645 gols, das rodadas da RSSSF (quase todos de 2004/05; nas outras temporadas, só alguns jogos), quando a conta fecha com o placar. A ESPN não tem a liga e o ogol não foi usado para as fichas. Sem cartões.
- **Artilheiros (ajuste de 25/12/2026):** 21 temporadas, pelo voto das fontes (duas de sites diferentes que concordam valem contra uma; `artilheiros`): a Wikipédia em inglês (a ficha e a tabela "Top scorers" de cada temporada e a lista do artigo da liga), a Wikipédia em italiano (a ficha e a "Classifica marcatori", em `data/coleta/smr-1/wikipedia-it/`), a RSSSF (só em 1990/91, 1997/98, 1998/99, 2003/04 e 2004/05), o ogol (desde 2019/20) e o transfermarkt (desde 2013/14). Sem nenhuma fonte em 1986/87, 1987/88, 1988/89, 1989/90, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1999/00, 2000/01, 2001/02, 2002/03, 2005/06, 2006/07, 2008/09; com as fontes divergentes e nenhuma versão com dois sites (fica sem artilheiro, com as versões nas ocorrências): 2010/11, 2015/16, 2016/17.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Faltam datas de 1985/86 a 1997/98: só há a da 1ª rodada de 1985/86 e a de algumas finais. Faltam também em 2010/11 e 2011/12, em que a RSSSF só tem as tabelas e o play-off e a base é a matriz da Wikipédia, sem datas. Pela D-228, 79 jogos de 1996/97, 1998/99 e 1999/2000, das rodadas de dois dias da RSSSF ("[Mar 1,2]", "[Dec 8, 9]"), levam "data entre ... (a página dá só o intervalo)". A hora só vem nos jogos do ogol: 2008/09 (só a fase de grupos), 2012/13 e desde 2018/19, passada do horário de Brasília para a hora local de San Marino (PE-T1); um jogo de 2023 (ogol:8905956), cuja hora cairia às 02:00 do dia seguinte, fica sem hora. Os autores dos gols só entram onde a RSSSF os traz e a conta fecha com o placar: 645 gols, 499 de 2004/05. Não há cartões, porque a ESPN e o football-data não têm a liga. Os artilheiros (ajuste de 25/12/2026) existem em 21 temporadas, pelo voto das fontes. Faltam nas 17 que nenhuma fonte traz (1986/87 a 1989/90, 1991/92 a 1996/97, 1999/2000 a 2002/03, 2005/06, 2006/07 e 2008/09) e em 3 com as fontes divergentes (2010/11, 2015/16 e 2016/17).
- 1987/88, 1988/89 e 1989/90 têm a fase de liga só com a tabela final: nenhuma fonte tem os jogos, e as duas tabelas, iguais, nem fecham sozinhas nos gols. Os jogos do play-off entram. Em 1985/86, 1986/87 e 1992/93, a matriz da Wikipédia é a única fonte dos jogos (a RSSSF só tem a 1ª rodada de 1985/86) e não fecha com as tabelas da Wikipédia e da RSSSF, que concordam entre si. Por isso, a classificação final fica com os números publicados.
- Fora do escopo (decisão do Guilherme, 23/12/2026): a tabela da Serie A2 de 1986/87 a 1995/96 (os clubes dela que jogaram o play-off do título entram só com esses jogos), o play-off do 2º lugar e da vaga europeia de 2022/23 a 2025/26 (como no mlt-1) e 2026/27.

**Com o agente de revisão:** decisões da coleta que ele confere.

- A base de cada fase de liga é a fonte completa (com o número de jogos das tabelas publicadas) que fecha melhor com as tabelas; no empate, a RSSSF, depois o ogol, depois a matriz da Wikipédia. Na prática: a RSSSF em quase todas as fases desde 1995/96; a matriz de 1985/86 a 1994/95 e em 2010/11 e 2011/12; o ogol em 2025/26, quando a RSSSF só tem a tabela. As outras fontes dão a data, a hora e a rodada e conferem o placar, com a trava do isr-1. Os jogos entre clubes de grupos diferentes (intergirone, 1996/97 a 2017/18) ficam sem grupo e contam na tabela dos dois grupos. Os pontos são 2 por vitória até 1994/95 e 3 desde 1995/96.
- O play-off do título vem da RSSSF. É conferido com a Wikipédia (listas, OneLegResult e as fichas, que dão a data, o estádio e o árbitro) e com o ogol, que só casa pelo mesmo placar. A eliminação dupla de 1987/88 a 2017/18 fica na fase Eliminatória, com a rodada da RSSSF, e a final fica à parte. A classificação segue a D-02: primeiro os clubes do play-off, pela fase alcançada (as disputas do 3º, 5º e 7º lugar dão a ordem em 2018/19 a 2021/22), depois a última fase de liga. Os clubes da Serie A2 que jogaram o play-off (1987/88 a 1995/96) entram na classificação com uma observação. 2019/20 foi interrompida, e o Tre Fiori é o campeão declarado (o 1º do grupo 1 da 2ª fase), sem vice. Em 2022/23 e 2023/24, o vice é o 2º da liga, e não o vencedor do play-off do 2º lugar que a RSSSF dá.
- Onde olhar primeiro: (1) os pares que a RSSSF repete com o mesmo mando. De 1996/97 a 2006/07 ficam com o mando da matriz; em 2008/09 e 2012/13 ficam os dois jogos, porque o ogol também os repete. (2) A ordem dos empatados, que segue a RSSSF pelo confronto direto em 2014/15 (grupo A), 2018/19 (grupo Q1) e 2020/21. (3) A matriz de 2007/08: tem 121 placares diferentes da RSSSF, que fecha com as tabelas. (4) O mando de 5 jogos da 1ª rodada de 1985/86, que a matriz (a base) dá ao contrário da RSSSF. (5) As semifinais de 2021/22, em que o ogol dá outros mandos e as duas no mesmo dia. (6) Os pênaltis da final de 1987/88.
- Artilheiros (ajuste de 25/12/2026): saem do voto das fontes (PE-T2, um voto por site; `artilheiros`, com a leitura do ogol e do transfermarkt e o voto em coleta/and-1/artilheiros_fontes.py). As fontes: a Wikipédia em inglês (ficha, tabela "Top scorers" e a lista do artigo da liga), a italiana ("miglior marcatore" e "Classifica marcatori"), a RSSSF, o ogol (desde 2019/20) e o transfermarkt (desde 2013/14). Com um site só, fica o dele: 1985/86 (Teodoro Bernardini, 16, sem o clube, só pela ficha italiana), 1990/91 e 1998/99 (pela RSSSF; em 1998/99 ela dá um artilheiro por grupo e só o sobrenome, Renzi), 2007/08 (pela italiana) e 2009/10 (pela inglesa). Onde olhar: em 2012/13, Alberto Cannini é do Tre Fiori na Wikipédia inglesa e do Juvenes/Dogana na italiana; fica Tre Fiori. Em 2021/22, Imre Badalassi tem 24 gols na inglesa e na italiana e 23 no ogol e no transfermarkt; fica o 24. Em 2025/26, Augusto Garcia Rufer e Matthias Bonetti estão empatados a 24 no ogol e no transfermarkt; as Wikipédias dão de 25 a 28, contados antes do fim. Em 1997/98, o "Davide Vanucci" da RSSSF é o Damiano Vannucci da lista da liga.
- Ajustes de 26/12/2026 (parecer da revisão do lote 1). D-247: nas temporadas com a Fase de grupos de dois grupos (de tamanhos diferentes), os que não foram ao play-off eram ordenados pela posição no grupo; agora vão por pontos por jogo, saldo por jogo e gols pró por jogo (ordem.chave_d247). Mudam posições do 5º ao 15º em 21 temporadas, sem mudar campeão nem vice. A trava 'pontos fora de ordem' tem declarada a Segunda fase de 2018/19 e 2019/20 (EXCECOES_ORDEM): a ordem é a da tabela do grupo, que começa do zero, e a coluna pontos soma a temporada. W.O. da nota da matriz (item 4): o Tre Fiori 3-0 La Fiorita de 2011/12 é 'awd', com 'em campo 0-0'.

## 10. Arquivos

- Código: `coleta/smr-1/` (`edicoes.py`, `baixar.py`, `importar.py`, leitor da RSSSF); cadastro dos clubes em `coleta/comum-europa/clubes_smr.py`.
- Fontes baixadas: `data/coleta/smr-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-smr-1/`.
- Pacote: `data/coleta/smr-1/pacote/`; relatório: `docs/coleta/smr-1.md`.
- Refazer do zero: `python coleta/smr-1/baixar.py ...` (ver o docstring), `python coleta/smr-1/importar.py`, `python coleta/comum-europa/testar_carga.py smr-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

