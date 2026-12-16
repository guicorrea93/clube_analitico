# Campeonato Antiguano (Premier Division de Antígua e Barbuda) — coleta de dados

Gerado por `python coleta/atg-1/importar.py`. Pacote em `data/coleta/atg-1/pacote/`.

**Edições:** 53, uma por título, como a lista de campeões da RSSSF (`antigchamp.html`, 52 títulos de 1961 a 2025/26; os anos "not known", 1968 "not awarded" e 2020/21 e 2021/22 "not held" sem edição), e o campeonato de 2019/20, abandonado sem campeão. Escopo aprovado pelo Guilherme em 16/12/2026 (opção A): de cada página só a Premier Division (as copas, a 2ª e a 3ª divisões, as ligas regionais e as repescagens de acesso e queda ficam de fora). 2026/27, em andamento, fica de fora.

**Edições sem jogos (27) e com parte dos jogos (4):** até 1996/97 só o campeão (1974/75 só a tabela final); 1997/98 e 1998/99 com parte dos jogos; 2011/12 só a tabela.

**Fonte:** RSSSF (`data/coleta/atg-1/rsssf/`). A ESPN não cobre a liga.

**Clubes:** nomes e identidades no começo de `coleta/atg-1/clubes_atg.py` (Parham FC = J and J Construction; Pan Am Jets = Arsenal; Liberta FC dos anos 1980 x Liberta Black Hawks; Goldsmitty = Smitty).

