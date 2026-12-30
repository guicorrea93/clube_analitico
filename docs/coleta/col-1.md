# Campeonato Colombiano (1ª divisão) — coleta de dados

Gerado por `python coleta/col-1/importar.py`. Pacote em `data/coleta/col-1/pacote/`.

**Edições:** 101, uma por título de campeão colombiano da 1ª divisão, de 1948 a 2025, como na lista de campeões da RSSSF (`colchamp.html`) e na Wikipédia em inglês. Até 2001 um campeão por ano: de 1968 em diante, Apertura e Finalización (e os quadrangulares, hexagonais e octogonais finais) são fases da edição anual. 1989 entra sem campeão (a fase final foi suspensa depois do assassinato do árbitro Álvaro Ortega); 1995 foi o torneio de transição e 1995/96 e 1996/97 seguiram o calendário europeu. De 2002 em diante, Apertura e Finalización dão título cada um: uma edição por torneio (em 2020 só houve o Apertura).

**Edições sem jogos (6):** 1987 e 1991-1995. Nenhuma fonte pública que achamos tem os jogos desses anos (a RSSSF e a Wikipédia trazem só as tabelas; o ogol tem as edições vazias). Elas entram com a tabela final da RSSSF como classificação e o campeão. Em 1986 a Wikipédia traz só parte do octogonal final.

**Fora do pacote:** a Copa Colombia, a Superliga, as liguillas, o Torneo Adecuación 1997 e os jogos de promoção.

**Fontes:** RSSSF (uma página por temporada, `data/coleta/col-1/rsssf/`: base de jogos de 1995/96 em diante, menos 2011, 2012 e 2025, com fases, grupos, rodadas, datas e autores dos gols; as tabelas das páginas de todos os anos são a conferência); Wikipédia em espanhol (páginas "Campeonato colombiano <ano>" e "Torneo Apertura <ano> (Colombia)": jogos de 1948-1986, 1988-1990, 2011, 2012 e 2025, por rodada ou em tabela de confrontos, sem autores dos gols, e as finais com data e estádio); ESPN (liga `col.1`, 2005 em diante: hora, estádio, público, gols com minuto e cartões); Wikipédia em inglês (lista de campeões, segunda fonte do campeão). O ogol não tem os jogos da liga colombiana.

**Clubes:** Deportes Caldas (campeão em 1950) entra como Once Caldas, como a RSSSF e o próprio clube contam; Atlético Municipal é o Atlético Nacional; Cristal Caldas, o Once Caldas; Itagüí, o Águilas Doradas; La Equidad, o Internacional de Bogotá (2025); Alianza Petrolera, o Alianza FC (2024). Homônimos de outros países levam a cidade: Libertad de Barranquilla, Universidad Nacional de Bogotá, Boca Juniors de Cali, Huracán de Medellín.

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). Jogo decidido no tribunal leva o placar dado (`awd`). Autores dos gols só entram quando a soma bate com o placar (senão ficam em `gols_texto`). Com a ESPN, os gols levam o minuto. Pontos por vitória: 2 até 1994 e 3 a partir de 1995 (as tabelas de vários anos têm pontos de bônus, que vão em `ajuste_pontos`).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1948 | 10 | 90 (90) | 409 | 0 | 0 / 1 | Independiente Santa Fe | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1949 | 14 | 184 (184) | 820 | 0 | 1 / 1 | Millonarios | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1950 | 16 | 240 (240) | 991 | 0 | 0 / 1 | Once Caldas | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1951 | 18 | 306 (306) | 1250 | 0 | 0 / 2 | Millonarios | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1952 | 15 | 209 (210) | 767 | 0 | 0 / 1 | Millonarios | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1953 | 12 | 132 (132) | 535 | 0 | 1 / 0 | Millonarios | RSSSF (col53) |
| 1954 | 10 | 86 (86) | 350 | 0 | 0 / 1 | Atlético Nacional | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1955 | 10 | 135 (135) | 507 | 0 | 1 / 0 | Independiente Medellín | RSSSF (col55) |
| 1956 | 13 | 156 (156) | 625 | 0 | 0 / 1 | Deportes Quindío | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1957 | 12 | 211 (211) | 695 | 0 | 0 / 1 | Independiente Medellín | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1958 | 10 | 180 (180) | 644 | 0 | 0 / 1 | Independiente Santa Fe | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1959 | 12 | 261 (261) | 916 | 0 | 1 / 1 | Millonarios | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1960 | 12 | 264 (264) | 815 | 0 | 0 / 1 | Independiente Santa Fe | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1961 | 12 | 264 (264) | 846 | 0 | 1 / 0 | Millonarios | RSSSF (col61) |
| 1962 | 12 | 264 (264) | 893 | 0 | 0 / 1 | Millonarios | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1963 | 13 | 312 (312) | 1062 | 0 | 0 / 1 | Millonarios | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1964 | 13 | 311 (312) | 996 | 0 | 0 / 1 | Millonarios | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1965 | 13 | 312 (312) | 992 | 0 | 0 / 1 | Deportivo Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1966 | 14 | 364 (364) | 1188 | 0 | 0 / 1 | Independiente Santa Fe | calculada (todos os jogos), na ordem da tabela publicada (RSSSF col66:14) |
| 1967 | 14 | 364 (364) | 1105 | 0 | 1 / 0 | Deportivo Cali | RSSSF (col67) |
| 1968 | 14 | 368 (368) | 1121 | 0 | 0 / 2 | Unión Magdalena | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1969 | 14 | 373 (373) | 1060 | 0 | 1 / 2 | Deportivo Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1970 | 14 | 376 (376) | 995 | 0 | 1 / 2 | Deportivo Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1971 | 14 | 379 (379) | 1025 | 0 | 1 / 2 | Independiente Santa Fe | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1972 | 14 | 376 (376) | 845 | 0 | 1 / 2 | Millonarios | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1973 | 14 | 344 (344) | 840 | 0 | 0 / 3 | Atlético Nacional | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1974 | 14 | 361 (361) | 832 | 0 | 1 / 3 | Deportivo Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1975 | 14 | 358 (358) | 873 | 0 | 1 / 3 | Independiente Santa Fe | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1976 | 14 | 361 (361) | 933 | 0 | 4 / 0 | Atlético Nacional | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1977 | 14 | 359 (359) | 896 | 0 | 0 / 4 | Junior de Barranquilla | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1978 | 14 | 365 (365) | 974 | 0 | 4 / 3 | Millonarios | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1979 | 14 | 367 (367) | 912 | 0 | 3 / 3 | América de Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1980 | 14 | 333 (333) | 833 | 0 | 0 / 7 | Junior de Barranquilla | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1981 | 14 | 329 (329) | 836 | 0 | 2 / 4 | Atlético Nacional | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1982 | 14 | 387 (387) | 1078 | 0 | 0 / 4 | América de Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1983 | 14 | 336 (336) | 833 | 0 | 0 / 5 | América de Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1984 | 14 | 378 (378) | 888 | 0 | 2 / 4 | América de Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1985 | 14 | 336 (336) | 873 | 0 | 0 / 5 | América de Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1986 | 8 | 21 (21) | 56 | 0 | 0 / 1 | América de Cali | RSSSF (soma das tabelas de cada fase: col86:16, col86:26, col86:36, col86:46, col86:77) |
| 1987 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Millonarios | RSSSF (col87) |
| 1988 | 15 | 222 (222) | 515 | 0 | 5 / 5 | Millonarios | RSSSF (soma das tabelas de cada fase: col88:18, col88:26, col88:34, col88:45, col88:51, col88:57, col88:63, col88:69, col88:78, col88:111) |
| 1989 | 15 | 242 (242) | 544 | 0 | 0 / 0 | None | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1990 | 15 | 336 (336) | 753 | 0 | 1 / 5 | América de Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1991 | 15 | 0 (0) | 0 | 0 | 0 / 0 | Atlético Nacional | RSSSF (col91) |
| 1992 | 16 | 0 (0) | 0 | 0 | 0 / 0 | América de Cali | RSSSF (col92) |
| 1993 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Junior de Barranquilla | RSSSF (col93) |
| 1994 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Atlético Nacional | RSSSF (col94) |
| 1995 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Junior de Barranquilla | RSSSF (col95) |
| 1995/96 | 16 | 456 (456) | 1216 | 0 | 9 / 4 | Deportivo Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1996/97 | 16 | 380 (380) | 948 | 0 | 4 / 0 | América de Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1998 | 16 | 426 (426) | 1159 | 80 | 0 / 0 | Deportivo Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1999 | 16 | 380 (380) | 997 | 3 | 5 / 2 | Atlético Nacional | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2000 | 16 | 364 (364) | 972 | 972 | 4 / 0 | América de Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2001 | 16 | 378 (378) | 927 | 927 | 5 / 0 | América de Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2002 Apertura | 18 | 224 (224) | 504 | 502 | 3 / 0 | América de Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2002 Finalización | 18 | 224 (224) | 525 | 521 | 3 / 0 | Independiente Medellín | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2003 Apertura | 18 | 188 (188) | 449 | 449 | 2 / 1 | Once Caldas | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2003 Finalización | 18 | 188 (188) | 447 | 426 | 3 / 0 | Deportes Tolima | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2004 Apertura | 18 | 188 (188) | 465 | 465 | 3 / 0 | Independiente Medellín | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2004 Finalización | 18 | 188 (188) | 447 | 442 | 3 / 0 | Junior de Barranquilla | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2005 Apertura | 18 | 188 (188) | 456 | 454 | 3 / 0 | Atlético Nacional | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2005 Finalización | 18 | 188 (188) | 464 | 464 | 3 / 0 | Deportivo Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2006 Apertura | 18 | 188 (188) | 475 | 471 | 3 / 0 | Deportivo Pasto | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2006 Finalización | 18 | 188 (188) | 479 | 479 | 3 / 0 | Cúcuta Deportivo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2007 Apertura | 18 | 188 (188) | 482 | 482 | 3 / 0 | Atlético Nacional | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2007 Finalización | 18 | 189 (188) | 446 | 404 | 3 / 0 | Atlético Nacional | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2008 Apertura | 18 | 188 (188) | 469 | 452 | 3 / 0 | Boyacá Chicó | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2008 Finalización | 18 | 188 (188) | 427 | 427 | 3 / 0 | América de Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2009 Apertura | 18 | 189 (188) | 439 | 411 | 3 / 0 | Once Caldas | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2009 Finalización | 18 | 189 (188) | 530 | 524 | 3 / 0 | Independiente Medellín | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2010 Apertura | 18 | 168 (168) | 457 | 443 | 1 / 0 | Junior de Barranquilla | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2010 Finalización | 18 | 189 (188) | 498 | 496 | 3 / 0 | Once Caldas | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2011 Apertura | 18 | 176 (176) | 475 | 456 | 1 / 0 | Atlético Nacional | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2011 Finalización | 18 | 176 (176) | 429 | 417 | 1 / 0 | Junior de Barranquilla | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2012 Apertura | 18 | 188 (188) | 453 | 453 | 3 / 0 | Independiente Santa Fe | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2012 Finalización | 18 | 188 (188) | 423 | 419 | 2 / 1 | Millonarios | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2013 Apertura | 18 | 188 (188) | 469 | 0 | 3 / 0 | Atlético Nacional | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2013 Finalización | 18 | 188 (188) | 463 | 85 | 3 / 0 | Atlético Nacional | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2014 Apertura | 18 | 176 (176) | 444 | 440 | 1 / 0 | Atlético Nacional | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2014 Finalización | 18 | 188 (188) | 453 | 421 | 3 / 0 | Independiente Santa Fe | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2015 Apertura | 20 | 214 (214) | 523 | 482 | 1 / 0 | Deportivo Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2015 Finalización | 20 | 214 (214) | 459 | 426 | 1 / 0 | Atlético Nacional | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2016 Apertura | 20 | 214 (214) | 534 | 487 | 1 / 0 | Independiente Medellín | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2016 Finalización | 20 | 214 (214) | 498 | 483 | 1 / 0 | Independiente Santa Fe | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2017 Apertura | 20 | 214 (214) | 468 | 453 | 1 / 0 | Atlético Nacional | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2017 Finalización | 20 | 214 (214) | 455 | 421 | 1 / 0 | Millonarios | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2018 Apertura | 20 | 204 (204) | 427 | 359 | 1 / 0 | Deportes Tolima | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2018 Finalización | 20 | 204 (204) | 469 | 419 | 1 / 0 | Junior de Barranquilla | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2019 Apertura | 20 | 226 (226) | 502 | 489 | 3 / 0 | Junior de Barranquilla | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2019 Finalización | 20 | 226 (226) | 508 | 500 | 3 / 0 | América de Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2020 Apertura | 20 | 214 (214) | 517 | 501 | 1 / 0 | América de Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2021 Apertura | 19 | 185 (185) | 408 | 405 | 1 / 0 | Deportes Tolima | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2021 Finalización | 20 | 226 (226) | 521 | 521 | 3 / 0 | Deportivo Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2022 Apertura | 20 | 226 (226) | 491 | 480 | 3 / 0 | Atlético Nacional | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2022 Finalización | 20 | 226 (226) | 529 | 529 | 3 / 0 | Deportivo Pereira | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2023 Apertura | 20 | 226 (226) | 506 | 501 | 3 / 0 | Millonarios | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2023 Finalización | 20 | 226 (226) | 518 | 515 | 3 / 0 | Junior de Barranquilla | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2024 Apertura | 20 | 216 (216) | 467 | 459 | 3 / 0 | Atlético Bucaramanga | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2024 Finalización | 20 | 216 (216) | 473 | 467 | 3 / 0 | Atlético Nacional | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2025 Apertura | 20 | 226 (226) | 489 | 486 | 3 / 0 | Independiente Santa Fe | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2025 Finalización | 20 | 226 (226) | 547 | 544 | 3 / 0 | Junior de Barranquilla | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |

## Conferência e correções, edição a edição

### 1948

