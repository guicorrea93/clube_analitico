# Campeonato Guianense (Champions of Champions / Carib League / NFL / Elite League) — coleta de dados

Gerado por `python coleta/guy-1/importar.py`. Pacote em `data/coleta/guy-1/pacote/`.

**Edições:** 22, uma por título, como a lista de campeões da RSSSF (`guyanachamp.html`, "National Championship"). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A: os 22 títulos): Champions of Champions (1977/78, 1990, 1991/92, 1992), Carib League (1994/95 a 1997, "considered the national club championship"), NBIC (1998, o torneio de 1998/99), National Football League / Super League / Premier League (2000/01 a 2013/14, sem os classificatórios) e Elite League (2015/16 a 2025, sem os playoffs de acesso). Os anos "not known" e "not held" não têm edição; a 2026/27 (`guyana2027.html`) fica para depois da final.

**Edições sem jogos (4) e com parte dos jogos (5):** 1977/78, 1990, 1996 e 1997 só o campeão; 1991/92, 1994/95 e 1995/96 com a fase final e alguns jogos; 2000/01 e 2012 com a tabela publicada e parte dos jogos.

**Fonte:** RSSSF (`data/coleta/guy-1/rsssf/`). A ESPN não cobre a liga; o ogol só para os escudos.

**Clubes:** nomes e identidades no começo de `coleta/guy-1/clubes_guy.py` (Conquerors = Fruta Conquerors; GDF = Guyana Defence Force; Police = Guyana Police Force; Bakewell Topp XX = Topp XX; Pouderoyen = Seawall United (D-99); dois Beacons, o Beacons (Bartica) e o Beacon FC de Georgetown, ex-YSM Beacon (D-100)). Homônimos de clubes do banco levam o país: Arsenal, Botafogo, Santos e Western Tigers (Guiana).

**Pontos:** 3 por vitória.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1977/78 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Pele FC | lista de campeões da RSSSF (guyanachamp.html; campeão e vice) |
| 1990 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Santos (Guiana) | lista de campeões da RSSSF (guyanachamp.html; campeão e vice) |
| 1991/92 | 2 | 1 (1) | 0 | 0 | 0 / 0 | Santos (Guiana) | lista de campeões da RSSSF (guyanachamp.html; campeão e vice) |
| 1992 | 10 | 9 (9) | 18 | 0 | 0 / 0 | Topp XX | calculada (fase alcançada, pontos, saldo, gols pró) |
| 1994/95 | 10 | 16 (16) | 46 | 0 | 0 / 0 | Western Tigers (Guiana) | lista de campeões da RSSSF (guyanachamp.html; campeão e vice) |
| 1995/96 | 9 | 19 (19) | 47 | 0 | 0 / 0 | Milerock | lista de campeões da RSSSF (guyanachamp.html; campeão e vice) |
| 1996 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Omai Gold Seekers | lista de campeões da RSSSF (guyanachamp.html; campeão e vice) |
| 1997 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Topp XX | lista de campeões da RSSSF (guyanachamp.html; campeão e vice) |
| 1998 | 12 | 20 (20) | 58 | 0 | 0 / 0 | Santos (Guiana) | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2000/01 | 12 | 105 (105) | 317 | 0 | 0 / 0 | Fruta Conquerors | RSSSF (guyana01) |
| 2009/10 | 10 | 49 (49) | 137 | 90 | 1 / 0 | Alpha United | RSSSF (guyana2010 + jogos da fase final) |
| 2010 | 10 | 88 (88) | 261 | 54 | 1 / 0 | Alpha United | RSSSF (guyana2010) |
| 2012 | 10 | 10 (10) | 29 | 0 | 0 / 0 | Alpha United | RSSSF (guyana2011) |
| 2012/13 | 10 | 90 (87) | 267 | 0 | 1 / 0 | Alpha United | RSSSF (guyana2012) |
| 2013/14 | 16 | 121 (120) | 405 | 33 | 1 / 0 | Alpha United | RSSSF (guyana2013) |
| 2015/16 | 8 | 121 (121) | 362 | 65 | 2 / 0 | Slingerz FC | RSSSF (guyana2015 + jogos da fase final) |
| 2016/17 | 6 | 30 (30) | 110 | 23 | 1 / 0 | Guyana Defence Force | RSSSF (guyana2017) |
| 2017/18 | 10 | 90 (90) | 268 | 66 | 1 / 0 | Fruta Conquerors | RSSSF (guyana2018) |
| 2019 | 10 | 45 (45) | 150 | 76 | 1 / 0 | Fruta Conquerors | RSSSF (guyana2019) |
| 2023 | 10 | 45 (45) | 185 | 65 | 1 / 0 | Guyana Defence Force | RSSSF (guyana2023) |
| 2024 | 10 | 90 (90) | 382 | 0 | 1 / 0 | Guyana Defence Force | RSSSF (guyana2024) |
| 2025 | 10 | 90 (90) | 506 | 0 | 1 / 0 | Slingerz FC | RSSSF (guyana2025) |

