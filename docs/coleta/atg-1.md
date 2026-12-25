# Campeonato Antiguano (Premier Division de Antígua e Barbuda) — coleta de dados

Gerado por `python coleta/atg-1/importar.py`. Pacote em `data/coleta/atg-1/pacote/`.

**Edições:** 53, uma por título, como a lista de campeões da RSSSF (`antigchamp.html`, 52 títulos de 1961 a 2025/26; os anos "not known", 1968 "not awarded" e 2020/21 e 2021/22 "not held" sem edição), e o campeonato de 2019/20, abandonado sem campeão. Escopo aprovado pelo Guilherme em 16/12/2026 (opção A): de cada página só a Premier Division (as copas, a 2ª e a 3ª divisões, as ligas regionais e as repescagens de acesso e queda ficam de fora). 2026/27, em andamento, fica de fora.

**Edições sem jogos da RSSSF (27) e com parte dos jogos (4):** até 1996/97 só o campeão (1974/75 só a tabela final; 1983, 1984/85, 1985/86 com o vice, o 3º ou o rebaixado das notas); 1997/98, 1998/99, 2000/01 e 2001/02 com parte dos jogos; 2011/12 com a tabela da RSSSF e os 90 jogos do ogol (D-139).

**Fonte:** RSSSF (`data/coleta/atg-1/rsssf/`); os jogos de 2011/12 do ogol (`data/cache/ogol-atg-1/40804.json`). A ESPN não cobre a liga.

**Clubes:** nomes e identidades no começo de `coleta/atg-1/clubes_atg.py` (Parham FC = J and J Construction; Pan Am Jets = Arsenal; Liberta FC dos anos 1980 x Liberta Black Hawks; Goldsmitty = Smitty = Celtics, D-137; Villa Lions = Aston Villa (Antígua), D-138).

**Pontos:** 3 por vitória de 1997/98 em diante; 2 na tabela de 1974/75; desconhecido nas edições só com o campeão.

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
| 1983/84 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Aston Villa (Antígua) | lista de campeões da RSSSF (antigchamp.html) |
| 1984/85 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Liberta FC | lista de campeões da RSSSF (antigchamp.html) |
| 1985/86 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Aston Villa (Antígua) | lista de campeões da RSSSF (antigchamp.html) |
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
| 1998/99 | 10 | 17 (17) | 60 | 0 | 0 / 0 | Empire | lista de campeões da RSSSF (antigchamp.html) |
| 1999/00 | 10 | 74 (74) | 165 | 0 | 3 / 0 | Empire | RSSSF (antig00 + jogos da fase final) |
| 2000/01 | 12 | 109 (109) | 297 | 0 | 0 / 0 | Empire | RSSSF (antig01) |
| 2001/02 | 12 | 91 (91) | 304 | 0 | 0 / 0 | Parham FC | RSSSF (antig02) |
| 2002/03 | 10 | 90 (90) | 313 | 0 | 1 / 0 | Parham FC | RSSSF (antig03) |
| 2003/04 | 8 | 56 (56) | 177 | 134 | 1 / 0 | Bassa | RSSSF (antig04) |
| 2004/05 | 8 | 84 (84) | 307 | 223 | 0 / 1 | Bassa | RSSSF (antig05) |
| 2005/06 | 10 | 91 (90) | 238 | 178 | 0 / 1 | SAP | RSSSF (antig06) |
| 2006/07 | 10 | 91 (90) | 234 | 0 | 1 / 0 | Bassa | RSSSF (antig07) |
| 2007/08 | 10 | 90 (90) | 252 | 124 | 1 / 0 | Bassa | RSSSF (antig08) |
| 2008/09 | 10 | 91 (90) | 280 | 205 | 1 / 0 | SAP | RSSSF (antig09) |
| 2009/10 | 10 | 90 (90) | 293 | 255 | 1 / 0 | Bassa | RSSSF (antig2010) |
| 2010/11 | 10 | 90 (90) | 289 | 248 | 1 / 0 | Parham FC | RSSSF (antig2011) |
| 2011/12 | 10 | 90 (90) | 256 | 0 | 0 / 0 | Old Road | RSSSF (antig2012) |
| 2012/13 | 10 | 90 (90) | 307 | 0 | 1 / 0 | Old Road | RSSSF (antig2013) |
| 2013/14 | 10 | 90 (90) | 292 | 0 | 1 / 0 | SAP | RSSSF (antig2014) |
| 2014/15 | 10 | 90 (90) | 268 | 0 | 1 / 0 | Parham FC | RSSSF (antig2015) |
| 2015/16 | 10 | 91 (90) | 304 | 0 | 1 / 0 | Hoppers | RSSSF (antig2016) |
| 2016/17 | 10 | 90 (90) | 292 | 0 | 1 / 0 | Parham FC | RSSSF (antig2017) |
| 2017/18 | 10 | 90 (90) | 265 | 0 | 1 / 0 | Hoppers | RSSSF (antig2018) |
| 2018/19 | 10 | 90 (90) | 283 | 0 | 1 / 0 | Liberta Black Hawks | RSSSF (antig2019) |
| 2019/20 | 10 | 80 (80) | 257 | 0 | 1 / 0 | None | RSSSF (antig2020) |
| 2022/23 | 16 | 144 (143) | 569 | 0 | 5 / 0 | Grenades | RSSSF (antig2023) |
| 2023/24 | 15 | 136 (135) | 509 | 0 | 4 / 0 | All Saints United | RSSSF (antig2024) |
| 2024/25 | 14 | 133 (133) | 500 | 0 | 3 / 0 | All Saints United | RSSSF (antig2025) |
| 2025/26 | 12 | 132 (132) | 533 | 0 | 1 / 0 | Grenades | RSSSF (antig2026) |