- ogol: 72 jogos casados (edição 24306 do ogol, 90 jogos)
- tabela publicada x jogos — col48:17: Once Deportivo tabela [18, 5, 5, 8, 32, 50] jogos [18, 5, 4, 9, 32, 50] — a tabela não fecha consigo mesma (vitórias somam 76 e derrotas 75; empates somam 29, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- placar diferente no ogol — Once Caldas x Independiente Santa Fe (1948-08-15): RSSSF 1-1, ogol 2-2; fica o da RSSSF
- placar diferente no ogol — Junior de Barranquilla x Universidad Nacional de Bogotá (s/d): RSSSF 4-0, ogol 3-2; fica o da RSSSF
- placar diferente no ogol — Universidad Nacional de Bogotá x Junior de Barranquilla (s/d): RSSSF 2-3, ogol 0-4; fica o da RSSSF

### 1949

- CO-020: os jogos vêm da tabela de confrontos da RSSSF, sem data; os do ogol trazem a data (134 de 184). A lista por rodada da Wikipédia em espanhol dá datas que diferem de 1 a 4 dias das do ogol em 34 jogos e põe o América e o Boca Juniors duas vezes no dia 1/5: sem 3ª fonte, as datas do ogol ficam e os outros 50 jogos seguem sem data
- ogol: 134 jogos casados (edição 24846 do ogol, 184 jogos)
- tabela publicada x jogos — col49:18: Deportivo Barranquilla tabela [26, 5, 5, 16, 34, 49] jogos [26, 6, 5, 15, 35, 48] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- placar diferente no ogol — Boca Juniors de Cali x Once Caldas (s/d): RSSSF 3-1, ogol 3-4; fica o da RSSSF
- placar diferente no ogol — Millonarios x Boca Juniors de Cali (s/d): RSSSF 2-0, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Deportivo Barranquilla x Once Caldas (s/d): RSSSF 1-0, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Deportivo Barranquilla x Once Deportivo (s/d): RSSSF 0-1, ogol 3-3; fica o da RSSSF
- data diferente no ogol — Millonarios x Deportivo Cali: Wikipédia (es) 1949-12-04, ogol 1949-11-27; fica a da Wikipédia (es)

### 1950

- CO-020: a Wikipédia em espanhol não traz a data das rodadas e a RSSSF só tem as tabelas: os jogos ficam sem data
- ogol: 210 jogos casados (edição 24845 do ogol, 240 jogos)
- tabela publicada x jogos — col50:14: Independiente Medellín tabela [30, 15, 4, 11, 60, 45] jogos [30, 15, 5, 10, 61, 45] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col50:14: Cúcuta Deportivo tabela [30, 15, 3, 12, 61, 56] jogos [30, 14, 4, 12, 59, 58] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col50:14: Boca Juniors de Cali tabela [30, 12, 8, 10, 79, 60] jogos [30, 11, 10, 9, 73, 60] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col50:14: Independiente Santa Fe tabela [30, 12, 8, 10, 67, 59] jogos [30, 13, 8, 9, 67, 55] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col50:14: Junior de Barranquilla tabela [30, 12, 7, 11, 52, 57] jogos [30, 13, 8, 9, 53, 51] — a diferença vem de Junior de Barranquilla x Universidad Nacional de Bogotá (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — col50:14: América de Cali tabela [30, 11, 8, 11, 62, 64] jogos [30, 11, 8, 11, 62, 62] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col50:14: Sporting de Barranquilla tabela [30, 11, 7, 12, 70, 79] jogos [30, 11, 8, 11, 71, 78] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col50:14: Universidad Nacional de Bogotá tabela [30, 9, 5, 16, 55, 75] jogos [30, 9, 4, 17, 55, 72] — a diferença vem de Junior de Barranquilla x Universidad Nacional de Bogotá (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — col50:14: Deportivo Pereira tabela [30, 7, 9, 14, 62, 79] jogos [30, 5, 9, 16, 55, 80] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col50:14: Huracán de Medellín tabela [30, 7, 6, 17, 57, 96] jogos [30, 7, 7, 16, 56, 93] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col50:14: Atlético Nacional tabela [30, 6, 4, 20, 55, 79] jogos [30, 4, 6, 20, 52, 79] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- placar diferente no ogol — América de Cali x Atlético Nacional (s/d): Wikipédia (es) 4-1, ogol 4-2; fica o da Wikipédia (es)
- placar diferente no ogol — Atlético Bucaramanga x Deportivo Cali (s/d): Wikipédia (es) 0-3, ogol 0-2; fica o da Wikipédia (es)
- placar diferente no ogol — Cúcuta Deportivo x Sporting de Barranquilla (s/d): Wikipédia (es) 2-2, ogol 2-1; fica o da Wikipédia (es)
- placar diferente no ogol — Deportivo Cali x Cúcuta Deportivo (s/d): Wikipédia (es) 3-2, ogol 3-1; fica o da Wikipédia (es)
- placar diferente no ogol — América de Cali x Deportivo Pereira (s/d): Wikipédia (es) 4-1, ogol 4-3; fica o da Wikipédia (es)
- placar diferente no ogol — Boca Juniors de Cali x Junior de Barranquilla (s/d): Wikipédia (es) 0-0, ogol 5-0; fica o da Wikipédia (es)
- placar diferente no ogol — Deportivo Pereira x Junior de Barranquilla (s/d): Wikipédia (es) 1-2, ogol 2-1; fica o da Wikipédia (es)
- placar diferente no ogol — Junior de Barranquilla x Sporting de Barranquilla (s/d): Wikipédia (es) 2-3, ogol 1-3; fica o da Wikipédia (es)
- placar diferente no ogol — Huracán de Medellín x Atlético Nacional (s/d): Wikipédia (es) 1-1, ogol 2-4; fica o da Wikipédia (es)
- placar diferente no ogol — Independiente Medellín x Atlético Nacional (s/d): Wikipédia (es) 1-1, ogol 0-1; fica o da Wikipédia (es)
- placar diferente no ogol — Independiente Santa Fe x Deportivo Pereira (s/d): Wikipédia (es) 3-0, ogol 3-4; fica o da Wikipédia (es)
- decidido fora de campo — Junior de Barranquilla 2-2 Universidad Nacional de Bogotá (s/d): placar em campo 2-2; o tribunal deu 0-1

### 1951

- CO-020: a Wikipédia em espanhol não traz a data das rodadas e a RSSSF só tem as tabelas: os jogos ficam sem data
- ogol: 240 jogos casados (edição 24982 do ogol, 306 jogos)
- tabela publicada x jogos — col51:14: Millonarios tabela [34, 28, 4, 2, 98, 29] jogos [34, 28, 5, 1, 98, 28] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col51:14: Boca Juniors de Cali tabela [34, 22, 5, 7, 110, 55] jogos [34, 22, 5, 7, 107, 55] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col51:14: Cúcuta Deportivo tabela [34, 21, 6, 7, 93, 56] jogos [34, 19, 7, 8, 88, 56] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col51:18: Deportes Quindío tabela [34, 15, 9, 10, 70, 62] jogos [34, 14, 11, 9, 67, 58] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col51:18: Independiente Santa Fe tabela [34, 14, 9, 11, 90, 75] jogos [34, 14, 9, 11, 92, 75] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col51:18: Sporting de Barranquilla tabela [34, 14, 9, 11, 78, 73] jogos [34, 15, 9, 10, 77, 69] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col51:18: Junior de Barranquilla tabela [34, 14, 8, 12, 66, 58] jogos [34, 14, 8, 12, 62, 53] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col51:18: Once Deportivo tabela [34, 14, 7, 13, 72, 66] jogos [34, 12, 8, 14, 68, 69] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col51:18: Once Caldas tabela [34, 14, 6, 14, 77, 74] jogos [34, 14, 6, 14, 75, 74] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col51:18: Deportivo Pereira tabela [34, 12, 10, 12, 66, 67] jogos [34, 12, 10, 12, 66, 66] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col51:18: Atlético Bucaramanga tabela [34, 14, 6, 14, 55, 60] jogos [34, 15, 6, 13, 59, 60] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col51:18: América de Cali tabela [34, 11, 7, 16, 66, 76] jogos [34, 10, 8, 16, 66, 77] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col51:18: Deportivo Samarios tabela [34, 10, 7, 17, 64, 69] jogos [34, 9, 6, 19, 57, 67] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col51:18: Atlético Nacional tabela [34, 7, 9, 18, 54, 96] jogos [34, 7, 9, 18, 52, 95] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col51:18: Universidad Nacional de Bogotá tabela [34, 5, 4, 25, 48, 126] jogos [34, 7, 3, 24, 50, 123] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- placar diferente no ogol — Cúcuta Deportivo x Sporting de Barranquilla (s/d): Wikipédia (es) 1-3, ogol 1-2; fica o da Wikipédia (es)
- placar diferente no ogol — Deportes Quindío x Deportivo Cali (s/d): Wikipédia (es) 0-0, ogol 1-2; fica o da Wikipédia (es)
- placar diferente no ogol — Once Deportivo x Atlético Bucaramanga (s/d): Wikipédia (es) 1-3, ogol 3-1; fica o da Wikipédia (es)
- placar diferente no ogol — Deportes Quindío x Junior de Barranquilla (s/d): Wikipédia (es) 0-0, ogol 1-3; fica o da Wikipédia (es)
- placar diferente no ogol — Deportivo Pereira x Deportes Quindío (s/d): Wikipédia (es) 4-2, ogol 34-2; fica o da Wikipédia (es)
- placar diferente no ogol — Once Deportivo x Sporting de Barranquilla (s/d): Wikipédia (es) 0-0, ogol 2-1; fica o da Wikipédia (es)
- placar diferente no ogol — Atlético Bucaramanga x Deportivo Cali (s/d): Wikipédia (es) 1-1, ogol 4-0; fica o da Wikipédia (es)
- placar diferente no ogol — Huracán de Medellín x Once Caldas (s/d): Wikipédia (es) 1-2, ogol 1-3; fica o da Wikipédia (es)
- placar diferente no ogol — Independiente Santa Fe x Deportes Quindío (s/d): Wikipédia (es) 3-2, ogol 4-2; fica o da Wikipédia (es)
- placar diferente no ogol — Deportes Quindío x Huracán de Medellín (s/d): Wikipédia (es) 0-0, ogol 2-1; fica o da Wikipédia (es)
- placar diferente no ogol — Boca Juniors de Cali x Deportivo Cali (s/d): Wikipédia (es) 2-1, ogol 5-1; fica o da Wikipédia (es)
- placar diferente no ogol — Once Caldas x Deportivo Pereira (s/d): Wikipédia (es) 2-1, ogol 3-1; fica o da Wikipédia (es)
- placar diferente no ogol — Independiente Santa Fe x Once Deportivo (s/d): Wikipédia (es) 3-0, ogol 1-0; fica o da Wikipédia (es)
- placar diferente no ogol — Sporting de Barranquilla x Junior de Barranquilla (s/d): Wikipédia (es) 1-0, ogol 1-1; fica o da Wikipédia (es)
- placar diferente no ogol — Cúcuta Deportivo x Millonarios (s/d): Wikipédia (es) 1-1, ogol 2-1; fica o da Wikipédia (es)
- placar diferente no ogol — Deportivo Cali x Deportivo Pereira (s/d): Wikipédia (es) 2-1, ogol 1-0; fica o da Wikipédia (es)
- placar diferente no ogol — Huracán de Medellín x Once Deportivo (s/d): Wikipédia (es) 0-1, ogol 4-0; fica o da Wikipédia (es)
- placar diferente no ogol — América de Cali x Huracán de Medellín (s/d): Wikipédia (es) 1-1, ogol 1-0; fica o da Wikipédia (es)

### 1952

- CO-020: a Wikipédia em espanhol não traz a data das rodadas e a RSSSF só tem as tabelas: os jogos ficam sem data
- CO-022: falta um jogo Samarios x Bucaramanga (a tabela de confrontos da Wikipédia tem 1 dos 2; a lista por rodada da mesma página dá outros placares e não reconhece o Deportivo Manizales): as diferenças dos dois clubes na tabela da RSSSF (Samarios +1 vitória, 1 gol pró; Bucaramanga +1 vitória, 3 gols pró e 2 contra) não cabem num jogo só entre eles, então há também placar diferente ou erro da tabela; sem fonte do jogo, fica de fora
- tabela publicada x jogos — col52:14: Millonarios tabela [28, 20, 6, 2, 70, 14] jogos [28, 20, 6, 2, 70, 13] — a diferença é a do Universidad Nacional de Bogotá ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Millonarios 3-0 Universidad Nacional de Bogotá, Universidad Nacional de Bogotá 0-1 Millonarios); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col52:14: América de Cali tabela [28, 12, 7, 9, 50, 38] jogos [28, 13, 7, 8, 49, 35] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col52:14: Universidad Nacional de Bogotá tabela [28, 9, 6, 13, 53, 54] jogos [28, 9, 6, 13, 52, 54] — a diferença é a do Millonarios ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Millonarios 3-0 Universidad Nacional de Bogotá, Universidad Nacional de Bogotá 0-1 Millonarios); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col52:14: Deportivo Samarios tabela [28, 7, 5, 16, 38, 78] jogos [27, 6, 5, 16, 37, 78] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — col52:14: Atlético Bucaramanga tabela [28, 3, 6, 19, 35, 86] jogos [27, 2, 6, 19, 32, 84] — faltam 1 jogo(s) do clube na página

### 1953

- sem ocorrências

### 1954

- tabela publicada x jogos — col54:14: Deportes Quindío tabela [18, 11, 3, 4, 57, 27] jogos [18, 11, 3, 4, 56, 27] — a diferença é a do Boca Juniors de Cali ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Boca Juniors de Cali 2-4 Deportes Quindío (1954-05-16), Deportes Quindío 3-0 Boca Juniors de Cali (1954-09-26)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col54:14: Atlético Manizales tabela [18, 8, 4, 6, 31, 34] jogos [18, 8, 4, 6, 32, 34] — a diferença é a do Millonarios ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Atlético Manizales 3-0 Millonarios (1954-05-16), Millonarios 2-4 Atlético Manizales (1954-09-26)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col54:14: Millonarios tabela [17, 7, 4, 6, 31, 28] jogos [17, 7, 4, 6, 31, 29] — a diferença é a do Atlético Manizales ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Atlético Manizales 3-0 Millonarios (1954-05-16), Millonarios 2-4 Atlético Manizales (1954-09-26)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col54:14: Boca Juniors de Cali tabela [16, 6, 3, 7, 32, 33] jogos [16, 6, 3, 7, 32, 32] — a diferença é a do Deportes Quindío ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Boca Juniors de Cali 2-4 Deportes Quindío (1954-05-16), Deportes Quindío 3-0 Boca Juniors de Cali (1954-09-26)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar

### 1955

- sem ocorrências

### 1956

- tabela publicada x jogos — col56:14: Libertad de Barranquilla tabela [24, 9, 3, 12, 44, 59] jogos [24, 9, 3, 12, 43, 59] — a diferença é a do Atlético Nacional ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Libertad de Barranquilla 3-2 Atlético Nacional (1956-06-10), Atlético Nacional 7-5 Libertad de Barranquilla (1956-09-23)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col56:14: Atlético Nacional tabela [24, 8, 4, 12, 53, 57] jogos [24, 8, 4, 12, 53, 56] — a diferença é a do Libertad de Barranquilla ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Libertad de Barranquilla 3-2 Atlético Nacional (1956-06-10), Atlético Nacional 7-5 Libertad de Barranquilla (1956-09-23)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar

### 1957

- tabela publicada x jogos — col57:16: Boca Juniors de Cali tabela [22, 12, 5, 5, 43, 16] jogos [22, 12, 5, 5, 43, 26] — a tabela não fecha consigo mesma (gols pró somam 472 e gols contra 462; vitórias somam 99 e derrotas 98; empates somam 67, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col57:16: Deportes Quindío tabela [22, 10, 4, 8, 34, 32] jogos [22, 10, 4, 8, 34, 30] — a diferença vem de Deportivo Pereira x Deportes Quindío (1957-09-14), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — col57:16: Deportivo Pereira tabela [22, 9, 6, 7, 41, 51] jogos [22, 9, 6, 7, 42, 51] — a diferença vem de Deportivo Pereira x Deportes Quindío (1957-09-14), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — col57:16: América de Cali tabela [22, 8, 3, 11, 39, 45] jogos [22, 8, 3, 11, 39, 46] — a diferença é a do Deportivo Pereira ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: América de Cali 2-1 Deportivo Pereira (1957-08-11), Deportivo Pereira 4-3 América de Cali (1957-05-05)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col57:16: Millonarios tabela [22, 4, 8, 10, 25, 40] jogos [22, 4, 7, 11, 25, 42] — a tabela não fecha consigo mesma (gols pró somam 472 e gols contra 462; vitórias somam 99 e derrotas 98; empates somam 67, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- corrigido — Independiente Medellín x Cúcuta Deportivo (1957-09-14): octogonal cancelado depois de 3 rodadas ("Octogonal (Cancelado)") (CO-013)
- corrigido — Deportivo Pereira x Deportes Quindío (1957-09-14): octogonal cancelado depois de 3 rodadas ("Octogonal (Cancelado)") (CO-013)
- corrigido — Independiente Santa Fe x Independiente Medellín (1957-09-21): octogonal cancelado depois de 3 rodadas ("Octogonal (Cancelado)") (CO-013)
- corrigido — Unión Magdalena x Boca Juniors de Cali (1957-09-21): octogonal cancelado depois de 3 rodadas ("Octogonal (Cancelado)") (CO-013)
- corrigido — Deportes Quindío x Deportes Tolima (1957-09-21): octogonal cancelado depois de 3 rodadas ("Octogonal (Cancelado)") (CO-013)
- corrigido — Cúcuta Deportivo x Deportivo Pereira (1957-09-21): octogonal cancelado depois de 3 rodadas ("Octogonal (Cancelado)") (CO-013)
- corrigido — Independiente Santa Fe x Unión Magdalena (1957-09-28): octogonal cancelado depois de 3 rodadas ("Octogonal (Cancelado)") (CO-013)
- corrigido — Independiente Medellín x Deportivo Pereira (1957-09-28): octogonal cancelado depois de 3 rodadas ("Octogonal (Cancelado)") (CO-013)
- corrigido — Unión Magdalena x Independiente Medellín (1957-10-06): hexagonal do grupo A (CO-013)
- corrigido — Atlético Nacional x Deportes Quindío (1957-10-06): hexagonal do grupo A (CO-013)
- corrigido — Deportivo Pereira x Deportes Tolima (1957-10-06): hexagonal do grupo A (CO-013)
- corrigido — Independiente Medellín x Atlético Nacional (1957-10-13): hexagonal do grupo A (CO-013)
- corrigido — Deportes Tolima x Unión Magdalena (1957-10-13): hexagonal do grupo A (CO-013)
- corrigido — Deportes Quindío x Deportivo Pereira (1957-10-13): hexagonal do grupo A (CO-013)
- corrigido — Unión Magdalena x Deportes Quindío (1957-10-20): hexagonal do grupo A (CO-013)
- corrigido — Independiente Medellín x Deportes Tolima (1957-10-20): hexagonal do grupo A (CO-013)
- corrigido — Deportivo Pereira x Atlético Nacional (1957-10-20): hexagonal do grupo A (CO-013)
- corrigido — Atlético Nacional x Unión Magdalena (1957-10-27): hexagonal do grupo A (CO-013)
- corrigido — Deportivo Pereira x Independiente Medellín (1957-10-27): hexagonal do grupo A (CO-013)
- corrigido — Deportes Tolima x Deportes Quindío (1957-10-27): hexagonal do grupo A (CO-013)
- corrigido — Deportes Quindío x Independiente Medellín (1957-11-01): hexagonal do grupo A (CO-013)
- corrigido — Unión Magdalena x Deportivo Pereira (1957-11-01): hexagonal do grupo A (CO-013)
- corrigido — Atlético Nacional x Deportes Tolima (1957-11-01): hexagonal do grupo A (CO-013)
- corrigido — Independiente Medellín x Unión Magdalena (1957-11-03): hexagonal do grupo A (CO-013)
- corrigido — Deportes Quindío x Atlético Nacional (1957-11-03): hexagonal do grupo A (CO-013)
- corrigido — Deportes Tolima x Deportivo Pereira (1957-11-03): hexagonal do grupo A (CO-013)
- corrigido — Atlético Nacional x Independiente Medellín (1957-11-10): hexagonal do grupo A (CO-013)
- corrigido — Unión Magdalena x Deportes Tolima (1957-11-10): hexagonal do grupo A (CO-013)
- corrigido — Deportivo Pereira x Deportes Quindío (1957-11-10): hexagonal do grupo A (CO-013)
- corrigido — Deportes Quindío x Unión Magdalena (1957-11-17): hexagonal do grupo A (CO-013)
- corrigido — Deportes Tolima x Independiente Medellín (1957-11-17): hexagonal do grupo A (CO-013)
- corrigido — Atlético Nacional x Deportivo Pereira (1957-11-17): hexagonal do grupo A (CO-013)
- corrigido — Unión Magdalena x Atlético Nacional (1957-11-24): hexagonal do grupo A (CO-013)
- corrigido — Independiente Medellín x Deportivo Pereira (1957-11-24): hexagonal do grupo A (CO-013)
- corrigido — Deportes Quindío x Deportes Tolima (1957-11-24): hexagonal do grupo A (CO-013)
- corrigido — Independiente Medellín x Deportes Quindío (1957-11-30): hexagonal do grupo A (CO-013)
- corrigido — Deportivo Pereira x Unión Magdalena (1957-11-30): hexagonal do grupo A (CO-013)
- corrigido — Deportes Tolima x Atlético Nacional (1957-11-30): hexagonal do grupo A (CO-013)
- corrigido — Independiente Medellín x Deportivo Pereira (None): desempate do grupo A (Medellín, Pereira e Tolima), não do título (CO-013)
- corrigido — Independiente Medellín x Deportes Tolima (None): desempate do grupo A (Medellín, Pereira e Tolima), não do título (CO-013)
- corrigido — Deportivo Pereira x Independiente Medellín (None): desempate do grupo A (Medellín, Pereira e Tolima), não do título (CO-013)
- corrigido — Deportivo Pereira x Deportes Tolima (None): desempate do grupo A (Medellín, Pereira e Tolima), não do título (CO-013)
- corrigido — Deportes Tolima x Independiente Medellín (None): desempate do grupo A (Medellín, Pereira e Tolima), não do título (CO-013)
- corrigido — Deportes Tolima x Deportivo Pereira (None): desempate do grupo A (Medellín, Pereira e Tolima), não do título (CO-013)
- corrigido — Cúcuta Deportivo x América de Cali (1957-10-06): hexagonal do grupo B (CO-013)
- corrigido — Millonarios x Atlético Bucaramanga (1957-10-06): hexagonal do grupo B (CO-013)
- corrigido — Boca Juniors de Cali x Independiente Santa Fe (1957-10-06): hexagonal do grupo B (CO-013)
- corrigido — América de Cali x Millonarios (1957-10-13): hexagonal do grupo B (CO-013)
- corrigido — Independiente Santa Fe x Cúcuta Deportivo (1957-10-13): hexagonal do grupo B (CO-013)
- corrigido — Atlético Bucaramanga x Boca Juniors de Cali (1957-10-13): hexagonal do grupo B (CO-013)
- corrigido — Cúcuta Deportivo x Atlético Bucaramanga (1957-10-20): hexagonal do grupo B (CO-013)
- corrigido — América de Cali x Independiente Santa Fe (1957-10-20): hexagonal do grupo B (CO-013)
- corrigido — Millonarios x Boca Juniors de Cali (1957-10-20): hexagonal do grupo B (CO-013)
- corrigido — Atlético Bucaramanga x América de Cali (1957-10-27): hexagonal do grupo B (CO-013)
- corrigido — Boca Juniors de Cali x Cúcuta Deportivo (1957-10-27): hexagonal do grupo B (CO-013)
- corrigido — Millonarios x Independiente Santa Fe (1957-10-27): hexagonal do grupo B (CO-013)
- corrigido — América de Cali x Boca Juniors de Cali (1957-11-01): hexagonal do grupo B (CO-013)
- corrigido — Cúcuta Deportivo x Millonarios (1957-11-01): hexagonal do grupo B (CO-013)
- corrigido — Independiente Santa Fe x Atlético Bucaramanga (1957-11-01): hexagonal do grupo B (CO-013)
- corrigido — América de Cali x Cúcuta Deportivo (1957-11-03): hexagonal do grupo B (CO-013)
- corrigido — Atlético Bucaramanga x Millonarios (1957-11-03): hexagonal do grupo B (CO-013)
- corrigido — Independiente Santa Fe x Boca Juniors de Cali (1957-11-03): hexagonal do grupo B (CO-013)
- corrigido — Millonarios x América de Cali (1957-11-10): hexagonal do grupo B (CO-013)
- corrigido — Cúcuta Deportivo x Independiente Santa Fe (1957-11-10): hexagonal do grupo B (CO-013)
- corrigido — Boca Juniors de Cali x Atlético Bucaramanga (1957-11-10): hexagonal do grupo B (CO-013)
- corrigido — Atlético Bucaramanga x Cúcuta Deportivo (1957-11-17): hexagonal do grupo B (CO-013)
- corrigido — Independiente Santa Fe x América de Cali (1957-11-17): hexagonal do grupo B (CO-013)
- corrigido — Boca Juniors de Cali x Millonarios (1957-11-17): hexagonal do grupo B (CO-013)
- corrigido — América de Cali x Atlético Bucaramanga (1957-11-24): hexagonal do grupo B (CO-013)
- corrigido — Cúcuta Deportivo x Boca Juniors de Cali (1957-11-24): hexagonal do grupo B (CO-013)
- corrigido — Independiente Santa Fe x Millonarios (1957-11-24): hexagonal do grupo B (CO-013)
- corrigido — Boca Juniors de Cali x América de Cali (1957-11-30): hexagonal do grupo B (CO-013)
- corrigido — Millonarios x Cúcuta Deportivo (1957-11-30): hexagonal do grupo B (CO-013)
- corrigido — Atlético Bucaramanga x Independiente Santa Fe (1957-11-30): hexagonal do grupo B (CO-013)
- corrigido — Cúcuta Deportivo x Deportes Tolima (1957-02-16): final entre os vencedores dos hexagonais (Cúcuta x Tolima) (CO-013)
- corrigido — Deportes Tolima x Cúcuta Deportivo (1957-02-23): final entre os vencedores dos hexagonais (Cúcuta x Tolima) (CO-013)
- corrigido — Cúcuta Deportivo x Deportes Tolima (1957-03-15): final entre os vencedores dos hexagonais (Cúcuta x Tolima) (CO-013)
- anulado — Independiente Medellín 7-1 Cúcuta Deportivo (1957-09-14)
- anulado — Deportivo Pereira 1-2 Deportes Quindío (1957-09-14)
- anulado — Independiente Santa Fe 2-3 Independiente Medellín (1957-09-21)
- anulado — Unión Magdalena 2-0 Boca Juniors de Cali (1957-09-21)
- anulado — Deportes Quindío 1-0 Deportes Tolima (1957-09-21)
- anulado — Cúcuta Deportivo 1-4 Deportivo Pereira (1957-09-21)
- anulado — Independiente Santa Fe 2-2 Unión Magdalena (1957-09-28)
- anulado — Independiente Medellín 3-1 Deportivo Pereira (1957-09-28)

### 1958

- tabela publicada x jogos — col58:14: Cúcuta Deportivo tabela [36, 11, 11, 14, 63, 66] jogos [36, 11, 11, 14, 62, 66] — a diferença é a do América de Cali ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Cúcuta Deportivo 1-0 América de Cali (1958-05-18), América de Cali 0-1 Cúcuta Deportivo (1958-07-13), Cúcuta Deportivo 2-0 América de Cali (1958-09-07), América de Cali 1-1 Cúcuta Deportivo (1958-11-09)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col58:14: América de Cali tabela [36, 4, 4, 28, 44, 99] jogos [36, 4, 4, 28, 44, 98] — a diferença é a do Cúcuta Deportivo ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Cúcuta Deportivo 1-0 América de Cali (1958-05-18), América de Cali 0-1 Cúcuta Deportivo (1958-07-13), Cúcuta Deportivo 2-0 América de Cali (1958-09-07), América de Cali 1-1 Cúcuta Deportivo (1958-11-09)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar

### 1959

- CO-022: falta um Quindío x Tolima (o par tem 3 dos 4 jogos; o Tolima recebeu duas vezes): pela tabela da RSSSF (col59:20) o Quindío ganhou 1-0 em casa; nenhuma fonte traz o jogo, que fica de fora
- tabela publicada x jogos — col59:20: Deportes Quindío tabela [44, 13, 14, 17, 60, 70] jogos [43, 12, 14, 17, 59, 70] — falta um jogo contra o Deportes Tolima (a diferença dos dois é a mesma ao contrário): pela tabela, o Deportes Quindío fez 1 e levou 0; nenhuma fonte traz o jogo, que fica de fora
- tabela publicada x jogos — col59:20: Atlético Bucaramanga tabela [44, 14, 11, 19, 67, 78] jogos [44, 15, 11, 18, 69, 76] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col59:20: Deportes Tolima tabela [44, 12, 14, 18, 78, 95] jogos [43, 12, 14, 17, 78, 94] — falta um jogo contra o Deportes Quindío (a diferença dos dois é a mesma ao contrário): pela tabela, o Deportes Tolima fez 0 e levou 1; nenhuma fonte traz o jogo, que fica de fora

### 1960

- tabela publicada x jogos — col60:14: Deportes Quindío tabela [44, 14, 15, 15, 64, 71] jogos [44, 15, 15, 14, 65, 70] — a diferença é a do Unión Magdalena ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportes Quindío 3-1 Unión Magdalena (1960-05-29), Unión Magdalena 5-2 Deportes Quindío (1960-07-31), Deportes Quindío 0-1 Unión Magdalena (1960-10-12), Unión Magdalena 4-5 Deportes Quindío (1960-12-18)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col60:14: Unión Magdalena tabela [44, 10, 12, 22, 57, 83] jogos [44, 9, 12, 23, 56, 84] — a diferença é a do Deportes Quindío ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportes Quindío 3-1 Unión Magdalena (1960-05-29), Unión Magdalena 5-2 Deportes Quindío (1960-07-31), Deportes Quindío 0-1 Unión Magdalena (1960-10-12), Unión Magdalena 4-5 Deportes Quindío (1960-12-18)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar

### 1961

- sem ocorrências

### 1962

- tabela publicada x jogos — col62:14: Millonarios tabela [44, 25, 11, 8, 96, 44] jogos [44, 25, 12, 7, 96, 44] — a tabela não fecha consigo mesma (vitórias somam 203 e derrotas 205): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col62:14: Deportes Quindío tabela [44, 6, 12, 26, 51, 102] jogos [44, 6, 13, 25, 51, 102] — a tabela não fecha consigo mesma (vitórias somam 203 e derrotas 205): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos

### 1963

- tabela publicada x jogos — col63:14: Millonarios tabela [48, 27, 9, 12, 102, 60] jogos [48, 27, 9, 12, 102, 61] — a tabela não fecha consigo mesma (gols pró somam 1059 e gols contra 1039; vitórias somam 229 e derrotas 230; empates somam 165, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col63:14: Independiente Santa Fe tabela [48, 24, 13, 11, 112, 61] jogos [48, 24, 13, 11, 112, 81] — a tabela não fecha consigo mesma (gols pró somam 1059 e gols contra 1039; vitórias somam 229 e derrotas 230; empates somam 165, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col63:14: Cúcuta Deportivo tabela [48, 21, 14, 13, 96, 67] jogos [48, 21, 13, 14, 95, 68] — a tabela não fecha consigo mesma (gols pró somam 1059 e gols contra 1039; vitórias somam 229 e derrotas 230; empates somam 165, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col63:14: Deportivo Pereira tabela [48, 18, 12, 18, 96, 77] jogos [48, 19, 12, 17, 96, 77] — a tabela não fecha consigo mesma (gols pró somam 1059 e gols contra 1039; vitórias somam 229 e derrotas 230; empates somam 165, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col63:14: América de Cali tabela [48, 13, 21, 14, 73, 67] jogos [48, 14, 20, 14, 73, 68] — a tabela não fecha consigo mesma (gols pró somam 1059 e gols contra 1039; vitórias somam 229 e derrotas 230; empates somam 165, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col63:14: Atlético Nacional tabela [48, 16, 9, 23, 79, 101] jogos [48, 15, 10, 23, 79, 101] — a tabela não fecha consigo mesma (gols pró somam 1059 e gols contra 1039; vitórias somam 229 e derrotas 230; empates somam 165, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col63:14: Atlético Bucaramanga tabela [48, 14, 13, 21, 66, 80] jogos [48, 14, 13, 21, 68, 80] — a tabela não fecha consigo mesma (gols pró somam 1059 e gols contra 1039; vitórias somam 229 e derrotas 230; empates somam 165, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col63:14: Deportes Tolima tabela [48, 8, 12, 28, 59, 109] jogos [48, 8, 12, 28, 61, 109] — a tabela não fecha consigo mesma (gols pró somam 1059 e gols contra 1039; vitórias somam 229 e derrotas 230; empates somam 165, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos

### 1964

- CO-022: falta um Quindío x Cali (o par tem 3 dos 4 jogos; o Cali recebeu duas vezes): pela tabela da RSSSF (col64:14) foi 3-3; nenhuma fonte traz o jogo, que fica de fora
- tabela publicada x jogos — col64:14: Cúcuta Deportivo tabela [48, 19, 18, 11, 79, 56] jogos [48, 19, 18, 11, 79, 57] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col64:14: Deportes Quindío tabela [48, 18, 16, 14, 81, 68] jogos [47, 18, 15, 14, 78, 65] — falta um jogo contra o Deportivo Cali (a diferença dos dois é a mesma ao contrário): pela tabela, o Deportes Quindío fez 3 e levou 3; nenhuma fonte traz o jogo, que fica de fora
- tabela publicada x jogos — col64:14: Deportivo Cali tabela [48, 15, 21, 12, 83, 71] jogos [47, 15, 20, 12, 80, 68] — falta um jogo contra o Deportes Quindío (a diferença dos dois é a mesma ao contrário): pela tabela, o Deportivo Cali fez 3 e levou 3; nenhuma fonte traz o jogo, que fica de fora
- tabela publicada x jogos — col64:14: América de Cali tabela [48, 15, 18, 15, 71, 71] jogos [48, 15, 18, 15, 71, 70] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)

### 1965

- tabela publicada x jogos — col65:14: Deportivo Cali tabela [48, 27, 8, 13, 93, 65] jogos [48, 27, 8, 13, 93, 66] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col65:14: Millonarios tabela [48, 18, 21, 9, 91, 66] jogos [48, 18, 21, 9, 91, 65] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)

### 1966

- CO-004 (23/12/2026): a lista por rodada da Wikipédia em espanhol tem 350 dos 364 jogos (as fechas 11, 15, 22 e 46 vêm incompletas); os 14 que faltam saem da tabela de confrontos do fim da mesma página (dois placares por célula, 364 no total), sem rodada nem data. Com eles, 10 dos 14 clubes fecham com a tabela da RSSSF (col66:14) e os 14 fecham com a tabela da Wikipédia em espanhol
- a tabela da RSSSF (col66:14) não fecha consigo mesma: gols pró somam 1187 e gols contra 1178 (Quindío 74:101, nos jogos e na Wikipédia 74:110), vitórias 274 e derrotas 273, empates 181 (ímpar: América de Cali 17-15-20, nos jogos e na Wikipédia 16-16-20, 48 pontos e não 49); Pereira 90:83 e Magdalena 76:79 (nos jogos e na Wikipédia 91:83 e 76:80) é um gol num jogo entre os dois que a página não diz qual; Once Caldas 24-11-17 com 61 pontos (2 por vitória dão 59, como na Wikipédia; sem punição nem bônus na página). Ficam os números dos jogos, na ordem da RSSSF e da Wikipédia (Santa Fe, Medellín, Pereira, Once Caldas...: o critério de desempate não é dito)
- Medellín x Nacional: a lista por rodada dá Nacional 1-3 Medellín (fecha 12) e Medellín 1-2 Nacional (fecha 25); a tabela de confrontos dá os mesmos placares com o mando trocado (Medellín 3-1 e Nacional 2-1). Sem 3ª fonte, fica o mando da lista (CO-004)
- tabela publicada x jogos — col66:14: Deportivo Pereira tabela [52, 24, 13, 15, 90, 83] jogos [52, 24, 13, 15, 91, 83] — a diferença é a do Unión Magdalena ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportivo Pereira 2-1 Unión Magdalena (1966-02-20), Unión Magdalena 5-3 Deportivo Pereira (1966-05-29), Deportivo Pereira 2-1 Unión Magdalena (1966-08-07), Unión Magdalena 3-1 Deportivo Pereira (1966-10-30)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col66:14: Unión Magdalena tabela [52, 21, 10, 21, 76, 79] jogos [52, 21, 10, 21, 76, 80] — a diferença é a do Deportivo Pereira ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportivo Pereira 2-1 Unión Magdalena (1966-02-20), Unión Magdalena 5-3 Deportivo Pereira (1966-05-29), Deportivo Pereira 2-1 Unión Magdalena (1966-08-07), Unión Magdalena 3-1 Deportivo Pereira (1966-10-30)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col66:14: América de Cali tabela [52, 17, 15, 20, 60, 69] jogos [52, 16, 16, 20, 60, 69] — a tabela não fecha consigo mesma (gols pró somam 1187 e gols contra 1178; vitórias somam 274 e derrotas 273; empates somam 181, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col66:14: Deportes Quindío tabela [52, 12, 11, 29, 74, 101] jogos [52, 12, 11, 29, 74, 110] — a tabela não fecha consigo mesma (gols pró somam 1187 e gols contra 1178; vitórias somam 274 e derrotas 273; empates somam 181, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos

### 1967

- sem ocorrências

### 1968

- tabela publicada x jogos — col68:14: Unión Magdalena tabela [26, 15, 8, 3, 43, 28] jogos [26, 15, 8, 3, 52, 30] — a tabela não fecha consigo mesma (gols pró somam 552 e gols contra 559): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col68:14: Junior de Barranquilla tabela [26, 14, 7, 5, 52, 31] jogos [26, 14, 7, 5, 54, 31] — a diferença é a do Cúcuta Deportivo ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Cúcuta Deportivo 0-0 Junior de Barranquilla (1968-04-14), Junior de Barranquilla 5-1 Cúcuta Deportivo (1968-06-23), Cúcuta Deportivo 1-2 Junior de Barranquilla (1968-09-01), Junior de Barranquilla 3-2 Cúcuta Deportivo (1968-11-24)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col68:14: Cúcuta Deportivo tabela [26, 2, 10, 14, 26, 52] jogos [26, 2, 10, 14, 26, 54] — a diferença é a do Junior de Barranquilla ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Cúcuta Deportivo 0-0 Junior de Barranquilla (1968-04-14), Junior de Barranquilla 5-1 Cúcuta Deportivo (1968-06-23), Cúcuta Deportivo 1-2 Junior de Barranquilla (1968-09-01), Junior de Barranquilla 3-2 Cúcuta Deportivo (1968-11-24)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col68:31: Junior de Barranquilla tabela [26, 16, 3, 7, 56, 37] jogos [26, 16, 3, 7, 55, 37] — a diferença é a do Independiente Medellín ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Junior de Barranquilla 2-0 Independiente Medellín (1968-02-04), Independiente Medellín 2-2 Junior de Barranquilla (1968-05-05), Junior de Barranquilla 2-0 Independiente Medellín (1968-11-10), Independiente Medellín 2-1 Junior de Barranquilla (1968-08-18)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col68:31: Independiente Medellín tabela [26, 9, 7, 10, 32, 37] jogos [26, 9, 7, 10, 32, 36] — a diferença é a do Junior de Barranquilla ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Junior de Barranquilla 2-0 Independiente Medellín (1968-02-04), Independiente Medellín 2-2 Junior de Barranquilla (1968-05-05), Junior de Barranquilla 2-0 Independiente Medellín (1968-11-10), Independiente Medellín 2-1 Junior de Barranquilla (1968-08-18)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col68:31: Deportes Quindío tabela [26, 5, 2, 19, 26, 61] jogos [26, 5, 2, 19, 25, 61] — a diferença é a do Independiente Medellín ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Medellín 1-1 Deportes Quindío (1968-04-28), Deportes Quindío 0-1 Independiente Medellín (1968-01-21), Independiente Medellín 1-3 Deportes Quindío (1968-08-11), Deportes Quindío 0-1 Independiente Medellín (1968-11-01)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar

### 1969

- CO-020: a Wikipédia em espanhol não traz a data das rodadas (só a das finais) e a RSSSF só tem as tabelas: os jogos ficam sem data
- tabela publicada x jogos — col69:14: Deportivo Cali tabela [26, 14, 8, 4, 55, 32] jogos [26, 14, 8, 4, 55, 31] — a diferença é a do Deportes Tolima ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportivo Cali 3-0 Deportes Tolima, Deportes Tolima 1-3 Deportivo Cali, Deportivo Cali 2-1 Deportes Tolima, Deportes Tolima 0-1 Deportivo Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col69:14: América de Cali tabela [26, 10, 13, 3, 36, 25] jogos [26, 10, 13, 3, 36, 26] — a tabela não fecha consigo mesma (gols pró somam 558 e gols contra 556): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col69:14: Cúcuta Deportivo tabela [26, 11, 4, 11, 46, 42] jogos [26, 11, 4, 11, 46, 43] — a tabela não fecha consigo mesma (gols pró somam 558 e gols contra 556): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col69:14: Once Caldas tabela [26, 8, 9, 9, 37, 48] jogos [26, 7, 9, 10, 37, 50] — a diferença é a do Atlético Nacional ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Atlético Nacional 2-3 Once Caldas, Once Caldas 1-2 Atlético Nacional, Atlético Nacional 1-2 Once Caldas, Once Caldas 0-1 Atlético Nacional); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col69:14: Deportes Tolima tabela [26, 7, 6, 13, 38, 49] jogos [26, 7, 6, 13, 37, 49] — a diferença é a do Deportivo Cali ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportivo Cali 3-0 Deportes Tolima, Deportes Tolima 1-3 Deportivo Cali, Deportivo Cali 2-1 Deportes Tolima, Deportes Tolima 0-1 Deportivo Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col69:14: Atlético Nacional tabela [26, 4, 9, 13, 30, 45] jogos [26, 5, 9, 12, 32, 45] — a diferença é a do Once Caldas ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Atlético Nacional 2-3 Once Caldas, Once Caldas 1-2 Atlético Nacional, Atlético Nacional 1-2 Once Caldas, Once Caldas 0-1 Atlético Nacional); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col69:34: América de Cali tabela [26, 12, 6, 8, 43, 26] jogos [26, 12, 6, 8, 43, 25] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col69:34: Junior de Barranquilla tabela [26, 10, 9, 7, 47, 42] jogos [26, 10, 9, 7, 45, 42] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col69:34: Once Caldas tabela [26, 10, 7, 9, 36, 35] jogos [26, 10, 6, 10, 34, 33] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col69:34: Cúcuta Deportivo tabela [26, 5, 4, 17, 27, 52] jogos [26, 5, 4, 17, 28, 51] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)

### 1970

- CO-020: a Wikipédia em espanhol não traz a data das rodadas e a RSSSF só tem as tabelas: os jogos ficam sem data
- tabela publicada x jogos — col70:17: Unión Magdalena tabela [26, 7, 11, 8, 30, 36] jogos [26, 7, 11, 8, 31, 36] — a diferença é a do América de Cali ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: América de Cali 4-1 Unión Magdalena, Unión Magdalena 2-1 América de Cali, América de Cali 1-1 Unión Magdalena, Unión Magdalena 2-1 América de Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col70:17: América de Cali tabela [26, 8, 8, 10, 30, 34] jogos [26, 8, 8, 10, 30, 35] — a diferença é a do Unión Magdalena ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: América de Cali 4-1 Unión Magdalena, Unión Magdalena 2-1 América de Cali, América de Cali 1-1 Unión Magdalena, Unión Magdalena 2-1 América de Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col70:40: Unión Magdalena tabela [26, 12, 6, 8, 38, 32] jogos [26, 12, 6, 8, 37, 32] — a diferença é a do América de Cali ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: América de Cali 4-1 Unión Magdalena, Unión Magdalena 2-1 América de Cali, América de Cali 1-1 Unión Magdalena, Unión Magdalena 2-1 América de Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col70:40: Independiente Santa Fe tabela [26, 9, 11, 6, 46, 31] jogos [26, 9, 12, 5, 46, 31] — a tabela não fecha consigo mesma (gols pró somam 482 e gols contra 478; vitórias somam 126 e derrotas 127; empates somam 111, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col70:40: América de Cali tabela [26, 9, 11, 6, 36, 29] jogos [26, 9, 11, 6, 36, 28] — a diferença é a do Unión Magdalena ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: América de Cali 4-1 Unión Magdalena, Unión Magdalena 2-1 América de Cali, América de Cali 1-1 Unión Magdalena, Unión Magdalena 2-1 América de Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col70:40: Deportivo Pereira tabela [26, 8, 4, 14, 32, 48] jogos [26, 8, 4, 14, 32, 52] — a tabela não fecha consigo mesma (gols pró somam 482 e gols contra 478; vitórias somam 126 e derrotas 127; empates somam 111, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- decidido fora de campo — Independiente Medellín 0-1 Unión Magdalena (s/d): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 1971

- CO-020: a Wikipédia em espanhol não traz a data das rodadas (só a das finais) e a RSSSF só tem as tabelas: os jogos ficam sem data
- tabela publicada x jogos — col71:23: Independiente Santa Fe tabela [26, 12, 10, 4, 42, 27] jogos [26, 13, 10, 3, 44, 25] — a diferença é a do Deportes Quindío ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportes Quindío 1-1 Independiente Santa Fe, Independiente Santa Fe 4-2 Deportes Quindío, Deportes Quindío 1-0 Independiente Santa Fe, Independiente Santa Fe 2-0 Deportes Quindío); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col71:23: Deportes Quindío tabela [26, 7, 11, 8, 31, 41] jogos [26, 6, 11, 9, 29, 43] — a diferença é a do Independiente Santa Fe ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportes Quindío 1-1 Independiente Santa Fe, Independiente Santa Fe 4-2 Deportes Quindío, Deportes Quindío 1-0 Independiente Santa Fe, Independiente Santa Fe 2-0 Deportes Quindío); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col71:23: Deportes Tolima tabela [26, 6, 10, 10, 33, 38] jogos [26, 6, 9, 11, 32, 38] — a diferença é a do Real Cartagena ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportes Tolima 2-0 Real Cartagena, Real Cartagena 1-0 Deportes Tolima, Real Cartagena 2-1 Deportes Tolima, Deportes Tolima 1-1 Real Cartagena); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col71:23: Real Cartagena tabela [26, 4, 12, 10, 18, 32] jogos [26, 5, 11, 10, 18, 31] — a diferença é a do Deportes Tolima ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportes Tolima 2-0 Real Cartagena, Real Cartagena 1-0 Deportes Tolima, Real Cartagena 2-1 Deportes Tolima, Deportes Tolima 1-1 Real Cartagena); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col71:46: Independiente Santa Fe tabela [26, 16, 6, 4, 50, 21] jogos [26, 15, 6, 5, 48, 23] — a diferença é a do Deportes Quindío ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportes Quindío 1-1 Independiente Santa Fe, Independiente Santa Fe 4-2 Deportes Quindío, Deportes Quindío 1-0 Independiente Santa Fe, Independiente Santa Fe 2-0 Deportes Quindío); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col71:46: Deportes Quindío tabela [26, 10, 8, 8, 39, 35] jogos [26, 11, 8, 7, 41, 33] — a diferença é a do Independiente Santa Fe ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportes Quindío 1-1 Independiente Santa Fe, Independiente Santa Fe 4-2 Deportes Quindío, Deportes Quindío 1-0 Independiente Santa Fe, Independiente Santa Fe 2-0 Deportes Quindío); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- corrigido — América de Cali x Independiente Santa Fe (None): a Wikipédia escreve "Santa Fe 0 – 1 Santa Fe" na rodada 23: o mandante é o América de Cali, o único clube fora da rodada e o único jogo do Santa Fe que falta no Apertura (fora de casa contra o América) (CL4-026)

### 1972

- CO-020: a Wikipédia em espanhol não traz a data das rodadas e a RSSSF só tem as tabelas: os jogos ficam sem data
- CO-022: a tabela do Apertura da RSSSF (col72:15) não fecha consigo mesma (gols pró 431 x contra 399, vitórias 125 x derrotas 109): a linha do Unión Magdalena (12-10-4, 28:22) é a dos jogos ao contrário (4-10-12, 18:32), erro de digitação provável da tabela; os jogos do Magdalena ficam como a Wikipédia dá
- tabela publicada x jogos — col72:15: Unión Magdalena tabela [26, 12, 10, 4, 28, 22] jogos [26, 4, 10, 12, 18, 32] — a tabela não fecha consigo mesma (gols pró somam 431 e gols contra 399; vitórias somam 125 e derrotas 109): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col72:15: Deportivo Pereira tabela [26, 7, 13, 6, 35, 27] jogos [26, 7, 13, 6, 31, 31] — a tabela não fecha consigo mesma (gols pró somam 431 e gols contra 399; vitórias somam 125 e derrotas 109): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col72:15: Independiente Medellín tabela [26, 7, 11, 8, 25, 25] jogos [26, 6, 11, 9, 24, 26] — a diferença é a do América de Cali ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: América de Cali 1-0 Independiente Medellín, Independiente Medellín 4-0 América de Cali, América de Cali 1-0 Independiente Medellín, Independiente Medellín 2-0 América de Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col72:15: Atlético Bucaramanga tabela [26, 7, 7, 12, 29, 31] jogos [26, 7, 7, 12, 27, 33] — a tabela não fecha consigo mesma (gols pró somam 431 e gols contra 399; vitórias somam 125 e derrotas 109): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col72:15: América de Cali tabela [26, 4, 8, 14, 16, 40] jogos [26, 5, 8, 13, 17, 39] — a diferença é a do Independiente Medellín ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: América de Cali 1-0 Independiente Medellín, Independiente Medellín 4-0 América de Cali, América de Cali 1-0 Independiente Medellín, Independiente Medellín 2-0 América de Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col72:35: América de Cali tabela [26, 9, 9, 8, 21, 22] jogos [26, 8, 9, 9, 20, 23] — a diferença é a do Independiente Medellín ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: América de Cali 1-0 Independiente Medellín, Independiente Medellín 4-0 América de Cali, América de Cali 1-0 Independiente Medellín, Independiente Medellín 2-0 América de Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col72:35: Deportivo Pereira tabela [26, 5, 12, 9, 28, 39] jogos [26, 5, 12, 9, 32, 35] — a tabela não fecha consigo mesma (gols pró somam 391 e gols contra 423): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col72:35: Independiente Medellín tabela [26, 6, 7, 13, 17, 25] jogos [26, 7, 7, 12, 18, 24] — a diferença é a do América de Cali ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: América de Cali 1-0 Independiente Medellín, Independiente Medellín 4-0 América de Cali, América de Cali 1-0 Independiente Medellín, Independiente Medellín 2-0 América de Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col72:35: Atlético Bucaramanga tabela [26, 3, 12, 11, 18, 36] jogos [26, 3, 12, 11, 20, 34] — a tabela não fecha consigo mesma (gols pró somam 391 e gols contra 423): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col72:35: Unión Magdalena tabela [26, 3, 10, 13, 10, 49] jogos [26, 4, 8, 14, 20, 39] — a tabela não fecha consigo mesma (gols pró somam 391 e gols contra 423): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- corrigido — Deportivo Cali x Millonarios (None): desempate do 1º lugar do Finalización (Cali, Millonarios, Nacional; RSSSF "Tie-breaker serie", col72:50): fase própria, nível 0 (CO-022)
- corrigido — Deportivo Cali x Atlético Nacional (None): desempate do 1º lugar do Finalización (Cali, Millonarios, Nacional; RSSSF "Tie-breaker serie", col72:50): fase própria, nível 0 (CO-022)
- corrigido — Millonarios x Deportivo Cali (None): desempate do 1º lugar do Finalización (Cali, Millonarios, Nacional; RSSSF "Tie-breaker serie", col72:50): fase própria, nível 0 (CO-022)
- corrigido — Millonarios x Atlético Nacional (None): desempate do 1º lugar do Finalización (Cali, Millonarios, Nacional; RSSSF "Tie-breaker serie", col72:50): fase própria, nível 0 (CO-022)
- corrigido — Atlético Nacional x Deportivo Cali (None): desempate do 1º lugar do Finalización (Cali, Millonarios, Nacional; RSSSF "Tie-breaker serie", col72:50): fase própria, nível 0 (CO-022)
- corrigido — Atlético Nacional x Millonarios (None): desempate do 1º lugar do Finalización (Cali, Millonarios, Nacional; RSSSF "Tie-breaker serie", col72:50): fase própria, nível 0 (CO-022)

### 1973

- CO-020: a Wikipédia em espanhol não traz a data das rodadas e a RSSSF só tem as tabelas: os jogos ficam sem data
- tabela publicada x jogos — col73:15: Deportivo Cali tabela [26, 13, 10, 3, 41, 22] jogos [26, 12, 11, 3, 40, 22] — a diferença é a do Deportivo Pereira ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportivo Pereira 0-0 Deportivo Cali, Deportivo Cali 0-2 Deportivo Pereira, Deportivo Cali 4-1 Deportivo Pereira, Deportivo Pereira 0-0 Deportivo Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col73:15: Atlético Nacional tabela [26, 11, 9, 6, 35, 30] jogos [26, 11, 9, 6, 34, 30] — a diferença é a do Independiente Santa Fe ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Atlético Nacional 2-1 Independiente Santa Fe, Independiente Santa Fe 2-0 Atlético Nacional, Atlético Nacional 0-1 Independiente Santa Fe, Independiente Santa Fe 1-1 Atlético Nacional); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col73:15: Deportivo Pereira tabela [26, 7, 9, 10, 37, 38] jogos [26, 7, 10, 9, 37, 37] — a diferença é a do Deportivo Cali ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportivo Pereira 0-0 Deportivo Cali, Deportivo Cali 0-2 Deportivo Pereira, Deportivo Cali 4-1 Deportivo Pereira, Deportivo Pereira 0-0 Deportivo Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col73:15: Independiente Santa Fe tabela [26, 7, 8, 11, 26, 35] jogos [26, 7, 8, 11, 26, 34] — a diferença é a do Atlético Nacional ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Atlético Nacional 2-1 Independiente Santa Fe, Independiente Santa Fe 2-0 Atlético Nacional, Atlético Nacional 0-1 Independiente Santa Fe, Independiente Santa Fe 1-1 Atlético Nacional); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col73:35: Independiente Medellín tabela [24, 12, 7, 5, 28, 19] jogos [24, 11, 8, 5, 27, 19] — a diferença é a do Atlético Bucaramanga ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Medellín 1-2 Atlético Bucaramanga, Atlético Bucaramanga 2-1 Independiente Medellín, Atlético Bucaramanga 1-1 Independiente Medellín, Independiente Medellín 0-0 Atlético Bucaramanga); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col73:35: Deportivo Pereira tabela [24, 7, 7, 10, 27, 38] jogos [24, 7, 7, 10, 27, 34] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col73:35: Atlético Bucaramanga tabela [24, 7, 4, 13, 26, 38] jogos [24, 7, 5, 12, 26, 37] — a diferença é a do Independiente Medellín ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Medellín 1-2 Atlético Bucaramanga, Atlético Bucaramanga 2-1 Independiente Medellín, Atlético Bucaramanga 1-1 Independiente Medellín, Independiente Medellín 0-0 Atlético Bucaramanga); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col73:62: Deportivo Cali tabela [4, 1, 1, 2, 2, 2] jogos [4, 1, 1, 2, 2, 3] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)

