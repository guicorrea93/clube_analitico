# Campeonato Andorrano — coleta de dados

Gerado por `python coleta/and-1/importar.py`. Pacote em `data/coleta/and-1/pacote/`.

**Edições:** 32, de 1994/95 a 2025/26: a lista inteira de campeões da RSSSF (andochamp.html), os 32 títulos da Primera Divisió (opção B e identidade 1, Guilherme, 23/12/2026). 1994/95 é o título amador de antes da liga da FAF, que a federação reconhece: só o campeão (FC Santa Coloma). 1995/96, a 1ª temporada da FAF: só a tabela final. Desde 1996/97, os jogos. Ficam de fora a barragem com a Segona Divisió (Partit de Promoció) e 2026/27.

**Total:** 2810 jogos (2705 com data, 1466 com hora, 2730 com rodada), 10044 gols, nenhum com o autor, 31 clubes. Sem a ESPN e sem o football-data (não têm a liga andorrana): sem cartões.

**Fontes:**
- Wikipédia (en): a matriz de resultados de cada fase (a base dos jogos de 1996/97 a 2025/26) e as tabelas (ordem oficial, punições, notas); para os artilheiros, a ficha e a tabela "Top scorers" de cada artigo e a tabela "Top scorers" do artigo da liga ("Primera Divisió");
- Artilheiros (ajuste de 25/12/2026): votam a Wikipédia em inglês, a RSSSF (a linha "Topscorer" de 1996/97, 1997/98 e 2003/04), a Wikipédia em espanhol (a ficha e a tabela "Máximos goleadores" de cada temporada e a coluna "Goleador" do artigo "Primera División de Andorra", em `data/coleta/and-1/wikipedia-es/`), as estatísticas de cada edição do ogol (desde 2016/17; antes ele não tem os autores dos gols) e a lista do transfermarkt (só desde 2022/23: nas temporadas do split ela é só da fase regular). Duas fontes de sites diferentes que concordam valem contra uma (PE-T2; o artigo da temporada e o da liga na mesma Wikipédia contam como um site); com o mesmo jogador em dois números de dois sites cada, fica o do artigo da temporada em inglês; o clube é o que mais fontes dão, entre os da classificação (`artilheiros`, `coleta/and-1/artilheiros_fontes.py`);
- RSSSF: a página de cada temporada (tablesa/ando96.html a ando09.html, ando2010.html a ando2026.html): as tabelas de cada fase e os jogos rodada a rodada (a rodada e a data, `casar_rsssf`: em 1996/97 a data da rodada quando a página a dá, em 1997/98 só as rodadas 12 a 22, desde 1998/99 todas; 2011/12 só com as tabelas cruzadas e 2025/26 só com a tabela, sem as rodadas); o 3º placar, quando a matriz não fecha com as tabelas; a lista de campeões (andochamp.html) e as tabelas de 1995/96 a 1998/99 (andohist.html). Páginas em cp1252 (as antigas) ou UTF-8;
- ogol (zerozero, "liga-andorra"): desde 2008/09, a data, a hora (a do ogol, que vem no horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e a rodada, pelo par e pelo placar (`casar_ogol`), e a conferência dos placares; em 2008/09 e 2009/10 o ogol só tem a 1ª fase, e as edições de 1995/96 a 2007/08 vêm vazias. Em 2017/18 o artigo da Wikipédia não tem as matrizes dos grupos finais: os 24 jogos deles vêm do ogol. Calendários em `data/cache/ogol-and-1/`.

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. A matriz é a base também nos anos do ogol (como no mda-1 desde 2022/23), porque o ogol não separa as fases (a 1ª fase em três turnos de 2016/17 a 2021/22; os grupos finais como "POff" e "POut", sem rodada). Placar diferente: fica o da RSSSF (`casar_rsssf`) ou o do ogol (`testar_ogol`) só quando fecha melhor com as tabelas. Mando invertido na matriz: fica o do ogol quando as rodadas da RSSSF o confirmam (2022/23, 2023/24); com a RSSSF ao contrário da matriz e sem o ogol (1996/97, 2001/02, 2003/04), fica o da matriz, com a rodada e a data da RSSSF. Jogo a mais na matriz (2025/26, as células repetidas): sai quando o ogol tem a fase inteira sem ele e as tabelas fecham sem ele. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18: fusão, desistência, dissolução e exclusão não são queda; `NAO_REBAIXADOS`, com a fonte); até 1998/99 não havia rebaixamento (a Segona Divisió é de 1999). Os resultados anulados (1999/00 CE Benito, 2025/26 Pas de la Casa) ficam fora do pacote, como na tabela oficial (`FORA_ANULADOS`), com a nota na edição. 2024/25 Penya Encarnada x Atlètic Club: derrota para os dois (`DERROTA_DOIS`), com os 3 gols contra de cada um, que as tabelas contam. 3 pontos por vitória em todas as edições.

