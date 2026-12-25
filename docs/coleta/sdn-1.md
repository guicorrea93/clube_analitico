# Campeonato Sudanês (1ª divisão) — coleta de dados

Gerado por `python coleta/sdn-1/importar.py`. Pacote em `data/coleta/sdn-1/pacote/`.

**Edições:** 61, de 1962 a 2026, como a lista de campeões da RSSSF (`soedchamp.html`): até o início dos anos 1990, o playoff entre os campeões provinciais (o "Shield"); depois, a liga nacional. 1963, 1976, 1979 e 1980 sem campeonato; dois campeonatos em 1974; 2022/23 abandonado (sem campeão). Pesquisa de 02/12/2026, aprovada pelo Guilherme.

**Fora do pacote:** a "Super league" de 2024 (3 clubes e 2 jogos em Dar es Salaam, não oficial), a liga de Cartum e o jogo de 1934, a copa e as divisões de baixo.

**Fontes:** RSSSF (lista de campeões, com o vice; páginas por ano: os primeiros colocados de 1992 a 1994 e de 1998, a tabela de 2001, os jogos de 1999 em diante); ogol (conferência, rodada e data); Wikipédia em inglês (tabela das temporadas que têm artigo). A ESPN não tem a liga.

**Clubes:** nomes árabes com hífen; "Al-Merreikh" é o de Omdurman, e os outros Hilal, Merreikh e Ahli levam a cidade ("Al-Hilal de Omdurman": o "Al-Hilal" puro já é o saudita). Regras em `coleta/sdn-1/clubes_sdn.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Pontos 3-1-0 em todas as tabelas.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1962 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Al-Hilal de Omdurman | sem jogos (só o campeão) |
| 1964 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Hilal de Omdurman | sem jogos (só o campeão e o vice) |
| 1965 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Hilal de Omdurman | sem jogos (só o campeão e o vice) |
| 1966 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Al-Hilal de Omdurman | sem jogos (só o campeão) |
| 1967 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Hilal de Omdurman | sem jogos (só o campeão e o vice) |
| 1968 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Mawrada | sem jogos (só o campeão e o vice) |
| 1969 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Burri | sem jogos (só o campeão e o vice) |
| 1970 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Al-Merreikh | sem jogos (só o campeão) |
| 1971 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Merreikh | sem jogos (só o campeão e o vice) |
| 1972 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Merreikh | sem jogos (só o campeão e o vice) |
| 1973 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Al-Merreikh | sem jogos (só o campeão) |
| 1974 (1) | 1 | 0 (0) | 0 | 0 | 0 / 0 | Al-Hilal de Omdurman | sem jogos (só o campeão) |
| 1974 (2) | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Merreikh | sem jogos (só o campeão e o vice) |
| 1975 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Al-Merreikh | sem jogos (só o campeão) |
| 1977 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Merreikh | sem jogos (só o campeão e o vice) |
| 1978 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Al-Merreikh | sem jogos (só o campeão) |
| 1981 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Hilal de Omdurman | sem jogos (só o campeão e o vice) |
| 1982 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Merreikh | sem jogos (só o campeão e o vice) |
| 1983 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Hilal de Omdurman | sem jogos (só o campeão e o vice) |
| 1984 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Hilal de Omdurman | sem jogos (só o campeão e o vice) |
| 1985 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Merreikh | sem jogos (só o campeão e o vice) |
| 1986 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Hilal de Omdurman | sem jogos (só o campeão e o vice) |
| 1987 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Hilal de Omdurman | sem jogos (só o campeão e o vice) |
| 1988 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Hilal de Omdurman | sem jogos (só o campeão e o vice) |
| 1989 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Al-Hilal de Omdurman | sem jogos (só o campeão) |
| 1990 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Merreikh | sem jogos (só o campeão e o vice) |
| 1991 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Hilal de Omdurman | sem jogos (só o campeão e o vice) |
| 1992 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Hilal de Port Sudan | sem jogos (só a classificação incompleta) |
| 1993 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Al-Merreikh | sem jogos (só a classificação incompleta) |
| 1994 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Al-Hilal de Omdurman | sem jogos (só a classificação incompleta) |
| 1995 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Hilal de Omdurman | sem jogos (só o campeão e o vice) |
| 1996 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Hilal de Omdurman | sem jogos (só o campeão e o vice) |
| 1997 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Al-Merreikh | sem jogos (só o campeão e o vice) |
| 1998 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Al-Hilal de Omdurman | sem jogos (só a classificação incompleta) |
| 1999 | 14 | 90 (90) | 197 | 0 | 3 / 0 | Al-Hilal de Omdurman | 2 grupos + fase final |
| 2000 | 14 | 109 (109) | 239 | 0 | 1 / 0 | Al-Merreikh | pontos corridos |
| 2001 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Al-Merreikh | sem jogos (só a tabela final) |
| 2002 | 14 | 14 (14) | 34 | 0 | 0 / 0 | Al-Merreikh | jogos incompletos (só os resultados conhecidos) |
| 2003 | 12 | 22 (22) | 57 | 0 | 0 / 0 | Al-Hilal de Omdurman | jogos incompletos (só os jogos do Al-Hilal) |
| 2004 | 12 | 132 (132) | 318 | 0 | 1 / 0 | Al-Hilal de Omdurman | pontos corridos |
| 2005 | 12 | 133 (133) | 314 | 0 | 1 / 0 | Al-Hilal de Omdurman | pontos corridos + desempate |
| 2006 | 12 | 132 (132) | 338 | 0 | 1 / 0 | Al-Hilal de Omdurman | pontos corridos |
| 2007 | 12 | 132 (132) | 317 | 0 | 1 / 0 | Al-Hilal de Omdurman | pontos corridos |
| 2008 | 12 | 134 (134) | 353 | 0 | 1 / 0 | Al-Merreikh | pontos corridos + desempate |
| 2009 | 13 | 158 (158) | 410 | 21 | 1 / 0 | Al-Hilal de Omdurman | pontos corridos + desempate |
| 2010 | 14 | 183 (183) | 441 | 0 | 1 / 0 | Al-Hilal de Omdurman | pontos corridos |
| 2011 | 14 | 182 (182) | 438 | 0 | 1 / 0 | Al-Merreikh | pontos corridos |
| 2012 | 14 | 182 (182) | 440 | 0 | 1 / 0 | Al-Hilal de Omdurman | pontos corridos |
| 2013 | 14 | 182 (182) | 386 | 0 | 1 / 0 | Al-Merreikh | pontos corridos |
| 2014 | 14 | 182 (182) | 398 | 0 | 1 / 0 | Al-Hilal de Omdurman | pontos corridos |
| 2015 | 15 | 211 (211) | 443 | 0 | 1 / 0 | Al-Merreikh | pontos corridos |
| 2016 | 18 | 306 (306) | 664 | 0 | 1 / 0 | Al-Hilal de Omdurman | pontos corridos |
| 2017 | 18 | 306 (306) | 692 | 0 | 1 / 0 | Al-Hilal de Omdurman | pontos corridos |
| 2018 | 18 | 290 (290) | 637 | 0 | 4 / 0 | Al-Merreikh | 2 grupos + grupos do título e do rebaixamento |
| 2018/19 | 16 | 168 (168) | 385 | 0 | 4 / 0 | Al-Merreikh | 2 grupos + grupos do título e do rebaixamento |
| 2019/20 | 17 | 272 (272) | 624 | 0 | 1 / 0 | Al-Merreikh | pontos corridos |
| 2020/21 | 16 | 240 (240) | 481 | 0 | 1 / 0 | Al-Hilal de Omdurman | pontos corridos |
| 2022 | 16 | 242 (242) | 484 | 0 | 1 / 0 | Al-Hilal de Omdurman | pontos corridos |
| 2022/23 | 18 | 234 (234) | 501 | 0 | 1 / 0 | — | temporada não terminada |
| 2025 | 23 | 113 (113) | 225 | 0 | 5 / 0 | Al-Hilal de Omdurman | 4 grupos + fase final |
| 2026 | 26 | 148 (148) | 346 | 0 | 5 / 0 | Al-Hilal de Omdurman | 4 grupos + fase final |

## Conferência e correções, edição a edição

### 1962

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1964

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1965

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1966

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1967

- A lista de campeões da Wikipédia em inglês ("Championship history", sem vice) começa em 1965 e diverge da RSSSF nos anos 1960 e 1970 (um ano deslocada em 1967 a 1969; 1971, 1975 e 1978 cancelados; 1973 do Al-Hilal). Fica a RSSSF, que dá o campeão e o vice de cada ano (escopo aprovado).
- a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- campeão diferente na Wikipédia: Al-Mawrada (RSSSF: Al-Hilal de Omdurman)

### 1968

- A lista de campeões da Wikipédia em inglês ("Championship history", sem vice) começa em 1965 e diverge da RSSSF nos anos 1960 e 1970 (um ano deslocada em 1967 a 1969; 1971, 1975 e 1978 cancelados; 1973 do Al-Hilal). Fica a RSSSF, que dá o campeão e o vice de cada ano (escopo aprovado).
- a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- campeão diferente na Wikipédia: Burri (RSSSF: Al-Mawrada)

### 1969

- A lista de campeões da Wikipédia em inglês ("Championship history", sem vice) começa em 1965 e diverge da RSSSF nos anos 1960 e 1970 (um ano deslocada em 1967 a 1969; 1971, 1975 e 1978 cancelados; 1973 do Al-Hilal). Fica a RSSSF, que dá o campeão e o vice de cada ano (escopo aprovado).
- a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- campeão diferente na Wikipédia: Al-Hilal de Omdurman (RSSSF: Burri)

### 1970

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1971

- A lista de campeões da Wikipédia em inglês ("Championship history", sem vice) começa em 1965 e diverge da RSSSF nos anos 1960 e 1970 (um ano deslocada em 1967 a 1969; 1971, 1975 e 1978 cancelados; 1973 do Al-Hilal). Fica a RSSSF, que dá o campeão e o vice de cada ano (escopo aprovado).
- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1972

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1973

- A lista de campeões da Wikipédia em inglês ("Championship history", sem vice) começa em 1965 e diverge da RSSSF nos anos 1960 e 1970 (um ano deslocada em 1967 a 1969; 1971, 1975 e 1978 cancelados; 1973 do Al-Hilal). Fica a RSSSF, que dá o campeão e o vice de cada ano (escopo aprovado).
- a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- campeão diferente na Wikipédia: Al-Hilal de Omdurman (RSSSF: Al-Merreikh)

### 1974 (1)

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1974 (2)

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1975

- A lista de campeões da Wikipédia em inglês ("Championship history", sem vice) começa em 1965 e diverge da RSSSF nos anos 1960 e 1970 (um ano deslocada em 1967 a 1969; 1971, 1975 e 1978 cancelados; 1973 do Al-Hilal). Fica a RSSSF, que dá o campeão e o vice de cada ano (escopo aprovado).
- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1977

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1978

- A lista de campeões da Wikipédia em inglês ("Championship history", sem vice) começa em 1965 e diverge da RSSSF nos anos 1960 e 1970 (um ano deslocada em 1967 a 1969; 1971, 1975 e 1978 cancelados; 1973 do Al-Hilal). Fica a RSSSF, que dá o campeão e o vice de cada ano (escopo aprovado).
- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1981

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1982

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1983

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1984

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1985

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1986

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1987

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1988

- As Wikipédias en, fr e ar dão o Al-Mawrada campeão; a RSSSF dá o Al-Hilal de Omdurman, com o Al-Merreikh vice. Fica a RSSSF (decisão D-44 do Guilherme, 09/12/2026), com esta nota.
- a RSSSF só traz o campeão (e o vice, quando a lista o dá); as Wikipédias en, fr e ar dão o Al-Mawrada (Al-Mourada) campeão; aqui vale a RSSSF (Al-Hilal de Omdurman, com o Al-Merreikh vice), decisão D-44
- campeão diferente na Wikipédia: Al-Mawrada (RSSSF: Al-Hilal de Omdurman)

### 1989

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1990

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1991

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1992

- a RSSSF só traz os primeiros colocados

### 1993

- a RSSSF só traz os primeiros colocados

### 1994

- a RSSSF só traz os primeiros colocados

### 1995

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1996

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1997

- a RSSSF só traz o campeão (e o vice, quando a lista o dá)

### 1998

- a RSSSF só traz os primeiros colocados

### 1999

- decidido fora de campo — Al-Merreikh Al-Mawrada (1999-06-14): awarded 0-2, Merreikh dns; data entre 14/06/1999 e 15/06/1999 (a página dá só o intervalo)
- decidido fora de campo — Al-Merreikh Hay Al-Arab (1999-06-19): awarded 0-2, Merreikh dns

### 2000

- sem ocorrências

### 2001

- a RSSSF só traz a tabela final

### 2002

- jogos incompletos (só os resultados conhecidos)

### 2003

- jogos incompletos (só os jogos do Al-Hilal)

### 2004

- sem ocorrências

### 2005

- sem ocorrências

### 2006

- sem ocorrências

### 2007

- sem ocorrências

### 2008

- ogol: 130 jogos casados (edição 5394 do ogol, 132 jogos)
- placar diferente no ogol — Jazeerat Al-Feel x Al-Hilal de Port Sudan (2008-02-27): RSSSF 2-1, ogol 1-1; fica o da RSSSF

### 2009

- ogol: 156 jogos casados (edição 5694 do ogol, 156 jogos)
- corrigido — Al-Hilal de Kaduqli x Hay Al-Arab (2009-03-14): placar diferente na Wikipédia (nota)
- corrigido — Al-Ahli de Wad Medani x Hay Al-Arab (2009-08-19): placar diferente na Wikipédia e no ogol (nota)
- data diferente no ogol — Al-Nil de Hasahisa x Al-Ittihad de Wad Medani: RSSSF 2009-04-18, ogol 2009-04-09; fica a da RSSSF
- data diferente no ogol — Al-Hilal de Kaduqli x Al-Ahli de Wad Medani: RSSSF 2009-04-09, ogol 2009-04-18; fica a da RSSSF
- placar diferente no ogol — Al-Ahli de Wad Medani x Hay Al-Arab (2009-08-19): RSSSF 1-1, ogol 1-0; fica o da RSSSF
- decidido fora de campo — Al-Shimali de Atbara Al-Hilal de Port Sudan (2009-03-09): awarded 0-2, originally 1-0; Shimali used suspended player

### 2010

- ogol: 182 jogos casados (edição 21487 do ogol, 182 jogos)
- abandonado/suspenso, sem valer — Al-Merreikh Al-Amal de Atbara (2010-03-06): abandoned after Endurance Idahor (Merreikh) collapsed on the field and died, 25 years young, shortly after. RIP

### 2011

- sem ocorrências

### 2012

- decidido fora de campo — Al-Hilal de Kaduqli Al-Merreikh (2012-10-28): awarded 0-2, Hilal K dns

### 2013

- sem ocorrências

### 2014

- decidido fora de campo — Al-Nil de Hasahisa Al-Khartoum (2014-07-20): awarded 0-3; originally 0-0, Nil used suspended player
- decidido fora de campo — Al-Nsor Al-Ahli de Cartum (2014-10-22): awarded 3-0; originally 0-0; Ahli fielded suspended player

### 2015

- anulado — Al-Merreikh 2-0 Al-Amal de Atbara (2015-03-09): annulled
- decidido fora de campo — Al-Merreikh Al-Amal de Atbara (2015-10-20): awarded 2-0, Amal forfeited
- decidido fora de campo — Al-Amal de Atbara Al-Merreikh (2015-10-27): awarded 0-2, Amal forfeited
- decidido fora de campo — Al-Hilal de Kaduqli Al-Merreikh (2015-08-27): awarded 0-2, originally 0-0; Hilal used suspended player
- decidido fora de campo — Al-Hilal de Al-Fasher Al-Hilal de Omdurman (2015-11-05): awarded 2-0, Hilal (Om.) forfeited
- decidido fora de campo — Al-Merghani Al-Ahli de Shendi (2015-10-21): awarded 0-2, Merghani forfeited
- decidido fora de campo — Al-Hilal de Omdurman Al-Merreikh de Al-Fasher (2015-10-27): awarded 0-2, Hilal forfeited
- decidido fora de campo — Al-Merreikh Al-Hilal de Omdurman (2015-11-22): awarded 2-0, Hilal forfeited

### 2016

- decidido fora de campo — Al-Hilal de Al-Fasher Al-Ahli de Wad Medani (2016-03-21): awarded 0-2; originally 1-1, Hilal used ineligible player
- decidido fora de campo — Al-Ahli de Wad Medani Al-Hilal de Omdurman (2016-07-29): awarded 0-2, Ahli walked off

### 2017

- sem ocorrências

### 2018

- ogol: 51 jogos casados (edição 130096 do ogol, 56 jogos)
- data diferente no ogol — Al-Merreikh x Al-Khartoum: RSSSF 2018-08-19, ogol 2018-08-10; fica a da RSSSF
- decidido fora de campo — Al-Hilal de El Obeid Hay Al-Wadi (2018-05-21): awarded 3-0, Hay Al-Wadi dns or walked off
- decidido fora de campo — Al-Hilal de Omdurman Al-Ahli de Merowe (2018-08-23): awarded 3-0
- decidido fora de campo — Al-Merreikh de Al-Fasher Al-Merreikh (2018-10-03): awarded 0-2 by CAS on 20 Feb 2020 due to suspended player Merreikh Al-Fasher; originally 2-1

### 2018/19

- Os jogos da fase final e do grupo do rebaixamento anteriores a 20/06 foram anulados ("all matches played prior to Jun 20 were annulled") e ficam fora do pacote.
- ogol: 27 jogos casados (edição 141485 do ogol, 28 jogos)
- data diferente no ogol — Al-Khartoum x Hay Al-Wadi: RSSSF 2019-06-27, ogol 2019-06-20; fica a da RSSSF
- data diferente no ogol — Al-Hilal de Omdurman x Al-Hilal de El Obeid: RSSSF 2019-06-27, ogol 2019-06-20; fica a da RSSSF
- data diferente no ogol — Al-Shorta Al-Qadarif x Al-Merreikh de Al-Fasher: RSSSF 2019-06-27, ogol 2019-06-20; fica a da RSSSF
- decidido fora de campo — Al-Merreikh Al-Shorta Al-Qadarif (2019-06-20): awarded 2-0, Shorta dns}
- decidido fora de campo — Al-Hilal de El Obeid Hay Al-Wadi (2019-06-20): awarded 2-0, Hay Al-Wadi dns
- decidido fora de campo — Al-Ahli de Shendi Al-Merreikh de Al-Fasher (2019-06-20): awarded 2-0, Merreikh dns

### 2019/20

- ogol: 271 jogos casados (edição 164768 do ogol, 272 jogos)
- decidido fora de campo — Al-Merreikh Al-Hilal de Omdurman (2019-11-23): awarded 2-0; abandoned at 2-1
- decidido fora de campo — Al-Hilal de Kaduqli Al-Hilal de Al-Fasher (2020-10-01): awarded 2-0; originally 2-2, Hilal Al-Fasher used ineligible player
- decidido fora de campo — Al-Hilal de El Obeid Al-Merreikh de Al-Fasher (2020-10-01): awarded 2-0; originally 1-1, Merreikh Al-Fasher used ineligible player

### 2020/21

- ogol: 240 jogos casados (edição 164769 do ogol, 240 jogos)
- decidido fora de campo — Al-Hilal de Kaduqli Hay Al-Wadi (2021-01-01): awarded 0-2; originally 0-0; Hilal Kd used suspended player
- decidido fora de campo — Hay Al-Arab Al-Hilal de Port Sudan (2021-02-03): awarded 2-0; originally 2-2
- decidido fora de campo — Tuti Al-Hilal de Omdurman (2021-08-12): awarded 0-2; originally 2-2, Tuti fielded ineligible player
- decidido fora de campo — Al-Merreikh de Al-Fasher Al-Merreikh (2021-09-24): awarded 0-2, Merreikh Fa forfeited
- decidido fora de campo — Al-Hilal de Kaduqli Al-Hilal de Omdurman (2021-09-24): awarded 0-2, Hilal Kd forfeited

### 2022

- ogol: 240 jogos casados (edição 175496 do ogol, 240 jogos)
- anulado — Al-Hilal de Omdurman 0-0 Al-Ahli de Cartum (2022-03-04): annulled; to be replayed
- decidido fora de campo — Hay Al-Wadi Tuti (2022-03-25): awarded 0-3
- abandonado/suspenso, sem valer — Al-Merreikh Hay Al-Wadi (2022-06-17): abandoned at 0-0 in 79'

### 2022/23

- abandonado (guerra civil), sem campeão
- ogol: 233 jogos casados (edição 202850 do ogol, 261 jogos)
- corrigido — None x None (2023-04-13): nota ("Rounds ... not played") lida como jogo
- placar diferente no ogol — Hay Al-Arab x Al-Falah de Atbara (2022-12-03): RSSSF 2-0, ogol 0-2; fica o da RSSSF
- placar diferente no ogol — Al-Hilal de Al-Fasher x Kober (2022-12-04): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Al-Hilal de Omdurman x Haidub (2022-12-10): RSSSF 3-2, ogol 2-3; fica o da RSSSF
- placar diferente no ogol — Al-Ahli de Shendi x Kober (2023-03-11): RSSSF 1-2, ogol 0-2; fica o da RSSSF
- decidido fora de campo — Tuti Al-Shorta Al-Qadarif (2022-10-29): awarded 2-0; originally 0-1

### 2025

- Três clubes empataram com 14 pontos na fase final; a ordem é a do confronto direto (RSSSF). O ogol não tem o Al-Merreikh de El Obeid x Al-Merreikh dado 0-3 (jogador irregular) e põe o Al-Ahli de Wad Medani em 2º: o vice fica com a RSSSF, a única fonte que dá a ordem.
- ogol: 97 jogos casados (edição 202849 do ogol, 124 jogos)
- placar diferente no ogol — Haidub x Al-Merreikh de El Obeid (2025-01-14): RSSSF 1-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Kober x Hay Al-Wadi (2025-01-16): RSSSF 1-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Al-Merghani x Al-Hilal de Al-Manaqil (2025-01-18): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Al-Amal de Atbara x Al-Falah de Atbara (2025-01-20): RSSSF 0-0, ogol 2-2; fica o da RSSSF
- placar diferente no ogol — Al-Hilal de Port Sudan x Al-Shorta Al-Qadarif (2025-02-02): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- não jogado — Al-Hilal de Al-Manaqil Wad Nobawi (2025-01-11): annulled; Wad Nobawi forfeited
- não jogado — Wad Nobawi Al-Shorta Al-Qadarif (2025-01-14): annulled; Wad Nobawi forfeited
- não jogado — Al-Hilal de Port Sudan Wad Nobawi (2025-01-18): annulled; Wad Nobawi forfeited
- decidido fora de campo — Al-Rabta de Kosti Al-Merreikh de El Obeid (2025-01-27): awarded 0-3; originally 1-0; Rabta fielded suspended player
- decidido fora de campo — Al-Merreikh de Nyala Al-Zamala (2025-02-04): awarded 0-3; originally 1-1; Nyala fielded ineligible player
- decidido fora de campo — Al-Ahli de Wad Medani Al-Ahli de Cartum (2025-01-16): awarded 2-0, Ahli Khartoum dns
- decidido fora de campo — Al-Merreikh de El Obeid Al-Merreikh (2025-07-07): awarded 0-3; originally 1-1, Merreikh Obayed fielded ineligible player (Muhammad Al-Tayeb Muhammad Ahmed)

### 2026

- O clássico de 10/06 (Al-Merreikh 0-1 Al-Hilal) foi dado 2-0 ao Al-Merreikh em 13/07 (o Al-Hilal escalou 8 estrangeiros; o limite é 5), e a RSSSF dá o título ao Al-Merreikh. Em novembro de 2026 o comitê de recursos da federação anulou essa decisão: vale o 0-1 de campo, e o Al-Hilal é o campeão, como no ogol, na Wikipédia e nas notícias (goal.com, panafricafootball.com). O Al-Merreikh recorreu ao CAS; se o CAS mudar, a correção sai (explicacoes.py).
- ogol: 118 jogos casados (edição 213128 do ogol, 148 jogos)
- corrigido — Al-Merreikh x Al-Hilal de Omdurman (2026-06-10): a RSSSF parou na decisão de julho (2-0, título do Al-Merreikh); ogol, Wikipédia e as notícias de novembro (goal.com, panafricafootball.com) dão o 1-0 de campo e o título ao Al-Hilal; o recurso ao CAS segue pendente
- placar diferente no ogol — Al-Rabta de Kosti x Al-Ahli de Cartum (2026-01-12): RSSSF 0-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Umm Mughad x Al-Hilal de Al-Manaqil (2026-01-28): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Al-Ahli de Cartum x Al-Merreikh de Kosti (2026-02-06): RSSSF 2-1, ogol 1-5; fica o da RSSSF
- placar diferente no ogol — Al-Shorta Al-Qadarif x Kober (2026-02-14): RSSSF 2-0, ogol 1-0; fica o da RSSSF
- decidido fora de campo — Al-Ahli de Merowe Al-Merreikh II (2026-01-11): awarded 2-0, originally 1-2
- decidido fora de campo — Hay Al-Wadi Al-Fajr de El Obeid (2026-02-06): awarded 2-0; originally 2-3
- decidido fora de campo — Al-Hilal de Al-Fasher Al-Falah de Atbara (2026-06-02): awarded 3-0, Falah dns

