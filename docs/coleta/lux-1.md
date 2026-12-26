# Campeonato Luxemburguês — coleta de dados

Gerado por `python coleta/lux-1/importar.py`. Pacote em `data/coleta/lux-1/pacote/`.

**Edições:** 111, de 1909/10 a 2025/26: os títulos da lista da RSSSF (luxchamp.html, "111"). Ficam de fora 1912/13 e 1940/41 a 1943/44 (não disputados; a Gauliga Moselland, liga alemã da ocupação, também), 2019/20 (abandonada pela covid, sem campeão, como no gib-1), as barragens com a 2ª divisão (e, de 1987/88 a 1993/94, os grupos de rebaixamento com a 2ª divisão: decisão do Guilherme, 24/12/2026) e 2026/27.

**Total:** 13525 jogos (5120 com data, 5554 com rodada), 47588 gols (2720 com autor), 62 clubes. Sem a ESPN e sem o football-data: sem cartões.

**Hora:** a hora local de Luxemburgo (PE-T1), em 3179 jogos: a do ogol, que vem no horário de Brasília, passada para o fuso da liga (`coleta/comum-europa/fuso.py`). 186 jogos do ogol sem hora (o ogol mostra a meia-noite do dia seguinte na Europa Central, de 19:00 a 21:00 em Brasília) ficam sem hora. Nenhum jogo muda de dia com a conversão.

**Fontes:**
- RSSSF (tablesl): a matriz de resultados e as tabelas de 1910/11 a 1998/99 (luxhist.html: a base dos jogos até 1998/99, com os W.O. pelas notas "NB:" e os placares dados "0a3"), as páginas de temporada (lux1910.html a lux1916.html: as rodadas datadas dos primeiros anos, e os jogos conhecidos de 1909/10; lux97.html a lux2026.html: as rodadas, com a data desde 1996/97, os autores dos gols de alguns anos e as tabelas), a lista de campeões (luxchamp.html) e os desempates, o mata-mata de 1914/15 e a Coupe de la Libération de 1944/45 (luxhist.html);
- Wikipédia (en): a matriz de resultados (a 2ª fonte do placar até 1998/99, a base dos jogos de 1999/2000 a 2025/26), as tabelas (ordem oficial, ajustes, notas, os pontos de partida das fases finais de 1987/88 a 1993/94) e as chaves ({{OneLegResult}}) das finais e dos mata-matas;
- ogol (zerozero: "liga-luxemburguesa"): data, hora, rodada e o código dos jogos desde 2006/07, casados pelo par e pelo placar; calendários em `data/cache/ogol-lux-1/`; a 2019/20 e a 2026/27, para saber quem caiu em 2018/19 e em 2025/26.

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar da base diferente da outra fonte: fica o que fecha melhor com as tabelas da fase; no empate, o das mais fontes; a base incompleta ganha os jogos que faltam pela outra fonte quando eles cabem na tabela. Até 1998/99 a base é a matriz da RSSSF e a matriz da Wikipédia é a 2ª fonte; desde 1999/2000 a base é a matriz da Wikipédia, e o mando das rodadas da RSSSF vale sobre o dela. W.O.: `resultado_especial` "awd", com o placar do pacote (3-0 quando não houve jogo) e os gols de campo que as tabelas contam (as notas da RSSSF: "goal records unchanged", "awarded 0-0 win"). Os clubes que desistiram ou foram excluídos com os resultados anulados (1909/10, 1910/11, 1911/12, 1913/14) ficam fora das tabelas e do pacote, como na tabela oficial. Vitória sem placar conhecido ("bt" na RSSSF, 1909/10): `resultado_especial` "vit_m"/"vit_v", sem os gols. De 1987/88 a 1993/94 o grupo do título começa com a metade dos pontos da 1ª fase (sem arredondar), e os grupos de rebaixamento, com clubes da 2ª divisão, ficam fora do pacote como as barragens (como no geo-1): a classificação da 1ª divisão traz o grupo do título e depois os outros pela 1ª fase, com os números só da 1ª fase; com meio ponto, pontos e ajuste_pontos ficam vazios, com o valor na observação. De 1999/2000 a 2005/06 os grupos acumulam os jogos e os pontos da 1ª fase. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18); até 1914/15 as fontes não dão rebaixamento em campo: em 1910/11 o Racing saiu antes do início em protesto e voltou em 1911/12 (RSSSF, lux1911.html e lux1912.html); depois de 1912/13 (sem campeonato), os clubes escolheram a divisão em que jogariam em 1913/14 (RSSSF, lux1914.html: "clubs were free to register for the division in which they wished to compete"); em 1914/15 a liga foi em séries regionais por causa da guerra (lux1915.html). Quem saiu da liga nesses anos não caiu em campo. Pontos: 2 por vitória até 1994/95, 3 desde 1995/96. Os desempates depois da tabela entre clubes da 1ª divisão ficam na fase "Desempate", fora dos números da liga; 1914/15 e 1944/45, em mata-mata, têm a classificação do mata-mata (o campeão, o vice, depois a fase alcançada; D-02).

