# Campeonato Montenegrino — coleta de dados

Gerado por `python coleta/mne-1/importar.py`. Pacote em `data/coleta/mne-1/pacote/`.

**Edições:** 20, de 2006/07 a 2025/26: a Prva CFL de Montenegro independente (escopo A e identidade 1, Guilherme, 23/12/2026), os 20 títulos "since independence" da lista de campeões da RSSSF (montegchamp.html), todos com jogos. 2019/20 foi abandonada pela covid-19 depois da 31ª rodada (de 36), com o Budućnost campeão pela tabela do abandono; os 25 jogos que faltavam ("ANU" no ogol) ficam de fora. Ficam de fora as ligas regionais e da república na Iugoslávia (1922-1940 e 1946-2005/06), a fase na Sérvia e Montenegro (de 1992/93 a 2005/06, no srb-1), as barragens com a 2ª divisão e 2026/27.

**Total:** 3773 jogos (3773 com data, 3773 com rodada, 3160 com hora), 8821 gols, 23 clubes. Gols com autor: 416, os das rodadas da RSSSF (2006/07, menos 2 jogos com os autores escritos com erro, e a 1ª rodada de 2007/08), quando a conta fecha com o placar. Sem a ESPN e sem o football-data (não têm a liga montenegrina): sem cartões.

**Fontes:**
- ogol (zerozero: "liga-montenegrina", competição 198): base de todos os jogos, com data e rodada, e hora quase sempre desde 2009/10 (sem hora em 2006/07 e em parte de 2007/08, 2008/09, 2010/11 e 2012/13). Ficam de fora as barragens com a 2ª divisão ("POff" e "POut", sem rodada), os 25 jogos "ANU" de 2019/20 e 2 jogos repetidos de 2025/26; calendários em `data/cache/ogol-mne-1/`;
- Wikipédia (en): a matriz de resultados (duas por artigo até 2016/17, a dos 1º e 2º turnos e a do 3º; uma com dois jogos por par desde 2017/18), para a conferência jogo a jogo; as tabelas (ordem oficial, punições, notas) e os artilheiros (a ficha do artigo e a tabela "Top goalscorers");
- RSSSF: a página de cada temporada (tablesm/monteg07.html, monteg08.html, monteg09.html e monteg2010.html a monteg2026.html): as tabelas e, em 18 das 20 (todas menos 2011/12 e 2025/26), os jogos rodada a rodada, com a data (o 3º placar na conferência, os W.O. com o motivo e o placar de campo, e os autores dos gols de 2006/07 e da 1ª rodada de 2007/08); a lista de campeões (montegchamp.html) e a de artilheiros (montegtops.html).

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1), e o voto da RSSSF é o jogo da mesma rodada (na liga de três turnos, o par tem dois jogos com o mesmo mando); o jogo do ogol diferente da RSSSF da mesma rodada e da matriz, que concordam, fica como elas se a tabela não piora. W.O. das rodadas da RSSSF ("awd"): o jogo do ogol do mesmo par e da mesma rodada fica com o placar dado, marcado como decidido fora de campo, com o motivo e o placar de campo na observação. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (o Čelik, que desistiu em 2014, não caiu). Pontos: 3 por vitória.

**Hora:** a hora local de Podgorica (PE-T1), em 3160 jogos: a do ogol, que vem no horário de Brasília, passada para o fuso da liga (`coleta/comum-europa/fuso.py`). 36 jogos do ogol sem hora (o ogol mostra a meia-noite do dia seguinte em Lisboa ou na Europa Central, de 19:00 a 22:00 em Brasília) ficam sem hora. Nenhum jogo muda de dia com a conversão.

