# Campeonato Haitiano (Coupe Vincent e Championnat National) — coleta de dados

Gerado por `python coleta/hai-1/importar.py`. Pacote em `data/coleta/hai-1/pacote/`.

**Edições:** 70, uma por título, como a seção "Championnat National" da lista de campeões da RSSSF (`haitichamp.html`). Escopo decidido em 02/12/2026: a Coupe Vincent (1932/33 a 1971, 18 títulos), o campeonato nacional entre os campeões regionais, como os campeonatos nacionais entre campeões de zona de El Salvador; e o Championnat National de 1987/88 a 2025/26, com os torneios de cada ano (Ouverture, Clôture ou Fermeture, o terceiro turno de 2005/06, o Championnat Spécial de 2024 e 2025) como edições à parte; os torneios abandonados (2019 Clôture, 2020 Ouverture, 2020/21 Clôture) sem campeão. Ficam fora o Championnat de Port-au-Prince (1912-1989, liga da capital), o Trophée des Champions e o Super Huit.

**Edições sem jogos (29) e com jogos incompletos (5):** a Coupe Vincent (só o campeão), os anos sem página e os que a página só tem as tabelas; até 1997 a página traz só parte dos jogos.

**Fontes:** RSSSF (`data/coleta/hai-1/rsssf/`); o trecho de cada torneio em `coleta/hai-1/edicoes.py` (TORNEIOS). A ESPN não cobre a liga do Haiti.

**Clubes:** nomes e identidades no começo de `coleta/hai-1/clubes_hai.py`. Homônimos com a cidade: Valencia de Léogâne, Ajax des Cayes (Juventus des Cayes, América des Cayes e Racing des Gonaïves são os nomes dos clubes).

