# Campeonato Marfinense (1ª divisão) — coleta de dados

Gerado por `python coleta/civ-1/importar.py`. Pacote em `data/coleta/civ-1/pacote/`.

**Edições:** 67, de 1960 a 2025/26, como a lista de campeões da RSSSF (`ivochamp.html`, "since independence"): ano civil até 2012 (com três páginas de duas metades: 1963/64, 1986/87 e 1987/88) e duas metades de 2012/13 em diante. Pesquisa de 09/12/2026, aprovada pelo Guilherme em 15/12.

**Fora do pacote:** a era colonial (1956 e 1958, "before independence"), 2026/27 (em andamento), a copa, a supercopa e as divisões de baixo.

**Fontes:** RSSSF (lista de campeões, com o vice só em 1976; páginas por ano: a final de 1963/64 e de 1984, a tabela de alguns anos, os jogos de 1997 em diante); Wikipédia em inglês (lista de campeões e tabela das temporadas que têm artigo). O ogol e a ESPN não têm a liga.

**Clubes:** o nome mais usado no país, com a sigla ("ASEC Mimosas", "Africa Sports", "Stade d'Abidjan", "SOA"); o nome da cidade sozinho é o clube dela na 1ª divisão do ano. Regras em `coleta/civ-1/clubes_civ.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1960 | 1 | 0 (0) | 0 | 0 | 0 / 0 | USC Bassam | sem jogos (só o campeão) |
| 1961 | 1 | 0 (0) | 0 | 0 | 0 / 0 | USC Bassam | sem jogos (só o campeão) |
| 1962 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Stade d'Abidjan | sem jogos (só o campeão) |
| 1963 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASEC Mimosas | sem jogos (só o campeão) |
| 1963/64 | 2 | 1 (1) | 2 | 0 | 0 / 0 | Stade d'Abidjan | jogos incompletos (só a final) |
| 1965 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Stade d'Abidjan | sem jogos (só o campeão) |
| 1966 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Stade d'Abidjan | sem jogos (só o campeão) |
| 1967 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Africa Sports | sem jogos (só o campeão) |
| 1968 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Africa Sports | sem jogos (só o campeão) |
| 1969 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Stade d'Abidjan | sem jogos (só o campeão) |
| 1970 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASEC Mimosas | sem jogos (só o campeão) |
| 1971 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Africa Sports | sem jogos (só o campeão) |
| 1972 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASEC Mimosas | sem jogos (só o campeão) |
| 1973 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASEC Mimosas | sem jogos (só o campeão) |
| 1974 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASEC Mimosas | sem jogos (só o campeão) |
| 1975 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASEC Mimosas | sem jogos (só o campeão) |
| 1976 | 2 | 0 (0) | 0 | 0 | 0 / 0 | SC Gagnoa | sem jogos (só o campeão e o vice) |
| 1977 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Africa Sports | sem jogos (só o campeão) |
| 1978 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Africa Sports | sem jogos (só o campeão) |
| 1979 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Stella Club d'Adjamé | sem jogos (só o campeão) |
| 1980 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASEC Mimosas | sem jogos (só o campeão) |
| 1981 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Stella Club d'Adjamé | sem jogos (só a tabela final) |
| 1982 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Africa Sports | sem jogos (só o campeão) |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Africa Sports | sem jogos (só o campeão) |
| 1984 | 2 | 1 (1) | 2 | 0 | 0 / 0 | Stella Club d'Adjamé | jogos incompletos (só a final) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Africa Sports | sem jogos (só o campeão) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Africa Sports | sem jogos (só o campeão) |
| 1986/87 | 16 | 8 (8) | 12 | 0 | 0 / 0 | Africa Sports | jogos incompletos (só a rodada 30) |
| 1987/88 | 1 | 14 (14) | 27 | 0 | 0 / 0 | Africa Sports | jogos incompletos (só as rodadas 2 e 16) |
| 1989 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Africa Sports | sem jogos (só o campeão) |
| 1990 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASEC Mimosas | sem jogos (só o campeão) |
| 1991 | 16 | 0 (0) | 0 | 0 | 0 / 0 | ASEC Mimosas | sem jogos (só a tabela final) |
| 1992 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASEC Mimosas | sem jogos (só o campeão) |
| 1993 | 1 | 0 (0) | 0 | 0 | 0 / 0 | ASEC Mimosas | sem jogos (só o campeão) |
| 1994 | 6 | 0 (0) | 0 | 0 | 0 / 0 | ASEC Mimosas | sem jogos (só a tabela final) |
| 1995 | 6 | 0 (0) | 0 | 0 | 0 / 0 | ASEC Mimosas | sem jogos (só a tabela final) |
| 1996 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Africa Sports | sem jogos (só o campeão) |
| 1997 | 16 | 142 (142) | 250 | 0 | 1 / 0 | ASEC Mimosas | 2 grupos + fase final |
| 1998 | 16 | 142 (142) | 301 | 0 | 3 / 0 | ASEC Mimosas | 2 grupos + fase final |
| 1999 | 20 | 201 (201) | 411 | 54 | 0 / 1 | Africa Sports | 2 grupos + fase final |
| 2000 | 16 | 143 (143) | 346 | 0 | 2 / 1 | ASEC Mimosas | 2 grupos + desempate + fase final |
| 2001 | 12 | 132 (132) | 359 | 0 | 1 / 0 | ASEC Mimosas | pontos corridos |
| 2002 | 16 | 142 (142) | 323 | 0 | 3 / 0 | ASEC Mimosas | 2 grupos + fase final |
| 2003 | 16 | 142 (142) | 371 | 0 | 2 / 1 | ASEC Mimosas | 2 grupos + fase final |
| 2004 | 14 | 182 (182) | 384 | 0 | 1 / 0 | ASEC Mimosas | pontos corridos |
| 2005 | 14 | 183 (183) | 390 | 0 | 0 / 1 | ASEC Mimosas | pontos corridos |
| 2006 | 14 | 183 (183) | 325 | 0 | 0 / 1 | ASEC Mimosas | pontos corridos |
| 2007 | 14 | 183 (183) | 368 | 0 | 1 / 0 | Africa Sports | pontos corridos |
| 2008 | 14 | 185 (185) | 395 | 155 | 1 / 0 | Africa Sports | pontos corridos |
| 2009 | 14 | 182 (182) | 349 | 9 | 1 / 0 | ASEC Mimosas | pontos corridos |
| 2010 | 14 | 182 (182) | 374 | 0 | 1 / 0 | ASEC Mimosas | pontos corridos |
| 2011 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Africa Sports | sem jogos (só a tabela final) |
| 2012 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Séwé Sport | sem jogos (só a tabela final) |
| 2012/13 | 14 | 182 (182) | 381 | 0 | 1 / 0 | Séwé Sport | pontos corridos |
| 2013/14 | 14 | 182 (182) | 353 | 0 | 1 / 0 | Séwé Sport | pontos corridos |
| 2014/15 | 14 | 183 (183) | 308 | 0 | 1 / 0 | AS Tanda | pontos corridos |
| 2015/16 | 14 | 182 (182) | 358 | 0 | 1 / 0 | AS Tanda | pontos corridos |
| 2016/17 | 14 | 182 (182) | 328 | 0 | 1 / 0 | ASEC Mimosas | pontos corridos |
| 2017/18 | 14 | 183 (183) | 362 | 0 | 1 / 0 | ASEC Mimosas | pontos corridos |
| 2018/19 | 14 | 182 (182) | 393 | 0 | 1 / 0 | SOA | pontos corridos |
| 2019/20 | 14 | 140 (140) | 311 | 0 | 1 / 0 | Racing Club d'Abidjan | pontos corridos |
| 2020/21 | 14 | 97 (97) | 184 | 0 | 3 / 0 | ASEC Mimosas | pontos corridos + fase final |
| 2021/22 | 14 | 183 (183) | 391 | 0 | 1 / 0 | ASEC Mimosas | pontos corridos |
| 2022/23 | 16 | 242 (242) | 505 | 0 | 1 / 0 | ASEC Mimosas | pontos corridos |
| 2023/24 | 16 | 241 (241) | 516 | 0 | 1 / 0 | FC San-Pédro | pontos corridos |
| 2024/25 | 16 | 240 (240) | 513 | 0 | 1 / 0 | Stade d'Abidjan | pontos corridos |
| 2025/26 | 16 | 240 (240) | 480 | 0 | 1 / 0 | ASEC Mimosas | pontos corridos |

## Conferência e correções, edição a edição

### 1960

- a RSSSF só traz o campeão

### 1961

- a RSSSF só traz o campeão

### 1962

- a RSSSF só traz o campeão

### 1963

- a RSSSF só traz o campeão

### 1963/64

- jogos incompletos (só a final)

### 1965

- a RSSSF só traz o campeão

### 1966

- a RSSSF só traz o campeão

### 1967

- a RSSSF só traz o campeão

### 1968

- a RSSSF só traz o campeão

### 1969

- a RSSSF só traz o campeão

### 1970

- a RSSSF só traz o campeão

### 1971

- a RSSSF só traz o campeão

### 1972

- a RSSSF só traz o campeão

### 1973

- a RSSSF só traz o campeão

### 1974

- a RSSSF só traz o campeão

### 1975

- a RSSSF só traz o campeão

### 1976

- a RSSSF só traz o campeão

### 1977

- a RSSSF só traz o campeão

### 1978

- a RSSSF só traz o campeão

### 1979

- a RSSSF só traz o campeão

### 1980

- a RSSSF só traz o campeão

### 1981

- a RSSSF só traz a tabela final

### 1982

- a RSSSF só traz o campeão

### 1983

- a RSSSF só traz o campeão

### 1984

- jogos incompletos (só a final)

### 1985

- a RSSSF só traz o campeão

### 1986

- a RSSSF só traz o campeão

### 1986/87

- jogos incompletos (só a rodada 30)

### 1987/88

- jogos incompletos (só as rodadas 2 e 16)

### 1989

- a RSSSF só traz o campeão

### 1990

- a RSSSF só traz o campeão

### 1991

- a RSSSF só traz a tabela final

### 1992

- a RSSSF só traz o campeão

### 1993

- a RSSSF só traz o campeão

### 1994

- a RSSSF só traz a tabela da fase final (a "Super Division")

### 1995

- a RSSSF só traz a tabela da fase final (a "Super Division")

### 1996

- a RSSSF só traz o campeão

### 1997

- as tabelas dos dois grupos da 1ª fase só têm pontos e saldo: os clubes que não foram à "Super Division" ficam na ordem calculada com os jogos, e os rebaixados (Daloa, Oumé, Bassam e Lazer) vêm da página
- linha lida como jogo e descartada (clube não reconhecido): ivo97:25 «7. Daloa x Relegated»
- linha lida como jogo e descartada (clube não reconhecido): ivo97:26 «8. Oume x Relegated»
- linha lida como jogo e descartada (clube não reconhecido): ivo97:38 «7. Bassam x Relegated»
- linha lida como jogo e descartada (clube não reconhecido): ivo97:239 «7. Daloa x Relegated»
- linha lida como jogo e descartada (clube não reconhecido): ivo97:240 «8. Oume x Relegated»
- linha lida como jogo e descartada (clube não reconhecido): ivo97:252 «7. Bassam x Relegated»
- W.O./pontos para o mandante — Stade d'Abidjan AS Indenié (1997-02-02): +3 GD
- W.O./pontos para o mandante — AS Indenié Stella Club d'Adjamé (1997-02-09): +2 GD
- W.O./pontos para o mandante — Sabé Sports AS Indenié (1997-03-02): +1 GD
- W.O./pontos para o mandante — Réveil Club de Daloa AS Oumé (1997-03-15): +1 GD
- W.O./pontos para o mandante — ASC Bouaké Séwé Sport (1997-03-15): +1 GD
- W.O./pontos para o visitante — Stella Club d'Adjamé Stade d'Abidjan (1997-03-15): +1 GD
- W.O./pontos para o mandante — AS Indenié USC Bassam (1997-03-15): +1 GD
- W.O./pontos para o mandante — Issia Wazi Réveil Club de Daloa (1997-04-05): +1 GD
- W.O./pontos para o visitante — Stade d'Abidjan Sabé Sports (1997-04-05): played later; +1 GD
- W.O./pontos para o mandante — USC Bassam FC Man (1997-04-05): played Apr 10; +2 GD
- W.O./pontos para o visitante — Africa Sports Stade d'Abidjan (1997-04-12): +1 GD?
- W.O./pontos para o mandante — Issia Wazi AS Oumé (1997-04-19): inferred +2 GD; reported 1-1
- W.O./pontos para o mandante — Stella Club d'Adjamé USC Bassam (1997-04-19): played later; +1 GD?
- W.O./pontos para o mandante — ASEC Mimosas ASC Bouaké (1997-04-26): +2 GD
- decidido fora de campo — Stella Club d'Adjamé Lazer (1997-04-26): awarded 2-0
- decidido fora de campo — Lazer Stade d'Abidjan (1997-05-10): awarded 0-2
- decidido fora de campo — Lazer Africa Sports (1997-05-17): awarded 0-2
- W.O./pontos para o mandante — Stade d'Abidjan USC Bassam (1997-05-17): played May 21; +1 GD?
- W.O./pontos para o visitante — Séwé Sport ASC Bouaké (1997-05-24): +1 GD
- W.O./pontos para o mandante — AS Oumé Réveil Club de Daloa (1997-05-24): +1 GD
- decidido fora de campo — FC Man Lazer (1997-05-24): awarded 2-0
- W.O./pontos para o visitante — SC Gagnoa Séwé Sport (1997-05-31): +2 GD?
- W.O./pontos para o mandante — Sabé Sports Stade d'Abidjan (1997-05-31): +1 GD
- W.O./pontos para o mandante — Africa Sports Stella Club d'Adjamé (1997-05-31): +1 GD
- W.O./pontos para o mandante — FC Man USC Bassam (1997-05-31): +1 GD
- decidido fora de campo — Lazer AS Indenié (1997-05-31): awarded 0-2
- decidido fora de campo — USC Bassam Lazer (1997-06-07): awarded 2-0
- W.O./pontos para o visitante — AS Oumé Issia Wazi (1997-06-29): unknown GD
- decidido fora de campo — Sabé Sports Lazer (1997-06-29): awarded 2-0

### 1998

- W.O. com dois placares (regra da federação marfinense): o vencedor fica com o placar dado a ele ("awarded 2-0 to the winners") e a tabela conta 0-5 contra o perdedor ("and 0-5 against the losers"). O jogo fica com o placar do vencedor e a observação diz os 0-5; a conferência conta os 5 gols sofridos do perdedor
- decidido fora de campo — AS Indenié Stade d'Abidjan (1998-01-10): awarded 1-0 to Stade and 0-5 against ASI for ineligible player; originally 2-1

### 1999

- as listas dos dois grupos da 1ª fase só têm a ordem e os pontos: os clubes que não foram à "Super Division" ficam na ordem calculada com os jogos, e os seis rebaixados vêm da página ("[relegated]")
- na "Super Division" os autores dos gols vêm sem colchetes, numa coluna à direita do placar
- USC Bassam e CO Korhogo não fecham com a tabela da "Super Division": com o Korhogo 4-1 Bassam da última rodada invertido (1-4) as duas linhas fechariam, mas só a tabela indica isso (não há outra fonte); o placar fica o da página
- tabela publicada x jogos — ivo99:361: USC Bassam tabela [10, 3, 1, 6, 8, 21] jogos [10, 2, 1, 7, 5, 24] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — ivo99:361: CO Korhogo tabela [10, 2, 1, 7, 8, 26] jogos [10, 3, 1, 6, 11, 23] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- provável jogo da diferença: CO Korhogo 4-1 USC Bassam (1999-11-30, ivo99:440); com 1-4 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- W.O./pontos para o mandante — FC Man SC Gagnoa (1999-02-10): inferred (by 1 goal)]  [bt
- W.O./pontos para o mandante — AS Oumé Satellite FC (1999-02-10): inferred (by 2 goals)]  [bt
- W.O./pontos para o mandante — ASC Bouaké CO Korhogo (1999-02-10): inferred (by 1 goal)]  [bt
- W.O./pontos para o visitante — Alliance Bouaké SC Gagnoa (1999-02-13): inferred (by 1 goal)]  [lt
- W.O./pontos para o visitante — AS Indenié Stade d'Abidjan (1999-02-13): inferred (by 3 goals)]  [lt
- W.O./pontos para o mandante — Sabé Sports Satellite FC (1999-02-13): inferred (by 1 goal)]  [bt
- W.O./pontos para o mandante — CO Korhogo SOA (1999-02-13): inferred (by 2 goals)]  [bt
- W.O./pontos para o visitante — FC Man AS Indenié (1999-04-24): inferred (by 1 goal)]  [lt
- W.O./pontos para o mandante — SC Gagnoa Réveil Club de Daloa (1999-04-24): inferred (by 1 goal)]  [bt
- W.O./pontos para o mandante — CO Korhogo AS Oumé (1999-04-24): inferred (by 2 goals)]  [bt
- W.O./pontos para o mandante — Sabé Sports Issia Wazi (1999-04-24): inferred (by 1 goal)]  [bt
- W.O./pontos para o mandante — SOA Satellite FC (1999-05-25): inferred (by 1 goal)]  [bt
- W.O./pontos para o mandante — AS Indenié Réveil Club de Daloa (1999-05-29): inferred (by 2 goals)]  [bt
- W.O./pontos para o mandante — RFC Daoukro Réveil Club de Daloa (1999-06-26): inferred (by 1 goal)]  [bt
- W.O./pontos para o mandante — Stade d'Abidjan AS Indenié (1999-06-26): inferred (by 1 goal)]  [bt
- W.O./pontos para o mandante — ASC Bouaké Rio Sports d'Anyama (1999-06-26): inferred (by 5 goals?)]  [bt
- W.O./pontos para o mandante — Stella Club d'Adjamé AS Oumé (1999-06-26): inferred (by 1 goal)]  [bt
- W.O./pontos para o visitante — SOA CO Korhogo (1999-06-26): inferred (by 2 goals)]  [lt
- W.O./pontos para o mandante — Alliance Bouaké Réveil Club de Daloa (1999-07-04): bt
- W.O./pontos para o visitante — AS Indenié RFC Daoukro (1999-07-04): inferred (by 1 goal)]  [lt
- W.O./pontos para o mandante — USC Bassam FC Man (1999-07-04): bt
- W.O./pontos para o mandante — Satellite FC CO Korhogo (1999-07-04): inferred (by 3 goals)]  [bt
- W.O./pontos para o mandante — Stella Club d'Adjamé ASC Bouaké (1999-07-04): inferred (by 5 goals?)]  [bt
- decidido fora de campo — SC Gagnoa Séwé Sport (1999-07-31): awarded*
- W.O./pontos para o mandante — Réveil Club de Daloa USC Bassam (1999-08-14): inferred (by 1 goal)]  [bt
- W.O./pontos para o mandante — Séwé Sport AS Indenié (1999-08-14): inferred]  [bt
- W.O./pontos para o visitante — Rio Sports d'Anyama CO Korhogo (1999-08-14): inferred (by 1 goal)]  [lt
- W.O./pontos para o mandante — SOA AS Oumé (1999-08-14): inferred]  [bt
- W.O./pontos para o mandante — Stella Club d'Adjamé Issia Wazi (1999-08-14): inferred]  [bt

### 2000

- o Alliance Bouaké não fecha com a tabela do grupo A: a própria página avisa que "other tables suggest 1st round match SOA vs Alliance finished 0-4 instead of 4-4" (o jogo traz "[0-4?]"), mas nem com 0-4 a linha fecha; o placar fica o da página (4-4)
- tabela publicada x jogos — ivo00:16: Alliance Bouaké tabela [14, 5, 4, 5, 15, 23] jogos [14, 4, 6, 4, 15, 23] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- decidido fora de campo — ASEC Mimosas Stade d'Abidjan (2000-10-18): awarded 5-0 due to forfait

### 2001

- W.O./pontos para o visitante — FC Man Alliance Bouaké (2001-09-23): by 1 goal?]  [lt

### 2002

- corrigido — Jeunesse Club d'Abidjan x Réveil Club de Daloa (2002-05-26): "awarded to Daloa; originally 3-1" sem placar: vitória do Daloa sem gols, como a tabela conta ("[*14] w/o goals awarded match round 14")
- W.O./pontos para o mandante — Rio Sports d'Anyama RFC Daoukro (2002-04-07): by 2 goals]  [bt
- W.O./pontos para o visitante — Jeunesse Club d'Abidjan Réveil Club de Daloa (2002-05-26): awarded to Daloa; originally 3-1 but JCA had a suspended keeper coach on the trainer bank!

### 2003

- ASEC Mimosas e SOA não fecham com a tabela por um gol: com o ASEC 8-1 SOA ou o SOA 1-3 ASEC sem o gol do SOA (8-0 ou 0-3) as duas linhas fechariam; só a tabela indica isso e não diz qual dos dois jogos, então o placar fica o da página
- tabela publicada x jogos — ivo03:47: ASEC Mimosas tabela [14, 11, 2, 1, 46, 5] jogos [14, 11, 2, 1, 46, 6] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — ivo03:47: SOA tabela [14, 1, 4, 9, 10, 37] jogos [14, 1, 4, 9, 11, 37] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- provável jogo da diferença: ASEC Mimosas 8-1 SOA (2003-03-30, ivo03:179); com 8-0 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: SOA 1-3 ASEC Mimosas (2003-05-24, ivo03:289); com 0-3 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- decidido fora de campo — Rio Sports d'Anyama 0-1 Stade d'Abidjan (2003-03-30): match awarded 0-5 loss to Rio; result for Stade stood

### 2004

- W.O. com dois placares (regra da federação marfinense): o vencedor fica com o placar dado a ele ("awarded 2-0 to the winners") e a tabela conta 0-5 contra o perdedor ("and 0-5 against the losers"). O jogo fica com o placar do vencedor e a observação diz os 0-5; a conferência conta os 5 gols sofridos do perdedor
- decidido fora de campo — Stade d'Abidjan ES Bingerville (2004-09-25): abandoned at 0-2 after Stade walked off; match awarded 0-5 against Stade but for Bingerville as a 2-0 win

### 2005

- Stade d'Abidjan e Stella Club d'Adjamé não fecham com a tabela (uma vitória e 3 gols trocados entre eles), mas nenhum dos dois jogos entre eles (1-1 e 1-0) explica a diferença sozinho; sem outra fonte, os placares ficam os da página
- tabela publicada x jogos — ivo05:18: Stade d'Abidjan tabela [26, 9, 8, 9, 25, 27] jogos [26, 10, 8, 8, 28, 24] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — ivo05:18: Stella Club d'Adjamé tabela [26, 8, 8, 10, 35, 29] jogos [26, 7, 8, 11, 32, 32] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- abandonado/suspenso, sem valer — Issia Wazi ES Bingerville (2005-03-26): 1-0 abd due to rain
- decidido fora de campo — SC Gagnoa CO Bouaflé (2005-05-22): awarded 3-0; originally 0-0; Bouaflé fielded ineligible player

### 2006

- o Africa Sports x Stella Club d'Adjamé não foi jogado: 0-3 dado ao Stella e "5 goals deducted" do Africa; a tabela tira os 5 gols marcados do Africa (19 em vez dos 24 dos jogos), o que nenhum placar mostra
- tabela publicada x jogos — ivo06:19: Africa Sports tabela [26, 8, 11, 7, 19, 22] jogos [26, 8, 11, 7, 24, 22] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- corrigido — Africa Sports x Stella Club d'Adjamé (2006-03-08): "n/p" na página, mas com "awarded 0-3; Africa forfait": o 0-3 dado vale (a tabela conta o jogo)
- decidido fora de campo — Africa Sports Stella Club d'Adjamé (2006-03-08): awarded 0-3; Africa forfait and 5 goals deducted
- abandonado/suspenso, sem valer — SC Gagnoa Stella Club d'Adjamé (2006-04-29): abd at 2nd half 1-0, rained off; to replay

### 2007

- abandonado/suspenso, sem valer — ASEC Mimosas SOA (2007-11-21): abandoned at 2-0 in 81' due to poor light; to be replayed

### 2008

- W.O. com dois placares (regra da federação marfinense): o vencedor fica com o placar dado a ele ("awarded 2-0 to the winners") e a tabela conta 0-5 contra o perdedor ("and 0-5 against the losers"). O jogo fica com o placar do vencedor e a observação diz os 0-5; a conferência conta os 5 gols sofridos do perdedor
- linha lida como jogo e descartada (clube não reconhecido): ivo08:58 «2-0 to the winners and x against the losers»
- linha lida como jogo e descartada (clube não reconhecido): ivo08:457 «2-0 to the winners and x against the losers»
- decidido fora de campo — Africa Sports SC Gagnoa (2008-04-12): abandoned at 0-2 with 4 minutes of injury time  remaining due to severe crowd trouble; awarded 0-5 against Africa; result of 0-2 stood for Gagnoa
- abandonado/suspenso, sem valer — Stade d'Abidjan Issia Wazi (2008-04-25): abandoned at 0-0 in 10' due to rain
- decidido fora de campo — SC Gagnoa Sabé Sports (2008-07-19): awarded 0-2 to Sabé and 0-5 against Gagnoa; forfeit Gagnoa
- abandonado/suspenso, sem valer — ASC Ouragahio USC Bassam (2008-08-30): abandoned at 0-0 in 65' due to rain
- decidido fora de campo — Réveil Club de Daloa 3-2 Issia Wazi (2008-08-30): awarded 0-2 to Issia and 0-5 against loss to Daloa
- abandonado/suspenso, sem valer — SOA ASC Ouragahio (2008-10-19): abandoned at 0-1 due to rain

### 2009

- W.O. com dois placares (regra da federação marfinense): o vencedor fica com o placar dado a ele ("awarded 2-0 to the winners") e a tabela conta 0-5 contra o perdedor ("and 0-5 against the losers"). O jogo fica com o placar do vencedor e a observação diz os 0-5; a conferência conta os 5 gols sofridos do perdedor
- decidido fora de campo — Jeunesse Club d'Abidjan EF Yéo Martial (2009-05-07): awarded 0-5 loss against EFYM but 2-0 win (actual score) to JCAT

### 2010

- sem ocorrências

### 2011

- a RSSSF só traz as tabelas (1ª fase em dois grupos, grupo do título e grupo do rebaixamento)

### 2012

- a RSSSF só traz as tabelas (1ª fase em dois grupos, grupo do título e grupo do rebaixamento)

### 2012/13

- W.O. com dois placares (regra da federação marfinense): o vencedor fica com o placar dado a ele ("awarded 2-0 to the winners") e a tabela conta 0-5 contra o perdedor ("and 0-5 against the losers"). O jogo fica com o placar do vencedor e a observação diz os 0-5; a conferência conta os 5 gols sofridos do perdedor
- decidido fora de campo — Africa Sports Séwé Sport (2013-06-03): Africa dns; awarded 0-2 win to Séwé and 0-5 loss to Africa

### 2013/14

- sem ocorrências

### 2014/15

- abandonado/suspenso, sem valer — Séwé Sport AS Tanda (2015-05-23): abandoned at 0-1 in 55' due to heavy rain

### 2015/16

- W.O. com dois placares (regra da federação marfinense): o vencedor fica com o placar dado a ele ("awarded 2-0 to the winners") e a tabela conta 0-5 contra o perdedor ("and 0-5 against the losers"). O jogo fica com o placar do vencedor e a observação diz os 0-5; a conferência conta os 5 gols sofridos do perdedor (cinco jogos com 3-0 e 0-5). A tabela da Wikipédia conta 0-3 para o perdedor
- decidido fora de campo — Africa Sports SC Gagnoa (2015-11-28): Gagnoa forfeited; awarded 3-0 win to Africa and 0-5 loss to Gagnoa
- decidido fora de campo — AS Denguélé SOA (2015-11-28): Denguélé forfeited; awarded 3-0 win to SOA and 0-5 loss to Denguélé
- decidido fora de campo — Séwé Sport CO Korhogo (2015-11-28): Séwé forfeited; awarded 0-3 win to Korhogo and 0-5 loss to Séwé
- decidido fora de campo — Stade d'Abidjan AS Tanda (2015-11-29): Tanda forfeited; awarded 3-0 win to Stade and 0-5 loss to Tanda
- decidido fora de campo — FC Moossou AFAD Djékanou (2015-11-30): AFAD forfeited; awarded 3-0 win to Moossou and 0-5 loss to AFAD

### 2016/17

- sem ocorrências

### 2017/18

- abandonado/suspenso, sem valer — FC Moossou Africa Sports (2017-12-16): abandoned due to bad weather

### 2018/19

- decidido fora de campo — SOA Africa Sports (2019-03-09): awarded 3-0; originally 2-2, Africa Sports fielded ineligible players

### 2019/20

- sem ocorrências

### 2020/21

- decidido fora de campo — Africa Sports ES Bafing (2021-05-02): awarded 0-3; originally 0-0, Africa fielded ineligible player
- abandonado/suspenso, sem valer — Bouaké FC Racing Club d'Abidjan (2021-05-20): abandoned at 0-0 in 11' due to heavy rain

### 2021/22

- abandonado/suspenso, sem valer — Bouaké FC ES Bafing (2022-02-20): abandoned at 1-0 in 75' due to heavy rain

### 2022/23

- abandonado/suspenso, sem valer — ES Bafing CO Korhogo (2022-11-28): abandoned at 1-0 in 70' due to rain
- abandonado/suspenso, sem valer — ASEC Mimosas Bouaké FC (2022-12-18): abandoned at 0-0 in 5' due to heavy rain

### 2023/24

- abandonado/suspenso, sem valer — SOL FC Stella Club d'Adjamé (2024-03-03): abandoned at 0-0 in 29' due to heavy rain
- decidido fora de campo — Racing Club d'Abidjan Bouaké FC (2024-05-18): awarded 0-3; abandoned at 2-2 in 85'; Racing walked off;

### 2024/25

- sem ocorrências

### 2025/26

- sem ocorrências