**Formatos:** 1995/96 a 1999/2000, pontos corridos em turno e returno (10, 12, 11, 12 e 7 clubes). De 2000/01 a 2021/22, o split: a fase regular e depois o grupo do título (os 4 primeiros) e o de rebaixamento, em ida e volta (turno único em 2019/20), com os pontos da fase regular (em 2000/01, um terço deles como bônus, com as tabelas dos grupos só dos 6 jogos). 2022/23, quatro turnos com 8 clubes; desde 2023/24, três turnos (10 clubes; 9 em 2025/26). O formato de cada edição diz o número de turnos e de clubes de cada fase.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 70 tabelas, confronto direto em 4, número de vitórias em 0).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1994/95 | 0 | 0 | 0 | 0 | 0 / 0 | FC Santa Coloma | — |
| 1995/96 | 10 | 0 | 0 | 0 | 0 / 0 | Encamp | Aldosa -3 pontos (só na RSSSF) |
| 1996/97 | 12 | 132 | 599 | 0 | 2 / 0 | Principat | — |
| 1997/98 | 11 | 110 | 482 | 0 | 2 / 0 | Principat | — |
| 1998/99 | 12 | 132 | 538 | 0 | 2 / 0 | Principat | Engolasters -3 pontos |
| 1999/00 | 7 | 42 | 212 | 0 | 2 / 0 | Constel·lació Esportiva | — |
| 2000/01 | 8 | 80 | 282 | 0 | 6 / 0 | FC Santa Coloma | — |
| 2001/02 | 8 | 80 | 281 | 0 | 6 / 0 | Encamp | — |
| 2002/03 | 9 | 96 | 421 | 0 | 6 / 0 | FC Santa Coloma | — |
| 2003/04 | 8 | 80 | 282 | 0 | 6 / 0 | FC Santa Coloma | — |
| 2004/05 | 8 | 80 | 291 | 0 | 6 / 0 | Sant Julià | — |
| 2005/06 | 8 | 80 | 297 | 0 | 6 / 0 | Rànger's | — |
| 2006/07 | 8 | 80 | 239 | 0 | 6 / 0 | Rànger's | — |
| 2007/08 | 8 | 80 | 309 | 0 | 6 / 0 | FC Santa Coloma | — |
| 2008/09 | 8 | 80 | 391 | 0 | 6 / 0 | Sant Julià | — |
| 2009/10 | 8 | 80 | 319 | 0 | 6 / 0 | FC Santa Coloma | — |
| 2010/11 | 8 | 80 | 330 | 0 | 6 / 0 | FC Santa Coloma | — |
| 2011/12 | 8 | 80 | 336 | 0 | 6 / 0 | Lusitanos | — |
| 2012/13 | 8 | 80 | 264 | 0 | 6 / 0 | Lusitanos | — |
| 2013/14 | 8 | 80 | 292 | 0 | 6 / 0 | FC Santa Coloma | — |
| 2014/15 | 8 | 80 | 278 | 0 | 5 / 1 | FC Santa Coloma | — |
| 2015/16 | 8 | 80 | 262 | 0 | 5 / 1 | FC Santa Coloma | Penya Encarnada d'Andorra -3 pontos |
| 2016/17 | 8 | 108 | 377 | 0 | 6 / 0 | FC Santa Coloma | Jenlai -3 pontos |
| 2017/18 | 8 | 108 | 382 | 0 | 6 / 0 | FC Santa Coloma | — |
| 2018/19 | 8 | 108 | 275 | 0 | 6 / 0 | FC Santa Coloma | — |
| 2019/20 | 8 | 96 | 246 | 0 | 5 / 1 | Inter Club d'Escaldes | — |
| 2020/21 | 8 | 80 | 245 | 0 | 6 / 0 | Inter Club d'Escaldes | — |
| 2021/22 | 8 | 108 | 321 | 0 | 6 / 0 | Inter Club d'Escaldes | — |
| 2022/23 | 8 | 112 | 341 | 0 | 2 / 0 | Atlètic Club d'Escaldes | — |
| 2023/24 | 10 | 135 | 428 | 0 | 2 / 0 | UE Santa Coloma | — |
| 2024/25 | 10 | 135 | 434 | 0 | 2 / 0 | Inter Club d'Escaldes | Penya Encarnada d'Andorra -3 pontos |
| 2025/26 | 9 | 108 | 290 | 0 | 1 / 1 | Inter Club d'Escaldes | — |

## Conferência e ocorrências, temporada a temporada

### 1994/95

- só o campeão (lista de campeões da RSSSF, andochamp.html): o título amador de antes da criação da Primera Divisió pela FAF em 1995, que a federação reconhece (artigo "Primera Divisió" da Wikipédia em inglês e em catalão); a RSSSF não tem página da temporada (nem a tabela em andohist.html), a Wikipédia não tem artigo e o ogol não tem a edição; sem a tabela nem os jogos

### 1995/96

- só a tabela final (RSSSF, ando96.html e andohist.html; Wikipédia, "1995–96 Primera Divisió"): nenhuma fonte tem os jogos (a Wikipédia não tem a matriz, a RSSSF só a tabela e a final da copa, o ogol vem vazio)
- tabela final da RSSSF x a da Wikipédia: diferentes — Aldosa: RSSSF 4º [18, 9, 1, 8, 36, 29, 25], Wikipédia 4º [18, 9, 1, 8, 36, 29, 28]
- as contas da tabela não fecham — Aldosa: 25 pontos e o V-E-D dá 28
- Construccions Emprim não está na temporada seguinte, mas não caiu: desistiu da liga depois da temporada (Wikipédia, "1995–96 Primera Divisió": "Construccions Emprim withdrew from the league after the season"); não havia rebaixamento

### 1996/97

- Principat 1-0 FC Santa Coloma (20ª rodada): resultado dado ao Principat, porque o Santa Coloma escalou um jogador irregular (RSSSF, ando97.html: "awarded 1-0, S Coloma used ineligible player"; nota da matriz da Wikipédia: "Match rated due to the use of an unauthorized player")
- Sant Julià 0-3 Encamp: a RSSSF dá o mando ao contrário (Encamp 3-0 Sant Julia, rodada 8); sem uma 3ª fonte, fica o da matriz, com a rodada e a data da RSSSF
- RSSSF rodada a rodada: 132 de 132 jogos da matriz com a rodada (83 com a data)
- Aldosa não está na temporada seguinte, mas não caiu: não havia rebaixamento (a Segona Divisió só foi criada em 1999: "No teams were relegated, as the Segona Divisió was introduced in 1999", Wikipédia, "1995–96 Primera Divisió"); o clube não está na temporada seguinte, sem o motivo nas fontes
- Les Bons não está na temporada seguinte, mas não caiu: não havia rebaixamento (a Segona Divisió só foi criada em 1999: "No teams were relegated, as the Segona Divisió was introduced in 1999", Wikipédia, "1995–96 Primera Divisió"); o clube não está na temporada seguinte, sem o motivo nas fontes
- Spordany Juvenil não está na temporada seguinte, mas não caiu: não havia rebaixamento (a Segona Divisió só foi criada em 1999: "No teams were relegated, as the Segona Divisió was introduced in 1999", Wikipédia, "1995–96 Primera Divisió"); o clube não está na temporada seguinte, sem o motivo nas fontes

