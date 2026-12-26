# Campeonato Gabonês (1ª divisão) — coleta de dados

Gerado por `python coleta/gab-1/importar.py`. Pacote em `data/coleta/gab-1/pacote/`.

**Edições:** 47, de 1977/78 a 2026, como a parte "Championnat National" da lista de campeões da RSSSF (`gabchamp.html`, "Number of Titles (since 1977; 44)"): 44 com campeão e 3 sem (1997, 2020 e 2022/23, abandonadas). Temporadas com os rótulos da RSSSF: duas metades de 1977/78 a 1991/92, ano civil de 1993 a 2006, duas metades de 2006/07 a 2013/14, depois 2015, 2015/16, 2016/17, 2018, 2019, 2020, 2022, 2022/23, 2024/25 e 2026. Pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12.

**Decisões do Guilherme (23/12, opção A em todas):** a era regional do Championnat de l'Estuaire (1966/67 a 1976/77) fica de fora; 1997 (liga abandonada após 9 rodadas) entra sem campeão, com a ordem dos três primeiros (as Wikipédias dão o FC 105); 1999, 2000 e 2004, interrompidas, entram com o campeão dado pela RSSSF e pela federação; 2003 com o US Bitam; de 1977/78 a 1983/84 só a fase final nacional; os resultados anulados seguem a tabela oficial (1996 com 5 clubes; 2016/17 sem o 2º turno do Port-Gentil FC).

**Fora do pacote:** o Championnat de l'Estuaire, 1976/77 ("cancelled"), 2021 e 2023/24 ("not held"), 2026/27 (em andamento), as ligas provinciais da fase final antiga, os play-offs de acesso contra a 2ª divisão, as copas, a supercopa e a 2ª divisão.

**Fontes:** RSSSF (lista de campeões, com o vice só nas finais de 1978/79 a 1981/82; as páginas de temporada: a fase final de 1977/78 a 1983/84, só a tabela ou parte dos jogos de 1984/85 a 2000, a temporada quase inteira de 2001 em diante, com lacunas); ogol (Liga do Gabão: os jogos de 2013/14 em diante, com falhas, para conferir data e placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão; a lista de artilheiros; as tabelas dos artigos de temporada, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/gab-1/clubes_gab.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1991/92; 3-2-1-0 em 1993 e 1994, com os empates decididos nos pênaltis; 3 depois). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1977/78 | 5 | 10 (10) | 47 | 0 | 1 / 0 | FC 105 | pontos corridos |
| 1978/79 | 8 | 15 (15) | 64 | 4 | 2 / 0 | Anges ABC | 2 grupos + mata-mata |
| 1979/80 | 8 | 15 (15) | 53 | 2 | 2 / 0 | O'Mbilia Nzami | 2 grupos + mata-mata |
| 1980/81 | 10 | 23 (23) | 107 | 0 | 2 / 0 | O'Mbilia Nzami | 2 grupos + mata-mata |
| 1981/82 | 10 | 23 (23) | 107 | 4 | 2 / 0 | FC 105 | 2 grupos + mata-mata |
| 1982/83 | 4 | 6 (6) | 16 | 0 | 1 / 0 | FC 105 | pontos corridos |
| 1983/84 | 4 | 6 (6) | 38 | 0 | 1 / 0 | AS Sogara | pontos corridos |
| 1984/85 | 10 | 0 (0) | 0 | 0 | 0 / 0 | FC 105 | sem jogos (só a tabela final) |
| 1985/86 | 10 | 0 (0) | 0 | 0 | 0 / 0 | FC 105 | sem jogos (só a tabela final) |
| 1986/87 | 10 | 0 (0) | 0 | 0 | 0 / 0 | FC 105 | sem jogos (só a tabela final) |
| 1987/88 | 12 | 30 (30) | 100 | 0 | 0 / 0 | O'Mbilia Nzami | jogos incompletos (só as rodadas que a página traz) |
| 1988/89 | 12 | 42 (42) | 132 | 0 | 0 / 0 | AS Sogara | jogos incompletos (só as rodadas que a página traz) |
| 1989/90 | 11 | 0 (0) | 0 | 0 | 0 / 0 | JAC | sem jogos (só a classificação incompleta) |
| 1990/91 | 9 | 0 (0) | 0 | 0 | 0 / 0 | AS Sogara | sem jogos (só a classificação incompleta) |
| 1991/92 | 8 | 8 (8) | 27 | 0 | 0 / 0 | AS Sogara | jogos incompletos (só as rodadas 8 e 9) |
| 1993 | 7 | 19 (19) | 59 | 0 | 0 / 0 | AS Sogara | jogos incompletos (só os resultados que a página traz) |
| 1994 | 8 | 5 (5) | 10 | 0 | 0 / 0 | AS Sogara | jogos incompletos (só os resultados que a página traz) |
| 1995 | 10 | 6 (6) | 21 | 0 | 0 / 0 | Mangasport | jogos incompletos (só os resultados que a página traz) |
| 1996 | 6 | 3 (3) | 8 | 0 | 0 / 0 | Mbilinga FC | jogos incompletos (só os resultados que a página traz) |
| 1997 | 5 | 2 (2) | 3 | 0 | 0 / 0 | — | temporada não terminada (só a 1ª rodada) |
| 1998 | 15 | 47 (47) | 127 | 0 | 0 / 0 | FC 105 | jogos incompletos (só os resultados que a página traz) |
| 1999 | 15 | 95 (95) | 213 | 0 | 0 / 0 | FC 105 | jogos incompletos (só os resultados que a página traz) |
| 2000 | 15 | 74 (74) | 174 | 0 | 0 / 0 | Mangasport | jogos incompletos (só os resultados que a página traz) |
| 2001 | 16 | 238 (240) | 614 | 0 | 0 / 2 | FC 105 | pontos corridos |
| 2002 | 14 | 184 (185) | 424 | 0 | 0 / 1 | O'Mbilia Nzami | pontos corridos |
| 2003 | 12 | 132 (132) | 270 | 0 | 1 / 0 | US Bitam | pontos corridos |
| 2004 | 12 | 90 (90) | 208 | 0 | 1 / 0 | Mangasport | pontos corridos |
| 2005 | 14 | 113 (113) | 252 | 1 | 3 / 0 | Mangasport | 2 grupos + fase final |
| 2006 | 14 | 178 (178) | 423 | 1 | 0 / 1 | Mangasport | pontos corridos |
| 2006/07 | 13 | 156 (156) | 303 | 0 | 1 / 0 | FC 105 | pontos corridos |
| 2007/08 | 12 | 132 (132) | 305 | 4 | 1 / 0 | Mangasport | pontos corridos |
| 2008/09 | 12 | 134 (134) | 292 | 50 | 1 / 0 | Stade Mandji | pontos corridos |
| 2009/10 | 14 | 166 (166) | 383 | 9 | 0 / 0 | US Bitam | jogos incompletos (a página não traz o placar de 26 jogos das rodadas 14 a 20) |
| 2010/11 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Missile FC | sem jogos (só a classificação incompleta) |
| 2011/12 | 14 | 0 (0) | 0 | 0 | 0 / 0 | CF Mounana | sem jogos (só a tabela final) |
| 2012/13 | 14 | 184 (184) | 364 | 0 | 1 / 0 | US Bitam | pontos corridos |
| 2013/14 | 14 | 182 (182) | 415 | 0 | 1 / 0 | Mangasport | pontos corridos |
| 2015 | 13 | 156 (156) | 338 | 0 | 1 / 0 | Mangasport | pontos corridos |
| 2015/16 | 14 | 182 (182) | 429 | 0 | 1 / 0 | CF Mounana | pontos corridos |
| 2016/17 | 14 | 182 (182) | 394 | 0 | 1 / 0 | CF Mounana | pontos corridos |
| 2018 | 14 | 81 (81) | 161 | 2 | 1 / 0 | Mangasport | pontos corridos + jogos de classificação + mata-mata |
| 2019 | 14 | 87 (87) | 161 | 0 | 5 / 0 | Cercle Mbéri Sportif | 4 grupos + fase final |
| 2020 | 14 | 42 (42) | 76 | 0 | 2 / 0 | — | temporada não terminada |
| 2022 | 14 | 99 (99) | 173 | 0 | 3 / 0 | Stade Mandji | 2 grupos + fase final |
| 2022/23 | 14 | 102 (102) | 224 | 1 | 1 / 0 | — | temporada não terminada |
| 2024/25 | 13 | 156 (156) | 357 | 0 | 1 / 0 | Mangasport | pontos corridos |
| 2026 | 14 | 183 (183) | 445 | 0 | 1 / 0 | Mangasport | pontos corridos |

