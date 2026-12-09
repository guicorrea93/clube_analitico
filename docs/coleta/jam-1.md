# Campeonato Jamaicano (National League / Jamaica Premier League) — coleta de dados

Gerado por `python coleta/jam-1/importar.py`. Pacote em `data/coleta/jam-1/pacote/`.

**Edições:** 52, uma por temporada, como a lista de campeões da RSSSF (`jamchamp.html`, 50 títulos de 1973/74 a 2025/26). Escopo decidido em 02/12/2026: a National League, hoje Jamaica Premier League; 1978/79 e 2019/20 (abandonadas) entram sem campeão; 1981/82 e 2020/21 (sem campeonato) não têm edição; o All-Island Football Championship (1933/34 e 1951/52, duas finais avulsas) fica fora.

**Edições sem jogos (18) e só com a final (7):** até 1996/97 as páginas da RSSSF misturam a liga de Kingston (KSAFA) e trazem da National League no máximo a final; entram só as finais (1973/74, 1974/75, 1976/77, 1983/84, 1984/85 e 1996/97) e os outros anos só com o campeão e o vice. A página `jam83` traz a temporada que as fontes atuais chamam de 1983/84 (nota da lista de campeões). 2011/12 só com a tabela.

**Formatos:** de 1999/00 a 2004/05 a liga em fases com tabela somada e pontos de bônus das finais de turno ("End of Round Final", que ficam numa fase própria, fora da tabela); de 2007/08 a 2012/13, depois de 33 rodadas, grupo do título e grupo do rebaixamento com mais cinco rodadas.

**Fontes:** RSSSF (`data/coleta/jam-1/rsssf/`). A ESPN não cobre a liga jamaicana.

**Clubes:** nomes e identidades no começo de `coleta/jam-1/clubes_jam.py`. Pela regra do plano (mudança de cidade = outro clube), o Hazard United de May Pen (até 2000/01, campeão de 1992/93) é outro clube que o Portmore United (Hazard United em Portmore de 2001 a 2003): a RSSSF e o clube contam os 8 títulos juntos, aqui são 1 + 7. Seba United = Montego Bay United (mesma cidade).