**Formatos:** pontos corridos quase sempre (4 a 16 clubes). Cinco séries e o mata-mata do título em 1914/15; a Coupe de la Libération em 1944/45; 1ª fase e grupo do título de 1987/88 a 1993/94 (os grupos de rebaixamento, com a 2ª divisão, ficam fora); 1ª fase, grupo do título e grupos de rebaixamento de 1999/2000 a 2005/06.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 134 tabelas, confronto direto em 5, média de gols em 2).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1909/10 | 6 | 21 | 96 | 0 | 1 / 0 | Racing Club Luxembourg | — |
| 1910/11 | 4 | 13 | 44 | 0 | 2 / 1 | Sporting Club Luxembourg | — |
| 1911/12 | 4 | 13 | 80 | 0 | 1 / 1 | US Hollerich Bonnevoie | — |
| 1913/14 | 6 | 29 | 202 | 0 | 1 / 0 | US Hollerich Bonnevoie | — |
| 1914/15 | 11 | 18 | 91 | 0 | 25 / 1 | US Hollerich Bonnevoie | — |
| 1915/16 | 6 | 30 | 144 | 0 | 1 / 1 | US Hollerich Bonnevoie | — |
| 1916/17 | 6 | 30 | 129 | 0 | 2 / 0 | US Hollerich Bonnevoie | — |
| 1917/18 | 6 | 30 | 136 | 0 | 2 / 0 | Fola Esch | — |
| 1918/19 | 6 | 30 | 106 | 0 | 2 / 0 | Sporting Club Luxembourg | — |
| 1919/20 | 6 | 30 | 135 | 0 | 2 / 0 | Fola Esch | — |
| 1920/21 | 8 | 56 | 250 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1921/22 | 8 | 56 | 271 | 0 | 0 / 2 | Fola Esch | — |
| 1922/23 | 8 | 56 | 260 | 0 | 2 / 0 | Red Boys Differdange | — |
| 1923/24 | 8 | 56 | 224 | 0 | 2 / 0 | Fola Esch | — |
| 1924/25 | 8 | 56 | 236 | 0 | 2 / 0 | Spora Luxembourg | — |
| 1925/26 | 8 | 56 | 241 | 0 | 2 / 0 | Red Boys Differdange | — |
| 1926/27 | 8 | 56 | 264 | 0 | 2 / 0 | Union Luxembourg | — |
| 1927/28 | 8 | 56 | 277 | 0 | 2 / 0 | Spora Luxembourg | — |
| 1928/29 | 8 | 56 | 229 | 0 | 2 / 0 | Spora Luxembourg | — |
| 1929/30 | 8 | 56 | 229 | 0 | 2 / 0 | Fola Esch | — |
| 1930/31 | 8 | 57 | 255 | 0 | 2 / 0 | Red Boys Differdange | — |
| 1931/32 | 8 | 58 | 259 | 0 | 2 / 0 | Red Boys Differdange | — |
| 1932/33 | 8 | 56 | 222 | 0 | 2 / 0 | Red Boys Differdange | — |
| 1933/34 | 8 | 56 | 217 | 0 | 2 / 0 | Spora Luxembourg | — |
| 1934/35 | 8 | 56 | 230 | 0 | 2 / 0 | Spora Luxembourg | — |
| 1935/36 | 10 | 90 | 447 | 0 | 2 / 0 | Spora Luxembourg | — |
| 1936/37 | 10 | 96 | 449 | 0 | 8 / 0 | Jeunesse Esch | — |
| 1937/38 | 10 | 90 | 370 | 0 | 2 / 0 | Spora Luxembourg | — |
| 1938/39 | 10 | 90 | 460 | 0 | 2 / 0 | Stade Dudelange | — |
| 1939/40 | 10 | 90 | 470 | 0 | 2 / 0 | Stade Dudelange | — |
| 1944/45 | 9 | 11 | 62 | 0 | 6 / 0 | Stade Dudelange | — |
| 1945/46 | 10 | 90 | 368 | 0 | 2 / 0 | Stade Dudelange | — |
| 1946/47 | 12 | 132 | 515 | 0 | 2 / 0 | Stade Dudelange | — |
| 1947/48 | 12 | 132 | 543 | 0 | 2 / 0 | Stade Dudelange | — |
| 1948/49 | 12 | 133 | 514 | 0 | 2 / 0 | Spora Luxembourg | — |
| 1949/50 | 12 | 132 | 462 | 0 | 2 / 0 | Stade Dudelange | — |
| 1950/51 | 12 | 132 | 532 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1951/52 | 10 | 90 | 327 | 0 | 2 / 0 | Schifflange 95 | — |
| 1952/53 | 12 | 133 | 479 | 0 | 2 / 0 | Progrès Niederkorn | — |
| 1953/54 | 12 | 132 | 475 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1954/55 | 12 | 132 | 509 | 0 | 2 / 0 | Stade Dudelange | — |
| 1955/56 | 12 | 132 | 543 | 0 | 2 / 0 | Spora Luxembourg | — |
| 1956/57 | 12 | 132 | 529 | 0 | 2 / 0 | Stade Dudelange | — |
| 1957/58 | 12 | 132 | 487 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1958/59 | 12 | 132 | 450 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1959/60 | 12 | 132 | 434 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1960/61 | 12 | 133 | 456 | 0 | 2 / 0 | Spora Luxembourg | — |
| 1961/62 | 12 | 134 | 513 | 0 | 2 / 0 | Union Luxembourg | — |
| 1962/63 | 12 | 132 | 493 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1963/64 | 12 | 132 | 483 | 0 | 2 / 0 | Aris Bonnevoie | — |
| 1964/65 | 12 | 132 | 415 | 0 | 2 / 0 | Stade Dudelange | — |
| 1965/66 | 12 | 132 | 514 | 0 | 2 / 0 | Aris Bonnevoie | — |
| 1966/67 | 12 | 132 | 481 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1967/68 | 12 | 132 | 459 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1968/69 | 12 | 132 | 456 | 0 | 2 / 0 | Avenir Beggen | — |
| 1969/70 | 12 | 132 | 479 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1970/71 | 12 | 132 | 476 | 0 | 2 / 0 | Union Luxembourg | — |
| 1971/72 | 12 | 132 | 451 | 0 | 2 / 0 | Aris Bonnevoie | — |
| 1972/73 | 12 | 132 | 496 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1973/74 | 12 | 132 | 462 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1974/75 | 12 | 132 | 443 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1975/76 | 12 | 132 | 389 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1976/77 | 12 | 132 | 432 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1977/78 | 12 | 132 | 474 | 0 | 2 / 0 | Progrès Niederkorn | — |
| 1978/79 | 12 | 132 | 437 | 0 | 2 / 0 | Red Boys Differdange | — |
| 1979/80 | 12 | 132 | 414 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1980/81 | 12 | 132 | 429 | 0 | 2 / 0 | Progrès Niederkorn | — |
| 1981/82 | 12 | 132 | 415 | 0 | 2 / 0 | Avenir Beggen | — |
| 1982/83 | 12 | 132 | 418 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1983/84 | 12 | 132 | 449 | 0 | 2 / 0 | Avenir Beggen | — |
| 1984/85 | 12 | 132 | 461 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1985/86 | 12 | 132 | 473 | 0 | 2 / 0 | Avenir Beggen | — |
| 1986/87 | 12 | 132 | 453 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1987/88 | 12 | 144 | 471 | 0 | 3 / 1 | Jeunesse Esch | — |
| 1988/89 | 10 | 120 | 376 | 0 | 4 / 0 | Spora Luxembourg | — |
| 1989/90 | 10 | 120 | 367 | 0 | 4 / 0 | Union Luxembourg | — |
| 1990/91 | 10 | 120 | 374 | 0 | 4 / 0 | Union Luxembourg | — |
| 1991/92 | 10 | 120 | 369 | 0 | 4 / 0 | Union Luxembourg | — |
| 1992/93 | 10 | 120 | 391 | 0 | 4 / 0 | Avenir Beggen | — |
| 1993/94 | 10 | 120 | 370 | 0 | 3 / 1 | Avenir Beggen | — |
| 1994/95 | 12 | 132 | 476 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1995/96 | 12 | 132 | 422 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1996/97 | 12 | 132 | 441 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1997/98 | 12 | 132 | 494 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1998/99 | 12 | 132 | 461 | 0 | 2 / 0 | Jeunesse Esch | — |
| 1999/00 | 12 | 168 | 528 | 0 | 8 / 0 | F91 Dudelange | — |
| 2000/01 | 12 | 168 | 558 | 0 | 8 / 0 | F91 Dudelange | — |
| 2001/02 | 12 | 168 | 560 | 0 | 4 / 4 | F91 Dudelange | — |
| 2002/03 | 12 | 168 | 618 | 0 | 8 / 0 | Grevenmacher | — |
| 2003/04 | 12 | 168 | 551 | 0 | 8 / 0 | Jeunesse Esch | — |
| 2004/05 | 12 | 168 | 558 | 548 | 8 / 0 | F91 Dudelange | — |
| 2005/06 | 12 | 168 | 551 | 427 | 4 / 1 | F91 Dudelange | — |
| 2006/07 | 14 | 182 | 587 | 551 | 1 / 1 | F91 Dudelange | — |
| 2007/08 | 14 | 182 | 576 | 557 | 2 / 0 | F91 Dudelange | — |
| 2008/09 | 14 | 182 | 582 | 535 | 2 / 0 | F91 Dudelange | — |
| 2009/10 | 14 | 182 | 555 | 102 | 1 / 1 | Jeunesse Esch | — |
| 2010/11 | 14 | 182 | 611 | 0 | 1 / 1 | F91 Dudelange | — |
| 2011/12 | 14 | 182 | 592 | 0 | 2 / 0 | F91 Dudelange | — |
| 2012/13 | 14 | 182 | 612 | 0 | 1 / 1 | Fola Esch | — |
| 2013/14 | 14 | 182 | 521 | 0 | 1 / 1 | F91 Dudelange | — |
| 2014/15 | 14 | 182 | 544 | 0 | 2 / 0 | Fola Esch | — |
| 2015/16 | 14 | 182 | 607 | 0 | 2 / 0 | F91 Dudelange | — |
| 2016/17 | 14 | 182 | 604 | 0 | 2 / 0 | F91 Dudelange | — |
| 2017/18 | 14 | 182 | 633 | 0 | 2 / 0 | F91 Dudelange | — |
| 2018/19 | 14 | 182 | 592 | 0 | 2 / 0 | F91 Dudelange | — |
| 2020/21 | 16 | 240 | 739 | 0 | 2 / 0 | Fola Esch | — |
| 2021/22 | 16 | 240 | 770 | 0 | 2 / 0 | F91 Dudelange | — |
| 2022/23 | 16 | 240 | 802 | 0 | 2 / 0 | Swift Hesperange | — |
| 2023/24 | 16 | 240 | 750 | 0 | 2 / 0 | Differdange 03 | — |
| 2024/25 | 16 | 240 | 717 | 0 | 2 / 0 | Differdange 03 | — |
| 2025/26 | 16 | 240 | 685 | 0 | 2 / 0 | Atert Bissen | — |

## Conferência e ocorrências, temporada a temporada

### 1909/10

- o artigo da Wikipédia só tem os nomes dos clubes, sem os números: a tabela oficial é a da RSSSF (luxhist.html)
- 21 jogos conhecidos entre os 6 que terminaram, pelas rodadas da RSSSF (lux1910.html, com as datas; a rodada só nas 7 primeiras): decisão do Guilherme, 24/12/2026. Ficam de fora 10 jogos dos que desistiram (Sporting, Chiers e Sparta; os resultados deles foram anulados, como em 1910/11) e as linhas sem jogo entre os que terminaram: 7 adiamentos ("ppd"; o jogo remarcado, quando houve, está na data nova), 1 jogo abandonado e anulado ("abd": Rumelange x Jeunesse de la Frontière, 19/12/1909), 1 jogo não disputado ("n/p"), 5 jogos sem resultado conhecido ("-")
- os 21 jogos conhecidos não fecham com a tabela final da RSSSF (26 jogos, "based on available data", sem os gols): fecham Racing Club Luxembourg e US Hollerich Bonnevoie; faltam jogos de Jeunesse Esch (6 de 9), Jeunesse Echternach (5 de 7), Rumelange (6 de 9), The National Esch (5 de 7). A classificação fica com a tabela publicada; a Wikipédia lista os 9 inscritos sem os números (o Sporting, o Chiers e o Gallia/Sparta desistiram, com os resultados anulados)
- chaves da Wikipédia ({{OneLegResult}}): 1 jogos iguais aos do pacote, 0 diferentes
- não estão na temporada seguinte, sem queda em campo (Racing Club Luxembourg, Jeunesse Esch, Jeunesse Echternach, Rumelange, The National Esch): até 1914/15 as fontes não dão rebaixamento (ver as regras no começo)

### 1910/11

- 3 jogos da matriz da RSSSF de clubes com os resultados anulados, fora do pacote: o Jeunesse Echternach desistiu durante a temporada, e os resultados dele foram anulados (RSSSF, luxhist.html: "Jeunesse Echternach withdrew, all results annulled")
- matriz de resultados da Wikipédia (2ª fonte do placar): 12 de 12 jogos da base com par nela
- 3 jogos da RSSSF anulados e refeitos ("annulled" na página): fica o jogo refeito
- jogo da RSSSF sem par na matriz da RSSSF: Sporting Club Luxembourg 3-3 US Hollerich Bonnevoie (rodada 7, 1910-11-27)
- RSSSF rodada a rodada (lux1911.html): 7 de 12 jogos da base com par nela (a data e a rodada, quando ela dá)
- placar diferente — Sporting Club Luxembourg x Red Boys Differdange (1910-10-30): matriz da RSSSF 1-1, Wikipédia 3-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Sporting Club Luxembourg x US Hollerich Bonnevoie (1911-02-05): matriz da RSSSF 2-1, Wikipédia 3-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Sporting Club Luxembourg x Mansfeldia Clausen (sem data): matriz da RSSSF 3-0, Wikipédia 4-0 (fica a matriz, que fecha igual com as tabelas)
- placar diferente — Red Boys Differdange x Sporting Club Luxembourg (sem data): matriz da RSSSF 0-2, Wikipédia 2-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Red Boys Differdange x US Hollerich Bonnevoie (sem data): matriz da RSSSF 2-1, Wikipédia 1-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Red Boys Differdange x Mansfeldia Clausen (sem data): matriz da RSSSF 4-0, Wikipédia 2-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — US Hollerich Bonnevoie x Sporting Club Luxembourg (1910-10-23): matriz da RSSSF 4-2, Wikipédia 2-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — US Hollerich Bonnevoie x Red Boys Differdange (sem data): matriz da RSSSF 0-3, RSSSF 2-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — US Hollerich Bonnevoie x Red Boys Differdange (sem data): matriz da RSSSF 0-3, Wikipédia 1-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — US Hollerich Bonnevoie x Mansfeldia Clausen (sem data): matriz da RSSSF 2-1, Wikipédia 3-0 (fica a matriz, que fecha igual com as tabelas)
- placar diferente — Mansfeldia Clausen x Sporting Club Luxembourg (sem data): matriz da RSSSF 0-8, Wikipédia 0-2 (fica a matriz, que fecha melhor com as tabelas)
- 8 jogos sem par datado no ogol ou na RSSSF: ficam sem data (ex.: Sporting Club Luxembourg x Mansfeldia Clausen 3-0, Liga)
- 1 jogo(s) depois da tabela (fora dos números da liga): Sporting Club Luxembourg 3-0 Red Boys Differdange (1911-04-09)
- chaves da Wikipédia ({{OneLegResult}}): 1 jogos iguais aos do pacote, 0 diferentes
- tabela da Wikipédia x jogos — US Hollerich Bonnevoie tabela [6, 2, 2, 2, 10, 7, 6] jogos [6, 3, 0, 3, 10, 7, 6] (a tabela da RSSSF fecha com os jogos)
- não estão na temporada seguinte, sem queda em campo (Red Boys Differdange, Mansfeldia Clausen): até 1914/15 as fontes não dão rebaixamento (ver as regras no começo)

