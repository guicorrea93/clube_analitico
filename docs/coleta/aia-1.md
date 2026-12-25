# Campeonato Anguilano (liga nacional de Anguila) — coleta de dados

Gerado por `python coleta/aia-1/importar.py`. Pacote em `data/coleta/aia-1/pacote/`.

**Edições:** 27, uma por título da liga nacional, como a lista de campeões da RSSSF (`anguillachamp.html`, 26 títulos de 1997/98 a 2026, sem o vice), e 2019, abandonada sem campeão ("apparently abandoned"). Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): 1999/00 não foi disputada (furacão Lenny); a lista chama de "2018" e "2019" as temporadas que as páginas chamam de 2017/18 e 2018/19 (a liga foi de fevereiro a maio): aqui como a lista; 2021, abandonada pela covid-19, teve o Roaring Lions declarado campeão em fevereiro de 2022; em 2004 o título saiu de uma final única, em 2005/06 de uma final mata-mata e em 2020 e 2022 do playoff depois da fase regular (os dois entram). Ficam de fora as copas (Knock-Out Cup, President's Cup, Soccerama, Commissioner's Cup), a Digicel Champions League 2020, a AFL Champions League e a AFL Development League 2022, a Super Four 2026 (pós-temporada: o campeão é o 1º da tabela), o Preseason Tournament 2021 e o torneio de bairros Orlando Johnson.

**Edições sem jogos (8) e com parte dos jogos (8):** 1997/98, 2002/03, 2011/12 e 2013/14 só o campeão; 1998/99, 2000/01 e 2001/02 só a tabela (1998/99 só a ordem final); 2010/11 o topo da tabela; 2004, 2005/06 (as finais que decidiram o título), 2006/07 a 2009/10 e 2016/17 com parte dos jogos; 2019 sem nenhum placar.

**Fonte:** RSSSF (`data/coleta/aia-1/rsssf/`). A ESPN não cobre a liga.

