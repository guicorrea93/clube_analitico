# Campeonato Surinamês — coleta de dados

Gerado por `python coleta/sur-1/importar.py`. Pacote em `data/coleta/sur-1/pacote/`.

**Edições:** 89, uma por temporada da lista de campeões da RSSSF (`surichamp.html`, 83 títulos de 1923/24 a 2025/26). Escopo decidido em 02/12/2026: a liga da federação oficial (S.V.B., filiada à FIFA), do primeiro campeonato completo (1923/24) em diante; sem campeão os torneios não terminados, anulados ou sem título atribuído (1929, 1941/42, 1955, 1958, 1960, 2019/20). Ficam fora as tentativas anteriores (1914/15, 1919, 1921), os títulos da R.K.S.C. (1922 e 1923, não oficiais) e as ligas das federações rivais (K.V.B./N.G.V.B. 1924-1955, U.V.V. 1932/33). Nos títulos que outras fontes dão a mais (Robinhood 28, Transvaal 20), segue a RSSSF, que os conferiu nos jornais da época.

**Edições sem jogos (8) e com jogos incompletos (46):** até os anos 1990 a RSSSF quase sempre só tem os resultados conhecidos ("Known results") e a tabela final, às vezes só com os primeiros; de 1999/00 a 2005/06 faltam rodadas. Os jogos que a página traz ficam; a classificação é a da página. Ficam fora os torneios entre os primeiros depois da liga (Sterrentoernooi, Vierhoekstoernooi), as copas e a repescagem com os clubes da 2ª divisão; os desempates do título, do 2º lugar e do rebaixamento entre clubes da liga ficam, como fases.

**Fontes:** RSSSF (`data/coleta/sur-1/rsssf/`). A ESPN não cobre a liga.

**Clubes:** nomes e identidades no começo de `coleta/sur-1/clubes_sur.py`. Homônimos com a cidade: Transvaal, M.V.V., Velocitas, Xerxes, Atlas, Ajax, Arsenal, Go Ahead, Stormvogels, Hollandia, Hercules, Barcelona, Cruzeiro e Cosmos "de Paramaribo"; Remo e Santos "de Nickerie".