### 1997/98

- RSSSF rodada a rodada: 54 de 110 jogos da matriz com a rodada (54 com a data)
- Veterans d'Andorra não está na temporada seguinte, mas não caiu: não houve rebaixamento (RSSSF, ando98.html: "NB: no relegation"); o clube não está em 1998/99, sem o motivo nas fontes

### 1998/99

- o FC Engolasters perdeu 3 pontos por não comparecer contra o Francfurt Cerni na 22ª rodada (RSSSF, ando99.html: "3 points deducted for not showing up against Francfurt Cerni in round 22"), além do W.O. por 0-3
- RSSSF rodada a rodada: 132 de 132 jogos da matriz com a rodada (132 com a data)

### 1999/00

- resultados anulados, fora do pacote: Benito (o CE Benito desistiu na parada de inverno e os jogos dele foram anulados (RSSSF, ando00.html: "CE Benito withdrew during the winter break; their matches were annulled; their record at the time of withdrawal: 7 1 0 6 5-27 3"); os 7 jogos ficam fora, como na tabela oficial (escopo aprovado em 23/12/2026))
- RSSSF rodada a rodada: 42 de 42 jogos da matriz com a rodada (42 com a data)
- Constel·lació Esportiva não está na temporada seguinte, mas não caiu: a FAF o proibiu de jogar 2000/01 e, em 21/11/2000, o rebaixou e suspendeu por sete anos, por compra de votos e irregularidades financeiras (RSSSF, ando00.html: "the Andorran FA first forbade Constel-lació to participate in the 2000/01 competition and on November 21, 2000, relegated the club and suspended it for seven (7!) years"); o Sporting d'Escaldes, 7º e último, ficou na 1ª divisão por isso

### 2000/01

- RSSSF rodada a rodada: 80 de 80 jogos da matriz com a rodada (80 com a data)

### 2001/02

- Encamp 3-3 FC Santa Coloma: a RSSSF dá o mando ao contrário (Santa Coloma 3-3 Encamp, rodada 2); sem uma 3ª fonte, fica o da matriz, com a rodada e a data da RSSSF
- Sporting Club d'Escaldes 0-4 Principat: a RSSSF dá o mando ao contrário (Principat 4-0 Sporting d'Escaldes, rodada 7); sem uma 3ª fonte, fica o da matriz, com a rodada e a data da RSSSF
- Principat 1-5 Sant Julià: a RSSSF dá o mando ao contrário (Sant Julia 5-1 Principat, rodada 11); sem uma 3ª fonte, fica o da matriz, com a rodada e a data da RSSSF
- FC Santa Coloma 1-1 Sant Julià: a RSSSF dá o mando ao contrário (Sant Julia 1-1 Santa Coloma, rodada 12); sem uma 3ª fonte, fica o da matriz, com a rodada e a data da RSSSF
- Rànger's 1-0 FC Santa Coloma: a RSSSF dá o mando ao contrário (Santa Coloma 0-1 Ranger's, rodada 6); sem uma 3ª fonte, fica o da matriz, com a rodada e a data da RSSSF
- RSSSF rodada a rodada: 80 de 80 jogos da matriz com a rodada (80 com a data)

### 2002/03

- o Sporting Club d'Escaldes, 9º e último da 1ª fase, caiu direto, sem jogar os grupos finais (a tabela da 1ª fase da Wikipédia: "Relegation to Segona Divisió"; a RSSSF, ando03.html, põe a linha dele abaixo do corte); a marca de rebaixado da Wikipédia nos grupos é só a do FC Cerni (Extremenya)
- RSSSF rodada a rodada: 96 de 96 jogos da matriz com a rodada (96 com a data)
- rebaixados (Extremenya, Sporting Club d'Escaldes) diferentes da marca da Wikipédia (Extremenya)

### 2003/04

- Rànger's 0-1 FC Santa Coloma: a RSSSF dá o mando ao contrário (Santa Coloma 1-0 Ranger's, rodada 11); sem uma 3ª fonte, fica o da matriz, com a rodada e a data da RSSSF
- RSSSF rodada a rodada: 80 de 80 jogos da matriz com a rodada (80 com a data)

### 2004/05

- RSSSF rodada a rodada: 80 de 80 jogos da matriz com a rodada (80 com a data)

### 2005/06

- Inter Club d'Escaldes x FC Santa Coloma (rodada 14): fica 0-5 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-1
- RSSSF rodada a rodada: 80 de 80 jogos da matriz com a rodada (80 com a data)

### 2006/07

- Sant Julià x Rànger's (rodada 15): fica 0-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-0
- RSSSF rodada a rodada: 80 de 80 jogos da matriz com a rodada (80 com a data)

### 2007/08

- RSSSF rodada a rodada: 80 de 80 jogos da matriz com a rodada (80 com a data)

### 2008/09

- ogol: 56 jogos da matriz com o mesmo par e placar no ogol (data, hora e rodada do ogol), 0 pelo par só; 24 jogos da matriz sem o jogo no ogol (ex.: Lusitanos x Principat, grupo do título)
- RSSSF rodada a rodada: 80 de 80 jogos da matriz com a rodada (80 com a data)
- artilheiro Norberto Urbani: clube Rànger's (outras fontes: FC Santa Coloma)

### 2009/10

- ogol: 55 jogos da matriz com o mesmo par e placar no ogol (data, hora e rodada do ogol), 1 pelo par só; 24 jogos da matriz sem o jogo no ogol (ex.: Lusitanos x FC Santa Coloma, grupo do título)
- placar diferente no ogol — Engordany x Encamp (2009-10-25): ogol 0-0, matriz da Wikipédia 0-5
- RSSSF rodada a rodada: 80 de 80 jogos da matriz com a rodada (80 com a data)

### 2010/11

