# Campeonato Barbadiano (1ª divisão de Barbados) — coleta de dados

Gerado por `python coleta/brb-1/importar.py`. Pacote em `data/coleta/brb-1/pacote/`.

**Edições:** 67, uma por título, como a lista de campeões da RSSSF (`barbchamp.html`, 66 títulos de 1937/38 a 2026; os anos "not known" e "not held" sem edição), e 2020, abandonado sem campeão. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): de cada página só a 1ª divisão; as copas, as divisões de baixo e o Super 8 ficam de fora; a liga da Challenge Cup de antes de 1937 (na lista das copas) também.

**Edições sem jogos (33) e com parte dos jogos (12):** até 1997 quase só o campeão (1950, 1951, 1952, 1961, 1964, 1966 e 1967 com jogos ou a tabela); 1998 a 2002 e 2004 com parte dos jogos.

**Fonte:** RSSSF (`data/coleta/brb-1/rsssf/`). A ESPN não cobre a liga.

**Clubes:** nomes e identidades no começo de `coleta/brb-1/clubes_brb.py` (Weymouth Wales = New South Wales = Pan-Am Wales, como a RSSSF conta; BDF = Barbados Defence Force).

**Pontos:** 2 por vitória nas tabelas antigas (até 1967) e 3 depois.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1937/38 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Rovers (Barbados) | lista de campeões da RSSSF (barbchamp.html) |
| 1938/39 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Spartan | lista de campeões da RSSSF (barbchamp.html) |
| 1947/48 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Spartan | lista de campeões da RSSSF (barbchamp.html) |
| 1949 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Spartan | lista de campeões da RSSSF (barbchamp.html) |
| 1950 | 6 | 26 (26) | 89 | 0 | 0 / 0 | Spartan | RSSSF (barb50) |
| 1951 | 5 | 20 (20) | 69 | 0 | 0 / 0 | Spartan | RSSSF (barb51) |
| 1952 | 6 | 29 (29) | 72 | 0 | 0 / 0 | Empire (Barbados) | RSSSF (barb52) |
| 1959 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Empire (Barbados) | lista de campeões da RSSSF (barbchamp.html) |
| 1960 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Everton (Barbados) | lista de campeões da RSSSF (barbchamp.html) |
| 1961 | 11 | 0 (0) | 0 | 0 | 0 / 0 | Everton (Barbados) | RSSSF (barb61) |
| 1962 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Everton (Barbados) | lista de campeões da RSSSF (barbchamp.html) |
| 1963 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Weymouth Wales | lista de campeões da RSSSF (barbchamp.html) |
| 1964 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Notre Dame SC | RSSSF (barb64, tabela parcial) |
| 1965 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Weymouth Wales | lista de campeões da RSSSF (barbchamp.html) |
| 1966 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Everton (Barbados) | RSSSF (barb66) |
| 1967 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Weymouth Wales | RSSSF (barb67) |
| 1968 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Beverley Hills | lista de campeões da RSSSF (barbchamp.html) |
| 1969 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Weymouth Wales | lista de campeões da RSSSF (barbchamp.html) |
| 1970 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Weymouth Wales | lista de campeões da RSSSF (barbchamp.html) |
| 1971 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Weymouth Wales | lista de campeões da RSSSF (barbchamp.html) |
| 1972 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Weymouth Wales | lista de campeões da RSSSF (barbchamp.html) |
| 1973 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Weymouth Wales | lista de campeões da RSSSF (barbchamp.html) |
| 1974 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Weymouth Wales | lista de campeões da RSSSF (barbchamp.html) |
| 1975 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Weymouth Wales | lista de campeões da RSSSF (barbchamp.html) |
| 1976 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Weymouth Wales | lista de campeões da RSSSF (barbchamp.html) |
| 1978 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Weymouth Wales | lista de campeões da RSSSF (barbchamp.html) |
| 1981 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Weymouth Wales | lista de campeões da RSSSF (barbchamp.html) |
| 1982 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Pinelands | lista de campeões da RSSSF (barbchamp.html) |
| 1984 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Weymouth Wales | lista de campeões da RSSSF (barbchamp.html) |
| 1985 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Pinelands | lista de campeões da RSSSF (barbchamp.html) |
| 1986 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Weymouth Wales | lista de campeões da RSSSF (barbchamp.html) |
| 1987 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Everton (Barbados) | lista de campeões da RSSSF (barbchamp.html) |
| 1988 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Pride of Gall Hill | lista de campeões da RSSSF (barbchamp.html) |
| 1989 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Paradise (Barbados) | lista de campeões da RSSSF (barbchamp.html) |
| 1990 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Brittons Hill | lista de campeões da RSSSF (barbchamp.html) |
| 1992 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Pinelands | lista de campeões da RSSSF (barbchamp.html) |
| 1993 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Pride of Gall Hill | lista de campeões da RSSSF (barbchamp.html) |
| 1995 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Barbados Defence Force | lista de campeões da RSSSF (barbchamp.html) |
| 1996 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Paradise (Barbados) | lista de campeões da RSSSF (barbchamp.html) |
| 1997 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Notre Dame SC | lista de campeões da RSSSF (barbchamp.html) |
| 1998 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Notre Dame SC | lista de campeões da RSSSF (barbchamp.html) |
| 1999 | 9 | 18 (18) | 54 | 0 | 0 / 0 | Notre Dame SC | RSSSF (barb99, tabela parcial) |
| 2000 | 8 | 43 (43) | 71 | 0 | 0 / 0 | Notre Dame SC | RSSSF (barb00, tabela parcial) |
| 2001 | 9 | 72 (72) | 252 | 116 | 1 / 0 | Paradise (Barbados) | RSSSF (barb01) |
| 2002 | 9 | 12 (12) | 53 | 53 | 0 / 0 | Notre Dame SC | RSSSF (barb02) |
| 2003 | 12 | 63 (63) | 217 | 144 | 2 / 0 | Paradise (Barbados) | RSSSF (barb03 + jogos da fase final) |
| 2004 | 12 | 82 (82) | 262 | 58 | 0 / 0 | Notre Dame SC | RSSSF (barb04) |
| 2005 | 10 | 90 (90) | 311 | 0 | 1 / 0 | Notre Dame SC | RSSSF (barb05) |
| 2006 | 10 | 90 (90) | 257 | 123 | 1 / 0 | Youth Milan | RSSSF (barb06) |
| 2007 | 10 | 90 (90) | 296 | 293 | 1 / 0 | Barbados Defence Force | RSSSF (barb07) |
| 2008 | 11 | 115 (110) | 400 | 375 | 1 / 0 | Notre Dame SC | RSSSF (barb08) |
| 2009 | 11 | 110 (110) | 353 | 336 | 1 / 0 | Brittons Hill | RSSSF (barb09) |
| 2010 | 10 | 81 (81) | 205 | 192 | 1 / 0 | Notre Dame SC | RSSSF (barb2010) |
| 2011 | 10 | 91 (90) | 273 | 270 | 1 / 0 | Youth Milan | RSSSF (barb2011) |
| 2012 | 10 | 90 (90) | 260 | 0 | 1 / 0 | Weymouth Wales | RSSSF (barb2012) |
| 2013 | 10 | 90 (90) | 304 | 0 | 1 / 0 | Barbados Defence Force | RSSSF (barb2013) |
| 2014 | 10 | 90 (90) | 298 | 0 | 1 / 0 | Barbados Defence Force | RSSSF (barb2014) |
| 2015 | 10 | 90 (90) | 312 | 0 | 1 / 0 | Barbados Defence Force | RSSSF (barb2015) |
| 2016 | 10 | 90 (90) | 377 | 0 | 1 / 0 | University of the West Indies | RSSSF (barb2016) |
| 2017 | 10 | 90 (90) | 308 | 0 | 1 / 0 | Weymouth Wales | RSSSF (barb2017) |
| 2018 | 12 | 98 (98) | 376 | 3 | 2 / 0 | Weymouth Wales | RSSSF (barb2018 + jogos da fase final) |
| 2019 | 12 | 136 (136) | 528 | 0 | 3 / 0 | Barbados Defence Force | RSSSF (barb2019 + jogos da fase final) |
| 2020 | 12 | 42 (42) | 134 | 0 | 1 / 0 | None | RSSSF (barb2020) |
| 2023 | 12 | 132 (132) | 557 | 0 | 1 / 0 | Weymouth Wales | RSSSF (barb2023) |
| 2024 | 10 | 90 (90) | 316 | 0 | 1 / 0 | Weymouth Wales | RSSSF (barb2024) |
| 2025 | 10 | 90 (90) | 345 | 0 | 1 / 0 | Weymouth Wales | RSSSF (barb2025) |
| 2026 | 10 | 91 (90) | 313 | 0 | 1 / 0 | Weymouth Wales | RSSSF (barb2026) |