**Pontos:** 2 ou 3 por vitória conforme a tabela publicada de cada temporada.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1973/74 | 2 | 1 (1) | 1 | 0 | 0 / 0 | Santos de Kingston | lista de campeões da RSSSF (campeão e vice) |
| 1974/75 | 2 | 1 (1) | 5 | 0 | 0 / 0 | Santos de Kingston | lista de campeões da RSSSF (campeão e vice) |
| 1975/76 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Santos de Kingston | lista de campeões da RSSSF (campeão e vice) |
| 1976/77 | 2 | 1 (1) | 1 | 0 | 0 / 0 | Santos de Kingston | lista de campeões da RSSSF (campeão e vice) |
| 1977/78 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Arnett Gardens | lista de campeões da RSSSF (campeão e vice) |
| 1978/79 | 0 | 0 (0) | 0 | 0 | 0 / 0 | None | - |
| 1979/80 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Santos de Kingston | lista de campeões da RSSSF (campeão e vice) |
| 1980/81 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Cavalier | lista de campeões da RSSSF (campeão e vice) |
| 1982/83 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Tivoli Gardens | lista de campeões da RSSSF (campeão e vice) |
| 1983/84 | 3 | 4 (4) | 8 | 0 | 0 / 0 | Boys' Town | lista de campeões da RSSSF (campeão e vice) |
| 1984/85 | 2 | 2 (2) | 3 | 0 | 0 / 0 | Jamaica Defence Force | lista de campeões da RSSSF (campeão e vice) |
| 1985/86 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Boys' Town | lista de campeões da RSSSF (campeão e vice) |
| 1986/87 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Montego Bay United | lista de campeões da RSSSF (campeão e vice) |
| 1987/88 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Wadadah | lista de campeões da RSSSF (campeão e vice) |
| 1988/89 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Boys' Town | lista de campeões da RSSSF (campeão e vice) |
| 1989/90 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Reno | lista de campeões da RSSSF (campeão e vice) |
| 1990/91 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Reno | lista de campeões da RSSSF (campeão e vice) |
| 1991/92 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Wadadah | lista de campeões da RSSSF (campeão e vice) |
| 1992/93 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Hazard United | lista de campeões da RSSSF (campeão e vice) |
| 1993/94 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Violet Kickers | lista de campeões da RSSSF (campeão e vice) |
| 1994/95 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Reno | lista de campeões da RSSSF (campeão e vice) |
| 1995/96 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Violet Kickers | lista de campeões da RSSSF (campeão e vice) |
| 1996/97 | 4 | 6 (6) | 25 | 0 | 0 / 0 | Montego Bay United | lista de campeões da RSSSF (campeão e vice) |
| 1997/98 | 14 | 155 (155) | 411 | 0 | 0 / 0 | Waterhouse | RSSSF (jam98, tabela parcial) |
| 1998/99 | 12 | 130 (134) | 358 | 0 | 0 / 1 | Tivoli Gardens | RSSSF (jam99 + jogos da fase final) |
| 1999/00 | 10 | 130 (167) | 307 | 10 | 2 / 1 | Harbour View | RSSSF (jam00 + jogos da fase final) |
| 2000/01 | 10 | 146 (286) | 309 | 0 | 1 / 2 | Arnett Gardens | RSSSF (jam01 + jogos da fase final) |
| 2001/02 | 10 | 149 (198) | 345 | 2 | 3 / 0 | Arnett Gardens | RSSSF (jam02 + jogos da fase final) |
| 2002/03 | 12 | 195 (252) | 484 | 2 | 0 / 3 | Portmore United | RSSSF (jam03 + jogos da fase final) |
| 2003/04 | 12 | 200 (260) | 486 | 375 | 0 / 3 | Tivoli Gardens | RSSSF (jam04 + jogos da fase final) |
| 2004/05 | 12 | 206 (404) | 554 | 502 | 0 / 1 | Portmore United | RSSSF (jam05 + jogos da fase final) |
| 2005/06 | 12 | 200 (200) | 530 | 211 | 1 / 0 | Waterhouse | RSSSF (jam06) |
| 2006/07 | 12 | 200 (200) | 501 | 476 | 1 / 0 | Harbour View | RSSSF (jam07) |
| 2007/08 | 12 | 230 (230) | 514 | 502 | 3 / 0 | Portmore United | RSSSF (jam08 + jogos da fase final) |
| 2008/09 | 12 | 233 (231) | 515 | 0 | 1 / 2 | Tivoli Gardens | RSSSF (jam09 + jogos da fase final) |
| 2009/10 | 12 | 231 (231) | 446 | 368 | 2 / 1 | Harbour View | RSSSF (jam2010 + jogos da fase final) |
| 2010/11 | 12 | 230 (232) | 467 | 0 | 0 / 3 | Tivoli Gardens | RSSSF (jam2011 + jogos da fase final) |
| 2011/12 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Portmore United | RSSSF (jam2012) |
| 2012/13 | 12 | 230 (230) | 505 | 0 | 3 / 0 | Harbour View | RSSSF (jam2013 + jogos da fase final) |
| 2013/14 | 12 | 203 (203) | 428 | 7 | 1 / 0 | Montego Bay United | RSSSF (jam2014 + jogos da fase final) |
| 2014/15 | 12 | 205 (203) | 511 | 2 | 1 / 0 | Arnett Gardens | RSSSF (jam2015 + jogos da fase final) |
| 2015/16 | 12 | 204 (203) | 472 | 0 | 1 / 0 | Montego Bay United | RSSSF (jam2016 + jogos da fase final) |
| 2016/17 | 12 | 212 (207) | 455 | 3 | 1 / 0 | Arnett Gardens | RSSSF (jam2017 + jogos da fase final) |
| 2017/18 | 12 | 207 (207) | 452 | 0 | 1 / 0 | Portmore United | RSSSF (jam2018 + jogos da fase final) |
| 2018/19 | 12 | 208 (208) | 452 | 1 | 1 / 0 | Portmore United | RSSSF (jam2019 + jogos da fase final) |
| 2019/20 | 12 | 173 (173) | 419 | 0 | 0 / 0 | None | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2021 | 11 | 65 (65) | 149 | 0 | 1 / 0 | Cavalier | RSSSF (jam2021 + jogos da fase final) |
| 2022 | 12 | 142 (142) | 344 | 0 | 1 / 0 | Harbour View | RSSSF (jam2022 + jogos da fase final) |
| 2022/23 | 14 | 192 (192) | 473 | 0 | 0 / 1 | Mount Pleasant | RSSSF (jam2023 + jogos da fase final) |
| 2023/24 | 14 | 192 (192) | 503 | 0 | 1 / 0 | Cavalier | RSSSF (jam2024 + jogos da fase final) |
| 2024/25 | 14 | 283 (283) | 723 | 0 | 1 / 0 | Cavalier | RSSSF (jam2025 + jogos da fase final) |
| 2025/26 | 14 | 284 (283) | 749 | 0 | 1 / 0 | Portmore United | RSSSF (jam2026 + jogos da fase final) |

