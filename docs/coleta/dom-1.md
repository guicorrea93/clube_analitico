# Campeonato Dominicano (Campeonato Nacional / Liga Mayor / Liga Dominicana de Fútbol) — coleta de dados

Gerado por `python coleta/dom-1/importar.py`. Pacote em `data/coleta/dom-1/pacote/`.

**Edições:** 48, uma por título, como a lista de campeões da RSSSF (`domrepchamp.html`). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A: tudo): o Campeonato Nacional de 1970 a 2000/01 (os anos "not known", 1979-80 e 1982-83, e o "no competition" de 1996 não têm edição); a Liga Mayor de 2001/02 a 2014 (2003/04, 2005/06 e 2007/08 sem competição) e o Campeonato Nacional de 2005 e 2006, o mais alto nesses anos sem Liga Mayor (os de 2001/02 a 2003/04 eram o 2º nível e ficam de fora); a Liga Dominicana de Fútbol de 2015 a 2025/26. A 2026/27 (`domrep2027.html`) fica para depois da final.

**Edições sem jogos (29) e com parte dos jogos (2):** de 1970 a 2000/01, 2001/02, 2002/03 e 2004/05 só o campeão (a RSSSF não tem páginas; 1994 com o vice); 2006, parte da 1ª fase e o mata-mata.

**Fonte:** RSSSF (`data/coleta/dom-1/rsssf/`). A ESPN não cobre a liga; o ogol só para os escudos.

**Clubes:** nomes e identidades no começo de `coleta/dom-1/clubes_dom.py` (CD/Deportivo/Atlético Pantoja; Barcelona FC = Barcelona Atlético; Escuela Jorge Bauger = Bauger FC; Don Bosco (Moca) = Moca FC; Don Bosco (Jarabacoa) = SDB Jarabacoa = Jarabacoa FC; San Cristóbal FC e Atlético San Cristóbal, Domingo Savio e Atlético Vega Real separados). Homônimos de clubes do banco levam o país: Sporting (República Dominicana), Santos (República Dominicana), San Cristóbal FC (República Dominicana), Atlético San Cristóbal (República Dominicana).

**Pontos:** 3 por vitória.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1970 | 0 | 0 (0) | 0 | 0 | 0 / 0 | España FC | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1971 | 0 | 0 (0) | 0 | 0 | 0 / 0 | España FC | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1972 | 0 | 0 (0) | 0 | 0 | 0 / 0 | PUCMM | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1973 | 0 | 0 (0) | 0 | 0 | 0 / 0 | PUCMM | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1974 | 0 | 0 (0) | 0 | 0 | 0 / 0 | PUCMM | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1975 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Moca FC | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1976 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Moca FC | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1977 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Moca FC | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1978 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Moca FC | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1981 | 0 | 0 (0) | 0 | 0 | 0 / 0 | UASD | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1984 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Moca FC | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1985 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Moca FC | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1986 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Moca FC | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1987 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Moca FC | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1988 | 0 | 0 (0) | 0 | 0 | 0 / 0 | UASD | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1989 | 0 | 0 (0) | 0 | 0 | 0 / 0 | UASD | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1990 | 0 | 0 (0) | 0 | 0 | 0 / 0 | UASD | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1991 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Bancredicard | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1992 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Bancredicard | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1993 | 0 | 0 (0) | 0 | 0 | 0 / 0 | San Cristóbal FC (República Dominicana) | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1994 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Bancredicard | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1995 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Moca FC | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1997 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Santos (República Dominicana) | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1998 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Domingo Savio | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 1999 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Moca FC | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 2000/01 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Atlético Pantoja | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 2001/02 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Baninter | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 2002/03 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Baninter | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 2004/05 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Atlético Pantoja | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 2005 | 13 | 49 (49) | 148 | 1 | 0 / 0 | Jarabacoa FC | RSSSF (domrep06) |
| 2006 | 17 | 34 (34) | 157 | 6 | 0 / 0 | La Vega | lista de campeões da RSSSF (domrepchamp.html; campeão e vice) |
| 2007 | 8 | 81 (80) | 230 | 183 | 0 / 1 | Barcelona Atlético | RSSSF (domrep07a) |
| 2009 | 7 | 42 (42) | 109 | 75 | 1 / 0 | Atlético Pantoja | RSSSF (domrep09) |
| 2010 | 8 | 84 (79) | 208 | 0 | 1 / 0 | Moca FC | RSSSF (domrep2010) |
| 2011/12 | 5 | 30 (29) | 114 | 100 | 1 / 0 | Atlético Pantoja | RSSSF (domrep2011) |
| 2012/13 | 8 | 56 (56) | 185 | 0 | 1 / 0 | Moca FC | RSSSF (domrep2013) |
| 2014 | 12 | 66 (66) | 217 | 7 | 2 / 0 | Moca FC | RSSSF (domrep2014 + jogos da fase final) |
| 2015 | 10 | 96 (95) | 268 | 4 | 1 / 0 | Atlético Pantoja | RSSSF (domrep2015 + jogos da fase final) |
| 2016 | 10 | 95 (95) | 222 | 4 | 1 / 0 | Barcelona Atlético | RSSSF (domrep2016 + jogos da fase final) |
| 2017 | 10 | 95 (95) | 239 | 0 | 1 / 0 | Atlántico FC | RSSSF (domrep2017 + jogos da fase final) |
| 2018 | 12 | 152 (152) | 424 | 1 | 2 / 0 | Cibao FC | RSSSF (domrep2018 + jogos da fase final) |
| 2019 | 11 | 122 (122) | 270 | 7 | 2 / 0 | Atlético Pantoja | RSSSF (domrep2019 + jogos da fase final) |
| 2020 | 8 | 32 (32) | 85 | 0 | 1 / 0 | Universidad O&M | RSSSF (domrep2020 + jogos da fase final) |
| 2021 | 10 | 126 (126) | 320 | 6 | 2 / 0 | Cibao FC | RSSSF (domrep2021 + jogos da fase final) |
| 2022 | 8 | 92 (92) | 236 | 0 | 2 / 0 | Cibao FC | RSSSF (domrep2022 + jogos da fase final) |
| 2023 | 9 | 109 (109) | 257 | 3 | 2 / 0 | Cibao FC | RSSSF (domrep2023 + jogos da fase final) |
| 2024 | 8 | 121 (120) | 340 | 0 | 2 / 0 | Cibao FC | RSSSF (domrep2024 + jogos da fase final) |
| 2025/26 | 10 | 141 (141) | 376 | 0 | 2 / 0 | Salcedo FC | RSSSF (domrep2025 + jogos da fase final) |