**Pontos:** 3 por vitória (2 na tabela de 1974/75).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1961 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Atomic | lista de campeões da RSSSF (antigchamp.html) |
| 1962 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Pan Am Jets | lista de campeões da RSSSF (antigchamp.html) |
| 1967 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Pan Am Jets | lista de campeões da RSSSF (antigchamp.html) |
| 1969/70 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Empire | lista de campeões da RSSSF (antigchamp.html) |
| 1970/71 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Empire | lista de campeões da RSSSF (antigchamp.html) |
| 1971 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Empire | lista de campeões da RSSSF (antigchamp.html) |
| 1972 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Empire | lista de campeões da RSSSF (antigchamp.html) |
| 1973 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Empire | lista de campeões da RSSSF (antigchamp.html) |
| 1974/75 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Empire | RSSSF (antig74) |
| 1975/76 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Supa Stars | lista de campeões da RSSSF (antigchamp.html) |
| 1976/77 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Supa Stars | lista de campeões da RSSSF (antigchamp.html) |
| 1977/78 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Five Islands | lista de campeões da RSSSF (antigchamp.html) |
| 1978/79 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Empire | lista de campeões da RSSSF (antigchamp.html) |
| 1983 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Lion Hill Spliff | lista de campeões da RSSSF (antigchamp.html) |
| 1983/84 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Villa Lions | lista de campeões da RSSSF (antigchamp.html) |
| 1984/85 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Liberta FC | lista de campeões da RSSSF (antigchamp.html) |
| 1985/86 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Villa Lions | lista de campeões da RSSSF (antigchamp.html) |
| 1986/87 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Liberta FC | lista de campeões da RSSSF (antigchamp.html) |
| 1987/88 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Empire | lista de campeões da RSSSF (antigchamp.html) |
| 1988/89 | 0 | 0 (0) | 0 | 0 | 0 / 0 | SAP | lista de campeões da RSSSF (antigchamp.html) |
| 1989/90 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Parham FC | lista de campeões da RSSSF (antigchamp.html) |
| 1991/92 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Empire | lista de campeões da RSSSF (antigchamp.html) |
| 1993/94 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Lion Hill Spliff | lista de campeões da RSSSF (antigchamp.html) |
| 1994/95 | 0 | 0 (0) | 0 | 0 | 0 / 0 | English Harbour | lista de campeões da RSSSF (antigchamp.html) |
| 1995/96 | 0 | 0 (0) | 0 | 0 | 0 / 0 | English Harbour | lista de campeões da RSSSF (antigchamp.html) |
| 1996/97 | 0 | 0 (0) | 0 | 0 | 0 / 0 | English Harbour | lista de campeões da RSSSF (antigchamp.html) |
| 1997/98 | 10 | 23 (23) | 77 | 0 | 0 / 0 | Empire | RSSSF (antig98) |
| 1998/99 | 10 | 17 (17) | 58 | 0 | 0 / 0 | Empire | lista de campeões da RSSSF (antigchamp.html) |
| 1999/00 | 10 | 67 (67) | 165 | 0 | 1 / 2 | Empire | RSSSF (antig00 + jogos da fase final) |
| 2000/01 | 12 | 104 (104) | 297 | 0 | 0 / 0 | Empire | RSSSF (antig01) |
| 2001/02 | 12 | 90 (90) | 304 | 0 | 0 / 0 | Parham FC | RSSSF (antig02) |
| 2002/03 | 10 | 88 (90) | 313 | 0 | 0 / 1 | Parham FC | RSSSF (antig03) |
| 2003/04 | 8 | 56 (56) | 177 | 134 | 1 / 0 | Bassa | RSSSF (antig04) |
| 2004/05 | 8 | 84 (84) | 307 | 223 | 0 / 1 | Bassa | RSSSF (antig05) |
| 2005/06 | 10 | 91 (90) | 238 | 178 | 0 / 1 | SAP | RSSSF (antig06) |
| 2006/07 | 10 | 91 (90) | 234 | 0 | 1 / 0 | Bassa | RSSSF (antig07) |
| 2007/08 | 10 | 90 (90) | 252 | 124 | 1 / 0 | Bassa | RSSSF (antig08) |
| 2008/09 | 10 | 91 (90) | 280 | 205 | 1 / 0 | SAP | RSSSF (antig09) |
| 2009/10 | 10 | 90 (90) | 293 | 255 | 1 / 0 | Bassa | RSSSF (antig2010) |
| 2010/11 | 10 | 90 (90) | 289 | 241 | 1 / 0 | Parham FC | RSSSF (antig2011) |
| 2011/12 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Old Road | RSSSF (antig2012) |
| 2012/13 | 10 | 90 (90) | 307 | 0 | 1 / 0 | Old Road | RSSSF (antig2013) |
| 2013/14 | 10 | 90 (90) | 292 | 0 | 1 / 0 | SAP | RSSSF (antig2014) |
| 2014/15 | 10 | 90 (90) | 268 | 0 | 1 / 0 | Parham FC | RSSSF (antig2015) |
| 2015/16 | 10 | 91 (90) | 304 | 0 | 1 / 0 | Hoppers | RSSSF (antig2016) |
| 2016/17 | 10 | 90 (90) | 292 | 0 | 1 / 0 | Parham FC | RSSSF (antig2017) |
| 2017/18 | 10 | 90 (90) | 265 | 0 | 1 / 0 | Hoppers | RSSSF (antig2018) |
| 2018/19 | 10 | 90 (90) | 283 | 0 | 1 / 0 | Liberta Black Hawks | RSSSF (antig2019) |
| 2019/20 | 10 | 80 (80) | 257 | 0 | 0 / 0 | None | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2022/23 | 16 | 144 (143) | 569 | 0 | 5 / 0 | Grenades | RSSSF (antig2023) |
| 2023/24 | 15 | 136 (135) | 509 | 0 | 4 / 0 | All Saints United | RSSSF (antig2024) |
| 2024/25 | 14 | 133 (133) | 500 | 0 | 3 / 0 | All Saints United | RSSSF (antig2025) |
| 2025/26 | 12 | 132 (132) | 533 | 0 | 1 / 0 | Grenades | RSSSF (antig2026) |

## Conferência e correções, edição a edição

### 1961

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1962

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1967

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1969/70

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1970/71

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1971

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1972

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1973

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1974/75