## Conferência e correções, edição a edição

### 1977/78

- só o campeão (lista da RSSSF, guyanachamp.html): a RSSSF não tem os jogos deste campeonato (a página de 1978 só tem a liga de Georgetown)

### 1990

- só o campeão (lista da RSSSF, guyanachamp.html): a RSSSF não tem os jogos deste campeonato (a página de 1990 só tem as ligas regionais)

### 1991/92

- Champions of Champions 1991/92 ("national championship"): a página só tem um resultado (Pele lt Santos) e as semifinais sem placar; campeão Santos pela página e pela lista
- Pele lt Santos: vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- vitória do visitante sem placar conhecido — Pele FC Santos (Guiana) (s/d)

### 1992

- Champion of Champions 1992, mata-mata entre dez campeões regionais (o Round 1 é a 1ª fase de mata-mata, jogo único; GUY1-006)
- quartas Topp XX x Pouderoyen "drw" ("aet, Topp XX on pen"): empate sem placar, fica de fora (os empates sem placar não entram)
- Topp XX bt Beacons, Thomas United bt Uitvlugt e a final Topp XX bt Thomas United: vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- vitória do mandante sem placar conhecido — Topp XX Beacons (Bartica) (1992-11-20)
- empate sem placar conhecido — Topp XX Seawall United (1992-11-27): aet, Topp XX on pen
- vitória do mandante sem placar conhecido — Thomas United Uitvlugt (1992-11-27)
- vitória do mandante sem placar conhecido — Topp XX Thomas United (1992-12-06)

### 1994/95

- Carib National League ("considered the national club championship", nota da lista): da 1ª fase em dois grupos, só parte dos resultados; semifinais e final completas
- 1ª fase em dois grupos: a página dá só o topo das tabelas ("Group A" e "Group B"), sem o grupo de todos os clubes; os jogos ficam sem grupo (GUY1-006)
- vitória do mandante sem placar conhecido — Thomas United Uitvlugt (1994-10-09)
- empate sem placar conhecido — Pele FC Topp XX (1994-10-09)

### 1995/96

- Carib National League: só parte dos resultados da 1ª fase; final Milerock bt Pele FC
- "bt" e "lt": vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- 1ª fase em dois grupos: a página dá só o topo das tabelas ("Group A" e "Group B"), sem o grupo de todos os clubes; os jogos ficam sem grupo (GUY1-006)
- vitória do mandante sem placar conhecido — Beacon FC Botafogo (Guiana) (1995-10-14)
- W.O./pontos para o visitante — Uitvlugt Pele FC (1996-01-21): abandoned at 0-2 in 84' due to Uitvlugt players refusing to play with a new ball; awarded to Pele
- W.O./pontos para o visitante — Cougars Uitvlugt (1996-02-19): abandoned at 1-2 in 89'; Cougars players walked off; awarded to Uitvlugt
- vitória do visitante sem placar conhecido — Cougars Milerock (1996-02-29)
- vitória do mandante sem placar conhecido — Milerock Pele FC (s/d)

### 1996