## Conferência e correções, edição a edição

### 1977/78

- Artilheiros: a RSSSF dá dois, com 5 gols (Tapoyo, do FC 105, e Endeng, do Sogara); a lista da Wikipédia en junta os dois num jogador só ("Tapoyo Endeng"): fica sem artilheiro (só os de duas fontes, COD1-009).
- torneio nacional entre os campeões provinciais, em Libreville (só a fase final)

### 1978/79

- torneio nacional entre os campeões provinciais, em Libreville (só a fase final)

### 1979/80

- torneio nacional entre os campeões provinciais, em Libreville (só a fase final)
- decidido fora de campo — CSB AS Sogara (1980-05-25): awarded 3-0, Sogara dns

### 1980/81

- torneio nacional entre os campeões provinciais, em Libreville (só a fase final)

### 1981/82

- torneio nacional entre os campeões provinciais, em Libreville (só a fase final)

### 1982/83

- torneio nacional entre os campeões provinciais, em Libreville (só a fase final)

### 1983/84

- só a fase final; a 1ª fase por zonas (a Zona A, ganha pelo AS Sogara, com o USM em 2º, e as zonas B e C, ganhas pelo USO e pelo ENSP) fica de fora: a página só traz o topo da Zona A; torneio nacional entre os campeões provinciais, em Libreville (só a fase final)

### 1984/85

- a página só traz a tabela de 10 de junho ("Table (Jun 10)"), com a Ndella Energie e o CSB com 17 jogos e o Sogara com 16; o CSB perdeu jogos no tribunal (jogador irregular)

### 1985/86

- sem ocorrências

### 1986/87

- sem ocorrências

### 1987/88

- jogos incompletos (só as rodadas que a página traz)

### 1988/89

- jogos incompletos (só as rodadas que a página traz)
- o play-off do rebaixamento (Mangasport, 11º, x Mach 2, vice da 2ª divisão: 5-0 e 2-2) fica de fora, como a 2ª divisão; os dois ficaram onde estavam

### 1989/90

- a página só traz a tabela final sem os gols, com 11 dos 12 clubes ("Vautour Club (Mangoungou) apparently were excluded"); sem rebaixamento nem acesso

### 1990/91

- a página só traz a tabela final sem os gols, com 9 dos 11 clubes ("unclear whether Mangasport and AS Douanes were excluded")

### 1991/92

- Os pontos de bônus da página não fecham com as vitórias e os empates (o Shellsport, com 13 vitórias e 5 empates, tem 38 pontos e "9 bonus points"): ficam os pontos da página, com a diferença no ajuste.
- jogos incompletos (só as rodadas 8 e 9)
- a página só traz as rodadas 8 e 9 e os quatro primeiros da tabela final, com pontos de bônus (o Sogara 6, o Shellsport 9, o Pétrosport 8 e o Delta 4); o CSB caiu

### 1993

- jogos incompletos (só os resultados que a página traz)
- pontos 3-2-1-0 ("points 3-2(win pen)-1-0"): 3 pela vitória, 2 pelo empate com vitória nos pênaltis, 1 pelo empate com derrota nos pênaltis; a tabela final da página só traz os pontos; sem rebaixamento

### 1994

- jogos incompletos (só os resultados que a página traz)
- pontos 3-2-1-0 ("points 3-2(win pen)-1-0"): 3 pela vitória, 2 pelo empate com vitória nos pênaltis, 1 pelo empate com derrota nos pênaltis; a tabela final da página só traz os pontos; o Sogara foi excluído da liga de 1995 por irregularidades financeiras ("AS Sogara ... were excluded from 1995 league due to financial irregularities")

### 1995

- jogos incompletos (só os resultados que a página traz)
- a tabela final da página só traz os pontos

### 1996