## Conferência e correções, edição a edição

### 1937/38

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1938/39

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1947/48

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1949

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1950

- sem ocorrências

### 1951

- a ordem é a da "Final Table" da página: os três primeiros empatam em 10 pontos e o desempate é o goal average (gols pró/contra: Spartan 20/9, Notre Dame 13/7, Carlton 19/12; BRB1-004)

### 1952

- sem ocorrências

### 1959

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1960

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1961

- sem ocorrências

### 1962

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1963

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1964

- só a ordem e os pontos da tabela da página ("reportedly"; BRB1-005): Pickwick Rovers rebaixado ("[relegated]"); a página diz que os times de escola parecem não cair

### 1965

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1966

- sem ocorrências

### 1967

- sem ocorrências

### 1968

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1969

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1970

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1971

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1972

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1973

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1974

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1975

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1976

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1978

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1981

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1982

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1984

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1985

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1986

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1987

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1988

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1989

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1990

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1992

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1993

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1995

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1996

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1997

- só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada

### 1998

- a página só conta as duas fases (sem os jogos) e dá o topo da 2ª fase

### 1999

- a página não dá a tabela final: o topo (Notre Dame 27, Youth Milan 26, Paradise 24) é o "Top of table" depois dos jogos de 16/05, o resto na ordem da "Table (mid-April)" (D-213, BRB1-003); faltam na conta os jogos de 23 e 30/05
- os "bt"/"lt" com "[on pen]" são empates decididos nos pênaltis (2 pontos para quem ganha, 1 para quem perde), não vitórias: entram como empate sem placar (BRB1-012)
- vitória do mandante sem placar conhecido — Pinelands Youth Milan (s/d)
- empate sem placar conhecido — Brittons Hill Paradise (Barbados) (s/d): decidido nos pênaltis: venceu o Britton's Hill (5-4) (a página diz só quem venceu: "bt" com "on pen"); data provável 18/04/1999 (a página põe "?")

