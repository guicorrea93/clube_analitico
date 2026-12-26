# Campeonato Congolês (1ª divisão) — coleta de dados

Gerado por `python coleta/cgo-1/importar.py`. Pacote em `data/coleta/cgo-1/pacote/`.

**Edições:** 53, de 1961 a 2025, como a lista de campeões da RSSSF (`kongchamp.html`, "since independence"): 49 campeões e 4 sem campeão (1994, 2014 e 2015 abandonados; 2025, o "ad hoc tournament" abandonado). Ano civil, fora 1970/71, 1977/78, 1981/82, 1982/83 e de 2018/19 a 2023/24. Pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12.

**Fora do pacote:** o campeonato do Moyen-Congo (1953 e 1958) e o Stanley Pool (1923-50), de antes da independência; os anos sem campeonato (1962-66, 1972, 1974, 1992-93, 1999); as ligas regionais (a de Brazzaville, LIFOBRA, e as departamentais), a copa, a supercopa, as divisões de baixo e as repescagens.

**Fontes:** RSSSF (lista de campeões, com o vice e, de 1967 a 1977/78, o 3º; página de cada temporada de 1976 em diante: jogos, tabelas, classificação só com pontos de 1979 a 1991); Wikipédia em inglês (lista de campeões, 2ª fonte); Soccerway (os jogos das poules de 2011 e 2012, que a RSSSF não traz, e a conferência dos jogos de 2013 em diante: a data que falta na RSSSF vem dele, o placar diferente vai na observação); Wikipédia fr (o artilheiro, só onde bate com o da RSSSF, D-75). O ogol não tem a liga.

**Pontos:** 2 por vitória até 1991 (a Wikipédia fr e a soma das tabelas), 3 de 2002 em diante.