### 1911/12

- 5 jogos da matriz da RSSSF de clubes com os resultados anulados, fora do pacote: o SC Differdange foi excluído durante a temporada, e os resultados dele foram anulados (RSSSF, luxhist.html: "SC Differdange excluded and all results annulled")
- matriz de resultados da Wikipédia (2ª fonte do placar): 12 de 12 jogos da base com par nela
- 4 jogos da RSSSF anulados e refeitos ("annulled" na página): fica o jogo refeito
- RSSSF rodada a rodada (lux1912.html): 11 de 12 jogos da base com par nela (a data e a rodada, quando ela dá)
- placar diferente — US Hollerich Bonnevoie x Sporting Club Luxembourg (sem data): matriz da RSSSF 0-3, Wikipédia 1-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — US Hollerich Bonnevoie x Racing Club Luxembourg (sem data): matriz da RSSSF 3-2, Wikipédia 4-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — US Hollerich Bonnevoie x Daring Club Eich (1911-11-19): matriz da RSSSF 8-0, Wikipédia 9-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Sporting Club Luxembourg x US Hollerich Bonnevoie (1911-12-17): matriz da RSSSF 0-2, Wikipédia 3-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Sporting Club Luxembourg x Racing Club Luxembourg (1911-11-19): matriz da RSSSF 3-3, Wikipédia 2-2 (fica a matriz, que fecha igual com as tabelas)
- placar diferente — Sporting Club Luxembourg x Daring Club Eich (1911-12-10): matriz da RSSSF 14-0, Wikipédia 12-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Racing Club Luxembourg x US Hollerich Bonnevoie (1911-11-26): matriz da RSSSF 5-2, Wikipédia 1-3 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Racing Club Luxembourg x Sporting Club Luxembourg (sem data): matriz da RSSSF 1-5, Wikipédia 3-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Racing Club Luxembourg x Daring Club Eich (1912-01-28): matriz da RSSSF 2-0, Wikipédia 9-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Daring Club Eich x US Hollerich Bonnevoie (sem data): matriz da RSSSF 2-5, Wikipédia 2-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Daring Club Eich x Sporting Club Luxembourg (1912-02-04): matriz da RSSSF 3-3, Wikipédia 1-5 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Daring Club Eich x Racing Club Luxembourg (1911-12-03): matriz da RSSSF 0-11, Wikipédia 1-6 (fica a matriz, que fecha melhor com as tabelas)
- 4 jogos sem par datado no ogol ou na RSSSF: ficam sem data (ex.: US Hollerich Bonnevoie x Sporting Club Luxembourg 0-3, Liga)
- 1 jogo(s) depois da tabela (fora dos números da liga): US Hollerich Bonnevoie 3-0 Sporting Club Luxembourg (1912-06-16)
- tabela da Wikipédia x jogos — US Hollerich Bonnevoie tabela [6, 3, 2, 1, 21, 10, 8] jogos [6, 4, 0, 2, 21, 10, 8] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Sporting Club Luxembourg tabela [6, 3, 2, 1, 24, 9, 8] jogos [6, 3, 2, 1, 26, 10, 8] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Racing Club Luxembourg tabela [6, 3, 1, 2, 23, 11, 7] jogos [6, 3, 1, 2, 24, 13, 7] (a tabela da RSSSF fecha com os jogos)
- não estão na temporada seguinte, sem queda em campo (Daring Club Eich): até 1914/15 as fontes não dão rebaixamento (ver as regras no começo)

### 1913/14

- 24 jogos da matriz da RSSSF de clubes com os resultados anulados, fora do pacote: o Stade Dudelange e o S.Vg. Esch foram excluídos durante a temporada; a tabela oficial (a 2ª da RSSSF, "probably should read as follows") não tem os jogos deles, como nas temporadas de antes (RSSSF, luxhist.html e lux1914.html; os jornais deram W.O. nos jogos que faltavam)
- o artigo da Wikipédia só tem os nomes dos clubes, sem os números: a tabela oficial é a da RSSSF (luxhist.html)
- o artigo da Wikipédia não tem a matriz de resultados: os jogos só pela base da RSSSF
- 2 jogos da RSSSF anulados e refeitos ("annulled" na página): fica o jogo refeito
- 6 jogos da RSSSF de clubes com os resultados anulados, fora do pacote
- RSSSF rodada a rodada (lux1914.html): 27 de 29 jogos da base com par nela (a data e a rodada, quando ela dá)
- 4 jogos sem par datado no ogol ou na RSSSF: ficam sem data (ex.: US Hollerich Bonnevoie x Pétange 3-0, Liga)

### 1914/15

- o artigo da Wikipédia não tem a matriz de resultados: os jogos só pela base da RSSSF
- o Sporting Club ganhou a série 1, o jogo com o Young Boys (4-2) e a final de 30/05 com o Jeunesse (2-1), mas o protesto do US Hollerich foi aceito em 20/06/1915: o 3-2 do Sporting sobre o Hollerich virou W.O., e os jogos do Sporting no mata-mata foram anulados e refeitos com o Hollerich (RSSSF, luxhist.html e lux1915.html); a Wikipédia ainda dá o título ao Sporting
- chave da Wikipédia com o jogo anulado: Sporting Club Luxembourg 4-2 Young Boys Diekirch (anulado depois do protesto do US Hollerich)
- chave da Wikipédia com o jogo anulado: Sporting Club Luxembourg 2-1 Jeunesse Esch (a final de 30/05, anulada depois do protesto do US Hollerich)
- chaves da Wikipédia ({{OneLegResult}}): 16 jogos iguais aos do pacote, 0 diferentes
- tabela (Primeira fase · A) da Wikipédia x jogos — Sporting Club Luxembourg tabela [4, 1, 2, 1, 10, 8, 4] jogos [4, 1, 1, 2, 10, 8, 3] (a tabela da RSSSF fecha com os jogos)
- tabela (Primeira fase · A) da Wikipédia x jogos — Racing Club Luxembourg tabela [4, 0, 1, 3, 3, 8, 1] jogos [4, 1, 0, 3, 3, 8, 2] (a tabela da RSSSF fecha com os jogos)
- não estão na temporada seguinte, sem queda em campo (Young Boys Diekirch, Pétange, Red Boys Differdange, US Dudelange, SC Echternach): até 1914/15 as fontes não dão rebaixamento (ver as regras no começo)

### 1915/16

- 14 jogo(s) que a Wikipédia dá na outra casa, com o mesmo resultado; fica o mando da matriz da RSSSF (ex.: Sporting Club Luxembourg x Fola Esch (2-2); Fola Esch x Sporting Club Luxembourg (1-5); Fola Esch x Stade Dudelange (8-3))
- matriz de resultados da Wikipédia (2ª fonte do placar): 30 de 30 jogos da base com par nela
- 1 jogos da RSSSF anulados e refeitos ("annulled" na página): fica o jogo refeito
- RSSSF rodada a rodada (lux1916.html): 28 de 30 jogos da base com par nela (a data e a rodada, quando ela dá)
- placar diferente — US Hollerich Bonnevoie x Fola Esch (sem data): matriz da RSSSF 3-0, Wikipédia 3-1 (fica a matriz, que fecha igual com as tabelas)
- placar diferente — Sporting Club Luxembourg x Jeunesse Esch (sem data): matriz da RSSSF 0-3, Wikipédia 2-0 (fica a matriz, que fecha igual com as tabelas)
- placar diferente — Fola Esch x Racing Club Luxembourg (1915-11-21): matriz da RSSSF 1-7, Wikipédia 1-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Racing Club Luxembourg x Fola Esch (1915-10-03): matriz da RSSSF 1-3, Wikipédia 3-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Racing Club Luxembourg x Stade Dudelange (1915-11-28): matriz da RSSSF 5-1, Wikipédia 8-3 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Jeunesse Esch x US Hollerich Bonnevoie (1915-11-21): matriz da RSSSF 2-5, Wikipédia 1-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Jeunesse Esch x Racing Club Luxembourg (1915-09-19): matriz da RSSSF 1-2, Wikipédia 2-3 (fica a matriz, que fecha melhor com as tabelas)
- 2 jogos sem par datado no ogol ou na RSSSF: ficam sem data (ex.: US Hollerich Bonnevoie x Fola Esch 3-0, Liga)
- tabela da Wikipédia x jogos — Sporting Club Luxembourg tabela [10, 6, 2, 2, 23, 16, 14] jogos [10, 5, 2, 3, 21, 16, 12] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Fola Esch tabela [10, 3, 4, 3, 28, 23, 10] jogos [10, 4, 3, 3, 29, 24, 11] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Racing Club Luxembourg tabela [10, 4, 2, 4, 23, 19, 10] jogos [10, 4, 1, 5, 23, 18, 9] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Jeunesse Esch tabela [10, 2, 1, 7, 16, 35, 5] jogos [10, 3, 1, 6, 16, 35, 7] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Stade Dudelange tabela [10, 2, 1, 7, 16, 35, 5] jogos [10, 2, 1, 7, 14, 32, 5] (a tabela da RSSSF fecha com os jogos)

### 1916/17

- matriz de resultados da Wikipédia (2ª fonte do placar): 29 de 30 jogos da base com par nela