**Pontos:** 2 ou 3 por vitória conforme a tabela publicada de cada temporada.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1923/24 | 8 | 42 (42) | 62 | 0 | 1 / 0 | Olympia | RSSSF (suri24) |
| 1925 | 5 | 21 (20) | 35 | 0 | 1 / 0 | Transvaal de Paramaribo | RSSSF (suri25) |
| 1926 | 6 | 13 (13) | 13 | 0 | 1 / 0 | Ajax de Paramaribo | RSSSF (suri26) |
| 1928 | 8 | 12 (12) | 27 | 0 | 0 / 0 | Ajax de Paramaribo | lista de campeões da RSSSF (campeão e vice) |
| 1929 | 7 | 10 (10) | 20 | 0 | 0 / 0 | None | - |
| 1930/31 | 6 | 15 (12) | 35 | 0 | 1 / 0 | Blauw-Wit-Excelsior | RSSSF (suri31) |
| 1932 | 7 | 21 (21) | 66 | 0 | 0 / 1 | Cicerone | RSSSF (suri32) |
| 1933 | 7 | 17 (17) | 46 | 0 | 1 / 0 | Cicerone | RSSSF (suri33) |
| 1934 | 10 | 46 (45) | 154 | 0 | 1 / 0 | Cicerone | RSSSF (suri34) |
| 1935 | 10 | 37 (36) | 104 | 0 | 1 / 0 | Cicerone | RSSSF (suri35) |
| 1936/37 | 9 | 26 (26) | 64 | 0 | 0 / 0 | Voorwaarts | RSSSF (suri36) |
| 1937 | 9 | 17 (17) | 36 | 0 | 0 / 0 | Transvaal de Paramaribo | RSSSF (suri37) |
| 1939/40 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Arsenal de Paramaribo | lista de campeões da RSSSF (campeão e vice) |
| 1940/41 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Voorwaarts | lista de campeões da RSSSF (campeão e vice) |
| 1941/42 | 0 | 0 (0) | 0 | 0 | 0 / 0 | None | - |
| 1946 | 0 | 0 (0) | 0 | 0 | 0 / 0 | M.V.V. de Paramaribo | lista de campeões da RSSSF (campeão e vice) |
| 1947-50 | 17 | 25 (25) | 74 | 0 | 0 / 0 | M.V.V. de Paramaribo | lista de campeões da RSSSF (campeão e vice) |
| 1950/51 | 7 | 42 (42) | 212 | 0 | 1 / 0 | Transvaal de Paramaribo | RSSSF (suri51) |
| 1952 | 8 | 23 (23) | 113 | 0 | 0 / 0 | Voorwaarts | RSSSF (suri52) |
| 1953 | 6 | 21 (21) | 102 | 0 | 0 / 0 | Robinhood | RSSSF (suri53) |
| 1954/55 | 6 | 29 (29) | 152 | 0 | 0 / 0 | Robinhood | RSSSF (suri54) |
| 1955 | 0 | 0 (0) | 0 | 0 | 0 / 0 | None | - |
| 1955/56 | 10 | 33 (33) | 141 | 0 | 0 / 0 | Robinhood | RSSSF (suri55, Top Final Table) |
| 1956 | 6 | 21 (21) | 90 | 0 | 0 / 0 | Robinhood | RSSSF (suri56, tabela parcial) |
| 1957/58 | 6 | 6 (6) | 30 | 0 | 0 / 0 | Voorwaarts | RSSSF (suri57, tabela parcial) |
| 1958 | 6 | 17 (17) | 66 | 0 | 1 / 0 | None | RSSSF (suri58) |
| 1959 | 7 | 25 (25) | 90 | 0 | 0 / 0 | Robinhood | RSSSF (suri59) |
| 1960 | 7 | 14 (14) | 48 | 0 | 0 / 0 | None | calculada (fase alcançada, pontos, saldo, gols pró) |
| 1961 | 9 | 58 (58) | 223 | 0 | 0 / 0 | Leo Victor | RSSSF (suri61) |
| 1962 | 8 | 55 (55) | 175 | 0 | 0 / 0 | Transvaal de Paramaribo | calculada (fase alcançada, pontos, saldo, gols pró) |
| 1963/64 | 9 | 73 (73) | 293 | 1 | 1 / 0 | Leo Victor | RSSSF (suri63 + jogos da fase final) |
| 1964 | 9 | 23 (23) | 101 | 0 | 0 / 0 | Robinhood | RSSSF (suri64) |
| 1965 | 9 | 16 (16) | 68 | 0 | 0 / 0 | Transvaal de Paramaribo | lista de campeões (RSSSF e Wikipédia) |
| 1966 | 9 | 17 (17) | 67 | 0 | 0 / 0 | Transvaal de Paramaribo | lista de campeões (RSSSF e Wikipédia) |
| 1967 | 9 | 20 (20) | 70 | 0 | 0 / 0 | Transvaal de Paramaribo | lista de campeões (RSSSF e Wikipédia) |
| 1968 | 9 | 20 (20) | 70 | 0 | 0 / 0 | Transvaal de Paramaribo | lista de campeões (RSSSF e Wikipédia) |
| 1969 | 9 | 39 (39) | 147 | 0 | 0 / 0 | Transvaal de Paramaribo | RSSSF (suri69) |
| 1970 | 9 | 25 (25) | 91 | 0 | 0 / 0 | Transvaal de Paramaribo | RSSSF (suri70) |
| 1971 | 9 | 22 (22) | 75 | 0 | 0 / 0 | Robinhood | RSSSF (suri71, Top Final Table) |
| 1973/74 | 10 | 30 (30) | 107 | 0 | 0 / 0 | Transvaal de Paramaribo | RSSSF (suri73) |
| 1974 | 10 | 92 (92) | 271 | 0 | 0 / 0 | Transvaal de Paramaribo | RSSSF (suri74) |
| 1975/76 | 10 | 69 (69) | 229 | 0 | 0 / 0 | Robinhood | RSSSF (suri75, Top Final Table) |
| 1976/77 | 10 | 24 (24) | 87 | 0 | 0 / 0 | Robinhood | RSSSF (suri76) |
| 1977/78 | 10 | 27 (27) | 81 | 1 | 0 / 0 | Voorwaarts | RSSSF (suri77) |
| 1978 | 10 | 25 (25) | 88 | 0 | 0 / 0 | Leo Victor | RSSSF (suri78) |
| 1979/80 | 10 | 19 (19) | 77 | 0 | 0 / 0 | Robinhood | RSSSF (suri79) |
| 1980/81 | 10 | 20 (20) | 54 | 0 | 0 / 0 | Robinhood | RSSSF (suri80) |
| 1981/82 | 10 | 21 (21) | 59 | 0 | 0 / 0 | Robinhood | RSSSF (suri81) |
| 1982/83 | 10 | 20 (20) | 46 | 0 | 0 / 0 | Leo Victor | lista de campeões (RSSSF e Wikipédia) |
| 1983/84 | 10 | 19 (19) | 51 | 0 | 0 / 0 | Robinhood | RSSSF (suri83) |
| 1984 | 10 | 19 (19) | 56 | 0 | 0 / 0 | Robinhood | RSSSF (suri84) |
| 1985/86 | 10 | 19 (19) | 62 | 0 | 0 / 0 | Robinhood | RSSSF (suri85) |
| 1986 | 10 | 20 (20) | 66 | 0 | 0 / 0 | Robinhood | RSSSF (suri86) |
| 1987/88 | 11 | 21 (21) | 94 | 0 | 0 / 0 | Robinhood | RSSSF (suri87) |
| 1988 | 10 | 19 (19) | 48 | 0 | 0 / 0 | Robinhood | RSSSF (suri88) |
| 1989/90 | 10 | 18 (18) | 40 | 0 | 0 / 0 | Robinhood | RSSSF (suri89) |
| 1990/91 | 6 | 7 (7) | 11 | 0 | 0 / 0 | Transvaal de Paramaribo | lista de campeões da RSSSF (campeão e vice) |
| 1991/92 | 10 | 2 (2) | 6 | 0 | 0 / 0 | Transvaal de Paramaribo | RSSSF (suri91) |
| 1992/93 | 10 | 3 (3) | 11 | 0 | 0 / 0 | Leo Victor | RSSSF (suri92) |
| 1993/94 | 10 | 1 (1) | 7 | 0 | 0 / 0 | Robinhood | RSSSF (suri93) |
| 1994/95 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Robinhood | RSSSF (suri95) |
| 1995/96 | 10 | 135 (135) | 360 | 0 | 1 / 0 | Transvaal de Paramaribo | RSSSF (suri96) |
| 1997 | 10 | 135 (135) | 312 | 0 | 1 / 0 | Transvaal de Paramaribo | RSSSF (suri97) |
| 1998/99 | 10 | 125 (125) | 376 | 0 | 0 / 0 | S.N.L. | calculada (fase alcançada, pontos, saldo, gols pró) |
| 1999/00 | 14 | 115 (115) | 395 | 0 | 0 / 0 | Transvaal de Paramaribo | RSSSF (suri00) |
| 2001/02 | 21 | 197 (197) | 653 | 1 | 0 / 0 | Voorwaarts | RSSSF (suri01) |
| 2002/03 | 14 | 174 (174) | 618 | 1 | 0 / 0 | FCS Nacional | RSSSF (suri03) |
| 2003/04 | 13 | 156 (156) | 593 | 284 | 1 / 0 | Walking Bout Company | RSSSF (suri04) |
| 2004/05 | 14 | 182 (182) | 598 | 309 | 1 / 0 | Robinhood | RSSSF (suri05) |
| 2005/06 | 14 | 183 (183) | 613 | 1 | 0 / 0 | Walking Bout Company | RSSSF (suri06) |
| 2006/07 | 13 | 157 (157) | 554 | 146 | 0 / 1 | Inter Moengotapoe | RSSSF (suri07) |
| 2007/08 | 12 | 133 (133) | 407 | 221 | 1 / 0 | Inter Moengotapoe | RSSSF (suri08) |
| 2008/09 | 11 | 111 (110) | 428 | 26 | 1 / 0 | Walking Bout Company | RSSSF (suri09) |
| 2009/10 | 10 | 91 (81) | 265 | 43 | 1 / 0 | Inter Moengotapoe | RSSSF (suri2010) |
| 2010/11 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Inter Moengotapoe | RSSSF (suri2011) |
| 2011/12 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Robinhood | RSSSF (suri2012) |
| 2012/13 | 10 | 91 (90) | 308 | 0 | 1 / 0 | Inter Moengotapoe | RSSSF (suri2013) |
| 2013/14 | 10 | 92 (91) | 323 | 0 | 1 / 0 | Inter Moengotapoe | RSSSF (suri2014) |
| 2014/15 | 10 | 91 (90) | 321 | 0 | 1 / 0 | Inter Moengotapoe | RSSSF (suri2015) |
| 2015/16 | 10 | 90 (89) | 305 | 0 | 1 / 0 | Inter Moengotapoe | RSSSF (suri2016) |
| 2016/17 | 12 | 133 (133) | 446 | 0 | 1 / 0 | Inter Moengotapoe | RSSSF (suri2017 + jogos da fase final) |
| 2017/18 | 13 | 160 (157) | 559 | 0 | 1 / 0 | Robinhood | RSSSF (suri2018) |
| 2018/19 | 16 | 242 (239) | 887 | 0 | 1 / 0 | Inter Moengotapoe | RSSSF (suri2019) |
| 2019/20 | 14 | 78 (78) | 273 | 0 | 0 / 0 | None | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2022 | 12 | 132 (132) | 550 | 436 | 1 / 0 | Robinhood | RSSSF (suri2022) |
| 2023 | 13 | 156 (156) | 600 | 0 | 1 / 0 | Robinhood | RSSSF (suri2023) |
| 2024 | 10 | 95 (95) | 308 | 2 | 1 / 0 | Robinhood | RSSSF (suri2024 + jogos da fase final) |
| 2025 | 10 | 101 (100) | 307 | 0 | 1 / 0 | Inter Moengotapoe | RSSSF (suri2025 + jogos da fase final) |
| 2025/26 | 9 | 118 (118) | 378 | 0 | 1 / 0 | Broki | RSSSF (suri2026 + jogos da fase final) |