## Conferência e correções, edição a edição

### 1961

- a lista de campeões dá o Atomic ("[*0] Atomic's title in 1961 reportedly was their sixth successive one")
- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1962

- campeão "Arsenal" na lista ("Arsenal renamed Pan Am Jets between 1962 and 1965"): o Pan Am Jets, com o nome da época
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
- o Aston Villa da tabela fica no mesmo clube do Villa Lions / Aston Villa de hoje (D-138 b, opção A): a Wikipédia en dá o clube como fundado em 1968, como Villa Lions; nenhuma fonte cita o de 1974/75
- só a tabela final da página (antig74), sem os jogos; o Aston Villa da tabela fica no mesmo clube do Villa Lions / Aston Villa (Antígua) de hoje (D-138 b), com dúvida: a Wikipédia en dá o clube como fundado em 1968, como Villa Lions, mas nenhuma fonte liga o Aston Villa de 1974/75 a ele (ATG1-003)

### 1975/76

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1976/77

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1977/78

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1978/79

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1983

- vice: Empire ("[*4] Empire finished runners-up 1983, losing out to Lion Hill Spliff on goal difference", lista de campeões)
- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1983/84

- a lista de campeões diz que o Empire caiu pela primeira vez em 1984 ("[*5] ... they were first relegated in 1984 but immediately returned"): entra rebaixado no fim da classificação, sem posição nem números (a posição não é conhecida; ATG1-010)
- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada; o Empire caiu (lista de campeões, [*5]: "they were first relegated in 1984 but immediately returned"), em posição que a página não dá

### 1984/85

- 3º: Tryum (antig85, "Tryum FC finished third in their first ever top flight season")
- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1985/86

- Tryum 9º de 10, rebaixado (antig86, "Tryum FC finished ninth (from 10) and were relegated")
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

- a página diz que o Tryum caiu (antig95, "Tryum FC were relegated in spite of winning their first three matches"): entra rebaixado no fim da classificação, sem posição nem números (a posição não é conhecida; ATG1-010)
- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada; o Tryum caiu (antig95: "Tryum FC were relegated in spite of winning their first three matches"), em posição que a página não dá

### 1995/96

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1996/97

- só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada

### 1997/98

- a página começa na 11ª rodada: só parte dos jogos; a classificação é a tabela final da página, com as linhas que têm posição (1º a 4º, 9º e 10º; o English Harbour, 2º, e o Swamp e o Hoppers só com jogos e pontos); Parham, Liberta, Glanvilles e Old Road, entre a 5ª e a 8ª posições sem número, ficam na lista dos que jogaram fora da classificação (D-38); Swamp e Hoppers rebaixados ("Relegated")
- o Parham x English Harbour da 12ª rodada foi adiado ("Ppd") e não entra; os 9 jogos depois da 12ª rodada ficam sem rodada (a página não diz qual é)
- decidido fora de campo — English Harbour Empire (s/d): abandoned at 1-0 in 89'; awarded 3-0