## Conferência e correções, edição a edição

### 1973/74

- sem ocorrências

### 1974/75

- sem ocorrências

### 1975/76

- sem a fase de liga na página da RSSSF: só o campeão e o vice da lista

### 1976/77

- sem ocorrências

### 1977/78

- sem a fase de liga na página da RSSSF: só o campeão e o vice da lista

### 1978/79

- sem a fase de liga na página da RSSSF: só o campeão e o vice da lista

### 1979/80

- sem a fase de liga na página da RSSSF: só o campeão e o vice da lista

### 1980/81

- sem a fase de liga na página da RSSSF: só o campeão e o vice da lista

### 1982/83

- sem a fase de liga na página da RSSSF: só o campeão e o vice da lista

### 1983/84

- sem ocorrências

### 1984/85

- sem ocorrências

### 1985/86

- sem a fase de liga na página da RSSSF: só o campeão e o vice da lista

### 1986/87

- sem a fase de liga na página da RSSSF: só o campeão e o vice da lista

### 1987/88

- sem a fase de liga na página da RSSSF: só o campeão e o vice da lista

### 1988/89

- sem a fase de liga na página da RSSSF: só o campeão e o vice da lista

### 1989/90

- sem a fase de liga na página da RSSSF: só o campeão e o vice da lista

### 1990/91

- sem a fase de liga na página da RSSSF: só o campeão e o vice da lista

### 1991/92

- sem a fase de liga na página da RSSSF: só o campeão e o vice da lista

### 1992/93

- sem a fase de liga na página da RSSSF: só o campeão e o vice da lista

### 1993/94

- sem a fase de liga na página da RSSSF: só o campeão e o vice da lista

### 1994/95

- sem a fase de liga na página da RSSSF: só o campeão e o vice da lista

### 1995/96

- sem a fase de liga na página da RSSSF: só o campeão e o vice da lista

### 1996/97

- sem ocorrências

### 1997/98

- corrigido — Constant Spring x Waterside de Kingston (1998-04-04): "Constant 3-0 Waterside": o Waterside não é da liga (a tabela publicada tem 14 clubes, sem ele); provável erro da página, a conferir no Gleaner
- decidido fora de campo — Tivoli Gardens Brazil (1997-12-21): Brazil dns, awarded 2-0
- abandonado/suspenso, sem valer — Arnett Gardens Waterhouse (1997-12-21): abandoned at 0-2 in 55'
- decidido fora de campo — Black Stars Harbour View (1998-03-04): abandoned at 1-2, awarded 0-2
- decidido fora de campo — Constant Spring Montego Bay United (1998-03-04): abandoned at 1-1, awarded 0-2
- decidido fora de campo — Brazil Constant Spring (1998-03-18): awarded 0-2, Brazil hadn't put enough stewards

### 1998/99