### 1917/18

- matriz de resultados da Wikipédia (2ª fonte do placar): 30 de 30 jogos da base com par nela

### 1918/19

- matriz de resultados da Wikipédia (2ª fonte do placar): 30 de 30 jogos da base com par nela

### 1919/20

- matriz de resultados da Wikipédia (2ª fonte do placar): 30 de 30 jogos da base com par nela

### 1920/21

- matriz de resultados da Wikipédia (2ª fonte do placar): 56 de 56 jogos da base com par nela

### 1921/22

- matriz de resultados da Wikipédia (2ª fonte do placar): 56 de 56 jogos da base com par nela
- tabela da Wikipédia x jogos — Red Boys Differdange tabela [14, 6, 1, 7, 31, 28, 13] jogos [14, 6, 1, 7, 31, 30, 13]
- tabela da Wikipédia x jogos — Tricolore Muhlenweg tabela [14, 2, 1, 11, 17, 65, 5] jogos [14, 2, 1, 11, 17, 63, 5]
- tabela da RSSSF x jogos — Red Boys Differdange tabela [14, 6, 1, 7, 31, 28, 13] jogos [14, 6, 1, 7, 31, 30, 13]
- tabela da RSSSF x jogos — Tricolore Muhlenweg tabela [14, 2, 1, 11, 17, 65, 5] jogos [14, 2, 1, 11, 17, 63, 5]

### 1922/23

- matriz de resultados da Wikipédia (2ª fonte do placar): 56 de 56 jogos da base com par nela

### 1923/24

- matriz de resultados da Wikipédia (2ª fonte do placar): 56 de 56 jogos da base com par nela

### 1924/25

- matriz de resultados da Wikipédia (2ª fonte do placar): 56 de 56 jogos da base com par nela
- campeão pela federação: as tabelas da RSSSF e da Wikipédia dão o Stade Dudelange em 1º, empatado com o Spora em 21 pontos e com o saldo melhor, mas o livro da federação dá 20 pontos ao Stade (RSSSF, luxhist.html: "The book of the federation shows Stade Dudelange 20 PTS"), e a lista de campeões da RSSSF e a Wikipédia ("result2=C") dão o título ao Spora; a classificação põe o Spora em 1º e o Stade em 2º, com os números dos jogos

### 1925/26

- matriz de resultados da Wikipédia (2ª fonte do placar): 56 de 56 jogos da base com par nela

### 1926/27

- matriz de resultados da Wikipédia (2ª fonte do placar): 56 de 56 jogos da base com par nela

### 1927/28

- matriz de resultados da Wikipédia (2ª fonte do placar): 56 de 56 jogos da base com par nela

### 1928/29

- matriz de resultados da Wikipédia (2ª fonte do placar): 56 de 56 jogos da base com par nela

### 1929/30

- matriz de resultados da Wikipédia (2ª fonte do placar): 56 de 56 jogos da base com par nela

### 1930/31

- matriz de resultados da Wikipédia (2ª fonte do placar): 56 de 56 jogos da base com par nela
- 1 jogo(s) depois da tabela (fora dos números da liga): Schifflange 95 2-0 Stade Dudelange

### 1931/32

- matriz de resultados da Wikipédia (2ª fonte do placar): 56 de 56 jogos da base com par nela
- 2 jogo(s) depois da tabela (fora dos números da liga): Red Boys Differdange 4-1 Progrès Niederkorn; Fola Esch 5-1 US Dudelange

### 1932/33

- matriz de resultados da Wikipédia (2ª fonte do placar): 56 de 56 jogos da base com par nela

### 1933/34

- matriz de resultados da Wikipédia (2ª fonte do placar): 56 de 56 jogos da base com par nela

### 1934/35

- matriz de resultados da Wikipédia (2ª fonte do placar): 56 de 56 jogos da base com par nela

### 1935/36

- matriz de resultados da Wikipédia (2ª fonte do placar): 90 de 90 jogos da base com par nela

### 1936/37

- matriz de resultados da Wikipédia (2ª fonte do placar): 90 de 90 jogos da base com par nela
- 6 jogo(s) depois da tabela (fora dos números da liga): Progrès Niederkorn 0-1 US Dudelange; Jeunesse Esch 0-3 Progrès Niederkorn; US Dudelange 0-4 Jeunesse Esch; Jeunesse Esch 4-2 Progrès Niederkorn; US Dudelange 0-5 Jeunesse Esch; Progrès Niederkorn 2-1 US Dudelange
- chaves da Wikipédia ({{OneLegResult}}): 6 jogos iguais aos do pacote, 0 diferentes
- a ordem oficial entre Progrès Niederkorn e US Dudelange (empatados) é a do desempate depois da tabela; o critério calculado (confronto) os inverte

### 1937/38

- matriz de resultados da Wikipédia (2ª fonte do placar): 90 de 90 jogos da base com par nela

### 1938/39

- matriz de resultados da Wikipédia (2ª fonte do placar): 90 de 90 jogos da base com par nela

### 1939/40

- matriz de resultados da Wikipédia (2ª fonte do placar): 90 de 90 jogos da base com par nela

### 1944/45

- chaves da Wikipédia ({{OneLegResult}}): 6 jogos iguais aos do pacote, 0 diferentes

### 1945/46

- matriz de resultados da Wikipédia (2ª fonte do placar): 90 de 90 jogos da base com par nela

### 1946/47

- rótulos da matriz da RSSSF corrigidos (US Dudelange e Progrès Niederkorn, 42 jogos): a matriz dá ao US Dudelange os jogos do Progrès e vice-versa: com os dois trocados, os números de cada um fecham com as tabelas da RSSSF e da Wikipédia (13 vitórias e 48-36 do US Dudelange, 7 e 39-47 do Progrès)
- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela
- placar diferente — Red Boys Differdange x Progrès Niederkorn (sem data): matriz da RSSSF 1-1, Wikipédia 4-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Red Boys Differdange x US Dudelange (sem data): matriz da RSSSF 4-1, Wikipédia 1-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Stade Dudelange x Progrès Niederkorn (sem data): matriz da RSSSF 2-0, Wikipédia 1-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Stade Dudelange x US Dudelange (sem data): matriz da RSSSF 1-0, Wikipédia 2-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Progrès Niederkorn x Red Boys Differdange (sem data): matriz da RSSSF 4-4, Wikipédia 1-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Progrès Niederkorn x Stade Dudelange (sem data): matriz da RSSSF 1-3, Wikipédia 0-4 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Progrès Niederkorn x Pétange (sem data): matriz da RSSSF 6-2, Wikipédia 5-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Progrès Niederkorn x Jeunesse Esch (sem data): matriz da RSSSF 1-0, Wikipédia 2-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Progrès Niederkorn x Spora Luxembourg (sem data): matriz da RSSSF 0-0, Wikipédia 3-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Progrès Niederkorn x US Dudelange (sem data): matriz da RSSSF 4-1, Wikipédia 6-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Progrès Niederkorn x Chiers Rodange (sem data): matriz da RSSSF 4-1, Wikipédia 3-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Progrès Niederkorn x Schifflange 95 (sem data): matriz da RSSSF 1-1, Wikipédia 6-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Progrès Niederkorn x Racing Rodange (sem data): matriz da RSSSF 1-1, Wikipédia 1-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Progrès Niederkorn x Union Luxembourg (sem data): matriz da RSSSF 2-1, Wikipédia 2-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Pétange x Progrès Niederkorn (sem data): matriz da RSSSF 0-2, Wikipédia 0-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Pétange x US Dudelange (sem data): matriz da RSSSF 0-1, Wikipédia 0-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Jeunesse Esch x Progrès Niederkorn (sem data): matriz da RSSSF 0-0, Wikipédia 3-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Jeunesse Esch x US Dudelange (sem data): matriz da RSSSF 3-1, Wikipédia 0-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Spora Luxembourg x Progrès Niederkorn (sem data): matriz da RSSSF 0-2, Wikipédia 4-4 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Spora Luxembourg x US Dudelange (sem data): matriz da RSSSF 4-4, Wikipédia 0-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — US Dudelange x Red Boys Differdange (sem data): matriz da RSSSF 1-0, Wikipédia 4-4 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — US Dudelange x Stade Dudelange (sem data): matriz da RSSSF 0-4, Wikipédia 1-3 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — US Dudelange x Progrès Niederkorn (sem data): matriz da RSSSF 6-2, Wikipédia 4-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — US Dudelange x Pétange (sem data): matriz da RSSSF 5-1, Wikipédia 6-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — US Dudelange x Jeunesse Esch (sem data): matriz da RSSSF 2-1, Wikipédia 1-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — US Dudelange x Spora Luxembourg (sem data): matriz da RSSSF 3-2, Wikipédia 0-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — US Dudelange x Chiers Rodange (sem data): matriz da RSSSF 3-1, Wikipédia 4-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — US Dudelange x Schifflange 95 (sem data): matriz da RSSSF 6-1, Wikipédia 1-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — US Dudelange x Racing Rodange (sem data): matriz da RSSSF 1-0, Wikipédia 1-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — US Dudelange x Union Luxembourg (sem data): matriz da RSSSF 2-0, Wikipédia 2-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Chiers Rodange x Progrès Niederkorn (sem data): matriz da RSSSF 2-2, Wikipédia 0-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Chiers Rodange x US Dudelange (sem data): matriz da RSSSF 0-2, Wikipédia 2-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Schifflange 95 x Progrès Niederkorn (sem data): matriz da RSSSF 7-3, Wikipédia 3-3 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Schifflange 95 x US Dudelange (sem data): matriz da RSSSF 3-3, Wikipédia 7-3 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Racing Rodange x Progrès Niederkorn (sem data): matriz da RSSSF 5-0, Wikipédia 1-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Racing Rodange x US Dudelange (sem data): matriz da RSSSF 1-2, Wikipédia 5-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Union Luxembourg x Progrès Niederkorn (sem data): matriz da RSSSF 6-1, Wikipédia 0-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Union Luxembourg x US Dudelange (sem data): matriz da RSSSF 0-2, Wikipédia 6-1 (fica a matriz, que fecha melhor com as tabelas)