**Pontos:** 2 ou 3 por vitória conforme a tabela publicada de cada temporada.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1932/33 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Union des Sociétés Artibonitiennes | lista de campeões da RSSSF (campeão e vice) |
| 1937 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Etoile Haïtienne | lista de campeões da RSSSF (campeão e vice) |
| 1937/38 | 0 | 0 (0) | 0 | 0 | 0 / 0 | AS Capoise | lista de campeões da RSSSF (campeão e vice) |
| 1939 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Violette | lista de campeões da RSSSF (campeão e vice) |
| 1941 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Haïtien | lista de campeões da RSSSF (campeão e vice) |
| 1942 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Excelsior Club | lista de campeões da RSSSF (campeão e vice) |
| 1944 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Haïtien | lista de campeões da RSSSF (campeão e vice) |
| 1945 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Haïtien | lista de campeões da RSSSF (campeão e vice) |
| 1947 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Hatüey Bacardi Club | lista de campeões da RSSSF (campeão e vice) |
| 1949 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Hatüey Bacardi Club | lista de campeões da RSSSF (campeão e vice) |
| 1950 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Excelsior Club | lista de campeões da RSSSF (campeão e vice) |
| 1951/52 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Violette | lista de campeões da RSSSF (campeão e vice) |
| 1954 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Victory | lista de campeões da RSSSF (campeão e vice) |
| 1955/56 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Victory | lista de campeões da RSSSF (campeão e vice) |
| 1960 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Aigle Noir | lista de campeões da RSSSF (campeão e vice) |
| 1962 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Victory | lista de campeões da RSSSF (campeão e vice) |
| 1970 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Victory | lista de campeões da RSSSF (campeão e vice) |
| 1971 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Victory | lista de campeões da RSSSF (campeão e vice) |
| 1987/88 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Aigle Rouge | lista de campeões da RSSSF (campeão e vice) |
| 1988/89 | 9 | 18 (18) | 31 | 1 | 0 / 0 | FICA | lista de campeões da RSSSF (campeão e vice) |
| 1990 | 2 | 2 (2) | 4 | 0 | 0 / 0 | FICA | lista de campeões da RSSSF (campeão e vice) |
| 1992/93 | 14 | 28 (28) | 40 | 0 | 0 / 0 | Tempête | lista de campeões da RSSSF (campeão e vice) |
| 1993/94 | 2 | 2 (2) | 2 | 0 | 0 / 0 | FICA | lista de campeões da RSSSF (campeão e vice) |
| 1994/95 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Violette | lista de campeões da RSSSF (campeão e vice) |
| 1996 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Aigle Noir | lista de campeões da RSSSF (campeão e vice) |
| 1997 | 4 | 4 (4) | 12 | 0 | 0 / 0 | AS Capoise | lista de campeões da RSSSF (campeão e vice) |
| 1998 | 0 | 0 (0) | 0 | 0 | 0 / 0 | FICA | lista de campeões da RSSSF (campeão e vice) |
| 1999 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Violette | RSSSF (haiti99) |
| 2000 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Haïtien | RSSSF (haiti00) |
| 2001 | 16 | 0 (0) | 0 | 0 | 0 / 0 | FICA | RSSSF (haiti01) |
| 2002 Ouverture | 16 | 113 (112) | 195 | 1 | 1 / 0 | Roulado | RSSSF (haiti02) |
| 2002 Clôture | 16 | 122 (120) | 261 | 1 | 1 / 0 | Racing Club Haïtien | RSSSF (haiti02) |
| 2003 Ouverture | 16 | 125 (122) | 203 | 0 | 0 / 1 | Don Bosco | RSSSF (haiti03 + jogos da fase final) |
| 2003 Clôture | 16 | 119 (119) | 209 | 0 | 0 / 1 | Roulado | RSSSF (haiti03) |
| 2004/05 Ouverture | 16 | 120 (120) | 210 | 0 | 1 / 0 | AS Mirebalais | RSSSF (haiti05) |
| 2004/05 Fermeture | 16 | 122 (120) | 253 | 0 | 1 / 0 | Baltimore | RSSSF (haiti05) |
| 2005/06 Ouverture | 16 | 120 (120) | 204 | 16 | 1 / 0 | Baltimore | RSSSF (haiti06) |
| 2005/06 Fermeture | 16 | 120 (120) | 240 | 67 | 0 / 1 | Aigle Noir | RSSSF (haiti06) |
| 2005/06 Troisième phase | 16 | 122 (120) | 232 | 0 | 1 / 0 | Aigle Noir | RSSSF (haiti06) |
| 2007 Ouverture | 16 | 121 (120) | 206 | 0 | 1 / 0 | Baltimore | RSSSF (haiti07) |
| 2007 Fermeture | 16 | 120 (120) | 215 | 119 | 1 / 0 | Cavaly | RSSSF (haiti07) |
| 2008 Ouverture | 14 | 93 (91) | 137 | 129 | 1 / 0 | Tempête | RSSSF (haiti08) |
| 2008 Fermeture | 14 | 91 (91) | 169 | 123 | 1 / 0 | Racing des Gonaïves | RSSSF (haiti08) |
| 2009 Ouverture | 16 | 121 (120) | 204 | 161 | 1 / 0 | Tempête | RSSSF (haiti09) |
| 2009 Clôture | 16 | 122 (120) | 205 | 131 | 1 / 0 | Racing Club Haïtien | RSSSF (haiti09) |
| 2010/11 Ouverture | 16 | 121 (120) | 193 | 111 | 1 / 0 | Tempête | RSSSF (haiti2010) |
| 2010/11 Clôture | 16 | 120 (120) | 231 | 119 | 1 / 0 | Victory | RSSSF (haiti2010) |
| 2011 Ouverture | 15 | 0 (0) | 0 | 0 | 0 / 0 | Baltimore | RSSSF (haiti2011) |
| 2011 Clôture | 15 | 0 (0) | 0 | 0 | 0 / 0 | Tempête | RSSSF (haiti2011) |
| 2012 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Valencia de Léogâne | RSSSF (haiti2012) |
| 2013 | 12 | 195 (192) | 323 | 0 | 3 / 0 | AS Mirebalais | RSSSF (haiti2013 + jogos da fase final) |
| 2014 Ouverture | 16 | 64 (64) | 108 | 0 | 1 / 0 | América des Cayes | RSSSF (haiti2014) |
| 2014 Clôture | 11 | 55 (55) | 115 | 0 | 1 / 0 | Don Bosco | RSSSF (haiti2014) |
| 2015 Ouverture | 20 | 198 (196) | 377 | 2 | 1 / 0 | Don Bosco | RSSSF (haiti2015 + jogos da fase final) |
| 2015 Clôture | 20 | 196 (196) | 377 | 2 | 1 / 0 | FICA | RSSSF (haiti2015 + jogos da fase final) |
| 2016 Ouverture | 18 | 159 (159) | 254 | 0 | 1 / 0 | Racing des Gonaïves | RSSSF (haiti2016 + jogos da fase final) |
| 2016 Clôture | 18 | 160 (159) | 269 | 0 | 1 / 0 | FICA | RSSSF (haiti2016 + jogos da fase final) |
| 2017 Ouverture | 16 | 132 (130) | 225 | 0 | 1 / 0 | Real Hope | RSSSF (haiti2017 + jogos da fase final) |
| 2017 Clôture | 16 | 131 (130) | 226 | 0 | 1 / 0 | AS Capoise | RSSSF (haiti2017 + jogos da fase final) |
| 2018 Ouverture | 16 | 131 (130) | 230 | 1 | 1 / 0 | AS Capoise | RSSSF (haiti2018 + jogos da fase final) |
| 2018 Clôture | 16 | 135 (131) | 230 | 3 | 1 / 0 | Don Bosco | RSSSF (haiti2018 + jogos da fase final) |
| 2019 Ouverture | 16 | 131 (131) | 226 | 0 | 1 / 0 | Arcahaie | RSSSF (haiti2019 + jogos da fase final) |
| 2019 Clôture | 16 | 38 (38) | 65 | 0 | 0 / 0 | None | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2020 Ouverture | 18 | 36 (36) | 53 | 0 | 0 / 0 | None | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2020/21 Ouverture | 18 | 164 (164) | 300 | 0 | 1 / 0 | Violette | RSSSF (haiti2021 + jogos da fase final) |
| 2020/21 Clôture | 18 | 74 (73) | 129 | 1 | 1 / 0 | None | RSSSF (haiti2021) |
| 2024 Spécial | 15 | 65 (65) | 100 | 0 | 5 / 0 | Real Hope | RSSSF (haiti2024 + jogos da fase final) |
| 2025 Spécial | 13 | 62 (62) | 108 | 4 | 6 / 0 | Juventus des Cayes | RSSSF (haiti2025 + jogos da fase final) |
| 2025/26 Ouverture | 14 | 69 (69) | 126 | 0 | 4 / 0 | Violette | RSSSF (haiti2026 + jogos da fase final) |
| 2025/26 Clôture | 0 | 0 (0) | 0 | 0 | 0 / 0 | Violette | Wikipédia en e HaitiLibre (campeão e vice) |

