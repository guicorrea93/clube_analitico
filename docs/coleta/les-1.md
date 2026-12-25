# Campeonato Lesotiano (1ª divisão) — coleta de dados

Gerado por `python coleta/les-1/importar.py`. Pacote em `data/coleta/les-1/pacote/`.

**Edições:** 56, de 1970 a 2025/26, como a lista de campeões da RSSSF (`lesochamp.html`, "Number of Titles (56)"): todas com campeão. Rótulos como as páginas da RSSSF: ano civil de 1970 a 1997, 1997/98 (a página "League 1997/98"; a lista diz 1998), ano civil em 1999 e 2000, duas metades de 2000/01 a 2019/20, 2021/22 (a temporada de dez/2020 a mai/2022, "Lesotho 2020-22") e duas metades de 2022/23 a 2025/26. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Decisões do Guilherme (23/12, opção A em todas):** 1969 (Matlama, "not considered official") fica de fora; o rótulo de duas metades de 2000/01 em diante, 1997/98 e 2021/22; em 1999 o "Championship Playoff" (a Independence Cup de outubro) entra como fase final; as tabelas parciais (os grupos de 2000, 2001/02, 2004/05, 2005/06) não viram classificação; 2004/05 com o Likhopo; 2019/20 com o Bantu, campeão declarado, e os 129 jogos até a parada; 2017/18 sem o Sundawana (expulso, resultados anulados); play-offs de acesso e rebaixamento e as copas fora; LPF = RLDF = LDF, LPS = LCS e Maseru United = Maseru Brothers.