### 1998/99

- "Partial Results": só parte dos jogos e uma tabela de 20/11 (6 das 18 rodadas, fora da classificação); campeão Empire e vice Parham ("Runners-up" da página); rebaixados Attackers e Glanvilles ("Relegated: Attackers, Glanvilles"), em 9º e 10º (a página não dá a ordem entre os dois)
- Parham 2-0 Liberta dado pelo tribunal ("awarded 2-0 to Parham, originally draw"; a página escreve "awraded")
- tabela antig99:40 fora da conferência: tabela de 20/11/1998, com 6 das 18 rodadas: não é a classificação (a página dá o campeão, o vice, os rebaixados e os promovidos)
- decidido fora de campo — Liberta Black Hawks English Harbour (1998-10-24): originally 2-1, awarded 0-2 to English Harbour for ineligible player Liberta
- decidido fora de campo — Parham FC Liberta Black Hawks (s/d): awarded 2-0 to Parham, originally draw

### 1999/00

- 1ª fase em dois grupos de cinco, com jogos entre os grupos ("inter-group"); a página dá algumas rodadas sem os gols ("[*i] w/o goals rd i": vitórias "bt"/"lt" e empates "drw"): as vitórias entram sem placar e os 7 empates "drw" como empate sem placar conhecido
- 2ª fase ("Second Stage") entre os quatro primeiros e três finais (a 1ª abandonada duas vezes, por falta de luz; o 3-0 dado ao English Harbour foi revogado), com o Empire campeão
- Parham x Liberta (06/11): "Parham awd Liberta", sem placar: vitória do Parham por W.O. (a tabela do grupo B conta 5 vitórias do Parham)
- rebaixados: a página diz "Bassa and Liberta relegated"; o Bassa voltou pela "Qualifying Playoff 2000" (antig01) e jogou a 1ª de 2000/01, por isso fica sem a marca de rebaixado (com a nota)
- corrigido — Parham FC x Liberta Black Hawks (None): "Parham awd Liberta" sem placar: vitória do Parham (a tabela do grupo B conta a vitória, sem gols)
- vitória do mandante sem placar conhecido — Empire Old Road (s/d)
- vitória do visitante sem placar conhecido — Lion Hill Spliff Old Road (1999-10-17)
- vitória do visitante sem placar conhecido — Bassa Parham FC (1999-10-17)
- vitória do visitante sem placar conhecido — Aston Villa (Antígua) Lion Hill Spliff (s/d)
- W.O./pontos para o mandante — Parham FC Liberta Black Hawks (s/d): players of Liberta were mostly in dressing room at time of kick-off, claiming to have been informed of other kick-off time; data entre 06/11/1999 e 07/11/1999 (a página dá só o intervalo)
- vitória do mandante sem placar conhecido — English Harbour Parham FC (s/d)
- vitória do mandante sem placar conhecido — Empire Parham FC (s/d)
- vitória do mandante sem placar conhecido — English Harbour Jennings United (s/d)
- abandonado/suspenso, sem valer — Empire English Harbour (1999-12-26): abandoned at 1-1 in 90' due to darkness; to be replayed
- abandonado/suspenso, sem valer — English Harbour Empire (2000-01-02): An Empire fan switched off the light, upon which the match was abandoned;

### 2000/01