## Conferência e correções, edição a edição

### 1932/33

- Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão

### 1937

- Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão

### 1937/38

- Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão

### 1939

- Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão

### 1941

- Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão

### 1942

- Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão

### 1944

- Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão

### 1945

- Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão

### 1947

- Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão

### 1949

- Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão

### 1950

- Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão

### 1951/52

- Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão

### 1954

- Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão

### 1955/56

- Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão

### 1960

- Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão

### 1962

- Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão

### 1970

- Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão

### 1971

- Coupe Vincent (campeonato nacional entre os campeões regionais): a RSSSF só tem o campeão

### 1987/88

- sem página da RSSSF: só o campeão e o vice da lista

### 1988/89

- sem ocorrências

### 1990

- sem ocorrências

### 1992/93

- decidido fora de campo — FICA Violette (1993-08-22): awarded 0-2, forfait FICA

### 1993/94

- sem ocorrências

### 1994/95

- sem página da RSSSF: só o campeão e o vice da lista

### 1996

- sem página da RSSSF: só o campeão e o vice da lista; divergência (D-42 A): a Wikipédia (en e fr) dá o título de 1996 ao Racing FC (Gonaïves), vencedor da final contra o Tempête; a nota [*2] da lista da RSSSF diz que isso parece incorreto

### 1997

- sem ocorrências

### 1998

- sem página da RSSSF: só o campeão e o vice da lista

### 1999

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 2000

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 2001

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 2002 Ouverture