### 1947/48

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1948/49

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela
- 1 jogo(s) depois da tabela (fora dos números da liga): Union 05 Kayl-Tétange 4-3 Oberkorn

### 1949/50

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Jeunesse Esch', 'Union Luxembourg'])

### 1950/51

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1951/52

- matriz de resultados da Wikipédia (2ª fonte do placar): 90 de 90 jogos da base com par nela
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Red Boys Differdange', 'Fola Esch'])

### 1952/53

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela
- 1 jogo(s) depois da tabela (fora dos números da liga): Union 05 Kayl-Tétange 3-2 Alliance Dudelange

### 1953/54

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1954/55

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1955/56

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1956/57

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Union Luxembourg', 'Alliance Dudelange'])

### 1957/58

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1958/59

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1959/60

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela
- Alliance Dudelange não está na temporada seguinte, mas não caiu: rebaixado pela federação por punição disciplinar, não pela tabela (RSSSF, luxhist.html: "Alliance Dudelange got relegated because of disciplinary measures of the Federation"): não é queda em campo (D-18)

### 1960/61

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela
- 1 jogo(s) depois da tabela (fora dos números da liga): Jeunesse Esch 0-1 Spora Luxembourg
- a ordem oficial entre Spora Luxembourg e Jeunesse Esch (empatados) é a do desempate depois da tabela; o critério calculado (saldo) os inverte

### 1961/62

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela
- 2 jogo(s) depois da tabela (fora dos números da liga): Fola Esch 2-2 Grevenmacher; Fola Esch 4-2 Grevenmacher

### 1962/63

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1963/64

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1964/65

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1965/66

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1966/67

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1967/68

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1968/69

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1969/70

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1970/71

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1971/72

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1972/73

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1973/74

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1974/75

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Red Star Merl-Belair', 'Spora Luxembourg'])

### 1975/76

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1976/77

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1977/78

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1978/79

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1979/80

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Stade Dudelange', 'Spora Luxembourg'])

### 1980/81

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela
- placar diferente — Avenir Beggen x Red Boys Differdange (sem data): matriz da RSSSF 4-0, Wikipédia 2-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Avenir Beggen x Jeunesse Esch (sem data): matriz da RSSSF 2-3, Wikipédia 3-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Avenir Beggen x Progrès Niederkorn (sem data): matriz da RSSSF 0-3, Wikipédia 1-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Stade Dudelange x Progrès Niederkorn (sem data): matriz da RSSSF 2-3, Wikipédia 0-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Alliance Äischdall x Alliance Dudelange (sem data): matriz da RSSSF 2-0, Wikipédia 2-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Alliance Dudelange x Avenir Beggen (sem data): matriz da RSSSF 1-1, Wikipédia 1-2 (fica a matriz, que fecha melhor com as tabelas)

### 1981/82

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1982/83

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1983/84

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela
- placar diferente — Avenir Beggen x Aris Bonnevoie (sem data): matriz da RSSSF 1-1, Wikipédia 1-0 (fica a matriz, que fecha melhor com as tabelas)

### 1984/85

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela
- placar diferente — Aris Bonnevoie x Avenir Beggen (sem data): matriz da RSSSF 1-2, Wikipédia 0-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Red Boys Differdange x Avenir Beggen (sem data): matriz da RSSSF 0-0, Wikipédia 2-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Red Boys Differdange x Aris Bonnevoie (sem data): matriz da RSSSF 2-0, Wikipédia 2-5 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Red Boys Differdange x Alliance Dudelange (sem data): matriz da RSSSF 6-1, Wikipédia 1-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Red Boys Differdange x Stade Dudelange (sem data): matriz da RSSSF 1-1, Wikipédia 0-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Red Boys Differdange x Alliance Äischdall (sem data): matriz da RSSSF 0-0, Wikipédia 2-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Red Boys Differdange x Spora Luxembourg (sem data): matriz da RSSSF 0-0, Wikipédia 1-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Red Boys Differdange x Union Luxembourg (sem data): matriz da RSSSF 2-5, Wikipédia 0-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Red Boys Differdange x Progrès Niederkorn (sem data): matriz da RSSSF 1-0, Wikipédia 0-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Red Boys Differdange x Wiltz 71 (sem data): matriz da RSSSF 4-2, Wikipédia 6-1 (fica a matriz, que fecha melhor com as tabelas)

### 1985/86

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1986/87

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela

### 1987/88

- a liga passou de 12 para 10 clubes em 1988/89: o Aris (3º do grupo de rebaixamento, "consolidated" na RSSSF) e o Jeunesse Wasserbillig (2º, "prom") ficaram na 2ª divisão (a RSSSF põe os dois na fase de rebaixamento de 1988/89 como clubes da Ehrenpromotion); pela regra (rebaixado = quem não está na seguinte), o Aris caiu
- matriz de resultados da Wikipédia (2ª fonte do placar): 156 de 156 jogos da base com par nela
- o grupo de rebaixamento com a 2ª divisão (12 jogos) fora do pacote, como as barragens com a 2ª divisão (decisão do Guilherme, 24/12/2026)
- tabela (Grupo do título) da Wikipédia x jogos — Union Luxembourg tabela [6, 3, 1, 2, 10, 6, 7] jogos [6, 3, 1, 2, 11, 7, 7] (a tabela da RSSSF fecha com os jogos)
- tabela (Grupo do título) da Wikipédia x jogos — Spora Luxembourg tabela [6, 0, 0, 6, 2, 16, 0] jogos [6, 0, 0, 6, 3, 17, 0] (a tabela da RSSSF fecha com os jogos)
- rebaixados (Alliance Dudelange, Aris Bonnevoie, Rumelange) diferentes da marca das tabelas (Alliance Dudelange, Rumelange)
- meio ponto na fase final (Union Luxembourg, Spora Luxembourg): pontos e ajuste_pontos vazios, com o valor na observação da linha (o banco só guarda pontos inteiros, como no chn-1)

### 1988/89

- matriz de resultados da Wikipédia (2ª fonte do placar): 180 de 180 jogos da base com par nela
- placar diferente — Progrès Niederkorn x Swift Hesperange (sem data): matriz da RSSSF 0-1, Wikipédia 1-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Fola Esch x Oberkorn (sem data): matriz da RSSSF 0-1, Wikipédia 0-2 (fica a matriz, que fecha melhor com as tabelas)
- os grupos de rebaixamento com a 2ª divisão (60 jogos) fora do pacote, como as barragens com a 2ª divisão (decisão do Guilherme, 24/12/2026)
- meio ponto na fase final (Jeunesse Esch, Red Boys Differdange, Grevenmacher): pontos e ajuste_pontos vazios, com o valor na observação da linha (o banco só guarda pontos inteiros, como no chn-1)

### 1989/90

- matriz de resultados da Wikipédia (2ª fonte do placar): 180 de 180 jogos da base com par nela
- os grupos de rebaixamento com a 2ª divisão (60 jogos) fora do pacote, como as barragens com a 2ª divisão (decisão do Guilherme, 24/12/2026)
- meio ponto na fase final (Union Luxembourg, Avenir Beggen, Jeunesse Esch, Grevenmacher): pontos e ajuste_pontos vazios, com o valor na observação da linha (o banco só guarda pontos inteiros, como no chn-1)

### 1990/91

- matriz de resultados da Wikipédia (2ª fonte do placar): 180 de 180 jogos da base com par nela
- placar diferente — Aris Bonnevoie x Progrès Niederkorn (sem data): matriz da RSSSF 0-1, Wikipédia 0-3 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Swift Hesperange x Aris Bonnevoie (sem data): matriz da RSSSF 4-0, Wikipédia 2-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Swift Hesperange x Fola Esch (sem data): matriz da RSSSF 2-1, Wikipédia 3-3 (fica a matriz, que fecha melhor com as tabelas)
- os grupos de rebaixamento com a 2ª divisão (60 jogos) fora do pacote, como as barragens com a 2ª divisão (decisão do Guilherme, 24/12/2026)
- meio ponto na fase final (Spora Luxembourg, Swift Hesperange): pontos e ajuste_pontos vazios, com o valor na observação da linha (o banco só guarda pontos inteiros, como no chn-1)

### 1991/92

- matriz de resultados da Wikipédia (2ª fonte do placar): 180 de 180 jogos da base com par nela
- placar diferente — Jeunesse Esch x Swift Hesperange (sem data): matriz da RSSSF 3-1, Wikipédia 6-0 (fica a matriz, que fecha melhor com as tabelas)
- os grupos de rebaixamento com a 2ª divisão (60 jogos) fora do pacote, como as barragens com a 2ª divisão (decisão do Guilherme, 24/12/2026)
- meio ponto na fase final (Spora Luxembourg, Aris Bonnevoie): pontos e ajuste_pontos vazios, com o valor na observação da linha (o banco só guarda pontos inteiros, como no chn-1)

### 1992/93

- tabela da fase Grupo de rebaixamento · A sem a matriz da RSSSF
- tabela da fase Grupo de rebaixamento · B sem a matriz da RSSSF
- matriz de resultados da Wikipédia (2ª fonte do placar): 120 de 120 jogos da base com par nela
- placar diferente — Avenir Beggen x Aris Bonnevoie (sem data): matriz da RSSSF 2-0, Wikipédia 3-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Avenir Beggen x F91 Dudelange (sem data): matriz da RSSSF 0-0, Wikipédia 1-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Avenir Beggen x Fola Esch (sem data): matriz da RSSSF 1-2, Wikipédia 0-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Avenir Beggen x Spora Luxembourg (sem data): matriz da RSSSF 3-0, Wikipédia 1-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Fola Esch x Grevenmacher (sem data): matriz da RSSSF 3-2, Wikipédia 2-3 (fica a matriz, que fecha melhor com as tabelas)
- os grupos de rebaixamento com a 2ª divisão (0 jogos) fora do pacote, como as barragens com a 2ª divisão (decisão do Guilherme, 24/12/2026)
- meio ponto na fase final (Avenir Beggen, Union Luxembourg, Grevenmacher, Fola Esch): pontos e ajuste_pontos vazios, com o valor na observação da linha (o banco só guarda pontos inteiros, como no chn-1)