- ogol: 78 jogos da matriz com o mesmo par e placar no ogol (data, hora e rodada do ogol), 2 pelo par só
- placar diferente no ogol — Casa Estrella del Benfica x Inter Club d'Escaldes (2011-01-30): ogol 1-4, matriz da Wikipédia 1-7
- placar diferente no ogol — FC Santa Coloma x Lusitanos (2011-01-30): ogol 3-1, matriz da Wikipédia 3-0
- Sant Julià x FC Santa Coloma (rodada 6): fica 0-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- RSSSF rodada a rodada: 80 de 80 jogos da matriz com a rodada (80 com a data)

### 2011/12

- ogol: 78 jogos da matriz com o mesmo par e placar no ogol (data, hora e rodada do ogol), 2 pelo par só
- placar diferente no ogol — FC Santa Coloma 1-1 Sant Julià: fica o mando da matriz, com a data do ogol (2012-04-01), que dá Sant Julià 1-1 FC Santa Coloma (a tabela cruzada do Play-off Pel Títol da RSSSF (ando2012.html) dá FC Santa Coloma 1-1 UE St. Julia, em casa do FC Santa Coloma, e UE St. Julia 3-0 FC Santa Coloma, como a matriz; o ogol dá os dois jogos em casa do Sant Julià (3-0 em 11/03/2012 e 1-1 em 01/04/2012))
- placar diferente no ogol — Rànger's x Principat (2012-04-01): "WO" no ogol, sem placar; a matriz da Wikipédia dá 0-3
- artilheiro: Victor Bernat 14 (Wikipédia (Primera Divisió, Top scorers), Wikipédia (es) (Primera División de Andorra 2011-12) ficha, Wikipédia (es) (Primera División de Andorra, Historial)), com fontes de dois sites ou mais; ficam de fora: Victor Cuadros 13 (Wikipédia (2011–12 Primera Divisió) ficha), uma fonte só (ou um site só)

### 2012/13

- 3 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- ogol: 77 jogos da matriz com o mesmo par e placar no ogol (data, hora e rodada do ogol), 3 pelo par só
- placar diferente no ogol — Encamp x Principat (2012-12-16): ogol 3-0, matriz da Wikipédia 1-6
- placar diferente no ogol — FC Santa Coloma x Engordany (2013-01-13): ogol 2-0, matriz da Wikipédia 2-1
- placar diferente no ogol — Inter Club d'Escaldes x Engordany (2013-04-14): "DA" no ogol, sem placar; a matriz da Wikipédia dá 3-0
- Encamp x Principat (rodada 11): fica 3-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-6
- Lusitanos x FC Santa Coloma (rodada 20): fica 1-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-0
- RSSSF rodada a rodada: 80 de 80 jogos da matriz com a rodada (80 com a data)

### 2013/14

- 3 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- ogol: 80 jogos da matriz com o mesmo par e placar no ogol (data, hora e rodada do ogol), 0 pelo par só
- RSSSF rodada a rodada: 80 de 80 jogos da matriz com a rodada (80 com a data)

### 2014/15

- ogol: 77 jogos da matriz com o mesmo par e placar no ogol (data, hora e rodada do ogol), 3 pelo par só
- placar diferente no ogol — Sant Julià x Ordino (2014-10-18): "DA" no ogol, sem placar; a matriz da Wikipédia dá 0-3
- placar diferente no ogol — Lusitanos x UE Santa Coloma (2015-04-12): ogol 2-2, matriz da Wikipédia 0-3
- placar diferente no ogol — Ordino x Encamp (2015-04-26): "DA" no ogol, sem placar; a matriz da Wikipédia dá 3-0
- RSSSF rodada a rodada: 80 de 80 jogos da matriz com a rodada (80 com a data)
- tabela da RSSSF x jogos — Encamp tabela [20, 7, 3, 10, 21, 34, 21] jogos [20, 7, 3, 10, 21, 34, 24] (a tabela da Wikipédia fecha com os jogos)
- artilheiro: a lista do transfermarkt é só da fase regular (fica fora do voto): Cristian Martínez 18
- artilheiro: Cristian Martínez 22 (Wikipédia (Primera Divisió, Top scorers), Wikipédia (es) (Primera División de Andorra 2014-15) ficha, Wikipédia (es) (Primera División de Andorra, Historial)), com fontes de dois sites ou mais; ficam de fora: Cristian Martínez 20 (Wikipédia (2014–15 Primera Divisió) ficha e tabela Top goalscorers), uma fonte só (ou um site só)

### 2015/16

- ogol: 79 jogos da matriz com o mesmo par e placar no ogol (data, hora e rodada do ogol), 1 pelo par só
- placar diferente no ogol — Penya Encarnada d'Andorra x Encamp (2016-04-29): ogol 3-0, matriz da Wikipédia 0-3
- RSSSF rodada a rodada: 80 de 80 jogos da matriz com a rodada (80 com a data)
- tabela da RSSSF x jogos — Penya Encarnada d'Andorra tabela [20, 1, 3, 16, 15, 58, 6] jogos [20, 1, 3, 16, 15, 58, 3] (a tabela da Wikipédia fecha com os jogos)
- artilheiro: a lista do transfermarkt é só da fase regular (fica fora do voto): Víctor Bernat 10, Josele 10
- artilheiro: Victor Bernat 12 (Wikipédia (Primera Divisió, Top scorers), Wikipédia (es) (Primera División de Andorra 2015-16) ficha, Wikipédia (es) (Primera División de Andorra, Historial)), com fontes de dois sites ou mais; ficam de fora: Aguilar Gómez 12 (Wikipédia (es) (Primera División de Andorra 2015-16) ficha), uma fonte só (ou um site só)

### 2016/17

- ogol: 107 jogos da matriz com o mesmo par e placar no ogol (data, hora e rodada do ogol), 1 pelo par só
- placar diferente no ogol — Jenlai x FC Santa Coloma (2016-11-06): "DA" no ogol, sem placar; a matriz da Wikipédia dá 0-3
- RSSSF rodada a rodada: 108 de 108 jogos da matriz com a rodada (108 com a data)
- artilheiro: a lista do transfermarkt é só da fase regular (fica fora do voto): Víctor Bernat 17