- a página traz jogos só com o resultado ("bt", "lt", "[away win]", "[draw]") ou sem resultado nenhum; ficam fora (sem placar), e a tabela publicada os conta: por isso clubes com um ou dois jogos a menos
- tabela publicada x jogos — jam99:17: Waterhouse tabela [22, 13, 7, 2, 35, 17] jogos [21, 12, 7, 2, 35, 17] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — jam99:17: Tivoli Gardens tabela [22, 13, 6, 3, 44, 20] jogos [21, 13, 5, 3, 44, 20] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — jam99:17: Harbour View tabela [22, 11, 5, 6, 33, 23] jogos [20, 10, 4, 6, 33, 23] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — jam99:17: Wadadah tabela [21, 10, 4, 7, 36, 27] jogos [20, 10, 4, 6, 36, 27] — a diferença vem de White Horses x Wadadah (1998-11-04), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — jam99:17: Jamaica Defence Force tabela [22, 8, 4, 10, 37, 35] jogos [21, 8, 4, 9, 37, 35] — a diferença vem de White Horses x Jamaica Defence Force (1998-12-06), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — jam99:17: Olympic Gardens tabela [22, 8, 4, 10, 25, 33] jogos [19, 5, 4, 10, 25, 33] — a diferença vem de Olympic Gardens x Jamaica Defence Force (1999-02-14), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — jam99:17: White Horses tabela [21, 3, 2, 16, 11, 46] jogos [20, 3, 2, 15, 11, 46] — a diferença vem de White Horses x Wadadah (1998-11-04), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — jam99:17: Legend tabela [21, 1, 3, 17, 12, 57] jogos [20, 1, 3, 16, 12, 57] — faltam 1 jogo(s) do clube na página
- W.O./pontos para o visitante — White Horses Wadadah (1998-11-04): originally 1-0 but awarded to Wadadah due
- W.O./pontos para o visitante — White Horses Hazard United (1998-11-25): won by White Horses but awarded to Hazard
- W.O./pontos para o visitante — White Horses Jamaica Defence Force (1998-12-06): originally 4-1 but awarded to JDF due to
- abandonado/suspenso, sem valer — Olympic Gardens Jamaica Defence Force (1999-02-14): abandoned at 0-0; later home win

### 1999/00

- a página traz jogos só com o resultado ("bt", "lt", "[away win]", "[draw]") ou sem resultado nenhum; ficam fora (sem placar), e a tabela publicada os conta: por isso clubes com um ou dois jogos a menos
- a própria página avisa que a tabela somada tem jogos faltando ("NB: matches missing!") e dá a tabela do jornal à parte; pontos de bônus da Heroes Cup e das finais de turno
- tabela publicada x jogos — jam00:374: Tivoli Gardens tabela [25, 13, 9, 3, 46, 20] jogos [26, 14, 9, 3, 47, 20] — a outra tabela publicada (jam00) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — jam00:374: Harbour View tabela [26, 11, 8, 7, 31, 25] jogos [27, 12, 8, 7, 32, 25] — a outra tabela publicada (jam00) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — jam00:374: Montego Bay United tabela [25, 9, 9, 7, 29, 27] jogos [26, 9, 9, 8, 29, 28] — a outra tabela publicada (jam00) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — jam00:374: Galaxy United tabela [24, 6, 7, 11, 25, 33] jogos [25, 6, 7, 12, 25, 34] — a outra tabela publicada (jam00) fecha com os jogos: o erro é desta tabela
- decidido fora de campo — Jamaica Defence Force Reno (1999-10-13): awarded 0-2; both teams showed up at the

### 2000/01

- a página traz jogos só com o resultado ("bt", "lt", "[away win]", "[draw]") ou sem resultado nenhum; ficam fora (sem placar), e a tabela publicada os conta: por isso clubes com um ou dois jogos a menos
- tabela publicada x jogos — jam01:19: Harbour View tabela [28, 15, 9, 4, 39, 19] jogos [27, 14, 9, 4, 39, 19] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — jam01:19: Hazard United tabela [28, 7, 12, 9, 13, 16] jogos [27, 6, 12, 9, 14, 17] — a outra tabela publicada (jam01) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — jam01:19: Reno tabela [28, 7, 11, 10, 31, 37] jogos [26, 6, 11, 9, 34, 38] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — jam01:19: Wadadah tabela [28, 6, 13, 9, 38, 38] jogos [28, 6, 13, 9, 39, 41] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — jam01:19: Montego Bay United tabela [28, 5, 11, 12, 18, 28] jogos [28, 5, 11, 12, 19, 29] — a outra tabela publicada (jam01) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — jam01:19: Olympic Gardens tabela [28, 5, 11, 12, 26, 44] jogos [26, 5, 11, 10, 26, 44] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — jam01:273: Harbour View tabela [10, 3, 6, 1, 8, 6] jogos [9, 2, 6, 1, 8, 6] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — jam01:273: Reno tabela [10, 2, 4, 4, 10, 14] jogos [8, 1, 4, 3, 10, 14] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — jam01:273: Olympic Gardens tabela [10, 0, 6, 4, 5, 14] jogos [9, 0, 6, 3, 5, 14] — faltam 1 jogo(s) do clube na página
- não jogado — Hazard United Montego Bay United (2001-02-04): Seba failed to show after the
- W.O./pontos para o mandante — Hazard United Montego Bay United (2001-02-04): awarded to Hazard U. (inferred)