### 1974

- CO-015: os 30 jogos do hexagonal final da RSSSF (col74:73-121) batem com os da Wikipédia em espanhol; só a 4ª rodada (04/12) troca o mando: RSSSF "Cali 0-0 América", Wikipédia América 0-0 Cali. Fica o da Wikipédia: a RSSSF põe o Cali em casa contra o América na 4ª e na 9ª rodadas (1-0), e no hexagonal de ida e volta cada clube recebe o outro uma vez. O "Apertura: Cali 2-2 América x 0-0" da amostra da revisão comparava o jogo do Apertura com esse do hexagonal; o 2-2 do Apertura fecha com a tabela do Apertura da RSSSF (col74:15) no Cali
- CO-020: a Wikipédia em espanhol não traz a data das rodadas em parte do ano (só 10 dos 36 títulos de rodada têm data) e a RSSSF só tem as tabelas: os jogos ficam sem data
- tabela publicada x jogos — col74:15: Millonarios tabela [26, 15, 3, 8, 38, 21] jogos [26, 15, 3, 8, 37, 20] — a tabela não fecha consigo mesma (gols pró somam 391 e gols contra 392): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col74:15: Independiente Medellín tabela [26, 11, 8, 7, 32, 22] jogos [26, 12, 7, 7, 32, 21] — a tabela não fecha consigo mesma (gols pró somam 391 e gols contra 392): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col74:15: América de Cali tabela [26, 9, 11, 6, 27, 24] jogos [26, 9, 11, 6, 27, 23] — a tabela não fecha consigo mesma (gols pró somam 391 e gols contra 392): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col74:15: Cúcuta Deportivo tabela [26, 6, 10, 10, 18, 26] jogos [26, 6, 10, 10, 19, 26] — a tabela não fecha consigo mesma (gols pró somam 391 e gols contra 392): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col74:15: Once Caldas tabela [26, 8, 5, 13, 31, 41] jogos [26, 7, 6, 13, 29, 41] — a tabela não fecha consigo mesma (gols pró somam 391 e gols contra 392): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col74:51: Millonarios tabela [21, 9, 8, 4, 26, 14] jogos [21, 10, 6, 5, 26, 14] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col74:61: Deportivo Pereira tabela [21, 10, 5, 6, 21, 16] jogos [21, 10, 5, 6, 21, 17] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col74:61: Deportes Quindío tabela [21, 9, 3, 9, 30, 27] jogos [21, 9, 3, 9, 34, 27] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col74:61: Unión Magdalena tabela [21, 2, 5, 14, 16, 40] jogos [21, 2, 5, 14, 16, 43] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- corrigido — Atlético Nacional x Deportivo Cali (1974-07-11): final do Apertura (julho), não decide o título do ano: nível 0 (CO-014)
- corrigido — Deportivo Cali x Atlético Nacional (1974-07-14): final do Apertura (julho), não decide o título do ano: nível 0 (CO-014)