- só a tabela final da página (antig74), com os nomes dos patrocinadores (Instrade Empire, National Supastars, Seejay Hoppers...); 2 pontos por vitória
- só a tabela final da página (antig74), sem os jogos

### 1975/76

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1976/77

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1977/78

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1978/79

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1983

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1983/84

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1984/85

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1985/86

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1986/87

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1987/88

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1988/89

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1989/90

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1991/92

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1993/94

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1994/95

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1995/96

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1996/97

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1997/98

- a página começa na 11ª rodada: só parte dos jogos; a classificação é a tabela final da página, que só tem os números de parte dos clubes (o English Harbour, 2º, só com os pontos)
- decidido fora de campo — English Harbour Empire (s/d): abandoned at 1-0 in 89'; awarded 3-0

### 1998/99

- "Partial Results": só parte dos jogos e uma tabela de 20/11 (6 das 18 rodadas, fora da classificação); campeão Empire e vice Parham ("Runners-up" da página); rebaixados Attackers e Glanvilles
- tabela antig99:40 fora da conferência: tabela de 20/11/1998, com 6 das 18 rodadas: não é a classificação (a página dá o campeão, o vice, os rebaixados e os promovidos)
- decidido fora de campo — Liberta Black Hawks English Harbour (1998-10-24): originally 2-1, awarded 0-2 to English
- decidido fora de campo — Parham FC Liberta Black Hawks (s/d): awraded 2-0 to Parham, originally draw

### 1999/00

- 1ª fase em dois grupos de cinco, com jogos entre os grupos ("inter-group"); a página dá algumas rodadas sem os gols ("[*i] w/o goals rd i": vitórias "bt"/"lt" e empates "drw"): os empates sem placar ficam de fora, e as tabelas dos grupos, que os contam, divergem (Empire, Jennings United, English Harbour e Parham)
- 2ª fase ("Second Stage") entre os quatro primeiros e três finais (a 1ª abandonada duas vezes, por falta de luz; o 3-0 dado ao English Harbour foi revogado), com o Empire campeão
- tabela publicada x jogos — antig00:20: Empire tabela [13, 9, 4, 0, 24, 7] jogos [12, 9, 3, 0, 24, 7] — a outra tabela publicada (antig00) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — antig00:20: Jennings United tabela [13, 4, 6, 3, 13, 13] jogos [12, 4, 5, 3, 13, 13] — a outra tabela publicada (antig00) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — antig00:31: English Harbour tabela [13, 6, 4, 3, 13, 14] jogos [7, 4, 1, 2, 7, 8] — a outra tabela publicada (antig00) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — antig00:31: Parham FC tabela [13, 5, 5, 3, 19, 8] jogos [6, 2, 2, 2, 12, 4] — a outra tabela publicada (antig00) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — antig00:31: SAP tabela [12, 5, 2, 5, 18, 19] jogos [6, 3, 1, 2, 12, 14] — faltam 6 jogo(s) do clube na página
- tabela publicada x jogos — antig00:31: Lion Hill Spliff tabela [12, 2, 6, 4, 6, 9] jogos [4, 1, 1, 2, 4, 5] — faltam 8 jogo(s) do clube na página
- tabela publicada x jogos — antig00:31: Liberta Black Hawks tabela [13, 2, 6, 5, 6, 12] jogos [3, 0, 1, 2, 0, 4] — a diferença vem de Parham FC x Liberta Black Hawks (1999-11-06), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- vitória do mandante sem placar conhecido — Empire Old Road (s/d)
- vitória do visitante sem placar conhecido — Lion Hill Spliff Old Road (1999-10-17)
- vitória do visitante sem placar conhecido — Bassa Parham FC (1999-10-17)
- vitória do visitante sem placar conhecido — Villa Lions Lion Hill Spliff (s/d)
- decidido fora de campo — Parham FC Liberta Black Hawks (1999-11-06): players of Liberta were mostly in dressing
- vitória do mandante sem placar conhecido — English Harbour Parham FC (1999-12-02)
- vitória do mandante sem placar conhecido — Empire Parham FC (s/d)
- vitória do mandante sem placar conhecido — English Harbour Jennings United (s/d)
- abandonado/suspenso, sem valer — Empire English Harbour (1999-12-26): abandoned at 1-1 in 90' due to darkness;
- abandonado/suspenso, sem valer — English Harbour Empire (2000-01-02): An Empire fan switched off the light, upon which the match was abandoned;