- decidido fora de campo — Roulado FICA (2002-02-24): FICA dns, awarded 3-0
- abandonado/suspenso, sem valer — Carioca Aigle Noir (s/d): abandoned at 0-0 in 85'; data entre 10/05/2002 e 12/05/2002 (a página dá só o intervalo)

### 2002 Clôture

- abandonado/suspenso, sem valer — Cavaly Carioca (s/d): data entre 02/08/2002 e 04/08/2002 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Triomphe Don Bosco (2002-08-18): abandoned in 45'
- decidido fora de campo — Excelsior Club Triomphe (2002-10-04): awarded 0-3, forfait Excelsior
- decidido fora de campo — Baltimore Racing Club Haïtien (2002-10-09): awarded 0-3, forfait Baltimore
- decidido fora de campo — Racing des Gonaïves Roulado (2002-10-09): awarded 0-3, forfait Racing G

### 2003 Ouverture

- a rodada 9 foi adiada e os jogos dela não estão na página (a tabela publicada os conta): Cavaly, AS Capoise, Violette e Valencia com um ou dois jogos a menos
- tabela publicada x jogos — haiti03:18: Cavaly tabela [15, 9, 3, 3, 13, 9] jogos [13, 8, 3, 2, 12, 6] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — haiti03:18: AS Capoise tabela [15, 6, 6, 3, 15, 9] jogos [14, 5, 6, 3, 12, 9] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — haiti03:18: Violette tabela [15, 6, 4, 5, 14, 12] jogos [14, 6, 4, 4, 13, 10] — a diferença vem de Violette x Roulado (2003-03-23), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — haiti03:18: Valencia de Léogâne tabela [15, 4, 5, 6, 12, 15] jogos [13, 4, 4, 5, 12, 14] — a diferença vem de Valencia de Léogâne x Roulado (2003-04-06), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — haiti03:18: Roulado tabela [15, 3, 7, 5, 8, 12] jogos [13, 2, 6, 5, 6, 11] — a diferença vem de Violette x Roulado (2003-03-23), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- não jogado — Valencia de Léogâne Cavaly (2003-03-01): annulled; originally 0-1 but Cavaly
- não jogado — Valencia de Léogâne Cavaly (2003-05-17): eventually win for Cavaly, presumably by 0-1
- abandonado/suspenso, sem valer — Violette Roulado (2003-03-23): annulled; originally 1-2 but Roulado Mar 30]                             fielded suspended players with the
- não jogado — Violette Roulado (2003-05-20): eventually win for Roulado, presumably by 1-2; jogo repetido (o primeiro foi suspenso)
- não jogado — AS Capoise Cavaly (2003-04-05): awarded 3-0 as Cavaly did not show,
- anulado — Valencia de Léogâne 0-0 Roulado (2003-04-06): award later annulled]
- não jogado — AS Capoise Cavaly (2003-05-20): eventually win for Capoise, presumably by 3-0 award

### 2003 Clôture

- jogos adiados que a página não completa ("FICA ppd Baltimore"): Zénith, Cavaly, Baltimore e FICA com um jogo a menos ou um resultado diferente da tabela
- tabela publicada x jogos — haiti03:276: Cavaly tabela [15, 7, 3, 5, 15, 13] jogos [15, 6, 3, 6, 13, 15] — a diferença vem de Cavaly x Racing Club Haïtien (2003-11-02), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — haiti03:276: Baltimore tabela [14, 6, 4, 4, 15, 9] jogos [13, 5, 4, 4, 12, 9] — a diferença vem de AS Carrefour x Baltimore (2003-11-02), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — haiti03:276: Racing Club Haïtien tabela [15, 6, 3, 6, 14, 13] jogos [15, 7, 3, 5, 16, 11] — a diferença vem de Cavaly x Racing Club Haïtien (2003-11-02), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — haiti03:276: AS Carrefour tabela [15, 6, 3, 6, 14, 15] jogos [14, 6, 3, 5, 14, 12] — a diferença vem de AS Carrefour x Baltimore (2003-11-02), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- decidido fora de campo — FICA Zénith (2003-09-14): FICA dns; Zénith refuse to replay; awarded 3-0
- decidido fora de campo — Roulado Valencia de Léogâne (2003-10-26): awarded 3-0 forfeit
- decidido fora de campo — AS Carrefour Baltimore (2003-11-02): Baltimore dns; Carrefour refuse to
- decidido fora de campo — Cavaly 2-1 Racing Club Haïtien (2003-11-02): replay; awarded 0-3]
- decidido fora de campo — Cavaly Roulado (s/d): awarded 0-3; match was abandoned; data entre 13/12/2003 e 14/12/2003 (a página dá só o intervalo)