- jogos incompletos (só os resultados que a página traz)
- 6 clubes desclassificados com três W.O. e todos os resultados anulados (Aigles Verts, Anges ABC, Ndzimba FC, Stade d'Akébé, USM e Wongosport): a tabela é a dos 5 que ficaram, com 2 dos 20 jogos na página
- jogos do Wongosport anulados: desclassificado com três W.O. e todos os resultados anulados, como o Aigles Verts, o Anges ABC, o Ndzimba FC, o Stade d'Akébé e o USM ("6 clubs accumulated 3 forfeits and were disqualified, with all their results being annulled")
- anulado — FC 105 Wongosport (1996-09-15): Wongosport forfait; all results annulled; desclassificado com três W.O. e todos os resultados anulados, como o Aigles Verts, o Anges ABC, o Ndzimba FC, o Stade d'Akébé e o USM ("6 clubs accumulated 3 forfeits and were disqualified, with all their results being annulled")

### 1997

- As Wikipédias (en, fr e pt) dão o FC 105 campeão (a fr e a pt contam 11 títulos do FC 105); a lista da RSSSF diz "championship abandoned" e não conta o título: sem campeão (decisão do Guilherme, 23/12, opção A).
- liga de 5 clubes abandonada após 9 rodadas ("League ... abandoned after 9 rounds of matches"; a lista da RSSSF: "championship abandoned"): sem campeão; a ordem dos três primeiros na interrupção é a da página (ela definiu as vagas na CAF)
- só a 1ª rodada

### 1998

- jogos incompletos (só os resultados que a página traz)
- a página só traz parte dos jogos (rodadas 6, 7, 9, 11, 12, 13, 15 a 17 e um jogo da 27ª) e o 1º e o 2º da tabela final (FC 105 e Ndzimba FC); o Anges ABC e o Mbilinga caíram ("probably as punishment")
- decidido fora de campo — Aigles de Bélinga Mangasport (1998-04-11): awarded 0-3; data entre 11/04/1998 e 12/04/1998 (a página dá só o intervalo)

### 1999

- O Pétrosport, 1º na interrupção, fica em 2º: o título foi para o FC 105 ("Champions, because Petrosport dns"; a lista da RSSSF e a Wikipédia dão o FC 105). Na tabela da página, o USM tem 1 ponto a mais e o Ndzimba FC 1 a menos que as vitórias e os empates (ficam no ajuste).
- jogos incompletos (só os resultados que a página traz)
- liga interrompida em setembro por falta de dinheiro; o Pétrosport, 1º, não continuou ("Champions, because Petrosport dns") e o título foi para o FC 105, 2º; a classificação é a tabela na interrupção, com o campeão em cima
- W.O./pontos para o visitante — Stade d'Akébé Munadji 76 (1999-05-09): lt; by 2 goals
- decidido fora de campo — AS Scolaire 0-3 TP Akwembé (1999-05-09): awarded; originally, 2-1
- W.O./pontos para o mandante — Pétrosport Aigles Verts (1999-05-09): bt; by 3 goals
- W.O./pontos para o visitante — Aigles Verts FC 105 (1999-05-16): lt

### 2000

- jogos incompletos (só os resultados que a página traz)
- liga parada no meio, em 11 de julho, por decisão do ministro dos Esportes; o Mangasport, 1º, ficou com o título ("Mangasport were awarded the 2000 title"); a tabela da página (14 rodadas) só traz o saldo de gols; o AS Scolaire, rebaixado, foi readmitido ("later readmitted after renewed government interference")

### 2001

- A tabela do jornal (a classificação) não fecha com os jogos da página em 10 clubes, quase todos por 1 a 5 gols, e nem consigo mesma ("2 more wins than losses; 6 more goals scored than conceded"). A tabela da RSSSF dos resultados conhecidos e deduzidos fecha com os jogos menos em 4 clubes: o Pétrosport e o USM (ela não conta a derrota dada aos dois no jogo entre eles, que a própria página deduz da tabela: "table suggests awarded 0-2 against both"), o AS Scolaire (1 gol pró e 1 contra) e o Stade Mbombey (3 gols contra). Sem terceira fonte para os placares.
- temporada de novembro de 2000 a 2001; a classificação é a tabela do jornal ("Table given by paper"); a RSSSF dá também a tabela dos resultados conhecidos e deduzidos ("Table based on known and inferred results")
- tabela publicada x jogos — gab01:22: US Bitam tabela [30, 16, 7, 7, 46, 20] jogos [30, 16, 7, 7, 47, 21] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gab01:22: AO Evizo tabela [30, 14, 12, 4, 50, 30] jogos [30, 14, 12, 4, 51, 29] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gab01:22: Munadji 76 tabela [30, 14, 7, 9, 45, 37] jogos [30, 14, 7, 9, 40, 36] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gab01:22: Pétrosport tabela [30, 12, 5, 13, 41, 41] jogos [30, 12, 5, 13, 38, 39] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gab01:22: Cercle Mbéri Sportif tabela [30, 11, 6, 13, 34, 58] jogos [29, 10, 5, 14, 33, 60] — faltam 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — gab01:22: Stade d'Akébé tabela [30, 9, 8, 13, 43, 44] jogos [30, 9, 8, 13, 43, 41] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gab01:22: O'Mbilia Nzami tabela [29, 7, 12, 10, 28, 27] jogos [29, 6, 12, 11, 25, 25] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gab01:22: AS Scolaire tabela [30, 8, 5, 17, 28, 43] jogos [29, 8, 5, 16, 27, 39] — faltam 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — gab01:22: Stade Mbombey tabela [30, 8, 3, 19, 27, 51] jogos [29, 7, 3, 19, 21, 50] — faltam 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — gab01:22: Ndzimba FC tabela [30, 6, 5, 19, 21, 54] jogos [29, 5, 5, 19, 20, 53] — faltam 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — gab01:467: Pétrosport tabela [29, 12, 5, 12, 38, 39] jogos [30, 12, 5, 13, 38, 39] — sobram 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — gab01:467: O'Mbilia Nzami tabela [28, 7, 12, 9, 28, 25] jogos [29, 6, 12, 11, 25, 25] — sobram 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — gab01:467: AS Scolaire tabela [29, 8, 5, 16, 28, 40] jogos [29, 8, 5, 16, 27, 39] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gab01:467: Stade Mbombey tabela [29, 7, 3, 19, 21, 53] jogos [29, 7, 3, 19, 21, 50] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- decidido fora de campo — TP Akwembé US Bitam (2000-11-25): abandoned at 0-0 in 73', awarded 3-0; data entre 25/11/2000 e 26/11/2000 (a página dá só o intervalo)
- W.O./pontos para o mandante — Munadji 76 AS Scolaire (s/d): bt; inferred
- decidido fora de campo — Munadji 76 Aigles Verts (2000-12-06): Aigles Verts abandoned, awarded 3-0
- W.O./pontos para o mandante — Stade Mbombey AS Scolaire (s/d): bt; inferred
- W.O./pontos para o mandante — Pétrosport AS Scolaire (s/d): bt; inferred
- decidido fora de campo — Mangasport Stade Mbombey (2001-01-24): originally 2-3; awarded 3-0 to Mangasport
- W.O./pontos para o mandante — Stade Mbombey Ndzimba FC (s/d): bt; inferred
- decidido fora de campo — O'Mbilia Nzami Pétrosport (2001-02-03): awarded 0-2 against both; table suggests; data entre 03/02/2001 e 04/02/2001 (a página dá só o intervalo)
- decidido fora de campo — AS Scolaire Cercle Mbéri Sportif (2001-06-17): awarded 0-3; originally 0-1
- decidido fora de campo — TP Akwembé Stade Mbombey (2001-02-10): abandoned at 2-0 in 71'; awarded 3-0 to Akwembé
- decidido fora de campo — FC 105 US Bitam (s/d): in July; awarded 0-3; FC 105 dns
- decidido fora de campo — TP Akwembé Aigles Verts (s/d): in July; awarded 3-0; Aigles Verts dns
- decidido fora de campo — AS Scolaire Stade Mbombey (s/d): in July; awarded 3-0; Stade Mbombey dns
- decidido fora de campo — Stade Mbombey O'Mbilia Nzami (2001-05-13): abandoned at 0-1 in 75' following attack on referee
- W.O./pontos para o mandante — Munadji 76 Stade d'Akébé (s/d): bt
- decidido fora de campo — AS Scolaire O'Mbilia Nzami (s/d): in July; awarded 0-3; AS Scolaire dns
- decidido fora de campo — Mangasport FC 105 (2001-07-10): awarded 3-0; FC 105 dns; decision-Jul 27
- decidido fora de campo — Pétrosport Stade Mbombey (2001-07-15): awarded 3-0
- decidido fora de campo — Aigles de Bélinga TP Akwembé (2001-07-19): awarded 0-3; Aigles Bélinga forfait
- decidido fora de campo — Cercle Mbéri Sportif Stade Mbombey (2001-07-19): awarded 3-0; Stade Mbombey forfait
- decidido fora de campo — Stade Mbombey Wongosport (2001-07-26): Stade Mbombey dns; awarded 0-3
- abandonado/suspenso, sem valer — O'Mbilia Nzami Cercle Mbéri Sportif (2001-07-26): 0-0; referee abd at 43' because missing police
- decidido fora de campo — Stade Mbombey TP Akwembé (2001-08-05): Stade Mbombey dns; awarded 0-3

### 2002

- Divergências que ficam (sem terceira fonte): a tabela conta um jogo a mais do US Bitam (derrota por 1-2) e do JS Libreville (vitória por 2-1), o 2º jogo entre os dois, que a página não traz (só o 1-1 da rodada 4); o AO Evizo e o Aigles de Bélinga têm 2 gols pró e 2 contra de diferença cada um, em jogos diferentes.
- tabela publicada x jogos — gab02:17: US Bitam tabela [25, 10, 7, 8, 24, 22] jogos [24, 10, 7, 7, 23, 20] — faltam 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — gab02:17: JS Libreville tabela [26, 7, 9, 10, 31, 42] jogos [25, 6, 9, 10, 29, 41] — faltam 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — gab02:17: AO Evizo tabela [26, 6, 8, 12, 26, 30] jogos [26, 6, 8, 12, 28, 32] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — gab02:17: Aigles de Bélinga tabela [24, 2, 9, 13, 17, 46] jogos [24, 2, 9, 13, 15, 44] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- corrigido — Pétrosport x O'Mbilia Nzami (2002-02-24): vitória de 3-0 dada ao USM e depois revogada ("temporarily awarded 0-3, revoked"): vale o 0-0 de campo, como na tabela
- decidido fora de campo — Wongosport O'Mbilia Nzami (2002-02-10): awarded 0-3; originally 1-1
- abandonado/suspenso, sem valer — TP Akwembé Pétrosport (2002-04-03): abandoned at 2-0 in 75' due to rain
- não jogado — Mangasport Stade d'Akébé (2002-04-17): annulled due to referee mistake; originally 1-0
- não jogado — Mangasport Stade d'Akébé (2002-08-07): Stade d Akébé dns
- decidido fora de campo — FC 105 Mangasport (2002-05-08): awarded 3-0, Mangasport dns
- não jogado — AO Evizo Wongosport (2002-06-02): Wongosport dns due transportations problems
- não jogado — Munadji 76 Stade d'Akébé (2002-06-16): referees dns
- decidido fora de campo — AS Scolaire Aigles de Bélinga (2002-06-30): awarded 3-0, originally 2-2
- decidido fora de campo — O'Mbilia Nzami Munadji 76 (2002-07-27): awarded 3-0; originally 0-1; Munadji fielded suspended player
- não jogado — US Bitam Aigles de Bélinga (2002-08-04): Aigles Bélinga dns
- não jogado — Aigles de Bélinga FC 105 (2002-08-11): Aigles Bélinga dns

### 2003

- O título primeiro não foi dado (o Bitam ganharia no saldo de gols): o jogo US Bitam x JS Libreville de 13/9 foi comprado, e dirigentes do FC 105 tentaram subornar o árbitro do jogo com o TP Akwembé; "following pressure of CAF, the title was awarded to US Bitam after all". Fica o US Bitam campeão (decisão do Guilherme, 23/12, opção A; a lista da RSSSF e a Wikipédia também).
- decidido fora de campo — US Bitam O'Mbilia Nzami (2003-07-20): awarded 3-0; USM forfeited
- decidido fora de campo — Mangasport Pétrosport (2003-07-20): awarded 3-0; Pétrosport forfeited

### 2004

- Liga parada depois da 15ª rodada para começar mais cedo a temporada seguinte ("championship stopped after 15th round, in order to have the 2004/05 championship started earlier"); o Mangasport, 1º, ficou com o título.
- decidido fora de campo — O'Mbilia Nzami Sogéa FC (2004-03-14): awarded 3-0; originally 0-1
- decidido fora de campo — US Bitam Delta Téléstar (2004-07-14): awarded 3-0; originally 0-0; Téléstar fielded ineligible player
- decidido fora de campo — TP Akwembé Munadji 76 (2004-07-25): awarded 3-0; originally 1-2; Munadji 76 fielded ineligible player
- decidido fora de campo — US Bitam FC 105 (2004-11-07): awarded 0-3; Bitam dns in protest to abandonment of championsip
- decidido fora de campo — Munadji 76 Cercle Mbéri Sportif (2004-11-07): awarded 3-0; CMS dns

### 2005

- corrigido — Delta Téléstar x Missile FC (2005-04-02): jogo mandado repetir ("match to replay"); vale a repetição, 2-3 (a tabela do grupo conta 12 jogos de cada clube)
- decidido fora de campo — Sogéa FC Munadji 76 (2005-02-20): awarded 3-0; Munajdi 76 dns
- decidido fora de campo — O'Mbilia Nzami Cercle Mbéri Sportif (2005-02-20): awarded 0-3; USM dns
- anulado — Delta Téléstar 1-0 Missile FC (2005-04-02): match to replay
- decidido fora de campo — Mangasport Cercle Mbéri Sportif (2005-07-06): awarded 0-3
- decidido fora de campo — Wongosport JS Libreville (2005-04-09): awarded 0-3; originally 3-0
- decidido fora de campo — TP Akwembé Delta Téléstar (2005-07-06): awarded 0-3
- decidido fora de campo — Stade Mandji Stade d'Akébé (2005-07-03): awarded 0-3; originally 1-0

### 2006

- Divergências que ficam (sem terceira fonte): a página traz um jogo a mais do Stade Mandji (as derrotas por 0-1 para o Delta Téléstar e para o US Oyem) e um a menos do Sogéa FC (os dois jogos com o Wongosport vêm sem resultado, "---") do que a tabela conta; a diferença dos dois é uma derrota por 0-1.
- tabela publicada x jogos — gab06:17: Stade Mandji tabela [25, 12, 6, 7, 31, 26] jogos [26, 12, 6, 8, 31, 27] — sobram 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — gab06:17: Sogéa FC tabela [25, 8, 4, 13, 23, 31] jogos [24, 8, 4, 12, 23, 30] — faltam 1 jogo(s) do clube na fonte dos jogos
- corrigido — Franceville FC x Munadji 76 (2006-07-23): W.O. do Munadji 76 ("awarded 3-0; Munadji 76 dns"): a tabela conta a vitória de 3-0 do Franceville
- decidido fora de campo — US Bitam JS Libreville (2006-03-26): awarded 3-0; JS Libreville abd at 2-0
- decidido fora de campo — US Oyem FC 105 (2006-06-25): awarded 0-3; originally 1-0; US Oyem fielded ineligible player
- decidido fora de campo — Franceville FC Munadji 76 (2006-07-23): awarded 3-0; Munadji 76 dns

### 2006/07

- decidido fora de campo — Wongosport Mangasport (2006-11-26): awarded 0-3; originally 0-0
- abandonado/suspenso, sem valer — O'Mbilia Nzami Mangasport (2006-12-10): rained off
- não jogado — Franceville FC Delta Téléstar (2006-12-10): 1-0 result annulled result annulled due to technical error by referee: Franceville
- decidido fora de campo — Franceville FC Delta Téléstar (s/d): awarded 0-3, Franceville dns for replay
- decidido fora de campo — O'Mbilia Nzami Delta Téléstar (2007-04-11): awarded 0-3; originally 2-1
- não jogado — US Bitam Wongosport (2007-04-11): awarded of 3-0 due to Wongosport not showing revoked and replayed
- abandonado/suspenso, sem valer — Missile FC FC 105 (2007-07-21): abandoned at 0-1 due to light failure
- abandonado/suspenso, sem valer — US Oyem Cercle Mbéri Sportif (2007-07-22): abandoned at 1-1 in 33', CMS walked off
- abandonado/suspenso, sem valer — Cercle Mbéri Sportif AS Mitzic (2007-07-25): abandoned at 1-0, Mitzic walked off
- W.O./pontos para o mandante — FC 105 Franceville FC (2007-08-01): bt; 2-1?

### 2007/08

- decidido fora de campo — US Oyem Cercle Mbéri Sportif (2007-12-09): awarded 0-3; originally 1-1
- decidido fora de campo — US Bitam Wongosport (2008-05-10): awarded 3-0, Wongosport dns
- decidido fora de campo — Wongosport Stade Mandji (2008-07-06): awarded 3-0, Stade Mandji dns

### 2008/09

- corrigido — Mangasport x AS Commerçants de Mounana (2008-12-21): derrota de 0-3 dada pela LINAF em 24/02/2009 (jogador estrangeiro irregular); a FEGAFOOT revogou em 12/05, mas a LINAF não reconheceu ("award of 0-3 revoked"): a tabela final da LINAF, a da lista de campeões (Stade Mandji campeão), conta a derrota
- corrigido — Mangasport x O'Mbilia Nzami (2008-12-24): derrota de 0-3 dada pela LINAF em 24/02/2009 (jogador estrangeiro irregular); a FEGAFOOT revogou em 12/05, mas a LINAF não reconheceu ("award of 0-3 revoked"): a tabela final da LINAF, a da lista de campeões (Stade Mandji campeão), conta a derrota
- corrigido — US Oyem x Mangasport (2009-01-10): derrota de 0-3 dada pela LINAF em 24/02/2009 (jogador estrangeiro irregular); a FEGAFOOT revogou em 12/05, mas a LINAF não reconheceu ("award of 0-3 revoked"): a tabela final da LINAF, a da lista de campeões (Stade Mandji campeão), conta a derrota
- corrigido — Stade Mandji x Mangasport (2009-01-17): derrota de 0-3 dada pela LINAF em 24/02/2009 (jogador estrangeiro irregular); a FEGAFOOT revogou em 12/05, mas a LINAF não reconheceu ("award of 0-3 revoked"): a tabela final da LINAF, a da lista de campeões (Stade Mandji campeão), conta a derrota
- corrigido — Delta Téléstar x Mangasport (2009-02-04): derrota de 0-3 dada pela LINAF em 24/02/2009 (jogador estrangeiro irregular); a FEGAFOOT revogou em 12/05, mas a LINAF não reconheceu ("award of 0-3 revoked"): a tabela final da LINAF, a da lista de campeões (Stade Mandji campeão), conta a derrota
- tabela gab09:323 fora da conferência: tabela da FEGAFOOT, invalidada ("Final Table (FEGAFOOT - invalidated)"), sem as derrotas dadas ao Mangasport: fecha com os placares de campo
- decidido fora de campo — Delta Téléstar US Oyem (2008-12-20): awarded 0-3; originally 1-1, Téléstars fielded ineligible player
- decidido fora de campo — Mangasport 2-1 AS Commerçants de Mounana (2008-12-21): award of 0-3 revoked
- decidido fora de campo — Mangasport 1-1 O'Mbilia Nzami (2008-12-24): award of 0-3 revoked
- não jogado — Delta Téléstar US Bitam (2008-12-28): annulled due to technical error by referee, originally 1-1
- decidido fora de campo — US Oyem 1-0 Mangasport (2009-01-10): award of 3-0 revoked
- decidido fora de campo — US Bitam FC 105 (2009-01-10): awarded 3-0; abandoned at 0-0, FC 105 walked off
- decidido fora de campo — Stade Mandji 1-0 Mangasport (2009-01-17): award of 3-0 revoked
- decidido fora de campo — Delta Téléstar 0-3 Mangasport (2009-02-04): award of 3-0 revoked
- abandonado/suspenso, sem valer — Cercle Mbéri Sportif FC 105 (2009-03-01): abandoned at 2-1 in 42' due to rain
- decidido fora de campo — AS Pélican Delta Téléstar (2009-03-07): awarded 3-0; originally 0-1; Téléstars fielded ineligible players
- decidido fora de campo — AS Commerçants de Mounana Sogéa FC (2009-04-01): awarded 3-0; originally 0-1, Sogéa fielded four foreign players
- decidido fora de campo — Sogéa FC US Oyem (2009-03-29): awarded 0-3; originally 2-1, Sogéa fielded four foreign players

### 2009/10

- jogos incompletos (a página não traz o placar de 26 jogos das rodadas 14 a 20)
- decidido fora de campo — Stade Nynois Sogéa FC (2009-12-06): awarded 0-3; originally 1-1
- decidido fora de campo — O'Mbilia Nzami Stade Nynois (2009-12-12): awarded 3-0; originally 0-0; data entre 12/12/2009 e 13/12/2009 (a página dá só o intervalo)
- decidido fora de campo — AS Commerçants de Mounana Variété Athletic Club (2009-12-19): awarded 0-3; originally 0-1
- decidido fora de campo — US Oyem Stade Nynois (2010-02-12): awarded 3-0; Stade Nynois dns; data entre 12/02/2010 e 14/02/2010 (a página dá só o intervalo)
- W.O./pontos para o mandante — Cercle Mbéri Sportif Delta Téléstar (2010-03-05): bt; data entre 05/03/2010 e 07/03/2010 (a página dá só o intervalo)
- W.O./pontos para o mandante — US Bitam O'Mbilia Nzami (2010-03-05): bt; data entre 05/03/2010 e 07/03/2010 (a página dá só o intervalo)
- W.O./pontos para o mandante — Sogéa FC Stade Nynois (2010-03-05): bt; data entre 05/03/2010 e 07/03/2010 (a página dá só o intervalo)
- W.O./pontos para o mandante — Missile FC Variété Athletic Club (2010-03-05): bt; data entre 05/03/2010 e 07/03/2010 (a página dá só o intervalo)
- W.O./pontos para o visitante — FC 105 US Bitam (s/d): lt
- W.O./pontos para o visitante — Stade Nynois Delta Téléstar (2010-03-26): lt; data entre 26/03/2010 e 28/03/2010 (a página dá só o intervalo)
- W.O./pontos para o mandante — US Bitam AS Pélican (2010-03-26): bt; data entre 26/03/2010 e 28/03/2010 (a página dá só o intervalo)
- W.O./pontos para o mandante — Missile FC Sogéa FC (2010-03-26): bt; data entre 26/03/2010 e 28/03/2010 (a página dá só o intervalo)
- W.O./pontos para o mandante — Missile FC Stade Nynois (2010-04-11): bt; data incerta
- W.O./pontos para o mandante — Delta Téléstar FC 105 (2010-04-25): bt
- W.O./pontos para o mandante — Missile FC Cercle Mbéri Sportif (2010-04-26): bt
- W.O./pontos para o mandante — O'Mbilia Nzami Delta Téléstar (2010-05-01): bt; data entre 01/05/2010 e 02/05/2010 (a página dá só o intervalo)

### 2010/11

- a página só traz a tabela final com o saldo de gols ("Reported Final Table") e a tabela com nove jogos por fazer; duas derrotas a mais que vitórias ("presumably one match awarded loss to both clubs")

### 2011/12

- sem ocorrências

### 2012/13

- abandonado/suspenso, sem valer — AS Pélican Mangasport (2012-11-03): abandoned at 0-0 in 2nd half due to bad weather
- abandonado/suspenso, sem valer — O'Mbilia Nzami Missile FC (2013-02-16): abandoned in 49' due to rain

### 2013/14

- ogol: 42 jogos casados (edição 66795 do ogol, 42 jogos)
- decidido fora de campo — US Bitam Mangasport (2013-12-23): awarded a 0-0 loss against both clubs; originally 0-0
- decidido fora de campo — Cercle Mbéri Sportif CF Mounana (2013-12-24): awarded 3-0; originally 0-1
- decidido fora de campo — AC Bongoville Missile FC (2014-05-15): awarded 0-3
- decidido fora de campo — Sogéa FC AC Bongoville (2014-05-18): awarded 3-0
- decidido fora de campo — AC Bongoville Océan Club (2014-05-25): awarded 0-3

### 2015

- decidido fora de campo — POG FC AS Solidarité (2015-07-19): awarded 3-0, originally 1-2
- decidido fora de campo — O'Mbilia Nzami AS Solidarité (2015-07-26): awarded 3-0, Solidarité forfeited

### 2015/16

- decidido fora de campo — Nguen'Asuku FC Stade Migovéen (2015-11-28): awarded 3-0
- decidido fora de campo — Stade Migovéen Akanda FC (2015-12-05): awarded 0-3
- decidido fora de campo — Stade Mandji POG FC (2016-02-13): awarded 0-3, originally 2-0

### 2016/17

- O ogol traz 38 jogos, de fevereiro a julho de 2017, com a data 4 a 18 dias diferente da RSSSF (rodadas inteiras deslocadas); fica a da RSSSF. Os jogos são casados pelo par de clubes com o mesmo mando, que só se repete uma vez na temporada.
- ogol: 156 jogos casados (edição 125925 do ogol, 156 jogos)
- corrigido — Port-Gentil FC x US Bitam (2017-06-10): W.O. do 2º turno do Port-Gentil FC, anulado com a exclusão do clube ("annulled"; a tabela final não o conta)
- data diferente no ogol — Akanda FC x Adouma FC: RSSSF 2017-03-01, ogol 2017-02-18; fica a da RSSSF
- data diferente no ogol — Cercle Mbéri Sportif x CF Mounana: RSSSF 2017-03-01, ogol 2017-02-18; fica a da RSSSF
- data diferente no ogol — Olympique de Mandji x CF Mounana: RSSSF 2017-03-22, ogol 2017-03-11; fica a da RSSSF
- data diferente no ogol — CF Mounana x Stade Migovéen: RSSSF 2017-03-29, ogol 2017-03-18; fica a da RSSSF
- data diferente no ogol — CF Mounana x Lozo Sport: RSSSF 2017-04-26, ogol 2017-04-15; fica a da RSSSF
- data diferente no ogol — Lozo Sport x AS Pélican: RSSSF 2017-04-18, ogol 2017-04-22; fica a da RSSSF
- data diferente no ogol — US Bitam x Akanda FC: RSSSF 2017-04-22, ogol 2017-04-29; fica a da RSSSF
- data diferente no ogol — Stade Mandji x Adouma FC: RSSSF 2017-04-22, ogol 2017-04-29; fica a da RSSSF
- data diferente no ogol — Lozo Sport x FC 105: RSSSF 2017-04-22, ogol 2017-04-29; fica a da RSSSF
- data diferente no ogol — AS Pélican x Olympique de Mandji: RSSSF 2017-04-22, ogol 2017-04-29; fica a da RSSSF
- data diferente no ogol — Cercle Mbéri Sportif x Missile FC: RSSSF 2017-04-22, ogol 2017-04-29; fica a da RSSSF
- data diferente no ogol — Mangasport x Stade Migovéen: RSSSF 2017-04-23, ogol 2017-04-29; fica a da RSSSF
- data diferente no ogol — Adouma FC x US Bitam: RSSSF 2017-04-29, ogol 2017-05-06; fica a da RSSSF
- data diferente no ogol — Akanda FC x CF Mounana: RSSSF 2017-04-29, ogol 2017-05-06; fica a da RSSSF
- data diferente no ogol — Stade Migovéen x Stade Mandji: RSSSF 2017-04-29, ogol 2017-05-06; fica a da RSSSF
- data diferente no ogol — Missile FC x Lozo Sport: RSSSF 2017-04-29, ogol 2017-05-06; fica a da RSSSF
- data diferente no ogol — AS Pélican x Cercle Mbéri Sportif: RSSSF 2017-04-30, ogol 2017-05-06; fica a da RSSSF
- data diferente no ogol — FC 105 x Mangasport: RSSSF 2017-05-10, ogol 2017-05-06; fica a da RSSSF
- data diferente no ogol — Olympique de Mandji x US Bitam: RSSSF 2017-05-02, ogol 2017-05-13; fica a da RSSSF
- data diferente no ogol — Mangasport x Lozo Sport: RSSSF 2017-05-02, ogol 2017-05-13; fica a da RSSSF
- data diferente no ogol — Missile FC x Stade Migovéen: RSSSF 2017-05-02, ogol 2017-05-13; fica a da RSSSF
- data diferente no ogol — Stade Mandji x Cercle Mbéri Sportif: RSSSF 2017-05-03, ogol 2017-05-13; fica a da RSSSF
- data diferente no ogol — Adouma FC x AS Pélican: RSSSF 2017-05-03, ogol 2017-05-13; fica a da RSSSF
- data diferente no ogol — FC 105 x CF Mounana: RSSSF 2017-05-19, ogol 2017-05-13; fica a da RSSSF
- data diferente no ogol — US Bitam x FC 105: RSSSF 2017-05-06, ogol 2017-05-20; fica a da RSSSF
- data diferente no ogol — Lozo Sport x Adouma FC: RSSSF 2017-05-06, ogol 2017-05-20; fica a da RSSSF
- data diferente no ogol — Cercle Mbéri Sportif x Stade Migovéen: RSSSF 2017-05-06, ogol 2017-05-20; fica a da RSSSF
- data diferente no ogol — Stade Mandji x CF Mounana: RSSSF 2017-05-06, ogol 2017-05-20; fica a da RSSSF
- data diferente no ogol — Akanda FC x Missile FC: RSSSF 2017-05-07, ogol 2017-05-20; fica a da RSSSF
- data diferente no ogol — Olympique de Mandji x Mangasport: RSSSF 2017-05-07, ogol 2017-05-20; fica a da RSSSF
- data diferente no ogol — CF Mounana x Cercle Mbéri Sportif: RSSSF 2017-06-28, ogol 2017-06-13; fica a da RSSSF
- data diferente no ogol — CF Mounana x Missile FC: RSSSF 2017-07-05, ogol 2017-06-17; fica a da RSSSF
- data diferente no ogol — Lozo Sport x Stade Migovéen: RSSSF 2017-06-25, ogol 2017-06-21; fica a da RSSSF
- data diferente no ogol — Missile FC x Adouma FC: RSSSF 2017-06-25, ogol 2017-06-21; fica a da RSSSF
- data diferente no ogol — CF Mounana x Olympique de Mandji: RSSSF 2017-07-16, ogol 2017-07-01; fica a da RSSSF
- data diferente no ogol — Stade Migovéen x CF Mounana: RSSSF 2017-07-19, ogol 2017-07-08; fica a da RSSSF
- data diferente no ogol — Mangasport x CF Mounana: RSSSF 2017-07-22, ogol 2017-07-16; fica a da RSSSF
- data diferente no ogol — Olympique de Mandji x Stade Migovéen: RSSSF 2017-07-22, ogol 2017-07-16; fica a da RSSSF
- decidido fora de campo — Mangasport Adouma FC (2016-12-29): awarded 3-0, Adouma forfeited
- decidido fora de campo — Stade Mandji Akanda FC (2016-12-29): awarded 0-3, Stade Mandji forfeited
- decidido fora de campo — Stade Migovéen Port-Gentil FC (2017-02-19): awarded 3-0, Port-Gentil forfeited
- decidido fora de campo — Olympique de Mandji FC 105 (2017-02-19): awarded 0-3, Olympique forfeited
- decidido fora de campo — Port-Gentil FC Stade Mandji (2017-02-25): awarded 0-3, Port-Gentil forfeited
- decidido fora de campo — Stade Mandji Olympique de Mandji (2017-03-04): awarded 3-0, Olympique forfeited
- anulado — Mangasport 4-0 Port-Gentil FC (2017-04-15): annulled
- anulado — Port-Gentil FC 0-2 Cercle Mbéri Sportif (2017-04-18): annulled
- anulado — CF Mounana 6-1 Port-Gentil FC (2017-04-23): annulled
- anulado — Port-Gentil FC 0-0 Olympique de Mandji (2017-04-29): annulled
- anulado — Port-Gentil FC 0-1 Akanda FC (2017-05-02): annulled
- anulado — AS Pélican 2-1 Port-Gentil FC (2017-05-06): annulled
- anulado — Port-Gentil FC US Bitam (2017-06-10): awarded 0-3, Port-Gentil forfeited; annulled
- não jogado — Port-Gentil FC Stade Migovéen (2017-06-14)
- não jogado — Stade Mandji Port-Gentil FC (2017-06-17)
- não jogado — Port-Gentil FC FC 105 (2017-06-25)
- não jogado — Adouma FC Port-Gentil FC (2017-07-01)
- não jogado — Port-Gentil FC Lozo Sport (2017-07-08)
- não jogado — Missile FC Port-Gentil FC (2017-07-16)

### 2018

- ogol: 74 jogos casados (edição 129140 do ogol, 74 jogos)
- decidido fora de campo — Nguen'Asuku FC Adouma FC (2018-03-21): awarded 3-0, Adouma forfeited
- não jogado — Adouma FC Mangasport (2018-06-19)
- não jogado — Missile FC Cercle Mbéri Sportif (2018-06-19)
- não jogado — Nguen'Asuku FC Stade Migovéen (2018-06-19)
- não jogado — US Bitam Olympique de Mandji (2018-06-19)
- não jogado — Akanda FC Oyem AC (2018-06-20)
- não jogado — Lozo Sport AS Pélican (2018-06-20)
- não jogado — Stade Mandji CF Mounana (2018-06-20)

### 2019

- O ogol dá 1-9 no Stade Mandji x US Bitam de 25/5 (a RSSSF: 1-0; a tabela da fase final fecha com o 1-0).
- ogol: 15 jogos casados (edição 141454 do ogol, 15 jogos)
- placar diferente no ogol — Stade Mandji x US Bitam (2019-05-25): RSSSF 1-0, ogol 1-9; fica o da RSSSF
- decidido fora de campo — Stade Mandji Olympique de Mandji (2019-04-10): awarded 3-0; Olympique forfeited
- decidido fora de campo — AS Dikaki Lozo Sport (2019-04-20): awarded 3-0; abandoned at 2-1 in 65', Lozo walked off

### 2020

- liga parada pela Covid-19 e abandonada em 9 de julho ("league suspended due to Covid-19 pandemic and abandoned on Jul 9"), na 1ª fase em dois grupos; a fase final não foi jogada: sem campeão; a classificação são as tabelas dos grupos na interrupção
- ogol: 42 jogos casados (edição 150133 do ogol, 48 jogos)

### 2022

- ogol: 99 jogos casados (edição 175708 do ogol, 99 jogos)

### 2022/23

- liga suspensa em 13 de maio de 2023 ("league suspended as of May 13"; a lista da RSSSF: "championship abandoned"): sem campeão; a classificação é a tabela na suspensão
- decidido fora de campo — Stade Mandji FC 105 (2023-02-22): awarded 3-0; originally 1-1, FC 105 fielded suspended player
- abandonado/suspenso, sem valer — AS Dikaki Missile FC (2023-04-22): abandoned due to bad weather

### 2024/25

- O ogol traz 3 placares diferentes da RSSSF (Stade Mandji x US Bitam: 2-0, a RSSSF 3-1; Bouenguidi x Vautour Club e US Bitam x AS Pélican: 0-0, a RSSSF 0-1 e 1-0); fica o da RSSSF, com que a tabela final fecha.
- ogol: 156 jogos casados (edição 192803 do ogol, 156 jogos)
- placar diferente no ogol — Stade Mandji x US Bitam (2024-11-30): RSSSF 3-1, ogol 2-0; fica o da RSSSF
- placar diferente no ogol — Bouenguidi Sport x Vautour Club Mangoungou (2025-01-04): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — US Bitam x AS Pélican (2025-01-19): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- decidido fora de campo — US Bitam US Oyem (2024-11-23): awarded 3-0, originally 2-1
- decidido fora de campo — CS Bendjé Vautour Club Mangoungou (2024-11-23): awarded 0-3, originally 1-2
- decidido fora de campo — FC 105 Lozo Sport (2024-11-23): awarded 3-0, Lozo dns
- decidido fora de campo — AS Dikaki CF Mounana (2024-11-26): awarded 3-0, Mounana dns
- decidido fora de campo — Lozo Sport Vautour Club Mangoungou (2025-01-11): awarded 0-3; abandoned at 0-1 in 87', Lozo Sport walked off

### 2026

- O ogol junta o Oyem AC e o US Oyem num clube só ("US Oyem", com o mesmo código, 54239, nos jogos dos dois): os jogos do Oyem AC casam pelo outro nome (outras_fontes.OUTRO_NOME). Na última rodada (4/7) o ogol traz 4 placares diferentes da RSSSF (três 0-0 e um 1-1); fica o da RSSSF, com que a tabela final fecha.
- ogol: 181 jogos casados (edição 217946 do ogol, 182 jogos)
- placar diferente no ogol — Stade Mandji x Mangasport (2026-07-04): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Vautour Club Mangoungou x FC 105 (2026-07-04): RSSSF 3-1, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — Ogooué FC x US Bitam (2026-07-04): RSSSF 1-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Bouenguidi Sport x AS Pélican (2026-07-04): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- decidido fora de campo — Stade Migovéen Mangasport (2026-03-07): awarded 3-0, originally 0-1, Mangasport fielded 5 ineligible players
- decidido fora de campo — Ogooué FC AS Pélican (2026-03-14): awarded 0-3; originally 3-0, Ogooué fielded numerous ineligible players
- decidido fora de campo — US Bitam Stade Mandji (2026-03-28): awarded 0-3, originally 0-0
- decidido fora de campo — Stade Migovéen US Bitam (2026-04-01): awarded 3-0; originally 0-2
- decidido fora de campo — US Bitam Mangasport (2026-04-04): awarded 0-3; Bitam had only 8 eligible players
- decidido fora de campo — FC 105 US Bitam (2026-04-12): awarded 3-0; originally 1-3
- decidido fora de campo — AS Dikaki US Oyem (2026-04-12): awarded 0-3; originally 2-2
- abandonado/suspenso, sem valer — Mangasport Ogooué FC (2026-04-25): abandoned at 1-0 in first half
- decidido fora de campo — US Bitam AS Pélican (2026-05-02): awarded 0-3; abandoned at 0-2 in 50', US Bitam had insufficiently many players left
- decidido fora de campo — Bouenguidi Sport US Bitam (2026-05-05): awarded 3-0, US Bitam dns
- decidido fora de campo — US Bitam Ogooué FC (2026-05-09): awarded 0-3; abandoned when US Bitam had insufficiently many players left

