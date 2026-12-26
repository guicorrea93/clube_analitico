# Campeonato Norte-Irlandês — coleta de dados

Gerado por `python coleta/nir-1/importar.py`. Pacote em `data/coleta/nir-1/pacote/`.

**Edições:** 125, de 1890/91 a 2025/26: os 125 títulos oficiais da lista da RSSSF (tablesn/nilchamp.html), 1890/91 a 1914/15, 1919/20 a 1939/40 e 1947/48 a 2025/26. Até 1920/21, a Irish League da ilha inteira, com os clubes de Dublin (Bohemian, Shelbourne, Tritonville, com o país IRL); depois, a liga da Irlanda do Norte. Ficam de fora as 11 temporadas não oficiais das guerras (Belfast & District League de 1915/16 a 1918/19 e Northern Regional League de 1940/41 a 1946/47), as barragens com a 2ª divisão, os play-offs da vaga europeia e 2026/27. 1905/06 tem o título dividido (Cliftonville e Distillery, coluna `co_campeao`, D-07).

**Total:** 18005 jogos (6414 com data, 6544 com rodada, 4066 com hora), 61650 gols, 47 clubes; 6105 gols com autor (5361 da ESPN, nos jogos de 2008/09 a 2015/16 e de 2020/21 que ela traz com os lances; 726 da página da RSSSF de 2004/05; 18 das fichas dos desempates na Wikipédia); 37 cartões (ESPN). 106 das 125 temporadas fecham inteiras com as tabelas publicadas.

**Hora:** a hora local de Belfast (PE-T1), em 4066 jogos, pela ordem única das fontes (PE-57, decisão do Guilherme de 25/12/2026): duas que concordam valem contra uma; sem isso, a da ESPN (UTC, no dia do jogo e com o mesmo placar), depois a do ogol, que vem no horário de Brasília, passada para o fuso da liga (`coleta/comum-europa/fuso.py`); 62 jogos ficam com a hora da ESPN no lugar da do ogol. Pela PE-55, 0 jogo sem hora fica com a do ogol, numa temporada em que ele bate com a ESPN em 95% ou mais dos jogos conferidos. 11 jogos do ogol sem hora (o ogol mostra a meia-noite do dia seguinte na Europa Central, de 19:00 a 22:00 em Brasília) ficam sem hora. Nenhum jogo muda de dia com a conversão.

