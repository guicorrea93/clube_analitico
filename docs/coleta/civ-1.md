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
| 1993 | 16 | 0 (0) | 0 | 0 | 0 / 0 | ASEC Mimosas | sem jogos (só os participantes e o campeão) |
| 1994 | 6 | 0 (0) | 0 | 0 | 0 / 0 | ASEC Mimosas | sem jogos (só a tabela final) |
| 1995 | 6 | 0 (0) | 0 | 0 | 0 / 0 | ASEC Mimosas | sem jogos (só a tabela final) |
| 1996 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Africa Sports | sem jogos (só o campeão) |
| 1997 | 16 | 142 (142) | 250 | 0 | 1 / 0 | ASEC Mimosas | 2 grupos + fase final |
| 1998 | 16 | 142 (142) | 301 | 0 | 3 / 0 | ASEC Mimosas | 2 grupos + fase final |
| 1999 | 20 | 201 (210) | 410 | 71 | 1 / 0 | Africa Sports | jogos incompletos (faltam 9 jogos da 1ª fase) |
| 2000 | 16 | 143 (143) | 346 | 0 | 2 / 1 | ASEC Mimosas | 2 grupos + fase final + desempate |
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
| 2011 | 14 | 105 (105) | 222 | 0 | 0 / 0 | Africa Sports | jogos incompletos (faltam 9 jogos da 1ª fase e os 6 do grupo do rebaixamento) |
| 2012 | 14 | 106 (106) | 215 | 0 | 0 / 0 | Séwé Sport | jogos incompletos (faltam 14 jogos da 1ª fase) |
| 2012/13 | 14 | 182 (182) | 381 | 0 | 1 / 0 | Séwé Sport | pontos corridos |
| 2013/14 | 14 | 182 (182) | 353 | 0 | 1 / 0 | Séwé Sport | pontos corridos |
| 2014/15 | 14 | 183 (183) | 308 | 0 | 1 / 0 | AS Tanda | pontos corridos |
| 2015/16 | 14 | 182 (182) | 358 | 0 | 1 / 0 | AS Tanda | pontos corridos |
| 2016/17 | 14 | 182 (182) | 328 | 0 | 1 / 0 | ASEC Mimosas | pontos corridos |
| 2017/18 | 14 | 183 (183) | 362 | 0 | 1 / 0 | ASEC Mimosas | pontos corridos |
| 2018/19 | 14 | 182 (182) | 393 | 0 | 1 / 0 | SOA | pontos corridos |
| 2019/20 | 14 | 140 (140) | 311 | 0 | 1 / 0 | Racing Club d'Abidjan | pontos corridos |
| 2020/21 | 14 | 97 (97) | 184 | 0 | 3 / 0 | ASEC Mimosas | 2 grupos + fase final |
| 2021/22 | 14 | 183 (183) | 391 | 0 | 1 / 0 | ASEC Mimosas | pontos corridos |
| 2022/23 | 16 | 242 (242) | 505 | 0 | 1 / 0 | ASEC Mimosas | pontos corridos |
| 2023/24 | 16 | 241 (241) | 517 | 0 | 0 / 1 | FC San-Pédro | pontos corridos |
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

- a RSSSF só traz os participantes (dois grupos de 8 e os 8 da fase final, sem a ordem) e o campeão

### 1994

- a RSSSF só traz a tabela da fase final (a "Super Division")

### 1995

- a RSSSF só traz a tabela da fase final (a "Super Division")

### 1996

- a RSSSF só traz o campeão

### 1997