### 1975

- tabela publicada x jogos — col75:15: Millonarios tabela [13, 6, 4, 3, 19, 14] jogos [21, 9, 7, 5, 25, 20] — a tabela não fecha consigo mesma (gols pró somam 179 e gols contra 284; vitórias somam 42 e derrotas 90): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col75:15: Deportivo Cali tabela [13, 6, 3, 4, 17, 13] jogos [21, 7, 7, 7, 33, 33] — a tabela não fecha consigo mesma (gols pró somam 179 e gols contra 284; vitórias somam 42 e derrotas 90): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col75:15: Independiente Santa Fe tabela [13, 3, 7, 3, 11, 12] jogos [21, 10, 6, 5, 28, 18] — a tabela não fecha consigo mesma (gols pró somam 179 e gols contra 284; vitórias somam 42 e derrotas 90): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col75:15: Junior de Barranquilla tabela [13, 3, 5, 5, 13, 17] jogos [21, 6, 10, 5, 27, 25] — a tabela não fecha consigo mesma (gols pró somam 179 e gols contra 284; vitórias somam 42 e derrotas 90): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col75:15: Independiente Medellín tabela [13, 4, 6, 3, 16, 18] jogos [21, 6, 8, 7, 22, 26] — a tabela não fecha consigo mesma (gols pró somam 179 e gols contra 284; vitórias somam 42 e derrotas 90): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col75:15: Unión Magdalena tabela [13, 3, 5, 5, 13, 21] jogos [21, 2, 9, 10, 17, 33] — a tabela não fecha consigo mesma (gols pró somam 179 e gols contra 284; vitórias somam 42 e derrotas 90): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col75:15: Deportivo Pereira tabela [13, 5, 2, 6, 20, 23] jogos [21, 6, 7, 8, 23, 28] — a tabela não fecha consigo mesma (gols pró somam 179 e gols contra 284; vitórias somam 42 e derrotas 90): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col75:15: Deportes Quindío tabela [13, 4, 2, 7, 12, 18] jogos [21, 9, 5, 7, 18, 16] — a tabela não fecha consigo mesma (gols pró somam 179 e gols contra 284; vitórias somam 42 e derrotas 90): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col75:15: Atlético Bucaramanga tabela [13, 3, 2, 8, 15, 25] jogos [21, 10, 6, 5, 34, 22] — a tabela não fecha consigo mesma (gols pró somam 179 e gols contra 284; vitórias somam 42 e derrotas 90): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col75:15: Deportes Tolima tabela [13, 1, 4, 8, 11, 24] jogos [21, 3, 7, 11, 21, 29] — a tabela não fecha consigo mesma (gols pró somam 179 e gols contra 284; vitórias somam 42 e derrotas 90): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col75:15: América de Cali tabela [13, 2, 1, 10, 11, 23] jogos [21, 10, 5, 6, 30, 25] — a tabela não fecha consigo mesma (gols pró somam 179 e gols contra 284; vitórias somam 42 e derrotas 90): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col75:15: Atlético Nacional tabela [13, 2, 4, 7, 9, 19] jogos [21, 6, 10, 5, 18, 13] — a tabela não fecha consigo mesma (gols pró somam 179 e gols contra 284; vitórias somam 42 e derrotas 90): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col75:15: Once Caldas tabela [13, 0, 2, 11, 9, 31] jogos [21, 5, 5, 11, 18, 33] — a tabela não fecha consigo mesma (gols pró somam 179 e gols contra 284; vitórias somam 42 e derrotas 90): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col75:15: Cúcuta Deportivo tabela [13, 0, 3, 10, 3, 26] jogos [21, 10, 4, 7, 29, 22] — a tabela não fecha consigo mesma (gols pró somam 179 e gols contra 284; vitórias somam 42 e derrotas 90): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col75:39: Independiente Santa Fe tabela [11, 2, 5, 4, 8, 14] jogos [12, 4, 5, 3, 16, 10] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — col75:39: Millonarios tabela [11, 4, 3, 4, 15, 17] jogos [12, 7, 2, 3, 18, 9] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — col75:39: Junior de Barranquilla tabela [11, 2, 5, 4, 10, 16] jogos [12, 4, 4, 4, 10, 11] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — col75:39: Deportivo Cali tabela [11, 2, 6, 3, 13, 16] jogos [12, 5, 4, 3, 16, 14] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — col75:39: Independiente Medellín tabela [11, 3, 2, 6, 8, 14] jogos [12, 3, 3, 6, 14, 21] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — col75:39: Deportivo Pereira tabela [11, 2, 2, 7, 7, 19] jogos [12, 3, 4, 5, 16, 20] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — col75:39: Unión Magdalena tabela [11, 1, 6, 4, 9, 19] jogos [12, 3, 4, 5, 10, 15] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — col75:52: Atlético Bucaramanga tabela [10, 3, 2, 5, 15, 17] jogos [12, 6, 2, 4, 14, 12] — a outra tabela publicada (col75) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — col75:52: América de Cali tabela [10, 2, 4, 4, 13, 18] jogos [12, 7, 2, 3, 20, 14] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — col75:52: Cúcuta Deportivo tabela [10, 2, 1, 7, 5, 16] jogos [12, 6, 2, 4, 17, 10] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — col75:52: Deportes Quindío tabela [10, 2, 3, 5, 6, 10] jogos [12, 6, 1, 5, 12, 12] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — col75:52: Atlético Nacional tabela [10, 1, 7, 2, 4, 6] jogos [12, 4, 4, 4, 11, 8] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — col75:52: Once Caldas tabela [10, 1, 0, 9, 3, 23] jogos [12, 3, 2, 7, 13, 23] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — col75:52: Deportes Tolima tabela [10, 0, 2, 8, 6, 18] jogos [12, 2, 3, 7, 10, 18] — sobram 2 jogo(s) do clube na página
- linha lida como jogo e descartada (clube não reconhecido): wiki-es_1975:598 «Cúcuta x Deportivo»

