# Campeonato Irlandês — coleta de dados

Gerado por `python coleta/irl-1/importar.py`. Pacote em `data/coleta/irl-1/pacote/`.

**Edições:** 106, de 1921/22 a 2026: a liga da República da Irlanda inteira, os 106 títulos da lista da RSSSF (ierchamp.html). A League of Ireland em divisão única (1921/22 a 1984/85), a Premier Division de inverno (1985/86 a 2001/02), a temporada curta de transição 2002/03 (julho de 2002 a janeiro de 2003, edição própria) e a Premier Division de ano civil (2003 a 2026). O Derry City (da Irlanda do Norte, na liga desde 1985/86) tem o país NIR. Ficam de fora a Irish League de antes de 1921 (de toda a ilha; é a da Irlanda do Norte), as barragens com a First Division e 2027.

**Total:** 16189 jogos (5698 com data, 5895 com rodada, 4270 com hora), 48701 gols, 50 clubes; 3161 gols com autor (ESPN, nos jogos de 2009 a 2016 e em parte dos de 2021, os que ela traz com os lances; e os das fichas da Wikipédia em dois jogos extras pelo título); 0 cartões (a ESPN não traz os cartões desta liga). 85 das 106 temporadas fecham inteiras com as tabelas publicadas.

**Fontes:**
- ogol (zerozero: "liga-rep-irlanda-116"): base dos jogos desde 1996/97, com data, hora (convertida do horário de Brasília para a hora local) e rodada (as edições de antes vêm vazias); as edições pelo id, porque o ogol dá o rótulo do ano do fim ("1997" = 1996/97) e repete "2003" (2002/03 e 2003); calendários em `data/cache/ogol-irl-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1921/22 a 1995/96, sem datas; depois, conferência jogo a jogo, com a trava do isr-1) e as tabelas (ordem oficial, punições, notas); os jogos extras pelo título (1961/62, 1970/71 e o triangular de 1992/93) pelo texto e pelas fichas dos artigos;
- Wikipédia (de): a matriz de resultados ("Kreuztabelle") de 1950/51, a temporada em que a matriz do artigo em inglês é cópia da de 1949/50 (MATRIZ_DE, PE-23); foot.dk (Irstilling.asp?SeasonID=30): a tabela final de 1950/51, a 3ª conferência dela (o site não tem os jogos da Irlanda);
- RSSSF: as tabelas finais de 1921/22 a 2006 (tablesi/ierhist.html) e as páginas das temporadas que existem (ier49, ier67, ier94 a ier09, ier2010 a ier2025; a de 2026 ainda não existe): conferência das tabelas e, nas rodadas, voto na conferência do ogol e a rodada dos jogos de 1995/96; os jogos anulados do Dublin City em 2006 (n/p); a lista de campeões (ierchamp.html) e a de artilheiros (iertops.html);
- football-data (/new/IRL.csv, 2012 a 2026): voto nos placares e a hora (a de Londres, convertida para a hora local); os jogos anulados do Monaghan United em 2012 (n/p); ESPN (irl.1, consulta de um dia, de 2009 a 2025; nada em 2008 e 2026): autores dos gols (só de 2009 a 2016 e em parte de 2021), hora, estádio e público.

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números, e só com o mesmo número de jogos) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira. Matriz que não fecha com as duas tabelas (que concordam entre si): a classificação fica com os números publicados (observação na linha). Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo; até 1983/84 a liga não tinha rebaixamento (os clubes eram eleitos), e ninguém fica como rebaixado. Pontos: 2 por vitória, menos 1981/82 (pontos por mando: vitória em casa 3, fora 4; empate em casa 1, fora 2; o ponto a mais de fora em `ajuste_pontos`), 1982/83 (3 por vitória) e desde 1993/94 (3 por vitória). Hora (ordem única das fontes, decisão do Guilherme de 25/12/2026): duas fontes que concordam valem contra uma; sem isso, a da ESPN, depois a do football-data, depois a do ogol.

**Formatos:** pontos corridos em turno e returno até 1986/87 (8 a 16 clubes); três turnos de 1987/88 a 1991/92 e de 1994/95 a 2002/03; 1992/93 e 1993/94, 22 jogos de todos contra todos e depois os 6 primeiros e os 6 últimos em dois grupos, com os pontos levados (32 jogos, uma tabela só); quatro turnos em 2003, 2004 e desde 2009 (2020: só 18 rodadas, pela pandemia); três turnos de 2005 a 2008 e de 2012 a 2017. Jogo extra pelo título em 1961/62 e 1970/71; triangular em 1992/93 (Cork City campeão); 1940/41 sem o jogo extra (o Waterford recusou, o título foi dado ao Cork United).

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 99 tabelas, confronto direto em 1, número de vitórias em 0, média de gols em 6).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1921/22 | 8 | 56 | 204 | 0 | 2 / 0 | St James's Gate | — |
| 1922/23 | 12 | 132 | 532 | 0 | 2 / 0 | Shamrock Rovers | — |
| 1923/24 | 10 | 90 | 335 | 0 | 2 / 0 | Bohemian | — |
| 1924/25 | 10 | 90 | 350 | 0 | 2 / 0 | Shamrock Rovers | — |
| 1925/26 | 10 | 90 | 445 | 0 | 2 / 0 | Shelbourne | Cork +2 pontos; Bohemian -2 pontos |
| 1926/27 | 10 | 90 | 376 | 0 | 2 / 0 | Shamrock Rovers | — |
| 1927/28 | 10 | 90 | 384 | 0 | 1 / 1 | Bohemian | — |
| 1928/29 | 10 | 90 | 381 | 0 | 2 / 0 | Shelbourne | — |
| 1929/30 | 10 | 90 | 372 | 0 | 2 / 0 | Bohemian | — |
| 1930/31 | 12 | 132 | 544 | 0 | 2 / 0 | Shelbourne | — |
| 1931/32 | 12 | 132 | 545 | 0 | 2 / 0 | Shamrock Rovers | — |
| 1932/33 | 10 | 90 | 344 | 0 | 2 / 0 | Dundalk | — |
| 1933/34 | 10 | 90 | 291 | 0 | 2 / 0 | Bohemian | — |
| 1934/35 | 10 | 90 | 380 | 0 | 2 / 0 | Dolphin (Dublin) | — |
| 1935/36 | 12 | 132 | 603 | 0 | 0 / 2 | Bohemian | — |
| 1936/37 | 12 | 132 | 571 | 0 | 2 / 0 | Sligo Rovers | — |
| 1937/38 | 12 | 132 | 603 | 0 | 2 / 0 | Shamrock Rovers | — |
| 1938/39 | 12 | 132 | 525 | 0 | 2 / 0 | Shamrock Rovers | — |
| 1939/40 | 12 | 132 | 540 | 0 | 2 / 0 | St James's Gate | — |
| 1940/41 | 11 | 110 | 461 | 0 | 2 / 0 | Cork United | — |
| 1941/42 | 10 | 90 | 370 | 0 | 1 / 1 | Cork United | St James's Gate +2 pontos; Limerick -2 pontos |
| 1942/43 | 10 | 90 | 339 | 0 | 0 / 2 | Cork United | — |
| 1943/44 | 8 | 56 | 222 | 0 | 2 / 0 | Shelbourne | — |
| 1944/45 | 8 | 56 | 229 | 0 | 2 / 0 | Cork United | — |
| 1945/46 | 8 | 56 | 258 | 0 | 2 / 0 | Cork United | — |
| 1946/47 | 8 | 56 | 228 | 0 | 2 / 0 | Shelbourne | — |
| 1947/48 | 8 | 56 | 194 | 0 | 2 / 0 | Drumcondra | — |
| 1948/49 | 10 | 90 | 332 | 0 | 2 / 0 | Drumcondra | — |
| 1949/50 | 10 | 90 | 316 | 0 | 2 / 0 | Cork Athletic | — |
| 1950/51 | 10 | 90 | 337 | 0 | 2 / 0 | Cork Athletic | — |
| 1951/52 | 12 | 132 | 521 | 0 | 2 / 0 | St Patrick's Athletic (Dublin) | — |
| 1952/53 | 12 | 132 | 484 | 0 | 2 / 0 | Shelbourne | — |
| 1953/54 | 12 | 132 | 462 | 0 | 2 / 0 | Shamrock Rovers | — |
| 1954/55 | 12 | 132 | 550 | 0 | 2 / 0 | St Patrick's Athletic (Dublin) | — |
| 1955/56 | 12 | 132 | 519 | 0 | 0 / 2 | St Patrick's Athletic (Dublin) | — |
| 1956/57 | 12 | 132 | 484 | 0 | 2 / 0 | Shamrock Rovers | Shelbourne -2 pontos |
| 1957/58 | 12 | 132 | 492 | 0 | 2 / 0 | Drumcondra | — |
| 1958/59 | 12 | 132 | 475 | 0 | 1 / 1 | Shamrock Rovers | — |
| 1959/60 | 12 | 132 | 529 | 0 | 2 / 0 | Limerick | — |
| 1960/61 | 12 | 132 | 477 | 0 | 2 / 0 | Drumcondra | — |
| 1961/62 | 12 | 133 | 532 | 0 | 1 / 1 | Shelbourne | Cork Hibernians +1 pontos; Limerick -1 pontos |
| 1962/63 | 10 | 90 | 306 | 0 | 2 / 0 | Dundalk | — |
| 1963/64 | 12 | 132 | 471 | 0 | 0 / 2 | Shamrock Rovers | — |
| 1964/65 | 12 | 132 | 396 | 0 | 0 / 2 | Drumcondra | — |
| 1965/66 | 12 | 132 | 433 | 0 | 1 / 1 | Waterford | — |
| 1966/67 | 12 | 132 | 459 | 0 | 2 / 0 | Dundalk | — |
| 1967/68 | 12 | 132 | 410 | 0 | 2 / 0 | Waterford | — |
| 1968/69 | 12 | 132 | 469 | 0 | 2 / 0 | Waterford | — |
| 1969/70 | 14 | 182 | 552 | 0 | 0 / 2 | Waterford | — |
| 1970/71 | 14 | 183 | 539 | 4 | 2 / 0 | Cork Hibernians | — |
| 1971/72 | 14 | 182 | 590 | 0 | 1 / 1 | Waterford | Shelbourne +2 pontos; Athlone Town -2 pontos |
| 1972/73 | 14 | 182 | 551 | 0 | 1 / 1 | Waterford | Limerick -2 pontos; Sligo Rovers +2 pontos |
| 1973/74 | 14 | 182 | 534 | 0 | 2 / 0 | Cork Celtic | — |
| 1974/75 | 14 | 182 | 531 | 0 | 2 / 0 | Bohemian | — |
| 1975/76 | 14 | 182 | 573 | 0 | 2 / 0 | Dundalk | — |
| 1976/77 | 14 | 182 | 545 | 0 | 2 / 0 | Sligo Rovers | — |
| 1977/78 | 16 | 240 | 651 | 0 | 2 / 0 | Bohemian | — |
| 1978/79 | 16 | 240 | 700 | 0 | 1 / 1 | Dundalk | Drogheda United +2 pontos; Limerick +1 pontos; Finn Harps -2 pontos; Thurles Town +2 pontos; Cork Celtic -3 pontos |
| 1979/80 | 16 | 240 | 669 | 0 | 2 / 0 | Limerick | — |
| 1980/81 | 16 | 240 | 665 | 0 | 2 / 0 | Athlone Town | — |
| 1981/82 | 16 | 240 | 727 | 0 | 0 / 2 | Dundalk | — |
| 1982/83 | 14 | 182 | 528 | 0 | 2 / 0 | Athlone Town | — |
| 1983/84 | 14 | 182 | 493 | 0 | 1 / 1 | Shamrock Rovers | — |
| 1984/85 | 16 | 240 | 693 | 0 | 2 / 0 | Shamrock Rovers | — |
| 1985/86 | 12 | 132 | 337 | 0 | 1 / 1 | Shamrock Rovers | — |
| 1986/87 | 12 | 132 | 356 | 0 | 2 / 0 | Shamrock Rovers | — |
| 1987/88 | 12 | 198 | 525 | 0 | 2 / 0 | Dundalk | — |
| 1988/89 | 12 | 198 | 466 | 0 | 2 / 0 | Derry City | — |
| 1989/90 | 12 | 198 | 467 | 0 | 2 / 0 | St Patrick's Athletic (Dublin) | — |
| 1990/91 | 12 | 198 | 464 | 0 | 2 / 0 | Dundalk | — |
| 1991/92 | 12 | 198 | 454 | 0 | 2 / 0 | Shelbourne | Drogheda United -1 pontos |
| 1992/93 | 12 | 201 | 413 | 5 | 0 / 2 | Cork City | — |
| 1993/94 | 12 | 192 | 472 | 0 | 2 / 0 | Shamrock Rovers | — |
| 1994/95 | 12 | 198 | 495 | 0 | 0 / 2 | Dundalk | — |
| 1995/96 | 12 | 198 | 501 | 0 | 2 / 0 | St Patrick's Athletic (Dublin) | Cork City -3 pontos |
| 1996/97 | 12 | 198 | 485 | 0 | 2 / 0 | Derry City | — |
| 1997/98 | 12 | 198 | 486 | 0 | 2 / 0 | St Patrick's Athletic (Dublin) | — |
| 1998/99 | 12 | 198 | 434 | 0 | 2 / 0 | St Patrick's Athletic (Dublin) | — |
| 1999/00 | 12 | 198 | 450 | 0 | 2 / 0 | Shelbourne | — |
| 2000/01 | 12 | 198 | 502 | 0 | 2 / 0 | Bohemian | — |
| 2001/02 | 12 | 198 | 529 | 0 | 2 / 0 | Shelbourne | St Patrick's Athletic (Dublin) -15 pontos |
| 2002/03 | 10 | 135 | 333 | 0 | 2 / 0 | Bohemian | — |
| 2003 | 10 | 180 | 434 | 0 | 2 / 0 | Shelbourne | — |
| 2004 | 10 | 180 | 422 | 0 | 2 / 0 | Shelbourne | — |
| 2005 | 12 | 198 | 469 | 0 | 2 / 0 | Cork City | Shamrock Rovers -8 pontos |
| 2006 | 12 | 182 | 365 | 0 | 2 / 0 | Shelbourne | Bohemian -3 pontos |
| 2007 | 12 | 198 | 427 | 0 | 1 / 1 | Drogheda United | Longford Town -6 pontos |
| 2008 | 12 | 198 | 440 | 0 | 2 / 0 | Bohemian | Cork City -10 pontos; Drogheda United -10 pontos |
| 2009 | 10 | 180 | 418 | 277 | 2 / 0 | Bohemian | — |
| 2010 | 10 | 180 | 479 | 363 | 2 / 0 | Shamrock Rovers | — |
| 2011 | 10 | 180 | 503 | 453 | 2 / 0 | Shamrock Rovers | — |
| 2012 | 12 | 179 | 436 | 198 | 2 / 0 | Sligo Rovers | — |
| 2013 | 12 | 198 | 523 | 523 | 2 / 0 | St Patrick's Athletic (Dublin) | — |
| 2014 | 12 | 198 | 528 | 491 | 1 / 1 | Dundalk | — |
| 2015 | 12 | 198 | 548 | 467 | 2 / 0 | Dundalk | — |
| 2016 | 12 | 198 | 511 | 223 | 2 / 0 | Dundalk | — |
| 2017 | 12 | 198 | 549 | 0 | 2 / 0 | Cork City | — |
| 2018 | 10 | 180 | 501 | 0 | 2 / 0 | Dundalk | — |
| 2019 | 10 | 180 | 431 | 0 | 2 / 0 | Dundalk | — |
| 2020 | 10 | 90 | 198 | 0 | 2 / 0 | Shamrock Rovers | — |
| 2021 | 10 | 180 | 458 | 157 | 2 / 0 | Shamrock Rovers | — |
| 2022 | 10 | 180 | 451 | 0 | 2 / 0 | Shamrock Rovers | — |
| 2023 | 10 | 180 | 469 | 0 | 2 / 0 | Shamrock Rovers | — |
| 2024 | 10 | 180 | 408 | 0 | 2 / 0 | Shelbourne | — |
| 2025 | 10 | 180 | 437 | 0 | 2 / 0 | Shamrock Rovers | — |
| 2026 | 10 | 180 | 506 | 0 | 1 / 0 | Shamrock Rovers | — |

## Conferência e ocorrências, temporada a temporada

### 1921/22

- Dublin United x St James's Gate: fica 0-2; a matriz da Wikipédia dá 2-0 (invertido), que não fecha com as tabelas
- Frankfort não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")
- YMCA não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1922/23

- Olympia (Dublin) x Athlone Town: sem placar na matriz; empate sem gols dado pela liga (nota da matriz)
- 1 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 1 com o vencedor pelas tabelas
- Dublin United não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")
- Olympia (Dublin) não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")
- Rathmines Athletic não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1923/24

- Shelbourne United não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")
- Midland Athletic não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1924/25

- 2 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 2 com o vencedor pelas tabelas
- Brooklyn não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1925/26

- Pioneers não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1926/27

- sem ocorrências

### 1927/28

- tabela da RSSSF x jogos — Shamrock Rovers tabela [18, 9, 7, 2, 42, 18, 25] jogos [18, 9, 7, 2, 41, 18, 25] (a tabela da Wikipédia fecha com os jogos)
- Athlone Town não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1928/29

- sem ocorrências

### 1929/30

- sem ocorrências

### 1930/31

- sem ocorrências

### 1931/32

- Waterford não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")
- Brideville não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")
- Jacobs não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1932/33

- sem ocorrências

### 1933/34

- Shelbourne não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")
- Cork Bohemians não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1934/35

- sem ocorrências

### 1935/36

- tabela da Wikipédia x jogos — Sligo Rovers tabela [22, 9, 3, 10, 48, 47, 21] jogos [22, 9, 3, 10, 48, 45, 21]
- tabela da Wikipédia x jogos — Bray Unknowns tabela [22, 1, 0, 21, 23, 99, 2] jogos [22, 1, 0, 21, 21, 99, 2]
- tabela da RSSSF x jogos — Sligo Rovers tabela [22, 9, 3, 10, 48, 47, 21] jogos [22, 9, 3, 10, 48, 45, 21]
- tabela da RSSSF x jogos — Bray Unknowns tabela [22, 1, 0, 21, 23, 99, 2] jogos [22, 1, 0, 21, 21, 99, 2]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- Reds United não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1936/37

- Dolphin (Dublin) não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")
- artilheiro: Bob Slater (Shelbourne), 20 gols (incl. 1 for Waterford) (RSSSF)

### 1937/38

- Cork não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1938/39

- Cork City (1938) não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1939/40

- Sligo Rovers não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1940/41

- Cork United e Waterford empataram em 30 pontos; o jogo extra pelo título (Mardyke, 11/05/1941) não houve: o Waterford recusou as condições, e o título foi dado ao Cork United (Wikipédia: "Waterford refused to compete due to a failure to agree terms for the playoff and Cork United were subsequently awarded the title")
- Waterford não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1941/42

- tabela da RSSSF x jogos — Limerick tabela [18, 7, 3, 3, 32, 33, 15] jogos [18, 7, 3, 8, 32, 33, 15] (a tabela da Wikipédia fecha com os jogos)

### 1942/43

- tabela da Wikipédia x jogos — St James's Gate tabela [18, 7, 4, 7, 31, 30, 18] jogos [18, 6, 6, 6, 31, 30, 18]
- tabela da RSSSF x jogos — St James's Gate tabela [18, 7, 4, 7, 31, 30, 18] jogos [18, 6, 6, 6, 31, 30, 18]
- os jogos da matriz não fecham com as tabelas publicadas em 1 clubes: a classificação final fica com os números publicados (observação na linha)
- Brideville não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")
- Bray Unknowns não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1943/44

- St James's Gate não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1944/45

- Cork United x Shelbourne: fica 5-2, pela Kreuztabelle da Wikipédia em alemão (League of Ireland 1944/45), com a qual os clubes fecham com as tabelas da Wikipédia e da RSSSF; a matriz da Wikipédia (en) dá 5-4
- Brideville não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1945/46

- Drumcondra x Shelbourne: fica 4-3, pela Kreuztabelle da Wikipédia em alemão (League of Ireland 1945/46), com a qual os clubes fecham com as tabelas da Wikipédia e da RSSSF; a matriz da Wikipédia (en) dá 4-1

### 1946/47

- sem ocorrências

### 1947/48

- Cork United não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1948/49

- Transport x Shelbourne: fica 2-2, pela Kreuztabelle da Wikipédia em alemão (League of Ireland 1948/49), com a qual os clubes fecham com as tabelas da Wikipédia e da RSSSF; a matriz da Wikipédia (en) dá 3-1

### 1949/50

- Dundalk x Bohemian: fica 0-1, pela Kreuztabelle da Wikipédia em alemão (League of Ireland 1949/50), com a qual os clubes fecham com as tabelas da Wikipédia e da RSSSF; a matriz da Wikipédia (en) dá 2-1
- Shamrock Rovers x Waterford: fica 1-0, pela Kreuztabelle da Wikipédia em alemão (League of Ireland 1949/50), com a qual os clubes fecham com as tabelas da Wikipédia e da RSSSF; a matriz da Wikipédia (en) dá 4-1
- Bohemian x Drumcondra: fica 0-3, pela Kreuztabelle da Wikipédia em alemão (League of Ireland 1949/50), com a qual os clubes fecham com as tabelas da Wikipédia e da RSSSF; a matriz da Wikipédia (en) dá 0-0

### 1950/51

- os jogos vêm da matriz da Wikipédia em alemão (90 jogos; PE-23): a matriz de resultados do artigo da Wikipédia de 1950/51 é a de 1949/50 (os 90 placares iguais, e os jogos somam a tabela de 1949/50), e a RSSSF não tem a página da temporada; os 90 jogos somam, nos 10 clubes, os jogos, vitórias, empates, derrotas e gols das tabelas finais da Wikipédia em inglês, da RSSSF (ierhist.html) e do foot.dk (Irstilling.asp?SeasonID=30), que concordam; só 4 dos placares são iguais aos de 1949/50; nas temporadas vizinhas, a Kreuztabelle do artigo em alemão é igual à matriz do artigo em inglês (1951/52 e 1952/53: os 90 placares; 1949/50: 87 de 90, e os 3 outros corrigem a matriz em inglês, CORRIGE_MATRIZ; o mesmo em 1944/45, 1945/46 e 1948/49, com 1 jogo)

### 1951/52

- sem ocorrências

### 1952/53

- sem ocorrências

### 1953/54

- sem ocorrências

### 1954/55

- sem ocorrências

### 1955/56

- tabela da Wikipédia x jogos — Shelbourne tabela [22, 8, 4, 10, 45, 42, 20] jogos [22, 8, 4, 10, 45, 41, 20]
- tabela da Wikipédia x jogos — Drumcondra tabela [22, 8, 2, 12, 41, 51, 18] jogos [22, 8, 2, 12, 40, 51, 18]
- tabela da RSSSF x jogos — Shelbourne tabela [22, 8, 4, 10, 45, 42, 20] jogos [22, 8, 4, 10, 45, 41, 20]
- tabela da RSSSF x jogos — Drumcondra tabela [22, 8, 2, 12, 41, 51, 18] jogos [22, 8, 2, 12, 40, 51, 18]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1956/57

- Cork Athletic não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1957/58

- sem ocorrências

### 1958/59

- tabela da Wikipédia x jogos — Dundalk tabela [22, 6, 3, 13, 33, 52, 15] jogos [22, 6, 3, 13, 34, 53, 15] (a tabela da RSSSF fecha com os jogos)

### 1959/60

- sem ocorrências

### 1960/61

- sem ocorrências

### 1961/62

- a tabela da RSSSF conta o Cork Hibernians x Limerick anulado como vitória e derrota (9-7-6 e 10-4-8); a da Wikipédia, como empate com o ponto passado (8-8-6 e 10-5-7, ajuste de +1 e -1): os pontos são os mesmos
- 1 jogo(s) extra(s) pelo título, fora da tabela da liga: Shelbourne 1-0 Cork Celtic (1962-05-02)
- tabela da RSSSF x jogos — Cork Hibernians tabela [22, 9, 7, 6, 37, 36, 25] jogos [22, 8, 8, 6, 37, 36, 25] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Limerick tabela [22, 10, 4, 8, 41, 34, 24] jogos [22, 10, 5, 7, 41, 34, 24] (a tabela da Wikipédia fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Shelbourne', 'Cork Celtic'])
- Transport não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")
- Sligo Rovers não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1962/63

- sem ocorrências

### 1963/64

- tabela da Wikipédia x jogos — Shamrock Rovers tabela [22, 14, 7, 1, 68, 27, 35] jogos [22, 13, 8, 1, 66, 27, 34]
- tabela da Wikipédia x jogos — Dundalk tabela [22, 12, 6, 4, 49, 27, 30] jogos [22, 13, 5, 4, 49, 25, 31]
- tabela da Wikipédia x jogos — Limerick tabela [22, 12, 6, 4, 46, 32, 30] jogos [22, 12, 6, 4, 44, 30, 30]
- tabela da RSSSF x jogos — Shamrock Rovers tabela [22, 14, 7, 1, 68, 27, 35] jogos [22, 13, 8, 1, 66, 27, 34]
- tabela da RSSSF x jogos — Dundalk tabela [22, 12, 6, 4, 49, 27, 30] jogos [22, 13, 5, 4, 49, 25, 31]
- tabela da RSSSF x jogos — Limerick tabela [22, 12, 6, 4, 46, 32, 30] jogos [22, 12, 6, 4, 44, 30, 30]
- os jogos da matriz não fecham com as tabelas publicadas em 3 clubes: a classificação final fica com os números publicados (observação na linha)

### 1964/65

- tabela da Wikipédia x jogos — Limerick tabela [22, 4, 4, 14, 29, 48, 12] jogos [22, 3, 6, 13, 29, 48, 12] (a tabela da RSSSF fecha com os jogos)
- tabela da RSSSF x jogos — Sligo Rovers tabela [22, 10, 5, 7, 28, 31, 25] jogos [22, 10, 5, 7, 30, 31, 25] (a tabela da Wikipédia fecha com os jogos)

### 1965/66

- tabela da RSSSF x jogos — Sligo Rovers tabela [22, 8, 7, 7, 30, 31, 23] jogos [22, 8, 7, 7, 26, 26, 23] (a tabela da Wikipédia fecha com os jogos)

### 1966/67

- sem ocorrências

### 1967/68

- sem ocorrências

### 1968/69

- sem ocorrências

### 1969/70

- tabela da Wikipédia x jogos — Cork Celtic tabela [26, 8, 6, 12, 34, 38, 22] jogos [26, 8, 5, 13, 32, 38, 21]
- tabela da Wikipédia x jogos — Athlone Town tabela [26, 9, 4, 13, 40, 49, 22] jogos [26, 10, 3, 13, 40, 47, 23]
- tabela da RSSSF x jogos — Cork Celtic tabela [26, 8, 6, 12, 34, 38, 22] jogos [26, 8, 5, 13, 32, 38, 21]
- tabela da RSSSF x jogos — Athlone Town tabela [26, 9, 4, 13, 40, 49, 22] jogos [26, 10, 3, 13, 40, 47, 23]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Cork Celtic', 'Athlone Town'])

### 1970/71

- 1 jogo(s) extra(s) pelo título, fora da tabela da liga: Cork Hibernians 3-1 Shamrock Rovers (1971-04-25)

### 1971/72

- tabela da RSSSF x jogos — Shelbourne tabela [26, 7, 8, 11, 30, 37, 22] jogos [26, 6, 8, 12, 30, 37, 22] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Athlone Town tabela [26, 7, 7, 12, 40, 56, 21] jogos [26, 8, 7, 11, 40, 56, 21] (a tabela da Wikipédia fecha com os jogos)
- Drumcondra não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1972/73

- tabela da RSSSF x jogos — Shamrock Rovers tabela [26, 12, 6, 6, 45, 32, 30] jogos [26, 12, 6, 8, 45, 32, 30] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Limerick tabela [26, 7, 6, 13, 32, 35, 20] jogos [26, 8, 6, 12, 32, 35, 20] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Sligo Rovers tabela [26, 9, 2, 15, 25, 51, 20] jogos [26, 8, 2, 16, 25, 51, 20] (a tabela da Wikipédia fecha com os jogos)

### 1973/74

- sem ocorrências

### 1974/75

- sem ocorrências

### 1975/76

- Cork Hibernians não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1976/77

- sem ocorrências

### 1977/78

- sem ocorrências

### 1978/79

- tabela da RSSSF x jogos — Cork Celtic tabela [30, 3, 5, 24, 16, 67, 8] jogos [30, 3, 5, 22, 16, 67, 8] (a tabela da Wikipédia fecha com os jogos)
- Cork Celtic não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")
- artilheiro: John Delamere (Shelbourne), 17 gols (incl. 2 for Sligo Rovers) (RSSSF)

### 1979/80

- sem ocorrências

### 1980/81

- sem ocorrências

### 1981/82

- tabela da Wikipédia x jogos — Drogheda United tabela [30, 8, 10, 12, 45, 50, 41] jogos [30, 8, 10, 12, 45, 51, 41]
- tabela da Wikipédia x jogos — Home Farm tabela [30, 8, 7, 15, 34, 48, 40] jogos [30, 8, 7, 15, 35, 48, 40]
- tabela da Wikipédia x jogos — Finn Harps tabela [30, 7, 4, 19, 42, 61, 31] jogos [30, 7, 4, 19, 42, 62, 31]
- tabela da Wikipédia x jogos — Thurles Town tabela [30, 3, 5, 22, 29, 96, 18] jogos [30, 3, 5, 22, 30, 96, 18]
- tabela da RSSSF x jogos — Waterford tabela [30, 12, 4, 14, 41, 46, 47] jogos [30, 12, 4, 14, 39, 46, 47] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Drogheda United tabela [30, 8, 10, 12, 45, 50, 41] jogos [30, 8, 10, 12, 45, 51, 41]
- tabela da RSSSF x jogos — Home Farm tabela [30, 8, 7, 15, 34, 48, 40] jogos [30, 8, 7, 15, 35, 48, 40]
- tabela da RSSSF x jogos — Finn Harps tabela [30, 7, 4, 19, 42, 61, 31] jogos [30, 7, 4, 19, 42, 62, 31]
- tabela da RSSSF x jogos — Thurles Town tabela [30, 3, 5, 22, 29, 96, 18] jogos [30, 3, 5, 22, 30, 96, 18]
- os jogos da matriz não fecham com as tabelas publicadas em 4 clubes: a classificação final fica com os números publicados (observação na linha)
- Albert Rovers não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")
- Thurles Town não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento até 1984/85 (não havia 2ª divisão; a First Division começou em 1985/86): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (Wikipédia, artigos das temporadas: "not re-elected", "resigned", "elected to the League")

### 1982/83

- sem ocorrências

### 1983/84

- tabela da RSSSF x jogos — Waterford tabela [26, 10, 5, 11, 34, 34, 25] jogos [26, 10, 6, 10, 34, 34, 26] (a tabela da Wikipédia fecha com os jogos)

### 1984/85

- sem ocorrências

### 1985/86

- tabela da Wikipédia x jogos — Dundalk tabela [22, 12, 6, 4, 35, 16, 30] jogos [22, 12, 6, 4, 34, 16, 30] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — University College Dublin tabela [22, 2, 4, 16, 19, 51, 8] jogos [22, 2, 4, 16, 19, 50, 8] (a tabela da RSSSF fecha com os jogos)

### 1986/87

- sem ocorrências

### 1987/88

- sem ocorrências

### 1988/89

- sem ocorrências

### 1989/90

- Shelbourne x Bohemian: fica 2-0; a matriz da Wikipédia dá 0-2 (invertido), que não fecha com as tabelas

### 1990/91

- sem ocorrências

### 1991/92

- sem ocorrências

### 1992/93

- a matriz do grupo dos 6 primeiros (rodadas 23 a 32) vem com os rótulos trocados (Bohemians e Cork City; Derry City, Shelbourne e Dundalk em rodízio): corrigidos, os cinco fecham com as tabelas da RSSSF (1ª e 2ª fase) e da Wikipédia (PERMUTA_MATRIZ)
- a ordem oficial põe os 6 do grupo de cima à frente dos 6 de baixo, pelos pontos dentro de cada grupo (Limerick, 6º com 27 pontos, à frente do St Patrick's Athletic, 7º com 30): nenhum critério de uma tabela só a reproduz
- 9 jogo(s) extra(s) pelo título, fora da tabela da liga: Cork City 1-0 Bohemian (1993-04-17); Shelbourne 1-0 Cork City (1993-04-25); Bohemian 2-1 Shelbourne (1993-04-29); Cork City 1-1 Shelbourne (1993-05-02); Bohemian 0-0 Cork City (1993-05-05); Shelbourne 0-0 Bohemian (1993-05-08); Cork City 1-0 Bohemian (1993-05-19); Shelbourne 2-3 Cork City (1993-05-22); Bohemian 2-1 Shelbourne (1993-05-27)
- tabela da Wikipédia x jogos — Shamrock Rovers tabela [32, 8, 12, 12, 39, 35, 28] jogos [32, 9, 11, 12, 39, 34, 29]
- tabela da Wikipédia x jogos — Bray Wanderers tabela [32, 5, 13, 14, 19, 40, 23] jogos [32, 5, 12, 15, 18, 40, 22]
- tabela da RSSSF x jogos — Shamrock Rovers tabela [32, 8, 12, 12, 39, 35, 28] jogos [32, 9, 11, 12, 39, 34, 29]
- tabela da RSSSF x jogos — Bray Wanderers tabela [32, 5, 13, 14, 19, 40, 23] jogos [32, 5, 12, 15, 18, 40, 22]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['Limerick', "St Patrick's Athletic (Dublin)"])
- Cork City em 1º: campeão pelo triangular do título (a tabela da liga o dá em 3º, empatado em 40 pontos)
- Bohemian em 2º: 2º no triangular do título (a tabela da liga o dá em 1º, empatado em 40 pontos)
- Shelbourne em 3º: 3º no triangular do título (a tabela da liga o dá em 2º, empatado em 40 pontos)

### 1993/94

- a ordem oficial põe os 6 do grupo de cima à frente dos 6 de baixo, pelos pontos dentro de cada grupo (Bohemians, 6º com 41 pontos, à frente do Monaghan United, 7º com 47): nenhum critério de uma tabela só a reproduz
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 5 posições (ex.: ['Derry City', 'Shelbourne'])

### 1994/95

- tabela da Wikipédia x jogos — Athlone Town tabela [33, 6, 14, 13, 31, 44, 32] jogos [33, 7, 13, 13, 31, 43, 34]
- tabela da Wikipédia x jogos — Cobh Ramblers tabela [33, 5, 11, 17, 29, 51, 26] jogos [33, 5, 10, 18, 28, 51, 25]
- tabela da RSSSF x jogos — Athlone Town tabela [33, 6, 14, 13, 31, 44, 32] jogos [33, 7, 13, 13, 31, 43, 34]
- tabela da RSSSF x jogos — Cobh Ramblers tabela [33, 5, 11, 17, 29, 51, 26] jogos [33, 5, 10, 18, 28, 51, 25]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1995/96

- placar diferente na RSSSF — Shelbourne x Sligo Rovers (rodada 10): matriz 1-0, RSSSF 0-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Sligo Rovers x Shelbourne (rodada 22): matriz 0-0, RSSSF 0-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Shelbourne x Shamrock Rovers (rodada 29): matriz 1-2, RSSSF 0-1 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 197 de 198 jogos da matriz com a rodada (0 com a data); 1 jogos da RSSSF sem par na matriz (ex.: Ahtlone 2-0 Shamrock, rodada 20)

### 1996/97

- 198 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Bohemian x Cork City (1996-08-30, 19:00 no ogol); Shamrock Rovers x Shelbourne (1996-08-30, 19:00 no ogol); Dundalk x St Patrick's Athletic (Dublin) (1996-08-30, 19:00 no ogol); Finn Harps x Derry City (1996-08-31, 19:00 no ogol); Sligo Rovers x University College Dublin (1996-08-31, 19:00 no ogol); e mais 193
- Shamrock Rovers x Bohemian (1997-04-24): fica Bohemian 1-3 Shamrock Rovers (mando da matriz da Wikipédia); o ogol dá Shamrock Rovers 3-1 Bohemian
- Bray Wanderers x Derry City (1997-04-27): fica Derry City 5-2 Bray Wanderers (mando da matriz da Wikipédia); o ogol dá Bray Wanderers 2-5 Derry City
- Derry City x Shelbourne (1997-01-25): fica Shelbourne 2-2 Derry City (mando da matriz da Wikipédia); o ogol dá Derry City 2-2 Shelbourne
- Shelbourne x Derry City (1997-04-12): fica Derry City 1-1 Shelbourne (mando da matriz da Wikipédia); o ogol dá Shelbourne 1-1 Derry City
- St Patrick's Athletic (Dublin) x Home Farm (1997-04-27): fica Home Farm 1-3 St Patrick's Athletic (Dublin) (mando da matriz da Wikipédia); o ogol dá St Patrick's Athletic (Dublin) 3-1 Home Farm
- Shamrock Rovers x Shelbourne (1996-08-30): fica Shelbourne 2-0 Shamrock Rovers (mando da matriz da Wikipédia); o ogol dá Shamrock Rovers 0-2 Shelbourne
- Dundalk x Bohemian (1997-01-03): fica 0-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-1, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Finn Harps x Bohemian: ogol 1-2, 2-2; Wikipédia 1-2, 3-3
- RSSSF — Shamrock Rovers x Shelbourne: ogol 6-4, RSSSF 0-2
- RSSSF — Derry City x Shelbourne: ogol 1-1, RSSSF 2-2
- 35 jogos de rodadas de vários dias na RSSSF ("[Nov 21-23]", sem o dia de cada jogo; D-228 e D-245): fica o dia do ogol, com "data entre ... (a página dá só o intervalo; dia do ogol)"; 7 com o dia do ogol fora do intervalo ficam sem data, com a nota

### 1997/98

- Shamrock Rovers x Derry City: placar corrigido para 3-1 (o ogol dá Shamrock Rovers 3-0 Derry City na 29ª rodada; a RSSSF (ier98.html, rodada 29) dá 3-1, e as tabelas da Wikipédia e da RSSSF contam o gol do Derry)
- 195 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: St Patrick's Athletic (Dublin) x Derry City (1997-08-29, 19:00 no ogol); Finn Harps x Drogheda United (1997-08-30, 19:00 no ogol); Sligo Rovers x Bohemian (1997-08-30, 19:00 no ogol); Dundalk x University College Dublin (1997-09-04, 19:00 no ogol); Bohemian x Finn Harps (1997-09-05, 19:00 no ogol); e mais 190
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Shamrock Rovers x Derry City: ogol 1-0, 3-1; Wikipédia 1-0, 3-0
- placar diferente na matriz da Wikipédia — Dundalk x University College Dublin: ogol 1-1, 1-2; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — University College Dublin x Dundalk: ogol 1-3; Wikipédia 1-1, 1-3
- 117 jogos de rodadas de vários dias na RSSSF ("[Nov 21-23]", sem o dia de cada jogo; D-228 e D-245): fica o dia do ogol, com "data entre ... (a página dá só o intervalo; dia do ogol)"; 2 com o dia do ogol fora do intervalo ficam sem data, com a nota

### 1998/99

- 197 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Dundalk x Sligo Rovers (1998-08-27, 19:00 no ogol); Bohemian x Finn Harps (1998-08-28, 19:00 no ogol); Shelbourne x Shamrock Rovers (1998-08-28, 19:00 no ogol); Waterford x University College Dublin (1998-08-28, 19:00 no ogol); Bray Wanderers x Cork City (1998-08-30, 19:00 no ogol); e mais 192
- 35 jogos de rodadas de vários dias na RSSSF ("[Nov 21-23]", sem o dia de cada jogo; D-228 e D-245): fica o dia do ogol, com "data entre ... (a página dá só o intervalo; dia do ogol)"; 2 com o dia do ogol fora do intervalo ficam sem data, com a nota

### 1999/00

- 198 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Drogheda United x Shamrock Rovers (1999-08-13, 19:00 no ogol); St Patrick's Athletic (Dublin) x Derry City (1999-08-13, 19:00 no ogol); Shelbourne x Galway United (1999-08-13, 19:00 no ogol); Waterford x Bohemian (1999-08-13, 19:00 no ogol); Sligo Rovers x University College Dublin (1999-08-15, 19:00 no ogol); e mais 193
- placar diferente na matriz da Wikipédia — St Patrick's Athletic (Dublin) x Drogheda United: ogol 1-0; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Derry City x Waterford: ogol 1-1, 3-0; Wikipédia 1-1, 3-1
- placar diferente na matriz da Wikipédia — Galway United x Cork City: ogol 0-2, 1-4; Wikipédia 0-2, 0-4
- placar diferente na matriz da Wikipédia — Galway United x Shamrock Rovers: ogol 0-3; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Galway United x Derry City: ogol 0-2, 2-1; Wikipédia 0-2, 3-2
- placar diferente na matriz da Wikipédia — Waterford x Galway United: ogol 0-0, 1-2; Wikipédia 0-0, 2-1

### 2000/01

- 198 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Galway United x Finn Harps (2000-08-11, 19:00 no ogol); Derry City x Longford Town (2000-08-12, 19:00 no ogol); University College Dublin x Kilkenny City (2000-08-12, 19:00 no ogol); Cork City x St Patrick's Athletic (Dublin) (2000-08-13, 19:00 no ogol); Shelbourne x Bray Wanderers (2000-08-13, 19:00 no ogol); e mais 193
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Bray Wanderers x Shamrock Rovers: ogol 2-2; Wikipédia 1-1, 2-2
- placar diferente na matriz da Wikipédia — Shamrock Rovers x Bray Wanderers: ogol 1-1, 1-2; Wikipédia 1-2

### 2001/02

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Shelbourne x University College Dublin: ogol 0-0, 0-1; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — St Patrick's Athletic (Dublin) x Monaghan United: ogol 1-1; Wikipédia 1-1, 2-1
- placar diferente na matriz da Wikipédia — University College Dublin x Shelbourne: ogol 2-3; Wikipédia 0-0, 2-3
- placar diferente na matriz da Wikipédia — Monaghan United x St Patrick's Athletic (Dublin): ogol 0-4, 1-2; Wikipédia 0-4

### 2002/03

- 3 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: St Patrick's Athletic (Dublin) x Cork City (2002-09-16, 19:00 no ogol); Derry City x Cork City (2002-10-13, 19:00 no ogol); Drogheda United x Bohemian (2002-11-17, 21:00 no ogol)
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Shelbourne x Bray Wanderers: ogol 3-1; Wikipédia 2-1, 3-1
- placar diferente na matriz da Wikipédia — Bray Wanderers x Shelbourne: ogol 1-2, 1-5; Wikipédia 1-5

### 2003

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Derry City x Bohemian: ogol 0-3, 1-0; Wikipédia 3-0, 1-0

### 2004

- Shelbourne x Longford Town (2004-04-16): fica 1-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-0, que fecha pior com as tabelas
- Longford Town x Cork City (2004-10-19): fica 1-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-2, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Cork City x Dublin City: ogol 1-1, 3-1; Wikipédia 3-1, 1-0

### 2005

- 66 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Longford Town x Cork City (2005-03-31, 20:00 no ogol); Bohemian x Derry City (2005-04-01, 20:00 no ogol); Bray Wanderers x University College Dublin (2005-04-01, 20:00 no ogol); Drogheda United x St Patrick's Athletic (Dublin) (2005-04-01, 20:00 no ogol); Shelbourne x Waterford (2005-04-01, 20:00 no ogol); e mais 61
- placar diferente na matriz da Wikipédia — Cork City x Waterford: ogol 1-1; Wikipédia 1-0

### 2006

- Derry City x Drogheda United: placar corrigido para 0-0 (o ogol dá Derry City 1-2 Drogheda em 20/10/2006 (como "R7"), repetindo o jogo de 10/10; a RSSSF (ier06.html) dá Derry 0-0 Drogheda na 29ª rodada (20/10), como a matriz da Wikipédia, e as duas tabelas fecham com o 0-0)
- 10 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: St Patrick's Athletic (Dublin) x Drogheda United (2006-04-07, 20:00 no ogol); Bohemian x St Patrick's Athletic (Dublin) (2006-04-14, 20:00 no ogol); Waterford x St Patrick's Athletic (Dublin) (2006-06-02, 20:00 no ogol); Drogheda United x St Patrick's Athletic (Dublin) (2006-07-07, 20:00 no ogol); St Patrick's Athletic (Dublin) x Longford Town (2006-08-18, 20:00 no ogol); e mais 5
- 17 jogos anulados do Dublin City pelas rodadas da RSSSF (ier06.html, com a rodada e a data): entram sem placar (n/p), com o placar de campo na observação, fora das tabelas (decisão do Guilherme, 24/12/2026); a soma de campo deles (17 4 3 10 11-24) é igual à linha da RSSSF na desistência ("record at withdrawal")
- 17 jogos do Dublin City anulados (n/p, sem placar; o de campo na observação): desistiu da liga em 18/07/2006, sem terminar a temporada, e todos os jogos dele foram anulados (Wikipédia: "Dublin City withdrew from league on 18 July"; RSSSF, ier06.html: "withdrew; all matches annulled"); o ogol e a matriz da Wikipédia não têm os jogos
- placar diferente na matriz da Wikipédia — Cork City x Derry City: ogol 1-1; Wikipédia 1-0
- Shelbourne não está na temporada seguinte, mas não caiu: o campeão foi rebaixado pela liga para a First Division de 2007 por causa das dívidas, e o Waterford United, que tinha perdido a barragem, ficou com a vaga (Wikipédia: "Shelbourne were subsequently demoted to the First Division ... because of their financial difficulties"; "Waterford United lost promotion/relegation play-off but subsequently replaced Shelbourne")
- rebaixados (—) diferentes da marca da Wikipédia (Shelbourne)

### 2007

- tabela da RSSSF x jogos — Longford Town tabela [33, 9, 9, 16, 34, 49, 29] jogos [33, 9, 8, 16, 34, 49, 29] (a tabela da Wikipédia fecha com os jogos)

### 2008

- sem ocorrências

### 2009

- Cork City não está na temporada seguinte, mas não caiu: expulso da Premier Division depois que a holding do clube foi liquidada pela Justiça (Wikipédia: "Cork City were expelled from Premier Division after its holding company was wound up by the High Court"); o clube recomeçou na First Division de 2010
- Derry City não está na temporada seguinte, mas não caiu: expulso da Premier Division por pagar os jogadores com contratos paralelos, decisão tomada depois do fim da temporada (Wikipédia: "Derry City were expelled from Premier Division after accusations of making extra payments to players using unofficial secondary contracts"); o clube recomeçou na First Division de 2010; o Bray Wanderers, que tinha perdido a barragem, ficou
- rebaixados (—) diferentes da marca da Wikipédia (Cork City, Derry City)
- 8 jogos com outra hora que a da base, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, ESPN, football-data e ogol): Galway United x Sligo Rovers (2009-03-27): 19:35 pela ESPN, 19:45 no ogol; Sligo Rovers x Bray Wanderers (2009-04-07): 19:45 pela ESPN, 20:00 no ogol; Dundalk x Bohemian (2009-07-10): 19:45 pela ESPN, 20:00 no ogol; Sligo Rovers x Dundalk (2009-08-08): 19:45 pela ESPN, 20:00 no ogol; Sligo Rovers x Bohemian (2009-09-01): 19:45 pela ESPN, 20:00 no ogol; e mais 3

### 2010

- placar diferente na ESPN — Galway United x Drogheda United (2010-08-20): 2-1, ESPN 1-1
- Sporting Fingal não está na temporada seguinte, mas não caiu: desistiu da liga por problemas financeiros pouco antes da temporada de 2011 e se dissolveu (Wikipédia, tabela de 2010: "Sporting Fingal withdrew from League of Ireland due to financial difficulties shortly before the 2011 League of Ireland Premier Division")
- rebaixados (—) diferentes da marca da Wikipédia (Sporting Fingal)
- 4 jogos com outra hora que a da base, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, ESPN, football-data e ogol): Shamrock Rovers x Bray Wanderers (2010-04-23): 19:45 pela ESPN, 20:00 no ogol; St Patrick's Athletic (Dublin) x Sligo Rovers (2010-04-23): 19:45 pela ESPN, 19:35 no ogol; Shamrock Rovers x Sligo Rovers (2010-04-26): 20:00 pela ESPN, 19:45 no ogol; St Patrick's Athletic (Dublin) x Galway United (2010-07-02): 19:45 pela ESPN, 20:00 no ogol

### 2011

- placar diferente na ESPN — Bray Wanderers x Bohemian (2011-03-04): 1-3, ESPN 1-0
- placar diferente na ESPN — Dundalk x St Patrick's Athletic (Dublin) (2011-06-13): 1-2, ESPN 1-0
- placar diferente na ESPN — Shamrock Rovers x Derry City (2011-06-13): 1-1, ESPN 1-0
- placar diferente na ESPN — Bohemian x Sligo Rovers (2011-10-21): 0-3, ESPN 0-1
- 16 jogos com outra hora que a da base, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, ESPN, football-data e ogol): Bohemian x Shamrock Rovers (2011-04-15): 19:35 pela ESPN, 19:45 no ogol; Sligo Rovers x Bohemian (2011-04-22): 19:35 pela ESPN, 19:45 no ogol; Dundalk x Shamrock Rovers (2011-05-02): 14:00 pela ESPN, 13:00 no ogol; Sligo Rovers x Derry City (2011-05-02): 15:00 pela ESPN, 14:00 no ogol; Bray Wanderers x St Patrick's Athletic (Dublin) (2011-05-06): 19:45 pela ESPN, 18:45 no ogol; e mais 11

### 2012

- Sligo Rovers 1-3 Monaghan United, na matriz da RSSSF (ier2012.html), fica de fora: é o placar do jogo da FAI Cup de 25/05/2012 (2ª fase, na mesma página da RSSSF: "Sligo Rovers 1-3 Monaghan United"); o jogo dos dois na liga, pelo football-data, foi em Monaghan (0-1, 23/03/2012, também na matriz da RSSSF)
- 14 jogos anulados do Monaghan United pelo football-data (data e hora), 12 com o mesmo placar na matriz da RSSSF (ier2012.html): entram sem placar (n/p), com o placar de campo na observação, fora das tabelas (decisão do Guilherme, 24/12/2026); 14 com a rodada (a do ogol em que o adversário folga)
- 14 jogos do Monaghan United anulados (n/p, sem placar; o de campo na observação): desistiu da liga no meio da temporada (junho de 2012), e todos os jogos dele foram anulados (Wikipédia: "Monaghan United announced their withdrawal from the league"; RSSSF, ier2012.html: "withdrew; all matches annulled"); o ogol não tem os jogos
- placar diferente na matriz da Wikipédia — University College Dublin x Cork City: ogol 1-0, 3-1; Wikipédia 1-0, 3-2
- 11 jogos com outra hora que a da base, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, ESPN, football-data e ogol): Drogheda United x Shamrock Rovers (2012-03-02): 19:05 pelo football-data, 19:45 no ogol; Bohemian x Shelbourne (2012-03-09): 19:45 pelo football-data, 18:45 no ogol; Bray Wanderers x Derry City (2012-03-09): 19:45 pelo football-data, 18:45 no ogol; Cork City x Drogheda United (2012-03-09): 19:45 pelo football-data, 18:45 no ogol; Dundalk x St Patrick's Athletic (Dublin) (2012-03-09): 19:45 pelo football-data, 18:45 no ogol; e mais 6

### 2013

- placar diferente na matriz da Wikipédia — Drogheda United x University College Dublin: ogol 1-1, 3-2; Wikipédia 3-2, 1-0
- placar diferente na ESPN — Dundalk x Shelbourne (2013-05-10): 1-0, ESPN 0-0
- placar diferente na ESPN — University College Dublin x Limerick (2013-05-17): 1-1, ESPN 0-1
- placar diferente na ESPN — Dundalk x University College Dublin (2013-05-24): 2-3, ESPN 1-3
- placar diferente na ESPN — Bray Wanderers x Derry City (2013-06-14): 2-3, ESPN 1-3
- placar diferente na ESPN — Cork City x Sligo Rovers (2013-07-05): 3-1, ESPN 2-0
- placar diferente na ESPN — Drogheda United x Limerick (2013-08-09): 3-0, ESPN 2-0
- placar diferente na ESPN — Sligo Rovers x Bray Wanderers (2013-08-10): 2-0, ESPN 1-0
- placar diferente na ESPN — Derry City x Drogheda United (2013-08-16): 0-2, ESPN 0-1
- placar diferente na ESPN — Dundalk x Drogheda United (2013-09-08): 1-0, ESPN 0-0
- placar diferente na ESPN — Shamrock Rovers x Bray Wanderers (2013-09-30): 3-0, ESPN 1-0
- 6 jogos com outra hora que a da base, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, ESPN, football-data e ogol): Dundalk x Cork City (2013-04-26): 19:35 pela ESPN, 19:45 no ogol; Shamrock Rovers x Bohemian (2013-05-17): 19:05 pela ESPN, 19:00 no ogol; St Patrick's Athletic (Dublin) x Cork City (2013-07-26): 19:45 pela ESPN, 20:00 no ogol; St Patrick's Athletic (Dublin) x Dundalk (2013-09-20): 19:30 pela ESPN, 19:45 no ogol; Bray Wanderers x St Patrick's Athletic (Dublin) (2013-09-26): 20:00 pela ESPN, 19:45 no ogol; e mais 1

### 2014

- placar diferente na matriz da Wikipédia — Athlone Town x Cork City: ogol 0-3, 2-2; Wikipédia 0-3, 0-2
- placar diferente na matriz da Wikipédia — Bohemian x Cork City: ogol 2-0; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Sligo Rovers x Dundalk: ogol 0-1, 1-1; Wikipédia 0-1
- tabela da Wikipédia x jogos — Bohemian tabela [33, 9, 13, 11, 40, 41, 40] jogos [33, 9, 13, 11, 42, 43, 40] (a tabela da RSSSF fecha com os jogos)
- 12 jogos com outra hora que a da base, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, ESPN, football-data e ogol): Athlone Town x Dundalk (2014-04-21): 17:00 pela ESPN, 19:45 no ogol; Bohemian x Sligo Rovers (2014-04-21): 15:00 pela ESPN, 19:45 no ogol; Derry City x Limerick (2014-04-21): 15:00 pela ESPN, 19:45 no ogol; Drogheda United x St Patrick's Athletic (Dublin) (2014-04-21): 18:00 pela ESPN, 19:45 no ogol; Shamrock Rovers x Bray Wanderers (2014-04-21): 19:00 pela ESPN, 19:45 no ogol; e mais 7

### 2015

- placar diferente na ESPN — Sligo Rovers x Bohemian (2015-10-17): 0-2, ESPN 0-1
- 39 jogos com outra hora que a da base, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, ESPN, football-data e ogol): Bohemian x Longford Town (2015-04-10): 19:45 pela ESPN, 18:45 no ogol; Derry City x Shamrock Rovers (2015-04-10): 19:45 pela ESPN, 18:45 no ogol; Dundalk x Drogheda United (2015-04-10): 19:45 pela ESPN, 18:45 no ogol; Galway United x Sligo Rovers (2015-04-10): 19:45 pela ESPN, 18:45 no ogol; St Patrick's Athletic (Dublin) x Cork City (2015-04-10): 19:45 pela ESPN, 18:45 no ogol; e mais 34

### 2016

- sem ocorrências

### 2017

- placar diferente na matriz da Wikipédia — Bohemian x Bray Wanderers: ogol 0-0, 3-2; Wikipédia 3-2, 0-1
- 2 jogos com outra hora que a da base, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, ESPN, football-data e ogol): Derry City x Bray Wanderers (2017-09-22): 19:45 pela ESPN, 14:30 no ogol; Limerick x Galway United (2017-10-20): 19:45 pela ESPN, 20:10 no ogol

### 2018

- 1 jogo com outra hora que a da base, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, ESPN, football-data e ogol): Cork City x Dundalk (2018-04-27): 19:15 pela ESPN, 19:45 no ogol

### 2019

- University College Dublin x Bohemian (2019-07-15): fica 3-0 pela matriz da Wikipédia; o ogol dá 1-0, que fecha pior com as tabelas
- football-data — University College Dublin x Bohemian (2019-07-15): ogol 0-2, 3-0, football-data 1-0
- placar diferente na ESPN — University College Dublin x Bohemian (2019-07-15): 3-0, ESPN 1-0
- 8 jogos com outra hora que a da base, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, ESPN, football-data e ogol): Finn Harps x Sligo Rovers (2019-03-01): 20:00 pela ESPN, 20:05 no ogol; Finn Harps x Shamrock Rovers (2019-03-22): 20:00 pela ESPN, 20:05 no ogol; Cork City x Shamrock Rovers (2019-04-05): 19:45 pela ESPN, 19:50 no ogol; Finn Harps x Bohemian (2019-04-12): 20:00 pela ESPN, 20:05 no ogol; Finn Harps x Shamrock Rovers (2019-05-20): 20:00 pela ESPN, 20:05 no ogol; e mais 3

### 2020

- 2 jogos com outra hora que a da base, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, ESPN, football-data e ogol): St Patrick's Athletic (Dublin) x Shamrock Rovers (2020-08-16): 17:00 pela ESPN, 19:45 no ogol; Bohemian x St Patrick's Athletic (Dublin) (2020-08-22): 14:00 pela ESPN, 18:45 no ogol

### 2021

- Sligo Rovers x Waterford (2021-05-15): DA no ogol; fica 3-0 pela matriz da Wikipédia
- placar diferente na matriz da Wikipédia — Drogheda United x Waterford: ogol 1-0, 1-2; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Finn Harps x Bohemian: ogol 1-0, 1-2; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Longford Town x Derry City: ogol 0-2, 2-0; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Shamrock Rovers x St Patrick's Athletic (Dublin): ogol 1-1, 3-1; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Sligo Rovers x Dundalk: ogol 1-1, 2-1; Wikipédia 2-1

### 2022

- Sligo Rovers x Dundalk (2022-08-29): DA no ogol; fica 0-3 pela matriz da Wikipédia
- football-data — Sligo Rovers x Dundalk (2022-08-29): ogol 0-0, 0-3, football-data 2-0
- placar diferente na ESPN — Bohemian x St Patrick's Athletic (Dublin) (2022-02-28): 1-0, ESPN 0-0
- placar diferente na ESPN — Shamrock Rovers x Sligo Rovers (2022-03-18): 2-2, ESPN 1-1
- placar diferente na ESPN — Shelbourne x Bohemian (2022-04-18): 1-4, ESPN 0-0
- placar diferente na ESPN — University College Dublin x St Patrick's Athletic (Dublin) (2022-04-18): 1-2, ESPN 0-0
- placar diferente na ESPN — Bohemian x Shamrock Rovers (2022-04-22): 1-3, ESPN 0-0
- placar diferente na ESPN — St Patrick's Athletic (Dublin) x Finn Harps (2022-04-22): 2-0, ESPN 0-0
- placar diferente na ESPN — Drogheda United x St Patrick's Athletic (Dublin) (2022-05-06): 0-4, ESPN 0-0
- placar diferente na ESPN — Shamrock Rovers x Finn Harps (2022-05-06): 3-1, ESPN 0-0
- placar diferente na ESPN — Shamrock Rovers x Sligo Rovers (2022-05-09): 3-1, ESPN 0-0
- placar diferente na ESPN — Drogheda United x Shamrock Rovers (2022-05-23): 1-0, ESPN 0-0
- placar diferente na ESPN — St Patrick's Athletic (Dublin) x Bohemian (2022-05-23): 3-0, ESPN 0-0
- placar diferente na ESPN — Bohemian x Drogheda United (2022-05-27): 1-1, ESPN 0-0
- placar diferente na ESPN — Dundalk x St Patrick's Athletic (Dublin) (2022-05-27): 1-0, ESPN 0-0
- placar diferente na ESPN — University College Dublin x Sligo Rovers (2022-05-27): 1-1, ESPN 0-0
- placar diferente na ESPN — Shamrock Rovers x Shelbourne (2022-05-27): 2-0, ESPN 0-0
- placar diferente na ESPN — Finn Harps x University College Dublin (2022-10-28): 1-3, ESPN 0-0
- placar diferente na ESPN — University College Dublin x Shamrock Rovers (2022-11-06): 0-2, ESPN 0-0

### 2023

- placar diferente na ESPN — Derry City x Drogheda United (2023-08-13): 3-0, ESPN 0-0

### 2024

- 1 jogo com outra hora que a da base, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, ESPN, football-data e ogol): Derry City x Waterford (2024-06-03): 18:00 pela ESPN, 17:00 no ogol

### 2025

- placar diferente na matriz da Wikipédia — Bohemian x Derry City: ogol 1-0, 3-4; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Sligo Rovers x Bohemian: ogol 0-0, 0-1; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Sligo Rovers x Derry City: ogol 0-1, 2-0; Wikipédia 0-1

### 2026

- a RSSSF não tem a tabela desta temporada (a página ier2026.html ainda não existe): só a tabela da Wikipédia confere os jogos

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_irl.py` (identidade 1, Guilherme, 22/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 22/12/2026: o Fordsons com o Cork F.C.; o Cork United de 1979 a 1982 com o Albert Rovers; o Evergreen United com o Cork Celtic; o Waterford United com o Waterford; o Home Farm Drumcondra e o Home Farm Everton com o Home Farm; o Limerick City e o Limerick United com o Limerick (artigo Limerick F.C. (1937–2020)); o Galway Rovers com o Galway United; o Wexford Youths com o Wexford. Separados: o Cork United de 1940 a 1948 e o Cork Athletic (a RSSSF soma os títulos dos dois), o Cork City de 1938 a 1940 ("Cork City (1938)") e o de 1984, o Bray Unknowns e o Bray Wanderers, o Shelbourne e o Shelbourne United, o Drumcondra e o Home Farm.
- Nas fontes sem link (ogol, RSSSF, football-data), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); "Cork United", "Cork City" e "Bray" pela temporada (`POR_TEMPORADA`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Datas de 1921/22 a 1995/96:** o ogol não tem os jogos, e a matriz da Wikipédia não traz datas; as páginas da RSSSF dessas temporadas só têm tabelas (a de 1995/96 dá as rodadas, sem o dia).
- **Placar de uma fonte só de 1921/22 a 1995/96:** a matriz da Wikipédia, conferida só pelos totais das tabelas da Wikipédia e da RSSSF.
- **1950/51 de uma fonte só, sem datas:** a matriz do artigo em inglês é a de 1949/50, a RSSSF não tem a página da temporada e o foot.dk (a fonte que o artigo cita) só tem a tabela final e o artilheiro; os jogos vêm da matriz do artigo em alemão (Kreuztabelle), que fecha exatamente com as três tabelas finais (PE-23).
- **Placar dos jogos anulados do Dublin City (2006) e do Monaghan United (2012):** o ogol e a matriz da Wikipédia não têm os jogos. Eles entram sem placar (n/p), com o placar de campo na observação, fora das tabelas (decisão do Guilherme, 24/12/2026): os do Dublin City pelas rodadas da RSSSF (ier06.html, com a rodada e a data); os do Monaghan pelo football-data (data e hora), conferidos com a matriz da RSSSF (ier2012.html, que não tem datas). Os dois clubes ficam no fim da classificação, sem números.
- **Autores dos gols antes de 2009, de 2017 a 2020 e de 2022 a 2026, e os cartões:** a ESPN não traz os lances nesses anos (nem os cartões em nenhum); a RSSSF traz os autores nas páginas de 1999/2000 a 2009 (fonte possível para depois).