- a página tem 104 dos 132 jogos (a tabela final, de 22 jogos por clube, é a classificação)
- Police e Lion Hill Spliff, 11º e 12º, sem a marca de rebaixado (D-140): a página diz "after the season, the relegation of Police and Lion Hill was annulled; they remain at the 1st level", mas a 1ª de 2001/02 (antig02) não tem os dois e diz "Promoted: Liberta and Lion Hill" (o Lion Hill voltou pela 2ª em 2002)
- Police e Lion Hill Spliff sem a marca de rebaixado: a página diz "after the season, the relegation of Police and Lion Hill was annulled; they remain at the 1st level", mas a 1ª de 2001/02 (antig02) não tem os dois e diz "Promoted: Liberta and Lion Hill" (D-140)
- vitória do mandante sem placar conhecido — Old Road Future Stars (s/d)
- vitória do visitante sem placar conhecido — Police (Antígua) SAP (s/d)
- vitória do visitante sem placar conhecido — English Harbour Empire (s/d)
- vitória do mandante sem placar conhecido — Bassa Bullets (2000-10-15)
- vitória do mandante sem placar conhecido — Future Stars Jennings United (2000-10-15)
- vitória do mandante sem placar conhecido — Lion Hill Spliff Aston Villa (Antígua) (2000-10-15)
- vitória do visitante sem placar conhecido — Bassa Empire (2000-10-20)
- vitória do mandante sem placar conhecido — Old Road Lion Hill Spliff (2000-10-20)
- vitória do mandante sem placar conhecido — SAP Future Stars (2000-10-20)
- vitória do mandante sem placar conhecido — Parham FC English Harbour (2000-10-20)
- vitória do visitante sem placar conhecido — Police (Antígua) Future Stars (s/d)
- vitória do mandante sem placar conhecido — Bassa Jennings United (s/d)
- vitória do visitante sem placar conhecido — SAP Bullets (s/d)
- vitória do mandante sem placar conhecido — Empire Lion Hill Spliff (s/d)
- vitória do mandante sem placar conhecido — Lion Hill Spliff Bullets (s/d)
- vitória do visitante sem placar conhecido — Parham FC SAP (s/d)
- vitória do visitante sem placar conhecido — Bassa English Harbour (s/d)
- vitória do visitante sem placar conhecido — Old Road Bassa (s/d)
- vitória do mandante sem placar conhecido — English Harbour Lion Hill Spliff (s/d)
- vitória do mandante sem placar conhecido — Bullets Lion Hill Spliff (2001-01-07)
- vitória do mandante sem placar conhecido — Empire Parham FC (s/d)
- decidido fora de campo — Empire Bassa (2001-02-15): awarded 0-3; originally 5-2; ineligible player Empire (C.Whyte); award apparently later revoked
- decidido fora de campo — Empire Lion Hill Spliff (s/d): awarded 0-3; originally 9-1; ineligible player Empire (C.Whyte); award apparently later revoked; data entre 17/02/2001 e 18/02/2001 (a página dá só o intervalo)
- vitória do visitante sem placar conhecido — Police (Antígua) Parham FC (s/d)
- vitória do visitante sem placar conhecido — Jennings United Bassa (s/d)

### 2001/02

- a página tem 90 dos 132 jogos (a tabela final, de 22 jogos por clube, é a classificação)
- os jogos de dezembro depois da "Round 15?" e os de depois da "Round 18? [Jan 4-7]" ficam sem rodada (a página só dá a data)
- vitória do mandante sem placar conhecido — Empire Jennings United (s/d)
- vitória do mandante sem placar conhecido — Hoppers Freemansville (s/d)
- vitória do mandante sem placar conhecido — Parham FC Bullets (s/d)
- vitória do visitante sem placar conhecido — Freemansville English Harbour (s/d)
- vitória do visitante sem placar conhecido — Bullets Empire (s/d)
- vitória do visitante sem placar conhecido — SAP Hoppers (s/d)
- vitória do visitante sem placar conhecido — Aston Villa (Antígua) Parham FC (s/d)
- vitória do mandante sem placar conhecido — Freemansville Old Road (s/d)
- vitória do mandante sem placar conhecido — SAP Jennings United (s/d)
- vitória do visitante sem placar conhecido — Bassa Empire (s/d)
- vitória do mandante sem placar conhecido — Freemansville Bassa (2001-12-26)
- vitória do mandante sem placar conhecido — Aston Villa (Antígua) Bullets (2002-01-24)
- vitória do visitante sem placar conhecido — Bullets Parham FC (s/d)

### 2002/03

- Freemansville x English Harbour e Bassa x Villa Lions "drw": empates sem placar conhecido (a tabela, que os conta, fecha com eles, menos os gols que a página não dá: "[*i] missing goals of i matches")
- rebaixados os quatro abaixo da linha (7º a 10º): a antig02 diz "both in 2001/02 and 2002/03, 4 teams will be relegated"; a repescagem ("Promotion/Relegation Playoff") só manteve o Bassa (6º), e a 1ª de 2003/04 (antig04) não tem os quatro
- vitória do visitante sem placar conhecido — Freemansville Bassa (2002-11-27)
- vitória do mandante sem placar conhecido — Freemansville Lion Hill Spliff (s/d)
- vitória do visitante sem placar conhecido — Liberta Black Hawks English Harbour (s/d)