**Formatos:** 2006/07 a 2016/17: 12 clubes em três turnos (33 rodadas, 198 jogos). 2017/18 a 2025/26: 10 clubes em quatro turnos (36 rodadas, 180 jogos); 2019/20 parou na 31ª rodada (155 jogos). Depois da liga, as barragens com a 2ª divisão (até 2016/17, o 10º e o 11º; desde 2017/18, o 8º e o 9º), fora do escopo.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 14 tabelas, confronto direto em 6, número de vitórias em 0).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 2006/07 | 12 | 198 | 414 | 403 | 1 / 1 | Zeta | — |
| 2007/08 | 12 | 198 | 401 | 13 | 2 / 0 | Budućnost Podgorica | Sutjeska Nikšić -3 pontos |
| 2008/09 | 12 | 198 | 483 | 0 | 0 / 2 | Mogren | Zeta -10 pontos |
| 2009/10 | 12 | 198 | 484 | 0 | 2 / 0 | Rudar Pljevlja | Mornar -1 pontos |
| 2010/11 | 12 | 198 | 430 | 0 | 2 / 0 | Mogren | — |
| 2011/12 | 12 | 198 | 497 | 0 | 2 / 0 | Budućnost Podgorica | Berane -1 pontos |
| 2012/13 | 12 | 198 | 486 | 0 | 1 / 1 | Sutjeska Nikšić | Mogren -1 pontos |
| 2013/14 | 12 | 198 | 475 | 0 | 2 / 0 | Sutjeska Nikšić | Grbalj -3 pontos; Mogren -3 pontos |
| 2014/15 | 12 | 198 | 508 | 0 | 2 / 0 | Rudar Pljevlja | — |
| 2015/16 | 12 | 198 | 466 | 0 | 2 / 0 | OFK Titograd | — |
| 2016/17 | 12 | 198 | 401 | 0 | 2 / 0 | Budućnost Podgorica | Zeta -6 pontos; Lovćen -3 pontos |
| 2017/18 | 10 | 180 | 371 | 0 | 2 / 0 | Sutjeska Nikšić | — |
| 2018/19 | 10 | 180 | 409 | 0 | 2 / 0 | Sutjeska Nikšić | — |
| 2019/20 | 10 | 155 | 382 | 0 | 2 / 0 | Budućnost Podgorica | — |
| 2020/21 | 10 | 180 | 379 | 0 | 2 / 0 | Budućnost Podgorica | Zeta -1 pontos |
| 2021/22 | 10 | 180 | 477 | 0 | 2 / 0 | Sutjeska Nikšić | — |
| 2022/23 | 10 | 180 | 446 | 0 | 2 / 0 | Budućnost Podgorica | — |
| 2023/24 | 10 | 180 | 443 | 0 | 2 / 0 | Dečić | — |
| 2024/25 | 10 | 180 | 443 | 0 | 1 / 1 | Budućnost Podgorica | — |
| 2025/26 | 10 | 180 | 426 | 0 | 2 / 0 | Sutjeska Nikšić | — |

## Conferência e ocorrências, temporada a temporada

### 2006/07

- a tabela da RSSSF dá ao Zeta 78 pontos (1 a menos pelo W.O. da 4ª rodada: "Zeta 1 point deducted for not playing in round 4") e a da Wikipédia 79, sem a punição; a classificação fica com os 78 (PONTOS_OFICIAIS), e a conferência da RSSSF diverge só nesse ponto (ela compara com o ajuste da tabela da Wikipédia, zero)
- dois jogos ficam sem os autores dos gols, que a RSSSF escreve com erro (Petrovac 3-2 Jedinstvo, "Vukotić 69. 89"; Zeta 2-1 Berane, com três grupos de autores)
- Rudar Pljevlja x Petrovac (2006-11-11): fica 2-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-1
- Kom x Rudar Pljevlja (2007-03-17): fica 2-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-0, que fecha pior com as tabelas
- 15 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Rudar Pljevlja x Budućnost Podgorica, ogol 2006-08-12, RSSSF 2006-08-11)
- tabela da RSSSF x jogos — Zeta tabela [33, 25, 4, 4, 65, 18, 78] jogos [33, 25, 4, 4, 65, 18, 79] (a tabela da Wikipédia fecha com os jogos)

### 2007/08

