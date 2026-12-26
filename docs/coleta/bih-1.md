# Campeonato Bósnio — coleta de dados

Gerado por `python coleta/bih-1/importar.py`. Pacote em `data/coleta/bih-1/pacote/`.

**Edições:** 32, de 1994/95 a 2025/26: os títulos nacionais reconhecidos pela federação (N/FSBiH) e pela RSSSF (escopo A, Guilherme, 22/12/2026). 1994/95: o torneio curto da NSBiH (grupos regionais, rodada preliminar e grupo final em Zenica). 1995/96 a 1999/00: a 1ª liga da NSBiH (só os clubes bosníacos); em 1997/98 e 1999/00, o play-off do título com os clubes croatas (Herceg-Bosna) é a fase final da edição; em 1998/99 o play-off foi cancelado e o campeão é o 1º da liga. 2000/01 e 2001/02: a Premijer Liga da Federação (bosníacos e croatas). Desde 2002/03, a Premijer Liga nacional (com os clubes da Republika Srpska). 2019/20 interrompida pela covid-19, com o Sarajevo declarado campeão. Ficam de fora as ligas da Herceg-Bosna e da Republika Srpska (sem os jogos nas fontes), o play-off da Intertoto de 1999/00, as barragens com a 2ª divisão e 2026/27.

**Total:** 7379 jogos (6883 com data, 7195 com rodada), 18869 gols, 61 clubes. Gols com autor: 22, só os das fichas da Wikipédia do play-off de 1997/98 e 1999/00. Sem a ESPN e sem o football-data (não têm a liga bósnia): sem cartões.

**Intervalo de datas (D-228, D-245 e D-246, 25 e 26/12/2026):** 31 jogos sob intervalo de datas nas rodadas da RSSSF (2000/01, "Round 41 [Jun 9,10]"; 2002/03, "Round 24 [Mar 15,16]" e "Round 29 [Apr 19,20]"): 11 (2000/01, sem outra fonte) ficam sem data, com "data entre ... (a página dá só o intervalo)" na observação; 20 (2002/03) ficam com o dia do ogol, que põe os 10 jogos de cada intervalo no 1º dia (o transfermarkt também), com "(...; dia do ogol)" (D-245, no lugar da PE-58 de 25/12). Dia marcado "?" na página (D-246): 1 jogo com o dia, com "data incerta".