## Conferência e correções, edição a edição

### 1923/24

- anulado — Olympia 5-0 U.D.I. (1923-08-05): annulled, replayed Dec 30
- anulado — Excelsior de Paramaribo 0-0 Imperator (1923-08-12): annulled
- anulado — Olympia 7-0 Imperator (1923-09-09): annulled
- anulado — Excelsior de Paramaribo 1-0 Imperator (1923-09-23): annulled
- anulado — U.D.I. 5-1 Imperator (1923-10-07): annulled
- abandonado/suspenso, sem valer — Blauw-Wit Ajax de Paramaribo (1923-08-17): abandoned after 20 due to bad weather

### 1925

- não jogado — Excelsior de Paramaribo Transvaal de Paramaribo (1925-12-27): postponed due to visit Moengo club Fearless
- decidido fora de campo — Excelsior de Paramaribo Transvaal de Paramaribo (1926-01-03): awarded 0-5; Excelsior dns

### 1926

- o empate Blauw-Wit x M.V.V. de 7 de novembro não tem placar na página ("drw"): entra como empate sem placar conhecido (a tabela o conta; revisão de 24/12)
- Excelsior e Transvaal desistiram e tiveram todos os resultados anulados (o 5-0 dado ao Ajax sobre o Transvaal também): ficam no fim, sem números e sem a marca de rebaixado, pois foram readmitidos em abril de 1927 (RC5-117)
- corrigido — Ajax de Paramaribo x Transvaal de Paramaribo (1926-09-26): o 5-0 dado ao Ajax foi anulado com os outros resultados do Transvaal, que desistiu («all results annulled»): fica fora da soma
- anulado — Ajax de Paramaribo 2-0 Excelsior de Paramaribo (1926-07-18): annulled
- anulado — M.V.V. de Paramaribo 1-0 Transvaal de Paramaribo (1926-08-01): annulled
- anulado — Excelsior de Paramaribo 0-2 M.V.V. de Paramaribo (1926-08-15): annulled
- anulado — Voorwaarts 3-2 Transvaal de Paramaribo (1926-08-22): annulled
- não jogado — Excelsior de Paramaribo Blauw-Wit (1926-09-05)
- anulado — Ajax de Paramaribo Transvaal de Paramaribo (1926-09-26): annulled; awarded 5-0, Transvaal dns
- empate sem placar conhecido — Blauw-Wit M.V.V. de Paramaribo (1926-11-07)
- não jogado — Blauw-Wit Transvaal de Paramaribo (1926-11-28)