- Kom x Petrovac: placar corrigido para 1-0 (o ogol dá Kom 3-0 Petrovac em 20/10/2007 (10ª rodada), o W.O. que a federação revogou; o jogo foi disputado em 28/11/2007 e terminou 1-0 (RSSSF, monteg08.html: "Kom n/p Petrovac [award of 3-0 revoked; Petrovac did not provide a doctor]" e "[Nov 28] Kom 1-0 Petrovac"); a matriz da Wikipédia também dá 1-0)
- 4 jogos da barragem com a 2ª divisão no ogol ("POff"/"POut", sem rodada) ficam fora do pacote (fora do escopo): FK Bokelj 0-0 Jedinstvo (2008-05-28); FK Sutjeska 1-0 FK Celik (2008-05-28); Jedinstvo 1-0 FK Bokelj (2008-06-01); FK Celik 0-0 FK Sutjeska (2008-06-01)
- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Sutjeska Nikšić x Budućnost Podgorica, ogol 2007-08-11, RSSSF 2007-08-10)
- placar diferente na matriz da Wikipédia — Dečić x Budućnost Podgorica: ogol 0-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Dečić x Sutjeska Nikšić: ogol 1-0; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Mogren x Bokelj: ogol 0-0, 1-0; Wikipédia 2-0, 0-0

### 2008/09

- as duas tabelas publicadas não concordam entre si nos gols de 7 clubes, e cada uma concorda com uma parte dos jogos: a da Wikipédia com a matriz dela em Petrovac x Rudar (2-0) e Dečić x Kom (2-1), onde o ogol e as rodadas da RSSSF dão 2-1 e 3-2 (e a tabela da RSSSF fecha com eles); a da RSSSF com as rodadas dela em Zeta x Lovćen (2-1, como a matriz) e Jedinstvo x Lovćen (0-2), onde o ogol dá 2-0 e 0-1 (e a tabela da Wikipédia fecha com ele). Ficam os placares do ogol, que têm sempre uma das outras fontes a favor; sem 4ª fonte jogo a jogo. A tabela da RSSSF dá ao Zeta 46 pontos, sem os 10 a menos da Wikipédia (que cita as duas punições): fica a punição
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- 1 jogos do ogol diferentes da RSSSF e da matriz da Wikipédia (que concordam) ficam como no ogol: com eles, a tabela fecharia pior
- placar diferente na matriz da Wikipédia — Budućnost Podgorica x Jedinstvo Bijelo Polje: ogol 4-2, 6-0; Wikipédia 4-1, 6-0
- placar diferente na matriz da Wikipédia — Dečić x Kom: ogol 2-1, 3-2; Wikipédia 2-1, 2-1
- placar diferente na matriz da Wikipédia — Petrovac x Rudar Pljevlja: ogol 1-0, 2-1; Wikipédia 1-0, 2-0
- placar diferente na matriz da Wikipédia — Zeta x Lovćen: ogol 1-0, 2-0; Wikipédia 2-1, 1-0
- RSSSF — Zeta x Lovćen: ogol 2-0, 1-0, RSSSF 2-1
- RSSSF — Jedinstvo Bijelo Polje x Lovćen: ogol 0-1, RSSSF 0-2
- tabela da Wikipédia x jogos — Rudar Pljevlja tabela [33, 12, 5, 16, 39, 37, 41] jogos [33, 12, 5, 16, 40, 37, 41] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Petrovac tabela [33, 12, 5, 16, 42, 56, 41] jogos [33, 12, 5, 16, 42, 57, 41] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Kom tabela [33, 10, 7, 16, 33, 43, 37] jogos [33, 10, 7, 16, 34, 44, 37] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Dečić tabela [33, 9, 4, 20, 23, 45, 31] jogos [33, 9, 4, 20, 24, 46, 31] (a tabela da RSSSF fecha com os jogos)
- tabela da RSSSF x jogos — Zeta tabela [33, 13, 7, 13, 36, 42, 46] jogos [33, 13, 7, 13, 36, 41, 36] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Lovćen tabela [33, 10, 10, 13, 25, 25, 40] jogos [33, 10, 10, 13, 23, 25, 40] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Jedinstvo Bijelo Polje tabela [33, 7, 8, 18, 28, 57, 29] jogos [33, 7, 8, 18, 28, 56, 29] (a tabela da Wikipédia fecha com os jogos)

### 2009/10