## Conferência e correções, edição a edição

### 1970

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1971

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1972

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1973

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1974

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1975

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1976

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1977

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1978

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1981

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1984

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1985

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1986

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1987

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1988

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1989

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1990

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1991

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1992

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1993

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1994

- campeão e vice pela lista da RSSSF ("Bancredicard bt Baninter": a final, sem placar)
- só o campeão e o vice (lista da RSSSF: "Bancredicard bt Baninter", a final sem placar)

### 1995

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1997

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1998

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 1999

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 2000/01

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada (32ª edição)

### 2001/02

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 2002/03

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 2004/05

- só o campeão (lista da RSSSF, domrepchamp.html): a RSSSF não tem página desta temporada

### 2005

- Campeonato Nacional (XXXVI Torneo Nacional): sem Liga Mayor em 2005, a competição mais alta do ano (nota da lista da RSSSF); 1ª fase por zonas (Norte e Sur), quartas, semifinais, 3º lugar e final
- a página não tem todos os jogos da Zona Sur ("Sporting and Bayaguana apparently have various matches in hand") e as tabelas finais só têm os pontos: as tabelas depois da 2ª rodada ficam fora da conferência
- semifinais Jarabacoa bt Sporting e Bayaguana bt La Romana: vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- tabela domrep06:44 fora da conferência: tabela da Zona Norte depois da 2ª rodada
- tabela domrep06:53 fora da conferência: tabela da Zona Sur depois da 2ª rodada
- decidido fora de campo — Bayaguana Delfines del Este (2005-09-04): awarded 0-2, Bayaguana dns
- abandonado/suspenso, sem valer — Flamingo de Mendoza Bayaguana (2005-09-11): abandoned at 2-2, Flamingo protested
- vitória do mandante sem placar conhecido — San Cristóbal FC (República Dominicana) Flamingo de Mendoza (2005-09-18)
- abandonado/suspenso, sem valer — Salcedo Jarabacoa FC (2005-10-16): abandoned at 0-1 due to rain
- decidido fora de campo — Sporting (República Dominicana) UCE (2005-11-26): awarded 3-0, UCE dns
- vitória do mandante sem placar conhecido — Jarabacoa FC Sporting (República Dominicana) (2005-12-10)
- vitória do mandante sem placar conhecido — Bayaguana Delfines del Este (2005-12-10)

### 2006