### 1993/94

- matriz da RSSSF (Finalround): os rótulos das linhas estão deslocados de uma linha (o 1º é "Avenir Beggen" com o "***" na coluna do Aris, e o "CS Fola Esch/Alzette", que não jogou a fase final, aparece no lugar do Grevenmacher); ficam os clubes das colunas (o cabeçalho "Aris AvB Dud Grev Jeun UnL")
- tabela da fase Grupo de rebaixamento · A sem a matriz da RSSSF
- tabela da fase Grupo de rebaixamento · B sem a matriz da RSSSF
- matriz de resultados da Wikipédia (2ª fonte do placar): 120 de 120 jogos da base com par nela
- placar diferente — Spora Luxembourg x Fola Esch (sem data): matriz da RSSSF 1-0, Wikipédia 3-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Spora Luxembourg x Red Boys Differdange (sem data): matriz da RSSSF 3-0, Wikipédia 2-1 (fica a matriz, que fecha melhor com as tabelas)
- os grupos de rebaixamento com a 2ª divisão (0 jogos) fora do pacote, como as barragens com a 2ª divisão (decisão do Guilherme, 24/12/2026)
- tabela (Grupo do título) da Wikipédia x jogos — Avenir Beggen tabela [10, 7, 1, 2, 15, 5, 15] jogos [10, 7, 1, 2, 28, 12, 15] (a tabela da RSSSF fecha com os jogos)
- tabela (Grupo do título) da Wikipédia x jogos — Grevenmacher tabela [10, 5, 1, 4, 11, 9, 11] jogos [10, 5, 1, 4, 12, 13, 11] (a tabela da RSSSF fecha com os jogos)
- tabela (Grupo do título) da Wikipédia x jogos — Union Luxembourg tabela [10, 5, 2, 3, 12, 8, 12] jogos [10, 5, 2, 3, 12, 12, 12] (a tabela da RSSSF fecha com os jogos)
- tabela (Grupo do título) da Wikipédia x jogos — Jeunesse Esch tabela [10, 2, 2, 6, 6, 14, 6] jogos [10, 2, 2, 6, 13, 15, 6] (a tabela da RSSSF fecha com os jogos)
- tabela (Grupo do título) da Wikipédia x jogos — Aris Bonnevoie tabela [10, 4, 1, 5, 9, 11, 9] jogos [10, 4, 1, 5, 12, 17, 9] (a tabela da RSSSF fecha com os jogos)
- tabela (Grupo do título) da Wikipédia x jogos — F91 Dudelange tabela [10, 3, 1, 6, 7, 13, 7] jogos [10, 3, 1, 6, 14, 22, 7] (a tabela da RSSSF fecha com os jogos)
- meio ponto na fase final (Avenir Beggen, Aris Bonnevoie, F91 Dudelange): pontos e ajuste_pontos vazios, com o valor na observação da linha (o banco só guarda pontos inteiros, como no chn-1)

### 1994/95

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela
- placar diferente — Avenir Beggen x F91 Dudelange (sem data): matriz da RSSSF 3-3, Wikipédia 1-1 (fica a matriz, que fecha melhor com as tabelas)

### 1995/96

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela
- RSSSF rodada a rodada (lux96.html): 132 de 132 jogos da base com par nela (a data e a rodada, quando ela dá)

### 1996/97

- rótulos da matriz da RSSSF corrigidos (Aris Bonnevoie e Avenir Beggen, 42 jogos): a matriz dá ao Aris os jogos do Avenir e vice-versa (o Aris, último com 2 vitórias, aparece com as do Avenir): com os dois trocados, os números fecham com as tabelas e os placares, com as rodadas da RSSSF (lux97.html)
- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela
- RSSSF rodada a rodada (lux97.html): 132 de 132 jogos da base com par nela (a data e a rodada, quando ela dá)
- placar diferente — Avenir Beggen x Aris Bonnevoie (sem data): matriz da RSSSF 3-1, Wikipédia 0-4 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Avenir Beggen x F91 Dudelange (sem data): matriz da RSSSF 3-1, Wikipédia 4-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Avenir Beggen x Jeunesse Esch (sem data): matriz da RSSSF 0-3, Wikipédia 0-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Avenir Beggen x Grevenmacher (sem data): matriz da RSSSF 1-3, Wikipédia 2-6 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Avenir Beggen x Hobscheid (sem data): matriz da RSSSF 1-1, Wikipédia 0-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Avenir Beggen x Spora Luxembourg (sem data): matriz da RSSSF 1-0, Wikipédia 0-3 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Avenir Beggen x Union Luxembourg (sem data): matriz da RSSSF 1-0, Wikipédia 1-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Avenir Beggen x Rodange 91 (1997-05-04): matriz da RSSSF 1-0, Wikipédia 0-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Avenir Beggen x Rumelange (sem data): matriz da RSSSF 5-1, Wikipédia 2-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Avenir Beggen x Wiltz 71 (1997-04-13): matriz da RSSSF 5-0, Wikipédia 0-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Aris Bonnevoie x Avenir Beggen (1997-04-09): matriz da RSSSF 0-4, Wikipédia 3-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Aris Bonnevoie x F91 Dudelange (sem data): matriz da RSSSF 4-0, Wikipédia 3-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Aris Bonnevoie x Jeunesse Esch (sem data): matriz da RSSSF 0-1, Wikipédia 0-3 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Aris Bonnevoie x Grevenmacher (sem data): matriz da RSSSF 2-6, Wikipédia 1-3 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Aris Bonnevoie x Hobscheid (sem data): matriz da RSSSF 0-0, Wikipédia 1-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Aris Bonnevoie x Spora Luxembourg (sem data): matriz da RSSSF 0-3, Wikipédia 1-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Aris Bonnevoie x Union Luxembourg (sem data): matriz da RSSSF 1-2, Wikipédia 1-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Aris Bonnevoie x Rodange 91 (sem data): matriz da RSSSF 0-2, Wikipédia 1-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Aris Bonnevoie x Rumelange (sem data): matriz da RSSSF 2-1, Wikipédia 5-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Aris Bonnevoie x Wiltz 71 (sem data): matriz da RSSSF 0-0, Wikipédia 5-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — F91 Dudelange x Avenir Beggen (sem data): matriz da RSSSF 1-1, Wikipédia 2-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — F91 Dudelange x Aris Bonnevoie (sem data): matriz da RSSSF 2-1, Wikipédia 1-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Jeunesse Esch x Avenir Beggen (sem data): matriz da RSSSF 2-1, Wikipédia 1-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Jeunesse Esch x Aris Bonnevoie (1997-04-13): matriz da RSSSF 1-0, Wikipédia 2-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Grevenmacher x Avenir Beggen (sem data): matriz da RSSSF 0-0, Wikipédia 3-3 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Grevenmacher x Aris Bonnevoie (sem data): matriz da RSSSF 3-3, Wikipédia 0-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Hobscheid x Avenir Beggen (sem data): matriz da RSSSF 0-5, Wikipédia 2-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Hobscheid x Aris Bonnevoie (sem data): matriz da RSSSF 2-1, Wikipédia 0-5 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Spora Luxembourg x Avenir Beggen (1997-05-11): matriz da RSSSF 3-2, Wikipédia 1-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Spora Luxembourg x Aris Bonnevoie (sem data): matriz da RSSSF 1-1, Wikipédia 3-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Union Luxembourg x Avenir Beggen (1997-05-25): matriz da RSSSF 4-1, Wikipédia 5-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Union Luxembourg x Aris Bonnevoie (sem data): matriz da RSSSF 5-0, Wikipédia 4-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Sporting Mertzig x Avenir Beggen (1997-03-08): matriz da RSSSF 4-1, Wikipédia 5-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Sporting Mertzig x Aris Bonnevoie (sem data): matriz da RSSSF 5-1, Wikipédia 4-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Rodange 91 x Avenir Beggen (sem data): matriz da RSSSF 1-2, Wikipédia 5-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Rodange 91 x Aris Bonnevoie (1997-05-25): matriz da RSSSF 5-1, Wikipédia 1-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Rumelange x Avenir Beggen (sem data): matriz da RSSSF 0-0, Wikipédia 3-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Rumelange x Aris Bonnevoie (1997-05-04): matriz da RSSSF 3-0, Wikipédia 0-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Wiltz 71 x Avenir Beggen (sem data): matriz da RSSSF 0-5, Wikipédia 4-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Wiltz 71 x Aris Bonnevoie (1997-05-11): matriz da RSSSF 4-2, Wikipédia 0-5 (fica a matriz, que fecha melhor com as tabelas)
- 98 jogos sem par datado no ogol ou na RSSSF: ficam sem data (ex.: Avenir Beggen x Aris Bonnevoie 3-1, Liga)

### 1997/98

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela
- RSSSF rodada a rodada (lux98.html): 132 de 132 jogos da base com par nela (a data e a rodada, quando ela dá)
- Union Luxembourg x Spora Luxembourg (1997-11-09): fica 5-0 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da RSSSF dá 4-0
- Union Luxembourg x Wiltz 71 (sem data): fica 3-2 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da RSSSF dá 3-1
- Sporting Mertzig x Red Boys Differdange (sem data): fica 5-0 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da RSSSF dá 5-1
- Pétange x Union Luxembourg (1998-05-17): fica 2-6 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da RSSSF dá 1-6
- 72 jogos sem par datado no ogol ou na RSSSF: ficam sem data (ex.: Avenir Beggen x Grevenmacher 2-5, Liga)

### 1998/99

- matriz de resultados da Wikipédia (2ª fonte do placar): 132 de 132 jogos da base com par nela
- RSSSF rodada a rodada (lux99.html): 132 de 132 jogos da base com par nela (a data e a rodada, quando ela dá)
- Aris Bonnevoie x Avenir Beggen (1999-04-25): fica 0-2 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da RSSSF dá 0-1
- Aris Bonnevoie x F91 Dudelange (1998-10-20): fica 0-1 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da RSSSF dá 0-2
- 41 jogos sem par datado no ogol ou na RSSSF: ficam sem data (ex.: Aris Bonnevoie x Jeunesse Esch 0-5, Liga)

### 1999/00