### 1976

- CO-020: a Wikipédia em espanhol não traz a data das rodadas (só a das finais) e a RSSSF só tem as tabelas: os jogos ficam sem data
- corrigido — Junior de Barranquilla x Millonarios (1976-07-18): final do Apertura (julho), não decide o título do ano: nível 0 (CO-014)
- corrigido — Millonarios x Junior de Barranquilla (1976-07-20): final do Apertura (julho), não decide o título do ano: nível 0 (CO-014)

### 1977

- CO-015: os 30 jogos do hexagonal final da RSSSF (col77:59-107) batem com os da Wikipédia em espanhol menos a 2ª rodada (Nacional 2-1 Cali na Wikipédia, 2-0 na RSSSF): corrigido para 2-0, que fecha a tabela do hexagonal (col77:110) no Cali e nos gols contra do Nacional. O "Apertura: Nacional 1-0 Cali x 2-0" da amostra da revisão é esse jogo do hexagonal; o 1-0 do Apertura fica
- tabela do hexagonal (col77:110): Nacional 12 gols pró e Bucaramanga 24 contra, mas os jogos da própria RSSSF somam 13 e 25 (Nacional 4-1 Bucaramanga na 9ª rodada, nas duas fontes): o erro é da tabela
- tabela publicada x jogos — col77:15: Once Caldas tabela [26, 11, 6, 9, 36, 36] jogos [26, 11, 6, 9, 32, 36] — a diferença é a do Atlético Bucaramanga ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Atlético Bucaramanga 1-1 Once Caldas, Once Caldas 3-2 Atlético Bucaramanga, Atlético Bucaramanga 3-1 Once Caldas); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col77:15: Atlético Bucaramanga tabela [26, 4, 14, 8, 26, 34] jogos [26, 4, 14, 8, 26, 30] — a diferença é a do Once Caldas ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Atlético Bucaramanga 1-1 Once Caldas, Once Caldas 3-2 Atlético Bucaramanga, Atlético Bucaramanga 3-1 Once Caldas); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col77:37: Independiente Santa Fe tabela [21, 9, 4, 8, 33, 26] jogos [21, 9, 4, 8, 31, 26] — a diferença é a do Once Caldas ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Once Caldas 1-2 Independiente Santa Fe, Independiente Santa Fe 3-3 Once Caldas, Once Caldas 2-1 Independiente Santa Fe, Independiente Santa Fe 0-3 Once Caldas); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col77:37: Once Caldas tabela [21, 6, 8, 7, 35, 38] jogos [21, 6, 8, 7, 35, 36] — a diferença é a do Independiente Santa Fe ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Once Caldas 1-2 Independiente Santa Fe, Independiente Santa Fe 3-3 Once Caldas, Once Caldas 2-1 Independiente Santa Fe, Independiente Santa Fe 0-3 Once Caldas); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col77:47: Atlético Bucaramanga tabela [21, 6, 10, 5, 23, 21] jogos [21, 5, 11, 5, 23, 22] — a diferença é a do Cúcuta Deportivo ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Atlético Bucaramanga 4-1 Cúcuta Deportivo, Cúcuta Deportivo 2-2 Atlético Bucaramanga, Atlético Bucaramanga 3-3 Cúcuta Deportivo, Cúcuta Deportivo 0-0 Atlético Bucaramanga); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col77:47: Cúcuta Deportivo tabela [21, 6, 8, 7, 21, 25] jogos [21, 6, 9, 6, 22, 25] — a diferença é a do Atlético Bucaramanga ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Atlético Bucaramanga 4-1 Cúcuta Deportivo, Cúcuta Deportivo 2-2 Atlético Bucaramanga, Atlético Bucaramanga 3-3 Cúcuta Deportivo, Cúcuta Deportivo 0-0 Atlético Bucaramanga); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col77:47: Unión Magdalena tabela [21, 6, 8, 7, 21, 25] jogos [21, 7, 7, 7, 24, 25] — a diferença é a do Deportivo Pereira ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Unión Magdalena 2-0 Deportivo Pereira, Deportivo Pereira 1-3 Unión Magdalena, Unión Magdalena 4-1 Deportivo Pereira, Deportivo Pereira 3-0 Unión Magdalena); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col77:47: Deportivo Pereira tabela [21, 5, 8, 8, 23, 27] jogos [21, 5, 7, 9, 23, 30] — a diferença é a do Unión Magdalena ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Unión Magdalena 2-0 Deportivo Pereira, Deportivo Pereira 1-3 Unión Magdalena, Unión Magdalena 4-1 Deportivo Pereira, Deportivo Pereira 3-0 Unión Magdalena); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col77:47: Deportes Tolima tabela [21, 5, 6, 10, 16, 26] jogos [21, 4, 8, 9, 17, 27] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col77:110: Atlético Nacional tabela [10, 3, 4, 3, 12, 10] jogos [10, 3, 4, 3, 13, 10] — a diferença é a do Atlético Bucaramanga ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Atlético Bucaramanga 1-1 Atlético Nacional, Atlético Nacional 0-2 Atlético Bucaramanga, Atlético Bucaramanga 2-1 Atlético Nacional, Atlético Bucaramanga 2-0 Atlético Nacional (1977-11-23), Atlético Nacional 4-1 Atlético Bucaramanga (1977-12-14)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col77:110: Atlético Bucaramanga tabela [10, 2, 0, 8, 12, 24] jogos [10, 2, 0, 8, 12, 25] — a diferença é a do Atlético Nacional ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Atlético Bucaramanga 1-1 Atlético Nacional, Atlético Nacional 0-2 Atlético Bucaramanga, Atlético Bucaramanga 2-1 Atlético Nacional, Atlético Bucaramanga 2-0 Atlético Nacional (1977-11-23), Atlético Nacional 4-1 Atlético Bucaramanga (1977-12-14)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- corrigido — Atlético Nacional x Deportivo Cali (1977-11-16): hexagonal final, 2ª rodada (16/11): a Wikipédia em espanhol dá Nacional 2-1 Cali; a RSSSF (col77:66) dá 2-0, e a tabela do hexagonal da RSSSF (col77:110) só fecha com o 2-0 (Cali 20-13 gols, Nacional 10 gols contra) (CO-015)

### 1978

- tabela publicada x jogos — col78:15: Deportes Quindío tabela [26, 8, 8, 10, 24, 31] jogos [26, 8, 8, 10, 25, 31] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col78:15: Deportes Tolima tabela [26, 7, 7, 12, 30, 38] jogos [26, 7, 8, 11, 30, 37] — a diferença é a do Independiente Medellín ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Medellín 2-1 Deportes Tolima, Deportes Tolima 0-0 Independiente Medellín, Independiente Medellín 0-0 Deportes Tolima, Deportes Tolima 0-0 Independiente Medellín); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col78:15: Independiente Medellín tabela [26, 8, 2, 16, 29, 42] jogos [26, 7, 3, 16, 28, 42] — a diferença é a do Deportes Tolima ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Medellín 2-1 Deportes Tolima, Deportes Tolima 0-0 Independiente Medellín, Independiente Medellín 0-0 Deportes Tolima, Deportes Tolima 0-0 Independiente Medellín); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col78:15: Deportivo Pereira tabela [26, 2, 7, 17, 13, 42] jogos [26, 2, 7, 17, 12, 42] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col78:36: América de Cali tabela [21, 10, 7, 4, 30, 23] jogos [21, 9, 7, 5, 30, 25] — a diferença é a do Deportivo Cali ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: América de Cali 1-1 Deportivo Cali, Deportivo Cali 2-2 América de Cali, América de Cali 2-1 Deportivo Cali, Deportivo Cali 2-0 América de Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col78:36: Atlético Nacional tabela [21, 10, 3, 8, 25, 18] jogos [21, 10, 3, 8, 25, 19] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col78:36: Deportivo Cali tabela [21, 5, 6, 10, 27, 33] jogos [21, 6, 6, 9, 29, 33] — a diferença é a do América de Cali ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: América de Cali 1-1 Deportivo Cali, Deportivo Cali 2-2 América de Cali, América de Cali 2-1 Deportivo Cali, Deportivo Cali 2-0 América de Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col78:36: Atlético Bucaramanga tabela [21, 4, 8, 9, 29, 30] jogos [21, 4, 8, 9, 26, 30] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col78:49: Independiente Medellín tabela [21, 2, 9, 10, 18, 34] jogos [21, 2, 9, 10, 19, 34] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)

### 1979