**Fontes:**
- ogol (zerozero: "liga-bosnia"): base dos jogos desde 2002/03, com data, hora (convertida do horário de Brasília para a hora local) e rodada (2000/01 e 2001/02 vêm vazias; antes, não há edição); calendários em `data/cache/ogol-bih-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1995/96 a 2001/02; depois, conferência jogo a jogo), os quadros de resultados com data (1994/95 e os grupos do play-off de 1999/00), as fichas (o play-off de 1997/98 e a final de 1999/00, com autores dos gols, estádio, público e árbitro), as tabelas (ordem oficial, punições, notas) e os artilheiros (a ficha do artigo e a tabela "Top goalscorers");
- RSSSF: a página de cada temporada (tablesb/bih95.html a bih09.html, bih2010.html a bih2026.html): as tabelas e os jogos rodada a rodada (de 1995/96 a 2001/02, a rodada e a data dos jogos da matriz, e o 3º placar quando a matriz não fecha com as tabelas; desde 2002/03, voto na conferência do ogol e conferência das datas); a lista de campeões (bihchamp.html).

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo. 3 pontos por vitória em todas as temporadas.

**Formatos:** 1994/95, grupos regionais, rodada preliminar e grupo final (a classificação soma as fases: o grupo final, os eliminados na preliminar e os outros). 1995/96 a 1999/00, liga de 16 em turno e returno; 1997/98 e 1999/00, depois, o play-off do título (dois grupos e a final; a classificação traz o campeão e o vice da final, os outros do play-off e o resto da liga, com os números somados). 2000/01, 22 clubes; 2001/02, 16; 2002/03, 20; 2003/04 a 2015/16, 16 em turno e returno. 2016/17 e 2017/18 ("Liga 12"): fase regular de 22 rodadas e depois o grupo do título e o de rebaixamento, com os pontos da fase regular. 2018/19 a 2024/25, 12 em três turnos; 2025/26, 10 em quatro turnos. 2019/20 parou na 22ª rodada (covid-19): a tabela valeu como final, o Sarajevo foi declarado campeão e os dois últimos caíram.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 41 tabelas, confronto direto em 3, número de vitórias em 0).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1994/95 | 22 | 60 | 198 | 0 | 9 / 1 | Čelik Zenica | — |
| 1995/96 | 16 | 240 | 666 | 0 | 0 / 2 | Čelik Zenica | — |
| 1996/97 | 16 | 240 | 651 | 0 | 2 / 0 | Čelik Zenica | — |
| 1997/98 | 18 | 247 | 653 | 20 | 2 / 4 | Željezničar Sarajevo | — |
| 1998/99 | 16 | 240 | 585 | 0 | 2 / 0 | Sarajevo | — |
| 1999/00 | 19 | 266 | 687 | 2 | 6 / 0 | Brotnjo | — |
| 2000/01 | 22 | 462 | 1386 | 0 | 2 / 0 | Željezničar Sarajevo | — |
| 2001/02 | 16 | 240 | 603 | 0 | 2 / 0 | Željezničar Sarajevo | — |
| 2002/03 | 20 | 380 | 1071 | 0 | 1 / 1 | Leotar | — |
| 2003/04 | 16 | 240 | 657 | 0 | 2 / 0 | Široki Brijeg | — |
| 2004/05 | 16 | 240 | 589 | 0 | 2 / 0 | Zrinjski Mostar | Borac Banja Luka -1 pontos |
| 2005/06 | 16 | 240 | 636 | 0 | 1 / 1 | Široki Brijeg | — |
| 2006/07 | 16 | 240 | 661 | 0 | 1 / 1 | Sarajevo | Zrinjski Mostar -1 pontos |
| 2007/08 | 16 | 240 | 656 | 0 | 2 / 0 | Modriča | — |
| 2008/09 | 16 | 240 | 612 | 0 | 0 / 2 | Zrinjski Mostar | — |
| 2009/10 | 16 | 240 | 591 | 0 | 1 / 1 | Željezničar Sarajevo | — |
| 2010/11 | 16 | 240 | 599 | 0 | 2 / 0 | Borac Banja Luka | — |
| 2011/12 | 16 | 240 | 600 | 0 | 2 / 0 | Željezničar Sarajevo | — |
| 2012/13 | 16 | 240 | 559 | 0 | 1 / 1 | Željezničar Sarajevo | — |
| 2013/14 | 16 | 240 | 583 | 0 | 2 / 0 | Zrinjski Mostar | Slavija Sarajevo -3 pontos |
| 2014/15 | 16 | 240 | 536 | 0 | 1 / 1 | Sarajevo | — |
| 2015/16 | 16 | 240 | 551 | 0 | 2 / 0 | Zrinjski Mostar | — |
| 2016/17 | 12 | 192 | 429 | 0 | 6 / 0 | Zrinjski Mostar | — |
| 2017/18 | 12 | 192 | 459 | 0 | 6 / 0 | Zrinjski Mostar | — |
| 2018/19 | 12 | 198 | 439 | 0 | 1 / 1 | Sarajevo | — |
| 2019/20 | 12 | 132 | 328 | 0 | 2 / 0 | Sarajevo | Čelik Zenica -3 pontos |
| 2020/21 | 12 | 198 | 476 | 0 | 2 / 0 | Borac Banja Luka | — |
| 2021/22 | 12 | 198 | 451 | 0 | 2 / 0 | Zrinjski Mostar | Velež Mostar -3 pontos |
| 2022/23 | 12 | 198 | 489 | 0 | 2 / 0 | Zrinjski Mostar | — |
| 2023/24 | 12 | 198 | 551 | 0 | 2 / 0 | Borac Banja Luka | Sarajevo -3 pontos |
| 2024/25 | 12 | 198 | 528 | 0 | 2 / 0 | Zrinjski Mostar | Sloboda Tuzla -3 pontos |
| 2025/26 | 10 | 180 | 389 | 0 | 2 / 0 | Borac Banja Luka | — |

## Conferência e ocorrências, temporada a temporada

### 1994/95

- a liga de 1995/96 foi formada com 16 clubes; os 7 de 1994/95 que não estão nela (Bosna Visoko, Slaven Živinice, Rudar Zenica, Natron Maglaj, Budućnost Banovići, Vrbanjuša Sarajevo e Usora Žabljak) ficam como não rebaixados (D-18): foi um torneio de guerra, e nenhuma fonte dá queda em campo (decisão do Guilherme de 24/12/2026; antes, ficavam como rebaixados pela regra de quem não está na seguinte)
- os grupos regionais (e o grupo final, em Zenica) foram jogados numa cidade só; o mando dos quadros da Wikipédia e o da RSSSF diferem em 17 jogos: fica o da Wikipédia, que dá as datas
- Natron Maglaj x Olimpik (Tuzla): "n.p." na Wikipédia ("n/p" na RSSSF), não jogado; as tabelas dão 4 jogos aos dois: fora do pacote
- grupos: 33 de 50 jogos iguais aos da RSSSF (par, mando e placar); mando invertido na RSSSF em 16 (fica o da Wikipédia, que dá a data): Budućnost Banovići 3-0 Đerzelez (RSSSF: ZSK 0-3 Buducnost); Zmaj od Bosne 3-0 Željezničar Sarajevo (RSSSF: Zeljeznicar 0-3 Zmaj od Bosne); Usora Žabljak 0-3 Zmaj od Bosne (RSSSF: Zmaj od Bosne 3-0 Usora); Rudar Breza 4-2 Usora Žabljak (RSSSF: Usora 2-4 Rudar	(Breza)); Đerzelez 2-3 Usora Žabljak (RSSSF: Usora 3-2 ZSK); Bosna Visoko 1-1 Radnički Lukavac (RSSSF: Lukavac 1-1 Bosna); Rudar Kakanj 0-1 Bosna Visoko (RSSSF: Bosna 1-0 Rudar (Kakanj)); Radnički Lukavac 0-3 Sarajevo (RSSSF: Sarajevo 3-0 Lukavac); Iskra Bugojno 0-4 Bosna Visoko (RSSSF: Bosna 4-0 Iskra); Olimpik 2-1 Gradina (RSSSF: Gradina 1-2 Olimpik); Travnik 4-7 Gradina (RSSSF: Gradina 7-4 Travnik); Turbina Jablanica 0-1 Olimpik (RSSSF: Olimpik 1-0 Turbina); Sloboda Tuzla 2-0 Turbina Jablanica (RSSSF: Turbina 0-2 Sloboda); Olimpik 1-1 Travnik (RSSSF: Travnik 1-1 Olimpik); Gradina 5-0 Natron Maglaj (RSSSF: Natron 0-5 Gradina); Gradina 3-2 Sloboda Tuzla (RSSSF: Sloboda 2-3 Gradina); placar diferente em 1: Natron Maglaj 3-4 Sloboda Tuzla (RSSSF: Sloboda 3-1 Natron)
- grupos: placar diferente entre a Wikipédia e a RSSSF (fica o da Wikipédia; conferir na revisão)
- rodada preliminar: 4 de 4 jogos iguais aos da RSSSF (par, mando e placar)
- grupo final: 5 de 6 jogos iguais aos da RSSSF (par, mando e placar); mando invertido na RSSSF em 1 (fica o da Wikipédia, que dá a data): Sarajevo 1-0 Bosna Visoko (RSSSF: Bosna 0-1 Sarajevo)
- tabela (Tuzla) da RSSSF x jogos — Sloboda Tuzla tabela [5, 4, 0, 1, 19, 5, 12] jogos [5, 4, 0, 1, 20, 7, 12] (a tabela da Wikipédia fecha com os jogos)
- tabela (Tuzla) da RSSSF x jogos — Natron Maglaj tabela [4, 2, 0, 2, 7, 10, 6] jogos [4, 2, 0, 2, 9, 11, 6] (a tabela da Wikipédia fecha com os jogos)
- tabela (Tuzla) da RSSSF x jogos — Travnik tabela [5, 0, 1, 4, 10, 22, 4] jogos [5, 1, 1, 3, 10, 22, 4] (a tabela da Wikipédia fecha com os jogos)
- Bosna Visoko não está na temporada seguinte, mas não caiu: torneio de guerra; nenhuma fonte dá queda em campo; decisão do Guilherme de 24/12/2026 (a liga de 1995/96 foi formada com 16 clubes, e a Wikipédia e a RSSSF não falam em rebaixamento no torneio de 1994/95)
- Slaven Živinice não está na temporada seguinte, mas não caiu: torneio de guerra; nenhuma fonte dá queda em campo; decisão do Guilherme de 24/12/2026 (a liga de 1995/96 foi formada com 16 clubes, e a Wikipédia e a RSSSF não falam em rebaixamento no torneio de 1994/95)
- Rudar Zenica não está na temporada seguinte, mas não caiu: torneio de guerra; nenhuma fonte dá queda em campo; decisão do Guilherme de 24/12/2026 (a liga de 1995/96 foi formada com 16 clubes, e a Wikipédia e a RSSSF não falam em rebaixamento no torneio de 1994/95)
- Natron Maglaj não está na temporada seguinte, mas não caiu: torneio de guerra; nenhuma fonte dá queda em campo; decisão do Guilherme de 24/12/2026 (a liga de 1995/96 foi formada com 16 clubes, e a Wikipédia e a RSSSF não falam em rebaixamento no torneio de 1994/95)
- Budućnost Banovići não está na temporada seguinte, mas não caiu: torneio de guerra; nenhuma fonte dá queda em campo; decisão do Guilherme de 24/12/2026 (a liga de 1995/96 foi formada com 16 clubes, e a Wikipédia e a RSSSF não falam em rebaixamento no torneio de 1994/95)
- Vrbanjuša Sarajevo não está na temporada seguinte, mas não caiu: torneio de guerra; nenhuma fonte dá queda em campo; decisão do Guilherme de 24/12/2026 (a liga de 1995/96 foi formada com 16 clubes, e a Wikipédia e a RSSSF não falam em rebaixamento no torneio de 1994/95)
- Usora Žabljak não está na temporada seguinte, mas não caiu: torneio de guerra; nenhuma fonte dá queda em campo; decisão do Guilherme de 24/12/2026 (a liga de 1995/96 foi formada com 16 clubes, e a Wikipédia e a RSSSF não falam em rebaixamento no torneio de 1994/95)
- D-247: os 14 eliminados na primeira fase (grupos de tamanhos diferentes) na ordem dos pontos por jogo, do saldo por jogo e dos gols pró por jogo

### 1995/96

- a matriz da Wikipédia e as rodadas da RSSSF (240 jogos) dão os mesmos placares, mas as duas tabelas publicadas (iguais entre si) diferem deles nos gols de 7 clubes (de 1 a 2 gols; as vitórias, os empates e as derrotas batem): a classificação fica com os números publicados
- RSSSF rodada a rodada: 240 de 240 jogos da matriz com a rodada (240 com a data)
- tabela da Wikipédia x jogos — Čelik Zenica tabela [30, 21, 5, 4, 65, 23, 68] jogos [30, 21, 5, 4, 66, 23, 68]
- tabela da Wikipédia x jogos — Sloboda Tuzla tabela [30, 19, 6, 5, 59, 29, 63] jogos [30, 19, 6, 5, 58, 28, 63]
- tabela da Wikipédia x jogos — Jedinstvo Bihać tabela [30, 15, 5, 10, 48, 31, 50] jogos [30, 15, 5, 10, 49, 31, 50]
- tabela da Wikipédia x jogos — Rudar Kakanj tabela [30, 14, 5, 11, 46, 35, 47] jogos [30, 14, 5, 11, 45, 34, 47]
- tabela da Wikipédia x jogos — Rudar Breza tabela [30, 13, 4, 13, 36, 42, 43] jogos [30, 13, 4, 13, 36, 43, 43]
- tabela da Wikipédia x jogos — Travnik tabela [30, 10, 7, 13, 40, 43, 37] jogos [30, 10, 7, 13, 41, 44, 37]
- tabela da Wikipédia x jogos — Turbina Jablanica tabela [30, 9, 4, 17, 26, 54, 31] jogos [30, 9, 4, 17, 24, 53, 31]
- tabela da RSSSF x jogos — Čelik Zenica tabela [30, 21, 5, 4, 65, 23, 68] jogos [30, 21, 5, 4, 66, 23, 68]
- tabela da RSSSF x jogos — Sloboda Tuzla tabela [30, 19, 6, 5, 59, 29, 63] jogos [30, 19, 6, 5, 58, 28, 63]
- tabela da RSSSF x jogos — Jedinstvo Bihać tabela [30, 15, 5, 10, 48, 31, 50] jogos [30, 15, 5, 10, 49, 31, 50]
- tabela da RSSSF x jogos — Rudar Kakanj tabela [30, 14, 5, 11, 46, 35, 47] jogos [30, 14, 5, 11, 45, 34, 47]
- tabela da RSSSF x jogos — Rudar Breza tabela [30, 13, 4, 13, 36, 42, 43] jogos [30, 13, 4, 13, 36, 43, 43]
- tabela da RSSSF x jogos — Travnik tabela [30, 10, 7, 13, 40, 43, 37] jogos [30, 10, 7, 13, 41, 44, 37]
- tabela da RSSSF x jogos — Turbina Jablanica tabela [30, 9, 4, 17, 26, 54, 31] jogos [30, 9, 4, 17, 24, 53, 31]
- os jogos da matriz não fecham com as tabelas publicadas em 7 clubes: a classificação final fica com os números publicados (observação na linha)

### 1996/97

- Rudar Breza x Sarajevo (rodada 26): fica 1-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-2
- RSSSF rodada a rodada: 240 de 240 jogos da matriz com a rodada (240 com a data)

### 1997/98

- a tabela da Wikipédia e a da RSSSF dão ao Jedinstvo Bihać 30 gols pró, e os jogos (a matriz e as rodadas da RSSSF) dão 39; com 30, a soma dos gols pró da tabela (624) não fecha com a dos gols contra (633): é erro de digitação das tabelas, e ficam os números dos jogos
- a tabela da RSSSF dos grupos do play-off dá 3 jogos a cada clube, com 2 jogados (turno único entre 3): a da Wikipédia fecha com os jogos
- a final foi no Koševo, o estádio do Sarajevo: a ficha da Wikipédia dá o Sarajevo como mandante, e a RSSSF escreve "Zeljeznicar - Sarajevo"
- play-off do título: 5 de 7 jogos iguais aos da RSSSF (par, mando e placar); mando invertido na RSSSF em 2 (fica o da Wikipédia, que dá a data): Široki Brijeg 0-1 Sarajevo (RSSSF: Sarajevo 1-0 Siroki Brijeg); Sarajevo 0-1 Željezničar Sarajevo (RSSSF: Zeljeznicar (Sarajevo) 1-0 Sarajevo)
- play-off do título: Željezničar Sarajevo campeão e Sarajevo vice (no placar); a liga bosníaca teve Bosna Visoko em 1º
- Rudar Breza x Jedinstvo Bihać (rodada 2): fica 2-2 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-0
- Gradina x Čelik Zenica (rodada 6): fica 2-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 3-1
- RSSSF rodada a rodada: 240 de 240 jogos da matriz com a rodada (0 com a data)
- tabela da Wikipédia x jogos — Jedinstvo Bihać tabela [30, 11, 5, 14, 30, 40, 38] jogos [30, 11, 5, 14, 39, 40, 38]
- tabela da RSSSF x jogos — Jedinstvo Bihać tabela [30, 11, 5, 14, 30, 40, 38] jogos [30, 11, 5, 14, 39, 40, 38]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Radnički Lukavac', 'Rudar Kakanj'])
- tabela (Sarajevo) da RSSSF x jogos — Željezničar Sarajevo tabela [3, 2, 0, 0, 5, 1, 6] jogos [2, 2, 0, 0, 5, 1, 6] (a tabela da Wikipédia fecha com os jogos)
- tabela (Sarajevo) da RSSSF x jogos — Bosna Visoko tabela [3, 1, 0, 1, 3, 3, 3] jogos [2, 1, 0, 1, 3, 3, 3] (a tabela da Wikipédia fecha com os jogos)
- tabela (Sarajevo) da RSSSF x jogos — Zrinjski Mostar tabela [3, 0, 0, 2, 1, 5, 0] jogos [2, 0, 0, 2, 1, 5, 0] (a tabela da Wikipédia fecha com os jogos)
- tabela (Mostar) da RSSSF x jogos — Sarajevo tabela [3, 1, 1, 0, 2, 1, 4] jogos [2, 1, 1, 0, 2, 1, 4] (a tabela da Wikipédia fecha com os jogos)
- tabela (Mostar) da RSSSF x jogos — Široki Brijeg tabela [3, 1, 0, 1, 6, 2, 3] jogos [2, 1, 0, 1, 6, 2, 3] (a tabela da Wikipédia fecha com os jogos)
- tabela (Mostar) da RSSSF x jogos — Čelik Zenica tabela [3, 0, 1, 1, 2, 7, 1] jogos [2, 0, 1, 1, 2, 7, 1] (a tabela da Wikipédia fecha com os jogos)

### 1998/99

- a RSSSF dá o Zenica (14º) como rebaixado, e ele está em 1999/00 com o nome de Đerzelez (Wikipédia: o artigo "NK Zenica" redireciona para "NK Đerzelez"; pela identidade 1, o mesmo clube); a Wikipédia não o marca como rebaixado
- play-off do título com os clubes croatas cancelado: a NSBiH proclamou campeão o Sarajevo, 1º da liga (RSSSF, bihchamp.html: "as the 'Muslim'/Croat playoff was cancelled, NSBiH proclaimed the winners of their regular season as champions")
- Zmaj od Bosne x Sarajevo (rodada 5): fica 0-2 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-1
- RSSSF rodada a rodada: 240 de 240 jogos da matriz com a rodada (0 com a data)

### 1999/00

- o grupo B do play-off terminou com Brotnjo, Jedinstvo Bihać e Sarajevo com 12 pontos: a Wikipédia os ordena pela tabela do confronto direto entre os três ("Head-to-head table"), que nenhum critério calculado reproduz
- play-off do título: 26 de 26 jogos iguais aos da RSSSF (par, mando e placar)
- play-off do título: Brotnjo campeão e Budućnost Banovići vice (pelos gols fora de casa (agregado 1-1)); a liga bosníaca teve Jedinstvo Bihać em 1º
- RSSSF rodada a rodada: 240 de 240 jogos da matriz com a rodada (240 com a data)
- nenhum critério calculado reproduz a ordem oficial (B); o mais próximo (saldo) difere em 3 posições (ex.: ['Brotnjo', 'Jedinstvo Bihać'])

### 2000/01

- Čelik Zenica x Olimpik (rodada 8): fica 2-2 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-0
- Velež Mostar x Zrinjski Mostar (rodada 22): fica 2-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-0
- Krajina Cazin x Zrinjski Mostar (rodada 23): fica 0-2 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-3
- Željezničar Sarajevo x Čelik Zenica (rodada 42): fica 0-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- RSSSF rodada a rodada: 461 de 462 jogos da matriz com a rodada (449 com a data); 1 jogos da RSSSF sem par na matriz (ex.: Sirko Brijeg 4-0 Derzelez Zenica, rodada 14)
- 11 jogos sob intervalo de datas na RSSSF ("Round 24 [Mar 15,16]"): 11 ficam sem data, com "data entre ..." (D-228)
- 1 jogo(s) sob dia incerto na RSSSF ("[Sep 20?]"): 1 com o dia, com "data incerta (a página: ...?)" (D-246)
- artilheiro: Dželaludin Muharemović (31 gols, ficha do artigo) sem a linha na tabela "Top goalscorers": o clube (Željezničar Sarajevo) pelo texto do artigo ("Željezničar striker Dželaludin Muharemović became top goalscorer with 31") e pela RSSSF (bih01.html: os gols dele pelo Željezničar na copa de 2000/01, nas quartas e na final)

### 2001/02

- RSSSF rodada a rodada: 240 de 240 jogos da matriz com a rodada (240 com a data)
- artilheiro: Ivica Huljev (15 gols, ficha do artigo) sem a linha na tabela "Top goalscorers": sem o clube

### 2002/03

- Žepče x Jedinstvo Bihać: placar corrigido para 4-0 (o ogol dá Žepče 3-0 Jedinstvo Bihać na 12ª rodada; a matriz da Wikipédia e as rodadas da RSSSF dão 4-0, e a tabela da RSSSF fecha com 4-0 (só a da Wikipédia fecha com 3-0))
- 380 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Sarajevo x Posušje (2002-08-04, 19:00 no ogol); Rudar Ugljevik x Borac Banja Luka (2002-08-04, 19:00 no ogol); Kozara Gradiška x Orašje (2002-08-04, 19:00 no ogol); Mladost Gacko x Brotnjo (2002-08-04, 19:00 no ogol); Žepče x Željezničar Sarajevo (2002-08-04, 19:00 no ogol); e mais 375
- Glasinac Sokolac x Budućnost Banovići (2002-08-04): fica 2-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-1, que fecha pior com as tabelas
- Brotnjo x Kozara Gradiška (2002-08-10): fica 4-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 4-0, que fecha pior com as tabelas
- Čelik Zenica x Bosna Visoko (2003-04-12): fica 4-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-0, que fecha pior com as tabelas
- Jedinstvo Bihać x Žepče (2003-04-26): fica 3-0 (ogol), que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- Velež Mostar x Mladost Gacko (2003-04-30): fica 2-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-0, que fecha pior com as tabelas
- 121 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Sarajevo x Posušje, ogol 2002-08-04, RSSSF 2002-08-03)
- placar diferente na matriz da Wikipédia — Jedinstvo Bihać x Žepče: ogol 3-0; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Sarajevo x Kozara Gradiška: ogol 6-2; Wikipédia 6-3
- placar diferente na matriz da Wikipédia — Zrinjski Mostar x Sarajevo: ogol 0-2; Wikipédia 2-0
- tabela da Wikipédia x jogos — Žepče tabela [38, 14, 11, 13, 48, 50, 53] jogos [38, 14, 11, 13, 49, 50, 53] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Jedinstvo Bihać tabela [38, 15, 5, 18, 59, 62, 50] jogos [38, 15, 5, 18, 59, 63, 50] (a tabela da RSSSF fecha com os jogos)
- 20 jogos sob intervalo de datas na RSSSF ("Round 24 [Mar 15,16]"): 20 ficam com o dia do ogol, que põe todos os jogos do intervalo no 1º dia, com "data entre ... (a página dá só o intervalo; dia do ogol)" (D-245)
- artilheiro: Emir Obuća com 24 gols na ficha do artigo e 23 na tabela "Top goalscorers" (fica o da ficha)

### 2003/04

- Travnik: o ogol chama de "Novi Travnik" (código 109149) o clube de Travnik dessas temporadas; a Wikipédia e a RSSSF dão o NK Travnik, e o NK Novi Travnik nunca jogou a Premijer Liga (o código 1809, "Travnik", começa em 2008/09)
- Posušje x Čelik Zenica: data corrigida para 2003-10-26 (o ogol dá 01/10/2003, o dia da 9ª rodada, em que o Posušje e o Čelik também jogaram; a RSSSF dá a 12ª rodada em 25 e 26/10/2003 e este jogo no dia 26)
- Zrinjski Mostar x Žepče: data corrigida para 2003-10-26 (o ogol dá 01/10/2003, o dia da 9ª rodada, em que o Žepče também jogou; a RSSSF dá este jogo da 12ª rodada em 26/10/2003)
- 238 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Travnik x Posušje (2003-08-02, 19:00 no ogol); Orašje x Čelik Zenica (2003-08-02, 19:00 no ogol); Sarajevo x Leotar (2003-08-02, 19:00 no ogol); Glasinac Sokolac x Modriča (2003-08-03, 19:00 no ogol); Rudar Ugljevik x Široki Brijeg (2003-08-03, 19:00 no ogol); e mais 233
- Modriča x Posušje (2003-11-01): fica 2-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-0, que fecha pior com as tabelas
- Žepče x Leotar (2003-11-02): fica 1-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-2, que fecha pior com as tabelas
- Rudar Ugljevik x Žepče (2004-05-08): fica 3-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 4-0, que fecha pior com as tabelas
- 7 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Modriča x Široki Brijeg, ogol 2003-10-05, RSSSF 2003-10-04)

### 2004/05

- Travnik: o ogol chama de "Novi Travnik" (código 109149) o clube de Travnik dessas temporadas; a Wikipédia e a RSSSF dão o NK Travnik, e o NK Novi Travnik nunca jogou a Premijer Liga (o código 1809, "Travnik", começa em 2008/09)
- 240 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Željezničar Sarajevo x Sloboda Tuzla (2004-08-07, 19:00 no ogol); Široki Brijeg x Budućnost Banovići (2004-08-07, 19:00 no ogol); Leotar x Slavija Sarajevo (2004-08-07, 19:00 no ogol); Modriča x Čelik Zenica (2004-08-07, 19:00 no ogol); Orašje x Travnik (2004-08-07, 19:00 no ogol); e mais 235
- Sarajevo x Orašje (2004-11-27): fica 3-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 5-1, que fecha pior com as tabelas
- Orašje x Modriča (2005-04-09): fica 1-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-1, que fecha pior com as tabelas
- 129 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Široki Brijeg x Budućnost Banovići, ogol 2004-08-07, RSSSF 2004-08-08)
- placar diferente na matriz da Wikipédia — Modriča x Zrinjski Mostar: ogol 1-0; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Željezničar Sarajevo x Sarajevo: ogol 1-1; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Željezničar Sarajevo x Slavija Sarajevo: ogol 0-0; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Željezničar Sarajevo x Travnik: ogol 2-0; Wikipédia 1-1

### 2005/06

- Travnik: o ogol chama de "Novi Travnik" (código 109149) o clube de Travnik dessas temporadas; a Wikipédia e a RSSSF dão o NK Travnik, e o NK Novi Travnik nunca jogou a Premijer Liga (o código 1809, "Travnik", começa em 2008/09)
- 231 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Posušje x Sarajevo (2005-08-13, 19:00 no ogol); Leotar x Travnik (2005-08-13, 19:00 no ogol); Jedinstvo Bihać x Modriča (2005-08-13, 19:00 no ogol); Orašje x Čelik Zenica (2005-08-13, 19:00 no ogol); Željezničar Sarajevo x Sloboda Tuzla (2005-08-13, 19:00 no ogol); e mais 226
- Leotar x Radnik Bijeljina (2005-10-01): fica 1-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-2, que fecha pior com as tabelas
- Sloboda Tuzla x Leotar (2005-11-19): fica 1-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-4, que fecha pior com as tabelas
- 10 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Žepče x Orašje, ogol 2005-10-15, RSSSF 2005-10-16)
- RSSSF — Orašje x Jedinstvo Bihać: ogol 5-1, RSSSF 4-1
- RSSSF — Sarajevo x Leotar: ogol 1-0, RSSSF 2-0
- RSSSF — Slavija Sarajevo x Jedinstvo Bihać: ogol 0-1, RSSSF 4-4
- RSSSF — Sloboda Tuzla x Željezničar Sarajevo: ogol 1-1, RSSSF 0-1
- RSSSF — Posušje x Jedinstvo Bihać: ogol 1-1, RSSSF 3-0
- tabela da RSSSF x jogos — Jedinstvo Bihać tabela [30, 13, 1, 16, 38, 40, 40] jogos [30, 13, 1, 16, 38, 41, 40] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Orašje tabela [30, 12, 2, 16, 50, 51, 38] jogos [30, 12, 2, 16, 51, 51, 38] (a tabela da Wikipédia fecha com os jogos)

### 2006/07

- Travnik: o ogol chama de "Novi Travnik" (código 109149) o clube de Travnik dessas temporadas; a Wikipédia e a RSSSF dão o NK Travnik, e o NK Novi Travnik nunca jogou a Premijer Liga (o código 1809, "Travnik", começa em 2008/09)
- Čelik Zenica x Modriča: placar corrigido para 0-1 (o ogol dá Čelik Zenica 0-2 Modriča na 30ª rodada; a matriz da Wikipédia e as rodadas da RSSSF dão 0-1, e a tabela da RSSSF fecha com 0-1 (só a da Wikipédia fecha com 0-2))
- 240 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Zrinjski Mostar x Radnik Bijeljina (2006-08-05, 19:00 no ogol); Sloboda Tuzla x Široki Brijeg (2006-08-05, 19:00 no ogol); Posušje x Željezničar Sarajevo (2006-08-05, 19:00 no ogol); Čelik Zenica x Slavija Sarajevo (2006-08-05, 19:00 no ogol); Sarajevo x Jedinstvo Bihać (2006-08-05, 19:00 no ogol); e mais 235
- Orašje x Zrinjski Mostar (2007-04-07): fica 3-0, decidido fora de campo (nota da matriz da Wikipédia); o ogol dá 3-2
- 211 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Zrinjski Mostar x Radnik Bijeljina, ogol 2006-08-05, RSSSF 2006-08-06)
- placar diferente na matriz da Wikipédia — Orašje x Jedinstvo Bihać: ogol 4-0; Wikipédia 5-0
- placar diferente na matriz da Wikipédia — Žepče x Široki Brijeg: ogol 1-2; Wikipédia 0-2
- tabela da Wikipédia x jogos — Zrinjski Mostar tabela [30, 17, 4, 9, 69, 40, 54] jogos [30, 17, 4, 9, 67, 40, 54] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Modriča tabela [30, 13, 5, 12, 43, 42, 44] jogos [30, 13, 5, 12, 42, 42, 44] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Orašje tabela [30, 11, 6, 13, 39, 37, 39] jogos [30, 11, 6, 13, 39, 35, 39] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Čelik Zenica tabela [30, 12, 3, 15, 29, 35, 39] jogos [30, 12, 3, 15, 29, 34, 39] (a tabela da RSSSF fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Modriča', 'Željezničar Sarajevo'])

### 2007/08

- Travnik: o ogol chama de "Novi Travnik" (código 109149) o clube de Travnik dessas temporadas; a Wikipédia e a RSSSF dão o NK Travnik, e o NK Novi Travnik nunca jogou a Premijer Liga (o código 1809, "Travnik", começa em 2008/09)
- Jedinstvo Bihać x Leotar: data corrigida para 2007-09-29 (o ogol dá 22/09/2007, o dia da 7ª rodada, em que o Jedinstvo e o Leotar também jogaram; a RSSSF dá a 8ª rodada, com este jogo, em 29/09/2007)
- 184 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Jedinstvo Bihać x Leotar (2007-09-29, 19:00 no ogol); Slavija Sarajevo x Travnik (2007-09-29, 19:00 no ogol); Modriča x Posušje (2007-09-29, 19:00 no ogol); Čelik Zenica x Željezničar Sarajevo (2007-09-29, 19:00 no ogol); Sarajevo x Žepče (2007-09-29, 19:00 no ogol); e mais 179
- Travnik x Laktaši (2008-02-23): fica 5-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-1, que fecha pior com as tabelas
- 138 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Posušje x Leotar, ogol 2007-08-04, RSSSF 2007-08-05)
- placar diferente na matriz da Wikipédia — Slavija Sarajevo x Leotar: ogol 4-2; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Velež Mostar x Laktaši: ogol 2-0; Wikipédia 3-2
- placar diferente na matriz da Wikipédia — Velež Mostar x Modriča: ogol 1-0; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Željezničar Sarajevo x Modriča: ogol 4-1; Wikipédia 0-0

### 2008/09

- Široki Brijeg x Zrinjski Mostar (2009-03-14): fica 3-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-3, que fecha pior com as tabelas
- Borac Banja Luka x Sloboda Tuzla (2009-04-18): fica 4-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 3-0, que fecha pior com as tabelas
- 16 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Široki Brijeg x Posušje, ogol 2008-11-23, RSSSF 2008-11-16)
- placar diferente na matriz da Wikipédia — Čelik Zenica x Leotar: ogol 2-0; Wikipédia 1-0
- tabela da Wikipédia x jogos — Čelik Zenica tabela [30, 12, 5, 13, 29, 32, 41] jogos [30, 12, 5, 13, 30, 32, 41] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Leotar tabela [30, 12, 3, 15, 32, 42, 39] jogos [30, 12, 3, 15, 32, 43, 39] (a tabela da RSSSF fecha com os jogos)
- tabela da RSSSF x jogos — Zrinjski Mostar tabela [30, 16, 3, 9, 50, 37, 57] jogos [30, 18, 3, 9, 50, 37, 57] (a tabela da Wikipédia fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Sarajevo', 'Borac Banja Luka'])

### 2009/10

- Rudar Prijedor: o ogol põe o Rudar Prijedor de 2009/10 na página do Rudar Ugljevik (código 1812), que estava na 2ª divisão; a Wikipédia e a RSSSF dão o Rudar Prijedor, que subiu como campeão da Prva Liga RS, e os placares desses 30 jogos são os dele na matriz da Wikipédia
- Leotar x Sarajevo (2009-09-19): fica 1-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-1, que fecha pior com as tabelas
- Zrinjski Mostar x Laktaši (2010-05-09): fica 2-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-0, que fecha pior com as tabelas
- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Olimpik x Zrinjski Mostar, ogol 2009-10-17, RSSSF 2009-10-18)
- tabela da Wikipédia x jogos — Čelik Zenica tabela [30, 10, 5, 15, 33, 36, 35] jogos [30, 10, 5, 15, 33, 37, 35] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Slavija Sarajevo tabela [30, 10, 5, 15, 32, 45, 35] jogos [30, 10, 5, 15, 32, 46, 35] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Laktaši tabela [30, 10, 4, 16, 37, 46, 34] jogos [30, 10, 4, 16, 38, 46, 34] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Modriča tabela [30, 7, 3, 20, 27, 57, 24] jogos [30, 7, 3, 20, 28, 57, 24] (a tabela da RSSSF fecha com os jogos)

### 2010/11

- Rudar Prijedor x Leotar (2010-07-31): fica 1-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-0, que fecha pior com as tabelas
- Budućnost Banovići x Drina Zvornik (2010-07-31): fica 1-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-1, que fecha pior com as tabelas
- 19 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Olimpik x Zrinjski Mostar, ogol 2010-10-05, RSSSF 2010-10-02)

### 2011/12

- 1 jogo do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Široki Brijeg x Željezničar Sarajevo (2011-08-08, 23:00 no ogol)
- Borac Banja Luka x Željezničar Sarajevo (2011-09-24): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Zvijezda Gradačac x Široki Brijeg (2011-08-13): fica 0-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-1, que fecha pior com as tabelas
- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Široki Brijeg x Željezničar Sarajevo, ogol 2011-08-08, RSSSF 2011-08-07)

### 2012/13

- tabela da Wikipédia x jogos — Slavija Sarajevo tabela [30, 12, 7, 11, 29, 28, 43] jogos [30, 12, 7, 11, 28, 28, 43] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Leotar tabela [30, 10, 9, 11, 28, 40, 39] jogos [30, 10, 9, 11, 28, 39, 39] (a tabela da RSSSF fecha com os jogos)

### 2013/14

- 5 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Čelik Zenica x Vitez (2014-08-01, 19:00 no ogol); Slavija Sarajevo x Zrinjski Mostar (2014-08-01, 19:00 no ogol); Široki Brijeg x Radnik Bijeljina (2014-08-01, 19:00 no ogol); Sarajevo x Zvijezda Gradačac (2014-08-01, 19:00 no ogol); Olimpik x Željezničar Sarajevo (2014-08-01, 19:00 no ogol)
- 15 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Radnik Bijeljina x Čelik Zenica, ogol 2013-10-05, RSSSF 2013-10-06)
- placar diferente na matriz da Wikipédia — Čelik Zenica x Slavija Sarajevo: ogol 3-1; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Radnik Bijeljina x Zvijezda Gradačac: ogol 1-0; Wikipédia 1-1

### 2014/15

- Radnik Bijeljina x Olimpik (2014-11-22): DA no ogol; fica 2-2 pela matriz da Wikipédia
- Olimpik x Sarajevo (2015-04-22): fica 0-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-0, que fecha pior com as tabelas
- 13 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Zrinjski Mostar x Drina Zvornik, ogol 2015-03-07, RSSSF 2015-03-15)
- placar diferente na matriz da Wikipédia — Olimpik x Radnik Bijeljina: ogol 2-3; Wikipédia 0-3
- tabela da Wikipédia x jogos — Olimpik tabela [30, 13, 7, 10, 39, 34, 46] jogos [30, 13, 7, 10, 41, 34, 46] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Radnik Bijeljina tabela [30, 7, 10, 13, 29, 37, 31] jogos [30, 7, 10, 13, 29, 39, 31] (a tabela da RSSSF fecha com os jogos)

### 2015/16

- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Čelik Zenica x Sloboda Tuzla, ogol 2015-07-26, RSSSF 2015-07-25)
- placar diferente na matriz da Wikipédia — Čelik Zenica x Borac Banja Luka: ogol 1-0; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Široki Brijeg x Olimpik: ogol 2-1; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Vitez x Drina Zvornik: ogol 4-0; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Zrinjski Mostar x Borac Banja Luka: ogol 2-1; Wikipédia 1-0

### 2016/17

- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Široki Brijeg x Čelik Zenica, ogol 2016-11-19, RSSSF 2016-11-20)

### 2017/18

- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: GOŠK Gabela x Zrinjski Mostar, ogol 2017-09-17, RSSSF 2017-09-16)

### 2018/19

- a tabela da Wikipédia dá ao Široki Brijeg 40 gols pró (os jogos e a RSSSF, 37) e ao Radnik Bijeljina 25 contra (26): a soma dos gols da tabela não fecha (442 pró, 438 contra); a da RSSSF fecha com os jogos
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Široki Brijeg x Sloboda Tuzla, ogol 2019-05-05, RSSSF 2019-05-04)
- placar diferente na matriz da Wikipédia — Čelik Zenica x Sloboda Tuzla: ogol 2-1; Wikipédia 2-1, 1-0
- placar diferente na matriz da Wikipédia — Sarajevo x Tuzla City: ogol 2-0; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Sloboda Tuzla x Čelik Zenica: ogol 0-1, 1-0; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Zvijezda 09 x GOŠK Gabela: ogol 1-0, 2-1; Wikipédia 1-0, 1-1
- tabela da Wikipédia x jogos — Široki Brijeg tabela [33, 13, 15, 5, 40, 23, 54] jogos [33, 13, 15, 5, 37, 23, 54] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Radnik Bijeljina tabela [33, 10, 14, 9, 29, 25, 44] jogos [33, 10, 14, 9, 29, 26, 44] (a tabela da RSSSF fecha com os jogos)

### 2019/20

- caíram os dois últimos, Čelik e Zvijezda 09, mesmo com a temporada interrompida (Klix.ba, 01/06/2020, citado na Wikipédia: "Čelik i Zvijezda ispadaju"); a Wikipédia marca só o Zvijezda 09 como rebaixado porque o Čelik, depois, foi excluído da Prva Liga FBiH (13/07/2020) e foi para a liga cantonal
- temporada parada pela covid-19 depois de 22 rodadas e encerrada em 01/06/2020; a tabela daquele momento valeu como final e o Sarajevo foi declarado campeão (RSSSF, bih2020.html: "league suspended due to Covid-19 pandemic and abandoned on Jun 1; standings after round 22 (of originally 33) considered final")
- Željezničar Sarajevo x Čelik Zenica (2019-11-03): DA no ogol; fica 3-0 pela matriz da Wikipédia
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Borac Banja Luka x Čelik Zenica, ogol 2019-08-31, RSSSF 2019-09-01)
- rebaixados (Zvijezda 09, Čelik Zenica) diferentes da marca da Wikipédia (Zvijezda 09)

### 2020/21

- Krupa x Olimpik (2021-05-23): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Olimpik x Sarajevo (2021-05-30): DA no ogol; fica 0-3 pela matriz da Wikipédia
- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Krupa x Olimpik, ogol 2020-08-12, RSSSF 2020-08-18)
- Mladost Doboj Kakanj não está na temporada seguinte, mas não caiu: licença negada para 2021/22, 9º colocado (RSSSF, bih2021.html: "Mladost and Krupa failed to obtain a license for the 2021/22 season; because of that, Radnik were reprieved from relegation")
- Krupa não está na temporada seguinte, mas não caiu: licença negada para 2021/22, 10º colocado (RSSSF, bih2021.html: "Mladost and Krupa failed to obtain a license for the 2021/22 season")
- rebaixados (Olimpik) diferentes da marca da Wikipédia (Krupa, Mladost Doboj Kakanj, Olimpik)

### 2021/22

- 3 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Velež Mostar x Tuzla City (2023-05-12, 19:00 no ogol); Borac Banja Luka x Velež Mostar (2023-05-19, 19:00 no ogol); Velež Mostar x Sarajevo (2023-05-26, 19:00 no ogol)
- Velež Mostar x Borac Banja Luka (2021-09-21): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Sarajevo x Posušje (2022-03-20): fica 6-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 3-1, que fecha pior com as tabelas
- Borac Banja Luka x Leotar: o ogol dá 2023-03-18 (fora da temporada); fica 2022-03-18, o mesmo dia e mês no ano da temporada (perto dos outros jogos da rodada 23)
- Sarajevo x Posušje: o ogol dá 2023-03-20 (fora da temporada); fica 2022-03-20, o mesmo dia e mês no ano da temporada (perto dos outros jogos da rodada 23)
- Borac Banja Luka x Zrinjski Mostar: o ogol dá 2023-04-08 (fora da temporada); fica 2022-04-08, o mesmo dia e mês no ano da temporada (perto dos outros jogos da rodada 25)
- Sarajevo x Tuzla City: o ogol dá 2023-04-22 (fora da temporada); fica 2022-04-22, o mesmo dia e mês no ano da temporada (perto dos outros jogos da rodada 27)
- Velež Mostar x Tuzla City: o ogol dá 2023-05-12 (fora da temporada); fica 2022-05-12, o mesmo dia e mês no ano da temporada (perto dos outros jogos da rodada 31)
- Borac Banja Luka x Velež Mostar: o ogol dá 2023-05-19 (fora da temporada); fica 2022-05-19, o mesmo dia e mês no ano da temporada (perto dos outros jogos da rodada 32)
- Zrinjski Mostar x Leotar: o ogol dá 2023-05-20 (fora da temporada); fica 2022-05-20, o mesmo dia e mês no ano da temporada (perto dos outros jogos da rodada 32)
- Velež Mostar x Sarajevo: o ogol dá 2023-05-26 (fora da temporada); fica 2022-05-26, o mesmo dia e mês no ano da temporada (perto dos outros jogos da rodada 33)
- Sloboda Tuzla x Željezničar Sarajevo: o ogol dá 2023-05-27 (fora da temporada); fica 2022-05-27, o mesmo dia e mês no ano da temporada (perto dos outros jogos da rodada 33)
- 10 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Radnik Bijeljina x Zrinjski Mostar, ogol 2021-09-22, RSSSF 2021-09-21)
- placar diferente na matriz da Wikipédia — Široki Brijeg x Sarajevo: ogol 2-1, 3-0; Wikipédia 2-1, 2-0

### 2022/23

- 1 jogo do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Sarajevo x Sloga Doboj (2023-04-07, 19:00 no ogol)
- 6 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Leotar x Borac Banja Luka, ogol 2022-11-12, RSSSF 2022-11-14)

### 2023/24

- 4 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Zvijezda 09 x Borac Banja Luka (2023-12-01, 20:00 no ogol); GOŠK Gabela x Sloga Doboj (2024-05-25, 19:00 no ogol); Posušje x Zvijezda 09 (2024-05-25, 19:00 no ogol); Tuzla City x Velež Mostar (2024-05-25, 19:00 no ogol)
- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Široki Brijeg x Željezničar Sarajevo, ogol 2024-02-25, RSSSF 2024-02-26)

### 2024/25

- Sloboda Tuzla x Posušje (2025-04-26): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Zrinjski Mostar x Posušje (2024-09-03): fica 3-0 pela matriz da Wikipédia; o ogol dá 1-0, que fecha pior com as tabelas
- Velež Mostar x Igman Konjic (2025-04-22): fica 2-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-1, que fecha pior com as tabelas
- 7 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Široki Brijeg x Velež Mostar, ogol 2025-03-29, RSSSF 2025-03-28)

### 2025/26

- Sloga Doboj x Velež Mostar (2025-07-26): fica 2-1 pela matriz da Wikipédia; o ogol dá 2-4, que fecha pior com as tabelas

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_bih.py` (identidade 1, Guilherme, 22/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 22/12/2026: o NK Zenica (o ZSK de 1994/95) com o NK Đerzelez; o FK Bosna Visoko com o NK Bosna Visoko; o FK Olimpic com o FK Olimpik; o FK Alfa Modriča ("Modriča Maksima") com o FK Modriča; o OFK Glasinac 2011 e o NK Troglav 1918 Livno (os refundados) sem o ano. O Borac Banja Luka tem a mesma chave do clubes_srb.py.
- Exceção aprovada: o "Drina Zvornik (Živinice)" das ligas bosníacas de 1997/98 a 1999/00, clube de refugiados de Zvornik (link vermelho "FK Drina Zvornik-Živinice"), fica separado do FK Drina Zvornik sérvio (desde 2010/11), dono do artigo.
- Sem artigo em inglês (chave pelo nome do link): Rudar Breza, Rudar Zenica, Vrbanjuša Sarajevo, Zmaj od Bosne, Natron Maglaj e Usora Žabljak.
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes curtos das rodadas da RSSSF ("Rudar /K/", "Zmaj od B.") entre os clubes da temporada (`nome_rs_curto`). O ogol chama de "Novi Travnik" o NK Travnik de 2003/04 a 2007/08 e põe o Rudar Prijedor de 2009/10 na página do Rudar Ugljevik: corrigido pela temporada (`OGOL_CLUBE_ERRADO`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Datas de 1997/98 e 1998/99** (a liga): a RSSSF dá as rodadas sem data e a Wikipédia não as tem; em 2000/01, 13 jogos sem data. Sem hora antes de 2002/03 (fora as fichas do play-off).
- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga, e a RSSSF quase não traz autores; só os das fichas do play-off de 1997/98 e 1999/00.
- **Artilheiros de 1994/95, 1998/99 e 1999/00** (os artigos não têm) e o clube dos de 2000/01 e 2001/02 (só a ficha do artigo, sem a tabela).