### 2004/05 Ouverture

- decidido fora de campo — Tempête Don Bosco (2005-01-16): awarded 0-3, originally 2-2; referee
- decidido fora de campo — Roulado FICA (2005-01-16): awarded 3-0, FICA failed to bring

### 2004/05 Fermeture

- abandonado/suspenso, sem valer — Zénith Racing des Gonaïves (2005-05-15): abandoned due to rain
- abandonado/suspenso, sem valer — AS Mirebalais Racing Club Haïtien (2005-07-10): abandoned due to rain
- decidido fora de campo — FICA Racing Club Haïtien (2005-07-24): awarded 0-3; abandoned at 0-0 in 79'

### 2005/06 Ouverture

- sem ocorrências

### 2005/06 Fermeture

- a página avisa que os oito jogos dados como derrota 0-3 ao Dynamite valem com os gols descartados nos desempates: Don Bosco e Victory com um gol de diferença entre os jogos e a tabela
- tabela publicada x jogos — haiti06:259: Don Bosco tabela [15, 9, 3, 3, 25, 13] jogos [15, 9, 3, 3, 24, 13] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — haiti06:259: Victory tabela [15, 7, 4, 4, 20, 15] jogos [15, 7, 4, 4, 20, 14] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- decidido fora de campo — Dynamite Don Bosco (2006-04-20): awarded 0-3
- decidido fora de campo — Dynamite Aigle Noir (2006-04-24): awarded 0-3
- decidido fora de campo — Roulado Dynamite (2006-04-30): awarded 3-0
- decidido fora de campo — Tempête Dynamite (2006-05-03): awarded 3-0
- decidido fora de campo — Dynamite AS Mirebalais (2006-05-07): awarded 0-3
- decidido fora de campo — Violette Dynamite (2006-05-14): awarded 3-0
- decidido fora de campo — Dynamite Zénith (2006-05-20): awarded 0-3
- decidido fora de campo — Cavaly Aigle Noir (2006-05-28): awarded 0-3, Cavaly dns
- decidido fora de campo — AS Carrefour Dynamite (2006-05-28): awarded 3-0

### 2005/06 Troisième phase

- abandonado/suspenso, sem valer — Victory AS Capoise (2006-08-18): abandoned at 0-0 due to rain
- abandonado/suspenso, sem valer — US Frères Aigle Noir (2006-11-02): abandoned at 1-0
- decidido fora de campo — US Frères Cavaly (2006-11-15): awarded 0-3, not played
- decidido fora de campo — Racing des Gonaïves US Frères (2006-11-19): apparently awarded 3-0; reported 2-1
- decidido fora de campo — US Frères Racing Club Haïtien (2006-11-26): apparently awarded 0-3

### 2007 Ouverture

- abandonado/suspenso, sem valer — AS Mirebalais Cavaly (2007-03-11): abandoned due to rain
- decidido fora de campo — Baltimore Racing des Gonaïves (2007-03-14): awarded 3-0; abandoned at 1-1 in 82'

### 2007 Fermeture

- decidido fora de campo — AS Grand-Goâve Aigle Noir (2007-09-02): awarded 0-3; abandoned as ASGG

### 2008 Ouverture

- abandonado/suspenso, sem valer — Racing des Gonaïves Tempête (2008-03-30): abandoned in 3' due to rain
- abandonado/suspenso, sem valer — AS Mirebalais Cavaly (2008-03-30): abandoned after 1st half due to rain
- decidido fora de campo — Cavaly Aigle Noir (2008-05-08): awarded 3-0; abandoned at 1-1 in 86'

### 2008 Fermeture

- decidido fora de campo — JS Capoise Cavaly (2008-10-26): awarded 0-3; abandoned at 0-1 after
- decidido fora de campo — Cavaly Zénith (2008-12-24): awarded 3-0, Zénith dns