### 2000

- os jogos adiados para maio ("Postponed matches [May]") ficam sem data
- vitória do mandante sem placar conhecido — Notre Dame SC Brittons Hill (s/d)
- vitória do visitante sem placar conhecido — Pinelands Youth Milan (s/d)
- empate sem placar conhecido — Paradise (Barbados) Notre Dame SC (2000-01-30): decidido nos pênaltis: venceu o Notre Dame
- vitória do visitante sem placar conhecido — Spooners Hill Notre Dame SC (s/d)
- vitória do visitante sem placar conhecido — Spooners Hill Brittons Hill (2000-02-20)
- vitória do mandante sem placar conhecido — Pinelands Benfica (Barbados) (2000-02-20)
- empate sem placar conhecido — Brittons Hill Pride of Gall Hill (s/d): decidido nos pênaltis: venceu o Gall Hill (a página diz só quem venceu: "lt" com "on pen")
- vitória do mandante sem placar conhecido — Benfica (Barbados) Spooners Hill (s/d)
- vitória do visitante sem placar conhecido — Benfica (Barbados) Brittons Hill (s/d)
- vitória do mandante sem placar conhecido — Youth Milan Spooners Hill (s/d)
- vitória do visitante sem placar conhecido — Pinelands Pride of Gall Hill (s/d)
- empate sem placar conhecido — Notre Dame SC Paradise (Barbados) (s/d): decidido nos pênaltis: venceu o Paradise (a página diz só quem venceu: "lt" com "on pen")
- W.O./pontos para o mandante — Paradise (Barbados) Spooners Hill (s/d): Spooners Hill dns

### 2001

- a seleção sub-21 do país jogou a 1ª divisão ("Under 21"; em 2002 "Barbados U-21")
- empates decididos nos pênaltis (2 pontos para quem ganha, 1 para quem perde): a "Final Table" dá os empates ganhos/perdidos nos pênaltis ("13  2/ 0  1"); os 72 jogos estão na página e fecham com ela (BRB1-001)
- Pinelands rebaixado: abaixo da linha de corte da "Final Table" e fora da 1ª de 2002, quando sobe o BDF ("Promoted: BDF")

### 2002

- sem ocorrências

### 2003

- abandonado/suspenso, sem valer — Barbados Defence Force Ellerton (2003-01-25): abd at 2-1 in 84' after Rondell Pollard (BDF) collapsed and died on

### 2004

- os "Inferred Results" (entre 10/04 e 02/05/2004) ficam sem data e com o mando da página, que não é certo (observação em cada jogo; BRB1-023)
- dois jogos com o adversário em dúvida na página ("Ellerton (or Eden Stars?)", "Eden Stars (or Ellerton?)"): fica o nome que a página dá primeiro

### 2005

- sem ocorrências

### 2006

- decidido fora de campo — Paradise (Barbados) Brittons Hill (2006-04-29): awarded 0-3
- decidido fora de campo — Brittons Hill Paradise (Barbados) (2006-07-09): awarded 3-0, Paradise dns

### 2007