- CO-015: os 36 jogos das fases finais da RSSSF (col79, da linha 56 em diante) batem com os da Wikipédia em espanhol menos a 2ª rodada do quadrangular B (Cali 1-1 Magdalena na Wikipédia, 0-0 na RSSSF): corrigido para 0-0, que fecha a tabela do grupo (col79:103). A 1ª rodada do grupo B troca o mando (RSSSF Santa Fe 1-1 Cali, Wikipédia Cali 1-1 Santa Fe): sem 3ª fonte, fica o da Wikipédia. O "Apertura: Cali 2-0 Magdalena x 0-0" da amostra da revisão é esse jogo do quadrangular; o 2-0 do Apertura fica
- CO-022: a tabela do Apertura da RSSSF (col79:14) traz "Independiente Santa Fe 26 5 17 3" (5+17+3 = 25 jogos): o leitor não aceita a linha e a tabela fica em duas (col79:15, 6 clubes, e col79:22, 7 clubes), cada uma comparada com a campanha dos clubes dela; nenhum dos 13 clubes fecha, com diferenças que não cabem num jogo só: os jogos do Apertura da Wikipédia em espanhol têm vários placares que a tabela da RSSSF não confirma, e a RSSSF não lista esses jogos (sem 2ª fonte dos jogos, ficam os da Wikipédia)
- tabela publicada x jogos — col79:15: América de Cali tabela [26, 13, 8, 5, 29, 19] jogos [26, 12, 9, 5, 26, 18] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col79:15: Deportivo Cali tabela [26, 13, 8, 5, 37, 27] jogos [26, 13, 8, 5, 39, 28] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col79:15: Once Caldas tabela [26, 13, 7, 6, 42, 24] jogos [26, 12, 7, 7, 40, 24] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col79:15: Junior de Barranquilla tabela [26, 13, 6, 7, 36, 27] jogos [26, 12, 7, 7, 34, 28] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col79:15: Unión Magdalena tabela [26, 9, 10, 7, 27, 25] jogos [26, 9, 9, 8, 24, 23] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col79:15: Independiente Medellín tabela [26, 9, 9, 8, 34, 30] jogos [26, 9, 10, 7, 34, 29] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col79:22: Millonarios tabela [26, 11, 4, 11, 42, 37] jogos [26, 13, 3, 10, 45, 33] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col79:22: Atlético Nacional tabela [26, 8, 8, 10, 32, 38] jogos [26, 7, 7, 12, 28, 39] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col79:22: Deportes Quindío tabela [26, 7, 10, 9, 27, 24] jogos [26, 8, 9, 9, 27, 23] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col79:22: Atlético Bucaramanga tabela [26, 8, 7, 11, 34, 38] jogos [26, 8, 7, 11, 35, 40] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col79:22: Deportivo Pereira tabela [26, 8, 7, 11, 34, 41] jogos [26, 8, 5, 13, 30, 36] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col79:22: Cúcuta Deportivo tabela [26, 6, 10, 10, 27, 40] jogos [26, 6, 11, 9, 25, 38] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col79:22: Deportes Tolima tabela [26, 2, 6, 18, 22, 58] jogos [26, 3, 6, 17, 25, 54] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col79:39: América de Cali tabela [21, 13, 5, 3, 33, 14] jogos [21, 13, 5, 3, 34, 14] — a diferença é a do Atlético Nacional ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: América de Cali 2-0 Atlético Nacional (1979-04-22), Atlético Nacional 2-1 América de Cali, América de Cali 3-1 Atlético Nacional (1979-08-26), América de Cali 0-0 Atlético Nacional (1979-11-04), Atlético Nacional 4-2 América de Cali (1979-11-25)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col79:39: Deportivo Cali tabela [21, 11, 5, 5, 30, 21] jogos [21, 11, 5, 5, 31, 21] — a diferença é a do Atlético Nacional ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Atlético Nacional 1-2 Deportivo Cali (1979-03-18), Deportivo Cali 1-0 Atlético Nacional (1979-05-24), Deportivo Cali 2-2 Atlético Nacional (1979-09-12)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col79:39: Deportivo Pereira tabela [21, 11, 4, 6, 41, 28] jogos [21, 11, 5, 5, 42, 33] — a tabela não fecha consigo mesma (vitórias somam 99 e derrotas 102; empates somam 93, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col79:39: Unión Magdalena tabela [21, 10, 4, 7, 24, 20] jogos [21, 10, 5, 6, 24, 20] — a tabela não fecha consigo mesma (vitórias somam 99 e derrotas 102; empates somam 93, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col79:39: Atlético Nacional tabela [21, 5, 13, 3, 26, 22] jogos [21, 5, 13, 3, 26, 23] — a diferença é a do América de Cali ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: América de Cali 2-0 Atlético Nacional (1979-04-22), Atlético Nacional 2-1 América de Cali, América de Cali 3-1 Atlético Nacional (1979-08-26), América de Cali 0-0 Atlético Nacional (1979-11-04), Atlético Nacional 4-2 América de Cali (1979-11-25)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col79:39: Deportes Quindío tabela [21, 7, 8, 6, 26, 21] jogos [21, 8, 7, 6, 27, 22] — a diferença é a do Deportes Tolima ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportes Quindío 0-0 Deportes Tolima (1979-03-28), Deportes Tolima 0-0 Deportes Quindío, Deportes Tolima 1-2 Deportes Quindío (1979-08-19), Deportes Quindío 2-1 Deportes Tolima (1979-10-28)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col79:39: Junior de Barranquilla tabela [21, 7, 8, 6, 25, 24] jogos [21, 6, 8, 7, 25, 27] — a diferença vem de Junior de Barranquilla x Atlético Bucaramanga (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — col79:39: Millonarios tabela [21, 7, 7, 7, 36, 29] jogos [21, 8, 7, 6, 38, 26] — a tabela não fecha consigo mesma (vitórias somam 99 e derrotas 102; empates somam 93, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col79:39: Independiente Santa Fe tabela [21, 7, 7, 7, 35, 33] jogos [21, 7, 8, 6, 32, 28] — a tabela não fecha consigo mesma (vitórias somam 99 e derrotas 102; empates somam 93, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col79:39: Atlético Bucaramanga tabela [21, 7, 5, 9, 26, 36] jogos [21, 7, 5, 9, 27, 36] — a diferença vem de Junior de Barranquilla x Atlético Bucaramanga (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — col79:39: Once Caldas tabela [21, 7, 4, 10, 34, 28] jogos [21, 7, 4, 10, 34, 30] — a tabela não fecha consigo mesma (vitórias somam 99 e derrotas 102; empates somam 93, ímpar): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col79:39: Deportes Tolima tabela [21, 3, 7, 11, 16, 37] jogos [21, 3, 6, 12, 17, 38] — a diferença é a do Deportes Quindío ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportes Quindío 0-0 Deportes Tolima (1979-03-28), Deportes Tolima 0-0 Deportes Quindío, Deportes Tolima 1-2 Deportes Quindío (1979-08-19), Deportes Quindío 2-1 Deportes Tolima (1979-10-28)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- corrigido — América de Cali x Deportivo Cali (1979-06-28): final do Apertura (julho), não decide o título do ano: nível 0 (CO-014)
- corrigido — Deportivo Cali x América de Cali (1979-07-01): final do Apertura (julho), não decide o título do ano: nível 0 (CO-014)
- corrigido — Deportivo Cali x Unión Magdalena (1979-11-07): quadrangular semifinal B, 2ª rodada (07/11): a Wikipédia em espanhol dá Cali 1-1 Magdalena; a RSSSF (col79:67) dá 0-0, e a tabela do grupo na RSSSF (col79:103) só fecha com o 0-0 (Magdalena 5-2, Cali 5-4) (CO-015)
- decidido fora de campo — Junior de Barranquilla 1-0 Atlético Bucaramanga (s/d): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 1980

- CO-020: a Wikipédia em espanhol não traz a data das rodadas (só a das finais) e a RSSSF só tem as tabelas: os jogos ficam sem data
- tabela publicada x jogos — col80:16: Deportes Quindío tabela [26, 9, 9, 8, 25, 29] jogos [26, 9, 9, 8, 24, 23] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col80:16: Unión Magdalena tabela [26, 8, 8, 10, 27, 36] jogos [26, 8, 8, 10, 25, 36] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col80:28: Cúcuta Deportivo tabela [26, 3, 9, 14, 21, 39] jogos [26, 3, 10, 13, 21, 37] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col80:38: Deportivo Pereira tabela [21, 6, 9, 6, 38, 39] jogos [21, 7, 8, 6, 38, 38] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col80:38: Once Caldas tabela [21, 4, 10, 7, 18, 22] jogos [21, 4, 10, 7, 18, 23] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col80:38: Deportes Quindío tabela [21, 2, 10, 9, 15, 24] jogos [21, 2, 10, 9, 16, 30] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col80:50: Cúcuta Deportivo tabela [21, 10, 8, 3, 33, 22] jogos [21, 10, 8, 3, 34, 22] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col80:50: Deportes Tolima tabela [21, 9, 8, 4, 29, 21] jogos [21, 9, 8, 4, 30, 21] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col80:50: Unión Magdalena tabela [21, 6, 7, 8, 19, 24] jogos [21, 4, 8, 9, 20, 27] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col80:73: América de Cali tabela [6, 4, 1, 1, 9, 4] jogos [6, 2, 1, 3, 9, 9] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col80:73: Deportivo Cali tabela [6, 3, 2, 1, 11, 6] jogos [6, 6, 0, 0, 16, 7] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col80:73: Millonarios tabela [6, 2, 1, 3, 8, 13] jogos [6, 2, 1, 3, 9, 10] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col80:73: Cúcuta Deportivo tabela [6, 0, 2, 4, 6, 11] jogos [6, 0, 2, 4, 4, 12] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col80:80: Junior de Barranquilla tabela [6, 3, 2, 1, 8, 10] jogos [5, 1, 0, 4, 3, 9] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — col80:80: Atlético Nacional tabela [6, 3, 1, 2, 11, 9] jogos [3, 3, 0, 0, 8, 2] — faltam 3 jogo(s) do clube na página
- tabela publicada x jogos — col80:80: Once Caldas tabela [6, 2, 1, 3, 17, 13] jogos [5, 2, 1, 2, 10, 8] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — col80:80: Deportivo Pereira tabela [6, 1, 2, 3, 8, 12] jogos [5, 2, 1, 2, 8, 10] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — col80:90: Junior de Barranquilla tabela [6, 3, 3, 0, 9, 6] jogos [6, 2, 4, 0, 7, 4] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col80:90: Deportivo Cali tabela [6, 2, 3, 1, 11, 10] jogos [6, 2, 3, 1, 10, 7] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col80:90: América de Cali tabela [6, 1, 2, 3, 5, 7] jogos [6, 1, 2, 3, 8, 11] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col80:90: Atlético Nacional tabela [6, 0, 4, 2, 9, 11] jogos [6, 1, 3, 2, 9, 12] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- corrigido — Junior de Barranquilla x Deportivo Cali (1980-07-16): final do Apertura (julho), não decide o título do ano: nível 0 (CO-014)
- corrigido — Deportivo Cali x Junior de Barranquilla (1980-07-20): final do Apertura (julho), não decide o título do ano: nível 0 (CO-014)
- decidido fora de campo — Deportes Tolima 0-1 Atlético Nacional (1980-10-30): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 1981

- CO-020: a Wikipédia em espanhol não traz a data das rodadas e a RSSSF só tem as tabelas: os jogos ficam sem data
- tabela publicada x jogos — col81:15: Atlético Nacional tabela [26, 13, 7, 6, 41, 32] jogos [26, 14, 7, 5, 45, 33] — a tabela não fecha consigo mesma (vitórias somam 125 e derrotas 123): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col81:15: Unión Magdalena tabela [26, 9, 9, 8, 23, 28] jogos [26, 8, 9, 9, 23, 28] — a tabela não fecha consigo mesma (vitórias somam 125 e derrotas 123): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col81:15: Independiente Medellín tabela [26, 7, 8, 11, 26, 36] jogos [26, 6, 8, 12, 25, 37] — a tabela não fecha consigo mesma (vitórias somam 125 e derrotas 123): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col81:15: Once Caldas tabela [26, 7, 6, 13, 32, 41] jogos [26, 7, 6, 13, 31, 41] — a tabela não fecha consigo mesma (vitórias somam 125 e derrotas 123): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col81:63: América de Cali tabela [6, 4, 1, 1, 12, 1] jogos [6, 4, 1, 1, 8, 3] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col81:63: Junior de Barranquilla tabela [6, 4, 1, 1, 11, 9] jogos [6, 0, 3, 3, 2, 7] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col81:63: Millonarios tabela [6, 1, 1, 4, 5, 12] jogos [6, 4, 1, 1, 11, 6] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col81:63: Unión Magdalena tabela [6, 1, 1, 4, 3, 9] jogos [6, 1, 1, 4, 4, 9] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col81:70: Deportes Tolima tabela [6, 2, 4, 0, 6, 4] jogos [6, 1, 1, 4, 3, 7] — a diferença vem de Deportes Tolima x Deportes Quindío (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — col81:70: Atlético Nacional tabela [6, 2, 3, 1, 8, 4] jogos [6, 3, 1, 2, 7, 6] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col81:70: Deportivo Cali tabela [6, 2, 2, 2, 10, 9] jogos [6, 4, 0, 2, 10, 4] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col81:70: Deportes Quindío tabela [6, 0, 3, 3, 3, 10] jogos [6, 2, 2, 2, 3, 6] — a diferença vem de Deportes Tolima x Deportes Quindío (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — col81:80: Atlético Nacional tabela [6, 3, 2, 1, 7, 6] jogos [6, 4, 1, 1, 9, 5] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col81:80: Deportes Tolima tabela [6, 2, 2, 2, 10, 9] jogos [6, 2, 1, 3, 4, 5] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col81:80: América de Cali tabela [6, 1, 3, 2, 6, 8] jogos [6, 3, 2, 1, 5, 2] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col81:80: Junior de Barranquilla tabela [6, 1, 3, 2, 10, 10] jogos [6, 0, 2, 4, 3, 9] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- decidido fora de campo — Deportes Tolima 0-2 Deportes Quindío (s/d): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 1982

- CO-020: a Wikipédia em espanhol não traz a data das rodadas em parte do ano (26 dos 61 títulos de rodada) e a RSSSF só tem as tabelas: os jogos ficam sem data
- tabela publicada x jogos — col82:15: Deportivo Cali tabela [26, 13, 7, 6, 45, 30] jogos [26, 14, 6, 6, 45, 29] — a diferença é a do Cúcuta Deportivo ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportivo Cali 2-1 Cúcuta Deportivo (1982-03-21), Cúcuta Deportivo 1-1 Deportivo Cali (1982-05-16), Cúcuta Deportivo 0-1 Deportivo Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col82:15: Cúcuta Deportivo tabela [26, 10, 6, 10, 36, 38] jogos [26, 10, 5, 11, 35, 38] — a diferença é a do Deportivo Cali ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportivo Cali 2-1 Cúcuta Deportivo (1982-03-21), Cúcuta Deportivo 1-1 Deportivo Cali (1982-05-16), Cúcuta Deportivo 0-1 Deportivo Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col82:39: Deportivo Pereira tabela [21, 7, 10, 4, 27, 22] jogos [21, 7, 10, 4, 28, 24] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col82:39: Independiente Santa Fe tabela [21, 6, 8, 7, 41, 36] jogos [21, 5, 8, 8, 41, 36] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col82:49: Millonarios tabela [21, 12, 5, 4, 33, 12] jogos [21, 12, 5, 4, 35, 13] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col82:49: Atlético Bucaramanga tabela [21, 7, 1, 13, 26, 42] jogos [21, 7, 1, 13, 26, 44] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col82:62: Millonarios tabela [14, 6, 3, 5, 17, 15] jogos [14, 5, 3, 6, 15, 18] — a diferença é a do Independiente Medellín ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Medellín 2-1 Millonarios (1982-03-17), Millonarios 3-1 Independiente Medellín (1982-05-12), Independiente Medellín 0-0 Millonarios, Independiente Medellín 3-1 Millonarios, Millonarios 2-0 Independiente Medellín); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col82:62: Independiente Medellín tabela [14, 4, 3, 7, 13, 18] jogos [14, 5, 3, 6, 16, 16] — a diferença é a do Millonarios ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Medellín 2-1 Millonarios (1982-03-17), Millonarios 3-1 Independiente Medellín (1982-05-12), Independiente Medellín 0-0 Millonarios, Independiente Medellín 3-1 Millonarios, Millonarios 2-0 Independiente Medellín); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- corrigido — Deportivo Cali x América de Cali (1982-07-18): final do Apertura (julho), não decide o título do ano: nível 0 (CO-014)
- corrigido — América de Cali x Deportivo Cali (1982-07-20): final do Apertura (julho), não decide o título do ano: nível 0 (CO-014)
- decidido fora de campo — Independiente Medellín 2-0 Atlético Nacional (1982-05-02): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 1983

- CO-020: a Wikipédia em espanhol não traz a data das rodadas em parte do ano (14 dos 54 títulos de rodada) e a RSSSF só tem as tabelas: os jogos ficam sem data
- tabela publicada x jogos — col83:16: Deportivo Cali tabela [14, 6, 4, 4, 18, 14] jogos [14, 6, 5, 3, 17, 12] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col83:16: Independiente Santa Fe tabela [14, 6, 1, 7, 15, 18] jogos [14, 6, 1, 7, 15, 16] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col83:16: Deportes Tolima tabela [14, 4, 5, 5, 14, 19] jogos [14, 4, 4, 6, 14, 21] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col83:16: Unión Magdalena tabela [14, 4, 4, 6, 20, 21] jogos [14, 3, 6, 5, 18, 18] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col83:26: Millonarios tabela [14, 7, 4, 3, 21, 17] jogos [14, 7, 4, 3, 19, 17] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col83:36: Once Caldas tabela [2, 1, 1, 0, 4, 2] jogos [2, 1, 1, 0, 2, 1] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col83:36: Junior de Barranquilla tabela [2, 0, 1, 1, 2, 4] jogos [2, 1, 0, 1, 2, 2] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col83:36: Independiente Medellín tabela [2, 1, 0, 1, 2, 2] jogos [2, 0, 1, 1, 1, 2] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col83:46: Junior de Barranquilla tabela [26, 13, 8, 5, 48, 25] jogos [26, 13, 8, 5, 48, 26] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col83:46: Independiente Santa Fe tabela [26, 14, 4, 8, 54, 36] jogos [26, 14, 5, 7, 53, 33] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col83:46: Independiente Medellín tabela [26, 7, 14, 5, 29, 28] jogos [26, 6, 15, 5, 27, 27] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col83:46: Deportivo Pereira tabela [26, 11, 4, 11, 35, 39] jogos [26, 10, 4, 12, 34, 39] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col83:46: Deportivo Cali tabela [26, 10, 5, 11, 29, 30] jogos [26, 10, 5, 11, 29, 29] — a diferença vem de Deportes Quindío x Deportivo Cali (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — col83:46: Unión Magdalena tabela [26, 8, 8, 10, 24, 29] jogos [26, 8, 7, 11, 23, 30] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col83:46: Once Caldas tabela [26, 5, 14, 7, 28, 31] jogos [26, 7, 13, 6, 28, 28] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col83:46: Deportes Quindío tabela [26, 4, 5, 17, 16, 42] jogos [26, 4, 5, 17, 15, 42] — a diferença vem de Deportes Quindío x Deportivo Cali (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — col83:78: América de Cali tabela [14, 7, 5, 2, 23, 15] jogos [14, 6, 6, 2, 21, 14] — a diferença é a do Independiente Medellín ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: América de Cali 5-2 Independiente Medellín, Independiente Medellín 1-0 América de Cali, América de Cali 1-0 Independiente Medellín, Independiente Medellín 0-0 América de Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col83:78: Independiente Medellín tabela [14, 1, 5, 8, 8, 16] jogos [14, 1, 6, 7, 7, 14] — a diferença é a do América de Cali ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: América de Cali 5-2 Independiente Medellín, Independiente Medellín 1-0 América de Cali, América de Cali 1-0 Independiente Medellín, Independiente Medellín 0-0 América de Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- decidido fora de campo — Deportes Quindío 1-0 Deportivo Cali (s/d): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)
- decidido fora de campo — Deportivo Cali 0-2 Millonarios (s/d): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 1984

- CO-020: a Wikipédia em espanhol não traz a data das rodadas e a RSSSF só tem as tabelas: os jogos ficam sem data
- tabela publicada x jogos — col84:16: Junior de Barranquilla tabela [14, 11, 0, 3, 28, 9] jogos [12, 7, 3, 2, 16, 12] — a outra tabela publicada (col84) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — col84:16: Atlético Nacional tabela [14, 9, 2, 3, 19, 8] jogos [12, 7, 3, 2, 22, 9] — a outra tabela publicada (col84) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — col84:16: Deportes Quindío tabela [14, 5, 4, 5, 12, 21] jogos [12, 3, 3, 6, 15, 19] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col84:16: Independiente Santa Fe tabela [14, 5, 2, 7, 17, 24] jogos [12, 4, 3, 5, 21, 18] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col84:16: Deportivo Cali tabela [14, 5, 1, 8, 13, 16] jogos [12, 4, 4, 4, 16, 15] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col84:16: Deportivo Pereira tabela [14, 4, 2, 8, 15, 19] jogos [12, 5, 4, 3, 17, 22] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col84:16: Cúcuta Deportivo tabela [14, 1, 3, 10, 14, 32] jogos [12, 0, 4, 8, 10, 22] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col84:28: Millonarios tabela [14, 5, 6, 3, 23, 25] jogos [14, 5, 6, 3, 23, 15] — a outra tabela publicada (col84) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — col84:36: América de Cali tabela [2, 2, 0, 0, 3, 0] jogos [2, 1, 0, 1, 4, 3] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col84:36: Junior de Barranquilla tabela [2, 0, 0, 2, 0, 3] jogos [4, 2, 0, 2, 8, 2] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — col84:36: Atlético Nacional tabela [2, 1, 1, 0, 4, 3] jogos [4, 2, 0, 2, 2, 8] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — col84:36: Deportes Tolima tabela [2, 0, 1, 1, 3, 4] jogos [2, 1, 0, 1, 3, 4] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col84:46: Independiente Medellín tabela [26, 10, 11, 5, 32, 18] jogos [26, 10, 11, 5, 34, 18] — a diferença é a do Independiente Santa Fe ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Santa Fe 0-0 Independiente Medellín, Independiente Medellín 3-0 Independiente Santa Fe); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col84:46: Independiente Santa Fe tabela [26, 9, 8, 9, 36, 31] jogos [26, 9, 8, 9, 36, 33] — a diferença é a do Independiente Medellín ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Santa Fe 0-0 Independiente Medellín, Independiente Medellín 3-0 Independiente Santa Fe); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar

### 1985

- CO-020: a Wikipédia em espanhol não traz a data das rodadas e a RSSSF só tem as tabelas: os jogos ficam sem data
- tabela publicada x jogos — col85:16: Millonarios tabela [14, 5, 6, 3, 15, 12] jogos [14, 3, 7, 4, 12, 12] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col85:16: Atlético Bucaramanga tabela [14, 5, 5, 4, 26, 21] jogos [14, 5, 5, 4, 27, 21] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col85:16: Unión Magdalena tabela [14, 4, 5, 5, 13, 14] jogos [14, 4, 5, 5, 13, 17] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col85:16: Deportivo Pereira tabela [14, 2, 8, 4, 18, 19] jogos [14, 3, 8, 3, 20, 17] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col85:16: Deportes Tolima tabela [14, 1, 8, 5, 11, 21] jogos [14, 0, 8, 6, 9, 21] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col85:26: Once Caldas tabela [14, 5, 5, 4, 15, 18] jogos [14, 5, 4, 5, 14, 18] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col85:26: Independiente Santa Fe tabela [14, 2, 6, 6, 22, 26] jogos [14, 3, 6, 5, 22, 24] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col85:26: Deportes Quindío tabela [14, 3, 3, 8, 13, 22] jogos [14, 4, 3, 7, 13, 20] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col85:36: Junior de Barranquilla tabela [2, 1, 1, 0, 2, 0] jogos [2, 2, 0, 0, 6, 2] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col85:36: Independiente Medellín tabela [2, 0, 1, 1, 0, 2] jogos [2, 1, 1, 0, 2, 1] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col85:36: América de Cali tabela [2, 1, 1, 0, 4, 3] jogos [4, 1, 1, 2, 3, 6] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — col85:36: Deportivo Cali tabela [2, 0, 1, 1, 3, 4] jogos [4, 0, 2, 2, 1, 3] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — col85:46: América de Cali tabela [26, 16, 6, 4, 38, 18] jogos [26, 17, 5, 4, 39, 18] — a diferença é a do Independiente Medellín ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Medellín 0-1 América de Cali, América de Cali 1-0 Independiente Medellín, Independiente Medellín 1-1 América de Cali, América de Cali 1-0 Independiente Medellín); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col85:46: Deportivo Cali tabela [26, 12, 12, 2, 36, 17] jogos [26, 11, 13, 2, 33, 16] — a diferença é a do Atlético Nacional ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportivo Cali 0-0 Atlético Nacional, Atlético Nacional 1-1 Deportivo Cali, Deportivo Cali 4-1 Atlético Nacional, Atlético Nacional 0-2 Deportivo Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col85:46: Atlético Nacional tabela [26, 12, 6, 8, 43, 30] jogos [26, 12, 7, 7, 42, 27] — a diferença é a do Deportivo Cali ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportivo Cali 0-0 Atlético Nacional, Atlético Nacional 1-1 Deportivo Cali, Deportivo Cali 4-1 Atlético Nacional, Atlético Nacional 0-2 Deportivo Cali); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col85:46: Deportes Quindío tabela [26, 11, 7, 8, 30, 33] jogos [26, 10, 7, 9, 27, 33] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col85:46: Millonarios tabela [26, 10, 9, 7, 41, 39] jogos [26, 10, 9, 7, 43, 41] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col85:46: Independiente Medellín tabela [26, 10, 6, 10, 39, 32] jogos [26, 10, 5, 11, 39, 33] — a diferença é a do América de Cali ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Medellín 0-1 América de Cali, América de Cali 1-0 Independiente Medellín, Independiente Medellín 1-1 América de Cali, América de Cali 1-0 Independiente Medellín); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col85:46: Deportivo Pereira tabela [26, 9, 8, 9, 40, 38] jogos [26, 10, 8, 8, 43, 37] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col85:46: Atlético Bucaramanga tabela [26, 9, 7, 10, 39, 39] jogos [26, 9, 6, 11, 38, 41] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col85:46: Junior de Barranquilla tabela [26, 9, 4, 13, 37, 33] jogos [26, 9, 4, 13, 37, 35] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col85:46: Once Caldas tabela [26, 7, 6, 13, 23, 37] jogos [26, 7, 6, 13, 23, 38] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col85:46: Independiente Santa Fe tabela [26, 6, 4, 16, 28, 52] jogos [26, 7, 3, 16, 32, 51] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col85:78: Deportivo Cali tabela [14, 8, 3, 3, 22, 8] jogos [14, 8, 3, 3, 20, 7] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col85:78: Junior de Barranquilla tabela [14, 5, 6, 3, 20, 17] jogos [14, 6, 5, 3, 19, 15] — a diferença é a do Independiente Medellín ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Junior de Barranquilla 6-4 Independiente Medellín, Independiente Medellín 1-0 Junior de Barranquilla, Junior de Barranquilla 1-0 Independiente Medellín, Independiente Medellín 1-1 Junior de Barranquilla); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col85:78: Independiente Medellín tabela [14, 4, 5, 5, 22, 20] jogos [14, 4, 4, 6, 20, 19] — a diferença é a do Junior de Barranquilla ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Junior de Barranquilla 6-4 Independiente Medellín, Independiente Medellín 1-0 Junior de Barranquilla, Junior de Barranquilla 1-0 Independiente Medellín, Independiente Medellín 1-1 Junior de Barranquilla); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col85:78: Unión Magdalena tabela [14, 2, 3, 9, 16, 27] jogos [14, 2, 3, 9, 15, 27] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col85:78: Atlético Bucaramanga tabela [14, 2, 3, 9, 20, 34] jogos [14, 2, 3, 9, 20, 32] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)