### 2017/18

- a ficha do artigo da Wikipédia dá 104 jogos, mas a RSSSF (ando2018.html) tem as 21 rodadas da fase regular (84 jogos) e os dois grupos finais (12 e 12), o ogol também, e as tabelas fecham com os 108
- 12 jogos da fase grupo do título pelo ogol (o artigo da Wikipédia só traz a tabela do grupo, sem a matriz)
- 12 jogos da fase grupo de rebaixamento pelo ogol (o artigo da Wikipédia só traz a tabela do grupo, sem a matriz)
- ogol: 83 jogos da matriz com o mesmo par e placar no ogol (data, hora e rodada do ogol), 1 pelo par só
- placar diferente no ogol — Inter Club d'Escaldes x Engordany (2017-12-10): ogol 1-1, matriz da Wikipédia 1-0
- Inter Club d'Escaldes x Engordany (rodada 12): fica 1-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-0
- RSSSF rodada a rodada: 108 de 108 jogos da matriz com a rodada (108 com a data)
- artilheiro: a lista do transfermarkt é só da fase regular (fica fora do voto): Josele 8, Vincent Ramaël 8

### 2018/19

- ogol: 108 jogos da matriz com o mesmo par e placar no ogol (data, hora e rodada do ogol), 0 pelo par só
- RSSSF rodada a rodada: 108 de 108 jogos da matriz com a rodada (108 com a data)
- artilheiro: a lista do transfermarkt é só da fase regular (fica fora do voto): Nicolás Medina 10
- artilheiro: Nico Medina 10 (Wikipédia (Primera Divisió, Top scorers), Wikipédia (es) (Primera División de Andorra 2018-19) tabela Máximos goleadores, Wikipédia (es) (Primera División de Andorra, Historial), ogol (estatísticas da edição)); Genís Soldevila 10 (Wikipédia (es) (Primera División de Andorra 2018-19) tabela Máximos goleadores, ogol (estatísticas da edição)); Enric Pi 10 (Wikipédia (es) (Primera División de Andorra 2018-19) tabela Máximos goleadores, ogol (estatísticas da edição)), com fontes de dois sites ou mais; ficam de fora: Joel Méndez 10 (Wikipédia (es) (Primera División de Andorra 2018-19) tabela Máximos goleadores), uma fonte só (ou um site só)

### 2019/20

- temporada encurtada pela covid: parada em março, depois da 18ª rodada, e retomada em 05/07/2020; a fase regular foi até a 21ª rodada e os grupos finais tiveram um turno só (RSSSF, ando2020.html: "played as a single round robin"); a temporada terminou (sem a marca de interrompida, escopo aprovado em 23/12/2026)
- Atlètic Club x UE Engordany (16ª rodada): abandonado aos 66 minutos, 0-0, em 23/02/2020, e completado em 04/03 (os 24 minutos que faltavam), 1-1 (RSSSF: "abandoned at 0-0 in 66'", "remaining 24'"); fica o 1-1, na data em que terminou
- ogol: 96 jogos da matriz com o mesmo par e placar no ogol (data, hora e rodada do ogol), 0 pelo par só
- placar diferente na RSSSF — Atlètic Club d'Escaldes x Ordino (rodada 24): matriz 5-0, RSSSF 4-0 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 96 de 96 jogos da matriz com a rodada (96 com a data)
- tabela da RSSSF x jogos — Atlètic Club d'Escaldes tabela [24, 8, 6, 10, 31, 29, 30] jogos [24, 8, 6, 10, 32, 29, 30] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Ordino tabela [24, 2, 3, 19, 15, 63, 9] jogos [24, 2, 3, 19, 15, 64, 9] (a tabela da Wikipédia fecha com os jogos)
- artilheiro: a lista do transfermarkt é só da fase regular (fica fora do voto): Genís Soldevila 14
- artilheiro: Genís Soldevila 16 (Wikipédia (Primera Divisió, Top scorers), Wikipédia (es) (Primera División de Andorra, Historial), ogol (estatísticas da edição)), com fontes de dois sites ou mais; ficam de fora: Genís Soldevila 14 (Wikipédia (2019–20 Primera Divisió) ficha), uma fonte só (ou um site só); Genís Soldevila 17 (Wikipédia (es) (Primera División de Andorra 2019-20) ficha), uma fonte só (ou um site só)

### 2020/21

- ogol: 79 jogos da matriz com o mesmo par e placar no ogol (data, hora e rodada do ogol), 1 pelo par só
- placar diferente no ogol — Carroi x Penya Encarnada d'Andorra (2020-11-29): "DA" no ogol, sem placar; a matriz da Wikipédia dá 0-3
- RSSSF rodada a rodada: 80 de 80 jogos da matriz com a rodada (80 com a data)
- artilheiro: Guillaume Lopez com 16 gols na ficha do artigo e 11 na tabela "Top goalscorers" (fica o da ficha)
- artilheiro: a lista do transfermarkt é só da fase regular (fica fora do voto): Guillaume Lopez 11
- artilheiro: Guillaume Lopez 16 (Wikipédia (2020–21 Primera Divisió) ficha e tabela Top goalscorers, Wikipédia (es) (Primera División de Andorra 2020-21) ficha, Wikipédia (es) (Primera División de Andorra, Historial), ogol (estatísticas da edição)), com fontes de dois sites ou mais; ficam de fora: Guillaume Lopez 11 (Wikipédia (Primera Divisió, Top scorers)), uma fonte só (ou um site só)

### 2021/22