- as tabelas dos dois grupos da 1ª fase só têm pontos e saldo (e os jogos têm muitos "w-l" e "tie" sem placar): os clubes que não foram à "Super Division" entram com os pontos da página, sem os números calculados com os jogos (classificação parcial, CIV1-004), na ordem dos pontos e do saldo (D-02); o Lazer, que desistiu ("withdrew"), fica no fim; os rebaixados (Daloa, Oumé, Bassam e Lazer) vêm da página
- o "Bassam" rebaixado é o JS Bassam, não o USC Bassam, que estava na 2ª divisão e subiu para 1998 (decisão D-76; Wikipédia fr 1997)
- corrigido — ASEC Mimosas x Issia Wazi (1997-03-18): "played Mar 18"
- corrigido — Africa Sports x Sabé Sports (None): "played later" / "later": jogado depois, sem data na página
- corrigido — Stade d'Abidjan x Sabé Sports (None): "played later" / "later": jogado depois, sem data na página
- corrigido — JS Bassam x FC Man (1997-04-10): "played Apr 10"
- corrigido — Stella Club d'Adjamé x JS Bassam (None): "played later" / "later": jogado depois, sem data na página
- corrigido — Stade d'Abidjan x JS Bassam (1997-05-21): "played May 21"
- corrigido — Réveil Club de Daloa x Issia Wazi (1997-06-04): "played Jun 4"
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
- W.O./pontos para o mandante — AS Indenié JS Bassam (1997-03-15): +1 GD
- W.O./pontos para o mandante — Issia Wazi Réveil Club de Daloa (1997-04-05): +1 GD
- W.O./pontos para o visitante — Stade d'Abidjan Sabé Sports (s/d): played later; +1 GD
- W.O./pontos para o mandante — JS Bassam FC Man (1997-04-10): played Apr 10; +2 GD
- W.O./pontos para o visitante — Africa Sports Stade d'Abidjan (1997-04-12): +1 GD?; data entre 12/04/1997 e 13/04/1997 (a página dá só o intervalo)
- W.O./pontos para o mandante — Issia Wazi AS Oumé (1997-04-19): inferred +2 GD; reported 1-1
- W.O./pontos para o mandante — Stella Club d'Adjamé JS Bassam (s/d): played later; +1 GD?
- W.O./pontos para o mandante — ASEC Mimosas ASC Bouaké (1997-04-26): +2 GD; data entre 26/04/1997 e 27/04/1997 (a página dá só o intervalo)
- decidido fora de campo — Stella Club d'Adjamé Lazer (1997-04-26): awarded 2-0; data entre 26/04/1997 e 27/04/1997 (a página dá só o intervalo)
- decidido fora de campo — Lazer Stade d'Abidjan (1997-05-10): awarded 0-2; data entre 10/05/1997 e 11/05/1997 (a página dá só o intervalo)
- decidido fora de campo — Lazer Africa Sports (1997-05-17): awarded 0-2; data entre 17/05/1997 e 18/05/1997 (a página dá só o intervalo)
- W.O./pontos para o mandante — Stade d'Abidjan JS Bassam (1997-05-21): played May 21; +1 GD?
- W.O./pontos para o visitante — Séwé Sport ASC Bouaké (1997-05-24): +1 GD
- W.O./pontos para o mandante — AS Oumé Réveil Club de Daloa (1997-05-24): +1 GD
- decidido fora de campo — FC Man Lazer (1997-05-24): awarded 2-0
- W.O./pontos para o visitante — SC Gagnoa Séwé Sport (1997-05-31): +2 GD?
- W.O./pontos para o mandante — Sabé Sports Stade d'Abidjan (1997-05-31): +1 GD
- W.O./pontos para o mandante — Africa Sports Stella Club d'Adjamé (1997-05-31): +1 GD
- W.O./pontos para o mandante — FC Man JS Bassam (1997-05-31): +1 GD
- decidido fora de campo — Lazer AS Indenié (1997-05-31): awarded 0-2
- decidido fora de campo — JS Bassam Lazer (1997-06-07): awarded 2-0
- W.O./pontos para o visitante — AS Oumé Issia Wazi (1997-06-29): unknown GD
- decidido fora de campo — Sabé Sports Lazer (1997-06-29): awarded 2-0

