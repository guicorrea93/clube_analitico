# Campeonato Maliano (1ª divisão) — coleta de dados

Gerado por `python coleta/mli-1/importar.py`. Pacote em `data/coleta/mli-1/pacote/`.

**Edições:** 57, de 1966 a 2025/26, como a lista de campeões da RSSSF (`malichamp.html`): de 1966 a 1980, o campeonato entre os clubes de Bamako; desde 1980/81, o Championnat National (Ligue 1 desde 2021/22). 1977, 1978, 1993/94 e 2018 sem campeonato; 1990/91 (anulado pelo golpe de Estado) e 2017 (abandonado) sem campeão. Pesquisa de 02/12/2026, aprovada pelo Guilherme.

**Fora do pacote:** a era colonial (o "Soudan" dos anos 1950), 1960 e 1964 (só numa fonte), 2026/27 (em andamento), a copa, a supercopa e as divisões de baixo.

**Fontes:** RSSSF (lista de campeões, sem o vice; páginas por ano: os primeiros colocados de alguns anos de 1980/81 a 1997/98, os jogos de 1998/99 em diante); ogol (conferência, rodada e data); Wikipédia em inglês (tabela das temporadas que têm artigo). A ESPN não tem a liga.

**Clubes:** o nome curto mais usado, com a sigla ("AS Réal", "Djoliba AC", "CO Bamako"); "Stade Malien" é o de Bamako e o de Sikasso é "Stade Malien de Sikasso". Regras em `coleta/mli-1/clubes_mli.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1966 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Djoliba AC | sem jogos (só o campeão) |
| 1967 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Djoliba AC | sem jogos (só o campeão) |
| 1968 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Djoliba AC | sem jogos (só o campeão) |
| 1969 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Réal | sem jogos (só o campeão) |
| 1970 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Stade Malien | sem jogos (só o campeão) |
| 1971 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Djoliba AC | sem jogos (só o campeão) |
| 1972 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Stade Malien | sem jogos (só o campeão) |
| 1973 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Djoliba AC | sem jogos (só o campeão) |
| 1974 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Djoliba AC | sem jogos (só o campeão) |
| 1975 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Djoliba AC | sem jogos (só o campeão) |
| 1976 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Djoliba AC | sem jogos (só o campeão) |
| 1979 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Djoliba AC | sem jogos (só o campeão) |
| 1980 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Réal | sem jogos (só o campeão) |
| 1980/81 | 4 | 0 (0) | 0 | 0 | 0 / 0 | AS Réal | sem jogos (só a classificação incompleta) |
| 1981/82 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Djoliba AC | sem jogos (só o campeão) |
| 1982/83 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Réal | sem jogos (só o campeão) |
| 1983/84 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Stade Malien | sem jogos (só a classificação incompleta) |
| 1984/85 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Djoliba AC | sem jogos (só o campeão) |
| 1985/86 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Réal | sem jogos (só o campeão) |
| 1986/87 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Stade Malien | sem jogos (só o campeão) |
| 1987/88 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Djoliba AC | sem jogos (só o campeão) |
| 1988/89 | 4 | 0 (0) | 0 | 0 | 0 / 0 | Stade Malien | sem jogos (só a classificação incompleta) |
| 1989/90 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Djoliba AC | sem jogos (só o campeão) |
| 1990/91 | 0 | 0 (0) | 0 | 0 | 0 / 0 | — | temporada não terminada |
| 1991/92 | 4 | 0 (0) | 0 | 0 | 0 / 0 | Djoliba AC | sem jogos (só a classificação incompleta) |
| 1992/93 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Stade Malien | sem jogos (só o campeão) |
| 1993/94 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Stade Malien | sem jogos (só o campeão) |
| 1994/95 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Stade Malien | sem jogos (só o campeão) |
| 1995/96 | 5 | 0 (0) | 0 | 0 | 0 / 0 | Djoliba AC | sem jogos (só a classificação incompleta) |
| 1996/97 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Djoliba AC | sem jogos (só o campeão) |
| 1997/98 | 4 | 0 (0) | 0 | 0 | 0 / 0 | Djoliba AC | sem jogos (só a classificação incompleta) |
| 1998/99 | 12 | 55 (55) | 115 | 0 | 0 / 0 | Djoliba AC | jogos incompletos (parte sem placar ou sem resultado) |
| 1999/00 | 12 | 109 (109) | 181 | 0 | 0 / 0 | Stade Malien | jogos incompletos (parte sem placar ou sem resultado) |
| 2000/01 | 14 | 116 (116) | 237 | 0 | 0 / 0 | Stade Malien | jogos incompletos (faltam as rodadas 2 a 4 e parte dos resultados) |
| 2002 | 14 | 182 (182) | 519 | 0 | 1 / 0 | Stade Malien | pontos corridos |
| 2002/03 | 14 | 183 (183) | 427 | 0 | 1 / 0 | Stade Malien | pontos corridos |
| 2004 | 14 | 182 (182) | 466 | 0 | 1 / 0 | Djoliba AC | pontos corridos |
| 2005 | 14 | 185 (185) | 393 | 0 | 1 / 0 | Stade Malien | pontos corridos |
| 2005/06 | 14 | 182 (182) | 422 | 0 | 1 / 0 | Stade Malien | pontos corridos |
| 2007 | 14 | 182 (182) | 387 | 0 | 1 / 0 | Stade Malien | pontos corridos |
| 2007/08 | 14 | 182 (182) | 373 | 127 | 1 / 0 | Djoliba AC | pontos corridos |
| 2008/09 | 14 | 182 (182) | 421 | 199 | 1 / 0 | Djoliba AC | pontos corridos |
| 2009/10 | 14 | 182 (182) | 390 | 107 | 0 / 1 | Stade Malien | pontos corridos |
| 2010/11 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Stade Malien | sem jogos (só a tabela final) |
| 2011/12 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Djoliba AC | sem jogos (só a tabela final) |
| 2012/13 | 16 | 240 (240) | 516 | 0 | 1 / 0 | Stade Malien | pontos corridos |
| 2013/14 | 16 | 241 (241) | 478 | 0 | 1 / 0 | Stade Malien | pontos corridos |
| 2014/15 | 16 | 186 (186) | 272 | 0 | 1 / 0 | Stade Malien | pontos corridos |
| 2016 | 20 | 179 (179) | 346 | 0 | 3 / 0 | Stade Malien | 2 grupos + fase final |
| 2017 | 18 | 192 (192) | 411 | 0 | 1 / 0 | — | temporada não terminada |
| 2019/20 | 23 | 260 (260) | 554 | 11 | 4 / 0 | Stade Malien | 2 grupos + grupos do título e do rebaixamento |
| 2021 | 20 | 192 (192) | 413 | 0 | 3 / 0 | Stade Malien | 2 grupos + fase final |
| 2021/22 | 18 | 310 (310) | 547 | 0 | 1 / 0 | Djoliba AC | pontos corridos |
| 2022/23 | 16 | 242 (242) | 454 | 0 | 1 / 0 | AS Réal | pontos corridos |
| 2023/24 | 16 | 240 (240) | 498 | 0 | 0 / 1 | Djoliba AC | pontos corridos |
| 2024/25 | 14 | 182 (182) | 392 | 0 | 1 / 0 | Stade Malien | pontos corridos |
| 2025/26 | 14 | 182 (182) | 357 | 0 | 1 / 0 | Djoliba AC | pontos corridos |

## Conferência e correções, edição a edição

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

### 1979

- a RSSSF só traz o campeão

### 1980

- a RSSSF só traz o campeão

### 1980/81

- a RSSSF só traz os primeiros colocados

### 1981/82

- a RSSSF só traz o campeão

### 1982/83

- a RSSSF só traz o campeão

### 1983/84

- a RSSSF só traz os primeiros colocados

### 1984/85

- a RSSSF só traz o campeão

### 1985/86

- a RSSSF só traz o campeão

### 1986/87

- a RSSSF só traz o campeão

### 1987/88

- a RSSSF só traz o campeão

### 1988/89

- a RSSSF só traz os primeiros colocados

### 1989/90

- a RSSSF só traz o campeão

### 1990/91

- anulado (golpe de Estado de março de 1991), sem campeão
- a RSSSF só traz o campeão

### 1991/92

- a RSSSF só traz os primeiros colocados

### 1992/93

- a RSSSF só traz o campeão

### 1993/94

- só o campeão: a lista da RSSSF dá a temporada como não disputada (Copa Africana de 1994); o título do Stade Malien vem da contagem da FIFA (o de 2024/25 é o 24º do clube) e das Wikipédias en e fr (decisão D-45 do Guilherme)

### 1994/95

- a RSSSF só traz o campeão

### 1995/96

- a RSSSF só traz os primeiros colocados

### 1996/97

- a RSSSF só traz o campeão

### 1997/98

- a RSSSF só traz os primeiros colocados

### 1998/99

- jogos incompletos (parte sem placar ou sem resultado)
- W.O./pontos para o mandante — AS Tata National AS Mandé (s/d): bt
- W.O./pontos para o mandante — USFAS Djoliba AC (s/d): bt
- W.O./pontos para o mandante — Djoliba AC AS Nianan (1999-05-30): bt; played later; depois de 30/05/1999

### 1999/00

- jogos incompletos (parte sem placar ou sem resultado)
- W.O./pontos para o mandante — AS Mandé AS Nianan (1999-12-26): bt
- W.O./pontos para o mandante — USFAS AS Baoulé (2000-01-02): bt
- W.O./pontos para o visitante — CO Bamako AS Mandé (2000-01-09): lt
- W.O./pontos para o mandante — USFAS AS Sigui (2000-01-09): bt
- W.O./pontos para o visitante — AS Baoulé Djoliba AC (2000-01-09): lt
- W.O./pontos para o mandante — AS Réal Etoile Filante (2000-01-09): bt
- W.O./pontos para o visitante — AS Commune II Stade Malien (2000-01-09): lt
- W.O./pontos para o mandante — Centre Salif Keita AS Réal (2000-02-06): bt
- W.O./pontos para o mandante — AS Nianan Etoile Filante (2000-02-06): bt
- W.O./pontos para o visitante — USFAS Centre Salif Keita (2000-02-13): lt
- W.O./pontos para o visitante — AS Mandé Stade Malien (2000-02-13): lt
- W.O./pontos para o mandante — CO Bamako Etoile Filante (2000-02-13): bt
- W.O./pontos para o visitante — AS Commune II AS Nianan (2000-02-13): lt
- W.O./pontos para o visitante — AS Sigui AS Baoulé (2000-02-13): lt
- W.O./pontos para o mandante — Centre Salif Keita Stade Malien (2000-02-20): bt
- W.O./pontos para o mandante — AS Mandé Djoliba AC (2000-02-20): bt
- W.O./pontos para o visitante — AS Réal USFAS (2000-02-20): lt
- W.O./pontos para o visitante — CO Bamako AS Nianan (2000-02-20): lt
- W.O./pontos para o visitante — AS Sigui AS Commune II (2000-02-20): lt
- W.O./pontos para o mandante — AS Commune II AS Mandé (2000-04-02): bt
- W.O./pontos para o mandante — Stade Malien AS Nianan (2000-04-02): bt
- W.O./pontos para o visitante — AS Baoulé USFAS (2000-04-02): lt
- W.O./pontos para o mandante — AS Sigui CO Bamako (s/d): bt
- W.O./pontos para o visitante — AS Réal Djoliba AC (s/d): lt
- W.O./pontos para o mandante — Stade Malien AS Mandé (s/d): bt
- W.O./pontos para o visitante — Etoile Filante CO Bamako (s/d): lt
- W.O./pontos para o visitante — AS Sigui AS Nianan (2000-08-06): lt
- W.O./pontos para o mandante — AS Mandé Centre Salif Keita (2000-08-20): bt
- W.O./pontos para o mandante — AS Commune II CO Bamako (2000-08-20): bt

### 2000/01

- Faltam as rodadas 2 a 4 ("Rounds 2-4 missing") e parte dos resultados; a classificação é a tabela final da página. Na rodada 5, "CESFA 0-1 Nianan" tem um clube que não existe na tabela (erro de digitação sem como saber qual): o jogo fica de fora.
- jogos incompletos (faltam as rodadas 2 a 4 e parte dos resultados)
- linha lida como jogo e descartada (clube não reconhecido): mali01:47 «Rounds x missing»
- linha lida como jogo e descartada (clube não reconhecido): mali01:52 «CESFA x Nianan»
- W.O./pontos para o visitante — USFAS Djoliba AC (2001-05-08): lt
- decidido fora de campo — AS Sigui CO Bamako (s/d): COB forfait; decision taken on Apr 20
- abandonado/suspenso, sem valer — AS Sigui AS Mandé (2001-05-20): due to the rain
- W.O./pontos para o visitante — Débo Club AS Sigui (2001-06-10)
- W.O./pontos para o mandante — AS Commune II AS Tata National (2001-06-10)
- W.O./pontos para o visitante — Débo Club Stade Malien (s/d): lt
- W.O./pontos para o visitante — Djoliba AC USFAS (s/d): lt

### 2002

- Na rodada 4 os clubes boicotaram (pediam apoio de 10 milhões de FCFA cada à federação): todos levaram derrota, menos o Nianan, que foi a Kayes e ganhou os pontos do Sigui. A página traz os jogos como "n/p"; no pacote são derrota para os dois (e vitória do Nianan, sem gols).
- corrigido — AS Commune II x ES Darsalam (2002-03-08): "apart from Nianan, none of the teams showed ... All clubs were awarded a loss" (boicote por apoio da federação): derrota para os dois
- corrigido — Centre Salif Keita x CO Bamako (2002-03-08): "apart from Nianan, none of the teams showed ... All clubs were awarded a loss" (boicote por apoio da federação): derrota para os dois
- corrigido — USFAS x AS Mandé (2002-03-09): "apart from Nianan, none of the teams showed ... All clubs were awarded a loss" (boicote por apoio da federação): derrota para os dois
- corrigido — AS Biton x AS Réal (2002-03-09): "apart from Nianan, none of the teams showed ... All clubs were awarded a loss" (boicote por apoio da federação): derrota para os dois
- corrigido — AS Sigui x AS Nianan (2002-03-09): o Nianan foi a Kayes e não houve jogo; a tabela conta a vitória do Nianan, sem gols
- corrigido — Stade Malien x Djoliba AC (None): "apart from Nianan, none of the teams showed ... All clubs were awarded a loss" (boicote por apoio da federação): derrota para os dois
- corrigido — Mamahira AC x AS Bamako (None): "apart from Nianan, none of the teams showed ... All clubs were awarded a loss" (boicote por apoio da federação): derrota para os dois
- decidido fora de campo — AS Commune II ES Darsalam (2002-03-08): derrota dada aos dois (boicote dos clubes)
- decidido fora de campo — Centre Salif Keita CO Bamako (2002-03-08): derrota dada aos dois (boicote dos clubes)
- decidido fora de campo — USFAS AS Mandé (2002-03-09): derrota dada aos dois (boicote dos clubes)
- decidido fora de campo — AS Biton AS Réal (2002-03-09): derrota dada aos dois (boicote dos clubes)
- W.O./pontos para o visitante — AS Sigui AS Nianan (2002-03-09): o Sigui não compareceu; vitória dada ao Nianan
- decidido fora de campo — Stade Malien Djoliba AC (s/d): derrota dada aos dois (boicote dos clubes)
- decidido fora de campo — Mamahira AC AS Bamako (s/d): derrota dada aos dois (boicote dos clubes)

### 2002/03

- W.O./pontos para o visitante — AS Mandé Centre Salif Keita (2003-03-24): lt; by 2 goals
- não jogado — AS Nianan Renaissance de Ségou (2003-05-04): result (2-2) annulled due to refereeing error
- W.O./pontos para o mandante — AS Mandé ES Darsalam (2003-08-01): bt

### 2004

- decidido fora de campo — CO Bamako AS Biton (2004-02-28): awarded 0-1; originally 2-1; COB were punished for having their president in the dug-out in spite of him being suspended
- decidido fora de campo — CO Bamako AS Réal (2004-03-04): awarded 0-1; originally 0-0; COB were punished for having their president in the dug-out in spite of him being suspended
- decidido fora de campo — AS Biton AS Nianan (2004-03-07): awarded 0-1; originally 1-0; Biton fielded ineligible player
- decidido fora de campo — AS Réal USFAS (2004-04-24): awarded 1-0; originally 0-0; USFAS fielded ineligible player
- decidido fora de campo — Centre Salif Keita Stade Malien (2004-05-03): awarded 1-0;abandoned at 1-1 in 86' due to incidents caused by Stade supporters
- decidido fora de campo — Centre Salif Keita AS Tata National (2004-06-13): awarded 3-0; Tata dns

### 2005

- corrigido — Débo Club x AS Commune II (2005-02-06): "0-0 awarded; originally 1-0": a tabela conta vitória do Commune II (é o 0-0 de vitória dada, como o "awarded 0-0 win to" das outras páginas), não empate
- corrigido — AS Réal x AS Commune II (2005-03-05): "0-0 awarded; originally 1-0": a tabela conta vitória do Commune II (é o 0-0 de vitória dada, como o "awarded 0-0 win to" das outras páginas), não empate
- decidido fora de campo — AS Sigui AS Biton (2005-01-09): awarded 0-1; originally 2-1; Sigui fielded ineligible player
- W.O./pontos para o visitante — Débo Club AS Commune II (2005-02-06): vitória dada ao Commune II, sem gols
- W.O./pontos para o visitante — AS Réal AS Commune II (2005-03-05): vitória dada ao Commune II, sem gols
- decidido fora de campo — Djoliba AC Débo Club (2005-03-11): awarded 0-1; originally 3-1; Djoliba fielded ineligible player
- decidido fora de campo — Djoliba AC AS Nianan (2005-03-15): awarded 0-2; originally 3-2; Djoliba fielded ineligible player
- abandonado/suspenso, sem valer — USFAS AS Commune II (2005-04-03): abandoned at 1-0 in 45' due to darkness
- W.O./pontos para o visitante — Débo Club AS Sigui (2005-09-04): data incerta
- não jogado — AS Mandé AS Réal (2005-08-11): rained off
- não jogado — Centre Salif Keita AS Bamako (2005-08-16): rained off

### 2005/06

- decidido fora de campo — CO Bamako AS Bakaridjan (2006-05-05): awarded 2-0; originally 1-1; Bakaridjan fielded ineligible player Almamy Konaté
- decidido fora de campo — AS Biton AS Sigui (2006-06-10): awarded 0-2; originally 2-2; Biton fielded ineligible player
- decidido fora de campo — AS Nianan AS Commune II (2006-06-15): awarded 0-2; originally 1-1; Nianan fielded ineligible player

### 2007

- W.O./pontos para o mandante — AS Nianan CS Duguwolofila (2007-02-04): awarded 0-0 win to Nianan; originally 1-2; Duguwolofila fielded ineligible players
- W.O./pontos para o visitante — CS Duguwolofila CO Bamako (2007-02-11): awarded 0-0 win to COB; originally 1-1; Duguwolofila fielded ineligible players

### 2007/08

- sem ocorrências

### 2008/09

- ogol: 181 jogos casados (edição 8865 do ogol, 182 jogos)
- data diferente no ogol — Djoliba AC x Al-Farouk: RSSSF 2009-02-19, ogol 2009-02-15; fica a da RSSSF
- data diferente no ogol — CS Duguwolofila x Djoliba AC: RSSSF 2009-03-19, ogol 2009-03-15; fica a da RSSSF
- data diferente no ogol — Stade Malien x AS Korofina: RSSSF 2009-03-19, ogol 2009-03-15; fica a da RSSSF
- data diferente no ogol — USFAS x AS Bamako: RSSSF 2009-04-15, ogol 2009-04-11; fica a da RSSSF
- data diferente no ogol — USFAS x Djoliba AC: RSSSF 2009-05-07, ogol 2009-05-02; fica a da RSSSF
- data diferente no ogol — Stade Malien de Sikasso x Stade Malien: RSSSF 2009-05-07, ogol 2009-05-02; fica a da RSSSF
- decidido fora de campo — Al-Farouk AS Bakaridjan (2009-04-27): awarded 0-2; originally 1-1; Al-Farouk fielded ineligible player

### 2009/10

- Na rodada 14 só o Onze Créateurs, o USFAS e o Djoliba não boicotaram: os outros cinco jogos foram dados como derrota para os dois ("awarded 0-2 losses against both clubs"). A tabela conta os 2 gols sofridos de cada lado; o pacote, sem placar, não conta gols nesses jogos (as linhas de gols sofridos dos dez clubes ficam com 2 a menos). O AS Police x ASKO da rodada 21 está como "drw" (empate sem placar) e entra como empate sem placar (resultado especial "emp", RC5-084).
- ogol: 180 jogos casados (edição 13090 do ogol, 182 jogos)
- tabela publicada x jogos — mali2010:26: Stade Malien tabela [26, 20, 1, 5, 48, 17] jogos [26, 20, 1, 5, 48, 15] — a Wikipédia traz [26, 20, 2, 4, 48, 17]
- tabela publicada x jogos — mali2010:26: Centre Salif Keita tabela [26, 14, 4, 8, 31, 21] jogos [26, 14, 4, 8, 31, 19] — a Wikipédia traz [26, 14, 5, 7, 31, 21]
- tabela publicada x jogos — mali2010:26: CO Bamako tabela [26, 12, 3, 11, 33, 29] jogos [26, 12, 3, 11, 33, 27] — a Wikipédia traz [26, 12, 4, 10, 33, 29]
- tabela publicada x jogos — mali2010:26: Jeanne d'Arc FC tabela [26, 11, 4, 11, 32, 29] jogos [26, 11, 4, 11, 32, 27] — a Wikipédia traz [26, 11, 5, 10, 32, 29]
- tabela publicada x jogos — mali2010:26: AS Réal tabela [26, 8, 11, 7, 28, 23] jogos [26, 8, 11, 7, 28, 21] — a Wikipédia traz [26, 8, 12, 6, 28, 23]
- tabela publicada x jogos — mali2010:26: AS Police tabela [26, 8, 8, 10, 23, 34] jogos [26, 8, 8, 10, 23, 32] — a Wikipédia traz [26, 8, 9, 9, 23, 34]
- tabela publicada x jogos — mali2010:26: CS Duguwolofila tabela [26, 7, 7, 12, 20, 30] jogos [26, 7, 7, 12, 20, 28] — a Wikipédia traz [26, 7, 8, 11, 20, 30]
- tabela publicada x jogos — mali2010:26: AS Bakaridjan tabela [26, 6, 7, 13, 25, 31] jogos [26, 6, 7, 13, 25, 29] — a Wikipédia traz [26, 6, 8, 12, 25, 31]
- tabela publicada x jogos — mali2010:26: AS Sigui tabela [26, 5, 6, 15, 19, 45] jogos [26, 5, 6, 15, 19, 43] — a Wikipédia traz [26, 5, 7, 14, 19, 45]
- tabela publicada x jogos — mali2010:26: Stade Malien de Sikasso tabela [26, 5, 5, 16, 21, 45] jogos [26, 5, 5, 16, 21, 43] — a Wikipédia traz [26, 5, 6, 15, 21, 45]
- corrigido — AS Réal x AS Bakaridjan (2010-03-28): "awarded 0-2 against both" ("5 matches in round 14 were awarded 0-2 losses against both clubs"): derrota para os dois (o leitor tinha lido vitória do visitante)
- corrigido — Jeanne d'Arc FC x AS Police (2010-03-29): "awarded 0-2 against both" ("5 matches in round 14 were awarded 0-2 losses against both clubs"): derrota para os dois (o leitor tinha lido vitória do visitante)
- corrigido — Stade Malien de Sikasso x Centre Salif Keita (2010-03-29): "awarded 0-2 against both" ("5 matches in round 14 were awarded 0-2 losses against both clubs"): derrota para os dois (o leitor tinha lido vitória do visitante)
- corrigido — Stade Malien x CS Duguwolofila (2010-03-30): "awarded 0-2 against both" ("5 matches in round 14 were awarded 0-2 losses against both clubs"): derrota para os dois (o leitor tinha lido vitória do visitante)
- corrigido — AS Sigui x CO Bamako (None): "awarded 0-2 against both" ("5 matches in round 14 were awarded 0-2 losses against both clubs"): derrota para os dois (o leitor tinha lido vitória do visitante)
- linha lida como jogo e descartada (clube não reconhecido): mali2010:45 «5 matches in round 14 were awarded x losses against both clubs»
- linha lida como jogo e descartada (clube não reconhecido): mali2010:449 «5 matches in round 14 were awarded x losses against both clubs»
- data diferente no ogol — CS Duguwolofila x Stade Malien: RSSSF 2009-12-16, ogol 2009-12-12; fica a da RSSSF
- data diferente no ogol — Djoliba AC x USFAS: RSSSF 2009-12-16, ogol 2009-12-12; fica a da RSSSF
- placar diferente no ogol — Onze Créateurs x CO Bamako (2010-01-02): RSSSF 0-3, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — CS Duguwolofila x AS Korofina (2010-01-27): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Stade Malien de Sikasso x Onze Créateurs (2010-02-28): RSSSF 2-4, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — AS Bakaridjan x Jeanne d'Arc FC (2010-02-28): RSSSF 0-3, ogol 0-1; fica o da RSSSF
- data diferente no ogol — AS Réal x Centre Salif Keita: RSSSF 2010-03-14, ogol 2010-03-06; fica a da RSSSF
- data diferente no ogol — Onze Créateurs x USFAS: RSSSF 2010-03-14, ogol 2010-03-06; fica a da RSSSF
- data diferente no ogol — Stade Malien de Sikasso x AS Korofina: RSSSF 2010-03-14, ogol 2010-03-06; fica a da RSSSF
- data diferente no ogol — Jeanne d'Arc FC x CS Duguwolofila: RSSSF 2010-03-14, ogol 2010-03-06; fica a da RSSSF
- placar diferente no ogol — Centre Salif Keita x AS Sigui (2010-03-07): RSSSF 2-1, ogol 1-0; fica o da RSSSF
- data diferente no ogol — AS Réal x AS Bakaridjan: RSSSF 2010-03-28, ogol 2010-03-21; fica a da RSSSF
- data diferente no ogol — Onze Créateurs x AS Korofina: RSSSF 2010-03-28, ogol 2010-03-21; fica a da RSSSF
- placar diferente no ogol — Stade Malien x Centre Salif Keita (None): RSSSF 0-2, ogol 0-0; fica o da RSSSF
- data diferente no ogol — Stade Malien de Sikasso x Centre Salif Keita: RSSSF 2010-03-29, ogol 2010-03-22; fica a da RSSSF
- data diferente no ogol — Jeanne d'Arc FC x AS Police: RSSSF 2010-03-29, ogol 2010-03-22; fica a da RSSSF
- data diferente no ogol — Stade Malien x CS Duguwolofila: RSSSF 2010-03-30, ogol 2010-03-24; fica a da RSSSF
- data diferente no ogol — USFAS x Djoliba AC: RSSSF 2010-03-30, ogol 2010-03-24; fica a da RSSSF
- placar diferente no ogol — Onze Créateurs x Jeanne d'Arc FC (2010-06-12): RSSSF 2-1, ogol 1-2; fica o da RSSSF
- placar diferente no ogol — AS Police x Djoliba AC (2010-08-10): RSSSF 1-1, ogol 1-0; fica o da RSSSF
- decidido fora de campo — AS Bakaridjan AS Réal (2009-12-13): awarded 0-2, originally 1-0
- decidido fora de campo — AS Sigui CS Duguwolofila (2009-12-20): awarded 2-0, originally 0-0
- decidido fora de campo — AS Korofina Stade Malien (2010-03-16): awarded 0-2, originally 1-0
- decidido fora de campo — AS Réal AS Bakaridjan (2010-03-28): derrota dada aos dois
- decidido fora de campo — Onze Créateurs AS Korofina (2010-03-28): awarded 2-0, ASKO dns; data incerta
- decidido fora de campo — Jeanne d'Arc FC AS Police (2010-03-29): derrota dada aos dois
- decidido fora de campo — Stade Malien de Sikasso Centre Salif Keita (2010-03-29): derrota dada aos dois
- decidido fora de campo — Stade Malien CS Duguwolofila (2010-03-30): derrota dada aos dois
- decidido fora de campo — AS Sigui CO Bamako (s/d): derrota dada aos dois
- decidido fora de campo — Onze Créateurs Stade Malien de Sikasso (2010-07-18): awarded 2-0, originally 0-1

### 2010/11

- a RSSSF só traz a tabela final

### 2011/12

- a RSSSF só traz a tabela final

### 2012/13

- sem ocorrências

### 2013/14

- decidido fora de campo — Onze Créateurs Djoliba AC (2013-11-30): awarded 2-0; abandoned at 0-0 in 88' due to crowd trouble caused by Djoliba fans
- decidido fora de campo — Centre Salif Keita Débo Club (2014-02-08): awarded 2-0, originally 0-0
- abandonado/suspenso, sem valer — Onze Créateurs Débo Club (2014-04-02): abandoned at 3-1 in 65' due to power failure

### 2014/15

- jogos do Djoliba AC anulados: desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- jogos do CO Bamako anulados: desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- jogos do Centre Salif Keita anulados: desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- jogos do AS Avenir de Tombouctou anulados: desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — CO Bamako 1-0 AS Olympique de Messira (2014-12-05): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Avenir de Tombouctou 0-0 AS Bamako (2014-12-05): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — CS Duguwolofila 3-1 Centre Salif Keita (2014-12-06): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Djoliba AC 2-1 Mamahira AC (2014-12-06): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Avenir de Tombouctou 0-1 CO Bamako (2014-12-12): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Mamahira AC 0-2 Centre Salif Keita (2014-12-12): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Djoliba AC 2-1 CS Duguwolofila (2014-12-14): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Bamako 1-1 CO Bamako (2014-12-19): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Centre Salif Keita 1-0 Djoliba AC (2014-12-20): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Olympique de Messira 2-0 AS Avenir de Tombouctou (2014-12-21): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Police 1-1 AS Avenir de Tombouctou (2014-12-25): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Centre Salif Keita 4-1 AS Sabana (2014-12-25): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — CO Bamako 2-1 AS Réal (2014-12-27): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Stade Malien 0-0 Djoliba AC (2014-12-28): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Avenir de Tombouctou 2-2 AS Réal (2015-01-03): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Police 0-2 CO Bamako (2015-01-03): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Djoliba AC 1-1 USFAS (2015-01-04): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Centre Salif Keita 1-1 Onze Créateurs (2015-01-04): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — CO Bamako AS Nianan (2015-01-11): awarded 0-1; CO Bamako dns; annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- decidido fora de campo — Stade Malien CS Duguwolofila (2015-01-11): awarded 1-0; Duguwolofila dns
- anulado — AS Avenir de Tombouctou AS Bakaridjan (2015-01-11): awarded 0-1; AS Avenir dns; annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- decidido fora de campo — AS Sabana Mamahira AC (2015-01-11): awarded 0-1; Sabana dns
- anulado — Onze Créateurs Djoliba AC (2015-01-12): awarded 1-0; Djoliba dns; annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — USFAS Centre Salif Keita (2015-01-12): awarded 1-0; Centre Salif Kéïta dns; annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Bakaridjan 0-3 CO Bamako (2015-02-20): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Djoliba AC 2-0 AS Sabana (2015-02-21): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Nianan 4-3 AS Avenir de Tombouctou (2015-02-21): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Centre Salif Keita 0-1 Stade Malien (2015-02-22): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — USFAS 0-0 CO Bamako (2015-02-24): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Centre Salif Keita 0-1 AS Nianan (2015-02-26): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Djoliba AC 0-1 AS Police (2015-02-26): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Stade Malien 4-0 AS Avenir de Tombouctou (2015-03-31): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Réal 2-0 Djoliba AC (2015-03-07): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Bakaridjan 1-0 Centre Salif Keita (2015-03-07): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — CO Bamako 0-0 Stade Malien (2015-03-08): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Avenir de Tombouctou 1-0 USFAS (2015-03-08): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Centre Salif Keita 1-1 AS Réal (2015-03-14): also reported 1-2; annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Sabana 0-0 CO Bamako (2015-03-15): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Djoliba AC 1-0 AS Bakaridjan (2015-03-19): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Avenir de Tombouctou 0-1 Onze Créateurs (2015-03-21): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Sabana 2-0 AS Avenir de Tombouctou (2015-03-26): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Police 0-0 Centre Salif Keita (2015-03-26): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — CO Bamako 0-0 Onze Créateurs (2015-03-28): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Nianan 1-4 Djoliba AC (2015-03-29): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Mamahira AC 1-1 CO Bamako (2015-04-09): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Centre Salif Keita 1-0 AS Olympique de Messira (2015-04-09): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Djoliba AC 2-0 AS Avenir de Tombouctou (2015-04-12): annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- decidido fora de campo — AS Bakaridjan AS Sabana (2015-04-21): awarded 1-0; AS Sabana dns
- anulado — AS Avenir de Tombouctou Mamahira AC (2015-04-22): awarded 0-1; AS Avenir dns; annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- decidido fora de campo — AS Olympique de Messira CS Duguwolofila (2015-04-22): awarded 1-0; Duguwolofila dns
- anulado — CO Bamako Djoliba AC (2015-04-23): awarded 0-1 against both; neither showed; annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Bamako Centre Salif Keita (2015-04-23): awarded 1-0; Centre Salif Kéïta dns; annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Avenir de Tombouctou CS Duguwolofila (2015-04-26): awarded 0-1; AS Avenir dns; annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Centre Salif Keita CO Bamako (2015-04-26): neither showed; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Djoliba AC AS Bamako (2015-04-27): awarded 0-1; Djoliba dns; annulled; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — CO Bamako CS Duguwolofila (2015-05-07): CO Bamako excluded; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — AS Olympique de Messira Djoliba AC (2015-05-07): Djoliba excluded; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016
- anulado — Centre Salif Keita AS Avenir de Tombouctou (2015-05-07): both excluded; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016; desclassificado no meio do campeonato, com todos os jogos anulados ("disqualified and all their matches were annulled"); rebaixado à força e readmitido no início de 2016

### 2016

- não jogado — AS Olympique de Messira AS Avenir de Tombouctou (2016-03-17): awarded 1-0, Avenir dns; annulled
- não jogado — AS Avenir de Tombouctou CS Duguwolofila (2016-03-20): awarded 0-1, Avenir dns; annulled
- não jogado — Stade Malien AS Avenir de Tombouctou (2016-04-05)
- não jogado — AS Avenir de Tombouctou AS Nianan (2016-04-12)
- não jogado — US Bougouni AS Avenir de Tombouctou (2016-04-17): awarded 1-0, Avenir dns; annulled

### 2017

- abandonado, sem campeão
- abandonado/suspenso, sem valer — AS Black Stars AS Réal (2017-03-05): abandoned at 1-0 in 63' due to power cut
- não jogado — AS Bamako CO Bamako (2017-10-29): both clubs forfeited
- não jogado — CS Duguwolofila AS Nianan (2017-10-29): Duguwolofila forfeited
- não jogado — Djoliba AC Centre Salif Keita (2017-10-30): both clubs forfeited
- não jogado — Centre Salif Keita CS Duguwolofila (2017-11-03): both clubs forfeited
- não jogado — AS Bakaridjan CO Bamako (2017-11-04): COB forfeited
- não jogado — Djoliba AC AS Bamako (2017-11-08): both clubs forfeited

### 2019/20

- ogol: 248 jogos casados (edição 160472 do ogol, 248 jogos)
- decidido fora de campo — US Bougouni AS Olympique de Messira (2020-01-11): awarded 0-1; originally 1-1
- decidido fora de campo — Djoliba AC Lafia Club (2020-02-16): awarded 3-0, Lafia forfeited
- decidido fora de campo — AS Bakaridjan AS Bamako (2020-08-22): awarded 1-0, AS Bamako forfeited
- decidido fora de campo — AS Performance CS Duguwolofila (2020-08-22): awarded 1-0, Duguwolofila forfeited
- decidido fora de campo — AS Police Djoliba AC (2020-08-22): awarded 1-0, Djoliba forfeited
- decidido fora de campo — Sonni AC Mamahira AC (2020-08-22): awarded 1-0, Mamahira forfeited
- decidido fora de campo — AS Avenir de Tombouctou AS Nianan (2020-08-22): awarded 0-1, Avenir forfeited
- decidido fora de campo — CO Bamako USC Kita (2020-08-22): awarded 0-1, COB forfeited
- decidido fora de campo — Onze Créateurs Centre Salif Keita (2020-08-23): awarded 1-0, CSK forfeited
- não jogado — AS Avenir de Tombouctou Mamahira AC (2020-09-05): both clubs withdrew
- não jogado — AS Bamako Centre Salif Keita (2020-09-05): both clubs withdrew
- não jogado — Centre Salif Keita Mamahira AC (2020-09-08): both clubs withdrew
- não jogado — AS Avenir de Tombouctou AS Bamako (2020-09-08): both clubs withdrew
- não jogado — Mamahira AC AS Bamako (2020-09-11): both clubs withdrew
- não jogado — AS Avenir de Tombouctou Centre Salif Keita (2020-09-11): both clubs withdrew

### 2021

- ogol: 190 jogos casados (edição 154234 do ogol, 192 jogos)
- W.O./pontos para o mandante — Sonni AC CO Bamako (2021-03-28): awarded 0-0 win to Sonni, COB dns

### 2021/22

- ogol: 302 jogos casados (edição 160338 do ogol, 305 jogos)
- placar diferente no ogol — AS Black Stars x AS Police (2022-01-08): RSSSF 1-2, ogol 0-2; fica o da RSSSF
- data diferente no ogol — AS Réal x AS Korofina: RSSSF 2022-05-04, ogol 2022-04-24; fica a da RSSSF
- abandonado/suspenso, sem valer — Onze Créateurs Afrique Football Elite (2022-02-28): abandoned at 0-0 in 48' due to power cut
- não jogado — USFAS CO Bamako (2022-04-04): not played due to boycot referees aggrieved by the aggression of USFAS supporters towards the referees in round 17
- abandonado/suspenso, sem valer — AS Police Afrique Football Elite (2022-04-28): abandoned at 0-0 in 51' due to power cut
- abandonado/suspenso, sem valer — CO Bamako Afrique Football Elite (2022-05-20): abandoned at 0-0 in 74' due to power cut

### 2022/23

- ogol: 233 jogos casados (edição 169989 do ogol, 240 jogos)
- placar diferente no ogol — USC Kita x USFAS (2022-12-21): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Réal x USC Kita (2023-04-27): RSSSF 2-0, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — Binga FC x AS Korofina (2023-05-28): RSSSF 2-2, ogol 2-1; fica o da RSSSF
- placar diferente no ogol — AS Police x Onze Créateurs (2023-07-05): RSSSF 2-3, ogol 1-3; fica o da RSSSF
- abandonado/suspenso, sem valer — Binga FC US Bougouni (2023-02-10): abandoned at 0-0 in 42' due to power cut
- abandonado/suspenso, sem valer — AS Police USFAS (2023-05-12): abandoned at 1-0 in 75' due to power cut

### 2023/24

- ogol: 235 jogos casados (edição 179266 do ogol, 240 jogos)
- tabela publicada x jogos — mali2024:26: Afrique Football Elite tabela [30, 11, 9, 10, 29, 27] jogos [30, 11, 9, 10, 28, 27] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — mali2024:26: AS Black Stars tabela [30, 4, 9, 17, 26, 53] jogos [30, 4, 9, 17, 26, 52] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- provável jogo da diferença: Afrique Football Elite 1-0 AS Black Stars (2023-11-05, mali2024:60); com 2-0 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: AS Black Stars 2-0 Afrique Football Elite (2024-02-09, mali2024:273); com 2-1 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- data diferente no ogol — CO Bamako x USC Kita: RSSSF 2023-11-05, ogol 2023-10-28; fica a da RSSSF
- placar diferente no ogol — USFAS x AS Black Stars (2023-12-22): RSSSF 4-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — AS Réal x Onze Créateurs (2024-01-26): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Stade Malien x US Bougouba (2024-05-09): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- W.O./pontos para o visitante — AS Bakaridjan AS Korofina (2023-11-02): awarded 0-0 win to ASKO; originally 0-0
- W.O./pontos para o mandante — AS Korofina AS Police (2023-11-11): awarded 0-0 win to ASKO; originally 0-1
- W.O./pontos para o visitante — Stade Malien AS Black Stars (2023-12-26): awarded 0-0 win to Black Stars; abandoned at 0-0 in injury time with Black Stars to take a penalty
- decidido fora de campo — AS Black Stars 2-1 Afrique Football Elite (2024-02-09): possibly later awarded 2-0

### 2024/25

- ogol: 181 jogos casados (edição 192802 do ogol, 182 jogos)
- placar diferente no ogol — US Bougouni x US Bougouba (2025-02-08): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- decidido fora de campo — Onze Créateurs Binga FC (2025-02-17): awarded 3-0; originally 1-1, Binga fielded ineligible player (Chaka Coulibaly)

### 2025/26

- ogol: 180 jogos casados (edição 210042 do ogol, 182 jogos)
- placar diferente no ogol — US Bougouba x Onze Créateurs (2026-05-03): RSSSF 0-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Djoliba AC x US Bougouni (2026-05-09): RSSSF 4-0, ogol 2-0; fica o da RSSSF