- ogol: 108 jogos da matriz com o mesmo par e placar no ogol (data, hora e rodada do ogol), 0 pelo par só
- RSSSF rodada a rodada: 108 de 108 jogos da matriz com a rodada (108 com a data)
- artilheiro: a lista do transfermarkt é só da fase regular (fica fora do voto): Guillaume Lopez 12
- artilheiro: Guillaume López 21 (Wikipédia (es) (Primera División de Andorra 2021-22) ficha, Wikipédia (es) (Primera División de Andorra, Historial), ogol (estatísticas da edição)), com fontes de dois sites ou mais; ficam de fora: Jaime Grondona 14 (Wikipédia (2021–22 Primera Divisió) ficha e tabela Top goalscorers, Wikipédia (Primera Divisió, Top scorers)), uma fonte só (ou um site só); Guillaume Lopez 14 (Wikipédia (2021–22 Primera Divisió) ficha e tabela Top goalscorers, Wikipédia (Primera Divisió, Top scorers)), uma fonte só (ou um site só)

### 2022/23

- a UE Engordany, 7ª, perdeu a barragem (Partit de Promoció, fora do pacote) para o CE Carroi (RSSSF, ando2023.html: "CE Carroi promoted, UE Engordany relegated"); a marca de rebaixado da Wikipédia é só a do 8º
- ogol: 86 jogos da matriz com o mesmo par e placar no ogol (data, hora e rodada do ogol), 26 pelo par só
- placar diferente no ogol — Atlètic Club d'Escaldes 0-2 UE Santa Coloma: fica UE Santa Coloma 2-0 Atlètic Club d'Escaldes (2023-02-05), o mando das rodadas da RSSSF e do ogol; a matriz da Wikipédia o inverte
- placar diferente no ogol — Engordany 1-1 UE Santa Coloma: fica UE Santa Coloma 1-1 Engordany (2023-02-26), o mando das rodadas da RSSSF e do ogol; a matriz da Wikipédia o inverte
- placar diferente no ogol — Inter Club d'Escaldes 2-1 Atlètic Club d'Escaldes: fica Atlètic Club d'Escaldes 1-2 Inter Club d'Escaldes (2023-05-21), o mando das rodadas da RSSSF e do ogol; a matriz da Wikipédia o inverte
- placar diferente no ogol — Ordino 1-3 UE Santa Coloma: fica UE Santa Coloma 3-1 Ordino (2023-03-12), o mando das rodadas da RSSSF e do ogol; a matriz da Wikipédia o inverte
- placar diferente no ogol — Sant Julià 0-2 Engordany: fica Engordany 2-0 Sant Julià (2023-02-05), o mando das rodadas da RSSSF e do ogol; a matriz da Wikipédia o inverte
- placar diferente no ogol — UE Santa Coloma 1-1 Penya Encarnada d'Andorra: fica Penya Encarnada d'Andorra 1-1 UE Santa Coloma (2023-01-29), o mando das rodadas da RSSSF e do ogol; a matriz da Wikipédia o inverte
- placar diferente no ogol — UE Santa Coloma 3-1 Sant Julià: fica Sant Julià 1-3 UE Santa Coloma (2022-11-22), o mando das rodadas da RSSSF e do ogol (que dá 0-3); a matriz da Wikipédia o inverte
- placar diferente no ogol — Atlètic Club d'Escaldes 1-0 FC Santa Coloma: fica FC Santa Coloma 0-1 Atlètic Club d'Escaldes (2023-04-02), o mando das rodadas da RSSSF e do ogol; a matriz da Wikipédia o inverte
- placar diferente no ogol — Atlètic Club d'Escaldes 3-1 UE Santa Coloma: fica UE Santa Coloma 1-3 Atlètic Club d'Escaldes (2023-04-23), o mando das rodadas da RSSSF e do ogol; a matriz da Wikipédia o inverte
- placar diferente no ogol — Engordany 1-2 UE Santa Coloma: fica UE Santa Coloma 2-1 Engordany (2022-11-13), o mando das rodadas da RSSSF e do ogol; a matriz da Wikipédia o inverte
- placar diferente no ogol — Inter Club d'Escaldes 2-2 Atlètic Club d'Escaldes: fica Atlètic Club d'Escaldes 2-2 Inter Club d'Escaldes (2022-12-11), o mando das rodadas da RSSSF e do ogol; a matriz da Wikipédia o inverte
- placar diferente no ogol — Inter Club d'Escaldes 3-0 Engordany: fica Engordany 0-3 Inter Club d'Escaldes (2023-04-02), o mando das rodadas da RSSSF e do ogol (que dá DA); a matriz da Wikipédia o inverte
- placar diferente no ogol — Ordino 1-1 Atlètic Club d'Escaldes: fica Atlètic Club d'Escaldes 1-1 Ordino (2023-04-16), o mando das rodadas da RSSSF e do ogol; a matriz da Wikipédia o inverte
- placar diferente no ogol — Ordino 0-1 FC Santa Coloma: fica FC Santa Coloma 1-0 Ordino (2022-11-13), o mando das rodadas da RSSSF e do ogol; a matriz da Wikipédia o inverte
- placar diferente no ogol — Penya Encarnada d'Andorra 0-8 Inter Club d'Escaldes: fica Inter Club d'Escaldes 8-0 Penya Encarnada d'Andorra (2022-11-13), o mando das rodadas da RSSSF e do ogol; a matriz da Wikipédia o inverte
- ... e mais 11 diferenças com o ogol
- RSSSF rodada a rodada: 112 de 112 jogos da matriz com a rodada (112 com a data)
- rebaixados (Engordany, Sant Julià) diferentes da marca da Wikipédia (Sant Julià)
- artilheiro: Guillaume Lopez 15 (Wikipédia (es) (Primera División de Andorra 2022-23) ficha, Wikipédia (es) (Primera División de Andorra, Historial), transfermarkt (torschuetzenliste)), com fontes de dois sites ou mais; ficam de fora: Faysal Chouaib 19 (Wikipédia (2022–23 Primera Divisió) ficha), uma fonte só (ou um site só); Guillaume Lopez 16 (ogol (estatísticas da edição)), uma fonte só (ou um site só)

### 2023/24