**Clubes:** nomes e identidades no começo de `coleta/aia-1/clubes_aia.py` (Attackers = Sunset Attackers = Sunset Homes Attackers; Enforcers = Police FC; Spartans International e ALHCS Spartans são dois clubes; ALHCS Spartans Int'l, de 2017/18 em diante, é a continuação do ALHCS...).

**Pontos:** 3 por vitória; 1998/99: 3 por vitória, 2 pelo empate com gols e 1 pelo 0-0; 2000/01: 5 por vitória e 3 pelo empate ("5-3-0 point system").

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1997/98 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Spartans International | lista de campeões da RSSSF (anguillachamp.html) |
| 1998/99 | 7 | 0 (0) | 0 | 0 | 0 / 0 | Attackers (Anguila) | RSSSF (anguilla99: a ordem final da página, sem os números ("Final Table")) |
| 2000/01 | 5 | 0 (0) | 0 | 0 | 0 / 0 | Roaring Lions | RSSSF (anguilla01) |
| 2001/02 | 5 | 0 (0) | 0 | 0 | 0 / 0 | Roaring Lions | RSSSF (anguilla02) |
| 2002/03 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Roaring Lions | lista de campeões da RSSSF (anguillachamp.html) |
| 2004 | 2 | 1 (1) | 1 | 0 | 0 / 0 | Spartans International | lista de campeões da RSSSF (anguillachamp.html) |
| 2005/06 | 7 | 1 (1) | 1 | 0 | 0 / 0 | Roaring Lions | lista de campeões da RSSSF (anguillachamp.html) |
| 2006/07 | 7 | 11 (11) | 58 | 0 | 0 / 0 | Kicks United | RSSSF (anguilla07) |
| 2007/08 | 6 | 14 (14) | 94 | 0 | 0 / 0 | Attackers (Anguila) | RSSSF (anguilla08: o topo da tabela final ("Top of Final Table")) |
| 2008/09 | 7 | 7 (7) | 21 | 0 | 0 / 0 | Attackers (Anguila) | RSSSF (anguilla09: o topo da tabela final, com os pontos ("Top of Final Table")) |
| 2009/10 | 7 | 2 (2) | 12 | 12 | 0 / 0 | Roaring Lions | RSSSF (anguilla2010: o topo da tabela final ("Top of Final Standings")) |
| 2010/11 | 7 | 0 (0) | 0 | 0 | 0 / 0 | Kicks United | RSSSF (anguilla2011: o topo da tabela final, com os pontos ("Top of Final Table")) |
| 2011/12 | 7 | 0 (0) | 0 | 0 | 0 / 0 | Kicks United | lista de campeões da RSSSF (anguillachamp.html) |
| 2012/13 | 6 | 30 (30) | 136 | 0 | 1 / 0 | Attackers (Anguila) | RSSSF (anguilla2013) |
| 2013/14 | 6 | 0 (0) | 0 | 0 | 0 / 0 | Roaring Lions | lista de campeões da RSSSF (anguillachamp.html) |
| 2014/15 | 7 | 42 (42) | 168 | 0 | 1 / 0 | Kicks United | RSSSF (anguilla2015) |
| 2015/16 | 5 | 20 (20) | 91 | 0 | 1 / 0 | Salsa Ballers | RSSSF (anguilla2016) |
| 2016/17 | 9 | 16 (16) | 67 | 0 | 0 / 0 | Roaring Lions | RSSSF (anguilla2017) |
| 2018 | 8 | 27 (27) | 108 | 0 | 1 / 0 | Kicks United | RSSSF (anguilla2018) |
| 2019 | 9 | 0 (0) | 0 | 0 | 0 / 0 | None | RSSSF (anguilla2019: os participantes, na ordem da tabela da página (sem nenhum jogo conhecido)) |
| 2020 | 10 | 49 (49) | 224 | 0 | 1 / 0 | Roaring Lions | RSSSF (anguilla2020 + jogos da fase final) |
| 2021 | 11 | 46 (46) | 176 | 0 | 1 / 0 | Roaring Lions | RSSSF (anguilla2021) |
| 2022 | 11 | 62 (62) | 328 | 0 | 1 / 0 | Roaring Lions | RSSSF (anguilla2022 + jogos da fase final) |
| 2023 | 9 | 72 (72) | 342 | 0 | 1 / 0 | Doc's United | RSSSF (anguilla2023) |
| 2024 | 9 | 73 (72) | 292 | 0 | 1 / 0 | Doc's United | RSSSF (anguilla2024) |
| 2025 | 10 | 90 (90) | 379 | 0 | 1 / 0 | Roaring Lions | RSSSF (anguilla2025) |
| 2026 | 10 | 90 (90) | 400 | 0 | 1 / 0 | Attackers (Anguila) | RSSSF (anguilla2026) |

## Conferência e correções, edição a edição

### 1997/98

- a 1ª temporada da lista da RSSSF; não há página da temporada
- só o campeão (lista da RSSSF, anguillachamp.html): a RSSSF não tem os jogos desta temporada

### 1998/99

- a página: 3 pontos por vitória, 2 pelo empate com gols e 1 pelo 0-0 ("score draws 2 points, no score draws 1 point")
- a classificação é a ordem final da página ("Final Table"), sem os números: o A.L.H.C.S. Spartans, sem posição, empatado com o Roaring Lions em pontos e saldo, fica em 4º; o J.T. Stars desistiu ("dropped out"); a tabela de pouco depois da metade (6 ou 7 jogos por clube) fica fora
- o "Coca Cola Spartans International" é o Spartans International; o A.L.H.C.S. Spartans (o time da escola Albena Lake-Hodge) é outro clube (clubes_aia.py)
- a página da RSSSF tem só a tabela de pouco depois da metade do campeonato e a ordem final, sem os números

### 2000/01

- "5-3-0 point system" (a página): 5 pontos por vitória e 3 pelo empate
- o Caribbean All Stars tem 7 pontos na tabela, e a própria página duvida ("[8 points?]"): 1 vitória e 1 empate dão 8 (o ajuste de -1 na classificação)
- a página da RSSSF tem só a tabela final, sem os jogos

### 2001/02

- a página da RSSSF tem só a tabela final, sem os jogos

### 2002/03

- só o campeão (lista da RSSSF, anguillachamp.html): a página da temporada traz só a Soccerama 2002, um torneio de um dia, que fica de fora

### 2004

- o título saiu da final da temporada ("Season Final", 05/12/2004, The Valley): Spartans International 1-0 Cool Runnings FC; o resto da temporada não está na página

### 2005/06

- o título saiu da final mata-mata depois da fase regular ("Knock-Out Final (for championship)", 09/04/2006): Roaring Lions 1-0 Attackers; na fase regular o Roaring Lions foi 1º e o Spartans International 2º ("Top Final Ranking Regular Season"), sem os números
- participantes (7, a página): Spartans International, Roaring Lions, Kicks United, Jam Boyz, Full Monty, Attackers e Anguilla U-20 (a seleção sub-20); a classificação tem só o campeão e o vice da final
- a Soccerama, no fim da página, fica de fora

### 2006/07

- a classificação é a tabela da página de 19/02/2007 (11 jogos por clube); os jogos conhecidos são só os das rodadas 8 a 11; Roaring Lions x Spartan (marcado para 25/02, sem placar) fica de fora
- o 7º clube ("Jam Boys(?)", "probably Jam Boyz") desistiu depois de 6 derrotas: a linha dele dá só o saldo ("GD -29") e entra sem os gols
- o Knock-Out Tournament, no fim da página, fica de fora

### 2007/08

- a página tem 14 jogos e a tabela deles ("based on known results") e, à parte, o topo da tabela final (Attackers, Kicks United, Roaring Lions): a classificação é esse topo, e os outros 3 clubes entram depois, na ordem da tabela dos jogos conhecidos (que fecha com os 14 jogos)
- 2 jogos com a data em dúvida na página ("[Nov 7?]", "[Nov 24?]") ficam sem data
- o artilheiro (Addi John, do Attackers) vem sem o número de gols e fica de fora; a Knock-out Competition fica de fora

### 2008/09

- a página tem 7 jogos e o topo da tabela final com os pontos (Attackers 31, Kicks United 30, Spartan FC 21); "Final Round [Mar 22]" é a última rodada da liga, não uma fase final
- depois da 1ª rodada os jogos vêm só com a data: ficam sem rodada; um jogo com a data em dúvida ("[Dec 6?]") fica sem data
- "Cup Winners 2008/09: Attackers FC" é a copa e fica de fora

### 2009/10

- a página tem 2 jogos (14/02/2010, com os autores dos gols) e o topo da tabela final (Roaring Lions, Kicks United, Attackers); os outros participantes (Doc's United, Strikers, Salsa Ballers e Spartan FC) não têm posição na página
- a Knock-out Cup e o torneio de bairros Orlando Johnson ficam de fora

### 2010/11

- participantes (7, a página): Roaring Lions, Attackers, Doc's United, Spartans FC, Strikers, Salsa Ballers e Kicks United; só os 3 primeiros têm posição
- a página dá o artilheiro ("Topscorer": Glenville Allen, do Kicks United, 14 gols), mas é uma fonte só e ele fica fora do artilheiros.csv (D-75; revisão de 24/12, AIA1-002)
- a Soccerama 2010 e a final da Knock-out (Kicks United venceu o Roaring Lions, sem placar) ficam de fora
- o campeão e o topo da tabela final (os 3 primeiros, com os pontos; página da RSSSF anguilla2011): a RSSSF não tem os jogos desta temporada

### 2011/12

- participantes (7, a página): Spartans International, Attackers, Doc's United, Salsa Ballers, Strikers, Kicks United e Roaring Lions; a página tem só os jogos do Attackers nas 6 primeiras rodadas, sem placar
- só o campeão (lista da RSSSF, anguillachamp.html): a página da temporada tem só parte do calendário, sem nenhum placar

### 2012/13

- a tabela final aparece duas vezes na página (no começo e no fim): conta uma vez
- as copas (Knockout Championship, President's Cup, Soccerama) ficam de fora

### 2013/14

- participantes (6, a página): ALHCS Spartan, Attackers, Doc's United, Kicks United, Roaring Lions e Salsa Ballers
- só o campeão (lista da RSSSF, anguillachamp.html): a página da temporada tem só os participantes

### 2014/15

- as rodadas vêm fora de ordem na página (a 3ª antes da 2ª; Roaring Lions x Diamond, da 2ª, e Salsa Ballers x Kicks United, da 13ª, em 14/12/2014): ficam as datas da página
- Kicks United, Roaring Lions e Attackers empatam com 27 pontos: campeão o Kicks United, 1º da tabela e da lista

### 2015/16

- o Kicks United (campeão de 2014/15) e o Roaring Lions desistiram antes do campeonato (a página)
- a AFA Knockout Cup, no fim da página, fica de fora
- decidido fora de campo — Doc's United ALHCS Spartans (2015-12-13): awarded 0-3

### 2016/17

- a página tem só as 4 primeiras rodadas (16 jogos) e a tabela delas, que fecha com os jogos; o campeão (Roaring Lions, 1º dessa tabela) vem só declarado ("Champions: Roaring Lions FC"): a classificação é essa tabela, sem vice (o 2º depois de 4 rodadas não é o vice)
- o "Police" é o Enforcers (renomeado em 2017/18)

### 2018

- a lista chama de "2018" a temporada que a página chama de 2017/18 (a liga foi de fevereiro a maio de 2018)
- Doc's United x ALHCS Spartans Int'l ("unk", placar desconhecido) fica de fora: a tabela dá 6 jogos aos dois
- o Police FC passou a se chamar Enforcers FC ("Police FC were renamed Enforcers FC")
- o "ALHCS Spartan Int'l" perde o apóstrofo na leitura (o leitor comum descartava o jogo): é o ALHCS Spartans
- 4 jogos sem data na página ("[dates?]", "[Apr 22?]"); a Presidents Cup 2017 fica de fora

### 2019

- a lista: "apparently abandoned", e a WFR dá o Kicks United como campeão, sem confirmação de fonte local; sem campeão
- a página tem só o calendário de umas rodadas, sem nenhum placar, e a tabela toda zerada: a classificação são os 9 participantes, na ordem da página, sem números (a tabela zerada fica fora: os jogos podem ter sido jogados)
- a lista chama de "2019" a temporada que a página chama de 2018/19; a Presidents Cup 2018 fica de fora
- tabela anguilla2019:22 fora da conferência: tabela toda zerada de um campeonato abandonado sem nenhum placar na página (os números não são conhecidos: a WFR dá até um campeão)

### 2020

- o título saiu do playoff (semifinais, disputa do 3º lugar e final): Roaring Lions 3-0 Doc's United na final
- a tabela da fase regular aparece duas vezes na página: conta uma vez
- a Soccerama, a League Commissioner's Cup, a Digicel Champions League (os 5 primeiros, depois da liga) e o Knockout Tournament ficam de fora; o AFA Development Team (time da federação) jogou só esta temporada
- decidido fora de campo — Diamond FC Attackers (Anguila) (2020-02-12): awarded 3-0
- decidido fora de campo — Kicks United Attackers (Anguila) (2020-02-29): awarded 3-0

### 2021

- temporada abandonada pela covid-19 depois da 11ª rodada (a 4ª e uns jogos das rodadas 3, 5 e 6 não foram jogados) e playoff cancelado; o Roaring Lions foi declarado campeão em fevereiro de 2022 (a página): a classificação é a tabela da parada ("Table at abandonment"), que fecha com os 46 jogos (os clubes têm de 6 a 10 jogos)
- o Preseason Tournament, no fim da página, fica de fora
- decidido fora de campo — Salsa Ballers Kicks United (2021-07-24): awarded 0-3, Salsa Ballers forfeited

### 2022

- o título saiu do playoff (quartas, disputa do 5º lugar, semifinais, disputa do 3º lugar e final): Roaring Lions 1-1 Attackers na final, 5-3 nos pênaltis; o Doc's United, 1º da fase regular, perdeu a semifinal nos pênaltis
- o Salsa Ballers não foi às quartas nem à disputa do 5º lugar (W.O.); o Kicks United, que venceu esta, fica em 5º
- Eagle Claw 0-11 Attackers e Attackers 11-0 West End Predators foram abandonados e o placar valeu ("result apparently stood"), como a tabela conta
- a AFL Champions League e a AFL Development League (depois da liga) e a President's Cup ficam de fora
- decidido fora de campo — Doc's United Kicks United (2022-05-15): awarded 3-0, Kicks United forfeited
- decidido fora de campo — Roaring Lions West End Predators (2022-05-17): awarded 3-0, West End forfeited
- decidido fora de campo — Attackers (Anguila) Uprising (2022-06-10): awarded 3-0, Uprising forfeited
- decidido fora de campo — Attackers (Anguila) Salsa Ballers (2022-07-08): awarded 3-0, Salsa forfeited
- decidido fora de campo — Kicks United Salsa Ballers (2022-07-12): awarded 3-0, Salsa forfeited

### 2023

- a tabela da metade ("Halfway Table") fica fora da conferência; a final aparece duas vezes na página

### 2024

- Eagle Claw x Uprising de 03/05/2024 foi abandonado ("abd", sem placar) e jogado de novo em 10/07 (Eagle Claw 2-10 Uprising): fica a repetição, como a tabela conta
- a página não divide os jogos em rodadas
- decidido fora de campo — Roaring Lions Doc's United (2024-03-03): awarded 0-3
- decidido fora de campo — Doc's United West End Predators (2024-04-06): awarded 3-0
- abandonado/suspenso, sem valer — Eagle Claw Uprising (2024-05-03)

### 2025

- a tabela da metade ("Halfway Table") fica fora da conferência; a final aparece duas vezes na página
- decidido fora de campo — Uprising West End Predators (2025-03-04): awarded 3-0, West End forfeited
- decidido fora de campo — Lymers Roaring Lions (2025-04-08): awarded 0-3
- decidido fora de campo — Roaring Lions East Enders (2025-05-04): awarded 3-0
- decidido fora de campo — East Enders Lymers (2025-06-29): awarded 3-0

### 2026

- a linha do Attackers na tabela tem 13 vitórias, 4 empates e 3 derrotas (20 jogos) em 18 jogos: os 41 pontos e os jogos da página dão 2 empates (corrigido)
- a Super Four (vencida pelo Roaring Lions) é pós-temporada e fica de fora: o campeão é o Attackers, 1º da tabela (a lista); a President's Cup fica de fora
- decidido fora de campo — Uprising East Enders (2026-02-20): awarded 3-0
- decidido fora de campo — Roaring Lions Eagle Claw (2026-05-07): awarded 3-0
- decidido fora de campo — Doc's United Eagle Claw (2026-04-26): awarded 3-0, Eagle Claw forfeited
- decidido fora de campo — East Enders Eagle Claw (2026-05-12): awarded 3-0