### 1928

- sem ocorrências

### 1929

- anulado — M.V.V. de Paramaribo 1-1 Transvaal de Paramaribo (1929-03-17): annulled
- anulado — Excelsior de Paramaribo 2-1 Voorwaarts (1929-06-23): annulled
- anulado — Excelsior de Paramaribo 2-2 Go Ahead de Paramaribo (1929-08-04): annulled

### 1930/31

- não jogado — Transvaal de Paramaribo Velocitas de Paramaribo (1931-03-08)
- não jogado — Velocitas de Paramaribo Blauw-Wit-Excelsior (1931-03-08)
- não jogado — Voorwaarts Transvaal de Paramaribo (1931-03-08)

### 1932

- Cicerone e Transvaal com dois gols de diferença entre os jogos e a tabela: a página dá Transvaal 1-5 Cicerone e a tabela conta o jogo como 1-3
- tabela publicada x jogos — suri32:16: Cicerone tabela [6, 4, 1, 1, 15, 6] jogos [6, 4, 1, 1, 17, 6] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — suri32:16: Transvaal de Paramaribo tabela [6, 1, 2, 3, 9, 16] jogos [6, 1, 2, 3, 9, 14] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1933

- anulado — Velocitas de Paramaribo 1-9 Cicerone (1933-03-05): annulled
- anulado — M.V.V. de Paramaribo 8-0 Velocitas de Paramaribo (1933-04-02): annulled