### 2003/04

- vitória do visitante sem placar conhecido — Police (Antígua) Bassa (2004-01-07)

### 2004/05

- o jogo de abertura (Empire 0-3 Hoppers) é o da 5ª rodada, que a página repete: entra uma vez
- Villa Lions e SAP divergem da tabela em um gol (a página não diz qual placar está errado)
- tabela publicada x jogos — antig05:16: Aston Villa (Antígua) tabela [21, 8, 4, 9, 42, 45] jogos [21, 8, 4, 9, 42, 46] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — antig05:16: SAP tabela [21, 8, 2, 11, 42, 49] jogos [21, 8, 2, 11, 43, 49] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- decidido fora de campo — English Harbour Hoppers (2004-12-23): awarded 0-3; English Harbour did not show up in uniforms

### 2005/06

- a tabela diverge dos jogos nos gols de Empire, Parham, Villa Lions e Hoppers ("missing goals Dec 30" e placares da página que não fecham com a tabela)
- tabela publicada x jogos — antig06:16: Hoppers tabela [18, 11, 2, 5, 33, 16] jogos [18, 11, 2, 5, 33, 17] — a diferença vem de Hoppers x Wadadli (2005-11-20), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — antig06:16: Empire tabela [18, 10, 2, 6, 37, 27] jogos [18, 10, 2, 6, 33, 23] — a diferença vem de Aston Villa (Antígua) x Empire (2005-11-19), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — antig06:16: Parham FC tabela [18, 7, 4, 7, 16, 15] jogos [18, 7, 4, 7, 13, 14] — a diferença vem de Parham FC x Aston Villa (Antígua) (2005-10-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — antig06:16: Aston Villa (Antígua) tabela [18, 7, 3, 8, 21, 23] jogos [18, 7, 3, 8, 14, 21] — a diferença vem de Parham FC x Aston Villa (Antígua) (2005-10-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — antig06:16: Old Road tabela [18, 6, 2, 10, 27, 41] jogos [18, 6, 2, 10, 27, 40] — a diferença vem de Old Road x Wadadli (2005-12-03), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — antig06:16: Wadadli tabela [18, 5, 2, 11, 17, 34] jogos [18, 5, 2, 11, 14, 29] — a diferença vem de Hoppers x Wadadli (2005-11-20), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — antig06:16: West Ham (Antígua) tabela [18, 1, 1, 16, 14, 49] jogos [18, 1, 1, 16, 13, 43] — a diferença vem de Aston Villa (Antígua) x West Ham (Antígua) (2005-12-03), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- abandonado/suspenso, sem valer — Parham FC Aston Villa (Antígua) (2005-10-09): abandoned at 0-0 in 64' due to waterlogged pitch; replay Oct 17
- vitória do mandante sem placar conhecido — Aston Villa (Antígua) Parham FC (2005-11-11)
- vitória do mandante sem placar conhecido — Aston Villa (Antígua) Empire (2005-11-19)
- vitória do mandante sem placar conhecido — Hoppers Wadadli (2005-11-20)
- vitória do visitante sem placar conhecido — Old Road Wadadli (2005-12-03)
- vitória do mandante sem placar conhecido — Aston Villa (Antígua) West Ham (Antígua) (2005-12-03)
- vitória do mandante sem placar conhecido — Empire Wadadli (s/d)
- vitória do visitante sem placar conhecido — West Ham (Antígua) Parham FC (s/d)
- vitória do visitante sem placar conhecido — West Ham (Antígua) Old Road (2005-12-30)

### 2006/07

- não jogado — Parham FC Freemansville (2006-10-20): annulled
- decidido fora de campo — Freemansville Parham FC (2007-02-10): awarded 3-0; abandoned at 2-1 in 79'; referee felt threatened by Parham coach

### 2007/08

- decidido fora de campo — Aston Villa (Antígua) Potters Tigers (2008-02-23): awarded 3-0, Potters dns

### 2008/09

- decidido fora de campo — Old Road Empire (2009-01-02): awarded 3-0; originally 1-3, Empire fielded ineligible player Cahijah Simon
- abandonado/suspenso, sem valer — SAP Bassa (2009-01-11): abandoned at 3-2 in 81' due to crowd trouble

### 2009/10

- vitória do visitante sem placar conhecido — Smitty All Saints United (2009-12-05)

### 2010/11

- sem ocorrências

### 2011/12

- a página (antig2012) só tem a tabela final, que é a classificação; os 90 jogos vêm do ogol (D-139: edição 2011/12 da Premier Division, cache data/cache/ogol-atg-1/40804.json), só com o placar (as datas do ogol nas temporadas antigas erram um dia: ficam na observação de cada jogo, a coluna da data fica vazia)
- a soma dos jogos do ogol dá a tabela da RSSSF em 7 dos 10 clubes; All Saints United, Willikies e Empire diferem em um gol (a página não tem os jogos para mostrar em quais placares)
- a classificação é a tabela final da página (antig2012), que não tem os jogos; os 90 jogos vêm do ogol, só com o placar (D-139; as datas do ogol nas temporadas antigas erram um dia); a soma deles dá a tabela em 7 dos 10 clubes, e All Saints United, Willikies e Empire diferem em um gol

### 2012/13

- sem ocorrências

### 2013/14

- sem ocorrências

### 2014/15

- SAP 4-2 Urlings (20/12/2014): o ogol e a tabela da Wikipédia en dão 3-2; fica o 4-2 da RSSSF, com que a tabela da página fecha (falta uma 3ª fonte; ATG1-020)
- corrigido — SAP x Urlings (2014-12-20): placar divergente entre as fontes (ATG1-020)
- decidido fora de campo — Fort Road SAP (2014-11-30): awarded 3-0; originally 0-3, SAP fielded suspended player
- decidido fora de campo — Grenades Five Islands (2015-01-24): awarded 0-3; originally 3-0, Grenades fielded suspended player
- decidido fora de campo — Hoppers Urlings (2015-01-25): awarded 3-0; originally 3-1, Urlings fielded suspended player

### 2015/16

- abandonado/suspenso, sem valer — Hoppers Fort Road (2015-10-24): abandoned at 0-0 at half-time due to rain

### 2016/17

- decidido fora de campo — Tryum Liberta Black Hawks (2016-12-26): awarded 3-0; originally 1-2, Liberta fielded suspended player
- decidido fora de campo — Parham FC Tryum (2017-01-02): awarded 3-0, originally 1-0

### 2017/18

- decidido fora de campo — Parham FC Old Road (2017-12-26): awarded 3-0, originally 1-2

### 2018/19

- sem ocorrências

### 2019/20

- abandonado em 2020 (pandemia de covid-19) com 16 rodadas jogadas, sem campeão; a classificação é a "Table at abandonment" da página

### 2022/23

- fase regular (15 rodadas) e fase final ("Final Stage": quatro grupos, rodadas 16 a 18, que levam a campanha da fase regular); a classificação é a "Overall Final Table" (D-74 A)
- Liberta 16º, rebaixado: a página diz "the bottom-2 are relegated" (só a linha do Five Islands, 15º, tem "Relegated")
- decidido fora de campo — SAP Blue Jays (2022-11-26): awarded 3-0, originally 1-2
- decidido fora de campo — All Saints United Liberta Black Hawks (2022-11-26): awarded 3-0, Liberta forfeited
- decidido fora de campo — Ottos Rangers Liberta Black Hawks (2022-12-04): awarded 3-0, Liberta forfeited
- decidido fora de campo — Blue Jays All Saints United (2023-01-22): awarded 0-3, Blue Jays forfeited
- não jogado — Old Road Tryum (2023-04-22): match cancelled

### 2023/24

- fase regular (15 rodadas) e fase final ("Final Stage": três grupos, rodadas 16 a 20, que levam a campanha da fase regular); a classificação é a "Overall Final Table"
- abandonado/suspenso, sem valer — John Hughes Green City (2024-04-21): abandoned at 0-0 due to waterlogged pitch

### 2024/25

- fase regular (13 rodadas) e fase final ("Final Stage": grupos 1 e 2, rodadas 14 a 20, que levam a campanha da fase regular); a classificação é a "Overall Final Table"

### 2025/26

- decidido fora de campo — All Saints United Old Road (2026-03-28): awarded 3-0, Old Road forfeited
- decidido fora de campo — Potters Tigers John Hughes (2026-04-05): awarded 3-0
- decidido fora de campo — Old Road Grenades (2026-04-29): awarded 0-3