- só o campeão (lista da RSSSF, guyanachamp.html): a RSSSF não tem os jogos deste campeonato (a Carib Brewery League 1996 da página guyana97 é das seleções regionais)

### 1997

- só o campeão (lista da RSSSF, guyanachamp.html): a RSSSF não tem os jogos deste campeonato (a Carib Brewery League 1997 da página guyana98 é das seleções regionais)

### 1998

- NBIC Football Tournament 1998/99 (mata-mata nacional, final em 24/01/1999): a lista o dá como o título de 1998
- a página: "it reportedly was Santos' third consecutive title: they also won 1990 and 1991"
- mata-mata do começo ao fim ("two-legged knock-out system"): o Round 1 é a 1ª fase de mata-mata, de ida e volta (GUY1-006)
- "YSM Beacons": fica com o Beacons de Bartica (D-100 A; a página da Kashif & Shanghai do mesmo ano diz "YSM Beacon (Bartica)"), mas "YSM Beacon" era o nome do Beacon FC de Georgetown até 1992 (GUY1-002)
- decidido fora de campo — Uitvlugt Wolves United (1998-10-25): Wolves United withdrew

### 2000/01

- National Football League ("Federation Cup"), 1ª edição: o torneio classificatório (Qualifying Tournament) fica de fora; a página tem 101 dos 132 jogos do turno final, e a classificação é a tabela publicada
- Paradise FC com "22 (?)" na tabela da RSSSF: a página põe dúvida nos 22 pontos (a conta V/E/D dá 23) e não fala de punição; o ajuste de -1 é só a diferença (GUY1-009)
- Real Victoria Kings e Camptown com "[15 2 5 47?]" na tabela: a página dá outra campanha possível (15 V, 2 E, 5 D, 47 pontos) para os dois; fica a da tabela (GUY1-009)
- Milerock n/p Santos (05/12/2000) "[Santos dns]": o Santos não compareceu, W.O. para o Milerock (GUY1-004)
- artilheiro: Matthew Pollard (Netrockers), 16 gols, na RSSSF ("Top Scorers") e na Wikipédia en (GFF National Super League, "Best scorers"): duas fontes (D-75; GUY1-007)
- corrigido — Topp XX x Beacon FC (2000-10-26): Topp XX x Beacon FC: dado ao Beacon e, na apelação, derrota para os dois (sem gols)
- abandonado/suspenso, sem valer — Milerock Santos (Guiana) (2000-09-25): abandoned due to rain
- empate sem placar conhecido — Santos (Guiana) Beacon FC (2000-10-05)
- vitória do mandante sem placar conhecido — Georgetown FC Camptown (2000-10-05)
- vitória do mandante sem placar conhecido — Camptown Paradise (2000-10-18)
- abandonado/suspenso, sem valer — Netrockers Western Tigers (Guiana) (2000-10-21): abd at 4-0 in 88'; W.T. walked off
- decidido fora de campo — Topp XX Beacon FC (2000-10-26): abd at 2-1 in 70'; Beacon walked off; awarded to Beacon due to ineligible player Topp XX; on appeal awarded loss to both teams
- vitória do visitante sem placar conhecido — Fruta Conquerors Netrockers (2000-10-31)
- W.O./pontos para o mandante — Milerock Santos (Guiana) (2000-12-05): Santos dns; jogo repetido (o primeiro foi suspenso)

### 2009/10

- GFF Super League 2009: os playoffs classificatórios regionais ficam de fora; fase de liga, semifinais, 3º lugar e final
- o torneio é a "Guyana Football Federation Super League 2009" (agosto a 29/11/2009); o rótulo 2009/10 é o da lista de campeões (GUY1-011)
- Seawall United: "[*] Seawall FC were formerly called Pouderoyen FC" (nota da tabela): o mesmo clube do Pouderoyen de 1992 a 1998 (D-99 A; GUY1-001)

### 2010

- sem marca de rebaixado: a Wikipédia en (2010 GFF National Super League) dá Topp XX e Liquid Gold como rebaixados, mas a tabela da RSSSF não marca; uma fonte contra a outra, fica sem marca até uma 3ª fonte (GUY1-008)
- decidido fora de campo — Alpha United Liquid Gold (2010-04-23): awarded 2-0, Liquid Gold dns
- decidido fora de campo — Buxton United Liquid Gold (2010-11-07): awarded 2-0, Liquid Gold dns

