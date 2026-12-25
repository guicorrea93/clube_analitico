# Campeonato Granadino (1ª divisão de Granada) — coleta de dados

Gerado por `python coleta/grn-1/importar.py`. Pacote em `data/coleta/grn-1/pacote/`.

**Edições:** 35, uma por título, como a lista de campeões da RSSSF (`grenadachamp.html`, 30 títulos de 1962 a 2025; os anos "not known" e "no competition" sem edição), e as 5 edições sem campeão que têm página (2004, 2009 e 2010 abandonadas, 2016 sem final, 2019/20 abandonada depois de um jogo). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A): de cada página só a 1ª divisão; as copas, as divisões de baixo, as ligas regionais e a GFA Club Championship de 2020 ficam de fora; 2026, em andamento, também.

**Edições sem jogos (9) e com parte dos jogos (9):** até 1997 só o campeão (1986 só a tabela final); 1998 a 2006 e 2009 com parte dos jogos (2001 só a tabela).

**Fonte:** RSSSF (`data/coleta/grn-1/rsssf/`). A ESPN não cobre a liga.

**Clubes:** nomes e identidades no começo de `coleta/grn-1/clubes_grn.py` (sem os nomes de patrocinador; SAFL = St. Andrew's Football League, o campeão de 1999).

**Pontos:** 3 por vitória (2 na tabela de 1986).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1962 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Green Street | lista de campeões da RSSSF (grenadachamp.html) |
| 1975/76 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Queens Park Rangers | lista de campeões da RSSSF (grenadachamp.html) |
| 1982 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Queens Park Rangers | lista de campeões da RSSSF (grenadachamp.html) |
| 1984 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Queens Park Rangers | lista de campeões da RSSSF (grenadachamp.html) |
| 1986 | 9 | 0 (0) | 0 | 0 | 0 / 0 | Carenage FC | RSSSF (grenada86) |
| 1994 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Queens Park Rangers | lista de campeões da RSSSF (grenadachamp.html) |
| 1995 | 2 | 1 (1) | 1 | 0 | 0 / 0 | Queens Park Rangers | lista de campeões da RSSSF (grenadachamp.html) |
| 1996 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Queens Park Rangers | lista de campeões da RSSSF (grenadachamp.html) |
| 1997 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Seven Seas Rock City | lista de campeões da RSSSF (grenadachamp.html) |
| 1998 | 2 | 1 (1) | 5 | 0 | 0 / 0 | Fontenoy United | lista de campeões da RSSSF (grenadachamp.html) |
| 1999 | 10 | 37 (37) | 112 | 0 | 0 / 0 | SAFL | RSSSF (grenada99) |
| 2000 | 8 | 7 (7) | 19 | 0 | 0 / 0 | GBSS | RSSSF (grenada00) |
| 2001 | 8 | 0 (0) | 0 | 0 | 0 / 0 | GBSS | RSSSF (grenada01) |
| 2002 | 10 | 5 (5) | 15 | 0 | 0 / 0 | Queens Park Rangers | lista de campeões da RSSSF (grenadachamp.html) |
| 2003 | 10 | 77 (77) | 229 | 0 | 0 / 0 | Hurricanes FC | RSSSF (grenada03) |
| 2004 | 10 | 5 (5) | 15 | 0 | 0 / 0 | None | RSSSF (grenada04) |
| 2005 | 10 | 89 (89) | 223 | 0 | 0 / 1 | Paradise FC | RSSSF (grenada05) |
| 2006 | 10 | 45 (45) | 133 | 0 | 0 / 0 | Hurricanes FC | RSSSF (grenada06) |
| 2007 | 10 | 90 (90) | 282 | 0 | 1 / 0 | Paradise FC | RSSSF (grenada07) |
| 2008 | 10 | 90 (90) | 232 | 0 | 1 / 0 | Hurricanes FC | RSSSF (grenada08) |
| 2009 | 6 | 3 (3) | 12 | 0 | 0 / 0 | None | - |
| 2010 | 10 | 88 (84) | 242 | 0 | 1 / 0 | None | RSSSF (grenada2010) |
| 2011 | 10 | 90 (90) | 277 | 0 | 1 / 0 | Hard Rock (Granada) | RSSSF (grenada2011) |
| 2012 | 10 | 90 (90) | 263 | 0 | 1 / 0 | Hard Rock (Granada) | RSSSF (grenada2012) |
| 2013 | 10 | 90 (90) | 296 | 0 | 1 / 0 | Hard Rock (Granada) | RSSSF (grenada2013) |
| 2014 | 10 | 90 (90) | 282 | 0 | 1 / 0 | Paradise FC | RSSSF (grenada2014) |
| 2015 | 10 | 90 (90) | 272 | 0 | 1 / 0 | Hurricanes FC | RSSSF (grenada2015) |
| 2016 | 10 | 94 (94) | 334 | 0 | 1 / 0 | None | RSSSF (grenada2016 + jogos da fase final) |
| 2017/18 | 11 | 111 (108) | 350 | 0 | 1 / 0 | Hurricanes FC | RSSSF (grenada2017) |
| 2018/19 | 10 | 90 (90) | 292 | 0 | 1 / 0 | Paradise FC | RSSSF (grenada2019) |
| 2019/20 | 2 | 1 (1) | 7 | 0 | 1 / 0 | None | RSSSF (grenada2020) |
| 2021/22 | 10 | 90 (89) | 341 | 0 | 1 / 0 | Hurricanes FC | RSSSF (grenada2021) |
| 2023/24 | 10 | 90 (73) | 293 | 0 | 1 / 0 | Paradise FC | RSSSF (grenada2023) |
| 2024/25 | 10 | 90 (90) | 366 | 0 | 1 / 0 | Paradise FC | RSSSF (grenada2024) |
| 2025 | 10 | 88 (88) | 304 | 0 | 1 / 0 | St. John's Sports | RSSSF (grenada2025) |

## Conferência e correções, edição a edição

### 1962

- só o campeão (lista da RSSSF, grenadachamp.html): a RSSSF não tem os jogos desta temporada

### 1975/76

- só o campeão (lista da RSSSF, grenadachamp.html): a RSSSF não tem os jogos desta temporada

### 1982

- só o campeão (lista da RSSSF, grenadachamp.html): a RSSSF não tem os jogos desta temporada

### 1984

- só o campeão (lista da RSSSF, grenadachamp.html): a RSSSF não tem os jogos desta temporada

### 1986

- só a tabela final da página (grenada86, da "The Grenadian Voice" de 1987), com os nomes como a fonte dá; 2 pontos por vitória
- só a tabela final da página (grenada86), sem os jogos

### 1994

- só o campeão (lista da RSSSF, grenadachamp.html): a RSSSF não tem os jogos desta temporada

### 1995

- o único resultado conhecido ("Known result [just before Oct 18]"): Queens Park Rangers 1-0 Eagles Super Strikers, sem data (GRN1-012)

### 1996

- só o campeão (lista da RSSSF, grenadachamp.html): a RSSSF não tem os jogos desta temporada

### 1997

- só o campeão (lista da RSSSF, grenadachamp.html): a RSSSF não tem os jogos desta temporada

### 1998

- a página só tem a final da Heineken League (Fontenoy United 3-2 St. Andrew's Football League)

### 1999

- a página tem a tabela (16 ou 17 jogos dos 18) e parte dos jogos; o campeão da lista, "St. Andrews Football League", é o clube SAFL ("Cable Vision SAFL won the championship")
- empate sem placar conhecido — GBSS Hurricanes FC (s/d)
- empate sem placar conhecido — Police (Granada) Happy Hill SC (s/d)

### 2000

- Paradise rebaixado (8º e último): em 2001 está na 2ª divisão (grenada01, "Second Level": "3.Paradise"; GRN1-001)
- vitória do visitante sem placar conhecido — Paradise FC Queens Park Rangers (2000-06-06)

### 2001

- só a tabela final da página (grenada01), sem os jogos
- só a tabela final da página (grenada01), sem os jogos

### 2002

- a página tem só a 1ª rodada e o campeão (Queens Park Rangers)
- tabela grenada02:28 fora da conferência: tabela depois da 1ª rodada: não é a classificação

### 2003

- empate sem placar conhecido — Carenage FC Queens Park Rangers (2003-06-08)
- empate sem placar conhecido — Queens Park Rangers Springs (2003-06-14)
- vitória do mandante sem placar conhecido — Paradise FC Carenage FC (2003-06-14)
- vitória do mandante sem placar conhecido — Fontenoy United Carenage FC (2003-06-22)
- empate sem placar conhecido — Queens Park Rangers GBSS (2003-06-22)
- vitória do visitante sem placar conhecido — Carenage FC Springs (2003-06-30)
- vitória do visitante sem placar conhecido — GBSS Hard Rock (Granada) (s/d)

### 2004

- campeonato abandonado: a página tem poucos jogos e uma tabela do começo

### 2005

- St. John's Sports x Hurricanes "drw" entra como empate sem placar ("[0-0?, 1-1?, 2-2?]"); Springs "lt" Hurricane (vitória sem placar) fica sem gols, e a tabela diverge nos gols do Hurricanes e do Springs
- artilheiro: Nigel Bishop (GBSS), 15 gols (RSSSF, "Topscorers", e Wikipédia en, GFA Premier League; GRN1-007)
- tabela publicada x jogos — grenada05:21: Hurricanes FC tabela [18, 11, 2, 5, 35, 17] jogos [18, 11, 2, 5, 23, 14] — a diferença vem de Springs x Hurricanes FC (2005-07-24), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — grenada05:21: Springs tabela [18, 5, 6, 7, 12, 24] jogos [18, 5, 6, 7, 11, 14] — a diferença vem de Springs x Hurricanes FC (2005-07-24), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- vitória do visitante sem placar conhecido — Springs Hurricanes FC (2005-07-24)
- empate sem placar conhecido — St. John's Sports Hurricanes FC (s/d): 0-0?, 1-1?, 2-2?

### 2006

- sem ocorrências

### 2007

- decidido fora de campo — Police (Granada) Hurricanes FC (2007-10-21): awarded 0-3

### 2008

- sem ocorrências

### 2009

- campeonato abandonado: a página tem 3 jogos

### 2010

- campeonato abandonado (o Paradise ficou com o prêmio do 1º lugar): a classificação é a tabela da página
- os últimos jogos são de 22 e 23/01/2011 ("[Jan 22]"): a edição vai de 2010 a 2011 (GRN1-011)
- decidido fora de campo — Eagles Super Strikers Chantimelle FC (2010-11-10): awarded 3-0
- abandonado/suspenso, sem valer — Fontenoy United GBSS (2011-01-22)
- decidido fora de campo — Eagles Super Strikers South Stars (2010-10-09): awarded 0-3
- decidido fora de campo — Hard Rock (Granada) GBSS (2010-12-09): awarded 3-0
- decidido fora de campo — Eagles Super Strikers Ball Dogs (2010-12-09): awarded 3-0
- abandonado/suspenso, sem valer — South Stars Queens Park Rangers (2010-12-09)
- decidido fora de campo — Chantimelle FC Hard Rock (Granada) (2010-12-12): awarded 0-3
- decidido fora de campo — GBSS Eagles Super Strikers (2010-12-12): awarded 3-0
- decidido fora de campo — Hurricanes FC South Stars (2010-12-12): awarded 3-0
- decidido fora de campo — Queens Park Rangers Paradise FC (2011-01-22): awarded 0-3
- decidido fora de campo — Eagles Super Strikers Fontenoy United (2010-12-15): awarded 3-0
- decidido fora de campo — Paradise FC Ball Dogs (2010-12-15): awarded 3-0
- abandonado/suspenso, sem valer — Queens Park Rangers GBSS (2010-12-15)
- abandonado/suspenso, sem valer — South Stars Chantimelle FC (2010-12-15)
- decidido fora de campo — Hurricanes FC Eagles Super Strikers (2010-12-18): awarded 3-0
- decidido fora de campo — GBSS Paradise FC (2010-12-18): awarded 0-3
- decidido fora de campo — Fontenoy United South Stars (2010-12-19): awarded 3-0
- decidido fora de campo — Chantimelle FC Queens Park Rangers (2010-12-19): awarded 3-0

### 2011

- decidido fora de campo — South Stars Chantimelle FC (2011-06-25): awarded 0-3
- decidido fora de campo — South Stars Ball Dogs (2011-07-30): awarded 0-3
- decidido fora de campo — South Stars Hard Rock (Granada) (2011-10-16): awarded 0-3
- decidido fora de campo — Fontenoy United South Stars (2011-10-08): awarded 3-0
- decidido fora de campo — GBSS South Stars (2011-10-30): awarded 3-0
- decidido fora de campo — Paradise FC Chantimelle FC (2011-10-30): awarded 3-0

### 2012

- decidido fora de campo — Queens Park Rangers Hurricanes FC (2012-07-01): awarded 3-0
- decidido fora de campo — Boca Juniors (Granada) Paradise FC (2012-10-28): awarded 0-3
- decidido fora de campo — Police (Granada) Boca Juniors (Granada) (2012-11-04): awarded 3-0

### 2013

- decidido fora de campo — Paradise FC Hard Rock (Granada) (2013-11-10): awarded 0-3; remaining 35' was not played; jogo repetido (o primeiro foi suspenso)
- decidido fora de campo — GBSS Eagles Super Strikers (2013-11-17): awarded 0-3, GBSS dns

### 2014

- os dois jogos de "[Apr 24]" da rodada 10 são de 24/08/2014 (erro de digitação da página; o ogol dá 24/08; GRN1-018)

### 2015

- decidido fora de campo — New Hampshire United Hurricanes FC (2015-07-18): awarded 0-3, Hampshire dns
- decidido fora de campo — Fontenoy United New Hampshire United (2015-08-02): awarded 3-0, Hampshire dns
- decidido fora de campo — New Hampshire United Hard Rock (Granada) (2015-07-25): awarded 0-5, Hampshire dns
- decidido fora de campo — New Hampshire United St. John's Sports (2015-09-24): awarded 0-3, Hampshire United dns
- decidido fora de campo — Queens Park Rangers New Hampshire United (2015-09-12): awarded 3-0, Hampshire United dns
- decidido fora de campo — Paradise FC New Hampshire United (2015-09-20): awarded 3-0, Hampshire United dns
- decidido fora de campo — New Hampshire United Chantimelle FC (2015-10-04): awarded 0-3, Hampshire United dns
- decidido fora de campo — GBSS New Hampshire United (2015-10-24): awarded 3-0, Hampshire United dns

### 2016

- sem final: a fase regular completa e a decisão ("Championship Playoff") entre os quatro primeiros, que só dois jogaram; a lista não dá o título a ninguém (D-214: sem título, com a dúvida na observação da edição)
- classificação pela D-02 (GRN1-005): números de todos os jogos (a semifinal entra) e a fase alcançada: o Hard Rock, que venceu a semifinal, em 1º; os outros semifinalistas depois, pelos pontos
- decidido fora de campo — Fontenoy United Chantimelle FC (2016-09-04): awarded 0-3; abandoned at 0-0 in first half due to incident
- não jogado — Paradise FC Mount Rich SC (2016-12-11)
- não jogado — Mount Rich SC Paradise FC (2016-12-14)

### 2017/18

- abandonado/suspenso, sem valer — Paradise FC GBSS (2017-06-24): match abandoned; award of 0-3 revoked
- decidido fora de campo — Paradise FC GBSS (2018-01-18): awarded 3-0, GBSS forfeited; jogo repetido (o primeiro foi suspenso)
- decidido fora de campo — SAB Spartans Chantimelle FC (2017-08-27): awarded 3-0, Chantimelle forfeited
- decidido fora de campo — TAMCC Queens Park Rangers (2017-09-30): awarded 0-3, TAMCC forfeited
- decidido fora de campo — Chantimelle FC Paradise FC (2017-10-01): awarded 0-3, Chantimelle forfeited
- decidido fora de campo — Eagles Super Strikers TAMCC (2017-11-14): awarded 3-0, TAMCC forfeited
- decidido fora de campo — SAB Spartans Eagles Super Strikers (2017-12-14): awarded 0-3, Spartans showed with insufficiently many players
- decidido fora de campo — TAMCC Paradise FC (2018-01-21): awarded 0-3, TAMCC forfeited
- decidido fora de campo — Eagles Super Strikers St. John's Sports (2018-01-21): awarded 3-0, St. John's forfeited
- não jogado — Hurricanes FC Queens Park Rangers (2018-01-21): annulled, neither team showed
- não jogado — SAB Spartans GBSS (2018-01-21): annulled, neither team showed

### 2018/19

- Eagles Super Strikers x Happy Hill: "declared void; awarded as a 0-0 loss to both clubs": fica como decidido fora de campo, sem gols, e conta derrota para os dois, como a tabela (GRN1-019)
- decidido fora de campo — Eagles Super Strikers Happy Hill SC (2018-09-16): declared void; awarded as a 0-0 loss to both clubs; originally 5-4
- decidido fora de campo — Happy Hill SC St. John's Sports (2018-09-23): awarded 0-3, originally 2-4
- decidido fora de campo — St. John's Sports GBSS (2019-01-12): awarded 3-0, GBSS dns
- decidido fora de campo — Paradise FC Happy Hill SC (2019-01-13): awarded 3-0, Happy Hill dns
- decidido fora de campo — Queens Park Rangers Hurricanes FC (2019-01-13): awarded 0-3; abandoned due to crowd trouble
- decidido fora de campo — Mount Rich SC Happy Hill SC (2019-03-03): awarded 3-0, Happy Hill dns
- decidido fora de campo — Eagles Super Strikers St. John's Sports (2019-03-09): awarded 0-3, Eagles walked off

### 2019/20

- campeonato abandonado depois de um jogo; a GFA Club Championship de 2020, que ficou no lugar, fica de fora
- a classificação é a "Table at abandonment" da página, com os 8 clubes (GRN1-010)

### 2021/22

- três vitórias do Chantimelle foram dadas aos adversários depois da temporada ("awarded 0-3, originally ..."); vale a "Final Table" da página, e a "Original Final Table" fica fora da conferência
- as rodadas 1 a 12 (maio a agosto, sem o ano na página) são de 2021, como o ogol dá (GRN1-003)
- tabela grenada2021:220 fora da conferência: a "Original Final Table", de antes de três vitórias do Chantimelle serem dadas aos adversários (a "Final Table" da página, a de depois, é a que vale)
- decidido fora de campo — Chantimelle FC Mount Rich SC (2021-06-12): awarded 0-3, originally 2-1
- decidido fora de campo — Eagles Super Strikers Chantimelle FC (2021-06-19): awarded 3-0, originally 1-2
- decidido fora de campo — Chantimelle FC St. John's Sports (2021-07-27): awarded 0-3; originally 5-3
- decidido fora de campo — Hurricanes FC FC Camerhogne (2022-03-12): awarded 3-0, Camerhogne dns
- não jogado — Chantimelle FC Eagles Super Strikers (2022-07-16): declared void
- decidido fora de campo — St. John's Sports Chantimelle FC (2022-08-14): awarded 3-0, Chantimelle dns
- decidido fora de campo — Hurricanes FC Eagles Super Strikers (2022-08-20): awarded 3-0, Eagles Super Strikers dns
- decidido fora de campo — Eagles Super Strikers FC Camerhogne (2022-08-28): awarded 0-3, Eagles Super Strikers dns

### 2023/24

- Happy Hill SC e Sunsetters saíram (ou foram excluídos) no meio: os resultados deles no 2º turno foram anulados, e eles ficam no fim da classificação, sem posição na página
- Happy Hill SC rebaixado: em 2024/25 joga a 2ª divisão (grenada2024, "Division I": "8.Happy Hill SC ... [R]"); o Sunsetters some sem prova de rebaixamento e fica sem a marca (GRN1-001)
- decidido fora de campo — FC Camerhogne Sunsetters (2023-09-03): awarded 3-0, Sunsetters forfeited
- anulado — Happy Hill SC 0-1 Hurricanes FC (2023-09-23): annulled
- anulado — Sunsetters 0-1 Mount Rich SC (2023-09-23): annulled
- não jogado — Mount Rich SC Happy Hill SC (2023-10-08)
- anulado — Queens Park Rangers 4-1 Sunsetters (2023-10-08): annulled
- anulado — Sunsetters 1-1 St. John's Sports (2023-10-15): annulled
- anulado — Happy Hill SC 1-0 Hard Rock (Granada) (2023-10-22): annulled
- anulado — SAB Spartans 5-3 Sunsetters (2023-10-29): annulled
- anulado — Queens Park Rangers 8-0 Happy Hill SC (2023-11-26): annulled
- anulado — Sunsetters 0-8 Hurricanes FC (2024-01-21): annulled
- não jogado — Happy Hill SC FC Camerhogne (2024-01-21)
- não jogado — Hard Rock (Granada) Sunsetters (2024-01-28)
- não jogado — St. John's Sports Happy Hill SC (2024-01-28)
- não jogado — Happy Hill SC Paradise FC (2024-02-04)
- não jogado — Sunsetters FC Camerhogne (2024-02-04)
- não jogado — Paradise FC Sunsetters (2024-02-18)
- não jogado — SAB Spartans Happy Hill SC (2024-02-18)
- não jogado — Sunsetters Happy Hill SC (2024-03-03)

### 2024/25

- decidido fora de campo — Fontenoy United Queens Park Rangers (2024-06-23): awarded 3-0; originally 0-3
- decidido fora de campo — Fontenoy United Mount Rich SC (2024-09-01): awarded 0-3; originally 2-1
- decidido fora de campo — Hurricanes FC Mount Rich SC (2025-01-11): awarded 3-0, Mount Rich forfeited
- decidido fora de campo — Shamrock (Granada) FC Camerhogne (2025-01-26): awarded 3-0, Camerhogne forfeited

### 2025

- decidido fora de campo — Hard Rock (Granada) Shamrock (Granada) (2025-11-09): awarded 3-0, Shamrock walked off