**Fontes:**
- ogol (zerozero: "liga-norte-irlandesa/264"): base dos jogos desde 2003/04, com data, hora e rodada (as edições de antes vêm vazias); as edições pelo id (a página da competição não tem o seletor); calendários em `data/cache/ogol-nir-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1890/91 a 2002/03, sem datas; depois, conferência jogo a jogo, com a trava do isr-1), as tabelas (ordem oficial, punições, notas) e as fichas dos desempates pelo título (data, estádio e autores);
- RSSSF: as tabelas finais de 1890/91 a 1997/98 (tablesn/nilhist.html) e as páginas das temporadas desde 1977/78 (nil78 a nil2026): conferência das tabelas; as rodadas (desde 1995/96) e as datas (desde 1996/97) dos jogos de antes do ogol, o voto na conferência do ogol, a rodada e a data dos jogos do split que o ogol não dá e os autores dos gols de 2004/05; a lista de campeões (nilchamp.html) e a de artilheiros (niltops.html, desde 1947/48);
- ESPN (nir.1, consulta de um dia, desde 2008/09): autores dos gols (de 2008/09 a 2015/16 e em 2020/21), cartões, estádio e público, e a data dos jogos do split que o ogol dá sem data (2008/09 a 2010/11). O football-data não tem a liga.

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números, e só com o mesmo número de jogos) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira; nos jogos do split, quando a RSSSF ou a ESPN concorda com a matriz. Matriz que não fecha com as duas tabelas (que concordam entre si): a classificação fica com os números publicados (observação na linha). Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo; até 1993/94 a liga não tinha rebaixamento (os clubes eram eleitos), e ninguém fica como rebaixado; em 2007/08, a passagem para 12 clubes por candidatura e licença: só os dois últimos (Armagh City e Limavady United, sem a licença) ficam como rebaixados. Pontos: 2 por vitória até 1985/86 e 3 desde 1986/87.

**Formatos:** pontos corridos em divisão única até 1994/95 (4 a 16 clubes, em turno e returno); a Premier Division de 1995/96 a 2002/03 (8 clubes em 4 turnos em 1995/96 e 1996/97, 10 em 4 turnos de 1997/98 a 2001/02); 16 clubes em turno e returno de 2003/04 a 2007/08; desde 2008/09 (e em 2002/03), 12 clubes em 33 rodadas e o split: a Section A (os 6 primeiros, pelo título) e a Section B (contra o rebaixamento), em turno único, com os pontos acumulados (fases "Fase regular", "Grupo do título" e "Grupo de rebaixamento"; a tabela publicada é a final, de 38 jogos). 2019/20 parou na 31ª rodada (Linfield campeão pela média de pontos). Desempate pelo título em 1895/96, 1898/99, 1904/05, 1905/06 (dois empates: título dividido), 1910/11, 1937/38, 1949/50, 1960/61 e 1961/62 (fase "Desempate").

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 104 tabelas, confronto direto em 11, número de vitórias em 7, média de gols em 3).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1890/91 | 8 | 56 | 355 | 0 | 0 / 2 | Linfield | — |
| 1891/92 | 10 | 65 | 435 | 0 | 0 / 1 | Linfield | Lisburn Distillery -2 pontos |
| 1892/93 | 6 | 26 | 116 | 0 | 0 / 2 | Linfield | — |
| 1893/94 | 6 | 30 | 145 | 0 | 1 / 1 | Glentoran | — |
| 1894/95 | 4 | 12 | 50 | 0 | 2 / 0 | Linfield | — |
| 1895/96 | 4 | 13 | 57 | 3 | 2 / 0 | Lisburn Distillery | — |
| 1896/97 | 6 | 30 | 125 | 0 | 2 / 0 | Glentoran | — |
| 1897/98 | 6 | 30 | 117 | 0 | 2 / 0 | Linfield | — |
| 1898/99 | 6 | 31 | 108 | 2 | 2 / 0 | Lisburn Distillery | — |
| 1899/00 | 6 | 29 | 95 | 0 | 2 / 0 | Belfast Celtic | — |
| 1900/01 | 6 | 30 | 109 | 0 | 2 / 0 | Lisburn Distillery | — |
| 1901/02 | 8 | 56 | 223 | 0 | 2 / 0 | Linfield | — |
| 1902/03 | 8 | 56 | 216 | 0 | 2 / 0 | Lisburn Distillery | Cliftonville -2 pontos |
| 1903/04 | 8 | 56 | 200 | 0 | 2 / 0 | Linfield | — |
| 1904/05 | 8 | 57 | 140 | 4 | 2 / 0 | Glentoran | — |
| 1905/06 | 8 | 58 | 143 | 4 | 2 / 0 | Cliftonville | — |
| 1906/07 | 8 | 56 | 168 | 0 | 2 / 0 | Linfield | — |
| 1907/08 | 8 | 56 | 173 | 0 | 2 / 0 | Linfield | — |
| 1908/09 | 8 | 54 | 175 | 0 | 2 / 0 | Linfield | — |
| 1909/10 | 8 | 56 | 160 | 0 | 2 / 0 | Cliftonville | — |
| 1910/11 | 8 | 57 | 173 | 5 | 2 / 0 | Linfield | — |
| 1911/12 | 8 | 56 | 182 | 0 | 0 / 2 | Glentoran | — |
| 1912/13 | 10 | 90 | 267 | 0 | 2 / 0 | Glentoran | — |
| 1913/14 | 8 | 56 | 159 | 0 | 2 / 0 | Linfield | — |
| 1914/15 | 8 | 56 | 165 | 0 | 2 / 0 | Belfast Celtic | — |
| 1919/20 | 8 | 56 | 145 | 0 | 2 / 0 | Belfast Celtic | — |
| 1920/21 | 5 | 20 | 55 | 0 | 0 / 2 | Glentoran | — |
| 1921/22 | 6 | 30 | 73 | 0 | 2 / 0 | Linfield | — |
| 1922/23 | 6 | 30 | 86 | 0 | 2 / 0 | Linfield | — |
| 1923/24 | 10 | 90 | 294 | 0 | 1 / 1 | Queen's Island | Queen's Island -2 pontos |
| 1924/25 | 12 | 132 | 441 | 0 | 2 / 0 | Glentoran | — |
| 1925/26 | 12 | 132 | 498 | 0 | 2 / 0 | Belfast Celtic | — |
| 1926/27 | 12 | 132 | 551 | 0 | 2 / 0 | Belfast Celtic | — |
| 1927/28 | 14 | 182 | 820 | 0 | 2 / 0 | Belfast Celtic | — |
| 1928/29 | 14 | 182 | 884 | 0 | 2 / 0 | Belfast Celtic | — |
| 1929/30 | 14 | 182 | 873 | 0 | 2 / 0 | Linfield | — |
| 1930/31 | 14 | 182 | 882 | 0 | 2 / 0 | Glentoran | — |
| 1931/32 | 14 | 182 | 796 | 0 | 2 / 0 | Linfield | — |
| 1932/33 | 14 | 182 | 856 | 0 | 0 / 2 | Belfast Celtic | — |
| 1933/34 | 14 | 182 | 718 | 0 | 2 / 0 | Linfield | — |
| 1934/35 | 14 | 182 | 780 | 0 | 2 / 0 | Linfield | — |
| 1935/36 | 14 | 182 | 748 | 0 | 2 / 0 | Belfast Celtic | — |
| 1936/37 | 14 | 182 | 780 | 0 | 2 / 0 | Belfast Celtic | — |
| 1937/38 | 14 | 184 | 805 | 0 | 2 / 0 | Belfast Celtic | — |
| 1938/39 | 14 | 182 | 837 | 0 | 2 / 0 | Belfast Celtic | — |
| 1939/40 | 14 | 182 | 869 | 0 | 2 / 0 | Belfast Celtic | — |
| 1947/48 | 12 | 132 | 521 | 0 | 2 / 0 | Belfast Celtic | — |
| 1948/49 | 12 | 132 | 536 | 0 | 2 / 0 | Linfield | — |
| 1949/50 | 12 | 133 | 522 | 0 | 2 / 0 | Linfield | — |
| 1950/51 | 12 | 132 | 533 | 0 | 2 / 0 | Glentoran | — |
| 1951/52 | 12 | 132 | 478 | 0 | 2 / 0 | Glenavon | — |
| 1952/53 | 12 | 132 | 461 | 0 | 2 / 0 | Glentoran | — |
| 1953/54 | 12 | 132 | 554 | 0 | 2 / 0 | Linfield | — |
| 1954/55 | 12 | 132 | 522 | 0 | 2 / 0 | Linfield | — |
| 1955/56 | 12 | 132 | 574 | 0 | 2 / 0 | Linfield | — |
| 1956/57 | 12 | 132 | 599 | 0 | 0 / 2 | Glenavon | — |
| 1957/58 | 12 | 132 | 589 | 0 | 2 / 0 | Ards | — |
| 1958/59 | 12 | 132 | 574 | 0 | 2 / 0 | Linfield | — |
| 1959/60 | 12 | 132 | 546 | 0 | 2 / 0 | Glenavon | — |
| 1960/61 | 12 | 133 | 592 | 0 | 0 / 2 | Linfield | — |
| 1961/62 | 12 | 133 | 527 | 0 | 2 / 0 | Linfield | — |
| 1962/63 | 12 | 132 | 467 | 0 | 2 / 0 | Lisburn Distillery | — |
| 1963/64 | 12 | 132 | 564 | 0 | 2 / 0 | Glentoran | — |
| 1964/65 | 12 | 132 | 527 | 0 | 2 / 0 | Derry City | — |
| 1965/66 | 12 | 132 | 553 | 0 | 2 / 0 | Linfield | — |
| 1966/67 | 12 | 132 | 593 | 0 | 2 / 0 | Glentoran | — |
| 1967/68 | 12 | 132 | 639 | 0 | 0 / 2 | Glentoran | — |
| 1968/69 | 12 | 132 | 478 | 0 | 2 / 0 | Linfield | — |
| 1969/70 | 12 | 132 | 440 | 0 | 2 / 0 | Glentoran | — |
| 1970/71 | 12 | 132 | 447 | 0 | 2 / 0 | Linfield | — |
| 1971/72 | 12 | 132 | 475 | 0 | 2 / 0 | Glentoran | — |
| 1972/73 | 12 | 132 | 446 | 0 | 2 / 0 | Crusaders | — |
| 1973/74 | 12 | 132 | 438 | 0 | 2 / 0 | Coleraine | — |
| 1974/75 | 12 | 132 | 454 | 0 | 2 / 0 | Linfield | — |
| 1975/76 | 12 | 132 | 426 | 0 | 2 / 0 | Crusaders | — |
| 1976/77 | 12 | 132 | 408 | 0 | 2 / 0 | Glentoran | — |
| 1977/78 | 12 | 132 | 446 | 0 | 0 / 2 | Linfield | — |
| 1978/79 | 12 | 132 | 410 | 0 | 2 / 0 | Linfield | — |
| 1979/80 | 12 | 132 | 399 | 0 | 2 / 0 | Linfield | — |
| 1980/81 | 12 | 132 | 407 | 0 | 0 / 2 | Glentoran | — |
| 1981/82 | 12 | 132 | 431 | 0 | 2 / 0 | Linfield | — |
| 1982/83 | 12 | 132 | 399 | 0 | 2 / 0 | Linfield | — |
| 1983/84 | 14 | 182 | 522 | 0 | 1 / 1 | Linfield | Larne -2 pontos |
| 1984/85 | 14 | 182 | 556 | 0 | 2 / 0 | Linfield | — |
| 1985/86 | 14 | 182 | 503 | 0 | 2 / 0 | Linfield | — |
| 1986/87 | 14 | 182 | 542 | 0 | 2 / 0 | Linfield | Glentoran -8 pontos; Crusaders -4 pontos |
| 1987/88 | 14 | 182 | 458 | 0 | 2 / 0 | Glentoran | — |
| 1988/89 | 14 | 182 | 520 | 0 | 2 / 0 | Linfield | — |
| 1989/90 | 14 | 182 | 510 | 0 | 2 / 0 | Portadown | — |
| 1990/91 | 16 | 240 | 748 | 0 | 2 / 0 | Portadown | — |
| 1991/92 | 16 | 240 | 724 | 0 | 2 / 0 | Glentoran | Bangor -3 pontos |
| 1992/93 | 16 | 240 | 755 | 0 | 2 / 0 | Linfield | — |
| 1993/94 | 16 | 240 | 736 | 0 | 1 / 1 | Linfield | Cliftonville -3 pontos; Omagh Town -9 pontos |
| 1994/95 | 16 | 240 | 753 | 0 | 2 / 0 | Crusaders | — |
| 1995/96 | 8 | 112 | 323 | 0 | 0 / 2 | Portadown | — |
| 1996/97 | 8 | 112 | 274 | 0 | 2 / 0 | Crusaders | — |
| 1997/98 | 10 | 180 | 468 | 0 | 0 / 2 | Cliftonville | — |
| 1998/99 | 10 | 180 | 462 | 0 | 2 / 0 | Glentoran | — |
| 1999/00 | 10 | 180 | 516 | 0 | 2 / 0 | Linfield | — |
| 2000/01 | 10 | 180 | 507 | 0 | 2 / 0 | Linfield | — |
| 2001/02 | 10 | 180 | 506 | 0 | 2 / 0 | Portadown | — |
| 2002/03 | 12 | 228 | 597 | 0 | 2 / 0 | Glentoran | — |
| 2003/04 | 16 | 240 | 669 | 0 | 2 / 0 | Linfield | — |
| 2004/05 | 16 | 240 | 735 | 726 | 2 / 0 | Glentoran | — |
| 2005/06 | 16 | 240 | 739 | 0 | 1 / 1 | Linfield | — |
| 2006/07 | 16 | 240 | 736 | 0 | 1 / 1 | Linfield | — |
| 2007/08 | 16 | 240 | 698 | 0 | 2 / 0 | Linfield | — |
| 2008/09 | 12 | 228 | 619 | 542 | 2 / 0 | Glentoran | — |
| 2009/10 | 12 | 228 | 676 | 600 | 2 / 0 | Linfield | — |
| 2010/11 | 12 | 228 | 681 | 656 | 2 / 0 | Linfield | — |
| 2011/12 | 12 | 228 | 743 | 687 | 2 / 0 | Linfield | — |
| 2012/13 | 12 | 228 | 684 | 639 | 2 / 0 | Cliftonville | — |
| 2013/14 | 12 | 228 | 712 | 702 | 2 / 0 | Cliftonville | — |
| 2014/15 | 12 | 228 | 719 | 556 | 2 / 0 | Crusaders | — |
| 2015/16 | 12 | 228 | 671 | 504 | 2 / 0 | Crusaders | — |
| 2016/17 | 12 | 228 | 688 | 0 | 2 / 0 | Linfield | Portadown -12 pontos |
| 2017/18 | 12 | 228 | 717 | 0 | 2 / 0 | Crusaders | — |
| 2018/19 | 12 | 228 | 696 | 0 | 2 / 0 | Linfield | — |
| 2019/20 | 12 | 186 | 567 | 0 | 2 / 0 | Linfield | — |
| 2020/21 | 12 | 228 | 674 | 475 | 2 / 0 | Linfield | — |
| 2021/22 | 12 | 228 | 623 | 0 | 2 / 0 | Linfield | — |
| 2022/23 | 12 | 228 | 647 | 0 | 2 / 0 | Larne | — |
| 2023/24 | 12 | 228 | 707 | 0 | 2 / 0 | Larne | — |
| 2024/25 | 12 | 228 | 580 | 0 | 2 / 0 | Linfield | — |
| 2025/26 | 12 | 228 | 667 | 0 | 2 / 0 | Larne | — |

## Conferência e ocorrências, temporada a temporada

### 1890/91

- tabela da Wikipédia x jogos — Ulster tabela [14, 9, 3, 2, 72, 39, 21] jogos [14, 9, 3, 2, 72, 37, 21]
- tabela da Wikipédia x jogos — Lisburn Distillery tabela [14, 9, 1, 4, 46, 37, 19] jogos [14, 9, 1, 4, 45, 37, 19]
- tabela da Wikipédia x jogos — Glentoran tabela [14, 6, 1, 7, 39, 38, 13] jogos [14, 6, 1, 7, 38, 38, 13]
- tabela da RSSSF x jogos — Ulster tabela [14, 9, 3, 2, 72, 39, 21] jogos [14, 9, 3, 2, 72, 37, 21]
- tabela da RSSSF x jogos — Lisburn Distillery tabela [14, 9, 1, 4, 46, 37, 19] jogos [14, 9, 1, 4, 45, 37, 19]
- tabela da RSSSF x jogos — Glentoran tabela [14, 6, 1, 7, 40, 38, 13] jogos [14, 6, 1, 7, 38, 38, 13]
- tabela da RSSSF x jogos — Milford tabela [14, 0, 0, 14, 10, 62, 0] jogos [14, 0, 0, 14, 10, 61, 0] (a tabela da Wikipédia fecha com os jogos)
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- Clarence não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- Milford não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")

### 1891/92

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)
- tabela da Wikipédia x jogos — Lancashire Fusiliers tabela [16, 11, 2, 3, 56, 29, 24] jogos [14, 9, 2, 3, 56, 29, 20]
- tabela da Wikipédia x jogos — Ulster tabela [16, 12, 0, 4, 61, 34, 24] jogos [15, 11, 0, 4, 61, 33, 22]
- tabela da Wikipédia x jogos — Glentoran tabela [16, 9, 3, 4, 81, 41, 21] jogos [16, 9, 3, 4, 80, 41, 21]
- tabela da Wikipédia x jogos — Cliftonville tabela [16, 5, 4, 7, 31, 39, 14] jogos [14, 3, 4, 7, 31, 39, 10]
- tabela da Wikipédia x jogos — Lisburn Distillery tabela [10, 7, 0, 3, 40, 17, 12] jogos [9, 7, 0, 2, 40, 17, 12]
- tabela da Wikipédia x jogos — Milltown tabela [16, 4, 0, 12, 12, 77, 8] jogos [13, 2, 0, 11, 12, 77, 4]
- tabela da Wikipédia x jogos — Ligoniel tabela [16, 3, 1, 12, 24, 72, 7] jogos [14, 2, 1, 11, 24, 72, 5]
- tabela da Wikipédia x jogos — Oldpark tabela [16, 2, 0, 14, 11, 73, 4] jogos [10, 1, 0, 9, 11, 73, 2]
- os jogos da matriz não fecham com as tabelas publicadas em 9 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 7 posições (ex.: ['Lancashire Fusiliers', 'Ulster'])
- 65 jogos para 10 clubes (esperados 74)
- Lancashire Fusiliers não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- Milltown não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- Ligoniel não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- Oldpark não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- YMCA (Belfast) não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")

### 1892/93

- tabela da Wikipédia x jogos — Linfield tabela [10, 8, 2, 0, 27, 7, 18] jogos [8, 6, 2, 0, 27, 7, 14]
- tabela da Wikipédia x jogos — Glentoran tabela [10, 4, 0, 6, 13, 17, 8] jogos [9, 3, 0, 6, 13, 17, 6]
- tabela da Wikipédia x jogos — Ulster tabela [10, 3, 0, 7, 10, 30, 6] jogos [9, 2, 0, 7, 10, 30, 4]
- tabela da Wikipédia x jogos — Derry Olympic tabela [10, 0, 1, 9, 7, 26, 1] jogos [6, 0, 1, 5, 7, 26, 1]
- tabela da RSSSF x jogos — Linfield tabela [10, 8, 2, 0, 27, 7, 18] jogos [8, 6, 2, 0, 27, 7, 14]
- tabela da RSSSF x jogos — Lisburn Distillery tabela [10, 4, 3, 3, 32, 21, 11] jogos [10, 5, 2, 3, 31, 18, 12] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Glentoran tabela [10, 5, 1, 4, 16, 16, 11] jogos [9, 3, 0, 6, 13, 17, 6]
- tabela da RSSSF x jogos — Ulster tabela [10, 2, 0, 8, 8, 30, 4] jogos [9, 2, 0, 7, 10, 30, 4]
- tabela da RSSSF x jogos — Derry Olympic tabela [10, 0, 1, 9, 7, 26, 1] jogos [6, 0, 1, 5, 7, 26, 1]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Linfield', 'Cliftonville'])
- 26 jogos para 6 clubes (esperados 30)
- Derry Olympic não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")

### 1893/94

- tabela da RSSSF x jogos — Ulster tabela [10, 4, 0, 6, 24, 33, 8] jogos [10, 4, 0, 6, 23, 33, 8] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Ligoniel tabela [10, 1, 1, 8, 10, 39, 3] jogos [10, 1, 1, 8, 10, 38, 3] (a tabela da Wikipédia fecha com os jogos)
- Ulster não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- Ligoniel não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- rebaixados (—) diferentes da marca da Wikipédia (Ligoniel, Ulster)

### 1894/95

- sem ocorrências

### 1895/96

- 1 jogo(s) de desempate pelo título, fora da tabela da liga: Lisburn Distillery 2-1 Cliftonville (1896-01-11)

### 1896/97

- sem ocorrências

### 1897/98

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Cliftonville', 'Glentoran'])

### 1898/99

- 1 jogo(s) de desempate pelo título, fora da tabela da liga: Lisburn Distillery 2-0 Linfield (1899-01-21)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Lisburn Distillery', 'Linfield'])
- North Staffordshire Regiment não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- rebaixados (—) diferentes da marca da Wikipédia (North Staffordshire Regiment)

### 1899/00

- 2 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 0 com o vencedor pelas tabelas, 2 sem decidir (n/p)
- Royal Scots (Belfast) não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- rebaixados (—) diferentes da marca da Wikipédia (Royal Scots (Belfast))

### 1900/01

- sem ocorrências

### 1901/02

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Belfast Celtic', 'Derry Celtic'])
- St Columb's Court não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- rebaixados (—) diferentes da marca da Wikipédia (St Columb's Court)

### 1902/03

- Ulster não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- rebaixados (—) diferentes da marca da Wikipédia (Ulster)

### 1903/04

- King's Own Scottish Borderers (Belfast) não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- rebaixados (—) diferentes da marca da Wikipédia (King's Own Scottish Borderers (Belfast))

### 1904/05

- 1 jogo(s) de desempate pelo título, fora da tabela da liga: Glentoran 3-1 Belfast Celtic (1905-04-01)

### 1905/06

- 2 jogo(s) de desempate pelo título, fora da tabela da liga: Cliftonville 0-0 Lisburn Distillery (1906-05-26); Cliftonville 2-2 Lisburn Distillery (1906-05-30)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Bohemian', 'Shelbourne'])
- título dividido entre Cliftonville e Lisburn Distillery (D-07): Cliftonville e Distillery terminaram empatados em 19 pontos e os dois desempates acabaram empatados; a liga declarou os dois campeões (Wikipédia: "the League determined that rather than replay again, Cliftonville and Distillery would be joint holders of the league title"; RSSSF, nilchamp.html: "title shared after two playoff matches had ended in draws")

### 1906/07

- sem ocorrências

### 1907/08

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Lisburn Distillery', 'Shelbourne'])

### 1908/09

- sem ocorrências

### 1909/10

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Bohemian', 'Glentoran'])

### 1910/11

- 1 jogo(s) de desempate pelo título, fora da tabela da liga: Linfield 3-2 Glentoran (1911-01-23)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Linfield', 'Glentoran'])
- Bohemian não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- rebaixados (—) diferentes da marca da Wikipédia (Bohemian)

### 1911/12

- tabela da Wikipédia x jogos — Shelbourne tabela [14, 2, 3, 9, 12, 33, 7] jogos [14, 3, 3, 8, 12, 30, 9]
- tabela da Wikipédia x jogos — Cliftonville tabela [14, 3, 1, 10, 14, 36, 7] jogos [14, 2, 1, 11, 14, 39, 5]
- tabela da RSSSF x jogos — Shelbourne tabela [14, 2, 3, 9, 12, 33, 7] jogos [14, 3, 3, 8, 12, 30, 9]
- tabela da RSSSF x jogos — Cliftonville tabela [14, 3, 1, 10, 14, 36, 7] jogos [14, 2, 1, 11, 14, 39, 5]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Cliftonville', 'Glenavon'])

### 1912/13

- Derry Celtic não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- Tritonville não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- rebaixados (—) diferentes da marca da Wikipédia (Derry Celtic, Tritonville)

### 1913/14

- sem ocorrências

### 1914/15

- sem ocorrências

### 1919/20

- Belfast Celtic não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- Shelbourne não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- Bohemian não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- rebaixados (—) diferentes da marca da Wikipédia (Bohemian, Shelbourne)

### 1920/21

- tabela da Wikipédia x jogos — Linfield tabela [8, 3, 3, 2, 8, 6, 9] jogos [8, 2, 4, 2, 8, 7, 8]
- tabela da Wikipédia x jogos — Lisburn Distillery tabela [8, 1, 0, 7, 7, 19, 2] jogos [8, 1, 1, 6, 8, 19, 3]
- tabela da RSSSF x jogos — Linfield tabela [8, 3, 3, 2, 8, 6, 9] jogos [8, 2, 4, 2, 8, 7, 8]
- tabela da RSSSF x jogos — Lisburn Distillery tabela [8, 1, 0, 7, 7, 19, 2] jogos [8, 1, 1, 6, 8, 19, 3]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1921/22

- sem ocorrências

### 1922/23

- sem ocorrências

### 1923/24

- tabela da RSSSF x jogos — Larne tabela [18, 6, 4, 8, 33, 43, 16] jogos [18, 6, 4, 8, 33, 44, 16] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Ards tabela [18, 5, 4, 9, 18, 30, 14] jogos [18, 5, 4, 9, 19, 30, 14] (a tabela da Wikipédia fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Lisburn Distillery', 'Linfield'])

### 1924/25

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['Barn', 'Cliftonville'])

### 1925/26

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Linfield', 'Portadown'])

### 1926/27

- sem ocorrências

### 1927/28

- Barn não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- rebaixados (—) diferentes da marca da Wikipédia (Barn)

### 1928/29

- Queen's Island não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- rebaixados (—) diferentes da marca da Wikipédia (Queen's Island)

### 1929/30

- sem ocorrências

### 1930/31

- sem ocorrências

### 1931/32

- sem ocorrências

### 1932/33

- tabela da Wikipédia x jogos — Glenavon tabela [26, 7, 4, 15, 56, 59, 18] jogos [26, 7, 4, 15, 56, 58, 18]
- tabela da Wikipédia x jogos — Larne tabela [26, 8, 1, 17, 55, 88, 17] jogos [26, 8, 1, 17, 54, 88, 17]
- tabela da RSSSF x jogos — Glenavon tabela [26, 7, 4, 15, 56, 59, 18] jogos [26, 7, 4, 15, 56, 58, 18]
- tabela da RSSSF x jogos — Larne tabela [26, 8, 1, 17, 55, 88, 17] jogos [26, 8, 1, 17, 54, 88, 17]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Larne', 'Ards'])

### 1933/34

- Ballymena não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")

### 1934/35

- sem ocorrências

### 1935/36

- sem ocorrências

### 1936/37

- sem ocorrências

### 1937/38

- 2 jogo(s) de desempate pelo título, fora da tabela da liga: Belfast Celtic 2-2 Derry City (1938-02-16); Belfast Celtic 3-1 Derry City (1938-04-25)

### 1938/39

- sem ocorrências

### 1939/40

- Newry City (1923) não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- Larne não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")

### 1947/48

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Ards', 'Cliftonville'])

### 1948/49

- Belfast Celtic não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- rebaixados (—) diferentes da marca da Wikipédia (Belfast Celtic)

### 1949/50

- 1 jogo(s) de desempate pelo título, fora da tabela da liga: Linfield 2-0 Glentoran (1950-05-10)

### 1950/51

- sem ocorrências

### 1951/52

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Lisburn Distillery', 'Glentoran'])

### 1952/53

- sem ocorrências

### 1953/54

- sem ocorrências

### 1954/55

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Linfield', 'Glenavon'])

### 1955/56

- sem ocorrências

### 1956/57

- tabela da Wikipédia x jogos — Glenavon tabela [22, 16, 3, 3, 71, 22, 35] jogos [22, 17, 2, 3, 72, 21, 36]
- tabela da Wikipédia x jogos — Linfield tabela [22, 14, 6, 2, 67, 32, 34] jogos [22, 14, 5, 3, 66, 33, 33]
- tabela da RSSSF x jogos — Glenavon tabela [22, 16, 3, 3, 71, 22, 35] jogos [22, 17, 2, 3, 72, 21, 36]
- tabela da RSSSF x jogos — Linfield tabela [22, 14, 6, 2, 67, 32, 34] jogos [22, 14, 5, 3, 66, 33, 33]
- tabela da RSSSF x jogos — Ards tabela [22, 12, 4, 6, 65, 34, 28] jogos [22, 13, 4, 5, 66, 33, 30] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Crusaders tabela [22, 9, 2, 11, 38, 46, 20] jogos [22, 8, 2, 12, 37, 47, 18] (a tabela da Wikipédia fecha com os jogos)
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1957/58

- sem ocorrências

### 1958/59

- sem ocorrências

### 1959/60

- sem ocorrências

### 1960/61

- 1 jogo(s) de desempate pelo título, fora da tabela da liga: Linfield 3-2 Portadown (1961-05-20)
- tabela da Wikipédia x jogos — Bangor tabela [22, 4, 5, 13, 48, 69, 13] jogos [22, 4, 5, 13, 42, 64, 13]
- tabela da Wikipédia x jogos — Coleraine tabela [22, 5, 3, 14, 46, 68, 13] jogos [22, 5, 3, 14, 44, 66, 13]
- tabela da Wikipédia x jogos — Derry City tabela [22, 5, 2, 15, 31, 68, 12] jogos [22, 5, 2, 15, 30, 67, 12]
- tabela da Wikipédia x jogos — Cliftonville tabela [22, 3, 0, 19, 33, 93, 6] jogos [22, 3, 0, 19, 31, 90, 6]
- tabela da RSSSF x jogos — Bangor tabela [22, 4, 5, 13, 48, 69, 13] jogos [22, 4, 5, 13, 42, 64, 13]
- tabela da RSSSF x jogos — Coleraine tabela [22, 5, 3, 14, 46, 68, 13] jogos [22, 5, 3, 14, 44, 66, 13]
- tabela da RSSSF x jogos — Derry City tabela [22, 5, 2, 15, 31, 68, 12] jogos [22, 5, 2, 15, 30, 67, 12]
- tabela da RSSSF x jogos — Cliftonville tabela [22, 3, 0, 19, 33, 93, 6] jogos [22, 3, 0, 19, 31, 90, 6]
- os jogos da matriz não fecham com as tabelas publicadas em 4 clubes: a classificação final fica com os números publicados (observação na linha)

### 1961/62

- 1 jogo(s) de desempate pelo título, fora da tabela da liga: Linfield 3-1 Portadown (1962-05-17)

### 1962/63

- Ards x Linfield: fica 0-1; a matriz da Wikipédia dá 1-0 (invertido), que não fecha com as tabelas

### 1963/64

- sem ocorrências

### 1964/65

- sem ocorrências

### 1965/66

- sem ocorrências

### 1966/67

- sem ocorrências

### 1967/68

- tabela da Wikipédia x jogos — Lisburn Distillery tabela [22, 6, 1, 15, 33, 62, 13] jogos [22, 6, 1, 15, 34, 63, 13]
- tabela da Wikipédia x jogos — Cliftonville tabela [22, 2, 1, 19, 26, 85, 5] jogos [22, 2, 1, 19, 27, 86, 5]
- tabela da RSSSF x jogos — Lisburn Distillery tabela [22, 6, 1, 15, 33, 62, 13] jogos [22, 6, 1, 15, 34, 63, 13]
- tabela da RSSSF x jogos — Cliftonville tabela [22, 2, 1, 19, 26, 85, 5] jogos [22, 2, 1, 19, 27, 86, 5]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1968/69

- sem ocorrências

### 1969/70

- sem ocorrências

### 1970/71

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Bangor', 'Derry City'])

### 1971/72

- Derry City não está na temporada seguinte, mas não caiu: a liga não tinha rebaixamento antes de 1994/95 (divisão única; a First Division começou em 1995/96): os clubes eram eleitos e reeleitos a cada temporada, e quem saiu não foi reeleito, desistiu ou se dissolveu (RSSSF, nilhist.html: "No promotion or relegation", "Promoted", "Left League")
- rebaixados (—) diferentes da marca da Wikipédia (Derry City)

### 1972/73

- sem ocorrências

### 1973/74

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Ballymena United', 'Bangor'])

### 1974/75

- sem ocorrências

### 1975/76

- sem ocorrências

### 1976/77

- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Larne', 'Coleraine'])

### 1977/78

- tabela da Wikipédia x jogos — Glenavon tabela [22, 13, 2, 7, 38, 30, 28] jogos [22, 12, 3, 7, 41, 31, 27]
- tabela da Wikipédia x jogos — Cliftonville tabela [22, 10, 5, 7, 34, 35, 25] jogos [22, 10, 5, 7, 34, 38, 25] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Ards tabela [22, 9, 3, 10, 37, 41, 21] jogos [22, 9, 3, 10, 38, 41, 21] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Bangor tabela [22, 5, 4, 13, 22, 35, 14] jogos [22, 5, 5, 12, 23, 36, 15]
- tabela da RSSSF x jogos — Glentoran tabela [22, 15, 4, 3, 59, 22, 34] jogos [22, 15, 4, 3, 59, 23, 34] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Glenavon tabela [22, 13, 2, 7, 41, 30, 28] jogos [22, 12, 3, 7, 41, 31, 27]
- tabela da RSSSF x jogos — Crusaders tabela [22, 6, 3, 13, 24, 46, 15] jogos [22, 6, 3, 13, 25, 46, 15] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Bangor tabela [22, 5, 4, 13, 22, 36, 14] jogos [22, 5, 5, 12, 23, 36, 15]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Crusaders', 'Bangor'])

### 1978/79

- sem ocorrências

### 1979/80

- sem ocorrências

### 1980/81

- tabela da Wikipédia x jogos — Linfield tabela [22, 16, 3, 3, 57, 15, 35] jogos [22, 15, 4, 3, 57, 16, 34]
- tabela da Wikipédia x jogos — Ballymena United tabela [22, 12, 4, 6, 33, 21, 28] jogos [22, 12, 5, 5, 34, 21, 29]
- tabela da RSSSF x jogos — Linfield tabela [22, 16, 3, 3, 57, 15, 35] jogos [22, 15, 4, 3, 57, 16, 34]
- tabela da RSSSF x jogos — Ballymena United tabela [22, 12, 4, 6, 33, 21, 28] jogos [22, 12, 5, 5, 34, 21, 29]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1981/82

- sem ocorrências

### 1982/83

- sem ocorrências

### 1983/84

- tabela da RSSSF x jogos — Larne tabela [26, 7, 1, 18, 25, 58, 15] jogos [26, 7, 1, 18, 25, 58, 13] (a tabela da Wikipédia fecha com os jogos)

### 1984/85

- sem ocorrências

### 1985/86

- sem ocorrências

### 1986/87

- sem ocorrências

### 1987/88

- sem ocorrências

### 1988/89

- sem ocorrências

### 1989/90

- sem ocorrências

### 1990/91

- sem ocorrências

### 1991/92

- sem ocorrências

### 1992/93

- sem ocorrências

### 1993/94

- tabela da RSSSF x jogos — Omagh Town tabela [30, 6, 5, 19, 32, 58, 23] jogos [30, 6, 5, 19, 32, 58, 14] (a tabela da Wikipédia fecha com os jogos)

### 1994/95

- sem ocorrências

### 1995/96

- placar diferente na RSSSF — Bangor x Portadown (rodada 1): matriz 1-3, RSSSF 0-3 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 112 de 112 jogos da matriz com a rodada (0 com a data)
- tabela da Wikipédia x jogos — Linfield tabela [28, 11, 8, 9, 35, 36, 41] jogos [28, 11, 8, 9, 34, 35, 41]
- tabela da Wikipédia x jogos — Cliftonville tabela [28, 6, 11, 11, 28, 49, 29] jogos [28, 6, 11, 11, 27, 48, 29]
- tabela da RSSSF x jogos — Linfield tabela [28, 11, 8, 9, 35, 36, 41] jogos [28, 11, 8, 9, 34, 35, 41]
- tabela da RSSSF x jogos — Cliftonville tabela [28, 6, 11, 11, 28, 49, 29] jogos [28, 6, 11, 11, 27, 48, 29]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1996/97

- RSSSF rodada a rodada: 112 de 112 jogos da matriz com a rodada (46 com a data)

### 1997/98

- RSSSF rodada a rodada: 179 de 180 jogos da matriz com a rodada (156 com a data); 1 jogos da RSSSF sem par na matriz (ex.: Crusaders 1-2 Linfield           ineligible player Coleraine], rodada 25)
- tabela da Wikipédia x jogos — Ballymena United tabela [36, 14, 9, 13, 55, 55, 51] jogos [36, 14, 9, 13, 54, 55, 51]
- tabela da Wikipédia x jogos — Coleraine tabela [36, 11, 10, 15, 41, 48, 43] jogos [36, 11, 10, 15, 41, 47, 43]
- tabela da RSSSF x jogos — Ballymena United tabela [36, 14, 9, 13, 55, 55, 51] jogos [36, 14, 9, 13, 54, 55, 51]
- tabela da RSSSF x jogos — Coleraine tabela [36, 11, 10, 15, 41, 48, 43] jogos [36, 11, 10, 15, 41, 47, 43]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1998/99

- RSSSF rodada a rodada: 180 de 180 jogos da matriz com a rodada (175 com a data)

### 1999/00

- RSSSF rodada a rodada: 180 de 180 jogos da matriz com a rodada (180 com a data)

### 2000/01

- RSSSF rodada a rodada: 180 de 180 jogos da matriz com a rodada (180 com a data)

### 2001/02

- placar diferente na RSSSF — Portadown x Cliftonville (rodada 9): matriz 0-0, RSSSF 1-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Ards x Cliftonville (rodada 15): matriz 0-2, RSSSF 0-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Cliftonville x Ards (rodada 24): matriz 0-0, RSSSF 2-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Cliftonville x Portadown (rodada 27): matriz 1-1, RSSSF 0-0 (fica a matriz, que fecha melhor com as tabelas)
- Glenavon x Ards (rodada 9): fica 2-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-1
- Glenavon x Newry City (1923) (rodada 10): fica 1-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-0
- RSSSF rodada a rodada: 179 de 180 jogos da matriz com a rodada (179 com a data); 1 jogos da RSSSF sem par na matriz (ex.: Coleraine 4-2 Cliftonville, rodada 20)

### 2002/03

- RSSSF rodada a rodada: 226 de 228 jogos da matriz com a rodada (226 com a data); 3 jogos da RSSSF sem par na matriz (ex.: Cliftonville 0-0 Ards, rodada 4)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['Institute', 'Ards'])

### 2003/04

- Limavady United x Lisburn Distillery (2003-11-08): fica 0-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-2, que fecha pior com as tabelas
- Glenavon x Glentoran (2004-04-13): fica 1-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-4, que fecha pior com as tabelas
- Limavady United x Institute (2004-04-24): fica 2-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Coleraine x Omagh Town: ogol 1-1; Wikipédia 0-0

### 2004/05

- autores dos gols de 224 jogos pela página da RSSSF (nil05.html), os que têm a conta certa com o placar

### 2005/06

- tabela da RSSSF x jogos — Dungannon Swifts tabela [30, 13, 10, 7, 61, 41, 50] jogos [30, 13, 10, 7, 61, 41, 49] (a tabela da Wikipédia fecha com os jogos)

### 2006/07

- Lisburn Distillery x Ballymena United: data corrigida para 2007-03-24 (o ogol dá 07/04/2007 (26ª rodada), dia em que o Lisburn Distillery jogou com o Dungannon Swifts; a RSSSF (nil07.html) dá o Lisburn Distillery 3-1 Ballymena United na 25ª rodada, em 24/03/2007)
- tabela da RSSSF x jogos — Loughgall tabela [30, 1, 8, 21, 23, 77, 10] jogos [30, 1, 8, 21, 23, 77, 11] (a tabela da Wikipédia fecha com os jogos)

### 2007/08

- Portadown não está na temporada seguinte, mas não caiu: tinha a licença, mas ficou fora da nova IFA Premiership por entregar a candidatura 29 minutos depois do prazo (Wikipédia, 2007–08 Irish Premier League: "submitting their application for the IFA Premiership 29 minutes past the deadline")
- Donegal Celtic não está na temporada seguinte, mas não caiu: tinha a licença, mas ficou em 13º na lista de entrada da nova IFA Premiership de 12 clubes (pontos pelos resultados das três últimas temporadas e por critérios de fora de campo; Wikipédia, 2007–08 Irish Premier League: "obtained a licence, but were ranked thirteenth in the entry list, and thus missed out by one place")
- Larne não está na temporada seguinte, mas não caiu: não se candidatou à nova IFA Premiership de 12 clubes (Wikipédia, 2007–08 Irish Premier League: "while Larne did not apply")

### 2008/09

- Glentoran x Cliftonville: data corrigida para 2009-02-17 (o ogol repete na 27ª rodada o Glentoran 3-1 Cliftonville do split (02/05/2009); a RSSSF (nil09.html, rodada 27) dá Cliftonville 1-3 Glentoran em 17/02/2009, como a matriz da Wikipédia (rodadas 23 a 33: Cliftonville 1–3 Glentoran))
- split: 25 jogos com a rodada da RSSSF e 11 com a data dela (o ogol não as dá)
- Dungannon Swifts x Institute (None, split): fica 0-1 pela matriz da seção na Wikipédia (igual à RSSSF e à ESPN); o ogol dá 0-0
- Glentoran x Lisburn Distillery (2009-04-18, split): fica 3-3 pela matriz da seção na Wikipédia (igual à RSSSF e à ESPN); o ogol dá 4-3
- Cliftonville x Glenavon (2008-09-27): fica Glenavon 1-0 Cliftonville (mando da matriz da Wikipédia); o ogol dá Cliftonville 0-1 Glenavon
- Glenavon x Cliftonville (2008-12-13): fica Cliftonville 4-0 Glenavon (mando da matriz da Wikipédia); o ogol dá Glenavon 0-4 Cliftonville
- Cliftonville x Lisburn Distillery (2008-08-26): fica Lisburn Distillery 3-1 Cliftonville (mando da matriz da Wikipédia); o ogol dá Cliftonville 1-3 Lisburn Distillery
- Lisburn Distillery x Cliftonville (2008-11-08): fica Cliftonville 0-0 Lisburn Distillery (mando da matriz da Wikipédia); o ogol dá Lisburn Distillery 0-0 Cliftonville
- Cliftonville x Lisburn Distillery (2009-01-24): fica 3-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 3-0, que fecha pior com as tabelas
- Cliftonville x Bangor (2009-03-21): fica 2-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-0, que fecha pior com as tabelas
- 2 jogos sem a rodada no ogol ficam com a da RSSSF (nil09.html; o mesmo par e o mesmo placar)
- placar diferente na ESPN — Bangor x Dungannon Swifts (2009-04-25): 1-3, ESPN 1-2
- 3 jogos sem data no ogol ("0000-00-00") ficam com a data da ESPN (o mesmo par e o mesmo placar)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Dungannon Swifts', 'Bangor'])
- 9 jogos com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Institute x Ballymena United (2008-09-06): 14:00 pela ESPN, 15:00 no ogol; Cliftonville x Linfield (2008-10-27): 19:30 pela ESPN, 19:45 no ogol; Crusaders x Bangor (2008-11-15): 15:00 pela ESPN, 16:00 no ogol; Dungannon Swifts x Ballymena United (2008-11-15): 15:00 pela ESPN, 16:00 no ogol; Glenavon x Coleraine (2008-11-15): 15:00 pela ESPN, 16:00 no ogol; e mais 4

### 2009/10

- split: 30 jogos com a rodada da RSSSF e 30 com a data dela (o ogol não as dá)
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Ballymena United x Crusaders: ogol 1-2, 2-2; Wikipédia 1-2, 2-0
- placar diferente na matriz da Wikipédia — Cliftonville x Institute: ogol 1-1, 3-0; Wikipédia 4-1, 3-0
- placar diferente na matriz da Wikipédia — Cliftonville x Lisburn Distillery: ogol 1-0; Wikipédia 3-0, 1-0
- placar diferente na matriz da Wikipédia — Crusaders x Ballymena United: ogol 0-2; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Crusaders x Dungannon Swifts: ogol 1-1, 2-3, 2-3; Wikipédia 2-3, 2-3
- placar diferente na matriz da Wikipédia — Dungannon Swifts x Crusaders: ogol 1-2; Wikipédia 1-2, 1-1
- placar diferente na matriz da Wikipédia — Institute x Cliftonville: ogol 1-4; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Lisburn Distillery x Cliftonville: ogol 0-3, 0-5; Wikipédia 0-5
- RSSSF — Institute x Cliftonville: ogol 1-4, RSSSF 1-1
- RSSSF — Cliftonville x Lisburn Distillery: ogol 1-0, RSSSF 5-0
- RSSSF — Ballymena United x Crusaders: ogol 1-2, 2-2, RSSSF 2-0
- RSSSF — Dungannon Swifts x Crusaders: ogol 1-2, RSSSF 1-1
- RSSSF — Cliftonville x Institute: ogol 1-1, 3-0, RSSSF 4-1
- RSSSF — Cliftonville x Lisburn Distillery: ogol 1-0, RSSSF 3-0
- RSSSF — Crusaders x Ballymena United: ogol 0-2, RSSSF 2-2
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['Dungannon Swifts', 'Portadown'])
- 19 jogos com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Ballymena United x Glenavon (2009-09-01): 19:45 pela ESPN, 20:00 no ogol; Glenavon x Coleraine (2009-09-05): 15:00 pela ESPN, 14:00 no ogol; Institute x Ballymena United (2009-09-05): 15:00 pela ESPN, 14:00 no ogol; Portadown x Dungannon Swifts (2009-09-05): 15:00 pela ESPN, 14:00 no ogol; Newry City (1923) x Cliftonville (2009-09-06): 14:00 pela ESPN, 13:00 no ogol; e mais 14

### 2010/11

- jogo do ogol fora do pacote: Cliftonville 1-2 Glentoran (01/04/2011, como 33ª rodada): repete o jogo do split (no ogol, "POff" sem data); a matriz da Wikipédia tem um Cliftonville 1–2 Glentoran só, na Section A, e a ESPN também, em 26/03/2011; o jogo da 33ª rodada que falta no ogol é outro (o Glentoran 1-2 Linfield, que entra pela matriz)
- Cliftonville x Donegal Celtic: o ogol não tem o jogo; entra 2-2 pela matriz da Wikipédia, sem data
- Glentoran x Linfield: o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- 31 jogos sem data no ogol ("0000-00-00") ficam com a data da ESPN (o mesmo par e o mesmo placar)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 5 posições (ex.: ['Portadown', 'Lisburn Distillery'])
- 1 jogo com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Donegal Celtic x Glentoran (2010-08-28): 14:00 pela ESPN, 15:00 no ogol

### 2011/12

- placar diferente na ESPN — Glenavon x Lisburn Distillery (2011-10-15): 5-2, ESPN 4-2
- 2 jogos com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Dungannon Swifts x Carrick Rangers (2011-08-26): 20:00 pela ESPN, 19:45 no ogol; Ballymena United x Glentoran (2012-01-17): 19:45 pela ESPN, 19:05 no ogol

### 2012/13

- split: 30 jogos com a rodada da RSSSF e 0 com a data dela (o ogol não as dá)
- placar diferente na ESPN — Ballymena United x Linfield (2012-08-11): 2-0, ESPN 1-0
- placar diferente na ESPN — Glentoran x Donegal Celtic (2012-08-11): 3-1, ESPN 2-0
- placar diferente na ESPN — Donegal Celtic x Lisburn Distillery (2013-03-16): 0-3, ESPN 2-1
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['Ballinamallard United', 'Coleraine'])
- 3 jogos com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Cliftonville x Glentoran (2012-08-25): 14:05 pela ESPN, 14:00 no ogol; Donegal Celtic x Glenavon (2012-08-31): 19:45 pela ESPN, 15:00 no ogol; Crusaders x Cliftonville (2013-04-22): 19:15 pela ESPN, 19:45 no ogol

### 2013/14

- split: 29 jogos com a rodada da RSSSF e 0 com a data dela (o ogol não as dá)
- Cliftonville x Crusaders (2014-04-26, split): fica Crusaders 2-3 Cliftonville pela matriz da seção na Wikipédia (igual à RSSSF e à ESPN); o ogol dá Cliftonville 3-2 Crusaders
- Glenavon x Ards (2013-09-14): fica 4-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-4, que fecha pior com as tabelas
- 1 jogos sem a rodada no ogol ficam com a da RSSSF (nil2014.html; o mesmo par e o mesmo placar)
- placar diferente na ESPN — Ards x Glentoran (2014-02-15): 2-1, ESPN 2-0
- 11 jogos com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Crusaders x Ards (2013-10-12): 15:00 pela ESPN, 15:15 no ogol; Linfield x Dungannon Swifts (2013-10-12): 15:00 pela ESPN, 15:45 no ogol; Warrenpoint Town x Glentoran (2013-10-12): 15:00 pela ESPN, 15:15 no ogol; Warrenpoint Town x Linfield (2014-01-04): 13:30 pela ESPN, 15:00 no ogol; Ards x Dungannon Swifts (2014-01-18): 17:30 pela ESPN, 15:00 no ogol; e mais 6

### 2014/15

- jogo do ogol fora do pacote: Coleraine x Institute (01/11/2014, 15ª rodada; "DA" no ogol, sem placar): entra como derrota para os dois (DERROTA_DOIS)
- split: 30 jogos com a rodada da RSSSF e 0 com a data dela (o ogol não as dá)
- Coleraine x Institute: derrota para os dois (os dois escalaram um jogador irregular; a vitória de 4-0 do Coleraine foi anulada e o jogo contou como derrota de 0-3 para os dois (Wikipédia, nota da tabela: "The original 4–0 Coleraine win was voided with a 3–0 loss being recorded for both clubs"; nota da matriz: "Original 4–0 result overturned to a 0–3 defeat for both clubs"); as tabelas contam os 3 gols contra de cada um)
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Ballinamallard United x Dungannon Swifts: ogol 1-0, 1-1, 2-0; Wikipédia 2-0, 1-0
- placar diferente na matriz da Wikipédia — Dungannon Swifts x Ballinamallard United: ogol 2-0; Wikipédia 1-1, 2-0
- RSSSF — Coleraine x Institute: ogol 3-1, RSSSF 0-3
- 8 jogos com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Crusaders x Institute (2014-09-26): 19:45 pela ESPN, 20:45 no ogol; Ballinamallard United x Coleraine (2014-10-10): 20:00 pela ESPN, 19:45 no ogol; Glentoran x Crusaders (2014-10-11): 14:00 pela ESPN, 15:00 no ogol; Dungannon Swifts x Glenavon (2014-11-28): 19:45 pela ESPN, 20:00 no ogol; Coleraine x Dungannon Swifts (2015-01-23): 20:00 pela ESPN, 15:00 no ogol; e mais 3

### 2015/16

- Carrick Rangers x Crusaders: data corrigida para 2016-03-19 (o ogol dá 22/03/2016, o dia do Carrick 4-3 Crusaders; a ESPN dá o Carrick 0-4 Crusaders em 19/03/2016, e a RSSSF (nil2016.html) também)
- Cliftonville x Carrick Rangers: data corrigida para 2016-01-12 (o ogol dá 05/04/2016, o dia do Carrick 1-2 Cliftonville da 33ª rodada; a RSSSF (nil2016.html, rodada 18) dá 12/01/2016)
- split: 30 jogos com a rodada da RSSSF e 0 com a data dela (o ogol não as dá)
- Warrenpoint Town x Ballinamallard United (2015-08-08): fica 0-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-1, que fecha pior com as tabelas
- Carrick Rangers x Ballinamallard United: o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- 1 jogos sem a rodada no ogol ficam com a da RSSSF (nil2016.html; o mesmo par e o mesmo placar)
- placar diferente na ESPN — Warrenpoint Town x Ballinamallard United (2015-08-08): 0-3, ESPN 0-1
- placar diferente na ESPN — Linfield x Glentoran (2015-10-10): 1-1, ESPN 0-1
- 4 jogos com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Ballinamallard United x Glenavon (2015-10-07): 20:00 pela ESPN, 19:45 no ogol; Ballinamallard United x Warrenpoint Town (2015-10-30): 20:00 pela ESPN, 15:00 no ogol; Warrenpoint Town x Ballinamallard United (2016-02-12): 19:45 pela ESPN, 20:00 no ogol; Carrick Rangers x Crusaders (2016-03-19): 15:00 pela ESPN, 19:45 no ogol

### 2016/17

- Dungannon Swifts x Ballinamallard United: data corrigida para 2016-12-26 (o ogol dá 03/01/2017, o dia do Dungannon 2-2 Ballinamallard da 24ª rodada; a ESPN dá o 3-2 em 26/12/2016)
- Portadown x Coleraine: placar corrigido para 0-3 (o ogol dá, na 1ª rodada, Portadown 0-1 Coleraine em 14/01/2017 (o placar do jogo da 12ª rodada e o dia do da 25ª); a RSSSF (nil2017.html, rodada 1) e a matriz da Wikipédia dão Coleraine 3-0 Portadown, dado pela liga em 06/08/2016)
- split: 15 jogos com a rodada da RSSSF e 0 com a data dela (o ogol não as dá)
- Portadown x Ards (2016-10-29): fica 0-3 (dado ao Ards porque o Portadown escalou um jogador suspenso; em campo, 3-1 para o Portadown (Wikipédia, nota da matriz: "Match awarded 3–0 to Ards due to Portadown fielding a suspended player; original result was Portadown 3–1 Ards"; RSSSF, nil2017.html: "awarded 0-3; originally 3-1"))
- Coleraine x Portadown (2016-08-06): fica 3-0 (dado ao Coleraine porque o Portadown estava suspenso de toda atividade por não pagar uma multa (Wikipédia, nota da matriz: "Match awarded 3–0 to Coleraine due to Portadown forfeiting the game"; RSSSF, nil2017.html: "awarded 3-0, Portadown suspended"))
- Portadown x Glenavon (2016-12-26): fica 3-0, decidido fora de campo (nota da matriz da Wikipédia); o ogol dá 2-2
- Ards x Dungannon Swifts: o ogol não tem o jogo; entra 4-1 pela matriz da Wikipédia, sem data
- Ards x Portadown: o ogol não tem o jogo; entra 3-2 pela matriz da Wikipédia, sem data
- Ballinamallard United x Ards: o ogol não tem o jogo; entra 2-3 pela matriz da Wikipédia, sem data
- Ballinamallard United x Carrick Rangers: o ogol não tem o jogo; entra 4-1 pela matriz da Wikipédia, sem data
- Ballinamallard United x Dungannon Swifts: o ogol não tem o jogo; entra 1-4 pela matriz da Wikipédia, sem data
- Ballinamallard United x Glentoran: o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Carrick Rangers x Ards: o ogol não tem o jogo; entra 2-2 pela matriz da Wikipédia, sem data
- Carrick Rangers x Glentoran: o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- Dungannon Swifts x Carrick Rangers: o ogol não tem o jogo; entra 4-0 pela matriz da Wikipédia, sem data
- Dungannon Swifts x Glentoran: o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- Dungannon Swifts x Portadown: o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Glentoran x Ards: o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Glentoran x Portadown: o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Portadown x Ballinamallard United: o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Portadown x Carrick Rangers: o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- 15 jogos sem a rodada no ogol ficam com a da RSSSF (nil2017.html; o mesmo par e o mesmo placar)
- placar diferente na ESPN — Carrick Rangers x Dungannon Swifts (2016-09-24): 0-3, ESPN 0-2
- placar diferente na ESPN — Glentoran x Glenavon (2017-02-11): 0-0, ESPN 2-1
- 1 jogo com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Dungannon Swifts x Ballinamallard United (2016-12-26): 15:00 pela ESPN, 19:45 no ogol

### 2017/18

- 3 jogos do play-off da vaga europeia (depois da liga, entre os de baixo da Section A e o 1º da Section B), fora do pacote: Cliftonville x Ballymena United (2018-05-09); Linfield x Glentoran (2018-05-09); Cliftonville x Glentoran (2018-05-12)
- split: 30 jogos com a rodada da RSSSF e 0 com a data dela (o ogol não as dá)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Ballymena United', 'Glentoran'])
- 3 jogos com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Glenavon x Coleraine (2017-11-04): 15:00 pela ESPN, 15:15 no ogol; Ballymena United x Ballinamallard United (2018-03-26): 20:00 pela ESPN, 19:00 no ogol; Warrenpoint Town x Crusaders (2018-03-26): 19:45 pela ESPN, 18:45 no ogol

### 2018/19

- Newry City x Linfield: placar corrigido para 0-2 (o ogol dá Newry City 0-1 Linfield na 20ª rodada; a RSSSF (nil2019.html, rodada 20), a ESPN e a matriz da Wikipédia dão 0-2, e as tabelas contam os dois gols do Linfield)
- 3 jogos do play-off da vaga europeia (depois da liga, entre os de baixo da Section A e o 1º da Section B), fora do pacote: Cliftonville x Coleraine (2019-05-07); Glenavon x Glentoran (2019-05-07); Cliftonville x Glentoran (2019-05-11)
- split: 28 jogos com a rodada da RSSSF e 0 com a data dela (o ogol não as dá)
- Ballymena United x Crusaders (2019-04-27, split): fica 3-0 pela matriz da seção na Wikipédia (igual à RSSSF); o ogol dá 0-3
- 1 jogos sem a rodada no ogol ficam com a da RSSSF (nil2019.html; o mesmo par e o mesmo placar)

### 2019/20

- campeão declarado: Linfield, pela média de pontos por jogo (Wikipédia: "NIFL announced that the final league standings would be decided by a points per game average"; RSSSF, nilchamp.html)
- 12 jogos que o ogol tem sem placar ("ANU" e "ADI", das rodadas que não houve) ficam de fora: não foram disputados
- temporada interrompida com rebaixamento: o rebaixamento direto valeu (Wikipédia: "automatic relegation still took place, meaning Institute faced the drop"; o recurso do Institute foi negado); a barragem do 11º foi cancelada

### 2020/21

- 3 jogos do play-off da vaga europeia (depois da liga, entre os de baixo da Section A e o 1º da Section B), fora do pacote: Cliftonville x Crusaders (2021-06-01); Larne x Glenavon (2021-06-01); Larne x Cliftonville (2021-06-05)
- split: 30 jogos com a rodada da RSSSF e 0 com a data dela (o ogol não as dá)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 4 posições (ex.: ['Cliftonville', 'Crusaders'])

### 2021/22

- 3 jogos do play-off da vaga europeia (depois da liga, entre os de baixo da Section A e o 1º da Section B), fora do pacote: Glentoran x Glenavon (2022-05-10); Larne x Coleraine (2022-05-10); Glentoran x Larne (2022-05-13)
- split: 30 jogos com a rodada da RSSSF e 0 com a data dela (o ogol não as dá)
- placar diferente na ESPN — Glenavon x Carrick Rangers (2021-09-11): 0-4, ESPN 0-0
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['Coleraine', 'Glenavon'])

### 2022/23

- 3 jogos do play-off da vaga europeia (depois da liga, entre os de baixo da Section A e o 1º da Section B), fora do pacote: Cliftonville x Coleraine (2023-05-10); Glentoran x Glenavon (2023-05-10); Glentoran x Cliftonville (2023-05-13)
- split: 30 jogos com a rodada da RSSSF e 0 com a data dela (o ogol não as dá)
- Newry City x Portadown (2022-12-04): fica 3-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-3, que fecha pior com as tabelas
- placar diferente na ESPN — Carrick Rangers x Coleraine (2022-08-23): 2-4, ESPN 1-4
- placar diferente na ESPN — Ballymena United x Larne (2023-02-21): 0-3, ESPN 0-2
- 1 jogo com outra hora que a do ogol, pela ordem única das fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): Ballymena United x Newry City (2023-01-24): 20:00 pela ESPN, 19:45 no ogol

### 2023/24

- split: 30 jogos com a rodada da RSSSF e 0 com a data dela (o ogol não as dá)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['Coleraine', 'Carrick Rangers'])

### 2024/25

- a tabela final é a da Section A seguida da da Section B (o artigo da Wikipédia não traz a tabela única de 38 jogos; a da fase regular, de 33, fica de fora da conferência)
- 3 jogos do play-off da vaga europeia (depois da liga, entre os de baixo da Section A e o 1º da Section B), fora do pacote: Coleraine x Crusaders (2025-05-07); Glentoran x Cliftonville (2025-05-07); Coleraine x Cliftonville (2025-05-11)
- split: 30 jogos com a rodada da RSSSF e 0 com a data dela (o ogol não as dá)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 5 posições (ex.: ['Dungannon Swifts', 'Coleraine'])

### 2025/26

- Coleraine x Linfield: placar corrigido para 3-1 (o ogol repete na 5ª rodada o Coleraine 2-2 Linfield da 23ª (28/10/2025); a matriz da Wikipédia dá Coleraine 3–1 Linfield, e a ESPN tem o jogo em 31/08/2025)
- Carrick Rangers x Bangor: placar corrigido para 1-1 (o ogol repete na 7ª rodada o Carrick Rangers 3-2 Bangor da 31ª (03/02/2026); a matriz da Wikipédia dá Carrick Rangers 1–1 Bangor, e a ESPN tem o jogo em 13/09/2025)
- a tabela final é a da Section A seguida da da Section B (o artigo da Wikipédia não traz a tabela única de 38 jogos; a da fase regular, de 33, fica de fora da conferência)
- 3 jogos do play-off da vaga europeia (depois da liga, entre os de baixo da Section A e o 1º da Section B), fora do pacote: Dungannon Swifts x Carrick Rangers (2026-05-06); Cliftonville x Dungannon Swifts (2026-05-09); Linfield x Dungannon Swifts (2026-05-12)
- placar diferente na ESPN — Bangor x Crusaders (2025-08-19): 1-3, ESPN 0-0
- placar diferente na ESPN — Coleraine x Dungannon Swifts (2025-08-19): 2-0, ESPN 0-0
- placar diferente na ESPN — Portadown x Ballymena United (2025-08-19): 0-2, ESPN 0-0
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Dungannon Swifts', 'Carrick Rangers'])

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_nir.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/nir-1/wikipedia/redirecionamentos.json`): o "Bohemian Dublin" de 1905/06 com o Bohemian F.C.; o Distillery e o Lisburn Distillery são o mesmo artigo, e o Newry Town e o Newry City de 1923 também. Separados: o Ballymena F.C. (1928/29 a 1933/34) e o Ballymena United; o Newry City F.C. ("Newry City (1923)") e o Newry City A.F.C. ("Newry City", desde 2013); o Belfast Celtic (o "Celtic FC" da RSSSF) e o Celtic da Escócia.
- Os clubes de Dublin (Bohemian, Shelbourne) e o Derry City usam as chaves do `clubes_irl.py` (o mesmo clube do irl-1); o Tritonville, de Dublin, é novo (país IRL).
- Nomes que já existem noutro país ganham a cidade: "YMCA (Belfast)" (o YMCA de Dublin está no irl-1), "Royal Scots (Belfast)" e "King's Own Scottish Borderers (Belfast)" (os times desses regimentos em Hong Kong estão no hkg-1).
- Os times dos regimentos britânicos (Lancashire Fusiliers, North Staffordshire Regiment, Royal Scots e King's Own Scottish Borderers, de 1891/92 a 1903/04) têm o país NIR e a cidade Belfast, com uma nota na linha da classificação.
- Nas fontes sem link (ogol, RSSSF, ESPN), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`; a RSSSF escreve "Linfield Belfast", "FC Coleraine", "KOSB Regiment"); "Ballymena" e "Newry" pela temporada (`POR_TEMPORADA`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Datas de 1890/91 a 1995/96:** o ogol não tem os jogos, a matriz da Wikipédia e a nilhist não trazem datas, e as páginas da RSSSF de 1977/78 a 1994/95 só têm a tabela (a de 1995/96 dá as rodadas, sem o dia). Os jogos de desempate pelo título têm a data (as fichas da Wikipédia).
- **Placar de uma fonte só de 1890/91 a 2002/03:** a matriz da Wikipédia, conferida pelos totais das tabelas da Wikipédia e da RSSSF (e, desde 1995/96, com as rodadas da RSSSF). Nas primeiras temporadas faltam jogos na matriz (não disputados ou sem o placar): a classificação fica com os números publicados.
- **Autores dos gols antes de 2008/09 (menos 2004/05), de 2016/17 a 2019/20 e desde 2021/22:** a ESPN não traz os lances nesses anos; a RSSSF traz os autores de 1999/2000 só em parte.