### 1934

- abandonado/suspenso, sem valer — Stormvogels de Paramaribo M.V.V. de Paramaribo (1934-02-25): abandoned in 3 due to injury Den Helden (M.V.V.)
- decidido fora de campo — Swift De Roode Duivels (1934-04-02): awarded 5-0; D.R.D. walked off at 5-1

### 1935

- a vitória do Cicerone sobre o M.V.V. não tem placar na página ("bt"): entra como vitória sem placar conhecido; a página avisa que faltam os gols de um jogo do Cicerone e de um do M.V.V.
- vitória do mandante sem placar conhecido — Cicerone M.V.V. de Paramaribo (s/d)
- não jogado — Paramount Jong Ajax (1935-09-29)

### 1936/37

- anulado — El Deportivo 2-0 Paramount (1937-02-16): later annulled
- anulado — M.V.V. de Paramaribo 1-1 El Deportivo (1937-03-01): later annulled
- anulado — Jong Ajax 2-1 Transvaal de Paramaribo (1937-03-22): later annulled
- anulado — Jong Ajax 0-4 Cicerone (1937-03-29): later annulled
- anulado — Jong Ajax 1-0 M.V.V. de Paramaribo (1937-05-31): later annulled
- decidido fora de campo — Cicerone Voorwaarts (1937-12-15): Cicerone dns; presumably awarded 0-5
- vitória do visitante sem placar conhecido — M.V.V. de Paramaribo Voorwaarts (1937-12-18)
- empate sem placar conhecido — Go Ahead de Paramaribo Paramount (1937-12-27)
- vitória do mandante sem placar conhecido — M.V.V. de Paramaribo P.V.V. (1937-12-29)

### 1937

- vitória do mandante sem placar conhecido — Voorwaarts Go Ahead de Paramaribo (1937-07-04)
- não jogado — Remo de Nickerie Transvaal de Paramaribo (1937-07-09)
- anulado — M.V.V. de Paramaribo 0-3 Voorwaarts (1937-07-13): annulled; M.V.V. played under protest
- não jogado — M.V.V. de Paramaribo Voorwaarts (1937-07-27): replay Jul 13

### 1939/40

- sem página da RSSSF: só o campeão e o vice da lista

### 1940/41

- sem página da RSSSF: só o campeão e o vice da lista

### 1941/42

- sem página da RSSSF: só o campeão e o vice da lista

### 1946

- a página da RSSSF só tem o campeão

### 1947-50

- sem ocorrências

### 1950/51

- P.V.V. sem a marca de rebaixado: perdeu a repescagem para o Xerxes, que subiu, mas a página diz que «P.V.V. remained at the top level» (joga 1952; RC5-114)
- corrigido — Transvaal de Paramaribo x None (1951-06-24): jogo de homenagem ("Erewedstrijd") do Transvaal contra a seleção da S.V.B. ("S.V.B. XI"): não é da liga

### 1952

- sem ocorrências

### 1953

- sem ocorrências

### 1954/55

- empate sem placar conhecido — P.V.V. Billiton (1954-02-21)
- vitória do mandante sem placar conhecido — Voorwaarts Transvaal de Paramaribo (1954-03-07)
- vitória do mandante sem placar conhecido — M.V.V. de Paramaribo Billiton (1954-04-25)

### 1955

- sem página da RSSSF: só o campeão e o vice da lista

### 1955/56

- Robinhood com a linha da Top Final Table (8 J, 6-1-1, 39-8, 13 pts) e não a da tabela de 05/06; Billiton rebaixado pela frase «Billiton S.C., N.A.K.S. and P.V.V. relegated» (RC5-118)
- anulado — Robinhood 3-2 Voorwaarts (1955-06-05): annulled after protest Voorwaarts; replayed Feb 3, 1956, as it was relevant for first place
- anulado — Voorwaarts 18-0 Bintang Merah (1955-06-26): annulled; Ursie Samsey scored 8 goals
- anulado — M.V.V. de Paramaribo 9-1 Bintang Merah (1955-07-10): annulled
- não jogado — Bintang Merah Transvaal de Paramaribo (1955-07-24): Bintang Merah dns
- não jogado — M.V.V. de Paramaribo N.A.K.S. (1955-07-24)
- não jogado — Leo Victor Bintang Merah (1955-08-14): Bintang Merah dns
- não jogado — Bintang Merah Transvaal de Paramaribo (1955-08-21): Bintang Merah dns