### 2009 Ouverture

- decidido fora de campo — Victory Violette (2009-04-09): awarded 0-3; field not
- decidido fora de campo — Aigle Noir AS Capoise (2009-04-10): awarded 3-0; ASC dns; home
- decidido fora de campo — AS Mirebalais ASPDIF (2009-04-12): awarded 3-0; ASPDIF dns
- abandonado/suspenso, sem valer — Aigle Noir Cavaly (2009-05-13): abandoned at 0-0 due to
- decidido fora de campo — JS Capoise Violette (2009-04-30): awarded 3-0; Violette showed
- decidido fora de campo — AS Saint-Louis du Nord ASPDIF (2009-06-14): awarded 3-0; abandoned at 1-0,
- decidido fora de campo — Tempête Victory (2009-06-18): awarded 3-0; abandoned at 1-0 in 60';

### 2009 Clôture

- decidido fora de campo — ASPDIF AS Mirebalais (2009-08-30): awarded 0-3, ASPDIF dns
- abandonado/suspenso, sem valer — AS Mirebalais Dynamite (2009-09-20): abandoned at 2-0 due to
- abandonado/suspenso, sem valer — ASPDIF Cavaly (2009-10-11): abandoned at 0-1 due
- decidido fora de campo — ASPDIF Violette (2009-10-28): awarded 0-3; in Petit-Goâve;
- decidido fora de campo — Racing des Gonaïves Racing Club Haïtien (2009-10-28): awarded 0-3; abandoned at 3-3
- decidido fora de campo — Racing Club Haïtien ASPDIF (2009-10-31): awarded 3-0; ASPDIF dns
- decidido fora de campo — Dynamite JS Capoise (2009-11-14): awarded 3-0; JSC showed 35

### 2010/11 Ouverture

- abandonado/suspenso, sem valer — Victory Racing Club Haïtien (2010-08-08): abandoned at 2-0 due to rain
- decidido fora de campo — América des Cayes Baltimore (2010-08-08): awarded 0-3, América refused to
- decidido fora de campo — América des Cayes Racing Club Haïtien (2010-10-04): awarded 3-0, match postponed by one

### 2010/11 Clôture

- decidido fora de campo — América des Cayes Aigle Noir (2010-12-24): awarded 3-0; abandoned at 1-0 in 89',
- decidido fora de campo — América des Cayes Dynamite (2011-01-16): awarded 3-0, Dynamite dns

### 2011 Ouverture

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 2011 Clôture

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 2012

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 2013

- Victory SC "(Jacmel)" na página (Port-au-Prince nas de 2002 a 2010): sem fonte que confirme a mudança de cidade, fica o mesmo clube (Victory)
- abandonado/suspenso, sem valer — AS Mirebalais Racing Club Haïtien (2013-04-21): abandoned at 1-0 due to rain
- abandonado/suspenso, sem valer — FICA Tempête (2013-05-22): abandoned due to bad weather
- abandonado/suspenso, sem valer — FICA AS Mirebalais (2013-05-29): abandoned at 0-0 due to bad weather
- decidido fora de campo — Baltimore Tempête (2013-06-09): awarded 3-0
- decidido fora de campo — Victory Valencia de Léogâne (2013-06-16): awarded 0-3
- decidido fora de campo — Cavaly Victory (2013-10-05): awarded 0-3, Victory refused to play after their

### 2014 Ouverture

- Victory SC "(Jacmel)" na página, excluído: o mesmo clube de Port-au-Prince (ver 2013)
- não jogado — Violette AS Capoise (2014-02-22)
- não jogado — FICA Victory (2014-02-23)
- não jogado — Valencia de Léogâne Racing Club Haïtien (2014-02-23)
- não jogado — Don Bosco AS Capoise (2014-03-14)
- não jogado — Racing Club Haïtien Victory (2014-03-15)
- não jogado — Valencia de Léogâne FICA (2014-03-16)
- não jogado — Racing Club Haïtien FICA (2014-03-23)
- não jogado — AS Capoise Racing des Gonaïves (2014-03-23)
- não jogado — Victory Valencia de Léogâne (2014-03-23)

### 2014 Clôture