### 2012

- National Football League 2012: o playoff classificatório fica de fora; a página só tem as duas primeiras rodadas e a tabela final (o "Top 8" está sem resultados): a classificação é a tabela publicada

### 2012/13

- decidido fora de campo — Pele FC Amelia's Ward United (2013-03-01): awarded 2-0, Amelia's Ward dns
- decidido fora de campo — Buxton United Den Amstel (2013-06-09): awarded 0-2
- não jogado — Western Tigers (Guiana) Rosignol United (2013-05-26)
- não jogado — Den Amstel Alpha United (2013-07-12)
- decidido fora de campo — Milerock Buxton United (2013-06-02): awarded 2-0
- não jogado — Western Tigers (Guiana) Alpha United (2013-06-23)

### 2013/14

- Premier League 2013/14: empate decidido nos pênaltis, e o vencedor ganha um ponto a mais; a tabela dá os empates como "vencidos/perdidos nos pênaltis" ("1/2"), que viram a soma, e o ponto extra entra no ajuste
- não jogado — Riddim Squad BV/Triumph United (2013-11-24): Riddim refused to play
- decidido fora de campo — Young Achievers Rosignol United (2014-03-30): awarded 0-2, Young Achievers forfeited

### 2015/16

- Elite League 2015/16: League Genesis e League Finale (fases da edição, cada uma com fase de liga, semifinais, 3º lugar e final) e o Championship Playoff entre os dois campeões (Slingerz FC 1-0 Alpha United) decide o título; a tabela acumulada (sem os playoffs) fica fora da conferência
- o Finale é fase de liga (14 rodadas, turno e returno entre os 8), como o Genesis (GUY1-005)
- tabela guyana2015:381 fora da conferência: tabela acumulada das fases regulares do Genesis e do Finale (sem os playoffs)
- decidido fora de campo — Guyana Defence Force Slingerz FC (2015-10-13): awarded 3-0, Slingerz did not take the field
- decidido fora de campo — Pele FC Alpha United (2016-05-18): awarded 0-3; abandoned at 0-2 in 27', Pele walked off

### 2016/17

- Elite League 2016/17: só a fase de liga (o campeão é o 1º da tabela); o "League Leaders Tournament" e o "Big Four" ("not for the championship") ficam de fora
- sem marca de rebaixado: a Wikipédia en (2016-17 GFF Elite League) dá o Topp XX como rebaixado, mas a RSSSF não marca e diz, na página de 2017/18, "Topp XX and Monedderlust FC were replaced by ..."; fica sem marca até uma 3ª fonte (GUY1-008)

### 2017/18

- decidido fora de campo — Ann's Grove United Milerock (2018-03-31): awarded 0-3, Ann's Grove forfeited

### 2019

- artilheiro: Delon Lanferman (Den Amstel), 9 gols, na RSSSF ("Topscorers") e na Wikipédia en (GFF Elite League): duas fontes (D-75; GUY1-007)
- GDF 2-1 Victoria Kings (05/04/2019): abandonado no intervalo ("Victoria Kings withdrew after discovering their dressing room had been ransacked and money stolen"); o 2-1 vale na tabela (GUY1-004)
- decidido fora de campo — Western Tigers (Guiana) Milerock (2019-03-15): awarded 3-0, originally 1-0
- decidido fora de campo — Victoria Kings Buxton United (2019-03-17): awarded 0-3, originally 1-1
- decidido fora de campo — Victoria Kings Ann's Grove United (2019-05-19): awarded 3-0, Ann's Grove forfeited

### 2023

- decidido fora de campo — Guyana Defence Force Fruta Conquerors (2023-07-08): awarded 3-0, Conquerors dns

### 2024

- sem ocorrências

### 2025

- decidido fora de campo — Western Tigers (Guiana) Mainstay Goldstar (2025-08-24): awarded 3-0, Goldstar dns