**Clubes:** o nome mais usado (a RSSSF recente), com a cidade quando o nome se repete ("Inter Club de Brazzaville", "AS Cheminots de Pointe-Noire"). Regras em `coleta/cgo-1/clubes_cgo.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1961 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Diables Noirs | sem jogos (só o campeão e o vice) |
| 1967 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Etoile du Congo de Brazzaville | sem jogos (só o campeão e o vice) |
| 1968 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Patronage Sainte-Anne | sem jogos (só o campeão e o vice) |
| 1969 | 3 | 0 (0) | 0 | 0 | 0 / 0 | CARA | sem jogos (só o campeão e o vice) |
| 1970/71 | 3 | 0 (0) | 0 | 0 | 0 / 0 | V.Club Mokanda | sem jogos (só o campeão e o vice) |
| 1973 | 3 | 0 (0) | 0 | 0 | 0 / 0 | CARA | sem jogos (só o campeão e o vice) |
| 1975 | 3 | 0 (0) | 0 | 0 | 0 / 0 | CARA | sem jogos (só o campeão e o vice) |
| 1976 | 3 | 1 (1) | 5 | 0 | 0 / 0 | Diables Noirs | mata-mata |
| 1977/78 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Etoile du Congo de Brazzaville | sem jogos (só o campeão e o vice) |
| 1979 | 13 | 0 (0) | 0 | 0 | 0 / 0 | Etoile du Congo de Brazzaville | sem jogos (só a classificação incompleta) |
| 1980 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Etoile du Congo de Brazzaville | sem jogos (só a classificação incompleta) |
| 1981/82 | 13 | 0 (0) | 0 | 0 | 0 / 0 | CARA | sem jogos (só a classificação incompleta) |
| 1982/83 | 14 | 1 (1) | 3 | 0 | 0 / 0 | Kotoko Mfoa | jogos incompletos (só os resultados que a página traz) |
| 1983 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Etoile du Congo de Brazzaville | sem jogos (só a classificação incompleta) |
| 1984 | 10 | 0 (0) | 0 | 0 | 0 / 0 | CARA | sem jogos (só a classificação incompleta) |
| 1985 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Etoile du Congo de Brazzaville | sem jogos (só a classificação incompleta) |
| 1986 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Patronage Sainte-Anne | sem jogos (só a classificação incompleta) |
| 1987 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Etoile du Congo de Brazzaville | sem jogos (só a classificação incompleta) |
| 1988 | 12 | 5 (5) | 12 | 0 | 0 / 0 | Inter Club de Brazzaville | jogos incompletos (só os resultados que a página traz) |
| 1989 | 12 | 24 (24) | 38 | 0 | 0 / 0 | Etoile du Congo de Brazzaville | jogos incompletos (só os resultados que a página traz) |
| 1990 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Inter Club de Brazzaville | sem jogos (só a classificação incompleta) |
| 1991 | 14 | 1 (1) | 3 | 0 | 0 / 0 | Diables Noirs | jogos incompletos (só os resultados que a página traz) |
| 1994 | 0 | 0 (0) | 0 | 0 | 0 / 0 | — | temporada não terminada |
| 1995 | 2 | 0 (0) | 0 | 0 | 0 / 0 | AS Cheminots de Pointe-Noire | sem jogos (só o campeão e o vice) |
| 1996 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Munisport | sem jogos (só o campeão e o vice) |
| 1997 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Munisport | sem jogos (só o campeão e o vice) |
| 1998 | 2 | 1 (1) | 1 | 0 | 0 / 0 | V.Club Mokanda | pontos corridos |
| 2000 | 3 | 6 (6) | 19 | 0 | 0 / 0 | Etoile du Congo de Brazzaville | jogos incompletos (só os resultados conhecidos) |
| 2001 | 9 | 7 (7) | 21 | 0 | 0 / 0 | Etoile du Congo de Brazzaville | pontos corridos + jogos de classificação + mata-mata |
| 2002 | 15 | 29 (29) | 138 | 3 | 4 / 0 | AS Police de Brazzaville | 4 grupos + jogos de classificação + mata-mata |
| 2003 | 16 | 25 (25) | 83 | 0 | 0 / 0 | Saint Michel de Ouenzé | jogos incompletos (faltam 4 jogos dos grupos A e B) |
| 2004 | 7 | 2 (2) | 3 | 0 | 0 / 0 | Diables Noirs | mata-mata |
| 2005 | 20 | 24 (24) | 44 | 0 | 0 / 0 | AS Police de Brazzaville | 4 grupos + jogos de classificação + mata-mata |
| 2006 | 20 | 8 (8) | 20 | 1 | 0 / 0 | Etoile du Congo de Brazzaville | pontos corridos + mata-mata |
| 2007 | 16 | 60 (60) | 104 | 6 | 2 / 0 | Diables Noirs | 2 grupos + jogos de classificação + mata-mata |
| 2008 | 23 | 33 (33) | 112 | 6 | 0 / 0 | CARA | jogos incompletos (falta o Inter Club de Brazzaville x Engouali d'Ewo da poule D) |
| 2009 | 18 | 305 (305) | 731 | 274 | 0 / 0 | Diables Noirs | jogos incompletos (falta 1 jogo, de Inter Club de Nkayi x JS Bougainvillées) |
| 2010 | 21 | 13 (13) | 34 | 5 | 2 / 0 | Saint Michel de Ouenzé | fase final + mata-mata |
| 2011 | 24 | 105 (105) | 266 | 0 | 0 / 0 | Diables Noirs | jogos incompletos (o playoff do título pela RSSSF; das poules, só os jogos do fim da temporada, pelo Soccerway; a classificação é a das tabelas da RSSSF) |
| 2012 | 28 | 107 (107) | 227 | 8 | 0 / 0 | AC Léopards de Dolisie | jogos incompletos (o playoff do título pela RSSSF; das poules, só os jogos do fim da temporada, pelo Soccerway; a classificação é a das tabelas da RSSSF) |
| 2013 | 18 | 306 (306) | 656 | 0 | 1 / 0 | AC Léopards de Dolisie | pontos corridos |
| 2014 | 16 | 169 (169) | 300 | 0 | 1 / 0 | — | temporada não terminada |
| 2015 | 18 | 154 (154) | 305 | 0 | 1 / 0 | — | temporada não terminada |
| 2016 | 20 | 381 (381) | 875 | 0 | 1 / 0 | AC Léopards de Dolisie | pontos corridos |
| 2017 | 18 | 307 (307) | 691 | 0 | 1 / 0 | AC Léopards de Dolisie | pontos corridos |
| 2018 | 16 | 241 (241) | 560 | 0 | 1 / 0 | AS Otohô | pontos corridos |
| 2018/19 | 14 | 182 (182) | 421 | 0 | 1 / 0 | AS Otohô | pontos corridos |
| 2019/20 | 14 | 154 (154) | 310 | 0 | 1 / 0 | AS Otohô | pontos corridos |
| 2021 | 14 | 182 (182) | 382 | 0 | 1 / 0 | AS Otohô | pontos corridos |
| 2021/22 | 14 | 182 (182) | 369 | 0 | 1 / 0 | AS Otohô | pontos corridos |
| 2022/23 | 14 | 182 (182) | 363 | 0 | 1 / 0 | AS Otohô | pontos corridos |
| 2023/24 | 14 | 185 (185) | 352 | 0 | 1 / 0 | AC Léopards de Dolisie | pontos corridos |
| 2025 | 21 | 109 (109) | 209 | 0 | 2 / 0 | — | temporada não terminada |

## Conferência e correções, edição a edição

### 1961

- a RSSSF só traz o campeão e o vice

### 1967

- a RSSSF só traz o campeão e o vice

### 1968

- a RSSSF só traz o campeão e o vice

### 1969

- a RSSSF só traz o campeão e o vice

### 1970/71

- a RSSSF só traz o campeão e o vice

### 1973

- a RSSSF só traz o campeão e o vice

### 1975

- a RSSSF só traz o campeão e o vice

### 1976

- sem ocorrências

### 1977/78

- a RSSSF só traz o campeão e o vice

### 1979

- a RSSSF só traz a classificação final com os pontos

### 1980

- a RSSSF só traz a classificação final com os pontos

### 1981/82

- a RSSSF só traz a classificação final com os pontos

### 1982/83

- jogos incompletos (só os resultados que a página traz)
- a RSSSF só traz a classificação final com os pontos

### 1983

- a RSSSF só traz a classificação final com os pontos

### 1984

- a RSSSF só traz a classificação final com os pontos

### 1985

- a RSSSF só traz a classificação final com os pontos

### 1986

- a RSSSF só traz a classificação final com os pontos

### 1987

- a RSSSF só traz a classificação final com os pontos

### 1988

- jogos incompletos (só os resultados que a página traz)
- a RSSSF só traz a classificação final com os pontos

### 1989

- jogos incompletos (só os resultados que a página traz)
- a RSSSF só traz a classificação final com os pontos
- corrigido — CS Kahounga x AS Cheminots de Pointe-Noire (None): "Kotoko de Mfoa" = CS Kahounga (D-104 c)
- corrigido — AS Kronembourg x CS Kahounga (None): "Kotoko de Mfoa" = CS Kahounga (D-104 c)
- corrigido — CS Kahounga x EPB (None): "Kotoko de Mfoa" = CS Kahounga (D-104 c)
- corrigido — Petrosport x CS Kahounga (None): "Kotoko de Mfoa" = CS Kahounga (D-104 c)

### 1990

- a RSSSF só traz a classificação final com os pontos

### 1991

- jogos incompletos (só os resultados que a página traz)
- a RSSSF só traz a classificação final com os pontos
- corrigido — Diables Noirs x Etoile du Congo de Brazzaville (1991-06-22): "Final Match": jogo da liga, não uma final

### 1994

- abandonado na metade (guerra civil), sem campeão
- a página traz depois um torneio de copa ("precise name and status not known") com fase final: não é o campeonato e fica fora

### 1995

- a RSSSF só traz o campeão e o vice

### 1996

- a RSSSF só traz o campeão e o vice

### 1997

- a RSSSF só traz o campeão e o vice

### 1998

- sem ocorrências

### 2000

- jogos incompletos (só os resultados conhecidos)

### 2001

- W.O./pontos para o mandante — AS Police de Brazzaville Pigeon Vert (2001-10-09): bt

### 2002

- sem ocorrências

### 2003

- jogos incompletos (faltam 4 jogos dos grupos A e B)
- W.O./pontos para o mandante — Diables Noirs Abeilles de Lékana (s/d): bt

### 2004

- W.O./pontos para o mandante — AS Police de Brazzaville Patronage Sainte-Anne (s/d): bt

### 2005

- W.O./pontos para o visitante — Inter Club de Gamboma Sonad'Eau de Dolisie (s/d): lt
- W.O./pontos para o mandante — JS Bougainvillées Elecsport de Nkayi (s/d): bt
- W.O./pontos para o mandante — JS Bougainvillées Inter Club de Gamboma (s/d): bt
- W.O./pontos para o mandante — AS Ponténégrine Carpillon de Sibiti (s/d): bt
- W.O./pontos para o mandante — Diables Noirs Club 57 (s/d): bt
- W.O./pontos para o mandante — V.Club Mokanda Inter Club de Kinkala (s/d): bt
- W.O./pontos para o mandante — Saint Michel de Ouenzé V.Club Mokanda (s/d): bt
- abandonado/suspenso, sem valer — Saint Michel de Ouenzé Diables Noirs (2005-10-02): abandoned at 2-2 in 87' after riots

### 2006

- sem ocorrências

### 2007

- anulado — AS Ponténégrine 3-0 Inter Club de Nkayi (2007-10-25): annulled
- anulado — Pigeon Vert 3-1 Inter Club de Nkayi (2007-10-29): annulled; data incerta
- anulado — AS Police de Brazzaville 3-0 Inter Club de Nkayi (2007-10-31): annulled; data entre 31/10/2007 e 01/11/2007 (a página dá só o intervalo)
- anulado — V.Club Mokanda 2-2 Inter Club de Nkayi (2007-11-04): annulled
- anulado — Club 57 3-1 Inter Club de Nkayi (2007-11-09): annulled
- não jogado — Inter Club de Dolisie Inter Club de Nkayi (2007-11-12)
- não jogado — Patronage Sainte-Anne Inter Club de Nkayi (2007-11-16)
- anulado — CS La Mancha 1-0 ASDP d'Oyo (2007-10-26): annulled
- anulado — CS La Mancha 2-0 AS Cheminots de Pointe-Noire (2007-10-29): annulled; data incerta
- anulado — Diables Noirs 3-0 CS La Mancha (2007-11-01): annulled
- não jogado — JS Bougainvillées CS La Mancha (2007-11-05)
- não jogado — Ajax de Ouenzé CS La Mancha (2007-11-08)
- não jogado — Etoile du Congo de Brazzaville CS La Mancha (2007-11-11)
- não jogado — Saint Michel de Ouenzé CS La Mancha (2007-11-15)
- W.O./pontos para o mandante — JS Bougainvillées ASDP d'Oyo (2007-11-16): bt

### 2008

- jogos incompletos (falta o Inter Club de Brazzaville x Engouali d'Ewo da poule D)
- corrigido — FC Bilombé x CARA de Djambala (2008-10-04): jogo da poule A do Groupe 1 (Pointe-Noire); CARA de Djambala não compareceu
- corrigido — AC Léopards de Dolisie x FC Bilombé (2008-10-07): jogo da poule A do Groupe 1 (Pointe-Noire)
- corrigido — FC Bilombé x AC Léopards de Dolisie (2008-10-10): jogo da poule A do Groupe 1 (Pointe-Noire)
- corrigido — AS Ponténégrine x Arc-en-Ciel Morandzambé (2008-10-15): desempate da poule B do Groupe 1 ("Pointe-Noire Poule B Playoff")
- não jogado — FC Bilombé CARA de Djambala (2008-10-04): CARA dns
- não jogado — Diables Noirs Epéna de la Likouala (2008-10-04): Epéna dns
- decidido fora de campo — Arc-en-Ciel Morandzambé Régie Financière de Sibiti (2008-10-10): awarded 3-0
- não jogado — FC Bilombé AC Léopards de Dolisie (2008-10-10)

### 2009

- jogos incompletos (falta 1 jogo, de Inter Club de Nkayi x JS Bougainvillées)
- abandonado/suspenso, sem valer — Arc-en-Ciel Morandzambé Etoile du Congo de Brazzaville (2009-01-25): abandoned at 0-1 in 72' due to rain
- W.O./pontos para o mandante — V.Club Mokanda Inter Club de Nkayi (s/d): bt
- W.O./pontos para o visitante — V.Club Mokanda Saint Michel de Ouenzé (2009-08-06): lt
- W.O./pontos para o visitante — FC Bilombé AS Police de Brazzaville (2009-08-06): lt

### 2010

- sem ocorrências

### 2011

- Pigeon Vert: os jogos do Soccerway dão 2 empates (JS Bougainvillées 0-0 e AS Ponténégrine 1-1) e a tabela da RSSSF só 1 ("22 10 1 11 28-33 31", como a da Wikipédia fr): um desses placares é diferente numa das fontes; sem 3ª fonte, ficam os dois (o jogo do Soccerway e a tabela da RSSSF, que é a classificação)
- jogos incompletos (o playoff do título pela RSSSF; das poules, só os jogos do fim da temporada, pelo Soccerway; a classificação é a das tabelas da RSSSF)
- Soccerway: 100 jogos das poules (as tabelas da RSSSF somam 264; o Soccerway mostra só o fim da temporada), conferidos com as tabelas: passam dos números da tabela: Pigeon Vert (tabela [22, 10, 1, 11, 28, 33], Soccerway [9, 3, 2, 4, 5, 9])

### 2012

- jogos incompletos (o playoff do título pela RSSSF; das poules, só os jogos do fim da temporada, pelo Soccerway; a classificação é a das tabelas da RSSSF)
- Soccerway: 102 jogos das poules (as tabelas da RSSSF somam 363; o Soccerway mostra só o fim da temporada), conferidos com as tabelas: nenhum clube passa dos números da tabela

### 2013

- Soccerway: 110 jogos casados com o pacote; 9 sem data no pacote (a data vem do Soccerway, D-61); 3 com placar diferente (fica o da RSSSF, com que as tabelas fecham; a outra versão vai na observação do jogo)
- decidido fora de campo — JS Talangaï Etoile du Congo de Brazzaville (2013-03-13): awarded 3-0, originally 0-0
- decidido fora de campo — JS Talangaï Diables Noirs (2013-03-20): awarded 3-0, forfait Diables Noirs
- decidido fora de campo — Patronage Sainte-Anne JS Talangaï (2013-05-31): awarded 0-3, originally 0-0
- decidido fora de campo — FC Cuvette Munisport (2013-09-11): awarded 3-0, Munisport dns
- decidido fora de campo — JS Talangaï FC Cuvette (2013-10-22): awarded 3-0, Cuvette dns

### 2014

- abandonado, sem campeão
- Soccerway: 106 jogos casados com o pacote; 8 sem data no pacote (a data vem do Soccerway, D-61); 4 com placar diferente (fica o da RSSSF, com que as tabelas fecham; a outra versão vai na observação do jogo)
- decidido fora de campo — CS La Mancha Diables Noirs (2014-03-30): awarded 3-0, originally 1-0; Diables Noirs fans caused crowd trouble
- decidido fora de campo — Patronage Sainte-Anne Saint Michel de Ouenzé (2014-04-12): awarded 0-3, originally 3-2
- abandonado/suspenso, sem valer — Patronage Sainte-Anne V.Club Mokanda (2014-04-19): abandoned at 2-1 in injury time, V. Club Mokanda walked off
- abandonado/suspenso, sem valer — Patronage Sainte-Anne AC Léopards de Dolisie (2014-05-07): abandoned at 0-0 in 75' due to darkness
- não jogado — AC Léopards de Dolisie Patronage Sainte-Anne (2014-07-14)
- não jogado — Saint Michel de Ouenzé Tongo FC (2014-07-21)
- não jogado — FC Kondzo AC Léopards de Dolisie (2014-07-21)
- não jogado — Diables Noirs AS Ponténégrine (2014-07-21)
- não jogado — CARA Etoile du Congo de Brazzaville (2014-07-21)
- não jogado — AC Léopards de Dolisie Etoile du Congo de Brazzaville (2014-07-27)
- não jogado — CARA AS Cheminots de Pointe-Noire (2014-07-27)
- não jogado — FC Kondzo CARA (s/d)
- não jogado — Saint Michel de Ouenzé AS Cheminots de Pointe-Noire (s/d)
- não jogado — Diables Noirs AC Léopards de Dolisie (s/d)
- não jogado — Saint Michel de Ouenzé JS Talangaï (s/d)
- não jogado — FC Kondzo CS La Mancha (s/d)
- não jogado — Etoile du Congo de Brazzaville FC Bilombé (s/d)
- não jogado — V.Club Mokanda Patronage Sainte-Anne (s/d)
- não jogado — AC Léopards de Dolisie CARA (s/d)

### 2015

- abandonado, sem campeão
- Soccerway: 105 jogos casados com o pacote; 1 sem data no pacote (a data vem do Soccerway, D-61); 0 com placar diferente (fica o da RSSSF, com que as tabelas fecham; a outra versão vai na observação do jogo)
- decidido fora de campo — Patronage Sainte-Anne Saint Michel de Ouenzé (2015-03-04): awarded 0-3, Patronage dns
- W.O./pontos para o visitante — AS Cheminots de Pointe-Noire Tongo FC (2015-03-05): lt; by 1 goal; inferred
- abandonado/suspenso, sem valer — Etoile du Congo de Brazzaville JS Poto-Poto (2015-03-18): abandoned at 3-0 in 58' due to heavy rain
- decidido fora de campo — Saint Michel de Ouenzé Munisport (2015-03-22): awarded 3-0; Munisport dns

### 2016

- Soccerway: 101 jogos casados com o pacote; 0 sem data no pacote (a data vem do Soccerway, D-61); 2 com placar diferente (fica o da RSSSF, com que as tabelas fecham; a outra versão vai na observação do jogo)
- decidido fora de campo — V.Club Mokanda Munisport (2016-01-09): awarded 0-3; originally 1-1
- decidido fora de campo — AS Ponténégrine Patronage Sainte-Anne (2016-01-24): awarded 0-3, originally 1-1
- abandonado/suspenso, sem valer — Munisport Etoile du Congo de Brazzaville (2016-02-20): abandoned at 0-0 in 27' due to rain
- decidido fora de campo — Inter Club de Brazzaville Diables Noirs (2016-03-30): awarded 3-0, Diables dns
- decidido fora de campo — AS Cheminots de Pointe-Noire AC Léopards de Dolisie (2016-04-17): awarded 3-0, originally 3-1
- decidido fora de campo — Inter Club de Brazzaville Pigeon Vert (2016-08-01): awarded 3-0, Pigeon Vert dns
- decidido fora de campo — Saint Michel de Ouenzé Jeunes Fauves de Dolisie (2016-08-22): awarded 0-3, match not played

### 2017

- Soccerway: 100 jogos casados com o pacote; 0 sem data no pacote (a data vem do Soccerway, D-61); 1 com placar diferente (fica o da RSSSF, com que as tabelas fecham; a outra versão vai na observação do jogo)
- abandonado/suspenso, sem valer — AC Léopards de Dolisie Nico-Nicoyé (2017-01-22): abandoned at 3-1 due to rain
- decidido fora de campo — Etoile du Congo de Brazzaville AC Léopards de Dolisie (2017-01-31): awarded 0-3; abandoned at 2-2 in injury time due to crowd trouble
- decidido fora de campo — FC Nathaly's FC Kondzo (2017-03-01): awarded 0-3; originally 1-1
- decidido fora de campo — Diables Noirs Etoile du Congo de Brazzaville (2017-03-05): awarded 0-3, Diables Noirs forfeited
- decidido fora de campo — Etoile du Congo de Brazzaville Nico-Nicoyé (2017-06-21): awarded 3-0, Nico-Nicoyé showed without licenses
- decidido fora de campo — CARA AS Otohô (2017-07-13): awarded 0-3; originally 2-1, CARA fielded suspended player
- decidido fora de campo — Etoile du Congo de Brazzaville Diables Noirs (2017-07-13): awarded 3-0; originally 0-0, Diables fielded suspended player
- decidido fora de campo — AS Kimbonguéla de Kinkala AS Cheminots de Pointe-Noire (2017-09-16): awarded 0-3, ASK forfeited

### 2018

- Soccerway: 104 jogos casados com o pacote; 0 sem data no pacote (a data vem do Soccerway, D-61); 0 com placar diferente (fica o da RSSSF, com que as tabelas fecham; a outra versão vai na observação do jogo)
- decidido fora de campo — AS Otohô FC Kondzo (2018-02-25): awarded 3-0, Kondzo dns
- abandonado/suspenso, sem valer — Patronage Sainte-Anne Inter Club de Brazzaville (2018-03-27): abandoned at 3-0 due to rain
- W.O./pontos para o mandante — Patronage Sainte-Anne Inter Club de Brazzaville (2018-03-29): bt; replay; by 1 goal; jogo repetido (o primeiro foi suspenso)
- decidido fora de campo — CS La Mancha Nico-Nicoyé (2018-04-21): awarded 3-0, originally 1-1
- decidido fora de campo — Etoile du Congo de Brazzaville AS Otohô (2018-07-22): awarded 0-3] [*

### 2018/19

- Soccerway: 109 jogos casados com o pacote; 0 sem data no pacote (a data vem do Soccerway, D-61); 0 com placar diferente (fica o da RSSSF, com que as tabelas fecham; a outra versão vai na observação do jogo)
- decidido fora de campo — V.Club Mokanda FC Kondzo (2019-01-26): awarded 3-0, Kondzo forfeited
- decidido fora de campo — AS Otohô Patronage Sainte-Anne (2019-03-25): awarded 3-0, Patronage forfeited

### 2019/20

- Soccerway: 105 jogos casados com o pacote; 0 sem data no pacote (a data vem do Soccerway, D-61); 0 com placar diferente (fica o da RSSSF, com que as tabelas fecham; a outra versão vai na observação do jogo)
- decidido fora de campo — FC Kondzo JS Talangaï (2019-10-05): awarded 0-3, Kondzo forfeited
- decidido fora de campo — Etoile du Congo de Brazzaville Patronage Sainte-Anne (2019-10-06): awarded 0-3; originally 1-1, severe crowd trouble; Etoile one point deducted
- decidido fora de campo — AC Léopards de Dolisie AS Cheminots de Pointe-Noire (2019-10-06): awarded 3-0, Cheminots forfeited

### 2021

- Soccerway: 105 jogos casados com o pacote; 0 sem data no pacote (a data vem do Soccerway, D-61); 0 com placar diferente (fica o da RSSSF, com que as tabelas fecham; a outra versão vai na observação do jogo)
- decidido fora de campo — FC Nathaly's Diables Noirs (2021-05-02): awarded 0-3, Nathaly s forfeited
- decidido fora de campo — CARA AS Cheminots de Pointe-Noire (2021-05-16): awarded 3-0, Cheminots forfeited
- decidido fora de campo — AS Otohô Racing Club de Brazzaville (2021-06-03): awarded 3-0, RCB forfeited

### 2021/22

- Soccerway: 105 jogos casados com o pacote; 0 sem data no pacote (a data vem do Soccerway, D-61); 0 com placar diferente (fica o da RSSSF, com que as tabelas fecham; a outra versão vai na observação do jogo)
- decidido fora de campo — CARA AS Otohô (2021-12-22): awarded 0-3, CARA dns
- decidido fora de campo — AC Léopards de Dolisie CARA (2022-05-03): awarded 3-0; abandoned at 0-0 at half-time, CARA declined to play second half

### 2022/23

- Soccerway: 105 jogos casados com o pacote; 0 sem data no pacote (a data vem do Soccerway, D-61); 1 com placar diferente (fica o da RSSSF, com que as tabelas fecham; a outra versão vai na observação do jogo)
- decidido fora de campo — FC Kondzo Etoile du Congo de Brazzaville (2022-10-26): awarded 3-0; originally 0-2, Etoile fielded suspended player (Joseph Mbangou)
- decidido fora de campo — Patronage Sainte-Anne FC Kondzo (2022-12-17): awarded 0-3, Patronage dns

### 2023/24

- Soccerway: 106 jogos casados com o pacote; 0 sem data no pacote (a data vem do Soccerway, D-61); 0 com placar diferente (fica o da RSSSF, com que as tabelas fecham; a outra versão vai na observação do jogo)
- abandonado/suspenso, sem valer — Inter Club de Brazzaville V.Club Mokanda (2024-03-15): abandoned at 0-0 in 28' due to power cut
- abandonado/suspenso, sem valer — AS Vegas AC Léopards de Dolisie (2024-04-07): abandoned at 0-1 in 65' due to unplayable pitch
- abandonado/suspenso, sem valer — Inter Club de Brazzaville AS Otohô (2024-06-02): abandoned at 0-1 at half-time due to crowd trouble

### 2025

- torneio "ad hoc" em duas zonas, organizado pela comissão ad hoc do ministério dos esportes; não reconhecido pela FECOFOOT, CAF e FIFA; abandonado, sem campeão
- Soccerway: 86 jogos casados com o pacote; 0 sem data no pacote (a data vem do Soccerway, D-61); 2 com placar diferente (fica o da RSSSF, com que as tabelas fecham; a outra versão vai na observação do jogo)
- não jogado — FC Kondzo Bana Nouvelle Génération (2025-01-19)
- não jogado — AS Otohô Patronage Sainte-Anne (2025-01-19): played in round 5
- não jogado — Bana Nouvelle Génération CARA (2025-01-24)
- decidido fora de campo — Etoile du Congo de Brazzaville Diables Noirs (2025-03-23): awarded 3-0; half-time: 0-1
- não jogado — AS Penarol Patronage Sainte-Anne (2025-03-26)
- não jogado — JS Talangaï Avenir FC (2025-03-26)
- não jogado — AS Penarol Avenir FC (2025-03-29)
- não jogado — AS Jeunesse Unie de Kintélé FC Racine (2025-03-29)
- não jogado — Etoile du Congo de Brazzaville AS Otohô (2025-03-30)
- não jogado — JS Poto-Poto AS Penarol (2025-04-02)
- não jogado — Diables Noirs Avenir FC (2025-04-02)
- não jogado — CARA AS Penarol (2025-04-05)
- não jogado — Avenir FC Patronage Sainte-Anne (s/d): without date
- não jogado — AS Ponténégrine Kouilou Football Académie (2025-01-19)
- não jogado — RCST de Dolisie AS Cheminots de Pointe-Noire (2025-01-19)
- não jogado — AS Cheminots de Pointe-Noire Club des Jeunes (2025-02-01)
- não jogado — AS Cheminots de Pointe-Noire V.Club Mokanda (2025-02-09)