- RSSSF rodada a rodada (lux00.html): 168 de 168 jogos da base com par nela (a data e a rodada, quando ela dá)
- Wiltz 71 x Union Luxembourg (2000-04-02): fica 4-1 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 2-4
- Aris Bonnevoie x Jeunesse Esch (1999-09-18): fica 0-2 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 6-2
- 60 jogos sem par datado no ogol ou na RSSSF: ficam sem data (ex.: Grevenmacher x F91 Dudelange 2-2, Primeira fase)

### 2000/01

- Rodange 91 x Rumelange: sem data (a RSSSF (lux01.html) dá 29/04/2001 ao jogo adiado da 14ª rodada, o dia em que o Rumelange jogou a 24ª (Avenir Beggen 3-0 Rumelange, no grupo de rebaixamento), e a 1ª fase acabou em 19/04: a data certa não está nas fontes)
- RSSSF rodada a rodada (lux01.html): 168 de 168 jogos da base com par nela (a data e a rodada, quando ela dá)
- Mondercange x Sporting Mertzig (2001-05-20): fica 1-2 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 2-1
- Rodange 91 x Sporting Mertzig (2001-05-06): fica 2-1 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 0-2
- 16 jogos sem par datado no ogol ou na RSSSF: ficam sem data (ex.: F91 Dudelange x Grevenmacher 1-0, Primeira fase)

### 2001/02

- RSSSF rodada a rodada (lux02.html): 168 de 168 jogos da base com par nela (a data e a rodada, quando ela dá)
- tabela (Primeira fase) da Wikipédia x jogos — Grevenmacher tabela [22, 15, 6, 1, 45, 14, 51] jogos [22, 15, 6, 1, 44, 14, 51]
- tabela (Primeira fase) da Wikipédia x jogos — Hobscheid tabela [22, 4, 6, 12, 34, 52, 18] jogos [22, 4, 6, 12, 34, 51, 18]
- tabela (Primeira fase) da RSSSF x jogos — Grevenmacher tabela [22, 15, 6, 1, 45, 14, 51] jogos [22, 15, 6, 1, 44, 14, 51]
- tabela (Primeira fase) da RSSSF x jogos — Hobscheid tabela [22, 4, 6, 12, 34, 52, 18] jogos [22, 4, 6, 12, 34, 51, 18]
- tabela (Grupo do título) da RSSSF x jogos — Grevenmacher tabela [28, 17, 7, 4, 52, 22, 58] jogos [28, 17, 7, 4, 51, 22, 58] (a tabela da Wikipédia fecha com os jogos)
- tabela (Grupo de rebaixamento · A) da RSSSF x jogos — Hobscheid tabela [28, 6, 7, 15, 44, 66, 25] jogos [28, 6, 7, 15, 44, 65, 25] (a tabela da Wikipédia fecha com os jogos)

### 2002/03

- 2 jogos com o mando das rodadas da RSSSF; a matriz da Wikipédia os dá na outra casa, com o mesmo resultado (ex.: Mondercange 2-0 Progrès Niederkorn)
- RSSSF rodada a rodada (lux03.html): 168 de 168 jogos da base com par nela (a data e a rodada, quando ela dá)
- 5 jogos sem par datado no ogol ou na RSSSF: ficam sem data (ex.: Union Luxembourg x Grevenmacher 0-0, Primeira fase)

### 2003/04

- RSSSF rodada a rodada (lux04.html): 168 de 168 jogos da base com par nela (a data e a rodada, quando ela dá)

### 2004/05

- RSSSF rodada a rodada (lux05.html): 168 de 168 jogos da base com par nela (a data e a rodada, quando ela dá)
- 12 jogos sem par datado no ogol ou na RSSSF: ficam sem data (ex.: F91 Dudelange x Wiltz 71 3-1, Primeira fase)

### 2005/06

- RSSSF rodada a rodada (lux06.html): 132 de 168 jogos da base com par nela (a data e a rodada, quando ela dá)
- 42 jogos sem par datado no ogol ou na RSSSF: ficam sem data (ex.: F91 Dudelange x Pétange 5-1, Primeira fase)
- tabela (Grupo do título) da Wikipédia x jogos — F91 Dudelange tabela [28, 20, 4, 4, 83, 22, 64] jogos [28, 20, 4, 4, 84, 23, 64]
- tabela (Grupo do título) da Wikipédia x jogos — Jeunesse Esch tabela [28, 17, 2, 9, 58, 36, 53] jogos [28, 17, 2, 9, 59, 37, 53]
- tabela (Grupo do título) da Wikipédia x jogos — Etzella Ettelbruck tabela [28, 16, 1, 11, 59, 47, 49] jogos [28, 16, 1, 11, 60, 49, 49]
- tabela (Grupo do título) da Wikipédia x jogos — Grevenmacher tabela [28, 13, 3, 12, 58, 39, 42] jogos [28, 13, 3, 12, 58, 38, 42]

### 2006/07

- ogol: 182 de 182 jogos da matriz com par nele (data, hora, rodada)
- RSSSF rodada a rodada (lux07.html): 182 de 182 jogos da base com par nela (3ª fonte do placar)
- tabela da Wikipédia x jogos — Käerjéng 97 tabela [26, 10, 4, 12, 32, 40, 34] jogos [26, 10, 4, 12, 38, 51, 34] (a tabela da RSSSF fecha com os jogos)

### 2007/08

- ogol: 182 de 182 jogos da matriz com par nele (data, hora, rodada)
- RSSSF rodada a rodada (lux08.html): 182 de 182 jogos da base com par nela (3ª fonte do placar)

### 2008/09

- 1 jogo(s) que o ogol dá na outra casa, com o mesmo resultado; fica o mando da matriz da Wikipédia (ex.: Racing FC Union Luxembourg x Etzella Ettelbruck (3-1))
- ogol: 182 de 182 jogos da matriz com par nele (data, hora, rodada)
- RSSSF rodada a rodada (lux09.html): 182 de 182 jogos da base com par nela (3ª fonte do placar)
- placar diferente — Racing FC Union Luxembourg x Luxembourg City (2009-03-08): matriz da Wikipédia 3-0, ogol 1-1 (fica a matriz, que fecha melhor com as tabelas)

### 2009/10

- ogol: 182 de 182 jogos da matriz com par nele (data, hora, rodada)
- RSSSF rodada a rodada (lux2010.html): 182 de 182 jogos da base com par nela (3ª fonte do placar)
- placar diferente — F91 Dudelange x Racing FC Union Luxembourg (2010-04-18): matriz da Wikipédia 3-0, ogol 1-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Swift Hesperange x Grevenmacher (2009-08-08): matriz da Wikipédia 1-3, ogol 1-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Swift Hesperange x Pétange (2009-10-04): matriz da Wikipédia 1-3, ogol 1-0 (fica a matriz, que fecha melhor com as tabelas)
- tabela da Wikipédia x jogos — Swift Hesperange tabela [26, 8, 5, 13, 33, 41, 29] jogos [26, 8, 5, 13, 33, 42, 29] (a tabela da RSSSF fecha com os jogos)

### 2010/11

- 2 jogo(s) que o ogol dá na outra casa, com o mesmo resultado; fica o mando da matriz da Wikipédia (ex.: Fola Esch x Jeunesse Canach (1-2); Jeunesse Canach x Fola Esch (0-3))
- ogol: 182 de 182 jogos da matriz com par nele (data, hora, rodada)
- F91 Dudelange x Käerjéng 97: fica o placar dado pela federação, 0-3 (RSSSF: "awarded 0-3; abandoned in 75' at 1-2"); a matriz da Wikipédia dá o de campo, 1-2
- RSSSF rodada a rodada (lux2011.html): 182 de 182 jogos da base com par nela (3ª fonte do placar)
- placar diferente — Wiltz 71 x F91 Dudelange (2010-08-21): matriz da Wikipédia 1-5, ogol 1-4 (fica a matriz, que fecha melhor com as tabelas)
- tabela da Wikipédia x jogos — F91 Dudelange tabela [26, 19, 2, 5, 76, 23, 59] jogos [26, 19, 2, 5, 75, 24, 59] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Käerjéng 97 tabela [26, 13, 5, 8, 53, 35, 44] jogos [26, 13, 5, 8, 54, 34, 44] (a tabela da RSSSF fecha com os jogos)

### 2011/12

- ogol: 182 de 182 jogos da matriz com par nele (data, hora, rodada)
- 2 jogos com o mando das rodadas da RSSSF; a matriz da Wikipédia os dá na outra casa, com o mesmo resultado (ex.: Hostert 2-5 Progrès Niederkorn)
- RSSSF rodada a rodada (lux2012.html): 182 de 182 jogos da base com par nela (3ª fonte do placar)
- Differdange 03 x Jeunesse Esch (2011-10-30): fica 1-1 (RSSSF e ogol), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 0-3
- Hostert x Progrès Niederkorn (2012-05-13): fica 0-2 (RSSSF), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 2-0
- placar diferente — F91 Dudelange x Hostert (2012-03-11): matriz da Wikipédia 3-0, ogol 0-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Grevenmacher x Progrès Niederkorn (2012-02-25): matriz da Wikipédia 1-2, ogol 2-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Progrès Niederkorn x Hostert (2011-08-05): matriz da Wikipédia 5-2, ogol 2-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Rumelange x Hostert (2012-04-01): matriz da Wikipédia 3-2, ogol 0-0 (fica a matriz, que fecha melhor com as tabelas)

### 2012/13