### 2001/02

- abandonado/suspenso, sem valer — Wadadah Waterhouse (2001-11-25): abd at 0-0 in 29'

### 2002/03

- a página traz jogos só com o resultado ("bt", "lt", "[away win]", "[draw]") ou sem resultado nenhum; ficam fora (sem placar), e a tabela publicada os conta: por isso clubes com um ou dois jogos a menos
- tabela publicada x jogos — jam03:17: Portmore United tabela [31, 21, 7, 3, 57, 15] jogos [32, 21, 8, 3, 57, 15] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — jam03:17: Waterhouse tabela [32, 12, 7, 13, 37, 38] jogos [33, 12, 8, 13, 37, 38] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — jam03:17: Montego Bay United tabela [31, 10, 10, 11, 28, 32] jogos [30, 9, 11, 10, 28, 29] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — jam03:17: Rivoli United tabela [32, 11, 6, 15, 37, 51] jogos [31, 11, 5, 15, 37, 51] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — jam03:17: Constant Spring tabela [32, 6, 13, 13, 28, 34] jogos [32, 7, 11, 14, 28, 37] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — jam03:17: Reno tabela [30, 6, 14, 10, 26, 32] jogos [29, 6, 13, 10, 26, 32] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — jam03:17: Bull Bay tabela [32, 4, 9, 19, 19, 57] jogos [31, 3, 10, 18, 19, 57] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — jam03:405: Constant Spring tabela [10, 3, 5, 2, 10, 8] jogos [10, 3, 4, 3, 10, 11] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — jam03:405: Montego Bay United tabela [9, 1, 3, 5, 5, 12] jogos [9, 1, 4, 4, 5, 9] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — jam03:413: Rivoli United tabela [10, 6, 2, 2, 12, 11] jogos [9, 6, 1, 2, 12, 11] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — jam03:413: Reno tabela [8, 1, 5, 2, 5, 6] jogos [7, 1, 4, 2, 5, 6] — faltam 1 jogo(s) do clube na página
- decidido fora de campo — Harbour View Waterhouse (2002-12-05): awarded 3-0, originally 2-1;
- decidido fora de campo — Harbour View Village United (2002-12-18): awarded 3-0, originally 3-2;
- decidido fora de campo — Rivoli United Wadadah (2002-12-18): awarded 3-0; originally 3-3;
- decidido fora de campo — Wadadah Montego Bay United (2002-12-22): awarded 0-3; originally 0-0;
- decidido fora de campo — Tivoli Gardens Reno (2003-01-12): awarded 3-0; Reno dns

### 2003/04

- a página avisa que a tabela publicada tem pontos que não fecham (Waterhouse com 53 em vez de 51, Village com 56 em vez de 57, um empate dado como vitória 2-0 contra o Star Cosmos); um ou dois resultados divergem
- tabela publicada x jogos — jam04:16: Village United tabela [32, 16, 10, 6, 43, 22] jogos [32, 16, 9, 7, 42, 23] — a diferença vem de Constant Spring x Village United (2004-02-01), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — jam04:16: Waterhouse tabela [32, 13, 9, 10, 44, 35] jogos [32, 14, 8, 10, 46, 35] — a diferença vem de Star Cosmos x Waterhouse (2004-02-01), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — jam04:16: Constant Spring tabela [32, 10, 6, 16, 26, 45] jogos [32, 11, 5, 16, 27, 44] — a diferença vem de Constant Spring x Village United (2004-02-01), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — jam04:16: Star Cosmos tabela [32, 3, 7, 22, 22, 66] jogos [32, 3, 6, 23, 22, 68] — a diferença vem de Star Cosmos x Waterhouse (2004-02-01), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — jam04:542: Village United tabela [10, 6, 2, 2, 16, 4] jogos [10, 6, 1, 3, 15, 5] — a diferença vem de Constant Spring x Village United (2004-02-01), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — jam04:542: Constant Spring tabela [10, 3, 2, 5, 6, 12] jogos [10, 4, 1, 5, 7, 11] — a diferença vem de Constant Spring x Village United (2004-02-01), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — jam04:550: Waterhouse tabela [10, 3, 3, 4, 10, 14] jogos [10, 4, 2, 4, 12, 14] — a diferença vem de Star Cosmos x Waterhouse (2004-02-01), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — jam04:550: Star Cosmos tabela [10, 1, 3, 6, 6, 18] jogos [10, 1, 2, 7, 6, 20] — a diferença vem de Star Cosmos x Waterhouse (2004-02-01), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- decidido fora de campo — Reno Montego Bay United (2003-11-19): awarded 2-0; abandoned at 2-2 in 85'
- decidido fora de campo — Constant Spring 1-1 Village United (2004-02-01): awarded 2-0?
- decidido fora de campo — Star Cosmos 0-0 Waterhouse (2004-02-01): awarded 0-2?
- decidido fora de campo — Star Cosmos Arnett Gardens (2004-03-14): awarded 0-2; originally 2-2; Star
- decidido fora de campo — Star Cosmos Harbour View (2004-04-14): awarded 0-2; originally 1-1; Star