- decidido fora de campo — Racing des Gonaïves Racine (2014-10-05): awarded 3-0; abandoned at 1-0, Racine walked off

### 2015 Ouverture

- decidido fora de campo — AS Mirebalais Racing Club Haïtien (2015-03-29): awarded 0-3, stadium not prepared
- abandonado/suspenso, sem valer — AS Mirebalais AS Capoise (2015-04-08): abandoned at 0-0 due to power cut
- decidido fora de campo — Valencia de Léogâne Cavaly (2015-04-12): awarded 0-3, match not played
- decidido fora de campo — Tempête FICA (2015-05-03): awarded 0-3; abandoned at 0-0 in 72' due to attack
- não jogado — Racine Aigle Noir (2015-06-07): not played due to colour clash
- decidido fora de campo — Inter de Grand-Goâve AS Mirebalais (2015-06-18): awarded 3-0, Mirebalais dns

### 2015 Clôture

- decidido fora de campo — Racing des Gonaïves Petit-Goâve (2015-11-12): awarded 3-0; abandoned, Petit-Goâve attacked referee
- decidido fora de campo — Inter de Grand-Goâve Don Bosco (2015-11-25): awarded 3-0; abandoned at 0-0, Don Bosco walked off
- decidido fora de campo — Racine América des Cayes (2015-11-25): awarded 3-0; abandoned at 0-0 in 43', América walked off

### 2016 Ouverture

- decidido fora de campo — Roulado Racing des Gonaïves (2016-03-06): awarded 0-3; abandoned at 0-0 in 87' due to pitch
- decidido fora de campo — Inter de Grand-Goâve Roulado (2016-03-31): awarded 0-3; abandoned at 1-1

### 2016 Clôture

- decidido fora de campo — Roulado Inter de Grand-Goâve (2016-09-29): awarded 3-0, Inter forfeited
- abandonado/suspenso, sem valer — Aigle Noir AS Capoise (2016-10-16): abandoned at 0-1 in 58' due to rain
- decidido fora de campo — Inter de Grand-Goâve Cavaly (2016-10-23): awarded 3-0; abandoned at 1-1, Cavaly walked off
- decidido fora de campo — Petit-Goâve Aigle Noir (2016-11-16): awarded 0-3; abandoned at 0-0 due to crowd trouble
- decidido fora de campo — Inter de Grand-Goâve Ouanaminthe (2016-11-27): awarded 3-0; abandoned at 1-0
- decidido fora de campo — Roulado Tempête (2016-11-27): awarded 3-0; abandoned at 1-0

### 2017 Ouverture

- abandonado/suspenso, sem valer — FICA Racing Club Haïtien (2017-04-26): abandoned at 3-1 at half-time due to rain
- decidido fora de campo — Baltimore América des Cayes (2017-04-26): awarded 3-0, América dns
- abandonado/suspenso, sem valer — Racing des Gonaïves Tempête (2017-05-07): abandoned at 0-0 at half-time due to heavy rain

### 2017 Clôture

- o "Playoff" de 17/12 (Racing G 2-0 Mirebalais) desempatou a semifinal, cuja volta foi abandonada: é jogo da semifinal e entra na soma (RC5-113)
- decidido fora de campo — Petit-Goâve Tempête (2017-11-19): awarded 3-0; abandoned at 2-0 in 70'
- não jogado — Juventus des Cayes Racing des Gonaïves (2017-11-26): Racing dns due to transport problems

### 2018 Ouverture

- abandonado/suspenso, sem valer — AS Mirebalais AS Sud-Est (2018-02-25): abandoned at 2-0 at half-time due to rain
- decidido fora de campo — AS Mirebalais AS Sud-Est (2018-02-26): awarded 3-0, ASSE dns for second half; jogo repetido (o primeiro foi suspenso)
- decidido fora de campo — Racing des Gonaïves Don Bosco (2018-03-17): awarded 3-0; abandoned in 16'
- decidido fora de campo — Valencia de Léogâne Cavaly (2018-04-22): awarded 0-3; abandoned at 0-3 in 90+1' due to pitch invasion
- decidido fora de campo — Racing des Gonaïves Tempête (2018-04-26): awarded 0-3; abandoned at 0-0 in injury time due to crowd trouble