- Campeonato Nacional (XXXVII Torneo Nacional): sem Liga Mayor em 2006, a competição mais alta do ano; a página tem só três rodadas e algumas datas da 1ª fase (por zona, sem tabelas) e o mata-mata; a classificação é o campeão (La Vega) e o vice da final (San Cristóbal)
- "Under-17" (Zona Este) é a seleção sub-17 da República Dominicana

### 2007

- Moca x Jarabacoa "drw" (empate sem placar): fica de fora (os empates sem placar não entram), e a tabela publicada, que conta o jogo, diverge do Moca FC e do Jarabacoa FC em um empate
- Casa España bt Dep. Pantoja e Barcelona bt Jarabacoa: vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- campeão Barcelona FC, vice Deportivo Pantoja ("Runners-Up" da página e a tabela)
- tabela publicada x jogos — domrep07a:19: Moca FC tabela [20, 10, 6, 4, 41, 22] jogos [19, 10, 5, 4, 41, 22] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — domrep07a:19: Jarabacoa FC tabela [20, 9, 4, 7, 29, 21] jogos [19, 9, 3, 7, 29, 21] — faltam 1 jogo(s) do clube na página
- vitória do mandante sem placar conhecido — Casa de España Atlético Pantoja (s/d)
- vitória do mandante sem placar conhecido — Barcelona Atlético Jarabacoa FC (2007-08-29)
- não jogado — Casa de España Montellano (2007-10-07): Montellano dns
- não jogado — Jarabacoa FC Barcelona Atlético (2007-10-07): referees dns

### 2009

- sem ocorrências

### 2010

- "remaining matches not played due to irrelevance": os jogos que faltavam não foram jogados (n/p)
- decidido fora de campo — San Cristóbal FC (República Dominicana) Universidad O&M (2010-06-20): apparently awarded 0-2;
- não jogado — Bauger FC Atlético Pantoja (2010-09-22)
- não jogado — Bauger FC Jarabacoa FC (2010-10-31)
- não jogado — San Cristóbal FC (República Dominicana) Barcelona Atlético (2010-10-31)
- não jogado — Domingo Savio Moca FC (2010-10-31)
- não jogado — Atlético Pantoja Universidad O&M (2010-10-31)

### 2011/12

- não jogado — Universidad O&M San Cristóbal FC (República Dominicana) (2012-03-11)

### 2012/13

- sem ocorrências

### 2014

- não jogado — Domingo Savio Jarabacoa FC (2014-06-18)

### 2015

- decidido fora de campo — Atlético San Cristóbal (República Dominicana) Moca FC (2015-04-26): awarded 0-3; abandoned at 1-1 due to
- abandonado/suspenso, sem valer — Atlético Vega Real Barcelona Atlético (2015-05-31): abandoned at 0-0 at half-time

### 2016

- sem ocorrências

### 2017

- sem ocorrências

### 2018

- decidido fora de campo — Atlético Vega Real Delfines del Este (2018-07-28): awarded 3-0, Delfines dns due to player strike

### 2019

- Apertura e Clausura são fases da edição; a Gran Final entre os campeões dos dois (Atlético Pantoja x Cibao FC) decide o título; a Tabla Anual fica fora do trecho

### 2020

- sem ocorrências

### 2021

- sem ocorrências

### 2022

- decidido fora de campo — Jarabacoa FC Atlético Vega Real (2022-08-07): awarded 0-3; abandoned at 1-2

### 2023

- sem ocorrências

### 2024

- abandonado/suspenso, sem valer — Atlético Vega Real Atlético Pantoja (2024-04-26): abandoned in 36' due to
- decidido fora de campo — Atlántico FC Universidad O&M (2024-06-15): awarded 0-3; abandoned at 0-1 in 45+3'

### 2025/26

- Atlético San Cristóbal excluído pela FIFA (manipulação de resultados) no meio da temporada: os jogos que faltavam foram dados aos adversários (3-0)
- decidido fora de campo — Jarabacoa FC Atlético Pantoja (2025-08-29): awarded 0-2; originally 0-4, Jarabacoa
- decidido fora de campo — Moca FC Atlético San Cristóbal (República Dominicana) (2025-11-22): awarded 3-0
- decidido fora de campo — Atlántico FC Atlético San Cristóbal (República Dominicana) (2025-11-29): awarded 3-0
- decidido fora de campo — Atlético San Cristóbal (República Dominicana) Universidad O&M (2025-12-07): awarded 0-3
- decidido fora de campo — Jarabacoa FC Atlético San Cristóbal (República Dominicana) (2025-12-13): awarded 3-0
- decidido fora de campo — Atlético San Cristóbal (República Dominicana) Delfines del Este (2025-12-18): awarded 0-3