### 1956

- sem vice: a lista da RSSSF só dá o campeão e a única tabela é a do meio do campeonato («at halfway stage»), que fica como ordem dos 6, com essa observação (RC5-116)

### 1957/58

- sem ocorrências

### 1958

- corrigido — Voorwaarts x Robinhood (1958-05-04): amistoso: a liga começou com dois amistosos entre os campeões e vices da 1ª e da 2ª divisão de 1957/58 (Voorwaarts x Robinhood)
- corrigido — Coronie Boys x Rio Boys (1958-05-04): amistoso de abertura entre clubes da 2ª divisão (Coronie Boys x Rio Boys)
- não jogado — Transvaal de Paramaribo Robinhood (1958-10-03)

### 1959

- abandonado/suspenso, sem valer — Robinhood 1-0 Voorwaarts (1959-05-03): abandoned at 1-0 in 82; Voorwaarts walked off; result apparently stood
- vitória do mandante sem placar conhecido — Coronie Boys M.V.V. de Paramaribo (1959-05-07)
- vitória do mandante sem placar conhecido — Coronie Boys Voorwaarts (s/d)
- vitória do mandante sem placar conhecido — Coronie Boys Sonny Boys (s/d)
- empate sem placar conhecido — Voorwaarts M.V.V. de Paramaribo (1959-08-12)
- vitória do mandante sem placar conhecido — Coronie Boys Voorwaarts (1959-08-23)

### 1960

- anulado — Leo Victor 7-1 M.V.V. de Paramaribo (1960-05-01): annulled after M.V.V. withdrew
- abandonado/suspenso, sem valer — Transvaal de Paramaribo Robinhood (1960-08-07): abandoned at 1-3, Transvaal walked off

### 1961

- sem ocorrências

### 1962

- Coronie Boys com a punição de 2 pontos da página («walking off with 15 minutes left to play»): 15 pts, 4º, e o Voorwaarts 3º, como na tabela de 03/12 (RC5-119); o último jogo, Leo Victor x Coronie Boys (09/12), não tem resultado

### 1963/64

- abandonado/suspenso, sem valer — Sonny Boys Coronie Boys (1964-08-25): abandoned at 1-1 in 50; finished on Jan 8
- vitória do mandante sem placar conhecido — Leo Victor N.A.K.S. (1964-12-18)
- vitória do visitante sem placar conhecido — Coronie Boys N.A.K.S. (s/d)

### 1964

- sem ocorrências

### 1965

- sem ocorrências

### 1966

- sem ocorrências

### 1967

- vitória do mandante sem placar conhecido — M.V.V. de Paramaribo Voorwaarts (s/d)

### 1968

- sem ocorrências

### 1969

- vitória do mandante sem placar conhecido — Sonny Boys Funmakers (1969-09-28)

### 1970

- sem ocorrências

### 1971

- sem ocorrências

### 1973/74

- sem ocorrências

### 1974

- vitória do mandante sem placar conhecido — Transvaal de Paramaribo Leo Victor (1974-04-28)
- vitória do mandante sem placar conhecido — Voorwaarts M.V.V. de Paramaribo (1974-05-15)
- vitória do visitante sem placar conhecido — P.V.V. Shanti Del (1974-05-29)
- empate sem placar conhecido — Voorwaarts Tuna (1974-05-31)
- empate sem placar conhecido — Transvaal de Paramaribo Voorwaarts (1974-06-14)
- vitória do visitante sem placar conhecido — M.V.V. de Paramaribo Leo Victor (1974-07-17)
- abandonado/suspenso, sem valer — P.V.V. Voorwaarts (1974-07-21): abandoned at 1-0 in 50 due to heavy rain; result may have stood
- vitória do visitante sem placar conhecido — P.V.V. Jai Hind (1974-07-31)
- vitória do mandante sem placar conhecido — Tuna Shanti Del (1974-08-02)
- vitória do mandante sem placar conhecido — Indramaju P.V.V. (s/d)
- vitória do mandante sem placar conhecido — Jai Hind M.V.V. de Paramaribo (s/d)
- empate sem placar conhecido — M.V.V. de Paramaribo Shanti Del (s/d)
- vitória do mandante sem placar conhecido — Jai Hind Indramaju (1974-08-28)
- vitória do mandante sem placar conhecido — Tuna P.V.V. (1974-09-04)
- empate sem placar conhecido — M.V.V. de Paramaribo Indramaju (s/d)
- empate sem placar conhecido — M.V.V. de Paramaribo Leo Victor (s/d)
- vitória do mandante sem placar conhecido — Voorwaarts Indramaju (s/d)
- vitória do mandante sem placar conhecido — Tuna Jai Hind (s/d)
- vitória do mandante sem placar conhecido — Transvaal de Paramaribo P.V.V. (s/d)