- decidido fora de campo — Eden Stars Haggatt Hall (2007-07-17): awarded 0-3; abandoned at 0-2 at half-time

### 2008

- não jogado — Paradise (Barbados) Technico (2008-02-17)
- não jogado — Barbados Defence Force Pride of Gall Hill (2008-02-17)
- não jogado — Maxwell Brittons Hill (2008-02-17)
- não jogado — Youth Milan Tudor Bridge (2008-02-19)
- não jogado — Notre Dame SC Silver Sands (2008-02-19)
- decidido fora de campo — Brittons Hill Youth Milan (2008-10-16): remaining 14'; awarded 3-0, Youth Milan dns; jogo repetido (o primeiro foi suspenso)
- decidido fora de campo — Silver Sands Youth Milan (2008-11-13): awarded 0-3, Silver Sands dns
- decidido fora de campo — Silver Sands Tudor Bridge (2008-11-04): awarded 3-0, Tudor Bridge dns

### 2009

- decidido fora de campo — Maxwell Silver Sands (2009-04-18): awarded 0-3, Maxwell dns
- decidido fora de campo — Maxwell Notre Dame SC (2009-05-30): awarded 0-3
- decidido fora de campo — Youth Milan Maxwell (2009-06-07): awarded 3-0, Maxwell showed with 7 players

### 2010

- decidido fora de campo — Barbados Defence Force Weymouth Wales (2010-03-21): awarded 0-3, BDF withdrew
- decidido fora de campo — Paradise (Barbados) Barbados Defence Force (2010-03-23): awarded 3-0, BDF withdrew
- decidido fora de campo — Pride of Gall Hill Barbados Defence Force (2010-04-04): awarded 3-0, BDF withdrew

### 2011

- abandonado/suspenso, sem valer — Notre Dame SC Paradise (Barbados) (2011-02-20): abandoned at 1-1 after ball went out of play and could not be located
- decidido fora de campo — Paradise (Barbados) Pride of Gall Hill (2011-06-26): awarded 3-0, originally 1-2

### 2012

- decidido fora de campo — Bagatelle Dayrells Road (2012-05-03): awarded 0-3; match abandoned at 2-0

### 2013

- sem ocorrências

### 2014

- sem ocorrências

### 2015

- sem ocorrências

### 2016

- a "Final Table" põe o Brittons Hill (20 pontos) acima do Notre Dame (21): a ordem é corrigida pela soma dos jogos e pela Wikipedia en (BRB1-010)
- decidido fora de campo — Pinelands Weymouth Wales (2016-06-16): awarded 0-3, Pinelands dns

### 2017

- sem ocorrências

### 2018

- Rendezvous com -5 pontos: 12 pontos de punição ("NB: Rendezvous 12 points deducted"; BRB1-009)
- corrigido — Silver Sands x Weymouth Wales (2018-05-20): mando repetido na página; o ogol dá Silver Sands 1-6 Weymouth Wales (BRB1-020)
- decidido fora de campo — Rendezvous Weymouth Wales (2018-04-30): awarded 0-3, Rendezvous forfeited
- decidido fora de campo — Rendezvous Notre Dame SC (2018-06-23): awarded 0-3, Rendezvous forfeited

### 2019

- a tabela do começo da página ("Tables:") é anterior ao último jogo (Weymouth Wales 1-1 Empire, 07/05/2019): a "Final Tables" conta esse jogo e fecha com os jogos (BRB1-019)
- a temporada começou em 21/10/2018 (Wikipedia en e ogol): os jogos de outubro a dezembro são de 2018 (BRB1-007)
- tabela barb2019:29 fora da conferência: tabela anterior ao último jogo (07/05/2019); a "Final Tables" fecha com os jogos
- tabela barb2019:41 fora da conferência: tabela anterior ao último jogo (07/05/2019); a "Final Tables" fecha com os jogos

### 2020

- campeonato abandonado (pandemia de covid-19), sem campeão; a classificação é a "Table at abandonment" da página (BRB1-021)

### 2023

- decidido fora de campo — Barbados Defence Force Ellerton (2023-08-12): awarded 0-3, BDF forfeited
- decidido fora de campo — Empire (Barbados) Silver Sands (2023-08-17): awarded 3-0, Silver Sands forfeited

### 2024

- sem ocorrências

### 2025

- decidido fora de campo — Deacons FC Weymouth Wales (2025-02-11): awarded 0-3; abandoned at 0-2 at half-time due to injured player

### 2026

- decidido fora de campo — Wotton Weymouth Wales (2026-04-05): awarded 0-3, Wotton forfeited
- abandonado/suspenso, sem valer — Brittons Hill Paradise (Barbados) (2026-05-10): abandoned at half-time