### 2004/05

- a página avisa que a campanha do Waterhouse na segunda fase não fecha com os jogos confirmados pelos jornais; Waterhouse e Wadadah com um resultado trocado entre os jogos e a tabela
- tabela publicada x jogos — jam05:16: Waterhouse tabela [33, 20, 9, 4, 59, 25] jogos [33, 19, 9, 5, 56, 28] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — jam05:16: Wadadah tabela [33, 8, 8, 17, 39, 72] jogos [33, 9, 8, 16, 42, 69] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 2005/06

- decidido fora de campo — Reno Montego Bay United (2006-01-12): awarded 0-3; abandoned at 0-0 in

### 2006/07

- sem ocorrências

### 2007/08

- decidido fora de campo — Reno Montego Bay United (2008-04-30): awarded 3-0, Seba dns, bus broke down

### 2008/09

- Portmore United e Rivoli United: um jogo a menos nos jogos da página do que na tabela (com um empate)
- tabela publicada x jogos — jam09:30: Portmore United tabela [33, 19, 10, 4, 41, 17] jogos [32, 19, 9, 4, 40, 16] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — jam09:30: Rivoli United tabela [33, 10, 7, 16, 32, 47] jogos [32, 10, 6, 16, 31, 46] — a outra tabela publicada (jam09) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — jam09:387: Portmore United tabela [38, 20, 12, 6, 44, 21] jogos [37, 20, 11, 6, 43, 20] — faltam 1 jogo(s) do clube na página
- abandonado/suspenso, sem valer — Reno Boys' Town (2008-09-28): abandoned at 0-0 in 17'
- abandonado/suspenso, sem valer — Boys' Town Saint George's (2008-10-05): abandoned at 1-1 in 55'
- abandonado/suspenso, sem valer — Sporting Central Academy Waterhouse (2008-11-16): abandoned at 0-0 in 6' due
- decidido fora de campo — Rivoli United Reno (2009-01-25): awarded 0-3, originally 2-2

### 2009/10

- Arnett Gardens e August Town: um resultado invertido entre os jogos da página e a tabela do grupo do rebaixamento
- tabela publicada x jogos — jam2010:617: Arnett Gardens tabela [38, 10, 15, 13, 36, 38] jogos [38, 9, 15, 14, 32, 42] — a outra tabela publicada (jam2010) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — jam2010:617: August Town tabela [38, 9, 9, 20, 28, 54] jogos [38, 10, 9, 19, 32, 50] — a outra tabela publicada (jam2010) fecha com os jogos: o erro é desta tabela
- decidido fora de campo — Village United 2-1 Waterhouse (2009-09-16): awarded 3-0;
- decidido fora de campo — Waterhouse Harbour View (2009-09-20): awarded 0-3;
- abandonado/suspenso, sem valer — Sporting Central Academy Arnett Gardens (2010-04-11): abandoned at 0-0 in 58'

### 2010/11