### 1998

- W.O. com dois placares (regra da federação marfinense): o vencedor fica com o placar dado a ele ("awarded 2-0 to the winners") e a tabela conta 0-5 contra o perdedor ("and 0-5 against the losers"). O jogo fica com o placar do vencedor e a observação diz os 0-5; a conferência conta os 5 gols sofridos do perdedor
- corrigido — Issia Wazi x USC Bassam (1998-04-29): mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- decidido fora de campo — AS Indenié Stade d'Abidjan (1998-01-10): awarded 1-0 to Stade and 0-5 against ASI for ineligible player; originally 2-1; data entre 10/01/1998 e 11/01/1998 (a página dá só o intervalo)

### 1999

- as listas dos dois grupos da 1ª fase só têm a ordem e os pontos (o grupo B nem os pontos: "There were too many missing results to reconstruct the final table in Pool B"): os clubes que não foram à "Super Division" entram com a posição no grupo e os pontos que a página dá, sem os números calculados com os jogos (classificação parcial, CIV1-004); sem os pontos do grupo B, a ordem é a da posição no grupo (o 4º do A, o 4º do B, o 5º do A...); os seis rebaixados vêm da página ("[relegated]")
- faltam 9 jogos da 1ª fase (a página marca as rodadas sem resultado: "[*15,18]"): 171 de 180 (CIV1-005)
- na "Super Division" os autores dos gols vêm sem colchetes, numa coluna à direita do placar
- Korhogo x Bassam da última rodada: a página dá 4-1, mas a tabela da "Super Division" só fecha com 1-4, o placar da matriz de resultados da Wikipédia fr; fica 1-4 (CIV1-007)
- corrigido — RFC Daoukro x Stade d'Abidjan (1999-08-19): "[Aug 19 *]": o 0-2 é o do replay de 19/08 (nota do asterisco)
- corrigido — CO Korhogo x Rio Sports d'Anyama (1999-05-22): a nota do asterisco (replay em 19/08) é do Daoukro x Stade
- corrigido — CO Korhogo x Stella Club d'Adjamé (1999-05-29): "[abandoned]" sem "result stood" nem placar dado: abandonado, não vale na tabela (como os outros abandonados)
- corrigido — SOA x Issia Wazi (1999-06-03): "[Jun 3 - inferred]"
- corrigido — Réveil Club de Daloa x Stade d'Abidjan (None): "played later" / "later": jogado depois, sem data na página
- corrigido — SC Gagnoa x Séwé Sport (1999-07-31): "[awarded*]": 0-0 em campo e derrota do Gagnoa por jogador irregular (nota do asterisco)
- corrigido — AS Oumé x Rio Sports d'Anyama (1999-07-31): a nota do asterisco do Gagnoa x San Pedro não é autor de gol
- corrigido — CO Korhogo x Stade d'Abidjan (1999-09-04): mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- corrigido — Sabé Sports x Africa Sports (1999-11-06): mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- corrigido — USC Bassam x ASEC Mimosas (1999-11-20): mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- corrigido — USC Bassam x Stade d'Abidjan (1999-11-17): mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- corrigido — CO Korhogo x Africa Sports (1999-11-24): mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- corrigido — USC Bassam x Sabé Sports (1999-11-24): mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- corrigido — CO Korhogo x USC Bassam (1999-11-30): a página dá 4-1, mas a tabela dela (Bassam 8-21, Korhogo 8-26) só fecha com 1-4, o placar da matriz de resultados da Wikipédia fr
- W.O./pontos para o mandante — FC Man SC Gagnoa (1999-02-10): bt; inferred (by 1 goal)
- W.O./pontos para o mandante — AS Oumé Satellite FC (1999-02-10): bt; inferred (by 2 goals)
- W.O./pontos para o mandante — ASC Bouaké CO Korhogo (1999-02-10): bt; inferred (by 1 goal)
- W.O./pontos para o visitante — Alliance Bouaké SC Gagnoa (1999-02-13): lt; inferred (by 1 goal); data entre 13/02/1999 e 14/02/1999 (a página dá só o intervalo)
- W.O./pontos para o visitante — AS Indenié Stade d'Abidjan (1999-02-13): lt; inferred (by 3 goals); data entre 13/02/1999 e 14/02/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — Sabé Sports Satellite FC (1999-02-13): bt; inferred (by 1 goal); data entre 13/02/1999 e 14/02/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — CO Korhogo SOA (1999-02-13): bt; inferred (by 2 goals); data entre 13/02/1999 e 14/02/1999 (a página dá só o intervalo)
- W.O./pontos para o visitante — FC Man AS Indenié (1999-04-24): lt; inferred (by 1 goal); data entre 24/04/1999 e 25/04/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — SC Gagnoa Réveil Club de Daloa (1999-04-24): bt; inferred (by 1 goal); data entre 24/04/1999 e 25/04/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — CO Korhogo AS Oumé (1999-04-24): bt; inferred (by 2 goals); data entre 24/04/1999 e 25/04/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — Sabé Sports Issia Wazi (1999-04-24): bt; inferred (by 1 goal); data entre 24/04/1999 e 25/04/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — SOA Satellite FC (1999-05-25): bt; inferred (by 1 goal); data entre 25/05/1999 e 26/05/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — AS Indenié Réveil Club de Daloa (1999-05-29): bt; inferred (by 2 goals); data entre 29/05/1999 e 30/05/1999 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — CO Korhogo 1-0 Stella Club d'Adjamé (1999-05-29): abandoned; data entre 29/05/1999 e 30/05/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — RFC Daoukro Réveil Club de Daloa (1999-06-26): bt; inferred (by 1 goal); data entre 26/06/1999 e 27/06/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — Stade d'Abidjan AS Indenié (1999-06-26): bt; inferred (by 1 goal); data entre 26/06/1999 e 27/06/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — ASC Bouaké Rio Sports d'Anyama (1999-06-26): bt; inferred (by 5 goals?); data entre 26/06/1999 e 27/06/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — Stella Club d'Adjamé AS Oumé (1999-06-26): bt; inferred (by 1 goal); data entre 26/06/1999 e 27/06/1999 (a página dá só o intervalo)
- W.O./pontos para o visitante — SOA CO Korhogo (1999-06-26): lt; inferred (by 2 goals); data entre 26/06/1999 e 27/06/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — Alliance Bouaké Réveil Club de Daloa (1999-07-04): bt
- W.O./pontos para o visitante — AS Indenié RFC Daoukro (1999-07-04): lt; inferred (by 1 goal)
- W.O./pontos para o mandante — USC Bassam FC Man (1999-07-04): bt
- W.O./pontos para o mandante — Satellite FC CO Korhogo (1999-07-04): bt; inferred (by 3 goals)
- W.O./pontos para o mandante — Stella Club d'Adjamé ASC Bouaké (1999-07-04): bt; inferred (by 5 goals?)
- W.O./pontos para o visitante — SC Gagnoa Séwé Sport (1999-07-31): o Gagnoa escalou um jogador irregular e perdeu os pontos (decisão de 19/08); data entre 31/07/1999 e 01/08/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — Réveil Club de Daloa USC Bassam (1999-08-14): bt; inferred (by 1 goal); data entre 14/08/1999 e 15/08/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — Séwé Sport AS Indenié (1999-08-14): bt; inferred; data entre 14/08/1999 e 15/08/1999 (a página dá só o intervalo)
- W.O./pontos para o visitante — Rio Sports d'Anyama CO Korhogo (1999-08-14): lt; inferred (by 1 goal); data entre 14/08/1999 e 15/08/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — SOA AS Oumé (1999-08-14): bt; inferred; data entre 14/08/1999 e 15/08/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — Stella Club d'Adjamé Issia Wazi (1999-08-14): bt; inferred; data entre 14/08/1999 e 15/08/1999 (a página dá só o intervalo)