### 1975/76

- vitória do mandante sem placar conhecido — Jai Hind Santos de Nickerie (1975-03-22)
- empate sem placar conhecido — Leo Victor Tuna (1975-05-16)
- vitória do mandante sem placar conhecido — Voorwaarts Fortuna (1975-05-23)
- vitória do mandante sem placar conhecido — Jai Hind Tuna (s/d)

### 1976/77

- Robinhood com a linha da Top Final Table (18 J, 15-1-2, 60-9, 31 pts); os outros na ordem da tabela de 21/03, só com jogos e pontos (RC5-115)

### 1977/78

- os 4 do Championship Playoff pela tabela final dele (Voorwaarts, Transvaal, Robinhood, M.V.V.); os outros 6 pelas tabelas de 10/01 dos dois grupos da 1ª fase, por pontos; Coronie Boys e Paloeloe rebaixados (RC5-115)
- vitória do mandante sem placar conhecido — Transvaal de Paramaribo Voorwaarts (s/d)

### 1978

- sem ocorrências

### 1979/80

- sem ocorrências

### 1980/81

- sem ocorrências

### 1981/82

- sem ocorrências

### 1982/83

- sem ocorrências

### 1983/84

- sem ocorrências

### 1984

- sem ocorrências

### 1985/86

- corrigido — Robinhood x None (1985-10-30): a página não sabe quem foi o adversário do Robinhood ("Santos or S.N.L.")
- corrigido — Robinhood x None (1985-11-13): a página não sabe quem foi o adversário do Robinhood ("S.N.L. or Santos")

### 1986

- sem ocorrências

### 1987/88

- sem ocorrências

### 1988

- sem ocorrências

### 1989/90

- sem ocorrências

### 1990/91

- sem ocorrências

### 1991/92

- corrigido — Robinhood x Santos de Nickerie (1992-02-09): jogo da Cup Tournament 1992, não da liga (RC5-201)

### 1992/93

- sem ocorrências

### 1993/94

- sem ocorrências

### 1994/95

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 1995/96

- sem ocorrências

### 1997

- sem ocorrências

### 1998/99

- sem ocorrências

### 1999/00

- sem ocorrências

### 2001/02

- vitória do mandante sem placar conhecido — HOB SV Moengotapoe (s/d)
- vitória do visitante sem placar conhecido — Ricanaumoffo Leo Victor (s/d)
- vitória do visitante sem placar conhecido — Transvaal de Paramaribo FCS Nacional (s/d)

### 2002/03

- anulado — Transvaal de Paramaribo 4-1 Inter Moengotapoe (s/d): replay after original 0-0 annulled

### 2003/04

- sem ocorrências

### 2004/05

- corrigido — Young Rhythm x Leo Victor (2005-04-30): Young Rhythm 0-2 Leo Victor aparece duas vezes na rodada 21 (29 e 30 de abril); a tabela conta um jogo só

### 2005/06

- vitória do visitante sem placar conhecido — Boma Star Inter Moengotapoe (2005-10-22)
- vitória do visitante sem placar conhecido — Boskamp Randjiet Boys (2005-10-22)
- vitória do mandante sem placar conhecido — FCS Nacional Transvaal de Paramaribo (2005-10-22)
- vitória do mandante sem placar conhecido — Voorwaarts Takdier Boys (2005-10-23)
- vitória do mandante sem placar conhecido — Leo Victor Boma Star (2005-11-11)
- empate sem placar conhecido — Boskamp Cosmos de Paramaribo (2005-11-26): 2-2?
- vitória do mandante sem placar conhecido — Inter Moengotapoe FCS Nacional (2005-11-26)
- empate sem placar conhecido — Takdier Boys Leo Victor (2005-11-26): 1-1?
- vitória do mandante sem placar conhecido — FCS Nacional Takdier Boys (2005-12-03)
- vitória do mandante sem placar conhecido — Transvaal de Paramaribo Boskamp (2005-12-03)
- vitória do visitante sem placar conhecido — Randjiet Boys Voorwaarts (2005-12-04)

### 2006/07