- Tivoli Gardens e Benfica: dois jogos entre eles faltam na página (a tabela os conta)
- tabela publicada x jogos — jam2011:30: Tivoli Gardens tabela [33, 17, 10, 6, 47, 26] jogos [31, 15, 10, 6, 39, 24] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — jam2011:30: Benfica de Lime Hall tabela [33, 10, 7, 16, 33, 54] jogos [31, 10, 7, 14, 31, 46] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — jam2011:348: Tivoli Gardens tabela [38, 20, 12, 6, 52, 27] jogos [36, 18, 12, 6, 44, 25] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — jam2011:399: Benfica de Lime Hall tabela [38, 10, 7, 21, 34, 77] jogos [36, 10, 7, 19, 32, 69] — faltam 2 jogo(s) do clube na página
- decidido fora de campo — Humble Lion Tivoli Gardens (2011-02-13): awarded 0-3, originally 1-0
- decidido fora de campo — Portmore United Humble Lion (2011-02-20): awarded 0-3, originally 0-0
- decidido fora de campo — Sporting Central Academy Benfica de Lime Hall (2011-02-20): awarded 0-3, originally 1-1
- decidido fora de campo — Village United Harbour View (2011-02-24): awarded 3-0, originally 0-2

### 2011/12

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 2012/13

- sem ocorrências

### 2013/14

- sem ocorrências

### 2014/15

- abandonado/suspenso, sem valer — Montego Bay United Rivoli United (2014-10-19): abandoned at 0-1 in 65' due to storm
- abandonado/suspenso, sem valer — Harbour View Sporting Central Academy (2015-02-19): abandoned at 1-0 at half-time due

### 2015/16

- decidido fora de campo — Humble Lion Portmore United (2016-01-24): awarded 0-3; originally 3-1
- abandonado/suspenso, sem valer — Boys' Town Reno (2016-03-06): abandoned at 0-0 in 15' due to

### 2016/17

- abandonado/suspenso, sem valer — Reno Humble Lion (2016-09-11): abandoned at 0-0 in 9' due to waterlogged pitch
- abandonado/suspenso, sem valer — Boys' Town Tivoli Gardens (2016-10-23): abandoned due to waterlogged pitch
- abandonado/suspenso, sem valer — Montego Bay United Arnett Gardens (2016-10-27): abandoned at 0-1 due to waterlogged pitch
- abandonado/suspenso, sem valer — Humble Lion Portmore United (2016-11-27): abandoned at 0-0 in 9' due to waterlogged pitch
- abandonado/suspenso, sem valer — Maverley/Hughenden Waterhouse (2017-03-08): abandoned at 0-0 at half-time due

### 2017/18

- decidido fora de campo — UWI Humble Lion (2018-01-28): awarded 0-3, originally 0-1
- decidido fora de campo — Portmore United Reno (2018-03-04): awarded 3-0, originally 2-0; Reno had

### 2018/19

- decidido fora de campo — Reno Humble Lion (2019-03-20): awarded 0-3, Reno dns

### 2019/20

- decidido fora de campo — Arnett Gardens Molynes United (2020-02-16): awarded 0-3; originally 2-2, Feb 17]                                               Arnett fielded suspended player
- decidido fora de campo — Harbour View Vere United (2020-02-24): awarded 3-0; originally 2-0

### 2021

- sem ocorrências

### 2022

- decidido fora de campo — Tivoli Gardens Vere United (2022-02-05): awarded 3-0, Vere forfeited

### 2022/23

- Cavalier: um resultado diferente entre os jogos da página e a tabela (vitória a mais e três gols)
- tabela publicada x jogos — jam2023:26: Cavalier tabela [26, 16, 4, 6, 47, 24] jogos [26, 17, 4, 5, 50, 21] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- decidido fora de campo — Chapelton Maroons Mount Pleasant (2023-01-22): awarded 0-3, Maroons dns
- decidido fora de campo — Waterhouse Cavalier (2023-04-23): awarded 0-3 loss against both,

### 2023/24

- decidido fora de campo — Montego Bay United Humble Lion (2024-02-18): awarded 3-0, originally 1-2;

### 2024/25

- decidido fora de campo — Arnett Gardens Portmore United (2025-02-20): awarded 0-3; originally 0-0,

### 2025/26

- abandonado/suspenso, sem valer — Treasure Beach Tivoli Gardens (2026-04-05): abandoned at 2-1 at half-time due