- ogol: 134 jogos da matriz com o mesmo par e placar no ogol (data, hora e rodada do ogol), 1 pelo par só
- placar diferente no ogol — Atlètic Amèrica 2-4 FC Santa Coloma: fica FC Santa Coloma 4-2 Atlètic Amèrica (2024-03-10), o mando das rodadas da RSSSF e do ogol; a matriz da Wikipédia o inverte
- RSSSF rodada a rodada: 135 de 135 jogos da matriz com a rodada (135 com a data)
- artilheiro: Guillaume López 20 (Wikipédia (es) (Primera División de Andorra 2023-24) tabela Máximos goleadores, Wikipédia (es) (Primera División de Andorra, Historial), ogol (estatísticas da edição), transfermarkt (torschuetzenliste)), com fontes de dois sites ou mais; ficam de fora: Domi Berlanga 14 (Wikipédia (2023–24 Primera Divisió) ficha), uma fonte só (ou um site só); Faysal Chouaib 19 (Wikipédia (Primera Divisió, Top scorers)), uma fonte só (ou um site só)

### 2024/25

- Penya Encarnada d'Andorra x Atlètic Club d'Escaldes: derrota para os dois (1ª rodada (15/09/2024): os dois clubes não tinham jogadores inscritos suficientes (RSSSF, ando2025.html: "awarded 0-3 loss to both clubs as neither showed with sufficiently many registered players; Penya Encarnada 3 points deducted"; Wikipédia: "Match annulled and considered a loss to both teams"); as tabelas da Wikipédia e da RSSSF contam o 0-3 para cada um (RSSSF: "two more losses than wins and overall goal difference -6"); no ogol, 0-0)
- ogol: 131 jogos da matriz com o mesmo par e placar no ogol (data, hora e rodada do ogol), 4 pelo par só
- placar diferente no ogol — Atlètic Club d'Escaldes x Ordino (2025-02-15): ogol 3-0, matriz da Wikipédia 4-0
- placar diferente no ogol — La Massana x Esperança d'Andorra (2024-12-11): ogol 3-0, matriz da Wikipédia 5-0
- placar diferente no ogol — FC Santa Coloma x Esperança d'Andorra (2025-01-19): ogol 3-2, matriz da Wikipédia 4-0
- La Massana x Esperança d'Andorra (rodada 11): fica 3-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 5-0
- FC Santa Coloma x Esperança d'Andorra (rodada 13): fica 3-2 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 4-0
- Atlètic Club d'Escaldes x Ordino (rodada 17): fica 3-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 4-0
- RSSSF rodada a rodada: 135 de 135 jogos da matriz com a rodada (135 com a data)
- artilheiro: a ficha do artigo dá Guillaume López com 11 gols (de antes do fim da temporada); fica a tabela "Top scorers" do artigo, com a classificação final ("Final standings", pelo Flashscore): Guillaume Lopez, 24
- artilheiro: Guillaume López 20 (Wikipédia (es) (Primera División de Andorra 2024-25) tabela Máximos goleadores, Wikipédia (es) (Primera División de Andorra, Historial), transfermarkt (torschuetzenliste)), com fontes de dois sites ou mais; ficam de fora: Guillaume Lopez 24 (Wikipédia (2024–25 Primera Divisió) tabela Top goalscorers), uma fonte só (ou um site só); Armando León 20 (Wikipédia (es) (Primera División de Andorra 2024-25) tabela Máximos goleadores, Wikipédia (es) (Primera División de Andorra, Historial)), uma fonte só (ou um site só); Guillaume Lopez 21 (ogol (estatísticas da edição)), uma fonte só (ou um site só)

### 2025/26