### 2000/01

- a página tem 104 dos 132 jogos (a tabela final, de 22 jogos por clube, é a classificação)
- vitória do mandante sem placar conhecido — Old Road Future Stars (s/d)
- vitória do visitante sem placar conhecido — Police (Antígua) SAP (s/d)
- vitória do visitante sem placar conhecido — English Harbour Empire (s/d)
- vitória do mandante sem placar conhecido — Bassa Bullets (2000-10-15)
- vitória do mandante sem placar conhecido — Future Stars Jennings United (2000-10-15)
- vitória do mandante sem placar conhecido — Lion Hill Spliff Villa Lions (2000-10-15)
- vitória do visitante sem placar conhecido — Bassa Empire (2000-10-20)
- vitória do mandante sem placar conhecido — Old Road Lion Hill Spliff (2000-10-20)
- vitória do mandante sem placar conhecido — SAP Future Stars (2000-10-20)
- vitória do mandante sem placar conhecido — Parham FC English Harbour (2000-10-20)
- vitória do visitante sem placar conhecido — Police (Antígua) Future Stars (s/d)
- vitória do mandante sem placar conhecido — Bassa Jennings United (2000-11-03)
- vitória do visitante sem placar conhecido — SAP Bullets (2000-11-03)
- vitória do mandante sem placar conhecido — Empire Lion Hill Spliff (2000-11-03)
- vitória do mandante sem placar conhecido — Lion Hill Spliff Bullets (2000-11-17)
- vitória do visitante sem placar conhecido — Parham FC SAP (2000-11-17)
- vitória do visitante sem placar conhecido — Bassa English Harbour (2000-11-17)
- vitória do visitante sem placar conhecido — Old Road Bassa (s/d)
- vitória do mandante sem placar conhecido — English Harbour Lion Hill Spliff (2000-12-16)
- vitória do mandante sem placar conhecido — Bullets Lion Hill Spliff (2001-01-07)
- vitória do mandante sem placar conhecido — Empire Parham FC (2001-01-12)
- decidido fora de campo — Empire Bassa (2001-02-15): awarded 0-3; originally 5-2; ineligible
- decidido fora de campo — Empire Lion Hill Spliff (2001-02-17): awarded 0-3; originally 9-1; ineligible
- vitória do visitante sem placar conhecido — Police (Antígua) Parham FC (2001-02-17)
- vitória do visitante sem placar conhecido — Jennings United Bassa (2001-02-17)

### 2001/02

- a página tem 90 dos 132 jogos (a tabela final, de 22 jogos por clube, é a classificação)
- vitória do mandante sem placar conhecido — Empire Jennings United (s/d)
- vitória do mandante sem placar conhecido — Hoppers Freemansville (s/d)
- vitória do mandante sem placar conhecido — Parham FC Bullets (s/d)
- vitória do visitante sem placar conhecido — Freemansville English Harbour (s/d)
- vitória do visitante sem placar conhecido — Bullets Empire (s/d)
- vitória do visitante sem placar conhecido — SAP Hoppers (s/d)
- vitória do visitante sem placar conhecido — Villa Lions Parham FC (s/d)
- vitória do mandante sem placar conhecido — Freemansville Old Road (s/d)
- vitória do mandante sem placar conhecido — SAP Jennings United (s/d)
- vitória do visitante sem placar conhecido — Bassa Empire (s/d)
- vitória do mandante sem placar conhecido — Freemansville Bassa (2001-12-26)
- vitória do mandante sem placar conhecido — Villa Lions Bullets (2002-01-24)
- vitória do visitante sem placar conhecido — Bullets Parham FC (s/d)