- Walking Bout Company e Jai Hanuman com um gol a mais para cada lado na tabela do que nos dois jogos entre eles (1-0 e 3-1 na página)
- tabela publicada x jogos — suri07:28: Walking Bout Company tabela [24, 14, 4, 6, 55, 32] jogos [24, 14, 4, 6, 54, 31] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — suri07:28: Jai Hanuman tabela [24, 11, 3, 10, 54, 41] jogos [24, 11, 3, 10, 53, 40] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 2007/08

- sem ocorrências

### 2008/09

- não jogado — FCS Nacional Excelsior de Meerzorg (2009-01-31): Nacional refused to play

### 2009/10

- anulado — Walking Bout Company 3-5 FCS Nacional (2010-02-14): annulled
- anulado — FCS Nacional 1-3 Transvaal de Paramaribo (2010-02-20): annulled
- anulado — Voorwaarts 4-2 FCS Nacional (2010-02-27): annulled
- anulado — FCS Nacional 2-4 Inter Moengotapoe (2010-03-06): annulled
- anulado — The Brothers 3-1 FCS Nacional (2010-03-13): annulled
- anulado — FCS Nacional 1-1 Jai Hanuman (2010-03-20): annulled
- anulado — Boskamp 3-2 FCS Nacional (2010-03-27): annulled
- abandonado/suspenso, sem valer — Transvaal de Paramaribo Robinhood (2010-03-28): abandoned at 0-2 at half-time due to power cut
- anulado — FCS Nacional 3-3 Leo Victor (s/d): annulled; data entre 24/04/2010 e 25/04/2010 (a página dá só o intervalo)
- não jogado — FCS Nacional Robinhood (2010-05-09)

### 2010/11

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 2011/12

- só a tabela: a página da RSSSF não tem os jogos da fase regular (os da fase final ficam de fora)

### 2012/13

- anulado — Walking Bout Company 2-1 S.N.L. (2013-02-08): annulled, WBC fielded suspended player; WBC 3 points deducted

### 2013/14

- não jogado — Takdier Boys Robinhood (2014-05-17): referee strike

### 2014/15

- anulado — Boma Star 1-2 S.N.L. (2015-01-17): annulled, replayed

### 2015/16

- não jogado — Notch Leo Victor (2016-04-02): pitch not prepared by hosts; Notch 3 points deducted; the match was not refixtured due to irrelevance

### 2016/17

- sem ocorrências

### 2017/18

- anulado — Robinhood 0-1 Nishan 42 (2017-10-21): annulled; Nishan used ineligible player, 3 points deducted
- não jogado — P.V.V. Papatam (2017-12-17): Papatam dns, 3 points deducted
- anulado — Notch 2-3 Nishan 42 (2018-06-24): annulled after protest Notch against Nishan
- não jogado — Transvaal de Paramaribo Notch (2018-07-01): cancelled due to protest Notch on match round 26

### 2018/19

- não jogado — Santos de Nickerie ACoconut (2019-08-17): ACoconut dns
- não jogado — Notch ACoconut (2019-06-22): not played due to colour clash outfits
- não jogado — Transvaal de Paramaribo Botopasi (2019-08-03): Botopasi dns

### 2019/20

- abandonado/suspenso, sem valer — ACoconut Leo Victor (2019-12-08): abandoned at 1-2 at half-time due to absence security personnel
- abandonado/suspenso, sem valer — Broki ACoconut (2020-03-07): abandoned at 2-0 in 70

### 2022

- W.O./pontos para o mandante — S.N.L. 0-0 Bintang Lahir (2022-08-12): awarded 0-0 win to SNL; Bintang Lahir dns
- W.O./pontos para o mandante — P.V.V. 0-0 Santos de Nickerie (2022-08-20): awarded 0-0 win to PVV; Santos dns

### 2023

- sem ocorrências

### 2024

- sem ocorrências

### 2025

- não jogado — Inter Wanica Robinhood (2025-04-12): Inter Wanica dns; refixtured for May 27, Inter Wanica 3 points deducted for no show

### 2025/26

- tabela suri2026:128 fora da conferência: tabela de um período (o campeonato de 2025/26 teve três, de nove rodadas cada); a classificação é a soma, na tabela final
- tabela suri2026:226 fora da conferência: tabela de um período (o campeonato de 2025/26 teve três, de nove rodadas cada); a classificação é a soma, na tabela final
- tabela suri2026:332 fora da conferência: tabela de um período (o campeonato de 2025/26 teve três, de nove rodadas cada); a classificação é a soma, na tabela final