### 2000

- o Alliance Bouaké não fecha com a tabela do grupo A: a própria página avisa que "other tables suggest 1st round match SOA vs Alliance finished 0-4 instead of 4-4" (o jogo traz "[0-4?]"), mas nem com 0-4 a linha fecha; o placar fica o da página (4-4)
- Africa Sports e Sabé terminaram a fase final com 16 pontos; o desempate do 2º lugar (Africa 2-2 Sabé, 3-0 nos pênaltis, 28/11) dá o 2º lugar ao Africa (CIV1-001); a classificação fica com os números da fase final
- tabela publicada x jogos — ivo00:16: Alliance Bouaké tabela [14, 5, 4, 5, 15, 23] jogos [14, 4, 6, 4, 15, 23] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- corrigido — Africa Sports x FC Man (None): mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- corrigido — Toumodi FC x USC Bassam (None): mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- corrigido — Satellite FC x Africa Sports (2000-03-25): mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- corrigido — Africa Sports x Jeunesse Club d'Abidjan (None): "played later" / "later": jogado depois, sem data na página
- corrigido — CO Korhogo x Satellite FC (2000-05-21): mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- corrigido — Stella Club d'Adjamé x SOA (2000-05-21): mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- corrigido — Satellite FC x Stade d'Abidjan (None): mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- decidido fora de campo — ASEC Mimosas Stade d'Abidjan (2000-10-18): awarded 5-0 due to forfait; data entre 18/10/2000 e 19/10/2000 (a página dá só o intervalo)