### 2002/03

- Freemansville x English Harbour e Bassa x Villa Lions "drw" (empates sem placar): ficam de fora, e a tabela, que os conta, diverge dos quatro clubes em um empate
- tabela publicada x jogos — antig03:14: English Harbour tabela [18, 9, 4, 5, 30, 29] jogos [17, 9, 3, 5, 30, 29] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — antig03:14: Bassa tabela [18, 7, 2, 9, 32, 32] jogos [17, 7, 1, 9, 32, 32] — a diferença vem de Freemansville x Bassa (2002-11-27), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — antig03:14: Freemansville tabela [18, 6, 4, 8, 21, 25] jogos [17, 6, 3, 8, 21, 25] — a diferença vem de Freemansville x Bassa (2002-11-27), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — antig03:14: Villa Lions tabela [18, 4, 4, 10, 22, 30] jogos [17, 4, 3, 10, 22, 30] — faltam 1 jogo(s) do clube na página
- vitória do visitante sem placar conhecido — Freemansville Bassa (2002-11-27)
- vitória do mandante sem placar conhecido — Freemansville Lion Hill Spliff (2002-12-07)
- vitória do visitante sem placar conhecido — Liberta Black Hawks English Harbour (2002-12-14)

### 2003/04

- vitória do visitante sem placar conhecido — Police (Antígua) Bassa (2004-01-07)

### 2004/05

- o jogo de abertura (Empire 0-3 Hoppers) é o da 5ª rodada, que a página repete: entra uma vez
- Villa Lions e SAP divergem da tabela em um gol (a página não diz qual placar está errado)
- tabela publicada x jogos — antig05:16: Villa Lions tabela [21, 8, 4, 9, 42, 45] jogos [21, 8, 4, 9, 42, 46] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — antig05:16: SAP tabela [21, 8, 2, 11, 42, 49] jogos [21, 8, 2, 11, 43, 49] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- decidido fora de campo — English Harbour Hoppers (2004-12-23): awarded 0-3; English Harbour did not

### 2005/06