### 1986

- só 21 jogos do octogonal e 8 dos 14 clubes na classificação: nem a RSSSF nem a Wikipédia em espanhol (baixada de novo em 24/11/2026, igual) trazem os jogos que faltam, e a pesquisa por uma 3ª fonte não achou outra (CO-006)
- CO-020: a Wikipédia em espanhol não traz a data das rodadas e a RSSSF só tem as tabelas: os jogos ficam sem data
- tabela publicada x jogos — col86:36: Junior de Barranquilla tabela [2, 0, 2, 0, 1, 1] jogos [0, 0, 0, 0, 0, 0] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col86:36: Independiente Medellín tabela [2, 0, 2, 0, 1, 1] jogos [3, 0, 1, 2, 2, 6] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — col86:36: Millonarios tabela [2, 1, 0, 1, 3, 2] jogos [4, 1, 2, 1, 4, 2] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — col86:36: América de Cali tabela [2, 1, 0, 1, 2, 3] jogos [3, 2, 1, 0, 3, 1] — sobram 1 jogo(s) do clube na página
- linha lida como jogo e descartada (clube não reconhecido): wiki-es_1986:733 «América x »

### 1987

- sem ocorrências

### 1988

- Finalización com 12 jogos por clube (de 28): nem a RSSSF nem a Wikipédia em espanhol (baixada de novo em 24/11/2026, igual) trazem os jogos que faltam, e a pesquisa por uma 3ª fonte não achou outra (CO-006)
- CO-020: a Wikipédia em espanhol não traz a data das rodadas e a RSSSF só tem as tabelas: os jogos ficam sem data
- CO-022: a tabela col88:78 é a do Finalización (28 jogos por clube); a Wikipédia em espanhol tem só parte dos jogos dele (CO-006) e a soma mais próxima mistura jogos de outras fases: por isso "faltam" e "sobram" jogos em todas as linhas. A classificação de 1988 é a soma das tabelas da RSSSF (CO-006)
- tabela publicada x jogos — col88:18: Deportes Tolima tabela [8, 1, 3, 4, 11, 22] jogos [8, 1, 3, 4, 11, 12] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col88:26: Deportes Quindío tabela [8, 1, 5, 2, 6, 9] jogos [8, 1, 5, 2, 7, 10] — a diferença é a do Once Caldas ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Once Caldas 0-0 Deportes Quindío, Deportes Quindío 2-1 Once Caldas); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col88:26: Once Caldas tabela [8, 1, 3, 4, 5, 7] jogos [8, 1, 3, 4, 6, 8] — a diferença é a do Deportes Quindío ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Once Caldas 0-0 Deportes Quindío, Deportes Quindío 2-1 Once Caldas); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col88:45: Atlético Nacional tabela [4, 2, 2, 0, 5, 2] jogos [4, 1, 3, 0, 3, 2] — a diferença é a do Deportivo Pereira ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Atlético Nacional 1-0 Deportivo Pereira, Deportivo Pereira 1-1 Atlético Nacional, Atlético Nacional 0-0 Deportivo Pereira, Deportivo Pereira 0-0 Atlético Nacional, Deportivo Pereira 0-4 Atlético Nacional, Atlético Nacional 2-1 Deportivo Pereira); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col88:45: Deportivo Pereira tabela [4, 0, 2, 2, 1, 4] jogos [4, 0, 3, 1, 1, 2] — a diferença é a do Atlético Nacional ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Atlético Nacional 1-0 Deportivo Pereira, Deportivo Pereira 1-1 Atlético Nacional, Atlético Nacional 0-0 Deportivo Pereira, Deportivo Pereira 0-0 Atlético Nacional, Deportivo Pereira 0-4 Atlético Nacional, Atlético Nacional 2-1 Deportivo Pereira); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col88:69: Once Caldas tabela [4, 0, 2, 2, 5, 9] jogos [4, 0, 1, 3, 5, 9] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col88:78: Millonarios tabela [28, 19, 4, 5, 49, 21] jogos [40, 24, 9, 7, 59, 27] — sobram 12 jogo(s) do clube na página
- tabela publicada x jogos — col88:78: Independiente Santa Fe tabela [28, 16, 9, 3, 44, 21] jogos [18, 9, 3, 6, 27, 20] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — col88:78: Atlético Nacional tabela [28, 16, 7, 5, 44, 23] jogos [40, 24, 10, 6, 60, 27] — sobram 12 jogo(s) do clube na página
- tabela publicada x jogos — col88:78: Junior de Barranquilla tabela [28, 12, 9, 7, 46, 28] jogos [20, 4, 7, 9, 16, 24] — faltam 8 jogo(s) do clube na página
- tabela publicada x jogos — col88:78: América de Cali tabela [28, 13, 5, 10, 48, 42] jogos [20, 7, 8, 5, 22, 25] — faltam 8 jogo(s) do clube na página
- tabela publicada x jogos — col88:78: Deportes Quindío tabela [28, 13, 5, 10, 37, 34] jogos [18, 6, 5, 7, 19, 24] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — col88:78: Independiente Medellín tabela [28, 9, 12, 7, 30, 28] jogos [18, 3, 9, 6, 14, 21] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — col88:78: Deportivo Pereira tabela [28, 8, 14, 6, 32, 28] jogos [16, 4, 7, 5, 11, 14] — faltam 12 jogo(s) do clube na página
- tabela publicada x jogos — col88:78: Cúcuta Deportivo tabela [28, 10, 7, 11, 37, 42] jogos [18, 6, 5, 7, 17, 21] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — col88:78: Deportes Tolima tabela [28, 8, 10, 10, 24, 32] jogos [18, 6, 5, 7, 27, 24] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — col88:78: Deportivo Cali tabela [28, 8, 6, 14, 30, 37] jogos [36, 12, 11, 13, 43, 41] — sobram 8 jogo(s) do clube na página
- tabela publicada x jogos — col88:78: Sporting de Barranquilla tabela [28, 7, 7, 14, 28, 51] jogos [16, 3, 5, 8, 13, 24] — faltam 12 jogo(s) do clube na página
- tabela publicada x jogos — col88:78: Atlético Bucaramanga tabela [28, 5, 10, 13, 25, 37] jogos [18, 4, 5, 9, 13, 25] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — col88:78: Once Caldas tabela [28, 3, 9, 16, 26, 49] jogos [18, 2, 5, 11, 15, 26] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — col88:78: Unión Magdalena tabela [28, 2, 8, 18, 16, 43] jogos [18, 3, 4, 11, 12, 25] — faltam 10 jogo(s) do clube na página

### 1989

- título não concedido: a fase final foi suspensa depois do assassinato do árbitro Álvaro Ortega (RSSSF)

### 1990

- CO-022: falta um Pereira x Cúcuta no Apertura (só o Cúcuta 0-1 Pereira da 13ª rodada; o Pereira não recebe o Cúcuta): pela tabela da RSSSF (col90:17 e a geral col90:55) o Pereira ganhou 1-0; nenhuma fonte traz o jogo, que fica de fora
- tabela publicada x jogos — col90:17: Independiente Santa Fe tabela [12, 5, 6, 1, 19, 8] jogos [12, 4, 7, 1, 17, 7] — a diferença é a do Deportes Tolima ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Santa Fe 1-1 Deportes Tolima (1990-04-18), Deportes Tolima 1-1 Independiente Santa Fe (1990-04-27), Independiente Santa Fe 3-1 Deportes Tolima (1990-08-29), Deportes Tolima 1-2 Independiente Santa Fe (1990-10-17)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col90:17: Atlético Bucaramanga tabela [12, 5, 3, 4, 9, 9] jogos [12, 5, 3, 4, 9, 8] — a tabela não fecha consigo mesma (gols pró somam 203 e gols contra 204): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col90:17: Deportivo Cali tabela [12, 3, 6, 3, 17, 13] jogos [12, 3, 6, 3, 14, 13] — a diferença é a do Once Caldas ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Once Caldas 2-1 Deportivo Cali (1990-04-15), Deportivo Cali 3-2 Once Caldas (1990-05-02), Deportivo Cali 2-2 Once Caldas (1990-08-19), Once Caldas 0-1 Deportivo Cali (1990-10-07)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col90:17: Deportes Tolima tabela [12, 2, 6, 4, 10, 14] jogos [12, 2, 7, 3, 9, 12] — a diferença é a do Independiente Santa Fe ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Santa Fe 1-1 Deportes Tolima (1990-04-18), Deportes Tolima 1-1 Independiente Santa Fe (1990-04-27), Independiente Santa Fe 3-1 Deportes Tolima (1990-08-29), Deportes Tolima 1-2 Independiente Santa Fe (1990-10-17)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col90:17: Once Caldas tabela [12, 4, 1, 7, 13, 24] jogos [12, 4, 1, 7, 13, 21] — a diferença é a do Deportivo Cali ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Once Caldas 2-1 Deportivo Cali (1990-04-15), Deportivo Cali 3-2 Once Caldas (1990-05-02), Deportivo Cali 2-2 Once Caldas (1990-08-19), Once Caldas 0-1 Deportivo Cali (1990-10-07)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col90:36: Independiente Medellín tabela [28, 14, 10, 4, 36, 22] jogos [28, 15, 9, 4, 38, 23] — a tabela não fecha consigo mesma (gols pró somam 463 e gols contra 473): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col90:36: Deportivo Cali tabela [28, 11, 12, 5, 29, 29] jogos [28, 11, 12, 5, 30, 20] — a tabela não fecha consigo mesma (gols pró somam 463 e gols contra 473): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col90:36: Atlético Nacional tabela [28, 11, 10, 7, 36, 26] jogos [28, 11, 9, 8, 36, 27] — a tabela não fecha consigo mesma (gols pró somam 463 e gols contra 473): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col90:36: Independiente Santa Fe tabela [28, 10, 9, 9, 33, 38] jogos [28, 10, 9, 9, 34, 39] — a diferença é a do Deportes Tolima ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Santa Fe 1-1 Deportes Tolima (1990-04-18), Deportes Tolima 1-1 Independiente Santa Fe (1990-04-27), Independiente Santa Fe 3-1 Deportes Tolima (1990-08-29), Deportes Tolima 1-2 Independiente Santa Fe (1990-10-17)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col90:36: Deportes Tolima tabela [28, 8, 7, 13, 21, 34] jogos [28, 8, 7, 13, 22, 35] — a diferença é a do Independiente Santa Fe ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Santa Fe 1-1 Deportes Tolima (1990-04-18), Deportes Tolima 1-1 Independiente Santa Fe (1990-04-27), Independiente Santa Fe 3-1 Deportes Tolima (1990-08-29), Deportes Tolima 1-2 Independiente Santa Fe (1990-10-17)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col90:55: Independiente Medellín tabela [40, 18, 14, 8, 50, 37] jogos [40, 19, 13, 8, 52, 38] — a tabela não fecha consigo mesma (gols pró somam 666 e gols contra 677): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col90:55: Atlético Bucaramanga tabela [40, 20, 9, 11, 49, 36] jogos [40, 20, 9, 11, 49, 35] — a tabela não fecha consigo mesma (gols pró somam 666 e gols contra 677): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col90:55: Atlético Nacional tabela [40, 16, 15, 9, 55, 41] jogos [40, 16, 14, 10, 55, 42] — a tabela não fecha consigo mesma (gols pró somam 666 e gols contra 677): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col90:55: Deportivo Cali tabela [40, 14, 18, 8, 46, 42] jogos [40, 14, 18, 8, 44, 33] — a tabela não fecha consigo mesma (gols pró somam 666 e gols contra 677): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col90:55: Independiente Santa Fe tabela [40, 15, 15, 10, 52, 46] jogos [40, 14, 16, 10, 51, 46] — a diferença é a do Deportes Tolima ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Santa Fe 1-1 Deportes Tolima (1990-04-18), Deportes Tolima 1-1 Independiente Santa Fe (1990-04-27), Independiente Santa Fe 3-1 Deportes Tolima (1990-08-29), Deportes Tolima 1-2 Independiente Santa Fe (1990-10-17)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col90:55: Once Caldas tabela [40, 15, 13, 12, 44, 51] jogos [40, 15, 13, 12, 44, 48] — a tabela não fecha consigo mesma (gols pró somam 666 e gols contra 677): há erro de digitação nela, e esta é uma das linhas que não batem com os jogos
- tabela publicada x jogos — col90:55: Deportes Tolima tabela [40, 10, 13, 17, 31, 48] jogos [40, 10, 14, 16, 31, 47] — a diferença é a do Independiente Santa Fe ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Santa Fe 1-1 Deportes Tolima (1990-04-18), Deportes Tolima 1-1 Independiente Santa Fe (1990-04-27), Independiente Santa Fe 3-1 Deportes Tolima (1990-08-29), Deportes Tolima 1-2 Independiente Santa Fe (1990-10-17)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col90:83: América de Cali tabela [6, 3, 1, 2, 9, 4] jogos [6, 3, 1, 2, 8, 4] — a diferença é a do Deportivo Cali ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportivo Cali 0-2 América de Cali (1990-04-08), América de Cali 0-0 Deportivo Cali (1990-04-29), América de Cali 0-0 Deportivo Cali (1990-09-05), Deportivo Cali 2-2 América de Cali (1990-10-24), América de Cali 3-0 Deportivo Cali (1990-11-07), Deportivo Cali 2-0 América de Cali (1990-11-21)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col90:83: Deportivo Cali tabela [6, 3, 0, 3, 9, 12] jogos [6, 3, 0, 3, 9, 11] — a diferença é a do América de Cali ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportivo Cali 0-2 América de Cali (1990-04-08), América de Cali 0-0 Deportivo Cali (1990-04-29), América de Cali 0-0 Deportivo Cali (1990-09-05), Deportivo Cali 2-2 América de Cali (1990-10-24), América de Cali 3-0 Deportivo Cali (1990-11-07), Deportivo Cali 2-0 América de Cali (1990-11-21)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col90:97: Atlético Nacional tabela [6, 3, 1, 2, 7, 3] jogos [6, 3, 1, 2, 7, 4] — a outra tabela publicada (col90) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — col90:97: Atlético Bucaramanga tabela [6, 1, 3, 2, 5, 10] jogos [6, 1, 3, 2, 5, 11] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col90:97: Independiente Santa Fe tabela [6, 0, 3, 3, 5, 13] jogos [6, 0, 3, 3, 5, 11] — a outra tabela publicada (col90) fecha com os jogos: o erro é desta tabela

### 1991

- sem ocorrências

### 1992

- sem ocorrências

### 1993

- sem ocorrências

### 1994

- sem ocorrências

### 1995

- torneio de transição para o calendário europeu (Torneo Nivelación)

### 1995/96