**Fora do pacote:** 1969, a era colonial (só copas: a Basutoland Football Cup, desde 1932), a 2026/27 (em andamento), as copas (Independence Cup, Top 4, Top 8, Soccer Spectacular, Four Rivers Trading Trophy), os play-offs de acesso e rebaixamento e a 2ª divisão (A-Division).

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1970 a 1987, em 1990, 1991 e de 1994 a 1997/98 só o campeão; 1988, 1989, 1992, 1993 e 2011/12 só a tabela final; de 1999 a 2006/07 parte dos jogos; a temporada inteira de 2007/08 em diante); ogol (Campeonato do Lesoto: os jogos de 2017/18 a 2025/26, para conferir data e placar); Wikipédia (a lista de campeões do artigo en, 2ª fonte do campeão, a de artilheiros e as tabelas dos artigos de temporada en e fr, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas; nomes genéricos levam a cidade. Regras em `coleta/les-1/clubes_les.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1993). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1970 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Maseru Brothers | sem jogos (só o campeão) |
| 1971 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Majantja | sem jogos (só o campeão) |
| 1972 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Police de Maseru | sem jogos (só o campeão) |
| 1973 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Linare | sem jogos (só o campeão) |
| 1974 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Matlama | sem jogos (só o campeão) |
| 1975 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Maseru FC | sem jogos (só o campeão) |
| 1976 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Maseru Brothers | sem jogos (só o campeão) |
| 1977 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Matlama | sem jogos (só o campeão) |
| 1978 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Matlama | sem jogos (só o campeão) |
| 1979 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Linare | sem jogos (só o campeão) |
| 1980 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Linare | sem jogos (só o campeão) |
| 1981 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Maseru Brothers | sem jogos (só o campeão) |
| 1982 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Matlama | sem jogos (só o campeão) |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Lesotho Defence Force | sem jogos (só o campeão) |
| 1984 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Lesotho Defence Force | sem jogos (só o campeão) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Lioli | sem jogos (só o campeão) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Matlama | sem jogos (só o campeão) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Lesotho Defence Force | sem jogos (só o campeão) |
| 1988 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Matlama | sem jogos (só a tabela final) |
| 1989 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Arsenal de Maseru | sem jogos (só a tabela final) |
| 1990 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Lesotho Defence Force | sem jogos (só o campeão) |
| 1991 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Arsenal de Maseru | sem jogos (só o campeão) |
| 1992 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Matlama | sem jogos (só a tabela final) |
| 1993 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Arsenal de Maseru | sem jogos (só a tabela final) |
| 1994 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Lesotho Defence Force | sem jogos (só o campeão) |
| 1995 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Majantja | sem jogos (só o campeão) |
| 1996 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Roma Rovers | sem jogos (só o campeão) |
| 1997 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Lesotho Defence Force | sem jogos (só o campeão) |
| 1997/98 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Lesotho Defence Force | sem jogos (só o campeão) |
| 1999 | 12 | 66 (66) | 151 | 3 | 0 / 0 | Lesotho Defence Force | jogos incompletos (só os resultados que a página traz) |
| 2000 | 12 | 1 (1) | 4 | 0 | 0 / 0 | Lesotho Correctional Services | jogos incompletos (só os resultados que a página traz) |
| 2000/01 | 4 | 14 (14) | 45 | 0 | 0 / 0 | Lesotho Defence Force | jogos incompletos (só os resultados que a página traz) |
| 2001/02 | 16 | 11 (11) | 16 | 0 | 0 / 0 | Lesotho Correctional Services | jogos incompletos (só os resultados que a página traz) |
| 2002/03 | 5 | 14 (14) | 33 | 0 | 0 / 0 | Matlama | jogos incompletos (só os resultados que a página traz) |
| 2003/04 | 1 | 14 (14) | 28 | 0 | 0 / 0 | Lesotho Defence Force | jogos incompletos (só os resultados que a página traz) |
| 2004/05 | 16 | 10 (10) | 34 | 0 | 0 / 0 | Likhopo | jogos incompletos (só os resultados que a página traz) |
| 2005/06 | 16 | 50 (50) | 117 | 0 | 0 / 0 | Likhopo | jogos incompletos (só os resultados que a página traz) |
| 2006/07 | 16 | 37 (37) | 103 | 0 | 0 / 0 | Lesotho Correctional Services | jogos incompletos (só os resultados que a página traz) |
| 2007/08 | 16 | 243 (243) | 549 | 0 | 1 / 0 | Lesotho Correctional Services | pontos corridos |
| 2008/09 | 16 | 244 (244) | 569 | 0 | 1 / 0 | Lioli | pontos corridos |
| 2009/10 | 16 | 243 (243) | 558 | 0 | 0 / 1 | Matlama | pontos corridos |
| 2010/11 | 14 | 186 (186) | 397 | 0 | 1 / 0 | Lesotho Correctional Services | pontos corridos |
| 2011/12 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Lesotho Correctional Services | sem jogos (só a tabela final) |
| 2012/13 | 12 | 129 (129) | 274 | 0 | 1 / 0 | Lioli | pontos corridos |
| 2013/14 | 14 | 182 (182) | 400 | 0 | 1 / 0 | Bantu de Mafeteng | pontos corridos |
| 2014/15 | 14 | 184 (184) | 396 | 0 | 1 / 0 | Lioli | pontos corridos |
| 2015/16 | 14 | 182 (182) | 371 | 0 | 1 / 0 | Lioli | pontos corridos |
| 2016/17 | 14 | 182 (182) | 443 | 0 | 1 / 0 | Bantu de Mafeteng | pontos corridos |
| 2017/18 | 13 | 157 (157) | 353 | 0 | 1 / 0 | Bantu de Mafeteng | pontos corridos |
| 2018/19 | 14 | 182 (182) | 382 | 0 | 1 / 0 | Matlama | pontos corridos |
| 2019/20 | 14 | 129 (129) | 276 | 0 | 1 / 0 | Bantu de Mafeteng | pontos corridos |
| 2021/22 | 16 | 241 (241) | 524 | 0 | 1 / 0 | Matlama | pontos corridos |
| 2022/23 | 16 | 243 (243) | 544 | 0 | 1 / 0 | Bantu de Mafeteng | pontos corridos |
| 2023/24 | 16 | 240 (240) | 521 | 0 | 1 / 0 | Lioli | pontos corridos |
| 2024/25 | 16 | 240 (240) | 602 | 0 | 1 / 0 | Lioli | pontos corridos |
| 2025/26 | 16 | 243 (243) | 546 | 0 | 1 / 0 | Lijabatho | pontos corridos |

## Conferência e correções, edição a edição

### 1970

- sem ocorrências

### 1971

- sem ocorrências

### 1972

- sem ocorrências

### 1973

- sem ocorrências

### 1974

- sem ocorrências

### 1975

- sem ocorrências

### 1976

- sem ocorrências

### 1977

- sem ocorrências

### 1978

- sem ocorrências

### 1979

- sem ocorrências

### 1980

- sem ocorrências

### 1981

- sem ocorrências

### 1982

- sem ocorrências

### 1983

- sem ocorrências

### 1984

- sem ocorrências

### 1985

- sem ocorrências

### 1986

- sem ocorrências

### 1987

- sem ocorrências

### 1988

- sem ocorrências

### 1989

- a tabela da página tem jogos a menos (25) do RLDF, do Maseru Utd. Brothers, do Maseru Swallows e do Liphakoe

### 1990

- sem ocorrências

### 1991

- sem ocorrências

### 1992

- sem ocorrências

### 1993

- a página diz "odd number of draws (mistake apparently with Bantu)": a tabela tem um empate a mais (ou a menos) em alguma linha

### 1994

- a página da RSSSF (leso94) só traz o campeão ("Champions: Royal Lesotho Defence Force (Maseru)")

### 1995

- sem ocorrências

### 1996

- sem ocorrências

### 1997

- a página da RSSSF (leso97) só traz o play-off de acesso da B Division (Arsenal 5-0 Sea Point Killers), que fica de fora; da 1ª divisão, só o campeão da lista

### 1997/98

- a página da RSSSF (leso98, "League 1997/98"; a lista diz 1998) só traz uma rodada adiada sem placares (28/02) e o campeão: "RLDF (Maseru) won championship (unbeaten, only conceded 2 draws against Lioli)"; rebaixado o Majantja

### 1999

- Duas linhas da página ficam de fora: "Leribe 1-1 Linare" (7 e 8/08; Leribe é a cidade do Linare, o adversário não é conhecido) e os cinco jogos repetidos da rodada de 9 e 10/08 (ver CORRIGE).
- jogos incompletos (só os resultados que a página traz)
- a liga (12 clubes, abril a setembro de 1999) só tem parte dos jogos e duas tabelas só com os pontos; o título saiu do "Championship Playoff" de outubro (a "Independence Cup", um grupo dos 4 primeiros, decisão do Guilherme: entra como fase final), que o LDF venceu; rebaixado o Lioli. O play-off de acesso (NUL Rovers x Balefe) fica de fora
- corrigido — Lioli x Liphakoe (1999-08-09): a rodada de 9 e 10/08 repete o jogo da de 7 e 8/08 (mesmos clubes e placar): fica um
- corrigido — Liphakoe x Lesotho Mounted Police Service (1999-08-09): a rodada de 9 e 10/08 repete o jogo da de 7 e 8/08 (mesmos clubes e placar): fica um
- corrigido — Bantu de Mafeteng x Lerotholi Polytechnic (1999-08-09): a rodada de 9 e 10/08 repete o jogo da de 7 e 8/08 (mesmos clubes e placar): fica um
- corrigido — Matlama x Arsenal de Maseru (1999-08-09): a rodada de 9 e 10/08 repete o jogo da de 7 e 8/08 (mesmos clubes e placar): fica um
- corrigido — Lesotho Correctional Services x Linare (1999-08-09): a rodada de 9 e 10/08 repete o jogo da de 7 e 8/08 (mesmos clubes e placar): fica um
- linha lida como jogo e descartada (clube não reconhecido): leso99:100 «Leribe x Linare»
- abandonado/suspenso, sem valer — Roma Rovers Bantu de Mafeteng (1999-06-12): data entre 12/06/1999 e 13/06/1999 (a página dá só o intervalo)
- não jogado — Arsenal de Maseru Lesotho Correctional Services (1999-06-12): LPS dns; data entre 12/06/1999 e 13/06/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — Matlama Lioli (1999-07-24): bt
- abandonado/suspenso, sem valer — Lesotho Defence Force Bantu de Mafeteng (1999-07-31): abd at 3-0; data entre 31/07/1999 e 01/08/1999 (a página dá só o intervalo)

### 2000

- jogos incompletos (só os resultados que a página traz)
- dois grupos de 6 e a final (LPS 3-1 LDF, 22/10): a página só traz as tabelas dos grupos (o A em 10/07, o B em 11/09, incompleto) e a final; as tabelas não viram classificação (decisão do Guilherme)
- ogol: 1 jogos casados (edição 90406 do ogol, 1 jogos)

### 2000/01

- jogos incompletos (só os resultados que a página traz)
- a página só traz uns 15 jogos e o topo da tabela final ("1. Lesotho Defence Force ... 30 ... 75 points", "2. Lesotho Prisons Service's (LPS) 30 ... 61", 3. Linare, 4. Matlama); rebaixados o Manonyane e o NUL Rovers
- corrigido — Matlama x Lerotholi Polytechnic (2001-07-29): abandonado com 1-1 aos 87'; a liga deu os pontos e três gols ao Lerotholi ("Matlama FC forfeit three (3) points and three goals to Lerotholi FC")
- decidido fora de campo — Matlama Lerotholi Polytechnic (2001-07-29): abd at 1-1 in 87' August 22: Premier League decision was: Matlama FC forfeit three (3) points and

### 2001/02

- jogos incompletos (só os resultados que a página traz)
- a página só traz a tabela de 18/03 (de 17 a 23 jogos de 30) e uns 11 jogos; campeão o LPS; a tabela não vira classificação (decisão do Guilherme)
- não jogado — Matlama Lesotho Mounted Police Service (2001-10-04): Matlama dns
- não jogado — Mazenod Swallows Matlama (2001-10-07): Matlama dns

### 2002/03

- jogos incompletos (só os resultados que a página traz)
- a página só traz uns 18 jogos e o topo da tabela final (Matlama, LDF, LPS, Lioli e Linare); rebaixados o Bantu e o Maradona Juniors

### 2003/04

- jogos incompletos (só os resultados que a página traz)
- a página só traz uns 15 jogos e o campeão ("Lesotho Defence Force apparently won championship")

### 2004/05

- jogos incompletos (só os resultados que a página traz)
- a página só traz 10 jogos e uma tabela parcial só com os pontos (o Matlama em 1º; o Likhopo, campeão, em 5º com jogos a menos); "Champions: Likhopo (other reports list LCS, this may refer to the Imperial Top 8)": fica o Likhopo (decisão do Guilherme); rebaixados o Bantu United e o Qalo

### 2005/06

- jogos incompletos (só os resultados que a página traz)
- a página só traz parte dos jogos (muitos sem placar) e a tabela de 02/05 (de 25 a 30 jogos de 30), que não vira classificação (decisão do Guilherme); campeão o Likhopo; rebaixados o Lifefo e o School Boys
- tabela leso06:185 fora da conferência: tabela de 28/11 (de 11 a 14 jogos de 30): não é a da página no fim (a de 02/05)

### 2006/07

- A linha "Teyateyaneng 1-2 Lioli" (10/03) fica de fora: Teyateyaneng é a cidade do Lioli, o adversário não é conhecido.
- jogos incompletos (só os resultados que a página traz)
- a página traz a tabela final de 16 clubes, mas só uns 44 dos 240 jogos: a tabela é a classificação
- linha lida como jogo e descartada (clube não reconhecido): leso07:119 «Teyateyaneng x Lioli»
- W.O./pontos para o visitante — Roma Rovers Lesotho Correctional Services (2007-02-11): awarded to LCS; abandoned at 0-1
- W.O./pontos para o visitante — LMPS de Mafeteng Lesotho Correctional Services (2007-04-28): lt

### 2007/08

- abandonado/suspenso, sem valer — Likila United Lesotho Defence Force (2007-12-16): abandoned at 0-0 in 22' due to adverse weather conditions
- decidido fora de campo — Likila United Lioli (2008-05-11): awarded 0-3, Qalo dns
- decidido fora de campo — Matlama Mazenod Swallows (2008-03-24): awarded 3-0; abandoned at 2-0 in 88' due to crowd trouble
- abandonado/suspenso, sem valer — Maseru Naughty Boys Matlama (2008-04-05): abandoned at 0-0 due to rain
- abandonado/suspenso, sem valer — Roma Rovers Likhopo (2008-04-06): abandoned due to waterlogged pitch
- decidido fora de campo — Lesotho Correctional Services Likila United (2008-04-06): awarded 3-0, Qalo dns
- decidido fora de campo — Likila United Arsenal de Maseru (2008-05-17): awarded 0-3, Qalo suspended
- decidido fora de campo — Matlama Likila United (2008-05-21): awarded 3-0, Qalo suspended
- decidido fora de campo — Majantja Likila United (2008-05-10): awarded 3-0, Qalo dns

### 2008/09

- decidido fora de campo — Matlama Lerotholi Polytechnic (2008-09-28): awarded 3-0 in Dec; Lerotholi dns
- abandonado/suspenso, sem valer — Roma Rovers Mphatlalatsane (2008-11-09): abandoned at 0-0 in 55' due to rain
- decidido fora de campo — Majantja Lioli (2008-12-14): awarded 0-3 on Jan 20; Majantja failed to secure a ground
- decidido fora de campo — Lesotho Mounted Police Service Maseru Naughty Boys (2009-02-15): awarded 0-3; originally 1-1, LMPS used improperly registered player
- abandonado/suspenso, sem valer — Linare Roma Rovers (2009-02-15): abandoned at 2-1 in 2nd half due to rain
- abandonado/suspenso, sem valer — Matlama Lioli (2009-02-15): abandoned at 0-0 in 11' due to rain
- abandonado/suspenso, sem valer — Roma Rovers Lesotho Mounted Police Service (2009-04-18): abandoned at 1-1 in 89' due to security concerns
- decidido fora de campo — Butha-Buthe Roses Roma Rovers (2009-05-09): awarded 3-0; originally 0-1, Rovers failed to show 2 player licenses
- decidido fora de campo — Maseru Naughty Boys Sekamaneng Young Stars (2009-05-10): awarded 3-0, Sekamaneng dns

### 2009/10

- Roma Rovers: a tabela tem 24 gols pró e os jogos 27: "Rovers had 3 points and 3 goals deducted due to crowd trouble in round 20" (a Wikipédia fr também tem 24). Os jogos ficam com o placar de campo.
- tabela publicada x jogos — leso2010:24: Roma Rovers tabela [30, 5, 7, 18, 24, 50] jogos [30, 5, 7, 18, 27, 50] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- decidido fora de campo — Matlama Mazenod Swallows (2009-09-26): awarded 3-0; match abandoned due to fan trouble involving Swallows supporters
- decidido fora de campo — Matlama Lioli (2010-01-24): awarded 3-0; abandoned at 3-0 in 80' due to crowd trouble
- abandonado/suspenso, sem valer — Majantja Lesotho Mounted Police Service (2010-01-31): abandoned at 0-0 at half-time due to rain
- decidido fora de campo — Roma Rovers Matlama (2010-02-13): awarded 0-3; abandoned at 1-1 in 90+' due to crowd trouble
- abandonado/suspenso, sem valer — Joy de Hlotse Nyenye Rovers (2010-03-20): abandoned at half-time due to rain
- abandonado/suspenso, sem valer — Roma Rovers Linare (2010-04-04): abandoned at 1-2 in 76' due to rain
- decidido fora de campo — Nyenye Rovers Roma Rovers (2010-04-17): awarded 3-0, Rovers dns
- decidido fora de campo — Mazenod Swallows Majantja (2010-05-01): awarded 0-3; abandoned at 0-1 in second half

### 2010/11

- abandonado/suspenso, sem valer — Lesotho Correctional Services Linare (2010-10-23)
- abandonado/suspenso, sem valer — Mphatlalatsane Joy de Hlotse (2010-10-23)
- abandonado/suspenso, sem valer — Maduma Lesotho Defence Force (2010-10-23)
- decidido fora de campo — Likhopo Mabeoana (2010-11-28): awarded 3-0; match had been abandoned
- abandonado/suspenso, sem valer — Maduma Joy de Hlotse (2011-01-08)

### 2011/12

- a página da RSSSF (leso2012) só traz a tabela final

### 2012/13

- faltam 3 jogos ("remaining 3 matches apparently not played due to irrelevance"): a tabela final é a da página
- decidido fora de campo — Bantu de Mafeteng Matlama (2012-09-15): awarded 3-0; Matlama could not produce player cards

### 2013/14

- sem ocorrências

### 2014/15

- abandonado/suspenso, sem valer — Qoaling Highlanders Likhopo (2014-10-26): abandoned at 0-2 due to bad weather
- abandonado/suspenso, sem valer — Lesotho Correctional Services Lioli (2014-09-14): abandoned at 3-2 due to crowd trouble

### 2015/16

- decidido fora de campo — Mphatlalatsane Likila United (2015-08-29): awarded 0-3 on Sep 23; Mphatlalatsane failed to produce players' licenses
- decidido fora de campo — Roma Rovers Lesotho Defence Force (2015-11-01): awarded 0-2; abandoned at 0-0

### 2016/17

- decidido fora de campo — Lioli Matlama (2016-11-06): awarded 3-0; abandoned at 2-1 in 87'
- decidido fora de campo — Lesotho Defence Force Bantu de Mafeteng (2016-11-13): awarded 0-3; abandoned at 0-2 in 35' after LDF players attacked Bantu player Litsepe Marabe

### 2017/18

- O ogol dá outra data em 23 jogos (em 12 de janeiro e fevereiro, o ano de 2017 no lugar de 2018; nos outros, a data marcada antes do adiamento): casados pelo par de clubes e o placar (o único jogo do par com esse placar); fica a data da RSSSF.
- o Sundawana foi expulso depois de 5 jogos, com os resultados anulados: fica fora (a tabela da página e a do ogol já não o contam; decisão do Guilherme)
- ogol: 156 jogos casados (edição 125154 do ogol, 156 jogos)
- 13 jogos do Sundawana fora do pacote: expulso depois de 5 jogos por não comparecer a três jogos seguidos, com todos os resultados anulados ("Sundawana expelled; all results annulled"); decisão do Guilherme: os jogos dele (5 anulados e 8 não jogados) saem do pacote
- data diferente no ogol — Lioli x Likhopo: RSSSF 2018-04-15, ogol 2018-04-22; fica a da RSSSF
- data diferente no ogol — FC Kick 4 Life x Bantu de Mafeteng: RSSSF 2018-04-15, ogol 2018-04-22; fica a da RSSSF
- data diferente no ogol — Linare x Majantja: RSSSF 2018-01-27, ogol 2017-01-27; fica a da RSSSF
- data diferente no ogol — Lesotho Mounted Police Service x Lesotho Correctional Services: RSSSF 2018-01-27, ogol 2017-01-27; fica a da RSSSF
- data diferente no ogol — Sky Battalion x FC Kick 4 Life: RSSSF 2018-01-27, ogol 2017-01-27; fica a da RSSSF
- data diferente no ogol — Lesotho Defence Force x Likhopo: RSSSF 2018-01-28, ogol 2017-01-27; fica a da RSSSF
- data diferente no ogol — Liphakoe x Matlama: RSSSF 2018-01-28, ogol 2017-01-27; fica a da RSSSF
- data diferente no ogol — Sefothafotha x Bantu de Mafeteng: RSSSF 2018-01-28, ogol 2017-01-27; fica a da RSSSF
- data diferente no ogol — Sefothafotha x Lesotho Mounted Police Service: RSSSF 2018-02-03, ogol 2017-02-04; fica a da RSSSF
- data diferente no ogol — Bantu de Mafeteng x Liphakoe: RSSSF 2018-02-03, ogol 2017-02-04; fica a da RSSSF
- data diferente no ogol — Matlama x Linare: RSSSF 2018-02-03, ogol 2017-02-04; fica a da RSSSF
- data diferente no ogol — Lioli x Lesotho Defence Force: RSSSF 2018-02-04, ogol 2017-02-04; fica a da RSSSF
- data diferente no ogol — FC Kick 4 Life x Likhopo: RSSSF 2018-02-04, ogol 2017-02-04; fica a da RSSSF
- data diferente no ogol — Majantja x Sky Battalion: RSSSF 2018-02-04, ogol 2017-02-04; fica a da RSSSF
- data diferente no ogol — FC Kick 4 Life x Sky Battalion: RSSSF 2017-11-15, ogol 2017-09-03; fica a da RSSSF
- data diferente no ogol — Linare x Sky Battalion: RSSSF 2017-10-04, ogol 2017-12-10; fica a da RSSSF
- data diferente no ogol — Liphakoe x Likhopo: RSSSF 2017-10-04, ogol 2017-12-10; fica a da RSSSF
- data diferente no ogol — Matlama x Lioli: RSSSF 2018-01-14, ogol 2017-12-10; fica a da RSSSF
- data diferente no ogol — Sefothafotha x FC Kick 4 Life: RSSSF 2018-01-14, ogol 2017-12-10; fica a da RSSSF
- data diferente no ogol — Matlama x Lesotho Defence Force: RSSSF 2018-01-21, ogol 2017-12-17; fica a da RSSSF
- data diferente no ogol — Majantja x FC Kick 4 Life: RSSSF 2018-01-21, ogol 2017-12-17; fica a da RSSSF
- data diferente no ogol — Lesotho Mounted Police Service x Bantu de Mafeteng: RSSSF 2018-04-21, ogol 2018-02-10; fica a da RSSSF
- data diferente no ogol — Lesotho Defence Force x FC Kick 4 Life: RSSSF 2018-04-21, ogol 2018-04-02; fica a da RSSSF
- decidido fora de campo — Lioli Bantu de Mafeteng (2017-12-17): awarded 3-0; originally 1-2; Bantu used too many (more than 5) foreign players
- abandonado/suspenso, sem valer — Likhopo Liphakoe (2018-03-03): abandoned at 1-3 in second half due to unplayable pitch

### 2018/19

- O ogol dá outra data em 14 jogos (a data marcada antes do adiamento): casados pelo par de clubes e o placar (o único jogo do par com esse placar); fica a data da RSSSF.
- ogol: 182 jogos casados (edição 133901 do ogol, 182 jogos)
- data diferente no ogol — Sefothafotha x Galaxy de Hlotse: RSSSF 2018-12-05, ogol 2018-11-24; fica a da RSSSF
- data diferente no ogol — Bantu de Mafeteng x Matlama: RSSSF 2019-05-04, ogol 2018-11-24; fica a da RSSSF
- data diferente no ogol — Mazenod Swallows x FC Kick 4 Life: RSSSF 2018-12-19, ogol 2018-12-01; fica a da RSSSF
- data diferente no ogol — Matlama x Lioli: RSSSF 2019-01-05, ogol 2018-12-01; fica a da RSSSF
- data diferente no ogol — Likhopo x Bantu de Mafeteng: RSSSF 2019-01-05, ogol 2018-12-01; fica a da RSSSF
- data diferente no ogol — Lesotho Defence Force x Matlama: RSSSF 2018-12-19, ogol 2018-12-08; fica a da RSSSF
- data diferente no ogol — FC Kick 4 Life x Galaxy de Hlotse: RSSSF 2019-01-05, ogol 2018-12-08; fica a da RSSSF
- data diferente no ogol — Galaxy de Hlotse x Bantu de Mafeteng: RSSSF 2019-02-13, ogol 2018-12-15; fica a da RSSSF
- data diferente no ogol — Bantu de Mafeteng x Majantja: RSSSF 2019-01-30, ogol 2018-12-22; fica a da RSSSF
- data diferente no ogol — Bantu de Mafeteng x FC Kick 4 Life: RSSSF 2019-02-27, ogol 2019-01-12; fica a da RSSSF
- data diferente no ogol — Majantja x Bantu de Mafeteng: RSSSF 2019-04-19, ogol 2019-01-19; fica a da RSSSF
- data diferente no ogol — Lesotho Defence Force x Linare: RSSSF 2019-02-20, ogol 2019-02-09; fica a da RSSSF
- data diferente no ogol — Lesotho Mounted Police Service x Liphakoe: RSSSF 2019-02-20, ogol 2019-02-09; fica a da RSSSF
- data diferente no ogol — Sefothafotha x Lesotho Correctional Services: RSSSF 2019-02-20, ogol 2019-02-09; fica a da RSSSF

### 2019/20

- O ogol dá outra data em 2 jogos (o ano de 2019 no lugar de 2020): casados pelo par de clubes e o placar (o único jogo do par com esse placar); fica a data da RSSSF.
- temporada parada em 16/03 pela Covid-19 e abandonada em 16/07 ("Bantu declared champions, no clubs relegated"), com 129 jogos: a tabela da interrupção é a final, com o Bantu campeão declarado (decisão do Guilherme)
- ogol: 129 jogos casados (edição 160471 do ogol, 129 jogos)
- data diferente no ogol — Lesotho Defence Force x FC Kick 4 Life: RSSSF 2020-01-15, ogol 2019-01-15; fica a da RSSSF
- data diferente no ogol — Lesotho Defence Force x Bantu de Mafeteng: RSSSF 2020-01-18, ogol 2019-01-18; fica a da RSSSF

### 2021/22

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Bantu de Mafeteng x Lioli, 10/06/2021); fica o mando da RSSSF.
- uma temporada só, de 12/12/2020 a 08/05/2022, parada de julho a novembro de 2021 pela Covid-19 (a página "Lesotho 2020-22"; a lista da RSSSF diz 2021-22, a Wikipédia en e o ogol 2020/21)
- ogol: 239 jogos casados (edição 154225 do ogol, 240 jogos)
- abandonado/suspenso, sem valer — Lesotho Defence Force Likhopo (2022-04-23): abandoned at 1-1 due to heavy rain

### 2022/23

- O ogol dá outra data em 4 jogos (o ano de 2022 no lugar de 2023, 11/01): casados pelo par de clubes e o placar (o único jogo do par com esse placar); fica a data da RSSSF.
- ogol: 240 jogos casados (edição 183897 do ogol, 240 jogos)
- data diferente no ogol — Lijabatho x Linare: RSSSF 2023-01-11, ogol 2022-01-11; fica a da RSSSF
- data diferente no ogol — Lifofane x CCX: RSSSF 2023-01-11, ogol 2022-01-11; fica a da RSSSF
- data diferente no ogol — Liphakoe x Lesotho Defence Force: RSSSF 2023-01-11, ogol 2022-01-11; fica a da RSSSF
- data diferente no ogol — Machokha x Mazenod Swallows: RSSSF 2023-01-11, ogol 2022-01-11; fica a da RSSSF
- abandonado/suspenso, sem valer — Lifofane Lioli (2022-11-26): abandoned at 0-1 in second half due to unplayable pitch
- abandonado/suspenso, sem valer — Machokha Mazenod Swallows (2022-12-10): abandoned at 0-1 in second half due to waterlogged pitch
- abandonado/suspenso, sem valer — Lifofane CCX (2022-12-11): abandoned at 0-1 in second half due to waterlogged pitch
- decidido fora de campo — Lijabatho Lioli (2023-03-04): awarded 0-3; originally 4-0, Lijabatho used ineligible player

### 2023/24

- O ogol chama o ACE Maseru de "Arsenal Maseru" e o Limkokwing University de "Likila United" (com os códigos desses clubes); os 240 jogos batem em data e placar (clubes_les.py).
- LCS x CCX (20/01/2024): 4-0 na RSSSF, 3-0 no ogol; a tabela da página fecha com o 4-0.
- ogol: 240 jogos casados (edição 188267 do ogol, 240 jogos)
- placar diferente no ogol — Lesotho Correctional Services x CCX (2024-01-20): RSSSF 4-0, ogol 3-0; fica o da RSSSF

### 2024/25

- O ogol chama o ACE Maseru de "Arsenal Maseru" (com o código do Arsenal).
- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Bantu de Mafeteng x Liphakoe, nos dois turnos); fica o mando da RSSSF.
- Mzamane x Lioli e Liphakoe x LDF (07/05/2025): 0-1 e 0-2 na RSSSF, 0-2 e 0-1 no ogol; a tabela da página fecha com os placares da RSSSF.
- ogol: 238 jogos casados (edição 190548 do ogol, 240 jogos)
- placar diferente no ogol — Mzamane x Lioli (2025-05-07): RSSSF 0-1, ogol 0-2; fica o da RSSSF
- placar diferente no ogol — Liphakoe x Lesotho Defence Force (2025-05-07): RSSSF 0-2, ogol 0-1; fica o da RSSSF

### 2025/26

- O ogol tem 0-0 em quatro jogos das rodadas 27 e 28 (Manonyane x Limkokwing, Members x Lifofane, Lijabatho x LCS e Majantja x Manonyane) em que a RSSSF dá outros placares, e a tabela da página fecha com os da RSSSF; não tem placar em quatro jogos de maio de 2026 e repete o Lioli 2-0 Lijabatho em 21/09/2025 (o jogo é de 22/10).
- ogol: 236 jogos casados (edição 205729 do ogol, 237 jogos)
- corrigido — Lijabatho x Maroala (2026-01-14): o jogo foi 6-1 ("both clubs and the league reported the result as 6-1"); a liga pôs 5-1 na classificação dela, mas a tabela da RSSSF conta o 6-1
- placar diferente no ogol — Manonyane x Limkokwing University (2026-04-19): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Members x Lifofane (2026-04-19): RSSSF 1-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Lijabatho x Lesotho Correctional Services (2026-04-19): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Majantja x Manonyane (2026-05-03): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- abandonado/suspenso, sem valer — Bantu de Mafeteng Lifofane (2025-09-28): abandoned at 0-0 at half-time due to waterlogged pitch
- abandonado/suspenso, sem valer — Majantja Matlama (2025-12-07): abandoned at 0-0 in 60' due to heavy rain
- abandonado/suspenso, sem valer — Lijabatho Lesotho Defence Force (2026-03-01): abandoned at 0-0 in 60' due to unplayable pitch