### 2001

- corrigido — Alliance Bouaké x Africa Sports (None): "Round 6 [Mar 7-9]", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): data deixada em branco
- corrigido — RFC Daoukro x Toumodi FC (None): "Round 6 [Mar 7-9]", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): data deixada em branco
- corrigido — ASEC Mimosas x CO Korhogo (None): "Round 6 [Mar 7-9]", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): data deixada em branco
- corrigido — Réveil Club de Daloa x Sabé Sports (None): "Round 6 [Mar 7-9]", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): data deixada em branco
- corrigido — FC Man x Stade d'Abidjan (None): "Round 6 [Mar 7-9]", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): data deixada em branco
- corrigido — Satellite FC x CO Bouaflé (None): "Round 6 [Mar 7-9]", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): data deixada em branco
- corrigido — ASEC Mimosas x Stade d'Abidjan (2001-08-02): mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- corrigido — Stade d'Abidjan x Africa Sports (2001-09-16): mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- W.O./pontos para o visitante — FC Man Alliance Bouaké (s/d): lt; inferred; by 1 goal?

### 2002

- corrigido — Jeunesse Club d'Abidjan x Réveil Club de Daloa (2002-05-26): "awarded to Daloa; originally 3-1" sem placar: vitória do Daloa sem gols, como a tabela conta ("[*14] w/o goals awarded match round 14")
- W.O./pontos para o mandante — Rio Sports d'Anyama RFC Daoukro (2002-04-07): bt; by 2 goals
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

- os jogos vêm do Soccerway (decisão D-78): 105 dos 120; o grupo do título tem os 30 jogos e fecha com a tabela da RSSSF; da 1ª fase faltam 9 jogos (75 de 84) e do grupo do rebaixamento os 6. Os jogos que o feed traz fecham com as tabelas dos grupos da RSSSF (as diferenças são só os jogos que faltam). A classificação segue as tabelas da RSSSF
- jogos incompletos (faltam 9 jogos da 1ª fase e os 6 do grupo do rebaixamento)
- a RSSSF só traz as tabelas (1ª fase em dois grupos, grupo do título e grupo do rebaixamento); os jogos vêm do Soccerway (decisão D-78)
- Soccerway: base dos jogos (105 jogos do feed da página de resultados, coleta/civ-1/soccerway.py; decisão D-78)