- 4 jogos da barragem com a 2ª divisão no ogol ("POff"/"POut", sem rodada) ficam fora do pacote (fora do escopo): FK Bratstvo 0-1 FK Mornar Bar (2010-06-02); OFK Bar 1-1 FK Berane (2010-06-02); FK Mornar Bar 2-1 FK Bratstvo (2010-06-06); FK Berane 1-1 (4-5 Pen.) OFK Bar (2010-06-06)
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Budućnost Podgorica x Rudar Pljevlja, ogol 2009-12-06, RSSSF 2009-12-05)

### 2010/11

- 19 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Zeta x Rudar Pljevlja, ogol 2010-10-31, RSSSF 2010-10-30)
- placar diferente na matriz da Wikipédia — Dečić x Sutjeska Nikšić: ogol 0-0, 1-0; Wikipédia 1-0, 1-1
- placar diferente na matriz da Wikipédia — Mornar x Petrovac: ogol 1-0, 1-2; Wikipédia 2-1, 1-0

### 2011/12

- Budućnost Podgorica x Lovćen (2012-05-30): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Petrovac x Budućnost Podgorica (2012-05-09): fica 1-4 pela matriz da Wikipédia; o ogol dá 0-3, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Dečić x Bokelj: ogol 0-1, 0-1; Wikipédia 0-1, 1-0

### 2012/13

- a tabela da Wikipédia dá ao Budućnost 57-38 e ao Lovćen 36-52; os jogos (o ogol, com dois placares do Lovćen corrigidos pela RSSSF e pela matriz da Wikipédia, que concordam) dão 56-39 e 38-51, e a tabela da RSSSF fecha com eles
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- Jedinstvo Bijelo Polje x Lovćen (2012-11-24, rodada 16): fica Jedinstvo Bijelo Polje 3-0 Lovćen (placar da RSSSF (rodada 16) e da matriz da Wikipédia, que concordam; o ogol dá Jedinstvo Bijelo Polje 4-0 Lovćen)
- OFK Titograd x Lovćen (2013-03-30, rodada 23): fica OFK Titograd 0-5 Lovćen (placar da RSSSF (rodada 23) e da matriz da Wikipédia, que concordam; o ogol dá OFK Titograd 0-4 Lovćen)
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Mogren x Mornar, ogol 2012-12-01, RSSSF 2012-12-02)
- placar diferente na matriz da Wikipédia — Petrovac x Mornar: ogol 1-1; Wikipédia 0-0
- tabela da Wikipédia x jogos — Budućnost Podgorica tabela [33, 17, 9, 7, 57, 38, 60] jogos [33, 17, 9, 7, 56, 39, 60] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Lovćen tabela [33, 11, 4, 18, 36, 52, 37] jogos [33, 11, 4, 18, 38, 51, 37] (a tabela da RSSSF fecha com os jogos)
- artilheiro: Žarko Korać com 15 gols na ficha do artigo e 14 na tabela "Top goalscorers" (a lista da RSSSF decide)
- artilheiro: Žarko Korać com 15 gols na ficha do artigo, 14 na tabela "Top goalscorers" e fora da lista da RSSSF: fica fora (a tabela e a RSSSF concordam)

### 2013/14

- 4 jogos da barragem com a 2ª divisão no ogol ("POff"/"POut", sem rodada) ficam fora do pacote (fora do escopo): FK Jezero Plav 1-2 FK Mogren (2014-06-04); FK Mornar Bar 1-0 FK Berane (2014-06-04); FK Mogren 4-0 FK Jezero Plav (2014-06-08); FK Berane 2-0 FK Mornar Bar (2014-06-08)
- Dečić x OFK Titograd (2014-04-12): fica 2-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-0, que fecha pior com as tabelas
- Mornar x Dečić (2014-03-26, rodada 23): fica Mornar 2-1 Dečić (placar da RSSSF (rodada 23) e da matriz da Wikipédia, que concordam; o ogol dá Mornar 2-0 Dečić)
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Mornar x Dečić, ogol 2014-03-26, RSSSF 2014-03-15)
- Čelik Nikšić não está na temporada seguinte, mas não caiu: 3º colocado, desistiu antes de 2014/15 por problemas financeiros, e o Mornar, que tinha perdido a barragem, ficou com a vaga (RSSSF, monteg2014.html: "as Čelik (Nikšić) withdrew before the 2014/15 season for financial reasons, Mornar remained at the top level"; Wikipédia: "Mornar were saved from the relegation due to the withdrawal of Čelik"); desistência não é queda em campo (D-18)
- rebaixados (Dečić) diferentes da marca da Wikipédia (Dečić, Čelik Nikšić)