- ogol: 182 de 182 jogos da matriz com par nele (data, hora, rodada)
- RSSSF rodada a rodada (lux2013.html): 182 de 182 jogos da base com par nela (3ª fonte do placar)
- Differdange 03 x Wiltz 71 (2013-04-21): fica 1-1 (RSSSF e ogol), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 0-1
- Pétange x Käerjéng 97 (2013-04-21): fica 1-3 (RSSSF e ogol), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 1-4
- Jeunesse Esch x Fola Esch (2013-05-22): fica 1-5 (RSSSF e ogol, que concordam; as tabelas não decidem); a matriz da Wikipédia dá 1-4
- Racing FC Union Luxembourg x Pétange (2013-05-26): fica 3-1 (RSSSF e ogol, que concordam; as tabelas não decidem); a matriz da Wikipédia dá 2-1
- tabela da Wikipédia x jogos — Fola Esch tabela [26, 18, 5, 3, 66, 23, 59] jogos [26, 18, 5, 3, 67, 23, 59] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Jeunesse Esch tabela [26, 16, 2, 8, 53, 30, 50] jogos [26, 16, 2, 8, 53, 31, 50] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Racing FC Union Luxembourg tabela [26, 9, 6, 11, 42, 44, 33] jogos [26, 9, 6, 11, 43, 44, 33] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Pétange tabela [26, 3, 5, 18, 21, 56, 14] jogos [26, 3, 5, 18, 21, 57, 14] (a tabela da RSSSF fecha com os jogos)

### 2013/14

- ogol: 182 de 182 jogos da matriz com par nele (data, hora, rodada)
- RSSSF rodada a rodada (lux2014.html): 182 de 182 jogos da base com par nela (3ª fonte do placar)
- Luxembourg City x Käerjéng 97 (2014-05-04): fica 3-0 (RSSSF e ogol, que concordam; as tabelas não decidem); a matriz da Wikipédia dá 2-0
- tabela da Wikipédia x jogos — Käerjéng 97 tabela [26, 9, 5, 12, 32, 34, 32] jogos [26, 9, 5, 12, 32, 35, 32] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Luxembourg City tabela [26, 6, 6, 14, 31, 46, 24] jogos [26, 6, 6, 14, 32, 46, 24] (a tabela da RSSSF fecha com os jogos)

### 2014/15

- ogol: 182 de 182 jogos da matriz com par nele (data, hora, rodada)
- RSSSF rodada a rodada (lux2015.html): 182 de 182 jogos da base com par nela (3ª fonte do placar)
- Progrès Niederkorn x Hostert (2015-03-08): fica 3-2 (RSSSF e ogol), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 3-3
- Victoria Rosport x Etzella Ettelbruck (2014-08-24): fica 4-1 (RSSSF e ogol), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 2-1
- Grevenmacher x Jeunesse Esch (2015-03-05): fica 1-0 (RSSSF e ogol), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 1-3
- Grevenmacher x Progrès Niederkorn (2015-04-19): fica 1-3 (RSSSF e ogol), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 1-0
- Mondorf-les-Bains x Käerjéng 97 (2014-08-24): fica 3-2 (RSSSF e ogol), que fecha melhor com as tabelas; a matriz da Wikipédia dá 3-1
- placar diferente — Fola Esch x F91 Dudelange (2015-05-10): matriz da Wikipédia 3-0, ogol 1-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Differdange 03 x Wiltz 71 (2014-10-17): matriz da Wikipédia 3-0, ogol 2-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Etzella Ettelbruck x Differdange 03 (2015-02-22): matriz da Wikipédia 1-2, ogol 0-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Jeunesse Canach x Wiltz 71 (2015-03-22): matriz da Wikipédia 0-3, ogol 3-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente — Hostert x Victoria Rosport (2014-10-05): matriz da Wikipédia 2-1, ogol 3-1 (fica a matriz, que fecha melhor com as tabelas)

### 2015/16

- ogol: 182 de 182 jogos da matriz com par nele (data, hora, rodada)
- RSSSF rodada a rodada (lux2016.html): 182 de 182 jogos da base com par nela (3ª fonte do placar)

### 2016/17

- ogol: 182 de 182 jogos da matriz com par nele (data, hora, rodada)
- RSSSF rodada a rodada (lux2017.html): 182 de 182 jogos da base com par nela (3ª fonte do placar)

### 2017/18

- 1 jogos do ogol sem placar (não disputados), fora do pacote
- ogol: 181 de 182 jogos da matriz com par nele (data, hora, rodada)
- RSSSF rodada a rodada (lux2018.html): 182 de 182 jogos da base com par nela (3ª fonte do placar)

### 2018/19

- ogol: 182 de 182 jogos da matriz com par nele (data, hora, rodada)
- RSSSF rodada a rodada (lux2019.html): 182 de 182 jogos da base com par nela (3ª fonte do placar)

### 2020/21

- ogol: 240 de 240 jogos da matriz com par nele (data, hora, rodada)
- RSSSF rodada a rodada (lux2021.html): 240 de 240 jogos da base com par nela (3ª fonte do placar)
- Differdange 03 x Mondorf-les-Bains (2021-03-21): fica 1-2 (RSSSF e ogol), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 1-4
- Union Titus Pétange x Etzella Ettelbruck (2021-03-03): fica 0-0 (RSSSF e ogol), que fecha melhor com as tabelas (junto com o outro jogo trocado); a matriz da Wikipédia dá 0-2

### 2021/22

- ogol: 240 de 240 jogos da matriz com par nele (data, hora, rodada)
- RSSSF rodada a rodada (lux2022.html): 240 de 240 jogos da base com par nela (3ª fonte do placar)
- Hostert x Fola Esch (2022-05-01): fica 2-3 (RSSSF e ogol), que fecha melhor com as tabelas; a matriz da Wikipédia dá 2-4

### 2022/23

- ogol: 240 de 240 jogos da matriz com par nele (data, hora, rodada)
- RSSSF rodada a rodada (lux2023.html): 240 de 240 jogos da base com par nela (3ª fonte do placar)

### 2023/24

- ogol: 240 de 240 jogos da matriz com par nele (data, hora, rodada)
- RSSSF rodada a rodada (lux2024.html): 240 de 240 jogos da base com par nela (3ª fonte do placar)

### 2024/25

- jogo do ogol fora do pacote (ogol:10214393): 2024/25: o ogol repete na 22ª rodada o jogo da 8ª (SC Bettembourg 2-4 US Hostert, 25/09/2024, o mesmo dia e o mesmo placar); o jogo da 22ª (Hostert 1-3 Bettembourg) fica com a data e a rodada da RSSSF (lux2025.html: 30/03/2025)
- 1 jogos do ogol sem placar (não disputados), fora do pacote
- ogol: 238 de 240 jogos da matriz com par nele (data, hora, rodada)
- RSSSF rodada a rodada (lux2025.html): 240 de 240 jogos da base com par nela (3ª fonte do placar)

### 2025/26

- jogo do ogol fora do pacote (ogol:11077347): 2025/26: o ogol repete na 20ª rodada o jogo da 6ª (Dudelange 3-0 Rodange 91, 14/09/2025, o mesmo dia e o mesmo placar); o jogo da 20ª (Rodange 91 1-2 F91 Dudelange, pela matriz da Wikipédia) fica sem data, porque a RSSSF de 2025/26 só tem a tabela
- ogol: 239 de 240 jogos da matriz com par nele (data, hora, rodada)
- Differdange 03 x Mondorf-les-Bains (2026-04-04): fica 1-2 (ogol), que fecha melhor com as tabelas; a matriz da Wikipédia dá 0-1
- 1 jogos sem par datado no ogol ou na RSSSF: ficam sem data (ex.: Rodange 91 x F91 Dudelange 1-2, Liga)

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_lux.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/lux-1/wikipedia/_redirecionamentos.json`), com as junções que a Wikipédia faz (AS Differdange no Differdange 03, SC Differdange no Red Boys, The National Schifflange no Schifflange 95, SC Tétange no Union 05 Kayl-Tétange, Olympique Eischen no Alliance Äischdall, Jeunesse Hautcharage no Käerjéng 97, RM Hamm Benfica no Luxembourg City).
- A exceção aprovada: Alliance Dudelange e US Dudelange (links para o F91 Dudelange em algumas temporadas) e Chiers Rodange e Racing Rodange (links para o FC Rodange 91), que jogaram as mesmas temporadas, ficam separados pelo nome; o Sporting Mertzig (link para a lista de clubes do país) tem chave própria; os antecessores com artigo próprio (Racing Club, Sporting Club, US Hollerich Bonnevoie, Stade Dudelange, Red Boys, CS Pétange, Spora, Union) ficam separados dos sucessores; os clubes sem artigo ficam com o nome da tabela.
- Nas fontes sem link (ogol, RSSSF): o código do ogol e os padrões do cadastro; os nomes curtos das rodadas da RSSSF entre os clubes da temporada (`nome_rs_curto`, com `NOMES_EPOCA`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **1909/10:** só os jogos conhecidos entre os 6 que terminaram, das rodadas da RSSSF (lux1910.html, com as datas: decisão do Guilherme, 24/12/2026); faltam os gols de dois jogos ("bt", só o vencedor) e os jogos sem resultado conhecido. Os jogos não fecham com a tabela final da RSSSF (sem os gols), e a classificação fica com ela.
- **Datas de 1916/17 a 1995/96:** nenhuma fonte tem a data jogo a jogo; esses jogos ficam só com o placar das matrizes. De 1910/11 a 1915/16 as datas vêm das rodadas das páginas da RSSSF (lux1911.html a lux1916.html), onde o par e o placar casam; em 1996/97 e 1997/98 a RSSSF dá os dias da rodada, e só parte dos jogos tem a data.
- **Intervalo de datas (D-228, Guilherme, 25/12/2026):** 203 jogos de 1996/97 a 2000/01 com só os dias da rodada na RSSSF ("Round 5 [Oct 2,3]", "Round 5 [Sep 18-20]", "Round 1 [Apr 30, May 1]"): 203 sem data, com "data entre ... (a página dá só o intervalo)" na observação (do 1º ao último dia do colchete), e 0 com a data exata de outra fonte (0 fora do intervalo); o ogol só tem a liga desde 2006/07. Os outros intervalos das páginas (lux05, lux07, lux2012, lux2018, lux2023) são da copa.
- **Rodadas antes de 1996/97:** não há (a matriz não tem rodada), salvo as dos primeiros anos.
- **Autores dos gols:** só onde as rodadas da RSSSF os dão (2004/05 a 2009/10); as fichas do ogol não foram baixadas. Artilheiros: só desde 1987/88 (luxtops.html).
- **1944/45:** as séries regionais não têm os jogos nas fontes (só a colocação de quem se classificou).
- **Cartões, estádio, público e árbitro:** não há fonte em lote.