### 2012

- os jogos vêm do Soccerway (decisão D-78): 106 dos 120; o grupo do título (30) e o do rebaixamento (6) estão completos e fecham com a RSSSF, fora o ASI x SOA (Soccerway 3-0): a RSSSF diz que o jogo terminou 2-2 e foi dado ao ASI (vitória com 2-2 para ele, derrota por 0-5 para o SOA); da 1ª fase faltam 14 jogos (70 de 84). A classificação segue as tabelas da RSSSF
- grupo A da 1ª fase: a RSSSF diz que o Africa Sports e o EF Yéo Martial tiveram um jogo dado por 0-5 contra eles que tinha terminado em vitória de 1-0 do adversário; o Soccerway não diz qual (o Africa perdeu por 1-0 do Bassam e do ASI) e os jogos ficam com o placar de campo
- jogos incompletos (faltam 14 jogos da 1ª fase)
- a RSSSF só traz as tabelas (1ª fase em dois grupos, grupo do título e grupo do rebaixamento); os jogos vêm do Soccerway (decisão D-78)
- Soccerway: base dos jogos (106 jogos do feed da página de resultados, coleta/civ-1/soccerway.py; decisão D-78)
- corrigido — AS Indenié x SOA (2012-07-09): 2-2 em campo, vitória dada ao ASI (com 2-2) e derrota por 0-5 ao SOA (nota da RSSSF); o Soccerway dá 3-0
- W.O./pontos para o mandante — AS Indenié 3-0 SOA (2012-07-09)

### 2012/13

- W.O. com dois placares (regra da federação marfinense): o vencedor fica com o placar dado a ele ("awarded 2-0 to the winners") e a tabela conta 0-5 contra o perdedor ("and 0-5 against the losers"). O jogo fica com o placar do vencedor e a observação diz os 0-5; a conferência conta os 5 gols sofridos do perdedor
- corrigido — ES Bingerville x Séwé Sport (2013-01-27): a RSSSF dá 26/01/2013; o Soccerway e a Xinhua (Abidjan.net, 28/01/2013: a 12ª rodada foi "disputée vendredi et dimanche", sem jogo no sábado) dão 27/01/2013 (CIV1-013)
- corrigido — EF Yéo Martial x ASEC Mimosas (2013-01-27): a RSSSF dá 26/01/2013; o Soccerway e a Xinhua (Abidjan.net, 28/01/2013: a 12ª rodada foi "disputée vendredi et dimanche", sem jogo no sábado) dão 27/01/2013 (CIV1-013)
- corrigido — SC Gagnoa x USC Bassam (2013-01-27): a RSSSF dá 26/01/2013; o Soccerway e a Xinhua (Abidjan.net, 28/01/2013: a 12ª rodada foi "disputée vendredi et dimanche", sem jogo no sábado) dão 27/01/2013 (CIV1-013)
- corrigido — AS Denguélé x Jeunesse Club d'Abidjan (2013-01-27): a RSSSF dá 26/01/2013; o Soccerway e a Xinhua (Abidjan.net, 28/01/2013: a 12ª rodada foi "disputée vendredi et dimanche", sem jogo no sábado) dão 27/01/2013 (CIV1-013)
- corrigido — AS Indenié x AFAD Djékanou (2013-01-27): a RSSSF dá 26/01/2013; o Soccerway e a Xinhua (Abidjan.net, 28/01/2013: a 12ª rodada foi "disputée vendredi et dimanche", sem jogo no sábado) dão 27/01/2013 (CIV1-013)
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