### 2014/15

- 4 jogos da barragem com a 2ª divisão no ogol ("POff"/"POut", sem rodada) ficam fora do pacote (fora do escopo): FK Mornar Bar 2-0 OFK Igalo (2015-06-03); FK Mogren 0-5 FK Decic (2015-06-03); OFK Igalo 2-0 (3-4 Pen.) FK Mornar Bar (2015-06-07); FK Decic 2-1 FK Mogren (2015-06-07)
- OFK Titograd x Bokelj (2015-02-24): fica 4-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 4-3, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Petrovac x Mornar: ogol 0-1, 3-0; Wikipédia 0-1, 1-0

### 2015/16

- 4 jogos da barragem com a 2ª divisão no ogol ("POff"/"POut", sem rodada) ficam fora do pacote (fora do escopo): FK Bratstvo 2-2 FK Iskra Danilovgrad (2016-06-02); FK Cetinje 0-0 OFK Petrovac (2016-06-02); FK Iskra Danilovgrad 6-0 FK Bratstvo (2016-06-06); OFK Petrovac 1-0 FK Cetinje (2016-06-06)

### 2016/17

- Budućnost Podgorica x OFK Titograd (2017-05-20): DA no ogol; fica 0-3 pela matriz da Wikipédia
- 4 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Zeta x OFK Titograd, ogol 2016-08-07, RSSSF 2016-08-06)

### 2017/18

- FK Mladost Podgorica x FK Zeta (2017-11-28): fica 0-1 (o ogol dá "SUSP", sem placar; a RSSSF (16ª rodada, "[Nov 28] Mladost 0-1 Zeta") e a matriz da Wikipédia dão 0-1, sem nota de jogo decidido fora de campo)
- OFK Grbalj x FK Rudar Pljevlja (2018-02-24): fica 1-0 (o ogol dá "SUSP", sem placar; a RSSSF (20ª rodada, "[Feb 24] Grbalj 1-0 Rudar") e a matriz da Wikipédia dão 1-0, sem nota de jogo decidido fora de campo)
- 5 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Grbalj x Zeta, ogol 2017-09-23, RSSSF 2017-09-22)

### 2018/19

- Sutjeska Nikšić x OFK Titograd (rodada 33): o ogol dá 2019-05-19, o dia de outro jogo do clube; fica 2019-05-11, a data da RSSSF
- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Rudar Pljevlja x OFK Titograd, ogol 2019-04-07, RSSSF 2019-04-06)

### 2019/20

- campeão declarado: o Budućnost, 1º na tabela do abandono, como na lista de campeões da RSSSF (montegchamp.html) e no artigo da temporada na Wikipédia

### 2020/21

- Budućnost Podgorica x Zeta (2020-10-17): fica 3-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-0, que fecha pior com as tabelas

### 2021/22

- placar diferente na matriz da Wikipédia — Dečić x Sutjeska Nikšić: ogol 0-2, 1-1; Wikipédia 1-1, 1-2

### 2022/23

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Mornar x Dečić, ogol 2022-12-07, RSSSF 2022-12-10)
- placar diferente na matriz da Wikipédia — Dečić x Iskra Danilovgrad: ogol 0-2, 3-0; Wikipédia 3-0, 0-1
- placar diferente na matriz da Wikipédia — Petrovac x Budućnost Podgorica: ogol 1-1, 4-2; Wikipédia 4-1, 1-1

### 2023/24

- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Dečić x Rudar Pljevlja, ogol 2023-08-26, RSSSF 2023-08-27)
- artilheiro: Žarko Korać com 16 gols na Wikipédia e 18 na RSSSF (fica a Wikipédia)

### 2024/25