### 2018 Clôture

- o "Playoff" de 27/12 (Arcahaie 1-2 Don Bosco) foi a final que deu o título, depois da 2ª final abandonada no escuro: é jogo da final e entra na soma (RC5-113)
- decidido fora de campo — Valencia de Léogâne Petit-Goâve (2018-09-20): awarded 0-3; abandoned at 0-1 in 72' due to crowd trouble
- abandonado/suspenso, sem valer — Racing des Gonaïves Racing Club Haïtien (2018-09-20): abandoned at half-time due to insufficient security
- abandonado/suspenso, sem valer — Tempête Don Bosco (2018-09-23): abandoned at 0-0 in 15' due to heavy rain
- abandonado/suspenso, sem valer — Valencia de Léogâne Baltimore (2018-10-14): abandoned at halt-time due to crowd trouble
- decidido fora de campo — AS Capoise Tempête (2018-11-16): awarded 0-3; abandoned at 0-0 in second half
- não jogado — Valencia de Léogâne Racing des Gonaïves (2018-12-02): Racing refused to play, claiming their players
- decidido fora de campo — Valencia de Léogâne Racing des Gonaïves (2018-12-11): awarded 0-3; refixtured at Port-au-Prince, Valencia dns
- abandonado/suspenso, sem valer — Arcahaie 0-0 Don Bosco (2018-12-23): aet, 5-5 pen; abandoned due to darkness

### 2019 Ouverture

- decidido fora de campo — Tempête Racing Club Haïtien (2019-03-02): awarded 3-0, Racing CH dns
- decidido fora de campo — Cavaly Arcahaie (2019-03-27): awarded 0-3; abandoned at 1-1 in second half due to protests
- decidido fora de campo — AS Mirebalais AS Capoise (2019-03-14): awarded 0-3; abandoned at 1-1 in 60'
- abandonado/suspenso, sem valer — Don Bosco Tempête (2019-05-23): abandoned at 0-0 at half-time due to rain

### 2019 Clôture

- sem ocorrências

### 2020 Ouverture

- sem ocorrências

### 2020/21 Ouverture

- decidido fora de campo — Juventus des Cayes Ouanaminthe (2020-10-04): awarded 3-0; not played due to colour clash
- abandonado/suspenso, sem valer — Arcahaie Violette (2021-01-10): abandoned at 1-1 in 28' due to crowd trouble; awarded 0-3 on Jan 15 but that decision was revoked on Feb 6 and a replay ordered

### 2020/21 Clôture

- não jogado — Arcahaie Tempête (2021-04-25)

### 2024 Spécial

- não jogado — América des Cayes Violette (2024-03-10)
- não jogado — Violette Racing Club Haïtien (2024-03-28)
- não jogado — Cavaly Violette (2024-03-24)
- não jogado — Violette Juventus des Cayes (2024-03-31)
- decidido fora de campo — Baltimore Cosmopolites (2024-04-21): awarded 3-0, originally 0-1; Cosmopolites
- decidido fora de campo — Cosmopolites US Rivartibonitienne (2024-04-27): awarded 0-3, originally 0-0; Cosmopolites
- abandonado/suspenso, sem valer — América des Cayes Baltimore (2024-05-19): abandoned at 0-0 in 15' due to power cut

### 2025 Spécial

- decidido fora de campo — Cavaly Juventus des Cayes (2025-04-20): awarded 3-0; abandoned at 1-2, Juventus walked off
- não jogado — AS Capoise Tempête (2025-05-23): Tempête dns, awarded 3-0 but annulled after round 2
- não jogado — FICA Baltimore (2025-05-23): Baltimore dns, awarded 3-0 but annulled after round 2
- não jogado — Tempête Baltimore (2025-05-25)
- não jogado — Tempête FICA (2025-05-28)
- não jogado — Baltimore AS Capoise (2025-05-28)

### 2025/26 Ouverture

- sem ocorrências

### 2025/26 Clôture

- a RSSSF ainda não tem o torneio: campeão e vice por Wikipédia en (Ligue Haïtienne, Previous winners: 2025–26 C Violette AC) e HaitiLibre (11/05/2026: Violette campeão da série de encerramento contra o Baltimore)