- corrigido — FC San-Pédro x Williamsville AC (None): a RSSSF dá 11/04 e o Soccerway 12/03, as duas erradas pelas tabelas do Fraternité Matin (16/04 sem o jogo; 31/05 com ele): sem data (CIV1-013)
- abandonado/suspenso, sem valer — FC Moossou Africa Sports (2017-12-16): abandoned due to bad weather

### 2018/19

- decidido fora de campo — SOA Africa Sports (2019-03-09): awarded 3-0; originally 2-2, Africa Sports fielded ineligible players

### 2019/20

- interrompida em março de 2020 (Covid-19) depois de 20 das 26 rodadas (último jogo em 08/03/2020) e encerrada em 25/06/2020 com o título para o líder (L'Équipe, 26/06/2020; RSSSF: "Table at abandonment"); no começo foi anunciado que ninguém cairia, mas WAC e Issia Wazi foram rebaixados
- corrigido — SOL FC x AS Tanda (2020-02-07): a RSSSF dá 07/01/2020; o Soccerway e o Le Kpakpato Sportif (prévia de 06/02 e crônica de 07/02/2020, "match inaugural de la 16e journée") dão 07/02/2020 (CIV1-013)

### 2020/21

- decidido fora de campo — Africa Sports ES Bafing (2021-05-02): awarded 0-3; originally 0-0, Africa fielded ineligible player
- abandonado/suspenso, sem valer — Bouaké FC Racing Club d'Abidjan (2021-05-20): abandoned at 0-0 in 11' due to heavy rain

### 2021/22

- abandonado/suspenso, sem valer — Bouaké FC ES Bafing (2022-02-20): abandoned at 1-0 in 75' due to heavy rain

### 2022/23

- abandonado/suspenso, sem valer — ES Bafing CO Korhogo (2022-11-28): abandoned at 1-0 in 70' due to rain
- abandonado/suspenso, sem valer — ASEC Mimosas Bouaké FC (2022-12-18): abandoned at 0-0 in 5' due to heavy rain

### 2023/24

- SOL FC x AS Indenié da última rodada: a RSSSF dá 2-0, o Soccerway dá 3-0 e as tabelas da Wikipédia en e fr (SOL 32-31, ASI 27-47) fecham com o 3-0; fica 3-0 (CIV1-008). A tabela da RSSSF segue o 2-0 e não fecha nas linhas dos dois; a classificação usa os números dos jogos, e o SOL (32-31) fica em 9º, à frente do CO Korhogo (31-31), os dois com 40 pontos
- tabela publicada x jogos — ivo2024:26: SOL FC tabela [30, 10, 10, 10, 31, 31] jogos [30, 10, 10, 10, 32, 31] — a tabela da Wikipédia fecha com os jogos: erro de digitação da tabela da RSSSF (a classificação usa os números dos jogos)
- tabela publicada x jogos — ivo2024:26: AS Indenié tabela [30, 6, 8, 16, 27, 46] jogos [30, 6, 8, 16, 27, 47] — a tabela da Wikipédia fecha com os jogos: erro de digitação da tabela da RSSSF (a classificação usa os números dos jogos)
- corrigido — SOL FC x AS Indenié (2024-06-01): a RSSSF dá 2-0 (e a tabela dela segue o 2-0); o Soccerway dá 3-0 e as tabelas da Wikipédia en e fr (SOL 32-31, ASI 27-47) fecham com o 3-0
- abandonado/suspenso, sem valer — SOL FC Stella Club d'Adjamé (2024-03-03): abandoned at 0-0 in 29' due to heavy rain
- decidido fora de campo — Racing Club d'Abidjan Bouaké FC (2024-05-18): awarded 0-3; abandoned at 2-2 in 85'; Racing walked off;

### 2024/25

- corrigido — Inova SCA x SOL FC (2025-02-16): mando do ISCA (sport-ivoire 16/02/2025, mondialsport, ami-sportif, afad.ci e o Soccerway); a RSSSF e o Eurosport dão o SOL (CIV1-013)

### 2025/26

- sem ocorrências