- CO-022 e RC5-028: as tabelas dos grupos A e B da Copa Mustang I depois das fechas de bônus (col96:324 e :337, 18 jogos por clube) fecham com os jogos, sem a 2ª cópia da "Fecha 16 (derbies)" (col96:277-284). As tabelas de antes do bônus (col96:167 e :288, 16 jogos) contam as duas rodadas interzonais ("Oct 10 (A vs B)" e a Fecha 16, contra clubes do outro grupo), e a conferência só soma os jogos entre os clubes da tabela: por isso dá "faltam 2 jogos" em todos
- tabela publicada x jogos — col96:167: Deportivo Cali tabela [16, 10, 3, 3, 33, 17] jogos [14, 9, 3, 2, 32, 16] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col96:167: Deportes Tolima tabela [16, 8, 4, 4, 18, 19] jogos [14, 6, 4, 4, 14, 18] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col96:167: Millonarios tabela [16, 6, 6, 4, 21, 16] jogos [14, 5, 5, 4, 18, 14] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col96:167: Unión Magdalena tabela [16, 7, 3, 6, 20, 19] jogos [14, 6, 2, 6, 17, 18] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col96:167: Once Caldas tabela [16, 5, 7, 4, 22, 17] jogos [14, 5, 6, 3, 20, 13] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col96:167: Deportes Quindío tabela [16, 6, 3, 7, 23, 25] jogos [14, 5, 2, 7, 21, 24] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col96:167: Atlético Bucaramanga tabela [16, 5, 4, 7, 17, 20] jogos [14, 4, 3, 7, 14, 20] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col96:167: Independiente Medellín tabela [16, 2, 3, 11, 15, 30] jogos [14, 2, 3, 9, 14, 27] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col96:288: Atlético Nacional tabela [16, 9, 4, 3, 26, 19] jogos [14, 7, 4, 3, 23, 18] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col96:288: América de Cali tabela [16, 7, 5, 4, 34, 20] jogos [14, 6, 5, 3, 33, 19] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col96:288: Junior de Barranquilla tabela [16, 6, 4, 6, 22, 25] jogos [14, 6, 3, 5, 21, 22] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col96:288: Atlético Huila tabela [16, 5, 6, 5, 27, 30] jogos [14, 5, 6, 3, 26, 26] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col96:288: Envigado tabela [16, 4, 6, 6, 16, 18] jogos [14, 4, 5, 5, 16, 15] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col96:288: Independiente Santa Fe tabela [16, 4, 5, 7, 21, 24] jogos [14, 4, 4, 6, 19, 21] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col96:288: Deportivo Pereira tabela [16, 3, 8, 5, 19, 23] jogos [14, 2, 7, 5, 15, 21] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col96:288: Cortuluá tabela [16, 2, 7, 7, 15, 27] jogos [14, 2, 6, 6, 14, 25] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col96:360: Deportes Tolima tabela [30, 10, 14, 6, 38, 34] jogos [30, 10, 13, 7, 38, 35] — a diferença é a do Cortuluá ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportes Tolima 1-0 Cortuluá (1996-01-28), Cortuluá 2-1 Deportes Tolima (1996-03-24)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col96:360: Envigado tabela [30, 10, 10, 10, 33, 33] jogos [30, 9, 11, 10, 32, 33] — a diferença é a do Independiente Santa Fe ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Santa Fe 1-1 Envigado (1995-08-20), Envigado 0-1 Independiente Santa Fe (1995-10-15), Envigado 1-2 Independiente Santa Fe (1996-01-21), Independiente Santa Fe 1-1 Envigado (1996-03-17), Envigado 2-0 Independiente Santa Fe, Independiente Santa Fe 3-1 Envigado); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col96:360: Cortuluá tabela [30, 10, 9, 11, 35, 43] jogos [30, 11, 8, 11, 36, 43] — a diferença é a do Deportes Tolima ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportes Tolima 1-0 Cortuluá (1996-01-28), Cortuluá 2-1 Deportes Tolima (1996-03-24)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col96:360: Independiente Santa Fe tabela [30, 8, 7, 15, 43, 53] jogos [30, 8, 8, 14, 43, 52] — a diferença é a do Envigado ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Santa Fe 1-1 Envigado (1995-08-20), Envigado 0-1 Independiente Santa Fe (1995-10-15), Envigado 1-2 Independiente Santa Fe (1996-01-21), Independiente Santa Fe 1-1 Envigado (1996-03-17), Envigado 2-0 Independiente Santa Fe, Independiente Santa Fe 3-1 Envigado); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col96:723: Deportes Tolima tabela [48, 18, 19, 11, 60, 58] jogos [48, 18, 18, 12, 60, 59] — a diferença é a do Cortuluá ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportes Tolima 1-0 Cortuluá (1996-01-28), Cortuluá 2-1 Deportes Tolima (1996-03-24)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col96:723: Envigado tabela [48, 15, 17, 16, 52, 52] jogos [48, 14, 18, 16, 51, 52] — a diferença é a do Independiente Santa Fe ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Santa Fe 1-1 Envigado (1995-08-20), Envigado 0-1 Independiente Santa Fe (1995-10-15), Envigado 1-2 Independiente Santa Fe (1996-01-21), Independiente Santa Fe 1-1 Envigado (1996-03-17), Envigado 2-0 Independiente Santa Fe, Independiente Santa Fe 3-1 Envigado); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col96:723: Cortuluá tabela [48, 12, 18, 18, 52, 72] jogos [48, 13, 17, 18, 53, 72] — a diferença é a do Deportes Tolima ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Deportes Tolima 1-0 Cortuluá (1996-01-28), Cortuluá 2-1 Deportes Tolima (1996-03-24)); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- tabela publicada x jogos — col96:723: Independiente Santa Fe tabela [48, 14, 12, 22, 71, 80] jogos [48, 14, 13, 21, 71, 79] — a diferença é a do Envigado ao contrário: cabe num placar diferente de um jogo entre os dois (na fonte dos jogos: Independiente Santa Fe 1-1 Envigado (1995-08-20), Envigado 0-1 Independiente Santa Fe (1995-10-15), Envigado 1-2 Independiente Santa Fe (1996-01-21), Independiente Santa Fe 1-1 Envigado (1996-03-17), Envigado 2-0 Independiente Santa Fe, Independiente Santa Fe 3-1 Envigado); a página não diz qual, e nenhuma 2ª fonte dos jogos confirma outro placar
- corrigido — Deportivo Cali x América de Cali (None): 2ª cópia da "Fecha 16 (derbies)", rodada interzonal listada também na seção do grupo A (col96:155-162) (RC5-028)
- corrigido — Independiente Medellín x Atlético Nacional (None): 2ª cópia da "Fecha 16 (derbies)", rodada interzonal listada também na seção do grupo A (col96:155-162) (RC5-028)
- corrigido — Independiente Santa Fe x Millonarios (None): 2ª cópia da "Fecha 16 (derbies)", rodada interzonal listada também na seção do grupo A (col96:155-162) (RC5-028)
- corrigido — Deportes Tolima x Atlético Huila (None): 2ª cópia da "Fecha 16 (derbies)", rodada interzonal listada também na seção do grupo A (col96:155-162) (RC5-028)
- corrigido — Junior de Barranquilla x Unión Magdalena (None): 2ª cópia da "Fecha 16 (derbies)", rodada interzonal listada também na seção do grupo A (col96:155-162) (RC5-028)
- corrigido — Deportivo Pereira x Once Caldas (None): 2ª cópia da "Fecha 16 (derbies)", rodada interzonal listada também na seção do grupo A (col96:155-162) (RC5-028)
- corrigido — Envigado x Atlético Bucaramanga (None): 2ª cópia da "Fecha 16 (derbies)", rodada interzonal listada também na seção do grupo A (col96:155-162) (RC5-028)
- corrigido — Deportes Quindío x Cortuluá (None): 2ª cópia da "Fecha 16 (derbies)", rodada interzonal listada também na seção do grupo A (col96:155-162) (RC5-028)
- corrigido — Atlético Huila x Deportivo Cali (1996-02-21): data própria do jogo, 07/03/1996, escrita no título da rodada de 21/02 (RC5-411)
- corrigido — Millonarios x Atlético Bucaramanga (1996-02-21): data própria do jogo, 07/03/1996, escrita no título da rodada de 21/02 (RC5-411)
- corrigido — Deportivo Pereira x América de Cali (1996-03-03): jogo antecipado para 07/03/1996 ("Played ahead (7/03/96)", col96:509) (RC5-411)
- jogo repetido na página (mesmo placar e data) — América de Cali x Deportivo Cali (col96:225): fica de fora
- jogo repetido na página (mesmo placar e data) — Atlético Nacional x Independiente Medellín (col96:226): fica de fora
- jogo repetido na página (mesmo placar e data) — Millonarios x Independiente Santa Fe (col96:227): fica de fora
- jogo repetido na página (mesmo placar e data) — Atlético Huila x Deportes Tolima (col96:228): fica de fora
- jogo repetido na página (mesmo placar e data) — Unión Magdalena x Junior de Barranquilla (col96:229): fica de fora
- jogo repetido na página (mesmo placar e data) — Once Caldas x Deportivo Pereira (col96:230): fica de fora
- jogo repetido na página (mesmo placar e data) — Atlético Bucaramanga x Envigado (col96:231): fica de fora
- jogo repetido na página (mesmo placar e data) — Cortuluá x Deportes Quindío (col96:232): fica de fora

### 1996/97

- sem ocorrências

### 1998

- sem ocorrências

### 1999

- tabela publicada x jogos — col99:746: Atlético Nacional tabela [50, 23, 16, 11, 70, 53] jogos [54, 24, 19, 11, 72, 54] — sobram 4 jogo(s) do clube na página
- tabela publicada x jogos — col99:750: América de Cali tabela [44, 18, 15, 11, 70, 53] jogos [46, 18, 17, 11, 71, 54] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — col99:750: Deportivo Pasto tabela [50, 14, 16, 20, 72, 76] jogos [50, 14, 16, 20, 72, 77] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- corrigido — Independiente Medellín x Atlético Nacional (1999-12-08): final do Clausura (Medellín x Nacional), não a do ano (CO-014)
- corrigido — Atlético Nacional x Independiente Medellín (1999-12-12): final do Clausura (Medellín x Nacional), não a do ano (CO-014)
- corrigido — América de Cali x Atlético Nacional (1999-12-16): final, ida: autores do colchete da página (col99:706), estádio e público do colchete "Stadium: Pascual Guerrero, Cali - 31.395 persons" (col99:707), que o leitor juntava aos autores com o "lines-ups:" (RC5-459)
- corrigido — Atlético Nacional x América de Cali (1999-12-19): final, volta (0-0): sem autores; estádio e público do colchete "Stadium: Atanasio Girardot, Medellín - 41.568 persons" (col99:722), que o leitor punha nos autores com o árbitro e o "lines-ups:"; pênaltis 4-2 do "Nacional won 4-2 on penalties" (col99:739) (RC5-459)
- linha lida como jogo e descartada (clube não reconhecido): col99:736 «América: Oviedo x (failed), Pérez 2-0 (failed), Moreno 3-1»
- linha lida como jogo e descartada (clube não reconhecido): col99:739 «Nacional won x on penalties»

### 2000

- ogol: 12 jogos casados (edição 28964 do ogol, 12 jogos)
- placar diferente no ogol — Junior de Barranquilla x América de Cali (2000-12-13): RSSSF 0-0, ogol 1-0; fica o da RSSSF

### 2001

- América de Cali 2-2 Once Caldas (1ª rodada dos quadrangulares, 18/11): a Wikipédia em espanhol dá 0-0; fica o 2-2 da RSSSF, confirmado por uma 3ª fonte (arquivo da FutbolRed: 2-2 no Pascual Guerrero, gols de David Ferreira e Julián Vásquez) (CO-015)

### 2002 Apertura

- sem ocorrências

### 2002 Finalización

- decidido fora de campo — Junior de Barranquilla Atlético Nacional (2002-07-07): awarded 0-2, originally 1-0

### 2003 Apertura

- tabela publicada x jogos — col03:17: Junior de Barranquilla tabela [18, 8, 4, 6, 19, 17] jogos [18, 8, 3, 7, 19, 18] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col03:17: Deportivo Pereira tabela [18, 7, 4, 7, 22, 26] jogos [18, 7, 5, 6, 22, 25] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)

### 2003 Finalización

- corrigido — Junior de Barranquilla x Cortuluá (2003-11-02): nota da página (col03:950-951) grudada nos autores ("Emerson Acuña 61 After this match one galery..."): autores do colchete deles, a nota na observação, em português

### 2004 Apertura

- sem ocorrências

### 2004 Finalización

- decidido fora de campo — Millonarios Independiente Medellín (2004-08-07): awarded 0-3; originally 1-1

### 2005 Apertura

- sem ocorrências

### 2005 Finalización

- América de Cali 3-2 Once Caldas (4ª rodada do quadrangular A, 27/11): a ESPN dá 2-1; fica o 3-2 da RSSSF, com o qual a tabela do grupo na RSSSF (col05:1037) fecha (CO-015)
- ESPN: 186 jogos casados

### 2006 Apertura

- Envigado 2-0 Pereira (16/04) e Millonarios 1-1 Cúcuta (quadrangular, 31/05): a ESPN dá 1-0 nos dois; ficam os da RSSSF, com os quais as tabelas da 1ª fase e do quadrangular na RSSSF fecham (CO-015)
- ESPN: 188 jogos casados

### 2006 Finalización

- ESPN: 188 jogos casados
- tabela col06:484 fora da conferência: tabela depois da 17ª rodada, no topo da seção (o Finalización teve 18 rodadas; a tabela completa, que fecha com os jogos, é a col06:738) (CO-022)

### 2007 Apertura

- ESPN: 188 jogos casados

### 2007 Finalización

- Nacional 2-0 América (4ª rodada do quadrangular A, 05/12): a ESPN dá 1-0; fica o 2-0 da RSSSF, com o qual a tabela do grupo na RSSSF (col07:881) fecha (CO-015)
- ESPN: 186 jogos casados
- abandonado/suspenso, sem valer — Real Cartagena Junior de Barranquilla (2007-09-15): abandoned at 0-0 in 25' due to rain

### 2008 Apertura

- ESPN: 188 jogos casados
- corrigido — Independiente Medellín x Boyacá Chicó (2008-06-07): jogo suspenso e completado depois: fica a linha do jogo completo (CO-021)

### 2008 Finalización

- ESPN: 188 jogos casados

### 2009 Apertura

- ESPN: 179 jogos casados
- decidido fora de campo — Deportivo Cali Internacional de Bogotá (2009-02-22): awarded 3-0, originally 2-3
- abandonado/suspenso, sem valer — Envigado Junior de Barranquilla (2009-04-11): abandoned at 0-0 in 8'

### 2009 Finalización

- ESPN: 188 jogos casados
- decidido fora de campo — Independiente Santa Fe Independiente Medellín (2009-08-08): awarded 0-3, originally 2-1
- decidido fora de campo — Deportivo Pasto Real Cartagena (2009-10-25): awarded 0-3, originally 1-0
- abandonado/suspenso, sem valer — Atlético Huila Junior de Barranquilla (2009-10-31): abandoned at 1-1 in 68'

### 2010 Apertura

- Pereira 1-2 Cali (08/05): a ESPN dá 1-3 no placar, mas os gols que ela mesma lista são 1 a 2 (León Darío Muñoz; Diego Álvarez, Armando Carrillo); fica o 1-2 da RSSSF, com o qual a tabela da RSSSF fecha (CO-015)
- ESPN: 167 jogos casados

### 2010 Finalización

- ESPN: 188 jogos casados
- abandonado/suspenso, sem valer — Deportes Quindío Deportivo Cali (2010-08-15): abandoned at 0-0 in 60'

### 2011 Apertura

- jogos da Wikipédia em espanhol: a página da RSSSF só traz os mata-matas
- ESPN: 176 jogos casados
- decidido fora de campo — Atlético Nacional 0-3 Real Cartagena (2011-05-01): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 2011 Finalización

- jogos da Wikipédia em espanhol: a página da RSSSF só traz os mata-matas
- ESPN: 176 jogos casados

### 2012 Apertura

- jogos da Wikipédia em espanhol: a página da RSSSF só traz os mata-matas
- ESPN: 188 jogos casados

### 2012 Finalización

- jogos da Wikipédia em espanhol: a página da RSSSF só traz os mata-matas
- ESPN: 188 jogos casados
- tabela publicada x jogos — col2012:86: Junior de Barranquilla tabela [18, 8, 8, 2, 27, 14] jogos [18, 8, 8, 2, 27, 15] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col2012:86: Deportes Tolima tabela [18, 8, 5, 5, 27, 19] jogos [18, 8, 5, 5, 26, 20] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)
- tabela publicada x jogos — col2012:86: Real Cartagena tabela [18, 3, 3, 12, 13, 34] jogos [18, 3, 3, 12, 15, 33] — mesmo número de jogos; a diferença não cabe num jogo só com outro clube da tabela: mais de um placar diferente nos jogos do clube ou erro da tabela (a página não diz qual)

### 2013 Apertura

- ESPN: 188 jogos casados

### 2013 Finalización

- ESPN: 119 jogos casados
- corrigido — Once Caldas x Millonarios (2013-11-27): jogo suspenso pela chuva e completado depois (CO-021)

### 2014 Apertura

- ESPN: 176 jogos casados

### 2014 Finalización

- ESPN: 188 jogos casados

### 2015 Apertura

- ESPN: 214 jogos casados

### 2015 Finalización

- ESPN: 214 jogos casados
- decidido fora de campo — Deportivo Cali Jaguares de Córdoba (2015-07-12): awarded 0-3, originally 0-1; Cali fielded suspended player

### 2016 Apertura

- ESPN: 214 jogos casados

### 2016 Finalización

- ESPN: 214 jogos casados
- decidido fora de campo — Millonarios Atlético Bucaramanga (2016-08-10): awarded 0-3; abandoned at 0-1 in 88' due to crowd trouble

### 2017 Apertura

- ESPN: 214 jogos casados

### 2017 Finalización

- ESPN: 214 jogos casados

### 2018 Apertura

- ESPN: 185 jogos casados

### 2018 Finalización

- Medellín 2-1 Tolima (semifinal, ida, 21/11): a ESPN dá 2-2; mata-mata, sem tabela para conferir, e nenhuma 3ª fonte local (o Medellín passa com os dois placares: 2-0 na volta). Fica o 2-1 da RSSSF (CO-015)
- ESPN: 185 jogos casados
- corrigido — Independiente Medellín x Deportes Tolima (2018-11-21): semifinal de ida (21/11/2018): a RSSSF (col2018:784) dá 2-1; a ESPN e o El Comercio dão 2-2 (Pérez 8' e Carrascal 90' pên.; Angulo e Caicedo); o Medellín passa do mesmo jeito (agregado 4-2) (CO-015)

### 2019 Apertura

- ESPN: 226 jogos casados

### 2019 Finalización

- ESPN: 223 jogos casados
- decidido fora de campo — Águilas Doradas Deportes Tolima (2019-07-26): awarded 3-0; originally 0-2, Tolima fielded ineligible player

### 2020 Apertura

- ESPN: 214 jogos casados
- decidido fora de campo — Once Caldas Deportivo Pereira (2020-10-06): awarded 0-3, originally 2-2; Caldas fielded suspended player
- decidido fora de campo — Cúcuta Deportivo América de Cali (2020-11-12): awarded 0-3, Cúcuta entered liquidation
- decidido fora de campo — Atlético Nacional Cúcuta Deportivo (2020-11-15): awarded 3-0, Cúcuta entered liquidation

### 2021 Apertura

- ESPN: 185 jogos casados

### 2021 Finalización

- ESPN: 226 jogos casados

### 2022 Apertura

- ESPN: 226 jogos casados
- decidido fora de campo — Unión Magdalena Atlético Bucaramanga (2022-02-15): awarded 0-3, originally 0-1
- decidido fora de campo — Unión Magdalena Junior de Barranquilla (2022-04-23): awarded 0-3; originally 1-1
- decidido fora de campo — Jaguares de Córdoba Independiente Medellín (2022-05-07): awarded 3-0

### 2022 Finalización

- ESPN: 226 jogos casados

### 2023 Apertura

- ESPN: 226 jogos casados
- decidido fora de campo — Once Caldas Alianza FC (2023-04-18): awarded 0-3; originally 1-2; Caldas supporters had invaded the pitch

### 2023 Finalización

- ESPN: 226 jogos casados

### 2024 Apertura

- ESPN: 216 jogos casados
- decidido fora de campo — Patriotas Boyacá Deportivo Pereira (2024-03-10): awarded 0-3; abandoned at 0-2 in 64' due to pitch invasion

### 2024 Finalización

- ESPN: 216 jogos casados
- decidido fora de campo — Deportivo Cali Deportivo Pasto (2024-09-02): awarded 0-3, originally 0-2
- decidido fora de campo — Atlético Nacional Junior de Barranquilla (2024-09-26): awarded 0-3; abandoned at 2-0 in 56' due to crowd trouble

### 2025 Apertura

- jogos da Wikipédia em espanhol: a página da RSSSF só traz as tabelas
- ESPN: 225 jogos casados
- decidido fora de campo — Unión Magdalena 0-3 Once Caldas (2025-05-04): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 2025 Finalización

- jogos da Wikipédia em espanhol: a página da RSSSF só traz as tabelas
- ESPN: 226 jogos casados
- decidido fora de campo — Atlético Nacional 0-3 Atlético Bucaramanga (2025-09-13): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