- o Budućnost x Dečić da 36ª rodada (24/05/2025) foi interrompido aos 52 minutos, com 0-0, pelo mau comportamento da torcida da casa, e dado 0-3 ao Dečić (RSSSF, monteg2025.html: "awarded 0-3; abandoned at 0-0 in 52' due to misbehaviour home fans"); a tabela da RSSSF conta o 0-3 e fecha com os jogos; a da Wikipédia dá 35 jogos aos dois, sem esse jogo (por isso os 179 jogos esperados por ela)
- Budućnost Podgorica x Dečić (2025-05-24): fica 0-3, decidido fora de campo (RSSSF); o ogol dá 0-0
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Bokelj x Jedinstvo Bijelo Polje, ogol 2024-09-29, RSSSF 2024-10-06)
- placar diferente na matriz da Wikipédia — Budućnost Podgorica x Dečić: ogol 0-3, 3-1; Wikipédia 3-1
- tabela da Wikipédia x jogos — Budućnost Podgorica tabela [35, 26, 6, 3, 90, 29, 84] jogos [36, 26, 6, 4, 90, 32, 84] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Dečić tabela [35, 10, 17, 8, 34, 31, 47] jogos [36, 11, 17, 8, 37, 31, 50] (a tabela da RSSSF fecha com os jogos)
- 180 jogos para 10 clubes (esperados 179)
- artilheiro: Žarko Korać com 16 gols na ficha do artigo e 8 na tabela "Top goalscorers" (a lista da RSSSF decide)

### 2025/26

- jogo do ogol fora do pacote: o ogol repete, em 08/10/2025, o jogo Arsenal Tivat 0-1 Mornar da 11ª rodada, de 05/10/2025 (o mesmo par e o mesmo placar); a matriz da Wikipédia tem só os 2 jogos do par com esse mando, e as duas tabelas publicadas dão 36 jogos a cada clube
- jogo do ogol fora do pacote: o ogol repete, em 29/10/2025, o jogo Arsenal Tivat 3-2 Petrovac da 13ª rodada, de 26/10/2025 (o mesmo par e o mesmo placar); a matriz da Wikipédia tem só os 2 jogos do par com esse mando, e as duas tabelas publicadas dão 36 jogos a cada clube
- artilheiro: Balša Sekulić com 15 gols na ficha do artigo e 13 na tabela "Top goalscorers" (a lista da RSSSF decide)

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_mne.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (23 artigos): o FK Grbalj com o OFK Grbalj; o FK Mladost Podgorica com o OFK Titograd (o campeão de 2015/16, com o nome novo desde 2018, e "Mladost Podgorica" como nome da época de 2006/07 a 2017/18); o FK Otrant com o FK Otrant-Olympic. Os três "Mladost" de Podgorica ficam separados pelo código do ogol: o OFK Titograd (8804), o FK Podgorica (a antiga OFK Mladost 1970, de Lješkopolje; 105528) e o OFK Mladost Donja Gorica (fundado em 2019; 246190). O OFK Titograd fica com a sigla, como o OFK Beograd do srb-1; o "Arsenal" das tabelas é o "Arsenal Tivat" (o título do artigo; "Arsenal" é o inglês). Budućnost Podgorica, Sutjeska Nikšić, Zeta, Mogren, Kom, Rudar Pljevlja e Jedinstvo Bijelo Polje têm a mesma chave do clubes_srb.py (e os dois primeiros, a do clubes_yug.py), com país MNE.
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes da RSSSF com a cidade entre parênteses ("Zeta (Golubovci)") e os curtos das rodadas ("Mladost") entre os clubes da temporada (`nome_rs_curto`); o "Mladost" sozinho é o OFK Titograd até 2017/18 e o Mladost Donja Gorica desde 2023/24 (`por_temporada`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Autores dos gols:** a RSSSF só os tem em 2006/07 (quase todos) e na 1ª rodada de 2007/08; a Wikipédia, só nas barragens (fora do escopo); a ESPN e o football-data não têm a liga. Sem cartões.
- **Rodadas da RSSSF de 2011/12 e 2025/26:** ela só tem a tabela final; a conferência jogo a jogo é só com a matriz da Wikipédia.
- **Hora:** o ogol não a dá em 2006/07 e em parte de 2007/08 a 2012/13.
- **Árbitro, estádio e público:** não procurados (a Wikipédia tem o público só por clube, em poucas temporadas).