- a tabela diverge dos jogos nos gols de Empire, Parham, Villa Lions e Hoppers ("missing goals Dec 30" e placares da página que não fecham com a tabela)
- tabela publicada x jogos — antig06:16: Hoppers tabela [18, 11, 2, 5, 33, 16] jogos [18, 11, 2, 5, 33, 17] — a diferença vem de Hoppers x Wadadli (2005-11-20), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — antig06:16: Empire tabela [18, 10, 2, 6, 37, 27] jogos [18, 10, 2, 6, 33, 23] — a diferença vem de Villa Lions x Empire (2005-11-19), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — antig06:16: Parham FC tabela [18, 7, 4, 7, 16, 15] jogos [18, 7, 4, 7, 13, 14] — a diferença vem de Parham FC x Villa Lions (2005-10-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — antig06:16: Villa Lions tabela [18, 7, 3, 8, 21, 23] jogos [18, 7, 3, 8, 14, 21] — a diferença vem de Parham FC x Villa Lions (2005-10-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — antig06:16: Old Road tabela [18, 6, 2, 10, 27, 41] jogos [18, 6, 2, 10, 27, 40] — a diferença vem de Old Road x Wadadli (2005-12-03), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — antig06:16: Wadadli tabela [18, 5, 2, 11, 17, 34] jogos [18, 5, 2, 11, 14, 29] — a diferença vem de Hoppers x Wadadli (2005-11-20), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — antig06:16: West Ham (Antígua) tabela [18, 1, 1, 16, 14, 49] jogos [18, 1, 1, 16, 13, 43] — a diferença vem de Villa Lions x West Ham (Antígua) (2005-12-03), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- abandonado/suspenso, sem valer — Parham FC Villa Lions (2005-10-09): abandoned at 0-0 in 64' due to
- vitória do mandante sem placar conhecido — Villa Lions Parham FC (2005-11-11)
- vitória do mandante sem placar conhecido — Villa Lions Empire (2005-11-19)
- vitória do mandante sem placar conhecido — Hoppers Wadadli (2005-11-20)
- vitória do visitante sem placar conhecido — Old Road Wadadli (2005-12-03)
- vitória do mandante sem placar conhecido — Villa Lions West Ham (Antígua) (2005-12-03)
- vitória do mandante sem placar conhecido — Empire Wadadli (s/d)
- vitória do visitante sem placar conhecido — West Ham (Antígua) Parham FC (s/d)
- vitória do visitante sem placar conhecido — West Ham (Antígua) Old Road (2005-12-30)

### 2006/07

- não jogado — Parham FC Freemansville (2006-10-20): annulled
- decidido fora de campo — Freemansville Parham FC (2007-02-10): awarded 3-0; abandoned at 2-1 in

### 2007/08

- decidido fora de campo — Villa Lions Potters Tigers (2008-02-23): awarded 3-0, Potters dns

### 2008/09

- decidido fora de campo — Old Road Empire (2009-01-02): awarded 3-0; originally 1-3, Empire
- abandonado/suspenso, sem valer — SAP Bassa (2009-01-11): abandoned at 3-2 in 81' due to

### 2009/10

- vitória do visitante sem placar conhecido — Smitty All Saints United (2009-12-05)

### 2010/11

- sem ocorrências

### 2011/12

- só a tabela final da página (antig2012), sem os jogos
- só a tabela final da página (antig2012), sem os jogos

### 2012/13

- sem ocorrências

### 2013/14

- sem ocorrências

### 2014/15

- decidido fora de campo — Fort Road SAP (2014-11-30): awarded 3-0; originally 0-3, SAP
- decidido fora de campo — Grenades Five Islands (2015-01-24): awarded 0-3; originally 3-0, Grenades Jan 25]                                       fielded suspended player
- decidido fora de campo — Hoppers Urlings (2015-01-24): awarded 3-0; originally 3-1, Urlings

### 2015/16

- abandonado/suspenso, sem valer — Hoppers Fort Road (2015-10-24): abandoned at 0-0 at half-time due to rain

### 2016/17

- decidido fora de campo — Tryum Liberta Black Hawks (2016-12-26): awarded 3-0; originally 1-2,
- decidido fora de campo — Parham FC Tryum (2017-01-02): awarded 3-0, originally 1-0

### 2017/18

- decidido fora de campo — Parham FC Old Road (2017-12-26): awarded 3-0, originally 1-2

### 2018/19

- sem ocorrências

### 2019/20

- abandonado em 2020 (pandemia de covid-19) com 16 rodadas jogadas, sem campeão; a classificação é a "Table at abandonment"

### 2022/23

- decidido fora de campo — SAP Blue Jays (2022-11-26): awarded 3-0, originally 1-2
- decidido fora de campo — All Saints United Liberta Black Hawks (2022-11-26): awarded 3-0, Liberta forfeited
- decidido fora de campo — Ottos Rangers Liberta Black Hawks (2022-12-04): awarded 3-0, Liberta forfeited
- decidido fora de campo — Blue Jays All Saints United (2023-01-22): awarded 0-3, Blue Jays forfeited
- não jogado — Old Road Tryum (2023-04-22): match cancelled

### 2023/24

- abandonado/suspenso, sem valer — John Hughes Green City (2024-04-21): abandoned at 0-0 due to waterlogged pitch

### 2024/25

- sem ocorrências

### 2025/26

- decidido fora de campo — All Saints United Old Road (2026-03-28): awarded 3-0, Old Road forfeited
- decidido fora de campo — Potters Tigers John Hughes (2026-04-05): awarded 3-0
- decidido fora de campo — Old Road Grenades (2026-04-29): awarded 0-3