- resultados anulados, fora do pacote: Pas de la Casa (o FC Pas de la Casa saiu da liga e os jogos dele foram anulados (RSSSF, ando2026.html: "withdrew before start of season"; Wikipédia: "On 5 November 2025, the competition committee expelled Pas de la Casa from the league after they missed their first match and played the following two with only 13 players officially registered"); os 27 jogos dele no ogol vêm como "ANU" e ficam fora, como na tabela oficial (escopo aprovado em 23/12/2026))
- 27 jogos do Pas de la Casa no ogol ficam fora do pacote (resultados anulados: FORA_ANULADOS)
- ogol: 107 jogos da matriz com o mesmo par e placar no ogol (data, hora e rodada do ogol), 1 pelo par só; 2 jogos da matriz sem o jogo no ogol (ex.: Rànger's x UE Santa Coloma, liga)
- placar diferente no ogol — Carroi x FC Santa Coloma (2026-03-01): ogol 0-2, matriz da Wikipédia 2-1
- Rànger's 0-1 UE Santa Coloma: jogo a mais na matriz da Wikipédia (o ogol tem os jogos da fase sem este, e sem ele as tabelas fecham melhor): fora do pacote
- Penya Encarnada d'Andorra 1-0 Esperança d'Andorra: jogo a mais na matriz da Wikipédia (o ogol tem os jogos da fase sem este, e sem ele as tabelas fecham melhor): fora do pacote
- Carroi x FC Santa Coloma (2026-03-01): fica 0-2 pelo ogol, que fecha com as tabelas; a matriz da Wikipédia dá 2-1
- tabela da RSSSF x jogos — UE Santa Coloma tabela [24, 14, 6, 4, 42, 16, 48] jogos [24, 15, 6, 3, 45, 13, 51] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Esperança d'Andorra tabela [24, 3, 5, 16, 18, 44, 14] jogos [24, 2, 5, 17, 15, 47, 11] (a tabela da Wikipédia fecha com os jogos)
- UE Santa Coloma não está na temporada seguinte, mas não caiu: 2º colocado, não caiu em campo: a tabela da Wikipédia o marca como rebaixado à Segona Divisió de 2026/27 ("Relegation to the 2026–27 Segona Divisió"), com a nota "UE Santa Coloma and Rànger's failed to obtain a UEFA license"; o calendário de 2026/27 do ogol não o tem (e tem o Sporting Club d'Escaldes, 2º da Segona Divisió, no lugar); nenhuma fonte dá o motivo inteiro (a licença?), a confirmar
- rebaixados (—) diferentes da marca da Wikipédia (UE Santa Coloma)
- artilheiro: Borja Arellano 17 (Wikipédia (2025–26 Primera Divisió) ficha, transfermarkt (torschuetzenliste)), com fontes de dois sites ou mais; ficam de fora: Borja Arellano 18 (Wikipédia (es) (Primera División de Andorra 2025-26) ficha, Wikipédia (es) (Primera División de Andorra, Historial), ogol (estatísticas da edição)), o mesmo jogador com outro número e o mesmo número de sites que o de 17: fica o da fonte preferida (Wikipédia (2025–26 Primera Divisió) ficha)
- artilheiro Borja Arellano: jogou por dois clubes na temporada (ogol: Inter Escaldes, UE Santa Coloma); fica Inter Club d'Escaldes, o clube que as fontes dão

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_and.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/and-1/wikipedia/_redirecionamentos.json`) e os links das tabelas de cada temporada. Os nomes de patrocínio dos anos 1990 e 2000 (Don Pernil e Pidasa Santa Coloma, Charlot e Don Denis Principat, Matecosa Sant Julià, Construccions Modernes e CM Inter, Encamp Dicoansa e Gran Valira, Pizzeria Venècia Ranger's, La Posa Lusitans) são os clubes que as tabelas da Wikipédia ligam, casados com a RSSSF pelos números. 1997/98, os nomes só de patrocínio da RSSSF (Joieries Aurum, Cava Benito, Magatzems Lima, Assegurances Doval, "FC Andorra"): a Wikipédia dá os clubes (Engolasters, Benito, Deportivo La Massana, Gimnàstic Valira, Veterans d'Andorra), com os mesmos números.
- O Sporting Engordany (1995/96 a 1997/98) é o Sporting Club d'Escaldes (o artigo: "Founded as Sporting Club d'Engordany in 1977 ... was renamed in 1998"); a RSSSF anota o Sporting d'Escaldes de 1998/99 como "formerly Spordany Juvenil", mas os dois jogaram juntos em 1995/96 e 1996/97, e o Spordany Juvenil fica separado. O Francfurt Cerni e o FC Cerni são a UE Extremenya (redirecionamento; "founded in 1998 as CE Cerni").
- O "Veterans Andorra" de 1996/97 e 1997/98, que a Wikipédia liga ao artigo FC Andorra (o clube da liga espanhola), fica com chave própria (Veterans d'Andorra): o artigo do FC Andorra não fala dele. A confirmar.
- O FC Santa Coloma e o UE Santa Coloma ficam com a sigla na chave (sem ela, os dois seriam "Santa Coloma"). Links vermelhos (sem artigo), com a chave pelo título do link: Aldosa (o Montanbaldosa de 1995/96), Benito, Engolasters, Gimnàstic Valira, Les Bons, Deportivo La Massana, Spordany Juvenil; sem link: Construccions Emprim.
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`, com a faixa de temporadas dos nomes curtos que mudam de clube: o "Engordany" é o Sporting até 1997/98); os nomes curtos das rodadas da RSSSF entre os clubes da temporada (`nome_rs_curto`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **1994/95:** só o campeão; nenhuma fonte tem a tabela nem os jogos. **1995/96:** só a tabela final (RSSSF e Wikipédia).
- **Datas:** 1996/97, 49 jogos sem data, 1997/98, 56 jogos sem data (em 1996/97, a RSSSF não dá a data de algumas rodadas; em 1997/98, ela só tem as rodadas 12 a 22). A hora só vem do ogol, desde 2008/09 (em 2008/09 e 2009/10, só na 1ª fase).
- **Intervalo de datas (D-228, Guilherme, 25/12/2026):** 6 jogos com só o intervalo de datas na RSSSF (a rodada 5 de 1996/97, "Round 5 [Dec 17-20]"): 6 sem data, com "data entre 17 e 20/12 (a página dá só o intervalo)" na observação, 0 com a data exata de outra fonte (0 fora do intervalo); não há outra fonte de datas em 1996/97. Os outros intervalos das páginas da RSSSF ("[Nov 21-22]" em ando00.html, "[Mar 30 and Apr 6]" em ando2011.html) são da copa e da 2ª divisão.
- **Duas datas possíveis (PE-61, Guilherme, 26/12/2026):** 6 jogos com duas datas possíveis da rodada na RSSSF (uma das duas, não um intervalo: a rodada 12 de 1996/97, "[Mar 9 or 16]"): 6 sem data, com "data 09/03 ou 16/03 (a página dá as duas)" na observação, 0 com a data exata de outra fonte (0 em outro dia); não há outra fonte de datas em 1996/97. O outro "or" das páginas da RSSSF ("First Legs [Mar 9 or 12]" em ando00.html) é das quartas de final da copa.
- **Hora de manhã (conferida em 25/12/2026):** os 3 jogos antes das 11:00 são UE Santa Coloma x FC Santa Coloma (25/10/2009, 10:30), Inter Club d'Escaldes x Penya Encarnada (16/05/2025, 10:30) e Rànger's x Carroi (12/10/2025, 10:00); nenhum é de 2023/24. O calendário do transfermarkt (gesamtspielplan AND1, na hora da Europa Central) dá as mesmas horas nos dois de 2024/25 e 2025/26; o de 2009/10 fica com a hora do ogol, sem outra fonte (o transfermarkt só tem a liga desde 2014/15). Ficam como estão.
- **Autores dos gols:** a RSSSF não os traz na liga, a ESPN não tem a liga e o ogol só tem fichas parciais: nenhum gol com o autor. Sem cartões.
- **Artilheiros:** sem nenhuma fonte em 1994/95, 1995/96, 1998/99, 1999/00, 2000/01, 2001/02, 2002/03, 2004/05, 2005/06, 2007/08 (a RSSSF só tem a linha "Topscorer" em 1996/97, 1997/98 e 2003/04, as Wikipédias deixam essas temporadas em branco, o ogol não tem os autores dos gols antes de 2016/17 e o transfermarkt não tem a liga antes de 2014/15).
